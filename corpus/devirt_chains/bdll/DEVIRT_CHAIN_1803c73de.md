# Devirtualized pseudocode — chain bdll_1803c73de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c73de` |
| seed | `0xe36f2b9c50487cc1` |
| insns_emulated | `3268` |
| expected_insns | `541` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8ff20a450654ee82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 582 |
| raw mem_writes | 6165 |
| stmts after lifting | 1613 |
| constant-only writes before fold | 1021 |
| constant-only writes after fold  | 1021 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 537 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x8ff20a450654da20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x20835ea651ece96a
   rsp = 0x7fff001fef18
   rip = 0x8ff20a450654ee84
```

## CSE common sub-expressions

```
    t1 = (v4841 ^ v4849)
    t2 = (v4851 - v4858)
    t3 = -(v4922)
    t4 = (v4943 - v4939)
    t5 = (v4963 + v4922)
    t6 = (v5023 ^ v4849)
    t7 = (v5062 - v5053)
    t8 = (v5095 ^ v5060)
    t9 = (v5103 - v5076)
   t10 = -(v5076)
   t11 = (v5076 + v5118)
   t12 = (v5124 - v5118)
   t13 = (v5575 * v5573)
   t14 = (v5581 >> 0x20)
   t15 = (v5590 >> 0x3c)
   t16 = (v5583 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t17 = (v5599 ^ v5577)
   t18 = (v5610 * v5573)
   t19 = (v5617 ^ v5567)
   t20 = (v5654 * v5621)
   t21 = -(v5656)
   t22 = (v5672 * v5621)
   t23 = -(v5674)
   t24 = (v5571 * v5621)
   t25 = -(v5707)
   t26 = (v5719 * v5621)
   t27 = (v5725 ^ v5567)
   t28 = (v5727 ^ v5721)
   t29 = (v5606 * v5621)
   t30 = (v5745 - v5741)
   t31 = extract<63:56>(v2059)
   t32 = extract<55:48>(v2059)
   t33 = extract<47:40>(v2059)
   t34 = extract<39:32>(v2059)
   t35 = extract<31:24>(v2059)
   t36 = extract<23:16>(v2059)
   t37 = extract<15:8>(v2059)
   t38 = extract<63:56>(v2050)
   t39 = extract<55:48>(v2050)
   t40 = extract<47:40>(v2050)
   t41 = extract<39:32>(v2050)
   t42 = extract<31:24>(v2050)
   t43 = extract<23:16>(v2050)
   t44 = extract<15:8>(v2050)
   t45 = extract<63:56>(v2056)
   t46 = extract<55:48>(v2056)
   t47 = extract<47:40>(v2056)
   t48 = extract<39:32>(v2056)
   t49 = extract<31:24>(v2056)
   t50 = extract<23:16>(v2056)
   t51 = extract<15:8>(v2056)
   t52 = extract<63:56>(v2048)
   t53 = extract<55:48>(v2048)
   t54 = extract<47:40>(v2048)
   t55 = extract<39:32>(v2048)
   t56 = extract<31:24>(v2048)
   t57 = extract<23:16>(v2048)
   t58 = extract<15:8>(v2048)
   t59 = extract<63:56>(v2049)
   t60 = extract<55:48>(v2049)
   t61 = extract<47:40>(v2049)
   t62 = extract<39:32>(v2049)
   t63 = extract<31:24>(v2049)
   t64 = extract<23:16>(v2049)
   t65 = extract<15:8>(v2049)
   t66 = extract<63:56>(v2055)
   t67 = extract<55:48>(v2055)
   t68 = extract<47:40>(v2055)
   t69 = extract<39:32>(v2055)
   t70 = extract<31:24>(v2055)
   t71 = extract<23:16>(v2055)
   t72 = extract<15:8>(v2055)
   t73 = extract<63:56>(v2054)
   t74 = extract<55:48>(v2054)
   t75 = extract<47:40>(v2054)
   t76 = extract<39:32>(v2054)
   t77 = extract<31:24>(v2054)
   t78 = extract<23:16>(v2054)
   t79 = extract<15:8>(v2054)
   t80 = extract<63:56>(v2051)
   t81 = extract<55:48>(v2051)
   t82 = extract<47:40>(v2051)
   t83 = extract<39:32>(v2051)
   t84 = extract<31:24>(v2051)
   t85 = extract<23:16>(v2051)
   t86 = extract<15:8>(v2051)
   t87 = extract<63:56>(v2247)
   t88 = extract<55:48>(v2247)
   t89 = extract<47:40>(v2247)
   t90 = extract<39:32>(v2247)
   t91 = extract<31:24>(v2247)
   t92 = extract<23:16>(v2247)
   t93 = extract<15:8>(v2247)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2053)
  t102 = extract<55:48>(v2053)
  t103 = extract<47:40>(v2053)
  t104 = extract<39:32>(v2053)
  t105 = extract<31:24>(v2053)
  t106 = extract<23:16>(v2053)
  t107 = extract<15:8>(v2053)
  t108 = extract<63:56>(v2057)
  t109 = extract<55:48>(v2057)
  t110 = extract<47:40>(v2057)
  t111 = extract<39:32>(v2057)
  t112 = extract<31:24>(v2057)
  t113 = extract<23:16>(v2057)
  t114 = extract<15:8>(v2057)
  t115 = extract<63:56>(v4306)
  t116 = extract<55:48>(v4306)
  t117 = extract<47:40>(v4306)
  t118 = extract<39:32>(v4306)
  t119 = extract<31:24>(v4306)
  t120 = extract<23:16>(v4306)
  t121 = extract<15:8>(v4306)
  t122 = extract<63:56>(v4319)
  t123 = extract<55:48>(v4319)
  t124 = extract<47:40>(v4319)
  t125 = extract<39:32>(v4319)
  t126 = extract<31:24>(v4319)
  t127 = extract<23:16>(v4319)
  t128 = extract<15:8>(v4319)
  t129 = extract<63:56>(v4332)
  t130 = extract<55:48>(v4332)
  t131 = extract<47:40>(v4332)
  t132 = extract<39:32>(v4332)
  t133 = extract<31:24>(v4332)
  t134 = extract<23:16>(v4332)
  t135 = extract<15:8>(v4332)
  t136 = extract<63:56>(v4345)
  t137 = extract<55:48>(v4345)
  t138 = extract<47:40>(v4345)
  t139 = extract<39:32>(v4345)
  t140 = extract<31:24>(v4345)
  t141 = extract<23:16>(v4345)
  t142 = extract<15:8>(v4345)
  t143 = extract<63:56>(v4872)
  t144 = extract<55:48>(v4872)
  t145 = extract<47:40>(v4872)
  t146 = extract<39:32>(v4872)
  t147 = extract<31:24>(v4872)
  t148 = extract<23:16>(v4872)
  t149 = extract<15:8>(v4872)
  t150 = extract<63:56>(v4971)
  t151 = extract<55:48>(v4971)
  t152 = extract<47:40>(v4971)
  t153 = extract<39:32>(v4971)
  t154 = extract<31:24>(v4971)
  t155 = extract<23:16>(v4971)
  t156 = extract<15:8>(v4971)
  t157 = extract<63:56>(v5152)
  t158 = extract<55:48>(v5152)
  t159 = extract<47:40>(v5152)
  t160 = extract<39:32>(v5152)
  t161 = extract<31:24>(v5152)
  t162 = extract<23:16>(v5152)
  t163 = extract<15:8>(v5152)
  t164 = extract<63:56>(v5407)
  t165 = extract<55:48>(v5407)
  t166 = extract<47:40>(v5407)
  t167 = extract<39:32>(v5407)
  t168 = extract<31:24>(v5407)
  t169 = extract<23:16>(v5407)
  t170 = extract<15:8>(v5407)
  t171 = extract<63:56>(v5411)
  t172 = extract<55:48>(v5411)
  t173 = extract<47:40>(v5411)
  t174 = extract<39:32>(v5411)
  t175 = extract<31:24>(v5411)
  t176 = extract<23:16>(v5411)
  t177 = extract<15:8>(v5411)
  t178 = extract<63:56>(v5431)
  t179 = extract<55:48>(v5431)
  t180 = extract<47:40>(v5431)
  t181 = extract<39:32>(v5431)
  t182 = extract<31:24>(v5431)
  t183 = extract<23:16>(v5431)
  t184 = extract<15:8>(v5431)
  t185 = extract<63:56>(v5427)
  t186 = extract<55:48>(v5427)
  t187 = extract<47:40>(v5427)
  t188 = extract<39:32>(v5427)
  t189 = extract<31:24>(v5427)
  t190 = extract<23:16>(v5427)
  t191 = extract<15:8>(v5427)
  t192 = extract<63:56>(v5385)
  t193 = extract<55:48>(v5385)
  t194 = extract<47:40>(v5385)
  t195 = extract<39:32>(v5385)
  t196 = extract<31:24>(v5385)
  t197 = extract<23:16>(v5385)
  t198 = extract<15:8>(v5385)
  t199 = extract<63:56>(v5441)
  t200 = extract<55:48>(v5441)
  t201 = extract<47:40>(v5441)
  t202 = extract<39:32>(v5441)
  t203 = extract<31:24>(v5441)
  t204 = extract<23:16>(v5441)
  t205 = extract<15:8>(v5441)
  t206 = extract<63:56>(v5419)
  t207 = extract<55:48>(v5419)
  t208 = extract<47:40>(v5419)
  t209 = extract<39:32>(v5419)
  t210 = extract<31:24>(v5419)
  t211 = extract<23:16>(v5419)
  t212 = extract<15:8>(v5419)
  t213 = extract<63:56>(v5569)
  t214 = extract<55:48>(v5569)
  t215 = extract<47:40>(v5569)
  t216 = extract<39:32>(v5569)
  t217 = extract<31:24>(v5569)
  t218 = extract<23:16>(v5569)
  t219 = extract<15:8>(v5569)
  t220 = extract<63:56>(v5690)
  t221 = extract<55:48>(v5690)
  t222 = extract<47:40>(v5690)
  t223 = extract<39:32>(v5690)
  t224 = extract<31:24>(v5690)
  t225 = extract<23:16>(v5690)
  t226 = extract<15:8>(v5690)
  t227 = extract<63:56>(v5741)
  t228 = extract<55:48>(v5741)
  t229 = extract<47:40>(v5741)
  t230 = extract<39:32>(v5741)
  t231 = extract<31:24>(v5741)
  t232 = extract<23:16>(v5741)
  t233 = extract<15:8>(v5741)
  t234 = extract<7:0>(v5758)
  t235 = (0x2 * extract<7:0>(v5758))
  t236 = (0x3 * extract<7:0>(v5758))
  t237 = (0x4 * extract<7:0>(v5758))
  t238 = (0x5 * extract<7:0>(v5758))
  t239 = (0x6 * extract<7:0>(v5758))
  t240 = (0x7 * extract<7:0>(v5758))
  t241 = (0x8 * extract<7:0>(v5758))
  t242 = (0x9 * extract<7:0>(v5758))
  t243 = (0xa * extract<7:0>(v5758))
  t244 = (0xb * extract<7:0>(v5758))
  t245 = (0xc * extract<7:0>(v5758))
  t246 = (0xd * extract<7:0>(v5758))
  t247 = (0xe * extract<7:0>(v5758))
  t248 = (0xf * extract<7:0>(v5758))
  t249 = (0x10 * extract<7:0>(v5758))
  t250 = (0x11 * extract<7:0>(v5758))
  t251 = (0x12 * extract<7:0>(v5758))
  t252 = (0x13 * extract<7:0>(v5758))
  t253 = (0x14 * extract<7:0>(v5758))
  t254 = (0x15 * extract<7:0>(v5758))
  t255 = (0x16 * extract<7:0>(v5758))
  t256 = (0x17 * extract<7:0>(v5758))
  t257 = (0x18 * extract<7:0>(v5758))
  t258 = (0x19 * extract<7:0>(v5758))
  t259 = (0x1a * extract<7:0>(v5758))
  t260 = (0x1b * extract<7:0>(v5758))
  t261 = (0x1c * extract<7:0>(v5758))
  t262 = (0x1d * extract<7:0>(v5758))
  t263 = (0x1e * extract<7:0>(v5758))
  t264 = (0x1f * extract<7:0>(v5758))
  t265 = (0x20 * extract<7:0>(v5758))
  t266 = (0x21 * extract<7:0>(v5758))
  t267 = (0x22 * extract<7:0>(v5758))
  t268 = (0x23 * extract<7:0>(v5758))
  t269 = (0x24 * extract<7:0>(v5758))
  t270 = (0x25 * extract<7:0>(v5758))
  t271 = (0x26 * extract<7:0>(v5758))
  t272 = (0x27 * extract<7:0>(v5758))
  t273 = (0x28 * extract<7:0>(v5758))
  t274 = (0x29 * extract<7:0>(v5758))
  t275 = (0x2a * extract<7:0>(v5758))
  t276 = (0x2b * extract<7:0>(v5758))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d8527c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816f30b9: mov rbp, rsp
    rbp = v2770;

    // 0x1816f30c3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1816f30cf: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1816f30d7: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1816f3138: mov r13, rcx
    r13 = v2908;

    // 0x1816f3145: mov rdx, r14
    rdx = v2805;

    // 0x1816f3148: xor rdx, rax
    rdx = v2912;

    // 0x1816f314f: mov rcx, rdx
    rcx = v2923;

    // 0x1816f3156: mov rsi, rdx
    rsi = v2923;

    // 0x1816f3167: mov r15, rsi
    r15 = v2959;

    // 0x1816f3174: mov rdx, r14
    rdx = v2805;

    // 0x1816f3177: xor rdx, rsi
    rdx = v2965;

    // 0x1816f317e: mov rcx, rdx
    rcx = v2976;

    // 0x1816f3185: mov rax, rdx
    rax = v2976;

    // 0x1816f319c: mov r8, r14
    r8 = v2805;

    // 0x1816f319f: xor r8, rdi
    r8 = v3012;

    // 0x1816f31a6: mov rcx, r8
    rcx = v3023;

    // 0x1816f31ad: mov rdx, r8
    rdx = v3023;

    // 0x1816f31cc: mov r8, r14
    r8 = v2805;

    // 0x1816f31cf: xor r8, rdi
    r8 = v3067;

    // 0x1816f31d6: mov rcx, r8
    rcx = v3078;

    // 0x1816f31dd: mov rsi, r8
    rsi = v3078;

    // 0x1816f31f4: mov r10, r14
    r10 = v2805;

    // 0x1816f31f7: xor r10, r8
    r10 = v3114;

    // 0x1816f31fe: mov rcx, r10
    rcx = v3125;

    // 0x1816f3205: mov rbx, r10
    rbx = v3125;

    // 0x1816f3298: mov r9, rdi
    r9 = v3331;

    // 0x1816f32a9: mov rdx, r14
    rdx = v2805;

    // 0x1816f32ac: xor rdx, rdi
    rdx = v3351;

    // 0x1816f32b3: mov rcx, rdx
    rcx = v3362;

    // 0x1816f32ba: mov rsi, rdx
    rsi = v3362;

    // 0x1816f32d1: mov r10, r14
    r10 = v2805;

    // 0x1816f32d4: xor r10, r8
    r10 = v3398;

    // 0x1816f32db: mov rcx, r10
    rcx = v3409;

    // 0x1816f32e2: mov rdx, r10
    rdx = v3409;

    // 0x1816f3304: mov r8, r14
    r8 = v2805;

    // 0x1816f3307: xor r8, rdi
    r8 = v3460;

    // 0x1816f330e: mov rcx, r8
    rcx = v3471;

    // 0x1816f3315: mov r10, r8
    r10 = v3471;

    // 0x1816f3347: mov r15, qword ptr [rbp - 0x20]
    r15 = v2807;

    // 0x1816f334e: mov r9, r13
    r9 = v2910;

    // 0x1816f3369: sub r13, rax
    r13 = v3575;

    // 0x1816f336c: imul r13, rdi
    r13 = v3577;

    // 0x1816f3380: mov rdi, r14
    rdi = v2805;

    // 0x1816f3383: xor rdi, rsi
    rdi = v3598;

    // 0x1816f338a: mov rcx, rdi
    rcx = v3609;

    // 0x1816f3391: mov r8, rdi
    r8 = v3609;

    // 0x1816f33be: mov r8, rdi
    r8 = v3682;

    // 0x1816f33cb: mov r10, r14
    r10 = v2805;

    // 0x1816f33ce: xor r10, rdi
    r10 = v3686;

    // 0x1816f33d5: mov rcx, r10
    rcx = v3697;

    // 0x1816f33dc: mov r9, r12
    r9 = v2673;

    // 0x1816f33df: mov r12, r10
    r12 = v3697;

    // 0x1816f3401: add r13, rax
    r13 = v3585;

    // 0x1816f3404: mov rax, r12
    rax = v3759;

    // 0x1816f3425: mov r10, r14
    r10 = v2805;

    // 0x1816f3428: xor r10, rax
    r10 = v3798;

    // 0x1816f342f: mov rcx, r10
    rcx = v3809;

    // 0x1816f3436: mov rdx, r10
    rdx = v3809;

    // 0x1816f344d: sub rsi, rdi
    rsi = v3840;

    // 0x1816f3461: mov rbx, r14
    rbx = v2805;

    // 0x1816f3464: xor rbx, r10
    rbx = v3867;

    // 0x1816f346b: mov rcx, rbx
    rcx = v3878;

    // 0x1816f3472: mov rax, rbx
    rax = v3878;

    // 0x1816f3490: mov rbx, r14
    rbx = v2805;

    // 0x1816f3493: mov r8, r14
    r8 = v2805;

    // 0x1816f3496: xor rbx, r10
    rbx = v3925;

    // 0x1816f349d: mov rcx, rbx
    rcx = v3938;

    // 0x1816f34a4: mov r14, rbx
    r14 = v3938;

    // 0x1816f34f4: mov r10, r8
    r10 = v3929;

    // 0x1816f34f7: mov r15, r8
    r15 = v3929;

    // 0x1816f34fe: xor r10, rdx
    r10 = v4038;

    // 0x1816f3505: mov rcx, r10
    rcx = v4062;

    // 0x1816f350c: mov r14, r10
    r14 = v4062;

    // 0x1816f353f: xor r15, r14
    r15 = v4135;

    // 0x1816f3546: mov rcx, r15
    rcx = v4144;

    // 0x1816f354d: mov r8, r15
    r8 = v4144;

    // 0x1816f356a: mov rax, r8
    rax = v4204;

    // 0x1816f3570: sub rax, rdi
    rax = v4213;

    // 0x1816f3573: sub rax, rsi
    rax = v4221;

    // 0x1816f3583: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1816f358d: add r13, rdi
    r13 = v4260;

    // 0x1816f3590: add r13, rsi
    r13 = v4268;

    // 0x1816f35a4: add r10, rcx
    r10 = v4286;

    // 0x1816f35a7: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x1816f35af: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x1816f35b7: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x1816f35c2: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x1816f35cd: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2234;

    // 0x1816f35d1: mov r14, r9
    r14 = v3710;

    // 0x1816f35df: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2876;

    // 0x1816f35e7: mov rcx, rsi
    rcx = v4377;

    // 0x1816f35ff: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x1816f3623: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4425;

    // 0x1816f363a: mov rbx, rsi
    rbx = v4377;

    // 0x1816f364c: mov rax, rbx
    rax = v4491;

    // 0x1816f3653: or rax, r9
    rax = v4458;

    // 0x1816f3695: add rax, r9
    rax = v4588;

    // 0x1816f369c: add rax, rcx
    rax = v4570;

    // 0x1816f36b4: mov rax, qword ptr [rbp - 0x38]
    rax = v3169;

    // 0x1816f36c8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3730;

    // 0x1816f36da: sub r8, rcx
    r8 = v4686;

    // 0x1816f36ea: mov rdx, rax
    rdx = v4704;

    // 0x1816f3706: add rsi, rcx
    rsi = v4720;

    // 0x1816f3709: mov r12, qword ptr [rbp - 0x90]
    r12 = v3557;

    // 0x1816f3710: imul rsi, r12
    rsi = v4722;

    // 0x1816f3728: sub rcx, rbx
    rcx = v4736;

    // 0x1816f3738: mov rax, qword ptr [rbp - 0x78]
    rax = v4012;

    // 0x1816f3740: sub rcx, r9
    rcx = v4758;

    // 0x1816f3750: mov r10, qword ptr [rbp - 0x48]
    r10 = v4175;

    // 0x1816f3760: or r10, rax
    r10 = v4776;

    // 0x1816f376d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x1816f3781: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4345;

    // 0x1816f3785: xor rdx, rcx
    rdx = t1;

    // 0x1816f3788: mov rax, qword ptr [rbp - 0x58]
    rax = v4306;

    // 0x1816f378c: sub rdx, rax
    rdx = t2;

    // 0x1816f3793: add rdx, rax
    rdx = v4858;

    // 0x1816f3796: mov r11, qword ptr [rbp - 0x30]
    r11 = v3710;

    // 0x1816f379e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3273;

    // 0x1816f37ac: mov rax, qword ptr [rbp - 0x98]
    rax = v3302;

    // 0x1816f37b6: mov rdx, r15
    rdx = v4669;

    // 0x1816f37b9: or rdx, r12
    rdx = v4730;

    // 0x1816f37bc: mov r12, qword ptr [rbp - 8]
    r12 = v4625;

    // 0x1816f37c0: mov r15, qword ptr [rbp - 0x60]
    r15 = v4319;

    // 0x1816f37c4: sub r12, r15
    r12 = t3;

    // 0x1816f37ca: imul rax, r12
    rax = v4924;

    // 0x1816f37ce: sub r13, r15
    r13 = t3;

    // 0x1816f37d1: sub r13, rax
    r13 = t4;

    // 0x1816f37d8: add r13, rax
    r13 = v4939;

    // 0x1816f37db: add r13, r15
    r13 = t5;

    // 0x1816f37ef: mov r11, r8
    r11 = v4830;

    // 0x1816f37f2: mov rax, qword ptr [rbp - 0x70]
    rax = v3929;

    // 0x1816f3813: mov rax, qword ptr [rbp - 0x28]
    rax = v3331;

    // 0x1816f381b: add r13, r15
    r13 = v4992;

    // 0x1816f381e: add r15, r12
    r15 = v5023;

    // 0x1816f3821: xor r12, rcx
    r12 = t6;

    // 0x1816f3824: mov r8, rcx
    r8 = v4849;

    // 0x1816f3827: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4332;

    // 0x1816f382b: sub rcx, r12
    rcx = t7;

    // 0x1816f3832: add rcx, r12
    rcx = v5053;

    // 0x1816f384f: xor rax, r8
    rax = t8;

    // 0x1816f3852: sub rax, rcx
    rax = t9;

    // 0x1816f3855: imul rax, rdx
    rax = v5110;

    // 0x1816f3859: mov r8, qword ptr [rbp - 8]
    r8 = v4625;

    // 0x1816f385d: sub r8, rcx
    r8 = t10;

    // 0x1816f3860: add rcx, rax
    rcx = t11;

    // 0x1816f3863: sub r8, rax
    r8 = t12;

    // 0x1816f386a: add r8, rcx
    r8 = v5132;

    // 0x1816f386d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3710;

    // 0x1816f3888: imul rax, rdx
    rax = v5183;

    // 0x1816f38a6: add r15, rdx
    r15 = v5225;

    // 0x1816f38a9: mov r12, rcx
    r12 = v5160;

    // 0x1816f38b3: mov rax, qword ptr [rbp - 0x38]
    rax = v3169;

    // 0x1816f38bb: add rax, qword ptr [rbp - 0x10]
    rax = v5256;

    // 0x1816f38bf: mov rcx, rax
    rcx = v5264;

    // 0x1816f38cf: add rax, qword ptr [rbp - 0x40]
    rax = v5276;

    // 0x1816f38ea: add rsi, rax
    rsi = v4732;

    // 0x1816f38ed: add rsi, rbx
    rsi = v5309;

    // 0x1816f38f0: add rsi, r9
    rsi = v5317;

    // 0x1816f38f3: add rsi, r14
    rsi = v5325;

    // 0x1816f390e: pop rbp
    rbp = v2057;

    // 0x1803fff21: mov rsp, r12
    rsp = v5241;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4872;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4971;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5152;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v5233;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v5401;

    // 0x1801a268a: mov rax, rcx
    rax = v5399;

    // 0x1801a26a1: mov r8, rbx
    r8 = v5567;

    // 0x1801a26a4: imul r8, rdx
    r8 = t13;

    // 0x1801a26a8: mov r13, r8
    r13 = v5577;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t14;

    // 0x1801a26af: mov rcx, r8
    rcx = v5577;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t15;

    // 0x1801a26b6: shr r13, cl
    r13 = t16;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t17;

    // 0x1801a26d0: imul r13, rdx
    r13 = t18;

    // 0x1801a26d4: xor r13, rbx
    r13 = t19;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t20;

    // 0x1801a2706: neg rax
    rax = t21;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t22;

    // 0x1801a2722: neg rax
    rax = t23;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t24;

    // 0x1801a2739: mov rdx, r9
    rdx = v5690;

    // 0x1801a273c: neg rdx
    rdx = t25;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t26;

    // 0x1801a275b: xor rsi, rbx
    rsi = t27;

    // 0x1801a275e: xor rsi, rax
    rsi = t28;

    // 0x1801a2761: imul r10, r13
    r10 = t29;

    // 0x1801a2774: sub rax, r10
    rax = t30;

    // 0x1801a2777: mov r8, rsi
    r8 = v5734;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t31;
    *(uint8_t*)0x7fff001fee4e = t32;
    *(uint8_t*)0x7fff001fee4d = t33;
    *(uint8_t*)0x7fff001fee4c = t34;
    *(uint8_t*)0x7fff001fee4b = t35;
    *(uint8_t*)0x7fff001fee4a = t36;
    *(uint8_t*)0x7fff001fee49 = t37;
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
    *(uint8_t*)0x7fff001fee7f = t38;
    *(uint8_t*)0x7fff001fee7e = t39;
    *(uint8_t*)0x7fff001fee7d = t40;
    *(uint8_t*)0x7fff001fee7c = t41;
    *(uint8_t*)0x7fff001fee7b = t42;
    *(uint8_t*)0x7fff001fee7a = t43;
    *(uint8_t*)0x7fff001fee79 = t44;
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
    *(uint8_t*)0x7fff001fee27 = t45;
    *(uint8_t*)0x7fff001fee26 = t46;
    *(uint8_t*)0x7fff001fee25 = t47;
    *(uint8_t*)0x7fff001fee24 = t48;
    *(uint8_t*)0x7fff001fee23 = t49;
    *(uint8_t*)0x7fff001fee22 = t50;
    *(uint8_t*)0x7fff001fee21 = t51;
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
    *(uint8_t*)0x7fff001feebf = t52;
    *(uint8_t*)0x7fff001feebe = t53;
    *(uint8_t*)0x7fff001feebd = t54;
    *(uint8_t*)0x7fff001feebc = t55;
    *(uint8_t*)0x7fff001feebb = t56;
    *(uint8_t*)0x7fff001feeba = t57;
    *(uint8_t*)0x7fff001feeb9 = t58;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t59;
    *(uint8_t*)0x7fff001feec6 = t60;
    *(uint8_t*)0x7fff001feec5 = t61;
    *(uint8_t*)0x7fff001feec4 = t62;
    *(uint8_t*)0x7fff001feec3 = t63;
    *(uint8_t*)0x7fff001feec2 = t64;
    *(uint8_t*)0x7fff001feec1 = t65;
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
    *(uint8_t*)0x7fff001feee7 = t66;
    *(uint8_t*)0x7fff001feee6 = t67;
    *(uint8_t*)0x7fff001feee5 = t68;
    *(uint8_t*)0x7fff001feee4 = t69;
    *(uint8_t*)0x7fff001feee3 = t70;
    *(uint8_t*)0x7fff001feee2 = t71;
    *(uint8_t*)0x7fff001feee1 = t72;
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
    *(uint8_t*)0x7fff001feeff = t73;
    *(uint8_t*)0x7fff001feefe = t74;
    *(uint8_t*)0x7fff001feefd = t75;
    *(uint8_t*)0x7fff001feefc = t76;
    *(uint8_t*)0x7fff001feefb = t77;
    *(uint8_t*)0x7fff001feefa = t78;
    *(uint8_t*)0x7fff001feef9 = t79;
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
    *(uint8_t*)0x7fff001fef0f = t80;
    *(uint8_t*)0x7fff001fef0e = t81;
    *(uint8_t*)0x7fff001fef0d = t82;
    *(uint8_t*)0x7fff001fef0c = t83;
    *(uint8_t*)0x7fff001fef0b = t84;
    *(uint8_t*)0x7fff001fef0a = t85;
    *(uint8_t*)0x7fff001fef09 = t86;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t87;
    *(uint8_t*)0x7fff001fef36 = t88;
    *(uint8_t*)0x7fff001fef35 = t89;
    *(uint8_t*)0x7fff001fef34 = t90;
    *(uint8_t*)0x7fff001fef33 = t91;
    *(uint8_t*)0x7fff001fef32 = t92;
    *(uint8_t*)0x7fff001fef31 = t93;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t94;
    *(uint8_t*)0x7fff001fef66 = t95;
    *(uint8_t*)0x7fff001fef65 = t96;
    *(uint8_t*)0x7fff001fef64 = t97;
    *(uint8_t*)0x7fff001fef63 = t98;
    *(uint8_t*)0x7fff001fef62 = t99;
    *(uint8_t*)0x7fff001fef61 = t100;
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
    *(uint8_t*)0x7fff001fef7f = t101;
    *(uint8_t*)0x7fff001fef7e = t102;
    *(uint8_t*)0x7fff001fef7d = t103;
    *(uint8_t*)0x7fff001fef7c = t104;
    *(uint8_t*)0x7fff001fef7b = t105;
    *(uint8_t*)0x7fff001fef7a = t106;
    *(uint8_t*)0x7fff001fef79 = t107;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t108;
    *(uint8_t*)0x7fff001fefbe = t109;
    *(uint8_t*)0x7fff001fefbd = t110;
    *(uint8_t*)0x7fff001fefbc = t111;
    *(uint8_t*)0x7fff001fefbb = t112;
    *(uint8_t*)0x7fff001fefba = t113;
    *(uint8_t*)0x7fff001fefb9 = t114;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c73f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d8528d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d8529e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816f30b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t108;
    *(uint8_t*)0x7fff001fee36 = t109;
    *(uint8_t*)0x7fff001fee35 = t110;
    *(uint8_t*)0x7fff001fee34 = t111;
    *(uint8_t*)0x7fff001fee33 = t112;
    *(uint8_t*)0x7fff001fee32 = t113;
    *(uint8_t*)0x7fff001fee31 = t114;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816f30cb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1816f30ec: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf12e206db76c2fe6;

    // 0x1816f3100: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xd8;
    *(uint8_t*)0x7fff001fee16 = 0x6f;
    *(uint8_t*)0x7fff001fee15 = 0xb3;
    *(uint8_t*)0x7fff001fee14 = 0x3a;
    *(uint8_t*)0x7fff001fee13 = 0x70;
    *(uint8_t*)0x7fff001fee12 = 0x82;
    *(uint8_t*)0x7fff001fee11 = 0xcd;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1816f3122: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x1816f3132: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4f9499543703b220;

    // 0x1816f321d: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x1f;
    *(uint8_t*)0x7fff001fedfe = 0xf2;
    *(uint8_t*)0x7fff001fedfd = 0xbf;
    *(uint8_t*)0x7fff001fedfc = 0x41;
    *(uint8_t*)0x7fff001fedfb = 0x22;
    *(uint8_t*)0x7fff001fedfa = 0xfa;
    *(uint8_t*)0x7fff001fedf9 = 0x8c;
    *(uint64_t*)0x7fff001fedf8 = v3169;

    // 0x1816f3246: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x56a481ebd07d7367;

    // 0x1816f324d: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3242;

    // 0x1816f326c: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3273;

    // 0x1816f3287: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3302;

    // 0x1816f329b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3331;

    // 0x1816f3351: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x1816f3358: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3557;

    // 0x1816f33b7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x26d4507dd7332802;

    // 0x1816f33f0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3730;

    // 0x1816f34dc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4012;

    // 0x1816f34fa: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3929;

    // 0x1816f352f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdf85c728681b3656;

    // 0x1816f355c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4175;

    // 0x1816f3586: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x13;
    *(uint8_t*)0x7fff001fedb6 = 0x2f;
    *(uint8_t*)0x7fff001fedb5 = 0x6c;
    *(uint8_t*)0x7fff001fedb4 = 0x8;
    *(uint8_t*)0x7fff001fedb3 = 0x3b;
    *(uint8_t*)0x7fff001fedb2 = 0xf8;
    *(uint8_t*)0x7fff001fedb1 = 0xe0;
    *(uint64_t*)0x7fff001fedb0 = v4247;

    // 0x1816f35ab: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t115;
    *(uint8_t*)0x7fff001fedde = t116;
    *(uint8_t*)0x7fff001feddd = t117;
    *(uint8_t*)0x7fff001feddc = t118;
    *(uint8_t*)0x7fff001feddb = t119;
    *(uint8_t*)0x7fff001fedda = t120;
    *(uint8_t*)0x7fff001fedd9 = t121;
    *(uint64_t*)0x7fff001fedd8 = v4306;

    // 0x1816f35b3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t122;
    *(uint8_t*)0x7fff001fedd6 = t123;
    *(uint8_t*)0x7fff001fedd5 = t124;
    *(uint8_t*)0x7fff001fedd4 = t125;
    *(uint8_t*)0x7fff001fedd3 = t126;
    *(uint8_t*)0x7fff001fedd2 = t127;
    *(uint8_t*)0x7fff001fedd1 = t128;
    *(uint64_t*)0x7fff001fedd0 = v4319;

    // 0x1816f35be: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t129;
    *(uint8_t*)0x7fff001fedce = t130;
    *(uint8_t*)0x7fff001fedcd = t131;
    *(uint8_t*)0x7fff001fedcc = t132;
    *(uint8_t*)0x7fff001fedcb = t133;
    *(uint8_t*)0x7fff001fedca = t134;
    *(uint8_t*)0x7fff001fedc9 = t135;
    *(uint64_t*)0x7fff001fedc8 = v4332;

    // 0x1816f35c9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t136;
    *(uint8_t*)0x7fff001fede6 = t137;
    *(uint8_t*)0x7fff001fede5 = t138;
    *(uint8_t*)0x7fff001fede4 = t139;
    *(uint8_t*)0x7fff001fede3 = t140;
    *(uint8_t*)0x7fff001fede2 = t141;
    *(uint8_t*)0x7fff001fede1 = t142;
    *(uint64_t*)0x7fff001fede0 = v4345;

    // 0x1816f35d4: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v3710;

    // 0x1816f362b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x8c;
    *(uint8_t*)0x7fff001fee1e = 0xb3;
    *(uint8_t*)0x7fff001fee1d = 0x4b;
    *(uint8_t*)0x7fff001fee1c = 0xf7;
    *(uint8_t*)0x7fff001fee1b = 0xbb;
    *(uint8_t*)0x7fff001fee1a = 0x61;
    *(uint8_t*)0x7fff001fee19 = 0x9;
    *(uint64_t*)0x7fff001fee18 = v4437;

    // 0x1816f3643: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f365d: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f36ad: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4625;

    // 0x1816f36b1: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x4b;
    *(uint8_t*)0x7fff001fee44 = 0xf6;
    *(uint8_t*)0x7fff001fee43 = 0x3b;
    *(uint8_t*)0x7fff001fee42 = 0x61;
    *(uint8_t*)0x7fff001fee41 = 0x52;
    *(uint64_t*)0x7fff001fee40 = v4298;

    // 0x1816f36d3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4671;

    // 0x1816f3758: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4802;

    // 0x1816f379a: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t143;
    *(uint8_t*)0x7fff001fee7e = t144;
    *(uint8_t*)0x7fff001fee7d = t145;
    *(uint8_t*)0x7fff001fee7c = t146;
    *(uint8_t*)0x7fff001fee7b = t147;
    *(uint8_t*)0x7fff001fee7a = t148;
    *(uint8_t*)0x7fff001fee79 = t149;
    *(uint64_t*)0x7fff001fee78 = v4872;

    // 0x1816f37de: mov qword ptr [r11 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t150;
    *(uint8_t*)0x7fff001feebe = t151;
    *(uint8_t*)0x7fff001feebd = t152;
    *(uint8_t*)0x7fff001feebc = t153;
    *(uint8_t*)0x7fff001feebb = t154;
    *(uint8_t*)0x7fff001feeba = t155;
    *(uint8_t*)0x7fff001feeb9 = t156;
    *(uint64_t*)0x7fff001feeb8 = v4971;

    // 0x1816f3871: mov qword ptr [rcx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t157;
    *(uint8_t*)0x7fff001feec6 = t158;
    *(uint8_t*)0x7fff001feec5 = t159;
    *(uint8_t*)0x7fff001feec4 = t160;
    *(uint8_t*)0x7fff001feec3 = t161;
    *(uint8_t*)0x7fff001feec2 = t162;
    *(uint8_t*)0x7fff001feec1 = t163;
    *(uint64_t*)0x7fff001feec0 = v5152;

    // 0x1816f38ac: mov qword ptr [rcx + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v5233;

    // 0x1816f38d3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5284;

    // 0x1803fff24: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1803fff29;

    // 0x1803fff31: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1803fff36;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t164;
    *(uint8_t*)0x7fff001feff6 = t165;
    *(uint8_t*)0x7fff001feff5 = t166;
    *(uint8_t*)0x7fff001feff4 = t167;
    *(uint8_t*)0x7fff001feff3 = t168;
    *(uint8_t*)0x7fff001feff2 = t169;
    *(uint8_t*)0x7fff001feff1 = t170;
    *(uint64_t*)0x7fff001feff0 = v5407;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t171;
    *(uint8_t*)0x7fff001fefee = t172;
    *(uint8_t*)0x7fff001fefed = t173;
    *(uint8_t*)0x7fff001fefec = t174;
    *(uint8_t*)0x7fff001fefeb = t175;
    *(uint8_t*)0x7fff001fefea = t176;
    *(uint8_t*)0x7fff001fefe9 = t177;
    *(uint64_t*)0x7fff001fefe8 = v5411;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t178;
    *(uint8_t*)0x7fff001fefe6 = t179;
    *(uint8_t*)0x7fff001fefe5 = t180;
    *(uint8_t*)0x7fff001fefe4 = t181;
    *(uint8_t*)0x7fff001fefe3 = t182;
    *(uint8_t*)0x7fff001fefe2 = t183;
    *(uint8_t*)0x7fff001fefe1 = t184;
    *(uint64_t*)0x7fff001fefe0 = v5431;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5421;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t185;
    *(uint8_t*)0x7fff001fefd6 = t186;
    *(uint8_t*)0x7fff001fefd5 = t187;
    *(uint8_t*)0x7fff001fefd4 = t188;
    *(uint8_t*)0x7fff001fefd3 = t189;
    *(uint8_t*)0x7fff001fefd2 = t190;
    *(uint8_t*)0x7fff001fefd1 = t191;
    *(uint64_t*)0x7fff001fefd0 = v5427;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t192;
    *(uint8_t*)0x7fff001fefce = t193;
    *(uint8_t*)0x7fff001fefcd = t194;
    *(uint8_t*)0x7fff001fefcc = t195;
    *(uint8_t*)0x7fff001fefcb = t196;
    *(uint8_t*)0x7fff001fefca = t197;
    *(uint8_t*)0x7fff001fefc9 = t198;
    *(uint64_t*)0x7fff001fefc8 = v5385;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t199;
    *(uint8_t*)0x7fff001fefc6 = t200;
    *(uint8_t*)0x7fff001fefc5 = t201;
    *(uint8_t*)0x7fff001fefc4 = t202;
    *(uint8_t*)0x7fff001fefc3 = t203;
    *(uint8_t*)0x7fff001fefc2 = t204;
    *(uint8_t*)0x7fff001fefc1 = t205;
    *(uint64_t*)0x7fff001fefc0 = v5441;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t206;
    *(uint8_t*)0x7fff001fefbe = t207;
    *(uint8_t*)0x7fff001fefbd = t208;
    *(uint8_t*)0x7fff001fefbc = t209;
    *(uint8_t*)0x7fff001fefbb = t210;
    *(uint8_t*)0x7fff001fefba = t211;
    *(uint8_t*)0x7fff001fefb9 = t212;
    *(uint64_t*)0x7fff001fefb8 = v5419;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
    *(uint64_t*)0x7fff001fefb0 = v5569;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t220;
    *(uint8_t*)0x7fff001fef5e = t221;
    *(uint8_t*)0x7fff001fef5d = t222;
    *(uint8_t*)0x7fff001fef5c = t223;
    *(uint8_t*)0x7fff001fef5b = t224;
    *(uint8_t*)0x7fff001fef5a = t225;
    *(uint8_t*)0x7fff001fef59 = t226;
    *(uint64_t*)0x7fff001fef58 = v5690;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t227;
    *(uint8_t*)0x7fff001fefa6 = t228;
    *(uint8_t*)0x7fff001fefa5 = t229;
    *(uint8_t*)0x7fff001fefa4 = t230;
    *(uint8_t*)0x7fff001fefa3 = t231;
    *(uint8_t*)0x7fff001fefa2 = t232;
    *(uint8_t*)0x7fff001fefa1 = t233;
    *(uint64_t*)0x7fff001fefa0 = v5741;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x8ff20a450654da20: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t234;
    *(uint8_t*)0x8ff20a450654da20 = t234;

    // 0x8ff20a450654da22: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t235;
    *(uint8_t*)0x8ff20a450654da20 = t235;

    // 0x8ff20a450654da24: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t236;
    *(uint8_t*)0x8ff20a450654da20 = t236;

    // 0x8ff20a450654da26: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t237;
    *(uint8_t*)0x8ff20a450654da20 = t237;

    // 0x8ff20a450654da28: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t238;
    *(uint8_t*)0x8ff20a450654da20 = t238;

    // 0x8ff20a450654da2a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t239;
    *(uint8_t*)0x8ff20a450654da20 = t239;

    // 0x8ff20a450654da2c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t240;
    *(uint8_t*)0x8ff20a450654da20 = t240;

    // 0x8ff20a450654da2e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t241;
    *(uint8_t*)0x8ff20a450654da20 = t241;

    // 0x8ff20a450654da30: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t242;
    *(uint8_t*)0x8ff20a450654da20 = t242;

    // 0x8ff20a450654da32: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t243;
    *(uint8_t*)0x8ff20a450654da20 = t243;

    // 0x8ff20a450654da34: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t244;
    *(uint8_t*)0x8ff20a450654da20 = t244;

    // 0x8ff20a450654da36: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t245;
    *(uint8_t*)0x8ff20a450654da20 = t245;

    // 0x8ff20a450654da38: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t246;
    *(uint8_t*)0x8ff20a450654da20 = t246;

    // 0x8ff20a450654da3a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t247;
    *(uint8_t*)0x8ff20a450654da20 = t247;

    // 0x8ff20a450654da3c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t248;
    *(uint8_t*)0x8ff20a450654da20 = t248;

    // 0x8ff20a450654da3e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t249;
    *(uint8_t*)0x8ff20a450654da20 = t249;

    // 0x8ff20a450654da40: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t250;
    *(uint8_t*)0x8ff20a450654da20 = t250;

    // 0x8ff20a450654da42: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t251;
    *(uint8_t*)0x8ff20a450654da20 = t251;

    // 0x8ff20a450654da44: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t252;
    *(uint8_t*)0x8ff20a450654da20 = t252;

    // 0x8ff20a450654da46: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t253;
    *(uint8_t*)0x8ff20a450654da20 = t253;

    // 0x8ff20a450654da48: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t254;
    *(uint8_t*)0x8ff20a450654da20 = t254;

    // 0x8ff20a450654da4a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t255;
    *(uint8_t*)0x8ff20a450654da20 = t255;

    // 0x8ff20a450654da4c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t256;
    *(uint8_t*)0x8ff20a450654da20 = t256;

    // 0x8ff20a450654da4e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t257;
    *(uint8_t*)0x8ff20a450654da20 = t257;

    // 0x8ff20a450654da50: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t258;
    *(uint8_t*)0x8ff20a450654da20 = t258;

    // 0x8ff20a450654da52: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t259;
    *(uint8_t*)0x8ff20a450654da20 = t259;

    // 0x8ff20a450654da54: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t260;
    *(uint8_t*)0x8ff20a450654da20 = t260;

    // 0x8ff20a450654da56: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t261;
    *(uint8_t*)0x8ff20a450654da20 = t261;

    // 0x8ff20a450654da58: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t262;
    *(uint8_t*)0x8ff20a450654da20 = t262;

    // 0x8ff20a450654da5a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t263;
    *(uint8_t*)0x8ff20a450654da20 = t263;

    // 0x8ff20a450654da5c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t264;
    *(uint8_t*)0x8ff20a450654da20 = t264;

    // 0x8ff20a450654da5e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t265;
    *(uint8_t*)0x8ff20a450654da20 = t265;

    // 0x8ff20a450654da60: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t266;
    *(uint8_t*)0x8ff20a450654da20 = t266;

    // 0x8ff20a450654da62: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t267;
    *(uint8_t*)0x8ff20a450654da20 = t267;

    // 0x8ff20a450654da64: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t268;
    *(uint8_t*)0x8ff20a450654da20 = t268;

    // 0x8ff20a450654da66: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t269;
    *(uint8_t*)0x8ff20a450654da20 = t269;

    // 0x8ff20a450654da68: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t270;
    *(uint8_t*)0x8ff20a450654da20 = t270;

    // 0x8ff20a450654da6a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t271;
    *(uint8_t*)0x8ff20a450654da20 = t271;

    // 0x8ff20a450654da6c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t272;
    *(uint8_t*)0x8ff20a450654da20 = t272;

    // 0x8ff20a450654da6e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t273;
    *(uint8_t*)0x8ff20a450654da20 = t273;

    // 0x8ff20a450654da70: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t274;
    *(uint8_t*)0x8ff20a450654da20 = t274;

    // 0x8ff20a450654da72: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t275;
    *(uint8_t*)0x8ff20a450654da20 = t275;

    // 0x8ff20a450654da74: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t276;
    *(uint8_t*)0x8ff20a450654da20 = t276;
```
