# Devirtualized pseudocode — chain bdll_1803e16db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e16db` |
| seed | `0x3a1c6e37c4db00ea` |
| insns_emulated | `1000` |
| expected_insns | `908` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 1099 |
| stmts after lifting | 1993 |
| constant-only writes before fold | 1338 |
| constant-only writes after fold  | 1338 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x1ac2e7c3908be4ec
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v3537 - v3037)
    t3 = (v2796 - v4149)
    t4 = (v4151 - v4165)
    t5 = (v4180 + v4172)
    t6 = (v4205 - v4192)
    t7 = (v4221 + v4213)
    t8 = (v4165 + v4149)
    t9 = (v4182 - v4192)
   t10 = (v4233 + v4192)
   t11 = (v4241 - v4257)
   t12 = (v4249 + v4257)
   t13 = (v6361 - v6355)
   t14 = (v6345 - v6385)
   t15 = -(v6385)
   t16 = (v6393 - v6409)
   t17 = (v6369 + v6413)
   t18 = (v6371 - v6413)
   t19 = (v6528 - v6526)
   t20 = (v6580 - v6562)
   t21 = (v6594 + v6592)
   t22 = (v6640 + v6572)
   t23 = (v6572 - v6526)
   t24 = (v6652 - v6545)
   t25 = (v6526 + v6672)
   t26 = -(v6672)
   t27 = (v6755 - v6747)
   t28 = (v6757 + v6731)
   t29 = (v6857 - v6817)
   t30 = (v6582 - v6934)
   t31 = (v6934 + v6944)
   t32 = (v6956 - v6948)
   t33 = -(v6972)
   t34 = (v6992 - v6948)
   t35 = (v7002 - v6988)
   t36 = (v7010 + v6948)
   t37 = (v6958 - v7010)
   t38 = (v7540 * v7538)
   t39 = (v7546 >> 0x20)
   t40 = (v7555 >> 0x3c)
   t41 = (v7548 >> (zext<64>(extract<7:0>(v7557)) & 0x3f))
   t42 = (v7564 ^ v7542)
   t43 = (v7571 * v7538)
   t44 = (v7578 ^ v7536)
   t45 = (v7589 * v7582)
   t46 = (v7595 ^ v7591)
   t47 = (v7582 * v7612)
   t48 = (v7618 ^ v7614)
   t49 = (v7637 * v7534)
   t50 = extract<127:64>((zext<?>(v7637) * 0x49fbafec))
   t51 = extract<63:0>(bvudiv(concat(v7640, v7639), zext<?>(v7426)))
   t52 = extract<63:0>(bvurem(concat(v7640, v7639), zext<?>(v7426)))
   t53 = extract<63:56>(v2059)
   t54 = extract<55:48>(v2059)
   t55 = extract<47:40>(v2059)
   t56 = extract<39:32>(v2059)
   t57 = extract<31:24>(v2059)
   t58 = extract<23:16>(v2059)
   t59 = extract<15:8>(v2059)
   t60 = extract<63:56>(v2050)
   t61 = extract<55:48>(v2050)
   t62 = extract<47:40>(v2050)
   t63 = extract<39:32>(v2050)
   t64 = extract<31:24>(v2050)
   t65 = extract<23:16>(v2050)
   t66 = extract<15:8>(v2050)
   t67 = extract<63:56>(v2056)
   t68 = extract<55:48>(v2056)
   t69 = extract<47:40>(v2056)
   t70 = extract<39:32>(v2056)
   t71 = extract<31:24>(v2056)
   t72 = extract<23:16>(v2056)
   t73 = extract<15:8>(v2056)
   t74 = extract<63:56>(v2048)
   t75 = extract<55:48>(v2048)
   t76 = extract<47:40>(v2048)
   t77 = extract<39:32>(v2048)
   t78 = extract<31:24>(v2048)
   t79 = extract<23:16>(v2048)
   t80 = extract<15:8>(v2048)
   t81 = extract<63:56>(v2049)
   t82 = extract<55:48>(v2049)
   t83 = extract<47:40>(v2049)
   t84 = extract<39:32>(v2049)
   t85 = extract<31:24>(v2049)
   t86 = extract<23:16>(v2049)
   t87 = extract<15:8>(v2049)
   t88 = extract<63:56>(v2055)
   t89 = extract<55:48>(v2055)
   t90 = extract<47:40>(v2055)
   t91 = extract<39:32>(v2055)
   t92 = extract<31:24>(v2055)
   t93 = extract<23:16>(v2055)
   t94 = extract<15:8>(v2055)
   t95 = extract<63:56>(v2054)
   t96 = extract<55:48>(v2054)
   t97 = extract<47:40>(v2054)
   t98 = extract<39:32>(v2054)
   t99 = extract<31:24>(v2054)
  t100 = extract<23:16>(v2054)
  t101 = extract<15:8>(v2054)
  t102 = extract<63:56>(v2051)
  t103 = extract<55:48>(v2051)
  t104 = extract<47:40>(v2051)
  t105 = extract<39:32>(v2051)
  t106 = extract<31:24>(v2051)
  t107 = extract<23:16>(v2051)
  t108 = extract<15:8>(v2051)
  t109 = extract<63:56>(v2247)
  t110 = extract<55:48>(v2247)
  t111 = extract<47:40>(v2247)
  t112 = extract<39:32>(v2247)
  t113 = extract<31:24>(v2247)
  t114 = extract<23:16>(v2247)
  t115 = extract<15:8>(v2247)
  t116 = extract<63:56>(v2058)
  t117 = extract<55:48>(v2058)
  t118 = extract<47:40>(v2058)
  t119 = extract<39:32>(v2058)
  t120 = extract<31:24>(v2058)
  t121 = extract<23:16>(v2058)
  t122 = extract<15:8>(v2058)
  t123 = extract<63:56>(v2053)
  t124 = extract<55:48>(v2053)
  t125 = extract<47:40>(v2053)
  t126 = extract<39:32>(v2053)
  t127 = extract<31:24>(v2053)
  t128 = extract<23:16>(v2053)
  t129 = extract<15:8>(v2053)
  t130 = extract<63:56>(v2057)
  t131 = extract<55:48>(v2057)
  t132 = extract<47:40>(v2057)
  t133 = extract<39:32>(v2057)
  t134 = extract<31:24>(v2057)
  t135 = extract<23:16>(v2057)
  t136 = extract<15:8>(v2057)
  t137 = extract<63:56>(v2952)
  t138 = extract<55:48>(v2952)
  t139 = extract<47:40>(v2952)
  t140 = extract<39:32>(v2952)
  t141 = extract<31:24>(v2952)
  t142 = extract<23:16>(v2952)
  t143 = extract<15:8>(v2952)
  t144 = extract<63:56>(v2985)
  t145 = extract<55:48>(v2985)
  t146 = extract<47:40>(v2985)
  t147 = extract<39:32>(v2985)
  t148 = extract<31:24>(v2985)
  t149 = extract<23:16>(v2985)
  t150 = extract<15:8>(v2985)
  t151 = extract<63:56>(v3011)
  t152 = extract<55:48>(v3011)
  t153 = extract<47:40>(v3011)
  t154 = extract<39:32>(v3011)
  t155 = extract<31:24>(v3011)
  t156 = extract<23:16>(v3011)
  t157 = extract<15:8>(v3011)
  t158 = extract<63:56>(v3024)
  t159 = extract<55:48>(v3024)
  t160 = extract<47:40>(v3024)
  t161 = extract<39:32>(v3024)
  t162 = extract<31:24>(v3024)
  t163 = extract<23:16>(v3024)
  t164 = extract<15:8>(v3024)
  t165 = extract<63:56>(v3039)
  t166 = extract<55:48>(v3039)
  t167 = extract<47:40>(v3039)
  t168 = extract<39:32>(v3039)
  t169 = extract<31:24>(v3039)
  t170 = extract<23:16>(v3039)
  t171 = extract<15:8>(v3039)
  t172 = extract<63:56>(v3065)
  t173 = extract<55:48>(v3065)
  t174 = extract<47:40>(v3065)
  t175 = extract<39:32>(v3065)
  t176 = extract<31:24>(v3065)
  t177 = extract<23:16>(v3065)
  t178 = extract<15:8>(v3065)
  t179 = extract<63:56>(v3078)
  t180 = extract<55:48>(v3078)
  t181 = extract<47:40>(v3078)
  t182 = extract<39:32>(v3078)
  t183 = extract<31:24>(v3078)
  t184 = extract<23:16>(v3078)
  t185 = extract<15:8>(v3078)
  t186 = extract<63:56>(v3091)
  t187 = extract<55:48>(v3091)
  t188 = extract<47:40>(v3091)
  t189 = extract<39:32>(v3091)
  t190 = extract<31:24>(v3091)
  t191 = extract<23:16>(v3091)
  t192 = extract<15:8>(v3091)
  t193 = extract<63:56>(v3117)
  t194 = extract<55:48>(v3117)
  t195 = extract<47:40>(v3117)
  t196 = extract<39:32>(v3117)
  t197 = extract<31:24>(v3117)
  t198 = extract<23:16>(v3117)
  t199 = extract<15:8>(v3117)
  t200 = extract<63:56>(v6471)
  t201 = extract<55:48>(v6471)
  t202 = extract<47:40>(v6471)
  t203 = extract<39:32>(v6471)
  t204 = extract<31:24>(v6471)
  t205 = extract<23:16>(v6471)
  t206 = extract<15:8>(v6471)
  t207 = extract<63:56>(v6700)
  t208 = extract<55:48>(v6700)
  t209 = extract<47:40>(v6700)
  t210 = extract<39:32>(v6700)
  t211 = extract<31:24>(v6700)
  t212 = extract<23:16>(v6700)
  t213 = extract<15:8>(v6700)
  t214 = extract<63:56>(v7060)
  t215 = extract<55:48>(v7060)
  t216 = extract<47:40>(v7060)
  t217 = extract<39:32>(v7060)
  t218 = extract<31:24>(v7060)
  t219 = extract<23:16>(v7060)
  t220 = extract<15:8>(v7060)
  t221 = extract<63:56>(v6644)
  t222 = extract<55:48>(v6644)
  t223 = extract<47:40>(v6644)
  t224 = extract<39:32>(v6644)
  t225 = extract<31:24>(v6644)
  t226 = extract<23:16>(v6644)
  t227 = extract<15:8>(v6644)
  t228 = extract<63:56>(v7462)
  t229 = extract<55:48>(v7462)
  t230 = extract<47:40>(v7462)
  t231 = extract<39:32>(v7462)
  t232 = extract<31:24>(v7462)
  t233 = extract<23:16>(v7462)
  t234 = extract<15:8>(v7462)
  t235 = extract<63:56>(v7420)
  t236 = extract<55:48>(v7420)
  t237 = extract<47:40>(v7420)
  t238 = extract<39:32>(v7420)
  t239 = extract<31:24>(v7420)
  t240 = extract<23:16>(v7420)
  t241 = extract<15:8>(v7420)
  t242 = extract<63:56>(v7454)
  t243 = extract<55:48>(v7454)
  t244 = extract<47:40>(v7454)
  t245 = extract<39:32>(v7454)
  t246 = extract<31:24>(v7454)
  t247 = extract<23:16>(v7454)
  t248 = extract<15:8>(v7454)
  t249 = (v7448 & v7597)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816b4399: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18155f194: mov rbp, rsp
    rbp = v2770;

    // 0x18155f19e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18155f1a6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18155f1b5: mov r9, rcx
    r9 = v2796;

    // 0x18155f1b8: sub r9, r8
    r9 = t1;

    // 0x18155f1de: mov r10, rdx
    r10 = v2839;

    // 0x18155f1e5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18155f238: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18155f24a: or rsi, r10
    rsi = v2841;

    // 0x18155f251: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18155f264: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18155f269: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18155f275: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18155f284: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18155f28c: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18155f29b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18155f2aa: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18155f2b9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18155f2c8: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18155f2d7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18155f2e3: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x18155f2fe: mov r9, r10
    r9 = v3130;

    // 0x18155f301: mov r12, r10
    r12 = v3130;

    // 0x18155f316: mov r15, r9
    r15 = v3169;

    // 0x18155f31d: or r8, r15
    r8 = v3134;

    // 0x18155f320: mov r15, r12
    r15 = v3143;

    // 0x18155f350: or r9, r13
    r9 = v3246;

    // 0x18155f365: mov r8, rcx
    r8 = v2796;

    // 0x18155f36b: mov r15, r8
    r15 = v3280;

    // 0x18155f36e: imul r15, rbx
    r15 = v3288;

    // 0x18155f372: mov r13, r12
    r13 = v3143;

    // 0x18155f385: or r13, r10
    r13 = v3271;

    // 0x18155f394: imul r13, r11
    r13 = v3349;

    // 0x18155f3d8: imul r13, r11
    r13 = v3413;

    // 0x18155f3df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2839;

    // 0x18155f429: imul r10, r11
    r10 = v3507;

    // 0x18155f430: mov r8, rcx
    r8 = v2796;

    // 0x18155f433: sub r8, rdx
    r8 = t2;

    // 0x18155f44b: mov r10, rcx
    r10 = v2796;

    // 0x18155f451: mov r9, r10
    r9 = v3573;

    // 0x18155f464: mov r9, r8
    r9 = v3593;

    // 0x18155f467: imul r9, rbx
    r9 = v3601;

    // 0x18155f494: imul r13, r11
    r13 = v3634;

    // 0x18155f49e: mov r13, rdi
    r13 = v3451;

    // 0x18155f4a5: add rdx, r8
    rdx = v3678;

    // 0x18155f4b2: mov r12, r14
    r12 = v2794;

    // 0x18155f4e3: mov r8, r9
    r8 = v3741;

    // 0x18155f4e6: imul r8, r11
    r8 = v3760;

    // 0x18155f539: imul rdx, rbx
    rdx = v3836;

    // 0x18155f55d: imul r9, r11
    r9 = v3875;

    // 0x18155f584: mov rdi, rax
    rdi = v3009;

    // 0x18155f595: mov rax, r13
    rax = v3686;

    // 0x18155f598: add rdx, r15
    rdx = v3943;

    // 0x18155f5a8: mov r8, qword ptr [rbp - 0x20]
    r8 = v3104;

    // 0x18155f5af: mov r15, r9
    r15 = v3967;

    // 0x18155f5bf: mov r8, r9
    r8 = v3988;

    // 0x18155f5c2: mov r14, r9
    r14 = v3988;

    // 0x18155f5cc: imul r8, rbx
    r8 = v3996;

    // 0x18155f5e0: mov r13, r15
    r13 = v3984;

    // 0x18155f5fa: imul r15, r11
    r15 = v4055;

    // 0x18155f5fe: mov r9, r14
    r9 = v3998;

    // 0x18155f61e: add r8, r15
    r8 = v4063;

    // 0x18155f621: mov r14, rax
    r14 = v3955;

    // 0x18155f628: add r8, r9
    r8 = v4114;

    // 0x18155f639: mov rax, qword ptr [rbp - 0x28]
    rax = v3117;

    // 0x18155f63d: sub rcx, rax
    rcx = t3;

    // 0x18155f651: sub rcx, r9
    rcx = t4;

    // 0x18155f65e: add rdx, rcx
    rdx = t5;

    // 0x18155f661: mov rcx, rdx
    rcx = v4182;

    // 0x18155f664: imul rcx, rbx
    rcx = v4190;

    // 0x18155f678: sub r8, rcx
    r8 = t6;

    // 0x18155f685: add r15, r8
    r15 = t7;

    // 0x18155f688: mov r8, qword ptr [rsi + rax]
    r8 = v3529;

    // 0x18155f68c: add r9, rax
    r9 = t8;

    // 0x18155f68f: sub rdx, rcx
    rdx = t9;

    // 0x18155f692: add r9, rcx
    r9 = t10;

    // 0x18155f695: imul r15, r11
    r15 = v4223;

    // 0x18155f699: sub rdx, r15
    rdx = t11;

    // 0x18155f69c: add r9, r15
    r9 = t12;

    // 0x18155f6a3: add r9, rdx
    r9 = v4269;

    // 0x18155f6c3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2884;

    // 0x18155f6c7: or rdx, r11
    rdx = v2933;

    // 0x18155f6ca: mov r14, r11
    r14 = v2933;

    // 0x18155f6cd: imul rdx, rcx
    rdx = v4308;

    // 0x18155f6e5: mov r10, r8
    r10 = v4231;

    // 0x18155f6ef: mov rcx, r10
    rcx = v4369;

    // 0x18155f6f6: mov rdi, r10
    rdi = v4369;

    // 0x18155f70a: mov r13, r8
    r13 = v4231;

    // 0x18155f714: mov rcx, r13
    rcx = v4409;

    // 0x18155f71b: mov rdx, r13
    rdx = v4409;

    // 0x18155f74d: mov r10, r8
    r10 = v4231;

    // 0x18155f757: mov rcx, r10
    rcx = v4488;

    // 0x18155f75e: mov r15, r10
    r15 = v4488;

    // 0x18155f789: mov r15, r8
    r15 = v4231;

    // 0x18155f79a: mov rcx, r15
    rcx = v4566;

    // 0x18155f7a1: mov r13, r15
    r13 = v4566;

    // 0x18155f7d5: mov r15, r8
    r15 = v4231;

    // 0x18155f7df: mov rcx, r15
    rcx = v4649;

    // 0x18155f7e6: mov r13, r15
    r13 = v4649;

    // 0x18155f811: mov r8, rax
    r8 = v4710;

    // 0x18155f822: mov r11, qword ptr [rbp - 0x20]
    r11 = v3104;

    // 0x18155f826: mov r15, r11
    r15 = v4732;

    // 0x18155f829: xor r15, r10
    r15 = v4730;

    // 0x18155f830: mov rcx, r15
    rcx = v4743;

    // 0x18155f837: mov rdi, r15
    rdi = v4743;

    // 0x18155f84b: mov rdx, r11
    rdx = v4732;

    // 0x18155f84e: xor rdx, r13
    rdx = v4772;

    // 0x18155f855: mov rcx, rdx
    rcx = v4783;

    // 0x18155f85c: mov rax, rdx
    rax = v4783;

    // 0x18155f88b: sub r13, rsi
    r13 = v4858;

    // 0x18155f88e: imul r13, rcx
    r13 = v4860;

    // 0x18155f8b8: mov rdi, r11
    rdi = v4732;

    // 0x18155f8bb: xor rdi, rdx
    rdi = v4908;

    // 0x18155f8c2: mov rcx, rdi
    rcx = v4919;

    // 0x18155f8c9: mov r15, rdi
    r15 = v4919;

    // 0x18155f906: mov r10, r11
    r10 = v4732;

    // 0x18155f909: xor r10, rdi
    r10 = v5004;

    // 0x18155f910: mov rcx, r10
    rcx = v5015;

    // 0x18155f917: mov r15, r10
    r15 = v5015;

    // 0x18155f94c: mov r10, rdx
    r10 = v5106;

    // 0x18155f959: mov rdi, r11
    rdi = v4732;

    // 0x18155f95c: xor rdi, rdx
    rdi = v5110;

    // 0x18155f963: mov rcx, rdi
    rcx = v5121;

    // 0x18155f96a: mov r8, rdi
    r8 = v5121;

    // 0x18155f98f: add r13, rsi
    r13 = v4868;

    // 0x18155f992: mov rax, r8
    rax = v5181;

    // 0x18155f9a9: add rcx, r13
    rcx = v5199;

    // 0x18155f9ac: mov r13, rcx
    r13 = v5231;

    // 0x18155f9b9: mov r8, qword ptr [rbp - 0x10]
    r8 = v3143;

    // 0x18155f9bd: mov rsi, r8
    rsi = v5243;

    // 0x18155f9c0: xor rsi, rdx
    rsi = v5241;

    // 0x18155f9c7: mov rcx, rsi
    rcx = v5254;

    // 0x18155f9ce: mov rax, rsi
    rax = v5254;

    // 0x18155f9e2: mov r10, r8
    r10 = v5243;

    // 0x18155f9e5: xor r10, rdi
    r10 = v5283;

    // 0x18155f9ec: mov rcx, r10
    rcx = v5294;

    // 0x18155f9f3: mov rbx, r10
    rbx = v5294;

    // 0x18155fa25: mov rdi, r8
    rdi = v5243;

    // 0x18155fa28: xor rdi, rsi
    rdi = v5361;

    // 0x18155fa2f: mov rcx, rdi
    rcx = v5372;

    // 0x18155fa36: mov r10, rdi
    r10 = v5372;

    // 0x18155fa78: imul r10, rsi
    r10 = v5450;

    // 0x18155fa8d: mov rdi, r8
    rdi = v5243;

    // 0x18155fa90: xor rdi, rdx
    rdi = v5484;

    // 0x18155fa97: mov rcx, rdi
    rcx = v5495;

    // 0x18155fa9e: mov rbx, rdi
    rbx = v5495;

    // 0x18155fac7: mov rbx, rdx
    rbx = v5566;

    // 0x18155fad4: xor r8, rdi
    r8 = v5570;

    // 0x18155fadb: mov rcx, r8
    rcx = v5579;

    // 0x18155fae2: mov rdx, r8
    rdx = v5579;

    // 0x18155faf2: mov r14, rbx
    r14 = v5610;

    // 0x18155fb13: mov r15, r11
    r15 = v4732;

    // 0x18155fb16: xor r11, rax
    r11 = v5664;

    // 0x18155fb1d: mov rcx, r11
    rcx = v5675;

    // 0x18155fb24: mov rsi, r11
    rsi = v5675;

    // 0x18155fb4c: mov r11, r15
    r11 = v5666;

    // 0x18155fb4f: xor r11, rax
    r11 = v5725;

    // 0x18155fb56: mov rcx, r11
    rcx = v5736;

    // 0x18155fb5d: mov rdx, r11
    rdx = v5736;

    // 0x18155fb88: mov rsi, r15
    rsi = v5666;

    // 0x18155fb8b: xor rsi, rax
    rsi = v5792;

    // 0x18155fb92: mov rcx, rsi
    rcx = v5803;

    // 0x18155fb99: mov rbx, rsi
    rbx = v5803;

    // 0x18155fbc1: mov r12, qword ptr [rbp - 0x18]
    r12 = v2839;

    // 0x18155fbc8: lea rsi, [r10 + r8]
    rsi = v5471;

    // 0x18155fbf7: mov rax, r15
    rax = v5666;

    // 0x18155fbfa: xor rax, r11
    rax = v5920;

    // 0x18155fc01: mov rcx, rax
    rcx = v5931;

    // 0x18155fc08: mov r14, rax
    r14 = v5931;

    // 0x18155fc47: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4339;

    // 0x18155fc60: mov r9, r15
    r9 = v5666;

    // 0x18155fc63: xor r9, rax
    r9 = v6025;

    // 0x18155fc6a: mov rcx, r9
    rcx = v6036;

    // 0x18155fc71: mov r14, r9
    r14 = v6036;

    // 0x18155fc8f: mov rax, r14
    rax = v6085;

    // 0x18155fc98: sub rax, r8
    rax = v6113;

    // 0x18155fc9b: sub rax, rdi
    rax = v6121;

    // 0x18155fcaf: add rsi, rdi
    rsi = v6147;

    // 0x18155fcc3: add rax, rcx
    rax = v6165;

    // 0x18155fcc6: mov r10, rax
    r10 = v6177;

    // 0x18155fce6: add rdx, rcx
    rdx = v6204;

    // 0x18155fce9: mov rax, qword ptr [rbp - 0x40]
    rax = v4840;

    // 0x18155fced: imul rdx, rax
    rdx = v6206;

    // 0x18155fd05: mov r9, qword ptr [rbp - 0x38]
    r9 = v5152;

    // 0x18155fd11: sub rcx, rdx
    rcx = v6231;

    // 0x18155fd21: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5458;

    // 0x18155fd28: imul rsi, rdx
    rsi = v6276;

    // 0x18155fd40: mov r13, qword ptr [rbp - 0x78]
    r13 = v5610;

    // 0x18155fd4c: or r13, rdx
    r13 = v6284;

    // 0x18155fd4f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3039;

    // 0x18155fd56: sub rsi, r11
    rsi = v6343;

    // 0x18155fd59: mov rdx, rsi
    rdx = v6345;

    // 0x18155fd5c: imul rdx, rax
    rdx = v6353;

    // 0x18155fd60: mov rax, qword ptr [rbp - 0x108]
    rax = v2985;

    // 0x18155fd67: sub rax, r11
    rax = v6359;

    // 0x18155fd6a: lea rdi, [rdx + r11]
    rdi = v6355;

    // 0x18155fd6e: sub rax, rdx
    rax = t13;

    // 0x18155fd71: mov r8, rax
    r8 = v6371;

    // 0x18155fd78: add rdx, r8
    rdx = v6355;

    // 0x18155fd7b: sub rsi, rdx
    rsi = t14;

    // 0x18155fd7e: neg rdx
    rdx = t15;

    // 0x18155fd81: imul rdx, r13
    rdx = v6401;

    // 0x18155fd85: add r8, rdx
    r8 = v6409;

    // 0x18155fd88: sub rsi, rdx
    rsi = t16;

    // 0x18155fd8b: add rdi, r8
    rdi = t17;

    // 0x18155fd8e: sub rax, r8
    rax = t18;

    // 0x18155fd91: mov r9, qword ptr [rbp - 0x10]
    r9 = v5894;

    // 0x18155fd99: add rdi, rsi
    rdi = v6429;

    // 0x18155fd9c: sub rax, rsi
    rax = v6437;

    // 0x18155fda3: add rax, rdi
    rax = v6451;

    // 0x18155fda6: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x18155fdb4: mov r11, qword ptr [rbp - 0x98]
    r11 = v4982;

    // 0x18155fdbb: or r11, qword ptr [rbp - 0x48]
    r11 = v6503;

    // 0x18155fdc6: or r11, qword ptr [rbp - 0x90]
    r11 = v6512;

    // 0x18155fdcd: mov rax, qword ptr [rbp - 0x118]
    rax = v3011;

    // 0x18155fdd4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3091;

    // 0x18155fddb: sub rdx, rax
    rdx = t19;

    // 0x18155fde1: imul r11, rdx
    r11 = v6530;

    // 0x18155fdef: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3702;

    // 0x18155fdf6: mov r14, qword ptr [rbp - 0x120]
    r14 = v3052;

    // 0x18155fe0d: mov r10, qword ptr [rbp - 0x128]
    r10 = v3078;

    // 0x18155fe14: mov rdx, r10
    rdx = v6580;

    // 0x18155fe17: sub r10, rdi
    r10 = t20;

    // 0x18155fe1a: mov rdi, r10
    rdi = v6584;

    // 0x18155fe27: add r10, rdi
    r10 = t21;

    // 0x18155fe47: or rdi, r12
    rdi = v6626;

    // 0x18155fe4a: imul rdi, r10
    rdi = v6596;

    // 0x18155fe4e: add rdi, r8
    rdi = t22;

    // 0x18155fe51: sub r8, rax
    r8 = t23;

    // 0x18155fe54: sub r8, r11
    r8 = t24;

    // 0x18155fe5b: add r8, r11
    r8 = v6545;

    // 0x18155fe5e: add rax, r8
    rax = t25;

    // 0x18155fe61: neg r8
    r8 = t26;

    // 0x18155fe68: add r8, rax
    r8 = v6680;

    // 0x18155fe6f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3704;

    // 0x18155fe76: mov r9, qword ptr [rbp - 0x18]
    r9 = v6010;

    // 0x18155fe8a: mov r11, qword ptr [rbp - 0x40]
    r11 = v4840;

    // 0x18155fe8e: imul r9, r11
    r9 = v6733;

    // 0x18155fe95: mov rax, qword ptr [rbp - 0x130]
    rax = v3024;

    // 0x18155fe9c: sub rax, rsi
    rax = t27;

    // 0x18155fe9f: add rax, r8
    rax = t28;

    // 0x18155fea2: mov r10, r14
    r10 = v6560;

    // 0x18155feab: mov r14, qword ptr [rbp - 0x38]
    r14 = v5152;

    // 0x18155feaf: mov r8, r14
    r8 = v6791;

    // 0x18155feb6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3741;

    // 0x18155fec0: sub rsi, r8
    rsi = v6801;

    // 0x18155fec3: imul rsi, r13
    rsi = v6809;

    // 0x18155fec7: sub r10, r8
    r10 = v6783;

    // 0x18155fecd: mov rbx, r10
    rbx = v6829;

    // 0x18155fee4: sub rax, r8
    rax = v6765;

    // 0x18155fee7: add r9, r8
    r9 = v6795;

    // 0x18155feea: sub rax, rsi
    rax = t29;

    // 0x18155feed: add r9, rsi
    r9 = v6817;

    // 0x18155fef0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5894;

    // 0x18155fef8: sub rax, r10
    rax = v6873;

    // 0x18155fefb: add r9, r10
    r9 = v6881;

    // 0x18155ff02: add r9, rax
    r9 = v6903;

    // 0x18155ff0c: mov rax, qword ptr [rbp - 0xb0]
    rax = v4231;

    // 0x18155ff13: sub rdx, rax
    rdx = t30;

    // 0x18155ff16: imul rdx, r11
    rdx = v6936;

    // 0x18155ff1a: add rax, rdx
    rax = t31;

    // 0x18155ff1d: mov r10, qword ptr [rbp - 0x138]
    r10 = v3065;

    // 0x18155ff24: sub r10, rax
    r10 = t32;

    // 0x18155ff27: mov r8, r14
    r8 = v6791;

    // 0x18155ff2e: add rdx, r8
    rdx = v6944;

    // 0x18155ff31: neg rdx
    rdx = t33;

    // 0x18155ff34: imul rdx, r13
    rdx = v6980;

    // 0x18155ff38: mov r9, qword ptr [rbp - 0x140]
    r9 = v2952;

    // 0x18155ff3f: sub r9, rax
    r9 = t34;

    // 0x18155ff42: sub r9, r8
    r9 = v6994;

    // 0x18155ff45: add r8, rdx
    r8 = v6988;

    // 0x18155ff48: sub r9, rdx
    r9 = t35;

    // 0x18155ff4b: lea rdx, [r8 + rax]
    rdx = t36;

    // 0x18155ff4f: sub r10, r8
    r10 = t37;

    // 0x18155ff56: add rdx, r9
    rdx = v7026;

    // 0x18155ff59: sub r10, r9
    r10 = v7028;

    // 0x18155ff60: add r10, rdx
    r10 = v7040;

    // 0x18155ff71: mov r8, r14
    r8 = v6791;

    // 0x18155ff74: or r8, r11
    r8 = v6741;

    // 0x18155ff77: mov rax, qword ptr [rbp - 0xf8]
    rax = v3479;

    // 0x18155ff85: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3988;

    // 0x18155ff8c: imul r8, rsi
    r8 = v7109;

    // 0x18155ffa0: imul r9, r13
    r9 = v7125;

    // 0x18155ffa4: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5181;

    // 0x18155ffab: mov rax, qword ptr [rbp - 0x20]
    rax = v6085;

    // 0x18155ffbf: mov r14, qword ptr [rbp - 0x58]
    r14 = v6321;

    // 0x18155ffc3: sub rcx, r14
    rcx = v6301;

    // 0x18155ffd7: sub rcx, rdx
    rcx = v7161;

    // 0x18155ffef: or r12, rbx
    r12 = v6889;

    // 0x18155fff2: mov rax, rsi
    rax = v7109;

    // 0x181560006: add r8, r9
    r8 = v7133;

    // 0x181560009: add r8, rax
    r8 = v7246;

    // 0x181560013: mov rcx, r11
    rcx = v7137;

    // 0x181560027: add rax, r10
    rax = v7285;

    // 0x181560040: add rax, qword ptr [rbp - 0xc0]
    rax = v3009;

    // 0x18156004b: add rax, qword ptr [rbp - 0x70]
    rax = v7326;

    // 0x181560053: add rax, r14
    rax = v7342;

    // 0x181560056: add rax, rdx
    rax = v7350;

    // 0x181560059: add rax, rdi
    rax = v7358;

    // 0x18156006d: mov r12, r15
    r12 = v6479;

    // 0x181560077: pop rbp
    rbp = v2057;

    // 0x1803de558: mov rsp, r12
    rsp = v7392;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6471;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6700;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6915;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7060;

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
    rsi = v6644;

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
    rax = v7254;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7436;

    // 0x18014a178: mov rax, rcx
    rax = v7434;

    // 0x18014a185: mov rsi, rcx
    rsi = v7434;

    // 0x18014a188: imul rsi, r11
    rsi = t38;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7542;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t39;

    // 0x18014a193: mov rcx, rsi
    rcx = v7542;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t40;

    // 0x18014a19a: shr rdx, cl
    rdx = t41;

    // 0x18014a19d: xor rdx, rsi
    rdx = t42;

    // 0x18014a1a0: imul rdx, r11
    rdx = t43;

    // 0x18014a1a4: xor rdx, rax
    rdx = t44;

    // 0x18014a1b1: imul rax, rdx
    rax = t45;

    // 0x18014a1bf: xor rcx, rax
    rcx = t46;

    // 0x18014a1d1: imul rdx, rax
    rdx = t47;

    // 0x18014a1df: xor rsi, rdx
    rsi = t48;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7597;

    // 0x18014a1ea: mov rax, r11
    rax = v7627;

    // 0x18014a1ed: mul r10
    rax = t49;
    rdx = t50;

    // 0x18014a1f0: div r8
    rax = t51;
    rdx = t52;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t53;
    *(uint8_t*)0x7fff001fee4e = t54;
    *(uint8_t*)0x7fff001fee4d = t55;
    *(uint8_t*)0x7fff001fee4c = t56;
    *(uint8_t*)0x7fff001fee4b = t57;
    *(uint8_t*)0x7fff001fee4a = t58;
    *(uint8_t*)0x7fff001fee49 = t59;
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
    *(uint8_t*)0x7fff001fee7f = t60;
    *(uint8_t*)0x7fff001fee7e = t61;
    *(uint8_t*)0x7fff001fee7d = t62;
    *(uint8_t*)0x7fff001fee7c = t63;
    *(uint8_t*)0x7fff001fee7b = t64;
    *(uint8_t*)0x7fff001fee7a = t65;
    *(uint8_t*)0x7fff001fee79 = t66;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t67;
    *(uint8_t*)0x7fff001fee26 = t68;
    *(uint8_t*)0x7fff001fee25 = t69;
    *(uint8_t*)0x7fff001fee24 = t70;
    *(uint8_t*)0x7fff001fee23 = t71;
    *(uint8_t*)0x7fff001fee22 = t72;
    *(uint8_t*)0x7fff001fee21 = t73;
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
    *(uint8_t*)0x7fff001feebf = t74;
    *(uint8_t*)0x7fff001feebe = t75;
    *(uint8_t*)0x7fff001feebd = t76;
    *(uint8_t*)0x7fff001feebc = t77;
    *(uint8_t*)0x7fff001feebb = t78;
    *(uint8_t*)0x7fff001feeba = t79;
    *(uint8_t*)0x7fff001feeb9 = t80;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t81;
    *(uint8_t*)0x7fff001feec6 = t82;
    *(uint8_t*)0x7fff001feec5 = t83;
    *(uint8_t*)0x7fff001feec4 = t84;
    *(uint8_t*)0x7fff001feec3 = t85;
    *(uint8_t*)0x7fff001feec2 = t86;
    *(uint8_t*)0x7fff001feec1 = t87;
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
    *(uint8_t*)0x7fff001feee7 = t88;
    *(uint8_t*)0x7fff001feee6 = t89;
    *(uint8_t*)0x7fff001feee5 = t90;
    *(uint8_t*)0x7fff001feee4 = t91;
    *(uint8_t*)0x7fff001feee3 = t92;
    *(uint8_t*)0x7fff001feee2 = t93;
    *(uint8_t*)0x7fff001feee1 = t94;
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
    *(uint8_t*)0x7fff001feeff = t95;
    *(uint8_t*)0x7fff001feefe = t96;
    *(uint8_t*)0x7fff001feefd = t97;
    *(uint8_t*)0x7fff001feefc = t98;
    *(uint8_t*)0x7fff001feefb = t99;
    *(uint8_t*)0x7fff001feefa = t100;
    *(uint8_t*)0x7fff001feef9 = t101;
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
    *(uint8_t*)0x7fff001fef0f = t102;
    *(uint8_t*)0x7fff001fef0e = t103;
    *(uint8_t*)0x7fff001fef0d = t104;
    *(uint8_t*)0x7fff001fef0c = t105;
    *(uint8_t*)0x7fff001fef0b = t106;
    *(uint8_t*)0x7fff001fef0a = t107;
    *(uint8_t*)0x7fff001fef09 = t108;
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
    *(uint8_t*)0x7fff001fef37 = t109;
    *(uint8_t*)0x7fff001fef36 = t110;
    *(uint8_t*)0x7fff001fef35 = t111;
    *(uint8_t*)0x7fff001fef34 = t112;
    *(uint8_t*)0x7fff001fef33 = t113;
    *(uint8_t*)0x7fff001fef32 = t114;
    *(uint8_t*)0x7fff001fef31 = t115;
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
    *(uint8_t*)0x7fff001fef67 = t116;
    *(uint8_t*)0x7fff001fef66 = t117;
    *(uint8_t*)0x7fff001fef65 = t118;
    *(uint8_t*)0x7fff001fef64 = t119;
    *(uint8_t*)0x7fff001fef63 = t120;
    *(uint8_t*)0x7fff001fef62 = t121;
    *(uint8_t*)0x7fff001fef61 = t122;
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
    *(uint8_t*)0x7fff001fef7f = t123;
    *(uint8_t*)0x7fff001fef7e = t124;
    *(uint8_t*)0x7fff001fef7d = t125;
    *(uint8_t*)0x7fff001fef7c = t126;
    *(uint8_t*)0x7fff001fef7b = t127;
    *(uint8_t*)0x7fff001fef7a = t128;
    *(uint8_t*)0x7fff001fef79 = t129;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t130;
    *(uint8_t*)0x7fff001fefbe = t131;
    *(uint8_t*)0x7fff001fefbd = t132;
    *(uint8_t*)0x7fff001fefbc = t133;
    *(uint8_t*)0x7fff001fefbb = t134;
    *(uint8_t*)0x7fff001fefba = t135;
    *(uint8_t*)0x7fff001fefb9 = t136;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e16f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816b43aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816b43bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18155f193: push rbp
    *(uint8_t*)0x7fff001fee37 = t130;
    *(uint8_t*)0x7fff001fee36 = t131;
    *(uint8_t*)0x7fff001fee35 = t132;
    *(uint8_t*)0x7fff001fee34 = t133;
    *(uint8_t*)0x7fff001fee33 = t134;
    *(uint8_t*)0x7fff001fee32 = t135;
    *(uint8_t*)0x7fff001fee31 = t136;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18155f1c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfa22bc287f36763f;

    // 0x18155f1c8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18155f1d8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfa22bc287f367640;

    // 0x18155f1e1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2839;

    // 0x18155f1e9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x60;
    *(uint8_t*)0x7fff001fede6 = 0xd6;
    *(uint8_t*)0x7fff001fede5 = 0x3c;
    *(uint8_t*)0x7fff001fede4 = 0x1b;
    *(uint8_t*)0x7fff001fede3 = 0x5c;
    *(uint8_t*)0x7fff001fede2 = 0x37;
    *(uint8_t*)0x7fff001fede1 = 0x9e;
    *(uint64_t*)0x7fff001fede0 = v2854;

    // 0x18155f1f9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x915715d369f4f473;

    // 0x18155f1ff: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2884;

    // 0x18155f20f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x915715d369f4f474;

    // 0x18155f222: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x4458a0564837290a;

    // 0x18155f235: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x4458a05648372909;

    // 0x18155f23d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t137;
    *(uint8_t*)0x7fff001fecf6 = t138;
    *(uint8_t*)0x7fff001fecf5 = t139;
    *(uint8_t*)0x7fff001fecf4 = t140;
    *(uint8_t*)0x7fff001fecf3 = t141;
    *(uint8_t*)0x7fff001fecf2 = t142;
    *(uint8_t*)0x7fff001fecf1 = t143;
    *(uint64_t*)0x7fff001fecf0 = v2952;

    // 0x18155f256: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t144;
    *(uint8_t*)0x7fff001fed2e = t145;
    *(uint8_t*)0x7fff001fed2d = t146;
    *(uint8_t*)0x7fff001fed2c = t147;
    *(uint8_t*)0x7fff001fed2b = t148;
    *(uint8_t*)0x7fff001fed2a = t149;
    *(uint8_t*)0x7fff001fed29 = t150;
    *(uint64_t*)0x7fff001fed28 = v2985;

    // 0x18155f25d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x18155f26e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t151;
    *(uint8_t*)0x7fff001fed1e = t152;
    *(uint8_t*)0x7fff001fed1d = t153;
    *(uint8_t*)0x7fff001fed1c = t154;
    *(uint8_t*)0x7fff001fed1b = t155;
    *(uint8_t*)0x7fff001fed1a = t156;
    *(uint8_t*)0x7fff001fed19 = t157;
    *(uint64_t*)0x7fff001fed18 = v3011;

    // 0x18155f27d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t158;
    *(uint8_t*)0x7fff001fed06 = t159;
    *(uint8_t*)0x7fff001fed05 = t160;
    *(uint8_t*)0x7fff001fed04 = t161;
    *(uint8_t*)0x7fff001fed03 = t162;
    *(uint8_t*)0x7fff001fed02 = t163;
    *(uint8_t*)0x7fff001fed01 = t164;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x18155f294: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t165;
    *(uint8_t*)0x7fff001fed36 = t166;
    *(uint8_t*)0x7fff001fed35 = t167;
    *(uint8_t*)0x7fff001fed34 = t168;
    *(uint8_t*)0x7fff001fed33 = t169;
    *(uint8_t*)0x7fff001fed32 = t170;
    *(uint8_t*)0x7fff001fed31 = t171;
    *(uint64_t*)0x7fff001fed30 = v3039;

    // 0x18155f2a3: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3052;

    // 0x18155f2b2: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t172;
    *(uint8_t*)0x7fff001fecfe = t173;
    *(uint8_t*)0x7fff001fecfd = t174;
    *(uint8_t*)0x7fff001fecfc = t175;
    *(uint8_t*)0x7fff001fecfb = t176;
    *(uint8_t*)0x7fff001fecfa = t177;
    *(uint8_t*)0x7fff001fecf9 = t178;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x18155f2c1: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t179;
    *(uint8_t*)0x7fff001fed0e = t180;
    *(uint8_t*)0x7fff001fed0d = t181;
    *(uint8_t*)0x7fff001fed0c = t182;
    *(uint8_t*)0x7fff001fed0b = t183;
    *(uint8_t*)0x7fff001fed0a = t184;
    *(uint8_t*)0x7fff001fed09 = t185;
    *(uint64_t*)0x7fff001fed08 = v3078;

    // 0x18155f2d0: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t186;
    *(uint8_t*)0x7fff001fed26 = t187;
    *(uint8_t*)0x7fff001fed25 = t188;
    *(uint8_t*)0x7fff001fed24 = t189;
    *(uint8_t*)0x7fff001fed23 = t190;
    *(uint8_t*)0x7fff001fed22 = t191;
    *(uint8_t*)0x7fff001fed21 = t192;
    *(uint64_t*)0x7fff001fed20 = v3091;

    // 0x18155f2df: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x18155f2eb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t193;
    *(uint8_t*)0x7fff001fee0e = t194;
    *(uint8_t*)0x7fff001fee0d = t195;
    *(uint8_t*)0x7fff001fee0c = t196;
    *(uint8_t*)0x7fff001fee0b = t197;
    *(uint8_t*)0x7fff001fee0a = t198;
    *(uint8_t*)0x7fff001fee09 = t199;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x18155f30b: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155f323: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3143;

    // 0x18155f32e: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155f379: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155f3e7: mov qword ptr [r8 + r9], r15
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3443;

    // 0x18155f405: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x6b;
    *(uint8_t*)0x7fff001fed3e = 0x4;
    *(uint8_t*)0x7fff001fed3d = 0x29;
    *(uint8_t*)0x7fff001fed3c = 0xb6;
    *(uint8_t*)0x7fff001fed3b = 0x2;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0x71;
    *(uint64_t*)0x7fff001fed38 = v3479;

    // 0x18155f43a: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7 = 0x97;
    *(uint8_t*)0x6 = 0x76;
    *(uint8_t*)0x5 = 0x73;
    *(uint8_t*)0x4 = 0x3;
    *(uint8_t*)0x3 = 0xf8;
    *(uint8_t*)0x2 = 0xb6;
    *(uint8_t*)0x1 = 0x76;
    *(uint64_t*)0x0 = v3529;

    // 0x18155f4b8: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x89;
    *(uint8_t*)0x7fff001fed56 = 0xc2;
    *(uint8_t*)0x7fff001fed55 = 0xc6;
    *(uint8_t*)0x7fff001fed54 = 0x1e;
    *(uint8_t*)0x7fff001fed53 = 0x46;
    *(uint8_t*)0x7fff001fed52 = 0x40;
    *(uint8_t*)0x7fff001fed51 = 0xc0;
    *(uint64_t*)0x7fff001fed50 = v3704;

    // 0x18155f4dc: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xf0;
    *(uint8_t*)0x7fff001fed4e = 0x5a;
    *(uint8_t*)0x7fff001fed4d = 0xaf;
    *(uint8_t*)0x7fff001fed4c = 0xa5;
    *(uint8_t*)0x7fff001fed4b = 0x41;
    *(uint8_t*)0x7fff001fed4a = 0xd6;
    *(uint8_t*)0x7fff001fed49 = 0xa6;
    *(uint64_t*)0x7fff001fed48 = v3741;

    // 0x18155f4f7: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0x50;
    *(uint8_t*)0x7fff001fed44 = 0x5b;
    *(uint8_t*)0x7fff001fed43 = 0x8;
    *(uint8_t*)0x7fff001fed42 = 0x25;
    *(uint8_t*)0x7fff001fed41 = 0x9;
    *(uint64_t*)0x7fff001fed40 = v3768;

    // 0x18155f50b: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x180320c8f = 0x0;
    *(uint8_t*)0x180320c8e = 0x0;
    *(uint8_t*)0x180320c8d = 0x0;
    *(uint8_t*)0x180320c8c = 0x0;
    *(uint8_t*)0x180320c8b = 0x49;
    *(uint8_t*)0x180320c8a = 0xfb;
    *(uint8_t*)0x180320c89 = 0xaf;
    *(uint64_t*)0x180320c88 = v3787;

    // 0x18155f587: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3009;

    // 0x18155f5c5: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x2f;
    *(uint8_t*)0x7fff001fed66 = 0xaa;
    *(uint8_t*)0x7fff001fed65 = 0x8e;
    *(uint8_t*)0x7fff001fed64 = 0xb9;
    *(uint8_t*)0x7fff001fed63 = 0x2;
    *(uint8_t*)0x7fff001fed62 = 0x17;
    *(uint8_t*)0x7fff001fed61 = 0xe3;
    *(uint64_t*)0x7fff001fed60 = v3988;

    // 0x18155f5e3: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0xe6;
    *(uint8_t*)0x7fff001fed6e = 0x3a;
    *(uint8_t*)0x7fff001fed6d = 0xd2;
    *(uint8_t*)0x7fff001fed6c = 0xb4;
    *(uint8_t*)0x7fff001fed6b = 0x61;
    *(uint8_t*)0x7fff001fed6a = 0x7b;
    *(uint8_t*)0x7fff001fed69 = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v3984;

    // 0x18155f614: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xd0;
    *(uint8_t*)0x7fff001fed5e = 0x55;
    *(uint8_t*)0x7fff001fed5d = 0x71;
    *(uint8_t*)0x7fff001fed5c = 0x46;
    *(uint8_t*)0x7fff001fed5b = 0xfd;
    *(uint8_t*)0x7fff001fed5a = 0xe8;
    *(uint8_t*)0x7fff001fed59 = 0x1c;
    *(uint64_t*)0x7fff001fed58 = v4087;

    // 0x18155f635: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x180320c97 = 0x0;
    *(uint8_t*)0x180320c96 = 0x0;
    *(uint8_t*)0x180320c95 = 0x0;
    *(uint8_t*)0x180320c94 = 0x0;
    *(uint8_t*)0x180320c93 = 0x1f;
    *(uint8_t*)0x180320c92 = 0x18;
    *(uint8_t*)0x180320c91 = 0x33;
    *(uint64_t*)0x180320c90 = v4128;

    // 0x18155f6d7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4339;

    // 0x18155f78c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x97;
    *(uint8_t*)0x7fff001fed86 = 0x76;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0x3;
    *(uint8_t*)0x7fff001fed83 = 0xf8;
    *(uint8_t*)0x7fff001fed82 = 0xb6;
    *(uint8_t*)0x7fff001fed81 = 0x76;
    *(uint64_t*)0x7fff001fed80 = v4231;

    // 0x18155f804: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8b436a9270415ba1;

    // 0x18155f814: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4710;

    // 0x18155f87d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4840;

    // 0x18155f8a7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4895;

    // 0x18155f8ef: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4982;

    // 0x18155f93b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6e9df15ea2bacac9;

    // 0x18155f942: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5093;

    // 0x18155f97a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5152;

    // 0x18155f988: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x63;
    *(uint8_t*)0x7fff001fed8e = 0x18;
    *(uint8_t*)0x7fff001fed8d = 0x99;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0xca;
    *(uint8_t*)0x7fff001fed8a = 0x6a;
    *(uint8_t*)0x7fff001fed89 = 0xb3;
    *(uint64_t*)0x7fff001fed88 = v5181;

    // 0x18155fa5d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xc3;
    *(uint8_t*)0x7fff001fedb6 = 0xe;
    *(uint8_t*)0x7fff001fedb5 = 0x39;
    *(uint8_t*)0x7fff001fedb4 = 0x5b;
    *(uint8_t*)0x7fff001fedb3 = 0xaf;
    *(uint8_t*)0x7fff001fedb2 = 0x3a;
    *(uint8_t*)0x7fff001fedb1 = 0x21;
    *(uint64_t*)0x7fff001fedb0 = v3702;

    // 0x18155fa71: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5458;

    // 0x18155fac1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8746d3e68767ed67;

    // 0x18155faf5: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5610;

    // 0x18155fbdf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5894;

    // 0x18155fc2c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x31cbc6bdac4b9a89;

    // 0x18155fc4e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6010;

    // 0x18155fc8b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xe8;
    *(uint8_t*)0x7fff001fee16 = 0x2a;
    *(uint8_t*)0x7fff001fee15 = 0x53;
    *(uint8_t*)0x7fff001fee14 = 0xd8;
    *(uint8_t*)0x7fff001fee13 = 0xbb;
    *(uint8_t*)0x7fff001fee12 = 0xc5;
    *(uint8_t*)0x7fff001fee11 = 0x39;
    *(uint64_t*)0x7fff001fee10 = v6085;

    // 0x18155fcc9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0x54;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0x64;
    *(uint8_t*)0x7fff001fedd3 = 0xfb;
    *(uint8_t*)0x7fff001fedd2 = 0x88;
    *(uint8_t*)0x7fff001fedd1 = 0xef;
    *(uint64_t*)0x7fff001fedd0 = v6177;

    // 0x18155fcf1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x36;
    *(uint8_t*)0x7fff001fee06 = 0xa9;
    *(uint8_t*)0x7fff001fee05 = 0xe5;
    *(uint8_t*)0x7fff001fee04 = 0x8e;
    *(uint8_t*)0x7fff001fee03 = 0xa7;
    *(uint8_t*)0x7fff001fee02 = 0xe6;
    *(uint8_t*)0x7fff001fee01 = 0x8f;
    *(uint64_t*)0x7fff001fee00 = v6216;

    // 0x18155fd0d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6251;

    // 0x18155fd2c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x13;
    *(uint8_t*)0x7fff001fedce = 0x7b;
    *(uint8_t*)0x7fff001fedcd = 0x87;
    *(uint8_t*)0x7fff001fedcc = 0xde;
    *(uint8_t*)0x7fff001fedcb = 0x15;
    *(uint8_t*)0x7fff001fedca = 0x5e;
    *(uint8_t*)0x7fff001fedc9 = 0x5a;
    *(uint64_t*)0x7fff001fedc8 = v6286;

    // 0x18155fd48: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6321;

    // 0x18155fdad: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0x54;
    *(uint8_t*)0x7fff001fee45 = 0x83;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0xfb;
    *(uint8_t*)0x7fff001fee42 = 0x88;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v6185;

    // 0x18155fdb0: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t200;
    *(uint8_t*)0x7fff001fee7e = t201;
    *(uint8_t*)0x7fff001fee7d = t202;
    *(uint8_t*)0x7fff001fee7c = t203;
    *(uint8_t*)0x7fff001fee7b = t204;
    *(uint8_t*)0x7fff001fee7a = t205;
    *(uint8_t*)0x7fff001fee79 = t206;
    *(uint64_t*)0x7fff001fee78 = v6471;

    // 0x18155fe6b: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v6700;

    // 0x18155ff05: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x49;
    *(uint8_t*)0x7fff001feec2 = 0xfb;
    *(uint8_t*)0x7fff001feec1 = 0xaf;
    *(uint64_t*)0x7fff001feec0 = v6915;

    // 0x18155ff63: mov qword ptr [r15 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t214;
    *(uint8_t*)0x7fff001fef0e = t215;
    *(uint8_t*)0x7fff001fef0d = t216;
    *(uint8_t*)0x7fff001fef0c = t217;
    *(uint8_t*)0x7fff001fef0b = t218;
    *(uint8_t*)0x7fff001fef0a = t219;
    *(uint8_t*)0x7fff001fef09 = t220;
    *(uint64_t*)0x7fff001fef08 = v7060;

    // 0x18155ff6a: mov qword ptr [r15 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
    *(uint64_t*)0x7fff001fef60 = v6644;

    // 0x18156000c: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x97;
    *(uint8_t*)0x7fff001fefb6 = 0x76;
    *(uint8_t*)0x7fff001fefb5 = 0x73;
    *(uint8_t*)0x7fff001fefb4 = 0x3;
    *(uint8_t*)0x7fff001fefb3 = 0xf8;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x76;
    *(uint64_t*)0x7fff001fefb0 = v7254;

    // 0x18156002a: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0x6e;
    *(uint8_t*)0x7fff001fefdb = 0xe7;
    *(uint8_t*)0x7fff001fefda = 0x3b;
    *(uint8_t*)0x7fff001fefd9 = 0xf4;
    *(uint64_t*)0x7fff001fefd8 = v7293;

    // 0x1803de55b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x1803de560;

    // 0x1803de568: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x1803de56d;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t228;
    *(uint8_t*)0x7fff001feff6 = t229;
    *(uint8_t*)0x7fff001feff5 = t230;
    *(uint8_t*)0x7fff001feff4 = t231;
    *(uint8_t*)0x7fff001feff3 = t232;
    *(uint8_t*)0x7fff001feff2 = t233;
    *(uint8_t*)0x7fff001feff1 = t234;
    *(uint64_t*)0x7fff001feff0 = v7462;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t235;
    *(uint8_t*)0x7fff001fefee = t236;
    *(uint8_t*)0x7fff001fefed = t237;
    *(uint8_t*)0x7fff001fefec = t238;
    *(uint8_t*)0x7fff001fefeb = t239;
    *(uint8_t*)0x7fff001fefea = t240;
    *(uint8_t*)0x7fff001fefe9 = t241;
    *(uint64_t*)0x7fff001fefe8 = v7420;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t242;
    *(uint8_t*)0x7fff001fefe6 = t243;
    *(uint8_t*)0x7fff001fefe5 = t244;
    *(uint8_t*)0x7fff001fefe4 = t245;
    *(uint8_t*)0x7fff001fefe3 = t246;
    *(uint8_t*)0x7fff001fefe2 = t247;
    *(uint8_t*)0x7fff001fefe1 = t248;
    *(uint64_t*)0x7fff001fefe0 = v7454;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7448;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t249;
```
