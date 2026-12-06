# Devirtualized pseudocode — chain driver_1403fef7a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fef7a` |
| seed | `0xd84dcf81e120462e` |
| insns_emulated | `4000` |
| expected_insns | `830` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df89c7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 7171 |
| stmts after lifting | 7965 |
| constant-only writes before fold | 7332 |
| constant-only writes after fold  | 7332 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 6761 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x1403374a0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df89c9
```

## CSE common sub-expressions

```
    t1 = (v3423 - v3475)
    t2 = (v3990 ^ v3988)
    t3 = (v3994 * v3988)
    t4 = (v4005 >> 0x3c)
    t5 = (v4014 >> 0x20)
    t6 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
    t7 = (v4023 ^ v4001)
    t8 = (v4039 ^ v4037)
    t9 = (v4041 * v4037)
   t10 = (v4052 >> 0x3c)
   t11 = (v4061 >> 0x20)
   t12 = (v4063 >> (zext<64>(extract<7:0>(v4054)) & 0x3f))
   t13 = (v4030 * v3988)
   t14 = (v4070 ^ v4048)
   t15 = (v4081 * v4037)
   t16 = (v4077 ^ v4088)
   t17 = (v4101 ^ v4099)
   t18 = (v4103 * v4099)
   t19 = (v4114 >> 0x3c)
   t20 = (v4123 >> 0x20)
   t21 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t22 = (v4139 ^ v4092)
   t23 = (v4132 ^ v4110)
   t24 = (v4148 * v4099)
   t25 = (v4155 ^ v4088)
   t26 = (v4166 ^ v4159)
   t27 = (v4168 | v4141)
   t28 = concat(extract<63:8>(v4215), ((v4220 == 1) ? 0x1 : 0x0))
   t29 = (v4226 ^ v4224)
   t30 = (v4241 * v4224)
   t31 = (v4252 >> 0x3c)
   t32 = (v4261 >> 0x20)
   t33 = (v4263 >> (zext<64>(extract<7:0>(v4254)) & 0x3f))
   t34 = (v4270 ^ v4248)
   t35 = (v4348 * v4224)
   t36 = (v4355 ^ v4088)
   t37 = concat(0x0, ((v4383 == 1) ? 0x1 : 0x0))
   t38 = (v4423 ^ v4421)
   t39 = (v4425 * v4421)
   t40 = (v4436 >> 0x3c)
   t41 = (v4445 >> 0x20)
   t42 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
   t43 = (v4454 ^ v4432)
   t44 = (v4461 * v4421)
   t45 = (v4468 ^ v4088)
   t46 = (v4508 + v4500)
   t47 = (v4543 * v4318)
   t48 = zext<?>(v4649)
   t49 = zext<?>(v4652)
   t50 = zext<?>(v4660)
   t51 = zext<?>(v4663)
   t52 = (v4691 >> 0x18)
   t53 = zext<?>(v4700)
   t54 = zext<?>(v4703)
   t55 = zext<?>(v4736)
   t56 = zext<?>(v4745)
   t57 = (v4737 << 0x18)
   t58 = (v4664 | v4753)
   t59 = (v4643 >> 0x30)
   t60 = zext<?>(v4783)
   t61 = (v4847 & v4760)
   t62 = (v4839 << 0x30)
   t63 = (v4849 | v4856)
   t64 = (v4872 ^ v4870)
   t65 = (v4874 * v4870)
   t66 = (v4885 >> 0x3c)
   t67 = (v4894 >> 0x20)
   t68 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t69 = (v4903 ^ v4881)
   t70 = (v4910 * v4870)
   t71 = (v4923 ^ v4921)
   t72 = (v4925 * v4921)
   t73 = (v4936 >> 0x3c)
   t74 = (v4945 >> 0x20)
   t75 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t76 = (v4954 ^ v4932)
   t77 = (v4961 * v4921)
   t78 = (v4968 ^ v4917)
   t79 = (v4979 ^ v4972)
   t80 = (v5003 ^ v5001)
   t81 = (v5005 * v5001)
   t82 = (v5016 >> 0x3c)
   t83 = (v5025 >> 0x20)
   t84 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t85 = (v5034 ^ v5012)
   t86 = (v5041 * v5001)
   t87 = (v5048 ^ v4917)
   t88 = (v5059 ^ v5052)
   t89 = (v5079 | v5061)
   t90 = concat(0x0, ((v5086 == 1) ? 0x1 : 0x0))
   t91 = (v5092 ^ v5090)
   t92 = (v5094 * v5090)
   t93 = (v5105 >> 0x3c)
   t94 = (v5114 >> 0x20)
   t95 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
   t96 = (v5123 ^ v5101)
   t97 = (v5130 * v5090)
   t98 = (v5137 ^ v4917)
   t99 = (v5157 ^ v5150)
  t100 = concat(0x0, ((v5171 == 1) ? 0x1 : 0x0))
  t101 = (v4863 ^ v5186)
  t102 = (v5188 * v5186)
  t103 = (v5199 >> 0x3c)
  t104 = (v5208 >> 0x20)
  t105 = (v5210 >> (zext<64>(extract<7:0>(v5201)) & 0x3f))
  t106 = (v5217 ^ v5195)
  t107 = (v5233 * v5186)
  t108 = (v5240 ^ v4917)
  t109 = (v5322 + v5272)
  t110 = (v4290 - v5785)
  t111 = (v5793 + v5801)
  t112 = (v6115 - v6070)
  t113 = (v6125 + v6070)
  t114 = (v6137 | v5061)
  t115 = (v6148 - v6146)
  t116 = (v6139 | v4981)
  t117 = concat(extract<63:8>(v6158), ((v6163 == 0) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v6158), (((v6163 == 0) ? 0x1 : 0x0) | 0x1))
  t119 = zext<?>(v6210)
  t120 = (v6487 - v6485)
  t121 = (v6497 + v6489)
  t122 = (v6563 - v6541)
  t123 = (v6581 + v6573)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v3992)
  t209 = extract<55:48>(v3992)
  t210 = extract<47:40>(v3992)
  t211 = extract<39:32>(v3992)
  t212 = extract<31:24>(v3992)
  t213 = extract<23:16>(v3992)
  t214 = extract<15:8>(v3992)
  t215 = extract<63:56>(v4305)
  t216 = extract<55:48>(v4305)
  t217 = extract<47:40>(v4305)
  t218 = extract<39:32>(v4305)
  t219 = extract<31:24>(v4305)
  t220 = extract<23:16>(v4305)
  t221 = extract<15:8>(v4305)
  t222 = extract<63:56>(v4318)
  t223 = extract<55:48>(v4318)
  t224 = extract<47:40>(v4318)
  t225 = extract<39:32>(v4318)
  t226 = extract<31:24>(v4318)
  t227 = extract<23:16>(v4318)
  t228 = extract<15:8>(v4318)
  t229 = (v4368 - v4375)
  t230 = extract<63:56>(v4472)
  t231 = extract<55:48>(v4472)
  t232 = extract<47:40>(v4472)
  t233 = extract<39:32>(v4472)
  t234 = extract<31:24>(v4472)
  t235 = extract<23:16>(v4472)
  t236 = extract<15:8>(v4472)
  t237 = extract<31:0>(v4643)
  t238 = (v4649 & 0xffffff)
  t239 = (v4660 & 0xffffff)
  t240 = extract<31:0>(v4693)
  t241 = (v4700 & 0xffffff)
  t242 = (0xffffff & v4736)
  t243 = extract<31:0>(v4776)
  t244 = extract<63:56>(v4981)
  t245 = extract<55:48>(v4981)
  t246 = extract<47:40>(v4981)
  t247 = extract<39:32>(v4981)
  t248 = extract<31:24>(v4981)
  t249 = extract<23:16>(v4981)
  t250 = extract<15:8>(v4981)
  t251 = extract<63:56>(v5061)
  t252 = extract<55:48>(v5061)
  t253 = extract<47:40>(v5061)
  t254 = extract<39:32>(v5061)
  t255 = extract<31:24>(v5061)
  t256 = extract<23:16>(v5061)
  t257 = extract<15:8>(v5061)
  t258 = extract<63:56>(v5166)
  t259 = extract<55:48>(v5166)
  t260 = extract<47:40>(v5166)
  t261 = extract<39:32>(v5166)
  t262 = extract<31:24>(v5166)
  t263 = extract<23:16>(v5166)
  t264 = extract<15:8>(v5166)
  t265 = extract<63:56>(v5244)
  t266 = extract<55:48>(v5244)
  t267 = extract<47:40>(v5244)
  t268 = extract<39:32>(v5244)
  t269 = extract<31:24>(v5244)
  t270 = extract<23:16>(v5244)
  t271 = extract<15:8>(v5244)
  t272 = extract<63:56>(v6129)
  t273 = extract<55:48>(v6129)
  t274 = extract<47:40>(v6129)
  t275 = extract<39:32>(v6129)
  t276 = extract<31:24>(v6129)
  t277 = extract<23:16>(v6129)
  t278 = extract<15:8>(v6129)
  t279 = (((v6163 == 0) ? 0x1 : 0x0) | 0x1)
  t280 = zext<?>(v6209)
  t281 = extract<63:56>(v6233)
  t282 = extract<55:48>(v6233)
  t283 = extract<47:40>(v6233)
  t284 = extract<39:32>(v6233)
  t285 = extract<31:24>(v6233)
  t286 = extract<23:16>(v6233)
  t287 = extract<15:8>(v6233)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424c8a5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425419b1: mov rbp, rsp
    rbp = v2770;

    // 0x1425419bb: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1425419c7: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1425419cf: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142541a34: add rdi, rax
    rdi = v2889;

    // 0x142541a44: mov rdx, r15
    rdx = v2805;

    // 0x142541a63: mov r11, rdi
    r11 = v2991;

    // 0x142541a6a: add r11, rsi
    r11 = v2962;

    // 0x142541a78: mov rsi, r12
    rsi = v3023;

    // 0x142541a7f: add rsi, r11
    rsi = v3004;

    // 0x142541a8f: mov r14, rsi
    r14 = v3036;

    // 0x142541ac3: mov r10, r14
    r10 = v3055;

    // 0x142541b12: mov r15, qword ptr [rbp - 0x58]
    r15 = v2805;

    // 0x142541b16: mov rax, r15
    rax = v3261;

    // 0x142541b6a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x142541b6e: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x142541b99: sub rcx, rdi
    rcx = t1;

    // 0x142541b9c: mov r13, qword ptr [rbp - 0x30]
    r13 = v2876;

    // 0x142541ba4: mov r8, rcx
    r8 = v3487;

    // 0x142541bb5: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x142541bd2: mov rbx, rdx
    rbx = v3537;

    // 0x142541be6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2792;

    // 0x142541bf0: sub rcx, r8
    rcx = v3571;

    // 0x142541c00: mov rdi, rax
    rdi = v3589;

    // 0x142541c0d: mov rdx, r15
    rdx = v3261;

    // 0x142541c10: xor rdx, rax
    rdx = v3599;

    // 0x142541c17: mov rcx, rdx
    rcx = v3610;

    // 0x142541c1e: mov r8, rdx
    r8 = v3610;

    // 0x142541c35: mov r9, r15
    r9 = v3261;

    // 0x142541c38: xor r9, rdx
    r9 = v3646;

    // 0x142541c3f: mov rcx, r9
    rcx = v3657;

    // 0x142541c46: mov r10, r9
    r10 = v3657;

    // 0x142541c5b: mov r11, r10
    r11 = v3697;

    // 0x142541c68: mov rdx, r15
    rdx = v3261;

    // 0x142541c6b: xor rdx, rax
    rdx = v3703;

    // 0x142541c72: mov rcx, rdx
    rcx = v3714;

    // 0x142541c79: mov r9, rdx
    r9 = v3714;

    // 0x142541ca4: mov r9, r15
    r9 = v3261;

    // 0x142541ca7: xor r9, rax
    r9 = v3770;

    // 0x142541cae: mov rcx, r9
    rcx = v3781;

    // 0x142541cb5: mov r10, r9
    r10 = v3781;

    // 0x142541d07: xor r15, rdx
    r15 = v3896;

    // 0x142541d0e: mov rcx, r15
    rcx = v3905;

    // 0x142541d15: mov r11, r15
    r11 = v3905;

    // 0x142541d40: mov rbx, rcx
    rbx = v3966;

    // 0x142541d47: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x142541d55: mov r8, rax
    r8 = v3986;

    // 0x142541d58: mov r14, rax
    r14 = v3986;

    // 0x142541d5b: xor r8, rdx
    r8 = t2;

    // 0x142541d5e: imul r8, rdx
    r8 = t3;

    // 0x142541d62: mov rcx, r8
    rcx = v4001;

    // 0x142541d65: shr rcx, 0x3c
    rcx = t4;

    // 0x142541d69: mov rax, r8
    rax = v4001;

    // 0x142541d6c: shr rax, 0x20
    rax = t5;

    // 0x142541d70: shr rax, cl
    rax = t6;

    // 0x142541d73: xor rax, r8
    rax = t7;

    // 0x142541d80: mov r11, r14
    r11 = v3992;

    // 0x142541d83: xor r11, r9
    r11 = t8;

    // 0x142541d86: imul r11, r9
    r11 = t9;

    // 0x142541d8a: mov rcx, r11
    rcx = v4048;

    // 0x142541d8d: shr rcx, 0x3c
    rcx = t10;

    // 0x142541d91: mov r8, r11
    r8 = v4048;

    // 0x142541d94: shr r8, 0x20
    r8 = t11;

    // 0x142541d98: shr r8, cl
    r8 = t12;

    // 0x142541d9b: imul rax, rdx
    rax = t13;

    // 0x142541d9f: xor r8, r11
    r8 = t14;

    // 0x142541da2: imul r8, r9
    r8 = t15;

    // 0x142541da6: xor rax, r8
    rax = t16;

    // 0x142541db3: mov r9, r14
    r9 = v3992;

    // 0x142541db6: xor r9, rdx
    r9 = t17;

    // 0x142541db9: imul r9, rdx
    r9 = t18;

    // 0x142541dbd: mov rcx, r9
    rcx = v4110;

    // 0x142541dc0: shr rcx, 0x3c
    rcx = t19;

    // 0x142541dc4: mov r11, r9
    r11 = v4110;

    // 0x142541dc7: shr r11, 0x20
    r11 = t20;

    // 0x142541dcb: shr r11, cl
    r11 = t21;

    // 0x142541dd8: xor rcx, rax
    rcx = t22;

    // 0x142541ddb: xor r11, r9
    r11 = t23;

    // 0x142541dde: imul r11, rdx
    r11 = t24;

    // 0x142541de2: xor r11, r8
    r11 = t25;

    // 0x142541def: xor rax, r11
    rax = t26;

    // 0x142541df9: mov r15, r13
    r15 = v3485;

    // 0x142541e0d: sub rbx, r10
    rbx = v4201;

    // 0x142541e14: or rax, rcx
    rax = t27;

    // 0x142541e17: sete al
    rax = t28;

    // 0x142541e24: mov r11, r14
    r11 = v3992;

    // 0x142541e27: mov r13, r14
    r13 = v3992;

    // 0x142541e31: xor r11, rdx
    r11 = t29;

    // 0x142541e34: imul r11, rdx
    r11 = t30;

    // 0x142541e38: mov rcx, r11
    rcx = v4248;

    // 0x142541e3b: shr rcx, 0x3c
    rcx = t31;

    // 0x142541e3f: mov r14, r11
    r14 = v4248;

    // 0x142541e42: shr r14, 0x20
    r14 = t32;

    // 0x142541e46: shr r14, cl
    r14 = t33;

    // 0x142541e49: mov r9, qword ptr [rsi]
    r9 = v2710;

    // 0x142541e50: mov r9, qword ptr [rsi + 8]
    r9 = v2048;

    // 0x142541e54: mov r12, qword ptr [rsi + 0xc0]
    r12 = v2390;

    // 0x142541e5f: mov r12, qword ptr [rsi + 0xe8]
    r12 = v2051;

    // 0x142541e6d: mov r12, qword ptr [rsi + 0x100]
    r12 = v2055;

    // 0x142541e85: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3457;

    // 0x142541e89: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2921;

    // 0x142541e91: xor r14, r11
    r14 = t34;

    // 0x142541e94: imul r14, rdx
    r14 = t35;

    // 0x142541e9d: xor r14, r8
    r14 = t36;

    // 0x142541eb1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3487;

    // 0x142541eb5: lea rax, [rdx + rax]
    rax = v4385;

    // 0x142541eb9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3837;

    // 0x142541ec6: sete dl
    rdx = t37;

    // 0x142541ece: mov rsi, rdx
    rsi = v4401;

    // 0x142541edf: mov rdx, r13
    rdx = v4228;

    // 0x142541ee2: xor rdx, rax
    rdx = t38;

    // 0x142541ee5: imul rdx, rax
    rdx = t39;

    // 0x142541ee9: mov rcx, rdx
    rcx = v4432;

    // 0x142541eec: shr rcx, 0x3c
    rcx = t40;

    // 0x142541ef0: mov rdi, rdx
    rdi = v4432;

    // 0x142541ef3: shr rdi, 0x20
    rdi = t41;

    // 0x142541ef7: shr rdi, cl
    rdi = t42;

    // 0x142541efa: xor rdi, rdx
    rdi = t43;

    // 0x142541efd: imul rdi, rax
    rdi = t44;

    // 0x142541f01: xor rdi, r8
    rdi = t45;

    // 0x142541f08: add rbx, r10
    rbx = v4175;

    // 0x142541f0b: mov rax, rdi
    rax = v4472;

    // 0x142541f0e: sub rax, rbx
    rax = v4498;

    // 0x142541f1b: add r13, rax
    r13 = t46;

    // 0x142541f22: add r13, rbx
    r13 = v4490;

    // 0x142541f2f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x142541f54: sub rsi, r13
    rsi = v4569;

    // 0x142541f5f: mov r15, qword ptr [rbp - 0x38]
    r15 = v3537;

    // 0x142541f7b: sub r14, rax
    r14 = v4616;

    // 0x142541f8c: imul rcx, r12
    rcx = t47;

    // 0x142541f95: mov r8d, ecx
    r8 = t48;

    // 0x142541f98: and r8d, edx
    r8 = t49;

    // 0x142541f9b: lea esi, [rcx + r11]
    rsi = t50;

    // 0x142541f9f: and esi, edx
    rsi = t51;

    // 0x142541fa1: mov rdi, r11
    rdi = v4393;

    // 0x142541faf: mov r12, rcx
    r12 = v4643;

    // 0x142541fb2: shr r12, 0x18
    r12 = t52;

    // 0x142541fb6: mov eax, r12d
    rax = t53;

    // 0x142541fb9: and eax, edx
    rax = t54;

    // 0x142541fc5: add r12d, edi
    r12 = t55;

    // 0x142541fc8: and edx, r12d
    rdx = t56;

    // 0x142541fcb: shl r12, 0x18
    r12 = t57;

    // 0x142541fcf: or rsi, r12
    rsi = t58;

    // 0x142541fd2: mov r8, r11
    r8 = v4393;

    // 0x142541fd9: shr rcx, 0x30
    rcx = t59;

    // 0x142541fdd: add ecx, r8d
    rcx = t60;

    // 0x142541ff9: add eax, ecx
    rax = t60;

    // 0x142542005: and rdx, rsi
    rdx = t61;

    // 0x142542008: shl rax, 0x30
    rax = t62;

    // 0x14254200c: or rdx, rax
    rdx = t63;

    // 0x142542019: mov rdi, rdx
    rdi = v4863;

    // 0x14254201c: xor rdi, rax
    rdi = t64;

    // 0x14254201f: imul rdi, rax
    rdi = t65;

    // 0x142542023: mov rcx, rdi
    rcx = v4881;

    // 0x142542026: shr rcx, 0x3c
    rcx = t66;

    // 0x14254202a: mov rsi, rdi
    rsi = v4881;

    // 0x14254202d: shr rsi, 0x20
    rsi = t67;

    // 0x142542031: shr rsi, cl
    rsi = t68;

    // 0x142542034: xor rsi, rdi
    rsi = t69;

    // 0x142542037: imul rsi, rax
    rsi = t70;

    // 0x142542045: mov rdi, rdx
    rdi = v4863;

    // 0x142542048: xor rdi, rax
    rdi = t71;

    // 0x14254204b: imul rdi, rax
    rdi = t72;

    // 0x14254204f: mov rcx, rdi
    rcx = v4932;

    // 0x142542052: shr rcx, 0x3c
    rcx = t73;

    // 0x142542056: mov r8, rdi
    r8 = v4932;

    // 0x142542059: shr r8, 0x20
    r8 = t74;

    // 0x14254205d: shr r8, cl
    r8 = t75;

    // 0x142542060: xor r8, rdi
    r8 = t76;

    // 0x142542063: imul r8, rax
    r8 = t77;

    // 0x142542067: xor r8, rsi
    r8 = t78;

    // 0x142542074: xor rax, r8
    rax = t79;

    // 0x142542077: mov r10, rax
    r10 = v4981;

    // 0x14254208b: mov rdi, rdx
    rdi = v4863;

    // 0x14254208e: xor rdi, rax
    rdi = t80;

    // 0x142542091: imul rdi, rax
    rdi = t81;

    // 0x142542095: mov rcx, rdi
    rcx = v5012;

    // 0x142542098: shr rcx, 0x3c
    rcx = t82;

    // 0x14254209c: mov r8, rdi
    r8 = v5012;

    // 0x14254209f: shr r8, 0x20
    r8 = t83;

    // 0x1425420a3: shr r8, cl
    r8 = t84;

    // 0x1425420a6: xor r8, rdi
    r8 = t85;

    // 0x1425420a9: imul r8, rax
    r8 = t86;

    // 0x1425420ad: xor r8, rsi
    r8 = t87;

    // 0x1425420ba: xor rcx, r8
    rcx = t88;

    // 0x1425420c4: mov rax, r10
    rax = v4988;

    // 0x1425420c7: or rax, rcx
    rax = t89;

    // 0x1425420ca: sete bl
    rbx = t90;

    // 0x1425420d7: mov rdi, rdx
    rdi = v4863;

    // 0x1425420da: xor rdi, rax
    rdi = t91;

    // 0x1425420dd: imul rdi, rax
    rdi = t92;

    // 0x1425420e1: mov rcx, rdi
    rcx = v5101;

    // 0x1425420e4: shr rcx, 0x3c
    rcx = t93;

    // 0x1425420e8: mov r8, rdi
    r8 = v5101;

    // 0x1425420eb: shr r8, 0x20
    r8 = t94;

    // 0x1425420ef: shr r8, cl
    r8 = t95;

    // 0x1425420f2: xor r8, rdi
    r8 = t96;

    // 0x1425420f5: imul r8, rax
    r8 = t97;

    // 0x1425420fc: mov r10, r15
    r10 = v4594;

    // 0x1425420ff: xor r8, rsi
    r8 = t98;

    // 0x14254210f: xor rcx, r8
    rcx = t99;

    // 0x142542119: sete r12b
    r12 = t100;

    // 0x142542127: xor rdx, rax
    rdx = t101;

    // 0x14254212a: imul rdx, rax
    rdx = t102;

    // 0x14254212e: mov rcx, rdx
    rcx = v5195;

    // 0x142542131: shr rcx, 0x3c
    rcx = t103;

    // 0x142542135: mov r8, rdx
    r8 = v5195;

    // 0x142542138: shr r8, 0x20
    r8 = t104;

    // 0x14254213c: shr r8, cl
    r8 = t105;

    // 0x142542145: xor r8, rdx
    r8 = t106;

    // 0x142542148: imul r8, rax
    r8 = t107;

    // 0x14254214c: xor r8, rsi
    r8 = t108;

    // 0x142542156: mov rdx, r8
    rdx = v5244;

    // 0x142542159: sub rdx, qword ptr [rbp - 0x88]
    rdx = v5262;

    // 0x142542160: sub rdx, r14
    rdx = v5264;

    // 0x14254216d: mov r11, qword ptr [rbp - 0x58]
    r11 = v2805;

    // 0x142542171: mov rbx, r11
    rbx = v5282;

    // 0x142542174: xor rbx, rdi
    rbx = v5280;

    // 0x14254217b: mov rcx, rbx
    rcx = v5293;

    // 0x142542182: mov rsi, rbx
    rsi = v5293;

    // 0x142542196: add r8, rdx
    r8 = t109;

    // 0x1425421aa: mov rdi, r11
    rdi = v5282;

    // 0x1425421ad: xor rdi, rdx
    rdi = v5343;

    // 0x1425421b4: mov rcx, rdi
    rcx = v5354;

    // 0x1425421bb: mov rbx, rdi
    rbx = v5354;

    // 0x1425421e6: mov rax, r11
    rax = v5282;

    // 0x1425421e9: xor rax, rdi
    rax = v5410;

    // 0x1425421f0: mov rcx, rax
    rcx = v5421;

    // 0x1425421f7: mov rbx, rax
    rbx = v5421;

    // 0x142542230: mov rbx, r11
    rbx = v5282;

    // 0x142542233: xor rbx, rax
    rbx = v5501;

    // 0x14254223a: mov rcx, rbx
    rcx = v5512;

    // 0x142542241: mov rdi, rbx
    rdi = v5512;

    // 0x14254226a: mov r10, rcx
    r10 = v5583;

    // 0x142542277: xor r11, rax
    r11 = v5587;

    // 0x14254227e: mov rcx, r11
    rcx = v5596;

    // 0x142542285: mov r15, r11
    r15 = v5596;

    // 0x14254228c: shr r15, cl
    r15 = v5611;

    // 0x14254229f: mov rax, r15
    rax = v5645;

    // 0x1425422a2: sub rax, r13
    rax = v5652;

    // 0x1425422a5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4579;

    // 0x1425422a9: sub rax, rcx
    rax = v5654;

    // 0x1425422ac: sub rax, r14
    rax = v5664;

    // 0x1425422af: sub rax, r8
    rax = v5672;

    // 0x1425422bf: add r13, qword ptr [rbp - 0x28]
    r13 = v4277;

    // 0x1425422c3: add r13, rcx
    r13 = v5698;

    // 0x1425422c6: add r13, r14
    r13 = v5706;

    // 0x1425422c9: add r13, r8
    r13 = v5714;

    // 0x1425422d0: mov r11, r10
    r11 = v5627;

    // 0x1425422e4: add r13, rdx
    r13 = v5749;

    // 0x1425422fd: sub r9, rax
    r9 = t110;

    // 0x14254230a: add r9, rdx
    r9 = t111;

    // 0x14254230d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4401;

    // 0x142542311: or rdi, qword ptr [rbp - 0x20]
    rdi = v4183;

    // 0x142542315: mov rsi, rdi
    rsi = v5813;

    // 0x142542318: or rsi, qword ptr [rbp - 0x30]
    rsi = v4551;

    // 0x142542320: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4393;

    // 0x142542327: mov r8, rbx
    r8 = v5833;

    // 0x14254232d: sub r8, rsi
    r8 = v5837;

    // 0x142542333: sub r9, rsi
    r9 = v5803;

    // 0x142542336: add rsi, rax
    rsi = v5785;

    // 0x142542339: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4626;

    // 0x142542344: sub r9, r8
    r9 = v5861;

    // 0x142542347: add rsi, r8
    rsi = v5869;

    // 0x142542357: or r12, r11
    r12 = v5734;

    // 0x14254235e: add rcx, r9
    rcx = v5901;

    // 0x142542361: mov rsi, rbx
    rsi = v5833;

    // 0x14254238d: mov r8, rax
    r8 = v5976;

    // 0x142542397: mov r8, rbx
    r8 = v5833;

    // 0x1425423c5: and rsi, r9
    rsi = v6045;

    // 0x1425423e0: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2846;

    // 0x1425423e7: mov r14, r10
    r14 = v5877;

    // 0x1425423ea: or r8, r10
    r8 = v6090;

    // 0x1425423f0: or r8, r12
    r8 = v6101;

    // 0x1425423f3: mov rax, qword ptr [rbp - 0xc8]
    rax = v3992;

    // 0x1425423fa: sub rax, rsi
    rax = t112;

    // 0x1425423fd: imul r8, rax
    r8 = v6117;

    // 0x142542401: add r8, rsi
    r8 = t113;

    // 0x142542404: mov rax, qword ptr [rbp - 0x90]
    rax = v5166;

    // 0x14254240b: or rax, qword ptr [rbp - 0xa0]
    rax = t114;

    // 0x142542412: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4305;

    // 0x142542419: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4318;

    // 0x142542420: sub rsi, rdx
    rsi = t115;

    // 0x142542423: or rax, qword ptr [rbp - 0xa8]
    rax = t116;

    // 0x14254242a: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x14254243c: setne al
    rax = t117;

    // 0x14254243f: or al, byte ptr [rbp - 1]
    rax = t118;

    // 0x142542442: movzx eax, al
    rax = t119;

    // 0x142542448: mov r9, qword ptr [rbp - 0x38]
    r9 = v5627;

    // 0x142542453: add rax, rdx
    rax = v6146;

    // 0x142542468: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x14254247e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3457;

    // 0x142542489: add rcx, rdi
    rcx = v6266;

    // 0x14254248c: mov r8, rbx
    r8 = v5833;

    // 0x142542492: mov r11, qword ptr [rbp - 0x30]
    r11 = v4551;

    // 0x1425424a0: add rcx, r8
    rcx = v6280;

    // 0x1425424a3: sub rax, r8
    rax = v6304;

    // 0x1425424a6: sub rsi, r8
    rsi = v6312;

    // 0x1425424a9: add r8, rdi
    r8 = v6276;

    // 0x1425424ac: sub rdx, r8
    rdx = v6268;

    // 0x1425424b3: add rcx, rax
    rcx = v6320;

    // 0x1425424b6: sub rsi, rax
    rsi = v6336;

    // 0x1425424b9: sub rdx, rax
    rdx = v6352;

    // 0x1425424c1: add rcx, rsi
    rcx = v6364;

    // 0x1425424c4: sub rdx, rsi
    rdx = v6380;

    // 0x1425424cb: mov r13, r9
    r13 = v6220;

    // 0x1425424ce: add rdx, rcx
    rdx = v6392;

    // 0x1425424e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4292;

    // 0x1425424ec: add rax, rcx
    rax = v6439;

    // 0x1425424ef: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3852;

    // 0x142542511: mov r12, qword ptr [rbp - 0x20]
    r12 = v4183;

    // 0x142542519: lea rdx, [r9 + rcx]
    rdx = v6449;

    // 0x14254251d: mov r8, qword ptr [rbp - 0x48]
    r8 = v4472;

    // 0x142542521: sub r8, rdx
    r8 = t120;

    // 0x14254252e: add rdi, r8
    rdi = t121;

    // 0x142542531: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4401;

    // 0x142542539: add rcx, rdi
    rcx = v6509;

    // 0x14254253c: add rdi, rdx
    rdi = v6485;

    // 0x14254253f: sub rsi, rcx
    rsi = v6461;

    // 0x142542546: add rdi, rsi
    rdi = v6521;

    // 0x14254255a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5244;

    // 0x142542561: sub r10, rdi
    r10 = t122;

    // 0x142542564: sub r10, rdx
    r10 = v6565;

    // 0x142542571: add r8, r10
    r8 = t123;

    // 0x142542577: mov r10, qword ptr [rbp - 0x10]
    r10 = v5226;

    // 0x14254257f: sub r15, rdx
    r15 = v6591;

    // 0x142542582: sub r15, r8
    r15 = v6605;

    // 0x142542596: add r9, rcx
    r9 = v6631;

    // 0x142542599: mov rcx, r9
    rcx = v6639;

    // 0x14254259c: add rcx, rsi
    rcx = v6647;

    // 0x14254259f: add rcx, rdx
    rcx = v6649;

    // 0x1425425a2: add rcx, r8
    rcx = v6657;

    // 0x1425425a5: mov rdx, rcx
    rdx = v6665;

    // 0x1425425b5: mov r15, r13
    r15 = v6412;

    // 0x1425425bc: add rcx, rdi
    rcx = v6677;

    // 0x1425425bf: mov r13, qword ptr [rbp - 0x60]
    r13 = v2673;

    // 0x1425425e3: add rdx, rcx
    rdx = v6718;

    // 0x1425425ea: sub rcx, rdx
    rcx = v6714;

    // 0x1425425f7: add rsi, rcx
    rsi = v6740;

    // 0x142542605: sub rcx, rsi
    rcx = v6732;

    // 0x142542612: add rdi, rcx
    rdi = v6770;

    // 0x142542619: sub rcx, rdi
    rcx = v6762;

    // 0x142542626: add r8, rcx
    r8 = v6792;

    // 0x14254262d: sub rcx, r8
    rcx = v6784;

    // 0x14254263a: add r9, rcx
    r9 = v6814;

    // 0x142542641: sub rcx, r9
    rcx = v6806;

    // 0x14254264e: add r10, rcx
    r10 = v6836;

    // 0x142542655: add rax, rdx
    rax = v6441;

    // 0x142542658: add rax, rsi
    rax = v6850;

    // 0x14254265b: add rax, rdi
    rax = v6858;

    // 0x14254265e: add rax, r8
    rax = v6866;

    // 0x142542661: add rax, r9
    rax = v6874;

    // 0x142542664: add rax, r10
    rax = v6882;

    // 0x142542678: mov r12, r13
    r12 = v6699;

    // 0x142542682: pop rbp
    rbp = v2057;

    // 0x14043f897: mov rsp, r12
    rsp = v6916;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5920;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6129;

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
    r9 = v6233;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6414;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043f8a7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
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
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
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
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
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

    // 0x1403fef91: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424c8a6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424c8a80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425419b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425419c3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1425419d7: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x33;
    *(uint8_t*)0x7fff001fede6 = 0xb0;
    *(uint8_t*)0x7fff001fede5 = 0x84;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0x33;
    *(uint8_t*)0x7fff001fede2 = 0xa9;
    *(uint8_t*)0x7fff001fede1 = 0x37;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1425419f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb7187ad489571425;

    // 0x1425419fb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2846;

    // 0x142541a0e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb7187ad489571426;

    // 0x142541a15: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2876;

    // 0x142541a37: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x142541a40: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x142541a51: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2962;

    // 0x142541a6d: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x142541ad6: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142541adc: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x142541b2c: cmp r11, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v3046;

    // 0x142541b34: cmp r11, r14
    *(bytes<0>*)<sym> = v3046;

    // 0x142541b49: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142541b58: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142541b62: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0xcfd47;

    // 0x142541b91: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xfe;
    *(uint8_t*)0x7fff001fedce = 0x35;
    *(uint8_t*)0x7fff001fedcd = 0x73;
    *(uint8_t*)0x7fff001fedcc = 0x3f;
    *(uint8_t*)0x7fff001fedcb = 0x51;
    *(uint8_t*)0x7fff001fedca = 0xdf;
    *(uint8_t*)0x7fff001fedc9 = 0x71;
    *(uint64_t*)0x7fff001fedc8 = v3457;

    // 0x142541ba7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3487;

    // 0x142541bb9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x93f66b5a7877f3a3;

    // 0x142541bbc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142541bcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x93f66b5a7877f3a4;

    // 0x142541bd5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3537;

    // 0x142541cda: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3837;

    // 0x142541ce1: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xf2;
    *(uint8_t*)0x7fff001fed5e = 0x74;
    *(uint8_t*)0x7fff001fed5d = 0x11;
    *(uint8_t*)0x7fff001fed5c = 0xc3;
    *(uint8_t*)0x7fff001fed5b = 0xb3;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xf1;
    *(uint64_t*)0x7fff001fed58 = v3852;

    // 0x142541d33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x215159264d9013a6;

    // 0x142541d43: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3966;

    // 0x142541dff: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4183;

    // 0x142541e2a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t208;
    *(uint8_t*)0x7fff001fed6e = t209;
    *(uint8_t*)0x7fff001fed6d = t210;
    *(uint8_t*)0x7fff001fed6c = t211;
    *(uint8_t*)0x7fff001fed6b = t212;
    *(uint8_t*)0x7fff001fed6a = t213;
    *(uint8_t*)0x7fff001fed69 = t214;
    *(uint64_t*)0x7fff001fed68 = v3992;

    // 0x142541e4c: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x75;
    *(uint8_t*)0x7fff001fee0e = 0x51;
    *(uint8_t*)0x7fff001fee0d = 0x8a;
    *(uint8_t*)0x7fff001fee0c = 0x87;
    *(uint8_t*)0x7fff001fee0b = 0xf8;
    *(uint8_t*)0x7fff001fee0a = 0x83;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4277;

    // 0x142541e5b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4292;

    // 0x142541e66: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t215;
    *(uint8_t*)0x7fff001fed66 = t216;
    *(uint8_t*)0x7fff001fed65 = t217;
    *(uint8_t*)0x7fff001fed64 = t218;
    *(uint8_t*)0x7fff001fed63 = t219;
    *(uint8_t*)0x7fff001fed62 = t220;
    *(uint8_t*)0x7fff001fed61 = t221;
    *(uint64_t*)0x7fff001fed60 = v4305;

    // 0x142541e74: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t222;
    *(uint8_t*)0x7fff001fed7e = t223;
    *(uint8_t*)0x7fff001fed7d = t224;
    *(uint8_t*)0x7fff001fed7c = t225;
    *(uint8_t*)0x7fff001fed7b = t226;
    *(uint8_t*)0x7fff001fed7a = t227;
    *(uint8_t*)0x7fff001fed79 = t228;
    *(uint64_t*)0x7fff001fed78 = v4318;

    // 0x142541e8d: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v4333;

    // 0x142541eaa: cmp r14, rax
    *(bytes<0>*)<sym> = t229;

    // 0x142541ed1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4401;

    // 0x142541f04: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t230;
    *(uint8_t*)0x7fff001fedee = t231;
    *(uint8_t*)0x7fff001feded = t232;
    *(uint8_t*)0x7fff001fedec = t233;
    *(uint8_t*)0x7fff001fedeb = t234;
    *(uint8_t*)0x7fff001fedea = t235;
    *(uint8_t*)0x7fff001fede9 = t236;
    *(uint64_t*)0x7fff001fede8 = v4472;

    // 0x142541f46: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4551;

    // 0x142541f5b: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4579;

    // 0x142541f6a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4603;

    // 0x142541f81: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4626;

    // 0x142541f95: mov r8d, ecx
    *(bytes<0>*)<sym> = t237;

    // 0x142541f98: and r8d, edx
    *(bytes<0>*)<sym> = t238;

    // 0x142541f9b: lea esi, [rcx + r11]
    *(bytes<0>*)<sym> = t237;

    // 0x142541f9f: and esi, edx
    *(bytes<0>*)<sym> = t239;

    // 0x142541fa4: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4393;

    // 0x142541fb6: mov eax, r12d
    *(bytes<0>*)<sym> = t240;

    // 0x142541fb9: and eax, edx
    *(bytes<0>*)<sym> = t241;

    // 0x142541fbd: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142541fc5: add r12d, edi
    *(bytes<0>*)<sym> = t240;

    // 0x142541fc8: and edx, r12d
    *(bytes<0>*)<sym> = t242;

    // 0x142541fdd: add ecx, r8d
    *(bytes<0>*)<sym> = t243;

    // 0x142541fe3: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142541feb: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14254207a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t244;
    *(uint8_t*)0x7fff001fed8e = t245;
    *(uint8_t*)0x7fff001fed8d = t246;
    *(uint8_t*)0x7fff001fed8c = t247;
    *(uint8_t*)0x7fff001fed8b = t248;
    *(uint8_t*)0x7fff001fed8a = t249;
    *(uint8_t*)0x7fff001fed89 = t250;
    *(uint64_t*)0x7fff001fed88 = v4981;

    // 0x1425420bd: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t251;
    *(uint8_t*)0x7fff001fed96 = t252;
    *(uint8_t*)0x7fff001fed95 = t253;
    *(uint8_t*)0x7fff001fed94 = t254;
    *(uint8_t*)0x7fff001fed93 = t255;
    *(uint8_t*)0x7fff001fed92 = t256;
    *(uint8_t*)0x7fff001fed91 = t257;
    *(uint64_t*)0x7fff001fed90 = v5061;

    // 0x142542112: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t258;
    *(uint8_t*)0x7fff001feda6 = t259;
    *(uint8_t*)0x7fff001feda5 = t260;
    *(uint8_t*)0x7fff001feda4 = t261;
    *(uint8_t*)0x7fff001feda3 = t262;
    *(uint8_t*)0x7fff001feda2 = t263;
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint64_t*)0x7fff001feda0 = v5166;

    // 0x14254214f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t265;
    *(uint8_t*)0x7fff001fed76 = t266;
    *(uint8_t*)0x7fff001fed75 = t267;
    *(uint8_t*)0x7fff001fed74 = t268;
    *(uint8_t*)0x7fff001fed73 = t269;
    *(uint8_t*)0x7fff001fed72 = t270;
    *(uint8_t*)0x7fff001fed71 = t271;
    *(uint64_t*)0x7fff001fed70 = v5244;

    // 0x14254221c: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5226;

    // 0x142542264: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x496a5d8b02da88df;

    // 0x1425422d3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5627;

    // 0x1425422e7: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x29;
    *(uint8_t*)0x7fff001fedf6 = 0xee;
    *(uint8_t*)0x7fff001fedf5 = 0xd2;
    *(uint8_t*)0x7fff001fedf4 = 0xf5;
    *(uint8_t*)0x7fff001fedf3 = 0xdb;
    *(uint8_t*)0x7fff001fedf2 = 0x21;
    *(uint8_t*)0x7fff001fedf1 = 0xa9;
    *(uint64_t*)0x7fff001fedf0 = v5757;

    // 0x14254237a: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425423a0: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425423a8: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14254242e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0xee;
    *(uint8_t*)0x7fff001fee45 = 0xd2;
    *(uint8_t*)0x7fff001fee44 = 0xf5;
    *(uint8_t*)0x7fff001fee43 = 0xdb;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0xa9;
    *(uint64_t*)0x7fff001fee40 = v5757;

    // 0x142542432: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x74;
    *(uint64_t*)0x7fff001fee48 = v5920;

    // 0x142542437: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
    *(uint64_t*)0x7fff001fee70 = v6129;

    // 0x142542442: movzx eax, al
    *(bytes<0>*)<sym> = t279;
    *(bytes<0>*)<sym> = t280;

    // 0x142542456: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v6233;

    // 0x1425424d1: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xfe;
    *(uint8_t*)0x7fff001fef36 = 0x35;
    *(uint8_t*)0x7fff001fef35 = 0x73;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint8_t*)0x7fff001fef33 = 0x51;
    *(uint8_t*)0x7fff001fef32 = 0xdf;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v6414;

    // 0x1425425c3: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xeb;
    *(uint8_t*)0x7fff001fefde = 0x58;
    *(uint8_t*)0x7fff001fefdd = 0x43;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0x11;
    *(uint8_t*)0x7fff001fefda = 0x84;
    *(uint8_t*)0x7fff001fefd9 = 0xeb;
    *(uint64_t*)0x7fff001fefd8 = v6691;

    // 0x14043f89a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14043f89f;

    // 0x14043f8a7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14043f8ab;

    // 0xfe35733f51df89c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = 0x5b;
```
