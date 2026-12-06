# Devirtualized pseudocode — chain driver_140405941

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140405941` |
| seed | `0x90b07584028aa8fd` |
| insns_emulated | `4000` |
| expected_insns | `892` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x322b831fd4ac6c34` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 868 |
| raw mem_writes | 7229 |
| stmts after lifting | 8097 |
| constant-only writes before fold | 7469 |
| constant-only writes after fold  | 7469 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6782 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x322b831fd4ac54a4
   rcx = 0xf96f93eb97ea3ef0
   rdx = 0x7bd83e88fbbe3c01
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x322b831fd4ac6c36
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4791 + v4783)
    t3 = (v4818 + v4783)
    t4 = zext<?>(v5392)
    t5 = zext<?>(v5395)
    t6 = zext<?>(v5403)
    t7 = zext<?>(v5406)
    t8 = zext<?>(v5414)
    t9 = zext<?>(v5423)
   t10 = zext<?>(v5426)
   t11 = zext<?>(v5434)
   t12 = zext<?>(v5443)
   t13 = zext<?>(v5452)
   t14 = zext<?>(v5461)
   t15 = (v5469 >> 0x17)
   t16 = zext<?>(v5478)
   t17 = zext<?>(v5481)
   t18 = (v5489 >> 0x16)
   t19 = zext<?>(v5498)
   t20 = concat(0x0, (((~(v5515) & ~(v5519)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v5531)
   t22 = zext<?>(v5542)
   t23 = zext<?>(v5551)
   t24 = (v5552 << 0x17)
   t25 = (v5462 | v5562)
   t26 = zext<?>(v5576)
   t27 = zext<?>(v5584)
   t28 = (v5592 >> 0x2e)
   t29 = (v5386 >> 0x2d)
   t30 = zext<?>(v5608)
   t31 = zext<?>(v5623)
   t32 = concat(0x0, ((v5630 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v5634)
   t34 = concat(0x0, (((~(v5651) & ~(v5655)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v5659)
   t36 = zext<?>(v5667)
   t37 = zext<?>(v5683)
   t38 = zext<?>(v5713)
   t39 = (v5722 & v5569)
   t40 = zext<?>(v5731)
   t41 = (v5732 << 0x2e)
   t42 = (v5724 | v5740)
   t43 = (v5747 + v4783)
   t44 = (v5837 * v5692)
   t45 = (v5874 * v5692)
   t46 = (v6667 * v6669)
   t47 = (v6669 - v6649)
   t48 = (v6671 + v6751)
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
  t133 = extract<63:56>(v4803)
  t134 = extract<55:48>(v4803)
  t135 = extract<47:40>(v4803)
  t136 = extract<39:32>(v4803)
  t137 = extract<31:24>(v4803)
  t138 = extract<23:16>(v4803)
  t139 = extract<15:8>(v4803)
  t140 = extract<63:56>(v4820)
  t141 = extract<55:48>(v4820)
  t142 = extract<47:40>(v4820)
  t143 = extract<39:32>(v4820)
  t144 = extract<31:24>(v4820)
  t145 = extract<23:16>(v4820)
  t146 = extract<15:8>(v4820)
  t147 = extract<31:0>(v5386)
  t148 = (v5392 & 0x7fffff)
  t149 = (v5403 & 0x38dc8b)
  t150 = (v5406 + v5406)
  t151 = extract<31:0>((0x78dc8b + v5386))
  t152 = (v5423 & 0x7fffff)
  t153 = -(v5414)
  t154 = (v5434 + extract<31:0>(v5386))
  t155 = (v5443 + 0x78dc8b)
  t156 = (v5452 & 0x7fffff)
  t157 = extract<31:0>(v5471)
  t158 = (v5478 & 0x7fffff)
  t159 = (extract<31:0>(v5491) & 0x1223cd)
  t160 = (v5461 - v5426)
  t161 = (v5426 - v5395)
  t162 = ((extract<31:0>(v5471) + 0x911e6) + zext<?>(v5525))
  t163 = (v5531 - v5498)
  t164 = (v5542 - extract<31:0>(v5521))
  t165 = (v5551 & 0x7fffff)
  t166 = (v5531 & 0x7fffff)
  t167 = (extract<31:0>(v5601) & 0x5a26)
  t168 = (v5498 + extract<31:0>(v5521))
  t169 = (extract<31:0>(v5632) & extract<31:0>(v5521))
  t170 = (v5576 - v5584)
  t171 = (extract<31:0>(v5657) | v5634)
  t172 = (v5659 | v5608)
  t173 = (v5584 - v5481)
  t174 = (extract<31:0>(v5594) + zext<?>(v5677))
  t175 = extract<63:56>(v5694)
  t176 = extract<55:48>(v5694)
  t177 = extract<47:40>(v5694)
  t178 = extract<39:32>(v5694)
  t179 = extract<31:24>(v5694)
  t180 = extract<23:16>(v5694)
  t181 = extract<15:8>(v5694)
  t182 = (v5683 - v5667)
  t183 = (v5713 + 0x22d13)
  t184 = extract<63:56>(v5754)
  t185 = extract<55:48>(v5754)
  t186 = extract<47:40>(v5754)
  t187 = extract<39:32>(v5754)
  t188 = extract<31:24>(v5754)
  t189 = extract<23:16>(v5754)
  t190 = extract<15:8>(v5754)
  t191 = extract<63:56>(v6546)
  t192 = extract<55:48>(v6546)
  t193 = extract<47:40>(v6546)
  t194 = extract<39:32>(v6546)
  t195 = extract<31:24>(v6546)
  t196 = extract<23:16>(v6546)
  t197 = extract<15:8>(v6546)
  t198 = extract<63:56>(v7451)
  t199 = extract<55:48>(v7451)
  t200 = extract<47:40>(v7451)
  t201 = extract<39:32>(v7451)
  t202 = extract<31:24>(v7451)
  t203 = extract<23:16>(v7451)
  t204 = extract<15:8>(v7451)
  t205 = extract<63:56>(v7459)
  t206 = extract<55:48>(v7459)
  t207 = extract<47:40>(v7459)
  t208 = extract<39:32>(v7459)
  t209 = extract<31:24>(v7459)
  t210 = extract<23:16>(v7459)
  t211 = extract<15:8>(v7459)
  t212 = extract<63:56>(v7489)
  t213 = extract<55:48>(v7489)
  t214 = extract<47:40>(v7489)
  t215 = extract<39:32>(v7489)
  t216 = extract<31:24>(v7489)
  t217 = extract<23:16>(v7489)
  t218 = extract<15:8>(v7489)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14180a197: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b22af1: mov rbp, rsp
    rbp = v2770;

    // 0x140b22afb: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140b22b03: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140b22b67: mov rdi, rdx
    rdi = v2895;

    // 0x140b22b6e: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140b22b86: sub rax, rcx
    rax = v2921;

    // 0x140b22b9d: add rsi, rcx
    rsi = v2951;

    // 0x140b22ba0: add rsi, rdx
    rsi = v2959;

    // 0x140b22bb4: mov rdx, r10
    rdx = v2910;

    // 0x140b22bb7: xor rdx, rax
    rdx = v2986;

    // 0x140b22bbe: mov rcx, rdx
    rcx = v2997;

    // 0x140b22bc5: mov rsi, rdx
    rsi = v2997;

    // 0x140b22bd2: mov r8, rsi
    r8 = v3026;

    // 0x140b22bdf: mov rsi, r10
    rsi = v2910;

    // 0x140b22be2: xor rsi, rdx
    rsi = v3035;

    // 0x140b22be9: mov rcx, rsi
    rcx = v3046;

    // 0x140b22bf0: mov rdi, rsi
    rdi = v3046;

    // 0x140b22c2c: mov rdx, r10
    rdx = v2910;

    // 0x140b22c2f: xor rdx, rax
    rdx = v3137;

    // 0x140b22c36: mov rcx, rdx
    rcx = v3148;

    // 0x140b22c3d: mov rsi, rdx
    rsi = v3148;

    // 0x140b22c79: mov rdx, r10
    rdx = v2910;

    // 0x140b22c7c: xor rdx, rax
    rdx = v3246;

    // 0x140b22c83: mov rcx, rdx
    rcx = v3257;

    // 0x140b22c8a: mov rsi, rdx
    rsi = v3257;

    // 0x140b22cca: mov rax, rcx
    rax = v3343;

    // 0x140b22ccd: mov rsi, rcx
    rsi = v3343;

    // 0x140b22cd7: mov rcx, rax
    rcx = v3358;

    // 0x140b22cde: mov rdi, rax
    rdi = v3358;

    // 0x140b22ceb: mov r11, rdi
    r11 = v3387;

    // 0x140b22cf8: mov r14, rsi
    r14 = v3349;

    // 0x140b22cfb: mov rdi, rsi
    rdi = v3349;

    // 0x140b22d05: mov rcx, r14
    rcx = v3409;

    // 0x140b22d0c: mov rsi, r14
    rsi = v3409;

    // 0x140b22d2e: mov rdx, rdi
    rdx = v3400;

    // 0x140b22d3c: mov rcx, rdx
    rcx = v3482;

    // 0x140b22d43: mov r14, rdx
    r14 = v3482;

    // 0x140b22d82: mov rsi, rdi
    rsi = v3400;

    // 0x140b22d8c: mov rcx, rsi
    rcx = v3576;

    // 0x140b22d93: mov r14, rsi
    r14 = v3576;

    // 0x140b22de7: seta bl
    rbx = t1;

    // 0x140b22df8: mov rax, r10
    rax = v2910;

    // 0x140b22dfb: xor rax, r12
    rax = v3715;

    // 0x140b22e02: mov rcx, rax
    rcx = v3726;

    // 0x140b22e09: mov r14, rax
    r14 = v3726;

    // 0x140b22e20: mov rsi, r10
    rsi = v2910;

    // 0x140b22e23: xor rsi, rax
    rsi = v3762;

    // 0x140b22e2a: mov rcx, rsi
    rcx = v3773;

    // 0x140b22e31: mov r15, rsi
    r15 = v3773;

    // 0x140b22e53: mov rsi, r10
    rsi = v2910;

    // 0x140b22e56: xor rsi, rax
    rsi = v3824;

    // 0x140b22e5d: mov rcx, rsi
    rcx = v3835;

    // 0x140b22e64: mov r12, rsi
    r12 = v3835;

    // 0x140b22ea8: mov rax, r10
    rax = v2910;

    // 0x140b22eaf: xor rax, rsi
    rax = v3918;

    // 0x140b22eb6: mov rcx, rax
    rcx = v3940;

    // 0x140b22ebd: mov r12, rax
    r12 = v3940;

    // 0x140b22f0c: mov rax, rcx
    rax = v4030;

    // 0x140b22f0f: mov rdx, rcx
    rdx = v4030;

    // 0x140b22f12: xor rax, r12
    rax = v4034;

    // 0x140b22f19: mov rcx, rax
    rcx = v4047;

    // 0x140b22f20: mov r14, rax
    r14 = v4047;

    // 0x140b22f37: mov rbx, rdx
    rbx = v4038;

    // 0x140b22f3a: xor rbx, rsi
    rbx = v4083;

    // 0x140b22f41: mov rcx, rbx
    rcx = v4094;

    // 0x140b22f48: mov rax, rbx
    rax = v4094;

    // 0x140b22f6a: mov rbx, rdx
    rbx = v4038;

    // 0x140b22f6d: mov rsi, rdx
    rsi = v4038;

    // 0x140b22f77: xor rbx, rdi
    rbx = v4145;

    // 0x140b22f7e: mov rcx, rbx
    rcx = v4169;

    // 0x140b22f85: mov r12, rbx
    r12 = v4169;

    // 0x140b22fb6: mov r9, qword ptr [rbp - 0x78]
    r9 = v2895;

    // 0x140b22fcd: xor rsi, rdi
    rsi = v4254;

    // 0x140b22fd4: mov rcx, rsi
    rcx = v4263;

    // 0x140b22fdb: mov rbx, rsi
    rbx = v4263;

    // 0x140b2300c: mov rdx, rcx
    rdx = v4333;

    // 0x140b23021: or r8, rax
    r8 = v3341;

    // 0x140b23028: or r8, qword ptr [rbp - 0x28]
    r8 = v4373;

    // 0x140b2302c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3674;

    // 0x140b23033: mov rcx, r12
    rcx = v4387;

    // 0x140b23036: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3645;

    // 0x140b2303d: or rcx, rbx
    rcx = v4391;

    // 0x140b2304c: or rcx, rax
    rcx = v4411;

    // 0x140b23053: or r8, qword ptr [rbp - 0x98]
    r8 = v4380;

    // 0x140b2305a: or r8, rcx
    r8 = v4442;

    // 0x140b2305d: or r8, rdx
    r8 = v4449;

    // 0x140b2306a: imul rax, r8
    rax = v4463;

    // 0x140b23088: mov rax, qword ptr [rbp - 0x20]
    rax = v2826;

    // 0x140b230b1: sub rax, rcx
    rax = v4521;

    // 0x140b230ce: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x140b230df: add rsi, rcx
    rsi = v4577;

    // 0x140b230e6: add rsi, rdx
    rsi = v4585;

    // 0x140b2311b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2673;

    // 0x140b2311f: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x140b2313d: mov r13, rax
    r13 = v4681;

    // 0x140b2314a: mov rax, qword ptr [rbp - 8]
    rax = v2910;

    // 0x140b2314e: mov rdi, rax
    rdi = v4693;

    // 0x140b23151: xor rdi, rdx
    rdi = v4691;

    // 0x140b23158: mov rcx, rdi
    rcx = v4704;

    // 0x140b2315f: mov r8, rdi
    r8 = v4704;

    // 0x140b23169: add r13, rsi
    r13 = v4689;

    // 0x140b2318f: mov rdx, qword ptr [r9 + 8]
    rdx = v2048;

    // 0x140b23193: add rdx, r13
    rdx = t2;

    // 0x140b23196: mov r10, rdx
    r10 = v4793;

    // 0x140b23199: imul r11, qword ptr [r9 + 0xe8]
    r11 = v2051;

    // 0x140b231a8: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x140b231af: add rdx, r13
    rdx = t3;

    // 0x140b231c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3215;

    // 0x140b231dc: mov r8, qword ptr [rbp - 0x68]
    r8 = v3400;

    // 0x140b231e7: mov rcx, r8
    rcx = v4878;

    // 0x140b231ee: mov rsi, r8
    rsi = v4878;

    // 0x140b231f8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3328;

    // 0x140b2320e: mov rdx, rsi
    rdx = v4938;

    // 0x140b23223: sub rcx, rdi
    rcx = v4962;

    // 0x140b2322a: add rcx, rdi
    rcx = v4958;

    // 0x140b2322d: sub rdx, rcx
    rdx = v4945;

    // 0x140b23241: add rdi, rcx
    rdi = v4976;

    // 0x140b2324e: xor rax, rdx
    rax = v5014;

    // 0x140b23255: mov rcx, rax
    rcx = v5023;

    // 0x140b2325c: mov r8, rax
    r8 = v5023;

    // 0x140b2327e: sub rsi, rdi
    rsi = v5081;

    // 0x140b23281: mov r15, qword ptr [rbp - 0x28]
    r15 = v4411;

    // 0x140b23289: sub r8, rdi
    r8 = v5063;

    // 0x140b2328c: sub r8, rsi
    r8 = v5097;

    // 0x140b23299: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4038;

    // 0x140b232a0: xor r9, rdx
    r9 = v5113;

    // 0x140b232a7: mov rcx, r9
    rcx = v5124;

    // 0x140b232ae: mov r11, r9
    r11 = v5124;

    // 0x140b232d3: mov r12, qword ptr [rbp - 0x98]
    r12 = v4010;

    // 0x140b232e2: add r9, rdi
    r9 = v5006;

    // 0x140b232e5: mov rdx, r11
    rdx = v5174;

    // 0x140b232e8: sub rdx, rdi
    rdx = v5208;

    // 0x140b232eb: sub rdx, rsi
    rdx = v5210;

    // 0x140b232ee: sub rdx, rcx
    rdx = v5218;

    // 0x140b232fb: sub rcx, r9
    rcx = v5234;

    // 0x140b232fe: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4353;

    // 0x140b23309: sub rdx, rcx
    rdx = v5226;

    // 0x140b23319: mov r11, qword ptr [rbp - 0x38]
    r11 = v2673;

    // 0x140b2331d: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x140b23324: add r9, rdx
    r9 = v5270;

    // 0x140b23327: add r9, rcx
    r9 = v5283;

    // 0x140b2332a: mov rax, qword ptr [rbp - 0xb8]
    rax = v4333;

    // 0x140b23335: add r9, rsi
    r9 = v5291;

    // 0x140b2333f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4909;

    // 0x140b23343: mov rcx, rbx
    rcx = v5324;

    // 0x140b23346: or rcx, r12
    rcx = v5192;

    // 0x140b23349: or rcx, qword ptr [rbp - 0x50]
    rcx = v4424;

    // 0x140b23359: or rax, rdi
    rax = v5244;

    // 0x140b23360: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x140b23364: mov rax, r11
    rax = v5268;

    // 0x140b2336d: mov r11d, edx
    r11 = t4;

    // 0x140b23370: and r11d, r8d
    r11 = t5;

    // 0x140b23373: mov ecx, edx
    rcx = t6;

    // 0x140b23375: and ecx, 0x38dc8b
    rcx = t7;

    // 0x140b2337b: add ecx, ecx
    rcx = t8;

    // 0x140b2337d: lea r14d, [rdx + 0x78dc8b]
    r14 = t9;

    // 0x140b23384: and r14d, r8d
    r14 = t10;

    // 0x140b23387: neg ecx
    rcx = t11;

    // 0x140b23389: add ecx, edx
    rcx = t12;

    // 0x140b2338b: add ecx, 0x78dc8b
    rcx = t13;

    // 0x140b23391: and ecx, r8d
    rcx = t14;

    // 0x140b23394: mov rsi, rdx
    rsi = v5386;

    // 0x140b23397: shr rsi, 0x17
    rsi = t15;

    // 0x140b2339b: mov edi, esi
    rdi = t16;

    // 0x140b2339d: and edi, r8d
    rdi = t17;

    // 0x140b233a0: mov r9, rdx
    r9 = v5386;

    // 0x140b233a3: shr r9, 0x16
    r9 = t18;

    // 0x140b233a7: and r9d, 0x1223cd
    r9 = t19;

    // 0x140b233b4: seta r10b
    r10 = t20;

    // 0x140b233bb: adc esi, 0x911e6
    rsi = t21;

    // 0x140b233c1: mov r14d, esi
    r14 = t21;

    // 0x140b233c4: sub r14d, r9d
    r14 = t22;

    // 0x140b233c7: sub r14d, r10d
    r14 = t23;

    // 0x140b233ca: mov r11d, r14d
    r11 = t23;

    // 0x140b233cd: shl r14, 0x17
    r14 = t24;

    // 0x140b233d1: or rcx, r14
    rcx = t25;

    // 0x140b233d4: and r11d, r8d
    r11 = t26;

    // 0x140b233d7: and esi, r8d
    rsi = t27;

    // 0x140b233da: mov r8, rdx
    r8 = v5386;

    // 0x140b233dd: shr r8, 0x2e
    r8 = t28;

    // 0x140b233e1: shr rdx, 0x2d
    rdx = t29;

    // 0x140b233e5: and edx, 0x5a26
    rdx = t30;

    // 0x140b233ee: add r9d, r10d
    r9 = t31;

    // 0x140b233f1: sete r14b
    r14 = t32;

    // 0x140b233f5: and r14d, r10d
    r14 = t33;

    // 0x140b233fe: seta r9b
    r9 = t34;

    // 0x140b23402: or r9d, r14d
    r9 = t35;

    // 0x140b23405: or r9d, edx
    r9 = t36;

    // 0x140b2340a: adc r8d, 0
    r8 = t37;

    // 0x140b2340e: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x140b23412: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x140b2342a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2967;

    // 0x140b23435: sub r8d, r9d
    r8 = t38;

    // 0x140b23442: and rax, rcx
    rax = t39;

    // 0x140b23445: add r8d, 0x22d13
    r8 = t40;

    // 0x140b2344c: shl r8, 0x2e
    r8 = t41;

    // 0x140b23450: or rax, r8
    rax = t42;

    // 0x140b23453: add rax, r13
    rax = t43;

    // 0x140b2346f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5353;

    // 0x140b23473: sub rax, rcx
    rax = v5754;

    // 0x140b23476: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5368;

    // 0x140b2347e: add rcx, r8
    rcx = v5775;

    // 0x140b23481: add rcx, rax
    rcx = v5810;

    // 0x140b23492: imul rax, rdx
    rax = t44;

    // 0x140b2349d: sub rax, rdi
    rax = v5839;

    // 0x140b234a4: add rax, rdi
    rax = v5711;

    // 0x140b234b1: imul rcx, rdx
    rcx = t45;

    // 0x140b234b5: sub rdx, rax
    rdx = v5692;

    // 0x140b234b8: mov r9, qword ptr [rbp - 0x30]
    r9 = v4393;

    // 0x140b234c0: sub rcx, rax
    rcx = v5876;

    // 0x140b234c3: sub rcx, r9
    rcx = v5894;

    // 0x140b234c6: sub rdx, r9
    rdx = v5880;

    // 0x140b234c9: add r9, rax
    r9 = v5866;

    // 0x140b234cc: or r12, r15
    r12 = v5091;

    // 0x140b234da: sub rdx, rcx
    rdx = v5910;

    // 0x140b234dd: add r9, rcx
    r9 = v5944;

    // 0x140b234e4: add r9, rdx
    r9 = v5964;

    // 0x140b234ec: mov rdi, qword ptr [rbp - 8]
    rdi = v2910;

    // 0x140b234f0: mov r15, rdi
    r15 = v5978;

    // 0x140b23504: mov rax, r13
    rax = v6003;

    // 0x140b23519: add rax, rcx
    rax = v6016;

    // 0x140b23523: mov r12, rsi
    r12 = v6039;

    // 0x140b2352a: add r12, rax
    r12 = v6031;

    // 0x140b2356c: mov r8, r14
    r8 = v6080;

    // 0x140b2358d: mov rcx, rax
    rcx = v6139;

    // 0x140b235e4: mov rdx, qword ptr [rbp - 8]
    rdx = v2910;

    // 0x140b23609: mov rdi, r14
    rdi = v6080;

    // 0x140b23613: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6062;

    // 0x140b2362f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4597;

    // 0x140b23633: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4733;

    // 0x140b2365f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5305;

    // 0x140b23672: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x140b23679: mov r8, qword ptr [rbp - 0x10]
    r8 = v5818;

    // 0x140b23688: mov r8, qword ptr [rbp - 0x110]
    r8 = v4803;

    // 0x140b236d8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4909;

    // 0x140b236dc: mov rax, qword ptr [rbp - 0x30]
    rax = v4393;

    // 0x140b236e0: or rax, rdx
    rax = v6656;

    // 0x140b236ed: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5694;

    // 0x140b236f4: imul r13, r12
    r13 = t46;

    // 0x140b236f8: sub r12, rdi
    r12 = t47;

    // 0x140b236ff: mov rbx, rdi
    rbx = v6649;

    // 0x140b2370f: mov r10, qword ptr [rbp - 8]
    r10 = v2910;

    // 0x140b2371a: mov rcx, r10
    rcx = v6705;

    // 0x140b23721: mov r14, rbx
    r14 = v6689;

    // 0x140b23724: sub r14, rcx
    r14 = v6719;

    // 0x140b23727: add rax, r14
    rax = v6721;

    // 0x140b2372a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3645;

    // 0x140b23735: add rcx, rax
    rcx = v6739;

    // 0x140b23738: sub rbx, r12
    rbx = v6689;

    // 0x140b2373b: add r13, rbx
    r13 = t48;

    // 0x140b2373e: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5926;

    // 0x140b23757: mov r9, r11
    r9 = v6490;

    // 0x140b2375a: add r9, rsi
    r9 = v6779;

    // 0x140b23765: sub rsi, r9
    rsi = v6775;

    // 0x140b23772: add r8, rsi
    r8 = v6812;

    // 0x140b23775: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3674;

    // 0x140b23780: sub rsi, r8
    rsi = v6804;

    // 0x140b2378d: add r9, rsi
    r9 = v6836;

    // 0x140b23794: or r15, r11
    r15 = v6822;

    // 0x140b23797: sub r10, rcx
    r10 = v6705;

    // 0x140b2379e: add r14, qword ptr [rbp - 0xc8]
    r14 = v6721;

    // 0x140b237a5: sub r14, rax
    r14 = v6869;

    // 0x140b237a8: add rcx, rdi
    rcx = v6649;

    // 0x140b237ab: add rcx, r10
    rcx = v6885;

    // 0x140b237ae: sub r14, r10
    r14 = v6877;

    // 0x140b237b1: mov r10, qword ptr [rbp - 0x20]
    r10 = v5368;

    // 0x140b237b9: add r14, rcx
    r14 = v6893;

    // 0x140b237bc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x140b237c7: mov rax, qword ptr [rbp - 0x78]
    rax = v4820;

    // 0x140b237cb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5335;

    // 0x140b237d3: mov r15, qword ptr [rbp - 0x88]
    r15 = v5754;

    // 0x140b237da: sub r15, rcx
    r15 = v6944;

    // 0x140b237dd: sub rax, rcx
    rax = v6936;

    // 0x140b237e0: add rcx, qword ptr [rbp - 0x40]
    rcx = v5775;

    // 0x140b237e4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4353;

    // 0x140b237ef: sub rax, r15
    rax = v6954;

    // 0x140b237f2: add rcx, r15
    rcx = v6962;

    // 0x140b237f5: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4333;

    // 0x140b23800: add rcx, rax
    rcx = v6984;

    // 0x140b2380a: add rdi, r12
    rdi = v6649;

    // 0x140b2380d: add rbx, qword ptr [rbp - 0x100]
    rbx = v6751;

    // 0x140b23814: add rdi, r13
    rdi = v7017;

    // 0x140b23817: sub rbx, r13
    rbx = v7025;

    // 0x140b2381e: add rbx, rdi
    rbx = v7033;

    // 0x140b23828: mov r12, rdx
    r12 = v6923;

    // 0x140b23835: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4763;

    // 0x140b23844: add rax, rcx
    rax = v7076;

    // 0x140b23847: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4938;

    // 0x140b2386c: sub rdi, rcx
    rdi = v7124;

    // 0x140b23874: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5063;

    // 0x140b2387b: sub rdx, rcx
    rdx = v7146;

    // 0x140b2387e: sub rdx, rdi
    rdx = v7154;

    // 0x140b23881: mov r10, rdx
    r10 = v7162;

    // 0x140b23899: mov r10, qword ptr [rbp - 0x60]
    r10 = v5174;

    // 0x140b238a0: sub r10, rcx
    r10 = v7188;

    // 0x140b238a3: sub r10, rdi
    r10 = v7196;

    // 0x140b238a6: sub r10, rdx
    r10 = v7204;

    // 0x140b238a9: mov r11, r10
    r11 = v7212;

    // 0x140b238bd: add rax, rcx
    rax = v7232;

    // 0x140b238c0: add rax, rdi
    rax = v7240;

    // 0x140b238c3: add rax, rdx
    rax = v7248;

    // 0x140b238d7: add rcx, r10
    rcx = v7266;

    // 0x140b238f1: sub rsi, r9
    rsi = v6828;

    // 0x140b238fe: add rcx, rsi
    rcx = v7311;

    // 0x140b23905: sub rsi, rcx
    rsi = v7303;

    // 0x140b23912: add rdx, rsi
    rdx = v7333;

    // 0x140b23919: add rax, qword ptr [rbp - 0x90]
    rax = v4658;

    // 0x140b23920: add rax, qword ptr [rbp - 8]
    rax = v7347;

    // 0x140b23924: add rax, r8
    rax = v7355;

    // 0x140b23927: add rax, r9
    rax = v7363;

    // 0x140b2392a: add rax, rcx
    rax = v7371;

    // 0x140b2392d: add rax, rdx
    rax = v7379;

    // 0x140b23948: pop rbp
    rbp = v2057;

    // 0x140420295: mov rsp, r12
    rsp = v7072;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6520;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5968;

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
    r9 = v6546;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6915;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6998;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7053;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026dc3: mov rsi, rcx
    rsi = v7439;

    // 0x140026dd0: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140026dda: mov r10, r8
    r10 = v7445;

    // 0x140026ddd: imul r10, r9
    r10 = 0x0;

    // 0x140026de1: mov rbx, r10
    rbx = v7581;

    // 0x140026de8: mov rcx, r10
    rcx = v7581;

    // 0x140026df2: xor rbx, r10
    rbx = v7603;

    // 0x140026df9: xor rbx, r8
    rbx = v7617;

    // 0x140026dff: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140026e20: xor rdi, r8
    rdi = v7647;

    // 0x140026e23: xor rdi, rcx
    rdi = v7649;

    // 0x140026e26: imul rbx, rax
    rbx = 0x0;

    // 0x140026e31: sub rax, rbx
    rax = v7667;

    // 0x140026e34: mov rcx, rdi
    rcx = v7656;

    // 0x140026e37: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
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
    *(uint8_t*)0x7fff001fee77 = t56;
    *(uint8_t*)0x7fff001fee76 = t57;
    *(uint8_t*)0x7fff001fee75 = t58;
    *(uint8_t*)0x7fff001fee74 = t59;
    *(uint8_t*)0x7fff001fee73 = t60;
    *(uint8_t*)0x7fff001fee72 = t61;
    *(uint8_t*)0x7fff001fee71 = t62;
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
    *(uint8_t*)0x7fff001fee97 = t63;
    *(uint8_t*)0x7fff001fee96 = t64;
    *(uint8_t*)0x7fff001fee95 = t65;
    *(uint8_t*)0x7fff001fee94 = t66;
    *(uint8_t*)0x7fff001fee93 = t67;
    *(uint8_t*)0x7fff001fee92 = t68;
    *(uint8_t*)0x7fff001fee91 = t69;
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
    *(uint8_t*)0x7fff001feecf = t70;
    *(uint8_t*)0x7fff001feece = t71;
    *(uint8_t*)0x7fff001feecd = t72;
    *(uint8_t*)0x7fff001feecc = t73;
    *(uint8_t*)0x7fff001feecb = t74;
    *(uint8_t*)0x7fff001feeca = t75;
    *(uint8_t*)0x7fff001feec9 = t76;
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
    *(uint8_t*)0x7fff001fef67 = t105;
    *(uint8_t*)0x7fff001fef66 = t106;
    *(uint8_t*)0x7fff001fef65 = t107;
    *(uint8_t*)0x7fff001fef64 = t108;
    *(uint8_t*)0x7fff001fef63 = t109;
    *(uint8_t*)0x7fff001fef62 = t110;
    *(uint8_t*)0x7fff001fef61 = t111;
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

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t126;
    *(uint8_t*)0x7fff001fefb6 = t127;
    *(uint8_t*)0x7fff001fefb5 = t128;
    *(uint8_t*)0x7fff001fefb4 = t129;
    *(uint8_t*)0x7fff001fefb3 = t130;
    *(uint8_t*)0x7fff001fefb2 = t131;
    *(uint8_t*)0x7fff001fefb1 = t132;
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

    // 0x140405958: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14180a1a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14180a1b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b22af0: push rbp
    *(uint8_t*)0x7fff001fee37 = t105;
    *(uint8_t*)0x7fff001fee36 = t106;
    *(uint8_t*)0x7fff001fee35 = t107;
    *(uint8_t*)0x7fff001fee34 = t108;
    *(uint8_t*)0x7fff001fee33 = t109;
    *(uint8_t*)0x7fff001fee32 = t110;
    *(uint8_t*)0x7fff001fee31 = t111;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b22b25: cmp r13, rax
    *(bytes<0>*)<sym> = 0xedb836d5bccd75a8;

    // 0x140b22b36: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x140b22b3a: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140b22b61: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6ed11f50f5278a92;

    // 0x140b22b6a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2895;

    // 0x140b22ba3: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2967;

    // 0x140b22c17: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3106;

    // 0x140b22c1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3124;

    // 0x140b22c4e: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3075;

    // 0x140b22c64: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3215;

    // 0x140b22c6b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3233;

    // 0x140b22cad: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6eb7b81c82110098;

    // 0x140b22cb3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3328;

    // 0x140b22d31: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3400;

    // 0x140b22d64: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3438;

    // 0x140b22db7: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x140b22dbe: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3645;

    // 0x140b22dd3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3674;

    // 0x140b22de4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc1bb7a503dc29954;

    // 0x140b22dea: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140b22eab: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2910;

    // 0x140b22edd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xebb4dd72ae94555e;

    // 0x140b22eed: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4010;

    // 0x140b22f70: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4038;

    // 0x140b22ffc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd2dce39e128fcd24;

    // 0x140b2300f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4333;

    // 0x140b2301a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4353;

    // 0x140b23040: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4393;

    // 0x140b23048: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4411;

    // 0x140b2304f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4424;

    // 0x140b230d8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4558;

    // 0x140b230e9: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4597;

    // 0x140b23126: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v4658;

    // 0x140b2316c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x2;
    *(uint8_t*)0x7fff001fed29 = 0x6d;
    *(uint64_t*)0x7fff001fed28 = v4733;

    // 0x140b2317e: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xf2;
    *(uint8_t*)0x7fff001fedb6 = 0x13;
    *(uint8_t*)0x7fff001fedb5 = 0x2;
    *(uint8_t*)0x7fff001fedb4 = 0x83;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0xf1;
    *(uint8_t*)0x7fff001fedb1 = 0x90;
    *(uint64_t*)0x7fff001fedb0 = v4763;

    // 0x140b231a1: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t133;
    *(uint8_t*)0x7fff001fed26 = t134;
    *(uint8_t*)0x7fff001fed25 = t135;
    *(uint8_t*)0x7fff001fed24 = t136;
    *(uint8_t*)0x7fff001fed23 = t137;
    *(uint8_t*)0x7fff001fed22 = t138;
    *(uint8_t*)0x7fff001fed21 = t139;
    *(uint64_t*)0x7fff001fed20 = v4803;

    // 0x140b231b2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t140;
    *(uint8_t*)0x7fff001fedbe = t141;
    *(uint8_t*)0x7fff001fedbd = t142;
    *(uint8_t*)0x7fff001fedbc = t143;
    *(uint8_t*)0x7fff001fedbb = t144;
    *(uint8_t*)0x7fff001fedba = t145;
    *(uint8_t*)0x7fff001fedb9 = t146;
    *(uint64_t*)0x7fff001fedb8 = v4820;

    // 0x140b231ff: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4909;

    // 0x140b23211: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x4c;
    *(uint8_t*)0x7fff001fedc6 = 0xf1;
    *(uint8_t*)0x7fff001fedc5 = 0x94;
    *(uint8_t*)0x7fff001fedc4 = 0x22;
    *(uint8_t*)0x7fff001fedc3 = 0xb7;
    *(uint8_t*)0x7fff001fedc2 = 0x78;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v4938;

    // 0x140b23270: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x1b;
    *(uint8_t*)0x7fff001fedce = 0xc8;
    *(uint8_t*)0x7fff001fedcd = 0x34;
    *(uint8_t*)0x7fff001fedcc = 0x8c;
    *(uint8_t*)0x7fff001fedcb = 0x75;
    *(uint8_t*)0x7fff001fedca = 0x29;
    *(uint8_t*)0x7fff001fedc9 = 0x1e;
    *(uint64_t*)0x7fff001fedc8 = v5063;

    // 0x140b232cf: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x5f;
    *(uint8_t*)0x7fff001fedd6 = 0x14;
    *(uint8_t*)0x7fff001fedd5 = 0xc7;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0xcd;
    *(uint8_t*)0x7fff001fedd2 = 0x5a;
    *(uint8_t*)0x7fff001fedd1 = 0x3a;
    *(uint64_t*)0x7fff001fedd0 = v5174;

    // 0x140b23320: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x11;
    *(uint8_t*)0x7fff001fedde = 0x40;
    *(uint8_t*)0x7fff001feddd = 0x7b;
    *(uint8_t*)0x7fff001feddc = 0xf;
    *(uint8_t*)0x7fff001feddb = 0x50;
    *(uint8_t*)0x7fff001fedda = 0xc3;
    *(uint8_t*)0x7fff001fedd9 = 0xcd;
    *(uint64_t*)0x7fff001fedd8 = v5270;

    // 0x140b23338: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x11;
    *(uint8_t*)0x7fff001fed3e = 0x40;
    *(uint8_t*)0x7fff001fed3d = 0x7b;
    *(uint8_t*)0x7fff001fed3c = 0xf;
    *(uint8_t*)0x7fff001fed3b = 0x50;
    *(uint8_t*)0x7fff001fed3a = 0xc3;
    *(uint8_t*)0x7fff001fed39 = 0xcd;
    *(uint64_t*)0x7fff001fed38 = v5305;

    // 0x140b2334d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5335;

    // 0x140b23355: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5353;

    // 0x140b2335c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5368;

    // 0x140b2336d: mov r11d, edx
    *(bytes<0>*)<sym> = t147;

    // 0x140b23370: and r11d, r8d
    *(bytes<0>*)<sym> = t148;

    // 0x140b23373: mov ecx, edx
    *(bytes<0>*)<sym> = t147;

    // 0x140b23375: and ecx, 0x38dc8b
    *(bytes<0>*)<sym> = t149;

    // 0x140b2337b: add ecx, ecx
    *(bytes<0>*)<sym> = t150;

    // 0x140b2337d: lea r14d, [rdx + 0x78dc8b]
    *(bytes<0>*)<sym> = t151;

    // 0x140b23384: and r14d, r8d
    *(bytes<0>*)<sym> = t152;

    // 0x140b23387: neg ecx
    *(bytes<0>*)<sym> = t153;

    // 0x140b23389: add ecx, edx
    *(bytes<0>*)<sym> = t154;

    // 0x140b2338b: add ecx, 0x78dc8b
    *(bytes<0>*)<sym> = t155;

    // 0x140b23391: and ecx, r8d
    *(bytes<0>*)<sym> = t156;

    // 0x140b2339b: mov edi, esi
    *(bytes<0>*)<sym> = t157;

    // 0x140b2339d: and edi, r8d
    *(bytes<0>*)<sym> = t158;

    // 0x140b233a7: and r9d, 0x1223cd
    *(bytes<0>*)<sym> = t159;

    // 0x140b233b1: cmp ecx, r14d
    *(bytes<0>*)<sym> = t160;

    // 0x140b233b8: cmp r14d, r11d
    *(bytes<0>*)<sym> = t161;

    // 0x140b233bb: adc esi, 0x911e6
    *(bytes<0>*)<sym> = t162;

    // 0x140b233c4: sub r14d, r9d
    *(bytes<0>*)<sym> = t163;

    // 0x140b233c7: sub r14d, r10d
    *(bytes<0>*)<sym> = t164;

    // 0x140b233d4: and r11d, r8d
    *(bytes<0>*)<sym> = t165;

    // 0x140b233d7: and esi, r8d
    *(bytes<0>*)<sym> = t166;

    // 0x140b233e5: and edx, 0x5a26
    *(bytes<0>*)<sym> = t167;

    // 0x140b233ee: add r9d, r10d
    *(bytes<0>*)<sym> = t168;

    // 0x140b233f5: and r14d, r10d
    *(bytes<0>*)<sym> = t169;

    // 0x140b233fb: cmp r11d, esi
    *(bytes<0>*)<sym> = t170;

    // 0x140b23402: or r9d, r14d
    *(bytes<0>*)<sym> = t171;

    // 0x140b23405: or r9d, edx
    *(bytes<0>*)<sym> = t172;

    // 0x140b23408: cmp esi, edi
    *(bytes<0>*)<sym> = t173;

    // 0x140b2340a: adc r8d, 0
    *(bytes<0>*)<sym> = t174;

    // 0x140b23419: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t175;
    *(uint8_t*)0x7fff001fed46 = t176;
    *(uint8_t*)0x7fff001fed45 = t177;
    *(uint8_t*)0x7fff001fed44 = t178;
    *(uint8_t*)0x7fff001fed43 = t179;
    *(uint8_t*)0x7fff001fed42 = t180;
    *(uint8_t*)0x7fff001fed41 = t181;
    *(uint64_t*)0x7fff001fed40 = v5694;

    // 0x140b23435: sub r8d, r9d
    *(bytes<0>*)<sym> = t182;

    // 0x140b23445: add r8d, 0x22d13
    *(bytes<0>*)<sym> = t183;

    // 0x140b23456: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t184;
    *(uint8_t*)0x7fff001fedae = t185;
    *(uint8_t*)0x7fff001fedad = t186;
    *(uint8_t*)0x7fff001fedac = t187;
    *(uint8_t*)0x7fff001fedab = t188;
    *(uint8_t*)0x7fff001fedaa = t189;
    *(uint8_t*)0x7fff001feda9 = t190;
    *(uint64_t*)0x7fff001feda8 = v5754;

    // 0x140b2346b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v5775;

    // 0x140b23484: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v5818;

    // 0x140b23496: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5711;

    // 0x140b234cf: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5926;

    // 0x140b23512: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6016;

    // 0x140b2353a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6062;

    // 0x140b23580: cmp ecx, 0xbe3c01
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2358b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b23593: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140b235b9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x3e;
    *(uint8_t*)0x7fff001fed5c = 0x88;
    *(uint8_t*)0x7fff001fed5b = 0xfb;
    *(uint8_t*)0x7fff001fed5a = 0xbe;
    *(uint8_t*)0x7fff001fed59 = 0x3c;
    *(uint64_t*)0x7fff001fed58 = v6269;

    // 0x140b235c7: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b235cf: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2361a: cmp qword ptr [rbp - 0xe0], rcx
    *(bytes<0>*)<sym> = v6016;

    // 0x140b2363a: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6d;
    *(uint64_t*)0x7fff001ff008 = v6435;

    // 0x140b2363e: cmp r14, rcx
    *(bytes<0>*)<sym> = v6080;

    // 0x140b2364e: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2366e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0x19;
    *(uint8_t*)0x7fff001feded = 0xe6;
    *(uint8_t*)0x7fff001fedec = 0xa5;
    *(uint8_t*)0x7fff001fedeb = 0x2b;
    *(uint8_t*)0x7fff001fedea = 0x15;
    *(uint8_t*)0x7fff001fede9 = 0x22;
    *(uint64_t*)0x7fff001fede8 = v6494;

    // 0x140b23676: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = 0x25;
    *(uint8_t*)0x7fff001fee46 = 0x19;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0xa5;
    *(uint8_t*)0x7fff001fee43 = 0x2b;
    *(uint8_t*)0x7fff001fee42 = 0x15;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v6494;

    // 0x140b2367d: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6520;

    // 0x140b23681: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5968;

    // 0x140b2368f: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v6546;

    // 0x140b236a4: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b23761: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6789;

    // 0x140b237c0: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x7b;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0x3e;
    *(uint8_t*)0x7fff001fef34 = 0x88;
    *(uint8_t*)0x7fff001fef33 = 0xfb;
    *(uint8_t*)0x7fff001fef32 = 0xbe;
    *(uint8_t*)0x7fff001fef31 = 0x3c;
    *(uint64_t*)0x7fff001fef30 = v6915;

    // 0x140b23803: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v6998;

    // 0x140b23821: mov qword ptr [rdx + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x7b;
    *(uint8_t*)0x7fff001fefb6 = 0xd8;
    *(uint8_t*)0x7fff001fefb5 = 0x3e;
    *(uint8_t*)0x7fff001fefb4 = 0x88;
    *(uint8_t*)0x7fff001fefb3 = 0xfb;
    *(uint8_t*)0x7fff001fefb2 = 0xbe;
    *(uint8_t*)0x7fff001fefb1 = 0x3c;
    *(uint64_t*)0x7fff001fefb0 = v7053;

    // 0x140b238da: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7278;

    // 0x140420298: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x14042029d;

    // 0x1404202a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1404202a9;

    // 0x140026dba: push r14
    *(uint8_t*)0x7fff001feff7 = t198;
    *(uint8_t*)0x7fff001feff6 = t199;
    *(uint8_t*)0x7fff001feff5 = t200;
    *(uint8_t*)0x7fff001feff4 = t201;
    *(uint8_t*)0x7fff001feff3 = t202;
    *(uint8_t*)0x7fff001feff2 = t203;
    *(uint8_t*)0x7fff001feff1 = t204;
    *(uint64_t*)0x7fff001feff0 = v7451;

    // 0x140026dbc: push rsi
    *(uint8_t*)0x7fff001fefef = t205;
    *(uint8_t*)0x7fff001fefee = t206;
    *(uint8_t*)0x7fff001fefed = t207;
    *(uint8_t*)0x7fff001fefec = t208;
    *(uint8_t*)0x7fff001fefeb = t209;
    *(uint8_t*)0x7fff001fefea = t210;
    *(uint8_t*)0x7fff001fefe9 = t211;
    *(uint64_t*)0x7fff001fefe8 = v7459;

    // 0x140026dbd: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint64_t*)0x7fff001fefe0 = v7491;

    // 0x140026dbe: push rbx
    *(uint8_t*)0x7fff001fefdf = t212;
    *(uint8_t*)0x7fff001fefde = t213;
    *(uint8_t*)0x7fff001fefdd = t214;
    *(uint8_t*)0x7fff001fefdc = t215;
    *(uint8_t*)0x7fff001fefdb = t216;
    *(uint8_t*)0x7fff001fefda = t217;
    *(uint8_t*)0x7fff001fefd9 = t218;
    *(uint64_t*)0x7fff001fefd8 = v7489;

    // 0x140026dfc: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0a7 = 0x7b;
    *(uint8_t*)0x7fff001ff0a6 = 0xd8;
    *(uint8_t*)0x7fff001ff0a5 = 0x3e;
    *(uint8_t*)0x7fff001ff0a4 = 0x88;
    *(uint8_t*)0x7fff001ff0a3 = 0xfb;
    *(uint8_t*)0x7fff001ff0a2 = 0xbe;
    *(uint8_t*)0x7fff001ff0a1 = 0x3c;
    *(uint64_t*)0x7fff001ff0a0 = v7495;

    // 0x140026e37: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x6e;
    *(uint64_t*)0x7fff001fefa8 = 0x140026e39;

    // 0x322b831fd4ac6c34: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = 0xc4;
```
