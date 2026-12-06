# Devirtualized pseudocode — chain bdll_1803b75bf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b75bf` |
| seed | `0xc43797cab0e20c92` |
| insns_emulated | `3120` |
| expected_insns | `556` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b215a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 597 |
| raw mem_writes | 5729 |
| stmts after lifting | 1494 |
| constant-only writes before fold | 924 |
| constant-only writes after fold  | 924 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 433 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b215c
```

## CSE common sub-expressions

```
    t1 = (v4110 ^ v4108)
    t2 = (v4112 * v4108)
    t3 = (v4123 >> 0x3c)
    t4 = (v4132 >> 0x20)
    t5 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
    t6 = (v4141 ^ v4119)
    t7 = (v4157 ^ v4155)
    t8 = (v4159 * v4155)
    t9 = (v4170 >> 0x3c)
   t10 = (v4179 >> 0x20)
   t11 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t12 = (v4148 * v4108)
   t13 = (v4188 ^ v4166)
   t14 = (v4199 * v4155)
   t15 = (v4195 ^ v4206)
   t16 = (v4219 ^ v4217)
   t17 = (v4221 * v4217)
   t18 = (v4232 >> 0x3c)
   t19 = (v4241 >> 0x20)
   t20 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t21 = (v4257 ^ v4210)
   t22 = (v4250 ^ v4228)
   t23 = (v4266 * v4217)
   t24 = (v4273 ^ v4206)
   t25 = (v4284 ^ v4277)
   t26 = (v4286 | v4259)
   t27 = (v4302 ^ v4300)
   t28 = (v4304 * v4300)
   t29 = (v4315 >> 0x3c)
   t30 = (v4324 >> 0x20)
   t31 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t32 = (v4333 ^ v4311)
   t33 = (v4340 * v4300)
   t34 = (v4347 ^ v4206)
   t35 = (v4358 ^ v4351)
   t36 = (v4360 | v4293)
   t37 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t38 = (v4106 ^ v4436)
   t39 = (v4438 * v4436)
   t40 = (v4449 >> 0x3c)
   t41 = (v4458 >> 0x20)
   t42 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t43 = (v4467 ^ v4445)
   t44 = (v4474 * v4436)
   t45 = (v4481 ^ v4206)
   t46 = (v4492 - v3649)
   t47 = (v4526 + v4518)
   t48 = (v4709 + v4691)
   t49 = (v4727 ^ v4646)
   t50 = (v4691 + v4729)
   t51 = (v4750 - v4746)
   t52 = (v4766 + v4746)
   t53 = (v4843 ^ v4646)
   t54 = (v4644 - v4851)
   t55 = (v4648 - v4851)
   t56 = (v4882 + v4908)
   t57 = (v4898 - v4908)
   t58 = (v4691 + v2054)
   t59 = (v4984 + v4701)
   t60 = (v4646 - v4729)
   t61 = concat(extract<63:8>(v4988), 0x1)
   t62 = concat(extract<63:8>(v4988), 0x0)
   t63 = (v5189 + v4485)
   t64 = (v5559 * v5557)
   t65 = (v5565 >> 0x20)
   t66 = (v5574 >> 0x3c)
   t67 = (v5567 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t68 = (v5583 ^ v5561)
   t69 = (v5592 * v5557)
   t70 = (v5599 ^ v5555)
   t71 = (v5610 * v5603)
   t72 = -(v5612)
   t73 = (v5628 * v5603)
   t74 = -(v5630)
   t75 = (v5646 * v5603)
   t76 = -(v5648)
   t77 = (v5664 * v5603)
   t78 = (v5670 ^ v5555)
   t79 = (v5672 ^ v5666)
   t80 = (v5686 * v5603)
   t81 = (v5692 - v5688)
   t82 = extract<63:56>(v2059)
   t83 = extract<55:48>(v2059)
   t84 = extract<47:40>(v2059)
   t85 = extract<39:32>(v2059)
   t86 = extract<31:24>(v2059)
   t87 = extract<23:16>(v2059)
   t88 = extract<15:8>(v2059)
   t89 = extract<63:56>(v2050)
   t90 = extract<55:48>(v2050)
   t91 = extract<47:40>(v2050)
   t92 = extract<39:32>(v2050)
   t93 = extract<31:24>(v2050)
   t94 = extract<23:16>(v2050)
   t95 = extract<15:8>(v2050)
   t96 = extract<63:56>(v2056)
   t97 = extract<55:48>(v2056)
   t98 = extract<47:40>(v2056)
   t99 = extract<39:32>(v2056)
  t100 = extract<31:24>(v2056)
  t101 = extract<23:16>(v2056)
  t102 = extract<15:8>(v2056)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2049)
  t111 = extract<55:48>(v2049)
  t112 = extract<47:40>(v2049)
  t113 = extract<39:32>(v2049)
  t114 = extract<31:24>(v2049)
  t115 = extract<23:16>(v2049)
  t116 = extract<15:8>(v2049)
  t117 = extract<63:56>(v2055)
  t118 = extract<55:48>(v2055)
  t119 = extract<47:40>(v2055)
  t120 = extract<39:32>(v2055)
  t121 = extract<31:24>(v2055)
  t122 = extract<23:16>(v2055)
  t123 = extract<15:8>(v2055)
  t124 = extract<63:56>(v2054)
  t125 = extract<55:48>(v2054)
  t126 = extract<47:40>(v2054)
  t127 = extract<39:32>(v2054)
  t128 = extract<31:24>(v2054)
  t129 = extract<23:16>(v2054)
  t130 = extract<15:8>(v2054)
  t131 = extract<63:56>(v2051)
  t132 = extract<55:48>(v2051)
  t133 = extract<47:40>(v2051)
  t134 = extract<39:32>(v2051)
  t135 = extract<31:24>(v2051)
  t136 = extract<23:16>(v2051)
  t137 = extract<15:8>(v2051)
  t138 = extract<63:56>(v2247)
  t139 = extract<55:48>(v2247)
  t140 = extract<47:40>(v2247)
  t141 = extract<39:32>(v2247)
  t142 = extract<31:24>(v2247)
  t143 = extract<23:16>(v2247)
  t144 = extract<15:8>(v2247)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2053)
  t153 = extract<55:48>(v2053)
  t154 = extract<47:40>(v2053)
  t155 = extract<39:32>(v2053)
  t156 = extract<31:24>(v2053)
  t157 = extract<23:16>(v2053)
  t158 = extract<15:8>(v2053)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v4813)
  t167 = extract<55:48>(v4813)
  t168 = extract<47:40>(v4813)
  t169 = extract<39:32>(v4813)
  t170 = extract<31:24>(v4813)
  t171 = extract<23:16>(v4813)
  t172 = extract<15:8>(v4813)
  t173 = extract<63:56>(v4932)
  t174 = extract<55:48>(v4932)
  t175 = extract<47:40>(v4932)
  t176 = extract<39:32>(v4932)
  t177 = extract<31:24>(v4932)
  t178 = extract<23:16>(v4932)
  t179 = extract<15:8>(v4932)
  t180 = extract<63:56>(v4988)
  t181 = extract<55:48>(v4988)
  t182 = extract<47:40>(v4988)
  t183 = extract<39:32>(v4988)
  t184 = extract<31:24>(v4988)
  t185 = extract<23:16>(v4988)
  t186 = extract<15:8>(v4988)
  t187 = extract<63:56>(v5075)
  t188 = extract<55:48>(v5075)
  t189 = extract<47:40>(v5075)
  t190 = extract<39:32>(v5075)
  t191 = extract<31:24>(v5075)
  t192 = extract<23:16>(v5075)
  t193 = extract<15:8>(v5075)
  t194 = extract<63:56>(v5431)
  t195 = extract<55:48>(v5431)
  t196 = extract<47:40>(v5431)
  t197 = extract<39:32>(v5431)
  t198 = extract<31:24>(v5431)
  t199 = extract<23:16>(v5431)
  t200 = extract<15:8>(v5431)
  t201 = extract<63:56>(v5435)
  t202 = extract<55:48>(v5435)
  t203 = extract<47:40>(v5435)
  t204 = extract<39:32>(v5435)
  t205 = extract<31:24>(v5435)
  t206 = extract<23:16>(v5435)
  t207 = extract<15:8>(v5435)
  t208 = extract<63:56>(v5451)
  t209 = extract<55:48>(v5451)
  t210 = extract<47:40>(v5451)
  t211 = extract<39:32>(v5451)
  t212 = extract<31:24>(v5451)
  t213 = extract<23:16>(v5451)
  t214 = extract<15:8>(v5451)
  t215 = extract<63:56>(v5409)
  t216 = extract<55:48>(v5409)
  t217 = extract<47:40>(v5409)
  t218 = extract<39:32>(v5409)
  t219 = extract<31:24>(v5409)
  t220 = extract<23:16>(v5409)
  t221 = extract<15:8>(v5409)
  t222 = extract<63:56>(v5443)
  t223 = extract<55:48>(v5443)
  t224 = extract<47:40>(v5443)
  t225 = extract<39:32>(v5443)
  t226 = extract<31:24>(v5443)
  t227 = extract<23:16>(v5443)
  t228 = extract<15:8>(v5443)
  t229 = extract<7:0>(v5688)
  t230 = (0x2 * extract<7:0>(v5688))
  t231 = (0x3 * extract<7:0>(v5688))
  t232 = (0x4 * extract<7:0>(v5688))
  t233 = (0x5 * extract<7:0>(v5688))
  t234 = (0x6 * extract<7:0>(v5688))
  t235 = (0x7 * extract<7:0>(v5688))
  t236 = (0x8 * extract<7:0>(v5688))
  t237 = (0x9 * extract<7:0>(v5688))
  t238 = (0xa * extract<7:0>(v5688))
  t239 = (0xb * extract<7:0>(v5688))
  t240 = (0xc * extract<7:0>(v5688))
  t241 = (0xd * extract<7:0>(v5688))
  t242 = (0xe * extract<7:0>(v5688))
  t243 = (0xf * extract<7:0>(v5688))
  t244 = (0x10 * extract<7:0>(v5688))
  t245 = (0x11 * extract<7:0>(v5688))
  t246 = (0x12 * extract<7:0>(v5688))
  t247 = (0x13 * extract<7:0>(v5688))
  t248 = (0x14 * extract<7:0>(v5688))
  t249 = (0x15 * extract<7:0>(v5688))
  t250 = (0x16 * extract<7:0>(v5688))
  t251 = (0x17 * extract<7:0>(v5688))
  t252 = (0x18 * extract<7:0>(v5688))
  t253 = (0x19 * extract<7:0>(v5688))
  t254 = (0x1a * extract<7:0>(v5688))
  t255 = (0x1b * extract<7:0>(v5688))
  t256 = (0x1c * extract<7:0>(v5688))
  t257 = (0x1d * extract<7:0>(v5688))
  t258 = (0x1e * extract<7:0>(v5688))
  t259 = (0x1f * extract<7:0>(v5688))
  t260 = (0x20 * extract<7:0>(v5688))
  t261 = (0x21 * extract<7:0>(v5688))
  t262 = (0x22 * extract<7:0>(v5688))
  t263 = (0x23 * extract<7:0>(v5688))
  t264 = (0x24 * extract<7:0>(v5688))
  t265 = (0x25 * extract<7:0>(v5688))
  t266 = (0x26 * extract<7:0>(v5688))
  t267 = (0x27 * extract<7:0>(v5688))
  t268 = (0x28 * extract<7:0>(v5688))
  t269 = (0x29 * extract<7:0>(v5688))
  t270 = (0x2a * extract<7:0>(v5688))
  t271 = (0x2b * extract<7:0>(v5688))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801435af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180aa68b6: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180aa68c8: mov rdi, r13
    rdi = v2790;

    // 0x180aa68cb: xor rdi, rax
    rdi = v2792;

    // 0x180aa68d2: mov rcx, rdi
    rcx = v2803;

    // 0x180aa68d9: mov rsi, rdi
    rsi = v2803;

    // 0x180aa68ed: mov r9, r13
    r9 = v2790;

    // 0x180aa68f0: xor r9, r8
    r9 = v2832;

    // 0x180aa68f7: mov rcx, r9
    rcx = v2843;

    // 0x180aa68fe: mov rdx, r9
    rdx = v2843;

    // 0x180aa6930: mov rdi, r13
    rdi = v2790;

    // 0x180aa6933: xor rdi, rsi
    rdi = v2911;

    // 0x180aa693a: mov rcx, rdi
    rcx = v2922;

    // 0x180aa6941: mov r8, rdi
    r8 = v2922;

    // 0x180aa696c: mov r8, r13
    r8 = v2790;

    // 0x180aa696f: xor r8, rsi
    r8 = v2978;

    // 0x180aa6976: mov rcx, r8
    rcx = v2989;

    // 0x180aa697d: mov r9, r8
    r9 = v2989;

    // 0x180aa69b1: mov r8, r13
    r8 = v2790;

    // 0x180aa69b4: xor r8, rdi
    r8 = v3061;

    // 0x180aa69bb: mov rcx, r8
    rcx = v3072;

    // 0x180aa69c2: mov r9, r8
    r9 = v3072;

    // 0x180aa69cc: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180aa6a32: sub rdx, rax
    rdx = v3199;

    // 0x180aa6a3f: mov r9, r13
    r9 = v2790;

    // 0x180aa6a42: xor r9, rdi
    r9 = v3209;

    // 0x180aa6a49: mov rcx, r9
    rcx = v3220;

    // 0x180aa6a50: mov r8, r9
    r8 = v3220;

    // 0x180aa6a5a: imul rdx, rbp
    rdx = v3201;

    // 0x180aa6a6f: mov r10, r13
    r10 = v2790;

    // 0x180aa6a72: xor r10, r9
    r10 = v3264;

    // 0x180aa6a79: mov rcx, r10
    rcx = v3275;

    // 0x180aa6a80: mov rdi, r10
    rdi = v3275;

    // 0x180aa6a87: shr rdi, cl
    rdi = v3290;

    // 0x180aa6aa1: mov rbx, rcx
    rbx = v3324;

    // 0x180aa6ab3: mov r9, r13
    r9 = v2790;

    // 0x180aa6ab6: xor r9, r8
    r9 = v3344;

    // 0x180aa6abd: mov rcx, r9
    rcx = v3355;

    // 0x180aa6ac4: mov r10, r9
    r10 = v3355;

    // 0x180aa6aea: mov rcx, rbx
    rcx = v3331;

    // 0x180aa6afd: mov r9, r13
    r9 = v2790;

    // 0x180aa6b00: xor r9, r8
    r9 = v3433;

    // 0x180aa6b07: mov rcx, r9
    rcx = v3444;

    // 0x180aa6b0e: mov r10, r9
    r10 = v3444;

    // 0x180aa6b3c: mov rbx, rcx
    rbx = v3525;

    // 0x180aa6b49: mov r9, r13
    r9 = v2790;

    // 0x180aa6b4c: xor r9, r8
    r9 = v3529;

    // 0x180aa6b53: mov rcx, r9
    rcx = v3540;

    // 0x180aa6b5a: mov r10, r9
    r10 = v3540;

    // 0x180aa6b79: add rdx, rax
    rdx = v3249;

    // 0x180aa6ba0: add r14, rdx
    r14 = v3607;

    // 0x180aa6bad: mov rdx, r13
    rdx = v2790;

    // 0x180aa6bb0: xor rdx, rdi
    rdx = v3657;

    // 0x180aa6bb7: mov rcx, rdx
    rcx = v3668;

    // 0x180aa6bbe: mov rsi, rdx
    rsi = v3668;

    // 0x180aa6bd5: mov r10, r13
    r10 = v2790;

    // 0x180aa6bd8: xor r10, r9
    r10 = v3704;

    // 0x180aa6bdf: mov rcx, r10
    rcx = v3715;

    // 0x180aa6be6: mov rdx, r10
    rdx = v3715;

    // 0x180aa6c08: mov r9, r13
    r9 = v2790;

    // 0x180aa6c0b: xor r9, rdi
    r9 = v3766;

    // 0x180aa6c12: mov rcx, r9
    rcx = v3777;

    // 0x180aa6c19: mov r10, r9
    r10 = v3777;

    // 0x180aa6c75: mov rdi, r13
    rdi = v2790;

    // 0x180aa6c78: xor rdi, rsi
    rdi = v3887;

    // 0x180aa6c7f: mov rcx, rdi
    rcx = v3898;

    // 0x180aa6c86: mov r10, rdi
    r10 = v3898;

    // 0x180aa6cb6: mov rdi, rcx
    rdi = v3968;

    // 0x180aa6cc8: xor r13, rax
    r13 = v3988;

    // 0x180aa6ccf: mov rcx, r13
    rcx = v3997;

    // 0x180aa6cd6: mov rsi, r13
    rsi = v3997;

    // 0x180aa6cef: mov rax, rsi
    rax = v4037;

    // 0x180aa6cf5: sub rax, r9
    rax = v4057;

    // 0x180aa6d1d: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180aa6d2c: mov rax, rdx
    rax = v4106;

    // 0x180aa6d2f: xor rax, r10
    rax = t1;

    // 0x180aa6d32: imul rax, r10
    rax = t2;

    // 0x180aa6d36: mov rcx, rax
    rcx = v4119;

    // 0x180aa6d39: shr rcx, 0x3c
    rcx = t3;

    // 0x180aa6d3d: mov rdi, rax
    rdi = v4119;

    // 0x180aa6d40: shr rdi, 0x20
    rdi = t4;

    // 0x180aa6d44: shr rdi, cl
    rdi = t5;

    // 0x180aa6d47: xor rdi, rax
    rdi = t6;

    // 0x180aa6d54: mov rbx, rdx
    rbx = v4106;

    // 0x180aa6d57: xor rbx, r11
    rbx = t7;

    // 0x180aa6d5a: imul rbx, r11
    rbx = t8;

    // 0x180aa6d5e: mov rcx, rbx
    rcx = v4166;

    // 0x180aa6d61: shr rcx, 0x3c
    rcx = t9;

    // 0x180aa6d65: mov rax, rbx
    rax = v4166;

    // 0x180aa6d68: shr rax, 0x20
    rax = t10;

    // 0x180aa6d6c: shr rax, cl
    rax = t11;

    // 0x180aa6d6f: imul rdi, r10
    rdi = t12;

    // 0x180aa6d73: xor rax, rbx
    rax = t13;

    // 0x180aa6d76: imul rax, r11
    rax = t14;

    // 0x180aa6d7a: xor rdi, rax
    rdi = t15;

    // 0x180aa6d87: mov r11, rdx
    r11 = v4106;

    // 0x180aa6d8a: xor r11, r10
    r11 = t16;

    // 0x180aa6d8d: imul r11, r10
    r11 = t17;

    // 0x180aa6d91: mov rcx, r11
    rcx = v4228;

    // 0x180aa6d94: shr rcx, 0x3c
    rcx = t18;

    // 0x180aa6d98: mov rbx, r11
    rbx = v4228;

    // 0x180aa6d9b: shr rbx, 0x20
    rbx = t19;

    // 0x180aa6d9f: shr rbx, cl
    rbx = t20;

    // 0x180aa6dac: xor rcx, rdi
    rcx = t21;

    // 0x180aa6daf: xor rbx, r11
    rbx = t22;

    // 0x180aa6db2: imul rbx, r10
    rbx = t23;

    // 0x180aa6db6: xor rbx, rax
    rbx = t24;

    // 0x180aa6dc3: xor rdi, rbx
    rdi = t25;

    // 0x180aa6dc6: or rdi, rcx
    rdi = t26;

    // 0x180aa6dd3: mov r11, rdx
    r11 = v4106;

    // 0x180aa6dd6: xor r11, r10
    r11 = t27;

    // 0x180aa6dd9: imul r11, r10
    r11 = t28;

    // 0x180aa6ddd: mov rcx, r11
    rcx = v4311;

    // 0x180aa6de0: shr rcx, 0x3c
    rcx = t29;

    // 0x180aa6de4: mov rbx, r11
    rbx = v4311;

    // 0x180aa6de7: shr rbx, 0x20
    rbx = t30;

    // 0x180aa6deb: shr rbx, cl
    rbx = t31;

    // 0x180aa6dee: xor rbx, r11
    rbx = t32;

    // 0x180aa6df1: imul rbx, r10
    rbx = t33;

    // 0x180aa6df5: xor rbx, rax
    rbx = t34;

    // 0x180aa6e02: xor rcx, rbx
    rcx = t35;

    // 0x180aa6e0f: add r10, r14
    r10 = v3649;

    // 0x180aa6e2f: or rcx, rdi
    rcx = t36;

    // 0x180aa6e32: sete r11b
    r11 = t37;

    // 0x180aa6e43: xor rdx, rdi
    rdx = t38;

    // 0x180aa6e46: imul rdx, rdi
    rdx = t39;

    // 0x180aa6e4a: mov rcx, rdx
    rcx = v4445;

    // 0x180aa6e4d: shr rcx, 0x3c
    rcx = t40;

    // 0x180aa6e51: mov r11, rdx
    r11 = v4445;

    // 0x180aa6e54: shr r11, 0x20
    r11 = t41;

    // 0x180aa6e58: shr r11, cl
    r11 = t42;

    // 0x180aa6e5b: xor r11, rdx
    r11 = t43;

    // 0x180aa6e5e: imul r11, rdi
    r11 = t44;

    // 0x180aa6e62: xor r11, rax
    r11 = t45;

    // 0x180aa6e65: mov rax, r11
    rax = v4485;

    // 0x180aa6e68: sub rax, r14
    rax = t46;

    // 0x180aa6e6b: sub rax, r9
    rax = v4494;

    // 0x180aa6e6e: sub rax, rsi
    rax = v4502;

    // 0x180aa6e71: sub rax, rbx
    rax = v4510;

    // 0x180aa6e7e: add rcx, rax
    rcx = t47;

    // 0x180aa6e81: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180aa6e8d: add r10, rbx
    r10 = v4549;

    // 0x180aa6ea1: mov r10, r8
    r10 = v4429;

    // 0x180aa6ea9: add rax, rcx
    rax = v4567;

    // 0x180aa6eb1: mov r13, qword ptr [rsp + 8]
    r13 = v3571;

    // 0x180aa6eb6: or r13, rbp
    r13 = v3192;

    // 0x180aa6ebe: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180aa6ec8: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180aa6ed0: mov rbp, qword ptr [r12 + 0x120]
    rbp = v2058;

    // 0x180aa6ed8: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180aa6f18: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180aa6f1d: add rcx, r9
    rcx = t48;

    // 0x180aa6f20: mov r8, qword ptr [rsp + 0x70]
    r8 = v3135;

    // 0x180aa6f25: mov rax, r8
    rax = v4719;

    // 0x180aa6f2c: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180aa6f31: xor r14, rbp
    r14 = t49;

    // 0x180aa6f34: lea rdx, [r9 + r14]
    rdx = t50;

    // 0x180aa6f38: sub rdx, rax
    rdx = v4736;

    // 0x180aa6f3b: imul rdx, r13
    rdx = v4738;

    // 0x180aa6f3f: sub rcx, rax
    rcx = v4711;

    // 0x180aa6f42: sub rcx, rdx
    rcx = t51;

    // 0x180aa6f45: add rax, rbx
    rax = v4701;

    // 0x180aa6f48: add rax, rdx
    rax = t52;

    // 0x180aa6f4b: mov rdx, qword ptr [rsp + 0x18]
    rdx = v3861;

    // 0x180aa6f50: or rdx, qword ptr [rsp + 0x10]
    rdx = v4396;

    // 0x180aa6f55: or rdx, r10
    rdx = v4579;

    // 0x180aa6f58: mov r10, rdx
    r10 = v4791;

    // 0x180aa6f5b: mov r13, qword ptr [rsp + 0x48]
    r13 = v3968;

    // 0x180aa6f60: or r10, r13
    r10 = v4800;

    // 0x180aa6f67: add rax, rcx
    rax = v4774;

    // 0x180aa6f89: xor rcx, rbp
    rcx = t53;

    // 0x180aa6f8c: sub rsi, rcx
    rsi = t54;

    // 0x180aa6f8f: mov rax, r8
    rax = v4719;

    // 0x180aa6f92: mov r15, r8
    r15 = v4719;

    // 0x180aa6f99: sub rdi, rcx
    rdi = t55;

    // 0x180aa6f9c: add rcx, rax
    rcx = v4851;

    // 0x180aa6f9f: sub rdi, rax
    rdi = v4874;

    // 0x180aa6fa2: sub rsi, rax
    rsi = v4858;

    // 0x180aa6fa5: mov rax, qword ptr [rsp + 8]
    rax = v4613;

    // 0x180aa6faa: imul rdi, rax
    rdi = v4890;

    // 0x180aa6fae: add rcx, rdi
    rcx = t56;

    // 0x180aa6fb1: sub rsi, rdi
    rsi = t57;

    // 0x180aa6fb8: add rsi, rcx
    rsi = v4912;

    // 0x180aa6fc3: or rdx, rax
    rdx = v4906;

    // 0x180aa6fc6: mov rsi, rax
    rsi = v4906;

    // 0x180aa6fc9: mov rax, r8
    rax = v4719;

    // 0x180aa6fcc: or rax, r13
    rax = v4800;

    // 0x180aa6fcf: or rax, rdx
    rax = v4951;

    // 0x180aa6fd2: add r9, qword ptr [r12 + 0xb8]
    r9 = t58;

    // 0x180aa6fda: imul rax, r9
    rax = v4976;

    // 0x180aa6fde: add rax, rbx
    rax = t59;

    // 0x180aa6fe1: mov rdi, qword ptr [rsp + 0x58]
    rdi = v3507;

    // 0x180aa6feb: mov rdx, qword ptr [rsp + 0x20]
    rdx = v3101;

    // 0x180aa6ff4: sub rbp, r14
    rbp = t60;

    // 0x180aa700a: setne al
    rax = t61;

    // 0x180aa700d: or al, bl
    rax = t61;

    // 0x180aa700f: and al, cl
    rax = t62;

    // 0x180aa7014: or rax, r10
    rax = v4802;

    // 0x180aa701b: add rax, r14
    rax = v4729;

    // 0x180aa7046: mov r10, qword ptr [rsp + 0x38]
    r10 = v4536;

    // 0x180aa704b: add rax, r10
    rax = v5117;

    // 0x180aa706b: mov r8, qword ptr [rsp + 0x10]
    r8 = v4396;

    // 0x180aa7070: mov r9, qword ptr [rsp + 0x28]
    r9 = v4429;

    // 0x180aa7075: or r8, r9
    r8 = v5157;

    // 0x180aa707c: add rcx, rdx
    rcx = v5147;

    // 0x180aa7091: add rax, r11
    rax = t63;

    // 0x180aa7098: mov r9, qword ptr [rsp + 0x30]
    r9 = v4631;

    // 0x180aa709d: mov rdx, r10
    rdx = v5117;

    // 0x180aa70b0: add rcx, rax
    rcx = v5217;

    // 0x180aa70bb: mov rcx, rsi
    rcx = v4958;

    // 0x180aa70be: or rcx, r15
    rcx = v5244;

    // 0x180aa70cb: imul rax, rcx
    rax = v5253;

    // 0x180aa70e0: imul rsi, rcx
    rsi = v5261;

    // 0x180aa70f7: sub rsi, rcx
    rsi = v5269;

    // 0x180aa710b: sub rsi, rdx
    rsi = v5287;

    // 0x180aa710e: mov rdi, rsi
    rdi = v5309;

    // 0x180aa7125: add rax, rcx
    rax = v5333;

    // 0x180aa7128: add rax, rdx
    rax = v5341;

    // 0x180aa712b: add rax, rsi
    rax = v5349;

    // 0x180aa7144: pop rbp
    rbp = v2057;

    // 0x1803a3616: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4813;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4932;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v4988;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5075;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v5423;

    // 0x180198970: mov r8, rcx
    r8 = v5423;

    // 0x180198973: imul r8, rax
    r8 = t64;

    // 0x180198977: mov r14, r8
    r14 = v5561;

    // 0x18019897a: shr r14, 0x20
    r14 = t65;

    // 0x18019897e: mov rcx, r8
    rcx = v5561;

    // 0x180198981: shr rcx, 0x3c
    rcx = t66;

    // 0x180198985: shr r14, cl
    r14 = t67;

    // 0x180198988: mov rsi, rdx
    rsi = v5425;

    // 0x18019898b: xor r14, r8
    r14 = t68;

    // 0x18019898e: imul r14, rax
    r14 = t69;

    // 0x180198992: xor r14, rdi
    r14 = t70;

    // 0x18019899f: imul rax, r14
    rax = t71;

    // 0x1801989aa: neg rax
    rax = t72;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t73;

    // 0x1801989c6: neg rax
    rax = t74;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t75;

    // 0x1801989e2: neg rax
    rax = t76;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t77;

    // 0x180198a01: xor r8, rdi
    r8 = t78;

    // 0x180198a04: xor r8, rax
    r8 = t79;

    // 0x180198a11: imul rax, r14
    rax = t80;

    // 0x180198a1c: sub r9, rax
    r9 = t81;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t82;
    *(uint8_t*)0x7fff001fee4e = t83;
    *(uint8_t*)0x7fff001fee4d = t84;
    *(uint8_t*)0x7fff001fee4c = t85;
    *(uint8_t*)0x7fff001fee4b = t86;
    *(uint8_t*)0x7fff001fee4a = t87;
    *(uint8_t*)0x7fff001fee49 = t88;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t89;
    *(uint8_t*)0x7fff001fee7e = t90;
    *(uint8_t*)0x7fff001fee7d = t91;
    *(uint8_t*)0x7fff001fee7c = t92;
    *(uint8_t*)0x7fff001fee7b = t93;
    *(uint8_t*)0x7fff001fee7a = t94;
    *(uint8_t*)0x7fff001fee79 = t95;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t96;
    *(uint8_t*)0x7fff001fee26 = t97;
    *(uint8_t*)0x7fff001fee25 = t98;
    *(uint8_t*)0x7fff001fee24 = t99;
    *(uint8_t*)0x7fff001fee23 = t100;
    *(uint8_t*)0x7fff001fee22 = t101;
    *(uint8_t*)0x7fff001fee21 = t102;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t103;
    *(uint8_t*)0x7fff001feebe = t104;
    *(uint8_t*)0x7fff001feebd = t105;
    *(uint8_t*)0x7fff001feebc = t106;
    *(uint8_t*)0x7fff001feebb = t107;
    *(uint8_t*)0x7fff001feeba = t108;
    *(uint8_t*)0x7fff001feeb9 = t109;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t110;
    *(uint8_t*)0x7fff001feec6 = t111;
    *(uint8_t*)0x7fff001feec5 = t112;
    *(uint8_t*)0x7fff001feec4 = t113;
    *(uint8_t*)0x7fff001feec3 = t114;
    *(uint8_t*)0x7fff001feec2 = t115;
    *(uint8_t*)0x7fff001feec1 = t116;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t117;
    *(uint8_t*)0x7fff001feee6 = t118;
    *(uint8_t*)0x7fff001feee5 = t119;
    *(uint8_t*)0x7fff001feee4 = t120;
    *(uint8_t*)0x7fff001feee3 = t121;
    *(uint8_t*)0x7fff001feee2 = t122;
    *(uint8_t*)0x7fff001feee1 = t123;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t124;
    *(uint8_t*)0x7fff001feefe = t125;
    *(uint8_t*)0x7fff001feefd = t126;
    *(uint8_t*)0x7fff001feefc = t127;
    *(uint8_t*)0x7fff001feefb = t128;
    *(uint8_t*)0x7fff001feefa = t129;
    *(uint8_t*)0x7fff001feef9 = t130;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t131;
    *(uint8_t*)0x7fff001fef0e = t132;
    *(uint8_t*)0x7fff001fef0d = t133;
    *(uint8_t*)0x7fff001fef0c = t134;
    *(uint8_t*)0x7fff001fef0b = t135;
    *(uint8_t*)0x7fff001fef0a = t136;
    *(uint8_t*)0x7fff001fef09 = t137;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t138;
    *(uint8_t*)0x7fff001fef36 = t139;
    *(uint8_t*)0x7fff001fef35 = t140;
    *(uint8_t*)0x7fff001fef34 = t141;
    *(uint8_t*)0x7fff001fef33 = t142;
    *(uint8_t*)0x7fff001fef32 = t143;
    *(uint8_t*)0x7fff001fef31 = t144;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t152;
    *(uint8_t*)0x7fff001fef7e = t153;
    *(uint8_t*)0x7fff001fef7d = t154;
    *(uint8_t*)0x7fff001fef7c = t155;
    *(uint8_t*)0x7fff001fef7b = t156;
    *(uint8_t*)0x7fff001fef7a = t157;
    *(uint8_t*)0x7fff001fef79 = t158;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t159;
    *(uint8_t*)0x7fff001fefbe = t160;
    *(uint8_t*)0x7fff001fefbd = t161;
    *(uint8_t*)0x7fff001fefbc = t162;
    *(uint8_t*)0x7fff001fefbb = t163;
    *(uint8_t*)0x7fff001fefba = t164;
    *(uint8_t*)0x7fff001fefb9 = t165;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b75d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801435c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801435d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180aa68b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180aa69e8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc9d9efbb41e688b5;

    // 0x180aa69f5: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3135;

    // 0x180aa6a08: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7706b64c26b7f1;

    // 0x180aa6a0b: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fedbf = 0x0;

    // 0x180aa6a1c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7706b64c26b7f2;

    // 0x180aa6aa4: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fee1f = 0xa;
    *(uint8_t*)0x7fff001fee1e = 0xe7;
    *(uint8_t*)0x7fff001fee1d = 0x61;
    *(uint8_t*)0x7fff001fee1c = 0xac;
    *(uint8_t*)0x7fff001fee1b = 0x4b;
    *(uint8_t*)0x7fff001fee1a = 0x7d;
    *(uint8_t*)0x7fff001fee19 = 0x35;
    *(uint64_t*)0x7fff001fee18 = v3324;

    // 0x180aa6ae5: mov qword ptr [rsp + 0x68], r8
    *(uint8_t*)0x7fff001fee27 = 0x66;
    *(uint8_t*)0x7fff001fee26 = 0xed;
    *(uint8_t*)0x7fff001fee25 = 0xd;
    *(uint8_t*)0x7fff001fee24 = 0x4a;
    *(uint8_t*)0x7fff001fee23 = 0xa1;
    *(uint8_t*)0x7fff001fee22 = 0x8e;
    *(uint8_t*)0x7fff001fee21 = 0x73;
    *(uint64_t*)0x7fff001fee20 = v3404;

    // 0x180aa6b34: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fee17 = 0xd8;
    *(uint8_t*)0x7fff001fee16 = 0x38;
    *(uint8_t*)0x7fff001fee15 = 0x4d;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0xc0;
    *(uint8_t*)0x7fff001fee12 = 0x11;
    *(uint8_t*)0x7fff001fee11 = 0x57;
    *(uint64_t*)0x7fff001fee10 = v3507;

    // 0x180aa6b6a: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001fedc0 = v3571;

    // 0x180aa6b9a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4216c091d806a8a;

    // 0x180aa6c5c: mov qword ptr [rsp + 0x18], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3861;

    // 0x180aa6ca6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbc6cd9e94c49d740;

    // 0x180aa6cb9: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3968;

    // 0x180aa6cea: mov qword ptr [rsp + 0x50], rsi
    *(uint8_t*)0x7fff001fee0f = 0xee;
    *(uint8_t*)0x7fff001fee0e = 0x65;
    *(uint8_t*)0x7fff001fee0d = 0xb5;
    *(uint8_t*)0x7fff001fee0c = 0x3b;
    *(uint8_t*)0x7fff001fee0b = 0xb1;
    *(uint8_t*)0x7fff001fee0a = 0xcf;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4037;

    // 0x180aa6d16: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa12ddd1e8fa98f00;

    // 0x180aa6e23: mov qword ptr [rsp + 0x10], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4396;

    // 0x180aa6e85: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fedf7 = 0x4d;
    *(uint8_t*)0x7fff001fedf6 = 0xb9;
    *(uint8_t*)0x7fff001fedf5 = 0x58;
    *(uint8_t*)0x7fff001fedf4 = 0x84;
    *(uint8_t*)0x7fff001fedf3 = 0x27;
    *(uint8_t*)0x7fff001fedf2 = 0xc4;
    *(uint8_t*)0x7fff001fedf1 = 0xdb;
    *(uint64_t*)0x7fff001fedf0 = v4536;

    // 0x180aa6ea4: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4429;

    // 0x180aa6eac: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fedff = 0x78;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0xa;
    *(uint8_t*)0x7fff001fedfc = 0x9b;
    *(uint8_t*)0x7fff001fedfb = 0x13;
    *(uint8_t*)0x7fff001fedfa = 0x7;
    *(uint8_t*)0x7fff001fedf9 = 0xf;
    *(uint64_t*)0x7fff001fedf8 = v4592;

    // 0x180aa6eb9: mov qword ptr [rsp + 8], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4613;

    // 0x180aa6ec3: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v4631;

    // 0x180aa6ee0: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v4592;

    // 0x180aa6eee: mov qword ptr [rsp + 0x20], r15
    *(uint8_t*)0x7fff001feddf = 0x7f;
    *(uint8_t*)0x7fff001fedde = 0x8b;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0x9c;
    *(uint8_t*)0x7fff001feddb = 0xa7;
    *(uint8_t*)0x7fff001fedda = 0xd6;
    *(uint8_t*)0x7fff001fedd9 = 0x8b;
    *(uint64_t*)0x7fff001fedd8 = v3101;

    // 0x180aa6f6a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v4813;

    // 0x180aa6fbb: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t173;
    *(uint8_t*)0x7fff001feec6 = t174;
    *(uint8_t*)0x7fff001feec5 = t175;
    *(uint8_t*)0x7fff001feec4 = t176;
    *(uint8_t*)0x7fff001feec3 = t177;
    *(uint8_t*)0x7fff001feec2 = t178;
    *(uint8_t*)0x7fff001feec1 = t179;
    *(uint64_t*)0x7fff001feec0 = v4932;

    // 0x180aa7002: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t180;
    *(uint8_t*)0x7fff001feefe = t181;
    *(uint8_t*)0x7fff001feefd = t182;
    *(uint8_t*)0x7fff001feefc = t183;
    *(uint8_t*)0x7fff001feefb = t184;
    *(uint8_t*)0x7fff001feefa = t185;
    *(uint8_t*)0x7fff001feef9 = t186;
    *(uint64_t*)0x7fff001feef8 = v4988;

    // 0x180aa701e: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
    *(uint64_t*)0x7fff001fef60 = v5075;

    // 0x180aa707f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5170;

    // 0x180aa70b3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5225;

    // 0x1803a3619: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a361e;

    // 0x1803a3626: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a362b;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t194;
    *(uint8_t*)0x7fff001feff6 = t195;
    *(uint8_t*)0x7fff001feff5 = t196;
    *(uint8_t*)0x7fff001feff4 = t197;
    *(uint8_t*)0x7fff001feff3 = t198;
    *(uint8_t*)0x7fff001feff2 = t199;
    *(uint8_t*)0x7fff001feff1 = t200;
    *(uint64_t*)0x7fff001feff0 = v5431;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t201;
    *(uint8_t*)0x7fff001fefee = t202;
    *(uint8_t*)0x7fff001fefed = t203;
    *(uint8_t*)0x7fff001fefec = t204;
    *(uint8_t*)0x7fff001fefeb = t205;
    *(uint8_t*)0x7fff001fefea = t206;
    *(uint8_t*)0x7fff001fefe9 = t207;
    *(uint64_t*)0x7fff001fefe8 = v5435;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t208;
    *(uint8_t*)0x7fff001fefe6 = t209;
    *(uint8_t*)0x7fff001fefe5 = t210;
    *(uint8_t*)0x7fff001fefe4 = t211;
    *(uint8_t*)0x7fff001fefe3 = t212;
    *(uint8_t*)0x7fff001fefe2 = t213;
    *(uint8_t*)0x7fff001fefe1 = t214;
    *(uint64_t*)0x7fff001fefe0 = v5451;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t215;
    *(uint8_t*)0x7fff001fefde = t216;
    *(uint8_t*)0x7fff001fefdd = t217;
    *(uint8_t*)0x7fff001fefdc = t218;
    *(uint8_t*)0x7fff001fefdb = t219;
    *(uint8_t*)0x7fff001fefda = t220;
    *(uint8_t*)0x7fff001fefd9 = t221;
    *(uint64_t*)0x7fff001fefd8 = v5409;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t222;
    *(uint8_t*)0x7fff001fefd6 = t223;
    *(uint8_t*)0x7fff001fefd5 = t224;
    *(uint8_t*)0x7fff001fefd4 = t225;
    *(uint8_t*)0x7fff001fefd3 = t226;
    *(uint8_t*)0x7fff001fefd2 = t227;
    *(uint8_t*)0x7fff001fefd1 = t228;
    *(uint64_t*)0x7fff001fefd0 = v5443;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t247;
    *(uint8_t*)0x0 = t247;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t248;
    *(uint8_t*)0x0 = t248;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t249;
    *(uint8_t*)0x0 = t249;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;
```
