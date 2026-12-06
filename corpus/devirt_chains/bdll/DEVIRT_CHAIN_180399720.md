# Devirtualized pseudocode — chain bdll_180399720

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180399720` |
| seed | `0xec523bff9b6fbac1` |
| insns_emulated | `913` |
| expected_insns | `821` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 815 |
| raw mem_writes | 1021 |
| stmts after lifting | 1836 |
| constant-only writes before fold | 1214 |
| constant-only writes after fold  | 1214 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 596 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xf29a331f7997ace3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2861 - v2898)
    t2 = (v2846 - v2898)
    t3 = (v3484 + v2938)
    t4 = (v3502 - v3475)
    t5 = (v3529 + v3521)
    t6 = (v3815 + v2938)
    t7 = (v3841 - v3809)
    t8 = (v3857 + v3849)
    t9 = (v4034 - v3953)
   t10 = (v4046 + v4036)
   t11 = (v4061 + v4053)
   t12 = (v4079 + v4036)
   t13 = (v3953 + v4107)
   t14 = (v4086 - v4107)
   t15 = (v4138 + v4130)
   t16 = -(v5949)
   t17 = (v5967 - v5949)
   t18 = (v5949 + v5963)
   t19 = (v5969 - v5963)
   t20 = (v5951 - v5963)
   t21 = (v6120 - v6122)
   t22 = (v6267 - v6265)
   t23 = (v6277 + v6265)
   t24 = (v5708 - v6281)
   t25 = (v6361 - v6281)
   t26 = (v6363 - v6328)
   t27 = (v6427 - v6186)
   t28 = (v6443 - v6186)
   t29 = (v6461 + v6453)
   t30 = (v6536 - v6328)
   t31 = (v6328 + v6281)
   t32 = (v6643 - v6621)
   t33 = (v6665 + v6657)
   t34 = (v7045 * v7043)
   t35 = (v7051 >> 0x20)
   t36 = (v7060 >> 0x3c)
   t37 = (v7053 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
   t38 = (v7069 ^ v7047)
   t39 = (v7076 * v7043)
   t40 = (v7083 ^ v7041)
   t41 = (v7094 * v7087)
   t42 = (v7100 ^ v7096)
   t43 = (v7087 * v7117)
   t44 = (v7123 ^ v7119)
   t45 = (v7142 * v7039)
   t46 = extract<127:64>((zext<?>(v7142) * 0x918569a3))
   t47 = extract<63:0>(bvudiv(concat(v7145, v7144), zext<?>(v6931)))
   t48 = extract<63:0>(bvurem(concat(v7145, v7144), zext<?>(v6931)))
   t49 = extract<63:56>(v2059)
   t50 = extract<55:48>(v2059)
   t51 = extract<47:40>(v2059)
   t52 = extract<39:32>(v2059)
   t53 = extract<31:24>(v2059)
   t54 = extract<23:16>(v2059)
   t55 = extract<15:8>(v2059)
   t56 = extract<63:56>(v2050)
   t57 = extract<55:48>(v2050)
   t58 = extract<47:40>(v2050)
   t59 = extract<39:32>(v2050)
   t60 = extract<31:24>(v2050)
   t61 = extract<23:16>(v2050)
   t62 = extract<15:8>(v2050)
   t63 = extract<63:56>(v2056)
   t64 = extract<55:48>(v2056)
   t65 = extract<47:40>(v2056)
   t66 = extract<39:32>(v2056)
   t67 = extract<31:24>(v2056)
   t68 = extract<23:16>(v2056)
   t69 = extract<15:8>(v2056)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2049)
   t78 = extract<55:48>(v2049)
   t79 = extract<47:40>(v2049)
   t80 = extract<39:32>(v2049)
   t81 = extract<31:24>(v2049)
   t82 = extract<23:16>(v2049)
   t83 = extract<15:8>(v2049)
   t84 = extract<63:56>(v2055)
   t85 = extract<55:48>(v2055)
   t86 = extract<47:40>(v2055)
   t87 = extract<39:32>(v2055)
   t88 = extract<31:24>(v2055)
   t89 = extract<23:16>(v2055)
   t90 = extract<15:8>(v2055)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2051)
   t99 = extract<55:48>(v2051)
  t100 = extract<47:40>(v2051)
  t101 = extract<39:32>(v2051)
  t102 = extract<31:24>(v2051)
  t103 = extract<23:16>(v2051)
  t104 = extract<15:8>(v2051)
  t105 = extract<63:56>(v2247)
  t106 = extract<55:48>(v2247)
  t107 = extract<47:40>(v2247)
  t108 = extract<39:32>(v2247)
  t109 = extract<31:24>(v2247)
  t110 = extract<23:16>(v2247)
  t111 = extract<15:8>(v2247)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2053)
  t120 = extract<55:48>(v2053)
  t121 = extract<47:40>(v2053)
  t122 = extract<39:32>(v2053)
  t123 = extract<31:24>(v2053)
  t124 = extract<23:16>(v2053)
  t125 = extract<15:8>(v2053)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2805)
  t134 = extract<55:48>(v2805)
  t135 = extract<47:40>(v2805)
  t136 = extract<39:32>(v2805)
  t137 = extract<31:24>(v2805)
  t138 = extract<23:16>(v2805)
  t139 = extract<15:8>(v2805)
  t140 = extract<63:56>(v2820)
  t141 = extract<55:48>(v2820)
  t142 = extract<47:40>(v2820)
  t143 = extract<39:32>(v2820)
  t144 = extract<31:24>(v2820)
  t145 = extract<23:16>(v2820)
  t146 = extract<15:8>(v2820)
  t147 = extract<63:56>(v2833)
  t148 = extract<55:48>(v2833)
  t149 = extract<47:40>(v2833)
  t150 = extract<39:32>(v2833)
  t151 = extract<31:24>(v2833)
  t152 = extract<23:16>(v2833)
  t153 = extract<15:8>(v2833)
  t154 = extract<63:56>(v2848)
  t155 = extract<55:48>(v2848)
  t156 = extract<47:40>(v2848)
  t157 = extract<39:32>(v2848)
  t158 = extract<31:24>(v2848)
  t159 = extract<23:16>(v2848)
  t160 = extract<15:8>(v2848)
  t161 = extract<63:56>(v2912)
  t162 = extract<55:48>(v2912)
  t163 = extract<47:40>(v2912)
  t164 = extract<39:32>(v2912)
  t165 = extract<31:24>(v2912)
  t166 = extract<23:16>(v2912)
  t167 = extract<15:8>(v2912)
  t168 = extract<63:56>(v2940)
  t169 = extract<55:48>(v2940)
  t170 = extract<47:40>(v2940)
  t171 = extract<39:32>(v2940)
  t172 = extract<31:24>(v2940)
  t173 = extract<23:16>(v2940)
  t174 = extract<15:8>(v2940)
  t175 = extract<63:56>(v2966)
  t176 = extract<55:48>(v2966)
  t177 = extract<47:40>(v2966)
  t178 = extract<39:32>(v2966)
  t179 = extract<31:24>(v2966)
  t180 = extract<23:16>(v2966)
  t181 = extract<15:8>(v2966)
  t182 = extract<63:56>(v2938)
  t183 = extract<55:48>(v2938)
  t184 = extract<47:40>(v2938)
  t185 = extract<39:32>(v2938)
  t186 = extract<31:24>(v2938)
  t187 = extract<23:16>(v2938)
  t188 = extract<15:8>(v2938)
  t189 = extract<63:56>(v3502)
  t190 = extract<55:48>(v3502)
  t191 = extract<47:40>(v3502)
  t192 = extract<39:32>(v3502)
  t193 = extract<31:24>(v3502)
  t194 = extract<23:16>(v3502)
  t195 = extract<15:8>(v3502)
  t196 = extract<63:56>(v3822)
  t197 = extract<55:48>(v3822)
  t198 = extract<47:40>(v3822)
  t199 = extract<39:32>(v3822)
  t200 = extract<31:24>(v3822)
  t201 = extract<23:16>(v3822)
  t202 = extract<15:8>(v3822)
  t203 = extract<63:56>(v4111)
  t204 = extract<55:48>(v4111)
  t205 = extract<47:40>(v4111)
  t206 = extract<39:32>(v4111)
  t207 = extract<31:24>(v4111)
  t208 = extract<23:16>(v4111)
  t209 = extract<15:8>(v4111)
  t210 = extract<63:56>(v6068)
  t211 = extract<55:48>(v6068)
  t212 = extract<47:40>(v6068)
  t213 = extract<39:32>(v6068)
  t214 = extract<31:24>(v6068)
  t215 = extract<23:16>(v6068)
  t216 = extract<15:8>(v6068)
  t217 = extract<63:56>(v6143)
  t218 = extract<55:48>(v6143)
  t219 = extract<47:40>(v6143)
  t220 = extract<39:32>(v6143)
  t221 = extract<31:24>(v6143)
  t222 = extract<23:16>(v6143)
  t223 = extract<15:8>(v6143)
  t224 = extract<63:56>(v6307)
  t225 = extract<55:48>(v6307)
  t226 = extract<47:40>(v6307)
  t227 = extract<39:32>(v6307)
  t228 = extract<31:24>(v6307)
  t229 = extract<23:16>(v6307)
  t230 = extract<15:8>(v6307)
  t231 = extract<63:56>(v6602)
  t232 = extract<55:48>(v6602)
  t233 = extract<47:40>(v6602)
  t234 = extract<39:32>(v6602)
  t235 = extract<31:24>(v6602)
  t236 = extract<23:16>(v6602)
  t237 = extract<15:8>(v6602)
  t238 = extract<63:56>(v6967)
  t239 = extract<55:48>(v6967)
  t240 = extract<47:40>(v6967)
  t241 = extract<39:32>(v6967)
  t242 = extract<31:24>(v6967)
  t243 = extract<23:16>(v6967)
  t244 = extract<15:8>(v6967)
  t245 = extract<63:56>(v6925)
  t246 = extract<55:48>(v6925)
  t247 = extract<47:40>(v6925)
  t248 = extract<39:32>(v6925)
  t249 = extract<31:24>(v6925)
  t250 = extract<23:16>(v6925)
  t251 = extract<15:8>(v6925)
  t252 = extract<63:56>(v6959)
  t253 = extract<55:48>(v6959)
  t254 = extract<47:40>(v6959)
  t255 = extract<39:32>(v6959)
  t256 = extract<31:24>(v6959)
  t257 = extract<23:16>(v6959)
  t258 = extract<15:8>(v6959)
  t259 = (v6953 & v7102)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a5f4b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805a8c2b: mov rbp, rsp
    rbp = v2770;

    // 0x1805a8c35: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805a8c3d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805a8c49: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1805a8c4e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805a8c57: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805a8c66: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1805a8c6e: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805a8c7d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1805a8c85: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1805a8cb9: sub rdx, r8
    rdx = t1;

    // 0x1805a8cbc: imul rdx, r13
    rdx = v2900;

    // 0x1805a8cc0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1805a8cde: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x1805a8ce6: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805a8cf2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1805a8cfe: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1805a8d18: mov r9, rsi
    r9 = v2979;

    // 0x1805a8d25: mov rdi, rsi
    rdi = v2979;

    // 0x1805a8d39: add rdx, rdi
    rdx = v3033;

    // 0x1805a8d3c: imul rdx, r13
    rdx = v3041;

    // 0x1805a8d6c: mov r9, rsi
    r9 = v2979;

    // 0x1805a8d7e: mov r10, r9
    r10 = v3121;

    // 0x1805a8d85: or rdi, r10
    rdi = v3088;

    // 0x1805a8db4: add rsi, r10
    rsi = v3199;

    // 0x1805a8de1: mov rbx, r14
    rbx = v2818;

    // 0x1805a8df8: add r9, r10
    r9 = v3263;

    // 0x1805a8e44: add rsi, rdi
    rsi = v3352;

    // 0x1805a8e47: sub rax, r8
    rax = t2;

    // 0x1805a8e4a: imul rax, r13
    rax = v3372;

    // 0x1805a8e52: mov rdx, r14
    rdx = v2818;

    // 0x1805a8e58: mov r10, r8
    r10 = v2898;

    // 0x1805a8e88: imul rax, r13
    rax = v3426;

    // 0x1805a8ebd: add rdi, r15
    rdi = t3;

    // 0x1805a8ec7: sub rdi, rsi
    rdi = t4;

    // 0x1805a8ed4: add r9, rdi
    r9 = t5;

    // 0x1805a8ef6: add r9, rdi
    r9 = v3541;

    // 0x1805a8f3b: imul rdx, r8
    rdx = v3642;

    // 0x1805a8f5f: imul rdi, r13
    rdi = v3681;

    // 0x1805a8f8d: add rdx, r9
    rdx = v3736;

    // 0x1805a8fb8: mov rsi, rdi
    rsi = v3778;

    // 0x1805a8fbb: mov r14, qword ptr [rbp - 0x60]
    r14 = v2953;

    // 0x1805a8fbf: sub rsi, r14
    rsi = v3797;

    // 0x1805a8fc2: imul rsi, r13
    rsi = v3801;

    // 0x1805a8fd3: add rdi, r15
    rdi = t6;

    // 0x1805a8fdd: sub rdi, r14
    rdi = v3822;

    // 0x1805a8fe0: sub rdi, rsi
    rdi = t7;

    // 0x1805a8fed: add r9, rdi
    r9 = t8;

    // 0x1805a8ff0: add rsi, r14
    rsi = v3809;

    // 0x1805a8ff7: mov r15, rcx
    r15 = v3084;

    // 0x1805a8ffe: add r9, rsi
    r9 = v3867;

    // 0x1805a9039: imul rdi, r8
    rdi = v3941;

    // 0x1805a903d: mov rax, r10
    rax = v3405;

    // 0x1805a9040: mov rsi, r10
    rsi = v3405;

    // 0x1805a9066: imul r9, r13
    r9 = v3994;

    // 0x1805a907b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2966;

    // 0x1805a907f: sub rcx, rax
    rcx = t9;

    // 0x1805a908f: add rdx, rcx
    rdx = t10;

    // 0x1805a909c: add rsi, rdx
    rsi = t11;

    // 0x1805a909f: mov rdx, r13
    rdx = v2896;

    // 0x1805a90a2: imul rdx, rcx
    rdx = v4036;

    // 0x1805a90b3: add rdi, rcx
    rdi = t12;

    // 0x1805a90b6: mov rcx, qword ptr [rdx + rax]
    rcx = v3364;

    // 0x1805a90be: imul rsi, r13
    rsi = v4063;

    // 0x1805a90c2: add rax, rsi
    rax = t13;

    // 0x1805a90c9: sub rdi, rsi
    rdi = t14;

    // 0x1805a90d6: add rax, rdi
    rax = t15;

    // 0x1805a90e3: mov rsi, r10
    rsi = v4032;

    // 0x1805a90e6: xor rsi, rdx
    rsi = v4148;

    // 0x1805a90ed: mov rcx, rsi
    rcx = v4159;

    // 0x1805a90f4: mov rdi, rsi
    rdi = v4159;

    // 0x1805a9101: mov rbx, rdi
    rbx = v4188;

    // 0x1805a910e: mov r9, r10
    r9 = v4032;

    // 0x1805a9111: xor r9, rdi
    r9 = v4197;

    // 0x1805a9118: mov rcx, r9
    rcx = v4208;

    // 0x1805a911f: mov rsi, r9
    rsi = v4208;

    // 0x1805a913e: mov rdi, r10
    rdi = v4032;

    // 0x1805a9141: mov r14, r10
    r14 = v4032;

    // 0x1805a9144: xor rdi, rdx
    rdi = v4252;

    // 0x1805a914b: mov rcx, rdi
    rcx = v4265;

    // 0x1805a9152: mov r10, rdi
    r10 = v4265;

    // 0x1805a917d: mov rdi, r14
    rdi = v4256;

    // 0x1805a9180: xor rdi, rdx
    rdi = v4321;

    // 0x1805a9187: mov rcx, rdi
    rcx = v4332;

    // 0x1805a918e: mov r10, rdi
    r10 = v4332;

    // 0x1805a91de: mov r10, r14
    r10 = v4256;

    // 0x1805a91e1: xor r10, r9
    r10 = v4447;

    // 0x1805a91e8: mov rcx, r10
    rcx = v4458;

    // 0x1805a91ef: mov rbx, r10
    rbx = v4458;

    // 0x1805a9216: mov rbx, rsi
    rbx = v4522;

    // 0x1805a9223: mov r10, r14
    r10 = v4256;

    // 0x1805a9226: mov rax, r14
    rax = v4256;

    // 0x1805a9229: xor r10, r9
    r10 = v4526;

    // 0x1805a9230: mov rcx, r10
    rcx = v4539;

    // 0x1805a9237: mov rsi, r10
    rsi = v4539;

    // 0x1805a9243: mov r14, rbx
    r14 = v4568;

    // 0x1805a925b: mov r9, rax
    r9 = v4530;

    // 0x1805a925e: xor r9, rdi
    r9 = v4599;

    // 0x1805a9265: mov rcx, r9
    rcx = v4610;

    // 0x1805a926c: mov r10, r9
    r10 = v4610;

    // 0x1805a9297: mov r10, rax
    r10 = v4530;

    // 0x1805a929a: xor r10, r9
    r10 = v4666;

    // 0x1805a92a1: mov rcx, r10
    rcx = v4677;

    // 0x1805a92a8: mov rbx, r10
    rbx = v4677;

    // 0x1805a92ed: sub r9, rdx
    r9 = v4770;

    // 0x1805a92f0: imul r9, r10
    r9 = v4772;

    // 0x1805a9304: mov r10, rax
    r10 = v4530;

    // 0x1805a9307: mov r15, rax
    r15 = v4530;

    // 0x1805a9311: xor r10, rdi
    r10 = v4793;

    // 0x1805a9318: mov rcx, r10
    rcx = v4817;

    // 0x1805a931f: mov r14, r10
    r14 = v4817;

    // 0x1805a9349: mov r14, rdi
    r14 = v4888;

    // 0x1805a935a: mov r10, r15
    r10 = v4797;

    // 0x1805a935d: xor r10, rdi
    r10 = v4894;

    // 0x1805a9364: mov rcx, r10
    rcx = v4905;

    // 0x1805a936b: mov rbx, r10
    rbx = v4905;

    // 0x1805a9378: mov r8, r14
    r8 = v4934;

    // 0x1805a938c: add r9, rdx
    r9 = v4780;

    // 0x1805a93a9: mov r15, qword ptr [rbp - 0x10]
    r15 = v4094;

    // 0x1805a93ad: mov rsi, r15
    rsi = v5000;

    // 0x1805a93b7: mov rcx, rsi
    rcx = v5011;

    // 0x1805a93be: mov rdx, rsi
    rdx = v5011;

    // 0x1805a93cc: add r14, r9
    r14 = v4972;

    // 0x1805a93e0: mov rdi, r15
    rdi = v5000;

    // 0x1805a93ea: mov rcx, rdi
    rcx = v5074;

    // 0x1805a93f1: mov rax, rdi
    rax = v5074;

    // 0x1805a940f: mov rdi, r15
    rdi = v5000;

    // 0x1805a9419: mov rcx, rdi
    rcx = v5132;

    // 0x1805a9420: mov r9, rdi
    r9 = v5132;

    // 0x1805a9468: imul rdi, rsi
    rdi = v5208;

    // 0x1805a946c: mov r9, rdi
    r9 = v5229;

    // 0x1805a9482: mov rdi, r15
    rdi = v5000;

    // 0x1805a948c: mov rcx, rdi
    rcx = v5262;

    // 0x1805a9493: mov r8, rdi
    r8 = v5262;

    // 0x1805a94d0: mov rsi, r15
    rsi = v5000;

    // 0x1805a94da: mov rcx, rsi
    rcx = v5354;

    // 0x1805a94e1: mov r10, rsi
    r10 = v5354;

    // 0x1805a94f5: mov rax, r10
    rax = v5394;

    // 0x1805a94fe: mov r8, r9
    r8 = v5233;

    // 0x1805a951c: mov rsi, r15
    rsi = v5000;

    // 0x1805a9526: mov rcx, rsi
    rcx = v5453;

    // 0x1805a952d: mov rdi, rsi
    rdi = v5453;

    // 0x1805a9537: mov rax, qword ptr [rbp - 0x80]
    rax = v3084;

    // 0x1805a9551: mov r11, r15
    r11 = v5000;

    // 0x1805a955b: mov rcx, r11
    rcx = v5515;

    // 0x1805a9562: mov rdx, r11
    rdx = v5515;

    // 0x1805a9580: mov r11, r15
    r11 = v5000;

    // 0x1805a958a: mov rcx, r11
    rcx = v5573;

    // 0x1805a9595: mov r12, r11
    r12 = v5573;

    // 0x1805a95c8: lea rdx, [r8 + r9]
    rdx = v5419;

    // 0x1805a95f9: mov r8, r15
    r8 = v5000;

    // 0x1805a9603: mov rcx, r15
    rcx = v5717;

    // 0x1805a960a: mov r12, r15
    r12 = v5717;

    // 0x1805a9611: shr r12, cl
    r12 = v5732;

    // 0x1805a962e: mov rax, qword ptr [rbp - 0x20]
    rax = v4111;

    // 0x1805a9632: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4388;

    // 0x1805a9648: mov rax, r8
    rax = v5708;

    // 0x1805a9652: mov rcx, rax
    rcx = v5800;

    // 0x1805a9659: mov r12, rax
    r12 = v5800;

    // 0x1805a967a: sub r12, r9
    r12 = v5864;

    // 0x1805a967d: sub r12, rsi
    r12 = v5872;

    // 0x1805a9691: add rdx, rsi
    rdx = v5898;

    // 0x1805a96a5: add rcx, rax
    rcx = v5916;

    // 0x1805a96a8: mov rdi, rcx
    rdi = v5928;

    // 0x1805a96af: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2848;

    // 0x1805a96b6: sub r13, rcx
    r13 = t16;

    // 0x1805a96b9: mov rax, r13
    rax = v5951;

    // 0x1805a96bc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5216;

    // 0x1805a96c0: imul rax, rsi
    rax = v5959;

    // 0x1805a96c4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2805;

    // 0x1805a96cb: sub rdx, rcx
    rdx = t17;

    // 0x1805a96ce: add rcx, rax
    rcx = t18;

    // 0x1805a96d1: sub rdx, rax
    rdx = t19;

    // 0x1805a96d4: sub r13, rax
    r13 = t20;

    // 0x1805a96d7: mov r14, qword ptr [rbp - 0x38]
    r14 = v5325;

    // 0x1805a96db: mov rax, r14
    rax = v6001;

    // 0x1805a96e2: add rcx, rax
    rcx = v5977;

    // 0x1805a96e5: sub r13, rax
    r13 = v5993;

    // 0x1805a96e8: sub rdx, rax
    rdx = v5985;

    // 0x1805a96f0: add rcx, r13
    rcx = v6009;

    // 0x1805a96f3: sub rdx, r13
    rdx = v6025;

    // 0x1805a96fe: add rdx, rcx
    rdx = v6037;

    // 0x1805a9701: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x1805a971c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x1805a9720: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2940;

    // 0x1805a9724: sub rcx, rdx
    rcx = t21;

    // 0x1805a972e: add rax, rdx
    rax = v6122;

    // 0x1805a9735: mov rax, qword ptr [rbp - 0xa0]
    rax = v3541;

    // 0x1805a973c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4530;

    // 0x1805a9743: sub rax, rcx
    rax = v6162;

    // 0x1805a9746: imul rax, rsi
    rax = v6166;

    // 0x1805a974a: add rax, rcx
    rax = v6174;

    // 0x1805a974d: mov r15, rax
    r15 = v6178;

    // 0x1805a9769: add rcx, rdx
    rcx = v6194;

    // 0x1805a976c: mov rax, qword ptr [rbp - 0x98]
    rax = v4752;

    // 0x1805a9773: imul rcx, rax
    rcx = v6196;

    // 0x1805a978b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4934;

    // 0x1805a9796: mov r11, rcx
    r11 = v6241;

    // 0x1805a979d: or rbx, rax
    rbx = v6204;

    // 0x1805a97a0: mov rax, qword ptr [rbp - 0xe8]
    rax = v2925;

    // 0x1805a97a7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2938;

    // 0x1805a97ae: sub rcx, rax
    rcx = t22;

    // 0x1805a97b1: imul rbx, rcx
    rbx = v6269;

    // 0x1805a97b5: add rbx, rax
    rbx = t23;

    // 0x1805a97c9: sub r8, rbx
    r8 = t24;

    // 0x1805a97d0: mov r13, r8
    r13 = v6307;

    // 0x1805a97d3: imul r13, rsi
    r13 = v6326;

    // 0x1805a97d7: sub rdx, r11
    rdx = v6221;

    // 0x1805a97e7: imul r12, rsi
    r12 = v6342;

    // 0x1805a97ef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2912;

    // 0x1805a97f6: sub rcx, rbx
    rcx = t25;

    // 0x1805a97f9: sub rcx, r13
    rcx = t26;

    // 0x1805a97fc: mov rsi, rcx
    rsi = v6371;

    // 0x1805a980b: or r10, r14
    r10 = v6001;

    // 0x1805a9826: mov rax, qword ptr [rbp - 0xf8]
    rax = v2833;

    // 0x1805a982d: mov rdi, r15
    rdi = v6186;

    // 0x1805a9830: sub rax, r15
    rax = t27;

    // 0x1805a9837: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3502;

    // 0x1805a983e: sub r8, r15
    r8 = t28;

    // 0x1805a9841: sub r8, r14
    r8 = v6445;

    // 0x1805a984e: add r15, r8
    r15 = t29;

    // 0x1805a9851: add rdi, r14
    rdi = v6429;

    // 0x1805a9854: sub rax, r14
    rax = v6431;

    // 0x1805a9857: mov r8, qword ptr [rbp - 0x48]
    r8 = v5673;

    // 0x1805a985f: add rdi, r15
    rdi = v6471;

    // 0x1805a9862: sub rax, r15
    rax = v6479;

    // 0x1805a9865: mov r14, qword ptr [rbp - 0x18]
    r14 = v5831;

    // 0x1805a986d: add rax, rdi
    rax = v6493;

    // 0x1805a9870: mov r15, qword ptr [rbp - 0x40]
    r15 = v2673;

    // 0x1805a987b: mov rax, qword ptr [rbp - 0x10]
    rax = v6307;

    // 0x1805a987f: sub rax, r13
    rax = t30;

    // 0x1805a9882: add r13, rbx
    r13 = t31;

    // 0x1805a9885: sub rax, rsi
    rax = v6538;

    // 0x1805a9888: sub rcx, rsi
    rcx = v6371;

    // 0x1805a988b: add r13, rsi
    r13 = v6546;

    // 0x1805a9892: sub rcx, rax
    rcx = v6562;

    // 0x1805a9895: add r13, rax
    r13 = v6570;

    // 0x1805a989c: add r13, rcx
    r13 = v6590;

    // 0x1805a98a6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3758;

    // 0x1805a98ad: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2953;

    // 0x1805a98c1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3822;

    // 0x1805a98c8: sub rsi, rcx
    rsi = t32;

    // 0x1805a98cf: sub rsi, r10
    rsi = v6645;

    // 0x1805a98dc: add rbx, rsi
    rbx = t33;

    // 0x1805a98df: sub rax, r10
    rax = v6635;

    // 0x1805a98e2: add r10, qword ptr [rbp - 0xc8]
    r10 = v3778;

    // 0x1805a98ed: sub rax, rbx
    rax = v6675;

    // 0x1805a98f0: add r10, rbx
    r10 = v6683;

    // 0x1805a98f7: add r10, rax
    r10 = v6703;

    // 0x1805a9901: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4403;

    // 0x1805a9916: add rax, r9
    rax = v6746;

    // 0x1805a992f: sub rdx, r11
    rdx = v6405;

    // 0x1805a9943: sub rdx, r9
    rdx = v6779;

    // 0x1805a9957: add rax, qword ptr [rbp - 0xb0]
    rax = v3251;

    // 0x1805a9962: add rax, qword ptr [rbp - 0x28]
    rax = v6831;

    // 0x1805a9969: add rax, r11
    rax = v6847;

    // 0x1805a996c: add rax, r9
    rax = v6855;

    // 0x1805a996f: add rax, r10
    rax = v6863;

    // 0x1805a9983: mov r12, r15
    r12 = v6523;

    // 0x1805a998d: pop rbp
    rbp = v2057;

    // 0x1803a3843: mov rsp, r12
    rsp = v6897;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6068;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6143;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6515;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6602;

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
    rax = v6715;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6941;

    // 0x18014a178: mov rax, rcx
    rax = v6939;

    // 0x18014a185: mov rsi, rcx
    rsi = v6939;

    // 0x18014a188: imul rsi, r11
    rsi = t34;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7047;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t35;

    // 0x18014a193: mov rcx, rsi
    rcx = v7047;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t36;

    // 0x18014a19a: shr rdx, cl
    rdx = t37;

    // 0x18014a19d: xor rdx, rsi
    rdx = t38;

    // 0x18014a1a0: imul rdx, r11
    rdx = t39;

    // 0x18014a1a4: xor rdx, rax
    rdx = t40;

    // 0x18014a1b1: imul rax, rdx
    rax = t41;

    // 0x18014a1bf: xor rcx, rax
    rcx = t42;

    // 0x18014a1d1: imul rdx, rax
    rdx = t43;

    // 0x18014a1df: xor rsi, rdx
    rsi = t44;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7102;

    // 0x18014a1ea: mov rax, r11
    rax = v7132;

    // 0x18014a1ed: mul r10
    rax = t45;
    rdx = t46;

    // 0x18014a1f0: div r8
    rax = t47;
    rdx = t48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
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
    *(uint8_t*)0x7fff001fee7f = t56;
    *(uint8_t*)0x7fff001fee7e = t57;
    *(uint8_t*)0x7fff001fee7d = t58;
    *(uint8_t*)0x7fff001fee7c = t59;
    *(uint8_t*)0x7fff001fee7b = t60;
    *(uint8_t*)0x7fff001fee7a = t61;
    *(uint8_t*)0x7fff001fee79 = t62;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t63;
    *(uint8_t*)0x7fff001fee26 = t64;
    *(uint8_t*)0x7fff001fee25 = t65;
    *(uint8_t*)0x7fff001fee24 = t66;
    *(uint8_t*)0x7fff001fee23 = t67;
    *(uint8_t*)0x7fff001fee22 = t68;
    *(uint8_t*)0x7fff001fee21 = t69;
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
    *(uint8_t*)0x7fff001feebf = t70;
    *(uint8_t*)0x7fff001feebe = t71;
    *(uint8_t*)0x7fff001feebd = t72;
    *(uint8_t*)0x7fff001feebc = t73;
    *(uint8_t*)0x7fff001feebb = t74;
    *(uint8_t*)0x7fff001feeba = t75;
    *(uint8_t*)0x7fff001feeb9 = t76;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t77;
    *(uint8_t*)0x7fff001feec6 = t78;
    *(uint8_t*)0x7fff001feec5 = t79;
    *(uint8_t*)0x7fff001feec4 = t80;
    *(uint8_t*)0x7fff001feec3 = t81;
    *(uint8_t*)0x7fff001feec2 = t82;
    *(uint8_t*)0x7fff001feec1 = t83;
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
    *(uint8_t*)0x7fff001feee7 = t84;
    *(uint8_t*)0x7fff001feee6 = t85;
    *(uint8_t*)0x7fff001feee5 = t86;
    *(uint8_t*)0x7fff001feee4 = t87;
    *(uint8_t*)0x7fff001feee3 = t88;
    *(uint8_t*)0x7fff001feee2 = t89;
    *(uint8_t*)0x7fff001feee1 = t90;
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
    *(uint8_t*)0x7fff001feeff = t91;
    *(uint8_t*)0x7fff001feefe = t92;
    *(uint8_t*)0x7fff001feefd = t93;
    *(uint8_t*)0x7fff001feefc = t94;
    *(uint8_t*)0x7fff001feefb = t95;
    *(uint8_t*)0x7fff001feefa = t96;
    *(uint8_t*)0x7fff001feef9 = t97;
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
    *(uint8_t*)0x7fff001fef0f = t98;
    *(uint8_t*)0x7fff001fef0e = t99;
    *(uint8_t*)0x7fff001fef0d = t100;
    *(uint8_t*)0x7fff001fef0c = t101;
    *(uint8_t*)0x7fff001fef0b = t102;
    *(uint8_t*)0x7fff001fef0a = t103;
    *(uint8_t*)0x7fff001fef09 = t104;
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
    *(uint8_t*)0x7fff001fef37 = t105;
    *(uint8_t*)0x7fff001fef36 = t106;
    *(uint8_t*)0x7fff001fef35 = t107;
    *(uint8_t*)0x7fff001fef34 = t108;
    *(uint8_t*)0x7fff001fef33 = t109;
    *(uint8_t*)0x7fff001fef32 = t110;
    *(uint8_t*)0x7fff001fef31 = t111;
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
    *(uint8_t*)0x7fff001fef67 = t112;
    *(uint8_t*)0x7fff001fef66 = t113;
    *(uint8_t*)0x7fff001fef65 = t114;
    *(uint8_t*)0x7fff001fef64 = t115;
    *(uint8_t*)0x7fff001fef63 = t116;
    *(uint8_t*)0x7fff001fef62 = t117;
    *(uint8_t*)0x7fff001fef61 = t118;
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
    *(uint8_t*)0x7fff001fef7f = t119;
    *(uint8_t*)0x7fff001fef7e = t120;
    *(uint8_t*)0x7fff001fef7d = t121;
    *(uint8_t*)0x7fff001fef7c = t122;
    *(uint8_t*)0x7fff001fef7b = t123;
    *(uint8_t*)0x7fff001fef7a = t124;
    *(uint8_t*)0x7fff001fef79 = t125;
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
    *(uint8_t*)0x7fff001fefbf = t126;
    *(uint8_t*)0x7fff001fefbe = t127;
    *(uint8_t*)0x7fff001fefbd = t128;
    *(uint8_t*)0x7fff001fefbc = t129;
    *(uint8_t*)0x7fff001fefbb = t130;
    *(uint8_t*)0x7fff001fefba = t131;
    *(uint8_t*)0x7fff001fefb9 = t132;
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

    // 0x180399737: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a5f5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a5f6d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805a8c2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805a8c39: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xed;
    *(uint8_t*)0x7fff001fedce = 0xa;
    *(uint8_t*)0x7fff001fedcd = 0xb2;
    *(uint8_t*)0x7fff001fedcc = 0x32;
    *(uint8_t*)0x7fff001fedcb = 0x49;
    *(uint8_t*)0x7fff001fedca = 0x34;
    *(uint8_t*)0x7fff001fedc9 = 0xd1;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1805a8c42: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t133;
    *(uint8_t*)0x7fff001fed5e = t134;
    *(uint8_t*)0x7fff001fed5d = t135;
    *(uint8_t*)0x7fff001fed5c = t136;
    *(uint8_t*)0x7fff001fed5b = t137;
    *(uint8_t*)0x7fff001fed5a = t138;
    *(uint8_t*)0x7fff001fed59 = t139;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1805a8c53: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t140;
    *(uint8_t*)0x7fff001fee06 = t141;
    *(uint8_t*)0x7fff001fee05 = t142;
    *(uint8_t*)0x7fff001fee04 = t143;
    *(uint8_t*)0x7fff001fee03 = t144;
    *(uint8_t*)0x7fff001fee02 = t145;
    *(uint8_t*)0x7fff001fee01 = t146;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1805a8c5f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t147;
    *(uint8_t*)0x7fff001fed3e = t148;
    *(uint8_t*)0x7fff001fed3d = t149;
    *(uint8_t*)0x7fff001fed3c = t150;
    *(uint8_t*)0x7fff001fed3b = t151;
    *(uint8_t*)0x7fff001fed3a = t152;
    *(uint8_t*)0x7fff001fed39 = t153;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x1805a8c76: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t154;
    *(uint8_t*)0x7fff001fed66 = t155;
    *(uint8_t*)0x7fff001fed65 = t156;
    *(uint8_t*)0x7fff001fed64 = t157;
    *(uint8_t*)0x7fff001fed63 = t158;
    *(uint8_t*)0x7fff001fed62 = t159;
    *(uint8_t*)0x7fff001fed61 = t160;
    *(uint64_t*)0x7fff001fed60 = v2848;

    // 0x1805a8c97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4cd3229e1c6c657;

    // 0x1805a8c9a: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1805a8cab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4cd3229e1c6c658;

    // 0x1805a8cc8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t161;
    *(uint8_t*)0x7fff001fed46 = t162;
    *(uint8_t*)0x7fff001fed45 = t163;
    *(uint8_t*)0x7fff001fed44 = t164;
    *(uint8_t*)0x7fff001fed43 = t165;
    *(uint8_t*)0x7fff001fed42 = t166;
    *(uint8_t*)0x7fff001fed41 = t167;
    *(uint64_t*)0x7fff001fed40 = v2912;

    // 0x1805a8cd7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v2925;

    // 0x1805a8cee: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t168;
    *(uint8_t*)0x7fff001fee0e = t169;
    *(uint8_t*)0x7fff001fee0d = t170;
    *(uint8_t*)0x7fff001fee0c = t171;
    *(uint8_t*)0x7fff001fee0b = t172;
    *(uint8_t*)0x7fff001fee0a = t173;
    *(uint8_t*)0x7fff001fee09 = t174;
    *(uint64_t*)0x7fff001fee08 = v2940;

    // 0x1805a8cfa: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2953;

    // 0x1805a8d06: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
    *(uint64_t*)0x7fff001fee20 = v2966;

    // 0x1805a8d2c: cmp rdx, r9
    *(bytes<0>*)<sym> = v2994;

    // 0x1805a8d4a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xc932b8993e69f64d;

    // 0x1805a8d4d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1805a8d5d: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xc932b8993e69f64e;

    // 0x1805a8d75: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805a8d8f: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805a8e05: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v3275;

    // 0x1805a8e4e: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7 = 0xe9;
    *(uint8_t*)0x6 = 0x5a;
    *(uint8_t*)0x5 = 0xe4;
    *(uint8_t*)0x4 = 0x3e;
    *(uint8_t*)0x3 = 0x64;
    *(uint8_t*)0x2 = 0x41;
    *(uint8_t*)0x1 = 0xb6;
    *(uint64_t*)0x0 = v3364;

    // 0x1805a8eb6: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t182;
    *(uint8_t*)0x7fff001fed8e = t183;
    *(uint8_t*)0x7fff001fed8d = t184;
    *(uint8_t*)0x7fff001fed8c = t185;
    *(uint8_t*)0x7fff001fed8b = t186;
    *(uint8_t*)0x7fff001fed8a = t187;
    *(uint8_t*)0x7fff001fed89 = t188;
    *(uint64_t*)0x7fff001fed88 = v2938;

    // 0x1805a8ec0: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t189;
    *(uint8_t*)0x7fff001fed56 = t190;
    *(uint8_t*)0x7fff001fed55 = t191;
    *(uint8_t*)0x7fff001fed54 = t192;
    *(uint8_t*)0x7fff001fed53 = t193;
    *(uint8_t*)0x7fff001fed52 = t194;
    *(uint8_t*)0x7fff001fed51 = t195;
    *(uint64_t*)0x7fff001fed50 = v3502;

    // 0x1805a8ee4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x91;
    *(uint8_t*)0x7fff001fed92 = 0x85;
    *(uint8_t*)0x7fff001fed91 = 0x69;
    *(uint64_t*)0x7fff001fed90 = v3541;

    // 0x1805a8ef9: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x18031fc2f = 0x0;
    *(uint8_t*)0x18031fc2e = 0x0;
    *(uint8_t*)0x18031fc2d = 0x0;
    *(uint8_t*)0x18031fc2c = 0x0;
    *(uint8_t*)0x18031fc2b = 0x91;
    *(uint8_t*)0x18031fc2a = 0x85;
    *(uint8_t*)0x18031fc29 = 0x69;
    *(uint64_t*)0x18031fc28 = v3576;

    // 0x1805a8f17: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x56193cb8356aed08;

    // 0x1805a8f9d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0xe7;
    *(uint8_t*)0x7fff001fed75 = 0x84;
    *(uint8_t*)0x7fff001fed74 = 0xc8;
    *(uint8_t*)0x7fff001fed73 = 0xe6;
    *(uint8_t*)0x7fff001fed72 = 0x63;
    *(uint8_t*)0x7fff001fed71 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v3758;

    // 0x1805a8fb1: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x8b;
    *(uint8_t*)0x7fff001fed6a = 0xd3;
    *(uint8_t*)0x7fff001fed69 = 0x6f;
    *(uint64_t*)0x7fff001fed68 = v3778;

    // 0x1805a8fd6: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t196;
    *(uint8_t*)0x7fff001fed7e = t197;
    *(uint8_t*)0x7fff001fed7d = t198;
    *(uint8_t*)0x7fff001fed7c = t199;
    *(uint8_t*)0x7fff001fed7b = t200;
    *(uint8_t*)0x7fff001fed7a = t201;
    *(uint8_t*)0x7fff001fed79 = t202;
    *(uint64_t*)0x7fff001fed78 = v3822;

    // 0x1805a8ffa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3084;

    // 0x1805a900b: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x18031fc37 = 0x0;
    *(uint8_t*)0x18031fc36 = 0x0;
    *(uint8_t*)0x18031fc35 = 0x0;
    *(uint8_t*)0x18031fc34 = 0x0;
    *(uint8_t*)0x18031fc33 = 0x8b;
    *(uint8_t*)0x18031fc32 = 0xd3;
    *(uint8_t*)0x18031fc31 = 0x6f;
    *(uint64_t*)0x18031fc30 = v3892;

    // 0x1805a9046: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v3251;

    // 0x1805a90ba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4094;

    // 0x1805a90c5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t203;
    *(uint8_t*)0x7fff001fee16 = t204;
    *(uint8_t*)0x7fff001fee15 = t205;
    *(uint8_t*)0x7fff001fee14 = t206;
    *(uint8_t*)0x7fff001fee13 = t207;
    *(uint8_t*)0x7fff001fee12 = t208;
    *(uint8_t*)0x7fff001fee11 = t209;
    *(uint64_t*)0x7fff001fee10 = v4111;

    // 0x1805a91b3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4388;

    // 0x1805a91ba: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xbe;
    *(uint8_t*)0x7fff001fedde = 0x98;
    *(uint8_t*)0x7fff001feddd = 0xe8;
    *(uint8_t*)0x7fff001feddc = 0xec;
    *(uint8_t*)0x7fff001feddb = 0x39;
    *(uint8_t*)0x7fff001fedda = 0xb8;
    *(uint8_t*)0x7fff001fedd9 = 0x66;
    *(uint64_t*)0x7fff001fedd8 = v4403;

    // 0x1805a920f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x532cc0cbee263011;

    // 0x1805a9246: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4568;

    // 0x1805a92d3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xba;

    // 0x1805a92dc: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4752;

    // 0x1805a930a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4530;

    // 0x1805a9342: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x57ba44892f9408b2;

    // 0x1805a937b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4934;

    // 0x1805a9464: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5216;

    // 0x1805a94b1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x39a582693d816c8a;

    // 0x1805a94c2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5325;

    // 0x1805a9501: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xcf;
    *(uint8_t*)0x7fff001fedc6 = 0x23;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0x56;
    *(uint8_t*)0x7fff001fedc2 = 0xda;
    *(uint8_t*)0x7fff001fedc1 = 0x74;
    *(uint64_t*)0x7fff001fedc0 = v5233;

    // 0x1805a9591: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1805a95df: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5673;

    // 0x1805a962b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd0bbbe58e689b88e;

    // 0x1805a96ab: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x64;
    *(uint8_t*)0x7fff001fee16 = 0x43;
    *(uint8_t*)0x7fff001fee15 = 0xa1;
    *(uint8_t*)0x7fff001fee14 = 0xf1;
    *(uint8_t*)0x7fff001fee13 = 0xd8;
    *(uint8_t*)0x7fff001fee12 = 0x4f;
    *(uint8_t*)0x7fff001fee11 = 0x4c;
    *(uint64_t*)0x7fff001fee10 = v5928;

    // 0x1805a96f6: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5831;

    // 0x1805a9705: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0x43;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0xd8;
    *(uint8_t*)0x7fff001fee42 = 0x4f;
    *(uint8_t*)0x7fff001fee41 = 0x4c;
    *(uint64_t*)0x7fff001fee40 = v5936;

    // 0x1805a9708: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t210;
    *(uint8_t*)0x7fff001fee7e = t211;
    *(uint8_t*)0x7fff001fee7d = t212;
    *(uint8_t*)0x7fff001fee7c = t213;
    *(uint8_t*)0x7fff001fee7b = t214;
    *(uint8_t*)0x7fff001fee7a = t215;
    *(uint8_t*)0x7fff001fee79 = t216;
    *(uint64_t*)0x7fff001fee78 = v6068;

    // 0x1805a9731: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t217;
    *(uint8_t*)0x7fff001feebe = t218;
    *(uint8_t*)0x7fff001feebd = t219;
    *(uint8_t*)0x7fff001feebc = t220;
    *(uint8_t*)0x7fff001feebb = t221;
    *(uint8_t*)0x7fff001feeba = t222;
    *(uint8_t*)0x7fff001feeb9 = t223;
    *(uint64_t*)0x7fff001feeb8 = v6143;

    // 0x1805a9777: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x67;
    *(uint8_t*)0x7fff001fee06 = 0x53;
    *(uint8_t*)0x7fff001fee05 = 0xa2;
    *(uint8_t*)0x7fff001fee04 = 0x49;
    *(uint8_t*)0x7fff001fee03 = 0xa6;
    *(uint8_t*)0x7fff001fee02 = 0xf9;
    *(uint8_t*)0x7fff001fee01 = 0x24;
    *(uint64_t*)0x7fff001fee00 = v6206;

    // 0x1805a9799: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6241;

    // 0x1805a97cc: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
    *(uint64_t*)0x7fff001fee20 = v6307;

    // 0x1805a9874: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x91;
    *(uint8_t*)0x7fff001feec2 = 0x85;
    *(uint8_t*)0x7fff001feec1 = 0x69;
    *(uint64_t*)0x7fff001feec0 = v6515;

    // 0x1805a989f: mov qword ptr [r15 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t231;
    *(uint8_t*)0x7fff001fef0e = t232;
    *(uint8_t*)0x7fff001fef0d = t233;
    *(uint8_t*)0x7fff001fef0c = t234;
    *(uint8_t*)0x7fff001fef0b = t235;
    *(uint8_t*)0x7fff001fef0a = t236;
    *(uint8_t*)0x7fff001fef09 = t237;
    *(uint64_t*)0x7fff001fef08 = v6602;

    // 0x1805a98fa: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x8b;
    *(uint8_t*)0x7fff001fefb2 = 0xd3;
    *(uint8_t*)0x7fff001fefb1 = 0x6f;
    *(uint64_t*)0x7fff001fefb0 = v6715;

    // 0x1805a9919: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0x25;
    *(uint8_t*)0x7fff001fefdd = 0x13;
    *(uint8_t*)0x7fff001fefdc = 0xa6;
    *(uint8_t*)0x7fff001fefdb = 0x5e;
    *(uint8_t*)0x7fff001fefda = 0x8c;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6754;

    // 0x1803a3846: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1803a384b;

    // 0x1803a3853: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1803a3858;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t238;
    *(uint8_t*)0x7fff001feff6 = t239;
    *(uint8_t*)0x7fff001feff5 = t240;
    *(uint8_t*)0x7fff001feff4 = t241;
    *(uint8_t*)0x7fff001feff3 = t242;
    *(uint8_t*)0x7fff001feff2 = t243;
    *(uint8_t*)0x7fff001feff1 = t244;
    *(uint64_t*)0x7fff001feff0 = v6967;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t245;
    *(uint8_t*)0x7fff001fefee = t246;
    *(uint8_t*)0x7fff001fefed = t247;
    *(uint8_t*)0x7fff001fefec = t248;
    *(uint8_t*)0x7fff001fefeb = t249;
    *(uint8_t*)0x7fff001fefea = t250;
    *(uint8_t*)0x7fff001fefe9 = t251;
    *(uint64_t*)0x7fff001fefe8 = v6925;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t252;
    *(uint8_t*)0x7fff001fefe6 = t253;
    *(uint8_t*)0x7fff001fefe5 = t254;
    *(uint8_t*)0x7fff001fefe4 = t255;
    *(uint8_t*)0x7fff001fefe3 = t256;
    *(uint8_t*)0x7fff001fefe2 = t257;
    *(uint8_t*)0x7fff001fefe1 = t258;
    *(uint64_t*)0x7fff001fefe0 = v6959;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6953;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t259;
```
