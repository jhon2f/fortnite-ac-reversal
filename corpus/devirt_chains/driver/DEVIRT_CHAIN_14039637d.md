# Devirtualized pseudocode — chain driver_14039637d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039637d` |
| seed | `0xd0d2777a5d354c91` |
| insns_emulated | `1395` |
| expected_insns | `1303` |
| halt_reason | `cpu_fault=3 (disasm='rdmsr' va=0x1400809a1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400809a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1267 |
| raw mem_writes | 1247 |
| stmts after lifting | 2514 |
| constant-only writes before fold | 1740 |
| constant-only writes after fold  | 1740 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 961 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x68c972ac
   rcx = 0x5af3a63a
   rdx = 0x646cadbff283cc61
   r12 = 0x600000000400
   r13 = 0x7fff001ff048
   rsp = 0x7fff001fefd0
   rip = 0x1400809a1
```

## CSE common sub-expressions

```
    t1 = (v5903 ^ v5899)
    t2 = (v5905 * v5899)
    t3 = (v5916 >> 0x3c)
    t4 = (v5925 >> 0x20)
    t5 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
    t6 = (v5934 ^ v5912)
    t7 = (v5950 ^ v5948)
    t8 = (v5952 * v5948)
    t9 = (v5963 >> 0x3c)
   t10 = (v5972 >> 0x20)
   t11 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t12 = (v5941 * v5899)
   t13 = (v5981 ^ v5959)
   t14 = (v5992 * v5948)
   t15 = (v5999 ^ v5988)
   t16 = (v6012 ^ v6010)
   t17 = (v6014 * v6010)
   t18 = (v6025 >> 0x3c)
   t19 = (v6034 >> 0x20)
   t20 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t21 = (v6050 ^ v6003)
   t22 = (v6043 ^ v6021)
   t23 = (v6059 * v6010)
   t24 = (v6066 ^ v5988)
   t25 = (v6077 ^ v6070)
   t26 = (v6079 | v6052)
   t27 = (v5901 ^ v6093)
   t28 = (v6095 * v6093)
   t29 = (v6106 >> 0x3c)
   t30 = (v6115 >> 0x20)
   t31 = (v6117 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
   t32 = (v6124 ^ v6102)
   t33 = (v6131 * v6093)
   t34 = (v6138 ^ v5988)
   t35 = (v6149 ^ v6142)
   t36 = (v6151 | v6086)
   t37 = concat(0x0, ((v6197 == 0) ? 0x1 : 0x0))
   t38 = (v7297 - v7228)
   t39 = (v7794 - v7759)
   t40 = (v8160 - v8125)
   t41 = (v8456 - v8458)
   t42 = (v8493 - v8495)
   t43 = (v8519 - v8509)
   t44 = (v8576 + v8526)
   t45 = (v8676 - v8666)
   t46 = (v8730 + v8680)
   t47 = (v8824 - v8666)
   t48 = (v8844 + v8836)
   t49 = (v8811 - v8666)
   t50 = (v8884 + v8876)
   t51 = (v8449 - v9016)
   t52 = extract<63:56>(v2048)
   t53 = extract<55:48>(v2048)
   t54 = extract<47:40>(v2048)
   t55 = extract<39:32>(v2048)
   t56 = extract<31:24>(v2048)
   t57 = extract<23:16>(v2048)
   t58 = extract<15:8>(v2048)
   t59 = extract<63:56>(v2050)
   t60 = extract<55:48>(v2050)
   t61 = extract<47:40>(v2050)
   t62 = extract<39:32>(v2050)
   t63 = extract<31:24>(v2050)
   t64 = extract<23:16>(v2050)
   t65 = extract<15:8>(v2050)
   t66 = extract<63:56>(v2054)
   t67 = extract<55:48>(v2054)
   t68 = extract<47:40>(v2054)
   t69 = extract<39:32>(v2054)
   t70 = extract<31:24>(v2054)
   t71 = extract<23:16>(v2054)
   t72 = extract<15:8>(v2054)
   t73 = extract<63:56>(v2058)
   t74 = extract<55:48>(v2058)
   t75 = extract<47:40>(v2058)
   t76 = extract<39:32>(v2058)
   t77 = extract<31:24>(v2058)
   t78 = extract<23:16>(v2058)
   t79 = extract<15:8>(v2058)
   t80 = extract<63:56>(v2056)
   t81 = extract<55:48>(v2056)
   t82 = extract<47:40>(v2056)
   t83 = extract<39:32>(v2056)
   t84 = extract<31:24>(v2056)
   t85 = extract<23:16>(v2056)
   t86 = extract<15:8>(v2056)
   t87 = extract<63:56>(v2051)
   t88 = extract<55:48>(v2051)
   t89 = extract<47:40>(v2051)
   t90 = extract<39:32>(v2051)
   t91 = extract<31:24>(v2051)
   t92 = extract<23:16>(v2051)
   t93 = extract<15:8>(v2051)
   t94 = extract<63:56>(v2053)
   t95 = extract<55:48>(v2053)
   t96 = extract<47:40>(v2053)
   t97 = extract<39:32>(v2053)
   t98 = extract<31:24>(v2053)
   t99 = extract<23:16>(v2053)
  t100 = extract<15:8>(v2053)
  t101 = extract<63:56>(v2055)
  t102 = extract<55:48>(v2055)
  t103 = extract<47:40>(v2055)
  t104 = extract<39:32>(v2055)
  t105 = extract<31:24>(v2055)
  t106 = extract<23:16>(v2055)
  t107 = extract<15:8>(v2055)
  t108 = extract<63:56>(v2057)
  t109 = extract<55:48>(v2057)
  t110 = extract<47:40>(v2057)
  t111 = extract<39:32>(v2057)
  t112 = extract<31:24>(v2057)
  t113 = extract<23:16>(v2057)
  t114 = extract<15:8>(v2057)
  t115 = extract<63:56>(v2403)
  t116 = extract<55:48>(v2403)
  t117 = extract<47:40>(v2403)
  t118 = extract<39:32>(v2403)
  t119 = extract<31:24>(v2403)
  t120 = extract<23:16>(v2403)
  t121 = extract<15:8>(v2403)
  t122 = extract<63:56>(v2059)
  t123 = extract<55:48>(v2059)
  t124 = extract<47:40>(v2059)
  t125 = extract<39:32>(v2059)
  t126 = extract<31:24>(v2059)
  t127 = extract<23:16>(v2059)
  t128 = extract<15:8>(v2059)
  t129 = extract<63:56>(v2049)
  t130 = extract<55:48>(v2049)
  t131 = extract<47:40>(v2049)
  t132 = extract<39:32>(v2049)
  t133 = extract<31:24>(v2049)
  t134 = extract<23:16>(v2049)
  t135 = extract<15:8>(v2049)
  t136 = extract<63:56>(v2805)
  t137 = extract<55:48>(v2805)
  t138 = extract<47:40>(v2805)
  t139 = extract<39:32>(v2805)
  t140 = extract<31:24>(v2805)
  t141 = extract<23:16>(v2805)
  t142 = extract<15:8>(v2805)
  t143 = extract<63:56>(v2971)
  t144 = extract<55:48>(v2971)
  t145 = extract<47:40>(v2971)
  t146 = extract<39:32>(v2971)
  t147 = extract<31:24>(v2971)
  t148 = extract<23:16>(v2971)
  t149 = extract<15:8>(v2971)
  t150 = extract<63:56>(v3010)
  t151 = extract<55:48>(v3010)
  t152 = extract<47:40>(v3010)
  t153 = extract<39:32>(v3010)
  t154 = extract<31:24>(v3010)
  t155 = extract<23:16>(v3010)
  t156 = extract<15:8>(v3010)
  t157 = extract<63:56>(v3023)
  t158 = extract<55:48>(v3023)
  t159 = extract<47:40>(v3023)
  t160 = extract<39:32>(v3023)
  t161 = extract<31:24>(v3023)
  t162 = extract<23:16>(v3023)
  t163 = extract<15:8>(v3023)
  t164 = extract<63:56>(v3036)
  t165 = extract<55:48>(v3036)
  t166 = extract<47:40>(v3036)
  t167 = extract<39:32>(v3036)
  t168 = extract<31:24>(v3036)
  t169 = extract<23:16>(v3036)
  t170 = extract<15:8>(v3036)
  t171 = extract<63:56>(v3049)
  t172 = extract<55:48>(v3049)
  t173 = extract<47:40>(v3049)
  t174 = extract<39:32>(v3049)
  t175 = extract<31:24>(v3049)
  t176 = extract<23:16>(v3049)
  t177 = extract<15:8>(v3049)
  t178 = extract<63:56>(v3062)
  t179 = extract<55:48>(v3062)
  t180 = extract<47:40>(v3062)
  t181 = extract<39:32>(v3062)
  t182 = extract<31:24>(v3062)
  t183 = extract<23:16>(v3062)
  t184 = extract<15:8>(v3062)
  t185 = extract<63:56>(v3075)
  t186 = extract<55:48>(v3075)
  t187 = extract<47:40>(v3075)
  t188 = extract<39:32>(v3075)
  t189 = extract<31:24>(v3075)
  t190 = extract<23:16>(v3075)
  t191 = extract<15:8>(v3075)
  t192 = extract<63:56>(v8472)
  t193 = extract<55:48>(v8472)
  t194 = extract<47:40>(v8472)
  t195 = extract<39:32>(v8472)
  t196 = extract<31:24>(v8472)
  t197 = extract<23:16>(v8472)
  t198 = extract<15:8>(v8472)
  t199 = extract<63:56>(v8916)
  t200 = extract<55:48>(v8916)
  t201 = extract<47:40>(v8916)
  t202 = extract<39:32>(v8916)
  t203 = extract<31:24>(v8916)
  t204 = extract<23:16>(v8916)
  t205 = extract<15:8>(v8916)
  t206 = extract<63:56>(v9030)
  t207 = extract<55:48>(v9030)
  t208 = extract<47:40>(v9030)
  t209 = extract<39:32>(v9030)
  t210 = extract<31:24>(v9030)
  t211 = extract<23:16>(v9030)
  t212 = extract<15:8>(v9030)
  t213 = extract<63:56>(v9374)
  t214 = extract<55:48>(v9374)
  t215 = extract<47:40>(v9374)
  t216 = extract<39:32>(v9374)
  t217 = extract<31:24>(v9374)
  t218 = extract<23:16>(v9374)
  t219 = extract<15:8>(v9374)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428ccc03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dc89d0: mov rbp, rsp
    rbp = v2770;

    // 0x141dc89da: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141dc89e5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141dc89fa: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141dc8a02: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141dc8a3b: mov rbx, rsi
    rbx = v2875;

    // 0x141dc8a45: mov rax, rdx
    rax = v2879;

    // 0x141dc8a48: mov r11, rdx
    r11 = v2879;

    // 0x141dc8a4e: mov rdx, rax
    rdx = v2885;

    // 0x141dc8a68: add rcx, rsi
    rcx = v2917;

    // 0x141dc8a8f: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141dc8a9e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141dc8aad: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141dc8ab9: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141dc8ac8: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141dc8ad7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141dc8ae6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141dc8af5: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141dc8b01: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141dc8b1e: mov rcx, rax
    rcx = v2885;

    // 0x141dc8b46: mov rdx, rax
    rdx = v2885;

    // 0x141dc8b60: add rcx, rsi
    rcx = v3169;

    // 0x141dc8ba6: mov rsi, r10
    rsi = v2831;

    // 0x141dc8bb0: mov rcx, r10
    rcx = v2831;

    // 0x141dc8bdb: mov r14, rbx
    r14 = v2877;

    // 0x141dc8be3: mov rbx, r11
    rbx = v2883;

    // 0x141dc8bf3: mov r13, r8
    r13 = v2833;

    // 0x141dc8c04: mov rcx, rax
    rcx = v3351;

    // 0x141dc8c07: mov r11, rax
    r11 = v3351;

    // 0x141dc8c11: mov rax, rcx
    rax = v3357;

    // 0x141dc8c21: mov rdi, rdx
    rdi = v3325;

    // 0x141dc8c24: xor rdi, rsi
    rdi = v3386;

    // 0x141dc8c2b: mov rcx, rdi
    rcx = v3397;

    // 0x141dc8c32: mov r8, rdi
    r8 = v3397;

    // 0x141dc8c5e: mov rsi, rdx
    rsi = v3325;

    // 0x141dc8c61: mov r15, rdx
    r15 = v3325;

    // 0x141dc8c64: xor rsi, rax
    rsi = v3458;

    // 0x141dc8c6b: mov rcx, rsi
    rcx = v3471;

    // 0x141dc8c72: mov rdi, rsi
    rdi = v3471;

    // 0x141dc8c83: mov rdx, r8
    rdx = v3454;

    // 0x141dc8ca0: mov rdi, r15
    rdi = v3462;

    // 0x141dc8caa: xor rdi, rax
    rdi = v3529;

    // 0x141dc8cb1: mov rcx, rdi
    rcx = v3551;

    // 0x141dc8cb8: mov r8, rdi
    r8 = v3551;

    // 0x141dc8cdf: or rcx, rsi
    rcx = v3522;

    // 0x141dc8cf6: mov rdi, r15
    rdi = v3462;

    // 0x141dc8cf9: xor rdi, rsi
    rdi = v3645;

    // 0x141dc8d00: mov rcx, rdi
    rcx = v3656;

    // 0x141dc8d07: mov r8, rdi
    r8 = v3656;

    // 0x141dc8d49: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2984;

    // 0x141dc8d50: mov rdx, r11
    rdx = v3355;

    // 0x141dc8d59: mov rcx, r12
    rcx = v3727;

    // 0x141dc8d60: imul rcx, r9
    rcx = v3428;

    // 0x141dc8d64: mov rax, qword ptr [rbp - 0x10]
    rax = v3273;

    // 0x141dc8d83: mov r13, r14
    r13 = v3323;

    // 0x141dc8d8a: mov r8, rbx
    r8 = v3327;

    // 0x141dc8d9a: mov r11, rax
    r11 = v3838;

    // 0x141dc8d9d: xor r11, r9
    r11 = v3840;

    // 0x141dc8da4: mov rcx, r11
    rcx = v3851;

    // 0x141dc8dab: mov rbx, r11
    rbx = v3851;

    // 0x141dc8dc9: mov r14, rbx
    r14 = v3897;

    // 0x141dc8dd6: mov r9, rax
    r9 = v3838;

    // 0x141dc8dd9: xor r9, rsi
    r9 = v3903;

    // 0x141dc8de0: mov rcx, r9
    rcx = v3914;

    // 0x141dc8de7: mov r11, r9
    r11 = v3914;

    // 0x141dc8df8: mov rbx, rdx
    rbx = v3745;

    // 0x141dc8dfe: mov rdx, r8
    rdx = v3836;

    // 0x141dc8e24: mov r11, rax
    r11 = v3838;

    // 0x141dc8e2e: xor r11, rsi
    r11 = v4002;

    // 0x141dc8e35: mov rcx, r11
    rcx = v4024;

    // 0x141dc8e3c: mov r15, r11
    r15 = v4024;

    // 0x141dc8e61: or r9, r8
    r9 = v4084;

    // 0x141dc8e72: xor rax, r9
    rax = v4100;

    // 0x141dc8e79: mov rcx, rax
    rcx = v4109;

    // 0x141dc8e80: mov r15, rax
    r15 = v4109;

    // 0x141dc8eb1: or rax, r12
    rax = v3727;

    // 0x141dc8eb4: imul rax, rdi
    rax = v3882;

    // 0x141dc8ecd: mov rax, rcx
    rax = v4210;

    // 0x141dc8ed0: mov rdx, rcx
    rdx = v4210;

    // 0x141dc8ed3: xor rax, rdi
    rax = v4212;

    // 0x141dc8eda: mov rcx, rax
    rcx = v4225;

    // 0x141dc8ee1: mov r13, rax
    r13 = v4225;

    // 0x141dc8ee8: shr r13, cl
    r13 = v4240;

    // 0x141dc8ef8: mov r15, rdx
    r15 = v4216;

    // 0x141dc8efb: mov rsi, rdx
    rsi = v4216;

    // 0x141dc8efe: xor r15, rax
    r15 = v4261;

    // 0x141dc8f05: mov rcx, r15
    rcx = v4274;

    // 0x141dc8f0c: mov rbx, r15
    rbx = v4274;

    // 0x141dc8f13: shr rbx, cl
    rbx = v4289;

    // 0x141dc8f42: mov rax, rsi
    rax = v4265;

    // 0x141dc8f45: mov r11, rsi
    r11 = v4265;

    // 0x141dc8f4f: xor rax, rdx
    rax = v4343;

    // 0x141dc8f56: mov rcx, rax
    rcx = v4367;

    // 0x141dc8f5d: mov rbx, rax
    rbx = v4367;

    // 0x141dc8f8f: mov rax, r11
    rax = v4347;

    // 0x141dc8f92: xor rax, rsi
    rax = v4432;

    // 0x141dc8f99: mov rcx, rax
    rcx = v4443;

    // 0x141dc8fa0: mov rbx, rax
    rbx = v4443;

    // 0x141dc8faa: or rdx, rdi
    rdx = v4334;

    // 0x141dc8fd3: or rax, rdx
    rax = v4472;

    // 0x141dc8fdb: or r9, r8
    r9 = v4084;

    // 0x141dc8fe1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3989;

    // 0x141dc8feb: or rbx, rcx
    rbx = v4558;

    // 0x141dc8fee: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2831;

    // 0x141dc9016: mov r11, rbx
    r11 = v4576;

    // 0x141dc9019: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3428;

    // 0x141dc901d: imul r11, rdx
    r11 = v4629;

    // 0x141dc9026: imul r10, rax
    r10 = v4605;

    // 0x141dc9034: mov r8, qword ptr [rbp - 0x20]
    r8 = v3727;

    // 0x141dc9038: imul r10, r8
    r10 = v4656;

    // 0x141dc9049: mov r10, qword ptr [rbp - 0x90]
    r10 = v2833;

    // 0x141dc9053: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3357;

    // 0x141dc9074: mov rcx, rbx
    rcx = v4576;

    // 0x141dc9077: imul rcx, rdi
    rcx = v4709;

    // 0x141dc907f: imul rdx, rax
    rdx = v4733;

    // 0x141dc9090: imul rdx, r8
    rdx = v4755;

    // 0x141dc90b5: mov r10, rcx
    r10 = v4800;

    // 0x141dc90b8: mov r15, rcx
    r15 = v4800;

    // 0x141dc90bb: xor r10, r14
    r10 = v4802;

    // 0x141dc90c2: mov rcx, r10
    rcx = v4815;

    // 0x141dc90c9: mov rdi, r10
    rdi = v4815;

    // 0x141dc90f1: mov r10, r15
    r10 = v4806;

    // 0x141dc90f4: xor r10, r14
    r10 = v4865;

    // 0x141dc90fb: mov rcx, r10
    rcx = v4876;

    // 0x141dc9102: mov rdx, r10
    rdx = v4876;

    // 0x141dc9113: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3323;

    // 0x141dc914d: mov r10, r15
    r10 = v4806;

    // 0x141dc9150: xor r10, rdi
    r10 = v4984;

    // 0x141dc9157: mov rcx, r10
    rcx = v4995;

    // 0x141dc915e: mov r14, r10
    r14 = v4995;

    // 0x141dc918b: or rcx, r9
    rcx = v4964;

    // 0x141dc919c: mov r10, r15
    r10 = v4806;

    // 0x141dc91a6: xor r10, r9
    r10 = v5087;

    // 0x141dc91ad: mov rcx, r10
    rcx = v5109;

    // 0x141dc91b4: mov r14, r10
    r14 = v5109;

    // 0x141dc91f7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2833;

    // 0x141dc9204: mov r10, qword ptr [rbp - 0x28]
    r10 = v3357;

    // 0x141dc9225: imul rbx, rcx
    rbx = v5233;

    // 0x141dc9229: imul rax, r10
    rax = v5243;

    // 0x141dc9230: imul r8, r9
    r8 = v4846;

    // 0x141dc9247: imul rax, qword ptr [rbp - 0x20]
    rax = v5298;

    // 0x141dc924f: mov r11, r10
    r11 = v5318;

    // 0x141dc926c: mov rbx, rdi
    rbx = v5204;

    // 0x141dc9293: mov r10, rcx
    r10 = v5376;

    // 0x141dc92a0: mov rdi, r15
    rdi = v4806;

    // 0x141dc92a3: xor rdi, rax
    rdi = v5386;

    // 0x141dc92aa: mov rcx, rdi
    rcx = v5397;

    // 0x141dc92b1: mov r8, rdi
    r8 = v5397;

    // 0x141dc92bb: mov r15, qword ptr [rbp - 0x30]
    r15 = v3323;

    // 0x141dc92c3: add r10, rsi
    r10 = v5384;

    // 0x141dc92e4: imul rax, r9
    rax = v5471;

    // 0x141dc92f2: mov r10, qword ptr [rbp - 0x58]
    r10 = v2997;

    // 0x141dc92f6: mov rdi, r10
    rdi = v5485;

    // 0x141dc92f9: xor rdi, rsi
    rdi = v5483;

    // 0x141dc9300: mov rcx, rdi
    rcx = v5496;

    // 0x141dc9307: mov rdx, rdi
    rdx = v5496;

    // 0x141dc930e: shr rdx, cl
    rdx = v5511;

    // 0x141dc931b: mov r9, r10
    r9 = v5485;

    // 0x141dc931e: mov r14, r10
    r14 = v5485;

    // 0x141dc9321: xor r9, r8
    r9 = v5525;

    // 0x141dc9328: mov rcx, r9
    rcx = v5538;

    // 0x141dc932f: mov r10, r9
    r10 = v5538;

    // 0x141dc9361: mov r8, r14
    r8 = v5529;

    // 0x141dc9364: xor r8, rsi
    r8 = v5605;

    // 0x141dc936b: mov rcx, r8
    rcx = v5616;

    // 0x141dc9372: mov r9, r8
    r9 = v5616;

    // 0x141dc93b1: mov r8, r14
    r8 = v5529;

    // 0x141dc93b4: xor r8, rdi
    r8 = v5703;

    // 0x141dc93bb: mov rcx, r8
    rcx = v5714;

    // 0x141dc93c2: mov r9, r8
    r9 = v5714;

    // 0x141dc93e9: mov r10, rdi
    r10 = v5778;

    // 0x141dc93f6: mov r8, r14
    r8 = v5529;

    // 0x141dc93f9: xor r8, rdi
    r8 = v5782;

    // 0x141dc9400: mov rcx, r8
    rcx = v5793;

    // 0x141dc9407: mov r9, r8
    r9 = v5793;

    // 0x141dc943a: add r11, rax
    r11 = v5479;

    // 0x141dc9447: mov r8, qword ptr [rbp - 0x48]
    r8 = v3062;

    // 0x141dc944b: mov rsi, r8
    rsi = v5901;

    // 0x141dc944e: xor rsi, rdx
    rsi = t1;

    // 0x141dc9451: imul rsi, rdx
    rsi = t2;

    // 0x141dc9455: mov rcx, rsi
    rcx = v5912;

    // 0x141dc9458: shr rcx, 0x3c
    rcx = t3;

    // 0x141dc945c: mov rax, rsi
    rax = v5912;

    // 0x141dc945f: shr rax, 0x20
    rax = t4;

    // 0x141dc9463: shr rax, cl
    rax = t5;

    // 0x141dc9466: xor rax, rsi
    rax = t6;

    // 0x141dc9473: mov r9, r8
    r9 = v5901;

    // 0x141dc9476: xor r9, rdi
    r9 = t7;

    // 0x141dc9479: imul r9, rdi
    r9 = t8;

    // 0x141dc947d: mov rcx, r9
    rcx = v5959;

    // 0x141dc9480: shr rcx, 0x3c
    rcx = t9;

    // 0x141dc9484: mov rsi, r9
    rsi = v5959;

    // 0x141dc9487: shr rsi, 0x20
    rsi = t10;

    // 0x141dc948b: shr rsi, cl
    rsi = t11;

    // 0x141dc948e: imul rax, rdx
    rax = t12;

    // 0x141dc9492: xor rsi, r9
    rsi = t13;

    // 0x141dc9495: imul rsi, rdi
    rsi = t14;

    // 0x141dc9499: xor rsi, rax
    rsi = t15;

    // 0x141dc94a6: mov rdi, r8
    rdi = v5901;

    // 0x141dc94a9: xor rdi, rdx
    rdi = t16;

    // 0x141dc94ac: imul rdi, rdx
    rdi = t17;

    // 0x141dc94b0: mov rcx, rdi
    rcx = v6021;

    // 0x141dc94b3: shr rcx, 0x3c
    rcx = t18;

    // 0x141dc94b7: mov r9, rdi
    r9 = v6021;

    // 0x141dc94ba: shr r9, 0x20
    r9 = t19;

    // 0x141dc94be: shr r9, cl
    r9 = t20;

    // 0x141dc94cb: xor rcx, rsi
    rcx = t21;

    // 0x141dc94ce: xor r9, rdi
    r9 = t22;

    // 0x141dc94d1: imul r9, rdx
    r9 = t23;

    // 0x141dc94d5: xor r9, rax
    r9 = t24;

    // 0x141dc94e2: xor rdx, r9
    rdx = t25;

    // 0x141dc94e5: or rdx, rcx
    rdx = t26;

    // 0x141dc94f2: xor r8, rsi
    r8 = t27;

    // 0x141dc94f5: imul r8, rsi
    r8 = t28;

    // 0x141dc94f9: mov rcx, r8
    rcx = v6102;

    // 0x141dc94fc: shr rcx, 0x3c
    rcx = t29;

    // 0x141dc9500: mov rdi, r8
    rdi = v6102;

    // 0x141dc9503: shr rdi, 0x20
    rdi = t30;

    // 0x141dc9507: shr rdi, cl
    rdi = t31;

    // 0x141dc950a: xor rdi, r8
    rdi = t32;

    // 0x141dc950d: imul rdi, rsi
    rdi = t33;

    // 0x141dc9511: xor rdi, rax
    rdi = t34;

    // 0x141dc951e: xor rax, rdi
    rax = t35;

    // 0x141dc9521: mov rsi, r15
    rsi = v5426;

    // 0x141dc953b: or rax, rdx
    rax = t36;

    // 0x141dc9543: setne al
    rax = t37;

    // 0x141dc9548: mov r10, r15
    r10 = v5426;

    // 0x141dc9554: mov r8, rax
    r8 = v6219;

    // 0x141dc9565: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4265;

    // 0x141dc956c: mov rsi, r9
    rsi = v6241;

    // 0x141dc956f: xor rsi, rdx
    rsi = v6239;

    // 0x141dc9576: mov rcx, rsi
    rcx = v6252;

    // 0x141dc957d: mov rax, rsi
    rax = v6252;

    // 0x141dc9591: lea r13, [r11 + r12]
    r13 = v5891;

    // 0x141dc95a2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3838;

    // 0x141dc95a9: xor rsi, rdx
    rsi = v6309;

    // 0x141dc95b0: mov rcx, rsi
    rcx = v6320;

    // 0x141dc95b7: mov rdi, rsi
    rdi = v6320;

    // 0x141dc95e1: mov rax, rdi
    rax = v6370;

    // 0x141dc95e7: sub rax, r14
    rax = v6394;

    // 0x141dc9601: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3462;

    // 0x141dc9608: mov rdx, rdi
    rdx = v6422;

    // 0x141dc960b: xor rdx, rax
    rdx = v6420;

    // 0x141dc9612: mov rcx, rdx
    rcx = v6433;

    // 0x141dc9619: mov rsi, rdx
    rsi = v6433;

    // 0x141dc9632: mov rax, qword ptr [rbp - 0x18]
    rax = v4558;

    // 0x141dc9636: mov rdx, r10
    rdx = v6210;

    // 0x141dc9646: sub rsi, r14
    rsi = v6517;

    // 0x141dc9649: sub rsi, r15
    rsi = v6525;

    // 0x141dc9653: or r8, rdi
    r8 = v6422;

    // 0x141dc9660: mov rax, r8
    rax = v6550;

    // 0x141dc9663: xor rax, r9
    rax = v6557;

    // 0x141dc966a: mov rcx, rax
    rcx = v6568;

    // 0x141dc9671: mov r10, rax
    r10 = v6568;

    // 0x141dc9699: mov rsi, r8
    rsi = v6550;

    // 0x141dc969c: xor rsi, rax
    rsi = v6618;

    // 0x141dc96a3: mov rcx, rsi
    rcx = v6629;

    // 0x141dc96aa: mov r9, rsi
    r9 = v6629;

    // 0x141dc96bb: mov rax, qword ptr [rbp - 0x20]
    rax = v3727;

    // 0x141dc96bf: mov rdi, rdx
    rdi = v6493;

    // 0x141dc96eb: mov rdx, r8
    rdx = v6550;

    // 0x141dc96ee: xor rdx, rsi
    rdx = v6721;

    // 0x141dc96f5: mov rcx, rdx
    rcx = v6732;

    // 0x141dc96fc: mov r9, rdx
    r9 = v6732;

    // 0x141dc972f: mov rdi, r8
    rdi = v6550;

    // 0x141dc9732: xor rdi, rdx
    rdi = v6805;

    // 0x141dc9739: mov rcx, rdi
    rcx = v6816;

    // 0x141dc9740: mov r9, rdi
    r9 = v6816;

    // 0x141dc9768: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4918;

    // 0x141dc9773: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4933;

    // 0x141dc978a: mov rsi, rcx
    rsi = v6916;

    // 0x141dc979b: xor r8, rax
    r8 = v6936;

    // 0x141dc97a2: mov rcx, r8
    rcx = v6945;

    // 0x141dc97a9: mov rdx, r8
    rdx = v6945;

    // 0x141dc97c0: sub rdx, r14
    rdx = v6992;

    // 0x141dc97c3: sub rdx, r15
    rdx = v7000;

    // 0x141dc97c6: sub rdx, rbx
    rdx = v7008;

    // 0x141dc97dd: add r11, r12
    r11 = v7034;

    // 0x141dc97e0: add r11, r14
    r11 = v7042;

    // 0x141dc97e3: add r11, r15
    r11 = v7050;

    // 0x141dc97e6: add r11, rbx
    r11 = v7058;

    // 0x141dc97fa: add rcx, rax
    rcx = v7076;

    // 0x141dc980b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2818;

    // 0x141dc9815: add rcx, rcx
    rcx = v7111;

    // 0x141dc9826: mov rdi, rax
    rdi = v7128;

    // 0x141dc9829: sub rax, rcx
    rax = v7128;

    // 0x141dc9839: mov rcx, rbx
    rcx = v7109;

    // 0x141dc9840: mov r8, rbx
    r8 = v7109;

    // 0x141dc986a: mov rax, qword ptr [rbp - 0x10]
    rax = v5058;

    // 0x141dc986e: or rax, qword ptr [rbp - 0xf0]
    rax = v4971;

    // 0x141dc9875: or rax, qword ptr [rbp - 0x50]
    rax = v5822;

    // 0x141dc9879: or rax, qword ptr [rbp - 0xe0]
    rax = v5180;

    // 0x141dc9880: mov rsi, rax
    rsi = v7251;

    // 0x141dc9899: mov r8, rdi
    r8 = v7279;

    // 0x141dc989f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2805;

    // 0x141dc98a3: sub r11, rcx
    r11 = t38;

    // 0x141dc98a6: mov rdx, rsi
    rdx = v7258;

    // 0x141dc98a9: mov r13, rsi
    r13 = v7258;

    // 0x141dc98b0: mov r12, qword ptr [rbp - 0x28]
    r12 = v6160;

    // 0x141dc98b4: or rdx, r12
    rdx = v7322;

    // 0x141dc98c5: mov r10, rbx
    r10 = v7109;

    // 0x141dc98ce: mov rax, rbx
    rax = v7109;

    // 0x141dc98fc: lea rdi, [rdx + rcx]
    rdi = v7228;

    // 0x141dc9900: sub rax, rdx
    rax = v7437;

    // 0x141dc9903: mov r8, r11
    r8 = v7299;

    // 0x141dc9906: sub r8, rdx
    r8 = v7455;

    // 0x141dc9909: mov r14, qword ptr [rbp - 0x48]
    r14 = v6219;

    // 0x141dc990d: mov rcx, r14
    rcx = v7465;

    // 0x141dc9914: add rdi, rcx
    rdi = v7445;

    // 0x141dc9917: sub r8, rcx
    r8 = v7457;

    // 0x141dc991a: sub rax, rcx
    rax = v7447;

    // 0x141dc991d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6495;

    // 0x141dc9921: or rcx, qword ptr [rbp - 0x20]
    rcx = v6673;

    // 0x141dc9929: mov r15, rcx
    r15 = v7499;

    // 0x141dc9933: add rdi, r8
    rdi = v7473;

    // 0x141dc9936: sub rax, r8
    rax = v7489;

    // 0x141dc9943: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4806;

    // 0x141dc994a: mov r10, rdx
    r10 = v7541;

    // 0x141dc994d: xor r10, r9
    r10 = v7539;

    // 0x141dc9954: mov rcx, r10
    rcx = v7552;

    // 0x141dc995b: mov r8, r10
    r8 = v7552;

    // 0x141dc9965: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6916;

    // 0x141dc996d: add rax, rdi
    rax = v7523;

    // 0x141dc9981: xor rdx, r9
    rdx = v7606;

    // 0x141dc9988: mov rcx, rdx
    rcx = v7615;

    // 0x141dc998f: mov rdi, rdx
    rdi = v7615;

    // 0x141dc99bd: mov r9, r8
    r9 = v7673;

    // 0x141dc99cd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2831;

    // 0x141dc99db: mov rcx, rdx
    rcx = v7692;

    // 0x141dc99ec: mov r9, qword ptr [rbp - 0x100]
    r9 = v5271;

    // 0x141dc99f3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5432;

    // 0x141dc99fa: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5672;

    // 0x141dc9a2e: mov r11, qword ptr [rbp - 0x98]
    r11 = v2971;

    // 0x141dc9a35: sub r11, r8
    r11 = t39;

    // 0x141dc9a38: add r8, r10
    r8 = v7759;

    // 0x141dc9a3b: sub r11, r10
    r11 = v7796;

    // 0x141dc9a3e: mov r10, r15
    r10 = v7510;

    // 0x141dc9a41: mov rbx, r12
    rbx = v7322;

    // 0x141dc9a44: or r10, r12
    r10 = v7322;

    // 0x141dc9a47: mov r15, r14
    r15 = v7465;

    // 0x141dc9a4a: or r10, r14
    r10 = v7465;

    // 0x141dc9a4d: or r10, rsi
    r10 = v7581;

    // 0x141dc9a58: add r11, r8
    r11 = v7804;

    // 0x141dc9a62: mov r12, qword ptr [rbp - 0x58]
    r12 = v2997;

    // 0x141dc9a66: mov r8, r12
    r8 = v7881;

    // 0x141dc9a70: add r8, qword ptr [rbp - 0xb0]
    r8 = v4265;

    // 0x141dc9a89: sub r10, r12
    r10 = v7904;

    // 0x141dc9a8c: mov r14, r10
    r14 = v7908;

    // 0x141dc9a93: mov r13, qword ptr [rbp - 0x60]
    r13 = v6877;

    // 0x141dc9a97: mov rbx, r13
    rbx = v7922;

    // 0x141dc9a9a: sub rbx, r12
    rbx = v7924;

    // 0x141dc9a9d: sub rbx, r14
    rbx = v7926;

    // 0x141dc9aa0: mov r8, r15
    r8 = v7831;

    // 0x141dc9aaf: add r14, r8
    r14 = v7944;

    // 0x141dc9ab2: sub r11, r14
    r11 = v7948;

    // 0x141dc9ab5: sub r10, r14
    r10 = v7908;

    // 0x141dc9abd: sub rbx, r8
    rbx = v7934;

    // 0x141dc9ac0: sub rbx, r11
    rbx = v7982;

    // 0x141dc9ac3: add r8, r15
    r8 = v7952;

    // 0x141dc9ac6: sub r10, r11
    r10 = v7970;

    // 0x141dc9ac9: add r8, r11
    r8 = v7978;

    // 0x141dc9ad1: sub rbx, r10
    rbx = v7990;

    // 0x141dc9ad4: add r8, r10
    r8 = v8022;

    // 0x141dc9ad7: mov r9, rsi
    r9 = v7581;

    // 0x141dc9ade: add r8, rbx
    r8 = v8044;

    // 0x141dc9afb: mov r10, rdi
    r10 = v8067;

    // 0x141dc9b45: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3010;

    // 0x141dc9b4c: sub rdx, rdi
    rdx = t40;

    // 0x141dc9b4f: sub rdx, rsi
    rdx = v8162;

    // 0x141dc9b57: add rdx, rsi
    rdx = v8156;

    // 0x141dc9b5a: add rdx, rdi
    rdx = v8125;

    // 0x141dc9b5d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3705;

    // 0x141dc9b64: or rcx, qword ptr [rbp - 0x118]
    rcx = v3625;

    // 0x141dc9b6b: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x141dc9b72: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7088;

    // 0x141dc9b7f: mov rax, qword ptr [rbp - 0x98]
    rax = v7862;

    // 0x141dc9ba9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6892;

    // 0x141dc9bc7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4174;

    // 0x141dc9bd5: mov r13, qword ptr [rbp - 0x48]
    r13 = v6219;

    // 0x141dc9c1f: mov rax, r11
    rax = v8449;

    // 0x141dc9c22: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3023;

    // 0x141dc9c29: sub rax, rcx
    rax = t41;

    // 0x141dc9c30: add rax, rcx
    rax = v8458;

    // 0x141dc9c3b: mov r9, r12
    r9 = v8207;

    // 0x141dc9c48: mov rax, qword ptr [rbp - 0x138]
    rax = v3036;

    // 0x141dc9c4f: sub rsi, rax
    rsi = t42;

    // 0x141dc9c57: add rsi, rax
    rsi = v8495;

    // 0x141dc9c6b: sub r14, rsi
    r14 = t43;

    // 0x141dc9c78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3838;

    // 0x141dc9c7f: mov rbx, rdx
    rbx = v8536;

    // 0x141dc9c82: xor rbx, r8
    rbx = v8534;

    // 0x141dc9c89: mov rcx, rbx
    rcx = v8547;

    // 0x141dc9c90: mov r10, rbx
    r10 = v8547;

    // 0x141dc9ca4: add rax, r14
    rax = t44;

    // 0x141dc9cb1: xor rdx, r14
    rdx = v8586;

    // 0x141dc9cb8: mov rcx, rdx
    rcx = v8595;

    // 0x141dc9cbf: mov r15, rdx
    r15 = v8595;

    // 0x141dc9ceb: add rax, rsi
    rax = v8509;

    // 0x141dc9cfc: sub r10, rax
    r10 = t45;

    // 0x141dc9d09: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3462;

    // 0x141dc9d10: mov r15, rdx
    r15 = v8690;

    // 0x141dc9d13: xor r15, r14
    r15 = v8688;

    // 0x141dc9d1a: mov rcx, r15
    rcx = v8701;

    // 0x141dc9d21: mov rbx, r15
    rbx = v8701;

    // 0x141dc9d35: add r8, r10
    r8 = t46;

    // 0x141dc9d49: mov r15, rdx
    r15 = v8690;

    // 0x141dc9d4c: xor r15, r10
    r15 = v8751;

    // 0x141dc9d53: mov rcx, r15
    rcx = v8762;

    // 0x141dc9d5a: mov r14, r15
    r14 = v8762;

    // 0x141dc9d7b: mov r14, qword ptr [rbp - 0x18]
    r14 = v6495;

    // 0x141dc9d87: sub rsi, rax
    rsi = t47;

    // 0x141dc9d8a: sub rsi, r8
    rsi = v8828;

    // 0x141dc9d97: add r10, rsi
    r10 = t48;

    // 0x141dc9d9a: mov r15, qword ptr [rbp - 0x20]
    r15 = v6673;

    // 0x141dc9da2: sub rcx, rax
    rcx = t49;

    // 0x141dc9da5: sub rcx, r8
    rcx = v8860;

    // 0x141dc9da8: sub rcx, r10
    rcx = v8868;

    // 0x141dc9db5: add rsi, rcx
    rsi = t50;

    // 0x141dc9db8: add r8, rax
    r8 = v8666;

    // 0x141dc9dbb: add r8, r10
    r8 = v8894;

    // 0x141dc9dbe: mov r12, qword ptr [rbp - 0x38]
    r12 = v6916;

    // 0x141dc9dc6: add r8, rsi
    r8 = v8902;

    // 0x141dc9ddd: mov r8, qword ptr [rbp - 0x10]
    r8 = v7258;

    // 0x141dc9e05: add r10, rcx
    r10 = v8935;

    // 0x141dc9e08: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3049;

    // 0x141dc9e0f: sub rbx, rcx
    rbx = v8969;

    // 0x141dc9e20: add rcx, rbx
    rcx = v8971;

    // 0x141dc9e28: add rcx, r10
    rcx = v8961;

    // 0x141dc9e32: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3075;

    // 0x141dc9e39: sub r11, rcx
    r11 = t51;

    // 0x141dc9e40: add r11, rcx
    r11 = v9016;

    // 0x141dc9e4a: mov r10, r9
    r10 = v8491;

    // 0x141dc9e4d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5860;

    // 0x141dc9e60: sub rcx, rdx
    rcx = v9057;

    // 0x141dc9e63: mov r9, qword ptr [rbp - 0x28]
    r9 = v6160;

    // 0x141dc9e6b: add rcx, rdx
    rcx = v9053;

    // 0x141dc9e6e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6370;

    // 0x141dc9e72: sub rdx, rcx
    rdx = v9081;

    // 0x141dc9e86: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6473;

    // 0x141dc9e8a: sub rdx, rcx
    rdx = v9105;

    // 0x141dc9e8d: sub rdx, rdi
    rdx = v9107;

    // 0x141dc9ea1: add rcx, qword ptr [rbp - 0xd0]
    rcx = v2792;

    // 0x141dc9ea8: add rcx, rdi
    rcx = v9137;

    // 0x141dc9eb8: add rdi, r8
    rdi = v9155;

    // 0x141dc9ecc: lea rdi, [rsi + rcx]
    rdi = v9182;

    // 0x141dc9ed4: sub rsi, rdi
    rsi = v8947;

    // 0x141dc9ee1: lea r9, [rsi + r8]
    r9 = v9198;

    // 0x141dc9ee9: sub rsi, r9
    rsi = v9190;

    // 0x141dc9eec: add rcx, rsi
    rcx = v9182;

    // 0x141dc9ef7: sub rsi, rcx
    rsi = v9206;

    // 0x141dc9efa: add rsi, r8
    rsi = v9198;

    // 0x141dc9f01: add rax, qword ptr [rbp - 0xa0]
    rax = v2984;

    // 0x141dc9f08: add rax, rdi
    rax = v9246;

    // 0x141dc9f0b: add rax, r9
    rax = v9254;

    // 0x141dc9f0e: add rax, rcx
    rax = v9262;

    // 0x141dc9f11: add rax, rsi
    rax = v9270;

    // 0x141dc9f25: mov r12, r10
    r12 = v9049;

    // 0x141dc9f2f: pop rbp
    rbp = v2057;

    // 0x140465ba0: mov rsp, r12
    rsp = v9304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7587;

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
    rsi = v8233;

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
    rax = v8048;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8190;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8472;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8916;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8997;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9030;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140080920: sub rsp, 0x20
    rsp = 0x7fff001fefd0;

    // 0x140080924: lea rbp, [rsp + 0x20]
    rbp = 0x7fff001feff0;

    // 0x140080929: mov rax, rcx
    rax = v9332;

    // 0x14008092c: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140080936: mov r9, rcx
    r9 = v9332;

    // 0x140080939: imul r9, r8
    r9 = 0xc8930f7f256abf69;

    // 0x14008093d: mov rdx, r9
    rdx = v9438;

    // 0x140080944: mov rcx, r9
    rcx = v9438;

    // 0x14008098b: xor eax, 0xe39b6984
    rax = 0x68c972ac;

    // 0x140080998: xor dl, 0xe1
    rdx = 0x646cadbff283cc61;

    // 0x14008099e: mov ecx, dword ptr [rbp - 8]
    rcx = 0x5af3a63a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t52;
    *(uint8_t*)0x7fff001fee4e = t53;
    *(uint8_t*)0x7fff001fee4d = t54;
    *(uint8_t*)0x7fff001fee4c = t55;
    *(uint8_t*)0x7fff001fee4b = t56;
    *(uint8_t*)0x7fff001fee4a = t57;
    *(uint8_t*)0x7fff001fee49 = t58;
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
    *(uint8_t*)0x7fff001fee77 = t59;
    *(uint8_t*)0x7fff001fee76 = t60;
    *(uint8_t*)0x7fff001fee75 = t61;
    *(uint8_t*)0x7fff001fee74 = t62;
    *(uint8_t*)0x7fff001fee73 = t63;
    *(uint8_t*)0x7fff001fee72 = t64;
    *(uint8_t*)0x7fff001fee71 = t65;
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
    *(uint8_t*)0x7fff001fee97 = t66;
    *(uint8_t*)0x7fff001fee96 = t67;
    *(uint8_t*)0x7fff001fee95 = t68;
    *(uint8_t*)0x7fff001fee94 = t69;
    *(uint8_t*)0x7fff001fee93 = t70;
    *(uint8_t*)0x7fff001fee92 = t71;
    *(uint8_t*)0x7fff001fee91 = t72;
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
    *(uint8_t*)0x7fff001feecf = t73;
    *(uint8_t*)0x7fff001feece = t74;
    *(uint8_t*)0x7fff001feecd = t75;
    *(uint8_t*)0x7fff001feecc = t76;
    *(uint8_t*)0x7fff001feecb = t77;
    *(uint8_t*)0x7fff001feeca = t78;
    *(uint8_t*)0x7fff001feec9 = t79;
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
    *(uint8_t*)0x7fff001fee27 = t80;
    *(uint8_t*)0x7fff001fee26 = t81;
    *(uint8_t*)0x7fff001fee25 = t82;
    *(uint8_t*)0x7fff001fee24 = t83;
    *(uint8_t*)0x7fff001fee23 = t84;
    *(uint8_t*)0x7fff001fee22 = t85;
    *(uint8_t*)0x7fff001fee21 = t86;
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
    *(uint8_t*)0x7fff001fef2f = t87;
    *(uint8_t*)0x7fff001fef2e = t88;
    *(uint8_t*)0x7fff001fef2d = t89;
    *(uint8_t*)0x7fff001fef2c = t90;
    *(uint8_t*)0x7fff001fef2b = t91;
    *(uint8_t*)0x7fff001fef2a = t92;
    *(uint8_t*)0x7fff001fef29 = t93;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t94;
    *(uint8_t*)0x7fff001fef3e = t95;
    *(uint8_t*)0x7fff001fef3d = t96;
    *(uint8_t*)0x7fff001fef3c = t97;
    *(uint8_t*)0x7fff001fef3b = t98;
    *(uint8_t*)0x7fff001fef3a = t99;
    *(uint8_t*)0x7fff001fef39 = t100;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t101;
    *(uint8_t*)0x7fff001fef46 = t102;
    *(uint8_t*)0x7fff001fef45 = t103;
    *(uint8_t*)0x7fff001fef44 = t104;
    *(uint8_t*)0x7fff001fef43 = t105;
    *(uint8_t*)0x7fff001fef42 = t106;
    *(uint8_t*)0x7fff001fef41 = t107;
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
    *(uint8_t*)0x7fff001fef67 = t108;
    *(uint8_t*)0x7fff001fef66 = t109;
    *(uint8_t*)0x7fff001fef65 = t110;
    *(uint8_t*)0x7fff001fef64 = t111;
    *(uint8_t*)0x7fff001fef63 = t112;
    *(uint8_t*)0x7fff001fef62 = t113;
    *(uint8_t*)0x7fff001fef61 = t114;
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
    *(uint8_t*)0x7fff001fef97 = t115;
    *(uint8_t*)0x7fff001fef96 = t116;
    *(uint8_t*)0x7fff001fef95 = t117;
    *(uint8_t*)0x7fff001fef94 = t118;
    *(uint8_t*)0x7fff001fef93 = t119;
    *(uint8_t*)0x7fff001fef92 = t120;
    *(uint8_t*)0x7fff001fef91 = t121;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t122;
    *(uint8_t*)0x7fff001fef9e = t123;
    *(uint8_t*)0x7fff001fef9d = t124;
    *(uint8_t*)0x7fff001fef9c = t125;
    *(uint8_t*)0x7fff001fef9b = t126;
    *(uint8_t*)0x7fff001fef9a = t127;
    *(uint8_t*)0x7fff001fef99 = t128;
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
    *(uint8_t*)0x7fff001fefb7 = t129;
    *(uint8_t*)0x7fff001fefb6 = t130;
    *(uint8_t*)0x7fff001fefb5 = t131;
    *(uint8_t*)0x7fff001fefb4 = t132;
    *(uint8_t*)0x7fff001fefb3 = t133;
    *(uint8_t*)0x7fff001fefb2 = t134;
    *(uint8_t*)0x7fff001fefb1 = t135;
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

    // 0x140396394: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428ccc14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428ccc25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dc89cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t108;
    *(uint8_t*)0x7fff001fee36 = t109;
    *(uint8_t*)0x7fff001fee35 = t110;
    *(uint8_t*)0x7fff001fee34 = t111;
    *(uint8_t*)0x7fff001fee33 = t112;
    *(uint8_t*)0x7fff001fee32 = t113;
    *(uint8_t*)0x7fff001fee31 = t114;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dc89de: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc9;
    *(uint8_t*)0x7fff001fed66 = 0x93;
    *(uint8_t*)0x7fff001fed65 = 0x11;
    *(uint8_t*)0x7fff001fed64 = 0x28;
    *(uint8_t*)0x7fff001fed63 = 0x8c;
    *(uint8_t*)0x7fff001fed62 = 0x6d;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141dc89ea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t136;
    *(uint8_t*)0x7fff001fedf6 = t137;
    *(uint8_t*)0x7fff001fedf5 = t138;
    *(uint8_t*)0x7fff001fedf4 = t139;
    *(uint8_t*)0x7fff001fedf3 = t140;
    *(uint8_t*)0x7fff001fedf2 = t141;
    *(uint8_t*)0x7fff001fedf1 = t142;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141dc89f3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x141dc8a21: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa6a647a3a3245e8b;

    // 0x141dc8a24: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141dc8a34: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa6a647a3a3245e8c;

    // 0x141dc8a88: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141dc8a97: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t143;
    *(uint8_t*)0x7fff001fed9e = t144;
    *(uint8_t*)0x7fff001fed9d = t145;
    *(uint8_t*)0x7fff001fed9c = t146;
    *(uint8_t*)0x7fff001fed9b = t147;
    *(uint8_t*)0x7fff001fed9a = t148;
    *(uint8_t*)0x7fff001fed99 = t149;
    *(uint64_t*)0x7fff001fed98 = v2971;

    // 0x141dc8aa6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2984;

    // 0x141dc8ab5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2997;

    // 0x141dc8ac1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t150;
    *(uint8_t*)0x7fff001fed16 = t151;
    *(uint8_t*)0x7fff001fed15 = t152;
    *(uint8_t*)0x7fff001fed14 = t153;
    *(uint8_t*)0x7fff001fed13 = t154;
    *(uint8_t*)0x7fff001fed12 = t155;
    *(uint8_t*)0x7fff001fed11 = t156;
    *(uint64_t*)0x7fff001fed10 = v3010;

    // 0x141dc8ad0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t157;
    *(uint8_t*)0x7fff001fed06 = t158;
    *(uint8_t*)0x7fff001fed05 = t159;
    *(uint8_t*)0x7fff001fed04 = t160;
    *(uint8_t*)0x7fff001fed03 = t161;
    *(uint8_t*)0x7fff001fed02 = t162;
    *(uint8_t*)0x7fff001fed01 = t163;
    *(uint64_t*)0x7fff001fed00 = v3023;

    // 0x141dc8adf: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t164;
    *(uint8_t*)0x7fff001fecfe = t165;
    *(uint8_t*)0x7fff001fecfd = t166;
    *(uint8_t*)0x7fff001fecfc = t167;
    *(uint8_t*)0x7fff001fecfb = t168;
    *(uint8_t*)0x7fff001fecfa = t169;
    *(uint8_t*)0x7fff001fecf9 = t170;
    *(uint64_t*)0x7fff001fecf8 = v3036;

    // 0x141dc8aee: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t171;
    *(uint8_t*)0x7fff001fecf6 = t172;
    *(uint8_t*)0x7fff001fecf5 = t173;
    *(uint8_t*)0x7fff001fecf4 = t174;
    *(uint8_t*)0x7fff001fecf3 = t175;
    *(uint8_t*)0x7fff001fecf2 = t176;
    *(uint8_t*)0x7fff001fecf1 = t177;
    *(uint64_t*)0x7fff001fecf0 = v3049;

    // 0x141dc8afd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t178;
    *(uint8_t*)0x7fff001fedee = t179;
    *(uint8_t*)0x7fff001feded = t180;
    *(uint8_t*)0x7fff001fedec = t181;
    *(uint8_t*)0x7fff001fedeb = t182;
    *(uint8_t*)0x7fff001fedea = t183;
    *(uint8_t*)0x7fff001fede9 = t184;
    *(uint64_t*)0x7fff001fede8 = v3062;

    // 0x141dc8b09: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t185;
    *(uint8_t*)0x7fff001fecee = t186;
    *(uint8_t*)0x7fff001feced = t187;
    *(uint8_t*)0x7fff001fecec = t188;
    *(uint8_t*)0x7fff001feceb = t189;
    *(uint8_t*)0x7fff001fecea = t190;
    *(uint8_t*)0x7fff001fece9 = t191;
    *(uint64_t*)0x7fff001fece8 = v3075;

    // 0x141dc8b1a: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x7f;
    *(uint8_t*)0x7fff001ff064 = 0xff;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x1f;
    *(uint8_t*)0x7fff001ff061 = 0xf0;
    *(uint64_t*)0x7fff001ff060 = v2952;

    // 0x141dc8b35: mov qword ptr [rdx + rsi], rsi
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x7f;
    *(uint8_t*)0x7fff001ff05c = 0xff;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x1f;
    *(uint8_t*)0x7fff001ff059 = 0xf0;
    *(uint64_t*)0x7fff001ff058 = v2952;

    // 0x141dc8b8a: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x7f;
    *(uint8_t*)0x7fff001ff054 = 0xff;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x1f;
    *(uint8_t*)0x7fff001ff051 = 0xf0;
    *(uint64_t*)0x7fff001ff050 = v3204;

    // 0x141dc8ba2: mov qword ptr [rcx + rsi], rsi
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x7f;
    *(uint8_t*)0x7fff001ff04c = 0xff;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x1f;
    *(uint8_t*)0x7fff001ff049 = 0xf0;
    *(uint64_t*)0x7fff001ff048 = v3204;

    // 0x141dc8ba9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x141dc8bb6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3273;

    // 0x141dc8bf6: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x62;
    *(uint8_t*)0x7fff001feda6 = 0xfc;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0xef;
    *(uint8_t*)0x7fff001feda3 = 0x70;
    *(uint8_t*)0x7fff001feda2 = 0x79;
    *(uint8_t*)0x7fff001feda1 = 0x92;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x141dc8c0d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3357;

    // 0x141dc8c49: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3428;

    // 0x141dc8ca3: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3462;

    // 0x141dc8ccc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x141dc8ce2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3625;

    // 0x141dc8d28: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3705;

    // 0x141dc8d5c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3727;

    // 0x141dc8d78: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3792;

    // 0x141dc8d86: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3323;

    // 0x141dc8e16: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3989;

    // 0x141dc8e27: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3838;

    // 0x141dc8e50: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3901;

    // 0x141dc8eaa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4174;

    // 0x141dc8f48: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4265;

    // 0x141dc8fcb: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x141dc8fe7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4558;

    // 0x141dc9012: mov dword ptr [rbp - 0x70], r14d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x141dc911b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4918;

    // 0x141dc9123: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4933;

    // 0x141dc913c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4971;

    // 0x141dc9185: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5058;

    // 0x141dc919f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4806;

    // 0x141dc91d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc91df: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5180;

    // 0x141dc9237: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v5271;

    // 0x141dc92c6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x8;
    *(uint8_t*)0x7fff001fed39 = 0x9;
    *(uint64_t*)0x7fff001fed38 = v5432;

    // 0x141dc9397: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5672;

    // 0x141dc93e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x425e005c5c4a9b1f;

    // 0x141dc9414: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5822;

    // 0x141dc942f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x8;
    *(uint8_t*)0x7fff001fedb6 = 0x41;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xa0;
    *(uint8_t*)0x7fff001fedb3 = 0x1e;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0x71;
    *(uint64_t*)0x7fff001fedb0 = v5860;

    // 0x141dc9526: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6160;

    // 0x141dc9557: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6219;

    // 0x141dc95d9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0x3d;
    *(uint8_t*)0x7fff001fedbd = 0x69;
    *(uint8_t*)0x7fff001fedbc = 0xb4;
    *(uint8_t*)0x7fff001fedbb = 0x25;
    *(uint8_t*)0x7fff001fedba = 0x6e;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v6370;

    // 0x141dc962e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x22;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0xc9;
    *(uint8_t*)0x7fff001fedc4 = 0xa7;
    *(uint8_t*)0x7fff001fedc3 = 0x86;
    *(uint8_t*)0x7fff001fedc2 = 0xd7;
    *(uint8_t*)0x7fff001fedc1 = 0x3c;
    *(uint64_t*)0x7fff001fedc0 = v6473;

    // 0x141dc963b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6495;

    // 0x141dc96c4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6673;

    // 0x141dc96db: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc971e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc975e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc976f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6877;

    // 0x141dc977a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6892;

    // 0x141dc978d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6916;

    // 0x141dc97fd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xdc;
    *(uint8_t*)0x7fff001fee06 = 0x5f;
    *(uint8_t*)0x7fff001fee05 = 0x8d;
    *(uint8_t*)0x7fff001fee04 = 0xa;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0xfc;
    *(uint8_t*)0x7fff001fee01 = 0x7c;
    *(uint64_t*)0x7fff001fee00 = v7088;

    // 0x141dc984e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x400;

    // 0x141dc9857: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc98ac: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7258;

    // 0x141dc98df: cmp r8, r10
    *(bytes<0>*)<sym> = 0x231e2e6b1;

    // 0x141dc98e8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x800;

    // 0x141dc992c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7499;

    // 0x141dc99e6: cmp r10, r9
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141dc9a01: mov qword ptr [rbx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x9;
    *(uint64_t*)0x7fff001ff008 = v7737;

    // 0x141dc9a50: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7840;

    // 0x141dc9a5b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7862;

    // 0x141dc9b16: cmp r11, r10
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141dc9b76: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xdc;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0xa;
    *(uint8_t*)0x7fff001fee43 = 0x42;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0x7c;
    *(uint64_t*)0x7fff001fee40 = v8209;

    // 0x141dc9b7a: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x62;
    *(uint8_t*)0x7fff001fee4e = 0x57;
    *(uint8_t*)0x7fff001fee4d = 0xd5;
    *(uint8_t*)0x7fff001fee4c = 0xfb;
    *(uint8_t*)0x7fff001fee4b = 0xbb;
    *(uint8_t*)0x7fff001fee4a = 0x9c;
    *(uint8_t*)0x7fff001fee49 = 0xfd;
    *(uint64_t*)0x7fff001fee48 = v7587;

    // 0x141dc9b86: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v8233;

    // 0x141dc9b8e: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8048;

    // 0x141dc9b96: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v8190;

    // 0x141dc9bec: cmp si, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc9c02: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc9c33: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
    *(uint64_t*)0x7fff001fef40 = v8472;

    // 0x141dc9dc9: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
    *(uint64_t*)0x7fff001fef60 = v8916;

    // 0x141dc9e2b: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8997;

    // 0x141dc9e43: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
    *(uint64_t*)0x7fff001fefb0 = v9030;

    // 0x141dc9ebb: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdb = 0x58;
    *(uint8_t*)0x7fff001fefda = 0x87;
    *(uint8_t*)0x7fff001fefd9 = 0x76;
    *(uint64_t*)0x7fff001fefd8 = v9163;

    // 0x140465ba3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x140465ba8;

    // 0x140465bb0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x140465bb4;

    // 0x14008091f: push rbp
    *(uint8_t*)0x7fff001feff7 = t213;
    *(uint8_t*)0x7fff001feff6 = t214;
    *(uint8_t*)0x7fff001feff5 = t215;
    *(uint8_t*)0x7fff001feff4 = t216;
    *(uint8_t*)0x7fff001feff3 = t217;
    *(uint8_t*)0x7fff001feff2 = t218;
    *(uint8_t*)0x7fff001feff1 = t219;
    *(uint64_t*)0x7fff001feff0 = v9374;

    // 0x140080963: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fefeb = 0x5a;
    *(uint8_t*)0x7fff001fefea = 0xf3;
    *(uint8_t*)0x7fff001fefe9 = 0xa6;
    *(uint8_t*)0x7fff001fefe8 = 0x3a;
    *(uint32_t*)0x7fff001fefe8 = 0x5af3a63a;

    // 0x140080981: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0xb2;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0x86;
    *(uint8_t*)0x7fff001fefe3 = 0xeb;
    *(uint8_t*)0x7fff001fefe2 = 0x85;
    *(uint8_t*)0x7fff001fefe1 = 0x72;
    *(uint64_t*)0x7fff001fefe0 = v9511;

    // 0x140080990: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fefdf = 0x68;
    *(uint8_t*)0x7fff001fefde = 0xc9;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0xac;
    *(uint32_t*)0x7fff001fefdc = 0x68c972ac;

    // 0x14008099b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fefef = 0x61;
```
