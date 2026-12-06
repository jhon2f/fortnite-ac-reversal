# Devirtualized pseudocode — chain driver_14042ea40

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ea40` |
| seed | `0xd65ffc9713051921` |
| insns_emulated | `4000` |
| expected_insns | `1111` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590cbe6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1027 |
| raw mem_writes | 6960 |
| stmts after lifting | 7987 |
| constant-only writes before fold | 7288 |
| constant-only writes after fold  | 7288 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 6499 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590cbe8
```

## CSE common sub-expressions

```
    t1 = (v6202 * v6204)
    t2 = (v6194 + v6204)
    t3 = concat(extract<63:8>(v6204), 0x0)
    t4 = concat(extract<63:8>(v6204), 0xe0)
    t5 = (v6206 + v6194)
    t6 = (v6303 - v6335)
    t7 = (v6319 - v6335)
    t8 = (v6461 - v6463)
    t9 = (v6489 + v6463)
   t10 = (v6561 * v6563)
   t11 = zext<?>(v6607)
   t12 = zext<?>(v6615)
   t13 = zext<?>(v6632)
   t14 = zext<?>(v6635)
   t15 = zext<?>(v6643)
   t16 = (v6605 >> 0x18)
   t17 = zext<?>(v6665)
   t18 = zext<?>(v6668)
   t19 = zext<?>(v6687)
   t20 = zext<?>(v6690)
   t21 = concat(0x0, (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v6742)
   t23 = zext<?>(v6758)
   t24 = zext<?>(v6767)
   t25 = (v6759 << 0x18)
   t26 = (v6789 >> 0x30)
   t27 = zext<?>(v6829)
   t28 = concat(0x0, (((~(v6901) & ~(v6905)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v6983)
   t30 = zext<?>(v6992)
   t31 = concat(0x0, ((v7013 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v7017)
   t33 = zext<?>(v7025)
   t34 = zext<?>(v7033)
   t35 = zext<?>(v7044)
   t36 = zext<?>(v7061)
   t37 = (v7072 & v6782)
   t38 = (v7070 << 0x30)
   t39 = (v7074 - v7088)
   t40 = (v7090 + v7081)
   t41 = (v7110 * v7088)
   t42 = (v7390 * v7392)
   t43 = (v7573 * v7569)
   t44 = (v7575 + v7394)
   t45 = (v7569 * v7388)
   t46 = (v7591 * v7567)
   t47 = (v7593 + v7587)
   t48 = (v7625 * v7567)
   t49 = (v7631 * v7567)
   t50 = (v7627 + v7617)
   t51 = (v7633 + v7617)
   t52 = (v7707 - v7700)
   t53 = (v7709 + v7717)
   t54 = -(v7727)
   t55 = (v7733 - v7700)
   t56 = (v7741 + v7717)
   t57 = (v7867 - v7865)
   t58 = (v7886 + v7865)
   t59 = (v7917 + v7700)
   t60 = (v7945 + v7943)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2054)
   t76 = extract<55:48>(v2054)
   t77 = extract<47:40>(v2054)
   t78 = extract<39:32>(v2054)
   t79 = extract<31:24>(v2054)
   t80 = extract<23:16>(v2054)
   t81 = extract<15:8>(v2054)
   t82 = extract<63:56>(v2058)
   t83 = extract<55:48>(v2058)
   t84 = extract<47:40>(v2058)
   t85 = extract<39:32>(v2058)
   t86 = extract<31:24>(v2058)
   t87 = extract<23:16>(v2058)
   t88 = extract<15:8>(v2058)
   t89 = extract<63:56>(v2056)
   t90 = extract<55:48>(v2056)
   t91 = extract<47:40>(v2056)
   t92 = extract<39:32>(v2056)
   t93 = extract<31:24>(v2056)
   t94 = extract<23:16>(v2056)
   t95 = extract<15:8>(v2056)
   t96 = extract<63:56>(v2051)
   t97 = extract<55:48>(v2051)
   t98 = extract<47:40>(v2051)
   t99 = extract<39:32>(v2051)
  t100 = extract<31:24>(v2051)
  t101 = extract<23:16>(v2051)
  t102 = extract<15:8>(v2051)
  t103 = extract<63:56>(v2053)
  t104 = extract<55:48>(v2053)
  t105 = extract<47:40>(v2053)
  t106 = extract<39:32>(v2053)
  t107 = extract<31:24>(v2053)
  t108 = extract<23:16>(v2053)
  t109 = extract<15:8>(v2053)
  t110 = extract<63:56>(v2055)
  t111 = extract<55:48>(v2055)
  t112 = extract<47:40>(v2055)
  t113 = extract<39:32>(v2055)
  t114 = extract<31:24>(v2055)
  t115 = extract<23:16>(v2055)
  t116 = extract<15:8>(v2055)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v2403)
  t125 = extract<55:48>(v2403)
  t126 = extract<47:40>(v2403)
  t127 = extract<39:32>(v2403)
  t128 = extract<31:24>(v2403)
  t129 = extract<23:16>(v2403)
  t130 = extract<15:8>(v2403)
  t131 = extract<63:56>(v2059)
  t132 = extract<55:48>(v2059)
  t133 = extract<47:40>(v2059)
  t134 = extract<39:32>(v2059)
  t135 = extract<31:24>(v2059)
  t136 = extract<23:16>(v2059)
  t137 = extract<15:8>(v2059)
  t138 = extract<63:56>(v2049)
  t139 = extract<55:48>(v2049)
  t140 = extract<47:40>(v2049)
  t141 = extract<39:32>(v2049)
  t142 = extract<31:24>(v2049)
  t143 = extract<23:16>(v2049)
  t144 = extract<15:8>(v2049)
  t145 = extract<63:56>(v3066)
  t146 = extract<55:48>(v3066)
  t147 = extract<47:40>(v3066)
  t148 = extract<39:32>(v3066)
  t149 = extract<31:24>(v3066)
  t150 = extract<23:16>(v3066)
  t151 = extract<15:8>(v3066)
  t152 = extract<63:56>(v3079)
  t153 = extract<55:48>(v3079)
  t154 = extract<47:40>(v3079)
  t155 = extract<39:32>(v3079)
  t156 = extract<31:24>(v3079)
  t157 = extract<23:16>(v3079)
  t158 = extract<15:8>(v3079)
  t159 = extract<63:56>(v3105)
  t160 = extract<55:48>(v3105)
  t161 = extract<47:40>(v3105)
  t162 = extract<39:32>(v3105)
  t163 = extract<31:24>(v3105)
  t164 = extract<23:16>(v3105)
  t165 = extract<15:8>(v3105)
  t166 = extract<63:56>(v3118)
  t167 = extract<55:48>(v3118)
  t168 = extract<47:40>(v3118)
  t169 = extract<39:32>(v3118)
  t170 = extract<31:24>(v3118)
  t171 = extract<23:16>(v3118)
  t172 = extract<15:8>(v3118)
  t173 = extract<63:56>(v3131)
  t174 = extract<55:48>(v3131)
  t175 = extract<47:40>(v3131)
  t176 = extract<39:32>(v3131)
  t177 = extract<31:24>(v3131)
  t178 = extract<23:16>(v3131)
  t179 = extract<15:8>(v3131)
  t180 = extract<63:56>(v3146)
  t181 = extract<55:48>(v3146)
  t182 = extract<47:40>(v3146)
  t183 = extract<39:32>(v3146)
  t184 = extract<31:24>(v3146)
  t185 = extract<23:16>(v3146)
  t186 = extract<15:8>(v3146)
  t187 = extract<63:56>(v3159)
  t188 = extract<55:48>(v3159)
  t189 = extract<47:40>(v3159)
  t190 = extract<39:32>(v3159)
  t191 = extract<31:24>(v3159)
  t192 = extract<23:16>(v3159)
  t193 = extract<15:8>(v3159)
  t194 = extract<63:56>(v3172)
  t195 = extract<55:48>(v3172)
  t196 = extract<47:40>(v3172)
  t197 = extract<39:32>(v3172)
  t198 = extract<31:24>(v3172)
  t199 = extract<23:16>(v3172)
  t200 = extract<15:8>(v3172)
  t201 = extract<63:56>(v3185)
  t202 = extract<55:48>(v3185)
  t203 = extract<47:40>(v3185)
  t204 = extract<39:32>(v3185)
  t205 = extract<31:24>(v3185)
  t206 = extract<23:16>(v3185)
  t207 = extract<15:8>(v3185)
  t208 = extract<31:0>(v6605)
  t209 = (v6632 & 0xffffff)
  t210 = (v6615 & 0xffffff)
  t211 = extract<31:0>(v6658)
  t212 = (v6665 & 0xffffff)
  t213 = -(v6643)
  t214 = (v6687 & 0xffffff)
  t215 = -(extract<31:0>(v6730))
  t216 = (0xffffff & v6758)
  t217 = extract<63:56>(v6791)
  t218 = extract<55:48>(v6791)
  t219 = extract<47:40>(v6791)
  t220 = extract<39:32>(v6791)
  t221 = extract<31:24>(v6791)
  t222 = extract<23:16>(v6791)
  t223 = extract<15:8>(v6791)
  t224 = extract<31:0>(v6791)
  t225 = (v6767 - v6742)
  t226 = extract<63:56>(v6493)
  t227 = extract<55:48>(v6493)
  t228 = extract<47:40>(v6493)
  t229 = extract<39:32>(v6493)
  t230 = extract<31:24>(v6493)
  t231 = extract<23:16>(v6493)
  t232 = extract<15:8>(v6493)
  t233 = extract<63:56>(v6573)
  t234 = extract<55:48>(v6573)
  t235 = extract<47:40>(v6573)
  t236 = extract<39:32>(v6573)
  t237 = extract<31:24>(v6573)
  t238 = extract<23:16>(v6573)
  t239 = extract<15:8>(v6573)
  t240 = (v6690 + extract<31:0>(v6730))
  t241 = -(v6983)
  t242 = (v6992 & 0xffffff)
  t243 = (extract<31:0>(v7015) & extract<31:0>(v6730))
  t244 = (v7017 | extract<31:0>(v6981))
  t245 = (v7025 + v6829)
  t246 = (v7044 - v7033)
  t247 = extract<63:56>(v7138)
  t248 = extract<55:48>(v7138)
  t249 = extract<47:40>(v7138)
  t250 = extract<39:32>(v7138)
  t251 = extract<31:24>(v7138)
  t252 = extract<23:16>(v7138)
  t253 = extract<15:8>(v7138)
  t254 = extract<63:56>(v7679)
  t255 = extract<55:48>(v7679)
  t256 = extract<47:40>(v7679)
  t257 = extract<39:32>(v7679)
  t258 = extract<31:24>(v7679)
  t259 = extract<23:16>(v7679)
  t260 = extract<15:8>(v7679)
  t261 = extract<63:56>(v7890)
  t262 = extract<55:48>(v7890)
  t263 = extract<47:40>(v7890)
  t264 = extract<39:32>(v7890)
  t265 = extract<31:24>(v7890)
  t266 = extract<23:16>(v7890)
  t267 = extract<15:8>(v7890)
  t268 = extract<63:56>(v7959)
  t269 = extract<55:48>(v7959)
  t270 = extract<47:40>(v7959)
  t271 = extract<39:32>(v7959)
  t272 = extract<31:24>(v7959)
  t273 = extract<23:16>(v7959)
  t274 = extract<15:8>(v7959)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417c81b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427ac4eb: mov rbp, rsp
    rbp = v2791;

    // 0x1427ac4f5: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2752;

    // 0x1427ac520: mov rdi, rcx
    rdi = v2846;

    // 0x1427ac523: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427ac57b: mov r9, rdi
    r9 = v2848;

    // 0x1427ac5a5: mov r11, rdx
    r11 = v2979;

    // 0x1427ac5af: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1427ac5e2: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1427ac5ed: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1427ac5f6: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1427ac60b: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1427ac617: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1427ac623: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1427ac632: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1427ac63a: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1427ac649: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1427ac658: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1427ac667: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1427ac6a3: imul rdx, r11
    rdx = v3045;

    // 0x1427ac6bd: mov rdi, rsi
    rdi = v3275;

    // 0x1427ac6f7: imul rsi, rdi
    rsi = v3317;

    // 0x1427ac712: mov rdi, rax
    rdi = v3383;

    // 0x1427ac715: mov rcx, r13
    rcx = v3144;

    // 0x1427ac726: mov rax, rcx
    rax = v3395;

    // 0x1427ac72c: mov rsi, rax
    rsi = v3406;

    // 0x1427ac758: add rax, rsi
    rax = v3411;

    // 0x1427ac788: mov r8, rax
    r8 = v3448;

    // 0x1427ac78f: mov rdi, rax
    rdi = v3448;

    // 0x1427ac7d4: mov r11, rax
    r11 = v3448;

    // 0x1427ac83c: mov r9, rax
    r9 = v3828;

    // 0x1427ac83f: mov rcx, r13
    rcx = v3144;

    // 0x1427ac850: mov rax, rcx
    rax = v3839;

    // 0x1427ac856: mov rsi, rax
    rsi = v3850;

    // 0x1427ac859: mov rdi, rdx
    rdi = v3851;

    // 0x1427ac87e: add rax, rsi
    rax = v3855;

    // 0x1427ac88d: add rcx, rax
    rcx = v3903;

    // 0x1427ac89d: add rdi, rdi
    rdi = v3915;

    // 0x1427ac8a0: mov rsi, rcx
    rsi = v3905;

    // 0x1427ac8a3: sub rcx, rdi
    rcx = v3905;

    // 0x1427ac8a6: mov rdi, rax
    rdi = v3887;

    // 0x1427ac8bc: mov rdi, rax
    rdi = v3887;

    // 0x1427ac8f0: mov rax, rdx
    rax = v4049;

    // 0x1427ac8fd: imul rax, qword ptr [rbp - 0x80]
    rax = v4080;

    // 0x1427ac90c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2813;

    // 0x1427ac937: mov rdi, r13
    rdi = v3144;

    // 0x1427ac93a: xor rdi, rdx
    rdi = v4145;

    // 0x1427ac941: mov rcx, rdi
    rcx = v4156;

    // 0x1427ac948: mov rsi, rdi
    rsi = v4156;

    // 0x1427ac94f: shr rsi, cl
    rsi = v4171;

    // 0x1427ac957: add r8, rax
    r8 = v4137;

    // 0x1427ac96f: mov rdi, r13
    rdi = v3144;

    // 0x1427ac972: xor rdi, rdx
    rdi = v4219;

    // 0x1427ac979: mov rcx, rdi
    rcx = v4230;

    // 0x1427ac980: mov rax, rdi
    rax = v4230;

    // 0x1427ac987: shr rax, cl
    rax = v4245;

    // 0x1427ac9c0: mov rdi, r13
    rdi = v3144;

    // 0x1427ac9c3: xor rdi, rsi
    rdi = v4322;

    // 0x1427ac9ca: mov rcx, rdi
    rcx = v4333;

    // 0x1427ac9d1: mov r8, rdi
    r8 = v4333;

    // 0x1427ac9fc: mov r8, r13
    r8 = v3144;

    // 0x1427ac9ff: xor r8, rdi
    r8 = v4389;

    // 0x1427aca06: mov rcx, r8
    rcx = v4400;

    // 0x1427aca0d: mov r9, r8
    r9 = v4400;

    // 0x1427aca53: mov rsi, r13
    rsi = v3144;

    // 0x1427aca56: xor rsi, rax
    rsi = v4499;

    // 0x1427aca5d: mov rcx, rsi
    rcx = v4510;

    // 0x1427aca64: mov rdx, rsi
    rdx = v4510;

    // 0x1427aca7f: mov rdi, r13
    rdi = v3144;

    // 0x1427aca82: xor rdi, rsi
    rdi = v4550;

    // 0x1427aca89: mov rcx, rdi
    rcx = v4561;

    // 0x1427aca90: mov rax, rdi
    rax = v4561;

    // 0x1427acaba: mov rdi, rsi
    rdi = v4610;

    // 0x1427acabd: imul rdi, rcx
    rdi = v4623;

    // 0x1427acac8: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2979;

    // 0x1427acae8: imul rdi, rsi
    rdi = v4657;

    // 0x1427acb03: imul r11, rcx
    r11 = v4671;

    // 0x1427acb36: mov rsi, r13
    rsi = v3144;

    // 0x1427acb39: xor rsi, rax
    rsi = v4742;

    // 0x1427acb40: mov rcx, rsi
    rcx = v4753;

    // 0x1427acb47: mov r8, rsi
    r8 = v4753;

    // 0x1427acb85: mov r8, r13
    r8 = v3144;

    // 0x1427acb8f: xor r8, rsi
    r8 = v4837;

    // 0x1427acb96: mov rcx, r8
    rcx = v4859;

    // 0x1427acb9d: mov r10, r8
    r10 = v4859;

    // 0x1427acbd7: xor r13, rsi
    r13 = v4934;

    // 0x1427acbde: mov rcx, r13
    rcx = v4943;

    // 0x1427acbe5: mov r10, r13
    r10 = v4943;

    // 0x1427acbf6: mov r14, rcx
    r14 = v4981;

    // 0x1427acc0e: mov r9, qword ptr [rbp - 0x30]
    r9 = v3092;

    // 0x1427acc12: mov r8, r9
    r8 = v5014;

    // 0x1427acc1c: mov rcx, r8
    rcx = v5025;

    // 0x1427acc23: mov rsi, r8
    rsi = v5025;

    // 0x1427acc48: mov rdx, r9
    rdx = v5014;

    // 0x1427acc52: mov rcx, rdx
    rcx = v5094;

    // 0x1427acc59: mov rbx, rdx
    rbx = v5094;

    // 0x1427acc81: mov rcx, r15
    rcx = v4094;

    // 0x1427acc8b: mov r8, qword ptr [rbp - 0x80]
    r8 = v3275;

    // 0x1427acc94: sub rdi, r13
    rdi = v5134;

    // 0x1427accae: imul rcx, rax
    rcx = v5200;

    // 0x1427accb2: mov r10, rcx
    r10 = v5221;

    // 0x1427accdd: mov rdx, r9
    rdx = v5014;

    // 0x1427acce7: mov rcx, rdx
    rcx = v5273;

    // 0x1427accee: mov rbx, rdx
    rbx = v5273;

    // 0x1427acd27: mov rdx, r9
    rdx = v5014;

    // 0x1427acd31: mov rcx, rdx
    rcx = v5359;

    // 0x1427acd38: mov rbx, rdx
    rbx = v5359;

    // 0x1427acd70: mov r14, rcx
    r14 = v5436;

    // 0x1427acd7d: mov rbx, r9
    rbx = v5014;

    // 0x1427acd87: mov rcx, rbx
    rcx = v5456;

    // 0x1427acd8e: mov r8, rbx
    r8 = v5456;

    // 0x1427acdd5: lea rax, [r10 + r9]
    rax = v5225;

    // 0x1427acde0: mov rbx, rdi
    rbx = v5190;

    // 0x1427acdf0: mov r10, qword ptr [rbp - 0x28]
    r10 = v3220;

    // 0x1427acdf4: mov r15, r10
    r15 = v5594;

    // 0x1427acdf7: xor r15, r14
    r15 = v5592;

    // 0x1427acdfe: mov rcx, r15
    rcx = v5605;

    // 0x1427ace05: mov rax, r15
    rax = v5605;

    // 0x1427ace2d: mov r14, r10
    r14 = v5594;

    // 0x1427ace30: xor r14, rbx
    r14 = v5655;

    // 0x1427ace37: mov rcx, r14
    rcx = v5666;

    // 0x1427ace3e: mov r15, r14
    r15 = v5666;

    // 0x1427ace4f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2848;

    // 0x1427ace88: mov r14, r10
    r14 = v5594;

    // 0x1427ace8b: xor r14, rsi
    r14 = v5767;

    // 0x1427ace92: mov rcx, r14
    rcx = v5778;

    // 0x1427ace99: mov r15, r14
    r15 = v5778;

    // 0x1427aced3: mov r15, r10
    r15 = v5594;

    // 0x1427aced6: xor r15, r14
    r15 = v5860;

    // 0x1427acedd: mov rcx, r15
    rcx = v5871;

    // 0x1427aceeb: mov r12, r15
    r12 = v5871;

    // 0x1427acef5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3354;

    // 0x1427acef9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3417;

    // 0x1427acefd: mov r11, qword ptr [rbp - 0x50]
    r11 = v4189;

    // 0x1427acf30: mov r14, rcx
    r14 = v5976;

    // 0x1427acf3d: mov rbx, r10
    rbx = v5594;

    // 0x1427acf40: xor rbx, r11
    rbx = v5985;

    // 0x1427acf47: mov rcx, rbx
    rcx = v5996;

    // 0x1427acf4e: mov rdx, rbx
    rdx = v5996;

    // 0x1427acf70: sub rdi, r9
    rdi = v6062;

    // 0x1427acf73: sub rdi, r8
    rdi = v6070;

    // 0x1427acf83: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4627;

    // 0x1427acf98: add rcx, r13
    rcx = v6106;

    // 0x1427acfa2: add rcx, r8
    rcx = v6122;

    // 0x1427acfa5: mov rdx, rcx
    rdx = v6130;

    // 0x1427acfb9: add rcx, rax
    rcx = v6142;

    // 0x1427acfca: mov r8, qword ptr [rbp - 0x10]
    r8 = v2813;

    // 0x1427acfec: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3066;

    // 0x1427acff0: imul rsi, rcx
    rsi = t1;

    // 0x1427acff4: lea rdi, [rax + rcx]
    rdi = t2;

    // 0x1427acff8: mov cl, byte ptr [rbp - 0x60]
    rcx = t3;

    // 0x1427acffe: or cl, bl
    rcx = t4;

    // 0x1427ad010: mov r8, r10
    r8 = v5594;

    // 0x1427ad013: mov r15, r10
    r15 = v5594;

    // 0x1427ad019: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4981;

    // 0x1427ad01d: or rcx, r9
    rcx = v6225;

    // 0x1427ad024: add r8, rax
    r8 = v6194;

    // 0x1427ad027: add rsi, rax
    rsi = t5;

    // 0x1427ad02a: mov r9, qword ptr [rbp - 0x30]
    r9 = v3092;

    // 0x1427ad031: sub rax, rcx
    rax = v6287;

    // 0x1427ad034: sub rdi, rcx
    rdi = v6210;

    // 0x1427ad037: sub r8, rcx
    r8 = v6269;

    // 0x1427ad03a: sub rsi, rcx
    rsi = v6277;

    // 0x1427ad03d: add rcx, rdx
    rcx = v6184;

    // 0x1427ad040: imul rax, qword ptr [rbp - 0xc0]
    rax = v6295;

    // 0x1427ad048: sub rdi, rax
    rdi = t6;

    // 0x1427ad04e: sub rsi, rax
    rsi = t7;

    // 0x1427ad05c: sub r8, rdi
    r8 = v6347;

    // 0x1427ad05f: sub rsi, rdi
    rsi = v6355;

    // 0x1427ad062: add rcx, rdi
    rcx = v6363;

    // 0x1427ad065: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5717;

    // 0x1427ad06d: sub rsi, r8
    rsi = v6383;

    // 0x1427ad070: add rcx, r8
    rcx = v6391;

    // 0x1427ad084: add rax, rsi
    rax = v6423;

    // 0x1427ad08e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3079;

    // 0x1427ad095: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3172;

    // 0x1427ad09c: sub rax, rcx
    rax = t8;

    // 0x1427ad0a7: or r10, r14
    r10 = v6475;

    // 0x1427ad0aa: imul r10, rax
    r10 = v6465;

    // 0x1427ad0ae: add r10, rcx
    r10 = t9;

    // 0x1427ad0b1: mov rcx, r14
    rcx = v5983;

    // 0x1427ad0b8: or rcx, rdx
    rcx = v6399;

    // 0x1427ad0d1: add rdx, r9
    rdx = v6285;

    // 0x1427ad0e2: mov rax, qword ptr [rbp - 0x150]
    rax = v3105;

    // 0x1427ad0e9: imul r12, rax
    r12 = t10;

    // 0x1427ad0f1: add r12, rax
    r12 = v6563;

    // 0x1427ad0fe: mov rax, qword ptr [rbp - 0x158]
    rax = v2994;

    // 0x1427ad10d: add r11, rax
    r11 = v6583;

    // 0x1427ad110: mov rcx, r15
    rcx = v6247;

    // 0x1427ad115: mov r13, qword ptr [rbp - 0x18]
    r13 = v3118;

    // 0x1427ad119: or eax, r13d
    rax = t11;

    // 0x1427ad11c: lea r8d, [r15 + r13]
    r8 = t12;

    // 0x1427ad120: mov r9, r15
    r9 = v6247;

    // 0x1427ad123: mov ecx, r8d
    rcx = t12;

    // 0x1427ad12e: mov esi, r13d
    rsi = t13;

    // 0x1427ad131: and esi, edx
    rsi = t14;

    // 0x1427ad133: and ecx, edx
    rcx = t15;

    // 0x1427ad138: shr r13, 0x18
    r13 = t16;

    // 0x1427ad13c: mov r15d, r13d
    r15 = t17;

    // 0x1427ad13f: and r15d, edx
    r15 = t18;

    // 0x1427ad142: mov r14, r9
    r14 = v6618;

    // 0x1427ad145: mov rax, r9
    rax = v6618;

    // 0x1427ad14c: lea ebx, [r14 + r13]
    rbx = t19;

    // 0x1427ad150: or r13d, r14d
    r13 = t20;

    // 0x1427ad161: seta r9b
    r9 = t21;

    // 0x1427ad165: add ebx, edi
    rbx = t19;

    // 0x1427ad167: mov esi, ebx
    rsi = t19;

    // 0x1427ad169: and esi, edx
    rsi = t22;

    // 0x1427ad16e: sub ebx, r9d
    rbx = t23;

    // 0x1427ad171: and edx, ebx
    rdx = t24;

    // 0x1427ad173: shl rbx, 0x18
    rbx = t25;

    // 0x1427ad177: or r8, rbx
    r8 = v6775;

    // 0x1427ad17a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3118;

    // 0x1427ad17e: shr rcx, 0x30
    rcx = t26;

    // 0x1427ad190: or ebx, ecx
    rbx = t27;

    // 0x1427ad1b5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2673;

    // 0x1427ad1bc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6154;

    // 0x1427ad1c3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6435;

    // 0x1427ad1cf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6542;

    // 0x1427ad1e2: seta al
    rax = t28;

    // 0x1427ad1e5: add r13d, r9d
    r13 = t29;

    // 0x1427ad1e8: neg r13d
    r13 = t30;

    // 0x1427ad1f4: sete cl
    rcx = t31;

    // 0x1427ad1f7: and ecx, r9d
    rcx = t32;

    // 0x1427ad1fa: or ecx, eax
    rcx = t33;

    // 0x1427ad1fc: add ecx, ebx
    rcx = t34;

    // 0x1427ad1fe: mov rax, qword ptr [rbp - 0x28]
    rax = v6809;

    // 0x1427ad202: add eax, dword ptr [rbp - 0x18]
    rax = t35;

    // 0x1427ad205: add eax, r15d
    rax = t35;

    // 0x1427ad208: sub eax, ecx
    rax = t36;

    // 0x1427ad20a: mov rcx, rax
    rcx = v7062;

    // 0x1427ad217: and rax, r8
    rax = t37;

    // 0x1427ad21a: shl rcx, 0x30
    rcx = t38;

    // 0x1427ad21e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3131;

    // 0x1427ad225: sub rax, rdx
    rax = t39;

    // 0x1427ad228: add rax, rcx
    rax = t40;

    // 0x1427ad23a: imul rcx, rdx
    rcx = t41;

    // 0x1427ad23e: add rdx, rax
    rdx = v7088;

    // 0x1427ad241: sub rcx, rax
    rcx = v7112;

    // 0x1427ad244: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5983;

    // 0x1427ad24c: add rcx, rdx
    rcx = v7116;

    // 0x1427ad260: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3198;

    // 0x1427ad26b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4610;

    // 0x1427ad272: mov rcx, r9
    rcx = v7165;

    // 0x1427ad275: imul rcx, rdi
    rcx = v7159;

    // 0x1427ad2a9: mov r10, qword ptr [rbp - 0x120]
    r10 = v3835;

    // 0x1427ad2b3: mov r11, qword ptr [rbp - 0x110]
    r11 = v4679;

    // 0x1427ad2ba: imul r10, r11
    r10 = v7209;

    // 0x1427ad2c8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3144;

    // 0x1427ad2d3: add rsi, rax
    rsi = v7199;

    // 0x1427ad2d9: mov rdi, rsi
    rdi = v7239;

    // 0x1427ad2dc: mov r13, qword ptr [rbp - 0x38]
    r13 = v4981;

    // 0x1427ad2e4: add rcx, rax
    rcx = v7199;

    // 0x1427ad2ea: sub rax, rdi
    rax = v7263;

    // 0x1427ad2f7: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5208;

    // 0x1427ad2fe: imul rax, r15
    rax = v7279;

    // 0x1427ad302: lea r8, [rdi + rax]
    r8 = v7297;

    // 0x1427ad30f: sub rcx, rdi
    rcx = v7319;

    // 0x1427ad315: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5487;

    // 0x1427ad320: add rdx, rsi
    rdx = v7303;

    // 0x1427ad323: sub rcx, rsi
    rcx = v7335;

    // 0x1427ad32b: add rcx, rdx
    rcx = v7349;

    // 0x1427ad343: mov r8, qword ptr [rbp - 0x170]
    r8 = v3146;

    // 0x1427ad34a: imul rdx, r8
    rdx = t42;

    // 0x1427ad367: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4309;

    // 0x1427ad370: or rdi, rax
    rdi = v7404;

    // 0x1427ad373: mov rsi, rdi
    rsi = v7437;

    // 0x1427ad388: imul rdi, r9
    rdi = v7450;

    // 0x1427ad399: mov r9, r11
    r9 = v7217;

    // 0x1427ad39c: imul rax, r11
    rax = v7464;

    // 0x1427ad3b4: mov rax, r13
    rax = v7249;

    // 0x1427ad3bf: mov r13, r15
    r13 = v7295;

    // 0x1427ad3c2: or rax, r15
    rax = v7295;

    // 0x1427ad3c5: mov r11, r12
    r11 = v7343;

    // 0x1427ad3c8: mov r15, qword ptr [rbp - 0x60]
    r15 = v6225;

    // 0x1427ad3cc: or r15, r12
    r15 = v7343;

    // 0x1427ad3cf: or r15, rax
    r15 = v7526;

    // 0x1427ad3d2: or rax, r9
    rax = v7526;

    // 0x1427ad3d5: mov r9, rsi
    r9 = v7444;

    // 0x1427ad3d8: or r9, rax
    r9 = v7551;

    // 0x1427ad3db: mov rsi, r8
    rsi = v7392;

    // 0x1427ad3de: imul r9, r8
    r9 = v7392;

    // 0x1427ad3ec: imul r8, r9
    r8 = t43;

    // 0x1427ad3f0: add r8, rdx
    r8 = t44;

    // 0x1427ad3f3: imul r9, rcx
    r9 = t45;

    // 0x1427ad401: imul rcx, rsi
    rcx = t46;

    // 0x1427ad405: add rcx, r9
    rcx = t47;

    // 0x1427ad40c: add r8, rcx
    r8 = v7579;

    // 0x1427ad40f: sub r9, rcx
    r9 = v7587;

    // 0x1427ad41c: imul rcx, rsi
    rcx = t48;

    // 0x1427ad42a: imul rdx, rsi
    rdx = t49;

    // 0x1427ad42e: add rcx, r9
    rcx = t50;

    // 0x1427ad431: add rdx, r9
    rdx = t51;

    // 0x1427ad434: mov r12, qword ptr [rbp - 0x70]
    r12 = v5717;

    // 0x1427ad43c: add r8, rcx
    r8 = v7609;

    // 0x1427ad43f: sub rdx, rcx
    rdx = v7645;

    // 0x1427ad446: add rdx, r8
    rdx = v7659;

    // 0x1427ad45e: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3185;

    // 0x1427ad465: sub rsi, r9
    rsi = t52;

    // 0x1427ad472: add rsi, rcx
    rsi = t53;

    // 0x1427ad475: imul r15, rsi
    r15 = v7719;

    // 0x1427ad479: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3233;

    // 0x1427ad480: sub rbx, r15
    rbx = t54;

    // 0x1427ad483: sub rbx, r9
    rbx = t55;

    // 0x1427ad486: add rbx, rcx
    rbx = t56;

    // 0x1427ad489: sub rdi, r10
    rdi = v7489;

    // 0x1427ad499: imul rcx, r13
    rcx = v7767;

    // 0x1427ad4a1: mov r10, r12
    r10 = v7653;

    // 0x1427ad4c0: sub rdi, rcx
    rdi = v7796;

    // 0x1427ad4d4: or r10, r11
    r10 = v7533;

    // 0x1427ad4d7: or r10, rax
    r10 = v7551;

    // 0x1427ad4da: mov rax, qword ptr [rbp - 0xd8]
    rax = v3079;

    // 0x1427ad4e1: mov r11, qword ptr [rbp - 0x188]
    r11 = v3159;

    // 0x1427ad4e8: sub r11, rax
    r11 = t57;

    // 0x1427ad4eb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5983;

    // 0x1427ad4ef: or r10, rcx
    r10 = v7858;

    // 0x1427ad4f2: imul r10, r11
    r10 = v7869;

    // 0x1427ad4f6: add r10, rax
    r10 = t58;

    // 0x1427ad500: sub rsi, rbx
    rsi = v7719;

    // 0x1427ad503: mov rax, r15
    rax = v7727;

    // 0x1427ad509: add rax, r9
    rax = t59;

    // 0x1427ad50c: add rax, rbx
    rax = v7927;

    // 0x1427ad50f: mov rdx, rax
    rdx = v7935;

    // 0x1427ad51c: add rax, rdx
    rax = t60;

    // 0x1427ad523: add rax, rsi
    rax = v7947;

    // 0x1427ad553: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3053;

    // 0x1427ad55a: mov rax, qword ptr [rbp - 0x48]
    rax = v2850;

    // 0x1427ad617: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1427ad6a1: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v8400;

    // 0x1427ad6a9: sub rdi, r8
    rdi = v7829;

    // 0x1427ad6c6: add rsi, qword ptr [rbp - 0x28]
    rsi = v8436;

    // 0x1427ad6ce: add rsi, qword ptr [rbp - 0x38]
    rsi = v8452;

    // 0x1427ad6d2: add rsi, r8
    rsi = v8460;

    // 0x1427ad6d5: add rsi, rax
    rsi = v8468;

    // 0x1427ad6f0: pop rbp
    rbp = v2057;

    // 0x140427c4e: mov rsp, r12
    rsp = v8224;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6922;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6493;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6946;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6573;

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
    r9 = v7138;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7369;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7679;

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
    rbx = v7890;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7959;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140427c5e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t61;
    *(uint8_t*)0x7fff001fee4e = t62;
    *(uint8_t*)0x7fff001fee4d = t63;
    *(uint8_t*)0x7fff001fee4c = t64;
    *(uint8_t*)0x7fff001fee4b = t65;
    *(uint8_t*)0x7fff001fee4a = t66;
    *(uint8_t*)0x7fff001fee49 = t67;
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
    *(uint8_t*)0x7fff001fee77 = t68;
    *(uint8_t*)0x7fff001fee76 = t69;
    *(uint8_t*)0x7fff001fee75 = t70;
    *(uint8_t*)0x7fff001fee74 = t71;
    *(uint8_t*)0x7fff001fee73 = t72;
    *(uint8_t*)0x7fff001fee72 = t73;
    *(uint8_t*)0x7fff001fee71 = t74;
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
    *(uint8_t*)0x7fff001fee97 = t75;
    *(uint8_t*)0x7fff001fee96 = t76;
    *(uint8_t*)0x7fff001fee95 = t77;
    *(uint8_t*)0x7fff001fee94 = t78;
    *(uint8_t*)0x7fff001fee93 = t79;
    *(uint8_t*)0x7fff001fee92 = t80;
    *(uint8_t*)0x7fff001fee91 = t81;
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
    *(uint8_t*)0x7fff001feecf = t82;
    *(uint8_t*)0x7fff001feece = t83;
    *(uint8_t*)0x7fff001feecd = t84;
    *(uint8_t*)0x7fff001feecc = t85;
    *(uint8_t*)0x7fff001feecb = t86;
    *(uint8_t*)0x7fff001feeca = t87;
    *(uint8_t*)0x7fff001feec9 = t88;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t89;
    *(uint8_t*)0x7fff001fee26 = t90;
    *(uint8_t*)0x7fff001fee25 = t91;
    *(uint8_t*)0x7fff001fee24 = t92;
    *(uint8_t*)0x7fff001fee23 = t93;
    *(uint8_t*)0x7fff001fee22 = t94;
    *(uint8_t*)0x7fff001fee21 = t95;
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
    *(uint8_t*)0x7fff001fef2f = t96;
    *(uint8_t*)0x7fff001fef2e = t97;
    *(uint8_t*)0x7fff001fef2d = t98;
    *(uint8_t*)0x7fff001fef2c = t99;
    *(uint8_t*)0x7fff001fef2b = t100;
    *(uint8_t*)0x7fff001fef2a = t101;
    *(uint8_t*)0x7fff001fef29 = t102;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t103;
    *(uint8_t*)0x7fff001fef3e = t104;
    *(uint8_t*)0x7fff001fef3d = t105;
    *(uint8_t*)0x7fff001fef3c = t106;
    *(uint8_t*)0x7fff001fef3b = t107;
    *(uint8_t*)0x7fff001fef3a = t108;
    *(uint8_t*)0x7fff001fef39 = t109;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t110;
    *(uint8_t*)0x7fff001fef46 = t111;
    *(uint8_t*)0x7fff001fef45 = t112;
    *(uint8_t*)0x7fff001fef44 = t113;
    *(uint8_t*)0x7fff001fef43 = t114;
    *(uint8_t*)0x7fff001fef42 = t115;
    *(uint8_t*)0x7fff001fef41 = t116;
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
    *(uint8_t*)0x7fff001fef67 = t117;
    *(uint8_t*)0x7fff001fef66 = t118;
    *(uint8_t*)0x7fff001fef65 = t119;
    *(uint8_t*)0x7fff001fef64 = t120;
    *(uint8_t*)0x7fff001fef63 = t121;
    *(uint8_t*)0x7fff001fef62 = t122;
    *(uint8_t*)0x7fff001fef61 = t123;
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
    *(uint8_t*)0x7fff001fef97 = t124;
    *(uint8_t*)0x7fff001fef96 = t125;
    *(uint8_t*)0x7fff001fef95 = t126;
    *(uint8_t*)0x7fff001fef94 = t127;
    *(uint8_t*)0x7fff001fef93 = t128;
    *(uint8_t*)0x7fff001fef92 = t129;
    *(uint8_t*)0x7fff001fef91 = t130;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t131;
    *(uint8_t*)0x7fff001fef9e = t132;
    *(uint8_t*)0x7fff001fef9d = t133;
    *(uint8_t*)0x7fff001fef9c = t134;
    *(uint8_t*)0x7fff001fef9b = t135;
    *(uint8_t*)0x7fff001fef9a = t136;
    *(uint8_t*)0x7fff001fef99 = t137;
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
    *(uint8_t*)0x7fff001fefb7 = t138;
    *(uint8_t*)0x7fff001fefb6 = t139;
    *(uint8_t*)0x7fff001fefb5 = t140;
    *(uint8_t*)0x7fff001fefb4 = t141;
    *(uint8_t*)0x7fff001fefb3 = t142;
    *(uint8_t*)0x7fff001fefb2 = t143;
    *(uint8_t*)0x7fff001fefb1 = t144;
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

    // 0x14042ea57: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417c81ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417c81d5: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x4beb86acd9e3f106f7964c92da49ab6c;

    // 0x1417c81eb: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1427ac4ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427ac507: cmp r10, rax
    *(bytes<0>*)<sym> = 0xceecdc201b70db29;

    // 0x1427ac51a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xceecdc201b70db2a;

    // 0x1427ac52b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x1427ac57e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2848;

    // 0x1427ac58c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x385180b7a849e337;

    // 0x1427ac59f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x385180b7a849e338;

    // 0x1427ac5a8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2979;

    // 0x1427ac5b7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v2994;

    // 0x1427ac5ce: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2813;

    // 0x1427ac5e6: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x55;
    *(uint8_t*)0x7fff001fed56 = 0xe0;
    *(uint8_t*)0x7fff001fed55 = 0x76;
    *(uint8_t*)0x7fff001fed54 = 0x35;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0x5b;
    *(uint8_t*)0x7fff001fed51 = 0x6d;
    *(uint64_t*)0x7fff001fed50 = v3053;

    // 0x1427ac5f2: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t145;
    *(uint8_t*)0x7fff001fedde = t146;
    *(uint8_t*)0x7fff001feddd = t147;
    *(uint8_t*)0x7fff001feddc = t148;
    *(uint8_t*)0x7fff001feddb = t149;
    *(uint8_t*)0x7fff001fedda = t150;
    *(uint8_t*)0x7fff001fedd9 = t151;
    *(uint64_t*)0x7fff001fedd8 = v3066;

    // 0x1427ac5fb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t152;
    *(uint8_t*)0x7fff001fed5e = t153;
    *(uint8_t*)0x7fff001fed5d = t154;
    *(uint8_t*)0x7fff001fed5c = t155;
    *(uint8_t*)0x7fff001fed5b = t156;
    *(uint8_t*)0x7fff001fed5a = t157;
    *(uint8_t*)0x7fff001fed59 = t158;
    *(uint64_t*)0x7fff001fed58 = v3079;

    // 0x1427ac607: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3092;

    // 0x1427ac610: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t159;
    *(uint8_t*)0x7fff001fece6 = t160;
    *(uint8_t*)0x7fff001fece5 = t161;
    *(uint8_t*)0x7fff001fece4 = t162;
    *(uint8_t*)0x7fff001fece3 = t163;
    *(uint8_t*)0x7fff001fece2 = t164;
    *(uint8_t*)0x7fff001fece1 = t165;
    *(uint64_t*)0x7fff001fece0 = v3105;

    // 0x1427ac61f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t166;
    *(uint8_t*)0x7fff001fee1e = t167;
    *(uint8_t*)0x7fff001fee1d = t168;
    *(uint8_t*)0x7fff001fee1c = t169;
    *(uint8_t*)0x7fff001fee1b = t170;
    *(uint8_t*)0x7fff001fee1a = t171;
    *(uint8_t*)0x7fff001fee19 = t172;
    *(uint64_t*)0x7fff001fee18 = v3118;

    // 0x1427ac62b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t173;
    *(uint8_t*)0x7fff001fecd6 = t174;
    *(uint8_t*)0x7fff001fecd5 = t175;
    *(uint8_t*)0x7fff001fecd4 = t176;
    *(uint8_t*)0x7fff001fecd3 = t177;
    *(uint8_t*)0x7fff001fecd2 = t178;
    *(uint8_t*)0x7fff001fecd1 = t179;
    *(uint64_t*)0x7fff001fecd0 = v3131;

    // 0x1427ac642: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t180;
    *(uint8_t*)0x7fff001fecc6 = t181;
    *(uint8_t*)0x7fff001fecc5 = t182;
    *(uint8_t*)0x7fff001fecc4 = t183;
    *(uint8_t*)0x7fff001fecc3 = t184;
    *(uint8_t*)0x7fff001fecc2 = t185;
    *(uint8_t*)0x7fff001fecc1 = t186;
    *(uint64_t*)0x7fff001fecc0 = v3146;

    // 0x1427ac651: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t187;
    *(uint8_t*)0x7fff001fecae = t188;
    *(uint8_t*)0x7fff001fecad = t189;
    *(uint8_t*)0x7fff001fecac = t190;
    *(uint8_t*)0x7fff001fecab = t191;
    *(uint8_t*)0x7fff001fecaa = t192;
    *(uint8_t*)0x7fff001feca9 = t193;
    *(uint64_t*)0x7fff001feca8 = v3159;

    // 0x1427ac660: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t194;
    *(uint8_t*)0x7fff001fecee = t195;
    *(uint8_t*)0x7fff001feced = t196;
    *(uint8_t*)0x7fff001fecec = t197;
    *(uint8_t*)0x7fff001feceb = t198;
    *(uint8_t*)0x7fff001fecea = t199;
    *(uint8_t*)0x7fff001fece9 = t200;
    *(uint64_t*)0x7fff001fece8 = v3172;

    // 0x1427ac66f: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t201;
    *(uint8_t*)0x7fff001fecbe = t202;
    *(uint8_t*)0x7fff001fecbd = t203;
    *(uint8_t*)0x7fff001fecbc = t204;
    *(uint8_t*)0x7fff001fecbb = t205;
    *(uint8_t*)0x7fff001fecba = t206;
    *(uint8_t*)0x7fff001fecb9 = t207;
    *(uint64_t*)0x7fff001fecb8 = v3185;

    // 0x1427ac67e: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xda;
    *(uint8_t*)0x7fff001fecca = 0x49;
    *(uint8_t*)0x7fff001fecc9 = 0xab;
    *(uint64_t*)0x7fff001fecc8 = v3198;

    // 0x1427ac694: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x1427ac69c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3233;

    // 0x1427ac6b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x83ebc2e73c42f62;

    // 0x1427ac6c0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3275;

    // 0x1427ac6fe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3354;

    // 0x1427ac73a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3417;

    // 0x1427ac79f: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac7a8: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac7ea: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac7fa: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac811: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac8ce: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3974;

    // 0x1427ac8d7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac8e9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xd7;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xbe;
    *(uint8_t*)0x7fff001fecfc = 0x32;
    *(uint8_t*)0x7fff001fecfb = 0x15;
    *(uint8_t*)0x7fff001fecfa = 0x90;
    *(uint8_t*)0x7fff001fecf9 = 0xb5;
    *(uint64_t*)0x7fff001fecf8 = v4049;

    // 0x1427ac8f3: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xc3;
    *(uint8_t*)0x7fff001fed16 = 0x2;
    *(uint8_t*)0x7fff001fed15 = 0xc5;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x5a;
    *(uint8_t*)0x7fff001fed11 = 0x6a;
    *(uint64_t*)0x7fff001fed10 = v3835;

    // 0x1427ac95a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4189;

    // 0x1427ac997: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x97;
    *(uint32_t*)0x7fff001fee28 = 0x97d7;

    // 0x1427ac9af: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4309;

    // 0x1427aca31: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xc;
    *(uint8_t*)0x7fff001fed1e = 0xbf;
    *(uint8_t*)0x7fff001fed1d = 0xbe;
    *(uint8_t*)0x7fff001fed1c = 0xaf;
    *(uint8_t*)0x7fff001fed1b = 0xf3;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xc6;
    *(uint64_t*)0x7fff001fed18 = v4456;

    // 0x1427aca43: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1427acaa9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4610;

    // 0x1427acac1: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xf4;
    *(uint8_t*)0x7fff001fed36 = 0xfa;
    *(uint8_t*)0x7fff001fed35 = 0x16;
    *(uint8_t*)0x7fff001fed34 = 0xf4;
    *(uint8_t*)0x7fff001fed33 = 0x6c;
    *(uint8_t*)0x7fff001fed32 = 0x55;
    *(uint8_t*)0x7fff001fed31 = 0x5b;
    *(uint64_t*)0x7fff001fed30 = v4627;

    // 0x1427acafc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4679;

    // 0x1427acb07: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xc8;
    *(uint8_t*)0x7fff001fed3e = 0xae;
    *(uint8_t*)0x7fff001fed3d = 0xc;
    *(uint8_t*)0x7fff001fed3c = 0x42;
    *(uint8_t*)0x7fff001fed3b = 0xd7;
    *(uint8_t*)0x7fff001fed3a = 0xe3;
    *(uint8_t*)0x7fff001fed39 = 0x49;
    *(uint64_t*)0x7fff001fed38 = v4692;

    // 0x1427acb1d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe098279b9449a264;

    // 0x1427acb26: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1427acb6c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb30f7b8c797e071d;

    // 0x1427acb75: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1427acb88: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3144;

    // 0x1427acbbd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x329ee686dbe775c7;

    // 0x1427acbc7: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1427acbf9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4981;

    // 0x1427acc30: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0xb2;
    *(uint8_t*)0x7fff001fecf6 = 0x84;
    *(uint8_t*)0x7fff001fecf5 = 0x96;
    *(uint8_t*)0x7fff001fecf4 = 0x83;
    *(uint8_t*)0x7fff001fecf3 = 0x9c;
    *(uint8_t*)0x7fff001fecf2 = 0x6;
    *(uint8_t*)0x7fff001fecf1 = 0x4c;
    *(uint64_t*)0x7fff001fecf0 = v5054;

    // 0x1427acc88: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xe0;

    // 0x1427acca7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5208;

    // 0x1427accc4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbff46eb42d5cb342;

    // 0x1427acccd: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1427acd0e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xba68bcb59fa84494;

    // 0x1427acd17: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1427acd56: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x58175a2eff8128f5;

    // 0x1427acd61: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1427acd9e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5487;

    // 0x1427acdaf: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xe7;
    *(uint8_t*)0x7fff001fed0e = 0x98;
    *(uint8_t*)0x7fff001fed0d = 0xf3;
    *(uint8_t*)0x7fff001fed0c = 0xc3;
    *(uint8_t*)0x7fff001fed0b = 0x54;
    *(uint8_t*)0x7fff001fed0a = 0xa1;
    *(uint8_t*)0x7fff001fed09 = 0x2c;
    *(uint64_t*)0x7fff001fed08 = v5516;

    // 0x1427acdba: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x19;
    *(uint8_t*)0x7fff001fed4e = 0x87;
    *(uint8_t*)0x7fff001fed4d = 0x4e;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x26;
    *(uint8_t*)0x7fff001fed4a = 0x7e;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v5225;

    // 0x1427acdd9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x19;
    *(uint8_t*)0x7fff001fed46 = 0x87;
    *(uint8_t*)0x7fff001fed45 = 0x4e;
    *(uint8_t*)0x7fff001fed44 = 0x97;
    *(uint8_t*)0x7fff001fed43 = 0x26;
    *(uint8_t*)0x7fff001fed42 = 0x7e;
    *(uint8_t*)0x7fff001fed41 = 0xbc;
    *(uint64_t*)0x7fff001fed40 = v5569;

    // 0x1427ace5b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5717;

    // 0x1427ace72: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb60edbfabb372b5b;

    // 0x1427ace78: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1427acebd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6db2f27d283be2b0;

    // 0x1427acec3: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1427acee4: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1427acf01: mov qword ptr [rbx + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v5915;

    // 0x1427acf19: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe13c363c3847630c;

    // 0x1427acf24: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1427acf62: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x52;
    *(uint8_t*)0x7fff001fede5 = 0x9a;
    *(uint8_t*)0x7fff001fede4 = 0x68;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0x21;
    *(uint8_t*)0x7fff001fede1 = 0x12;
    *(uint64_t*)0x7fff001fede0 = v6036;

    // 0x1427acfbc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x43;
    *(uint8_t*)0x7fff001fedf6 = 0x4c;
    *(uint8_t*)0x7fff001fedf5 = 0xb4;
    *(uint8_t*)0x7fff001fedf4 = 0x97;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0x47;
    *(uint8_t*)0x7fff001fedf1 = 0x40;
    *(uint64_t*)0x7fff001fedf0 = v6154;

    // 0x1427ad008: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6225;

    // 0x1427ad087: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6435;

    // 0x1427ad0b4: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5983;

    // 0x1427ad0bb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6514;

    // 0x1427ad0d4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v6542;

    // 0x1427ad119: or eax, r13d
    *(bytes<0>*)<sym> = t208;

    // 0x1427ad11c: lea r8d, [r15 + r13]
    *(bytes<0>*)<sym> = t208;

    // 0x1427ad12e: mov esi, r13d
    *(bytes<0>*)<sym> = t208;

    // 0x1427ad131: and esi, edx
    *(bytes<0>*)<sym> = t209;

    // 0x1427ad133: and ecx, edx
    *(bytes<0>*)<sym> = t210;

    // 0x1427ad13c: mov r15d, r13d
    *(bytes<0>*)<sym> = t211;

    // 0x1427ad13f: and r15d, edx
    *(bytes<0>*)<sym> = t212;

    // 0x1427ad14c: lea ebx, [r14 + r13]
    *(bytes<0>*)<sym> = t211;

    // 0x1427ad150: or r13d, r14d
    *(bytes<0>*)<sym> = t211;

    // 0x1427ad155: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ad15e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t213;

    // 0x1427ad169: and esi, edx
    *(bytes<0>*)<sym> = t214;

    // 0x1427ad16e: sub ebx, r9d
    *(bytes<0>*)<sym> = t215;

    // 0x1427ad171: and edx, ebx
    *(bytes<0>*)<sym> = t216;

    // 0x1427ad182: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t217;
    *(uint8_t*)0x7fff001fee1e = t218;
    *(uint8_t*)0x7fff001fee1d = t219;
    *(uint8_t*)0x7fff001fee1c = t220;
    *(uint8_t*)0x7fff001fee1b = t221;
    *(uint8_t*)0x7fff001fee1a = t222;
    *(uint8_t*)0x7fff001fee19 = t223;
    *(uint64_t*)0x7fff001fee18 = v6791;

    // 0x1427ad18a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6809;

    // 0x1427ad190: or ebx, ecx
    *(bytes<0>*)<sym> = t224;

    // 0x1427ad194: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ad1a0: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ad1b3: cmp edx, esi
    *(bytes<0>*)<sym> = t225;

    // 0x1427ad1c0: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = 0x43;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0x97;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0x40;
    *(uint64_t*)0x7fff001fee40 = v6909;

    // 0x1427ad1c7: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v6922;

    // 0x1427ad1cb: mov qword ptr [r14 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
    *(uint64_t*)0x7fff001fee70 = v6493;

    // 0x1427ad1d3: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6946;

    // 0x1427ad1d7: mov qword ptr [r14 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
    *(uint64_t*)0x7fff001fee90 = v6573;

    // 0x1427ad1db: mov qword ptr [r14 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6593;

    // 0x1427ad1e5: add r13d, r9d
    *(bytes<0>*)<sym> = t240;

    // 0x1427ad1e8: neg r13d
    *(bytes<0>*)<sym> = t241;

    // 0x1427ad1ed: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t242;

    // 0x1427ad1f7: and ecx, r9d
    *(bytes<0>*)<sym> = t243;

    // 0x1427ad1fa: or ecx, eax
    *(bytes<0>*)<sym> = t244;

    // 0x1427ad1fc: add ecx, ebx
    *(bytes<0>*)<sym> = t245;

    // 0x1427ad202: add eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t224;

    // 0x1427ad208: sub eax, ecx
    *(bytes<0>*)<sym> = t246;

    // 0x1427ad24f: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v7138;

    // 0x1427ad32e: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xd7;
    *(uint8_t*)0x7fff001fef36 = 0xff;
    *(uint8_t*)0x7fff001fef35 = 0xbe;
    *(uint8_t*)0x7fff001fef34 = 0x32;
    *(uint8_t*)0x7fff001fef33 = 0x15;
    *(uint8_t*)0x7fff001fef32 = 0x90;
    *(uint8_t*)0x7fff001fef31 = 0xb5;
    *(uint64_t*)0x7fff001fef30 = v7369;

    // 0x1427ad35b: cmp qword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = v4456;

    // 0x1427ad3a0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x37;
    *(uint8_t*)0x7fff001fee1e = 0x51;
    *(uint8_t*)0x7fff001fee1d = 0xf3;
    *(uint8_t*)0x7fff001fee1c = 0xbd;
    *(uint8_t*)0x7fff001fee1b = 0x28;
    *(uint8_t*)0x7fff001fee1a = 0x23;
    *(uint8_t*)0x7fff001fee19 = 0x82;
    *(uint64_t*)0x7fff001fee18 = v7474;

    // 0x1427ad3bb: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7509;

    // 0x1427ad449: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
    *(uint64_t*)0x7fff001fef40 = v7679;

    // 0x1427ad49d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xe6;
    *(uint8_t*)0x7fff001fee26 = 0x78;
    *(uint8_t*)0x7fff001fee25 = 0xb1;
    *(uint8_t*)0x7fff001fee24 = 0x68;
    *(uint8_t*)0x7fff001fee23 = 0xd9;
    *(uint8_t*)0x7fff001fee22 = 0x7f;
    *(uint8_t*)0x7fff001fee21 = 0xa7;
    *(uint64_t*)0x7fff001fee20 = v7775;

    // 0x1427ad4bc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7814;

    // 0x1427ad4f9: mov qword ptr [r14 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v7890;

    // 0x1427ad526: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
    *(uint64_t*)0x7fff001fefb0 = v7959;

    // 0x1427ad61e: mov dword ptr [r12 + 0x198], r14d
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint32_t*)0x7fff001fefd8 = 0x7912447f;

    // 0x1427ad664: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xc6;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0x6c;
    *(uint32_t*)0x7fff001fefdc = 0xc689a36c;

    // 0x1427ad676: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x13;
    *(uint8_t*)0x7fff001fefe6 = 0xbd;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint8_t*)0x7fff001fefe4 = 0xf1;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0xf9;
    *(uint8_t*)0x7fff001fefe1 = 0x60;
    *(uint64_t*)0x7fff001fefe0 = v8358;

    // 0x1427ad68f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb;
    *(uint8_t*)0x7fff001fefee = 0x27;
    *(uint8_t*)0x7fff001fefed = 0xec;
    *(uint8_t*)0x7fff001fefec = 0xb8;
    *(uint8_t*)0x7fff001fefeb = 0x24;
    *(uint8_t*)0x7fff001fefea = 0xcb;
    *(uint8_t*)0x7fff001fefe9 = 0xb2;
    *(uint64_t*)0x7fff001fefe8 = v8381;

    // 0x140427c51: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x140427c56;

    // 0x140427c5e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x140427c62;

    // 0xd7ffbe321590cbe6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = 0xc0;
```
