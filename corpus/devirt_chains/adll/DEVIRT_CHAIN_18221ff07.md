# Devirtualized pseudocode — chain adll_18221ff07

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221ff07` |
| seed | `0x8d4539ec12f9302` |
| insns_emulated | `1024` |
| expected_insns | `933` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 919 |
| raw mem_writes | 1091 |
| stmts after lifting | 2010 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x97e97a2581e7ab9a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2846)
    t2 = (v3687 - v2846)
    t3 = (v4400 - v2846)
    t4 = (v2846 - v4398)
    t5 = (v4425 - v4418)
    t6 = (v4443 + v4435)
    t7 = (v4453 + v4418)
    t8 = (v4467 - v4457)
    t9 = (v4482 + v4474)
   t10 = (v4498 - v4457)
   t11 = (v4505 - v4492)
   t12 = (v4521 + v4513)
   t13 = (v4457 + v4433)
   t14 = (v4531 + v4492)
   t15 = (v4539 + v4547)
   t16 = (v6328 - v6326)
   t17 = (v6330 - v6319)
   t18 = (v6346 + v6338)
   t19 = (v6571 + v6565)
   t20 = (v6624 - v6622)
   t21 = (v6642 - v6622)
   t22 = (v6622 + v6664)
   t23 = (v6626 - v6664)
   t24 = -(v6664)
   t25 = (v6672 + v6696)
   t26 = (v6680 - v6696)
   t27 = (v6739 - v6741)
   t28 = (v6743 - v6358)
   t29 = (v6759 + v6751)
   t30 = (v6769 + v6783)
   t31 = (v6812 - v6846)
   t32 = (v6862 - v6878)
   t33 = (v6921 - v6923)
   t34 = (v6933 + v6925)
   t35 = (v6935 - v6979)
   t36 = (v7007 - v7025)
   t37 = (v7037 - v7055)
   t38 = (v7100 - v7102)
   t39 = (v7118 - v7102)
   t40 = (v7102 + v7140)
   t41 = (v7104 - v7140)
   t42 = -(v7140)
   t43 = (v7148 + v7172)
   t44 = (v7156 - v7172)
   t45 = (v7720 * v7718)
   t46 = (v7726 >> 0x20)
   t47 = (v7735 >> 0x3c)
   t48 = (v7728 >> (zext<64>(extract<7:0>(v7737)) & 0x3f))
   t49 = (v7744 ^ v7722)
   t50 = (v7751 * v7718)
   t51 = (v7758 ^ v7610)
   t52 = (v7769 * v7762)
   t53 = (v7775 ^ v7771)
   t54 = (v7762 * v7792)
   t55 = (v7798 ^ v7794)
   t56 = (v7817 * v7716)
   t57 = extract<127:64>((zext<?>(v7817) * 0x1111c872))
   t58 = extract<63:0>(bvudiv(concat(v7820, v7819), 0x0))
   t59 = extract<63:0>(bvurem(concat(v7820, v7819), 0x0))
   t60 = extract<63:56>(v2056)
   t61 = extract<55:48>(v2056)
   t62 = extract<47:40>(v2056)
   t63 = extract<39:32>(v2056)
   t64 = extract<31:24>(v2056)
   t65 = extract<23:16>(v2056)
   t66 = extract<15:8>(v2056)
   t67 = extract<63:56>(v2055)
   t68 = extract<55:48>(v2055)
   t69 = extract<47:40>(v2055)
   t70 = extract<39:32>(v2055)
   t71 = extract<31:24>(v2055)
   t72 = extract<23:16>(v2055)
   t73 = extract<15:8>(v2055)
   t74 = extract<63:56>(v2049)
   t75 = extract<55:48>(v2049)
   t76 = extract<47:40>(v2049)
   t77 = extract<39:32>(v2049)
   t78 = extract<31:24>(v2049)
   t79 = extract<23:16>(v2049)
   t80 = extract<15:8>(v2049)
   t81 = extract<63:56>(v2053)
   t82 = extract<55:48>(v2053)
   t83 = extract<47:40>(v2053)
   t84 = extract<39:32>(v2053)
   t85 = extract<31:24>(v2053)
   t86 = extract<23:16>(v2053)
   t87 = extract<15:8>(v2053)
   t88 = extract<63:56>(v2054)
   t89 = extract<55:48>(v2054)
   t90 = extract<47:40>(v2054)
   t91 = extract<39:32>(v2054)
   t92 = extract<31:24>(v2054)
   t93 = extract<23:16>(v2054)
   t94 = extract<15:8>(v2054)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2059)
  t103 = extract<55:48>(v2059)
  t104 = extract<47:40>(v2059)
  t105 = extract<39:32>(v2059)
  t106 = extract<31:24>(v2059)
  t107 = extract<23:16>(v2059)
  t108 = extract<15:8>(v2059)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2057)
  t117 = extract<55:48>(v2057)
  t118 = extract<47:40>(v2057)
  t119 = extract<39:32>(v2057)
  t120 = extract<31:24>(v2057)
  t121 = extract<23:16>(v2057)
  t122 = extract<15:8>(v2057)
  t123 = extract<63:56>(v2048)
  t124 = extract<55:48>(v2048)
  t125 = extract<47:40>(v2048)
  t126 = extract<39:32>(v2048)
  t127 = extract<31:24>(v2048)
  t128 = extract<23:16>(v2048)
  t129 = extract<15:8>(v2048)
  t130 = extract<63:56>(v2051)
  t131 = extract<55:48>(v2051)
  t132 = extract<47:40>(v2051)
  t133 = extract<39:32>(v2051)
  t134 = extract<31:24>(v2051)
  t135 = extract<23:16>(v2051)
  t136 = extract<15:8>(v2051)
  t137 = extract<63:56>(v2805)
  t138 = extract<55:48>(v2805)
  t139 = extract<47:40>(v2805)
  t140 = extract<39:32>(v2805)
  t141 = extract<31:24>(v2805)
  t142 = extract<23:16>(v2805)
  t143 = extract<15:8>(v2805)
  t144 = extract<63:56>(v2831)
  t145 = extract<55:48>(v2831)
  t146 = extract<47:40>(v2831)
  t147 = extract<39:32>(v2831)
  t148 = extract<31:24>(v2831)
  t149 = extract<23:16>(v2831)
  t150 = extract<15:8>(v2831)
  t151 = extract<63:56>(v2894)
  t152 = extract<55:48>(v2894)
  t153 = extract<47:40>(v2894)
  t154 = extract<39:32>(v2894)
  t155 = extract<31:24>(v2894)
  t156 = extract<23:16>(v2894)
  t157 = extract<15:8>(v2894)
  t158 = extract<63:56>(v2947)
  t159 = extract<55:48>(v2947)
  t160 = extract<47:40>(v2947)
  t161 = extract<39:32>(v2947)
  t162 = extract<31:24>(v2947)
  t163 = extract<23:16>(v2947)
  t164 = extract<15:8>(v2947)
  t165 = extract<63:56>(v2960)
  t166 = extract<55:48>(v2960)
  t167 = extract<47:40>(v2960)
  t168 = extract<39:32>(v2960)
  t169 = extract<31:24>(v2960)
  t170 = extract<23:16>(v2960)
  t171 = extract<15:8>(v2960)
  t172 = extract<63:56>(v2973)
  t173 = extract<55:48>(v2973)
  t174 = extract<47:40>(v2973)
  t175 = extract<39:32>(v2973)
  t176 = extract<31:24>(v2973)
  t177 = extract<23:16>(v2973)
  t178 = extract<15:8>(v2973)
  t179 = extract<63:56>(v2986)
  t180 = extract<55:48>(v2986)
  t181 = extract<47:40>(v2986)
  t182 = extract<39:32>(v2986)
  t183 = extract<31:24>(v2986)
  t184 = extract<23:16>(v2986)
  t185 = extract<15:8>(v2986)
  t186 = extract<63:56>(v3012)
  t187 = extract<55:48>(v3012)
  t188 = extract<47:40>(v3012)
  t189 = extract<39:32>(v3012)
  t190 = extract<31:24>(v3012)
  t191 = extract<23:16>(v3012)
  t192 = extract<15:8>(v3012)
  t193 = extract<63:56>(v3025)
  t194 = extract<55:48>(v3025)
  t195 = extract<47:40>(v3025)
  t196 = extract<39:32>(v3025)
  t197 = extract<31:24>(v3025)
  t198 = extract<23:16>(v3025)
  t199 = extract<15:8>(v3025)
  t200 = extract<63:56>(v4551)
  t201 = extract<55:48>(v4551)
  t202 = extract<47:40>(v4551)
  t203 = extract<39:32>(v4551)
  t204 = extract<31:24>(v4551)
  t205 = extract<23:16>(v4551)
  t206 = extract<15:8>(v4551)
  t207 = extract<63:56>(v6579)
  t208 = extract<55:48>(v6579)
  t209 = extract<47:40>(v6579)
  t210 = extract<39:32>(v6579)
  t211 = extract<31:24>(v6579)
  t212 = extract<23:16>(v6579)
  t213 = extract<15:8>(v6579)
  t214 = extract<63:56>(v6720)
  t215 = extract<55:48>(v6720)
  t216 = extract<47:40>(v6720)
  t217 = extract<39:32>(v6720)
  t218 = extract<31:24>(v6720)
  t219 = extract<23:16>(v6720)
  t220 = extract<15:8>(v6720)
  t221 = extract<63:56>(v6791)
  t222 = extract<55:48>(v6791)
  t223 = extract<47:40>(v6791)
  t224 = extract<39:32>(v6791)
  t225 = extract<31:24>(v6791)
  t226 = extract<23:16>(v6791)
  t227 = extract<15:8>(v6791)
  t228 = extract<63:56>(v7196)
  t229 = extract<55:48>(v7196)
  t230 = extract<47:40>(v7196)
  t231 = extract<39:32>(v7196)
  t232 = extract<31:24>(v7196)
  t233 = extract<23:16>(v7196)
  t234 = extract<15:8>(v7196)
  t235 = extract<63:56>(v7646)
  t236 = extract<55:48>(v7646)
  t237 = extract<47:40>(v7646)
  t238 = extract<39:32>(v7646)
  t239 = extract<31:24>(v7646)
  t240 = extract<23:16>(v7646)
  t241 = extract<15:8>(v7646)
  t242 = extract<63:56>(v7636)
  t243 = extract<55:48>(v7636)
  t244 = extract<47:40>(v7636)
  t245 = extract<39:32>(v7636)
  t246 = extract<31:24>(v7636)
  t247 = extract<23:16>(v7636)
  t248 = extract<15:8>(v7636)
  t249 = extract<63:56>(v7602)
  t250 = extract<55:48>(v7602)
  t251 = extract<47:40>(v7602)
  t252 = extract<39:32>(v7602)
  t253 = extract<31:24>(v7602)
  t254 = extract<23:16>(v7602)
  t255 = extract<15:8>(v7602)
  t256 = (v7658 & v7777)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822db879: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822d1a95: mov rbp, rsp
    rbp = v2770;

    // 0x1822d1a9f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822d1aa7: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822d1ab9: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1822d1ac5: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1822d1ad4: sub r9, rdi
    r9 = t1;

    // 0x1822d1aff: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822d1b28: imul r9, rax
    r9 = v2848;

    // 0x1822d1b2c: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822d1b35: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822d1b41: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x1822d1b50: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822d1b5f: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x1822d1b6b: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x1822d1b7a: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x1822d1b89: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x1822d1b95: mov rdx, qword ptr [r12 + 0x190]
    rdx = v2652;

    // 0x1822d1bab: mov rbx, r9
    rbx = v3053;

    // 0x1822d1bb8: mov r14, r9
    r14 = v3053;

    // 0x1822d1bca: or r14, r10
    r14 = v3068;

    // 0x1822d1bcd: mov rbx, rdi
    rbx = v2846;

    // 0x1822d1bd3: imul rbx, r15
    rbx = v3116;

    // 0x1822d1bf4: mov r13, r9
    r13 = v3053;

    // 0x1822d1c0f: or r14, r13
    r14 = v3160;

    // 0x1822d1c15: mov r13, r9
    r13 = v3053;

    // 0x1822d1c3d: or r12, r13
    r12 = v3260;

    // 0x1822d1c40: mov rax, r9
    rax = v3053;

    // 0x1822d1c56: btr r12, 0x3f
    r12 = v3281;

    // 0x1822d1c5e: add r12, rax
    r12 = v3326;

    // 0x1822d1c61: imul r12, r8
    r12 = v3334;

    // 0x1822d1c99: add r14, r9
    r14 = v3404;

    // 0x1822d1cad: mov r12, rsi
    r12 = v2844;

    // 0x1822d1cd0: imul rcx, r8
    rcx = v3460;

    // 0x1822d1d07: imul rbx, r10
    rbx = v3499;

    // 0x1822d1d47: imul r9, r8
    r9 = v3599;

    // 0x1822d1d82: imul r11, r10
    r11 = v3649;

    // 0x1822d1d89: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x1822d1d8d: sub rcx, rdi
    rcx = t2;

    // 0x1822d1d90: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2930;

    // 0x1822d1d94: imul rcx, rsi
    rcx = v3689;

    // 0x1822d1da9: mov rcx, rdi
    rcx = v2846;

    // 0x1822d1dbf: imul r9, r15
    r9 = v3743;

    // 0x1822d1de3: imul rcx, r8
    rcx = v3782;

    // 0x1822d1e14: imul r11, r10
    r11 = v3821;

    // 0x1822d1e38: mov rbx, rcx
    rbx = v3870;

    // 0x1822d1e7a: mov rax, rcx
    rax = v3909;

    // 0x1822d1e7d: imul rax, r8
    rax = v3966;

    // 0x1822d1e81: mov rcx, r11
    rcx = v3947;

    // 0x1822d1e87: imul rcx, r10
    rcx = v3974;

    // 0x1822d1e8b: mov r14, r10
    r14 = v3363;

    // 0x1822d1ee0: imul r9, r15
    r9 = v4066;

    // 0x1822d1f04: imul rcx, r8
    rcx = v4105;

    // 0x1822d1f2e: imul r11, r10
    r11 = v4144;

    // 0x1822d1f42: mov r10, qword ptr [rbp - 0x20]
    r10 = v3038;

    // 0x1822d1f46: mov rax, r10
    rax = v4189;

    // 0x1822d1f87: mov rdx, rax
    rdx = v4243;

    // 0x1822d1f9b: mov rax, rcx
    rax = v4203;

    // 0x1822d1f9e: imul rax, r15
    rax = v4283;

    // 0x1822d1fa2: mov rcx, r11
    rcx = v4264;

    // 0x1822d1fbb: imul rbx, r8
    rbx = v4299;

    // 0x1822d1fd2: add rax, rbx
    rax = v4324;

    // 0x1822d1fd9: imul rcx, r14
    rcx = v4338;

    // 0x1822d1fee: mov rcx, qword ptr [rbp - 8]
    rcx = v2947;

    // 0x1822d1ff2: mov rax, rcx
    rax = v4398;

    // 0x1822d1ff5: sub rax, rdi
    rax = t3;

    // 0x1822d1ff8: imul rax, rsi
    rax = v4402;

    // 0x1822d1ffc: mov r13, qword ptr [rax + rdi]
    r13 = v3679;

    // 0x1822d200d: sub rdi, rcx
    rdi = t4;

    // 0x1822d2010: mov rsi, rcx
    rsi = v4398;

    // 0x1822d2013: sub rdi, rax
    rdi = t5;

    // 0x1822d2020: add rdx, rdi
    rdx = t6;

    // 0x1822d2023: imul rdx, r15
    rdx = v4445;

    // 0x1822d2027: add rdx, rax
    rdx = t7;

    // 0x1822d2037: sub rax, rdx
    rax = t8;

    // 0x1822d2044: add rcx, rax
    rcx = t9;

    // 0x1822d2047: imul rcx, r8
    rcx = v4484;

    // 0x1822d2058: sub rax, rdx
    rax = t10;

    // 0x1822d205b: sub rax, rcx
    rax = t11;

    // 0x1822d2068: add rdi, rax
    rdi = t12;

    // 0x1822d206b: add rdx, rsi
    rdx = t13;

    // 0x1822d206e: add rdx, rcx
    rdx = t14;

    // 0x1822d2071: imul rdi, r14
    rdi = v4523;

    // 0x1822d2075: add rdx, rdi
    rdx = t15;

    // 0x1822d2086: mov r11, r13
    r11 = v4414;

    // 0x1822d2090: mov rcx, r11
    rcx = v4581;

    // 0x1822d2097: mov r9, r11
    r9 = v4581;

    // 0x1822d20ab: mov rbx, r13
    rbx = v4414;

    // 0x1822d20b5: mov rcx, rbx
    rcx = v4621;

    // 0x1822d20bc: mov rdx, rbx
    rdx = v4621;

    // 0x1822d20de: mov r11, r13
    r11 = v4414;

    // 0x1822d20e8: mov rcx, r11
    rcx = v4683;

    // 0x1822d20ef: mov rdi, r11
    rdi = v4683;

    // 0x1822d210d: mov r11, r13
    r11 = v4414;

    // 0x1822d2117: mov rcx, r11
    rcx = v4741;

    // 0x1822d211e: mov rbx, r11
    rbx = v4741;

    // 0x1822d2125: shr rbx, cl
    rbx = v4756;

    // 0x1822d2175: mov r11, r13
    r11 = v4414;

    // 0x1822d217f: mov rcx, r11
    rcx = v4861;

    // 0x1822d2186: mov r14, r11
    r14 = v4861;

    // 0x1822d21b7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x1822d21bb: mov r9, rdx
    r9 = v4929;

    // 0x1822d21c5: mov rcx, r9
    rcx = v4940;

    // 0x1822d21cc: mov r11, r9
    r11 = v4940;

    // 0x1822d21f0: mov rbx, rdx
    rbx = v4929;

    // 0x1822d21fa: mov rcx, rbx
    rcx = v5009;

    // 0x1822d2201: mov r9, rbx
    r9 = v5009;

    // 0x1822d221f: mov rbx, rdx
    rbx = v4929;

    // 0x1822d2229: mov rcx, rbx
    rcx = v5067;

    // 0x1822d2230: mov r14, rbx
    r14 = v5067;

    // 0x1822d226b: mov r11, rdx
    r11 = v4929;

    // 0x1822d2275: mov rcx, r11
    rcx = v5150;

    // 0x1822d227c: mov r14, r11
    r14 = v5150;

    // 0x1822d22b5: sub r11, rdi
    r11 = v5230;

    // 0x1822d22b8: imul r11, rcx
    r11 = v5232;

    // 0x1822d22cf: mov r15, rsi
    r15 = v5259;

    // 0x1822d22e0: mov rbx, rdx
    rbx = v4929;

    // 0x1822d22ea: mov rcx, rbx
    rcx = v5290;

    // 0x1822d22f1: mov r14, rbx
    r14 = v5290;

    // 0x1822d2305: add r11, rdi
    r11 = v5240;

    // 0x1822d231c: add rsi, r11
    rsi = v5337;

    // 0x1822d2329: mov r11, r13
    r11 = v4414;

    // 0x1822d2333: mov rcx, r11
    rcx = v5386;

    // 0x1822d233a: mov rdi, r11
    rdi = v5386;

    // 0x1822d234e: mov r14, r13
    r14 = v4414;

    // 0x1822d2358: mov rcx, r14
    rcx = v5426;

    // 0x1822d235f: mov r15, r14
    r15 = v5426;

    // 0x1822d2391: mov rbx, r13
    rbx = v4414;

    // 0x1822d239b: mov rcx, rbx
    rcx = v5504;

    // 0x1822d23a2: mov r14, rbx
    r14 = v5504;

    // 0x1822d23dd: imul r11, rdx
    r11 = v5571;

    // 0x1822d23f1: mov r14, r13
    r14 = v4414;

    // 0x1822d23ff: mov rcx, r14
    rcx = v5627;

    // 0x1822d2406: mov r15, r14
    r15 = v5627;

    // 0x1822d2439: mov r14, r13
    r14 = v4414;

    // 0x1822d2443: mov rcx, r14
    rcx = v5711;

    // 0x1822d244a: mov r8, r14
    r8 = v5711;

    // 0x1822d2477: mov r14, r10
    r14 = v4189;

    // 0x1822d247a: xor r14, rbx
    r14 = v5794;

    // 0x1822d2481: mov rcx, r14
    rcx = v5805;

    // 0x1822d2488: mov r9, r14
    r9 = v5805;

    // 0x1822d24b0: mov r14, r10
    r14 = v4189;

    // 0x1822d24b3: xor r14, rbx
    r14 = v5855;

    // 0x1822d24ba: mov rcx, r14
    rcx = v5866;

    // 0x1822d24c1: mov r8, r14
    r8 = v5866;

    // 0x1822d24ec: mov r14, r10
    r14 = v4189;

    // 0x1822d24ef: xor r14, r9
    r14 = v5922;

    // 0x1822d24f6: mov rcx, r14
    rcx = v5933;

    // 0x1822d24fd: mov r15, r14
    r15 = v5933;

    // 0x1822d2525: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3986;

    // 0x1822d252c: lea r9, [r11 + rdi]
    r9 = v5592;

    // 0x1822d2548: imul r13, rax
    r13 = v6016;

    // 0x1822d255c: mov rax, r10
    rax = v4189;

    // 0x1822d255f: xor rax, r14
    rax = v6050;

    // 0x1822d2566: mov rcx, rax
    rcx = v6061;

    // 0x1822d256d: mov r15, rax
    r15 = v6061;

    // 0x1822d259a: mov rcx, qword ptr [rbp - 8]
    rcx = v4551;

    // 0x1822d25af: mov rbx, rcx
    rbx = v6137;

    // 0x1822d25c0: xor r10, rax
    r10 = v6157;

    // 0x1822d25c7: mov rcx, r10
    rcx = v6166;

    // 0x1822d25ce: mov rdx, r10
    rdx = v6166;

    // 0x1822d25e6: mov rax, rdx
    rax = v6206;

    // 0x1822d25ef: sub rax, rdi
    rax = v6234;

    // 0x1822d261a: add rax, rcx
    rax = v6286;

    // 0x1822d262e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2999;

    // 0x1822d2632: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x1822d2636: sub rax, rcx
    rax = t16;

    // 0x1822d2639: sub rax, r11
    rax = t17;

    // 0x1822d2646: add r8, rax
    r8 = t18;

    // 0x1822d266c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5742;

    // 0x1822d2670: mov rax, rbx
    rax = v6404;

    // 0x1822d2673: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5579;

    // 0x1822d2677: or rax, rcx
    rax = v6408;

    // 0x1822d2688: mov rax, qword ptr [rbp - 0x88]
    rax = v4969;

    // 0x1822d269d: add rsi, rdi
    rsi = v6436;

    // 0x1822d26a0: mov r9, qword ptr [rbp - 0x80]
    r9 = v5212;

    // 0x1822d26a4: imul rsi, r9
    rsi = v6438;

    // 0x1822d26bc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5259;

    // 0x1822d26c8: sub rdi, r10
    rdi = v6463;

    // 0x1822d26d8: imul r10, rcx
    r10 = v6508;

    // 0x1822d26e0: mov r10, rcx
    r10 = v6408;

    // 0x1822d26e7: or r10, rbx
    r10 = v6533;

    // 0x1822d26ee: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6137;

    // 0x1822d26f2: or r13, rcx
    r13 = v6549;

    // 0x1822d26f5: or r13, r10
    r13 = v6540;

    // 0x1822d26f8: imul r8, r13
    r8 = v6348;

    // 0x1822d2709: add r12, r8
    r12 = t19;

    // 0x1822d270c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x1822d2713: mov r8, qword ptr [rbp - 8]
    r8 = v6298;

    // 0x1822d271e: mov r8, rsi
    r8 = v6481;

    // 0x1822d2721: or r8, r9
    r8 = v6446;

    // 0x1822d2724: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x1822d2728: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2894;

    // 0x1822d272f: sub rsi, rdx
    rsi = t20;

    // 0x1822d2732: mov r12, rax
    r12 = v6430;

    // 0x1822d2735: mov r9, rax
    r9 = v6430;

    // 0x1822d273c: mov rax, qword ptr [rbp - 0xf0]
    rax = v2973;

    // 0x1822d2743: sub rax, rdx
    rax = t21;

    // 0x1822d2746: sub rax, r12
    rax = v6644;

    // 0x1822d2749: imul rax, r8
    rax = v6652;

    // 0x1822d274d: add rax, r12
    rax = v6660;

    // 0x1822d2750: add rdx, rax
    rdx = t22;

    // 0x1822d2753: sub rsi, rax
    rsi = t23;

    // 0x1822d2756: neg rax
    rax = t24;

    // 0x1822d2759: imul rax, r10
    rax = v6688;

    // 0x1822d275d: add rdx, rax
    rdx = t25;

    // 0x1822d2760: sub rsi, rax
    rsi = t26;

    // 0x1822d2767: add rsi, rdx
    rsi = v6700;

    // 0x1822d276e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2831;

    // 0x1822d2775: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2999;

    // 0x1822d2779: sub rdx, rsi
    rdx = t27;

    // 0x1822d277c: sub rdx, r15
    rdx = t28;

    // 0x1822d2789: add r12, rdx
    r12 = t29;

    // 0x1822d278c: imul r12, r13
    r12 = v6761;

    // 0x1822d27a0: add r12, r13
    r12 = t30;

    // 0x1822d27a7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2960;

    // 0x1822d27ae: sub rdx, r14
    rdx = v6810;

    // 0x1822d27b1: mov r15, r9
    r15 = v6636;

    // 0x1822d27b8: sub r13, r14
    r13 = v6783;

    // 0x1822d27bb: sub r13, r15
    r13 = v6826;

    // 0x1822d27be: imul r13, r8
    r13 = v6834;

    // 0x1822d27c2: add r13, r15
    r13 = v6842;

    // 0x1822d27c5: add r14, r13
    r14 = v6846;

    // 0x1822d27c8: sub rdx, r13
    rdx = t31;

    // 0x1822d27ce: imul r13, r10
    r13 = v6870;

    // 0x1822d27d5: sub rdx, r13
    rdx = t32;

    // 0x1822d27dc: add rdx, r14
    rdx = v6882;

    // 0x1822d27e3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3012;

    // 0x1822d27ea: mov rax, qword ptr [rbp - 0xb0]
    rax = v3870;

    // 0x1822d27f1: sub rdx, rax
    rdx = t33;

    // 0x1822d27fe: add r14, rdx
    r14 = t34;

    // 0x1822d2804: mov r15, r9
    r15 = v6636;

    // 0x1822d280b: sub r11, r15
    r11 = v6943;

    // 0x1822d281b: imul r12, r8
    r12 = v6967;

    // 0x1822d281f: add r12, r15
    r12 = v6975;

    // 0x1822d2822: mov rax, qword ptr [rbp - 0xc8]
    rax = v3909;

    // 0x1822d282c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3947;

    // 0x1822d2836: sub r14, r12
    r14 = t35;

    // 0x1822d2840: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6410;

    // 0x1822d2844: imul rax, rsi
    rax = v6989;

    // 0x1822d284b: sub r14, rax
    r14 = t36;

    // 0x1822d2851: mov r11, qword ptr [rbp - 0x10]
    r11 = v6024;

    // 0x1822d2855: imul rdx, r11
    rdx = v7029;

    // 0x1822d2859: sub r14, rdx
    r14 = t37;

    // 0x1822d2863: mov r13, rcx
    r13 = v6549;

    // 0x1822d2866: add r12, r14
    r12 = v7067;

    // 0x1822d2870: mov r15, qword ptr [rbp - 0x118]
    r15 = v3025;

    // 0x1822d2877: mov rax, qword ptr [rbp - 0x78]
    rax = v4414;

    // 0x1822d287b: sub r15, rax
    r15 = t38;

    // 0x1822d287e: mov rdx, r9
    rdx = v6636;

    // 0x1822d2885: mov r14, qword ptr [rbp - 0x120]
    r14 = v2986;

    // 0x1822d288c: sub r14, rax
    r14 = t39;

    // 0x1822d288f: sub r14, r9
    r14 = v7120;

    // 0x1822d2892: imul r14, r8
    r14 = v7128;

    // 0x1822d2896: add r14, r9
    r14 = v7136;

    // 0x1822d2899: add rax, r14
    rax = t40;

    // 0x1822d289c: sub r15, r14
    r15 = t41;

    // 0x1822d289f: neg r14
    r14 = t42;

    // 0x1822d28a2: imul r14, r10
    r14 = v7164;

    // 0x1822d28a6: add rax, r14
    rax = t43;

    // 0x1822d28a9: sub r15, r14
    r15 = t44;

    // 0x1822d28b0: add r15, rax
    r15 = v7176;

    // 0x1822d28cb: or r8, rdx
    r8 = v6615;

    // 0x1822d28ce: mov r10, rdx
    r10 = v7112;

    // 0x1822d28d1: mov rax, qword ptr [rbp - 0xa8]
    rax = v4203;

    // 0x1822d28d8: imul r8, rax
    r8 = v7234;

    // 0x1822d28dc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4264;

    // 0x1822d28e9: imul rcx, rsi
    rcx = v7250;

    // 0x1822d2911: add r8, rcx
    r8 = v7258;

    // 0x1822d2914: imul r9, r11
    r9 = v7280;

    // 0x1822d2922: add r8, rax
    r8 = v7332;

    // 0x1822d292c: mov rax, qword ptr [rbp - 0x90]
    rax = v4806;

    // 0x1822d2933: mov r8, qword ptr [rbp - 0x30]
    r8 = v6206;

    // 0x1822d295c: add r8, rcx
    r8 = v7395;

    // 0x1822d2974: mov rax, qword ptr [rbp - 0x20]
    rax = v6516;

    // 0x1822d298d: sub rdi, r8
    rdi = v7434;

    // 0x1822d299d: imul r9, r11
    r9 = v7466;

    // 0x1822d29b5: add rcx, qword ptr [rbp - 0xd0]
    rcx = v3051;

    // 0x1822d29c0: add rcx, qword ptr [rbp - 0x28]
    rcx = v7508;

    // 0x1822d29c7: add rcx, r8
    rcx = v7524;

    // 0x1822d29cd: add rcx, r11
    rcx = v7540;

    // 0x1822d29e1: mov r12, rbx
    r12 = v6587;

    // 0x1822d29eb: pop rbp
    rbp = v2057;

    // 0x18221eaa1: mov rsp, r12
    rsp = v7574;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6579;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6720;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6791;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6902;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7081;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7196;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7344;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7656;

    // 0x18005c632: mov rsi, rdx
    rsi = v7610;

    // 0x18005c635: imul rsi, r11
    rsi = t45;

    // 0x18005c639: mov rax, rsi
    rax = v7722;

    // 0x18005c63c: shr rax, 0x20
    rax = t46;

    // 0x18005c640: mov rcx, rsi
    rcx = v7722;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t47;

    // 0x18005c647: shr rax, cl
    rax = t48;

    // 0x18005c64a: xor rax, rsi
    rax = t49;

    // 0x18005c64d: imul rax, r11
    rax = t50;

    // 0x18005c651: xor rax, rdx
    rax = t51;

    // 0x18005c65e: imul rdx, rax
    rdx = t52;

    // 0x18005c66c: xor rcx, rdx
    rcx = t53;

    // 0x18005c67e: imul rax, rdx
    rax = t54;

    // 0x18005c68c: xor rsi, rax
    rsi = t55;

    // 0x18005c68f: mov r11, rcx
    r11 = v7777;

    // 0x18005c697: mov rax, r11
    rax = v7807;

    // 0x18005c69a: mul r10
    rax = t56;
    rdx = t57;

    // 0x18005c69d: div r8
    rax = t58;
    rdx = t59;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t60;
    *(uint8_t*)0x7fff001fee4e = t61;
    *(uint8_t*)0x7fff001fee4d = t62;
    *(uint8_t*)0x7fff001fee4c = t63;
    *(uint8_t*)0x7fff001fee4b = t64;
    *(uint8_t*)0x7fff001fee4a = t65;
    *(uint8_t*)0x7fff001fee49 = t66;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t67;
    *(uint8_t*)0x7fff001fee6e = t68;
    *(uint8_t*)0x7fff001fee6d = t69;
    *(uint8_t*)0x7fff001fee6c = t70;
    *(uint8_t*)0x7fff001fee6b = t71;
    *(uint8_t*)0x7fff001fee6a = t72;
    *(uint8_t*)0x7fff001fee69 = t73;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t74;
    *(uint8_t*)0x7fff001fee76 = t75;
    *(uint8_t*)0x7fff001fee75 = t76;
    *(uint8_t*)0x7fff001fee74 = t77;
    *(uint8_t*)0x7fff001fee73 = t78;
    *(uint8_t*)0x7fff001fee72 = t79;
    *(uint8_t*)0x7fff001fee71 = t80;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t81;
    *(uint8_t*)0x7fff001fee7e = t82;
    *(uint8_t*)0x7fff001fee7d = t83;
    *(uint8_t*)0x7fff001fee7c = t84;
    *(uint8_t*)0x7fff001fee7b = t85;
    *(uint8_t*)0x7fff001fee7a = t86;
    *(uint8_t*)0x7fff001fee79 = t87;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t88;
    *(uint8_t*)0x7fff001fee96 = t89;
    *(uint8_t*)0x7fff001fee95 = t90;
    *(uint8_t*)0x7fff001fee94 = t91;
    *(uint8_t*)0x7fff001fee93 = t92;
    *(uint8_t*)0x7fff001fee92 = t93;
    *(uint8_t*)0x7fff001fee91 = t94;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t95;
    *(uint8_t*)0x7fff001feeae = t96;
    *(uint8_t*)0x7fff001feead = t97;
    *(uint8_t*)0x7fff001feeac = t98;
    *(uint8_t*)0x7fff001feeab = t99;
    *(uint8_t*)0x7fff001feeaa = t100;
    *(uint8_t*)0x7fff001feea9 = t101;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t102;
    *(uint8_t*)0x7fff001fef1e = t103;
    *(uint8_t*)0x7fff001fef1d = t104;
    *(uint8_t*)0x7fff001fef1c = t105;
    *(uint8_t*)0x7fff001fef1b = t106;
    *(uint8_t*)0x7fff001fef1a = t107;
    *(uint8_t*)0x7fff001fef19 = t108;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t109;
    *(uint8_t*)0x7fff001fef5e = t110;
    *(uint8_t*)0x7fff001fef5d = t111;
    *(uint8_t*)0x7fff001fef5c = t112;
    *(uint8_t*)0x7fff001fef5b = t113;
    *(uint8_t*)0x7fff001fef5a = t114;
    *(uint8_t*)0x7fff001fef59 = t115;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t116;
    *(uint8_t*)0x7fff001fef76 = t117;
    *(uint8_t*)0x7fff001fef75 = t118;
    *(uint8_t*)0x7fff001fef74 = t119;
    *(uint8_t*)0x7fff001fef73 = t120;
    *(uint8_t*)0x7fff001fef72 = t121;
    *(uint8_t*)0x7fff001fef71 = t122;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t123;
    *(uint8_t*)0x7fff001fefa6 = t124;
    *(uint8_t*)0x7fff001fefa5 = t125;
    *(uint8_t*)0x7fff001fefa4 = t126;
    *(uint8_t*)0x7fff001fefa3 = t127;
    *(uint8_t*)0x7fff001fefa2 = t128;
    *(uint8_t*)0x7fff001fefa1 = t129;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t130;
    *(uint8_t*)0x7fff001fefae = t131;
    *(uint8_t*)0x7fff001fefad = t132;
    *(uint8_t*)0x7fff001fefac = t133;
    *(uint8_t*)0x7fff001fefab = t134;
    *(uint8_t*)0x7fff001fefaa = t135;
    *(uint8_t*)0x7fff001fefa9 = t136;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t60;
    *(uint8_t*)0x7fff001fee26 = t61;
    *(uint8_t*)0x7fff001fee25 = t62;
    *(uint8_t*)0x7fff001fee24 = t63;
    *(uint8_t*)0x7fff001fee23 = t64;
    *(uint8_t*)0x7fff001fee22 = t65;
    *(uint8_t*)0x7fff001fee21 = t66;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221ff1e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822db88a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822db89b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822d1a94: push rbp
    *(uint8_t*)0x7fff001fee37 = t116;
    *(uint8_t*)0x7fff001fee36 = t117;
    *(uint8_t*)0x7fff001fee35 = t118;
    *(uint8_t*)0x7fff001fee34 = t119;
    *(uint8_t*)0x7fff001fee33 = t120;
    *(uint8_t*)0x7fff001fee32 = t121;
    *(uint8_t*)0x7fff001fee31 = t122;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822d1aa3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x18;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0x8e;
    *(uint8_t*)0x7fff001feddc = 0x30;
    *(uint8_t*)0x7fff001feddb = 0x86;
    *(uint8_t*)0x7fff001fedda = 0xc5;
    *(uint8_t*)0x7fff001fedd9 = 0x71;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1822d1aac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t137;
    *(uint8_t*)0x7fff001fee1e = t138;
    *(uint8_t*)0x7fff001fee1d = t139;
    *(uint8_t*)0x7fff001fee1c = t140;
    *(uint8_t*)0x7fff001fee1b = t141;
    *(uint8_t*)0x7fff001fee1a = t142;
    *(uint8_t*)0x7fff001fee19 = t143;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1822d1ab5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x1822d1abe: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t144;
    *(uint8_t*)0x7fff001fed26 = t145;
    *(uint8_t*)0x7fff001fed25 = t146;
    *(uint8_t*)0x7fff001fed24 = t147;
    *(uint8_t*)0x7fff001fed23 = t148;
    *(uint8_t*)0x7fff001fed22 = t149;
    *(uint8_t*)0x7fff001fed21 = t150;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x1822d1ae4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x317654a8c41849b2;

    // 0x1822d1af8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb3e6e4ce23409608;

    // 0x1822d1b04: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t151;
    *(uint8_t*)0x7fff001fed3e = t152;
    *(uint8_t*)0x7fff001fed3d = t153;
    *(uint8_t*)0x7fff001fed3c = t154;
    *(uint8_t*)0x7fff001fed3b = t155;
    *(uint8_t*)0x7fff001fed3a = t156;
    *(uint8_t*)0x7fff001fed39 = t157;
    *(uint64_t*)0x7fff001fed38 = v2894;

    // 0x1822d1b15: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb3e6e4ce23409607;

    // 0x1822d1b24: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x1822d1b31: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t158;
    *(uint8_t*)0x7fff001fee2e = t159;
    *(uint8_t*)0x7fff001fee2d = t160;
    *(uint8_t*)0x7fff001fee2c = t161;
    *(uint8_t*)0x7fff001fee2b = t162;
    *(uint8_t*)0x7fff001fee2a = t163;
    *(uint8_t*)0x7fff001fee29 = t164;
    *(uint64_t*)0x7fff001fee28 = v2947;

    // 0x1822d1b3a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t165;
    *(uint8_t*)0x7fff001fed36 = t166;
    *(uint8_t*)0x7fff001fed35 = t167;
    *(uint8_t*)0x7fff001fed34 = t168;
    *(uint8_t*)0x7fff001fed33 = t169;
    *(uint8_t*)0x7fff001fed32 = t170;
    *(uint8_t*)0x7fff001fed31 = t171;
    *(uint64_t*)0x7fff001fed30 = v2960;

    // 0x1822d1b49: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t172;
    *(uint8_t*)0x7fff001fed46 = t173;
    *(uint8_t*)0x7fff001fed45 = t174;
    *(uint8_t*)0x7fff001fed44 = t175;
    *(uint8_t*)0x7fff001fed43 = t176;
    *(uint8_t*)0x7fff001fed42 = t177;
    *(uint8_t*)0x7fff001fed41 = t178;
    *(uint64_t*)0x7fff001fed40 = v2973;

    // 0x1822d1b58: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t179;
    *(uint8_t*)0x7fff001fed16 = t180;
    *(uint8_t*)0x7fff001fed15 = t181;
    *(uint8_t*)0x7fff001fed14 = t182;
    *(uint8_t*)0x7fff001fed13 = t183;
    *(uint8_t*)0x7fff001fed12 = t184;
    *(uint8_t*)0x7fff001fed11 = t185;
    *(uint64_t*)0x7fff001fed10 = v2986;

    // 0x1822d1b67: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2999;

    // 0x1822d1b73: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t186;
    *(uint8_t*)0x7fff001fed2e = t187;
    *(uint8_t*)0x7fff001fed2d = t188;
    *(uint8_t*)0x7fff001fed2c = t189;
    *(uint8_t*)0x7fff001fed2b = t190;
    *(uint8_t*)0x7fff001fed2a = t191;
    *(uint8_t*)0x7fff001fed29 = t192;
    *(uint64_t*)0x7fff001fed28 = v3012;

    // 0x1822d1b82: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t193;
    *(uint8_t*)0x7fff001fed1e = t194;
    *(uint8_t*)0x7fff001fed1d = t195;
    *(uint8_t*)0x7fff001fed1c = t196;
    *(uint8_t*)0x7fff001fed1b = t197;
    *(uint8_t*)0x7fff001fed1a = t198;
    *(uint8_t*)0x7fff001fed19 = t199;
    *(uint64_t*)0x7fff001fed18 = v3025;

    // 0x1822d1b91: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3038;

    // 0x1822d1bbf: cmp r10, rbx
    *(bytes<0>*)<sym> = v3068;

    // 0x1822d1be0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1822d1c01: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822d1c22: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822d1c47: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822d1c72: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3432f625f17878a;

    // 0x1822d1c8a: cmp r14, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822d1d12: mov qword ptr [r14 + r9], rax
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3537;

    // 0x1822d1d30: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x81;
    *(uint8_t*)0x7fff001fed56 = 0x6e;
    *(uint8_t*)0x7fff001fed55 = 0xd8;
    *(uint8_t*)0x7fff001fed54 = 0x24;
    *(uint8_t*)0x7fff001fed53 = 0x76;
    *(uint8_t*)0x7fff001fed52 = 0xef;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3571;

    // 0x1822d1d58: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x9a;
    *(uint8_t*)0x7fff001fed5e = 0xe5;
    *(uint8_t*)0x7fff001fed5d = 0x73;
    *(uint8_t*)0x7fff001fed5c = 0x33;
    *(uint8_t*)0x7fff001fed5b = 0xc4;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0x88;
    *(uint64_t*)0x7fff001fed58 = v3613;

    // 0x1822d1d98: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7 = 0x86;
    *(uint8_t*)0x6 = 0x47;
    *(uint8_t*)0x5 = 0xe8;
    *(uint8_t*)0x4 = 0x76;
    *(uint8_t*)0x3 = 0x2f;
    *(uint8_t*)0x2 = 0x8a;
    *(uint8_t*)0x1 = 0xb;
    *(uint64_t*)0x0 = v3679;

    // 0x1822d1e0a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v3051;

    // 0x1822d1e3b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x77;
    *(uint8_t*)0x7fff001fed86 = 0xa2;
    *(uint8_t*)0x7fff001fed85 = 0x3f;
    *(uint8_t*)0x7fff001fed84 = 0xa9;
    *(uint8_t*)0x7fff001fed83 = 0x2d;
    *(uint8_t*)0x7fff001fed82 = 0x8;
    *(uint8_t*)0x7fff001fed81 = 0x4d;
    *(uint64_t*)0x7fff001fed80 = v3870;

    // 0x1822d1e4f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x68;
    *(uint8_t*)0x7fff001fed6e = 0x85;
    *(uint8_t*)0x7fff001fed6d = 0xb3;
    *(uint8_t*)0x7fff001fed6c = 0x22;
    *(uint8_t*)0x7fff001fed6b = 0x41;
    *(uint8_t*)0x7fff001fed6a = 0x72;
    *(uint8_t*)0x7fff001fed69 = 0xf7;
    *(uint64_t*)0x7fff001fed68 = v3909;

    // 0x1822d1e73: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x43;
    *(uint8_t*)0x7fff001fed76 = 0xc7;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0x6a;
    *(uint8_t*)0x7fff001fed73 = 0xb4;
    *(uint8_t*)0x7fff001fed72 = 0x55;
    *(uint8_t*)0x7fff001fed71 = 0x26;
    *(uint64_t*)0x7fff001fed70 = v3947;

    // 0x1822d1e9b: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xbc;
    *(uint8_t*)0x7fff001fed7e = 0x38;
    *(uint8_t*)0x7fff001fed7d = 0xb1;
    *(uint8_t*)0x7fff001fed7c = 0x95;
    *(uint8_t*)0x7fff001fed7b = 0x5c;
    *(uint8_t*)0x7fff001fed7a = 0xbc;
    *(uint8_t*)0x7fff001fed79 = 0xa2;
    *(uint64_t*)0x7fff001fed78 = v3990;

    // 0x1822d1eb2: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x1821d3ad7 = 0x0;
    *(uint8_t*)0x1821d3ad6 = 0x0;
    *(uint8_t*)0x1821d3ad5 = 0x0;
    *(uint8_t*)0x1821d3ad4 = 0x0;
    *(uint8_t*)0x1821d3ad3 = 0x11;
    *(uint8_t*)0x1821d3ad2 = 0x11;
    *(uint8_t*)0x1821d3ad1 = 0xc8;
    *(uint64_t*)0x1821d3ad0 = v4017;

    // 0x1822d1f59: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0xb5;
    *(uint8_t*)0x7fff001fed8d = 0x91;
    *(uint8_t*)0x7fff001fed8c = 0x8a;
    *(uint8_t*)0x7fff001fed8b = 0x33;
    *(uint8_t*)0x7fff001fed8a = 0x70;
    *(uint8_t*)0x7fff001fed89 = 0x2c;
    *(uint64_t*)0x7fff001fed88 = v4203;

    // 0x1822d1f8a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4b;
    *(uint8_t*)0x7fff001fed9e = 0x4a;
    *(uint8_t*)0x7fff001fed9d = 0x6e;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0xcc;
    *(uint8_t*)0x7fff001fed9a = 0x8f;
    *(uint8_t*)0x7fff001fed99 = 0xd3;
    *(uint64_t*)0x7fff001fed98 = v4243;

    // 0x1822d1f94: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x51;
    *(uint8_t*)0x7fff001fed96 = 0xd0;
    *(uint8_t*)0x7fff001fed95 = 0xa7;
    *(uint8_t*)0x7fff001fed94 = 0xa4;
    *(uint8_t*)0x7fff001fed93 = 0x7a;
    *(uint8_t*)0x7fff001fed92 = 0xaa;
    *(uint8_t*)0x7fff001fed91 = 0xa9;
    *(uint64_t*)0x7fff001fed90 = v4264;

    // 0x1822d1fd5: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3986;

    // 0x1822d1fea: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x1821d3adf = 0x0;
    *(uint8_t*)0x1821d3ade = 0x0;
    *(uint8_t*)0x1821d3add = 0x0;
    *(uint8_t*)0x1821d3adc = 0x0;
    *(uint8_t*)0x1821d3adb = 0x66;
    *(uint8_t*)0x1821d3ada = 0xaa;
    *(uint8_t*)0x1821d3ad9 = 0xf1;
    *(uint64_t*)0x1821d3ad8 = v4377;

    // 0x1822d2078: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t200;
    *(uint8_t*)0x7fff001fee2e = t201;
    *(uint8_t*)0x7fff001fee2d = t202;
    *(uint8_t*)0x7fff001fee2c = t203;
    *(uint8_t*)0x7fff001fee2b = t204;
    *(uint8_t*)0x7fff001fee2a = t205;
    *(uint8_t*)0x7fff001fee29 = t206;
    *(uint64_t*)0x7fff001fee28 = v4551;

    // 0x1822d214f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb2;
    *(uint8_t*)0x7fff001feda6 = 0x41;
    *(uint8_t*)0x7fff001feda5 = 0xb1;
    *(uint8_t*)0x7fff001feda4 = 0xc2;
    *(uint8_t*)0x7fff001feda3 = 0x7c;
    *(uint8_t*)0x7fff001feda2 = 0xb6;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v4806;

    // 0x1822d21a6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x59cedd5c9486016f;

    // 0x1822d21d8: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4969;

    // 0x1822d22a7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5212;

    // 0x1822d22d2: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5259;

    // 0x1822d23d9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5579;

    // 0x1822d23f4: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x86;
    *(uint8_t*)0x7fff001fedbe = 0x47;
    *(uint8_t*)0x7fff001fedbd = 0xe8;
    *(uint8_t*)0x7fff001fedbc = 0x76;
    *(uint8_t*)0x7fff001fedbb = 0x2f;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0xb;
    *(uint64_t*)0x7fff001fedb8 = v4414;

    // 0x1822d2429: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x375543e5ffaa50ce;

    // 0x1822d2459: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5742;

    // 0x1822d2544: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6024;

    // 0x1822d258d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9561e03c8ea3e90a;

    // 0x1822d25b2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6137;

    // 0x1822d25e2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xc5;
    *(uint8_t*)0x7fff001fee06 = 0x7c;
    *(uint8_t*)0x7fff001fee05 = 0xe2;
    *(uint8_t*)0x7fff001fee04 = 0x7d;
    *(uint8_t*)0x7fff001fee03 = 0x53;
    *(uint8_t*)0x7fff001fee02 = 0x92;
    *(uint8_t*)0x7fff001fee01 = 0xef;
    *(uint64_t*)0x7fff001fee00 = v6206;

    // 0x1822d261d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x1;
    *(uint8_t*)0x7fff001fee2e = 0x38;
    *(uint8_t*)0x7fff001fee2d = 0xc0;
    *(uint8_t*)0x7fff001fee2c = 0xb6;
    *(uint8_t*)0x7fff001fee2b = 0x49;
    *(uint8_t*)0x7fff001fee2a = 0x73;
    *(uint8_t*)0x7fff001fee29 = 0xf4;
    *(uint64_t*)0x7fff001fee28 = v6298;

    // 0x1822d267a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6410;

    // 0x1822d26a8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0xa7;
    *(uint8_t*)0x7fff001fedfd = 0xc2;
    *(uint8_t*)0x7fff001fedfc = 0xb6;
    *(uint8_t*)0x7fff001fedfb = 0x95;
    *(uint8_t*)0x7fff001fedfa = 0xd5;
    *(uint8_t*)0x7fff001fedf9 = 0x84;
    *(uint64_t*)0x7fff001fedf8 = v6448;

    // 0x1822d26c4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6483;

    // 0x1822d26dc: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xd2;
    *(uint8_t*)0x7fff001fee16 = 0xd6;
    *(uint8_t*)0x7fff001fee15 = 0x5f;
    *(uint8_t*)0x7fff001fee14 = 0xb2;
    *(uint8_t*)0x7fff001fee13 = 0xcc;
    *(uint8_t*)0x7fff001fee12 = 0xe8;
    *(uint8_t*)0x7fff001fee11 = 0xfd;
    *(uint64_t*)0x7fff001fee10 = v6516;

    // 0x1822d2717: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = 0x1;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0xc0;
    *(uint8_t*)0x7fff001fee44 = 0xb6;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v6589;

    // 0x1822d271a: mov qword ptr [rbx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t207;
    *(uint8_t*)0x7fff001fee4e = t208;
    *(uint8_t*)0x7fff001fee4d = t209;
    *(uint8_t*)0x7fff001fee4c = t210;
    *(uint8_t*)0x7fff001fee4b = t211;
    *(uint8_t*)0x7fff001fee4a = t212;
    *(uint8_t*)0x7fff001fee49 = t213;
    *(uint64_t*)0x7fff001fee48 = v6579;

    // 0x1822d276a: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t214;
    *(uint8_t*)0x7fff001fee76 = t215;
    *(uint8_t*)0x7fff001fee75 = t216;
    *(uint8_t*)0x7fff001fee74 = t217;
    *(uint8_t*)0x7fff001fee73 = t218;
    *(uint8_t*)0x7fff001fee72 = t219;
    *(uint8_t*)0x7fff001fee71 = t220;
    *(uint64_t*)0x7fff001fee70 = v6720;

    // 0x1822d27a3: mov qword ptr [rbx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t221;
    *(uint8_t*)0x7fff001fee96 = t222;
    *(uint8_t*)0x7fff001fee95 = t223;
    *(uint8_t*)0x7fff001fee94 = t224;
    *(uint8_t*)0x7fff001fee93 = t225;
    *(uint8_t*)0x7fff001fee92 = t226;
    *(uint8_t*)0x7fff001fee91 = t227;
    *(uint64_t*)0x7fff001fee90 = v6791;

    // 0x1822d27df: mov qword ptr [rbx + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6902;

    // 0x1822d2869: mov qword ptr [rbx + 0x160], r12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x11;
    *(uint8_t*)0x7fff001fefa2 = 0x11;
    *(uint8_t*)0x7fff001fefa1 = 0xc8;
    *(uint64_t*)0x7fff001fefa0 = v7081;

    // 0x1822d28b3: mov qword ptr [rbx + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = t228;
    *(uint8_t*)0x7fff001fefae = t229;
    *(uint8_t*)0x7fff001fefad = t230;
    *(uint8_t*)0x7fff001fefac = t231;
    *(uint8_t*)0x7fff001fefab = t232;
    *(uint8_t*)0x7fff001fefaa = t233;
    *(uint8_t*)0x7fff001fefa9 = t234;
    *(uint64_t*)0x7fff001fefa8 = v7196;

    // 0x1822d2925: mov qword ptr [rbx + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x86;
    *(uint8_t*)0x7fff001fefce = 0x47;
    *(uint8_t*)0x7fff001fefcd = 0xe8;
    *(uint8_t*)0x7fff001fefcc = 0x76;
    *(uint8_t*)0x7fff001fefcb = 0x2f;
    *(uint8_t*)0x7fff001fefca = 0x8a;
    *(uint8_t*)0x7fff001fefc9 = 0xb;
    *(uint64_t*)0x7fff001fefc8 = v7344;

    // 0x1822d295f: mov qword ptr [rbx + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x52;
    *(uint8_t*)0x7fff001fefde = 0xcb;
    *(uint8_t*)0x7fff001fefdd = 0xdf;
    *(uint8_t*)0x7fff001fefdc = 0x68;
    *(uint8_t*)0x7fff001fefdb = 0x68;
    *(uint8_t*)0x7fff001fefda = 0xe3;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v7407;

    // 0x18221eaa4: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x18221eaa9;

    // 0x18221eab1: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x18221eab6;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t235;
    *(uint8_t*)0x7fff001feff6 = t236;
    *(uint8_t*)0x7fff001feff5 = t237;
    *(uint8_t*)0x7fff001feff4 = t238;
    *(uint8_t*)0x7fff001feff3 = t239;
    *(uint8_t*)0x7fff001feff2 = t240;
    *(uint8_t*)0x7fff001feff1 = t241;
    *(uint64_t*)0x7fff001feff0 = v7646;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t242;
    *(uint8_t*)0x7fff001fefee = t243;
    *(uint8_t*)0x7fff001fefed = t244;
    *(uint8_t*)0x7fff001fefec = t245;
    *(uint8_t*)0x7fff001fefeb = t246;
    *(uint8_t*)0x7fff001fefea = t247;
    *(uint8_t*)0x7fff001fefe9 = t248;
    *(uint64_t*)0x7fff001fefe8 = v7636;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t249;
    *(uint8_t*)0x7fff001fefe6 = t250;
    *(uint8_t*)0x7fff001fefe5 = t251;
    *(uint8_t*)0x7fff001fefe4 = t252;
    *(uint8_t*)0x7fff001fefe3 = t253;
    *(uint8_t*)0x7fff001fefe2 = t254;
    *(uint8_t*)0x7fff001fefe1 = t255;
    *(uint64_t*)0x7fff001fefe0 = v7602;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7658;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t256;
```
