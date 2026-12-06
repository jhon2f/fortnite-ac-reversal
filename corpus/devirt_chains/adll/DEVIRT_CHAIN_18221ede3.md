# Devirtualized pseudocode — chain adll_18221ede3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221ede3` |
| seed | `0xfa2a47ce96dcceeb` |
| insns_emulated | `947` |
| expected_insns | `856` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 847 |
| raw mem_writes | 1040 |
| stmts after lifting | 1887 |
| constant-only writes before fold | 1115 |
| constant-only writes after fold  | 1115 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 537 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x9ab34bbde81d345f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2844)
    t2 = (v3407 - v3409)
    t3 = (v3533 + v2993)
    t4 = (v3540 - v3524)
    t5 = (v3567 + v3559)
    t6 = (v3837 + v3827)
    t7 = (v3852 + v3844)
    t8 = (v3879 - v3875)
    t9 = (v4081 - v4083)
   t10 = (v4083 - v3216)
   t11 = (v4120 + v4110)
   t12 = (v4135 + v4127)
   t13 = (v4147 + v4110)
   t14 = (v4154 - v4162)
   t15 = (v4176 + v4168)
   t16 = (v4200 ^ v4198)
   t17 = (v4202 * v4198)
   t18 = (v4213 >> 0x3c)
   t19 = (v4222 >> 0x20)
   t20 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
   t21 = (v4231 ^ v4209)
   t22 = (v4247 ^ v4245)
   t23 = (v4249 * v4245)
   t24 = (v4260 >> 0x3c)
   t25 = (v4269 >> 0x20)
   t26 = (v4271 >> (zext<64>(extract<7:0>(v4262)) & 0x3f))
   t27 = (v4238 * v4198)
   t28 = (v4278 ^ v4256)
   t29 = (v4289 * v4245)
   t30 = (v4296 ^ v4285)
   t31 = (v4309 ^ v4307)
   t32 = (v4311 * v4307)
   t33 = (v4322 >> 0x3c)
   t34 = (v4331 >> 0x20)
   t35 = (v4333 >> (zext<64>(extract<7:0>(v4324)) & 0x3f))
   t36 = (v4347 + v4300)
   t37 = (v4340 ^ v4318)
   t38 = (v4357 * v4307)
   t39 = (v4190 + v2782)
   t40 = (v4368 + 0xffffffffffffffc0)
   t41 = -(v4190)
   t42 = (v4364 ^ v4285)
   t43 = concat(0x0, ((v4434 == 1) ? 0x1 : 0x0))
   t44 = (v4440 ^ v4438)
   t45 = (v4442 * v4438)
   t46 = (v4453 >> 0x3c)
   t47 = (v4462 >> 0x20)
   t48 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t49 = (v4471 ^ v4449)
   t50 = (v4478 * v4438)
   t51 = (v4485 ^ v4285)
   t52 = concat(0x0, ((v4511 == 1) ? 0x1 : 0x0))
   t53 = (v3008 ^ v4515)
   t54 = (v4517 * v4515)
   t55 = (v4528 >> 0x3c)
   t56 = (v4537 >> 0x20)
   t57 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
   t58 = zext<?>(v4553)
   t59 = (v4546 ^ v4524)
   t60 = (v4568 * v4515)
   t61 = (v4575 ^ v4285)
   t62 = concat(0x0, ((v4601 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4605)
   t64 = zext<?>(v4910)
   t65 = (v4349 * v4911)
   t66 = (v4955 - v4929)
   t67 = (v4965 + v4929)
   t68 = (v5060 - v5067)
   t69 = (v5083 + v5075)
   t70 = (v5377 - v5097)
   t71 = (v5504 - v5097)
   t72 = (v5522 + v5514)
   t73 = (v5766 - v5758)
   t74 = (v5937 - v5097)
   t75 = (v5976 + v5968)
   t76 = (v5758 + v2792)
   t77 = (v6002 + v5994)
   t78 = (v6046 - v6048)
   t79 = concat(extract<63:8>(v5968), 0x0)
   t80 = concat(extract<63:8>(v6092), 0x1)
   t81 = zext<?>(v6111)
   t82 = zext<?>(v6119)
   t83 = zext<?>(v6136)
   t84 = zext<?>(v6155)
   t85 = zext<?>(v6164)
   t86 = (v6167 * v6050)
   t87 = (v6174 + v6048)
   t88 = (v6210 * v6212)
   t89 = (v6218 + v6214)
   t90 = (v6214 - v6230)
   t91 = (v6253 + v6245)
   t92 = (v6287 - v6289)
   t93 = (v6299 * v6291)
   t94 = -(v6289)
   t95 = (v6316 - v6301)
   t96 = (v6332 + v6301)
   t97 = (v6289 + v6336)
   t98 = (v6291 - v6336)
   t99 = -(v6374)
  t100 = (v6455 * v6212)
  t101 = (v6463 - v6457)
  t102 = (v6479 + v6457)
  t103 = (v6491 - v6483)
  t104 = (v6513 + v6511)
  t105 = (v6447 - v6527)
  t106 = -(v6551)
  t107 = (v6626 * v6628)
  t108 = (v6636 - v6634)
  t109 = (v6628 * v6638)
  t110 = (v6650 - v6634)
  t111 = (v6652 - v6646)
  t112 = (v6668 + v6646)
  t113 = (v6634 + v6672)
  t114 = (v6638 - v6672)
  t115 = -(v6710)
  t116 = (v6783 - v6779)
  t117 = (v6817 + v6809)
  t118 = (v6849 + v6841)
  t119 = (v6945 + v6937)
  t120 = (v6967 + v6959)
  t121 = (v6630 + v3049)
  t122 = (v6981 + v6230)
  t123 = (v7037 + v7029)
  t124 = (v7039 + v6016)
  t125 = (v7201 * v7199)
  t126 = (v7207 >> 0x20)
  t127 = (v7216 >> 0x3c)
  t128 = (v7209 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
  t129 = (v7225 ^ v7203)
  t130 = (v7232 * v7199)
  t131 = (v7239 ^ v7091)
  t132 = (v7250 * v7243)
  t133 = (v7256 ^ v7252)
  t134 = (v7243 * v7273)
  t135 = (v7279 ^ v7275)
  t136 = (v7298 * v7197)
  t137 = extract<127:64>((zext<?>(v7298) * zext<?>(v7197)))
  t138 = extract<63:0>(bvudiv(concat(v7301, v7300), zext<?>(v7101)))
  t139 = extract<63:0>(bvurem(concat(v7301, v7300), zext<?>(v7101)))
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2805)
  t218 = extract<55:48>(v2805)
  t219 = extract<47:40>(v2805)
  t220 = extract<39:32>(v2805)
  t221 = extract<31:24>(v2805)
  t222 = extract<23:16>(v2805)
  t223 = extract<15:8>(v2805)
  t224 = extract<63:56>(v2831)
  t225 = extract<55:48>(v2831)
  t226 = extract<47:40>(v2831)
  t227 = extract<39:32>(v2831)
  t228 = extract<31:24>(v2831)
  t229 = extract<23:16>(v2831)
  t230 = extract<15:8>(v2831)
  t231 = extract<63:56>(v2954)
  t232 = extract<55:48>(v2954)
  t233 = extract<47:40>(v2954)
  t234 = extract<39:32>(v2954)
  t235 = extract<31:24>(v2954)
  t236 = extract<23:16>(v2954)
  t237 = extract<15:8>(v2954)
  t238 = extract<63:56>(v2967)
  t239 = extract<55:48>(v2967)
  t240 = extract<47:40>(v2967)
  t241 = extract<39:32>(v2967)
  t242 = extract<31:24>(v2967)
  t243 = extract<23:16>(v2967)
  t244 = extract<15:8>(v2967)
  t245 = extract<63:56>(v2980)
  t246 = extract<55:48>(v2980)
  t247 = extract<47:40>(v2980)
  t248 = extract<39:32>(v2980)
  t249 = extract<31:24>(v2980)
  t250 = extract<23:16>(v2980)
  t251 = extract<15:8>(v2980)
  t252 = extract<63:56>(v2995)
  t253 = extract<55:48>(v2995)
  t254 = extract<47:40>(v2995)
  t255 = extract<39:32>(v2995)
  t256 = extract<31:24>(v2995)
  t257 = extract<23:16>(v2995)
  t258 = extract<15:8>(v2995)
  t259 = extract<63:56>(v3010)
  t260 = extract<55:48>(v3010)
  t261 = extract<47:40>(v3010)
  t262 = extract<39:32>(v3010)
  t263 = extract<31:24>(v3010)
  t264 = extract<23:16>(v3010)
  t265 = extract<15:8>(v3010)
  t266 = extract<63:56>(v3023)
  t267 = extract<55:48>(v3023)
  t268 = extract<47:40>(v3023)
  t269 = extract<39:32>(v3023)
  t270 = extract<31:24>(v3023)
  t271 = extract<23:16>(v3023)
  t272 = extract<15:8>(v3023)
  t273 = extract<63:56>(v3540)
  t274 = extract<55:48>(v3540)
  t275 = extract<47:40>(v3540)
  t276 = extract<39:32>(v3540)
  t277 = extract<31:24>(v3540)
  t278 = extract<23:16>(v3540)
  t279 = extract<15:8>(v3540)
  t280 = extract<63:56>(v3854)
  t281 = extract<55:48>(v3854)
  t282 = extract<47:40>(v3854)
  t283 = extract<39:32>(v3854)
  t284 = extract<31:24>(v3854)
  t285 = extract<23:16>(v3854)
  t286 = extract<15:8>(v3854)
  t287 = extract<63:56>(v4370)
  t288 = extract<55:48>(v4370)
  t289 = extract<47:40>(v4370)
  t290 = extract<39:32>(v4370)
  t291 = extract<31:24>(v4370)
  t292 = extract<23:16>(v4370)
  t293 = extract<15:8>(v4370)
  t294 = (v4412 - v4419)
  t295 = (v4489 - v4496)
  t296 = (extract<31:0>(v4513) & extract<31:0>(v4436))
  t297 = extract<31:24>(v4553)
  t298 = extract<23:16>(v4553)
  t299 = extract<15:8>(v4553)
  t300 = extract<7:0>(v4553)
  t301 = (v4579 - v4586)
  t302 = extract<31:0>(v4603)
  t303 = ((v4601 == 1) ? 0x1 : 0x0)
  t304 = (v4553 & v4605)
  t305 = extract<63:56>(v4911)
  t306 = extract<55:48>(v4911)
  t307 = extract<47:40>(v4911)
  t308 = extract<39:32>(v4911)
  t309 = extract<31:24>(v4910)
  t310 = extract<23:16>(v4910)
  t311 = extract<15:8>(v4910)
  t312 = extract<63:56>(v6016)
  t313 = extract<55:48>(v6016)
  t314 = extract<47:40>(v6016)
  t315 = extract<39:32>(v6016)
  t316 = extract<31:24>(v6016)
  t317 = extract<23:16>(v6016)
  t318 = extract<15:8>(v6016)
  t319 = (0x84 & extract<31:0>(v4603))
  t320 = (v6111 & v4553)
  t321 = (0x1 & v6119)
  t322 = (0x85 & v6136)
  t323 = extract<7:0>(v6155)
  t324 = zext<?>(v6163)
  t325 = extract<63:56>(v6024)
  t326 = extract<55:48>(v6024)
  t327 = extract<47:40>(v6024)
  t328 = extract<39:32>(v6024)
  t329 = extract<31:24>(v6024)
  t330 = extract<23:16>(v6024)
  t331 = extract<15:8>(v6024)
  t332 = extract<63:56>(v6178)
  t333 = extract<55:48>(v6178)
  t334 = extract<47:40>(v6178)
  t335 = extract<39:32>(v6178)
  t336 = extract<31:24>(v6178)
  t337 = extract<23:16>(v6178)
  t338 = extract<15:8>(v6178)
  t339 = extract<63:56>(v6230)
  t340 = extract<55:48>(v6230)
  t341 = extract<47:40>(v6230)
  t342 = extract<39:32>(v6230)
  t343 = extract<31:24>(v6230)
  t344 = extract<23:16>(v6230)
  t345 = extract<15:8>(v6230)
  t346 = extract<63:56>(v6424)
  t347 = extract<55:48>(v6424)
  t348 = extract<47:40>(v6424)
  t349 = extract<39:32>(v6424)
  t350 = extract<31:24>(v6424)
  t351 = extract<23:16>(v6424)
  t352 = extract<15:8>(v6424)
  t353 = extract<63:56>(v6607)
  t354 = extract<55:48>(v6607)
  t355 = extract<47:40>(v6607)
  t356 = extract<39:32>(v6607)
  t357 = extract<31:24>(v6607)
  t358 = extract<23:16>(v6607)
  t359 = extract<15:8>(v6607)
  t360 = extract<63:56>(v6758)
  t361 = extract<55:48>(v6758)
  t362 = extract<47:40>(v6758)
  t363 = extract<39:32>(v6758)
  t364 = extract<31:24>(v6758)
  t365 = extract<23:16>(v6758)
  t366 = extract<15:8>(v6758)
  t367 = extract<63:56>(v7127)
  t368 = extract<55:48>(v7127)
  t369 = extract<47:40>(v7127)
  t370 = extract<39:32>(v7127)
  t371 = extract<31:24>(v7127)
  t372 = extract<23:16>(v7127)
  t373 = extract<15:8>(v7127)
  t374 = extract<63:56>(v7117)
  t375 = extract<55:48>(v7117)
  t376 = extract<47:40>(v7117)
  t377 = extract<39:32>(v7117)
  t378 = extract<31:24>(v7117)
  t379 = extract<23:16>(v7117)
  t380 = extract<15:8>(v7117)
  t381 = extract<63:56>(v7083)
  t382 = extract<55:48>(v7083)
  t383 = extract<47:40>(v7083)
  t384 = extract<39:32>(v7083)
  t385 = extract<31:24>(v7083)
  t386 = extract<23:16>(v7083)
  t387 = extract<15:8>(v7083)
  t388 = (v7139 & v7258)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822d3330: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822ab391: mov rbp, rsp
    rbp = v2770;

    // 0x1822ab39b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822ab3a3: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822ab3b5: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822ab3c1: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1822ab3c6: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1822ab3d2: mov rbx, r13
    rbx = v2848;

    // 0x1822ab3d5: sub rbx, r8
    rbx = t1;

    // 0x1822ab40f: mov rdi, rdx
    rdi = v2910;

    // 0x1822ab433: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822ab43f: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822ab448: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x1822ab454: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v2059;

    // 0x1822ab45c: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x1822ab46b: mov r10, qword ptr [r12 + 0x130]
    r10 = v2057;

    // 0x1822ab473: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x1822ab482: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x1822ab491: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x1822ab49d: mov rcx, qword ptr [r12 + 0x190]
    rcx = v2652;

    // 0x1822ab4a9: mov r15, r8
    r15 = v3051;

    // 0x1822ab4d0: add r14, r15
    r14 = v3096;

    // 0x1822ab4d3: imul r14, rdi
    r14 = v3104;

    // 0x1822ab50b: mov r12, r8
    r12 = v3051;

    // 0x1822ab526: mov r12, r13
    r12 = v2848;

    // 0x1822ab529: add rbx, r8
    rbx = v3208;

    // 0x1822ab533: add rbx, r14
    rbx = v3112;

    // 0x1822ab574: mov r13, rax
    r13 = v3147;

    // 0x1822ab577: add r14, r15
    r14 = v3292;

    // 0x1822ab585: mov r15, r9
    r15 = v2891;

    // 0x1822ab5cb: add rbx, r14
    rbx = v3387;

    // 0x1822ab5ce: mov r8, r12
    r8 = v3216;

    // 0x1822ab5d1: mov r9, qword ptr [rbp - 0x18]
    r9 = v2805;

    // 0x1822ab5d5: sub r8, r9
    r8 = t2;

    // 0x1822ab5e0: mov r8, rcx
    r8 = v3049;

    // 0x1822ab613: imul rbx, rdi
    rbx = v3463;

    // 0x1822ab62b: add r8, rbx
    r8 = v3488;

    // 0x1822ab648: add rbx, rsi
    rbx = t3;

    // 0x1822ab652: sub rbx, r9
    rbx = t4;

    // 0x1822ab65f: add r14, rbx
    r14 = t5;

    // 0x1822ab681: mov rdx, r15
    rdx = v3332;

    // 0x1822ab68c: add r14, rbx
    r14 = v3579;

    // 0x1822ab6bd: imul r8, rdi
    r8 = v3673;

    // 0x1822ab6f5: sub r9, rbx
    r9 = v3733;

    // 0x1822ab708: add r8, rbx
    r8 = v3759;

    // 0x1822ab70f: add r8, r14
    r8 = v3767;

    // 0x1822ab71f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3036;

    // 0x1822ab723: sub r9, rbx
    r9 = v3789;

    // 0x1822ab73a: sub rsi, rbx
    rsi = v2993;

    // 0x1822ab74a: add r9, rsi
    r9 = t6;

    // 0x1822ab757: add r15, r9
    r15 = t7;

    // 0x1822ab761: mov rsi, r14
    rsi = v3808;

    // 0x1822ab764: imul rsi, rdi
    rsi = v3873;

    // 0x1822ab768: mov r9, r15
    r9 = v3854;

    // 0x1822ab76b: sub r9, rsi
    r9 = t8;

    // 0x1822ab772: add r9, rsi
    r9 = v3875;

    // 0x1822ab775: lea rsi, [r9 + rbx]
    rsi = v3893;

    // 0x1822ab780: add r9, rsi
    r9 = v3901;

    // 0x1822ab79e: mov r8, r12
    r8 = v3216;

    // 0x1822ab7bb: imul r9, rdi
    r9 = v3976;

    // 0x1822ab7bf: mov r14, rdi
    r14 = v2912;

    // 0x1822ab7ec: mov rdi, rdx
    rdi = v3616;

    // 0x1822ab7f3: add rsi, rbx
    rsi = v4033;

    // 0x1822ab808: mov rsi, r12
    rsi = v3216;

    // 0x1822ab80b: mov rax, qword ptr [rbp - 0x10]
    rax = v2967;

    // 0x1822ab80f: sub rsi, rax
    rsi = t9;

    // 0x1822ab817: mov rcx, qword ptr [rsi + rax]
    rcx = v3399;

    // 0x1822ab822: sub rax, r12
    rax = t10;

    // 0x1822ab832: add rcx, rax
    rcx = t11;

    // 0x1822ab83f: add rdx, rcx
    rdx = t12;

    // 0x1822ab84f: add rcx, rax
    rcx = t13;

    // 0x1822ab852: imul rdx, r14
    rdx = v4137;

    // 0x1822ab856: mov r12, r14
    r12 = v3988;

    // 0x1822ab859: sub rcx, rdx
    rcx = t14;

    // 0x1822ab866: add r14, rcx
    r14 = t15;

    // 0x1822ab86d: add r14, rdx
    r14 = v4162;

    // 0x1822ab87a: mov rsi, r10
    rsi = v3008;

    // 0x1822ab87d: xor rsi, rdx
    rsi = t16;

    // 0x1822ab880: imul rsi, rdx
    rsi = t17;

    // 0x1822ab884: mov rcx, rsi
    rcx = v4209;

    // 0x1822ab887: shr rcx, 0x3c
    rcx = t18;

    // 0x1822ab88b: mov rax, rsi
    rax = v4209;

    // 0x1822ab88e: shr rax, 0x20
    rax = t19;

    // 0x1822ab892: shr rax, cl
    rax = t20;

    // 0x1822ab895: xor rax, rsi
    rax = t21;

    // 0x1822ab8a2: mov r9, r10
    r9 = v3008;

    // 0x1822ab8a5: xor r9, r8
    r9 = t22;

    // 0x1822ab8a8: imul r9, r8
    r9 = t23;

    // 0x1822ab8ac: mov rcx, r9
    rcx = v4256;

    // 0x1822ab8af: shr rcx, 0x3c
    rcx = t24;

    // 0x1822ab8b3: mov rsi, r9
    rsi = v4256;

    // 0x1822ab8b6: shr rsi, 0x20
    rsi = t25;

    // 0x1822ab8ba: shr rsi, cl
    rsi = t26;

    // 0x1822ab8bd: imul rax, rdx
    rax = t27;

    // 0x1822ab8c1: xor rsi, r9
    rsi = t28;

    // 0x1822ab8c4: imul rsi, r8
    rsi = t29;

    // 0x1822ab8c8: xor rsi, rax
    rsi = t30;

    // 0x1822ab8d5: mov r9, r10
    r9 = v3008;

    // 0x1822ab8d8: xor r9, r8
    r9 = t31;

    // 0x1822ab8db: imul r9, r8
    r9 = t32;

    // 0x1822ab8df: mov rcx, r9
    rcx = v4318;

    // 0x1822ab8e2: shr rcx, 0x3c
    rcx = t33;

    // 0x1822ab8e6: mov rbx, r9
    rbx = v4318;

    // 0x1822ab8e9: shr rbx, 0x20
    rbx = t34;

    // 0x1822ab8ed: shr rbx, cl
    rbx = t35;

    // 0x1822ab8fa: add rdx, rsi
    rdx = t36;

    // 0x1822ab8fd: xor rbx, r9
    rbx = t37;

    // 0x1822ab900: imul rbx, r8
    rbx = t38;

    // 0x1822ab904: lea rcx, [r14 + rbp]
    rcx = t39;

    // 0x1822ab908: add rcx, -0x40
    rcx = t40;

    // 0x1822ab913: neg r14
    r14 = t41;

    // 0x1822ab921: xor rbx, rax
    rbx = t42;

    // 0x1822ab933: sete sil
    rsi = t43;

    // 0x1822ab941: mov r9, r10
    r9 = v3008;

    // 0x1822ab944: xor r9, r8
    r9 = t44;

    // 0x1822ab947: imul r9, r8
    r9 = t45;

    // 0x1822ab94b: mov rcx, r9
    rcx = v4449;

    // 0x1822ab94e: shr rcx, 0x3c
    rcx = t46;

    // 0x1822ab952: mov rbx, r9
    rbx = v4449;

    // 0x1822ab955: shr rbx, 0x20
    rbx = t47;

    // 0x1822ab959: shr rbx, cl
    rbx = t48;

    // 0x1822ab95c: xor rbx, r9
    rbx = t49;

    // 0x1822ab95f: imul rbx, r8
    rbx = t50;

    // 0x1822ab963: xor rbx, rax
    rbx = t51;

    // 0x1822ab975: sete dil
    rdi = t52;

    // 0x1822ab983: xor r10, r8
    r10 = t53;

    // 0x1822ab986: imul r10, r8
    r10 = t54;

    // 0x1822ab98a: mov rcx, r10
    rcx = v4524;

    // 0x1822ab98d: shr rcx, 0x3c
    rcx = t55;

    // 0x1822ab991: mov r9, r10
    r9 = v4524;

    // 0x1822ab994: shr r9, 0x20
    r9 = t56;

    // 0x1822ab998: shr r9, cl
    r9 = t57;

    // 0x1822ab99b: and edi, esi
    rdi = t58;

    // 0x1822ab9a0: xor r9, r10
    r9 = t59;

    // 0x1822ab9a3: imul r9, r8
    r9 = t60;

    // 0x1822ab9a7: xor r9, rax
    r9 = t61;

    // 0x1822ab9b9: sete cl
    rcx = t62;

    // 0x1822ab9bc: mov r15d, ecx
    r15 = t63;

    // 0x1822ab9cc: mov r14, qword ptr [rbp - 0x20]
    r14 = v2818;

    // 0x1822ab9d0: mov r9, r14
    r9 = v4617;

    // 0x1822ab9da: mov rcx, r9
    rcx = v4628;

    // 0x1822ab9e1: mov rsi, r9
    rsi = v4628;

    // 0x1822ab9f5: mov rbx, r14
    rbx = v4617;

    // 0x1822ab9ff: mov rcx, rbx
    rcx = v4668;

    // 0x1822aba06: mov rax, rbx
    rax = v4668;

    // 0x1822aba2e: mov r10, rcx
    r10 = v4728;

    // 0x1822aba3f: mov r8, r14
    r8 = v4617;

    // 0x1822aba49: mov rcx, r8
    rcx = v4759;

    // 0x1822aba50: mov r9, r8
    r9 = v4759;

    // 0x1822aba71: mov rbx, rcx
    rbx = v4808;

    // 0x1822aba82: mov r8, r14
    r8 = v4617;

    // 0x1822aba8c: mov rcx, r8
    rcx = v4839;

    // 0x1822aba93: mov r9, r8
    r9 = v4839;

    // 0x1822abab4: mov r8, rcx
    r8 = v4888;

    // 0x1822ababb: mov ecx, edi
    rcx = t58;

    // 0x1822ababd: and ecx, r15d
    rcx = t64;

    // 0x1822abac4: imul rdx, rcx
    rdx = t65;

    // 0x1822abacb: mov rdi, r12
    rdi = v4166;

    // 0x1822abae1: sub rsi, rdx
    rsi = t66;

    // 0x1822abae4: imul rsi, rcx
    rsi = v4957;

    // 0x1822abae8: mov rcx, rbx
    rcx = v4815;

    // 0x1822abafb: mov r9, rcx
    r9 = v4989;

    // 0x1822abb0f: mov r8, r14
    r8 = v4617;

    // 0x1822abb19: mov rcx, r8
    rcx = v5020;

    // 0x1822abb20: mov rbx, r8
    rbx = v5020;

    // 0x1822abb34: add rsi, rdx
    rsi = t67;

    // 0x1822abb37: sub rbx, rsi
    rbx = t68;

    // 0x1822abb44: add r15, rbx
    r15 = t69;

    // 0x1822abb4b: add r15, rsi
    r15 = v5067;

    // 0x1822abb58: mov rdi, r14
    rdi = v4617;

    // 0x1822abb62: mov rcx, rdi
    rcx = v5116;

    // 0x1822abb69: mov rsi, rdi
    rsi = v5116;

    // 0x1822abb7d: mov rbx, r14
    rbx = v4617;

    // 0x1822abb87: mov rcx, rbx
    rcx = v5156;

    // 0x1822abb8e: mov rax, rbx
    rax = v5156;

    // 0x1822abbc0: mov rdi, r14
    rdi = v4617;

    // 0x1822abbca: mov rcx, rdi
    rcx = v5234;

    // 0x1822abbd1: mov r8, rdi
    r8 = v5234;

    // 0x1822abbfc: mov r8, r14
    r8 = v4617;

    // 0x1822abbff: mov r9, r14
    r9 = v4617;

    // 0x1822abc09: mov rcx, r8
    rcx = v5303;

    // 0x1822abc10: mov rbx, r8
    rbx = v5303;

    // 0x1822abc34: mov rdi, r13
    rdi = v3304;

    // 0x1822abc46: sub r14, r15
    r14 = t70;

    // 0x1822abc61: mov r8, rcx
    r8 = v5415;

    // 0x1822abc72: mov rsi, r9
    rsi = v5294;

    // 0x1822abc7c: mov rcx, rsi
    rcx = v5446;

    // 0x1822abc83: mov rdi, rsi
    rdi = v5446;

    // 0x1822abc9e: mov rax, rdi
    rax = v5486;

    // 0x1822abca1: sub rax, r15
    rax = t71;

    // 0x1822abca4: sub rax, r14
    rax = v5506;

    // 0x1822abcb1: add r10, rax
    r10 = t72;

    // 0x1822abcbe: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4068;

    // 0x1822abcc2: mov rsi, rdi
    rsi = v5534;

    // 0x1822abcc5: xor rsi, r9
    rsi = v5532;

    // 0x1822abccc: mov rcx, rsi
    rcx = v5545;

    // 0x1822abcd3: mov rdx, rsi
    rdx = v5545;

    // 0x1822abce7: mov rax, rdi
    rax = v5534;

    // 0x1822abcea: mov r12, rdi
    r12 = v5534;

    // 0x1822abced: xor rax, rbx
    rax = v5574;

    // 0x1822abcf4: mov rcx, rax
    rcx = v5587;

    // 0x1822abcfb: mov r13, rax
    r13 = v5587;

    // 0x1822abd2d: mov r9, r12
    r9 = v5578;

    // 0x1822abd30: xor r9, rax
    r9 = v5654;

    // 0x1822abd37: mov rcx, r9
    rcx = v5665;

    // 0x1822abd3e: mov rbx, r9
    rbx = v5665;

    // 0x1822abd69: mov r8, qword ptr [rbp - 0x30]
    r8 = v3616;

    // 0x1822abd7c: add r13, r15
    r13 = v5097;

    // 0x1822abd89: sub rsi, r13
    rsi = t73;

    // 0x1822abda1: mov rax, r12
    rax = v5578;

    // 0x1822abda4: xor rax, r9
    rax = v5789;

    // 0x1822abdab: mov rcx, rax
    rcx = v5800;

    // 0x1822abdb2: mov r11, rax
    r11 = v5800;

    // 0x1822abddb: mov r9, rcx
    r9 = v5871;

    // 0x1822abde8: mov rax, r12
    rax = v5578;

    // 0x1822abdeb: xor rax, r8
    rax = v5875;

    // 0x1822abdf2: mov rcx, rax
    rcx = v5886;

    // 0x1822abdf9: mov r11, rax
    r11 = v5886;

    // 0x1822abe00: shr r11, cl
    r11 = v5901;

    // 0x1822abe07: mov r12, r9
    r12 = v5873;

    // 0x1822abe17: sub r11, r15
    r11 = t74;

    // 0x1822abe1a: sub r11, r14
    r11 = v5944;

    // 0x1822abe1d: sub r11, r10
    r11 = v5952;

    // 0x1822abe20: sub r11, rsi
    r11 = v5960;

    // 0x1822abe2d: add rax, r11
    rax = t75;

    // 0x1822abe30: add r13, qword ptr [rbp - 0x50]
    r13 = t76;

    // 0x1822abe34: add r13, rsi
    r13 = v5986;

    // 0x1822abe41: add rcx, r13
    rcx = t77;

    // 0x1822abe48: add rcx, rax
    rcx = v6004;

    // 0x1822abe4b: mov r9, rcx
    r9 = v6016;

    // 0x1822abe52: mov rax, qword ptr [rbp - 0x70]
    rax = v4888;

    // 0x1822abe5a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2954;

    // 0x1822abe61: mov r15, qword ptr [rbp - 0x20]
    r15 = v2818;

    // 0x1822abe65: sub r10, r15
    r10 = t78;

    // 0x1822abe76: mov r11b, byte ptr [rbp - 2]
    r11 = t79;

    // 0x1822abe81: mov rax, qword ptr [rbp - 0xa0]
    rax = v4370;

    // 0x1822abe88: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4397;

    // 0x1822abe93: setne al
    rax = t80;

    // 0x1822abe9f: and edi, dword ptr [rbp - 0x44]
    rdi = t81;

    // 0x1822abea2: and edi, dword ptr [rbp - 0x48]
    rdi = t82;

    // 0x1822abea5: or al, r11b
    rax = t80;

    // 0x1822abeab: and eax, edi
    rax = t83;

    // 0x1822abead: mov r14, qword ptr [rbp - 0x60]
    r14 = v5415;

    // 0x1822abeb1: or eax, r14d
    rax = t83;

    // 0x1822abeb8: and esi, eax
    rsi = t84;

    // 0x1822abeba: movzx eax, sil
    rax = t85;

    // 0x1822abebe: or eax, r12d
    rax = t85;

    // 0x1822abec1: imul rax, r10
    rax = t86;

    // 0x1822abec5: add rax, r15
    rax = t87;

    // 0x1822abec8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x1822abee0: mov r9, qword ptr [rbp - 0x28]
    r9 = v4911;

    // 0x1822abee4: imul rsi, r9
    rsi = t88;

    // 0x1822abef2: add rdi, rsi
    rdi = t89;

    // 0x1822abef5: mov rax, qword ptr [rbp - 0xa8]
    rax = v4937;

    // 0x1822abefc: imul rdi, rax
    rdi = v6220;

    // 0x1822abf04: sub rsi, rdi
    rsi = t90;

    // 0x1822abf11: add r8, rsi
    r8 = t91;

    // 0x1822abf14: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4989;

    // 0x1822abf23: or rdi, rax
    rdi = v6228;

    // 0x1822abf26: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2980;

    // 0x1822abf2d: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2995;

    // 0x1822abf34: sub rbx, r13
    rbx = t92;

    // 0x1822abf37: mov r11, r9
    r11 = v6212;

    // 0x1822abf3a: imul r11, rbx
    r11 = t93;

    // 0x1822abf3e: mov r8, rdi
    r8 = v6280;

    // 0x1822abf41: mov r15, qword ptr [rbp - 0x10]
    r15 = v5387;

    // 0x1822abf45: or r8, r15
    r8 = v6305;

    // 0x1822abf48: sub rdx, r13
    rdx = t94;

    // 0x1822abf4b: sub rdx, r11
    rdx = t95;

    // 0x1822abf4e: imul rdx, r8
    rdx = v6324;

    // 0x1822abf52: add rdx, r11
    rdx = t96;

    // 0x1822abf55: add r13, rdx
    r13 = t97;

    // 0x1822abf58: sub rbx, rdx
    rbx = t98;

    // 0x1822abf5b: mov r11, rbx
    r11 = v6352;

    // 0x1822abf62: add r13, r11
    r13 = v6344;

    // 0x1822abf65: add rdx, r11
    rdx = v6336;

    // 0x1822abf68: sub rbx, r11
    rbx = v6352;

    // 0x1822abf6b: neg rdx
    rdx = t99;

    // 0x1822abf6e: mov r10, qword ptr [rbp - 0x68]
    r10 = v5743;

    // 0x1822abf76: add r13, rdx
    r13 = v6366;

    // 0x1822abf79: sub rbx, rdx
    rbx = v6382;

    // 0x1822abf80: add rbx, r13
    rbx = v6404;

    // 0x1822abf87: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3010;

    // 0x1822abf8e: mov rax, qword ptr [rbp - 0x18]
    rax = v4068;

    // 0x1822abf92: sub rbx, rax
    rbx = v6443;

    // 0x1822abf95: mov rdx, rbx
    rdx = v6447;

    // 0x1822abf98: imul rdx, r9
    rdx = t100;

    // 0x1822abf9c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3579;

    // 0x1822abfa3: sub r11, rax
    r11 = v6461;

    // 0x1822abfa6: sub r11, rdx
    r11 = t101;

    // 0x1822abfa9: imul r11, rdi
    r11 = v6471;

    // 0x1822abfad: add r11, rdx
    r11 = t102;

    // 0x1822abfb0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3540;

    // 0x1822abfb7: sub rdx, r11
    rdx = t103;

    // 0x1822abfba: mov r13, r11
    r13 = v6483;

    // 0x1822abfbd: sub rdx, rax
    rdx = v6493;

    // 0x1822abfc0: mov r11, rdx
    r11 = v6503;

    // 0x1822abfcd: add rdx, r11
    rdx = t104;

    // 0x1822abfd4: add rdx, r13
    rdx = v6501;

    // 0x1822abfd7: sub rbx, rdx
    rbx = t105;

    // 0x1822abfda: mov r11, rbx
    r11 = v6535;

    // 0x1822abfe1: mov r15, r14
    r15 = v6144;

    // 0x1822abfe4: add rdx, r11
    rdx = v6527;

    // 0x1822abfe7: sub rbx, r11
    rbx = v6535;

    // 0x1822abfea: add rax, rdx
    rax = v6551;

    // 0x1822abfed: neg rdx
    rdx = t106;

    // 0x1822abff4: add rax, rdx
    rax = v6567;

    // 0x1822abff7: sub rbx, rdx
    rbx = v6559;

    // 0x1822abffe: add rbx, rax
    rbx = v6587;

    // 0x1822ac012: mov r11, qword ptr [rbp - 0x28]
    r11 = v4911;

    // 0x1822ac016: imul rdx, r11
    rdx = t107;

    // 0x1822ac01a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2831;

    // 0x1822ac021: mov r13, qword ptr [rbp - 0x108]
    r13 = v3023;

    // 0x1822ac028: sub r13, rbx
    r13 = t108;

    // 0x1822ac02b: imul r11, r13
    r11 = t109;

    // 0x1822ac02f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4097;

    // 0x1822ac036: sub rax, rbx
    rax = t110;

    // 0x1822ac039: sub rax, r11
    rax = t111;

    // 0x1822ac03c: imul rax, r8
    rax = v6660;

    // 0x1822ac040: add rax, r11
    rax = t112;

    // 0x1822ac043: add rbx, rax
    rbx = t113;

    // 0x1822ac046: sub r13, rax
    r13 = t114;

    // 0x1822ac049: mov r8, r13
    r8 = v6688;

    // 0x1822ac050: add rbx, r8
    rbx = v6680;

    // 0x1822ac053: add rax, r8
    rax = v6672;

    // 0x1822ac056: sub r13, r8
    r13 = v6688;

    // 0x1822ac059: neg rax
    rax = t115;

    // 0x1822ac060: add rbx, rax
    rbx = v6702;

    // 0x1822ac063: sub r13, rax
    r13 = v6718;

    // 0x1822ac06a: add r13, rbx
    r13 = v6738;

    // 0x1822ac074: mov r14, rcx
    r14 = v6186;

    // 0x1822ac077: imul rdi, qword ptr [rbp - 0xd0]
    rdi = v3808;

    // 0x1822ac07f: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3854;

    // 0x1822ac086: sub r13, rdi
    r13 = t116;

    // 0x1822ac089: mov rax, qword ptr [rbp - 0x10]
    rax = v5387;

    // 0x1822ac091: add r13, rdi
    r13 = v6779;

    // 0x1822ac094: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6265;

    // 0x1822ac098: sub rsi, rcx
    rsi = v6245;

    // 0x1822ac0a5: add rdi, rsi
    rdi = t117;

    // 0x1822ac0ac: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3036;

    // 0x1822ac0b0: add rbx, r13
    rbx = v6799;

    // 0x1822ac0b3: sub rsi, rdi
    rsi = v6809;

    // 0x1822ac0c0: add r8, rsi
    r8 = t118;

    // 0x1822ac0c7: or r15, r10
    r15 = v6398;

    // 0x1822ac0ca: or r15, r12
    r15 = v5919;

    // 0x1822ac0d4: add r13, rbx
    r13 = v6833;

    // 0x1822ac0fa: sub rsi, r8
    rsi = v6841;

    // 0x1822ac107: add r11, rsi
    r11 = t119;

    // 0x1822ac10e: sub rsi, r11
    rsi = v6937;

    // 0x1822ac11b: add rbx, rsi
    rbx = t120;

    // 0x1822ac122: add rdx, qword ptr [rbp - 0xd8]
    rdx = t121;

    // 0x1822ac129: add rdx, qword ptr [rbp - 0x20]
    rdx = t122;

    // 0x1822ac12d: add rdx, rcx
    rdx = v6989;

    // 0x1822ac130: add rdx, rdi
    rdx = v6997;

    // 0x1822ac133: add rdx, r8
    rdx = v7005;

    // 0x1822ac136: add rdx, r11
    rdx = v7013;

    // 0x1822ac139: add rdx, rbx
    rdx = v7021;

    // 0x1822ac146: add rax, rdx
    rax = t123;

    // 0x1822ac149: add rax, qword ptr [rbp - 0x30]
    rax = t124;

    // 0x1822ac14d: mov r12, r14
    r12 = v6777;

    // 0x1822ac157: pop rbp
    rbp = v2057;

    // 0x18222392b: mov rsp, r12
    rsp = v7055;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6178;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6424;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6607;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6758;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6889;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7137;

    // 0x18005c632: mov rsi, rdx
    rsi = v7091;

    // 0x18005c635: imul rsi, r11
    rsi = t125;

    // 0x18005c639: mov rax, rsi
    rax = v7203;

    // 0x18005c63c: shr rax, 0x20
    rax = t126;

    // 0x18005c640: mov rcx, rsi
    rcx = v7203;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t127;

    // 0x18005c647: shr rax, cl
    rax = t128;

    // 0x18005c64a: xor rax, rsi
    rax = t129;

    // 0x18005c64d: imul rax, r11
    rax = t130;

    // 0x18005c651: xor rax, rdx
    rax = t131;

    // 0x18005c65e: imul rdx, rax
    rdx = t132;

    // 0x18005c66c: xor rcx, rdx
    rcx = t133;

    // 0x18005c67e: imul rax, rdx
    rax = t134;

    // 0x18005c68c: xor rsi, rax
    rsi = t135;

    // 0x18005c68f: mov r11, rcx
    r11 = v7258;

    // 0x18005c697: mov rax, r11
    rax = v7288;

    // 0x18005c69a: mul r10
    rax = t136;
    rdx = t137;

    // 0x18005c69d: div r8
    rax = t138;
    rdx = t139;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t147;
    *(uint8_t*)0x7fff001fee6e = t148;
    *(uint8_t*)0x7fff001fee6d = t149;
    *(uint8_t*)0x7fff001fee6c = t150;
    *(uint8_t*)0x7fff001fee6b = t151;
    *(uint8_t*)0x7fff001fee6a = t152;
    *(uint8_t*)0x7fff001fee69 = t153;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t161;
    *(uint8_t*)0x7fff001fee7e = t162;
    *(uint8_t*)0x7fff001fee7d = t163;
    *(uint8_t*)0x7fff001fee7c = t164;
    *(uint8_t*)0x7fff001fee7b = t165;
    *(uint8_t*)0x7fff001fee7a = t166;
    *(uint8_t*)0x7fff001fee79 = t167;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t168;
    *(uint8_t*)0x7fff001fee96 = t169;
    *(uint8_t*)0x7fff001fee95 = t170;
    *(uint8_t*)0x7fff001fee94 = t171;
    *(uint8_t*)0x7fff001fee93 = t172;
    *(uint8_t*)0x7fff001fee92 = t173;
    *(uint8_t*)0x7fff001fee91 = t174;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t175;
    *(uint8_t*)0x7fff001feeae = t176;
    *(uint8_t*)0x7fff001feead = t177;
    *(uint8_t*)0x7fff001feeac = t178;
    *(uint8_t*)0x7fff001feeab = t179;
    *(uint8_t*)0x7fff001feeaa = t180;
    *(uint8_t*)0x7fff001feea9 = t181;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t182;
    *(uint8_t*)0x7fff001fef1e = t183;
    *(uint8_t*)0x7fff001fef1d = t184;
    *(uint8_t*)0x7fff001fef1c = t185;
    *(uint8_t*)0x7fff001fef1b = t186;
    *(uint8_t*)0x7fff001fef1a = t187;
    *(uint8_t*)0x7fff001fef19 = t188;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t189;
    *(uint8_t*)0x7fff001fef5e = t190;
    *(uint8_t*)0x7fff001fef5d = t191;
    *(uint8_t*)0x7fff001fef5c = t192;
    *(uint8_t*)0x7fff001fef5b = t193;
    *(uint8_t*)0x7fff001fef5a = t194;
    *(uint8_t*)0x7fff001fef59 = t195;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t196;
    *(uint8_t*)0x7fff001fef76 = t197;
    *(uint8_t*)0x7fff001fef75 = t198;
    *(uint8_t*)0x7fff001fef74 = t199;
    *(uint8_t*)0x7fff001fef73 = t200;
    *(uint8_t*)0x7fff001fef72 = t201;
    *(uint8_t*)0x7fff001fef71 = t202;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t203;
    *(uint8_t*)0x7fff001fefa6 = t204;
    *(uint8_t*)0x7fff001fefa5 = t205;
    *(uint8_t*)0x7fff001fefa4 = t206;
    *(uint8_t*)0x7fff001fefa3 = t207;
    *(uint8_t*)0x7fff001fefa2 = t208;
    *(uint8_t*)0x7fff001fefa1 = t209;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t210;
    *(uint8_t*)0x7fff001fefae = t211;
    *(uint8_t*)0x7fff001fefad = t212;
    *(uint8_t*)0x7fff001fefac = t213;
    *(uint8_t*)0x7fff001fefab = t214;
    *(uint8_t*)0x7fff001fefaa = t215;
    *(uint8_t*)0x7fff001fefa9 = t216;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221edfa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822d3341: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822d3352: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822ab390: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822ab39f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x70;
    *(uint8_t*)0x7fff001fede6 = 0x80;
    *(uint8_t*)0x7fff001fede5 = 0x8a;
    *(uint8_t*)0x7fff001fede4 = 0x1e;
    *(uint8_t*)0x7fff001fede3 = 0x4;
    *(uint8_t*)0x7fff001fede2 = 0xa1;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1822ab3a8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t217;
    *(uint8_t*)0x7fff001fee1e = t218;
    *(uint8_t*)0x7fff001fee1d = t219;
    *(uint8_t*)0x7fff001fee1c = t220;
    *(uint8_t*)0x7fff001fee1b = t221;
    *(uint8_t*)0x7fff001fee1a = t222;
    *(uint8_t*)0x7fff001fee19 = t223;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1822ab3b1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1822ab3ba: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t224;
    *(uint8_t*)0x7fff001fed26 = t225;
    *(uint8_t*)0x7fff001fed25 = t226;
    *(uint8_t*)0x7fff001fed24 = t227;
    *(uint8_t*)0x7fff001fed23 = t228;
    *(uint8_t*)0x7fff001fed22 = t229;
    *(uint8_t*)0x7fff001fed21 = t230;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x1822ab3e2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcea004853d3fa57b;

    // 0x1822ab3f6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcea004853d3fa57c;

    // 0x1822ab409: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdf371924f82578c;

    // 0x1822ab41c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdf371924f82578b;

    // 0x1822ab422: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1822ab42f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x1822ab438: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t231;
    *(uint8_t*)0x7fff001fed76 = t232;
    *(uint8_t*)0x7fff001fed75 = t233;
    *(uint8_t*)0x7fff001fed74 = t234;
    *(uint8_t*)0x7fff001fed73 = t235;
    *(uint8_t*)0x7fff001fed72 = t236;
    *(uint8_t*)0x7fff001fed71 = t237;
    *(uint64_t*)0x7fff001fed70 = v2954;

    // 0x1822ab444: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x1822ab44d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t245;
    *(uint8_t*)0x7fff001fed3e = t246;
    *(uint8_t*)0x7fff001fed3d = t247;
    *(uint8_t*)0x7fff001fed3c = t248;
    *(uint8_t*)0x7fff001fed3b = t249;
    *(uint8_t*)0x7fff001fed3a = t250;
    *(uint8_t*)0x7fff001fed39 = t251;
    *(uint64_t*)0x7fff001fed38 = v2980;

    // 0x1822ab464: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t252;
    *(uint8_t*)0x7fff001fed46 = t253;
    *(uint8_t*)0x7fff001fed45 = t254;
    *(uint8_t*)0x7fff001fed44 = t255;
    *(uint8_t*)0x7fff001fed43 = t256;
    *(uint8_t*)0x7fff001fed42 = t257;
    *(uint8_t*)0x7fff001fed41 = t258;
    *(uint64_t*)0x7fff001fed40 = v2995;

    // 0x1822ab47b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t259;
    *(uint8_t*)0x7fff001fed36 = t260;
    *(uint8_t*)0x7fff001fed35 = t261;
    *(uint8_t*)0x7fff001fed34 = t262;
    *(uint8_t*)0x7fff001fed33 = t263;
    *(uint8_t*)0x7fff001fed32 = t264;
    *(uint8_t*)0x7fff001fed31 = t265;
    *(uint64_t*)0x7fff001fed30 = v3010;

    // 0x1822ab48a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t266;
    *(uint8_t*)0x7fff001fed2e = t267;
    *(uint8_t*)0x7fff001fed2d = t268;
    *(uint8_t*)0x7fff001fed2c = t269;
    *(uint8_t*)0x7fff001fed2b = t270;
    *(uint8_t*)0x7fff001fed2a = t271;
    *(uint8_t*)0x7fff001fed29 = t272;
    *(uint64_t*)0x7fff001fed28 = v3023;

    // 0x1822ab499: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x1822ab4c1: cmp r14, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822ab4e1: cmp r11, r15
    *(bytes<0>*)<sym> = 0xeec33b85d47d2c7f;

    // 0x1822ab4e4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1822ab4f4: cmp r11, r15
    *(bytes<0>*)<sym> = 0xeec33b85d47d2c80;

    // 0x1822ab504: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1822ab518: cmp rbx, r12
    *(bytes<0>*)<sym> = v3171;

    // 0x1822ab58c: mov qword ptr [rbx + r8], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3306;

    // 0x1822ab5dc: mov qword ptr [r8 + r9], rbx
    *(uint8_t*)0x7 = 0x4a;
    *(uint8_t*)0x6 = 0x75;
    *(uint8_t*)0x5 = 0x9b;
    *(uint8_t*)0x4 = 0xbf;
    *(uint8_t*)0x3 = 0xf6;
    *(uint8_t*)0x2 = 0xe1;
    *(uint8_t*)0x1 = 0xf4;
    *(uint64_t*)0x0 = v3399;

    // 0x1822ab64b: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t273;
    *(uint8_t*)0x7fff001fed4e = t274;
    *(uint8_t*)0x7fff001fed4d = t275;
    *(uint8_t*)0x7fff001fed4c = t276;
    *(uint8_t*)0x7fff001fed4b = t277;
    *(uint8_t*)0x7fff001fed4a = t278;
    *(uint8_t*)0x7fff001fed49 = t279;
    *(uint64_t*)0x7fff001fed48 = v3540;

    // 0x1822ab66f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x17;
    *(uint8_t*)0x7fff001fed52 = 0x3d;
    *(uint8_t*)0x7fff001fed51 = 0x12;
    *(uint64_t*)0x7fff001fed50 = v3579;

    // 0x1822ab68f: mov qword ptr [r8 + r9], r14
    *(uint8_t*)0x1821d39b7 = 0x0;
    *(uint8_t*)0x1821d39b6 = 0x0;
    *(uint8_t*)0x1821d39b5 = 0x0;
    *(uint8_t*)0x1821d39b4 = 0x0;
    *(uint8_t*)0x1821d39b3 = 0x17;
    *(uint8_t*)0x1821d39b2 = 0x3d;
    *(uint8_t*)0x1821d39b1 = 0x12;
    *(uint64_t*)0x1821d39b0 = v3626;

    // 0x1822ab733: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xe5;
    *(uint8_t*)0x7fff001fed62 = 0x5;
    *(uint8_t*)0x7fff001fed61 = 0x27;
    *(uint64_t*)0x7fff001fed60 = v3808;

    // 0x1822ab75a: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t280;
    *(uint8_t*)0x7fff001fed6e = t281;
    *(uint8_t*)0x7fff001fed6d = t282;
    *(uint8_t*)0x7fff001fed6c = t283;
    *(uint8_t*)0x7fff001fed6b = t284;
    *(uint8_t*)0x7fff001fed6a = t285;
    *(uint8_t*)0x7fff001fed69 = t286;
    *(uint64_t*)0x7fff001fed68 = v3854;

    // 0x1822ab78d: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x1821d39bf = 0x0;
    *(uint8_t*)0x1821d39be = 0x0;
    *(uint8_t*)0x1821d39bd = 0x0;
    *(uint8_t*)0x1821d39bc = 0x0;
    *(uint8_t*)0x1821d39bb = 0xe5;
    *(uint8_t*)0x1821d39ba = 0x5;
    *(uint8_t*)0x1821d39b9 = 0x27;
    *(uint64_t*)0x1821d39b8 = v3915;

    // 0x1822ab7a1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v3049;

    // 0x1822ab7ef: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3616;

    // 0x1822ab804: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4068;

    // 0x1822ab81b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x4a;
    *(uint8_t*)0x7fff001fed86 = 0x75;
    *(uint8_t*)0x7fff001fed85 = 0x9b;
    *(uint8_t*)0x7fff001fed84 = 0xbf;
    *(uint8_t*)0x7fff001fed83 = 0xf6;
    *(uint8_t*)0x7fff001fed82 = 0xe1;
    *(uint8_t*)0x7fff001fed81 = 0xf4;
    *(uint64_t*)0x7fff001fed80 = v4097;

    // 0x1822ab90c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t287;
    *(uint8_t*)0x7fff001fed96 = t288;
    *(uint8_t*)0x7fff001fed95 = t289;
    *(uint8_t*)0x7fff001fed94 = t290;
    *(uint8_t*)0x7fff001fed93 = t291;
    *(uint8_t*)0x7fff001fed92 = t292;
    *(uint8_t*)0x7fff001fed91 = t293;
    *(uint64_t*)0x7fff001fed90 = v4370;

    // 0x1822ab91a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4397;

    // 0x1822ab930: cmp rbx, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x1822ab972: cmp rbx, rcx
    *(bytes<0>*)<sym> = t295;

    // 0x1822ab99b: and edi, esi
    *(bytes<0>*)<sym> = t296;

    // 0x1822ab99d: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = t297;
    *(uint8_t*)0x7fff001fedea = t298;
    *(uint8_t*)0x7fff001fede9 = t299;
    *(uint8_t*)0x7fff001fede8 = t300;
    *(uint32_t*)0x7fff001fede8 = v4553;

    // 0x1822ab9b6: cmp r9, rax
    *(bytes<0>*)<sym> = t301;

    // 0x1822ab9bc: mov r15d, ecx
    *(bytes<0>*)<sym> = t302;

    // 0x1822ab9bf: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint32_t*)0x7fff001fedec = t302;

    // 0x1822aba31: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1d;
    *(uint8_t*)0x7fff001fedbe = 0xa;
    *(uint8_t*)0x7fff001fedbd = 0x21;
    *(uint8_t*)0x7fff001fedbc = 0xa9;
    *(uint8_t*)0x7fff001fedbb = 0x4f;
    *(uint8_t*)0x7fff001fedba = 0x1b;
    *(uint8_t*)0x7fff001fedb9 = 0x40;
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x1822aba74: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xec;
    *(uint8_t*)0x7fff001fedb6 = 0xd3;
    *(uint8_t*)0x7fff001fedb5 = 0x14;
    *(uint8_t*)0x7fff001fedb4 = 0xe7;
    *(uint8_t*)0x7fff001fedb3 = 0xc3;
    *(uint8_t*)0x7fff001fedb2 = 0xc3;
    *(uint8_t*)0x7fff001fedb1 = 0x16;
    *(uint64_t*)0x7fff001fedb0 = v4808;

    // 0x1822abab7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xad;
    *(uint8_t*)0x7fff001fedc6 = 0xc3;
    *(uint8_t*)0x7fff001fedc5 = 0xe5;
    *(uint8_t*)0x7fff001fedc4 = 0x77;
    *(uint8_t*)0x7fff001fedc3 = 0x1;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0x40;
    *(uint64_t*)0x7fff001fedc0 = v4888;

    // 0x1822ababd: and ecx, r15d
    *(bytes<0>*)<sym> = t304;

    // 0x1822abac0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t305;
    *(uint8_t*)0x7fff001fee0e = t306;
    *(uint8_t*)0x7fff001fee0d = t307;
    *(uint8_t*)0x7fff001fee0c = t308;
    *(uint8_t*)0x7fff001fee0b = t309;
    *(uint8_t*)0x7fff001fee0a = t310;
    *(uint8_t*)0x7fff001fee09 = t311;
    *(uint64_t*)0x7fff001fee08 = v4911;

    // 0x1822abad0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4937;

    // 0x1822abafe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4989;

    // 0x1822abc4c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5387;

    // 0x1822abc64: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5415;

    // 0x1822abc97: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xed;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x1e;
    *(uint8_t*)0x7fff001fedac = 0x28;
    *(uint8_t*)0x7fff001fedab = 0x1c;
    *(uint8_t*)0x7fff001fedaa = 0xc8;
    *(uint8_t*)0x7fff001feda9 = 0xdc;
    *(uint64_t*)0x7fff001feda8 = v5486;

    // 0x1822abd74: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5743;

    // 0x1822abdd5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6831d99153a36ec5;

    // 0x1822abe4e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v6016;

    // 0x1822abe9f: and edi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t319;

    // 0x1822abea2: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t320;

    // 0x1822abeab: and eax, edi
    *(bytes<0>*)<sym> = t321;

    // 0x1822abeb8: and esi, eax
    *(bytes<0>*)<sym> = t322;

    // 0x1822abeba: movzx eax, sil
    *(bytes<0>*)<sym> = t323;
    *(bytes<0>*)<sym> = t324;

    // 0x1822abecf: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v6024;

    // 0x1822abed2: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v6178;

    // 0x1822abf00: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t339;
    *(uint8_t*)0x7fff001fee16 = t340;
    *(uint8_t*)0x7fff001fee15 = t341;
    *(uint8_t*)0x7fff001fee14 = t342;
    *(uint8_t*)0x7fff001fee13 = t343;
    *(uint8_t*)0x7fff001fee12 = t344;
    *(uint8_t*)0x7fff001fee11 = t345;
    *(uint64_t*)0x7fff001fee10 = v6230;

    // 0x1822abf1f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6265;

    // 0x1822abf83: mov qword ptr [rcx + 0x68], rbx
    *(uint8_t*)0x7fff001feeaf = t346;
    *(uint8_t*)0x7fff001feeae = t347;
    *(uint8_t*)0x7fff001feead = t348;
    *(uint8_t*)0x7fff001feeac = t349;
    *(uint8_t*)0x7fff001feeab = t350;
    *(uint8_t*)0x7fff001feeaa = t351;
    *(uint8_t*)0x7fff001feea9 = t352;
    *(uint64_t*)0x7fff001feea8 = v6424;

    // 0x1822ac001: mov qword ptr [rcx + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = t353;
    *(uint8_t*)0x7fff001fefa6 = t354;
    *(uint8_t*)0x7fff001fefa5 = t355;
    *(uint8_t*)0x7fff001fefa4 = t356;
    *(uint8_t*)0x7fff001fefa3 = t357;
    *(uint8_t*)0x7fff001fefa2 = t358;
    *(uint8_t*)0x7fff001fefa1 = t359;
    *(uint64_t*)0x7fff001fefa0 = v6607;

    // 0x1822ac06d: mov qword ptr [rcx + 0x168], r13
    *(uint8_t*)0x7fff001fefaf = t360;
    *(uint8_t*)0x7fff001fefae = t361;
    *(uint8_t*)0x7fff001fefad = t362;
    *(uint8_t*)0x7fff001fefac = t363;
    *(uint8_t*)0x7fff001fefab = t364;
    *(uint8_t*)0x7fff001fefaa = t365;
    *(uint8_t*)0x7fff001fefa9 = t366;
    *(uint64_t*)0x7fff001fefa8 = v6758;

    // 0x1822ac0d7: mov qword ptr [r14 + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe5;
    *(uint8_t*)0x7fff001fefca = 0x5;
    *(uint8_t*)0x7fff001fefc9 = 0x27;
    *(uint64_t*)0x7fff001fefc8 = v6889;

    // 0x1822ac0f3: mov qword ptr [r14 + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xfd;
    *(uint8_t*)0x7fff001fefdd = 0xa9;
    *(uint8_t*)0x7fff001fefdc = 0x6a;
    *(uint8_t*)0x7fff001fefdb = 0x39;
    *(uint8_t*)0x7fff001fefda = 0x41;
    *(uint8_t*)0x7fff001fefd9 = 0xf4;
    *(uint64_t*)0x7fff001fefd8 = v6918;

    // 0x18222392e: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x182223933;

    // 0x18222393b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x182223940;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t367;
    *(uint8_t*)0x7fff001feff6 = t368;
    *(uint8_t*)0x7fff001feff5 = t369;
    *(uint8_t*)0x7fff001feff4 = t370;
    *(uint8_t*)0x7fff001feff3 = t371;
    *(uint8_t*)0x7fff001feff2 = t372;
    *(uint8_t*)0x7fff001feff1 = t373;
    *(uint64_t*)0x7fff001feff0 = v7127;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t374;
    *(uint8_t*)0x7fff001fefee = t375;
    *(uint8_t*)0x7fff001fefed = t376;
    *(uint8_t*)0x7fff001fefec = t377;
    *(uint8_t*)0x7fff001fefeb = t378;
    *(uint8_t*)0x7fff001fefea = t379;
    *(uint8_t*)0x7fff001fefe9 = t380;
    *(uint64_t*)0x7fff001fefe8 = v7117;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t381;
    *(uint8_t*)0x7fff001fefe6 = t382;
    *(uint8_t*)0x7fff001fefe5 = t383;
    *(uint8_t*)0x7fff001fefe4 = t384;
    *(uint8_t*)0x7fff001fefe3 = t385;
    *(uint8_t*)0x7fff001fefe2 = t386;
    *(uint8_t*)0x7fff001fefe1 = t387;
    *(uint64_t*)0x7fff001fefe0 = v7083;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7139;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t388;
```
