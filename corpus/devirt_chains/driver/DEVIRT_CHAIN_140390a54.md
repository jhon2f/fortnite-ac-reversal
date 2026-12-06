# Devirtualized pseudocode — chain driver_140390a54

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390a54` |
| seed | `0x9f642b69cadde212` |
| insns_emulated | `10000` |
| expected_insns | `872` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x46d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 798 |
| raw mem_writes | 19475 |
| stmts after lifting | 20273 |
| constant-only writes before fold | 19572 |
| constant-only writes after fold  | 19572 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 18921 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x46d6
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2792)
    t2 = (v4441 ^ v4439)
    t3 = (v4443 * v4439)
    t4 = (v4454 >> 0x3c)
    t5 = (v4463 >> 0x20)
    t6 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
    t7 = (v4472 ^ v4450)
    t8 = (v4500 ^ v4498)
    t9 = (v4502 * v4498)
   t10 = (v4513 >> 0x3c)
   t11 = (v4522 >> 0x20)
   t12 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t13 = (v4531 ^ v4509)
   t14 = (v4538 * v4498)
   t15 = (v4491 * v4439)
   t16 = (v4549 ^ v4545)
   t17 = (v4562 ^ v4560)
   t18 = (v4564 * v4560)
   t19 = (v4575 >> 0x3c)
   t20 = (v4584 >> 0x20)
   t21 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t22 = (v4600 + v4553)
   t23 = (v4593 ^ v4571)
   t24 = (v4610 * v4560)
   t25 = (v4617 ^ v4545)
   t26 = (v4630 ^ v4628)
   t27 = (v4632 * v4628)
   t28 = (v4643 >> 0x3c)
   t29 = (v4652 >> 0x20)
   t30 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t31 = (v4668 ^ v4621)
   t32 = (v4661 ^ v4639)
   t33 = (v4677 * v4628)
   t34 = (v4684 ^ v4545)
   t35 = (v4695 ^ v4688)
   t36 = (v4697 | v4670)
   t37 = concat(0x0, ((v4784 == 1) ? 0x1 : 0x0))
   t38 = (v4016 ^ v4788)
   t39 = (v4790 * v4788)
   t40 = (v4801 >> 0x3c)
   t41 = (v4810 >> 0x20)
   t42 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t43 = (v4819 ^ v4797)
   t44 = (v4837 * v4788)
   t45 = (v4844 ^ v4545)
   t46 = concat(0x0, ((v4863 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4869)
   t48 = (v4870 * v4602)
   t49 = (v5081 - v4881)
   t50 = (v5083 + 0x85fa8)
   t51 = (v5110 + v4881)
   t52 = (v5362 - v5354)
   t53 = (v5372 + v5364)
   t54 = (v5590 - v5426)
   t55 = (v5800 - v5426)
   t56 = (v5858 + v5810)
   t57 = (v5902 - v5426)
   t58 = (v5946 - v5894)
   t59 = (v5983 + v5975)
   t60 = (v5894 + v3873)
   t61 = (v6009 + v6001)
   t62 = (v6057 - v6055)
   t63 = -(v6055)
   t64 = (v6302 * v6055)
   t65 = (v7066 - v7076)
   t66 = (v7086 + v7078)
   t67 = (v7076 + v7102)
   t68 = (v7220 + v6036)
   t69 = extract<63:56>(v2048)
   t70 = extract<55:48>(v2048)
   t71 = extract<47:40>(v2048)
   t72 = extract<39:32>(v2048)
   t73 = extract<31:24>(v2048)
   t74 = extract<23:16>(v2048)
   t75 = extract<15:8>(v2048)
   t76 = extract<63:56>(v2050)
   t77 = extract<55:48>(v2050)
   t78 = extract<47:40>(v2050)
   t79 = extract<39:32>(v2050)
   t80 = extract<31:24>(v2050)
   t81 = extract<23:16>(v2050)
   t82 = extract<15:8>(v2050)
   t83 = extract<63:56>(v2054)
   t84 = extract<55:48>(v2054)
   t85 = extract<47:40>(v2054)
   t86 = extract<39:32>(v2054)
   t87 = extract<31:24>(v2054)
   t88 = extract<23:16>(v2054)
   t89 = extract<15:8>(v2054)
   t90 = extract<63:56>(v2058)
   t91 = extract<55:48>(v2058)
   t92 = extract<47:40>(v2058)
   t93 = extract<39:32>(v2058)
   t94 = extract<31:24>(v2058)
   t95 = extract<23:16>(v2058)
   t96 = extract<15:8>(v2058)
   t97 = extract<63:56>(v2056)
   t98 = extract<55:48>(v2056)
   t99 = extract<47:40>(v2056)
  t100 = extract<39:32>(v2056)
  t101 = extract<31:24>(v2056)
  t102 = extract<23:16>(v2056)
  t103 = extract<15:8>(v2056)
  t104 = extract<63:56>(v2051)
  t105 = extract<55:48>(v2051)
  t106 = extract<47:40>(v2051)
  t107 = extract<39:32>(v2051)
  t108 = extract<31:24>(v2051)
  t109 = extract<23:16>(v2051)
  t110 = extract<15:8>(v2051)
  t111 = extract<63:56>(v2053)
  t112 = extract<55:48>(v2053)
  t113 = extract<47:40>(v2053)
  t114 = extract<39:32>(v2053)
  t115 = extract<31:24>(v2053)
  t116 = extract<23:16>(v2053)
  t117 = extract<15:8>(v2053)
  t118 = extract<63:56>(v2055)
  t119 = extract<55:48>(v2055)
  t120 = extract<47:40>(v2055)
  t121 = extract<39:32>(v2055)
  t122 = extract<31:24>(v2055)
  t123 = extract<23:16>(v2055)
  t124 = extract<15:8>(v2055)
  t125 = extract<63:56>(v2057)
  t126 = extract<55:48>(v2057)
  t127 = extract<47:40>(v2057)
  t128 = extract<39:32>(v2057)
  t129 = extract<31:24>(v2057)
  t130 = extract<23:16>(v2057)
  t131 = extract<15:8>(v2057)
  t132 = extract<63:56>(v2403)
  t133 = extract<55:48>(v2403)
  t134 = extract<47:40>(v2403)
  t135 = extract<39:32>(v2403)
  t136 = extract<31:24>(v2403)
  t137 = extract<23:16>(v2403)
  t138 = extract<15:8>(v2403)
  t139 = extract<63:56>(v2059)
  t140 = extract<55:48>(v2059)
  t141 = extract<47:40>(v2059)
  t142 = extract<39:32>(v2059)
  t143 = extract<31:24>(v2059)
  t144 = extract<23:16>(v2059)
  t145 = extract<15:8>(v2059)
  t146 = extract<63:56>(v2049)
  t147 = extract<55:48>(v2049)
  t148 = extract<47:40>(v2049)
  t149 = extract<39:32>(v2049)
  t150 = extract<31:24>(v2049)
  t151 = extract<23:16>(v2049)
  t152 = extract<15:8>(v2049)
  t153 = extract<63:56>(v2792)
  t154 = extract<55:48>(v2792)
  t155 = extract<47:40>(v2792)
  t156 = extract<39:32>(v2792)
  t157 = extract<31:24>(v2792)
  t158 = extract<23:16>(v2792)
  t159 = extract<15:8>(v2792)
  t160 = extract<63:56>(v3886)
  t161 = extract<55:48>(v3886)
  t162 = extract<47:40>(v3886)
  t163 = extract<39:32>(v3886)
  t164 = extract<31:24>(v3886)
  t165 = extract<23:16>(v3886)
  t166 = extract<15:8>(v3886)
  t167 = extract<63:56>(v3912)
  t168 = extract<55:48>(v3912)
  t169 = extract<47:40>(v3912)
  t170 = extract<39:32>(v3912)
  t171 = extract<31:24>(v3912)
  t172 = extract<23:16>(v3912)
  t173 = extract<15:8>(v3912)
  t174 = extract<63:56>(v3938)
  t175 = extract<55:48>(v3938)
  t176 = extract<47:40>(v3938)
  t177 = extract<39:32>(v3938)
  t178 = extract<31:24>(v3938)
  t179 = extract<23:16>(v3938)
  t180 = extract<15:8>(v3938)
  t181 = extract<63:56>(v3951)
  t182 = extract<55:48>(v3951)
  t183 = extract<47:40>(v3951)
  t184 = extract<39:32>(v3951)
  t185 = extract<31:24>(v3951)
  t186 = extract<23:16>(v3951)
  t187 = extract<15:8>(v3951)
  t188 = extract<63:56>(v3964)
  t189 = extract<55:48>(v3964)
  t190 = extract<47:40>(v3964)
  t191 = extract<39:32>(v3964)
  t192 = extract<31:24>(v3964)
  t193 = extract<23:16>(v3964)
  t194 = extract<15:8>(v3964)
  t195 = extract<63:56>(v3977)
  t196 = extract<55:48>(v3977)
  t197 = extract<47:40>(v3977)
  t198 = extract<39:32>(v3977)
  t199 = extract<31:24>(v3977)
  t200 = extract<23:16>(v3977)
  t201 = extract<15:8>(v3977)
  t202 = extract<63:56>(v3990)
  t203 = extract<55:48>(v3990)
  t204 = extract<47:40>(v3990)
  t205 = extract<39:32>(v3990)
  t206 = extract<31:24>(v3990)
  t207 = extract<23:16>(v3990)
  t208 = extract<15:8>(v3990)
  t209 = (v4848 - v4855)
  t210 = (extract<31:0>(v4867) & extract<31:0>(v4786))
  t211 = extract<63:56>(v4881)
  t212 = extract<55:48>(v4881)
  t213 = extract<47:40>(v4881)
  t214 = extract<39:32>(v4881)
  t215 = extract<31:24>(v4881)
  t216 = extract<23:16>(v4881)
  t217 = extract<15:8>(v4881)
  t218 = extract<63:56>(v6036)
  t219 = extract<55:48>(v6036)
  t220 = extract<47:40>(v6036)
  t221 = extract<39:32>(v6036)
  t222 = extract<31:24>(v6036)
  t223 = extract<23:16>(v6036)
  t224 = extract<15:8>(v6036)
  t225 = extract<63:56>(v6160)
  t226 = extract<55:48>(v6160)
  t227 = extract<47:40>(v6160)
  t228 = extract<39:32>(v6160)
  t229 = extract<31:24>(v6160)
  t230 = extract<23:16>(v6160)
  t231 = extract<15:8>(v6160)
  t232 = extract<63:56>(v6719)
  t233 = extract<55:48>(v6719)
  t234 = extract<47:40>(v6719)
  t235 = extract<39:32>(v6719)
  t236 = extract<31:24>(v6719)
  t237 = extract<23:16>(v6719)
  t238 = extract<15:8>(v6719)
  t239 = extract<63:56>(v6754)
  t240 = extract<55:48>(v6754)
  t241 = extract<47:40>(v6754)
  t242 = extract<39:32>(v6754)
  t243 = extract<31:24>(v6754)
  t244 = extract<23:16>(v6754)
  t245 = extract<15:8>(v6754)
  t246 = extract<63:56>(v6789)
  t247 = extract<55:48>(v6789)
  t248 = extract<47:40>(v6789)
  t249 = extract<39:32>(v6789)
  t250 = extract<31:24>(v6789)
  t251 = extract<23:16>(v6789)
  t252 = extract<15:8>(v6789)
  t253 = extract<63:56>(v6829)
  t254 = extract<55:48>(v6829)
  t255 = extract<47:40>(v6829)
  t256 = extract<39:32>(v6829)
  t257 = extract<31:24>(v6829)
  t258 = extract<23:16>(v6829)
  t259 = extract<15:8>(v6829)
  t260 = extract<63:56>(v6864)
  t261 = extract<55:48>(v6864)
  t262 = extract<47:40>(v6864)
  t263 = extract<39:32>(v6864)
  t264 = extract<31:24>(v6864)
  t265 = extract<23:16>(v6864)
  t266 = extract<15:8>(v6864)
  t267 = extract<63:56>(v6883)
  t268 = extract<55:48>(v6883)
  t269 = extract<47:40>(v6883)
  t270 = extract<39:32>(v6883)
  t271 = extract<31:24>(v6883)
  t272 = extract<23:16>(v6883)
  t273 = extract<15:8>(v6883)
  t274 = extract<63:56>(v6918)
  t275 = extract<55:48>(v6918)
  t276 = extract<47:40>(v6918)
  t277 = extract<39:32>(v6918)
  t278 = extract<31:24>(v6918)
  t279 = extract<23:16>(v6918)
  t280 = extract<15:8>(v6918)
  t281 = extract<63:56>(v7118)
  t282 = extract<55:48>(v7118)
  t283 = extract<47:40>(v7118)
  t284 = extract<39:32>(v7118)
  t285 = extract<31:24>(v7118)
  t286 = extract<23:16>(v7118)
  t287 = extract<15:8>(v7118)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14001899f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425df74f: mov rbp, rsp
    rbp = v2770;

    // 0x1425df759: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1425df76e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1425df77d: mov rax, rsi
    rax = v2809;

    // 0x1425df780: mov r11, rsi
    r11 = v2809;

    // 0x1425df783: sub rax, rcx
    rax = t1;

    // 0x1425df7aa: mov rdi, rsi
    rdi = v2854;

    // 0x1425df7c4: mov r15, rsi
    r15 = v2886;

    // 0x1425df7e8: or rsi, rdi
    rsi = v2856;

    // 0x1425df808: mov r13, rcx
    r13 = v2970;

    // 0x1425df821: mov rdx, rcx
    rdx = v3002;

    // 0x1425df835: mov rsi, rbx
    rsi = v2805;

    // 0x1425df838: xor rsi, rax
    rsi = v3017;

    // 0x1425df83f: mov rcx, rsi
    rcx = v3028;

    // 0x1425df846: mov r14, rsi
    r14 = v3028;

    // 0x1425df85a: mov r8, rbx
    r8 = v2805;

    // 0x1425df85d: xor r8, rdi
    r8 = v3057;

    // 0x1425df864: mov rcx, r8
    rcx = v3068;

    // 0x1425df86b: mov r9, r8
    r9 = v3068;

    // 0x1425df8af: mov rsi, rbx
    rsi = v2805;

    // 0x1425df8b2: xor rsi, rax
    rsi = v3142;

    // 0x1425df8b9: mov rcx, rsi
    rcx = v3164;

    // 0x1425df8c0: mov rdi, rsi
    rdi = v3164;

    // 0x1425df8fd: mov rsi, rbx
    rsi = v2805;

    // 0x1425df900: xor rsi, rax
    rsi = v3250;

    // 0x1425df907: mov rcx, rsi
    rcx = v3261;

    // 0x1425df90e: mov rdi, rsi
    rdi = v3261;

    // 0x1425df957: or rcx, rax
    rcx = v3360;

    // 0x1425df964: imul rax, rcx
    rax = v3397;

    // 0x1425df972: imul rsi, rcx
    rsi = v3403;

    // 0x1425df9ab: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1425df9b3: mov rsi, r11
    rsi = v2813;

    // 0x1425df9bd: mov rdx, r12
    rdx = v2673;

    // 0x1425df9c0: mov r12, r11
    r12 = v3475;

    // 0x1425df9da: mov rdi, r11
    rdi = v3475;

    // 0x1425df9f8: mov rdi, r11
    rdi = v3475;

    // 0x1425dfa16: mov rdi, r11
    rdi = v3475;

    // 0x1425dfa34: mov r14, r11
    r14 = v3475;

    // 0x1425dfa4e: mov r9, r11
    r9 = v3475;

    // 0x1425dfa98: imul rsi, r15
    rsi = v3799;

    // 0x1425dfabc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2854;

    // 0x1425dfac4: add rdi, rsi
    rdi = v3807;

    // 0x1425dfac7: mov rax, rdx
    rax = v3483;

    // 0x1425dfad1: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x1425dfadb: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1425dfaf1: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x1425dfaff: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x1425dfb0d: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x1425dfb1b: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x1425dfb29: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x1425dfb37: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1425dfb42: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x1425dfb5e: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x1425dfb73: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1425dfb7a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2938;

    // 0x1425dfb92: sub rax, r15
    rax = v4039;

    // 0x1425dfbbb: imul rax, r12
    rax = v4066;

    // 0x1425dfbd1: imul rax, r12
    rax = v4108;

    // 0x1425dfbe7: imul rax, r12
    rax = v4139;

    // 0x1425dfbfd: imul rax, r12
    rax = v4170;

    // 0x1425dfc12: imul rax, r12
    rax = v4201;

    // 0x1425dfc27: imul rax, r12
    rax = v4232;

    // 0x1425dfc3c: imul rax, r12
    rax = v4263;

    // 0x1425dfc97: mov r11, qword ptr [rbp - 0x30]
    r11 = v3325;

    // 0x1425dfca5: mov r12, rbx
    r12 = v3846;

    // 0x1425dfcb0: sub rax, r9
    rax = v4390;

    // 0x1425dfcca: mov rax, rdx
    rax = v4016;

    // 0x1425dfccd: xor rax, rbx
    rax = t2;

    // 0x1425dfcd0: imul rax, rbx
    rax = t3;

    // 0x1425dfcd4: mov rcx, rax
    rcx = v4450;

    // 0x1425dfcd7: shr rcx, 0x3c
    rcx = t4;

    // 0x1425dfcdb: mov r10, rax
    r10 = v4450;

    // 0x1425dfcde: shr r10, 0x20
    r10 = t5;

    // 0x1425dfce2: shr r10, cl
    r10 = t6;

    // 0x1425dfce5: imul r8, r11
    r8 = v4351;

    // 0x1425dfcec: xor r10, rax
    r10 = t7;

    // 0x1425dfcf9: mov r9, rdx
    r9 = v4016;

    // 0x1425dfcfc: xor r9, rax
    r9 = t8;

    // 0x1425dfcff: imul r9, rax
    r9 = t9;

    // 0x1425dfd03: mov rcx, r9
    rcx = v4509;

    // 0x1425dfd06: shr rcx, 0x3c
    rcx = t10;

    // 0x1425dfd0a: mov r8, r9
    r8 = v4509;

    // 0x1425dfd0d: shr r8, 0x20
    r8 = t11;

    // 0x1425dfd11: shr r8, cl
    r8 = t12;

    // 0x1425dfd14: xor r8, r9
    r8 = t13;

    // 0x1425dfd17: imul r8, rax
    r8 = t14;

    // 0x1425dfd1b: imul r10, rbx
    r10 = t15;

    // 0x1425dfd1f: xor r10, r8
    r10 = t16;

    // 0x1425dfd2c: mov rbx, rdx
    rbx = v4016;

    // 0x1425dfd2f: xor rbx, rax
    rbx = t17;

    // 0x1425dfd32: imul rbx, rax
    rbx = t18;

    // 0x1425dfd36: mov rcx, rbx
    rcx = v4571;

    // 0x1425dfd39: shr rcx, 0x3c
    rcx = t19;

    // 0x1425dfd3d: mov r11, rbx
    r11 = v4571;

    // 0x1425dfd40: shr r11, 0x20
    r11 = t20;

    // 0x1425dfd44: shr r11, cl
    r11 = t21;

    // 0x1425dfd51: add r9, r10
    r9 = t22;

    // 0x1425dfd54: xor r11, rbx
    r11 = t23;

    // 0x1425dfd57: imul r11, rax
    r11 = t24;

    // 0x1425dfd5b: xor r11, r8
    r11 = t25;

    // 0x1425dfd68: mov r10, rdx
    r10 = v4016;

    // 0x1425dfd6b: xor r10, rax
    r10 = t26;

    // 0x1425dfd6e: imul r10, rax
    r10 = t27;

    // 0x1425dfd72: mov rcx, r10
    rcx = v4639;

    // 0x1425dfd75: shr rcx, 0x3c
    rcx = t28;

    // 0x1425dfd79: mov rbx, r10
    rbx = v4639;

    // 0x1425dfd7c: shr rbx, 0x20
    rbx = t29;

    // 0x1425dfd80: shr rbx, cl
    rbx = t30;

    // 0x1425dfd8d: xor rcx, r11
    rcx = t31;

    // 0x1425dfd90: xor rbx, r10
    rbx = t32;

    // 0x1425dfd93: imul rbx, rax
    rbx = t33;

    // 0x1425dfd97: xor rbx, r8
    rbx = t34;

    // 0x1425dfda4: xor rax, rbx
    rax = t35;

    // 0x1425dfda7: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4018;

    // 0x1425dfdcb: mov r11, qword ptr [rbp - 0x28]
    r11 = v2970;

    // 0x1425dfdd7: add rsi, r15
    rsi = v4035;

    // 0x1425dfde4: or rax, rcx
    rax = t36;

    // 0x1425dfde7: sete bl
    rbx = t37;

    // 0x1425dfdf4: xor rdx, rax
    rdx = t38;

    // 0x1425dfdf7: imul rdx, rax
    rdx = t39;

    // 0x1425dfdfb: mov rcx, rdx
    rcx = v4797;

    // 0x1425dfdfe: shr rcx, 0x3c
    rcx = t40;

    // 0x1425dfe02: mov r11, rdx
    r11 = v4797;

    // 0x1425dfe05: shr r11, 0x20
    r11 = t41;

    // 0x1425dfe09: shr r11, cl
    r11 = t42;

    // 0x1425dfe10: xor r11, rdx
    r11 = t43;

    // 0x1425dfe13: imul r11, rax
    r11 = t44;

    // 0x1425dfe17: xor r11, r8
    r11 = t45;

    // 0x1425dfe2c: sete al
    rax = t46;

    // 0x1425dfe2f: and eax, ebx
    rax = t47;

    // 0x1425dfe31: imul rax, r9
    rax = t48;

    // 0x1425dfe35: mov r9, rax
    r9 = v4877;

    // 0x1425dfe42: mov rsi, r15
    rsi = v4035;

    // 0x1425dfe45: xor rsi, rdx
    rsi = v4883;

    // 0x1425dfe4c: mov rcx, rsi
    rcx = v4894;

    // 0x1425dfe53: mov rax, rsi
    rax = v4894;

    // 0x1425dfe6a: mov r8, r15
    r8 = v4035;

    // 0x1425dfe6d: xor r8, rsi
    r8 = v4930;

    // 0x1425dfe74: mov rcx, r8
    rcx = v4941;

    // 0x1425dfe7b: mov rdi, r8
    rdi = v4941;

    // 0x1425dfe9d: mov rsi, r15
    rsi = v4035;

    // 0x1425dfea0: xor rsi, rdx
    rsi = v4992;

    // 0x1425dfea7: mov rcx, rsi
    rcx = v5003;

    // 0x1425dfeae: mov r8, rsi
    r8 = v5003;

    // 0x1425dfedc: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2807;

    // 0x1425dfee6: mov r10, qword ptr [rbp - 0x90]
    r10 = v2886;

    // 0x1425dfefa: sub rdx, r9
    rdx = t49;

    // 0x1425dff04: add rdx, 0x85fa8
    rdx = t50;

    // 0x1425dff0b: imul rdx, r12
    rdx = v5102;

    // 0x1425dff1f: mov rdi, r15
    rdi = v4035;

    // 0x1425dff22: xor rdi, rsi
    rdi = v5123;

    // 0x1425dff29: mov rcx, rdi
    rcx = v5134;

    // 0x1425dff30: mov r8, rdi
    r8 = v5134;

    // 0x1425dffd0: mov rdi, rsi
    rdi = v5278;

    // 0x1425dffe1: xor r15, rsi
    r15 = v5298;

    // 0x1425dffe8: mov rcx, r15
    rcx = v5307;

    // 0x1425dffef: mov r14, r15
    r14 = v5307;

    // 0x1425e0003: add rdx, r9
    rdx = t51;

    // 0x1425e0006: mov rcx, r14
    rcx = v5347;

    // 0x1425e0009: sub rcx, rdx
    rcx = t52;

    // 0x1425e0016: add r9, rcx
    r9 = t53;

    // 0x1425e0027: mov rax, r8
    rax = v5236;

    // 0x1425e002a: xor r8, rdi
    r8 = v5386;

    // 0x1425e0031: mov rcx, r8
    rcx = v5397;

    // 0x1425e0038: mov rsi, r8
    rsi = v5397;

    // 0x1425e0042: add r9, rdx
    r9 = v5354;

    // 0x1425e0056: mov r8, rax
    r8 = v5388;

    // 0x1425e0059: xor r8, rdi
    r8 = v5445;

    // 0x1425e0060: mov rcx, r8
    rcx = v5456;

    // 0x1425e0067: mov rdx, r8
    rdx = v5456;

    // 0x1425e0092: mov rdi, rax
    rdi = v5388;

    // 0x1425e0095: xor rdi, rsi
    rdi = v5512;

    // 0x1425e009c: mov rcx, rdi
    rcx = v5523;

    // 0x1425e00a3: mov r10, rdi
    r10 = v5523;

    // 0x1425e00c7: mov r11, qword ptr [rbp - 0x38]
    r11 = v2854;

    // 0x1425e00d8: sub rdi, r9
    rdi = t54;

    // 0x1425e00ec: mov r8, rax
    r8 = v5388;

    // 0x1425e00ef: mov rsi, rax
    rsi = v5388;

    // 0x1425e0100: xor r8, rax
    r8 = v5641;

    // 0x1425e0107: mov rcx, r8
    rcx = v5650;

    // 0x1425e010e: mov r10, r8
    r10 = v5650;

    // 0x1425e0141: mov r10, rsi
    r10 = v5628;

    // 0x1425e0144: xor r10, r8
    r10 = v5722;

    // 0x1425e014b: mov rcx, r10
    rcx = v5733;

    // 0x1425e0152: mov rsi, r10
    rsi = v5733;

    // 0x1425e016f: mov r8, rsi
    r8 = v5782;

    // 0x1425e0172: sub r8, r9
    r8 = t55;

    // 0x1425e0175: sub r8, rdi
    r8 = v5802;

    // 0x1425e0182: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2805;

    // 0x1425e0189: xor rbx, r10
    rbx = v5818;

    // 0x1425e0190: mov rcx, rbx
    rcx = v5829;

    // 0x1425e0197: mov rdx, rbx
    rdx = v5829;

    // 0x1425e01ab: add rcx, r8
    rcx = t56;

    // 0x1425e01bc: mov rsi, rax
    rsi = v5764;

    // 0x1425e01c7: add r8, r9
    r8 = v5426;

    // 0x1425e01ca: mov r10, rdx
    r10 = v5879;

    // 0x1425e01cd: sub r10, r9
    r10 = t57;

    // 0x1425e01d0: sub r10, rdi
    r10 = v5904;

    // 0x1425e01d3: sub r10, rcx
    r10 = v5912;

    // 0x1425e01d6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4372;

    // 0x1425e01da: mov rax, qword ptr [rbp - 0x28]
    rax = v2970;

    // 0x1425e01ed: sub rcx, r8
    rcx = t58;

    // 0x1425e01f7: mov rbx, rax
    rbx = v5956;

    // 0x1425e0201: sub r10, rcx
    r10 = v5920;

    // 0x1425e020e: add rax, r10
    rax = t59;

    // 0x1425e0211: add r8, qword ptr [rbp - 0xc8]
    r8 = t60;

    // 0x1425e0218: add r8, rcx
    r8 = v5993;

    // 0x1425e0225: add r9, r8
    r9 = t61;

    // 0x1425e0228: mov rcx, rdi
    rcx = v5932;

    // 0x1425e0233: add r9, rax
    r9 = v6011;

    // 0x1425e023a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3977;

    // 0x1425e023e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3886;

    // 0x1425e0245: sub rdi, r8
    rdi = t62;

    // 0x1425e0256: or r10, rcx
    r10 = v6019;

    // 0x1425e025d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2918;

    // 0x1425e0264: or rcx, rbx
    rcx = v5962;

    // 0x1425e0267: mov r13, qword ptr [rbp - 0x10]
    r13 = v5600;

    // 0x1425e026b: or rcx, r13
    rcx = v6105;

    // 0x1425e026e: or rcx, r10
    rcx = v6078;

    // 0x1425e0271: or rcx, qword ptr [rbp - 0x18]
    rcx = v5278;

    // 0x1425e0275: or rcx, rsi
    rcx = v5886;

    // 0x1425e0278: mov r10, rsi
    r10 = v5886;

    // 0x1425e0283: add rcx, r8
    rcx = v6055;

    // 0x1425e0286: mov rdi, rcx
    rdi = v6152;

    // 0x1425e0289: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5259;

    // 0x1425e02bc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4275;

    // 0x1425e02ce: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2813;

    // 0x1425e02d2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4757;

    // 0x1425e02da: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3483;

    // 0x1425e02f6: mov rax, qword ptr [rbp - 0x70]
    rax = v5202;

    // 0x1425e02fa: sub rax, r8
    rax = t63;

    // 0x1425e02fd: or r13, r10
    r13 = v6135;

    // 0x1425e030e: imul r9, r8
    r9 = t64;

    // 0x1425e0312: sub r9, rax
    r9 = v6304;

    // 0x1425e0315: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5956;

    // 0x1425e0320: add r9, rax
    r9 = v6298;

    // 0x1425e0334: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3873;

    // 0x1425e0375: mov r14, qword ptr [rbp - 0x18]
    r14 = v5278;

    // 0x1425e0380: sub rcx, r8
    rcx = v6407;

    // 0x1425e0398: sub rdi, r8
    rdi = v6341;

    // 0x1425e039b: mov rcx, rdi
    rcx = v6448;

    // 0x1425e039e: sub rcx, r15
    rcx = v6456;

    // 0x1425e03bc: mov rdx, rsi
    rdx = v6316;

    // 0x1425e03bf: sub rdi, r15
    rdi = v6476;

    // 0x1425e03c2: sub rdi, rax
    rdi = v6501;

    // 0x1425e03dc: imul rsi, r12
    rsi = v6527;

    // 0x1425e03ea: imul r12, rax
    r12 = v6533;

    // 0x1425e03ff: sub r12, rbx
    r12 = v6535;

    // 0x1425e0413: sub r12, r10
    r12 = v6553;

    // 0x1425e0423: mov rax, rdx
    rax = v6499;

    // 0x1425e042a: sub r12, r13
    r12 = v6575;

    // 0x1425e043a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3977;

    // 0x1425e043e: add rdi, r9
    rdi = v6617;

    // 0x1425e0444: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5932;

    // 0x1425e0458: or rdx, rax
    rdx = v6593;

    // 0x1425e0460: or rdx, r12
    rdx = v6667;

    // 0x1425e0463: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3899;

    // 0x1425e046a: imul r12, rdx
    r12 = v6676;

    // 0x1425e046e: add r12, qword ptr [rbp - 0x20]
    r12 = v6678;

    // 0x1425e0472: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3483;

    // 0x1425e047d: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x1425e0484: mov rax, qword ptr [rbp - 0xb8]
    rax = v6218;

    // 0x1425e048b: sub r12, rax
    r12 = v6703;

    // 0x1425e048e: imul r12, rdx
    r12 = v6707;

    // 0x1425e0492: add r12, rax
    r12 = v6715;

    // 0x1425e0499: mov r12, qword ptr [rbp - 0x100]
    r12 = v3912;

    // 0x1425e04a0: mov rax, qword ptr [rbp - 0x48]
    rax = v5242;

    // 0x1425e04a4: sub r12, rax
    r12 = v6738;

    // 0x1425e04a7: imul r12, rdx
    r12 = v6742;

    // 0x1425e04ab: add r12, rax
    r12 = v6750;

    // 0x1425e04b5: mov r12, qword ptr [rbp - 0x108]
    r12 = v3938;

    // 0x1425e04bc: mov rax, qword ptr [rbp - 0x60]
    rax = v6201;

    // 0x1425e04c0: sub r12, rax
    r12 = v6773;

    // 0x1425e04c3: imul r12, rdx
    r12 = v6777;

    // 0x1425e04c7: add r12, rax
    r12 = v6785;

    // 0x1425e04d1: add r11, qword ptr [rbp - 0x110]
    r11 = v3951;

    // 0x1425e04d8: mov r12, qword ptr [rbp - 0x140]
    r12 = v3002;

    // 0x1425e04df: or r12, qword ptr [rbp - 0x38]
    r12 = v6816;

    // 0x1425e04e3: imul r12, r11
    r12 = v6808;

    // 0x1425e04e7: add r12, qword ptr [rbp - 0xb0]
    r12 = v6825;

    // 0x1425e04f5: mov r11, qword ptr [rbp - 0x118]
    r11 = v3964;

    // 0x1425e04fc: mov r12, qword ptr [rbp - 0x90]
    r12 = v5219;

    // 0x1425e0503: sub r11, r12
    r11 = v6848;

    // 0x1425e0506: imul r11, rdx
    r11 = v6852;

    // 0x1425e050a: add r11, r12
    r11 = v6860;

    // 0x1425e0514: add r9, rdi
    r9 = v6619;

    // 0x1425e051e: mov rax, qword ptr [rbp - 0x120]
    rax = v3990;

    // 0x1425e0525: mov r11, qword ptr [rbp - 0x78]
    r11 = v5388;

    // 0x1425e0529: sub rax, r11
    rax = v6902;

    // 0x1425e052c: imul rax, rdx
    rax = v6906;

    // 0x1425e0530: add rax, r11
    rax = v6914;

    // 0x1425e053a: mov r11, qword ptr [rbp - 0x138]
    r11 = v3432;

    // 0x1425e0541: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4003;

    // 0x1425e054c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3411;

    // 0x1425e0556: add rdx, r11
    rdx = v6941;

    // 0x1425e0559: add rdx, qword ptr [rbp - 0xd0]
    rdx = v4706;

    // 0x1425e056e: mov r12, rcx
    r12 = v6690;

    // 0x1425e0571: add r8, qword ptr [rbp - 0x58]
    r8 = v6332;

    // 0x1425e0575: add r8, r15
    r8 = v6992;

    // 0x1425e0578: add r8, qword ptr [rbp - 0xa8]
    r8 = v7000;

    // 0x1425e058c: add rax, qword ptr [rbp - 0x50]
    rax = v7018;

    // 0x1425e05a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3925;

    // 0x1425e05af: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3873;

    // 0x1425e05bc: mov r8, rdx
    r8 = v7058;

    // 0x1425e05bf: mov r11, qword ptr [rbp - 0x88]
    r11 = v4881;

    // 0x1425e05c6: sub rax, r11
    rax = t65;

    // 0x1425e05d3: add rdx, rax
    rdx = t66;

    // 0x1425e05e8: add r11, rax
    r11 = t67;

    // 0x1425e05eb: add r11, rdx
    r11 = v7110;

    // 0x1425e0609: add rax, rdx
    rax = v7102;

    // 0x1425e061d: add rsi, rbx
    rsi = v7178;

    // 0x1425e0620: add rsi, r10
    rsi = v7186;

    // 0x1425e0623: add rsi, r13
    rsi = v7194;

    // 0x1425e0626: add rsi, r14
    rsi = v7202;

    // 0x1425e0636: add rax, qword ptr [rbp - 0x28]
    rax = t68;

    // 0x1425e0641: pop rbp
    rbp = v2057;

    // 0x1404134c5: mov rsp, r12
    rsp = v6990;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6160;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6682;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6719;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6754;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6789;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6829;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6864;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6883;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6918;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404134d5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t69;
    *(uint8_t*)0x7fff001fee4e = t70;
    *(uint8_t*)0x7fff001fee4d = t71;
    *(uint8_t*)0x7fff001fee4c = t72;
    *(uint8_t*)0x7fff001fee4b = t73;
    *(uint8_t*)0x7fff001fee4a = t74;
    *(uint8_t*)0x7fff001fee49 = t75;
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
    *(uint8_t*)0x7fff001fee77 = t76;
    *(uint8_t*)0x7fff001fee76 = t77;
    *(uint8_t*)0x7fff001fee75 = t78;
    *(uint8_t*)0x7fff001fee74 = t79;
    *(uint8_t*)0x7fff001fee73 = t80;
    *(uint8_t*)0x7fff001fee72 = t81;
    *(uint8_t*)0x7fff001fee71 = t82;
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
    *(uint8_t*)0x7fff001fee97 = t83;
    *(uint8_t*)0x7fff001fee96 = t84;
    *(uint8_t*)0x7fff001fee95 = t85;
    *(uint8_t*)0x7fff001fee94 = t86;
    *(uint8_t*)0x7fff001fee93 = t87;
    *(uint8_t*)0x7fff001fee92 = t88;
    *(uint8_t*)0x7fff001fee91 = t89;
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
    *(uint8_t*)0x7fff001feecf = t90;
    *(uint8_t*)0x7fff001feece = t91;
    *(uint8_t*)0x7fff001feecd = t92;
    *(uint8_t*)0x7fff001feecc = t93;
    *(uint8_t*)0x7fff001feecb = t94;
    *(uint8_t*)0x7fff001feeca = t95;
    *(uint8_t*)0x7fff001feec9 = t96;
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
    *(uint8_t*)0x7fff001fee27 = t97;
    *(uint8_t*)0x7fff001fee26 = t98;
    *(uint8_t*)0x7fff001fee25 = t99;
    *(uint8_t*)0x7fff001fee24 = t100;
    *(uint8_t*)0x7fff001fee23 = t101;
    *(uint8_t*)0x7fff001fee22 = t102;
    *(uint8_t*)0x7fff001fee21 = t103;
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
    *(uint8_t*)0x7fff001fef2f = t104;
    *(uint8_t*)0x7fff001fef2e = t105;
    *(uint8_t*)0x7fff001fef2d = t106;
    *(uint8_t*)0x7fff001fef2c = t107;
    *(uint8_t*)0x7fff001fef2b = t108;
    *(uint8_t*)0x7fff001fef2a = t109;
    *(uint8_t*)0x7fff001fef29 = t110;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t111;
    *(uint8_t*)0x7fff001fef3e = t112;
    *(uint8_t*)0x7fff001fef3d = t113;
    *(uint8_t*)0x7fff001fef3c = t114;
    *(uint8_t*)0x7fff001fef3b = t115;
    *(uint8_t*)0x7fff001fef3a = t116;
    *(uint8_t*)0x7fff001fef39 = t117;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t118;
    *(uint8_t*)0x7fff001fef46 = t119;
    *(uint8_t*)0x7fff001fef45 = t120;
    *(uint8_t*)0x7fff001fef44 = t121;
    *(uint8_t*)0x7fff001fef43 = t122;
    *(uint8_t*)0x7fff001fef42 = t123;
    *(uint8_t*)0x7fff001fef41 = t124;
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
    *(uint8_t*)0x7fff001fef67 = t125;
    *(uint8_t*)0x7fff001fef66 = t126;
    *(uint8_t*)0x7fff001fef65 = t127;
    *(uint8_t*)0x7fff001fef64 = t128;
    *(uint8_t*)0x7fff001fef63 = t129;
    *(uint8_t*)0x7fff001fef62 = t130;
    *(uint8_t*)0x7fff001fef61 = t131;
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
    *(uint8_t*)0x7fff001fef97 = t132;
    *(uint8_t*)0x7fff001fef96 = t133;
    *(uint8_t*)0x7fff001fef95 = t134;
    *(uint8_t*)0x7fff001fef94 = t135;
    *(uint8_t*)0x7fff001fef93 = t136;
    *(uint8_t*)0x7fff001fef92 = t137;
    *(uint8_t*)0x7fff001fef91 = t138;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t139;
    *(uint8_t*)0x7fff001fef9e = t140;
    *(uint8_t*)0x7fff001fef9d = t141;
    *(uint8_t*)0x7fff001fef9c = t142;
    *(uint8_t*)0x7fff001fef9b = t143;
    *(uint8_t*)0x7fff001fef9a = t144;
    *(uint8_t*)0x7fff001fef99 = t145;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t146;
    *(uint8_t*)0x7fff001fefb6 = t147;
    *(uint8_t*)0x7fff001fefb5 = t148;
    *(uint8_t*)0x7fff001fefb4 = t149;
    *(uint8_t*)0x7fff001fefb3 = t150;
    *(uint8_t*)0x7fff001fefb2 = t151;
    *(uint8_t*)0x7fff001fefb1 = t152;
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

    // 0x140390a6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400189b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400189c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425df74e: push rbp
    *(uint8_t*)0x7fff001fee37 = t125;
    *(uint8_t*)0x7fff001fee36 = t126;
    *(uint8_t*)0x7fff001fee35 = t127;
    *(uint8_t*)0x7fff001fee34 = t128;
    *(uint8_t*)0x7fff001fee33 = t129;
    *(uint8_t*)0x7fff001fee32 = t130;
    *(uint8_t*)0x7fff001fee31 = t131;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425df75e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t153;
    *(uint8_t*)0x7fff001fed46 = t154;
    *(uint8_t*)0x7fff001fed45 = t155;
    *(uint8_t*)0x7fff001fed44 = t156;
    *(uint8_t*)0x7fff001fed43 = t157;
    *(uint8_t*)0x7fff001fed42 = t158;
    *(uint8_t*)0x7fff001fed41 = t159;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1425df790: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6712fe48b995e43;

    // 0x1425df7a3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6712fe48b995e44;

    // 0x1425df7ad: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2854;

    // 0x1425df7bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16ec8c05d612bff0;

    // 0x1425df7c7: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2886;

    // 0x1425df7da: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16ec8c05d612bfef;

    // 0x1425df7e1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2918;

    // 0x1425df7ef: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2938;

    // 0x1425df802: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa4486356c0a5f036;

    // 0x1425df80b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x1425df81b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa4486356c0a5f035;

    // 0x1425df824: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3002;

    // 0x1425df890: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425df8a8: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1425df8d1: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x1425df8e7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425df8f0: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1425df92e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425df934: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3325;

    // 0x1425df983: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3411;

    // 0x1425df997: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3432;

    // 0x1425df9b6: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2813;

    // 0x1425df9c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3495;

    // 0x1425df9e0: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3525;

    // 0x1425df9e7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3544;

    // 0x1425df9fe: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3574;

    // 0x1425dfa05: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3593;

    // 0x1425dfa1c: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3623;

    // 0x1425dfa23: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3642;

    // 0x1425dfa3d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3680;

    // 0x1425dfa57: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3718;

    // 0x1425dfaca: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x1425dfad4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xf5;
    *(uint8_t*)0x7fff001fed6e = 0x94;
    *(uint8_t*)0x7fff001fed6d = 0xf3;
    *(uint8_t*)0x7fff001fed6c = 0x63;
    *(uint8_t*)0x7fff001fed6b = 0x5d;
    *(uint8_t*)0x7fff001fed6a = 0x7d;
    *(uint8_t*)0x7fff001fed69 = 0xe3;
    *(uint64_t*)0x7fff001fed68 = v3873;

    // 0x1425dfadf: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t160;
    *(uint8_t*)0x7fff001fed3e = t161;
    *(uint8_t*)0x7fff001fed3d = t162;
    *(uint8_t*)0x7fff001fed3c = t163;
    *(uint8_t*)0x7fff001fed3b = t164;
    *(uint8_t*)0x7fff001fed3a = t165;
    *(uint8_t*)0x7fff001fed39 = t166;
    *(uint64_t*)0x7fff001fed38 = v3886;

    // 0x1425dfaea: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3899;

    // 0x1425dfaf8: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t167;
    *(uint8_t*)0x7fff001fed36 = t168;
    *(uint8_t*)0x7fff001fed35 = t169;
    *(uint8_t*)0x7fff001fed34 = t170;
    *(uint8_t*)0x7fff001fed33 = t171;
    *(uint8_t*)0x7fff001fed32 = t172;
    *(uint8_t*)0x7fff001fed31 = t173;
    *(uint64_t*)0x7fff001fed30 = v3912;

    // 0x1425dfb06: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3925;

    // 0x1425dfb14: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t174;
    *(uint8_t*)0x7fff001fed2e = t175;
    *(uint8_t*)0x7fff001fed2d = t176;
    *(uint8_t*)0x7fff001fed2c = t177;
    *(uint8_t*)0x7fff001fed2b = t178;
    *(uint8_t*)0x7fff001fed2a = t179;
    *(uint8_t*)0x7fff001fed29 = t180;
    *(uint64_t*)0x7fff001fed28 = v3938;

    // 0x1425dfb22: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t181;
    *(uint8_t*)0x7fff001fed26 = t182;
    *(uint8_t*)0x7fff001fed25 = t183;
    *(uint8_t*)0x7fff001fed24 = t184;
    *(uint8_t*)0x7fff001fed23 = t185;
    *(uint8_t*)0x7fff001fed22 = t186;
    *(uint8_t*)0x7fff001fed21 = t187;
    *(uint64_t*)0x7fff001fed20 = v3951;

    // 0x1425dfb30: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t188;
    *(uint8_t*)0x7fff001fed1e = t189;
    *(uint8_t*)0x7fff001fed1d = t190;
    *(uint8_t*)0x7fff001fed1c = t191;
    *(uint8_t*)0x7fff001fed1b = t192;
    *(uint8_t*)0x7fff001fed1a = t193;
    *(uint8_t*)0x7fff001fed19 = t194;
    *(uint64_t*)0x7fff001fed18 = v3964;

    // 0x1425dfb3e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t195;
    *(uint8_t*)0x7fff001fede6 = t196;
    *(uint8_t*)0x7fff001fede5 = t197;
    *(uint8_t*)0x7fff001fede4 = t198;
    *(uint8_t*)0x7fff001fede3 = t199;
    *(uint8_t*)0x7fff001fede2 = t200;
    *(uint8_t*)0x7fff001fede1 = t201;
    *(uint64_t*)0x7fff001fede0 = v3977;

    // 0x1425dfb49: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t202;
    *(uint8_t*)0x7fff001fed16 = t203;
    *(uint8_t*)0x7fff001fed15 = t204;
    *(uint8_t*)0x7fff001fed14 = t205;
    *(uint8_t*)0x7fff001fed13 = t206;
    *(uint8_t*)0x7fff001fed12 = t207;
    *(uint8_t*)0x7fff001fed11 = t208;
    *(uint64_t*)0x7fff001fed10 = v3990;

    // 0x1425dfb57: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4003;

    // 0x1425dfb6c: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4018;

    // 0x1425dfc43: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xc6;
    *(uint8_t*)0x7fff001fed9e = 0xd3;
    *(uint8_t*)0x7fff001fed9d = 0x62;
    *(uint8_t*)0x7fff001fed9c = 0x1a;
    *(uint8_t*)0x7fff001fed9b = 0x1d;
    *(uint8_t*)0x7fff001fed9a = 0x60;
    *(uint8_t*)0x7fff001fed99 = 0xd4;
    *(uint64_t*)0x7fff001fed98 = v4275;

    // 0x1425dfc54: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x84;
    *(uint8_t*)0x7fff001fed76 = 0xdb;
    *(uint8_t*)0x7fff001fed75 = 0x44;
    *(uint8_t*)0x7fff001fed74 = 0x45;
    *(uint8_t*)0x7fff001fed73 = 0xcf;
    *(uint8_t*)0x7fff001fed72 = 0x2a;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x1425dfc9e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4372;

    // 0x1425dfcac: add qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2813;

    // 0x1425dfdb6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4706;

    // 0x1425dfdde: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4757;

    // 0x1425dfe0c: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4749;

    // 0x1425dfe24: cmp r11, rax
    *(bytes<0>*)<sym> = t209;

    // 0x1425dfe2f: and eax, ebx
    *(bytes<0>*)<sym> = t210;

    // 0x1425dfefd: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t211;
    *(uint8_t*)0x7fff001fedae = t212;
    *(uint8_t*)0x7fff001fedad = t213;
    *(uint8_t*)0x7fff001fedac = t214;
    *(uint8_t*)0x7fff001fedab = t215;
    *(uint8_t*)0x7fff001fedaa = t216;
    *(uint8_t*)0x7fff001feda9 = t217;
    *(uint64_t*)0x7fff001feda8 = v4881;

    // 0x1425dff51: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4fd6672658041111;

    // 0x1425dff66: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5202;

    // 0x1425dff7c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5219;

    // 0x1425dffa7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5242;

    // 0x1425dffbd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5259;

    // 0x1425dffd3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5278;

    // 0x1425e00de: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x1425e00f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5388;

    // 0x1425e016b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x69;
    *(uint8_t*)0x7fff001fedf6 = 0xdc;
    *(uint8_t*)0x7fff001fedf5 = 0xf9;
    *(uint8_t*)0x7fff001fedf4 = 0x5f;
    *(uint8_t*)0x7fff001fedf3 = 0x85;
    *(uint8_t*)0x7fff001fedf2 = 0x41;
    *(uint8_t*)0x7fff001fedf1 = 0xc9;
    *(uint64_t*)0x7fff001fedf0 = v5782;

    // 0x1425e01fa: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5956;

    // 0x1425e022b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5932;

    // 0x1425e0236: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t218;
    *(uint8_t*)0x7fff001fee0e = t219;
    *(uint8_t*)0x7fff001fee0d = t220;
    *(uint8_t*)0x7fff001fee0c = t221;
    *(uint8_t*)0x7fff001fee0b = t222;
    *(uint8_t*)0x7fff001fee0a = t223;
    *(uint8_t*)0x7fff001fee09 = t224;
    *(uint64_t*)0x7fff001fee08 = v6036;

    // 0x1425e0259: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6078;

    // 0x1425e027b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5886;

    // 0x1425e028d: sub qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3899;

    // 0x1425e02ae: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6201;

    // 0x1425e02c7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6218;

    // 0x1425e02e1: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t218;
    *(uint8_t*)0x7fff001fee46 = t219;
    *(uint8_t*)0x7fff001fee45 = t220;
    *(uint8_t*)0x7fff001fee44 = t221;
    *(uint8_t*)0x7fff001fee43 = t222;
    *(uint8_t*)0x7fff001fee42 = t223;
    *(uint8_t*)0x7fff001fee41 = t224;
    *(uint64_t*)0x7fff001fee40 = v6036;

    // 0x1425e02e4: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
    *(uint64_t*)0x7fff001fee48 = v6160;

    // 0x1425e02f2: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1425e033e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xd;
    *(uint8_t*)0x7fff001fedde = 0xae;
    *(uint8_t*)0x7fff001feddd = 0xb7;
    *(uint8_t*)0x7fff001feddc = 0xb5;
    *(uint8_t*)0x7fff001feddb = 0xec;
    *(uint8_t*)0x7fff001fedda = 0x90;
    *(uint8_t*)0x7fff001fedd9 = 0x38;
    *(uint64_t*)0x7fff001fedd8 = v6332;

    // 0x1425e0360: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6380;

    // 0x1425e0394: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6291;

    // 0x1425e03b5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6484;

    // 0x1425e0450: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6641;

    // 0x1425e0479: mov qword ptr [rcx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6682;

    // 0x1425e0495: mov qword ptr [rcx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
    *(uint64_t*)0x7fff001fee90 = v6719;

    // 0x1425e04ae: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
    *(uint64_t*)0x7fff001feec8 = v6754;

    // 0x1425e04ca: mov qword ptr [rcx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v6789;

    // 0x1425e04ee: mov qword ptr [rcx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
    *(uint64_t*)0x7fff001fef40 = v6829;

    // 0x1425e050d: mov qword ptr [rcx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
    *(uint64_t*)0x7fff001fef60 = v6864;

    // 0x1425e0517: mov qword ptr [rcx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v6883;

    // 0x1425e0533: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
    *(uint64_t*)0x7fff001fef98 = v6918;

    // 0x1425e0560: mov qword ptr [rcx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6960;

    // 0x1425e0567: mov qword ptr [rcx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6947;

    // 0x1425e0590: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x5b;
    *(uint8_t*)0x7fff001fefde = 0x81;
    *(uint8_t*)0x7fff001fefdd = 0x9e;
    *(uint8_t*)0x7fff001fefdc = 0xd7;
    *(uint8_t*)0x7fff001fefdb = 0xba;
    *(uint8_t*)0x7fff001fefda = 0x33;
    *(uint8_t*)0x7fff001fefd9 = 0xbc;
    *(uint64_t*)0x7fff001fefd8 = v7026;

    // 0x1425e05ee: mov qword ptr [r12 + 0x1a0], r11
    *(uint8_t*)0x7fff001fefe7 = t281;
    *(uint8_t*)0x7fff001fefe6 = t282;
    *(uint8_t*)0x7fff001fefe5 = t283;
    *(uint8_t*)0x7fff001fefe4 = t284;
    *(uint8_t*)0x7fff001fefe3 = t285;
    *(uint8_t*)0x7fff001fefe2 = t286;
    *(uint8_t*)0x7fff001fefe1 = t287;
    *(uint64_t*)0x7fff001fefe0 = v7118;

    // 0x1425e0612: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xd5;
    *(uint64_t*)0x7fff001fefe8 = v7159;

    // 0x1404134c8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1404134cd;

    // 0x1404134d5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1404134d9;

    // 0x46d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
