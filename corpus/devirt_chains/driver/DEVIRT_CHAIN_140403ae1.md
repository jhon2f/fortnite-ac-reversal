# Devirtualized pseudocode — chain driver_140403ae1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140403ae1` |
| seed | `0xde586cad989aee7c` |
| insns_emulated | `4000` |
| expected_insns | `849` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df89a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 791 |
| raw mem_writes | 7343 |
| stmts after lifting | 8134 |
| constant-only writes before fold | 7347 |
| constant-only writes after fold  | 7347 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6723 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140331e68
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df89a3
```

## CSE common sub-expressions

```
    t1 = (v3890 ^ v3888)
    t2 = (v3894 * v3888)
    t3 = (v3905 >> 0x3c)
    t4 = (v3914 >> 0x20)
    t5 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
    t6 = (v3923 ^ v3901)
    t7 = (v3957 * v3888)
    t8 = (v3970 ^ v3968)
    t9 = (v3974 * v3968)
   t10 = (v3985 >> 0x3c)
   t11 = (v3994 >> 0x20)
   t12 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t13 = (v4003 ^ v3981)
   t14 = (v4010 * v3968)
   t15 = (v4017 ^ v3964)
   t16 = (v4030 ^ v4028)
   t17 = (v4032 * v4028)
   t18 = (v4043 >> 0x3c)
   t19 = (v4052 >> 0x20)
   t20 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t21 = (v4068 + v4021)
   t22 = (v4061 ^ v4039)
   t23 = (v4078 * v4028)
   t24 = (v4085 ^ v3964)
   t25 = (v4098 ^ v4096)
   t26 = (v4111 * v4096)
   t27 = (v4122 >> 0x3c)
   t28 = (v4131 >> 0x20)
   t29 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
   t30 = (v4147 ^ v4089)
   t31 = (v4140 ^ v4118)
   t32 = (v4156 * v4096)
   t33 = (v4163 ^ v3964)
   t34 = (v4174 ^ v4167)
   t35 = (v4176 | v4149)
   t36 = concat(0x0, ((v4220 == 1) ? 0x1 : 0x0))
   t37 = (v4226 ^ v4224)
   t38 = (v4228 * v4224)
   t39 = (v4239 >> 0x3c)
   t40 = (v4248 >> 0x20)
   t41 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t42 = (v4257 ^ v4235)
   t43 = (v4264 * v4224)
   t44 = (v4271 ^ v3964)
   t45 = concat(0x0, ((v4297 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4301)
   t47 = (v4302 * v4070)
   t48 = (v4319 ^ v4317)
   t49 = (v4323 * v4317)
   t50 = (v4334 >> 0x3c)
   t51 = (v4343 >> 0x20)
   t52 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t53 = (v4361 ^ v4359)
   t54 = (v4363 * v4359)
   t55 = (v4374 >> 0x3c)
   t56 = (v4383 >> 0x20)
   t57 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t58 = (v4352 ^ v4330)
   t59 = (v4399 * v4317)
   t60 = (v4392 ^ v4370)
   t61 = (v4410 * v4359)
   t62 = (v4406 ^ v4417)
   t63 = (v4428 ^ v4421)
   t64 = (v4452 ^ v4450)
   t65 = (v4454 * v4450)
   t66 = (v4465 >> 0x3c)
   t67 = (v4474 >> 0x20)
   t68 = (v4476 >> (zext<64>(extract<7:0>(v4467)) & 0x3f))
   t69 = (v4483 ^ v4461)
   t70 = (v4490 * v4450)
   t71 = (v4497 ^ v4417)
   t72 = (v4508 ^ v4501)
   t73 = (v4567 - v4309)
   t74 = (v4569 + 0x23131)
   t75 = (v4600 | v4517)
   t76 = concat(0x373b1b, ((v4607 == 1) ? 0x1 : 0x0))
   t77 = (v4613 ^ v4611)
   t78 = (v4628 * v4611)
   t79 = (v4639 >> 0x3c)
   t80 = (v4648 >> 0x20)
   t81 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t82 = (v4657 ^ v4635)
   t83 = (v4664 * v4611)
   t84 = concat(0x0, (0x1 & ((v4607 == 1) ? 0x1 : 0x0)))
   t85 = (v4671 ^ v4417)
   t86 = (v4689 ^ v4682)
   t87 = concat(0x0, ((v4696 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4714)
   t89 = zext<?>(v4717)
   t90 = (v4740 ^ v4738)
   t91 = (v4742 * v4738)
   t92 = (v4753 >> 0x3c)
   t93 = (v4762 >> 0x20)
   t94 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t95 = (v4771 ^ v4749)
   t96 = (v4778 * v4738)
   t97 = (v4785 ^ v4417)
   t98 = (v4796 + v4309)
   t99 = (v4309 + v4585)
  t100 = (v4789 - v4828)
  t101 = (v4844 + v4836)
  t102 = (v4846 * v4725)
  t103 = (v4828 + v5043)
  t104 = (v5077 - v5069)
  t105 = (v5285 - v5069)
  t106 = (v5287 - v5104)
  t107 = (v5316 + v5308)
  t108 = (v5370 + v5069)
  t109 = (v5391 - v5383)
  t110 = (v5807 - v5069)
  t111 = (v5809 - v5104)
  t112 = (v5841 + v5833)
  t113 = (v5851 + v4809)
  t114 = (v5853 + v5043)
  t115 = (v5861 + v5370)
  t116 = (v5877 + v5900)
  t117 = (v5946 - v5938)
  t118 = (v5956 + v5948)
  t119 = (v6043 | v4510)
  t120 = (v6060 - v6062)
  t121 = (v6045 | v4430)
  t122 = concat(extract<63:8>(v6158), ((v6097 == 0) ? 0x1 : 0x0))
  t123 = concat(extract<63:8>(v6158), (((v6097 == 0) ? 0x1 : 0x0) & 0xd6))
  t124 = zext<?>(v6206)
  t125 = (v6207 | v6198)
  t126 = (v6209 * v6064)
  t127 = (v6216 + v6062)
  t128 = (v6239 | v4718)
  t129 = (v6198 | v6241)
  t130 = (v6248 * v6256)
  t131 = (v6299 | v6241)
  t132 = (v6306 * v6313)
  t133 = (v6319 * v6315)
  t134 = (v6321 + v2813)
  t135 = (v6315 * v6339)
  t136 = (v6341 + v6335)
  t137 = (v6643 * v6635)
  t138 = (v6651 - v6645)
  t139 = (v6635 - v6645)
  t140 = (v6659 + v6683)
  t141 = (v6675 - v6683)
  t142 = (v6732 * v6256)
  t143 = (v6869 + v4809)
  t144 = (v6896 * v6898)
  t145 = (v6898 * v6904)
  t146 = (v6910 + v6906)
  t147 = (v6906 - v6920)
  t148 = (v6932 + v6924)
  t149 = (v6946 + v6954)
  t150 = (v6956 + 0x66c47)
  t151 = (v6900 + v6867)
  t152 = (v6976 + v6920)
  t153 = (v7008 + v7000)
  t154 = (v7010 + v5910)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v3972)
  t240 = extract<55:48>(v3972)
  t241 = extract<47:40>(v3972)
  t242 = extract<39:32>(v3972)
  t243 = extract<31:24>(v3972)
  t244 = extract<23:16>(v3972)
  t245 = extract<15:8>(v3972)
  t246 = (v4275 - v4282)
  t247 = (extract<31:0>(v4299) & extract<31:0>(v4222))
  t248 = extract<63:56>(v4430)
  t249 = extract<55:48>(v4430)
  t250 = extract<47:40>(v4430)
  t251 = extract<39:32>(v4430)
  t252 = extract<31:24>(v4430)
  t253 = extract<23:16>(v4430)
  t254 = extract<15:8>(v4430)
  t255 = extract<63:56>(v4510)
  t256 = extract<55:48>(v4510)
  t257 = extract<47:40>(v4510)
  t258 = extract<39:32>(v4510)
  t259 = extract<31:24>(v4510)
  t260 = extract<23:16>(v4510)
  t261 = extract<15:8>(v4510)
  t262 = extract<63:56>(v4585)
  t263 = extract<55:48>(v4585)
  t264 = extract<47:40>(v4585)
  t265 = extract<39:32>(v4585)
  t266 = extract<31:24>(v4585)
  t267 = extract<23:16>(v4585)
  t268 = extract<15:8>(v4585)
  t269 = extract<63:56>(v4321)
  t270 = extract<55:48>(v4321)
  t271 = extract<47:40>(v4321)
  t272 = extract<39:32>(v4321)
  t273 = extract<31:24>(v4321)
  t274 = extract<23:16>(v4321)
  t275 = extract<15:8>(v4321)
  t276 = extract<63:56>(v4691)
  t277 = extract<55:48>(v4691)
  t278 = extract<47:40>(v4691)
  t279 = extract<39:32>(v4691)
  t280 = extract<31:24>(v4691)
  t281 = extract<23:16>(v4691)
  t282 = extract<15:8>(v4691)
  t283 = (0x1 & ((v4607 == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v4713)
  t285 = (extract<31:0>(v4711) & v4714)
  t286 = extract<63:56>(v4718)
  t287 = extract<55:48>(v4718)
  t288 = extract<47:40>(v4718)
  t289 = extract<39:32>(v4718)
  t290 = extract<31:24>(v4717)
  t291 = extract<23:16>(v4717)
  t292 = extract<15:8>(v4717)
  t293 = extract<63:56>(v4809)
  t294 = extract<55:48>(v4809)
  t295 = extract<47:40>(v4809)
  t296 = extract<39:32>(v4809)
  t297 = extract<31:24>(v4809)
  t298 = extract<23:16>(v4809)
  t299 = extract<15:8>(v4809)
  t300 = extract<63:56>(v5043)
  t301 = extract<55:48>(v5043)
  t302 = extract<47:40>(v5043)
  t303 = extract<39:32>(v5043)
  t304 = extract<31:24>(v5043)
  t305 = extract<23:16>(v5043)
  t306 = extract<15:8>(v5043)
  t307 = extract<63:56>(v5104)
  t308 = extract<55:48>(v5104)
  t309 = extract<47:40>(v5104)
  t310 = extract<39:32>(v5104)
  t311 = extract<31:24>(v5104)
  t312 = extract<23:16>(v5104)
  t313 = extract<15:8>(v5104)
  t314 = extract<63:56>(v5370)
  t315 = extract<55:48>(v5370)
  t316 = extract<47:40>(v5370)
  t317 = extract<39:32>(v5370)
  t318 = extract<31:24>(v5370)
  t319 = extract<23:16>(v5370)
  t320 = extract<15:8>(v5370)
  t321 = extract<63:56>(v5627)
  t322 = extract<55:48>(v5627)
  t323 = extract<47:40>(v5627)
  t324 = extract<39:32>(v5627)
  t325 = extract<31:24>(v5627)
  t326 = extract<23:16>(v5627)
  t327 = extract<15:8>(v5627)
  t328 = extract<63:56>(v5655)
  t329 = extract<55:48>(v5655)
  t330 = extract<47:40>(v5655)
  t331 = extract<39:32>(v5655)
  t332 = extract<31:24>(v5655)
  t333 = extract<23:16>(v5655)
  t334 = extract<15:8>(v5655)
  t335 = extract<63:56>(v5910)
  t336 = extract<55:48>(v5910)
  t337 = extract<47:40>(v5910)
  t338 = extract<39:32>(v5910)
  t339 = extract<31:24>(v5910)
  t340 = extract<23:16>(v5910)
  t341 = extract<15:8>(v5910)
  t342 = extract<63:56>(v6158)
  t343 = extract<55:48>(v6158)
  t344 = extract<47:40>(v6158)
  t345 = extract<39:32>(v6158)
  t346 = extract<31:24>(v6158)
  t347 = extract<23:16>(v6158)
  t348 = extract<15:8>(v6158)
  t349 = (((v6097 == 0) ? 0x1 : 0x0) & 0xd6)
  t350 = zext<?>(v6205)
  t351 = extract<63:56>(v6220)
  t352 = extract<55:48>(v6220)
  t353 = extract<47:40>(v6220)
  t354 = extract<39:32>(v6220)
  t355 = extract<31:24>(v6220)
  t356 = extract<23:16>(v6220)
  t357 = extract<15:8>(v6220)
  t358 = extract<63:56>(v6256)
  t359 = extract<55:48>(v6256)
  t360 = extract<47:40>(v6256)
  t361 = extract<39:32>(v6256)
  t362 = extract<31:24>(v6256)
  t363 = extract<23:16>(v6256)
  t364 = extract<15:8>(v6256)
  t365 = extract<63:56>(v6278)
  t366 = extract<55:48>(v6278)
  t367 = extract<47:40>(v6278)
  t368 = extract<39:32>(v6278)
  t369 = extract<31:24>(v6278)
  t370 = extract<23:16>(v6278)
  t371 = extract<15:8>(v6278)
  t372 = extract<63:56>(v6441)
  t373 = extract<55:48>(v6441)
  t374 = extract<47:40>(v6441)
  t375 = extract<39:32>(v6441)
  t376 = extract<31:24>(v6441)
  t377 = extract<23:16>(v6441)
  t378 = extract<15:8>(v6441)
  t379 = extract<63:56>(v6241)
  t380 = extract<55:48>(v6241)
  t381 = extract<47:40>(v6241)
  t382 = extract<39:32>(v6241)
  t383 = extract<31:24>(v6241)
  t384 = extract<23:16>(v6241)
  t385 = extract<15:8>(v6241)
  t386 = extract<63:56>(v6709)
  t387 = extract<55:48>(v6709)
  t388 = extract<47:40>(v6709)
  t389 = extract<39:32>(v6709)
  t390 = extract<31:24>(v6709)
  t391 = extract<23:16>(v6709)
  t392 = extract<15:8>(v6709)
  t393 = extract<63:56>(v6744)
  t394 = extract<55:48>(v6744)
  t395 = extract<47:40>(v6744)
  t396 = extract<39:32>(v6744)
  t397 = extract<31:24>(v6744)
  t398 = extract<23:16>(v6744)
  t399 = extract<15:8>(v6744)
  t400 = extract<63:56>(v6877)
  t401 = extract<55:48>(v6877)
  t402 = extract<47:40>(v6877)
  t403 = extract<39:32>(v6877)
  t404 = extract<31:24>(v6877)
  t405 = extract<23:16>(v6877)
  t406 = extract<15:8>(v6877)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416500ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14124950c: mov rbp, rsp
    rbp = v2783;

    // 0x141249516: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14124951e: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x14124953f: mov rcx, rax
    rcx = v2805;

    // 0x141249553: mov rax, r10
    rax = v2813;

    // 0x1412495aa: mov rdi, r8
    rdi = v2957;

    // 0x1412495ad: mov r11, r8
    r11 = v2957;

    // 0x1412495b0: imul rdi, rax
    rdi = v2965;

    // 0x14124960d: imul r9, rax
    r9 = v3079;

    // 0x14124962a: mov rdx, rcx
    rdx = v3129;

    // 0x141249631: mov rax, r11
    rax = v2967;

    // 0x14124963a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141249647: mov r15, rcx
    r15 = v3162;

    // 0x141249651: mov r12, rcx
    r12 = v3162;

    // 0x141249669: mov rbx, r11
    rbx = v3213;

    // 0x141249677: add rbx, r9
    rbx = v3226;

    // 0x141249681: mov rsi, r14
    rsi = v3238;

    // 0x141249688: add rsi, rbx
    rsi = v3230;

    // 0x1412496a8: add r13, r13
    r13 = v3277;

    // 0x1412496b5: add rsi, r8
    rsi = v3292;

    // 0x1412496b8: mov r8, rsi
    r8 = v3294;

    // 0x1412496bb: sub rsi, r13
    rsi = v3294;

    // 0x14124970e: mov r13, rdi
    r13 = v3268;

    // 0x14124976a: mov rsi, r13
    rsi = v3545;

    // 0x14124978a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3020;

    // 0x14124978e: imul rdi, r15
    rdi = v3575;

    // 0x141249799: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2813;

    // 0x1412497cd: mov rcx, rbx
    rcx = v3674;

    // 0x1412497d3: mov r12, qword ptr [rbp - 0x18]
    r12 = v2942;

    // 0x1412497d7: imul rcx, r12
    rcx = v3678;

    // 0x141249801: mov rcx, rbx
    rcx = v3674;

    // 0x141249807: imul rcx, r12
    rcx = v3757;

    // 0x14124983d: mov rcx, rbx
    rcx = v3674;

    // 0x141249843: imul rcx, r12
    rcx = v3845;

    // 0x141249855: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x141249859: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x141249867: mov r8, rax
    r8 = v3886;

    // 0x14124986a: mov r9, rax
    r9 = v3886;

    // 0x14124986d: xor r8, rdi
    r8 = t1;

    // 0x141249870: imul r8, rdi
    r8 = t2;

    // 0x141249874: mov rcx, r8
    rcx = v3901;

    // 0x141249877: shr rcx, 0x3c
    rcx = t3;

    // 0x14124987b: mov rdx, r8
    rdx = v3901;

    // 0x14124987e: shr rdx, 0x20
    rdx = t4;

    // 0x141249882: shr rdx, cl
    rdx = t5;

    // 0x14124988c: mov rax, r10
    rax = v3937;

    // 0x141249896: xor rdx, r8
    rdx = t6;

    // 0x141249899: imul rdx, rdi
    rdx = t7;

    // 0x1412498a7: mov rdi, r9
    rdi = v3892;

    // 0x1412498aa: mov r11, r9
    r11 = v3892;

    // 0x1412498ad: xor rdi, rsi
    rdi = t8;

    // 0x1412498b0: imul rdi, rsi
    rdi = t9;

    // 0x1412498b4: mov rcx, rdi
    rcx = v3981;

    // 0x1412498b7: shr rcx, 0x3c
    rcx = t10;

    // 0x1412498bb: mov r8, rdi
    r8 = v3981;

    // 0x1412498be: shr r8, 0x20
    r8 = t11;

    // 0x1412498c2: shr r8, cl
    r8 = t12;

    // 0x1412498c5: xor r8, rdi
    r8 = t13;

    // 0x1412498c8: imul r8, rsi
    r8 = t14;

    // 0x1412498cc: xor r8, rdx
    r8 = t15;

    // 0x1412498d9: mov r10, r11
    r10 = v3972;

    // 0x1412498dc: xor r10, r9
    r10 = t16;

    // 0x1412498df: imul r10, r9
    r10 = t17;

    // 0x1412498e3: mov rcx, r10
    rcx = v4039;

    // 0x1412498e6: shr rcx, 0x3c
    rcx = t18;

    // 0x1412498ea: mov rdi, r10
    rdi = v4039;

    // 0x1412498ed: shr rdi, 0x20
    rdi = t19;

    // 0x1412498f1: shr rdi, cl
    rdi = t20;

    // 0x1412498fe: add rsi, r8
    rsi = t21;

    // 0x141249901: xor rdi, r10
    rdi = t22;

    // 0x141249904: imul rdi, r9
    rdi = t23;

    // 0x141249908: xor rdi, rdx
    rdi = t24;

    // 0x141249915: mov r9, r11
    r9 = v3972;

    // 0x14124991f: xor r9, r8
    r9 = t25;

    // 0x141249922: imul r9, r8
    r9 = t26;

    // 0x141249926: mov rcx, r9
    rcx = v4118;

    // 0x141249929: shr rcx, 0x3c
    rcx = t27;

    // 0x14124992d: mov r10, r9
    r10 = v4118;

    // 0x141249930: shr r10, 0x20
    r10 = t28;

    // 0x141249934: shr r10, cl
    r10 = t29;

    // 0x141249941: xor rcx, rdi
    rcx = t30;

    // 0x141249944: xor r10, r9
    r10 = t31;

    // 0x141249947: imul r10, r8
    r10 = t32;

    // 0x14124994b: xor r10, rdx
    r10 = t33;

    // 0x141249958: xor r8, r10
    r8 = t34;

    // 0x14124995b: mov rdi, rbx
    rdi = v3674;

    // 0x141249961: imul rdi, r12
    rdi = v4185;

    // 0x14124996e: or r8, rcx
    r8 = t35;

    // 0x141249971: sete dil
    rdi = t36;

    // 0x14124997f: mov r9, r11
    r9 = v3972;

    // 0x141249982: xor r9, r8
    r9 = t37;

    // 0x141249985: imul r9, r8
    r9 = t38;

    // 0x141249989: mov rcx, r9
    rcx = v4235;

    // 0x14124998c: shr rcx, 0x3c
    rcx = t39;

    // 0x141249990: mov r10, r9
    r10 = v4235;

    // 0x141249993: shr r10, 0x20
    r10 = t40;

    // 0x141249997: shr r10, cl
    r10 = t41;

    // 0x14124999a: xor r10, r9
    r10 = t42;

    // 0x14124999d: imul r10, r8
    r10 = t43;

    // 0x1412499a1: xor r10, rdx
    r10 = t44;

    // 0x1412499b4: sete r13b
    r13 = t45;

    // 0x1412499b8: and r13d, edi
    r13 = t46;

    // 0x1412499bb: imul r13, rsi
    r13 = t47;

    // 0x1412499bf: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x1412499c6: mov r9, r14
    r9 = v3884;

    // 0x1412499d3: mov r8, rcx
    r8 = v4313;

    // 0x1412499d6: mov rax, rcx
    rax = v4313;

    // 0x1412499d9: xor r8, rdi
    r8 = t48;

    // 0x1412499dc: imul r8, rdi
    r8 = t49;

    // 0x1412499e0: mov rcx, r8
    rcx = v4330;

    // 0x1412499e3: shr rcx, 0x3c
    rcx = t50;

    // 0x1412499e7: mov rsi, r8
    rsi = v4330;

    // 0x1412499ea: shr rsi, 0x20
    rsi = t51;

    // 0x1412499ee: shr rsi, cl
    rsi = t52;

    // 0x1412499fb: mov r11, rax
    r11 = v4321;

    // 0x1412499fe: xor r11, r10
    r11 = t53;

    // 0x141249a01: imul r11, r10
    r11 = t54;

    // 0x141249a05: mov rcx, r11
    rcx = v4370;

    // 0x141249a08: shr rcx, 0x3c
    rcx = t55;

    // 0x141249a0c: mov rdx, r11
    rdx = v4370;

    // 0x141249a0f: shr rdx, 0x20
    rdx = t56;

    // 0x141249a13: shr rdx, cl
    rdx = t57;

    // 0x141249a16: xor rsi, r8
    rsi = t58;

    // 0x141249a19: imul rsi, rdi
    rsi = t59;

    // 0x141249a1d: xor rdx, r11
    rdx = t60;

    // 0x141249a20: imul rdx, r10
    rdx = t61;

    // 0x141249a24: xor rsi, rdx
    rsi = t62;

    // 0x141249a31: xor rcx, rsi
    rcx = t63;

    // 0x141249a34: mov r10, rcx
    r10 = v4430;

    // 0x141249a48: mov rdi, rax
    rdi = v4321;

    // 0x141249a4b: xor rdi, rsi
    rdi = t64;

    // 0x141249a4e: imul rdi, rsi
    rdi = t65;

    // 0x141249a52: mov rcx, rdi
    rcx = v4461;

    // 0x141249a55: shr rcx, 0x3c
    rcx = t66;

    // 0x141249a59: mov r8, rdi
    r8 = v4461;

    // 0x141249a5c: shr r8, 0x20
    r8 = t67;

    // 0x141249a60: shr r8, cl
    r8 = t68;

    // 0x141249a63: xor r8, rdi
    r8 = t69;

    // 0x141249a66: imul r8, rsi
    r8 = t70;

    // 0x141249a6a: xor r8, rdx
    r8 = t71;

    // 0x141249a77: xor rcx, r8
    rcx = t72;

    // 0x141249a7a: mov rdi, rcx
    rdi = v4510;

    // 0x141249a84: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x141249a92: mov r11, rcx
    r11 = v4530;

    // 0x141249aa6: sub r14, r13
    r14 = t73;

    // 0x141249aa9: add r14, 0x23131
    r14 = t74;

    // 0x141249ab0: imul r14, rsi
    r14 = v4577;

    // 0x141249ab8: mov rcx, r10
    rcx = v4437;

    // 0x141249abb: or rcx, rdi
    rcx = t75;

    // 0x141249abe: sete bl
    rbx = t76;

    // 0x141249acb: mov rdi, rax
    rdi = v4321;

    // 0x141249ace: mov r10, rax
    r10 = v4321;

    // 0x141249ad8: xor rdi, rsi
    rdi = t77;

    // 0x141249adb: imul rdi, rsi
    rdi = t78;

    // 0x141249adf: mov rcx, rdi
    rcx = v4635;

    // 0x141249ae2: shr rcx, 0x3c
    rcx = t79;

    // 0x141249ae6: mov r8, rdi
    r8 = v4635;

    // 0x141249ae9: shr r8, 0x20
    r8 = t80;

    // 0x141249aed: shr r8, cl
    r8 = t81;

    // 0x141249af0: xor r8, rdi
    r8 = t82;

    // 0x141249af3: imul r8, rsi
    r8 = t83;

    // 0x141249af7: and r12b, bl
    r12 = t84;

    // 0x141249afa: xor r8, rdx
    r8 = t85;

    // 0x141249b07: xor rax, r8
    rax = t86;

    // 0x141249b16: sete cl
    rcx = t87;

    // 0x141249b19: movzx eax, r12b
    rax = t88;

    // 0x141249b1d: and ecx, eax
    rcx = t89;

    // 0x141249b1f: mov rbx, rcx
    rbx = v4718;

    // 0x141249b33: mov rsi, r10
    rsi = v4615;

    // 0x141249b36: xor rsi, rax
    rsi = t90;

    // 0x141249b39: imul rsi, rax
    rsi = t91;

    // 0x141249b3d: mov rcx, rsi
    rcx = v4749;

    // 0x141249b40: shr rcx, 0x3c
    rcx = t92;

    // 0x141249b44: mov rdi, rsi
    rdi = v4749;

    // 0x141249b47: shr rdi, 0x20
    rdi = t93;

    // 0x141249b4b: shr rdi, cl
    rdi = t94;

    // 0x141249b4e: xor rdi, rsi
    rdi = t95;

    // 0x141249b51: imul rdi, rax
    rdi = t96;

    // 0x141249b55: xor rdi, rdx
    rdi = t97;

    // 0x141249b58: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x141249b62: add rax, r13
    rax = t98;

    // 0x141249b6c: add r13, r14
    r13 = t99;

    // 0x141249b6f: sub rdi, r13
    rdi = t100;

    // 0x141249b7c: add r9, rdi
    r9 = t101;

    // 0x141249b89: mov r10, qword ptr [rbp - 0x88]
    r10 = v3162;

    // 0x141249b90: mov rsi, r10
    rsi = v4856;

    // 0x141249b93: xor rsi, rdx
    rsi = v4854;

    // 0x141249b9a: mov rcx, rsi
    rcx = v4867;

    // 0x141249ba1: mov rax, rsi
    rax = v4867;

    // 0x141249bb5: mov r8, r10
    r8 = v4856;

    // 0x141249bb8: mov r14, r10
    r14 = v4856;

    // 0x141249bbb: xor r8, rdi
    r8 = v4896;

    // 0x141249bc2: mov rcx, r8
    rcx = v4909;

    // 0x141249bc9: mov r10, r8
    r10 = v4909;

    // 0x141249bfb: mov rdi, r14
    rdi = v4900;

    // 0x141249bfe: xor rdi, rsi
    rdi = v4976;

    // 0x141249c05: mov rcx, rdi
    rcx = v4987;

    // 0x141249c0c: mov r8, rdi
    r8 = v4987;

    // 0x141249c2d: imul r9, rbx
    r9 = t102;

    // 0x141249c3b: mov rsi, r15
    rsi = v3593;

    // 0x141249c41: add r13, r9
    r13 = t103;

    // 0x141249c4e: sub r8, r13
    r8 = t104;

    // 0x141249c58: imul r8, rdi
    r8 = v5079;

    // 0x141249c5c: mov r9, r8
    r9 = v5100;

    // 0x141249c72: mov rdi, r14
    rdi = v4900;

    // 0x141249c75: xor rdi, rsi
    rdi = v5122;

    // 0x141249c7c: mov rcx, rdi
    rcx = v5133;

    // 0x141249c83: mov r8, rdi
    r8 = v5133;

    // 0x141249cb2: mov r8, rsi
    r8 = v5196;

    // 0x141249cc3: mov rsi, r14
    rsi = v4900;

    // 0x141249cc6: xor rsi, rdx
    rsi = v5216;

    // 0x141249ccd: mov rcx, rsi
    rcx = v5227;

    // 0x141249cd4: mov rdi, rsi
    rdi = v5227;

    // 0x141249cef: mov rax, rdi
    rax = v5267;

    // 0x141249cf2: sub rax, r13
    rax = t105;

    // 0x141249cf5: mov rdi, r9
    rdi = v5104;

    // 0x141249cff: sub rax, r9
    rax = t106;

    // 0x141249d0c: add r9, rax
    r9 = t107;

    // 0x141249d19: mov rsi, r14
    rsi = v4900;

    // 0x141249d1c: xor rsi, rax
    rsi = v5326;

    // 0x141249d23: mov rcx, rsi
    rcx = v5337;

    // 0x141249d2a: mov rdx, rsi
    rdx = v5337;

    // 0x141249d38: lea rcx, [rdi + r9]
    rcx = v5295;

    // 0x141249d43: add rcx, r13
    rcx = t108;

    // 0x141249d50: sub r8, rcx
    r8 = t109;

    // 0x141249d64: mov r10, r14
    r10 = v4900;

    // 0x141249d67: xor r10, rax
    r10 = v5412;

    // 0x141249d6e: mov rcx, r10
    rcx = v5423;

    // 0x141249d75: mov rsi, r10
    rsi = v5423;

    // 0x141249da0: mov r10, r14
    r10 = v4900;

    // 0x141249da3: mov rdi, r14
    rdi = v4900;

    // 0x141249da6: xor r10, rdx
    r10 = v5479;

    // 0x141249dad: mov rcx, r10
    rcx = v5492;

    // 0x141249db4: mov r15, r10
    r15 = v5492;

    // 0x141249dd8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3129;

    // 0x141249dfa: mov rdx, r14
    rdx = v4900;

    // 0x141249dfd: xor rdx, r10
    rdx = v5585;

    // 0x141249e04: mov rcx, rdx
    rcx = v5596;

    // 0x141249e0b: mov rax, rdx
    rax = v5596;

    // 0x141249e15: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x141249e19: mov r11, qword ptr [rcx + 0x50]
    r11 = v2054;

    // 0x141249e24: mov r15, qword ptr [rcx + 0x88]
    r15 = v2058;

    // 0x141249e2b: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x141249e36: mov r11, qword ptr [rcx + 0x150]
    r11 = v2403;

    // 0x141249e44: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x141249e52: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3093;

    // 0x141249e56: mov r14, qword ptr [rbp - 0x40]
    r14 = v3377;

    // 0x141249e5a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3599;

    // 0x141249e91: xor rdi, rdx
    rdi = v5751;

    // 0x141249e98: mov rcx, rdi
    rcx = v5760;

    // 0x141249e9f: mov r14, rdi
    r14 = v5760;

    // 0x141249eb3: mov rcx, r14
    rcx = v5800;

    // 0x141249eb6: sub rcx, r13
    rcx = t110;

    // 0x141249eb9: sub rcx, qword ptr [rbp - 0xb0]
    rcx = t111;

    // 0x141249ec0: sub rcx, r9
    rcx = v5817;

    // 0x141249ec3: sub rcx, r8
    rcx = v5825;

    // 0x141249ed0: add rdx, rcx
    rdx = t112;

    // 0x141249ed3: mov rax, qword ptr [rbp - 0x10]
    rax = v4585;

    // 0x141249ed7: add rax, qword ptr [rbp - 0x90]
    rax = t113;

    // 0x141249ede: add rax, qword ptr [rbp - 0xc0]
    rax = t114;

    // 0x141249ee5: add rax, qword ptr [rbp - 0xb8]
    rax = t115;

    // 0x141249eec: add rax, r8
    rax = v5869;

    // 0x141249f01: add rax, rcx
    rax = t116;

    // 0x141249f04: add rax, rdx
    rax = v5902;

    // 0x141249f1d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3972;

    // 0x141249f24: sub rsi, rcx
    rsi = t117;

    // 0x141249f31: add rdx, rsi
    rdx = t118;

    // 0x141249f3f: or r8, qword ptr [rbp - 0x58]
    r8 = v2990;

    // 0x141249f43: or rbx, qword ptr [rbp - 0x18]
    rbx = v5196;

    // 0x141249f47: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5559;

    // 0x141249f4b: or r8, rsi
    r8 = v5991;

    // 0x141249f4e: or r8, rbx
    r8 = v5984;

    // 0x141249f6a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4691;

    // 0x141249f71: or rdx, qword ptr [rbp - 0xe8]
    rdx = t119;

    // 0x141249f78: add r8, rax
    r8 = v6024;

    // 0x141249f7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v5627;

    // 0x141249f82: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5668;

    // 0x141249f89: sub rax, r9
    rax = t120;

    // 0x141249f8c: mov r11, qword ptr [rbp - 0x80]
    r11 = v5087;

    // 0x141249f90: mov r12, r11
    r12 = v6072;

    // 0x141249f93: or r12, rsi
    r12 = v6074;

    // 0x141249f9c: or rdx, qword ptr [rbp - 0xf0]
    rdx = t121;

    // 0x141249fa3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3656;

    // 0x141249fa7: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3688;

    // 0x141249fb6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3737;

    // 0x141249fbd: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3765;

    // 0x141249fcc: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3814;

    // 0x141249fd3: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3853;

    // 0x141249fde: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3937;

    // 0x141249fe5: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4193;

    // 0x141249ff4: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x141249ff8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5910;

    // 0x14124a004: setne dl
    rdx = t122;

    // 0x14124a007: or dl, cl
    rdx = t122;

    // 0x14124a009: and dl, dil
    rdx = t123;

    // 0x14124a00c: or r12, rbx
    r12 = v6076;

    // 0x14124a00f: movzx edx, dl
    rdx = t124;

    // 0x14124a012: or rdx, r12
    rdx = t125;

    // 0x14124a015: imul rdx, rax
    rdx = t126;

    // 0x14124a019: add rdx, r9
    rdx = t127;

    // 0x14124a020: mov r8, qword ptr [rbp - 0x70]
    r8 = v4549;

    // 0x14124a024: or r8, qword ptr [rbp - 0xc8]
    r8 = t128;

    // 0x14124a02b: sub r15, r10
    r15 = v5640;

    // 0x14124a02e: or r12, r8
    r12 = t129;

    // 0x14124a035: imul r15, r12
    r15 = t130;

    // 0x14124a039: add r15, r10
    r15 = v6274;

    // 0x14124a043: mov rdx, r11
    rdx = v6072;

    // 0x14124a046: or rdx, qword ptr [rbp - 0x18]
    rdx = v6297;

    // 0x14124a04a: or rdx, r8
    rdx = t131;

    // 0x14124a04d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2805;

    // 0x14124a054: imul rdx, rcx
    rdx = t132;

    // 0x14124a062: imul rdi, rdx
    rdi = t133;

    // 0x14124a066: add rdi, qword ptr [rbp - 0x98]
    rdi = t134;

    // 0x14124a085: imul rdx, rcx
    rdx = t135;

    // 0x14124a089: add rdx, rsi
    rdx = t136;

    // 0x14124a09a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4796;

    // 0x14124a0a1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5267;

    // 0x14124a0be: mov r14, qword ptr [rbp - 0x78]
    r14 = v5559;

    // 0x14124a0c6: sub rcx, r9
    rcx = v6392;

    // 0x14124a0d6: mov r15, qword ptr [rbp - 0x40]
    r15 = v5744;

    // 0x14124a0de: or r15, r14
    r15 = v6400;

    // 0x14124a0e5: add rdx, rdi
    rdx = v6325;

    // 0x14124a0fd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3162;

    // 0x14124a10c: mov rdi, r8
    rdi = v6241;

    // 0x14124a11d: mov rax, rdi
    rax = v6483;

    // 0x14124a124: add rax, rdx
    rax = v6466;

    // 0x14124a133: add rcx, qword ptr [rbp - 0x150]
    rcx = v3545;

    // 0x14124a14c: add rcx, rdi
    rcx = v6513;

    // 0x14124a14f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5087;

    // 0x14124a153: imul rcx, rsi
    rcx = v6531;

    // 0x14124a15a: add r10, rdi
    r10 = v6545;

    // 0x14124a15d: add rdx, rdi
    rdx = v6545;

    // 0x14124a160: add rcx, rax
    rcx = v6541;

    // 0x14124a163: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5196;

    // 0x14124a16b: sub rdx, r10
    rdx = v6561;

    // 0x14124a16e: add rcx, r10
    rcx = v6569;

    // 0x14124a175: add rcx, rdx
    rcx = v6591;

    // 0x14124a17f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5984;

    // 0x14124a183: or rdx, r14
    rdx = v6400;

    // 0x14124a186: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5655;

    // 0x14124a18d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6103;

    // 0x14124a191: sub r10, rcx
    r10 = v6631;

    // 0x14124a194: mov rax, r8
    rax = v6241;

    // 0x14124a197: imul rax, r10
    rax = t137;

    // 0x14124a19b: mov r8, qword ptr [rbp - 0x30]
    r8 = v6024;

    // 0x14124a19f: sub r8, rcx
    r8 = v6649;

    // 0x14124a1a2: add rcx, rax
    rcx = v6645;

    // 0x14124a1a5: sub r8, rax
    r8 = t138;

    // 0x14124a1a8: sub r10, rax
    r10 = t139;

    // 0x14124a1ab: imul r8, rsi
    r8 = v6667;

    // 0x14124a1af: mov r14, rsi
    r14 = v6539;

    // 0x14124a1b2: add rcx, r8
    rcx = t140;

    // 0x14124a1b5: sub r10, r8
    r10 = t141;

    // 0x14124a1bc: add r10, rcx
    r10 = v6689;

    // 0x14124a1c6: mov rax, qword ptr [rbp - 0x118]
    rax = v4321;

    // 0x14124a1cd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6120;

    // 0x14124a1d1: sub rax, rcx
    rax = v6728;

    // 0x14124a1d4: imul rax, qword ptr [rbp - 0x60]
    rax = t142;

    // 0x14124a1d9: add rax, rcx
    rax = v6740;

    // 0x14124a1e3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6143;

    // 0x14124a1e7: sub r12, rdx
    r12 = v6366;

    // 0x14124a1fb: add rax, rdx
    rax = v6763;

    // 0x14124a208: sub rcx, rax
    rcx = v6795;

    // 0x14124a20f: add rcx, rax
    rcx = v6787;

    // 0x14124a219: add r9, rbx
    r9 = v6355;

    // 0x14124a229: add rax, r11
    rax = v6838;

    // 0x14124a23d: mov r8, qword ptr [rbp - 0x20]
    r8 = v5642;

    // 0x14124a244: add rax, qword ptr [rbp - 0x90]
    rax = t143;

    // 0x14124a25c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6241;

    // 0x14124a260: imul rax, rsi
    rax = t144;

    // 0x14124a26e: imul rsi, rcx
    rsi = t145;

    // 0x14124a27c: add rcx, rsi
    rcx = t146;

    // 0x14124a27f: imul rcx, r14
    rcx = v6912;

    // 0x14124a283: sub rsi, rcx
    rsi = t147;

    // 0x14124a290: add rdx, rsi
    rdx = t148;

    // 0x14124a297: sub rsi, rdx
    rsi = v6924;

    // 0x14124a2a4: add rsi, rdi
    rsi = t149;

    // 0x14124a2a7: add rsi, 0x66c47
    rsi = t150;

    // 0x14124a2b2: add rax, r8
    rax = t151;

    // 0x14124a2b5: add rax, rcx
    rax = t152;

    // 0x14124a2b8: add rax, rdx
    rax = v6984;

    // 0x14124a2bb: add rax, rsi
    rax = v6992;

    // 0x14124a2c8: add rcx, rax
    rcx = t153;

    // 0x14124a2cb: add rcx, qword ptr [rbp - 0x10]
    rcx = t154;

    // 0x14124a2cf: mov r12, r13
    r12 = v6156;

    // 0x14124a2d9: pop rbp
    rbp = v2057;

    // 0x1404012f6: mov rsp, r12
    rsp = v7026;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6052;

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
    r14 = v6220;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6278;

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
    rax = v6603;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v6709;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6744;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140401306: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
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
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x140403af8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141650100: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14165010e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141650123: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14124950b: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141249538: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x1c;
    *(uint8_t*)0x7fff001fed9e = 0xf1;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x61;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0xba;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2813;

    // 0x141249542: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x141249559: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2845;

    // 0x141249568: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x6140baf000;

    // 0x141249583: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x924d46ec6afc7ceb;

    // 0x141249596: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x924d46ec6afc7cec;

    // 0x14124959c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x1412495c1: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x26faedb6ae0509d5;

    // 0x1412495c8: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2990;

    // 0x1412495d8: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x26faedb6ae0509d6;

    // 0x1412495de: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x1412495ef: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xcd;
    *(uint8_t*)0x7fff001fee0e = 0x7a;
    *(uint8_t*)0x7fff001fee0d = 0xea;
    *(uint8_t*)0x7fff001fee0c = 0xd8;
    *(uint8_t*)0x7fff001fee0b = 0x37;
    *(uint8_t*)0x7fff001fee0a = 0x3b;
    *(uint8_t*)0x7fff001fee09 = 0x1b;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x141249614: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3093;

    // 0x141249624: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xf703b1dd16b72afa;

    // 0x14124962d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3129;

    // 0x14124964d: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141249654: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3162;

    // 0x1412496ef: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3377;

    // 0x141249718: cmp r9, rbx
    *(bytes<0>*)<sym> = v3226;

    // 0x14124971f: cmp rdi, rbx
    *(bytes<0>*)<sym> = v3268;

    // 0x141249746: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124974f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141249763: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0xfe;
    *(uint8_t*)0x7fff001fece6 = 0x35;
    *(uint8_t*)0x7fff001fece5 = 0x73;
    *(uint8_t*)0x7fff001fece4 = 0x3f;
    *(uint8_t*)0x7fff001fece3 = 0x51;
    *(uint8_t*)0x7fff001fece2 = 0xdf;
    *(uint8_t*)0x7fff001fece1 = 0x71;
    *(uint64_t*)0x7fff001fece0 = v3545;

    // 0x141249795: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3599;

    // 0x1412497b1: cmp rsi, 0x68
    *(bytes<0>*)<sym> = 0x6140baf000;

    // 0x1412497c2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3656;

    // 0x1412497db: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xe3;
    *(uint8_t*)0x7fff001fecf6 = 0xf;
    *(uint8_t*)0x7fff001fecf5 = 0x16;
    *(uint8_t*)0x7fff001fecf4 = 0x9d;
    *(uint8_t*)0x7fff001fecf3 = 0xbf;
    *(uint8_t*)0x7fff001fecf2 = 0x64;
    *(uint8_t*)0x7fff001fecf1 = 0xfc;
    *(uint64_t*)0x7fff001fecf0 = v3688;

    // 0x1412497e9: cmp rsi, 0x70
    *(bytes<0>*)<sym> = 0x6140baf000;

    // 0x1412497fa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x1c;
    *(uint8_t*)0x7fff001fecfe = 0xf1;
    *(uint8_t*)0x7fff001fecfd = 0x69;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0xba;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3737;

    // 0x14124980b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xe3;
    *(uint8_t*)0x7fff001fed06 = 0xf;
    *(uint8_t*)0x7fff001fed05 = 0x16;
    *(uint8_t*)0x7fff001fed04 = 0x9d;
    *(uint8_t*)0x7fff001fed03 = 0xbf;
    *(uint8_t*)0x7fff001fed02 = 0x64;
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint64_t*)0x7fff001fed00 = v3765;

    // 0x141249819: cmp rsi, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x78;

    // 0x14124982a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1c;
    *(uint8_t*)0x7fff001fed0e = 0xf1;
    *(uint8_t*)0x7fff001fed0d = 0x69;
    *(uint8_t*)0x7fff001fed0c = 0x61;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0xba;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3814;

    // 0x141249847: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xe3;
    *(uint8_t*)0x7fff001fed16 = 0xf;
    *(uint8_t*)0x7fff001fed15 = 0x16;
    *(uint8_t*)0x7fff001fed14 = 0x9d;
    *(uint8_t*)0x7fff001fed13 = 0xbf;
    *(uint8_t*)0x7fff001fed12 = 0x64;
    *(uint8_t*)0x7fff001fed11 = 0xfc;
    *(uint64_t*)0x7fff001fed10 = v3853;

    // 0x14124984e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x6140baf000;

    // 0x14124988f: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x1c;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0x69;
    *(uint8_t*)0x7fff001fed24 = 0x61;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0xba;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3937;

    // 0x141249918: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t239;
    *(uint8_t*)0x7fff001fed3e = t240;
    *(uint8_t*)0x7fff001fed3d = t241;
    *(uint8_t*)0x7fff001fed3c = t242;
    *(uint8_t*)0x7fff001fed3b = t243;
    *(uint8_t*)0x7fff001fed3a = t244;
    *(uint8_t*)0x7fff001fed39 = t245;
    *(uint64_t*)0x7fff001fed38 = v3972;

    // 0x141249965: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xe3;
    *(uint8_t*)0x7fff001fed2e = 0xf;
    *(uint8_t*)0x7fff001fed2d = 0x16;
    *(uint8_t*)0x7fff001fed2c = 0x9d;
    *(uint8_t*)0x7fff001fed2b = 0xbf;
    *(uint8_t*)0x7fff001fed2a = 0x64;
    *(uint8_t*)0x7fff001fed29 = 0xfc;
    *(uint64_t*)0x7fff001fed28 = v4193;

    // 0x1412499b1: cmp r10, rcx
    *(bytes<0>*)<sym> = t246;

    // 0x1412499b8: and r13d, edi
    *(bytes<0>*)<sym> = t247;

    // 0x141249a37: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t248;
    *(uint8_t*)0x7fff001fed46 = t249;
    *(uint8_t*)0x7fff001fed45 = t250;
    *(uint8_t*)0x7fff001fed44 = t251;
    *(uint8_t*)0x7fff001fed43 = t252;
    *(uint8_t*)0x7fff001fed42 = t253;
    *(uint8_t*)0x7fff001fed41 = t254;
    *(uint64_t*)0x7fff001fed40 = v4430;

    // 0x141249a7d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t255;
    *(uint8_t*)0x7fff001fed4e = t256;
    *(uint8_t*)0x7fff001fed4d = t257;
    *(uint8_t*)0x7fff001fed4c = t258;
    *(uint8_t*)0x7fff001fed4b = t259;
    *(uint8_t*)0x7fff001fed4a = t260;
    *(uint8_t*)0x7fff001fed49 = t261;
    *(uint64_t*)0x7fff001fed48 = v4510;

    // 0x141249a8d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xd6;

    // 0x141249a98: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4549;

    // 0x141249ab4: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
    *(uint64_t*)0x7fff001fee20 = v4585;

    // 0x141249ad1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t269;
    *(uint8_t*)0x7fff001fed1e = t270;
    *(uint8_t*)0x7fff001fed1d = t271;
    *(uint8_t*)0x7fff001fed1c = t272;
    *(uint8_t*)0x7fff001fed1b = t273;
    *(uint8_t*)0x7fff001fed1a = t274;
    *(uint8_t*)0x7fff001fed19 = t275;
    *(uint64_t*)0x7fff001fed18 = v4321;

    // 0x141249b0a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t276;
    *(uint8_t*)0x7fff001fed56 = t277;
    *(uint8_t*)0x7fff001fed55 = t278;
    *(uint8_t*)0x7fff001fed54 = t279;
    *(uint8_t*)0x7fff001fed53 = t280;
    *(uint8_t*)0x7fff001fed52 = t281;
    *(uint8_t*)0x7fff001fed51 = t282;
    *(uint64_t*)0x7fff001fed50 = v4691;

    // 0x141249b19: movzx eax, r12b
    *(bytes<0>*)<sym> = t283;
    *(bytes<0>*)<sym> = t284;

    // 0x141249b1d: and ecx, eax
    *(bytes<0>*)<sym> = t285;

    // 0x141249b22: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t286;
    *(uint8_t*)0x7fff001fed6e = t287;
    *(uint8_t*)0x7fff001fed6d = t288;
    *(uint8_t*)0x7fff001fed6c = t289;
    *(uint8_t*)0x7fff001fed6b = t290;
    *(uint8_t*)0x7fff001fed6a = t291;
    *(uint8_t*)0x7fff001fed69 = t292;
    *(uint64_t*)0x7fff001fed68 = v4718;

    // 0x141249b5b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xec;
    *(uint8_t*)0x7fff001fed36 = 0xe6;
    *(uint8_t*)0x7fff001fed35 = 0x10;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0xeb;
    *(uint8_t*)0x7fff001fed32 = 0x15;
    *(uint8_t*)0x7fff001fed31 = 0xbe;
    *(uint64_t*)0x7fff001fed30 = v4796;

    // 0x141249b65: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t293;
    *(uint8_t*)0x7fff001feda6 = t294;
    *(uint8_t*)0x7fff001feda5 = t295;
    *(uint8_t*)0x7fff001feda4 = t296;
    *(uint8_t*)0x7fff001feda3 = t297;
    *(uint8_t*)0x7fff001feda2 = t298;
    *(uint8_t*)0x7fff001feda1 = t299;
    *(uint64_t*)0x7fff001feda0 = v4809;

    // 0x141249c31: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t300;
    *(uint8_t*)0x7fff001fed76 = t301;
    *(uint8_t*)0x7fff001fed75 = t302;
    *(uint8_t*)0x7fff001fed74 = t303;
    *(uint8_t*)0x7fff001fed73 = t304;
    *(uint8_t*)0x7fff001fed72 = t305;
    *(uint8_t*)0x7fff001fed71 = t306;
    *(uint64_t*)0x7fff001fed70 = v5043;

    // 0x141249c54: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5087;

    // 0x141249ca1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf032755e9590c051;

    // 0x141249cb5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5196;

    // 0x141249ce8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4e;
    *(uint8_t*)0x7fff001fed5e = 0x32;
    *(uint8_t*)0x7fff001fed5d = 0x99;
    *(uint8_t*)0x7fff001fed5c = 0x34;
    *(uint8_t*)0x7fff001fed5b = 0xee;
    *(uint8_t*)0x7fff001fed5a = 0x73;
    *(uint8_t*)0x7fff001fed59 = 0xa6;
    *(uint64_t*)0x7fff001fed58 = v5267;

    // 0x141249cf8: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v5104;

    // 0x141249d3c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t314;
    *(uint8_t*)0x7fff001fed7e = t315;
    *(uint8_t*)0x7fff001fed7d = t316;
    *(uint8_t*)0x7fff001fed7c = t317;
    *(uint8_t*)0x7fff001fed7b = t318;
    *(uint8_t*)0x7fff001fed7a = t319;
    *(uint8_t*)0x7fff001fed79 = t320;
    *(uint64_t*)0x7fff001fed78 = v5370;

    // 0x141249de1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5559;

    // 0x141249e1d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t321;
    *(uint8_t*)0x7fff001fed8e = t322;
    *(uint8_t*)0x7fff001fed8d = t323;
    *(uint8_t*)0x7fff001fed8c = t324;
    *(uint8_t*)0x7fff001fed8b = t325;
    *(uint8_t*)0x7fff001fed8a = t326;
    *(uint8_t*)0x7fff001fed89 = t327;
    *(uint64_t*)0x7fff001fed88 = v5627;

    // 0x141249e32: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v5642;

    // 0x141249e3d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t328;
    *(uint8_t*)0x7fff001fed66 = t329;
    *(uint8_t*)0x7fff001fed65 = t330;
    *(uint8_t*)0x7fff001fed64 = t331;
    *(uint8_t*)0x7fff001fed63 = t332;
    *(uint8_t*)0x7fff001fed62 = t333;
    *(uint8_t*)0x7fff001fed61 = t334;
    *(uint64_t*)0x7fff001fed60 = v5655;

    // 0x141249e4b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xcd;
    *(uint8_t*)0x7fff001fed96 = 0xca;
    *(uint8_t*)0x7fff001fed95 = 0x71;
    *(uint8_t*)0x7fff001fed94 = 0xb1;
    *(uint8_t*)0x7fff001fed93 = 0xbf;
    *(uint8_t*)0x7fff001fed92 = 0x3a;
    *(uint8_t*)0x7fff001fed91 = 0x95;
    *(uint64_t*)0x7fff001fed90 = v5668;

    // 0x141249e5e: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5685;

    // 0x141249e7b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe5c9720f48c7807b;

    // 0x141249eef: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5744;

    // 0x141249f07: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v5910;

    // 0x141249f51: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5984;

    // 0x141249f66: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x33;
    *(uint8_t*)0x7fff001fee01 = 0x1e;
    *(uint64_t*)0x7fff001fee00 = v6024;

    // 0x141249fb2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6103;

    // 0x141249fc8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6120;

    // 0x141249ff0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6143;

    // 0x141249ffc: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t342;
    *(uint8_t*)0x7fff001fee46 = t343;
    *(uint8_t*)0x7fff001fee45 = t344;
    *(uint8_t*)0x7fff001fee44 = t345;
    *(uint8_t*)0x7fff001fee43 = t346;
    *(uint8_t*)0x7fff001fee42 = t347;
    *(uint8_t*)0x7fff001fee41 = t348;
    *(uint64_t*)0x7fff001fee40 = v6158;

    // 0x14124a000: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x1e;
    *(uint64_t*)0x7fff001fee48 = v6052;

    // 0x14124a00f: movzx edx, dl
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x14124a01c: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
    *(uint64_t*)0x7fff001fee90 = v6220;

    // 0x14124a031: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t358;
    *(uint8_t*)0x7fff001fedd6 = t359;
    *(uint8_t*)0x7fff001fedd5 = t360;
    *(uint8_t*)0x7fff001fedd4 = t361;
    *(uint8_t*)0x7fff001fedd3 = t362;
    *(uint8_t*)0x7fff001fedd2 = t363;
    *(uint8_t*)0x7fff001fedd1 = t364;
    *(uint64_t*)0x7fff001fedd0 = v6256;

    // 0x14124a03c: mov qword ptr [r13 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
    *(uint64_t*)0x7fff001feec8 = v6278;

    // 0x14124a0e8: mov qword ptr [r13 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t372;
    *(uint8_t*)0x7fff001feeee = t373;
    *(uint8_t*)0x7fff001feeed = t374;
    *(uint8_t*)0x7fff001feeec = t375;
    *(uint8_t*)0x7fff001feeeb = t376;
    *(uint8_t*)0x7fff001feeea = t377;
    *(uint8_t*)0x7fff001feee9 = t378;
    *(uint64_t*)0x7fff001feee8 = v6441;

    // 0x14124a108: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t379;
    *(uint8_t*)0x7fff001fedc6 = t380;
    *(uint8_t*)0x7fff001fedc5 = t381;
    *(uint8_t*)0x7fff001fedc4 = t382;
    *(uint8_t*)0x7fff001fedc3 = t383;
    *(uint8_t*)0x7fff001fedc2 = t384;
    *(uint8_t*)0x7fff001fedc1 = t385;
    *(uint64_t*)0x7fff001fedc0 = v6241;

    // 0x14124a178: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xfe;
    *(uint8_t*)0x7fff001fef36 = 0x35;
    *(uint8_t*)0x7fff001fef35 = 0x73;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint8_t*)0x7fff001fef33 = 0x51;
    *(uint8_t*)0x7fff001fef32 = 0xdf;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v6603;

    // 0x14124a1bf: mov qword ptr [r13 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v6709;

    // 0x14124a1dc: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v6744;

    // 0x14124a212: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6809;

    // 0x14124a22c: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x38;
    *(uint8_t*)0x7fff001fefe6 = 0x6d;
    *(uint8_t*)0x7fff001fefe5 = 0x2e;
    *(uint8_t*)0x7fff001fefe4 = 0x23;
    *(uint8_t*)0x7fff001fefe3 = 0xde;
    *(uint8_t*)0x7fff001fefe2 = 0x2f;
    *(uint8_t*)0x7fff001fefe1 = 0x3f;
    *(uint64_t*)0x7fff001fefe0 = v6846;

    // 0x14124a24b: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t400;
    *(uint8_t*)0x7fff001fefee = t401;
    *(uint8_t*)0x7fff001fefed = t402;
    *(uint8_t*)0x7fff001fefec = t403;
    *(uint8_t*)0x7fff001fefeb = t404;
    *(uint8_t*)0x7fff001fefea = t405;
    *(uint8_t*)0x7fff001fefe9 = t406;
    *(uint64_t*)0x7fff001fefe8 = v6877;

    // 0x1404012f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1404012fe;

    // 0x140401306: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x14040130a;

    // 0xfe35733f51df89a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = 0xee;
```
