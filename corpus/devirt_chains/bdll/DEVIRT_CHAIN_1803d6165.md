# Devirtualized pseudocode — chain bdll_1803d6165

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6165` |
| seed | `0xfe85c9ed52db7921` |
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
| constant-only writes before fold | 1168 |
| constant-only writes after fold  | 1168 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xc921406c5e013e0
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
    t6 = (v3572 + v3541)
    t7 = (v3815 + v2938)
    t8 = (v3841 - v3809)
    t9 = (v3857 + v3849)
   t10 = (v3875 + v3867)
   t11 = (v4034 - v3953)
   t12 = (v4046 + v4036)
   t13 = (v4061 + v4053)
   t14 = (v4079 + v4036)
   t15 = (v3953 + v4107)
   t16 = (v4086 - v4107)
   t17 = (v4138 + v4130)
   t18 = -(v5949)
   t19 = (v5967 - v5949)
   t20 = (v5949 + v5963)
   t21 = (v5969 - v5963)
   t22 = (v5951 - v5963)
   t23 = (v6009 + v6033)
   t24 = (v6025 - v6033)
   t25 = (v6120 - v6122)
   t26 = (v6267 - v6265)
   t27 = (v6277 + v6265)
   t28 = (v5708 - v6281)
   t29 = (v6361 - v6281)
   t30 = (v6363 - v6328)
   t31 = (v6427 - v6186)
   t32 = (v6443 - v6186)
   t33 = (v6461 + v6453)
   t34 = (v6471 + v6489)
   t35 = (v6479 - v6489)
   t36 = (v6536 - v6328)
   t37 = (v6328 + v6281)
   t38 = (v6562 - v6578)
   t39 = (v6570 + v6578)
   t40 = (v6643 - v6621)
   t41 = (v6665 + v6657)
   t42 = (v6675 - v6691)
   t43 = (v6683 + v6691)
   t44 = (v7045 * v7043)
   t45 = (v7051 >> 0x20)
   t46 = (v7060 >> 0x3c)
   t47 = (v7053 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
   t48 = (v7069 ^ v7047)
   t49 = (v7076 * v7043)
   t50 = (v7083 ^ v7041)
   t51 = (v7094 * v7087)
   t52 = (v7100 ^ v7096)
   t53 = (v7087 * v7117)
   t54 = (v7123 ^ v7119)
   t55 = (v7142 * v7039)
   t56 = extract<127:64>((zext<?>(v7142) * zext<?>(v7039)))
   t57 = extract<63:0>(bvudiv(concat(v7145, v7144), zext<?>(v6931)))
   t58 = extract<63:0>(bvurem(concat(v7145, v7144), zext<?>(v6931)))
   t59 = extract<63:56>(v2059)
   t60 = extract<55:48>(v2059)
   t61 = extract<47:40>(v2059)
   t62 = extract<39:32>(v2059)
   t63 = extract<31:24>(v2059)
   t64 = extract<23:16>(v2059)
   t65 = extract<15:8>(v2059)
   t66 = extract<63:56>(v2050)
   t67 = extract<55:48>(v2050)
   t68 = extract<47:40>(v2050)
   t69 = extract<39:32>(v2050)
   t70 = extract<31:24>(v2050)
   t71 = extract<23:16>(v2050)
   t72 = extract<15:8>(v2050)
   t73 = extract<63:56>(v2056)
   t74 = extract<55:48>(v2056)
   t75 = extract<47:40>(v2056)
   t76 = extract<39:32>(v2056)
   t77 = extract<31:24>(v2056)
   t78 = extract<23:16>(v2056)
   t79 = extract<15:8>(v2056)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2049)
   t88 = extract<55:48>(v2049)
   t89 = extract<47:40>(v2049)
   t90 = extract<39:32>(v2049)
   t91 = extract<31:24>(v2049)
   t92 = extract<23:16>(v2049)
   t93 = extract<15:8>(v2049)
   t94 = extract<63:56>(v2055)
   t95 = extract<55:48>(v2055)
   t96 = extract<47:40>(v2055)
   t97 = extract<39:32>(v2055)
   t98 = extract<31:24>(v2055)
   t99 = extract<23:16>(v2055)
  t100 = extract<15:8>(v2055)
  t101 = extract<63:56>(v2054)
  t102 = extract<55:48>(v2054)
  t103 = extract<47:40>(v2054)
  t104 = extract<39:32>(v2054)
  t105 = extract<31:24>(v2054)
  t106 = extract<23:16>(v2054)
  t107 = extract<15:8>(v2054)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2247)
  t116 = extract<55:48>(v2247)
  t117 = extract<47:40>(v2247)
  t118 = extract<39:32>(v2247)
  t119 = extract<31:24>(v2247)
  t120 = extract<23:16>(v2247)
  t121 = extract<15:8>(v2247)
  t122 = extract<63:56>(v2058)
  t123 = extract<55:48>(v2058)
  t124 = extract<47:40>(v2058)
  t125 = extract<39:32>(v2058)
  t126 = extract<31:24>(v2058)
  t127 = extract<23:16>(v2058)
  t128 = extract<15:8>(v2058)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2805)
  t144 = extract<55:48>(v2805)
  t145 = extract<47:40>(v2805)
  t146 = extract<39:32>(v2805)
  t147 = extract<31:24>(v2805)
  t148 = extract<23:16>(v2805)
  t149 = extract<15:8>(v2805)
  t150 = extract<63:56>(v2820)
  t151 = extract<55:48>(v2820)
  t152 = extract<47:40>(v2820)
  t153 = extract<39:32>(v2820)
  t154 = extract<31:24>(v2820)
  t155 = extract<23:16>(v2820)
  t156 = extract<15:8>(v2820)
  t157 = extract<63:56>(v2833)
  t158 = extract<55:48>(v2833)
  t159 = extract<47:40>(v2833)
  t160 = extract<39:32>(v2833)
  t161 = extract<31:24>(v2833)
  t162 = extract<23:16>(v2833)
  t163 = extract<15:8>(v2833)
  t164 = extract<63:56>(v2848)
  t165 = extract<55:48>(v2848)
  t166 = extract<47:40>(v2848)
  t167 = extract<39:32>(v2848)
  t168 = extract<31:24>(v2848)
  t169 = extract<23:16>(v2848)
  t170 = extract<15:8>(v2848)
  t171 = extract<63:56>(v2912)
  t172 = extract<55:48>(v2912)
  t173 = extract<47:40>(v2912)
  t174 = extract<39:32>(v2912)
  t175 = extract<31:24>(v2912)
  t176 = extract<23:16>(v2912)
  t177 = extract<15:8>(v2912)
  t178 = extract<63:56>(v2940)
  t179 = extract<55:48>(v2940)
  t180 = extract<47:40>(v2940)
  t181 = extract<39:32>(v2940)
  t182 = extract<31:24>(v2940)
  t183 = extract<23:16>(v2940)
  t184 = extract<15:8>(v2940)
  t185 = extract<63:56>(v2966)
  t186 = extract<55:48>(v2966)
  t187 = extract<47:40>(v2966)
  t188 = extract<39:32>(v2966)
  t189 = extract<31:24>(v2966)
  t190 = extract<23:16>(v2966)
  t191 = extract<15:8>(v2966)
  t192 = extract<63:56>(v2938)
  t193 = extract<55:48>(v2938)
  t194 = extract<47:40>(v2938)
  t195 = extract<39:32>(v2938)
  t196 = extract<31:24>(v2938)
  t197 = extract<23:16>(v2938)
  t198 = extract<15:8>(v2938)
  t199 = extract<63:56>(v3502)
  t200 = extract<55:48>(v3502)
  t201 = extract<47:40>(v3502)
  t202 = extract<39:32>(v3502)
  t203 = extract<31:24>(v3502)
  t204 = extract<23:16>(v3502)
  t205 = extract<15:8>(v3502)
  t206 = extract<63:56>(v3576)
  t207 = extract<55:48>(v3576)
  t208 = extract<47:40>(v3576)
  t209 = extract<39:32>(v3576)
  t210 = extract<31:24>(v3576)
  t211 = extract<23:16>(v3576)
  t212 = extract<15:8>(v3576)
  t213 = extract<63:56>(v3822)
  t214 = extract<55:48>(v3822)
  t215 = extract<47:40>(v3822)
  t216 = extract<39:32>(v3822)
  t217 = extract<31:24>(v3822)
  t218 = extract<23:16>(v3822)
  t219 = extract<15:8>(v3822)
  t220 = extract<63:56>(v3892)
  t221 = extract<55:48>(v3892)
  t222 = extract<47:40>(v3892)
  t223 = extract<39:32>(v3892)
  t224 = extract<31:24>(v3892)
  t225 = extract<23:16>(v3892)
  t226 = extract<15:8>(v3892)
  t227 = extract<63:56>(v4111)
  t228 = extract<55:48>(v4111)
  t229 = extract<47:40>(v4111)
  t230 = extract<39:32>(v4111)
  t231 = extract<31:24>(v4111)
  t232 = extract<23:16>(v4111)
  t233 = extract<15:8>(v4111)
  t234 = extract<63:56>(v4388)
  t235 = extract<55:48>(v4388)
  t236 = extract<47:40>(v4388)
  t237 = extract<39:32>(v4388)
  t238 = extract<31:24>(v4388)
  t239 = extract<23:16>(v4388)
  t240 = extract<15:8>(v4388)
  t241 = extract<63:56>(v6068)
  t242 = extract<55:48>(v6068)
  t243 = extract<47:40>(v6068)
  t244 = extract<39:32>(v6068)
  t245 = extract<31:24>(v6068)
  t246 = extract<23:16>(v6068)
  t247 = extract<15:8>(v6068)
  t248 = extract<63:56>(v6143)
  t249 = extract<55:48>(v6143)
  t250 = extract<47:40>(v6143)
  t251 = extract<39:32>(v6143)
  t252 = extract<31:24>(v6143)
  t253 = extract<23:16>(v6143)
  t254 = extract<15:8>(v6143)
  t255 = extract<63:56>(v6307)
  t256 = extract<55:48>(v6307)
  t257 = extract<47:40>(v6307)
  t258 = extract<39:32>(v6307)
  t259 = extract<31:24>(v6307)
  t260 = extract<23:16>(v6307)
  t261 = extract<15:8>(v6307)
  t262 = extract<63:56>(v6515)
  t263 = extract<55:48>(v6515)
  t264 = extract<47:40>(v6515)
  t265 = extract<39:32>(v6515)
  t266 = extract<31:24>(v6515)
  t267 = extract<23:16>(v6515)
  t268 = extract<15:8>(v6515)
  t269 = extract<63:56>(v6602)
  t270 = extract<55:48>(v6602)
  t271 = extract<47:40>(v6602)
  t272 = extract<39:32>(v6602)
  t273 = extract<31:24>(v6602)
  t274 = extract<23:16>(v6602)
  t275 = extract<15:8>(v6602)
  t276 = extract<63:56>(v6715)
  t277 = extract<55:48>(v6715)
  t278 = extract<47:40>(v6715)
  t279 = extract<39:32>(v6715)
  t280 = extract<31:24>(v6715)
  t281 = extract<23:16>(v6715)
  t282 = extract<15:8>(v6715)
  t283 = extract<63:56>(v6967)
  t284 = extract<55:48>(v6967)
  t285 = extract<47:40>(v6967)
  t286 = extract<39:32>(v6967)
  t287 = extract<31:24>(v6967)
  t288 = extract<23:16>(v6967)
  t289 = extract<15:8>(v6967)
  t290 = extract<63:56>(v6925)
  t291 = extract<55:48>(v6925)
  t292 = extract<47:40>(v6925)
  t293 = extract<39:32>(v6925)
  t294 = extract<31:24>(v6925)
  t295 = extract<23:16>(v6925)
  t296 = extract<15:8>(v6925)
  t297 = extract<63:56>(v6959)
  t298 = extract<55:48>(v6959)
  t299 = extract<47:40>(v6959)
  t300 = extract<39:32>(v6959)
  t301 = extract<31:24>(v6959)
  t302 = extract<23:16>(v6959)
  t303 = extract<15:8>(v6959)
  t304 = (v6953 & v7102)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801501dd: mov rax, qword ptr [r12]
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

    // 0x1805a8df4: imul r10, rcx
    r10 = v3243;

    // 0x1805a8e40: imul rdi, rcx
    rdi = v3342;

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

    // 0x1805a8eee: imul rdx, rcx
    rdx = v3465;

    // 0x1805a8ef2: imul r9, rcx
    r9 = v3531;

    // 0x1805a8ef6: add r9, rdi
    r9 = t6;

    // 0x1805a8f3b: imul rdx, r8
    rdx = v3642;

    // 0x1805a8f5f: imul rdi, r13
    rdi = v3681;

    // 0x1805a8f89: imul r9, rcx
    r9 = v3720;

    // 0x1805a8fb8: mov rsi, rdi
    rsi = v3778;

    // 0x1805a8fbb: mov r14, qword ptr [rbp - 0x60]
    r14 = v2953;

    // 0x1805a8fbf: sub rsi, r14
    rsi = v3797;

    // 0x1805a8fc2: imul rsi, r13
    rsi = v3801;

    // 0x1805a8fd3: add rdi, r15
    rdi = t7;

    // 0x1805a8fdd: sub rdi, r14
    rdi = v3822;

    // 0x1805a8fe0: sub rdi, rsi
    rdi = t8;

    // 0x1805a8fed: add r9, rdi
    r9 = t9;

    // 0x1805a8ff0: add rsi, r14
    rsi = v3809;

    // 0x1805a8ff3: imul r9, rcx
    r9 = v3859;

    // 0x1805a8ff7: mov r15, rcx
    r15 = v3084;

    // 0x1805a8ffe: add r9, rsi
    r9 = t10;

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
    rcx = t11;

    // 0x1805a908f: add rdx, rcx
    rdx = t12;

    // 0x1805a909c: add rsi, rdx
    rsi = t13;

    // 0x1805a909f: mov rdx, r13
    rdx = v2896;

    // 0x1805a90a2: imul rdx, rcx
    rdx = v4036;

    // 0x1805a90b3: add rdi, rcx
    rdi = t14;

    // 0x1805a90b6: mov rcx, qword ptr [rdx + rax]
    rcx = v3364;

    // 0x1805a90be: imul rsi, r13
    rsi = v4063;

    // 0x1805a90c2: add rax, rsi
    rax = t15;

    // 0x1805a90c9: sub rdi, rsi
    rdi = t16;

    // 0x1805a90d6: add rax, rdi
    rax = t17;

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

    // 0x1805a91af: imul rax, r15
    rax = v4140;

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

    // 0x1805a9427: shr r9, cl
    r9 = v5147;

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

    // 0x1805a95e3: imul rsi, rbx
    rsi = v5665;

    // 0x1805a95f9: mov r8, r15
    r8 = v5000;

    // 0x1805a9603: mov rcx, r15
    rcx = v5717;

    // 0x1805a960a: mov r12, r15
    r12 = v5717;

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

    // 0x1805a96a5: add rcx, rax
    rcx = v5916;

    // 0x1805a96a8: mov rdi, rcx
    rdi = v5928;

    // 0x1805a96af: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2848;

    // 0x1805a96b6: sub r13, rcx
    r13 = t18;

    // 0x1805a96b9: mov rax, r13
    rax = v5951;

    // 0x1805a96bc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5216;

    // 0x1805a96c0: imul rax, rsi
    rax = v5959;

    // 0x1805a96c4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2805;

    // 0x1805a96cb: sub rdx, rcx
    rdx = t19;

    // 0x1805a96ce: add rcx, rax
    rcx = t20;

    // 0x1805a96d1: sub rdx, rax
    rdx = t21;

    // 0x1805a96d4: sub r13, rax
    r13 = t22;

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

    // 0x1805a96eb: imul r13, qword ptr [rbp - 0x48]
    r13 = v6017;

    // 0x1805a96f0: add rcx, r13
    rcx = t23;

    // 0x1805a96f3: sub rdx, r13
    rdx = t24;

    // 0x1805a96fe: add rdx, rcx
    rdx = v6037;

    // 0x1805a9701: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x1805a971c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x1805a9720: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2940;

    // 0x1805a9724: sub rcx, rdx
    rcx = t25;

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
    rcx = t26;

    // 0x1805a97b1: imul rbx, rcx
    rbx = v6269;

    // 0x1805a97b5: add rbx, rax
    rbx = t27;

    // 0x1805a97c9: sub r8, rbx
    r8 = t28;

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
    rcx = t29;

    // 0x1805a97f9: sub rcx, r13
    rcx = t30;

    // 0x1805a97fc: mov rsi, rcx
    rsi = v6371;

    // 0x1805a980b: or r10, r14
    r10 = v6001;

    // 0x1805a9826: mov rax, qword ptr [rbp - 0xf8]
    rax = v2833;

    // 0x1805a982d: mov rdi, r15
    rdi = v6186;

    // 0x1805a9830: sub rax, r15
    rax = t31;

    // 0x1805a9837: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3502;

    // 0x1805a983e: sub r8, r15
    r8 = t32;

    // 0x1805a9841: sub r8, r14
    r8 = v6445;

    // 0x1805a984e: add r15, r8
    r15 = t33;

    // 0x1805a9851: add rdi, r14
    rdi = v6429;

    // 0x1805a9854: sub rax, r14
    rax = v6431;

    // 0x1805a9857: mov r8, qword ptr [rbp - 0x48]
    r8 = v5673;

    // 0x1805a985b: imul r15, r8
    r15 = v6463;

    // 0x1805a985f: add rdi, r15
    rdi = t34;

    // 0x1805a9862: sub rax, r15
    rax = t35;

    // 0x1805a9865: mov r14, qword ptr [rbp - 0x18]
    r14 = v5831;

    // 0x1805a986d: add rax, rdi
    rax = v6493;

    // 0x1805a9870: mov r15, qword ptr [rbp - 0x40]
    r15 = v2673;

    // 0x1805a987b: mov rax, qword ptr [rbp - 0x10]
    rax = v6307;

    // 0x1805a987f: sub rax, r13
    rax = t36;

    // 0x1805a9882: add r13, rbx
    r13 = t37;

    // 0x1805a9885: sub rax, rsi
    rax = v6538;

    // 0x1805a9888: sub rcx, rsi
    rcx = v6371;

    // 0x1805a988b: add r13, rsi
    r13 = v6546;

    // 0x1805a988e: imul rax, r8
    rax = v6554;

    // 0x1805a9892: sub rcx, rax
    rcx = t38;

    // 0x1805a9895: add r13, rax
    r13 = t39;

    // 0x1805a989c: add r13, rcx
    r13 = v6590;

    // 0x1805a98a6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3758;

    // 0x1805a98ad: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2953;

    // 0x1805a98c1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3822;

    // 0x1805a98c8: sub rsi, rcx
    rsi = t40;

    // 0x1805a98cf: sub rsi, r10
    rsi = v6645;

    // 0x1805a98dc: add rbx, rsi
    rbx = t41;

    // 0x1805a98df: sub rax, r10
    rax = v6635;

    // 0x1805a98e2: add r10, qword ptr [rbp - 0xc8]
    r10 = v3778;

    // 0x1805a98e9: imul rbx, r8
    rbx = v6667;

    // 0x1805a98ed: sub rax, rbx
    rax = t42;

    // 0x1805a98f0: add r10, rbx
    r10 = t43;

    // 0x1805a98f7: add r10, rax
    r10 = v6703;

    // 0x1805a9901: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4403;

    // 0x1805a9916: add rax, r9
    rax = v6746;

    // 0x1805a992f: sub rdx, r11
    rdx = v6405;

    // 0x1805a993f: imul r9, r8
    r9 = v6789;

    // 0x1805a9957: add rax, qword ptr [rbp - 0xb0]
    rax = v3251;

    // 0x1805a9962: add rax, qword ptr [rbp - 0x28]
    rax = v6831;

    // 0x1805a9969: add rax, r11
    rax = v6847;

    // 0x1805a996f: add rax, r10
    rax = v6863;

    // 0x1805a9983: mov r12, r15
    r12 = v6523;

    // 0x1805a998d: pop rbp
    rbp = v2057;

    // 0x1803eca35: mov rsp, r12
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
    rsi = t44;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7047;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t45;

    // 0x18014a193: mov rcx, rsi
    rcx = v7047;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t46;

    // 0x18014a19a: shr rdx, cl
    rdx = t47;

    // 0x18014a19d: xor rdx, rsi
    rdx = t48;

    // 0x18014a1a0: imul rdx, r11
    rdx = t49;

    // 0x18014a1a4: xor rdx, rax
    rdx = t50;

    // 0x18014a1b1: imul rax, rdx
    rax = t51;

    // 0x18014a1bf: xor rcx, rax
    rcx = t52;

    // 0x18014a1d1: imul rdx, rax
    rdx = t53;

    // 0x18014a1df: xor rsi, rdx
    rsi = t54;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7102;

    // 0x18014a1ea: mov rax, r11
    rax = v7132;

    // 0x18014a1ed: mul r10
    rax = t55;
    rdx = t56;

    // 0x18014a1f0: div r8
    rax = t57;
    rdx = t58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t59;
    *(uint8_t*)0x7fff001fee4e = t60;
    *(uint8_t*)0x7fff001fee4d = t61;
    *(uint8_t*)0x7fff001fee4c = t62;
    *(uint8_t*)0x7fff001fee4b = t63;
    *(uint8_t*)0x7fff001fee4a = t64;
    *(uint8_t*)0x7fff001fee49 = t65;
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
    *(uint8_t*)0x7fff001fee7f = t66;
    *(uint8_t*)0x7fff001fee7e = t67;
    *(uint8_t*)0x7fff001fee7d = t68;
    *(uint8_t*)0x7fff001fee7c = t69;
    *(uint8_t*)0x7fff001fee7b = t70;
    *(uint8_t*)0x7fff001fee7a = t71;
    *(uint8_t*)0x7fff001fee79 = t72;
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
    *(uint8_t*)0x7fff001fee27 = t73;
    *(uint8_t*)0x7fff001fee26 = t74;
    *(uint8_t*)0x7fff001fee25 = t75;
    *(uint8_t*)0x7fff001fee24 = t76;
    *(uint8_t*)0x7fff001fee23 = t77;
    *(uint8_t*)0x7fff001fee22 = t78;
    *(uint8_t*)0x7fff001fee21 = t79;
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
    *(uint8_t*)0x7fff001feebf = t80;
    *(uint8_t*)0x7fff001feebe = t81;
    *(uint8_t*)0x7fff001feebd = t82;
    *(uint8_t*)0x7fff001feebc = t83;
    *(uint8_t*)0x7fff001feebb = t84;
    *(uint8_t*)0x7fff001feeba = t85;
    *(uint8_t*)0x7fff001feeb9 = t86;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t87;
    *(uint8_t*)0x7fff001feec6 = t88;
    *(uint8_t*)0x7fff001feec5 = t89;
    *(uint8_t*)0x7fff001feec4 = t90;
    *(uint8_t*)0x7fff001feec3 = t91;
    *(uint8_t*)0x7fff001feec2 = t92;
    *(uint8_t*)0x7fff001feec1 = t93;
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
    *(uint8_t*)0x7fff001feee7 = t94;
    *(uint8_t*)0x7fff001feee6 = t95;
    *(uint8_t*)0x7fff001feee5 = t96;
    *(uint8_t*)0x7fff001feee4 = t97;
    *(uint8_t*)0x7fff001feee3 = t98;
    *(uint8_t*)0x7fff001feee2 = t99;
    *(uint8_t*)0x7fff001feee1 = t100;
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
    *(uint8_t*)0x7fff001feeff = t101;
    *(uint8_t*)0x7fff001feefe = t102;
    *(uint8_t*)0x7fff001feefd = t103;
    *(uint8_t*)0x7fff001feefc = t104;
    *(uint8_t*)0x7fff001feefb = t105;
    *(uint8_t*)0x7fff001feefa = t106;
    *(uint8_t*)0x7fff001feef9 = t107;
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
    *(uint8_t*)0x7fff001fef0f = t108;
    *(uint8_t*)0x7fff001fef0e = t109;
    *(uint8_t*)0x7fff001fef0d = t110;
    *(uint8_t*)0x7fff001fef0c = t111;
    *(uint8_t*)0x7fff001fef0b = t112;
    *(uint8_t*)0x7fff001fef0a = t113;
    *(uint8_t*)0x7fff001fef09 = t114;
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
    *(uint8_t*)0x7fff001fef37 = t115;
    *(uint8_t*)0x7fff001fef36 = t116;
    *(uint8_t*)0x7fff001fef35 = t117;
    *(uint8_t*)0x7fff001fef34 = t118;
    *(uint8_t*)0x7fff001fef33 = t119;
    *(uint8_t*)0x7fff001fef32 = t120;
    *(uint8_t*)0x7fff001fef31 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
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
    *(uint8_t*)0x7fff001fef7f = t129;
    *(uint8_t*)0x7fff001fef7e = t130;
    *(uint8_t*)0x7fff001fef7d = t131;
    *(uint8_t*)0x7fff001fef7c = t132;
    *(uint8_t*)0x7fff001fef7b = t133;
    *(uint8_t*)0x7fff001fef7a = t134;
    *(uint8_t*)0x7fff001fef79 = t135;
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
    *(uint8_t*)0x7fff001fefbf = t136;
    *(uint8_t*)0x7fff001fefbe = t137;
    *(uint8_t*)0x7fff001fefbd = t138;
    *(uint8_t*)0x7fff001fefbc = t139;
    *(uint8_t*)0x7fff001fefbb = t140;
    *(uint8_t*)0x7fff001fefba = t141;
    *(uint8_t*)0x7fff001fefb9 = t142;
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

    // 0x1803d617c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801501ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801501ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805a8c2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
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
    *(uint8_t*)0x7fff001fed5f = t143;
    *(uint8_t*)0x7fff001fed5e = t144;
    *(uint8_t*)0x7fff001fed5d = t145;
    *(uint8_t*)0x7fff001fed5c = t146;
    *(uint8_t*)0x7fff001fed5b = t147;
    *(uint8_t*)0x7fff001fed5a = t148;
    *(uint8_t*)0x7fff001fed59 = t149;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1805a8c53: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t150;
    *(uint8_t*)0x7fff001fee06 = t151;
    *(uint8_t*)0x7fff001fee05 = t152;
    *(uint8_t*)0x7fff001fee04 = t153;
    *(uint8_t*)0x7fff001fee03 = t154;
    *(uint8_t*)0x7fff001fee02 = t155;
    *(uint8_t*)0x7fff001fee01 = t156;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1805a8c5f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t157;
    *(uint8_t*)0x7fff001fed3e = t158;
    *(uint8_t*)0x7fff001fed3d = t159;
    *(uint8_t*)0x7fff001fed3c = t160;
    *(uint8_t*)0x7fff001fed3b = t161;
    *(uint8_t*)0x7fff001fed3a = t162;
    *(uint8_t*)0x7fff001fed39 = t163;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x1805a8c76: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t164;
    *(uint8_t*)0x7fff001fed66 = t165;
    *(uint8_t*)0x7fff001fed65 = t166;
    *(uint8_t*)0x7fff001fed64 = t167;
    *(uint8_t*)0x7fff001fed63 = t168;
    *(uint8_t*)0x7fff001fed62 = t169;
    *(uint8_t*)0x7fff001fed61 = t170;
    *(uint64_t*)0x7fff001fed60 = v2848;

    // 0x1805a8c97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4438dd0a0ce68961;

    // 0x1805a8c9a: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1805a8cab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4438dd0a0ce68962;

    // 0x1805a8cc8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t171;
    *(uint8_t*)0x7fff001fed46 = t172;
    *(uint8_t*)0x7fff001fed45 = t173;
    *(uint8_t*)0x7fff001fed44 = t174;
    *(uint8_t*)0x7fff001fed43 = t175;
    *(uint8_t*)0x7fff001fed42 = t176;
    *(uint8_t*)0x7fff001fed41 = t177;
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
    *(uint8_t*)0x7fff001fee0f = t178;
    *(uint8_t*)0x7fff001fee0e = t179;
    *(uint8_t*)0x7fff001fee0d = t180;
    *(uint8_t*)0x7fff001fee0c = t181;
    *(uint8_t*)0x7fff001fee0b = t182;
    *(uint8_t*)0x7fff001fee0a = t183;
    *(uint8_t*)0x7fff001fee09 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
    *(uint64_t*)0x7fff001fee20 = v2966;

    // 0x1805a8d2c: cmp rdx, r9
    *(bytes<0>*)<sym> = v2994;

    // 0x1805a8d4a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x89e63796989b957;

    // 0x1805a8d4d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805a8d5d: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x89e63796989b958;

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
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3275;

    // 0x1805a8e4e: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7 = 0x6d;
    *(uint8_t*)0x6 = 0x7;
    *(uint8_t*)0x5 = 0xb;
    *(uint8_t*)0x4 = 0x3a;
    *(uint8_t*)0x3 = 0x3c;
    *(uint8_t*)0x2 = 0x9e;
    *(uint8_t*)0x1 = 0x6a;
    *(uint64_t*)0x0 = v3364;

    // 0x1805a8eb6: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t192;
    *(uint8_t*)0x7fff001fed8e = t193;
    *(uint8_t*)0x7fff001fed8d = t194;
    *(uint8_t*)0x7fff001fed8c = t195;
    *(uint8_t*)0x7fff001fed8b = t196;
    *(uint8_t*)0x7fff001fed8a = t197;
    *(uint8_t*)0x7fff001fed89 = t198;
    *(uint64_t*)0x7fff001fed88 = v2938;

    // 0x1805a8ec0: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t199;
    *(uint8_t*)0x7fff001fed56 = t200;
    *(uint8_t*)0x7fff001fed55 = t201;
    *(uint8_t*)0x7fff001fed54 = t202;
    *(uint8_t*)0x7fff001fed53 = t203;
    *(uint8_t*)0x7fff001fed52 = t204;
    *(uint8_t*)0x7fff001fed51 = t205;
    *(uint64_t*)0x7fff001fed50 = v3502;

    // 0x1805a8ee4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x41;
    *(uint8_t*)0x7fff001fed96 = 0x6b;
    *(uint8_t*)0x7fff001fed95 = 0xf4;
    *(uint8_t*)0x7fff001fed94 = 0xe0;
    *(uint8_t*)0x7fff001fed93 = 0x84;
    *(uint8_t*)0x7fff001fed92 = 0xa5;
    *(uint8_t*)0x7fff001fed91 = 0xac;
    *(uint64_t*)0x7fff001fed90 = v3541;

    // 0x1805a8ef9: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x18032092f = t206;
    *(uint8_t*)0x18032092e = t207;
    *(uint8_t*)0x18032092d = t208;
    *(uint8_t*)0x18032092c = t209;
    *(uint8_t*)0x18032092b = t210;
    *(uint8_t*)0x18032092a = t211;
    *(uint8_t*)0x180320929 = t212;
    *(uint64_t*)0x180320928 = v3576;

    // 0x1805a8f17: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9584e798608ab012;

    // 0x1805a8f9d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0x13;
    *(uint8_t*)0x7fff001fed75 = 0xf9;
    *(uint8_t*)0x7fff001fed74 = 0xa8;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0x43;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3758;

    // 0x1805a8fb1: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x40;
    *(uint8_t*)0x7fff001fed6e = 0x2c;
    *(uint8_t*)0x7fff001fed6d = 0x74;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0xb8;
    *(uint8_t*)0x7fff001fed6a = 0xb3;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v3778;

    // 0x1805a8fd6: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t213;
    *(uint8_t*)0x7fff001fed7e = t214;
    *(uint8_t*)0x7fff001fed7d = t215;
    *(uint8_t*)0x7fff001fed7c = t216;
    *(uint8_t*)0x7fff001fed7b = t217;
    *(uint8_t*)0x7fff001fed7a = t218;
    *(uint8_t*)0x7fff001fed79 = t219;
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
    *(uint8_t*)0x180320937 = t220;
    *(uint8_t*)0x180320936 = t221;
    *(uint8_t*)0x180320935 = t222;
    *(uint8_t*)0x180320934 = t223;
    *(uint8_t*)0x180320933 = t224;
    *(uint8_t*)0x180320932 = t225;
    *(uint8_t*)0x180320931 = t226;
    *(uint64_t*)0x180320930 = v3892;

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
    *(uint8_t*)0x7fff001fee17 = t227;
    *(uint8_t*)0x7fff001fee16 = t228;
    *(uint8_t*)0x7fff001fee15 = t229;
    *(uint8_t*)0x7fff001fee14 = t230;
    *(uint8_t*)0x7fff001fee13 = t231;
    *(uint8_t*)0x7fff001fee12 = t232;
    *(uint8_t*)0x7fff001fee11 = t233;
    *(uint64_t*)0x7fff001fee10 = v4111;

    // 0x1805a91b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t234;
    *(uint8_t*)0x7fff001fee1e = t235;
    *(uint8_t*)0x7fff001fee1d = t236;
    *(uint8_t*)0x7fff001fee1c = t237;
    *(uint8_t*)0x7fff001fee1b = t238;
    *(uint8_t*)0x7fff001fee1a = t239;
    *(uint8_t*)0x7fff001fee19 = t240;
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
    *(uint8_t*)0x7fff001fee2f = 0xc4;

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
    *(bytes<0>*)<sym> = 0xef471c6307623475;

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
    *(bytes<0>*)<sym> = 0xa809b09b077bff0d;

    // 0x1805a96ab: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xb8;
    *(uint8_t*)0x7fff001fee16 = 0x47;
    *(uint8_t*)0x7fff001fee15 = 0x6a;
    *(uint8_t*)0x7fff001fee14 = 0x6d;
    *(uint8_t*)0x7fff001fee13 = 0xe5;
    *(uint8_t*)0x7fff001fee12 = 0x9b;
    *(uint8_t*)0x7fff001fee11 = 0xd6;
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
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x47;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x6d;
    *(uint8_t*)0x7fff001fee43 = 0xe5;
    *(uint8_t*)0x7fff001fee42 = 0x9b;
    *(uint8_t*)0x7fff001fee41 = 0xd6;
    *(uint64_t*)0x7fff001fee40 = v5936;

    // 0x1805a9708: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t241;
    *(uint8_t*)0x7fff001fee7e = t242;
    *(uint8_t*)0x7fff001fee7d = t243;
    *(uint8_t*)0x7fff001fee7c = t244;
    *(uint8_t*)0x7fff001fee7b = t245;
    *(uint8_t*)0x7fff001fee7a = t246;
    *(uint8_t*)0x7fff001fee79 = t247;
    *(uint64_t*)0x7fff001fee78 = v6068;

    // 0x1805a9731: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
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
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
    *(uint64_t*)0x7fff001fee20 = v6307;

    // 0x1805a9874: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t262;
    *(uint8_t*)0x7fff001feec6 = t263;
    *(uint8_t*)0x7fff001feec5 = t264;
    *(uint8_t*)0x7fff001feec4 = t265;
    *(uint8_t*)0x7fff001feec3 = t266;
    *(uint8_t*)0x7fff001feec2 = t267;
    *(uint8_t*)0x7fff001feec1 = t268;
    *(uint64_t*)0x7fff001feec0 = v6515;

    // 0x1805a989f: mov qword ptr [r15 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t269;
    *(uint8_t*)0x7fff001fef0e = t270;
    *(uint8_t*)0x7fff001fef0d = t271;
    *(uint8_t*)0x7fff001fef0c = t272;
    *(uint8_t*)0x7fff001fef0b = t273;
    *(uint8_t*)0x7fff001fef0a = t274;
    *(uint8_t*)0x7fff001fef09 = t275;
    *(uint64_t*)0x7fff001fef08 = v6602;

    // 0x1805a98fa: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x1803eca38: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803eca3d;

    // 0x1803eca45: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1803eca4a;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t283;
    *(uint8_t*)0x7fff001feff6 = t284;
    *(uint8_t*)0x7fff001feff5 = t285;
    *(uint8_t*)0x7fff001feff4 = t286;
    *(uint8_t*)0x7fff001feff3 = t287;
    *(uint8_t*)0x7fff001feff2 = t288;
    *(uint8_t*)0x7fff001feff1 = t289;
    *(uint64_t*)0x7fff001feff0 = v6967;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t290;
    *(uint8_t*)0x7fff001fefee = t291;
    *(uint8_t*)0x7fff001fefed = t292;
    *(uint8_t*)0x7fff001fefec = t293;
    *(uint8_t*)0x7fff001fefeb = t294;
    *(uint8_t*)0x7fff001fefea = t295;
    *(uint8_t*)0x7fff001fefe9 = t296;
    *(uint64_t*)0x7fff001fefe8 = v6925;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t297;
    *(uint8_t*)0x7fff001fefe6 = t298;
    *(uint8_t*)0x7fff001fefe5 = t299;
    *(uint8_t*)0x7fff001fefe4 = t300;
    *(uint8_t*)0x7fff001fefe3 = t301;
    *(uint8_t*)0x7fff001fefe2 = t302;
    *(uint8_t*)0x7fff001fefe1 = t303;
    *(uint64_t*)0x7fff001fefe0 = v6959;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6953;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t304;
```
