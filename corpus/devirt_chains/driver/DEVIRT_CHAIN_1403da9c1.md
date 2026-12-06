# Devirtualized pseudocode — chain driver_1403da9c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da9c1` |
| seed | `0x6040d23063aa4705` |
| insns_emulated | `4000` |
| expected_insns | `975` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c65628186e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 6971 |
| stmts after lifting | 7896 |
| constant-only writes before fold | 7245 |
| constant-only writes after fold  | 7245 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6652 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c65628186e5
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4096)
    t2 = (v6367 & 0xffffffffffffff00)
    t3 = (v6371 - v6378)
    t4 = (v6369 - v6378)
    t5 = (v6378 + v6422)
    t6 = (v6388 - v6422)
    t7 = zext<?>(v6471)
    t8 = zext<?>(v6479)
    t9 = zext<?>(v6512)
   t10 = (v6529 >> 0x1d)
   t11 = zext<?>(v6556)
   t12 = zext<?>(v6559)
   t13 = concat(0x0, (((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v6601)
   t16 = zext<?>(v6612)
   t17 = zext<?>(v6620)
   t18 = zext<?>(v6629)
   t19 = zext<?>(v6638)
   t20 = (v6630 << 0x1d)
   t21 = (v6660 >> 0x3a)
   t22 = concat(0x0, extract<7:0>(v6662))
   t23 = concat(0x0, (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v6697)
   t25 = concat(extract<63:8>(v6698), ((v6711 == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, ((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6711 == 1) ? 0x1 : 0x0)))
   t27 = concat(0x0, (((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6711 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0)))
   t28 = concat(extract<63:8>(v6698), (((~(v6731) & ~(v6735)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v6739)
   t30 = zext<?>(v6748)
   t31 = concat(extract<63:8>(v6613), ((v6762 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, (extract<7:0>(v6662) + (((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6711 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))))
   t33 = concat(0x0, ((((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0) & ((v6762 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (((((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0) & ((v6762 == 1) ? 0x1 : 0x0)) | (((~(v6731) & ~(v6735)) == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0) & ((v6762 == 1) ? 0x1 : 0x0)) | (((~(v6731) & ~(v6735)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6662)))
   t36 = concat(0x0, ((extract<7:0>(v6662) + (((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6711 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))) - ((((((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0) & ((v6762 == 1) ? 0x1 : 0x0)) | (((~(v6731) & ~(v6735)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6662))))
   t37 = (v6812 & v6653)
   t38 = zext<?>(v6822)
   t39 = (v6823 << 0x3a)
   t40 = (v6814 | v6825)
   t41 = zext<?>(v6841)
   t42 = zext<?>(v6844)
   t43 = zext<?>(v6854)
   t44 = (v6869 >> 0x1a)
   t45 = zext<?>(v6878)
   t46 = zext<?>(v6881)
   t47 = zext<?>(v6898)
   t48 = zext<?>(v6901)
   t49 = concat(0x0, (((~(v6937) & ~(v6941)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6955)
   t51 = zext<?>(v6971)
   t52 = zext<?>(v6980)
   t53 = (v6972 << 0x1a)
   t54 = (v6469 >> 0x34)
   t55 = zext<?>(v7018)
   t56 = concat(0x0, (((~(v7090) & ~(v7094)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v7098)
   t58 = zext<?>(v7107)
   t59 = concat(0x0, ((v7128 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v7132)
   t61 = zext<?>(v7140)
   t62 = zext<?>(v7148)
   t63 = zext<?>(v7157)
   t64 = zext<?>(v7174)
   t65 = (v6995 & v7183)
   t66 = (v7175 << 0x34)
   t67 = (v7185 | v7192)
   t68 = (v7199 - v6832)
   t69 = (v7216 + v6832)
   t70 = (v7228 - v7220)
   t71 = (v7242 - v7220)
   t72 = (v7220 + v7238)
   t73 = (v7244 - v7238)
   t74 = -(v7410)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2054)
   t90 = extract<55:48>(v2054)
   t91 = extract<47:40>(v2054)
   t92 = extract<39:32>(v2054)
   t93 = extract<31:24>(v2054)
   t94 = extract<23:16>(v2054)
   t95 = extract<15:8>(v2054)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2056)
  t104 = extract<55:48>(v2056)
  t105 = extract<47:40>(v2056)
  t106 = extract<39:32>(v2056)
  t107 = extract<31:24>(v2056)
  t108 = extract<23:16>(v2056)
  t109 = extract<15:8>(v2056)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2053)
  t118 = extract<55:48>(v2053)
  t119 = extract<47:40>(v2053)
  t120 = extract<39:32>(v2053)
  t121 = extract<31:24>(v2053)
  t122 = extract<23:16>(v2053)
  t123 = extract<15:8>(v2053)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2403)
  t139 = extract<55:48>(v2403)
  t140 = extract<47:40>(v2403)
  t141 = extract<39:32>(v2403)
  t142 = extract<31:24>(v2403)
  t143 = extract<23:16>(v2403)
  t144 = extract<15:8>(v2403)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v4070)
  t160 = extract<55:48>(v4070)
  t161 = extract<47:40>(v4070)
  t162 = extract<39:32>(v4070)
  t163 = extract<31:24>(v4070)
  t164 = extract<23:16>(v4070)
  t165 = extract<15:8>(v4070)
  t166 = extract<63:56>(v4083)
  t167 = extract<55:48>(v4083)
  t168 = extract<47:40>(v4083)
  t169 = extract<39:32>(v4083)
  t170 = extract<31:24>(v4083)
  t171 = extract<23:16>(v4083)
  t172 = extract<15:8>(v4083)
  t173 = extract<31:0>(v2054)
  t174 = extract<63:56>(v4097)
  t175 = extract<55:48>(v4097)
  t176 = extract<47:40>(v4097)
  t177 = extract<39:32>(v4097)
  t178 = extract<63:56>(v4110)
  t179 = extract<55:48>(v4110)
  t180 = extract<47:40>(v4110)
  t181 = extract<39:32>(v4110)
  t182 = extract<31:24>(v4110)
  t183 = extract<23:16>(v4110)
  t184 = extract<15:8>(v4110)
  t185 = extract<63:56>(v4123)
  t186 = extract<55:48>(v4123)
  t187 = extract<47:40>(v4123)
  t188 = extract<39:32>(v4123)
  t189 = extract<31:24>(v4123)
  t190 = extract<23:16>(v4123)
  t191 = extract<15:8>(v4123)
  t192 = extract<63:56>(v4136)
  t193 = extract<55:48>(v4136)
  t194 = extract<47:40>(v4136)
  t195 = extract<39:32>(v4136)
  t196 = extract<31:24>(v4136)
  t197 = extract<23:16>(v4136)
  t198 = extract<15:8>(v4136)
  t199 = extract<63:56>(v4149)
  t200 = extract<55:48>(v4149)
  t201 = extract<47:40>(v4149)
  t202 = extract<39:32>(v4149)
  t203 = extract<31:24>(v4149)
  t204 = extract<23:16>(v4149)
  t205 = extract<15:8>(v4149)
  t206 = extract<63:56>(v6446)
  t207 = extract<55:48>(v6446)
  t208 = extract<47:40>(v6446)
  t209 = extract<39:32>(v6446)
  t210 = extract<31:24>(v6446)
  t211 = extract<23:16>(v6446)
  t212 = extract<15:8>(v6446)
  t213 = extract<31:0>(v6469)
  t214 = extract<31:24>(v6469)
  t215 = extract<23:16>(v6469)
  t216 = extract<15:8>(v6469)
  t217 = (v6479 & 0x1fffffff)
  t218 = extract<31:0>(v6531)
  t219 = -(v6512)
  t220 = (v6556 + extract<31:0>(v6582))
  t221 = (v6601 & 0x1fffffff)
  t222 = (v6601 - v6559)
  t223 = (v6620 - extract<31:0>(v6599))
  t224 = (0x1fffffff & v6629)
  t225 = -(v6612)
  t226 = (extract<31:0>(v6531) + extract<31:0>(v6582))
  t227 = (v6697 & 0x1fffffff)
  t228 = (v6638 - v6612)
  t229 = (v6559 + extract<31:0>(v6599))
  t230 = -(v6739)
  t231 = (v6748 & 0x1fffffff)
  t232 = ((extract<7:0>(v6662) + (((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6711 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))) - ((((((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0) & ((v6762 == 1) ? 0x1 : 0x0)) | (((~(v6731) & ~(v6735)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6662)))
  t233 = zext<?>(v6821)
  t234 = (v6841 & 0x3ffffff)
  t235 = (v6479 & 0x3ffffff)
  t236 = extract<31:0>(v6871)
  t237 = (v6878 & 0x3ffffff)
  t238 = -(v6854)
  t239 = (v6898 & 0x3ffffff)
  t240 = -(extract<31:0>(v6943))
  t241 = (0x3ffffff & v6971)
  t242 = extract<31:0>(v7002)
  t243 = (v6980 - v6955)
  t244 = (v6901 + extract<31:0>(v6943))
  t245 = -(v7098)
  t246 = (v7107 & 0x3ffffff)
  t247 = (extract<31:0>(v7130) & extract<31:0>(v6943))
  t248 = (v7132 | extract<31:0>(v7096))
  t249 = (v7140 + v7018)
  t250 = (v7157 - v7148)
  t251 = extract<63:56>(v7468)
  t252 = extract<55:48>(v7468)
  t253 = extract<47:40>(v7468)
  t254 = extract<39:32>(v7468)
  t255 = extract<31:24>(v7468)
  t256 = extract<23:16>(v7468)
  t257 = extract<15:8>(v7468)
  t258 = extract<63:56>(v7274)
  t259 = extract<55:48>(v7274)
  t260 = extract<47:40>(v7274)
  t261 = extract<39:32>(v7274)
  t262 = extract<31:24>(v7274)
  t263 = extract<23:16>(v7274)
  t264 = extract<15:8>(v7274)
  t265 = extract<63:56>(v7532)
  t266 = extract<55:48>(v7532)
  t267 = extract<47:40>(v7532)
  t268 = extract<39:32>(v7532)
  t269 = extract<31:24>(v7532)
  t270 = extract<23:16>(v7532)
  t271 = extract<15:8>(v7532)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141244926: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141888bf0: mov rbp, rsp
    rbp = v2770;

    // 0x141888bfa: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141888c02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141888c47: imul rdi, rsi
    rdi = v2843;

    // 0x141888c4b: mov r15, rsi
    r15 = v2822;

    // 0x141888c80: mov rax, rcx
    rax = v2892;

    // 0x141888c93: imul r8, rsi
    r8 = v2914;

    // 0x141888c97: mov r14, rsi
    r14 = v2888;

    // 0x141888cad: mov r11, rsi
    r11 = v2945;

    // 0x141888cb0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141888cbf: mov rsi, rax
    rsi = v2949;

    // 0x141888cfc: add r13, rdx
    r13 = v3042;

    // 0x141888d2d: imul r8, r15
    r8 = v3101;

    // 0x141888d5f: imul rdi, r14
    rdi = v3125;

    // 0x141888d7d: add r9, rdx
    r9 = v3211;

    // 0x141888dae: imul rsi, r15
    rsi = v3266;

    // 0x141888dc9: mov rdi, rsi
    rdi = v3289;

    // 0x141888e13: imul rax, r14
    rax = v3380;

    // 0x141888e32: add rdi, rcx
    rdi = v3410;

    // 0x141888e6b: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141888e78: mov rdi, r12
    rdi = v3510;

    // 0x141888e7e: mov rax, r12
    rax = v3510;

    // 0x141888e97: imul r14, r15
    r14 = v3502;

    // 0x141888ea2: mov r10, rsi
    r10 = v3569;

    // 0x141888eb0: add r10, r11
    r10 = v3582;

    // 0x141888eba: mov rdx, rcx
    rdx = v3594;

    // 0x141888ec1: add rdx, r10
    rdx = v3586;

    // 0x141888f1f: add rax, rdi
    rax = v3710;

    // 0x141888f26: add rcx, rax
    rcx = v3718;

    // 0x141888f38: add rdi, rsi
    rdi = v3741;

    // 0x141888f3b: add rdi, rcx
    rdi = v3733;

    // 0x141888f3e: mov rax, rdx
    rax = v3663;

    // 0x141888f5a: mov r10, rsi
    r10 = v3820;

    // 0x141888fc4: mov r12, qword ptr [rbp - 0x18]
    r12 = v2794;

    // 0x141888fd1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x141888fd8: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141888fdf: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x141888fe7: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141888fef: mov edx, dword ptr [rcx + 0x50]
    rdx = t1;

    // 0x141888ff9: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141889007: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141889012: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x141889020: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x141889038: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3054;

    // 0x141889064: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x14188908e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4248;

    // 0x1418890b8: add rdx, rdi
    rdx = v4305;

    // 0x1418890c5: mov rsi, r15
    rsi = v4166;

    // 0x1418890c8: xor rsi, rax
    rsi = v4325;

    // 0x1418890cf: mov rcx, rsi
    rcx = v4336;

    // 0x1418890d6: mov r13, rsi
    r13 = v4336;

    // 0x1418890ed: mov r8, r15
    r8 = v4166;

    // 0x1418890f0: xor r8, rdi
    r8 = v4372;

    // 0x1418890f7: mov rcx, r8
    rcx = v4383;

    // 0x1418890fe: mov rsi, r8
    rsi = v4383;

    // 0x141889120: mov r8, r15
    r8 = v4166;

    // 0x141889123: xor r8, rdi
    r8 = v4434;

    // 0x14188912a: mov rcx, r8
    rcx = v4445;

    // 0x141889131: mov r9, r8
    r9 = v4445;

    // 0x141889169: mov r8, r15
    r8 = v4166;

    // 0x14188916c: xor r8, rsi
    r8 = v4511;

    // 0x141889173: mov rcx, r8
    rcx = v4522;

    // 0x14188917a: mov r9, r8
    r9 = v4522;

    // 0x1418891ae: mov r8, r15
    r8 = v4166;

    // 0x1418891b1: xor r8, rdi
    r8 = v4594;

    // 0x1418891b8: mov rcx, r8
    rcx = v4605;

    // 0x1418891bf: mov r9, r8
    r9 = v4605;

    // 0x1418891ec: mov rax, qword ptr [rbp - 0x40]
    rax = v3219;

    // 0x1418891f8: mov r10, rdi
    r10 = v4675;

    // 0x141889205: mov r9, rax
    r9 = v4673;

    // 0x141889208: xor r9, rdi
    r9 = v4679;

    // 0x14188920f: mov rcx, r9
    rcx = v4690;

    // 0x141889216: mov r8, r9
    r8 = v4690;

    // 0x14188921d: shr r8, cl
    r8 = v4705;

    // 0x141889223: mov rbx, r10
    rbx = v4719;

    // 0x14188923b: mov rdi, rax
    rdi = v4673;

    // 0x14188923e: xor rdi, rsi
    rdi = v4750;

    // 0x141889245: mov rcx, rdi
    rcx = v4761;

    // 0x14188924c: mov r9, rdi
    r9 = v4761;

    // 0x14188926a: mov rdi, rax
    rdi = v4673;

    // 0x14188926d: xor rdi, rsi
    rdi = v4808;

    // 0x141889274: mov rcx, rdi
    rcx = v4819;

    // 0x14188927b: mov r10, rdi
    r10 = v4819;

    // 0x1418892ad: mov r14, r12
    r14 = v4039;

    // 0x1418892b3: mov r10, qword ptr [rbp - 0x20]
    r10 = v2855;

    // 0x1418892c8: sub r13, r11
    r13 = v4912;

    // 0x1418892cb: imul r13, rdi
    r13 = v4914;

    // 0x1418892d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3550;

    // 0x1418892fc: mov rdi, rax
    rdi = v4673;

    // 0x1418892ff: xor rdi, rsi
    rdi = v4952;

    // 0x141889306: mov rcx, rdi
    rcx = v4974;

    // 0x14188930d: mov r8, rdi
    r8 = v4974;

    // 0x141889314: shr r8, cl
    r8 = v4989;

    // 0x141889321: mov r12, qword ptr [rbp - 0x38]
    r12 = v3433;

    // 0x141889330: mov rsi, r10
    rsi = v4892;

    // 0x141889354: mov r8, rdx
    r8 = v5061;

    // 0x141889365: xor rax, rdx
    rax = v5081;

    // 0x14188936c: mov rcx, rax
    rcx = v5090;

    // 0x141889373: mov rdi, rax
    rdi = v5090;

    // 0x141889387: add r13, r11
    r13 = v4922;

    // 0x14188939e: add rdx, r13
    rdx = v5137;

    // 0x1418893ab: mov r8, qword ptr [rbp - 0x88]
    r8 = v3510;

    // 0x1418893b2: mov rdi, r8
    rdi = v5177;

    // 0x1418893b5: xor rdi, rsi
    rdi = v5175;

    // 0x1418893bc: mov rcx, rdi
    rcx = v5188;

    // 0x1418893c3: mov rax, rdi
    rax = v5188;

    // 0x1418893d7: mov r10, r8
    r10 = v5177;

    // 0x1418893da: mov r11, r8
    r11 = v5177;

    // 0x1418893dd: xor r10, r9
    r10 = v5217;

    // 0x1418893e4: mov rcx, r10
    rcx = v5230;

    // 0x1418893eb: mov r8, r10
    r8 = v5230;

    // 0x14188941d: mov rsi, r11
    rsi = v5221;

    // 0x141889420: xor rsi, rax
    rsi = v5297;

    // 0x141889427: mov rcx, rsi
    rcx = v5308;

    // 0x14188942e: mov r9, rsi
    r9 = v5308;

    // 0x141889452: mov r10, qword ptr [rbp - 0x10]
    r10 = v2926;

    // 0x14188946d: imul rsi, rax
    rsi = v5377;

    // 0x141889488: mov rdi, r11
    rdi = v5221;

    // 0x14188948b: xor rdi, rax
    rdi = v5422;

    // 0x141889492: mov rcx, rdi
    rcx = v5433;

    // 0x141889499: mov r9, rdi
    r9 = v5433;

    // 0x1418894c9: mov r10, rax
    r10 = v5514;

    // 0x1418894d6: mov r9, r11
    r9 = v5221;

    // 0x1418894d9: xor r9, rdi
    r9 = v5518;

    // 0x1418894e0: mov rcx, r9
    rcx = v5529;

    // 0x1418894e7: mov rax, r9
    rax = v5529;

    // 0x1418894f7: mov r11, r10
    r11 = v5560;

    // 0x141889518: mov r10, r15
    r10 = v4166;

    // 0x14188951b: xor r10, rdi
    r10 = v5614;

    // 0x141889522: mov rcx, r10
    rcx = v5625;

    // 0x141889529: mov r8, r10
    r8 = v5625;

    // 0x141889551: mov rdi, r15
    rdi = v4166;

    // 0x141889554: xor rdi, rax
    rdi = v5675;

    // 0x14188955b: mov rcx, rdi
    rcx = v5686;

    // 0x141889562: mov r13, rdi
    r13 = v5686;

    // 0x14188958d: mov r8, r15
    r8 = v4166;

    // 0x141889590: xor r8, rax
    r8 = v5742;

    // 0x141889597: mov rcx, r8
    rcx = v5753;

    // 0x14188959e: mov r10, r8
    r10 = v5753;

    // 0x1418895c3: mov r12, qword ptr [rbp - 0x30]
    r12 = v2947;

    // 0x1418895ca: mov r11, qword ptr [rbp - 0x18]
    r11 = v2794;

    // 0x1418895d1: lea r10, [rsi + r9]
    r10 = v5398;

    // 0x141889601: mov r8, r15
    r8 = v4166;

    // 0x141889604: xor r8, rdi
    r8 = v5872;

    // 0x14188960b: mov rcx, r8
    rcx = v5883;

    // 0x141889612: mov r14, r8
    r14 = v5883;

    // 0x14188963c: mov r12, rdi
    r12 = v5954;

    // 0x141889649: mov r8, r15
    r8 = v4166;

    // 0x14188964c: xor r8, rdi
    r8 = v5958;

    // 0x141889653: mov rcx, r8
    rcx = v5969;

    // 0x14188965a: mov r14, r8
    r14 = v5969;

    // 0x14188967a: sub r14, r9
    r14 = v6033;

    // 0x14188967d: sub r14, rax
    r14 = v6041;

    // 0x141889691: add r10, rax
    r10 = v6067;

    // 0x1418896a1: mov rdi, rax
    rdi = v6085;

    // 0x1418896b5: mov rsi, r15
    rsi = v4166;

    // 0x1418896c7: mov rax, r15
    rax = v4166;

    // 0x1418896d0: add rdi, rdx
    rdi = v6093;

    // 0x1418896d7: sub rax, rsi
    rax = v6159;

    // 0x1418896da: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5061;

    // 0x1418896de: or rcx, qword ptr [rbp - 0x40]
    rcx = v4894;

    // 0x1418896ed: add rax, rsi
    rax = v6129;

    // 0x1418896f0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3820;

    // 0x1418896f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3663;

    // 0x1418896fc: sub rdx, rax
    rdx = v6234;

    // 0x1418896ff: add rdx, rcx
    rdx = v6227;

    // 0x141889702: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5385;

    // 0x14188970a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4070;

    // 0x14188970e: sub rsi, rax
    rsi = v6258;

    // 0x141889711: sub rsi, rdx
    rsi = v6260;

    // 0x141889714: mov rcx, r15
    rcx = v4166;

    // 0x141889717: sub rcx, rax
    rcx = v6276;

    // 0x14188971a: sub rcx, rdx
    rcx = v6278;

    // 0x14188971d: add rdx, rax
    rdx = v6217;

    // 0x141889720: mov rax, rsi
    rax = v6268;

    // 0x141889723: mov r11, qword ptr [rbp - 0x28]
    r11 = v5560;

    // 0x14188972b: sub rcx, rax
    rcx = v6286;

    // 0x14188972e: add rdx, rax
    rdx = v6306;

    // 0x141889731: or r12, qword ptr [rbp - 0x10]
    r12 = v5846;

    // 0x14188973d: add rdx, rcx
    rdx = v6333;

    // 0x141889744: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4083;

    // 0x141889748: mov rax, rdx
    rax = v6367;

    // 0x14188974b: and rdx, 0xffffffffffffff00
    rdx = t2;

    // 0x141889752: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4123;

    // 0x141889756: sub rdx, rcx
    rdx = t3;

    // 0x141889759: add rdx, qword ptr [rbp - 0xb0]
    rdx = v6380;

    // 0x141889760: sub rax, rcx
    rax = t4;

    // 0x141889763: or r11, rdi
    r11 = v6252;

    // 0x14188976a: imul rax, r11
    rax = v6396;

    // 0x14188976e: add rcx, rax
    rcx = t5;

    // 0x141889771: sub rdx, rax
    rdx = t6;

    // 0x141889778: add rdx, rcx
    rdx = v6426;

    // 0x14188977f: mov r10, r15
    r10 = v4166;

    // 0x141889785: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4136;

    // 0x14188978c: or eax, r11d
    rax = t7;

    // 0x14188978f: lea edi, [r15 + r11]
    rdi = t8;

    // 0x141889796: mov r15d, edi
    r15 = t8;

    // 0x1418897a8: mov edx, edi
    rdx = t8;

    // 0x1418897aa: and edx, r14d
    rdx = t9;

    // 0x1418897b3: mov rax, r11
    rax = v6469;

    // 0x1418897b6: shr rax, 0x1d
    rax = t10;

    // 0x1418897ba: mov rbx, r10
    rbx = v6465;

    // 0x1418897c7: lea esi, [rbx + rax]
    rsi = t11;

    // 0x1418897ca: or ebx, eax
    rbx = t12;

    // 0x1418897d1: seta r12b
    r12 = t13;

    // 0x1418897db: seta r13b
    r13 = t14;

    // 0x1418897df: add esi, r12d
    rsi = t15;

    // 0x1418897e2: mov ecx, esi
    rcx = t15;

    // 0x1418897e4: and ecx, r14d
    rcx = t16;

    // 0x1418897e7: sub esi, ebx
    rsi = t17;

    // 0x1418897e9: sub esi, r13d
    rsi = t18;

    // 0x1418897ec: and r14d, esi
    r14 = t19;

    // 0x1418897ef: shl rsi, 0x1d
    rsi = t20;

    // 0x1418897f3: or r8, rsi
    r8 = v6646;

    // 0x1418897f6: mov rdx, r11
    rdx = v6469;

    // 0x1418897f9: shr rdx, 0x3a
    rdx = t21;

    // 0x1418897fd: mov rdi, r10
    rdi = v6465;

    // 0x141889806: or sil, dl
    rsi = t22;

    // 0x14188980c: seta r9b
    r9 = t23;

    // 0x141889810: add eax, r12d
    rax = t24;

    // 0x141889818: sete al
    rax = t25;

    // 0x14188981b: and r12b, al
    r12 = t26;

    // 0x14188981e: or r12b, r9b
    r12 = t27;

    // 0x141889824: seta al
    rax = t28;

    // 0x141889827: add ebx, r13d
    rbx = t29;

    // 0x14188982a: neg ebx
    rbx = t30;

    // 0x141889832: sete cl
    rcx = t31;

    // 0x141889835: add dil, dl
    rdi = t22;

    // 0x141889838: add dil, r12b
    rdi = t32;

    // 0x14188983b: and r13b, cl
    r13 = t33;

    // 0x14188983e: or r13b, al
    r13 = t34;

    // 0x141889841: add r13b, sil
    r13 = t35;

    // 0x141889844: sub dil, r13b
    rdi = t36;

    // 0x141889851: and r13, r8
    r13 = t37;

    // 0x141889854: movzx eax, dil
    rax = t38;

    // 0x141889858: shl rax, 0x3a
    rax = t39;

    // 0x14188985c: or r13, rax
    r13 = t40;

    // 0x141889865: mov edx, r11d
    rdx = t41;

    // 0x141889868: and edx, r14d
    rdx = t42;

    // 0x14188986b: mov ebx, dword ptr [rbp - 0x60]
    rbx = t8;

    // 0x14188986e: and ebx, r14d
    rbx = t43;

    // 0x141889874: mov rax, r11
    rax = v6469;

    // 0x141889877: shr rax, 0x1a
    rax = t44;

    // 0x14188987b: mov r12d, eax
    r12 = t45;

    // 0x14188987e: and r12d, r14d
    r12 = t46;

    // 0x141889881: mov rcx, r10
    rcx = v6465;

    // 0x141889888: lea esi, [rcx + rax]
    rsi = t47;

    // 0x14188988b: or eax, ecx
    rax = t48;

    // 0x141889891: mov edx, ebx
    rdx = t43;

    // 0x14188989c: seta bl
    rbx = t49;

    // 0x14188989f: add esi, edi
    rsi = t47;

    // 0x1418898a1: mov edx, esi
    rdx = t47;

    // 0x1418898a3: and edx, r14d
    rdx = t50;

    // 0x1418898a8: sub esi, ebx
    rsi = t51;

    // 0x1418898aa: and r14d, esi
    r14 = t52;

    // 0x1418898ad: shl rsi, 0x1a
    rsi = t53;

    // 0x1418898b1: or r15, rsi
    r15 = v6988;

    // 0x1418898b4: shr r11, 0x34
    r11 = t54;

    // 0x1418898bf: or r9d, r11d
    r9 = t55;

    // 0x1418898e4: seta cl
    rcx = t56;

    // 0x1418898e7: add eax, ebx
    rax = t57;

    // 0x1418898e9: neg eax
    rax = t58;

    // 0x1418898f2: sete dl
    rdx = t59;

    // 0x1418898f5: and edx, ebx
    rdx = t60;

    // 0x1418898f7: or edx, ecx
    rdx = t61;

    // 0x1418898f9: add edx, r9d
    rdx = t62;

    // 0x1418898fc: add r10d, r11d
    r10 = t63;

    // 0x1418898ff: add r10d, esi
    r10 = t63;

    // 0x141889902: sub r10d, edx
    r10 = t64;

    // 0x14188990f: and r15, rax
    r15 = t65;

    // 0x141889912: shl r10, 0x34
    r10 = t66;

    // 0x141889916: or r15, r10
    r15 = t67;

    // 0x141889919: sub r15, r13
    r15 = t68;

    // 0x14188991c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6195;

    // 0x141889923: imul r15, rdx
    r15 = v7206;

    // 0x141889927: add r15, r13
    r15 = t69;

    // 0x14188992a: mov rax, qword ptr [rbp - 0xd8]
    rax = v4110;

    // 0x141889931: sub rax, r15
    rax = t70;

    // 0x141889934: imul rax, qword ptr [rbp - 0x50]
    rax = v7230;

    // 0x141889939: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4097;

    // 0x141889940: sub r8, r15
    r8 = t71;

    // 0x141889943: add r15, rax
    r15 = t72;

    // 0x141889946: sub r8, rax
    r8 = t73;

    // 0x141889949: mov r9, qword ptr [rbp - 0x58]
    r9 = v6326;

    // 0x141889951: add r8, r15
    r8 = v7252;

    // 0x14188995e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3510;

    // 0x14188997b: mov rsi, rdx
    rsi = v7290;

    // 0x14188997e: add rcx, rax
    rcx = v7286;

    // 0x141889999: mov rsi, rdi
    rsi = v7284;

    // 0x1418899a0: add rsi, qword ptr [rbp - 0x70]
    rsi = v4202;

    // 0x1418899ab: add rsi, rdx
    rsi = v7324;

    // 0x1418899ae: add rax, rdx
    rax = v7312;

    // 0x1418899b1: mov r10, qword ptr [rbp - 0x20]
    r10 = v5385;

    // 0x1418899b5: imul rsi, r10
    rsi = v7343;

    // 0x1418899b9: add rcx, rsi
    rcx = v7361;

    // 0x1418899bf: mov rdx, r9
    rdx = v7268;

    // 0x1418899c2: mov r14, r9
    r14 = v7268;

    // 0x1418899c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v5560;

    // 0x1418899c9: or rdx, r9
    rdx = v7385;

    // 0x1418899d0: add rax, rcx
    rax = v7365;

    // 0x1418899d8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4149;

    // 0x1418899df: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4673;

    // 0x1418899e6: sub rsi, rdx
    rsi = t74;

    // 0x1418899ee: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5496;

    // 0x1418899fc: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x141889a03: mov r11, qword ptr [rbp - 0x18]
    r11 = v6166;

    // 0x141889a0b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6348;

    // 0x141889a14: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6446;

    // 0x141889a37: or rax, r14
    rax = v7383;

    // 0x141889a3e: add rax, rdx
    rax = v7410;

    // 0x141889a53: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4719;

    // 0x141889a73: add rcx, rdx
    rcx = v7565;

    // 0x141889a76: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7567;

    // 0x141889a90: sub rdx, rsi
    rdx = v7579;

    // 0x141889aa0: imul rdi, r10
    rdi = v7611;

    // 0x141889ab8: sub rdx, r8
    rdx = v7623;

    // 0x141889acd: sub rdx, r9
    rdx = v7645;

    // 0x141889ae2: add rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141889aec: add rax, rsi
    rax = v7697;

    // 0x141889af2: add rax, r8
    rax = v7713;

    // 0x141889af5: add rax, r9
    rax = v7721;

    // 0x141889af8: add rax, r10
    rax = v7729;

    // 0x141889b12: pop rbp
    rbp = v2057;

    // 0x1403a55cd: mov rsp, r12
    rsp = v7440;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7455;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7468;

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
    r9 = v7274;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7398;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7532;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a55dd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee77 = t82;
    *(uint8_t*)0x7fff001fee76 = t83;
    *(uint8_t*)0x7fff001fee75 = t84;
    *(uint8_t*)0x7fff001fee74 = t85;
    *(uint8_t*)0x7fff001fee73 = t86;
    *(uint8_t*)0x7fff001fee72 = t87;
    *(uint8_t*)0x7fff001fee71 = t88;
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
    *(uint8_t*)0x7fff001fee97 = t89;
    *(uint8_t*)0x7fff001fee96 = t90;
    *(uint8_t*)0x7fff001fee95 = t91;
    *(uint8_t*)0x7fff001fee94 = t92;
    *(uint8_t*)0x7fff001fee93 = t93;
    *(uint8_t*)0x7fff001fee92 = t94;
    *(uint8_t*)0x7fff001fee91 = t95;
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
    *(uint8_t*)0x7fff001feecf = t96;
    *(uint8_t*)0x7fff001feece = t97;
    *(uint8_t*)0x7fff001feecd = t98;
    *(uint8_t*)0x7fff001feecc = t99;
    *(uint8_t*)0x7fff001feecb = t100;
    *(uint8_t*)0x7fff001feeca = t101;
    *(uint8_t*)0x7fff001feec9 = t102;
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
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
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
    *(uint8_t*)0x7fff001fef2f = t110;
    *(uint8_t*)0x7fff001fef2e = t111;
    *(uint8_t*)0x7fff001fef2d = t112;
    *(uint8_t*)0x7fff001fef2c = t113;
    *(uint8_t*)0x7fff001fef2b = t114;
    *(uint8_t*)0x7fff001fef2a = t115;
    *(uint8_t*)0x7fff001fef29 = t116;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t117;
    *(uint8_t*)0x7fff001fef3e = t118;
    *(uint8_t*)0x7fff001fef3d = t119;
    *(uint8_t*)0x7fff001fef3c = t120;
    *(uint8_t*)0x7fff001fef3b = t121;
    *(uint8_t*)0x7fff001fef3a = t122;
    *(uint8_t*)0x7fff001fef39 = t123;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t124;
    *(uint8_t*)0x7fff001fef46 = t125;
    *(uint8_t*)0x7fff001fef45 = t126;
    *(uint8_t*)0x7fff001fef44 = t127;
    *(uint8_t*)0x7fff001fef43 = t128;
    *(uint8_t*)0x7fff001fef42 = t129;
    *(uint8_t*)0x7fff001fef41 = t130;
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
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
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
    *(uint8_t*)0x7fff001fef97 = t138;
    *(uint8_t*)0x7fff001fef96 = t139;
    *(uint8_t*)0x7fff001fef95 = t140;
    *(uint8_t*)0x7fff001fef94 = t141;
    *(uint8_t*)0x7fff001fef93 = t142;
    *(uint8_t*)0x7fff001fef92 = t143;
    *(uint8_t*)0x7fff001fef91 = t144;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t145;
    *(uint8_t*)0x7fff001fef9e = t146;
    *(uint8_t*)0x7fff001fef9d = t147;
    *(uint8_t*)0x7fff001fef9c = t148;
    *(uint8_t*)0x7fff001fef9b = t149;
    *(uint8_t*)0x7fff001fef9a = t150;
    *(uint8_t*)0x7fff001fef99 = t151;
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
    *(uint8_t*)0x7fff001fefb7 = t152;
    *(uint8_t*)0x7fff001fefb6 = t153;
    *(uint8_t*)0x7fff001fefb5 = t154;
    *(uint8_t*)0x7fff001fefb4 = t155;
    *(uint8_t*)0x7fff001fefb3 = t156;
    *(uint8_t*)0x7fff001fefb2 = t157;
    *(uint8_t*)0x7fff001fefb1 = t158;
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

    // 0x1403da9d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141244937: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141244948: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xee;
    *(uint8_t*)0x7fff001fefde = 0x11;
    *(uint8_t*)0x7fff001fefdd = 0x2b;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint8_t*)0x7fff001fefdb = 0xbb;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0x1f;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141888bef: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141888c23: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa82493c2a4a9282c;

    // 0x141888c58: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4ace0ffa6bfac187;

    // 0x141888c5b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141888c6b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4ace0ffa6bfac188;

    // 0x141888ca6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xffe4559e848e7cd8;

    // 0x141888cb8: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141888cee: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141888cff: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3054;

    // 0x141888d5b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x141888d80: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3219;

    // 0x141888db2: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2855;

    // 0x141888e2a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2947;

    // 0x141888e35: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3433;

    // 0x141888e43: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141888e4a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3465;

    // 0x141888e81: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3510;

    // 0x141888e93: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3550;

    // 0x141888f0a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888f47: cmp r11, r10
    *(bytes<0>*)<sym> = v3582;

    // 0x141888f4e: cmp rdx, r10
    *(bytes<0>*)<sym> = v3663;

    // 0x141888f51: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3663;

    // 0x141888f78: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x22816fbd;

    // 0x141888f92: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3820;

    // 0x141888fad: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888fb9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888fcf: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x10447195;

    // 0x141888fdb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0xb;
    *(uint8_t*)0x7fff001feded = 0xe;
    *(uint8_t*)0x7fff001fedec = 0xaf;
    *(uint8_t*)0x7fff001fedeb = 0xcd;
    *(uint8_t*)0x7fff001fedea = 0x14;
    *(uint8_t*)0x7fff001fede9 = 0x70;
    *(uint64_t*)0x7fff001fede8 = v4057;

    // 0x141888fe3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t159;
    *(uint8_t*)0x7fff001fede6 = t160;
    *(uint8_t*)0x7fff001fede5 = t161;
    *(uint8_t*)0x7fff001fede4 = t162;
    *(uint8_t*)0x7fff001fede3 = t163;
    *(uint8_t*)0x7fff001fede2 = t164;
    *(uint8_t*)0x7fff001fede1 = t165;
    *(uint64_t*)0x7fff001fede0 = v4070;

    // 0x141888feb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t166;
    *(uint8_t*)0x7fff001fedbe = t167;
    *(uint8_t*)0x7fff001fedbd = t168;
    *(uint8_t*)0x7fff001fedbc = t169;
    *(uint8_t*)0x7fff001fedbb = t170;
    *(uint8_t*)0x7fff001fedba = t171;
    *(uint8_t*)0x7fff001fedb9 = t172;
    *(uint64_t*)0x7fff001fedb8 = v4083;

    // 0x141888fef: mov edx, dword ptr [rcx + 0x50]
    *(bytes<0>*)<sym> = t173;

    // 0x141888ff2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t174;
    *(uint8_t*)0x7fff001fed56 = t175;
    *(uint8_t*)0x7fff001fed55 = t176;
    *(uint8_t*)0x7fff001fed54 = t177;
    *(uint8_t*)0x7fff001fed53 = t93;
    *(uint8_t*)0x7fff001fed52 = t94;
    *(uint8_t*)0x7fff001fed51 = t95;
    *(uint64_t*)0x7fff001fed50 = v4097;

    // 0x141889000: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t178;
    *(uint8_t*)0x7fff001fed5e = t179;
    *(uint8_t*)0x7fff001fed5d = t180;
    *(uint8_t*)0x7fff001fed5c = t181;
    *(uint8_t*)0x7fff001fed5b = t182;
    *(uint8_t*)0x7fff001fed5a = t183;
    *(uint8_t*)0x7fff001fed59 = t184;
    *(uint64_t*)0x7fff001fed58 = v4110;

    // 0x14188900e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t185;
    *(uint8_t*)0x7fff001fedd6 = t186;
    *(uint8_t*)0x7fff001fedd5 = t187;
    *(uint8_t*)0x7fff001fedd4 = t188;
    *(uint8_t*)0x7fff001fedd3 = t189;
    *(uint8_t*)0x7fff001fedd2 = t190;
    *(uint8_t*)0x7fff001fedd1 = t191;
    *(uint64_t*)0x7fff001fedd0 = v4123;

    // 0x141889019: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t192;
    *(uint8_t*)0x7fff001fed66 = t193;
    *(uint8_t*)0x7fff001fed65 = t194;
    *(uint8_t*)0x7fff001fed64 = t195;
    *(uint8_t*)0x7fff001fed63 = t196;
    *(uint8_t*)0x7fff001fed62 = t197;
    *(uint8_t*)0x7fff001fed61 = t198;
    *(uint64_t*)0x7fff001fed60 = v4136;

    // 0x141889027: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t199;
    *(uint8_t*)0x7fff001fed4e = t200;
    *(uint8_t*)0x7fff001fed4d = t201;
    *(uint8_t*)0x7fff001fed4c = t202;
    *(uint8_t*)0x7fff001fed4b = t203;
    *(uint8_t*)0x7fff001fed4a = t204;
    *(uint8_t*)0x7fff001fed49 = t205;
    *(uint64_t*)0x7fff001fed48 = v4149;

    // 0x14188905c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x54;
    *(uint8_t*)0x7fff001fedc6 = 0x11;
    *(uint8_t*)0x7fff001fedc5 = 0x1c;
    *(uint8_t*)0x7fff001fedc4 = 0x65;
    *(uint8_t*)0x7fff001fedc3 = 0x62;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v4202;

    // 0x1418891df: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92284d800342119;

    // 0x141889226: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4719;

    // 0x1418892ba: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4894;

    // 0x1418892e1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4937;

    // 0x1418892f5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4673;

    // 0x141889325: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v4317;

    // 0x141889343: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1c8e386c879e70ff;

    // 0x141889357: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5061;

    // 0x141889469: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5385;

    // 0x141889474: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5f;
    *(uint8_t*)0x7fff001fed76 = 0xdf;
    *(uint8_t*)0x7fff001fed75 = 0xb7;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xbf;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v5402;

    // 0x1418894bf: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe0;
    *(uint8_t*)0x7fff001fed7e = 0x7;
    *(uint8_t*)0x7fff001fed7d = 0xe8;
    *(uint8_t*)0x7fff001fed7c = 0x9f;
    *(uint8_t*)0x7fff001fed7b = 0x90;
    *(uint8_t*)0x7fff001fed7a = 0x2f;
    *(uint8_t*)0x7fff001fed79 = 0x57;
    *(uint64_t*)0x7fff001fed78 = v5496;

    // 0x1418894fa: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5560;

    // 0x1418895e9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x141889635: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfc6ec3e3fdfcfdd;

    // 0x1418896a8: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6000;

    // 0x1418896d3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x89;
    *(uint8_t*)0x7fff001fee1e = 0x8c;
    *(uint8_t*)0x7fff001fee1d = 0xb7;
    *(uint8_t*)0x7fff001fee1c = 0x9d;
    *(uint8_t*)0x7fff001fee1b = 0x97;
    *(uint8_t*)0x7fff001fee1a = 0xdc;
    *(uint8_t*)0x7fff001fee19 = 0x9e;
    *(uint64_t*)0x7fff001fee18 = v6166;

    // 0x1418896e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6195;

    // 0x141889739: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6326;

    // 0x141889740: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6348;

    // 0x141889766: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6404;

    // 0x14188977b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t206;
    *(uint8_t*)0x7fff001fedbe = t207;
    *(uint8_t*)0x7fff001fedbd = t208;
    *(uint8_t*)0x7fff001fedbc = t209;
    *(uint8_t*)0x7fff001fedbb = t210;
    *(uint8_t*)0x7fff001fedba = t211;
    *(uint8_t*)0x7fff001fedb9 = t212;
    *(uint64_t*)0x7fff001fedb8 = v6446;

    // 0x14188978c: or eax, r11d
    *(bytes<0>*)<sym> = t213;

    // 0x14188978f: lea edi, [r15 + r11]
    *(bytes<0>*)<sym> = t213;

    // 0x141889793: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = t214;
    *(uint8_t*)0x7fff001fedd2 = t215;
    *(uint8_t*)0x7fff001fedd1 = t216;
    *(uint32_t*)0x7fff001fedd0 = v6479;

    // 0x1418897aa: and edx, r14d
    *(bytes<0>*)<sym> = t217;

    // 0x1418897c7: lea esi, [rbx + rax]
    *(bytes<0>*)<sym> = t218;

    // 0x1418897ca: or ebx, eax
    *(bytes<0>*)<sym> = t218;

    // 0x1418897cf: cmp ecx, edx
    *(bytes<0>*)<sym> = t219;

    // 0x1418897d8: cmp r8d, edx
    *(bytes<0>*)<sym> = t219;

    // 0x1418897df: add esi, r12d
    *(bytes<0>*)<sym> = t220;

    // 0x1418897e4: and ecx, r14d
    *(bytes<0>*)<sym> = t221;

    // 0x1418897e7: sub esi, ebx
    *(bytes<0>*)<sym> = t222;

    // 0x1418897e9: sub esi, r13d
    *(bytes<0>*)<sym> = t223;

    // 0x1418897ec: and r14d, esi
    *(bytes<0>*)<sym> = t224;

    // 0x141889809: cmp r9d, ecx
    *(bytes<0>*)<sym> = t225;

    // 0x141889810: add eax, r12d
    *(bytes<0>*)<sym> = t226;

    // 0x141889813: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t227;

    // 0x141889821: cmp r14d, ecx
    *(bytes<0>*)<sym> = t228;

    // 0x141889827: add ebx, r13d
    *(bytes<0>*)<sym> = t229;

    // 0x14188982a: neg ebx
    *(bytes<0>*)<sym> = t230;

    // 0x14188982c: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t231;

    // 0x141889854: movzx eax, dil
    *(bytes<0>*)<sym> = t232;
    *(bytes<0>*)<sym> = t233;

    // 0x141889865: mov edx, r11d
    *(bytes<0>*)<sym> = t213;

    // 0x141889868: and edx, r14d
    *(bytes<0>*)<sym> = t234;

    // 0x14188986e: and ebx, r14d
    *(bytes<0>*)<sym> = t235;

    // 0x14188987b: mov r12d, eax
    *(bytes<0>*)<sym> = t236;

    // 0x14188987e: and r12d, r14d
    *(bytes<0>*)<sym> = t237;

    // 0x141889888: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t236;

    // 0x14188988b: or eax, ecx
    *(bytes<0>*)<sym> = t236;

    // 0x14188988f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141889899: cmp r15d, edx
    *(bytes<0>*)<sym> = t238;

    // 0x1418898a3: and edx, r14d
    *(bytes<0>*)<sym> = t239;

    // 0x1418898a8: sub esi, ebx
    *(bytes<0>*)<sym> = t240;

    // 0x1418898aa: and r14d, esi
    *(bytes<0>*)<sym> = t241;

    // 0x1418898bf: or r9d, r11d
    *(bytes<0>*)<sym> = t242;

    // 0x1418898c5: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418898d0: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418898e1: cmp r14d, edx
    *(bytes<0>*)<sym> = t243;

    // 0x1418898e7: add eax, ebx
    *(bytes<0>*)<sym> = t244;

    // 0x1418898e9: neg eax
    *(bytes<0>*)<sym> = t245;

    // 0x1418898ed: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t246;

    // 0x1418898f5: and edx, ebx
    *(bytes<0>*)<sym> = t247;

    // 0x1418898f7: or edx, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x1418898f9: add edx, r9d
    *(bytes<0>*)<sym> = t249;

    // 0x1418898fc: add r10d, r11d
    *(bytes<0>*)<sym> = t242;

    // 0x141889902: sub r10d, edx
    *(bytes<0>*)<sym> = t250;

    // 0x141889a07: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x89;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0x9d;
    *(uint8_t*)0x7fff001fee43 = 0x97;
    *(uint8_t*)0x7fff001fee42 = 0xdc;
    *(uint8_t*)0x7fff001fee41 = 0x9e;
    *(uint64_t*)0x7fff001fee40 = v7442;

    // 0x141889a0f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7455;

    // 0x141889a18: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
    *(uint64_t*)0x7fff001fee70 = v7468;

    // 0x141889a1d: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v7274;

    // 0x141889a25: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x54;
    *(uint8_t*)0x7fff001fef36 = 0x11;
    *(uint8_t*)0x7fff001fef35 = 0x1c;
    *(uint8_t*)0x7fff001fef34 = 0x65;
    *(uint8_t*)0x7fff001fef33 = 0x62;
    *(uint8_t*)0x7fff001fef32 = 0x81;
    *(uint8_t*)0x7fff001fef31 = 0x6f;
    *(uint64_t*)0x7fff001fef30 = v7398;

    // 0x141889a41: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
    *(uint64_t*)0x7fff001fefb0 = v7532;

    // 0x1403a55d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1403a55d5;

    // 0x1403a55dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1403a55e1;

    // 0x54111c65628186e3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = 0x44;
```
