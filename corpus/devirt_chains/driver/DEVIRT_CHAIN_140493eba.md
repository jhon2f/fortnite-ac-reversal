# Devirtualized pseudocode — chain driver_140493eba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140493eba` |
| seed | `0x2e70f46feb158664` |
| insns_emulated | `3791` |
| expected_insns | `887` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1634` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 855 |
| raw mem_writes | 6666 |
| stmts after lifting | 1921 |
| constant-only writes before fold | 1099 |
| constant-only writes after fold  | 1099 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1636
```

## CSE common sub-expressions

```
    t1 = (v3492 - v3558)
    t2 = (v3515 + v3560)
    t3 = (v3587 + v3579)
    t4 = (v3622 + v3560)
    t5 = (v3629 - v3648)
    t6 = (v3662 + v3652)
    t7 = (v3660 + v3558)
    t8 = zext<?>(v3799)
    t9 = zext<?>(v3802)
   t10 = zext<?>(v3861)
   t11 = (v3874 >> 0x16)
   t12 = zext<?>(v3899)
   t13 = zext<?>(v3907)
   t14 = (v3915 >> 0x17)
   t15 = zext<?>(v3933)
   t16 = zext<?>(v3936)
   t17 = zext<?>(v3988)
   t18 = zext<?>(v4014)
   t19 = (v4004 << 0x17)
   t20 = (v4022 | v3908)
   t21 = (v3795 >> 0x2d)
   t22 = (v4059 >> 0x2e)
   t23 = concat(0x0, (((~(v4098) & ~(v4102)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4137)
   t25 = zext<?>(v4216)
   t26 = zext<?>(v4225)
   t27 = (v4242 & v4029)
   t28 = (v4234 << 0x2e)
   t29 = (v4244 | v4251)
   t30 = (v4258 - v3787)
   t31 = (v4294 ^ v4292)
   t32 = (v4296 * v4292)
   t33 = (v4307 >> 0x3c)
   t34 = (v4316 >> 0x20)
   t35 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t36 = (v4284 + v3787)
   t37 = (v4325 ^ v4303)
   t38 = (v4340 * v4292)
   t39 = (v4353 ^ v4351)
   t40 = (v4355 * v4351)
   t41 = (v4366 >> 0x3c)
   t42 = (v4375 >> 0x20)
   t43 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t44 = (v4384 ^ v4362)
   t45 = (v4391 * v4351)
   t46 = (v4347 ^ v4398)
   t47 = (v4409 + v4402)
   t48 = (v4421 ^ v4419)
   t49 = (v4423 * v4419)
   t50 = (v4434 >> 0x3c)
   t51 = (v4443 >> 0x20)
   t52 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t53 = (v4452 ^ v4430)
   t54 = (v4459 * v4419)
   t55 = (v4466 ^ v4398)
   t56 = (v4479 ^ v4477)
   t57 = (v4481 * v4477)
   t58 = (v4492 >> 0x3c)
   t59 = (v4501 >> 0x20)
   t60 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t61 = (v4517 ^ v4470)
   t62 = (v4510 ^ v4488)
   t63 = (v4526 * v4477)
   t64 = (v4533 ^ v4398)
   t65 = (v4544 ^ v4537)
   t66 = (v4546 | v4519)
   t67 = concat(0x0, ((v4565 == 1) ? 0x1 : 0x0))
   t68 = (v4290 ^ v4569)
   t69 = (v4571 * v4569)
   t70 = (v4582 >> 0x3c)
   t71 = (v4591 >> 0x20)
   t72 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t73 = (v4600 ^ v4578)
   t74 = (v4607 * v4569)
   t75 = (v4614 ^ v4398)
   t76 = concat(0x0, ((v4640 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4688)
   t78 = (v4411 * v4689)
   t79 = (v5239 - v4771)
   t80 = (v5249 + v5241)
   t81 = (v5259 + v4771)
   t82 = (v5469 - v5271)
   t83 = (v5271 + v5492)
   t84 = (v5533 - v5518)
   t85 = (v5708 - v5520)
   t86 = (v5715 - v5492)
   t87 = (v5739 + v5731)
   t88 = (v5816 - v5808)
   t89 = (v6154 - v5271)
   t90 = (v6156 - v5492)
   t91 = (v6180 - v6071)
   t92 = (v6196 + v6188)
   t93 = (v5518 + v4914)
   t94 = (v6214 + v6071)
   t95 = (v6230 + v6222)
   t96 = (v6366 - v6374)
   t97 = (v6430 - v6432)
   t98 = (v6442 + v6432)
   t99 = (v6513 & v6525)
  t100 = (v6502 >> 0x26)
  t101 = zext<?>(v6557)
  t102 = zext<?>(v6573)
  t103 = zext<?>(v6597)
  t104 = (v6598 << 0x26)
  t105 = (v6620 - v6613)
  t106 = (v6630 + v6613)
  t107 = -(v6755)
  t108 = (v6955 * v6957)
  t109 = (v6963 * v6957)
  t110 = (v6969 + v6965)
  t111 = (v6965 - v6979)
  t112 = (v6991 + v6983)
  t113 = (v6983 - v7001)
  t114 = (v7013 + v7005)
  t115 = (v7035 + v7027)
  t116 = (v7057 + v7049)
  t117 = (v7049 - v7067)
  t118 = (v7079 + v7071)
  t119 = (v6959 + v2803)
  t120 = (v7093 + v6979)
  t121 = (v7101 + v7001)
  t122 = (v7125 + v7067)
  t123 = (v7149 + v7141)
  t124 = (v7151 + v6244)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v3558)
  t210 = extract<55:48>(v3558)
  t211 = extract<47:40>(v3558)
  t212 = extract<39:32>(v3558)
  t213 = extract<31:24>(v3558)
  t214 = extract<23:16>(v3558)
  t215 = extract<15:8>(v3558)
  t216 = extract<63:56>(v3747)
  t217 = extract<55:48>(v3747)
  t218 = extract<47:40>(v3747)
  t219 = extract<39:32>(v3747)
  t220 = extract<31:24>(v3747)
  t221 = extract<23:16>(v3747)
  t222 = extract<15:8>(v3747)
  t223 = extract<63:56>(v3766)
  t224 = extract<55:48>(v3766)
  t225 = extract<47:40>(v3766)
  t226 = extract<39:32>(v3766)
  t227 = extract<31:24>(v3766)
  t228 = extract<23:16>(v3766)
  t229 = extract<15:8>(v3766)
  t230 = extract<31:0>(v3795)
  t231 = (v3799 & 0x7fffff)
  t232 = (v3861 & 0x7fffff)
  t233 = extract<31:0>(v3917)
  t234 = (extract<31:0>(v3917) & 0x7fffff)
  t235 = (v3933 & 0x7fffff)
  t236 = (v3936 - v3988)
  t237 = extract<31:0>(v4104)
  t238 = extract<31:0>(v4082)
  t239 = (v4216 + v4137)
  t240 = extract<63:56>(v4258)
  t241 = extract<55:48>(v4258)
  t242 = extract<47:40>(v4258)
  t243 = extract<39:32>(v4258)
  t244 = extract<31:24>(v4258)
  t245 = extract<23:16>(v4258)
  t246 = extract<15:8>(v4258)
  t247 = (v4618 - v4625)
  t248 = (extract<31:0>(v4644) & extract<31:0>(v4567))
  t249 = extract<63:56>(v4689)
  t250 = extract<55:48>(v4689)
  t251 = extract<47:40>(v4689)
  t252 = extract<39:32>(v4689)
  t253 = extract<31:24>(v4688)
  t254 = extract<23:16>(v4688)
  t255 = extract<15:8>(v4688)
  t256 = extract<63:56>(v4927)
  t257 = extract<55:48>(v4927)
  t258 = extract<47:40>(v4927)
  t259 = extract<39:32>(v4927)
  t260 = extract<31:24>(v4927)
  t261 = extract<23:16>(v4927)
  t262 = extract<15:8>(v4927)
  t263 = extract<63:56>(v4940)
  t264 = extract<55:48>(v4940)
  t265 = extract<47:40>(v4940)
  t266 = extract<39:32>(v4940)
  t267 = extract<31:24>(v4940)
  t268 = extract<23:16>(v4940)
  t269 = extract<15:8>(v4940)
  t270 = extract<63:56>(v4966)
  t271 = extract<55:48>(v4966)
  t272 = extract<47:40>(v4966)
  t273 = extract<39:32>(v4966)
  t274 = extract<31:24>(v4966)
  t275 = extract<23:16>(v4966)
  t276 = extract<15:8>(v4966)
  t277 = extract<63:56>(v4979)
  t278 = extract<55:48>(v4979)
  t279 = extract<47:40>(v4979)
  t280 = extract<39:32>(v4979)
  t281 = extract<31:24>(v4979)
  t282 = extract<23:16>(v4979)
  t283 = extract<15:8>(v4979)
  t284 = extract<63:56>(v4992)
  t285 = extract<55:48>(v4992)
  t286 = extract<47:40>(v4992)
  t287 = extract<39:32>(v4992)
  t288 = extract<31:24>(v4992)
  t289 = extract<23:16>(v4992)
  t290 = extract<15:8>(v4992)
  t291 = extract<63:56>(v5005)
  t292 = extract<55:48>(v5005)
  t293 = extract<47:40>(v5005)
  t294 = extract<39:32>(v5005)
  t295 = extract<31:24>(v5005)
  t296 = extract<23:16>(v5005)
  t297 = extract<15:8>(v5005)
  t298 = extract<63:56>(v4332)
  t299 = extract<55:48>(v4332)
  t300 = extract<47:40>(v4332)
  t301 = extract<39:32>(v4332)
  t302 = extract<31:24>(v4332)
  t303 = extract<23:16>(v4332)
  t304 = extract<15:8>(v4332)
  t305 = extract<63:56>(v5271)
  t306 = extract<55:48>(v5271)
  t307 = extract<47:40>(v5271)
  t308 = extract<39:32>(v5271)
  t309 = extract<31:24>(v5271)
  t310 = extract<23:16>(v5271)
  t311 = extract<15:8>(v5271)
  t312 = extract<63:56>(v6244)
  t313 = extract<55:48>(v6244)
  t314 = extract<47:40>(v6244)
  t315 = extract<39:32>(v6244)
  t316 = extract<31:24>(v6244)
  t317 = extract<23:16>(v6244)
  t318 = extract<15:8>(v6244)
  t319 = extract<63:56>(v6398)
  t320 = extract<55:48>(v6398)
  t321 = extract<47:40>(v6398)
  t322 = extract<39:32>(v6398)
  t323 = extract<31:24>(v6398)
  t324 = extract<23:16>(v6398)
  t325 = extract<15:8>(v6398)
  t326 = extract<63:56>(v6446)
  t327 = extract<55:48>(v6446)
  t328 = extract<47:40>(v6446)
  t329 = extract<39:32>(v6446)
  t330 = extract<31:24>(v6446)
  t331 = extract<23:16>(v6446)
  t332 = extract<15:8>(v6446)
  t333 = extract<31:0>(v6541)
  t334 = (extract<31:0>(v6541) + zext<?>(v6567))
  t335 = (v6573 - (v6557 + zext<?>(v6591)))
  t336 = extract<63:56>(v6634)
  t337 = extract<55:48>(v6634)
  t338 = extract<47:40>(v6634)
  t339 = extract<39:32>(v6634)
  t340 = extract<31:24>(v6634)
  t341 = extract<23:16>(v6634)
  t342 = extract<15:8>(v6634)
  t343 = extract<63:56>(v6779)
  t344 = extract<55:48>(v6779)
  t345 = extract<47:40>(v6779)
  t346 = extract<39:32>(v6779)
  t347 = extract<31:24>(v6779)
  t348 = extract<23:16>(v6779)
  t349 = extract<15:8>(v6779)
  t350 = extract<63:56>(v6814)
  t351 = extract<55:48>(v6814)
  t352 = extract<47:40>(v6814)
  t353 = extract<39:32>(v6814)
  t354 = extract<31:24>(v6814)
  t355 = extract<23:16>(v6814)
  t356 = extract<15:8>(v6814)
  t357 = extract<7:0>(v7227)
  t358 = (0x2 * extract<7:0>(v7227))
  t359 = (0x3 * extract<7:0>(v7227))
  t360 = (0x4 * extract<7:0>(v7227))
  t361 = (0x5 * extract<7:0>(v7227))
  t362 = (0x6 * extract<7:0>(v7227))
  t363 = (0x7 * extract<7:0>(v7227))
  t364 = (0x8 * extract<7:0>(v7227))
  t365 = (0x9 * extract<7:0>(v7227))
  t366 = (0xa * extract<7:0>(v7227))
  t367 = (0xb * extract<7:0>(v7227))
  t368 = (0xc * extract<7:0>(v7227))
  t369 = (0xd * extract<7:0>(v7227))
  t370 = (0xe * extract<7:0>(v7227))
  t371 = (0xf * extract<7:0>(v7227))
  t372 = (0x10 * extract<7:0>(v7227))
  t373 = (0x11 * extract<7:0>(v7227))
  t374 = (0x12 * extract<7:0>(v7227))
  t375 = (0x13 * extract<7:0>(v7227))
  t376 = (0x14 * extract<7:0>(v7227))
  t377 = (0x15 * extract<7:0>(v7227))
  t378 = (0x16 * extract<7:0>(v7227))
  t379 = (0x17 * extract<7:0>(v7227))
  t380 = (0x18 * extract<7:0>(v7227))
  t381 = (0x19 * extract<7:0>(v7227))
  t382 = (0x1a * extract<7:0>(v7227))
  t383 = (0x1b * extract<7:0>(v7227))
  t384 = (0x1c * extract<7:0>(v7227))
  t385 = (0x1d * extract<7:0>(v7227))
  t386 = (0x1e * extract<7:0>(v7227))
  t387 = (0x1f * extract<7:0>(v7227))
  t388 = (0x20 * extract<7:0>(v7227))
  t389 = (0x21 * extract<7:0>(v7227))
  t390 = (0x22 * extract<7:0>(v7227))
  t391 = (0x23 * extract<7:0>(v7227))
  t392 = (0x24 * extract<7:0>(v7227))
  t393 = (0x25 * extract<7:0>(v7227))
  t394 = (0x26 * extract<7:0>(v7227))
  t395 = (0x27 * extract<7:0>(v7227))
  t396 = (0x28 * extract<7:0>(v7227))
  t397 = (0x29 * extract<7:0>(v7227))
  t398 = (0x2a * extract<7:0>(v7227))
  t399 = (0x2b * extract<7:0>(v7227))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14175362b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fd5cdd: mov rbp, rsp
    rbp = v2770;

    // 0x141fd5ceb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141fd5cf7: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141fd5cff: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141fd5d2b: mov r8, rdi
    r8 = v2816;

    // 0x141fd5d3c: lea rsi, [rdi + rcx]
    rsi = v2858;

    // 0x141fd5d40: mov r11, rdi
    r11 = v2816;

    // 0x141fd5d5f: mov rsi, r11
    rsi = v2862;

    // 0x141fd5d78: mov r10, r11
    r10 = v2862;

    // 0x141fd5d7b: xor r10, r9
    r10 = v2928;

    // 0x141fd5d82: mov rcx, r10
    rcx = v2939;

    // 0x141fd5d89: mov rdi, r10
    rdi = v2939;

    // 0x141fd5da7: mov r9, r11
    r9 = v2862;

    // 0x141fd5daa: mov r14, r11
    r14 = v2862;

    // 0x141fd5dad: xor r9, r8
    r9 = v2986;

    // 0x141fd5db4: mov rcx, r9
    rcx = v2999;

    // 0x141fd5dbb: mov r10, r9
    r10 = v2999;

    // 0x141fd5dea: xor r11, r10
    r11 = v3055;

    // 0x141fd5df1: mov rcx, r11
    rcx = v3075;

    // 0x141fd5df8: mov r9, r11
    r9 = v3075;

    // 0x141fd5e16: mov r11, r14
    r11 = v2990;

    // 0x141fd5e19: xor r11, r10
    r11 = v3122;

    // 0x141fd5e20: mov rcx, r11
    rcx = v3133;

    // 0x141fd5e27: mov r14, r11
    r14 = v3133;

    // 0x141fd5e7b: mov r10, rsi
    r10 = v3253;

    // 0x141fd5e91: mov r8, rdi
    r8 = v3278;

    // 0x141fd5ea7: mov r11, rdi
    r11 = v3299;

    // 0x141fd5eb7: mov rdi, r13
    rdi = v2818;

    // 0x141fd5ec7: mov r13, qword ptr [rbp - 0x70]
    r13 = v2803;

    // 0x141fd5ed1: sub rdx, rcx
    rdx = v3333;

    // 0x141fd5ed7: add r12, rcx
    r12 = v3349;

    // 0x141fd5edf: mov r9, r8
    r9 = v3280;

    // 0x141fd5ee9: imul rdx, rcx
    rdx = v3341;

    // 0x141fd5f1c: sub rdx, rax
    rdx = v3439;

    // 0x141fd5f1f: imul rdx, rcx
    rdx = v3462;

    // 0x141fd5f26: add r8, rax
    r8 = v3474;

    // 0x141fd5f29: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x141fd5f2d: mov rax, qword ptr [r15 + 0xa8]
    rax = v2315;

    // 0x141fd5f66: mov r8, qword ptr [r15 + 0x100]
    r8 = v2055;

    // 0x141fd5f6d: sub rax, r8
    rax = t1;

    // 0x141fd5f77: add rcx, rax
    rcx = t2;

    // 0x141fd5f84: add rdx, rcx
    rdx = t3;

    // 0x141fd5f8b: add rdx, rsi
    rdx = v3589;

    // 0x141fd5f9f: add rcx, rax
    rcx = t4;

    // 0x141fd5fa6: imul rdx, r11
    rdx = v3601;

    // 0x141fd5faa: sub rcx, rdx
    rcx = t5;

    // 0x141fd5fad: mov r10, rdx
    r10 = v3648;

    // 0x141fd5fba: add rax, rcx
    rax = t6;

    // 0x141fd5fbd: mov rbx, rax
    rbx = v3664;

    // 0x141fd5fcd: mov rsi, r13
    rsi = v3323;

    // 0x141fd5fd0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2862;

    // 0x141fd5fd4: sub rsi, rcx
    rsi = v3683;

    // 0x141fd5fda: mov rdi, rcx
    rdi = v3685;

    // 0x141fd5fdd: mov r14, rcx
    r14 = v3685;

    // 0x141fd5fee: mov rax, rdi
    rax = v3707;

    // 0x141fd5ff4: mov rcx, rax
    rcx = v3718;

    // 0x141fd600c: add r10, r8
    r10 = t7;

    // 0x141fd6013: imul rbx, r9
    rbx = v3672;

    // 0x141fd601b: imul r12, r11
    r12 = v3727;

    // 0x141fd601f: mov rdx, r14
    rdx = v3705;

    // 0x141fd6022: add r12, r14
    r12 = v3781;

    // 0x141fd6025: mov r9, qword ptr [r15 + 0x88]
    r9 = v2058;

    // 0x141fd6032: mov r14d, r9d
    r14 = t8;

    // 0x141fd6035: and r14d, r11d
    r14 = t9;

    // 0x141fd6052: mov rsi, rax
    rsi = v3821;

    // 0x141fd6055: add rsi, rcx
    rsi = v3723;

    // 0x141fd6061: lea r13d, [rsi + r9]
    r13 = t10;

    // 0x141fd6065: mov ebx, r13d
    rbx = t10;

    // 0x141fd6068: sub r13d, eax
    r13 = t10;

    // 0x141fd606b: mov rax, r9
    rax = v3795;

    // 0x141fd606e: shr rax, 0x16
    rax = t11;

    // 0x141fd6072: mov rdi, rsi
    rdi = v3828;

    // 0x141fd607b: and ebx, r11d
    rbx = t12;

    // 0x141fd607e: and r13d, r11d
    r13 = t13;

    // 0x141fd6081: mov r8, r9
    r8 = v3795;

    // 0x141fd6084: shr r8, 0x17
    r8 = t14;

    // 0x141fd6088: mov rax, rsi
    rax = v3828;

    // 0x141fd608f: lea ecx, [rax + r8]
    rcx = t15;

    // 0x141fd6093: and r8d, r11d
    r8 = t16;

    // 0x141fd60aa: add ecx, r15d
    rcx = t15;

    // 0x141fd60ad: mov ebx, ecx
    rbx = t15;

    // 0x141fd60af: and ebx, r11d
    rbx = t17;

    // 0x141fd60b2: sub ecx, edi
    rcx = t15;

    // 0x141fd60b4: sub ecx, r14d
    rcx = t15;

    // 0x141fd60b7: mov r10d, ecx
    r10 = t15;

    // 0x141fd60ba: and r10d, r11d
    r10 = t18;

    // 0x141fd60bd: shl rcx, 0x17
    rcx = t19;

    // 0x141fd60c1: or rcx, r13
    rcx = t20;

    // 0x141fd60c4: mov r11, rsi
    r11 = v3828;

    // 0x141fd60d1: mov r11, r9
    r11 = v3795;

    // 0x141fd60d4: shr r9, 0x2d
    r9 = t21;

    // 0x141fd60df: shr r11, 0x2e
    r11 = t22;

    // 0x141fd60e9: seta r9b
    r9 = t23;

    // 0x141fd60ff: or r8d, r9d
    r8 = t24;

    // 0x141fd6121: add edx, r11d
    rdx = t25;

    // 0x141fd6124: add edx, r8d
    rdx = t26;

    // 0x141fd6127: sub edx, ebx
    rdx = t26;

    // 0x141fd6133: and rsi, rcx
    rsi = t27;

    // 0x141fd6136: shl rdx, 0x2e
    rdx = t28;

    // 0x141fd613a: or rsi, rdx
    rsi = t29;

    // 0x141fd6144: sub rsi, r12
    rsi = t30;

    // 0x141fd6147: imul rsi, qword ptr [rbp - 0x60]
    rsi = v4276;

    // 0x141fd614c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x141fd6150: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x141fd615e: mov rdi, rdx
    rdi = v4290;

    // 0x141fd6161: xor rdi, rax
    rdi = t31;

    // 0x141fd6164: imul rdi, rax
    rdi = t32;

    // 0x141fd6168: mov rcx, rdi
    rcx = v4303;

    // 0x141fd616b: shr rcx, 0x3c
    rcx = t33;

    // 0x141fd616f: mov r8, rdi
    r8 = v4303;

    // 0x141fd6172: shr r8, 0x20
    r8 = t34;

    // 0x141fd6176: shr r8, cl
    r8 = t35;

    // 0x141fd6179: add rsi, r12
    rsi = t36;

    // 0x141fd617c: xor r8, rdi
    r8 = t37;

    // 0x141fd617f: imul r8, rax
    r8 = t38;

    // 0x141fd618d: mov r9, rdx
    r9 = v4290;

    // 0x141fd6190: xor r9, rax
    r9 = t39;

    // 0x141fd6193: imul r9, rax
    r9 = t40;

    // 0x141fd6197: mov rcx, r9
    rcx = v4362;

    // 0x141fd619a: shr rcx, 0x3c
    rcx = t41;

    // 0x141fd619e: mov rdi, r9
    rdi = v4362;

    // 0x141fd61a1: shr rdi, 0x20
    rdi = t42;

    // 0x141fd61a5: shr rdi, cl
    rdi = t43;

    // 0x141fd61a8: xor rdi, r9
    rdi = t44;

    // 0x141fd61ab: imul rdi, rax
    rdi = t45;

    // 0x141fd61af: xor r8, rdi
    r8 = t46;

    // 0x141fd61bc: add rax, r8
    rax = t47;

    // 0x141fd61c9: mov r10, rdx
    r10 = v4290;

    // 0x141fd61cc: xor r10, r9
    r10 = t48;

    // 0x141fd61cf: imul r10, r9
    r10 = t49;

    // 0x141fd61d3: mov rcx, r10
    rcx = v4430;

    // 0x141fd61d6: shr rcx, 0x3c
    rcx = t50;

    // 0x141fd61da: mov r8, r10
    r8 = v4430;

    // 0x141fd61dd: shr r8, 0x20
    r8 = t51;

    // 0x141fd61e1: shr r8, cl
    r8 = t52;

    // 0x141fd61e4: xor r8, r10
    r8 = t53;

    // 0x141fd61e7: imul r8, r9
    r8 = t54;

    // 0x141fd61eb: xor r8, rdi
    r8 = t55;

    // 0x141fd61f8: mov r10, rdx
    r10 = v4290;

    // 0x141fd61fb: xor r10, r9
    r10 = t56;

    // 0x141fd61fe: imul r10, r9
    r10 = t57;

    // 0x141fd6202: mov rcx, r10
    rcx = v4488;

    // 0x141fd6205: shr rcx, 0x3c
    rcx = t58;

    // 0x141fd6209: mov r11, r10
    r11 = v4488;

    // 0x141fd620c: shr r11, 0x20
    r11 = t59;

    // 0x141fd6210: shr r11, cl
    r11 = t60;

    // 0x141fd621d: xor rcx, r8
    rcx = t61;

    // 0x141fd6220: xor r11, r10
    r11 = t62;

    // 0x141fd6223: imul r11, r9
    r11 = t63;

    // 0x141fd6227: xor r11, rdi
    r11 = t64;

    // 0x141fd6234: xor r8, r11
    r8 = t65;

    // 0x141fd6239: or r8, rcx
    r8 = t66;

    // 0x141fd623c: sete bl
    rbx = t67;

    // 0x141fd6249: xor rdx, r8
    rdx = t68;

    // 0x141fd624c: imul rdx, r8
    rdx = t69;

    // 0x141fd6250: mov rcx, rdx
    rcx = v4578;

    // 0x141fd6253: shr rcx, 0x3c
    rcx = t70;

    // 0x141fd6257: mov r9, rdx
    r9 = v4578;

    // 0x141fd625a: shr r9, 0x20
    r9 = t71;

    // 0x141fd625e: shr r9, cl
    r9 = t72;

    // 0x141fd6261: xor r9, rdx
    r9 = t73;

    // 0x141fd6264: imul r9, r8
    r9 = t74;

    // 0x141fd6268: xor r9, rdi
    r9 = t75;

    // 0x141fd627a: sete dl
    rdx = t76;

    // 0x141fd627d: mov r10, rdx
    r10 = v4642;

    // 0x141fd628a: mov r9, qword ptr [rbp - 0x40]
    r9 = v2862;

    // 0x141fd628e: mov r8, r9
    r8 = v4648;

    // 0x141fd6291: xor r8, rdi
    r8 = v4646;

    // 0x141fd6298: mov rcx, r8
    rcx = v4659;

    // 0x141fd629f: mov rdx, r8
    rdx = v4659;

    // 0x141fd62a9: and r10d, ebx
    r10 = t77;

    // 0x141fd62c4: mov r8, r9
    r8 = v4648;

    // 0x141fd62c7: mov r11, r9
    r11 = v4648;

    // 0x141fd62ca: xor r8, rdi
    r8 = v4718;

    // 0x141fd62d1: mov rcx, r8
    rcx = v4731;

    // 0x141fd62d8: mov r9, r8
    r9 = v4731;

    // 0x141fd62e9: imul rax, r10
    rax = t78;

    // 0x141fd6313: mov r9, r11
    r9 = v4722;

    // 0x141fd6316: mov r14, r11
    r14 = v4722;

    // 0x141fd6319: xor r9, r8
    r9 = v4811;

    // 0x141fd6320: mov rcx, r9
    rcx = v4824;

    // 0x141fd6327: mov r10, r9
    r10 = v4824;

    // 0x141fd6358: or rcx, rdi
    rcx = v4791;

    // 0x141fd635b: mov rdi, qword ptr [r15]
    rdi = v2710;

    // 0x141fd6362: mov rdi, qword ptr [r15 + 8]
    rdi = v2048;

    // 0x141fd636d: mov rdi, qword ptr [r15 + 0x30]
    rdi = v2050;

    // 0x141fd6380: mov rdi, qword ptr [r15 + 0xe8]
    rdi = v2051;

    // 0x141fd638e: mov rdi, qword ptr [r15 + 0xf8]
    rdi = v2053;

    // 0x141fd639c: mov rdi, qword ptr [r15 + 0x150]
    rdi = v2403;

    // 0x141fd63aa: mov rdi, qword ptr [r15 + 0x170]
    rdi = v2049;

    // 0x141fd63c2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3393;

    // 0x141fd63d4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3494;

    // 0x141fd63ed: mov r9, r14
    r9 = v4815;

    // 0x141fd63f0: xor r9, r8
    r9 = v5043;

    // 0x141fd63f7: mov rcx, r9
    rcx = v5054;

    // 0x141fd63fe: mov r10, r9
    r10 = v5054;

    // 0x141fd6408: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3747;

    // 0x141fd640c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3766;

    // 0x141fd6442: mov rdi, rcx
    rdi = v5150;

    // 0x141fd6453: mov r8, r14
    r8 = v4815;

    // 0x141fd6456: xor r8, rsi
    r8 = v5170;

    // 0x141fd645d: mov rcx, r8
    rcx = v5181;

    // 0x141fd6464: mov r9, r8
    r9 = v5181;

    // 0x141fd647c: mov rcx, r9
    rcx = v5221;

    // 0x141fd647f: sub rcx, rax
    rcx = t79;

    // 0x141fd648c: add rdx, rcx
    rdx = t80;

    // 0x141fd648f: imul rdx, rdi
    rdx = v5251;

    // 0x141fd6493: add rdx, rax
    rdx = t81;

    // 0x141fd6496: mov r14, rdx
    r14 = v5263;

    // 0x141fd64a3: mov rsi, r11
    rsi = v5022;

    // 0x141fd64a6: xor rsi, rdx
    rsi = v5273;

    // 0x141fd64ad: mov rcx, rsi
    rcx = v5284;

    // 0x141fd64b4: mov rax, rsi
    rax = v5284;

    // 0x141fd64c8: mov r9, r11
    r9 = v5022;

    // 0x141fd64cb: xor r9, r8
    r9 = v5313;

    // 0x141fd64d2: mov rcx, r9
    rcx = v5324;

    // 0x141fd64d9: mov r10, r9
    r10 = v5324;

    // 0x141fd650b: mov r8, r11
    r8 = v5022;

    // 0x141fd650e: xor r8, rsi
    r8 = v5391;

    // 0x141fd6515: mov rcx, r8
    rcx = v5402;

    // 0x141fd651c: mov r9, r8
    r9 = v5402;

    // 0x141fd653d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3301;

    // 0x141fd6550: sub r15, r14
    r15 = t82;

    // 0x141fd655d: imul r15, rsi
    r15 = v5471;

    // 0x141fd6561: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3259;

    // 0x141fd6570: lea r10, [r14 + r15]
    r10 = t83;

    // 0x141fd6574: mov r8, r14
    r8 = v5271;

    // 0x141fd6585: sub r14, r10
    r14 = t84;

    // 0x141fd659f: mov rbx, r11
    rbx = v5022;

    // 0x141fd65a2: xor rbx, rsi
    rbx = v5563;

    // 0x141fd65a9: mov rcx, rbx
    rcx = v5574;

    // 0x141fd65b0: mov r12, rbx
    r12 = v5574;

    // 0x141fd65df: mov rdi, rsi
    rdi = v5637;

    // 0x141fd65f0: mov rsi, r11
    rsi = v5022;

    // 0x141fd65f3: xor rsi, rdx
    rsi = v5657;

    // 0x141fd65fa: mov rcx, rsi
    rcx = v5668;

    // 0x141fd6601: mov rbx, rsi
    rbx = v5668;

    // 0x141fd6615: sub rbx, r8
    rbx = t85;

    // 0x141fd6618: sub rbx, r15
    rbx = t86;

    // 0x141fd661b: sub rbx, r14
    rbx = v5723;

    // 0x141fd6628: add r13, rbx
    r13 = t87;

    // 0x141fd6635: mov r8, qword ptr [rbp - 0x50]
    r8 = v4953;

    // 0x141fd6639: mov rdx, r8
    rdx = v5751;

    // 0x141fd6643: mov rcx, rdx
    rcx = v5762;

    // 0x141fd664a: mov rbx, rdx
    rbx = v5762;

    // 0x141fd6660: add rcx, r10
    rcx = v5518;

    // 0x141fd666d: sub rdi, rcx
    rdi = t88;

    // 0x141fd6681: mov r12, r8
    r12 = v5751;

    // 0x141fd668b: mov rcx, r12
    rcx = v5848;

    // 0x141fd6692: mov rdx, r12
    rdx = v5848;

    // 0x141fd66bd: mov rax, r8
    rax = v5751;

    // 0x141fd66c7: mov rcx, rax
    rcx = v5915;

    // 0x141fd66ce: mov rbx, rax
    rbx = v5915;

    // 0x141fd66ec: mov rax, r8
    rax = v5751;

    // 0x141fd66f6: mov rcx, rax
    rcx = v5973;

    // 0x141fd66fd: mov r12, rax
    r12 = v5973;

    // 0x141fd672e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3313;

    // 0x141fd6735: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3280;

    // 0x141fd6743: imul rdi, rbx
    rdi = v5818;

    // 0x141fd6762: mov rcx, r8
    rcx = v6107;

    // 0x141fd6769: mov r12, r8
    r12 = v6107;

    // 0x141fd677d: mov rax, r12
    rax = v6147;

    // 0x141fd6780: sub rax, qword ptr [rbp - 0x80]
    rax = t89;

    // 0x141fd6784: sub rax, r15
    rax = t90;

    // 0x141fd6787: sub rax, r14
    rax = v6164;

    // 0x141fd678a: sub rax, r13
    rax = v6172;

    // 0x141fd678d: sub rax, rdi
    rax = t91;

    // 0x141fd679a: add rcx, rax
    rcx = t92;

    // 0x141fd679d: add r10, qword ptr [rbp - 0x58]
    r10 = t93;

    // 0x141fd67a1: add r10, qword ptr [rbp - 0x78]
    r10 = v6206;

    // 0x141fd67a5: add r10, rdi
    r10 = t94;

    // 0x141fd67b2: add r13, r10
    r13 = t95;

    // 0x141fd67b9: add r13, rcx
    r13 = v6232;

    // 0x141fd67bc: mov rcx, r9
    rcx = v6045;

    // 0x141fd67cc: mov r8, r11
    r8 = v5022;

    // 0x141fd67d2: mov rax, qword ptr [rbp - 0x90]
    rax = v4927;

    // 0x141fd67d9: sub rax, r8
    rax = v6289;

    // 0x141fd67e4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5637;

    // 0x141fd67e8: or rsi, qword ptr [rbp - 0x20]
    rsi = v5505;

    // 0x141fd67ec: or r9, rsi
    r9 = v6310;

    // 0x141fd67ef: mov r10, qword ptr [rbp - 0x10]
    r10 = v6058;

    // 0x141fd67f3: mov rcx, r10
    rcx = v6324;

    // 0x141fd67f6: or rcx, rbx
    rcx = v6326;

    // 0x141fd67f9: or rcx, r9
    rcx = v6328;

    // 0x141fd6800: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3558;

    // 0x141fd6807: sub rdi, r8
    rdi = v6346;

    // 0x141fd680e: sub rdi, r9
    rdi = v6348;

    // 0x141fd6811: sub rax, r9
    rax = v6291;

    // 0x141fd6814: imul rdi, r10
    rdi = v6358;

    // 0x141fd6818: add rdx, rdi
    rdx = v6374;

    // 0x141fd681b: sub rax, rdi
    rax = t96;

    // 0x141fd6822: add rax, rdx
    rax = v6378;

    // 0x141fd6825: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x141fd6830: mov rax, qword ptr [rbp - 0xa0]
    rax = v4940;

    // 0x141fd6837: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4992;

    // 0x141fd683e: sub rax, rdx
    rax = t97;

    // 0x141fd6841: imul rax, rcx
    rax = v6434;

    // 0x141fd6845: add rax, rdx
    rax = t98;

    // 0x141fd684c: mov r10, qword ptr [rbp - 0x40]
    r10 = v2862;

    // 0x141fd6850: mov rax, qword ptr [rbp - 0x50]
    rax = v4953;

    // 0x141fd6854: sub rax, r10
    rax = v6467;

    // 0x141fd6857: imul rax, rcx
    rax = v6469;

    // 0x141fd685b: add rax, r10
    rax = v6477;

    // 0x141fd6862: mov rdx, r11
    rdx = v5022;

    // 0x141fd6865: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4979;

    // 0x141fd686c: or rdx, r8
    rdx = v6502;

    // 0x141fd686f: lea rdi, [r11 + r8]
    rdi = v6502;

    // 0x141fd6873: mov rax, rdi
    rax = v6511;

    // 0x141fd6879: mov rdx, r11
    rdx = v5022;

    // 0x141fd6889: and rax, r14
    rax = t99;

    // 0x141fd688c: shr r8, 0x26
    r8 = t100;

    // 0x141fd6897: or r9d, r8d
    r9 = t101;

    // 0x141fd689d: adc r11d, r8d
    r11 = t102;

    // 0x141fd68a6: sbb r11d, r9d
    r11 = t103;

    // 0x141fd68a9: shl r11, 0x26
    r11 = t104;

    // 0x141fd68ad: or r11, rdi
    r11 = v6606;

    // 0x141fd68b0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4966;

    // 0x141fd68b7: sub rdx, r11
    rdx = t105;

    // 0x141fd68ba: imul rdx, rcx
    rdx = v6622;

    // 0x141fd68be: add rdx, r11
    rdx = t106;

    // 0x141fd68c8: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4798;

    // 0x141fd68cf: mov r14, qword ptr [rbp - 0x88]
    r14 = v5479;

    // 0x141fd68d6: or r11, r14
    r11 = v6655;

    // 0x141fd68d9: or r11, qword ptr [rbp - 0xb0]
    r11 = v6657;

    // 0x141fd68e0: or r11, qword ptr [rbp - 0xc0]
    r11 = v6664;

    // 0x141fd68e7: or r11, rsi
    r11 = v6671;

    // 0x141fd690a: mov rsi, r11
    rsi = v6693;

    // 0x141fd6911: add rsi, rdi
    rsi = v6689;

    // 0x141fd691c: mov rdi, r10
    rdi = v6465;

    // 0x141fd6923: add rdx, qword ptr [rbp - 0xe0]
    rdx = v4258;

    // 0x141fd692e: add rdx, r11
    rdx = v6725;

    // 0x141fd6931: add rdi, r11
    rdi = v6713;

    // 0x141fd6934: mov r11, qword ptr [rbp - 0x10]
    r11 = v6058;

    // 0x141fd6938: imul rdx, r11
    rdx = v6737;

    // 0x141fd693c: add rsi, rdx
    rsi = v6755;

    // 0x141fd693f: sub rdi, rdx
    rdi = t107;

    // 0x141fd6946: add rdi, rsi
    rdi = v6759;

    // 0x141fd6950: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5005;

    // 0x141fd6957: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5028;

    // 0x141fd695b: sub rdx, rsi
    rdx = v6798;

    // 0x141fd695e: imul rdx, rcx
    rdx = v6802;

    // 0x141fd6962: add rdx, rsi
    rdx = v6810;

    // 0x141fd697a: mov r8, qword ptr [rbp - 0x28]
    r8 = v5150;

    // 0x141fd697e: imul rcx, r8
    rcx = v6835;

    // 0x141fd698f: mov rax, qword ptr [rbp - 0x20]
    rax = v5505;

    // 0x141fd6997: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4914;

    // 0x141fd699e: add rcx, rdx
    rcx = v6867;

    // 0x141fd69bf: add rsi, rdx
    rsi = v6895;

    // 0x141fd69ea: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4689;

    // 0x141fd69f1: imul rcx, rdx
    rcx = t108;

    // 0x141fd69ff: imul rsi, rdx
    rsi = t109;

    // 0x141fd6a0d: add rdx, rsi
    rdx = t110;

    // 0x141fd6a10: imul rdx, r8
    rdx = v6971;

    // 0x141fd6a14: sub rsi, rdx
    rsi = t111;

    // 0x141fd6a21: add rdi, rsi
    rdi = t112;

    // 0x141fd6a24: imul rdi, r14
    rdi = v6993;

    // 0x141fd6a28: sub rsi, rdi
    rsi = t113;

    // 0x141fd6a35: add r8, rsi
    r8 = t114;

    // 0x141fd6a3c: sub rsi, r8
    rsi = v7005;

    // 0x141fd6a49: add r9, rsi
    r9 = t115;

    // 0x141fd6a51: sub rsi, r9
    rsi = v7027;

    // 0x141fd6a5e: add r10, rsi
    r10 = t116;

    // 0x141fd6a61: imul r10, r11
    r10 = v7059;

    // 0x141fd6a65: sub rsi, r10
    rsi = t117;

    // 0x141fd6a72: add r11, rsi
    r11 = t118;

    // 0x141fd6a79: add rcx, qword ptr [rbp - 0x70]
    rcx = t119;

    // 0x141fd6a7d: add rcx, rdx
    rcx = t120;

    // 0x141fd6a80: add rcx, rdi
    rcx = t121;

    // 0x141fd6a83: add rcx, r8
    rcx = v7109;

    // 0x141fd6a86: add rcx, r9
    rcx = v7117;

    // 0x141fd6a89: add rcx, r10
    rcx = t122;

    // 0x141fd6a8c: add rcx, r11
    rcx = v7133;

    // 0x141fd6a99: add rdx, rcx
    rdx = t123;

    // 0x141fd6a9c: add rdx, r13
    rdx = t124;

    // 0x141fd6a9f: mov r12, r15
    r12 = v6406;

    // 0x141fd6aa9: pop rbp
    rbp = v2057;

    // 0x14047e4e1: mov rsp, r12
    rsp = v7167;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6398;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6446;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6481;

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
    r9 = v6634;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6779;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6814;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047e4f1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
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
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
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

    // 0x140493ed1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14175363c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14175364d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fd5cdc: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fd5ce7: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141fd5cf3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x141fd5d50: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd5de6: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2862;

    // 0x141fd5e8a: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1425eb30c25c7656;

    // 0x141fd5ea0: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xaf89310c45cacefe;

    // 0x141fd5eb4: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xaf89310c45cacefd;

    // 0x141fd5ebd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141fd5ee2: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3280;

    // 0x141fd5ef0: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3393;

    // 0x141fd5f14: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3259;

    // 0x141fd5f37: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3494;

    // 0x141fd5f70: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t209;
    *(uint8_t*)0x7fff001fed4e = t210;
    *(uint8_t*)0x7fff001fed4d = t211;
    *(uint8_t*)0x7fff001fed4c = t212;
    *(uint8_t*)0x7fff001fed4b = t213;
    *(uint8_t*)0x7fff001fed4a = t214;
    *(uint8_t*)0x7fff001fed49 = t215;
    *(uint64_t*)0x7fff001fed48 = v3558;

    // 0x141fd5f98: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xe5;
    *(uint8_t*)0x7fff001fedce = 0x9a;
    *(uint8_t*)0x7fff001fedcd = 0xb5;
    *(uint8_t*)0x7fff001fedcc = 0x5b;
    *(uint8_t*)0x7fff001fedcb = 0x9b;
    *(uint8_t*)0x7fff001fedca = 0xad;
    *(uint8_t*)0x7fff001fedc9 = 0x55;
    *(uint64_t*)0x7fff001fedc8 = v3313;

    // 0x141fd5fa2: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x141fd600f: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t216;
    *(uint8_t*)0x7fff001fee06 = t217;
    *(uint8_t*)0x7fff001fee05 = t218;
    *(uint8_t*)0x7fff001fee04 = t219;
    *(uint8_t*)0x7fff001fee03 = t220;
    *(uint8_t*)0x7fff001fee02 = t221;
    *(uint8_t*)0x7fff001fee01 = t222;
    *(uint64_t*)0x7fff001fee00 = v3747;

    // 0x141fd6017: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t223;
    *(uint8_t*)0x7fff001fee0e = t224;
    *(uint8_t*)0x7fff001fee0d = t225;
    *(uint8_t*)0x7fff001fee0c = t226;
    *(uint8_t*)0x7fff001fee0b = t227;
    *(uint8_t*)0x7fff001fee0a = t228;
    *(uint8_t*)0x7fff001fee09 = t229;
    *(uint64_t*)0x7fff001fee08 = v3766;

    // 0x141fd6032: mov r14d, r9d
    *(bytes<0>*)<sym> = t230;

    // 0x141fd6035: and r14d, r11d
    *(bytes<0>*)<sym> = t231;

    // 0x141fd6061: lea r13d, [rsi + r9]
    *(bytes<0>*)<sym> = t230;

    // 0x141fd607b: and ebx, r11d
    *(bytes<0>*)<sym> = t232;

    // 0x141fd607e: and r13d, r11d
    *(bytes<0>*)<sym> = t232;

    // 0x141fd608f: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t233;

    // 0x141fd6093: and r8d, r11d
    *(bytes<0>*)<sym> = t234;

    // 0x141fd6099: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd60a3: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd60af: and ebx, r11d
    *(bytes<0>*)<sym> = t235;

    // 0x141fd60ba: and r10d, r11d
    *(bytes<0>*)<sym> = t235;

    // 0x141fd60e6: cmp r8d, ebx
    *(bytes<0>*)<sym> = t236;

    // 0x141fd60f3: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd60ff: or r8d, r9d
    *(bytes<0>*)<sym> = t237;

    // 0x141fd6104: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd6111: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd6121: add edx, r11d
    *(bytes<0>*)<sym> = t238;

    // 0x141fd6124: add edx, r8d
    *(bytes<0>*)<sym> = t239;

    // 0x141fd613d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t240;
    *(uint8_t*)0x7fff001fed56 = t241;
    *(uint8_t*)0x7fff001fed55 = t242;
    *(uint8_t*)0x7fff001fed54 = t243;
    *(uint8_t*)0x7fff001fed53 = t244;
    *(uint8_t*)0x7fff001fed52 = t245;
    *(uint8_t*)0x7fff001fed51 = t246;
    *(uint64_t*)0x7fff001fed50 = v4258;

    // 0x141fd6277: cmp r9, rcx
    *(bytes<0>*)<sym> = t247;

    // 0x141fd62a9: and r10d, ebx
    *(bytes<0>*)<sym> = t248;

    // 0x141fd62ac: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t249;
    *(uint8_t*)0x7fff001fed5e = t250;
    *(uint8_t*)0x7fff001fed5d = t251;
    *(uint8_t*)0x7fff001fed5c = t252;
    *(uint8_t*)0x7fff001fed5b = t253;
    *(uint8_t*)0x7fff001fed5a = t254;
    *(uint8_t*)0x7fff001fed59 = t255;
    *(uint64_t*)0x7fff001fed58 = v4689;

    // 0x141fd6302: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4798;

    // 0x141fd634f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4887;

    // 0x141fd635e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x29;
    *(uint8_t*)0x7fff001fedde = 0x7f;
    *(uint8_t*)0x7fff001feddd = 0x50;
    *(uint8_t*)0x7fff001feddc = 0x22;
    *(uint8_t*)0x7fff001feddb = 0x52;
    *(uint8_t*)0x7fff001fedda = 0x21;
    *(uint8_t*)0x7fff001fedd9 = 0x91;
    *(uint64_t*)0x7fff001fedd8 = v4914;

    // 0x141fd6366: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t256;
    *(uint8_t*)0x7fff001feda6 = t257;
    *(uint8_t*)0x7fff001feda5 = t258;
    *(uint8_t*)0x7fff001feda4 = t259;
    *(uint8_t*)0x7fff001feda3 = t260;
    *(uint8_t*)0x7fff001feda2 = t261;
    *(uint8_t*)0x7fff001feda1 = t262;
    *(uint64_t*)0x7fff001feda0 = v4927;

    // 0x141fd6371: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t263;
    *(uint8_t*)0x7fff001fed96 = t264;
    *(uint8_t*)0x7fff001fed95 = t265;
    *(uint8_t*)0x7fff001fed94 = t266;
    *(uint8_t*)0x7fff001fed93 = t267;
    *(uint8_t*)0x7fff001fed92 = t268;
    *(uint8_t*)0x7fff001fed91 = t269;
    *(uint64_t*)0x7fff001fed90 = v4940;

    // 0x141fd637c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v4953;

    // 0x141fd6387: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t270;
    *(uint8_t*)0x7fff001fed7e = t271;
    *(uint8_t*)0x7fff001fed7d = t272;
    *(uint8_t*)0x7fff001fed7c = t273;
    *(uint8_t*)0x7fff001fed7b = t274;
    *(uint8_t*)0x7fff001fed7a = t275;
    *(uint8_t*)0x7fff001fed79 = t276;
    *(uint64_t*)0x7fff001fed78 = v4966;

    // 0x141fd6395: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t277;
    *(uint8_t*)0x7fff001fed8e = t278;
    *(uint8_t*)0x7fff001fed8d = t279;
    *(uint8_t*)0x7fff001fed8c = t280;
    *(uint8_t*)0x7fff001fed8b = t281;
    *(uint8_t*)0x7fff001fed8a = t282;
    *(uint8_t*)0x7fff001fed89 = t283;
    *(uint64_t*)0x7fff001fed88 = v4979;

    // 0x141fd63a3: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t284;
    *(uint8_t*)0x7fff001fed9e = t285;
    *(uint8_t*)0x7fff001fed9d = t286;
    *(uint8_t*)0x7fff001fed9c = t287;
    *(uint8_t*)0x7fff001fed9b = t288;
    *(uint8_t*)0x7fff001fed9a = t289;
    *(uint8_t*)0x7fff001fed99 = t290;
    *(uint64_t*)0x7fff001fed98 = v4992;

    // 0x141fd63b1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t291;
    *(uint8_t*)0x7fff001fed66 = t292;
    *(uint8_t*)0x7fff001fed65 = t293;
    *(uint8_t*)0x7fff001fed64 = t294;
    *(uint8_t*)0x7fff001fed63 = t295;
    *(uint8_t*)0x7fff001fed62 = t296;
    *(uint8_t*)0x7fff001fed61 = t297;
    *(uint64_t*)0x7fff001fed60 = v5005;

    // 0x141fd63dc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5028;

    // 0x141fd6410: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = t298;
    *(uint8_t*)0x7fff001ff00e = t299;
    *(uint8_t*)0x7fff001ff00d = t300;
    *(uint8_t*)0x7fff001ff00c = t301;
    *(uint8_t*)0x7fff001ff00b = t302;
    *(uint8_t*)0x7fff001ff00a = t303;
    *(uint8_t*)0x7fff001ff009 = t304;
    *(uint64_t*)0x7fff001ff008 = v4332;

    // 0x141fd642a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd6431: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5133;

    // 0x141fd6445: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5150;

    // 0x141fd6478: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x66;
    *(uint8_t*)0x7fff001fee06 = 0x55;
    *(uint8_t*)0x7fff001fee05 = 0x78;
    *(uint8_t*)0x7fff001fee04 = 0x59;
    *(uint8_t*)0x7fff001fee03 = 0xee;
    *(uint8_t*)0x7fff001fee02 = 0x8d;
    *(uint8_t*)0x7fff001fee01 = 0x57;
    *(uint64_t*)0x7fff001fee00 = v5221;

    // 0x141fd6556: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5479;

    // 0x141fd656c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5505;

    // 0x141fd6577: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t305;
    *(uint8_t*)0x7fff001fedb6 = t306;
    *(uint8_t*)0x7fff001fedb5 = t307;
    *(uint8_t*)0x7fff001fedb4 = t308;
    *(uint8_t*)0x7fff001fedb3 = t309;
    *(uint8_t*)0x7fff001fedb2 = t310;
    *(uint8_t*)0x7fff001fedb1 = t311;
    *(uint64_t*)0x7fff001fedb0 = v5271;

    // 0x141fd65ce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfdeeec4add54e235;

    // 0x141fd65e2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5637;

    // 0x141fd665c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5795;

    // 0x141fd673f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6058;

    // 0x141fd6829: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t312;
    *(uint8_t*)0x7fff001fee46 = t313;
    *(uint8_t*)0x7fff001fee45 = t314;
    *(uint8_t*)0x7fff001fee44 = t315;
    *(uint8_t*)0x7fff001fee43 = t316;
    *(uint8_t*)0x7fff001fee42 = t317;
    *(uint8_t*)0x7fff001fee41 = t318;
    *(uint64_t*)0x7fff001fee40 = v6244;

    // 0x141fd682c: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v6398;

    // 0x141fd6848: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
    *(uint64_t*)0x7fff001fee70 = v6446;

    // 0x141fd685e: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6481;

    // 0x141fd6897: or r9d, r8d
    *(bytes<0>*)<sym> = t333;

    // 0x141fd689a: cmp rax, rdx
    *(bytes<0>*)<sym> = v6534;

    // 0x141fd689d: adc r11d, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x141fd68a3: cmp rax, rdi
    *(bytes<0>*)<sym> = v6534;

    // 0x141fd68a6: sbb r11d, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x141fd68c1: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v6634;

    // 0x141fd6949: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t343;
    *(uint8_t*)0x7fff001fef36 = t344;
    *(uint8_t*)0x7fff001fef35 = t345;
    *(uint8_t*)0x7fff001fef34 = t346;
    *(uint8_t*)0x7fff001fef33 = t347;
    *(uint8_t*)0x7fff001fef32 = t348;
    *(uint8_t*)0x7fff001fef31 = t349;
    *(uint64_t*)0x7fff001fef30 = v6779;

    // 0x141fd6965: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
    *(uint64_t*)0x7fff001fefb0 = v6814;

    // 0x141fd69c2: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xde;
    *(uint8_t*)0x7fff001fefdd = 0x6b;
    *(uint8_t*)0x7fff001fefdc = 0xb6;
    *(uint8_t*)0x7fff001fefdb = 0xcf;
    *(uint8_t*)0x7fff001fefda = 0x45;
    *(uint8_t*)0x7fff001fefd9 = 0x55;
    *(uint64_t*)0x7fff001fefd8 = v6907;

    // 0x141fd69d9: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0xf8;
    *(uint8_t*)0x7fff001fefe5 = 0xb;
    *(uint8_t*)0x7fff001fefe4 = 0xfe;
    *(uint8_t*)0x7fff001fefe3 = 0x3e;
    *(uint8_t*)0x7fff001fefe2 = 0x10;
    *(uint8_t*)0x7fff001fefe1 = 0x4b;
    *(uint64_t*)0x7fff001fefe0 = v6936;

    // 0x14047e4e4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14047e4e9;

    // 0x14047e4f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x14047e4f5;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;
```
