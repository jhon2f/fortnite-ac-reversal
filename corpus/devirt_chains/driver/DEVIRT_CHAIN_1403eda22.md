# Devirtualized pseudocode — chain driver_1403eda22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eda22` |
| seed | `0xcc229e0bf2a6dde6` |
| insns_emulated | `4000` |
| expected_insns | `727` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d428c1480a235ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 699 |
| raw mem_writes | 7346 |
| stmts after lifting | 8045 |
| constant-only writes before fold | 7482 |
| constant-only writes after fold  | 7482 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 6911 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x7d428c1480a21cd4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d428c1480a235ec
```

## CSE common sub-expressions

```
    t1 = (v4555 ^ v4551)
    t2 = (v4557 * v4551)
    t3 = (v4568 >> 0x3c)
    t4 = (v4577 >> 0x20)
    t5 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
    t6 = (v4586 ^ v4564)
    t7 = (v4601 * v4551)
    t8 = (v4614 ^ v4612)
    t9 = (v4616 * v4612)
   t10 = (v4627 >> 0x3c)
   t11 = (v4636 >> 0x20)
   t12 = (v4638 >> (zext<64>(extract<7:0>(v4629)) & 0x3f))
   t13 = (v4645 ^ v4623)
   t14 = (v4652 * v4612)
   t15 = (v4659 ^ v4608)
   t16 = (v4670 ^ v4663)
   t17 = (v4694 ^ v4692)
   t18 = (v4698 * v4692)
   t19 = (v4709 >> 0x3c)
   t20 = (v4718 >> 0x20)
   t21 = (v4720 >> (zext<64>(extract<7:0>(v4711)) & 0x3f))
   t22 = (v4727 ^ v4705)
   t23 = (v4734 * v4692)
   t24 = (v4741 ^ v4608)
   t25 = (v4752 ^ v4745)
   t26 = (v4808 | v4754)
   t27 = concat(extract<63:8>(v4754), ((v4815 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4754), 0x0)
   t29 = (v4828 ^ v4826)
   t30 = (v4830 * v4826)
   t31 = (v4841 >> 0x3c)
   t32 = (v4850 >> 0x20)
   t33 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t34 = (v4859 ^ v4837)
   t35 = (v4866 * v4826)
   t36 = (v4873 ^ v4608)
   t37 = (v4884 ^ v4877)
   t38 = concat(0x0, ((v4891 == 1) ? 0x1 : 0x0))
   t39 = (v4930 ^ v4928)
   t40 = (v4932 * v4928)
   t41 = (v4943 >> 0x3c)
   t42 = (v4952 >> 0x20)
   t43 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t44 = (v4961 ^ v4939)
   t45 = (v4968 * v4928)
   t46 = (v4975 ^ v4608)
   t47 = (v4593 + v4979)
   t48 = (v5007 + v4999)
   t49 = (v5045 ^ v5041)
   t50 = (v5047 * v5041)
   t51 = (v5058 >> 0x3c)
   t52 = (v5067 >> 0x20)
   t53 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t54 = (v5076 ^ v5054)
   t55 = (v5093 * v5041)
   t56 = (v5106 ^ v5104)
   t57 = (v5108 * v5104)
   t58 = (v5119 >> 0x3c)
   t59 = (v5128 >> 0x20)
   t60 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t61 = (v5137 ^ v5115)
   t62 = (v5144 * v5104)
   t63 = (v5151 ^ v5100)
   t64 = (v5164 ^ v5162)
   t65 = (v5166 * v5162)
   t66 = (v5177 >> 0x3c)
   t67 = (v5186 >> 0x20)
   t68 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t69 = (v5202 ^ v5155)
   t70 = (v5195 ^ v5173)
   t71 = (v5211 * v5162)
   t72 = (v5218 ^ v5100)
   t73 = (v5229 ^ v5222)
   t74 = (v5231 | v5204)
   t75 = concat(extract<63:8>(v5287), ((v5292 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v5287), 0x0)
   t77 = (v5305 ^ v5303)
   t78 = (v5307 * v5303)
   t79 = (v5318 >> 0x3c)
   t80 = (v5327 >> 0x20)
   t81 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t82 = (v5336 ^ v5314)
   t83 = (v5343 * v5303)
   t84 = (v5350 ^ v5100)
   t85 = concat(0x0, ((v5376 == 1) ? 0x1 : 0x0))
   t86 = (v5043 ^ v5397)
   t87 = (v5399 * v5397)
   t88 = (v5410 >> 0x3c)
   t89 = (v5419 >> 0x20)
   t90 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t91 = (v5428 ^ v5406)
   t92 = (v5444 * v5397)
   t93 = (v5451 ^ v5100)
   t94 = (v4593 + v5455)
   t95 = (v5494 + v5486)
   t96 = (v5609 - v3507)
   t97 = (v5783 | v4754)
   t98 = (v5785 | v4672)
   t99 = concat(extract<63:8>(v5814), ((v5848 == 0) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v5814), (((v5848 == 0) ? 0x1 : 0x0) | 0x1))
  t101 = concat(extract<63:8>(v5814), ((((v5848 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd))
  t102 = zext<?>(v5904)
  t103 = (v5907 * v5824)
  t104 = (v6102 + v5455)
  t105 = (v6140 + v6132)
  t106 = (v6191 + v4979)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v3468)
  t192 = extract<55:48>(v3468)
  t193 = extract<47:40>(v3468)
  t194 = extract<39:32>(v3468)
  t195 = extract<31:24>(v3468)
  t196 = extract<23:16>(v3468)
  t197 = extract<15:8>(v3468)
  t198 = extract<63:56>(v3494)
  t199 = extract<55:48>(v3494)
  t200 = extract<47:40>(v3494)
  t201 = extract<39:32>(v3494)
  t202 = extract<31:24>(v3494)
  t203 = extract<23:16>(v3494)
  t204 = extract<15:8>(v3494)
  t205 = extract<63:56>(v3507)
  t206 = extract<55:48>(v3507)
  t207 = extract<47:40>(v3507)
  t208 = extract<39:32>(v3507)
  t209 = extract<31:24>(v3507)
  t210 = extract<23:16>(v3507)
  t211 = extract<15:8>(v3507)
  t212 = extract<63:56>(v4672)
  t213 = extract<55:48>(v4672)
  t214 = extract<47:40>(v4672)
  t215 = extract<39:32>(v4672)
  t216 = extract<31:24>(v4672)
  t217 = extract<23:16>(v4672)
  t218 = extract<15:8>(v4672)
  t219 = extract<63:56>(v4754)
  t220 = extract<55:48>(v4754)
  t221 = extract<47:40>(v4754)
  t222 = extract<39:32>(v4754)
  t223 = extract<31:24>(v4754)
  t224 = extract<23:16>(v4754)
  t225 = extract<15:8>(v4754)
  t226 = extract<63:56>(v4886)
  t227 = extract<55:48>(v4886)
  t228 = extract<47:40>(v4886)
  t229 = extract<39:32>(v4886)
  t230 = extract<31:24>(v4886)
  t231 = extract<23:16>(v4886)
  t232 = extract<15:8>(v4886)
  t233 = extract<63:56>(v4979)
  t234 = extract<55:48>(v4979)
  t235 = extract<47:40>(v4979)
  t236 = extract<39:32>(v4979)
  t237 = extract<31:24>(v4979)
  t238 = extract<23:16>(v4979)
  t239 = extract<15:8>(v4979)
  t240 = (v5354 - v5361)
  t241 = extract<63:56>(v5814)
  t242 = extract<55:48>(v5814)
  t243 = extract<47:40>(v5814)
  t244 = extract<39:32>(v5814)
  t245 = extract<31:24>(v5814)
  t246 = extract<23:16>(v5814)
  t247 = extract<15:8>(v5814)
  t248 = ((((v5848 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd)
  t249 = zext<?>(v5903)
  t250 = extract<63:56>(v5918)
  t251 = extract<55:48>(v5918)
  t252 = extract<47:40>(v5918)
  t253 = extract<39:32>(v5918)
  t254 = extract<31:24>(v5918)
  t255 = extract<23:16>(v5918)
  t256 = extract<15:8>(v5918)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419b1a56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bfd590: mov rbp, rsp
    rbp = v2770;

    // 0x141bfd59a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bfd5a6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141bfd5fc: imul r8, rax
    r8 = v2880;

    // 0x141bfd64f: add rsi, r8
    rsi = v2888;

    // 0x141bfd666: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bfd673: mov r9, rcx
    r9 = v3013;

    // 0x141bfd679: mov r13, rcx
    r13 = v3013;

    // 0x141bfd68a: mov r14, r15
    r14 = v3042;

    // 0x141bfd698: add r14, rbx
    r14 = v3055;

    // 0x141bfd6a6: mov rdi, r12
    rdi = v3078;

    // 0x141bfd6ad: add rdi, r14
    rdi = v3059;

    // 0x141bfd6cd: add rax, rax
    rax = v3117;

    // 0x141bfd6da: add rdi, r10
    rdi = v3132;

    // 0x141bfd6dd: mov r10, rdi
    r10 = v3134;

    // 0x141bfd6e0: sub rdi, rax
    rdi = v3134;

    // 0x141bfd6f8: mov rax, rcx
    rax = v3013;

    // 0x141bfd72e: mov r12, r8
    r12 = v3108;

    // 0x141bfd78e: mov r14, qword ptr [rbp - 0x50]
    r14 = v2805;

    // 0x141bfd7ac: mov r13, qword ptr [rbp - 0x20]
    r13 = v2923;

    // 0x141bfd7b4: add rdi, r12
    rdi = v3392;

    // 0x141bfd7b7: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x141bfd7bb: mov r15, qword ptr [rax]
    r15 = v2710;

    // 0x141bfd7c5: mov r8, qword ptr [rax + 8]
    r8 = v2048;

    // 0x141bfd7d0: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x141bfd7de: mov r8, qword ptr [rax + 0xe8]
    r8 = v2051;

    // 0x141bfd7e9: mov rax, qword ptr [rax + 0x158]
    rax = v2059;

    // 0x141bfd805: mov r12, r14
    r12 = v3401;

    // 0x141bfd808: mov r8, qword ptr [rbp - 0x28]
    r8 = v2792;

    // 0x141bfd80f: mov rax, rdx
    rax = v3544;

    // 0x141bfd82b: imul rsi, rax
    rsi = v3564;

    // 0x141bfd856: imul rsi, rax
    rsi = v3633;

    // 0x141bfd871: mov rdi, rcx
    rdi = v3013;

    // 0x141bfd874: mov rax, rcx
    rax = v3013;

    // 0x141bfd877: xor rax, rsi
    rax = v3672;

    // 0x141bfd87e: mov rcx, rax
    rcx = v3685;

    // 0x141bfd885: mov rdx, rax
    rdx = v3685;

    // 0x141bfd89c: mov r8, rdi
    r8 = v3674;

    // 0x141bfd89f: mov r9, rdi
    r9 = v3674;

    // 0x141bfd8a2: xor r8, rax
    r8 = v3721;

    // 0x141bfd8a9: mov rcx, r8
    rcx = v3734;

    // 0x141bfd8b0: mov rdi, r8
    rdi = v3734;

    // 0x141bfd8d2: mov r8, r9
    r8 = v3725;

    // 0x141bfd8d5: mov r11, r9
    r11 = v3725;

    // 0x141bfd8d8: xor r8, rax
    r8 = v3785;

    // 0x141bfd8df: mov rcx, r8
    rcx = v3798;

    // 0x141bfd8e6: mov r9, r8
    r9 = v3798;

    // 0x141bfd91e: mov r8, r11
    r8 = v3789;

    // 0x141bfd921: xor r8, rdi
    r8 = v3864;

    // 0x141bfd928: mov rcx, r8
    rcx = v3875;

    // 0x141bfd92f: mov r9, r8
    r9 = v3875;

    // 0x141bfd963: mov r8, r11
    r8 = v3789;

    // 0x141bfd966: xor r8, rax
    r8 = v3947;

    // 0x141bfd96d: mov rcx, r8
    rcx = v3958;

    // 0x141bfd974: mov r9, r8
    r9 = v3958;

    // 0x141bfd9aa: mov r8, r11
    r8 = v3789;

    // 0x141bfd9ad: xor r8, rdi
    r8 = v4035;

    // 0x141bfd9b4: mov rcx, r8
    rcx = v4046;

    // 0x141bfd9bb: mov rsi, r8
    rsi = v4046;

    // 0x141bfd9cf: mov r9, r11
    r9 = v3789;

    // 0x141bfd9d2: xor r9, rax
    r9 = v4075;

    // 0x141bfd9d9: mov rcx, r9
    rcx = v4086;

    // 0x141bfd9e0: mov r10, r9
    r10 = v4086;

    // 0x141bfda12: mov rdi, r11
    rdi = v3789;

    // 0x141bfda15: xor rdi, rax
    rdi = v4153;

    // 0x141bfda1c: mov rcx, rdi
    rcx = v4164;

    // 0x141bfda23: mov r9, rdi
    r9 = v4164;

    // 0x141bfda44: mov r10, qword ptr [rbp - 0x10]
    r10 = v2838;

    // 0x141bfda4e: mov rdi, rdx
    rdi = v4031;

    // 0x141bfda54: mov r14, rdi
    r14 = v4233;

    // 0x141bfda68: sub rdi, rdx
    rdi = v4254;

    // 0x141bfda7c: imul rdi, rcx
    rdi = v4264;

    // 0x141bfda90: mov r8, r11
    r8 = v3789;

    // 0x141bfda97: xor r8, rax
    r8 = v4298;

    // 0x141bfda9e: mov rcx, r8
    rcx = v4320;

    // 0x141bfdaa5: mov r9, r8
    r9 = v4320;

    // 0x141bfdace: mov r9, rcx
    r9 = v4391;

    // 0x141bfdadb: mov r8, r11
    r8 = v3789;

    // 0x141bfdade: xor r8, rax
    r8 = v4395;

    // 0x141bfdae5: mov rcx, r8
    rcx = v4406;

    // 0x141bfdaec: mov r11, r8
    r11 = v4406;

    // 0x141bfdaf9: mov r10, r9
    r10 = v4393;

    // 0x141bfdb0d: sub r11, rdx
    r11 = v4468;

    // 0x141bfdb17: mov rax, r11
    rax = v4475;

    // 0x141bfdb2a: lea rax, [rdx + r15]
    rax = v3455;

    // 0x141bfdb35: mov r9, r14
    r9 = v4241;

    // 0x141bfdb43: add r15, r8
    r15 = v4537;

    // 0x141bfdb50: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3507;

    // 0x141bfdb54: mov rdi, rsi
    rdi = v4553;

    // 0x141bfdb57: xor rdi, rdx
    rdi = t1;

    // 0x141bfdb5a: imul rdi, rdx
    rdi = t2;

    // 0x141bfdb5e: mov rcx, rdi
    rcx = v4564;

    // 0x141bfdb61: shr rcx, 0x3c
    rcx = t3;

    // 0x141bfdb65: mov rax, rdi
    rax = v4564;

    // 0x141bfdb68: shr rax, 0x20
    rax = t4;

    // 0x141bfdb6c: shr rax, cl
    rax = t5;

    // 0x141bfdb6f: sub r9, r8
    r9 = v4529;

    // 0x141bfdb72: xor rax, rdi
    rax = t6;

    // 0x141bfdb75: imul rax, rdx
    rax = t7;

    // 0x141bfdb83: mov rdi, rsi
    rdi = v4553;

    // 0x141bfdb86: xor rdi, rdx
    rdi = t8;

    // 0x141bfdb89: imul rdi, rdx
    rdi = t9;

    // 0x141bfdb8d: mov rcx, rdi
    rcx = v4623;

    // 0x141bfdb90: shr rcx, 0x3c
    rcx = t10;

    // 0x141bfdb94: mov r8, rdi
    r8 = v4623;

    // 0x141bfdb97: shr r8, 0x20
    r8 = t11;

    // 0x141bfdb9b: shr r8, cl
    r8 = t12;

    // 0x141bfdb9e: xor r8, rdi
    r8 = t13;

    // 0x141bfdba1: imul r8, rdx
    r8 = t14;

    // 0x141bfdba5: xor r8, rax
    r8 = t15;

    // 0x141bfdbb2: xor rcx, r8
    rcx = t16;

    // 0x141bfdbb5: mov r10, rcx
    r10 = v4672;

    // 0x141bfdbc6: mov rdi, rsi
    rdi = v4553;

    // 0x141bfdbc9: mov rbx, rsi
    rbx = v4553;

    // 0x141bfdbcc: xor rdi, rdx
    rdi = t17;

    // 0x141bfdbcf: imul rdi, rdx
    rdi = t18;

    // 0x141bfdbd3: mov rcx, rdi
    rcx = v4705;

    // 0x141bfdbd6: shr rcx, 0x3c
    rcx = t19;

    // 0x141bfdbda: mov r8, rdi
    r8 = v4705;

    // 0x141bfdbdd: shr r8, 0x20
    r8 = t20;

    // 0x141bfdbe1: shr r8, cl
    r8 = t21;

    // 0x141bfdbe4: xor r8, rdi
    r8 = t22;

    // 0x141bfdbe7: imul r8, rdx
    r8 = t23;

    // 0x141bfdbeb: xor r8, rax
    r8 = t24;

    // 0x141bfdbf8: xor rdx, r8
    rdx = t25;

    // 0x141bfdc1d: mov rcx, r10
    rcx = v4679;

    // 0x141bfdc20: or rcx, rdx
    rcx = t26;

    // 0x141bfdc23: sete dl
    rdx = t27;

    // 0x141bfdc26: and dl, r13b
    rdx = t28;

    // 0x141bfdc33: mov r8, rsi
    r8 = v4553;

    // 0x141bfdc36: xor r8, rdi
    r8 = t29;

    // 0x141bfdc39: imul r8, rdi
    r8 = t30;

    // 0x141bfdc3d: mov rcx, r8
    rcx = v4837;

    // 0x141bfdc40: shr rcx, 0x3c
    rcx = t31;

    // 0x141bfdc44: mov r10, r8
    r10 = v4837;

    // 0x141bfdc47: shr r10, 0x20
    r10 = t32;

    // 0x141bfdc4b: shr r10, cl
    r10 = t33;

    // 0x141bfdc4e: xor r10, r8
    r10 = t34;

    // 0x141bfdc51: imul r10, rdi
    r10 = t35;

    // 0x141bfdc55: xor r10, rax
    r10 = t36;

    // 0x141bfdc62: xor rcx, r10
    rcx = t37;

    // 0x141bfdc6e: sete sil
    rsi = t38;

    // 0x141bfdc85: mov rdi, rbx
    rdi = v4696;

    // 0x141bfdc88: xor rdi, rdx
    rdi = t39;

    // 0x141bfdc8b: imul rdi, rdx
    rdi = t40;

    // 0x141bfdc8f: mov rcx, rdi
    rcx = v4939;

    // 0x141bfdc92: shr rcx, 0x3c
    rcx = t41;

    // 0x141bfdc96: mov r8, rdi
    r8 = v4939;

    // 0x141bfdc99: shr r8, 0x20
    r8 = t42;

    // 0x141bfdc9d: shr r8, cl
    r8 = t43;

    // 0x141bfdca0: xor r8, rdi
    r8 = t44;

    // 0x141bfdca3: imul r8, rdx
    r8 = t45;

    // 0x141bfdca7: xor r8, rax
    r8 = t46;

    // 0x141bfdcae: lea rax, [r9 + r8]
    rax = t47;

    // 0x141bfdcb2: sub rax, r11
    rax = v4997;

    // 0x141bfdcbf: add r8, rax
    r8 = t48;

    // 0x141bfdcca: add r15, rax
    r15 = v4543;

    // 0x141bfdccd: mov rdx, r9
    rdx = v4593;

    // 0x141bfdcd0: sub rdx, rax
    rdx = v5031;

    // 0x141bfdcdd: mov r14, qword ptr [rbp - 0x30]
    r14 = v3494;

    // 0x141bfdce1: mov rbx, r14
    rbx = v5043;

    // 0x141bfdce4: xor rbx, r10
    rbx = t49;

    // 0x141bfdce7: imul rbx, r10
    rbx = t50;

    // 0x141bfdceb: mov rcx, rbx
    rcx = v5054;

    // 0x141bfdcee: shr rcx, 0x3c
    rcx = t51;

    // 0x141bfdcf2: mov rsi, rbx
    rsi = v5054;

    // 0x141bfdcf5: shr rsi, 0x20
    rsi = t52;

    // 0x141bfdcf9: shr rsi, cl
    rsi = t53;

    // 0x141bfdd09: xor rsi, rbx
    rsi = t54;

    // 0x141bfdd0c: imul rsi, r10
    rsi = t55;

    // 0x141bfdd1a: mov rbx, r14
    rbx = v5043;

    // 0x141bfdd1d: xor rbx, r10
    rbx = t56;

    // 0x141bfdd20: imul rbx, r10
    rbx = t57;

    // 0x141bfdd24: mov rcx, rbx
    rcx = v5115;

    // 0x141bfdd27: shr rcx, 0x3c
    rcx = t58;

    // 0x141bfdd2b: mov rdx, rbx
    rdx = v5115;

    // 0x141bfdd2e: shr rdx, 0x20
    rdx = t59;

    // 0x141bfdd32: shr rdx, cl
    rdx = t60;

    // 0x141bfdd35: xor rdx, rbx
    rdx = t61;

    // 0x141bfdd38: imul rdx, r10
    rdx = t62;

    // 0x141bfdd3c: xor rdx, rsi
    rdx = t63;

    // 0x141bfdd49: mov rbx, r14
    rbx = v5043;

    // 0x141bfdd4c: xor rbx, r10
    rbx = t64;

    // 0x141bfdd4f: imul rbx, r10
    rbx = t65;

    // 0x141bfdd53: mov rcx, rbx
    rcx = v5173;

    // 0x141bfdd56: shr rcx, 0x3c
    rcx = t66;

    // 0x141bfdd5a: mov r13, rbx
    r13 = v5173;

    // 0x141bfdd5d: shr r13, 0x20
    r13 = t67;

    // 0x141bfdd61: shr r13, cl
    r13 = t68;

    // 0x141bfdd6e: xor rcx, rdx
    rcx = t69;

    // 0x141bfdd71: xor r13, rbx
    r13 = t70;

    // 0x141bfdd74: imul r13, r10
    r13 = t71;

    // 0x141bfdd78: xor r13, rsi
    r13 = t72;

    // 0x141bfdd85: xor rdx, r13
    rdx = t73;

    // 0x141bfdd94: mov rax, qword ptr [rbp - 0x38]
    rax = v3011;

    // 0x141bfdda7: add r15, rdi
    r15 = v5023;

    // 0x141bfddaa: or rdx, rcx
    rdx = t74;

    // 0x141bfddad: sete dl
    rdx = t75;

    // 0x141bfddb0: and dl, al
    rdx = t76;

    // 0x141bfddbc: mov rax, r14
    rax = v5043;

    // 0x141bfddbf: xor rax, r10
    rax = t77;

    // 0x141bfddc2: imul rax, r10
    rax = t78;

    // 0x141bfddc6: mov rcx, rax
    rcx = v5314;

    // 0x141bfddc9: shr rcx, 0x3c
    rcx = t79;

    // 0x141bfddcd: mov r13, rax
    r13 = v5314;

    // 0x141bfddd0: shr r13, 0x20
    r13 = t80;

    // 0x141bfddd4: shr r13, cl
    r13 = t81;

    // 0x141bfddd7: xor r13, rax
    r13 = t82;

    // 0x141bfddda: imul r13, r10
    r13 = t83;

    // 0x141bfddde: xor r13, rsi
    r13 = t84;

    // 0x141bfddfb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3595;

    // 0x141bfde07: sete r10b
    r10 = t85;

    // 0x141bfde15: xor r14, rax
    r14 = t86;

    // 0x141bfde18: imul r14, rax
    r14 = t87;

    // 0x141bfde1c: mov rcx, r14
    rcx = v5406;

    // 0x141bfde1f: shr rcx, 0x3c
    rcx = t88;

    // 0x141bfde23: mov r13, r14
    r13 = v5406;

    // 0x141bfde26: shr r13, 0x20
    r13 = t89;

    // 0x141bfde2a: shr r13, cl
    r13 = t90;

    // 0x141bfde33: xor r13, r14
    r13 = t91;

    // 0x141bfde36: imul r13, rax
    r13 = t92;

    // 0x141bfde3a: xor r13, rsi
    r13 = t93;

    // 0x141bfde3d: add r9, r13
    r9 = t94;

    // 0x141bfde40: sub r9, r11
    r9 = v5462;

    // 0x141bfde43: sub r9, r8
    r9 = v5470;

    // 0x141bfde46: sub r9, rdi
    r9 = v5478;

    // 0x141bfde53: add rax, r9
    rax = t95;

    // 0x141bfde5a: add rax, r15
    rax = v5279;

    // 0x141bfde6b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3653;

    // 0x141bfde83: mov rdx, r14
    rdx = v5544;

    // 0x141bfde86: mov r15, qword ptr [rbp - 0x10]
    r15 = v4791;

    // 0x141bfde8a: or rdx, r15
    rdx = v5553;

    // 0x141bfde8d: or rdx, r12
    rdx = v5262;

    // 0x141bfde90: or rdx, r10
    rdx = v5437;

    // 0x141bfde93: mov rbx, r10
    rbx = v5437;

    // 0x141bfde9a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4439;

    // 0x141bfde9e: mov rdi, rcx
    rdi = v5589;

    // 0x141bfdea1: mov r10, qword ptr [rbp - 0x20]
    r10 = v4910;

    // 0x141bfdea5: or rdi, r10
    rdi = v5593;

    // 0x141bfdea8: or rdi, rdx
    rdi = v5569;

    // 0x141bfdeab: mov rax, qword ptr [rbp - 0xb8]
    rax = v3468;

    // 0x141bfdeb2: sub rax, qword ptr [rbp - 0x40]
    rax = t96;

    // 0x141bfdec4: mov r11, qword ptr [rbp - 0x78]
    r11 = v3789;

    // 0x141bfdec8: mov rdx, r11
    rdx = v5625;

    // 0x141bfdecf: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3392;

    // 0x141bfded6: imul rdx, qword ptr [rbp - 0x98]
    rdx = v5633;

    // 0x141bfdef3: mov r12, r11
    r12 = v5625;

    // 0x141bfdf04: add r9, rdx
    r9 = v5641;

    // 0x141bfdf0d: mov rdx, r8
    rdx = v5678;

    // 0x141bfdf14: add r9, rdx
    r9 = v5670;

    // 0x141bfdf17: sub r11, rdx
    r11 = v5686;

    // 0x141bfdf1a: sub r8, rdx
    r8 = v5678;

    // 0x141bfdf1d: or r15, r10
    r15 = v5593;

    // 0x141bfdf28: add r9, r11
    r9 = v5700;

    // 0x141bfdf2b: sub r8, r11
    r8 = v5716;

    // 0x141bfdf2e: mov rdx, rbx
    rdx = v5576;

    // 0x141bfdf31: or rdx, qword ptr [rbp - 0x48]
    rdx = v5262;

    // 0x141bfdf39: add r8, r9
    r8 = v5746;

    // 0x141bfdf3c: mov r12, qword ptr [rbp - 0x60]
    r12 = v4886;

    // 0x141bfdf40: or r12, qword ptr [rbp - 0x68]
    r12 = t97;

    // 0x141bfdf44: mov r11, qword ptr [rbp - 0x90]
    r11 = v3455;

    // 0x141bfdf4b: mov r15, qword ptr [rbp - 0x88]
    r15 = v4233;

    // 0x141bfdf55: add rsi, r15
    rsi = v5796;

    // 0x141bfdf58: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3507;

    // 0x141bfdf5c: add rdi, rcx
    rdi = v5812;

    // 0x141bfdf5f: mov rax, qword ptr [rbp - 0x38]
    rax = v5382;

    // 0x141bfdf63: sub rcx, rax
    rcx = v5812;

    // 0x141bfdf71: or r12, qword ptr [rbp - 0x70]
    r12 = t98;

    // 0x141bfdf75: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x141bfdf79: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5508;

    // 0x141bfdf8e: setne dil
    rdi = t99;

    // 0x141bfdf92: or dil, r9b
    rdi = t100;

    // 0x141bfdf95: and dil, r10b
    rdi = t101;

    // 0x141bfdf98: movzx edi, dil
    rdi = t102;

    // 0x141bfdf9c: or rdi, rdx
    rdi = v5905;

    // 0x141bfdf9f: imul rdi, rcx
    rdi = t103;

    // 0x141bfdfa3: add rdi, rax
    rdi = v5914;

    // 0x141bfdfbf: mov rax, qword ptr [rbp - 0x28]
    rax = v4439;

    // 0x141bfdfc7: sub rsi, rdi
    rsi = v5804;

    // 0x141bfdfe1: mov r10, qword ptr [rbp - 0x50]
    r10 = v2805;

    // 0x141bfdfeb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5724;

    // 0x141bfdff3: sub rsi, rdi
    rsi = v5982;

    // 0x141bfdff6: sub rsi, r8
    rsi = v5996;

    // 0x141bfe006: add rdi, qword ptr [rbp - 0xa8]
    rdi = v4514;

    // 0x141bfe00d: add rdi, r8
    rdi = v6022;

    // 0x141bfe021: add rsi, r9
    rsi = v6040;

    // 0x141bfe039: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3481;

    // 0x141bfe040: mov r8, r11
    r8 = v5792;

    // 0x141bfe068: add r8, r13
    r8 = t104;

    // 0x141bfe06b: sub r8, r9
    r8 = v6124;

    // 0x141bfe078: add r11, r8
    r11 = t105;

    // 0x141bfe080: add r9, rsi
    r9 = v6073;

    // 0x141bfe090: add rsi, r11
    rsi = v6164;

    // 0x141bfe0a5: add rsi, qword ptr [rbp - 0x80]
    rsi = t106;

    // 0x141bfe0ae: add rdi, rsi
    rdi = v6094;

    // 0x141bfe0b9: or r14, rax
    r14 = v5947;

    // 0x141bfe0e2: add rax, rsi
    rax = v6243;

    // 0x141bfe0e9: sub rsi, rax
    rsi = v6239;

    // 0x141bfe0f6: add rdi, rsi
    rdi = v6265;

    // 0x141bfe0fd: mov rcx, r8
    rcx = v6233;

    // 0x141bfe100: add rcx, r15
    rcx = v6080;

    // 0x141bfe103: add rcx, rax
    rcx = v6281;

    // 0x141bfe106: add rcx, rdi
    rcx = v6289;

    // 0x141bfe121: pop rbp
    rbp = v2057;

    // 0x140440c9a: mov rsp, r12
    rsp = v5850;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5814;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5775;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5918;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140440caa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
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
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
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
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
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

    // 0x1403eda39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419b1a67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419b1a78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bfd58f: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bfd5a2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141bfd5b8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x44ad77513a1c663b;

    // 0x141bfd5bb: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141bfd5cb: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x44ad77513a1c663c;

    // 0x141bfd5d1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x141bfd60a: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfb8da5248e3c7f47;

    // 0x141bfd60d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141bfd61d: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfb8da5248e3c7f48;

    // 0x141bfd623: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2923;

    // 0x141bfd634: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x76;
    *(uint8_t*)0x7fff001fede6 = 0x2f;
    *(uint8_t*)0x7fff001fede5 = 0xd0;
    *(uint8_t*)0x7fff001fede4 = 0x18;
    *(uint8_t*)0x7fff001fede3 = 0x4;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141bfd65f: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xa5e85ca4192fd56e;

    // 0x141bfd69b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141bfd719: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3011;

    // 0x141bfd738: cmp rbx, r14
    *(bytes<0>*)<sym> = v3055;

    // 0x141bfd73f: cmp r8, r14
    *(bytes<0>*)<sym> = v3108;

    // 0x141bfd767: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd770: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd798: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x7d;
    *(uint8_t*)0x7fff001fed76 = 0x42;
    *(uint8_t*)0x7fff001fed75 = 0x8c;
    *(uint8_t*)0x7fff001fed74 = 0x14;
    *(uint8_t*)0x7fff001fed73 = 0x80;
    *(uint8_t*)0x7fff001fed72 = 0xa2;
    *(uint8_t*)0x7fff001fed71 = 0x1c;
    *(uint64_t*)0x7fff001fed70 = v3392;

    // 0x141bfd7be: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xaa;
    *(uint8_t*)0x7fff001feda6 = 0x6d;
    *(uint8_t*)0x7fff001feda5 = 0x58;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0x2f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0x5;
    *(uint64_t*)0x7fff001feda0 = v3455;

    // 0x141bfd7c9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t191;
    *(uint8_t*)0x7fff001fed7e = t192;
    *(uint8_t*)0x7fff001fed7d = t193;
    *(uint8_t*)0x7fff001fed7c = t194;
    *(uint8_t*)0x7fff001fed7b = t195;
    *(uint8_t*)0x7fff001fed7a = t196;
    *(uint8_t*)0x7fff001fed79 = t197;
    *(uint64_t*)0x7fff001fed78 = v3468;

    // 0x141bfd7d7: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3481;

    // 0x141bfd7e5: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t198;
    *(uint8_t*)0x7fff001fee06 = t199;
    *(uint8_t*)0x7fff001fee05 = t200;
    *(uint8_t*)0x7fff001fee04 = t201;
    *(uint8_t*)0x7fff001fee03 = t202;
    *(uint8_t*)0x7fff001fee02 = t203;
    *(uint8_t*)0x7fff001fee01 = t204;
    *(uint64_t*)0x7fff001fee00 = v3494;

    // 0x141bfd7f0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t205;
    *(uint8_t*)0x7fff001fedf6 = t206;
    *(uint8_t*)0x7fff001fedf5 = t207;
    *(uint8_t*)0x7fff001fedf4 = t208;
    *(uint8_t*)0x7fff001fedf3 = t209;
    *(uint8_t*)0x7fff001fedf2 = t210;
    *(uint8_t*)0x7fff001fedf1 = t211;
    *(uint64_t*)0x7fff001fedf0 = v3507;

    // 0x141bfd7f4: mov qword ptr [rsi + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x42;
    *(uint8_t*)0x7fff001ff00d = 0x8c;
    *(uint8_t*)0x7fff001ff00c = 0x14;
    *(uint8_t*)0x7fff001ff00b = 0x80;
    *(uint8_t*)0x7fff001ff00a = 0xa2;
    *(uint8_t*)0x7fff001ff009 = 0x1c;
    *(uint64_t*)0x7fff001ff008 = v3445;

    // 0x141bfd835: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3595;

    // 0x141bfd860: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x44;
    *(uint8_t*)0x7fff001fed86 = 0xd8;
    *(uint8_t*)0x7fff001fed85 = 0x96;
    *(uint8_t*)0x7fff001fed84 = 0xa1;
    *(uint8_t*)0x7fff001fed83 = 0xfe;
    *(uint8_t*)0x7fff001fed82 = 0x9e;
    *(uint8_t*)0x7fff001fed81 = 0x64;
    *(uint64_t*)0x7fff001fed80 = v3653;

    // 0x141bfd994: cmp r9, rax
    *(bytes<0>*)<sym> = 0x583bb4baf0b79b13;

    // 0x141bfda57: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4233;

    // 0x141bfda75: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4272;

    // 0x141bfda93: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3789;

    // 0x141bfdac8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd9f7efdd4dcfa4b3;

    // 0x141bfdaff: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4439;

    // 0x141bfdb10: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0x9;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint8_t*)0x7fff001fed94 = 0x9b;
    *(uint8_t*)0x7fff001fed93 = 0xf4;
    *(uint8_t*)0x7fff001fed92 = 0x9b;
    *(uint8_t*)0x7fff001fed91 = 0xc1;
    *(uint64_t*)0x7fff001fed90 = v4475;

    // 0x141bfdb2e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xaa;
    *(uint8_t*)0x7fff001fed8e = 0x6d;
    *(uint8_t*)0x7fff001fed8d = 0x58;
    *(uint8_t*)0x7fff001fed8c = 0xf6;
    *(uint8_t*)0x7fff001fed8b = 0x2f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v4514;

    // 0x141bfdbb8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t212;
    *(uint8_t*)0x7fff001fedc6 = t213;
    *(uint8_t*)0x7fff001fedc5 = t214;
    *(uint8_t*)0x7fff001fedc4 = t215;
    *(uint8_t*)0x7fff001fedc3 = t216;
    *(uint8_t*)0x7fff001fedc2 = t217;
    *(uint8_t*)0x7fff001fedc1 = t218;
    *(uint64_t*)0x7fff001fedc0 = v4672;

    // 0x141bfdbfb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t219;
    *(uint8_t*)0x7fff001fedce = t220;
    *(uint8_t*)0x7fff001fedcd = t221;
    *(uint8_t*)0x7fff001fedcc = t222;
    *(uint8_t*)0x7fff001fedcb = t223;
    *(uint8_t*)0x7fff001fedca = t224;
    *(uint8_t*)0x7fff001fedc9 = t225;
    *(uint64_t*)0x7fff001fedc8 = v4754;

    // 0x141bfdc15: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4791;

    // 0x141bfdc65: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t226;
    *(uint8_t*)0x7fff001fedd6 = t227;
    *(uint8_t*)0x7fff001fedd5 = t228;
    *(uint8_t*)0x7fff001fedd4 = t229;
    *(uint8_t*)0x7fff001fedd3 = t230;
    *(uint8_t*)0x7fff001fedd2 = t231;
    *(uint8_t*)0x7fff001fedd1 = t232;
    *(uint64_t*)0x7fff001fedd0 = v4886;

    // 0x141bfdc77: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4910;

    // 0x141bfdcaa: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t233;
    *(uint8_t*)0x7fff001fedb6 = t234;
    *(uint8_t*)0x7fff001fedb5 = t235;
    *(uint8_t*)0x7fff001fedb4 = t236;
    *(uint8_t*)0x7fff001fedb3 = t237;
    *(uint8_t*)0x7fff001fedb2 = t238;
    *(uint8_t*)0x7fff001fedb1 = t239;
    *(uint64_t*)0x7fff001fedb0 = v4979;

    // 0x141bfdd8e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xdc;

    // 0x141bfdda3: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5262;

    // 0x141bfddee: cmp r13, rax
    *(bytes<0>*)<sym> = t240;

    // 0x141bfde03: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5382;

    // 0x141bfde5d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xf9;
    *(uint8_t*)0x7fff001fee1e = 0x8;
    *(uint8_t*)0x7fff001fee1d = 0xb4;
    *(uint8_t*)0x7fff001fee1c = 0x4b;
    *(uint8_t*)0x7fff001fee1b = 0xe;
    *(uint8_t*)0x7fff001fee1a = 0x2;
    *(uint8_t*)0x7fff001fee19 = 0xbd;
    *(uint64_t*)0x7fff001fee18 = v5508;

    // 0x141bfde96: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5437;

    // 0x141bfdf20: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5724;

    // 0x141bfdf7d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xf9;
    *(uint8_t*)0x7fff001fee46 = 0x8;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0x4b;
    *(uint8_t*)0x7fff001fee43 = 0xe;
    *(uint8_t*)0x7fff001fee42 = 0x2;
    *(uint8_t*)0x7fff001fee41 = 0xbd;
    *(uint64_t*)0x7fff001fee40 = v5852;

    // 0x141bfdf81: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v5814;

    // 0x141bfdf86: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x7d;
    *(uint8_t*)0x7fff001fef36 = 0x42;
    *(uint8_t*)0x7fff001fef35 = 0x8c;
    *(uint8_t*)0x7fff001fef34 = 0x14;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0xa2;
    *(uint8_t*)0x7fff001fef31 = 0x1c;
    *(uint64_t*)0x7fff001fef30 = v5775;

    // 0x141bfdf98: movzx edi, dil
    *(bytes<0>*)<sym> = t248;
    *(bytes<0>*)<sym> = t249;

    // 0x141bfdfa6: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
    *(uint64_t*)0x7fff001fef98 = v5918;

    // 0x141bfe024: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xb0;
    *(uint8_t*)0x7fff001fefde = 0xee;
    *(uint8_t*)0x7fff001fefdd = 0x9e;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0xc6;
    *(uint8_t*)0x7fff001fefda = 0xdc;
    *(uint8_t*)0x7fff001fefd9 = 0x52;
    *(uint64_t*)0x7fff001fefd8 = v6052;

    // 0x141bfe093: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xc5;
    *(uint8_t*)0x7fff001fefe6 = 0xc1;
    *(uint8_t*)0x7fff001fefe5 = 0x3e;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint8_t*)0x7fff001fefe3 = 0x3e;
    *(uint8_t*)0x7fff001fefe2 = 0x20;
    *(uint8_t*)0x7fff001fefe1 = 0x96;
    *(uint64_t*)0x7fff001fefe0 = v6172;

    // 0x141bfe0b1: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xc;
    *(uint64_t*)0x7fff001fefe8 = v6205;

    // 0x140440c9d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x140440ca2;

    // 0x140440caa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x140440cae;

    // 0x7d428c1480a235ea: add byte ptr [rax], al
    *(uint8_t*)0x7d428c1480a21cd4 = 0xf0;
```
