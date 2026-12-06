# Devirtualized pseudocode — chain driver_14049dc2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049dc2f` |
| seed | `0xc1673a4a79f89f00` |
| insns_emulated | `4000` |
| expected_insns | `1029` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627ba26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 983 |
| raw mem_writes | 6860 |
| stmts after lifting | 7843 |
| constant-only writes before fold | 7253 |
| constant-only writes after fold  | 7253 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 6568 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627ba28
```

## CSE common sub-expressions

```
    t1 = (v4456 & v4454)
    t2 = (0x158 + v4308)
    t3 = (v4465 & v4454)
    t4 = (v4308 >> 0x23)
    t5 = zext<?>(v4489)
    t6 = (v4490 << 0x23)
    t7 = (v4498 | v4467)
    t8 = (v4512 - v4505)
    t9 = (v5819 ^ v5815)
   t10 = (v5821 * v5815)
   t11 = (v5832 >> 0x3c)
   t12 = (v5841 >> 0x20)
   t13 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
   t14 = (v5850 ^ v5828)
   t15 = (v5867 * v5815)
   t16 = (v5880 ^ v5878)
   t17 = (v5882 * v5878)
   t18 = (v5893 >> 0x3c)
   t19 = (v5902 >> 0x20)
   t20 = (v5904 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
   t21 = (v5911 ^ v5889)
   t22 = (v5918 * v5878)
   t23 = (v5925 ^ v5874)
   t24 = (v5936 ^ v5929)
   t25 = (v5947 ^ v5945)
   t26 = (v5949 * v5945)
   t27 = (v5960 >> 0x3c)
   t28 = (v5969 >> 0x20)
   t29 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
   t30 = (v5978 ^ v5956)
   t31 = (v5985 * v5945)
   t32 = (v5992 ^ v5874)
   t33 = (v6005 ^ v6003)
   t34 = (v6007 * v6003)
   t35 = (v6018 >> 0x3c)
   t36 = (v6027 >> 0x20)
   t37 = (v6029 >> (zext<64>(extract<7:0>(v6020)) & 0x3f))
   t38 = (v6043 ^ v5996)
   t39 = (v6045 | v5938)
   t40 = (v6036 ^ v6014)
   t41 = (v6059 * v6003)
   t42 = (v6066 ^ v5874)
   t43 = (v6077 ^ v6070)
   t44 = concat(extract<63:8>(v6014), 0x0)
   t45 = (v6079 | v6052)
   t46 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
   t47 = (v6192 ^ v6190)
   t48 = (v6194 * v6190)
   t49 = (v6205 >> 0x3c)
   t50 = (v6214 >> 0x20)
   t51 = (v6216 >> (zext<64>(extract<7:0>(v6207)) & 0x3f))
   t52 = (v6223 ^ v6201)
   t53 = (v6230 * v6190)
   t54 = (v6237 ^ v5874)
   t55 = (v6259 - v5447)
   t56 = (v6261 - v5551)
   t57 = (v6293 + v6285)
   t58 = (v6397 - v5817)
   t59 = concat(extract<63:8>(v6485), 0x1)
   t60 = concat(extract<63:8>(v6485), 0x0)
   t61 = (v7155 - v7162)
   t62 = (v7172 + v7164)
   t63 = (v7162 + v7182)
   t64 = (v7196 - v7186)
   t65 = (v7211 + v7203)
   t66 = -(v7233)
   t67 = (v7249 + v7225)
   t68 = (v7656 - v7626)
   t69 = (v7680 + v7678)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2054)
   t85 = extract<55:48>(v2054)
   t86 = extract<47:40>(v2054)
   t87 = extract<39:32>(v2054)
   t88 = extract<31:24>(v2054)
   t89 = extract<23:16>(v2054)
   t90 = extract<15:8>(v2054)
   t91 = extract<63:56>(v2058)
   t92 = extract<55:48>(v2058)
   t93 = extract<47:40>(v2058)
   t94 = extract<39:32>(v2058)
   t95 = extract<31:24>(v2058)
   t96 = extract<23:16>(v2058)
   t97 = extract<15:8>(v2058)
   t98 = extract<63:56>(v2056)
   t99 = extract<55:48>(v2056)
  t100 = extract<47:40>(v2056)
  t101 = extract<39:32>(v2056)
  t102 = extract<31:24>(v2056)
  t103 = extract<23:16>(v2056)
  t104 = extract<15:8>(v2056)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2053)
  t113 = extract<55:48>(v2053)
  t114 = extract<47:40>(v2053)
  t115 = extract<39:32>(v2053)
  t116 = extract<31:24>(v2053)
  t117 = extract<23:16>(v2053)
  t118 = extract<15:8>(v2053)
  t119 = extract<63:56>(v2055)
  t120 = extract<55:48>(v2055)
  t121 = extract<47:40>(v2055)
  t122 = extract<39:32>(v2055)
  t123 = extract<31:24>(v2055)
  t124 = extract<23:16>(v2055)
  t125 = extract<15:8>(v2055)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2403)
  t134 = extract<55:48>(v2403)
  t135 = extract<47:40>(v2403)
  t136 = extract<39:32>(v2403)
  t137 = extract<31:24>(v2403)
  t138 = extract<23:16>(v2403)
  t139 = extract<15:8>(v2403)
  t140 = extract<63:56>(v2059)
  t141 = extract<55:48>(v2059)
  t142 = extract<47:40>(v2059)
  t143 = extract<39:32>(v2059)
  t144 = extract<31:24>(v2059)
  t145 = extract<23:16>(v2059)
  t146 = extract<15:8>(v2059)
  t147 = extract<63:56>(v2049)
  t148 = extract<55:48>(v2049)
  t149 = extract<47:40>(v2049)
  t150 = extract<39:32>(v2049)
  t151 = extract<31:24>(v2049)
  t152 = extract<23:16>(v2049)
  t153 = extract<15:8>(v2049)
  t154 = extract<63:56>(v4204)
  t155 = extract<55:48>(v4204)
  t156 = extract<47:40>(v4204)
  t157 = extract<39:32>(v4204)
  t158 = extract<31:24>(v4204)
  t159 = extract<23:16>(v4204)
  t160 = extract<15:8>(v4204)
  t161 = extract<63:56>(v4230)
  t162 = extract<55:48>(v4230)
  t163 = extract<47:40>(v4230)
  t164 = extract<39:32>(v4230)
  t165 = extract<31:24>(v4230)
  t166 = extract<23:16>(v4230)
  t167 = extract<15:8>(v4230)
  t168 = extract<63:56>(v4256)
  t169 = extract<55:48>(v4256)
  t170 = extract<47:40>(v4256)
  t171 = extract<39:32>(v4256)
  t172 = extract<31:24>(v4256)
  t173 = extract<23:16>(v4256)
  t174 = extract<15:8>(v4256)
  t175 = extract<63:56>(v4269)
  t176 = extract<55:48>(v4269)
  t177 = extract<47:40>(v4269)
  t178 = extract<39:32>(v4269)
  t179 = extract<31:24>(v4269)
  t180 = extract<23:16>(v4269)
  t181 = extract<15:8>(v4269)
  t182 = (v4467 - v4458)
  t183 = (extract<31:0>(v4474) + zext<?>(v4483))
  t184 = extract<63:56>(v6241)
  t185 = extract<55:48>(v6241)
  t186 = extract<47:40>(v6241)
  t187 = extract<39:32>(v6241)
  t188 = extract<31:24>(v6241)
  t189 = extract<23:16>(v6241)
  t190 = extract<15:8>(v6241)
  t191 = extract<63:56>(v6485)
  t192 = extract<55:48>(v6485)
  t193 = extract<47:40>(v6485)
  t194 = extract<39:32>(v6485)
  t195 = extract<31:24>(v6485)
  t196 = extract<23:16>(v6485)
  t197 = extract<15:8>(v6485)
  t198 = extract<63:56>(v7136)
  t199 = extract<55:48>(v7136)
  t200 = extract<47:40>(v7136)
  t201 = extract<39:32>(v7136)
  t202 = extract<31:24>(v7136)
  t203 = extract<23:16>(v7136)
  t204 = extract<15:8>(v7136)
  t205 = extract<63:56>(v7253)
  t206 = extract<55:48>(v7253)
  t207 = extract<47:40>(v7253)
  t208 = extract<39:32>(v7253)
  t209 = extract<31:24>(v7253)
  t210 = extract<23:16>(v7253)
  t211 = extract<15:8>(v7253)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d3197: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141366d81: mov rbp, rsp
    rbp = v2770;

    // 0x141366d8b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141366dc8: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141366dee: imul r11, rsi
    r11 = v2880;

    // 0x141366e39: imul rax, rdx
    rax = v2963;

    // 0x141366e64: mov rsi, rdx
    rsi = v3017;

    // 0x141366e8b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141366e9d: add r11, rdx
    r11 = v3081;

    // 0x141366ea0: mov rcx, r15
    rcx = v3067;

    // 0x141366eb1: mov rax, rcx
    rax = v3099;

    // 0x141366eb7: mov rdi, rax
    rdi = v3110;

    // 0x141366eba: mov r8, rdx
    r8 = v3111;

    // 0x141366ec7: mov rax, r15
    rax = v3067;

    // 0x141366ee3: add rax, rdi
    rax = v3115;

    // 0x141366ef2: mov r8, rax
    r8 = v3149;

    // 0x141366ef8: add r8, r8
    r8 = v3169;

    // 0x141366efb: lea rcx, [rax + r9]
    rcx = v3165;

    // 0x141366eff: mov rdi, rcx
    rdi = v3184;

    // 0x141366f02: sub rcx, r8
    rcx = v3184;

    // 0x141366f05: mov r8, rax
    r8 = v3149;

    // 0x141366f53: mov rcx, r15
    rcx = v3067;

    // 0x141366f59: mov r13, rcx
    r13 = v3332;

    // 0x141366f5c: mov r14, rcx
    r14 = v3332;

    // 0x141366f6d: mov rcx, rax
    rcx = v3359;

    // 0x141366f82: mov rbx, r12
    rbx = v3383;

    // 0x141366f90: add rbx, r8
    rbx = v3396;

    // 0x141366f93: mov rsi, rbx
    rsi = v3400;

    // 0x141366f96: add rbx, rcx
    rbx = v3365;

    // 0x141366fb3: mov r9, rbx
    r9 = v3410;

    // 0x141366fb9: add r9, r9
    r9 = v3438;

    // 0x141366fbc: add rbx, rcx
    rbx = v3434;

    // 0x141366fbf: mov rdi, rbx
    rdi = v3453;

    // 0x141366fc2: sub rbx, r9
    rbx = v3453;

    // 0x141366fdc: mov r15, r14
    r15 = v3343;

    // 0x141367005: mov r10, rdx
    r10 = v3427;

    // 0x141367054: mov rsi, r14
    rsi = v3343;

    // 0x14136705b: mov rdi, r14
    rdi = v3343;

    // 0x14136706c: mov rax, rdi
    rax = v3724;

    // 0x141367072: mov r8, rax
    r8 = v3735;

    // 0x141367075: mov rcx, rdx
    rcx = v3736;

    // 0x141367081: mov rdi, rbx
    rdi = v3690;

    // 0x141367084: mov r14, qword ptr [rbp - 0x28]
    r14 = v2923;

    // 0x141367088: imul rdi, r14
    rdi = v3761;

    // 0x1413670a6: add rax, r8
    rax = v3740;

    // 0x1413670db: mov rcx, rax
    rcx = v3785;

    // 0x1413670e7: mov r12, rax
    r12 = v3785;

    // 0x14136711b: mov r9, rax
    r9 = v3785;

    // 0x141367188: mov rax, qword ptr [rbp - 0x30]
    rax = v3312;

    // 0x14136719a: add rcx, rax
    rcx = v4169;

    // 0x14136719d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x1413671a4: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1413671ae: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1413671c1: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1413671cf: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x1413671dd: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1413671eb: mov rax, qword ptr [rdx + 0x150]
    rax = v2403;

    // 0x141367215: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x141367234: mov r12, qword ptr [rbp - 0x20]
    r12 = v2792;

    // 0x141367245: mov r8, qword ptr [rbp - 0x80]
    r8 = v2847;

    // 0x141367249: mov rcx, r8
    rcx = v4336;

    // 0x141367282: mov r15, r14
    r15 = v3763;

    // 0x14136728b: imul rdi, rcx
    rdi = v4370;

    // 0x1413672bc: mov rdi, rax
    rdi = v4308;

    // 0x1413672bf: and rdi, rdx
    rdi = t1;

    // 0x1413672c2: lea r8, [rax + 0x158]
    r8 = t2;

    // 0x1413672c9: and r8, rdx
    r8 = t3;

    // 0x1413672cc: shr rax, 0x23
    rax = t4;

    // 0x1413672d3: adc eax, 0
    rax = t5;

    // 0x1413672d6: shl rax, 0x23
    rax = t6;

    // 0x1413672da: or rax, r8
    rax = t7;

    // 0x1413672e4: sub r13, rax
    r13 = t8;

    // 0x1413672e7: imul r13, rcx
    r13 = v4514;

    // 0x1413672f5: mov r14, qword ptr [rbp - 0x10]
    r14 = v3343;

    // 0x1413672f9: mov r8, r14
    r8 = v4528;

    // 0x1413672fc: xor r8, rdx
    r8 = v4526;

    // 0x141367303: mov rcx, r8
    rcx = v4539;

    // 0x14136730a: mov rsi, r8
    rsi = v4539;

    // 0x14136731e: mov r10, r14
    r10 = v4528;

    // 0x141367321: xor r10, r9
    r10 = v4568;

    // 0x141367328: mov rcx, r10
    rcx = v4579;

    // 0x14136732f: mov rdi, r10
    rdi = v4579;

    // 0x141367351: mov r9, r14
    r9 = v4528;

    // 0x141367354: xor r9, r8
    r9 = v4630;

    // 0x14136735b: mov rcx, r9
    rcx = v4641;

    // 0x141367362: mov rdx, r9
    rdx = v4641;

    // 0x141367380: mov r9, r14
    r9 = v4528;

    // 0x141367383: xor r9, r8
    r9 = v4688;

    // 0x14136738a: mov rcx, r9
    rcx = v4699;

    // 0x141367391: mov r10, r9
    r10 = v4699;

    // 0x1413673e8: mov r9, r14
    r9 = v4528;

    // 0x1413673eb: xor r9, r8
    r9 = v4808;

    // 0x1413673f2: mov rcx, r9
    rcx = v4819;

    // 0x1413673f9: mov r10, r9
    r10 = v4819;

    // 0x141367425: mov r8, rsi
    r8 = v4885;

    // 0x141367432: mov rdi, rdx
    rdi = v4883;

    // 0x14136743c: mov rcx, rdi
    rcx = v4900;

    // 0x141367443: mov rax, rdi
    rax = v4900;

    // 0x141367450: mov r9, r8
    r9 = v4929;

    // 0x141367468: mov rdi, rdx
    rdi = v4883;

    // 0x141367472: mov rcx, rdi
    rcx = v4971;

    // 0x141367479: mov r8, rdi
    r8 = v4971;

    // 0x14136749a: mov rbx, rcx
    rbx = v5020;

    // 0x1413674ae: mov rdi, rdx
    rdi = v4883;

    // 0x1413674b8: mov rcx, rdi
    rcx = v5051;

    // 0x1413674bf: mov r8, rdi
    r8 = v5051;

    // 0x1413674f9: mov r10, qword ptr [rbp - 0x70]
    r10 = v2834;

    // 0x14136750e: sub rdi, r11
    rdi = v5157;

    // 0x141367511: imul rdi, rsi
    rdi = v5159;

    // 0x141367515: mov rcx, rbx
    rcx = v5027;

    // 0x14136752f: mov r8, rdx
    r8 = v4883;

    // 0x141367539: mov rcx, r8
    rcx = v5204;

    // 0x141367540: mov r9, r8
    r9 = v5204;

    // 0x14136757b: mov rbx, rsi
    rbx = v5286;

    // 0x141367596: mov rcx, rdx
    rcx = v5315;

    // 0x14136759d: mov r9, rdx
    r9 = v5315;

    // 0x1413675b8: add rdi, r11
    rdi = v5167;

    // 0x1413675bb: mov rax, r9
    rax = v5355;

    // 0x1413675d8: mov r11, qword ptr [rbp - 0x48]
    r11 = v4217;

    // 0x1413675dc: mov rsi, r11
    rsi = v5403;

    // 0x1413675e6: mov rcx, rsi
    rcx = v5414;

    // 0x1413675ed: mov rdx, rsi
    rdx = v5414;

    // 0x1413675fb: add r10, rdi
    r10 = v5373;

    // 0x14136760f: mov rdi, r11
    rdi = v5403;

    // 0x141367619: mov rcx, rdi
    rcx = v5477;

    // 0x141367620: mov rax, rdi
    rax = v5477;

    // 0x141367634: mov r13, r12
    r13 = v4325;

    // 0x14136764e: imul r14, rcx
    r14 = v5530;

    // 0x141367677: mov rsi, r11
    rsi = v5403;

    // 0x141367681: mov rcx, rsi
    rcx = v5597;

    // 0x141367688: mov rdi, rsi
    rdi = v5597;

    // 0x1413676be: mov rsi, r11
    rsi = v5403;

    // 0x1413676c8: mov rcx, rsi
    rcx = v5679;

    // 0x1413676cf: mov rdi, rsi
    rdi = v5679;

    // 0x141367702: mov rsi, r11
    rsi = v5403;

    // 0x14136770c: mov rcx, rsi
    rcx = v5752;

    // 0x141367713: mov rdi, rsi
    rdi = v5752;

    // 0x141367737: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4230;

    // 0x14136773e: mov rbx, r11
    rbx = v5817;

    // 0x141367741: xor rbx, rax
    rbx = t9;

    // 0x141367744: imul rbx, rax
    rbx = t10;

    // 0x141367748: mov rcx, rbx
    rcx = v5828;

    // 0x14136774b: shr rcx, 0x3c
    rcx = t11;

    // 0x14136774f: mov rdx, rbx
    rdx = v5828;

    // 0x141367752: shr rdx, 0x20
    rdx = t12;

    // 0x141367756: shr rdx, cl
    rdx = t13;

    // 0x141367766: xor rdx, rbx
    rdx = t14;

    // 0x141367769: imul rdx, rax
    rdx = t15;

    // 0x141367777: mov rdi, r11
    rdi = v5817;

    // 0x14136777a: xor rdi, rax
    rdi = t16;

    // 0x14136777d: imul rdi, rax
    rdi = t17;

    // 0x141367781: mov rcx, rdi
    rcx = v5889;

    // 0x141367784: shr rcx, 0x3c
    rcx = t18;

    // 0x141367788: mov rbx, rdi
    rbx = v5889;

    // 0x14136778b: shr rbx, 0x20
    rbx = t19;

    // 0x14136778f: shr rbx, cl
    rbx = t20;

    // 0x141367792: xor rbx, rdi
    rbx = t21;

    // 0x141367795: imul rbx, rax
    rbx = t22;

    // 0x141367799: xor rbx, rdx
    rbx = t23;

    // 0x1413677a6: xor rsi, rbx
    rsi = t24;

    // 0x1413677b3: mov r15, r11
    r15 = v5817;

    // 0x1413677b6: xor r15, rbx
    r15 = t25;

    // 0x1413677b9: imul r15, rbx
    r15 = t26;

    // 0x1413677bd: mov rcx, r15
    rcx = v5956;

    // 0x1413677c0: shr rcx, 0x3c
    rcx = t27;

    // 0x1413677c4: mov rdi, r15
    rdi = v5956;

    // 0x1413677c7: shr rdi, 0x20
    rdi = t28;

    // 0x1413677cb: shr rdi, cl
    rdi = t29;

    // 0x1413677ce: xor rdi, r15
    rdi = t30;

    // 0x1413677d1: imul rdi, rbx
    rdi = t31;

    // 0x1413677d5: xor rdi, rdx
    rdi = t32;

    // 0x1413677e2: mov rax, r11
    rax = v5817;

    // 0x1413677e5: xor rax, rbx
    rax = t33;

    // 0x1413677e8: imul rax, rbx
    rax = t34;

    // 0x1413677ec: mov rcx, rax
    rcx = v6014;

    // 0x1413677ef: shr rcx, 0x3c
    rcx = t35;

    // 0x1413677f3: mov r15, rax
    r15 = v6014;

    // 0x1413677f6: shr r15, 0x20
    r15 = t36;

    // 0x1413677fa: shr r15, cl
    r15 = t37;

    // 0x141367807: xor rcx, rdi
    rcx = t38;

    // 0x14136780a: or rcx, rsi
    rcx = t39;

    // 0x14136780d: xor r15, rax
    r15 = t40;

    // 0x141367810: imul r15, rbx
    r15 = t41;

    // 0x141367814: xor r15, rdx
    r15 = t42;

    // 0x141367821: xor rsi, r15
    rsi = t43;

    // 0x141367824: mov al, byte ptr [rbp - 1]
    rax = t44;

    // 0x141367827: and al, byte ptr [rbp - 2]
    rax = t44;

    // 0x14136782a: and al, r8b
    rax = t44;

    // 0x14136783b: mov r8, qword ptr [rbp - 0x38]
    r8 = v3017;

    // 0x141367845: lea rax, [r14 + r9]
    rax = v5551;

    // 0x141367867: or rsi, rcx
    rsi = t45;

    // 0x14136786a: sete r13b
    r13 = t46;

    // 0x141367878: mov rdi, r11
    rdi = v5817;

    // 0x14136787b: xor rdi, rsi
    rdi = t47;

    // 0x14136787e: imul rdi, rsi
    rdi = t48;

    // 0x141367882: mov rcx, rdi
    rcx = v6201;

    // 0x141367885: shr rcx, 0x3c
    rcx = t49;

    // 0x141367889: mov rbx, rdi
    rbx = v6201;

    // 0x14136788c: shr rbx, 0x20
    rbx = t50;

    // 0x141367890: shr rbx, cl
    rbx = t51;

    // 0x141367893: xor rbx, rdi
    rbx = t52;

    // 0x141367896: imul rbx, rsi
    rbx = t53;

    // 0x14136789a: xor rbx, rdx
    rbx = t54;

    // 0x1413678a4: mov rcx, rbx
    rcx = v6241;

    // 0x1413678a7: sub rcx, r10
    rcx = t55;

    // 0x1413678aa: sub rcx, r14
    rcx = t56;

    // 0x1413678ad: sub rcx, r9
    rcx = v6269;

    // 0x1413678b0: sub rcx, r15
    rcx = v6277;

    // 0x1413678bd: add rdx, rcx
    rdx = t57;

    // 0x1413678c7: add rax, r15
    rax = v6303;

    // 0x1413678de: mov rdi, r13
    rdi = v6329;

    // 0x1413678e1: add rcx, rdx
    rcx = v6321;

    // 0x141367903: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4204;

    // 0x14136790a: sub rsi, r11
    rsi = t58;

    // 0x14136791b: mov r15, qword ptr [rbp - 0x50]
    r15 = v5139;

    // 0x141367922: mov r13, qword ptr [rbp - 0x58]
    r13 = v4929;

    // 0x141367929: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5286;

    // 0x14136793a: mov r12, rdi
    r12 = v6340;

    // 0x141367945: add rdx, r11
    rdx = v5817;

    // 0x141367956: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4217;

    // 0x141367967: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4883;

    // 0x14136796e: mov r9, r11
    r9 = v6514;

    // 0x141367978: mov rcx, r9
    rcx = v6525;

    // 0x14136797f: mov r8, r9
    r8 = v6525;

    // 0x1413679a7: mov r9, r11
    r9 = v6514;

    // 0x1413679b1: mov rcx, r9
    rcx = v6586;

    // 0x1413679b8: mov rsi, r9
    rsi = v6586;

    // 0x1413679cc: imul rax, r15
    rax = v6556;

    // 0x1413679d0: mov rdi, rbx
    rdi = v6502;

    // 0x1413679f7: mov r15, r14
    r15 = v6443;

    // 0x1413679fa: add rdi, r8
    rdi = v6639;

    // 0x1413679fd: add r8, rax
    r8 = v6633;

    // 0x141367a00: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6104;

    // 0x141367a04: or rcx, qword ptr [rbp - 0x78]
    rcx = v5538;

    // 0x141367a08: mov r11, qword ptr [rbp - 0x18]
    r11 = v6157;

    // 0x141367a0c: or r11, r12
    r11 = v6468;

    // 0x141367a0f: or r11, rcx
    r11 = v6698;

    // 0x141367a15: imul r8, r11
    r8 = v6721;

    // 0x141367a1c: mov rax, qword ptr [rbp - 0xc8]
    rax = v5262;

    // 0x141367a38: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x141367a3f: mov rax, qword ptr [rbp - 0x60]
    rax = v6342;

    // 0x141367a51: setne dl
    rdx = t59;

    // 0x141367a66: or dl, dil
    rdx = t59;

    // 0x141367a69: and dl, r10b
    rdx = t60;

    // 0x141367a6f: or rdx, r11
    rdx = v6714;

    // 0x141367a72: imul rax, rdx
    rax = v6814;

    // 0x141367a85: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3343;

    // 0x141367a89: mov rax, qword ptr [rbp - 0x30]
    rax = v3312;

    // 0x141367aa2: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x141367aa9: lea r8, [rdi + rax]
    r8 = v6866;

    // 0x141367abd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5139;

    // 0x141367ac1: imul r9, rbx
    r9 = v6914;

    // 0x141367ac8: add r9, rdi
    r9 = v6924;

    // 0x141367ad8: mov r10, rax
    r10 = v6866;

    // 0x141367ae1: mov r13, r10
    r13 = v6955;

    // 0x141367af5: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3690;

    // 0x141367aff: sub rdi, r10
    rdi = v6989;

    // 0x141367b02: imul rdi, rcx
    rdi = v6997;

    // 0x141367b06: mov rax, qword ptr [rbp - 0x100]
    rax = v4133;

    // 0x141367b10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6868;

    // 0x141367b17: add r8, r10
    r8 = v6928;

    // 0x141367b1a: sub rax, r10
    rax = v7011;

    // 0x141367b1d: sub rcx, r10
    rcx = v7021;

    // 0x141367b2e: add r8, rax
    r8 = v7053;

    // 0x141367b31: sub rcx, rax
    rcx = v7069;

    // 0x141367b39: add rcx, r8
    rcx = v7081;

    // 0x141367b4e: imul rcx, rdx
    rcx = v7120;

    // 0x141367b5f: imul rdx, qword ptr [rbp - 0x110]
    rdx = v4256;

    // 0x141367b79: mov r9, r14
    r9 = v6893;

    // 0x141367b7f: mov r8, qword ptr [rbp - 0x118]
    r8 = v4269;

    // 0x141367b86: sub rcx, r8
    rcx = t61;

    // 0x141367b93: add rdx, rcx
    rdx = t62;

    // 0x141367b96: imul rdx, rbx
    rdx = v7174;

    // 0x141367b9a: add r8, rdx
    r8 = t63;

    // 0x141367baa: sub rcx, r8
    rcx = t64;

    // 0x141367bb7: add rdi, rcx
    rdi = t65;

    // 0x141367bbe: add r8, rdi
    r8 = v7186;

    // 0x141367bc1: add rdi, rdx
    rdi = v7182;

    // 0x141367bc4: neg rdi
    rdi = t66;

    // 0x141367bc7: imul rdi, r11
    rdi = v7241;

    // 0x141367bcb: add rdi, r8
    rdi = t67;

    // 0x141367be3: mov r13, qword ptr [rbp - 0x120]
    r13 = v4295;

    // 0x141367bea: sub rax, r13
    rax = v7274;

    // 0x141367bf7: mov r14, qword ptr [rbp - 0x128]
    r14 = v4282;

    // 0x141367bfe: sbb rdi, r14
    rdi = v7291;

    // 0x141367c1e: mov r11, r9
    r11 = v7153;

    // 0x141367c25: mov rax, qword ptr [rbp - 0x70]
    rax = v2834;

    // 0x141367c2c: imul rdx, rax
    rdx = v7315;

    // 0x141367c30: imul rcx, rax
    rcx = v7305;

    // 0x141367c34: add r13, rcx
    r13 = v7347;

    // 0x141367c37: adc r14, rdx
    r14 = v7343;

    // 0x141367c79: add r13, rax
    r13 = v7351;

    // 0x141367c7c: adc r14, r9
    r14 = v7359;

    // 0x141367c7f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3017;

    // 0x141367c86: mov r10, qword ptr [rbp - 0x28]
    r10 = v2923;

    // 0x141367c90: mov r8, rdi
    r8 = v7456;

    // 0x141367ca9: mov r8, qword ptr [rbp - 0x40]
    r8 = v6340;

    // 0x141367cb0: add rax, rcx
    rax = v7347;

    // 0x141367cb3: adc r9, rdx
    r9 = v7343;

    // 0x141367cbb: sbb rcx, r9
    rcx = v7522;

    // 0x141367cc2: mul rdi
    rax = v7529;

    // 0x141367cc5: or rdx, rcx
    rdx = v7545;

    // 0x141367cf5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4764;

    // 0x141367cff: mov r9, rbx
    r9 = v6922;

    // 0x141367d02: imul rcx, rbx
    rcx = v7612;

    // 0x141367d09: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4191;

    // 0x141367d24: mov rax, qword ptr [rbp - 0xb0]
    rax = v6241;

    // 0x141367d2b: sub rax, rcx
    rax = t68;

    // 0x141367d32: sub rax, rsi
    rax = v7658;

    // 0x141367d35: mov rcx, rax
    rcx = v7670;

    // 0x141367d42: add rax, rcx
    rax = t69;

    // 0x141367d45: add rsi, rdx
    rsi = v7636;

    // 0x141367d59: mov rbx, r8
    rbx = v7497;

    // 0x141367d5c: add rcx, rax
    rcx = v7700;

    // 0x141367d67: mov r11, qword ptr [rbp - 0x138]
    r11 = v4243;

    // 0x141367d6e: mov rcx, rdi
    rcx = v7634;

    // 0x141367d9a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4929;

    // 0x141367dba: add rcx, rdx
    rcx = v7788;

    // 0x141367dbd: imul rcx, r9
    rcx = v7790;

    // 0x141367dd5: sub rdx, rsi
    rdx = v7802;

    // 0x141367de5: imul rdi, qword ptr [rbp - 0x78]
    rdi = v7834;

    // 0x141367dff: sub rdx, r8
    rdx = v7846;

    // 0x141367e14: sub rdx, r9
    rdx = v7868;

    // 0x141367e28: add rax, r11
    rax = v7733;

    // 0x141367e2e: add rax, rsi
    rax = v7920;

    // 0x141367e34: add rax, r8
    rax = v7936;

    // 0x141367e37: add rax, r9
    rax = v7944;

    // 0x141367e3a: add rax, r10
    rax = v7952;

    // 0x141367e55: pop rbp
    rbp = v2057;

    // 0x1403e29e5: mov rsp, r12
    rsp = v6766;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6485;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6733;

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
    rax = v7101;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7136;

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
    rbx = v7253;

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

    // 0x1403e29f5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee77 = t77;
    *(uint8_t*)0x7fff001fee76 = t78;
    *(uint8_t*)0x7fff001fee75 = t79;
    *(uint8_t*)0x7fff001fee74 = t80;
    *(uint8_t*)0x7fff001fee73 = t81;
    *(uint8_t*)0x7fff001fee72 = t82;
    *(uint8_t*)0x7fff001fee71 = t83;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t84;
    *(uint8_t*)0x7fff001fee96 = t85;
    *(uint8_t*)0x7fff001fee95 = t86;
    *(uint8_t*)0x7fff001fee94 = t87;
    *(uint8_t*)0x7fff001fee93 = t88;
    *(uint8_t*)0x7fff001fee92 = t89;
    *(uint8_t*)0x7fff001fee91 = t90;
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
    *(uint8_t*)0x7fff001feecf = t91;
    *(uint8_t*)0x7fff001feece = t92;
    *(uint8_t*)0x7fff001feecd = t93;
    *(uint8_t*)0x7fff001feecc = t94;
    *(uint8_t*)0x7fff001feecb = t95;
    *(uint8_t*)0x7fff001feeca = t96;
    *(uint8_t*)0x7fff001feec9 = t97;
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
    *(uint8_t*)0x7fff001fee27 = t98;
    *(uint8_t*)0x7fff001fee26 = t99;
    *(uint8_t*)0x7fff001fee25 = t100;
    *(uint8_t*)0x7fff001fee24 = t101;
    *(uint8_t*)0x7fff001fee23 = t102;
    *(uint8_t*)0x7fff001fee22 = t103;
    *(uint8_t*)0x7fff001fee21 = t104;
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
    *(uint8_t*)0x7fff001fef2f = t105;
    *(uint8_t*)0x7fff001fef2e = t106;
    *(uint8_t*)0x7fff001fef2d = t107;
    *(uint8_t*)0x7fff001fef2c = t108;
    *(uint8_t*)0x7fff001fef2b = t109;
    *(uint8_t*)0x7fff001fef2a = t110;
    *(uint8_t*)0x7fff001fef29 = t111;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t112;
    *(uint8_t*)0x7fff001fef3e = t113;
    *(uint8_t*)0x7fff001fef3d = t114;
    *(uint8_t*)0x7fff001fef3c = t115;
    *(uint8_t*)0x7fff001fef3b = t116;
    *(uint8_t*)0x7fff001fef3a = t117;
    *(uint8_t*)0x7fff001fef39 = t118;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t119;
    *(uint8_t*)0x7fff001fef46 = t120;
    *(uint8_t*)0x7fff001fef45 = t121;
    *(uint8_t*)0x7fff001fef44 = t122;
    *(uint8_t*)0x7fff001fef43 = t123;
    *(uint8_t*)0x7fff001fef42 = t124;
    *(uint8_t*)0x7fff001fef41 = t125;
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
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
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
    *(uint8_t*)0x7fff001fef97 = t133;
    *(uint8_t*)0x7fff001fef96 = t134;
    *(uint8_t*)0x7fff001fef95 = t135;
    *(uint8_t*)0x7fff001fef94 = t136;
    *(uint8_t*)0x7fff001fef93 = t137;
    *(uint8_t*)0x7fff001fef92 = t138;
    *(uint8_t*)0x7fff001fef91 = t139;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t140;
    *(uint8_t*)0x7fff001fef9e = t141;
    *(uint8_t*)0x7fff001fef9d = t142;
    *(uint8_t*)0x7fff001fef9c = t143;
    *(uint8_t*)0x7fff001fef9b = t144;
    *(uint8_t*)0x7fff001fef9a = t145;
    *(uint8_t*)0x7fff001fef99 = t146;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t147;
    *(uint8_t*)0x7fff001fefb6 = t148;
    *(uint8_t*)0x7fff001fefb5 = t149;
    *(uint8_t*)0x7fff001fefb4 = t150;
    *(uint8_t*)0x7fff001fefb3 = t151;
    *(uint8_t*)0x7fff001fefb2 = t152;
    *(uint8_t*)0x7fff001fefb1 = t153;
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

    // 0x14049dc46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d31a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d31b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141366d80: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141366daa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x45acf109a0509791;

    // 0x141366dad: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141366dbd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x45acf109a0509792;

    // 0x141366dc4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2834;

    // 0x141366dda: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2847;

    // 0x141366dfc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x26913afe7bae245;

    // 0x141366dff: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141366e0f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x26913afe7bae246;

    // 0x141366e15: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2923;

    // 0x141366e47: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe82404f15fe74fc1;

    // 0x141366e4a: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x141366e5a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe82404f15fe74fc2;

    // 0x141366e5d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x84;
    *(uint8_t*)0x7fff001fee16 = 0xbf;
    *(uint8_t*)0x7fff001fee15 = 0x1;
    *(uint8_t*)0x7fff001fee14 = 0x23;
    *(uint8_t*)0x7fff001fee13 = 0x21;
    *(uint8_t*)0x7fff001fee12 = 0x7a;
    *(uint8_t*)0x7fff001fee11 = 0x6f;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x141366e67: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3017;

    // 0x141366f2d: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141366f35: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141366f4a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xfe;
    *(uint8_t*)0x7fff001fee06 = 0x35;
    *(uint8_t*)0x7fff001fee05 = 0x73;
    *(uint8_t*)0x7fff001fee04 = 0x3f;
    *(uint8_t*)0x7fff001fee03 = 0x51;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x71;
    *(uint64_t*)0x7fff001fee00 = v3312;

    // 0x141366f74: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141366fce: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136700f: cmp r8, rsi
    *(bytes<0>*)<sym> = v3396;

    // 0x141367016: cmp rdx, rsi
    *(bytes<0>*)<sym> = v3427;

    // 0x141367032: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136704d: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x53;
    *(uint8_t*)0x7fff001fed06 = 0x24;
    *(uint8_t*)0x7fff001fed05 = 0x95;
    *(uint8_t*)0x7fff001fed04 = 0x91;
    *(uint8_t*)0x7fff001fed03 = 0x44;
    *(uint8_t*)0x7fff001fed02 = 0x48;
    *(uint8_t*)0x7fff001fed01 = 0x31;
    *(uint64_t*)0x7fff001fed00 = v3690;

    // 0x141367057: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3343;

    // 0x1413670f8: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413670ff: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x627a36c;

    // 0x14136713a: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136714a: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136715e: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x3411a12;

    // 0x141367181: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x51;
    *(uint8_t*)0x7fff001fed36 = 0x5a;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0xd0;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x27;
    *(uint8_t*)0x7fff001fed31 = 0xa3;
    *(uint64_t*)0x7fff001fed30 = v4133;

    // 0x1413671a7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xa8;
    *(uint8_t*)0x7fff001feda6 = 0x1a;
    *(uint8_t*)0x7fff001feda5 = 0x4e;
    *(uint8_t*)0x7fff001feda4 = 0x67;
    *(uint8_t*)0x7fff001feda3 = 0x4f;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v4191;

    // 0x1413671b2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t154;
    *(uint8_t*)0x7fff001fed4e = t155;
    *(uint8_t*)0x7fff001fed4d = t156;
    *(uint8_t*)0x7fff001fed4c = t157;
    *(uint8_t*)0x7fff001fed4b = t158;
    *(uint8_t*)0x7fff001fed4a = t159;
    *(uint8_t*)0x7fff001fed49 = t160;
    *(uint64_t*)0x7fff001fed48 = v4204;

    // 0x1413671bd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v4217;

    // 0x1413671c8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t161;
    *(uint8_t*)0x7fff001fed66 = t162;
    *(uint8_t*)0x7fff001fed65 = t163;
    *(uint8_t*)0x7fff001fed64 = t164;
    *(uint8_t*)0x7fff001fed63 = t165;
    *(uint8_t*)0x7fff001fed62 = t166;
    *(uint8_t*)0x7fff001fed61 = t167;
    *(uint64_t*)0x7fff001fed60 = v4230;

    // 0x1413671d6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4243;

    // 0x1413671e4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t168;
    *(uint8_t*)0x7fff001fed26 = t169;
    *(uint8_t*)0x7fff001fed25 = t170;
    *(uint8_t*)0x7fff001fed24 = t171;
    *(uint8_t*)0x7fff001fed23 = t172;
    *(uint8_t*)0x7fff001fed22 = t173;
    *(uint8_t*)0x7fff001fed21 = t174;
    *(uint64_t*)0x7fff001fed20 = v4256;

    // 0x1413671f2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t175;
    *(uint8_t*)0x7fff001fed1e = t176;
    *(uint8_t*)0x7fff001fed1d = t177;
    *(uint8_t*)0x7fff001fed1c = t178;
    *(uint8_t*)0x7fff001fed1b = t179;
    *(uint8_t*)0x7fff001fed1a = t180;
    *(uint8_t*)0x7fff001fed19 = t181;
    *(uint64_t*)0x7fff001fed18 = v4269;

    // 0x141367200: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4282;

    // 0x14136720e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4295;

    // 0x141367226: mov qword ptr [rdx + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4181;

    // 0x141367278: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xbc;
    *(uint8_t*)0x7fff001fed3e = 0x16;
    *(uint8_t*)0x7fff001fed3d = 0xca;
    *(uint8_t*)0x7fff001fed3c = 0x60;
    *(uint8_t*)0x7fff001fed3b = 0xa3;
    *(uint8_t*)0x7fff001fed3a = 0xbb;
    *(uint8_t*)0x7fff001fed39 = 0x30;
    *(uint64_t*)0x7fff001fed38 = v4380;

    // 0x1413672ae: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001fed9b = 0xc2;
    *(uint8_t*)0x7fff001fed9a = 0x49;
    *(uint8_t*)0x7fff001fed99 = 0x36;
    *(uint8_t*)0x7fff001fed98 = 0x1c;
    *(uint32_t*)0x7fff001fed98 = 0xc249361c;

    // 0x1413672d0: cmp r8, rdi
    *(bytes<0>*)<sym> = t182;

    // 0x1413672d3: adc eax, 0
    *(bytes<0>*)<sym> = t183;

    // 0x1413673c2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xd9;
    *(uint8_t*)0x7fff001fed2e = 0x25;
    *(uint8_t*)0x7fff001fed2d = 0xa6;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0x71;
    *(uint8_t*)0x7fff001fed2a = 0x58;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v4764;

    // 0x141367419: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3afe73c6d20ef472;

    // 0x141367453: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4929;

    // 0x14136749d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xb1;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0x94;
    *(uint8_t*)0x7fff001fed54 = 0x50;
    *(uint8_t*)0x7fff001fed53 = 0xea;
    *(uint8_t*)0x7fff001fed52 = 0xd;
    *(uint8_t*)0x7fff001fed51 = 0xb4;
    *(uint64_t*)0x7fff001fed50 = v5020;

    // 0x1413674e0: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x8;
    *(uint8_t*)0x7fff001fed5e = 0x2e;
    *(uint8_t*)0x7fff001fed5d = 0xd0;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0x66;
    *(uint8_t*)0x7fff001fed5a = 0x3;
    *(uint8_t*)0x7fff001fed59 = 0x32;
    *(uint64_t*)0x7fff001fed58 = v5100;

    // 0x1413674f2: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0xb8;

    // 0x141367500: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5139;

    // 0x141367528: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xc2;
    *(uint8_t*)0x7fff001fed72 = 0x49;
    *(uint8_t*)0x7fff001fed71 = 0x36;
    *(uint64_t*)0x7fff001fed70 = v4883;

    // 0x141367566: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xd1;
    *(uint8_t*)0x7fff001fed6e = 0x28;
    *(uint8_t*)0x7fff001fed6d = 0x8;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0xbe;
    *(uint8_t*)0x7fff001fed6a = 0x29;
    *(uint8_t*)0x7fff001fed69 = 0x19;
    *(uint64_t*)0x7fff001fed68 = v5262;

    // 0x14136757e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5286;

    // 0x1413675b1: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x32;
    *(uint8_t*)0x7fff001fed46 = 0x8a;
    *(uint8_t*)0x7fff001fed45 = 0xc;
    *(uint8_t*)0x7fff001fed44 = 0xf6;
    *(uint8_t*)0x7fff001fed43 = 0x32;
    *(uint8_t*)0x7fff001fed42 = 0x90;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v5355;

    // 0x14136764a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5538;

    // 0x141367662: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf5;
    *(uint8_t*)0x7fff001fed8e = 0xc8;
    *(uint8_t*)0x7fff001fed8d = 0x4;
    *(uint8_t*)0x7fff001fed8c = 0x4b;
    *(uint8_t*)0x7fff001fed8b = 0xdc;
    *(uint8_t*)0x7fff001fed8a = 0xe3;
    *(uint8_t*)0x7fff001fed89 = 0xa2;
    *(uint64_t*)0x7fff001fed88 = v5564;

    // 0x141367669: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1413676a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6d;
    *(uint8_t*)0x7fff001fed96 = 0x52;
    *(uint8_t*)0x7fff001fed95 = 0x97;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0xc7;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v5646;

    // 0x1413676b0: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1413676f4: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141367833: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6104;

    // 0x14136785c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6157;

    // 0x14136789d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t184;
    *(uint8_t*)0x7fff001fed86 = t185;
    *(uint8_t*)0x7fff001fed85 = t186;
    *(uint8_t*)0x7fff001fed84 = t187;
    *(uint8_t*)0x7fff001fed83 = t188;
    *(uint8_t*)0x7fff001fed82 = t189;
    *(uint8_t*)0x7fff001fed81 = t190;
    *(uint64_t*)0x7fff001fed80 = v6241;

    // 0x1413678e4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb9;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0x2a;
    *(uint8_t*)0x7fff001fedd4 = 0xf9;
    *(uint8_t*)0x7fff001fedd3 = 0x1a;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0xd3;
    *(uint64_t*)0x7fff001fedd0 = v6342;

    // 0x14136793d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6340;

    // 0x141367a43: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0x5d;
    *(uint8_t*)0x7fff001fee45 = 0x2a;
    *(uint8_t*)0x7fff001fee44 = 0xf9;
    *(uint8_t*)0x7fff001fee43 = 0x1a;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v6768;

    // 0x141367a47: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
    *(uint64_t*)0x7fff001fee48 = v6485;

    // 0x141367a4c: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6733;

    // 0x141367a7d: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6845;

    // 0x141367a90: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x1;
    *(uint8_t*)0x7fff001fee26 = 0xca;
    *(uint8_t*)0x7fff001fee25 = 0x8c;
    *(uint8_t*)0x7fff001fee24 = 0xc0;
    *(uint8_t*)0x7fff001fee23 = 0xae;
    *(uint8_t*)0x7fff001fee22 = 0x20;
    *(uint8_t*)0x7fff001fee21 = 0x8e;
    *(uint64_t*)0x7fff001fee20 = v6868;

    // 0x141367b3c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v7101;

    // 0x141367b67: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
    *(uint64_t*)0x7fff001fef40 = v7136;

    // 0x141367bce: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t205;
    *(uint8_t*)0x7fff001fef96 = t206;
    *(uint8_t*)0x7fff001fef95 = t207;
    *(uint8_t*)0x7fff001fef94 = t208;
    *(uint8_t*)0x7fff001fef93 = t209;
    *(uint8_t*)0x7fff001fef92 = t210;
    *(uint8_t*)0x7fff001fef91 = t211;
    *(uint64_t*)0x7fff001fef90 = v7253;

    // 0x141367cce: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7561;

    // 0x141367cd6: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7569;

    // 0x141367d5f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6c;
    *(uint8_t*)0x7fff001fefde = 0x26;
    *(uint8_t*)0x7fff001fefdd = 0x40;
    *(uint8_t*)0x7fff001fefdc = 0x21;
    *(uint8_t*)0x7fff001fefdb = 0x4b;
    *(uint8_t*)0x7fff001fefda = 0xfd;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint64_t*)0x7fff001fefd8 = v7714;

    // 0x141367d88: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x1f;
    *(uint8_t*)0x7fff001fefe6 = 0x58;
    *(uint8_t*)0x7fff001fefe5 = 0xb6;
    *(uint8_t*)0x7fff001fefe4 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0x5e;
    *(uint8_t*)0x7fff001fefe2 = 0x66;
    *(uint8_t*)0x7fff001fefe1 = 0xd;
    *(uint64_t*)0x7fff001fefe0 = v7755;

    // 0x1403e29e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403e29ed;

    // 0x1403e29f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403e29f9;

    // 0x515a08d09627ba26: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0xa8;
```
