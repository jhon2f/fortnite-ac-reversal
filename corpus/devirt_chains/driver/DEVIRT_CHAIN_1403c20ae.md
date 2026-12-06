# Devirtualized pseudocode — chain driver_1403c20ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c20ae` |
| seed | `0x602b6d09b6902e69` |
| insns_emulated | `4000` |
| expected_insns | `652` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5bb509eac7770d11` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 620 |
| raw mem_writes | 7625 |
| stmts after lifting | 8245 |
| constant-only writes before fold | 7705 |
| constant-only writes after fold  | 7705 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 7163 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0x5bb509eac776f365
   rcx = 0x0
   rdx = 0x140185d11
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5bb509eac7770d13
```

## CSE common sub-expressions

```
    t1 = (v4589 ^ v4585)
    t2 = (v4591 * v4585)
    t3 = (v4602 >> 0x3c)
    t4 = (v4611 >> 0x20)
    t5 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
    t6 = (v4620 ^ v4598)
    t7 = (v4636 ^ v4634)
    t8 = (v4640 * v4634)
    t9 = (v4651 >> 0x3c)
   t10 = (v4660 >> 0x20)
   t11 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t12 = (v4627 * v4585)
   t13 = (v4669 ^ v4647)
   t14 = (v4680 * v4634)
   t15 = (v4676 ^ v4687)
   t16 = (v4700 ^ v4698)
   t17 = (v4702 * v4698)
   t18 = (v4713 >> 0x3c)
   t19 = (v4722 >> 0x20)
   t20 = (v4724 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
   t21 = (v4738 ^ v4691)
   t22 = (v4731 ^ v4709)
   t23 = (v4747 * v4698)
   t24 = (v4754 ^ v4687)
   t25 = (v4765 ^ v4758)
   t26 = (v4767 | v4740)
   t27 = concat(0x0, ((v4808 == 1) ? 0x1 : 0x0))
   t28 = (v4814 ^ v4812)
   t29 = (v4818 * v4812)
   t30 = (v4829 >> 0x3c)
   t31 = (v4838 >> 0x20)
   t32 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
   t33 = (v4847 ^ v4825)
   t34 = (v4854 * v4812)
   t35 = (v4861 ^ v4687)
   t36 = concat(0x0, ((v4894 == 1) ? 0x1 : 0x0))
   t37 = (v4816 ^ v4900)
   t38 = (v4902 * v4900)
   t39 = (v4913 >> 0x3c)
   t40 = (v4922 >> 0x20)
   t41 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
   t42 = (v4931 ^ v4909)
   t43 = (v4945 * v4900)
   t44 = (v4952 ^ v4687)
   t45 = (v4981 + v4973)
   t46 = (v5044 - v5046)
   t47 = (v5072 - v5060)
   t48 = (v5084 + v5076)
   t49 = (v5100 - v5060)
   t50 = (v5120 + v5112)
   t51 = (v5174 - v5176)
   t52 = (v5194 - v5176)
   t53 = (v5225 + v5217)
   t54 = (v5449 - v5453)
   t55 = (v5463 + v5455)
   t56 = (v5490 - v5453)
   t57 = (v5510 + v5502)
   t58 = (v4956 - v5547)
   t59 = (v5563 + v5555)
   t60 = (v5619 * v5621)
   t61 = (v5666 - v5668)
   t62 = (v5853 - v5845)
   t63 = (v5863 + v5855)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2805)
  t149 = extract<55:48>(v2805)
  t150 = extract<47:40>(v2805)
  t151 = extract<39:32>(v2805)
  t152 = extract<31:24>(v2805)
  t153 = extract<23:16>(v2805)
  t154 = extract<15:8>(v2805)
  t155 = extract<63:56>(v2818)
  t156 = extract<55:48>(v2818)
  t157 = extract<47:40>(v2818)
  t158 = extract<39:32>(v2818)
  t159 = extract<31:24>(v2818)
  t160 = extract<23:16>(v2818)
  t161 = extract<15:8>(v2818)
  t162 = extract<63:56>(v2833)
  t163 = extract<55:48>(v2833)
  t164 = extract<47:40>(v2833)
  t165 = extract<39:32>(v2833)
  t166 = extract<31:24>(v2833)
  t167 = extract<23:16>(v2833)
  t168 = extract<15:8>(v2833)
  t169 = extract<63:56>(v2929)
  t170 = extract<55:48>(v2929)
  t171 = extract<47:40>(v2929)
  t172 = extract<39:32>(v2929)
  t173 = extract<31:24>(v2929)
  t174 = extract<23:16>(v2929)
  t175 = extract<15:8>(v2929)
  t176 = extract<63:56>(v2959)
  t177 = extract<55:48>(v2959)
  t178 = extract<47:40>(v2959)
  t179 = extract<39:32>(v2959)
  t180 = extract<31:24>(v2959)
  t181 = extract<23:16>(v2959)
  t182 = extract<15:8>(v2959)
  t183 = extract<63:56>(v2972)
  t184 = extract<55:48>(v2972)
  t185 = extract<47:40>(v2972)
  t186 = extract<39:32>(v2972)
  t187 = extract<31:24>(v2972)
  t188 = extract<23:16>(v2972)
  t189 = extract<15:8>(v2972)
  t190 = extract<63:56>(v2985)
  t191 = extract<55:48>(v2985)
  t192 = extract<47:40>(v2985)
  t193 = extract<39:32>(v2985)
  t194 = extract<31:24>(v2985)
  t195 = extract<23:16>(v2985)
  t196 = extract<15:8>(v2985)
  t197 = extract<63:56>(v2944)
  t198 = extract<55:48>(v2944)
  t199 = extract<47:40>(v2944)
  t200 = extract<39:32>(v2944)
  t201 = extract<31:24>(v2944)
  t202 = extract<23:16>(v2944)
  t203 = extract<15:8>(v2944)
  t204 = extract<63:56>(v2831)
  t205 = extract<55:48>(v2831)
  t206 = extract<47:40>(v2831)
  t207 = extract<39:32>(v2831)
  t208 = extract<31:24>(v2831)
  t209 = extract<23:16>(v2831)
  t210 = extract<15:8>(v2831)
  t211 = (v4872 - v4879)
  t212 = extract<63:56>(v5142)
  t213 = extract<55:48>(v5142)
  t214 = extract<47:40>(v5142)
  t215 = extract<39:32>(v5142)
  t216 = extract<31:24>(v5142)
  t217 = extract<23:16>(v5142)
  t218 = extract<15:8>(v5142)
  t219 = extract<63:56>(v5239)
  t220 = extract<55:48>(v5239)
  t221 = extract<47:40>(v5239)
  t222 = extract<39:32>(v5239)
  t223 = extract<31:24>(v5239)
  t224 = extract<23:16>(v5239)
  t225 = extract<15:8>(v5239)
  t226 = extract<63:56>(v5690)
  t227 = extract<55:48>(v5690)
  t228 = extract<47:40>(v5690)
  t229 = extract<39:32>(v5690)
  t230 = extract<31:24>(v5690)
  t231 = extract<23:16>(v5690)
  t232 = extract<15:8>(v5690)
  t233 = extract<63:56>(v5734)
  t234 = extract<55:48>(v5734)
  t235 = extract<47:40>(v5734)
  t236 = extract<39:32>(v5734)
  t237 = extract<31:24>(v5734)
  t238 = extract<23:16>(v5734)
  t239 = extract<15:8>(v5734)
  t240 = extract<63:56>(v5813)
  t241 = extract<55:48>(v5813)
  t242 = extract<47:40>(v5813)
  t243 = extract<39:32>(v5813)
  t244 = extract<31:24>(v5813)
  t245 = extract<23:16>(v5813)
  t246 = extract<15:8>(v5813)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141855e86: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142734537: mov rbp, rsp
    rbp = v2770;

    // 0x142734541: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142734549: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142734552: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14273455b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142734560: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x14273456f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142734581: mov rdi, r12
    rdi = v2673;

    // 0x14273458e: mov r10, qword ptr [rdi + 0xa8]
    r10 = v2315;

    // 0x1427345a9: mov rcx, r10
    rcx = v2869;

    // 0x1427345ac: mov rbx, r10
    rbx = v2869;

    // 0x1427345c6: mov r14, qword ptr [rdi + 0xc0]
    r14 = v2390;

    // 0x1427345d1: mov rdx, qword ptr [rdi + 0xe8]
    rdx = v2051;

    // 0x1427345df: mov r11, qword ptr [rdi + 0xf0]
    r11 = v2406;

    // 0x1427345e6: mov rdx, qword ptr [rdi + 0x100]
    rdx = v2055;

    // 0x1427345fb: mov r10, qword ptr [rdi + 0x150]
    r10 = v2403;

    // 0x142734606: mov r15, qword ptr [rdi + 0x158]
    r15 = v2059;

    // 0x142734611: mov rdi, qword ptr [rdi + 0x170]
    rdi = v2049;

    // 0x1427346eb: mov rdx, rax
    rdx = v3196;

    // 0x142734706: mov rsi, r14
    rsi = v2923;

    // 0x142734709: mov r10, r14
    r10 = v2923;

    // 0x14273481a: mov rax, rdx
    rax = v3594;

    // 0x1427348c8: add rsi, rcx
    rsi = v3782;

    // 0x1427348d0: mov rax, r11
    rax = v2942;

    // 0x1427348d7: mov r13, r11
    r13 = v2942;

    // 0x1427348eb: mov rdi, rbx
    rdi = v3836;

    // 0x1427348f9: mov r10, rcx
    r10 = v3849;

    // 0x14273490b: add r10, r8
    r10 = v3862;

    // 0x14273490e: mov r15, r10
    r15 = v3877;

    // 0x142734911: add r10, rdi
    r10 = v3842;

    // 0x14273492e: mov r8, r10
    r8 = v3887;

    // 0x142734934: add r8, r8
    r8 = v3915;

    // 0x142734937: add r10, rdi
    r10 = v3911;

    // 0x14273493a: mov rdi, r10
    rdi = v3930;

    // 0x14273493d: sub r10, r8
    r10 = v3930;

    // 0x14273496c: mov r13, qword ptr [rbp - 0x10]
    r13 = v2942;

    // 0x142734988: mov r13, r11
    r13 = v3904;

    // 0x1427349ed: add rdx, r13
    rdx = v4182;

    // 0x142734a08: mov r15, qword ptr [rbp - 0x10]
    r15 = v2942;

    // 0x142734a0c: mov rsi, r15
    rsi = v4235;

    // 0x142734a0f: xor rsi, rax
    rsi = v4233;

    // 0x142734a16: mov rcx, rsi
    rcx = v4246;

    // 0x142734a1d: mov rdx, rsi
    rdx = v4246;

    // 0x142734a34: mov rdi, r15
    rdi = v4235;

    // 0x142734a37: xor rdi, rsi
    rdi = v4282;

    // 0x142734a3e: mov rcx, rdi
    rcx = v4293;

    // 0x142734a45: mov rbx, rdi
    rbx = v4293;

    // 0x142734a64: mov rsi, r15
    rsi = v4235;

    // 0x142734a67: xor rsi, rax
    rsi = v4337;

    // 0x142734a6e: mov rcx, rsi
    rcx = v4348;

    // 0x142734a75: mov r8, rsi
    r8 = v4348;

    // 0x142734aa0: mov rsi, r15
    rsi = v4235;

    // 0x142734aa3: xor rsi, rax
    rsi = v4404;

    // 0x142734aaa: mov rcx, rsi
    rcx = v4415;

    // 0x142734ab1: mov r8, rsi
    r8 = v4415;

    // 0x142734af5: mov r8, r15
    r8 = v4235;

    // 0x142734af8: xor r8, rdi
    r8 = v4504;

    // 0x142734aff: mov rcx, r8
    rcx = v4515;

    // 0x142734b06: mov r9, r8
    r9 = v4515;

    // 0x142734b31: mov r13, rcx
    r13 = v4576;

    // 0x142734b3e: mov r8, qword ptr [rbp - 0x38]
    r8 = v2985;

    // 0x142734b42: mov rdi, r8
    rdi = v4587;

    // 0x142734b45: xor rdi, rsi
    rdi = t1;

    // 0x142734b48: imul rdi, rsi
    rdi = t2;

    // 0x142734b4c: mov rcx, rdi
    rcx = v4598;

    // 0x142734b4f: shr rcx, 0x3c
    rcx = t3;

    // 0x142734b53: mov rdx, rdi
    rdx = v4598;

    // 0x142734b56: shr rdx, 0x20
    rdx = t4;

    // 0x142734b5a: shr rdx, cl
    rdx = t5;

    // 0x142734b5d: xor rdx, rdi
    rdx = t6;

    // 0x142734b6a: mov r9, r8
    r9 = v4587;

    // 0x142734b6d: mov r10, r8
    r10 = v4587;

    // 0x142734b70: xor r9, rdi
    r9 = t7;

    // 0x142734b73: imul r9, rdi
    r9 = t8;

    // 0x142734b77: mov rcx, r9
    rcx = v4647;

    // 0x142734b7a: shr rcx, 0x3c
    rcx = t9;

    // 0x142734b7e: mov r8, r9
    r8 = v4647;

    // 0x142734b81: shr r8, 0x20
    r8 = t10;

    // 0x142734b85: shr r8, cl
    r8 = t11;

    // 0x142734b88: imul rdx, rsi
    rdx = t12;

    // 0x142734b8c: xor r8, r9
    r8 = t13;

    // 0x142734b8f: imul r8, rdi
    r8 = t14;

    // 0x142734b93: xor rdx, r8
    rdx = t15;

    // 0x142734ba0: mov rdi, r10
    rdi = v4638;

    // 0x142734ba3: xor rdi, rsi
    rdi = t16;

    // 0x142734ba6: imul rdi, rsi
    rdi = t17;

    // 0x142734baa: mov rcx, rdi
    rcx = v4709;

    // 0x142734bad: shr rcx, 0x3c
    rcx = t18;

    // 0x142734bb1: mov r9, rdi
    r9 = v4709;

    // 0x142734bb4: shr r9, 0x20
    r9 = t19;

    // 0x142734bb8: shr r9, cl
    r9 = t20;

    // 0x142734bc5: xor rcx, rdx
    rcx = t21;

    // 0x142734bc8: xor r9, rdi
    r9 = t22;

    // 0x142734bcb: imul r9, rsi
    r9 = t23;

    // 0x142734bcf: xor r9, r8
    r9 = t24;

    // 0x142734bdc: xor rdx, r9
    rdx = t25;

    // 0x142734be3: mov r14, qword ptr [rbp - 0x28]
    r14 = v2846;

    // 0x142734bf7: sub r9, rax
    r9 = v4789;

    // 0x142734bfe: or rdx, rcx
    rdx = t26;

    // 0x142734c01: sete r11b
    r11 = t27;

    // 0x142734c0f: mov rdi, r10
    rdi = v4638;

    // 0x142734c12: mov rdx, r10
    rdx = v4638;

    // 0x142734c15: xor rdi, rsi
    rdi = t28;

    // 0x142734c18: imul rdi, rsi
    rdi = t29;

    // 0x142734c1c: mov rcx, rdi
    rcx = v4825;

    // 0x142734c1f: shr rcx, 0x3c
    rcx = t30;

    // 0x142734c23: mov r10, rdi
    r10 = v4825;

    // 0x142734c26: shr r10, 0x20
    r10 = t31;

    // 0x142734c2a: shr r10, cl
    r10 = t32;

    // 0x142734c2d: xor r10, rdi
    r10 = t33;

    // 0x142734c30: imul r10, rsi
    r10 = t34;

    // 0x142734c37: xor r10, r8
    r10 = t35;

    // 0x142734c49: sete dil
    rdi = t36;

    // 0x142734c5b: xor rdx, r10
    rdx = t37;

    // 0x142734c5e: imul rdx, r10
    rdx = t38;

    // 0x142734c62: mov rcx, rdx
    rcx = v4909;

    // 0x142734c65: shr rcx, 0x3c
    rcx = t39;

    // 0x142734c69: mov r12, rdx
    r12 = v4909;

    // 0x142734c6c: shr r12, 0x20
    r12 = t40;

    // 0x142734c70: shr r12, cl
    r12 = t41;

    // 0x142734c75: xor r12, rdx
    r12 = t42;

    // 0x142734c78: imul r12, r10
    r12 = t43;

    // 0x142734c7c: xor r12, r8
    r12 = t44;

    // 0x142734c7f: mov rcx, r12
    rcx = v4956;

    // 0x142734c82: sub rcx, rax
    rcx = v4963;

    // 0x142734c85: sub rcx, r9
    rcx = v4965;

    // 0x142734c92: add rdx, rcx
    rdx = t45;

    // 0x142734c95: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x142734c99: add rax, rsi
    rax = v4991;

    // 0x142734c9c: add rax, r9
    rax = v4993;

    // 0x142734cb0: add rcx, rdx
    rcx = v5011;

    // 0x142734cb3: mov r9, rcx
    r9 = v5023;

    // 0x142734cba: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x142734cbe: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2972;

    // 0x142734cc2: sub rax, rcx
    rax = t46;

    // 0x142734cc9: add rax, rcx
    rax = v5046;

    // 0x142734cd6: mov r8, qword ptr [rbp - 0x30]
    r8 = v2923;

    // 0x142734cde: sub rcx, rax
    rcx = t47;

    // 0x142734ceb: add rdx, rcx
    rdx = t48;

    // 0x142734d00: sub rcx, rax
    rcx = t49;

    // 0x142734d03: sub rcx, rdx
    rcx = v5104;

    // 0x142734d10: add r8, rcx
    r8 = t50;

    // 0x142734d13: add rdx, rax
    rdx = v5060;

    // 0x142734d1a: add rdx, r8
    rdx = v5130;

    // 0x142734d1d: mov r8, qword ptr [rbp - 0x50]
    r8 = v2850;

    // 0x142734d32: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x142734d36: sub rax, rdx
    rax = t51;

    // 0x142734d3d: mov r9, r15
    r9 = v4782;

    // 0x142734d4d: sub rcx, rdx
    rcx = t52;

    // 0x142734d50: add rdx, rax
    rdx = v5176;

    // 0x142734d53: sub rcx, rax
    rcx = v5201;

    // 0x142734d60: add rax, rcx
    rax = t53;

    // 0x142734d67: add rax, rdx
    rax = v5209;

    // 0x142734d78: mov r8, qword ptr [rbp - 0x40]
    r8 = v2884;

    // 0x142734da3: sub rax, rdx
    rax = v5293;

    // 0x142734db7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2942;

    // 0x142734dbb: mov rax, qword ptr [rbp - 8]
    rax = v4182;

    // 0x142734dc6: mov rdx, r13
    rdx = v4583;

    // 0x142734dcd: add rcx, rax
    rcx = v5328;

    // 0x142734de1: mov r10, rcx
    r10 = v5355;

    // 0x142734e0e: sub rax, rcx
    rax = v5421;

    // 0x142734e2c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2959;

    // 0x142734e30: sub rax, rcx
    rax = t54;

    // 0x142734e3d: add r10, rax
    r10 = t55;

    // 0x142734e56: sub rax, rcx
    rax = t56;

    // 0x142734e59: sub rax, r10
    rax = v5494;

    // 0x142734e66: add r10, rax
    r10 = t57;

    // 0x142734e82: add rbx, r11
    rbx = v4471;

    // 0x142734e85: sub r12, rbx
    r12 = t58;

    // 0x142734e92: add r13, r12
    r13 = t59;

    // 0x142734ead: add rbx, r12
    rbx = v5579;

    // 0x142734eb4: mov rdx, r9
    rdx = v5190;

    // 0x142734eb7: sub r12, rbx
    r12 = v5575;

    // 0x142734ec4: add r14, r12
    r14 = v5603;

    // 0x142734ec7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5307;

    // 0x142734ed9: mov r8, qword ptr [rbp - 0x90]
    r8 = v2929;

    // 0x142734ee0: imul rax, r8
    rax = t60;

    // 0x142734ef6: mov r9, qword ptr [rbp - 0x98]
    r9 = v2946;

    // 0x142734f11: or rdi, rdx
    rdi = v5593;

    // 0x142734f14: mov r12, qword ptr [rbp - 0x60]
    r12 = v2805;

    // 0x142734f18: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2833;

    // 0x142734f1f: sub r12, rdx
    r12 = t61;

    // 0x142734f26: add r12, rdx
    r12 = v5668;

    // 0x142734f29: mov rdx, r12
    rdx = v5682;

    // 0x142734f2c: mov r12, qword ptr [rbp - 0x50]
    r12 = v2850;

    // 0x142734f38: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5276;

    // 0x142734f3c: add rdx, qword ptr [rbp - 0x40]
    rdx = v2884;

    // 0x142734f40: add rsi, rdx
    rsi = v5707;

    // 0x142734f4b: add rax, r8
    rax = v5621;

    // 0x142734f56: mov rax, qword ptr [rbp - 0x10]
    rax = v5355;

    // 0x142734f5a: add rax, qword ptr [rbp - 8]
    rax = v5753;

    // 0x142734f5e: add r15, rax
    r15 = v5755;

    // 0x142734f69: add rcx, r9
    rcx = v5637;

    // 0x142734f74: mov rax, qword ptr [rbp - 0x58]
    rax = v2959;

    // 0x142734f78: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5473;

    // 0x142734f7c: add rax, rcx
    rax = v5801;

    // 0x142734f7f: add r10, rax
    r10 = v5805;

    // 0x142734f94: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2846;

    // 0x142734f9b: mov r15, qword ptr [rbp - 0x30]
    r15 = v2923;

    // 0x142734fa2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2985;

    // 0x142734fa6: sub rcx, rax
    rcx = t62;

    // 0x142734fb3: add r8, rcx
    r8 = t63;

    // 0x142734fc3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4583;

    // 0x142734fce: sub r9, r8
    r9 = v5888;

    // 0x142734fe2: add r8, rax
    r8 = v5845;

    // 0x142734ff2: add rax, r10
    rax = v5928;

    // 0x142734ffd: add r11, qword ptr [rbp - 0x70]
    r11 = v5520;

    // 0x14273500e: add rax, r13
    rax = v5965;

    // 0x14273503d: add rax, r15
    rax = v5843;

    // 0x142735040: add rax, rbx
    rax = v6019;

    // 0x142735043: add rax, r14
    rax = v6027;

    // 0x14273505e: pop rbp
    rbp = v2057;

    // 0x1403e25d6: mov rsp, r12
    rsp = v5692;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5142;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5239;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5690;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5734;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5763;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v5782;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5813;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5936;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e25e6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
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
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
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
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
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

    // 0x1403c20c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141855e97: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141855ea8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142734536: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142734545: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xd5;
    *(uint8_t*)0x7fff001fedee = 0x78;
    *(uint8_t*)0x7fff001feded = 0xf8;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0xe7;
    *(uint8_t*)0x7fff001fedea = 0x6c;
    *(uint8_t*)0x7fff001fede9 = 0x9b;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14273454e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t148;
    *(uint8_t*)0x7fff001fedd6 = t149;
    *(uint8_t*)0x7fff001fedd5 = t150;
    *(uint8_t*)0x7fff001fedd4 = t151;
    *(uint8_t*)0x7fff001fedd3 = t152;
    *(uint8_t*)0x7fff001fedd2 = t153;
    *(uint8_t*)0x7fff001fedd1 = t154;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x142734557: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t155;
    *(uint8_t*)0x7fff001fee16 = t156;
    *(uint8_t*)0x7fff001fee15 = t157;
    *(uint8_t*)0x7fff001fee14 = t158;
    *(uint8_t*)0x7fff001fee13 = t159;
    *(uint8_t*)0x7fff001fee12 = t160;
    *(uint8_t*)0x7fff001fee11 = t161;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x142734568: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t162;
    *(uint8_t*)0x7fff001fedae = t163;
    *(uint8_t*)0x7fff001fedad = t164;
    *(uint8_t*)0x7fff001fedac = t165;
    *(uint8_t*)0x7fff001fedab = t166;
    *(uint8_t*)0x7fff001fedaa = t167;
    *(uint8_t*)0x7fff001feda9 = t168;
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x142734587: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfe09ab0941220f68;

    // 0x1427345c2: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2850;

    // 0x1427345d8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t169;
    *(uint8_t*)0x7fff001feda6 = t170;
    *(uint8_t*)0x7fff001feda5 = t171;
    *(uint8_t*)0x7fff001feda4 = t172;
    *(uint8_t*)0x7fff001feda3 = t173;
    *(uint8_t*)0x7fff001feda2 = t174;
    *(uint8_t*)0x7fff001feda1 = t175;
    *(uint64_t*)0x7fff001feda0 = v2929;

    // 0x1427345f4: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2946;

    // 0x142734602: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t176;
    *(uint8_t*)0x7fff001fedde = t177;
    *(uint8_t*)0x7fff001feddd = t178;
    *(uint8_t*)0x7fff001feddc = t179;
    *(uint8_t*)0x7fff001feddb = t180;
    *(uint8_t*)0x7fff001fedda = t181;
    *(uint8_t*)0x7fff001fedd9 = t182;
    *(uint64_t*)0x7fff001fedd8 = v2959;

    // 0x14273460d: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t183;
    *(uint8_t*)0x7fff001fee1e = t184;
    *(uint8_t*)0x7fff001fee1d = t185;
    *(uint8_t*)0x7fff001fee1c = t186;
    *(uint8_t*)0x7fff001fee1b = t187;
    *(uint8_t*)0x7fff001fee1a = t188;
    *(uint8_t*)0x7fff001fee19 = t189;
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x142734618: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t190;
    *(uint8_t*)0x7fff001fedfe = t191;
    *(uint8_t*)0x7fff001fedfd = t192;
    *(uint8_t*)0x7fff001fedfc = t193;
    *(uint8_t*)0x7fff001fedfb = t194;
    *(uint8_t*)0x7fff001fedfa = t195;
    *(uint8_t*)0x7fff001fedf9 = t196;
    *(uint64_t*)0x7fff001fedf8 = v2985;

    // 0x14273461c: mov qword ptr [rsi + r13], rdx
    *(uint8_t*)0x7fff001fed87 = t197;
    *(uint8_t*)0x7fff001fed86 = t198;
    *(uint8_t*)0x7fff001fed85 = t199;
    *(uint8_t*)0x7fff001fed84 = t200;
    *(uint8_t*)0x7fff001fed83 = t201;
    *(uint8_t*)0x7fff001fed82 = t202;
    *(uint8_t*)0x7fff001fed81 = t203;
    *(uint64_t*)0x7fff001fed80 = v2944;

    // 0x142734641: mov qword ptr [rsi + r13], rax
    *(uint8_t*)0x7fff001fed87 = t204;
    *(uint8_t*)0x7fff001fed86 = t205;
    *(uint8_t*)0x7fff001fed85 = t206;
    *(uint8_t*)0x7fff001fed84 = t207;
    *(uint8_t*)0x7fff001fed83 = t208;
    *(uint8_t*)0x7fff001fed82 = t209;
    *(uint8_t*)0x7fff001fed81 = t210;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x142734666: mov qword ptr [rdx + r13], r9
    *(uint8_t*)0x7fff001fed87 = t162;
    *(uint8_t*)0x7fff001fed86 = t163;
    *(uint8_t*)0x7fff001fed85 = t164;
    *(uint8_t*)0x7fff001fed84 = t165;
    *(uint8_t*)0x7fff001fed83 = t166;
    *(uint8_t*)0x7fff001fed82 = t167;
    *(uint8_t*)0x7fff001fed81 = t168;
    *(uint64_t*)0x7fff001fed80 = v2833;

    // 0x14273468b: mov qword ptr [rdx + r13], r15
    *(uint8_t*)0x7fff001fed87 = t183;
    *(uint8_t*)0x7fff001fed86 = t184;
    *(uint8_t*)0x7fff001fed85 = t185;
    *(uint8_t*)0x7fff001fed84 = t186;
    *(uint8_t*)0x7fff001fed83 = t187;
    *(uint8_t*)0x7fff001fed82 = t188;
    *(uint8_t*)0x7fff001fed81 = t189;
    *(uint64_t*)0x7fff001fed80 = v2972;

    // 0x1427346b0: mov qword ptr [rdx + r13], r10
    *(uint8_t*)0x7fff001fed87 = t176;
    *(uint8_t*)0x7fff001fed86 = t177;
    *(uint8_t*)0x7fff001fed85 = t178;
    *(uint8_t*)0x7fff001fed84 = t179;
    *(uint8_t*)0x7fff001fed83 = t180;
    *(uint8_t*)0x7fff001fed82 = t181;
    *(uint8_t*)0x7fff001fed81 = t182;
    *(uint64_t*)0x7fff001fed80 = v2959;

    // 0x1427346f5: mov qword ptr [rdx + r13], rsi
    *(uint64_t*)0x7fff001fed80 = v3215;

    // 0x14273470c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2923;

    // 0x142734727: mov qword ptr [rdx + r13], rax
    *(uint64_t*)0x7fff001fed80 = v3196;

    // 0x14273478a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x71;
    *(uint8_t*)0x7fff001fee0e = 0xe2;
    *(uint8_t*)0x7fff001fee0d = 0x18;
    *(uint8_t*)0x7fff001fee0c = 0x3a;
    *(uint8_t*)0x7fff001fee0b = 0xc1;
    *(uint8_t*)0x7fff001fee0a = 0xcd;
    *(uint8_t*)0x7fff001fee09 = 0x46;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x142734810: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x142734824: movdqu xmmword ptr [rax + r13], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0xa083d1ae7d1617d0;

    // 0x142734858: mov word ptr [rsi + r13], ax
    *(uint16_t*)0x7fff001fed80 = 0x1850;

    // 0x1427348d3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2942;

    // 0x142734907: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3862;

    // 0x142734957: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142734991: cmp qword ptr [rbp - 8], r15
    *(bytes<0>*)<sym> = v3862;

    // 0x14273499f: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001fed87 = 0xa0;
    *(uint8_t*)0x7fff001fed86 = 0x83;
    *(uint8_t*)0x7fff001fed85 = 0xb1;
    *(uint8_t*)0x7fff001fed84 = 0x92;
    *(uint8_t*)0x7fff001fed83 = 0xbb;
    *(uint8_t*)0x7fff001fed82 = 0x22;
    *(uint8_t*)0x7fff001fed81 = 0x8;
    *(uint64_t*)0x7fff001fed80 = v3734;

    // 0x1427349a3: cmp r11, r15
    *(bytes<0>*)<sym> = v3904;

    // 0x1427349cb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427349e2: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v4182;

    // 0x1427349fa: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x5b;
    *(uint8_t*)0x7fff001ff00e = 0xb5;
    *(uint8_t*)0x7fff001ff00d = 0x9;
    *(uint8_t*)0x7fff001ff00c = 0xea;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0x76;
    *(uint8_t*)0x7fff001ff009 = 0xf3;
    *(uint64_t*)0x7fff001ff008 = v4212;

    // 0x142734b24: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x86fb7a1088452b4;

    // 0x142734c46: cmp r10, rcx
    *(bytes<0>*)<sym> = t211;

    // 0x142734cb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0xd7;
    *(uint8_t*)0x7fff001fedb5 = 0x3d;
    *(uint8_t*)0x7fff001fedb4 = 0x94;
    *(uint8_t*)0x7fff001fedb3 = 0xce;
    *(uint8_t*)0x7fff001fedb2 = 0x93;
    *(uint8_t*)0x7fff001fedb1 = 0x60;
    *(uint64_t*)0x7fff001fedb0 = v5023;

    // 0x142734d21: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = 0x35;
    *(uint8_t*)0x7fff001fee46 = 0xd7;
    *(uint8_t*)0x7fff001fee45 = 0x3d;
    *(uint8_t*)0x7fff001fee44 = 0x94;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0x93;
    *(uint8_t*)0x7fff001fee41 = 0x60;
    *(uint64_t*)0x7fff001fee40 = v5031;

    // 0x142734d24: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v5142;

    // 0x142734d6a: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
    *(uint64_t*)0x7fff001fee70 = v5239;

    // 0x142734d91: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5276;

    // 0x142734db3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xb0;
    *(uint8_t*)0x7fff001fee1e = 0xa9;
    *(uint8_t*)0x7fff001fee1d = 0xb1;
    *(uint8_t*)0x7fff001fee1c = 0xfc;
    *(uint8_t*)0x7fff001fee1b = 0x53;
    *(uint8_t*)0x7fff001fee1a = 0x54;
    *(uint8_t*)0x7fff001fee19 = 0x82;
    *(uint64_t*)0x7fff001fee18 = v5307;

    // 0x142734dc9: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4583;

    // 0x142734de4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x5b;
    *(uint8_t*)0x7fff001fee26 = 0xb5;
    *(uint8_t*)0x7fff001fee25 = 0x9;
    *(uint8_t*)0x7fff001fee24 = 0xea;
    *(uint8_t*)0x7fff001fee23 = 0xc7;
    *(uint8_t*)0x7fff001fee22 = 0x76;
    *(uint8_t*)0x7fff001fee21 = 0xf3;
    *(uint64_t*)0x7fff001fee20 = v5355;

    // 0x142734df9: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5400;

    // 0x142734e44: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5473;

    // 0x142734e6d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xba;
    *(uint8_t*)0x7fff001fedc6 = 0x5f;
    *(uint8_t*)0x7fff001fedc5 = 0x59;
    *(uint8_t*)0x7fff001fedc4 = 0x1d;
    *(uint8_t*)0x7fff001fedc3 = 0x41;
    *(uint8_t*)0x7fff001fedc2 = 0x4f;
    *(uint8_t*)0x7fff001fedc1 = 0xfc;
    *(uint64_t*)0x7fff001fedc0 = v5520;

    // 0x142734f30: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
    *(uint64_t*)0x7fff001feec8 = v5690;

    // 0x142734f43: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5715;

    // 0x142734f4e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v5734;

    // 0x142734f61: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x5b;
    *(uint8_t*)0x7fff001fef36 = 0xb5;
    *(uint8_t*)0x7fff001fef35 = 0x9;
    *(uint8_t*)0x7fff001fef34 = 0xea;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0x76;
    *(uint8_t*)0x7fff001fef31 = 0xf3;
    *(uint64_t*)0x7fff001fef30 = v5763;

    // 0x142734f6c: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5782;

    // 0x142734f82: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v5813;

    // 0x142734ff5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x18;
    *(uint8_t*)0x7fff001fefb1 = 0x5d;
    *(uint64_t*)0x7fff001fefb0 = v5936;

    // 0x142735011: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0x88;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0xe4;
    *(uint8_t*)0x7fff001fefda = 0x5b;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v5973;

    // 0x142735027: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x48;
    *(uint8_t*)0x7fff001fefe6 = 0x8a;
    *(uint8_t*)0x7fff001fefe5 = 0x20;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x18;
    *(uint8_t*)0x7fff001fefe2 = 0x59;
    *(uint8_t*)0x7fff001fefe1 = 0x73;
    *(uint64_t*)0x7fff001fefe0 = v5994;

    // 0x1403e25d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1403e25de;

    // 0x1403e25e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1403e25ea;

    // 0x5bb509eac7770d11: add byte ptr [rax], al
    *(uint8_t*)0x5bb509eac776f365 = 0xd3;
```
