# Devirtualized pseudocode — chain driver_14049a703

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a703` |
| seed | `0x5f8e22202bf9a38b` |
| insns_emulated | `4000` |
| expected_insns | `9961` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1423da385` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3714 |
| raw mem_writes | 2156 |
| stmts after lifting | 5870 |
| constant-only writes before fold | 4409 |
| constant-only writes after fold  | 4409 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 3126 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x29b275775cd4ae39
   rcx = 0x0
   rdx = 0x24592ac4db19a5cb
   r12 = 0x0
   r13 = 0x1
   rsp = 0x7fff001feaa0
   rip = 0x1423da388
```

## CSE common sub-expressions

```
    t1 = (v2944 * v2058)
    t2 = (v2967 + v2053)
    t3 = (v3796 - v3055)
    t4 = (v8739 + v8737)
    t5 = (v8749 - v8757)
    t6 = (v8759 - v8743)
    t7 = (v8777 + v8757)
    t8 = (v8779 + v8743)
    t9 = (v8787 + v8795)
   t10 = concat(extract<63:8>(v8795), v3978)
   t11 = (v8822 - v8815)
   t12 = (v8832 + v8824)
   t13 = concat(extract<63:8>(v8795), 0x4)
   t14 = concat(extract<63:8>(v8795), 0x5)
   t15 = (v9391 - v9393)
   t16 = (v9395 + v8973)
   t17 = (v9403 - v8815)
   t18 = (v9433 + v9429)
   t19 = (v9441 - v8967)
   t20 = (v9457 + v9449)
   t21 = (v8815 + v9393)
   t22 = (v9467 + v8967)
   t23 = (v9475 + v9483)
   t24 = zext<?>(v10278)
   t25 = zext<?>(v10281)
   t26 = zext<?>(v10289)
   t27 = zext<?>(v10292)
   t28 = zext<?>(v10300)
   t29 = zext<?>(v10303)
   t30 = zext<?>(v10312)
   t31 = (v10340 >> 0x16)
   t32 = zext<?>(v10349)
   t33 = zext<?>(v10352)
   t34 = zext<?>(v10385)
   t35 = zext<?>(v10388)
   t36 = zext<?>(v10404)
   t37 = zext<?>(v10413)
   t38 = (v10405 << 0x16)
   t39 = (v10313 | v10421)
   t40 = (v10276 >> 0x2c)
   t41 = zext<?>(v10457)
   t42 = (v10521 & v10428)
   t43 = (v10513 << 0x2c)
   t44 = (v10523 | v10530)
   t45 = (v10544 - v10537)
   t46 = (v10631 - v10554)
   t47 = (v10639 - v10571)
   t48 = (v10655 + v10647)
   t49 = (v11967 * v11974)
   t50 = (v12479 * v11974)
   t51 = (v12540 * v12542)
   t52 = (v12544 + v12481)
   t53 = (v12534 * v12477)
   t54 = (v12560 * v12542)
   t55 = (v11982 + v12556)
   t56 = (v12562 + v12556)
   t57 = (v12613 + v12586)
   t58 = (v12661 + v12659)
   t59 = (v13035 + v13031)
   t60 = extract<63:56>(v2048)
   t61 = extract<55:48>(v2048)
   t62 = extract<47:40>(v2048)
   t63 = extract<39:32>(v2048)
   t64 = extract<31:24>(v2048)
   t65 = extract<23:16>(v2048)
   t66 = extract<15:8>(v2048)
   t67 = extract<63:56>(v2050)
   t68 = extract<55:48>(v2050)
   t69 = extract<47:40>(v2050)
   t70 = extract<39:32>(v2050)
   t71 = extract<31:24>(v2050)
   t72 = extract<23:16>(v2050)
   t73 = extract<15:8>(v2050)
   t74 = extract<63:56>(v2054)
   t75 = extract<55:48>(v2054)
   t76 = extract<47:40>(v2054)
   t77 = extract<39:32>(v2054)
   t78 = extract<31:24>(v2054)
   t79 = extract<23:16>(v2054)
   t80 = extract<15:8>(v2054)
   t81 = extract<63:56>(v2058)
   t82 = extract<55:48>(v2058)
   t83 = extract<47:40>(v2058)
   t84 = extract<39:32>(v2058)
   t85 = extract<31:24>(v2058)
   t86 = extract<23:16>(v2058)
   t87 = extract<15:8>(v2058)
   t88 = extract<63:56>(v2056)
   t89 = extract<55:48>(v2056)
   t90 = extract<47:40>(v2056)
   t91 = extract<39:32>(v2056)
   t92 = extract<31:24>(v2056)
   t93 = extract<23:16>(v2056)
   t94 = extract<15:8>(v2056)
   t95 = extract<63:56>(v2051)
   t96 = extract<55:48>(v2051)
   t97 = extract<47:40>(v2051)
   t98 = extract<39:32>(v2051)
   t99 = extract<31:24>(v2051)
  t100 = extract<23:16>(v2051)
  t101 = extract<15:8>(v2051)
  t102 = extract<63:56>(v2053)
  t103 = extract<55:48>(v2053)
  t104 = extract<47:40>(v2053)
  t105 = extract<39:32>(v2053)
  t106 = extract<31:24>(v2053)
  t107 = extract<23:16>(v2053)
  t108 = extract<15:8>(v2053)
  t109 = extract<63:56>(v2055)
  t110 = extract<55:48>(v2055)
  t111 = extract<47:40>(v2055)
  t112 = extract<39:32>(v2055)
  t113 = extract<31:24>(v2055)
  t114 = extract<23:16>(v2055)
  t115 = extract<15:8>(v2055)
  t116 = extract<63:56>(v2057)
  t117 = extract<55:48>(v2057)
  t118 = extract<47:40>(v2057)
  t119 = extract<39:32>(v2057)
  t120 = extract<31:24>(v2057)
  t121 = extract<23:16>(v2057)
  t122 = extract<15:8>(v2057)
  t123 = extract<63:56>(v2403)
  t124 = extract<55:48>(v2403)
  t125 = extract<47:40>(v2403)
  t126 = extract<39:32>(v2403)
  t127 = extract<31:24>(v2403)
  t128 = extract<23:16>(v2403)
  t129 = extract<15:8>(v2403)
  t130 = extract<63:56>(v2059)
  t131 = extract<55:48>(v2059)
  t132 = extract<47:40>(v2059)
  t133 = extract<39:32>(v2059)
  t134 = extract<31:24>(v2059)
  t135 = extract<23:16>(v2059)
  t136 = extract<15:8>(v2059)
  t137 = extract<63:56>(v2049)
  t138 = extract<55:48>(v2049)
  t139 = extract<47:40>(v2049)
  t140 = extract<39:32>(v2049)
  t141 = extract<31:24>(v2049)
  t142 = extract<23:16>(v2049)
  t143 = extract<15:8>(v2049)
  t144 = extract<63:56>(v2805)
  t145 = extract<55:48>(v2805)
  t146 = extract<47:40>(v2805)
  t147 = extract<39:32>(v2805)
  t148 = extract<31:24>(v2805)
  t149 = extract<23:16>(v2805)
  t150 = extract<15:8>(v2805)
  t151 = extract<63:56>(v2818)
  t152 = extract<55:48>(v2818)
  t153 = extract<47:40>(v2818)
  t154 = extract<39:32>(v2818)
  t155 = extract<31:24>(v2818)
  t156 = extract<23:16>(v2818)
  t157 = extract<15:8>(v2818)
  t158 = extract<63:56>(v2952)
  t159 = extract<55:48>(v2952)
  t160 = extract<47:40>(v2952)
  t161 = extract<39:32>(v2952)
  t162 = extract<31:24>(v2952)
  t163 = extract<23:16>(v2952)
  t164 = extract<15:8>(v2952)
  t165 = extract<63:56>(v2980)
  t166 = extract<55:48>(v2980)
  t167 = extract<47:40>(v2980)
  t168 = extract<39:32>(v2980)
  t169 = extract<31:24>(v2980)
  t170 = extract<23:16>(v2980)
  t171 = extract<15:8>(v2980)
  t172 = extract<63:56>(v3029)
  t173 = extract<55:48>(v3029)
  t174 = extract<47:40>(v3029)
  t175 = extract<39:32>(v3029)
  t176 = extract<31:24>(v3029)
  t177 = extract<23:16>(v3029)
  t178 = extract<15:8>(v3029)
  t179 = extract<63:56>(v3055)
  t180 = extract<55:48>(v3055)
  t181 = extract<47:40>(v3055)
  t182 = extract<39:32>(v3055)
  t183 = extract<31:24>(v3055)
  t184 = extract<23:16>(v3055)
  t185 = extract<15:8>(v3055)
  t186 = extract<63:56>(v3120)
  t187 = extract<55:48>(v3120)
  t188 = extract<47:40>(v3120)
  t189 = extract<39:32>(v3120)
  t190 = extract<31:24>(v3120)
  t191 = extract<23:16>(v3120)
  t192 = extract<15:8>(v3120)
  t193 = extract<63:56>(v3798)
  t194 = extract<55:48>(v3798)
  t195 = extract<47:40>(v3798)
  t196 = extract<39:32>(v3798)
  t197 = extract<31:24>(v3798)
  t198 = extract<23:16>(v3798)
  t199 = extract<15:8>(v3798)
  t200 = extract<31:0>(v10276)
  t201 = (v10278 & 0x3fffff)
  t202 = (v10289 & 0x3fffff)
  t203 = (v10300 + 0x1020)
  t204 = (v10303 & 0x3fffff)
  t205 = extract<31:0>(v10342)
  t206 = (v10349 & 0x3fffff)
  t207 = (v10385 & 0x3fffff)
  t208 = (v10312 - v10292)
  t209 = (extract<31:0>(v10342) + zext<?>(v10398))
  t210 = (0x3fffff & v10404)
  t211 = (v10413 - v10388)
  t212 = (extract<31:0>(v10442) + zext<?>(v10451))
  t213 = extract<63:56>(v10537)
  t214 = extract<55:48>(v10537)
  t215 = extract<47:40>(v10537)
  t216 = extract<39:32>(v10537)
  t217 = extract<31:24>(v10537)
  t218 = extract<23:16>(v10537)
  t219 = extract<15:8>(v10537)
  t220 = extract<63:56>(v10567)
  t221 = extract<55:48>(v10567)
  t222 = extract<47:40>(v10567)
  t223 = extract<39:32>(v10567)
  t224 = extract<31:24>(v10567)
  t225 = extract<23:16>(v10567)
  t226 = extract<15:8>(v10567)
  t227 = extract<63:56>(v11262)
  t228 = extract<55:48>(v11262)
  t229 = extract<47:40>(v11262)
  t230 = extract<39:32>(v11262)
  t231 = extract<31:24>(v11262)
  t232 = extract<23:16>(v11262)
  t233 = extract<15:8>(v11262)
  t234 = extract<63:56>(v12617)
  t235 = extract<55:48>(v12617)
  t236 = extract<47:40>(v12617)
  t237 = extract<39:32>(v12617)
  t238 = extract<31:24>(v12617)
  t239 = extract<23:16>(v12617)
  t240 = extract<15:8>(v12617)
  t241 = extract<63:56>(v12850)
  t242 = extract<55:48>(v12850)
  t243 = extract<47:40>(v12850)
  t244 = extract<39:32>(v12850)
  t245 = extract<31:24>(v12850)
  t246 = extract<23:16>(v12850)
  t247 = extract<15:8>(v12850)
  t248 = extract<63:56>(v12881)
  t249 = extract<55:48>(v12881)
  t250 = extract<47:40>(v12881)
  t251 = extract<39:32>(v12881)
  t252 = extract<31:24>(v12881)
  t253 = extract<23:16>(v12881)
  t254 = extract<15:8>(v12881)
  t255 = extract<63:56>(v13037)
  t256 = extract<55:48>(v13037)
  t257 = extract<47:40>(v13037)
  t258 = extract<39:32>(v13037)
  t259 = extract<31:24>(v13037)
  t260 = extract<23:16>(v13037)
  t261 = extract<15:8>(v13037)
  t262 = extract<63:56>(v13412)
  t263 = extract<55:48>(v13412)
  t264 = extract<47:40>(v13412)
  t265 = extract<39:32>(v13412)
  t266 = extract<31:24>(v13412)
  t267 = extract<23:16>(v13412)
  t268 = extract<15:8>(v13412)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14279153f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423d6316: mov rbp, rsp
    rbp = v2770;

    // 0x1423d6319: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x1423d6320: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1423d632b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423d6337: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423d6343: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1423d6354: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423d638d: mov rdi, rsi
    rdi = v2877;

    // 0x1423d639a: mov rdx, rcx
    rdx = v2883;

    // 0x1423d63ad: imul rsi, rdi
    rsi = v2903;

    // 0x1423d63b1: mov r8, rdi
    r8 = v2879;

    // 0x1423d63d4: imul rsi, qword ptr [r12 + 0x88]
    rsi = t1;

    // 0x1423d63f5: add rdx, qword ptr [r12 + 0xf8]
    rdx = t2;

    // 0x1423d641d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1423d642c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1423d643b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1423d644a: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x1423d6495: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1423d64f5: mov rdx, rcx
    rdx = v2883;

    // 0x1423d6508: imul rsi, rdi
    rsi = v3227;

    // 0x1423d651f: mov rdx, rcx
    rdx = v2883;

    // 0x1423d6539: imul rdi, r8
    rdi = v3276;

    // 0x1423d6564: imul rdi, r8
    rdi = v3345;

    // 0x1423d656e: mov r8, r10
    r8 = v3014;

    // 0x1423d657c: mov rcx, r14
    rcx = v3012;

    // 0x1423d659b: mov rdi, r14
    rdi = v3012;

    // 0x1423d65b5: mov rdi, r14
    rdi = v3012;

    // 0x1423d65d4: mov rdi, r10
    rdi = v3014;

    // 0x1423d65e6: or rcx, rdi
    rcx = v3557;

    // 0x1423d6603: or rcx, rdi
    rcx = v3573;

    // 0x1423d6606: mov rdi, r14
    rdi = v3012;

    // 0x1423d6618: or rdi, rcx
    rdi = v3589;

    // 0x1423d6628: mov r12, r14
    r12 = v3012;

    // 0x1423d662f: or r12, rdi
    r12 = v3632;

    // 0x1423d663c: mov r9, r12
    r9 = v3648;

    // 0x1423d663f: xor r9, r8
    r9 = v3655;

    // 0x1423d6646: mov rcx, r9
    rcx = v3666;

    // 0x1423d664d: mov rdi, r9
    rdi = v3666;

    // 0x1423d6661: mov r11, r12
    r11 = v3648;

    // 0x1423d6664: xor r11, r10
    r11 = v3695;

    // 0x1423d666b: mov rcx, r11
    rcx = v3706;

    // 0x1423d6672: mov rbx, r11
    rbx = v3706;

    // 0x1423d668a: mov r9, rbx
    r9 = v3753;

    // 0x1423d66b4: sub rcx, r13
    rcx = t3;

    // 0x1423d66d2: mov rcx, r14
    rcx = v3012;

    // 0x1423d66e5: mov r8, r14
    r8 = v3012;

    // 0x1423d66f2: mov r11, r9
    r11 = v3757;

    // 0x1423d670c: mov r10, r8
    r10 = v3906;

    // 0x1423d6721: mov r8, r12
    r8 = v3648;

    // 0x1423d6724: xor r8, rdi
    r8 = v3921;

    // 0x1423d672b: mov rcx, r8
    rcx = v3943;

    // 0x1423d6732: mov r9, r8
    r9 = v3943;

    // 0x1423d677a: mov r8, rcx
    r8 = v4031;

    // 0x1423d678e: xor r12, rax
    r12 = v4046;

    // 0x1423d6795: mov rcx, r12
    rcx = v4055;

    // 0x1423d679c: mov rdi, r12
    rdi = v4055;

    // 0x1423d67b0: movdqu xmm0, xmmword ptr [rcx + rdx]
    zmm0 = 0x739d3c8b;

    // 0x1423d67bc: mov r12, r8
    r12 = v4033;

    // 0x1423d67bf: or r12, r10
    r12 = v3908;

    // 0x1423d67d7: mov r9, rcx
    r9 = v4132;

    // 0x1423d67e1: mov rax, r14
    rax = v3012;

    // 0x1423d67f2: mov rcx, r14
    rcx = v3012;

    // 0x1423d6804: mov rax, r14
    rax = v3012;

    // 0x1423d681d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3014;

    // 0x1423d6841: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1423d6846: mov r8, qword ptr [rbp - 0x28]
    r8 = v3172;

    // 0x1423d6862: mov rdx, rsi
    rdx = v4318;

    // 0x1423d6865: mov rdi, rsi
    rdi = v4318;

    // 0x1423d686c: or r10, rdx
    r10 = v4324;

    // 0x1423d686f: or r12, r9
    r12 = v4134;

    // 0x1423d6885: mov r11, r15
    r11 = v2835;

    // 0x1423d68c6: or r10, rax
    r10 = v4470;

    // 0x1423d68da: mov rcx, rsi
    rcx = v4519;

    // 0x1423d68ee: or r10, rcx
    r10 = v4523;

    // 0x1423d68f5: mov rcx, r8
    rcx = v4286;

    // 0x1423d68fc: mov rdx, r14
    rdx = v4297;

    // 0x1423d693c: or r10, rax
    r10 = v4660;

    // 0x1423d693f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3159;

    // 0x1423d6950: mov rax, rcx
    rax = v4697;

    // 0x1423d6953: mov rdi, rcx
    rdi = v4697;

    // 0x1423d6967: or r10, rax
    r10 = v4703;

    // 0x1423d6984: mov r8, rsi
    r8 = v4683;

    // 0x1423d6a35: mov rcx, r10
    rcx = v4944;

    // 0x1423d6a48: mov rdx, rcx
    rdx = v5037;

    // 0x1423d6a4b: mov r10, rcx
    r10 = v5037;

    // 0x1423d6a55: mov rcx, rdx
    rcx = v5057;

    // 0x1423d6a5c: mov rsi, rdx
    rsi = v5057;

    // 0x1423d6a69: mov r11, rsi
    r11 = v5086;

    // 0x1423d6a76: mov rsi, r10
    rsi = v5048;

    // 0x1423d6a79: mov r14, r10
    r14 = v5048;

    // 0x1423d6a83: mov rcx, rsi
    rcx = v5108;

    // 0x1423d6a8a: mov r10, rsi
    r10 = v5108;

    // 0x1423d6ab4: mov r10, rcx
    r10 = v5176;

    // 0x1423d6ac8: mov rdx, r14
    rdx = v5099;

    // 0x1423d6ad9: mov rcx, rdx
    rcx = v5213;

    // 0x1423d6ae0: mov rsi, rdx
    rsi = v5213;

    // 0x1423d6af1: or r12, r10
    r12 = v5178;

    // 0x1423d6b17: mov r10, rcx
    r10 = v5306;

    // 0x1423d6b2b: mov rdx, r14
    rdx = v5099;

    // 0x1423d6b35: mov rcx, rdx
    rcx = v5332;

    // 0x1423d6b3c: mov rsi, rdx
    rsi = v5332;

    // 0x1423d6b79: mov r12, r8
    r12 = v4770;

    // 0x1423d6bb9: mov rcx, r8
    rcx = v4770;

    // 0x1423d6bc4: mov r8, qword ptr [rbp - 0x38]
    r8 = v4297;

    // 0x1423d6bc8: mov r11, r8
    r11 = v5569;

    // 0x1423d6bcf: mov rdx, r15
    rdx = v4687;

    // 0x1423d6bd2: mov r9, r15
    r9 = v4687;

    // 0x1423d6be0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3172;

    // 0x1423d6c0f: mov rcx, r8
    rcx = v5569;

    // 0x1423d6c1a: mov rsi, r9
    rsi = v5582;

    // 0x1423d6c40: mov r14, qword ptr [rbp - 0x40]
    r14 = v3014;

    // 0x1423d6c4a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4029;

    // 0x1423d6c74: mov rsi, r14
    rsi = v5759;

    // 0x1423d6c77: mov r9, r14
    r9 = v5759;

    // 0x1423d6d0b: mov r12, qword ptr [rbp - 0x28]
    r12 = v3172;

    // 0x1423d6d18: mov rax, rdx
    rax = v6098;

    // 0x1423d6d1f: or r13, rax
    r13 = v6079;

    // 0x1423d6d67: or r13, rax
    r13 = v6216;

    // 0x1423d6d6a: mov r9, qword ptr [rbp - 0x10]
    r9 = v3159;

    // 0x1423d6d79: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v4687;

    // 0x1423d6da1: mov rdi, r8
    rdi = v5569;

    // 0x1423d6dca: mov r8, r10
    r8 = v6247;

    // 0x1423d6dfe: mov rax, rdx
    rax = v6433;

    // 0x1423d6e12: or r13, rax
    r13 = v6446;

    // 0x1423d6e1c: mov rax, r12
    rax = v6086;

    // 0x1423d6e56: or r13, rax
    r13 = v6558;

    // 0x1423d6e59: mov rbx, r9
    rbx = v6230;

    // 0x1423d6e5c: mov r10, r9
    r10 = v6230;

    // 0x1423d6e63: mov r9, r8
    r9 = v6357;

    // 0x1423d6e74: mov r10, rdx
    r10 = v6602;

    // 0x1423d6e88: or r13, r10
    r13 = v6615;

    // 0x1423d6e8b: mov r10, r12
    r10 = v6086;

    // 0x1423d6e8e: mov r14, r12
    r14 = v6086;

    // 0x1423d6e98: mov r15, qword ptr [rbp - 0x38]
    r15 = v4297;

    // 0x1423d6e9c: mov r11, r15
    r11 = v6647;

    // 0x1423d6eae: mov rax, rbx
    rax = v6572;

    // 0x1423d6ec0: mov r12, r8
    r12 = v6357;

    // 0x1423d6ec3: mov r15, r8
    r15 = v6357;

    // 0x1423d6efc: or r13, rax
    r13 = v6792;

    // 0x1423d6f09: mov r9, r13
    r9 = v6799;

    // 0x1423d6f13: mov rcx, r9
    rcx = v6817;

    // 0x1423d6f1a: mov rdx, r9
    rdx = v6817;

    // 0x1423d6f27: mov rdi, rdx
    rdi = v6846;

    // 0x1423d6f34: mov rdx, r13
    rdx = v6799;

    // 0x1423d6f3e: mov rcx, rdx
    rcx = v6866;

    // 0x1423d6f45: mov r12, rdx
    r12 = v6866;

    // 0x1423d6f80: mov rdx, r13
    rdx = v6799;

    // 0x1423d6f8a: mov rcx, rdx
    rcx = v6958;

    // 0x1423d6f91: mov r9, rdx
    r9 = v6958;

    // 0x1423d6fcf: mov rdx, r13
    rdx = v6799;

    // 0x1423d6fd9: mov rcx, rdx
    rcx = v7057;

    // 0x1423d6fe0: mov r9, rdx
    r9 = v7057;

    // 0x1423d7016: mov r12, r15
    r12 = v6709;

    // 0x1423d7061: mov r9, qword ptr [rbp - 0x28]
    r9 = v3172;

    // 0x1423d70f3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3014;

    // 0x1423d70fe: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4029;

    // 0x1423d7128: mov rsi, rdi
    rsi = v7533;

    // 0x1423d714d: mov r10, qword ptr [rbp - 0x10]
    r10 = v3159;

    // 0x1423d7151: mov rcx, r10
    rcx = v7664;

    // 0x1423d7158: mov rax, r12
    rax = v7151;

    // 0x1423d7164: mov rcx, rdx
    rcx = v7692;

    // 0x1423d7167: mov rdi, rdx
    rdi = v7692;

    // 0x1423d716e: or r15, rcx
    r15 = v7657;

    // 0x1423d7171: mov r11, r9
    r11 = v7288;

    // 0x1423d7178: mov r8, qword ptr [rbp - 0x38]
    r8 = v4297;

    // 0x1423d717c: mov rsi, r8
    rsi = v7721;

    // 0x1423d7187: mov rbx, r9
    rbx = v7288;

    // 0x1423d718f: mov rcx, r9
    rcx = v7288;

    // 0x1423d7196: mov rdx, r12
    rdx = v7151;

    // 0x1423d719d: mov r10, r8
    r10 = v7721;

    // 0x1423d71d9: or r15, rax
    r15 = v7837;

    // 0x1423d71e6: mov rdi, r8
    rdi = v7721;

    // 0x1423d7207: or r15, r9
    r15 = v7914;

    // 0x1423d7240: or r15, rax
    r15 = v7985;

    // 0x1423d724d: mov rdx, r8
    rdx = v8029;

    // 0x1423d7261: or r15, rdx
    r15 = v8042;

    // 0x1423d729f: or r15, rax
    r15 = v8130;

    // 0x1423d72a2: mov r8, qword ptr [rbp - 0x10]
    r8 = v3159;

    // 0x1423d72a6: mov rcx, r8
    rcx = v8164;

    // 0x1423d72ad: mov rax, r12
    rax = v7151;

    // 0x1423d72bb: mov rcx, rdi
    rcx = v8194;

    // 0x1423d72cf: or r15, rcx
    r15 = v8207;

    // 0x1423d72d9: mov rcx, r8
    rcx = v8164;

    // 0x1423d7316: or r15, rax
    r15 = v8311;

    // 0x1423d7323: mov rdx, r15
    rdx = v8338;

    // 0x1423d732d: mov rcx, rdx
    rcx = v8356;

    // 0x1423d7334: mov rsi, rdx
    rsi = v8356;

    // 0x1423d7341: mov rdi, rsi
    rdi = v8385;

    // 0x1423d734e: mov rsi, r15
    rsi = v8338;

    // 0x1423d7358: mov rcx, rsi
    rcx = v8405;

    // 0x1423d735f: mov r8, rsi
    r8 = v8405;

    // 0x1423d7395: mov rdx, r15
    rdx = v8338;

    // 0x1423d739f: mov rcx, rdx
    rcx = v8486;

    // 0x1423d73a6: mov rsi, rdx
    rsi = v8486;

    // 0x1423d73d3: mov r8, rcx
    r8 = v8561;

    // 0x1423d73e0: mov rdx, r15
    rdx = v8338;

    // 0x1423d73ea: mov rcx, rdx
    rcx = v8576;

    // 0x1423d73f1: mov rsi, rdx
    rsi = v8576;

    // 0x1423d741c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5411;

    // 0x1423d742a: mov rax, r8
    rax = v8563;

    // 0x1423d742d: mov r14, r8
    r14 = v8563;

    // 0x1423d743e: or rax, rdx
    rax = v8672;

    // 0x1423d7441: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6934;

    // 0x1423d7448: or rax, rsi
    rax = v8690;

    // 0x1423d744b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7033;

    // 0x1423d7452: mov rcx, rdi
    rcx = v8706;

    // 0x1423d7455: mov r8, qword ptr [rbp - 0x80]
    r8 = v7121;

    // 0x1423d7463: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3798;

    // 0x1423d746a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3819;

    // 0x1423d7471: lea rax, [r9 + rdx]
    rax = t4;

    // 0x1423d7475: imul rax, rcx
    rax = v8741;

    // 0x1423d7483: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3055;

    // 0x1423d748a: sub r9, rcx
    r9 = t5;

    // 0x1423d748d: sub r9, rax
    r9 = t6;

    // 0x1423d7490: mov r10, r9
    r10 = v8767;

    // 0x1423d7493: mov r9, qword ptr [rbp - 0x20]
    r9 = v3778;

    // 0x1423d7497: add r9, rcx
    r9 = t7;

    // 0x1423d749a: add r9, rax
    r9 = t8;

    // 0x1423d749d: imul r10, qword ptr [rbp - 0x98]
    r10 = v8775;

    // 0x1423d74a5: add r9, r10
    r9 = t9;

    // 0x1423d74b2: mov r10b, byte ptr [rax + r9]
    r10 = t10;

    // 0x1423d74c0: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2835;

    // 0x1423d74c7: mov rcx, rdx
    rcx = v8737;

    // 0x1423d74ca: sub rcx, r9
    rcx = t11;

    // 0x1423d74d7: add rax, rcx
    rax = t12;

    // 0x1423d74da: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4031;

    // 0x1423d74e4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4132;

    // 0x1423d74ed: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5176;

    // 0x1423d74f9: shr r10b, 5
    r10 = t13;

    // 0x1423d7501: xor r10b, 1
    r10 = t14;

    // 0x1423d7532: imul r10, rax
    r10 = v8834;

    // 0x1423d754e: mov r14, qword ptr [rbp - 0x78]
    r14 = v2831;

    // 0x1423d7569: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3042;

    // 0x1423d7582: mov rdx, rcx
    rdx = v9036;

    // 0x1423d7585: mov rdi, rcx
    rdi = v9036;

    // 0x1423d7588: xor rdx, r8
    rdx = v9043;

    // 0x1423d758f: mov rcx, rdx
    rcx = v9056;

    // 0x1423d7596: mov rax, rdx
    rax = v9056;

    // 0x1423d75ad: mov rdx, rdi
    rdx = v9047;

    // 0x1423d75b0: mov r12, rdi
    r12 = v9047;

    // 0x1423d75b3: xor rdx, rsi
    rdx = v9092;

    // 0x1423d75ba: mov rcx, rdx
    rcx = v9105;

    // 0x1423d75c1: mov rdi, rdx
    rdi = v9105;

    // 0x1423d75d9: mov r8, rdi
    r8 = v9145;

    // 0x1423d7601: mov rdx, r12
    rdx = v9096;

    // 0x1423d7604: mov rax, r12
    rax = v9096;

    // 0x1423d760e: xor rdx, rdi
    rdx = v9184;

    // 0x1423d7615: mov rcx, rdx
    rcx = v9208;

    // 0x1423d761c: mov rsi, rdx
    rsi = v9208;

    // 0x1423d762d: mov r12, r8
    r12 = v9156;

    // 0x1423d764c: mov r8, rcx
    r8 = v9285;

    // 0x1423d765d: xor rax, rdi
    rax = v9300;

    // 0x1423d7664: mov rcx, rax
    rcx = v9309;

    // 0x1423d766b: mov rsi, rax
    rsi = v9309;

    // 0x1423d769a: mov rdi, r14
    rdi = v8993;

    // 0x1423d769d: mov rax, r14
    rax = v8993;

    // 0x1423d76a0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3055;

    // 0x1423d76a7: sub rax, rdx
    rax = t15;

    // 0x1423d76aa: add rax, qword ptr [rbp - 0x10]
    rax = t16;

    // 0x1423d76b5: imul rbx, r8
    rbx = v9024;

    // 0x1423d76b9: sub rax, r9
    rax = t17;

    // 0x1423d76bc: add rax, rbx
    rax = t18;

    // 0x1423d76bf: sub rax, r10
    rax = t19;

    // 0x1423d76cc: add rcx, rax
    rcx = t20;

    // 0x1423d76cf: add r9, rdx
    r9 = t21;

    // 0x1423d76d2: add r9, r10
    r9 = t22;

    // 0x1423d76d5: imul rcx, qword ptr [rbp - 0x98]
    rcx = v9459;

    // 0x1423d76dd: add r9, rcx
    r9 = t23;

    // 0x1423d76f8: mov r14, qword ptr [rbp - 0x48]
    r14 = v2835;

    // 0x1423d76ff: mov rax, qword ptr [rbp - 0x18]
    rax = v8995;

    // 0x1423d7710: mov rsi, rcx
    rsi = v9497;

    // 0x1423d7713: mov r9, rcx
    r9 = v9497;

    // 0x1423d7716: xor rsi, rdx
    rsi = v9520;

    // 0x1423d771d: mov rcx, rsi
    rcx = v9533;

    // 0x1423d7724: mov r8, rsi
    r8 = v9533;

    // 0x1423d772b: shr r8, cl
    r8 = v9548;

    // 0x1423d7742: mov r12, r8
    r12 = v9579;

    // 0x1423d774f: mov rax, r9
    rax = v9524;

    // 0x1423d7752: xor rax, rsi
    rax = v9585;

    // 0x1423d7759: mov rcx, rax
    rcx = v9596;

    // 0x1423d7760: mov rdx, rax
    rdx = v9596;

    // 0x1423d776d: mov rax, rdi
    rax = v9389;

    // 0x1423d777a: mov r11, rax
    r11 = v9636;

    // 0x1423d77ad: mov rsi, r9
    rsi = v9524;

    // 0x1423d77b0: xor rsi, rdx
    rsi = v9693;

    // 0x1423d77b7: mov rcx, rsi
    rcx = v9704;

    // 0x1423d77be: mov r8, rsi
    r8 = v9704;

    // 0x1423d77f9: mov rdi, rdx
    rdi = v9801;

    // 0x1423d780d: mov rdx, r9
    rdx = v9524;

    // 0x1423d7810: mov r8, r9
    r8 = v9524;

    // 0x1423d781a: xor rdx, rax
    rdx = v9816;

    // 0x1423d7821: mov rcx, rdx
    rcx = v9840;

    // 0x1423d7828: mov rsi, rdx
    rsi = v9840;

    // 0x1423d786d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9411;

    // 0x1423d7877: imul r10, rdx
    r10 = v9564;

    // 0x1423d787b: mov r9, rdx
    r9 = v9960;

    // 0x1423d78a2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2915;

    // 0x1423d78a9: imul rax, rdi
    rax = v9984;

    // 0x1423d78c5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8995;

    // 0x1423d78c9: mov rax, rcx
    rax = v10039;

    // 0x1423d78f9: imul rdx, r9
    rdx = v10080;

    // 0x1423d791e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5253;

    // 0x1423d792c: or r14, qword ptr [rbp - 0x100]
    r14 = v10155;

    // 0x1423d793b: or r14, qword ptr [rbp - 0xb0]
    r14 = v10176;

    // 0x1423d7949: or r14, qword ptr [rbp - 0x88]
    r14 = v10190;

    // 0x1423d7954: or r14, rcx
    r14 = v10204;

    // 0x1423d7957: imul r11, r14
    r11 = v10053;

    // 0x1423d796b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2831;

    // 0x1423d7979: add r10, rcx
    r10 = v10250;

    // 0x1423d7986: mov r9, qword ptr [rax + r10]
    r9 = v10003;

    // 0x1423d7990: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2952;

    // 0x1423d7997: mov edx, esi
    rdx = t24;

    // 0x1423d7999: and edx, r11d
    rdx = t25;

    // 0x1423d799c: lea ecx, [r9 + rsi]
    rcx = t26;

    // 0x1423d79a0: and ecx, r11d
    rcx = t27;

    // 0x1423d79a3: lea r10d, [r9 + rsi]
    r10 = t28;

    // 0x1423d79a7: add r10d, 0x1020
    r10 = t29;

    // 0x1423d79ae: and r10d, r11d
    r10 = t30;

    // 0x1423d79b1: mov r8, r9
    r8 = v10272;

    // 0x1423d79bf: mov rax, rsi
    rax = v10276;

    // 0x1423d79c2: shr rax, 0x16
    rax = t31;

    // 0x1423d79c6: mov ebx, eax
    rbx = t32;

    // 0x1423d79c8: and ebx, r11d
    rbx = t33;

    // 0x1423d79d6: lea edx, [r8 + rax]
    rdx = t34;

    // 0x1423d79da: and edx, r11d
    rdx = t35;

    // 0x1423d79e0: adc eax, r8d
    rax = t36;

    // 0x1423d79e3: and r11d, eax
    r11 = t37;

    // 0x1423d79e6: shl rax, 0x16
    rax = t38;

    // 0x1423d79ea: or r10, rax
    r10 = t39;

    // 0x1423d79f1: shr rsi, 0x2c
    rsi = t40;

    // 0x1423d79f8: adc esi, r9d
    rsi = t41;

    // 0x1423d7a12: add ecx, esi
    rcx = t41;

    // 0x1423d7a1e: and rdx, r10
    rdx = t42;

    // 0x1423d7a21: shl rcx, 0x2c
    rcx = t43;

    // 0x1423d7a25: or rdx, rcx
    rdx = t44;

    // 0x1423d7a2f: sub rax, rdx
    rax = t45;

    // 0x1423d7a32: mov rsi, rdx
    rsi = v10537;

    // 0x1423d7a3c: imul rax, r14
    rax = v10546;

    // 0x1423d7a40: mov rdi, rax
    rdi = v10567;

    // 0x1423d7a54: mov r14, qword ptr [rbp - 0x48]
    r14 = v2835;

    // 0x1423d7a5b: mov r9, qword ptr [rbp - 0x18]
    r9 = v8995;

    // 0x1423d7a5f: mov rcx, r9
    rcx = v10595;

    // 0x1423d7a75: mov r8, qword ptr [rbp - 0x110]
    r8 = v9960;

    // 0x1423d7a7c: imul rdx, r8
    rdx = v10609;

    // 0x1423d7a83: sub rax, rsi
    rax = t46;

    // 0x1423d7a86: sub rax, rdi
    rax = t47;

    // 0x1423d7a93: add rcx, rax
    rcx = t48;

    // 0x1423d7a96: mov rbx, rcx
    rbx = v10657;

    // 0x1423d7aa6: mov r12, r14
    r12 = v10586;

    // 0x1423d7aa9: mov rdx, r9
    rdx = v10595;

    // 0x1423d7abc: imul rcx, r8
    rcx = v10690;

    // 0x1423d7ad7: mov r11, rdx
    r11 = v10720;

    // 0x1423d7b0c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3648;

    // 0x1423d7b10: xor rdx, r9
    rdx = v10768;

    // 0x1423d7b17: mov rcx, rdx
    rcx = v10779;

    // 0x1423d7b1e: mov rax, rdx
    rax = v10779;

    // 0x1423d7b25: shr rax, cl
    rax = v10794;

    // 0x1423d7b39: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5099;

    // 0x1423d7b47: mov rcx, rdx
    rcx = v10830;

    // 0x1423d7b4e: mov r10, rdx
    r10 = v10830;

    // 0x1423d7b70: mov rcx, r13
    rcx = v10875;

    // 0x1423d7b77: mov rsi, r13
    rsi = v10875;

    // 0x1423d7b8f: mov rcx, r15
    rcx = v10922;

    // 0x1423d7b96: mov rdx, r15
    rdx = v10922;

    // 0x1423d7bde: mov r9, rdx
    r9 = v11035;

    // 0x1423d7beb: mov r10, qword ptr [rbp - 0x60]
    r10 = v2999;

    // 0x1423d7bef: mov rdi, r10
    rdi = v11043;

    // 0x1423d7bf9: mov rcx, rdi
    rcx = v11054;

    // 0x1423d7c00: mov rdx, rdi
    rdx = v11054;

    // 0x1423d7c1e: mov rdi, r10
    rdi = v11043;

    // 0x1423d7c28: mov rcx, rdi
    rcx = v11113;

    // 0x1423d7c2f: mov rax, rdi
    rax = v11113;

    // 0x1423d7c50: mov r8, rcx
    r8 = v11162;

    // 0x1423d7c64: mov rsi, r10
    rsi = v11043;

    // 0x1423d7c6e: mov rcx, rsi
    rcx = v11193;

    // 0x1423d7c75: mov rdi, rsi
    rdi = v11193;

    // 0x1423d7c9d: mov r13, qword ptr [rbp - 0x98]
    r13 = v2915;

    // 0x1423d7ca4: imul rbx, r13
    rbx = v10665;

    // 0x1423d7cac: imul r11, r13
    r11 = v10728;

    // 0x1423d7cc0: mov rcx, rsi
    rcx = v11242;

    // 0x1423d7cd3: mov rdi, r10
    rdi = v11043;

    // 0x1423d7cdd: mov rcx, rdi
    rcx = v11338;

    // 0x1423d7ce4: mov r8, rdi
    r8 = v11338;

    // 0x1423d7d16: mov rdi, rcx
    rdi = v11409;

    // 0x1423d7d27: mov r8, r10
    r8 = v11043;

    // 0x1423d7d31: mov rcx, r8
    rcx = v11440;

    // 0x1423d7d38: mov rsi, r8
    rsi = v11440;

    // 0x1423d7d89: sub rcx, r15
    rcx = v11558;

    // 0x1423d7d94: mov rsi, rcx
    rsi = v11568;

    // 0x1423d7d97: lea r8, [rdi + r9]
    r8 = v11083;

    // 0x1423d7da8: imul rbx, qword ptr [rbp - 0x28]
    rbx = v11580;

    // 0x1423d7dba: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10272;

    // 0x1423d7dc1: mov r10, r14
    r10 = v11602;

    // 0x1423d7dc4: xor r10, r9
    r10 = v11600;

    // 0x1423d7dcb: mov rcx, r10
    rcx = v11613;

    // 0x1423d7dd2: mov rax, r10
    rax = v11613;

    // 0x1423d7dfa: mov r10, r14
    r10 = v11602;

    // 0x1423d7dfd: mov rdx, r14
    rdx = v11602;

    // 0x1423d7e00: xor r10, r8
    r10 = v11663;

    // 0x1423d7e07: mov rcx, r10
    rcx = v11676;

    // 0x1423d7e0e: mov r9, r10
    r9 = v11676;

    // 0x1423d7e1f: mov rcx, r12
    rcx = v10676;

    // 0x1423d7e29: imul r11, rcx
    r11 = v11644;

    // 0x1423d7e55: mov r8, rdx
    r8 = v11667;

    // 0x1423d7e58: xor r8, rax
    r8 = v11775;

    // 0x1423d7e5f: mov rcx, r8
    rcx = v11786;

    // 0x1423d7e66: mov r10, r8
    r10 = v11786;

    // 0x1423d7e9f: mov r8, rdx
    r8 = v11667;

    // 0x1423d7ea2: xor r8, rax
    r8 = v11861;

    // 0x1423d7ea9: mov rcx, r8
    rcx = v11872;

    // 0x1423d7eb0: mov r10, r8
    r10 = v11872;

    // 0x1423d7ef5: mov r10, qword ptr [rbp - 0x200]
    r10 = v2805;

    // 0x1423d7efc: imul rax, r10
    rax = t49;

    // 0x1423d7f00: mov r8, rdx
    r8 = v11667;

    // 0x1423d7f03: add rax, rdx
    rax = v11976;

    // 0x1423d7f10: xor r8, r14
    r8 = v11990;

    // 0x1423d7f17: mov rcx, r8
    rcx = v11999;

    // 0x1423d7f1e: mov r12, r8
    r12 = v11999;

    // 0x1423d7f32: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11083;

    // 0x1423d7f3c: sub r12, r15
    r12 = v12048;

    // 0x1423d7f3f: mov r13, rsi
    r13 = v11574;

    // 0x1423d7f42: sub r12, rsi
    r12 = v12056;

    // 0x1423d7f55: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v9524;

    // 0x1423d7f5c: xor rdx, rsi
    rdx = v12090;

    // 0x1423d7f63: mov rcx, rdx
    rcx = v12101;

    // 0x1423d7f6a: mov r14, rdx
    r14 = v12101;

    // 0x1423d7f92: sub r14, r15
    r14 = v12158;

    // 0x1423d7f95: sub r14, r13
    r14 = v12166;

    // 0x1423d7fa6: mov r15, rcx
    r15 = v12184;

    // 0x1423d7faf: sub r14, r8
    r14 = v12205;

    // 0x1423d7fbc: mov r12, qword ptr [rbp - 0x2b8]
    r12 = v9096;

    // 0x1423d7fc3: xor r12, rsi
    r12 = v12221;

    // 0x1423d7fca: mov rcx, r12
    rcx = v12232;

    // 0x1423d7fd1: mov r13, r12
    r13 = v12232;

    // 0x1423d8003: mov r14, qword ptr [rbp - 0x98]
    r14 = v2915;

    // 0x1423d801b: mov r12, rsi
    r12 = v12309;

    // 0x1423d8028: mov rsi, r13
    rsi = v12322;

    // 0x1423d802b: sub rsi, rdi
    rsi = v12341;

    // 0x1423d8034: sub rsi, r8
    rsi = v12359;

    // 0x1423d8037: sub rsi, rcx
    rsi = v12367;

    // 0x1423d8054: add rdi, r8
    rdi = v12409;

    // 0x1423d8057: add rdi, rcx
    rdi = v12417;

    // 0x1423d8067: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9411;

    // 0x1423d8072: mov rbx, rcx
    rbx = v12445;

    // 0x1423d8075: add rdx, r9
    rdx = v12435;

    // 0x1423d808a: imul rdx, r10
    rdx = t50;

    // 0x1423d808e: mov r8, qword ptr [rbp - 0x48]
    r8 = v11718;

    // 0x1423d8092: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10135;

    // 0x1423d8096: or rdi, r8
    rdi = v12487;

    // 0x1423d8099: or rdi, r15
    rdi = v12489;

    // 0x1423d80a7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8719;

    // 0x1423d80ae: imul rsi, r10
    rsi = v11974;

    // 0x1423d80b2: mov r9, r10
    r9 = v11974;

    // 0x1423d80b5: mov rdi, rsi
    rdi = v12534;

    // 0x1423d80c2: imul rdi, r10
    rdi = t51;

    // 0x1423d80c6: add rdi, rdx
    rdi = t52;

    // 0x1423d80c9: imul rsi, rcx
    rsi = t53;

    // 0x1423d80cd: mov rcx, r9
    rcx = v12538;

    // 0x1423d80d0: imul rcx, r10
    rcx = t54;

    // 0x1423d80d4: add rax, rsi
    rax = t55;

    // 0x1423d80d7: add rcx, rsi
    rcx = t56;

    // 0x1423d80de: add rdi, rax
    rdi = v12548;

    // 0x1423d80e1: sub rcx, rax
    rcx = v12574;

    // 0x1423d80e8: imul rcx, rbx
    rcx = v12594;

    // 0x1423d80ec: add rcx, rdi
    rcx = t57;

    // 0x1423d80f6: mov rcx, qword ptr [rbp - 0x278]
    rcx = v11387;

    // 0x1423d810d: mov rcx, qword ptr [rbp - 0x298]
    rcx = v10537;

    // 0x1423d8114: mov rdx, qword ptr [rbp - 0x290]
    rdx = v10567;

    // 0x1423d811b: lea rcx, [rdx + rcx]
    rcx = t58;

    // 0x1423d811f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11262;

    // 0x1423d8123: mov rcx, qword ptr [rdx + rcx]
    rcx = v10003;

    // 0x1423d8134: mov r13, qword ptr [rbp - 0x30]
    r13 = v3906;

    // 0x1423d8138: or rax, r13
    rax = v12689;

    // 0x1423d813b: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4031;

    // 0x1423d8142: or rax, r13
    rax = v12698;

    // 0x1423d8145: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4132;

    // 0x1423d814c: or rax, r14
    rax = v12707;

    // 0x1423d814f: or rax, qword ptr [rbp - 0x18]
    rax = v12716;

    // 0x1423d8153: or rax, r12
    rax = v12723;

    // 0x1423d8164: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5306;

    // 0x1423d816e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5391;

    // 0x1423d8178: mov r10, qword ptr [rbp - 0x70]
    r10 = v8473;

    // 0x1423d817f: mov r11, qword ptr [rbp - 0x68]
    r11 = v8563;

    // 0x1423d8186: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8635;

    // 0x1423d8190: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6934;

    // 0x1423d819a: mov r8, qword ptr [rbp - 0x88]
    r8 = v7033;

    // 0x1423d81a4: mov r9, qword ptr [rbp - 0x80]
    r9 = v7121;

    // 0x1423d81ab: or rax, r15
    rax = v12820;

    // 0x1423d81b8: imul rcx, rax
    rcx = v12834;

    // 0x1423d81c9: imul r15, qword ptr [rbp - 0x128]
    r15 = v2818;

    // 0x1423d81e2: imul rcx, rax
    rcx = v12865;

    // 0x1423d81f3: imul r15, qword ptr [rbp - 0x120]
    r15 = v3029;

    // 0x1423d8202: or r13, r14
    r13 = v12714;

    // 0x1423d8205: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3906;

    // 0x1423d8209: or rcx, qword ptr [rbp - 0x10]
    rcx = v12456;

    // 0x1423d820d: or r13, rcx
    r13 = v12905;

    // 0x1423d8210: or r13, r12
    r13 = v12912;

    // 0x1423d8240: imul rcx, r13
    rcx = v12996;

    // 0x1423d8244: mov r15, r13
    r15 = v12989;

    // 0x1423d8263: mov rdx, qword ptr [rbp - 0x300]
    rdx = v2980;

    // 0x1423d826a: imul rdx, r13
    rdx = v13029;

    // 0x1423d8278: add rcx, rdx
    rcx = t59;

    // 0x1423d8282: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3055;

    // 0x1423d8289: mov r13, qword ptr [rbp - 0x58]
    r13 = v12667;

    // 0x1423d828d: sub rcx, r13
    rcx = v13056;

    // 0x1423d8290: imul rcx, r15
    rcx = v13060;

    // 0x1423d8294: mov r11, rcx
    r11 = v13068;

    // 0x1423d82a1: imul rcx, rax
    rcx = v13074;

    // 0x1423d82c8: imul rcx, rax
    rcx = v13105;

    // 0x1423d82e8: mov rax, qword ptr [rbp - 0x2d8]
    rax = v4854;

    // 0x1423d8305: mov rdi, rax
    rdi = v13153;

    // 0x1423d830f: mov rcx, rdi
    rcx = v13166;

    // 0x1423d8316: mov rdx, rdi
    rdx = v13166;

    // 0x1423d832a: mov r9, rax
    r9 = v13153;

    // 0x1423d8334: mov rcx, r9
    rcx = v13206;

    // 0x1423d833b: mov r10, r9
    r10 = v13206;

    // 0x1423d836d: mov r8, rax
    r8 = v13153;

    // 0x1423d8377: mov rcx, r8
    rcx = v13284;

    // 0x1423d837e: mov r9, r8
    r9 = v13284;

    // 0x1423d83b3: mov rcx, rax
    rcx = v13356;

    // 0x1423d83ba: mov r8, rax
    r8 = v13356;

    // 0x1423d83db: add r11, r13
    r11 = v13072;

    // 0x1423d83f5: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v7268;

    // 0x1423d83fc: mov rdi, r11
    rdi = v13442;

    // 0x1423d8406: mov rcx, rdi
    rcx = v13453;

    // 0x1423d840d: mov rdx, rdi
    rdx = v13453;

    // 0x1423d8428: mov r8, r11
    r8 = v13442;

    // 0x1423d8432: mov rcx, r8
    rcx = v13504;

    // 0x1423d8439: mov rsi, r8
    rsi = v13504;

    // 0x1423d8464: mov r8, r11
    r8 = v13442;

    // 0x1423d846e: mov rcx, r8
    rcx = v13571;

    // 0x1423d8475: mov r9, r8
    r9 = v13571;

    // 0x1423d84a7: mov rcx, r11
    rcx = v13636;

    // 0x1423d84ae: mov r10, r11
    r10 = v13636;

    // 0x1423d84e7: mov rax, qword ptr [rbp - 0x2c8]
    rax = v6389;

    // 0x1423d84fa: mov rdi, rax
    rdi = v13757;

    // 0x1423d8504: mov rcx, rdi
    rcx = v13768;

    // 0x1423d850b: mov rsi, rdi
    rsi = v13768;

    // 0x1423d8522: mov r9, rax
    r9 = v13757;

    // 0x1423d852c: mov rcx, r9
    rcx = v13815;

    // 0x1423d8533: mov rdi, r9
    rdi = v13815;

    // 0x1423d8555: mov r8, rax
    r8 = v13757;

    // 0x1423d855f: mov rcx, r8
    rcx = v13877;

    // 0x1423d8566: mov r9, r8
    r9 = v13877;

    // 0x1423d85a8: mov rcx, rax
    rcx = v13958;

    // 0x1423d85af: mov r8, rax
    r8 = v13958;

    // 0x1423d85eb: mov r10, qword ptr [rbp - 0x2f0]
    r10 = v5655;

    // 0x1423d85f2: mov rdi, r10
    rdi = v14041;

    // 0x1423d85fc: mov rcx, rdi
    rcx = v14052;

    // 0x1423d8603: mov rdx, rdi
    rdx = v14052;

    // 0x1423d8624: mov rdi, r10
    rdi = v14041;

    // 0x1423d862e: mov rcx, rdi
    rcx = v14118;

    // 0x1423d8635: mov rax, rdi
    rax = v14118;

    // 0x1423d8653: mov r8, r10
    r8 = v14041;

    // 0x1423d865d: mov rcx, r8
    rcx = v14176;

    // 0x1423d8664: mov rsi, r8
    rsi = v14176;

    // 0x1423d868f: mov r8, r10
    r8 = v14041;

    // 0x1423d8699: mov rcx, r8
    rcx = v14243;

    // 0x1423d86a0: mov rdi, r8
    rdi = v14243;

    // 0x1423d8704: mov r8, rax
    r8 = v14372;

    // 0x1423d8707: xor r8, rdi
    r8 = v14374;

    // 0x1423d870e: mov rcx, r8
    rcx = v14385;

    // 0x1423d8715: mov rsi, r8
    rsi = v14385;

    // 0x1423d8729: mov r10, rax
    r10 = v14372;

    // 0x1423d872c: xor r10, r9
    r10 = v14414;

    // 0x1423d8733: mov rcx, r10
    rcx = v14425;

    // 0x1423d873a: mov rdx, r10
    rdx = v14425;

    // 0x1423d876c: mov r8, rax
    r8 = v14372;

    // 0x1423d876f: xor r8, rsi
    r8 = v14492;

    // 0x1423d8776: mov rcx, r8
    rcx = v14503;

    // 0x1423d877d: mov r9, r8
    r9 = v14503;

    // 0x1423d879e: or rsi, rdi
    rsi = v14485;

    // 0x1423d87ab: xor rax, rdi
    rax = v14566;

    // 0x1423d87b2: mov rcx, rax
    rcx = v14575;

    // 0x1423d87b9: mov r8, rax
    r8 = v14575;

    // 0x1423d87dc: or rax, rsi
    rax = v14559;

    // 0x1423d87e2: mov rax, qword ptr [rbp - 0x2d0]
    rax = v6770;

    // 0x1423d8801: mov r8, rax
    r8 = v14672;

    // 0x1423d8804: xor r8, rdi
    r8 = v14674;

    // 0x1423d880b: mov rcx, r8
    rcx = v14685;

    // 0x1423d8812: mov rsi, r8
    rsi = v14685;

    // 0x1423d8820: or r15, rdx
    r15 = v14714;

    // 0x1423d8834: mov r8, rax
    r8 = v14672;

    // 0x1423d8837: xor r8, rdi
    r8 = v14739;

    // 0x1423d883e: mov rcx, r8
    rcx = v14750;

    // 0x1423d8845: mov rdx, r8
    rdx = v14750;

    // 0x1423d8863: mov r9, rax
    r9 = v14672;

    // 0x1423d8866: xor r9, r8
    r9 = v14797;

    // 0x1423d886d: mov rcx, r9
    rcx = v14808;

    // 0x1423d8874: mov rdi, r9
    rdi = v14808;

    // 0x1423d889f: xor rax, rsi
    rax = v14864;

    // 0x1423d88a6: mov rcx, rax
    rcx = v14873;

    // 0x1423d88ad: mov r8, rax
    r8 = v14873;

    // 0x1423d88c4: or rcx, r10
    rcx = v14839;

    // 0x1423d88e1: or rax, rcx
    rax = v14911;

    // 0x1423d88e8: mov rax, qword ptr [rbp - 0x318]
    rax = v5006;

    // 0x1423d890e: mov r8, rax
    r8 = v14995;

    // 0x1423d8918: mov rcx, r8
    rcx = v15008;

    // 0x1423d891f: mov rsi, r8
    rsi = v15008;

    // 0x1423d894a: mov r8, rax
    r8 = v14995;

    // 0x1423d8954: mov rcx, r8
    rcx = v15075;

    // 0x1423d895b: mov rdx, r8
    rdx = v15075;

    // 0x1423d8979: mov r9, rax
    r9 = v14995;

    // 0x1423d8983: mov rcx, r9
    rcx = v15133;

    // 0x1423d898a: mov rdi, r9
    rdi = v15133;

    // 0x1423d89bc: mov rcx, rax
    rcx = v15198;

    // 0x1423d89c3: mov r8, rax
    r8 = v15198;

    // 0x1423d8a16: mov r8, rdx
    r8 = v15296;

    // 0x1423d8a20: mov rcx, r8
    rcx = v15309;

    // 0x1423d8a27: mov rdi, r8
    rdi = v15309;

    // 0x1423d8a38: mov r9, qword ptr [rbp - 0x118]
    r9 = v10749;

    // 0x1423d8a3f: mov r10, qword ptr [rbp - 0x110]
    r10 = v11277;

    // 0x1423d8a5b: mov r9, rdx
    r9 = v15296;

    // 0x1423d8a65: mov rcx, r9
    rcx = v15377;

    // 0x1423d8a6c: mov rsi, r9
    rsi = v15377;

    // 0x1423d8a8a: mov r10, rdx
    r10 = v15296;

    // 0x1423d8a94: mov rcx, r10
    rcx = v15435;

    // 0x1423d8a9b: mov r8, r10
    r8 = v15435;

    // 0x1423d8acd: mov rcx, rdx
    rcx = v15500;

    // 0x1423d8ad4: mov r9, rdx
    r9 = v15500;

    // 0x1423d8b2e: mov r9, rsi
    r9 = v15620;

    // 0x1423d8b38: mov rcx, r9
    rcx = v15633;

    // 0x1423d8b3f: mov rdi, r9
    rdi = v15633;

    // 0x1423d8b50: mov r10, rsi
    r10 = v15620;

    // 0x1423d8b64: mov rcx, r10
    rcx = v15683;

    // 0x1423d8b6b: mov rax, r10
    rax = v15683;

    // 0x1423d8b9d: mov r8, rsi
    r8 = v15620;

    // 0x1423d8ba7: mov rcx, r8
    rcx = v15761;

    // 0x1423d8bae: mov r10, r8
    r10 = v15761;

    // 0x1423d8be3: mov rcx, rsi
    rcx = v15833;

    // 0x1423d8bea: mov r9, rsi
    r9 = v15833;

    // 0x1423d8c38: mov r9, rax
    r9 = v15931;

    // 0x1423d8c42: mov rcx, r9
    rcx = v15944;

    // 0x1423d8c49: mov rsi, r9
    rsi = v15944;

    // 0x1423d8c60: mov rdi, rax
    rdi = v15931;

    // 0x1423d8c74: mov rcx, rdi
    rcx = v16010;

    // 0x1423d8c7b: mov r8, rdi
    r8 = v16010;

    // 0x1423d8ca6: mov r9, rax
    r9 = v15931;

    // 0x1423d8cb0: mov rcx, r9
    rcx = v16077;

    // 0x1423d8cb7: mov r10, r9
    r10 = v16077;

    // 0x1423d8ce9: mov rcx, rax
    rcx = v16142;

    // 0x1423d8cf0: mov r10, rax
    r10 = v16142;

    // 0x1423d8d23: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3375;

    // 0x1423d8d3d: mov r8, rdx
    r8 = v16239;

    // 0x1423d8d40: xor r8, rax
    r8 = v16246;

    // 0x1423d8d47: mov rcx, r8
    rcx = v16257;

    // 0x1423d8d4e: mov rdi, r8
    rdi = v16257;

    // 0x1423d8d6c: mov r8, rdx
    r8 = v16239;

    // 0x1423d8d6f: xor r8, rsi
    r8 = v16305;

    // 0x1423d8d76: mov rcx, r8
    rcx = v16316;

    // 0x1423d8d7d: mov rax, r8
    rax = v16316;

    // 0x1423d8da8: mov r8, rdx
    r8 = v16239;

    // 0x1423d8dab: xor r8, rdi
    r8 = v16372;

    // 0x1423d8db2: mov rcx, r8
    rcx = v16383;

    // 0x1423d8db9: mov r9, r8
    r9 = v16383;

    // 0x1423d8de4: xor rdx, r9
    rdx = v16439;

    // 0x1423d8deb: mov rcx, rdx
    rcx = v16448;

    // 0x1423d8df2: mov r8, rdx
    r8 = v16448;

    // 0x1423d8dfc: or rdi, rsi
    rdi = v16365;

    // 0x1423d8e18: or rcx, rdi
    rcx = v16477;

    // 0x1423d8e24: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3539;

    // 0x1423d8e38: mov r8, rdx
    r8 = v16544;

    // 0x1423d8e3b: xor r8, rsi
    r8 = v16551;

    // 0x1423d8e42: mov rcx, r8
    rcx = v16562;

    // 0x1423d8e49: mov rdi, r8
    rdi = v16562;

    // 0x1423d8e53: or r11, rax
    r11 = v16535;

    // 0x1423d8e67: mov rsi, rdx
    rsi = v16544;

    // 0x1423d8e6a: xor rsi, r8
    rsi = v16609;

    // 0x1423d8e71: mov rcx, rsi
    rcx = v16620;

    // 0x1423d8e78: mov rax, rsi
    rax = v16620;

    // 0x1423d8ea3: mov r8, rdx
    r8 = v16544;

    // 0x1423d8ea6: xor r8, rdi
    r8 = v16676;

    // 0x1423d8ead: mov rcx, r8
    rcx = v16687;

    // 0x1423d8eb4: mov r9, r8
    r9 = v16687;

    // 0x1423d8edf: xor rdx, r8
    rdx = v16743;

    // 0x1423d8ee6: mov rcx, rdx
    rcx = v16752;

    // 0x1423d8eed: mov r9, rdx
    r9 = v16752;

    // 0x1423d8ef7: or rdi, rsi
    rdi = v16669;

    // 0x1423d8f14: or rax, rdi
    rax = v16781;

    // 0x1423d8f38: mov rax, r15
    rax = v15046;

    // 0x1423d8f55: mov r9, qword ptr [rbp - 0x148]
    r9 = v3496;

    // 0x1423d8f69: mov r8, r9
    r8 = v16929;

    // 0x1423d8f6c: xor r8, rdi
    r8 = v16936;

    // 0x1423d8f73: mov rcx, r8
    rcx = v16947;

    // 0x1423d8f7a: mov rsi, r8
    rsi = v16947;

    // 0x1423d8f8e: mov r11, r9
    r11 = v16929;

    // 0x1423d8f91: xor r11, r10
    r11 = v16976;

    // 0x1423d8f98: mov rcx, r11
    rcx = v16987;

    // 0x1423d8f9f: mov rax, r11
    rax = v16987;

    // 0x1423d8fd1: mov r8, r9
    r8 = v16929;

    // 0x1423d8fd4: xor r8, rsi
    r8 = v17054;

    // 0x1423d8fdb: mov rcx, r8
    rcx = v17065;

    // 0x1423d8fe2: mov r10, r8
    r10 = v17065;

    // 0x1423d9003: or rsi, rdi
    rsi = v17047;

    // 0x1423d9010: xor r9, rdi
    r9 = v17128;

    // 0x1423d9017: mov rcx, r9
    rcx = v17137;

    // 0x1423d901e: mov r8, r9
    r8 = v17137;

    // 0x1423d9041: or rax, rsi
    rax = v17121;

    // 0x1423d904c: mov rax, qword ptr [rbp - 0x140]
    rax = v4234;

    // 0x1423d9066: mov rdi, rax
    rdi = v17227;

    // 0x1423d9069: mov rdx, rax
    rdx = v17227;

    // 0x1423d906c: xor rdi, rsi
    rdi = v17236;

    // 0x1423d9073: mov rcx, rdi
    rcx = v17249;

    // 0x1423d907a: mov rax, rdi
    rax = v17249;

    // 0x1423d9091: mov r10, rdx
    r10 = v17240;

    // 0x1423d9094: xor r10, r8
    r10 = v17285;

    // 0x1423d909b: mov rcx, r10
    rcx = v17296;

    // 0x1423d90a2: mov rdi, r10
    rdi = v17296;

    // 0x1423d90c4: mov r8, rdx
    r8 = v17240;

    // 0x1423d90c7: xor r8, rsi
    r8 = v17347;

    // 0x1423d90ce: mov rcx, r8
    rcx = v17358;

    // 0x1423d90d5: mov r10, r8
    r10 = v17358;

    // 0x1423d9103: or rsi, rcx
    rsi = v17389;

    // 0x1423d9110: xor rdx, rdi
    rdx = v17430;

    // 0x1423d9117: mov rcx, rdx
    rcx = v17439;

    // 0x1423d911e: mov r8, rdx
    r8 = v17439;

    // 0x1423d9141: or rax, rsi
    rax = v17423;

    // 0x1423d915f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3862;

    // 0x1423d9166: mov r8, rdx
    r8 = v17537;

    // 0x1423d9169: xor r8, rdi
    r8 = v17535;

    // 0x1423d9170: mov rcx, r8
    rcx = v17548;

    // 0x1423d9177: mov rax, r8
    rax = v17548;

    // 0x1423d917e: shr rax, cl
    rax = v17563;

    // 0x1423d918e: mov r11, rdx
    r11 = v17537;

    // 0x1423d9191: xor r11, r10
    r11 = v17584;

    // 0x1423d9198: mov rcx, r11
    rcx = v17595;

    // 0x1423d919f: mov r8, r11
    r8 = v17595;

    // 0x1423d91c1: mov r10, rdx
    r10 = v17537;

    // 0x1423d91c4: xor r10, rdi
    r10 = v17646;

    // 0x1423d91cb: mov rcx, r10
    rcx = v17657;

    // 0x1423d91d2: mov r11, r10
    r11 = v17657;

    // 0x1423d9200: or rdi, rcx
    rdi = v17688;

    // 0x1423d920d: xor rdx, r8
    rdx = v17729;

    // 0x1423d9214: mov rcx, rdx
    rcx = v17738;

    // 0x1423d921b: mov r10, rdx
    r10 = v17738;

    // 0x1423d923e: or rax, rdi
    rax = v17722;

    // 0x1423d9252: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4198;

    // 0x1423d9266: mov r10, rdx
    r10 = v17836;

    // 0x1423d9269: xor r10, r8
    r10 = v17843;

    // 0x1423d9270: mov rcx, r10
    rcx = v17854;

    // 0x1423d9277: mov rdi, r10
    rdi = v17854;

    // 0x1423d928b: mov r15, rdx
    r15 = v17836;

    // 0x1423d928e: xor r15, r11
    r15 = v17883;

    // 0x1423d9295: mov rcx, r15
    rcx = v17894;

    // 0x1423d929c: mov rax, r15
    rax = v17894;

    // 0x1423d92ce: mov r10, rdx
    r10 = v17836;

    // 0x1423d92d1: xor r10, rdi
    r10 = v17961;

    // 0x1423d92d8: mov rcx, r10
    rcx = v17972;

    // 0x1423d92df: mov r11, r10
    r11 = v17972;

    // 0x1423d9300: or rdi, r8
    rdi = v17954;

    // 0x1423d930d: xor rdx, r8
    rdx = v18035;

    // 0x1423d9314: mov rcx, rdx
    rcx = v18044;

    // 0x1423d931b: mov r10, rdx
    r10 = v18044;

    // 0x1423d933e: or rcx, rdi
    rcx = v18028;

    // 0x1423d934a: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3395;

    // 0x1423d935e: mov r11, rdx
    r11 = v18133;

    // 0x1423d9361: xor r11, r8
    r11 = v18140;

    // 0x1423d9368: mov rcx, r11
    rcx = v18151;

    // 0x1423d936f: mov rdi, r11
    rdi = v18151;

    // 0x1423d937f: mov rsi, r13
    rsi = v17826;

    // 0x1423d9399: mov r11, rdx
    r11 = v18133;

    // 0x1423d939c: xor r11, r8
    r11 = v18209;

    // 0x1423d93a3: mov rcx, r11
    rcx = v18220;

    // 0x1423d93aa: mov rax, r11
    rax = v18220;

    // 0x1423d93c8: mov r15, rdx
    r15 = v18133;

    // 0x1423d93cb: xor r15, r11
    r15 = v18267;

    // 0x1423d93d2: mov rcx, r15
    rcx = v18278;

    // 0x1423d93d9: mov r8, r15
    r8 = v18278;

    // 0x1423d9404: xor rdx, rdi
    rdx = v18334;

    // 0x1423d940b: mov rcx, rdx
    rcx = v18343;

    // 0x1423d9412: mov r11, rdx
    r11 = v18343;

    // 0x1423d9429: or rcx, r12
    rcx = v18309;

    // 0x1423d9446: or rax, rcx
    rax = v18381;

    // 0x1423d9464: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3598;

    // 0x1423d9478: mov r15, rdx
    r15 = v18464;

    // 0x1423d947b: xor r15, r11
    r15 = v18471;

    // 0x1423d9482: mov rcx, r15
    rcx = v18482;

    // 0x1423d9489: mov r8, r15
    r8 = v18482;

    // 0x1423d949d: mov r13, rdx
    r13 = v18464;

    // 0x1423d94a0: xor r13, r12
    r13 = v18511;

    // 0x1423d94a7: mov rcx, r13
    rcx = v18522;

    // 0x1423d94ae: mov rax, r13
    rax = v18522;

    // 0x1423d94e0: mov r15, rdx
    r15 = v18464;

    // 0x1423d94e3: xor r15, r8
    r15 = v18589;

    // 0x1423d94ea: mov rcx, r15
    rcx = v18600;

    // 0x1423d94f1: mov r12, r15
    r12 = v18600;

    // 0x1423d9512: or r8, r11
    r8 = v18582;

    // 0x1423d951f: xor rdx, r11
    rdx = v18663;

    // 0x1423d9526: mov rcx, rdx
    rcx = v18672;

    // 0x1423d952d: mov r15, rdx
    r15 = v18672;

    // 0x1423d9550: or rcx, r8
    rcx = v18656;

    // 0x1423d955e: mov rax, qword ptr [rbp - 0x320]
    rax = v8318;

    // 0x1423d9582: and rsi, rcx
    rsi = v18787;

    // 0x1423d9592: mov r11, rdx
    r11 = v18796;

    // 0x1423d9595: xor r11, r12
    r11 = v18798;

    // 0x1423d959c: mov rcx, r11
    rcx = v18809;

    // 0x1423d95a3: mov r13, r11
    r13 = v18809;

    // 0x1423d95b0: mov r8, rsi
    r8 = v18838;

    // 0x1423d95c4: mov r12, rdx
    r12 = v18796;

    // 0x1423d95c7: xor r12, r11
    r12 = v18858;

    // 0x1423d95ce: mov rcx, r12
    rcx = v18869;

    // 0x1423d95d5: mov r15, r12
    r15 = v18869;

    // 0x1423d9600: mov rax, rdx
    rax = v18796;

    // 0x1423d9603: xor rax, r11
    rax = v18925;

    // 0x1423d960a: mov rcx, rax
    rcx = v18936;

    // 0x1423d9611: mov r13, rax
    r13 = v18936;

    // 0x1423d963c: xor rdx, r11
    rdx = v18992;

    // 0x1423d9643: mov rcx, rdx
    rcx = v19001;

    // 0x1423d964a: mov r13, rdx
    r13 = v19001;

    // 0x1423d9654: or rax, r12
    rax = v18918;

    // 0x1423d9670: or rcx, rax
    rcx = v19030;

    // 0x1423d967e: mov rax, qword ptr [rbp - 0x330]
    rax = v7844;

    // 0x1423d969c: mov rax, r11
    rax = v19115;

    // 0x1423d969f: xor rax, r13
    rax = v19117;

    // 0x1423d96a6: mov rcx, rax
    rcx = v19128;

    // 0x1423d96ad: mov r12, rax
    r12 = v19128;

    // 0x1423d96c4: mov rdx, r11
    rdx = v19115;

    // 0x1423d96c7: xor rdx, rax
    rdx = v19164;

    // 0x1423d96ce: mov rcx, rdx
    rcx = v19175;

    // 0x1423d96d5: mov r15, rdx
    r15 = v19175;

    // 0x1423d96f7: mov rdx, r11
    rdx = v19115;

    // 0x1423d96fa: xor rdx, rax
    rdx = v19226;

    // 0x1423d9701: mov rcx, rdx
    rcx = v19237;

    // 0x1423d9708: mov r13, rdx
    r13 = v19237;

    // 0x1423d9736: or r12, rcx
    r12 = v19268;

    // 0x1423d9743: xor r11, rax
    r11 = v19309;

    // 0x1423d974a: mov rcx, r11
    rcx = v19318;

    // 0x1423d9751: mov rdx, r11
    rdx = v19318;

    // 0x1423d977e: or rax, r12
    rax = v19302;

    // 0x1423d9790: mov rax, qword ptr [rbp - 0x180]
    rax = v6194;

    // 0x1423d97ad: mov rax, rsi
    rax = v19450;

    // 0x1423d97b0: xor rax, r12
    rax = v19452;

    // 0x1423d97b7: mov rcx, rax
    rcx = v19463;

    // 0x1423d97be: mov r15, rax
    r15 = v19463;

    // 0x1423d97d5: mov rdx, rsi
    rdx = v19450;

    // 0x1423d97d8: xor rdx, rax
    rdx = v19499;

    // 0x1423d97df: mov rcx, rdx
    rcx = v19510;

    // 0x1423d97e6: mov r11, rdx
    r11 = v19510;

    // 0x1423d9808: mov rdx, rsi
    rdx = v19450;

    // 0x1423d980b: xor rdx, rax
    rdx = v19561;

    // 0x1423d9812: mov rcx, rdx
    rcx = v19572;

    // 0x1423d9819: mov r12, rdx
    r12 = v19572;

    // 0x1423d9847: or r15, rcx
    r15 = v19603;

    // 0x1423d9854: xor rsi, rax
    rsi = v19644;

    // 0x1423d985b: mov rcx, rsi
    rcx = v19653;

    // 0x1423d9862: mov rdx, rsi
    rdx = v19653;

    // 0x1423d988d: or rax, r15
    rax = v19637;

    // 0x1423d98ad: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4457;

    // 0x1423d98ca: mov rax, rsi
    rax = v19791;

    // 0x1423d98cd: xor rax, r15
    rax = v19793;

    // 0x1423d98d4: mov rcx, rax
    rcx = v19804;

    // 0x1423d98db: mov rbx, rax
    rbx = v19804;

    // 0x1423d98f2: mov rdx, rsi
    rdx = v19791;

    // 0x1423d98f5: xor rdx, rax
    rdx = v19840;

    // 0x1423d98fc: mov rcx, rdx
    rcx = v19851;

    // 0x1423d9903: mov r11, rdx
    r11 = v19851;

    // 0x1423d9925: mov rdx, rsi
    rdx = v19791;

    // 0x1423d9928: xor rdx, rax
    rdx = v19902;

    // 0x1423d992f: mov rcx, rdx
    rcx = v19913;

    // 0x1423d9936: mov r12, rdx
    r12 = v19913;

    // 0x1423d993d: shr r12, cl
    r12 = v19928;

    // 0x1423d9964: or r15, rcx
    r15 = v19944;

    // 0x1423d9971: xor rsi, rax
    rsi = v19985;

    // 0x1423d9978: mov rcx, rsi
    rcx = v19994;

    // 0x1423d997f: mov rdx, rsi
    rdx = v19994;

    // 0x1423d99a2: or rax, r15
    rax = v19978;

    // 0x1423d99c7: mov rdx, rsi
    rdx = v20090;

    // 0x1423d99ca: xor rdx, rax
    rdx = v20092;

    // 0x1423d99d1: mov rcx, rdx
    rcx = v20103;

    // 0x1423d99d8: mov r11, rdx
    r11 = v20103;

    // 0x1423d99fc: mov rdx, rsi
    rdx = v20090;

    // 0x1423d99ff: xor rdx, rax
    rdx = v20160;

    // 0x1423d9a06: mov rcx, rdx
    rcx = v20171;

    // 0x1423d9a0d: mov r10, rdx
    r10 = v20171;

    // 0x1423d9a2b: mov rdx, rsi
    rdx = v20090;

    // 0x1423d9a2e: xor rdx, rax
    rdx = v20218;

    // 0x1423d9a35: mov rcx, rdx
    rcx = v20229;

    // 0x1423d9a3c: mov rbx, rdx
    rbx = v20229;

    // 0x1423d9a67: xor rsi, rax
    rsi = v20285;

    // 0x1423d9a6e: mov rcx, rsi
    rcx = v20294;

    // 0x1423d9a75: mov rdx, rsi
    rdx = v20294;

    // 0x1423d9a8c: or rcx, r15
    rcx = v20260;

    // 0x1423d9ab3: or rax, rcx
    rax = v20332;

    // 0x1423d9aba: and r14, rdi
    r14 = v18446;

    // 0x1423d9abd: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4647;

    // 0x1423d9ada: mov rdx, rsi
    rdx = v20421;

    // 0x1423d9add: xor rdx, rax
    rdx = v20423;

    // 0x1423d9ae4: mov rcx, rdx
    rcx = v20434;

    // 0x1423d9aeb: mov r10, rdx
    r10 = v20434;

    // 0x1423d9b10: mov rdx, rsi
    rdx = v20421;

    // 0x1423d9b13: xor rdx, rax
    rdx = v20491;

    // 0x1423d9b1a: mov rcx, rdx
    rcx = v20502;

    // 0x1423d9b21: mov rdi, rdx
    rdi = v20502;

    // 0x1423d9b3f: mov rdx, rsi
    rdx = v20421;

    // 0x1423d9b42: xor rdx, rax
    rdx = v20549;

    // 0x1423d9b49: mov rcx, rdx
    rcx = v20560;

    // 0x1423d9b50: mov r11, rdx
    r11 = v20560;

    // 0x1423d9b7b: xor rsi, rax
    rsi = v20616;

    // 0x1423d9b82: mov rcx, rsi
    rcx = v20625;

    // 0x1423d9b89: mov rdx, rsi
    rdx = v20625;

    // 0x1423d9ba0: or rcx, rbx
    rcx = v20591;

    // 0x1423d9bc7: or rax, rcx
    rax = v20663;

    // 0x1423d9bd8: and r14, rax
    r14 = v20728;

    // 0x1423d9bdb: mov rax, r10
    rax = v20726;

    // 0x1423d9bf0: mov r15, r14
    r15 = v20746;

    // 0x1423d9bfa: or r15, r8
    r15 = 0xffffffffffffffff;

    // 0x1423d9bff: mov rcx, qword ptr [rbp - 0x130]
    rcx = v16893;

    // 0x1423d9c1a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v16906;

    // 0x1423d9c21: seta r13b
    r13 = 0x1;

    // 0x1423d9c30: lea rdx, [rcx + r8]
    rdx = v18845;

    // 0x1423d9c45: mov rcx, rdx
    rcx = v20853;

    // 0x1423d9c48: and rcx, rax
    rcx = v20866;

    // 0x1423d9c58: mov rcx, rdx
    rcx = v20896;

    // 0x1423d9c5b: and rcx, rax
    rcx = v20866;

    // 0x1423d9c68: mov r8, rbx
    r8 = v20924;

    // 0x1423d9c6b: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3442;

    // 0x1423d9c85: mov rdi, r9
    rdi = v20937;

    // 0x1423d9c88: xor rdi, rax
    rdi = v20944;

    // 0x1423d9c8f: mov rcx, rdi
    rcx = v20955;

    // 0x1423d9c96: mov rsi, rdi
    rsi = v20955;

    // 0x1423d9ca0: mov rbx, rdx
    rbx = v20896;

    // 0x1423d9cbf: mov rdi, r9
    rdi = v20937;

    // 0x1423d9cc2: xor rdi, rax
    rdi = v21022;

    // 0x1423d9cc9: mov rcx, rdi
    rcx = v21033;

    // 0x1423d9cd0: mov rdx, rdi
    rdx = v21033;

    // 0x1423d9cee: mov r8, r9
    r8 = v20937;

    // 0x1423d9cf1: xor r8, rax
    r8 = v21080;

    // 0x1423d9cf8: mov rcx, r8
    rcx = v21091;

    // 0x1423d9cff: mov rdi, r8
    rdi = v21091;

    // 0x1423d9d2a: mov r8, r9
    r8 = v20937;

    // 0x1423d9d2d: xor r8, rax
    r8 = v21147;

    // 0x1423d9d34: mov rcx, r8
    rcx = v21158;

    // 0x1423d9d3b: mov rsi, r8
    rsi = v21158;

    // 0x1423d9d52: or rcx, r11
    rcx = v21122;

    // 0x1423d9d82: or rax, rcx
    rax = v21196;

    // 0x1423d9d92: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3840;

    // 0x1423d9dac: mov r11, r8
    r11 = v21292;

    // 0x1423d9daf: xor r11, rdi
    r11 = v21301;

    // 0x1423d9db6: mov rcx, r11
    rcx = v21312;

    // 0x1423d9dbd: mov rsi, r11
    rsi = v21312;

    // 0x1423d9dc9: mov rdx, r8
    rdx = v21292;

    // 0x1423d9dd6: xor rdx, r14
    rdx = v21351;

    // 0x1423d9ddd: mov rcx, rdx
    rcx = v21360;

    // 0x1423d9de4: mov rax, rdx
    rax = v21360;

    // 0x1423d9e16: mov rdi, r8
    rdi = v21292;

    // 0x1423d9e19: xor rdi, rsi
    rdi = v21427;

    // 0x1423d9e20: mov rcx, rdi
    rcx = v21438;

    // 0x1423d9e27: mov r11, rdi
    r11 = v21438;

    // 0x1423d9e48: or rdi, rdx
    rdi = v21420;

    // 0x1423d9e55: mov rsi, r8
    rsi = v21292;

    // 0x1423d9e58: xor rsi, rdx
    rsi = v21501;

    // 0x1423d9e5f: mov rcx, rsi
    rcx = v21512;

    // 0x1423d9e66: mov r11, rsi
    r11 = v21512;

    // 0x1423d9e8a: or rax, rdi
    rax = v21494;

    // 0x1423d9e91: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v4149;

    // 0x1423d9eb0: mov r14, rsi
    r14 = v21586;

    // 0x1423d9eb3: xor r14, rdx
    r14 = v21609;

    // 0x1423d9eba: mov rcx, r14
    rcx = v21620;

    // 0x1423d9ec1: mov rax, r14
    rax = v21620;

    // 0x1423d9edf: mov r11, rsi
    r11 = v21586;

    // 0x1423d9ee2: xor r11, rdx
    r11 = v21668;

    // 0x1423d9ee9: mov rcx, r11
    rcx = v21679;

    // 0x1423d9ef0: mov r14, r11
    r14 = v21679;

    // 0x1423d9f1b: mov r14, rsi
    r14 = v21586;

    // 0x1423d9f1e: xor r14, rdx
    r14 = v21735;

    // 0x1423d9f25: mov rcx, r14
    rcx = v21746;

    // 0x1423d9f2c: mov r12, r14
    r12 = v21746;

    // 0x1423d9f57: xor rsi, rdx
    rsi = v21802;

    // 0x1423d9f5e: mov rcx, rsi
    rcx = v21811;

    // 0x1423d9f65: mov r12, rsi
    r12 = v21811;

    // 0x1423d9f6f: or r14, r11
    r14 = v21728;

    // 0x1423d9f8b: or rax, r14
    rax = v21840;

    // 0x1423d9fa5: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v4176;

    // 0x1423d9fac: mov r14, rsi
    r14 = v21908;

    // 0x1423d9faf: xor r14, r11
    r14 = v21906;

    // 0x1423d9fb6: mov rcx, r14
    rcx = v21919;

    // 0x1423d9fbd: mov rax, r14
    rax = v21919;

    // 0x1423d9fda: mov r11, rsi
    r11 = v21908;

    // 0x1423d9fdd: xor r11, rdx
    r11 = v21967;

    // 0x1423d9fe4: mov rcx, r11
    rcx = v21978;

    // 0x1423d9feb: mov r14, r11
    r14 = v21978;

    // 0x1423da016: mov r14, rsi
    r14 = v21908;

    // 0x1423da019: xor r14, rdx
    r14 = v22034;

    // 0x1423da020: mov rcx, r14
    rcx = v22045;

    // 0x1423da027: mov r12, r14
    r12 = v22045;

    // 0x1423da02e: shr r12, cl
    r12 = v22060;

    // 0x1423da052: xor rsi, rdx
    rsi = v22101;

    // 0x1423da059: mov rcx, rsi
    rcx = v22110;

    // 0x1423da060: mov r12, rsi
    r12 = v22110;

    // 0x1423da06a: or r14, r11
    r14 = v22027;

    // 0x1423da086: or rax, r14
    rax = v22139;

    // 0x1423da096: sub rbx, rcx
    rbx = 0xffffffffffffffff;

    // 0x1423da099: mov rax, qword ptr [rbp - 0x360]
    rax = v6536;

    // 0x1423da0b6: mov rax, rsi
    rax = v22230;

    // 0x1423da0b9: xor rax, r12
    rax = v22232;

    // 0x1423da0c0: mov rcx, rax
    rcx = v22243;

    // 0x1423da0c7: mov r14, rax
    r14 = v22243;

    // 0x1423da0db: mov r11, rsi
    r11 = v22230;

    // 0x1423da0de: xor r11, rdi
    r11 = v22272;

    // 0x1423da0e5: mov rcx, r11
    rcx = v22283;

    // 0x1423da0ec: mov rdx, r11
    rdx = v22283;

    // 0x1423da0f3: shr rdx, cl
    rdx = v22298;

    // 0x1423da11e: mov r11, rsi
    r11 = v22230;

    // 0x1423da121: xor r11, rdi
    r11 = v22350;

    // 0x1423da128: mov rcx, r11
    rcx = v22361;

    // 0x1423da12f: mov r14, r11
    r14 = v22361;

    // 0x1423da150: or r12, rax
    r12 = v22343;

    // 0x1423da15d: xor rsi, rax
    rsi = v22424;

    // 0x1423da164: mov rcx, rsi
    rcx = v22433;

    // 0x1423da16b: mov rdi, rsi
    rdi = v22433;

    // 0x1423da192: or rax, r12
    rax = v22417;

    // 0x1423da1c5: mov rsi, r11
    rsi = v22548;

    // 0x1423da1c8: xor rsi, rdx
    rsi = v22550;

    // 0x1423da1cf: mov rcx, rsi
    rcx = v22561;

    // 0x1423da1d6: mov r12, rsi
    r12 = v22561;

    // 0x1423da1f4: mov rsi, r11
    rsi = v22548;

    // 0x1423da1f7: xor rsi, rdx
    rsi = v22609;

    // 0x1423da1fe: mov rcx, rsi
    rcx = v22620;

    // 0x1423da205: mov r10, rsi
    r10 = v22620;

    // 0x1423da230: mov rsi, r11
    rsi = v22548;

    // 0x1423da233: xor rsi, rdx
    rsi = v22676;

    // 0x1423da23a: mov rcx, rsi
    rcx = v22687;

    // 0x1423da241: mov rdi, rsi
    rdi = v22687;

    // 0x1423da26c: xor r11, rdx
    r11 = v22743;

    // 0x1423da273: mov rcx, r11
    rcx = v22752;

    // 0x1423da27a: mov rsi, r11
    rsi = v22752;

    // 0x1423da284: or r12, r14
    r12 = v22669;

    // 0x1423da2aa: or rcx, r12
    rcx = v22781;

    // 0x1423da2b8: mov r9d, edx
    r9 = 0x1;

    // 0x1423da2be: sub r8d, edx
    r8 = 0xffffffff;

    // 0x1423da2c1: mov rax, qword ptr [rbp - 0x348]
    rax = v7992;

    // 0x1423da2d4: mov rdx, rdi
    rdx = v22893;

    // 0x1423da2e1: xor rdx, rax
    rdx = v22897;

    // 0x1423da2e8: mov rcx, rdx
    rcx = v22906;

    // 0x1423da2ef: mov r11, rdx
    r11 = v22906;

    // 0x1423da303: mov r14, rdi
    r14 = v22893;

    // 0x1423da306: xor r14, rsi
    r14 = v22935;

    // 0x1423da30d: mov rcx, r14
    rcx = v22946;

    // 0x1423da314: mov r10, r14
    r10 = v22946;

    // 0x1423da328: imul r10, rsi
    r10 = 0x411ceac2901aea39;

    // 0x1423da32c: xor r11, r10
    r11 = 0x4d177b4a6951ff9e;

    // 0x1423da32f: mov rdx, rdi
    rdx = v22893;

    // 0x1423da332: movabs rax, 0x29b275775cd4ae39
    rax = 0x29b275775cd4ae39;

    // 0x1423da33c: xor rdx, rax
    rdx = v23006;

    // 0x1423da343: mov rcx, rdx
    rcx = v23015;

    // 0x1423da34a: mov r14, rdx
    r14 = v23015;

    // 0x1423da35e: xor rcx, r11
    rcx = 0x0;

    // 0x1423da368: xor r14, r10
    r14 = 0x4f13040491a2c3bf;

    // 0x1423da378: or rsi, rcx
    rsi = v23046;

    // 0x1423da37b: movabs rdx, 0x24592ac4db19a5cb
    rdx = 0x24592ac4db19a5cb;

    // 0x1423da385: xor rdi, rdx
    rdi = v23087;

    // 0x14049a70b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x14049a710;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t60;
    *(uint8_t*)0x7fff001fee4e = t61;
    *(uint8_t*)0x7fff001fee4d = t62;
    *(uint8_t*)0x7fff001fee4c = t63;
    *(uint8_t*)0x7fff001fee4b = t64;
    *(uint8_t*)0x7fff001fee4a = t65;
    *(uint8_t*)0x7fff001fee49 = t66;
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
    *(uint8_t*)0x7fff001fee77 = t67;
    *(uint8_t*)0x7fff001fee76 = t68;
    *(uint8_t*)0x7fff001fee75 = t69;
    *(uint8_t*)0x7fff001fee74 = t70;
    *(uint8_t*)0x7fff001fee73 = t71;
    *(uint8_t*)0x7fff001fee72 = t72;
    *(uint8_t*)0x7fff001fee71 = t73;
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
    *(uint8_t*)0x7fff001fee97 = t74;
    *(uint8_t*)0x7fff001fee96 = t75;
    *(uint8_t*)0x7fff001fee95 = t76;
    *(uint8_t*)0x7fff001fee94 = t77;
    *(uint8_t*)0x7fff001fee93 = t78;
    *(uint8_t*)0x7fff001fee92 = t79;
    *(uint8_t*)0x7fff001fee91 = t80;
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
    *(uint8_t*)0x7fff001feecf = t81;
    *(uint8_t*)0x7fff001feece = t82;
    *(uint8_t*)0x7fff001feecd = t83;
    *(uint8_t*)0x7fff001feecc = t84;
    *(uint8_t*)0x7fff001feecb = t85;
    *(uint8_t*)0x7fff001feeca = t86;
    *(uint8_t*)0x7fff001feec9 = t87;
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
    *(uint8_t*)0x7fff001fee27 = t88;
    *(uint8_t*)0x7fff001fee26 = t89;
    *(uint8_t*)0x7fff001fee25 = t90;
    *(uint8_t*)0x7fff001fee24 = t91;
    *(uint8_t*)0x7fff001fee23 = t92;
    *(uint8_t*)0x7fff001fee22 = t93;
    *(uint8_t*)0x7fff001fee21 = t94;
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
    *(uint8_t*)0x7fff001fef2f = t95;
    *(uint8_t*)0x7fff001fef2e = t96;
    *(uint8_t*)0x7fff001fef2d = t97;
    *(uint8_t*)0x7fff001fef2c = t98;
    *(uint8_t*)0x7fff001fef2b = t99;
    *(uint8_t*)0x7fff001fef2a = t100;
    *(uint8_t*)0x7fff001fef29 = t101;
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
    *(uint8_t*)0x7fff001fef3f = t102;
    *(uint8_t*)0x7fff001fef3e = t103;
    *(uint8_t*)0x7fff001fef3d = t104;
    *(uint8_t*)0x7fff001fef3c = t105;
    *(uint8_t*)0x7fff001fef3b = t106;
    *(uint8_t*)0x7fff001fef3a = t107;
    *(uint8_t*)0x7fff001fef39 = t108;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t109;
    *(uint8_t*)0x7fff001fef46 = t110;
    *(uint8_t*)0x7fff001fef45 = t111;
    *(uint8_t*)0x7fff001fef44 = t112;
    *(uint8_t*)0x7fff001fef43 = t113;
    *(uint8_t*)0x7fff001fef42 = t114;
    *(uint8_t*)0x7fff001fef41 = t115;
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
    *(uint8_t*)0x7fff001fef67 = t116;
    *(uint8_t*)0x7fff001fef66 = t117;
    *(uint8_t*)0x7fff001fef65 = t118;
    *(uint8_t*)0x7fff001fef64 = t119;
    *(uint8_t*)0x7fff001fef63 = t120;
    *(uint8_t*)0x7fff001fef62 = t121;
    *(uint8_t*)0x7fff001fef61 = t122;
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
    *(uint8_t*)0x7fff001fef97 = t123;
    *(uint8_t*)0x7fff001fef96 = t124;
    *(uint8_t*)0x7fff001fef95 = t125;
    *(uint8_t*)0x7fff001fef94 = t126;
    *(uint8_t*)0x7fff001fef93 = t127;
    *(uint8_t*)0x7fff001fef92 = t128;
    *(uint8_t*)0x7fff001fef91 = t129;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t130;
    *(uint8_t*)0x7fff001fef9e = t131;
    *(uint8_t*)0x7fff001fef9d = t132;
    *(uint8_t*)0x7fff001fef9c = t133;
    *(uint8_t*)0x7fff001fef9b = t134;
    *(uint8_t*)0x7fff001fef9a = t135;
    *(uint8_t*)0x7fff001fef99 = t136;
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
    *(uint8_t*)0x7fff001fefb7 = t137;
    *(uint8_t*)0x7fff001fefb6 = t138;
    *(uint8_t*)0x7fff001fefb5 = t139;
    *(uint8_t*)0x7fff001fefb4 = t140;
    *(uint8_t*)0x7fff001fefb3 = t141;
    *(uint8_t*)0x7fff001fefb2 = t142;
    *(uint8_t*)0x7fff001fefb1 = t143;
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

    // 0x14049a71a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142791550: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe0;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x14;
    *(uint8_t*)0x7fff001fee44 = 0xb3;
    *(uint8_t*)0x7fff001fee43 = 0xec;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0xa;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142791561: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x53;
    *(uint8_t*)0x7fff001fefde = 0x97;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0x4d;
    *(uint8_t*)0x7fff001fefdb = 0x35;
    *(uint8_t*)0x7fff001fefda = 0x18;
    *(uint8_t*)0x7fff001fefd9 = 0x57;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423d6315: push rbp
    *(uint8_t*)0x7fff001fee37 = t116;
    *(uint8_t*)0x7fff001fee36 = t117;
    *(uint8_t*)0x7fff001fee35 = t118;
    *(uint8_t*)0x7fff001fee34 = t119;
    *(uint8_t*)0x7fff001fee33 = t120;
    *(uint8_t*)0x7fff001fee32 = t121;
    *(uint8_t*)0x7fff001fee31 = t122;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423d6324: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v2792;

    // 0x1423d6330: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t144;
    *(uint8_t*)0x7fff001fec36 = t145;
    *(uint8_t*)0x7fff001fec35 = t146;
    *(uint8_t*)0x7fff001fec34 = t147;
    *(uint8_t*)0x7fff001fec33 = t148;
    *(uint8_t*)0x7fff001fec32 = t149;
    *(uint8_t*)0x7fff001fec31 = t150;
    *(uint64_t*)0x7fff001fec30 = v2805;

    // 0x1423d633c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t151;
    *(uint8_t*)0x7fff001fed0e = t152;
    *(uint8_t*)0x7fff001fed0d = t153;
    *(uint8_t*)0x7fff001fed0c = t154;
    *(uint8_t*)0x7fff001fed0b = t155;
    *(uint8_t*)0x7fff001fed0a = t156;
    *(uint8_t*)0x7fff001fed09 = t157;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x1423d6373: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a417df16bd341a5;

    // 0x1423d6376: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423d6386: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a417df16bd341a6;

    // 0x1423d63dd: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t158;
    *(uint8_t*)0x7fff001fed56 = t159;
    *(uint8_t*)0x7fff001fed55 = t160;
    *(uint8_t*)0x7fff001fed54 = t161;
    *(uint8_t*)0x7fff001fed53 = t162;
    *(uint8_t*)0x7fff001fed52 = t163;
    *(uint8_t*)0x7fff001fed51 = t164;
    *(uint64_t*)0x7fff001fed50 = v2952;

    // 0x1423d63ee: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x7f;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x1f;
    *(uint8_t*)0x7fff001febe9 = 0xee;
    *(uint64_t*)0x7fff001febe8 = v2673;

    // 0x1423d63fd: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = t165;
    *(uint8_t*)0x7fff001feb36 = t166;
    *(uint8_t*)0x7fff001feb35 = t167;
    *(uint8_t*)0x7fff001feb34 = t168;
    *(uint8_t*)0x7fff001feb33 = t169;
    *(uint8_t*)0x7fff001feb32 = t170;
    *(uint8_t*)0x7fff001feb31 = t171;
    *(uint64_t*)0x7fff001feb30 = v2980;

    // 0x1423d6409: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2999;

    // 0x1423d6425: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint8_t*)0x7fff001febe3 = 0x40;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x3d;
    *(uint64_t*)0x7fff001febe0 = v3016;

    // 0x1423d6434: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t172;
    *(uint8_t*)0x7fff001fed16 = t173;
    *(uint8_t*)0x7fff001fed15 = t174;
    *(uint8_t*)0x7fff001fed14 = t175;
    *(uint8_t*)0x7fff001fed13 = t176;
    *(uint8_t*)0x7fff001fed12 = t177;
    *(uint8_t*)0x7fff001fed11 = t178;
    *(uint64_t*)0x7fff001fed10 = v3029;

    // 0x1423d6443: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3042;

    // 0x1423d6452: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t179;
    *(uint8_t*)0x7fff001fed7e = t180;
    *(uint8_t*)0x7fff001fed7d = t181;
    *(uint8_t*)0x7fff001fed7c = t182;
    *(uint8_t*)0x7fff001fed7b = t183;
    *(uint8_t*)0x7fff001fed7a = t184;
    *(uint8_t*)0x7fff001fed79 = t185;
    *(uint64_t*)0x7fff001fed78 = v3055;

    // 0x1423d6461: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v3068;

    // 0x1423d6470: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3081;

    // 0x1423d647f: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3094;

    // 0x1423d648e: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3107;

    // 0x1423d649d: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = t186;
    *(uint8_t*)0x7fff001feabe = t187;
    *(uint8_t*)0x7fff001feabd = t188;
    *(uint8_t*)0x7fff001feabc = t189;
    *(uint8_t*)0x7fff001feabb = t190;
    *(uint8_t*)0x7fff001feaba = t191;
    *(uint8_t*)0x7fff001feab9 = t192;
    *(uint64_t*)0x7fff001feab8 = v3120;

    // 0x1423d64ac: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3133;

    // 0x1423d64bb: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3146;

    // 0x1423d64ca: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3159;

    // 0x1423d64d6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3172;

    // 0x1423d64e4: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint128_t*)0x7fff001febc0 = 0x0;

    // 0x1423d6532: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2915;

    // 0x1423d653d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1423d6575: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v3375;

    // 0x1423d6583: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3395;

    // 0x1423d65a2: mov qword ptr [rbp - 0x1e0], rdi
    *(uint64_t*)0x7fff001fec50 = v3442;

    // 0x1423d65b8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x1423d65c1: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v3496;

    // 0x1423d65db: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3539;

    // 0x1423d660d: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v3598;

    // 0x1423d66a9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3778;

    // 0x1423d66b7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t193;
    *(uint8_t*)0x7fff001fed3e = t194;
    *(uint8_t*)0x7fff001fed3d = t195;
    *(uint8_t*)0x7fff001fed3c = t196;
    *(uint8_t*)0x7fff001fed3b = t197;
    *(uint8_t*)0x7fff001fed3a = t198;
    *(uint8_t*)0x7fff001fed39 = t199;
    *(uint64_t*)0x7fff001fed38 = v3798;

    // 0x1423d66cb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x63;
    *(uint8_t*)0x7fff001fed46 = 0x2a;
    *(uint8_t*)0x7fff001fed45 = 0x74;
    *(uint8_t*)0x7fff001fed44 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v3819;

    // 0x1423d66d9: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3840;

    // 0x1423d66eb: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v3862;

    // 0x1423d6705: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d670f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3906;

    // 0x1423d671d: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v3648;

    // 0x1423d6746: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001febc3 = 0x73;
    *(uint8_t*)0x7fff001febc2 = 0x9d;
    *(uint8_t*)0x7fff001febc1 = 0x3c;
    *(uint32_t*)0x7fff001febc0 = 0x739d3c8b;

    // 0x1423d6753: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x16;
    *(uint8_t*)0x7fff001fed5e = 0xde;
    *(uint8_t*)0x7fff001fed5d = 0x8b;
    *(uint8_t*)0x7fff001fed5c = 0xb8;
    *(uint64_t*)0x7fff001fed58 = v3880;

    // 0x1423d6766: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d677d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4031;

    // 0x1423d67d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d67da: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4132;

    // 0x1423d67e8: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4149;

    // 0x1423d67f9: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v4176;

    // 0x1423d680b: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v4198;

    // 0x1423d6826: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4234;

    // 0x1423d6888: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x1423d6898: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4407;

    // 0x1423d689f: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d68a5: cmp r9b, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d68ae: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4457;

    // 0x1423d68ff: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4297;

    // 0x1423d690b: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4590;

    // 0x1423d6912: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d6918: cmp r9b, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d691b: mov dword ptr [rbp - 0x68], r9d
    *(uint32_t*)0x7fff001fedc8 = 0x35185710;

    // 0x1423d6924: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4647;

    // 0x1423d697c: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1423d6990: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1423d69a0: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4804;

    // 0x1423d69a7: cmp dil, al
    *(bytes<0>*)<sym> = 0x15;

    // 0x1423d69ad: cmp r9b, cl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1423d69b6: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v4854;

    // 0x1423d69e0: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4029;

    // 0x1423d6a09: mov dword ptr [rbp - 0x228], esi
    *(uint8_t*)0x7fff001fec0b = 0xa8;
    *(uint8_t*)0x7fff001fec0a = 0xb5;
    *(uint8_t*)0x7fff001fec09 = 0x3c;
    *(uint8_t*)0x7fff001fec08 = 0xb;
    *(uint32_t*)0x7fff001fec08 = 0xa8b53c0b;

    // 0x1423d6a18: cmp sil, cl
    *(bytes<0>*)<sym> = 0xb;

    // 0x1423d6a20: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v5006;

    // 0x1423d6aae: cmp r10, rax
    *(bytes<0>*)<sym> = 0xea9536bab0c1ecf5;

    // 0x1423d6ab7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5176;

    // 0x1423d6acb: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v5099;

    // 0x1423d6af4: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5253;

    // 0x1423d6afe: mov qword ptr [rbp - 0x198], r11
    *(uint64_t*)0x7fff001fec98 = v5137;

    // 0x1423d6b11: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x764826c70ef39127;

    // 0x1423d6b1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5306;

    // 0x1423d6b5a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9ff3faadc024163d;

    // 0x1423d6b65: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5391;

    // 0x1423d6b72: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5411;

    // 0x1423d6ba2: cmp al, cl
    *(bytes<0>*)<sym> = 0xd;

    // 0x1423d6bac: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x3;

    // 0x1423d6bd5: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4687;

    // 0x1423d6bf6: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v5630;

    // 0x1423d6c05: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v5655;

    // 0x1423d6c16: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5677;

    // 0x1423d6c24: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d6c2c: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1423d6c88: mov dword ptr [rbp - 0x230], edx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0xd;
    *(uint32_t*)0x7fff001fec00 = 0xd;

    // 0x1423d6c8e: cmp dl, bl
    *(bytes<0>*)<sym> = 0xd;

    // 0x1423d6c94: cmp r10b, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x1423d6c9e: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0xfd;
    *(uint32_t*)0x7fff001fec04 = 0xfd;

    // 0x1423d6ce1: mov dword ptr [rbp - 0x224], edx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x73;
    *(uint8_t*)0x7fff001fec0c = 0x1d;
    *(uint32_t*)0x7fff001fec0c = 0x731d;

    // 0x1423d6cef: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1d;

    // 0x1423d6cf7: mov dword ptr [rbp - 0x220], eax
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x9c;
    *(uint32_t*)0x7fff001fec10 = 0x9c;

    // 0x1423d6d32: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v6142;

    // 0x1423d6d39: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d6d43: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d6d4f: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6194;

    // 0x1423d6db2: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1423d6db8: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x73;
    *(uint8_t*)0x7fff001fec20 = 0x1d;
    *(uint32_t*)0x7fff001fec20 = 0x731d;

    // 0x1423d6dc1: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1423d6dd4: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d6ddc: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6389;

    // 0x1423d6e26: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6484;

    // 0x1423d6e2d: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d6e35: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d6e3e: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v6536;

    // 0x1423d6eb9: mov qword ptr [rbp - 0x1c0], r15
    *(uint64_t*)0x7fff001fec70 = v6689;

    // 0x1423d6ecd: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6718;

    // 0x1423d6ed4: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d6ed8: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d6ee4: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v6770;

    // 0x1423d6f69: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd7b57c8a1e08afbb;

    // 0x1423d6f6f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6934;

    // 0x1423d6fa2: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v6895;

    // 0x1423d6fb8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb84b18f6c70cf9df;

    // 0x1423d6fbe: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7033;

    // 0x1423d7000: cmp r9, rax
    *(bytes<0>*)<sym> = 0x35cd31c42ad5a9a7;

    // 0x1423d7006: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7121;

    // 0x1423d7033: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1423d7057: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v7268;

    // 0x1423d706e: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1423d7074: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d707c: cmp dil, sil
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d7090: mov dword ptr [rbp - 0x234], eax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1423d70c2: mov dword ptr [rbp - 0x240], edx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1423d70c8: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d70ce: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d70e7: mov dword ptr [rbp - 0x23c], eax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1423d7122: mov dword ptr [rbp - 0x218], edx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x73;
    *(uint8_t*)0x7fff001fec19 = 0x9d;
    *(uint8_t*)0x7fff001fec18 = 0x1c;
    *(uint32_t*)0x7fff001fec18 = 0x739d1c;

    // 0x1423d7131: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1423d7141: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0xe9;
    *(uint32_t*)0x7fff001fec1c = 0xe9;

    // 0x1423d71a8: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7783;

    // 0x1423d71af: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d71b5: cmp r14b, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d71ce: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v7844;

    // 0x1423d7211: mov qword ptr [rbp - 0x350], rdi
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v7935;

    // 0x1423d721f: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d7235: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v7992;

    // 0x1423d7271: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8078;

    // 0x1423d7278: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d727e: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d7294: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v8137;

    // 0x1423d72e8: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v8259;

    // 0x1423d72ef: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d72f5: cmp r14b, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1423d730b: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v8318;

    // 0x1423d7384: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf27b4e237006b9ed;

    // 0x1423d73ba: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xc9;
    *(uint8_t*)0x7fff001fece6 = 0xa0;
    *(uint8_t*)0x7fff001fece5 = 0x95;
    *(uint8_t*)0x7fff001fece4 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v8434;

    // 0x1423d73cd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2645ed3b6205c155;

    // 0x1423d740f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc8791912254c95ae;

    // 0x1423d7426: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8473;

    // 0x1423d7430: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8563;

    // 0x1423d7437: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8635;

    // 0x1423d745f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8719;

    // 0x1423d74f6: mov byte ptr [rbp - 0x50], cl
    *(uint8_t*)0x7fff001fede0 = 0x1;

    // 0x1423d7543: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8973;

    // 0x1423d7555: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8995;

    // 0x1423d75e9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d75f0: mov dword ptr [rbp - 0x1b8], r11d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x1423d7607: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v9096;

    // 0x1423d7630: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x29;
    *(uint8_t*)0x7fff001feb86 = 0x84;
    *(uint8_t*)0x7fff001feb85 = 0x9c;
    *(uint8_t*)0x7fff001feb84 = 0x12;
    *(uint8_t*)0x7fff001feb83 = 0xd9;
    *(uint8_t*)0x7fff001feb82 = 0x51;
    *(uint8_t*)0x7fff001feb81 = 0xa4;
    *(uint64_t*)0x7fff001feb80 = v9156;

    // 0x1423d7646: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d764f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9285;

    // 0x1423d768e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d7694: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x1423d76b1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9411;

    // 0x1423d777d: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v9636;

    // 0x1423d779d: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1423d77cf: mov qword ptr [rbp - 0x2a8], r12
    *(uint8_t*)0x7fff001feb8f = 0x4a;
    *(uint8_t*)0x7fff001feb8e = 0xac;
    *(uint8_t*)0x7fff001feb8d = 0x80;
    *(uint8_t*)0x7fff001feb8c = 0xbd;
    *(uint8_t*)0x7fff001feb8b = 0x2f;
    *(uint8_t*)0x7fff001feb8a = 0xef;
    *(uint8_t*)0x7fff001feb89 = 0xb0;
    *(uint64_t*)0x7fff001feb88 = v9583;

    // 0x1423d77eb: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1423d77fc: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v9801;

    // 0x1423d7813: mov qword ptr [rbp - 0x2a0], r9
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9524;

    // 0x1423d784a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb3c59203493c40eb;

    // 0x1423d7850: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1423d7859: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9920;

    // 0x1423d787e: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v9960;

    // 0x1423d78b4: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001febd8 = v10003;

    // 0x1423d7909: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1423d791a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10135;

    // 0x1423d7997: mov edx, esi
    *(bytes<0>*)<sym> = t200;

    // 0x1423d7999: and edx, r11d
    *(bytes<0>*)<sym> = t201;

    // 0x1423d799c: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t200;

    // 0x1423d79a0: and ecx, r11d
    *(bytes<0>*)<sym> = t202;

    // 0x1423d79a3: lea r10d, [r9 + rsi]
    *(bytes<0>*)<sym> = t200;

    // 0x1423d79a7: add r10d, 0x1020
    *(bytes<0>*)<sym> = t203;

    // 0x1423d79ae: and r10d, r11d
    *(bytes<0>*)<sym> = t204;

    // 0x1423d79b4: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v10272;

    // 0x1423d79c6: mov ebx, eax
    *(bytes<0>*)<sym> = t205;

    // 0x1423d79c8: and ebx, r11d
    *(bytes<0>*)<sym> = t206;

    // 0x1423d79cd: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d79d6: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t205;

    // 0x1423d79da: and edx, r11d
    *(bytes<0>*)<sym> = t207;

    // 0x1423d79dd: cmp r10d, ecx
    *(bytes<0>*)<sym> = t208;

    // 0x1423d79e0: adc eax, r8d
    *(bytes<0>*)<sym> = t209;

    // 0x1423d79e3: and r11d, eax
    *(bytes<0>*)<sym> = t210;

    // 0x1423d79f5: cmp r11d, edx
    *(bytes<0>*)<sym> = t211;

    // 0x1423d79f8: adc esi, r9d
    *(bytes<0>*)<sym> = t212;

    // 0x1423d79fd: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d7a04: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423d7a35: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = t213;
    *(uint8_t*)0x7fff001feb9e = t214;
    *(uint8_t*)0x7fff001feb9d = t215;
    *(uint8_t*)0x7fff001feb9c = t216;
    *(uint8_t*)0x7fff001feb9b = t217;
    *(uint8_t*)0x7fff001feb9a = t218;
    *(uint8_t*)0x7fff001feb99 = t219;
    *(uint64_t*)0x7fff001feb98 = v10537;

    // 0x1423d7a43: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = t220;
    *(uint8_t*)0x7fff001feba6 = t221;
    *(uint8_t*)0x7fff001feba5 = t222;
    *(uint8_t*)0x7fff001feba4 = t223;
    *(uint8_t*)0x7fff001feba3 = t224;
    *(uint8_t*)0x7fff001feba2 = t225;
    *(uint8_t*)0x7fff001feba1 = t226;
    *(uint64_t*)0x7fff001feba0 = v10567;

    // 0x1423d7afb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x1b;
    *(uint8_t*)0x7fff001fed19 = 0x8;
    *(uint64_t*)0x7fff001fed18 = v10749;

    // 0x1423d7c53: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0xc;
    *(uint8_t*)0x7fff001febb6 = 0x43;
    *(uint8_t*)0x7fff001febb5 = 0x68;
    *(uint8_t*)0x7fff001febb4 = 0xaf;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0xf;
    *(uint64_t*)0x7fff001febb0 = v11162;

    // 0x1423d7c96: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0x1a;
    *(uint8_t*)0x7fff001febae = 0x9d;
    *(uint8_t*)0x7fff001febad = 0x7c;
    *(uint8_t*)0x7fff001febac = 0x3e;
    *(uint8_t*)0x7fff001febab = 0x49;
    *(uint8_t*)0x7fff001febaa = 0x7a;
    *(uint8_t*)0x7fff001feba9 = 0xc4;
    *(uint64_t*)0x7fff001feba8 = v11242;

    // 0x1423d7ca8: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t227;
    *(uint8_t*)0x7fff001fedde = t228;
    *(uint8_t*)0x7fff001feddd = t229;
    *(uint8_t*)0x7fff001feddc = t230;
    *(uint8_t*)0x7fff001feddb = t231;
    *(uint8_t*)0x7fff001fedda = t232;
    *(uint8_t*)0x7fff001fedd9 = t233;
    *(uint64_t*)0x7fff001fedd8 = v11262;

    // 0x1423d7cb0: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11277;

    // 0x1423d7cb7: add qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0xda;
    *(uint8_t*)0x7fff001fec2e = 0x8b;
    *(uint8_t*)0x7fff001fec2d = 0x32;
    *(uint8_t*)0x7fff001fec2c = 0x91;
    *(uint8_t*)0x7fff001fec2b = 0xe8;
    *(uint8_t*)0x7fff001fec2a = 0xaf;
    *(uint8_t*)0x7fff001fec29 = 0xc3;
    *(uint64_t*)0x7fff001fec28 = 0xda8b3291e8afc370;

    // 0x1423d7d05: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x51;
    *(uint8_t*)0x7fff001febbe = 0x69;
    *(uint8_t*)0x7fff001febbd = 0x87;
    *(uint8_t*)0x7fff001febbc = 0x37;
    *(uint8_t*)0x7fff001febbb = 0x4d;
    *(uint8_t*)0x7fff001febba = 0x6;
    *(uint8_t*)0x7fff001febb9 = 0x34;
    *(uint64_t*)0x7fff001febb8 = v11387;

    // 0x1423d7d19: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11409;

    // 0x1423d7d56: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xf9;
    *(uint8_t*)0x7fff001fed56 = 0xba;
    *(uint8_t*)0x7fff001fed55 = 0x1d;
    *(uint8_t*)0x7fff001fed54 = 0xdd;
    *(uint8_t*)0x7fff001fed53 = 0xfc;
    *(uint8_t*)0x7fff001fed52 = 0x7e;
    *(uint8_t*)0x7fff001fed51 = 0xb9;
    *(uint64_t*)0x7fff001fed50 = v11083;

    // 0x1423d7d60: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0xf8;
    *(uint8_t*)0x7fff001fec9e = 0xdf;
    *(uint8_t*)0x7fff001fec9d = 0xce;
    *(uint8_t*)0x7fff001fec9c = 0x7;
    *(uint8_t*)0x7fff001fec9b = 0xfc;
    *(uint8_t*)0x7fff001fec9a = 0x1;
    *(uint8_t*)0x7fff001fec99 = 0x62;
    *(uint64_t*)0x7fff001fec98 = v11507;

    // 0x1423d7d7b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11540;

    // 0x1423d7e25: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11718;

    // 0x1423d7e3d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xeb677867dc37f2b7;

    // 0x1423d7e47: mov dword ptr [rbp - 0x4c], r8d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1423d7e86: cmp r10, rax
    *(bytes<0>*)<sym> = 0x724b4405bb467b02;

    // 0x1423d7e8f: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1423d7edc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x99698dd318836b3e;

    // 0x1423d7ee2: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1423d8021: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x4e;
    *(uint8_t*)0x7fff001fecce = 0x5f;
    *(uint8_t*)0x7fff001feccd = 0x54;
    *(uint8_t*)0x7fff001feccc = 0xd2;
    *(uint8_t*)0x7fff001feccb = 0x29;
    *(uint8_t*)0x7fff001fecca = 0x19;
    *(uint8_t*)0x7fff001fecc9 = 0x10;
    *(uint64_t*)0x7fff001fecc8 = v12322;

    // 0x1423d8078: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x2d;
    *(uint8_t*)0x7fff001fedd6 = 0x78;
    *(uint8_t*)0x7fff001fedd5 = 0x14;
    *(uint8_t*)0x7fff001fedd4 = 0x40;
    *(uint8_t*)0x7fff001fedd3 = 0x22;
    *(uint8_t*)0x7fff001fedd2 = 0x1a;
    *(uint8_t*)0x7fff001fedd1 = 0x91;
    *(uint64_t*)0x7fff001fedd0 = v12458;

    // 0x1423d809c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12496;

    // 0x1423d80a0: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12195;

    // 0x1423d80e4: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12456;

    // 0x1423d80ef: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t234;
    *(uint8_t*)0x7fff001fec36 = t235;
    *(uint8_t*)0x7fff001fec35 = t236;
    *(uint8_t*)0x7fff001fec34 = t237;
    *(uint8_t*)0x7fff001fec33 = t238;
    *(uint8_t*)0x7fff001fec32 = t239;
    *(uint8_t*)0x7fff001fec31 = t240;
    *(uint64_t*)0x7fff001fec30 = v12617;

    // 0x1423d8127: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12667;

    // 0x1423d8156: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12320;

    // 0x1423d81d1: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t241;
    *(uint8_t*)0x7fff001fed0e = t242;
    *(uint8_t*)0x7fff001fed0d = t243;
    *(uint8_t*)0x7fff001fed0c = t244;
    *(uint8_t*)0x7fff001fed0b = t245;
    *(uint8_t*)0x7fff001fed0a = t246;
    *(uint8_t*)0x7fff001fed09 = t247;
    *(uint64_t*)0x7fff001fed08 = v12850;

    // 0x1423d81fb: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t248;
    *(uint8_t*)0x7fff001fed16 = t249;
    *(uint8_t*)0x7fff001fed15 = t250;
    *(uint8_t*)0x7fff001fed14 = t251;
    *(uint8_t*)0x7fff001fed13 = t252;
    *(uint8_t*)0x7fff001fed12 = t253;
    *(uint8_t*)0x7fff001fed11 = t254;
    *(uint64_t*)0x7fff001fed10 = v12881;

    // 0x1423d825c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13014;

    // 0x1423d827b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t255;
    *(uint8_t*)0x7fff001fed6e = t256;
    *(uint8_t*)0x7fff001fed6d = t257;
    *(uint8_t*)0x7fff001fed6c = t258;
    *(uint8_t*)0x7fff001fed6b = t259;
    *(uint8_t*)0x7fff001fed6a = t260;
    *(uint8_t*)0x7fff001fed69 = t261;
    *(uint64_t*)0x7fff001fed68 = v13037;

    // 0x1423d82ba: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13090;

    // 0x1423d82e1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13121;

    // 0x1423d83de: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t262;
    *(uint8_t*)0x7fff001fed7e = t263;
    *(uint8_t*)0x7fff001fed7d = t264;
    *(uint8_t*)0x7fff001fed7c = t265;
    *(uint8_t*)0x7fff001fed7b = t266;
    *(uint8_t*)0x7fff001fed7a = t267;
    *(uint8_t*)0x7fff001fed79 = t268;
    *(uint64_t*)0x7fff001fed78 = v13412;

    // 0x1423d8a46: mov qword ptr [r10 + rcx], r9
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x40;
    *(uint8_t*)0x7fff001febda = 0x1b;
    *(uint8_t*)0x7fff001febd9 = 0x8;
    *(uint64_t*)0x7fff001febd8 = v15340;

    // 0x1423d8f2a: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16855;

    // 0x1423d8f31: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15046;

    // 0x1423d8f42: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xfe;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16893;

    // 0x1423d8f4c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v16906;

    // 0x1423d9558: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x1423d9775: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v19374;

    // 0x1423d9886: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v19709;

    // 0x1423d9898: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19737;

    // 0x1423d9aa9: mov dword ptr [rbp - 0x1b0], r9d
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint32_t*)0x7fff001fec80 = 0xffffffff;

    // 0x1423d9bbd: mov dword ptr [rbp - 0x1d0], r9d
    *(uint8_t*)0x7fff001fec63 = 0xff;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xff;
    *(uint32_t*)0x7fff001fec60 = 0xffffffff;

    // 0x1423d9bea: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint32_t*)0x7fff001fec68 = 0xffffffff;

    // 0x1423d9bf3: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v18845;

    // 0x1423d9c06: cmp qword ptr [rbp - 0x138], rcx
    *(bytes<0>*)<sym> = 0x100000000;

    // 0x1423d9c10: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v20808;

    // 0x1423d9c1e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x100000000;

    // 0x1423d9c29: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v20840;

    // 0x1423d9c34: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v20853;

    // 0x1423d9c4b: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint64_t*)0x7fff001fec88 = v20870;

    // 0x1423d9c5e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v20906;

    // 0x1423d9caa: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20993;

    // 0x1423d9d70: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v21230;

    // 0x1423da2a1: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint64_t*)0x7fff001fec38 = v22815;
```
