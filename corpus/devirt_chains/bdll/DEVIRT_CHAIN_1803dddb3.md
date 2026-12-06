# Devirtualized pseudocode — chain bdll_1803dddb3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dddb3` |
| seed | `0x98d056b94f428b14` |
| insns_emulated | `1061` |
| expected_insns | `969` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 947 |
| raw mem_writes | 1156 |
| stmts after lifting | 2103 |
| constant-only writes before fold | 1378 |
| constant-only writes after fold  | 1378 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 701 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2805)
    t2 = (v3580 - v3040)
    t3 = (v2820 - v4164)
    t4 = (v4166 - v4191)
    t5 = (v4206 + v4198)
    t6 = (v4233 - v4218)
    t7 = (v4249 + v4241)
    t8 = (v4208 - v4218)
    t9 = (v4191 + v4164)
   t10 = (v4267 + v4218)
   t11 = concat(extract<63:8>(v4241), 0x0)
   t12 = (v6506 - v6508)
   t13 = (v6526 - v6524)
   t14 = (v6524 + v6536)
   t15 = (v6556 - v6548)
   t16 = (v6558 - v6508)
   t17 = (v6510 - v6548)
   t18 = -(v6548)
   t19 = (v6680 - v6678)
   t20 = (v6732 - v6714)
   t21 = (v6734 - v6705)
   t22 = (v6750 + v6742)
   t23 = (v6798 + v6724)
   t24 = (v6724 - v6678)
   t25 = (v6812 - v6697)
   t26 = (v6810 + v6832)
   t27 = -(v6832)
   t28 = (v6881 - v6883)
   t29 = (v6885 + v6893)
   t30 = (v7016 - v6964)
   t31 = (v7103 - v6950)
   t32 = (v7105 - v6762)
   t33 = (v7123 + v7121)
   t34 = (v6956 + v7133)
   t35 = (v7156 - v7158)
   t36 = (v7208 - v7200)
   t37 = (v7210 - v7158)
   t38 = (v7160 - v7200)
   t39 = (v7804 * v7802)
   t40 = (v7810 >> 0x20)
   t41 = (v7819 >> 0x3c)
   t42 = (v7812 >> (zext<64>(extract<7:0>(v7821)) & 0x3f))
   t43 = (v7828 ^ v7806)
   t44 = (v7835 * v7802)
   t45 = (v7842 ^ v7800)
   t46 = (v7853 * v7846)
   t47 = (v7859 ^ v7855)
   t48 = (v7846 * v7876)
   t49 = (v7882 ^ v7878)
   t50 = extract<63:0>(bvudiv(0x0, zext<?>(v7690)))
   t51 = extract<63:0>(bvurem(0x0, zext<?>(v7690)))
   t52 = extract<63:56>(v2059)
   t53 = extract<55:48>(v2059)
   t54 = extract<47:40>(v2059)
   t55 = extract<39:32>(v2059)
   t56 = extract<31:24>(v2059)
   t57 = extract<23:16>(v2059)
   t58 = extract<15:8>(v2059)
   t59 = extract<63:56>(v2050)
   t60 = extract<55:48>(v2050)
   t61 = extract<47:40>(v2050)
   t62 = extract<39:32>(v2050)
   t63 = extract<31:24>(v2050)
   t64 = extract<23:16>(v2050)
   t65 = extract<15:8>(v2050)
   t66 = extract<63:56>(v2056)
   t67 = extract<55:48>(v2056)
   t68 = extract<47:40>(v2056)
   t69 = extract<39:32>(v2056)
   t70 = extract<31:24>(v2056)
   t71 = extract<23:16>(v2056)
   t72 = extract<15:8>(v2056)
   t73 = extract<63:56>(v2048)
   t74 = extract<55:48>(v2048)
   t75 = extract<47:40>(v2048)
   t76 = extract<39:32>(v2048)
   t77 = extract<31:24>(v2048)
   t78 = extract<23:16>(v2048)
   t79 = extract<15:8>(v2048)
   t80 = extract<63:56>(v2049)
   t81 = extract<55:48>(v2049)
   t82 = extract<47:40>(v2049)
   t83 = extract<39:32>(v2049)
   t84 = extract<31:24>(v2049)
   t85 = extract<23:16>(v2049)
   t86 = extract<15:8>(v2049)
   t87 = extract<63:56>(v2055)
   t88 = extract<55:48>(v2055)
   t89 = extract<47:40>(v2055)
   t90 = extract<39:32>(v2055)
   t91 = extract<31:24>(v2055)
   t92 = extract<23:16>(v2055)
   t93 = extract<15:8>(v2055)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2051)
  t102 = extract<55:48>(v2051)
  t103 = extract<47:40>(v2051)
  t104 = extract<39:32>(v2051)
  t105 = extract<31:24>(v2051)
  t106 = extract<23:16>(v2051)
  t107 = extract<15:8>(v2051)
  t108 = extract<63:56>(v2247)
  t109 = extract<55:48>(v2247)
  t110 = extract<47:40>(v2247)
  t111 = extract<39:32>(v2247)
  t112 = extract<31:24>(v2247)
  t113 = extract<23:16>(v2247)
  t114 = extract<15:8>(v2247)
  t115 = extract<63:56>(v2058)
  t116 = extract<55:48>(v2058)
  t117 = extract<47:40>(v2058)
  t118 = extract<39:32>(v2058)
  t119 = extract<31:24>(v2058)
  t120 = extract<23:16>(v2058)
  t121 = extract<15:8>(v2058)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2057)
  t130 = extract<55:48>(v2057)
  t131 = extract<47:40>(v2057)
  t132 = extract<39:32>(v2057)
  t133 = extract<31:24>(v2057)
  t134 = extract<23:16>(v2057)
  t135 = extract<15:8>(v2057)
  t136 = extract<63:56>(v2805)
  t137 = extract<55:48>(v2805)
  t138 = extract<47:40>(v2805)
  t139 = extract<39:32>(v2805)
  t140 = extract<31:24>(v2805)
  t141 = extract<23:16>(v2805)
  t142 = extract<15:8>(v2805)
  t143 = extract<63:56>(v2930)
  t144 = extract<55:48>(v2930)
  t145 = extract<47:40>(v2930)
  t146 = extract<39:32>(v2930)
  t147 = extract<31:24>(v2930)
  t148 = extract<23:16>(v2930)
  t149 = extract<15:8>(v2930)
  t150 = extract<63:56>(v2953)
  t151 = extract<55:48>(v2953)
  t152 = extract<47:40>(v2953)
  t153 = extract<39:32>(v2953)
  t154 = extract<31:24>(v2953)
  t155 = extract<23:16>(v2953)
  t156 = extract<15:8>(v2953)
  t157 = extract<63:56>(v3014)
  t158 = extract<55:48>(v3014)
  t159 = extract<47:40>(v3014)
  t160 = extract<39:32>(v3014)
  t161 = extract<31:24>(v3014)
  t162 = extract<23:16>(v3014)
  t163 = extract<15:8>(v3014)
  t164 = extract<63:56>(v3027)
  t165 = extract<55:48>(v3027)
  t166 = extract<47:40>(v3027)
  t167 = extract<39:32>(v3027)
  t168 = extract<31:24>(v3027)
  t169 = extract<23:16>(v3027)
  t170 = extract<15:8>(v3027)
  t171 = extract<63:56>(v3042)
  t172 = extract<55:48>(v3042)
  t173 = extract<47:40>(v3042)
  t174 = extract<39:32>(v3042)
  t175 = extract<31:24>(v3042)
  t176 = extract<23:16>(v3042)
  t177 = extract<15:8>(v3042)
  t178 = extract<63:56>(v3068)
  t179 = extract<55:48>(v3068)
  t180 = extract<47:40>(v3068)
  t181 = extract<39:32>(v3068)
  t182 = extract<31:24>(v3068)
  t183 = extract<23:16>(v3068)
  t184 = extract<15:8>(v3068)
  t185 = extract<63:56>(v3094)
  t186 = extract<55:48>(v3094)
  t187 = extract<47:40>(v3094)
  t188 = extract<39:32>(v3094)
  t189 = extract<31:24>(v3094)
  t190 = extract<23:16>(v3094)
  t191 = extract<15:8>(v3094)
  t192 = extract<63:56>(v3120)
  t193 = extract<55:48>(v3120)
  t194 = extract<47:40>(v3120)
  t195 = extract<39:32>(v3120)
  t196 = extract<31:24>(v3120)
  t197 = extract<23:16>(v3120)
  t198 = extract<15:8>(v3120)
  t199 = extract<63:56>(v3040)
  t200 = extract<55:48>(v3040)
  t201 = extract<47:40>(v3040)
  t202 = extract<39:32>(v3040)
  t203 = extract<31:24>(v3040)
  t204 = extract<23:16>(v3040)
  t205 = extract<15:8>(v3040)
  t206 = extract<63:56>(v4174)
  t207 = extract<55:48>(v4174)
  t208 = extract<47:40>(v4174)
  t209 = extract<39:32>(v4174)
  t210 = extract<31:24>(v4174)
  t211 = extract<23:16>(v4174)
  t212 = extract<15:8>(v4174)
  t213 = extract<63:56>(v6644)
  t214 = extract<55:48>(v6644)
  t215 = extract<47:40>(v6644)
  t216 = extract<39:32>(v6644)
  t217 = extract<31:24>(v6644)
  t218 = extract<23:16>(v6644)
  t219 = extract<15:8>(v6644)
  t220 = extract<63:56>(v6860)
  t221 = extract<55:48>(v6860)
  t222 = extract<47:40>(v6860)
  t223 = extract<39:32>(v6860)
  t224 = extract<31:24>(v6860)
  t225 = extract<23:16>(v6860)
  t226 = extract<15:8>(v6860)
  t227 = extract<63:56>(v6895)
  t228 = extract<55:48>(v6895)
  t229 = extract<47:40>(v6895)
  t230 = extract<39:32>(v6895)
  t231 = extract<31:24>(v6895)
  t232 = extract<23:16>(v6895)
  t233 = extract<15:8>(v6895)
  t234 = extract<63:56>(v7137)
  t235 = extract<55:48>(v7137)
  t236 = extract<47:40>(v7137)
  t237 = extract<39:32>(v7137)
  t238 = extract<31:24>(v7137)
  t239 = extract<23:16>(v7137)
  t240 = extract<15:8>(v7137)
  t241 = extract<63:56>(v6802)
  t242 = extract<55:48>(v6802)
  t243 = extract<47:40>(v6802)
  t244 = extract<39:32>(v6802)
  t245 = extract<31:24>(v6802)
  t246 = extract<23:16>(v6802)
  t247 = extract<15:8>(v6802)
  t248 = extract<63:56>(v7726)
  t249 = extract<55:48>(v7726)
  t250 = extract<47:40>(v7726)
  t251 = extract<39:32>(v7726)
  t252 = extract<31:24>(v7726)
  t253 = extract<23:16>(v7726)
  t254 = extract<15:8>(v7726)
  t255 = extract<63:56>(v7684)
  t256 = extract<55:48>(v7684)
  t257 = extract<47:40>(v7684)
  t258 = extract<39:32>(v7684)
  t259 = extract<31:24>(v7684)
  t260 = extract<23:16>(v7684)
  t261 = extract<15:8>(v7684)
  t262 = extract<63:56>(v7718)
  t263 = extract<55:48>(v7718)
  t264 = extract<47:40>(v7718)
  t265 = extract<39:32>(v7718)
  t266 = extract<31:24>(v7718)
  t267 = extract<23:16>(v7718)
  t268 = extract<15:8>(v7718)
  t269 = (v7712 & v7861)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18152c32a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ea5509: mov rbp, rsp
    rbp = v2770;

    // 0x180ea5513: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ea551e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180ea5526: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180ea5539: mov rax, r15
    rax = v2820;

    // 0x180ea553c: sub rax, r9
    rax = t1;

    // 0x180ea558d: mov r8, rcx
    r8 = v2907;

    // 0x180ea55a4: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180ea55bd: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180ea55d4: mov r13, r8
    r13 = v2909;

    // 0x180ea55db: or rcx, rsi
    rcx = v2970;

    // 0x180ea55e2: imul rax, rcx
    rax = v2824;

    // 0x180ea55e6: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180ea55eb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ea55f7: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ea5603: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180ea560b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ea561a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180ea5626: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ea5644: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180ea5653: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ea565f: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180ea567c: mov r10, rax
    r10 = v3133;

    // 0x180ea568e: mov r14, r10
    r14 = v3172;

    // 0x180ea5695: or rdx, r14
    rdx = v3139;

    // 0x180ea5698: mov r14, rax
    r14 = v3133;

    // 0x180ea56c4: or r10, rdx
    r10 = v3231;

    // 0x180ea56c7: mov rdx, r15
    rdx = v2820;

    // 0x180ea56cd: mov rbx, rdx
    rbx = v3256;

    // 0x180ea56d0: imul rbx, r13
    rbx = v3264;

    // 0x180ea56ea: mov r13, rax
    r13 = v3133;

    // 0x180ea5705: or r9, r13
    r9 = v3292;

    // 0x180ea5725: or rcx, rax
    rcx = v3379;

    // 0x180ea5739: add rax, rcx
    rax = v3410;

    // 0x180ea573c: sub rdx, rcx
    rdx = v3420;

    // 0x180ea5749: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x180ea5781: add r9, r10
    r9 = v3496;

    // 0x180ea57a9: mov r9, rcx
    r9 = v3533;

    // 0x180ea57c0: mov rax, r15
    rax = v2820;

    // 0x180ea57ca: sub rax, r8
    rax = t2;

    // 0x180ea57cd: mov r13, qword ptr [rbp - 0x10]
    r13 = v2990;

    // 0x180ea57d1: imul rax, r13
    rax = v3593;

    // 0x180ea57d9: mov r12, r11
    r12 = v2928;

    // 0x180ea57f0: add rcx, rdx
    rcx = v3615;

    // 0x180ea5804: mov r10, r15
    r10 = v2820;

    // 0x180ea580a: mov rcx, r10
    rcx = v3664;

    // 0x180ea581d: mov rcx, rax
    rcx = v3684;

    // 0x180ea5820: mov r8, qword ptr [rbp - 0x28]
    r8 = v2909;

    // 0x180ea5824: imul rcx, r8
    rcx = v3692;

    // 0x180ea5859: sub rax, rbx
    rax = v3735;

    // 0x180ea585c: add r11, rbx
    r11 = v3762;

    // 0x180ea5863: mov r9, rsi
    r9 = v2874;

    // 0x180ea5866: add r11, rax
    r11 = v3782;

    // 0x180ea5873: mov rsi, r14
    rsi = v3450;

    // 0x180ea58c8: mov r14, r8
    r14 = v3694;

    // 0x180ea58cb: imul rbx, r8
    rbx = v3892;

    // 0x180ea58f3: mov r8, r12
    r8 = v3611;

    // 0x180ea5906: sub rax, rcx
    rax = v3956;

    // 0x180ea5919: add rbx, rcx
    rbx = v3982;

    // 0x180ea591c: mov rdi, r9
    rdi = v3794;

    // 0x180ea5923: add rbx, rdx
    rbx = v3990;

    // 0x180ea5933: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3107;

    // 0x180ea5947: mov rcx, rax
    rcx = v4033;

    // 0x180ea594a: imul rcx, r14
    rcx = v4041;

    // 0x180ea594e: mov r9, r14
    r9 = v3900;

    // 0x180ea5982: sub rax, r12
    rax = v4095;

    // 0x180ea5985: add rcx, r12
    rcx = v4103;

    // 0x180ea599d: add r14, rax
    r14 = v4152;

    // 0x180ea59a0: mov r12, qword ptr [rbp - 0x20]
    r12 = v3120;

    // 0x180ea59a4: sub r15, r12
    r15 = t3;

    // 0x180ea59a7: imul r13, r15
    r13 = v4166;

    // 0x180ea59bc: sub r15, r13
    r15 = t4;

    // 0x180ea59c9: add rax, r15
    rax = t5;

    // 0x180ea59cc: mov rcx, rax
    rcx = v4208;

    // 0x180ea59cf: imul rcx, r9
    rcx = v4216;

    // 0x180ea59e0: mov r9, rsi
    r9 = v3806;

    // 0x180ea59e6: sub rdx, rcx
    rdx = t6;

    // 0x180ea59f3: add rsi, rdx
    rsi = t7;

    // 0x180ea59f6: sub rax, rcx
    rax = t8;

    // 0x180ea59f9: add r13, r12
    r13 = t9;

    // 0x180ea59fc: add r13, rcx
    r13 = t10;

    // 0x180ea5a03: sub rax, rsi
    rax = v4259;

    // 0x180ea5a06: add r13, rsi
    r13 = v4275;

    // 0x180ea5a0d: add r13, rax
    r13 = v4295;

    // 0x180ea5a2d: mov dl, byte ptr [rbp - 0x18]
    rdx = t11;

    // 0x180ea5a30: or dl, r8b
    rdx = t11;

    // 0x180ea5a33: mov r9, r8
    r9 = v3945;

    // 0x180ea5a45: add rdi, rcx
    rdi = v4370;

    // 0x180ea5a52: mov rax, qword ptr [rbp - 0x30]
    rax = v3107;

    // 0x180ea5a56: mov r10, rax
    r10 = v4388;

    // 0x180ea5a59: xor r10, r8
    r10 = v4386;

    // 0x180ea5a60: mov rcx, r10
    rcx = v4399;

    // 0x180ea5a67: mov rsi, r10
    rsi = v4399;

    // 0x180ea5a7b: mov rdx, rax
    rdx = v4388;

    // 0x180ea5a7e: mov r15, rax
    r15 = v4388;

    // 0x180ea5a81: xor rdx, r12
    rdx = v4428;

    // 0x180ea5a88: mov rcx, rdx
    rcx = v4441;

    // 0x180ea5a8f: mov rax, rdx
    rax = v4441;

    // 0x180ea5ac1: mov rdx, r15
    rdx = v4432;

    // 0x180ea5ac4: xor rdx, rax
    rdx = v4509;

    // 0x180ea5acb: mov rcx, rdx
    rcx = v4520;

    // 0x180ea5ad2: mov r8, rdx
    r8 = v4520;

    // 0x180ea5ae3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3845;

    // 0x180ea5b00: add rdx, rax
    rdx = v4568;

    // 0x180ea5b26: mov rax, r15
    rax = v4432;

    // 0x180ea5b29: xor rax, r9
    rax = v4631;

    // 0x180ea5b30: mov rcx, rax
    rcx = v4642;

    // 0x180ea5b37: mov r8, rax
    r8 = v4642;

    // 0x180ea5b83: mov rdx, r15
    rdx = v4432;

    // 0x180ea5b86: xor rdx, rax
    rdx = v4747;

    // 0x180ea5b8d: mov rcx, rdx
    rcx = v4758;

    // 0x180ea5b94: mov r8, rdx
    r8 = v4758;

    // 0x180ea5bc5: mov rax, qword ptr [rbp - 0x10]
    rax = v4174;

    // 0x180ea5bc9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3120;

    // 0x180ea5bcd: mov r10, qword ptr [rax + rcx]
    r10 = v4587;

    // 0x180ea5bdb: mov rax, qword ptr [rax + r13]
    rax = v4587;

    // 0x180ea5c05: mov rbx, rax
    rbx = v4877;

    // 0x180ea5c16: mov rax, rcx
    rax = v4858;

    // 0x180ea5c19: mov r9, rcx
    r9 = v4858;

    // 0x180ea5c1c: xor r9, rdi
    r9 = v4897;

    // 0x180ea5c23: mov rcx, r9
    rcx = v4910;

    // 0x180ea5c2a: mov rdx, r9
    rdx = v4910;

    // 0x180ea5c3e: mov r8, rax
    r8 = v4899;

    // 0x180ea5c41: mov r11, rax
    r11 = v4899;

    // 0x180ea5c44: xor r8, rsi
    r8 = v4939;

    // 0x180ea5c4b: mov rcx, r8
    rcx = v4952;

    // 0x180ea5c52: mov rax, r8
    rax = v4952;

    // 0x180ea5c84: mov rsi, r11
    rsi = v4943;

    // 0x180ea5c87: xor rsi, rdx
    rsi = v5019;

    // 0x180ea5c8e: mov rcx, rsi
    rcx = v5030;

    // 0x180ea5c95: mov rdi, rsi
    rdi = v5030;

    // 0x180ea5cba: mov r15, qword ptr [rbp - 0x58]
    r15 = v2807;

    // 0x180ea5cc1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2909;

    // 0x180ea5cd9: sub rdi, r12
    rdi = v5114;

    // 0x180ea5cdc: imul rdi, rdx
    rdi = v5116;

    // 0x180ea5cf0: mov r8, r11
    r8 = v4943;

    // 0x180ea5cfa: xor r8, rsi
    r8 = v5137;

    // 0x180ea5d01: mov rcx, r8
    rcx = v5159;

    // 0x180ea5d08: mov r9, r8
    r9 = v5159;

    // 0x180ea5d0f: shr r9, cl
    r9 = v5174;

    // 0x180ea5d3d: mov rsi, r11
    rsi = v4943;

    // 0x180ea5d40: xor rsi, rdx
    rsi = v5232;

    // 0x180ea5d47: mov rcx, rsi
    rcx = v5243;

    // 0x180ea5d4e: mov r8, rsi
    r8 = v5243;

    // 0x180ea5d69: add rdi, r12
    rdi = v5124;

    // 0x180ea5d80: add rbx, rdi
    rbx = v5299;

    // 0x180ea5d8d: mov rdx, r10
    rdx = v4839;

    // 0x180ea5d97: mov rcx, rdx
    rcx = v5348;

    // 0x180ea5d9e: mov rsi, rdx
    rsi = v5348;

    // 0x180ea5db5: mov r8, r10
    r8 = v4839;

    // 0x180ea5dbf: mov rcx, r8
    rcx = v5395;

    // 0x180ea5dc6: mov rdx, r8
    rdx = v5395;

    // 0x180ea5de8: mov rdi, r10
    rdi = v4839;

    // 0x180ea5deb: mov r11, r10
    r11 = v4839;

    // 0x180ea5df5: mov rcx, rdi
    rcx = v5459;

    // 0x180ea5dfc: mov r8, rdi
    r8 = v5459;

    // 0x180ea5e2a: mov r14, r15
    r14 = v5090;

    // 0x180ea5e30: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3945;

    // 0x180ea5e65: mov rdi, r11
    rdi = v5450;

    // 0x180ea5e76: mov rcx, rdi
    rcx = v5602;

    // 0x180ea5e7d: mov r8, rdi
    r8 = v5602;

    // 0x180ea5ea3: mov r9, rdx
    r9 = v5666;

    // 0x180ea5eb0: mov rdi, r11
    rdi = v5450;

    // 0x180ea5eba: mov rcx, rdi
    rcx = v5681;

    // 0x180ea5ec1: mov r8, rdi
    r8 = v5681;

    // 0x180ea5ed1: mov r12, r9
    r12 = v5712;

    // 0x180ea5ee9: mov rax, r8
    rax = v5743;

    // 0x180ea5eef: sub rax, r10
    rax = v5763;

    // 0x180ea5efc: mov r15, qword ptr [rbp - 0x30]
    r15 = v3107;

    // 0x180ea5f00: mov rdi, r15
    rdi = v5781;

    // 0x180ea5f03: xor rdi, rdx
    rdi = v5779;

    // 0x180ea5f0a: mov rcx, rdi
    rcx = v5792;

    // 0x180ea5f11: mov r8, rdi
    r8 = v5792;

    // 0x180ea5f18: shr r8, cl
    r8 = v5807;

    // 0x180ea5f39: mov rdx, r15
    rdx = v5781;

    // 0x180ea5f3c: xor rdx, rax
    rdx = v5842;

    // 0x180ea5f43: mov rcx, rdx
    rcx = v5853;

    // 0x180ea5f4a: mov rdi, rdx
    rdi = v5853;

    // 0x180ea5f75: mov r8, r15
    r8 = v5781;

    // 0x180ea5f78: xor r8, rax
    r8 = v5909;

    // 0x180ea5f7f: mov rcx, r8
    rcx = v5920;

    // 0x180ea5f86: mov r11, r8
    r11 = v5920;

    // 0x180ea5fab: mov r12, qword ptr [rbp - 0x38]
    r12 = v3998;

    // 0x180ea5fb9: add r8, rbx
    r8 = v5329;

    // 0x180ea5fe5: mov r14, r15
    r14 = v5781;

    // 0x180ea5fe8: mov rsi, r15
    rsi = v5781;

    // 0x180ea5feb: xor r14, r11
    r14 = v6037;

    // 0x180ea5ff2: mov rcx, r14
    rcx = v6050;

    // 0x180ea5ff9: mov r15, r14
    r15 = v6050;

    // 0x180ea6024: mov r14, r11
    r14 = v6121;

    // 0x180ea6031: mov r11, rsi
    r11 = v6041;

    // 0x180ea6034: xor r11, r15
    r11 = v6125;

    // 0x180ea603b: mov rcx, r11
    rcx = v6136;

    // 0x180ea6042: mov rsi, r11
    rsi = v6136;

    // 0x180ea6060: mov rcx, rsi
    rcx = v6185;

    // 0x180ea6066: sub rcx, r10
    rcx = v6205;

    // 0x180ea6069: sub rcx, r9
    rcx = v6213;

    // 0x180ea606c: sub rcx, rax
    rcx = v6221;

    // 0x180ea6083: add r8, rax
    r8 = v6247;

    // 0x180ea6097: mov r11, r14
    r11 = v6167;

    // 0x180ea609e: add rax, rdx
    rax = v6265;

    // 0x180ea60a1: mov r8, rax
    r8 = v6290;

    // 0x180ea60b5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4877;

    // 0x180ea60c7: add rcx, rsi
    rcx = v6319;

    // 0x180ea60ca: mov rax, qword ptr [rbp - 0xb8]
    rax = v5096;

    // 0x180ea60d1: imul rcx, rax
    rcx = v6321;

    // 0x180ea60f7: or r13, rax
    r13 = v6329;

    // 0x180ea60fa: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4618;

    // 0x180ea60fe: mov rax, qword ptr [rbp - 0xc0]
    rax = v5547;

    // 0x180ea6105: or rbx, rax
    rbx = v6386;

    // 0x180ea610c: or rbx, qword ptr [rbp - 0x50]
    rbx = v6397;

    // 0x180ea6110: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5712;

    // 0x180ea6117: or rbx, rcx
    rbx = v6404;

    // 0x180ea611a: sub rsi, rdi
    rsi = v6346;

    // 0x180ea6132: sub rsi, rdi
    rsi = v6420;

    // 0x180ea614a: or rcx, rax
    rcx = v6388;

    // 0x180ea614d: mov r14, rcx
    r14 = v6486;

    // 0x180ea6154: mov rax, qword ptr [rbp - 0x118]
    rax = v2953;

    // 0x180ea615b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4843;

    // 0x180ea6162: sub rax, rdi
    rax = t12;

    // 0x180ea6165: mov rcx, rdx
    rcx = v6313;

    // 0x180ea616c: lea r9, [rcx + rdi]
    r9 = v6508;

    // 0x180ea6170: mov r10, qword ptr [rbp - 0x110]
    r10 = v3042;

    // 0x180ea6177: sub r10, r9
    r10 = t13;

    // 0x180ea617a: imul r10, r13
    r10 = v6528;

    // 0x180ea617e: add r9, r10
    r9 = t14;

    // 0x180ea6181: add r10, rcx
    r10 = v6536;

    // 0x180ea6184: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3081;

    // 0x180ea618b: sub rcx, r10
    rcx = t15;

    // 0x180ea618e: sub rcx, rdi
    rcx = t16;

    // 0x180ea6191: sub rax, r10
    rax = t17;

    // 0x180ea6194: neg r10
    r10 = t18;

    // 0x180ea619b: add r9, r10
    r9 = v6540;

    // 0x180ea619e: sub rcx, r10
    rcx = v6566;

    // 0x180ea61a1: sub rax, r10
    rax = v6574;

    // 0x180ea61a4: mov r14, qword ptr [rbp - 0x28]
    r14 = v6011;

    // 0x180ea61ac: add r9, rcx
    r9 = v6594;

    // 0x180ea61af: sub rax, rcx
    rax = v6610;

    // 0x180ea61b6: add rax, r9
    rax = v6624;

    // 0x180ea61b9: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2673;

    // 0x180ea61c7: mov r8, rdi
    r8 = v6652;

    // 0x180ea61ca: mov r12, qword ptr [rbp - 0x130]
    r12 = v3014;

    // 0x180ea61d1: mov rax, qword ptr [rbp - 0x120]
    rax = v3094;

    // 0x180ea61d8: sub rax, r12
    rax = t19;

    // 0x180ea61db: or rbx, r13
    rbx = v6413;

    // 0x180ea61de: imul rbx, rax
    rbx = v6682;

    // 0x180ea61ec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x180ea61fd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3055;

    // 0x180ea6207: mov rax, qword ptr [rbp - 0x128]
    rax = v2805;

    // 0x180ea620e: sub rax, rdi
    rax = t20;

    // 0x180ea6211: sub rax, rcx
    rax = t21;

    // 0x180ea621e: add rdi, rax
    rdi = t22;

    // 0x180ea6240: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6167;

    // 0x180ea6244: or r15, rcx
    r15 = v6782;

    // 0x180ea6247: imul rdi, r15
    rdi = v6752;

    // 0x180ea624b: add rdi, r10
    rdi = t23;

    // 0x180ea624e: mov rax, r12
    rax = v6678;

    // 0x180ea6251: sub r10, r12
    r10 = t24;

    // 0x180ea6254: sub r10, rbx
    r10 = t25;

    // 0x180ea625b: add r10, rbx
    r10 = v6697;

    // 0x180ea625e: add rax, r10
    rax = t26;

    // 0x180ea6261: neg r10
    r10 = t27;

    // 0x180ea6268: add r10, rax
    r10 = v6840;

    // 0x180ea626b: mov r14, r8
    r14 = v6676;

    // 0x180ea6272: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3027;

    // 0x180ea6276: mov rax, qword ptr [rbp - 0x78]
    rax = v3808;

    // 0x180ea627a: sub rcx, rax
    rcx = t28;

    // 0x180ea6287: add rcx, r10
    rcx = t29;

    // 0x180ea628e: mov r11, qword ptr [rbp - 0x10]
    r11 = v4877;

    // 0x180ea6296: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4943;

    // 0x180ea62a0: sub rdx, r11
    rdx = v6922;

    // 0x180ea62a6: imul rdx, r13
    rdx = v6938;

    // 0x180ea62aa: mov r8, qword ptr [rbp - 0x80]
    r8 = v3055;

    // 0x180ea62bf: lea rcx, [r11 + rdx]
    rcx = v6946;

    // 0x180ea62c3: mov rbx, rdx
    rbx = v6946;

    // 0x180ea62cc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3845;

    // 0x180ea62d8: sub r10, rdx
    r10 = v6976;

    // 0x180ea62e8: mov r10, qword ptr [rbp - 0x60]
    r10 = v6895;

    // 0x180ea62ec: sub r10, rcx
    r10 = t30;

    // 0x180ea62ef: add r11, qword ptr [rbp - 0xe0]
    r11 = v4568;

    // 0x180ea62f9: sub r10, rdx
    r10 = v7018;

    // 0x180ea62fc: add r11, rdx
    r11 = v6994;

    // 0x180ea62ff: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6011;

    // 0x180ea6307: sub r10, rax
    r10 = v7042;

    // 0x180ea630a: add r11, rax
    r11 = v7060;

    // 0x180ea6312: add r11, r10
    r11 = v7080;

    // 0x180ea631c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3040;

    // 0x180ea6323: sub rax, r8
    rax = t31;

    // 0x180ea6326: sub rax, r9
    rax = t32;

    // 0x180ea6329: mov rcx, rax
    rcx = v7113;

    // 0x180ea6336: add rax, rcx
    rax = t33;

    // 0x180ea6339: imul rax, r15
    rax = v7125;

    // 0x180ea633d: add r12, rax
    r12 = t34;

    // 0x180ea6347: mov r10, qword ptr [rbp - 0x138]
    r10 = v3068;

    // 0x180ea634e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5450;

    // 0x180ea6355: sub r10, r8
    r10 = t35;

    // 0x180ea6358: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4877;

    // 0x180ea635c: mov rax, rdx
    rax = v7168;

    // 0x180ea6363: lea rcx, [rax + r8]
    rcx = v7158;

    // 0x180ea6367: mov r11, qword ptr [rbp - 0x88]
    r11 = v3081;

    // 0x180ea6371: imul r11, r13
    r11 = v7180;

    // 0x180ea6378: add r11, rax
    r11 = v7188;

    // 0x180ea637b: mov r9, qword ptr [rbp - 0x140]
    r9 = v2930;

    // 0x180ea6382: sub r9, r11
    r9 = t36;

    // 0x180ea6385: sub r9, r8
    r9 = t37;

    // 0x180ea6388: sub r10, r11
    r10 = t38;

    // 0x180ea638b: mov rax, r11
    rax = v7200;

    // 0x180ea6391: mov r8, qword ptr [rbp - 0x18]
    r8 = v6486;

    // 0x180ea6399: add rcx, rax
    rcx = v7192;

    // 0x180ea639c: sub r9, rax
    r9 = v7218;

    // 0x180ea639f: sub r10, rax
    r10 = v7226;

    // 0x180ea63a2: mov r11, rbx
    r11 = v7058;

    // 0x180ea63a9: add rcx, r9
    rcx = v7250;

    // 0x180ea63ac: sub r10, r9
    r10 = v7266;

    // 0x180ea63af: mov r15, qword ptr [rbp - 0x20]
    r15 = v6167;

    // 0x180ea63b7: add r10, rcx
    r10 = v7280;

    // 0x180ea63c8: mov r12, r14
    r12 = v6868;

    // 0x180ea63cb: mov rax, qword ptr [rbp - 0x30]
    rax = v3107;

    // 0x180ea63cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3533;

    // 0x180ea63e6: mov rax, qword ptr [rbp - 0xe8]
    rax = v4051;

    // 0x180ea63f0: or r13, rdx
    r13 = v6379;

    // 0x180ea63f3: mov rdi, rdx
    rdi = v7168;

    // 0x180ea63f6: imul r13, r10
    r13 = v7348;

    // 0x180ea63fd: mov rcx, rax
    rcx = v7379;

    // 0x180ea6411: mov r8, qword ptr [rbp - 0x40]
    r8 = v5743;

    // 0x180ea6415: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6185;

    // 0x180ea6429: mov r14, qword ptr [rbp - 0x48]
    r14 = v6471;

    // 0x180ea642d: sub rsi, r14
    rsi = v6453;

    // 0x180ea6441: sub rsi, rcx
    rsi = v7427;

    // 0x180ea6451: mov rdx, r15
    rdx = v7296;

    // 0x180ea645c: or rdx, r11
    rdx = v7274;

    // 0x180ea6462: sub r10, rax
    r10 = v7484;

    // 0x180ea6470: add r13, rax
    r13 = v7399;

    // 0x180ea6473: add r13, r10
    r13 = v7500;

    // 0x180ea647e: mov rdx, r8
    rdx = v7403;

    // 0x180ea6495: add rax, rbx
    rax = v7551;

    // 0x180ea64ae: add rax, qword ptr [rbp - 0x70]
    rax = v3012;

    // 0x180ea64b9: add rax, qword ptr [rbp - 0xa0]
    rax = v7592;

    // 0x180ea64c0: add rax, qword ptr [rbp - 0x50]
    rax = v7600;

    // 0x180ea64c4: add rax, r14
    rax = v7608;

    // 0x180ea64c7: add rax, rcx
    rax = v7616;

    // 0x180ea64ca: add rax, r9
    rax = v7624;

    // 0x180ea64e8: pop rbp
    rbp = v2057;

    // 0x180399aee: mov rsp, r12
    rsp = v7332;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6644;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6860;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7084;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7137;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7302;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6802;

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
    rax = v7520;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7700;

    // 0x18014a178: mov rax, rcx
    rax = v7698;

    // 0x18014a185: mov rsi, rcx
    rsi = v7698;

    // 0x18014a188: imul rsi, r11
    rsi = t39;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7806;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t40;

    // 0x18014a193: mov rcx, rsi
    rcx = v7806;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t41;

    // 0x18014a19a: shr rdx, cl
    rdx = t42;

    // 0x18014a19d: xor rdx, rsi
    rdx = t43;

    // 0x18014a1a0: imul rdx, r11
    rdx = t44;

    // 0x18014a1a4: xor rdx, rax
    rdx = t45;

    // 0x18014a1b1: imul rax, rdx
    rax = t46;

    // 0x18014a1bf: xor rcx, rax
    rcx = t47;

    // 0x18014a1d1: imul rdx, rax
    rdx = t48;

    // 0x18014a1df: xor rsi, rdx
    rsi = t49;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7861;

    // 0x18014a1ea: mov rax, r11
    rax = v7891;

    // 0x18014a1f0: div r8
    rax = t50;
    rdx = t51;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t52;
    *(uint8_t*)0x7fff001fee4e = t53;
    *(uint8_t*)0x7fff001fee4d = t54;
    *(uint8_t*)0x7fff001fee4c = t55;
    *(uint8_t*)0x7fff001fee4b = t56;
    *(uint8_t*)0x7fff001fee4a = t57;
    *(uint8_t*)0x7fff001fee49 = t58;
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
    *(uint8_t*)0x7fff001fee7f = t59;
    *(uint8_t*)0x7fff001fee7e = t60;
    *(uint8_t*)0x7fff001fee7d = t61;
    *(uint8_t*)0x7fff001fee7c = t62;
    *(uint8_t*)0x7fff001fee7b = t63;
    *(uint8_t*)0x7fff001fee7a = t64;
    *(uint8_t*)0x7fff001fee79 = t65;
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
    *(uint8_t*)0x7fff001fee27 = t66;
    *(uint8_t*)0x7fff001fee26 = t67;
    *(uint8_t*)0x7fff001fee25 = t68;
    *(uint8_t*)0x7fff001fee24 = t69;
    *(uint8_t*)0x7fff001fee23 = t70;
    *(uint8_t*)0x7fff001fee22 = t71;
    *(uint8_t*)0x7fff001fee21 = t72;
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
    *(uint8_t*)0x7fff001feebf = t73;
    *(uint8_t*)0x7fff001feebe = t74;
    *(uint8_t*)0x7fff001feebd = t75;
    *(uint8_t*)0x7fff001feebc = t76;
    *(uint8_t*)0x7fff001feebb = t77;
    *(uint8_t*)0x7fff001feeba = t78;
    *(uint8_t*)0x7fff001feeb9 = t79;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t80;
    *(uint8_t*)0x7fff001feec6 = t81;
    *(uint8_t*)0x7fff001feec5 = t82;
    *(uint8_t*)0x7fff001feec4 = t83;
    *(uint8_t*)0x7fff001feec3 = t84;
    *(uint8_t*)0x7fff001feec2 = t85;
    *(uint8_t*)0x7fff001feec1 = t86;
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
    *(uint8_t*)0x7fff001feee7 = t87;
    *(uint8_t*)0x7fff001feee6 = t88;
    *(uint8_t*)0x7fff001feee5 = t89;
    *(uint8_t*)0x7fff001feee4 = t90;
    *(uint8_t*)0x7fff001feee3 = t91;
    *(uint8_t*)0x7fff001feee2 = t92;
    *(uint8_t*)0x7fff001feee1 = t93;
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
    *(uint8_t*)0x7fff001feeff = t94;
    *(uint8_t*)0x7fff001feefe = t95;
    *(uint8_t*)0x7fff001feefd = t96;
    *(uint8_t*)0x7fff001feefc = t97;
    *(uint8_t*)0x7fff001feefb = t98;
    *(uint8_t*)0x7fff001feefa = t99;
    *(uint8_t*)0x7fff001feef9 = t100;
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
    *(uint8_t*)0x7fff001fef0f = t101;
    *(uint8_t*)0x7fff001fef0e = t102;
    *(uint8_t*)0x7fff001fef0d = t103;
    *(uint8_t*)0x7fff001fef0c = t104;
    *(uint8_t*)0x7fff001fef0b = t105;
    *(uint8_t*)0x7fff001fef0a = t106;
    *(uint8_t*)0x7fff001fef09 = t107;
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
    *(uint8_t*)0x7fff001fef37 = t108;
    *(uint8_t*)0x7fff001fef36 = t109;
    *(uint8_t*)0x7fff001fef35 = t110;
    *(uint8_t*)0x7fff001fef34 = t111;
    *(uint8_t*)0x7fff001fef33 = t112;
    *(uint8_t*)0x7fff001fef32 = t113;
    *(uint8_t*)0x7fff001fef31 = t114;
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
    *(uint8_t*)0x7fff001fef67 = t115;
    *(uint8_t*)0x7fff001fef66 = t116;
    *(uint8_t*)0x7fff001fef65 = t117;
    *(uint8_t*)0x7fff001fef64 = t118;
    *(uint8_t*)0x7fff001fef63 = t119;
    *(uint8_t*)0x7fff001fef62 = t120;
    *(uint8_t*)0x7fff001fef61 = t121;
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
    *(uint8_t*)0x7fff001fef7f = t122;
    *(uint8_t*)0x7fff001fef7e = t123;
    *(uint8_t*)0x7fff001fef7d = t124;
    *(uint8_t*)0x7fff001fef7c = t125;
    *(uint8_t*)0x7fff001fef7b = t126;
    *(uint8_t*)0x7fff001fef7a = t127;
    *(uint8_t*)0x7fff001fef79 = t128;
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
    *(uint8_t*)0x7fff001fefbf = t129;
    *(uint8_t*)0x7fff001fefbe = t130;
    *(uint8_t*)0x7fff001fefbd = t131;
    *(uint8_t*)0x7fff001fefbc = t132;
    *(uint8_t*)0x7fff001fefbb = t133;
    *(uint8_t*)0x7fff001fefba = t134;
    *(uint8_t*)0x7fff001fefb9 = t135;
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

    // 0x1803dddca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18152c33b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18152c34c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ea5508: push rbp
    *(uint8_t*)0x7fff001fee37 = t129;
    *(uint8_t*)0x7fff001fee36 = t130;
    *(uint8_t*)0x7fff001fee35 = t131;
    *(uint8_t*)0x7fff001fee34 = t132;
    *(uint8_t*)0x7fff001fee33 = t133;
    *(uint8_t*)0x7fff001fee32 = t134;
    *(uint8_t*)0x7fff001fee31 = t135;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ea5517: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x10;
    *(uint8_t*)0x7fff001feda6 = 0xaf;
    *(uint8_t*)0x7fff001feda5 = 0x58;
    *(uint8_t*)0x7fff001feda4 = 0xc7;
    *(uint8_t*)0x7fff001feda3 = 0xcf;
    *(uint8_t*)0x7fff001feda2 = 0x68;
    *(uint8_t*)0x7fff001feda1 = 0x87;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180ea552e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x66;
    *(uint8_t*)0x7fff001fedde = 0x6;
    *(uint8_t*)0x7fff001feddd = 0xf3;
    *(uint8_t*)0x7fff001feddc = 0x2c;
    *(uint8_t*)0x7fff001feddb = 0xed;
    *(uint8_t*)0x7fff001fedda = 0x8e;
    *(uint8_t*)0x7fff001fedd9 = 0xf1;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x180ea553f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t136;
    *(uint8_t*)0x7fff001fed0e = t137;
    *(uint8_t*)0x7fff001fed0d = t138;
    *(uint8_t*)0x7fff001fed0c = t139;
    *(uint8_t*)0x7fff001fed0b = t140;
    *(uint8_t*)0x7fff001fed0a = t141;
    *(uint8_t*)0x7fff001fed09 = t142;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x180ea5550: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa69c74cd3d0497c7;

    // 0x180ea5553: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ea5563: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa69c74cd3d0497c8;

    // 0x180ea5574: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x825090cd1b9e717;

    // 0x180ea5587: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x825090cd1b9e718;

    // 0x180ea559d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf83327d45ef3fbec;

    // 0x180ea55a9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t143;
    *(uint8_t*)0x7fff001fecf6 = t144;
    *(uint8_t*)0x7fff001fecf5 = t145;
    *(uint8_t*)0x7fff001fecf4 = t146;
    *(uint8_t*)0x7fff001fecf3 = t147;
    *(uint8_t*)0x7fff001fecf2 = t148;
    *(uint8_t*)0x7fff001fecf1 = t149;
    *(uint64_t*)0x7fff001fecf0 = v2930;

    // 0x180ea55ba: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf83327d45ef3fbeb;

    // 0x180ea55c2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t150;
    *(uint8_t*)0x7fff001fed1e = t151;
    *(uint8_t*)0x7fff001fed1d = t152;
    *(uint8_t*)0x7fff001fed1c = t153;
    *(uint8_t*)0x7fff001fed1b = t154;
    *(uint8_t*)0x7fff001fed1a = t155;
    *(uint8_t*)0x7fff001fed19 = t156;
    *(uint64_t*)0x7fff001fed18 = v2953;

    // 0x180ea55d7: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2909;

    // 0x180ea55de: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2990;

    // 0x180ea55f0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t157;
    *(uint8_t*)0x7fff001fed06 = t158;
    *(uint8_t*)0x7fff001fed05 = t159;
    *(uint8_t*)0x7fff001fed04 = t160;
    *(uint8_t*)0x7fff001fed03 = t161;
    *(uint8_t*)0x7fff001fed02 = t162;
    *(uint8_t*)0x7fff001fed01 = t163;
    *(uint64_t*)0x7fff001fed00 = v3014;

    // 0x180ea55ff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t164;
    *(uint8_t*)0x7fff001fedd6 = t165;
    *(uint8_t*)0x7fff001fedd5 = t166;
    *(uint8_t*)0x7fff001fedd4 = t167;
    *(uint8_t*)0x7fff001fedd3 = t168;
    *(uint8_t*)0x7fff001fedd2 = t169;
    *(uint8_t*)0x7fff001fedd1 = t170;
    *(uint64_t*)0x7fff001fedd0 = v3027;

    // 0x180ea5613: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t171;
    *(uint8_t*)0x7fff001fed26 = t172;
    *(uint8_t*)0x7fff001fed25 = t173;
    *(uint8_t*)0x7fff001fed24 = t174;
    *(uint8_t*)0x7fff001fed23 = t175;
    *(uint8_t*)0x7fff001fed22 = t176;
    *(uint8_t*)0x7fff001fed21 = t177;
    *(uint64_t*)0x7fff001fed20 = v3042;

    // 0x180ea5622: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3055;

    // 0x180ea562e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t178;
    *(uint8_t*)0x7fff001fecfe = t179;
    *(uint8_t*)0x7fff001fecfd = t180;
    *(uint8_t*)0x7fff001fecfc = t181;
    *(uint8_t*)0x7fff001fecfb = t182;
    *(uint8_t*)0x7fff001fecfa = t183;
    *(uint8_t*)0x7fff001fecf9 = t184;
    *(uint64_t*)0x7fff001fecf8 = v3068;

    // 0x180ea563d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3081;

    // 0x180ea564c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t185;
    *(uint8_t*)0x7fff001fed16 = t186;
    *(uint8_t*)0x7fff001fed15 = t187;
    *(uint8_t*)0x7fff001fed14 = t188;
    *(uint8_t*)0x7fff001fed13 = t189;
    *(uint8_t*)0x7fff001fed12 = t190;
    *(uint8_t*)0x7fff001fed11 = t191;
    *(uint64_t*)0x7fff001fed10 = v3094;

    // 0x180ea565b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3107;

    // 0x180ea5667: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t192;
    *(uint8_t*)0x7fff001fee16 = t193;
    *(uint8_t*)0x7fff001fee15 = t194;
    *(uint8_t*)0x7fff001fee14 = t195;
    *(uint8_t*)0x7fff001fee13 = t196;
    *(uint8_t*)0x7fff001fee12 = t197;
    *(uint8_t*)0x7fff001fee11 = t198;
    *(uint64_t*)0x7fff001fee10 = v3120;

    // 0x180ea5685: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea569f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea56da: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180ea56f7: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ea570c: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea5788: mov qword ptr [rdx + rax], r9
    *(uint64_t*)0x7fff001fece8 = v3508;

    // 0x180ea57ac: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xb1;
    *(uint8_t*)0x7fff001fed3e = 0x4;
    *(uint8_t*)0x7fff001fed3d = 0xc5;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0x69;
    *(uint8_t*)0x7fff001fed3a = 0xfb;
    *(uint8_t*)0x7fff001fed39 = 0xea;
    *(uint64_t*)0x7fff001fed38 = v3533;

    // 0x180ea57c3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t199;
    *(uint8_t*)0x7fff001fed46 = t200;
    *(uint8_t*)0x7fff001fed45 = t201;
    *(uint8_t*)0x7fff001fed44 = t202;
    *(uint8_t*)0x7fff001fed43 = t203;
    *(uint8_t*)0x7fff001fed42 = t204;
    *(uint8_t*)0x7fff001fed41 = t205;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x180ea57e9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xca;
    *(uint8_t*)0x7fff001fed2e = 0x49;
    *(uint8_t*)0x7fff001fed2d = 0xc3;
    *(uint8_t*)0x7fff001fed2c = 0x77;
    *(uint8_t*)0x7fff001fed2b = 0xda;
    *(uint8_t*)0x7fff001fed2a = 0x1;
    *(uint8_t*)0x7fff001fed29 = 0x1a;
    *(uint64_t*)0x7fff001fed28 = v3615;

    // 0x180ea57f3: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fece8 = v3634;

    // 0x180ea584e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v3012;

    // 0x180ea5879: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xf;
    *(uint8_t*)0x7fff001fedbe = 0x17;
    *(uint8_t*)0x7fff001fedbd = 0x79;
    *(uint8_t*)0x7fff001fedbc = 0x39;
    *(uint8_t*)0x7fff001fedbb = 0x24;
    *(uint8_t*)0x7fff001fedba = 0xea;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3808;

    // 0x180ea589a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x7a;
    *(uint8_t*)0x7fff001fedce = 0xaf;
    *(uint8_t*)0x7fff001fedcd = 0xaa;
    *(uint8_t*)0x7fff001fedcc = 0x63;
    *(uint8_t*)0x7fff001fedcb = 0xef;
    *(uint8_t*)0x7fff001fedca = 0xf1;
    *(uint8_t*)0x7fff001fedc9 = 0x35;
    *(uint64_t*)0x7fff001fedc8 = v3845;

    // 0x180ea595e: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x76;
    *(uint8_t*)0x7fff001fed4e = 0x38;
    *(uint8_t*)0x7fff001fed4d = 0xac;
    *(uint8_t*)0x7fff001fed4c = 0x50;
    *(uint8_t*)0x7fff001fed4b = 0x8b;
    *(uint8_t*)0x7fff001fed4a = 0x74;
    *(uint8_t*)0x7fff001fed49 = 0x49;
    *(uint64_t*)0x7fff001fed48 = v4051;

    // 0x180ea5995: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3998;

    // 0x180ea59ab: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
    *(uint64_t*)0x7fff001fee20 = v4174;

    // 0x180ea5a36: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3945;

    // 0x180ea5af9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xd5;
    *(uint8_t*)0x7fff001fed56 = 0xfb;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x4d;
    *(uint8_t*)0x7fff001fed53 = 0x25;
    *(uint8_t*)0x7fff001fed52 = 0x9f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v4568;

    // 0x180ea5b18: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4618;

    // 0x180ea5b4b: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fecef = 0xd5;
    *(uint8_t*)0x7fff001fecee = 0xfb;
    *(uint8_t*)0x7fff001feced = 0xb6;
    *(uint8_t*)0x7fff001fecec = 0x4d;
    *(uint8_t*)0x7fff001feceb = 0x25;
    *(uint8_t*)0x7fff001fecea = 0x9f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v4587;

    // 0x180ea5b6b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4718;

    // 0x180ea5ba8: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x180320a2f = 0x0;
    *(uint8_t*)0x180320a2e = 0x0;
    *(uint8_t*)0x180320a2d = 0x0;
    *(uint8_t*)0x180320a2c = 0x0;
    *(uint8_t*)0x180320a2b = 0x0;
    *(uint8_t*)0x180320a2a = 0x0;
    *(uint8_t*)0x180320a29 = 0x0;
    *(uint64_t*)0x180320a28 = v4156;

    // 0x180ea5bc2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x85703473fa3be688;

    // 0x180ea5bdf: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xd5;
    *(uint8_t*)0x7fff001fed5e = 0xfb;
    *(uint8_t*)0x7fff001fed5d = 0xb6;
    *(uint8_t*)0x7fff001fed5c = 0x4d;
    *(uint8_t*)0x7fff001fed5b = 0x25;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v4843;

    // 0x180ea5bf6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4860;

    // 0x180ea5c08: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4877;

    // 0x180ea5cc8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5096;

    // 0x180ea5cf3: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4943;

    // 0x180ea5d2c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf9e72d4931fd7d5;

    // 0x180ea5e47: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5547;

    // 0x180ea5e68: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xd5;
    *(uint8_t*)0x7fff001fed6e = 0xfb;
    *(uint8_t*)0x7fff001fed6d = 0xb6;
    *(uint8_t*)0x7fff001fed6c = 0x4d;
    *(uint8_t*)0x7fff001fed6b = 0x25;
    *(uint8_t*)0x7fff001fed6a = 0x9f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v5450;

    // 0x180ea5e9d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdd396d3a77948c9d;

    // 0x180ea5ed4: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5712;

    // 0x180ea5ee5: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x13;
    *(uint8_t*)0x7fff001fedf6 = 0xad;
    *(uint8_t*)0x7fff001fedf5 = 0x6b;
    *(uint8_t*)0x7fff001fedf4 = 0x4b;
    *(uint8_t*)0x7fff001fedf3 = 0x3a;
    *(uint8_t*)0x7fff001fedf2 = 0xc4;
    *(uint8_t*)0x7fff001fedf1 = 0x5;
    *(uint64_t*)0x7fff001fedf0 = v5743;

    // 0x180ea5fcd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6011;

    // 0x180ea601d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfb149892c3f0234d;

    // 0x180ea605c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x7d;
    *(uint8_t*)0x7fff001fedfe = 0xa3;
    *(uint8_t*)0x7fff001fedfd = 0x82;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x65;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v6185;

    // 0x180ea609a: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6167;

    // 0x180ea60a4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x55;
    *(uint8_t*)0x7fff001fed9e = 0x95;
    *(uint8_t*)0x7fff001fed9d = 0xca;
    *(uint8_t*)0x7fff001fed9c = 0x63;
    *(uint8_t*)0x7fff001fed9b = 0x14;
    *(uint8_t*)0x7fff001fed9a = 0xfd;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v6290;

    // 0x180ea60d5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xac;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0x32;
    *(uint8_t*)0x7fff001fed8c = 0xd4;
    *(uint8_t*)0x7fff001fed8b = 0xc5;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x7c;
    *(uint64_t*)0x7fff001fed88 = v6331;

    // 0x180ea60f0: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6364;

    // 0x180ea612e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6438;

    // 0x180ea6146: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6471;

    // 0x180ea6150: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6486;

    // 0x180ea61c0: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = 0x55;
    *(uint8_t*)0x7fff001fee46 = 0x95;
    *(uint8_t*)0x7fff001fee45 = 0xca;
    *(uint8_t*)0x7fff001fee44 = 0x63;
    *(uint8_t*)0x7fff001fee43 = 0x14;
    *(uint8_t*)0x7fff001fee42 = 0xfd;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v6298;

    // 0x180ea61c3: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t213;
    *(uint8_t*)0x7fff001fee7e = t214;
    *(uint8_t*)0x7fff001fee7d = t215;
    *(uint8_t*)0x7fff001fee7c = t216;
    *(uint8_t*)0x7fff001fee7b = t217;
    *(uint8_t*)0x7fff001fee7a = t218;
    *(uint8_t*)0x7fff001fee79 = t219;
    *(uint64_t*)0x7fff001fee78 = v6644;

    // 0x180ea626e: mov qword ptr [r8 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t220;
    *(uint8_t*)0x7fff001feebe = t221;
    *(uint8_t*)0x7fff001feebd = t222;
    *(uint8_t*)0x7fff001feebc = t223;
    *(uint8_t*)0x7fff001feebb = t224;
    *(uint8_t*)0x7fff001feeba = t225;
    *(uint8_t*)0x7fff001feeb9 = t226;
    *(uint64_t*)0x7fff001feeb8 = v6860;

    // 0x180ea628a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t227;
    *(uint8_t*)0x7fff001fedd6 = t228;
    *(uint8_t*)0x7fff001fedd5 = t229;
    *(uint8_t*)0x7fff001fedd4 = t230;
    *(uint8_t*)0x7fff001fedd3 = t231;
    *(uint8_t*)0x7fff001fedd2 = t232;
    *(uint8_t*)0x7fff001fedd1 = t233;
    *(uint64_t*)0x7fff001fedd0 = v6895;

    // 0x180ea6315: mov qword ptr [r14 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7084;

    // 0x180ea6340: mov qword ptr [r14 + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t234;
    *(uint8_t*)0x7fff001feee6 = t235;
    *(uint8_t*)0x7fff001feee5 = t236;
    *(uint8_t*)0x7fff001feee4 = t237;
    *(uint8_t*)0x7fff001feee3 = t238;
    *(uint8_t*)0x7fff001feee2 = t239;
    *(uint8_t*)0x7fff001feee1 = t240;
    *(uint64_t*)0x7fff001feee0 = v7137;

    // 0x180ea63ba: mov qword ptr [r14 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v7302;

    // 0x180ea63c1: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
    *(uint64_t*)0x7fff001fef30 = v6802;

    // 0x180ea6476: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7520;

    // 0x180ea6498: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x24;
    *(uint8_t*)0x7fff001fefde = 0x9;
    *(uint8_t*)0x7fff001fefdd = 0x3a;
    *(uint8_t*)0x7fff001fefdc = 0x36;
    *(uint8_t*)0x7fff001fefdb = 0x5a;
    *(uint8_t*)0x7fff001fefda = 0x45;
    *(uint8_t*)0x7fff001fefd9 = 0x4b;
    *(uint64_t*)0x7fff001fefd8 = v7559;

    // 0x180399af1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x180399af6;

    // 0x180399afe: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x180399b03;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t248;
    *(uint8_t*)0x7fff001feff6 = t249;
    *(uint8_t*)0x7fff001feff5 = t250;
    *(uint8_t*)0x7fff001feff4 = t251;
    *(uint8_t*)0x7fff001feff3 = t252;
    *(uint8_t*)0x7fff001feff2 = t253;
    *(uint8_t*)0x7fff001feff1 = t254;
    *(uint64_t*)0x7fff001feff0 = v7726;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t255;
    *(uint8_t*)0x7fff001fefee = t256;
    *(uint8_t*)0x7fff001fefed = t257;
    *(uint8_t*)0x7fff001fefec = t258;
    *(uint8_t*)0x7fff001fefeb = t259;
    *(uint8_t*)0x7fff001fefea = t260;
    *(uint8_t*)0x7fff001fefe9 = t261;
    *(uint64_t*)0x7fff001fefe8 = v7684;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t262;
    *(uint8_t*)0x7fff001fefe6 = t263;
    *(uint8_t*)0x7fff001fefe5 = t264;
    *(uint8_t*)0x7fff001fefe4 = t265;
    *(uint8_t*)0x7fff001fefe3 = t266;
    *(uint8_t*)0x7fff001fefe2 = t267;
    *(uint8_t*)0x7fff001fefe1 = t268;
    *(uint64_t*)0x7fff001fefe0 = v7718;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7712;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t269;
```
