# Devirtualized pseudocode — chain driver_140458b72

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140458b72` |
| seed | `0x98c7b76c7d41b16a` |
| insns_emulated | `4000` |
| expected_insns | `2423` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141d7cdc4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3595 |
| raw mem_writes | 3536 |
| stmts after lifting | 7131 |
| constant-only writes before fold | 5379 |
| constant-only writes after fold  | 5379 |
| byte-stores coalesced | 363 |
| stmts killed by DCE | 4339 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5d31120b9c0155c0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fec80
   rip = 0x141d7cdc7
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3034 + v2055)
    t3 = (v3234 + v2979)
    t4 = (v3547 * v3130)
    t5 = (v3534 + v3549)
    t6 = (v3553 & v3536)
    t7 = (v3549 >> 0x21)
    t8 = zext<?>(v3584)
    t9 = (v3585 << 0x21)
   t10 = (v3593 | v3555)
   t11 = (v3607 - v3600)
   t12 = (v6913 * v6915)
   t13 = (v6976 * v6974)
   t14 = (v6978 + v6917)
   t15 = (v7001 * v6915)
   t16 = (v7003 + v6994)
   t17 = (v6970 * v6911)
   t18 = (v7019 + v7007)
   t19 = (v7029 * v6974)
   t20 = (v7021 + v7015)
   t21 = (v7031 + v7015)
   t22 = (v7301 * v7303)
   t23 = (v7433 * v7435)
   t24 = (v7435 - v7424)
   t25 = (v7441 + v7449)
   t26 = (v7465 - v7424)
   t27 = (v7473 + v7449)
   t28 = (v7564 - v7568)
   t29 = (v7586 - v7568)
   t30 = (v7733 - v7726)
   t31 = (v7743 + v7735)
   t32 = (v7801 + v3038)
   t33 = (v8554 * v8556)
   t34 = (v8556 + v8562)
   t35 = (v8558 + v8562)
   t36 = (v8564 + v8612)
   t37 = (v8572 + v8643)
   t38 = (v8763 - v8759)
   t39 = (v8779 + v8771)
   t40 = (v8749 - v8759)
   t41 = (v9461 + v7640)
   t42 = (v12793 * v12795)
   t43 = (v12801 * v12795)
   t44 = (v12789 + v12795)
   t45 = (v12797 + v12838)
   t46 = (v12803 + v12838)
   t47 = (v13175 - v13168)
   t48 = (v14847 - v14849)
   t49 = extract<63:56>(v2048)
   t50 = extract<55:48>(v2048)
   t51 = extract<47:40>(v2048)
   t52 = extract<39:32>(v2048)
   t53 = extract<31:24>(v2048)
   t54 = extract<23:16>(v2048)
   t55 = extract<15:8>(v2048)
   t56 = extract<63:56>(v2050)
   t57 = extract<55:48>(v2050)
   t58 = extract<47:40>(v2050)
   t59 = extract<39:32>(v2050)
   t60 = extract<31:24>(v2050)
   t61 = extract<23:16>(v2050)
   t62 = extract<15:8>(v2050)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2058)
   t71 = extract<55:48>(v2058)
   t72 = extract<47:40>(v2058)
   t73 = extract<39:32>(v2058)
   t74 = extract<31:24>(v2058)
   t75 = extract<23:16>(v2058)
   t76 = extract<15:8>(v2058)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2055)
   t99 = extract<55:48>(v2055)
  t100 = extract<47:40>(v2055)
  t101 = extract<39:32>(v2055)
  t102 = extract<31:24>(v2055)
  t103 = extract<23:16>(v2055)
  t104 = extract<15:8>(v2055)
  t105 = extract<63:56>(v2057)
  t106 = extract<55:48>(v2057)
  t107 = extract<47:40>(v2057)
  t108 = extract<39:32>(v2057)
  t109 = extract<31:24>(v2057)
  t110 = extract<23:16>(v2057)
  t111 = extract<15:8>(v2057)
  t112 = extract<63:56>(v2403)
  t113 = extract<55:48>(v2403)
  t114 = extract<47:40>(v2403)
  t115 = extract<39:32>(v2403)
  t116 = extract<31:24>(v2403)
  t117 = extract<23:16>(v2403)
  t118 = extract<15:8>(v2403)
  t119 = extract<63:56>(v2059)
  t120 = extract<55:48>(v2059)
  t121 = extract<47:40>(v2059)
  t122 = extract<39:32>(v2059)
  t123 = extract<31:24>(v2059)
  t124 = extract<23:16>(v2059)
  t125 = extract<15:8>(v2059)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v3038)
  t134 = extract<55:48>(v3038)
  t135 = extract<47:40>(v3038)
  t136 = extract<39:32>(v3038)
  t137 = extract<31:24>(v3038)
  t138 = extract<23:16>(v3038)
  t139 = extract<15:8>(v3038)
  t140 = extract<63:56>(v3078)
  t141 = extract<55:48>(v3078)
  t142 = extract<47:40>(v3078)
  t143 = extract<39:32>(v3078)
  t144 = extract<31:24>(v3078)
  t145 = extract<23:16>(v3078)
  t146 = extract<15:8>(v3078)
  t147 = extract<63:56>(v3104)
  t148 = extract<55:48>(v3104)
  t149 = extract<47:40>(v3104)
  t150 = extract<39:32>(v3104)
  t151 = extract<31:24>(v3104)
  t152 = extract<23:16>(v3104)
  t153 = extract<15:8>(v3104)
  t154 = extract<63:56>(v3117)
  t155 = extract<55:48>(v3117)
  t156 = extract<47:40>(v3117)
  t157 = extract<39:32>(v3117)
  t158 = extract<31:24>(v3117)
  t159 = extract<23:16>(v3117)
  t160 = extract<15:8>(v3117)
  t161 = extract<63:56>(v3130)
  t162 = extract<55:48>(v3130)
  t163 = extract<47:40>(v3130)
  t164 = extract<39:32>(v3130)
  t165 = extract<31:24>(v3130)
  t166 = extract<23:16>(v3130)
  t167 = extract<15:8>(v3130)
  t168 = extract<63:56>(v3156)
  t169 = extract<55:48>(v3156)
  t170 = extract<47:40>(v3156)
  t171 = extract<39:32>(v3156)
  t172 = extract<31:24>(v3156)
  t173 = extract<23:16>(v3156)
  t174 = extract<15:8>(v3156)
  t175 = extract<63:56>(v3182)
  t176 = extract<55:48>(v3182)
  t177 = extract<47:40>(v3182)
  t178 = extract<39:32>(v3182)
  t179 = extract<31:24>(v3182)
  t180 = extract<23:16>(v3182)
  t181 = extract<15:8>(v3182)
  t182 = extract<63:56>(v3208)
  t183 = extract<55:48>(v3208)
  t184 = extract<47:40>(v3208)
  t185 = extract<39:32>(v3208)
  t186 = extract<31:24>(v3208)
  t187 = extract<23:16>(v3208)
  t188 = extract<15:8>(v3208)
  t189 = extract<63:56>(v3221)
  t190 = extract<55:48>(v3221)
  t191 = extract<47:40>(v3221)
  t192 = extract<39:32>(v3221)
  t193 = extract<31:24>(v3221)
  t194 = extract<23:16>(v3221)
  t195 = extract<15:8>(v3221)
  t196 = extract<63:56>(v3276)
  t197 = extract<55:48>(v3276)
  t198 = extract<47:40>(v3276)
  t199 = extract<39:32>(v3276)
  t200 = extract<31:24>(v3276)
  t201 = extract<23:16>(v3276)
  t202 = extract<15:8>(v3276)
  t203 = (v3555 - v3540)
  t204 = (extract<31:0>(v3569) + zext<?>(v3578))
  t205 = extract<63:56>(v7099)
  t206 = extract<55:48>(v7099)
  t207 = extract<47:40>(v7099)
  t208 = extract<39:32>(v7099)
  t209 = extract<31:24>(v7099)
  t210 = extract<23:16>(v7099)
  t211 = extract<15:8>(v7099)
  t212 = extract<63:56>(v8281)
  t213 = extract<55:48>(v8281)
  t214 = extract<47:40>(v8281)
  t215 = extract<39:32>(v8281)
  t216 = extract<31:24>(v8281)
  t217 = extract<23:16>(v8281)
  t218 = extract<15:8>(v8281)
  t219 = extract<63:56>(v7640)
  t220 = extract<55:48>(v7640)
  t221 = extract<47:40>(v7640)
  t222 = extract<39:32>(v7640)
  t223 = extract<31:24>(v7640)
  t224 = extract<23:16>(v7640)
  t225 = extract<15:8>(v7640)
  t226 = extract<63:56>(v8827)
  t227 = extract<55:48>(v8827)
  t228 = extract<47:40>(v8827)
  t229 = extract<39:32>(v8827)
  t230 = extract<31:24>(v8827)
  t231 = extract<23:16>(v8827)
  t232 = extract<15:8>(v8827)
  t233 = extract<63:56>(v9228)
  t234 = extract<55:48>(v9228)
  t235 = extract<47:40>(v9228)
  t236 = extract<39:32>(v9228)
  t237 = extract<31:24>(v9228)
  t238 = extract<23:16>(v9228)
  t239 = extract<15:8>(v9228)
  t240 = extract<63:56>(v9476)
  t241 = extract<55:48>(v9476)
  t242 = extract<47:40>(v9476)
  t243 = extract<39:32>(v9476)
  t244 = extract<31:24>(v9476)
  t245 = extract<23:16>(v9476)
  t246 = extract<15:8>(v9476)
  t247 = extract<63:56>(v9508)
  t248 = extract<55:48>(v9508)
  t249 = extract<47:40>(v9508)
  t250 = extract<39:32>(v9508)
  t251 = extract<31:24>(v9508)
  t252 = extract<23:16>(v9508)
  t253 = extract<15:8>(v9508)
  t254 = extract<63:56>(v9521)
  t255 = extract<55:48>(v9521)
  t256 = extract<47:40>(v9521)
  t257 = extract<39:32>(v9521)
  t258 = extract<31:24>(v9521)
  t259 = extract<23:16>(v9521)
  t260 = extract<15:8>(v9521)
  t261 = extract<63:56>(v9677)
  t262 = extract<55:48>(v9677)
  t263 = extract<47:40>(v9677)
  t264 = extract<39:32>(v9677)
  t265 = extract<31:24>(v9677)
  t266 = extract<23:16>(v9677)
  t267 = extract<15:8>(v9677)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ad909: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14232ab35: mov rbp, rsp
    rbp = v2770;

    // 0x14232ab3f: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14232ab47: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14232ab6a: mov rax, r14
    rax = v2818;

    // 0x14232ab70: mov r10, rsi
    r10 = v2809;

    // 0x14232ab84: mov r9, rax
    r9 = v2851;

    // 0x14232ab9e: mov rdi, rsi
    rdi = v2889;

    // 0x14232aba5: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14232abd8: setb bl
    rbx = t1;

    // 0x14232abf9: mov rsi, rcx
    rsi = v2971;

    // 0x14232ac0e: mov rcx, r9
    rcx = v2859;

    // 0x14232ac11: imul rcx, rax
    rcx = v3014;

    // 0x14232ac1f: mov r9, r15
    r9 = v2792;

    // 0x14232ac33: add rax, qword ptr [r12 + 0x100]
    rax = t2;

    // 0x14232ac45: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14232ac50: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14232ac65: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14232ac6e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14232ac7a: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x14232ac89: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14232ac95: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14232acb3: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14232acd1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14232ace0: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14232acef: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14232acfa: mov r10, rdi
    r10 = v3057;

    // 0x14232ad15: add r8, rsi
    r8 = t3;

    // 0x14232ada0: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2794;

    // 0x14232adbe: mov r15, qword ptr [rbp - 0x38]
    r15 = v3001;

    // 0x14232adc2: imul rax, r15
    rax = v3510;

    // 0x14232ade1: mov rsi, rcx
    rsi = v3534;

    // 0x14232adf1: imul rax, r11
    rax = t4;

    // 0x14232adf5: lea rdx, [rcx + rax]
    rdx = t5;

    // 0x14232adf9: and rdx, r12
    rdx = t6;

    // 0x14232ae00: shr rax, 0x21
    rax = t7;

    // 0x14232ae07: adc eax, ecx
    rax = t8;

    // 0x14232ae09: shl rax, 0x21
    rax = t9;

    // 0x14232ae0d: or rax, rdx
    rax = t10;

    // 0x14232ae17: sub rdx, rax
    rdx = t11;

    // 0x14232ae1a: imul rdx, r15
    rdx = v3609;

    // 0x14232ae61: imul rax, r15
    rax = v3708;

    // 0x14232ae65: mov r13, r15
    r13 = v3518;

    // 0x14232ae68: mov r15, r9
    r15 = v3022;

    // 0x14232aea5: mov rsi, rdi
    rsi = v3807;

    // 0x14232aec8: mov r15, r14
    r15 = v3871;

    // 0x14232aeee: mov rax, rdi
    rax = v3901;

    // 0x14232aef4: mov rbx, rdi
    rbx = v3901;

    // 0x14232aefd: mov rdx, rdi
    rdx = v3901;

    // 0x14232af3d: mov rsi, rdx
    rsi = v3999;

    // 0x14232af47: mov rcx, rsi
    rcx = v4047;

    // 0x14232af4e: mov r12, rsi
    r12 = v4047;

    // 0x14232af6f: mov rsi, rdx
    rsi = v3999;

    // 0x14232af79: mov rcx, rsi
    rcx = v4112;

    // 0x14232af80: mov r8, rsi
    r8 = v4112;

    // 0x14232af9e: mov r11, rdx
    r11 = v3999;

    // 0x14232afa8: mov rcx, r11
    rcx = v4170;

    // 0x14232afaf: mov rax, r11
    rax = v4170;

    // 0x14232afe1: mov rcx, rdx
    rcx = v4235;

    // 0x14232afe8: mov r11, rdx
    r11 = v4235;

    // 0x14232b033: mov rax, qword ptr [rbp - 0x20]
    rax = v2851;

    // 0x14232b037: sub rax, r15
    rax = v4354;

    // 0x14232b03a: imul rax, r13
    rax = v4356;

    // 0x14232b03e: add r15, qword ptr [rbp - 0x58]
    r15 = v3057;

    // 0x14232b05b: mov r12, qword ptr [rbp - 0x68]
    r12 = v2794;

    // 0x14232b062: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2904;

    // 0x14232b080: add rcx, r14
    rcx = v4428;

    // 0x14232b083: mov r14, qword ptr [rbp - 0x10]
    r14 = v2934;

    // 0x14232b095: sub rdx, rcx
    rdx = v4456;

    // 0x14232b098: mov rdi, rdx
    rdi = v4464;

    // 0x14232b0a8: add rcx, rax
    rcx = v4410;

    // 0x14232b0ab: mov r13, qword ptr [rbp - 0x30]
    r13 = v2889;

    // 0x14232b0b3: add rcx, rdx
    rcx = v4484;

    // 0x14232b0e4: mov rcx, rdx
    rcx = v4508;

    // 0x14232b0f7: mov r8, rdx
    r8 = v4508;

    // 0x14232b0fa: mov r10, rdx
    r10 = v4508;

    // 0x14232b107: mov rdx, rax
    rdx = v4542;

    // 0x14232b125: mov r8, r10
    r8 = v4557;

    // 0x14232b160: mov rcx, r11
    rcx = v4626;

    // 0x14232b173: mov rsi, rcx
    rsi = v4737;

    // 0x14232b176: mov r11, rcx
    r11 = v4737;

    // 0x14232b180: mov rcx, rsi
    rcx = v4757;

    // 0x14232b187: mov r9, rsi
    r9 = v4757;

    // 0x14232b18e: shr r9, cl
    r9 = v4772;

    // 0x14232b19b: mov r8, r11
    r8 = v4748;

    // 0x14232b1a5: mov rcx, r8
    rcx = v4797;

    // 0x14232b1ac: mov rax, r8
    rax = v4797;

    // 0x14232b1ce: mov rdi, r11
    rdi = v4748;

    // 0x14232b1d8: mov rcx, rdi
    rcx = v4859;

    // 0x14232b1df: mov rdx, rdi
    rdx = v4859;

    // 0x14232b1fd: mov rdi, r11
    rdi = v4748;

    // 0x14232b20e: mov rcx, rdi
    rcx = v4928;

    // 0x14232b215: mov r8, rdi
    r8 = v4928;

    // 0x14232b26d: mov r8, r11
    r8 = v4748;

    // 0x14232b277: mov rcx, r8
    rcx = v5048;

    // 0x14232b27e: mov r9, r8
    r9 = v5048;

    // 0x14232b2a4: mov r9, rcx
    r9 = v5112;

    // 0x14232b2b1: mov r8, r10
    r8 = v4557;

    // 0x14232b2b4: xor r8, rdi
    r8 = v5116;

    // 0x14232b2bb: mov rcx, r8
    rcx = v5127;

    // 0x14232b2c2: mov rax, r8
    rax = v5127;

    // 0x14232b2e4: mov rdi, r10
    rdi = v4557;

    // 0x14232b2e7: xor rdi, rsi
    rdi = v5185;

    // 0x14232b2ee: mov rcx, rdi
    rcx = v5196;

    // 0x14232b2f5: mov r8, rdi
    r8 = v5196;

    // 0x14232b32d: mov r8, r10
    r8 = v4557;

    // 0x14232b330: xor r8, rsi
    r8 = v5276;

    // 0x14232b337: mov rcx, r8
    rcx = v5287;

    // 0x14232b33e: mov r9, r8
    r9 = v5287;

    // 0x14232b37c: mov r8, r10
    r8 = v4557;

    // 0x14232b37f: xor r8, rdi
    r8 = v5379;

    // 0x14232b386: mov rcx, r8
    rcx = v5390;

    // 0x14232b38d: mov r9, r8
    r9 = v5390;

    // 0x14232b3c2: mov r9, rcx
    r9 = v5471;

    // 0x14232b3d6: mov rdi, r10
    rdi = v4557;

    // 0x14232b3d9: xor rdi, rsi
    rdi = v5491;

    // 0x14232b3e0: mov rcx, rdi
    rcx = v5502;

    // 0x14232b3e7: mov r8, rdi
    r8 = v5502;

    // 0x14232b402: mov rax, r8
    rax = v5542;

    // 0x14232b405: sub rax, rdx
    rax = v5560;

    // 0x14232b423: mov rdi, r10
    rdi = v4557;

    // 0x14232b426: xor rdi, rax
    rdi = v5584;

    // 0x14232b42d: mov rcx, rdi
    rcx = v5595;

    // 0x14232b434: mov rsi, rdi
    rsi = v5595;

    // 0x14232b43e: add r11, rdx
    r11 = v5236;

    // 0x14232b452: mov rdx, r10
    rdx = v4557;

    // 0x14232b455: xor rdx, rax
    rdx = v5643;

    // 0x14232b45c: mov rcx, rdx
    rcx = v5654;

    // 0x14232b463: mov rdi, rdx
    rdi = v5654;

    // 0x14232b48e: mov rdi, r10
    rdi = v4557;

    // 0x14232b491: xor rdi, rdx
    rdi = v5710;

    // 0x14232b498: mov rcx, rdi
    rcx = v5721;

    // 0x14232b49f: mov r8, rdi
    r8 = v5721;

    // 0x14232b4c3: mov rdi, r14
    rdi = v4448;

    // 0x14232b4d6: sub r9, r11
    r9 = v5799;

    // 0x14232b4ff: sub r12, rbx
    r12 = v5843;

    // 0x14232b516: mov r15, r10
    r15 = v4557;

    // 0x14232b520: mov r8, r10
    r8 = v4557;

    // 0x14232b523: xor r8, rdi
    r8 = v5866;

    // 0x14232b52a: mov rcx, r8
    rcx = v5890;

    // 0x14232b531: mov r10, r8
    r10 = v5890;

    // 0x14232b564: mov r8, r15
    r8 = v5868;

    // 0x14232b567: xor r8, rdi
    r8 = v5963;

    // 0x14232b56e: mov rcx, r8
    rcx = v5974;

    // 0x14232b575: mov r14, r8
    r14 = v5974;

    // 0x14232b59c: mov rax, r14
    rax = v6034;

    // 0x14232b59f: sub rax, r11
    rax = v6052;

    // 0x14232b5a2: sub rax, r9
    rax = v6054;

    // 0x14232b5a5: sub rax, r12
    rax = v6062;

    // 0x14232b5b5: mov r8, rcx
    r8 = v6080;

    // 0x14232b5c2: mov r15, qword ptr [rbp - 0x18]
    r15 = v3143;

    // 0x14232b5c6: mov rdi, r15
    rdi = v6092;

    // 0x14232b5c9: xor rdi, rsi
    rdi = v6090;

    // 0x14232b5d0: mov rcx, rdi
    rcx = v6103;

    // 0x14232b5d7: mov rax, rdi
    rax = v6103;

    // 0x14232b5ee: mov r14, r15
    r14 = v6092;

    // 0x14232b5f1: xor r14, r10
    r14 = v6139;

    // 0x14232b5f8: mov rcx, r14
    rcx = v6150;

    // 0x14232b5ff: mov rdi, r14
    rdi = v6150;

    // 0x14232b621: mov r10, r15
    r10 = v6092;

    // 0x14232b624: xor r10, rsi
    r10 = v6201;

    // 0x14232b62b: mov rcx, r10
    rcx = v6212;

    // 0x14232b632: mov r14, r10
    r14 = v6212;

    // 0x14232b66d: mov r10, r15
    r10 = v6092;

    // 0x14232b670: xor r10, rdi
    r10 = v6284;

    // 0x14232b677: mov rcx, r10
    rcx = v6295;

    // 0x14232b67e: mov r14, r10
    r14 = v6295;

    // 0x14232b69f: mov rcx, r8
    rcx = v6088;

    // 0x14232b6b8: add r14, rbx
    r14 = v5841;

    // 0x14232b6c5: mov rdx, r15
    rdx = v6092;

    // 0x14232b6c8: xor rdx, rsi
    rdx = v6394;

    // 0x14232b6cf: mov rcx, rdx
    rcx = v6405;

    // 0x14232b6d6: mov rax, rdx
    rax = v6405;

    // 0x14232b6dd: shr rax, cl
    rax = v6420;

    // 0x14232b6ed: mov r10, r15
    r10 = v6092;

    // 0x14232b6f0: xor r10, rdi
    r10 = v6441;

    // 0x14232b6f7: mov rcx, r10
    rcx = v6452;

    // 0x14232b6fe: mov rdx, r10
    rdx = v6452;

    // 0x14232b720: mov rdi, r15
    rdi = v6092;

    // 0x14232b723: xor rdi, rsi
    rdi = v6503;

    // 0x14232b72a: mov rcx, rdi
    rcx = v6514;

    // 0x14232b731: mov r10, rdi
    r10 = v6514;

    // 0x14232b75f: or rax, rcx
    rax = v6545;

    // 0x14232b76c: mov rdi, r15
    rdi = v6092;

    // 0x14232b76f: xor rdi, rsi
    rdi = v6586;

    // 0x14232b776: mov rcx, rdi
    rcx = v6597;

    // 0x14232b77d: mov r10, rdi
    r10 = v6597;

    // 0x14232b7ab: sub rsi, r14
    rsi = v6660;

    // 0x14232b7b2: mov rbx, r8
    rbx = v6653;

    // 0x14232b7b5: or rcx, rax
    rcx = v6579;

    // 0x14232b7c3: mov rdi, rax
    rdi = v6687;

    // 0x14232b7d5: mov rax, r15
    rax = v6092;

    // 0x14232b7d8: add rcx, r15
    rcx = v6698;

    // 0x14232b7e9: xor rax, r10
    rax = v6723;

    // 0x14232b7f0: mov rcx, rax
    rcx = v6732;

    // 0x14232b7f7: mov r8, rax
    r8 = v6732;

    // 0x14232b812: mov rax, r8
    rax = v6772;

    // 0x14232b815: sub rax, r11
    rax = v6790;

    // 0x14232b818: sub rax, r9
    rax = v6792;

    // 0x14232b81b: sub rax, r12
    rax = v6800;

    // 0x14232b81e: sub rax, qword ptr [rbp - 0x28]
    rax = v6808;

    // 0x14232b822: sub rax, rsi
    rax = v6816;

    // 0x14232b832: add r14, qword ptr [rbp - 0xd0]
    r14 = v3065;

    // 0x14232b839: add r14, rsi
    r14 = v6842;

    // 0x14232b83c: mov r11, rdi
    r11 = v6694;

    // 0x14232b850: add r14, rcx
    r14 = v6866;

    // 0x14232b857: mov rax, qword ptr [rbp - 0x48]
    rax = v5454;

    // 0x14232b85f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5263;

    // 0x14232b874: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3078;

    // 0x14232b87b: imul rdx, rdi
    rdx = t12;

    // 0x14232b87f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5828;

    // 0x14232b886: mov rsi, r13
    rsi = v6921;

    // 0x14232b889: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6005;

    // 0x14232b890: or rsi, r14
    rsi = v6925;

    // 0x14232b897: or rsi, qword ptr [rbp - 0x20]
    rsi = v5781;

    // 0x14232b89f: or rcx, rsi
    rcx = v6904;

    // 0x14232b8a2: imul rcx, rdi
    rcx = v6915;

    // 0x14232b8b0: mov r8, rcx
    r8 = v6970;

    // 0x14232b8b3: imul r8, rsi
    r8 = t13;

    // 0x14232b8b7: add r8, rdx
    r8 = t14;

    // 0x14232b8c4: mov r10, qword ptr [rbp - 0x68]
    r10 = v2794;

    // 0x14232b8cf: imul r9, rdi
    r9 = t15;

    // 0x14232b8d3: add r9, rdx
    r9 = t16;

    // 0x14232b8d6: imul rcx, rax
    rcx = t17;

    // 0x14232b8e4: add rax, r9
    rax = t18;

    // 0x14232b8e7: mov rdx, rdi
    rdx = v6915;

    // 0x14232b8ea: imul rdx, rsi
    rdx = t19;

    // 0x14232b8ee: add rax, rcx
    rax = t20;

    // 0x14232b8f1: add rdx, rcx
    rdx = t21;

    // 0x14232b8ff: add r8, rax
    r8 = v6982;

    // 0x14232b902: sub rdx, rax
    rdx = v7043;

    // 0x14232b909: mov r15, r11
    r15 = v6858;

    // 0x14232b913: add rdx, r8
    rdx = v7066;

    // 0x14232b927: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3022;

    // 0x14232b939: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3091;

    // 0x14232b954: mov r12, qword ptr [rbp - 0x38]
    r12 = v5156;

    // 0x14232b958: mov rdx, r12
    rdx = v7160;

    // 0x14232b95f: sub rcx, rdx
    rcx = v7130;

    // 0x14232b973: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5471;

    // 0x14232b97e: sub rsi, rax
    rsi = v7144;

    // 0x14232b981: sub rsi, rdx
    rsi = v7196;

    // 0x14232b984: add rdx, rcx
    rdx = v7186;

    // 0x14232b987: add rdx, rax
    rdx = v7212;

    // 0x14232b997: mov r11, rbx
    r11 = v6674;

    // 0x14232b99a: or r11, r15
    r11 = v7086;

    // 0x14232b99d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6945;

    // 0x14232b9a1: or rbx, r11
    rbx = v7240;

    // 0x14232b9ac: add rcx, rsi
    rcx = v7230;

    // 0x14232b9bd: mov rsi, r10
    rsi = v6992;

    // 0x14232b9cd: mov r8, qword ptr [rbp - 0x78]
    r8 = v3104;

    // 0x14232b9d1: imul rcx, r8
    rcx = t22;

    // 0x14232b9e2: add rcx, rdx
    rcx = v7305;

    // 0x14232b9e5: add rdx, r8
    rdx = v7303;

    // 0x14232b9ec: sub rdx, rcx
    rdx = v7327;

    // 0x14232b9ef: add rcx, rax
    rcx = v7294;

    // 0x14232b9ff: mov r15, r11
    r15 = v7240;

    // 0x14232ba02: mov r10, qword ptr [rbp - 0x20]
    r10 = v5781;

    // 0x14232ba06: or r15, r10
    r15 = v7367;

    // 0x14232ba09: mov r9, rdi
    r9 = v7190;

    // 0x14232ba0c: or r15, rdi
    r15 = v7190;

    // 0x14232ba0f: or r15, r14
    r15 = v6925;

    // 0x14232ba12: or r15, r13
    r15 = v6921;

    // 0x14232ba19: add rax, rdx
    rax = v7399;

    // 0x14232ba2d: mov rdi, rsi
    rdi = v7292;

    // 0x14232ba3a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3117;

    // 0x14232ba3e: imul rcx, rdx
    rcx = t23;

    // 0x14232ba42: sub rdx, rax
    rdx = t24;

    // 0x14232ba4f: add rdx, rsi
    rdx = t25;

    // 0x14232ba52: mov r8, r12
    r8 = v7160;

    // 0x14232ba59: sub rcx, r8
    rcx = v7437;

    // 0x14232ba5c: sub rcx, rax
    rcx = t26;

    // 0x14232ba5f: add rcx, rsi
    rcx = t27;

    // 0x14232ba66: mov r14, r9
    r14 = v7376;

    // 0x14232ba69: sub rdx, rcx
    rdx = v7451;

    // 0x14232ba6c: sub rdx, r8
    rdx = v7495;

    // 0x14232ba6f: add r8, rax
    r8 = v7424;

    // 0x14232ba72: add r8, rcx
    r8 = v7511;

    // 0x14232ba86: add rax, rdx
    rax = v7529;

    // 0x14232ba97: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3862;

    // 0x14232ba9f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3130;

    // 0x14232baa6: sub rax, rcx
    rax = t28;

    // 0x14232baad: mov rbx, r10
    rbx = v7367;

    // 0x14232babe: sub r9, rcx
    r9 = t29;

    // 0x14232bac1: sub r9, rax
    r9 = v7590;

    // 0x14232bac4: mov r10, qword ptr [rbp - 0x28]
    r10 = v6927;

    // 0x14232bacc: add r9, rax
    r9 = v7578;

    // 0x14232bacf: add rcx, r9
    rcx = v7568;

    // 0x14232bad9: add r9, rcx
    r9 = v7620;

    // 0x14232baf7: or rax, r10
    rax = v7667;

    // 0x14232bafe: or rax, r11
    rax = v7674;

    // 0x14232bb01: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6704;

    // 0x14232bb05: imul rdx, rax
    rdx = v7699;

    // 0x14232bb1d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3156;

    // 0x14232bb24: sub rsi, rcx
    rsi = t30;

    // 0x14232bb31: add rdx, rsi
    rdx = t31;

    // 0x14232bb41: mov rcx, r15
    rcx = v7392;

    // 0x14232bb44: or rcx, r12
    rcx = v7160;

    // 0x14232bb4b: add rsi, rdx
    rsi = v7755;

    // 0x14232bb6e: add rsi, qword ptr [rbp - 0x128]
    rsi = t32;

    // 0x14232bb86: add rcx, rsi
    rcx = v7817;

    // 0x14232bb9f: mov rdx, r14
    rdx = v7493;

    // 0x14232bba2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3169;

    // 0x14232bbbb: add rsi, rdi
    rsi = v7852;

    // 0x14232bbbe: sub rcx, rdi
    rcx = v7846;

    // 0x14232bbcf: add rcx, r8
    rcx = v7872;

    // 0x14232bbd6: add rsi, rcx
    rsi = v7894;

    // 0x14232bbd9: sub r8, rcx
    r8 = v7882;

    // 0x14232bbdc: or r11, r10
    r11 = v7606;

    // 0x14232bbe3: add r11, rsi
    r11 = v7898;

    // 0x14232bbf0: imul rcx, rax
    rcx = v7933;

    // 0x14232bc0b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4748;

    // 0x14232bc12: mov r8, rsi
    r8 = v7951;

    // 0x14232bc1c: mov rcx, r8
    rcx = v7962;

    // 0x14232bc23: mov rdx, r8
    rdx = v7962;

    // 0x14232bc46: mov rcx, rsi
    rcx = v8004;

    // 0x14232bc4d: mov r12, rsi
    r12 = v8004;

    // 0x14232bc54: shr r12, cl
    r12 = v8019;

    // 0x14232bc82: mov rax, qword ptr [rbp - 0xa0]
    rax = v3182;

    // 0x14232bc89: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4557;

    // 0x14232bc90: sub rax, rdx
    rax = v8081;

    // 0x14232bc97: add rax, rdx
    rax = v8083;

    // 0x14232bcab: mov r8, qword ptr [rbp - 0x90]
    r8 = v2904;

    // 0x14232bccc: mov rdx, r8
    rdx = v8118;

    // 0x14232bcd3: mov r12, rcx
    r12 = v8073;

    // 0x14232bcf6: mov r10, r8
    r10 = v8118;

    // 0x14232bd09: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x14232bd10: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6874;

    // 0x14232bd18: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7099;

    // 0x14232bd24: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7271;

    // 0x14232bd2d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7403;

    // 0x14232bd36: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7541;

    // 0x14232bd4a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7705;

    // 0x14232bd56: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7776;

    // 0x14232bd65: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7825;

    // 0x14232bd79: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8097;

    // 0x14232bdd0: mov r9, qword ptr [rbp - 0x38]
    r9 = v5156;

    // 0x14232bdd8: mov rax, qword ptr [rbp - 0x148]
    rax = v3276;

    // 0x14232bddf: sub rax, rcx
    rax = v8501;

    // 0x14232bde6: mov rdx, rax
    rdx = v8511;

    // 0x14232bde9: add rcx, r13
    rcx = v8120;

    // 0x14232bdf9: add rax, rdx
    rax = v8527;

    // 0x14232be0e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3208;

    // 0x14232be15: imul rcx, rdx
    rcx = t33;

    // 0x14232be23: add rdx, rax
    rdx = t34;

    // 0x14232be26: add rcx, rax
    rcx = t35;

    // 0x14232be3a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5454;

    // 0x14232be42: mov rax, qword ptr [rbp - 0x60]
    rax = v5263;

    // 0x14232be53: mov r10, r8
    r10 = v8118;

    // 0x14232be5a: add rdx, rdi
    rdx = t36;

    // 0x14232be5d: mov r8, r9
    r8 = v8495;

    // 0x14232be6e: sub rdi, r8
    rdi = v8612;

    // 0x14232be71: add rcx, rdi
    rcx = t37;

    // 0x14232be74: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5471;

    // 0x14232be7f: sub rdx, rcx
    rdx = v8616;

    // 0x14232be82: sub rdx, r8
    rdx = v8665;

    // 0x14232be98: add r8, rdi
    r8 = v8687;

    // 0x14232be9b: add r8, rcx
    r8 = v8691;

    // 0x14232beab: add rcx, rdx
    rcx = v8709;

    // 0x14232bec4: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3221;

    // 0x14232becb: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4557;

    // 0x14232bed2: sub rdi, r8
    rdi = v8745;

    // 0x14232bed5: mov r13, qword ptr [rbp - 0x40]
    r13 = v7674;

    // 0x14232bed9: imul r13, rdi
    r13 = v8749;

    // 0x14232bedd: sub rcx, r8
    rcx = v8738;

    // 0x14232bee0: sub rcx, r13
    rcx = t38;

    // 0x14232beed: add rdx, rcx
    rdx = t39;

    // 0x14232bef0: lea rcx, [r8 + r13]
    rcx = v8759;

    // 0x14232bef4: sub rdi, r13
    rdi = t40;

    // 0x14232bef7: mov r14, qword ptr [rbp - 0xe8]
    r14 = v6674;

    // 0x14232bf02: add rcx, rdx
    rcx = v8789;

    // 0x14232bf05: sub rdi, rdx
    rdi = v8791;

    // 0x14232bf08: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6858;

    // 0x14232bf13: add rdi, rcx
    rdi = v8805;

    // 0x14232bf1e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5542;

    // 0x14232bf25: sub rdx, rsi
    rdx = v8846;

    // 0x14232bf39: add rcx, rsi
    rcx = v8626;

    // 0x14232bf46: sub rdx, rcx
    rdx = v8878;

    // 0x14232bf49: mov r15, qword ptr [rbp - 0x20]
    r15 = v5781;

    // 0x14232bf5f: sub rdi, rsi
    rdi = v8896;

    // 0x14232bf6a: mov r8, qword ptr [rbp - 0x100]
    r8 = v6034;

    // 0x14232bf71: sub r8, rcx
    r8 = v8910;

    // 0x14232bf74: sub r8, rdx
    r8 = v8912;

    // 0x14232bf77: sub r8, rdi
    r8 = v8920;

    // 0x14232bf7a: mov r9, r8
    r9 = v8928;

    // 0x14232bfa0: sub r11, r9
    r11 = v8954;

    // 0x14232bfa3: sub r11, rsi
    r11 = v8956;

    // 0x14232bfa6: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6772;

    // 0x14232bfad: sub r10, rcx
    r10 = v8972;

    // 0x14232bfb0: sub r10, rdx
    r10 = v8974;

    // 0x14232bfb3: sub r10, rdi
    r10 = v8982;

    // 0x14232bfb6: sub r10, r8
    r10 = v8990;

    // 0x14232bfbd: sub r10, r11
    r10 = v8998;

    // 0x14232bfcd: add rsi, qword ptr [rbp - 0xd0]
    rsi = v3065;

    // 0x14232bfd4: add rsi, r9
    rsi = v9028;

    // 0x14232bfd7: add rsi, r11
    rsi = v9036;

    // 0x14232bfeb: add rdx, rcx
    rdx = v9054;

    // 0x14232c01f: add rdx, rax
    rdx = v9104;

    // 0x14232c02e: sub rax, rdx
    rax = v9100;

    // 0x14232c03b: add rsi, rax
    rsi = v9134;

    // 0x14232c042: sub rax, rsi
    rax = v9126;

    // 0x14232c04f: add rdi, rax
    rdi = v9156;

    // 0x14232c056: add rcx, qword ptr [rbp - 0x90]
    rcx = v2904;

    // 0x14232c05d: add rcx, rdx
    rcx = v9170;

    // 0x14232c060: add rcx, rsi
    rcx = v9178;

    // 0x14232c063: add rcx, rdi
    rcx = v9186;

    // 0x14232c07e: pop rbp
    rbp = v2057;

    // 0x14189c91a: mov rbp, rsp
    rbp = v9233;

    // 0x14189c924: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14189c92c: mov r14, qword ptr [r12 + 0x198]
    r14 = v9066;

    // 0x14189c948: mov rbx, rax
    rbx = v9268;

    // 0x14189c94b: mov r13, rax
    r13 = v9268;

    // 0x14189c951: mov rdx, rbx
    rdx = v9274;

    // 0x14189c977: mov r9, rdi
    r9 = v9319;

    // 0x14189c97e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v8717;

    // 0x14189c9bd: mov rsi, r12
    rsi = v8266;

    // 0x14189c9c0: mov r12, r8
    r12 = v9394;

    // 0x14189c9c3: or r12, r9
    r12 = v9321;

    // 0x14189c9cd: add rcx, rax
    rcx = v9422;

    // 0x14189c9f4: mov rax, rdi
    rax = v9334;

    // 0x14189ca02: add rax, qword ptr [rsi + 0xe8]
    rax = t41;

    // 0x14189ca10: mov rax, qword ptr [rsi]
    rax = v8268;

    // 0x14189ca1a: mov rax, qword ptr [rsi + 8]
    rax = v8281;

    // 0x14189ca22: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x14189ca2a: mov r9, qword ptr [rsi + 0x48]
    r9 = v8294;

    // 0x14189ca32: mov rax, qword ptr [rsi + 0x50]
    rax = v8307;

    // 0x14189ca3a: mov rax, qword ptr [rsi + 0x88]
    rax = v8320;

    // 0x14189ca48: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x14189ca56: mov rax, qword ptr [rsi + 0xf0]
    rax = v8344;

    // 0x14189ca64: mov rax, qword ptr [rsi + 0xf8]
    rax = v8357;

    // 0x14189ca72: mov r8, qword ptr [rsi + 0x100]
    r8 = v8370;

    // 0x14189ca80: mov rax, qword ptr [rsi + 0x108]
    rax = v7925;

    // 0x14189ca8e: mov rax, qword ptr [rsi + 0x120]
    rax = v8394;

    // 0x14189ca99: mov rax, qword ptr [rsi + 0x128]
    rax = v7991;

    // 0x14189caa4: mov rdi, qword ptr [rsi + 0x150]
    rdi = v8535;

    // 0x14189cab2: mov rax, qword ptr [rsi + 0x170]
    rax = v8827;

    // 0x14189cadb: mov rcx, rbx
    rcx = v9274;

    // 0x14189caf5: add rax, rdx
    rax = v9736;

    // 0x14189cb51: mov rcx, rsi
    rcx = v9816;

    // 0x14189cb65: mov r15, rax
    r15 = v9851;

    // 0x14189cb97: mov rdi, r9
    rdi = v9907;

    // 0x14189cba1: mov rcx, rdi
    rcx = v9920;

    // 0x14189cba8: mov rax, rdi
    rax = v9920;

    // 0x14189cbc6: mov rdi, r9
    rdi = v9907;

    // 0x14189cbd0: mov rcx, rdi
    rcx = v9979;

    // 0x14189cbd7: mov rdx, rdi
    rdx = v9979;

    // 0x14189cc02: mov r8, r9
    r8 = v9907;

    // 0x14189cc0c: mov rcx, r8
    rcx = v10046;

    // 0x14189cc13: mov rdi, r8
    rdi = v10046;

    // 0x14189cc45: mov rcx, r9
    rcx = v10111;

    // 0x14189cc4c: mov r8, r9
    r8 = v10111;

    // 0x14189ccea: imul r11, rax
    r11 = v9949;

    // 0x14189ccee: mov rdi, rax
    rdi = v10383;

    // 0x14189cd05: mov rcx, r10
    rcx = v9255;

    // 0x14189cd47: imul rdx, rdi
    rdx = v10441;

    // 0x14189cd4e: sub rcx, rsi
    rcx = v10486;

    // 0x14189cd57: add rax, rsi
    rax = v10510;

    // 0x14189cd5a: mov rsi, qword ptr [rbp - 8]
    rsi = v9799;

    // 0x14189cd62: add rax, rcx
    rax = v10518;

    // 0x14189cd8c: mov r9, rsi
    r9 = v10526;

    // 0x14189cdab: mov rcx, rbx
    rcx = v9274;

    // 0x14189cdc5: add rax, rdx
    rax = v10629;

    // 0x14189cdea: mov rcx, rbx
    rcx = v9274;

    // 0x14189ce04: add rax, rdx
    rax = v10693;

    // 0x14189ce1b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9638;

    // 0x14189ce2a: mov rdx, rsi
    rdx = v10724;

    // 0x14189ce2d: mov rdi, rsi
    rdi = v10724;

    // 0x14189ce44: or rcx, rdx
    rcx = v10737;

    // 0x14189ce4a: mov rdx, rdi
    rdx = v10746;

    // 0x14189ce6a: add rcx, rdx
    rcx = v10844;

    // 0x14189ce90: mov rdx, r14
    rdx = v9257;

    // 0x14189ce96: mov r14, qword ptr [rbp - 0x28]
    r14 = v9364;

    // 0x14189ce9a: imul rcx, r14
    rcx = v10852;

    // 0x14189ceb3: add rax, rcx
    rax = v10914;

    // 0x14189cedd: add r11, rax
    r11 = v10877;

    // 0x14189ceed: mov r12, rdx
    r12 = v10902;

    // 0x14189cf1c: mov r13, qword ptr [rbp - 0x18]
    r13 = v9534;

    // 0x14189cf20: mov rsi, r13
    rsi = v11038;

    // 0x14189cf2a: mov rcx, rsi
    rcx = v11049;

    // 0x14189cf31: mov r10, rsi
    r10 = v11049;

    // 0x14189cf38: shr r10, cl
    r10 = v11064;

    // 0x14189cf48: mov rdi, r13
    rdi = v11038;

    // 0x14189cf52: mov rcx, rdi
    rcx = v11096;

    // 0x14189cf59: mov rdx, rdi
    rdx = v11096;

    // 0x14189cf78: mov rsi, r13
    rsi = v11038;

    // 0x14189cf82: mov rcx, rsi
    rcx = v11151;

    // 0x14189cf89: mov rdi, rsi
    rdi = v11151;

    // 0x14189cfb4: mov rdi, r13
    rdi = v11038;

    // 0x14189cfbe: mov rcx, rdi
    rcx = v11218;

    // 0x14189cfc5: mov r8, rdi
    r8 = v11218;

    // 0x14189d010: mov rdi, r13
    rdi = v11038;

    // 0x14189d01a: mov rcx, rdi
    rcx = v11329;

    // 0x14189d021: mov r8, rdi
    r8 = v11329;

    // 0x14189d04c: mov rdx, rax
    rdx = v11390;

    // 0x14189d060: mov rdi, r15
    rdi = v10970;

    // 0x14189d063: xor rdi, rax
    rdi = v11410;

    // 0x14189d06a: mov rcx, rdi
    rcx = v11421;

    // 0x14189d071: mov rsi, rdi
    rsi = v11421;

    // 0x14189d088: mov r8, r15
    r8 = v10970;

    // 0x14189d08b: xor r8, rdi
    r8 = v11457;

    // 0x14189d092: mov rcx, r8
    rcx = v11468;

    // 0x14189d099: mov r10, r8
    r10 = v11468;

    // 0x14189d0bb: mov rdi, r15
    rdi = v10970;

    // 0x14189d0be: xor rdi, rax
    rdi = v11519;

    // 0x14189d0c5: mov rcx, rdi
    rcx = v11530;

    // 0x14189d0cc: mov r8, rdi
    r8 = v11530;

    // 0x14189d101: mov rdx, r14
    rdx = v10912;

    // 0x14189d114: sub rbx, r9
    rbx = v11621;

    // 0x14189d117: imul rbx, rax
    rbx = v11623;

    // 0x14189d132: mov rdi, r15
    rdi = v10970;

    // 0x14189d13c: xor rdi, rsi
    rdi = v11655;

    // 0x14189d143: mov rcx, rdi
    rcx = v11677;

    // 0x14189d14a: mov r8, rdi
    r8 = v11677;

    // 0x14189d15b: mov rcx, r14
    rcx = v10912;

    // 0x14189d17c: mov r8, rdx
    r8 = v11760;

    // 0x14189d18c: mov rdi, r15
    rdi = v10970;

    // 0x14189d18f: xor rdi, rsi
    rdi = v11766;

    // 0x14189d196: mov rcx, rdi
    rcx = v11777;

    // 0x14189d19d: mov rdx, rdi
    rdx = v11777;

    // 0x14189d1bf: add rbx, r9
    rbx = v11631;

    // 0x14189d1c2: mov rax, rdx
    rax = v11835;

    // 0x14189d1d9: add r9, rbx
    r9 = v11853;

    // 0x14189d1e6: mov r15, qword ptr [rbp - 0x38]
    r15 = v9651;

    // 0x14189d1ea: mov rdi, r15
    rdi = v11895;

    // 0x14189d1ed: xor rdi, rax
    rdi = v11893;

    // 0x14189d1f4: mov rcx, rdi
    rcx = v11906;

    // 0x14189d1fb: mov rsi, rdi
    rsi = v11906;

    // 0x14189d212: mov r10, r15
    r10 = v11895;

    // 0x14189d215: xor r10, r8
    r10 = v11942;

    // 0x14189d21c: mov rcx, r10
    rcx = v11953;

    // 0x14189d223: mov rdi, r10
    rdi = v11953;

    // 0x14189d245: mov r8, r15
    r8 = v11895;

    // 0x14189d248: xor r8, rax
    r8 = v12004;

    // 0x14189d24f: mov rcx, r8
    rcx = v12015;

    // 0x14189d256: mov r10, r8
    r10 = v12015;

    // 0x14189d287: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9319;

    // 0x14189d2b9: mov r8, r15
    r8 = v11895;

    // 0x14189d2bc: xor r8, rdi
    r8 = v12134;

    // 0x14189d2c3: mov rcx, r8
    rcx = v12145;

    // 0x14189d2ca: mov rbx, r8
    rbx = v12145;

    // 0x14189d2f8: mov r11, rcx
    r11 = v12208;

    // 0x14189d309: mov rdi, r15
    rdi = v11895;

    // 0x14189d30c: xor rdi, rax
    rdi = v12228;

    // 0x14189d313: mov rcx, rdi
    rcx = v12239;

    // 0x14189d31a: mov rdx, rdi
    rdx = v12239;

    // 0x14189d335: mov rax, rdx
    rax = v12279;

    // 0x14189d33b: sub rax, r10
    rax = v12299;

    // 0x14189d355: mov r13, qword ptr [rbp - 0x48]
    r13 = v9816;

    // 0x14189d359: mov rax, r13
    rax = v12327;

    // 0x14189d363: mov rcx, rax
    rcx = v12338;

    // 0x14189d36a: mov rbx, rax
    rbx = v12338;

    // 0x14189d37e: mov rsi, r13
    rsi = v12327;

    // 0x14189d388: mov rcx, rsi
    rcx = v12378;

    // 0x14189d38f: mov rdx, rsi
    rdx = v12378;

    // 0x14189d396: shr rdx, cl
    rdx = v12393;

    // 0x14189d3c1: mov r8, r13
    r8 = v12327;

    // 0x14189d3cb: mov rcx, r8
    rcx = v12456;

    // 0x14189d3d2: mov r15, r8
    r15 = v12456;

    // 0x14189d400: mov r8, r13
    r8 = v12327;

    // 0x14189d40a: mov rcx, r8
    rcx = v12530;

    // 0x14189d411: mov rsi, r8
    rsi = v12530;

    // 0x14189d418: shr rsi, cl
    rsi = v12545;

    // 0x14189d440: mov r8, qword ptr [rbp - 8]
    r8 = v9799;

    // 0x14189d447: lea rsi, [r9 + r10]
    rsi = v11885;

    // 0x14189d44b: add rsi, rdi
    rsi = v12612;

    // 0x14189d462: mov r13, rdx
    r13 = v12632;

    // 0x14189d473: mov rax, qword ptr [rbp - 0x60]
    rax = v10383;

    // 0x14189d480: add rsi, rcx
    rsi = v12614;

    // 0x14189d497: add r9, r10
    r9 = v12703;

    // 0x14189d49a: add r9, rdi
    r9 = v12711;

    // 0x14189d49d: add r9, rcx
    r9 = v12719;

    // 0x14189d4b5: add rcx, rax
    rcx = v12737;

    // 0x14189d4cb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9534;

    // 0x14189d4cf: mov r8, rdi
    r8 = v12785;

    // 0x14189d4e0: mov rax, qword ptr [rbp - 0x40]
    rax = v9508;

    // 0x14189d4e4: imul rcx, rax
    rcx = t42;

    // 0x14189d4f2: imul r10, rax
    r10 = t43;

    // 0x14189d4f6: lea rsi, [r8 + rax]
    rsi = t44;

    // 0x14189d502: or r14, qword ptr [rbp - 0x58]
    r14 = v9394;

    // 0x14189d506: mov r9, qword ptr [rbp - 0x70]
    r9 = v11806;

    // 0x14189d50a: or r9, r14
    r9 = v12818;

    // 0x14189d511: sub r8, r9
    r8 = v12789;

    // 0x14189d514: add rcx, r8
    rcx = t45;

    // 0x14189d517: add r10, r8
    r10 = t46;

    // 0x14189d51a: mov r15, qword ptr [rbp - 0x78]
    r15 = v12101;

    // 0x14189d522: sub rsi, r9
    rsi = v12807;

    // 0x14189d525: sub rsi, rcx
    rsi = v12868;

    // 0x14189d53a: add r9, rax
    r9 = v12888;

    // 0x14189d53d: sub r10, rcx
    r10 = v12854;

    // 0x14189d540: add r9, rcx
    r9 = v12892;

    // 0x14189d548: sub rsi, r10
    rsi = v12876;

    // 0x14189d54b: add r9, r10
    r9 = v12908;

    // 0x14189d54e: or r11, r13
    r11 = v12638;

    // 0x14189d559: add r9, rsi
    r9 = v12928;

    // 0x14189d55c: mov r11, qword ptr [rbp - 0x98]
    r11 = v9560;

    // 0x14189d56d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10970;

    // 0x14189d57a: mov r12, r11
    r12 = v12966;

    // 0x14189d58b: mov r10, r13
    r10 = v12979;

    // 0x14189d5ae: mov r12, r13
    r12 = v12979;

    // 0x14189d5e6: mov r12, qword ptr [rbp - 0x20]
    r12 = v9521;

    // 0x14189d5ea: sub r12, rcx
    r12 = t47;

    // 0x14189d5ed: mov r10, qword ptr [rbp - 0x28]
    r10 = v12208;

    // 0x14189d5f1: or r10, r15
    r10 = v12862;

    // 0x14189d5f4: mov rax, r14
    rax = v12818;

    // 0x14189d5f7: mov r11, qword ptr [rbp - 0x38]
    r11 = v12632;

    // 0x14189d5fb: or rax, r11
    rax = v13196;

    // 0x14189d5fe: or rax, r10
    rax = v13187;

    // 0x14189d601: mov rsi, qword ptr [rbp - 8]
    rsi = v12678;

    // 0x14189d605: or rax, rsi
    rax = v13212;

    // 0x14189d608: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11806;

    // 0x14189d60c: or rax, rdx
    rax = v13221;

    // 0x14189d617: add r12, rcx
    r12 = v13168;

    // 0x14189d61a: mov rax, rdx
    rax = v13221;

    // 0x14189d61d: or rax, qword ptr [rbp - 0x30]
    rax = v11603;

    // 0x14189d625: mov r15, qword ptr [rbp - 0x18]
    r15 = v9534;

    // 0x14189d629: imul rax, r15
    rax = v13273;

    // 0x14189d638: mov rax, rbx
    rax = v13290;

    // 0x14189d63e: add r13, rax
    r13 = v13296;

    // 0x14189d653: sub rbx, r13
    rbx = v13290;

    // 0x14189d66e: add rdx, rax
    rdx = v13296;

    // 0x14189d671: sub rdx, r13
    rdx = v13348;

    // 0x14189d677: add r8, r13
    r8 = v13364;

    // 0x14189d67a: mov r15, r11
    r15 = v13196;

    // 0x14189d681: sub rdx, rbx
    rdx = v13356;

    // 0x14189d684: add r8, rbx
    r8 = v13372;

    // 0x14189d68b: add r8, rdx
    r8 = v13394;

    // 0x14189d68e: mov rax, qword ptr [rbp - 0xd8]
    rax = v11742;

    // 0x14189d69c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9407;

    // 0x14189d6a3: mov rax, qword ptr [rbp - 0x48]
    rax = v12760;

    // 0x14189d6ba: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9394;

    // 0x14189d6c6: mov rcx, r10
    rcx = v13187;

    // 0x14189d6c9: or rcx, r11
    rcx = v13196;

    // 0x14189d6cc: or rcx, rsi
    rcx = v13212;

    // 0x14189d6cf: or rcx, r14
    rcx = v13484;

    // 0x14189d6e9: add rax, qword ptr [rbp - 0x68]
    rax = v10550;

    // 0x14189d6f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13255;

    // 0x14189d6f9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9334;

    // 0x14189d700: imul rcx, r11
    rcx = v13567;

    // 0x14189d736: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9560;

    // 0x14189d76b: add rcx, r8
    rcx = v13657;

    // 0x14189d76e: add rax, rdi
    rax = v13637;

    // 0x14189d771: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12936;

    // 0x14189d779: add rcx, rax
    rcx = v13669;

    // 0x14189d77c: mov rsi, r13
    rsi = v13423;

    // 0x14189d797: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9476;

    // 0x14189d7a3: add rcx, rax
    rcx = v13713;

    // 0x14189d7b7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9586;

    // 0x14189d7be: mov rax, rdx
    rax = v13744;

    // 0x14189d7f2: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10647;

    // 0x14189d7f9: sub rdi, rdx
    rdi = v13782;

    // 0x14189d801: sub rax, rdi
    rax = v13748;

    // 0x14189d804: mov r9, qword ptr [rbp - 0x70]
    r9 = v11806;

    // 0x14189d810: add rdi, rax
    rdi = v13806;

    // 0x14189d817: sub rbx, r12
    rbx = v13758;

    // 0x14189d81a: sub rcx, r12
    rcx = v13769;

    // 0x14189d81d: sub r8, r12
    r8 = v13775;

    // 0x14189d820: mov r11, qword ptr [rbp - 0x78]
    r11 = v12101;

    // 0x14189d828: sub rcx, rbx
    rcx = v13830;

    // 0x14189d82b: mov r10, qword ptr [rbp - 0x28]
    r10 = v12208;

    // 0x14189d833: sub r8, rbx
    r8 = v13838;

    // 0x14189d836: sub r8, rcx
    r8 = v13866;

    // 0x14189d854: sub r8, rdi
    r8 = v13894;

    // 0x14189d857: add rax, r14
    rax = v13810;

    // 0x14189d85a: sub r8, rbx
    r8 = v13898;

    // 0x14189d85d: add rax, rbx
    rax = v13848;

    // 0x14189d860: sub r8, rcx
    r8 = v13914;

    // 0x14189d863: add rax, rcx
    rax = v13862;

    // 0x14189d86a: sub r8, r12
    r8 = v13930;

    // 0x14189d86d: add rax, r12
    rax = v13946;

    // 0x14189d870: mov r13, qword ptr [rbp - 8]
    r13 = v12678;

    // 0x14189d878: add rax, r8
    rax = v13968;

    // 0x14189d882: mov rax, r9
    rax = v13804;

    // 0x14189d885: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9599;

    // 0x14189d8c8: mov rbx, rcx
    rbx = v14001;

    // 0x14189d8d8: sub r8, r14
    r8 = v14050;

    // 0x14189d8db: sub rcx, r14
    rcx = v14001;

    // 0x14189d8de: add rax, rdx
    rax = v13993;

    // 0x14189d8e1: add rax, r14
    rax = v14078;

    // 0x14189d8e8: sub rcx, r8
    rcx = v14070;

    // 0x14189d8eb: add rax, r8
    rax = v14086;

    // 0x14189d8f3: add rax, rcx
    rax = v14106;

    // 0x14189d914: add rax, qword ptr [rbp - 0x120]
    rax = v9754;

    // 0x14189d922: mov rax, r9
    rax = v13804;

    // 0x14189d925: mov r14, r9
    r14 = v13804;

    // 0x14189d928: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9625;

    // 0x14189d94f: add rcx, rdx
    rcx = v14170;

    // 0x14189d960: add rax, r8
    rax = v14184;

    // 0x14189d967: add rcx, rax
    rcx = v14210;

    // 0x14189d96a: sub r8, rax
    r8 = v14184;

    // 0x14189d997: add rax, r8
    rax = v14222;

    // 0x14189d99a: add r9, r8
    r9 = v14222;

    // 0x14189d99d: add rbx, r8
    rbx = v14222;

    // 0x14189d9a4: mov r8, r10
    r8 = v13860;

    // 0x14189d9a7: add rcx, rax
    rcx = v14272;

    // 0x14189d9aa: sub r9, rax
    r9 = v14256;

    // 0x14189d9ad: sub rbx, rax
    rbx = v14264;

    // 0x14189d9b4: add rcx, r9
    rcx = v14302;

    // 0x14189d9b7: sub rbx, r9
    rbx = v14294;

    // 0x14189d9be: add rbx, rcx
    rbx = v14306;

    // 0x14189d9d9: mov rax, qword ptr [rbp - 0x90]
    rax = v11390;

    // 0x14189d9e8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11835;

    // 0x14189d9ef: sub rcx, rdx
    rcx = v14372;

    // 0x14189da17: add r11, rdi
    r11 = v14398;

    // 0x14189da1a: imul r11, qword ptr [rbp - 0x30]
    r11 = v14400;

    // 0x14189da3c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9638;

    // 0x14189da60: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9334;

    // 0x14189da83: mov rdx, r12
    rdx = v14451;

    // 0x14189da86: sub rdx, rsi
    rdx = v14484;

    // 0x14189da89: add rcx, rdx
    rcx = v14469;

    // 0x14189da8c: add rax, rdx
    rax = v14480;

    // 0x14189da8f: mov r13, qword ptr [rbp - 0x78]
    r13 = v12101;

    // 0x14189daa5: sub r12, rcx
    r12 = v14451;

    // 0x14189daa8: add r12, rdx
    r12 = v14518;

    // 0x14189daab: add r14, rsi
    r14 = v14443;

    // 0x14189daae: sub rax, rcx
    rax = v14502;

    // 0x14189dab1: add r14, rcx
    r14 = v14512;

    // 0x14189dab4: mov rsi, r8
    rsi = v14276;

    // 0x14189dabb: sub r12, rax
    r12 = v14530;

    // 0x14189dabe: add r14, rax
    r14 = v14564;

    // 0x14189dac1: mov r9, qword ptr [rbp - 0x10]
    r9 = v12936;

    // 0x14189dac9: add r14, r12
    r14 = v14586;

    // 0x14189dacc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9407;

    // 0x14189dada: mov r14, qword ptr [rbp - 0x138]
    r14 = v9664;

    // 0x14189dae1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13554;

    // 0x14189dae5: imul rcx, r14
    rcx = v14611;

    // 0x14189daf7: mov rdx, rcx
    rdx = v14615;

    // 0x14189db20: add rax, rdx
    rax = v14633;

    // 0x14189db23: sub rcx, rdx
    rcx = v14629;

    // 0x14189db3b: mov r12, rsi
    r12 = v14562;

    // 0x14189db3e: add rax, rcx
    rax = v14659;

    // 0x14189db41: sub r14, rcx
    r14 = v14681;

    // 0x14189db48: add r14, rax
    r14 = v14695;

    // 0x14189db52: mov r14, r8
    r14 = v14598;

    // 0x14189db67: mov rax, qword ptr [rbp - 0x60]
    rax = v13622;

    // 0x14189db6b: add rdx, rax
    rdx = v14742;

    // 0x14189db6e: mov r8, rdx
    r8 = v14752;

    // 0x14189db71: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13599;

    // 0x14189db75: sub rsi, rax
    rsi = v14762;

    // 0x14189db9a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12632;

    // 0x14189dba2: add r8, rax
    r8 = v14760;

    // 0x14189dba5: sub rcx, rax
    rcx = v14792;

    // 0x14189dba8: mov r9, qword ptr [rbp - 8]
    r9 = v12678;

    // 0x14189dbb0: add rcx, r8
    rcx = v14806;

    // 0x14189dbba: mov rax, qword ptr [rbp - 0x140]
    rax = v9677;

    // 0x14189dbc1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9599;

    // 0x14189dbc8: sub rax, rcx
    rax = t48;

    // 0x14189dbd0: add rax, rcx
    rax = v14849;

    // 0x14189dbda: add r10, qword ptr [rbp - 0x18]
    r10 = v14357;

    // 0x14189dbe8: sub rax, r10
    rax = v14890;

    // 0x14189dbef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12279;

    // 0x14189dbf6: sub rcx, r10
    rcx = v14904;

    // 0x14189dbf9: sub rcx, rax
    rcx = v14906;

    // 0x14189dbfc: mov rdx, rcx
    rdx = v14914;

    // 0x14189dc0c: add rax, r10
    rax = v14882;

    // 0x14189dc13: add rax, rcx
    rax = v14942;

    // 0x14189dc20: sub rcx, rax
    rcx = v14954;

    // 0x14189dc27: mov r8, rsi
    r8 = v14800;

    // 0x14189dc2a: add rcx, rax
    rcx = v14946;

    // 0x14189dc37: sub rax, rcx
    rax = v14978;

    // 0x14189dc3a: add rcx, qword ptr [rbp - 0xb8]
    rcx = v9495;

    // 0x14189dc52: add rdx, rax
    rdx = v14998;

    // 0x14189dc6e: mov r10, qword ptr [rbp - 0x30]
    r10 = v14428;

    // 0x14189dc72: sub rdi, r10
    rdi = v14416;

    // 0x14189dc86: sub rdi, rsi
    rdi = v15037;

    // 0x14189dc90: sub rdi, rbx
    rdi = v15059;

    // 0x14189dca4: sub rdi, rax
    rdi = v15079;

    // 0x14189dcb8: add rdx, qword ptr [rbp - 0xc0]
    rdx = v9573;

    // 0x14189dcc2: add rdx, r10
    rdx = v15131;

    // 0x14189dcc5: add rdx, rsi
    rdx = v15139;

    // 0x14189dcc8: add rdx, rbx
    rdx = v15147;

    // 0x14189dccb: add rdx, rax
    rdx = v15155;

    // 0x14189dcce: add rdx, rcx
    rdx = v15163;

    // 0x14189dce2: mov r12, r14
    r12 = v14734;

    // 0x14189dcec: pop rbp
    rbp = v9228;

    // 0x14047bb98: mov rsp, r12
    rsp = v15197;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12958;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13245;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13406;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13535;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13683;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13723;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13972;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14118;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14147;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v14326;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14590;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7991;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14715;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14828;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14863;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023cbfe: mov rdi, rdx
    rdi = v15281;

    // 0x14023cc01: mov r14, rcx
    r14 = v15225;

    // 0x14023cc0e: mov r15, rdx
    r15 = v15281;

    // 0x14023cc15: mov rdx, r15
    rdx = v15415;

    // 0x14023cc1c: mov rcx, r15
    rcx = v15415;

    // 0x14023cc2f: mov rbx, r9
    rbx = v15255;

    // 0x14023cc3b: mov rsi, r8
    rsi = v15231;

    // 0x14023cdd9: mov r8, qword ptr [rsp + 0x20]
    r8 = v15407;

    // 0x14023cebe: pop rbx
    rbx = v15275;

    // 0x14023cebf: pop rbp
    rbp = v15267;

    // 0x14023cec0: pop rdi
    rdi = v15277;

    // 0x14023cec1: pop rsi
    rsi = v15245;

    // 0x14023cec2: pop r12
    r12 = v15235;

    // 0x14023cec4: pop r13
    r13 = v15259;

    // 0x14023cec6: pop r14
    r14 = v15237;

    // 0x14023cec8: pop r15
    r15 = v15261;

    // 0x14038d0ae: pop rax
    rax = v15411;

    // 0x14038d0c9: pop rax
    rax = v15788;

    // 0x14038d18b: pop rbx
    rbx = v15541;

    // 0x14038d18c: pop rax
    rax = v15835;

    // 0x140015253: mov rax, qword ptr [r12]
    rax = v16184;

    // 0x141d7b631: mov rbp, rsp
    rbp = v16277;

    // 0x141d7b634: sub rsp, 0x1b0
    rsp = 0x7fff001fec80;

    // 0x141d7b63b: mov rdx, qword ptr [r12 + 0x48]
    rdx = v15553;

    // 0x141d7b640: mov rax, qword ptr [r12 + 0x170]
    rax = v15437;

    // 0x141d7b6cd: mov rcx, rdx
    rcx = v16299;

    // 0x141d7b6d5: mov r8, rcx
    r8 = v16472;

    // 0x141d7b6d8: mov rdi, rcx
    rdi = v16472;

    // 0x141d7b749: mov r11, r8
    r11 = v16648;

    // 0x141d7b791: mov r11, qword ptr [rbp - 0x130]
    r11 = v16327;

    // 0x141d7b7de: mov r9, qword ptr [rbp - 0x108]
    r9 = v16180;

    // 0x141d7b7e5: mov rcx, qword ptr [r9 + 0x198]
    rcx = v16238;

    // 0x141d7b814: mov rdi, rsi
    rdi = v16929;

    // 0x141d7b81b: mov rax, qword ptr [r9 + 0x128]
    rax = v15269;

    // 0x141d7b841: mov rsi, rcx
    rsi = v16959;

    // 0x141d7b844: mov r15, rcx
    r15 = v16959;

    // 0x141d7b847: xor rsi, rax
    rsi = v16963;

    // 0x141d7b84e: mov rcx, rsi
    rcx = v16976;

    // 0x141d7b855: mov r8, rsi
    r8 = v16976;

    // 0x141d7b869: mov rbx, r15
    rbx = v16967;

    // 0x141d7b86c: xor rbx, r10
    rbx = v17005;

    // 0x141d7b873: mov rcx, rbx
    rcx = v17016;

    // 0x141d7b87a: mov r14, rbx
    r14 = v17016;

    // 0x141d7b8ac: mov rsi, r15
    rsi = v16967;

    // 0x141d7b8af: xor rsi, rax
    rsi = v17083;

    // 0x141d7b8b6: mov rcx, rsi
    rcx = v17094;

    // 0x141d7b8bd: mov rbx, rsi
    rbx = v17094;

    // 0x141d7b8e2: mov rax, qword ptr [r9 + 0x120]
    rax = v15544;

    // 0x141d7b8f3: mov r12, rdx
    r12 = v16876;

    // 0x141d7b8fd: imul rax, rdi
    rax = v17174;

    // 0x141d7b914: mov rbx, r15
    rbx = v16967;

    // 0x141d7b917: xor rbx, r10
    rbx = v17215;

    // 0x141d7b91e: mov rcx, rbx
    rcx = v17226;

    // 0x141d7b925: mov r14, rbx
    r14 = v17226;

    // 0x141d7b950: mov r10, rcx
    r10 = v17287;

    // 0x141d7b95a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16357;

    // 0x141d7b961: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16379;

    // 0x141d7b972: mov r14, rcx
    r14 = v17332;

    // 0x141d7b975: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16415;

    // 0x141d7b97c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16520;

    // 0x141d7b9e8: add rdx, qword ptr [r9 + 0xc0]
    rdx = v15897;

    // 0x141d7b9f6: mov rdx, qword ptr [r9]
    rdx = v16217;

    // 0x141d7ba00: mov rdx, qword ptr [r9 + 8]
    rdx = v15511;

    // 0x141d7ba08: mov rsi, qword ptr [r9 + 0x30]
    rsi = v15529;

    // 0x141d7ba13: mov rdx, qword ptr [r9 + 0x50]
    rdx = v15559;

    // 0x141d7ba1b: mov rdx, qword ptr [r9 + 0xa8]
    rdx = v15822;

    // 0x141d7ba26: mov rdi, qword ptr [r9 + 0xe8]
    rdi = v15255;

    // 0x141d7ba34: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v15913;

    // 0x141d7ba42: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v15556;

    // 0x141d7ba50: mov rdx, qword ptr [r9 + 0x100]
    rdx = v15562;

    // 0x141d7ba5e: mov rdx, qword ptr [r9 + 0x108]
    rdx = v15263;

    // 0x141d7ba6c: mov rdx, qword ptr [r9 + 0x150]
    rdx = v15910;

    // 0x141d7ba7a: mov rdx, qword ptr [r9 + 0x158]
    rdx = v15547;

    // 0x141d7ba88: mov r8, qword ptr [r9 + 0x88]
    r8 = v15550;

    // 0x141d7ba9f: mov r11, r10
    r11 = v17703;

    // 0x141d7bab3: mov rdx, r12
    rdx = v17729;

    // 0x141d7badc: mov r13, r11
    r13 = v17720;

    // 0x141d7bae3: mov rsi, r11
    rsi = v17720;

    // 0x141d7baf8: mov rbx, r10
    rbx = v17760;

    // 0x141d7bb0a: add rbx, rsi
    rbx = v17813;

    // 0x141d7bb11: mov rdi, r13
    rdi = v17860;

    // 0x141d7bb18: add rdi, rbx
    rdi = v17852;

    // 0x141d7bb1e: mov r11, rax
    r11 = v17783;

    // 0x141d7bb7c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v17597;

    // 0x141d7bb97: imul rax, qword ptr [rbp - 0x48]
    rax = v18036;

    // 0x141d7bbd8: mov rax, qword ptr [rbp - 0x10]
    rax = v17896;

    // 0x141d7bbe6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17939;

    // 0x141d7bbed: mov rdi, r15
    rdi = v16967;

    // 0x141d7bc01: mov r14, r11
    r14 = v17883;

    // 0x141d7bc34: mov r9, rcx
    r9 = v18164;

    // 0x141d7bc3b: mov rax, qword ptr [rbp - 0xe8]
    rax = v17703;

    // 0x141d7bc46: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v17746;

    // 0x141d7bc54: mov rax, qword ptr [rbp - 0x90]
    rax = v17729;

    // 0x141d7bc63: mov r10, rsi
    r10 = v18119;

    // 0x141d7bc6e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v17830;

    // 0x141d7bca1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v16967;

    // 0x141d7bca8: mov rcx, r12
    rcx = v18432;

    // 0x141d7bcaf: mov rax, qword ptr [rbp - 0x10]
    rax = v18137;

    // 0x141d7bccf: mov r13, r9
    r13 = v18290;

    // 0x141d7bce6: mov rbx, qword ptr [rbp - 0x100]
    rbx = v17783;

    // 0x141d7bcf1: mov rsi, r12
    rsi = v18432;

    // 0x141d7bd4b: mov rbx, r12
    rbx = v18432;

    // 0x141d7bd54: mov rbx, qword ptr [rbp - 0x30]
    rbx = v18220;

    // 0x141d7bd95: mov r10, r13
    r10 = v18783;

    // 0x141d7bda6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16885;

    // 0x141d7bdb4: mov r13, rax
    r13 = v18814;

    // 0x141d7bdb7: mov r12, rax
    r12 = v18814;

    // 0x141d7bdba: mov r15, qword ptr [rbp - 0x20]
    r15 = v17597;

    // 0x141d7bdc1: mov rax, r13
    rax = v18822;

    // 0x141d7be0d: mov rcx, r11
    rcx = v18878;

    // 0x141d7be13: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v17703;

    // 0x141d7be1a: lea rdx, [r11 + rsi]
    rdx = v18878;

    // 0x141d7be40: mov r9, r11
    r9 = v18941;

    // 0x141d7be4a: mov rcx, r9
    rcx = v18959;

    // 0x141d7be51: mov rdx, r9
    rdx = v18959;

    // 0x141d7be6c: mov rbx, r11
    rbx = v18941;

    // 0x141d7be76: mov rcx, rbx
    rcx = v19010;

    // 0x141d7be7d: mov r9, rbx
    r9 = v19010;

    // 0x141d7be84: shr r9, cl
    r9 = v19025;

    // 0x141d7bea8: mov rbx, r11
    rbx = v18941;

    // 0x141d7beb9: mov rcx, rbx
    rcx = v19088;

    // 0x141d7bec0: mov r14, rbx
    r14 = v19088;

    // 0x141d7bef7: mov rbx, r11
    rbx = v18941;

    // 0x141d7bf01: mov rcx, rbx
    rcx = v19182;

    // 0x141d7bf08: mov r14, rbx
    r14 = v19182;

    // 0x141d7bf29: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18080;

    // 0x141d7bf2d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v18055;

    // 0x141d7bf42: mov rdx, rcx
    rdx = v19258;

    // 0x141d7bf5d: add rcx, r8
    rcx = v19288;

    // 0x141d7bf63: imul rcx, qword ptr [rbp - 0x48]
    rcx = v19300;

    // 0x141d7bf79: mov rax, qword ptr [rbp - 0xa0]
    rax = v16472;

    // 0x141d7bf80: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16442;

    // 0x141d7bf95: mov rsi, rcx
    rsi = v19354;

    // 0x141d7bf9b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v16648;

    // 0x141d7bfa4: mov rcx, rdx
    rcx = v19382;

    // 0x141d7bfb9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16847;

    // 0x141d7bfd6: mov r8, rsi
    r8 = v19450;

    // 0x141d7bfe7: mov rax, rdi
    rax = v19330;

    // 0x141d7bfea: xor rdi, rsi
    rdi = v19470;

    // 0x141d7bff1: mov rcx, rdi
    rcx = v19481;

    // 0x141d7bff8: mov rdx, rdi
    rdx = v19481;

    // 0x141d7c00c: mov r14, rax
    r14 = v19472;

    // 0x141d7c00f: xor r14, rbx
    r14 = v19510;

    // 0x141d7c016: mov rcx, r14
    rcx = v19521;

    // 0x141d7c01d: mov r9, r14
    r9 = v19521;

    // 0x141d7c04f: mov rdi, rax
    rdi = v19472;

    // 0x141d7c052: xor rdi, rdx
    rdi = v19588;

    // 0x141d7c059: mov rcx, rdi
    rcx = v19599;

    // 0x141d7c060: mov rbx, rdi
    rbx = v19599;

    // 0x141d7c08a: or rcx, rsi
    rcx = v19581;

    // 0x141d7c0a1: mov rdi, rax
    rdi = v19472;

    // 0x141d7c0a4: mov r11, rax
    r11 = v19472;

    // 0x141d7c0ae: xor rdi, rsi
    rdi = v19701;

    // 0x141d7c0b5: mov rcx, rdi
    rcx = v19725;

    // 0x141d7c0bc: mov rbx, rdi
    rbx = v19725;

    // 0x141d7c114: mov rdi, rax
    rdi = v19811;

    // 0x141d7c11e: mov rcx, rdi
    rcx = v19824;

    // 0x141d7c125: mov rdx, rdi
    rdx = v19824;

    // 0x141d7c139: mov r14, rax
    r14 = v19811;

    // 0x141d7c143: mov rcx, r14
    rcx = v19864;

    // 0x141d7c14a: mov r12, r14
    r12 = v19864;

    // 0x141d7c183: mov rbx, rax
    rbx = v19811;

    // 0x141d7c18d: mov rcx, rbx
    rcx = v19953;

    // 0x141d7c194: mov r14, rbx
    r14 = v19953;

    // 0x141d7c1c6: mov rcx, rax
    rcx = v20018;

    // 0x141d7c1cd: mov r12, rax
    r12 = v20018;

    // 0x141d7c290: mov r14, r10
    r14 = v19796;

    // 0x141d7c297: or rcx, r10
    rcx = v19796;

    // 0x141d7c2a1: imul r13, rcx
    r13 = v20301;

    // 0x141d7c2a5: mov r10, qword ptr [rbp - 0x40]
    r10 = v18036;

    // 0x141d7c2c1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v16967;

    // 0x141d7c2c8: xor rbx, rdi
    rbx = v20402;

    // 0x141d7c2cf: mov rcx, rbx
    rcx = v20413;

    // 0x141d7c2d6: mov rsi, rbx
    rsi = v20413;

    // 0x141d7c2f5: mov rbx, r11
    rbx = v19705;

    // 0x141d7c2f8: xor rbx, rdi
    rbx = v20460;

    // 0x141d7c2ff: mov rcx, rbx
    rcx = v20471;

    // 0x141d7c306: mov r8, rbx
    r8 = v20471;

    // 0x141d7c340: mov rax, r15
    rax = v20543;

    // 0x141d7c343: sub rax, rcx
    rax = v20545;

    // 0x141d7c34d: imul rax, rdx
    rax = v20547;

    // 0x141d7c351: add rax, rcx
    rax = v20568;

    // 0x141d7c354: mov rcx, r8
    rcx = v20521;

    // 0x141d7c375: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v17623;

    // 0x141d7c37c: mov r14, rdi
    r14 = v20606;

    // 0x141d7c386: mov rcx, r14
    rcx = v20617;

    // 0x141d7c38d: mov rbx, r14
    rbx = v20617;

    // 0x141d7c397: add r11, rax
    r11 = v20572;

    // 0x141d7c3ab: mov r14, rdi
    r14 = v20606;

    // 0x141d7c3b5: mov rcx, r14
    rcx = v20676;

    // 0x141d7c3bc: mov rax, r14
    rax = v20676;

    // 0x141d7c3e7: mov r12, rdi
    r12 = v20606;

    // 0x141d7c3f1: mov rcx, r12
    rcx = v20743;

    // 0x141d7c3f8: mov rbx, r12
    rbx = v20743;

    // 0x141d7c416: mov r12, rdi
    r12 = v20606;

    // 0x141d7c420: mov rcx, r12
    rcx = v20801;

    // 0x141d7c427: mov r13, r12
    r13 = v20801;

    // 0x141d7c458: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19655;

    // 0x141d7c45c: imul rsi, qword ptr [rbp - 0x98]
    rsi = v20873;

    // 0x141d7c476: mov r13, qword ptr [rbp - 0x48]
    r13 = v16929;

    // 0x141d7c47a: imul rdx, r13
    rdx = v20900;

    // 0x141d7c485: imul r10, r13
    r10 = v20375;

    // 0x141d7c48d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v16885;

    // 0x141d7c4a5: imul r8, rdx
    r8 = v20962;

    // 0x141d7c4c4: mov rcx, rdi
    rcx = v20999;

    // 0x141d7c4cb: mov rdx, rdi
    rdx = v20999;

    // 0x141d7c4e6: mov rbx, rdx
    rbx = v21039;

    // 0x141d7c4f9: mov r10, qword ptr [rbp - 0x88]
    r10 = v19472;

    // 0x141d7c500: mov r12, r10
    r12 = v21077;

    // 0x141d7c503: xor r12, r14
    r12 = v21075;

    // 0x141d7c50a: mov rcx, r12
    rcx = v21088;

    // 0x141d7c511: mov rdx, r12
    rdx = v21088;

    // 0x141d7c539: mov r12, r10
    r12 = v21077;

    // 0x141d7c53c: xor r12, r14
    r12 = v21138;

    // 0x141d7c543: mov rcx, r12
    rcx = v21149;

    // 0x141d7c54a: mov rbx, r12
    rbx = v21149;

    // 0x141d7c568: mov rax, r10
    rax = v21077;

    // 0x141d7c56b: xor rax, r14
    rax = v21196;

    // 0x141d7c572: mov rcx, rax
    rcx = v21207;

    // 0x141d7c579: mov r12, rax
    r12 = v21207;

    // 0x141d7c5b4: mov rdx, r10
    rdx = v21077;

    // 0x141d7c5b7: xor rdx, rax
    rdx = v21279;

    // 0x141d7c5be: mov rcx, rdx
    rcx = v21290;

    // 0x141d7c5c5: mov r12, rdx
    r12 = v21290;

    // 0x141d7c5ed: mov r12, r9
    r12 = v21346;

    // 0x141d7c5f3: mov rax, qword ptr [rbp - 0x38]
    rax = v19450;

    // 0x141d7c5f7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20875;

    // 0x141d7c602: mov r9, r10
    r9 = v21077;

    // 0x141d7c605: mov rdx, r10
    rdx = v21077;

    // 0x141d7c61e: sub r10, r9
    r10 = v21395;

    // 0x141d7c624: mov rbx, r9
    rbx = v21374;

    // 0x141d7c632: mov rdx, qword ptr [rbp - 0x138]
    rdx = v20910;

    // 0x141d7c643: mov rdx, qword ptr [rbp - 0x140]
    rdx = v20383;

    // 0x141d7c64a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v20925;

    // 0x141d7c659: mov rax, r9
    rax = v21374;

    // 0x141d7c675: mov r9, rax
    r9 = v21545;

    // 0x141d7c678: mov r10, qword ptr [rbp - 0x10]
    r10 = v19258;

    // 0x141d7c689: mov rdi, qword ptr [rbp - 0x148]
    rdi = v18941;

    // 0x141d7c697: mov rcx, rdi
    rcx = v21574;

    // 0x141d7c69e: mov rdx, rdi
    rdx = v21574;

    // 0x141d7c6b7: lea rax, [r8 + rsi]
    rax = v20970;

    // 0x141d7c6be: mov rcx, rdx
    rcx = v21614;

    // 0x141d7c6c7: sub rcx, rsi
    rcx = v21652;

    // 0x141d7c6cd: imul r15, r9
    r15 = v21668;

    // 0x141d7c6fc: add rcx, rdx
    rcx = v21716;

    // 0x141d7c70d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17558;

    // 0x141d7c715: mov r11, qword ptr [rbp - 0x20]
    r11 = v19796;

    // 0x141d7c719: mov rcx, r11
    rcx = v21755;

    // 0x141d7c74a: add r14, rdx
    r14 = v21765;

    // 0x141d7c74d: add rsi, rax
    rsi = v21751;

    // 0x141d7c750: mov rdx, r12
    rdx = v21357;

    // 0x141d7c753: mov r13, r12
    r13 = v21357;

    // 0x141d7c756: or rdx, qword ptr [rbp - 0x60]
    rdx = v20942;

    // 0x141d7c75a: mov rcx, r10
    rcx = v21556;

    // 0x141d7c75d: mov r15, r10
    r15 = v21556;

    // 0x141d7c760: or rcx, r9
    rcx = v21552;

    // 0x141d7c767: mov r12, r9
    r12 = v21552;

    // 0x141d7c76d: mov r10, rdx
    r10 = v21801;

    // 0x141d7c778: mov rdx, rcx
    rdx = v21832;

    // 0x141d7c77f: add r14, rsi
    r14 = v21789;

    // 0x141d7c794: imul rcx, rdx
    rcx = v21879;

    // 0x141d7c7c0: mov r8, qword ptr [rbp - 0x150]
    r8 = v19811;

    // 0x141d7c7cb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v16472;

    // 0x141d7c7d6: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v17287;

    // 0x141d7c7dd: mov rdi, rbx
    rdi = v21926;

    // 0x141d7c7e4: mov rax, rdx
    rax = v21918;

    // 0x141d7c7e7: sub rax, rdi
    rax = v21934;

    // 0x141d7c7ea: add rax, rcx
    rax = v21936;

    // 0x141d7c7ed: imul rax, qword ptr [rbp - 0x18]
    rax = v21944;

    // 0x141d7c7f2: add rax, rdi
    rax = v21952;

    // 0x141d7c82e: imul rdi, r11
    rdi = v21990;

    // 0x141d7c832: add rcx, rdi
    rcx = v22022;

    // 0x141d7c83b: mov rax, rsi
    rax = v22034;

    // 0x141d7c83e: imul rax, r10
    rax = v22050;

    // 0x141d7c84b: imul r8, r12
    r8 = v22064;

    // 0x141d7c861: add rsi, rcx
    rsi = v22095;

    // 0x141d7c864: mov rax, qword ptr [rbp - 0x50]
    rax = v16885;

    // 0x141d7c881: mov r10, qword ptr [rbp - 0x70]
    r10 = v17584;

    // 0x141d7c897: imul rdi, rax
    rdi = v22181;

    // 0x141d7c8a1: or rcx, r13
    rcx = v21799;

    // 0x141d7c8a4: lea r8, [rdi + r10]
    r8 = v22183;

    // 0x141d7c8b6: imul r8, rax
    r8 = v22209;

    // 0x141d7c8c4: imul rax, r9
    rax = v22215;

    // 0x141d7c8cc: add r10, rdi
    r10 = v22183;

    // 0x141d7c8cf: add rax, rcx
    rax = v22217;

    // 0x141d7c8d2: sub r8, rcx
    r8 = v22211;

    // 0x141d7c8d5: sub r10, rcx
    r10 = v22225;

    // 0x141d7c8d8: imul r8, r12
    r8 = v22241;

    // 0x141d7c8e6: add r10, rax
    r10 = v22261;

    // 0x141d7c8f7: mov rdi, qword ptr [rbp - 0x168]
    rdi = v17502;

    // 0x141d7c910: mov r10, qword ptr [rbp - 0x68]
    r10 = v17975;

    // 0x141d7c914: mov rdi, r10
    rdi = v22314;

    // 0x141d7c91b: sub rcx, rdi
    rcx = v22310;

    // 0x141d7c91e: mov r12, qword ptr [rbp - 0x18]
    r12 = v20555;

    // 0x141d7c922: imul rcx, r12
    rcx = v22322;

    // 0x141d7c926: add rcx, rdi
    rcx = v22332;

    // 0x141d7c933: mov r11, qword ptr [rbp - 0xf8]
    r11 = v17623;

    // 0x141d7c95f: mov rcx, r10
    rcx = v22384;

    // 0x141d7c962: mov r15, qword ptr [rbp - 0x20]
    r15 = v19796;

    // 0x141d7c966: imul r9, r15
    r9 = v22368;

    // 0x141d7c970: mov r8, qword ptr [rbp - 0x40]
    r8 = v21832;

    // 0x141d7c974: imul rcx, r8
    rcx = v22408;

    // 0x141d7c991: imul rcx, r8
    rcx = v22443;

    // 0x141d7c9bf: mov r9, r10
    r9 = v22467;

    // 0x141d7c9c2: sub r9, r8
    r9 = v22481;

    // 0x141d7c9cb: imul rbx, r12
    rbx = v22499;

    // 0x141d7c9d5: imul rdi, r15
    rdi = v22519;

    // 0x141d7c9d9: add r8, rdx
    r8 = v22149;

    // 0x141d7c9e6: mov r12, r11
    r12 = v22346;

    // 0x141d7ca0b: mov rdx, r12
    rdx = v22571;

    // 0x141d7ca0e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v20942;

    // 0x141d7ca12: imul rdx, rdi
    rdx = v22627;

    // 0x141d7ca27: sub r12, rax
    r12 = v22643;

    // 0x141d7ca2a: add r8, rax
    r8 = v22651;

    // 0x141d7ca3a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v21812;

    // 0x141d7ca42: add rdx, r12
    rdx = v22692;

    // 0x141d7ca45: mov r10, qword ptr [rbp - 0xa8]
    r10 = v17636;

    // 0x141d7ca4c: imul rdi, r10
    rdi = v22714;

    // 0x141d7ca5a: mov rax, rdi
    rax = v22716;

    // 0x141d7ca8e: mov rdi, r10
    rdi = v22760;

    // 0x141d7ca95: add rax, r9
    rax = v22728;

    // 0x141d7ca98: sub rdi, r9
    rdi = v22768;

    // 0x141d7ca9f: add rdi, rax
    rdi = v22774;

    // 0x141d7caa2: mov r9, rdi
    r9 = v22794;

    // 0x141d7caa5: mov r8, qword ptr [rbp - 0x180]
    r8 = v17649;

    // 0x141d7caac: mov rdi, r8
    rdi = v22804;

    // 0x141d7caaf: mov r11, qword ptr [rbp - 0x88]
    r11 = v19472;

    // 0x141d7cab6: sub rdi, r11
    rdi = v22806;

    // 0x141d7cabb: mov r10, qword ptr [rbp - 0xb8]
    r10 = v19774;

    // 0x141d7cac2: or r10, qword ptr [rbp - 0xc0]
    r10 = v19681;

    // 0x141d7cac9: mov r13, qword ptr [rbp - 0x108]
    r13 = v16180;

    // 0x141d7cad0: mov r10, qword ptr [rbp - 0x48]
    r10 = v21728;

    // 0x141d7cadc: mov r10, qword ptr [rbp - 0x90]
    r10 = v21887;

    // 0x141d7caeb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v22281;

    // 0x141d7caf3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v22422;

    // 0x141d7cb13: mov rsi, r13
    rsi = v22834;

    // 0x141d7cb19: mov r10, qword ptr [rbp - 0xe0]
    r10 = v17287;

    // 0x141d7cb39: or rax, qword ptr [rbp - 0x28]
    rax = v21801;

    // 0x141d7cb3d: imul rax, rdi
    rax = v22810;

    // 0x141d7cb41: sub rcx, r11
    rcx = v22967;

    // 0x141d7cb44: lea rdx, [rax + r11]
    rdx = v22978;

    // 0x141d7cb4e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v22992;

    // 0x141d7cb5e: add rdi, rdx
    rdi = v23012;

    // 0x141d7cbb5: mov rax, qword ptr [rbp - 0x118]
    rax = v17688;

    // 0x141d7cbbc: lea r9, [rcx + rax]
    r9 = 0xb7874dd765d152a8;

    // 0x141d7cbc0: mov rax, r9
    rax = v23127;

    // 0x141d7cbd8: imul rax, r10
    rax = 0x0;

    // 0x141d7cbe6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v17662;

    // 0x141d7cc03: add rdi, r11
    rdi = v23156;

    // 0x141d7cc22: add r10, r11
    r10 = v23180;

    // 0x141d7cc25: mov r13, qword ptr [rbp - 0x18]
    r13 = v20555;

    // 0x141d7cc2d: add rdi, r10
    rdi = v23200;

    // 0x141d7cc30: sub r11, r10
    r11 = v23180;

    // 0x141d7cc5d: add r10, r11
    r10 = v23212;

    // 0x141d7cc60: add r14, r11
    r14 = v23212;

    // 0x141d7cc63: add r12, r11
    r12 = v23212;

    // 0x141d7cc6b: add rdi, r10
    rdi = v23262;

    // 0x141d7cc6e: sub r14, r10
    r14 = v23246;

    // 0x141d7cc71: sub r12, r10
    r12 = v23254;

    // 0x141d7cc74: mov r10, r14
    r10 = v23274;

    // 0x141d7cc77: mov r15, qword ptr [rbp - 0x60]
    r15 = v20942;

    // 0x141d7cc7f: add rdi, r10
    rdi = v23294;

    // 0x141d7cc82: sub r12, r10
    r12 = v23282;

    // 0x141d7cc85: sub r14, r10
    r14 = v23274;

    // 0x141d7cc88: mov rdx, qword ptr [rbp - 0x80]
    rdx = v21799;

    // 0x141d7cc90: add rdi, r12
    rdi = v23324;

    // 0x141d7cc93: sub r14, r12
    r14 = v23314;

    // 0x141d7cc96: mov r8, qword ptr [rbp - 0x78]
    r8 = v21812;

    // 0x141d7cc9e: add r14, rdi
    r14 = v23328;

    // 0x141d7ccb2: mov rbx, qword ptr [rbp - 0x120]
    rbx = v17161;

    // 0x141d7ccbd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v20351;

    // 0x141d7ccd6: add r10, rdi
    r10 = v23373;

    // 0x141d7cce7: add rdi, qword ptr [rbp - 0xe8]
    rdi = v17703;

    // 0x141d7ccfc: add rdi, r11
    rdi = v23413;

    // 0x141d7cd0d: add r14, r11
    r14 = v23413;

    // 0x141d7cd10: mov r11, rdi
    r11 = v23417;

    // 0x141d7cd17: add r10, r11
    r10 = v23441;

    // 0x141d7cd1a: sub r14, r11
    r14 = v23431;

    // 0x141d7cd1d: sub rdi, r11
    rdi = v23417;

    // 0x141d7cd24: mov rbx, rdx
    rbx = v23322;

    // 0x141d7cd27: add r10, r14
    r10 = v23469;

    // 0x141d7cd2a: sub rdi, r14
    rdi = v23461;

    // 0x141d7cd31: add rdi, r10
    rdi = v23475;

    // 0x141d7cd52: add rdi, qword ptr [rbp - 0xd8]
    rdi = v16967;

    // 0x141d7cd60: mov r12, rsi
    r12 = v22943;

    // 0x141d7cd6d: mov r11, qword ptr [rbp - 0x110]
    r11 = v16876;

    // 0x141d7cd86: mov rcx, qword ptr [rbp - 0x68]
    rcx = v23093;

    // 0x141d7cd8a: sub r10, rcx
    r10 = v23555;

    // 0x141d7cd8d: imul r10, r13
    r10 = v23561;

    // 0x141d7cd91: add r10, rcx
    r10 = v23569;

    // 0x141d7cd94: add rdi, r10
    rdi = 0xbbae257beda34610;

    // 0x141d7cd97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v23074;

    // 0x141d7cd9b: sub rsi, r10
    rsi = 0xba4dff48ce0275b0;

    // 0x141d7cda8: mov r14, qword ptr [rbp - 0xf0]
    r14 = v17675;

    // 0x141d7cdb3: sub rcx, r10
    rcx = 0x5d31120b9c0155c0;

    // 0x141d7cdc0: imul r11, r14
    r11 = 0xcdf8ccca559e2c0;

    // 0x141d7cdc4: sub r14, r10
    r14 = 0xd1a0a8c353aeaf40;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t56;
    *(uint8_t*)0x7fff001fee76 = t57;
    *(uint8_t*)0x7fff001fee75 = t58;
    *(uint8_t*)0x7fff001fee74 = t59;
    *(uint8_t*)0x7fff001fee73 = t60;
    *(uint8_t*)0x7fff001fee72 = t61;
    *(uint8_t*)0x7fff001fee71 = t62;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t63;
    *(uint8_t*)0x7fff001fee96 = t64;
    *(uint8_t*)0x7fff001fee95 = t65;
    *(uint8_t*)0x7fff001fee94 = t66;
    *(uint8_t*)0x7fff001fee93 = t67;
    *(uint8_t*)0x7fff001fee92 = t68;
    *(uint8_t*)0x7fff001fee91 = t69;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t70;
    *(uint8_t*)0x7fff001feece = t71;
    *(uint8_t*)0x7fff001feecd = t72;
    *(uint8_t*)0x7fff001feecc = t73;
    *(uint8_t*)0x7fff001feecb = t74;
    *(uint8_t*)0x7fff001feeca = t75;
    *(uint8_t*)0x7fff001feec9 = t76;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t84;
    *(uint8_t*)0x7fff001fef2e = t85;
    *(uint8_t*)0x7fff001fef2d = t86;
    *(uint8_t*)0x7fff001fef2c = t87;
    *(uint8_t*)0x7fff001fef2b = t88;
    *(uint8_t*)0x7fff001fef2a = t89;
    *(uint8_t*)0x7fff001fef29 = t90;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t91;
    *(uint8_t*)0x7fff001fef3e = t92;
    *(uint8_t*)0x7fff001fef3d = t93;
    *(uint8_t*)0x7fff001fef3c = t94;
    *(uint8_t*)0x7fff001fef3b = t95;
    *(uint8_t*)0x7fff001fef3a = t96;
    *(uint8_t*)0x7fff001fef39 = t97;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t98;
    *(uint8_t*)0x7fff001fef46 = t99;
    *(uint8_t*)0x7fff001fef45 = t100;
    *(uint8_t*)0x7fff001fef44 = t101;
    *(uint8_t*)0x7fff001fef43 = t102;
    *(uint8_t*)0x7fff001fef42 = t103;
    *(uint8_t*)0x7fff001fef41 = t104;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t105;
    *(uint8_t*)0x7fff001fef66 = t106;
    *(uint8_t*)0x7fff001fef65 = t107;
    *(uint8_t*)0x7fff001fef64 = t108;
    *(uint8_t*)0x7fff001fef63 = t109;
    *(uint8_t*)0x7fff001fef62 = t110;
    *(uint8_t*)0x7fff001fef61 = t111;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t112;
    *(uint8_t*)0x7fff001fef96 = t113;
    *(uint8_t*)0x7fff001fef95 = t114;
    *(uint8_t*)0x7fff001fef94 = t115;
    *(uint8_t*)0x7fff001fef93 = t116;
    *(uint8_t*)0x7fff001fef92 = t117;
    *(uint8_t*)0x7fff001fef91 = t118;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t119;
    *(uint8_t*)0x7fff001fef9e = t120;
    *(uint8_t*)0x7fff001fef9d = t121;
    *(uint8_t*)0x7fff001fef9c = t122;
    *(uint8_t*)0x7fff001fef9b = t123;
    *(uint8_t*)0x7fff001fef9a = t124;
    *(uint8_t*)0x7fff001fef99 = t125;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t126;
    *(uint8_t*)0x7fff001fefb6 = t127;
    *(uint8_t*)0x7fff001fefb5 = t128;
    *(uint8_t*)0x7fff001fefb4 = t129;
    *(uint8_t*)0x7fff001fefb3 = t130;
    *(uint8_t*)0x7fff001fefb2 = t131;
    *(uint8_t*)0x7fff001fefb1 = t132;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140458b89: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ad91a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ad92b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14232ab34: push rbp
    *(uint8_t*)0x7fff001fee37 = t105;
    *(uint8_t*)0x7fff001fee36 = t106;
    *(uint8_t*)0x7fff001fee35 = t107;
    *(uint8_t*)0x7fff001fee34 = t108;
    *(uint8_t*)0x7fff001fee33 = t109;
    *(uint8_t*)0x7fff001fee32 = t110;
    *(uint8_t*)0x7fff001fee31 = t111;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14232ab4f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x14232ab73: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x14232ab87: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x14232ab97: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7df228acaa5e70aa;

    // 0x14232aba1: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2889;

    // 0x14232abad: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2904;

    // 0x14232abc0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9684fdf97f297e46;

    // 0x14232abc7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2934;

    // 0x14232abd5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9684fdf97f297e45;

    // 0x14232abfc: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2971;

    // 0x14232ac0a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x14232ac3b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t133;
    *(uint8_t*)0x7fff001fed0e = t134;
    *(uint8_t*)0x7fff001fed0d = t135;
    *(uint8_t*)0x7fff001fed0c = t136;
    *(uint8_t*)0x7fff001fed0b = t137;
    *(uint8_t*)0x7fff001fed0a = t138;
    *(uint8_t*)0x7fff001fed09 = t139;
    *(uint64_t*)0x7fff001fed08 = v3038;

    // 0x14232ac49: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3065;

    // 0x14232ac55: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t140;
    *(uint8_t*)0x7fff001fed9e = t141;
    *(uint8_t*)0x7fff001fed9d = t142;
    *(uint8_t*)0x7fff001fed9c = t143;
    *(uint8_t*)0x7fff001fed9b = t144;
    *(uint8_t*)0x7fff001fed9a = t145;
    *(uint8_t*)0x7fff001fed99 = t146;
    *(uint64_t*)0x7fff001fed98 = v3078;

    // 0x14232ac61: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3091;

    // 0x14232ac6a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t147;
    *(uint8_t*)0x7fff001fedbe = t148;
    *(uint8_t*)0x7fff001fedbd = t149;
    *(uint8_t*)0x7fff001fedbc = t150;
    *(uint8_t*)0x7fff001fedbb = t151;
    *(uint8_t*)0x7fff001fedba = t152;
    *(uint8_t*)0x7fff001fedb9 = t153;
    *(uint64_t*)0x7fff001fedb8 = v3104;

    // 0x14232ac76: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t154;
    *(uint8_t*)0x7fff001fedb6 = t155;
    *(uint8_t*)0x7fff001fedb5 = t156;
    *(uint8_t*)0x7fff001fedb4 = t157;
    *(uint8_t*)0x7fff001fedb3 = t158;
    *(uint8_t*)0x7fff001fedb2 = t159;
    *(uint8_t*)0x7fff001fedb1 = t160;
    *(uint64_t*)0x7fff001fedb0 = v3117;

    // 0x14232ac82: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t161;
    *(uint8_t*)0x7fff001fed16 = t162;
    *(uint8_t*)0x7fff001fed15 = t163;
    *(uint8_t*)0x7fff001fed14 = t164;
    *(uint8_t*)0x7fff001fed13 = t165;
    *(uint8_t*)0x7fff001fed12 = t166;
    *(uint8_t*)0x7fff001fed11 = t167;
    *(uint64_t*)0x7fff001fed10 = v3130;

    // 0x14232ac91: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3143;

    // 0x14232ac9d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t168;
    *(uint8_t*)0x7fff001fedae = t169;
    *(uint8_t*)0x7fff001fedad = t170;
    *(uint8_t*)0x7fff001fedac = t171;
    *(uint8_t*)0x7fff001fedab = t172;
    *(uint8_t*)0x7fff001fedaa = t173;
    *(uint8_t*)0x7fff001feda9 = t174;
    *(uint64_t*)0x7fff001feda8 = v3156;

    // 0x14232acac: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3169;

    // 0x14232acbb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t175;
    *(uint8_t*)0x7fff001fed96 = t176;
    *(uint8_t*)0x7fff001fed95 = t177;
    *(uint8_t*)0x7fff001fed94 = t178;
    *(uint8_t*)0x7fff001fed93 = t179;
    *(uint8_t*)0x7fff001fed92 = t180;
    *(uint8_t*)0x7fff001fed91 = t181;
    *(uint64_t*)0x7fff001fed90 = v3182;

    // 0x14232acca: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3195;

    // 0x14232acd9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t182;
    *(uint8_t*)0x7fff001fece6 = t183;
    *(uint8_t*)0x7fff001fece5 = t184;
    *(uint8_t*)0x7fff001fece4 = t185;
    *(uint8_t*)0x7fff001fece3 = t186;
    *(uint8_t*)0x7fff001fece2 = t187;
    *(uint8_t*)0x7fff001fece1 = t188;
    *(uint64_t*)0x7fff001fece0 = v3208;

    // 0x14232ace8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t189;
    *(uint8_t*)0x7fff001fecde = t190;
    *(uint8_t*)0x7fff001fecdd = t191;
    *(uint8_t*)0x7fff001fecdc = t192;
    *(uint8_t*)0x7fff001fecdb = t193;
    *(uint8_t*)0x7fff001fecda = t194;
    *(uint8_t*)0x7fff001fecd9 = t195;
    *(uint64_t*)0x7fff001fecd8 = v3221;

    // 0x14232acfd: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3057;

    // 0x14232ad18: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t196;
    *(uint8_t*)0x7fff001fecee = t197;
    *(uint8_t*)0x7fff001feced = t198;
    *(uint8_t*)0x7fff001fecec = t199;
    *(uint8_t*)0x7fff001feceb = t200;
    *(uint8_t*)0x7fff001fecea = t201;
    *(uint8_t*)0x7fff001fece9 = t202;
    *(uint64_t*)0x7fff001fece8 = v3276;

    // 0x14232ad37: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14232ad4a: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x14232ad61: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14232ad67: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14232adb4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3483;

    // 0x14232ae04: cmp rdx, rsi
    *(bytes<0>*)<sym> = t203;

    // 0x14232ae07: adc eax, ecx
    *(bytes<0>*)<sym> = t204;

    // 0x14232ae2a: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xe9;

    // 0x14232ae31: cmp r8b, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x14232ae6b: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3022;

    // 0x14232ae96: cmp si, 1
    *(bytes<0>*)<sym> = 0x1b0d;

    // 0x14232aeae: cmp dx, 1
    *(bytes<0>*)<sym> = 0x1b9d;

    // 0x14232af04: cmp rbx, rax
    *(bytes<0>*)<sym> = v3924;

    // 0x14232af0a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3862;

    // 0x14232af0e: mov dword ptr [r8 + rcx], esi
    *(uint32_t*)0x7fff001fed58 = 0x42a41b0e;

    // 0x14232af12: cmp esi, 1
    *(bytes<0>*)<sym> = 0x42a41b0d;

    // 0x14232b046: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4376;

    // 0x14232b110: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xffc03dc3;

    // 0x14232b139: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffc00501;

    // 0x14232b141: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffaff;

    // 0x14232b200: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v4748;

    // 0x14232b246: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v4993;

    // 0x14232b29e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x84f1cb22aea4830d;

    // 0x14232b2cf: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5156;

    // 0x14232b31f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5263;

    // 0x14232b365: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5350;

    // 0x14232b3ad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xefd15aa7b55e61a1;

    // 0x14232b3b4: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5454;

    // 0x14232b3c5: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5471;

    // 0x14232b3fb: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5542;

    // 0x14232b4c8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5781;

    // 0x14232b4ea: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5828;

    // 0x14232b519: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4557;

    // 0x14232b554: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9d67aa321578780b;

    // 0x14232b584: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6005;

    // 0x14232b595: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v6034;

    // 0x14232b6a6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6353;

    // 0x14232b7db: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6704;

    // 0x14232b80b: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v6772;

    // 0x14232b853: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6874;

    // 0x14232b893: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6927;

    // 0x14232b89b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6945;

    // 0x14232b8f4: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v6674;

    // 0x14232b90c: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v6858;

    // 0x14232b916: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t205;
    *(uint8_t*)0x7fff001fed9e = t206;
    *(uint8_t*)0x7fff001fed9d = t207;
    *(uint8_t*)0x7fff001fed9c = t208;
    *(uint8_t*)0x7fff001fed9b = t209;
    *(uint8_t*)0x7fff001fed9a = t210;
    *(uint8_t*)0x7fff001fed99 = t211;
    *(uint64_t*)0x7fff001fed98 = v7099;

    // 0x14232b9a8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v7249;

    // 0x14232b9af: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7271;

    // 0x14232ba1c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7403;

    // 0x14232ba89: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7541;

    // 0x14232bafa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7674;

    // 0x14232bb0c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7705;

    // 0x14232bb4e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7776;

    // 0x14232bb89: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7825;

    // 0x14232bc9a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8097;

    // 0x14232bce1: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xffffc23d;

    // 0x14232bd07: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffb00;

    // 0x14232bd14: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v8268;

    // 0x14232bd1f: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v8281;

    // 0x14232bd28: mov qword ptr [r12 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v8294;

    // 0x14232bd31: mov qword ptr [r12 + 0x50], rsi
    *(uint64_t*)0x7fff001fee90 = v8307;

    // 0x14232bd3a: mov qword ptr [r12 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v8320;

    // 0x14232bd42: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v7640;

    // 0x14232bd4e: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v8344;

    // 0x14232bd5d: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v8357;

    // 0x14232bd69: mov qword ptr [r12 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v8370;

    // 0x14232bd71: mov qword ptr [r12 + 0x108], r11
    *(uint64_t*)0x7fff001fef48 = v7925;

    // 0x14232bd80: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v8394;

    // 0x14232bd8c: mov qword ptr [r12 + 0x128], r14
    *(uint64_t*)0x7fff001fef68 = v7991;

    // 0x14232bd96: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x500;

    // 0x14232bdfc: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v8535;

    // 0x14232beae: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v8717;

    // 0x14232bf16: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
    *(uint64_t*)0x7fff001fefb0 = v8827;

    // 0x14232bfee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9066;

    // 0x14189c919: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v9228;

    // 0x14189c970: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf1964cd2541df406;

    // 0x14189c97a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9319;

    // 0x14189c986: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v9334;

    // 0x14189c99a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x2fd73ddc9598a5ea;

    // 0x14189c9a1: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9364;

    // 0x14189c9b2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x2fd73ddc9598a5e9;

    // 0x14189c9b9: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v9394;

    // 0x14189c9fb: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9407;

    // 0x14189ca09: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t240;
    *(uint8_t*)0x7fff001fed1e = t241;
    *(uint8_t*)0x7fff001fed1d = t242;
    *(uint8_t*)0x7fff001fed1c = t243;
    *(uint8_t*)0x7fff001fed1b = t244;
    *(uint8_t*)0x7fff001fed1a = t245;
    *(uint8_t*)0x7fff001fed19 = t246;
    *(uint64_t*)0x7fff001fed18 = v9476;

    // 0x14189ca13: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9495;

    // 0x14189ca1e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t247;
    *(uint8_t*)0x7fff001fedf6 = t248;
    *(uint8_t*)0x7fff001fedf5 = t249;
    *(uint8_t*)0x7fff001fedf4 = t250;
    *(uint8_t*)0x7fff001fedf3 = t251;
    *(uint8_t*)0x7fff001fedf2 = t252;
    *(uint8_t*)0x7fff001fedf1 = t253;
    *(uint64_t*)0x7fff001fedf0 = v9508;

    // 0x14189ca26: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t254;
    *(uint8_t*)0x7fff001fee16 = t255;
    *(uint8_t*)0x7fff001fee15 = t256;
    *(uint8_t*)0x7fff001fee14 = t257;
    *(uint8_t*)0x7fff001fee13 = t258;
    *(uint8_t*)0x7fff001fee12 = t259;
    *(uint8_t*)0x7fff001fee11 = t260;
    *(uint64_t*)0x7fff001fee10 = v9521;

    // 0x14189ca2e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9534;

    // 0x14189ca36: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9547;

    // 0x14189ca41: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v9560;

    // 0x14189ca4f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9573;

    // 0x14189ca5d: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v9586;

    // 0x14189ca6b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9599;

    // 0x14189ca79: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v9612;

    // 0x14189ca87: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v9625;

    // 0x14189ca95: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9638;

    // 0x14189caa0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9651;

    // 0x14189caab: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v9664;

    // 0x14189cab9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t261;
    *(uint8_t*)0x7fff001fecf6 = t262;
    *(uint8_t*)0x7fff001fecf5 = t263;
    *(uint8_t*)0x7fff001fecf4 = t264;
    *(uint8_t*)0x7fff001fecf3 = t265;
    *(uint8_t*)0x7fff001fecf2 = t266;
    *(uint8_t*)0x7fff001fecf1 = t267;
    *(uint64_t*)0x7fff001fecf0 = v9677;

    // 0x14189caca: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v9449;

    // 0x14189cb06: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v9754;

    // 0x14189cb17: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v9754;

    // 0x14189cb27: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc1e54a0dbecdfb80;

    // 0x14189cb2d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9799;

    // 0x14189cb43: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9816;

    // 0x14189cb6f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc;

    // 0x14189cc89: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x5a7;

    // 0x14189cca8: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffffc53;

    // 0x14189ccb1: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x453;

    // 0x14189ccf1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10383;

    // 0x14189cd83: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v10550;

    // 0x14189cd9b: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x14189cdd6: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v10647;

    // 0x14189ce11: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v10647;

    // 0x14189ce39: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x30;

    // 0x14189ce51: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189cf0e: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xcb;
    *(uint64_t*)0x7fff001ff008 = v11015;

    // 0x14189cfe9: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v11274;

    // 0x14189d03f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe28eb73f4996a848;

    // 0x14189d04f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v11390;

    // 0x14189d106: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11603;

    // 0x14189d11e: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v11635;

    // 0x14189d135: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v10970;

    // 0x14189d172: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v11742;

    // 0x14189d1aa: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v11806;

    // 0x14189d1b8: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v11835;

    // 0x14189d29e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v12101;

    // 0x14189d2e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c0fa556ead0f184;

    // 0x14189d2fb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12208;

    // 0x14189d32e: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v12279;

    // 0x14189d436: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v11003;

    // 0x14189d465: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v12632;

    // 0x14189d4b1: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v12678;

    // 0x14189d4b8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12760;

    // 0x14189d551: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v12936;

    // 0x14189d594: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189d5ba: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189d5c1: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189d60f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13223;

    // 0x14189d621: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13255;

    // 0x14189d6a7: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v13425;

    // 0x14189d6ab: mov qword ptr [r13 + 8], r9
    *(uint64_t*)0x7fff001fee48 = v12958;

    // 0x14189d6af: mov qword ptr [r13 + 0x30], r12
    *(uint64_t*)0x7fff001fee70 = v13245;

    // 0x14189d6b3: mov qword ptr [r13 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v13406;

    // 0x14189d6d2: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v13507;

    // 0x14189d6ed: mov qword ptr [r13 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v13535;

    // 0x14189d6f5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v13554;

    // 0x14189d704: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13569;

    // 0x14189d727: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13599;

    // 0x14189d732: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v13622;

    // 0x14189d77f: mov qword ptr [r13 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v13683;

    // 0x14189d7a6: mov qword ptr [r13 + 0xe8], rcx
    *(uint64_t*)0x7fff001fef28 = v13723;

    // 0x14189d87b: mov qword ptr [rsi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v13972;

    // 0x14189d8f6: mov qword ptr [rsi + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v14118;

    // 0x14189d91b: mov qword ptr [rsi + 0x100], rax
    *(uint64_t*)0x7fff001fef40 = v14147;

    // 0x14189d9c1: mov qword ptr [rsi + 0x108], rbx
    *(uint64_t*)0x7fff001fef48 = v14326;

    // 0x14189d9e4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v14357;

    // 0x14189da38: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v14428;

    // 0x14189dad3: mov qword ptr [r8 + 0x120], r14
    *(uint64_t*)0x7fff001fef60 = v14590;

    // 0x14189db4b: mov qword ptr [r8 + 0x150], r14
    *(uint64_t*)0x7fff001fef90 = v14715;

    // 0x14189dbb3: mov qword ptr [r14 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v14828;

    // 0x14189dbd3: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v14863;

    // 0x14189dc55: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15010;

    // 0x14047bba8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14047bbac;

    // 0x14023cbee: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v15261;

    // 0x14023cbf0: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v15237;

    // 0x14023cbf2: push r13
    *(uint8_t*)0x7fff001fefe7 = 0x9c;
    *(uint8_t*)0x7fff001fefe6 = 0x38;
    *(uint8_t*)0x7fff001fefe5 = 0x99;
    *(uint8_t*)0x7fff001fefe4 = 0x2c;
    *(uint8_t*)0x7fff001fefe3 = 0x76;
    *(uint8_t*)0x7fff001fefe2 = 0x3;
    *(uint8_t*)0x7fff001fefe1 = 0xc6;
    *(uint64_t*)0x7fff001fefe0 = v15259;

    // 0x14023cbf4: push r12
    *(uint64_t*)0x7fff001fefd8 = v15235;

    // 0x14023cbf6: push rsi
    *(uint64_t*)0x7fff001fefd0 = v15245;

    // 0x14023cbf7: push rdi
    *(uint64_t*)0x7fff001fefc8 = v15277;

    // 0x14023cbf8: push rbp
    *(uint64_t*)0x7fff001fefc0 = v15267;

    // 0x14023cbf9: push rbx
    *(uint64_t*)0x7fff001fefb8 = v15275;

    // 0x14023cc26: test r8, r8
    *(bytes<0>*)<sym> = v15231;

    // 0x14023cc32: test r9, r9
    *(bytes<0>*)<sym> = v15255;

    // 0x14023cc3e: cmp byte ptr [r8 + 0x39], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14023cc53: cmp byte ptr [rsi + 0x38], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14023cd54: mov qword ptr [rsp + 0x20], rdi
    *(uint64_t*)0x7fff001fefb0 = v15407;

    // 0x14023cd5c: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14023cdd5: cmp byte ptr [rsi + 0x38], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14047bbb4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14047bbb9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v15511;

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
    *(uint64_t*)0x7fff001fee70 = v15529;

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
    *(uint64_t*)0x7fff001fee88 = v15553;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint64_t*)0x7fff001fee90 = v15559;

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
    *(uint64_t*)0x7fff001feec8 = v15550;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15411;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v15774;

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
    *(uint64_t*)0x7fff001fee30 = v15788;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v15822;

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
    *(uint8_t*)0x7fff001fee2e = 0x51;
    *(uint8_t*)0x7fff001fee2d = 0xaf;
    *(uint8_t*)0x7fff001fee2c = 0xd7;
    *(uint8_t*)0x7fff001fee2b = 0xed;
    *(uint8_t*)0x7fff001fee2a = 0x55;
    *(uint8_t*)0x7fff001fee29 = 0x8c;
    *(uint64_t*)0x7fff001fee28 = v15835;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee20 = v15541;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v15897;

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
    *(uint64_t*)0x7fff001fef28 = v15255;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v15913;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint64_t*)0x7fff001fef38 = v15556;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef40 = v15562;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v15263;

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
    *(uint64_t*)0x7fff001fef60 = v15544;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v15269;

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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x40;
    *(uint8_t*)0x7fff001fef92 = 0x33;
    *(uint8_t*)0x7fff001fef91 = 0x52;
    *(uint64_t*)0x7fff001fef90 = v15910;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x1c;
    *(uint8_t*)0x7fff001fef99 = 0x17;
    *(uint64_t*)0x7fff001fef98 = v15547;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x3;
    *(uint8_t*)0x7fff001fefb1 = 0x8d;
    *(uint64_t*)0x7fff001fefb0 = v15437;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047bbc3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16184;

    // 0x140015264: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v16217;

    // 0x140015275: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe8;
    *(uint8_t*)0x7fff001fefde = 0x8f;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0x10;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v16238;

    // 0x141d7b630: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v15544;

    // 0x141d7b648: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x3;
    *(uint8_t*)0x7fff001fec91 = 0x8d;
    *(uint64_t*)0x7fff001fec90 = v16301;

    // 0x141d7b67b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x83;
    *(uint8_t*)0x7fff001fed06 = 0xd4;
    *(uint8_t*)0x7fff001fed05 = 0xae;
    *(uint8_t*)0x7fff001fed04 = 0x8f;
    *(uint8_t*)0x7fff001fed03 = 0xba;
    *(uint8_t*)0x7fff001fed02 = 0xd4;
    *(uint8_t*)0x7fff001fed01 = 0x82;
    *(uint64_t*)0x7fff001fed00 = v16327;

    // 0x141d7b685: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v16357;

    // 0x141d7b699: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v16379;

    // 0x141d7b6b2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v16415;

    // 0x141d7b6be: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v16442;

    // 0x141d7b6db: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v16472;

    // 0x141d7b6ef: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16520;

    // 0x141d7b70a: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfc13c6b8;

    // 0x141d7b70f: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v16180;

    // 0x141d7b719: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xfc140000;

    // 0x141d7b742: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v16648;

    // 0x141d7b763: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0xf0fa2868;

    // 0x141d7b77c: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0xf05d798;

    // 0x141d7b79f: cmp esi, eax
    *(bytes<0>*)<sym> = 0xf0fe0000;

    // 0x141d7b7b2: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x141d7b7c6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16847;

    // 0x141d7b7ec: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v16885;

    // 0x141d7b7fa: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x79155cd072a19a19;

    // 0x141d7b7fd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d7b80d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x79155cd072a19a1a;

    // 0x141d7b817: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v16929;

    // 0x141d7b822: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v16944;

    // 0x141d7b8d1: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v17052;

    // 0x141d7b8e9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17161;

    // 0x141d7b8f6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x5b;
    *(uint8_t*)0x7fff001fed26 = 0xf0;
    *(uint8_t*)0x7fff001fed25 = 0xdd;
    *(uint8_t*)0x7fff001fed24 = 0x78;
    *(uint8_t*)0x7fff001fed23 = 0x84;
    *(uint8_t*)0x7fff001fed22 = 0xc;
    *(uint8_t*)0x7fff001fed21 = 0x29;
    *(uint64_t*)0x7fff001fed20 = v16876;

    // 0x141d7b943: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8fd17b0fb6948f56;

    // 0x141d7b953: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17287;

    // 0x141d7b993: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x7d8000;

    // 0x141d7b9ac: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xf81fc000;

    // 0x141d7b9b7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x141d7b9d3: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x8b;
    *(uint8_t*)0x7fff001fecce = 0x7e;
    *(uint8_t*)0x7fff001feccd = 0xb;
    *(uint8_t*)0x7fff001feccc = 0xaf;
    *(uint8_t*)0x7fff001feccb = 0x30;
    *(uint8_t*)0x7fff001fecca = 0x7d;
    *(uint8_t*)0x7fff001fecc9 = 0x87;
    *(uint64_t*)0x7fff001fecc8 = v17502;

    // 0x141d7b9ef: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v17526;

    // 0x141d7b9f9: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x95;
    *(uint8_t*)0x7fff001fed0e = 0x2;
    *(uint8_t*)0x7fff001fed0d = 0xd2;
    *(uint8_t*)0x7fff001fed0c = 0x98;
    *(uint8_t*)0x7fff001fed0b = 0x76;
    *(uint8_t*)0x7fff001fed0a = 0x51;
    *(uint8_t*)0x7fff001fed09 = 0xbd;
    *(uint64_t*)0x7fff001fed08 = v17545;

    // 0x141d7ba04: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17558;

    // 0x141d7ba0c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x9c;
    *(uint8_t*)0x7fff001fecd6 = 0x38;
    *(uint8_t*)0x7fff001fecd5 = 0x99;
    *(uint8_t*)0x7fff001fecd4 = 0x2c;
    *(uint8_t*)0x7fff001fecd3 = 0x76;
    *(uint8_t*)0x7fff001fecd2 = 0x3;
    *(uint8_t*)0x7fff001fecd1 = 0xc6;
    *(uint64_t*)0x7fff001fecd0 = v17571;

    // 0x141d7ba17: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v17584;

    // 0x141d7ba22: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v17597;

    // 0x141d7ba2d: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x1c;
    *(uint8_t*)0x7fff001fecb9 = 0x17;
    *(uint64_t*)0x7fff001fecb8 = v17610;

    // 0x141d7ba3b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0x51;
    *(uint8_t*)0x7fff001fed3d = 0xaf;
    *(uint8_t*)0x7fff001fed3c = 0xd7;
    *(uint8_t*)0x7fff001fed3b = 0xed;
    *(uint8_t*)0x7fff001fed3a = 0x55;
    *(uint8_t*)0x7fff001fed39 = 0x8c;
    *(uint64_t*)0x7fff001fed38 = v17623;

    // 0x141d7ba49: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v17636;

    // 0x141d7ba57: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v17649;

    // 0x141d7ba65: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17662;

    // 0x141d7ba73: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x33;
    *(uint8_t*)0x7fff001fed41 = 0x52;
    *(uint64_t*)0x7fff001fed40 = v17675;

    // 0x141d7ba81: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x1c;
    *(uint8_t*)0x7fff001fed19 = 0x17;
    *(uint64_t*)0x7fff001fed18 = v17688;

    // 0x141d7ba93: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17703;

    // 0x141d7bab6: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v17729;

    // 0x141d7badf: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v17720;

    // 0x141d7bae6: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v17746;

    // 0x141d7baf1: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v17813;

    // 0x141d7baff: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v17830;

    // 0x141d7bb21: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x96;
    *(uint8_t*)0x7fff001fed36 = 0x6c;
    *(uint8_t*)0x7fff001fed35 = 0x34;
    *(uint8_t*)0x7fff001fed34 = 0x46;
    *(uint8_t*)0x7fff001fed33 = 0x84;
    *(uint8_t*)0x7fff001fed32 = 0x47;
    *(uint8_t*)0x7fff001fed31 = 0x88;
    *(uint64_t*)0x7fff001fed30 = v17783;

    // 0x141d7bb2a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17896;

    // 0x141d7bb35: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16967;

    // 0x141d7bb43: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17939;

    // 0x141d7bb55: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xe5;
    *(uint8_t*)0x7fff001fecc6 = 0xcb;
    *(uint8_t*)0x7fff001fecc5 = 0xe6;
    *(uint8_t*)0x7fff001fecc4 = 0xf4;
    *(uint8_t*)0x7fff001fecc3 = 0xcc;
    *(uint8_t*)0x7fff001fecc2 = 0x99;
    *(uint8_t*)0x7fff001fecc1 = 0x1;
    *(uint64_t*)0x7fff001fecc0 = v17960;

    // 0x141d7bb5f: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v17975;

    // 0x141d7bb71: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v17996;

    // 0x141d7bb93: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18036;

    // 0x141d7bb9c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v18055;

    // 0x141d7bbb3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18080;

    // 0x141d7bbdf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18137;

    // 0x141d7bbfa: mov dword ptr [rbp - 0xd0], r15d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141d7bc0b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfbb877e6;

    // 0x141d7bc12: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v18220;

    // 0x141d7bc19: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfbb877e6;

    // 0x141d7bc26: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x66c34468;

    // 0x141d7bc31: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7bc7c: cmp qword ptr [rbp - 0xc0], rbx
    *(bytes<0>*)<sym> = v17813;

    // 0x141d7bc92: cmp rsi, rbx
    *(bytes<0>*)<sym> = v18119;

    // 0x141d7bcfc: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x6c34468;

    // 0x141d7bd0a: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xf93cbb98;

    // 0x141d7bd20: cmp dword ptr [rbp - 0xd0], edi
    *(bytes<0>*)<sym> = 0xf93cbb98;

    // 0x141d7bd31: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x6c34468;

    // 0x141d7bd5e: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7bd63: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7bd98: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x96;
    *(uint8_t*)0x7fff001fee06 = 0x6c;
    *(uint8_t*)0x7fff001fee05 = 0x34;
    *(uint8_t*)0x7fff001fee04 = 0x46;
    *(uint8_t*)0x7fff001fee03 = 0x84;
    *(uint8_t*)0x7fff001fee02 = 0x47;
    *(uint8_t*)0x7fff001fee01 = 0x88;
    *(uint64_t*)0x7fff001fee00 = v18783;

    // 0x141d7be29: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7beab: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xfe;
    *(uint8_t*)0x7fff001feceb = 0xbf;
    *(uint8_t*)0x7fff001fecea = 0xcc;
    *(uint8_t*)0x7fff001fece9 = 0xad;
    *(uint64_t*)0x7fff001fece8 = v18941;

    // 0x141d7bed4: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v19046;

    // 0x141d7bf26: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a7cd5f8a460416;

    // 0x141d7bf34: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fec8f = 0x96;
    *(uint8_t*)0x7fff001fec8e = 0x6c;
    *(uint8_t*)0x7fff001fec8d = 0x34;
    *(uint8_t*)0x7fff001fec8c = 0x46;
    *(uint64_t*)0x7fff001fec88 = v18790;

    // 0x141d7bf45: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19258;

    // 0x141d7bf92: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x40c2970;

    // 0x141d7bfae: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0xf0dd788;

    // 0x141d7bfd9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v19450;

    // 0x141d7c084: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v19655;

    // 0x141d7c08d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19681;

    // 0x141d7c0a7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19472;

    // 0x141d7c0dd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19774;

    // 0x141d7c17c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x49;
    *(uint8_t*)0x7fff001fece2 = 0x60;
    *(uint8_t*)0x7fff001fece1 = 0x27;
    *(uint64_t*)0x7fff001fece0 = v19811;

    // 0x141d7c206: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x44;
    *(uint8_t*)0x7fff001fecde = 0x45;
    *(uint8_t*)0x7fff001fecdd = 0x6e;
    *(uint8_t*)0x7fff001fecdc = 0x2d;
    *(uint8_t*)0x7fff001fecdb = 0x49;
    *(uint8_t*)0x7fff001fecda = 0x60;
    *(uint8_t*)0x7fff001fecd9 = 0x27;
    *(uint64_t*)0x7fff001fecd8 = v19807;

    // 0x141d7c21a: cmp r14w, 1
    *(bytes<0>*)<sym> = 0x18ef;

    // 0x141d7c230: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xffffeb01;

    // 0x141d7c236: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x1bf1;

    // 0x141d7c289: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20325;

    // 0x141d7c293: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19796;

    // 0x141d7c29a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20351;

    // 0x141d7c2b0: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xec;
    *(uint64_t*)0x7fff001fecf0 = v20383;

    // 0x141d7c327: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x20;
    *(uint8_t*)0x7fff001fed66 = 0x53;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0x77;
    *(uint8_t*)0x7fff001fed63 = 0xc;
    *(uint8_t*)0x7fff001fed62 = 0xfb;
    *(uint8_t*)0x7fff001fed61 = 0x41;
    *(uint64_t*)0x7fff001fed60 = v20521;

    // 0x141d7c349: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20555;

    // 0x141d7c464: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v20875;

    // 0x141d7c47e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20910;

    // 0x141d7c489: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v20925;

    // 0x141d7c494: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20942;

    // 0x141d7c4df: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x5d;
    *(uint8_t*)0x7fff001fed6e = 0x47;
    *(uint8_t*)0x7fff001fed6d = 0xc0;
    *(uint8_t*)0x7fff001fed6c = 0xdc;
    *(uint8_t*)0x7fff001fed6b = 0x7e;
    *(uint8_t*)0x7fff001fed6a = 0xef;
    *(uint8_t*)0x7fff001fed69 = 0xe7;
    *(uint64_t*)0x7fff001fed68 = v21039;

    // 0x141d7c62b: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141d7c63c: cmp r10, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7c64e: mov dword ptr [rdi + rdx], eax
    *(uint8_t*)0x7fff001fec8b = 0x84;
    *(uint8_t*)0x7fff001fec8a = 0x47;
    *(uint8_t*)0x7fff001fec89 = 0x88;
    *(uint32_t*)0x7fff001fec88 = 0x8447881a;

    // 0x141d7c6b3: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x77;
    *(uint8_t*)0x7fff001fedde = 0x87;
    *(uint8_t*)0x7fff001feddd = 0x4b;
    *(uint8_t*)0x7fff001feddc = 0x93;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0x6a;
    *(uint8_t*)0x7fff001fedd9 = 0x86;
    *(uint64_t*)0x7fff001fedd8 = v21614;

    // 0x141d7c6ff: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa4;
    *(uint8_t*)0x7fff001fedee = 0xce;
    *(uint8_t*)0x7fff001feded = 0x54;
    *(uint8_t*)0x7fff001fedec = 0x93;
    *(uint8_t*)0x7fff001fedeb = 0x34;
    *(uint8_t*)0x7fff001fedea = 0x1e;
    *(uint8_t*)0x7fff001fede9 = 0x4e;
    *(uint64_t*)0x7fff001fede8 = v21728;

    // 0x141d7c763: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21812;

    // 0x141d7c770: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21801;

    // 0x141d7c77b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21832;

    // 0x141d7c79f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x9c;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x99;
    *(uint8_t*)0x7fff001feda4 = 0x2c;
    *(uint8_t*)0x7fff001feda3 = 0x76;
    *(uint8_t*)0x7fff001feda2 = 0x3;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v21887;

    // 0x141d7c84f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21830;

    // 0x141d7c85d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21810;

    // 0x141d7c8e9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v22281;

    // 0x141d7c97b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v22422;

    // 0x141d7ca1f: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21799;

    // 0x141d7cad4: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0xce;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x93;
    *(uint8_t*)0x7fff001fee43 = 0x34;
    *(uint8_t*)0x7fff001fee42 = 0x1e;
    *(uint8_t*)0x7fff001fee41 = 0x4e;
    *(uint64_t*)0x7fff001fee40 = v22836;

    // 0x141d7cad8: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v21869;

    // 0x141d7cae3: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x9c;
    *(uint8_t*)0x7fff001fee76 = 0x38;
    *(uint8_t*)0x7fff001fee75 = 0x99;
    *(uint8_t*)0x7fff001fee74 = 0x2c;
    *(uint8_t*)0x7fff001fee73 = 0x76;
    *(uint8_t*)0x7fff001fee72 = 0x3;
    *(uint8_t*)0x7fff001fee71 = 0xc6;
    *(uint64_t*)0x7fff001fee70 = v22860;

    // 0x141d7cae7: mov qword ptr [r13 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0xa3;
    *(uint8_t*)0x7fff001fee8e = 0x2c;
    *(uint8_t*)0x7fff001fee8d = 0x64;
    *(uint8_t*)0x7fff001fee8c = 0x5;
    *(uint8_t*)0x7fff001fee8b = 0x83;
    *(uint8_t*)0x7fff001fee8a = 0x5e;
    *(uint8_t*)0x7fff001fee89 = 0xb7;
    *(uint64_t*)0x7fff001fee88 = v22126;

    // 0x141d7caef: mov qword ptr [r13 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x6b;
    *(uint8_t*)0x7fff001fee96 = 0x63;
    *(uint8_t*)0x7fff001fee95 = 0x92;
    *(uint8_t*)0x7fff001fee94 = 0xda;
    *(uint8_t*)0x7fff001fee93 = 0x77;
    *(uint8_t*)0x7fff001fee92 = 0x9c;
    *(uint8_t*)0x7fff001fee91 = 0x94;
    *(uint64_t*)0x7fff001fee90 = v22884;

    // 0x141d7caf7: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0xf9;
    *(uint8_t*)0x7fff001feece = 0x33;
    *(uint8_t*)0x7fff001feecd = 0x67;
    *(uint8_t*)0x7fff001feecc = 0x74;
    *(uint8_t*)0x7fff001feecb = 0x53;
    *(uint8_t*)0x7fff001feeca = 0x6a;
    *(uint8_t*)0x7fff001feec9 = 0x8f;
    *(uint64_t*)0x7fff001feec8 = v22897;

    // 0x141d7cafe: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x1c;
    *(uint8_t*)0x7fff001fef29 = 0x17;
    *(uint64_t*)0x7fff001fef28 = v22451;

    // 0x141d7cb05: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xff;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0xd7;
    *(uint8_t*)0x7fff001fef33 = 0xed;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v22706;

    // 0x141d7cb0c: mov qword ptr [r13 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x9c;
    *(uint8_t*)0x7fff001fef3e = 0x38;
    *(uint8_t*)0x7fff001fef3d = 0x99;
    *(uint8_t*)0x7fff001fef3c = 0x2c;
    *(uint8_t*)0x7fff001fef3b = 0x76;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = v22802;

    // 0x141d7cb61: mov qword ptr [r13 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = 0xd9;
    *(uint8_t*)0x7fff001fef46 = 0xf;
    *(uint8_t*)0x7fff001fef45 = 0x87;
    *(uint8_t*)0x7fff001fef44 = 0x9f;
    *(uint8_t*)0x7fff001fef43 = 0x88;
    *(uint8_t*)0x7fff001fef42 = 0xd4;
    *(uint8_t*)0x7fff001fef41 = 0x47;
    *(uint64_t*)0x7fff001fef40 = v23032;

    // 0x141d7cb8c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x72;
    *(uint8_t*)0x7fff001fede6 = 0xb1;
    *(uint8_t*)0x7fff001fede5 = 0x31;
    *(uint8_t*)0x7fff001fede4 = 0xc1;
    *(uint8_t*)0x7fff001fede3 = 0xfe;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x5d;
    *(uint64_t*)0x7fff001fede0 = v23059;

    // 0x141d7cb93: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe8;
    *(uint8_t*)0x7fff001fedc6 = 0xad;
    *(uint8_t*)0x7fff001fedc5 = 0x56;
    *(uint8_t*)0x7fff001fedc4 = 0x86;
    *(uint8_t*)0x7fff001fedc3 = 0xba;
    *(uint8_t*)0x7fff001fedc2 = 0x87;
    *(uint8_t*)0x7fff001fedc1 = 0x19;
    *(uint64_t*)0x7fff001fedc0 = v23074;

    // 0x141d7cb9b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23093;

    // 0x141d7cbae: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0x87;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0xd6;
    *(uint8_t*)0x7fff001fed8b = 0x25;
    *(uint8_t*)0x7fff001fed8a = 0xb5;
    *(uint8_t*)0x7fff001fed89 = 0x3b;
    *(uint64_t*)0x7fff001fed88 = v23110;

    // 0x141d7cbc7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23131;

    // 0x141d7cca1: mov qword ptr [rsi + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23350;

    // 0x141d7cd34: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v23495;

    // 0x141d7cd59: mov qword ptr [rsi + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23524;
```
