# Devirtualized pseudocode — chain driver_1404647f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404647f8` |
| seed | `0x1b86ed1e9d742e37` |
| insns_emulated | `3178` |
| expected_insns | `483` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbdb53ba2fbff2d01` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 486 |
| raw mem_writes | 6154 |
| stmts after lifting | 1512 |
| constant-only writes before fold | 936 |
| constant-only writes after fold  | 936 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 390 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xf62d3959609baac0
   rcx = 0xd0a07e0f3baaf3aa
   rdx = 0xbdb53ba2fbff18a5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xbdb53ba2fbff2d03
```

## CSE common sub-expressions

```
    t1 = (v2907 ^ v2403)
    t2 = (v3527 - v4191)
    t3 = -(v4231)
    t4 = (v4319 - v4321)
    t5 = (v4377 & v4375)
    t6 = (v4365 & v4375)
    t7 = (v4393 >> 0x24)
    t8 = zext<?>(v4411)
    t9 = zext<?>(v4427)
   t10 = zext<?>(v4451)
   t11 = (v4452 << 0x24)
   t12 = (v4354 - v4478)
   t13 = (v4520 + v4478)
   t14 = (v4574 * v4478)
   t15 = (v4478 - v4580)
   t16 = (v4576 - v4580)
   t17 = (v4716 * v4696)
   t18 = (v4796 - v4794)
   t19 = -(v4794)
   t20 = (v5221 * v5219)
   t21 = (v5227 >> 0x20)
   t22 = (v5236 >> 0x3c)
   t23 = (v5229 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t24 = (v5245 ^ v5223)
   t25 = (v5252 * v5219)
   t26 = (v5259 ^ v5163)
   t27 = concat(extract<63:8>(v5157), 0x0)
   t28 = (v5274 * v5263)
   t29 = (v5280 ^ v5163)
   t30 = (v5282 ^ v5276)
   t31 = (v5296 * v5263)
   t32 = (v5302 - v5298)
   t33 = extract<63:56>(v2048)
   t34 = extract<55:48>(v2048)
   t35 = extract<47:40>(v2048)
   t36 = extract<39:32>(v2048)
   t37 = extract<31:24>(v2048)
   t38 = extract<23:16>(v2048)
   t39 = extract<15:8>(v2048)
   t40 = extract<63:56>(v2050)
   t41 = extract<55:48>(v2050)
   t42 = extract<47:40>(v2050)
   t43 = extract<39:32>(v2050)
   t44 = extract<31:24>(v2050)
   t45 = extract<23:16>(v2050)
   t46 = extract<15:8>(v2050)
   t47 = extract<63:56>(v2054)
   t48 = extract<55:48>(v2054)
   t49 = extract<47:40>(v2054)
   t50 = extract<39:32>(v2054)
   t51 = extract<31:24>(v2054)
   t52 = extract<23:16>(v2054)
   t53 = extract<15:8>(v2054)
   t54 = extract<63:56>(v2058)
   t55 = extract<55:48>(v2058)
   t56 = extract<47:40>(v2058)
   t57 = extract<39:32>(v2058)
   t58 = extract<31:24>(v2058)
   t59 = extract<23:16>(v2058)
   t60 = extract<15:8>(v2058)
   t61 = extract<63:56>(v2056)
   t62 = extract<55:48>(v2056)
   t63 = extract<47:40>(v2056)
   t64 = extract<39:32>(v2056)
   t65 = extract<31:24>(v2056)
   t66 = extract<23:16>(v2056)
   t67 = extract<15:8>(v2056)
   t68 = extract<63:56>(v2051)
   t69 = extract<55:48>(v2051)
   t70 = extract<47:40>(v2051)
   t71 = extract<39:32>(v2051)
   t72 = extract<31:24>(v2051)
   t73 = extract<23:16>(v2051)
   t74 = extract<15:8>(v2051)
   t75 = extract<63:56>(v2053)
   t76 = extract<55:48>(v2053)
   t77 = extract<47:40>(v2053)
   t78 = extract<39:32>(v2053)
   t79 = extract<31:24>(v2053)
   t80 = extract<23:16>(v2053)
   t81 = extract<15:8>(v2053)
   t82 = extract<63:56>(v2055)
   t83 = extract<55:48>(v2055)
   t84 = extract<47:40>(v2055)
   t85 = extract<39:32>(v2055)
   t86 = extract<31:24>(v2055)
   t87 = extract<23:16>(v2055)
   t88 = extract<15:8>(v2055)
   t89 = extract<63:56>(v2057)
   t90 = extract<55:48>(v2057)
   t91 = extract<47:40>(v2057)
   t92 = extract<39:32>(v2057)
   t93 = extract<31:24>(v2057)
   t94 = extract<23:16>(v2057)
   t95 = extract<15:8>(v2057)
   t96 = extract<63:56>(v2403)
   t97 = extract<55:48>(v2403)
   t98 = extract<47:40>(v2403)
   t99 = extract<39:32>(v2403)
  t100 = extract<31:24>(v2403)
  t101 = extract<23:16>(v2403)
  t102 = extract<15:8>(v2403)
  t103 = extract<63:56>(v2059)
  t104 = extract<55:48>(v2059)
  t105 = extract<47:40>(v2059)
  t106 = extract<39:32>(v2059)
  t107 = extract<31:24>(v2059)
  t108 = extract<23:16>(v2059)
  t109 = extract<15:8>(v2059)
  t110 = extract<63:56>(v2049)
  t111 = extract<55:48>(v2049)
  t112 = extract<47:40>(v2049)
  t113 = extract<39:32>(v2049)
  t114 = extract<31:24>(v2049)
  t115 = extract<23:16>(v2049)
  t116 = extract<15:8>(v2049)
  t117 = extract<63:56>(v3354)
  t118 = extract<55:48>(v3354)
  t119 = extract<47:40>(v3354)
  t120 = extract<39:32>(v3354)
  t121 = extract<31:24>(v3354)
  t122 = extract<23:16>(v3354)
  t123 = extract<15:8>(v3354)
  t124 = extract<63:56>(v3529)
  t125 = extract<55:48>(v3529)
  t126 = extract<47:40>(v3529)
  t127 = extract<39:32>(v3529)
  t128 = extract<31:24>(v3529)
  t129 = extract<23:16>(v3529)
  t130 = extract<15:8>(v3529)
  t131 = extract<63:56>(v3542)
  t132 = extract<55:48>(v3542)
  t133 = extract<47:40>(v3542)
  t134 = extract<39:32>(v3542)
  t135 = extract<31:24>(v3542)
  t136 = extract<23:16>(v3542)
  t137 = extract<15:8>(v3542)
  t138 = extract<63:56>(v3555)
  t139 = extract<55:48>(v3555)
  t140 = extract<47:40>(v3555)
  t141 = extract<39:32>(v3555)
  t142 = extract<31:24>(v3555)
  t143 = extract<23:16>(v3555)
  t144 = extract<15:8>(v3555)
  t145 = extract<63:56>(v3568)
  t146 = extract<55:48>(v3568)
  t147 = extract<47:40>(v3568)
  t148 = extract<39:32>(v3568)
  t149 = extract<31:24>(v3568)
  t150 = extract<23:16>(v3568)
  t151 = extract<15:8>(v3568)
  t152 = extract<63:56>(v3581)
  t153 = extract<55:48>(v3581)
  t154 = extract<47:40>(v3581)
  t155 = extract<39:32>(v3581)
  t156 = extract<31:24>(v3581)
  t157 = extract<23:16>(v3581)
  t158 = extract<15:8>(v3581)
  t159 = extract<63:56>(v3594)
  t160 = extract<55:48>(v3594)
  t161 = extract<47:40>(v3594)
  t162 = extract<39:32>(v3594)
  t163 = extract<31:24>(v3594)
  t164 = extract<23:16>(v3594)
  t165 = extract<15:8>(v3594)
  t166 = extract<63:56>(v3607)
  t167 = extract<55:48>(v3607)
  t168 = extract<47:40>(v3607)
  t169 = extract<39:32>(v3607)
  t170 = extract<31:24>(v3607)
  t171 = extract<23:16>(v3607)
  t172 = extract<15:8>(v3607)
  t173 = extract<63:56>(v3620)
  t174 = extract<55:48>(v3620)
  t175 = extract<47:40>(v3620)
  t176 = extract<39:32>(v3620)
  t177 = extract<31:24>(v3620)
  t178 = extract<23:16>(v3620)
  t179 = extract<15:8>(v3620)
  t180 = extract<63:56>(v4287)
  t181 = extract<55:48>(v4287)
  t182 = extract<47:40>(v4287)
  t183 = extract<39:32>(v4287)
  t184 = extract<31:24>(v4287)
  t185 = extract<23:16>(v4287)
  t186 = extract<15:8>(v4287)
  t187 = extract<31:0>(v4395)
  t188 = (v4386 - v4379)
  t189 = (extract<31:0>(v4395) + zext<?>(v4421))
  t190 = (v4427 - (v4411 + zext<?>(v4445)))
  t191 = extract<63:56>(v4344)
  t192 = extract<55:48>(v4344)
  t193 = extract<47:40>(v4344)
  t194 = extract<39:32>(v4344)
  t195 = extract<31:24>(v4344)
  t196 = extract<23:16>(v4344)
  t197 = extract<15:8>(v4344)
  t198 = extract<63:56>(v4524)
  t199 = extract<55:48>(v4524)
  t200 = extract<47:40>(v4524)
  t201 = extract<39:32>(v4524)
  t202 = extract<31:24>(v4524)
  t203 = extract<23:16>(v4524)
  t204 = extract<15:8>(v4524)
  t205 = extract<63:56>(v4622)
  t206 = extract<55:48>(v4622)
  t207 = extract<47:40>(v4622)
  t208 = extract<39:32>(v4622)
  t209 = extract<31:24>(v4622)
  t210 = extract<23:16>(v4622)
  t211 = extract<15:8>(v4622)
  t212 = extract<63:56>(v4740)
  t213 = extract<55:48>(v4740)
  t214 = extract<47:40>(v4740)
  t215 = extract<39:32>(v4740)
  t216 = extract<31:24>(v4740)
  t217 = extract<23:16>(v4740)
  t218 = extract<15:8>(v4740)
  t219 = extract<63:56>(v4840)
  t220 = extract<55:48>(v4840)
  t221 = extract<47:40>(v4840)
  t222 = extract<39:32>(v4840)
  t223 = extract<31:24>(v4840)
  t224 = extract<23:16>(v4840)
  t225 = extract<15:8>(v4840)
  t226 = extract<63:56>(v5127)
  t227 = extract<55:48>(v5127)
  t228 = extract<47:40>(v5127)
  t229 = extract<39:32>(v5127)
  t230 = extract<31:24>(v5127)
  t231 = extract<23:16>(v5127)
  t232 = extract<15:8>(v5127)
  t233 = extract<63:56>(v5157)
  t234 = extract<55:48>(v5157)
  t235 = extract<47:40>(v5157)
  t236 = extract<39:32>(v5157)
  t237 = extract<31:24>(v5157)
  t238 = extract<23:16>(v5157)
  t239 = extract<15:8>(v5157)
  t240 = extract<7:0>(v5298)
  t241 = (0x2 * extract<7:0>(v5298))
  t242 = (0x3 * extract<7:0>(v5298))
  t243 = (0x4 * extract<7:0>(v5298))
  t244 = (0x5 * extract<7:0>(v5298))
  t245 = (0x6 * extract<7:0>(v5298))
  t246 = (0x7 * extract<7:0>(v5298))
  t247 = (0x8 * extract<7:0>(v5298))
  t248 = (0x9 * extract<7:0>(v5298))
  t249 = (0xa * extract<7:0>(v5298))
  t250 = (0xb * extract<7:0>(v5298))
  t251 = (0xc * extract<7:0>(v5298))
  t252 = (0xd * extract<7:0>(v5298))
  t253 = (0xe * extract<7:0>(v5298))
  t254 = (0xf * extract<7:0>(v5298))
  t255 = (0x10 * extract<7:0>(v5298))
  t256 = (0x11 * extract<7:0>(v5298))
  t257 = (0x12 * extract<7:0>(v5298))
  t258 = (0x13 * extract<7:0>(v5298))
  t259 = (0x14 * extract<7:0>(v5298))
  t260 = (0x15 * extract<7:0>(v5298))
  t261 = (0x16 * extract<7:0>(v5298))
  t262 = (0x17 * extract<7:0>(v5298))
  t263 = (0x18 * extract<7:0>(v5298))
  t264 = (0x19 * extract<7:0>(v5298))
  t265 = (0x1a * extract<7:0>(v5298))
  t266 = (0x1b * extract<7:0>(v5298))
  t267 = (0x1c * extract<7:0>(v5298))
  t268 = (0x1d * extract<7:0>(v5298))
  t269 = (0x1e * extract<7:0>(v5298))
  t270 = (0x1f * extract<7:0>(v5298))
  t271 = (0x20 * extract<7:0>(v5298))
  t272 = (0x21 * extract<7:0>(v5298))
  t273 = (0x22 * extract<7:0>(v5298))
  t274 = (0x23 * extract<7:0>(v5298))
  t275 = (0x24 * extract<7:0>(v5298))
  t276 = (0x25 * extract<7:0>(v5298))
  t277 = (0x26 * extract<7:0>(v5298))
  t278 = (0x27 * extract<7:0>(v5298))
  t279 = (0x28 * extract<7:0>(v5298))
  t280 = (0x29 * extract<7:0>(v5298))
  t281 = (0x2a * extract<7:0>(v5298))
  t282 = (0x2b * extract<7:0>(v5298))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416dd372: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140232148: mov rbp, rsp
    rbp = v2770;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140232169: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1402321a3: mov rax, rdx
    rax = v2807;

    // 0x1402321ad: mov rdx, rsi
    rdx = v2805;

    // 0x1402321b0: mov rdi, rsi
    rdi = v2805;

    // 0x140232235: add rsi, rdx
    rsi = v2982;

    // 0x140232256: mov r11, rax
    r11 = v2851;

    // 0x140232281: add rax, rsi
    rax = v3068;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14023229a: mov rdi, rdx
    rdi = v3099;

    // 0x14023229d: xor rdi, r9
    rdi = v3101;

    // 0x1402322a4: mov rcx, rdi
    rcx = v3112;

    // 0x1402322ab: mov rsi, rdi
    rsi = v3112;

    // 0x1402322bf: mov rax, rdx
    rax = v3099;

    // 0x1402322c2: xor rax, r8
    rax = v3141;

    // 0x1402322c9: mov rcx, rax
    rcx = v3152;

    // 0x1402322d0: mov r14, rax
    r14 = v3152;

    // 0x1402322e8: mov rax, r14
    rax = v3199;

    // 0x1402322f5: mov r14, rdx
    r14 = v3099;

    // 0x1402322f8: mov r8, rdx
    r8 = v3099;

    // 0x1402322fb: xor r8, rdi
    r8 = v3205;

    // 0x140232302: mov rcx, r8
    rcx = v3218;

    // 0x140232309: mov rdx, r8
    rdx = v3218;

    // 0x140232327: mov r8, r14
    r8 = v3207;

    // 0x14023232a: mov rdi, r14
    rdi = v3207;

    // 0x140232334: xor r8, r9
    r8 = v3265;

    // 0x14023233b: mov rcx, r8
    rcx = v3289;

    // 0x140232342: mov r14, r8
    r14 = v3289;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t1;

    // 0x140232395: mov r9, r12
    r9 = v2673;

    // 0x1402323b7: xor rdi, r8
    rdi = v3437;

    // 0x1402323be: mov rcx, rdi
    rcx = v3446;

    // 0x1402323c5: mov r13, rdi
    r13 = v3446;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v2048;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v2057;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v2049;

    // 0x14023246c: mov r10, rcx
    r10 = v3643;

    // 0x14023247d: mov rsi, rdi
    rsi = v3637;

    // 0x140232480: xor rsi, rdx
    rsi = v3663;

    // 0x140232487: mov rcx, rsi
    rcx = v3674;

    // 0x14023248e: mov r13, rsi
    r13 = v3674;

    // 0x1402324a2: mov r14, rdi
    r14 = v3637;

    // 0x1402324a5: xor r14, rbx
    r14 = v3703;

    // 0x1402324ac: mov rcx, r14
    rcx = v3714;

    // 0x1402324b3: mov r15, r14
    r15 = v3714;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v2840;

    // 0x1402324e3: sub rdx, r12
    rdx = v3780;

    // 0x140232514: mov r15, rdi
    r15 = v3637;

    // 0x140232517: mov rbx, rdi
    rbx = v3637;

    // 0x14023251a: xor rbx, r11
    rbx = v3840;

    // 0x140232521: mov rcx, rbx
    rcx = v3853;

    // 0x140232528: mov r14, rbx
    r14 = v3853;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v2990;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3080;

    // 0x140232577: mov r10, r15
    r10 = v3842;

    // 0x14023257e: xor r10, rbx
    r10 = v3952;

    // 0x140232585: mov rcx, r10
    rcx = v3974;

    // 0x14023258c: mov r14, r10
    r14 = v3974;

    // 0x1402325c6: xor r15, r14
    r15 = v4051;

    // 0x1402325cd: mov rcx, r15
    rcx = v4060;

    // 0x1402325d4: mov r10, r15
    r10 = v4060;

    // 0x1402325ea: mov rcx, r10
    rcx = v4107;

    // 0x1402325ed: sub rcx, r12
    rcx = v4114;

    // 0x1402325f0: sub rcx, rdx
    rcx = v4116;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = v3514;

    // 0x140232604: add r12, rdx
    r12 = v4142;

    // 0x140232618: add rax, rsi
    rax = v4160;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3542;

    // 0x140232623: sub r8, rsi
    r8 = t2;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2851;

    // 0x140232630: mov rdx, r9
    rdx = v3635;

    // 0x14023263b: add r8, rsi
    r8 = v4191;

    // 0x14023264c: sub rdx, r8
    rdx = t3;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v3790;

    // 0x140232657: sub rcx, r8
    rcx = t3;

    // 0x14023265a: add r8, rdx
    r8 = v4231;

    // 0x14023265d: sub rcx, rdx
    rcx = v4259;

    // 0x140232664: add rcx, r8
    rcx = v4267;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v3409;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3607;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v3529;

    // 0x14023267c: sub rcx, rax
    rcx = t4;

    // 0x14023267f: mov r13, rbx
    r13 = v4089;

    // 0x140232682: or r13, r11
    r13 = v4253;

    // 0x140232689: add rcx, rax
    rcx = v4321;

    // 0x14023268c: mov rsi, r9
    rsi = v3635;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v3555;

    // 0x140232693: or rsi, rax
    rsi = v4354;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v4354;

    // 0x14023269a: mov rdi, rdx
    rdi = v4363;

    // 0x1402326aa: mov r8, rax
    r8 = v4354;

    // 0x1402326ad: and r8, rsi
    r8 = t5;

    // 0x1402326b0: and rdi, rsi
    rdi = t6;

    // 0x1402326b3: mov r14, rax
    r14 = v4354;

    // 0x1402326b6: shr r14, 0x24
    r14 = t7;

    // 0x1402326c1: or r15d, r14d
    r15 = t8;

    // 0x1402326c7: adc r9d, r14d
    r9 = t9;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t10;

    // 0x1402326d8: shl r9, 0x24
    r9 = t11;

    // 0x1402326dc: or r9, rdx
    r9 = v4471;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2851;

    // 0x1402326e8: sub rax, r9
    rax = t12;

    // 0x1402326f1: or rdx, rbx
    rdx = v4506;

    // 0x1402326f4: imul rdx, rax
    rdx = v4496;

    // 0x1402326f8: add rdx, r9
    rdx = t13;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x14023271c: add rdx, rsi
    rdx = v4545;

    // 0x140232731: imul rdx, r9
    rdx = t14;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3568;

    // 0x14023273c: sub r9, rsi
    r9 = t15;

    // 0x140232743: sub rdx, rsi
    rdx = t16;

    // 0x140232746: add rsi, r9
    rsi = v4580;

    // 0x140232749: sub rdx, r9
    rdx = v4594;

    // 0x140232750: add rdx, rsi
    rdx = v4602;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v3207;

    // 0x140232774: add rax, r14
    rax = v4643;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v3643;

    // 0x14023279b: add rax, rdx
    rax = v4680;

    // 0x1402327a2: mov rsi, r11
    rsi = v4253;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v3581;

    // 0x1402327be: add rdi, r11
    rdi = v4696;

    // 0x1402327cb: imul r8, r11
    r8 = t17;

    // 0x1402327dd: add r11, r8
    r11 = v4718;

    // 0x1402327e4: add r11, rdi
    r11 = v4708;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3594;

    // 0x1402327f9: sub rdi, rsi
    rdi = v4761;

    // 0x140232800: add rdi, rsi
    rdi = v4759;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3354;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3620;

    // 0x140232819: sub r11, rsi
    r11 = t18;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3842;

    // 0x140232824: sub rdi, rsi
    rdi = t19;

    // 0x140232827: add rsi, r11
    rsi = v4794;

    // 0x14023282a: sub rdi, r11
    rdi = v4812;

    // 0x140232831: add rdi, rsi
    rdi = v4820;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3514;

    // 0x1402328cb: sub rdx, rax
    rdx = v4676;

    // 0x1402328d8: add rsi, rdx
    rsi = v5025;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = v2805;

    // 0x1402328e6: add rcx, rax
    rcx = v5039;

    // 0x1402328e9: add rcx, rsi
    rcx = v5047;

    // 0x140232904: pop rbp
    rbp = v2057;

    // 0x1404342ca: mov rsp, r12
    rsp = v4295;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4287;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4344;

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
    rsi = v4524;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v4622;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4653;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4740;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4775;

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
    rdx = v4840;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v5107;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v5163;

    // 0x14000fc5a: imul r9, r8
    r9 = t20;

    // 0x14000fc5e: mov r10, r9
    r10 = v5223;

    // 0x14000fc61: shr r10, 0x20
    r10 = t21;

    // 0x14000fc65: mov rcx, r9
    rcx = v5223;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t22;

    // 0x14000fc6c: shr r10, cl
    r10 = t23;

    // 0x14000fc6f: xor r10, r9
    r10 = t24;

    // 0x14000fc72: imul r10, r8
    r10 = t25;

    // 0x14000fc76: xor r10, rdx
    r10 = t26;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t27;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t28;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t29;

    // 0x14000fca0: xor rcx, rax
    rcx = t30;

    // 0x14000fcad: imul rax, r10
    rax = t31;

    // 0x14000fcb8: sub rdx, rax
    rdx = t32;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t33;
    *(uint8_t*)0x7fff001fee4e = t34;
    *(uint8_t*)0x7fff001fee4d = t35;
    *(uint8_t*)0x7fff001fee4c = t36;
    *(uint8_t*)0x7fff001fee4b = t37;
    *(uint8_t*)0x7fff001fee4a = t38;
    *(uint8_t*)0x7fff001fee49 = t39;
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
    *(uint8_t*)0x7fff001fee77 = t40;
    *(uint8_t*)0x7fff001fee76 = t41;
    *(uint8_t*)0x7fff001fee75 = t42;
    *(uint8_t*)0x7fff001fee74 = t43;
    *(uint8_t*)0x7fff001fee73 = t44;
    *(uint8_t*)0x7fff001fee72 = t45;
    *(uint8_t*)0x7fff001fee71 = t46;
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
    *(uint8_t*)0x7fff001fee97 = t47;
    *(uint8_t*)0x7fff001fee96 = t48;
    *(uint8_t*)0x7fff001fee95 = t49;
    *(uint8_t*)0x7fff001fee94 = t50;
    *(uint8_t*)0x7fff001fee93 = t51;
    *(uint8_t*)0x7fff001fee92 = t52;
    *(uint8_t*)0x7fff001fee91 = t53;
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
    *(uint8_t*)0x7fff001feecf = t54;
    *(uint8_t*)0x7fff001feece = t55;
    *(uint8_t*)0x7fff001feecd = t56;
    *(uint8_t*)0x7fff001feecc = t57;
    *(uint8_t*)0x7fff001feecb = t58;
    *(uint8_t*)0x7fff001feeca = t59;
    *(uint8_t*)0x7fff001feec9 = t60;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t61;
    *(uint8_t*)0x7fff001fee26 = t62;
    *(uint8_t*)0x7fff001fee25 = t63;
    *(uint8_t*)0x7fff001fee24 = t64;
    *(uint8_t*)0x7fff001fee23 = t65;
    *(uint8_t*)0x7fff001fee22 = t66;
    *(uint8_t*)0x7fff001fee21 = t67;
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
    *(uint8_t*)0x7fff001fef2f = t68;
    *(uint8_t*)0x7fff001fef2e = t69;
    *(uint8_t*)0x7fff001fef2d = t70;
    *(uint8_t*)0x7fff001fef2c = t71;
    *(uint8_t*)0x7fff001fef2b = t72;
    *(uint8_t*)0x7fff001fef2a = t73;
    *(uint8_t*)0x7fff001fef29 = t74;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t75;
    *(uint8_t*)0x7fff001fef3e = t76;
    *(uint8_t*)0x7fff001fef3d = t77;
    *(uint8_t*)0x7fff001fef3c = t78;
    *(uint8_t*)0x7fff001fef3b = t79;
    *(uint8_t*)0x7fff001fef3a = t80;
    *(uint8_t*)0x7fff001fef39 = t81;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t82;
    *(uint8_t*)0x7fff001fef46 = t83;
    *(uint8_t*)0x7fff001fef45 = t84;
    *(uint8_t*)0x7fff001fef44 = t85;
    *(uint8_t*)0x7fff001fef43 = t86;
    *(uint8_t*)0x7fff001fef42 = t87;
    *(uint8_t*)0x7fff001fef41 = t88;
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
    *(uint8_t*)0x7fff001fef67 = t89;
    *(uint8_t*)0x7fff001fef66 = t90;
    *(uint8_t*)0x7fff001fef65 = t91;
    *(uint8_t*)0x7fff001fef64 = t92;
    *(uint8_t*)0x7fff001fef63 = t93;
    *(uint8_t*)0x7fff001fef62 = t94;
    *(uint8_t*)0x7fff001fef61 = t95;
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
    *(uint8_t*)0x7fff001fef97 = t96;
    *(uint8_t*)0x7fff001fef96 = t97;
    *(uint8_t*)0x7fff001fef95 = t98;
    *(uint8_t*)0x7fff001fef94 = t99;
    *(uint8_t*)0x7fff001fef93 = t100;
    *(uint8_t*)0x7fff001fef92 = t101;
    *(uint8_t*)0x7fff001fef91 = t102;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t103;
    *(uint8_t*)0x7fff001fef9e = t104;
    *(uint8_t*)0x7fff001fef9d = t105;
    *(uint8_t*)0x7fff001fef9c = t106;
    *(uint8_t*)0x7fff001fef9b = t107;
    *(uint8_t*)0x7fff001fef9a = t108;
    *(uint8_t*)0x7fff001fef99 = t109;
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
    *(uint8_t*)0x7fff001fefb7 = t110;
    *(uint8_t*)0x7fff001fefb6 = t111;
    *(uint8_t*)0x7fff001fefb5 = t112;
    *(uint8_t*)0x7fff001fefb4 = t113;
    *(uint8_t*)0x7fff001fefb3 = t114;
    *(uint8_t*)0x7fff001fefb2 = t115;
    *(uint8_t*)0x7fff001fefb1 = t116;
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

    // 0x14046480f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416dd383: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416dd394: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t89;
    *(uint8_t*)0x7fff001fee36 = t90;
    *(uint8_t*)0x7fff001fee35 = t91;
    *(uint8_t*)0x7fff001fee34 = t92;
    *(uint8_t*)0x7fff001fee33 = t93;
    *(uint8_t*)0x7fff001fee32 = t94;
    *(uint8_t*)0x7fff001fee31 = t95;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x70769f1f2b828851;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x70769f1f2b828852;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x6d;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x1f;
    *(uint8_t*)0x7fff001fee0e = 0xab;
    *(uint8_t*)0x7fff001fee0d = 0x3c;
    *(uint8_t*)0x7fff001fee0c = 0x61;
    *(uint8_t*)0x7fff001fee0b = 0xe7;
    *(uint8_t*)0x7fff001fee0a = 0xc7;
    *(uint8_t*)0x7fff001fee09 = 0xe7;
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v3080;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3207;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t117;
    *(uint8_t*)0x7fff001fed7e = t118;
    *(uint8_t*)0x7fff001fed7d = t119;
    *(uint8_t*)0x7fff001fed7c = t120;
    *(uint8_t*)0x7fff001fed7b = t121;
    *(uint8_t*)0x7fff001fed7a = t122;
    *(uint8_t*)0x7fff001fed79 = t123;
    *(uint64_t*)0x7fff001fed78 = v3354;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2840;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x2a;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v3391;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd7a25865c533982;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v3409;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0xe5;
    *(uint8_t*)0x7fff001fedf1 = 0x3a;
    *(uint64_t*)0x7fff001fedf0 = v3514;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t124;
    *(uint8_t*)0x7fff001fedce = t125;
    *(uint8_t*)0x7fff001fedcd = t126;
    *(uint8_t*)0x7fff001fedcc = t127;
    *(uint8_t*)0x7fff001fedcb = t128;
    *(uint8_t*)0x7fff001fedca = t129;
    *(uint8_t*)0x7fff001fedc9 = t130;
    *(uint64_t*)0x7fff001fedc8 = v3529;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t131;
    *(uint8_t*)0x7fff001fede6 = t132;
    *(uint8_t*)0x7fff001fede5 = t133;
    *(uint8_t*)0x7fff001fede4 = t134;
    *(uint8_t*)0x7fff001fede3 = t135;
    *(uint8_t*)0x7fff001fede2 = t136;
    *(uint8_t*)0x7fff001fede1 = t137;
    *(uint64_t*)0x7fff001fede0 = v3542;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t138;
    *(uint8_t*)0x7fff001fedc6 = t139;
    *(uint8_t*)0x7fff001fedc5 = t140;
    *(uint8_t*)0x7fff001fedc4 = t141;
    *(uint8_t*)0x7fff001fedc3 = t142;
    *(uint8_t*)0x7fff001fedc2 = t143;
    *(uint8_t*)0x7fff001fedc1 = t144;
    *(uint64_t*)0x7fff001fedc0 = v3555;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t145;
    *(uint8_t*)0x7fff001fedae = t146;
    *(uint8_t*)0x7fff001fedad = t147;
    *(uint8_t*)0x7fff001fedac = t148;
    *(uint8_t*)0x7fff001fedab = t149;
    *(uint8_t*)0x7fff001fedaa = t150;
    *(uint8_t*)0x7fff001feda9 = t151;
    *(uint64_t*)0x7fff001feda8 = v3568;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t152;
    *(uint8_t*)0x7fff001fed9e = t153;
    *(uint8_t*)0x7fff001fed9d = t154;
    *(uint8_t*)0x7fff001fed9c = t155;
    *(uint8_t*)0x7fff001fed9b = t156;
    *(uint8_t*)0x7fff001fed9a = t157;
    *(uint8_t*)0x7fff001fed99 = t158;
    *(uint64_t*)0x7fff001fed98 = v3581;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t159;
    *(uint8_t*)0x7fff001fed96 = t160;
    *(uint8_t*)0x7fff001fed95 = t161;
    *(uint8_t*)0x7fff001fed94 = t162;
    *(uint8_t*)0x7fff001fed93 = t163;
    *(uint8_t*)0x7fff001fed92 = t164;
    *(uint8_t*)0x7fff001fed91 = t165;
    *(uint64_t*)0x7fff001fed90 = v3594;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t166;
    *(uint8_t*)0x7fff001fedd6 = t167;
    *(uint8_t*)0x7fff001fedd5 = t168;
    *(uint8_t*)0x7fff001fedd4 = t169;
    *(uint8_t*)0x7fff001fedd3 = t170;
    *(uint8_t*)0x7fff001fedd2 = t171;
    *(uint8_t*)0x7fff001fedd1 = t172;
    *(uint64_t*)0x7fff001fedd0 = v3607;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t173;
    *(uint8_t*)0x7fff001fed8e = t174;
    *(uint8_t*)0x7fff001fed8d = t175;
    *(uint8_t*)0x7fff001fed8c = t176;
    *(uint8_t*)0x7fff001fed8b = t177;
    *(uint8_t*)0x7fff001fed8a = t178;
    *(uint8_t*)0x7fff001fed89 = t179;
    *(uint64_t*)0x7fff001fed88 = v3620;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3643;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3790;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v3886;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3842;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x4c;
    *(uint8_t*)0x7fff001fedbe = 0x2;
    *(uint8_t*)0x7fff001fedbd = 0xe3;
    *(uint8_t*)0x7fff001fedbc = 0x61;
    *(uint8_t*)0x7fff001fedbb = 0x2e;
    *(uint8_t*)0x7fff001fedba = 0x75;
    *(uint8_t*)0x7fff001fedb9 = 0x5e;
    *(uint64_t*)0x7fff001fedb8 = v4172;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x4c;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0xe3;
    *(uint8_t*)0x7fff001fee44 = 0x61;
    *(uint8_t*)0x7fff001fee43 = 0x2e;
    *(uint8_t*)0x7fff001fee42 = 0x75;
    *(uint8_t*)0x7fff001fee41 = 0x5e;
    *(uint64_t*)0x7fff001fee40 = v4172;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
    *(uint64_t*)0x7fff001fee48 = v4287;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t187;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t188;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t189;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4386;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t190;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
    *(uint64_t*)0x7fff001fee70 = v4344;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
    *(uint64_t*)0x7fff001feec8 = v4524;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v4555;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v4622;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v4653;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
    *(uint64_t*)0x7fff001fef40 = v4740;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v4775;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t219;
    *(uint8_t*)0x7fff001fefb6 = t220;
    *(uint8_t*)0x7fff001fefb5 = t221;
    *(uint8_t*)0x7fff001fefb4 = t222;
    *(uint8_t*)0x7fff001fefb3 = t223;
    *(uint8_t*)0x7fff001fefb2 = t224;
    *(uint8_t*)0x7fff001fefb1 = t225;
    *(uint64_t*)0x7fff001fefb0 = v4840;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = 0xa6;
    *(uint8_t*)0x7fff001fefda = 0x71;
    *(uint8_t*)0x7fff001fefd9 = 0x4e;
    *(uint32_t*)0x7fff001fefd8 = 0xa6714ecc;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = 0x2f;
    *(uint8_t*)0x7fff001fefde = 0x1b;
    *(uint8_t*)0x7fff001fefdd = 0xd2;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint32_t*)0x7fff001fefdc = 0x2f1bd2e3;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x13;
    *(uint8_t*)0x7fff001fefe6 = 0xbd;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint8_t*)0x7fff001fefe4 = 0xf1;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0xf9;
    *(uint8_t*)0x7fff001fefe1 = 0x60;
    *(uint64_t*)0x7fff001fefe0 = v4969;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v4992;

    // 0x1404342cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1404342d2;

    // 0x1404342da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1404342de;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t226;
    *(uint8_t*)0x7fff001feff6 = t227;
    *(uint8_t*)0x7fff001feff5 = t228;
    *(uint8_t*)0x7fff001feff4 = t229;
    *(uint8_t*)0x7fff001feff3 = t230;
    *(uint8_t*)0x7fff001feff2 = t231;
    *(uint8_t*)0x7fff001feff1 = t232;
    *(uint64_t*)0x7fff001feff0 = v5127;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t233;
    *(uint8_t*)0x7fff001fefee = t234;
    *(uint8_t*)0x7fff001fefed = t235;
    *(uint8_t*)0x7fff001fefec = t236;
    *(uint8_t*)0x7fff001fefeb = t237;
    *(uint8_t*)0x7fff001fefea = t238;
    *(uint8_t*)0x7fff001fefe9 = t239;
    *(uint64_t*)0x7fff001fefe8 = v5157;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xbdb53ba2fbff18a5: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t240;
    *(uint8_t*)0xf62d3959609baac0 = t240;

    // 0xbdb53ba2fbff18a7: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t241;
    *(uint8_t*)0xf62d3959609baac0 = t241;

    // 0xbdb53ba2fbff18a9: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t242;
    *(uint8_t*)0xf62d3959609baac0 = t242;

    // 0xbdb53ba2fbff18ab: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t243;
    *(uint8_t*)0xf62d3959609baac0 = t243;

    // 0xbdb53ba2fbff18ad: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t244;
    *(uint8_t*)0xf62d3959609baac0 = t244;

    // 0xbdb53ba2fbff18af: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t245;
    *(uint8_t*)0xf62d3959609baac0 = t245;

    // 0xbdb53ba2fbff18b1: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t246;
    *(uint8_t*)0xf62d3959609baac0 = t246;

    // 0xbdb53ba2fbff18b3: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t247;
    *(uint8_t*)0xf62d3959609baac0 = t247;

    // 0xbdb53ba2fbff18b5: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t248;
    *(uint8_t*)0xf62d3959609baac0 = t248;

    // 0xbdb53ba2fbff18b7: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t249;
    *(uint8_t*)0xf62d3959609baac0 = t249;

    // 0xbdb53ba2fbff18b9: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t250;
    *(uint8_t*)0xf62d3959609baac0 = t250;

    // 0xbdb53ba2fbff18bb: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t251;
    *(uint8_t*)0xf62d3959609baac0 = t251;

    // 0xbdb53ba2fbff18bd: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t252;
    *(uint8_t*)0xf62d3959609baac0 = t252;

    // 0xbdb53ba2fbff18bf: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t253;
    *(uint8_t*)0xf62d3959609baac0 = t253;

    // 0xbdb53ba2fbff18c1: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t254;
    *(uint8_t*)0xf62d3959609baac0 = t254;

    // 0xbdb53ba2fbff18c3: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t255;
    *(uint8_t*)0xf62d3959609baac0 = t255;

    // 0xbdb53ba2fbff18c5: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t256;
    *(uint8_t*)0xf62d3959609baac0 = t256;

    // 0xbdb53ba2fbff18c7: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t257;
    *(uint8_t*)0xf62d3959609baac0 = t257;

    // 0xbdb53ba2fbff18c9: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t258;
    *(uint8_t*)0xf62d3959609baac0 = t258;

    // 0xbdb53ba2fbff18cb: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t259;
    *(uint8_t*)0xf62d3959609baac0 = t259;

    // 0xbdb53ba2fbff18cd: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t260;
    *(uint8_t*)0xf62d3959609baac0 = t260;

    // 0xbdb53ba2fbff18cf: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t261;
    *(uint8_t*)0xf62d3959609baac0 = t261;

    // 0xbdb53ba2fbff18d1: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t262;
    *(uint8_t*)0xf62d3959609baac0 = t262;

    // 0xbdb53ba2fbff18d3: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t263;
    *(uint8_t*)0xf62d3959609baac0 = t263;

    // 0xbdb53ba2fbff18d5: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t264;
    *(uint8_t*)0xf62d3959609baac0 = t264;

    // 0xbdb53ba2fbff18d7: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t265;
    *(uint8_t*)0xf62d3959609baac0 = t265;

    // 0xbdb53ba2fbff18d9: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t266;
    *(uint8_t*)0xf62d3959609baac0 = t266;

    // 0xbdb53ba2fbff18db: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t267;
    *(uint8_t*)0xf62d3959609baac0 = t267;

    // 0xbdb53ba2fbff18dd: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t268;
    *(uint8_t*)0xf62d3959609baac0 = t268;

    // 0xbdb53ba2fbff18df: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t269;
    *(uint8_t*)0xf62d3959609baac0 = t269;

    // 0xbdb53ba2fbff18e1: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t270;
    *(uint8_t*)0xf62d3959609baac0 = t270;

    // 0xbdb53ba2fbff18e3: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t271;
    *(uint8_t*)0xf62d3959609baac0 = t271;

    // 0xbdb53ba2fbff18e5: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t272;
    *(uint8_t*)0xf62d3959609baac0 = t272;

    // 0xbdb53ba2fbff18e7: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t273;
    *(uint8_t*)0xf62d3959609baac0 = t273;

    // 0xbdb53ba2fbff18e9: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t274;
    *(uint8_t*)0xf62d3959609baac0 = t274;

    // 0xbdb53ba2fbff18eb: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t275;
    *(uint8_t*)0xf62d3959609baac0 = t275;

    // 0xbdb53ba2fbff18ed: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t276;
    *(uint8_t*)0xf62d3959609baac0 = t276;

    // 0xbdb53ba2fbff18ef: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t277;
    *(uint8_t*)0xf62d3959609baac0 = t277;

    // 0xbdb53ba2fbff18f1: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t278;
    *(uint8_t*)0xf62d3959609baac0 = t278;

    // 0xbdb53ba2fbff18f3: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t279;
    *(uint8_t*)0xf62d3959609baac0 = t279;

    // 0xbdb53ba2fbff18f5: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t280;
    *(uint8_t*)0xf62d3959609baac0 = t280;

    // 0xbdb53ba2fbff18f7: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t281;
    *(uint8_t*)0xf62d3959609baac0 = t281;

    // 0xbdb53ba2fbff18f9: add byte ptr [rax], al
    *(uint8_t*)0xf62d3959609baac0 = t282;
    *(uint8_t*)0xf62d3959609baac0 = t282;
```
