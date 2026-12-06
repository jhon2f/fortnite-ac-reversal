# Devirtualized pseudocode — chain driver_14049a144

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a144` |
| seed | `0x89f709c1723d7f82` |
| insns_emulated | `3297` |
| expected_insns | `427` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x788e166be74333ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 448 |
| raw mem_writes | 6395 |
| stmts after lifting | 1365 |
| constant-only writes before fold | 738 |
| constant-only writes after fold  | 738 |
| byte-stores coalesced | 77 |
| stmts killed by DCE | 285 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x49acc8f2623457d0
   rcx = 0xe7529301df517013
   rdx = 0x788e166be7431e10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x788e166be74333cc
```

## CSE common sub-expressions

```
    t1 = (v2933 + v2925)
    t2 = (v2925 + v2051)
    t3 = zext<?>(v3029)
    t4 = (v3356 ^ v3352)
    t5 = (v3358 * v3352)
    t6 = (v3369 >> 0x3c)
    t7 = (v3378 >> 0x20)
    t8 = (v3380 >> (zext<64>(extract<7:0>(v3371)) & 0x3f))
    t9 = (v3396 ^ v3394)
   t10 = (v3398 * v3394)
   t11 = (v3409 >> 0x3c)
   t12 = (v3418 >> 0x20)
   t13 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t14 = (v3387 ^ v3365)
   t15 = (v3434 * v3352)
   t16 = (v3427 ^ v3405)
   t17 = (v3445 * v3394)
   t18 = (v3458 ^ v3456)
   t19 = (v3460 * v3456)
   t20 = (v3471 >> 0x3c)
   t21 = (v3480 >> 0x20)
   t22 = (v3482 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
   t23 = (v3489 ^ v3467)
   t24 = (v3496 * v3456)
   t25 = (v3503 ^ v3441)
   t26 = (v3516 ^ v3514)
   t27 = (v3518 * v3514)
   t28 = (v3529 >> 0x3c)
   t29 = (v3538 >> 0x20)
   t30 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t31 = (v3554 ^ v3507)
   t32 = (v3547 ^ v3525)
   t33 = (v3563 * v3514)
   t34 = (v3570 ^ v3441)
   t35 = (v3581 ^ v3574)
   t36 = (v3452 ^ v3441)
   t37 = (v3608 + v3590)
   t38 = (v3583 | v3556)
   t39 = concat(0x0, ((v3630 == 1) ? 0x1 : 0x0))
   t40 = (v3354 ^ v3634)
   t41 = (v3636 * v3634)
   t42 = (v3647 >> 0x3c)
   t43 = (v3656 >> 0x20)
   t44 = (v3658 >> (zext<64>(extract<7:0>(v3649)) & 0x3f))
   t45 = (v3665 ^ v3643)
   t46 = (v3672 * v3634)
   t47 = (v3679 ^ v3441)
   t48 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3749)
   t50 = (v3610 * v3750)
   t51 = (v3917 - v3902)
   t52 = (v4108 - v3902)
   t53 = (v4115 - v3940)
   t54 = (v4131 + v4123)
   t55 = (v3902 + v2792)
   t56 = (v4141 + v3940)
   t57 = (v4157 + v4149)
   t58 = zext<?>(v4198)
   t59 = zext<?>(v4201)
   t60 = (v4202 + v4202)
   t61 = (v4217 + v4196)
   t62 = (v4227 - v4209)
   t63 = (v4239 & v4237)
   t64 = (v4229 & v4237)
   t65 = (v4255 - v4188)
   t66 = (v4257 + v4265)
   t67 = (v4275 * v4267)
   t68 = (v4281 >> 0x21)
   t69 = (v4196 >> 0x20)
   t70 = zext<?>(v4297)
   t71 = (v4219 >> 0x1)
   t72 = concat(0x0, (((~(v4321) & ~(v4325)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4329)
   t74 = zext<?>(v4345)
   t75 = zext<?>(v4354)
   t76 = zext<?>(v4363)
   t77 = (v4364 << 0x21)
   t78 = (v4248 - v4188)
   t79 = (v4379 + v4372)
   t80 = (v4387 - v4277)
   t81 = (v4395 + v4265)
   t82 = (v4267 - v4277)
   t83 = (v4277 + v4188)
   t84 = (v4411 - v4429)
   t85 = (v4419 + v4429)
   t86 = (v4449 + v4441)
   t87 = (v4502 - v4504)
   t88 = (v4514 - v4495)
   t89 = (v4516 + v4524)
   t90 = (v4534 * v3750)
   t91 = (v4542 * v3750)
   t92 = (v4548 * v3750)
   t93 = (v3750 | v4427)
   t94 = (v4506 * v4561)
   t95 = (v4568 + v4504)
   t96 = (v4591 * v4561)
   t97 = (v4593 + v4597)
   t98 = (v4561 * v2954)
   t99 = (v4618 + v4597)
  t100 = (v4641 - v4538)
  t101 = (v4643 - v4495)
  t102 = (v4651 + v4524)
  t103 = (v4536 - v4538)
  t104 = (v4538 + v4495)
  t105 = (v4667 - v4683)
  t106 = (v4675 + v4683)
  t107 = (v4703 + v4695)
  t108 = (v4738 + v3590)
  t109 = (v4765 + v4550)
  t110 = (v4550 - v4775)
  t111 = (v4787 + v4779)
  t112 = (v4544 + v3001)
  t113 = (v4801 + v4775)
  t114 = (v4817 + v4171)
  t115 = (v4833 + v4825)
  t116 = (v4983 * v4981)
  t117 = (v4989 >> 0x20)
  t118 = (v4998 >> 0x3c)
  t119 = (v4991 >> (zext<64>(extract<7:0>(v5000)) & 0x3f))
  t120 = (v5007 ^ v4985)
  t121 = (v5014 * v4981)
  t122 = (v5021 ^ v4979)
  t123 = concat(extract<63:8>(v4919), vip_ctx_208)
  t124 = (v5036 * v5025)
  t125 = (v5042 ^ v4979)
  t126 = (v5044 ^ v5038)
  t127 = (v5058 * v5025)
  t128 = (v5064 - v5060)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v2805)
  t214 = extract<55:48>(v2805)
  t215 = extract<47:40>(v2805)
  t216 = extract<39:32>(v2805)
  t217 = extract<31:24>(v2805)
  t218 = extract<23:16>(v2805)
  t219 = extract<15:8>(v2805)
  t220 = extract<63:56>(v2935)
  t221 = extract<55:48>(v2935)
  t222 = extract<47:40>(v2935)
  t223 = extract<39:32>(v2935)
  t224 = extract<31:24>(v2935)
  t225 = extract<23:16>(v2935)
  t226 = extract<15:8>(v2935)
  t227 = extract<63:56>(v2954)
  t228 = extract<55:48>(v2954)
  t229 = extract<47:40>(v2954)
  t230 = extract<39:32>(v2954)
  t231 = extract<31:24>(v2954)
  t232 = extract<23:16>(v2954)
  t233 = extract<15:8>(v2954)
  t234 = extract<63:56>(v2973)
  t235 = extract<55:48>(v2973)
  t236 = extract<47:40>(v2973)
  t237 = extract<39:32>(v2973)
  t238 = extract<31:24>(v2973)
  t239 = extract<23:16>(v2973)
  t240 = extract<15:8>(v2973)
  t241 = extract<63:56>(v2988)
  t242 = extract<55:48>(v2988)
  t243 = extract<47:40>(v2988)
  t244 = extract<39:32>(v2988)
  t245 = extract<31:24>(v2988)
  t246 = extract<23:16>(v2988)
  t247 = extract<15:8>(v2988)
  t248 = extract<63:56>(v3016)
  t249 = extract<55:48>(v3016)
  t250 = extract<47:40>(v3016)
  t251 = extract<39:32>(v3016)
  t252 = extract<31:24>(v3016)
  t253 = extract<23:16>(v3016)
  t254 = extract<15:8>(v3016)
  t255 = extract<31:0>(v2057)
  t256 = extract<63:56>(v3032)
  t257 = extract<55:48>(v3032)
  t258 = extract<47:40>(v3032)
  t259 = extract<39:32>(v3032)
  t260 = extract<31:24>(v3032)
  t261 = extract<23:16>(v3032)
  t262 = extract<15:8>(v3032)
  t263 = extract<63:56>(v3590)
  t264 = extract<55:48>(v3590)
  t265 = extract<47:40>(v3590)
  t266 = extract<39:32>(v3590)
  t267 = extract<31:24>(v3590)
  t268 = extract<23:16>(v3590)
  t269 = extract<15:8>(v3590)
  t270 = (v3683 - v3690)
  t271 = (extract<31:0>(v3707) & extract<31:0>(v3632))
  t272 = extract<31:0>(v4196)
  t273 = (v4198 & 0x85ed37c2)
  t274 = (extract<31:0>(v4290) & 0x4eb7021c)
  t275 = (v4248 - v4241)
  t276 = (extract<31:0>(v4327) | v4297)
  t277 = (extract<31:0>(v4305) - 0x42f69be1)
  t278 = (extract<31:0>(v4283) + zext<?>(v4339))
  t279 = (v4345 - v4329)
  t280 = (v4354 + 0x675b810e)
  t281 = extract<63:56>(v4171)
  t282 = extract<55:48>(v4171)
  t283 = extract<47:40>(v4171)
  t284 = extract<39:32>(v4171)
  t285 = extract<31:24>(v4171)
  t286 = extract<23:16>(v4171)
  t287 = extract<15:8>(v4171)
  t288 = extract<63:56>(v4463)
  t289 = extract<55:48>(v4463)
  t290 = extract<47:40>(v4463)
  t291 = extract<39:32>(v4463)
  t292 = extract<31:24>(v4463)
  t293 = extract<23:16>(v4463)
  t294 = extract<15:8>(v4463)
  t295 = extract<63:56>(v4572)
  t296 = extract<55:48>(v4572)
  t297 = extract<47:40>(v4572)
  t298 = extract<39:32>(v4572)
  t299 = extract<31:24>(v4572)
  t300 = extract<23:16>(v4572)
  t301 = extract<15:8>(v4572)
  t302 = extract<63:56>(v4599)
  t303 = extract<55:48>(v4599)
  t304 = extract<47:40>(v4599)
  t305 = extract<39:32>(v4599)
  t306 = extract<31:24>(v4599)
  t307 = extract<23:16>(v4599)
  t308 = extract<15:8>(v4599)
  t309 = extract<63:56>(v4622)
  t310 = extract<55:48>(v4622)
  t311 = extract<47:40>(v4622)
  t312 = extract<39:32>(v4622)
  t313 = extract<31:24>(v4622)
  t314 = extract<23:16>(v4622)
  t315 = extract<15:8>(v4622)
  t316 = extract<63:56>(v4717)
  t317 = extract<55:48>(v4717)
  t318 = extract<47:40>(v4717)
  t319 = extract<39:32>(v4717)
  t320 = extract<31:24>(v4717)
  t321 = extract<23:16>(v4717)
  t322 = extract<15:8>(v4717)
  t323 = extract<63:56>(v4746)
  t324 = extract<55:48>(v4746)
  t325 = extract<47:40>(v4746)
  t326 = extract<39:32>(v4746)
  t327 = extract<31:24>(v4746)
  t328 = extract<23:16>(v4746)
  t329 = extract<15:8>(v4746)
  t330 = extract<63:56>(v4889)
  t331 = extract<55:48>(v4889)
  t332 = extract<47:40>(v4889)
  t333 = extract<39:32>(v4889)
  t334 = extract<31:24>(v4889)
  t335 = extract<23:16>(v4889)
  t336 = extract<15:8>(v4889)
  t337 = extract<63:56>(v4919)
  t338 = extract<55:48>(v4919)
  t339 = extract<47:40>(v4919)
  t340 = extract<39:32>(v4919)
  t341 = extract<31:24>(v4919)
  t342 = extract<23:16>(v4919)
  t343 = extract<15:8>(v4919)
  t344 = extract<7:0>(v5060)
  t345 = (0x2 * extract<7:0>(v5060))
  t346 = (0x3 * extract<7:0>(v5060))
  t347 = (0x4 * extract<7:0>(v5060))
  t348 = (0x5 * extract<7:0>(v5060))
  t349 = (0x6 * extract<7:0>(v5060))
  t350 = (0x7 * extract<7:0>(v5060))
  t351 = (0x8 * extract<7:0>(v5060))
  t352 = (0x9 * extract<7:0>(v5060))
  t353 = (0xa * extract<7:0>(v5060))
  t354 = (0xb * extract<7:0>(v5060))
  t355 = (0xc * extract<7:0>(v5060))
  t356 = (0xd * extract<7:0>(v5060))
  t357 = (0xe * extract<7:0>(v5060))
  t358 = (0xf * extract<7:0>(v5060))
  t359 = (0x10 * extract<7:0>(v5060))
  t360 = (0x11 * extract<7:0>(v5060))
  t361 = (0x12 * extract<7:0>(v5060))
  t362 = (0x13 * extract<7:0>(v5060))
  t363 = (0x14 * extract<7:0>(v5060))
  t364 = (0x15 * extract<7:0>(v5060))
  t365 = (0x16 * extract<7:0>(v5060))
  t366 = (0x17 * extract<7:0>(v5060))
  t367 = (0x18 * extract<7:0>(v5060))
  t368 = (0x19 * extract<7:0>(v5060))
  t369 = (0x1a * extract<7:0>(v5060))
  t370 = (0x1b * extract<7:0>(v5060))
  t371 = (0x1c * extract<7:0>(v5060))
  t372 = (0x1d * extract<7:0>(v5060))
  t373 = (0x1e * extract<7:0>(v5060))
  t374 = (0x1f * extract<7:0>(v5060))
  t375 = (0x20 * extract<7:0>(v5060))
  t376 = (0x21 * extract<7:0>(v5060))
  t377 = (0x22 * extract<7:0>(v5060))
  t378 = (0x23 * extract<7:0>(v5060))
  t379 = (0x24 * extract<7:0>(v5060))
  t380 = (0x25 * extract<7:0>(v5060))
  t381 = (0x26 * extract<7:0>(v5060))
  t382 = (0x27 * extract<7:0>(v5060))
  t383 = (0x28 * extract<7:0>(v5060))
  t384 = (0x29 * extract<7:0>(v5060))
  t385 = (0x2a * extract<7:0>(v5060))
  t386 = (0x2b * extract<7:0>(v5060))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423d422f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413b032a: mov rbp, rsp
    rbp = v2770;

    // 0x1413b0334: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413b033c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413b0345: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1413b034d: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1413b037b: mov rcx, r15
    rcx = v2850;

    // 0x1413b0381: mov rsi, rcx
    rsi = v2854;

    // 0x1413b0394: imul rdi, rax
    rdi = v2874;

    // 0x1413b03b8: mov r8, rdi
    r8 = v2913;

    // 0x1413b03c8: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1413b03cd: add rsi, rdi
    rsi = t1;

    // 0x1413b03d4: add rdi, qword ptr [r12 + 0xe8]
    rdi = t2;

    // 0x1413b03e0: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1413b03ee: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1413b03fa: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1413b0406: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1413b040e: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1413b041a: mov esi, dword ptr [r12 + 0x120]
    rsi = t3;

    // 0x1413b0422: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1413b044d: mov r9, rcx
    r9 = v2854;

    // 0x1413b0460: imul r10, rax
    r10 = v3090;

    // 0x1413b0495: imul rsi, rax
    rsi = v3146;

    // 0x1413b04db: imul rdx, rax
    rdx = v3226;

    // 0x1413b04ec: imul r15, rax
    r15 = v3265;

    // 0x1413b04f0: mov rdx, rax
    rdx = v2848;

    // 0x1413b04f7: mov rax, qword ptr [r15 + r11]
    rax = v2921;

    // 0x1413b0508: mov r14, rbx
    r14 = v2820;

    // 0x1413b0522: imul r15, rdx
    r15 = v3332;

    // 0x1413b0533: mov r8, qword ptr [rbp - 8]
    r8 = v2988;

    // 0x1413b0537: mov rsi, r8
    rsi = v3354;

    // 0x1413b053a: xor rsi, rdx
    rsi = t4;

    // 0x1413b053d: imul rsi, rdx
    rsi = t5;

    // 0x1413b0541: mov rcx, rsi
    rcx = v3365;

    // 0x1413b0544: shr rcx, 0x3c
    rcx = t6;

    // 0x1413b0548: mov rax, rsi
    rax = v3365;

    // 0x1413b054b: shr rax, 0x20
    rax = t7;

    // 0x1413b054f: shr rax, cl
    rax = t8;

    // 0x1413b055c: mov rbx, r8
    rbx = v3354;

    // 0x1413b055f: xor rbx, r11
    rbx = t9;

    // 0x1413b0562: imul rbx, r11
    rbx = t10;

    // 0x1413b0566: mov rcx, rbx
    rcx = v3405;

    // 0x1413b0569: shr rcx, 0x3c
    rcx = t11;

    // 0x1413b056d: mov rdi, rbx
    rdi = v3405;

    // 0x1413b0570: shr rdi, 0x20
    rdi = t12;

    // 0x1413b0574: shr rdi, cl
    rdi = t13;

    // 0x1413b0577: xor rax, rsi
    rax = t14;

    // 0x1413b057a: imul rax, rdx
    rax = t15;

    // 0x1413b057e: xor rdi, rbx
    rdi = t16;

    // 0x1413b0581: imul rdi, r11
    rdi = t17;

    // 0x1413b058f: mov r11, r8
    r11 = v3354;

    // 0x1413b0592: xor r11, rsi
    r11 = t18;

    // 0x1413b0595: imul r11, rsi
    r11 = t19;

    // 0x1413b0599: mov rcx, r11
    rcx = v3467;

    // 0x1413b059c: shr rcx, 0x3c
    rcx = t20;

    // 0x1413b05a0: mov rdx, r11
    rdx = v3467;

    // 0x1413b05a3: shr rdx, 0x20
    rdx = t21;

    // 0x1413b05a7: shr rdx, cl
    rdx = t22;

    // 0x1413b05aa: xor rdx, r11
    rdx = t23;

    // 0x1413b05ad: imul rdx, rsi
    rdx = t24;

    // 0x1413b05b1: xor rdx, rax
    rdx = t25;

    // 0x1413b05be: mov r11, r8
    r11 = v3354;

    // 0x1413b05c1: xor r11, rsi
    r11 = t26;

    // 0x1413b05c4: imul r11, rsi
    r11 = t27;

    // 0x1413b05c8: mov rcx, r11
    rcx = v3525;

    // 0x1413b05cb: shr rcx, 0x3c
    rcx = t28;

    // 0x1413b05cf: mov rbx, r11
    rbx = v3525;

    // 0x1413b05d2: shr rbx, 0x20
    rbx = t29;

    // 0x1413b05d6: shr rbx, cl
    rbx = t30;

    // 0x1413b05e3: xor rcx, rdx
    rcx = t31;

    // 0x1413b05e6: xor rbx, r11
    rbx = t32;

    // 0x1413b05e9: imul rbx, rsi
    rbx = t33;

    // 0x1413b05ed: xor rbx, rax
    rbx = t34;

    // 0x1413b05fa: xor r11, rbx
    r11 = t35;

    // 0x1413b05fd: xor rdi, rax
    rdi = t36;

    // 0x1413b060e: add rsi, rdi
    rsi = t37;

    // 0x1413b0613: or r11, rcx
    r11 = t38;

    // 0x1413b0616: sete dl
    rdx = t39;

    // 0x1413b0623: xor r8, r11
    r8 = t40;

    // 0x1413b0626: imul r8, r11
    r8 = t41;

    // 0x1413b062a: mov rcx, r8
    rcx = v3643;

    // 0x1413b062d: shr rcx, 0x3c
    rcx = t42;

    // 0x1413b0631: mov rbx, r8
    rbx = v3643;

    // 0x1413b0634: shr rbx, 0x20
    rbx = t43;

    // 0x1413b0638: shr rbx, cl
    rbx = t44;

    // 0x1413b063b: xor rbx, r8
    rbx = t45;

    // 0x1413b063e: imul rbx, r11
    rbx = t46;

    // 0x1413b0642: xor rbx, rax
    rbx = t47;

    // 0x1413b0655: sete r11b
    r11 = t48;

    // 0x1413b0663: mov rbx, r13
    rbx = v3014;

    // 0x1413b0666: xor rbx, r8
    rbx = v3709;

    // 0x1413b066d: mov rcx, rbx
    rcx = v3720;

    // 0x1413b0674: mov rax, rbx
    rax = v3720;

    // 0x1413b067e: and r11d, edx
    r11 = t49;

    // 0x1413b0692: mov rbx, r13
    rbx = v3014;

    // 0x1413b0695: xor rbx, r8
    rbx = v3768;

    // 0x1413b069c: mov rcx, rbx
    rcx = v3779;

    // 0x1413b06a3: mov rdx, rbx
    rdx = v3779;

    // 0x1413b06c1: mov rdi, r13
    rdi = v3014;

    // 0x1413b06c4: xor rdi, r8
    rdi = v3826;

    // 0x1413b06cb: mov rcx, rdi
    rcx = v3837;

    // 0x1413b06d2: mov rbx, rdi
    rbx = v3837;

    // 0x1413b0700: imul rsi, r11
    rsi = t50;

    // 0x1413b0704: mov r9, qword ptr [rbp - 0x28]
    r9 = v2848;

    // 0x1413b0718: sub rdx, rsi
    rdx = t51;

    // 0x1413b0723: imul rdx, r8
    rdx = v3919;

    // 0x1413b0737: mov r14, r13
    r14 = v3014;

    // 0x1413b073a: xor r14, rdi
    r14 = v3953;

    // 0x1413b0741: mov rcx, r14
    rcx = v3964;

    // 0x1413b0748: mov r8, r14
    r8 = v3964;

    // 0x1413b078b: xor r13, rdi
    r13 = v4050;

    // 0x1413b0792: mov rcx, r13
    rcx = v4059;

    // 0x1413b0799: mov r8, r13
    r8 = v4059;

    // 0x1413b07b3: sub r8, rsi
    r8 = t52;

    // 0x1413b07b6: sub r8, rdx
    r8 = t53;

    // 0x1413b07c3: add rax, r8
    rax = t54;

    // 0x1413b07c6: add rsi, qword ptr [rbp - 0x18]
    rsi = t55;

    // 0x1413b07ca: add rsi, rdx
    rsi = t56;

    // 0x1413b07d7: add r15, rsi
    r15 = t57;

    // 0x1413b07de: add r15, rax
    r15 = v4159;

    // 0x1413b07f3: mov r13, qword ptr [rbp - 8]
    r13 = v2988;

    // 0x1413b07f7: mov esi, r13d
    rsi = t58;

    // 0x1413b07fa: and esi, 0x85ed37c2
    rsi = t59;

    // 0x1413b0800: add rsi, rsi
    rsi = t60;

    // 0x1413b0808: add rdi, r13
    rdi = t61;

    // 0x1413b080b: mov rdx, rdi
    rdx = v4219;

    // 0x1413b080e: sub rdx, rsi
    rdx = t62;

    // 0x1413b081b: mov r8, rdi
    r8 = v4219;

    // 0x1413b081e: and r8, rsi
    r8 = t63;

    // 0x1413b0821: and rdx, rsi
    rdx = t64;

    // 0x1413b0824: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1413b0828: sub rcx, rax
    rcx = t65;

    // 0x1413b0835: add rcx, r10
    rcx = t66;

    // 0x1413b0838: mov rsi, r11
    rsi = v3750;

    // 0x1413b083b: imul rsi, rcx
    rsi = t67;

    // 0x1413b083f: mov rbx, r13
    rbx = v4196;

    // 0x1413b0842: shr rbx, 0x21
    rbx = t68;

    // 0x1413b0846: shr r13, 0x20
    r13 = t69;

    // 0x1413b084a: and r13d, 0x4eb7021c
    r13 = t70;

    // 0x1413b0851: shr rdi, 1
    rdi = t71;

    // 0x1413b085a: seta r14b
    r14 = t72;

    // 0x1413b085e: or r14d, r13d
    r14 = t73;

    // 0x1413b0867: adc ebx, 0
    rbx = t74;

    // 0x1413b086a: sub ebx, r14d
    rbx = t75;

    // 0x1413b086d: add ebx, 0x675b810e
    rbx = t76;

    // 0x1413b0873: shl rbx, 0x21
    rbx = t77;

    // 0x1413b0877: sub rdx, rax
    rdx = t78;

    // 0x1413b087a: add rdx, rbx
    rdx = t79;

    // 0x1413b087d: sub rdx, rsi
    rdx = t80;

    // 0x1413b0880: add rdx, r10
    rdx = t81;

    // 0x1413b0883: sub rcx, rsi
    rcx = t82;

    // 0x1413b0886: add rsi, rax
    rsi = t83;

    // 0x1413b0889: mov r13, qword ptr [rbp - 0x20]
    r13 = v3927;

    // 0x1413b088d: imul rdx, r13
    rdx = v4403;

    // 0x1413b0891: sub rcx, rdx
    rcx = t84;

    // 0x1413b0894: add rsi, rdx
    rsi = t85;

    // 0x1413b08a1: add rax, rsi
    rax = t86;

    // 0x1413b08a8: add rax, rcx
    rax = v4451;

    // 0x1413b08c2: mov r10, qword ptr [rbp - 0x60]
    r10 = v2973;

    // 0x1413b08c6: mov r14, qword ptr [rbp - 0x58]
    r14 = v3016;

    // 0x1413b08ca: sub r10, r14
    r10 = t87;

    // 0x1413b08cd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3032;

    // 0x1413b08d1: sub rsi, rax
    rsi = t88;

    // 0x1413b08de: add rsi, rdi
    rsi = t89;

    // 0x1413b08e1: mov rdx, rsi
    rdx = v4526;

    // 0x1413b08e4: mov rbx, rsi
    rbx = v4526;

    // 0x1413b08e7: imul rdx, r11
    rdx = t90;

    // 0x1413b08f5: imul rsi, r11
    rsi = t91;

    // 0x1413b0903: imul r8, r11
    r8 = t92;

    // 0x1413b0907: or r11, r13
    r11 = t93;

    // 0x1413b090a: or r11, r9
    r11 = v4554;

    // 0x1413b090d: imul r10, r11
    r10 = t94;

    // 0x1413b0911: add r10, r14
    r10 = t95;

    // 0x1413b0919: mov r14, qword ptr [rbp - 0x78]
    r14 = v2935;

    // 0x1413b091d: imul r14, r11
    r14 = t96;

    // 0x1413b0921: mov r10, qword ptr [rbp - 0x68]
    r10 = v2921;

    // 0x1413b0925: add r14, r10
    r14 = t97;

    // 0x1413b092d: imul r11, qword ptr [rbp - 0x80]
    r11 = t98;

    // 0x1413b0932: add r11, r10
    r11 = t99;

    // 0x1413b093d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2986;

    // 0x1413b0941: sub r10, rdx
    r10 = t100;

    // 0x1413b0944: sub r10, rax
    r10 = t101;

    // 0x1413b0947: add r10, rdi
    r10 = t102;

    // 0x1413b094a: sub rbx, rdx
    rbx = t103;

    // 0x1413b094d: add rdx, rax
    rdx = t104;

    // 0x1413b0950: imul r10, r13
    r10 = v4659;

    // 0x1413b0954: sub rbx, r10
    rbx = t105;

    // 0x1413b0957: add rdx, r10
    rdx = t106;

    // 0x1413b0964: add rax, rdx
    rax = t107;

    // 0x1413b096b: add rax, rbx
    rax = v4705;

    // 0x1413b0984: add rax, qword ptr [rbp - 0x38]
    rax = t108;

    // 0x1413b099a: add rax, r8
    rax = t109;

    // 0x1413b099d: imul rax, r13
    rax = v4767;

    // 0x1413b09a1: sub r8, rax
    r8 = t110;

    // 0x1413b09ae: add rdx, r8
    rdx = t111;

    // 0x1413b09b5: add rsi, qword ptr [rbp - 0x70]
    rsi = t112;

    // 0x1413b09b9: add rsi, rax
    rsi = t113;

    // 0x1413b09bc: add rsi, rdx
    rsi = v4809;

    // 0x1413b09bf: add rsi, r15
    rsi = t114;

    // 0x1413b09cc: add rax, rsi
    rax = t115;

    // 0x1413b09d6: pop rbp
    rbp = v2057;

    // 0x1403fb320: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4463;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4572;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v4599;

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
    r9 = v4622;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v4717;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v4869;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v4869;

    // 0x140016112: imul r9, r8
    r9 = t116;

    // 0x140016116: mov r10, r9
    r10 = v4985;

    // 0x140016119: shr r10, 0x20
    r10 = t117;

    // 0x14001611d: mov rcx, r9
    rcx = v4985;

    // 0x140016120: shr rcx, 0x3c
    rcx = t118;

    // 0x140016124: shr r10, cl
    r10 = t119;

    // 0x140016127: xor r10, r9
    r10 = t120;

    // 0x14001612a: imul r10, r8
    r10 = t121;

    // 0x14001612e: xor r10, rax
    r10 = t122;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t123;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t124;

    // 0x140016155: xor rcx, rax
    rcx = t125;

    // 0x140016158: xor rcx, rdx
    rcx = t126;

    // 0x140016165: imul rax, r10
    rax = t127;

    // 0x140016170: sub rdx, rax
    rdx = t128;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x14049a15b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423d4240: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423d4251: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413b0329: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413b0338: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xec;
    *(uint8_t*)0x7fff001fee1e = 0xcf;
    *(uint8_t*)0x7fff001fee1d = 0xf;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0x16;
    *(uint8_t*)0x7fff001fee1a = 0xe5;
    *(uint8_t*)0x7fff001fee19 = 0x15;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1413b0341: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t213;
    *(uint8_t*)0x7fff001fedf6 = t214;
    *(uint8_t*)0x7fff001fedf5 = t215;
    *(uint8_t*)0x7fff001fedf4 = t216;
    *(uint8_t*)0x7fff001fedf3 = t217;
    *(uint8_t*)0x7fff001fedf2 = t218;
    *(uint8_t*)0x7fff001fedf1 = t219;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1413b036e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x985f93c02b130b2;

    // 0x1413b03d0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t220;
    *(uint8_t*)0x7fff001fedbe = t221;
    *(uint8_t*)0x7fff001fedbd = t222;
    *(uint8_t*)0x7fff001fedbc = t223;
    *(uint8_t*)0x7fff001fedbb = t224;
    *(uint8_t*)0x7fff001fedba = t225;
    *(uint8_t*)0x7fff001fedb9 = t226;
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x1413b03dc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t227;
    *(uint8_t*)0x7fff001fedb6 = t228;
    *(uint8_t*)0x7fff001fedb5 = t229;
    *(uint8_t*)0x7fff001fedb4 = t230;
    *(uint8_t*)0x7fff001fedb3 = t231;
    *(uint8_t*)0x7fff001fedb2 = t232;
    *(uint8_t*)0x7fff001fedb1 = t233;
    *(uint64_t*)0x7fff001fedb0 = v2954;

    // 0x1413b03e5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t234;
    *(uint8_t*)0x7fff001fedd6 = t235;
    *(uint8_t*)0x7fff001fedd5 = t236;
    *(uint8_t*)0x7fff001fedd4 = t237;
    *(uint8_t*)0x7fff001fedd3 = t238;
    *(uint8_t*)0x7fff001fedd2 = t239;
    *(uint8_t*)0x7fff001fedd1 = t240;
    *(uint64_t*)0x7fff001fedd0 = v2973;

    // 0x1413b03f6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t241;
    *(uint8_t*)0x7fff001fee2e = t242;
    *(uint8_t*)0x7fff001fee2d = t243;
    *(uint8_t*)0x7fff001fee2c = t244;
    *(uint8_t*)0x7fff001fee2b = t245;
    *(uint8_t*)0x7fff001fee2a = t246;
    *(uint8_t*)0x7fff001fee29 = t247;
    *(uint64_t*)0x7fff001fee28 = v2988;

    // 0x1413b0402: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x1413b0416: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t248;
    *(uint8_t*)0x7fff001fedde = t249;
    *(uint8_t*)0x7fff001feddd = t250;
    *(uint8_t*)0x7fff001feddc = t251;
    *(uint8_t*)0x7fff001feddb = t252;
    *(uint8_t*)0x7fff001fedda = t253;
    *(uint8_t*)0x7fff001fedd9 = t254;
    *(uint64_t*)0x7fff001fedd8 = v3016;

    // 0x1413b041a: mov esi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t255;

    // 0x1413b042a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t256;
    *(uint8_t*)0x7fff001fede6 = t257;
    *(uint8_t*)0x7fff001fede5 = t258;
    *(uint8_t*)0x7fff001fede4 = t259;
    *(uint8_t*)0x7fff001fede3 = t260;
    *(uint8_t*)0x7fff001fede2 = t261;
    *(uint8_t*)0x7fff001fede1 = t262;
    *(uint64_t*)0x7fff001fede0 = v3032;

    // 0x1413b0438: mov qword ptr [r9 + rdx], r8
    *(uint64_t*)0x7fff001feda8 = v2921;

    // 0x1413b043c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x54;
    *(uint8_t*)0x7fff001fedce = 0xa1;
    *(uint8_t*)0x7fff001fedcd = 0x46;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0xd2;
    *(uint8_t*)0x7fff001fedca = 0xad;
    *(uint8_t*)0x7fff001fedc9 = 0x95;
    *(uint64_t*)0x7fff001fedc8 = v2921;

    // 0x1413b0474: mov dword ptr [r9 + rdx], esi
    *(uint8_t*)0x7fff001fedab = t189;
    *(uint8_t*)0x7fff001fedaa = t190;
    *(uint8_t*)0x7fff001feda9 = t191;
    *(uint32_t*)0x7fff001feda8 = v3029;

    // 0x1413b0499: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1413b04ad: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0xa1;
    *(uint8_t*)0x7fff001fedad = 0x46;
    *(uint8_t*)0x7fff001fedac = 0x2b;
    *(uint8_t*)0x7fff001fedab = 0xd2;
    *(uint8_t*)0x7fff001fedaa = 0xad;
    *(uint8_t*)0x7fff001feda9 = 0x95;
    *(uint64_t*)0x7fff001feda8 = v2921;

    // 0x1413b04e5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v2986;

    // 0x1413b04f3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x1413b050b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x96;
    *(uint8_t*)0x7fff001fee26 = 0x31;
    *(uint8_t*)0x7fff001fee25 = 0xc7;
    *(uint8_t*)0x7fff001fee24 = 0x74;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0xdb;
    *(uint8_t*)0x7fff001fee21 = 0x82;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x1413b0600: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t263;
    *(uint8_t*)0x7fff001fedfe = t264;
    *(uint8_t*)0x7fff001fedfd = t265;
    *(uint8_t*)0x7fff001fedfc = t266;
    *(uint8_t*)0x7fff001fedfb = t267;
    *(uint8_t*)0x7fff001fedfa = t268;
    *(uint8_t*)0x7fff001fedf9 = t269;
    *(uint64_t*)0x7fff001fedf8 = v3590;

    // 0x1413b0652: cmp rbx, rax
    *(bytes<0>*)<sym> = t270;

    // 0x1413b067e: and r11d, edx
    *(bytes<0>*)<sym> = t271;

    // 0x1413b071f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3927;

    // 0x1413b075c: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3344;

    // 0x1413b077a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc6599046492a6a70;

    // 0x1413b07f7: mov esi, r13d
    *(bytes<0>*)<sym> = t272;

    // 0x1413b07fa: and esi, 0x85ed37c2
    *(bytes<0>*)<sym> = t273;

    // 0x1413b084a: and r13d, 0x4eb7021c
    *(bytes<0>*)<sym> = t274;

    // 0x1413b0857: cmp rdx, r8
    *(bytes<0>*)<sym> = t275;

    // 0x1413b085e: or r14d, r13d
    *(bytes<0>*)<sym> = t276;

    // 0x1413b0861: cmp edi, 0x42f69be1
    *(bytes<0>*)<sym> = t277;

    // 0x1413b0867: adc ebx, 0
    *(bytes<0>*)<sym> = t278;

    // 0x1413b086a: sub ebx, r14d
    *(bytes<0>*)<sym> = t279;

    // 0x1413b086d: add ebx, 0x675b810e
    *(bytes<0>*)<sym> = t280;

    // 0x1413b08ab: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t281;
    *(uint8_t*)0x7fff001fee46 = t282;
    *(uint8_t*)0x7fff001fee45 = t283;
    *(uint8_t*)0x7fff001fee44 = t284;
    *(uint8_t*)0x7fff001fee43 = t285;
    *(uint8_t*)0x7fff001fee42 = t286;
    *(uint8_t*)0x7fff001fee41 = t287;
    *(uint64_t*)0x7fff001fee40 = v4171;

    // 0x1413b08af: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
    *(uint64_t*)0x7fff001fee48 = v4463;

    // 0x1413b0914: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
    *(uint64_t*)0x7fff001fee70 = v4572;

    // 0x1413b0928: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
    *(uint64_t*)0x7fff001fee90 = v4599;

    // 0x1413b0935: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v4622;

    // 0x1413b096e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
    *(uint64_t*)0x7fff001fefb0 = v4717;

    // 0x1413b0988: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t323;
    *(uint8_t*)0x7fff001fefde = t324;
    *(uint8_t*)0x7fff001fefdd = t325;
    *(uint8_t*)0x7fff001fefdc = t326;
    *(uint8_t*)0x7fff001fefdb = t327;
    *(uint8_t*)0x7fff001fefda = t328;
    *(uint8_t*)0x7fff001fefd9 = t329;
    *(uint64_t*)0x7fff001fefd8 = v4746;

    // 0x1403fb323: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403fb328;

    // 0x1403fb330: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1403fb334;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t330;
    *(uint8_t*)0x7fff001feff6 = t331;
    *(uint8_t*)0x7fff001feff5 = t332;
    *(uint8_t*)0x7fff001feff4 = t333;
    *(uint8_t*)0x7fff001feff3 = t334;
    *(uint8_t*)0x7fff001feff2 = t335;
    *(uint8_t*)0x7fff001feff1 = t336;
    *(uint64_t*)0x7fff001feff0 = v4889;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t337;
    *(uint8_t*)0x7fff001fefee = t338;
    *(uint8_t*)0x7fff001fefed = t339;
    *(uint8_t*)0x7fff001fefec = t340;
    *(uint8_t*)0x7fff001fefeb = t341;
    *(uint8_t*)0x7fff001fefea = t342;
    *(uint8_t*)0x7fff001fefe9 = t343;
    *(uint64_t*)0x7fff001fefe8 = v4919;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x788e166be7431e10: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t344;
    *(uint8_t*)0x49acc8f2623457d0 = t344;

    // 0x788e166be7431e12: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t345;
    *(uint8_t*)0x49acc8f2623457d0 = t345;

    // 0x788e166be7431e14: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t346;
    *(uint8_t*)0x49acc8f2623457d0 = t346;

    // 0x788e166be7431e16: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t347;
    *(uint8_t*)0x49acc8f2623457d0 = t347;

    // 0x788e166be7431e18: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t348;
    *(uint8_t*)0x49acc8f2623457d0 = t348;

    // 0x788e166be7431e1a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t349;
    *(uint8_t*)0x49acc8f2623457d0 = t349;

    // 0x788e166be7431e1c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t350;
    *(uint8_t*)0x49acc8f2623457d0 = t350;

    // 0x788e166be7431e1e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t351;
    *(uint8_t*)0x49acc8f2623457d0 = t351;

    // 0x788e166be7431e20: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t352;
    *(uint8_t*)0x49acc8f2623457d0 = t352;

    // 0x788e166be7431e22: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t353;
    *(uint8_t*)0x49acc8f2623457d0 = t353;

    // 0x788e166be7431e24: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t354;
    *(uint8_t*)0x49acc8f2623457d0 = t354;

    // 0x788e166be7431e26: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t355;
    *(uint8_t*)0x49acc8f2623457d0 = t355;

    // 0x788e166be7431e28: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t356;
    *(uint8_t*)0x49acc8f2623457d0 = t356;

    // 0x788e166be7431e2a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t357;
    *(uint8_t*)0x49acc8f2623457d0 = t357;

    // 0x788e166be7431e2c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t358;
    *(uint8_t*)0x49acc8f2623457d0 = t358;

    // 0x788e166be7431e2e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t359;
    *(uint8_t*)0x49acc8f2623457d0 = t359;

    // 0x788e166be7431e30: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t360;
    *(uint8_t*)0x49acc8f2623457d0 = t360;

    // 0x788e166be7431e32: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t361;
    *(uint8_t*)0x49acc8f2623457d0 = t361;

    // 0x788e166be7431e34: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t362;
    *(uint8_t*)0x49acc8f2623457d0 = t362;

    // 0x788e166be7431e36: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t363;
    *(uint8_t*)0x49acc8f2623457d0 = t363;

    // 0x788e166be7431e38: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t364;
    *(uint8_t*)0x49acc8f2623457d0 = t364;

    // 0x788e166be7431e3a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t365;
    *(uint8_t*)0x49acc8f2623457d0 = t365;

    // 0x788e166be7431e3c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t366;
    *(uint8_t*)0x49acc8f2623457d0 = t366;

    // 0x788e166be7431e3e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t367;
    *(uint8_t*)0x49acc8f2623457d0 = t367;

    // 0x788e166be7431e40: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t368;
    *(uint8_t*)0x49acc8f2623457d0 = t368;

    // 0x788e166be7431e42: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t369;
    *(uint8_t*)0x49acc8f2623457d0 = t369;

    // 0x788e166be7431e44: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t370;
    *(uint8_t*)0x49acc8f2623457d0 = t370;

    // 0x788e166be7431e46: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t371;
    *(uint8_t*)0x49acc8f2623457d0 = t371;

    // 0x788e166be7431e48: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t372;
    *(uint8_t*)0x49acc8f2623457d0 = t372;

    // 0x788e166be7431e4a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t373;
    *(uint8_t*)0x49acc8f2623457d0 = t373;

    // 0x788e166be7431e4c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t374;
    *(uint8_t*)0x49acc8f2623457d0 = t374;

    // 0x788e166be7431e4e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t375;
    *(uint8_t*)0x49acc8f2623457d0 = t375;

    // 0x788e166be7431e50: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t376;
    *(uint8_t*)0x49acc8f2623457d0 = t376;

    // 0x788e166be7431e52: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t377;
    *(uint8_t*)0x49acc8f2623457d0 = t377;

    // 0x788e166be7431e54: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t378;
    *(uint8_t*)0x49acc8f2623457d0 = t378;

    // 0x788e166be7431e56: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t379;
    *(uint8_t*)0x49acc8f2623457d0 = t379;

    // 0x788e166be7431e58: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t380;
    *(uint8_t*)0x49acc8f2623457d0 = t380;

    // 0x788e166be7431e5a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t381;
    *(uint8_t*)0x49acc8f2623457d0 = t381;

    // 0x788e166be7431e5c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t382;
    *(uint8_t*)0x49acc8f2623457d0 = t382;

    // 0x788e166be7431e5e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t383;
    *(uint8_t*)0x49acc8f2623457d0 = t383;

    // 0x788e166be7431e60: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t384;
    *(uint8_t*)0x49acc8f2623457d0 = t384;

    // 0x788e166be7431e62: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t385;
    *(uint8_t*)0x49acc8f2623457d0 = t385;

    // 0x788e166be7431e64: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t386;
    *(uint8_t*)0x49acc8f2623457d0 = t386;
```
