# Devirtualized pseudocode — chain driver_1403be6f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be6f9` |
| seed | `0x597746c2ca3ab6ca` |
| insns_emulated | `4000` |
| expected_insns | `945` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bc182` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 6984 |
| stmts after lifting | 7889 |
| constant-only writes before fold | 7185 |
| constant-only writes after fold  | 7185 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6596 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bc184
```

## CSE common sub-expressions

```
    t1 = (v3366 ^ v3364)
    t2 = (v3370 * v3364)
    t3 = (v3381 >> 0x3c)
    t4 = (v3390 >> 0x20)
    t5 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
    t6 = (v3408 ^ v3406)
    t7 = (v3410 * v3406)
    t8 = (v3421 >> 0x3c)
    t9 = (v3430 >> 0x20)
   t10 = (v3432 >> (zext<64>(extract<7:0>(v3423)) & 0x3f))
   t11 = (v3399 ^ v3377)
   t12 = (v3446 * v3364)
   t13 = (v3439 ^ v3417)
   t14 = (v3457 * v3406)
   t15 = (v3464 ^ v3453)
   t16 = (v3475 ^ v3468)
   t17 = (v3508 ^ v3495)
   t18 = (v3510 * v3495)
   t19 = (v3521 >> 0x3c)
   t20 = (v3530 >> 0x20)
   t21 = (v3532 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t22 = (v3539 ^ v3517)
   t23 = (v3546 * v3495)
   t24 = (v3553 ^ v3453)
   t25 = (v3575 ^ v3568)
   t26 = (v3597 ^ v3595)
   t27 = (v3599 * v3595)
   t28 = (v3610 >> 0x3c)
   t29 = (v3619 >> 0x20)
   t30 = (v3621 >> (zext<64>(extract<7:0>(v3612)) & 0x3f))
   t31 = (v3628 ^ v3606)
   t32 = (v3635 * v3595)
   t33 = (v3642 ^ v3453)
   t34 = (v3653 ^ v3646)
   t35 = concat(0x0, ((v3667 == 1) ? 0x1 : 0x0))
   t36 = (v3686 ^ v3684)
   t37 = (v3690 * v3684)
   t38 = (v3701 >> 0x3c)
   t39 = (v3710 >> 0x20)
   t40 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t41 = (v3728 ^ v3726)
   t42 = (v3730 * v3726)
   t43 = (v3741 >> 0x3c)
   t44 = (v3750 >> 0x20)
   t45 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t46 = (v3719 ^ v3697)
   t47 = (v3766 * v3684)
   t48 = (v3759 ^ v3737)
   t49 = (v3777 * v3726)
   t50 = (v3784 ^ v3773)
   t51 = (v3795 ^ v3788)
   t52 = (v3817 ^ v3804)
   t53 = (v3819 * v3804)
   t54 = (v3830 >> 0x3c)
   t55 = (v3839 >> 0x20)
   t56 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t57 = (v3848 ^ v3826)
   t58 = (v3855 * v3804)
   t59 = (v3862 ^ v3773)
   t60 = (v3884 ^ v3866)
   t61 = (v3886 | v3797)
   t62 = concat(extract<63:8>(v3797), ((v3907 == 1) ? 0x1 : 0x0))
   t63 = (v3913 ^ v3911)
   t64 = (v3915 * v3911)
   t65 = (v3926 >> 0x3c)
   t66 = (v3935 >> 0x20)
   t67 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t68 = (v3944 ^ v3922)
   t69 = (v3951 * v3911)
   t70 = concat(extract<63:8>(v3797), 0x0)
   t71 = (v3958 ^ v3773)
   t72 = concat(0x0, ((v3984 == 1) ? 0x1 : 0x0))
   t73 = (v4014 + v2050)
   t74 = (v3662 | v3477)
   t75 = (v4083 | v3577)
   t76 = concat(extract<63:8>(v4090), ((v4095 == 0) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v4090), (((v4095 == 0) ? 0x1 : 0x0) | 0x1))
   t78 = concat(extract<63:8>(v4090), ((((v4095 == 0) ? 0x1 : 0x0) | 0x1) & 0x7d))
   t79 = zext<?>(v4116)
   t80 = (v4126 * v4119)
   t81 = (v4132 + v4128)
   t82 = (v4134 * 0x600000000400)
   t83 = (v6044 | v3477)
   t84 = concat(extract<63:8>(v6046), ((v6051 == 1) ? 0x1 : 0x0))
   t85 = (v6066 ^ v6064)
   t86 = (v6068 * v6064)
   t87 = (v6079 >> 0x3c)
   t88 = (v6088 >> 0x20)
   t89 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
   t90 = (v6097 ^ v6075)
   t91 = (v6113 * v6064)
   t92 = (v6120 ^ v3453)
   t93 = (v6155 + v6147)
   t94 = (v6181 ^ v6179)
   t95 = (v6183 * v6179)
   t96 = (v6194 >> 0x3c)
   t97 = (v6203 >> 0x20)
   t98 = (v6205 >> (zext<64>(extract<7:0>(v6196)) & 0x3f))
   t99 = (v6212 ^ v6190)
  t100 = (v6229 * v6179)
  t101 = (v6236 ^ v3773)
  t102 = (v6295 + v6287)
  t103 = (v6372 - v6374)
  t104 = (v6401 - v6408)
  t105 = (v6426 + v6416)
  t106 = (v6460 - v6424)
  t107 = (v6499 + v6491)
  t108 = (v6591 + v4018)
  t109 = (v6695 + v6689)
  t110 = (v6903 + v6901)
  t111 = (v6905 + v6890)
  t112 = (v6890 - v6940)
  t113 = (v6954 + v6946)
  t114 = (v6983 - v6940)
  t115 = (v7003 + v6884)
  t116 = (v7021 + v7013)
  t117 = (v6240 - v7070)
  t118 = (v7182 + v7174)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v3477)
  t204 = extract<55:48>(v3477)
  t205 = extract<47:40>(v3477)
  t206 = extract<39:32>(v3477)
  t207 = extract<31:24>(v3477)
  t208 = extract<23:16>(v3477)
  t209 = extract<15:8>(v3477)
  t210 = extract<63:56>(v3368)
  t211 = extract<55:48>(v3368)
  t212 = extract<47:40>(v3368)
  t213 = extract<39:32>(v3368)
  t214 = extract<31:24>(v3368)
  t215 = extract<23:16>(v3368)
  t216 = extract<15:8>(v3368)
  t217 = extract<63:56>(v3453)
  t218 = extract<55:48>(v3453)
  t219 = extract<47:40>(v3453)
  t220 = extract<39:32>(v3453)
  t221 = extract<31:24>(v3453)
  t222 = extract<23:16>(v3453)
  t223 = extract<15:8>(v3453)
  t224 = extract<63:56>(v3577)
  t225 = extract<55:48>(v3577)
  t226 = extract<47:40>(v3577)
  t227 = extract<39:32>(v3577)
  t228 = extract<31:24>(v3577)
  t229 = extract<23:16>(v3577)
  t230 = extract<15:8>(v3577)
  t231 = extract<63:56>(v3688)
  t232 = extract<55:48>(v3688)
  t233 = extract<47:40>(v3688)
  t234 = extract<39:32>(v3688)
  t235 = extract<31:24>(v3688)
  t236 = extract<23:16>(v3688)
  t237 = extract<15:8>(v3688)
  t238 = extract<63:56>(v3773)
  t239 = extract<55:48>(v3773)
  t240 = extract<47:40>(v3773)
  t241 = extract<39:32>(v3773)
  t242 = extract<31:24>(v3773)
  t243 = extract<23:16>(v3773)
  t244 = extract<15:8>(v3773)
  t245 = (v3969 - v3976)
  t246 = extract<63:56>(v4018)
  t247 = extract<55:48>(v4018)
  t248 = extract<47:40>(v4018)
  t249 = extract<39:32>(v4018)
  t250 = extract<31:24>(v4018)
  t251 = extract<23:16>(v4018)
  t252 = extract<15:8>(v4018)
  t253 = ((((v4095 == 0) ? 0x1 : 0x0) | 0x1) & 0x7d)
  t254 = zext<?>(v4115)
  t255 = extract<63:56>(v4194)
  t256 = extract<55:48>(v4194)
  t257 = extract<47:40>(v4194)
  t258 = extract<39:32>(v4194)
  t259 = extract<31:24>(v4194)
  t260 = extract<23:16>(v4194)
  t261 = extract<15:8>(v4194)
  t262 = extract<63:56>(v4787)
  t263 = extract<55:48>(v4787)
  t264 = extract<47:40>(v4787)
  t265 = extract<39:32>(v4787)
  t266 = extract<31:24>(v4787)
  t267 = extract<23:16>(v4787)
  t268 = extract<15:8>(v4787)
  t269 = extract<63:56>(v4800)
  t270 = extract<55:48>(v4800)
  t271 = extract<47:40>(v4800)
  t272 = extract<39:32>(v4800)
  t273 = extract<31:24>(v4800)
  t274 = extract<23:16>(v4800)
  t275 = extract<15:8>(v4800)
  t276 = extract<63:56>(v6559)
  t277 = extract<55:48>(v6559)
  t278 = extract<47:40>(v6559)
  t279 = extract<39:32>(v6559)
  t280 = extract<31:24>(v6559)
  t281 = extract<23:16>(v6559)
  t282 = extract<15:8>(v6559)
  t283 = extract<63:56>(v6703)
  t284 = extract<55:48>(v6703)
  t285 = extract<47:40>(v6703)
  t286 = extract<39:32>(v6703)
  t287 = extract<31:24>(v6703)
  t288 = extract<23:16>(v6703)
  t289 = extract<15:8>(v6703)
  t290 = extract<63:56>(v6722)
  t291 = extract<55:48>(v6722)
  t292 = extract<47:40>(v6722)
  t293 = extract<39:32>(v6722)
  t294 = extract<31:24>(v6722)
  t295 = extract<23:16>(v6722)
  t296 = extract<15:8>(v6722)
  t297 = extract<63:56>(v7031)
  t298 = extract<55:48>(v7031)
  t299 = extract<47:40>(v7031)
  t300 = extract<39:32>(v7031)
  t301 = extract<31:24>(v7031)
  t302 = extract<23:16>(v7031)
  t303 = extract<15:8>(v7031)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a5cdd5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142942f90: mov rbp, rsp
    rbp = v2770;

    // 0x142942f9a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142942fa2: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142942faa: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142942ff5: mov rdx, rdi
    rdx = v2792;

    // 0x14294301a: add r10, rdi
    r10 = v2923;

    // 0x142943026: mov r8, r9
    r8 = v2794;

    // 0x14294303a: mov r14, r9
    r14 = v2794;

    // 0x14294303d: mov rax, r9
    rax = v2794;

    // 0x142943047: mov rcx, rbx
    rcx = v2965;

    // 0x142943055: mov r11, r8
    r11 = v2996;

    // 0x14294305c: add r11, rdi
    r11 = v2961;

    // 0x14294305f: mov r10, r11
    r10 = v3009;

    // 0x142943062: add r11, rcx
    r11 = v2989;

    // 0x142943072: add r15, r15
    r15 = v3029;

    // 0x14294307f: add rcx, r11
    rcx = v3044;

    // 0x142943082: mov r9, rcx
    r9 = v3046;

    // 0x142943085: sub rcx, r15
    rcx = v3046;

    // 0x1429430a6: mov r14, rax
    r14 = v2971;

    // 0x1429430d1: mov r14, r11
    r14 = v3019;

    // 0x1429430e4: mov rax, rbx
    rax = v3151;

    // 0x142943139: mov rdx, rsi
    rdx = v2796;

    // 0x142943152: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142943168: mov r9, rcx
    r9 = v3360;

    // 0x14294316b: mov rax, rcx
    rax = v3360;

    // 0x14294316e: xor r9, r8
    r9 = t1;

    // 0x142943171: imul r9, r8
    r9 = t2;

    // 0x142943175: mov rcx, r9
    rcx = v3377;

    // 0x142943178: shr rcx, 0x3c
    rcx = t3;

    // 0x14294317c: mov rsi, r9
    rsi = v3377;

    // 0x14294317f: shr rsi, 0x20
    rsi = t4;

    // 0x142943183: shr rsi, cl
    rsi = t5;

    // 0x142943190: mov r11, rax
    r11 = v3368;

    // 0x142943193: xor r11, r10
    r11 = t6;

    // 0x142943196: imul r11, r10
    r11 = t7;

    // 0x14294319a: mov rcx, r11
    rcx = v3417;

    // 0x14294319d: shr rcx, 0x3c
    rcx = t8;

    // 0x1429431a1: mov r14, r11
    r14 = v3417;

    // 0x1429431a4: shr r14, 0x20
    r14 = t9;

    // 0x1429431a8: shr r14, cl
    r14 = t10;

    // 0x1429431ab: xor rsi, r9
    rsi = t11;

    // 0x1429431ae: imul rsi, r8
    rsi = t12;

    // 0x1429431b2: xor r14, r11
    r14 = t13;

    // 0x1429431b5: imul r14, r10
    r14 = t14;

    // 0x1429431b9: xor r14, rsi
    r14 = t15;

    // 0x1429431c6: xor r13, r14
    r13 = t16;

    // 0x1429431de: mov r9, rax
    r9 = v3368;

    // 0x1429431e1: xor r9, r8
    r9 = t17;

    // 0x1429431e4: imul r9, r8
    r9 = t18;

    // 0x1429431e8: mov rcx, r9
    rcx = v3517;

    // 0x1429431eb: shr rcx, 0x3c
    rcx = t19;

    // 0x1429431ef: mov r10, r9
    r10 = v3517;

    // 0x1429431f2: shr r10, 0x20
    r10 = t20;

    // 0x1429431f6: shr r10, cl
    r10 = t21;

    // 0x1429431f9: xor r10, r9
    r10 = t22;

    // 0x1429431fc: imul r10, r8
    r10 = t23;

    // 0x142943204: xor r10, rsi
    r10 = t24;

    // 0x142943211: xor rbx, r10
    rbx = t25;

    // 0x142943225: mov r9, rax
    r9 = v3368;

    // 0x142943228: xor r9, r8
    r9 = t26;

    // 0x14294322b: imul r9, r8
    r9 = t27;

    // 0x14294322f: mov rcx, r9
    rcx = v3606;

    // 0x142943232: shr rcx, 0x3c
    rcx = t28;

    // 0x142943236: mov r10, r9
    r10 = v3606;

    // 0x142943239: shr r10, 0x20
    r10 = t29;

    // 0x14294323d: shr r10, cl
    r10 = t30;

    // 0x142943240: xor r10, r9
    r10 = t31;

    // 0x142943243: imul r10, r8
    r10 = t32;

    // 0x142943247: xor r10, rsi
    r10 = t33;

    // 0x142943256: xor r8, r10
    r8 = t34;

    // 0x142943259: sete al
    rax = t35;

    // 0x142943260: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14294326f: mov r10, rax
    r10 = v3682;

    // 0x142943272: mov rsi, rax
    rsi = v3682;

    // 0x142943275: xor r10, r9
    r10 = t36;

    // 0x142943278: imul r10, r9
    r10 = t37;

    // 0x14294327c: mov rcx, r10
    rcx = v3697;

    // 0x14294327f: shr rcx, 0x3c
    rcx = t38;

    // 0x142943283: mov rax, r10
    rax = v3697;

    // 0x142943286: shr rax, 0x20
    rax = t39;

    // 0x14294328a: shr rax, cl
    rax = t40;

    // 0x142943297: mov r14, rsi
    r14 = v3688;

    // 0x14294329a: xor r14, r11
    r14 = t41;

    // 0x14294329d: imul r14, r11
    r14 = t42;

    // 0x1429432a1: mov rcx, r14
    rcx = v3737;

    // 0x1429432a4: shr rcx, 0x3c
    rcx = t43;

    // 0x1429432a8: mov r15, r14
    r15 = v3737;

    // 0x1429432ab: shr r15, 0x20
    r15 = t44;

    // 0x1429432af: shr r15, cl
    r15 = t45;

    // 0x1429432b2: xor rax, r10
    rax = t46;

    // 0x1429432b5: imul rax, r9
    rax = t47;

    // 0x1429432b9: xor r15, r14
    r15 = t48;

    // 0x1429432bc: imul r15, r11
    r15 = t49;

    // 0x1429432c0: xor r15, rax
    r15 = t50;

    // 0x1429432cd: xor r10, r15
    r10 = t51;

    // 0x1429432e1: mov r11, rsi
    r11 = v3688;

    // 0x1429432e4: xor r11, r9
    r11 = t52;

    // 0x1429432e7: imul r11, r9
    r11 = t53;

    // 0x1429432eb: mov rcx, r11
    rcx = v3826;

    // 0x1429432ee: shr rcx, 0x3c
    rcx = t54;

    // 0x1429432f2: mov r14, r11
    r14 = v3826;

    // 0x1429432f5: shr r14, 0x20
    r14 = t55;

    // 0x1429432f9: shr r14, cl
    r14 = t56;

    // 0x1429432fc: xor r14, r11
    r14 = t57;

    // 0x1429432ff: imul r14, r9
    r14 = t58;

    // 0x142943303: xor r14, rax
    r14 = t59;

    // 0x142943317: xor rcx, r14
    rcx = t60;

    // 0x142943320: or rcx, r10
    rcx = t61;

    // 0x142943323: sete r10b
    r10 = t62;

    // 0x142943331: mov r14, rsi
    r14 = v3688;

    // 0x142943334: xor r14, r11
    r14 = t63;

    // 0x142943337: imul r14, r11
    r14 = t64;

    // 0x14294333b: mov rcx, r14
    rcx = v3922;

    // 0x14294333e: shr rcx, 0x3c
    rcx = t65;

    // 0x142943342: mov r15, r14
    r15 = v3922;

    // 0x142943345: shr r15, 0x20
    r15 = t66;

    // 0x142943349: shr r15, cl
    r15 = t67;

    // 0x14294334c: xor r15, r14
    r15 = t68;

    // 0x14294334f: imul r15, r11
    r15 = t69;

    // 0x142943353: and r10b, dil
    r10 = t70;

    // 0x142943356: xor r15, rax
    r15 = t71;

    // 0x14294336b: sete al
    rax = t72;

    // 0x142943378: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14294338e: add r10, qword ptr [r12 + 0x30]
    r10 = t73;

    // 0x1429433a2: mov r9, rax
    r9 = v3992;

    // 0x1429433a5: or r9, rcx
    r9 = v4037;

    // 0x1429433b8: or r8, r13
    r8 = t74;

    // 0x1429433bb: or r8, rbx
    r8 = t75;

    // 0x1429433be: setne r8b
    r8 = t76;

    // 0x1429433c2: or r8b, al
    r8 = t77;

    // 0x1429433c7: and r8b, cl
    r8 = t78;

    // 0x1429433ca: movzx ecx, r8b
    rcx = t79;

    // 0x1429433ce: or rcx, r9
    rcx = v4117;

    // 0x1429433db: imul r8, rcx
    r8 = t80;

    // 0x1429433e9: add rax, r8
    rax = t81;

    // 0x1429433f9: mov r8, rsi
    r8 = v4010;

    // 0x1429433fc: mov r9, rsi
    r9 = v4010;

    // 0x14294341d: imul rax, qword ptr [r12 + 0x48]
    rax = t82;

    // 0x14294342a: mov r14, qword ptr [rbp - 8]
    r14 = v2854;

    // 0x14294344b: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x14294344f: mov r8, r10
    r8 = v4245;

    // 0x142943465: sub r8, rcx
    r8 = v4266;

    // 0x142943479: add rsi, rcx
    rsi = v4211;

    // 0x14294347c: mov rax, r12
    rax = v2673;

    // 0x142943489: mov r8, rdx
    r8 = v3329;

    // 0x142943493: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2882;

    // 0x1429434a7: lea rdx, [rsi + rbp]
    rdx = v2782;

    // 0x1429434c0: imul rcx, rdi
    rcx = v4340;

    // 0x1429434f5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2971;

    // 0x1429434f9: mov r9, rbx
    r9 = v4439;

    // 0x1429434fc: xor r9, r8
    r9 = v4437;

    // 0x142943503: mov rcx, r9
    rcx = v4450;

    // 0x14294350a: mov rdi, r9
    rdi = v4450;

    // 0x14294351e: mov r11, rbx
    r11 = v4439;

    // 0x142943521: mov r15, rbx
    r15 = v4439;

    // 0x142943524: xor r11, r10
    r11 = v4479;

    // 0x14294352b: mov rcx, r11
    rcx = v4492;

    // 0x142943532: mov rbx, r11
    rbx = v4492;

    // 0x142943554: mov r9, r15
    r9 = v4483;

    // 0x142943557: xor r9, r8
    r9 = v4543;

    // 0x14294355e: mov rcx, r9
    rcx = v4554;

    // 0x142943565: mov r10, r9
    r10 = v4554;

    // 0x142943583: mov r9, r15
    r9 = v4483;

    // 0x142943586: xor r9, r8
    r9 = v4601;

    // 0x14294358d: mov rcx, r9
    rcx = v4612;

    // 0x142943594: mov r11, r9
    r11 = v4612;

    // 0x1429435c2: mov r8, rbx
    r8 = v4539;

    // 0x1429435f0: mov r10, r15
    r10 = v4483;

    // 0x1429435f3: xor r10, r9
    r10 = v4723;

    // 0x1429435fa: mov rcx, r10
    rcx = v4734;

    // 0x142943601: mov r11, r10
    r11 = v4734;

    // 0x14294360f: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142943616: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142943621: mov rax, qword ptr [rax + 0xf8]
    rax = v2053;

    // 0x142943639: mov rax, qword ptr [rbp - 0x80]
    rax = v3309;

    // 0x14294363d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2931;

    // 0x142943661: mov r10, rcx
    r10 = v4865;

    // 0x14294366e: mov r9, r15
    r9 = v4483;

    // 0x142943671: xor r9, rax
    r9 = v4869;

    // 0x142943678: mov rcx, r9
    rcx = v4880;

    // 0x14294367f: mov rdi, r9
    rdi = v4880;

    // 0x1429436a5: mov rsi, r15
    rsi = v4483;

    // 0x1429436a8: xor rsi, rdx
    rsi = v4940;

    // 0x1429436af: mov rcx, rsi
    rcx = v4951;

    // 0x1429436b6: mov rax, rsi
    rax = v4951;

    // 0x1429436d4: mov rsi, r15
    rsi = v4483;

    // 0x1429436d7: xor rsi, rdx
    rsi = v4998;

    // 0x1429436de: mov rcx, rsi
    rcx = v5009;

    // 0x1429436e5: mov r8, rsi
    r8 = v5009;

    // 0x142943716: mov r8, rdx
    r8 = v5074;

    // 0x14294372a: mov rsi, r15
    rsi = v4483;

    // 0x14294372d: xor rsi, rdx
    rsi = v5094;

    // 0x142943734: mov rcx, rsi
    rcx = v5105;

    // 0x14294373b: mov rdi, rsi
    rdi = v5105;

    // 0x142943788: sub r13, rbx
    r13 = v5214;

    // 0x14294378f: add r13, rbx
    r13 = v5152;

    // 0x1429437bb: mov r15, r11
    r15 = v4909;

    // 0x1429437c5: mov r10, r11
    r10 = v4909;

    // 0x1429437cc: mov rsi, rcx
    rsi = v5255;

    // 0x1429437f2: mov r9, r15
    r9 = v5270;

    // 0x142943800: mov rax, rcx
    rax = v5255;

    // 0x142943879: btr rbx, 0x3f
    rbx = v5492;

    // 0x14294387e: or rbx, rax
    rbx = v5584;

    // 0x14294388b: mov rsi, rbx
    rsi = v5586;

    // 0x142943895: mov rcx, rsi
    rcx = v5604;

    // 0x14294389c: mov rax, rsi
    rax = v5604;

    // 0x1429438b0: mov r8, rbx
    r8 = v5586;

    // 0x1429438ba: mov rcx, r8
    rcx = v5644;

    // 0x1429438c1: mov r9, r8
    r9 = v5644;

    // 0x1429438e3: mov rsi, r9
    rsi = v5695;

    // 0x1429438e6: sub rsi, r13
    rsi = v5713;

    // 0x1429438f3: mov r9, rbx
    r9 = v5586;

    // 0x1429438fd: mov rcx, r9
    rcx = v5734;

    // 0x142943904: mov rdx, r9
    rdx = v5734;

    // 0x14294392f: mov r8, rbx
    r8 = v5586;

    // 0x142943939: mov rcx, r8
    rcx = v5802;

    // 0x142943940: mov r9, r8
    r9 = v5802;

    // 0x142943985: mov rcx, rbx
    rcx = v5885;

    // 0x14294398c: mov r8, rbx
    r8 = v5885;

    // 0x1429439a0: mov r9, qword ptr [rbp - 0x28]
    r9 = v4418;

    // 0x1429439b2: mov rcx, qword ptr [rbp - 8]
    rcx = v2854;

    // 0x1429439d6: mov r10, rdx
    r10 = v5972;

    // 0x1429439dd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3329;

    // 0x1429439e3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4232;

    // 0x1429439fe: sub rdx, rsi
    rdx = v6022;

    // 0x142943a08: mov rax, qword ptr [rbp - 0xd0]
    rax = v3577;

    // 0x142943a0f: or rax, qword ptr [rbp - 0xd8]
    rax = t83;

    // 0x142943a16: sete al
    rax = t84;

    // 0x142943a28: mov r11, qword ptr [rbp - 0x78]
    r11 = v3368;

    // 0x142943a2c: xor r11, r8
    r11 = t85;

    // 0x142943a2f: imul r11, r8
    r11 = t86;

    // 0x142943a33: mov rcx, r11
    rcx = v6075;

    // 0x142943a36: shr rcx, 0x3c
    rcx = t87;

    // 0x142943a3a: mov r14, r11
    r14 = v6075;

    // 0x142943a3d: shr r14, 0x20
    r14 = t88;

    // 0x142943a41: shr r14, cl
    r14 = t89;

    // 0x142943a44: mov r15, qword ptr [rbp - 0x38]
    r15 = v3669;

    // 0x142943a4b: xor r14, r11
    r14 = t90;

    // 0x142943a4e: imul r14, r8
    r14 = t91;

    // 0x142943a52: xor r14, qword ptr [rbp - 0x30]
    r14 = t92;

    // 0x142943a56: sub r14, r13
    r14 = v6124;

    // 0x142943a59: sub r14, rdi
    r14 = v6131;

    // 0x142943a5c: sub r14, rdx
    r14 = v6139;

    // 0x142943a69: add rax, r14
    rax = t93;

    // 0x142943a74: sub rsi, r8
    rsi = v6032;

    // 0x142943a81: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3688;

    // 0x142943a88: xor r9, r11
    r9 = t94;

    // 0x142943a8b: imul r9, r11
    r9 = t95;

    // 0x142943a8f: mov rcx, r9
    rcx = v6190;

    // 0x142943a92: shr rcx, 0x3c
    rcx = t96;

    // 0x142943a96: mov r12, r9
    r12 = v6190;

    // 0x142943a99: shr r12, 0x20
    r12 = t97;

    // 0x142943a9d: shr r12, cl
    r12 = t98;

    // 0x142943aaa: add rcx, rsi
    rcx = v6219;

    // 0x142943aad: xor r12, r9
    r12 = t99;

    // 0x142943ab0: imul r12, r11
    r12 = t100;

    // 0x142943ab4: xor r12, qword ptr [rbp - 0xe8]
    r12 = t101;

    // 0x142943abb: mov rsi, r12
    rsi = v6240;

    // 0x142943abe: sub rsi, r13
    rsi = v6247;

    // 0x142943ac1: sub rsi, rdi
    rsi = v6249;

    // 0x142943ac4: sub rsi, rdx
    rsi = v6257;

    // 0x142943ac7: sub rsi, rax
    rsi = v6265;

    // 0x142943aca: mov r11, qword ptr [rbp - 0x60]
    r11 = v4037;

    // 0x142943ad2: sub rsi, rcx
    rsi = v6273;

    // 0x142943adf: add rax, rsi
    rax = t102;

    // 0x142943ae2: add r13, qword ptr [rbp - 0x20]
    r13 = v4774;

    // 0x142943ae6: add r13, rdi
    r13 = v6305;

    // 0x142943ae9: add r13, r8
    r13 = v6313;

    // 0x142943aec: add r13, rcx
    r13 = v6321;

    // 0x142943aef: mov r8, qword ptr [rbp - 0x68]
    r8 = v3992;

    // 0x142943b04: add r13, rax
    r13 = v6345;

    // 0x142943b0b: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4787;

    // 0x142943b12: mov rax, qword ptr [rbp - 0xb8]
    rax = v4800;

    // 0x142943b19: sub r9, rax
    r9 = t103;

    // 0x142943b1c: mov rdx, r10
    rdx = v5983;

    // 0x142943b1f: or rdx, qword ptr [rbp - 0x10]
    rdx = v5196;

    // 0x142943b31: mov rdi, rbx
    rdi = v5996;

    // 0x142943b37: add rax, rdx
    rax = v6374;

    // 0x142943b3a: sub rsi, rax
    rsi = t104;

    // 0x142943b3d: mov rbx, rax
    rbx = v6408;

    // 0x142943b4a: add rax, rsi
    rax = t105;

    // 0x142943b4d: mov rcx, qword ptr [rbp - 8]
    rcx = v6002;

    // 0x142943b55: add rdx, rax
    rdx = v6438;

    // 0x142943b58: sub r9, rdx
    r9 = v6376;

    // 0x142943b68: mov rsi, r9
    rsi = v6450;

    // 0x142943b6f: mov r10, r15
    r10 = v6106;

    // 0x142943b72: sub rdx, rbx
    rdx = t106;

    // 0x142943b75: sub rdx, rax
    rdx = v6475;

    // 0x142943b78: sub rdx, rsi
    rdx = v6483;

    // 0x142943b85: add rdi, rdx
    rdi = t107;

    // 0x142943b88: add rax, rbx
    rax = v6424;

    // 0x142943b8b: mov rdx, r9
    rdx = v6450;

    // 0x142943b8e: sub rdx, rsi
    rdx = v6517;

    // 0x142943b91: add rax, rsi
    rax = v6509;

    // 0x142943b98: sub rdx, rdi
    rdx = v6519;

    // 0x142943b9b: add rax, rdi
    rax = v6527;

    // 0x142943ba2: add rax, rdx
    rax = v6547;

    // 0x142943ba5: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4304;

    // 0x142943bba: add rdx, qword ptr [rbp - 0x100]
    rdx = t108;

    // 0x142943bde: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5172;

    // 0x142943be8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2824;

    // 0x142943bef: mov r11, rcx
    r11 = v6436;

    // 0x142943bf2: or rsi, rcx
    rsi = v6633;

    // 0x142943bf5: or rsi, r15
    rsi = v6637;

    // 0x142943bf8: mov r13, qword ptr [rbp - 0x108]
    r13 = v4052;

    // 0x142943bff: or rsi, r13
    rsi = v6644;

    // 0x142943c02: mov r8, r10
    r8 = v6473;

    // 0x142943c09: or rsi, r10
    rsi = v6653;

    // 0x142943c0c: mov r9, qword ptr [rbp - 0x28]
    r9 = v5972;

    // 0x142943c10: or rsi, r9
    rsi = v6673;

    // 0x142943c13: imul rsi, rdx
    rsi = v6593;

    // 0x142943c24: add rdx, rsi
    rdx = t109;

    // 0x142943c2b: mov rax, qword ptr [rbp - 0xf8]
    rax = v4194;

    // 0x142943c36: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3309;

    // 0x142943c3a: mov rdx, rdi
    rdx = v6735;

    // 0x142943c5e: add rax, rdi
    rax = v6735;

    // 0x142943c64: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5270;

    // 0x142943c6b: lea rdx, [rsi + rbx]
    rdx = v6763;

    // 0x142943c74: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2971;

    // 0x142943c78: lea rdi, [rsi + rcx]
    rdi = v6763;

    // 0x142943c7c: sub rdi, rdx
    rdi = v6781;

    // 0x142943c7f: or r8, r11
    r8 = v6635;

    // 0x142943c82: or r8, r9
    r8 = v6680;

    // 0x142943c97: add rdi, rsi
    rdi = v6763;

    // 0x142943c9a: add rax, rdx
    rax = v6755;

    // 0x142943c9d: sub rdi, rdx
    rdi = v6815;

    // 0x142943ca0: add rax, r8
    rax = v6823;

    // 0x142943ca3: sub rdi, r8
    rdi = v6831;

    // 0x142943caa: add rdi, rax
    rdi = v6839;

    // 0x142943cad: mov r10, qword ptr [rbp - 0x58]
    r10 = v4304;

    // 0x142943cc2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x142943cd8: or r15, qword ptr [rbp - 0x88]
    r15 = v2824;

    // 0x142943ce9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3368;

    // 0x142943ced: add rdi, rsi
    rdi = t110;

    // 0x142943cf0: mov rcx, rbx
    rcx = v6771;

    // 0x142943cf3: add rcx, rsi
    rcx = v6901;

    // 0x142943cf6: add rdi, rdx
    rdi = t111;

    // 0x142943cf9: mov rbx, r9
    rbx = v6680;

    // 0x142943cfc: or r15, r9
    r15 = v6894;

    // 0x142943cff: imul r15, rdi
    r15 = v6923;

    // 0x142943d03: mov rsi, rdi
    rsi = v6923;

    // 0x142943d06: sub rdx, r15
    rdx = t112;

    // 0x142943d09: mov rdi, rcx
    rdi = v6915;

    // 0x142943d0c: add rdi, rdx
    rdi = t113;

    // 0x142943d13: mov r9, rdi
    r9 = v6964;

    // 0x142943d16: mov rdi, r13
    rdi = v6651;

    // 0x142943d19: mov r13, qword ptr [rbp - 0x38]
    r13 = v6473;

    // 0x142943d1d: or rdi, r13
    rdi = v6972;

    // 0x142943d20: mov rdx, rsi
    rdx = v6944;

    // 0x142943d23: sub rdx, r9
    rdx = v6981;

    // 0x142943d26: sub rdx, r15
    rdx = t114;

    // 0x142943d2d: mov rcx, r15
    rcx = v6940;

    // 0x142943d30: add rcx, rax
    rcx = t115;

    // 0x142943d33: add rcx, r9
    rcx = v7005;

    // 0x142943d40: add rax, rcx
    rax = t116;

    // 0x142943d43: add rax, rdx
    rax = v7023;

    // 0x142943d4d: mov r15, r10
    r15 = v6867;

    // 0x142943d5a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4679;

    // 0x142943d64: mov r9, qword ptr [rbp - 0x10]
    r9 = v5196;

    // 0x142943d6c: add rax, rdx
    rax = v7054;

    // 0x142943d6f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5695;

    // 0x142943d91: mov r8, qword ptr [rbp - 0x18]
    r8 = v4911;

    // 0x142943d99: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4010;

    // 0x142943d9d: add r14, rsi
    r14 = v7116;

    // 0x142943da3: sub rsi, rdx
    rsi = v7126;

    // 0x142943db3: mov r10, qword ptr [rbp - 0x60]
    r10 = v4037;

    // 0x142943dbb: sub r12, rax
    r12 = t117;

    // 0x142943dbe: sub r12, rdx
    r12 = v7158;

    // 0x142943dc1: sub r12, rdi
    r12 = v7166;

    // 0x142943dce: add rsi, r12
    rsi = t118;

    // 0x142943dd5: add rax, rdx
    rax = v7192;

    // 0x142943dd8: add rax, rdi
    rax = v7200;

    // 0x142943de8: mov r11, qword ptr [rbp - 0x68]
    r11 = v3992;

    // 0x142943df0: add rdx, rsi
    rdx = v7218;

    // 0x142943e12: add rdx, rax
    rdx = v7257;

    // 0x142943e19: sub rax, rdx
    rax = v7253;

    // 0x142943e26: add rsi, rax
    rsi = v7279;

    // 0x142943e2d: sub rax, rsi
    rax = v7271;

    // 0x142943e3a: add rdi, rax
    rdi = v7301;

    // 0x142943e42: sub rax, rdi
    rax = v7293;

    // 0x142943e4f: add r8, rax
    r8 = v7323;

    // 0x142943e56: sub rax, r8
    rax = v7315;

    // 0x142943e63: add r9, rax
    r9 = v7345;

    // 0x142943e6a: sub rax, r9
    rax = v7337;

    // 0x142943e77: add r10, rax
    r10 = v7367;

    // 0x142943e7e: add r14, rdx
    r14 = v7118;

    // 0x142943e81: add r14, rsi
    r14 = v7381;

    // 0x142943e84: add r14, rdi
    r14 = v7389;

    // 0x142943e87: add r14, r8
    r14 = v7397;

    // 0x142943e8a: add r14, r9
    r14 = v7405;

    // 0x142943e8d: add r14, r10
    r14 = v7413;

    // 0x142943ea1: mov r12, r15
    r12 = v7050;

    // 0x142943eab: pop rbp
    rbp = v2057;

    // 0x1403c9369: mov rsp, r12
    rsp = v7447;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6559;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6703;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6722;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6859;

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
    rdx = v7031;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c9379: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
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
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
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
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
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
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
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
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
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

    // 0x1403be710: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a5cde6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a5cdf7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142942f8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142942fcb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe79e4551e2794967;

    // 0x142942fd1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2824;

    // 0x142942fe4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe79e4551e2794968;

    // 0x142942fea: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2854;

    // 0x142942ff8: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x142942fff: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2882;

    // 0x14294301d: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x14294308f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2971;

    // 0x1429430ee: cmp rdi, r10
    *(bytes<0>*)<sym> = v2961;

    // 0x1429430f5: cmp rbx, r10
    *(bytes<0>*)<sym> = v3151;

    // 0x142943112: cmp r9, r14
    *(bytes<0>*)<sym> = v3169;

    // 0x14294311a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294312b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xbb;
    *(uint8_t*)0x7fff001fedb6 = 0x7b;
    *(uint8_t*)0x7fff001fedb5 = 0xa0;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0xc3;
    *(uint8_t*)0x7fff001fedb2 = 0x7b;
    *(uint8_t*)0x7fff001fedb1 = 0xaa;
    *(uint64_t*)0x7fff001fedb0 = v3309;

    // 0x14294313c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe1480e4ac2c68db3;

    // 0x14294314f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6f7a13918ba690e0;

    // 0x1429431c9: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t203;
    *(uint8_t*)0x7fff001fed5e = t204;
    *(uint8_t*)0x7fff001fed5d = t205;
    *(uint8_t*)0x7fff001fed5c = t206;
    *(uint8_t*)0x7fff001fed5b = t207;
    *(uint8_t*)0x7fff001fed5a = t208;
    *(uint8_t*)0x7fff001fed59 = t209;
    *(uint64_t*)0x7fff001fed58 = v3477;

    // 0x1429431da: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t210;
    *(uint8_t*)0x7fff001fedbe = t211;
    *(uint8_t*)0x7fff001fedbd = t212;
    *(uint8_t*)0x7fff001fedbc = t213;
    *(uint8_t*)0x7fff001fedbb = t214;
    *(uint8_t*)0x7fff001fedba = t215;
    *(uint8_t*)0x7fff001fedb9 = t216;
    *(uint64_t*)0x7fff001fedb8 = v3368;

    // 0x142943200: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t217;
    *(uint8_t*)0x7fff001fee06 = t218;
    *(uint8_t*)0x7fff001fee05 = t219;
    *(uint8_t*)0x7fff001fee04 = t220;
    *(uint8_t*)0x7fff001fee03 = t221;
    *(uint8_t*)0x7fff001fee02 = t222;
    *(uint8_t*)0x7fff001fee01 = t223;
    *(uint64_t*)0x7fff001fee00 = v3453;

    // 0x142943214: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t224;
    *(uint8_t*)0x7fff001fed66 = t225;
    *(uint8_t*)0x7fff001fed65 = t226;
    *(uint8_t*)0x7fff001fed64 = t227;
    *(uint8_t*)0x7fff001fed63 = t228;
    *(uint8_t*)0x7fff001fed62 = t229;
    *(uint8_t*)0x7fff001fed61 = t230;
    *(uint64_t*)0x7fff001fed60 = v3577;

    // 0x14294325c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3669;

    // 0x1429432da: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t231;
    *(uint8_t*)0x7fff001fed56 = t232;
    *(uint8_t*)0x7fff001fed55 = t233;
    *(uint8_t*)0x7fff001fed54 = t234;
    *(uint8_t*)0x7fff001fed53 = t235;
    *(uint8_t*)0x7fff001fed52 = t236;
    *(uint8_t*)0x7fff001fed51 = t237;
    *(uint64_t*)0x7fff001fed50 = v3688;

    // 0x142943306: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t238;
    *(uint8_t*)0x7fff001fed4e = t239;
    *(uint8_t*)0x7fff001fed4d = t240;
    *(uint8_t*)0x7fff001fed4c = t241;
    *(uint8_t*)0x7fff001fed4b = t242;
    *(uint8_t*)0x7fff001fed4a = t243;
    *(uint8_t*)0x7fff001fed49 = t244;
    *(uint64_t*)0x7fff001fed48 = v3773;

    // 0x142943363: cmp r15, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x142943374: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3992;

    // 0x142943393: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t246;
    *(uint8_t*)0x7fff001fed36 = t247;
    *(uint8_t*)0x7fff001fed35 = t248;
    *(uint8_t*)0x7fff001fed34 = t249;
    *(uint8_t*)0x7fff001fed33 = t250;
    *(uint8_t*)0x7fff001fed32 = t251;
    *(uint8_t*)0x7fff001fed31 = t252;
    *(uint64_t*)0x7fff001fed30 = v4018;

    // 0x14294339e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4037;

    // 0x1429433a8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4052;

    // 0x1429433ca: movzx ecx, r8b
    *(bytes<0>*)<sym> = t253;
    *(bytes<0>*)<sym> = t254;

    // 0x1429433ff: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v4010;

    // 0x142943423: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t255;
    *(uint8_t*)0x7fff001fed3e = t256;
    *(uint8_t*)0x7fff001fed3d = t257;
    *(uint8_t*)0x7fff001fed3c = t258;
    *(uint8_t*)0x7fff001fed3b = t259;
    *(uint8_t*)0x7fff001fed3a = t260;
    *(uint8_t*)0x7fff001fed39 = t261;
    *(uint64_t*)0x7fff001fed38 = v4194;

    // 0x14294343e: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xe1480e4ac2c68db4;

    // 0x142943444: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4232;

    // 0x14294348c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x3e;
    *(uint8_t*)0x7fff001fedee = 0xbb;
    *(uint8_t*)0x7fff001feded = 0xfb;
    *(uint8_t*)0x7fff001fedec = 0x8e;
    *(uint8_t*)0x7fff001fedeb = 0xa2;
    *(uint8_t*)0x7fff001fedea = 0x37;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v3329;

    // 0x1429434e7: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4418;

    // 0x1429435c8: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xaf;
    *(uint8_t*)0x7fff001fed46 = 0x9f;
    *(uint8_t*)0x7fff001fed45 = 0xa1;
    *(uint8_t*)0x7fff001fed44 = 0x2;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0xa1;
    *(uint64_t*)0x7fff001fed40 = v4679;

    // 0x14294360b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v4304;

    // 0x142943612: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x80;
    *(uint8_t*)0x7fff001fee16 = 0x42;
    *(uint8_t*)0x7fff001fee15 = 0xb;
    *(uint8_t*)0x7fff001fee14 = 0xe8;
    *(uint8_t*)0x7fff001fee13 = 0x18;
    *(uint8_t*)0x7fff001fee12 = 0xab;
    *(uint8_t*)0x7fff001fee11 = 0x16;
    *(uint64_t*)0x7fff001fee10 = v4774;

    // 0x14294361a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t262;
    *(uint8_t*)0x7fff001fed76 = t263;
    *(uint8_t*)0x7fff001fed75 = t264;
    *(uint8_t*)0x7fff001fed74 = t265;
    *(uint8_t*)0x7fff001fed73 = t266;
    *(uint8_t*)0x7fff001fed72 = t267;
    *(uint8_t*)0x7fff001fed71 = t268;
    *(uint64_t*)0x7fff001fed70 = v4787;

    // 0x142943628: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t269;
    *(uint8_t*)0x7fff001fed7e = t270;
    *(uint8_t*)0x7fff001fed7d = t271;
    *(uint8_t*)0x7fff001fed7c = t272;
    *(uint8_t*)0x7fff001fed7b = t273;
    *(uint8_t*)0x7fff001fed7a = t274;
    *(uint8_t*)0x7fff001fed79 = t275;
    *(uint64_t*)0x7fff001fed78 = v4800;

    // 0x142943641: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v4815;

    // 0x14294365b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe28c2524cab01aa3;

    // 0x142943690: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4911;

    // 0x142943719: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xfb;
    *(uint8_t*)0x7fff001fed8e = 0x6f;
    *(uint8_t*)0x7fff001fed8d = 0xe3;
    *(uint8_t*)0x7fff001fed8c = 0xdf;
    *(uint8_t*)0x7fff001fed8b = 0xed;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0xf4;
    *(uint64_t*)0x7fff001fed88 = v5074;

    // 0x142943765: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5172;

    // 0x14294377a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5196;

    // 0x1429437da: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429437f5: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5270;

    // 0x142943810: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142943818: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142943855: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142943861: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429438dc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xd6;
    *(uint8_t*)0x7fff001fed96 = 0x5e;
    *(uint8_t*)0x7fff001fed95 = 0x3;
    *(uint8_t*)0x7fff001fed94 = 0x3b;
    *(uint8_t*)0x7fff001fed93 = 0x84;
    *(uint8_t*)0x7fff001fed92 = 0xc4;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v5695;

    // 0x1429439a4: mov qword ptr [rcx + r12], r9
    *(uint8_t*)0x7fff001feda7 = 0x72;
    *(uint8_t*)0x7fff001feda6 = 0x1b;
    *(uint8_t*)0x7fff001feda5 = 0x9d;
    *(uint8_t*)0x7fff001feda4 = 0x75;
    *(uint8_t*)0x7fff001feda3 = 0x59;
    *(uint8_t*)0x7fff001feda2 = 0x8;
    *(uint8_t*)0x7fff001feda1 = 0x7b;
    *(uint64_t*)0x7fff001feda0 = v5916;

    // 0x1429439c2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4d2d274f92940d05;

    // 0x1429439d9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5972;

    // 0x1429439ec: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6002;

    // 0x142943b07: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x5;
    *(uint8_t*)0x7fff001fee06 = 0x57;
    *(uint8_t*)0x7fff001fee05 = 0xaa;
    *(uint8_t*)0x7fff001fee04 = 0xd0;
    *(uint8_t*)0x7fff001fee03 = 0x22;
    *(uint8_t*)0x7fff001fee02 = 0xe7;
    *(uint8_t*)0x7fff001fee01 = 0xdb;
    *(uint64_t*)0x7fff001fee00 = v6353;

    // 0x142943ba9: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = 0x5;
    *(uint8_t*)0x7fff001fee46 = 0x57;
    *(uint8_t*)0x7fff001fee45 = 0xaa;
    *(uint8_t*)0x7fff001fee44 = 0xd0;
    *(uint8_t*)0x7fff001fee43 = 0x22;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0xdb;
    *(uint64_t*)0x7fff001fee40 = v6353;

    // 0x142943bac: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
    *(uint64_t*)0x7fff001fee48 = v6559;

    // 0x142943bd2: cmp qword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = v5074;

    // 0x142943c05: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6473;

    // 0x142943c27: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
    *(uint64_t*)0x7fff001fee70 = v6703;

    // 0x142943c32: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t290;
    *(uint8_t*)0x7fff001fee8e = t291;
    *(uint8_t*)0x7fff001fee8d = t292;
    *(uint8_t*)0x7fff001fee8c = t293;
    *(uint8_t*)0x7fff001fee8b = t294;
    *(uint8_t*)0x7fff001fee8a = t295;
    *(uint8_t*)0x7fff001fee89 = t296;
    *(uint64_t*)0x7fff001fee88 = v6722;

    // 0x142943cb1: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v6859;

    // 0x142943d46: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x142943df3: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdb;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0x42;
    *(uint8_t*)0x7fff001fefdc = 0x56;
    *(uint8_t*)0x7fff001fefdb = 0x6a;
    *(uint8_t*)0x7fff001fefda = 0xef;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v7232;

    // 0x1403c936c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1403c9371;

    // 0x1403c9379: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1403c937d;

    // 0xbb7ba0adc37bc182: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0x40;
```
