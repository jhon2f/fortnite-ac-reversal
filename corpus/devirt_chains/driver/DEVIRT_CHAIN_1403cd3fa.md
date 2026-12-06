# Devirtualized pseudocode — chain driver_1403cd3fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cd3fa` |
| seed | `0xd359372b0ec43f2f` |
| insns_emulated | `4000` |
| expected_insns | `4654` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14290d837` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3675 |
| raw mem_writes | 2039 |
| stmts after lifting | 5714 |
| constant-only writes before fold | 4315 |
| constant-only writes after fold  | 4315 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 2978 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9
   rdx = 0x1
   r12 = 0xffffffffffffffff
   r13 = 0xffffffffffffffff
   rsp = 0x7fff001feac0
   rip = 0x14290d83b
```

## CSE common sub-expressions

```
    t1 = (v3252 - v3172)
    t2 = (v3254 - v3281)
    t3 = (v3296 + v3288)
    t4 = (v3281 + v3262)
    t5 = (v3310 + v3306)
    t6 = (v3482 ^ v3478)
    t7 = (v3484 * v3478)
    t8 = (v3495 >> 0x3c)
    t9 = (v3504 >> 0x20)
   t10 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t11 = (v3533 ^ v3531)
   t12 = (v3535 * v3531)
   t13 = (v3546 >> 0x3c)
   t14 = (v3555 >> 0x20)
   t15 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t16 = (v3513 ^ v3491)
   t17 = (v3571 * v3478)
   t18 = (v3564 ^ v3542)
   t19 = (v3582 * v3531)
   t20 = (v3589 ^ v3578)
   t21 = (v3600 + v3593)
   t22 = (v3612 ^ v3610)
   t23 = (v3614 * v3610)
   t24 = (v3625 >> 0x3c)
   t25 = (v3634 >> 0x20)
   t26 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t27 = (v3643 ^ v3621)
   t28 = (v3650 * v3610)
   t29 = (v3657 ^ v3578)
   t30 = (v3668 ^ v3661)
   t31 = (v3679 ^ v3677)
   t32 = (v3692 * v3677)
   t33 = (v3703 >> 0x3c)
   t34 = (v3712 >> 0x20)
   t35 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t36 = (v3721 ^ v3699)
   t37 = (v3728 * v3677)
   t38 = (v3735 ^ v3578)
   t39 = (v3746 ^ v3739)
   t40 = (v3748 | v3670)
   t41 = concat(0x0, ((v3767 == 1) ? 0x1 : 0x0))
   t42 = (v3773 ^ v3771)
   t43 = (v3775 * v3771)
   t44 = (v3788 >> 0x3c)
   t45 = (v3797 >> 0x20)
   t46 = (v3799 >> (zext<64>(extract<7:0>(v3790)) & 0x3f))
   t47 = (v3806 ^ v3782)
   t48 = (v3813 * v3786)
   t49 = (v3820 ^ v3578)
   t50 = concat(0x0, ((v3846 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3850)
   t52 = (v3851 * v3602)
   t53 = (v4093 - v3898)
   t54 = (v4095 + 0xe6d5d)
   t55 = (v4307 + v3898)
   t56 = (v3898 + v4111)
   t57 = (v4300 - v4328)
   t58 = (v4384 + v4336)
   t59 = (v4573 - v4565)
   t60 = (v4797 - v4565)
   t61 = (v4819 ^ v4815)
   t62 = (v4821 * v4815)
   t63 = (v4832 >> 0x3c)
   t64 = (v4841 >> 0x20)
   t65 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t66 = (v4857 + v4807)
   t67 = (v4892 - v4884)
   t68 = (v4850 ^ v4828)
   t69 = (v4902 * v4815)
   t70 = (v4915 ^ v4913)
   t71 = (v4917 * v4913)
   t72 = (v4928 >> 0x3c)
   t73 = (v4937 >> 0x20)
   t74 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
   t75 = (v4946 ^ v4924)
   t76 = (v4953 * v4913)
   t77 = (v4909 ^ v4960)
   t78 = (v4973 ^ v4971)
   t79 = (v4975 * v4971)
   t80 = (v4986 >> 0x3c)
   t81 = (v4995 >> 0x20)
   t82 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t83 = (v5011 ^ v4964)
   t84 = (v5004 ^ v4982)
   t85 = (v5020 * v4971)
   t86 = (v5027 ^ v4960)
   t87 = (v5038 ^ v5031)
   t88 = (v5040 | v5013)
   t89 = (v5056 ^ v5054)
   t90 = (v5060 * v5054)
   t91 = (v5071 >> 0x3c)
   t92 = (v5080 >> 0x20)
   t93 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t94 = (v5089 ^ v5067)
   t95 = (v5096 * v5054)
   t96 = (v5103 ^ v4960)
   t97 = (v5114 ^ v5107)
   t98 = (v5116 | v5047)
   t99 = concat(0x0, ((v5165 == 1) ? 0x1 : 0x0))
  t100 = (v5173 ^ v5171)
  t101 = (v5175 * v5171)
  t102 = (v5186 >> 0x3c)
  t103 = (v5195 >> 0x20)
  t104 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
  t105 = (v5204 ^ v5182)
  t106 = (v5224 * v5171)
  t107 = (v5231 ^ v4960)
  t108 = (v5235 - v4565)
  t109 = (v5274 + v5266)
  t110 = (v4111 + v4309)
  t111 = (v5308 + v5320)
  t112 = (v5375 - v5367)
  t113 = (v5377 + v5398)
  t114 = (v6010 - v6012)
  t115 = (v14705 + v3142)
  t116 = (v14735 + v14699)
  t117 = (v14946 - v5367)
  t118 = (v14948 + v14956)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v3116)
  t204 = extract<55:48>(v3116)
  t205 = extract<47:40>(v3116)
  t206 = extract<39:32>(v3116)
  t207 = extract<31:24>(v3116)
  t208 = extract<23:16>(v3116)
  t209 = extract<15:8>(v3116)
  t210 = extract<63:56>(v3129)
  t211 = extract<55:48>(v3129)
  t212 = extract<47:40>(v3129)
  t213 = extract<39:32>(v3129)
  t214 = extract<31:24>(v3129)
  t215 = extract<23:16>(v3129)
  t216 = extract<15:8>(v3129)
  t217 = extract<63:56>(v3142)
  t218 = extract<55:48>(v3142)
  t219 = extract<47:40>(v3142)
  t220 = extract<39:32>(v3142)
  t221 = extract<31:24>(v3142)
  t222 = extract<23:16>(v3142)
  t223 = extract<15:8>(v3142)
  t224 = extract<63:56>(v3159)
  t225 = extract<55:48>(v3159)
  t226 = extract<47:40>(v3159)
  t227 = extract<39:32>(v3159)
  t228 = extract<31:24>(v3159)
  t229 = extract<23:16>(v3159)
  t230 = extract<15:8>(v3159)
  t231 = extract<63:56>(v3200)
  t232 = extract<55:48>(v3200)
  t233 = extract<47:40>(v3200)
  t234 = extract<39:32>(v3200)
  t235 = extract<31:24>(v3200)
  t236 = extract<23:16>(v3200)
  t237 = extract<15:8>(v3200)
  t238 = extract<63:56>(v3262)
  t239 = extract<55:48>(v3262)
  t240 = extract<47:40>(v3262)
  t241 = extract<39:32>(v3262)
  t242 = extract<31:24>(v3262)
  t243 = extract<23:16>(v3262)
  t244 = extract<15:8>(v3262)
  t245 = extract<63:56>(v3480)
  t246 = extract<55:48>(v3480)
  t247 = extract<47:40>(v3480)
  t248 = extract<39:32>(v3480)
  t249 = extract<31:24>(v3480)
  t250 = extract<23:16>(v3480)
  t251 = extract<15:8>(v3480)
  t252 = (v3824 - v3831)
  t253 = (extract<31:0>(v3848) & extract<31:0>(v3769))
  t254 = extract<63:56>(v4309)
  t255 = extract<55:48>(v4309)
  t256 = extract<47:40>(v4309)
  t257 = extract<39:32>(v4309)
  t258 = extract<31:24>(v4309)
  t259 = extract<23:16>(v4309)
  t260 = extract<15:8>(v4309)
  t261 = extract<63:56>(v5330)
  t262 = extract<55:48>(v5330)
  t263 = extract<47:40>(v5330)
  t264 = extract<39:32>(v5330)
  t265 = extract<31:24>(v5330)
  t266 = extract<23:16>(v5330)
  t267 = extract<15:8>(v5330)
  t268 = extract<63:56>(v6096)
  t269 = extract<55:48>(v6096)
  t270 = extract<47:40>(v6096)
  t271 = extract<39:32>(v6096)
  t272 = extract<31:24>(v6096)
  t273 = extract<23:16>(v6096)
  t274 = extract<15:8>(v6096)
  t275 = extract<63:56>(v14739)
  t276 = extract<55:48>(v14739)
  t277 = extract<47:40>(v14739)
  t278 = extract<39:32>(v14739)
  t279 = extract<31:24>(v14739)
  t280 = extract<23:16>(v14739)
  t281 = extract<15:8>(v14739)
  t282 = extract<63:56>(v14805)
  t283 = extract<55:48>(v14805)
  t284 = extract<47:40>(v14805)
  t285 = extract<39:32>(v14805)
  t286 = extract<31:24>(v14805)
  t287 = extract<23:16>(v14805)
  t288 = extract<15:8>(v14805)
  t289 = extract<63:56>(v14931)
  t290 = extract<55:48>(v14931)
  t291 = extract<47:40>(v14931)
  t292 = extract<39:32>(v14931)
  t293 = extract<31:24>(v14931)
  t294 = extract<23:16>(v14931)
  t295 = extract<15:8>(v14931)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429440db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142909aa4: mov rbp, rsp
    rbp = v2770;

    // 0x142909aa7: sub rsp, 0x370
    rsp = 0x7fff001feac0;

    // 0x142909aae: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142909ab6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142909abe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142909ada: mov rdx, rcx
    rdx = v2807;

    // 0x142909b07: mov r14, rdi
    r14 = v2865;

    // 0x142909b7a: sub rdi, rdx
    rdi = v2972;

    // 0x142909b91: add rax, rdx
    rax = v3002;

    // 0x142909b94: add rax, r9
    rax = v3010;

    // 0x142909bd1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142909be7: add rdi, r9
    rdi = v3072;

    // 0x142909bea: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142909bf3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142909bff: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142909c0b: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x142909c13: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142909c1b: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142909c2a: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x142909c50: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142909c8b: mov rax, rcx
    rax = v2807;

    // 0x142909c8e: sub rax, r15
    rax = t1;

    // 0x142909c91: mov rdx, r15
    rdx = v3172;

    // 0x142909c94: mov r9, r14
    r9 = v2867;

    // 0x142909c97: or r9, rsi
    r9 = v3264;

    // 0x142909c9a: mov r14, r9
    r14 = v3266;

    // 0x142909c9d: imul r14, rax
    r14 = v3254;

    // 0x142909cae: sub rax, r15
    rax = t2;

    // 0x142909cbb: add rdi, rax
    rdi = t3;

    // 0x142909cbe: imul rdi, r9
    rdi = v3298;

    // 0x142909cc2: add r15, rdx
    r15 = t4;

    // 0x142909cc5: mov rsi, rdx
    rsi = v3262;

    // 0x142909ccf: add r15, rdi
    r15 = t5;

    // 0x142909cdf: mov rdx, r10
    rdx = v2794;

    // 0x142909ce5: mov rax, rcx
    rax = v3350;

    // 0x142909cf8: imul r10, r9
    r10 = v3370;

    // 0x142909d2a: imul rax, r9
    rax = v3439;

    // 0x142909d42: mov rdi, r13
    rdi = v3155;

    // 0x142909d45: mov r10, r13
    r10 = v3155;

    // 0x142909d48: xor r10, rdx
    r10 = t6;

    // 0x142909d4b: imul r10, rdx
    r10 = t7;

    // 0x142909d4f: mov rcx, r10
    rcx = v3491;

    // 0x142909d52: shr rcx, 0x3c
    rcx = t8;

    // 0x142909d56: mov r9, r10
    r9 = v3491;

    // 0x142909d59: shr r9, 0x20
    r9 = t9;

    // 0x142909d5d: shr r9, cl
    r9 = t10;

    // 0x142909d71: mov rax, r13
    rax = v3155;

    // 0x142909d74: xor rax, r12
    rax = t11;

    // 0x142909d77: imul rax, r12
    rax = t12;

    // 0x142909d7b: mov rcx, rax
    rcx = v3542;

    // 0x142909d7e: shr rcx, 0x3c
    rcx = t13;

    // 0x142909d82: mov r13, rax
    r13 = v3542;

    // 0x142909d85: shr r13, 0x20
    r13 = t14;

    // 0x142909d89: shr r13, cl
    r13 = t15;

    // 0x142909d8c: xor r9, r10
    r9 = t16;

    // 0x142909d8f: imul r9, rdx
    r9 = t17;

    // 0x142909d93: xor r13, rax
    r13 = t18;

    // 0x142909d96: imul r13, r12
    r13 = t19;

    // 0x142909d9a: xor r13, r9
    r13 = t20;

    // 0x142909da7: add r10, r13
    r10 = t21;

    // 0x142909db4: mov rdx, rdi
    rdx = v3480;

    // 0x142909db7: xor rdx, rax
    rdx = t22;

    // 0x142909dba: imul rdx, rax
    rdx = t23;

    // 0x142909dbe: mov rcx, rdx
    rcx = v3621;

    // 0x142909dc1: shr rcx, 0x3c
    rcx = t24;

    // 0x142909dc5: mov r12, rdx
    r12 = v3621;

    // 0x142909dc8: shr r12, 0x20
    r12 = t25;

    // 0x142909dcc: shr r12, cl
    r12 = t26;

    // 0x142909dcf: xor r12, rdx
    r12 = t27;

    // 0x142909dd2: imul r12, rax
    r12 = t28;

    // 0x142909dd6: xor r12, r9
    r12 = t29;

    // 0x142909de3: xor rdx, r12
    rdx = t30;

    // 0x142909df0: mov r12, rdi
    r12 = v3480;

    // 0x142909dfa: xor r12, rax
    r12 = t31;

    // 0x142909dfd: imul r12, rax
    r12 = t32;

    // 0x142909e01: mov rcx, r12
    rcx = v3699;

    // 0x142909e04: shr rcx, 0x3c
    rcx = t33;

    // 0x142909e08: mov r13, r12
    r13 = v3699;

    // 0x142909e0b: shr r13, 0x20
    r13 = t34;

    // 0x142909e0f: shr r13, cl
    r13 = t35;

    // 0x142909e12: xor r13, r12
    r13 = t36;

    // 0x142909e15: imul r13, rax
    r13 = t37;

    // 0x142909e19: xor r13, r9
    r13 = t38;

    // 0x142909e26: xor rcx, r13
    rcx = t39;

    // 0x142909e2b: or rcx, rdx
    rcx = t40;

    // 0x142909e2e: sete al
    rax = t41;

    // 0x142909e3b: mov rdx, rdi
    rdx = v3480;

    // 0x142909e3e: xor rdx, rcx
    rdx = t42;

    // 0x142909e41: imul rdx, rcx
    rdx = t43;

    // 0x142909e45: mov rdi, rcx
    rdi = v3771;

    // 0x142909e48: mov rcx, rdx
    rcx = v3782;

    // 0x142909e4b: shr rcx, 0x3c
    rcx = t44;

    // 0x142909e4f: mov r12, rdx
    r12 = v3782;

    // 0x142909e52: shr r12, 0x20
    r12 = t45;

    // 0x142909e56: shr r12, cl
    r12 = t46;

    // 0x142909e59: xor r12, rdx
    r12 = t47;

    // 0x142909e5c: imul r12, rdi
    r12 = t48;

    // 0x142909e60: xor r12, r9
    r12 = t49;

    // 0x142909e73: sete r9b
    r9 = t50;

    // 0x142909e77: and r9d, eax
    r9 = t51;

    // 0x142909e84: mov rdx, r8
    rdx = v3157;

    // 0x142909e87: xor rdx, rax
    rdx = v3858;

    // 0x142909e8e: mov rcx, rdx
    rcx = v3869;

    // 0x142909e95: mov r12, rdx
    r12 = v3869;

    // 0x142909e9f: imul r9, r10
    r9 = t52;

    // 0x142909eb4: mov rdx, r8
    rdx = v3157;

    // 0x142909eb7: xor rdx, rax
    rdx = v3913;

    // 0x142909ebe: mov rcx, rdx
    rcx = v3924;

    // 0x142909ec5: mov r10, rdx
    r10 = v3924;

    // 0x142909ef0: mov r10, r8
    r10 = v3157;

    // 0x142909ef3: xor r10, rdx
    r10 = v3980;

    // 0x142909efa: mov rcx, r10
    rcx = v3991;

    // 0x142909f01: mov r13, r10
    r13 = v3991;

    // 0x142909f08: shr r13, cl
    r13 = v4006;

    // 0x142909f2c: mov r10, rbx
    r10 = v2796;

    // 0x142909f4a: sub rdi, r9
    rdi = t53;

    // 0x142909f4d: add rdi, 0xe6d5d
    rdi = t54;

    // 0x142909f54: imul rdi, rdx
    rdi = v4103;

    // 0x142909f6f: mov rax, r8
    rax = v3157;

    // 0x142909f72: xor rax, rdx
    rax = v4124;

    // 0x142909f79: mov rcx, rax
    rcx = v4146;

    // 0x142909f80: mov r13, rax
    r13 = v4146;

    // 0x142909fbd: mov r14, rcx
    r14 = v4223;

    // 0x142909fce: mov rbx, r8
    rbx = v3157;

    // 0x142909fd1: xor rbx, r11
    rbx = v4229;

    // 0x142909fd8: mov rcx, rbx
    rcx = v4240;

    // 0x142909fdf: mov rax, rbx
    rax = v4240;

    // 0x142909fec: mov r8, r14
    r8 = v4269;

    // 0x14290a000: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3080;

    // 0x14290a007: add rcx, r9
    rcx = t55;

    // 0x14290a011: add r9, rdi
    r9 = t56;

    // 0x14290a014: sub rax, r9
    rax = t57;

    // 0x14290a021: mov rbx, rsi
    rbx = v4221;

    // 0x14290a024: xor rbx, rdx
    rbx = v4344;

    // 0x14290a02b: mov rcx, rbx
    rcx = v4355;

    // 0x14290a032: mov r15, rbx
    r15 = v4355;

    // 0x14290a039: shr r15, cl
    r15 = v4370;

    // 0x14290a046: add r11, rax
    r11 = t58;

    // 0x14290a05a: mov rdx, rsi
    rdx = v4221;

    // 0x14290a05d: xor rdx, rax
    rdx = v4405;

    // 0x14290a064: mov rcx, rdx
    rcx = v4416;

    // 0x14290a06b: mov rbx, rdx
    rbx = v4416;

    // 0x14290a096: mov rbx, rsi
    rbx = v4221;

    // 0x14290a099: xor rbx, rdx
    rbx = v4472;

    // 0x14290a0a0: mov rcx, rbx
    rcx = v4483;

    // 0x14290a0a7: mov r14, rbx
    r14 = v4483;

    // 0x14290a0dd: add r9, r11
    r9 = v4328;

    // 0x14290a0ea: sub r14, r9
    r14 = t59;

    // 0x14290a10b: mov rdx, rsi
    rdx = v4221;

    // 0x14290a10e: mov r8, rsi
    r8 = v4221;

    // 0x14290a115: xor rdx, rcx
    rdx = v4609;

    // 0x14290a11c: mov rsi, rcx
    rsi = v4609;

    // 0x14290a11f: mov rcx, rdx
    rcx = v4633;

    // 0x14290a126: mov rbx, rdx
    rbx = v4633;

    // 0x14290a14f: mov rsi, rdx
    rsi = v4706;

    // 0x14290a15c: xor r8, rdx
    r8 = v4710;

    // 0x14290a163: mov rcx, r8
    rcx = v4719;

    // 0x14290a16a: mov rbx, r8
    rbx = v4719;

    // 0x14290a18e: mov r8, rbx
    r8 = v4779;

    // 0x14290a191: sub r8, r9
    r8 = t60;

    // 0x14290a194: sub r8, r14
    r8 = v4799;

    // 0x14290a1a1: mov r10, qword ptr [rbp - 0x60]
    r10 = v3142;

    // 0x14290a1a5: mov rbx, r10
    rbx = v4817;

    // 0x14290a1a8: xor rbx, rax
    rbx = t61;

    // 0x14290a1ab: imul rbx, rax
    rbx = t62;

    // 0x14290a1af: mov rcx, rbx
    rcx = v4828;

    // 0x14290a1b2: shr rcx, 0x3c
    rcx = t63;

    // 0x14290a1b6: mov rdx, rbx
    rdx = v4828;

    // 0x14290a1b9: shr rdx, 0x20
    rdx = t64;

    // 0x14290a1bd: shr rdx, cl
    rdx = t65;

    // 0x14290a1ca: add r12, r8
    r12 = t66;

    // 0x14290a1dc: add rcx, r9
    rcx = v4565;

    // 0x14290a1e9: sub r15, rcx
    r15 = t67;

    // 0x14290a1ec: xor rdx, rbx
    rdx = t68;

    // 0x14290a1ef: imul rdx, rax
    rdx = t69;

    // 0x14290a1fd: mov rbx, r10
    rbx = v4817;

    // 0x14290a200: xor rbx, rax
    rbx = t70;

    // 0x14290a203: imul rbx, rax
    rbx = t71;

    // 0x14290a207: mov rcx, rbx
    rcx = v4924;

    // 0x14290a20a: shr rcx, 0x3c
    rcx = t72;

    // 0x14290a20e: mov r13, rbx
    r13 = v4924;

    // 0x14290a211: shr r13, 0x20
    r13 = t73;

    // 0x14290a215: shr r13, cl
    r13 = t74;

    // 0x14290a218: xor r13, rbx
    r13 = t75;

    // 0x14290a21b: imul r13, rax
    r13 = t76;

    // 0x14290a21f: xor rdx, r13
    rdx = t77;

    // 0x14290a22c: mov rax, r10
    rax = v4817;

    // 0x14290a22f: xor rax, rsi
    rax = t78;

    // 0x14290a232: imul rax, rsi
    rax = t79;

    // 0x14290a236: mov rcx, rax
    rcx = v4982;

    // 0x14290a239: shr rcx, 0x3c
    rcx = t80;

    // 0x14290a23d: mov rbx, rax
    rbx = v4982;

    // 0x14290a240: shr rbx, 0x20
    rbx = t81;

    // 0x14290a244: shr rbx, cl
    rbx = t82;

    // 0x14290a251: xor rcx, rdx
    rcx = t83;

    // 0x14290a254: xor rbx, rax
    rbx = t84;

    // 0x14290a257: imul rbx, rsi
    rbx = t85;

    // 0x14290a25b: xor rbx, r13
    rbx = t86;

    // 0x14290a268: xor rax, rbx
    rax = t87;

    // 0x14290a26b: or rax, rcx
    rax = t88;

    // 0x14290a278: mov rsi, r10
    rsi = v4817;

    // 0x14290a27b: mov r8, r10
    r8 = v4817;

    // 0x14290a27e: xor rsi, rdx
    rsi = t89;

    // 0x14290a281: imul rsi, rdx
    rsi = t90;

    // 0x14290a285: mov rcx, rsi
    rcx = v5067;

    // 0x14290a288: shr rcx, 0x3c
    rcx = t91;

    // 0x14290a28c: mov rbx, rsi
    rbx = v5067;

    // 0x14290a28f: shr rbx, 0x20
    rbx = t92;

    // 0x14290a293: shr rbx, cl
    rbx = t93;

    // 0x14290a296: xor rbx, rsi
    rbx = t94;

    // 0x14290a299: imul rbx, rdx
    rbx = t95;

    // 0x14290a29d: xor rbx, r13
    rbx = t96;

    // 0x14290a2aa: xor rcx, rbx
    rcx = t97;

    // 0x14290a2ad: mov r10, qword ptr [rbp - 0x88]
    r10 = v2961;

    // 0x14290a2b7: mov r11, qword ptr [rbp - 0x150]
    r11 = v2796;

    // 0x14290a2d1: or rcx, rax
    rcx = t98;

    // 0x14290a2d4: sete dl
    rdx = t99;

    // 0x14290a2d7: mov rbx, rdx
    rbx = v5167;

    // 0x14290a2e4: mov rdx, r8
    rdx = v5058;

    // 0x14290a2e7: xor rdx, rax
    rdx = t100;

    // 0x14290a2ea: imul rdx, rax
    rdx = t101;

    // 0x14290a2ee: mov rcx, rdx
    rcx = v5182;

    // 0x14290a2f1: shr rcx, 0x3c
    rcx = t102;

    // 0x14290a2f5: mov rsi, rdx
    rsi = v5182;

    // 0x14290a2f8: shr rsi, 0x20
    rsi = t103;

    // 0x14290a2fc: shr rsi, cl
    rsi = t104;

    // 0x14290a309: mov r8, qword ptr [rbp - 0x80]
    r8 = v3401;

    // 0x14290a316: xor rsi, rdx
    rsi = t105;

    // 0x14290a319: imul rsi, rax
    rsi = t106;

    // 0x14290a31d: xor rsi, r13
    rsi = t107;

    // 0x14290a320: sub rsi, r9
    rsi = t108;

    // 0x14290a323: sub rsi, r14
    rsi = v5242;

    // 0x14290a326: sub rsi, r12
    rsi = v5250;

    // 0x14290a329: sub rsi, r15
    rsi = v5258;

    // 0x14290a336: add rax, rsi
    rax = t109;

    // 0x14290a339: add rdi, qword ptr [rbp - 0x1c0]
    rdi = t110;

    // 0x14290a340: add rdi, qword ptr [rbp - 0x138]
    rdi = v5284;

    // 0x14290a347: add rdi, qword ptr [rbp - 0x130]
    rdi = v5292;

    // 0x14290a34e: add rdi, r15
    rdi = v5300;

    // 0x14290a35f: add rdi, rcx
    rdi = t111;

    // 0x14290a362: add rdi, rax
    rdi = v5322;

    // 0x14290a369: mov rax, qword ptr [rbp - 0x158]
    rax = v4583;

    // 0x14290a384: mov r8, qword ptr [rbp - 0x10]
    r8 = v3116;

    // 0x14290a388: sub r8, rcx
    r8 = t112;

    // 0x14290a38b: mov rsi, rcx
    rsi = v5367;

    // 0x14290a39f: add r8, rcx
    r8 = t113;

    // 0x14290a3b8: mov r9, r10
    r9 = v5423;

    // 0x14290a3bb: or r9, r15
    r9 = v5430;

    // 0x14290a3be: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v4269;

    // 0x14290a3c5: or r9, r12
    r9 = v5441;

    // 0x14290a3c8: mov r13, qword ptr [rbp - 0x68]
    r13 = v4750;

    // 0x14290a3cc: or r9, r13
    r9 = v5450;

    // 0x14290a3ea: sub rax, r9
    rax = v5483;

    // 0x14290a3fa: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v5136;

    // 0x14290a405: sub r8, r9
    r8 = v5400;

    // 0x14290a408: sub r8, rcx
    r8 = v5515;

    // 0x14290a41f: add r9, rax
    r9 = v5533;

    // 0x14290a422: add r9, rcx
    r9 = v5552;

    // 0x14290a425: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x14290a42f: mov rax, rsi
    rax = v5570;

    // 0x14290a44d: mov rcx, rsi
    rcx = v5570;

    // 0x14290a46c: mov rcx, rsi
    rcx = v5570;

    // 0x14290a48b: mov rdx, rsi
    rdx = v5570;

    // 0x14290a48e: mov rcx, rsi
    rcx = v5570;

    // 0x14290a4a0: or rax, rcx
    rax = v5740;

    // 0x14290a4b6: or rsi, rax
    rsi = v5747;

    // 0x14290a4b9: mov rax, rdi
    rax = v5662;

    // 0x14290a4d8: or rsi, rax
    rsi = v5817;

    // 0x14290a4db: mov rax, rdx
    rax = v5718;

    // 0x14290a4e2: mov r11, rax
    r11 = v5842;

    // 0x14290a4f6: or rsi, rax
    rsi = v5851;

    // 0x14290a503: mov rdx, rsi
    rdx = v5867;

    // 0x14290a506: xor rdx, rax
    rdx = v5874;

    // 0x14290a50d: mov rcx, rdx
    rcx = v5885;

    // 0x14290a514: mov rdi, rdx
    rdi = v5885;

    // 0x14290a529: add r9, r8
    r9 = v5560;

    // 0x14290a544: mov r8, rsi
    r8 = v5867;

    // 0x14290a547: xor r8, rax
    r8 = v5959;

    // 0x14290a54e: mov rcx, r8
    rcx = v5970;

    // 0x14290a555: mov rdx, r8
    rdx = v5970;

    // 0x14290a55c: shr rdx, cl
    rdx = v5985;

    // 0x14290a566: mov rax, qword ptr [rbp - 0x148]
    rax = v3129;

    // 0x14290a56d: mov r8, qword ptr [rbp - 0x60]
    r8 = v3142;

    // 0x14290a571: sub rax, r8
    rax = t114;

    // 0x14290a574: mov rcx, rbx
    rcx = v5217;

    // 0x14290a577: or rcx, r14
    rcx = v5509;

    // 0x14290a581: or r10, rcx
    r10 = v6024;

    // 0x14290a58b: or r15, r12
    r15 = v5441;

    // 0x14290a58e: or r15, r10
    r15 = v6042;

    // 0x14290a591: or r15, r13
    r15 = v5450;

    // 0x14290a59f: add rax, r8
    rax = v6012;

    // 0x14290a5a9: mov rax, qword ptr [rbp - 0x150]
    rax = v2796;

    // 0x14290a5ff: mov r8, rsi
    r8 = v5867;

    // 0x14290a602: xor r8, rdx
    r8 = v6213;

    // 0x14290a609: mov rcx, r8
    rcx = v6224;

    // 0x14290a610: mov r9, r8
    r9 = v6224;

    // 0x14290a642: xor rsi, rdx
    rsi = v6290;

    // 0x14290a649: mov rcx, rsi
    rcx = v6299;

    // 0x14290a650: mov r9, rsi
    r9 = v6299;

    // 0x14290a664: mov r10, qword ptr [rbp - 0x18]
    r10 = v3459;

    // 0x14290a699: mov rdx, qword ptr [rbp - 8]
    rdx = v5662;

    // 0x14290a69d: mov rbx, rdx
    rbx = v6387;

    // 0x14290a6ab: mov r13, qword ptr [rbp - 0x20]
    r13 = v5570;

    // 0x14290a6af: mov rax, r13
    rax = v6409;

    // 0x14290a6c9: mov rax, r13
    rax = v6409;

    // 0x14290a703: mov rax, rcx
    rax = v6540;

    // 0x14290a706: mov r12, rcx
    r12 = v6540;

    // 0x14290a712: mov r8, rcx
    r8 = v6553;

    // 0x14290a715: mov r14, rcx
    r14 = v6553;

    // 0x14290a724: mov rax, rcx
    rax = v6576;

    // 0x14290a727: mov rdx, rcx
    rdx = v6576;

    // 0x14290a72e: or rbx, rax
    rbx = v6582;

    // 0x14290a731: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x14290a736: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x14290a740: mov rax, r11
    rax = v6600;

    // 0x14290a754: mov rcx, r15
    rcx = v6629;

    // 0x14290a765: mov rax, r11
    rax = v6600;

    // 0x14290a770: mov rcx, r12
    rcx = v6544;

    // 0x14290a77d: mov rax, r15
    rax = v6629;

    // 0x14290a78b: mov rax, r14
    rax = v6557;

    // 0x14290a7d0: or rbx, r9
    rbx = v6802;

    // 0x14290a7d8: mov r9, r11
    r9 = v6600;

    // 0x14290a7e6: mov r9, r12
    r9 = v6544;

    // 0x14290a7ed: mov r10, r15
    r10 = v6629;

    // 0x14290a7f8: mov r10, r14
    r10 = v6557;

    // 0x14290a840: or rbx, rax
    rbx = v6993;

    // 0x14290a843: mov rcx, r12
    rcx = v6544;

    // 0x14290a84a: mov rax, r10
    rax = v6889;

    // 0x14290a84d: mov r8, r10
    r8 = v6889;

    // 0x14290a859: mov rcx, rdx
    rcx = v7044;

    // 0x14290a85c: mov rsi, rdx
    rsi = v7044;

    // 0x14290a870: or rbx, rcx
    rbx = v7050;

    // 0x14290a873: mov rcx, r11
    rcx = v6600;

    // 0x14290a87e: mov r13, r15
    r13 = v6629;

    // 0x14290a889: mov rdx, r11
    rdx = v6600;

    // 0x14290a894: mov r9, r12
    r9 = v6544;

    // 0x14290a897: mov r10, r12
    r10 = v6544;

    // 0x14290a8a5: mov r12, r15
    r12 = v6629;

    // 0x14290a8ac: mov rcx, r8
    rcx = v7027;

    // 0x14290a8af: mov r14, r8
    r14 = v7027;

    // 0x14290a8f8: or rbx, rax
    rbx = v7266;

    // 0x14290a8fe: mov rax, r11
    rax = v6600;

    // 0x14290a90d: mov rax, r15
    rax = v6629;

    // 0x14290a918: mov rax, r14
    rax = v7170;

    // 0x14290a96b: or rbx, rax
    rbx = v7470;

    // 0x14290a981: mov rcx, rdi
    rcx = v7521;

    // 0x14290a995: or rbx, rcx
    rbx = v7525;

    // 0x14290a9f0: or rbx, rdi
    rbx = v7675;

    // 0x14290aa5b: or rbx, rax
    rbx = v7838;

    // 0x14290aa5e: mov r9, qword ptr [rbp - 8]
    r9 = v5662;

    // 0x14290aa68: mov r14, qword ptr [rbp - 0x70]
    r14 = v4221;

    // 0x14290aa79: mov rcx, rdi
    rcx = v7893;

    // 0x14290aa8d: or rbx, rcx
    rbx = v7897;

    // 0x14290aa98: mov r15, r9
    r15 = v7861;

    // 0x14290aae7: or rbx, r8
    rbx = v8040;

    // 0x14290ab45: or rbx, rax
    rbx = v8191;

    // 0x14290ab52: mov rsi, rbx
    rsi = v8207;

    // 0x14290ab55: xor rsi, rdx
    rsi = v8214;

    // 0x14290ab5c: mov rcx, rsi
    rcx = v8225;

    // 0x14290ab63: mov rax, rsi
    rax = v8225;

    // 0x14290ab7a: mov r8, rbx
    r8 = v8207;

    // 0x14290ab7d: xor r8, rdi
    r8 = v8261;

    // 0x14290ab84: mov rcx, r8
    rcx = v8272;

    // 0x14290ab8b: mov rsi, r8
    rsi = v8272;

    // 0x14290abc1: mov rdx, rbx
    rdx = v8207;

    // 0x14290abc4: xor rdx, rax
    rdx = v8342;

    // 0x14290abcb: mov rcx, rdx
    rcx = v8353;

    // 0x14290abd2: mov rdi, rdx
    rdi = v8353;

    // 0x14290ac09: xor rbx, rdi
    rbx = v8426;

    // 0x14290ac10: mov rcx, rbx
    rcx = v8435;

    // 0x14290ac17: mov rdx, rbx
    rdx = v8435;

    // 0x14290ac4b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7075;

    // 0x14290ac65: mov rsi, rcx
    rsi = v8551;

    // 0x14290ac6b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7119;

    // 0x14290acc4: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v6544;

    // 0x14290acd6: mov r15, qword ptr [rbp - 0x10]
    r15 = v7027;

    // 0x14290ada8: mov r8, r15
    r8 = v8767;

    // 0x14290add8: mov r15, qword ptr [rbp - 0x18]
    r15 = v6629;

    // 0x14290ae0e: mov r10, r8
    r10 = v9099;

    // 0x14290aebc: mov rcx, qword ptr [rbp - 8]
    rcx = v5662;

    // 0x14290aeea: mov rax, rcx
    rax = v9527;

    // 0x14290aeed: mov r9, rcx
    r9 = v9527;

    // 0x14290af3d: mov r8, r9
    r8 = v9601;

    // 0x14290af90: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6604;

    // 0x14290af96: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6633;

    // 0x14290afa2: mov rcx, rsi
    rcx = v9890;

    // 0x14290afa9: or r13, rcx
    r13 = v9894;

    // 0x14290afb0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6661;

    // 0x14290afd0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6699;

    // 0x14290afdf: mov r9, rsi
    r9 = v9973;

    // 0x14290afe9: mov r8, rdi
    r8 = v9993;

    // 0x14290b004: or r13, rsi
    r13 = v10016;

    // 0x14290b058: or r13, rax
    r13 = v10149;

    // 0x14290b05b: mov rdx, r15
    rdx = v9170;

    // 0x14290b066: mov rax, rcx
    rax = v10184;

    // 0x14290b069: mov rdi, rcx
    rdi = v10184;

    // 0x14290b07d: or r13, rax
    r13 = v10190;

    // 0x14290b0d4: or r13, rdi
    r13 = v10333;

    // 0x14290b132: or r13, rax
    r13 = v10496;

    // 0x14290b135: mov rsi, r14
    rsi = v7872;

    // 0x14290b13d: mov r14, qword ptr [rbp - 8]
    r14 = v5662;

    // 0x14290b150: mov rax, r8
    rax = v10551;

    // 0x14290b164: or r13, rax
    r13 = v10555;

    // 0x14290b16f: mov r10, rsi
    r10 = v10519;

    // 0x14290b1bf: or r13, r8
    r13 = v10698;

    // 0x14290b21a: or r13, rax
    r13 = v10849;

    // 0x14290b223: mov r10, qword ptr [rbp - 0x10]
    r10 = v7027;

    // 0x14290b232: mov rax, rdx
    rax = v10900;

    // 0x14290b235: mov rsi, rdx
    rsi = v10900;

    // 0x14290b249: or r13, rax
    r13 = v10906;

    // 0x14290b258: mov r14, r15
    r14 = v9170;

    // 0x14290b269: mov rdx, r11
    rdx = v6600;

    // 0x14290b26c: mov r15, r11
    r15 = v6600;

    // 0x14290b27a: mov rdx, r12
    rdx = v8747;

    // 0x14290b281: mov rax, r14
    rax = v10945;

    // 0x14290b28c: mov rax, r10
    rax = v10881;

    // 0x14290b2ce: or r13, rdi
    r13 = v11114;

    // 0x14290b2d4: mov rdi, r11
    rdi = v6600;

    // 0x14290b2df: mov rdi, r12
    rdi = v8747;

    // 0x14290b2e6: mov r8, r14
    r8 = v10945;

    // 0x14290b2f4: mov r8, r10
    r8 = v10881;

    // 0x14290b340: or r13, rax
    r13 = v11320;

    // 0x14290b34d: mov rsi, r13
    rsi = v11336;

    // 0x14290b350: xor rsi, rdx
    rsi = v11343;

    // 0x14290b357: mov rcx, rsi
    rcx = v11354;

    // 0x14290b35e: mov rax, rsi
    rax = v11354;

    // 0x14290b368: mov rdi, r13
    rdi = v11336;

    // 0x14290b375: xor rdi, r9
    rdi = v11385;

    // 0x14290b37c: mov rcx, rdi
    rcx = v11394;

    // 0x14290b383: mov r8, rdi
    r8 = v11394;

    // 0x14290b3bd: mov rax, r14
    rax = v10945;

    // 0x14290b3c8: mov rsi, r10
    rsi = v10881;

    // 0x14290b3cf: mov rax, r11
    rax = v6600;

    // 0x14290b3dd: mov rcx, r12
    rcx = v8747;

    // 0x14290b3ec: mov rax, r14
    rax = v10945;

    // 0x14290b3f7: mov rdx, r10
    rdx = v10881;

    // 0x14290b3fe: mov rax, r11
    rax = v6600;

    // 0x14290b40c: mov rax, r12
    rax = v8747;

    // 0x14290b43d: mov rsi, r14
    rsi = v10945;

    // 0x14290b448: mov rsi, r10
    rsi = v10881;

    // 0x14290b44f: mov r9, r11
    r9 = v6600;

    // 0x14290b45d: mov r9, r12
    r9 = v8747;

    // 0x14290b48b: mov rsi, r10
    rsi = v10881;

    // 0x14290b4a4: mov rdx, r14
    rdx = v10945;

    // 0x14290b4b2: mov rdx, r10
    rdx = v10881;

    // 0x14290b4be: mov rsi, r11
    rsi = v6600;

    // 0x14290b4cc: mov r11, r12
    r11 = v8747;

    // 0x14290b4cf: mov rsi, r12
    rsi = v8747;

    // 0x14290b4f2: mov rcx, r14
    rcx = v10945;

    // 0x14290b506: mov rcx, r15
    rcx = v10980;

    // 0x14290b50e: mov r9, r15
    r9 = v10980;

    // 0x14290b559: mov r8, r10
    r8 = v10881;

    // 0x14290b5e3: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v10982;

    // 0x14290b60a: mov r8, qword ptr [rbp - 0x50]
    r8 = v11011;

    // 0x14290b671: mov r8, qword ptr [rbp - 0x10]
    r8 = v7027;

    // 0x14290b730: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v11520;

    // 0x14290b739: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11491;

    // 0x14290b743: mov rcx, rsi
    rcx = v12986;

    // 0x14290b74a: or rdx, rcx
    rdx = v12990;

    // 0x14290b752: mov r8, rdi
    r8 = v13011;

    // 0x14290b755: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v11601;

    // 0x14290b783: mov r10, qword ptr [rbp - 0x38]
    r10 = v11572;

    // 0x14290b79e: or rdx, r8
    rdx = v13119;

    // 0x14290b7f0: or rdx, rax
    rdx = v13252;

    // 0x14290b804: mov rax, rsi
    rax = v13280;

    // 0x14290b818: or rdx, rax
    rdx = v13284;

    // 0x14290b870: or rdx, r8
    rdx = v13420;

    // 0x14290b8cb: or rdx, rax
    rdx = v13555;

    // 0x14290b8ce: mov r15, qword ptr [rbp - 0x70]
    r15 = v4221;

    // 0x14290b8d5: mov rdi, qword ptr [rbp - 8]
    rdi = v5662;

    // 0x14290b8df: mov rax, rcx
    rax = v13583;

    // 0x14290b8e2: mov r8, rcx
    r8 = v13583;

    // 0x14290b8f6: or rdx, rax
    rdx = v13589;

    // 0x14290b94b: mov r14, r10
    r14 = v13730;

    // 0x14290b952: or rdx, r14
    rdx = v13734;

    // 0x14290b99b: mov rax, r11
    rax = v13868;

    // 0x14290b9a2: or rdx, rax
    rdx = v13872;

    // 0x14290b9a5: mov rdi, qword ptr [rbp - 0x200]
    rdi = v11914;

    // 0x14290b9ac: mov rax, qword ptr [rbp - 0x1f8]
    rax = v11952;

    // 0x14290b9b9: mov rax, rcx
    rax = v13898;

    // 0x14290b9cd: or rdx, rax
    rdx = v13902;

    // 0x14290b9d0: mov rax, rdi
    rax = v13886;

    // 0x14290b9f5: mov rsi, qword ptr [rbp - 0x210]
    rsi = v12068;

    // 0x14290ba01: mov r8, rsi
    r8 = v13990;

    // 0x14290ba04: mov rdi, qword ptr [rbp - 0x218]
    rdi = v12030;

    // 0x14290ba1b: or rdx, rsi
    rdx = v14033;

    // 0x14290ba21: mov rsi, rdi
    rsi = v14002;

    // 0x14290ba31: mov rdi, rsi
    rdi = v14072;

    // 0x14290ba78: or rdx, rax
    rdx = v14185;

    // 0x14290ba85: mov r8, rdx
    r8 = v14192;

    // 0x14290ba88: xor r8, rsi
    r8 = v14199;

    // 0x14290ba8f: mov rcx, r8
    rcx = v14210;

    // 0x14290ba96: mov rax, r8
    rax = v14210;

    // 0x14290baad: mov r14, rdx
    r14 = v14192;

    // 0x14290bab0: xor r14, rbx
    r14 = v14246;

    // 0x14290bab7: mov rcx, r14
    rcx = v14257;

    // 0x14290babe: mov r8, r14
    r8 = v14257;

    // 0x14290baf2: mov rsi, r13
    rsi = v11336;

    // 0x14290baf5: xor rsi, rax
    rsi = v14327;

    // 0x14290bafc: mov rcx, rsi
    rcx = v14338;

    // 0x14290bb03: mov r14, rsi
    r14 = v14338;

    // 0x14290bb14: mov rdi, qword ptr [rbp - 0x220]
    rdi = v11441;

    // 0x14290bb3a: mov rsi, rdx
    rsi = v14192;

    // 0x14290bb3d: xor rsi, r15
    rsi = v14406;

    // 0x14290bb44: mov rcx, rsi
    rcx = v14417;

    // 0x14290bb4b: mov r14, rsi
    r14 = v14417;

    // 0x14290bb7c: xor rdx, r14
    rdx = v14483;

    // 0x14290bb83: mov rcx, rdx
    rcx = v14492;

    // 0x14290bb8a: mov r15, rdx
    r15 = v14492;

    // 0x14290bbba: xor r13, r8
    r13 = v14558;

    // 0x14290bbc1: mov rcx, r13
    rcx = v14567;

    // 0x14290bbc8: mov r14, r13
    r14 = v14567;

    // 0x14290bc0d: mov rax, qword ptr [rbp - 0x260]
    rax = v6119;

    // 0x14290bc37: add rdx, qword ptr [rbp - 0x60]
    rdx = t115;

    // 0x14290bc3b: mov rbx, qword ptr [rbp - 0x268]
    rbx = v6042;

    // 0x14290bc42: or rbx, qword ptr [rbp - 0x1c8]
    rbx = v2865;

    // 0x14290bc49: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4750;

    // 0x14290bc4d: or rbx, rsi
    rbx = v14719;

    // 0x14290bc50: imul rdx, rbx
    rdx = v14709;

    // 0x14290bc54: add rdx, rcx
    rdx = t116;

    // 0x14290bc65: imul rax, rbx
    rax = v14758;

    // 0x14290bc76: imul rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x14290bc89: imul rax, rbx
    rax = v14789;

    // 0x14290bc9a: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v3480;

    // 0x14290bcb0: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v3157;

    // 0x14290bcb7: sub rax, rdx
    rax = v14820;

    // 0x14290bcde: add rdx, rax
    rdx = v14832;

    // 0x14290bce1: sub rcx, rax
    rcx = v14838;

    // 0x14290bce4: sub r8, rax
    r8 = v14844;

    // 0x14290bceb: add rdx, rcx
    rdx = v14872;

    // 0x14290bcee: sub r8, rcx
    r8 = v14864;

    // 0x14290bcf9: add r8, rdx
    r8 = v14876;

    // 0x14290bd0d: imul rax, rbx
    rax = v14915;

    // 0x14290bd1e: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v3159;

    // 0x14290bd2d: mov rax, qword ptr [rbp - 0x140]
    rax = v3262;

    // 0x14290bd34: sub rax, qword ptr [rbp - 0x290]
    rax = t117;

    // 0x14290bd45: add rax, rcx
    rax = t118;

    // 0x14290bd50: add rax, qword ptr [rbp - 0x298]
    rax = v5533;

    // 0x14290bd82: mov rdx, rax
    rdx = v15025;

    // 0x14290bd85: xor rdx, rdi
    rdx = v15027;

    // 0x14290bd8c: mov rcx, rdx
    rcx = v15038;

    // 0x14290bd93: mov rsi, rdx
    rsi = v15038;

    // 0x14290bdaa: mov r9, rax
    r9 = v15025;

    // 0x14290bdad: xor r9, r8
    r9 = v15074;

    // 0x14290bdb4: mov rcx, r9
    rcx = v15085;

    // 0x14290bdbb: mov rdx, r9
    rdx = v15085;

    // 0x14290bddd: mov r8, rax
    r8 = v15025;

    // 0x14290bde0: xor r8, rdi
    r8 = v15136;

    // 0x14290bde7: mov rcx, r8
    rcx = v15147;

    // 0x14290bdee: mov r9, r8
    r9 = v15147;

    // 0x14290be1c: or rsi, rcx
    rsi = v15178;

    // 0x14290be29: xor rax, rdi
    rax = v15219;

    // 0x14290be30: mov rcx, rax
    rcx = v15228;

    // 0x14290be37: mov r8, rax
    r8 = v15228;

    // 0x14290be58: or rax, rsi
    rax = v15212;

    // 0x14290be88: mov r8, rdx
    r8 = v15333;

    // 0x14290be8b: xor r8, rdi
    r8 = v15335;

    // 0x14290be92: mov rcx, r8
    rcx = v15346;

    // 0x14290be99: mov rsi, r8
    rsi = v15346;

    // 0x14290beb4: mov r8, rdx
    r8 = v15333;

    // 0x14290beb7: xor r8, rdi
    r8 = v15386;

    // 0x14290bebe: mov rcx, r8
    rcx = v15397;

    // 0x14290bec5: mov r9, r8
    r9 = v15397;

    // 0x14290bef0: mov r9, rdx
    r9 = v15333;

    // 0x14290bef3: xor r9, r8
    r9 = v15453;

    // 0x14290befa: mov rcx, r9
    rcx = v15464;

    // 0x14290bf01: mov rbx, r9
    rbx = v15464;

    // 0x14290bf2c: xor rdx, r9
    rdx = v15520;

    // 0x14290bf33: mov rcx, rdx
    rcx = v15529;

    // 0x14290bf3a: mov rbx, rdx
    rbx = v15529;

    // 0x14290bf44: or r8, rdi
    r8 = v15446;

    // 0x14290bf62: or rcx, r8
    rcx = v15558;

    // 0x14290bf9b: mov rdi, rax
    rdi = v15673;

    // 0x14290bf9e: xor rdi, rsi
    rdi = v15675;

    // 0x14290bfa5: mov rcx, rdi
    rcx = v15686;

    // 0x14290bfac: mov rdx, rdi
    rdx = v15686;

    // 0x14290bfc3: mov r9, rax
    r9 = v15673;

    // 0x14290bfc6: xor r9, r8
    r9 = v15722;

    // 0x14290bfcd: mov rcx, r9
    rcx = v15733;

    // 0x14290bfd4: mov rdi, r9
    rdi = v15733;

    // 0x14290bff6: mov r8, rax
    r8 = v15673;

    // 0x14290bff9: xor r8, rsi
    r8 = v15784;

    // 0x14290c000: mov rcx, r8
    rcx = v15795;

    // 0x14290c007: mov r9, r8
    r9 = v15795;

    // 0x14290c035: or rsi, rcx
    rsi = v15826;

    // 0x14290c042: xor rax, rdi
    rax = v15867;

    // 0x14290c049: mov rcx, rax
    rcx = v15876;

    // 0x14290c050: mov r8, rax
    r8 = v15876;

    // 0x14290c073: or rax, rsi
    rax = v15860;

    // 0x14290c087: mov rax, qword ptr [rbp - 0x238]
    rax = v11101;

    // 0x14290c097: mov rcx, qword ptr [rbp - 0x230]
    rcx = v11307;

    // 0x14290c0b2: mov rdi, rax
    rdi = v16012;

    // 0x14290c0b5: xor rdi, rsi
    rdi = v16014;

    // 0x14290c0bc: mov rcx, rdi
    rcx = v16025;

    // 0x14290c0c3: mov rdx, rdi
    rdx = v16025;

    // 0x14290c0d7: mov r9, rax
    r9 = v16012;

    // 0x14290c0da: xor r9, r8
    r9 = v16054;

    // 0x14290c0e1: mov rcx, r9
    rcx = v16065;

    // 0x14290c0e8: mov rbx, r9
    rbx = v16065;

    // 0x14290c11a: mov r8, rax
    r8 = v16012;

    // 0x14290c11d: xor r8, rsi
    r8 = v16132;

    // 0x14290c124: mov rcx, r8
    rcx = v16143;

    // 0x14290c12b: mov r9, r8
    r9 = v16143;

    // 0x14290c14c: or rsi, rdi
    rsi = v16125;

    // 0x14290c159: xor rax, rdi
    rax = v16206;

    // 0x14290c160: mov rcx, rax
    rcx = v16215;

    // 0x14290c167: mov r8, rax
    r8 = v16215;

    // 0x14290c18a: or rax, rsi
    rax = v16199;

    // 0x14290c1a8: mov r9, qword ptr [rbp - 0x228]
    r9 = v12008;

    // 0x14290c1af: mov rsi, r9
    rsi = v16313;

    // 0x14290c1b2: xor rsi, rdx
    rsi = v16311;

    // 0x14290c1b9: mov rcx, rsi
    rcx = v16324;

    // 0x14290c1c0: mov rax, rsi
    rax = v16324;

    // 0x14290c1d7: mov r8, r9
    r8 = v16313;

    // 0x14290c1da: xor r8, rdi
    r8 = v16360;

    // 0x14290c1e1: mov rcx, r8
    rcx = v16371;

    // 0x14290c1e8: mov rsi, r8
    rsi = v16371;

    // 0x14290c20a: mov rdi, r9
    rdi = v16313;

    // 0x14290c20d: xor rdi, rdx
    rdi = v16422;

    // 0x14290c214: mov rcx, rdi
    rcx = v16433;

    // 0x14290c21b: mov r8, rdi
    r8 = v16433;

    // 0x14290c222: shr r8, cl
    r8 = v16448;

    // 0x14290c249: or rdx, rcx
    rdx = v16464;

    // 0x14290c256: mov r8, r9
    r8 = v16313;

    // 0x14290c259: xor r8, rsi
    r8 = v16505;

    // 0x14290c260: mov rcx, r8
    rcx = v16516;

    // 0x14290c267: mov rdi, r8
    rdi = v16516;

    // 0x14290c28a: or rax, rdx
    rax = v16498;

    // 0x14290c299: mov rax, qword ptr [rbp - 0x2a8]
    rax = v7253;

    // 0x14290c2a9: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v7457;

    // 0x14290c2c4: mov rdi, rax
    rdi = v16650;

    // 0x14290c2c7: xor rdi, rsi
    rdi = v16652;

    // 0x14290c2ce: mov rcx, rdi
    rcx = v16663;

    // 0x14290c2d5: mov rdx, rdi
    rdx = v16663;

    // 0x14290c2e9: mov r9, rax
    r9 = v16650;

    // 0x14290c2ec: xor r9, r8
    r9 = v16692;

    // 0x14290c2f3: mov rcx, r9
    rcx = v16703;

    // 0x14290c2fa: mov rbx, r9
    rbx = v16703;

    // 0x14290c32c: mov r8, rax
    r8 = v16650;

    // 0x14290c32f: xor r8, rsi
    r8 = v16770;

    // 0x14290c336: mov rcx, r8
    rcx = v16781;

    // 0x14290c33d: mov r9, r8
    r9 = v16781;

    // 0x14290c35e: or rsi, rdi
    rsi = v16763;

    // 0x14290c36b: xor rax, rdi
    rax = v16844;

    // 0x14290c372: mov rcx, rax
    rcx = v16853;

    // 0x14290c379: mov r8, rax
    r8 = v16853;

    // 0x14290c39c: or rax, rsi
    rax = v16837;

    // 0x14290c3a2: mov rax, qword ptr [rbp - 0x2c0]
    rax = v6789;

    // 0x14290c3b2: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v6980;

    // 0x14290c3d3: mov r8, rax
    r8 = v16980;

    // 0x14290c3d6: xor r8, rdi
    r8 = v16982;

    // 0x14290c3dd: mov rcx, r8
    rcx = v16993;

    // 0x14290c3e4: mov rsi, r8
    rsi = v16993;

    // 0x14290c3f8: and r14, rcx
    r14 = v17022;

    // 0x14290c40f: mov r8, rax
    r8 = v16980;

    // 0x14290c412: xor r8, rdi
    r8 = v17049;

    // 0x14290c419: mov rcx, r8
    rcx = v17060;

    // 0x14290c420: mov rdx, r8
    rdx = v17060;

    // 0x14290c427: shr rdx, cl
    rdx = v17075;

    // 0x14290c43e: mov r9, rax
    r9 = v16980;

    // 0x14290c441: xor r9, r8
    r9 = v17107;

    // 0x14290c448: mov rcx, r9
    rcx = v17118;

    // 0x14290c44f: mov rdi, r9
    rdi = v17118;

    // 0x14290c47a: xor rax, rsi
    rax = v17174;

    // 0x14290c481: mov rcx, rax
    rcx = v17183;

    // 0x14290c488: mov r8, rax
    r8 = v17183;

    // 0x14290c49f: or rcx, rbx
    rcx = v17149;

    // 0x14290c4bb: or rax, rcx
    rax = v17221;

    // 0x14290c4d1: and r14, r15
    r14 = v17286;

    // 0x14290c500: mov rdi, rax
    rdi = v17342;

    // 0x14290c503: xor rdi, rsi
    rdi = v17344;

    // 0x14290c50a: mov rcx, rdi
    rcx = v17355;

    // 0x14290c511: mov rdx, rdi
    rdx = v17355;

    // 0x14290c525: mov r9, rax
    r9 = v17342;

    // 0x14290c528: xor r9, r8
    r9 = v17384;

    // 0x14290c52f: mov rcx, r9
    rcx = v17395;

    // 0x14290c536: mov rbx, r9
    rbx = v17395;

    // 0x14290c568: mov r8, rax
    r8 = v17342;

    // 0x14290c56b: xor r8, rdi
    r8 = v17462;

    // 0x14290c572: mov rcx, r8
    rcx = v17473;

    // 0x14290c579: mov r9, r8
    r9 = v17473;

    // 0x14290c59a: or rdi, rsi
    rdi = v17455;

    // 0x14290c5a7: xor rax, rsi
    rax = v17536;

    // 0x14290c5ae: mov rcx, rax
    rcx = v17545;

    // 0x14290c5b5: mov r8, rax
    r8 = v17545;

    // 0x14290c5d8: or rax, rdi
    rax = v17529;

    // 0x14290c5df: mov rax, qword ptr [rbp - 0x250]
    rax = v10320;

    // 0x14290c5ef: mov rcx, qword ptr [rbp - 0x248]
    rcx = v10483;

    // 0x14290c610: mov r8, rax
    r8 = v17672;

    // 0x14290c613: xor r8, rdi
    r8 = v17674;

    // 0x14290c61a: mov rcx, r8
    rcx = v17685;

    // 0x14290c621: mov rdx, r8
    rdx = v17685;

    // 0x14290c635: and r14, r13
    r14 = v17714;

    // 0x14290c64c: mov r8, rax
    r8 = v17672;

    // 0x14290c64f: xor r8, rsi
    r8 = v17741;

    // 0x14290c656: mov rcx, r8
    rcx = v17752;

    // 0x14290c65d: mov rdi, r8
    rdi = v17752;

    // 0x14290c67b: mov r9, rax
    r9 = v17672;

    // 0x14290c67e: xor r9, r8
    r9 = v17799;

    // 0x14290c685: mov rcx, r9
    rcx = v17810;

    // 0x14290c68c: mov rsi, r9
    rsi = v17810;

    // 0x14290c6b7: xor rax, rdi
    rax = v17866;

    // 0x14290c6be: mov rcx, rax
    rcx = v17875;

    // 0x14290c6c5: mov r8, rax
    r8 = v17875;

    // 0x14290c6cc: shr r8, cl
    r8 = v17890;

    // 0x14290c6dc: or rcx, rbx
    rcx = v17841;

    // 0x14290c6f8: or rax, rcx
    rax = v17913;

    // 0x14290c6fe: mov rbx, rdx
    rbx = v17961;

    // 0x14290c72c: mov rdi, rax
    rdi = v18012;

    // 0x14290c72f: xor rdi, rsi
    rdi = v18014;

    // 0x14290c736: mov rcx, rdi
    rcx = v18025;

    // 0x14290c73d: mov rdx, rdi
    rdx = v18025;

    // 0x14290c751: mov r9, rax
    r9 = v18012;

    // 0x14290c754: xor r9, r8
    r9 = v18054;

    // 0x14290c75b: mov rcx, r9
    rcx = v18065;

    // 0x14290c762: mov r10, r9
    r10 = v18065;

    // 0x14290c794: mov r8, rax
    r8 = v18012;

    // 0x14290c797: xor r8, rdi
    r8 = v18132;

    // 0x14290c79e: mov rcx, r8
    rcx = v18143;

    // 0x14290c7a5: mov r9, r8
    r9 = v18143;

    // 0x14290c7c6: or rdi, rsi
    rdi = v18125;

    // 0x14290c7d3: xor rax, rsi
    rax = v18206;

    // 0x14290c7da: mov rcx, rax
    rcx = v18215;

    // 0x14290c7e1: mov r8, rax
    r8 = v18215;

    // 0x14290c802: mov rsi, rbx
    rsi = v17963;

    // 0x14290c808: or rax, rdi
    rax = v18199;

    // 0x14290c80e: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v8027;

    // 0x14290c81e: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v8178;

    // 0x14290c83a: mov rdi, rdx
    rdi = v18330;

    // 0x14290c83d: xor rdi, r9
    rdi = v18332;

    // 0x14290c844: mov rcx, rdi
    rcx = v18343;

    // 0x14290c84b: mov r8, rdi
    r8 = v18343;

    // 0x14290c862: mov r11, rdx
    r11 = v18330;

    // 0x14290c865: xor r11, r10
    r11 = v18379;

    // 0x14290c86c: mov rcx, r11
    rcx = v18390;

    // 0x14290c873: mov rdi, r11
    rdi = v18390;

    // 0x14290c895: mov r10, rdx
    r10 = v18330;

    // 0x14290c898: xor r10, r9
    r10 = v18441;

    // 0x14290c89f: mov rcx, r10
    rcx = v18452;

    // 0x14290c8a6: mov r11, r10
    r11 = v18452;

    // 0x14290c8d4: or r8, rcx
    r8 = v18483;

    // 0x14290c8e1: xor rdx, r9
    rdx = v18524;

    // 0x14290c8e8: mov rcx, rdx
    rcx = v18533;

    // 0x14290c8ef: mov r10, rdx
    r10 = v18533;

    // 0x14290c914: or rcx, r8
    rcx = v18517;

    // 0x14290c91b: mov rcx, qword ptr [rbp - 0x280]
    rcx = v10685;

    // 0x14290c92b: mov rdx, qword ptr [rbp - 0x278]
    rdx = v10836;

    // 0x14290c94a: mov r11, rdx
    r11 = v18660;

    // 0x14290c94d: xor r11, r9
    r11 = v18662;

    // 0x14290c954: mov rcx, r11
    rcx = v18673;

    // 0x14290c95b: mov r8, r11
    r8 = v18673;

    // 0x14290c97d: mov rdi, rdx
    rdi = v18660;

    // 0x14290c980: xor rdi, rax
    rdi = v18723;

    // 0x14290c987: mov rcx, rdi
    rcx = v18734;

    // 0x14290c98e: mov r9, rdi
    r9 = v18734;

    // 0x14290c995: shr r9, cl
    r9 = v18749;

    // 0x14290c9b9: mov r9, rdx
    r9 = v18660;

    // 0x14290c9bc: xor r9, rdi
    r9 = v18790;

    // 0x14290c9c3: mov rcx, r9
    rcx = v18801;

    // 0x14290c9ca: mov r11, r9
    r11 = v18801;

    // 0x14290c9f5: xor rdx, rdi
    rdx = v18857;

    // 0x14290c9fc: mov rcx, rdx
    rcx = v18866;

    // 0x14290ca03: mov r11, rdx
    r11 = v18866;

    // 0x14290ca0d: or r9, rax
    r9 = v18783;

    // 0x14290ca29: or rax, r9
    rax = v18895;

    // 0x14290ca63: mov r9, rax
    r9 = v18996;

    // 0x14290ca66: xor r9, r8
    r9 = v18998;

    // 0x14290ca6d: mov rcx, r9
    rcx = v19009;

    // 0x14290ca74: mov rdx, r9
    rdx = v19009;

    // 0x14290ca95: mov r9, rax
    r9 = v18996;

    // 0x14290ca98: xor r9, rdi
    r9 = v19064;

    // 0x14290ca9f: mov rcx, r9
    rcx = v19075;

    // 0x14290caa6: mov r8, r9
    r8 = v19075;

    // 0x14290cac4: mov r11, rax
    r11 = v18996;

    // 0x14290cac7: xor r11, r9
    r11 = v19122;

    // 0x14290cace: mov rcx, r11
    rcx = v19133;

    // 0x14290cad5: mov rdi, r11
    rdi = v19133;

    // 0x14290cadc: shr rdi, cl
    rdi = v19148;

    // 0x14290cb00: xor rax, r8
    rax = v19189;

    // 0x14290cb07: mov rcx, rax
    rcx = v19198;

    // 0x14290cb0e: mov r9, rax
    r9 = v19198;

    // 0x14290cb25: or rcx, rbx
    rcx = v19164;

    // 0x14290cb41: or rax, rcx
    rax = v19236;

    // 0x14290cb55: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v6391;

    // 0x14290cb69: mov r8, r10
    r8 = v19299;

    // 0x14290cb6c: xor r8, rax
    r8 = v19306;

    // 0x14290cb73: mov rcx, r8
    rcx = v19317;

    // 0x14290cb7a: mov rdx, r8
    rdx = v19317;

    // 0x14290cb9b: mov r8, r10
    r8 = v19299;

    // 0x14290cb9e: xor r8, rdi
    r8 = v19372;

    // 0x14290cba5: mov rcx, r8
    rcx = v19383;

    // 0x14290cbac: mov rax, r8
    rax = v19383;

    // 0x14290cbca: mov r9, r10
    r9 = v19299;

    // 0x14290cbcd: xor r9, r8
    r9 = v19430;

    // 0x14290cbd4: mov rcx, r9
    rcx = v19441;

    // 0x14290cbdb: mov rdi, r9
    rdi = v19441;

    // 0x14290cc06: mov r9, r10
    r9 = v19299;

    // 0x14290cc09: xor r9, rdx
    r9 = v19497;

    // 0x14290cc10: mov rcx, r9
    rcx = v19508;

    // 0x14290cc17: mov r8, r9
    r8 = v19508;

    // 0x14290cc2e: or rcx, r11
    rcx = v19472;

    // 0x14290cc4a: or rax, rcx
    rax = v19546;

    // 0x14290cc52: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5799;

    // 0x14290cc66: mov r8, r10
    r8 = v19606;

    // 0x14290cc69: xor r8, rdi
    r8 = v19613;

    // 0x14290cc70: mov rcx, r8
    rcx = v19624;

    // 0x14290cc77: mov rax, r8
    rax = v19624;

    // 0x14290cc99: mov r8, r10
    r8 = v19606;

    // 0x14290cc9c: xor r8, rdx
    r8 = v19678;

    // 0x14290cca3: mov rcx, r8
    rcx = v19689;

    // 0x14290ccaa: mov rdi, r8
    rdi = v19689;

    // 0x14290ccc8: mov r9, r10
    r9 = v19606;

    // 0x14290cccb: xor r9, r8
    r9 = v19736;

    // 0x14290ccd2: mov rcx, r9
    rcx = v19747;

    // 0x14290ccd9: mov rdx, r9
    rdx = v19747;

    // 0x14290cce0: shr rdx, cl
    rdx = v19762;

    // 0x14290cd04: mov r9, r10
    r9 = v19606;

    // 0x14290cd07: xor r9, rdi
    r9 = v19803;

    // 0x14290cd0e: mov rcx, r9
    rcx = v19814;

    // 0x14290cd15: mov r8, r9
    r8 = v19814;

    // 0x14290cd2c: or rcx, r11
    rcx = v19778;

    // 0x14290cd48: or rax, rcx
    rax = v19852;

    // 0x14290cd5e: and r12, rax
    r12 = v19917;

    // 0x14290cd6a: mov r11, qword ptr [rbp - 0x2f0]
    r11 = v6497;

    // 0x14290cd7e: mov rdi, r11
    rdi = v19937;

    // 0x14290cd81: xor rdi, rdx
    rdi = v19944;

    // 0x14290cd88: mov rcx, rdi
    rcx = v19955;

    // 0x14290cd8f: mov rax, rdi
    rax = v19955;

    // 0x14290cda6: mov r9, r11
    r9 = v19937;

    // 0x14290cda9: xor r9, r8
    r9 = v19991;

    // 0x14290cdb0: mov rcx, r9
    rcx = v20002;

    // 0x14290cdb7: mov rdi, r9
    rdi = v20002;

    // 0x14290cdd9: mov r8, r11
    r8 = v19937;

    // 0x14290cddc: xor r8, rdx
    r8 = v20053;

    // 0x14290cde3: mov rcx, r8
    rcx = v20064;

    // 0x14290cdea: mov r9, r8
    r9 = v20064;

    // 0x14290ce18: or rdx, rcx
    rdx = v20095;

    // 0x14290ce25: mov r9, r11
    r9 = v19937;

    // 0x14290ce28: xor r9, rdi
    r9 = v20136;

    // 0x14290ce2f: mov rcx, r9
    rcx = v20147;

    // 0x14290ce36: mov r8, r9
    r8 = v20147;

    // 0x14290ce59: or rax, rdx
    rax = v20129;

    // 0x14290ce65: and r12, r15
    r12 = v17286;

    // 0x14290ce6b: mov rax, qword ptr [rbp - 0xd0]
    rax = v5666;

    // 0x14290ce7f: mov rdi, rax
    rdi = v20250;

    // 0x14290ce82: mov r10, rax
    r10 = v20250;

    // 0x14290ce85: xor rdi, rdx
    rdi = v20257;

    // 0x14290ce8c: mov rcx, rdi
    rcx = v20270;

    // 0x14290ce93: mov rax, rdi
    rax = v20270;

    // 0x14290cea7: mov r9, r10
    r9 = v20261;

    // 0x14290ceaa: xor r9, r8
    r9 = v20299;

    // 0x14290ceb1: mov rcx, r9
    rcx = v20310;

    // 0x14290ceb8: mov r11, r9
    r11 = v20310;

    // 0x14290ceea: mov r8, r10
    r8 = v20261;

    // 0x14290ceed: xor r8, rdx
    r8 = v20377;

    // 0x14290cef4: mov rcx, r8
    rcx = v20388;

    // 0x14290cefb: mov r9, r8
    r9 = v20388;

    // 0x14290cf1c: or rdx, rdi
    rdx = v20370;

    // 0x14290cf29: mov r9, r10
    r9 = v20261;

    // 0x14290cf2c: xor r9, rdi
    r9 = v20451;

    // 0x14290cf33: mov rcx, r9
    rcx = v20462;

    // 0x14290cf3a: mov r8, r9
    r8 = v20462;

    // 0x14290cf5d: or rcx, rdx
    rcx = v20444;

    // 0x14290cf69: and r12, r13
    r12 = v17714;

    // 0x14290cf6c: mov r10, qword ptr [rbp - 0x20]
    r10 = v5570;

    // 0x14290cf7d: mov r8, r10
    r8 = v20558;

    // 0x14290cf80: xor r8, rdx
    r8 = v20565;

    // 0x14290cf87: mov rcx, r8
    rcx = v20576;

    // 0x14290cf8e: mov rdi, r8
    rdi = v20576;

    // 0x14290cf98: or r12, rax
    r12 = 0xffffffffffffffff;

    // 0x14290cfac: mov r8, r10
    r8 = v20558;

    // 0x14290cfaf: xor r8, rdx
    r8 = v20623;

    // 0x14290cfb6: mov rcx, r8
    rcx = v20634;

    // 0x14290cfbd: mov rax, r8
    rax = v20634;

    // 0x14290cfe8: mov r8, r10
    r8 = v20558;

    // 0x14290cfeb: xor r8, rdi
    r8 = v20690;

    // 0x14290cff2: mov rcx, r8
    rcx = v20701;

    // 0x14290cff9: mov r9, r8
    r9 = v20701;

    // 0x14290d024: mov r9, r10
    r9 = v20558;

    // 0x14290d027: xor r9, r8
    r9 = v20757;

    // 0x14290d02e: mov rcx, r9
    rcx = v20768;

    // 0x14290d031: mov r10, r9
    r10 = v20768;

    // 0x14290d03f: or rdi, rdx
    rdi = v20683;

    // 0x14290d05b: or rcx, rdi
    rcx = v20797;

    // 0x14290d061: mov r15, rax
    r15 = v20845;

    // 0x14290d064: neg r15
    r15 = 0xffffffffffffffff;

    // 0x14290d067: mov rcx, r14
    rcx = v17723;

    // 0x14290d074: mov r13, rsi
    r13 = v18273;

    // 0x14290d08e: sbb r13, rsi
    r13 = v20880;

    // 0x14290d091: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5765;

    // 0x14290d0a5: mov rsi, r9
    rsi = v20942;

    // 0x14290d0a8: xor rsi, rdx
    rsi = v20949;

    // 0x14290d0af: mov rcx, rsi
    rcx = v20960;

    // 0x14290d0b6: mov rdi, rsi
    rdi = v20960;

    // 0x14290d0d1: mov r8, r9
    r8 = v20942;

    // 0x14290d0d4: xor r8, rsi
    r8 = v21000;

    // 0x14290d0db: mov rcx, r8
    rcx = v21011;

    // 0x14290d0e2: mov rdx, r8
    rdx = v21011;

    // 0x14290d10d: mov r8, r9
    r8 = v20942;

    // 0x14290d110: xor r8, rdi
    r8 = v21067;

    // 0x14290d117: mov rcx, r8
    rcx = v21078;

    // 0x14290d11e: mov r14, r8
    r14 = v21078;

    // 0x14290d125: shr r14, cl
    r14 = v21093;

    // 0x14290d149: xor r9, r8
    r9 = v21134;

    // 0x14290d150: mov rcx, r9
    rcx = v21143;

    // 0x14290d157: mov r14, r9
    r14 = v21143;

    // 0x14290d15e: shr r14, cl
    r14 = v21158;

    // 0x14290d161: or rdi, rsi
    rdi = v21060;

    // 0x14290d17f: or rcx, rdi
    rcx = v21172;

    // 0x14290d19d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6169;

    // 0x14290d1a4: mov rsi, r10
    rsi = v21258;

    // 0x14290d1a7: xor rsi, rdx
    rsi = v21256;

    // 0x14290d1ae: mov rcx, rsi
    rcx = v21269;

    // 0x14290d1b5: mov rax, rsi
    rax = v21269;

    // 0x14290d1cc: mov r8, r10
    r8 = v21258;

    // 0x14290d1cf: xor r8, rdi
    r8 = v21305;

    // 0x14290d1d6: mov rcx, r8
    rcx = v21316;

    // 0x14290d1dd: mov rsi, r8
    rsi = v21316;

    // 0x14290d1f5: mov rdi, r10
    rdi = v21258;

    // 0x14290d202: xor rdi, r9
    rdi = v21369;

    // 0x14290d209: mov rcx, rdi
    rcx = v21378;

    // 0x14290d210: mov rdx, rdi
    rdx = v21378;

    // 0x14290d23b: mov rdi, r10
    rdi = v21258;

    // 0x14290d23e: xor rdi, rsi
    rdi = v21434;

    // 0x14290d245: mov rcx, rdi
    rcx = v21445;

    // 0x14290d248: mov r9, rdi
    r9 = v21445;

    // 0x14290d263: or rcx, r8
    rcx = v21409;

    // 0x14290d287: or rax, rcx
    rax = v21483;

    // 0x14290d2a8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5621;

    // 0x14290d2bc: mov rdi, r10
    rdi = v21570;

    // 0x14290d2bf: xor rdi, rdx
    rdi = v21577;

    // 0x14290d2c6: mov rcx, rdi
    rcx = v21588;

    // 0x14290d2cd: mov rsi, rdi
    rsi = v21588;

    // 0x14290d2ea: mov rdi, r10
    rdi = v21570;

    // 0x14290d2ed: xor rdi, rdx
    rdi = v21636;

    // 0x14290d2f4: mov rcx, rdi
    rcx = v21647;

    // 0x14290d2fb: mov rax, rdi
    rax = v21647;

    // 0x14290d326: mov rdi, r10
    rdi = v21570;

    // 0x14290d329: xor rdi, rsi
    rdi = v21703;

    // 0x14290d330: mov rcx, rdi
    rcx = v21714;

    // 0x14290d337: mov r8, rdi
    r8 = v21714;

    // 0x14290d362: mov r8, r10
    r8 = v21570;

    // 0x14290d365: xor r8, rdi
    r8 = v21770;

    // 0x14290d36c: mov rcx, r8
    rcx = v21781;

    // 0x14290d36f: mov r10, r8
    r10 = v21781;

    // 0x14290d37d: or rsi, rdx
    rsi = v21696;

    // 0x14290d399: or rax, rsi
    rax = v21810;

    // 0x14290d3ae: mov rax, qword ptr [rbp - 0x2f8]
    rax = v6413;

    // 0x14290d3c8: mov rsi, rax
    rsi = v21888;

    // 0x14290d3cb: mov r9, rax
    r9 = v21888;

    // 0x14290d3ce: xor rsi, rdx
    rsi = v21897;

    // 0x14290d3d5: mov rcx, rsi
    rcx = v21910;

    // 0x14290d3dc: mov rax, rsi
    rax = v21910;

    // 0x14290d3f3: mov r8, r9
    r8 = v21901;

    // 0x14290d3f6: xor r8, rdi
    r8 = v21946;

    // 0x14290d3fd: mov rcx, r8
    rcx = v21957;

    // 0x14290d404: mov rsi, r8
    rsi = v21957;

    // 0x14290d41c: mov rdi, r9
    rdi = v21901;

    // 0x14290d429: xor rdi, r11
    rdi = v22010;

    // 0x14290d430: mov rcx, rdi
    rcx = v22019;

    // 0x14290d437: mov rdx, rdi
    rdx = v22019;

    // 0x14290d462: mov rdi, r9
    rdi = v21901;

    // 0x14290d465: xor rdi, rsi
    rdi = v22075;

    // 0x14290d46c: mov rcx, rdi
    rcx = v22086;

    // 0x14290d46f: mov r9, rdi
    r9 = v22086;

    // 0x14290d48a: or rcx, r8
    rcx = v22050;

    // 0x14290d4b0: or rax, rcx
    rax = v22124;

    // 0x14290d4c3: mov r9, qword ptr [rbp - 0x120]
    r9 = v5574;

    // 0x14290d4d7: mov rdi, r9
    rdi = v22209;

    // 0x14290d4da: xor rdi, rsi
    rdi = v22216;

    // 0x14290d4e1: mov rcx, rdi
    rcx = v22227;

    // 0x14290d4e8: mov rax, rdi
    rax = v22227;

    // 0x14290d506: mov rsi, r9
    rsi = v22209;

    // 0x14290d509: xor rsi, rdx
    rsi = v22275;

    // 0x14290d510: mov rcx, rsi
    rcx = v22286;

    // 0x14290d517: mov rdi, rsi
    rdi = v22286;

    // 0x14290d542: mov rdi, r9
    rdi = v22209;

    // 0x14290d545: xor rdi, rsi
    rdi = v22342;

    // 0x14290d54c: mov rcx, rdi
    rcx = v22353;

    // 0x14290d553: mov r8, rdi
    r8 = v22353;

    // 0x14290d57e: mov r8, r9
    r8 = v22209;

    // 0x14290d581: xor r8, rcx
    r8 = v22409;

    // 0x14290d588: mov r9, rcx
    r9 = v22409;

    // 0x14290d58b: mov rcx, r8
    rcx = v22420;

    // 0x14290d592: mov rdi, r8
    rdi = v22420;

    // 0x14290d59c: or rsi, rdx
    rsi = v22335;

    // 0x14290d5c2: or rax, rsi
    rax = v22451;

    // 0x14290d5d2: and rbx, rax
    rbx = v22520;

    // 0x14290d5df: mov r9, qword ptr [rbp - 0x110]
    r9 = v6456;

    // 0x14290d5f3: mov rsi, r9
    rsi = v22548;

    // 0x14290d5f6: xor rsi, rdx
    rsi = v22555;

    // 0x14290d5fd: mov rcx, rsi
    rcx = v22566;

    // 0x14290d604: mov rax, rsi
    rax = v22566;

    // 0x14290d618: mov r8, r9
    r8 = v22548;

    // 0x14290d61b: xor r8, rdi
    r8 = v22595;

    // 0x14290d622: mov rcx, r8
    rcx = v22606;

    // 0x14290d629: mov r14, r8
    r14 = v22606;

    // 0x14290d65b: mov rdi, r9
    rdi = v22548;

    // 0x14290d65e: xor rdi, rdx
    rdi = v22673;

    // 0x14290d665: mov rcx, rdi
    rcx = v22684;

    // 0x14290d66c: mov r8, rdi
    r8 = v22684;

    // 0x14290d68d: or rdx, rsi
    rdx = v22666;

    // 0x14290d69a: mov r8, r9
    r8 = v22548;

    // 0x14290d69d: xor r8, rsi
    r8 = v22747;

    // 0x14290d6a4: mov rcx, r8
    rcx = v22758;

    // 0x14290d6ab: mov rdi, r8
    rdi = v22758;

    // 0x14290d6cc: neg r11d
    r11 = 0xffffffff;

    // 0x14290d6d8: or rcx, rdx
    rcx = v22740;

    // 0x14290d6e8: and rbx, rcx
    rbx = v22849;

    // 0x14290d6f5: mov r9, qword ptr [rbp - 0x128]
    r9 = v5722;

    // 0x14290d6fc: mov rdi, r9
    rdi = v22860;

    // 0x14290d6ff: xor rdi, rsi
    rdi = v22858;

    // 0x14290d706: mov rcx, rdi
    rcx = v22871;

    // 0x14290d70d: mov rdx, rdi
    rdx = v22871;

    // 0x14290d732: mov rdi, r9
    rdi = v22860;

    // 0x14290d735: xor rdi, rsi
    rdi = v22928;

    // 0x14290d73c: mov rcx, rdi
    rcx = v22939;

    // 0x14290d743: mov rax, rdi
    rax = v22939;

    // 0x14290d761: mov r8, r9
    r8 = v22860;

    // 0x14290d764: xor r8, rdi
    r8 = v22986;

    // 0x14290d76b: mov rcx, r8
    rcx = v22997;

    // 0x14290d772: mov rsi, r8
    rsi = v22997;

    // 0x14290d790: xor rsi, rax
    rsi = 0x5c053fe4da999812;

    // 0x14290d79d: mov r8, r9
    r8 = v22860;

    // 0x14290d7a0: xor r8, rdx
    r8 = v23053;

    // 0x14290d7a7: mov rcx, r8
    rcx = v23064;

    // 0x14290d7ae: mov rdi, r8
    rdi = v23064;

    // 0x14290d7c5: or rcx, r14
    rcx = v23028;

    // 0x14290d7df: neg r10d
    r10 = 0xffffffff;

    // 0x14290d7eb: or rax, rcx
    rax = v23102;

    // 0x14290d7ee: sete dl
    rdx = 0x1;

    // 0x14290d7f1: mov rax, qword ptr [rbp - 0x308]
    rax = v7662;

    // 0x14290d801: mov rcx, qword ptr [rbp - 0x300]
    rcx = v7825;

    // 0x14290d80d: or al, cl
    rax = 0x0;

    // 0x14290d80f: movabs r14, 0x3ffffffffffff
    r14 = 0x3ffffffffffff;

    // 0x14290d819: and rbx, r14
    rbx = v23211;

    // 0x14290d81c: movzx r9d, al
    r9 = 0x0;

    // 0x14290d820: movabs rdi, 0x28ead2534eee8e49
    rdi = 0x28ead2534eee8e49;

    // 0x14290d82a: mov r8, r9
    r8 = v23220;

    // 0x14290d82d: xor r8, rdi
    r8 = v23222;

    // 0x14290d830: imul r8, rdi
    r8 = 0x95ea44575ad110d1;

    // 0x14290d834: mov rcx, r8
    rcx = v23233;

    // 0x14290d837: shr rcx, 0x3c
    rcx = 0x9;

    // 0x1403cd402: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd407;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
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
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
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
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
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
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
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
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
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
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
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

    // 0x1403cd411: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429440ec: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xba;
    *(uint8_t*)0x7fff001fee45 = 0xcb;
    *(uint8_t*)0x7fff001fee44 = 0x7;
    *(uint8_t*)0x7fff001fee43 = 0xe4;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0x84;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429440fd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9d;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0x12;
    *(uint8_t*)0x7fff001fefdc = 0x28;
    *(uint8_t*)0x7fff001fefdb = 0xea;
    *(uint8_t*)0x7fff001fefda = 0xbf;
    *(uint8_t*)0x7fff001fefd9 = 0x75;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142909aa3: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142909ae0: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142909b00: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xd77553eecc63c865;

    // 0x142909b0a: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v2865;

    // 0x142909b1b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xd77553eecc63c866;

    // 0x142909b33: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1b9ad7a693f5b380;

    // 0x142909b44: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1b9ad7a693f5b37f;

    // 0x142909b63: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xbe6a1c1e0a13cfa4;

    // 0x142909bd5: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x95;
    *(uint8_t*)0x7fff001fec7e = 0xba;
    *(uint8_t*)0x7fff001fec7d = 0xcb;
    *(uint8_t*)0x7fff001fec7c = 0x7;
    *(uint8_t*)0x7fff001fec7b = 0xe4;
    *(uint8_t*)0x7fff001fec7a = 0xc0;
    *(uint8_t*)0x7fff001fec79 = 0x84;
    *(uint64_t*)0x7fff001fec78 = v3080;

    // 0x142909be0: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2961;

    // 0x142909bef: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
    *(uint64_t*)0x7fff001fee20 = v3116;

    // 0x142909bf8: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t210;
    *(uint8_t*)0x7fff001fecee = t211;
    *(uint8_t*)0x7fff001feced = t212;
    *(uint8_t*)0x7fff001fecec = t213;
    *(uint8_t*)0x7fff001feceb = t214;
    *(uint8_t*)0x7fff001fecea = t215;
    *(uint8_t*)0x7fff001fece9 = t216;
    *(uint64_t*)0x7fff001fece8 = v3129;

    // 0x142909c07: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t217;
    *(uint8_t*)0x7fff001fedd6 = t218;
    *(uint8_t*)0x7fff001fedd5 = t219;
    *(uint8_t*)0x7fff001fedd4 = t220;
    *(uint8_t*)0x7fff001fedd3 = t221;
    *(uint8_t*)0x7fff001fedd2 = t222;
    *(uint8_t*)0x7fff001fedd1 = t223;
    *(uint64_t*)0x7fff001fedd0 = v3142;

    // 0x142909c23: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t224;
    *(uint8_t*)0x7fff001fed7e = t225;
    *(uint8_t*)0x7fff001fed7d = t226;
    *(uint8_t*)0x7fff001fed7c = t227;
    *(uint8_t*)0x7fff001fed7b = t228;
    *(uint8_t*)0x7fff001fed7a = t229;
    *(uint8_t*)0x7fff001fed79 = t230;
    *(uint64_t*)0x7fff001fed78 = v3159;

    // 0x142909c3a: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3174;

    // 0x142909c49: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3187;

    // 0x142909c58: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = t231;
    *(uint8_t*)0x7fff001feaee = t232;
    *(uint8_t*)0x7fff001feaed = t233;
    *(uint8_t*)0x7fff001feaec = t234;
    *(uint8_t*)0x7fff001feaeb = t235;
    *(uint8_t*)0x7fff001feaea = t236;
    *(uint8_t*)0x7fff001feae9 = t237;
    *(uint64_t*)0x7fff001feae8 = v3200;

    // 0x142909c67: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3213;

    // 0x142909c76: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v3226;

    // 0x142909c87: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v3108;

    // 0x142909cc8: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t238;
    *(uint8_t*)0x7fff001fecf6 = t239;
    *(uint8_t*)0x7fff001fecf5 = t240;
    *(uint8_t*)0x7fff001fecf4 = t241;
    *(uint8_t*)0x7fff001fecf3 = t242;
    *(uint8_t*)0x7fff001fecf2 = t243;
    *(uint8_t*)0x7fff001fecf1 = t244;
    *(uint64_t*)0x7fff001fecf0 = v3262;

    // 0x142909cff: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint8_t*)0x7fff001feae3 = 0x40;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x3d;
    *(uint64_t*)0x7fff001feae0 = v3348;

    // 0x142909d09: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3401;

    // 0x142909d34: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3459;

    // 0x142909d60: mov qword ptr [rbp - 0x328], r12
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x7f;
    *(uint8_t*)0x7fff001feb0c = 0xff;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x1f;
    *(uint8_t*)0x7fff001feb09 = 0xee;
    *(uint64_t*)0x7fff001feb08 = v2673;

    // 0x142909df3: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t245;
    *(uint8_t*)0x7fff001fed76 = t246;
    *(uint8_t*)0x7fff001fed75 = t247;
    *(uint8_t*)0x7fff001fed74 = t248;
    *(uint8_t*)0x7fff001fed73 = t249;
    *(uint8_t*)0x7fff001fed72 = t250;
    *(uint8_t*)0x7fff001fed71 = t251;
    *(uint64_t*)0x7fff001fed70 = v3480;

    // 0x142909e70: cmp r12, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x142909e77: and r9d, eax
    *(bytes<0>*)<sym> = t253;

    // 0x142909f2f: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x9d;
    *(uint8_t*)0x7fff001fece6 = 0x89;
    *(uint8_t*)0x7fff001fece5 = 0x12;
    *(uint8_t*)0x7fff001fece4 = 0x28;
    *(uint8_t*)0x7fff001fece3 = 0xea;
    *(uint8_t*)0x7fff001fece2 = 0xbf;
    *(uint8_t*)0x7fff001fece1 = 0x75;
    *(uint64_t*)0x7fff001fece0 = v2796;

    // 0x142909f39: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4075;

    // 0x142909f68: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3157;

    // 0x142909fa3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8492cf039a0839e7;

    // 0x142909fef: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4269;

    // 0x14290a00a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t254;
    *(uint8_t*)0x7fff001fec76 = t255;
    *(uint8_t*)0x7fff001fec75 = t256;
    *(uint8_t*)0x7fff001fec74 = t257;
    *(uint8_t*)0x7fff001fec73 = t258;
    *(uint8_t*)0x7fff001fec72 = t259;
    *(uint8_t*)0x7fff001fec71 = t260;
    *(uint64_t*)0x7fff001fec70 = v4309;

    // 0x14290a0cc: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v4539;

    // 0x14290a0f0: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4583;

    // 0x14290a111: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4221;

    // 0x14290a149: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x229358dbb4896c70;

    // 0x14290a179: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4750;

    // 0x14290a187: mov qword ptr [rbp - 0x320], rbx
    *(uint8_t*)0x7fff001feb17 = 0xad;
    *(uint8_t*)0x7fff001feb16 = 0x82;
    *(uint8_t*)0x7fff001feb15 = 0xaf;
    *(uint8_t*)0x7fff001feb14 = 0x54;
    *(uint8_t*)0x7fff001feb13 = 0x2d;
    *(uint8_t*)0x7fff001feb12 = 0x5d;
    *(uint8_t*)0x7fff001feb11 = 0xc7;
    *(uint64_t*)0x7fff001feb10 = v4779;

    // 0x14290a1d5: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4871;

    // 0x14290a2c4: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5136;

    // 0x14290a365: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t261;
    *(uint8_t*)0x7fff001fedb6 = t262;
    *(uint8_t*)0x7fff001fedb5 = t263;
    *(uint8_t*)0x7fff001fedb4 = t264;
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint64_t*)0x7fff001fedb0 = v5330;

    // 0x14290a38e: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x9f;
    *(uint8_t*)0x7fff001feba6 = 0x2d;
    *(uint8_t*)0x7fff001feba5 = 0x6a;
    *(uint8_t*)0x7fff001feba4 = 0x64;
    *(uint8_t*)0x7fff001feba3 = 0xd;
    *(uint8_t*)0x7fff001feba2 = 0xab;
    *(uint8_t*)0x7fff001feba1 = 0x40;
    *(uint64_t*)0x7fff001feba0 = v5367;

    // 0x14290a3a6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5408;

    // 0x14290a3cf: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5452;

    // 0x14290a418: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x7f;
    *(uint8_t*)0x7fff001feb9c = 0xff;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x1f;
    *(uint8_t*)0x7fff001feb99 = 0xf0;
    *(uint64_t*)0x7fff001feb98 = v5533;

    // 0x14290a436: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5574;

    // 0x14290a454: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5621;

    // 0x14290a474: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5662;

    // 0x14290a478: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5666;

    // 0x14290a495: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5722;

    // 0x14290a4a3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5570;

    // 0x14290a4ab: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5765;

    // 0x14290a4c0: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5799;

    // 0x14290a51e: mov qword ptr [rbp - 0x318], rbx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v5217;

    // 0x14290a52c: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x7f;
    *(uint8_t*)0x7fff001feb24 = 0xff;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x1f;
    *(uint8_t*)0x7fff001feb21 = 0xf0;
    *(uint64_t*)0x7fff001feb20 = v5929;

    // 0x14290a57a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6024;

    // 0x14290a584: mov qword ptr [rbp - 0x268], r10
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6042;

    // 0x14290a594: mov qword ptr [rbp - 0x270], r15
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v6074;

    // 0x14290a5a2: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t268;
    *(uint8_t*)0x7fff001fecee = t269;
    *(uint8_t*)0x7fff001feced = t270;
    *(uint8_t*)0x7fff001fecec = t271;
    *(uint8_t*)0x7fff001feceb = t272;
    *(uint8_t*)0x7fff001fecea = t273;
    *(uint8_t*)0x7fff001fece9 = t274;
    *(uint64_t*)0x7fff001fece8 = v6096;

    // 0x14290a5b8: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x72;
    *(uint8_t*)0x7fff001febd2 = 0xef;
    *(uint8_t*)0x7fff001febd1 = 0x1;
    *(uint64_t*)0x7fff001febd0 = v6119;

    // 0x14290a5cb: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x7;
    *(uint8_t*)0x7fff001fec9e = 0xc6;
    *(uint8_t*)0x7fff001fec9d = 0x40;
    *(uint8_t*)0x7fff001fec9c = 0x21;
    *(uint32_t*)0x7fff001fec9c = 0x7c64021;

    // 0x14290a5d9: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6169;

    // 0x14290a5ef: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a631: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a685: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a693: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x14290a6a4: mov qword ptr [rbp - 0x2e8], rbx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6391;

    // 0x14290a6b6: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6413;

    // 0x14290a6d0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v6456;

    // 0x14290a6e8: mov qword ptr [rbp - 0x2f0], r13
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6497;

    // 0x14290a747: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6604;

    // 0x14290a75b: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6633;

    // 0x14290a76c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6661;

    // 0x14290a784: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6699;

    // 0x14290a795: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6726;

    // 0x14290a79c: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a7a3: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a7b8: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6789;

    // 0x14290a7df: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v6842;

    // 0x14290a7f4: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6871;

    // 0x14290a7ff: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a805: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a810: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a828: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6980;

    // 0x14290a87a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7075;

    // 0x14290a890: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7119;

    // 0x14290a89a: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6544;

    // 0x14290a8b2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7027;

    // 0x14290a8ba: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a8c4: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v7199;

    // 0x14290a8cb: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a8e0: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7253;

    // 0x14290a905: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7298;

    // 0x14290a914: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7325;

    // 0x14290a927: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a92c: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a93a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a953: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v7457;

    // 0x14290a99f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v6629;

    // 0x14290a9b4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a9be: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7610;

    // 0x14290a9c5: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290a9d8: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v7662;

    // 0x14290aa0a: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aa17: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aa25: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aa43: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v7825;

    // 0x14290aaaf: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v7964;

    // 0x14290aab6: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aabc: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aacf: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v8027;

    // 0x14290aafe: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ab05: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ab13: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ab2d: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v8178;

    // 0x14290abb0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290abf9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ac35: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ac45: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x1;
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x14290ac59: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ac62: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ac84: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ac99: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aca2: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290acf4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8805;

    // 0x14290ad0f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ad1a: mov dword ptr [rbp - 0x18c], r8d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x14290ad21: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ad36: mov dword ptr [rbp - 0x184], r8d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x14290ad60: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ad72: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ad77: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ad8e: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x14290adcf: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x14290ade2: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14290adee: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x14290ae05: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14290ae18: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14290ae1e: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ae25: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ae3a: mov dword ptr [rbp - 0x188], r8d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14290ae5d: mov dword ptr [rbp - 0xa8], r8d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14290ae72: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14290ae80: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ae85: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ae91: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290aea8: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14290aeff: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290af0a: mov dword ptr [rbp - 0x1a0], r8d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x14290af11: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290af21: mov dword ptr [rbp - 0x19c], edi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x14290af4b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290af5d: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290af66: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290af7c: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x14290afb9: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290afc3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9943;

    // 0x14290afca: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290afec: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10001;

    // 0x14290b00e: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b020: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b026: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b040: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10136;

    // 0x14290b09b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b0a4: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10268;

    // 0x14290b0ab: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b0bc: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10320;

    // 0x14290b0ed: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b0f6: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b101: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b11a: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10483;

    // 0x14290b184: mov qword ptr [rbp - 0x288], r8
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v10622;

    // 0x14290b18b: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b191: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b1a7: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10685;

    // 0x14290b1d5: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b1e7: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b1ec: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b202: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v10836;

    // 0x14290b252: mov dword ptr [rbp - 0x15c], edx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x14290b273: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10982;

    // 0x14290b288: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11011;

    // 0x14290b297: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11038;

    // 0x14290b29e: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b2a5: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b2b6: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11101;

    // 0x14290b2db: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11146;

    // 0x14290b2ed: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11175;

    // 0x14290b2fb: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b30a: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b311: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b328: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11307;

    // 0x14290b39b: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0x37;
    *(uint8_t*)0x7fff001fec16 = 0x7b;
    *(uint8_t*)0x7fff001fec15 = 0x5b;
    *(uint8_t*)0x7fff001fec14 = 0xd5;
    *(uint8_t*)0x7fff001fec13 = 0x7c;
    *(uint8_t*)0x7fff001fec12 = 0x93;
    *(uint8_t*)0x7fff001fec11 = 0x3e;
    *(uint64_t*)0x7fff001fec10 = v11441;

    // 0x14290b3b1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b3b7: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x1;
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x14290b3c4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11491;

    // 0x14290b3d6: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v11520;

    // 0x14290b3f3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11572;

    // 0x14290b405: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11601;

    // 0x14290b417: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b41d: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b444: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v11720;

    // 0x14290b456: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11749;

    // 0x14290b464: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b46d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b478: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b4ab: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v11914;

    // 0x14290b4c5: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v11952;

    // 0x14290b4e9: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12008;

    // 0x14290b4f9: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v12030;

    // 0x14290b515: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v12068;

    // 0x14290b51c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b528: mov dword ptr [rbp - 0x174], r8d
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x14290b52f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b548: mov dword ptr [rbp - 0x170], ebx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x14290b568: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v12203;

    // 0x14290b578: mov qword ptr [rbp - 0x208], r15
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12230;

    // 0x14290b57f: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b58a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b596: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b5b6: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x14290b5f0: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b5fa: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14290b5fd: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b61d: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14290b62c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b63e: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b644: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b666: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14290b6a9: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b6b5: mov dword ptr [rbp - 0x90], r9d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14290b6bc: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b6f2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b704: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b709: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b761: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b76c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13041;

    // 0x14290b770: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b796: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13106;

    // 0x14290b7a8: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b7ba: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b7c0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b7e8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13239;

    // 0x14290b82e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b839: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13342;

    // 0x14290b83d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b865: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13407;

    // 0x14290b87d: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b883: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b891: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b8c0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13542;

    // 0x14290b91a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13658;

    // 0x14290b921: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b928: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b961: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b967: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b975: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b9da: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13942;

    // 0x14290b9de: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290b9e3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ba13: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14020;

    // 0x14290ba2e: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ba37: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ba45: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290ba70: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14172;

    // 0x14290bae2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290bb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290bb6b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290bbaa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290bbe9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290bc57: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t275;
    *(uint8_t*)0x7fff001fedd6 = t276;
    *(uint8_t*)0x7fff001fedd5 = t277;
    *(uint8_t*)0x7fff001fedd4 = t278;
    *(uint8_t*)0x7fff001fedd3 = t279;
    *(uint8_t*)0x7fff001fedd2 = t280;
    *(uint8_t*)0x7fff001fedd1 = t281;
    *(uint64_t*)0x7fff001fedd0 = v14739;

    // 0x14290bc7b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v14774;

    // 0x14290bca2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t282;
    *(uint8_t*)0x7fff001fedc6 = t283;
    *(uint8_t*)0x7fff001fedc5 = t284;
    *(uint8_t*)0x7fff001fedc4 = t285;
    *(uint8_t*)0x7fff001fedc3 = t286;
    *(uint8_t*)0x7fff001fedc2 = t287;
    *(uint8_t*)0x7fff001fedc1 = t288;
    *(uint64_t*)0x7fff001fedc0 = v14805;

    // 0x14290bcfc: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14896;

    // 0x14290bd26: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t289;
    *(uint8_t*)0x7fff001fed7e = t290;
    *(uint8_t*)0x7fff001fed7d = t291;
    *(uint8_t*)0x7fff001fed7c = t292;
    *(uint8_t*)0x7fff001fed7b = t293;
    *(uint8_t*)0x7fff001fed7a = t294;
    *(uint8_t*)0x7fff001fed79 = t295;
    *(uint64_t*)0x7fff001fed78 = v14931;

    // 0x14290bd57: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v14970;

    // 0x14290c701: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17961;

    // 0x14290d06d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v20859;

    // 0x14290d07a: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v20880;

    // 0x14290d08a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xff;
    *(uint64_t*)0x7fff001fee10 = v20913;

    // 0x14290d280: mov dword ptr [rbp - 0xe0], r11d
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint32_t*)0x7fff001fed50 = 0xffffffff;

    // 0x14290d292: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x14290d4a7: mov dword ptr [rbp - 0xf0], r14d
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint32_t*)0x7fff001fed40 = 0xffffffff;

    // 0x14290d5b9: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v22485;

    // 0x14290d6cf: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v22814;

    // 0x14290d7e2: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v23136;
```
