# Devirtualized pseudocode — chain driver_1403a65ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a65ae` |
| seed | `0x548174c5edce032d` |
| insns_emulated | `3022` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac1464270487ed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 5172 |
| stmts after lifting | 2119 |
| constant-only writes before fold | 1312 |
| constant-only writes after fold  | 1312 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 729 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.73 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac1464270487ef
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3131)
    t2 = zext<?>(v3931)
    t3 = zext<?>(v3940)
    t4 = (v4226 ^ v4224)
    t5 = (v4228 * v4224)
    t6 = (v4239 >> 0x3c)
    t7 = (v4248 >> 0x20)
    t8 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
    t9 = (v4257 ^ v4235)
   t10 = (v4289 * v4224)
   t11 = (v4302 ^ v4300)
   t12 = (v4304 * v4300)
   t13 = (v4315 >> 0x3c)
   t14 = (v4324 >> 0x20)
   t15 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t16 = (v4333 ^ v4311)
   t17 = (v4340 * v4300)
   t18 = (v4296 ^ v4347)
   t19 = (v4360 ^ v4358)
   t20 = (v4362 * v4358)
   t21 = (v4373 >> 0x3c)
   t22 = (v4382 >> 0x20)
   t23 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
   t24 = (v4398 + v4351)
   t25 = (v4391 ^ v4369)
   t26 = (v4408 * v4358)
   t27 = (v4415 ^ v4347)
   t28 = (v4428 ^ v4426)
   t29 = (v4430 * v4426)
   t30 = (v4441 >> 0x3c)
   t31 = (v4450 >> 0x20)
   t32 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t33 = (v4466 ^ v4419)
   t34 = (v4459 ^ v4437)
   t35 = (v4475 * v4426)
   t36 = (v4482 ^ v4347)
   t37 = (v4493 ^ v4486)
   t38 = (v4495 | v4468)
   t39 = concat(0x0, ((v4550 == 1) ? 0x1 : 0x0))
   t40 = (v3088 ^ v4554)
   t41 = (v4556 * v4554)
   t42 = (v4567 >> 0x3c)
   t43 = (v4576 >> 0x20)
   t44 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t45 = (v4585 ^ v4563)
   t46 = (v4605 * v4554)
   t47 = (v4612 ^ v4347)
   t48 = concat(0x0, ((v4638 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4695)
   t50 = (v4400 * v4696)
   t51 = (v4900 - v4859)
   t52 = concat(extract<63:8>(v4563), 0x0)
   t53 = (v4910 + v4859)
   t54 = (v5106 - v5098)
   t55 = (v5116 + v5108)
   t56 = (v5347 - v5130)
   t57 = (v5560 - v5130)
   t58 = (v5625 + v5575)
   t59 = (v5722 - v5714)
   t60 = (v5996 - v5130)
   t61 = (v6035 + v6027)
   t62 = (v5714 + v3027)
   t63 = (v6061 + v6053)
   t64 = concat(extract<63:8>(v6075), 0x1)
   t65 = concat(extract<63:8>(v6027), 0xea)
   t66 = concat(extract<63:8>(v6075), 0xeb)
   t67 = zext<?>(v6107)
   t68 = concat(extract<63:8>(v6108), 0xeb)
   t69 = (v6262 - v2792)
   t70 = (v6264 - v6255)
   t71 = (v6280 + v6272)
   t72 = (v6315 * v6317)
   t73 = (v6323 + v6319)
   t74 = (v6308 | v6317)
   t75 = (v6319 - v6333)
   t76 = (v6417 + v6409)
   t77 = (v6452 + v6444)
   t78 = (v6660 - v6653)
   t79 = (v6670 + v6662)
   t80 = (v6987 * v6980)
   t81 = (v6993 + v6989)
   t82 = (v6995 * v3118)
   t83 = (v7018 - v6839)
   t84 = (v7020 + v7028)
   t85 = (v7174 * v4696)
   t86 = (v7190 + v7182)
   t87 = (v7212 + v7204)
   t88 = (v7176 + v2792)
   t89 = (v7226 + v6333)
   t90 = (v7282 + v7274)
   t91 = (v7284 + v6075)
   t92 = (v7537 * v7535)
   t93 = (v7543 >> 0x20)
   t94 = (v7552 >> 0x3c)
   t95 = (v7545 >> (zext<64>(extract<7:0>(v7554)) & 0x3f))
   t96 = (v7561 ^ v7539)
   t97 = (v7568 * v7535)
   t98 = (v7575 ^ v7529)
   t99 = (v7586 * v7579)
  t100 = (v7592 ^ v7588)
  t101 = (v7594 * v7527)
  t102 = (v7605 * v7579)
  t103 = -(v7607)
  t104 = (v7623 * v7579)
  t105 = -(v7625)
  t106 = (v7641 * v7579)
  t107 = (v7647 ^ v7529)
  t108 = (v7649 ^ v7643)
  t109 = (v7531 * v7579)
  t110 = (v7683 - v7679)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2058)
  t133 = extract<55:48>(v2058)
  t134 = extract<47:40>(v2058)
  t135 = extract<39:32>(v2058)
  t136 = extract<31:24>(v2058)
  t137 = extract<23:16>(v2058)
  t138 = extract<15:8>(v2058)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2051)
  t147 = extract<55:48>(v2051)
  t148 = extract<47:40>(v2051)
  t149 = extract<39:32>(v2051)
  t150 = extract<31:24>(v2051)
  t151 = extract<23:16>(v2051)
  t152 = extract<15:8>(v2051)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2403)
  t175 = extract<55:48>(v2403)
  t176 = extract<47:40>(v2403)
  t177 = extract<39:32>(v2403)
  t178 = extract<31:24>(v2403)
  t179 = extract<23:16>(v2403)
  t180 = extract<15:8>(v2403)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v3058)
  t196 = extract<55:48>(v3058)
  t197 = extract<47:40>(v3058)
  t198 = extract<39:32>(v3058)
  t199 = extract<31:24>(v3058)
  t200 = extract<23:16>(v3058)
  t201 = extract<15:8>(v3058)
  t202 = extract<63:56>(v3075)
  t203 = extract<55:48>(v3075)
  t204 = extract<47:40>(v3075)
  t205 = extract<39:32>(v3075)
  t206 = extract<31:24>(v3075)
  t207 = extract<23:16>(v3075)
  t208 = extract<15:8>(v3075)
  t209 = extract<63:56>(v3092)
  t210 = extract<55:48>(v3092)
  t211 = extract<47:40>(v3092)
  t212 = extract<39:32>(v3092)
  t213 = extract<31:24>(v3092)
  t214 = extract<23:16>(v3092)
  t215 = extract<15:8>(v3092)
  t216 = extract<63:56>(v3118)
  t217 = extract<55:48>(v3118)
  t218 = extract<47:40>(v3118)
  t219 = extract<39:32>(v3118)
  t220 = extract<31:24>(v3118)
  t221 = extract<23:16>(v3118)
  t222 = extract<15:8>(v3118)
  t223 = extract<31:0>(v2059)
  t224 = extract<63:56>(v3152)
  t225 = extract<55:48>(v3152)
  t226 = extract<47:40>(v3152)
  t227 = extract<39:32>(v3152)
  t228 = extract<31:24>(v3152)
  t229 = extract<23:16>(v3152)
  t230 = extract<15:8>(v3152)
  t231 = (0x234b8043 - v3131)
  t232 = (v3931 + 0x7f7eda31)
  t233 = (v4616 - v4623)
  t234 = extract<7:0>(v2059)
  t235 = (extract<31:0>(v4642) & extract<31:0>(v4552))
  t236 = extract<63:56>(v4696)
  t237 = extract<55:48>(v4696)
  t238 = extract<47:40>(v4696)
  t239 = extract<39:32>(v4696)
  t240 = extract<31:24>(v4695)
  t241 = extract<23:16>(v4695)
  t242 = extract<15:8>(v4695)
  t243 = extract<63:56>(v6075)
  t244 = extract<55:48>(v6075)
  t245 = extract<47:40>(v6075)
  t246 = extract<39:32>(v6075)
  t247 = extract<31:24>(v6075)
  t248 = extract<23:16>(v6075)
  t249 = extract<15:8>(v6075)
  t250 = extract<31:0>(v6098)
  t251 = extract<63:56>(v6083)
  t252 = extract<55:48>(v6083)
  t253 = extract<47:40>(v6083)
  t254 = extract<39:32>(v6083)
  t255 = extract<31:24>(v6083)
  t256 = extract<23:16>(v6083)
  t257 = extract<15:8>(v6083)
  t258 = extract<63:56>(v6333)
  t259 = extract<55:48>(v6333)
  t260 = extract<47:40>(v6333)
  t261 = extract<39:32>(v6333)
  t262 = extract<31:24>(v6333)
  t263 = extract<23:16>(v6333)
  t264 = extract<15:8>(v6333)
  t265 = extract<63:56>(v7003)
  t266 = extract<55:48>(v7003)
  t267 = extract<47:40>(v7003)
  t268 = extract<39:32>(v7003)
  t269 = extract<31:24>(v7003)
  t270 = extract<23:16>(v7003)
  t271 = extract<15:8>(v7003)
  t272 = extract<63:56>(v7364)
  t273 = extract<55:48>(v7364)
  t274 = extract<47:40>(v7364)
  t275 = extract<39:32>(v7364)
  t276 = extract<31:24>(v7364)
  t277 = extract<23:16>(v7364)
  t278 = extract<15:8>(v7364)
  t279 = extract<63:56>(v7340)
  t280 = extract<55:48>(v7340)
  t281 = extract<47:40>(v7340)
  t282 = extract<39:32>(v7340)
  t283 = extract<31:24>(v7340)
  t284 = extract<23:16>(v7340)
  t285 = extract<15:8>(v7340)
  t286 = extract<63:56>(v7362)
  t287 = extract<55:48>(v7362)
  t288 = extract<47:40>(v7362)
  t289 = extract<39:32>(v7362)
  t290 = extract<31:24>(v7362)
  t291 = extract<23:16>(v7362)
  t292 = extract<15:8>(v7362)
  t293 = extract<63:56>(v7348)
  t294 = extract<55:48>(v7348)
  t295 = extract<47:40>(v7348)
  t296 = extract<39:32>(v7348)
  t297 = extract<31:24>(v7348)
  t298 = extract<23:16>(v7348)
  t299 = extract<15:8>(v7348)
  t300 = extract<63:56>(v7380)
  t301 = extract<55:48>(v7380)
  t302 = extract<47:40>(v7380)
  t303 = extract<39:32>(v7380)
  t304 = extract<31:24>(v7380)
  t305 = extract<23:16>(v7380)
  t306 = extract<15:8>(v7380)
  t307 = extract<63:56>(v7370)
  t308 = extract<55:48>(v7370)
  t309 = extract<47:40>(v7370)
  t310 = extract<39:32>(v7370)
  t311 = extract<31:24>(v7370)
  t312 = extract<23:16>(v7370)
  t313 = extract<15:8>(v7370)
  t314 = extract<63:56>(v7378)
  t315 = extract<55:48>(v7378)
  t316 = extract<47:40>(v7378)
  t317 = extract<39:32>(v7378)
  t318 = extract<31:24>(v7378)
  t319 = extract<23:16>(v7378)
  t320 = extract<15:8>(v7378)
  t321 = extract<7:0>(v7685)
  t322 = (0x2 * extract<7:0>(v7685))
  t323 = (0x3 * extract<7:0>(v7685))
  t324 = (0x4 * extract<7:0>(v7685))
  t325 = (0x5 * extract<7:0>(v7685))
  t326 = (0x6 * extract<7:0>(v7685))
  t327 = (0x7 * extract<7:0>(v7685))
  t328 = (0x8 * extract<7:0>(v7685))
  t329 = (0x9 * extract<7:0>(v7685))
  t330 = (0xa * extract<7:0>(v7685))
  t331 = (0xb * extract<7:0>(v7685))
  t332 = (0xc * extract<7:0>(v7685))
  t333 = (0xd * extract<7:0>(v7685))
  t334 = (0xe * extract<7:0>(v7685))
  t335 = (0xf * extract<7:0>(v7685))
  t336 = (0x10 * extract<7:0>(v7685))
  t337 = (0x11 * extract<7:0>(v7685))
  t338 = (0x12 * extract<7:0>(v7685))
  t339 = (0x13 * extract<7:0>(v7685))
  t340 = (0x14 * extract<7:0>(v7685))
  t341 = (0x15 * extract<7:0>(v7685))
  t342 = (0x16 * extract<7:0>(v7685))
  t343 = (0x17 * extract<7:0>(v7685))
  t344 = (0x18 * extract<7:0>(v7685))
  t345 = (0x19 * extract<7:0>(v7685))
  t346 = (0x1a * extract<7:0>(v7685))
  t347 = (0x1b * extract<7:0>(v7685))
  t348 = (0x1c * extract<7:0>(v7685))
  t349 = (0x1d * extract<7:0>(v7685))
  t350 = (0x1e * extract<7:0>(v7685))
  t351 = (0x1f * extract<7:0>(v7685))
  t352 = (0x20 * extract<7:0>(v7685))
  t353 = (0x21 * extract<7:0>(v7685))
  t354 = (0x22 * extract<7:0>(v7685))
  t355 = (0x23 * extract<7:0>(v7685))
  t356 = (0x24 * extract<7:0>(v7685))
  t357 = (0x25 * extract<7:0>(v7685))
  t358 = (0x26 * extract<7:0>(v7685))
  t359 = (0x27 * extract<7:0>(v7685))
  t360 = (0x28 * extract<7:0>(v7685))
  t361 = (0x29 * extract<7:0>(v7685))
  t362 = (0x2a * extract<7:0>(v7685))
  t363 = (0x2b * extract<7:0>(v7685))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14210f060: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f7bafe: mov rbp, rsp
    rbp = v2770;

    // 0x140f7bb08: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140f7bb14: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140f7bb3f: mov rsi, rcx
    rsi = v2838;

    // 0x140f7bb56: mov rcx, rdx
    rcx = v2792;

    // 0x140f7bb6c: imul rdx, rsi
    rdx = v2873;

    // 0x140f7bb70: mov r9, rsi
    r9 = v2840;

    // 0x140f7bbc0: add rax, rdi
    rax = v2887;

    // 0x140f7bbfb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f7bc03: sub rsi, rdi
    rsi = v3019;

    // 0x140f7bc13: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f7bc23: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140f7bc2c: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x140f7bc34: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f7bc3c: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140f7bc4b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f7bc57: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140f7bc66: mov edi, dword ptr [r12 + 0x158]
    rdi = t1;

    // 0x140f7bc78: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140f7bcaf: imul rdx, r9
    rdx = v3205;

    // 0x140f7bced: add rdx, rdi
    rdx = v3277;

    // 0x140f7bcf0: sub rax, rdi
    rax = v3269;

    // 0x140f7bd25: imul rdx, r9
    rdx = v3349;

    // 0x140f7bd29: mov r12, r9
    r12 = v2885;

    // 0x140f7bd67: add rax, rdi
    rax = v3423;

    // 0x140f7bd6a: sub r8, rdi
    r8 = v3415;

    // 0x140f7bd97: mov r8, rsi
    r8 = v3457;

    // 0x140f7bda7: mov r9, rsi
    r9 = v3485;

    // 0x140f7bde0: mov rdi, r11
    rdi = v3536;

    // 0x140f7bde3: sub rdi, r9
    rdi = v3559;

    // 0x140f7bdfe: add r9, rsi
    r9 = v3575;

    // 0x140f7be01: add r9, rdi
    r9 = v3569;

    // 0x140f7be08: mov rsi, r14
    rsi = v3000;

    // 0x140f7be2c: mov r14, r12
    r14 = v3361;

    // 0x140f7be2f: imul rdx, r12
    rdx = v3646;

    // 0x140f7be6d: add rdx, rdi
    rdx = v3720;

    // 0x140f7be74: sub rax, rdi
    rax = v3712;

    // 0x140f7bea1: imul rdx, r14
    rdx = v3788;

    // 0x140f7bee3: add rdx, r8
    rdx = v3871;

    // 0x140f7beea: sub rax, r8
    rax = v3863;

    // 0x140f7bf03: mov eax, dword ptr [rbp - 0x10]
    rax = t1;

    // 0x140f7bf06: sub edi, eax
    rdi = t2;

    // 0x140f7bf08: add edi, 0x7f7eda31
    rdi = t3;

    // 0x140f7bf11: add edi, eax
    rdi = t1;

    // 0x140f7bf30: imul r11, r14
    r11 = v3980;

    // 0x140f7bf72: add r13, r14
    r13 = v4044;

    // 0x140f7bf79: sub rax, r14
    rax = v4052;

    // 0x140f7bfcb: sub r14, r11
    r14 = v4172;

    // 0x140f7bfdf: add rcx, r11
    rcx = v4198;

    // 0x140f7bff9: mov r13, rbx
    r13 = v3088;

    // 0x140f7bffc: xor r13, r11
    r13 = t4;

    // 0x140f7bfff: imul r13, r11
    r13 = t5;

    // 0x140f7c003: mov rcx, r13
    rcx = v4235;

    // 0x140f7c006: shr rcx, 0x3c
    rcx = t6;

    // 0x140f7c00a: mov r14, r13
    r14 = v4235;

    // 0x140f7c00d: shr r14, 0x20
    r14 = t7;

    // 0x140f7c011: shr r14, cl
    r14 = t8;

    // 0x140f7c014: mov r15, rsi
    r15 = v3614;

    // 0x140f7c01b: add rdx, rax
    rdx = v4216;

    // 0x140f7c022: xor r14, r13
    r14 = t9;

    // 0x140f7c025: imul r14, r11
    r14 = t10;

    // 0x140f7c033: mov r13, rbx
    r13 = v3088;

    // 0x140f7c036: xor r13, rax
    r13 = t11;

    // 0x140f7c039: imul r13, rax
    r13 = t12;

    // 0x140f7c03d: mov rcx, r13
    rcx = v4311;

    // 0x140f7c040: shr rcx, 0x3c
    rcx = t13;

    // 0x140f7c044: mov r11, r13
    r11 = v4311;

    // 0x140f7c047: shr r11, 0x20
    r11 = t14;

    // 0x140f7c04b: shr r11, cl
    r11 = t15;

    // 0x140f7c04e: xor r11, r13
    r11 = t16;

    // 0x140f7c051: imul r11, rax
    r11 = t17;

    // 0x140f7c055: xor r14, r11
    r14 = t18;

    // 0x140f7c062: mov rsi, rbx
    rsi = v3088;

    // 0x140f7c065: xor rsi, rdx
    rsi = t19;

    // 0x140f7c068: imul rsi, rdx
    rsi = t20;

    // 0x140f7c06c: mov rcx, rsi
    rcx = v4369;

    // 0x140f7c06f: shr rcx, 0x3c
    rcx = t21;

    // 0x140f7c073: mov rax, rsi
    rax = v4369;

    // 0x140f7c076: shr rax, 0x20
    rax = t22;

    // 0x140f7c07a: shr rax, cl
    rax = t23;

    // 0x140f7c087: add r13, r14
    r13 = t24;

    // 0x140f7c08a: xor rax, rsi
    rax = t25;

    // 0x140f7c08d: imul rax, rdx
    rax = t26;

    // 0x140f7c091: xor rax, r11
    rax = t27;

    // 0x140f7c09e: mov rsi, rbx
    rsi = v3088;

    // 0x140f7c0a1: xor rsi, rdx
    rsi = t28;

    // 0x140f7c0a4: imul rsi, rdx
    rsi = t29;

    // 0x140f7c0a8: mov rcx, rsi
    rcx = v4437;

    // 0x140f7c0ab: shr rcx, 0x3c
    rcx = t30;

    // 0x140f7c0af: mov r14, rsi
    r14 = v4437;

    // 0x140f7c0b2: shr r14, 0x20
    r14 = t31;

    // 0x140f7c0b6: shr r14, cl
    r14 = t32;

    // 0x140f7c0c3: xor rcx, rax
    rcx = t33;

    // 0x140f7c0c6: xor r14, rsi
    r14 = t34;

    // 0x140f7c0c9: imul r14, rdx
    r14 = t35;

    // 0x140f7c0cd: xor r14, r11
    r14 = t36;

    // 0x140f7c0da: xor rax, r14
    rax = t37;

    // 0x140f7c0ec: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4104;

    // 0x140f7c0fb: or rax, rcx
    rax = t38;

    // 0x140f7c0fe: sete r14b
    r14 = t39;

    // 0x140f7c10c: xor rbx, rax
    rbx = t40;

    // 0x140f7c10f: imul rbx, rax
    rbx = t41;

    // 0x140f7c113: mov rcx, rbx
    rcx = v4563;

    // 0x140f7c116: shr rcx, 0x3c
    rcx = t42;

    // 0x140f7c11a: mov rdx, rbx
    rdx = v4563;

    // 0x140f7c11d: shr rdx, 0x20
    rdx = t43;

    // 0x140f7c121: shr rdx, cl
    rdx = t44;

    // 0x140f7c124: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3732;

    // 0x140f7c12c: xor rdx, rbx
    rdx = t45;

    // 0x140f7c12f: imul rdx, rax
    rdx = t46;

    // 0x140f7c133: xor rdx, r11
    rdx = t47;

    // 0x140f7c145: sete cl
    rcx = t48;

    // 0x140f7c148: mov r9, rcx
    r9 = v4640;

    // 0x140f7c155: mov r12, qword ptr [rbp - 0x20]
    r12 = v3165;

    // 0x140f7c159: mov rdx, r12
    rdx = v4646;

    // 0x140f7c15c: xor rdx, rax
    rdx = v4644;

    // 0x140f7c163: mov rcx, rdx
    rcx = v4657;

    // 0x140f7c16a: mov rsi, rdx
    rsi = v4657;

    // 0x140f7c174: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3883;

    // 0x140f7c17c: and r9d, r14d
    r9 = t49;

    // 0x140f7c194: mov rdi, r12
    rdi = v4646;

    // 0x140f7c197: xor rdi, rdx
    rdi = v4725;

    // 0x140f7c19e: mov rcx, rdi
    rcx = v4736;

    // 0x140f7c1a5: mov rax, rdi
    rax = v4736;

    // 0x140f7c1c3: mov rdi, r12
    rdi = v4646;

    // 0x140f7c1c6: xor rdi, rdx
    rdi = v4783;

    // 0x140f7c1cd: mov rcx, rdi
    rcx = v4794;

    // 0x140f7c1d4: mov r8, rdi
    r8 = v4794;

    // 0x140f7c202: imul r13, r9
    r13 = t50;

    // 0x140f7c206: mov r15, r10
    r15 = v2805;

    // 0x140f7c215: mov r10, qword ptr [rbp - 0x18]
    r10 = v3654;

    // 0x140f7c22a: sub rdx, r13
    rdx = t51;

    // 0x140f7c22d: imul rdx, rdi
    rdx = v4902;

    // 0x140f7c234: sete bl
    rbx = t52;

    // 0x140f7c241: mov rdi, r12
    rdi = v4646;

    // 0x140f7c244: xor rdi, rsi
    rdi = v4923;

    // 0x140f7c24b: mov rcx, rdi
    rcx = v4934;

    // 0x140f7c252: mov r8, rdi
    r8 = v4934;

    // 0x140f7c27c: mov r8, rsi
    r8 = v5005;

    // 0x140f7c289: mov rdi, r12
    rdi = v4646;

    // 0x140f7c28c: xor rdi, rsi
    rdi = v5009;

    // 0x140f7c293: mov rcx, rdi
    rcx = v5020;

    // 0x140f7c29a: mov r11, rdi
    r11 = v5020;

    // 0x140f7c2c0: add rdx, r13
    rdx = t53;

    // 0x140f7c2c3: mov rax, r11
    rax = v5080;

    // 0x140f7c2c6: sub rax, rdx
    rax = t54;

    // 0x140f7c2d3: add r14, rax
    r14 = t55;

    // 0x140f7c2da: add r14, rdx
    r14 = v5098;

    // 0x140f7c2e7: mov r8, r12
    r8 = v4646;

    // 0x140f7c2ea: mov rdi, r12
    rdi = v4646;

    // 0x140f7c2ed: xor rdi, rsi
    rdi = v5138;

    // 0x140f7c2f4: mov rcx, rdi
    rcx = v5151;

    // 0x140f7c2fb: mov rdx, rdi
    rdx = v5151;

    // 0x140f7c30f: mov rbx, r12
    rbx = v4646;

    // 0x140f7c312: xor rbx, r11
    rbx = v5180;

    // 0x140f7c319: mov rcx, rbx
    rcx = v5191;

    // 0x140f7c320: mov rax, rbx
    rax = v5191;

    // 0x140f7c352: mov rdi, r12
    rdi = v4646;

    // 0x140f7c355: xor rdi, rdx
    rdi = v5258;

    // 0x140f7c35c: mov rcx, rdi
    rcx = v5269;

    // 0x140f7c363: mov r11, rdi
    r11 = v5269;

    // 0x140f7c38b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2920;

    // 0x140f7c39c: sub r13, r14
    r13 = t56;

    // 0x140f7c3bd: mov rdi, r8
    rdi = v5140;

    // 0x140f7c3c0: xor rdi, rsi
    rdi = v5383;

    // 0x140f7c3c7: mov rcx, rdi
    rcx = v5394;

    // 0x140f7c3ce: mov r11, rdi
    r11 = v5394;

    // 0x140f7c3d8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4075;

    // 0x140f7c3dc: mov r9, qword ptr [rbp - 0x10]
    r9 = v4523;

    // 0x140f7c3e0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4270;

    // 0x140f7c414: mov r9, rsi
    r9 = v5491;

    // 0x140f7c425: xor r8, rsi
    r8 = v5511;

    // 0x140f7c42c: mov rcx, r8
    rcx = v5520;

    // 0x140f7c433: mov rdx, r8
    rdx = v5520;

    // 0x140f7c447: sub rdx, r14
    rdx = t57;

    // 0x140f7c44a: sub rdx, r13
    rdx = v5567;

    // 0x140f7c457: mov r8, qword ptr [rbp - 0x70]
    r8 = v3105;

    // 0x140f7c45b: mov r11, r8
    r11 = v5585;

    // 0x140f7c45e: xor r11, rsi
    r11 = v5583;

    // 0x140f7c465: mov rcx, r11
    rcx = v5596;

    // 0x140f7c46c: mov rdi, r11
    rdi = v5596;

    // 0x140f7c480: add r10, rdx
    r10 = t58;

    // 0x140f7c494: mov rsi, r8
    rsi = v5585;

    // 0x140f7c497: xor rsi, rdx
    rsi = v5646;

    // 0x140f7c49e: mov rcx, rsi
    rcx = v5657;

    // 0x140f7c4a5: mov r11, rsi
    r11 = v5657;

    // 0x140f7c4ba: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4264;

    // 0x140f7c4ca: add rsi, r14
    rsi = v5130;

    // 0x140f7c4d7: sub r15, rsi
    r15 = t59;

    // 0x140f7c506: mov rax, r8
    rax = v5585;

    // 0x140f7c509: xor rax, r11
    rax = v5775;

    // 0x140f7c510: mov rcx, rax
    rcx = v5786;

    // 0x140f7c517: mov rbx, rax
    rbx = v5786;

    // 0x140f7c54a: mov rax, r8
    rax = v5585;

    // 0x140f7c54d: xor rax, r11
    rax = v5859;

    // 0x140f7c554: mov rcx, rax
    rcx = v5870;

    // 0x140f7c55b: mov rbx, rax
    rbx = v5870;

    // 0x140f7c586: mov r11, rax
    r11 = v5931;

    // 0x140f7c593: xor r8, rax
    r8 = v5940;

    // 0x140f7c59a: mov rcx, r8
    rcx = v5949;

    // 0x140f7c5a1: mov rbx, r8
    rbx = v5949;

    // 0x140f7c5b8: sub rbx, r14
    rbx = t60;

    // 0x140f7c5bb: sub rbx, r13
    rbx = v6003;

    // 0x140f7c5be: sub rbx, r10
    rbx = v6011;

    // 0x140f7c5c1: sub rbx, r15
    rbx = v6019;

    // 0x140f7c5ce: add rax, rbx
    rax = t61;

    // 0x140f7c5d1: add rsi, qword ptr [rbp - 0x78]
    rsi = t62;

    // 0x140f7c5d5: add rsi, r15
    rsi = v6045;

    // 0x140f7c5e2: add rcx, rsi
    rcx = t63;

    // 0x140f7c5e9: add rcx, rax
    rcx = v6063;

    // 0x140f7c5ec: mov rdi, rcx
    rdi = v6075;

    // 0x140f7c5f3: mov cl, byte ptr [rbp - 2]
    rcx = t64;

    // 0x140f7c5f6: mov bl, byte ptr [rbp - 1]
    rbx = t65;

    // 0x140f7c5f9: or cl, bl
    rcx = t66;

    // 0x140f7c5fb: mov eax, ebx
    rax = t67;

    // 0x140f7c600: or al, dl
    rax = t68;

    // 0x140f7c602: and al, cl
    rax = t68;

    // 0x140f7c604: or bl, byte ptr [rbp - 0x68]
    rbx = t65;

    // 0x140f7c607: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3058;

    // 0x140f7c60e: mov r9, qword ptr [rbp - 0x20]
    r9 = v3165;

    // 0x140f7c612: sub rsi, r9
    rsi = v6133;

    // 0x140f7c61b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5051;

    // 0x140f7c61f: or rbx, r8
    rbx = v6154;

    // 0x140f7c626: setne cl
    rcx = t64;

    // 0x140f7c629: or cl, dl
    rcx = t64;

    // 0x140f7c62b: and cl, al
    rcx = t64;

    // 0x140f7c637: mov r12, r11
    r12 = v5978;

    // 0x140f7c63e: add rcx, r9
    rcx = v6135;

    // 0x140f7c641: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x140f7c65a: mov r14, qword ptr [rbp - 0x80]
    r14 = v4863;

    // 0x140f7c661: mov rax, qword ptr [rbp - 0x58]
    rax = v3075;

    // 0x140f7c665: sub rax, qword ptr [rbp - 0x30]
    rax = t69;

    // 0x140f7c669: sub rax, rsi
    rax = t70;

    // 0x140f7c676: add rdi, rax
    rdi = t71;

    // 0x140f7c68a: mov r10, rax
    r10 = v6292;

    // 0x140f7c68d: mov r11, qword ptr [rbp - 0x10]
    r11 = v5732;

    // 0x140f7c691: mov rdx, r11
    rdx = v6302;

    // 0x140f7c694: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4882;

    // 0x140f7c698: or rdx, rcx
    rdx = v6306;

    // 0x140f7c6a5: mov rax, qword ptr [rbp - 0x28]
    rax = v4696;

    // 0x140f7c6a9: imul r15, rax
    r15 = t72;

    // 0x140f7c6b7: add r9, r15
    r9 = t73;

    // 0x140f7c6ba: imul r9, rcx
    r9 = v6325;

    // 0x140f7c6c2: or rdx, rax
    rdx = t74;

    // 0x140f7c6c5: or rdx, r12
    rdx = v6348;

    // 0x140f7c6c8: mov rax, r8
    rax = v6154;

    // 0x140f7c6cb: or rdx, r8
    rdx = v6355;

    // 0x140f7c6d6: sub r15, r9
    r15 = t75;

    // 0x140f7c6e1: sub r15, rax
    r15 = v6386;

    // 0x140f7c6ee: add rcx, r15
    rcx = t76;

    // 0x140f7c6f1: mov rax, qword ptr [rbp - 0x90]
    rax = v5357;

    // 0x140f7c700: sub r15, rcx
    r15 = v6409;

    // 0x140f7c70d: add rcx, r15
    rcx = t77;

    // 0x140f7c710: mov r9, qword ptr [rbp - 0x48]
    r9 = v5491;

    // 0x140f7c71c: or r9, rax
    r9 = v6427;

    // 0x140f7c71f: mov r8, rbx
    r8 = v6156;

    // 0x140f7c733: add rsi, r8
    rsi = v6255;

    // 0x140f7c75a: sub r10, rax
    r10 = v6540;

    // 0x140f7c76a: sub rdi, r8
    rdi = v6282;

    // 0x140f7c76d: sub rdi, rax
    rdi = v6566;

    // 0x140f7c774: add rsi, rax
    rsi = v6582;

    // 0x140f7c77b: sub rdi, rcx
    rdi = v6574;

    // 0x140f7c77e: add rsi, rcx
    rsi = v6590;

    // 0x140f7c792: add rax, rdi
    rax = v6620;

    // 0x140f7c7a6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3092;

    // 0x140f7c7ad: sub rsi, rax
    rsi = t78;

    // 0x140f7c7ba: add rcx, rsi
    rcx = t79;

    // 0x140f7c7bd: mov rsi, rbx
    rsi = v6156;

    // 0x140f7c7d1: add rax, rsi
    rax = v6653;

    // 0x140f7c7f8: sub rdi, r8
    rdi = v6734;

    // 0x140f7c808: sub rcx, rsi
    rcx = v6672;

    // 0x140f7c80b: sub rcx, r8
    rcx = v6760;

    // 0x140f7c80e: add r8, rax
    r8 = v6695;

    // 0x140f7c815: sub rcx, r10
    rcx = v6768;

    // 0x140f7c818: add r8, r10
    r8 = v6776;

    // 0x140f7c82c: add rax, rcx
    rax = v6806;

    // 0x140f7c836: mov r8, qword ptr [rbp - 0x70]
    r8 = v3105;

    // 0x140f7c83a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3481;

    // 0x140f7c851: mov rcx, rbx
    rcx = v6156;

    // 0x140f7c858: mov rax, qword ptr [rbp - 0xc0]
    rax = v3485;

    // 0x140f7c85f: mov rsi, rax
    rsi = v6865;

    // 0x140f7c862: sub rsi, rcx
    rsi = v6867;

    // 0x140f7c869: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3536;

    // 0x140f7c870: mov rdi, r11
    rdi = v6881;

    // 0x140f7c873: sub rdi, rcx
    rdi = v6883;

    // 0x140f7c876: sub rdi, rsi
    rdi = v6885;

    // 0x140f7c879: sub r8, rcx
    r8 = v6851;

    // 0x140f7c87c: sub r8, rsi
    r8 = v6901;

    // 0x140f7c87f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3575;

    // 0x140f7c886: add rcx, r10
    rcx = v6917;

    // 0x140f7c889: add rcx, rsi
    rcx = v6877;

    // 0x140f7c88c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5732;

    // 0x140f7c894: sub r8, rdi
    r8 = v6909;

    // 0x140f7c897: add rcx, rdi
    rcx = v6937;

    // 0x140f7c89e: add rcx, r8
    rcx = v6957;

    // 0x140f7c8a8: or rdx, r9
    rdx = v6364;

    // 0x140f7c8b5: imul rcx, rdx
    rcx = t80;

    // 0x140f7c8c3: add rdx, rcx
    rdx = t81;

    // 0x140f7c8c6: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t82;

    // 0x140f7c8d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3152;

    // 0x140f7c8dc: sub rcx, r14
    rcx = t83;

    // 0x140f7c8e9: add rcx, rdx
    rcx = t84;

    // 0x140f7c8f0: sub rax, rbx
    rax = v6865;

    // 0x140f7c8f7: sub r11, rbx
    r11 = v6881;

    // 0x140f7c8fa: sub rcx, rbx
    rcx = v7030;

    // 0x140f7c8fd: add rbx, r10
    rbx = v6917;

    // 0x140f7c900: sub r11, rax
    r11 = v7054;

    // 0x140f7c903: sub rcx, rax
    rcx = v7062;

    // 0x140f7c906: add rbx, rax
    rbx = v7050;

    // 0x140f7c90d: sub rcx, r11
    rcx = v7086;

    // 0x140f7c910: add rbx, r11
    rbx = v7102;

    // 0x140f7c917: add rbx, rcx
    rbx = v7122;

    // 0x140f7c92f: add rax, qword ptr [rbp - 0x60]
    rax = v7147;

    // 0x140f7c944: imul rax, qword ptr [rbp - 0x28]
    rax = t85;

    // 0x140f7c949: mov r8, qword ptr [rbp - 0x58]
    r8 = v6464;

    // 0x140f7c94d: sub r15, r8
    r15 = v6444;

    // 0x140f7c95a: add rcx, r15
    rcx = t86;

    // 0x140f7c961: sub r15, rcx
    r15 = v7182;

    // 0x140f7c96e: add rdx, r15
    rdx = t87;

    // 0x140f7c975: add rax, qword ptr [rbp - 0x30]
    rax = t88;

    // 0x140f7c979: add rax, qword ptr [rbp - 0x20]
    rax = t89;

    // 0x140f7c97d: add rax, qword ptr [rbp - 0x18]
    rax = v7234;

    // 0x140f7c981: add rax, qword ptr [rbp - 0x68]
    rax = v7242;

    // 0x140f7c985: add rax, r8
    rax = v7250;

    // 0x140f7c988: add rax, rcx
    rax = v7258;

    // 0x140f7c98b: add rax, rdx
    rax = v7266;

    // 0x140f7c998: add rcx, rax
    rcx = t90;

    // 0x140f7c99b: add rcx, qword ptr [rbp - 0x40]
    rcx = t91;

    // 0x140f7c99f: mov r12, r13
    r12 = v6227;

    // 0x140f7c9a9: pop rbp
    rbp = v2057;

    // 0x140432d9b: mov rsp, r12
    rsp = v7300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6219;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6632;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v6818;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6961;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7003;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7126;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7358;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7334;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7328;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t1;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3118;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7529;

    // 0x1401c0827: imul r8, rdx
    r8 = t92;

    // 0x1401c082b: mov r13, r8
    r13 = v7539;

    // 0x1401c082e: shr r13, 0x20
    r13 = t93;

    // 0x1401c0832: mov rcx, r8
    rcx = v7539;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t94;

    // 0x1401c0839: shr r13, cl
    r13 = t95;

    // 0x1401c083c: xor r13, r8
    r13 = t96;

    // 0x1401c083f: imul r13, rdx
    r13 = t97;

    // 0x1401c0843: xor r13, rbx
    r13 = t98;

    // 0x1401c0850: imul rcx, r13
    rcx = t99;

    // 0x1401c085e: xor r14, rcx
    r14 = t100;

    // 0x1401c0861: imul r14, rax
    r14 = t101;

    // 0x1401c086f: imul rax, r13
    rax = t102;

    // 0x1401c087a: neg rax
    rax = t103;

    // 0x1401c088b: imul rax, r13
    rax = t104;

    // 0x1401c0896: neg rax
    rax = t105;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t106;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t107;

    // 0x1401c08b8: xor rbp, rax
    rbp = t108;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7621;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t109;

    // 0x1401c08d0: sub rax, r12
    rax = t110;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7656;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee77 = t118;
    *(uint8_t*)0x7fff001fee76 = t119;
    *(uint8_t*)0x7fff001fee75 = t120;
    *(uint8_t*)0x7fff001fee74 = t121;
    *(uint8_t*)0x7fff001fee73 = t122;
    *(uint8_t*)0x7fff001fee72 = t123;
    *(uint8_t*)0x7fff001fee71 = t124;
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
    *(uint8_t*)0x7fff001fee97 = t125;
    *(uint8_t*)0x7fff001fee96 = t126;
    *(uint8_t*)0x7fff001fee95 = t127;
    *(uint8_t*)0x7fff001fee94 = t128;
    *(uint8_t*)0x7fff001fee93 = t129;
    *(uint8_t*)0x7fff001fee92 = t130;
    *(uint8_t*)0x7fff001fee91 = t131;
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
    *(uint8_t*)0x7fff001feecf = t132;
    *(uint8_t*)0x7fff001feece = t133;
    *(uint8_t*)0x7fff001feecd = t134;
    *(uint8_t*)0x7fff001feecc = t135;
    *(uint8_t*)0x7fff001feecb = t136;
    *(uint8_t*)0x7fff001feeca = t137;
    *(uint8_t*)0x7fff001feec9 = t138;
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
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001fef2f = t146;
    *(uint8_t*)0x7fff001fef2e = t147;
    *(uint8_t*)0x7fff001fef2d = t148;
    *(uint8_t*)0x7fff001fef2c = t149;
    *(uint8_t*)0x7fff001fef2b = t150;
    *(uint8_t*)0x7fff001fef2a = t151;
    *(uint8_t*)0x7fff001fef29 = t152;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t153;
    *(uint8_t*)0x7fff001fef3e = t154;
    *(uint8_t*)0x7fff001fef3d = t155;
    *(uint8_t*)0x7fff001fef3c = t156;
    *(uint8_t*)0x7fff001fef3b = t157;
    *(uint8_t*)0x7fff001fef3a = t158;
    *(uint8_t*)0x7fff001fef39 = t159;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t160;
    *(uint8_t*)0x7fff001fef46 = t161;
    *(uint8_t*)0x7fff001fef45 = t162;
    *(uint8_t*)0x7fff001fef44 = t163;
    *(uint8_t*)0x7fff001fef43 = t164;
    *(uint8_t*)0x7fff001fef42 = t165;
    *(uint8_t*)0x7fff001fef41 = t166;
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
    *(uint8_t*)0x7fff001fef67 = t167;
    *(uint8_t*)0x7fff001fef66 = t168;
    *(uint8_t*)0x7fff001fef65 = t169;
    *(uint8_t*)0x7fff001fef64 = t170;
    *(uint8_t*)0x7fff001fef63 = t171;
    *(uint8_t*)0x7fff001fef62 = t172;
    *(uint8_t*)0x7fff001fef61 = t173;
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
    *(uint8_t*)0x7fff001fef97 = t174;
    *(uint8_t*)0x7fff001fef96 = t175;
    *(uint8_t*)0x7fff001fef95 = t176;
    *(uint8_t*)0x7fff001fef94 = t177;
    *(uint8_t*)0x7fff001fef93 = t178;
    *(uint8_t*)0x7fff001fef92 = t179;
    *(uint8_t*)0x7fff001fef91 = t180;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t181;
    *(uint8_t*)0x7fff001fef9e = t182;
    *(uint8_t*)0x7fff001fef9d = t183;
    *(uint8_t*)0x7fff001fef9c = t184;
    *(uint8_t*)0x7fff001fef9b = t185;
    *(uint8_t*)0x7fff001fef9a = t186;
    *(uint8_t*)0x7fff001fef99 = t187;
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
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a65c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14210f071: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14210f082: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f7bafd: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f7bb10: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140f7bb26: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe627871f3e8d9ab;

    // 0x140f7bb39: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe627871f3e8d9ac;

    // 0x140f7bb81: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd995c3ac29cf38a5;

    // 0x140f7bb95: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xd995c3ac29cf38a6;

    // 0x140f7bbcd: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xa7a2d2ee255d1703;

    // 0x140f7bbd0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140f7bbe1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xa7a2d2ee255d1704;

    // 0x140f7bbff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1f;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x1f;
    *(uint8_t*)0x7fff001fedbb = 0x5a;
    *(uint8_t*)0x7fff001fedba = 0x67;
    *(uint8_t*)0x7fff001fedb9 = 0x98;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x140f7bc18: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t195;
    *(uint8_t*)0x7fff001fed96 = t196;
    *(uint8_t*)0x7fff001fed95 = t197;
    *(uint8_t*)0x7fff001fed94 = t198;
    *(uint8_t*)0x7fff001fed93 = t199;
    *(uint8_t*)0x7fff001fed92 = t200;
    *(uint8_t*)0x7fff001fed91 = t201;
    *(uint64_t*)0x7fff001fed90 = v3058;

    // 0x140f7bc28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t202;
    *(uint8_t*)0x7fff001fedde = t203;
    *(uint8_t*)0x7fff001feddd = t204;
    *(uint8_t*)0x7fff001feddc = t205;
    *(uint8_t*)0x7fff001feddb = t206;
    *(uint8_t*)0x7fff001fedda = t207;
    *(uint8_t*)0x7fff001fedd9 = t208;
    *(uint64_t*)0x7fff001fedd8 = v3075;

    // 0x140f7bc44: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t209;
    *(uint8_t*)0x7fff001fed66 = t210;
    *(uint8_t*)0x7fff001fed65 = t211;
    *(uint8_t*)0x7fff001fed64 = t212;
    *(uint8_t*)0x7fff001fed63 = t213;
    *(uint8_t*)0x7fff001fed62 = t214;
    *(uint8_t*)0x7fff001fed61 = t215;
    *(uint64_t*)0x7fff001fed60 = v3092;

    // 0x140f7bc53: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3105;

    // 0x140f7bc5f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t216;
    *(uint8_t*)0x7fff001fed5e = t217;
    *(uint8_t*)0x7fff001fed5d = t218;
    *(uint8_t*)0x7fff001fed5c = t219;
    *(uint8_t*)0x7fff001fed5b = t220;
    *(uint8_t*)0x7fff001fed5a = t221;
    *(uint8_t*)0x7fff001fed59 = t222;
    *(uint64_t*)0x7fff001fed58 = v3118;

    // 0x140f7bc66: mov edi, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t223;

    // 0x140f7bc6e: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
    *(uint32_t*)0x7fff001fee20 = v3131;

    // 0x140f7bc71: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140f7bc80: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t224;
    *(uint8_t*)0x7fff001fed56 = t225;
    *(uint8_t*)0x7fff001fed55 = t226;
    *(uint8_t*)0x7fff001fed54 = t227;
    *(uint8_t*)0x7fff001fed53 = t228;
    *(uint8_t*)0x7fff001fed52 = t229;
    *(uint8_t*)0x7fff001fed51 = t230;
    *(uint64_t*)0x7fff001fed50 = v3152;

    // 0x140f7bc8b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3165;

    // 0x140f7bd04: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001ff03f = t216;
    *(uint8_t*)0x7fff001ff03e = t217;
    *(uint8_t*)0x7fff001ff03d = t218;
    *(uint8_t*)0x7fff001ff03c = t219;
    *(uint8_t*)0x7fff001ff03b = t220;
    *(uint8_t*)0x7fff001ff03a = t221;
    *(uint8_t*)0x7fff001ff039 = t222;
    *(uint64_t*)0x7fff001ff038 = v3118;

    // 0x140f7bdaa: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x67;
    *(uint8_t*)0x7fff001fed76 = 0xc5;
    *(uint8_t*)0x7fff001fed75 = 0xe2;
    *(uint8_t*)0x7fff001fed74 = 0x1a;
    *(uint8_t*)0x7fff001fed73 = 0x74;
    *(uint8_t*)0x7fff001fed72 = 0x19;
    *(uint8_t*)0x7fff001fed71 = 0x61;
    *(uint64_t*)0x7fff001fed70 = v3485;

    // 0x140f7bdbe: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xb1;
    *(uint8_t*)0x7fff001fed86 = 0x39;
    *(uint8_t*)0x7fff001fed85 = 0x24;
    *(uint8_t*)0x7fff001fed84 = 0xbf;
    *(uint8_t*)0x7fff001fed83 = 0x9c;
    *(uint8_t*)0x7fff001fed82 = 0x17;
    *(uint8_t*)0x7fff001fed81 = 0x8d;
    *(uint64_t*)0x7fff001fed80 = v3481;

    // 0x140f7bdd5: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x77;
    *(uint8_t*)0x7fff001fed6e = 0x8a;
    *(uint8_t*)0x7fff001fed6d = 0x50;
    *(uint8_t*)0x7fff001fed6c = 0xc6;
    *(uint8_t*)0x7fff001fed6b = 0x9f;
    *(uint8_t*)0x7fff001fed6a = 0x47;
    *(uint8_t*)0x7fff001fed69 = 0x9b;
    *(uint64_t*)0x7fff001fed68 = v3536;

    // 0x140f7bdf7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x140f7be0b: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3602;

    // 0x140f7be70: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3732;

    // 0x140f7bea5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3654;

    // 0x140f7bee6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3883;

    // 0x140f7bf06: sub edi, eax
    *(bytes<0>*)<sym> = t231;

    // 0x140f7bf08: add edi, 0x7f7eda31
    *(bytes<0>*)<sym> = t232;

    // 0x140f7bf6a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2920;

    // 0x140f7bf75: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4075;

    // 0x140f7bf89: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4104;

    // 0x140f7c01e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4270;

    // 0x140f7c0dd: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4264;

    // 0x140f7c0f4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4523;

    // 0x140f7c128: mov qword ptr [r12 + rcx], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3602;

    // 0x140f7c142: cmp rdx, rax
    *(bytes<0>*)<sym> = t233;

    // 0x140f7c178: mov dword ptr [r8 + rcx], edi
    *(uint8_t*)0x7fff001ff023 = t185;
    *(uint8_t*)0x7fff001ff022 = t186;
    *(uint8_t*)0x7fff001ff021 = t187;
    *(uint8_t*)0x7fff001ff020 = t234;
    *(uint32_t*)0x7fff001ff020 = v3131;

    // 0x140f7c17c: and r9d, r14d
    *(bytes<0>*)<sym> = t235;

    // 0x140f7c17f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t236;
    *(uint8_t*)0x7fff001fee0e = t237;
    *(uint8_t*)0x7fff001fee0d = t238;
    *(uint8_t*)0x7fff001fee0c = t239;
    *(uint8_t*)0x7fff001fee0b = t240;
    *(uint8_t*)0x7fff001fee0a = t241;
    *(uint8_t*)0x7fff001fee09 = t242;
    *(uint64_t*)0x7fff001fee08 = v4696;

    // 0x140f7c20f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xea;

    // 0x140f7c21c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4882;

    // 0x140f7c275: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9978eefdbd81c534;

    // 0x140f7c2ab: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5051;

    // 0x140f7c2b9: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x1a;
    *(uint8_t*)0x7fff001fed9c = 0xdc;
    *(uint8_t*)0x7fff001fed9b = 0x66;
    *(uint8_t*)0x7fff001fed9a = 0x9e;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v5080;

    // 0x140f7c384: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x6f;
    *(uint8_t*)0x7fff001fedb6 = 0x7e;
    *(uint8_t*)0x7fff001fedb5 = 0xb5;
    *(uint8_t*)0x7fff001fedb4 = 0xf1;
    *(uint8_t*)0x7fff001fedb3 = 0x8c;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0x73;
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x140f7c3a2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5357;

    // 0x140f7c3e4: mov qword ptr [r9 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5427;

    // 0x140f7c402: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5467;

    // 0x140f7c417: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5491;

    // 0x140f7c4dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5732;

    // 0x140f7c4f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6379d8759a7b5210;

    // 0x140f7c53a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x70e593bfe9e634db;

    // 0x140f7c579: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x45b800b5748e81a3;

    // 0x140f7c5ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t243;
    *(uint8_t*)0x7fff001fedf6 = t244;
    *(uint8_t*)0x7fff001fedf5 = t245;
    *(uint8_t*)0x7fff001fedf4 = t246;
    *(uint8_t*)0x7fff001fedf3 = t247;
    *(uint8_t*)0x7fff001fedf2 = t248;
    *(uint8_t*)0x7fff001fedf1 = t249;
    *(uint64_t*)0x7fff001fedf0 = v6075;

    // 0x140f7c5fb: mov eax, ebx
    *(bytes<0>*)<sym> = t250;

    // 0x140f7c622: or qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0xfe;
    *(uint8_t*)0x7fff001fedfe = 0xfb;
    *(uint8_t*)0x7fff001fedfd = 0xdf;
    *(uint8_t*)0x7fff001fedfc = 0xfb;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xef;
    *(uint8_t*)0x7fff001fedf9 = 0xfe;
    *(uint64_t*)0x7fff001fedf8 = 0xfefbdffbffeffeef;

    // 0x140f7c648: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t251;
    *(uint8_t*)0x7fff001fee46 = t252;
    *(uint8_t*)0x7fff001fee45 = t253;
    *(uint8_t*)0x7fff001fee44 = t254;
    *(uint8_t*)0x7fff001fee43 = t255;
    *(uint8_t*)0x7fff001fee42 = t256;
    *(uint8_t*)0x7fff001fee41 = t257;
    *(uint64_t*)0x7fff001fee40 = v6083;

    // 0x140f7c64c: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6219;

    // 0x140f7c6be: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t258;
    *(uint8_t*)0x7fff001fee16 = t259;
    *(uint8_t*)0x7fff001fee15 = t260;
    *(uint8_t*)0x7fff001fee14 = t261;
    *(uint8_t*)0x7fff001fee13 = t262;
    *(uint8_t*)0x7fff001fee12 = t263;
    *(uint8_t*)0x7fff001fee11 = t264;
    *(uint64_t*)0x7fff001fee10 = v6333;

    // 0x140f7c6d2: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6371;

    // 0x140f7c6dd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6394;

    // 0x140f7c6fc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6429;

    // 0x140f7c718: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6464;

    // 0x140f7c795: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x86;
    *(uint64_t*)0x7fff001fee70 = v6632;

    // 0x140f7c82f: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x5e;
    *(uint8_t*)0x7fff001fef2e = 0x71;
    *(uint8_t*)0x7fff001fef2d = 0x70;
    *(uint8_t*)0x7fff001fef2c = 0x9e;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0xa8;
    *(uint8_t*)0x7fff001fef29 = 0x46;
    *(uint64_t*)0x7fff001fef28 = v6818;

    // 0x140f7c8a1: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6961;

    // 0x140f7c8ce: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
    *(uint64_t*)0x7fff001fef40 = v7003;

    // 0x140f7c91a: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7126;

    // 0x140f7c933: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7155;

    // 0x140432d9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140432da3;

    // 0x140432dab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x140432daf;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t272;
    *(uint8_t*)0x7fff001feff6 = t273;
    *(uint8_t*)0x7fff001feff5 = t274;
    *(uint8_t*)0x7fff001feff4 = t275;
    *(uint8_t*)0x7fff001feff3 = t276;
    *(uint8_t*)0x7fff001feff2 = t277;
    *(uint8_t*)0x7fff001feff1 = t278;
    *(uint64_t*)0x7fff001feff0 = v7364;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t279;
    *(uint8_t*)0x7fff001fefee = t280;
    *(uint8_t*)0x7fff001fefed = t281;
    *(uint8_t*)0x7fff001fefec = t282;
    *(uint8_t*)0x7fff001fefeb = t283;
    *(uint8_t*)0x7fff001fefea = t284;
    *(uint8_t*)0x7fff001fefe9 = t285;
    *(uint64_t*)0x7fff001fefe8 = v7340;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t286;
    *(uint8_t*)0x7fff001fefe6 = t287;
    *(uint8_t*)0x7fff001fefe5 = t288;
    *(uint8_t*)0x7fff001fefe4 = t289;
    *(uint8_t*)0x7fff001fefe3 = t290;
    *(uint8_t*)0x7fff001fefe2 = t291;
    *(uint8_t*)0x7fff001fefe1 = t292;
    *(uint64_t*)0x7fff001fefe0 = v7362;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7338;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t293;
    *(uint8_t*)0x7fff001fefd6 = t294;
    *(uint8_t*)0x7fff001fefd5 = t295;
    *(uint8_t*)0x7fff001fefd4 = t296;
    *(uint8_t*)0x7fff001fefd3 = t297;
    *(uint8_t*)0x7fff001fefd2 = t298;
    *(uint8_t*)0x7fff001fefd1 = t299;
    *(uint64_t*)0x7fff001fefd0 = v7348;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t300;
    *(uint8_t*)0x7fff001fefce = t301;
    *(uint8_t*)0x7fff001fefcd = t302;
    *(uint8_t*)0x7fff001fefcc = t303;
    *(uint8_t*)0x7fff001fefcb = t304;
    *(uint8_t*)0x7fff001fefca = t305;
    *(uint8_t*)0x7fff001fefc9 = t306;
    *(uint64_t*)0x7fff001fefc8 = v7380;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t307;
    *(uint8_t*)0x7fff001fefc6 = t308;
    *(uint8_t*)0x7fff001fefc5 = t309;
    *(uint8_t*)0x7fff001fefc4 = t310;
    *(uint8_t*)0x7fff001fefc3 = t311;
    *(uint8_t*)0x7fff001fefc2 = t312;
    *(uint8_t*)0x7fff001fefc1 = t313;
    *(uint64_t*)0x7fff001fefc0 = v7370;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
    *(uint64_t*)0x7fff001fefb8 = v7378;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v7384;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t321;
    *(uint8_t*)0xc7ac146427047829 = t321;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t322;
    *(uint8_t*)0xc7ac146427047829 = t322;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t323;
    *(uint8_t*)0xc7ac146427047829 = t323;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t324;
    *(uint8_t*)0xc7ac146427047829 = t324;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t325;
    *(uint8_t*)0xc7ac146427047829 = t325;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t326;
    *(uint8_t*)0xc7ac146427047829 = t326;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t327;
    *(uint8_t*)0xc7ac146427047829 = t327;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t328;
    *(uint8_t*)0xc7ac146427047829 = t328;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t329;
    *(uint8_t*)0xc7ac146427047829 = t329;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t330;
    *(uint8_t*)0xc7ac146427047829 = t330;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t331;
    *(uint8_t*)0xc7ac146427047829 = t331;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t332;
    *(uint8_t*)0xc7ac146427047829 = t332;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t333;
    *(uint8_t*)0xc7ac146427047829 = t333;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t334;
    *(uint8_t*)0xc7ac146427047829 = t334;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t335;
    *(uint8_t*)0xc7ac146427047829 = t335;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t336;
    *(uint8_t*)0xc7ac146427047829 = t336;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t337;
    *(uint8_t*)0xc7ac146427047829 = t337;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t338;
    *(uint8_t*)0xc7ac146427047829 = t338;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t339;
    *(uint8_t*)0xc7ac146427047829 = t339;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t340;
    *(uint8_t*)0xc7ac146427047829 = t340;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t341;
    *(uint8_t*)0xc7ac146427047829 = t341;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t342;
    *(uint8_t*)0xc7ac146427047829 = t342;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t343;
    *(uint8_t*)0xc7ac146427047829 = t343;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t344;
    *(uint8_t*)0xc7ac146427047829 = t344;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t345;
    *(uint8_t*)0xc7ac146427047829 = t345;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t346;
    *(uint8_t*)0xc7ac146427047829 = t346;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t347;
    *(uint8_t*)0xc7ac146427047829 = t347;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t348;
    *(uint8_t*)0xc7ac146427047829 = t348;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t349;
    *(uint8_t*)0xc7ac146427047829 = t349;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t350;
    *(uint8_t*)0xc7ac146427047829 = t350;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t351;
    *(uint8_t*)0xc7ac146427047829 = t351;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t352;
    *(uint8_t*)0xc7ac146427047829 = t352;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t353;
    *(uint8_t*)0xc7ac146427047829 = t353;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t354;
    *(uint8_t*)0xc7ac146427047829 = t354;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t355;
    *(uint8_t*)0xc7ac146427047829 = t355;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t356;
    *(uint8_t*)0xc7ac146427047829 = t356;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t357;
    *(uint8_t*)0xc7ac146427047829 = t357;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t358;
    *(uint8_t*)0xc7ac146427047829 = t358;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t359;
    *(uint8_t*)0xc7ac146427047829 = t359;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t360;
    *(uint8_t*)0xc7ac146427047829 = t360;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t361;
    *(uint8_t*)0xc7ac146427047829 = t361;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t362;
    *(uint8_t*)0xc7ac146427047829 = t362;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t363;
    *(uint8_t*)0xc7ac146427047829 = t363;
```
