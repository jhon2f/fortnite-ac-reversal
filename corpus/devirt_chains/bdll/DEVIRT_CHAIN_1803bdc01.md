# Devirtualized pseudocode — chain bdll_1803bdc01

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bdc01` |
| seed | `0xef975bf0d268a3c8` |
| insns_emulated | `1003` |
| expected_insns | `911` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 1118 |
| stmts after lifting | 2016 |
| constant-only writes before fold | 1319 |
| constant-only writes after fold  | 1319 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd1c037d6beb6c603
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2839)
    t2 = (v3357 + v3338)
    t3 = (v3359 + v3378)
    t4 = (v3436 + v2053)
    t5 = (v3558 + v3595)
    t6 = (v3742 - v3560)
    t7 = (v3556 - v3864)
    t8 = (v4133 + v4106)
    t9 = (v4190 + v4140)
   t10 = (v5649 - v5651)
   t11 = (v5675 - v5667)
   t12 = (v5653 - v5693)
   t13 = (v5677 - v5689)
   t14 = (v5689 + v5685)
   t15 = -(v5759)
   t16 = (v5767 - v5755)
   t17 = (v5791 + v5755)
   t18 = (v5799 + v5814)
   t19 = (v5837 + v3359)
   t20 = (v5956 - v5862)
   t21 = (v5966 - v5902)
   t22 = (v6049 + v6057)
   t23 = (v6111 + v6109)
   t24 = (v6113 - v6143)
   t25 = (v6390 + v6392)
   t26 = (v6394 + v3595)
   t27 = (v6402 - v6428)
   t28 = (v6540 - v6502)
   t29 = (v6586 + v6594)
   t30 = (v6617 - v6619)
   t31 = concat(extract<63:8>(v6662), 0x1)
   t32 = (v6753 * v6615)
   t33 = (v6749 + v6619)
   t34 = (v6755 - v6759)
   t35 = (v6779 - v6759)
   t36 = (v6797 + v6805)
   t37 = (v6828 + v6830)
   t38 = (v6832 + v3338)
   t39 = (v6840 - v6882)
   t40 = (v6994 - v6954)
   t41 = (v7040 + v7050)
   t42 = (v7568 * v7566)
   t43 = (v7574 >> 0x20)
   t44 = (v7583 >> 0x3c)
   t45 = (v7576 >> (zext<64>(extract<7:0>(v7585)) & 0x3f))
   t46 = (v7592 ^ v7570)
   t47 = (v7599 * v7566)
   t48 = (v7606 ^ v7564)
   t49 = (v7617 * v7610)
   t50 = (v7623 ^ v7619)
   t51 = (v7610 * v7640)
   t52 = (v7646 ^ v7642)
   t53 = (v7665 * v7562)
   t54 = extract<127:64>((zext<?>(v7665) * 0xad0c4ac3))
   t55 = extract<63:0>(bvudiv(concat(v7668, v7667), zext<?>(v7454)))
   t56 = extract<63:0>(bvurem(concat(v7668, v7667), zext<?>(v7454)))
   t57 = extract<63:56>(v2059)
   t58 = extract<55:48>(v2059)
   t59 = extract<47:40>(v2059)
   t60 = extract<39:32>(v2059)
   t61 = extract<31:24>(v2059)
   t62 = extract<23:16>(v2059)
   t63 = extract<15:8>(v2059)
   t64 = extract<63:56>(v2050)
   t65 = extract<55:48>(v2050)
   t66 = extract<47:40>(v2050)
   t67 = extract<39:32>(v2050)
   t68 = extract<31:24>(v2050)
   t69 = extract<23:16>(v2050)
   t70 = extract<15:8>(v2050)
   t71 = extract<63:56>(v2056)
   t72 = extract<55:48>(v2056)
   t73 = extract<47:40>(v2056)
   t74 = extract<39:32>(v2056)
   t75 = extract<31:24>(v2056)
   t76 = extract<23:16>(v2056)
   t77 = extract<15:8>(v2056)
   t78 = extract<63:56>(v2048)
   t79 = extract<55:48>(v2048)
   t80 = extract<47:40>(v2048)
   t81 = extract<39:32>(v2048)
   t82 = extract<31:24>(v2048)
   t83 = extract<23:16>(v2048)
   t84 = extract<15:8>(v2048)
   t85 = extract<63:56>(v2049)
   t86 = extract<55:48>(v2049)
   t87 = extract<47:40>(v2049)
   t88 = extract<39:32>(v2049)
   t89 = extract<31:24>(v2049)
   t90 = extract<23:16>(v2049)
   t91 = extract<15:8>(v2049)
   t92 = extract<63:56>(v2055)
   t93 = extract<55:48>(v2055)
   t94 = extract<47:40>(v2055)
   t95 = extract<39:32>(v2055)
   t96 = extract<31:24>(v2055)
   t97 = extract<23:16>(v2055)
   t98 = extract<15:8>(v2055)
   t99 = extract<63:56>(v2054)
  t100 = extract<55:48>(v2054)
  t101 = extract<47:40>(v2054)
  t102 = extract<39:32>(v2054)
  t103 = extract<31:24>(v2054)
  t104 = extract<23:16>(v2054)
  t105 = extract<15:8>(v2054)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2247)
  t114 = extract<55:48>(v2247)
  t115 = extract<47:40>(v2247)
  t116 = extract<39:32>(v2247)
  t117 = extract<31:24>(v2247)
  t118 = extract<23:16>(v2247)
  t119 = extract<15:8>(v2247)
  t120 = extract<63:56>(v2058)
  t121 = extract<55:48>(v2058)
  t122 = extract<47:40>(v2058)
  t123 = extract<39:32>(v2058)
  t124 = extract<31:24>(v2058)
  t125 = extract<23:16>(v2058)
  t126 = extract<15:8>(v2058)
  t127 = extract<63:56>(v2053)
  t128 = extract<55:48>(v2053)
  t129 = extract<47:40>(v2053)
  t130 = extract<39:32>(v2053)
  t131 = extract<31:24>(v2053)
  t132 = extract<23:16>(v2053)
  t133 = extract<15:8>(v2053)
  t134 = extract<63:56>(v2057)
  t135 = extract<55:48>(v2057)
  t136 = extract<47:40>(v2057)
  t137 = extract<39:32>(v2057)
  t138 = extract<31:24>(v2057)
  t139 = extract<23:16>(v2057)
  t140 = extract<15:8>(v2057)
  t141 = extract<63:56>(v2792)
  t142 = extract<55:48>(v2792)
  t143 = extract<47:40>(v2792)
  t144 = extract<39:32>(v2792)
  t145 = extract<31:24>(v2792)
  t146 = extract<23:16>(v2792)
  t147 = extract<15:8>(v2792)
  t148 = extract<63:56>(v3359)
  t149 = extract<55:48>(v3359)
  t150 = extract<47:40>(v3359)
  t151 = extract<39:32>(v3359)
  t152 = extract<31:24>(v3359)
  t153 = extract<23:16>(v3359)
  t154 = extract<15:8>(v3359)
  t155 = extract<63:56>(v3444)
  t156 = extract<55:48>(v3444)
  t157 = extract<47:40>(v3444)
  t158 = extract<39:32>(v3444)
  t159 = extract<31:24>(v3444)
  t160 = extract<23:16>(v3444)
  t161 = extract<15:8>(v3444)
  t162 = extract<63:56>(v3476)
  t163 = extract<55:48>(v3476)
  t164 = extract<47:40>(v3476)
  t165 = extract<39:32>(v3476)
  t166 = extract<31:24>(v3476)
  t167 = extract<23:16>(v3476)
  t168 = extract<15:8>(v3476)
  t169 = extract<63:56>(v3489)
  t170 = extract<55:48>(v3489)
  t171 = extract<47:40>(v3489)
  t172 = extract<39:32>(v3489)
  t173 = extract<31:24>(v3489)
  t174 = extract<23:16>(v3489)
  t175 = extract<15:8>(v3489)
  t176 = extract<63:56>(v3504)
  t177 = extract<55:48>(v3504)
  t178 = extract<47:40>(v3504)
  t179 = extract<39:32>(v3504)
  t180 = extract<31:24>(v3504)
  t181 = extract<23:16>(v3504)
  t182 = extract<15:8>(v3504)
  t183 = extract<63:56>(v3517)
  t184 = extract<55:48>(v3517)
  t185 = extract<47:40>(v3517)
  t186 = extract<39:32>(v3517)
  t187 = extract<31:24>(v3517)
  t188 = extract<23:16>(v3517)
  t189 = extract<15:8>(v3517)
  t190 = extract<63:56>(v3543)
  t191 = extract<55:48>(v3543)
  t192 = extract<47:40>(v3543)
  t193 = extract<39:32>(v3543)
  t194 = extract<31:24>(v3543)
  t195 = extract<23:16>(v3543)
  t196 = extract<15:8>(v3543)
  t197 = extract<63:56>(v3614)
  t198 = extract<55:48>(v3614)
  t199 = extract<47:40>(v3614)
  t200 = extract<39:32>(v3614)
  t201 = extract<31:24>(v3614)
  t202 = extract<23:16>(v3614)
  t203 = extract<15:8>(v3614)
  t204 = extract<63:56>(v4116)
  t205 = extract<55:48>(v4116)
  t206 = extract<47:40>(v4116)
  t207 = extract<39:32>(v4116)
  t208 = extract<31:24>(v4116)
  t209 = extract<23:16>(v4116)
  t210 = extract<15:8>(v4116)
  t211 = extract<63:56>(v6061)
  t212 = extract<55:48>(v6061)
  t213 = extract<47:40>(v6061)
  t214 = extract<39:32>(v6061)
  t215 = extract<31:24>(v6061)
  t216 = extract<23:16>(v6061)
  t217 = extract<15:8>(v6061)
  t218 = extract<63:56>(v5829)
  t219 = extract<55:48>(v5829)
  t220 = extract<47:40>(v5829)
  t221 = extract<39:32>(v5829)
  t222 = extract<31:24>(v5829)
  t223 = extract<23:16>(v5829)
  t224 = extract<15:8>(v5829)
  t225 = extract<63:56>(v6662)
  t226 = extract<55:48>(v6662)
  t227 = extract<47:40>(v6662)
  t228 = extract<39:32>(v6662)
  t229 = extract<31:24>(v6662)
  t230 = extract<23:16>(v6662)
  t231 = extract<15:8>(v6662)
  t232 = extract<63:56>(v6598)
  t233 = extract<55:48>(v6598)
  t234 = extract<47:40>(v6598)
  t235 = extract<39:32>(v6598)
  t236 = extract<31:24>(v6598)
  t237 = extract<23:16>(v6598)
  t238 = extract<15:8>(v6598)
  t239 = extract<63:56>(v6809)
  t240 = extract<55:48>(v6809)
  t241 = extract<47:40>(v6809)
  t242 = extract<39:32>(v6809)
  t243 = extract<31:24>(v6809)
  t244 = extract<23:16>(v6809)
  t245 = extract<15:8>(v6809)
  t246 = extract<63:56>(v7054)
  t247 = extract<55:48>(v7054)
  t248 = extract<47:40>(v7054)
  t249 = extract<39:32>(v7054)
  t250 = extract<31:24>(v7054)
  t251 = extract<23:16>(v7054)
  t252 = extract<15:8>(v7054)
  t253 = extract<63:56>(v7490)
  t254 = extract<55:48>(v7490)
  t255 = extract<47:40>(v7490)
  t256 = extract<39:32>(v7490)
  t257 = extract<31:24>(v7490)
  t258 = extract<23:16>(v7490)
  t259 = extract<15:8>(v7490)
  t260 = extract<63:56>(v7448)
  t261 = extract<55:48>(v7448)
  t262 = extract<47:40>(v7448)
  t263 = extract<39:32>(v7448)
  t264 = extract<31:24>(v7448)
  t265 = extract<23:16>(v7448)
  t266 = extract<15:8>(v7448)
  t267 = extract<63:56>(v7482)
  t268 = extract<55:48>(v7482)
  t269 = extract<47:40>(v7482)
  t270 = extract<39:32>(v7482)
  t271 = extract<31:24>(v7482)
  t272 = extract<23:16>(v7482)
  t273 = extract<15:8>(v7482)
  t274 = (v7476 & v7625)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a6c225: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180775d2d: mov rbp, rsp
    rbp = v2770;

    // 0x180775d37: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180775d46: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180775d4e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180775d73: sub rdx, rax
    rdx = t1;

    // 0x180775d76: imul rdx, rcx
    rdx = v2841;

    // 0x180775d9a: mov r9, r15
    r9 = v2805;

    // 0x180775d9d: xor r9, r8
    r9 = v2883;

    // 0x180775da4: mov rcx, r9
    rcx = v2894;

    // 0x180775dab: mov rsi, r9
    rsi = v2894;

    // 0x180775dbf: mov r11, r15
    r11 = v2805;

    // 0x180775dc2: xor r11, r10
    r11 = v2923;

    // 0x180775dc9: mov rcx, r11
    rcx = v2934;

    // 0x180775dd0: mov rdi, r11
    rdi = v2934;

    // 0x180775df2: mov r10, r15
    r10 = v2805;

    // 0x180775df5: xor r10, r9
    r10 = v2985;

    // 0x180775dfc: mov rcx, r10
    rcx = v2996;

    // 0x180775e03: mov r8, r10
    r8 = v2996;

    // 0x180775e17: mov rbx, r15
    rbx = v2805;

    // 0x180775e1a: xor rbx, r11
    rbx = v3025;

    // 0x180775e21: mov rcx, rbx
    rcx = v3036;

    // 0x180775e28: mov r14, rbx
    r14 = v3036;

    // 0x180775eac: mov r11, rcx
    r11 = v3229;

    // 0x180775ed3: mov rbx, rdi
    rbx = v3268;

    // 0x180775ee2: mov rdi, rcx
    rdi = v3291;

    // 0x180775ee9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180775ef1: mov r8, rax
    r8 = v3311;

    // 0x180775efb: mov rcx, r8
    rcx = v3326;

    // 0x180775efe: mov r10, r8
    r10 = v3326;

    // 0x180775f0b: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x180775f10: add r11, rcx
    r11 = t2;

    // 0x180775f21: lea rcx, [r11 + r14]
    rcx = t3;

    // 0x180775f29: sub rbx, rcx
    rbx = v3276;

    // 0x180775f2c: imul rbx, rdi
    rbx = v3386;

    // 0x180775f30: add rbx, rcx
    rbx = v3394;

    // 0x180775f44: add r14, qword ptr [r12 + 0x138]
    r14 = t4;

    // 0x180775f53: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180775f5e: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180775f6a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180775f76: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180775f7b: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180775f8a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180775fa5: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180775fb4: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180775fbc: mov rbx, qword ptr [r12 + 0x80]
    rbx = v2049;

    // 0x180775ffe: add rbx, r10
    rbx = t5;

    // 0x18077601a: add rdx, rdi
    rdx = v3663;

    // 0x18077603a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2826;

    // 0x18077603e: imul rdx, rbx
    rdx = v3671;

    // 0x180776060: mov rdx, r11
    rdx = v3504;

    // 0x180776063: sub rdx, rax
    rdx = t6;

    // 0x180776066: imul rdx, rbx
    rdx = v3744;

    // 0x18077607b: mov rdi, r9
    rdi = v3502;

    // 0x18077607e: mov r11, r9
    r11 = v3502;

    // 0x18077608b: mov r8, rax
    r8 = v3560;

    // 0x18077609e: imul rdx, rbx
    rdx = v3811;

    // 0x1807760c7: mov rax, r8
    rax = v3799;

    // 0x180776105: mov r14, qword ptr [rbp - 0x10]
    r14 = v2870;

    // 0x180776109: imul rdx, r14
    rdx = v3908;

    // 0x180776141: imul r8, r9
    r8 = v3968;

    // 0x18077616b: imul r10, rbx
    r10 = v4007;

    // 0x180776183: sub rdi, r15
    rdi = v4056;

    // 0x180776193: imul r8, rbx
    r8 = v4073;

    // 0x180776197: add r8, r15
    r8 = v4081;

    // 0x1807761a8: sub rcx, rax
    rcx = t7;

    // 0x1807761ab: mov rax, rbx
    rax = v3706;

    // 0x1807761ae: imul rax, rcx
    rax = v4106;

    // 0x1807761c3: add rdx, rcx
    rdx = t8;

    // 0x1807761d0: mov r8, r15
    r8 = v2805;

    // 0x1807761d3: mov r11, r15
    r11 = v2805;

    // 0x1807761d6: xor r8, rdi
    r8 = v4148;

    // 0x1807761dd: mov rcx, r8
    rcx = v4161;

    // 0x1807761e4: mov r10, r8
    r10 = v4161;

    // 0x1807761f8: add r15, rdx
    r15 = t9;

    // 0x18077621c: mov rsi, r11
    rsi = v4152;

    // 0x18077621f: xor rsi, r8
    rsi = v4228;

    // 0x180776226: mov rcx, rsi
    rcx = v4239;

    // 0x18077622d: mov rdi, rsi
    rdi = v4239;

    // 0x180776248: mov r12, r11
    r12 = v4152;

    // 0x18077624b: xor r12, r10
    r12 = v4275;

    // 0x180776252: mov rcx, r12
    rcx = v4297;

    // 0x180776259: mov rsi, r12
    rsi = v4297;

    // 0x18077627b: mov r10, r11
    r10 = v4152;

    // 0x18077627e: xor r10, r8
    r10 = v4348;

    // 0x180776285: mov rcx, r10
    rcx = v4359;

    // 0x18077628c: mov r12, r10
    r12 = v4359;

    // 0x1807762a3: mov rcx, rax
    rcx = v4390;

    // 0x1807762cb: imul r15, rbx
    r15 = v4192;

    // 0x1807762de: sub r8, rdx
    r8 = v4456;

    // 0x1807762e1: imul r8, qword ptr [rbp - 0x30]
    r8 = v4458;

    // 0x1807762f7: mov r12, r11
    r12 = v4152;

    // 0x1807762fa: xor r12, r10
    r12 = v4479;

    // 0x180776301: mov rcx, r12
    rcx = v4490;

    // 0x180776308: mov r13, r12
    r13 = v4490;

    // 0x180776338: mov rbx, rcx
    rbx = v4571;

    // 0x180776349: mov r12, r11
    r12 = v4152;

    // 0x18077634c: mov r10, r11
    r10 = v4152;

    // 0x18077634f: xor r10, rdi
    r10 = v4577;

    // 0x180776356: mov rcx, r10
    rcx = v4590;

    // 0x18077635d: mov r11, r10
    r11 = v4590;

    // 0x18077637e: add r8, rdx
    r8 = v4466;

    // 0x180776381: mov rax, r11
    rax = v4648;

    // 0x180776398: add r11, r8
    r11 = v4666;

    // 0x1807763a5: mov rax, r12
    rax = v4579;

    // 0x1807763a8: xor rax, rsi
    rax = v4706;

    // 0x1807763af: mov rcx, rax
    rcx = v4717;

    // 0x1807763b6: mov rdx, rax
    rdx = v4717;

    // 0x1807763cd: mov r10, r12
    r10 = v4579;

    // 0x1807763d0: xor r10, r8
    r10 = v4753;

    // 0x1807763d7: mov rcx, r10
    rcx = v4764;

    // 0x1807763de: mov rax, r10
    rax = v4764;

    // 0x1807763e5: shr rax, cl
    rax = v4779;

    // 0x180776400: mov r8, r12
    r8 = v4579;

    // 0x180776403: xor r8, rsi
    r8 = v4815;

    // 0x18077640a: mov rcx, r8
    rcx = v4826;

    // 0x180776411: mov r10, r8
    r10 = v4826;

    // 0x180776418: shr r10, cl
    r10 = v4841;

    // 0x18077643f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x18077645d: imul r10, rsi
    r10 = v4904;

    // 0x180776474: mov r9, r12
    r9 = v4579;

    // 0x180776477: mov rdi, r12
    rdi = v4579;

    // 0x180776481: xor r9, rsi
    r9 = v4945;

    // 0x180776488: mov rcx, r9
    rcx = v4969;

    // 0x18077648f: mov r12, r9
    r12 = v4969;

    // 0x1807764b7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4116;

    // 0x1807764bb: mov rcx, qword ptr [rcx + rsi]
    rcx = v3734;

    // 0x1807764e4: mov rsi, rdi
    rsi = v4949;

    // 0x1807764e7: xor rsi, rdx
    rsi = v5058;

    // 0x1807764ee: mov rcx, rsi
    rcx = v5069;

    // 0x1807764f5: mov rdi, rsi
    rdi = v5069;

    // 0x180776510: mov rax, rdi
    rax = v5109;

    // 0x180776530: mov rax, r8
    rax = v5043;

    // 0x180776533: xor rax, r12
    rax = v5155;

    // 0x18077653a: mov rcx, rax
    rcx = v5166;

    // 0x180776541: mov rdx, rax
    rdx = v5166;

    // 0x180776558: mov rax, r8
    rax = v5043;

    // 0x18077655b: xor rax, r13
    rax = v5202;

    // 0x180776562: mov rcx, rax
    rcx = v5213;

    // 0x180776569: mov rsi, rax
    rsi = v5213;

    // 0x18077658b: mov r12, r8
    r12 = v5043;

    // 0x18077658e: xor r12, rax
    r12 = v5264;

    // 0x180776595: mov rcx, r12
    rcx = v5275;

    // 0x18077659c: mov r13, r12
    r13 = v5275;

    // 0x1807765d1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2826;

    // 0x1807765d8: lea rdx, [r10 + r9]
    rdx = v4925;

    // 0x1807765f4: imul r13, rdi
    r13 = v5367;

    // 0x18077660a: mov rdi, r8
    rdi = v5043;

    // 0x18077660d: xor rdi, r12
    rdi = v5408;

    // 0x180776614: mov rcx, rdi
    rcx = v5419;

    // 0x18077661b: mov r15, rdi
    r15 = v5419;

    // 0x180776622: shr r15, cl
    r15 = v5434;

    // 0x180776656: mov rdi, r8
    rdi = v5043;

    // 0x180776659: xor rdi, rax
    rdi = v5489;

    // 0x180776660: mov rcx, rdi
    rcx = v5500;

    // 0x180776667: mov r15, rdi
    r15 = v5500;

    // 0x180776681: sub r15, r9
    r15 = v5555;

    // 0x1807766b6: add rcx, rax
    rcx = v5607;

    // 0x1807766bd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3489;

    // 0x1807766c4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3543;

    // 0x1807766cb: sub rcx, rdx
    rcx = t10;

    // 0x1807766ce: mov rax, qword ptr [rbp - 0x28]
    rax = v3209;

    // 0x1807766d6: add rdx, rax
    rdx = v5651;

    // 0x1807766d9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3530;

    // 0x1807766dd: sub rsi, rdx
    rsi = t11;

    // 0x1807766e0: mov r9, rdx
    r9 = v5667;

    // 0x1807766e3: mov r11, qword ptr [rbp - 0x30]
    r11 = v3291;

    // 0x1807766e7: imul r11, rsi
    r11 = v5677;

    // 0x1807766eb: add rax, r11
    rax = v5689;

    // 0x1807766ee: sub rcx, rax
    rcx = t12;

    // 0x1807766f1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4619;

    // 0x1807766f9: mov rdx, rcx
    rdx = v5711;

    // 0x1807766fc: sub rsi, r11
    rsi = t13;

    // 0x1807766ff: sub rsi, rcx
    rsi = v5717;

    // 0x180776706: mov rax, r14
    rax = v5051;

    // 0x180776709: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4912;

    // 0x18077670d: or rax, rcx
    rax = v5746;

    // 0x180776710: imul rsi, rax
    rsi = v5725;

    // 0x180776714: add r11, r9
    r11 = t14;

    // 0x180776717: sub r8, r11
    r8 = t15;

    // 0x18077671a: sub r8, rsi
    r8 = t16;

    // 0x18077671d: sub r8, rdx
    r8 = v5775;

    // 0x180776720: add r11, rdx
    r11 = v5759;

    // 0x180776723: add r11, rsi
    r11 = t17;

    // 0x180776726: or r12, qword ptr [rbp - 0x78]
    r12 = v5375;

    // 0x18077672a: imul r8, r12
    r8 = v5783;

    // 0x180776732: add r11, r8
    r11 = t18;

    // 0x180776735: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3417;

    // 0x18077673c: add r8, qword ptr [rbp - 0x40]
    r8 = t19;

    // 0x18077674e: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x180776755: mov r10, qword ptr [rbp - 0x88]
    r10 = v3229;

    // 0x18077675f: mov rbx, r15
    rbx = v5864;

    // 0x180776762: mov r9, qword ptr [rbp - 0x58]
    r9 = v3398;

    // 0x180776769: sub rbx, r8
    rbx = v5876;

    // 0x180776779: imul rbx, rcx
    rbx = v5894;

    // 0x180776787: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3311;

    // 0x180776795: sub rdx, r8
    rdx = v5922;

    // 0x1807767a8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3444;

    // 0x1807767af: sub rcx, r10
    rcx = t20;

    // 0x1807767b2: sub rcx, r8
    rcx = v5958;

    // 0x1807767c9: mov rdx, r9
    rdx = v5874;

    // 0x1807767cf: add rdx, r8
    rdx = v6005;

    // 0x1807767d2: sub rcx, rbx
    rcx = t21;

    // 0x1807767dc: sub rcx, rsi
    rcx = v6021;

    // 0x1807767df: add rdx, rsi
    rdx = v6029;

    // 0x1807767e2: imul rcx, r12
    rcx = v6041;

    // 0x1807767e6: add rdx, rcx
    rdx = t22;

    // 0x1807767fa: mov r8, qword ptr [rbp - 0x100]
    r8 = v3577;

    // 0x18077681b: mov r9, qword ptr [rbp - 0x108]
    r9 = v3614;

    // 0x180776822: add r9, rax
    r9 = t23;

    // 0x180776825: mov rax, qword ptr [rbp - 0x28]
    rax = v3209;

    // 0x18077682d: mov r14, rdx
    r14 = v6101;

    // 0x180776830: sub r14, rax
    r14 = v6127;

    // 0x180776833: mov r10, qword ptr [rbp - 0x30]
    r10 = v3291;

    // 0x180776837: imul r14, r10
    r14 = v6129;

    // 0x18077683b: add r14, rax
    r14 = v6139;

    // 0x18077683e: sub r9, r14
    r9 = t24;

    // 0x180776856: mov rsi, rcx
    rsi = v6172;

    // 0x18077685c: sub rsi, r9
    rsi = v6182;

    // 0x18077686c: imul rsi, qword ptr [rbp - 0x48]
    rsi = v6200;

    // 0x18077687b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3311;

    // 0x180776889: sub rdi, r9
    rdi = v6228;

    // 0x18077689c: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3825;

    // 0x1807768b1: sub r12, r9
    r12 = v6284;

    // 0x1807768b7: sub r12, rax
    r12 = v6300;

    // 0x1807768da: add r14, r9
    r14 = v6344;

    // 0x1807768e0: add r14, rax
    r14 = v6360;

    // 0x1807768e3: mov r12, qword ptr [rbp - 0x38]
    r12 = v5807;

    // 0x1807768e7: imul rdi, r12
    rdi = v6318;

    // 0x1807768ee: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3504;

    // 0x1807768ff: add rdi, rax
    rdi = t25;

    // 0x180776902: add rdi, qword ptr [rbp - 0x120]
    rdi = t26;

    // 0x180776909: mov rax, qword ptr [rbp - 0x28]
    rax = v3209;

    // 0x180776911: sub rdx, rax
    rdx = v6101;

    // 0x180776914: imul rdx, r10
    rdx = v6416;

    // 0x180776918: add rdx, rax
    rdx = v6424;

    // 0x18077691b: sub rdi, rdx
    rdi = t27;

    // 0x18077691e: mov rsi, rdi
    rsi = v6436;

    // 0x180776921: mov r9, rdi
    r9 = v6436;

    // 0x18077692c: sub rcx, rsi
    rcx = v6452;

    // 0x180776950: mov r10, qword ptr [rbp - 0x48]
    r10 = v4912;

    // 0x180776954: imul rcx, r10
    rcx = v6470;

    // 0x180776958: sub rax, rsi
    rax = v6492;

    // 0x18077696e: sub r9, rsi
    r9 = v6446;

    // 0x180776971: add rdx, rsi
    rdx = v6532;

    // 0x180776974: sub r9, rcx
    r9 = t28;

    // 0x18077697a: mov r8, qword ptr [rbp - 0x20]
    r8 = v5051;

    // 0x180776982: sub r9, rdi
    r9 = v6556;

    // 0x180776985: add rdx, rdi
    rdx = v6564;

    // 0x180776988: imul r9, r12
    r9 = v6578;

    // 0x18077698c: add rdx, r9
    rdx = t29;

    // 0x18077698f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4553;

    // 0x18077699d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3476;

    // 0x1807769a4: mov rax, rdi
    rax = v6615;

    // 0x1807769a7: mov r9, qword ptr [rbp - 0x128]
    r9 = v3517;

    // 0x1807769ae: sub rax, r9
    rax = t30;

    // 0x1807769b8: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x1807769bc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5630;

    // 0x1807769c7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6061;

    // 0x1807769dd: setne cl
    rcx = t31;

    // 0x1807769e9: mov r14, qword ptr [rbp - 0x30]
    r14 = v3291;

    // 0x1807769f2: or cl, byte ptr [rbp - 1]
    rcx = t31;

    // 0x1807769fd: imul rcx, rax
    rcx = v6621;

    // 0x180776a0b: imul rax, rdi
    rax = t32;

    // 0x180776a0f: add rcx, r9
    rcx = t33;

    // 0x180776a12: sub rax, rcx
    rax = t34;

    // 0x180776a19: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5030;

    // 0x180776a20: sub rdx, rcx
    rdx = t35;

    // 0x180776a23: sub rdx, rax
    rdx = v6781;

    // 0x180776a26: add rax, rcx
    rax = v6759;

    // 0x180776a29: imul rdx, r12
    rdx = v6789;

    // 0x180776a2d: add rax, rdx
    rax = t36;

    // 0x180776a37: mov r9, qword ptr [rbp - 0x150]
    r9 = v2792;

    // 0x180776a48: add r9, rax
    r9 = t37;

    // 0x180776a4b: add r9, qword ptr [rbp - 0x138]
    r9 = t38;

    // 0x180776a5c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3209;

    // 0x180776a76: mov r11, qword ptr [rbp - 0x148]
    r11 = v3268;

    // 0x180776a7d: sub r11, rcx
    r11 = v6866;

    // 0x180776a80: mov r8, r14
    r8 = v6710;

    // 0x180776a83: imul r11, r14
    r11 = v6868;

    // 0x180776a87: add r11, rcx
    r11 = v6878;

    // 0x180776a8a: sub r9, r11
    r9 = t39;

    // 0x180776a8d: mov rcx, r9
    rcx = v6890;

    // 0x180776a90: mov r14, qword ptr [rbp - 0x10]
    r14 = v4619;

    // 0x180776a9b: sub r15, rcx
    r15 = v6906;

    // 0x180776ac4: imul r15, r10
    r15 = v6924;

    // 0x180776ac8: sub rsi, rcx
    rsi = v6946;

    // 0x180776adf: mov rsi, r9
    rsi = v6890;

    // 0x180776ae2: sub rsi, rcx
    rsi = v6992;

    // 0x180776ae5: add r11, rcx
    r11 = v6984;

    // 0x180776ae8: sub rsi, r15
    rsi = t40;

    // 0x180776aee: mov r9, qword ptr [rbp - 0x20]
    r9 = v5051;

    // 0x180776af6: sub rsi, rdi
    rsi = v7010;

    // 0x180776af9: add r11, rdi
    r11 = v7018;

    // 0x180776afc: mov r13, r12
    r13 = v6376;

    // 0x180776aff: imul rsi, r12
    rsi = v7032;

    // 0x180776b03: add r11, rsi
    r11 = t41;

    // 0x180776b1b: mov r12, qword ptr [rbp - 0x110]
    r12 = v4648;

    // 0x180776b22: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5109;

    // 0x180776b43: add rcx, rdx
    rcx = v7104;

    // 0x180776b46: imul rcx, r8
    rcx = v7106;

    // 0x180776b5e: sub rdx, rsi
    rdx = v7118;

    // 0x180776b6e: imul r8, r10
    r8 = v7150;

    // 0x180776b8a: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4579;

    // 0x180776bb1: add r10, r15
    r10 = v7188;

    // 0x180776bb4: sub rbx, r15
    rbx = v7075;

    // 0x180776bc4: add r9, r14
    r9 = v7224;

    // 0x180776bc7: imul r9, r13
    r9 = v7232;

    // 0x180776bcb: add r9, r10
    r9 = v7240;

    // 0x180776bce: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x180776bed: add r9, r11
    r9 = v7275;

    // 0x180776bf7: mov r12, rbx
    r12 = v7252;

    // 0x180776bfa: sub rdx, rdi
    rdx = v7166;

    // 0x180776c0a: imul r9, qword ptr [rbp - 0x78]
    r9 = v7314;

    // 0x180776c27: add rax, qword ptr [rbp - 0x140]
    rax = v3502;

    // 0x180776c31: add rax, rsi
    rax = v7356;

    // 0x180776c37: add rax, rdi
    rax = v7372;

    // 0x180776c3d: add rax, r10
    rax = v7388;

    // 0x180776c58: pop rbp
    rbp = v2057;

    // 0x1803e2a59: mov rsp, r12
    rsp = v7302;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5829;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6662;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6382;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6598;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6809;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7054;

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
    rax = v7244;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7464;

    // 0x18014a178: mov rax, rcx
    rax = v7462;

    // 0x18014a185: mov rsi, rcx
    rsi = v7462;

    // 0x18014a188: imul rsi, r11
    rsi = t42;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7570;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t43;

    // 0x18014a193: mov rcx, rsi
    rcx = v7570;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t44;

    // 0x18014a19a: shr rdx, cl
    rdx = t45;

    // 0x18014a19d: xor rdx, rsi
    rdx = t46;

    // 0x18014a1a0: imul rdx, r11
    rdx = t47;

    // 0x18014a1a4: xor rdx, rax
    rdx = t48;

    // 0x18014a1b1: imul rax, rdx
    rax = t49;

    // 0x18014a1bf: xor rcx, rax
    rcx = t50;

    // 0x18014a1d1: imul rdx, rax
    rdx = t51;

    // 0x18014a1df: xor rsi, rdx
    rsi = t52;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7625;

    // 0x18014a1ea: mov rax, r11
    rax = v7655;

    // 0x18014a1ed: mul r10
    rax = t53;
    rdx = t54;

    // 0x18014a1f0: div r8
    rax = t55;
    rdx = t56;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t57;
    *(uint8_t*)0x7fff001fee4e = t58;
    *(uint8_t*)0x7fff001fee4d = t59;
    *(uint8_t*)0x7fff001fee4c = t60;
    *(uint8_t*)0x7fff001fee4b = t61;
    *(uint8_t*)0x7fff001fee4a = t62;
    *(uint8_t*)0x7fff001fee49 = t63;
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
    *(uint8_t*)0x7fff001fee7f = t64;
    *(uint8_t*)0x7fff001fee7e = t65;
    *(uint8_t*)0x7fff001fee7d = t66;
    *(uint8_t*)0x7fff001fee7c = t67;
    *(uint8_t*)0x7fff001fee7b = t68;
    *(uint8_t*)0x7fff001fee7a = t69;
    *(uint8_t*)0x7fff001fee79 = t70;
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
    *(uint8_t*)0x7fff001fee27 = t71;
    *(uint8_t*)0x7fff001fee26 = t72;
    *(uint8_t*)0x7fff001fee25 = t73;
    *(uint8_t*)0x7fff001fee24 = t74;
    *(uint8_t*)0x7fff001fee23 = t75;
    *(uint8_t*)0x7fff001fee22 = t76;
    *(uint8_t*)0x7fff001fee21 = t77;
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
    *(uint8_t*)0x7fff001feebf = t78;
    *(uint8_t*)0x7fff001feebe = t79;
    *(uint8_t*)0x7fff001feebd = t80;
    *(uint8_t*)0x7fff001feebc = t81;
    *(uint8_t*)0x7fff001feebb = t82;
    *(uint8_t*)0x7fff001feeba = t83;
    *(uint8_t*)0x7fff001feeb9 = t84;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t85;
    *(uint8_t*)0x7fff001feec6 = t86;
    *(uint8_t*)0x7fff001feec5 = t87;
    *(uint8_t*)0x7fff001feec4 = t88;
    *(uint8_t*)0x7fff001feec3 = t89;
    *(uint8_t*)0x7fff001feec2 = t90;
    *(uint8_t*)0x7fff001feec1 = t91;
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
    *(uint8_t*)0x7fff001feee7 = t92;
    *(uint8_t*)0x7fff001feee6 = t93;
    *(uint8_t*)0x7fff001feee5 = t94;
    *(uint8_t*)0x7fff001feee4 = t95;
    *(uint8_t*)0x7fff001feee3 = t96;
    *(uint8_t*)0x7fff001feee2 = t97;
    *(uint8_t*)0x7fff001feee1 = t98;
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
    *(uint8_t*)0x7fff001feeff = t99;
    *(uint8_t*)0x7fff001feefe = t100;
    *(uint8_t*)0x7fff001feefd = t101;
    *(uint8_t*)0x7fff001feefc = t102;
    *(uint8_t*)0x7fff001feefb = t103;
    *(uint8_t*)0x7fff001feefa = t104;
    *(uint8_t*)0x7fff001feef9 = t105;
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
    *(uint8_t*)0x7fff001fef0f = t106;
    *(uint8_t*)0x7fff001fef0e = t107;
    *(uint8_t*)0x7fff001fef0d = t108;
    *(uint8_t*)0x7fff001fef0c = t109;
    *(uint8_t*)0x7fff001fef0b = t110;
    *(uint8_t*)0x7fff001fef0a = t111;
    *(uint8_t*)0x7fff001fef09 = t112;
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
    *(uint8_t*)0x7fff001fef37 = t113;
    *(uint8_t*)0x7fff001fef36 = t114;
    *(uint8_t*)0x7fff001fef35 = t115;
    *(uint8_t*)0x7fff001fef34 = t116;
    *(uint8_t*)0x7fff001fef33 = t117;
    *(uint8_t*)0x7fff001fef32 = t118;
    *(uint8_t*)0x7fff001fef31 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef7f = t127;
    *(uint8_t*)0x7fff001fef7e = t128;
    *(uint8_t*)0x7fff001fef7d = t129;
    *(uint8_t*)0x7fff001fef7c = t130;
    *(uint8_t*)0x7fff001fef7b = t131;
    *(uint8_t*)0x7fff001fef7a = t132;
    *(uint8_t*)0x7fff001fef79 = t133;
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
    *(uint8_t*)0x7fff001fefbf = t134;
    *(uint8_t*)0x7fff001fefbe = t135;
    *(uint8_t*)0x7fff001fefbd = t136;
    *(uint8_t*)0x7fff001fefbc = t137;
    *(uint8_t*)0x7fff001fefbb = t138;
    *(uint8_t*)0x7fff001fefba = t139;
    *(uint8_t*)0x7fff001fefb9 = t140;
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

    // 0x1803bdc18: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a6c236: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a6c247: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180775d2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t134;
    *(uint8_t*)0x7fff001fee36 = t135;
    *(uint8_t*)0x7fff001fee35 = t136;
    *(uint8_t*)0x7fff001fee34 = t137;
    *(uint8_t*)0x7fff001fee33 = t138;
    *(uint8_t*)0x7fff001fee32 = t139;
    *(uint8_t*)0x7fff001fee31 = t140;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180775d3f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t141;
    *(uint8_t*)0x7fff001fece6 = t142;
    *(uint8_t*)0x7fff001fece5 = t143;
    *(uint8_t*)0x7fff001fece4 = t144;
    *(uint8_t*)0x7fff001fece3 = t145;
    *(uint8_t*)0x7fff001fece2 = t146;
    *(uint8_t*)0x7fff001fece1 = t147;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x180775d62: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4a60d5f9010aeb12;

    // 0x180775d68: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x180775d86: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8986f173a0cfc916;

    // 0x180775d8c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2870;

    // 0x180775e58: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x157bac2371989f75;

    // 0x180775e5e: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x180775e77: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180775e8c: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x180775e9b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3209;

    // 0x180775eaf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x9e;
    *(uint8_t*)0x7fff001fedae = 0xb7;
    *(uint8_t*)0x7fff001fedad = 0xd2;
    *(uint8_t*)0x7fff001fedac = 0x6e;
    *(uint8_t*)0x7fff001fedab = 0xc8;
    *(uint8_t*)0x7fff001fedaa = 0x2d;
    *(uint8_t*)0x7fff001feda9 = 0x51;
    *(uint64_t*)0x7fff001feda8 = v3229;

    // 0x180775ed6: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x17;
    *(uint8_t*)0x7fff001fecee = 0x5;
    *(uint8_t*)0x7fff001feced = 0x40;
    *(uint8_t*)0x7fff001fecec = 0x86;
    *(uint8_t*)0x7fff001feceb = 0x4d;
    *(uint8_t*)0x7fff001fecea = 0x56;
    *(uint8_t*)0x7fff001fece9 = 0x7d;
    *(uint64_t*)0x7fff001fece8 = v3268;

    // 0x180775ee5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3291;

    // 0x180775ef4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3311;

    // 0x180775f04: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x61;
    *(uint8_t*)0x7fff001fecfe = 0x47;
    *(uint8_t*)0x7fff001fecfd = 0xad;
    *(uint8_t*)0x7fff001fecfc = 0x92;
    *(uint8_t*)0x7fff001fecfb = 0x37;
    *(uint8_t*)0x7fff001fecfa = 0xb2;
    *(uint8_t*)0x7fff001fecf9 = 0xbe;
    *(uint64_t*)0x7fff001fecf8 = v3338;

    // 0x180775f13: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t148;
    *(uint8_t*)0x7fff001fedf6 = t149;
    *(uint8_t*)0x7fff001fedf5 = t150;
    *(uint8_t*)0x7fff001fedf4 = t151;
    *(uint8_t*)0x7fff001fedf3 = t152;
    *(uint8_t*)0x7fff001fedf2 = t153;
    *(uint8_t*)0x7fff001fedf1 = t154;
    *(uint64_t*)0x7fff001fedf0 = v3359;

    // 0x180775f33: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3398;

    // 0x180775f3a: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x42;
    *(uint8_t*)0x7fff001fed46 = 0xed;
    *(uint8_t*)0x7fff001fed45 = 0xc0;
    *(uint8_t*)0x7fff001fed44 = 0xdb;
    *(uint8_t*)0x7fff001fed43 = 0x21;
    *(uint8_t*)0x7fff001fed42 = 0x72;
    *(uint8_t*)0x7fff001fed41 = 0x1a;
    *(uint64_t*)0x7fff001fed40 = v3417;

    // 0x180775f4c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t155;
    *(uint8_t*)0x7fff001fed96 = t156;
    *(uint8_t*)0x7fff001fed95 = t157;
    *(uint8_t*)0x7fff001fed94 = t158;
    *(uint8_t*)0x7fff001fed93 = t159;
    *(uint8_t*)0x7fff001fed92 = t160;
    *(uint8_t*)0x7fff001fed91 = t161;
    *(uint64_t*)0x7fff001fed90 = v3444;

    // 0x180775f57: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7b;
    *(uint8_t*)0x7fff001feda6 = 0x58;
    *(uint8_t*)0x7fff001feda5 = 0x32;
    *(uint8_t*)0x7fff001feda4 = 0x90;
    *(uint8_t*)0x7fff001feda3 = 0x47;
    *(uint8_t*)0x7fff001feda2 = 0x8f;
    *(uint8_t*)0x7fff001feda1 = 0x46;
    *(uint64_t*)0x7fff001feda0 = v3463;

    // 0x180775f63: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t162;
    *(uint8_t*)0x7fff001fed06 = t163;
    *(uint8_t*)0x7fff001fed05 = t164;
    *(uint8_t*)0x7fff001fed04 = t165;
    *(uint8_t*)0x7fff001fed03 = t166;
    *(uint8_t*)0x7fff001fed02 = t167;
    *(uint8_t*)0x7fff001fed01 = t168;
    *(uint64_t*)0x7fff001fed00 = v3476;

    // 0x180775f6f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t169;
    *(uint8_t*)0x7fff001fed5e = t170;
    *(uint8_t*)0x7fff001fed5d = t171;
    *(uint8_t*)0x7fff001fed5c = t172;
    *(uint8_t*)0x7fff001fed5b = t173;
    *(uint8_t*)0x7fff001fed5a = t174;
    *(uint8_t*)0x7fff001fed59 = t175;
    *(uint64_t*)0x7fff001fed58 = v3489;

    // 0x180775f83: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t176;
    *(uint8_t*)0x7fff001fed1e = t177;
    *(uint8_t*)0x7fff001fed1d = t178;
    *(uint8_t*)0x7fff001fed1c = t179;
    *(uint8_t*)0x7fff001fed1b = t180;
    *(uint8_t*)0x7fff001fed1a = t181;
    *(uint8_t*)0x7fff001fed19 = t182;
    *(uint64_t*)0x7fff001fed18 = v3504;

    // 0x180775f92: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t183;
    *(uint8_t*)0x7fff001fed0e = t184;
    *(uint8_t*)0x7fff001fed0d = t185;
    *(uint8_t*)0x7fff001fed0c = t186;
    *(uint8_t*)0x7fff001fed0b = t187;
    *(uint8_t*)0x7fff001fed0a = t188;
    *(uint8_t*)0x7fff001fed09 = t189;
    *(uint64_t*)0x7fff001fed08 = v3517;

    // 0x180775fa1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3530;

    // 0x180775fad: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t190;
    *(uint8_t*)0x7fff001fed6e = t191;
    *(uint8_t*)0x7fff001fed6d = t192;
    *(uint8_t*)0x7fff001fed6c = t193;
    *(uint8_t*)0x7fff001fed6b = t194;
    *(uint8_t*)0x7fff001fed6a = t195;
    *(uint8_t*)0x7fff001fed69 = t196;
    *(uint64_t*)0x7fff001fed68 = v3543;

    // 0x180775fed: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xd1;
    *(uint8_t*)0x7fff001fed36 = 0xee;
    *(uint8_t*)0x7fff001fed35 = 0x26;
    *(uint8_t*)0x7fff001fed34 = 0x99;
    *(uint8_t*)0x7fff001fed33 = 0x35;
    *(uint8_t*)0x7fff001fed32 = 0xd1;
    *(uint8_t*)0x7fff001fed31 = 0x63;
    *(uint64_t*)0x7fff001fed30 = v3577;

    // 0x180775ff7: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x2e;
    *(uint8_t*)0x7fff001fed16 = 0x11;
    *(uint8_t*)0x7fff001fed15 = 0x59;
    *(uint8_t*)0x7fff001fed14 = 0x67;
    *(uint8_t*)0x7fff001fed13 = 0xca;
    *(uint8_t*)0x7fff001fed12 = 0xe;
    *(uint8_t*)0x7fff001fed11 = 0xac;
    *(uint64_t*)0x7fff001fed10 = v3595;

    // 0x180776001: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t197;
    *(uint8_t*)0x7fff001fed2e = t198;
    *(uint8_t*)0x7fff001fed2d = t199;
    *(uint8_t*)0x7fff001fed2c = t200;
    *(uint8_t*)0x7fff001fed2b = t201;
    *(uint8_t*)0x7fff001fed2a = t202;
    *(uint8_t*)0x7fff001fed29 = t203;
    *(uint64_t*)0x7fff001fed28 = v3614;

    // 0x18077600c: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180776042: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v3698;

    // 0x18077606a: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7 = 0xd6;
    *(uint8_t*)0x6 = 0x97;
    *(uint8_t*)0x5 = 0xfe;
    *(uint8_t*)0x4 = 0x2a;
    *(uint8_t*)0x3 = 0xcf;
    *(uint8_t*)0x2 = 0x82;
    *(uint8_t*)0x1 = 0x26;
    *(uint64_t*)0x0 = v3734;

    // 0x180776081: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v3502;

    // 0x1807760af: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x39;
    *(uint8_t*)0x7fff001fed3e = 0x17;
    *(uint8_t*)0x7fff001fed3d = 0xc2;
    *(uint8_t*)0x7fff001fed3c = 0xb2;
    *(uint8_t*)0x7fff001fed3b = 0xaf;
    *(uint8_t*)0x7fff001fed3a = 0xab;
    *(uint8_t*)0x7fff001fed39 = 0xa;
    *(uint64_t*)0x7fff001fed38 = v3825;

    // 0x1807760c3: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x1803208ff = 0x0;
    *(uint8_t*)0x1803208fe = 0x0;
    *(uint8_t*)0x1803208fd = 0x0;
    *(uint8_t*)0x1803208fc = 0x0;
    *(uint8_t*)0x1803208fb = 0xad;
    *(uint8_t*)0x1803208fa = 0xc;
    *(uint8_t*)0x1803208f9 = 0x4a;
    *(uint64_t*)0x1803208f8 = v3845;

    // 0x1807760e1: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8986f173a0cfc915;

    // 0x1807760e4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18077611a: cmp r13, r8
    *(bytes<0>*)<sym> = 0x53069d8b61b5530a;

    // 0x18077617c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xcb;
    *(uint8_t*)0x7fff001fede6 = 0x40;
    *(uint8_t*)0x7fff001fede5 = 0x18;
    *(uint8_t*)0x7fff001fede4 = 0x67;
    *(uint8_t*)0x7fff001fede3 = 0x7;
    *(uint8_t*)0x7fff001fede2 = 0x8c;
    *(uint8_t*)0x7fff001fede1 = 0xca;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1807761a4: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x180320907 = 0x0;
    *(uint8_t*)0x180320906 = 0x0;
    *(uint8_t*)0x180320905 = 0x0;
    *(uint8_t*)0x180320904 = 0x0;
    *(uint8_t*)0x180320903 = 0x16;
    *(uint8_t*)0x180320902 = 0xb1;
    *(uint8_t*)0x180320901 = 0xe4;
    *(uint64_t*)0x180320900 = v4085;

    // 0x1807761b2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t204;
    *(uint8_t*)0x7fff001fee16 = t205;
    *(uint8_t*)0x7fff001fee15 = t206;
    *(uint8_t*)0x7fff001fee14 = t207;
    *(uint8_t*)0x7fff001fee13 = t208;
    *(uint8_t*)0x7fff001fee12 = t209;
    *(uint8_t*)0x7fff001fee11 = t210;
    *(uint64_t*)0x7fff001fee10 = v4116;

    // 0x180776244: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1807762a6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x44;
    *(uint8_t*)0x7fff001fed55 = 0x53;
    *(uint8_t*)0x7fff001fed54 = 0x46;
    *(uint8_t*)0x7fff001fed53 = 0x27;
    *(uint8_t*)0x7fff001fed52 = 0xa9;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v4390;

    // 0x1807762c4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0xe3;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0x91;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0x8f;
    *(uint8_t*)0x7fff001fed61 = 0xe5;
    *(uint64_t*)0x7fff001fed60 = v4430;

    // 0x18077632e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0x9d;
    *(uint8_t*)0x7fff001fed7d = 0xa;
    *(uint8_t*)0x7fff001fed7c = 0xbd;
    *(uint8_t*)0x7fff001fed7b = 0x31;
    *(uint8_t*)0x7fff001fed7a = 0x84;
    *(uint8_t*)0x7fff001fed79 = 0x61;
    *(uint64_t*)0x7fff001fed78 = v4553;

    // 0x180776369: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4619;

    // 0x180776377: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xe0;
    *(uint8_t*)0x7fff001fed26 = 0x1e;
    *(uint8_t*)0x7fff001fed25 = 0xfc;
    *(uint8_t*)0x7fff001fed24 = 0x41;
    *(uint8_t*)0x7fff001fed23 = 0x4c;
    *(uint8_t*)0x7fff001fed22 = 0x93;
    *(uint8_t*)0x7fff001fed21 = 0x3e;
    *(uint64_t*)0x7fff001fed20 = v4648;

    // 0x180776459: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4912;

    // 0x18077647a: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4579;

    // 0x1807764ad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6577e8c7263de36d;

    // 0x1807764bf: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xd6;
    *(uint8_t*)0x7fff001fed86 = 0x97;
    *(uint8_t*)0x7fff001fed85 = 0xfe;
    *(uint8_t*)0x7fff001fed84 = 0x2a;
    *(uint8_t*)0x7fff001fed83 = 0xcf;
    *(uint8_t*)0x7fff001fed82 = 0x82;
    *(uint8_t*)0x7fff001fed81 = 0x26;
    *(uint64_t*)0x7fff001fed80 = v5030;

    // 0x180776509: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x71;
    *(uint8_t*)0x7fff001fed76 = 0xc0;
    *(uint8_t*)0x7fff001fed75 = 0xdf;
    *(uint8_t*)0x7fff001fed74 = 0x92;
    *(uint8_t*)0x7fff001fed73 = 0x45;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0xf;
    *(uint64_t*)0x7fff001fed70 = v5109;

    // 0x1807765f0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5375;

    // 0x180776639: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xda44f44a3eb47e91;

    // 0x1807766ab: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5482;

    // 0x1807766b9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xe9;
    *(uint8_t*)0x7fff001fee1e = 0x65;
    *(uint8_t*)0x7fff001fee1d = 0xc1;
    *(uint8_t*)0x7fff001fee1c = 0x3f;
    *(uint8_t*)0x7fff001fee1b = 0xeb;
    *(uint8_t*)0x7fff001fee1a = 0xb1;
    *(uint8_t*)0x7fff001fee19 = 0xf6;
    *(uint64_t*)0x7fff001fee18 = v5630;

    // 0x180776702: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5051;

    // 0x18077672e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5807;

    // 0x1807767c5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x44;
    *(uint8_t*)0x7fff001fedf6 = 0xc5;
    *(uint8_t*)0x7fff001fedf5 = 0x51;
    *(uint8_t*)0x7fff001fedf4 = 0xc;
    *(uint8_t*)0x7fff001fedf3 = 0x59;
    *(uint8_t*)0x7fff001fedf2 = 0x84;
    *(uint8_t*)0x7fff001fedf1 = 0xa9;
    *(uint64_t*)0x7fff001fedf0 = v5984;

    // 0x1807767e9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t211;
    *(uint8_t*)0x7fff001fedde = t212;
    *(uint8_t*)0x7fff001feddd = t213;
    *(uint8_t*)0x7fff001feddc = t214;
    *(uint8_t*)0x7fff001feddb = t215;
    *(uint8_t*)0x7fff001fedda = t216;
    *(uint8_t*)0x7fff001fedd9 = t217;
    *(uint64_t*)0x7fff001fedd8 = v6061;

    // 0x1807769c0: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe9;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xc1;
    *(uint8_t*)0x7fff001fee44 = 0x3f;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xb1;
    *(uint8_t*)0x7fff001fee41 = 0xf6;
    *(uint64_t*)0x7fff001fee40 = v6638;

    // 0x1807769c3: mov qword ptr [rbx + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t218;
    *(uint8_t*)0x7fff001fee7e = t219;
    *(uint8_t*)0x7fff001fee7d = t220;
    *(uint8_t*)0x7fff001fee7c = t221;
    *(uint8_t*)0x7fff001fee7b = t222;
    *(uint8_t*)0x7fff001fee7a = t223;
    *(uint8_t*)0x7fff001fee79 = t224;
    *(uint64_t*)0x7fff001fee78 = v5829;

    // 0x1807769cb: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t225;
    *(uint8_t*)0x7fff001feebe = t226;
    *(uint8_t*)0x7fff001feebd = t227;
    *(uint8_t*)0x7fff001feebc = t228;
    *(uint8_t*)0x7fff001feebb = t229;
    *(uint8_t*)0x7fff001feeba = t230;
    *(uint8_t*)0x7fff001feeb9 = t231;
    *(uint64_t*)0x7fff001feeb8 = v6662;

    // 0x1807769cf: mov qword ptr [rbx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xad;
    *(uint8_t*)0x7fff001feec2 = 0xc;
    *(uint8_t*)0x7fff001feec1 = 0x4a;
    *(uint64_t*)0x7fff001feec0 = v6382;

    // 0x1807769d6: mov qword ptr [rbx + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t232;
    *(uint8_t*)0x7fff001feee6 = t233;
    *(uint8_t*)0x7fff001feee5 = t234;
    *(uint8_t*)0x7fff001feee4 = t235;
    *(uint8_t*)0x7fff001feee3 = t236;
    *(uint8_t*)0x7fff001feee2 = t237;
    *(uint8_t*)0x7fff001feee1 = t238;
    *(uint64_t*)0x7fff001feee0 = v6598;

    // 0x180776a30: mov qword ptr [rbx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t239;
    *(uint8_t*)0x7fff001fef0e = t240;
    *(uint8_t*)0x7fff001fef0d = t241;
    *(uint8_t*)0x7fff001fef0c = t242;
    *(uint8_t*)0x7fff001fef0b = t243;
    *(uint8_t*)0x7fff001fef0a = t244;
    *(uint8_t*)0x7fff001fef09 = t245;
    *(uint64_t*)0x7fff001fef08 = v6809;

    // 0x180776b06: mov qword ptr [rbx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t246;
    *(uint8_t*)0x7fff001fef36 = t247;
    *(uint8_t*)0x7fff001fef35 = t248;
    *(uint8_t*)0x7fff001fef34 = t249;
    *(uint8_t*)0x7fff001fef33 = t250;
    *(uint8_t*)0x7fff001fef32 = t251;
    *(uint8_t*)0x7fff001fef31 = t252;
    *(uint64_t*)0x7fff001fef30 = v7054;

    // 0x180776bd2: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7244;

    // 0x180776bf0: mov qword ptr [rbx + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x9e;
    *(uint8_t*)0x7fff001fefde = 0x12;
    *(uint8_t*)0x7fff001fefdd = 0x89;
    *(uint8_t*)0x7fff001fefdc = 0x67;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x4b;
    *(uint8_t*)0x7fff001fefd9 = 0x2;
    *(uint64_t*)0x7fff001fefd8 = v7283;

    // 0x1803e2a5c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e2a61;

    // 0x1803e2a69: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e2a6e;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t253;
    *(uint8_t*)0x7fff001feff6 = t254;
    *(uint8_t*)0x7fff001feff5 = t255;
    *(uint8_t*)0x7fff001feff4 = t256;
    *(uint8_t*)0x7fff001feff3 = t257;
    *(uint8_t*)0x7fff001feff2 = t258;
    *(uint8_t*)0x7fff001feff1 = t259;
    *(uint64_t*)0x7fff001feff0 = v7490;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t260;
    *(uint8_t*)0x7fff001fefee = t261;
    *(uint8_t*)0x7fff001fefed = t262;
    *(uint8_t*)0x7fff001fefec = t263;
    *(uint8_t*)0x7fff001fefeb = t264;
    *(uint8_t*)0x7fff001fefea = t265;
    *(uint8_t*)0x7fff001fefe9 = t266;
    *(uint64_t*)0x7fff001fefe8 = v7448;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t267;
    *(uint8_t*)0x7fff001fefe6 = t268;
    *(uint8_t*)0x7fff001fefe5 = t269;
    *(uint8_t*)0x7fff001fefe4 = t270;
    *(uint8_t*)0x7fff001fefe3 = t271;
    *(uint8_t*)0x7fff001fefe2 = t272;
    *(uint8_t*)0x7fff001fefe1 = t273;
    *(uint64_t*)0x7fff001fefe0 = v7482;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7476;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t274;
```
