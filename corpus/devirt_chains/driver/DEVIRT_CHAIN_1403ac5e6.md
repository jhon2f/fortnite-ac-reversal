# Devirtualized pseudocode — chain driver_1403ac5e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac5e6` |
| seed | `0xa3deb7b01c16e7bf` |
| insns_emulated | `4000` |
| expected_insns | `5462` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142c261d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3591 |
| raw mem_writes | 2331 |
| stmts after lifting | 5922 |
| constant-only writes before fold | 4695 |
| constant-only writes after fold  | 4695 |
| byte-stores coalesced | 222 |
| stmts killed by DCE | 3247 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0xdf92cefd802a5ef5
   r13 = 0x0
   rsp = 0x7fff001fea70
   rip = 0x142c261d8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3022)
    t2 = (v3149 - v2875)
    t3 = (v3151 + v3142)
    t4 = (v3159 - v3169)
    t5 = (v3184 + v3176)
    t6 = (v3198 + v3194)
    t7 = (v4543 - v4545)
    t8 = (v5244 - v3058)
    t9 = zext<?>(v8324)
   t10 = zext<?>(v8331)
   t11 = zext<?>(v8356)
   t12 = concat(extract<63:16>(v8332), (extract<15:0>(v8331) + zext<?>(v8366)))
   t13 = zext<?>(v8380)
   t14 = zext<?>(v8383)
   t15 = zext<?>(v8391)
   t16 = zext<?>(v8399)
   t17 = zext<?>(v8407)
   t18 = zext<?>(v8424)
   t19 = concat(0x0, extract<7:0>(v8407))
   t20 = concat(0x0, (extract<7:0>(v8407) & extract<7:0>(v8424)))
   t21 = (v8457 ^ v8455)
   t22 = (v8459 * v8455)
   t23 = (v8470 >> 0x3c)
   t24 = (v8479 >> 0x20)
   t25 = (v8481 >> (zext<64>(extract<7:0>(v8472)) & 0x3f))
   t26 = concat(0x0, ((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407)))
   t27 = (v8488 ^ v8466)
   t28 = (v8502 * v8455)
   t29 = (v8515 ^ v8513)
   t30 = (v8517 * v8513)
   t31 = (v8528 >> 0x3c)
   t32 = (v8537 >> 0x20)
   t33 = (v8539 >> (zext<64>(extract<7:0>(v8530)) & 0x3f))
   t34 = (v8546 ^ v8524)
   t35 = (v8553 * v8513)
   t36 = (v8560 ^ v8509)
   t37 = (v8571 ^ v8564)
   t38 = (v8582 ^ v8580)
   t39 = (v8584 * v8580)
   t40 = (v8595 >> 0x3c)
   t41 = (v8604 >> 0x20)
   t42 = (v8606 >> (zext<64>(extract<7:0>(v8597)) & 0x3f))
   t43 = (v8613 ^ v8591)
   t44 = (v8620 * v8580)
   t45 = (v8627 ^ v8509)
   t46 = (v8638 ^ v8631)
   t47 = (v8392 ^ v8647)
   t48 = (v8649 * v8647)
   t49 = (v8660 >> 0x3c)
   t50 = (v8669 >> 0x20)
   t51 = (v8671 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
   t52 = (v8640 | v8573)
   t53 = (v8678 ^ v8656)
   t54 = (v8692 * v8647)
   t55 = (v8699 ^ v8509)
   t56 = (v8710 ^ v8703)
   t57 = (v8712 | v8685)
   t58 = concat(0x0, ~(((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407))))
   t59 = concat(extract<63:8>(v8719), ((v8724 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v8719), (((v8724 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407)))))
   t61 = concat(0x0, (((v8724 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407)))))
   t62 = concat(0x0, ((((v8724 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407)))) & extract<7:0>(v8424)))
   t63 = concat(0x0, (((((v8724 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407)))) & extract<7:0>(v8424)) ^ (((v8724 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8407) & extract<7:0>(v8424)) ^ extract<7:0>(v8407))))))
   t64 = -(v20548)
   t65 = (v20653 - v20643)
   t66 = (v20684 + v20548)
   t67 = (v22465 & 0xffffffffffffff00)
   t68 = (v22467 - v22463)
   t69 = (v22494 * v22463)
   t70 = (v22496 - v22490)
   t71 = (v22514 + v22463)
   t72 = -(v22514)
   t73 = (v22534 - v22524)
   t74 = (v22557 + v22536)
   t75 = (v22522 + v22573)
   t76 = (v22526 - v22573)
   t77 = (v22616 - v22618)
   t78 = (v22618 + v22670)
   t79 = (v22743 - v22750)
   t80 = (v22766 + v22758)
   t81 = (v22750 + v22776)
   t82 = (v22776 + v22670)
   t83 = -(v22788)
   t84 = (v23369 - v22934)
   t85 = (v23401 + v22934)
   t86 = (v23415 - v23405)
   t87 = (v23417 - v23405)
   t88 = -(v23486)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2403)
  t153 = extract<55:48>(v2403)
  t154 = extract<47:40>(v2403)
  t155 = extract<39:32>(v2403)
  t156 = extract<31:24>(v2403)
  t157 = extract<23:16>(v2403)
  t158 = extract<15:8>(v2403)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v2805)
  t174 = extract<55:48>(v2805)
  t175 = extract<47:40>(v2805)
  t176 = extract<39:32>(v2805)
  t177 = extract<31:24>(v2805)
  t178 = extract<23:16>(v2805)
  t179 = extract<15:8>(v2805)
  t180 = extract<63:56>(v2944)
  t181 = extract<55:48>(v2944)
  t182 = extract<47:40>(v2944)
  t183 = extract<39:32>(v2944)
  t184 = extract<31:24>(v2944)
  t185 = extract<23:16>(v2944)
  t186 = extract<15:8>(v2944)
  t187 = extract<63:56>(v2957)
  t188 = extract<55:48>(v2957)
  t189 = extract<47:40>(v2957)
  t190 = extract<39:32>(v2957)
  t191 = extract<31:24>(v2957)
  t192 = extract<23:16>(v2957)
  t193 = extract<15:8>(v2957)
  t194 = extract<63:56>(v2970)
  t195 = extract<55:48>(v2970)
  t196 = extract<47:40>(v2970)
  t197 = extract<39:32>(v2970)
  t198 = extract<31:24>(v2970)
  t199 = extract<23:16>(v2970)
  t200 = extract<15:8>(v2970)
  t201 = extract<63:56>(v2996)
  t202 = extract<55:48>(v2996)
  t203 = extract<47:40>(v2996)
  t204 = extract<39:32>(v2996)
  t205 = extract<31:24>(v2996)
  t206 = extract<23:16>(v2996)
  t207 = extract<15:8>(v2996)
  t208 = extract<31:0>(v2053)
  t209 = extract<63:56>(v3058)
  t210 = extract<55:48>(v3058)
  t211 = extract<47:40>(v3058)
  t212 = extract<39:32>(v3058)
  t213 = extract<31:24>(v3058)
  t214 = extract<23:16>(v3058)
  t215 = extract<15:8>(v3058)
  t216 = extract<63:56>(v3097)
  t217 = extract<55:48>(v3097)
  t218 = extract<47:40>(v3097)
  t219 = extract<39:32>(v3097)
  t220 = extract<31:24>(v3097)
  t221 = extract<23:16>(v3097)
  t222 = extract<15:8>(v3097)
  t223 = extract<63:56>(v4547)
  t224 = extract<55:48>(v4547)
  t225 = extract<47:40>(v4547)
  t226 = extract<39:32>(v4547)
  t227 = extract<31:24>(v4547)
  t228 = extract<23:16>(v4547)
  t229 = extract<15:8>(v4547)
  t230 = extract<63:56>(v4566)
  t231 = extract<55:48>(v4566)
  t232 = extract<47:40>(v4566)
  t233 = extract<39:32>(v4566)
  t234 = extract<31:24>(v4566)
  t235 = extract<23:16>(v4566)
  t236 = extract<15:8>(v4566)
  t237 = extract<63:56>(v5246)
  t238 = extract<55:48>(v5246)
  t239 = extract<47:40>(v5246)
  t240 = extract<39:32>(v5246)
  t241 = extract<31:24>(v5246)
  t242 = extract<23:16>(v5246)
  t243 = extract<15:8>(v5246)
  t244 = (0xffffffff * v3022)
  t245 = (v8324 >> 0x14)
  t246 = (v8324 & 0xfffff)
  t247 = extract<31:0>(v8372)
  t248 = (extract<31:0>(v8372) << 0x14)
  t249 = (v8383 | v8356)
  t250 = (v8380 >> 0xb)
  t251 = (v8399 & 0x1)
  t252 = (v3022 >> 0x1f)
  t253 = extract<63:56>(v9586)
  t254 = extract<55:48>(v9586)
  t255 = extract<47:40>(v9586)
  t256 = extract<39:32>(v9586)
  t257 = extract<31:24>(v9586)
  t258 = extract<23:16>(v9586)
  t259 = extract<15:8>(v9586)
  t260 = extract<63:56>(v20692)
  t261 = extract<55:48>(v20692)
  t262 = extract<47:40>(v20692)
  t263 = extract<39:32>(v20692)
  t264 = extract<31:24>(v20692)
  t265 = extract<23:16>(v20692)
  t266 = extract<15:8>(v20692)
  t267 = extract<63:56>(v22597)
  t268 = extract<55:48>(v22597)
  t269 = extract<47:40>(v22597)
  t270 = extract<39:32>(v22597)
  t271 = extract<31:24>(v22597)
  t272 = extract<23:16>(v22597)
  t273 = extract<15:8>(v22597)
  t274 = extract<63:56>(v23465)
  t275 = extract<55:48>(v23465)
  t276 = extract<47:40>(v23465)
  t277 = extract<39:32>(v23465)
  t278 = extract<31:24>(v23465)
  t279 = extract<23:16>(v23465)
  t280 = extract<15:8>(v23465)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023be95: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c22653: mov rbp, rsp
    rbp = v2770;

    // 0x142c22656: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x142c2265d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142c22668: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142c22680: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142c226bd: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142c226cc: mov rax, rdx
    rax = v2877;

    // 0x142c226cf: mov r10, rdx
    r10 = v2877;

    // 0x142c226d5: mov rdx, rax
    rdx = v2883;

    // 0x142c226f4: imul rsi, r15
    rsi = v2903;

    // 0x142c226fe: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142c2270a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142c22716: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142c22725: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142c22734: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142c22743: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142c22752: mov edx, dword ptr [r12 + 0xf8]
    rdx = t1;

    // 0x142c2277b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142c227a5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142c227dc: movdqu xmm0, xmmword ptr [rdx + rcx]
    zmm0 = 0x0;

    // 0x142c227ee: mov rdx, rsi
    rdx = v3058;

    // 0x142c227f1: sub rdx, r8
    rdx = t2;

    // 0x142c227f4: add rdx, rcx
    rdx = t3;

    // 0x142c22804: sub rdx, rcx
    rdx = t4;

    // 0x142c22811: add rsi, rdx
    rsi = t5;

    // 0x142c22814: imul rsi, r15
    rsi = v3186;

    // 0x142c2281b: add rcx, rsi
    rcx = t6;

    // 0x142c2283c: mov rdx, r8
    rdx = v2875;

    // 0x142c22870: mov r14, r9
    r14 = v2831;

    // 0x142c22883: imul rdi, r15
    rdi = v3307;

    // 0x142c2288d: imul rdx, r15
    rdx = v3269;

    // 0x142c22896: mov rbx, r10
    rbx = v2881;

    // 0x142c228cc: imul rcx, r15
    rcx = v3388;

    // 0x142c228d0: mov rdx, r8
    rdx = v2875;

    // 0x142c22905: mov rdi, r9
    rdi = v3345;

    // 0x142c22908: xor rdi, rax
    rdi = v3467;

    // 0x142c2290f: mov rcx, rdi
    rcx = v3478;

    // 0x142c22916: mov rsi, rdi
    rsi = v3478;

    // 0x142c2293e: mov rdi, r9
    rdi = v3345;

    // 0x142c22941: xor rdi, rdx
    rdi = v3528;

    // 0x142c22948: mov rcx, rdi
    rcx = v3539;

    // 0x142c2294f: mov rax, rdi
    rax = v3539;

    // 0x142c2297a: mov r8, r9
    r8 = v3345;

    // 0x142c2297d: xor r8, rdi
    r8 = v3595;

    // 0x142c22984: mov rcx, r8
    rcx = v3606;

    // 0x142c2298b: mov rsi, r8
    rsi = v3606;

    // 0x142c229a9: mov r8, r9
    r8 = v3345;

    // 0x142c229ac: xor r8, rdi
    r8 = v3653;

    // 0x142c229b3: mov rcx, r8
    rcx = v3664;

    // 0x142c229ba: mov r9, r8
    r9 = v3664;

    // 0x142c229eb: mov rax, r10
    rax = v3449;

    // 0x142c22a03: mov r8, r11
    r8 = v3339;

    // 0x142c22a06: xor r8, rsi
    r8 = v3762;

    // 0x142c22a0d: mov rcx, r8
    rcx = v3773;

    // 0x142c22a14: mov rdi, r8
    rdi = v3773;

    // 0x142c22a28: mov r10, r11
    r10 = v3339;

    // 0x142c22a2b: xor r10, r9
    r10 = v3802;

    // 0x142c22a32: mov rcx, r10
    rcx = v3813;

    // 0x142c22a39: mov rdx, r10
    rdx = v3813;

    // 0x142c22a6b: mov r8, r11
    r8 = v3339;

    // 0x142c22a6e: xor r8, rdi
    r8 = v3880;

    // 0x142c22a75: mov rcx, r8
    rcx = v3891;

    // 0x142c22a7c: mov r9, r8
    r9 = v3891;

    // 0x142c22aa7: mov r9, r11
    r9 = v3339;

    // 0x142c22aaa: xor r9, r8
    r9 = v3947;

    // 0x142c22ab1: mov rcx, r9
    rcx = v3958;

    // 0x142c22ab8: mov r10, r9
    r10 = v3958;

    // 0x142c22b20: mov rdi, rcx
    rdi = v4119;

    // 0x142c22b23: mov r9, rcx
    r9 = v4119;

    // 0x142c22b26: xor rdi, rsi
    rdi = v4121;

    // 0x142c22b2d: mov rcx, rdi
    rcx = v4134;

    // 0x142c22b34: mov rdx, rdi
    rdx = v4134;

    // 0x142c22b4b: mov r8, r9
    r8 = v4125;

    // 0x142c22b4e: xor r8, rdi
    r8 = v4170;

    // 0x142c22b55: mov rcx, r8
    rcx = v4181;

    // 0x142c22b5c: mov r10, r8
    r10 = v4181;

    // 0x142c22b8b: mov r8, rsi
    r8 = v4259;

    // 0x142c22ba3: mov rsi, r9
    rsi = v4125;

    // 0x142c22ba6: xor rsi, rdx
    rsi = v4274;

    // 0x142c22bad: mov rcx, rsi
    rcx = v4296;

    // 0x142c22bb4: mov rdi, rsi
    rdi = v4296;

    // 0x142c22bf3: mov rsi, r9
    rsi = v4125;

    // 0x142c22bf6: xor rsi, rdx
    rsi = v4380;

    // 0x142c22bfd: mov rcx, rsi
    rcx = v4391;

    // 0x142c22c04: mov rdi, rsi
    rdi = v4391;

    // 0x142c22c4b: imul r13, rcx
    r13 = v3509;

    // 0x142c22c59: imul r13, r15
    r13 = v4509;

    // 0x142c22c64: mov rax, qword ptr [rbp - 8]
    rax = v3058;

    // 0x142c22c6f: sub rax, rcx
    rax = t7;

    // 0x142c22c76: imul r15, rax
    r15 = v4547;

    // 0x142c22c81: mov r13, qword ptr [rbp - 0x58]
    r13 = v3295;

    // 0x142c22cb8: mov r8, r11
    r8 = v3339;

    // 0x142c22d80: mov r9, qword ptr [rbp - 0x68]
    r9 = v3339;

    // 0x142c22da2: mov r14, qword ptr [rbp - 0x168]
    r14 = v4689;

    // 0x142c22dcb: mov r15, qword ptr [rbp - 0x30]
    r15 = v3421;

    // 0x142c22dcf: movdqu xmm1, xmmword ptr [rdi + r15]
    zmm1 = 0x0;

    // 0x142c22ddb: mov r11, r14
    r11 = v5018;

    // 0x142c22e07: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4585;

    // 0x142c22e26: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4259;

    // 0x142c22e3e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4528;

    // 0x142c22e4d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4566;

    // 0x142c22e5f: sub rax, qword ptr [rbp - 8]
    rax = t8;

    // 0x142c22e77: mov r9, rsi
    r9 = v5265;

    // 0x142c22f0d: mov r10, r9
    r10 = v5288;

    // 0x142c22f9c: mov rdx, rsi
    rdx = v5771;

    // 0x142c22f9f: mov r11, rsi
    r11 = v5771;

    // 0x142c22fa9: mov rcx, rdx
    rcx = v5791;

    // 0x142c22fb0: mov rsi, rdx
    rsi = v5791;

    // 0x142c22fbd: mov r9, rsi
    r9 = v5820;

    // 0x142c22fca: mov rsi, r11
    rsi = v5782;

    // 0x142c22fd4: mov rcx, rsi
    rcx = v5840;

    // 0x142c22fdb: mov rdi, rsi
    rdi = v5840;

    // 0x142c2301e: mov rdx, r11
    rdx = v5782;

    // 0x142c23028: mov rcx, rdx
    rcx = v5941;

    // 0x142c2302f: mov rsi, rdx
    rsi = v5941;

    // 0x142c2306e: mov rdx, r11
    rdx = v5782;

    // 0x142c23078: mov rcx, rdx
    rcx = v6038;

    // 0x142c2307f: mov rsi, rdx
    rsi = v6038;

    // 0x142c230bc: mov r11, r10
    r11 = v5544;

    // 0x142c230bf: mov rdi, r10
    rdi = v5544;

    // 0x142c230c9: mov rcx, rdi
    rcx = v6135;

    // 0x142c230d0: mov rsi, rdi
    rsi = v6135;

    // 0x142c230eb: mov rcx, r10
    rcx = v6173;

    // 0x142c230f2: mov r14, r10
    r14 = v6173;

    // 0x142c230f9: shr r14, cl
    r14 = v6188;

    // 0x142c2310f: mov rbx, rax
    rbx = v6226;

    // 0x142c2313f: mov rsi, r11
    rsi = v6124;

    // 0x142c23149: mov rcx, rsi
    rcx = v6294;

    // 0x142c23150: mov rdi, rsi
    rdi = v6294;

    // 0x142c23194: mov rdx, r11
    rdx = v6124;

    // 0x142c2319e: mov rcx, rdx
    rcx = v6393;

    // 0x142c231a5: mov rsi, rdx
    rsi = v6393;

    // 0x142c231d2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4356;

    // 0x142c231d6: or rdx, qword ptr [rbp - 0x50]
    rdx = v4241;

    // 0x142c231e0: or rdx, qword ptr [rbp - 0x48]
    rdx = v4449;

    // 0x142c231e7: mov r9, rcx
    r9 = v6497;

    // 0x142c231f4: mov rdx, r8
    rdx = v5730;

    // 0x142c231fe: mov rcx, rdx
    rcx = v6512;

    // 0x142c23205: mov rdi, rdx
    rdi = v6512;

    // 0x142c23212: mov r11, r9
    r11 = v6541;

    // 0x142c2322b: mov rcx, r8
    rcx = v6570;

    // 0x142c23232: mov rax, r8
    rax = v6570;

    // 0x142c23249: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5224;

    // 0x142c2324d: mov r9, rdx
    r9 = v6608;

    // 0x142c23250: xor r9, rax
    r9 = v6606;

    // 0x142c23257: mov rcx, r9
    rcx = v6619;

    // 0x142c2325e: mov rdi, r9
    rdi = v6619;

    // 0x142c2326f: mov r14, r10
    r14 = v6652;

    // 0x142c23283: mov r8, rdx
    r8 = v6608;

    // 0x142c23286: xor r8, rax
    r8 = v6672;

    // 0x142c2328d: mov rcx, r8
    rcx = v6683;

    // 0x142c23294: mov rsi, r8
    rsi = v6683;

    // 0x142c232b2: mov r9, rdx
    r9 = v6608;

    // 0x142c232b5: xor r9, rax
    r9 = v6730;

    // 0x142c232bc: mov rcx, r9
    rcx = v6741;

    // 0x142c232c3: mov r8, r9
    r8 = v6741;

    // 0x142c232ee: xor rdx, rax
    rdx = v6797;

    // 0x142c232f5: mov rcx, rdx
    rcx = v6806;

    // 0x142c232fc: mov rdi, rdx
    rdi = v6806;

    // 0x142c2337e: mov rax, qword ptr [rbp - 0x58]
    rax = v3295;

    // 0x142c2345e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3345;

    // 0x142c23483: mov rdx, rsi
    rdx = v7408;

    // 0x142c23486: xor rdx, rax
    rdx = v7422;

    // 0x142c2348d: mov rcx, rdx
    rcx = v7433;

    // 0x142c23494: mov rdi, rdx
    rdi = v7433;

    // 0x142c2349b: shr rdi, cl
    rdi = v7448;

    // 0x142c234b2: mov rdx, rsi
    rdx = v7408;

    // 0x142c234b5: xor rdx, rax
    rdx = v7480;

    // 0x142c234bc: mov rcx, rdx
    rcx = v7491;

    // 0x142c234c3: mov r8, rdx
    r8 = v7491;

    // 0x142c234ee: mov rdx, rsi
    rdx = v7408;

    // 0x142c234f1: xor rdx, rax
    rdx = v7547;

    // 0x142c234f8: mov rcx, rdx
    rcx = v7558;

    // 0x142c234ff: mov r8, rdx
    r8 = v7558;

    // 0x142c2352a: xor rsi, rax
    rsi = v7614;

    // 0x142c23531: mov rcx, rsi
    rcx = v7623;

    // 0x142c23538: mov rdx, rsi
    rdx = v7623;

    // 0x142c23542: or r11, r9
    r11 = v7540;

    // 0x142c2355c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6659;

    // 0x142c23573: or rax, r11
    rax = v7652;

    // 0x142c2358b: mov r8, rdx
    r8 = v7686;

    // 0x142c23594: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3339;

    // 0x142c235bb: mov rdx, rax
    rdx = v7815;

    // 0x142c235be: mov rcx, r8
    rcx = v7749;

    // 0x142c235dc: mov r12, rdx
    r12 = v7823;

    // 0x142c23606: mov r8, rax
    r8 = v7909;

    // 0x142c23609: xor r8, rdi
    r8 = v7916;

    // 0x142c23610: mov rcx, r8
    rcx = v7927;

    // 0x142c23617: mov rdx, r8
    rdx = v7927;

    // 0x142c23632: mov r9, rax
    r9 = v7909;

    // 0x142c23635: xor r9, r8
    r9 = v7967;

    // 0x142c2363c: mov rcx, r9
    rcx = v7978;

    // 0x142c23643: mov rdi, r9
    rdi = v7978;

    // 0x142c2366e: mov r9, rax
    r9 = v7909;

    // 0x142c23671: xor r9, rdx
    r9 = v8034;

    // 0x142c23678: mov rcx, r9
    rcx = v8045;

    // 0x142c2367f: mov r11, r9
    r11 = v8045;

    // 0x142c236a2: or rcx, r8
    rcx = v8027;

    // 0x142c236b2: xor rax, r8
    rax = v8117;

    // 0x142c236b9: mov rcx, rax
    rcx = v8126;

    // 0x142c236c0: mov r9, rax
    r9 = v8126;

    // 0x142c23723: mov rsi, qword ptr [rbp - 8]
    rsi = v6898;

    // 0x142c23729: mov r12, qword ptr [rbp - 0x80]
    r12 = v3216;

    // 0x142c23733: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3295;

    // 0x142c23743: mov r13d, dword ptr [rbp - 0x38]
    r13 = t1;

    // 0x142c23747: imul ecx, r13d
    rcx = t9;

    // 0x142c2374b: mov edi, ecx
    rdi = t9;

    // 0x142c2374d: shr edi, 0x14
    rdi = t10;

    // 0x142c23756: add ecx, r12d
    rcx = t9;

    // 0x142c23759: and ecx, r8d
    rcx = t11;

    // 0x142c2375e: adc di, dx
    rdi = t12;

    // 0x142c23761: mov r11d, edi
    r11 = t13;

    // 0x142c23764: shl edi, 0x14
    rdi = t14;

    // 0x142c23767: or edi, ecx
    rdi = t15;

    // 0x142c23769: shr r11d, 0xb
    r11 = t16;

    // 0x142c2376d: and r11d, 1
    r11 = t17;

    // 0x142c23777: shr r13d, 0x1f
    r13 = t18;

    // 0x142c2377b: xor r13d, ebx
    r13 = t18;

    // 0x142c23781: xor r8b, r11b
    r8 = t19;

    // 0x142c23784: and r8b, r13b
    r8 = t20;

    // 0x142c23791: mov r14, rdi
    r14 = v8392;

    // 0x142c23794: xor r14, rdx
    r14 = t21;

    // 0x142c23797: imul r14, rdx
    r14 = t22;

    // 0x142c2379b: mov rcx, r14
    rcx = v8466;

    // 0x142c2379e: shr rcx, 0x3c
    rcx = t23;

    // 0x142c237a2: mov r9, r14
    r9 = v8466;

    // 0x142c237a5: shr r9, 0x20
    r9 = t24;

    // 0x142c237a9: shr r9, cl
    r9 = t25;

    // 0x142c237ac: xor r8b, r11b
    r8 = t26;

    // 0x142c237af: xor r9, r14
    r9 = t27;

    // 0x142c237b2: imul r9, rdx
    r9 = t28;

    // 0x142c237c0: mov r11, rdi
    r11 = v8392;

    // 0x142c237c3: xor r11, rdx
    r11 = t29;

    // 0x142c237c6: imul r11, rdx
    r11 = t30;

    // 0x142c237ca: mov rcx, r11
    rcx = v8524;

    // 0x142c237cd: shr rcx, 0x3c
    rcx = t31;

    // 0x142c237d1: mov r14, r11
    r14 = v8524;

    // 0x142c237d4: shr r14, 0x20
    r14 = t32;

    // 0x142c237d8: shr r14, cl
    r14 = t33;

    // 0x142c237db: xor r14, r11
    r14 = t34;

    // 0x142c237de: imul r14, rdx
    r14 = t35;

    // 0x142c237e2: xor r14, r9
    r14 = t36;

    // 0x142c237ef: xor r11, r14
    r11 = t37;

    // 0x142c237fc: mov r14, rdi
    r14 = v8392;

    // 0x142c237ff: xor r14, rdx
    r14 = t38;

    // 0x142c23802: imul r14, rdx
    r14 = t39;

    // 0x142c23806: mov rcx, r14
    rcx = v8591;

    // 0x142c23809: shr rcx, 0x3c
    rcx = t40;

    // 0x142c2380d: mov r15, r14
    r15 = v8591;

    // 0x142c23810: shr r15, 0x20
    r15 = t41;

    // 0x142c23814: shr r15, cl
    r15 = t42;

    // 0x142c23817: xor r15, r14
    r15 = t43;

    // 0x142c2381a: imul r15, rdx
    r15 = t44;

    // 0x142c2381e: xor r15, r9
    r15 = t45;

    // 0x142c2382b: xor rdx, r15
    rdx = t46;

    // 0x142c23838: xor rdi, r14
    rdi = t47;

    // 0x142c2383b: imul rdi, r14
    rdi = t48;

    // 0x142c2383f: mov rcx, rdi
    rcx = v8656;

    // 0x142c23842: shr rcx, 0x3c
    rcx = t49;

    // 0x142c23846: mov r15, rdi
    r15 = v8656;

    // 0x142c23849: shr r15, 0x20
    r15 = t50;

    // 0x142c2384d: shr r15, cl
    r15 = t51;

    // 0x142c23850: or rdx, r11
    rdx = t52;

    // 0x142c23853: xor r15, rdi
    r15 = t53;

    // 0x142c23856: imul r15, r14
    r15 = t54;

    // 0x142c2385a: xor r15, r9
    r15 = t55;

    // 0x142c23867: xor rcx, r15
    rcx = t56;

    // 0x142c2386a: or rcx, rdx
    rcx = t57;

    // 0x142c2386d: not r8b
    r8 = t58;

    // 0x142c23870: setne cl
    rcx = t59;

    // 0x142c23873: and cl, r8b
    rcx = t60;

    // 0x142c23876: xor bl, cl
    rbx = t61;

    // 0x142c23878: and bl, r13b
    rbx = t62;

    // 0x142c2387b: mov rdx, qword ptr [rbp - 8]
    rdx = v6898;

    // 0x142c23889: xor bl, cl
    rbx = t63;

    // 0x142c2388b: mov r13, qword ptr [rbp - 0x60]
    r13 = v3345;

    // 0x142c238b3: mov rcx, rax
    rcx = v8825;

    // 0x142c238d8: mov rsi, rcx
    rsi = v8863;

    // 0x142c238db: mov r8, rcx
    r8 = v8863;

    // 0x142c238e5: mov rcx, rsi
    rcx = v8883;

    // 0x142c238ec: mov rax, rsi
    rax = v8883;

    // 0x142c23903: mov rdi, r8
    rdi = v8874;

    // 0x142c23906: mov r9, r8
    r9 = v8874;

    // 0x142c23910: mov rcx, rdi
    rcx = v8932;

    // 0x142c23917: mov r8, rdi
    r8 = v8932;

    // 0x142c2395a: mov rdx, r9
    rdx = v8923;

    // 0x142c23964: mov rcx, rdx
    rcx = v9033;

    // 0x142c2396b: mov rsi, rdx
    rsi = v9033;

    // 0x142c239aa: mov rdx, r9
    rdx = v8923;

    // 0x142c239b4: mov rcx, rdx
    rcx = v9130;

    // 0x142c239bb: mov rsi, rdx
    rsi = v9130;

    // 0x142c239f4: mov rax, qword ptr [rbp - 0x48]
    rax = v6878;

    // 0x142c239fa: mov rsi, rdx
    rsi = v9209;

    // 0x142c23a02: add rax, qword ptr [rbp - 0x28]
    rax = v4547;

    // 0x142c23a06: mov r11, rax
    r11 = v9231;

    // 0x142c23a1e: mov r8, qword ptr [rbp - 0x58]
    r8 = v3295;

    // 0x142c23a25: mov rcx, r15
    rcx = v9243;

    // 0x142c23a38: mov r14, qword ptr [rbp - 0x10]
    r14 = v3240;

    // 0x142c23a50: mov rdi, rsi
    rdi = v9225;

    // 0x142c23a53: add rcx, rdx
    rcx = v9294;

    // 0x142c23a56: mov rbx, rcx
    rbx = v9308;

    // 0x142c23a87: mov rsi, r8
    rsi = v9253;

    // 0x142c23a8a: mov rcx, r15
    rcx = v9243;

    // 0x142c23ab1: mov r8, rdi
    r8 = v9306;

    // 0x142c23ab4: add rcx, rdx
    rcx = v9389;

    // 0x142c23ab7: mov r9, rcx
    r9 = v9403;

    // 0x142c23ac7: mov rdi, rsi
    rdi = v9357;

    // 0x142c23aca: mov rcx, r15
    rcx = v9243;

    // 0x142c23af5: add rcx, rdx
    rcx = v9454;

    // 0x142c23af8: mov rsi, rcx
    rsi = v9477;

    // 0x142c23b2c: add rdx, rcx
    rdx = v9524;

    // 0x142c23b3c: mov r8, rdi
    r8 = v9422;

    // 0x142c23b5a: mov rax, qword ptr [rbp - 0xc0]
    rax = v2873;

    // 0x142c23b61: imul r11, rax
    r11 = v9239;

    // 0x142c23b69: imul rbx, rax
    rbx = v9316;

    // 0x142c23b74: imul r9, rax
    r9 = v9411;

    // 0x142c23b7f: imul rsi, rax
    rsi = v9485;

    // 0x142c23b8a: imul rdx, rax
    rdx = v9536;

    // 0x142c23b95: mov rdi, r12
    rdi = v8294;

    // 0x142c23b9c: mov rcx, r13
    rcx = v8784;

    // 0x142c23bab: mov r12, r13
    r12 = v8784;

    // 0x142c23bb0: mov r13, rdi
    r13 = v9661;

    // 0x142c23bcf: mov r11, r8
    r11 = v9553;

    // 0x142c23bda: mov r14, r9
    r14 = v9754;

    // 0x142c23c7d: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x142c23c82: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x142c23c8c: mov rax, r15
    rax = v10068;

    // 0x142c23c9f: mov rsi, r14
    rsi = v10090;

    // 0x142c23caf: mov rdi, r12
    rdi = v10110;

    // 0x142c23cc2: mov rdx, rdi
    rdx = v10132;

    // 0x142c23cc5: mov r11, rdi
    r11 = v10132;

    // 0x142c23cec: mov rcx, r15
    rcx = v10068;

    // 0x142c23cfa: mov rsi, r14
    rsi = v10090;

    // 0x142c23d0a: mov rcx, r12
    rcx = v10110;

    // 0x142c23d64: mov r8, r15
    r8 = v10068;

    // 0x142c23d72: mov r8, r14
    r8 = v10090;

    // 0x142c23d79: mov r9, r12
    r9 = v10110;

    // 0x142c23df4: mov rax, r15
    rax = v10068;

    // 0x142c23dfb: mov rcx, r12
    rcx = v10110;

    // 0x142c23e1c: mov rsi, r15
    rsi = v10068;

    // 0x142c23e1f: mov r11, r15
    r11 = v10068;

    // 0x142c23e2a: mov rax, r12
    rax = v10110;

    // 0x142c23e75: mov rdi, r11
    rdi = v10694;

    // 0x142c23e7c: mov r8, r12
    r8 = v10110;

    // 0x142c23ede: mov r14, qword ptr [rbp - 0x18]
    r14 = v10068;

    // 0x142c23f0c: mov rdx, r14
    rdx = v11027;

    // 0x142c23f18: mov rdi, r12
    rdi = v10110;

    // 0x142c23f1b: mov r13, r12
    r13 = v10110;

    // 0x142c23f65: mov r8, r14
    r8 = v11027;

    // 0x142c23f6c: mov r11, r12
    r11 = v10110;

    // 0x142c23fcc: mov rax, r14
    rax = v11027;

    // 0x142c23fd3: mov rcx, r13
    rcx = v11126;

    // 0x142c23fdf: mov rax, rdx
    rax = v11457;

    // 0x142c23fe6: or r10, rax
    r10 = v11461;

    // 0x142c23fee: mov rsi, r14
    rsi = v11027;

    // 0x142c23ff5: mov rax, r13
    rax = v11126;

    // 0x142c24038: or r10, rdi
    r10 = v11592;

    // 0x142c24048: mov rdi, r14
    rdi = v11027;

    // 0x142c2404f: mov r8, r13
    r8 = v11126;

    // 0x142c240b2: or r10, rax
    r10 = v11804;

    // 0x142c240b5: mov r15, qword ptr [rbp - 0x20]
    r15 = v10090;

    // 0x142c240bf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10132;

    // 0x142c240d0: mov rdx, r9
    rdx = v11859;

    // 0x142c240e4: or r10, rdx
    r10 = v11863;

    // 0x142c240e7: mov rdx, r14
    rdx = v11027;

    // 0x142c24124: mov r11, r13
    r11 = v11126;

    // 0x142c24178: or r10, rcx
    r10 = v12078;

    // 0x142c24199: mov r15, r11
    r15 = v11978;

    // 0x142c241a5: mov r14, qword ptr [rbp - 0x28]
    r14 = v10132;

    // 0x142c24218: or r10, rax
    r10 = v12330;

    // 0x142c2421b: mov rdi, r14
    rdi = v12166;

    // 0x142c2421e: mov rax, r14
    rax = v12166;

    // 0x142c24225: mov r9, qword ptr [rbp - 0x20]
    r9 = v10090;

    // 0x142c24229: mov rcx, r9
    rcx = v12364;

    // 0x142c24238: mov rax, r8
    rax = v12385;

    // 0x142c2424c: or r10, rax
    r10 = v12389;

    // 0x142c2424f: mov rsi, r14
    rsi = v12166;

    // 0x142c24256: mov r14, r15
    r14 = v12150;

    // 0x142c24274: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10068;

    // 0x142c24278: mov rbx, rsi
    rbx = v12481;

    // 0x142c242c1: or r10, rcx
    r10 = v12563;

    // 0x142c24344: or r10, rax
    r10 = v12777;

    // 0x142c24347: mov r9, qword ptr [rbp - 0x80]
    r9 = v3216;

    // 0x142c24351: mov r12, qword ptr [rbp - 0x60]
    r12 = v3345;

    // 0x142c24363: mov rdx, r8
    rdx = v12832;

    // 0x142c24377: or r10, rdx
    r10 = v12836;

    // 0x142c243cf: or r10, rdx
    r10 = v12977;

    // 0x142c2444a: mov rcx, r10
    rcx = v12993;

    // 0x142c24450: or rcx, rax
    rcx = v13191;

    // 0x142c2445d: mov rdx, rcx
    rdx = v13209;

    // 0x142c24460: mov rsi, rcx
    rsi = v13209;

    // 0x142c2446a: xor rdx, rax
    rdx = v13216;

    // 0x142c24471: mov rcx, rdx
    rcx = v13240;

    // 0x142c24478: mov r8, rdx
    r8 = v13240;

    // 0x142c24493: mov rdx, rsi
    rdx = v13220;

    // 0x142c24496: xor rdx, rax
    rdx = v13280;

    // 0x142c2449d: mov rcx, rdx
    rcx = v13291;

    // 0x142c244a4: mov rsi, rdx
    rsi = v13291;

    // 0x142c244c6: mov rax, qword ptr [rbp - 0x58]
    rax = v3295;

    // 0x142c24503: mov r11, qword ptr [rbp - 0x100]
    r11 = v11980;

    // 0x142c2457c: mov r8, qword ptr [rbp - 0x18]
    r8 = v10068;

    // 0x142c2458b: mov r14, qword ptr [rbp - 0x30]
    r14 = v12150;

    // 0x142c245ba: mov r12, r8
    r12 = v13665;

    // 0x142c24673: mov r10, qword ptr [rbp - 0x60]
    r10 = v3345;

    // 0x142c2467d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3216;

    // 0x142c246a8: mov r14, rsi
    r14 = v14086;

    // 0x142c24709: mov r14, qword ptr [rbp - 0x38]
    r14 = v9763;

    // 0x142c2475e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10072;

    // 0x142c24765: mov rax, qword ptr [rbp - 0x108]
    rax = v10114;

    // 0x142c24781: mov rax, rdx
    rax = v14473;

    // 0x142c24793: mov rcx, rax
    rcx = v14522;

    // 0x142c2479f: mov r8, qword ptr [rbp - 0x110]
    r8 = v10201;

    // 0x142c247a9: mov r11, qword ptr [rbp - 0x120]
    r11 = v10250;

    // 0x142c247e8: mov r10, r14
    r10 = v14319;

    // 0x142c24839: mov rsi, r9
    rsi = v14620;

    // 0x142c2484a: mov rdx, rsi
    rdx = v14810;

    // 0x142c24854: xor rdx, rax
    rdx = v14817;

    // 0x142c2485b: mov rcx, rdx
    rcx = v14839;

    // 0x142c24862: mov rdi, rdx
    rdi = v14839;

    // 0x142c2486f: mov r8, rdi
    r8 = v14868;

    // 0x142c2487c: xor rsi, rdx
    rsi = v14877;

    // 0x142c24883: mov rcx, rsi
    rcx = v14886;

    // 0x142c2488a: mov rdi, rsi
    rdi = v14886;

    // 0x142c248b9: mov rax, qword ptr [rbp - 0x28]
    rax = v10132;

    // 0x142c248c2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10090;

    // 0x142c248d5: mov rcx, rax
    rcx = v14965;

    // 0x142c248d8: mov r14, rax
    r14 = v14965;

    // 0x142c248df: mov rax, rdi
    rax = v14976;

    // 0x142c248e2: mov r13, rdi
    r13 = v14976;

    // 0x142c24923: mov r14, r13
    r14 = v15023;

    // 0x142c24934: mov r13, r10
    r13 = v14669;

    // 0x142c2497f: mov r12, qword ptr [rbp - 0x18]
    r12 = v10068;

    // 0x142c24986: mov r15, qword ptr [rbp - 0x30]
    r15 = v12150;

    // 0x142c24a6e: mov r13, qword ptr [rbp - 0x20]
    r13 = v10090;

    // 0x142c24a78: mov r12, qword ptr [rbp - 0x28]
    r12 = v10132;

    // 0x142c24b5d: mov r15, r13
    r15 = v15686;

    // 0x142c24b60: mov rax, r13
    rax = v15686;

    // 0x142c24b67: mov r8, r12
    r8 = v15697;

    // 0x142c24b6a: mov rdx, r12
    rdx = v15697;

    // 0x142c24b86: mov rax, qword ptr [rbp - 0x18]
    rax = v10068;

    // 0x142c24b8a: mov rsi, rax
    rsi = v16145;

    // 0x142c24b98: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12150;

    // 0x142c24b9c: mov rdi, rsi
    rdi = v16167;

    // 0x142c24baf: mov r10, rax
    r10 = v16145;

    // 0x142c24bb2: mov rdi, rax
    rdi = v16145;

    // 0x142c24bc4: mov rax, rsi
    rax = v16167;

    // 0x142c24bc7: mov r14, rsi
    r14 = v16167;

    // 0x142c24bd5: mov rsi, r12
    rsi = v15697;

    // 0x142c24c2a: mov rdi, r15
    rdi = v16088;

    // 0x142c24c39: mov rdx, r12
    rdx = v15697;

    // 0x142c24c43: mov r12, qword ptr [rbp - 0x38]
    r12 = v9763;

    // 0x142c24ca0: mov r10, r15
    r10 = v16088;

    // 0x142c24ca3: mov rax, r15
    rax = v16088;

    // 0x142c24caa: mov rcx, r8
    rcx = v16099;

    // 0x142c24cb6: mov rax, rdx
    rax = v16636;

    // 0x142c24cbd: or r9, rax
    r9 = v16640;

    // 0x142c24cc5: mov r13, r15
    r13 = v16088;

    // 0x142c24ccc: mov rsi, r8
    rsi = v16099;

    // 0x142c24ccf: mov r11, r8
    r11 = v16099;

    // 0x142c24d18: or r9, rdx
    r9 = v16777;

    // 0x142c24d25: mov rdx, r10
    rdx = v16608;

    // 0x142c24d2c: mov rcx, r11
    rcx = v16680;

    // 0x142c24d91: or r9, rax
    r9 = v16991;

    // 0x142c24d97: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10132;

    // 0x142c24da1: mov rax, rcx
    rax = v17017;

    // 0x142c24da4: mov rsi, rcx
    rsi = v17017;

    // 0x142c24db8: or r9, rax
    r9 = v17023;

    // 0x142c24dd6: mov r8, rdi
    r8 = v17007;

    // 0x142c24e19: or r9, rsi
    r9 = v17179;

    // 0x142c24e8f: or r9, rax
    r9 = v17389;

    // 0x142c24e92: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v16149;

    // 0x142c24e99: mov rax, qword ptr [rbp - 0xe8]
    rax = v16171;

    // 0x142c24ea6: mov rax, rdx
    rax = v17415;

    // 0x142c24eba: or r9, rax
    r9 = v17419;

    // 0x142c24ebd: mov rax, rsi
    rax = v17403;

    // 0x142c24ed0: mov rcx, rax
    rcx = v17452;

    // 0x142c24ee9: mov r10, qword ptr [rbp - 0xf0]
    r10 = v16208;

    // 0x142c24ef3: mov r11, qword ptr [rbp - 0xe0]
    r11 = v16237;

    // 0x142c24f13: or r9, rsi
    r9 = v17551;

    // 0x142c24f22: mov r13, qword ptr [rbp - 0x38]
    r13 = v9763;

    // 0x142c24f7f: or r9, rax
    r9 = v17743;

    // 0x142c24f82: mov r14, qword ptr [rbp - 0x60]
    r14 = v3345;

    // 0x142c24f8c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3216;

    // 0x142c24f9b: mov rax, r8
    rax = v17787;

    // 0x142c24faf: or r9, rax
    r9 = v17791;

    // 0x142c24fbf: mov r12, rsi
    r12 = v17768;

    // 0x142c25003: or r9, rsi
    r9 = v17935;

    // 0x142c2506e: mov rbx, r9
    rbx = v17942;

    // 0x142c25086: or rbx, rax
    rbx = v18151;

    // 0x142c25093: mov rdx, rbx
    rdx = v18158;

    // 0x142c25096: xor rdx, rax
    rdx = v18165;

    // 0x142c2509d: mov rcx, rdx
    rcx = v18176;

    // 0x142c250a4: mov r11, rdx
    r11 = v18176;

    // 0x142c250bf: mov rdx, rbx
    rdx = v18158;

    // 0x142c250c2: xor rdx, rax
    rdx = v18216;

    // 0x142c250c9: mov rcx, rdx
    rcx = v18227;

    // 0x142c250d0: mov rsi, rdx
    rsi = v18227;

    // 0x142c250f4: mov r10, rsi
    r10 = v18284;

    // 0x142c25101: mov rsi, r14
    rsi = v17757;

    // 0x142c25104: xor rsi, rdx
    rsi = v18290;

    // 0x142c2510b: mov rcx, rsi
    rcx = v18301;

    // 0x142c25112: mov rax, rsi
    rax = v18301;

    // 0x142c25134: mov rsi, r14
    rsi = v17757;

    // 0x142c25137: xor rsi, rdx
    rsi = v18349;

    // 0x142c2513e: mov rcx, rsi
    rcx = v18360;

    // 0x142c25145: mov rdi, rsi
    rdi = v18360;

    // 0x142c25174: mov r8, r14
    r8 = v17757;

    // 0x142c25177: mov r12, r14
    r12 = v17757;

    // 0x142c2517a: xor r8, rdi
    r8 = v18427;

    // 0x142c25181: mov rcx, r8
    rcx = v18440;

    // 0x142c25188: mov rsi, r8
    rsi = v18440;

    // 0x142c251a6: xor r12, r8
    r12 = v18487;

    // 0x142c251ad: mov rcx, r12
    rcx = v18496;

    // 0x142c251b4: mov rdi, r12
    rdi = v18496;

    // 0x142c251df: mov r9, qword ptr [rbp - 0x258]
    r9 = v14810;

    // 0x142c251e6: mov rsi, r9
    rsi = v18554;

    // 0x142c251e9: xor rsi, rax
    rsi = v18552;

    // 0x142c251f0: mov rcx, rsi
    rcx = v18565;

    // 0x142c251f7: mov r8, rsi
    r8 = v18565;

    // 0x142c25219: mov rdx, qword ptr [rbp - 0x260]
    rdx = v14926;

    // 0x142c2523a: mov rdi, r9
    rdi = v18554;

    // 0x142c2523d: xor rdi, rax
    rdi = v18643;

    // 0x142c25244: mov rcx, rdi
    rcx = v18654;

    // 0x142c2524b: mov r8, rdi
    r8 = v18654;

    // 0x142c2526c: or rax, rsi
    rax = v18636;

    // 0x142c25279: mov rdi, r9
    rdi = v18554;

    // 0x142c2527c: xor rdi, rsi
    rdi = v18717;

    // 0x142c25283: mov rcx, rdi
    rcx = v18728;

    // 0x142c2528a: mov r8, rdi
    r8 = v18728;

    // 0x142c252a8: mov r9, rbx
    r9 = v18158;

    // 0x142c252ab: xor r9, rsi
    r9 = v18775;

    // 0x142c252b2: mov rcx, r9
    rcx = v18786;

    // 0x142c252b9: mov r12, r9
    r12 = v18786;

    // 0x142c252d0: or rdi, rax
    rdi = v18710;

    // 0x142c252de: mov rax, r10
    rax = v18330;

    // 0x142c25313: mov r8, qword ptr [rbp - 0x270]
    r8 = v13209;

    // 0x142c2531a: mov rsi, r8
    rsi = v18907;

    // 0x142c2531d: xor rsi, rax
    rsi = v18905;

    // 0x142c25324: mov rcx, rsi
    rcx = v18918;

    // 0x142c2532b: mov r12, rsi
    r12 = v18918;

    // 0x142c2533c: mov rdx, qword ptr [rbp - 0x278]
    rdx = v13327;

    // 0x142c2535a: mov rax, qword ptr [rbp - 0x68]
    rax = v3339;

    // 0x142c2535e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9586;

    // 0x142c25375: mov r10, r8
    r10 = v18907;

    // 0x142c25378: xor r10, rax
    r10 = v18992;

    // 0x142c2537f: mov rcx, r10
    rcx = v19003;

    // 0x142c25386: mov r12, r10
    r12 = v19003;

    // 0x142c25390: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v9329;

    // 0x142c25397: mov r15, qword ptr [rbp - 0x298]
    r15 = v9601;

    // 0x142c253b6: mov r14, rbx
    r14 = v18158;

    // 0x142c253b9: xor r14, r10
    r14 = v19065;

    // 0x142c253c0: mov rcx, r14
    rcx = v19076;

    // 0x142c253c7: mov r15, r14
    r15 = v19076;

    // 0x142c25403: xor rbx, r10
    rbx = v19144;

    // 0x142c2540a: mov rcx, rbx
    rcx = v19153;

    // 0x142c25411: mov r14, rbx
    r14 = v19153;

    // 0x142c25440: xor r8, r10
    r8 = v19212;

    // 0x142c25447: mov rcx, r8
    rcx = v19221;

    // 0x142c2544e: mov r14, r8
    r14 = v19221;

    // 0x142c25472: or rax, rdi
    rax = v18824;

    // 0x142c25499: mov r8, rcx
    r8 = v19349;

    // 0x142c254a0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6452;

    // 0x142c254a4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2873;

    // 0x142c254b8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6124;

    // 0x142c254c6: mov rcx, rsi
    rcx = v19391;

    // 0x142c254cd: mov rax, rsi
    rax = v19391;

    // 0x142c254f6: mov rsi, r10
    rsi = v19371;

    // 0x142c254fc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v18855;

    // 0x142c25500: sub rdx, r9
    rdx = v19471;

    // 0x142c2551b: imul r8, rcx
    r8 = v19494;

    // 0x142c25527: sub rax, r9
    rax = v19530;

    // 0x142c25537: mov r14, qword ptr [rbp - 0x80]
    r14 = v3216;

    // 0x142c2553b: mov rbx, r14
    rbx = v19556;

    // 0x142c2553e: xor rbx, r11
    rbx = v19554;

    // 0x142c25545: mov rcx, rbx
    rcx = v19567;

    // 0x142c2554c: mov r8, rbx
    r8 = v19567;

    // 0x142c25574: mov rbx, r14
    rbx = v19556;

    // 0x142c25577: xor rbx, r11
    rbx = v19617;

    // 0x142c2557e: mov rcx, rbx
    rcx = v19628;

    // 0x142c25585: mov rdx, rbx
    rdx = v19628;

    // 0x142c255bf: mov rbx, r14
    rbx = v19556;

    // 0x142c255c2: mov rax, r14
    rax = v19556;

    // 0x142c255c5: xor rbx, r8
    rbx = v19708;

    // 0x142c255cc: mov rcx, rbx
    rcx = v19721;

    // 0x142c255d3: mov r14, rbx
    r14 = v19721;

    // 0x142c2560c: mov r15, rax
    r15 = v19712;

    // 0x142c2560f: xor r15, r14
    r15 = v19797;

    // 0x142c25616: mov rcx, r15
    rcx = v19808;

    // 0x142c2561d: mov r13, r15
    r13 = v19808;

    // 0x142c2562e: mov rbx, rsi
    rbx = v19462;

    // 0x142c2564f: mov r13, rcx
    r13 = v19877;

    // 0x142c2565c: xor rax, r8
    rax = v19886;

    // 0x142c25663: mov rcx, rax
    rcx = v19895;

    // 0x142c2566a: mov r14, rax
    r14 = v19895;

    // 0x142c25677: mov rsi, r13
    rsi = v19924;

    // 0x142c25688: mov rdx, qword ptr [rbp - 0x38]
    rdx = v18330;

    // 0x142c25693: mov r11, qword ptr [rbp - 0x20]
    r11 = v19515;

    // 0x142c25697: mov r8, r14
    r8 = v19964;

    // 0x142c2569a: sub r8, r9
    r8 = v19985;

    // 0x142c256a0: sub r8, r10
    r8 = v19995;

    // 0x142c256ad: mov r12, qword ptr [rbp - 0x318]
    r12 = v4125;

    // 0x142c256b4: xor r12, rax
    r12 = v20011;

    // 0x142c256bb: mov rcx, r12
    rcx = v20022;

    // 0x142c256c2: mov r14, r12
    r14 = v20022;

    // 0x142c256ee: sub r14, r9
    r14 = v20083;

    // 0x142c256f4: sub r14, r10
    r14 = v20099;

    // 0x142c256f7: sub r14, r13
    r14 = v20107;

    // 0x142c25711: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5782;

    // 0x142c2571f: mov rcx, r12
    rcx = v20144;

    // 0x142c25726: mov r14, r12
    r14 = v20144;

    // 0x142c2572d: shr r14, cl
    r14 = v20159;

    // 0x142c2573e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4487;

    // 0x142c2574c: mov r12, rdx
    r12 = v19962;

    // 0x142c25752: sub r14, r9
    r14 = v20217;

    // 0x142c25758: sub r14, r10
    r14 = v20233;

    // 0x142c2575b: sub r14, r13
    r14 = v20241;

    // 0x142c2575e: sub r14, rsi
    r14 = v20249;

    // 0x142c25778: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v8923;

    // 0x142c25786: mov rax, rdi
    rax = v20286;

    // 0x142c2578d: mov rdx, rdi
    rdx = v20286;

    // 0x142c257ae: add r10, r11
    r10 = v19983;

    // 0x142c257b1: mov rcx, rdx
    rcx = v20328;

    // 0x142c257bb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6226;

    // 0x142c257c8: mov rdi, rdx
    rdi = v20374;

    // 0x142c257d2: sub rcx, r13
    rcx = v20364;

    // 0x142c257d5: sub rcx, rsi
    rcx = v20398;

    // 0x142c257d8: sub rcx, r8
    rcx = v20406;

    // 0x142c257e8: mov rcx, qword ptr [rbp - 0x228]
    rcx = v2792;

    // 0x142c257f9: add r9, rcx
    r9 = v20434;

    // 0x142c257ff: add r9, r13
    r9 = v20461;

    // 0x142c25802: add r9, rsi
    r9 = v20469;

    // 0x142c25805: add r9, r8
    r9 = v20477;

    // 0x142c25815: mov r13, qword ptr [rbp - 0x50]
    r13 = v9401;

    // 0x142c25820: add rcx, rdx
    rcx = v20495;

    // 0x142c2582e: mov rax, qword ptr [rbp - 0x2c8]
    rax = v9616;

    // 0x142c25840: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2805;

    // 0x142c25847: sub rax, rdx
    rax = t64;

    // 0x142c25857: mov r12, qword ptr [rbp - 0x70]
    r12 = v19420;

    // 0x142c2585b: mov rsi, r12
    rsi = v20574;

    // 0x142c25872: mov rsi, rdi
    rsi = v20385;

    // 0x142c25875: or rsi, qword ptr [rbp - 0x78]
    rsi = v20193;

    // 0x142c25880: imul rcx, rax
    rcx = v20550;

    // 0x142c25893: sub rsi, rdx
    rsi = t64;

    // 0x142c25896: sub rsi, rcx
    rsi = t65;

    // 0x142c258a1: add rsi, rcx
    rsi = v20643;

    // 0x142c258a4: add rsi, rdx
    rsi = t66;

    // 0x142c258b5: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v10179;

    // 0x142c258bc: mov rax, rsi
    rax = v20713;

    // 0x142c258bf: xor rax, rdi
    rax = v20711;

    // 0x142c258c6: mov rcx, rax
    rcx = v20724;

    // 0x142c258cd: mov rdx, rax
    rdx = v20724;

    // 0x142c258e4: mov r9, rsi
    r9 = v20713;

    // 0x142c258e7: xor r9, r8
    r9 = v20760;

    // 0x142c258ee: mov rcx, r9
    rcx = v20771;

    // 0x142c258f5: mov rax, r9
    rax = v20771;

    // 0x142c25917: mov r8, rsi
    r8 = v20713;

    // 0x142c2591a: xor r8, rdi
    r8 = v20822;

    // 0x142c25921: mov rcx, r8
    rcx = v20833;

    // 0x142c25928: mov r9, r8
    r9 = v20833;

    // 0x142c25956: or rdx, rcx
    rdx = v20864;

    // 0x142c25963: xor rsi, rdi
    rsi = v20905;

    // 0x142c2596a: mov rcx, rsi
    rcx = v20914;

    // 0x142c25971: mov r8, rsi
    r8 = v20914;

    // 0x142c25992: or rax, rdx
    rax = v20898;

    // 0x142c259c1: mov r8, rax
    r8 = v21019;

    // 0x142c259c4: xor r8, rdi
    r8 = v21021;

    // 0x142c259cb: mov rcx, r8
    rcx = v21032;

    // 0x142c259d2: mov r9, r8
    r9 = v21032;

    // 0x142c259ed: mov r10, rax
    r10 = v21019;

    // 0x142c259f0: xor r10, r8
    r10 = v21072;

    // 0x142c259f7: mov rcx, r10
    rcx = v21083;

    // 0x142c259fe: mov rdi, r10
    rdi = v21083;

    // 0x142c25a29: mov r10, rax
    r10 = v21019;

    // 0x142c25a2c: xor r10, r9
    r10 = v21139;

    // 0x142c25a33: mov rcx, r10
    rcx = v21150;

    // 0x142c25a3a: mov r11, r10
    r11 = v21150;

    // 0x142c25a65: xor rax, r10
    rax = v21206;

    // 0x142c25a6c: mov rcx, rax
    rcx = v21215;

    // 0x142c25a73: mov r11, rax
    r11 = v21215;

    // 0x142c25a7d: or r9, r8
    r9 = v21132;

    // 0x142c25a9b: or rax, r9
    rax = v21244;

    // 0x142c25aa9: mov rax, qword ptr [rbp - 0x250]
    rax = v17922;

    // 0x142c25ab9: mov rcx, qword ptr [rbp - 0x240]
    rcx = v18138;

    // 0x142c25ad4: mov r8, rax
    r8 = v21359;

    // 0x142c25ad7: xor r8, rdi
    r8 = v21361;

    // 0x142c25ade: mov rcx, r8
    rcx = v21372;

    // 0x142c25ae5: mov rdx, r8
    rdx = v21372;

    // 0x142c25afc: mov r10, rax
    r10 = v21359;

    // 0x142c25aff: xor r10, r9
    r10 = v21408;

    // 0x142c25b06: mov rcx, r10
    rcx = v21419;

    // 0x142c25b0d: mov r8, r10
    r8 = v21419;

    // 0x142c25b2f: mov r9, rax
    r9 = v21359;

    // 0x142c25b32: xor r9, rdi
    r9 = v21470;

    // 0x142c25b39: mov rcx, r9
    rcx = v21481;

    // 0x142c25b40: mov r10, r9
    r10 = v21481;

    // 0x142c25b6e: or rdi, rcx
    rdi = v21512;

    // 0x142c25b7b: xor rax, r8
    rax = v21553;

    // 0x142c25b82: mov rcx, rax
    rcx = v21562;

    // 0x142c25b89: mov r9, rax
    r9 = v21562;

    // 0x142c25bac: or rax, rdi
    rax = v21546;

    // 0x142c25bbe: mov rax, qword ptr [rbp - 0x288]
    rax = v12964;

    // 0x142c25bce: mov rcx, qword ptr [rbp - 0x280]
    rcx = v13178;

    // 0x142c25be9: mov r8, rax
    r8 = v21698;

    // 0x142c25bec: xor r8, rdi
    r8 = v21700;

    // 0x142c25bf3: mov rcx, r8
    rcx = v21711;

    // 0x142c25bfa: mov rdx, r8
    rdx = v21711;

    // 0x142c25c0e: mov r10, rax
    r10 = v21698;

    // 0x142c25c11: xor r10, r9
    r10 = v21740;

    // 0x142c25c18: mov rcx, r10
    rcx = v21751;

    // 0x142c25c1f: mov r11, r10
    r11 = v21751;

    // 0x142c25c51: mov r9, rax
    r9 = v21698;

    // 0x142c25c54: xor r9, rdi
    r9 = v21818;

    // 0x142c25c5b: mov rcx, r9
    rcx = v21829;

    // 0x142c25c62: mov r10, r9
    r10 = v21829;

    // 0x142c25c83: or rdi, r8
    rdi = v21811;

    // 0x142c25c90: xor rax, r8
    rax = v21892;

    // 0x142c25c97: mov rcx, rax
    rcx = v21901;

    // 0x142c25c9e: mov r9, rax
    r9 = v21901;

    // 0x142c25cc1: or rax, rdi
    rax = v21885;

    // 0x142c25ce4: mov r15, qword ptr [rbp - 0x58]
    r15 = v3295;

    // 0x142c25d15: mov rax, rdi
    rax = v22058;

    // 0x142c25d1b: mov r9, rax
    r9 = v22069;

    // 0x142c25d36: mov rsi, qword ptr [rbp - 8]
    rsi = v19349;

    // 0x142c25d3a: mov r8, rsi
    r8 = v22102;

    // 0x142c25d59: mov rax, r8
    rax = v22106;

    // 0x142c25d5f: mov rcx, rax
    rcx = v22120;

    // 0x142c25d62: add rdx, r14
    rdx = v22112;

    // 0x142c25d65: mov r14, rsi
    r14 = v22102;

    // 0x142c25d70: add r10, rdx
    r10 = v22127;

    // 0x142c25d73: add rcx, r9
    rcx = v22074;

    // 0x142c25d76: adc r10, rbx
    r10 = v22094;

    // 0x142c25d95: mov rax, rdi
    rax = v22058;

    // 0x142c25d9b: mov rdi, rax
    rdi = v22183;

    // 0x142c25da4: add rdi, qword ptr [rbp - 0x178]
    rdi = v22188;

    // 0x142c25dab: adc r11, qword ptr [rbp - 0x180]
    r11 = v22198;

    // 0x142c25dca: mov rax, r8
    rax = v22106;

    // 0x142c25dd0: mov r8, rax
    r8 = v22232;

    // 0x142c25dd3: add rdx, r9
    rdx = v22224;

    // 0x142c25dda: add r14, rdx
    r14 = v22239;

    // 0x142c25ddd: add r8, rdi
    r8 = v22206;

    // 0x142c25de0: adc r14, r11
    r14 = v22214;

    // 0x142c25df5: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2873;

    // 0x142c25e12: mov rdi, r15
    rdi = v22010;

    // 0x142c25e35: mov r15, r12
    r15 = v20574;

    // 0x142c25e3b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19924;

    // 0x142c25e52: imul r14, r11
    r14 = v22267;

    // 0x142c25e56: mov rax, r11
    rax = v22388;

    // 0x142c25e59: mul r8
    rax = v22259;

    // 0x142c25e5c: add rdx, r14
    rdx = v22406;

    // 0x142c25e73: mov rcx, qword ptr [rbp - 0x188]
    rcx = v2944;

    // 0x142c25e7a: mov rax, rcx
    rax = v22463;

    // 0x142c25e7d: and rax, 0xffffffffffffff00
    rax = t67;

    // 0x142c25e83: sub rax, rcx
    rax = t68;

    // 0x142c25e86: add rax, qword ptr [rbp - 0x160]
    rax = v22474;

    // 0x142c25e8d: imul rax, qword ptr [rbp - 0x10]
    rax = v22482;

    // 0x142c25e9c: imul r8, rcx
    r8 = t69;

    // 0x142c25ea0: sub r8, rax
    r8 = t70;

    // 0x142c25ea7: mov r14, rsi
    r14 = v22365;

    // 0x142c25eaa: add r8, rax
    r8 = v22490;

    // 0x142c25ead: lea rax, [r8 + rcx]
    rax = t71;

    // 0x142c25eb1: mov rdx, rcx
    rdx = v22463;

    // 0x142c25eb4: neg r8
    r8 = t72;

    // 0x142c25eb7: mov rcx, r8
    rcx = v22526;

    // 0x142c25eba: sub rcx, rdx
    rcx = t73;

    // 0x142c25eca: mov r12, rdi
    r12 = v22320;

    // 0x142c25eda: add rdi, rcx
    rdi = t74;

    // 0x142c25edd: imul rdi, qword ptr [rbp - 0x18]
    rdi = v22565;

    // 0x142c25ee2: add rax, rdi
    rax = t75;

    // 0x142c25ee5: sub r8, rdi
    r8 = t76;

    // 0x142c25eec: add r8, rax
    r8 = v22577;

    // 0x142c25efb: mov r11, qword ptr [rbp - 0x190]
    r11 = v2957;

    // 0x142c25f02: sub rax, r11
    rax = t77;

    // 0x142c25f0f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6124;

    // 0x142c25f16: mov r8, r10
    r8 = v22630;

    // 0x142c25f20: mov rcx, r8
    rcx = v22641;

    // 0x142c25f27: mov rdi, r8
    rdi = v22641;

    // 0x142c25f2e: shr rdi, cl
    rdi = v22656;

    // 0x142c25f31: imul rax, qword ptr [rbp - 0x48]
    rax = v22620;

    // 0x142c25f47: mov rcx, r10
    rcx = v22683;

    // 0x142c25f4e: mov r9, r10
    r9 = v22683;

    // 0x142c25f76: add r11, rax
    r11 = t78;

    // 0x142c25f79: sub rcx, r11
    rcx = t79;

    // 0x142c25f86: add rdx, rcx
    rdx = t80;

    // 0x142c25f89: imul rdx, r15
    rdx = v22768;

    // 0x142c25f8d: add r11, rdx
    r11 = t81;

    // 0x142c25f90: add rdx, rax
    rdx = t82;

    // 0x142c25f93: mov r15, qword ptr [rbp - 0x68]
    r15 = v3339;

    // 0x142c25fb4: add r15d, eax
    r15 = 0x0;

    // 0x142c25fca: neg rdx
    rdx = t83;

    // 0x142c25fd7: mov r10, rsi
    r10 = v22875;

    // 0x142c25fda: xor r10, r8
    r10 = v22890;

    // 0x142c25fe1: mov rcx, r10
    rcx = v22901;

    // 0x142c25fe8: mov r9, r10
    r9 = v22901;

    // 0x142c25ff6: add rdx, r11
    rdx = v22780;

    // 0x142c2600a: mov r11, rsi
    r11 = v22875;

    // 0x142c2600d: xor r11, r10
    r11 = v22953;

    // 0x142c26014: mov rcx, r11
    rcx = v22964;

    // 0x142c2601b: mov r8, r11
    r8 = v22964;

    // 0x142c26039: mov r11, rsi
    r11 = v22875;

    // 0x142c2603c: xor r11, r10
    r11 = v23011;

    // 0x142c26043: mov rcx, r11
    rcx = v23022;

    // 0x142c2604a: mov rbx, r11
    rbx = v23022;

    // 0x142c26078: mov r11, qword ptr [rbp - 0x328]
    r11 = v6930;

    // 0x142c2607f: shl r11d, 0x1a
    r11 = 0x4000000;

    // 0x142c26090: or r9, rcx
    r9 = v23053;

    // 0x142c260a1: xor rsi, r9
    rsi = v23129;

    // 0x142c260a8: mov rcx, rsi
    rcx = v23138;

    // 0x142c260af: mov r10, rsi
    r10 = v23138;

    // 0x142c260e7: mov rdi, r11
    rdi = v23089;

    // 0x142c2611b: mov rdi, rcx
    rdi = v23283;

    // 0x142c26124: add rdi, rcx
    rdi = v23283;

    // 0x142c2614f: shl r8, 0x2a
    r8 = 0x0;

    // 0x142c26153: sub rcx, rdx
    rcx = t84;

    // 0x142c26156: add rcx, r8
    rcx = v23383;

    // 0x142c26159: mov rbx, qword ptr [rbp - 0x78]
    rbx = v20193;

    // 0x142c2615d: imul rcx, rbx
    rcx = v23391;

    // 0x142c26161: add rcx, rdx
    rcx = t85;

    // 0x142c2616e: mov rdx, qword ptr [rbp - 0x2f8]
    rdx = v8825;

    // 0x142c26179: sub rdx, rcx
    rdx = t86;

    // 0x142c2617c: mov r13, qword ptr [rbp - 0xc8]
    r13 = v20374;

    // 0x142c26187: sub rsi, rcx
    rsi = t87;

    // 0x142c2618a: add rcx, rdx
    rcx = v23405;

    // 0x142c2618d: sub rsi, rdx
    rsi = v23435;

    // 0x142c26190: mov rax, qword ptr [rbp - 0x50]
    rax = v20505;

    // 0x142c26198: add rsi, rcx
    rsi = v23443;

    // 0x142c2619f: mov rsi, qword ptr [rbp - 8]
    rsi = v19349;

    // 0x142c261a3: mov r10, qword ptr [rbp - 0x198]
    r10 = v2970;

    // 0x142c261b8: imul rdx, rsi
    rdx = 0x0;

    // 0x142c261c6: imul rcx, rsi
    rcx = 0x0;

    // 0x142c261ca: mov rdi, rcx
    rdi = v23500;

    // 0x142c261cd: sub rdi, r10
    rdi = t88;

    // 0x142c261d0: mov r9, qword ptr [rbp - 0x80]
    r9 = v3216;

    // 0x142c261d4: lea rsi, [rdi + r9]
    rsi = v23506;

    // 0x1403ac5ee: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac5f3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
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
    *(uint8_t*)0x7fff001fee77 = t96;
    *(uint8_t*)0x7fff001fee76 = t97;
    *(uint8_t*)0x7fff001fee75 = t98;
    *(uint8_t*)0x7fff001fee74 = t99;
    *(uint8_t*)0x7fff001fee73 = t100;
    *(uint8_t*)0x7fff001fee72 = t101;
    *(uint8_t*)0x7fff001fee71 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feecf = t110;
    *(uint8_t*)0x7fff001feece = t111;
    *(uint8_t*)0x7fff001feecd = t112;
    *(uint8_t*)0x7fff001feecc = t113;
    *(uint8_t*)0x7fff001feecb = t114;
    *(uint8_t*)0x7fff001feeca = t115;
    *(uint8_t*)0x7fff001feec9 = t116;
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
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001fef2f = t124;
    *(uint8_t*)0x7fff001fef2e = t125;
    *(uint8_t*)0x7fff001fef2d = t126;
    *(uint8_t*)0x7fff001fef2c = t127;
    *(uint8_t*)0x7fff001fef2b = t128;
    *(uint8_t*)0x7fff001fef2a = t129;
    *(uint8_t*)0x7fff001fef29 = t130;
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
    *(uint8_t*)0x7fff001fef3f = t131;
    *(uint8_t*)0x7fff001fef3e = t132;
    *(uint8_t*)0x7fff001fef3d = t133;
    *(uint8_t*)0x7fff001fef3c = t134;
    *(uint8_t*)0x7fff001fef3b = t135;
    *(uint8_t*)0x7fff001fef3a = t136;
    *(uint8_t*)0x7fff001fef39 = t137;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t138;
    *(uint8_t*)0x7fff001fef46 = t139;
    *(uint8_t*)0x7fff001fef45 = t140;
    *(uint8_t*)0x7fff001fef44 = t141;
    *(uint8_t*)0x7fff001fef43 = t142;
    *(uint8_t*)0x7fff001fef42 = t143;
    *(uint8_t*)0x7fff001fef41 = t144;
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
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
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
    *(uint8_t*)0x7fff001fef97 = t152;
    *(uint8_t*)0x7fff001fef96 = t153;
    *(uint8_t*)0x7fff001fef95 = t154;
    *(uint8_t*)0x7fff001fef94 = t155;
    *(uint8_t*)0x7fff001fef93 = t156;
    *(uint8_t*)0x7fff001fef92 = t157;
    *(uint8_t*)0x7fff001fef91 = t158;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t159;
    *(uint8_t*)0x7fff001fef9e = t160;
    *(uint8_t*)0x7fff001fef9d = t161;
    *(uint8_t*)0x7fff001fef9c = t162;
    *(uint8_t*)0x7fff001fef9b = t163;
    *(uint8_t*)0x7fff001fef9a = t164;
    *(uint8_t*)0x7fff001fef99 = t165;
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
    *(uint8_t*)0x7fff001fefb7 = t166;
    *(uint8_t*)0x7fff001fefb6 = t167;
    *(uint8_t*)0x7fff001fefb5 = t168;
    *(uint8_t*)0x7fff001fefb4 = t169;
    *(uint8_t*)0x7fff001fefb3 = t170;
    *(uint8_t*)0x7fff001fefb2 = t171;
    *(uint8_t*)0x7fff001fefb1 = t172;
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

    // 0x1403ac5fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023bea6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x96;
    *(uint8_t*)0x7fff001fee46 = 0xc6;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0x44;
    *(uint8_t*)0x7fff001fee42 = 0x13;
    *(uint8_t*)0x7fff001fee41 = 0xd6;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023beb7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdf;
    *(uint8_t*)0x7fff001fefde = 0x92;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0xfd;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x2a;
    *(uint8_t*)0x7fff001fefd9 = 0x5e;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c22652: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c22661: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x96;
    *(uint8_t*)0x7fff001fec0e = 0xc6;
    *(uint8_t*)0x7fff001fec0d = 0xa1;
    *(uint8_t*)0x7fff001fec0c = 0x5d;
    *(uint8_t*)0x7fff001fec0b = 0x44;
    *(uint8_t*)0x7fff001fec0a = 0x13;
    *(uint8_t*)0x7fff001fec09 = 0xd6;
    *(uint64_t*)0x7fff001fec08 = v2792;

    // 0x142c2266d: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t173;
    *(uint8_t*)0x7fff001fece6 = t174;
    *(uint8_t*)0x7fff001fece5 = t175;
    *(uint8_t*)0x7fff001fece4 = t176;
    *(uint8_t*)0x7fff001fece3 = t177;
    *(uint8_t*)0x7fff001fece2 = t178;
    *(uint8_t*)0x7fff001fece1 = t179;
    *(uint64_t*)0x7fff001fece0 = v2805;

    // 0x142c22679: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v2818;

    // 0x142c2269f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1db002343da95b3;

    // 0x142c226b6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1db002343da95b4;

    // 0x142c226ed: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2911;

    // 0x142c22703: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t180;
    *(uint8_t*)0x7fff001fecae = t181;
    *(uint8_t*)0x7fff001fecad = t182;
    *(uint8_t*)0x7fff001fecac = t183;
    *(uint8_t*)0x7fff001fecab = t184;
    *(uint8_t*)0x7fff001fecaa = t185;
    *(uint8_t*)0x7fff001feca9 = t186;
    *(uint64_t*)0x7fff001feca8 = v2944;

    // 0x142c2270f: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t187;
    *(uint8_t*)0x7fff001feca6 = t188;
    *(uint8_t*)0x7fff001feca5 = t189;
    *(uint8_t*)0x7fff001feca4 = t190;
    *(uint8_t*)0x7fff001feca3 = t191;
    *(uint8_t*)0x7fff001feca2 = t192;
    *(uint8_t*)0x7fff001feca1 = t193;
    *(uint64_t*)0x7fff001feca0 = v2957;

    // 0x142c2271e: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t194;
    *(uint8_t*)0x7fff001fec9e = t195;
    *(uint8_t*)0x7fff001fec9d = t196;
    *(uint8_t*)0x7fff001fec9c = t197;
    *(uint8_t*)0x7fff001fec9b = t198;
    *(uint8_t*)0x7fff001fec9a = t199;
    *(uint8_t*)0x7fff001fec99 = t200;
    *(uint64_t*)0x7fff001fec98 = v2970;

    // 0x142c2272d: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x40;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x3d;
    *(uint64_t*)0x7fff001fec00 = v2983;

    // 0x142c2273c: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t201;
    *(uint8_t*)0x7fff001fec96 = t202;
    *(uint8_t*)0x7fff001fec95 = t203;
    *(uint8_t*)0x7fff001fec94 = t204;
    *(uint8_t*)0x7fff001fec93 = t205;
    *(uint8_t*)0x7fff001fec92 = t206;
    *(uint8_t*)0x7fff001fec91 = t207;
    *(uint64_t*)0x7fff001fec90 = v2996;

    // 0x142c2274b: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3009;

    // 0x142c22752: mov edx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t208;

    // 0x142c2275a: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t135;
    *(uint8_t*)0x7fff001fedfa = t136;
    *(uint8_t*)0x7fff001fedf9 = t137;
    *(uint32_t*)0x7fff001fedf8 = v3022;

    // 0x142c22765: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3032;

    // 0x142c22774: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3045;

    // 0x142c22783: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t209;
    *(uint8_t*)0x7fff001fee2e = t210;
    *(uint8_t*)0x7fff001fee2d = t211;
    *(uint8_t*)0x7fff001fee2c = t212;
    *(uint8_t*)0x7fff001fee2b = t213;
    *(uint8_t*)0x7fff001fee2a = t214;
    *(uint8_t*)0x7fff001fee29 = t215;
    *(uint64_t*)0x7fff001fee28 = v3058;

    // 0x142c2278f: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3071;

    // 0x142c2279e: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3084;

    // 0x142c227ad: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = t216;
    *(uint8_t*)0x7fff001fea8e = t217;
    *(uint8_t*)0x7fff001fea8d = t218;
    *(uint8_t*)0x7fff001fea8c = t219;
    *(uint8_t*)0x7fff001fea8b = t220;
    *(uint8_t*)0x7fff001fea8a = t221;
    *(uint8_t*)0x7fff001fea89 = t222;
    *(uint64_t*)0x7fff001fea88 = v3097;

    // 0x142c227bc: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v3110;

    // 0x142c227cb: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3123;

    // 0x142c2282b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3216;

    // 0x142c22842: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3240;

    // 0x142c228a7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3345;

    // 0x142c228b5: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xdf;
    *(uint8_t*)0x7fff001fedde = 0x92;
    *(uint8_t*)0x7fff001feddd = 0xce;
    *(uint8_t*)0x7fff001feddc = 0xfd;
    *(uint8_t*)0x7fff001feddb = 0x80;
    *(uint8_t*)0x7fff001fedda = 0x2a;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v3295;

    // 0x142c228d3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x142c228dd: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3421;

    // 0x142c22adf: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3760;

    // 0x142c22af7: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22afd: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22b83: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4241;

    // 0x142c22b8e: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4259;

    // 0x142c22b9c: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4125;

    // 0x142c22bc8: mov qword ptr [rbp - 0x310], r10
    *(uint8_t*)0x7fff001feb27 = 0xab;
    *(uint8_t*)0x7fff001feb26 = 0xdb;
    *(uint8_t*)0x7fff001feb25 = 0xd8;
    *(uint8_t*)0x7fff001feb24 = 0xdf;
    *(uint8_t*)0x7fff001feb23 = 0x41;
    *(uint8_t*)0x7fff001feb22 = 0xa1;
    *(uint8_t*)0x7fff001feb21 = 0x3a;
    *(uint64_t*)0x7fff001feb20 = v4221;

    // 0x142c22bdc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4356;

    // 0x142c22c2a: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4449;

    // 0x142c22c36: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x142c22c3f: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x1;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x142c22c47: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4487;

    // 0x142c22c52: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v2873;

    // 0x142c22c5d: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v4528;

    // 0x142c22c72: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t223;
    *(uint8_t*)0x7fff001fee0e = t224;
    *(uint8_t*)0x7fff001fee0d = t225;
    *(uint8_t*)0x7fff001fee0c = t226;
    *(uint8_t*)0x7fff001fee0b = t227;
    *(uint8_t*)0x7fff001fee0a = t228;
    *(uint8_t*)0x7fff001fee09 = t229;
    *(uint64_t*)0x7fff001fee08 = v4547;

    // 0x142c22c7a: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t230;
    *(uint8_t*)0x7fff001fed8e = t231;
    *(uint8_t*)0x7fff001fed8d = t232;
    *(uint8_t*)0x7fff001fed8c = t233;
    *(uint8_t*)0x7fff001fed8b = t234;
    *(uint8_t*)0x7fff001fed8a = t235;
    *(uint8_t*)0x7fff001fed89 = t236;
    *(uint64_t*)0x7fff001fed88 = v4566;

    // 0x142c22c8d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4585;

    // 0x142c22cbb: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3339;

    // 0x142c22cc2: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x1f;

    // 0x142c22cd1: mov qword ptr [rbp - 0x390], r12
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x7f;
    *(uint8_t*)0x7fff001feaa4 = 0xff;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x1f;
    *(uint8_t*)0x7fff001feaa1 = 0xee;
    *(uint64_t*)0x7fff001feaa0 = v2673;

    // 0x142c22ce0: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x142c22d1b: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22d22: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4689;

    // 0x142c22d2f: cmp dl, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22d35: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x142c22d4c: cmp dil, 4
    *(bytes<0>*)<sym> = 0xff;

    // 0x142c22d9b: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22dae: cmp al, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22dbb: cmp r15b, r12b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x142c22de8: cmp dil, 4
    *(bytes<0>*)<sym> = 0xff;

    // 0x142c22e49: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5224;

    // 0x142c22e63: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t237;
    *(uint8_t*)0x7fff001fee06 = t238;
    *(uint8_t*)0x7fff001fee05 = t239;
    *(uint8_t*)0x7fff001fee04 = t240;
    *(uint8_t*)0x7fff001fee03 = t241;
    *(uint8_t*)0x7fff001fee02 = t242;
    *(uint8_t*)0x7fff001fee01 = t243;
    *(uint64_t*)0x7fff001fee00 = v5246;

    // 0x142c22e84: cmp sil, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x142c22e8a: cmp sil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22ebe: cmp cl, 4
    *(bytes<0>*)<sym> = 0xff;

    // 0x142c22ec5: cmp dil, bl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x142c22ecb: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22ed9: cmp r10b, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22f28: cmp al, 4
    *(bytes<0>*)<sym> = 0xff;

    // 0x142c22f30: cmp bl, r13b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x142c22f38: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22f45: cmp r15b, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c22fff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x167905864c6b8fab;

    // 0x142c23007: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x142c23017: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5782;

    // 0x142c23043: mov qword ptr [rbp - 0x2e8], r9
    *(uint8_t*)0x7fff001feb4f = 0xad;
    *(uint8_t*)0x7fff001feb4e = 0x60;
    *(uint8_t*)0x7fff001feb4d = 0x61;
    *(uint8_t*)0x7fff001feb4c = 0x6b;
    *(uint8_t*)0x7fff001feb4b = 0x77;
    *(uint8_t*)0x7fff001feb4a = 0x7a;
    *(uint8_t*)0x7fff001feb49 = 0x88;
    *(uint64_t*)0x7fff001feb48 = v5869;

    // 0x142c23056: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc2c832f857b9f8a7;

    // 0x142c230a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1f2b26a0a1816e6e;

    // 0x142c230ac: mov dword ptr [rbp - 0x200], edx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x142c23112: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6226;

    // 0x142c23128: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23138: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v6124;

    // 0x142c23164: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v6220;

    // 0x142c23175: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23184: mov dword ptr [rbp - 0x1cc], ecx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint32_t*)0x7fff001fec64 = 0x1;

    // 0x142c231c3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c231ce: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6452;

    // 0x142c23330: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6878;

    // 0x142c2333d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6898;

    // 0x142c23349: mov qword ptr [rbp - 0x328], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v6930;

    // 0x142c23353: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6659;

    // 0x142c23435: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xffff0000;

    // 0x142c23455: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23467: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142c2357c: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x142c235af: mov dword ptr [rbp - 0x20c], eax
    *(uint8_t*)0x7fff001fec27 = 0x6;
    *(uint8_t*)0x7fff001fec26 = 0xe2;
    *(uint8_t*)0x7fff001fec25 = 0x1e;
    *(uint8_t*)0x7fff001fec24 = 0xe5;
    *(uint32_t*)0x7fff001fec24 = 0x6e21ee5;

    // 0x142c235cb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7844;

    // 0x142c235eb: mov dword ptr [rbp - 0x1ec], r8d
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x142c236e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c236fb: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x2;
    *(uint8_t*)0x7fff001fec21 = 0x1e;
    *(uint8_t*)0x7fff001fec20 = 0xe5;
    *(uint32_t*)0x7fff001fec20 = 0x21ee5;

    // 0x142c23703: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x2;
    *(uint8_t*)0x7fff001fec29 = 0x1e;
    *(uint8_t*)0x7fff001fec28 = 0xe5;
    *(uint32_t*)0x7fff001fec28 = 0x21ee5;

    // 0x142c2370c: mov qword ptr [rbp - 0x370], r12
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v8250;

    // 0x142c23716: mov dword ptr [rbp - 0x168], r15d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x142c23747: imul ecx, r13d
    *(bytes<0>*)<sym> = t244;

    // 0x142c2374d: shr edi, 0x14
    *(bytes<0>*)<sym> = t245;

    // 0x142c23759: and ecx, r8d
    *(bytes<0>*)<sym> = t246;

    // 0x142c2375c: cmp ecx, ebx
    *(bytes<0>*)<sym> = v8356;

    // 0x142c23761: mov r11d, edi
    *(bytes<0>*)<sym> = t247;

    // 0x142c23764: shl edi, 0x14
    *(bytes<0>*)<sym> = t248;

    // 0x142c23767: or edi, ecx
    *(bytes<0>*)<sym> = t249;

    // 0x142c23769: shr r11d, 0xb
    *(bytes<0>*)<sym> = t250;

    // 0x142c2376d: and r11d, 1
    *(bytes<0>*)<sym> = t251;

    // 0x142c23777: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t252;

    // 0x142c2389c: mov dword ptr [rbp - 0x1e8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x1;
    *(uint32_t*)0x7fff001fec48 = 0x1;

    // 0x142c238ac: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0xfa;
    *(uint8_t*)0x7fff001feb3a = 0xe1;
    *(uint8_t*)0x7fff001feb39 = 0xe0;
    *(uint64_t*)0x7fff001feb38 = v8825;

    // 0x142c2393b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x213888ebd81de40e;

    // 0x142c23943: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x142c23953: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0xfa;
    *(uint8_t*)0x7fff001feb5d = 0xe1;
    *(uint8_t*)0x7fff001feb5c = 0xe0;
    *(uint8_t*)0x7fff001feb5b = 0xb6;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0xff;
    *(uint64_t*)0x7fff001feb58 = v8923;

    // 0x142c2397f: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0xe2;
    *(uint8_t*)0x7fff001feb66 = 0xd0;
    *(uint8_t*)0x7fff001feb65 = 0x80;
    *(uint8_t*)0x7fff001feb64 = 0x30;
    *(uint8_t*)0x7fff001feb63 = 0x3b;
    *(uint8_t*)0x7fff001feb62 = 0xa;
    *(uint8_t*)0x7fff001feb61 = 0xad;
    *(uint64_t*)0x7fff001feb60 = v8972;

    // 0x142c23992: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6b52429424445f42;

    // 0x142c2399a: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x142c239de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x457804214ba32be5;

    // 0x142c239e9: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x142c23a73: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9329;

    // 0x142c23af1: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9401;

    // 0x142c23b53: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x1;
    *(uint8_t*)0x7fff001feacb = 0x40;
    *(uint8_t*)0x7fff001feaca = 0x1b;
    *(uint8_t*)0x7fff001feac9 = 0x8;
    *(uint64_t*)0x7fff001feac8 = v9565;

    // 0x142c23b65: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t253;
    *(uint8_t*)0x7fff001fedee = t254;
    *(uint8_t*)0x7fff001feded = t255;
    *(uint8_t*)0x7fff001fedec = t256;
    *(uint8_t*)0x7fff001fedeb = t257;
    *(uint8_t*)0x7fff001fedea = t258;
    *(uint8_t*)0x7fff001fede9 = t259;
    *(uint64_t*)0x7fff001fede8 = v9586;

    // 0x142c23b6d: mov qword ptr [rbp - 0x298], rbx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x4;
    *(uint64_t*)0x7fff001feb98 = v9601;

    // 0x142c23b78: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x6;
    *(uint64_t*)0x7fff001feb68 = v9616;

    // 0x142c23b83: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x6;
    *(uint64_t*)0x7fff001fead8 = v9631;

    // 0x142c23b8e: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x3;
    *(uint64_t*)0x7fff001fead0 = v9646;

    // 0x142c23bc6: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23be1: cmp dl, dil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23c22: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23c29: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v9763;

    // 0x142c23c49: cmp bl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23c54: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23c5e: cmp r11b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23c93: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v10072;

    // 0x142c23cb6: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10114;

    // 0x142c23ce2: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10179;

    // 0x142c23cf3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10201;

    // 0x142c23cfd: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v10090;

    // 0x142c23d11: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v10250;

    // 0x142c23d18: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10132;

    // 0x142c23d24: mov dword ptr [rbp - 0x170], r8d
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x142c23d2b: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23d31: cmp dl, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23d44: mov dword ptr [rbp - 0x9c], r8d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142c23d6b: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v10394;

    // 0x142c23d80: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v10423;

    // 0x142c23d8b: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23dab: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23dbc: cmp dl, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23dc1: cmp dil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23de0: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x142c23e22: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v10068;

    // 0x142c23e34: mov dword ptr [rbp - 0x1fc], edx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x142c23e3a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23e42: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23e53: mov dword ptr [rbp - 0x1f8], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x142c23e83: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23e95: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23ea1: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23eb1: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23eca: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x142c23f26: mov dword ptr [rbp - 0x1e4], esi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x142c23f2c: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23f32: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23f44: mov dword ptr [rbp - 0x1e0], r8d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x142c23f73: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c23f8f: cmp bl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23f99: cmp sil, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23f9f: cmp dil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c23fb8: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x142c23fff: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v11508;

    // 0x142c24006: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2400b: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2400e: mov dword ptr [rbp - 0x40], r15d
    *(uint32_t*)0x7fff001fedf0 = 0x802a5e02;

    // 0x142c24020: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v11579;

    // 0x142c24056: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24068: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24074: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24081: cmp r12b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2409a: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v11791;

    // 0x142c2412a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11980;

    // 0x142c2413c: mov qword ptr [rbp - 0x338], r9
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12007;

    // 0x142c24143: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2414c: cmp cl, dil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24160: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v12065;

    // 0x142c241af: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c241ce: cmp r9b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c241df: cmp bl, r11b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c241e5: cmp r12b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24200: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v12317;

    // 0x142c24259: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v12150;

    // 0x142c24284: mov qword ptr [rbp - 0x350], r8
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v12492;

    // 0x142c2428b: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24292: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c242a9: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v12550;

    // 0x142c242d6: cmp r13b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c242f3: cmp r9b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24301: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24308: cmp bl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2432c: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v12764;

    // 0x142c24398: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v12908;

    // 0x142c2439f: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c243a5: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c243b7: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12964;

    // 0x142c243e8: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24406: cmp r9b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24414: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2441a: cmp r12b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24435: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v13178;

    // 0x142c24463: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v13209;

    // 0x142c244b5: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0xe7;
    *(uint8_t*)0x7fff001febbe = 0x6e;
    *(uint8_t*)0x7fff001febbd = 0xa1;
    *(uint8_t*)0x7fff001febbc = 0x62;
    *(uint8_t*)0x7fff001febbb = 0x1a;
    *(uint8_t*)0x7fff001febba = 0x1f;
    *(uint8_t*)0x7fff001febb9 = 0xf6;
    *(uint64_t*)0x7fff001febb8 = v13327;

    // 0x142c244bf: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0xf3;
    *(uint8_t*)0x7fff001febce = 0xa3;
    *(uint8_t*)0x7fff001febcd = 0xdf;
    *(uint8_t*)0x7fff001febcc = 0x9c;
    *(uint8_t*)0x7fff001febcb = 0x85;
    *(uint8_t*)0x7fff001febca = 0xfc;
    *(uint8_t*)0x7fff001febc9 = 0xdf;
    *(uint64_t*)0x7fff001febc8 = v13342;

    // 0x142c244d2: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x286a4ae7;

    // 0x142c244ed: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c244f4: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2452a: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24536: cmp dl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24540: cmp sil, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24555: cmp al, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c245ad: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v13730;

    // 0x142c245d0: mov dword ptr [rbp - 0x1c4], edi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x142c245d6: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c245dc: cmp sil, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c245ee: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x142c24618: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24633: cmp bl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2463d: cmp dil, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24643: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2465f: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x142c246b1: mov dword ptr [rbp - 0x1ac], ebx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x142c246b7: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c246bc: cmp cl, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c246d0: mov dword ptr [rbp - 0x1a8], edi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x142c24700: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24713: cmp dl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2471e: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2472e: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2474a: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x142c2478b: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142c24791: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24799: cmp cl, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c247be: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142c247de: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c247ee: cmp dl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c247f9: cmp bl, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24809: cmp r12b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2482b: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x142c2484d: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v14810;

    // 0x142c2489f: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = 0xc;
    *(uint8_t*)0x7fff001febd6 = 0x65;
    *(uint8_t*)0x7fff001febd5 = 0xbd;
    *(uint8_t*)0x7fff001febd4 = 0xac;
    *(uint8_t*)0x7fff001febd3 = 0x2c;
    *(uint8_t*)0x7fff001febd2 = 0x6e;
    *(uint8_t*)0x7fff001febd1 = 0x6d;
    *(uint64_t*)0x7fff001febd0 = v14926;

    // 0x142c248b2: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = 0xa7;
    *(uint8_t*)0x7fff001febee = 0x49;
    *(uint8_t*)0x7fff001febed = 0x78;
    *(uint8_t*)0x7fff001febec = 0x89;
    *(uint8_t*)0x7fff001febeb = 0x19;
    *(uint8_t*)0x7fff001febea = 0x1c;
    *(uint8_t*)0x7fff001febe9 = 0xc6;
    *(uint64_t*)0x7fff001febe8 = v14950;

    // 0x142c248ec: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c248f6: cmp sil, r9b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2492a: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2493b: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24948: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2495d: cmp r8b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c249a2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15342;

    // 0x142c249bb: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x142c249c1: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c249c6: cmp bl, r10b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c249e2: mov dword ptr [rbp - 0x1b4], ebx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x142c24a09: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24a1a: cmp dil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24a28: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24a3f: cmp sil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24a62: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x142c24ab5: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142c24abb: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24ac1: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24ae0: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x142c24b05: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24b1f: cmp r15b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24b2a: cmp r11b, r14b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24b30: cmp dil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24b51: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x142c24b91: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v16149;

    // 0x142c24ba3: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v16171;

    // 0x142c24bb9: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v16208;

    // 0x142c24bce: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v16237;

    // 0x142c24bdf: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x142c24be5: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24bee: cmp dl, r10b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24c0c: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142c24c26: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v16382;

    // 0x142c24c35: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v16409;

    // 0x142c24c4e: cmp r13b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24c59: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24c62: cmp al, r10b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24c75: cmp al, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24c94: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x142c24cd9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16689;

    // 0x142c24ce0: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24ce9: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24d0d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16764;

    // 0x142c24d33: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24d44: cmp r13b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24d52: cmp al, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24d60: cmp al, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24d86: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16978;

    // 0x142c24de0: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v17101;

    // 0x142c24de7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24ded: cmp dl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24e0e: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v17166;

    // 0x142c24e2f: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24e49: cmp r14b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24e54: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24e5a: cmp dil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24e84: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v17376;

    // 0x142c24ec7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17459;

    // 0x142c24ece: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24ed6: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24f08: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17538;

    // 0x142c24f2c: cmp dl, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24f36: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24f3f: cmp bl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24f4d: cmp al, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24f74: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17730;

    // 0x142c24fc9: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17849;

    // 0x142c24fd0: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c24fd6: cmp cl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c24ff8: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v17922;

    // 0x142c25020: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c25031: cmp dil, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2503f: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c25050: cmp r8b, 4
    *(bytes<0>*)<sym> = 0xfe;

    // 0x142c2507b: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v18138;

    // 0x142c25166: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18409;

    // 0x142c2520e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18596;

    // 0x142c252da: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x3d;
    *(uint8_t*)0x7fff001fedfe = 0xc7;
    *(uint8_t*)0x7fff001fedfd = 0x4b;
    *(uint8_t*)0x7fff001fedfc = 0xf6;
    *(uint8_t*)0x7fff001fedfb = 0x3e;
    *(uint8_t*)0x7fff001fedfa = 0xa4;
    *(uint8_t*)0x7fff001fedf9 = 0xd0;
    *(uint64_t*)0x7fff001fedf8 = v18330;

    // 0x142c252e4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc2;
    *(uint8_t*)0x7fff001fee06 = 0x38;
    *(uint8_t*)0x7fff001fee05 = 0xb4;
    *(uint8_t*)0x7fff001fee04 = 0x9;
    *(uint8_t*)0x7fff001fee03 = 0xc1;
    *(uint8_t*)0x7fff001fee02 = 0x5b;
    *(uint8_t*)0x7fff001fee01 = 0x2f;
    *(uint64_t*)0x7fff001fee00 = v18855;

    // 0x142c25302: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c25350: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c25362: mov word ptr [rcx + r14], ax
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x142c2539e: mov qword ptr [r15 + r14], rcx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v19032;

    // 0x142c253f2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2542f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2546c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2549c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19349;

    // 0x142c254dd: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v19420;

    // 0x142c25503: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v19473;

    // 0x142c25517: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19502;

    // 0x142c2551f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v19515;

    // 0x142c255ad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v19688;

    // 0x142c255f7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xe2;
    *(uint8_t*)0x7fff001fed1e = 0x6d;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x2f;
    *(uint8_t*)0x7fff001fed1b = 0xc5;
    *(uint8_t*)0x7fff001fed1a = 0x4d;
    *(uint8_t*)0x7fff001fed19 = 0xae;
    *(uint64_t*)0x7fff001fed18 = v19777;

    // 0x142c2567a: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19924;

    // 0x142c2568f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0xf8;
    *(uint8_t*)0x7fff001fedf6 = 0x39;
    *(uint8_t*)0x7fff001fedf5 = 0x9f;
    *(uint8_t*)0x7fff001fedf4 = 0x6c;
    *(uint8_t*)0x7fff001fedf3 = 0x5c;
    *(uint8_t*)0x7fff001fedf2 = 0x26;
    *(uint8_t*)0x7fff001fedf1 = 0x5b;
    *(uint64_t*)0x7fff001fedf0 = v19964;

    // 0x142c25744: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20193;

    // 0x142c257a7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x44;
    *(uint8_t*)0x7fff001fed86 = 0x69;
    *(uint8_t*)0x7fff001fed85 = 0x30;
    *(uint8_t*)0x7fff001fed84 = 0x1c;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0xc2;
    *(uint64_t*)0x7fff001fed80 = v20328;

    // 0x142c257cb: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20374;

    // 0x142c257f2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd4;
    *(uint8_t*)0x7fff001fed8e = 0x8d;
    *(uint8_t*)0x7fff001fed8d = 0xed;
    *(uint8_t*)0x7fff001fed8c = 0x53;
    *(uint8_t*)0x7fff001fed8b = 0x82;
    *(uint8_t*)0x7fff001fed8a = 0xb8;
    *(uint8_t*)0x7fff001fed89 = 0xa7;
    *(uint64_t*)0x7fff001fed88 = v20434;

    // 0x142c25823: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xf3;
    *(uint8_t*)0x7fff001fee16 = 0xda;
    *(uint8_t*)0x7fff001fee15 = 0x62;
    *(uint8_t*)0x7fff001fee14 = 0x6;
    *(uint8_t*)0x7fff001fee13 = 0x83;
    *(uint8_t*)0x7fff001fee12 = 0xfb;
    *(uint8_t*)0x7fff001fee11 = 0xd4;
    *(uint64_t*)0x7fff001fee10 = v20516;

    // 0x142c25862: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20578;

    // 0x142c25869: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20596;

    // 0x142c25879: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20618;

    // 0x142c2589d: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20505;

    // 0x142c258a7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t260;
    *(uint8_t*)0x7fff001fedd6 = t261;
    *(uint8_t*)0x7fff001fedd5 = t262;
    *(uint8_t*)0x7fff001fedd4 = t263;
    *(uint8_t*)0x7fff001fedd3 = t264;
    *(uint8_t*)0x7fff001fedd2 = t265;
    *(uint8_t*)0x7fff001fedd1 = t266;
    *(uint64_t*)0x7fff001fedd0 = v20692;

    // 0x142c25cd3: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v21989;

    // 0x142c25e4b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22388;

    // 0x142c25e62: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22425;

    // 0x142c25e6c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22444;

    // 0x142c25eef: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t267;
    *(uint8_t*)0x7fff001fecae = t268;
    *(uint8_t*)0x7fff001fecad = t269;
    *(uint8_t*)0x7fff001fecac = t270;
    *(uint8_t*)0x7fff001fecab = t271;
    *(uint8_t*)0x7fff001fecaa = t272;
    *(uint8_t*)0x7fff001feca9 = t273;
    *(uint64_t*)0x7fff001feca8 = v22597;

    // 0x142c25fae: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x142c26088: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0xf;
    *(uint32_t*)0x7fff001fed98 = 0xf;

    // 0x142c260cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c26134: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x4000000;

    // 0x142c2613b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c2619b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t274;
    *(uint8_t*)0x7fff001fedc6 = t275;
    *(uint8_t*)0x7fff001fedc5 = t276;
    *(uint8_t*)0x7fff001fedc4 = t277;
    *(uint8_t*)0x7fff001fedc3 = t278;
    *(uint8_t*)0x7fff001fedc2 = t279;
    *(uint8_t*)0x7fff001fedc1 = t280;
    *(uint64_t*)0x7fff001fedc0 = v23465;
```
