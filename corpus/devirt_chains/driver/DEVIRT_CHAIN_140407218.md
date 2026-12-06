# Devirtualized pseudocode — chain driver_140407218

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140407218` |
| seed | `0xd04fd6649b899b1c` |
| insns_emulated | `3170` |
| expected_insns | `524` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cec3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 515 |
| raw mem_writes | 5954 |
| stmts after lifting | 1385 |
| constant-only writes before fold | 886 |
| constant-only writes after fold  | 886 |
| byte-stores coalesced | 71 |
| stmts killed by DCE | 378 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cec5
```

## CSE common sub-expressions

```
    t1 = (v4248 ^ v4246)
    t2 = (v4250 * v4246)
    t3 = (v4261 >> 0x3c)
    t4 = (v4270 >> 0x20)
    t5 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
    t6 = (v4279 ^ v4257)
    t7 = (v4320 * v4246)
    t8 = (v4333 ^ v4331)
    t9 = (v4335 * v4331)
   t10 = (v4346 >> 0x3c)
   t11 = (v4355 >> 0x20)
   t12 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t13 = (v4364 ^ v4342)
   t14 = (v4371 * v4331)
   t15 = (v4327 ^ v4378)
   t16 = (v4389 ^ v4382)
   t17 = (v4400 ^ v4398)
   t18 = (v4402 * v4398)
   t19 = (v4413 >> 0x3c)
   t20 = (v4422 >> 0x20)
   t21 = (v4424 >> (zext<64>(extract<7:0>(v4415)) & 0x3f))
   t22 = (v4431 ^ v4409)
   t23 = (v4438 * v4398)
   t24 = (v4445 ^ v4378)
   t25 = (v4456 ^ v4449)
   t26 = (v4458 | v4391)
   t27 = concat(0x3a80fed333bf6b, ((v4509 == 1) ? 0x1 : 0x0))
   t28 = concat(0x3a80fed333bf6b, (((v4509 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4522 ^ v4520)
   t30 = (v4524 * v4520)
   t31 = (v4535 >> 0x3c)
   t32 = (v4544 >> 0x20)
   t33 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
   t34 = (v4553 ^ v4531)
   t35 = (v4560 * v4520)
   t36 = (v4567 ^ v4378)
   t37 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4658)
   t39 = zext<?>(v4661)
   t40 = (v4690 | v4476)
   t41 = (v4699 | v4692)
   t42 = (v4713 * v4706)
   t43 = (v4719 + v4715)
   t44 = (v4721 * v4244)
   t45 = (v4244 ^ v4733)
   t46 = (v4735 * v4733)
   t47 = (v4746 >> 0x3c)
   t48 = (v4755 >> 0x20)
   t49 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t50 = (v4764 ^ v4742)
   t51 = (v4771 * v4733)
   t52 = (v4778 ^ v4378)
   t53 = (v4789 - v4226)
   t54 = (v4799 - v4807)
   t55 = (v4817 + v4809)
   t56 = (v4819 * v4662)
   t57 = (v4855 + v4863)
   t58 = (v4875 + v4867)
   t59 = (v4608 - v4907)
   t60 = (v4909 * v4926)
   t61 = (v4933 + v4907)
   t62 = (v4971 * v4926)
   t63 = (v4979 + v4969)
   t64 = (v4623 - v4907)
   t65 = (v5035 + v5065)
   t66 = -(v5065)
   t67 = (v5077 * v4692)
   t68 = (v5085 + v5069)
   t69 = (v5116 + v5108)
   t70 = (v5118 * v4662)
   t71 = (v5136 + v5144)
   t72 = (v5213 * v4662)
   t73 = (v5225 + v5221)
   t74 = (v5241 + v5233)
   t75 = (v5243 + v4877)
   t76 = extract<63:56>(v2048)
   t77 = extract<55:48>(v2048)
   t78 = extract<47:40>(v2048)
   t79 = extract<39:32>(v2048)
   t80 = extract<31:24>(v2048)
   t81 = extract<23:16>(v2048)
   t82 = extract<15:8>(v2048)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2054)
   t91 = extract<55:48>(v2054)
   t92 = extract<47:40>(v2054)
   t93 = extract<39:32>(v2054)
   t94 = extract<31:24>(v2054)
   t95 = extract<23:16>(v2054)
   t96 = extract<15:8>(v2054)
   t97 = extract<63:56>(v2058)
   t98 = extract<55:48>(v2058)
   t99 = extract<47:40>(v2058)
  t100 = extract<39:32>(v2058)
  t101 = extract<31:24>(v2058)
  t102 = extract<23:16>(v2058)
  t103 = extract<15:8>(v2058)
  t104 = extract<63:56>(v2056)
  t105 = extract<55:48>(v2056)
  t106 = extract<47:40>(v2056)
  t107 = extract<39:32>(v2056)
  t108 = extract<31:24>(v2056)
  t109 = extract<23:16>(v2056)
  t110 = extract<15:8>(v2056)
  t111 = extract<63:56>(v2051)
  t112 = extract<55:48>(v2051)
  t113 = extract<47:40>(v2051)
  t114 = extract<39:32>(v2051)
  t115 = extract<31:24>(v2051)
  t116 = extract<23:16>(v2051)
  t117 = extract<15:8>(v2051)
  t118 = extract<63:56>(v2053)
  t119 = extract<55:48>(v2053)
  t120 = extract<47:40>(v2053)
  t121 = extract<39:32>(v2053)
  t122 = extract<31:24>(v2053)
  t123 = extract<23:16>(v2053)
  t124 = extract<15:8>(v2053)
  t125 = extract<63:56>(v2055)
  t126 = extract<55:48>(v2055)
  t127 = extract<47:40>(v2055)
  t128 = extract<39:32>(v2055)
  t129 = extract<31:24>(v2055)
  t130 = extract<23:16>(v2055)
  t131 = extract<15:8>(v2055)
  t132 = extract<63:56>(v2057)
  t133 = extract<55:48>(v2057)
  t134 = extract<47:40>(v2057)
  t135 = extract<39:32>(v2057)
  t136 = extract<31:24>(v2057)
  t137 = extract<23:16>(v2057)
  t138 = extract<15:8>(v2057)
  t139 = extract<63:56>(v2403)
  t140 = extract<55:48>(v2403)
  t141 = extract<47:40>(v2403)
  t142 = extract<39:32>(v2403)
  t143 = extract<31:24>(v2403)
  t144 = extract<23:16>(v2403)
  t145 = extract<15:8>(v2403)
  t146 = extract<63:56>(v2059)
  t147 = extract<55:48>(v2059)
  t148 = extract<47:40>(v2059)
  t149 = extract<39:32>(v2059)
  t150 = extract<31:24>(v2059)
  t151 = extract<23:16>(v2059)
  t152 = extract<15:8>(v2059)
  t153 = extract<63:56>(v2049)
  t154 = extract<55:48>(v2049)
  t155 = extract<47:40>(v2049)
  t156 = extract<39:32>(v2049)
  t157 = extract<31:24>(v2049)
  t158 = extract<23:16>(v2049)
  t159 = extract<15:8>(v2049)
  t160 = (v4571 - v4578)
  t161 = extract<63:56>(v4610)
  t162 = extract<55:48>(v4610)
  t163 = extract<47:40>(v4610)
  t164 = extract<39:32>(v4610)
  t165 = extract<31:24>(v4610)
  t166 = extract<23:16>(v4610)
  t167 = extract<15:8>(v4610)
  t168 = (((v4509 == 1) ? 0x1 : 0x0) & 0x1)
  t169 = zext<?>(v4657)
  t170 = (extract<31:0>(v4655) & v4658)
  t171 = extract<63:56>(v4867)
  t172 = extract<55:48>(v4867)
  t173 = extract<47:40>(v4867)
  t174 = extract<39:32>(v4867)
  t175 = extract<31:24>(v4867)
  t176 = extract<23:16>(v4867)
  t177 = extract<15:8>(v4867)
  t178 = extract<63:56>(v4937)
  t179 = extract<55:48>(v4937)
  t180 = extract<47:40>(v4937)
  t181 = extract<39:32>(v4937)
  t182 = extract<31:24>(v4937)
  t183 = extract<23:16>(v4937)
  t184 = extract<15:8>(v4937)
  t185 = extract<63:56>(v4729)
  t186 = extract<55:48>(v4729)
  t187 = extract<47:40>(v4729)
  t188 = extract<39:32>(v4729)
  t189 = extract<31:24>(v4729)
  t190 = extract<23:16>(v4729)
  t191 = extract<15:8>(v4729)
  t192 = extract<63:56>(v4983)
  t193 = extract<55:48>(v4983)
  t194 = extract<47:40>(v4983)
  t195 = extract<39:32>(v4983)
  t196 = extract<31:24>(v4983)
  t197 = extract<23:16>(v4983)
  t198 = extract<15:8>(v4983)
  t199 = extract<63:56>(v5089)
  t200 = extract<55:48>(v5089)
  t201 = extract<47:40>(v5089)
  t202 = extract<39:32>(v5089)
  t203 = extract<31:24>(v5089)
  t204 = extract<23:16>(v5089)
  t205 = extract<15:8>(v5089)
  t206 = extract<63:56>(v5148)
  t207 = extract<55:48>(v5148)
  t208 = extract<47:40>(v5148)
  t209 = extract<39:32>(v5148)
  t210 = extract<31:24>(v5148)
  t211 = extract<23:16>(v5148)
  t212 = extract<15:8>(v5148)
  t213 = extract<7:0>(v5319)
  t214 = (0x2 * extract<7:0>(v5319))
  t215 = (0x3 * extract<7:0>(v5319))
  t216 = (0x4 * extract<7:0>(v5319))
  t217 = (0x5 * extract<7:0>(v5319))
  t218 = (0x6 * extract<7:0>(v5319))
  t219 = (0x7 * extract<7:0>(v5319))
  t220 = (0x8 * extract<7:0>(v5319))
  t221 = (0x9 * extract<7:0>(v5319))
  t222 = (0xa * extract<7:0>(v5319))
  t223 = (0xb * extract<7:0>(v5319))
  t224 = (0xc * extract<7:0>(v5319))
  t225 = (0xd * extract<7:0>(v5319))
  t226 = (0xe * extract<7:0>(v5319))
  t227 = (0xf * extract<7:0>(v5319))
  t228 = (0x10 * extract<7:0>(v5319))
  t229 = (0x11 * extract<7:0>(v5319))
  t230 = (0x12 * extract<7:0>(v5319))
  t231 = (0x13 * extract<7:0>(v5319))
  t232 = (0x14 * extract<7:0>(v5319))
  t233 = (0x15 * extract<7:0>(v5319))
  t234 = (0x16 * extract<7:0>(v5319))
  t235 = (0x17 * extract<7:0>(v5319))
  t236 = (0x18 * extract<7:0>(v5319))
  t237 = (0x19 * extract<7:0>(v5319))
  t238 = (0x1a * extract<7:0>(v5319))
  t239 = (0x1b * extract<7:0>(v5319))
  t240 = (0x1c * extract<7:0>(v5319))
  t241 = (0x1d * extract<7:0>(v5319))
  t242 = (0x1e * extract<7:0>(v5319))
  t243 = (0x1f * extract<7:0>(v5319))
  t244 = (0x20 * extract<7:0>(v5319))
  t245 = (0x21 * extract<7:0>(v5319))
  t246 = (0x22 * extract<7:0>(v5319))
  t247 = (0x23 * extract<7:0>(v5319))
  t248 = (0x24 * extract<7:0>(v5319))
  t249 = (0x25 * extract<7:0>(v5319))
  t250 = (0x26 * extract<7:0>(v5319))
  t251 = (0x27 * extract<7:0>(v5319))
  t252 = (0x28 * extract<7:0>(v5319))
  t253 = (0x29 * extract<7:0>(v5319))
  t254 = (0x2a * extract<7:0>(v5319))
  t255 = (0x2b * extract<7:0>(v5319))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429dcacb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141854013: mov rbp, rsp
    rbp = v2783;

    // 0x14185401d: mov rax, r12
    rax = v2673;

    // 0x141854024: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14185402c: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141854034: mov rcx, qword ptr [rax + 0x1a0]
    rcx = v2744;

    // 0x141854062: mov rsi, rdx
    rsi = v2866;

    // 0x14185407d: mov rcx, r15
    rcx = v2818;

    // 0x141854093: imul rax, rsi
    rax = v2912;

    // 0x1418540a5: mov rsi, r12
    rsi = v2820;

    // 0x1418540b6: mov rax, rsi
    rax = v2939;

    // 0x1418540bc: mov rdi, rax
    rdi = v2950;

    // 0x1418540bf: mov r8, rdx
    r8 = v2951;

    // 0x1418540d5: mov rax, rcx
    rax = v2959;

    // 0x1418540de: add rax, rdi
    rax = v2955;

    // 0x14185410e: mov r8, rax
    r8 = v2987;

    // 0x141854115: mov rsi, rax
    rsi = v2987;

    // 0x141854157: mov r11, rax
    r11 = v2987;

    // 0x1418541dc: mov rsi, r12
    rsi = v2820;

    // 0x1418541df: xor rsi, rdx
    rsi = v3389;

    // 0x1418541e6: mov rcx, rsi
    rcx = v3400;

    // 0x1418541ed: mov r9, rsi
    r9 = v3400;

    // 0x141854201: mov r8, r12
    r8 = v2820;

    // 0x141854204: xor r8, rdi
    r8 = v3429;

    // 0x14185420b: mov rcx, r8
    rcx = v3440;

    // 0x141854212: mov rax, r8
    rax = v3440;

    // 0x141854223: mov r11, r9
    r11 = v3476;

    // 0x141854237: mov r8, r12
    r8 = v2820;

    // 0x14185423a: xor r8, rdi
    r8 = v3493;

    // 0x141854241: mov rcx, r8
    rcx = v3504;

    // 0x141854248: mov rdx, r8
    rdx = v3504;

    // 0x14185425c: mov r10, r12
    r10 = v2820;

    // 0x141854263: xor r10, r9
    r10 = v3533;

    // 0x14185426a: mov rcx, r10
    rcx = v3555;

    // 0x141854271: mov rsi, r10
    rsi = v3555;

    // 0x141854293: xor r12, rdi
    r12 = v3606;

    // 0x14185429a: mov rcx, r12
    rcx = v3615;

    // 0x1418542a1: mov r10, r12
    r10 = v3615;

    // 0x141854337: mov r14, qword ptr [rbp - 0x18]
    r14 = v2822;

    // 0x14185434c: mov r8, r15
    r8 = v2818;

    // 0x141854356: mov rcx, r8
    rcx = v3860;

    // 0x14185435d: mov rdx, r8
    rdx = v3860;

    // 0x141854371: mov r11, r15
    r11 = v2818;

    // 0x14185437b: mov rcx, r11
    rcx = v3900;

    // 0x141854382: mov rbx, r11
    rbx = v3900;

    // 0x1418543b4: mov r10, r15
    r10 = v2818;

    // 0x1418543be: mov rcx, r10
    rcx = v3978;

    // 0x1418543c5: mov r11, r10
    r11 = v3978;

    // 0x1418543fa: sub rdi, rax
    rdi = v4054;

    // 0x1418543fd: imul rdi, r10
    rdi = v4056;

    // 0x141854411: mov r10, r15
    r10 = v2818;

    // 0x14185441b: mov rcx, r10
    rcx = v4088;

    // 0x141854422: mov r11, r10
    r11 = v4088;

    // 0x141854462: mov rcx, r15
    rcx = v4172;

    // 0x141854469: mov rsi, r15
    rsi = v4172;

    // 0x141854480: add rdi, rax
    rdi = v4064;

    // 0x141854486: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2673;

    // 0x14185448a: mov r12, qword ptr [rbx + 0x88]
    r12 = v2058;

    // 0x14185449b: mov r8, r12
    r8 = v4244;

    // 0x14185449e: xor r8, rdx
    r8 = t1;

    // 0x1418544a1: imul r8, rdx
    r8 = t2;

    // 0x1418544a5: mov rcx, r8
    rcx = v4257;

    // 0x1418544a8: shr rcx, 0x3c
    rcx = t3;

    // 0x1418544ac: mov rax, r8
    rax = v4257;

    // 0x1418544af: shr rax, 0x20
    rax = t4;

    // 0x1418544b3: shr rax, cl
    rax = t5;

    // 0x1418544d4: sub rsi, r14
    rsi = v4302;

    // 0x1418544d7: mov r11, rsi
    r11 = v4310;

    // 0x1418544da: xor rax, r8
    rax = t6;

    // 0x1418544dd: imul rax, rdx
    rax = t7;

    // 0x1418544eb: mov r8, r12
    r8 = v4244;

    // 0x1418544ee: xor r8, rsi
    r8 = t8;

    // 0x1418544f1: imul r8, rsi
    r8 = t9;

    // 0x1418544f5: mov rcx, r8
    rcx = v4342;

    // 0x1418544f8: shr rcx, 0x3c
    rcx = t10;

    // 0x1418544fc: mov rdx, r8
    rdx = v4342;

    // 0x1418544ff: shr rdx, 0x20
    rdx = t11;

    // 0x141854503: shr rdx, cl
    rdx = t12;

    // 0x141854506: xor rdx, r8
    rdx = t13;

    // 0x141854509: imul rdx, rsi
    rdx = t14;

    // 0x14185450d: xor rax, rdx
    rax = t15;

    // 0x14185451a: xor rsi, rax
    rsi = t16;

    // 0x141854527: mov r8, r12
    r8 = v4244;

    // 0x14185452a: xor r8, rax
    r8 = t17;

    // 0x14185452d: imul r8, rax
    r8 = t18;

    // 0x141854531: mov rcx, r8
    rcx = v4409;

    // 0x141854534: shr rcx, 0x3c
    rcx = t19;

    // 0x141854538: mov r10, r8
    r10 = v4409;

    // 0x14185453b: shr r10, 0x20
    r10 = t20;

    // 0x14185453f: shr r10, cl
    r10 = t21;

    // 0x141854542: xor r10, r8
    r10 = t22;

    // 0x141854545: imul r10, rax
    r10 = t23;

    // 0x141854549: xor r10, rdx
    r10 = t24;

    // 0x141854556: xor rax, r10
    rax = t25;

    // 0x141854559: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2822;

    // 0x14185455d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2866;

    // 0x14185456b: imul r11, rcx
    r11 = v4318;

    // 0x141854573: or rax, rsi
    rax = t26;

    // 0x141854576: sete r15b
    r15 = t27;

    // 0x14185457a: and r15b, r8b
    r15 = t28;

    // 0x141854587: mov rsi, r12
    rsi = v4244;

    // 0x14185458a: xor rsi, rax
    rsi = t29;

    // 0x14185458d: imul rsi, rax
    rsi = t30;

    // 0x141854591: mov rcx, rsi
    rcx = v4531;

    // 0x141854594: shr rcx, 0x3c
    rcx = t31;

    // 0x141854598: mov r8, rsi
    r8 = v4531;

    // 0x14185459b: shr r8, 0x20
    r8 = t32;

    // 0x14185459f: shr r8, cl
    r8 = t33;

    // 0x1418545a2: xor r8, rsi
    r8 = t34;

    // 0x1418545a5: imul r8, rax
    r8 = t35;

    // 0x1418545a9: xor r8, rdx
    r8 = t36;

    // 0x1418545bc: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x1418545c3: mov r8, qword ptr [rbx + 8]
    r8 = v2048;

    // 0x1418545c7: mov rax, qword ptr [rbx + 0x100]
    rax = v2055;

    // 0x1418545d2: mov r10, qword ptr [rbx + 0x198]
    r10 = v2729;

    // 0x1418545d9: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x1418545eb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2920;

    // 0x1418545ef: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3371;

    // 0x1418545f7: sete r11b
    r11 = t37;

    // 0x1418545fb: movzx eax, r15b
    rax = t38;

    // 0x1418545ff: and r11d, eax
    r11 = t39;

    // 0x141854602: or r9, qword ptr [rbp - 0x28]
    r9 = v3728;

    // 0x14185460a: or r9, qword ptr [rbp - 0x58]
    r9 = v4676;

    // 0x14185460e: mov r15, r11
    r15 = v4662;

    // 0x141854611: or r15, qword ptr [rbp - 0x20]
    r15 = t40;

    // 0x141854615: or r9, r13
    r9 = v4683;

    // 0x141854618: or r9, r15
    r9 = t41;

    // 0x141854625: imul rcx, r9
    rcx = t42;

    // 0x141854633: add rax, rcx
    rax = t43;

    // 0x141854636: imul rax, r12
    rax = t44;

    // 0x141854644: xor r12, rsi
    r12 = t45;

    // 0x141854647: imul r12, rsi
    r12 = t46;

    // 0x14185464b: mov rcx, r12
    rcx = v4742;

    // 0x14185464e: shr rcx, 0x3c
    rcx = t47;

    // 0x141854652: mov r9, r12
    r9 = v4742;

    // 0x141854655: shr r9, 0x20
    r9 = t48;

    // 0x141854659: shr r9, cl
    r9 = t49;

    // 0x14185465c: xor r9, r12
    r9 = t50;

    // 0x14185465f: imul r9, rsi
    r9 = t51;

    // 0x141854663: xor r9, rdx
    r9 = t52;

    // 0x141854666: mov rcx, r9
    rcx = v4782;

    // 0x141854669: sub rcx, rdi
    rcx = t53;

    // 0x14185466c: sub rcx, r14
    rcx = v4791;

    // 0x14185466f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4489;

    // 0x141854673: sub rcx, rsi
    rcx = t54;

    // 0x141854680: add rdx, rcx
    rdx = t55;

    // 0x141854683: mov r12, qword ptr [rbp - 0x40]
    r12 = v4595;

    // 0x14185468a: add rdi, r14
    rdi = v4829;

    // 0x14185469d: imul rdx, r11
    rdx = t56;

    // 0x1418546a1: add rcx, rdx
    rcx = t57;

    // 0x1418546a4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4625;

    // 0x1418546a8: add rdi, rcx
    rdi = t58;

    // 0x1418546ae: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2822;

    // 0x1418546b7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4610;

    // 0x1418546bb: sub r8, rsi
    r8 = t59;

    // 0x1418546c4: or rcx, r11
    rcx = v4662;

    // 0x1418546c7: imul r8, rcx
    r8 = t60;

    // 0x1418546cb: add r8, rsi
    r8 = t61;

    // 0x1418546d9: mov rax, qword ptr [rbp - 0x70]
    rax = v2820;

    // 0x1418546dd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3371;

    // 0x1418546e4: imul rax, rcx
    rax = t62;

    // 0x1418546e8: add rax, rdx
    rax = t63;

    // 0x1418546f2: or r13, qword ptr [rbp - 0x28]
    r13 = v4036;

    // 0x141854704: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3806;

    // 0x14185471e: add rdx, rsi
    rdx = v4907;

    // 0x141854721: sub r10, rsi
    r10 = t64;

    // 0x141854732: add r10, rsi
    r10 = v5043;

    // 0x141854735: imul r10, r13
    r10 = v5057;

    // 0x141854739: add rdx, r10
    rdx = t65;

    // 0x14185473c: sub rsi, r10
    rsi = t66;

    // 0x14185473f: imul rsi, r15
    rsi = t67;

    // 0x141854743: add rsi, rdx
    rsi = t68;

    // 0x14185474d: sub r9, rax
    r9 = v4782;

    // 0x14185475a: add rcx, r9
    rcx = t69;

    // 0x14185475d: add rax, r12
    rax = v4827;

    // 0x14185476d: imul rcx, r11
    rcx = t70;

    // 0x141854771: add rdx, rcx
    rdx = t71;

    // 0x141854785: imul rax, r13
    rax = v5167;

    // 0x14185479a: imul rdx, r13
    rdx = v5175;

    // 0x1418547ab: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5189;

    // 0x1418547b3: mov rsi, rdx
    rsi = v5201;

    // 0x1418547c3: imul rdx, r11
    rdx = t72;

    // 0x1418547ca: add rcx, rdx
    rcx = t73;

    // 0x1418547d7: add rax, rcx
    rax = t74;

    // 0x1418547da: add rax, rdi
    rax = t75;

    // 0x1418547dd: mov r12, rbx
    r12 = v4242;

    // 0x1418547e7: pop rbp
    rbp = v2057;

    // 0x1403cfa69: mov rsp, r12
    rsp = v5259;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4937;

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
    rsi = v4729;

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
    rax = v4983;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5089;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cfa79: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee77 = t83;
    *(uint8_t*)0x7fff001fee76 = t84;
    *(uint8_t*)0x7fff001fee75 = t85;
    *(uint8_t*)0x7fff001fee74 = t86;
    *(uint8_t*)0x7fff001fee73 = t87;
    *(uint8_t*)0x7fff001fee72 = t88;
    *(uint8_t*)0x7fff001fee71 = t89;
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
    *(uint8_t*)0x7fff001fee97 = t90;
    *(uint8_t*)0x7fff001fee96 = t91;
    *(uint8_t*)0x7fff001fee95 = t92;
    *(uint8_t*)0x7fff001fee94 = t93;
    *(uint8_t*)0x7fff001fee93 = t94;
    *(uint8_t*)0x7fff001fee92 = t95;
    *(uint8_t*)0x7fff001fee91 = t96;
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
    *(uint8_t*)0x7fff001feecf = t97;
    *(uint8_t*)0x7fff001feece = t98;
    *(uint8_t*)0x7fff001feecd = t99;
    *(uint8_t*)0x7fff001feecc = t100;
    *(uint8_t*)0x7fff001feecb = t101;
    *(uint8_t*)0x7fff001feeca = t102;
    *(uint8_t*)0x7fff001feec9 = t103;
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
    *(uint8_t*)0x7fff001fee27 = t104;
    *(uint8_t*)0x7fff001fee26 = t105;
    *(uint8_t*)0x7fff001fee25 = t106;
    *(uint8_t*)0x7fff001fee24 = t107;
    *(uint8_t*)0x7fff001fee23 = t108;
    *(uint8_t*)0x7fff001fee22 = t109;
    *(uint8_t*)0x7fff001fee21 = t110;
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
    *(uint8_t*)0x7fff001fef2f = t111;
    *(uint8_t*)0x7fff001fef2e = t112;
    *(uint8_t*)0x7fff001fef2d = t113;
    *(uint8_t*)0x7fff001fef2c = t114;
    *(uint8_t*)0x7fff001fef2b = t115;
    *(uint8_t*)0x7fff001fef2a = t116;
    *(uint8_t*)0x7fff001fef29 = t117;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t118;
    *(uint8_t*)0x7fff001fef3e = t119;
    *(uint8_t*)0x7fff001fef3d = t120;
    *(uint8_t*)0x7fff001fef3c = t121;
    *(uint8_t*)0x7fff001fef3b = t122;
    *(uint8_t*)0x7fff001fef3a = t123;
    *(uint8_t*)0x7fff001fef39 = t124;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t125;
    *(uint8_t*)0x7fff001fef46 = t126;
    *(uint8_t*)0x7fff001fef45 = t127;
    *(uint8_t*)0x7fff001fef44 = t128;
    *(uint8_t*)0x7fff001fef43 = t129;
    *(uint8_t*)0x7fff001fef42 = t130;
    *(uint8_t*)0x7fff001fef41 = t131;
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
    *(uint8_t*)0x7fff001fef67 = t132;
    *(uint8_t*)0x7fff001fef66 = t133;
    *(uint8_t*)0x7fff001fef65 = t134;
    *(uint8_t*)0x7fff001fef64 = t135;
    *(uint8_t*)0x7fff001fef63 = t136;
    *(uint8_t*)0x7fff001fef62 = t137;
    *(uint8_t*)0x7fff001fef61 = t138;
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
    *(uint8_t*)0x7fff001fef97 = t139;
    *(uint8_t*)0x7fff001fef96 = t140;
    *(uint8_t*)0x7fff001fef95 = t141;
    *(uint8_t*)0x7fff001fef94 = t142;
    *(uint8_t*)0x7fff001fef93 = t143;
    *(uint8_t*)0x7fff001fef92 = t144;
    *(uint8_t*)0x7fff001fef91 = t145;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t146;
    *(uint8_t*)0x7fff001fef9e = t147;
    *(uint8_t*)0x7fff001fef9d = t148;
    *(uint8_t*)0x7fff001fef9c = t149;
    *(uint8_t*)0x7fff001fef9b = t150;
    *(uint8_t*)0x7fff001fef9a = t151;
    *(uint8_t*)0x7fff001fef99 = t152;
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
    *(uint8_t*)0x7fff001fefb7 = t153;
    *(uint8_t*)0x7fff001fefb6 = t154;
    *(uint8_t*)0x7fff001fefb5 = t155;
    *(uint8_t*)0x7fff001fefb4 = t156;
    *(uint8_t*)0x7fff001fefb3 = t157;
    *(uint8_t*)0x7fff001fefb2 = t158;
    *(uint8_t*)0x7fff001fefb1 = t159;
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

    // 0x14040722f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429dcadc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429dcaea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1429dcaff: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xe8;
    *(uint8_t*)0x7fff001fefe6 = 0x15;
    *(uint8_t*)0x7fff001fefe5 = 0xab;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint8_t*)0x7fff001fefe3 = 0x69;
    *(uint8_t*)0x7fff001fefe2 = 0x8;
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141854012: push rbp
    *(uint8_t*)0x7fff001fee37 = t132;
    *(uint8_t*)0x7fff001fee36 = t133;
    *(uint8_t*)0x7fff001fee35 = t134;
    *(uint8_t*)0x7fff001fee34 = t135;
    *(uint8_t*)0x7fff001fee33 = t136;
    *(uint8_t*)0x7fff001fee32 = t137;
    *(uint8_t*)0x7fff001fee31 = t138;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141854020: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14185403b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xe8;
    *(uint8_t*)0x7fff001fee1e = 0x15;
    *(uint8_t*)0x7fff001fee1d = 0xab;
    *(uint8_t*)0x7fff001fee1c = 0x62;
    *(uint8_t*)0x7fff001fee1b = 0x69;
    *(uint8_t*)0x7fff001fee1a = 0x8;
    *(uint8_t*)0x7fff001fee19 = 0x74;
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x141854049: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x170e6d7e8ef2d421;

    // 0x14185404c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14185405c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x170e6d7e8ef2d422;

    // 0x141854065: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x141854097: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v2920;

    // 0x141854125: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14185412d: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141854170: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141854181: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141854192: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418541a1: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418541ce: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xb4;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xee;
    *(uint8_t*)0x7fff001fee04 = 0x7a;
    *(uint8_t*)0x7fff001fee03 = 0xc7;
    *(uint8_t*)0x7fff001fee02 = 0xc8;
    *(uint8_t*)0x7fff001fee01 = 0xba;
    *(uint64_t*)0x7fff001fee00 = v3371;

    // 0x14185425f: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x1418542b5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x41;
    *(uint8_t*)0x7fff001fedbe = 0xc3;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0x78;
    *(uint8_t*)0x7fff001fedbb = 0xbb;
    *(uint8_t*)0x7fff001fedba = 0xd5;
    *(uint8_t*)0x7fff001fedb9 = 0x5f;
    *(uint64_t*)0x7fff001fedb8 = v3655;

    // 0x1418542de: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x103e1361b28f26a6;

    // 0x1418542fd: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3748;

    // 0x141854315: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3777;

    // 0x141854323: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3806;

    // 0x14185433b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x88084fd76565d41e;

    // 0x1418543ec: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4036;

    // 0x141854446: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3018944f66a3ca7b;

    // 0x141854567: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4476;

    // 0x14185456f: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x50;
    *(uint8_t*)0x7fff001fedee = 0x4f;
    *(uint8_t*)0x7fff001feded = 0x4;
    *(uint8_t*)0x7fff001fedec = 0x4f;
    *(uint8_t*)0x7fff001fedeb = 0xc;
    *(uint8_t*)0x7fff001fedea = 0x5d;
    *(uint8_t*)0x7fff001fede9 = 0xa0;
    *(uint64_t*)0x7fff001fede8 = v4489;

    // 0x1418545b9: cmp r8, rax
    *(bytes<0>*)<sym> = t160;

    // 0x1418545bf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xda;
    *(uint8_t*)0x7fff001fedf6 = 0xb9;
    *(uint8_t*)0x7fff001fedf5 = 0x64;
    *(uint8_t*)0x7fff001fedf4 = 0x39;
    *(uint8_t*)0x7fff001fedf3 = 0x6f;
    *(uint8_t*)0x7fff001fedf2 = 0x3;
    *(uint8_t*)0x7fff001fedf1 = 0xf3;
    *(uint64_t*)0x7fff001fedf0 = v4595;

    // 0x1418545ce: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
    *(uint64_t*)0x7fff001fee20 = v4610;

    // 0x1418545e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v4625;

    // 0x1418545f3: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4642;

    // 0x1418545fb: movzx eax, r15b
    *(bytes<0>*)<sym> = t168;
    *(bytes<0>*)<sym> = t169;

    // 0x1418545ff: and r11d, eax
    *(bytes<0>*)<sym> = t170;

    // 0x1418546ab: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t171;
    *(uint8_t*)0x7fff001fee46 = t172;
    *(uint8_t*)0x7fff001fee45 = t173;
    *(uint8_t*)0x7fff001fee44 = t174;
    *(uint8_t*)0x7fff001fee43 = t175;
    *(uint8_t*)0x7fff001fee42 = t176;
    *(uint8_t*)0x7fff001fee41 = t177;
    *(uint64_t*)0x7fff001fee40 = v4867;

    // 0x1418546ce: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
    *(uint64_t*)0x7fff001fee48 = v4937;

    // 0x1418546d2: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
    *(uint64_t*)0x7fff001feec8 = v4729;

    // 0x1418546eb: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t192;
    *(uint8_t*)0x7fff001fef36 = t193;
    *(uint8_t*)0x7fff001fef35 = t194;
    *(uint8_t*)0x7fff001fef34 = t195;
    *(uint8_t*)0x7fff001fef33 = t196;
    *(uint8_t*)0x7fff001fef32 = t197;
    *(uint8_t*)0x7fff001fef31 = t198;
    *(uint64_t*)0x7fff001fef30 = v4983;

    // 0x141854746: mov qword ptr [rbx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
    *(uint64_t*)0x7fff001fef40 = v5089;

    // 0x141854774: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t206;
    *(uint8_t*)0x7fff001fefde = t207;
    *(uint8_t*)0x7fff001fefdd = t208;
    *(uint8_t*)0x7fff001fefdc = t209;
    *(uint8_t*)0x7fff001fefdb = t210;
    *(uint8_t*)0x7fff001fefda = t211;
    *(uint8_t*)0x7fff001fefd9 = t212;
    *(uint64_t*)0x7fff001fefd8 = v5148;

    // 0x1403cfa6c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x1403cfa71;

    // 0x1403cfa79: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x1403cfa7d;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t213;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t213;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t214;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t214;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t215;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t215;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t216;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t216;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t217;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t217;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t218;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t218;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t219;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t219;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t220;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t220;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t221;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t221;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t222;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t222;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t223;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t223;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t224;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t224;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t225;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t225;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t226;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t226;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t227;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t227;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t228;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t228;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t229;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t229;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t230;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t230;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t231;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t231;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t232;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t232;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t233;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t233;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t234;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t234;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t235;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t235;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t236;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t236;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t237;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t237;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t238;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t238;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t239;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t239;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t240;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t240;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t241;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t241;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t242;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t242;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t243;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t243;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t244;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t244;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t245;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t245;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t246;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t246;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t247;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t247;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t248;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t248;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t249;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t249;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t250;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t250;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t251;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t251;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t252;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t252;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t253;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t253;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t254;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t254;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t255;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t255;
```
