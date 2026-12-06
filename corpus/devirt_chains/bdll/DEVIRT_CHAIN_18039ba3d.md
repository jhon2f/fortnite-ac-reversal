# Devirtualized pseudocode — chain bdll_18039ba3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039ba3d` |
| seed | `0xb733616594b4bef0` |
| insns_emulated | `10000` |
| expected_insns | `1051` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xffb0492e53cb8627` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 971 |
| raw mem_writes | 19099 |
| stmts after lifting | 20070 |
| constant-only writes before fold | 19323 |
| constant-only writes after fold  | 19323 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 18592 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.55 |

## Final register state (meta.final_regs)

```
   rax = 0xffb0492e53cb40b9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xffb0492e53cb8629
```

## CSE common sub-expressions

```
    t1 = (v3841 ^ v3839)
    t2 = (v3843 * v3839)
    t3 = (v3854 >> 0x3c)
    t4 = (v3863 >> 0x20)
    t5 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
    t6 = (v3872 ^ v3850)
    t7 = (v3888 ^ v3886)
    t8 = (v3890 * v3886)
    t9 = (v3901 >> 0x3c)
   t10 = (v3910 >> 0x20)
   t11 = (v3912 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t12 = (v3879 * v3839)
   t13 = (v3919 ^ v3897)
   t14 = (v3930 * v3886)
   t15 = (v3937 ^ v3926)
   t16 = (v3950 ^ v3948)
   t17 = (v3952 * v3948)
   t18 = (v3963 >> 0x3c)
   t19 = (v3972 >> 0x20)
   t20 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t21 = (v3988 ^ v3941)
   t22 = (v3981 ^ v3959)
   t23 = (v3997 * v3948)
   t24 = (v4004 ^ v3926)
   t25 = (v4015 ^ v4008)
   t26 = (v4045 + v4026)
   t27 = (v4017 | v3990)
   t28 = concat(extract<63:8>(v4235), ((v4240 == 1) ? 0x1 : 0x0))
   t29 = (v4246 ^ v4244)
   t30 = (v4259 * v4244)
   t31 = (v4270 >> 0x3c)
   t32 = (v4279 >> 0x20)
   t33 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
   t34 = (v4288 ^ v4266)
   t35 = (v4295 * v4244)
   t36 = (v4302 ^ v3926)
   t37 = concat(0x0, ((v4335 == 1) ? 0x1 : 0x0))
   t38 = (v4345 ^ v4343)
   t39 = (v4347 * v4343)
   t40 = (v4358 >> 0x3c)
   t41 = (v4367 >> 0x20)
   t42 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
   t43 = (v4376 ^ v4354)
   t44 = (v4403 * v4343)
   t45 = (v4410 ^ v3926)
   t46 = (v4481 + v4429)
   t47 = zext<?>(v5158)
   t48 = (v5649 - v5642)
   t49 = (v5659 + v5651)
   t50 = (v5689 + v5744)
   t51 = (v5791 - v5789)
   t52 = (v5793 - v5782)
   t53 = (v5811 + v5809)
   t54 = (v5831 + v5839)
   t55 = (v5862 - v5864)
   t56 = (v5888 - v5880)
   t57 = (v5946 - v5880)
   t58 = (v5948 + v5920)
   t59 = (v6014 + v6006)
   t60 = (v6085 - v6089)
   t61 = (v6087 - v5944)
   t62 = (v6130 + v6138)
   t63 = (v6117 + v6155)
   t64 = (v6138 - v6159)
   t65 = (v6113 + v6167)
   t66 = (v6140 - v6187)
   t67 = (v6525 + v6509)
   t68 = (v6187 + v5944)
   t69 = (v6587 + v6579)
   t70 = (v6622 + v3837)
   t71 = (v6634 - v6632)
   t72 = (v6624 - v6632)
   t73 = (v6654 + v6662)
   t74 = (v6658 + v6662)
   t75 = (v6711 * v6713)
   t76 = extract<63:56>(v2059)
   t77 = extract<55:48>(v2059)
   t78 = extract<47:40>(v2059)
   t79 = extract<39:32>(v2059)
   t80 = extract<31:24>(v2059)
   t81 = extract<23:16>(v2059)
   t82 = extract<15:8>(v2059)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2056)
   t91 = extract<55:48>(v2056)
   t92 = extract<47:40>(v2056)
   t93 = extract<39:32>(v2056)
   t94 = extract<31:24>(v2056)
   t95 = extract<23:16>(v2056)
   t96 = extract<15:8>(v2056)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2049)
  t105 = extract<55:48>(v2049)
  t106 = extract<47:40>(v2049)
  t107 = extract<39:32>(v2049)
  t108 = extract<31:24>(v2049)
  t109 = extract<23:16>(v2049)
  t110 = extract<15:8>(v2049)
  t111 = extract<63:56>(v2055)
  t112 = extract<55:48>(v2055)
  t113 = extract<47:40>(v2055)
  t114 = extract<39:32>(v2055)
  t115 = extract<31:24>(v2055)
  t116 = extract<23:16>(v2055)
  t117 = extract<15:8>(v2055)
  t118 = extract<63:56>(v2054)
  t119 = extract<55:48>(v2054)
  t120 = extract<47:40>(v2054)
  t121 = extract<39:32>(v2054)
  t122 = extract<31:24>(v2054)
  t123 = extract<23:16>(v2054)
  t124 = extract<15:8>(v2054)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2247)
  t133 = extract<55:48>(v2247)
  t134 = extract<47:40>(v2247)
  t135 = extract<39:32>(v2247)
  t136 = extract<31:24>(v2247)
  t137 = extract<23:16>(v2247)
  t138 = extract<15:8>(v2247)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2053)
  t147 = extract<55:48>(v2053)
  t148 = extract<47:40>(v2053)
  t149 = extract<39:32>(v2053)
  t150 = extract<31:24>(v2053)
  t151 = extract<23:16>(v2053)
  t152 = extract<15:8>(v2053)
  t153 = extract<63:56>(v2057)
  t154 = extract<55:48>(v2057)
  t155 = extract<47:40>(v2057)
  t156 = extract<39:32>(v2057)
  t157 = extract<31:24>(v2057)
  t158 = extract<23:16>(v2057)
  t159 = extract<15:8>(v2057)
  t160 = extract<63:56>(v4047)
  t161 = extract<55:48>(v4047)
  t162 = extract<47:40>(v4047)
  t163 = extract<39:32>(v4047)
  t164 = extract<31:24>(v4047)
  t165 = extract<23:16>(v4047)
  t166 = extract<15:8>(v4047)
  t167 = extract<63:56>(v3837)
  t168 = extract<55:48>(v3837)
  t169 = extract<47:40>(v3837)
  t170 = extract<39:32>(v3837)
  t171 = extract<31:24>(v3837)
  t172 = extract<23:16>(v3837)
  t173 = extract<15:8>(v3837)
  t174 = (v4313 - v4320)
  t175 = extract<63:56>(v5106)
  t176 = extract<55:48>(v5106)
  t177 = extract<47:40>(v5106)
  t178 = extract<39:32>(v5106)
  t179 = extract<31:24>(v5106)
  t180 = extract<23:16>(v5106)
  t181 = extract<15:8>(v5106)
  t182 = extract<63:56>(v5119)
  t183 = extract<55:48>(v5119)
  t184 = extract<47:40>(v5119)
  t185 = extract<39:32>(v5119)
  t186 = extract<31:24>(v5119)
  t187 = extract<23:16>(v5119)
  t188 = extract<15:8>(v5119)
  t189 = extract<63:56>(v5132)
  t190 = extract<55:48>(v5132)
  t191 = extract<47:40>(v5132)
  t192 = extract<39:32>(v5132)
  t193 = extract<31:24>(v5132)
  t194 = extract<23:16>(v5132)
  t195 = extract<15:8>(v5132)
  t196 = extract<63:56>(v5145)
  t197 = extract<55:48>(v5145)
  t198 = extract<47:40>(v5145)
  t199 = extract<39:32>(v5145)
  t200 = extract<31:24>(v5145)
  t201 = extract<23:16>(v5145)
  t202 = extract<15:8>(v5145)
  t203 = extract<31:0>(v2055)
  t204 = extract<63:56>(v5159)
  t205 = extract<55:48>(v5159)
  t206 = extract<47:40>(v5159)
  t207 = extract<39:32>(v5159)
  t208 = extract<63:56>(v5185)
  t209 = extract<55:48>(v5185)
  t210 = extract<47:40>(v5185)
  t211 = extract<39:32>(v5185)
  t212 = extract<31:24>(v5185)
  t213 = extract<23:16>(v5185)
  t214 = extract<15:8>(v5185)
  t215 = extract<63:56>(v5761)
  t216 = extract<55:48>(v5761)
  t217 = extract<47:40>(v5761)
  t218 = extract<39:32>(v5761)
  t219 = extract<31:24>(v5761)
  t220 = extract<23:16>(v5761)
  t221 = extract<15:8>(v5761)
  t222 = extract<63:56>(v5843)
  t223 = extract<55:48>(v5843)
  t224 = extract<47:40>(v5843)
  t225 = extract<39:32>(v5843)
  t226 = extract<31:24>(v5843)
  t227 = extract<23:16>(v5843)
  t228 = extract<15:8>(v5843)
  t229 = extract<63:56>(v6066)
  t230 = extract<55:48>(v6066)
  t231 = extract<47:40>(v6066)
  t232 = extract<39:32>(v6066)
  t233 = extract<63:56>(v6603)
  t234 = extract<55:48>(v6603)
  t235 = extract<47:40>(v6603)
  t236 = extract<39:32>(v6603)
  t237 = extract<31:24>(v6603)
  t238 = extract<23:16>(v6603)
  t239 = extract<15:8>(v6603)
  t240 = extract<63:56>(v6664)
  t241 = extract<55:48>(v6664)
  t242 = extract<47:40>(v6664)
  t243 = extract<39:32>(v6664)
  t244 = extract<31:24>(v6664)
  t245 = extract<23:16>(v6664)
  t246 = extract<15:8>(v6664)
  t247 = extract<63:56>(v6683)
  t248 = extract<55:48>(v6683)
  t249 = extract<47:40>(v6683)
  t250 = extract<39:32>(v6683)
  t251 = extract<31:24>(v6683)
  t252 = extract<23:16>(v6683)
  t253 = extract<15:8>(v6683)
  t254 = extract<63:56>(v7439)
  t255 = extract<55:48>(v7439)
  t256 = extract<47:40>(v7439)
  t257 = extract<39:32>(v7439)
  t258 = extract<31:24>(v7439)
  t259 = extract<23:16>(v7439)
  t260 = extract<15:8>(v7439)
  t261 = extract<63:56>(v7452)
  t262 = extract<55:48>(v7452)
  t263 = extract<47:40>(v7452)
  t264 = extract<39:32>(v7452)
  t265 = extract<31:24>(v7452)
  t266 = extract<23:16>(v7452)
  t267 = extract<15:8>(v7452)
  t268 = extract<63:56>(v7465)
  t269 = extract<55:48>(v7465)
  t270 = extract<47:40>(v7465)
  t271 = extract<39:32>(v7465)
  t272 = extract<63:56>(v7478)
  t273 = extract<55:48>(v7478)
  t274 = extract<47:40>(v7478)
  t275 = extract<39:32>(v7478)
  t276 = extract<31:24>(v7478)
  t277 = extract<23:16>(v7478)
  t278 = extract<15:8>(v7478)
  t279 = extract<63:56>(v7491)
  t280 = extract<55:48>(v7491)
  t281 = extract<47:40>(v7491)
  t282 = extract<39:32>(v7491)
  t283 = extract<31:24>(v7491)
  t284 = extract<23:16>(v7491)
  t285 = extract<15:8>(v7491)
  t286 = extract<63:56>(v7504)
  t287 = extract<55:48>(v7504)
  t288 = extract<47:40>(v7504)
  t289 = extract<39:32>(v7504)
  t290 = extract<31:24>(v7504)
  t291 = extract<23:16>(v7504)
  t292 = extract<15:8>(v7504)
  t293 = extract<63:56>(v6723)
  t294 = extract<55:48>(v6723)
  t295 = extract<47:40>(v6723)
  t296 = extract<39:32>(v6723)
  t297 = extract<31:24>(v6723)
  t298 = extract<23:16>(v6723)
  t299 = extract<15:8>(v6723)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18147dc3d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807139ad: mov rbp, rsp
    rbp = v2809;

    // 0x1807139b7: mov r13, r12
    r13 = v2673;

    // 0x1807139ba: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x1807139e8: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180713a2f: mov r8, rcx
    r8 = v2950;

    // 0x180713aa8: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180713aba: mov rdi, r12
    rdi = v3106;

    // 0x180713abd: xor rdi, rsi
    rdi = v3108;

    // 0x180713ac4: mov rcx, rdi
    rcx = v3119;

    // 0x180713acb: mov rax, rdi
    rax = v3119;

    // 0x180713adf: mov r9, r12
    r9 = v3106;

    // 0x180713ae2: xor r9, r8
    r9 = v3148;

    // 0x180713ae9: mov rcx, r9
    rcx = v3159;

    // 0x180713af0: mov r10, r9
    r10 = v3159;

    // 0x180713b22: mov r8, r12
    r8 = v3106;

    // 0x180713b25: xor r8, rsi
    r8 = v3226;

    // 0x180713b2c: mov rcx, r8
    rcx = v3237;

    // 0x180713b33: mov r9, r8
    r9 = v3237;

    // 0x180713b67: mov r8, r12
    r8 = v3106;

    // 0x180713b71: xor r8, rdi
    r8 = v3309;

    // 0x180713b78: mov rcx, r8
    rcx = v3331;

    // 0x180713b7f: mov r9, r8
    r9 = v3331;

    // 0x180713bb1: mov rcx, r14
    rcx = v2875;

    // 0x180713c66: mov rsi, rbx
    rsi = v3014;

    // 0x180713c87: imul rsi, rdi
    rsi = v3631;

    // 0x180713cae: mov r11, r14
    r11 = v2875;

    // 0x180713cc0: add rdx, r8
    rdx = v3710;

    // 0x180713cee: mov rdi, r12
    rdi = v3106;

    // 0x180713cf1: xor rdi, rsi
    rdi = v3768;

    // 0x180713cf8: mov rcx, rdi
    rcx = v3779;

    // 0x180713cff: mov r12, rdi
    r12 = v3779;

    // 0x180713d1a: mov rbx, qword ptr [r13 + 0x120]
    rbx = v2058;

    // 0x180713d2b: mov rdi, rbx
    rdi = v3837;

    // 0x180713d2e: xor rdi, rsi
    rdi = t1;

    // 0x180713d31: imul rdi, rsi
    rdi = t2;

    // 0x180713d35: mov rcx, rdi
    rcx = v3850;

    // 0x180713d38: shr rcx, 0x3c
    rcx = t3;

    // 0x180713d3c: mov rax, rdi
    rax = v3850;

    // 0x180713d3f: shr rax, 0x20
    rax = t4;

    // 0x180713d43: shr rax, cl
    rax = t5;

    // 0x180713d46: xor rax, rdi
    rax = t6;

    // 0x180713d53: mov r9, rbx
    r9 = v3837;

    // 0x180713d56: xor r9, r8
    r9 = t7;

    // 0x180713d59: imul r9, r8
    r9 = t8;

    // 0x180713d5d: mov rcx, r9
    rcx = v3897;

    // 0x180713d60: shr rcx, 0x3c
    rcx = t9;

    // 0x180713d64: mov rdi, r9
    rdi = v3897;

    // 0x180713d67: shr rdi, 0x20
    rdi = t10;

    // 0x180713d6b: shr rdi, cl
    rdi = t11;

    // 0x180713d6e: imul rax, rsi
    rax = t12;

    // 0x180713d72: xor rdi, r9
    rdi = t13;

    // 0x180713d75: imul rdi, r8
    rdi = t14;

    // 0x180713d79: xor rdi, rax
    rdi = t15;

    // 0x180713d86: mov r8, rbx
    r8 = v3837;

    // 0x180713d89: xor r8, rsi
    r8 = t16;

    // 0x180713d8c: imul r8, rsi
    r8 = t17;

    // 0x180713d90: mov rcx, r8
    rcx = v3959;

    // 0x180713d93: shr rcx, 0x3c
    rcx = t18;

    // 0x180713d97: mov r9, r8
    r9 = v3959;

    // 0x180713d9a: shr r9, 0x20
    r9 = t19;

    // 0x180713d9e: shr r9, cl
    r9 = t20;

    // 0x180713dab: xor rcx, rdi
    rcx = t21;

    // 0x180713dae: xor r9, r8
    r9 = t22;

    // 0x180713db1: imul r9, rsi
    r9 = t23;

    // 0x180713db5: xor r9, rax
    r9 = t24;

    // 0x180713dc2: xor rsi, r9
    rsi = t25;

    // 0x180713dd6: mov rdi, qword ptr [r13 + 0xc8]
    rdi = v2051;

    // 0x180713ddd: add rdi, rdx
    rdi = t26;

    // 0x180713dee: mov r10, qword ptr [rbp - 0x88]
    r10 = v3392;

    // 0x180713df9: add rdi, qword ptr [r13 + 0x50]
    rdi = v2234;

    // 0x180713e04: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2950;

    // 0x180713e08: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3439;

    // 0x180713e14: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3507;

    // 0x180713e20: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3545;

    // 0x180713e71: sub r8, rdi
    r8 = v4221;

    // 0x180713e78: or rsi, rcx
    rsi = t27;

    // 0x180713e7b: sete sil
    rsi = t28;

    // 0x180713e89: mov r10, rbx
    r10 = v3837;

    // 0x180713e93: xor r10, r9
    r10 = t29;

    // 0x180713e96: imul r10, r9
    r10 = t30;

    // 0x180713e9a: mov rcx, r10
    rcx = v4266;

    // 0x180713e9d: shr rcx, 0x3c
    rcx = t31;

    // 0x180713ea1: mov r11, r10
    r11 = v4266;

    // 0x180713ea4: shr r11, 0x20
    r11 = t32;

    // 0x180713ea8: shr r11, cl
    r11 = t33;

    // 0x180713eab: xor r11, r10
    r11 = t34;

    // 0x180713eae: imul r11, r9
    r11 = t35;

    // 0x180713eb5: xor r11, rax
    r11 = t36;

    // 0x180713ec7: sete sil
    rsi = t37;

    // 0x180713ecb: mov r11, rsi
    r11 = v4337;

    // 0x180713edb: mov r10, rbx
    r10 = v3837;

    // 0x180713ede: xor r10, rsi
    r10 = t38;

    // 0x180713ee1: imul r10, rsi
    r10 = t39;

    // 0x180713ee5: mov rcx, r10
    rcx = v4354;

    // 0x180713ee8: shr rcx, 0x3c
    rcx = t40;

    // 0x180713eec: mov r9, r10
    r9 = v4354;

    // 0x180713eef: shr r9, 0x20
    r9 = t41;

    // 0x180713ef3: shr r9, cl
    r9 = t42;

    // 0x180713ef9: mov rbx, r11
    rbx = v4383;

    // 0x180713f03: xor r9, r10
    r9 = t43;

    // 0x180713f06: imul r9, rsi
    r9 = t44;

    // 0x180713f0a: xor r9, rax
    r9 = t45;

    // 0x180713f0d: add r8, rdi
    r8 = v4171;

    // 0x180713f10: sub r9, r8
    r9 = v4414;

    // 0x180713f13: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x180713f24: mov rdi, rcx
    rdi = v4437;

    // 0x180713f27: mov r10, rcx
    r10 = v4437;

    // 0x180713f31: mov rcx, rdi
    rcx = v4452;

    // 0x180713f38: mov rdx, rdi
    rdx = v4452;

    // 0x180713f4c: add rsi, r9
    rsi = t46;

    // 0x180713f60: mov rdi, r10
    rdi = v4443;

    // 0x180713f63: mov r11, r10
    r11 = v4443;

    // 0x180713f6d: mov rcx, rdi
    rcx = v4515;

    // 0x180713f74: mov r9, rdi
    r9 = v4515;

    // 0x180713fad: mov rcx, r10
    rcx = v4591;

    // 0x180713fb4: mov rdi, r10
    rdi = v4591;

    // 0x180713fd2: mov r10, r11
    r10 = v4506;

    // 0x180713fdc: mov rcx, r10
    rcx = v4649;

    // 0x180713fe3: mov r11, r10
    r11 = v4649;

    // 0x180714023: add rsi, r8
    rsi = v4421;

    // 0x18071403c: sub r14, rsi
    r14 = v4764;

    // 0x18071404a: mov r12, r13
    r12 = v2831;

    // 0x18071406a: sub r10, rcx
    r10 = v4811;

    // 0x180714071: add rcx, r10
    rcx = v4821;

    // 0x18071407e: sub r15, rcx
    r15 = v4833;

    // 0x18071408b: mov r13, qword ptr [rbp - 0x90]
    r13 = v3106;

    // 0x180714092: mov r11, r13
    r11 = v4845;

    // 0x180714095: xor r11, rdi
    r11 = v4843;

    // 0x18071409c: mov rcx, r11
    rcx = v4856;

    // 0x1807140a3: mov r9, r11
    r9 = v4856;

    // 0x1807140ba: mov rbx, r13
    rbx = v4845;

    // 0x1807140bd: mov rdx, r13
    rdx = v4845;

    // 0x1807140c0: xor rbx, r11
    rbx = v4892;

    // 0x1807140c7: mov rcx, rbx
    rcx = v4905;

    // 0x1807140ce: mov r13, rbx
    r13 = v4905;

    // 0x1807140ed: mov rax, qword ptr [rbp - 0x10]
    rax = v2833;

    // 0x1807140f1: mov r8, qword ptr [rbp - 0x40]
    r8 = v2950;

    // 0x180714139: mov rdi, rdx
    rdi = v4896;

    // 0x18071413c: mov r9, rdx
    r9 = v4896;

    // 0x18071413f: xor r9, rax
    r9 = v5036;

    // 0x180714146: mov rcx, r9
    rcx = v5049;

    // 0x18071414d: mov rdx, r12
    rdx = v4780;

    // 0x180714150: mov r12, r9
    r12 = v5049;

    // 0x180714164: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x18071416e: mov rcx, qword ptr [rdx + 8]
    rcx = v2059;

    // 0x180714179: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x180714184: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x18071418c: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x18071419a: mov ecx, dword ptr [rdx + 0xa0]
    rcx = t47;

    // 0x1807141b5: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x1807141df: mov rcx, qword ptr [rdx + 0x1a0]
    rcx = v2742;

    // 0x1807141f4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3024;

    // 0x1807141fc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4097;

    // 0x180714200: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3469;

    // 0x180714208: mov rbx, rcx
    rbx = v5237;

    // 0x180714234: mov rax, rdi
    rax = v5038;

    // 0x180714237: xor rax, rdx
    rax = v5311;

    // 0x18071423e: mov rcx, rax
    rcx = v5322;

    // 0x180714245: mov r9, rax
    r9 = v5322;

    // 0x18071424f: mov rcx, rbx
    rcx = v5275;

    // 0x180714252: mov r11, qword ptr [rbp - 0x20]
    r11 = v4114;

    // 0x180714256: mov r11, qword ptr [r11 + rbx]
    r11 = v5262;

    // 0x180714261: mov r11, qword ptr [rbp - 0x30]
    r11 = v4131;

    // 0x180714265: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3583;

    // 0x180714274: mov rax, qword ptr [rbp - 0xb8]
    rax = v5023;

    // 0x1807142a7: xor rdi, r8
    rdi = v5447;

    // 0x1807142ae: mov rcx, rdi
    rcx = v5456;

    // 0x1807142b5: mov r9, rdi
    r9 = v5456;

    // 0x1807142c9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3722;

    // 0x1807142cd: mov r11, qword ptr [rcx + r11]
    r11 = v5370;

    // 0x1807142df: sub r9, rsi
    r9 = v5513;

    // 0x1807142e2: sub r9, r14
    r9 = v5520;

    // 0x1807142e5: sub r9, r10
    r9 = v5528;

    // 0x1807142e8: sub r9, r15
    r9 = v5536;

    // 0x1807142f8: add rsi, qword ptr [rbp - 0xc0]
    rsi = v5093;

    // 0x1807142ff: add rsi, r14
    rsi = v5562;

    // 0x180714302: add rsi, r10
    rsi = v5570;

    // 0x180714305: add rsi, r15
    rsi = v5578;

    // 0x18071431e: mov rdi, rdx
    rdi = v5606;

    // 0x180714321: add rcx, rax
    rcx = v5596;

    // 0x180714332: mov r8, qword ptr [rbp - 0x10]
    r8 = v2833;

    // 0x180714339: mov rax, qword ptr [rbp - 0xe0]
    rax = v5106;

    // 0x180714340: sub rax, rcx
    rax = t48;

    // 0x18071434d: add rdx, rax
    rdx = t49;

    // 0x18071435b: or r9, qword ptr [rbp - 0x60]
    r9 = v2920;

    // 0x180714379: or rax, rdi
    rax = v5706;

    // 0x18071437c: mov rbx, rdi
    rbx = v5617;

    // 0x180714383: imul rdx, rax
    rdx = v5661;

    // 0x180714387: mov rdi, rax
    rdi = v5724;

    // 0x18071438e: add rsi, rdx
    rsi = t50;

    // 0x1807143a2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2875;

    // 0x1807143a9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5119;

    // 0x1807143b0: sub rcx, rdx
    rcx = t51;

    // 0x1807143b3: sub rcx, rax
    rcx = t52;

    // 0x1807143b6: mov rsi, rcx
    rsi = v5801;

    // 0x1807143c3: add rcx, rsi
    rcx = t53;

    // 0x1807143d6: imul rcx, rdi
    rcx = v5813;

    // 0x1807143da: add rsi, rcx
    rsi = t54;

    // 0x1807143e1: mov r15, qword ptr [rbp - 0x18]
    r15 = v5132;

    // 0x1807143e5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5159;

    // 0x1807143ec: sub r15, rcx
    r15 = t55;

    // 0x1807143ef: mov rax, qword ptr [rbp - 0x88]
    rax = v3392;

    // 0x1807143fa: add rcx, rax
    rcx = v5864;

    // 0x1807143fd: mov rsi, r11
    rsi = v5489;

    // 0x180714400: sub rsi, rcx
    rsi = t56;

    // 0x18071440b: add rax, rsi
    rax = v5898;

    // 0x18071440e: sub r15, rax
    r15 = v5866;

    // 0x18071442e: mov r8, rax
    r8 = v5936;

    // 0x180714431: mov rax, rdx
    rax = v5789;

    // 0x180714434: sub rax, rcx
    rax = t57;

    // 0x180714437: add rax, rdi
    rax = t58;

    // 0x18071443a: add rcx, rsi
    rcx = v5880;

    // 0x18071443d: sub rax, rsi
    rax = v5956;

    // 0x180714440: mov r11, qword ptr [rbp - 0x98]
    r11 = v4383;

    // 0x180714447: mov rsi, r11
    rsi = v5980;

    // 0x18071444a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4796;

    // 0x180714451: or rsi, r14
    rsi = v5984;

    // 0x180714454: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4746;

    // 0x18071445b: or rsi, r10
    rsi = v5993;

    // 0x180714462: sub rax, rsi
    rax = v5972;

    // 0x18071446f: add rdi, rax
    rdi = t59;

    // 0x180714472: add rcx, rsi
    rcx = v5964;

    // 0x180714475: mov rax, r15
    rax = v5910;

    // 0x180714478: sub rax, rsi
    rax = v6032;

    // 0x180714480: add rcx, rdi
    rcx = v6024;

    // 0x180714483: sub rax, rdi
    rax = v6034;

    // 0x18071448a: add rax, rcx
    rax = v6046;

    // 0x180714491: mov rax, qword ptr [rbp - 0xf8]
    rax = v5145;

    // 0x180714498: mov rdi, rax
    rdi = v6085;

    // 0x18071449b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5224;

    // 0x1807144a2: sub rax, rcx
    rax = t60;

    // 0x1807144ad: add rax, rcx
    rax = v6089;

    // 0x1807144be: mov rax, r8
    rax = v5944;

    // 0x1807144c5: sub rdi, r8
    rdi = t61;

    // 0x1807144d2: add rdi, r8
    rdi = t62;

    // 0x1807144d5: or r9, r11
    r9 = v5680;

    // 0x1807144d8: imul r9, rdi
    r9 = v6140;

    // 0x1807144dc: add rax, r9
    rax = t63;

    // 0x1807144df: sub r8, rax
    r8 = t64;

    // 0x1807144e2: add rdx, r8
    rdx = t65;

    // 0x1807144e9: add r9, rdx
    r9 = v6155;

    // 0x1807144ec: sub rdi, r9
    rdi = t66;

    // 0x1807144ef: mov r12, rdi
    r12 = v6195;

    // 0x1807144fb: mov r10, qword ptr [rbp - 0x100]
    r10 = v5355;

    // 0x18071452d: mov r14, r10
    r14 = v6211;

    // 0x18071453a: mov rbx, r10
    rbx = v6211;

    // 0x180714570: mov rsi, r10
    rsi = v6211;

    // 0x1807145ba: sub r8, rdx
    r8 = v6167;

    // 0x1807145bd: sub r8, r12
    r8 = v6517;

    // 0x1807145c0: add r8, rcx
    r8 = t67;

    // 0x1807145c3: add r9, qword ptr [rbp - 0x10]
    r9 = t68;

    // 0x1807145c7: sub rdi, r12
    rdi = v6195;

    // 0x1807145ca: add r9, r12
    r9 = v6541;

    // 0x1807145cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4978;

    // 0x1807145d5: sub rdi, r8
    rdi = v6549;

    // 0x1807145d8: add r9, r8
    r9 = v6557;

    // 0x1807145e5: add rax, r9
    rax = t69;

    // 0x1807145e8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5617;

    // 0x1807145f0: add rax, rdi
    rax = v6589;

    // 0x1807145f7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4026;

    // 0x1807145fb: add rdi, qword ptr [rbp - 0x128]
    rdi = t70;

    // 0x180714602: mov rax, qword ptr [rbp - 0x158]
    rax = v2967;

    // 0x180714609: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4047;

    // 0x18071460d: sub rcx, rax
    rcx = t71;

    // 0x180714610: sub rdi, rax
    rdi = t72;

    // 0x180714613: mov rax, qword ptr [rbp - 0x48]
    rax = v5724;

    // 0x180714617: imul rcx, rax
    rcx = v6636;

    // 0x18071461b: imul rdi, rax
    rdi = v6644;

    // 0x18071461f: mov rax, qword ptr [rbp - 0x160]
    rax = v2995;

    // 0x180714626: add rcx, rax
    rcx = t73;

    // 0x18071462d: add rdi, rax
    rdi = t74;

    // 0x180714634: mov rax, rsi
    rax = v6597;

    // 0x180714637: or rax, rdx
    rax = v6565;

    // 0x180714644: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5185;

    // 0x18071464b: imul rbx, rcx
    rbx = t75;

    // 0x180714653: add rbx, rcx
    rbx = v6713;

    // 0x180714656: mov r12, qword ptr [rbp - 0x90]
    r12 = v3106;

    // 0x18071465d: mov rcx, r12
    rcx = v6731;

    // 0x18071468c: mov r9, qword ptr [rbp - 0x120]
    r9 = v5172;

    // 0x180714693: mov rsi, r9
    rsi = v6811;

    // 0x1807146da: mov rdi, r9
    rdi = v6811;

    // 0x180714712: or rcx, rax
    rcx = v7021;

    // 0x180714730: mov rax, rcx
    rax = v7044;

    // 0x180714736: mov rdi, rax
    rdi = v7055;

    // 0x180714739: mov r8, rdx
    r8 = v7056;

    // 0x18071474f: mov rax, rsi
    rax = v7037;

    // 0x180714784: mov rdx, rax
    rdx = v7093;

    // 0x180714790: mov r8, rax
    r8 = v7093;

    // 0x1807147b1: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4146;

    // 0x1807147bf: mov r11, qword ptr [rbp - 0x50]
    r11 = v5489;

    // 0x1807147dd: mov rdi, rax
    rdi = v7093;

    // 0x18071481f: mov r10, qword ptr [rbp - 0x130]
    r10 = v5062;

    // 0x180714826: mov r14, qword ptr [rbp - 0x68]
    r14 = v5619;

    // 0x18071482d: mov rax, qword ptr [rbp - 0x60]
    rax = v5761;

    // 0x180714835: mov rax, qword ptr [rbp - 0x58]
    rax = v5843;

    // 0x18071483d: mov rax, qword ptr [rbp - 0x18]
    rax = v6066;

    // 0x180714845: mov rax, qword ptr [rbp - 0x10]
    rax = v6603;

    // 0x180714850: mov rax, qword ptr [rbp - 0x80]
    rax = v6664;

    // 0x18071485b: mov rax, qword ptr [rbp - 0x78]
    rax = v6683;

    // 0x180714881: mov r9, qword ptr [rbp - 0x98]
    r9 = v4383;

    // 0x180714888: mov rdx, r9
    rdx = v7573;

    // 0x18071488b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4203;

    // 0x180714892: or rdx, rdi
    rdx = v7577;

    // 0x1807148aa: add rax, rcx
    rax = v7566;

    // 0x1807148ad: mov rsi, r12
    rsi = v6731;

    // 0x1807148b0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4443;

    // 0x1807148c2: add rsi, rcx
    rsi = v7614;

    // 0x1807148e4: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4746;

    // 0x1807148f5: mov rsi, r12
    rsi = v6731;

    // 0x1807148fb: add rax, rcx
    rax = v7604;

    // 0x1807148fe: sub rdx, rcx
    rdx = v7662;

    // 0x180714901: sub r11, rcx
    r11 = v7670;

    // 0x180714904: mov r8, r11
    r8 = v7704;

    // 0x180714907: sub rsi, rcx
    rsi = v7680;

    // 0x18071490a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4796;

    // 0x180714915: add rax, rdx
    rax = v7688;

    // 0x180714918: mov rcx, r8
    rcx = v7712;

    // 0x18071491b: sub rcx, rdx
    rcx = v7736;

    // 0x18071491e: sub rsi, rdx
    rsi = v7714;

    // 0x180714921: mov r12, qword ptr [rbp - 0x28]
    r12 = v4978;

    // 0x180714929: add rax, rcx
    rax = v7728;

    // 0x18071492c: sub rsi, rcx
    rsi = v7746;

    // 0x18071492f: mov r15, qword ptr [rbp - 0x20]
    r15 = v5617;

    // 0x180714937: add rsi, rax
    rsi = v7760;

    // 0x18071493a: mov r8, qword ptr [rbp - 0x138]
    r8 = v5211;

    // 0x180714952: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5198;

    // 0x18071496c: mov r8, rdx
    r8 = v7822;

    // 0x180714982: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5023;

    // 0x18071498b: or rdx, qword ptr [rbp - 0x70]
    rdx = v5706;

    // 0x180714993: imul rdx, rcx
    rdx = v7814;

    // 0x1807149b3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3819;

    // 0x1807149ba: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5093;

    // 0x1807149d6: add rdx, rcx
    rdx = v7923;

    // 0x1807149d9: mov rsi, rdx
    rsi = v7943;

    // 0x1807149e9: add rcx, rax
    rcx = v7927;

    // 0x1807149fd: add rax, rdx
    rax = v7973;

    // 0x180714a37: add rax, rcx
    rax = v8031;

    // 0x180714a3e: sub rcx, rax
    rcx = v8027;

    // 0x180714a4b: add rdx, rcx
    rdx = v8053;

    // 0x180714a52: sub rcx, rdx
    rcx = v8045;

    // 0x180714a5f: add rsi, rcx
    rsi = v8075;

    // 0x180714a66: sub rcx, rsi
    rcx = v8067;

    // 0x180714a73: add rdi, rcx
    rdi = v8097;

    // 0x180714a7a: sub rcx, rdi
    rcx = v8089;

    // 0x180714a87: add r8, rcx
    r8 = v8119;

    // 0x180714a8e: sub rcx, r8
    rcx = v8111;

    // 0x180714a9b: add r9, rcx
    r9 = v8141;

    // 0x180714aa2: add rax, qword ptr [rbp - 0x170]
    rax = v4074;

    // 0x180714aa9: add rax, rdx
    rax = v8155;

    // 0x180714aac: add rax, rsi
    rax = v8163;

    // 0x180714aaf: add rax, rdi
    rax = v8171;

    // 0x180714ab2: add rax, r8
    rax = v8179;

    // 0x180714ab5: add rax, r9
    rax = v8187;

    // 0x180714ac8: mov r12, r10
    r12 = v7424;

    // 0x180714ad2: pop rbp
    rbp = v2057;

    // 0x1803b3535: mov rsp, r12
    rsp = v8221;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7439;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7452;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7465;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7478;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7491;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7504;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6723;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7782;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b3545: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t83;
    *(uint8_t*)0x7fff001fee7e = t84;
    *(uint8_t*)0x7fff001fee7d = t85;
    *(uint8_t*)0x7fff001fee7c = t86;
    *(uint8_t*)0x7fff001fee7b = t87;
    *(uint8_t*)0x7fff001fee7a = t88;
    *(uint8_t*)0x7fff001fee79 = t89;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t90;
    *(uint8_t*)0x7fff001fee26 = t91;
    *(uint8_t*)0x7fff001fee25 = t92;
    *(uint8_t*)0x7fff001fee24 = t93;
    *(uint8_t*)0x7fff001fee23 = t94;
    *(uint8_t*)0x7fff001fee22 = t95;
    *(uint8_t*)0x7fff001fee21 = t96;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t97;
    *(uint8_t*)0x7fff001feebe = t98;
    *(uint8_t*)0x7fff001feebd = t99;
    *(uint8_t*)0x7fff001feebc = t100;
    *(uint8_t*)0x7fff001feebb = t101;
    *(uint8_t*)0x7fff001feeba = t102;
    *(uint8_t*)0x7fff001feeb9 = t103;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t104;
    *(uint8_t*)0x7fff001feec6 = t105;
    *(uint8_t*)0x7fff001feec5 = t106;
    *(uint8_t*)0x7fff001feec4 = t107;
    *(uint8_t*)0x7fff001feec3 = t108;
    *(uint8_t*)0x7fff001feec2 = t109;
    *(uint8_t*)0x7fff001feec1 = t110;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t111;
    *(uint8_t*)0x7fff001feee6 = t112;
    *(uint8_t*)0x7fff001feee5 = t113;
    *(uint8_t*)0x7fff001feee4 = t114;
    *(uint8_t*)0x7fff001feee3 = t115;
    *(uint8_t*)0x7fff001feee2 = t116;
    *(uint8_t*)0x7fff001feee1 = t117;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t118;
    *(uint8_t*)0x7fff001feefe = t119;
    *(uint8_t*)0x7fff001feefd = t120;
    *(uint8_t*)0x7fff001feefc = t121;
    *(uint8_t*)0x7fff001feefb = t122;
    *(uint8_t*)0x7fff001feefa = t123;
    *(uint8_t*)0x7fff001feef9 = t124;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t125;
    *(uint8_t*)0x7fff001fef0e = t126;
    *(uint8_t*)0x7fff001fef0d = t127;
    *(uint8_t*)0x7fff001fef0c = t128;
    *(uint8_t*)0x7fff001fef0b = t129;
    *(uint8_t*)0x7fff001fef0a = t130;
    *(uint8_t*)0x7fff001fef09 = t131;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t132;
    *(uint8_t*)0x7fff001fef36 = t133;
    *(uint8_t*)0x7fff001fef35 = t134;
    *(uint8_t*)0x7fff001fef34 = t135;
    *(uint8_t*)0x7fff001fef33 = t136;
    *(uint8_t*)0x7fff001fef32 = t137;
    *(uint8_t*)0x7fff001fef31 = t138;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t146;
    *(uint8_t*)0x7fff001fef7e = t147;
    *(uint8_t*)0x7fff001fef7d = t148;
    *(uint8_t*)0x7fff001fef7c = t149;
    *(uint8_t*)0x7fff001fef7b = t150;
    *(uint8_t*)0x7fff001fef7a = t151;
    *(uint8_t*)0x7fff001fef79 = t152;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t153;
    *(uint8_t*)0x7fff001fefbe = t154;
    *(uint8_t*)0x7fff001fefbd = t155;
    *(uint8_t*)0x7fff001fefbc = t156;
    *(uint8_t*)0x7fff001fefbb = t157;
    *(uint8_t*)0x7fff001fefba = t158;
    *(uint8_t*)0x7fff001fefb9 = t159;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18039ba54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18147dc4e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18147dc5c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18147dc6e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18147dc80: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x30;
    *(uint8_t*)0x7fff001fefee = 0xe0;
    *(uint8_t*)0x7fff001fefed = 0x2f;
    *(uint8_t*)0x7fff001fefec = 0x1c;
    *(uint8_t*)0x7fff001fefeb = 0xf5;
    *(uint8_t*)0x7fff001fefea = 0xcf;
    *(uint8_t*)0x7fff001fefe9 = 0x94;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18147dc95: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x57;
    *(uint8_t*)0x7fff001feff6 = 0x1e;
    *(uint8_t*)0x7fff001feff5 = 0x26;
    *(uint8_t*)0x7fff001feff4 = 0x7d;
    *(uint8_t*)0x7fff001feff3 = 0x7;
    *(uint8_t*)0x7fff001feff2 = 0x9c;
    *(uint8_t*)0x7fff001feff1 = 0x73;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1807139ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t153;
    *(uint8_t*)0x7fff001fee36 = t154;
    *(uint8_t*)0x7fff001fee35 = t155;
    *(uint8_t*)0x7fff001fee34 = t156;
    *(uint8_t*)0x7fff001fee33 = t157;
    *(uint8_t*)0x7fff001fee32 = t158;
    *(uint8_t*)0x7fff001fee31 = t159;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807139cc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88298824b98904cf;

    // 0x1807139df: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf37453af666eb8de;

    // 0x1807139e5: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1807139fc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbb88ba2f98e138da;

    // 0x180713a02: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180713a12: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf37453af666eb8dd;

    // 0x180713a19: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2920;

    // 0x180713a29: cmp r15, rax
    *(bytes<0>*)<sym> = 0x88298824b98904d0;

    // 0x180713a32: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2950;

    // 0x180713a43: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x26;
    *(uint8_t*)0x7fff001fecde = 0xa3;
    *(uint8_t*)0x7fff001fecdd = 0x84;
    *(uint8_t*)0x7fff001fecdc = 0x26;
    *(uint8_t*)0x7fff001fecdb = 0x69;
    *(uint8_t*)0x7fff001fecda = 0x2e;
    *(uint8_t*)0x7fff001fecd9 = 0xe4;
    *(uint64_t*)0x7fff001fecd8 = v2967;

    // 0x180713a5a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xa0;
    *(uint8_t*)0x7fff001fecd6 = 0x6e;
    *(uint8_t*)0x7fff001fecd5 = 0x81;
    *(uint8_t*)0x7fff001fecd4 = 0x90;
    *(uint8_t*)0x7fff001fecd3 = 0xd7;
    *(uint8_t*)0x7fff001fecd2 = 0xa5;
    *(uint8_t*)0x7fff001fecd1 = 0xa8;
    *(uint64_t*)0x7fff001fecd0 = v2995;

    // 0x180713a6f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3024;

    // 0x180713a80: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x2f;
    *(uint8_t*)0x7fff001fecbe = 0xa9;
    *(uint8_t*)0x7fff001fecbd = 0x9f;
    *(uint8_t*)0x7fff001fecbc = 0xce;
    *(uint8_t*)0x7fff001fecbb = 0x82;
    *(uint8_t*)0x7fff001fecba = 0x3e;
    *(uint8_t*)0x7fff001fecb9 = 0x3b;
    *(uint64_t*)0x7fff001fecb8 = v3041;

    // 0x180713a96: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xa0;
    *(uint8_t*)0x7fff001fed5e = 0x6a;
    *(uint8_t*)0x7fff001fed5d = 0x6;
    *(uint8_t*)0x7fff001fed5c = 0x52;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0x84;
    *(uint8_t*)0x7fff001fed59 = 0x49;
    *(uint64_t*)0x7fff001fed58 = v3068;

    // 0x180713aa1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3087;

    // 0x180713b6a: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3106;

    // 0x180713b9d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3abc893408250771;

    // 0x180713baa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3392;

    // 0x180713bd4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3439;

    // 0x180713bf2: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3469;

    // 0x180713c13: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3507;

    // 0x180713c34: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3545;

    // 0x180713c55: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3583;

    // 0x180713cb1: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2875;

    // 0x180713cc3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3722;

    // 0x180713d13: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0xaf;
    *(uint8_t*)0x7fff001fecce = 0x96;
    *(uint8_t*)0x7fff001feccd = 0x74;
    *(uint8_t*)0x7fff001feccc = 0x1f;
    *(uint8_t*)0x7fff001feccb = 0x75;
    *(uint8_t*)0x7fff001fecca = 0x30;
    *(uint8_t*)0x7fff001fecc9 = 0x9;
    *(uint64_t*)0x7fff001fecc8 = v3819;

    // 0x180713dd2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4026;

    // 0x180713de0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t160;
    *(uint8_t*)0x7fff001fedb6 = t161;
    *(uint8_t*)0x7fff001fedb5 = t162;
    *(uint8_t*)0x7fff001fedb4 = t163;
    *(uint8_t*)0x7fff001fedb3 = t164;
    *(uint8_t*)0x7fff001fedb2 = t165;
    *(uint8_t*)0x7fff001fedb1 = t166;
    *(uint64_t*)0x7fff001fedb0 = v4047;

    // 0x180713dfd: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v4074;

    // 0x180713e10: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4097;

    // 0x180713e1c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4114;

    // 0x180713e28: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4131;

    // 0x180713e30: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4146;

    // 0x180713e48: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x180713e53: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x2e;

    // 0x180713e60: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4203;

    // 0x180713e8c: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t167;
    *(uint8_t*)0x7fff001fed0e = t168;
    *(uint8_t*)0x7fff001fed0d = t169;
    *(uint8_t*)0x7fff001fed0c = t170;
    *(uint8_t*)0x7fff001fed0b = t171;
    *(uint8_t*)0x7fff001fed0a = t172;
    *(uint8_t*)0x7fff001fed09 = t173;
    *(uint64_t*)0x7fff001fed08 = v3837;

    // 0x180713ec4: cmp r11, rcx
    *(bytes<0>*)<sym> = t174;

    // 0x180713efc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4383;

    // 0x180713f9f: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x7c;
    *(uint8_t*)0x7fff001fecee = 0xf7;
    *(uint8_t*)0x7fff001feced = 0xa8;
    *(uint8_t*)0x7fff001fecec = 0x26;
    *(uint8_t*)0x7fff001feceb = 0xee;
    *(uint8_t*)0x7fff001fecea = 0x18;
    *(uint8_t*)0x7fff001fece9 = 0xbd;
    *(uint64_t*)0x7fff001fece8 = v4443;

    // 0x18071402b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4746;

    // 0x180714055: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4796;

    // 0x1807140e6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4949;

    // 0x1807140fb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4978;

    // 0x180714112: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe5f5f47bb3f5d1d5;

    // 0x180714128: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5023;

    // 0x18071415d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v5062;

    // 0x180714167: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xd5;
    *(uint8_t*)0x7fff001fed76 = 0xcf;
    *(uint8_t*)0x7fff001fed75 = 0x44;
    *(uint8_t*)0x7fff001fed74 = 0x6f;
    *(uint8_t*)0x7fff001fed73 = 0x90;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v5093;

    // 0x180714172: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t175;
    *(uint8_t*)0x7fff001fed56 = t176;
    *(uint8_t*)0x7fff001fed55 = t177;
    *(uint8_t*)0x7fff001fed54 = t178;
    *(uint8_t*)0x7fff001fed53 = t179;
    *(uint8_t*)0x7fff001fed52 = t180;
    *(uint8_t*)0x7fff001fed51 = t181;
    *(uint64_t*)0x7fff001fed50 = v5106;

    // 0x18071417d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t182;
    *(uint8_t*)0x7fff001fed4e = t183;
    *(uint8_t*)0x7fff001fed4d = t184;
    *(uint8_t*)0x7fff001fed4c = t185;
    *(uint8_t*)0x7fff001fed4b = t186;
    *(uint8_t*)0x7fff001fed4a = t187;
    *(uint8_t*)0x7fff001fed49 = t188;
    *(uint64_t*)0x7fff001fed48 = v5119;

    // 0x180714188: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t189;
    *(uint8_t*)0x7fff001fee1e = t190;
    *(uint8_t*)0x7fff001fee1d = t191;
    *(uint8_t*)0x7fff001fee1c = t192;
    *(uint8_t*)0x7fff001fee1b = t193;
    *(uint8_t*)0x7fff001fee1a = t194;
    *(uint8_t*)0x7fff001fee19 = t195;
    *(uint64_t*)0x7fff001fee18 = v5132;

    // 0x180714193: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t196;
    *(uint8_t*)0x7fff001fed3e = t197;
    *(uint8_t*)0x7fff001fed3d = t198;
    *(uint8_t*)0x7fff001fed3c = t199;
    *(uint8_t*)0x7fff001fed3b = t200;
    *(uint8_t*)0x7fff001fed3a = t201;
    *(uint8_t*)0x7fff001fed39 = t202;
    *(uint64_t*)0x7fff001fed38 = v5145;

    // 0x18071419a: mov ecx, dword ptr [rdx + 0xa0]
    *(bytes<0>*)<sym> = t203;

    // 0x1807141a0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t204;
    *(uint8_t*)0x7fff001fed46 = t205;
    *(uint8_t*)0x7fff001fed45 = t206;
    *(uint8_t*)0x7fff001fed44 = t207;
    *(uint8_t*)0x7fff001fed43 = t115;
    *(uint8_t*)0x7fff001fed42 = t116;
    *(uint8_t*)0x7fff001fed41 = t117;
    *(uint64_t*)0x7fff001fed40 = v5159;

    // 0x1807141ae: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v5172;

    // 0x1807141bc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t208;
    *(uint8_t*)0x7fff001fed26 = t209;
    *(uint8_t*)0x7fff001fed25 = t210;
    *(uint8_t*)0x7fff001fed24 = t211;
    *(uint8_t*)0x7fff001fed23 = t212;
    *(uint8_t*)0x7fff001fed22 = t213;
    *(uint8_t*)0x7fff001fed21 = t214;
    *(uint64_t*)0x7fff001fed20 = v5185;

    // 0x1807141ca: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5198;

    // 0x1807141d8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5211;

    // 0x1807141e6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xe8;
    *(uint8_t*)0x7fff001fed2e = 0xcb;
    *(uint8_t*)0x7fff001fed2d = 0x20;
    *(uint8_t*)0x7fff001fed2c = 0xe9;
    *(uint8_t*)0x7fff001fed2b = 0xeb;
    *(uint8_t*)0x7fff001fed2a = 0x6c;
    *(uint8_t*)0x7fff001fed29 = 0x18;
    *(uint64_t*)0x7fff001fed28 = v5224;

    // 0x1807141f8: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint8_t*)0x7fff001feca8 = 0xff;
    *(uint128_t*)0x7fff001feca0 = 0xffffffffffffffffa06a065207844980;

    // 0x180714204: mov qword ptr [rdx + rcx], rbx
    *(uint64_t*)0x7fff001feca0 = v5262;

    // 0x18071421f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4ccbe423838c598f;

    // 0x18071425a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xa0;
    *(uint8_t*)0x7fff001fed36 = 0x95;
    *(uint8_t*)0x7fff001fed35 = 0xfd;
    *(uint8_t*)0x7fff001fed34 = 0xb1;
    *(uint8_t*)0x7fff001fed33 = 0xb7;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v5355;

    // 0x180714269: mov qword ptr [r11 + rcx], rbx
    *(uint64_t*)0x7fff001feca0 = v5370;

    // 0x180714292: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9e507df67c61928;

    // 0x18071429a: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1807142d1: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x5f;
    *(uint8_t*)0x7fff001fede6 = 0x8a;
    *(uint8_t*)0x7fff001fede5 = 0x7d;
    *(uint8_t*)0x7fff001fede4 = 0x90;
    *(uint8_t*)0x7fff001fede3 = 0xc7;
    *(uint8_t*)0x7fff001fede2 = 0xa5;
    *(uint8_t*)0x7fff001fede1 = 0x28;
    *(uint64_t*)0x7fff001fede0 = v5489;

    // 0x180714324: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x8f;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0x59;
    *(uint8_t*)0x7fff001fedcc = 0x6;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0x8e;
    *(uint8_t*)0x7fff001fedc9 = 0x72;
    *(uint64_t*)0x7fff001fedc8 = v5619;

    // 0x180714375: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5706;

    // 0x18071437f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5617;

    // 0x18071438a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5724;

    // 0x180714391: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t215;
    *(uint8_t*)0x7fff001fedd6 = t216;
    *(uint8_t*)0x7fff001fedd5 = t217;
    *(uint8_t*)0x7fff001fedd4 = t218;
    *(uint8_t*)0x7fff001fedd3 = t219;
    *(uint8_t*)0x7fff001fedd2 = t220;
    *(uint8_t*)0x7fff001fedd1 = t221;
    *(uint64_t*)0x7fff001fedd0 = v5761;

    // 0x1807143dd: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t222;
    *(uint8_t*)0x7fff001fedde = t223;
    *(uint8_t*)0x7fff001feddd = t224;
    *(uint8_t*)0x7fff001feddc = t225;
    *(uint8_t*)0x7fff001feddb = t226;
    *(uint8_t*)0x7fff001fedda = t227;
    *(uint8_t*)0x7fff001fedd9 = t228;
    *(uint64_t*)0x7fff001fedd8 = v5843;

    // 0x18071448d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t229;
    *(uint8_t*)0x7fff001fee1e = t230;
    *(uint8_t*)0x7fff001fee1d = t231;
    *(uint8_t*)0x7fff001fee1c = t232;
    *(uint8_t*)0x7fff001fee1b = t115;
    *(uint8_t*)0x7fff001fee1a = t116;
    *(uint8_t*)0x7fff001fee19 = t117;
    *(uint64_t*)0x7fff001fee18 = v6066;

    // 0x1807144c1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5944;

    // 0x18071454a: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xfcfcb400;

    // 0x180714551: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xf9efe67b;

    // 0x180714588: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xffbcbce7;

    // 0x180714594: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x1371a3ed;

    // 0x1807145f3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
    *(uint64_t*)0x7fff001fee20 = v6603;

    // 0x180714629: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t240;
    *(uint8_t*)0x7fff001fedb6 = t241;
    *(uint8_t*)0x7fff001fedb5 = t242;
    *(uint8_t*)0x7fff001fedb4 = t243;
    *(uint8_t*)0x7fff001fedb3 = t244;
    *(uint8_t*)0x7fff001fedb2 = t245;
    *(uint8_t*)0x7fff001fedb1 = t246;
    *(uint64_t*)0x7fff001fedb0 = v6664;

    // 0x180714630: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t247;
    *(uint8_t*)0x7fff001fedbe = t248;
    *(uint8_t*)0x7fff001fedbd = t249;
    *(uint8_t*)0x7fff001fedbc = t250;
    *(uint8_t*)0x7fff001fedbb = t251;
    *(uint8_t*)0x7fff001fedba = t252;
    *(uint8_t*)0x7fff001fedb9 = t253;
    *(uint64_t*)0x7fff001fedb8 = v6683;

    // 0x18071469e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807146ea: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807146f2: cmp esi, edx
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x1807147a1: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xfff7e800;

    // 0x1807147a8: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x460cb9;

    // 0x1807147c3: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001feca7 = 0x5f;
    *(uint8_t*)0x7fff001feca6 = 0x8a;
    *(uint8_t*)0x7fff001feca5 = 0x7d;
    *(uint8_t*)0x7fff001feca4 = 0x90;
    *(uint8_t*)0x7fff001feca3 = 0xc7;
    *(uint8_t*)0x7fff001feca2 = 0xa5;
    *(uint8_t*)0x7fff001feca1 = 0x28;
    *(uint64_t*)0x7fff001feca0 = v7248;

    // 0x1807147f9: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xfedaeff8;

    // 0x180714809: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x6daeff8;

    // 0x18071481d: cmp edx, esi
    *(bytes<0>*)<sym> = 0x69389c6;

    // 0x18071482a: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = 0x8f;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0x59;
    *(uint8_t*)0x7fff001fee44 = 0x6;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x72;
    *(uint64_t*)0x7fff001fee40 = v7426;

    // 0x180714831: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v7439;

    // 0x180714839: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t261;
    *(uint8_t*)0x7fff001fee7e = t262;
    *(uint8_t*)0x7fff001fee7d = t263;
    *(uint8_t*)0x7fff001fee7c = t264;
    *(uint8_t*)0x7fff001fee7b = t265;
    *(uint8_t*)0x7fff001fee7a = t266;
    *(uint8_t*)0x7fff001fee79 = t267;
    *(uint64_t*)0x7fff001fee78 = v7452;

    // 0x180714841: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t115;
    *(uint8_t*)0x7fff001feeba = t116;
    *(uint8_t*)0x7fff001feeb9 = t117;
    *(uint64_t*)0x7fff001feeb8 = v7465;

    // 0x180714849: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t272;
    *(uint8_t*)0x7fff001feec6 = t273;
    *(uint8_t*)0x7fff001feec5 = t274;
    *(uint8_t*)0x7fff001feec4 = t275;
    *(uint8_t*)0x7fff001feec3 = t276;
    *(uint8_t*)0x7fff001feec2 = t277;
    *(uint8_t*)0x7fff001feec1 = t278;
    *(uint64_t*)0x7fff001feec0 = v7478;

    // 0x180714854: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t279;
    *(uint8_t*)0x7fff001fef0e = t280;
    *(uint8_t*)0x7fff001fef0d = t281;
    *(uint8_t*)0x7fff001fef0c = t282;
    *(uint8_t*)0x7fff001fef0b = t283;
    *(uint8_t*)0x7fff001fef0a = t284;
    *(uint8_t*)0x7fff001fef09 = t285;
    *(uint64_t*)0x7fff001fef08 = v7491;

    // 0x18071485f: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
    *(uint64_t*)0x7fff001fef60 = v7504;

    // 0x180714866: mov qword ptr [r10 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t293;
    *(uint8_t*)0x7fff001fef7e = t294;
    *(uint8_t*)0x7fff001fef7d = t295;
    *(uint8_t*)0x7fff001fef7c = t296;
    *(uint8_t*)0x7fff001fef7b = t297;
    *(uint8_t*)0x7fff001fef7a = t298;
    *(uint8_t*)0x7fff001fef79 = t299;
    *(uint64_t*)0x7fff001fef78 = v6723;

    // 0x18071496f: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xff;
    *(uint8_t*)0x7fff001fefb6 = 0xb0;
    *(uint8_t*)0x7fff001fefb5 = 0x49;
    *(uint8_t*)0x7fff001fefb4 = 0x2e;
    *(uint8_t*)0x7fff001fefb3 = 0x53;
    *(uint8_t*)0x7fff001fefb2 = 0xcb;
    *(uint8_t*)0x7fff001fefb1 = 0x40;
    *(uint64_t*)0x7fff001fefb0 = v7782;

    // 0x1807149a5: mov qword ptr [r10 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7893;

    // 0x1807149ac: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7885;

    // 0x180714a00: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8d;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0xda;
    *(uint8_t*)0x7fff001fefdc = 0xd8;
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v7985;

    // 0x180714a14: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x29;
    *(uint8_t*)0x7fff001fefe6 = 0x10;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint8_t*)0x7fff001fefe4 = 0x46;
    *(uint8_t*)0x7fff001fefe3 = 0xc2;
    *(uint8_t*)0x7fff001fefe2 = 0x5d;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v8006;

    // 0x1803b3538: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803b353d;

    // 0x1803b3545: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803b3547;

    // 0xffb0492e53cb8627: add byte ptr [rax], al
    *(uint8_t*)0xffb0492e53cb40b9 = 0xf8;
```
