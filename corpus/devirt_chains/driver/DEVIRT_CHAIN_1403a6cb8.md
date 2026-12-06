# Devirtualized pseudocode — chain driver_1403a6cb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6cb8` |
| seed | `0x78ce2c237b8c0c0e` |
| insns_emulated | `2772` |
| expected_insns | `652` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b380` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 620 |
| raw mem_writes | 5083 |
| stmts after lifting | 1671 |
| constant-only writes before fold | 968 |
| constant-only writes after fold  | 968 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 445 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x14032be80
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b382
```

## CSE common sub-expressions

```
    t1 = (v3983 ^ v3981)
    t2 = (v3985 * v3981)
    t3 = (v3996 >> 0x3c)
    t4 = (v4005 >> 0x20)
    t5 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
    t6 = (v4014 ^ v3992)
    t7 = (v4030 ^ v4028)
    t8 = (v4032 * v4028)
    t9 = (v4043 >> 0x3c)
   t10 = (v4052 >> 0x20)
   t11 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t12 = (v4021 * v3981)
   t13 = (v4061 ^ v4039)
   t14 = (v4072 * v4028)
   t15 = (v4079 ^ v4068)
   t16 = (v4092 ^ v4090)
   t17 = (v4096 * v4090)
   t18 = (v4107 >> 0x3c)
   t19 = (v4116 >> 0x20)
   t20 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t21 = (v4132 + v4083)
   t22 = (v4125 ^ v4103)
   t23 = (v4142 * v4090)
   t24 = (v4149 ^ v4068)
   t25 = (v4160 ^ v4153)
   t26 = (v4171 ^ v4169)
   t27 = (v4184 * v4169)
   t28 = (v4195 >> 0x3c)
   t29 = (v4204 >> 0x20)
   t30 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t31 = (v4213 ^ v4191)
   t32 = (v4220 * v4169)
   t33 = (v4227 ^ v4068)
   t34 = (v4238 ^ v4231)
   t35 = (v4240 | v4162)
   t36 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t37 = (v4094 ^ v4318)
   t38 = (v4320 * v4318)
   t39 = (v4331 >> 0x3c)
   t40 = (v4340 >> 0x20)
   t41 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t42 = (v4349 ^ v4327)
   t43 = (v4356 * v4318)
   t44 = (v4363 ^ v4068)
   t45 = concat(0x0, ((v4382 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4388)
   t47 = (v4411 ^ v4407)
   t48 = (v4413 * v4407)
   t49 = (v4424 >> 0x3c)
   t50 = (v4433 >> 0x20)
   t51 = (v4435 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
   t52 = (v4451 ^ v4449)
   t53 = (v4455 * v4449)
   t54 = (v4466 >> 0x3c)
   t55 = (v4475 >> 0x20)
   t56 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t57 = (v4442 ^ v4420)
   t58 = (v4491 * v4407)
   t59 = (v4484 ^ v4462)
   t60 = (v4502 * v4449)
   t61 = (v4509 ^ v4498)
   t62 = (v4520 ^ v4513)
   t63 = (v4544 ^ v4542)
   t64 = (v4546 * v4542)
   t65 = (v4557 >> 0x3c)
   t66 = (v4566 >> 0x20)
   t67 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t68 = (v4575 ^ v4553)
   t69 = (v4582 * v4542)
   t70 = (v4589 ^ v4498)
   t71 = (v4600 ^ v4593)
   t72 = (v4624 ^ v4622)
   t73 = (v4626 * v4622)
   t74 = (v4637 >> 0x3c)
   t75 = (v4646 >> 0x20)
   t76 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t77 = (v4655 ^ v4633)
   t78 = (v4662 * v4622)
   t79 = (v4669 ^ v4498)
   t80 = (v4680 ^ v4673)
   t81 = (v4134 * v4389)
   t82 = (v4719 - v4702)
   t83 = (v4721 + 0x15afd)
   t84 = (v4754 | v4529)
   t85 = (v4756 | v4689)
   t86 = concat(0x0, ((v4768 == 1) ? 0x1 : 0x0))
   t87 = (v4796 ^ v4794)
   t88 = (v4798 * v4794)
   t89 = (v4809 >> 0x3c)
   t90 = (v4818 >> 0x20)
   t91 = (v4820 >> (zext<64>(extract<7:0>(v4811)) & 0x3f))
   t92 = (v4827 ^ v4805)
   t93 = (v4834 * v4794)
   t94 = (v4841 ^ v4498)
   t95 = (v4845 - v4852)
   t96 = (v4925 + v4877)
   t97 = (v5099 - v5097)
   t98 = (v5275 - v4852)
   t99 = (v5301 + v5293)
  t100 = (v5097 + v3598)
  t101 = (v5327 + v5319)
  t102 = (v5377 - v5369)
  t103 = (v5387 + v5379)
  t104 = (v5389 * v5443)
  t105 = (v5419 + v5450)
  t106 = -(v5474)
  t107 = -(v5503)
  t108 = (v5529 * v5454)
  t109 = (v5537 + v5527)
  t110 = (v5551 | v4602)
  t111 = (v5564 - v5566)
  t112 = concat(extract<63:8>(v5454), 0x1)
  t113 = (v5553 | v4522)
  t114 = concat(extract<63:8>(v5456), ((v5590 == 0) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v5456), (((v5590 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(extract<63:8>(v5456), ((((v5590 == 0) ? 0x1 : 0x0) | 0x1) & 0xf1))
  t117 = zext<?>(v5685)
  t118 = (v5688 * v5568)
  t119 = (v5695 + v5566)
  t120 = -(v5718)
  t121 = -(v5753)
  t122 = (v5932 + v5341)
  t123 = extract<63:56>(v2048)
  t124 = extract<55:48>(v2048)
  t125 = extract<47:40>(v2048)
  t126 = extract<39:32>(v2048)
  t127 = extract<31:24>(v2048)
  t128 = extract<23:16>(v2048)
  t129 = extract<15:8>(v2048)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2058)
  t145 = extract<55:48>(v2058)
  t146 = extract<47:40>(v2058)
  t147 = extract<39:32>(v2058)
  t148 = extract<31:24>(v2058)
  t149 = extract<23:16>(v2058)
  t150 = extract<15:8>(v2058)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2051)
  t159 = extract<55:48>(v2051)
  t160 = extract<47:40>(v2051)
  t161 = extract<39:32>(v2051)
  t162 = extract<31:24>(v2051)
  t163 = extract<23:16>(v2051)
  t164 = extract<15:8>(v2051)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2057)
  t180 = extract<55:48>(v2057)
  t181 = extract<47:40>(v2057)
  t182 = extract<39:32>(v2057)
  t183 = extract<31:24>(v2057)
  t184 = extract<23:16>(v2057)
  t185 = extract<15:8>(v2057)
  t186 = extract<63:56>(v2403)
  t187 = extract<55:48>(v2403)
  t188 = extract<47:40>(v2403)
  t189 = extract<39:32>(v2403)
  t190 = extract<31:24>(v2403)
  t191 = extract<23:16>(v2403)
  t192 = extract<15:8>(v2403)
  t193 = extract<63:56>(v2059)
  t194 = extract<55:48>(v2059)
  t195 = extract<47:40>(v2059)
  t196 = extract<39:32>(v2059)
  t197 = extract<31:24>(v2059)
  t198 = extract<23:16>(v2059)
  t199 = extract<15:8>(v2059)
  t200 = extract<63:56>(v2049)
  t201 = extract<55:48>(v2049)
  t202 = extract<47:40>(v2049)
  t203 = extract<39:32>(v2049)
  t204 = extract<31:24>(v2049)
  t205 = extract<23:16>(v2049)
  t206 = extract<15:8>(v2049)
  t207 = extract<63:56>(v3704)
  t208 = extract<55:48>(v3704)
  t209 = extract<47:40>(v3704)
  t210 = extract<39:32>(v3704)
  t211 = extract<31:24>(v3704)
  t212 = extract<23:16>(v3704)
  t213 = extract<15:8>(v3704)
  t214 = extract<63:56>(v3731)
  t215 = extract<55:48>(v3731)
  t216 = extract<47:40>(v3731)
  t217 = extract<39:32>(v3731)
  t218 = extract<31:24>(v3731)
  t219 = extract<23:16>(v3731)
  t220 = extract<15:8>(v3731)
  t221 = extract<63:56>(v3759)
  t222 = extract<55:48>(v3759)
  t223 = extract<47:40>(v3759)
  t224 = extract<39:32>(v3759)
  t225 = extract<31:24>(v3759)
  t226 = extract<23:16>(v3759)
  t227 = extract<15:8>(v3759)
  t228 = extract<63:56>(v3772)
  t229 = extract<55:48>(v3772)
  t230 = extract<47:40>(v3772)
  t231 = extract<39:32>(v3772)
  t232 = extract<31:24>(v3772)
  t233 = extract<23:16>(v3772)
  t234 = extract<15:8>(v3772)
  t235 = extract<63:56>(v3785)
  t236 = extract<55:48>(v3785)
  t237 = extract<47:40>(v3785)
  t238 = extract<39:32>(v3785)
  t239 = extract<31:24>(v3785)
  t240 = extract<23:16>(v3785)
  t241 = extract<15:8>(v3785)
  t242 = extract<63:56>(v4094)
  t243 = extract<55:48>(v4094)
  t244 = extract<47:40>(v4094)
  t245 = extract<39:32>(v4094)
  t246 = extract<31:24>(v4094)
  t247 = extract<23:16>(v4094)
  t248 = extract<15:8>(v4094)
  t249 = (v4367 - v4374)
  t250 = (extract<31:0>(v4386) & extract<31:0>(v4316))
  t251 = extract<63:56>(v4389)
  t252 = extract<55:48>(v4389)
  t253 = extract<47:40>(v4389)
  t254 = extract<39:32>(v4389)
  t255 = extract<31:24>(v4388)
  t256 = extract<23:16>(v4388)
  t257 = extract<15:8>(v4388)
  t258 = extract<63:56>(v4522)
  t259 = extract<55:48>(v4522)
  t260 = extract<47:40>(v4522)
  t261 = extract<39:32>(v4522)
  t262 = extract<31:24>(v4522)
  t263 = extract<23:16>(v4522)
  t264 = extract<15:8>(v4522)
  t265 = extract<63:56>(v4602)
  t266 = extract<55:48>(v4602)
  t267 = extract<47:40>(v4602)
  t268 = extract<39:32>(v4602)
  t269 = extract<31:24>(v4602)
  t270 = extract<23:16>(v4602)
  t271 = extract<15:8>(v4602)
  t272 = extract<63:56>(v4682)
  t273 = extract<55:48>(v4682)
  t274 = extract<47:40>(v4682)
  t275 = extract<39:32>(v4682)
  t276 = extract<31:24>(v4682)
  t277 = extract<23:16>(v4682)
  t278 = extract<15:8>(v4682)
  t279 = extract<63:56>(v5341)
  t280 = extract<55:48>(v5341)
  t281 = extract<47:40>(v5341)
  t282 = extract<39:32>(v5341)
  t283 = extract<31:24>(v5341)
  t284 = extract<23:16>(v5341)
  t285 = extract<15:8>(v5341)
  t286 = extract<63:56>(v5609)
  t287 = extract<55:48>(v5609)
  t288 = extract<47:40>(v5609)
  t289 = extract<39:32>(v5609)
  t290 = extract<31:24>(v5609)
  t291 = extract<23:16>(v5609)
  t292 = extract<15:8>(v5609)
  t293 = extract<63:56>(v5456)
  t294 = extract<55:48>(v5456)
  t295 = extract<47:40>(v5456)
  t296 = extract<39:32>(v5456)
  t297 = extract<31:24>(v5456)
  t298 = extract<23:16>(v5456)
  t299 = extract<15:8>(v5456)
  t300 = extract<63:56>(v5495)
  t301 = extract<55:48>(v5495)
  t302 = extract<47:40>(v5495)
  t303 = extract<39:32>(v5495)
  t304 = extract<31:24>(v5495)
  t305 = extract<23:16>(v5495)
  t306 = extract<15:8>(v5495)
  t307 = extract<63:56>(v5517)
  t308 = extract<55:48>(v5517)
  t309 = extract<47:40>(v5517)
  t310 = extract<39:32>(v5517)
  t311 = extract<31:24>(v5517)
  t312 = extract<23:16>(v5517)
  t313 = extract<15:8>(v5517)
  t314 = extract<63:56>(v5549)
  t315 = extract<55:48>(v5549)
  t316 = extract<47:40>(v5549)
  t317 = extract<39:32>(v5549)
  t318 = extract<31:24>(v5549)
  t319 = extract<23:16>(v5549)
  t320 = extract<15:8>(v5549)
  t321 = ((((v5590 == 0) ? 0x1 : 0x0) | 0x1) & 0xf1)
  t322 = zext<?>(v5684)
  t323 = extract<63:56>(v5699)
  t324 = extract<55:48>(v5699)
  t325 = extract<47:40>(v5699)
  t326 = extract<39:32>(v5699)
  t327 = extract<31:24>(v5699)
  t328 = extract<23:16>(v5699)
  t329 = extract<15:8>(v5699)
  t330 = extract<63:56>(v5734)
  t331 = extract<55:48>(v5734)
  t332 = extract<47:40>(v5734)
  t333 = extract<39:32>(v5734)
  t334 = extract<31:24>(v5734)
  t335 = extract<23:16>(v5734)
  t336 = extract<15:8>(v5734)
  t337 = extract<63:56>(v5767)
  t338 = extract<55:48>(v5767)
  t339 = extract<47:40>(v5767)
  t340 = extract<39:32>(v5767)
  t341 = extract<31:24>(v5767)
  t342 = extract<23:16>(v5767)
  t343 = extract<15:8>(v5767)
  t344 = extract<7:0>(v6006)
  t345 = (0x2 * extract<7:0>(v6006))
  t346 = (0x3 * extract<7:0>(v6006))
  t347 = (0x4 * extract<7:0>(v6006))
  t348 = (0x5 * extract<7:0>(v6006))
  t349 = (0x6 * extract<7:0>(v6006))
  t350 = (0x7 * extract<7:0>(v6006))
  t351 = (0x8 * extract<7:0>(v6006))
  t352 = (0x9 * extract<7:0>(v6006))
  t353 = (0xa * extract<7:0>(v6006))
  t354 = (0xb * extract<7:0>(v6006))
  t355 = (0xc * extract<7:0>(v6006))
  t356 = (0xd * extract<7:0>(v6006))
  t357 = (0xe * extract<7:0>(v6006))
  t358 = (0xf * extract<7:0>(v6006))
  t359 = (0x10 * extract<7:0>(v6006))
  t360 = (0x11 * extract<7:0>(v6006))
  t361 = (0x12 * extract<7:0>(v6006))
  t362 = (0x13 * extract<7:0>(v6006))
  t363 = (0x14 * extract<7:0>(v6006))
  t364 = (0x15 * extract<7:0>(v6006))
  t365 = (0x16 * extract<7:0>(v6006))
  t366 = (0x17 * extract<7:0>(v6006))
  t367 = (0x18 * extract<7:0>(v6006))
  t368 = (0x19 * extract<7:0>(v6006))
  t369 = (0x1a * extract<7:0>(v6006))
  t370 = (0x1b * extract<7:0>(v6006))
  t371 = (0x1c * extract<7:0>(v6006))
  t372 = (0x1d * extract<7:0>(v6006))
  t373 = (0x1e * extract<7:0>(v6006))
  t374 = (0x1f * extract<7:0>(v6006))
  t375 = (0x20 * extract<7:0>(v6006))
  t376 = (0x21 * extract<7:0>(v6006))
  t377 = (0x22 * extract<7:0>(v6006))
  t378 = (0x23 * extract<7:0>(v6006))
  t379 = (0x24 * extract<7:0>(v6006))
  t380 = (0x25 * extract<7:0>(v6006))
  t381 = (0x26 * extract<7:0>(v6006))
  t382 = (0x27 * extract<7:0>(v6006))
  t383 = (0x28 * extract<7:0>(v6006))
  t384 = (0x29 * extract<7:0>(v6006))
  t385 = (0x2a * extract<7:0>(v6006))
  t386 = (0x2b * extract<7:0>(v6006))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137d22d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420d2956: mov rbp, rsp
    rbp = v2783;

    // 0x1420d2960: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1420d2968: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1420d29d9: mov rdi, rdx
    rdi = v2933;

    // 0x1420d29e0: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1420d29f8: sub rax, rcx
    rax = v2959;

    // 0x1420d2a0f: add r8, rcx
    r8 = v2989;

    // 0x1420d2a12: add r8, rdx
    r8 = v2997;

    // 0x1420d2a22: mov rcx, r15
    rcx = v2948;

    // 0x1420d2a36: mov r14, r8
    r14 = v3060;

    // 0x1420d2a48: add r14, rax
    r14 = v3073;

    // 0x1420d2a52: mov rsi, rdi
    rsi = v3096;

    // 0x1420d2a59: add rsi, r14
    rsi = v3088;

    // 0x1420d2a60: mov r12, r14
    r12 = v3088;

    // 0x1420d2aa0: mov rbx, rsi
    rbx = v3109;

    // 0x1420d2afa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2948;

    // 0x1420d2b2d: mov rax, rdx
    rax = v3139;

    // 0x1420d2b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x1420d2b88: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1420d2bb7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2807;

    // 0x1420d2bc1: mov rdx, rcx
    rdx = v3653;

    // 0x1420d2bd8: mov rax, rsi
    rax = v3596;

    // 0x1420d2bdb: mov rsi, qword ptr [rsi + 8]
    rsi = v2048;

    // 0x1420d2be6: mov r15, qword ptr [rbp - 0x60]
    r15 = v2933;

    // 0x1420d2bee: add rcx, rdx
    rcx = v3679;

    // 0x1420d2bf1: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x1420d2bf9: mov r11, qword ptr [rax + 0x88]
    r11 = v2058;

    // 0x1420d2c00: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x1420d2c0b: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x1420d2c19: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1420d2c27: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x1420d2c35: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x1420d2c4d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3005;

    // 0x1420d2c66: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x1420d2c70: mov rdx, rsi
    rdx = v3839;

    // 0x1420d2cba: mov r12, rsi
    r12 = v3913;

    // 0x1420d2cda: mov r13, rsi
    r13 = v3942;

    // 0x1420d2cfa: mov rbx, rcx
    rbx = v3971;

    // 0x1420d2d07: mov rdi, r11
    rdi = v3744;

    // 0x1420d2d0a: xor rdi, rax
    rdi = t1;

    // 0x1420d2d0d: imul rdi, rax
    rdi = t2;

    // 0x1420d2d11: mov rcx, rdi
    rcx = v3992;

    // 0x1420d2d14: shr rcx, 0x3c
    rcx = t3;

    // 0x1420d2d18: mov rsi, rdi
    rsi = v3992;

    // 0x1420d2d1b: shr rsi, 0x20
    rsi = t4;

    // 0x1420d2d1f: shr rsi, cl
    rsi = t5;

    // 0x1420d2d22: xor rsi, rdi
    rsi = t6;

    // 0x1420d2d2f: mov r10, r11
    r10 = v3744;

    // 0x1420d2d32: xor r10, r9
    r10 = t7;

    // 0x1420d2d35: imul r10, r9
    r10 = t8;

    // 0x1420d2d39: mov rcx, r10
    rcx = v4039;

    // 0x1420d2d3c: shr rcx, 0x3c
    rcx = t9;

    // 0x1420d2d40: mov rdi, r10
    rdi = v4039;

    // 0x1420d2d43: shr rdi, 0x20
    rdi = t10;

    // 0x1420d2d47: shr rdi, cl
    rdi = t11;

    // 0x1420d2d4a: imul rsi, rax
    rsi = t12;

    // 0x1420d2d4e: xor rdi, r10
    rdi = t13;

    // 0x1420d2d51: imul rdi, r9
    rdi = t14;

    // 0x1420d2d55: xor rdi, rsi
    rdi = t15;

    // 0x1420d2d62: mov r10, r11
    r10 = v3744;

    // 0x1420d2d65: mov rax, r11
    rax = v3744;

    // 0x1420d2d68: xor r10, r9
    r10 = t16;

    // 0x1420d2d6b: imul r10, r9
    r10 = t17;

    // 0x1420d2d6f: mov rcx, r10
    rcx = v4103;

    // 0x1420d2d72: shr rcx, 0x3c
    rcx = t18;

    // 0x1420d2d76: mov r11, r10
    r11 = v4103;

    // 0x1420d2d79: shr r11, 0x20
    r11 = t19;

    // 0x1420d2d7d: shr r11, cl
    r11 = t20;

    // 0x1420d2d8a: add rdx, rdi
    rdx = t21;

    // 0x1420d2d8d: xor r11, r10
    r11 = t22;

    // 0x1420d2d90: imul r11, r9
    r11 = t23;

    // 0x1420d2d94: xor r11, rsi
    r11 = t24;

    // 0x1420d2da1: xor rdi, r11
    rdi = t25;

    // 0x1420d2dae: mov r10, rax
    r10 = v4094;

    // 0x1420d2db8: xor r10, r9
    r10 = t26;

    // 0x1420d2dbb: imul r10, r9
    r10 = t27;

    // 0x1420d2dbf: mov rcx, r10
    rcx = v4191;

    // 0x1420d2dc2: shr rcx, 0x3c
    rcx = t28;

    // 0x1420d2dc6: mov r11, r10
    r11 = v4191;

    // 0x1420d2dc9: shr r11, 0x20
    r11 = t29;

    // 0x1420d2dcd: shr r11, cl
    r11 = t30;

    // 0x1420d2dd0: xor r11, r10
    r11 = t31;

    // 0x1420d2dd3: imul r11, r9
    r11 = t32;

    // 0x1420d2dd7: xor r11, rsi
    r11 = t33;

    // 0x1420d2de4: xor rcx, r11
    rcx = t34;

    // 0x1420d2e0d: mov r13, r15
    r13 = v3717;

    // 0x1420d2e12: or rcx, rdi
    rcx = t35;

    // 0x1420d2e15: sete bl
    rbx = t36;

    // 0x1420d2e22: xor rax, rdi
    rax = t37;

    // 0x1420d2e25: imul rax, rdi
    rax = t38;

    // 0x1420d2e29: mov rcx, rax
    rcx = v4327;

    // 0x1420d2e2c: shr rcx, 0x3c
    rcx = t39;

    // 0x1420d2e30: mov r10, rax
    r10 = v4327;

    // 0x1420d2e33: shr r10, 0x20
    r10 = t40;

    // 0x1420d2e37: shr r10, cl
    r10 = t41;

    // 0x1420d2e3a: xor r10, rax
    r10 = t42;

    // 0x1420d2e3d: imul r10, rdi
    r10 = t43;

    // 0x1420d2e41: xor r10, rsi
    r10 = t44;

    // 0x1420d2e56: sete al
    rax = t45;

    // 0x1420d2e59: and eax, ebx
    rax = t46;

    // 0x1420d2e69: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3731;

    // 0x1420d2e6d: mov r9, rbx
    r9 = v4409;

    // 0x1420d2e70: xor r9, rsi
    r9 = t47;

    // 0x1420d2e73: imul r9, rsi
    r9 = t48;

    // 0x1420d2e77: mov rcx, r9
    rcx = v4420;

    // 0x1420d2e7a: shr rcx, 0x3c
    rcx = t49;

    // 0x1420d2e7e: mov rdi, r9
    rdi = v4420;

    // 0x1420d2e81: shr rdi, 0x20
    rdi = t50;

    // 0x1420d2e85: shr rdi, cl
    rdi = t51;

    // 0x1420d2e92: mov r11, rbx
    r11 = v4409;

    // 0x1420d2e95: mov r15, rbx
    r15 = v4409;

    // 0x1420d2e98: xor r11, r10
    r11 = t52;

    // 0x1420d2e9b: imul r11, r10
    r11 = t53;

    // 0x1420d2e9f: mov rcx, r11
    rcx = v4462;

    // 0x1420d2ea2: shr rcx, 0x3c
    rcx = t54;

    // 0x1420d2ea6: mov rbx, r11
    rbx = v4462;

    // 0x1420d2ea9: shr rbx, 0x20
    rbx = t55;

    // 0x1420d2ead: shr rbx, cl
    rbx = t56;

    // 0x1420d2eb0: xor rdi, r9
    rdi = t57;

    // 0x1420d2eb3: imul rdi, rsi
    rdi = t58;

    // 0x1420d2eb7: xor rbx, r11
    rbx = t59;

    // 0x1420d2eba: imul rbx, r10
    rbx = t60;

    // 0x1420d2ebe: xor rbx, rdi
    rbx = t61;

    // 0x1420d2ecb: xor rcx, rbx
    rcx = t62;

    // 0x1420d2ece: mov rbx, rcx
    rbx = v4522;

    // 0x1420d2ee2: mov r9, r15
    r9 = v4453;

    // 0x1420d2ee5: xor r9, rsi
    r9 = t63;

    // 0x1420d2ee8: imul r9, rsi
    r9 = t64;

    // 0x1420d2eec: mov rcx, r9
    rcx = v4553;

    // 0x1420d2eef: shr rcx, 0x3c
    rcx = t65;

    // 0x1420d2ef3: mov r10, r9
    r10 = v4553;

    // 0x1420d2ef6: shr r10, 0x20
    r10 = t66;

    // 0x1420d2efa: shr r10, cl
    r10 = t67;

    // 0x1420d2efd: xor r10, r9
    r10 = t68;

    // 0x1420d2f00: imul r10, rsi
    r10 = t69;

    // 0x1420d2f04: xor r10, rdi
    r10 = t70;

    // 0x1420d2f11: xor rcx, r10
    rcx = t71;

    // 0x1420d2f14: mov r12, rcx
    r12 = v4602;

    // 0x1420d2f28: mov r9, r15
    r9 = v4453;

    // 0x1420d2f2b: xor r9, rsi
    r9 = t72;

    // 0x1420d2f2e: imul r9, rsi
    r9 = t73;

    // 0x1420d2f32: mov rcx, r9
    rcx = v4633;

    // 0x1420d2f35: shr rcx, 0x3c
    rcx = t74;

    // 0x1420d2f39: mov r10, r9
    r10 = v4633;

    // 0x1420d2f3c: shr r10, 0x20
    r10 = t75;

    // 0x1420d2f40: shr r10, cl
    r10 = t76;

    // 0x1420d2f43: xor r10, r9
    r10 = t77;

    // 0x1420d2f46: imul r10, rsi
    r10 = t78;

    // 0x1420d2f4a: xor r10, rdi
    r10 = t79;

    // 0x1420d2f57: xor rcx, r10
    rcx = t80;

    // 0x1420d2f5a: mov r10, rcx
    r10 = v4682;

    // 0x1420d2f61: imul rdx, rax
    rdx = t81;

    // 0x1420d2f65: mov r9, qword ptr [rbp - 0x10]
    r9 = v2860;

    // 0x1420d2f6c: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x1420d2f7d: sub rsi, rdx
    rsi = t82;

    // 0x1420d2f80: add rsi, 0x15afd
    rsi = t83;

    // 0x1420d2f92: mov rcx, r12
    rcx = v4609;

    // 0x1420d2f95: or rcx, rbx
    rcx = t84;

    // 0x1420d2f98: or rcx, r10
    rcx = t85;

    // 0x1420d2fa0: sete al
    rax = t86;

    // 0x1420d2fa6: mov r12, rax
    r12 = v4774;

    // 0x1420d2fb7: mov r10, r15
    r10 = v4453;

    // 0x1420d2fba: xor r10, r9
    r10 = t87;

    // 0x1420d2fbd: imul r10, r9
    r10 = t88;

    // 0x1420d2fc1: mov rcx, r10
    rcx = v4805;

    // 0x1420d2fc4: shr rcx, 0x3c
    rcx = t89;

    // 0x1420d2fc8: mov rbx, r10
    rbx = v4805;

    // 0x1420d2fcb: shr rbx, 0x20
    rbx = t90;

    // 0x1420d2fcf: shr rbx, cl
    rbx = t91;

    // 0x1420d2fd2: xor rbx, r10
    rbx = t92;

    // 0x1420d2fd5: imul rbx, r9
    rbx = t93;

    // 0x1420d2fd9: xor rbx, rdi
    rbx = t94;

    // 0x1420d2fdc: add rsi, rdx
    rsi = v4702;

    // 0x1420d2fef: sub rbx, rsi
    rbx = t95;

    // 0x1420d2ffc: mov r8, r15
    r8 = v4875;

    // 0x1420d2fff: xor r8, rdx
    r8 = v4885;

    // 0x1420d3006: mov rcx, r8
    rcx = v4896;

    // 0x1420d300d: mov rax, r8
    rax = v4896;

    // 0x1420d3021: add rdi, rbx
    rdi = t96;

    // 0x1420d3035: mov r8, r15
    r8 = v4875;

    // 0x1420d3038: xor r8, rdx
    r8 = v4946;

    // 0x1420d303f: mov rcx, r8
    rcx = v4957;

    // 0x1420d3046: mov r9, r8
    r9 = v4957;

    // 0x1420d3071: mov r9, r15
    r9 = v4875;

    // 0x1420d3074: xor r9, r8
    r9 = v5013;

    // 0x1420d307b: mov rcx, r9
    rcx = v5024;

    // 0x1420d3082: mov rbx, r9
    rbx = v5024;

    // 0x1420d3089: shr rbx, cl
    rbx = v5039;

    // 0x1420d30a7: mov r9, r11
    r9 = v4710;

    // 0x1420d30ad: mov r8, r13
    r8 = v4300;

    // 0x1420d30b3: lea r12, [rsi + rdi]
    r12 = v4852;

    // 0x1420d30c1: sub r13, r12
    r13 = t97;

    // 0x1420d30df: mov r10, r15
    r10 = v4875;

    // 0x1420d30e2: xor r10, rdx
    r10 = v5131;

    // 0x1420d30e9: mov rcx, r10
    rcx = v5142;

    // 0x1420d30f0: mov r8, r10
    r8 = v5142;

    // 0x1420d30f7: shr r8, cl
    r8 = v5157;

    // 0x1420d3122: mov rdx, r15
    rdx = v4875;

    // 0x1420d3125: xor rdx, r11
    rdx = v5208;

    // 0x1420d312c: mov rcx, rdx
    rcx = v5219;

    // 0x1420d3133: mov r8, rdx
    r8 = v5219;

    // 0x1420d314d: mov rax, r8
    rax = v5268;

    // 0x1420d3150: sub rax, rsi
    rax = t98;

    // 0x1420d3153: sub rax, rdi
    rax = v5277;

    // 0x1420d3156: sub rax, r13
    rax = v5285;

    // 0x1420d3163: add rdx, rax
    rdx = t99;

    // 0x1420d3166: add r12, qword ptr [rbp - 0x20]
    r12 = t100;

    // 0x1420d316a: add r12, r13
    r12 = v5311;

    // 0x1420d3177: add rax, r12
    rax = t101;

    // 0x1420d317e: add rax, rdx
    rax = v5329;

    // 0x1420d3196: mov rax, qword ptr [rbp - 0xb0]
    rax = v3704;

    // 0x1420d319d: sub rax, rdx
    rax = t102;

    // 0x1420d31aa: add rsi, rax
    rsi = t103;

    // 0x1420d31ad: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4774;

    // 0x1420d31b1: or rdi, qword ptr [rbp - 0x68]
    rdi = v4737;

    // 0x1420d31c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4389;

    // 0x1420d31ca: or rcx, r14
    rcx = v5427;

    // 0x1420d31cd: or rcx, rdi
    rcx = v5429;

    // 0x1420d31d0: or rcx, r10
    rcx = v5436;

    // 0x1420d31d3: imul rsi, rcx
    rsi = t104;

    // 0x1420d31d7: mov r11, rcx
    r11 = v5443;

    // 0x1420d31da: add rax, rsi
    rax = t105;

    // 0x1420d31e1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4255;

    // 0x1420d31ec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4270;

    // 0x1420d31f7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3731;

    // 0x1420d31fb: sub rdi, rcx
    rdi = t106;

    // 0x1420d31fe: or r14, r10
    r14 = v5250;

    // 0x1420d3205: add rdi, rcx
    rdi = v5474;

    // 0x1420d3208: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4094;

    // 0x1420d320f: sub rsi, rcx
    rsi = t107;

    // 0x1420d3216: add rsi, rcx
    rsi = v5503;

    // 0x1420d3219: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2948;

    // 0x1420d321d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3653;

    // 0x1420d3227: imul rdx, r11
    rdx = t108;

    // 0x1420d322b: add rdx, rcx
    rdx = t109;

    // 0x1420d322e: mov r12, rdx
    r12 = v5541;

    // 0x1420d3231: mov r13, qword ptr [rbp - 0x78]
    r13 = v4682;

    // 0x1420d3235: or r13, qword ptr [rbp - 0x88]
    r13 = t110;

    // 0x1420d3241: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3759;

    // 0x1420d3248: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3798;

    // 0x1420d324f: sub rcx, r9
    rcx = t111;

    // 0x1420d3252: mov r11b, byte ptr [rbp - 1]
    r11 = t112;

    // 0x1420d3259: or r13, qword ptr [rbp - 0x90]
    r13 = t113;

    // 0x1420d3260: mov r13, qword ptr [rbp - 0x30]
    r13 = v4285;

    // 0x1420d326d: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x1420d3271: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5341;

    // 0x1420d328f: mov r12, r13
    r12 = v5607;

    // 0x1420d3292: setne al
    rax = t114;

    // 0x1420d3295: or al, r11b
    rax = t115;

    // 0x1420d3298: and al, dl
    rax = t116;

    // 0x1420d329a: movzx eax, al
    rax = t117;

    // 0x1420d329d: or rax, r14
    rax = v5686;

    // 0x1420d32a0: imul rax, rcx
    rax = t118;

    // 0x1420d32a4: add rax, r9
    rax = t119;

    // 0x1420d32ae: mov rax, qword ptr [rbp - 0xd0]
    rax = v3772;

    // 0x1420d32b5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4862;

    // 0x1420d32b9: sub rcx, rax
    rcx = t120;

    // 0x1420d32c0: add rcx, rax
    rcx = v5718;

    // 0x1420d32ca: mov rax, qword ptr [rbp - 0xd8]
    rax = v3785;

    // 0x1420d32d1: sub r15, rax
    r15 = t121;

    // 0x1420d32d8: add r15, rax
    r15 = v5753;

    // 0x1420d32e2: mov rax, qword ptr [rbp - 0x28]
    rax = v5594;

    // 0x1420d3320: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3598;

    // 0x1420d3324: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3746;

    // 0x1420d3338: add rdx, rax
    rdx = v5857;

    // 0x1420d334c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5399;

    // 0x1420d3362: mov rcx, rdx
    rcx = v5894;

    // 0x1420d336f: add rdx, rcx
    rdx = v5900;

    // 0x1420d3376: add rax, rdi
    rax = v5845;

    // 0x1420d3379: add rax, rdx
    rax = v5914;

    // 0x1420d3389: add rdx, qword ptr [rbp - 0x18]
    rdx = t122;

    // 0x1420d3394: pop rbp
    rbp = v2057;

    // 0x1403917f6: mov rsp, r12
    rsp = v5666;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5456;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5495;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5517;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5549;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5699;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5734;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5767;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140391806: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t123;
    *(uint8_t*)0x7fff001fee4e = t124;
    *(uint8_t*)0x7fff001fee4d = t125;
    *(uint8_t*)0x7fff001fee4c = t126;
    *(uint8_t*)0x7fff001fee4b = t127;
    *(uint8_t*)0x7fff001fee4a = t128;
    *(uint8_t*)0x7fff001fee49 = t129;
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
    *(uint8_t*)0x7fff001fee77 = t130;
    *(uint8_t*)0x7fff001fee76 = t131;
    *(uint8_t*)0x7fff001fee75 = t132;
    *(uint8_t*)0x7fff001fee74 = t133;
    *(uint8_t*)0x7fff001fee73 = t134;
    *(uint8_t*)0x7fff001fee72 = t135;
    *(uint8_t*)0x7fff001fee71 = t136;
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
    *(uint8_t*)0x7fff001fee97 = t137;
    *(uint8_t*)0x7fff001fee96 = t138;
    *(uint8_t*)0x7fff001fee95 = t139;
    *(uint8_t*)0x7fff001fee94 = t140;
    *(uint8_t*)0x7fff001fee93 = t141;
    *(uint8_t*)0x7fff001fee92 = t142;
    *(uint8_t*)0x7fff001fee91 = t143;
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
    *(uint8_t*)0x7fff001feecf = t144;
    *(uint8_t*)0x7fff001feece = t145;
    *(uint8_t*)0x7fff001feecd = t146;
    *(uint8_t*)0x7fff001feecc = t147;
    *(uint8_t*)0x7fff001feecb = t148;
    *(uint8_t*)0x7fff001feeca = t149;
    *(uint8_t*)0x7fff001feec9 = t150;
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
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001fef2f = t158;
    *(uint8_t*)0x7fff001fef2e = t159;
    *(uint8_t*)0x7fff001fef2d = t160;
    *(uint8_t*)0x7fff001fef2c = t161;
    *(uint8_t*)0x7fff001fef2b = t162;
    *(uint8_t*)0x7fff001fef2a = t163;
    *(uint8_t*)0x7fff001fef29 = t164;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t165;
    *(uint8_t*)0x7fff001fef3e = t166;
    *(uint8_t*)0x7fff001fef3d = t167;
    *(uint8_t*)0x7fff001fef3c = t168;
    *(uint8_t*)0x7fff001fef3b = t169;
    *(uint8_t*)0x7fff001fef3a = t170;
    *(uint8_t*)0x7fff001fef39 = t171;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t172;
    *(uint8_t*)0x7fff001fef46 = t173;
    *(uint8_t*)0x7fff001fef45 = t174;
    *(uint8_t*)0x7fff001fef44 = t175;
    *(uint8_t*)0x7fff001fef43 = t176;
    *(uint8_t*)0x7fff001fef42 = t177;
    *(uint8_t*)0x7fff001fef41 = t178;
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
    *(uint8_t*)0x7fff001fef67 = t179;
    *(uint8_t*)0x7fff001fef66 = t180;
    *(uint8_t*)0x7fff001fef65 = t181;
    *(uint8_t*)0x7fff001fef64 = t182;
    *(uint8_t*)0x7fff001fef63 = t183;
    *(uint8_t*)0x7fff001fef62 = t184;
    *(uint8_t*)0x7fff001fef61 = t185;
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
    *(uint8_t*)0x7fff001fef97 = t186;
    *(uint8_t*)0x7fff001fef96 = t187;
    *(uint8_t*)0x7fff001fef95 = t188;
    *(uint8_t*)0x7fff001fef94 = t189;
    *(uint8_t*)0x7fff001fef93 = t190;
    *(uint8_t*)0x7fff001fef92 = t191;
    *(uint8_t*)0x7fff001fef91 = t192;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t193;
    *(uint8_t*)0x7fff001fef9e = t194;
    *(uint8_t*)0x7fff001fef9d = t195;
    *(uint8_t*)0x7fff001fef9c = t196;
    *(uint8_t*)0x7fff001fef9b = t197;
    *(uint8_t*)0x7fff001fef9a = t198;
    *(uint8_t*)0x7fff001fef99 = t199;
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
    *(uint8_t*)0x7fff001fefb7 = t200;
    *(uint8_t*)0x7fff001fefb6 = t201;
    *(uint8_t*)0x7fff001fefb5 = t202;
    *(uint8_t*)0x7fff001fefb4 = t203;
    *(uint8_t*)0x7fff001fefb3 = t204;
    *(uint8_t*)0x7fff001fefb2 = t205;
    *(uint8_t*)0x7fff001fefb1 = t206;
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

    // 0x1403a6ccf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137d23e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137d24c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14137d261: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420d2955: push rbp
    *(uint8_t*)0x7fff001fee37 = t179;
    *(uint8_t*)0x7fff001fee36 = t180;
    *(uint8_t*)0x7fff001fee35 = t181;
    *(uint8_t*)0x7fff001fee34 = t182;
    *(uint8_t*)0x7fff001fee33 = t183;
    *(uint8_t*)0x7fff001fee32 = t184;
    *(uint8_t*)0x7fff001fee31 = t185;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420d2987: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf558185ba52aecf5;

    // 0x1420d298a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1420d299a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf558185ba52aecf6;

    // 0x1420d299d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0x7b;
    *(uint8_t*)0x7fff001fedfd = 0x2c;
    *(uint8_t*)0x7fff001fedfc = 0x51;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0x9e;
    *(uint8_t*)0x7fff001fedf9 = 0xd6;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1420d29a4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x1420d29af: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1420d29d3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb5566c2f8c5617f8;

    // 0x1420d29dc: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2933;

    // 0x1420d2a15: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3005;

    // 0x1420d2a1e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2948;

    // 0x1420d2a44: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3073;

    // 0x1420d2a5c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1420d2ab4: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2abe: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2ae5: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2af1: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2b36: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v3073;

    // 0x1420d2b44: cmp r12, rdx
    *(bytes<0>*)<sym> = v3132;

    // 0x1420d2b63: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2b6e: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2b8b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x58;
    *(uint8_t*)0x7fff001fee16 = 0x53;
    *(uint8_t*)0x7fff001fee15 = 0x5a;
    *(uint8_t*)0x7fff001fee14 = 0xed;
    *(uint8_t*)0x7fff001fee13 = 0x55;
    *(uint8_t*)0x7fff001fee12 = 0xe9;
    *(uint8_t*)0x7fff001fee11 = 0xf6;
    *(uint64_t*)0x7fff001fee10 = v3598;

    // 0x1420d2bc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x51;
    *(uint8_t*)0x7fff001fed7e = 0x5a;
    *(uint8_t*)0x7fff001fed7d = 0x8;
    *(uint8_t*)0x7fff001fed7c = 0xd0;
    *(uint8_t*)0x7fff001fed7b = 0x96;
    *(uint8_t*)0x7fff001fed7a = 0x27;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v3653;

    // 0x1420d2bdf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t207;
    *(uint8_t*)0x7fff001fed86 = t208;
    *(uint8_t*)0x7fff001fed85 = t209;
    *(uint8_t*)0x7fff001fed84 = t210;
    *(uint8_t*)0x7fff001fed83 = t211;
    *(uint8_t*)0x7fff001fed82 = t212;
    *(uint8_t*)0x7fff001fed81 = t213;
    *(uint64_t*)0x7fff001fed80 = v3704;

    // 0x1420d2bf5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t214;
    *(uint8_t*)0x7fff001fedee = t215;
    *(uint8_t*)0x7fff001feded = t216;
    *(uint8_t*)0x7fff001fedec = t217;
    *(uint8_t*)0x7fff001fedeb = t218;
    *(uint8_t*)0x7fff001fedea = t219;
    *(uint8_t*)0x7fff001fede9 = t220;
    *(uint64_t*)0x7fff001fede8 = v3731;

    // 0x1420d2c07: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3746;

    // 0x1420d2c12: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t221;
    *(uint8_t*)0x7fff001fed6e = t222;
    *(uint8_t*)0x7fff001fed6d = t223;
    *(uint8_t*)0x7fff001fed6c = t224;
    *(uint8_t*)0x7fff001fed6b = t225;
    *(uint8_t*)0x7fff001fed6a = t226;
    *(uint8_t*)0x7fff001fed69 = t227;
    *(uint64_t*)0x7fff001fed68 = v3759;

    // 0x1420d2c20: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t228;
    *(uint8_t*)0x7fff001fed66 = t229;
    *(uint8_t*)0x7fff001fed65 = t230;
    *(uint8_t*)0x7fff001fed64 = t231;
    *(uint8_t*)0x7fff001fed63 = t232;
    *(uint8_t*)0x7fff001fed62 = t233;
    *(uint8_t*)0x7fff001fed61 = t234;
    *(uint64_t*)0x7fff001fed60 = v3772;

    // 0x1420d2c2e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t235;
    *(uint8_t*)0x7fff001fed5e = t236;
    *(uint8_t*)0x7fff001fed5d = t237;
    *(uint8_t*)0x7fff001fed5c = t238;
    *(uint8_t*)0x7fff001fed5b = t239;
    *(uint8_t*)0x7fff001fed5a = t240;
    *(uint8_t*)0x7fff001fed59 = t241;
    *(uint64_t*)0x7fff001fed58 = v3785;

    // 0x1420d2c3c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x62;
    *(uint8_t*)0x7fff001fed76 = 0x9e;
    *(uint8_t*)0x7fff001fed75 = 0x2c;
    *(uint8_t*)0x7fff001fed74 = 0xf9;
    *(uint8_t*)0x7fff001fed73 = 0xfd;
    *(uint8_t*)0x7fff001fed72 = 0x2b;
    *(uint8_t*)0x7fff001fed71 = 0xde;
    *(uint64_t*)0x7fff001fed70 = v3798;

    // 0x1420d2c51: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v3723;

    // 0x1420d2db1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t242;
    *(uint8_t*)0x7fff001fed8e = t243;
    *(uint8_t*)0x7fff001fed8d = t244;
    *(uint8_t*)0x7fff001fed8c = t245;
    *(uint8_t*)0x7fff001fed8b = t246;
    *(uint8_t*)0x7fff001fed8a = t247;
    *(uint8_t*)0x7fff001fed89 = t248;
    *(uint64_t*)0x7fff001fed88 = v4094;

    // 0x1420d2df3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4255;

    // 0x1420d2dfe: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4270;

    // 0x1420d2e09: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4285;

    // 0x1420d2e4e: cmp r10, rcx
    *(bytes<0>*)<sym> = t249;

    // 0x1420d2e59: and eax, ebx
    *(bytes<0>*)<sym> = t250;

    // 0x1420d2e5b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t251;
    *(uint8_t*)0x7fff001fedc6 = t252;
    *(uint8_t*)0x7fff001fedc5 = t253;
    *(uint8_t*)0x7fff001fedc4 = t254;
    *(uint8_t*)0x7fff001fedc3 = t255;
    *(uint8_t*)0x7fff001fedc2 = t256;
    *(uint8_t*)0x7fff001fedc1 = t257;
    *(uint64_t*)0x7fff001fedc0 = v4389;

    // 0x1420d2ed1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t258;
    *(uint8_t*)0x7fff001feda6 = t259;
    *(uint8_t*)0x7fff001feda5 = t260;
    *(uint8_t*)0x7fff001feda4 = t261;
    *(uint8_t*)0x7fff001feda3 = t262;
    *(uint8_t*)0x7fff001feda2 = t263;
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint64_t*)0x7fff001feda0 = v4522;

    // 0x1420d2f17: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t265;
    *(uint8_t*)0x7fff001fedae = t266;
    *(uint8_t*)0x7fff001fedad = t267;
    *(uint8_t*)0x7fff001fedac = t268;
    *(uint8_t*)0x7fff001fedab = t269;
    *(uint8_t*)0x7fff001fedaa = t270;
    *(uint8_t*)0x7fff001feda9 = t271;
    *(uint64_t*)0x7fff001feda8 = v4602;

    // 0x1420d2f5d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t272;
    *(uint8_t*)0x7fff001fedbe = t273;
    *(uint8_t*)0x7fff001fedbd = t274;
    *(uint8_t*)0x7fff001fedbc = t275;
    *(uint8_t*)0x7fff001fedbb = t276;
    *(uint8_t*)0x7fff001fedba = t277;
    *(uint8_t*)0x7fff001fedb9 = t278;
    *(uint64_t*)0x7fff001fedb8 = v4682;

    // 0x1420d2f8a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4737;

    // 0x1420d2fa9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4774;

    // 0x1420d2fe7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4862;

    // 0x1420d3111: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd966ebdf17025f;

    // 0x1420d3181: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t279;
    *(uint8_t*)0x7fff001fee1e = t280;
    *(uint8_t*)0x7fff001fee1d = t281;
    *(uint8_t*)0x7fff001fee1c = t282;
    *(uint8_t*)0x7fff001fee1b = t283;
    *(uint8_t*)0x7fff001fee1a = t284;
    *(uint8_t*)0x7fff001fee19 = t285;
    *(uint64_t*)0x7fff001fee18 = v5341;

    // 0x1420d31b5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5399;

    // 0x1420d3269: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5594;

    // 0x1420d3275: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t286;
    *(uint8_t*)0x7fff001fee46 = t287;
    *(uint8_t*)0x7fff001fee45 = t288;
    *(uint8_t*)0x7fff001fee44 = t289;
    *(uint8_t*)0x7fff001fee43 = t290;
    *(uint8_t*)0x7fff001fee42 = t291;
    *(uint8_t*)0x7fff001fee41 = t292;
    *(uint64_t*)0x7fff001fee40 = v5609;

    // 0x1420d3279: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
    *(uint64_t*)0x7fff001fee48 = v5456;

    // 0x1420d327d: mov qword ptr [r13 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
    *(uint64_t*)0x7fff001fee90 = v5495;

    // 0x1420d3281: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
    *(uint64_t*)0x7fff001feec8 = v5517;

    // 0x1420d3288: mov qword ptr [r13 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v5549;

    // 0x1420d329a: movzx eax, al
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x1420d32a7: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
    *(uint64_t*)0x7fff001fef40 = v5699;

    // 0x1420d32c3: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v5734;

    // 0x1420d32db: mov qword ptr [r13 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
    *(uint64_t*)0x7fff001fef98 = v5767;

    // 0x1420d32e6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v5786;

    // 0x1420d3308: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x86;
    *(uint8_t*)0x7fff001fefe6 = 0x8f;
    *(uint8_t*)0x7fff001fefe5 = 0x34;
    *(uint8_t*)0x7fff001fefe4 = 0x5d;
    *(uint8_t*)0x7fff001fefe3 = 0x48;
    *(uint8_t*)0x7fff001fefe2 = 0x32;
    *(uint8_t*)0x7fff001fefe1 = 0x6c;
    *(uint64_t*)0x7fff001fefe0 = v5810;

    // 0x1420d333b: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x61;
    *(uint64_t*)0x7fff001fefe8 = v5865;

    // 0x1403917f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1403917fe;

    // 0x140391806: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x14039180a;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t344;
    *(uint8_t*)0x515a08d09627a36c = t344;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t345;
    *(uint8_t*)0x515a08d09627a36c = t345;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t346;
    *(uint8_t*)0x515a08d09627a36c = t346;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t347;
    *(uint8_t*)0x515a08d09627a36c = t347;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t348;
    *(uint8_t*)0x515a08d09627a36c = t348;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t349;
    *(uint8_t*)0x515a08d09627a36c = t349;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t350;
    *(uint8_t*)0x515a08d09627a36c = t350;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t351;
    *(uint8_t*)0x515a08d09627a36c = t351;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t352;
    *(uint8_t*)0x515a08d09627a36c = t352;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t353;
    *(uint8_t*)0x515a08d09627a36c = t353;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t354;
    *(uint8_t*)0x515a08d09627a36c = t354;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t355;
    *(uint8_t*)0x515a08d09627a36c = t355;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t356;
    *(uint8_t*)0x515a08d09627a36c = t356;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t357;
    *(uint8_t*)0x515a08d09627a36c = t357;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t358;
    *(uint8_t*)0x515a08d09627a36c = t358;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t359;
    *(uint8_t*)0x515a08d09627a36c = t359;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t360;
    *(uint8_t*)0x515a08d09627a36c = t360;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t361;
    *(uint8_t*)0x515a08d09627a36c = t361;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t362;
    *(uint8_t*)0x515a08d09627a36c = t362;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t363;
    *(uint8_t*)0x515a08d09627a36c = t363;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t364;
    *(uint8_t*)0x515a08d09627a36c = t364;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t365;
    *(uint8_t*)0x515a08d09627a36c = t365;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t366;
    *(uint8_t*)0x515a08d09627a36c = t366;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t367;
    *(uint8_t*)0x515a08d09627a36c = t367;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t368;
    *(uint8_t*)0x515a08d09627a36c = t368;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t369;
    *(uint8_t*)0x515a08d09627a36c = t369;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t370;
    *(uint8_t*)0x515a08d09627a36c = t370;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t371;
    *(uint8_t*)0x515a08d09627a36c = t371;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t372;
    *(uint8_t*)0x515a08d09627a36c = t372;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t373;
    *(uint8_t*)0x515a08d09627a36c = t373;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t374;
    *(uint8_t*)0x515a08d09627a36c = t374;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t375;
    *(uint8_t*)0x515a08d09627a36c = t375;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t376;
    *(uint8_t*)0x515a08d09627a36c = t376;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t377;
    *(uint8_t*)0x515a08d09627a36c = t377;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t378;
    *(uint8_t*)0x515a08d09627a36c = t378;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t379;
    *(uint8_t*)0x515a08d09627a36c = t379;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t380;
    *(uint8_t*)0x515a08d09627a36c = t380;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t381;
    *(uint8_t*)0x515a08d09627a36c = t381;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t382;
    *(uint8_t*)0x515a08d09627a36c = t382;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t383;
    *(uint8_t*)0x515a08d09627a36c = t383;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t384;
    *(uint8_t*)0x515a08d09627a36c = t384;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t385;
    *(uint8_t*)0x515a08d09627a36c = t385;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t386;
    *(uint8_t*)0x515a08d09627a36c = t386;
```
