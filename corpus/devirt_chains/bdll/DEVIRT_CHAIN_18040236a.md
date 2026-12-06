# Devirtualized pseudocode — chain bdll_18040236a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040236a` |
| seed | `0xb838e705743b6d2d` |
| insns_emulated | `4000` |
| expected_insns | `1083` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6c0b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1050 |
| raw mem_writes | 6898 |
| stmts after lifting | 7948 |
| constant-only writes before fold | 7134 |
| constant-only writes after fold  | 7134 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 6502 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0xc0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6c0d
```

## CSE common sub-expressions

```
    t1 = (v3826 ^ v3824)
    t2 = (v3828 * v3824)
    t3 = (v3869 >> 0xe)
    t4 = (v3880 >> 0x20)
    t5 = zext<?>(v3889)
    t6 = (v3882 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
    t7 = (v3901 ^ v3899)
    t8 = (v3903 * v3899)
    t9 = (v3914 >> 0xe)
   t10 = (v3945 >> 0x20)
   t11 = zext<?>(v3954)
   t12 = (v3947 >> (zext<64>(extract<7:0>(v3918)) & 0x3f))
   t13 = (v3892 ^ v3835)
   t14 = (v3964 * v3824)
   t15 = (v3957 ^ v3910)
   t16 = (v3995 ^ v3982)
   t17 = (v3997 * v3982)
   t18 = (v4008 >> 0xe)
   t19 = (v3975 * v3899)
   t20 = (v3971 ^ v4023)
   t21 = (v4034 >> 0x20)
   t22 = zext<?>(v4043)
   t23 = (v4036 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t24 = (v4053 ^ v4027)
   t25 = (v4046 ^ v4004)
   t26 = (v4062 * v3982)
   t27 = (v4069 ^ v4023)
   t28 = (v4091 ^ v4073)
   t29 = (v4093 | v4055)
   t30 = concat(extract<63:8>(v4027), ((v4116 == 1) ? 0x1 : 0x0))
   t31 = (v4122 ^ v4120)
   t32 = (v4124 * v4120)
   t33 = (v4135 >> 0xe)
   t34 = (v4146 >> 0x20)
   t35 = zext<?>(v4155)
   t36 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t37 = (v4158 ^ v4131)
   t38 = (v4165 * v4120)
   t39 = concat(extract<63:8>(v4027), 0x0)
   t40 = (v4172 ^ v4023)
   t41 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t42 = (v4895 - v5155)
   t43 = (v5133 + v5157)
   t44 = (v5176 - v5151)
   t45 = (v5266 - v5044)
   t46 = (v5268 + v5259)
   t47 = (v5284 + v5276)
   t48 = (v6207 ^ v6205)
   t49 = (v6209 * v6205)
   t50 = (v6220 >> 0xe)
   t51 = (v6241 >> 0x20)
   t52 = zext<?>(v6250)
   t53 = (v6243 >> (zext<64>(extract<7:0>(v6224)) & 0x3f))
   t54 = (v6253 ^ v6216)
   t55 = (v6260 * v6205)
   t56 = (v6267 ^ v4023)
   t57 = (v6355 + v6347)
   t58 = (v6549 ^ v6573)
   t59 = (v6804 - v6813)
   t60 = (v6844 - v6813)
   t61 = (v6864 + v6856)
   t62 = (v6952 - v6942)
   t63 = (v7143 - v7141)
   t64 = (v7145 + v7153)
   t65 = (v7187 + v7171)
   t66 = (v7239 + v7247)
   t67 = (v7257 + v6575)
   t68 = (v7414 - v6998)
   t69 = (v7432 - v6998)
   t70 = (v7669 - v7662)
   t71 = (v7965 - v7937)
   t72 = (v7985 + v7983)
   t73 = extract<63:56>(v2059)
   t74 = extract<55:48>(v2059)
   t75 = extract<47:40>(v2059)
   t76 = extract<39:32>(v2059)
   t77 = extract<31:24>(v2059)
   t78 = extract<23:16>(v2059)
   t79 = extract<15:8>(v2059)
   t80 = extract<63:56>(v2050)
   t81 = extract<55:48>(v2050)
   t82 = extract<47:40>(v2050)
   t83 = extract<39:32>(v2050)
   t84 = extract<31:24>(v2050)
   t85 = extract<23:16>(v2050)
   t86 = extract<15:8>(v2050)
   t87 = extract<63:56>(v2056)
   t88 = extract<55:48>(v2056)
   t89 = extract<47:40>(v2056)
   t90 = extract<39:32>(v2056)
   t91 = extract<31:24>(v2056)
   t92 = extract<23:16>(v2056)
   t93 = extract<15:8>(v2056)
   t94 = extract<63:56>(v2048)
   t95 = extract<55:48>(v2048)
   t96 = extract<47:40>(v2048)
   t97 = extract<39:32>(v2048)
   t98 = extract<31:24>(v2048)
   t99 = extract<23:16>(v2048)
  t100 = extract<15:8>(v2048)
  t101 = extract<63:56>(v2049)
  t102 = extract<55:48>(v2049)
  t103 = extract<47:40>(v2049)
  t104 = extract<39:32>(v2049)
  t105 = extract<31:24>(v2049)
  t106 = extract<23:16>(v2049)
  t107 = extract<15:8>(v2049)
  t108 = extract<63:56>(v2055)
  t109 = extract<55:48>(v2055)
  t110 = extract<47:40>(v2055)
  t111 = extract<39:32>(v2055)
  t112 = extract<31:24>(v2055)
  t113 = extract<23:16>(v2055)
  t114 = extract<15:8>(v2055)
  t115 = extract<63:56>(v2054)
  t116 = extract<55:48>(v2054)
  t117 = extract<47:40>(v2054)
  t118 = extract<39:32>(v2054)
  t119 = extract<31:24>(v2054)
  t120 = extract<23:16>(v2054)
  t121 = extract<15:8>(v2054)
  t122 = extract<63:56>(v2051)
  t123 = extract<55:48>(v2051)
  t124 = extract<47:40>(v2051)
  t125 = extract<39:32>(v2051)
  t126 = extract<31:24>(v2051)
  t127 = extract<23:16>(v2051)
  t128 = extract<15:8>(v2051)
  t129 = extract<63:56>(v2247)
  t130 = extract<55:48>(v2247)
  t131 = extract<47:40>(v2247)
  t132 = extract<39:32>(v2247)
  t133 = extract<31:24>(v2247)
  t134 = extract<23:16>(v2247)
  t135 = extract<15:8>(v2247)
  t136 = extract<63:56>(v2058)
  t137 = extract<55:48>(v2058)
  t138 = extract<47:40>(v2058)
  t139 = extract<39:32>(v2058)
  t140 = extract<31:24>(v2058)
  t141 = extract<23:16>(v2058)
  t142 = extract<15:8>(v2058)
  t143 = extract<63:56>(v2053)
  t144 = extract<55:48>(v2053)
  t145 = extract<47:40>(v2053)
  t146 = extract<39:32>(v2053)
  t147 = extract<31:24>(v2053)
  t148 = extract<23:16>(v2053)
  t149 = extract<15:8>(v2053)
  t150 = extract<63:56>(v2057)
  t151 = extract<55:48>(v2057)
  t152 = extract<47:40>(v2057)
  t153 = extract<39:32>(v2057)
  t154 = extract<31:24>(v2057)
  t155 = extract<23:16>(v2057)
  t156 = extract<15:8>(v2057)
  t157 = extract<31:0>(v3873)
  t158 = extract<31:0>(v3918)
  t159 = extract<63:56>(v3822)
  t160 = extract<55:48>(v3822)
  t161 = extract<47:40>(v3822)
  t162 = extract<39:32>(v3822)
  t163 = extract<31:24>(v3822)
  t164 = extract<23:16>(v3822)
  t165 = extract<15:8>(v3822)
  t166 = extract<31:0>(v4016)
  t167 = extract<63:56>(v4023)
  t168 = extract<55:48>(v4023)
  t169 = extract<47:40>(v4023)
  t170 = extract<39:32>(v4023)
  t171 = extract<31:24>(v4023)
  t172 = extract<23:16>(v4023)
  t173 = extract<15:8>(v4023)
  t174 = extract<31:0>(v4139)
  t175 = (v4183 - v4190)
  t176 = extract<63:56>(v4895)
  t177 = extract<55:48>(v4895)
  t178 = extract<47:40>(v4895)
  t179 = extract<39:32>(v4895)
  t180 = extract<31:24>(v4895)
  t181 = extract<23:16>(v4895)
  t182 = extract<15:8>(v4895)
  t183 = extract<63:56>(v4923)
  t184 = extract<55:48>(v4923)
  t185 = extract<47:40>(v4923)
  t186 = extract<39:32>(v4923)
  t187 = extract<31:24>(v4923)
  t188 = extract<23:16>(v4923)
  t189 = extract<15:8>(v4923)
  t190 = extract<63:56>(v4936)
  t191 = extract<55:48>(v4936)
  t192 = extract<47:40>(v4936)
  t193 = extract<39:32>(v4936)
  t194 = extract<31:24>(v4936)
  t195 = extract<23:16>(v4936)
  t196 = extract<15:8>(v4936)
  t197 = extract<63:56>(v4949)
  t198 = extract<55:48>(v4949)
  t199 = extract<47:40>(v4949)
  t200 = extract<39:32>(v4949)
  t201 = extract<31:24>(v4949)
  t202 = extract<23:16>(v4949)
  t203 = extract<15:8>(v4949)
  t204 = extract<63:56>(v4962)
  t205 = extract<55:48>(v4962)
  t206 = extract<47:40>(v4962)
  t207 = extract<39:32>(v4962)
  t208 = extract<31:24>(v4962)
  t209 = extract<23:16>(v4962)
  t210 = extract<15:8>(v4962)
  t211 = extract<63:56>(v4975)
  t212 = extract<55:48>(v4975)
  t213 = extract<47:40>(v4975)
  t214 = extract<39:32>(v4975)
  t215 = extract<31:24>(v4975)
  t216 = extract<23:16>(v4975)
  t217 = extract<15:8>(v4975)
  t218 = extract<63:56>(v5157)
  t219 = extract<55:48>(v5157)
  t220 = extract<47:40>(v5157)
  t221 = extract<39:32>(v5157)
  t222 = extract<31:24>(v5157)
  t223 = extract<23:16>(v5157)
  t224 = extract<15:8>(v5157)
  t225 = extract<31:0>(v6224)
  t226 = extract<63:56>(v6271)
  t227 = extract<55:48>(v6271)
  t228 = extract<47:40>(v6271)
  t229 = extract<39:32>(v6271)
  t230 = extract<31:24>(v6271)
  t231 = extract<23:16>(v6271)
  t232 = extract<15:8>(v6271)
  t233 = extract<63:56>(v6575)
  t234 = extract<55:48>(v6575)
  t235 = extract<47:40>(v6575)
  t236 = extract<39:32>(v6575)
  t237 = extract<31:24>(v6575)
  t238 = extract<23:16>(v6575)
  t239 = extract<15:8>(v6575)
  t240 = extract<63:56>(v6965)
  t241 = extract<55:48>(v6965)
  t242 = extract<47:40>(v6965)
  t243 = extract<39:32>(v6965)
  t244 = extract<31:24>(v6965)
  t245 = extract<23:16>(v6965)
  t246 = extract<15:8>(v6965)
  t247 = extract<63:56>(v7894)
  t248 = extract<55:48>(v7894)
  t249 = extract<47:40>(v7894)
  t250 = extract<39:32>(v7894)
  t251 = extract<31:24>(v7894)
  t252 = extract<23:16>(v7894)
  t253 = extract<15:8>(v7894)
  t254 = extract<63:56>(v8258)
  t255 = extract<55:48>(v8258)
  t256 = extract<47:40>(v8258)
  t257 = extract<39:32>(v8258)
  t258 = extract<31:24>(v8258)
  t259 = extract<23:16>(v8258)
  t260 = extract<15:8>(v8258)
  t261 = extract<63:56>(v8262)
  t262 = extract<55:48>(v8262)
  t263 = extract<47:40>(v8262)
  t264 = extract<39:32>(v8262)
  t265 = extract<31:24>(v8262)
  t266 = extract<23:16>(v8262)
  t267 = extract<15:8>(v8262)
  t268 = extract<63:56>(v8278)
  t269 = extract<55:48>(v8278)
  t270 = extract<47:40>(v8278)
  t271 = extract<39:32>(v8278)
  t272 = extract<31:24>(v8278)
  t273 = extract<23:16>(v8278)
  t274 = extract<15:8>(v8278)
  t275 = extract<63:56>(v8236)
  t276 = extract<55:48>(v8236)
  t277 = extract<47:40>(v8236)
  t278 = extract<39:32>(v8236)
  t279 = extract<31:24>(v8236)
  t280 = extract<23:16>(v8236)
  t281 = extract<15:8>(v8236)
  t282 = extract<63:56>(v8292)
  t283 = extract<55:48>(v8292)
  t284 = extract<47:40>(v8292)
  t285 = extract<39:32>(v8292)
  t286 = extract<31:24>(v8292)
  t287 = extract<23:16>(v8292)
  t288 = extract<15:8>(v8292)
  t289 = extract<63:56>(v8270)
  t290 = extract<55:48>(v8270)
  t291 = extract<47:40>(v8270)
  t292 = extract<39:32>(v8270)
  t293 = extract<31:24>(v8270)
  t294 = extract<23:16>(v8270)
  t295 = extract<15:8>(v8270)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814b25c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18108a94a: mov rbp, rsp
    rbp = v2770;

    // 0x18108a954: mov rax, r12
    rax = v2673;

    // 0x18108a957: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18108a95f: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x18108a967: mov rsi, qword ptr [rax + 0x198]
    rsi = v2731;

    // 0x18108a96e: mov r13, rax
    r13 = v2792;

    // 0x18108a9e4: mov r8, rdx
    r8 = v2930;

    // 0x18108a9fc: sub rax, rcx
    rax = v2966;

    // 0x18108aa10: mov rbx, r8
    rbx = v2932;

    // 0x18108aa16: add r9, rcx
    r9 = v2998;

    // 0x18108aa19: add r9, rdx
    r9 = v3006;

    // 0x18108aa2c: mov rdx, rsi
    rdx = v2798;

    // 0x18108aa43: mov rsi, r12
    rsi = v2796;

    // 0x18108aa46: xor rsi, rax
    rsi = v3065;

    // 0x18108aa50: mov r15, rdx
    r15 = v3042;

    // 0x18108aa5b: mov rdx, rsi
    rdx = v3076;

    // 0x18108aa64: mov r9, rsi
    r9 = v3076;

    // 0x18108aa7a: mov r8, r12
    r8 = v2796;

    // 0x18108aa7d: xor r8, rdi
    r8 = v3128;

    // 0x18108aa84: mov rdx, r8
    rdx = v3139;

    // 0x18108aa8d: xor r9, rsi
    r9 = v3076;

    // 0x18108aa94: mov rax, r8
    rax = v3139;

    // 0x18108aacf: mov rsi, r12
    rsi = v2796;

    // 0x18108aad2: xor rsi, rax
    rsi = v3230;

    // 0x18108aad9: mov rdx, rsi
    rdx = v3241;

    // 0x18108aae9: mov rdi, rsi
    rdi = v3241;

    // 0x18108ab2d: mov rsi, r12
    rsi = v2796;

    // 0x18108ab30: xor rsi, rax
    rsi = v3347;

    // 0x18108ab37: mov rdx, rsi
    rdx = v3358;

    // 0x18108ab40: mov rdi, rsi
    rdi = v3358;

    // 0x18108ab4c: xor rdi, rsi
    rdi = v3358;

    // 0x18108ab7f: mov rdi, r12
    rdi = v2796;

    // 0x18108ab82: xor rdi, rax
    rdi = v3459;

    // 0x18108ab94: mov rsi, rdi
    rsi = v3470;

    // 0x18108ab9d: mov rdx, rdi
    rdx = v3470;

    // 0x18108abb3: mov r14, r12
    r14 = v2796;

    // 0x18108abb6: xor r14, r10
    r14 = v3520;

    // 0x18108abbd: mov rsi, r14
    rsi = v3531;

    // 0x18108abc6: mov r11, r14
    r11 = v3531;

    // 0x18108abd9: xor r11, r14
    r11 = v3531;

    // 0x18108abed: mov rdi, r12
    rdi = v2796;

    // 0x18108abf0: xor rdi, rax
    rdi = v3582;

    // 0x18108abf7: mov rsi, rdi
    rsi = v3604;

    // 0x18108ac0b: mov r10, rdi
    r10 = v3604;

    // 0x18108ac48: mov r10, r15
    r10 = v3082;

    // 0x18108ac62: mov r11, r12
    r11 = v2796;

    // 0x18108ac65: xor r11, rdi
    r11 = v3734;

    // 0x18108ac6c: mov rsi, r11
    rsi = v3745;

    // 0x18108ac75: mov r14, r11
    r14 = v3745;

    // 0x18108ac81: xor r14, r11
    r14 = v3745;

    // 0x18108ac9f: mov r15, qword ptr [r13 + 0x120]
    r15 = v2058;

    // 0x18108acb0: mov r14, r15
    r14 = v3822;

    // 0x18108acb3: xor r14, r11
    r14 = t1;

    // 0x18108acb6: imul r14, r11
    r14 = t2;

    // 0x18108acbd: mov r12, r10
    r12 = v3712;

    // 0x18108acca: mov rsi, r14
    rsi = v3835;

    // 0x18108accf: shr rsi, cl
    rsi = t3;

    // 0x18108acd2: mov rdi, r14
    rdi = v3835;

    // 0x18108acd5: shr rdi, 0x20
    rdi = t4;

    // 0x18108acd9: mov ecx, esi
    rcx = t5;

    // 0x18108acdb: shr rdi, cl
    rdi = t6;

    // 0x18108ace8: mov r13, r15
    r13 = v3822;

    // 0x18108aceb: xor r13, r10
    r13 = t7;

    // 0x18108acee: imul r13, r10
    r13 = t8;

    // 0x18108acf2: mov rsi, r13
    rsi = v3910;

    // 0x18108acf7: shr rsi, cl
    rsi = t9;

    // 0x18108ad06: mov r9, r13
    r9 = v3910;

    // 0x18108ad09: shr r9, 0x20
    r9 = t10;

    // 0x18108ad0d: mov ecx, esi
    rcx = t11;

    // 0x18108ad0f: shr r9, cl
    r9 = t12;

    // 0x18108ad12: xor rdi, r14
    rdi = t13;

    // 0x18108ad15: imul rdi, r11
    rdi = t14;

    // 0x18108ad19: xor r9, r13
    r9 = t15;

    // 0x18108ad2d: mov r11, r15
    r11 = v3822;

    // 0x18108ad30: xor r11, rax
    r11 = t16;

    // 0x18108ad33: imul r11, rax
    r11 = t17;

    // 0x18108ad37: mov rsi, r11
    rsi = v4004;

    // 0x18108ad3f: shr rsi, cl
    rsi = t18;

    // 0x18108ad42: imul r9, r10
    r9 = t19;

    // 0x18108ad46: xor rdi, r9
    rdi = t20;

    // 0x18108ad49: mov r14, r11
    r14 = v4004;

    // 0x18108ad4c: shr r14, 0x20
    r14 = t21;

    // 0x18108ad50: mov ecx, esi
    rcx = t22;

    // 0x18108ad52: shr r14, cl
    r14 = t23;

    // 0x18108ad5f: xor rcx, rdi
    rcx = t24;

    // 0x18108ad62: xor r14, r11
    r14 = t25;

    // 0x18108ad65: imul r14, rax
    r14 = t26;

    // 0x18108ad69: xor r14, r9
    r14 = t27;

    // 0x18108ad7a: xor rsi, r14
    rsi = t28;

    // 0x18108ad80: mov r10, qword ptr [rbp - 0x20]
    r10 = v3052;

    // 0x18108ad87: or rsi, rcx
    rsi = t29;

    // 0x18108ad8a: sete dil
    rdi = t30;

    // 0x18108ad98: mov r14, r15
    r14 = v3822;

    // 0x18108ad9b: xor r14, r11
    r14 = t31;

    // 0x18108ad9e: imul r14, r11
    r14 = t32;

    // 0x18108ada2: mov rsi, r14
    rsi = v4131;

    // 0x18108ada7: shr rsi, cl
    rsi = t33;

    // 0x18108adaa: mov r15, r14
    r15 = v4131;

    // 0x18108adad: shr r15, 0x20
    r15 = t34;

    // 0x18108adb1: mov ecx, esi
    rcx = t35;

    // 0x18108adb3: shr r15, cl
    r15 = t36;

    // 0x18108adb6: xor r15, r14
    r15 = t37;

    // 0x18108adb9: imul r15, r11
    r15 = t38;

    // 0x18108adbd: and dil, r10b
    rdi = t39;

    // 0x18108adc0: xor r15, r9
    r15 = t40;

    // 0x18108add5: sete sil
    rsi = t41;

    // 0x18108ade6: or r8, qword ptr [rbp - 0x10]
    r8 = v3228;

    // 0x18108adee: or r8, qword ptr [rbp - 8]
    r8 = v4231;

    // 0x18108adfa: or rdx, rcx
    rdx = v4245;

    // 0x18108ae0b: or rdx, rax
    rdx = v4276;

    // 0x18108ae15: or r8, rsi
    r8 = v4238;

    // 0x18108ae18: or r8, rdx
    r8 = v4307;

    // 0x18108ae25: imul rax, r8
    rax = v4321;

    // 0x18108ae36: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18108ae49: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2796;

    // 0x18108ae50: mov r8, r12
    r8 = v4354;

    // 0x18108ae5e: mov r9, r10
    r9 = v4102;

    // 0x18108ae72: mov rdx, r12
    rdx = v4354;

    // 0x18108ae94: mov rsi, r15
    rsi = v4438;

    // 0x18108ae9b: or rsi, rcx
    rsi = v4387;

    // 0x18108ae9e: mov r10, r12
    r10 = v4354;

    // 0x18108aed7: or rsi, rcx
    rsi = v4530;

    // 0x18108aeda: mov rdi, r12
    rdi = v4354;

    // 0x18108aefa: btr rsi, 0x3f
    rsi = v4537;

    // 0x18108af02: add rsi, r14
    rsi = v4588;

    // 0x18108af20: mov r14, rcx
    r14 = v4634;

    // 0x18108af27: or r14, r13
    r14 = v4610;

    // 0x18108af53: or r14, r13
    r14 = v4701;

    // 0x18108af6c: btr r14, 0x3f
    r14 = v4708;

    // 0x18108af78: add r14, rax
    r14 = v4752;

    // 0x18108af98: or rdx, rax
    rdx = v4776;

    // 0x18108afb4: mov r15, r11
    r15 = v4699;

    // 0x18108afb7: or rdx, r10
    rdx = v4849;

    // 0x18108afbf: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18108afc3: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18108afca: mov r10, qword ptr [rax + 8]
    r10 = v2059;

    // 0x18108afd5: mov r13, qword ptr [rax + 0x38]
    r13 = v2050;

    // 0x18108afd9: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18108afe4: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x18108afef: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x18108affa: mov r11, qword ptr [rax + 0xa0]
    r11 = v2055;

    // 0x18108b008: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x18108b016: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x18108b03c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3014;

    // 0x18108b044: mov r9, r12
    r9 = v4354;

    // 0x18108b057: mov r8, rax
    r8 = v5009;

    // 0x18108b067: btr rdx, 0x3f
    rdx = v4858;

    // 0x18108b06f: add rdx, rax
    rdx = v5067;

    // 0x18108b072: mov r14, qword ptr [rbp - 0x20]
    r14 = v3052;

    // 0x18108b07a: mov r12, qword ptr [rbp - 0x30]
    r12 = v3712;

    // 0x18108b090: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2839;

    // 0x18108b094: or rsi, qword ptr [rbp - 0xe8]
    rsi = v5113;

    // 0x18108b0b5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2947;

    // 0x18108b0bf: imul rsi, rdx
    rsi = v5143;

    // 0x18108b0c3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2794;

    // 0x18108b0c7: sub r10, rdx
    r10 = t42;

    // 0x18108b0d1: add rcx, r10
    rcx = t43;

    // 0x18108b0d4: sub rcx, rsi
    rcx = t44;

    // 0x18108b0e1: add rax, rcx
    rax = v5200;

    // 0x18108b0e4: mov rcx, r9
    rcx = v5007;

    // 0x18108b0e7: mov r9, rbx
    r9 = v5005;

    // 0x18108b0ea: sub rcx, rbx
    rcx = v5220;

    // 0x18108b0f1: add rcx, rbx
    rcx = v5005;

    // 0x18108b10f: mov rcx, r11
    rcx = v4949;

    // 0x18108b112: sub rcx, r8
    rcx = t45;

    // 0x18108b115: add rcx, rax
    rcx = t46;

    // 0x18108b122: add rax, rcx
    rax = t47;

    // 0x18108b129: mov rax, qword ptr [rax + r8]
    rax = v5236;

    // 0x18108b12d: mov r11, r8
    r11 = v5044;

    // 0x18108b13e: mov rdx, rax
    rdx = v5298;

    // 0x18108b15a: or rdx, rsi
    rdx = v5315;

    // 0x18108b160: mov rsi, rax
    rsi = v5298;

    // 0x18108b17d: or rdx, rsi
    rdx = v5424;

    // 0x18108b19d: mov r8, r9
    r8 = v5222;

    // 0x18108b1a0: xor r8, rax
    r8 = v5478;

    // 0x18108b1aa: mov r15, r12
    r15 = v5089;

    // 0x18108b1b5: mov rdi, r8
    rdi = v5489;

    // 0x18108b1bd: btr rdx, 0x3f
    rdx = v5438;

    // 0x18108b1c5: mov r11, r8
    r11 = v5489;

    // 0x18108b1d1: add rdx, r10
    rdx = v5526;

    // 0x18108b1e5: mov rbx, r9
    rbx = v5222;

    // 0x18108b1e8: xor rbx, r8
    rbx = v5571;

    // 0x18108b1ef: mov rdi, rbx
    rdi = v5582;

    // 0x18108b1fb: mov r10, rbx
    r10 = v5582;

    // 0x18108b21b: mov rbx, r9
    rbx = v5222;

    // 0x18108b21e: xor rbx, r8
    rbx = v5637;

    // 0x18108b225: mov rdi, rbx
    rdi = v5648;

    // 0x18108b23a: mov r11, rbx
    r11 = v5648;

    // 0x18108b25a: mov rbx, r9
    rbx = v5222;

    // 0x18108b25d: xor rbx, r8
    rbx = v5709;

    // 0x18108b264: mov rdi, rbx
    rdi = v5720;

    // 0x18108b279: mov r11, rbx
    r11 = v5720;

    // 0x18108b2ae: mov r11, r9
    r11 = v5222;

    // 0x18108b2b1: xor r11, r8
    r11 = v5805;

    // 0x18108b2b8: mov rdi, r11
    rdi = v5816;

    // 0x18108b2c0: mov rsi, r11
    rsi = v5816;

    // 0x18108b2fb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2869;

    // 0x18108b313: sub rdi, rax
    rdi = v5925;

    // 0x18108b31a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3316;

    // 0x18108b32c: mov r15, qword ptr [rdx + rcx]
    r15 = v5236;

    // 0x18108b33d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2796;

    // 0x18108b344: mov r10, r14
    r10 = v5956;

    // 0x18108b347: xor r10, r8
    r10 = v5954;

    // 0x18108b34e: mov rsi, r10
    rsi = v5967;

    // 0x18108b35a: mov rcx, r11
    rcx = v5905;

    // 0x18108b362: mov r11, r10
    r11 = v5967;

    // 0x18108b36e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3433;

    // 0x18108b378: xor r11, r10
    r11 = v5967;

    // 0x18108b38d: add rdi, rax
    rdi = v5888;

    // 0x18108b390: mov r8, r11
    r8 = v6042;

    // 0x18108b393: sub r8, rdi
    r8 = v6068;

    // 0x18108b3a0: mov r11, r14
    r11 = v5956;

    // 0x18108b3a3: xor r11, r10
    r11 = v6078;

    // 0x18108b3aa: mov rax, r11
    rax = v6089;

    // 0x18108b3c0: mov r8, r11
    r8 = v6089;

    // 0x18108b3d0: add rsi, rdi
    rsi = v6060;

    // 0x18108b3ef: sub rdi, rsi
    rdi = v6173;

    // 0x18108b3f2: mov r14, qword ptr [rbp - 0x18]
    r14 = v4245;

    // 0x18108b3fa: sub r8, rsi
    r8 = v6155;

    // 0x18108b3fd: sub r8, rdi
    r8 = v6189;

    // 0x18108b40a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3822;

    // 0x18108b411: xor r11, r10
    r11 = t48;

    // 0x18108b414: imul r11, r10
    r11 = t49;

    // 0x18108b418: mov rax, r11
    rax = v6216;

    // 0x18108b41e: shr rax, cl
    rax = t50;

    // 0x18108b42e: mov r8, r11
    r8 = v6216;

    // 0x18108b431: shr r8, 0x20
    r8 = t51;

    // 0x18108b435: mov ecx, eax
    rcx = t52;

    // 0x18108b437: shr r8, cl
    r8 = t53;

    // 0x18108b43a: xor r8, r11
    r8 = t54;

    // 0x18108b43d: imul r8, r10
    r8 = t55;

    // 0x18108b441: xor r8, qword ptr [rbp - 0x70]
    r8 = t56;

    // 0x18108b44c: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3927;

    // 0x18108b45b: add rax, rsi
    rax = v6136;

    // 0x18108b45e: mov rcx, r8
    rcx = v6271;

    // 0x18108b461: sub rcx, rsi
    rcx = v6305;

    // 0x18108b464: sub rcx, rdi
    rcx = v6307;

    // 0x18108b467: sub rcx, rbx
    rcx = v6315;

    // 0x18108b474: sub rsi, rax
    rsi = v6331;

    // 0x18108b477: mov r10, qword ptr [rbp - 0x28]
    r10 = v4276;

    // 0x18108b47f: sub rcx, rsi
    rcx = v6323;

    // 0x18108b48c: add rdi, rcx
    rdi = t57;

    // 0x18108b48f: add rax, qword ptr [rbp - 0x38]
    rax = v4882;

    // 0x18108b493: add rax, rsi
    rax = v6365;

    // 0x18108b4a3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4206;

    // 0x18108b4ae: add rbx, rdi
    rbx = v6383;

    // 0x18108b4c2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3712;

    // 0x18108b4de: sub r13, r9
    r13 = v4908;

    // 0x18108b4ec: mov rsi, r12
    rsi = v5881;

    // 0x18108b4f3: add r9, rsi
    r9 = v6490;

    // 0x18108b504: sub rdx, r9
    rdx = v6481;

    // 0x18108b507: mov r12, qword ptr [rbp - 0x60]
    r12 = v5907;

    // 0x18108b50f: add rsi, rdx
    rsi = v6518;

    // 0x18108b512: sub r13, rsi
    r13 = v6456;

    // 0x18108b52f: sub rcx, r9
    rcx = v6504;

    // 0x18108b532: sub rcx, rdx
    rcx = v6557;

    // 0x18108b535: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4962;

    // 0x18108b53c: xor rax, rsi
    rax = t58;

    // 0x18108b546: sub rsi, r9
    rsi = v6573;

    // 0x18108b549: sub rsi, rdx
    rsi = v6593;

    // 0x18108b54c: sub r15, r9
    r15 = v5950;

    // 0x18108b54f: sub r15, rdx
    r15 = v6609;

    // 0x18108b552: add rdx, r9
    rdx = v6494;

    // 0x18108b55a: sub rsi, rcx
    rsi = v6601;

    // 0x18108b55d: sub r13, rcx
    r13 = v6530;

    // 0x18108b560: sub r15, rcx
    r15 = v6617;

    // 0x18108b563: add rdx, rcx
    rdx = v6633;

    // 0x18108b56a: sub r13, rsi
    r13 = v6645;

    // 0x18108b56d: sub r15, rsi
    r15 = v6653;

    // 0x18108b570: add rdx, rsi
    rdx = v6669;

    // 0x18108b573: mov rcx, r13
    rcx = v6673;

    // 0x18108b57a: sub r15, rcx
    r15 = v6681;

    // 0x18108b57d: sub r13, rcx
    r13 = v6673;

    // 0x18108b580: add rdx, rcx
    rdx = v6699;

    // 0x18108b587: sub r13, r15
    r13 = v6711;

    // 0x18108b58a: add rdx, r15
    rdx = v6727;

    // 0x18108b591: mov r9, r8
    r9 = v6391;

    // 0x18108b594: add rdx, r13
    rdx = v6747;

    // 0x18108b597: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x18108b5bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v6437;

    // 0x18108b5c3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3822;

    // 0x18108b5ca: sub r8, rcx
    r8 = t59;

    // 0x18108b5cd: mov rsi, r12
    rsi = v6516;

    // 0x18108b5e2: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2794;

    // 0x18108b5ea: sub rax, rcx
    rax = t60;

    // 0x18108b5ed: sub rax, r8
    rax = v6848;

    // 0x18108b5fa: add rcx, rax
    rcx = t61;

    // 0x18108b5fd: mov r14, rcx
    r14 = v6866;

    // 0x18108b60a: mov rax, rdi
    rax = v6418;

    // 0x18108b636: mov rax, qword ptr [rbp - 0xd8]
    rax = v4988;

    // 0x18108b640: mov r8, rax
    r8 = v6935;

    // 0x18108b64d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5881;

    // 0x18108b655: mov rax, qword ptr [rbp - 8]
    rax = v4936;

    // 0x18108b65d: sub rax, r8
    rax = t62;

    // 0x18108b664: mov r10, rcx
    r10 = v6946;

    // 0x18108b667: mov r13, rcx
    r13 = v6946;

    // 0x18108b67c: lea r11, [r8 + r10]
    r11 = v6942;

    // 0x18108b683: mov rax, rsi
    rax = v6823;

    // 0x18108b68d: sub rcx, rdx
    rcx = v7014;

    // 0x18108b690: mov r8, qword ptr [rbp - 0x50]
    r8 = v6013;

    // 0x18108b698: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4289;

    // 0x18108b69f: or rsi, rax
    rsi = v7008;

    // 0x18108b6a2: or rsi, r9
    rsi = v6751;

    // 0x18108b6a5: or rsi, r8
    rsi = v7030;

    // 0x18108b6be: add rsi, rdi
    rsi = v7085;

    // 0x18108b6c5: sub rdi, rsi
    rdi = v6948;

    // 0x18108b6d2: add r9, rdi
    r9 = v7107;

    // 0x18108b6dd: mov r9, r8
    r9 = v7030;

    // 0x18108b6e0: or r9, rax
    r9 = v7008;

    // 0x18108b6e7: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4923;

    // 0x18108b6ee: sub rbx, r14
    rbx = t63;

    // 0x18108b6fb: lea rax, [rbx + r8]
    rax = t64;

    // 0x18108b703: add r15, rax
    r15 = v6880;

    // 0x18108b706: mov r13, r8
    r13 = v7153;

    // 0x18108b70f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5157;

    // 0x18108b716: add r8, r13
    r8 = t65;

    // 0x18108b71d: sub r12, r8
    r12 = v7179;

    // 0x18108b732: add rax, r8
    rax = v7197;

    // 0x18108b735: sub rbx, rax
    rbx = v7145;

    // 0x18108b738: sub rbx, r15
    rbx = v7231;

    // 0x18108b745: add rbx, r12
    rbx = t66;

    // 0x18108b74c: add r13, qword ptr [rbp - 0x88]
    r13 = t67;

    // 0x18108b753: sub r13, r8
    r13 = v7265;

    // 0x18108b756: add rax, r14
    rax = v7141;

    // 0x18108b759: sub r13, r15
    r13 = v7273;

    // 0x18108b75c: add rax, r15
    rax = v7281;

    // 0x18108b75f: mov r14, rbx
    r14 = v7249;

    // 0x18108b762: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3927;

    // 0x18108b76d: sub r13, r14
    r13 = v7289;

    // 0x18108b770: sub rbx, r14
    rbx = v7249;

    // 0x18108b773: add rax, r14
    rax = v7297;

    // 0x18108b776: mov r12, qword ptr [rbp - 0x28]
    r12 = v4276;

    // 0x18108b77e: sub rbx, r13
    rbx = v7321;

    // 0x18108b781: add rax, r13
    rax = v7329;

    // 0x18108b791: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4206;

    // 0x18108b79c: add r14, rbx
    r14 = v7361;

    // 0x18108b79f: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x18108b7a7: add r10, rdx
    r10 = v7010;

    // 0x18108b7aa: mov rbx, qword ptr [rbp - 8]
    rbx = v6965;

    // 0x18108b7ae: sub rbx, r10
    rbx = v7404;

    // 0x18108b7b1: mov rax, qword ptr [rbp - 0xf8]
    rax = v4949;

    // 0x18108b7b8: sub rax, r11
    rax = t68;

    // 0x18108b7bb: sub rax, rdx
    rax = v7416;

    // 0x18108b7be: mov r10, qword ptr [rbp - 0x100]
    r10 = v4895;

    // 0x18108b7c5: sub r10, r11
    r10 = t69;

    // 0x18108b7c8: sub r10, rdx
    r10 = v7434;

    // 0x18108b7cb: add rdx, r11
    rdx = v6998;

    // 0x18108b7ce: sub rax, rcx
    rax = v7424;

    // 0x18108b7d1: sub rbx, rcx
    rbx = v7406;

    // 0x18108b7d4: sub r10, rcx
    r10 = v7442;

    // 0x18108b7d7: add rdx, rcx
    rdx = v7450;

    // 0x18108b7df: sub rbx, rax
    rbx = v7466;

    // 0x18108b7e2: sub r10, rax
    r10 = v7474;

    // 0x18108b7e5: add rdx, rax
    rdx = v7482;

    // 0x18108b7e8: mov rax, rbx
    rax = v7494;

    // 0x18108b7ef: sub r10, rax
    r10 = v7502;

    // 0x18108b7f2: sub rbx, rax
    rbx = v7494;

    // 0x18108b7f5: add rdx, rax
    rdx = v7510;

    // 0x18108b7fc: sub rbx, r10
    rbx = v7532;

    // 0x18108b7ff: add rdx, r10
    rdx = v7540;

    // 0x18108b802: mov r12, r13
    r12 = v7369;

    // 0x18108b809: add rdx, rbx
    rdx = v7560;

    // 0x18108b813: mov r15, r8
    r15 = v7383;

    // 0x18108b820: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6898;

    // 0x18108b827: mov rax, qword ptr [rbp - 0xc0]
    rax = v2796;

    // 0x18108b82e: mov r10, rax
    r10 = v7607;

    // 0x18108b834: mov rdx, rax
    rdx = v7611;

    // 0x18108b844: mov r11, qword ptr [rbp - 0x20]
    r11 = v5881;

    // 0x18108b848: mov r14, qword ptr [rbp - 0x68]
    r14 = v7052;

    // 0x18108b84c: or r14, r11
    r14 = v7631;

    // 0x18108b861: add rax, rcx
    rax = v7599;

    // 0x18108b864: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4988;

    // 0x18108b86e: mov r13, qword ptr [rbp - 0x110]
    r13 = v4975;

    // 0x18108b875: sub r13, rcx
    r13 = t70;

    // 0x18108b87f: add rcx, r11
    rcx = v7662;

    // 0x18108b882: sub r10, r11
    r10 = v7683;

    // 0x18108b885: sub r13, r11
    r13 = v7671;

    // 0x18108b88c: add rcx, r9
    rcx = v7691;

    // 0x18108b88f: sub r13, r9
    r13 = v7707;

    // 0x18108b892: sub r10, r9
    r10 = v7699;

    // 0x18108b895: mov r8, qword ptr [rbp - 0x120]
    r8 = v4258;

    // 0x18108b8a0: add rcx, r8
    rcx = v7719;

    // 0x18108b8a3: sub r10, r8
    r10 = v7735;

    // 0x18108b8a6: sub r13, r8
    r13 = v7727;

    // 0x18108b8a9: mov r9, qword ptr [rbp - 0x28]
    r9 = v4276;

    // 0x18108b8b1: add rcx, r10
    rcx = v7749;

    // 0x18108b8b4: sub r13, r10
    r13 = v7765;

    // 0x18108b8bb: add r13, rcx
    r13 = v7779;

    // 0x18108b8c5: mov rcx, rdx
    rcx = v7660;

    // 0x18108b8c8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6942;

    // 0x18108b8d3: add rcx, rdx
    rcx = v7820;

    // 0x18108b8dd: mov r8, qword ptr [rbp - 0x70]
    r8 = v7070;

    // 0x18108b8e1: add r8, qword ptr [rbp - 0x10]
    r8 = v6825;

    // 0x18108b8e5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3822;

    // 0x18108b8ec: add rdx, r8
    rdx = v7863;

    // 0x18108b8ef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4289;

    // 0x18108b8f6: or rcx, r12
    rcx = v7568;

    // 0x18108b900: add r8, rdx
    r8 = v7865;

    // 0x18108b911: mov rax, qword ptr [rbp - 0x128]
    rax = v4339;

    // 0x18108b91f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6042;

    // 0x18108b926: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6155;

    // 0x18108b93d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3927;

    // 0x18108b948: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6271;

    // 0x18108b94f: sub rcx, rdx
    rcx = t71;

    // 0x18108b952: sub rcx, rax
    rcx = v7967;

    // 0x18108b955: mov r8, rcx
    r8 = v7975;

    // 0x18108b962: add rcx, r8
    rcx = t72;

    // 0x18108b969: add rdx, rax
    rdx = v7995;

    // 0x18108b97d: add rax, rcx
    rax = v8013;

    // 0x18108b987: add rbx, qword ptr [rbp - 0x118]
    rbx = v4910;

    // 0x18108b98e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7117;

    // 0x18108b992: sub rdi, rdx
    rdi = v7099;

    // 0x18108b99f: add rax, rdi
    rax = v8062;

    // 0x18108b9a7: sub rdi, rax
    rdi = v8054;

    // 0x18108b9b4: add rcx, rdi
    rcx = v8084;

    // 0x18108b9bb: sub rdi, rcx
    rdi = v8076;

    // 0x18108b9c8: add r8, rdi
    r8 = v8106;

    // 0x18108b9cf: sub rdi, r8
    rdi = v8098;

    // 0x18108b9dc: add r9, rdi
    r9 = v8128;

    // 0x18108b9e3: add rsi, rbx
    rsi = v8044;

    // 0x18108b9e6: add rsi, rdx
    rsi = v8142;

    // 0x18108b9e9: add rsi, rax
    rsi = v8150;

    // 0x18108b9ec: add rsi, rcx
    rsi = v8158;

    // 0x18108b9ef: add rsi, r8
    rsi = v8166;

    // 0x18108b9f2: add rsi, r9
    rsi = v8174;

    // 0x18108ba09: mov r12, r15
    r12 = v7593;

    // 0x18108ba13: pop rbp
    rbp = v2057;

    // 0x1803aa8af: mov rsp, r12
    rsp = v8208;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6753;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7375;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7574;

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
    r9 = v7799;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7834;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7894;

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
    rax = v7652;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7924;

    // 0x18012540a: mov rdi, r8
    rdi = v8242;

    // 0x18012540d: mov rsi, rcx
    rsi = v8250;

    // 0x18012541a: mov r10, r8
    r10 = v8242;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v8402;

    // 0x180125428: mov rcx, r10
    rcx = v8402;

    // 0x180125432: mov r8, rdx
    r8 = v8252;

    // 0x180125435: xor rbx, r10
    rbx = v8424;

    // 0x18012543c: xor rbx, rdi
    rbx = v8440;

    // 0x180125443: or r8, r9
    r8 = 0x600000000400;

    // 0x18012545e: xor rcx, rdi
    rcx = v8471;

    // 0x180125461: xor rcx, rax
    rcx = v8473;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v8493;

    // 0x18012547c: mov rdx, rsi
    rdx = v8396;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t73;
    *(uint8_t*)0x7fff001fee4e = t74;
    *(uint8_t*)0x7fff001fee4d = t75;
    *(uint8_t*)0x7fff001fee4c = t76;
    *(uint8_t*)0x7fff001fee4b = t77;
    *(uint8_t*)0x7fff001fee4a = t78;
    *(uint8_t*)0x7fff001fee49 = t79;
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
    *(uint8_t*)0x7fff001fee7f = t80;
    *(uint8_t*)0x7fff001fee7e = t81;
    *(uint8_t*)0x7fff001fee7d = t82;
    *(uint8_t*)0x7fff001fee7c = t83;
    *(uint8_t*)0x7fff001fee7b = t84;
    *(uint8_t*)0x7fff001fee7a = t85;
    *(uint8_t*)0x7fff001fee79 = t86;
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
    *(uint8_t*)0x7fff001fee27 = t87;
    *(uint8_t*)0x7fff001fee26 = t88;
    *(uint8_t*)0x7fff001fee25 = t89;
    *(uint8_t*)0x7fff001fee24 = t90;
    *(uint8_t*)0x7fff001fee23 = t91;
    *(uint8_t*)0x7fff001fee22 = t92;
    *(uint8_t*)0x7fff001fee21 = t93;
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
    *(uint8_t*)0x7fff001feebf = t94;
    *(uint8_t*)0x7fff001feebe = t95;
    *(uint8_t*)0x7fff001feebd = t96;
    *(uint8_t*)0x7fff001feebc = t97;
    *(uint8_t*)0x7fff001feebb = t98;
    *(uint8_t*)0x7fff001feeba = t99;
    *(uint8_t*)0x7fff001feeb9 = t100;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t101;
    *(uint8_t*)0x7fff001feec6 = t102;
    *(uint8_t*)0x7fff001feec5 = t103;
    *(uint8_t*)0x7fff001feec4 = t104;
    *(uint8_t*)0x7fff001feec3 = t105;
    *(uint8_t*)0x7fff001feec2 = t106;
    *(uint8_t*)0x7fff001feec1 = t107;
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
    *(uint8_t*)0x7fff001feee7 = t108;
    *(uint8_t*)0x7fff001feee6 = t109;
    *(uint8_t*)0x7fff001feee5 = t110;
    *(uint8_t*)0x7fff001feee4 = t111;
    *(uint8_t*)0x7fff001feee3 = t112;
    *(uint8_t*)0x7fff001feee2 = t113;
    *(uint8_t*)0x7fff001feee1 = t114;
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
    *(uint8_t*)0x7fff001feeff = t115;
    *(uint8_t*)0x7fff001feefe = t116;
    *(uint8_t*)0x7fff001feefd = t117;
    *(uint8_t*)0x7fff001feefc = t118;
    *(uint8_t*)0x7fff001feefb = t119;
    *(uint8_t*)0x7fff001feefa = t120;
    *(uint8_t*)0x7fff001feef9 = t121;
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
    *(uint8_t*)0x7fff001fef0f = t122;
    *(uint8_t*)0x7fff001fef0e = t123;
    *(uint8_t*)0x7fff001fef0d = t124;
    *(uint8_t*)0x7fff001fef0c = t125;
    *(uint8_t*)0x7fff001fef0b = t126;
    *(uint8_t*)0x7fff001fef0a = t127;
    *(uint8_t*)0x7fff001fef09 = t128;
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
    *(uint8_t*)0x7fff001fef37 = t129;
    *(uint8_t*)0x7fff001fef36 = t130;
    *(uint8_t*)0x7fff001fef35 = t131;
    *(uint8_t*)0x7fff001fef34 = t132;
    *(uint8_t*)0x7fff001fef33 = t133;
    *(uint8_t*)0x7fff001fef32 = t134;
    *(uint8_t*)0x7fff001fef31 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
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
    *(uint8_t*)0x7fff001fef7f = t143;
    *(uint8_t*)0x7fff001fef7e = t144;
    *(uint8_t*)0x7fff001fef7d = t145;
    *(uint8_t*)0x7fff001fef7c = t146;
    *(uint8_t*)0x7fff001fef7b = t147;
    *(uint8_t*)0x7fff001fef7a = t148;
    *(uint8_t*)0x7fff001fef79 = t149;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t150;
    *(uint8_t*)0x7fff001fefbe = t151;
    *(uint8_t*)0x7fff001fefbd = t152;
    *(uint8_t*)0x7fff001fefbc = t153;
    *(uint8_t*)0x7fff001fefbb = t154;
    *(uint8_t*)0x7fff001fefba = t155;
    *(uint8_t*)0x7fff001fefb9 = t156;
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

    // 0x180402381: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814b25da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814b25eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18108a949: push rbp
    *(uint8_t*)0x7fff001fee37 = t150;
    *(uint8_t*)0x7fff001fee36 = t151;
    *(uint8_t*)0x7fff001fee35 = t152;
    *(uint8_t*)0x7fff001fee34 = t153;
    *(uint8_t*)0x7fff001fee33 = t154;
    *(uint8_t*)0x7fff001fee32 = t155;
    *(uint8_t*)0x7fff001fee31 = t156;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18108a971: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x18108a98e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf1b5285409e8dd53;

    // 0x18108a994: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2839;

    // 0x18108a9a4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf1b5285409e8dd54;

    // 0x18108a9aa: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2869;

    // 0x18108a9de: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x95ed5f3ffbfd2e1e;

    // 0x18108a9eb: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x18108a9f2: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2947;

    // 0x18108aa1c: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3014;

    // 0x18108aa2f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4d106a7fe118f392;

    // 0x18108aa35: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x18108aaba: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3210;

    // 0x18108aaff: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3161;

    // 0x18108ab15: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3316;

    // 0x18108ab1f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3334;

    // 0x18108ab64: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbf09cbeead2fd7a0;

    // 0x18108ab6a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3433;

    // 0x18108ab71: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3446;

    // 0x18108abe6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x18108ac2e: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3571;

    // 0x18108ac3f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2996;

    // 0x18108ac99: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7466bd8ea47336d2;

    // 0x18108acc0: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3712;

    // 0x18108acd9: mov ecx, esi
    *(bytes<0>*)<sym> = t157;

    // 0x18108acff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3927;

    // 0x18108ad0d: mov ecx, esi
    *(bytes<0>*)<sym> = t158;

    // 0x18108ad26: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t159;
    *(uint8_t*)0x7fff001fed6e = t160;
    *(uint8_t*)0x7fff001fed6d = t161;
    *(uint8_t*)0x7fff001fed6c = t162;
    *(uint8_t*)0x7fff001fed6b = t163;
    *(uint8_t*)0x7fff001fed6a = t164;
    *(uint8_t*)0x7fff001fed69 = t165;
    *(uint64_t*)0x7fff001fed68 = v3822;

    // 0x18108ad50: mov ecx, esi
    *(bytes<0>*)<sym> = t166;

    // 0x18108ad6c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t167;
    *(uint8_t*)0x7fff001fedc6 = t168;
    *(uint8_t*)0x7fff001fedc5 = t169;
    *(uint8_t*)0x7fff001fedc4 = t170;
    *(uint8_t*)0x7fff001fedc3 = t171;
    *(uint8_t*)0x7fff001fedc2 = t172;
    *(uint8_t*)0x7fff001fedc1 = t173;
    *(uint64_t*)0x7fff001fedc0 = v4023;

    // 0x18108adb1: mov ecx, esi
    *(bytes<0>*)<sym> = t174;

    // 0x18108adcd: cmp r15, rcx
    *(bytes<0>*)<sym> = t175;

    // 0x18108addf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4206;

    // 0x18108adf6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4245;

    // 0x18108adfd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4258;

    // 0x18108ae07: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4276;

    // 0x18108ae0e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4289;

    // 0x18108ae42: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4339;

    // 0x18108ae7d: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18108ae89: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108aeab: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18108aeb0: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108aee1: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af14: cmp r13d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af2d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af56: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108af8d: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x18108afa3: cmp ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108afbc: cmp dword ptr [rbp - 0x38], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108afc6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xe1;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0x6e;
    *(uint8_t*)0x7fff001fedfc = 0xf;
    *(uint8_t*)0x7fff001fedfb = 0xe1;
    *(uint8_t*)0x7fff001fedfa = 0x22;
    *(uint8_t*)0x7fff001fedf9 = 0x6f;
    *(uint64_t*)0x7fff001fedf8 = v4882;

    // 0x18108afce: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t176;
    *(uint8_t*)0x7fff001fed36 = t177;
    *(uint8_t*)0x7fff001fed35 = t178;
    *(uint8_t*)0x7fff001fed34 = t179;
    *(uint8_t*)0x7fff001fed33 = t180;
    *(uint8_t*)0x7fff001fed32 = t181;
    *(uint8_t*)0x7fff001fed31 = t182;
    *(uint64_t*)0x7fff001fed30 = v4895;

    // 0x18108afdd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v4910;

    // 0x18108afe8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t183;
    *(uint8_t*)0x7fff001fed2e = t184;
    *(uint8_t*)0x7fff001fed2d = t185;
    *(uint8_t*)0x7fff001fed2c = t186;
    *(uint8_t*)0x7fff001fed2b = t187;
    *(uint8_t*)0x7fff001fed2a = t188;
    *(uint8_t*)0x7fff001fed29 = t189;
    *(uint64_t*)0x7fff001fed28 = v4923;

    // 0x18108aff6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t190;
    *(uint8_t*)0x7fff001fee2e = t191;
    *(uint8_t*)0x7fff001fee2d = t192;
    *(uint8_t*)0x7fff001fee2c = t193;
    *(uint8_t*)0x7fff001fee2b = t194;
    *(uint8_t*)0x7fff001fee2a = t195;
    *(uint8_t*)0x7fff001fee29 = t196;
    *(uint64_t*)0x7fff001fee28 = v4936;

    // 0x18108b001: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t197;
    *(uint8_t*)0x7fff001fed3e = t198;
    *(uint8_t*)0x7fff001fed3d = t199;
    *(uint8_t*)0x7fff001fed3c = t200;
    *(uint8_t*)0x7fff001fed3b = t201;
    *(uint8_t*)0x7fff001fed3a = t202;
    *(uint8_t*)0x7fff001fed39 = t203;
    *(uint64_t*)0x7fff001fed38 = v4949;

    // 0x18108b00f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t204;
    *(uint8_t*)0x7fff001fed46 = t205;
    *(uint8_t*)0x7fff001fed45 = t206;
    *(uint8_t*)0x7fff001fed44 = t207;
    *(uint8_t*)0x7fff001fed43 = t208;
    *(uint8_t*)0x7fff001fed42 = t209;
    *(uint8_t*)0x7fff001fed41 = t210;
    *(uint64_t*)0x7fff001fed40 = v4962;

    // 0x18108b01d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t211;
    *(uint8_t*)0x7fff001fed26 = t212;
    *(uint8_t*)0x7fff001fed25 = t213;
    *(uint8_t*)0x7fff001fed24 = t214;
    *(uint8_t*)0x7fff001fed23 = t215;
    *(uint8_t*)0x7fff001fed22 = t216;
    *(uint8_t*)0x7fff001fed21 = t217;
    *(uint64_t*)0x7fff001fed20 = v4975;

    // 0x18108b02b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4988;

    // 0x18108b04b: mov qword ptr [r8 + rax], r12
    *(uint64_t*)0x7fff001fedd8 = v4354;

    // 0x18108b04f: mov qword ptr [rsi + rax], r12
    *(uint64_t*)0x7fff001fedd8 = v4354;

    // 0x18108b053: mov qword ptr [r14 + rax], r12
    *(uint64_t*)0x7fff001fedd8 = v4354;

    // 0x18108b08b: mov word ptr [rdx + r8], ax
    *(uint16_t*)0x7fff001fedd8 = 0x3f2f;

    // 0x18108b0ca: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t218;
    *(uint8_t*)0x7fff001fed8e = t219;
    *(uint8_t*)0x7fff001fed8d = t220;
    *(uint8_t*)0x7fff001fed8c = t221;
    *(uint8_t*)0x7fff001fed8b = t222;
    *(uint8_t*)0x7fff001fed8a = t223;
    *(uint8_t*)0x7fff001fed89 = t224;
    *(uint64_t*)0x7fff001fed88 = v5157;

    // 0x18108b0fe: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5236;

    // 0x18108b14f: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18108b16c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108b184: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108b2e0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x19a9dab8f3820782;

    // 0x18108b2f4: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5881;

    // 0x18108b305: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5907;

    // 0x18108b374: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6013;

    // 0x18108b386: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x3f;
    *(uint8_t*)0x7fff001fed86 = 0xab;
    *(uint8_t*)0x7fff001fed85 = 0x3c;
    *(uint8_t*)0x7fff001fed84 = 0x4;
    *(uint8_t*)0x7fff001fed83 = 0x6b;
    *(uint8_t*)0x7fff001fed82 = 0x1;
    *(uint8_t*)0x7fff001fed81 = 0x76;
    *(uint64_t*)0x7fff001fed80 = v6042;

    // 0x18108b3de: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xe6;
    *(uint8_t*)0x7fff001fed96 = 0x6d;
    *(uint8_t*)0x7fff001fed95 = 0x2e;
    *(uint8_t*)0x7fff001fed94 = 0x81;
    *(uint8_t*)0x7fff001fed93 = 0x6;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0x2e;
    *(uint64_t*)0x7fff001fed90 = v6155;

    // 0x18108b435: mov ecx, eax
    *(bytes<0>*)<sym> = t225;

    // 0x18108b445: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t226;
    *(uint8_t*)0x7fff001fed9e = t227;
    *(uint8_t*)0x7fff001fed9d = t228;
    *(uint8_t*)0x7fff001fed9c = t229;
    *(uint8_t*)0x7fff001fed9b = t230;
    *(uint8_t*)0x7fff001fed9a = t231;
    *(uint8_t*)0x7fff001fed99 = t232;
    *(uint64_t*)0x7fff001fed98 = v6271;

    // 0x18108b4b1: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0xf1;
    *(uint8_t*)0x7fff001feda6 = 0x7a;
    *(uint8_t*)0x7fff001feda5 = 0x2d;
    *(uint8_t*)0x7fff001feda4 = 0x9f;
    *(uint8_t*)0x7fff001feda3 = 0x3;
    *(uint8_t*)0x7fff001feda2 = 0x74;
    *(uint8_t*)0x7fff001feda1 = 0xad;
    *(uint64_t*)0x7fff001feda0 = v6397;

    // 0x18108b4da: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6437;

    // 0x18108b53f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t233;
    *(uint8_t*)0x7fff001fedae = t234;
    *(uint8_t*)0x7fff001fedad = t235;
    *(uint8_t*)0x7fff001fedac = t236;
    *(uint8_t*)0x7fff001fedab = t237;
    *(uint8_t*)0x7fff001fedaa = t238;
    *(uint8_t*)0x7fff001feda9 = t239;
    *(uint64_t*)0x7fff001feda8 = v6575;

    // 0x18108b59b: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0xf1;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0x2d;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x3;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0xad;
    *(uint64_t*)0x7fff001fee40 = v6397;

    // 0x18108b59e: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6753;

    // 0x18108b5d4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6825;

    // 0x18108b62a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xfc;
    *(uint8_t*)0x7fff001fedb6 = 0xc6;
    *(uint8_t*)0x7fff001fedb5 = 0x5a;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0xb7;
    *(uint8_t*)0x7fff001fedb2 = 0x28;
    *(uint8_t*)0x7fff001fedb1 = 0x9d;
    *(uint64_t*)0x7fff001fedb0 = v6898;

    // 0x18108b659: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6942;

    // 0x18108b660: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t240;
    *(uint8_t*)0x7fff001fee2e = t241;
    *(uint8_t*)0x7fff001fee2d = t242;
    *(uint8_t*)0x7fff001fee2c = t243;
    *(uint8_t*)0x7fff001fee2b = t244;
    *(uint8_t*)0x7fff001fee2a = t245;
    *(uint8_t*)0x7fff001fee29 = t246;
    *(uint64_t*)0x7fff001fee28 = v6965;

    // 0x18108b6a8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7052;

    // 0x18108b6b0: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7070;

    // 0x18108b6d9: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7117;

    // 0x18108b7a3: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v7375;

    // 0x18108b80c: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7574;

    // 0x18108b8be: mov qword ptr [r15 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v7799;

    // 0x18108b8d6: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7834;

    // 0x18108b903: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
    *(uint64_t*)0x7fff001fef60 = v7894;

    // 0x18108b90a: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v7652;

    // 0x18108b918: mov qword ptr [r15 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7924;

    // 0x18108b980: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8025;

    // 0x1803aa8b2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa8b7;

    // 0x1803aa8bf: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa8c4;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t254;
    *(uint8_t*)0x7fff001feff6 = t255;
    *(uint8_t*)0x7fff001feff5 = t256;
    *(uint8_t*)0x7fff001feff4 = t257;
    *(uint8_t*)0x7fff001feff3 = t258;
    *(uint8_t*)0x7fff001feff2 = t259;
    *(uint8_t*)0x7fff001feff1 = t260;
    *(uint64_t*)0x7fff001feff0 = v8258;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t261;
    *(uint8_t*)0x7fff001fefee = t262;
    *(uint8_t*)0x7fff001fefed = t263;
    *(uint8_t*)0x7fff001fefec = t264;
    *(uint8_t*)0x7fff001fefeb = t265;
    *(uint8_t*)0x7fff001fefea = t266;
    *(uint8_t*)0x7fff001fefe9 = t267;
    *(uint64_t*)0x7fff001fefe8 = v8262;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t268;
    *(uint8_t*)0x7fff001fefe6 = t269;
    *(uint8_t*)0x7fff001fefe5 = t270;
    *(uint8_t*)0x7fff001fefe4 = t271;
    *(uint8_t*)0x7fff001fefe3 = t272;
    *(uint8_t*)0x7fff001fefe2 = t273;
    *(uint8_t*)0x7fff001fefe1 = t274;
    *(uint64_t*)0x7fff001fefe0 = v8278;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t275;
    *(uint8_t*)0x7fff001fefde = t276;
    *(uint8_t*)0x7fff001fefdd = t277;
    *(uint8_t*)0x7fff001fefdc = t278;
    *(uint8_t*)0x7fff001fefdb = t279;
    *(uint8_t*)0x7fff001fefda = t280;
    *(uint8_t*)0x7fff001fefd9 = t281;
    *(uint64_t*)0x7fff001fefd8 = v8236;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t282;
    *(uint8_t*)0x7fff001fefd6 = t283;
    *(uint8_t*)0x7fff001fefd5 = t284;
    *(uint8_t*)0x7fff001fefd4 = t285;
    *(uint8_t*)0x7fff001fefd3 = t286;
    *(uint8_t*)0x7fff001fefd2 = t287;
    *(uint8_t*)0x7fff001fefd1 = t288;
    *(uint64_t*)0x7fff001fefd0 = v8292;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t289;
    *(uint8_t*)0x7fff001fefce = t290;
    *(uint8_t*)0x7fff001fefcd = t291;
    *(uint8_t*)0x7fff001fefcc = t292;
    *(uint8_t*)0x7fff001fefcb = t293;
    *(uint8_t*)0x7fff001fefca = t294;
    *(uint8_t*)0x7fff001fefc9 = t295;
    *(uint64_t*)0x7fff001fefc8 = v8270;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a6c0b: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
