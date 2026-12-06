# Devirtualized pseudocode — chain driver_1403ae464

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae464` |
| seed | `0x297d23f5daa7bf56` |
| insns_emulated | `4000` |
| expected_insns | `1010` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xea233464a21569e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 6966 |
| stmts after lifting | 7925 |
| constant-only writes before fold | 7243 |
| constant-only writes after fold  | 7243 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6615 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xea233464a2155308
   rcx = 0x14032df60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xea233464a21569ea
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3323 ^ v2403)
    t3 = (v3718 + v2055)
    t4 = (v6491 - v6483)
    t5 = (v6493 + v6425)
    t6 = (v6509 - v6483)
    t7 = (v6501 - v6523)
    t8 = (v6535 + v6527)
    t9 = (v6483 + v6523)
   t10 = (v6511 - v6523)
   t11 = (v6545 + v6563)
   t12 = (v6553 - v6563)
   t13 = (v6622 - v6624)
   t14 = (v6686 + v6624)
   t15 = zext<?>(v6713)
   t16 = zext<?>(v6721)
   t17 = zext<?>(v6736)
   t18 = zext<?>(v6739)
   t19 = zext<?>(v6747)
   t20 = (v6762 >> 0x1b)
   t21 = zext<?>(v6771)
   t22 = zext<?>(v6774)
   t23 = zext<?>(v6791)
   t24 = zext<?>(v6794)
   t25 = concat(0x0, (((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v6846)
   t27 = zext<?>(v6862)
   t28 = zext<?>(v6871)
   t29 = (v6863 << 0x1b)
   t30 = (v6711 >> 0x36)
   t31 = zext<?>(v6909)
   t32 = concat(0x0, (((~(v6991) & ~(v6995)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v7040)
   t34 = zext<?>(v7049)
   t35 = concat(0x0, ((v7070 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v7074)
   t37 = zext<?>(v7082)
   t38 = zext<?>(v7090)
   t39 = zext<?>(v7099)
   t40 = zext<?>(v7116)
   t41 = (v7125 & v6886)
   t42 = (v7117 << 0x36)
   t43 = (v7127 | v7134)
   t44 = (v7148 - v7141)
   t45 = (v7158 + v7141)
   t46 = (v7438 + v3722)
   t47 = extract<63:56>(v2048)
   t48 = extract<55:48>(v2048)
   t49 = extract<47:40>(v2048)
   t50 = extract<39:32>(v2048)
   t51 = extract<31:24>(v2048)
   t52 = extract<23:16>(v2048)
   t53 = extract<15:8>(v2048)
   t54 = extract<63:56>(v2050)
   t55 = extract<55:48>(v2050)
   t56 = extract<47:40>(v2050)
   t57 = extract<39:32>(v2050)
   t58 = extract<31:24>(v2050)
   t59 = extract<23:16>(v2050)
   t60 = extract<15:8>(v2050)
   t61 = extract<63:56>(v2054)
   t62 = extract<55:48>(v2054)
   t63 = extract<47:40>(v2054)
   t64 = extract<39:32>(v2054)
   t65 = extract<31:24>(v2054)
   t66 = extract<23:16>(v2054)
   t67 = extract<15:8>(v2054)
   t68 = extract<63:56>(v2058)
   t69 = extract<55:48>(v2058)
   t70 = extract<47:40>(v2058)
   t71 = extract<39:32>(v2058)
   t72 = extract<31:24>(v2058)
   t73 = extract<23:16>(v2058)
   t74 = extract<15:8>(v2058)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2051)
   t83 = extract<55:48>(v2051)
   t84 = extract<47:40>(v2051)
   t85 = extract<39:32>(v2051)
   t86 = extract<31:24>(v2051)
   t87 = extract<23:16>(v2051)
   t88 = extract<15:8>(v2051)
   t89 = extract<63:56>(v2053)
   t90 = extract<55:48>(v2053)
   t91 = extract<47:40>(v2053)
   t92 = extract<39:32>(v2053)
   t93 = extract<31:24>(v2053)
   t94 = extract<23:16>(v2053)
   t95 = extract<15:8>(v2053)
   t96 = extract<63:56>(v2055)
   t97 = extract<55:48>(v2055)
   t98 = extract<47:40>(v2055)
   t99 = extract<39:32>(v2055)
  t100 = extract<31:24>(v2055)
  t101 = extract<23:16>(v2055)
  t102 = extract<15:8>(v2055)
  t103 = extract<63:56>(v2057)
  t104 = extract<55:48>(v2057)
  t105 = extract<47:40>(v2057)
  t106 = extract<39:32>(v2057)
  t107 = extract<31:24>(v2057)
  t108 = extract<23:16>(v2057)
  t109 = extract<15:8>(v2057)
  t110 = extract<63:56>(v2403)
  t111 = extract<55:48>(v2403)
  t112 = extract<47:40>(v2403)
  t113 = extract<39:32>(v2403)
  t114 = extract<31:24>(v2403)
  t115 = extract<23:16>(v2403)
  t116 = extract<15:8>(v2403)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2049)
  t125 = extract<55:48>(v2049)
  t126 = extract<47:40>(v2049)
  t127 = extract<39:32>(v2049)
  t128 = extract<31:24>(v2049)
  t129 = extract<23:16>(v2049)
  t130 = extract<15:8>(v2049)
  t131 = extract<63:56>(v3698)
  t132 = extract<55:48>(v3698)
  t133 = extract<47:40>(v3698)
  t134 = extract<39:32>(v3698)
  t135 = extract<31:24>(v3698)
  t136 = extract<23:16>(v3698)
  t137 = extract<15:8>(v3698)
  t138 = extract<63:56>(v3722)
  t139 = extract<55:48>(v3722)
  t140 = extract<47:40>(v3722)
  t141 = extract<39:32>(v3722)
  t142 = extract<31:24>(v3722)
  t143 = extract<23:16>(v3722)
  t144 = extract<15:8>(v3722)
  t145 = extract<63:56>(v3741)
  t146 = extract<55:48>(v3741)
  t147 = extract<47:40>(v3741)
  t148 = extract<39:32>(v3741)
  t149 = extract<31:24>(v3741)
  t150 = extract<23:16>(v3741)
  t151 = extract<15:8>(v3741)
  t152 = extract<63:56>(v4671)
  t153 = extract<55:48>(v4671)
  t154 = extract<47:40>(v4671)
  t155 = extract<39:32>(v4671)
  t156 = extract<31:24>(v4671)
  t157 = extract<23:16>(v4671)
  t158 = extract<15:8>(v4671)
  t159 = extract<63:56>(v4684)
  t160 = extract<55:48>(v4684)
  t161 = extract<47:40>(v4684)
  t162 = extract<39:32>(v4684)
  t163 = extract<31:24>(v4684)
  t164 = extract<23:16>(v4684)
  t165 = extract<15:8>(v4684)
  t166 = extract<63:56>(v4697)
  t167 = extract<55:48>(v4697)
  t168 = extract<47:40>(v4697)
  t169 = extract<39:32>(v4697)
  t170 = extract<31:24>(v4697)
  t171 = extract<23:16>(v4697)
  t172 = extract<15:8>(v4697)
  t173 = extract<63:56>(v4710)
  t174 = extract<55:48>(v4710)
  t175 = extract<47:40>(v4710)
  t176 = extract<39:32>(v4710)
  t177 = extract<31:24>(v4710)
  t178 = extract<23:16>(v4710)
  t179 = extract<15:8>(v4710)
  t180 = extract<63:56>(v4723)
  t181 = extract<55:48>(v4723)
  t182 = extract<47:40>(v4723)
  t183 = extract<39:32>(v4723)
  t184 = extract<31:24>(v4723)
  t185 = extract<23:16>(v4723)
  t186 = extract<15:8>(v4723)
  t187 = extract<63:56>(v4736)
  t188 = extract<55:48>(v4736)
  t189 = extract<47:40>(v4736)
  t190 = extract<39:32>(v4736)
  t191 = extract<31:24>(v4736)
  t192 = extract<23:16>(v4736)
  t193 = extract<15:8>(v4736)
  t194 = extract<63:56>(v6603)
  t195 = extract<55:48>(v6603)
  t196 = extract<47:40>(v6603)
  t197 = extract<39:32>(v6603)
  t198 = extract<31:24>(v6603)
  t199 = extract<23:16>(v6603)
  t200 = extract<15:8>(v6603)
  t201 = extract<63:56>(v6690)
  t202 = extract<55:48>(v6690)
  t203 = extract<47:40>(v6690)
  t204 = extract<39:32>(v6690)
  t205 = extract<31:24>(v6690)
  t206 = extract<23:16>(v6690)
  t207 = extract<15:8>(v6690)
  t208 = extract<31:0>(v6711)
  t209 = (v6736 & 0x7ffffff)
  t210 = (v6721 & 0x7ffffff)
  t211 = extract<31:0>(v6764)
  t212 = (v6771 & 0x7ffffff)
  t213 = -(v6747)
  t214 = (v6791 & 0x7ffffff)
  t215 = -(extract<31:0>(v6834))
  t216 = (0x7ffffff & v6862)
  t217 = extract<31:0>(v6900)
  t218 = (v6871 - v6846)
  t219 = extract<63:56>(v7012)
  t220 = extract<55:48>(v7012)
  t221 = extract<47:40>(v7012)
  t222 = extract<39:32>(v7012)
  t223 = extract<31:24>(v7012)
  t224 = extract<23:16>(v7012)
  t225 = extract<15:8>(v7012)
  t226 = extract<63:56>(v7025)
  t227 = extract<55:48>(v7025)
  t228 = extract<47:40>(v7025)
  t229 = extract<39:32>(v7025)
  t230 = extract<31:24>(v7025)
  t231 = extract<23:16>(v7025)
  t232 = extract<15:8>(v7025)
  t233 = (v6794 + extract<31:0>(v6834))
  t234 = -(v7040)
  t235 = (v7049 & 0x7ffffff)
  t236 = (extract<31:0>(v7072) & extract<31:0>(v6834))
  t237 = (v7074 | extract<31:0>(v7038))
  t238 = (v7082 + v6909)
  t239 = (v7099 - v7090)
  t240 = extract<63:56>(v7162)
  t241 = extract<55:48>(v7162)
  t242 = extract<47:40>(v7162)
  t243 = extract<39:32>(v7162)
  t244 = extract<31:24>(v7162)
  t245 = extract<23:16>(v7162)
  t246 = extract<15:8>(v7162)
  t247 = extract<63:56>(v7503)
  t248 = extract<55:48>(v7503)
  t249 = extract<47:40>(v7503)
  t250 = extract<39:32>(v7503)
  t251 = extract<31:24>(v7503)
  t252 = extract<23:16>(v7503)
  t253 = extract<15:8>(v7503)
  t254 = extract<63:56>(v7522)
  t255 = extract<55:48>(v7522)
  t256 = extract<47:40>(v7522)
  t257 = extract<39:32>(v7522)
  t258 = extract<31:24>(v7522)
  t259 = extract<23:16>(v7522)
  t260 = extract<15:8>(v7522)
  t261 = extract<63:56>(v7551)
  t262 = extract<55:48>(v7551)
  t263 = extract<47:40>(v7551)
  t264 = extract<39:32>(v7551)
  t265 = extract<31:24>(v7551)
  t266 = extract<23:16>(v7551)
  t267 = extract<15:8>(v7551)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f318c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142744531: mov rbp, rsp
    rbp = v2770;

    // 0x14274453b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142744547: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14274454f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14274458f: mov rax, rcx
    rax = v2865;

    // 0x1427445a0: mov rcx, r14
    rcx = v2882;

    // 0x1427445b3: imul rdx, rax
    rdx = v2902;

    // 0x1427445e4: mov rax, rsi
    rax = v2970;

    // 0x1427445f5: mov rdi, r10
    rdi = v2805;

    // 0x1427445f8: xor rdi, rsi
    rdi = v2985;

    // 0x1427445ff: mov rcx, rdi
    rcx = v2996;

    // 0x142744606: mov r8, rdi
    r8 = v2996;

    // 0x142744617: mov r9, r8
    r9 = v3032;

    // 0x142744624: mov r8, r10
    r8 = v2805;

    // 0x142744627: xor r8, rdi
    r8 = v3038;

    // 0x14274462e: mov rcx, r8
    rcx = v3049;

    // 0x142744635: mov rsi, r8
    rsi = v3049;

    // 0x142744649: mov r11, r9
    r11 = v3036;

    // 0x142744656: mov r8, r10
    r8 = v2805;

    // 0x142744659: xor r8, rdi
    r8 = v3098;

    // 0x142744660: mov rcx, r8
    rcx = v3109;

    // 0x142744667: mov r9, r8
    r9 = v3109;

    // 0x14274469c: sete bl
    rbx = t1;

    // 0x1427446ad: mov rdi, r10
    rdi = v2805;

    // 0x1427446b0: xor rdi, rsi
    rdi = v3194;

    // 0x1427446b7: mov rcx, rdi
    rcx = v3216;

    // 0x1427446be: mov r8, rdi
    r8 = v3216;

    // 0x1427446cf: and bl, al
    rbx = t1;

    // 0x14274470f: mov rbx, rsi
    rbx = v3315;

    // 0x142744720: mov r8, r13
    r8 = v3325;

    // 0x142744723: xor r8, rsi
    r8 = v3327;

    // 0x14274472a: mov rcx, r8
    rcx = v3338;

    // 0x142744731: mov rdi, r8
    rdi = v3338;

    // 0x142744745: mov r10, r13
    r10 = v3325;

    // 0x142744748: xor r10, r9
    r10 = v3367;

    // 0x14274474f: mov rcx, r10
    rcx = v3378;

    // 0x142744756: mov r11, r10
    r11 = v3378;

    // 0x14274477e: mov r10, rcx
    r10 = v3438;

    // 0x142744795: or rcx, rax
    rcx = v3471;

    // 0x1427447a2: imul rdx, rcx
    rdx = v3485;

    // 0x1427447b3: mov r11, rcx
    r11 = v3493;

    // 0x1427447d3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3522;

    // 0x1427447f0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14274480f: mov r9, r13
    r9 = v3325;

    // 0x142744812: xor r9, r8
    r9 = v3590;

    // 0x142744819: mov rcx, r9
    rcx = v3601;

    // 0x142744820: mov r14, r9
    r14 = v3601;

    // 0x142744848: mov r8, r13
    r8 = v3325;

    // 0x14274484b: xor r8, rdi
    r8 = v3651;

    // 0x142744852: mov rcx, r8
    rcx = v3662;

    // 0x142744859: mov r9, r8
    r9 = v3662;

    // 0x142744866: xor rbx, qword ptr [r12 + 0x150]
    rbx = t2;

    // 0x142744880: add rcx, qword ptr [r12 + 0x100]
    rcx = t3;

    // 0x14274488f: imul r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1427448d6: mov r9, r13
    r9 = v3325;

    // 0x1427448dd: xor r9, rdi
    r9 = v3805;

    // 0x1427448e4: mov rcx, r9
    rcx = v3827;

    // 0x1427448eb: mov r10, r9
    r10 = v3827;

    // 0x14274491f: or rcx, r8
    rcx = v3785;

    // 0x142744930: xor r13, r8
    r13 = v3930;

    // 0x142744937: mov rcx, r13
    rcx = v3939;

    // 0x14274493e: mov r10, r13
    r10 = v3939;

    // 0x142744977: mov rdi, rcx
    rdi = v4020;

    // 0x14274498e: imul rsi, rdi
    rsi = v3632;

    // 0x142744995: mov r8, qword ptr [rbp - 0x10]
    r8 = v2865;

    // 0x142744999: imul rcx, r8
    rcx = v4062;

    // 0x1427449dc: imul rdi, r13
    rdi = v4116;

    // 0x142744a05: add r11, rsi
    r11 = v4191;

    // 0x142744a44: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2805;

    // 0x142744a48: mov rcx, rdi
    rcx = v4280;

    // 0x142744a59: mov rax, rcx
    rax = v4284;

    // 0x142744a5f: mov rbx, rax
    rbx = v4295;

    // 0x142744a67: imul r12, r8
    r12 = v4272;

    // 0x142744a85: mov r11, rdx
    r11 = v4330;

    // 0x142744a88: mov rcx, rax
    rcx = v4329;

    // 0x142744a8b: add rcx, rbx
    rcx = v4300;

    // 0x142744abc: mov rsi, rcx
    rsi = v4338;

    // 0x142744ac9: mov rdi, rcx
    rdi = v4338;

    // 0x142744afc: mov rax, rcx
    rax = v4338;

    // 0x142744b39: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x142744b40: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142744b4a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142744b52: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142744b5a: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142744b68: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142744b76: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142744b84: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142744b9c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2922;

    // 0x142744bca: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x142744bf1: imul rcx, r13
    rcx = v4841;

    // 0x142744c02: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2807;

    // 0x142744c23: mov rdi, r14
    rdi = v4753;

    // 0x142744c26: xor rdi, rsi
    rdi = v4900;

    // 0x142744c2d: mov rcx, rdi
    rcx = v4911;

    // 0x142744c34: mov r13, rdi
    r13 = v4911;

    // 0x142744c4b: mov r10, rcx
    r10 = v4942;

    // 0x142744c5f: mov rsi, r14
    rsi = v4753;

    // 0x142744c62: xor rsi, rdx
    rsi = v4963;

    // 0x142744c69: mov rcx, rsi
    rcx = v4974;

    // 0x142744c70: mov rdi, rsi
    rdi = v4974;

    // 0x142744c7d: mov r9, rdi
    r9 = v5003;

    // 0x142744c8a: mov r8, r14
    r8 = v4753;

    // 0x142744c8d: xor r8, rdi
    r8 = v5012;

    // 0x142744c94: mov rcx, r8
    rcx = v5023;

    // 0x142744c9b: mov rsi, r8
    rsi = v5023;

    // 0x142744cbd: mov rdi, r14
    rdi = v4753;

    // 0x142744cc0: xor rdi, rdx
    rdi = v5074;

    // 0x142744cc7: mov rcx, rdi
    rcx = v5085;

    // 0x142744cce: mov r8, rdi
    r8 = v5085;

    // 0x142744d3a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3542;

    // 0x142744d53: mov rdi, r14
    rdi = v4753;

    // 0x142744d56: xor rdi, rsi
    rdi = v5247;

    // 0x142744d5d: mov rcx, rdi
    rcx = v5258;

    // 0x142744d64: mov r8, rdi
    r8 = v5258;

    // 0x142744d78: mov r9, qword ptr [rbp - 0x48]
    r9 = v4203;

    // 0x142744d9c: mov r8, rcx
    r8 = v5337;

    // 0x142744da9: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x142744dad: mov rdi, r9
    rdi = v5343;

    // 0x142744db0: xor rdi, rax
    rdi = v5341;

    // 0x142744db7: mov rcx, rdi
    rcx = v5354;

    // 0x142744dbe: mov rsi, rdi
    rsi = v5354;

    // 0x142744dc5: shr rsi, cl
    rsi = v5369;

    // 0x142744dcb: mov r11, r8
    r11 = v5383;

    // 0x142744de3: mov r8, r9
    r8 = v5343;

    // 0x142744de6: mov rbx, r9
    rbx = v5343;

    // 0x142744de9: xor r8, rdi
    r8 = v5414;

    // 0x142744df0: mov rcx, r8
    rcx = v5427;

    // 0x142744df7: mov rax, r8
    rax = v5427;

    // 0x142744e22: xor r9, r8
    r9 = v5483;

    // 0x142744e29: mov rcx, r9
    rcx = v5492;

    // 0x142744e30: mov rsi, r9
    rsi = v5492;

    // 0x142744e4e: mov r9, rbx
    r9 = v5418;

    // 0x142744e51: xor r9, r8
    r9 = v5539;

    // 0x142744e58: mov rcx, r9
    rcx = v5550;

    // 0x142744e5f: mov r10, r9
    r10 = v5550;

    // 0x142744ea1: mov rax, qword ptr [rbp - 0x10]
    rax = v2865;

    // 0x142744ea8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4020;

    // 0x142744ebc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3325;

    // 0x142744ec0: xor rdi, rax
    rdi = v5666;

    // 0x142744ec7: mov rcx, rdi
    rcx = v5677;

    // 0x142744ece: mov r8, rdi
    r8 = v5677;

    // 0x142744ef1: sub rax, rdx
    rax = v5735;

    // 0x142744ef4: imul rax, r13
    rax = v5737;

    // 0x142744ef8: add rax, rdx
    rax = v5745;

    // 0x142744efb: mov rcx, r8
    rcx = v5717;

    // 0x142744f0e: imul r9, rsi
    r9 = v5769;

    // 0x142744f1c: mov rsi, rbx
    rsi = v5418;

    // 0x142744f1f: xor rsi, rdx
    rsi = v5781;

    // 0x142744f26: mov rcx, rsi
    rcx = v5792;

    // 0x142744f2d: mov r10, rsi
    r10 = v5792;

    // 0x142744f4b: mov rdx, rbx
    rdx = v5418;

    // 0x142744f4e: xor rdx, rax
    rdx = v5840;

    // 0x142744f55: mov rcx, rdx
    rcx = v5851;

    // 0x142744f5c: mov rsi, rdx
    rsi = v5851;

    // 0x142744f87: mov rsi, rbx
    rsi = v5418;

    // 0x142744f8a: xor rsi, rax
    rsi = v5907;

    // 0x142744f91: mov rcx, rsi
    rcx = v5918;

    // 0x142744f98: mov rdi, rsi
    rdi = v5918;

    // 0x142744fbc: mov r11, qword ptr [rbp - 0x38]
    r11 = v4093;

    // 0x142744fd4: imul rax, rsi
    rax = v5998;

    // 0x142744fe8: mov rdi, rbx
    rdi = v5418;

    // 0x142744feb: xor rdi, rsi
    rdi = v6019;

    // 0x142744ff2: mov rcx, rdi
    rcx = v6030;

    // 0x142744ff9: mov r8, rdi
    r8 = v6030;

    // 0x14274500d: mov rdi, r11
    rdi = v6070;

    // 0x142745031: mov rsi, rbx
    rsi = v5418;

    // 0x142745034: xor rsi, rdx
    rsi = v6105;

    // 0x14274503b: mov rcx, rsi
    rcx = v6116;

    // 0x142745042: mov r11, rsi
    r11 = v6116;

    // 0x142745061: mov rdx, r11
    rdx = v6165;

    // 0x142745074: xor rbx, rdi
    rbx = v6201;

    // 0x14274507b: mov rcx, rbx
    rcx = v6210;

    // 0x142745082: mov rsi, rbx
    rsi = v6210;

    // 0x1427450ac: lea rdx, [rax + rcx]
    rdx = v6006;

    // 0x1427450b9: sub rsi, rcx
    rsi = v6300;

    // 0x1427450bc: mov rax, qword ptr [rbp - 0x18]
    rax = v2970;

    // 0x1427450d7: mov r9, rcx
    r9 = v6325;

    // 0x1427450de: sub rsi, rax
    rsi = v6308;

    // 0x1427450f5: add rdx, rax
    rdx = v6372;

    // 0x142745105: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3286;

    // 0x142745110: add rax, rcx
    rax = v6390;

    // 0x14274512d: mov rdx, r14
    rdx = v4753;

    // 0x142745133: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3698;

    // 0x142745137: sub rsi, rdx
    rsi = v6458;

    // 0x142745141: imul rsi, r13
    rsi = v6460;

    // 0x142745145: add rsi, rdx
    rsi = v6479;

    // 0x142745148: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x14274514c: sub rcx, rsi
    rcx = t4;

    // 0x14274514f: add rcx, rax
    rcx = t5;

    // 0x142745152: mov r8, qword ptr [rbp - 0x78]
    r8 = v4671;

    // 0x142745156: sub r8, rsi
    r8 = t6;

    // 0x142745159: mov rax, r8
    rax = v6511;

    // 0x14274515c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5648;

    // 0x142745160: imul rax, rbx
    rax = v6519;

    // 0x142745164: sub rcx, rax
    rcx = t7;

    // 0x142745171: add rdx, rcx
    rdx = t8;

    // 0x142745174: add rsi, rax
    rsi = t9;

    // 0x142745177: sub r8, rax
    r8 = t10;

    // 0x14274517a: mov r11, qword ptr [rbp - 0x20]
    r11 = v5978;

    // 0x14274517e: imul rdx, r11
    rdx = v6537;

    // 0x142745182: add rsi, rdx
    rsi = t11;

    // 0x142745185: sub r8, rdx
    r8 = t12;

    // 0x142745188: or r15, r9
    r15 = v6341;

    // 0x14274518b: mov rax, r15
    rax = v6583;

    // 0x14274518e: or rax, rdi
    rax = v6398;

    // 0x142745195: add r8, rsi
    r8 = v6567;

    // 0x14274519c: mov rax, qword ptr [rbp - 0x80]
    rax = v4684;

    // 0x1427451a0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4723;

    // 0x1427451a7: sub rax, rdx
    rax = t13;

    // 0x1427451aa: or r15, r11
    r15 = v6561;

    // 0x1427451b1: mov rsi, rdi
    rsi = v6398;

    // 0x1427451b4: or rsi, r13
    rsi = v5639;

    // 0x1427451b7: or rsi, rbx
    rsi = v6654;

    // 0x1427451ba: or rsi, r15
    rsi = v6661;

    // 0x1427451c1: imul rax, rsi
    rax = v6626;

    // 0x1427451c5: add rax, rdx
    rax = t14;

    // 0x1427451cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4697;

    // 0x1427451d6: or eax, r10d
    rax = t15;

    // 0x1427451d9: lea r9d, [r14 + r10]
    r9 = t16;

    // 0x1427451dd: mov ecx, r9d
    rcx = t16;

    // 0x1427451e9: mov esi, r10d
    rsi = t17;

    // 0x1427451ec: and esi, r15d
    rsi = t18;

    // 0x1427451ef: and ecx, r15d
    rcx = t19;

    // 0x1427451f5: mov rbx, r10
    rbx = v6711;

    // 0x1427451f8: shr rbx, 0x1b
    rbx = t20;

    // 0x1427451fc: mov r8d, ebx
    r8 = t21;

    // 0x1427451ff: and r8d, r15d
    r8 = t22;

    // 0x142745202: mov rdi, r14
    rdi = v4753;

    // 0x142745209: lea eax, [rdi + rbx]
    rax = t23;

    // 0x14274520c: or ebx, edi
    rbx = t24;

    // 0x14274521b: seta r12b
    r12 = t25;

    // 0x14274521f: add eax, edx
    rax = t23;

    // 0x142745221: mov ecx, eax
    rcx = t23;

    // 0x142745223: and ecx, r15d
    rcx = t26;

    // 0x142745228: sub eax, r12d
    rax = t27;

    // 0x14274522b: and r15d, eax
    r15 = t28;

    // 0x14274522e: shl rax, 0x1b
    rax = t29;

    // 0x142745232: or r9, rax
    r9 = v6879;

    // 0x142745239: shr r10, 0x36
    r10 = t30;

    // 0x142745240: or esi, r10d
    rsi = t31;

    // 0x142745252: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5150;

    // 0x14274527c: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x142745283: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6404;

    // 0x14274528b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6603;

    // 0x142745293: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6690;

    // 0x14274529b: seta al
    rax = t32;

    // 0x14274529e: add ebx, r12d
    rbx = t33;

    // 0x1427452a1: neg ebx
    rbx = t34;

    // 0x1427452ab: sete cl
    rcx = t35;

    // 0x1427452ae: and ecx, r12d
    rcx = t36;

    // 0x1427452b1: or ecx, eax
    rcx = t37;

    // 0x1427452b3: add ecx, esi
    rcx = t38;

    // 0x1427452b5: add r14d, r10d
    r14 = t39;

    // 0x1427452b8: add r14d, r8d
    r14 = t39;

    // 0x1427452bb: sub r14d, ecx
    r14 = t40;

    // 0x1427452c8: and rax, r9
    rax = t41;

    // 0x1427452cb: shl r14, 0x36
    r14 = t42;

    // 0x1427452cf: or rax, r14
    rax = t43;

    // 0x1427452d2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4710;

    // 0x1427452d9: sub rcx, rax
    rcx = t44;

    // 0x1427452dc: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7150;

    // 0x1427452e1: add rcx, rax
    rcx = t45;

    // 0x1427452f9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x14274530b: mov r11, qword ptr [rbp - 0x48]
    r11 = v5383;

    // 0x14274531d: add rbx, r15
    rbx = v7199;

    // 0x142745320: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5639;

    // 0x142745327: imul rbx, rsi
    rbx = v7201;

    // 0x142745339: mov rdx, rsi
    rdx = v7215;

    // 0x142745340: add rdx, rdi
    rdx = v7187;

    // 0x142745355: add rax, rsi
    rax = v7235;

    // 0x142745358: mov r10, qword ptr [rbp - 0x28]
    r10 = v5648;

    // 0x142745360: add rdx, rax
    rdx = v7255;

    // 0x142745363: sub rsi, rax
    rsi = v7235;

    // 0x14274536e: add rax, qword ptr [rbp - 0xe0]
    rax = v4795;

    // 0x142745387: add rax, rsi
    rax = v7281;

    // 0x14274538a: add rcx, rsi
    rcx = v7267;

    // 0x14274538d: add rdi, rsi
    rdi = v7267;

    // 0x142745390: mov r12, qword ptr [rbp - 0x20]
    r12 = v5978;

    // 0x142745394: imul rax, r12
    rax = v7299;

    // 0x142745398: add rdx, rax
    rdx = v7325;

    // 0x1427453a1: mov rax, rcx
    rax = v7337;

    // 0x1427453a4: mov r8, qword ptr [rbp - 0x38]
    r8 = v6147;

    // 0x1427453ac: add rdx, rax
    rdx = v7329;

    // 0x1427453af: sub rdi, rax
    rdi = v7345;

    // 0x1427453b2: sub rcx, rax
    rcx = v7337;

    // 0x1427453b5: mov r14, qword ptr [rbp - 0x68]
    r14 = v6325;

    // 0x1427453bd: add rdx, rdi
    rdx = v7361;

    // 0x1427453c0: sub rcx, rdi
    rcx = v7377;

    // 0x1427453c3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3286;

    // 0x1427453ce: add rcx, rdx
    rcx = v7391;

    // 0x1427453f4: add rcx, qword ptr [rbp - 0x110]
    rcx = t46;

    // 0x1427453fb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3792;

    // 0x142745402: or rdx, qword ptr [rbp - 0x120]
    rdx = v2835;

    // 0x142745409: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3901;

    // 0x142745410: or rsi, rdx
    rsi = v7450;

    // 0x142745413: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4003;

    // 0x14274541a: or rdx, rsi
    rdx = v7459;

    // 0x14274541d: or rdx, r9
    rdx = v7407;

    // 0x142745420: or rdx, qword ptr [rbp - 0x60]
    rdx = v6634;

    // 0x142745424: imul rdx, rcx
    rdx = v7440;

    // 0x142745435: add rcx, rdx
    rcx = v7489;

    // 0x14274543f: mov rax, qword ptr [rbp - 0x118]
    rax = v3741;

    // 0x14274544d: mov rax, qword ptr [rbp - 0xe8]
    rax = v4736;

    // 0x142745454: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5232;

    // 0x142745458: sub rax, rcx
    rax = v7535;

    // 0x14274545b: imul rax, qword ptr [rbp - 0x10]
    rax = v7539;

    // 0x142745460: add rax, rcx
    rax = v7547;

    // 0x14274546a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5186;

    // 0x142745471: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5717;

    // 0x142745485: imul rax, r10
    rax = v7584;

    // 0x14274548c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6165;

    // 0x1427454a4: add rcx, rax
    rcx = v7596;

    // 0x1427454cc: add rdx, rax
    rdx = v7656;

    // 0x1427454f4: imul rcx, r10
    rcx = v7703;

    // 0x142745508: imul rdx, r12
    rdx = v7725;

    // 0x142745520: sub r15, rsi
    r15 = v7737;

    // 0x142745534: sub r15, rdi
    r15 = v7759;

    // 0x142745548: add rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x142745555: add rax, rsi
    rax = v7827;

    // 0x142745558: add rax, rdi
    rax = v7835;

    // 0x14274555b: add rax, r8
    rax = v7843;

    // 0x14274556f: mov r12, r13
    r12 = v6997;

    // 0x142745579: pop rbp
    rbp = v2057;

    // 0x1404605c0: mov rsp, r12
    rsp = v7877;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7012;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7025;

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
    r9 = v7162;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7413;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7503;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7522;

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
    rdx = v7551;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404605d0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t47;
    *(uint8_t*)0x7fff001fee4e = t48;
    *(uint8_t*)0x7fff001fee4d = t49;
    *(uint8_t*)0x7fff001fee4c = t50;
    *(uint8_t*)0x7fff001fee4b = t51;
    *(uint8_t*)0x7fff001fee4a = t52;
    *(uint8_t*)0x7fff001fee49 = t53;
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
    *(uint8_t*)0x7fff001fee77 = t54;
    *(uint8_t*)0x7fff001fee76 = t55;
    *(uint8_t*)0x7fff001fee75 = t56;
    *(uint8_t*)0x7fff001fee74 = t57;
    *(uint8_t*)0x7fff001fee73 = t58;
    *(uint8_t*)0x7fff001fee72 = t59;
    *(uint8_t*)0x7fff001fee71 = t60;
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
    *(uint8_t*)0x7fff001fee97 = t61;
    *(uint8_t*)0x7fff001fee96 = t62;
    *(uint8_t*)0x7fff001fee95 = t63;
    *(uint8_t*)0x7fff001fee94 = t64;
    *(uint8_t*)0x7fff001fee93 = t65;
    *(uint8_t*)0x7fff001fee92 = t66;
    *(uint8_t*)0x7fff001fee91 = t67;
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
    *(uint8_t*)0x7fff001feecf = t68;
    *(uint8_t*)0x7fff001feece = t69;
    *(uint8_t*)0x7fff001feecd = t70;
    *(uint8_t*)0x7fff001feecc = t71;
    *(uint8_t*)0x7fff001feecb = t72;
    *(uint8_t*)0x7fff001feeca = t73;
    *(uint8_t*)0x7fff001feec9 = t74;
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
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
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
    *(uint8_t*)0x7fff001fef2f = t82;
    *(uint8_t*)0x7fff001fef2e = t83;
    *(uint8_t*)0x7fff001fef2d = t84;
    *(uint8_t*)0x7fff001fef2c = t85;
    *(uint8_t*)0x7fff001fef2b = t86;
    *(uint8_t*)0x7fff001fef2a = t87;
    *(uint8_t*)0x7fff001fef29 = t88;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t89;
    *(uint8_t*)0x7fff001fef3e = t90;
    *(uint8_t*)0x7fff001fef3d = t91;
    *(uint8_t*)0x7fff001fef3c = t92;
    *(uint8_t*)0x7fff001fef3b = t93;
    *(uint8_t*)0x7fff001fef3a = t94;
    *(uint8_t*)0x7fff001fef39 = t95;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t96;
    *(uint8_t*)0x7fff001fef46 = t97;
    *(uint8_t*)0x7fff001fef45 = t98;
    *(uint8_t*)0x7fff001fef44 = t99;
    *(uint8_t*)0x7fff001fef43 = t100;
    *(uint8_t*)0x7fff001fef42 = t101;
    *(uint8_t*)0x7fff001fef41 = t102;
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
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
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
    *(uint8_t*)0x7fff001fef97 = t110;
    *(uint8_t*)0x7fff001fef96 = t111;
    *(uint8_t*)0x7fff001fef95 = t112;
    *(uint8_t*)0x7fff001fef94 = t113;
    *(uint8_t*)0x7fff001fef93 = t114;
    *(uint8_t*)0x7fff001fef92 = t115;
    *(uint8_t*)0x7fff001fef91 = t116;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t117;
    *(uint8_t*)0x7fff001fef9e = t118;
    *(uint8_t*)0x7fff001fef9d = t119;
    *(uint8_t*)0x7fff001fef9c = t120;
    *(uint8_t*)0x7fff001fef9b = t121;
    *(uint8_t*)0x7fff001fef9a = t122;
    *(uint8_t*)0x7fff001fef99 = t123;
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
    *(uint8_t*)0x7fff001fefb7 = t124;
    *(uint8_t*)0x7fff001fefb6 = t125;
    *(uint8_t*)0x7fff001fefb5 = t126;
    *(uint8_t*)0x7fff001fefb4 = t127;
    *(uint8_t*)0x7fff001fefb3 = t128;
    *(uint8_t*)0x7fff001fefb2 = t129;
    *(uint8_t*)0x7fff001fefb1 = t130;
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

    // 0x1403ae47b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f319d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f31ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142744530: push rbp
    *(uint8_t*)0x7fff001fee37 = t103;
    *(uint8_t*)0x7fff001fee36 = t104;
    *(uint8_t*)0x7fff001fee35 = t105;
    *(uint8_t*)0x7fff001fee34 = t106;
    *(uint8_t*)0x7fff001fee33 = t107;
    *(uint8_t*)0x7fff001fee32 = t108;
    *(uint8_t*)0x7fff001fee31 = t109;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142744543: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142744570: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9d0f61e92eb68341;

    // 0x142744576: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2835;

    // 0x142744589: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9d0f61e92eb68342;

    // 0x142744592: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x1427445bd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x1427445cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf441ae76e2595137;

    // 0x1427445dd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf441ae76e2595138;

    // 0x1427445e7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2970;

    // 0x142744688: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3096;

    // 0x1427446a9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1427446de: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x971b8532ebf635ac;

    // 0x1427446ee: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3286;

    // 0x142744781: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x56;
    *(uint8_t*)0x7fff001fed2d = 0xd5;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc5;
    *(uint8_t*)0x7fff001fed2a = 0x5;
    *(uint8_t*)0x7fff001fed29 = 0x42;
    *(uint64_t*)0x7fff001fed28 = v3438;

    // 0x1427447df: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3542;

    // 0x14274486e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t131;
    *(uint8_t*)0x7fff001fedd6 = t132;
    *(uint8_t*)0x7fff001fedd5 = t133;
    *(uint8_t*)0x7fff001fedd4 = t134;
    *(uint8_t*)0x7fff001fedd3 = t135;
    *(uint8_t*)0x7fff001fedd2 = t136;
    *(uint8_t*)0x7fff001fedd1 = t137;
    *(uint64_t*)0x7fff001fedd0 = v3698;

    // 0x142744888: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t138;
    *(uint8_t*)0x7fff001fed26 = t139;
    *(uint8_t*)0x7fff001fed25 = t140;
    *(uint8_t*)0x7fff001fed24 = t141;
    *(uint8_t*)0x7fff001fed23 = t142;
    *(uint8_t*)0x7fff001fed22 = t143;
    *(uint8_t*)0x7fff001fed21 = t144;
    *(uint64_t*)0x7fff001fed20 = v3722;

    // 0x142744898: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t145;
    *(uint8_t*)0x7fff001fed1e = t146;
    *(uint8_t*)0x7fff001fed1d = t147;
    *(uint8_t*)0x7fff001fed1c = t148;
    *(uint8_t*)0x7fff001fed1b = t149;
    *(uint8_t*)0x7fff001fed1a = t150;
    *(uint8_t*)0x7fff001fed19 = t151;
    *(uint64_t*)0x7fff001fed18 = v3741;

    // 0x1427448c5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3792;

    // 0x1427448d9: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x1427448ff: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3647;

    // 0x142744916: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3901;

    // 0x14274495f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744966: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4003;

    // 0x14274497a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4020;

    // 0x1427449aa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7b9bcecccf93b45e;

    // 0x1427449e0: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x142744a08: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4203;

    // 0x142744a16: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xd4;
    *(uint8_t*)0x7fff001fed8e = 0xb6;
    *(uint8_t*)0x7fff001fed8d = 0x7e;
    *(uint8_t*)0x7fff001fed8c = 0x8a;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0xfa;
    *(uint8_t*)0x7fff001fed89 = 0x29;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x142744a30: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142744ad9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744ae0: cmp eax, edx
    *(bytes<0>*)<sym> = 0x155308;

    // 0x142744b1a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744b26: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744b36: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x68c944;

    // 0x142744b43: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x1d;
    *(uint8_t*)0x7fff001fed95 = 0x42;
    *(uint8_t*)0x7fff001fed94 = 0xc9;
    *(uint8_t*)0x7fff001fed93 = 0x14;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v4658;

    // 0x142744b4e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t152;
    *(uint8_t*)0x7fff001fedbe = t153;
    *(uint8_t*)0x7fff001fedbd = t154;
    *(uint8_t*)0x7fff001fedbc = t155;
    *(uint8_t*)0x7fff001fedbb = t156;
    *(uint8_t*)0x7fff001fedba = t157;
    *(uint8_t*)0x7fff001fedb9 = t158;
    *(uint64_t*)0x7fff001fedb8 = v4671;

    // 0x142744b56: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t159;
    *(uint8_t*)0x7fff001fedb6 = t160;
    *(uint8_t*)0x7fff001fedb5 = t161;
    *(uint8_t*)0x7fff001fedb4 = t162;
    *(uint8_t*)0x7fff001fedb3 = t163;
    *(uint8_t*)0x7fff001fedb2 = t164;
    *(uint8_t*)0x7fff001fedb1 = t165;
    *(uint64_t*)0x7fff001fedb0 = v4684;

    // 0x142744b61: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t166;
    *(uint8_t*)0x7fff001fed6e = t167;
    *(uint8_t*)0x7fff001fed6d = t168;
    *(uint8_t*)0x7fff001fed6c = t169;
    *(uint8_t*)0x7fff001fed6b = t170;
    *(uint8_t*)0x7fff001fed6a = t171;
    *(uint8_t*)0x7fff001fed69 = t172;
    *(uint64_t*)0x7fff001fed68 = v4697;

    // 0x142744b6f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t173;
    *(uint8_t*)0x7fff001fed66 = t174;
    *(uint8_t*)0x7fff001fed65 = t175;
    *(uint8_t*)0x7fff001fed64 = t176;
    *(uint8_t*)0x7fff001fed63 = t177;
    *(uint8_t*)0x7fff001fed62 = t178;
    *(uint8_t*)0x7fff001fed61 = t179;
    *(uint64_t*)0x7fff001fed60 = v4710;

    // 0x142744b7d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t180;
    *(uint8_t*)0x7fff001fed76 = t181;
    *(uint8_t*)0x7fff001fed75 = t182;
    *(uint8_t*)0x7fff001fed74 = t183;
    *(uint8_t*)0x7fff001fed73 = t184;
    *(uint8_t*)0x7fff001fed72 = t185;
    *(uint8_t*)0x7fff001fed71 = t186;
    *(uint64_t*)0x7fff001fed70 = v4723;

    // 0x142744b8b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t187;
    *(uint8_t*)0x7fff001fed4e = t188;
    *(uint8_t*)0x7fff001fed4d = t189;
    *(uint8_t*)0x7fff001fed4c = t190;
    *(uint8_t*)0x7fff001fed4b = t191;
    *(uint8_t*)0x7fff001fed4a = t192;
    *(uint8_t*)0x7fff001fed49 = t193;
    *(uint64_t*)0x7fff001fed48 = v4736;

    // 0x142744bc3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xea;
    *(uint8_t*)0x7fff001fed56 = 0x23;
    *(uint8_t*)0x7fff001fed55 = 0x34;
    *(uint8_t*)0x7fff001fed54 = 0x64;
    *(uint8_t*)0x7fff001fed53 = 0xa2;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0x53;
    *(uint64_t*)0x7fff001fed50 = v4795;

    // 0x142744d01: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5150;

    // 0x142744d11: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x11;

    // 0x142744d17: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xa5;
    *(uint8_t*)0x7fff001fed5e = 0x7f;
    *(uint8_t*)0x7fff001fed5d = 0x8d;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0x59;
    *(uint8_t*)0x7fff001fed5a = 0xaa;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v5186;

    // 0x142744d42: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5232;

    // 0x142744d7c: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0xea;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x34;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v4863;

    // 0x142744d96: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb142148e4f47d59c;

    // 0x142744dce: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5383;

    // 0x142744eae: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5648;

    // 0x142744ee3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0x2b;
    *(uint8_t*)0x7fff001fede5 = 0xef;
    *(uint8_t*)0x7fff001fede4 = 0x5;
    *(uint8_t*)0x7fff001fede3 = 0x75;
    *(uint8_t*)0x7fff001fede2 = 0xc2;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v5717;

    // 0x142744fc3: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5978;

    // 0x142745020: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xefd0e53250cce2e0;

    // 0x14274505d: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x3a;
    *(uint8_t*)0x7fff001fedf6 = 0xb0;
    *(uint8_t*)0x7fff001fedf5 = 0x27;
    *(uint8_t*)0x7fff001fedf4 = 0xbf;
    *(uint8_t*)0x7fff001fedf3 = 0x1f;
    *(uint8_t*)0x7fff001fedf2 = 0x2d;
    *(uint8_t*)0x7fff001fedf1 = 0xc5;
    *(uint64_t*)0x7fff001fedf0 = v6165;

    // 0x1427450a4: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6147;

    // 0x1427450da: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6325;

    // 0x142745113: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x53;
    *(uint8_t*)0x7fff001fee1e = 0x8c;
    *(uint8_t*)0x7fff001fee1d = 0x99;
    *(uint8_t*)0x7fff001fee1c = 0xe;
    *(uint8_t*)0x7fff001fee1b = 0xb4;
    *(uint8_t*)0x7fff001fee1a = 0x30;
    *(uint8_t*)0x7fff001fee19 = 0x7d;
    *(uint64_t*)0x7fff001fee18 = v6404;

    // 0x14274513a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5639;

    // 0x142745198: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t194;
    *(uint8_t*)0x7fff001fedbe = t195;
    *(uint8_t*)0x7fff001fedbd = t196;
    *(uint8_t*)0x7fff001fedbc = t197;
    *(uint8_t*)0x7fff001fedbb = t198;
    *(uint8_t*)0x7fff001fedba = t199;
    *(uint8_t*)0x7fff001fedb9 = t200;
    *(uint64_t*)0x7fff001fedb8 = v6603;

    // 0x1427451ad: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6634;

    // 0x1427451bd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6668;

    // 0x1427451c8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t201;
    *(uint8_t*)0x7fff001fedb6 = t202;
    *(uint8_t*)0x7fff001fedb5 = t203;
    *(uint8_t*)0x7fff001fedb4 = t204;
    *(uint8_t*)0x7fff001fedb3 = t205;
    *(uint8_t*)0x7fff001fedb2 = t206;
    *(uint8_t*)0x7fff001fedb1 = t207;
    *(uint64_t*)0x7fff001fedb0 = v6690;

    // 0x1427451d6: or eax, r10d
    *(bytes<0>*)<sym> = t208;

    // 0x1427451d9: lea r9d, [r14 + r10]
    *(bytes<0>*)<sym> = t208;

    // 0x1427451e9: mov esi, r10d
    *(bytes<0>*)<sym> = t208;

    // 0x1427451ec: and esi, r15d
    *(bytes<0>*)<sym> = t209;

    // 0x1427451ef: and ecx, r15d
    *(bytes<0>*)<sym> = t210;

    // 0x1427451fc: mov r8d, ebx
    *(bytes<0>*)<sym> = t211;

    // 0x1427451ff: and r8d, r15d
    *(bytes<0>*)<sym> = t212;

    // 0x142745209: lea eax, [rdi + rbx]
    *(bytes<0>*)<sym> = t211;

    // 0x14274520c: or ebx, edi
    *(bytes<0>*)<sym> = t211;

    // 0x142745210: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745218: cmp r9d, ecx
    *(bytes<0>*)<sym> = t213;

    // 0x142745223: and ecx, r15d
    *(bytes<0>*)<sym> = t214;

    // 0x142745228: sub eax, r12d
    *(bytes<0>*)<sym> = t215;

    // 0x14274522b: and r15d, eax
    *(bytes<0>*)<sym> = t216;

    // 0x142745240: or esi, r10d
    *(bytes<0>*)<sym> = t217;

    // 0x142745245: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274525d: mov byte ptr [r13 + r8], r11b
    *(uint8_t*)0x7fff001feda8 = 0x11;

    // 0x142745267: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745279: cmp r15d, ecx
    *(bytes<0>*)<sym> = t218;

    // 0x142745287: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0x53;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0x99;
    *(uint8_t*)0x7fff001fee44 = 0xe;
    *(uint8_t*)0x7fff001fee43 = 0xb4;
    *(uint8_t*)0x7fff001fee42 = 0x30;
    *(uint8_t*)0x7fff001fee41 = 0x7d;
    *(uint64_t*)0x7fff001fee40 = v6999;

    // 0x14274528f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
    *(uint64_t*)0x7fff001fee48 = v7012;

    // 0x142745297: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
    *(uint64_t*)0x7fff001fee70 = v7025;

    // 0x14274529e: add ebx, r12d
    *(bytes<0>*)<sym> = t233;

    // 0x1427452a1: neg ebx
    *(bytes<0>*)<sym> = t234;

    // 0x1427452a5: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t235;

    // 0x1427452ae: and ecx, r12d
    *(bytes<0>*)<sym> = t236;

    // 0x1427452b1: or ecx, eax
    *(bytes<0>*)<sym> = t237;

    // 0x1427452b3: add ecx, esi
    *(bytes<0>*)<sym> = t238;

    // 0x1427452b5: add r14d, r10d
    *(bytes<0>*)<sym> = t217;

    // 0x1427452bb: sub r14d, ecx
    *(bytes<0>*)<sym> = t239;

    // 0x1427452e4: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v7162;

    // 0x1427453d1: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xea;
    *(uint8_t*)0x7fff001fef36 = 0x23;
    *(uint8_t*)0x7fff001fef35 = 0x34;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0xa2;
    *(uint8_t*)0x7fff001fef32 = 0x15;
    *(uint8_t*)0x7fff001fef31 = 0x53;
    *(uint64_t*)0x7fff001fef30 = v7413;

    // 0x142745438: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
    *(uint64_t*)0x7fff001fef40 = v7503;

    // 0x142745446: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
    *(uint64_t*)0x7fff001fef60 = v7522;

    // 0x142745463: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
    *(uint64_t*)0x7fff001fefb0 = v7551;

    // 0x1427454cf: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc6;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0x6c;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint64_t*)0x7fff001fefd8 = v7668;

    // 0x1404605c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1404605c8;

    // 0x1404605d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1404605d4;

    // 0xea233464a21569e8: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = 0x88;
```
