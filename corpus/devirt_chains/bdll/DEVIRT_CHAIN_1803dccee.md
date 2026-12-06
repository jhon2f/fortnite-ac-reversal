# Devirtualized pseudocode — chain bdll_1803dccee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dccee` |
| seed | `0x6bf559422858a947` |
| insns_emulated | `4000` |
| expected_insns | `498` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47ddd56` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 540 |
| raw mem_writes | 7642 |
| stmts after lifting | 8182 |
| constant-only writes before fold | 7690 |
| constant-only writes after fold  | 7690 |
| byte-stores coalesced | 81 |
| stmts killed by DCE | 7182 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47ddd58
```

## CSE common sub-expressions

```
    t1 = (v3339 ^ v3337)
    t2 = (v3341 * v3337)
    t3 = (v3352 >> 0x3c)
    t4 = (v3361 >> 0x20)
    t5 = (v3363 >> (zext<64>(extract<7:0>(v3354)) & 0x3f))
    t6 = (v3370 ^ v3348)
    t7 = (v3386 ^ v3384)
    t8 = (v3388 * v3384)
    t9 = (v3399 >> 0x3c)
   t10 = (v3408 >> 0x20)
   t11 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
   t12 = (v3377 * v3337)
   t13 = (v3417 ^ v3395)
   t14 = (v3428 * v3384)
   t15 = (v3424 ^ v3435)
   t16 = (v3448 ^ v3446)
   t17 = (v3450 * v3446)
   t18 = (v3461 >> 0x3c)
   t19 = (v3470 >> 0x20)
   t20 = (v3472 >> (zext<64>(extract<7:0>(v3463)) & 0x3f))
   t21 = (v3486 ^ v3439)
   t22 = (v3479 ^ v3457)
   t23 = (v3495 * v3446)
   t24 = (v3502 ^ v3435)
   t25 = (v3513 ^ v3506)
   t26 = (v3515 | v3488)
   t27 = concat(extract<63:8>(v3562), ((v3567 == 1) ? 0x1 : 0x0))
   t28 = (v3573 ^ v3571)
   t29 = (v3575 * v3571)
   t30 = (v3586 >> 0x3c)
   t31 = (v3597 >> 0x20)
   t32 = (v3599 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t33 = concat(extract<63:8>(v3562), 0x0)
   t34 = (v3606 ^ v3582)
   t35 = (v3620 * v3571)
   t36 = (v3627 ^ v3435)
   t37 = concat(0x0, ((v3653 == 1) ? 0x1 : 0x0))
   t38 = (v3335 ^ v3659)
   t39 = (v3661 * v3659)
   t40 = (v3672 >> 0x3c)
   t41 = (v3681 >> 0x20)
   t42 = (v3683 >> (zext<64>(extract<7:0>(v3674)) & 0x3f))
   t43 = (v3690 ^ v3668)
   t44 = (v3717 * v3659)
   t45 = (v3724 ^ v3435)
   t46 = (v3764 + v3756)
   t47 = (v3800 ^ v3798)
   t48 = (v3802 * v3798)
   t49 = (v3813 >> 0x3c)
   t50 = (v3822 >> 0x20)
   t51 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t52 = (v3831 ^ v3809)
   t53 = (v3847 ^ v3845)
   t54 = (v3849 * v3845)
   t55 = (v3860 >> 0x3c)
   t56 = (v3869 >> 0x20)
   t57 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t58 = (v3838 * v3798)
   t59 = (v3878 ^ v3856)
   t60 = (v3889 * v3845)
   t61 = (v3885 ^ v3896)
   t62 = (v3909 ^ v3907)
   t63 = (v3911 * v3907)
   t64 = (v3922 >> 0x3c)
   t65 = (v3931 >> 0x20)
   t66 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t67 = (v3947 ^ v3900)
   t68 = (v3940 ^ v3918)
   t69 = (v3956 * v3907)
   t70 = (v3963 ^ v3896)
   t71 = (v3974 ^ v3967)
   t72 = (v3976 | v3949)
   t73 = (v3992 ^ v3990)
   t74 = (v3994 * v3990)
   t75 = (v4005 >> 0x3c)
   t76 = (v4014 >> 0x20)
   t77 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t78 = (v4023 ^ v4001)
   t79 = (v4030 * v3990)
   t80 = (v4037 ^ v3896)
   t81 = (v4048 ^ v4041)
   t82 = (v4050 | v3983)
   t83 = concat(0x0, ((v4097 == 1) ? 0x1 : 0x0))
   t84 = (v4103 ^ v4101)
   t85 = (v4105 * v4101)
   t86 = (v4116 >> 0x3c)
   t87 = (v4125 >> 0x20)
   t88 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t89 = (v4134 ^ v4112)
   t90 = (v4141 * v4101)
   t91 = (v4148 ^ v3896)
   t92 = (v4185 + v4177)
   t93 = (v4322 - v3796)
   t94 = (v4265 - v3796)
   t95 = (v4568 + v3796)
   t96 = (v4152 - v4681)
   t97 = (v4721 + v4713)
   t98 = (v4844 - v4506)
   t99 = (v4862 + v4854)
  t100 = (v5000 + v3728)
  t101 = extract<63:56>(v2059)
  t102 = extract<55:48>(v2059)
  t103 = extract<47:40>(v2059)
  t104 = extract<39:32>(v2059)
  t105 = extract<31:24>(v2059)
  t106 = extract<23:16>(v2059)
  t107 = extract<15:8>(v2059)
  t108 = extract<63:56>(v2050)
  t109 = extract<55:48>(v2050)
  t110 = extract<47:40>(v2050)
  t111 = extract<39:32>(v2050)
  t112 = extract<31:24>(v2050)
  t113 = extract<23:16>(v2050)
  t114 = extract<15:8>(v2050)
  t115 = extract<63:56>(v2056)
  t116 = extract<55:48>(v2056)
  t117 = extract<47:40>(v2056)
  t118 = extract<39:32>(v2056)
  t119 = extract<31:24>(v2056)
  t120 = extract<23:16>(v2056)
  t121 = extract<15:8>(v2056)
  t122 = extract<63:56>(v2048)
  t123 = extract<55:48>(v2048)
  t124 = extract<47:40>(v2048)
  t125 = extract<39:32>(v2048)
  t126 = extract<31:24>(v2048)
  t127 = extract<23:16>(v2048)
  t128 = extract<15:8>(v2048)
  t129 = extract<63:56>(v2049)
  t130 = extract<55:48>(v2049)
  t131 = extract<47:40>(v2049)
  t132 = extract<39:32>(v2049)
  t133 = extract<31:24>(v2049)
  t134 = extract<23:16>(v2049)
  t135 = extract<15:8>(v2049)
  t136 = extract<63:56>(v2055)
  t137 = extract<55:48>(v2055)
  t138 = extract<47:40>(v2055)
  t139 = extract<39:32>(v2055)
  t140 = extract<31:24>(v2055)
  t141 = extract<23:16>(v2055)
  t142 = extract<15:8>(v2055)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2051)
  t151 = extract<55:48>(v2051)
  t152 = extract<47:40>(v2051)
  t153 = extract<39:32>(v2051)
  t154 = extract<31:24>(v2051)
  t155 = extract<23:16>(v2051)
  t156 = extract<15:8>(v2051)
  t157 = extract<63:56>(v2247)
  t158 = extract<55:48>(v2247)
  t159 = extract<47:40>(v2247)
  t160 = extract<39:32>(v2247)
  t161 = extract<31:24>(v2247)
  t162 = extract<23:16>(v2247)
  t163 = extract<15:8>(v2247)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2057)
  t179 = extract<55:48>(v2057)
  t180 = extract<47:40>(v2057)
  t181 = extract<39:32>(v2057)
  t182 = extract<31:24>(v2057)
  t183 = extract<23:16>(v2057)
  t184 = extract<15:8>(v2057)
  t185 = (v3631 - v3638)
  t186 = extract<63:56>(v3728)
  t187 = extract<55:48>(v3728)
  t188 = extract<47:40>(v3728)
  t189 = extract<39:32>(v3728)
  t190 = extract<31:24>(v3728)
  t191 = extract<23:16>(v3728)
  t192 = extract<15:8>(v3728)
  t193 = extract<63:56>(v4269)
  t194 = extract<55:48>(v4269)
  t195 = extract<47:40>(v4269)
  t196 = extract<39:32>(v4269)
  t197 = extract<31:24>(v4269)
  t198 = extract<23:16>(v4269)
  t199 = extract<15:8>(v4269)
  t200 = extract<63:56>(v4572)
  t201 = extract<55:48>(v4572)
  t202 = extract<47:40>(v4572)
  t203 = extract<39:32>(v4572)
  t204 = extract<31:24>(v4572)
  t205 = extract<23:16>(v4572)
  t206 = extract<15:8>(v4572)
  t207 = extract<63:56>(v5008)
  t208 = extract<55:48>(v5008)
  t209 = extract<47:40>(v5008)
  t210 = extract<39:32>(v5008)
  t211 = extract<31:24>(v5008)
  t212 = extract<23:16>(v5008)
  t213 = extract<15:8>(v5008)
  t214 = extract<63:56>(v5147)
  t215 = extract<55:48>(v5147)
  t216 = extract<47:40>(v5147)
  t217 = extract<39:32>(v5147)
  t218 = extract<31:24>(v5147)
  t219 = extract<23:16>(v5147)
  t220 = extract<15:8>(v5147)
  t221 = extract<63:56>(v5151)
  t222 = extract<55:48>(v5151)
  t223 = extract<47:40>(v5151)
  t224 = extract<39:32>(v5151)
  t225 = extract<31:24>(v5151)
  t226 = extract<23:16>(v5151)
  t227 = extract<15:8>(v5151)
  t228 = extract<63:56>(v5167)
  t229 = extract<55:48>(v5167)
  t230 = extract<47:40>(v5167)
  t231 = extract<39:32>(v5167)
  t232 = extract<31:24>(v5167)
  t233 = extract<23:16>(v5167)
  t234 = extract<15:8>(v5167)
  t235 = extract<63:56>(v5125)
  t236 = extract<55:48>(v5125)
  t237 = extract<47:40>(v5125)
  t238 = extract<39:32>(v5125)
  t239 = extract<31:24>(v5125)
  t240 = extract<23:16>(v5125)
  t241 = extract<15:8>(v5125)
  t242 = extract<63:56>(v5159)
  t243 = extract<55:48>(v5159)
  t244 = extract<47:40>(v5159)
  t245 = extract<39:32>(v5159)
  t246 = extract<31:24>(v5159)
  t247 = extract<23:16>(v5159)
  t248 = extract<15:8>(v5159)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f9cde0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a52718: mov rbp, rsp
    rbp = v2770;

    // 0x180a52722: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180a5272e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180a5276b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180a52798: add r8, rsi
    r8 = v2910;

    // 0x180a527bf: mov rdi, rdx
    rdi = v2865;

    // 0x180a527c2: xor rdi, rsi
    rdi = v2963;

    // 0x180a527c9: mov rcx, rdi
    rcx = v2974;

    // 0x180a527d0: mov r8, rdi
    r8 = v2974;

    // 0x180a527e1: mov r10, r8
    r10 = v3010;

    // 0x180a527ee: mov r8, rdx
    r8 = v2865;

    // 0x180a527f1: xor r8, rsi
    r8 = v3016;

    // 0x180a527f8: mov rcx, r8
    rcx = v3027;

    // 0x180a527ff: mov rdi, r8
    rdi = v3027;

    // 0x180a52816: mov r14, rdx
    r14 = v2865;

    // 0x180a52819: xor r14, r9
    r14 = v3063;

    // 0x180a52820: mov rcx, r14
    rcx = v3074;

    // 0x180a52827: mov r8, r14
    r8 = v3074;

    // 0x180a52849: mov r9, rdx
    r9 = v2865;

    // 0x180a5284c: xor r9, rsi
    r9 = v3125;

    // 0x180a52853: mov rcx, r9
    rcx = v3136;

    // 0x180a5285a: mov r14, r9
    r14 = v3136;

    // 0x180a528b0: xor rdx, r9
    rdx = v3245;

    // 0x180a528b7: mov rcx, rdx
    rcx = v3254;

    // 0x180a528be: mov r14, rdx
    r14 = v3254;

    // 0x180a528ea: mov r10, rcx
    r10 = v3315;

    // 0x180a528f1: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180a52903: mov r8, rdi
    r8 = v3335;

    // 0x180a52906: xor r8, r9
    r8 = t1;

    // 0x180a52909: imul r8, r9
    r8 = t2;

    // 0x180a5290d: mov rcx, r8
    rcx = v3348;

    // 0x180a52910: shr rcx, 0x3c
    rcx = t3;

    // 0x180a52914: mov rdx, r8
    rdx = v3348;

    // 0x180a52917: shr rdx, 0x20
    rdx = t4;

    // 0x180a5291b: shr rdx, cl
    rdx = t5;

    // 0x180a5291e: xor rdx, r8
    rdx = t6;

    // 0x180a5292b: mov r15, rdi
    r15 = v3335;

    // 0x180a5292e: xor r15, r14
    r15 = t7;

    // 0x180a52931: imul r15, r14
    r15 = t8;

    // 0x180a52935: mov rcx, r15
    rcx = v3395;

    // 0x180a52938: shr rcx, 0x3c
    rcx = t9;

    // 0x180a5293c: mov r8, r15
    r8 = v3395;

    // 0x180a5293f: shr r8, 0x20
    r8 = t10;

    // 0x180a52943: shr r8, cl
    r8 = t11;

    // 0x180a52946: imul rdx, r9
    rdx = t12;

    // 0x180a5294a: xor r8, r15
    r8 = t13;

    // 0x180a5294d: imul r8, r14
    r8 = t14;

    // 0x180a52951: xor rdx, r8
    rdx = t15;

    // 0x180a5295e: mov r14, rdi
    r14 = v3335;

    // 0x180a52961: xor r14, r9
    r14 = t16;

    // 0x180a52964: imul r14, r9
    r14 = t17;

    // 0x180a52968: mov rcx, r14
    rcx = v3457;

    // 0x180a5296b: shr rcx, 0x3c
    rcx = t18;

    // 0x180a5296f: mov r15, r14
    r15 = v3457;

    // 0x180a52972: shr r15, 0x20
    r15 = t19;

    // 0x180a52976: shr r15, cl
    r15 = t20;

    // 0x180a52983: xor rcx, rdx
    rcx = t21;

    // 0x180a52986: xor r15, r14
    r15 = t22;

    // 0x180a52989: imul r15, r9
    r15 = t23;

    // 0x180a5298d: xor r15, r8
    r15 = t24;

    // 0x180a5299a: xor r9, r15
    r9 = t25;

    // 0x180a529b1: sub rdx, rsi
    rdx = v3535;

    // 0x180a529c0: or r9, rcx
    r9 = t26;

    // 0x180a529c3: sete r9b
    r9 = t27;

    // 0x180a529d1: mov r15, rdi
    r15 = v3335;

    // 0x180a529d4: xor r15, r14
    r15 = t28;

    // 0x180a529d7: imul r15, r14
    r15 = t29;

    // 0x180a529db: mov rcx, r15
    rcx = v3582;

    // 0x180a529de: shr rcx, 0x3c
    rcx = t30;

    // 0x180a529e2: mov r10, r12
    r10 = v2673;

    // 0x180a529e5: mov r12, r15
    r12 = v3582;

    // 0x180a529e8: shr r12, 0x20
    r12 = t31;

    // 0x180a529ec: shr r12, cl
    r12 = t32;

    // 0x180a529ef: and r9b, al
    r9 = t33;

    // 0x180a529f2: xor r12, r15
    r12 = t34;

    // 0x180a529f5: imul r12, r14
    r12 = t35;

    // 0x180a529f9: xor r12, r8
    r12 = t36;

    // 0x180a52a0b: sete cl
    rcx = t37;

    // 0x180a52a0e: mov r15, rcx
    r15 = v3655;

    // 0x180a52a1b: xor rdi, rax
    rdi = t38;

    // 0x180a52a1e: imul rdi, rax
    rdi = t39;

    // 0x180a52a22: mov rcx, rdi
    rcx = v3668;

    // 0x180a52a25: shr rcx, 0x3c
    rcx = t40;

    // 0x180a52a29: mov r14, rdi
    r14 = v3668;

    // 0x180a52a2c: shr r14, 0x20
    r14 = t41;

    // 0x180a52a30: shr r14, cl
    r14 = t42;

    // 0x180a52a3e: xor r14, rdi
    r14 = t43;

    // 0x180a52a41: imul r14, rax
    r14 = t44;

    // 0x180a52a45: xor r14, r8
    r14 = t45;

    // 0x180a52a4c: add rdx, rsi
    rdx = v3522;

    // 0x180a52a4f: mov rax, r14
    rax = v3728;

    // 0x180a52a52: sub rax, rdx
    rax = v3754;

    // 0x180a52a5f: add rsi, rax
    rsi = t46;

    // 0x180a52a70: sub rdi, rdx
    rdi = v3778;

    // 0x180a52a73: sub rdi, rsi
    rdi = v3780;

    // 0x180a52a76: mov r13, qword ptr [r10 + 8]
    r13 = v2059;

    // 0x180a52a84: mov r9, r13
    r9 = v3796;

    // 0x180a52a87: xor r9, r8
    r9 = t47;

    // 0x180a52a8a: imul r9, r8
    r9 = t48;

    // 0x180a52a8e: mov rcx, r9
    rcx = v3809;

    // 0x180a52a91: shr rcx, 0x3c
    rcx = t49;

    // 0x180a52a95: mov rax, r9
    rax = v3809;

    // 0x180a52a98: shr rax, 0x20
    rax = t50;

    // 0x180a52a9c: shr rax, cl
    rax = t51;

    // 0x180a52a9f: xor rax, r9
    rax = t52;

    // 0x180a52aac: mov r12, r13
    r12 = v3796;

    // 0x180a52aaf: xor r12, r9
    r12 = t53;

    // 0x180a52ab2: imul r12, r9
    r12 = t54;

    // 0x180a52ab6: mov rcx, r12
    rcx = v3856;

    // 0x180a52ab9: shr rcx, 0x3c
    rcx = t55;

    // 0x180a52abd: mov r14, r12
    r14 = v3856;

    // 0x180a52ac0: shr r14, 0x20
    r14 = t56;

    // 0x180a52ac4: shr r14, cl
    r14 = t57;

    // 0x180a52ac7: imul rax, r8
    rax = t58;

    // 0x180a52acb: xor r14, r12
    r14 = t59;

    // 0x180a52ace: imul r14, r9
    r14 = t60;

    // 0x180a52ad2: xor rax, r14
    rax = t61;

    // 0x180a52adf: mov r9, r13
    r9 = v3796;

    // 0x180a52ae2: xor r9, r8
    r9 = t62;

    // 0x180a52ae5: imul r9, r8
    r9 = t63;

    // 0x180a52ae9: mov rcx, r9
    rcx = v3918;

    // 0x180a52aec: shr rcx, 0x3c
    rcx = t64;

    // 0x180a52af0: mov r12, r9
    r12 = v3918;

    // 0x180a52af3: shr r12, 0x20
    r12 = t65;

    // 0x180a52af7: shr r12, cl
    r12 = t66;

    // 0x180a52b04: xor rcx, rax
    rcx = t67;

    // 0x180a52b07: xor r12, r9
    r12 = t68;

    // 0x180a52b0a: imul r12, r8
    r12 = t69;

    // 0x180a52b0e: xor r12, r14
    r12 = t70;

    // 0x180a52b1b: xor rax, r12
    rax = t71;

    // 0x180a52b1e: or rax, rcx
    rax = t72;

    // 0x180a52b2b: mov r9, r13
    r9 = v3796;

    // 0x180a52b2e: xor r9, r8
    r9 = t73;

    // 0x180a52b31: imul r9, r8
    r9 = t74;

    // 0x180a52b35: mov rcx, r9
    rcx = v4001;

    // 0x180a52b38: shr rcx, 0x3c
    rcx = t75;

    // 0x180a52b3c: mov r12, r9
    r12 = v4001;

    // 0x180a52b3f: shr r12, 0x20
    r12 = t76;

    // 0x180a52b43: shr r12, cl
    r12 = t77;

    // 0x180a52b46: xor r12, r9
    r12 = t78;

    // 0x180a52b49: imul r12, r8
    r12 = t79;

    // 0x180a52b4d: xor r12, r14
    r12 = t80;

    // 0x180a52b5a: xor rcx, r12
    rcx = t81;

    // 0x180a52b76: or rcx, rax
    rcx = t82;

    // 0x180a52b79: sete r9b
    r9 = t83;

    // 0x180a52b87: mov r12, r13
    r12 = v3796;

    // 0x180a52b8a: xor r12, r8
    r12 = t84;

    // 0x180a52b8d: imul r12, r8
    r12 = t85;

    // 0x180a52b91: mov rcx, r12
    rcx = v4112;

    // 0x180a52b94: shr rcx, 0x3c
    rcx = t86;

    // 0x180a52b98: mov rax, r12
    rax = v4112;

    // 0x180a52b9b: shr rax, 0x20
    rax = t87;

    // 0x180a52b9f: shr rax, cl
    rax = t88;

    // 0x180a52ba2: xor rax, r12
    rax = t89;

    // 0x180a52ba5: imul rax, r8
    rax = t90;

    // 0x180a52ba9: xor rax, r14
    rax = t91;

    // 0x180a52bac: mov rcx, rax
    rcx = v4152;

    // 0x180a52baf: sub rcx, rdx
    rcx = v4159;

    // 0x180a52bb2: sub rcx, rsi
    rcx = v4161;

    // 0x180a52bb5: sub rcx, rdi
    rcx = v4169;

    // 0x180a52bc2: add r8, rcx
    r8 = t92;

    // 0x180a52bc5: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x180a52bcc: add rdx, rcx
    rdx = v4195;

    // 0x180a52bcf: add rdx, rsi
    rdx = v4208;

    // 0x180a52bd2: add rdx, rdi
    rdx = v4216;

    // 0x180a52bec: add rdi, r8
    rdi = v4234;

    // 0x180a52bef: mov rsi, r10
    rsi = v3595;

    // 0x180a52bf2: mov r11, qword ptr [r10 + 0x38]
    r11 = v2050;

    // 0x180a52bf6: mov r8, qword ptr [r10 + 0x78]
    r8 = v2048;

    // 0x180a52bfa: mov rcx, qword ptr [r10 + 0x80]
    rcx = v2049;

    // 0x180a52c10: mov r12, qword ptr [r10 + 0x50]
    r12 = v2234;

    // 0x180a52c1e: mov rdx, qword ptr [rbp - 8]
    rdx = v2918;

    // 0x180a52c34: sub rcx, r13
    rcx = t93;

    // 0x180a52c4f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2833;

    // 0x180a52c5c: imul rcx, rdx
    rcx = v4324;

    // 0x180a52c82: mov rcx, rbx
    rcx = v2805;

    // 0x180a52c85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x180a52c90: mov r14, qword ptr [rbp - 0x10]
    r14 = v2869;

    // 0x180a52ca4: imul r12, rdx
    r12 = v4447;

    // 0x180a52cd9: sub r11, r13
    r11 = t94;

    // 0x180a52ce6: or r12, r9
    r12 = v4244;

    // 0x180a52ce9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4068;

    // 0x180a52ced: mov rcx, r15
    rcx = v4362;

    // 0x180a52cf0: or rcx, rbx
    rcx = v4543;

    // 0x180a52cf3: mov r15, qword ptr [rbp - 0x68]
    r15 = v3699;

    // 0x180a52cf7: or rcx, r15
    rcx = v4545;

    // 0x180a52cfa: or rcx, r12
    rcx = v4554;

    // 0x180a52cfd: imul rcx, r11
    rcx = v4515;

    // 0x180a52d01: add rcx, r13
    rcx = t95;

    // 0x180a52d0f: sub rdx, r10
    rdx = v4602;

    // 0x180a52d12: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3545;

    // 0x180a52d1a: sub r8, r10
    r8 = v4267;

    // 0x180a52d1d: add r10, rdx
    r10 = v4614;

    // 0x180a52d20: sub r8, rdx
    r8 = v4618;

    // 0x180a52d23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3201;

    // 0x180a52d27: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4195;

    // 0x180a52d43: mov r13, r15
    r13 = v4552;

    // 0x180a52d46: add rcx, rsi
    rcx = v4642;

    // 0x180a52d56: sub rax, rcx
    rax = t96;

    // 0x180a52d59: mov rcx, rbx
    rcx = v4541;

    // 0x180a52d60: sub rax, r11
    rax = v4699;

    // 0x180a52d6d: add rbx, rax
    rbx = t97;

    // 0x180a52d74: mov r15, r9
    r15 = v4244;

    // 0x180a52d77: or r15, rcx
    r15 = v4707;

    // 0x180a52d93: add rcx, rdx
    rcx = v4750;

    // 0x180a52d96: mov rax, rdi
    rax = v4612;

    // 0x180a52d9d: sub rdx, rcx
    rdx = v4746;

    // 0x180a52daa: add rdi, rdx
    rdi = v4774;

    // 0x180a52db1: or r13, r15
    r13 = v4737;

    // 0x180a52db8: add r8, r10
    r8 = v4626;

    // 0x180a52dbb: mov r9, qword ptr [rbp - 0x40]
    r9 = v4263;

    // 0x180a52dc3: mov r10, qword ptr [rbp - 0x18]
    r10 = v4416;

    // 0x180a52ddb: mov r10, qword ptr [rbp - 0x60]
    r10 = v4269;

    // 0x180a52ddf: sub r10, r14
    r10 = t98;

    // 0x180a52de2: sub r10, r8
    r10 = v4846;

    // 0x180a52def: add rax, r10
    rax = t99;

    // 0x180a52df6: add r8, r14
    r8 = v4506;

    // 0x180a52e06: add r14, rax
    r14 = v4886;

    // 0x180a52e10: mov r8, qword ptr [rbp - 0x58]
    r8 = v4349;

    // 0x180a52e14: or r8, r12
    r8 = v4913;

    // 0x180a52e21: imul rax, r8
    rax = v4922;

    // 0x180a52e32: imul r8, qword ptr [rbp - 0x28]
    r8 = v4282;

    // 0x180a52e3e: add rsi, qword ptr [rbp - 0x10]
    rsi = v4646;

    // 0x180a52e42: add rsi, r11
    rsi = v4953;

    // 0x180a52e52: add rax, rbx
    rax = v4971;

    // 0x180a52e6a: add rax, qword ptr [rbp - 0x78]
    rax = t100;

    // 0x180a52e84: sub rdx, rdi
    rdx = v4766;

    // 0x180a52e91: add rsi, rdx
    rsi = v5041;

    // 0x180a52e98: add rcx, rax
    rcx = v5029;

    // 0x180a52e9b: add rcx, rdi
    rcx = v4784;

    // 0x180a52e9e: add rcx, rsi
    rcx = v5051;

    // 0x180a52eab: add rax, rcx
    rax = v5079;

    // 0x180a52eb2: mov r12, r9
    r12 = v4807;

    // 0x180a52ebc: pop rbp
    rbp = v2057;

    // 0x1803b2415: mov rsp, r12
    rsp = v5097;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4572;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4799;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4894;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v4938;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v5141;

    // 0x180185aa0: mov rbx, rcx
    rbx = v5139;

    // 0x180185aad: mov rdx, rcx
    rdx = v5139;

    // 0x180185ab4: mov r15, rdx
    r15 = v5291;

    // 0x180185abb: mov rcx, rdx
    rcx = v5291;

    // 0x180185ac5: xor r15, rdx
    r15 = v5313;

    // 0x180185acc: xor r15, rbx
    r15 = v5327;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v5416;

    // 0x180185b5a: xor r8, rax
    r8 = v5418;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v5438;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t101;
    *(uint8_t*)0x7fff001fee4e = t102;
    *(uint8_t*)0x7fff001fee4d = t103;
    *(uint8_t*)0x7fff001fee4c = t104;
    *(uint8_t*)0x7fff001fee4b = t105;
    *(uint8_t*)0x7fff001fee4a = t106;
    *(uint8_t*)0x7fff001fee49 = t107;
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
    *(uint8_t*)0x7fff001fee7f = t108;
    *(uint8_t*)0x7fff001fee7e = t109;
    *(uint8_t*)0x7fff001fee7d = t110;
    *(uint8_t*)0x7fff001fee7c = t111;
    *(uint8_t*)0x7fff001fee7b = t112;
    *(uint8_t*)0x7fff001fee7a = t113;
    *(uint8_t*)0x7fff001fee79 = t114;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t115;
    *(uint8_t*)0x7fff001fee26 = t116;
    *(uint8_t*)0x7fff001fee25 = t117;
    *(uint8_t*)0x7fff001fee24 = t118;
    *(uint8_t*)0x7fff001fee23 = t119;
    *(uint8_t*)0x7fff001fee22 = t120;
    *(uint8_t*)0x7fff001fee21 = t121;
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
    *(uint8_t*)0x7fff001feebf = t122;
    *(uint8_t*)0x7fff001feebe = t123;
    *(uint8_t*)0x7fff001feebd = t124;
    *(uint8_t*)0x7fff001feebc = t125;
    *(uint8_t*)0x7fff001feebb = t126;
    *(uint8_t*)0x7fff001feeba = t127;
    *(uint8_t*)0x7fff001feeb9 = t128;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t129;
    *(uint8_t*)0x7fff001feec6 = t130;
    *(uint8_t*)0x7fff001feec5 = t131;
    *(uint8_t*)0x7fff001feec4 = t132;
    *(uint8_t*)0x7fff001feec3 = t133;
    *(uint8_t*)0x7fff001feec2 = t134;
    *(uint8_t*)0x7fff001feec1 = t135;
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
    *(uint8_t*)0x7fff001feee7 = t136;
    *(uint8_t*)0x7fff001feee6 = t137;
    *(uint8_t*)0x7fff001feee5 = t138;
    *(uint8_t*)0x7fff001feee4 = t139;
    *(uint8_t*)0x7fff001feee3 = t140;
    *(uint8_t*)0x7fff001feee2 = t141;
    *(uint8_t*)0x7fff001feee1 = t142;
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
    *(uint8_t*)0x7fff001feeff = t143;
    *(uint8_t*)0x7fff001feefe = t144;
    *(uint8_t*)0x7fff001feefd = t145;
    *(uint8_t*)0x7fff001feefc = t146;
    *(uint8_t*)0x7fff001feefb = t147;
    *(uint8_t*)0x7fff001feefa = t148;
    *(uint8_t*)0x7fff001feef9 = t149;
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
    *(uint8_t*)0x7fff001fef0f = t150;
    *(uint8_t*)0x7fff001fef0e = t151;
    *(uint8_t*)0x7fff001fef0d = t152;
    *(uint8_t*)0x7fff001fef0c = t153;
    *(uint8_t*)0x7fff001fef0b = t154;
    *(uint8_t*)0x7fff001fef0a = t155;
    *(uint8_t*)0x7fff001fef09 = t156;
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
    *(uint8_t*)0x7fff001fef37 = t157;
    *(uint8_t*)0x7fff001fef36 = t158;
    *(uint8_t*)0x7fff001fef35 = t159;
    *(uint8_t*)0x7fff001fef34 = t160;
    *(uint8_t*)0x7fff001fef33 = t161;
    *(uint8_t*)0x7fff001fef32 = t162;
    *(uint8_t*)0x7fff001fef31 = t163;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t164;
    *(uint8_t*)0x7fff001fef66 = t165;
    *(uint8_t*)0x7fff001fef65 = t166;
    *(uint8_t*)0x7fff001fef64 = t167;
    *(uint8_t*)0x7fff001fef63 = t168;
    *(uint8_t*)0x7fff001fef62 = t169;
    *(uint8_t*)0x7fff001fef61 = t170;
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
    *(uint8_t*)0x7fff001fef7f = t171;
    *(uint8_t*)0x7fff001fef7e = t172;
    *(uint8_t*)0x7fff001fef7d = t173;
    *(uint8_t*)0x7fff001fef7c = t174;
    *(uint8_t*)0x7fff001fef7b = t175;
    *(uint8_t*)0x7fff001fef7a = t176;
    *(uint8_t*)0x7fff001fef79 = t177;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t178;
    *(uint8_t*)0x7fff001fefbe = t179;
    *(uint8_t*)0x7fff001fefbd = t180;
    *(uint8_t*)0x7fff001fefbc = t181;
    *(uint8_t*)0x7fff001fefbb = t182;
    *(uint8_t*)0x7fff001fefba = t183;
    *(uint8_t*)0x7fff001fefb9 = t184;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dcd05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f9cdf1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f9ce02: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a52717: push rbp
    *(uint8_t*)0x7fff001fee37 = t178;
    *(uint8_t*)0x7fff001fee36 = t179;
    *(uint8_t*)0x7fff001fee35 = t180;
    *(uint8_t*)0x7fff001fee34 = t181;
    *(uint8_t*)0x7fff001fee33 = t182;
    *(uint8_t*)0x7fff001fee32 = t183;
    *(uint8_t*)0x7fff001fee31 = t184;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a5272a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180a5274f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdddbbcf8a2a97ecd;

    // 0x180a52755: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x180a52765: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdddbbcf8a2a97ece;

    // 0x180a5277d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x180a5279b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2918;

    // 0x180a527ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x78ad24d219533e7c;

    // 0x180a527b2: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180a5288b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x94;
    *(uint8_t*)0x7fff001fedb6 = 0x6e;
    *(uint8_t*)0x7fff001fedb5 = 0xd9;
    *(uint8_t*)0x7fff001fedb4 = 0x69;
    *(uint8_t*)0x7fff001fedb3 = 0xc1;
    *(uint8_t*)0x7fff001fedb2 = 0xde;
    *(uint8_t*)0x7fff001fedb1 = 0x45;
    *(uint64_t*)0x7fff001fedb0 = v3201;

    // 0x180a528dc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3d8e7279ee94b50;

    // 0x180a528ed: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3315;

    // 0x180a529b8: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3545;

    // 0x180a52a08: cmp r12, rax
    *(bytes<0>*)<sym> = t185;

    // 0x180a52a3a: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3699;

    // 0x180a52a48: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t186;
    *(uint8_t*)0x7fff001fedbe = t187;
    *(uint8_t*)0x7fff001fedbd = t188;
    *(uint8_t*)0x7fff001fedbc = t189;
    *(uint8_t*)0x7fff001fedbb = t190;
    *(uint8_t*)0x7fff001fedba = t191;
    *(uint8_t*)0x7fff001fedb9 = t192;
    *(uint64_t*)0x7fff001fedb8 = v3728;

    // 0x180a52b6b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4068;

    // 0x180a52bc8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xb8;
    *(uint8_t*)0x7fff001fee04 = 0x3d;
    *(uint8_t*)0x7fff001fee03 = 0x41;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0x9c;
    *(uint64_t*)0x7fff001fee00 = v4195;

    // 0x180a52c01: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t193;
    *(uint8_t*)0x7fff001fedd6 = t194;
    *(uint8_t*)0x7fff001fedd5 = t195;
    *(uint8_t*)0x7fff001fedd4 = t196;
    *(uint8_t*)0x7fff001fedd3 = t197;
    *(uint8_t*)0x7fff001fedd2 = t198;
    *(uint8_t*)0x7fff001fedd1 = t199;
    *(uint64_t*)0x7fff001fedd0 = v4269;

    // 0x180a52c0c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v4282;

    // 0x180a52c29: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0xc8;
    *(uint8_t*)0x7fff001fee2e = 0x1d;
    *(uint8_t*)0x7fff001fee2d = 0xfa;
    *(uint8_t*)0x7fff001fee2c = 0x4e;
    *(uint8_t*)0x7fff001fee2b = 0xf1;
    *(uint8_t*)0x7fff001fee2a = 0xeb;
    *(uint8_t*)0x7fff001fee29 = 0x46;
    *(uint64_t*)0x7fff001fee28 = v4303;

    // 0x180a52c44: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x78ad24d219533e7b;

    // 0x180a52c4b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4349;

    // 0x180a52c8c: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xe6;
    *(uint8_t*)0x7fff001fee1e = 0x34;
    *(uint8_t*)0x7fff001fee1d = 0x5;
    *(uint8_t*)0x7fff001fee1c = 0x76;
    *(uint8_t*)0x7fff001fee1b = 0x35;
    *(uint8_t*)0x7fff001fee1a = 0x34;
    *(uint8_t*)0x7fff001fee19 = 0x4a;
    *(uint64_t*)0x7fff001fee18 = v4416;

    // 0x180a52cc3: mov dword ptr [rbx + r12], edx
    *(uint8_t*)0x7fff001fedab = 0xd5;
    *(uint8_t*)0x7fff001fedaa = 0x9c;
    *(uint8_t*)0x7fff001feda9 = 0xb;
    *(uint8_t*)0x7fff001feda8 = 0x3e;
    *(uint32_t*)0x7fff001feda8 = 0xd59c0b3e;

    // 0x180a52cc7: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0x1d;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x4d;
    *(uint8_t*)0x7fff001fee43 = 0x71;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0x8f;
    *(uint64_t*)0x7fff001fee40 = v4255;

    // 0x180a52d04: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v4263;

    // 0x180a52d08: mov qword ptr [rsi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t200;
    *(uint8_t*)0x7fff001fee7e = t201;
    *(uint8_t*)0x7fff001fee7d = t202;
    *(uint8_t*)0x7fff001fee7c = t203;
    *(uint8_t*)0x7fff001fee7b = t204;
    *(uint8_t*)0x7fff001fee7a = t205;
    *(uint8_t*)0x7fff001fee79 = t206;
    *(uint64_t*)0x7fff001fee78 = v4572;

    // 0x180a52d2e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa4;
    *(uint8_t*)0x7fff001fee26 = 0xe2;
    *(uint8_t*)0x7fff001fee25 = 0x91;
    *(uint8_t*)0x7fff001fee24 = 0xa7;
    *(uint8_t*)0x7fff001fee23 = 0x3;
    *(uint8_t*)0x7fff001fee22 = 0xa5;
    *(uint8_t*)0x7fff001fee21 = 0xe1;
    *(uint64_t*)0x7fff001fee20 = v4646;

    // 0x180a52dbf: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v4799;

    // 0x180a52e09: mov qword ptr [r9 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v4894;

    // 0x180a52e37: mov qword ptr [r9 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v4938;

    // 0x180a52e55: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4979;

    // 0x180a52e6e: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t207;
    *(uint8_t*)0x7fff001fefe6 = t208;
    *(uint8_t*)0x7fff001fefe5 = t209;
    *(uint8_t*)0x7fff001fefe4 = t210;
    *(uint8_t*)0x7fff001fefe3 = t211;
    *(uint8_t*)0x7fff001fefe2 = t212;
    *(uint8_t*)0x7fff001fefe1 = t213;
    *(uint64_t*)0x7fff001fefe0 = v5008;

    // 0x1803b2418: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1803b241d;

    // 0x1803b2425: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1803b242a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t214;
    *(uint8_t*)0x7fff001feff6 = t215;
    *(uint8_t*)0x7fff001feff5 = t216;
    *(uint8_t*)0x7fff001feff4 = t217;
    *(uint8_t*)0x7fff001feff3 = t218;
    *(uint8_t*)0x7fff001feff2 = t219;
    *(uint8_t*)0x7fff001feff1 = t220;
    *(uint64_t*)0x7fff001feff0 = v5147;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t221;
    *(uint8_t*)0x7fff001fefee = t222;
    *(uint8_t*)0x7fff001fefed = t223;
    *(uint8_t*)0x7fff001fefec = t224;
    *(uint8_t*)0x7fff001fefeb = t225;
    *(uint8_t*)0x7fff001fefea = t226;
    *(uint8_t*)0x7fff001fefe9 = t227;
    *(uint64_t*)0x7fff001fefe8 = v5151;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v5161;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t228;
    *(uint8_t*)0x7fff001fefde = t229;
    *(uint8_t*)0x7fff001fefdd = t230;
    *(uint8_t*)0x7fff001fefdc = t231;
    *(uint8_t*)0x7fff001fefdb = t232;
    *(uint8_t*)0x7fff001fefda = t233;
    *(uint8_t*)0x7fff001fefd9 = t234;
    *(uint64_t*)0x7fff001fefd8 = v5167;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t235;
    *(uint8_t*)0x7fff001fefd6 = t236;
    *(uint8_t*)0x7fff001fefd5 = t237;
    *(uint8_t*)0x7fff001fefd4 = t238;
    *(uint8_t*)0x7fff001fefd3 = t239;
    *(uint8_t*)0x7fff001fefd2 = t240;
    *(uint8_t*)0x7fff001fefd1 = t241;
    *(uint64_t*)0x7fff001fefd0 = v5125;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t242;
    *(uint8_t*)0x7fff001fefce = t243;
    *(uint8_t*)0x7fff001fefcd = t244;
    *(uint8_t*)0x7fff001fefcc = t245;
    *(uint8_t*)0x7fff001fefcb = t246;
    *(uint8_t*)0x7fff001fefca = t247;
    *(uint8_t*)0x7fff001fefc9 = t248;
    *(uint64_t*)0x7fff001fefc8 = v5159;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47ddd56: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
