# Devirtualized pseudocode — chain driver_1404461d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404461d4` |
| seed | `0xb46c5953320845ce` |
| insns_emulated | `3118` |
| expected_insns | `466` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe12a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 462 |
| raw mem_writes | 5930 |
| stmts after lifting | 1296 |
| constant-only writes before fold | 748 |
| constant-only writes after fold  | 748 |
| byte-stores coalesced | 67 |
| stmts killed by DCE | 278 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe12c
```

## CSE common sub-expressions

```
    t1 = (v3588 ^ v3658)
    t2 = (v3662 * v3658)
    t3 = (v3673 >> 0x3c)
    t4 = (v3682 >> 0x20)
    t5 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
    t6 = (v3691 ^ v3669)
    t7 = (v3698 * v3658)
    t8 = (v3711 ^ v3709)
    t9 = (v3715 * v3709)
   t10 = (v3726 >> 0x3c)
   t11 = (v3735 >> 0x20)
   t12 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t13 = (v3744 ^ v3722)
   t14 = (v3751 * v3709)
   t15 = (v3758 ^ v3705)
   t16 = (v3769 ^ v3762)
   t17 = (v3780 ^ v3778)
   t18 = (v3782 * v3778)
   t19 = (v3793 >> 0x3c)
   t20 = (v3802 >> 0x20)
   t21 = (v3804 >> (zext<64>(extract<7:0>(v3795)) & 0x3f))
   t22 = (v3811 ^ v3789)
   t23 = (v3818 * v3778)
   t24 = (v3825 ^ v3705)
   t25 = (v3838 ^ v3836)
   t26 = (v3851 * v3836)
   t27 = (v3862 >> 0x3c)
   t28 = (v3871 >> 0x20)
   t29 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t30 = (v3887 ^ v3829)
   t31 = (v3889 | v3771)
   t32 = (v3880 ^ v3858)
   t33 = (v3903 * v3836)
   t34 = (v3910 ^ v3705)
   t35 = (v3921 ^ v3914)
   t36 = (v3923 | v3896)
   t37 = concat(0x0, ((v3976 == 1) ? 0x1 : 0x0))
   t38 = (v3988 ^ v3986)
   t39 = (v3990 * v3986)
   t40 = (v4001 >> 0x3c)
   t41 = (v4010 >> 0x20)
   t42 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t43 = zext<?>(v4026)
   t44 = (v4019 ^ v3997)
   t45 = (v4047 * v3986)
   t46 = (v4054 ^ v3705)
   t47 = (v4058 - v4065)
   t48 = (v4085 ^ v4083)
   t49 = (v4087 * v4083)
   t50 = (v4098 >> 0x3c)
   t51 = (v4107 >> 0x20)
   t52 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t53 = (v4123 + v4073)
   t54 = (v4125 * v4034)
   t55 = (v4139 - v4133)
   t56 = (v4116 ^ v4094)
   t57 = (v4155 * v4083)
   t58 = (v4168 ^ v4166)
   t59 = (v4170 * v4166)
   t60 = (v4181 >> 0x3c)
   t61 = (v4190 >> 0x20)
   t62 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t63 = (v4199 ^ v4177)
   t64 = (v4206 * v4166)
   t65 = (v4213 ^ v4162)
   t66 = (v4224 ^ v4217)
   t67 = (v4235 ^ v4233)
   t68 = (v4237 * v4233)
   t69 = (v4248 >> 0x3c)
   t70 = (v4257 >> 0x20)
   t71 = (v4259 >> (zext<64>(extract<7:0>(v4250)) & 0x3f))
   t72 = (v4266 ^ v4244)
   t73 = (v4273 * v4233)
   t74 = (v4280 ^ v4162)
   t75 = (v4291 ^ v4284)
   t76 = (v4293 | v4226)
   t77 = concat(0x0, ((v4333 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v4333 == 1) ? 0x1 : 0x0) & 0x1))
   t79 = (v4346 ^ v4344)
   t80 = (v4348 * v4344)
   t81 = (v4359 >> 0x3c)
   t82 = (v4368 >> 0x20)
   t83 = (v4370 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
   t84 = (v4377 ^ v4355)
   t85 = (v4384 * v4344)
   t86 = (v4391 ^ v4162)
   t87 = concat(0x0, ((v4417 == 1) ? 0x1 : 0x0))
   t88 = (v4081 ^ v4479)
   t89 = (v4481 * v4479)
   t90 = (v4492 >> 0x3c)
   t91 = (v4501 >> 0x20)
   t92 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t93 = zext<?>(v4518)
   t94 = zext<?>(v4521)
   t95 = (v4510 ^ v4488)
   t96 = (v4529 * v4479)
   t97 = (v4536 ^ v4162)
   t98 = (v4540 - v4065)
   t99 = (v4547 - v4133)
  t100 = (v4555 - v4324)
  t101 = (v4571 + v4563)
  t102 = (v4581 + v4133)
  t103 = (v4589 + v4324)
  t104 = (v4605 + v4597)
  t105 = (v4573 * v4522)
  t106 = (v4607 + v4615)
  t107 = (v4460 + v4619)
  t108 = (v4660 | v3932)
  t109 = (v4679 * v4662)
  t110 = -(v4687)
  t111 = (v4699 + v4691)
  t112 = (v4691 - v4711)
  t113 = (v4723 + v4715)
  t114 = (v4725 * v4522)
  t115 = (v4522 | v4709)
  t116 = (v4432 - v4744)
  t117 = (v4746 * v4737)
  t118 = (v4754 + v4744)
  t119 = (v4779 * v4737)
  t120 = concat(0xf545994ba04df1, ((v3976 == 0) ? 0x1 : 0x0))
  t121 = concat(0xf545994ba04df1, (((v3976 == 0) ? 0x1 : 0x0) & 0xac))
  t122 = zext<?>(v4838)
  t123 = (v4839 | v4737)
  t124 = (v4850 - v4848)
  t125 = (v4841 * v4852)
  t126 = (v4860 + v4848)
  t127 = (v4910 + v4711)
  t128 = (v4918 + v4733)
  t129 = (v4934 + v4926)
  t130 = (v4936 + v4627)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v3713)
  t216 = extract<55:48>(v3713)
  t217 = extract<47:40>(v3713)
  t218 = extract<39:32>(v3713)
  t219 = extract<31:24>(v3713)
  t220 = extract<23:16>(v3713)
  t221 = extract<15:8>(v3713)
  t222 = ((v3976 == 0) ? 0x1 : 0x0)
  t223 = (extract<31:0>(v3980) & 0x1)
  t224 = extract<63:56>(v4027)
  t225 = extract<55:48>(v4027)
  t226 = extract<47:40>(v4027)
  t227 = extract<39:32>(v4027)
  t228 = extract<31:24>(v4026)
  t229 = extract<23:16>(v4026)
  t230 = extract<15:8>(v4026)
  t231 = (v4395 - v4402)
  t232 = extract<63:56>(v4434)
  t233 = extract<55:48>(v4434)
  t234 = extract<47:40>(v4434)
  t235 = extract<39:32>(v4434)
  t236 = extract<31:24>(v4434)
  t237 = extract<23:16>(v4434)
  t238 = extract<15:8>(v4434)
  t239 = (((v4333 == 1) ? 0x1 : 0x0) & 0x1)
  t240 = zext<?>(v4517)
  t241 = (extract<31:0>(v4477) & v4518)
  t242 = extract<63:56>(v4619)
  t243 = extract<55:48>(v4619)
  t244 = extract<47:40>(v4619)
  t245 = extract<39:32>(v4619)
  t246 = extract<31:24>(v4619)
  t247 = extract<23:16>(v4619)
  t248 = extract<15:8>(v4619)
  t249 = extract<63:56>(v4758)
  t250 = extract<55:48>(v4758)
  t251 = extract<47:40>(v4758)
  t252 = extract<39:32>(v4758)
  t253 = extract<31:24>(v4758)
  t254 = extract<23:16>(v4758)
  t255 = extract<15:8>(v4758)
  t256 = extract<63:56>(v4791)
  t257 = extract<55:48>(v4791)
  t258 = extract<47:40>(v4791)
  t259 = extract<39:32>(v4791)
  t260 = extract<31:24>(v4791)
  t261 = extract<23:16>(v4791)
  t262 = extract<15:8>(v4791)
  t263 = (((v3976 == 0) ? 0x1 : 0x0) & 0xac)
  t264 = zext<?>(v4837)
  t265 = extract<63:56>(v4864)
  t266 = extract<55:48>(v4864)
  t267 = extract<47:40>(v4864)
  t268 = extract<39:32>(v4864)
  t269 = extract<31:24>(v4864)
  t270 = extract<23:16>(v4864)
  t271 = extract<15:8>(v4864)
  t272 = extract<7:0>(v5010)
  t273 = (0x2 * extract<7:0>(v5010))
  t274 = (0x3 * extract<7:0>(v5010))
  t275 = (0x4 * extract<7:0>(v5010))
  t276 = (0x5 * extract<7:0>(v5010))
  t277 = (0x6 * extract<7:0>(v5010))
  t278 = (0x7 * extract<7:0>(v5010))
  t279 = (0x8 * extract<7:0>(v5010))
  t280 = (0x9 * extract<7:0>(v5010))
  t281 = (0xa * extract<7:0>(v5010))
  t282 = (0xb * extract<7:0>(v5010))
  t283 = (0xc * extract<7:0>(v5010))
  t284 = (0xd * extract<7:0>(v5010))
  t285 = (0xe * extract<7:0>(v5010))
  t286 = (0xf * extract<7:0>(v5010))
  t287 = (0x10 * extract<7:0>(v5010))
  t288 = (0x11 * extract<7:0>(v5010))
  t289 = (0x12 * extract<7:0>(v5010))
  t290 = (0x13 * extract<7:0>(v5010))
  t291 = (0x14 * extract<7:0>(v5010))
  t292 = (0x15 * extract<7:0>(v5010))
  t293 = (0x16 * extract<7:0>(v5010))
  t294 = (0x17 * extract<7:0>(v5010))
  t295 = (0x18 * extract<7:0>(v5010))
  t296 = (0x19 * extract<7:0>(v5010))
  t297 = (0x1a * extract<7:0>(v5010))
  t298 = (0x1b * extract<7:0>(v5010))
  t299 = (0x1c * extract<7:0>(v5010))
  t300 = (0x1d * extract<7:0>(v5010))
  t301 = (0x1e * extract<7:0>(v5010))
  t302 = (0x1f * extract<7:0>(v5010))
  t303 = (0x20 * extract<7:0>(v5010))
  t304 = (0x21 * extract<7:0>(v5010))
  t305 = (0x22 * extract<7:0>(v5010))
  t306 = (0x23 * extract<7:0>(v5010))
  t307 = (0x24 * extract<7:0>(v5010))
  t308 = (0x25 * extract<7:0>(v5010))
  t309 = (0x26 * extract<7:0>(v5010))
  t310 = (0x27 * extract<7:0>(v5010))
  t311 = (0x28 * extract<7:0>(v5010))
  t312 = (0x29 * extract<7:0>(v5010))
  t313 = (0x2a * extract<7:0>(v5010))
  t314 = (0x2b * extract<7:0>(v5010))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419fff3b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14230119c: mov rbp, rsp
    rbp = v2783;

    // 0x1423011a7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1423011af: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1423011b7: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1423011fe: mov r15, rcx
    r15 = v2892;

    // 0x142301206: mov r12, rsi
    r12 = v2818;

    // 0x142301209: mov r11, rsi
    r11 = v2818;

    // 0x14230121d: mov r9, r8
    r9 = v2919;

    // 0x142301224: add r9, rdx
    r9 = v2915;

    // 0x142301227: mov rbx, rsi
    rbx = v2818;

    // 0x142301238: mov rax, r10
    rax = v2956;

    // 0x14230123f: add rax, r9
    rax = v2932;

    // 0x14230125f: add r14, r14
    r14 = v2995;

    // 0x14230126c: add rax, r13
    rax = v3010;

    // 0x14230126f: mov rsi, rax
    rsi = v3012;

    // 0x142301272: sub rax, r14
    rax = v3012;

    // 0x142301290: mov r11, r12
    r11 = v2904;

    // 0x1423012a4: imul r15, rdi
    r15 = v2900;

    // 0x1423012b9: mov r15, rcx
    r15 = v2986;

    // 0x14230130e: mov rdi, r12
    rdi = v2904;

    // 0x142301311: xor rdi, rax
    rdi = v3261;

    // 0x142301318: mov rcx, rdi
    rcx = v3272;

    // 0x14230131f: mov rsi, rdi
    rsi = v3272;

    // 0x142301333: mov r9, r12
    r9 = v2904;

    // 0x142301336: xor r9, r8
    r9 = v3301;

    // 0x14230133d: mov rcx, r9
    rcx = v3312;

    // 0x142301344: mov rdx, r9
    rdx = v3312;

    // 0x142301376: mov rdi, r12
    rdi = v2904;

    // 0x142301379: xor rdi, rsi
    rdi = v3380;

    // 0x142301380: mov rcx, rdi
    rcx = v3391;

    // 0x142301387: mov r8, rdi
    r8 = v3391;

    // 0x1423013b2: mov r8, r12
    r8 = v2904;

    // 0x1423013b9: xor r8, rsi
    r8 = v3447;

    // 0x1423013c0: mov rcx, r8
    rcx = v3469;

    // 0x1423013c7: mov r9, r8
    r9 = v3469;

    // 0x1423013fb: xor r12, rdi
    r12 = v3541;

    // 0x142301402: mov rcx, r12
    rcx = v3550;

    // 0x142301409: mov r9, r12
    r9 = v3550;

    // 0x142301410: shr r9, cl
    r9 = v3565;

    // 0x142301416: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x14230141a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x142301451: mov r14, qword ptr [rbp - 0x18]
    r14 = v2820;

    // 0x142301465: mov r9, r8
    r9 = v3588;

    // 0x142301468: xor r8, rdi
    r8 = t1;

    // 0x14230146b: imul r8, rdi
    r8 = t2;

    // 0x14230146f: mov rcx, r8
    rcx = v3669;

    // 0x142301472: shr rcx, 0x3c
    rcx = t3;

    // 0x142301476: mov rsi, r8
    rsi = v3669;

    // 0x142301479: shr rsi, 0x20
    rsi = t4;

    // 0x14230147d: shr rsi, cl
    rsi = t5;

    // 0x142301480: xor rsi, r8
    rsi = t6;

    // 0x142301483: imul rsi, rdi
    rsi = t7;

    // 0x142301491: mov r8, r9
    r8 = v3660;

    // 0x142301494: mov r10, r9
    r10 = v3660;

    // 0x142301497: xor r8, rdi
    r8 = t8;

    // 0x14230149a: imul r8, rdi
    r8 = t9;

    // 0x14230149e: mov rcx, r8
    rcx = v3722;

    // 0x1423014a1: shr rcx, 0x3c
    rcx = t10;

    // 0x1423014a5: mov r9, r8
    r9 = v3722;

    // 0x1423014a8: shr r9, 0x20
    r9 = t11;

    // 0x1423014ac: shr r9, cl
    r9 = t12;

    // 0x1423014af: xor r9, r8
    r9 = t13;

    // 0x1423014b2: imul r9, rdi
    r9 = t14;

    // 0x1423014b6: xor r9, rsi
    r9 = t15;

    // 0x1423014c3: xor rdi, r9
    rdi = t16;

    // 0x1423014d0: mov r11, r10
    r11 = v3713;

    // 0x1423014d3: xor r11, r9
    r11 = t17;

    // 0x1423014d6: imul r11, r9
    r11 = t18;

    // 0x1423014da: mov rcx, r11
    rcx = v3789;

    // 0x1423014dd: shr rcx, 0x3c
    rcx = t19;

    // 0x1423014e1: mov r8, r11
    r8 = v3789;

    // 0x1423014e4: shr r8, 0x20
    r8 = t20;

    // 0x1423014e8: shr r8, cl
    r8 = t21;

    // 0x1423014eb: xor r8, r11
    r8 = t22;

    // 0x1423014ee: imul r8, r9
    r8 = t23;

    // 0x1423014f2: xor r8, rsi
    r8 = t24;

    // 0x1423014ff: mov r11, r10
    r11 = v3713;

    // 0x142301506: xor r11, r9
    r11 = t25;

    // 0x142301509: imul r11, r9
    r11 = t26;

    // 0x14230150d: mov rcx, r11
    rcx = v3858;

    // 0x142301510: shr rcx, 0x3c
    rcx = t27;

    // 0x142301514: mov rbx, r11
    rbx = v3858;

    // 0x142301517: shr rbx, 0x20
    rbx = t28;

    // 0x14230151b: shr rbx, cl
    rbx = t29;

    // 0x142301528: xor rcx, r8
    rcx = t30;

    // 0x14230152b: or rcx, rdi
    rcx = t31;

    // 0x14230152e: xor rbx, r11
    rbx = t32;

    // 0x142301531: imul rbx, r9
    rbx = t33;

    // 0x142301535: xor rbx, rsi
    rbx = t34;

    // 0x142301542: xor rdi, rbx
    rdi = t35;

    // 0x142301559: sub r13, rax
    r13 = v3950;

    // 0x14230155c: imul r13, r8
    r13 = v3952;

    // 0x142301563: or rdi, rcx
    rdi = t36;

    // 0x142301566: sete r8b
    r8 = t37;

    // 0x14230156a: mov r11, r8
    r11 = v3978;

    // 0x14230157b: mov r9, r10
    r9 = v3713;

    // 0x14230157e: xor r9, r8
    r9 = t38;

    // 0x142301581: imul r9, r8
    r9 = t39;

    // 0x142301585: mov rcx, r9
    rcx = v3997;

    // 0x142301588: shr rcx, 0x3c
    rcx = t40;

    // 0x14230158c: mov rdi, r9
    rdi = v3997;

    // 0x14230158f: shr rdi, 0x20
    rdi = t41;

    // 0x142301593: shr rdi, cl
    rdi = t42;

    // 0x142301596: and r11d, edx
    r11 = t43;

    // 0x142301599: mov rdx, r11
    rdx = v4027;

    // 0x1423015a0: xor rdi, r9
    rdi = t44;

    // 0x1423015a3: imul rdi, r8
    rdi = t45;

    // 0x1423015a7: xor rdi, rsi
    rdi = t46;

    // 0x1423015aa: add r13, rax
    r13 = v3960;

    // 0x1423015ad: sub rdi, r13
    rdi = t47;

    // 0x1423015b0: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1423015bf: mov r11, r8
    r11 = v4081;

    // 0x1423015c2: xor r11, rsi
    r11 = t48;

    // 0x1423015c5: imul r11, rsi
    r11 = t49;

    // 0x1423015c9: mov rcx, r11
    rcx = v4094;

    // 0x1423015cc: shr rcx, 0x3c
    rcx = t50;

    // 0x1423015d0: mov rax, r11
    rax = v4094;

    // 0x1423015d3: shr rax, 0x20
    rax = t51;

    // 0x1423015d7: shr rax, cl
    rax = t52;

    // 0x1423015e4: add r10, rdi
    r10 = t53;

    // 0x1423015e7: imul r10, rdx
    r10 = t54;

    // 0x1423015f8: sub r14, r10
    r14 = t55;

    // 0x1423015fb: xor rax, r11
    rax = t56;

    // 0x1423015fe: imul rax, rsi
    rax = t57;

    // 0x14230160c: mov rdi, r8
    rdi = v4081;

    // 0x14230160f: xor rdi, rsi
    rdi = t58;

    // 0x142301612: imul rdi, rsi
    rdi = t59;

    // 0x142301616: mov rcx, rdi
    rcx = v4177;

    // 0x142301619: shr rcx, 0x3c
    rcx = t60;

    // 0x14230161d: mov r11, rdi
    r11 = v4177;

    // 0x142301620: shr r11, 0x20
    r11 = t61;

    // 0x142301624: shr r11, cl
    r11 = t62;

    // 0x142301627: xor r11, rdi
    r11 = t63;

    // 0x14230162a: imul r11, rsi
    r11 = t64;

    // 0x14230162e: xor r11, rax
    r11 = t65;

    // 0x14230163b: xor rsi, r11
    rsi = t66;

    // 0x142301648: mov r11, r8
    r11 = v4081;

    // 0x14230164b: xor r11, rdi
    r11 = t67;

    // 0x14230164e: imul r11, rdi
    r11 = t68;

    // 0x142301652: mov rcx, r11
    rcx = v4244;

    // 0x142301655: shr rcx, 0x3c
    rcx = t69;

    // 0x142301659: mov rbx, r11
    rbx = v4244;

    // 0x14230165c: shr rbx, 0x20
    rbx = t70;

    // 0x142301660: shr rbx, cl
    rbx = t71;

    // 0x142301663: xor rbx, r11
    rbx = t72;

    // 0x142301666: imul rbx, rdi
    rbx = t73;

    // 0x14230166a: xor rbx, rax
    rbx = t74;

    // 0x142301677: xor rcx, rbx
    rcx = t75;

    // 0x14230167a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2850;

    // 0x14230168a: imul r14, rdi
    r14 = v4147;

    // 0x14230168e: or rcx, rsi
    rcx = t76;

    // 0x142301691: sete bl
    rbx = t77;

    // 0x142301694: and bl, dl
    rbx = t78;

    // 0x1423016a0: mov rdi, r8
    rdi = v4081;

    // 0x1423016a3: xor rdi, rsi
    rdi = t79;

    // 0x1423016a6: imul rdi, rsi
    rdi = t80;

    // 0x1423016aa: mov rcx, rdi
    rcx = v4355;

    // 0x1423016ad: shr rcx, 0x3c
    rcx = t81;

    // 0x1423016b1: mov r11, rdi
    r11 = v4355;

    // 0x1423016b4: shr r11, 0x20
    r11 = t82;

    // 0x1423016b8: shr r11, cl
    r11 = t83;

    // 0x1423016bb: xor r11, rdi
    r11 = t84;

    // 0x1423016be: imul r11, rsi
    r11 = t85;

    // 0x1423016c2: xor r11, rax
    r11 = t86;

    // 0x1423016d4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423016dc: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1423016e4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423016f0: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1423016fc: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142301708: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3097;

    // 0x142301710: sete dil
    rdi = t87;

    // 0x14230171e: xor r8, rsi
    r8 = t88;

    // 0x142301721: imul r8, rsi
    r8 = t89;

    // 0x142301725: mov rcx, r8
    rcx = v4488;

    // 0x142301728: shr rcx, 0x3c
    rcx = t90;

    // 0x14230172c: mov rdx, r8
    rdx = v4488;

    // 0x14230172f: shr rdx, 0x20
    rdx = t91;

    // 0x142301733: shr rdx, cl
    rdx = t92;

    // 0x142301736: movzx ecx, bl
    rcx = t93;

    // 0x142301739: and edi, ecx
    rdi = t94;

    // 0x14230173b: xor rdx, r8
    rdx = t95;

    // 0x14230173e: imul rdx, rsi
    rdx = t96;

    // 0x142301742: xor rdx, rax
    rdx = t97;

    // 0x142301745: sub rdx, r13
    rdx = t98;

    // 0x142301748: sub rdx, r10
    rdx = t99;

    // 0x14230174b: sub rdx, r14
    rdx = t100;

    // 0x142301758: add rax, rdx
    rax = t101;

    // 0x14230175f: add r13, r10
    r13 = t102;

    // 0x142301762: add r13, r14
    r13 = t103;

    // 0x14230176f: add rcx, r13
    rcx = t104;

    // 0x142301772: imul rax, rdi
    rax = t105;

    // 0x142301776: add rcx, rax
    rcx = t106;

    // 0x142301779: add r11, rcx
    r11 = t107;

    // 0x142301786: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2820;

    // 0x142301794: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4027;

    // 0x142301798: or rdx, qword ptr [rbp - 0x48]
    rdx = t108;

    // 0x1423017a6: mov r10, qword ptr [rbp - 0x58]
    r10 = v3615;

    // 0x1423017b8: add rcx, rsi
    rcx = v4677;

    // 0x1423017bb: imul rcx, rdx
    rcx = t109;

    // 0x1423017bf: sub rsi, rcx
    rsi = t110;

    // 0x1423017cc: add rdx, rsi
    rdx = t111;

    // 0x1423017cf: mov r14, qword ptr [rbp - 0x30]
    r14 = v4311;

    // 0x1423017d3: imul rdx, r14
    rdx = v4701;

    // 0x1423017d7: sub rsi, rdx
    rsi = t112;

    // 0x1423017e4: add r8, rsi
    r8 = t113;

    // 0x1423017e7: imul r8, rdi
    r8 = t114;

    // 0x1423017eb: or rdi, r14
    rdi = t115;

    // 0x1423017ee: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3713;

    // 0x1423017f2: sub r9, rsi
    r9 = t116;

    // 0x1423017f5: imul r9, rdi
    r9 = t117;

    // 0x1423017f9: add r9, rsi
    r9 = t118;

    // 0x142301801: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2904;

    // 0x142301805: sub r15, rsi
    r15 = v3254;

    // 0x142301808: imul r15, rdi
    r15 = t119;

    // 0x14230180c: add r15, rsi
    r15 = v4787;

    // 0x142301817: mov rsi, rbx
    rsi = v4637;

    // 0x142301820: mov bl, byte ptr [rbp - 1]
    rbx = t120;

    // 0x142301823: or bl, al
    rbx = t120;

    // 0x142301825: and bl, sil
    rbx = t121;

    // 0x142301828: movzx eax, bl
    rax = t122;

    // 0x14230182b: or rax, rdi
    rax = t123;

    // 0x14230182e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4447;

    // 0x142301832: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4434;

    // 0x142301836: sub rdi, rsi
    rdi = t124;

    // 0x142301839: imul rax, rdi
    rax = t125;

    // 0x14230183d: add rax, rsi
    rax = t126;

    // 0x14230186c: add rcx, rax
    rcx = v4687;

    // 0x14230186f: add rcx, rdx
    rcx = t127;

    // 0x142301872: add rcx, r8
    rcx = t128;

    // 0x14230187f: add rax, rcx
    rax = t129;

    // 0x142301882: add rax, r11
    rax = t130;

    // 0x142301889: pop rbp
    rbp = v2057;

    // 0x140480e51: mov rsp, r12
    rsp = v3586;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4758;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4791;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4864;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140480e61: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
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
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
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
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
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

    // 0x1404461eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419fff4c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419fff5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1419fff6f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf5;
    *(uint8_t*)0x7fff001fefe6 = 0x45;
    *(uint8_t*)0x7fff001fefe5 = 0x99;
    *(uint8_t*)0x7fff001fefe4 = 0x4b;
    *(uint8_t*)0x7fff001fefe3 = 0xa0;
    *(uint8_t*)0x7fff001fefe2 = 0x4d;
    *(uint8_t*)0x7fff001fefe1 = 0xf1;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14230119b: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423011a3: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1423011bf: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xf5;
    *(uint8_t*)0x7fff001fee1e = 0x45;
    *(uint8_t*)0x7fff001fee1d = 0x99;
    *(uint8_t*)0x7fff001fee1c = 0x4b;
    *(uint8_t*)0x7fff001fee1b = 0xa0;
    *(uint8_t*)0x7fff001fee1a = 0x4d;
    *(uint8_t*)0x7fff001fee19 = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x1423011cf: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x37479abcd510a872;

    // 0x1423011d6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2850;

    // 0x1423012a8: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x1423012c3: cmp rdx, r9
    *(bytes<0>*)<sym> = v2915;

    // 0x1423012ca: cmp rcx, r9
    *(bytes<0>*)<sym> = v2986;

    // 0x1423012e7: cmp rsi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423012f0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423013b5: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2904;

    // 0x142301430: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa743f187528d513c;

    // 0x14230143d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3615;

    // 0x142301455: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x516c34b34639ed86;

    // 0x142301502: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t215;
    *(uint8_t*)0x7fff001fede6 = t216;
    *(uint8_t*)0x7fff001fede5 = t217;
    *(uint8_t*)0x7fff001fede4 = t218;
    *(uint8_t*)0x7fff001fede3 = t219;
    *(uint8_t*)0x7fff001fede2 = t220;
    *(uint8_t*)0x7fff001fede1 = t221;
    *(uint64_t*)0x7fff001fede0 = v3713;

    // 0x14230154b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3932;

    // 0x14230156d: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t222;
    *(uint8_t*)0x7fff001fee2f = t222;

    // 0x142301596: and r11d, edx
    *(bytes<0>*)<sym> = t223;

    // 0x14230159c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t224;
    *(uint8_t*)0x7fff001fedfe = t225;
    *(uint8_t*)0x7fff001fedfd = t226;
    *(uint8_t*)0x7fff001fedfc = t227;
    *(uint8_t*)0x7fff001fedfb = t228;
    *(uint8_t*)0x7fff001fedfa = t229;
    *(uint8_t*)0x7fff001fedf9 = t230;
    *(uint64_t*)0x7fff001fedf8 = v4027;

    // 0x142301686: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4311;

    // 0x1423016d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t231;

    // 0x1423016d8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xf;
    *(uint8_t*)0x7fff001fee26 = 0x80;
    *(uint8_t*)0x7fff001fee25 = 0xc8;
    *(uint8_t*)0x7fff001fee24 = 0xd1;
    *(uint8_t*)0x7fff001fee23 = 0x42;
    *(uint8_t*)0x7fff001fee22 = 0xa;
    *(uint8_t*)0x7fff001fee21 = 0x91;
    *(uint64_t*)0x7fff001fee20 = v4419;

    // 0x1423016ec: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t232;
    *(uint8_t*)0x7fff001fee0e = t233;
    *(uint8_t*)0x7fff001fee0d = t234;
    *(uint8_t*)0x7fff001fee0c = t235;
    *(uint8_t*)0x7fff001fee0b = t236;
    *(uint8_t*)0x7fff001fee0a = t237;
    *(uint8_t*)0x7fff001fee09 = t238;
    *(uint64_t*)0x7fff001fee08 = v4434;

    // 0x1423016f8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x11;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0xa2;
    *(uint8_t*)0x7fff001fee14 = 0x84;
    *(uint8_t*)0x7fff001fee13 = 0x69;
    *(uint8_t*)0x7fff001fee12 = 0x97;
    *(uint8_t*)0x7fff001fee11 = 0x31;
    *(uint64_t*)0x7fff001fee10 = v4447;

    // 0x14230170c: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v3254;

    // 0x142301736: movzx ecx, bl
    *(bytes<0>*)<sym> = t239;
    *(bytes<0>*)<sym> = t240;

    // 0x142301739: and edi, ecx
    *(bytes<0>*)<sym> = t241;

    // 0x14230178a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x516c34b34639ed85;

    // 0x14230178d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t242;
    *(uint8_t*)0x7fff001fee46 = t243;
    *(uint8_t*)0x7fff001fee45 = t244;
    *(uint8_t*)0x7fff001fee44 = t245;
    *(uint8_t*)0x7fff001fee43 = t246;
    *(uint8_t*)0x7fff001fee42 = t247;
    *(uint8_t*)0x7fff001fee41 = t248;
    *(uint64_t*)0x7fff001fee40 = v4619;

    // 0x1423017fc: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
    *(uint64_t*)0x7fff001fee48 = v4758;

    // 0x14230180f: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t256;
    *(uint8_t*)0x7fff001fef36 = t257;
    *(uint8_t*)0x7fff001fef35 = t258;
    *(uint8_t*)0x7fff001fef34 = t259;
    *(uint8_t*)0x7fff001fef33 = t260;
    *(uint8_t*)0x7fff001fef32 = t261;
    *(uint8_t*)0x7fff001fef31 = t262;
    *(uint64_t*)0x7fff001fef30 = v4791;

    // 0x142301828: movzx eax, bl
    *(bytes<0>*)<sym> = t263;
    *(bytes<0>*)<sym> = t264;

    // 0x142301840: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
    *(uint64_t*)0x7fff001fef60 = v4864;

    // 0x142301856: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xdb;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0x38;
    *(uint8_t*)0x7fff001fefdc = 0x7b;
    *(uint8_t*)0x7fff001fefdb = 0xa0;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0x46;
    *(uint64_t*)0x7fff001fefd8 = v4885;

    // 0x140480e54: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x140480e59;

    // 0x140480e61: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x140480e65;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t272;
    *(uint8_t*)0xe19d4d24663fccee = t272;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t273;
    *(uint8_t*)0xe19d4d24663fccee = t273;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t274;
    *(uint8_t*)0xe19d4d24663fccee = t274;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t275;
    *(uint8_t*)0xe19d4d24663fccee = t275;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t276;
    *(uint8_t*)0xe19d4d24663fccee = t276;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t277;
    *(uint8_t*)0xe19d4d24663fccee = t277;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t278;
    *(uint8_t*)0xe19d4d24663fccee = t278;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t279;
    *(uint8_t*)0xe19d4d24663fccee = t279;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t280;
    *(uint8_t*)0xe19d4d24663fccee = t280;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t281;
    *(uint8_t*)0xe19d4d24663fccee = t281;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t282;
    *(uint8_t*)0xe19d4d24663fccee = t282;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t283;
    *(uint8_t*)0xe19d4d24663fccee = t283;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t284;
    *(uint8_t*)0xe19d4d24663fccee = t284;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t285;
    *(uint8_t*)0xe19d4d24663fccee = t285;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t286;
    *(uint8_t*)0xe19d4d24663fccee = t286;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t287;
    *(uint8_t*)0xe19d4d24663fccee = t287;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t288;
    *(uint8_t*)0xe19d4d24663fccee = t288;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t289;
    *(uint8_t*)0xe19d4d24663fccee = t289;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t290;
    *(uint8_t*)0xe19d4d24663fccee = t290;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t291;
    *(uint8_t*)0xe19d4d24663fccee = t291;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t292;
    *(uint8_t*)0xe19d4d24663fccee = t292;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t293;
    *(uint8_t*)0xe19d4d24663fccee = t293;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t294;
    *(uint8_t*)0xe19d4d24663fccee = t294;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t295;
    *(uint8_t*)0xe19d4d24663fccee = t295;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t296;
    *(uint8_t*)0xe19d4d24663fccee = t296;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t297;
    *(uint8_t*)0xe19d4d24663fccee = t297;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t298;
    *(uint8_t*)0xe19d4d24663fccee = t298;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t299;
    *(uint8_t*)0xe19d4d24663fccee = t299;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t300;
    *(uint8_t*)0xe19d4d24663fccee = t300;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t301;
    *(uint8_t*)0xe19d4d24663fccee = t301;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t302;
    *(uint8_t*)0xe19d4d24663fccee = t302;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t303;
    *(uint8_t*)0xe19d4d24663fccee = t303;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t304;
    *(uint8_t*)0xe19d4d24663fccee = t304;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t305;
    *(uint8_t*)0xe19d4d24663fccee = t305;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t306;
    *(uint8_t*)0xe19d4d24663fccee = t306;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t307;
    *(uint8_t*)0xe19d4d24663fccee = t307;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t308;
    *(uint8_t*)0xe19d4d24663fccee = t308;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t309;
    *(uint8_t*)0xe19d4d24663fccee = t309;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t310;
    *(uint8_t*)0xe19d4d24663fccee = t310;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t311;
    *(uint8_t*)0xe19d4d24663fccee = t311;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t312;
    *(uint8_t*)0xe19d4d24663fccee = t312;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t313;
    *(uint8_t*)0xe19d4d24663fccee = t313;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t314;
    *(uint8_t*)0xe19d4d24663fccee = t314;
```
