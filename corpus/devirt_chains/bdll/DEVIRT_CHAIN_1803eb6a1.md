# Devirtualized pseudocode — chain bdll_1803eb6a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb6a1` |
| seed | `0x8b9d1059e4f7b3b5` |
| insns_emulated | `4000` |
| expected_insns | `557` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 551 |
| raw mem_writes | 7567 |
| stmts after lifting | 8118 |
| constant-only writes before fold | 7669 |
| constant-only writes after fold  | 7669 |
| byte-stores coalesced | 74 |
| stmts killed by DCE | 7158 |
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
   rsp = 0x7fff001feff8
   rip = 0x1a6c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2792)
    t2 = (v2795 - v2848)
    t3 = (v2860 + v2850)
    t4 = (v2875 + v2867)
    t5 = (v2923 + v2850)
    t6 = (v2930 - v2885)
    t7 = (v2948 ^ v2946)
    t8 = (v2950 * v2946)
    t9 = (v2961 >> 0x3c)
   t10 = (v2970 >> 0x20)
   t11 = (v2972 >> (zext<64>(extract<7:0>(v2963)) & 0x3f))
   t12 = (v2986 + v2938)
   t13 = (v2979 ^ v2957)
   t14 = (v2996 * v2946)
   t15 = (v3009 ^ v3007)
   t16 = (v3011 * v3007)
   t17 = (v3022 >> 0x3c)
   t18 = (v3031 >> 0x20)
   t19 = (v3033 >> (zext<64>(extract<7:0>(v3024)) & 0x3f))
   t20 = (v3040 ^ v3018)
   t21 = (v3047 * v3007)
   t22 = (v3003 ^ v3054)
   t23 = (v3067 ^ v3065)
   t24 = (v3069 * v3065)
   t25 = (v3080 >> 0x3c)
   t26 = (v3089 >> 0x20)
   t27 = (v3091 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t28 = (v3105 ^ v3058)
   t29 = (v3098 ^ v3076)
   t30 = (v3114 * v3065)
   t31 = (v3125 ^ v3054)
   t32 = (v3136 ^ v3129)
   t33 = (v3138 | v3107)
   t34 = (v2793 ^ v3152)
   t35 = (v3154 * v3152)
   t36 = (v3165 >> 0x3c)
   t37 = (v3174 >> 0x20)
   t38 = (v3176 >> (zext<64>(extract<7:0>(v3167)) & 0x3f))
   t39 = (v3183 ^ v3161)
   t40 = (v3190 * v3152)
   t41 = (v3227 ^ v3054)
   t42 = (v3255 ^ v3248)
   t43 = (v3257 | v3145)
   t44 = (v2885 + v2848)
   t45 = concat(0x0, ((v3276 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3311)
   t47 = zext<?>(v3320)
   t48 = zext<?>(v3329)
   t49 = (v3347 * v3345)
   t50 = (v3349 + v2057)
   t51 = (v4785 - v4783)
   t52 = (v4795 + v4787)
   t53 = (v4807 + v4862)
   t54 = -(v4883)
   t55 = concat(extract<63:8>(v4866), 0x1)
   t56 = (v4955 + v4883)
   t57 = (v4995 - v4987)
   t58 = (v5005 + v4997)
   t59 = (v5021 + v5015)
   t60 = (v5083 * v5085)
   t61 = (v5168 + v5108)
   t62 = extract<63:56>(v2059)
   t63 = extract<55:48>(v2059)
   t64 = extract<47:40>(v2059)
   t65 = extract<39:32>(v2059)
   t66 = extract<31:24>(v2059)
   t67 = extract<23:16>(v2059)
   t68 = extract<15:8>(v2059)
   t69 = extract<63:56>(v2050)
   t70 = extract<55:48>(v2050)
   t71 = extract<47:40>(v2050)
   t72 = extract<39:32>(v2050)
   t73 = extract<31:24>(v2050)
   t74 = extract<23:16>(v2050)
   t75 = extract<15:8>(v2050)
   t76 = extract<63:56>(v2056)
   t77 = extract<55:48>(v2056)
   t78 = extract<47:40>(v2056)
   t79 = extract<39:32>(v2056)
   t80 = extract<31:24>(v2056)
   t81 = extract<23:16>(v2056)
   t82 = extract<15:8>(v2056)
   t83 = extract<63:56>(v2048)
   t84 = extract<55:48>(v2048)
   t85 = extract<47:40>(v2048)
   t86 = extract<39:32>(v2048)
   t87 = extract<31:24>(v2048)
   t88 = extract<23:16>(v2048)
   t89 = extract<15:8>(v2048)
   t90 = extract<63:56>(v2049)
   t91 = extract<55:48>(v2049)
   t92 = extract<47:40>(v2049)
   t93 = extract<39:32>(v2049)
   t94 = extract<31:24>(v2049)
   t95 = extract<23:16>(v2049)
   t96 = extract<15:8>(v2049)
   t97 = extract<63:56>(v2055)
   t98 = extract<55:48>(v2055)
   t99 = extract<47:40>(v2055)
  t100 = extract<39:32>(v2055)
  t101 = extract<31:24>(v2055)
  t102 = extract<23:16>(v2055)
  t103 = extract<15:8>(v2055)
  t104 = extract<63:56>(v2054)
  t105 = extract<55:48>(v2054)
  t106 = extract<47:40>(v2054)
  t107 = extract<39:32>(v2054)
  t108 = extract<31:24>(v2054)
  t109 = extract<23:16>(v2054)
  t110 = extract<15:8>(v2054)
  t111 = extract<63:56>(v2051)
  t112 = extract<55:48>(v2051)
  t113 = extract<47:40>(v2051)
  t114 = extract<39:32>(v2051)
  t115 = extract<31:24>(v2051)
  t116 = extract<23:16>(v2051)
  t117 = extract<15:8>(v2051)
  t118 = extract<63:56>(v2247)
  t119 = extract<55:48>(v2247)
  t120 = extract<47:40>(v2247)
  t121 = extract<39:32>(v2247)
  t122 = extract<31:24>(v2247)
  t123 = extract<23:16>(v2247)
  t124 = extract<15:8>(v2247)
  t125 = extract<63:56>(v2058)
  t126 = extract<55:48>(v2058)
  t127 = extract<47:40>(v2058)
  t128 = extract<39:32>(v2058)
  t129 = extract<31:24>(v2058)
  t130 = extract<23:16>(v2058)
  t131 = extract<15:8>(v2058)
  t132 = extract<63:56>(v2053)
  t133 = extract<55:48>(v2053)
  t134 = extract<47:40>(v2053)
  t135 = extract<39:32>(v2053)
  t136 = extract<31:24>(v2053)
  t137 = extract<23:16>(v2053)
  t138 = extract<15:8>(v2053)
  t139 = extract<63:56>(v2057)
  t140 = extract<55:48>(v2057)
  t141 = extract<47:40>(v2057)
  t142 = extract<39:32>(v2057)
  t143 = extract<31:24>(v2057)
  t144 = extract<23:16>(v2057)
  t145 = extract<15:8>(v2057)
  t146 = zext<?>(v2471)
  t147 = (extract<31:0>(v3293) + 0x8b573400)
  t148 = (v3311 + 0x55164a00)
  t149 = (v3320 * 0xa61f628b)
  t150 = extract<63:56>(v3330)
  t151 = extract<55:48>(v3330)
  t152 = extract<47:40>(v3330)
  t153 = extract<39:32>(v3330)
  t154 = extract<31:24>(v3329)
  t155 = extract<23:16>(v3329)
  t156 = extract<15:8>(v3329)
  t157 = extract<63:56>(v3364)
  t158 = extract<55:48>(v3364)
  t159 = extract<47:40>(v3364)
  t160 = extract<39:32>(v3364)
  t161 = extract<31:24>(v3364)
  t162 = extract<23:16>(v3364)
  t163 = extract<15:8>(v3364)
  t164 = extract<63:56>(v3383)
  t165 = extract<55:48>(v3383)
  t166 = extract<47:40>(v3383)
  t167 = extract<39:32>(v3383)
  t168 = extract<31:24>(v3383)
  t169 = extract<23:16>(v3383)
  t170 = extract<15:8>(v3383)
  t171 = extract<63:56>(v3409)
  t172 = extract<55:48>(v3409)
  t173 = extract<47:40>(v3409)
  t174 = extract<39:32>(v3409)
  t175 = extract<31:24>(v3409)
  t176 = extract<23:16>(v3409)
  t177 = extract<15:8>(v3409)
  t178 = extract<63:56>(v3422)
  t179 = extract<55:48>(v3422)
  t180 = extract<47:40>(v3422)
  t181 = extract<39:32>(v3422)
  t182 = extract<31:24>(v3422)
  t183 = extract<23:16>(v3422)
  t184 = extract<15:8>(v3422)
  t185 = extract<63:56>(v4866)
  t186 = extract<55:48>(v4866)
  t187 = extract<47:40>(v4866)
  t188 = extract<39:32>(v4866)
  t189 = extract<31:24>(v4866)
  t190 = extract<23:16>(v4866)
  t191 = extract<15:8>(v4866)
  t192 = extract<63:56>(v4959)
  t193 = extract<55:48>(v4959)
  t194 = extract<47:40>(v4959)
  t195 = extract<39:32>(v4959)
  t196 = extract<31:24>(v4959)
  t197 = extract<23:16>(v4959)
  t198 = extract<15:8>(v4959)
  t199 = extract<63:56>(v5029)
  t200 = extract<55:48>(v5029)
  t201 = extract<47:40>(v5029)
  t202 = extract<39:32>(v5029)
  t203 = extract<31:24>(v5029)
  t204 = extract<23:16>(v5029)
  t205 = extract<15:8>(v5029)
  t206 = extract<63:56>(v5172)
  t207 = extract<55:48>(v5172)
  t208 = extract<47:40>(v5172)
  t209 = extract<39:32>(v5172)
  t210 = extract<31:24>(v5172)
  t211 = extract<23:16>(v5172)
  t212 = extract<15:8>(v5172)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d12f41: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bd3733: mov rbp, rsp
    rbp = v2770;

    // 0x180bd373d: movzx eax, byte ptr [r12 + 0xf0]
    rax = t1;

    // 0x180bd3746: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180bd374e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180bd378b: sub rcx, r15
    rcx = t2;

    // 0x180bd379b: add rsi, rcx
    rsi = t3;

    // 0x180bd37a8: add rdx, rsi
    rdx = t4;

    // 0x180bd37ab: imul rdx, r8
    rdx = v2877;

    // 0x180bd37c2: mov r13, rdi
    r13 = v2906;

    // 0x180bd37d6: add rsi, rcx
    rsi = t5;

    // 0x180bd37d9: sub rsi, rdx
    rsi = t6;

    // 0x180bd37e6: mov r11, rax
    r11 = v2793;

    // 0x180bd37e9: xor r11, r10
    r11 = t7;

    // 0x180bd37ec: imul r11, r10
    r11 = t8;

    // 0x180bd37f0: mov rcx, r11
    rcx = v2957;

    // 0x180bd37f3: shr rcx, 0x3c
    rcx = t9;

    // 0x180bd37f7: mov r9, r11
    r9 = v2957;

    // 0x180bd37fa: shr r9, 0x20
    r9 = t10;

    // 0x180bd37fe: shr r9, cl
    r9 = t11;

    // 0x180bd380b: add rdi, rsi
    rdi = t12;

    // 0x180bd380e: xor r9, r11
    r9 = t13;

    // 0x180bd3811: imul r9, r10
    r9 = t14;

    // 0x180bd381f: mov r11, rax
    r11 = v2793;

    // 0x180bd3822: xor r11, r10
    r11 = t15;

    // 0x180bd3825: imul r11, r10
    r11 = t16;

    // 0x180bd3829: mov rcx, r11
    rcx = v3018;

    // 0x180bd382c: shr rcx, 0x3c
    rcx = t17;

    // 0x180bd3830: mov rsi, r11
    rsi = v3018;

    // 0x180bd3833: shr rsi, 0x20
    rsi = t18;

    // 0x180bd3837: shr rsi, cl
    rsi = t19;

    // 0x180bd383a: xor rsi, r11
    rsi = t20;

    // 0x180bd383d: imul rsi, r10
    rsi = t21;

    // 0x180bd3841: xor r9, rsi
    r9 = t22;

    // 0x180bd384e: mov r11, rax
    r11 = v2793;

    // 0x180bd3851: xor r11, r10
    r11 = t23;

    // 0x180bd3854: imul r11, r10
    r11 = t24;

    // 0x180bd3858: mov rcx, r11
    rcx = v3076;

    // 0x180bd385b: shr rcx, 0x3c
    rcx = t25;

    // 0x180bd385f: mov rbx, r11
    rbx = v3076;

    // 0x180bd3862: shr rbx, 0x20
    rbx = t26;

    // 0x180bd3866: shr rbx, cl
    rbx = t27;

    // 0x180bd3873: xor rcx, r9
    rcx = t28;

    // 0x180bd3876: xor rbx, r11
    rbx = t29;

    // 0x180bd3879: imul rdi, r13
    rdi = v2988;

    // 0x180bd387d: imul rbx, r10
    rbx = t30;

    // 0x180bd3881: xor rbx, rsi
    rbx = t31;

    // 0x180bd388e: xor r9, rbx
    r9 = t32;

    // 0x180bd3891: or r9, rcx
    r9 = t33;

    // 0x180bd389e: xor rax, r10
    rax = t34;

    // 0x180bd38a1: imul rax, r10
    rax = t35;

    // 0x180bd38a5: mov rcx, rax
    rcx = v3161;

    // 0x180bd38a8: shr rcx, 0x3c
    rcx = t36;

    // 0x180bd38ac: mov r11, rax
    r11 = v3161;

    // 0x180bd38af: shr r11, 0x20
    r11 = t37;

    // 0x180bd38b3: shr r11, cl
    r11 = t38;

    // 0x180bd38b6: xor r11, rax
    r11 = t39;

    // 0x180bd38c3: mov r13, r14
    r13 = v2797;

    // 0x180bd38d5: imul r11, r10
    r11 = t40;

    // 0x180bd38e6: xor r11, rsi
    r11 = t41;

    // 0x180bd38f3: xor rcx, r11
    rcx = t42;

    // 0x180bd38f8: or rcx, r9
    rcx = t43;

    // 0x180bd38fb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180bd3903: lea rcx, [rdx + r15]
    rcx = t44;

    // 0x180bd3907: sete sil
    rsi = t45;

    // 0x180bd3917: add esi, edx
    rsi = t46;

    // 0x180bd3919: add esi, 0x55164a00
    rsi = t47;

    // 0x180bd391f: imul esi, eax
    rsi = t48;

    // 0x180bd3933: mov rax, rsi
    rax = v3330;

    // 0x180bd3936: imul rax, rdx
    rax = t49;

    // 0x180bd393e: add rax, qword ptr [r12 + 0x178]
    rax = t50;

    // 0x180bd394d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180bd3956: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180bd395f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180bd3968: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180bd3977: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180bd398d: mov rsi, r11
    rsi = v3435;

    // 0x180bd3990: xor rsi, rax
    rsi = v3439;

    // 0x180bd3997: mov rcx, rsi
    rcx = v3450;

    // 0x180bd399e: mov rdx, rsi
    rdx = v3450;

    // 0x180bd39b2: mov r9, r11
    r9 = v3435;

    // 0x180bd39b5: xor r9, rdi
    r9 = v3479;

    // 0x180bd39bc: mov rcx, r9
    rcx = v3490;

    // 0x180bd39c3: mov r10, r9
    r10 = v3490;

    // 0x180bd39f5: mov rdi, r11
    rdi = v3435;

    // 0x180bd39f8: xor rdi, rsi
    rdi = v3558;

    // 0x180bd39ff: mov rcx, rdi
    rcx = v3569;

    // 0x180bd3a06: mov r9, rdi
    r9 = v3569;

    // 0x180bd3a31: mov r9, r11
    r9 = v3435;

    // 0x180bd3a34: xor r9, rsi
    r9 = v3625;

    // 0x180bd3a3b: mov rcx, r9
    rcx = v3636;

    // 0x180bd3a42: mov r10, r9
    r10 = v3636;

    // 0x180bd3a63: mov rsi, r12
    rsi = v3437;

    // 0x180bd3a69: imul rsi, r8
    rsi = v3694;

    // 0x180bd3a84: mov r9, r11
    r9 = v3435;

    // 0x180bd3a87: xor r9, rdi
    r9 = v3733;

    // 0x180bd3a8e: mov rcx, r9
    rcx = v3744;

    // 0x180bd3a95: mov r10, r9
    r10 = v3744;

    // 0x180bd3aca: mov r9, r11
    r9 = v3435;

    // 0x180bd3acd: mov rdx, r11
    rdx = v3435;

    // 0x180bd3ad0: xor rdx, rdi
    rdx = v3817;

    // 0x180bd3ad7: mov rcx, rdx
    rcx = v3830;

    // 0x180bd3ade: mov rsi, rdx
    rsi = v3830;

    // 0x180bd3af5: xor r11, r10
    r11 = v3866;

    // 0x180bd3afc: mov rcx, r11
    rcx = v3875;

    // 0x180bd3b03: mov rdx, r11
    rdx = v3875;

    // 0x180bd3b25: mov r10, r9
    r10 = v3819;

    // 0x180bd3b28: xor r10, rdi
    r10 = v3926;

    // 0x180bd3b2f: mov rcx, r10
    rcx = v3937;

    // 0x180bd3b36: mov r11, r10
    r11 = v3937;

    // 0x180bd3b4d: mov rbx, rcx
    rbx = v3968;

    // 0x180bd3b8b: sub rsi, rax
    rsi = v4061;

    // 0x180bd3b8e: imul rsi, rcx
    rsi = v4063;

    // 0x180bd3b92: mov rcx, rbx
    rcx = v3975;

    // 0x180bd3ba5: mov r10, r9
    r10 = v3819;

    // 0x180bd3ba8: mov r14, r9
    r14 = v3819;

    // 0x180bd3baf: xor r10, rdi
    r10 = v4086;

    // 0x180bd3bb6: mov rcx, r10
    rcx = v4110;

    // 0x180bd3bbd: mov r11, r10
    r11 = v4110;

    // 0x180bd3bf4: mov r9, rdi
    r9 = v4190;

    // 0x180bd3c05: mov r8, r14
    r8 = v4090;

    // 0x180bd3c08: xor r8, rdi
    r8 = v4210;

    // 0x180bd3c0f: mov rcx, r8
    rcx = v4221;

    // 0x180bd3c16: mov r10, r8
    r10 = v4221;

    // 0x180bd3c2a: add rsi, rax
    rsi = v4071;

    // 0x180bd3c2d: mov rax, r10
    rax = v4261;

    // 0x180bd3c4a: mov r11, r12
    r11 = v3437;

    // 0x180bd3c4d: xor r11, r14
    r11 = v4296;

    // 0x180bd3c54: mov rcx, r11
    rcx = v4307;

    // 0x180bd3c5b: mov rdi, r11
    rdi = v4307;

    // 0x180bd3c6f: mov rax, r12
    rax = v3437;

    // 0x180bd3c72: xor rax, rbx
    rax = v4336;

    // 0x180bd3c79: mov rcx, rax
    rcx = v4347;

    // 0x180bd3c80: mov rdx, rax
    rdx = v4347;

    // 0x180bd3cb2: mov r11, r12
    r11 = v3437;

    // 0x180bd3cb5: xor r11, rdi
    r11 = v4414;

    // 0x180bd3cbc: mov rcx, r11
    rcx = v4425;

    // 0x180bd3cc3: mov rbx, r11
    rbx = v4425;

    // 0x180bd3ce8: mov r9, qword ptr [rbp - 0x40]
    r9 = v2906;

    // 0x180bd3cf2: lea rdi, [rsi + r8]
    rdi = v4268;

    // 0x180bd3d15: imul rdi, r11
    rdi = v4516;

    // 0x180bd3d2c: mov r11, r12
    r11 = v3437;

    // 0x180bd3d2f: xor r11, rax
    r11 = v4557;

    // 0x180bd3d36: mov rcx, r11
    rcx = v4568;

    // 0x180bd3d3d: mov r14, r11
    r14 = v4568;

    // 0x180bd3d6f: mov rax, r12
    rax = v3437;

    // 0x180bd3d72: xor rax, r14
    rax = v4634;

    // 0x180bd3d79: mov rcx, rax
    rcx = v4645;

    // 0x180bd3d80: mov r9, rax
    r9 = v4645;

    // 0x180bd3d9a: mov rax, r9
    rax = v4694;

    // 0x180bd3da0: sub rax, r8
    rax = v4703;

    // 0x180bd3db7: add rsi, r8
    rsi = v4737;

    // 0x180bd3dce: add r13, rdx
    r13 = v4763;

    // 0x180bd3dd1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3208;

    // 0x180bd3dd5: mov rax, qword ptr [rbp - 0x68]
    rax = v3383;

    // 0x180bd3dd9: sub rax, rcx
    rax = t51;

    // 0x180bd3de6: add rdi, rax
    rdi = t52;

    // 0x180bd3df6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2797;

    // 0x180bd3e04: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2816;

    // 0x180bd3e0b: or rsi, r8
    rsi = v4830;

    // 0x180bd3e0e: mov rdx, r11
    rdx = v4676;

    // 0x180bd3e11: or rdx, qword ptr [rbp - 0x10]
    rdx = v4524;

    // 0x180bd3e15: or rsi, qword ptr [rbp - 8]
    rsi = v4190;

    // 0x180bd3e19: or rsi, rdx
    rsi = v4841;

    // 0x180bd3e1c: imul rdi, rsi
    rdi = v4797;

    // 0x180bd3e20: add rax, rdi
    rax = t53;

    // 0x180bd3e23: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4166;

    // 0x180bd3e2b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3409;

    // 0x180bd3e2f: sub r12, rcx
    r12 = t54;

    // 0x180bd3e3d: mov r14, qword ptr [rbp - 0x60]
    r14 = v3702;

    // 0x180bd3e45: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x180bd3e50: setne al
    rax = t55;

    // 0x180bd3e61: imul r12, r8
    r12 = v4885;

    // 0x180bd3e65: add r12, rcx
    r12 = t56;

    // 0x180bd3e7d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3422;

    // 0x180bd3e84: sub rcx, rax
    rcx = t57;

    // 0x180bd3e91: add rbx, rcx
    rbx = t58;

    // 0x180bd3e94: imul rbx, rsi
    rbx = v5007;

    // 0x180bd3ea5: add rsi, rbx
    rsi = t59;

    // 0x180bd3eaf: mov rax, qword ptr [rbp - 0x58]
    rax = v3819;

    // 0x180bd3eb3: sub rdi, rax
    rdi = v4904;

    // 0x180bd3eba: add rdi, rax
    rdi = v5048;

    // 0x180bd3ed2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3330;

    // 0x180bd3ed9: imul rax, rcx
    rax = t60;

    // 0x180bd3ef2: add rbx, rax
    rbx = v5087;

    // 0x180bd3ef5: mov rsi, r15
    rsi = v3810;

    // 0x180bd3f10: add r8, r15
    r8 = v5124;

    // 0x180bd3f13: mov rax, qword ptr [rbp - 0x18]
    rax = v4043;

    // 0x180bd3f17: imul r8, rax
    r8 = v5126;

    // 0x180bd3f1b: mov r12, qword ptr [rbp - 8]
    r12 = v4190;

    // 0x180bd3f1f: or rax, r12
    rax = v5134;

    // 0x180bd3f29: add rcx, qword ptr [rbp - 0x98]
    rcx = v3364;

    // 0x180bd3f30: imul rcx, rax
    rcx = v5160;

    // 0x180bd3f34: add rcx, rbx
    rcx = t61;

    // 0x180bd3f4f: sub r9, rax
    r9 = v4694;

    // 0x180bd3f5f: add rax, qword ptr [rbp - 0x28]
    rax = v3278;

    // 0x180bd3f74: add rdi, rdx
    rdi = v5233;

    // 0x180bd3fa0: sub r15, rax
    r15 = v5264;

    // 0x180bd3fa6: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5300;

    // 0x180bd3fbf: add rsi, qword ptr [rbp - 0x20]
    rsi = v3396;

    // 0x180bd3fc6: add rsi, rax
    rsi = v5342;

    // 0x180bd3fcc: add rsi, rdi
    rsi = v5358;

    // 0x180bd3fdf: mov r12, r14
    r12 = v4906;

    // 0x180bd3fe9: pop rbp
    rbp = v2057;

    // 0x1803ec30c: mov rsp, r12
    rsp = v5392;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4866;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4959;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5029;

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
    r12 = 0x600000000400;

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
    rax = v5062;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5172;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803ec31c: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t62;
    *(uint8_t*)0x7fff001fee4e = t63;
    *(uint8_t*)0x7fff001fee4d = t64;
    *(uint8_t*)0x7fff001fee4c = t65;
    *(uint8_t*)0x7fff001fee4b = t66;
    *(uint8_t*)0x7fff001fee4a = t67;
    *(uint8_t*)0x7fff001fee49 = t68;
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
    *(uint8_t*)0x7fff001fee7f = t69;
    *(uint8_t*)0x7fff001fee7e = t70;
    *(uint8_t*)0x7fff001fee7d = t71;
    *(uint8_t*)0x7fff001fee7c = t72;
    *(uint8_t*)0x7fff001fee7b = t73;
    *(uint8_t*)0x7fff001fee7a = t74;
    *(uint8_t*)0x7fff001fee79 = t75;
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
    *(uint8_t*)0x7fff001fee27 = t76;
    *(uint8_t*)0x7fff001fee26 = t77;
    *(uint8_t*)0x7fff001fee25 = t78;
    *(uint8_t*)0x7fff001fee24 = t79;
    *(uint8_t*)0x7fff001fee23 = t80;
    *(uint8_t*)0x7fff001fee22 = t81;
    *(uint8_t*)0x7fff001fee21 = t82;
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
    *(uint8_t*)0x7fff001feebf = t83;
    *(uint8_t*)0x7fff001feebe = t84;
    *(uint8_t*)0x7fff001feebd = t85;
    *(uint8_t*)0x7fff001feebc = t86;
    *(uint8_t*)0x7fff001feebb = t87;
    *(uint8_t*)0x7fff001feeba = t88;
    *(uint8_t*)0x7fff001feeb9 = t89;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t90;
    *(uint8_t*)0x7fff001feec6 = t91;
    *(uint8_t*)0x7fff001feec5 = t92;
    *(uint8_t*)0x7fff001feec4 = t93;
    *(uint8_t*)0x7fff001feec3 = t94;
    *(uint8_t*)0x7fff001feec2 = t95;
    *(uint8_t*)0x7fff001feec1 = t96;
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
    *(uint8_t*)0x7fff001feee7 = t97;
    *(uint8_t*)0x7fff001feee6 = t98;
    *(uint8_t*)0x7fff001feee5 = t99;
    *(uint8_t*)0x7fff001feee4 = t100;
    *(uint8_t*)0x7fff001feee3 = t101;
    *(uint8_t*)0x7fff001feee2 = t102;
    *(uint8_t*)0x7fff001feee1 = t103;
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
    *(uint8_t*)0x7fff001feeff = t104;
    *(uint8_t*)0x7fff001feefe = t105;
    *(uint8_t*)0x7fff001feefd = t106;
    *(uint8_t*)0x7fff001feefc = t107;
    *(uint8_t*)0x7fff001feefb = t108;
    *(uint8_t*)0x7fff001feefa = t109;
    *(uint8_t*)0x7fff001feef9 = t110;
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
    *(uint8_t*)0x7fff001fef0f = t111;
    *(uint8_t*)0x7fff001fef0e = t112;
    *(uint8_t*)0x7fff001fef0d = t113;
    *(uint8_t*)0x7fff001fef0c = t114;
    *(uint8_t*)0x7fff001fef0b = t115;
    *(uint8_t*)0x7fff001fef0a = t116;
    *(uint8_t*)0x7fff001fef09 = t117;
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
    *(uint8_t*)0x7fff001fef37 = t118;
    *(uint8_t*)0x7fff001fef36 = t119;
    *(uint8_t*)0x7fff001fef35 = t120;
    *(uint8_t*)0x7fff001fef34 = t121;
    *(uint8_t*)0x7fff001fef33 = t122;
    *(uint8_t*)0x7fff001fef32 = t123;
    *(uint8_t*)0x7fff001fef31 = t124;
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
    *(uint8_t*)0x7fff001fef67 = t125;
    *(uint8_t*)0x7fff001fef66 = t126;
    *(uint8_t*)0x7fff001fef65 = t127;
    *(uint8_t*)0x7fff001fef64 = t128;
    *(uint8_t*)0x7fff001fef63 = t129;
    *(uint8_t*)0x7fff001fef62 = t130;
    *(uint8_t*)0x7fff001fef61 = t131;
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
    *(uint8_t*)0x7fff001fef7f = t132;
    *(uint8_t*)0x7fff001fef7e = t133;
    *(uint8_t*)0x7fff001fef7d = t134;
    *(uint8_t*)0x7fff001fef7c = t135;
    *(uint8_t*)0x7fff001fef7b = t136;
    *(uint8_t*)0x7fff001fef7a = t137;
    *(uint8_t*)0x7fff001fef79 = t138;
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
    *(uint8_t*)0x7fff001fefbf = t139;
    *(uint8_t*)0x7fff001fefbe = t140;
    *(uint8_t*)0x7fff001fefbd = t141;
    *(uint8_t*)0x7fff001fefbc = t142;
    *(uint8_t*)0x7fff001fefbb = t143;
    *(uint8_t*)0x7fff001fefba = t144;
    *(uint8_t*)0x7fff001fefb9 = t145;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803eb6b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d12f52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d12f63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bd3732: push rbp
    *(uint8_t*)0x7fff001fee37 = t139;
    *(uint8_t*)0x7fff001fee36 = t140;
    *(uint8_t*)0x7fff001fee35 = t141;
    *(uint8_t*)0x7fff001fee34 = t142;
    *(uint8_t*)0x7fff001fee33 = t143;
    *(uint8_t*)0x7fff001fee32 = t144;
    *(uint8_t*)0x7fff001fee31 = t145;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bd373d: movzx eax, byte ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t146;

    // 0x180bd3762: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xabf23d57928113df;

    // 0x180bd3769: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2816;

    // 0x180bd377d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xabf23d57928113e0;

    // 0x180bd37bb: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x601f4ad11c9ffaa8;

    // 0x180bd37c5: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x180bd38d1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xbe;
    *(uint8_t*)0x7fff001fedc6 = 0x41;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0x2f;
    *(uint8_t*)0x7fff001fedc3 = 0x93;
    *(uint8_t*)0x7fff001fedc2 = 0x6a;
    *(uint8_t*)0x7fff001fedc1 = 0xf4;
    *(uint64_t*)0x7fff001fedc0 = v3208;

    // 0x180bd38ff: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb1;
    *(uint8_t*)0x7fff001fee0e = 0xaf;
    *(uint8_t*)0x7fff001fee0d = 0xe3;
    *(uint8_t*)0x7fff001fee0c = 0x76;
    *(uint8_t*)0x7fff001fee0b = 0x24;
    *(uint8_t*)0x7fff001fee0a = 0xef;
    *(uint8_t*)0x7fff001fee09 = 0xd8;
    *(uint64_t*)0x7fff001fee08 = v3278;

    // 0x180bd3917: add esi, edx
    *(bytes<0>*)<sym> = t147;

    // 0x180bd3919: add esi, 0x55164a00
    *(bytes<0>*)<sym> = t148;

    // 0x180bd391f: imul esi, eax
    *(bytes<0>*)<sym> = t149;

    // 0x180bd3922: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t150;
    *(uint8_t*)0x7fff001fedae = t151;
    *(uint8_t*)0x7fff001fedad = t152;
    *(uint8_t*)0x7fff001fedac = t153;
    *(uint8_t*)0x7fff001fedab = t154;
    *(uint8_t*)0x7fff001fedaa = t155;
    *(uint8_t*)0x7fff001feda9 = t156;
    *(uint64_t*)0x7fff001feda8 = v3330;

    // 0x180bd393a: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x180bd3946: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t157;
    *(uint8_t*)0x7fff001fed9e = t158;
    *(uint8_t*)0x7fff001fed9d = t159;
    *(uint8_t*)0x7fff001fed9c = t160;
    *(uint8_t*)0x7fff001fed9b = t161;
    *(uint8_t*)0x7fff001fed9a = t162;
    *(uint8_t*)0x7fff001fed99 = t163;
    *(uint64_t*)0x7fff001fed98 = v3364;

    // 0x180bd3952: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t164;
    *(uint8_t*)0x7fff001fedce = t165;
    *(uint8_t*)0x7fff001fedcd = t166;
    *(uint8_t*)0x7fff001fedcc = t167;
    *(uint8_t*)0x7fff001fedcb = t168;
    *(uint8_t*)0x7fff001fedca = t169;
    *(uint8_t*)0x7fff001fedc9 = t170;
    *(uint64_t*)0x7fff001fedc8 = v3383;

    // 0x180bd395b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x7f;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xb6;
    *(uint64_t*)0x7fff001fee10 = v3396;

    // 0x180bd3964: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t171;
    *(uint8_t*)0x7fff001fedbe = t172;
    *(uint8_t*)0x7fff001fedbd = t173;
    *(uint8_t*)0x7fff001fedbc = t174;
    *(uint8_t*)0x7fff001fedbb = t175;
    *(uint8_t*)0x7fff001fedba = t176;
    *(uint8_t*)0x7fff001fedb9 = t177;
    *(uint64_t*)0x7fff001fedb8 = v3409;

    // 0x180bd3970: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t178;
    *(uint8_t*)0x7fff001feda6 = t179;
    *(uint8_t*)0x7fff001feda5 = t180;
    *(uint8_t*)0x7fff001feda4 = t181;
    *(uint8_t*)0x7fff001feda3 = t182;
    *(uint8_t*)0x7fff001feda2 = t183;
    *(uint8_t*)0x7fff001feda1 = t184;
    *(uint64_t*)0x7fff001feda0 = v3422;

    // 0x180bd3a6d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0x80;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xe0;
    *(uint8_t*)0x7fff001fedd1 = 0x12;
    *(uint64_t*)0x7fff001fedd0 = v3702;

    // 0x180bd3ab6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x442ce95761afb901;

    // 0x180bd3b50: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x6a;
    *(uint8_t*)0x7fff001fedee = 0x39;
    *(uint8_t*)0x7fff001feded = 0xb9;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0x7d;
    *(uint8_t*)0x7fff001fedea = 0x89;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v3968;

    // 0x180bd3b6b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x44;
    *(uint8_t*)0x7fff001fede6 = 0x6f;
    *(uint8_t*)0x7fff001fede5 = 0x49;
    *(uint8_t*)0x7fff001fede4 = 0x34;
    *(uint8_t*)0x7fff001fede3 = 0xa9;
    *(uint8_t*)0x7fff001fede2 = 0x52;
    *(uint8_t*)0x7fff001fede1 = 0xc6;
    *(uint64_t*)0x7fff001fede0 = v4008;

    // 0x180bd3b76: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xf3;
    *(uint8_t*)0x7fff001fee06 = 0x4d;
    *(uint8_t*)0x7fff001fee05 = 0xba;
    *(uint8_t*)0x7fff001fee04 = 0x5;
    *(uint8_t*)0x7fff001fee03 = 0x19;
    *(uint8_t*)0x7fff001fee02 = 0x86;
    *(uint8_t*)0x7fff001fee01 = 0xce;
    *(uint64_t*)0x7fff001fee00 = v2797;

    // 0x180bd3b7d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4043;

    // 0x180bd3bab: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3819;

    // 0x180bd3be1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xde;
    *(uint8_t*)0x7fff001fedfe = 0x80;
    *(uint8_t*)0x7fff001fedfd = 0x6a;
    *(uint8_t*)0x7fff001fedfc = 0x1a;
    *(uint8_t*)0x7fff001fedfb = 0xf0;
    *(uint8_t*)0x7fff001fedfa = 0x24;
    *(uint8_t*)0x7fff001fedf9 = 0xa;
    *(uint64_t*)0x7fff001fedf8 = v4166;

    // 0x180bd3bf7: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4190;

    // 0x180bd3d11: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4524;

    // 0x180bd3d5e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x34106b170dcbfcd5;

    // 0x180bd3e49: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = 0x8f;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x38;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0xd3;
    *(uint8_t*)0x7fff001fee42 = 0xad;
    *(uint8_t*)0x7fff001fee41 = 0x6;
    *(uint64_t*)0x7fff001fee40 = v4775;

    // 0x180bd3e4c: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t185;
    *(uint8_t*)0x7fff001fee7e = t186;
    *(uint8_t*)0x7fff001fee7d = t187;
    *(uint8_t*)0x7fff001fee7c = t188;
    *(uint8_t*)0x7fff001fee7b = t189;
    *(uint8_t*)0x7fff001fee7a = t190;
    *(uint8_t*)0x7fff001fee79 = t191;
    *(uint64_t*)0x7fff001fee78 = v4866;

    // 0x180bd3e68: mov qword ptr [r14 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t192;
    *(uint8_t*)0x7fff001feebe = t193;
    *(uint8_t*)0x7fff001feebd = t194;
    *(uint8_t*)0x7fff001feebc = t195;
    *(uint8_t*)0x7fff001feebb = t196;
    *(uint8_t*)0x7fff001feeba = t197;
    *(uint8_t*)0x7fff001feeb9 = t198;
    *(uint64_t*)0x7fff001feeb8 = v4959;

    // 0x180bd3ea8: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t199;
    *(uint8_t*)0x7fff001feec6 = t200;
    *(uint8_t*)0x7fff001feec5 = t201;
    *(uint8_t*)0x7fff001feec4 = t202;
    *(uint8_t*)0x7fff001feec3 = t203;
    *(uint8_t*)0x7fff001feec2 = t204;
    *(uint8_t*)0x7fff001feec1 = t205;
    *(uint64_t*)0x7fff001feec0 = v5029;

    // 0x180bd3ebd: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5062;

    // 0x180bd3f37: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t206;
    *(uint8_t*)0x7fff001fefbe = t207;
    *(uint8_t*)0x7fff001fefbd = t208;
    *(uint8_t*)0x7fff001fefbc = t209;
    *(uint8_t*)0x7fff001fefbb = t210;
    *(uint8_t*)0x7fff001fefba = t211;
    *(uint8_t*)0x7fff001fefb9 = t212;
    *(uint64_t*)0x7fff001fefb8 = v5172;

    // 0x180bd3f77: mov qword ptr [r14 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xe6;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0x8f;
    *(uint8_t*)0x7fff001fefdc = 0xdc;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0xaa;
    *(uint8_t*)0x7fff001fefd9 = 0x6f;
    *(uint64_t*)0x7fff001fefd8 = v5245;

    // 0x1803ec30f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec314;

    // 0x1803ec31c: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec31f;

    // 0x1a6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
