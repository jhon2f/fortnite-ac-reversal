# Devirtualized pseudocode — chain driver_1403d5035

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5035` |
| seed | `0x62e5d3f6ffd40cd0` |
| insns_emulated | `4000` |
| expected_insns | `821` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd6b1850945a2d77` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 791 |
| raw mem_writes | 7200 |
| stmts after lifting | 7991 |
| constant-only writes before fold | 7355 |
| constant-only writes after fold  | 7355 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 6756 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xcd6b1850945a151d
   rcx = 0x600000000400
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcd6b1850945a2d79
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3229 - v2792)
    t3 = (v3242 - v2916)
    t4 = (v2960 ^ v2059)
    t5 = (v2916 + v3606)
    t6 = (v4725 ^ v4721)
    t7 = (v4727 * v4721)
    t8 = (v4738 >> 0x3c)
    t9 = (v4747 >> 0x20)
   t10 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t11 = (v4756 ^ v4734)
   t12 = (v4775 * v4721)
   t13 = (v4788 ^ v4786)
   t14 = (v4790 * v4786)
   t15 = (v4801 >> 0x3c)
   t16 = (v4810 >> 0x20)
   t17 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t18 = (v4819 ^ v4797)
   t19 = (v4826 * v4786)
   t20 = (v4833 ^ v4782)
   t21 = (v4723 ^ v4844)
   t22 = (v4848 * v4844)
   t23 = (v4859 >> 0x3c)
   t24 = (v4868 >> 0x20)
   t25 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t26 = (v4884 ^ v4837)
   t27 = (v4877 ^ v4855)
   t28 = (v4906 * v4844)
   t29 = (v4913 ^ v4782)
   t30 = (v4926 ^ v4924)
   t31 = (v4930 * v4924)
   t32 = (v4941 >> 0x3c)
   t33 = (v4950 >> 0x20)
   t34 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
   t35 = (v4966 ^ v4917)
   t36 = (v4959 ^ v4937)
   t37 = (v4988 * v4924)
   t38 = (v4995 ^ v4782)
   t39 = (v5006 ^ v4999)
   t40 = (v5066 | v4893)
   t41 = (v5068 | v5015)
   t42 = concat(0x0, ((v5080 == 1) ? 0x1 : 0x0))
   t43 = (v5108 ^ v5106)
   t44 = (v5110 * v5106)
   t45 = (v5121 >> 0x3c)
   t46 = (v5130 >> 0x20)
   t47 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
   t48 = (v5139 ^ v5117)
   t49 = (v5146 * v5106)
   t50 = (v5153 ^ v4782)
   t51 = (v5193 + v5185)
   t52 = (v5678 - v5676)
   t53 = (v5702 - v5694)
   t54 = (v5720 - v5694)
   t55 = (v5766 - v5730)
   t56 = (v5882 - v5875)
   t57 = (v5884 + v5892)
   t58 = (v6067 - v6059)
   t59 = (v6077 + v6069)
   t60 = (v6135 | v4886)
   t61 = (v6137 | v4968)
   t62 = concat(0x6000000004, ((v6174 == 0) ? 0x1 : 0x0))
   t63 = concat(0x6000000004, (((v6174 == 0) ? 0x1 : 0x0) | 0x1))
   t64 = concat(0x6000000004, ((((v6174 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d))
   t65 = zext<?>(v6267)
   t66 = (v6277 * v6152)
   t67 = (v6362 - v6360)
   t68 = (v6372 + v6364)
   t69 = (v6452 - v6445)
   t70 = (v6454 + v6462)
   t71 = (v6484 - v6476)
   t72 = (v6486 + v6462)
   t73 = extract<63:56>(v2048)
   t74 = extract<55:48>(v2048)
   t75 = extract<47:40>(v2048)
   t76 = extract<39:32>(v2048)
   t77 = extract<31:24>(v2048)
   t78 = extract<23:16>(v2048)
   t79 = extract<15:8>(v2048)
   t80 = extract<63:56>(v2050)
   t81 = extract<55:48>(v2050)
   t82 = extract<47:40>(v2050)
   t83 = extract<39:32>(v2050)
   t84 = extract<31:24>(v2050)
   t85 = extract<23:16>(v2050)
   t86 = extract<15:8>(v2050)
   t87 = extract<63:56>(v2054)
   t88 = extract<55:48>(v2054)
   t89 = extract<47:40>(v2054)
   t90 = extract<39:32>(v2054)
   t91 = extract<31:24>(v2054)
   t92 = extract<23:16>(v2054)
   t93 = extract<15:8>(v2054)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2053)
  t116 = extract<55:48>(v2053)
  t117 = extract<47:40>(v2053)
  t118 = extract<39:32>(v2053)
  t119 = extract<31:24>(v2053)
  t120 = extract<23:16>(v2053)
  t121 = extract<15:8>(v2053)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2057)
  t130 = extract<55:48>(v2057)
  t131 = extract<47:40>(v2057)
  t132 = extract<39:32>(v2057)
  t133 = extract<31:24>(v2057)
  t134 = extract<23:16>(v2057)
  t135 = extract<15:8>(v2057)
  t136 = extract<63:56>(v2403)
  t137 = extract<55:48>(v2403)
  t138 = extract<47:40>(v2403)
  t139 = extract<39:32>(v2403)
  t140 = extract<31:24>(v2403)
  t141 = extract<23:16>(v2403)
  t142 = extract<15:8>(v2403)
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2049)
  t151 = extract<55:48>(v2049)
  t152 = extract<47:40>(v2049)
  t153 = extract<39:32>(v2049)
  t154 = extract<31:24>(v2049)
  t155 = extract<23:16>(v2049)
  t156 = extract<15:8>(v2049)
  t157 = extract<63:56>(v2792)
  t158 = extract<55:48>(v2792)
  t159 = extract<47:40>(v2792)
  t160 = extract<39:32>(v2792)
  t161 = extract<31:24>(v2792)
  t162 = extract<23:16>(v2792)
  t163 = extract<15:8>(v2792)
  t164 = extract<63:56>(v3229)
  t165 = extract<55:48>(v3229)
  t166 = extract<47:40>(v3229)
  t167 = extract<39:32>(v3229)
  t168 = extract<31:24>(v3229)
  t169 = extract<23:16>(v3229)
  t170 = extract<15:8>(v3229)
  t171 = extract<63:56>(v3262)
  t172 = extract<55:48>(v3262)
  t173 = extract<47:40>(v3262)
  t174 = extract<39:32>(v3262)
  t175 = extract<31:24>(v3262)
  t176 = extract<23:16>(v3262)
  t177 = extract<15:8>(v3262)
  t178 = extract<63:56>(v3633)
  t179 = extract<55:48>(v3633)
  t180 = extract<47:40>(v3633)
  t181 = extract<39:32>(v3633)
  t182 = extract<31:24>(v3633)
  t183 = extract<23:16>(v3633)
  t184 = extract<15:8>(v3633)
  t185 = extract<63:56>(v3646)
  t186 = extract<55:48>(v3646)
  t187 = extract<47:40>(v3646)
  t188 = extract<39:32>(v3646)
  t189 = extract<31:24>(v3646)
  t190 = extract<23:16>(v3646)
  t191 = extract<15:8>(v3646)
  t192 = extract<63:56>(v3672)
  t193 = extract<55:48>(v3672)
  t194 = extract<47:40>(v3672)
  t195 = extract<39:32>(v3672)
  t196 = extract<31:24>(v3672)
  t197 = extract<23:16>(v3672)
  t198 = extract<15:8>(v3672)
  t199 = extract<63:56>(v3698)
  t200 = extract<55:48>(v3698)
  t201 = extract<47:40>(v3698)
  t202 = extract<39:32>(v3698)
  t203 = extract<31:24>(v3698)
  t204 = extract<23:16>(v3698)
  t205 = extract<15:8>(v3698)
  t206 = extract<63:56>(v3711)
  t207 = extract<55:48>(v3711)
  t208 = extract<47:40>(v3711)
  t209 = extract<39:32>(v3711)
  t210 = extract<31:24>(v3711)
  t211 = extract<23:16>(v3711)
  t212 = extract<15:8>(v3711)
  t213 = extract<63:56>(v3724)
  t214 = extract<55:48>(v3724)
  t215 = extract<47:40>(v3724)
  t216 = extract<39:32>(v3724)
  t217 = extract<31:24>(v3724)
  t218 = extract<23:16>(v3724)
  t219 = extract<15:8>(v3724)
  t220 = extract<63:56>(v4886)
  t221 = extract<55:48>(v4886)
  t222 = extract<47:40>(v4886)
  t223 = extract<39:32>(v4886)
  t224 = extract<31:24>(v4886)
  t225 = extract<23:16>(v4886)
  t226 = extract<15:8>(v4886)
  t227 = extract<63:56>(v4968)
  t228 = extract<55:48>(v4968)
  t229 = extract<47:40>(v4968)
  t230 = extract<39:32>(v4968)
  t231 = extract<31:24>(v4968)
  t232 = extract<23:16>(v4968)
  t233 = extract<15:8>(v4968)
  t234 = extract<63:56>(v5008)
  t235 = extract<55:48>(v5008)
  t236 = extract<47:40>(v5008)
  t237 = extract<39:32>(v5008)
  t238 = extract<31:24>(v5008)
  t239 = extract<23:16>(v5008)
  t240 = extract<15:8>(v5008)
  t241 = extract<63:56>(v5157)
  t242 = extract<55:48>(v5157)
  t243 = extract<47:40>(v5157)
  t244 = extract<39:32>(v5157)
  t245 = extract<31:24>(v5157)
  t246 = extract<23:16>(v5157)
  t247 = extract<15:8>(v5157)
  t248 = ((((v6174 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d)
  t249 = zext<?>(v6266)
  t250 = extract<63:56>(v6288)
  t251 = extract<55:48>(v6288)
  t252 = extract<47:40>(v6288)
  t253 = extract<39:32>(v6288)
  t254 = extract<31:24>(v6288)
  t255 = extract<23:16>(v6288)
  t256 = extract<15:8>(v6288)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401716b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cc2b04: mov rbp, rsp
    rbp = v2770;

    // 0x140cc2b0e: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x140cc2b16: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140cc2b25: sub rax, r14
    rax = t1;

    // 0x140cc2b63: mov r10, rdi
    r10 = v2867;

    // 0x140cc2b7d: mov rdi, rsi
    rdi = v2848;

    // 0x140cc2b88: imul r9, rax
    r9 = v2798;

    // 0x140cc2b9e: mov rsi, rcx
    rsi = v2937;

    // 0x140cc2bbb: mov r8, rcx
    r8 = v2952;

    // 0x140cc2bfd: add r11, rax
    r11 = v2964;

    // 0x140cc2c24: sub rcx, rax
    rcx = v3061;

    // 0x140cc2c34: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140cc2c46: add r11, rax
    r11 = v3100;

    // 0x140cc2c49: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140cc2c55: mov r10, rsi
    r10 = v2939;

    // 0x140cc2c5c: add r11, rdx
    r11 = v3108;

    // 0x140cc2c5f: mov rsi, rdi
    rsi = v3116;

    // 0x140cc2c70: mov rax, rsi
    rax = v3145;

    // 0x140cc2c76: mov rcx, rax
    rcx = v3156;

    // 0x140cc2ca6: mov rdi, rdx
    rdi = v3215;

    // 0x140cc2cab: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140cc2cba: sub rsi, r14
    rsi = t2;

    // 0x140cc2cbd: sub rsi, r9
    rsi = t3;

    // 0x140cc2cc4: xor r8, qword ptr [r12 + 0x158]
    r8 = t4;

    // 0x140cc2cd3: add rax, rcx
    rax = v3161;

    // 0x140cc2d11: mov r10, rax
    r10 = v3280;

    // 0x140cc2d1e: mov r15, rax
    r15 = v3280;

    // 0x140cc2d55: mov r12, rax
    r12 = v3280;

    // 0x140cc2d92: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x140cc2d96: lea rax, [r9 + rax]
    rax = t5;

    // 0x140cc2d9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x140cc2da2: mov rdi, qword ptr [rdx]
    rdi = v2710;

    // 0x140cc2da9: mov rdi, qword ptr [rdx + 8]
    rdi = v2048;

    // 0x140cc2db1: mov rdi, qword ptr [rdx + 0x30]
    rdi = v2050;

    // 0x140cc2dc7: mov rdi, qword ptr [rdx + 0x50]
    rdi = v2054;

    // 0x140cc2dcf: mov rdi, qword ptr [rdx + 0xc0]
    rdi = v2390;

    // 0x140cc2ddd: mov r9, qword ptr [rdx + 0xe8]
    r9 = v2051;

    // 0x140cc2deb: mov r9, qword ptr [rdx + 0xf8]
    r9 = v2053;

    // 0x140cc2df6: mov r9, qword ptr [rdx + 0x170]
    r9 = v2049;

    // 0x140cc2e26: mov rax, rbx
    rax = v3737;

    // 0x140cc2e2c: mov r8, rcx
    r8 = v3771;

    // 0x140cc2e36: mov rcx, rax
    rcx = v3780;

    // 0x140cc2e39: mov r15, qword ptr [rbp - 0x20]
    r15 = v2867;

    // 0x140cc2e4b: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x140cc2e58: sub rdx, rcx
    rdx = v3828;

    // 0x140cc2e68: sub rax, rcx
    rax = v3780;

    // 0x140cc2e6b: add rcx, r8
    rcx = v3788;

    // 0x140cc2e6e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2848;

    // 0x140cc2e76: add rcx, rsi
    rcx = v3862;

    // 0x140cc2e79: sub rax, rsi
    rax = v3854;

    // 0x140cc2e81: add rax, rcx
    rax = v3876;

    // 0x140cc2e92: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3116;

    // 0x140cc2e96: mov rsi, rdi
    rsi = v3917;

    // 0x140cc2ea3: xor rsi, rax
    rsi = v3921;

    // 0x140cc2eaa: mov rcx, rsi
    rcx = v3930;

    // 0x140cc2eb1: mov rdx, rsi
    rdx = v3930;

    // 0x140cc2ebe: mov rsi, rdi
    rsi = v3917;

    // 0x140cc2ec1: mov r10, rdi
    r10 = v3917;

    // 0x140cc2ece: xor rsi, rdi
    rsi = v3970;

    // 0x140cc2ed5: mov rcx, rsi
    rcx = v3979;

    // 0x140cc2edc: mov r8, rsi
    r8 = v3979;

    // 0x140cc2ee3: shr r8, cl
    r8 = v3994;

    // 0x140cc2ef1: mov r9, r8
    r9 = v4019;

    // 0x140cc2ef4: mov rax, r10
    rax = v3968;

    // 0x140cc2f01: xor rax, rsi
    rax = v4027;

    // 0x140cc2f08: mov rcx, rax
    rcx = v4036;

    // 0x140cc2f0f: mov rdi, rax
    rdi = v4036;

    // 0x140cc2f30: mov rax, r10
    rax = v3968;

    // 0x140cc2f3d: xor rax, rsi
    rax = v4094;

    // 0x140cc2f44: mov rcx, rax
    rcx = v4103;

    // 0x140cc2f4b: mov rdi, rax
    rdi = v4103;

    // 0x140cc2f8c: mov rdi, r10
    rdi = v3968;

    // 0x140cc2f99: xor rdi, r8
    rdi = v4205;

    // 0x140cc2fa0: mov rcx, rdi
    rcx = v4214;

    // 0x140cc2fa7: mov r9, rdi
    r9 = v4214;

    // 0x140cc2fd2: mov r10, rcx
    r10 = v4275;

    // 0x140cc2fe3: mov r12, rbx
    r12 = v3737;

    // 0x140cc2fe6: mov rdx, rbx
    rdx = v3737;

    // 0x140cc2fe9: xor rdx, r8
    rdx = v4295;

    // 0x140cc2ff0: mov rcx, rdx
    rcx = v4308;

    // 0x140cc2ff7: mov rsi, rdx
    rsi = v4308;

    // 0x140cc2ffe: shr rsi, cl
    rsi = v4323;

    // 0x140cc300e: mov r9, rbx
    r9 = v3737;

    // 0x140cc3011: xor r9, rdi
    r9 = v4344;

    // 0x140cc3018: mov rcx, r9
    rcx = v4355;

    // 0x140cc301f: mov rdx, r9
    rdx = v4355;

    // 0x140cc3041: mov r8, rbx
    r8 = v3737;

    // 0x140cc3044: xor r8, rdi
    r8 = v4406;

    // 0x140cc304b: mov rcx, r8
    rcx = v4417;

    // 0x140cc3052: mov r9, r8
    r9 = v4417;

    // 0x140cc3084: mov r11, r14
    r11 = v3811;

    // 0x140cc309b: sub rsi, rax
    rsi = v4508;

    // 0x140cc30b2: mov r8, r12
    r8 = v4297;

    // 0x140cc30b5: xor r8, rdi
    r8 = v4531;

    // 0x140cc30bc: mov rcx, r8
    rcx = v4542;

    // 0x140cc30c3: mov r9, r8
    r9 = v4542;

    // 0x140cc30ed: mov rbx, rdi
    rbx = v4613;

    // 0x140cc30fe: mov r9, r12
    r9 = v4297;

    // 0x140cc3101: xor r9, r8
    r9 = v4619;

    // 0x140cc3108: mov rcx, r9
    rcx = v4630;

    // 0x140cc310f: mov r10, r9
    r10 = v4630;

    // 0x140cc3129: add rsi, rax
    rsi = v4482;

    // 0x140cc312c: sub r10, rsi
    r10 = v4688;

    // 0x140cc3146: mov r9, qword ptr [rbp - 0x50]
    r9 = v3672;

    // 0x140cc314a: mov rdi, r9
    rdi = v4723;

    // 0x140cc314d: xor rdi, rdx
    rdi = t6;

    // 0x140cc3150: imul rdi, rdx
    rdi = t7;

    // 0x140cc3154: mov rcx, rdi
    rcx = v4734;

    // 0x140cc3157: shr rcx, 0x3c
    rcx = t8;

    // 0x140cc315b: mov rax, rdi
    rax = v4734;

    // 0x140cc315e: shr rax, 0x20
    rax = t9;

    // 0x140cc3162: shr rax, cl
    rax = t10;

    // 0x140cc3169: add r8, rsi
    r8 = v4695;

    // 0x140cc316c: xor rax, rdi
    rax = t11;

    // 0x140cc316f: imul rax, rdx
    rax = t12;

    // 0x140cc317d: mov rdi, r9
    rdi = v4723;

    // 0x140cc3180: xor rdi, rdx
    rdi = t13;

    // 0x140cc3183: imul rdi, rdx
    rdi = t14;

    // 0x140cc3187: mov rcx, rdi
    rcx = v4797;

    // 0x140cc318a: shr rcx, 0x3c
    rcx = t15;

    // 0x140cc318e: mov rsi, rdi
    rsi = v4797;

    // 0x140cc3191: shr rsi, 0x20
    rsi = t16;

    // 0x140cc3195: shr rsi, cl
    rsi = t17;

    // 0x140cc3198: xor rsi, rdi
    rsi = t18;

    // 0x140cc319b: imul rsi, rdx
    rsi = t19;

    // 0x140cc319f: xor rsi, rax
    rsi = t20;

    // 0x140cc31ac: mov rbx, r9
    rbx = v4723;

    // 0x140cc31af: xor r9, rdi
    r9 = t21;

    // 0x140cc31b2: imul r9, rdi
    r9 = t22;

    // 0x140cc31b6: mov rcx, r9
    rcx = v4855;

    // 0x140cc31b9: shr rcx, 0x3c
    rcx = t23;

    // 0x140cc31bd: mov rdx, r9
    rdx = v4855;

    // 0x140cc31c0: shr rdx, 0x20
    rdx = t24;

    // 0x140cc31c4: shr rdx, cl
    rdx = t25;

    // 0x140cc31d1: xor rcx, rsi
    rcx = t26;

    // 0x140cc31d4: mov r10, rcx
    r10 = v4886;

    // 0x140cc31de: xor rdx, r9
    rdx = t27;

    // 0x140cc31e1: imul rdx, rdi
    rdx = t28;

    // 0x140cc31e5: xor rdx, rax
    rdx = t29;

    // 0x140cc31f2: mov rdi, rbx
    rdi = v4846;

    // 0x140cc31f5: mov r14, rbx
    r14 = v4846;

    // 0x140cc31f8: xor rdi, rsi
    rdi = t30;

    // 0x140cc31fb: imul rdi, rsi
    rdi = t31;

    // 0x140cc31ff: mov rcx, rdi
    rcx = v4937;

    // 0x140cc3202: shr rcx, 0x3c
    rcx = t32;

    // 0x140cc3206: mov r9, rdi
    r9 = v4937;

    // 0x140cc3209: shr r9, 0x20
    r9 = t33;

    // 0x140cc320d: shr r9, cl
    r9 = t34;

    // 0x140cc321a: xor rcx, rdx
    rcx = t35;

    // 0x140cc321d: mov rbx, rcx
    rbx = v4968;

    // 0x140cc3227: xor r9, rdi
    r9 = t36;

    // 0x140cc322a: imul r9, rsi
    r9 = t37;

    // 0x140cc322e: xor r9, rax
    r9 = t38;

    // 0x140cc323b: xor rcx, r9
    rcx = t39;

    // 0x140cc323e: mov rsi, rcx
    rsi = v5008;

    // 0x140cc324b: mov rdx, r13
    rdx = v3870;

    // 0x140cc325a: sub rdi, r8
    rdi = v5039;

    // 0x140cc3268: mov rcx, rbx
    rcx = v4975;

    // 0x140cc326b: or rcx, r10
    rcx = t40;

    // 0x140cc326e: or rcx, rsi
    rcx = t41;

    // 0x140cc3276: sete cl
    rcx = t42;

    // 0x140cc327b: mov r15, rcx
    r15 = v5086;

    // 0x140cc328c: mov rsi, r14
    rsi = v4928;

    // 0x140cc328f: xor rsi, rdx
    rsi = t43;

    // 0x140cc3292: imul rsi, rdx
    rsi = t44;

    // 0x140cc3296: mov rcx, rsi
    rcx = v5117;

    // 0x140cc3299: shr rcx, 0x3c
    rcx = t45;

    // 0x140cc329d: mov r9, rsi
    r9 = v5117;

    // 0x140cc32a0: shr r9, 0x20
    r9 = t46;

    // 0x140cc32a4: shr r9, cl
    r9 = t47;

    // 0x140cc32a7: xor r9, rsi
    r9 = t48;

    // 0x140cc32aa: imul r9, rdx
    r9 = t49;

    // 0x140cc32ae: xor r9, rax
    r9 = t50;

    // 0x140cc32b8: mov rax, r9
    rax = v5157;

    // 0x140cc32bb: sub rax, r8
    rax = v5175;

    // 0x140cc32be: sub rax, rdi
    rax = v5177;

    // 0x140cc32cb: add rsi, rax
    rsi = t51;

    // 0x140cc32d8: mov rax, r12
    rax = v4297;

    // 0x140cc32db: xor rax, r10
    rax = v5203;

    // 0x140cc32e2: mov rcx, rax
    rcx = v5214;

    // 0x140cc32e9: mov rdx, rax
    rdx = v5214;

    // 0x140cc3300: mov r13, r12
    r13 = v4297;

    // 0x140cc3303: xor r13, rbx
    r13 = v5250;

    // 0x140cc330a: mov rcx, r13
    rcx = v5261;

    // 0x140cc3311: mov rax, r13
    rax = v5261;

    // 0x140cc3333: mov rbx, r12
    rbx = v4297;

    // 0x140cc3336: xor rbx, r10
    rbx = v5312;

    // 0x140cc333d: mov rcx, rbx
    rcx = v5323;

    // 0x140cc3344: mov r13, rbx
    r13 = v5323;

    // 0x140cc3379: mov r14, qword ptr [rbp - 0x28]
    r14 = v2939;

    // 0x140cc3384: add r11, r8
    r11 = v4767;

    // 0x140cc3391: sub r13, r11
    r13 = v5413;

    // 0x140cc33b2: mov r15, r12
    r15 = v4297;

    // 0x140cc33b5: xor r15, r10
    r15 = v5456;

    // 0x140cc33bc: mov rcx, r15
    rcx = v5467;

    // 0x140cc33c3: mov r14, r15
    r14 = v5467;

    // 0x140cc33fe: xor r12, r14
    r12 = v5537;

    // 0x140cc3405: mov rcx, r12
    rcx = v5546;

    // 0x140cc340c: mov r9, r12
    r9 = v5546;

    // 0x140cc3424: mov rax, r9
    rax = v5586;

    // 0x140cc3427: sub rax, r8
    rax = v5604;

    // 0x140cc342a: sub rax, rdi
    rax = v5606;

    // 0x140cc342d: sub rax, rsi
    rax = v5614;

    // 0x140cc3430: sub rax, r13
    rax = v5622;

    // 0x140cc3440: add r11, qword ptr [rbp - 0x70]
    r11 = v3620;

    // 0x140cc3444: add r11, r13
    r11 = v5648;

    // 0x140cc344b: add r11, rcx
    r11 = v5656;

    // 0x140cc344e: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3659;

    // 0x140cc3455: mov rax, qword ptr [rbp - 0x50]
    rax = v3672;

    // 0x140cc3459: sub rax, r15
    rax = t52;

    // 0x140cc345c: mov r9, qword ptr [rbp - 0x58]
    r9 = v4490;

    // 0x140cc3464: add rax, r15
    rax = v5676;

    // 0x140cc3467: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3633;

    // 0x140cc346b: sub rbx, rax
    rbx = t53;

    // 0x140cc346e: mov r12, qword ptr [rbp - 0x80]
    r12 = v4659;

    // 0x140cc3472: mov rcx, r12
    rcx = v5712;

    // 0x140cc3479: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3262;

    // 0x140cc3480: sub rsi, rax
    rsi = t54;

    // 0x140cc3483: mov r8, rax
    r8 = v5694;

    // 0x140cc3486: sub rsi, rcx
    rsi = v5722;

    // 0x140cc3489: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5049;

    // 0x140cc3495: mov rdi, rsi
    rdi = v5742;

    // 0x140cc3498: sub rbx, rax
    rbx = v5704;

    // 0x140cc349b: add rax, r8
    rax = v5730;

    // 0x140cc349e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3711;

    // 0x140cc34a2: sub rsi, r8
    rsi = t55;

    // 0x140cc34a5: sub rsi, rcx
    rsi = v5768;

    // 0x140cc34a8: sub rsi, rdi
    rsi = v5776;

    // 0x140cc34ab: mov rcx, rbx
    rcx = v5750;

    // 0x140cc34ae: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5086;

    // 0x140cc34b6: add rax, rcx
    rax = v5758;

    // 0x140cc34b9: sub rsi, rcx
    rsi = v5784;

    // 0x140cc34bc: sub rbx, rcx
    rbx = v5750;

    // 0x140cc34bf: mov r8, qword ptr [rbp - 0x40]
    r8 = v5423;

    // 0x140cc34c7: add rax, rsi
    rax = v5800;

    // 0x140cc34ca: mov rcx, rbx
    rcx = v5816;

    // 0x140cc34cd: sub rcx, rsi
    rcx = v5838;

    // 0x140cc34d4: add rcx, rax
    rcx = v5830;

    // 0x140cc34e5: mov r13, qword ptr [rbp - 0x48]
    r13 = v2794;

    // 0x140cc34ec: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3646;

    // 0x140cc34f3: sub r14, rax
    r14 = t56;

    // 0x140cc3500: add r14, rcx
    r14 = t57;

    // 0x140cc3503: mov rsi, rdx
    rsi = v5740;

    // 0x140cc3506: or rsi, r9
    rsi = v5688;

    // 0x140cc3509: or rsi, rdi
    rsi = v5794;

    // 0x140cc350c: or rsi, r12
    rsi = v5712;

    // 0x140cc350f: mov rbx, r8
    rbx = v5824;

    // 0x140cc3512: mov rdi, r8
    rdi = v5824;

    // 0x140cc3515: mov r9, r10
    r9 = v5530;

    // 0x140cc3518: or rdi, r10
    rdi = v5530;

    // 0x140cc351b: or rdi, rsi
    rdi = v5918;

    // 0x140cc351e: mov r8, rsi
    r8 = v5918;

    // 0x140cc3521: mov rsi, r14
    rsi = v5894;

    // 0x140cc3528: mov r14, r15
    r14 = v5676;

    // 0x140cc352b: sub r14, r8
    r14 = v5953;

    // 0x140cc3538: sub rsi, r14
    rsi = v5947;

    // 0x140cc353b: sub rsi, r8
    rsi = v5983;

    // 0x140cc353e: mov rcx, rsi
    rcx = v5991;

    // 0x140cc3541: add r8, rax
    r8 = v5875;

    // 0x140cc3544: add r8, r14
    r8 = v6001;

    // 0x140cc355c: add rsi, rcx
    rsi = v6019;

    // 0x140cc3573: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3698;

    // 0x140cc357a: sub r8, rax
    r8 = t58;

    // 0x140cc3587: add rcx, r8
    rcx = t59;

    // 0x140cc359b: add r8, rcx
    r8 = v6089;

    // 0x140cc359e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3116;

    // 0x140cc35a2: mov r14, rcx
    r14 = v6109;

    // 0x140cc35a5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3771;

    // 0x140cc35b3: add r14, rax
    r14 = v6113;

    // 0x140cc35b6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5008;

    // 0x140cc35bd: or rdx, qword ptr [rbp - 0x90]
    rdx = t60;

    // 0x140cc35cc: mov r10, qword ptr [rbp - 0x30]
    r10 = v3711;

    // 0x140cc35d0: sub r10, rdi
    r10 = v6150;

    // 0x140cc35d9: or rdx, qword ptr [rbp - 0x98]
    rdx = t61;

    // 0x140cc35f6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140cc35fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5852;

    // 0x140cc3617: setne dl
    rdx = t62;

    // 0x140cc361a: or dl, al
    rdx = t63;

    // 0x140cc361c: and dl, r15b
    rdx = t64;

    // 0x140cc361f: movzx edx, dl
    rdx = t65;

    // 0x140cc3622: or rdx, rbx
    rdx = v6268;

    // 0x140cc3625: or rdx, r9
    rdx = v6270;

    // 0x140cc3628: imul rdx, r10
    rdx = t66;

    // 0x140cc362c: add rdx, rdi
    rdx = v6284;

    // 0x140cc364f: add r10, rdx
    r10 = v6313;

    // 0x140cc3652: mov rax, qword ptr [rbp - 0x58]
    rax = v4490;

    // 0x140cc365a: sub rdx, r10
    rdx = v6309;

    // 0x140cc3667: add rdi, rdx
    rdi = v6337;

    // 0x140cc366a: mov r15, r12
    r15 = v5712;

    // 0x140cc3671: or r15, rax
    r15 = v6323;

    // 0x140cc3674: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4159;

    // 0x140cc367b: mov rax, qword ptr [rbp - 0xa0]
    rax = v5157;

    // 0x140cc3682: sub rax, rbx
    rax = t67;

    // 0x140cc368f: add r14, rax
    r14 = t68;

    // 0x140cc3692: mov r11, qword ptr [rbp - 0x18]
    r11 = v5086;

    // 0x140cc369a: sub rdx, rdi
    rdx = v6329;

    // 0x140cc36a7: add r8, rdx
    r8 = v6396;

    // 0x140cc36aa: mov rax, qword ptr [rbp - 0x20]
    rax = v5049;

    // 0x140cc36b2: sub rdx, r8
    rdx = v6388;

    // 0x140cc36bf: add r9, rdx
    r9 = v6420;

    // 0x140cc36c6: or r11, rax
    r11 = v6406;

    // 0x140cc36d3: mov rsi, r13
    rsi = v5873;

    // 0x140cc36d9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3724;

    // 0x140cc36e0: sub rcx, r12
    rcx = t69;

    // 0x140cc36ed: add rcx, r13
    rcx = t70;

    // 0x140cc36f4: add r12, r15
    r12 = v6445;

    // 0x140cc36f7: mov rax, qword ptr [rbp - 0xf0]
    rax = v3229;

    // 0x140cc36fe: sub rax, r12
    rax = t71;

    // 0x140cc3701: add rax, r13
    rax = t72;

    // 0x140cc3718: sub r11, rax
    r11 = v6515;

    // 0x140cc3728: sub rcx, rax
    rcx = v6464;

    // 0x140cc372b: sub rcx, r15
    rcx = v6541;

    // 0x140cc372e: add rax, r12
    rax = v6476;

    // 0x140cc3731: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5423;

    // 0x140cc3739: sub rcx, r13
    rcx = v6549;

    // 0x140cc373c: add rax, r13
    rax = v6557;

    // 0x140cc374c: mov rax, qword ptr [rbp - 0x78]
    rax = v5530;

    // 0x140cc3754: add r11, rcx
    r11 = v6589;

    // 0x140cc3757: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140cc3763: add r14, rbx
    r14 = v6360;

    // 0x140cc3766: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5586;

    // 0x140cc378f: add rbx, r11
    rbx = v6662;

    // 0x140cc379a: sub rdx, r9
    rdx = v6412;

    // 0x140cc37a7: add r11, rdx
    r11 = v6701;

    // 0x140cc37ae: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4275;

    // 0x140cc37c0: sub rdx, r11
    rdx = v6693;

    // 0x140cc37c3: add rdx, rcx
    rdx = v6717;

    // 0x140cc37ca: add rbx, qword ptr [rbp - 0xe8]
    rbx = v3685;

    // 0x140cc37d1: add rbx, r10
    rbx = v6743;

    // 0x140cc37d4: add rbx, rdi
    rbx = v6751;

    // 0x140cc37d7: add rbx, r8
    rbx = v6759;

    // 0x140cc37da: add rbx, r9
    rbx = v6767;

    // 0x140cc37dd: add rbx, r11
    rbx = v6775;

    // 0x140cc37e0: add rbx, rdx
    rbx = v6783;

    // 0x140cc37fb: pop rbp
    rbp = v2057;

    // 0x1403ac46d: mov rsp, r12
    rsp = v6611;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6204;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6042;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6101;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6127;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6288;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ac47d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t73;
    *(uint8_t*)0x7fff001fee4e = t74;
    *(uint8_t*)0x7fff001fee4d = t75;
    *(uint8_t*)0x7fff001fee4c = t76;
    *(uint8_t*)0x7fff001fee4b = t77;
    *(uint8_t*)0x7fff001fee4a = t78;
    *(uint8_t*)0x7fff001fee49 = t79;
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
    *(uint8_t*)0x7fff001fee77 = t80;
    *(uint8_t*)0x7fff001fee76 = t81;
    *(uint8_t*)0x7fff001fee75 = t82;
    *(uint8_t*)0x7fff001fee74 = t83;
    *(uint8_t*)0x7fff001fee73 = t84;
    *(uint8_t*)0x7fff001fee72 = t85;
    *(uint8_t*)0x7fff001fee71 = t86;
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
    *(uint8_t*)0x7fff001fee97 = t87;
    *(uint8_t*)0x7fff001fee96 = t88;
    *(uint8_t*)0x7fff001fee95 = t89;
    *(uint8_t*)0x7fff001fee94 = t90;
    *(uint8_t*)0x7fff001fee93 = t91;
    *(uint8_t*)0x7fff001fee92 = t92;
    *(uint8_t*)0x7fff001fee91 = t93;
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
    *(uint8_t*)0x7fff001feecf = t94;
    *(uint8_t*)0x7fff001feece = t95;
    *(uint8_t*)0x7fff001feecd = t96;
    *(uint8_t*)0x7fff001feecc = t97;
    *(uint8_t*)0x7fff001feecb = t98;
    *(uint8_t*)0x7fff001feeca = t99;
    *(uint8_t*)0x7fff001feec9 = t100;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001fef2f = t108;
    *(uint8_t*)0x7fff001fef2e = t109;
    *(uint8_t*)0x7fff001fef2d = t110;
    *(uint8_t*)0x7fff001fef2c = t111;
    *(uint8_t*)0x7fff001fef2b = t112;
    *(uint8_t*)0x7fff001fef2a = t113;
    *(uint8_t*)0x7fff001fef29 = t114;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t115;
    *(uint8_t*)0x7fff001fef3e = t116;
    *(uint8_t*)0x7fff001fef3d = t117;
    *(uint8_t*)0x7fff001fef3c = t118;
    *(uint8_t*)0x7fff001fef3b = t119;
    *(uint8_t*)0x7fff001fef3a = t120;
    *(uint8_t*)0x7fff001fef39 = t121;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t122;
    *(uint8_t*)0x7fff001fef46 = t123;
    *(uint8_t*)0x7fff001fef45 = t124;
    *(uint8_t*)0x7fff001fef44 = t125;
    *(uint8_t*)0x7fff001fef43 = t126;
    *(uint8_t*)0x7fff001fef42 = t127;
    *(uint8_t*)0x7fff001fef41 = t128;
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
    *(uint8_t*)0x7fff001fef67 = t129;
    *(uint8_t*)0x7fff001fef66 = t130;
    *(uint8_t*)0x7fff001fef65 = t131;
    *(uint8_t*)0x7fff001fef64 = t132;
    *(uint8_t*)0x7fff001fef63 = t133;
    *(uint8_t*)0x7fff001fef62 = t134;
    *(uint8_t*)0x7fff001fef61 = t135;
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
    *(uint8_t*)0x7fff001fef97 = t136;
    *(uint8_t*)0x7fff001fef96 = t137;
    *(uint8_t*)0x7fff001fef95 = t138;
    *(uint8_t*)0x7fff001fef94 = t139;
    *(uint8_t*)0x7fff001fef93 = t140;
    *(uint8_t*)0x7fff001fef92 = t141;
    *(uint8_t*)0x7fff001fef91 = t142;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t143;
    *(uint8_t*)0x7fff001fef9e = t144;
    *(uint8_t*)0x7fff001fef9d = t145;
    *(uint8_t*)0x7fff001fef9c = t146;
    *(uint8_t*)0x7fff001fef9b = t147;
    *(uint8_t*)0x7fff001fef9a = t148;
    *(uint8_t*)0x7fff001fef99 = t149;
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
    *(uint8_t*)0x7fff001fefb7 = t150;
    *(uint8_t*)0x7fff001fefb6 = t151;
    *(uint8_t*)0x7fff001fefb5 = t152;
    *(uint8_t*)0x7fff001fefb4 = t153;
    *(uint8_t*)0x7fff001fefb3 = t154;
    *(uint8_t*)0x7fff001fefb2 = t155;
    *(uint8_t*)0x7fff001fefb1 = t156;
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

    // 0x1403d504c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401716c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401716d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cc2b03: push rbp
    *(uint8_t*)0x7fff001fee37 = t129;
    *(uint8_t*)0x7fff001fee36 = t130;
    *(uint8_t*)0x7fff001fee35 = t131;
    *(uint8_t*)0x7fff001fee34 = t132;
    *(uint8_t*)0x7fff001fee33 = t133;
    *(uint8_t*)0x7fff001fee32 = t134;
    *(uint8_t*)0x7fff001fee31 = t135;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cc2b28: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140cc2b36: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd52418a7b16ea4dd;

    // 0x140cc2b39: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140cc2b49: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd52418a7b16ea4de;

    // 0x140cc2b5c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf269e28065d82220;

    // 0x140cc2b66: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x140cc2b74: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf269e28065d8221f;

    // 0x140cc2b80: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x140cc2b98: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9f46a709b025bb86;

    // 0x140cc2bf9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0xe3;
    *(uint8_t*)0x7fff001feded = 0x33;
    *(uint8_t*)0x7fff001fedec = 0xf6;
    *(uint8_t*)0x7fff001fedeb = 0x19;
    *(uint8_t*)0x7fff001fedea = 0xef;
    *(uint8_t*)0x7fff001fede9 = 0xde;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140cc2c3c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3087;

    // 0x140cc2c58: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x140cc2c8b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3116;

    // 0x140cc2cb3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t164;
    *(uint8_t*)0x7fff001fed46 = t165;
    *(uint8_t*)0x7fff001fed45 = t166;
    *(uint8_t*)0x7fff001fed44 = t167;
    *(uint8_t*)0x7fff001fed43 = t168;
    *(uint8_t*)0x7fff001fed42 = t169;
    *(uint8_t*)0x7fff001fed41 = t170;
    *(uint64_t*)0x7fff001fed40 = v3229;

    // 0x140cc2ccc: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t171;
    *(uint8_t*)0x7fff001fed76 = t172;
    *(uint8_t*)0x7fff001fed75 = t173;
    *(uint8_t*)0x7fff001fed74 = t174;
    *(uint8_t*)0x7fff001fed73 = t175;
    *(uint8_t*)0x7fff001fed72 = t176;
    *(uint8_t*)0x7fff001fed71 = t177;
    *(uint64_t*)0x7fff001fed70 = v3262;

    // 0x140cc2ce4: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140cc2d2f: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc2d36: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x5a151d;

    // 0x140cc2d70: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc2d7e: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc2d8f: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x30a128;

    // 0x140cc2da5: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0xbd;
    *(uint8_t*)0x7fff001fedc5 = 0x93;
    *(uint8_t*)0x7fff001fedc4 = 0x8e;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xcc;
    *(uint8_t*)0x7fff001fedc1 = 0xd9;
    *(uint64_t*)0x7fff001fedc0 = v3620;

    // 0x140cc2dad: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
    *(uint64_t*)0x7fff001fee20 = v3633;

    // 0x140cc2db5: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t185;
    *(uint8_t*)0x7fff001fed86 = t186;
    *(uint8_t*)0x7fff001fed85 = t187;
    *(uint8_t*)0x7fff001fed84 = t188;
    *(uint8_t*)0x7fff001fed83 = t189;
    *(uint8_t*)0x7fff001fed82 = t190;
    *(uint8_t*)0x7fff001fed81 = t191;
    *(uint64_t*)0x7fff001fed80 = v3646;

    // 0x140cc2dc0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3659;

    // 0x140cc2dcb: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t192;
    *(uint8_t*)0x7fff001fede6 = t193;
    *(uint8_t*)0x7fff001fede5 = t194;
    *(uint8_t*)0x7fff001fede4 = t195;
    *(uint8_t*)0x7fff001fede3 = t196;
    *(uint8_t*)0x7fff001fede2 = t197;
    *(uint8_t*)0x7fff001fede1 = t198;
    *(uint64_t*)0x7fff001fede0 = v3672;

    // 0x140cc2dd6: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3685;

    // 0x140cc2de4: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t199;
    *(uint8_t*)0x7fff001fed6e = t200;
    *(uint8_t*)0x7fff001fed6d = t201;
    *(uint8_t*)0x7fff001fed6c = t202;
    *(uint8_t*)0x7fff001fed6b = t203;
    *(uint8_t*)0x7fff001fed6a = t204;
    *(uint8_t*)0x7fff001fed69 = t205;
    *(uint64_t*)0x7fff001fed68 = v3698;

    // 0x140cc2df2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t206;
    *(uint8_t*)0x7fff001fee06 = t207;
    *(uint8_t*)0x7fff001fee05 = t208;
    *(uint8_t*)0x7fff001fee04 = t209;
    *(uint8_t*)0x7fff001fee03 = t210;
    *(uint8_t*)0x7fff001fee02 = t211;
    *(uint8_t*)0x7fff001fee01 = t212;
    *(uint64_t*)0x7fff001fee00 = v3711;

    // 0x140cc2dfd: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t213;
    *(uint8_t*)0x7fff001fed56 = t214;
    *(uint8_t*)0x7fff001fed55 = t215;
    *(uint8_t*)0x7fff001fed54 = t216;
    *(uint8_t*)0x7fff001fed53 = t217;
    *(uint8_t*)0x7fff001fed52 = t218;
    *(uint8_t*)0x7fff001fed51 = t219;
    *(uint64_t*)0x7fff001fed50 = v3724;

    // 0x140cc2e2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x6b;
    *(uint8_t*)0x7fff001fed7d = 0x18;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0x94;
    *(uint8_t*)0x7fff001fed7a = 0x5a;
    *(uint8_t*)0x7fff001fed79 = 0x15;
    *(uint64_t*)0x7fff001fed78 = v3771;

    // 0x140cc2e8e: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0xcd;
    *(uint8_t*)0x7fff001ff00e = 0x6b;
    *(uint8_t*)0x7fff001ff00d = 0x18;
    *(uint8_t*)0x7fff001ff00c = 0x50;
    *(uint8_t*)0x7fff001ff00b = 0x94;
    *(uint8_t*)0x7fff001ff00a = 0x5a;
    *(uint8_t*)0x7fff001ff009 = 0x15;
    *(uint64_t*)0x7fff001ff008 = v3896;

    // 0x140cc2f6f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xbe;
    *(uint8_t*)0x7fff001fed66 = 0xa7;
    *(uint8_t*)0x7fff001fed65 = 0x6d;
    *(uint8_t*)0x7fff001fed64 = 0x45;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0x40;
    *(uint8_t*)0x7fff001fed61 = 0xc6;
    *(uint64_t*)0x7fff001fed60 = v4159;

    // 0x140cc2fc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x85ee862d035232a;

    // 0x140cc2fd5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4275;

    // 0x140cc308d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4490;

    // 0x140cc30e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdc5cbf322a0608cf;

    // 0x140cc311b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4659;

    // 0x140cc31d7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t220;
    *(uint8_t*)0x7fff001feda6 = t221;
    *(uint8_t*)0x7fff001feda5 = t222;
    *(uint8_t*)0x7fff001feda4 = t223;
    *(uint8_t*)0x7fff001feda3 = t224;
    *(uint8_t*)0x7fff001feda2 = t225;
    *(uint8_t*)0x7fff001feda1 = t226;
    *(uint64_t*)0x7fff001feda0 = v4886;

    // 0x140cc3220: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t227;
    *(uint8_t*)0x7fff001fed9e = t228;
    *(uint8_t*)0x7fff001fed9d = t229;
    *(uint8_t*)0x7fff001fed9c = t230;
    *(uint8_t*)0x7fff001fed9b = t231;
    *(uint8_t*)0x7fff001fed9a = t232;
    *(uint8_t*)0x7fff001fed99 = t233;
    *(uint64_t*)0x7fff001fed98 = v4968;

    // 0x140cc3241: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t234;
    *(uint8_t*)0x7fff001fedae = t235;
    *(uint8_t*)0x7fff001fedad = t236;
    *(uint8_t*)0x7fff001fedac = t237;
    *(uint8_t*)0x7fff001fedab = t238;
    *(uint8_t*)0x7fff001fedaa = t239;
    *(uint8_t*)0x7fff001feda9 = t240;
    *(uint64_t*)0x7fff001feda8 = v5008;

    // 0x140cc3260: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5049;

    // 0x140cc327e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5086;

    // 0x140cc32b1: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t241;
    *(uint8_t*)0x7fff001fed96 = t242;
    *(uint8_t*)0x7fff001fed95 = t243;
    *(uint8_t*)0x7fff001fed94 = t244;
    *(uint8_t*)0x7fff001fed93 = t245;
    *(uint8_t*)0x7fff001fed92 = t246;
    *(uint8_t*)0x7fff001fed91 = t247;
    *(uint64_t*)0x7fff001fed90 = v5157;

    // 0x140cc3397: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5423;

    // 0x140cc33e1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdc3e17b5aa4b2242;

    // 0x140cc3420: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x9b;
    *(uint8_t*)0x7fff001fee0e = 0x37;
    *(uint8_t*)0x7fff001fee0d = 0xae;
    *(uint8_t*)0x7fff001fee0c = 0x3;
    *(uint8_t*)0x7fff001fee0b = 0xd4;
    *(uint8_t*)0x7fff001fee0a = 0xea;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v5586;

    // 0x140cc34d7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v5852;

    // 0x140cc3558: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5530;

    // 0x140cc35f2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xd2;
    *(uint8_t*)0x7fff001fee06 = 0x4f;
    *(uint8_t*)0x7fff001fee05 = 0x7e;
    *(uint8_t*)0x7fff001fee04 = 0x57;
    *(uint8_t*)0x7fff001fee03 = 0xb;
    *(uint8_t*)0x7fff001fee02 = 0x60;
    *(uint8_t*)0x7fff001fee01 = 0x48;
    *(uint64_t*)0x7fff001fee00 = v6178;

    // 0x140cc35fa: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0xd2;
    *(uint8_t*)0x7fff001fee46 = 0x4f;
    *(uint8_t*)0x7fff001fee45 = 0x7e;
    *(uint8_t*)0x7fff001fee44 = 0x57;
    *(uint8_t*)0x7fff001fee43 = 0xb;
    *(uint8_t*)0x7fff001fee42 = 0x60;
    *(uint8_t*)0x7fff001fee41 = 0x48;
    *(uint64_t*)0x7fff001fee40 = v6178;

    // 0x140cc3601: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v6204;

    // 0x140cc3605: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x2;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6042;

    // 0x140cc3609: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v6101;

    // 0x140cc3610: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xcd;
    *(uint8_t*)0x7fff001fef36 = 0x6b;
    *(uint8_t*)0x7fff001fef35 = 0x18;
    *(uint8_t*)0x7fff001fef34 = 0x50;
    *(uint8_t*)0x7fff001fef33 = 0x94;
    *(uint8_t*)0x7fff001fef32 = 0x5a;
    *(uint8_t*)0x7fff001fef31 = 0x15;
    *(uint64_t*)0x7fff001fef30 = v6127;

    // 0x140cc361f: movzx edx, dl
    *(bytes<0>*)<sym> = t248;
    *(bytes<0>*)<sym> = t249;

    // 0x140cc362f: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v6288;

    // 0x140cc375b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6603;

    // 0x140cc3792: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0xd9;
    *(uint8_t*)0x7fff001fefdd = 0xaa;
    *(uint8_t*)0x7fff001fefdc = 0x4b;
    *(uint8_t*)0x7fff001fefdb = 0xe6;
    *(uint8_t*)0x7fff001fefda = 0x41;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v6674;

    // 0x1403ac470: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac475;

    // 0x1403ac47d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac481;

    // 0xcd6b1850945a2d77: add byte ptr [rax], al
    *(uint8_t*)0xcd6b1850945a151d = 0x36;
```
