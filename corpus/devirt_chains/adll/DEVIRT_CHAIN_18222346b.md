# Devirtualized pseudocode — chain adll_18222346b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222346b` |
| seed | `0x1084deb23169df5c` |
| insns_emulated | `1002` |
| expected_insns | `911` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 889 |
| raw mem_writes | 1135 |
| stmts after lifting | 2024 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xc12e3222f26d8d68
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2948 - v2925)
    t2 = (v3282 - v2807)
    t3 = (v3470 * v3083)
    t4 = (v3483 + v2782)
    t5 = (v3487 + 0xfffffffffffffed0)
    t6 = (v3495 - v3463)
    t7 = (v3511 + v3503)
    t8 = (v3538 * v3083)
    t9 = (v3463 + v3540)
   t10 = (v3555 + v3534)
   t11 = (v2946 - v3906)
   t12 = (v3908 - v3935)
   t13 = (v3950 + v3942)
   t14 = (v3935 + v3906)
   t15 = concat(extract<63:8>(v3906), 0x1)
   t16 = (v4102 ^ v4100)
   t17 = (v4104 * v4100)
   t18 = (v4115 >> 0x3c)
   t19 = (v4124 >> 0x20)
   t20 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t21 = (v4142 ^ v4140)
   t22 = (v4144 * v4140)
   t23 = (v4155 >> 0x3c)
   t24 = (v4164 >> 0x20)
   t25 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t26 = (v4133 ^ v4111)
   t27 = (v4180 * v4100)
   t28 = (v4173 ^ v4151)
   t29 = (v4191 * v4140)
   t30 = (v4187 ^ v4198)
   t31 = (v4209 + v4202)
   t32 = (v4221 ^ v4219)
   t33 = (v4223 * v4219)
   t34 = (v4234 >> 0x3c)
   t35 = (v4243 >> 0x20)
   t36 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t37 = (v4252 ^ v4230)
   t38 = (v4259 * v4219)
   t39 = (v4266 ^ v4198)
   t40 = (v4277 ^ v4270)
   t41 = (v4288 ^ v4286)
   t42 = (v4290 * v4286)
   t43 = (v4301 >> 0x3c)
   t44 = (v4310 >> 0x20)
   t45 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t46 = (v4319 ^ v4297)
   t47 = (v4326 * v4286)
   t48 = (v4333 ^ v4198)
   t49 = (v4344 ^ v4337)
   t50 = (v4346 | v4279)
   t51 = concat(0x0, ((v4365 == 1) ? 0x1 : 0x0))
   t52 = (v4371 ^ v4369)
   t53 = (v4373 * v4369)
   t54 = (v4384 >> 0x3c)
   t55 = (v4393 >> 0x20)
   t56 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t57 = (v4402 ^ v4380)
   t58 = (v4409 * v4369)
   t59 = (v4416 ^ v4198)
   t60 = concat(0x0, ((v4435 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4441)
   t62 = (v4464 ^ v4462)
   t63 = (v4466 * v4462)
   t64 = (v4477 >> 0x3c)
   t65 = (v4486 >> 0x20)
   t66 = (v4488 >> (zext<64>(extract<7:0>(v4479)) & 0x3f))
   t67 = (v4504 ^ v4502)
   t68 = (v4506 * v4502)
   t69 = (v4517 >> 0x3c)
   t70 = (v4526 >> 0x20)
   t71 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t72 = (v4495 ^ v4473)
   t73 = (v4542 * v4462)
   t74 = (v4535 ^ v4513)
   t75 = (v4553 * v4502)
   t76 = (v4549 ^ v4560)
   t77 = (v4571 ^ v4564)
   t78 = (v4582 ^ v4580)
   t79 = (v4584 * v4580)
   t80 = (v4595 >> 0x3c)
   t81 = (v4604 >> 0x20)
   t82 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t83 = (v4613 ^ v4591)
   t84 = (v4620 * v4580)
   t85 = (v4627 ^ v4560)
   t86 = (v4638 ^ v4631)
   t87 = (v4211 * v4449)
   t88 = (v4671 - v4647)
   t89 = (v4640 | v4573)
   t90 = concat(extract<63:8>(v4685), ((v4690 == 1) ? 0x1 : 0x0))
   t91 = (v4696 ^ v4694)
   t92 = (v4698 * v4694)
   t93 = (v4709 >> 0x3c)
   t94 = (v4718 >> 0x20)
   t95 = (v4720 >> (zext<64>(extract<7:0>(v4711)) & 0x3f))
   t96 = (v4727 ^ v4705)
   t97 = (v4734 * v4694)
   t98 = (v4741 ^ v4560)
   t99 = concat(0x0, ((v4774 == 1) ? 0x1 : 0x0))
  t100 = (v3079 ^ v4782)
  t101 = (v4784 * v4782)
  t102 = (v4795 >> 0x3c)
  t103 = (v4804 >> 0x20)
  t104 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
  t105 = (v4813 ^ v4791)
  t106 = (v4840 * v4782)
  t107 = (v4847 ^ v4560)
  t108 = (v4877 - v4869)
  t109 = (v4887 + v4879)
  t110 = -(v5196)
  t111 = (v5206 - v4901)
  t112 = (v5366 + v5376)
  t113 = (v5423 + v5415)
  t114 = (v5818 + v5376)
  t115 = (v5849 + v5841)
  t116 = (v4901 + v2794)
  t117 = (v5883 + v5875)
  t118 = (v5949 - v5942)
  t119 = (v5959 + v5951)
  t120 = concat(extract<63:8>(v5951), 0x1)
  t121 = (v5971 + v6052)
  t122 = (v6066 - v6064)
  t123 = (v6307 & v6303)
  t124 = (v6309 + v6309)
  t125 = (v6303 + v6305)
  t126 = (v6324 - v6316)
  t127 = (v6332 & v6342)
  t128 = (v6334 & v6342)
  t129 = (v6400 >> 0x24)
  t130 = (v6305 >> 0x23)
  t131 = zext<?>(v6416)
  t132 = concat(0x0, (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6441)
  t134 = zext<?>(v6522)
  t135 = zext<?>(v6531)
  t136 = zext<?>(v6540)
  t137 = (v6541 << 0x24)
  t138 = (v6556 + v6549)
  t139 = (v6358 - v6649)
  t140 = (v6664 + v6656)
  t141 = (v6680 + v6674)
  t142 = (v6739 + v6731)
  t143 = (v6741 - v6707)
  t144 = (v6757 + v6731)
  t145 = (v6759 - v6707)
  t146 = (v6871 - v6873)
  t147 = (v6899 - v6891)
  t148 = (v7008 * v7010)
  t149 = (v7016 + v7012)
  t150 = (v7038 + v7030)
  t151 = (v7176 + v4851)
  t152 = (v7203 * v7010)
  t153 = (v7217 + v7209)
  t154 = (v7239 + v7231)
  t155 = (v7261 + v7253)
  t156 = (v7283 + v7275)
  t157 = (v7205 + v3111)
  t158 = (v7353 + v7345)
  t159 = (v7355 + v5919)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2049)
  t175 = extract<55:48>(v2049)
  t176 = extract<47:40>(v2049)
  t177 = extract<39:32>(v2049)
  t178 = extract<31:24>(v2049)
  t179 = extract<23:16>(v2049)
  t180 = extract<15:8>(v2049)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2054)
  t189 = extract<55:48>(v2054)
  t190 = extract<47:40>(v2054)
  t191 = extract<39:32>(v2054)
  t192 = extract<31:24>(v2054)
  t193 = extract<23:16>(v2054)
  t194 = extract<15:8>(v2054)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2822)
  t238 = extract<55:48>(v2822)
  t239 = extract<47:40>(v2822)
  t240 = extract<39:32>(v2822)
  t241 = extract<31:24>(v2822)
  t242 = extract<23:16>(v2822)
  t243 = extract<15:8>(v2822)
  t244 = extract<63:56>(v2975)
  t245 = extract<55:48>(v2975)
  t246 = extract<47:40>(v2975)
  t247 = extract<39:32>(v2975)
  t248 = extract<31:24>(v2975)
  t249 = extract<23:16>(v2975)
  t250 = extract<15:8>(v2975)
  t251 = extract<63:56>(v2988)
  t252 = extract<55:48>(v2988)
  t253 = extract<47:40>(v2988)
  t254 = extract<39:32>(v2988)
  t255 = extract<31:24>(v2988)
  t256 = extract<23:16>(v2988)
  t257 = extract<15:8>(v2988)
  t258 = extract<63:56>(v3027)
  t259 = extract<55:48>(v3027)
  t260 = extract<47:40>(v3027)
  t261 = extract<39:32>(v3027)
  t262 = extract<31:24>(v3027)
  t263 = extract<23:16>(v3027)
  t264 = extract<15:8>(v3027)
  t265 = extract<63:56>(v3040)
  t266 = extract<55:48>(v3040)
  t267 = extract<47:40>(v3040)
  t268 = extract<39:32>(v3040)
  t269 = extract<31:24>(v3040)
  t270 = extract<23:16>(v3040)
  t271 = extract<15:8>(v3040)
  t272 = extract<63:56>(v3066)
  t273 = extract<55:48>(v3066)
  t274 = extract<47:40>(v3066)
  t275 = extract<39:32>(v3066)
  t276 = extract<31:24>(v3066)
  t277 = extract<23:16>(v3066)
  t278 = extract<15:8>(v3066)
  t279 = extract<63:56>(v3085)
  t280 = extract<55:48>(v3085)
  t281 = extract<47:40>(v3085)
  t282 = extract<39:32>(v3085)
  t283 = extract<31:24>(v3085)
  t284 = extract<23:16>(v3085)
  t285 = extract<15:8>(v3085)
  t286 = extract<63:56>(v3083)
  t287 = extract<55:48>(v3083)
  t288 = extract<47:40>(v3083)
  t289 = extract<39:32>(v3083)
  t290 = extract<31:24>(v3083)
  t291 = extract<23:16>(v3083)
  t292 = extract<15:8>(v3083)
  t293 = extract<63:56>(v3540)
  t294 = extract<55:48>(v3540)
  t295 = extract<47:40>(v3540)
  t296 = extract<39:32>(v3540)
  t297 = extract<31:24>(v3540)
  t298 = extract<23:16>(v3540)
  t299 = extract<15:8>(v3540)
  t300 = extract<63:56>(v3972)
  t301 = extract<55:48>(v3972)
  t302 = extract<47:40>(v3972)
  t303 = extract<39:32>(v3972)
  t304 = extract<31:24>(v3972)
  t305 = extract<23:16>(v3972)
  t306 = extract<15:8>(v3972)
  t307 = (v4420 - v4427)
  t308 = (extract<31:0>(v4439) & extract<31:0>(v4367))
  t309 = extract<63:56>(v4442)
  t310 = extract<55:48>(v4442)
  t311 = extract<47:40>(v4442)
  t312 = extract<39:32>(v4442)
  t313 = extract<31:24>(v4441)
  t314 = extract<23:16>(v4441)
  t315 = extract<15:8>(v4441)
  t316 = (v4752 - v4759)
  t317 = extract<63:56>(v4851)
  t318 = extract<55:48>(v4851)
  t319 = extract<47:40>(v4851)
  t320 = extract<39:32>(v4851)
  t321 = extract<31:24>(v4851)
  t322 = extract<23:16>(v4851)
  t323 = extract<15:8>(v4851)
  t324 = extract<63:56>(v5376)
  t325 = extract<55:48>(v5376)
  t326 = extract<47:40>(v5376)
  t327 = extract<39:32>(v5376)
  t328 = extract<31:24>(v5376)
  t329 = extract<23:16>(v5376)
  t330 = extract<15:8>(v5376)
  t331 = extract<63:56>(v5919)
  t332 = extract<55:48>(v5919)
  t333 = extract<47:40>(v5919)
  t334 = extract<39:32>(v5919)
  t335 = extract<31:24>(v5919)
  t336 = extract<23:16>(v5919)
  t337 = extract<15:8>(v5919)
  t338 = (extract<31:0>(v6409) & 0x3105a4c)
  t339 = (v6351 - v6344)
  t340 = (extract<31:0>(v6439) | v6416)
  t341 = (v6344 - v6449)
  t342 = extract<63:56>(v6459)
  t343 = extract<55:48>(v6459)
  t344 = extract<47:40>(v6459)
  t345 = extract<39:32>(v6459)
  t346 = extract<31:24>(v6459)
  t347 = extract<23:16>(v6459)
  t348 = extract<15:8>(v6459)
  t349 = extract<63:56>(v6056)
  t350 = extract<55:48>(v6056)
  t351 = extract<47:40>(v6056)
  t352 = extract<39:32>(v6056)
  t353 = extract<31:24>(v6056)
  t354 = extract<23:16>(v6056)
  t355 = extract<15:8>(v6056)
  t356 = (extract<31:0>(v6402) + zext<?>(v6453))
  t357 = (v6522 - v6441)
  t358 = (v6531 + 0x9882d26)
  t359 = extract<63:56>(v6688)
  t360 = extract<55:48>(v6688)
  t361 = extract<47:40>(v6688)
  t362 = extract<39:32>(v6688)
  t363 = extract<31:24>(v6688)
  t364 = extract<23:16>(v6688)
  t365 = extract<15:8>(v6688)
  t366 = extract<63:56>(v7184)
  t367 = extract<55:48>(v7184)
  t368 = extract<47:40>(v7184)
  t369 = extract<39:32>(v7184)
  t370 = extract<31:24>(v7184)
  t371 = extract<23:16>(v7184)
  t372 = extract<15:8>(v7184)
  t373 = extract<63:56>(v7443)
  t374 = extract<55:48>(v7443)
  t375 = extract<47:40>(v7443)
  t376 = extract<39:32>(v7443)
  t377 = extract<31:24>(v7443)
  t378 = extract<23:16>(v7443)
  t379 = extract<15:8>(v7443)
  t380 = extract<63:56>(v7433)
  t381 = extract<55:48>(v7433)
  t382 = extract<47:40>(v7433)
  t383 = extract<39:32>(v7433)
  t384 = extract<31:24>(v7433)
  t385 = extract<23:16>(v7433)
  t386 = extract<15:8>(v7433)
  t387 = extract<63:56>(v7399)
  t388 = extract<55:48>(v7399)
  t389 = extract<47:40>(v7399)
  t390 = extract<39:32>(v7399)
  t391 = extract<31:24>(v7399)
  t392 = extract<23:16>(v7399)
  t393 = extract<15:8>(v7399)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822c83db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822cd302: mov rbp, rsp
    rbp = v2770;

    // 0x1822cd30c: mov r9, r12
    r9 = v2673;

    // 0x1822cd30f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822cd317: mov rsi, qword ptr [r12 + 8]
    rsi = v2056;

    // 0x1822cd328: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822cd331: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1822cd387: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1822cd3a7: mov r10, rdi
    r10 = v2946;

    // 0x1822cd3aa: sub r10, r8
    r10 = t1;

    // 0x1822cd3b1: mov rbx, r9
    rbx = v2792;

    // 0x1822cd3bb: mov rax, qword ptr [r9 + 0x30]
    rax = v2049;

    // 0x1822cd3c3: mov rax, qword ptr [r9 + 0x38]
    rax = v2053;

    // 0x1822cd3e1: mov rcx, qword ptr [r9 + 0x68]
    rcx = v2050;

    // 0x1822cd3ec: mov rax, qword ptr [r9 + 0xd8]
    rax = v2059;

    // 0x1822cd405: mov rcx, qword ptr [r9 + 0x118]
    rcx = v2058;

    // 0x1822cd413: mov r9, qword ptr [r9 + 0x130]
    r9 = v2057;

    // 0x1822cd41a: mov rcx, qword ptr [rbx + 0x148]
    rcx = v2484;

    // 0x1822cd421: mov r15, qword ptr [rbx + 0x160]
    r15 = v2048;

    // 0x1822cd428: mov r11, qword ptr [rbx + 0x168]
    r11 = v2051;

    // 0x1822cd436: mov r11, qword ptr [rbx + 0x188]
    r11 = v2598;

    // 0x1822cd441: mov r14, qword ptr [rbx + 0x190]
    r14 = v2652;

    // 0x1822cd457: mov r11, r10
    r11 = v3113;

    // 0x1822cd46a: mov r13, r11
    r13 = v3150;

    // 0x1822cd471: or r8, r13
    r8 = v3117;

    // 0x1822cd49e: or r10, r8
    r10 = v3207;

    // 0x1822cd4be: mov r8, rdi
    r8 = v2946;

    // 0x1822cd4cc: mov r8, rdi
    r8 = v2946;

    // 0x1822cd4cf: sub r8, rsi
    r8 = t2;

    // 0x1822cd50f: mov r11, rdi
    r11 = v2946;

    // 0x1822cd515: mov r8, r11
    r8 = v3359;

    // 0x1822cd52f: add rsi, r10
    rsi = v3391;

    // 0x1822cd586: imul r8, r15
    r8 = t3;

    // 0x1822cd58a: add r8, rbp
    r8 = t4;

    // 0x1822cd58d: add r8, -0x130
    r8 = t5;

    // 0x1822cd594: sub r8, rsi
    r8 = t6;

    // 0x1822cd5a1: add r10, r8
    r10 = t7;

    // 0x1822cd5a7: mov r13, qword ptr [rbp - 0x58]
    r13 = v2912;

    // 0x1822cd5b2: imul r10, r8
    r10 = v3513;

    // 0x1822cd5c0: imul rax, r15
    rax = t8;

    // 0x1822cd5cb: add rsi, rax
    rsi = t9;

    // 0x1822cd5ce: add rsi, r10
    rsi = t10;

    // 0x1822cd5f7: mov rax, rdx
    rax = v2835;

    // 0x1822cd61e: add rsi, r8
    rsi = v3601;

    // 0x1822cd644: mov r15, qword ptr [rbp - 0x10]
    r15 = v2868;

    // 0x1822cd65c: sub rdx, r10
    rdx = v3705;

    // 0x1822cd676: add rsi, r10
    rsi = v3731;

    // 0x1822cd679: mov rcx, r13
    rcx = v3523;

    // 0x1822cd680: add rsi, r8
    rsi = v3750;

    // 0x1822cd690: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3098;

    // 0x1822cd6a4: mov rbx, rdx
    rbx = v3793;

    // 0x1822cd6ab: mov r13, qword ptr [rbp - 0x20]
    r13 = v3053;

    // 0x1822cd6af: sub r13, rbx
    r13 = v3807;

    // 0x1822cd6b8: sub rdx, rbx
    rdx = v3793;

    // 0x1822cd6bb: add rbx, r8
    rbx = v3774;

    // 0x1822cd6c2: sub rdx, r13
    rdx = v3833;

    // 0x1822cd6c5: add rbx, r13
    rbx = v3841;

    // 0x1822cd6d9: mov rbx, rcx
    rbx = v3758;

    // 0x1822cd6dc: add r8, rdx
    r8 = v3871;

    // 0x1822cd6ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2988;

    // 0x1822cd6f1: sub rdi, rcx
    rdi = t11;

    // 0x1822cd6f4: mov rdx, r12
    rdx = v2944;

    // 0x1822cd70c: sub rdi, rdx
    rdi = t12;

    // 0x1822cd719: add rsi, rdi
    rsi = t13;

    // 0x1822cd720: add rdx, rcx
    rdx = t14;

    // 0x1822cd723: add rdx, rsi
    rdx = v3964;

    // 0x1822cd737: mov rdx, rax
    rdx = v3599;

    // 0x1822cd74a: mov cl, byte ptr [rbp - 0x30]
    rcx = t15;

    // 0x1822cd74d: or cl, r15b
    rcx = t15;

    // 0x1822cd753: imul rax, rcx
    rax = v4012;

    // 0x1822cd764: mov r15, rdx
    r15 = v4000;

    // 0x1822cd784: add r10, rsi
    r10 = v4080;

    // 0x1822cd791: mov r11, r9
    r11 = v3079;

    // 0x1822cd794: xor r11, r8
    r11 = t16;

    // 0x1822cd797: imul r11, r8
    r11 = t17;

    // 0x1822cd79b: mov rcx, r11
    rcx = v4111;

    // 0x1822cd79e: shr rcx, 0x3c
    rcx = t18;

    // 0x1822cd7a2: mov rsi, r11
    rsi = v4111;

    // 0x1822cd7a5: shr rsi, 0x20
    rsi = t19;

    // 0x1822cd7a9: shr rsi, cl
    rsi = t20;

    // 0x1822cd7b6: mov r13, r9
    r13 = v3079;

    // 0x1822cd7b9: xor r13, rbx
    r13 = t21;

    // 0x1822cd7bc: imul r13, rbx
    r13 = t22;

    // 0x1822cd7c0: mov rcx, r13
    rcx = v4151;

    // 0x1822cd7c3: shr rcx, 0x3c
    rcx = t23;

    // 0x1822cd7c7: mov rax, r13
    rax = v4151;

    // 0x1822cd7ca: shr rax, 0x20
    rax = t24;

    // 0x1822cd7ce: shr rax, cl
    rax = t25;

    // 0x1822cd7d1: xor rsi, r11
    rsi = t26;

    // 0x1822cd7d4: imul rsi, r8
    rsi = t27;

    // 0x1822cd7d8: xor rax, r13
    rax = t28;

    // 0x1822cd7db: imul rax, rbx
    rax = t29;

    // 0x1822cd7df: xor rsi, rax
    rsi = t30;

    // 0x1822cd7ec: add rbx, rsi
    rbx = t31;

    // 0x1822cd7f9: mov r8, r9
    r8 = v3079;

    // 0x1822cd7fc: xor r8, rsi
    r8 = t32;

    // 0x1822cd7ff: imul r8, rsi
    r8 = t33;

    // 0x1822cd803: mov rcx, r8
    rcx = v4230;

    // 0x1822cd806: shr rcx, 0x3c
    rcx = t34;

    // 0x1822cd80a: mov r11, r8
    r11 = v4230;

    // 0x1822cd80d: shr r11, 0x20
    r11 = t35;

    // 0x1822cd811: shr r11, cl
    r11 = t36;

    // 0x1822cd814: xor r11, r8
    r11 = t37;

    // 0x1822cd817: imul r11, rsi
    r11 = t38;

    // 0x1822cd81b: xor r11, rax
    r11 = t39;

    // 0x1822cd828: xor r8, r11
    r8 = t40;

    // 0x1822cd835: mov r11, r9
    r11 = v3079;

    // 0x1822cd838: xor r11, rsi
    r11 = t41;

    // 0x1822cd83b: imul r11, rsi
    r11 = t42;

    // 0x1822cd83f: mov rcx, r11
    rcx = v4297;

    // 0x1822cd842: shr rcx, 0x3c
    rcx = t43;

    // 0x1822cd846: mov r13, r11
    r13 = v4297;

    // 0x1822cd849: shr r13, 0x20
    r13 = t44;

    // 0x1822cd84d: shr r13, cl
    r13 = t45;

    // 0x1822cd850: xor r13, r11
    r13 = t46;

    // 0x1822cd853: imul r13, rsi
    r13 = t47;

    // 0x1822cd857: xor r13, rax
    r13 = t48;

    // 0x1822cd864: xor rcx, r13
    rcx = t49;

    // 0x1822cd869: or rcx, r8
    rcx = t50;

    // 0x1822cd86c: sete sil
    rsi = t51;

    // 0x1822cd87a: mov r11, r9
    r11 = v3079;

    // 0x1822cd87d: xor r11, r8
    r11 = t52;

    // 0x1822cd880: imul r11, r8
    r11 = t53;

    // 0x1822cd884: mov rcx, r11
    rcx = v4380;

    // 0x1822cd887: shr rcx, 0x3c
    rcx = t54;

    // 0x1822cd88b: mov r13, r11
    r13 = v4380;

    // 0x1822cd88e: shr r13, 0x20
    r13 = t55;

    // 0x1822cd892: shr r13, cl
    r13 = t56;

    // 0x1822cd895: xor r13, r11
    r13 = t57;

    // 0x1822cd898: imul r13, r8
    r13 = t58;

    // 0x1822cd89c: xor r13, rax
    r13 = t59;

    // 0x1822cd8b1: sete al
    rax = t60;

    // 0x1822cd8b4: and eax, esi
    rax = t61;

    // 0x1822cd8b6: mov rdi, rax
    rdi = v4442;

    // 0x1822cd8ca: mov r11, r9
    r11 = v3079;

    // 0x1822cd8cd: xor r11, r8
    r11 = t62;

    // 0x1822cd8d0: imul r11, r8
    r11 = t63;

    // 0x1822cd8d4: mov rcx, r11
    rcx = v4473;

    // 0x1822cd8d7: shr rcx, 0x3c
    rcx = t64;

    // 0x1822cd8db: mov rsi, r11
    rsi = v4473;

    // 0x1822cd8de: shr rsi, 0x20
    rsi = t65;

    // 0x1822cd8e2: shr rsi, cl
    rsi = t66;

    // 0x1822cd8ef: mov rax, r9
    rax = v3079;

    // 0x1822cd8f2: xor rax, r13
    rax = t67;

    // 0x1822cd8f5: imul rax, r13
    rax = t68;

    // 0x1822cd8f9: mov rcx, rax
    rcx = v4513;

    // 0x1822cd8fc: shr rcx, 0x3c
    rcx = t69;

    // 0x1822cd900: mov rdx, rax
    rdx = v4513;

    // 0x1822cd903: shr rdx, 0x20
    rdx = t70;

    // 0x1822cd907: shr rdx, cl
    rdx = t71;

    // 0x1822cd90a: xor rsi, r11
    rsi = t72;

    // 0x1822cd90d: imul rsi, r8
    rsi = t73;

    // 0x1822cd911: xor rdx, rax
    rdx = t74;

    // 0x1822cd914: imul rdx, r13
    rdx = t75;

    // 0x1822cd918: xor rsi, rdx
    rsi = t76;

    // 0x1822cd925: xor r8, rsi
    r8 = t77;

    // 0x1822cd932: mov rsi, r9
    rsi = v3079;

    // 0x1822cd935: xor rsi, rax
    rsi = t78;

    // 0x1822cd938: imul rsi, rax
    rsi = t79;

    // 0x1822cd93c: mov rcx, rsi
    rcx = v4591;

    // 0x1822cd93f: shr rcx, 0x3c
    rcx = t80;

    // 0x1822cd943: mov r11, rsi
    r11 = v4591;

    // 0x1822cd946: shr r11, 0x20
    r11 = t81;

    // 0x1822cd94a: shr r11, cl
    r11 = t82;

    // 0x1822cd94d: xor r11, rsi
    r11 = t83;

    // 0x1822cd950: imul r11, rax
    r11 = t84;

    // 0x1822cd954: xor r11, rdx
    r11 = t85;

    // 0x1822cd961: xor rax, r11
    rax = t86;

    // 0x1822cd964: imul rbx, rdi
    rbx = t87;

    // 0x1822cd97c: sub rsi, rbx
    rsi = t88;

    // 0x1822cd983: or rax, r8
    rax = t89;

    // 0x1822cd986: sete al
    rax = t90;

    // 0x1822cd993: mov r11, r9
    r11 = v3079;

    // 0x1822cd996: xor r11, r8
    r11 = t91;

    // 0x1822cd999: imul r11, r8
    r11 = t92;

    // 0x1822cd99d: mov rcx, r11
    rcx = v4705;

    // 0x1822cd9a0: shr rcx, 0x3c
    rcx = t93;

    // 0x1822cd9a4: mov r13, r11
    r13 = v4705;

    // 0x1822cd9a7: shr r13, 0x20
    r13 = t94;

    // 0x1822cd9ab: shr r13, cl
    r13 = t95;

    // 0x1822cd9ae: xor r13, r11
    r13 = t96;

    // 0x1822cd9b1: imul r13, r8
    r13 = t97;

    // 0x1822cd9b8: xor r13, rdx
    r13 = t98;

    // 0x1822cd9ca: sete cl
    rcx = t99;

    // 0x1822cd9cd: mov r11, rcx
    r11 = v4776;

    // 0x1822cd9de: xor r9, r8
    r9 = t100;

    // 0x1822cd9e1: imul r9, r8
    r9 = t101;

    // 0x1822cd9e5: mov rcx, r9
    rcx = v4791;

    // 0x1822cd9e8: shr rcx, 0x3c
    rcx = t102;

    // 0x1822cd9ec: mov rdi, r9
    rdi = v4791;

    // 0x1822cd9ef: shr rdi, 0x20
    rdi = t103;

    // 0x1822cd9f3: shr rdi, cl
    rdi = t104;

    // 0x1822cd9f6: mov rcx, r11
    rcx = v4778;

    // 0x1822cda02: xor rdi, r9
    rdi = t105;

    // 0x1822cda05: imul rdi, r8
    rdi = t106;

    // 0x1822cda09: xor rdi, rdx
    rdi = t107;

    // 0x1822cda13: add rsi, rbx
    rsi = v4647;

    // 0x1822cda16: mov rax, rdi
    rax = v4851;

    // 0x1822cda19: sub rax, rsi
    rax = t108;

    // 0x1822cda26: add r11, rax
    r11 = t109;

    // 0x1822cda2d: add r11, rsi
    r11 = v4869;

    // 0x1822cda3a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3053;

    // 0x1822cda3e: mov rdx, rdi
    rdx = v4911;

    // 0x1822cda41: xor rdx, rsi
    rdx = v4909;

    // 0x1822cda48: mov rcx, rdx
    rcx = v4922;

    // 0x1822cda4f: mov rax, rdx
    rax = v4922;

    // 0x1822cda66: mov r9, rdi
    r9 = v4911;

    // 0x1822cda69: mov r8, rdi
    r8 = v4911;

    // 0x1822cda6c: xor r9, rdx
    r9 = v4958;

    // 0x1822cda73: mov rcx, r9
    rcx = v4971;

    // 0x1822cda7a: mov rdi, r9
    rdi = v4971;

    // 0x1822cda9c: mov rsi, r8
    rsi = v4962;

    // 0x1822cda9f: xor rsi, rdx
    rsi = v5022;

    // 0x1822cdaa6: mov rcx, rsi
    rcx = v5033;

    // 0x1822cdaad: mov r9, rsi
    r9 = v5033;

    // 0x1822cdae8: mov rsi, r8
    rsi = v4962;

    // 0x1822cdaeb: xor rsi, rdx
    rsi = v5105;

    // 0x1822cdaf2: mov rcx, rsi
    rcx = v5116;

    // 0x1822cdaf9: mov r9, rsi
    r9 = v5116;

    // 0x1822cdb1a: mov r12, r15
    r12 = v4044;

    // 0x1822cdb24: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2868;

    // 0x1822cdb2b: mov r9, r11
    r9 = v4901;

    // 0x1822cdb2e: neg r9
    r9 = t110;

    // 0x1822cdb3b: sub rbx, r11
    rbx = t111;

    // 0x1822cdb4c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3918;

    // 0x1822cdb50: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2988;

    // 0x1822cdb54: mov rcx, qword ptr [rcx + rdx]
    rcx = v3318;

    // 0x1822cdb69: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3972;

    // 0x1822cdb94: mov rsi, rcx
    rsi = v5286;

    // 0x1822cdba5: mov rdi, r8
    rdi = v4962;

    // 0x1822cdba8: xor rdi, rdx
    rdi = v5306;

    // 0x1822cdbaf: mov rcx, rdi
    rcx = v5317;

    // 0x1822cdbb6: mov r10, rdi
    r10 = v5317;

    // 0x1822cdbbd: shr r10, cl
    r10 = v5332;

    // 0x1822cdbd7: mov rax, r9
    rax = v5198;

    // 0x1822cdbda: sub rax, rbx
    rax = v5374;

    // 0x1822cdbe1: add r15, rax
    r15 = t112;

    // 0x1822cdbe8: add rbx, r15
    rbx = v5403;

    // 0x1822cdbeb: sub r9, rbx
    r9 = v5198;

    // 0x1822cdbf8: add r14, r9
    r14 = t113;

    // 0x1822cdc05: mov rdi, r13
    rdi = v5276;

    // 0x1822cdc08: mov r9, r13
    r9 = v5276;

    // 0x1822cdc12: mov rcx, r9
    rcx = v5446;

    // 0x1822cdc19: mov rdx, r9
    rdx = v5446;

    // 0x1822cdc2d: mov rax, rdi
    rax = v5435;

    // 0x1822cdc37: mov rcx, rax
    rcx = v5486;

    // 0x1822cdc3e: mov rsi, rax
    rsi = v5486;

    // 0x1822cdc56: mov r9, qword ptr [rbp - 0x58]
    r9 = v2912;

    // 0x1822cdc8d: mov r8, rdi
    r8 = v5435;

    // 0x1822cdc90: mov rdx, rdi
    rdx = v5435;

    // 0x1822cdc9a: mov rcx, rdx
    rcx = v5601;

    // 0x1822cdca1: mov rdi, rdx
    rdi = v5601;

    // 0x1822cdcd3: mov rdx, r8
    rdx = v5590;

    // 0x1822cdce4: mov rcx, rdx
    rcx = v5689;

    // 0x1822cdceb: mov r13, rdx
    r13 = v5689;

    // 0x1822cdd29: mov rcx, r8
    rcx = v5778;

    // 0x1822cdd30: mov r13, r8
    r13 = v5778;

    // 0x1822cdd44: add r13, qword ptr [rbp - 0x10]
    r13 = t114;

    // 0x1822cdd48: sub r13, r15
    r13 = v5825;

    // 0x1822cdd4b: sub r13, r14
    r13 = v5833;

    // 0x1822cdd58: add rax, r13
    rax = t115;

    // 0x1822cdd5b: add r11, qword ptr [rbp - 0x80]
    r11 = t116;

    // 0x1822cdd5f: add r11, rbx
    r11 = v5859;

    // 0x1822cdd62: add r11, r14
    r11 = v5867;

    // 0x1822cdd6f: add rcx, r11
    rcx = t117;

    // 0x1822cdd7c: mov r8, rdx
    r8 = v5895;

    // 0x1822cdd83: add rcx, rax
    rcx = v5885;

    // 0x1822cdd94: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4044;

    // 0x1822cdd9b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2822;

    // 0x1822cdd9f: sub rdx, rcx
    rdx = t118;

    // 0x1822cddac: add rax, rdx
    rax = t119;

    // 0x1822cddbe: mov r9, rsi
    r9 = v5940;

    // 0x1822cddc3: mov dl, byte ptr [rbp - 0x38]
    rdx = t120;

    // 0x1822cddcf: mov r11, qword ptr [rbp - 0x28]
    r11 = v5548;

    // 0x1822cddd3: or r8, r11
    r8 = v6010;

    // 0x1822cddd9: mov rcx, r8
    rcx = v6012;

    // 0x1822cdde0: or rcx, rsi
    rcx = v6019;

    // 0x1822cdde7: imul rax, rcx
    rax = v5961;

    // 0x1822cddeb: add r15, rax
    r15 = t121;

    // 0x1822cddee: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2809;

    // 0x1822cddf5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2975;

    // 0x1822cddf9: sub rdx, rcx
    rdx = t122;

    // 0x1822cddfc: mov r13, qword ptr [rbp - 0x98]
    r13 = v4822;

    // 0x1822cde07: mov r10, qword ptr [rbp - 0x18]
    r10 = v5286;

    // 0x1822cde0b: or r10, qword ptr [rbp - 0x30]
    r10 = v5216;

    // 0x1822cde13: mov rax, qword ptr [rbp - 0x20]
    rax = v3053;

    // 0x1822cde1a: sub rax, rdx
    rax = v6104;

    // 0x1822cde21: add rax, rdx
    rax = v6078;

    // 0x1822cde24: add rcx, rax
    rcx = v6064;

    // 0x1822cde2e: add rax, rcx
    rax = v6132;

    // 0x1822cde42: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3014;

    // 0x1822cde56: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3001;

    // 0x1822cde70: mov r10, r8
    r10 = v6212;

    // 0x1822cde82: or rsi, r11
    rsi = v6019;

    // 0x1822cde85: or rsi, r12
    rsi = v6245;

    // 0x1822cde8c: imul rsi, rcx
    rsi = v6204;

    // 0x1822cde93: adc r10, rdx
    r10 = v6190;

    // 0x1822cdeba: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3040;

    // 0x1822cdec1: mov rax, rcx
    rax = v6305;

    // 0x1822cdec4: and rax, rdx
    rax = t123;

    // 0x1822cdec7: add rax, rax
    rax = t124;

    // 0x1822cdeca: add rdx, rcx
    rdx = t125;

    // 0x1822cdecd: mov rsi, rdx
    rsi = v6324;

    // 0x1822cded0: sub rdx, rax
    rdx = t126;

    // 0x1822cdedd: and rsi, rax
    rsi = t127;

    // 0x1822cdee0: and rdx, rax
    rdx = t128;

    // 0x1822cdee3: mov r12, qword ptr [rbp - 0x100]
    r12 = v3066;

    // 0x1822cdeea: mov r10, r12
    r10 = v6358;

    // 0x1822cdeed: mov r8, qword ptr [rbp - 0x90]
    r8 = v5261;

    // 0x1822cdef4: sub r10, r8
    r10 = v6360;

    // 0x1822cdef7: mov rdi, r10
    rdi = v6364;

    // 0x1822cdeff: add r8, rdi
    r8 = v6374;

    // 0x1822cdf02: mov r11, qword ptr [rbp - 0x110]
    r11 = v3027;

    // 0x1822cdf09: sub r11, r8
    r11 = v6386;

    // 0x1822cdf10: mov rax, rcx
    rax = v6305;

    // 0x1822cdf13: shr rax, 0x24
    rax = t129;

    // 0x1822cdf17: shr rcx, 0x23
    rcx = t130;

    // 0x1822cdf1b: and ecx, 0x3105a4c
    rcx = t131;

    // 0x1822cdf27: seta r14b
    r14 = t132;

    // 0x1822cdf2b: or r14d, ecx
    r14 = t133;

    // 0x1822cdf3b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5919;

    // 0x1822cdf3f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x1822cdf4d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6152;

    // 0x1822cdf5d: mov r15, rsi
    r15 = v6461;

    // 0x1822cdf60: adc eax, 0
    rax = t134;

    // 0x1822cdf63: sub eax, r14d
    rax = t135;

    // 0x1822cdf66: add eax, 0x9882d26
    rax = t136;

    // 0x1822cdf6b: shl rax, 0x24
    rax = t137;

    // 0x1822cdf6f: sub rdx, r8
    rdx = v6351;

    // 0x1822cdf72: add rdx, rax
    rdx = t138;

    // 0x1822cdf79: sub rdx, r11
    rdx = v6564;

    // 0x1822cdf7c: add r11, rdi
    r11 = v6374;

    // 0x1822cdf7f: sub r10, r11
    r10 = v6364;

    // 0x1822cdf82: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6084;

    // 0x1822cdf8a: add rax, rdx
    rax = v6600;

    // 0x1822cdf8d: sub r10, rdx
    r10 = v6590;

    // 0x1822cdf90: mov r14, qword ptr [rbp - 0x40]
    r14 = v6012;

    // 0x1822cdf98: add r10, rax
    r10 = v6604;

    // 0x1822cdfa9: mov r11, qword ptr [rbp - 0x60]
    r11 = v4044;

    // 0x1822cdfb0: sub r12, rax
    r12 = t139;

    // 0x1822cdfbd: add rcx, r12
    rcx = t140;

    // 0x1822cdfc0: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6666;

    // 0x1822cdfd2: add rdx, rcx
    rdx = t141;

    // 0x1822cdfdc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3409;

    // 0x1822cdfe3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5590;

    // 0x1822cdffb: mov r10, rcx
    r10 = v6711;

    // 0x1822cdffe: mov r8, qword ptr [rbp - 0x68]
    r8 = v4653;

    // 0x1822ce006: sub rax, rdx
    rax = v6719;

    // 0x1822ce009: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3083;

    // 0x1822ce010: add rcx, rax
    rcx = t142;

    // 0x1822ce013: sub rcx, rsi
    rcx = t143;

    // 0x1822ce016: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3540;

    // 0x1822ce01d: add rdi, rax
    rdi = t144;

    // 0x1822ce020: sub rdi, rsi
    rdi = t145;

    // 0x1822ce027: sub rax, rcx
    rax = v6731;

    // 0x1822ce02d: add rdx, qword ptr [rbp - 0x108]
    rdx = v3429;

    // 0x1822ce034: sub rdi, rcx
    rdi = v6767;

    // 0x1822ce037: add rdx, rcx
    rdx = v6795;

    // 0x1822ce03e: sub rax, rdi
    rax = v6787;

    // 0x1822ce041: add rdx, rdi
    rdx = v6811;

    // 0x1822ce048: add rdx, rax
    rdx = v6831;

    // 0x1822ce05f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2822;

    // 0x1822ce063: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5244;

    // 0x1822ce06a: sub rdx, r10
    rdx = t146;

    // 0x1822ce06d: mov rcx, rdx
    rcx = v6875;

    // 0x1822ce070: mov rsi, rdx
    rsi = v6875;

    // 0x1822ce077: add r10, rcx
    r10 = v6873;

    // 0x1822ce07a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3085;

    // 0x1822ce081: sub rdi, r10
    rdi = t147;

    // 0x1822ce08b: sub rax, rdi
    rax = v6913;

    // 0x1822ce09b: add r10, rdi
    r10 = v6891;

    // 0x1822ce09e: add rdi, rcx
    rdi = v6887;

    // 0x1822ce0a1: mov rax, rsi
    rax = v6885;

    // 0x1822ce0a4: sub rax, rdi
    rax = v6955;

    // 0x1822ce0ab: add r10, rdx
    r10 = v6939;

    // 0x1822ce0ae: sub rax, rdx
    rax = v6957;

    // 0x1822ce0b5: add rax, r10
    rax = v6969;

    // 0x1822ce0c9: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4442;

    // 0x1822ce0d0: imul rdx, r11
    rdx = t148;

    // 0x1822ce0de: add rax, rdx
    rax = t149;

    // 0x1822ce0e5: sub rdx, rax
    rdx = v7012;

    // 0x1822ce0f2: add rsi, rdx
    rsi = t150;

    // 0x1822ce0f9: or r13, r8
    r13 = v6725;

    // 0x1822ce106: mov r8, qword ptr [rbp - 0x70]
    r8 = v3098;

    // 0x1822ce10e: mov r10, qword ptr [rbp - 0x120]
    r10 = v3298;

    // 0x1822ce129: sub rdi, r13
    rdi = v7063;

    // 0x1822ce136: sub r8, rdi
    r8 = v7079;

    // 0x1822ce139: sub r8, r13
    r8 = v7119;

    // 0x1822ce140: add r13, qword ptr [rbp - 0x128]
    r13 = v3318;

    // 0x1822ce147: add r13, rdi
    r13 = v7139;

    // 0x1822ce14a: add r13, r8
    r13 = v7147;

    // 0x1822ce162: add rcx, qword ptr [rbp - 0xa8]
    rcx = t151;

    // 0x1822ce17a: imul rdi, r11
    rdi = t152;

    // 0x1822ce17e: sub rdx, rsi
    rdx = v7030;

    // 0x1822ce18b: add rcx, rdx
    rcx = t153;

    // 0x1822ce193: sub rdx, rcx
    rdx = v7209;

    // 0x1822ce1a0: add r8, rdx
    r8 = t154;

    // 0x1822ce1a8: sub rdx, r8
    rdx = v7231;

    // 0x1822ce1b5: add r9, rdx
    r9 = t155;

    // 0x1822ce1bd: sub rdx, r9
    rdx = v7253;

    // 0x1822ce1ca: add r10, rdx
    r10 = t156;

    // 0x1822ce1d2: add rdi, qword ptr [rbp - 0xf8]
    rdi = t157;

    // 0x1822ce1d9: add rdi, rax
    rdi = v7297;

    // 0x1822ce1dc: add rdi, rsi
    rdi = v7305;

    // 0x1822ce1df: add rdi, rcx
    rdi = v7313;

    // 0x1822ce1e2: add rdi, r8
    rdi = v7321;

    // 0x1822ce1e5: add rdi, r9
    rdi = v7329;

    // 0x1822ce1e8: add rdi, r10
    rdi = v7337;

    // 0x1822ce1f5: add rax, rdi
    rax = t158;

    // 0x1822ce1f8: add rax, qword ptr [rbp - 0x10]
    rax = t159;

    // 0x1822ce1fc: mov r12, r15
    r12 = v6520;

    // 0x1822ce206: pop rbp
    rbp = v2057;

    // 0x18221ef5e: mov rsp, r12
    rsp = v7371;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v6056;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6485;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6626;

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
    rsi = v6688;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6843;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6989;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7155;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7453;

    // 0x18005c632: mov rsi, rdx
    rsi = v7407;

    // 0x18005c639: mov rax, rsi
    rax = v7519;

    // 0x18005c640: mov rcx, rsi
    rcx = v7519;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7574;

    // 0x18005c697: mov rax, r11
    rax = v7604;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xc12e3222f26d8d68;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee6f = t167;
    *(uint8_t*)0x7fff001fee6e = t168;
    *(uint8_t*)0x7fff001fee6d = t169;
    *(uint8_t*)0x7fff001fee6c = t170;
    *(uint8_t*)0x7fff001fee6b = t171;
    *(uint8_t*)0x7fff001fee6a = t172;
    *(uint8_t*)0x7fff001fee69 = t173;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t174;
    *(uint8_t*)0x7fff001fee76 = t175;
    *(uint8_t*)0x7fff001fee75 = t176;
    *(uint8_t*)0x7fff001fee74 = t177;
    *(uint8_t*)0x7fff001fee73 = t178;
    *(uint8_t*)0x7fff001fee72 = t179;
    *(uint8_t*)0x7fff001fee71 = t180;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t181;
    *(uint8_t*)0x7fff001fee7e = t182;
    *(uint8_t*)0x7fff001fee7d = t183;
    *(uint8_t*)0x7fff001fee7c = t184;
    *(uint8_t*)0x7fff001fee7b = t185;
    *(uint8_t*)0x7fff001fee7a = t186;
    *(uint8_t*)0x7fff001fee79 = t187;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t188;
    *(uint8_t*)0x7fff001fee96 = t189;
    *(uint8_t*)0x7fff001fee95 = t190;
    *(uint8_t*)0x7fff001fee94 = t191;
    *(uint8_t*)0x7fff001fee93 = t192;
    *(uint8_t*)0x7fff001fee92 = t193;
    *(uint8_t*)0x7fff001fee91 = t194;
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
    *(uint8_t*)0x7fff001feeaf = t195;
    *(uint8_t*)0x7fff001feeae = t196;
    *(uint8_t*)0x7fff001feead = t197;
    *(uint8_t*)0x7fff001feeac = t198;
    *(uint8_t*)0x7fff001feeab = t199;
    *(uint8_t*)0x7fff001feeaa = t200;
    *(uint8_t*)0x7fff001feea9 = t201;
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
    *(uint8_t*)0x7fff001fef1f = t202;
    *(uint8_t*)0x7fff001fef1e = t203;
    *(uint8_t*)0x7fff001fef1d = t204;
    *(uint8_t*)0x7fff001fef1c = t205;
    *(uint8_t*)0x7fff001fef1b = t206;
    *(uint8_t*)0x7fff001fef1a = t207;
    *(uint8_t*)0x7fff001fef19 = t208;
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
    *(uint8_t*)0x7fff001fef5f = t209;
    *(uint8_t*)0x7fff001fef5e = t210;
    *(uint8_t*)0x7fff001fef5d = t211;
    *(uint8_t*)0x7fff001fef5c = t212;
    *(uint8_t*)0x7fff001fef5b = t213;
    *(uint8_t*)0x7fff001fef5a = t214;
    *(uint8_t*)0x7fff001fef59 = t215;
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
    *(uint8_t*)0x7fff001fef77 = t216;
    *(uint8_t*)0x7fff001fef76 = t217;
    *(uint8_t*)0x7fff001fef75 = t218;
    *(uint8_t*)0x7fff001fef74 = t219;
    *(uint8_t*)0x7fff001fef73 = t220;
    *(uint8_t*)0x7fff001fef72 = t221;
    *(uint8_t*)0x7fff001fef71 = t222;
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
    *(uint8_t*)0x7fff001fefa7 = t223;
    *(uint8_t*)0x7fff001fefa6 = t224;
    *(uint8_t*)0x7fff001fefa5 = t225;
    *(uint8_t*)0x7fff001fefa4 = t226;
    *(uint8_t*)0x7fff001fefa3 = t227;
    *(uint8_t*)0x7fff001fefa2 = t228;
    *(uint8_t*)0x7fff001fefa1 = t229;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t230;
    *(uint8_t*)0x7fff001fefae = t231;
    *(uint8_t*)0x7fff001fefad = t232;
    *(uint8_t*)0x7fff001fefac = t233;
    *(uint8_t*)0x7fff001fefab = t234;
    *(uint8_t*)0x7fff001fefaa = t235;
    *(uint8_t*)0x7fff001fefa9 = t236;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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

    // 0x182223482: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822c83ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822c83fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822cd301: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822cd313: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xd3;
    *(uint8_t*)0x7fff001fedb6 = 0x2;
    *(uint8_t*)0x7fff001fedb5 = 0x6c;
    *(uint8_t*)0x7fff001fedb4 = 0xc5;
    *(uint8_t*)0x7fff001fedb3 = 0xd9;
    *(uint8_t*)0x7fff001fedb2 = 0xcb;
    *(uint8_t*)0x7fff001fedb1 = 0x6b;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x1822cd321: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2809;

    // 0x1822cd32d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t237;
    *(uint8_t*)0x7fff001fedbe = t238;
    *(uint8_t*)0x7fff001fedbd = t239;
    *(uint8_t*)0x7fff001fedbc = t240;
    *(uint8_t*)0x7fff001fedbb = t241;
    *(uint8_t*)0x7fff001fedba = t242;
    *(uint8_t*)0x7fff001fedb9 = t243;
    *(uint64_t*)0x7fff001fedb8 = v2822;

    // 0x1822cd343: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd5327912e9782181;

    // 0x1822cd356: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8d5208a5227d010e;

    // 0x1822cd35c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1822cd36a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8d5208a5227d010d;

    // 0x1822cd37d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x374ca287fa4258ae;

    // 0x1822cd383: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2912;

    // 0x1822cd399: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd5327912e9782182;

    // 0x1822cd3b4: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1822cd3bf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t244;
    *(uint8_t*)0x7fff001fede6 = t245;
    *(uint8_t*)0x7fff001fede5 = t246;
    *(uint8_t*)0x7fff001fede4 = t247;
    *(uint8_t*)0x7fff001fede3 = t248;
    *(uint8_t*)0x7fff001fede2 = t249;
    *(uint8_t*)0x7fff001fede1 = t250;
    *(uint64_t*)0x7fff001fede0 = v2975;

    // 0x1822cd3c7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t251;
    *(uint8_t*)0x7fff001fee1e = t252;
    *(uint8_t*)0x7fff001fee1d = t253;
    *(uint8_t*)0x7fff001fee1c = t254;
    *(uint8_t*)0x7fff001fee1b = t255;
    *(uint8_t*)0x7fff001fee1a = t256;
    *(uint8_t*)0x7fff001fee19 = t257;
    *(uint64_t*)0x7fff001fee18 = v2988;

    // 0x1822cd3cf: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3001;

    // 0x1822cd3da: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x1822cd3e5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t258;
    *(uint8_t*)0x7fff001fed26 = t259;
    *(uint8_t*)0x7fff001fed25 = t260;
    *(uint8_t*)0x7fff001fed24 = t261;
    *(uint8_t*)0x7fff001fed23 = t262;
    *(uint8_t*)0x7fff001fed22 = t263;
    *(uint8_t*)0x7fff001fed21 = t264;
    *(uint64_t*)0x7fff001fed20 = v3027;

    // 0x1822cd3f3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t265;
    *(uint8_t*)0x7fff001fed46 = t266;
    *(uint8_t*)0x7fff001fed45 = t267;
    *(uint8_t*)0x7fff001fed44 = t268;
    *(uint8_t*)0x7fff001fed43 = t269;
    *(uint8_t*)0x7fff001fed42 = t270;
    *(uint8_t*)0x7fff001fed41 = t271;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x1822cd401: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3053;

    // 0x1822cd40c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t272;
    *(uint8_t*)0x7fff001fed36 = t273;
    *(uint8_t*)0x7fff001fed35 = t274;
    *(uint8_t*)0x7fff001fed34 = t275;
    *(uint8_t*)0x7fff001fed33 = t276;
    *(uint8_t*)0x7fff001fed32 = t277;
    *(uint8_t*)0x7fff001fed31 = t278;
    *(uint64_t*)0x7fff001fed30 = v3066;

    // 0x1822cd42f: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t279;
    *(uint8_t*)0x7fff001fed1e = t280;
    *(uint8_t*)0x7fff001fed1d = t281;
    *(uint8_t*)0x7fff001fed1c = t282;
    *(uint8_t*)0x7fff001fed1b = t283;
    *(uint8_t*)0x7fff001fed1a = t284;
    *(uint8_t*)0x7fff001fed19 = t285;
    *(uint64_t*)0x7fff001fed18 = v3085;

    // 0x1822cd43d: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3098;

    // 0x1822cd460: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822cd478: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822cd4c8: mov qword ptr [r8 + r10], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3249;

    // 0x1822cd4e3: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0xb2;
    *(uint8_t*)0x7fff001fed16 = 0xdd;
    *(uint8_t*)0x7fff001fed15 = 0xb0;
    *(uint8_t*)0x7fff001fed14 = 0xca;
    *(uint8_t*)0x7fff001fed13 = 0xbd;
    *(uint8_t*)0x7fff001fed12 = 0xbf;
    *(uint8_t*)0x7fff001fed11 = 0xf1;
    *(uint64_t*)0x7fff001fed10 = v3298;

    // 0x1822cd4f7: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x50;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0xfc;
    *(uint8_t*)0x7fff001fed0c = 0x9d;
    *(uint8_t*)0x7fff001fed0b = 0x86;
    *(uint8_t*)0x7fff001fed0a = 0xba;
    *(uint8_t*)0x7fff001fed09 = 0xdb;
    *(uint64_t*)0x7fff001fed08 = v3318;

    // 0x1822cd4fe: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x7 = 0x50;
    *(uint8_t*)0x6 = 0x23;
    *(uint8_t*)0x5 = 0xfc;
    *(uint8_t*)0x4 = 0x9d;
    *(uint8_t*)0x3 = 0x86;
    *(uint8_t*)0x2 = 0xba;
    *(uint8_t*)0x1 = 0xdb;
    *(uint64_t*)0x0 = v3318;

    // 0x1822cd53f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x2d;
    *(uint8_t*)0x7fff001fed4e = 0xa2;
    *(uint8_t*)0x7fff001fed4d = 0x59;
    *(uint8_t*)0x7fff001fed4c = 0x4c;
    *(uint8_t*)0x7fff001fed4b = 0x6f;
    *(uint8_t*)0x7fff001fed4a = 0x89;
    *(uint8_t*)0x7fff001fed49 = 0x6d;
    *(uint64_t*)0x7fff001fed48 = v3409;

    // 0x1822cd553: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x51;
    *(uint8_t*)0x7fff001fed2a = 0xda;
    *(uint8_t*)0x7fff001fed29 = 0x64;
    *(uint64_t*)0x7fff001fed28 = v3429;

    // 0x1822cd564: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x1821d3767 = 0x0;
    *(uint8_t*)0x1821d3766 = 0x0;
    *(uint8_t*)0x1821d3765 = 0x0;
    *(uint8_t*)0x1821d3764 = 0x0;
    *(uint8_t*)0x1821d3763 = 0x51;
    *(uint8_t*)0x1821d3762 = 0xda;
    *(uint8_t*)0x1821d3761 = 0x64;
    *(uint64_t*)0x1821d3760 = v3429;

    // 0x1822cd57f: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t286;
    *(uint8_t*)0x7fff001fed66 = t287;
    *(uint8_t*)0x7fff001fed65 = t288;
    *(uint8_t*)0x7fff001fed64 = t289;
    *(uint8_t*)0x7fff001fed63 = t290;
    *(uint8_t*)0x7fff001fed62 = t291;
    *(uint8_t*)0x7fff001fed61 = t292;
    *(uint64_t*)0x7fff001fed60 = v3083;

    // 0x1822cd5c4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t293;
    *(uint8_t*)0x7fff001fed56 = t294;
    *(uint8_t*)0x7fff001fed55 = t295;
    *(uint8_t*)0x7fff001fed54 = t296;
    *(uint8_t*)0x7fff001fed53 = t297;
    *(uint8_t*)0x7fff001fed52 = t298;
    *(uint8_t*)0x7fff001fed51 = t299;
    *(uint64_t*)0x7fff001fed50 = v3540;

    // 0x1822cd5e9: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001fed03 = 0xc9;
    *(uint8_t*)0x7fff001fed02 = 0xa7;
    *(uint8_t*)0x7fff001fed01 = 0xcb;
    *(uint8_t*)0x7fff001fed00 = 0xbe;
    *(uint32_t*)0x7fff001fed00 = 0xc9a7cbbe;

    // 0x1822cd66f: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xbd;
    *(uint64_t*)0x7fff001fed38 = v3111;

    // 0x1822cd6e9: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x1821d376f = 0x0;
    *(uint8_t*)0x1821d376e = 0x0;
    *(uint8_t*)0x1821d376d = 0x0;
    *(uint8_t*)0x1821d376c = 0x0;
    *(uint8_t*)0x1821d376b = 0x49;
    *(uint8_t*)0x1821d376a = 0x63;
    *(uint8_t*)0x1821d3769 = 0x9e;
    *(uint64_t*)0x1821d3768 = v3885;

    // 0x1822cd6fb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3918;

    // 0x1822cd726: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t300;
    *(uint8_t*)0x7fff001fedee = t301;
    *(uint8_t*)0x7fff001feded = t302;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint8_t*)0x7fff001fedeb = t304;
    *(uint8_t*)0x7fff001fedea = t305;
    *(uint8_t*)0x7fff001fede9 = t306;
    *(uint64_t*)0x7fff001fede8 = v3972;

    // 0x1822cd8a9: cmp r13, rax
    *(bytes<0>*)<sym> = t307;

    // 0x1822cd8b4: and eax, esi
    *(bytes<0>*)<sym> = t308;

    // 0x1822cd8b9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t309;
    *(uint8_t*)0x7fff001fed86 = t310;
    *(uint8_t*)0x7fff001fed85 = t311;
    *(uint8_t*)0x7fff001fed84 = t312;
    *(uint8_t*)0x7fff001fed83 = t313;
    *(uint8_t*)0x7fff001fed82 = t314;
    *(uint8_t*)0x7fff001fed81 = t315;
    *(uint64_t*)0x7fff001fed80 = v4442;

    // 0x1822cd96e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4653;

    // 0x1822cd9c7: cmp r13, rax
    *(bytes<0>*)<sym> = t316;

    // 0x1822cd9fb: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4822;

    // 0x1822cda0c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v4851;

    // 0x1822cdb1d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x2c;
    *(uint8_t*)0x7fff001fedd6 = 0x90;
    *(uint8_t*)0x7fff001fedd5 = 0xa9;
    *(uint8_t*)0x7fff001fedd4 = 0xb;
    *(uint8_t*)0x7fff001fedd3 = 0x3a;
    *(uint8_t*)0x7fff001fedd2 = 0x4f;
    *(uint8_t*)0x7fff001fedd1 = 0xb2;
    *(uint64_t*)0x7fff001fedd0 = v4044;

    // 0x1822cdb41: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5216;

    // 0x1822cdb58: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x50;
    *(uint8_t*)0x7fff001fed96 = 0x23;
    *(uint8_t*)0x7fff001fed95 = 0xfc;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x86;
    *(uint8_t*)0x7fff001fed92 = 0xba;
    *(uint8_t*)0x7fff001fed91 = 0xdb;
    *(uint64_t*)0x7fff001fed90 = v5244;

    // 0x1822cdb71: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5261;

    // 0x1822cdb97: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5286;

    // 0x1822cdbdd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
    *(uint64_t*)0x7fff001fee20 = v5376;

    // 0x1822cdc63: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5548;

    // 0x1822cdc78: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc3a65f42084736;

    // 0x1822cdc7f: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1822cdcc2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x11916f4749eb7fc1;

    // 0x1822cdcd6: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0xc9;
    *(uint8_t*)0x7fff001fedaa = 0xa7;
    *(uint8_t*)0x7fff001feda9 = 0xcb;
    *(uint64_t*)0x7fff001feda8 = v5590;

    // 0x1822cdd11: cmp r13, rax
    *(bytes<0>*)<sym> = 0xee35b2515ce39356;

    // 0x1822cdd7f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5895;

    // 0x1822cdd86: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v5919;

    // 0x1822cdddc: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6012;

    // 0x1822cdde3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6034;

    // 0x1822cde0f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6084;

    // 0x1822cde31: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v6152;

    // 0x1822cdf1b: and ecx, 0x3105a4c
    *(bytes<0>*)<sym> = t338;

    // 0x1822cdf24: cmp rdx, rsi
    *(bytes<0>*)<sym> = t339;

    // 0x1822cdf2b: or r14d, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x1822cdf38: cmp rsi, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x1822cdf46: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t342;
    *(uint8_t*)0x7fff001fee46 = t343;
    *(uint8_t*)0x7fff001fee45 = t344;
    *(uint8_t*)0x7fff001fee44 = t345;
    *(uint8_t*)0x7fff001fee43 = t346;
    *(uint8_t*)0x7fff001fee42 = t347;
    *(uint8_t*)0x7fff001fee41 = t348;
    *(uint64_t*)0x7fff001fee40 = v6459;

    // 0x1822cdf49: mov qword ptr [rsi + 0x28], r15
    *(uint8_t*)0x7fff001fee6f = t349;
    *(uint8_t*)0x7fff001fee6e = t350;
    *(uint8_t*)0x7fff001fee6d = t351;
    *(uint8_t*)0x7fff001fee6c = t352;
    *(uint8_t*)0x7fff001fee6b = t353;
    *(uint8_t*)0x7fff001fee6a = t354;
    *(uint8_t*)0x7fff001fee69 = t355;
    *(uint64_t*)0x7fff001fee68 = v6056;

    // 0x1822cdf51: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6485;

    // 0x1822cdf55: mov qword ptr [rsi + 0x40], rbx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v6285;

    // 0x1822cdf59: mov qword ptr [rsi + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6295;

    // 0x1822cdf60: adc eax, 0
    *(bytes<0>*)<sym> = t356;

    // 0x1822cdf63: sub eax, r14d
    *(bytes<0>*)<sym> = t357;

    // 0x1822cdf66: add eax, 0x9882d26
    *(bytes<0>*)<sym> = t358;

    // 0x1822cdf9b: mov qword ptr [rsi + 0x68], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6626;

    // 0x1822cdfd5: mov qword ptr [rsi + 0x118], rdx
    *(uint8_t*)0x7fff001fef5f = t359;
    *(uint8_t*)0x7fff001fef5e = t360;
    *(uint8_t*)0x7fff001fef5d = t361;
    *(uint8_t*)0x7fff001fef5c = t362;
    *(uint8_t*)0x7fff001fef5b = t363;
    *(uint8_t*)0x7fff001fef5a = t364;
    *(uint8_t*)0x7fff001fef59 = t365;
    *(uint64_t*)0x7fff001fef58 = v6688;

    // 0x1822ce04b: mov qword ptr [r15 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x51;
    *(uint8_t*)0x7fff001fefa2 = 0xda;
    *(uint8_t*)0x7fff001fefa1 = 0x64;
    *(uint64_t*)0x7fff001fefa0 = v6843;

    // 0x1822ce0b8: mov qword ptr [r15 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x50;
    *(uint8_t*)0x7fff001fefae = 0x23;
    *(uint8_t*)0x7fff001fefad = 0xfc;
    *(uint8_t*)0x7fff001fefac = 0x9d;
    *(uint8_t*)0x7fff001fefab = 0x86;
    *(uint8_t*)0x7fff001fefaa = 0xba;
    *(uint8_t*)0x7fff001fefa9 = 0xdb;
    *(uint64_t*)0x7fff001fefa8 = v6989;

    // 0x1822ce14d: mov qword ptr [r15 + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = 0x50;
    *(uint8_t*)0x7fff001fefce = 0x23;
    *(uint8_t*)0x7fff001fefcd = 0xfc;
    *(uint8_t*)0x7fff001fefcc = 0x9d;
    *(uint8_t*)0x7fff001fefcb = 0x86;
    *(uint8_t*)0x7fff001fefca = 0xba;
    *(uint8_t*)0x7fff001fefc9 = 0xdb;
    *(uint64_t*)0x7fff001fefc8 = v7155;

    // 0x1822ce169: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t366;
    *(uint8_t*)0x7fff001fefde = t367;
    *(uint8_t*)0x7fff001fefdd = t368;
    *(uint8_t*)0x7fff001fefdc = t369;
    *(uint8_t*)0x7fff001fefdb = t370;
    *(uint8_t*)0x7fff001fefda = t371;
    *(uint8_t*)0x7fff001fefd9 = t372;
    *(uint64_t*)0x7fff001fefd8 = v7184;

    // 0x18221ef61: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x18221ef66;

    // 0x18221ef6e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x18221ef73;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t373;
    *(uint8_t*)0x7fff001feff6 = t374;
    *(uint8_t*)0x7fff001feff5 = t375;
    *(uint8_t*)0x7fff001feff4 = t376;
    *(uint8_t*)0x7fff001feff3 = t377;
    *(uint8_t*)0x7fff001feff2 = t378;
    *(uint8_t*)0x7fff001feff1 = t379;
    *(uint64_t*)0x7fff001feff0 = v7443;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t380;
    *(uint8_t*)0x7fff001fefee = t381;
    *(uint8_t*)0x7fff001fefed = t382;
    *(uint8_t*)0x7fff001fefec = t383;
    *(uint8_t*)0x7fff001fefeb = t384;
    *(uint8_t*)0x7fff001fefea = t385;
    *(uint8_t*)0x7fff001fefe9 = t386;
    *(uint64_t*)0x7fff001fefe8 = v7433;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t387;
    *(uint8_t*)0x7fff001fefe6 = t388;
    *(uint8_t*)0x7fff001fefe5 = t389;
    *(uint8_t*)0x7fff001fefe4 = t390;
    *(uint8_t*)0x7fff001fefe3 = t391;
    *(uint8_t*)0x7fff001fefe2 = t392;
    *(uint8_t*)0x7fff001fefe1 = t393;
    *(uint64_t*)0x7fff001fefe0 = v7399;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7455;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x1c41c80984211;
```
