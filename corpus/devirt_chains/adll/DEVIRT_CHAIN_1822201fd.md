# Devirtualized pseudocode — chain adll_1822201fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1822201fd` |
| seed | `0xd7770326246507c5` |
| insns_emulated | `1029` |
| expected_insns | `938` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 1167 |
| stmts after lifting | 2083 |
| constant-only writes before fold | 1357 |
| constant-only writes after fold  | 1357 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 658 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x76d68efe5445e9d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2813 - v2805)
    t2 = (v3550 - v3552)
    t3 = (v2811 - v4145)
    t4 = (v4147 - v4174)
    t5 = (v4189 + v4181)
    t6 = (v4174 + v4145)
    t7 = (v4745 ^ v4741)
    t8 = (v4747 * v4741)
    t9 = (v4758 >> 0x3c)
   t10 = (v4767 >> 0x20)
   t11 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
   t12 = (v4776 ^ v4754)
   t13 = (v4801 * v4741)
   t14 = (v4814 ^ v4812)
   t15 = (v4816 * v4812)
   t16 = (v4827 >> 0x3c)
   t17 = (v4836 >> 0x20)
   t18 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t19 = (v4845 ^ v4823)
   t20 = (v4852 * v4812)
   t21 = (v4859 ^ v4808)
   t22 = (v4870 ^ v4863)
   t23 = (v4881 ^ v4879)
   t24 = (v4883 * v4879)
   t25 = (v4894 >> 0x3c)
   t26 = (v4903 >> 0x20)
   t27 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t28 = (v4912 ^ v4890)
   t29 = (v4919 * v4879)
   t30 = (v4926 ^ v4808)
   t31 = (v4937 ^ v4930)
   t32 = (v4939 | v4872)
   t33 = concat(extract<63:8>(v4999), ((v5004 == 1) ? 0x1 : 0x0))
   t34 = (v5010 ^ v5008)
   t35 = (v5012 * v5008)
   t36 = (v5023 >> 0x3c)
   t37 = (v5032 >> 0x20)
   t38 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t39 = (v5041 ^ v5019)
   t40 = (v5048 * v5008)
   t41 = (v5055 ^ v4808)
   t42 = concat(0x0, ((v5081 == 1) ? 0x1 : 0x0))
   t43 = (v5130 ^ v5128)
   t44 = (v5132 * v5128)
   t45 = (v5143 >> 0x3c)
   t46 = (v5152 >> 0x20)
   t47 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
   t48 = (v5161 ^ v5139)
   t49 = (v5168 * v5128)
   t50 = (v5175 ^ v4808)
   t51 = (v5215 + v5207)
   t52 = (v6229 - v6237)
   t53 = (v6247 + v6239)
   t54 = (v6551 - v6549)
   t55 = (v6572 - v6549)
   t56 = (v6640 - v6642)
   t57 = (v6644 + v6623)
   t58 = (v6872 - v6874)
   t59 = (v6876 + v6884)
   t60 = (v7117 - v7119)
   t61 = (v7139 - v7137)
   t62 = (v7221 - v7119)
   t63 = (v7460 + v5179)
   t64 = extract<63:56>(v2056)
   t65 = extract<55:48>(v2056)
   t66 = extract<47:40>(v2056)
   t67 = extract<39:32>(v2056)
   t68 = extract<31:24>(v2056)
   t69 = extract<23:16>(v2056)
   t70 = extract<15:8>(v2056)
   t71 = extract<63:56>(v2055)
   t72 = extract<55:48>(v2055)
   t73 = extract<47:40>(v2055)
   t74 = extract<39:32>(v2055)
   t75 = extract<31:24>(v2055)
   t76 = extract<23:16>(v2055)
   t77 = extract<15:8>(v2055)
   t78 = extract<63:56>(v2049)
   t79 = extract<55:48>(v2049)
   t80 = extract<47:40>(v2049)
   t81 = extract<39:32>(v2049)
   t82 = extract<31:24>(v2049)
   t83 = extract<23:16>(v2049)
   t84 = extract<15:8>(v2049)
   t85 = extract<63:56>(v2053)
   t86 = extract<55:48>(v2053)
   t87 = extract<47:40>(v2053)
   t88 = extract<39:32>(v2053)
   t89 = extract<31:24>(v2053)
   t90 = extract<23:16>(v2053)
   t91 = extract<15:8>(v2053)
   t92 = extract<63:56>(v2054)
   t93 = extract<55:48>(v2054)
   t94 = extract<47:40>(v2054)
   t95 = extract<39:32>(v2054)
   t96 = extract<31:24>(v2054)
   t97 = extract<23:16>(v2054)
   t98 = extract<15:8>(v2054)
   t99 = extract<63:56>(v2050)
  t100 = extract<55:48>(v2050)
  t101 = extract<47:40>(v2050)
  t102 = extract<39:32>(v2050)
  t103 = extract<31:24>(v2050)
  t104 = extract<23:16>(v2050)
  t105 = extract<15:8>(v2050)
  t106 = extract<63:56>(v2059)
  t107 = extract<55:48>(v2059)
  t108 = extract<47:40>(v2059)
  t109 = extract<39:32>(v2059)
  t110 = extract<31:24>(v2059)
  t111 = extract<23:16>(v2059)
  t112 = extract<15:8>(v2059)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2051)
  t135 = extract<55:48>(v2051)
  t136 = extract<47:40>(v2051)
  t137 = extract<39:32>(v2051)
  t138 = extract<31:24>(v2051)
  t139 = extract<23:16>(v2051)
  t140 = extract<15:8>(v2051)
  t141 = extract<63:56>(v2805)
  t142 = extract<55:48>(v2805)
  t143 = extract<47:40>(v2805)
  t144 = extract<39:32>(v2805)
  t145 = extract<31:24>(v2805)
  t146 = extract<23:16>(v2805)
  t147 = extract<15:8>(v2805)
  t148 = extract<63:56>(v2912)
  t149 = extract<55:48>(v2912)
  t150 = extract<47:40>(v2912)
  t151 = extract<39:32>(v2912)
  t152 = extract<31:24>(v2912)
  t153 = extract<23:16>(v2912)
  t154 = extract<15:8>(v2912)
  t155 = extract<63:56>(v3023)
  t156 = extract<55:48>(v3023)
  t157 = extract<47:40>(v3023)
  t158 = extract<39:32>(v3023)
  t159 = extract<31:24>(v3023)
  t160 = extract<23:16>(v3023)
  t161 = extract<15:8>(v3023)
  t162 = extract<63:56>(v3036)
  t163 = extract<55:48>(v3036)
  t164 = extract<47:40>(v3036)
  t165 = extract<39:32>(v3036)
  t166 = extract<31:24>(v3036)
  t167 = extract<23:16>(v3036)
  t168 = extract<15:8>(v3036)
  t169 = extract<63:56>(v3049)
  t170 = extract<55:48>(v3049)
  t171 = extract<47:40>(v3049)
  t172 = extract<39:32>(v3049)
  t173 = extract<31:24>(v3049)
  t174 = extract<23:16>(v3049)
  t175 = extract<15:8>(v3049)
  t176 = extract<63:56>(v3062)
  t177 = extract<55:48>(v3062)
  t178 = extract<47:40>(v3062)
  t179 = extract<39:32>(v3062)
  t180 = extract<31:24>(v3062)
  t181 = extract<23:16>(v3062)
  t182 = extract<15:8>(v3062)
  t183 = extract<63:56>(v3075)
  t184 = extract<55:48>(v3075)
  t185 = extract<47:40>(v3075)
  t186 = extract<39:32>(v3075)
  t187 = extract<31:24>(v3075)
  t188 = extract<23:16>(v3075)
  t189 = extract<15:8>(v3075)
  t190 = extract<63:56>(v3088)
  t191 = extract<55:48>(v3088)
  t192 = extract<47:40>(v3088)
  t193 = extract<39:32>(v3088)
  t194 = extract<31:24>(v3088)
  t195 = extract<23:16>(v3088)
  t196 = extract<15:8>(v3088)
  t197 = extract<63:56>(v3101)
  t198 = extract<55:48>(v3101)
  t199 = extract<47:40>(v3101)
  t200 = extract<39:32>(v3101)
  t201 = extract<31:24>(v3101)
  t202 = extract<23:16>(v3101)
  t203 = extract<15:8>(v3101)
  t204 = extract<63:56>(v3127)
  t205 = extract<55:48>(v3127)
  t206 = extract<47:40>(v3127)
  t207 = extract<39:32>(v3127)
  t208 = extract<31:24>(v3127)
  t209 = extract<23:16>(v3127)
  t210 = extract<15:8>(v3127)
  t211 = extract<63:56>(v3140)
  t212 = extract<55:48>(v3140)
  t213 = extract<47:40>(v3140)
  t214 = extract<39:32>(v3140)
  t215 = extract<31:24>(v3140)
  t216 = extract<23:16>(v3140)
  t217 = extract<15:8>(v3140)
  t218 = (v5066 - v5073)
  t219 = extract<63:56>(v5179)
  t220 = extract<55:48>(v5179)
  t221 = extract<47:40>(v5179)
  t222 = extract<39:32>(v5179)
  t223 = extract<31:24>(v5179)
  t224 = extract<23:16>(v5179)
  t225 = extract<15:8>(v5179)
  t226 = extract<63:56>(v6472)
  t227 = extract<55:48>(v6472)
  t228 = extract<47:40>(v6472)
  t229 = extract<39:32>(v6472)
  t230 = extract<31:24>(v6472)
  t231 = extract<23:16>(v6472)
  t232 = extract<15:8>(v6472)
  t233 = extract<63:56>(v6664)
  t234 = extract<55:48>(v6664)
  t235 = extract<47:40>(v6664)
  t236 = extract<39:32>(v6664)
  t237 = extract<31:24>(v6664)
  t238 = extract<23:16>(v6664)
  t239 = extract<15:8>(v6664)
  t240 = extract<63:56>(v7468)
  t241 = extract<55:48>(v7468)
  t242 = extract<47:40>(v7468)
  t243 = extract<39:32>(v7468)
  t244 = extract<31:24>(v7468)
  t245 = extract<23:16>(v7468)
  t246 = extract<15:8>(v7468)
  t247 = extract<63:56>(v7637)
  t248 = extract<55:48>(v7637)
  t249 = extract<47:40>(v7637)
  t250 = extract<39:32>(v7637)
  t251 = extract<31:24>(v7637)
  t252 = extract<23:16>(v7637)
  t253 = extract<15:8>(v7637)
  t254 = extract<63:56>(v7627)
  t255 = extract<55:48>(v7627)
  t256 = extract<47:40>(v7627)
  t257 = extract<39:32>(v7627)
  t258 = extract<31:24>(v7627)
  t259 = extract<23:16>(v7627)
  t260 = extract<15:8>(v7627)
  t261 = extract<63:56>(v7593)
  t262 = extract<55:48>(v7593)
  t263 = extract<47:40>(v7593)
  t264 = extract<39:32>(v7593)
  t265 = extract<31:24>(v7593)
  t266 = extract<23:16>(v7593)
  t267 = extract<15:8>(v7593)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182293c2e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18228c4de: mov rbp, rsp
    rbp = v2770;

    // 0x18228c4e8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18228c4f0: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x18228c4f5: mov rdx, r12
    rdx = v2673;

    // 0x18228c4f8: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18228c507: mov r8, rcx
    r8 = v2811;

    // 0x18228c50a: sub r8, r9
    r8 = t1;

    // 0x18228c527: mov r10, rsi
    r10 = v2851;

    // 0x18228c552: mov r11, rsi
    r11 = v2897;

    // 0x18228c55c: mov rax, qword ptr [rdx + 8]
    rax = v2056;

    // 0x18228c594: or rdi, r10
    rdi = v2853;

    // 0x18228c5a7: mov rax, qword ptr [rdx + 0x28]
    rax = v2055;

    // 0x18228c5b2: mov rax, qword ptr [rdx + 0x30]
    rax = v2049;

    // 0x18228c5bd: mov rax, qword ptr [rdx + 0x38]
    rax = v2053;

    // 0x18228c5c5: mov rax, qword ptr [rdx + 0x68]
    rax = v2050;

    // 0x18228c5d0: mov rax, qword ptr [rdx + 0xd8]
    rax = v2059;

    // 0x18228c5de: mov rax, qword ptr [rdx + 0x118]
    rax = v2058;

    // 0x18228c5ec: mov rax, qword ptr [rdx + 0x130]
    rax = v2057;

    // 0x18228c5f7: mov rax, qword ptr [rdx + 0x148]
    rax = v2484;

    // 0x18228c602: mov rax, qword ptr [rdx + 0x160]
    rax = v2048;

    // 0x18228c610: mov rax, qword ptr [rdx + 0x168]
    rax = v2051;

    // 0x18228c61e: mov rax, qword ptr [rdx + 0x188]
    rax = v2598;

    // 0x18228c629: mov r13, qword ptr [rdx + 0x190]
    r13 = v2652;

    // 0x18228c645: mov r9, rax
    r9 = v3168;

    // 0x18228c658: or r9, r10
    r9 = v3174;

    // 0x18228c65b: mov r8, rcx
    r8 = v2811;

    // 0x18228c661: mov r10, r8
    r10 = v3222;

    // 0x18228c673: mov rbx, rax
    rbx = v3168;

    // 0x18228c688: mov r14, rbx
    r14 = v3271;

    // 0x18228c68f: or r11, r14
    r11 = v3238;

    // 0x18228c6bd: add rax, r14
    rax = v3342;

    // 0x18228c6c0: add r9, r10
    r9 = v3213;

    // 0x18228c6c3: sub rax, r10
    rax = v3357;

    // 0x18228c6c6: sub r8, r10
    r8 = v3222;

    // 0x18228c6cd: add r9, rax
    r9 = v3365;

    // 0x18228c6d0: sub r8, rax
    r8 = v3381;

    // 0x18228c711: add r10, r11
    r10 = v3455;

    // 0x18228c714: mov r14, qword ptr [rbp - 0x28]
    r14 = v2851;

    // 0x18228c75b: add r8, r9
    r8 = v3530;

    // 0x18228c75e: mov rax, rcx
    rax = v2811;

    // 0x18228c761: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2912;

    // 0x18228c765: sub rax, rdx
    rax = t2;

    // 0x18228c77d: mov r10, rcx
    r10 = v2811;

    // 0x18228c783: mov rax, r10
    rax = v3588;

    // 0x18228c796: mov rax, r9
    rax = v3608;

    // 0x18228c799: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2899;

    // 0x18228c7b1: sub r11, rax
    r11 = v3633;

    // 0x18228c7c1: sub r9, rax
    r9 = v3608;

    // 0x18228c7c7: add r8, rax
    r8 = v3667;

    // 0x18228c7ce: sub r9, rbx
    r9 = v3659;

    // 0x18228c7d1: add r8, rbx
    r8 = v3675;

    // 0x18228c7d8: add r8, r9
    r8 = v3695;

    // 0x18228c813: mov rax, rdx
    rax = v3754;

    // 0x18228c82e: add rax, rdx
    rax = v3781;

    // 0x18228c86d: add r8, rax
    r8 = v3823;

    // 0x18228c8a1: sub rax, r9
    rax = v3909;

    // 0x18228c8bb: add r8, r9
    r8 = v3935;

    // 0x18228c8be: mov rbx, r14
    rbx = v3475;

    // 0x18228c8c5: add r8, r11
    r8 = v3954;

    // 0x18228c8d5: mov r9, qword ptr [rbp - 0x30]
    r9 = v3153;

    // 0x18228c8dc: mov rdx, rax
    rdx = v3978;

    // 0x18228c8ec: mov r14, rax
    r14 = v3999;

    // 0x18228c8ef: mov r11, rax
    r11 = v3999;

    // 0x18228c914: sub rax, r14
    rax = v4035;

    // 0x18228c928: mov rax, r11
    rax = v4009;

    // 0x18228c92b: sub rax, r14
    rax = v4076;

    // 0x18228c92e: sub rax, r9
    rax = v4078;

    // 0x18228c945: add r14, r11
    r14 = v4096;

    // 0x18228c948: add r14, r9
    r14 = v4115;

    // 0x18228c94f: mov r15, rbx
    r15 = v3962;

    // 0x18228c952: add r14, rax
    r14 = v4123;

    // 0x18228c955: mov rax, qword ptr [rbp - 0x40]
    rax = v3049;

    // 0x18228c959: sub rcx, rax
    rcx = t3;

    // 0x18228c95c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2988;

    // 0x18228c975: sub rcx, rdx
    rcx = t4;

    // 0x18228c982: add r9, rcx
    r9 = t5;

    // 0x18228c985: mov rcx, r9
    rcx = v4191;

    // 0x18228c99c: sub r11, rcx
    r11 = v4214;

    // 0x18228c9ac: sub r9, rcx
    r9 = v4191;

    // 0x18228c9af: add rdx, rax
    rdx = t6;

    // 0x18228c9b2: mov rdi, rax
    rdi = v4145;

    // 0x18228c9b5: add rdx, rcx
    rdx = v4248;

    // 0x18228c9c0: sub r9, rbx
    r9 = v4240;

    // 0x18228c9c3: add rdx, rbx
    rdx = v4258;

    // 0x18228c9ca: add rdx, r9
    rdx = v4289;

    // 0x18228c9f4: imul r10, rcx
    r10 = v4328;

    // 0x18228ca0c: mov rax, qword ptr [rbp - 0x48]
    rax = v3010;

    // 0x18228ca10: mov r11, rax
    r11 = v4380;

    // 0x18228ca1a: mov rcx, r11
    rcx = v4391;

    // 0x18228ca21: mov rbx, r11
    rbx = v4391;

    // 0x18228ca38: mov r13, rax
    r13 = v4380;

    // 0x18228ca3b: mov rsi, rax
    rsi = v4380;

    // 0x18228ca45: mov rcx, r13
    rcx = v4440;

    // 0x18228ca4c: mov r11, r13
    r11 = v4440;

    // 0x18228ca75: mov rcx, rax
    rcx = v4500;

    // 0x18228ca7c: mov r13, rax
    r13 = v4500;

    // 0x18228cab4: mov r15, rsi
    r15 = v4431;

    // 0x18228cabe: mov rcx, r15
    rcx = v4577;

    // 0x18228cac5: mov r13, r15
    r13 = v4577;

    // 0x18228cafa: mov r11, rsi
    r11 = v4431;

    // 0x18228cb04: mov rcx, r11
    rcx = v4660;

    // 0x18228cb0b: mov r13, r11
    r13 = v4660;

    // 0x18228cb3f: mov rsi, rcx
    rsi = v4737;

    // 0x18228cb4c: mov r9, qword ptr [rbp - 0x60]
    r9 = v3101;

    // 0x18228cb50: mov r11, r9
    r11 = v4743;

    // 0x18228cb53: xor r11, rax
    r11 = t7;

    // 0x18228cb56: imul r11, rax
    r11 = t8;

    // 0x18228cb5a: mov rcx, r11
    rcx = v4754;

    // 0x18228cb5d: shr rcx, 0x3c
    rcx = t9;

    // 0x18228cb61: mov r8, r11
    r8 = v4754;

    // 0x18228cb64: shr r8, 0x20
    r8 = t10;

    // 0x18228cb68: shr r8, cl
    r8 = t11;

    // 0x18228cb72: xor r8, r11
    r8 = t12;

    // 0x18228cb75: imul r8, rax
    r8 = t13;

    // 0x18228cb83: mov r11, r9
    r11 = v4743;

    // 0x18228cb86: xor r11, rax
    r11 = t14;

    // 0x18228cb89: imul r11, rax
    r11 = t15;

    // 0x18228cb8d: mov rcx, r11
    rcx = v4823;

    // 0x18228cb90: shr rcx, 0x3c
    rcx = t16;

    // 0x18228cb94: mov rbx, r11
    rbx = v4823;

    // 0x18228cb97: shr rbx, 0x20
    rbx = t17;

    // 0x18228cb9b: shr rbx, cl
    rbx = t18;

    // 0x18228cb9e: xor rbx, r11
    rbx = t19;

    // 0x18228cba1: imul rbx, rax
    rbx = t20;

    // 0x18228cba5: xor rbx, r8
    rbx = t21;

    // 0x18228cbb2: xor r11, rbx
    r11 = t22;

    // 0x18228cbbf: mov rbx, r9
    rbx = v4743;

    // 0x18228cbc2: xor rbx, rax
    rbx = t23;

    // 0x18228cbc5: imul rbx, rax
    rbx = t24;

    // 0x18228cbc9: mov rcx, rbx
    rcx = v4890;

    // 0x18228cbcc: shr rcx, 0x3c
    rcx = t25;

    // 0x18228cbd0: mov r14, rbx
    r14 = v4890;

    // 0x18228cbd3: shr r14, 0x20
    r14 = t26;

    // 0x18228cbd7: shr r14, cl
    r14 = t27;

    // 0x18228cbda: xor r14, rbx
    r14 = t28;

    // 0x18228cbdd: imul r14, rax
    r14 = t29;

    // 0x18228cbe1: xor r14, r8
    r14 = t30;

    // 0x18228cbee: xor rax, r14
    rax = t31;

    // 0x18228cc01: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2899;

    // 0x18228cc15: sub rbx, r10
    rbx = v4985;

    // 0x18228cc1c: or rax, r11
    rax = t32;

    // 0x18228cc1f: sete al
    rax = t33;

    // 0x18228cc2c: mov r14, r9
    r14 = v4743;

    // 0x18228cc2f: xor r14, r11
    r14 = t34;

    // 0x18228cc32: imul r14, r11
    r14 = t35;

    // 0x18228cc36: mov rcx, r14
    rcx = v5019;

    // 0x18228cc39: shr rcx, 0x3c
    rcx = t36;

    // 0x18228cc3d: mov r15, r14
    r15 = v5019;

    // 0x18228cc40: shr r15, 0x20
    r15 = t37;

    // 0x18228cc44: shr r15, cl
    r15 = t38;

    // 0x18228cc47: xor r15, r14
    r15 = t39;

    // 0x18228cc4a: imul r15, r11
    r15 = t40;

    // 0x18228cc51: xor r15, r8
    r15 = t41;

    // 0x18228cc61: mov rax, qword ptr [rbp - 0x10]
    rax = v4157;

    // 0x18228cc65: mov rax, qword ptr [rax + rdi]
    rax = v3542;

    // 0x18228cc83: sete cl
    rcx = t42;

    // 0x18228cc8c: mov r11, rcx
    r11 = v5108;

    // 0x18228cc9d: mov rdx, r9
    rdx = v4743;

    // 0x18228cca0: xor rdx, rax
    rdx = t43;

    // 0x18228cca3: imul rdx, rax
    rdx = t44;

    // 0x18228cca7: mov rcx, rdx
    rcx = v5139;

    // 0x18228ccaa: shr rcx, 0x3c
    rcx = t45;

    // 0x18228ccae: mov rsi, rdx
    rsi = v5139;

    // 0x18228ccb1: shr rsi, 0x20
    rsi = t46;

    // 0x18228ccb5: shr rsi, cl
    rsi = t47;

    // 0x18228ccb8: xor rsi, rdx
    rsi = t48;

    // 0x18228ccbb: imul rsi, rax
    rsi = t49;

    // 0x18228ccbf: xor rsi, r8
    rsi = t50;

    // 0x18228ccc6: add rbx, r10
    rbx = v4946;

    // 0x18228ccc9: mov rcx, rsi
    rcx = v5179;

    // 0x18228cccc: sub rcx, rbx
    rcx = v5205;

    // 0x18228ccd9: add r9, rcx
    r9 = t51;

    // 0x18228cce6: mov rax, rdi
    rax = v5100;

    // 0x18228cce9: xor rdi, rsi
    rdi = v5225;

    // 0x18228ccf0: mov rcx, rdi
    rcx = v5236;

    // 0x18228ccf7: mov rdx, rdi
    rdx = v5236;

    // 0x18228cd05: add r9, rbx
    r9 = v5197;

    // 0x18228cd19: mov r8, rax
    r8 = v5227;

    // 0x18228cd1c: xor r8, rsi
    r8 = v5288;

    // 0x18228cd23: mov rcx, r8
    rcx = v5299;

    // 0x18228cd2a: mov rdi, r8
    rdi = v5299;

    // 0x18228cd48: mov r8, rax
    r8 = v5227;

    // 0x18228cd4b: mov r11, rax
    r11 = v5227;

    // 0x18228cd4e: xor r8, rsi
    r8 = v5346;

    // 0x18228cd55: mov rcx, r8
    rcx = v5359;

    // 0x18228cd5c: mov r10, r8
    r10 = v5359;

    // 0x18228cd8d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2942;

    // 0x18228cd94: mov r8, r9
    r8 = v5269;

    // 0x18228cda4: sub rdx, r9
    rdx = v5445;

    // 0x18228cdc2: mov r10, r11
    r10 = v5350;

    // 0x18228cdc5: mov r14, r11
    r14 = v5350;

    // 0x18228cdcf: xor r10, rsi
    r10 = v5481;

    // 0x18228cdd6: mov rcx, r10
    rcx = v5505;

    // 0x18228cddd: mov r11, r10
    r11 = v5505;

    // 0x18228ce1c: mov r10, r14
    r10 = v5485;

    // 0x18228ce1f: xor r10, rsi
    r10 = v5593;

    // 0x18228ce26: mov rcx, r10
    rcx = v5604;

    // 0x18228ce2d: mov r11, r10
    r11 = v5604;

    // 0x18228ce4e: mov rcx, r8
    rcx = v5437;

    // 0x18228ce51: sub rcx, rdx
    rcx = v5661;

    // 0x18228ce54: add rsi, rcx
    rsi = v5653;

    // 0x18228ce5b: sub r8, rdx
    r8 = v5437;

    // 0x18228ce5e: sub r8, rsi
    r8 = v5683;

    // 0x18228ce6b: add rdi, r8
    rdi = v5699;

    // 0x18228ce78: mov r14, qword ptr [rbp - 0x48]
    r14 = v3010;

    // 0x18228ce7c: mov r11, r14
    r11 = v5711;

    // 0x18228ce86: mov rcx, r11
    rcx = v5722;

    // 0x18228ce8d: mov r8, r11
    r8 = v5722;

    // 0x18228cea1: mov rax, r14
    rax = v5711;

    // 0x18228ceab: mov rcx, rax
    rcx = v5762;

    // 0x18228ceb2: mov r13, rax
    r13 = v5762;

    // 0x18228cee4: mov r11, r14
    r11 = v5711;

    // 0x18228ceee: mov rcx, r11
    rcx = v5840;

    // 0x18228cef5: mov rbx, r11
    rbx = v5840;

    // 0x18228cf20: mov rbx, r14
    rbx = v5711;

    // 0x18228cf2a: mov rcx, rbx
    rcx = v5907;

    // 0x18228cf31: mov r13, rbx
    r13 = v5907;

    // 0x18228cf55: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2851;

    // 0x18228cf76: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4359;

    // 0x18228cf92: mov r11, r14
    r11 = v5711;

    // 0x18228cf9c: mov rcx, r11
    rcx = v6038;

    // 0x18228cfa3: mov r13, r11
    r13 = v6038;

    // 0x18228cfb7: sub r13, r9
    r13 = v6078;

    // 0x18228cfba: sub r13, rdx
    r13 = v6085;

    // 0x18228cfbd: sub r13, rdi
    r13 = v6093;

    // 0x18228cfc0: sub r13, rsi
    r13 = v6101;

    // 0x18228cfd0: add r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x18228cfd4: add r9, rdx
    r9 = v6127;

    // 0x18228cfd7: add r9, rsi
    r9 = v6135;

    // 0x18228cfda: add r9, rdi
    r9 = v6143;

    // 0x18228cfee: add rcx, rax
    rcx = v6161;

    // 0x18228cff1: mov rbx, rcx
    rbx = v6173;

    // 0x18228d00c: mov r13, r12
    r13 = v2809;

    // 0x18228d013: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3114;

    // 0x18228d01a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2912;

    // 0x18228d01e: sub rax, rdx
    rax = t52;

    // 0x18228d02b: add r11, rax
    r11 = t53;

    // 0x18228d038: mov r9, qword ptr [rbp - 0x30]
    r9 = v4783;

    // 0x18228d04a: add rsi, rax
    rsi = v6265;

    // 0x18228d04d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4967;

    // 0x18228d05c: sub rax, rsi
    rax = v6261;

    // 0x18228d069: add rdi, rax
    rdi = v6300;

    // 0x18228d06c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5108;

    // 0x18228d07b: sub rax, rdi
    rax = v6292;

    // 0x18228d088: add rdi, rax
    rdi = v6335;

    // 0x18228d097: sub rax, rdi
    rax = v6327;

    // 0x18228d0a4: add r14, rax
    r14 = v6368;

    // 0x18228d0a7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5575;

    // 0x18228d0b6: sub rax, r14
    rax = v6360;

    // 0x18228d0c3: add r14, rax
    r14 = v6403;

    // 0x18228d0d1: sub rax, r14
    rax = v6395;

    // 0x18228d0de: add r14, rax
    r14 = v6436;

    // 0x18228d0ec: or r10, r15
    r10 = v5981;

    // 0x18228d0f3: add r11, rdx
    r11 = v6237;

    // 0x18228d0f6: mov r12, qword ptr [rbp - 0x108]
    r12 = v2807;

    // 0x18228d119: mov r15, rsi
    r15 = v6310;

    // 0x18228d123: mov rax, qword ptr [rbp - 0x48]
    rax = v3010;

    // 0x18228d127: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3036;

    // 0x18228d12e: sub rdx, rax
    rdx = t54;

    // 0x18228d138: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3075;

    // 0x18228d13f: sub rdx, rax
    rdx = t55;

    // 0x18228d142: add rax, r11
    rax = v6549;

    // 0x18228d145: sub rdx, r11
    rdx = v6574;

    // 0x18228d14c: add rdx, rax
    rdx = v6582;

    // 0x18228d16e: mov r13, rax
    r13 = v6632;

    // 0x18228d171: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2805;

    // 0x18228d178: sub r13, rcx
    r13 = t56;

    // 0x18228d17b: add r13, r11
    r13 = t57;

    // 0x18228d182: add r13, rcx
    r13 = v6642;

    // 0x18228d18a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3062;

    // 0x18228d191: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5350;

    // 0x18228d198: sub rcx, rbx
    rcx = v6683;

    // 0x18228d19b: mov r13, rcx
    r13 = v6687;

    // 0x18228d1a6: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3088;

    // 0x18228d1ad: sub rdi, rdx
    rdi = v6703;

    // 0x18228d1b4: mov r14, r8
    r14 = v6275;

    // 0x18228d1b7: add rdx, rdi
    rdx = v6713;

    // 0x18228d1ba: add rdi, r13
    rdi = v6697;

    // 0x18228d1bd: sub rcx, rdi
    rcx = v6687;

    // 0x18228d1c0: mov r13, rcx
    r13 = v6735;

    // 0x18228d1c3: mov rsi, rcx
    rsi = v6735;

    // 0x18228d1ce: mov r8, rdi
    r8 = v6727;

    // 0x18228d1d4: mov r15, qword ptr [rbp - 0x18]
    r15 = v5455;

    // 0x18228d1e0: add rdx, rdi
    rdx = v6769;

    // 0x18228d1e3: sub rsi, rdi
    rsi = v6745;

    // 0x18228d1e6: sub rax, r8
    rax = v6632;

    // 0x18228d1ec: sub rax, rbx
    rax = v6795;

    // 0x18228d1ef: sub rax, r13
    rax = v6803;

    // 0x18228d1f2: sub rax, rcx
    rax = v6811;

    // 0x18228d1f5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5575;

    // 0x18228d1fd: add rdx, rsi
    rdx = v6829;

    // 0x18228d200: sub rax, rsi
    rax = v6819;

    // 0x18228d207: add rax, rdx
    rax = v6833;

    // 0x18228d20f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3127;

    // 0x18228d216: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3717;

    // 0x18228d21d: sub rsi, r8
    rsi = t58;

    // 0x18228d22a: add rsi, rcx
    rsi = t59;

    // 0x18228d22d: mov rax, rsi
    rax = v6886;

    // 0x18228d234: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6005;

    // 0x18228d23b: sub rdi, rax
    rdi = v6902;

    // 0x18228d249: mov r13, rdi
    r13 = v6926;

    // 0x18228d24c: sub rsi, rcx
    rsi = v6886;

    // 0x18228d24f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3754;

    // 0x18228d256: sub rdi, rcx
    rdi = v6942;

    // 0x18228d259: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3114;

    // 0x18228d25d: sub rdx, rcx
    rdx = v6952;

    // 0x18228d267: mov rcx, rsi
    rcx = v6934;

    // 0x18228d26a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5108;

    // 0x18228d272: sub rdi, rcx
    rdi = v6944;

    // 0x18228d279: sub rsi, rcx
    rsi = v6934;

    // 0x18228d27c: sub rsi, rdi
    rsi = v6998;

    // 0x18228d283: sub rdx, rcx
    rdx = v6970;

    // 0x18228d286: sub rdx, rdi
    rdx = v7018;

    // 0x18228d289: sub rdx, rsi
    rdx = v7026;

    // 0x18228d28c: mov r11, rdx
    r11 = v7034;

    // 0x18228d29c: add rax, qword ptr [rbp - 0x100]
    rax = v3781;

    // 0x18228d2a3: add rax, r13
    rax = v7054;

    // 0x18228d2a6: add rax, rcx
    rax = v7062;

    // 0x18228d2a9: add rax, rdi
    rax = v7070;

    // 0x18228d2ac: add rax, rsi
    rax = v7078;

    // 0x18228d2b3: add rax, rdx
    rax = v7086;

    // 0x18228d2be: mov r13, qword ptr [rbp - 0x140]
    r13 = v3140;

    // 0x18228d2c5: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5085;

    // 0x18228d2cc: sub r13, r14
    r13 = t60;

    // 0x18228d2cf: mov rax, r13
    rax = v7121;

    // 0x18228d2d2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4783;

    // 0x18228d2da: lea rcx, [rax + r14]
    rcx = v7119;

    // 0x18228d2de: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3023;

    // 0x18228d2e5: sub rsi, rcx
    rsi = t61;

    // 0x18228d2e8: mov r8, qword ptr [rbp - 0x58]
    r8 = v4967;

    // 0x18228d2f0: add rcx, rsi
    rcx = v7137;

    // 0x18228d2f3: add rsi, rax
    rsi = v7133;

    // 0x18228d2f6: sub r13, rsi
    r13 = v7121;

    // 0x18228d2f9: mov rax, r13
    rax = v7171;

    // 0x18228d304: mov r11, rsi
    r11 = v7163;

    // 0x18228d312: add rcx, rsi
    rcx = v7155;

    // 0x18228d315: sub r13, rsi
    r13 = v7171;

    // 0x18228d318: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3101;

    // 0x18228d31c: sub rsi, r11
    rsi = v7219;

    // 0x18228d31f: sub rsi, r14
    rsi = t62;

    // 0x18228d322: sub rsi, rax
    rsi = v7229;

    // 0x18228d325: sub rsi, rdx
    rsi = v7237;

    // 0x18228d32c: add rcx, r13
    rcx = v7203;

    // 0x18228d32f: sub rsi, r13
    rsi = v7245;

    // 0x18228d336: add rsi, rcx
    rsi = v7257;

    // 0x18228d341: mov rax, r8
    rax = v7149;

    // 0x18228d344: or rax, rdi
    rax = v7131;

    // 0x18228d347: or rax, r9
    rax = v6980;

    // 0x18228d35f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3999;

    // 0x18228d36a: sub rcx, rax
    rcx = v7321;

    // 0x18228d37e: or r10, rbx
    r10 = v6827;

    // 0x18228d381: sub rsi, rax
    rsi = v7329;

    // 0x18228d384: sub rsi, rdx
    rsi = v7364;

    // 0x18228d38b: add rax, qword ptr [rbp - 0xe0]
    rax = v4096;

    // 0x18228d392: add rax, rdx
    rax = v7384;

    // 0x18228d395: add rax, rsi
    rax = v7392;

    // 0x18228d3e4: add rax, qword ptr [rbp - 0x40]
    rax = t63;

    // 0x18228d3fe: add rax, qword ptr [rbp - 0xd0]
    rax = v3166;

    // 0x18228d405: add rax, qword ptr [rbp - 0xb8]
    rax = v7493;

    // 0x18228d40c: add rax, qword ptr [rbp - 0xb0]
    rax = v7501;

    // 0x18228d413: add rax, qword ptr [rbp - 0xa8]
    rax = v7509;

    // 0x18228d41a: add rax, qword ptr [rbp - 0xa0]
    rax = v7517;

    // 0x18228d421: add rax, qword ptr [rbp - 0x98]
    rax = v7525;

    // 0x18228d428: add rax, qword ptr [rbp - 0x88]
    rax = v7533;

    // 0x18228d44a: pop rbp
    rbp = v2057;

    // 0x18222463c: mov rsp, r12
    rsp = v6480;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6472;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6602;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6664;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6853;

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
    rcx = v7098;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7277;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7400;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7647;

    // 0x18005c632: mov rsi, rdx
    rsi = v7601;

    // 0x18005c639: mov rax, rsi
    rax = v7713;

    // 0x18005c640: mov rcx, rsi
    rcx = v7713;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7768;

    // 0x18005c697: mov rax, r11
    rax = v7798;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x76d68efe5445e9d0;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee6f = t71;
    *(uint8_t*)0x7fff001fee6e = t72;
    *(uint8_t*)0x7fff001fee6d = t73;
    *(uint8_t*)0x7fff001fee6c = t74;
    *(uint8_t*)0x7fff001fee6b = t75;
    *(uint8_t*)0x7fff001fee6a = t76;
    *(uint8_t*)0x7fff001fee69 = t77;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t78;
    *(uint8_t*)0x7fff001fee76 = t79;
    *(uint8_t*)0x7fff001fee75 = t80;
    *(uint8_t*)0x7fff001fee74 = t81;
    *(uint8_t*)0x7fff001fee73 = t82;
    *(uint8_t*)0x7fff001fee72 = t83;
    *(uint8_t*)0x7fff001fee71 = t84;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t85;
    *(uint8_t*)0x7fff001fee7e = t86;
    *(uint8_t*)0x7fff001fee7d = t87;
    *(uint8_t*)0x7fff001fee7c = t88;
    *(uint8_t*)0x7fff001fee7b = t89;
    *(uint8_t*)0x7fff001fee7a = t90;
    *(uint8_t*)0x7fff001fee79 = t91;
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
    *(uint8_t*)0x7fff001fee97 = t92;
    *(uint8_t*)0x7fff001fee96 = t93;
    *(uint8_t*)0x7fff001fee95 = t94;
    *(uint8_t*)0x7fff001fee94 = t95;
    *(uint8_t*)0x7fff001fee93 = t96;
    *(uint8_t*)0x7fff001fee92 = t97;
    *(uint8_t*)0x7fff001fee91 = t98;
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
    *(uint8_t*)0x7fff001feeaf = t99;
    *(uint8_t*)0x7fff001feeae = t100;
    *(uint8_t*)0x7fff001feead = t101;
    *(uint8_t*)0x7fff001feeac = t102;
    *(uint8_t*)0x7fff001feeab = t103;
    *(uint8_t*)0x7fff001feeaa = t104;
    *(uint8_t*)0x7fff001feea9 = t105;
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
    *(uint8_t*)0x7fff001fef1f = t106;
    *(uint8_t*)0x7fff001fef1e = t107;
    *(uint8_t*)0x7fff001fef1d = t108;
    *(uint8_t*)0x7fff001fef1c = t109;
    *(uint8_t*)0x7fff001fef1b = t110;
    *(uint8_t*)0x7fff001fef1a = t111;
    *(uint8_t*)0x7fff001fef19 = t112;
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
    *(uint8_t*)0x7fff001fef5f = t113;
    *(uint8_t*)0x7fff001fef5e = t114;
    *(uint8_t*)0x7fff001fef5d = t115;
    *(uint8_t*)0x7fff001fef5c = t116;
    *(uint8_t*)0x7fff001fef5b = t117;
    *(uint8_t*)0x7fff001fef5a = t118;
    *(uint8_t*)0x7fff001fef59 = t119;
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
    *(uint8_t*)0x7fff001fef77 = t120;
    *(uint8_t*)0x7fff001fef76 = t121;
    *(uint8_t*)0x7fff001fef75 = t122;
    *(uint8_t*)0x7fff001fef74 = t123;
    *(uint8_t*)0x7fff001fef73 = t124;
    *(uint8_t*)0x7fff001fef72 = t125;
    *(uint8_t*)0x7fff001fef71 = t126;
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
    *(uint8_t*)0x7fff001fefa7 = t127;
    *(uint8_t*)0x7fff001fefa6 = t128;
    *(uint8_t*)0x7fff001fefa5 = t129;
    *(uint8_t*)0x7fff001fefa4 = t130;
    *(uint8_t*)0x7fff001fefa3 = t131;
    *(uint8_t*)0x7fff001fefa2 = t132;
    *(uint8_t*)0x7fff001fefa1 = t133;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t134;
    *(uint8_t*)0x7fff001fefae = t135;
    *(uint8_t*)0x7fff001fefad = t136;
    *(uint8_t*)0x7fff001fefac = t137;
    *(uint8_t*)0x7fff001fefab = t138;
    *(uint8_t*)0x7fff001fefaa = t139;
    *(uint8_t*)0x7fff001fefa9 = t140;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t64;
    *(uint8_t*)0x7fff001fee26 = t65;
    *(uint8_t*)0x7fff001fee25 = t66;
    *(uint8_t*)0x7fff001fee24 = t67;
    *(uint8_t*)0x7fff001fee23 = t68;
    *(uint8_t*)0x7fff001fee22 = t69;
    *(uint8_t*)0x7fff001fee21 = t70;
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

    // 0x182220214: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182293c3f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182293c50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18228c4dd: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18228c4ec: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x27;
    *(uint8_t*)0x7fff001fedbe = 0x45;
    *(uint8_t*)0x7fff001fedbd = 0x3c;
    *(uint8_t*)0x7fff001fedbc = 0x8a;
    *(uint8_t*)0x7fff001fedbb = 0x2e;
    *(uint8_t*)0x7fff001fedba = 0x41;
    *(uint8_t*)0x7fff001fedb9 = 0x45;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x18228c50d: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t141;
    *(uint8_t*)0x7fff001fed16 = t142;
    *(uint8_t*)0x7fff001fed15 = t143;
    *(uint8_t*)0x7fff001fed14 = t144;
    *(uint8_t*)0x7fff001fed13 = t145;
    *(uint8_t*)0x7fff001fed12 = t146;
    *(uint8_t*)0x7fff001fed11 = t147;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x18228c520: cmp r12, rax
    *(bytes<0>*)<sym> = 0x60480f39f50e9812;

    // 0x18228c52a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x18228c538: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdfce47793acce0cb;

    // 0x18228c53b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18228c54b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdfce47793acce0cc;

    // 0x18228c555: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2807;

    // 0x18228c560: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t148;
    *(uint8_t*)0x7fff001fedce = t149;
    *(uint8_t*)0x7fff001fedcd = t150;
    *(uint8_t*)0x7fff001fedcc = t151;
    *(uint8_t*)0x7fff001fedcb = t152;
    *(uint8_t*)0x7fff001fedca = t153;
    *(uint8_t*)0x7fff001fedc9 = t154;
    *(uint64_t*)0x7fff001fedc8 = v2912;

    // 0x18228c570: cmp r12, rax
    *(bytes<0>*)<sym> = 0x774a0bf099ce459e;

    // 0x18228c583: cmp r12, rax
    *(bytes<0>*)<sym> = 0x774a0bf099ce459d;

    // 0x18228c58a: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x18228c590: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2899;

    // 0x18228c59b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x18228c5a3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v3010;

    // 0x18228c5ab: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t155;
    *(uint8_t*)0x7fff001fecee = t156;
    *(uint8_t*)0x7fff001feced = t157;
    *(uint8_t*)0x7fff001fecec = t158;
    *(uint8_t*)0x7fff001feceb = t159;
    *(uint8_t*)0x7fff001fecea = t160;
    *(uint8_t*)0x7fff001fece9 = t161;
    *(uint64_t*)0x7fff001fece8 = v3023;

    // 0x18228c5b6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t162;
    *(uint8_t*)0x7fff001fed1e = t163;
    *(uint8_t*)0x7fff001fed1d = t164;
    *(uint8_t*)0x7fff001fed1c = t165;
    *(uint8_t*)0x7fff001fed1b = t166;
    *(uint8_t*)0x7fff001fed1a = t167;
    *(uint8_t*)0x7fff001fed19 = t168;
    *(uint64_t*)0x7fff001fed18 = v3036;

    // 0x18228c5c1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t169;
    *(uint8_t*)0x7fff001fedf6 = t170;
    *(uint8_t*)0x7fff001fedf5 = t171;
    *(uint8_t*)0x7fff001fedf4 = t172;
    *(uint8_t*)0x7fff001fedf3 = t173;
    *(uint8_t*)0x7fff001fedf2 = t174;
    *(uint8_t*)0x7fff001fedf1 = t175;
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x18228c5c9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t176;
    *(uint8_t*)0x7fff001fed0e = t177;
    *(uint8_t*)0x7fff001fed0d = t178;
    *(uint8_t*)0x7fff001fed0c = t179;
    *(uint8_t*)0x7fff001fed0b = t180;
    *(uint8_t*)0x7fff001fed0a = t181;
    *(uint8_t*)0x7fff001fed09 = t182;
    *(uint64_t*)0x7fff001fed08 = v3062;

    // 0x18228c5d7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t183;
    *(uint8_t*)0x7fff001fed26 = t184;
    *(uint8_t*)0x7fff001fed25 = t185;
    *(uint8_t*)0x7fff001fed24 = t186;
    *(uint8_t*)0x7fff001fed23 = t187;
    *(uint8_t*)0x7fff001fed22 = t188;
    *(uint8_t*)0x7fff001fed21 = t189;
    *(uint64_t*)0x7fff001fed20 = v3075;

    // 0x18228c5e5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t190;
    *(uint8_t*)0x7fff001fed06 = t191;
    *(uint8_t*)0x7fff001fed05 = t192;
    *(uint8_t*)0x7fff001fed04 = t193;
    *(uint8_t*)0x7fff001fed03 = t194;
    *(uint8_t*)0x7fff001fed02 = t195;
    *(uint8_t*)0x7fff001fed01 = t196;
    *(uint64_t*)0x7fff001fed00 = v3088;

    // 0x18228c5f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t197;
    *(uint8_t*)0x7fff001fedd6 = t198;
    *(uint8_t*)0x7fff001fedd5 = t199;
    *(uint8_t*)0x7fff001fedd4 = t200;
    *(uint8_t*)0x7fff001fedd3 = t201;
    *(uint8_t*)0x7fff001fedd2 = t202;
    *(uint8_t*)0x7fff001fedd1 = t203;
    *(uint64_t*)0x7fff001fedd0 = v3101;

    // 0x18228c5fe: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3114;

    // 0x18228c609: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t204;
    *(uint8_t*)0x7fff001fecfe = t205;
    *(uint8_t*)0x7fff001fecfd = t206;
    *(uint8_t*)0x7fff001fecfc = t207;
    *(uint8_t*)0x7fff001fecfb = t208;
    *(uint8_t*)0x7fff001fecfa = t209;
    *(uint8_t*)0x7fff001fecf9 = t210;
    *(uint64_t*)0x7fff001fecf8 = v3127;

    // 0x18228c617: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t211;
    *(uint8_t*)0x7fff001fecf6 = t212;
    *(uint8_t*)0x7fff001fecf5 = t213;
    *(uint8_t*)0x7fff001fecf4 = t214;
    *(uint8_t*)0x7fff001fecf3 = t215;
    *(uint8_t*)0x7fff001fecf2 = t216;
    *(uint8_t*)0x7fff001fecf1 = t217;
    *(uint64_t*)0x7fff001fecf0 = v3140;

    // 0x18228c625: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x18228c64c: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18228c67d: cmp r11d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18228c699: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18228c71c: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3467;

    // 0x18228c76c: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7 = 0x3f;
    *(uint8_t*)0x6 = 0xf0;
    *(uint8_t*)0x5 = 0x88;
    *(uint8_t*)0x4 = 0xc8;
    *(uint8_t*)0x3 = 0xd9;
    *(uint8_t*)0x2 = 0xfb;
    *(uint8_t*)0x1 = 0x9;
    *(uint64_t*)0x0 = v3542;

    // 0x18228c7e8: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x59;
    *(uint8_t*)0x7fff001fed46 = 0xc9;
    *(uint8_t*)0x7fff001fed45 = 0xbc;
    *(uint8_t*)0x7fff001fed44 = 0x2b;
    *(uint8_t*)0x7fff001fed43 = 0x8f;
    *(uint8_t*)0x7fff001fed42 = 0xd7;
    *(uint8_t*)0x7fff001fed41 = 0xd5;
    *(uint64_t*)0x7fff001fed40 = v3717;

    // 0x18228c80c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xd9;
    *(uint8_t*)0x7fff001fed3e = 0xdf;
    *(uint8_t*)0x7fff001fed3d = 0x67;
    *(uint8_t*)0x7fff001fed3c = 0x2a;
    *(uint8_t*)0x7fff001fed3b = 0x2a;
    *(uint8_t*)0x7fff001fed3a = 0x9b;
    *(uint8_t*)0x7fff001fed39 = 0x81;
    *(uint64_t*)0x7fff001fed38 = v3754;

    // 0x18228c827: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x81;
    *(uint8_t*)0x7fff001fed32 = 0x32;
    *(uint8_t*)0x7fff001fed31 = 0x3c;
    *(uint64_t*)0x7fff001fed30 = v3781;

    // 0x18228c83b: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x1821d3a17 = 0x0;
    *(uint8_t*)0x1821d3a16 = 0x0;
    *(uint8_t*)0x1821d3a15 = 0x0;
    *(uint8_t*)0x1821d3a14 = 0x0;
    *(uint8_t*)0x1821d3a13 = 0x81;
    *(uint8_t*)0x1821d3a12 = 0x32;
    *(uint8_t*)0x1821d3a11 = 0x3c;
    *(uint64_t*)0x1821d3a10 = v3800;

    // 0x18228c8b4: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v3166;

    // 0x18228c8f2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x7;
    *(uint8_t*)0x7fff001fed4a = 0x92;
    *(uint8_t*)0x7fff001fed49 = 0xc1;
    *(uint64_t*)0x7fff001fed48 = v3999;

    // 0x18228c90d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb9;
    *(uint8_t*)0x7fff001fed5e = 0x7a;
    *(uint8_t*)0x7fff001fed5d = 0xad;
    *(uint8_t*)0x7fff001fed5c = 0xf;
    *(uint8_t*)0x7fff001fed5b = 0x31;
    *(uint8_t*)0x7fff001fed5a = 0xbc;
    *(uint8_t*)0x7fff001fed59 = 0xfd;
    *(uint64_t*)0x7fff001fed58 = v3995;

    // 0x18228c93e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xf8;
    *(uint8_t*)0x7fff001fed52 = 0x6d;
    *(uint8_t*)0x7fff001fed51 = 0x3e;
    *(uint64_t*)0x7fff001fed50 = v4096;

    // 0x18228c964: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4157;

    // 0x18228c9b8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2942;

    // 0x18228c9fe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4359;

    // 0x18228cb1f: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x1821d3a1f = 0x0;
    *(uint8_t*)0x1821d3a1e = 0x0;
    *(uint8_t*)0x1821d3a1d = 0x0;
    *(uint8_t*)0x1821d3a1c = 0x0;
    *(uint8_t*)0x1821d3a1b = 0xf8;
    *(uint8_t*)0x1821d3a1a = 0x6d;
    *(uint8_t*)0x1821d3a19 = 0x3e;
    *(uint64_t*)0x1821d3a18 = v4137;

    // 0x18228cb39: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8b914e3e322c070d;

    // 0x18228cb6e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4783;

    // 0x18228cbfb: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x68;

    // 0x18228cc07: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4967;

    // 0x18228cc5e: cmp r15, rax
    *(bytes<0>*)<sym> = t218;

    // 0x18228cc69: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x3f;
    *(uint8_t*)0x7fff001fed6e = 0xf0;
    *(uint8_t*)0x7fff001fed6d = 0x88;
    *(uint8_t*)0x7fff001fed6c = 0xc8;
    *(uint8_t*)0x7fff001fed6b = 0xd9;
    *(uint8_t*)0x7fff001fed6a = 0xfb;
    *(uint8_t*)0x7fff001fed69 = 0x9;
    *(uint64_t*)0x7fff001fed68 = v5085;

    // 0x18228cc8f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x18228ccc2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t219;
    *(uint8_t*)0x7fff001fedf6 = t220;
    *(uint8_t*)0x7fff001fedf5 = t221;
    *(uint8_t*)0x7fff001fedf4 = t222;
    *(uint8_t*)0x7fff001fedf3 = t223;
    *(uint8_t*)0x7fff001fedf2 = t224;
    *(uint8_t*)0x7fff001fedf1 = t225;
    *(uint64_t*)0x7fff001fedf0 = v5179;

    // 0x18228cdaa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5455;

    // 0x18228cdc8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5350;

    // 0x18228cdfe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd00f5b750b42ac1b;

    // 0x18228ce0e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5575;

    // 0x18228cf7d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6005;

    // 0x18228cff4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd4;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x8d;
    *(uint8_t*)0x7fff001feda4 = 0x9f;
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0x36;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v6173;

    // 0x18228d008: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x8b;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0xd2;
    *(uint8_t*)0x7fff001fee0c = 0x36;
    *(uint8_t*)0x7fff001fee0b = 0x17;
    *(uint8_t*)0x7fff001fee0a = 0xad;
    *(uint8_t*)0x7fff001fee09 = 0x3;
    *(uint64_t*)0x7fff001fee08 = v6196;

    // 0x18228d00f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x27;
    *(uint8_t*)0x7fff001fedb6 = 0x3e;
    *(uint8_t*)0x7fff001fedb5 = 0xf7;
    *(uint8_t*)0x7fff001fedb4 = 0x4e;
    *(uint8_t*)0x7fff001fedb3 = 0x19;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0x62;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x18228d055: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6277;

    // 0x18228d074: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6312;

    // 0x18228d090: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6345;

    // 0x18228d0af: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6380;

    // 0x18228d0ca: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6413;

    // 0x18228d0e5: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6446;

    // 0x18228d0fd: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xd4;
    *(uint8_t*)0x7fff001fee46 = 0x44;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x25;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v6181;

    // 0x18228d101: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v6472;

    // 0x18228d14f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6602;

    // 0x18228d185: mov qword ptr [r12 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
    *(uint64_t*)0x7fff001fee90 = v6664;

    // 0x18228d20a: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6853;

    // 0x18228d2b6: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x81;
    *(uint8_t*)0x7fff001fefa2 = 0x32;
    *(uint8_t*)0x7fff001fefa1 = 0x3c;
    *(uint64_t*)0x7fff001fefa0 = v7098;

    // 0x18228d339: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x3f;
    *(uint8_t*)0x7fff001fefae = 0xf0;
    *(uint8_t*)0x7fff001fefad = 0x88;
    *(uint8_t*)0x7fff001fefac = 0xc8;
    *(uint8_t*)0x7fff001fefab = 0xd9;
    *(uint8_t*)0x7fff001fefaa = 0xfb;
    *(uint8_t*)0x7fff001fefa9 = 0x9;
    *(uint64_t*)0x7fff001fefa8 = v7277;

    // 0x18228d398: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xf8;
    *(uint8_t*)0x7fff001fefca = 0x6d;
    *(uint8_t*)0x7fff001fefc9 = 0x3e;
    *(uint64_t*)0x7fff001fefc8 = v7400;

    // 0x18228d3aa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x24;
    *(uint8_t*)0x7fff001fefde = 0x77;
    *(uint8_t*)0x7fff001fefdd = 0x21;
    *(uint8_t*)0x7fff001fefdc = 0xd1;
    *(uint8_t*)0x7fff001fefdb = 0x5a;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v7419;

    // 0x18228d3bc: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7432;

    // 0x18228d3ce: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7445;

    // 0x18228d3e8: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t240;
    *(uint8_t*)0x7fff001feff6 = t241;
    *(uint8_t*)0x7fff001feff5 = t242;
    *(uint8_t*)0x7fff001feff4 = t243;
    *(uint8_t*)0x7fff001feff3 = t244;
    *(uint8_t*)0x7fff001feff2 = t245;
    *(uint8_t*)0x7fff001feff1 = t246;
    *(uint64_t*)0x7fff001feff0 = v7468;

    // 0x18222463f: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x182224644;

    // 0x18222464c: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x182224651;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t247;
    *(uint8_t*)0x7fff001feff6 = t248;
    *(uint8_t*)0x7fff001feff5 = t249;
    *(uint8_t*)0x7fff001feff4 = t250;
    *(uint8_t*)0x7fff001feff3 = t251;
    *(uint8_t*)0x7fff001feff2 = t252;
    *(uint8_t*)0x7fff001feff1 = t253;
    *(uint64_t*)0x7fff001feff0 = v7637;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t254;
    *(uint8_t*)0x7fff001fefee = t255;
    *(uint8_t*)0x7fff001fefed = t256;
    *(uint8_t*)0x7fff001fefec = t257;
    *(uint8_t*)0x7fff001fefeb = t258;
    *(uint8_t*)0x7fff001fefea = t259;
    *(uint8_t*)0x7fff001fefe9 = t260;
    *(uint64_t*)0x7fff001fefe8 = v7627;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t261;
    *(uint8_t*)0x7fff001fefe6 = t262;
    *(uint8_t*)0x7fff001fefe5 = t263;
    *(uint8_t*)0x7fff001fefe4 = t264;
    *(uint8_t*)0x7fff001fefe3 = t265;
    *(uint8_t*)0x7fff001fefe2 = t266;
    *(uint8_t*)0x7fff001fefe1 = t267;
    *(uint64_t*)0x7fff001fefe0 = v7593;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7649;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0xb408008d1d90031;
```
