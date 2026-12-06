# Devirtualized pseudocode — chain bdll_1803f87c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f87c1` |
| seed | `0xc3b56a6e10f66a3b` |
| insns_emulated | `4000` |
| expected_insns | `801` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe27cbda051421e54` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 811 |
| raw mem_writes | 7401 |
| stmts after lifting | 8212 |
| constant-only writes before fold | 7474 |
| constant-only writes after fold  | 7474 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6864 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x94c7e3d3ea54ba39
   rcx = 0x1c2638ce43c368c3
   rdx = 0x5c94f49465310037
   r12 = 0x0
   r13 = 0x5cd50321f0300cc
   rsp = 0x7fff001fef68
   rip = 0xe27cbda051421e56
```

## CSE common sub-expressions

```
    t1 = (v3535 ^ v3533)
    t2 = (v3537 * v3533)
    t3 = (v3548 >> 0x3c)
    t4 = (v3557 >> 0x20)
    t5 = (v3559 >> (zext<64>(extract<7:0>(v3550)) & 0x3f))
    t6 = (v3575 ^ v3573)
    t7 = (v3577 * v3573)
    t8 = (v3588 >> 0x3c)
    t9 = (v3597 >> 0x20)
   t10 = (v3599 >> (zext<64>(extract<7:0>(v3590)) & 0x3f))
   t11 = (v3566 ^ v3544)
   t12 = (v3613 * v3533)
   t13 = (v3606 ^ v3584)
   t14 = (v3624 * v3573)
   t15 = (v3631 ^ v3620)
   t16 = (v3644 ^ v3635)
   t17 = (v3655 ^ v3653)
   t18 = (v3670 * v3653)
   t19 = (v3681 >> 0x3c)
   t20 = (v3690 >> 0x20)
   t21 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t22 = (v3699 ^ v3677)
   t23 = (v3706 * v3653)
   t24 = (v3713 ^ v3642)
   t25 = (v3737 ^ v3717)
   t26 = (v3748 ^ v3746)
   t27 = (v3750 * v3746)
   t28 = (v3761 >> 0x3c)
   t29 = (v3770 >> 0x20)
   t30 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t31 = (v3739 | v3646)
   t32 = (v3779 ^ v3757)
   t33 = (v3793 * v3746)
   t34 = (v3800 ^ v3724)
   t35 = (v3811 ^ v3804)
   t36 = (v3813 | v3786)
   t37 = concat(0x0, ((v3845 == 1) ? 0x1 : 0x0))
   t38 = (v3955 + v2247)
   t39 = (v5392 ^ v5388)
   t40 = (v5394 * v5388)
   t41 = (v5405 >> 0x3c)
   t42 = (v5414 >> 0x20)
   t43 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
   t44 = (v5423 ^ v5401)
   t45 = (v5440 * v5388)
   t46 = (v5447 ^ v3642)
   t47 = (v5531 + v5523)
   t48 = (v5592 - v5594)
   t49 = (v5747 - v5594)
   t50 = (v5770 + v5762)
   t51 = (v5913 - v5861)
   t52 = (v5915 + v5923)
   t53 = (v5390 - v5947)
   t54 = (v5957 + v5947)
   t55 = (v6052 - v6050)
   t56 = (v6221 - v5879)
   t57 = (v6231 - v6191)
   t58 = (v6247 + v6239)
   t59 = (v6310 + v4173)
   t60 = (v6394 * v6396)
   t61 = (v5451 - v6472)
   t62 = (v6554 + v6546)
   t63 = extract<63:56>(v2059)
   t64 = extract<55:48>(v2059)
   t65 = extract<47:40>(v2059)
   t66 = extract<39:32>(v2059)
   t67 = extract<31:24>(v2059)
   t68 = extract<23:16>(v2059)
   t69 = extract<15:8>(v2059)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2049)
   t92 = extract<55:48>(v2049)
   t93 = extract<47:40>(v2049)
   t94 = extract<39:32>(v2049)
   t95 = extract<31:24>(v2049)
   t96 = extract<23:16>(v2049)
   t97 = extract<15:8>(v2049)
   t98 = extract<63:56>(v2055)
   t99 = extract<55:48>(v2055)
  t100 = extract<47:40>(v2055)
  t101 = extract<39:32>(v2055)
  t102 = extract<31:24>(v2055)
  t103 = extract<23:16>(v2055)
  t104 = extract<15:8>(v2055)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2051)
  t113 = extract<55:48>(v2051)
  t114 = extract<47:40>(v2051)
  t115 = extract<39:32>(v2051)
  t116 = extract<31:24>(v2051)
  t117 = extract<23:16>(v2051)
  t118 = extract<15:8>(v2051)
  t119 = extract<63:56>(v2247)
  t120 = extract<55:48>(v2247)
  t121 = extract<47:40>(v2247)
  t122 = extract<39:32>(v2247)
  t123 = extract<31:24>(v2247)
  t124 = extract<23:16>(v2247)
  t125 = extract<15:8>(v2247)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v3531)
  t148 = extract<55:48>(v3531)
  t149 = extract<47:40>(v3531)
  t150 = extract<39:32>(v3531)
  t151 = extract<31:24>(v3531)
  t152 = extract<23:16>(v3531)
  t153 = extract<15:8>(v3531)
  t154 = extract<63:56>(v3642)
  t155 = extract<55:48>(v3642)
  t156 = extract<47:40>(v3642)
  t157 = extract<39:32>(v3642)
  t158 = extract<31:24>(v3642)
  t159 = extract<23:16>(v3642)
  t160 = extract<15:8>(v3642)
  t161 = extract<63:56>(v3963)
  t162 = extract<55:48>(v3963)
  t163 = extract<47:40>(v3963)
  t164 = extract<39:32>(v3963)
  t165 = extract<31:24>(v3963)
  t166 = extract<23:16>(v3963)
  t167 = extract<15:8>(v3963)
  t168 = extract<63:56>(v3992)
  t169 = extract<55:48>(v3992)
  t170 = extract<47:40>(v3992)
  t171 = extract<39:32>(v3992)
  t172 = extract<31:24>(v3992)
  t173 = extract<23:16>(v3992)
  t174 = extract<15:8>(v3992)
  t175 = extract<63:56>(v4020)
  t176 = extract<55:48>(v4020)
  t177 = extract<47:40>(v4020)
  t178 = extract<39:32>(v4020)
  t179 = extract<31:24>(v4020)
  t180 = extract<23:16>(v4020)
  t181 = extract<15:8>(v4020)
  t182 = extract<63:56>(v4033)
  t183 = extract<55:48>(v4033)
  t184 = extract<47:40>(v4033)
  t185 = extract<39:32>(v4033)
  t186 = extract<31:24>(v4033)
  t187 = extract<23:16>(v4033)
  t188 = extract<15:8>(v4033)
  t189 = extract<63:56>(v4059)
  t190 = extract<55:48>(v4059)
  t191 = extract<47:40>(v4059)
  t192 = extract<39:32>(v4059)
  t193 = extract<31:24>(v4059)
  t194 = extract<23:16>(v4059)
  t195 = extract<15:8>(v4059)
  t196 = extract<63:56>(v4072)
  t197 = extract<55:48>(v4072)
  t198 = extract<47:40>(v4072)
  t199 = extract<39:32>(v4072)
  t200 = extract<31:24>(v4072)
  t201 = extract<23:16>(v4072)
  t202 = extract<15:8>(v4072)
  t203 = extract<63:56>(v4098)
  t204 = extract<55:48>(v4098)
  t205 = extract<47:40>(v4098)
  t206 = extract<39:32>(v4098)
  t207 = extract<31:24>(v4098)
  t208 = extract<23:16>(v4098)
  t209 = extract<15:8>(v4098)
  t210 = extract<63:56>(v4124)
  t211 = extract<55:48>(v4124)
  t212 = extract<47:40>(v4124)
  t213 = extract<39:32>(v4124)
  t214 = extract<31:24>(v4124)
  t215 = extract<23:16>(v4124)
  t216 = extract<15:8>(v4124)
  t217 = extract<63:56>(v5827)
  t218 = extract<55:48>(v5827)
  t219 = extract<47:40>(v5827)
  t220 = extract<39:32>(v5827)
  t221 = extract<31:24>(v5827)
  t222 = extract<23:16>(v5827)
  t223 = extract<15:8>(v5827)
  t224 = extract<63:56>(v5961)
  t225 = extract<55:48>(v5961)
  t226 = extract<47:40>(v5961)
  t227 = extract<39:32>(v5961)
  t228 = extract<31:24>(v5961)
  t229 = extract<23:16>(v5961)
  t230 = extract<15:8>(v5961)
  t231 = extract<63:56>(v6314)
  t232 = extract<55:48>(v6314)
  t233 = extract<47:40>(v6314)
  t234 = extract<39:32>(v6314)
  t235 = extract<31:24>(v6314)
  t236 = extract<23:16>(v6314)
  t237 = extract<15:8>(v6314)
  t238 = extract<63:56>(v6368)
  t239 = extract<55:48>(v6368)
  t240 = extract<47:40>(v6368)
  t241 = extract<39:32>(v6368)
  t242 = extract<31:24>(v6368)
  t243 = extract<23:16>(v6368)
  t244 = extract<15:8>(v6368)
  t245 = extract<63:56>(v6406)
  t246 = extract<55:48>(v6406)
  t247 = extract<47:40>(v6406)
  t248 = extract<39:32>(v6406)
  t249 = extract<31:24>(v6406)
  t250 = extract<23:16>(v6406)
  t251 = extract<15:8>(v6406)
  t252 = extract<63:56>(v6839)
  t253 = extract<55:48>(v6839)
  t254 = extract<47:40>(v6839)
  t255 = extract<39:32>(v6839)
  t256 = extract<31:24>(v6839)
  t257 = extract<23:16>(v6839)
  t258 = extract<15:8>(v6839)
  t259 = extract<63:56>(v6843)
  t260 = extract<55:48>(v6843)
  t261 = extract<47:40>(v6843)
  t262 = extract<39:32>(v6843)
  t263 = extract<31:24>(v6843)
  t264 = extract<23:16>(v6843)
  t265 = extract<15:8>(v6843)
  t266 = extract<63:56>(v6863)
  t267 = extract<55:48>(v6863)
  t268 = extract<47:40>(v6863)
  t269 = extract<39:32>(v6863)
  t270 = extract<31:24>(v6863)
  t271 = extract<23:16>(v6863)
  t272 = extract<15:8>(v6863)
  t273 = extract<63:56>(v6859)
  t274 = extract<55:48>(v6859)
  t275 = extract<47:40>(v6859)
  t276 = extract<39:32>(v6859)
  t277 = extract<31:24>(v6859)
  t278 = extract<23:16>(v6859)
  t279 = extract<15:8>(v6859)
  t280 = extract<63:56>(v6817)
  t281 = extract<55:48>(v6817)
  t282 = extract<47:40>(v6817)
  t283 = extract<39:32>(v6817)
  t284 = extract<31:24>(v6817)
  t285 = extract<23:16>(v6817)
  t286 = extract<15:8>(v6817)
  t287 = extract<63:56>(v6873)
  t288 = extract<55:48>(v6873)
  t289 = extract<47:40>(v6873)
  t290 = extract<39:32>(v6873)
  t291 = extract<31:24>(v6873)
  t292 = extract<23:16>(v6873)
  t293 = extract<15:8>(v6873)
  t294 = extract<63:56>(v6851)
  t295 = extract<55:48>(v6851)
  t296 = extract<47:40>(v6851)
  t297 = extract<39:32>(v6851)
  t298 = extract<31:24>(v6851)
  t299 = extract<23:16>(v6851)
  t300 = extract<15:8>(v6851)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b3f117: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fe3416: mov rbp, rsp
    rbp = v2770;

    // 0x180fe3420: mov rax, r12
    rax = v2673;

    // 0x180fe3423: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180fe342b: mov r10, rax
    r10 = v2792;

    // 0x180fe343c: mov rcx, r12
    rcx = v2794;

    // 0x180fe345b: mov r13, r12
    r13 = v2794;

    // 0x180fe3465: mov rsi, r12
    rsi = v2794;

    // 0x180fe3474: mov r8, rdi
    r8 = v2872;

    // 0x180fe3492: mov rcx, rax
    rcx = v2916;

    // 0x180fe34b6: mov r9, qword ptr [r10 + 0x198]
    r9 = v2731;

    // 0x180fe34c1: or rbx, rax
    rbx = v2916;

    // 0x180fe34d6: mov r14, rcx
    r14 = v3023;

    // 0x180fe3507: mov r10, rcx
    r10 = v3080;

    // 0x180fe3518: mov rdx, r12
    rdx = v2794;

    // 0x180fe351b: xor rdx, rax
    rdx = v3095;

    // 0x180fe3522: mov rcx, rdx
    rcx = v3106;

    // 0x180fe3529: mov r8, rdx
    r8 = v3106;

    // 0x180fe353d: mov rdi, r12
    rdi = v2794;

    // 0x180fe3540: xor rdi, rsi
    rdi = v3135;

    // 0x180fe3547: mov rcx, rdi
    rcx = v3146;

    // 0x180fe354e: mov r11, rdi
    r11 = v3146;

    // 0x180fe3573: mov rcx, r15
    rcx = v3206;

    // 0x180fe3580: imul rcx, rax
    rcx = v3210;

    // 0x180fe35cf: mov rdx, r12
    rdx = v2794;

    // 0x180fe35d2: xor rdx, rax
    rdx = v3323;

    // 0x180fe35d9: mov rcx, rdx
    rcx = v3334;

    // 0x180fe35e0: mov rsi, rdx
    rsi = v3334;

    // 0x180fe361c: mov rsi, r12
    rsi = v2794;

    // 0x180fe361f: xor rsi, rax
    rsi = v3432;

    // 0x180fe3626: mov rcx, rsi
    rcx = v3443;

    // 0x180fe362d: mov rdx, rsi
    rdx = v3443;

    // 0x180fe365e: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x180fe3662: mov r8, qword ptr [rax + 0xb8]
    r8 = v2054;

    // 0x180fe3673: mov rsi, r8
    rsi = v3531;

    // 0x180fe3676: xor rsi, r11
    rsi = t1;

    // 0x180fe3679: imul rsi, r11
    rsi = t2;

    // 0x180fe367d: mov rcx, rsi
    rcx = v3544;

    // 0x180fe3680: shr rcx, 0x3c
    rcx = t3;

    // 0x180fe3684: mov rdi, rsi
    rdi = v3544;

    // 0x180fe3687: shr rdi, 0x20
    rdi = t4;

    // 0x180fe368b: shr rdi, cl
    rdi = t5;

    // 0x180fe3698: mov rdx, r8
    rdx = v3531;

    // 0x180fe369b: xor rdx, r9
    rdx = t6;

    // 0x180fe369e: imul rdx, r9
    rdx = t7;

    // 0x180fe36a2: mov rcx, rdx
    rcx = v3584;

    // 0x180fe36a5: shr rcx, 0x3c
    rcx = t8;

    // 0x180fe36a9: mov rax, rdx
    rax = v3584;

    // 0x180fe36ac: shr rax, 0x20
    rax = t9;

    // 0x180fe36b0: shr rax, cl
    rax = t10;

    // 0x180fe36b3: xor rdi, rsi
    rdi = t11;

    // 0x180fe36b6: imul rdi, r11
    rdi = t12;

    // 0x180fe36ba: xor rax, rdx
    rax = t13;

    // 0x180fe36bd: imul rax, r9
    rax = t14;

    // 0x180fe36c1: xor rax, rdi
    rax = t15;

    // 0x180fe36c4: mov r9, rdi
    r9 = v3620;

    // 0x180fe36d1: xor rdx, rax
    rdx = t16;

    // 0x180fe36de: mov rsi, r8
    rsi = v3531;

    // 0x180fe36e1: mov rdi, r8
    rdi = v3531;

    // 0x180fe36eb: xor rsi, rax
    rsi = t17;

    // 0x180fe36ee: imul rsi, rax
    rsi = t18;

    // 0x180fe36f2: mov rcx, rsi
    rcx = v3677;

    // 0x180fe36f5: shr rcx, 0x3c
    rcx = t19;

    // 0x180fe36f9: mov r8, rsi
    r8 = v3677;

    // 0x180fe36fc: shr r8, 0x20
    r8 = t20;

    // 0x180fe3700: shr r8, cl
    r8 = t21;

    // 0x180fe3703: xor r8, rsi
    r8 = t22;

    // 0x180fe3706: imul r8, rax
    r8 = t23;

    // 0x180fe370a: xor r8, r9
    r8 = t24;

    // 0x180fe370d: mov r11, r9
    r11 = v3642;

    // 0x180fe371e: xor rax, r8
    rax = t25;

    // 0x180fe372b: mov r8, rdi
    r8 = v3657;

    // 0x180fe372e: xor r8, rsi
    r8 = t26;

    // 0x180fe3731: imul r8, rsi
    r8 = t27;

    // 0x180fe3735: mov rcx, r8
    rcx = v3757;

    // 0x180fe3738: shr rcx, 0x3c
    rcx = t28;

    // 0x180fe373c: mov r9, r8
    r9 = v3757;

    // 0x180fe373f: shr r9, 0x20
    r9 = t29;

    // 0x180fe3743: shr r9, cl
    r9 = t30;

    // 0x180fe3746: or rax, rdx
    rax = t31;

    // 0x180fe3749: xor r9, r8
    r9 = t32;

    // 0x180fe374c: imul r9, rsi
    r9 = t33;

    // 0x180fe3750: xor r9, r11
    r9 = t34;

    // 0x180fe375d: xor rdx, r9
    rdx = t35;

    // 0x180fe3760: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2990;

    // 0x180fe3769: mov r8, qword ptr [rbp - 0x30]
    r8 = v3023;

    // 0x180fe3772: or rdx, rax
    rdx = t36;

    // 0x180fe3775: sete sil
    rsi = t37;

    // 0x180fe3780: or r14, qword ptr [rbp - 0x20]
    r14 = v3321;

    // 0x180fe378e: mov rcx, r8
    rcx = v3849;

    // 0x180fe3791: or rcx, rax
    rcx = v3881;

    // 0x180fe379b: mov rax, rcx
    rax = v3896;

    // 0x180fe379e: or rax, qword ptr [rbp - 0x28]
    rax = v3080;

    // 0x180fe37b6: imul rax, r10
    rax = v3941;

    // 0x180fe37ba: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x180fe37be: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2398;

    // 0x180fe37c5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3268;

    // 0x180fe37c9: mov rsi, r8
    rsi = v3951;

    // 0x180fe37cf: add rsi, qword ptr [rdx + 0xf0]
    rsi = t38;

    // 0x180fe37ea: imul rsi, qword ptr [rdx + 0x120]
    rsi = v2058;

    // 0x180fe37f9: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x180fe3800: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x180fe380b: mov rax, qword ptr [rdx + 0x38]
    rax = v2050;

    // 0x180fe3813: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x180fe381e: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x180fe3829: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x180fe3845: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x180fe3861: mov rax, qword ptr [rdx + 0x178]
    rax = v2057;

    // 0x180fe387d: mov rax, qword ptr [rbp - 0x78]
    rax = v3231;

    // 0x180fe3896: mov r11, rax
    r11 = v4173;

    // 0x180fe38a3: mov rsi, r8
    rsi = v3951;

    // 0x180fe38c6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3218;

    // 0x180fe38ca: imul rsi, rdi
    rsi = v4204;

    // 0x180fe38ce: mov r15, rsi
    r15 = v4241;

    // 0x180fe38d1: imul rdx, rdi
    rdx = v4231;

    // 0x180fe38db: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2824;

    // 0x180fe38e2: add rcx, r12
    rcx = v4269;

    // 0x180fe38f9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2955;

    // 0x180fe3900: mov rsi, rdx
    rsi = v4302;

    // 0x180fe3907: or rsi, r13
    rsi = v2940;

    // 0x180fe390a: mov rbx, rsi
    rbx = v4313;

    // 0x180fe391b: or rdx, rcx
    rdx = v4295;

    // 0x180fe391e: mov r14, rdx
    r14 = v4356;

    // 0x180fe3932: mov rdi, r12
    rdi = v2794;

    // 0x180fe3935: xor rdi, rsi
    rdi = v4376;

    // 0x180fe393c: mov rcx, rdi
    rcx = v4387;

    // 0x180fe3943: mov r10, rdi
    r10 = v4387;

    // 0x180fe3957: mov r9, r12
    r9 = v2794;

    // 0x180fe395a: xor r9, r8
    r9 = v4416;

    // 0x180fe3961: mov rcx, r9
    rcx = v4427;

    // 0x180fe3968: mov rdx, r9
    rdx = v4427;

    // 0x180fe398a: mov rdi, r12
    rdi = v2794;

    // 0x180fe398d: xor rdi, rsi
    rdi = v4478;

    // 0x180fe3994: mov rcx, rdi
    rcx = v4489;

    // 0x180fe399b: mov r8, rdi
    r8 = v4489;

    // 0x180fe39b9: mov rdi, r12
    rdi = v2794;

    // 0x180fe39bc: xor rdi, rsi
    rdi = v4536;

    // 0x180fe39c3: mov rcx, rdi
    rcx = v4547;

    // 0x180fe39ca: mov r9, rdi
    r9 = v4547;

    // 0x180fe3a1f: mov r9, r12
    r9 = v2794;

    // 0x180fe3a22: xor r9, rdi
    r9 = v4656;

    // 0x180fe3a29: mov rcx, r9
    rcx = v4667;

    // 0x180fe3a30: mov r10, r9
    r10 = v4667;

    // 0x180fe3a37: shr r10, cl
    r10 = v4682;

    // 0x180fe3a73: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2990;

    // 0x180fe3a8a: mov rdi, r12
    rdi = v2794;

    // 0x180fe3a8d: xor rdi, rsi
    rdi = v4782;

    // 0x180fe3a94: mov rcx, rdi
    rcx = v4793;

    // 0x180fe3a9b: mov r10, rdi
    r10 = v4793;

    // 0x180fe3ac4: mov rsi, r12
    rsi = v2794;

    // 0x180fe3ac7: xor rsi, rax
    rsi = v4846;

    // 0x180fe3ace: mov rcx, rsi
    rcx = v4857;

    // 0x180fe3ad5: mov rdi, rsi
    rdi = v4857;

    // 0x180fe3b00: mov rdi, r12
    rdi = v2794;

    // 0x180fe3b03: xor rdi, rsi
    rdi = v4913;

    // 0x180fe3b0a: mov rcx, rdi
    rcx = v4924;

    // 0x180fe3b11: mov r9, rdi
    r9 = v4924;

    // 0x180fe3b34: mov r14, rbx
    r14 = v4770;

    // 0x180fe3b47: sub r11, r8
    r11 = v5002;

    // 0x180fe3b5e: mov rdi, r12
    rdi = v2794;

    // 0x180fe3b61: xor rdi, rsi
    rdi = v5025;

    // 0x180fe3b68: mov rcx, rdi
    rcx = v5036;

    // 0x180fe3b6f: mov r9, rdi
    r9 = v5036;

    // 0x180fe3ba1: mov rdi, r12
    rdi = v2794;

    // 0x180fe3ba4: xor rdi, rax
    rdi = v5109;

    // 0x180fe3bab: mov rcx, rdi
    rcx = v5120;

    // 0x180fe3bb2: mov r9, rdi
    r9 = v5120;

    // 0x180fe3bcb: add r11, r8
    r11 = v4757;

    // 0x180fe3bce: sub r9, r11
    r9 = v5169;

    // 0x180fe3be2: add rax, r11
    rax = v5176;

    // 0x180fe3bf7: sub rsi, rax
    rsi = v5225;

    // 0x180fe3c01: mov r9, rcx
    r9 = v5235;

    // 0x180fe3c04: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3401;

    // 0x180fe3c21: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3849;

    // 0x180fe3c29: add rcx, r12
    rcx = v2794;

    // 0x180fe3c3a: xor r12, rdi
    r12 = v5292;

    // 0x180fe3c41: mov rcx, r12
    rcx = v5301;

    // 0x180fe3c48: mov r8, r12
    r8 = v5301;

    // 0x180fe3c56: mov r11, qword ptr [rbp - 0x40]
    r11 = v3514;

    // 0x180fe3c6c: mov rdi, r8
    rdi = v5352;

    // 0x180fe3c6f: sub rdi, rax
    rdi = v5370;

    // 0x180fe3c72: sub rdi, rsi
    rdi = v5372;

    // 0x180fe3c7f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3531;

    // 0x180fe3c86: mov r10, r15
    r10 = v5390;

    // 0x180fe3c89: xor r10, r8
    r10 = t39;

    // 0x180fe3c8c: imul r10, r8
    r10 = t40;

    // 0x180fe3c90: mov rcx, r10
    rcx = v5401;

    // 0x180fe3c93: shr rcx, 0x3c
    rcx = t41;

    // 0x180fe3c97: mov r13, r10
    r13 = v5401;

    // 0x180fe3c9a: shr r13, 0x20
    r13 = t42;

    // 0x180fe3c9e: shr r13, cl
    r13 = t43;

    // 0x180fe3cae: xor r13, r10
    r13 = t44;

    // 0x180fe3cb1: imul r13, r8
    r13 = t45;

    // 0x180fe3cb5: xor r13, qword ptr [rbp - 0x70]
    r13 = t46;

    // 0x180fe3cc5: add rdi, rax
    rdi = v5206;

    // 0x180fe3cc8: mov r8, r13
    r8 = v5451;

    // 0x180fe3ccb: sub r8, rax
    r8 = v5483;

    // 0x180fe3cce: sub r8, rsi
    r8 = v5485;

    // 0x180fe3cd1: sub r8, rcx
    r8 = v5493;

    // 0x180fe3cde: sub rax, rdi
    rax = v5509;

    // 0x180fe3ce6: sub r8, rax
    r8 = v5501;

    // 0x180fe3cf3: add rcx, r8
    rcx = t47;

    // 0x180fe3cf6: add rdi, qword ptr [rbp - 0x28]
    rdi = v4007;

    // 0x180fe3cfa: add rdi, rax
    rdi = v5541;

    // 0x180fe3d0e: add rax, rcx
    rax = v5559;

    // 0x180fe3d11: mov r12, rax
    r12 = v5571;

    // 0x180fe3d18: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4033;

    // 0x180fe3d1c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4020;

    // 0x180fe3d23: sub rcx, rdx
    rcx = t48;

    // 0x180fe3d26: mov rax, qword ptr [rbp - 0x10]
    rax = v4984;

    // 0x180fe3d2a: mov rsi, rax
    rsi = v5604;

    // 0x180fe3d2d: mov r10, r9
    r10 = v5241;

    // 0x180fe3d34: or rsi, r9
    rsi = v5241;

    // 0x180fe3d37: or rsi, r11
    rsi = v5334;

    // 0x180fe3d3a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3896;

    // 0x180fe3d41: or rsi, r14
    rsi = v5635;

    // 0x180fe3d44: or rsi, rbx
    rsi = v5151;

    // 0x180fe3d64: add rsi, r9
    rsi = v5668;

    // 0x180fe3d6f: sub r9, rsi
    r9 = v5664;

    // 0x180fe3d7c: add rsi, r9
    rsi = v5701;

    // 0x180fe3d87: mov rdi, rbx
    rdi = v5151;

    // 0x180fe3d8a: or rdi, rax
    rdi = v5604;

    // 0x180fe3d8d: mov rax, rdi
    rax = v5728;

    // 0x180fe3d94: mov rbx, rcx
    rbx = v5596;

    // 0x180fe3da1: mov r8, qword ptr [rbp - 0x88]
    r8 = v2990;

    // 0x180fe3dab: sub rcx, rdx
    rcx = t49;

    // 0x180fe3dae: sub rcx, rax
    rcx = v5754;

    // 0x180fe3dbb: add rsi, rcx
    rsi = t50;

    // 0x180fe3dbe: lea r11, [rax + rdx]
    r11 = v5594;

    // 0x180fe3dc2: mov rcx, rbx
    rcx = v5741;

    // 0x180fe3dc5: sub rcx, rax
    rcx = v5782;

    // 0x180fe3dcc: add r11, rsi
    r11 = v5780;

    // 0x180fe3dcf: sub rcx, rsi
    rcx = v5784;

    // 0x180fe3dd2: mov r10, r14
    r10 = v5635;

    // 0x180fe3dd5: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5334;

    // 0x180fe3dd9: or r10, rbx
    r10 = v5814;

    // 0x180fe3de0: add rcx, r11
    rcx = v5796;

    // 0x180fe3de3: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x180fe3e22: or rsi, rbx
    rsi = v5814;

    // 0x180fe3e25: or rsi, qword ptr [rbp - 0xc0]
    rsi = v3916;

    // 0x180fe3e2c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4059;

    // 0x180fe3e33: sub rcx, r12
    rcx = t51;

    // 0x180fe3e40: add rcx, r14
    rcx = t52;

    // 0x180fe3e43: mov rbx, rdi
    rbx = v5728;

    // 0x180fe3e4a: add r12, rbx
    r12 = v5861;

    // 0x180fe3e4d: mov rax, qword ptr [rbp - 0x58]
    rax = v4313;

    // 0x180fe3e51: sub r15, rax
    r15 = t53;

    // 0x180fe3e54: imul r15, rsi
    r15 = v5949;

    // 0x180fe3e58: add r15, rax
    r15 = t54;

    // 0x180fe3e61: sub rcx, rbx
    rcx = v5925;

    // 0x180fe3e64: mov r8, qword ptr [rbp - 8]
    r8 = v5241;

    // 0x180fe3e6c: sub rcx, rax
    rcx = v5985;

    // 0x180fe3e6f: add rax, r12
    rax = v5939;

    // 0x180fe3e83: add rbx, rcx
    rbx = v6017;

    // 0x180fe3e86: mov r12, qword ptr [rbp - 0x38]
    r12 = v2792;

    // 0x180fe3e8f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4111;

    // 0x180fe3e96: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4072;

    // 0x180fe3e9d: sub rbx, r14
    rbx = t55;

    // 0x180fe3ea7: sub rdx, rdi
    rdx = v6066;

    // 0x180fe3eb7: sub rbx, rdi
    rbx = v6054;

    // 0x180fe3eba: lea rcx, [rdi + r14]
    rcx = v6050;

    // 0x180fe3ec2: add rcx, rax
    rcx = v6100;

    // 0x180fe3ec5: sub rbx, rax
    rbx = v6092;

    // 0x180fe3ecc: add rbx, rcx
    rbx = v6106;

    // 0x180fe3ee1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4085;

    // 0x180fe3eec: mov r10, qword ptr [rbp - 0x30]
    r10 = v3849;

    // 0x180fe3ef4: add rax, rcx
    rax = v6147;

    // 0x180fe3f11: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4046;

    // 0x180fe3f2c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4739;

    // 0x180fe3f34: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4098;

    // 0x180fe3f3b: sub r8, r11
    r8 = t56;

    // 0x180fe3f3e: sub r8, rcx
    r8 = v6223;

    // 0x180fe3f41: sub r8, rbx
    r8 = t57;

    // 0x180fe3f4e: add rax, r8
    rax = t58;

    // 0x180fe3f51: mov r8, qword ptr [rbp - 0x68]
    r8 = v5644;

    // 0x180fe3f5c: add r11, rcx
    r11 = v6263;

    // 0x180fe3f6c: add rax, r8
    rax = v6281;

    // 0x180fe3f77: mov rax, qword ptr [rbp - 0x100]
    rax = v3963;

    // 0x180fe3f7e: imul rax, rsi
    rax = v6308;

    // 0x180fe3f82: add rax, qword ptr [rbp - 0x98]
    rax = t59;

    // 0x180fe3f91: mov rax, r14
    rax = v6050;

    // 0x180fe3f94: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4356;

    // 0x180fe3f9e: imul rax, rsi
    rax = v6337;

    // 0x180fe3fad: mov rax, qword ptr [rbp - 0x108]
    rax = v3992;

    // 0x180fe3fbc: mov rax, qword ptr [rbp - 0x60]
    rax = v5273;

    // 0x180fe3fd2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4124;

    // 0x180fe3fd9: imul rax, rcx
    rax = t60;

    // 0x180fe3fe1: add rax, rcx
    rax = v6396;

    // 0x180fe3ff6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4137;

    // 0x180fe4005: add rax, rcx
    rax = v6427;

    // 0x180fe401a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4612;

    // 0x180fe4026: add rax, rcx
    rax = v6458;

    // 0x180fe4029: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5352;

    // 0x180fe403d: mov r11, qword ptr [rbp - 0x40]
    r11 = v5334;

    // 0x180fe4052: sub rsi, rcx
    rsi = v6508;

    // 0x180fe4055: mov r8, qword ptr [rbp - 0x20]
    r8 = v3881;

    // 0x180fe405d: sub r13, rax
    r13 = t61;

    // 0x180fe4060: sub r13, rcx
    r13 = v6530;

    // 0x180fe4063: sub r13, rsi
    r13 = v6538;

    // 0x180fe4070: add rdx, r13
    rdx = t62;

    // 0x180fe4077: add rax, rcx
    rax = v6564;

    // 0x180fe407a: add rax, rsi
    rax = v6572;

    // 0x180fe408e: add rcx, rdx
    rcx = v6590;

    // 0x180fe40a7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5711;

    // 0x180fe40ab: sub r9, rdi
    r9 = v5693;

    // 0x180fe40b8: add rcx, r9
    rcx = v6637;

    // 0x180fe40c0: sub r9, rcx
    r9 = v6629;

    // 0x180fe40cd: add rdx, r9
    rdx = v6659;

    // 0x180fe40d4: sub r9, rdx
    r9 = v6651;

    // 0x180fe40e1: add rsi, r9
    rsi = v6681;

    // 0x180fe40e8: sub r9, rsi
    r9 = v6673;

    // 0x180fe40f5: add r8, r9
    r8 = v6703;

    // 0x180fe40fc: add rax, rbx
    rax = v6191;

    // 0x180fe40ff: add rax, qword ptr [rbp - 0x70]
    rax = v6717;

    // 0x180fe4103: add rax, rdi
    rax = v6725;

    // 0x180fe4106: add rax, rcx
    rax = v6733;

    // 0x180fe4109: add rax, rdx
    rax = v6741;

    // 0x180fe410c: add rax, rsi
    rax = v6749;

    // 0x180fe410f: add rax, r8
    rax = v6757;

    // 0x180fe412a: pop rbp
    rbp = v2057;

    // 0x180392d59: mov rsp, r12
    rsp = v6037;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5827;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6029;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6126;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6159;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5961;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6289;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6314;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6349;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6368;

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
    rax = v6381;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6406;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6437;

    // 0x180006dfe: mov rsi, r8
    rsi = v6823;

    // 0x180006e01: mov r10, rdx
    r10 = v6833;

    // 0x180006e04: mov r11, rcx
    r11 = v6831;

    // 0x180006e25: mov r8, r10
    r8 = v7001;

    // 0x180006e2c: mov r14, r8
    r14 = v7013;

    // 0x180006e33: mov rcx, r8
    rcx = v7013;

    // 0x180006e44: xor r14, r10
    r14 = 0x360eafe3aeb92b01;

    // 0x180006e47: mov r12, qword ptr [rsi + 0x10]
    r12 = 0x0;

    // 0x180006e4b: mov r15, qword ptr [rsi + 0x18]
    r15 = 0x0;

    // 0x180006e4f: mov rcx, r15
    rcx = v7062;

    // 0x180006e52: sub rcx, r12
    rcx = v7064;

    // 0x180006e55: lea rbp, [r12 + r11]
    rbp = v7003;

    // 0x180006e75: xor r13, rax
    r13 = 0x5cd50321f0300cc;

    // 0x180006e86: mov rdi, rax
    rdi = v7111;

    // 0x180006ea4: xor r11, rcx
    r11 = 0x56c7a462462dff68;

    // 0x180006eb1: mov r8, r15
    r8 = v7062;

    // 0x180006ebd: xor rax, r8
    rax = v7169;

    // 0x180006ec5: mov rax, rbp
    rax = v7074;

    // 0x180006ecb: add r8, r15
    r8 = v7062;

    // 0x180006ed1: cmova r8, rax
    r8 = v7194;

    // 0x180006ed5: mov rdi, r8
    rdi = v7217;

    // 0x180006ed8: lea rdx, [rdi + r11]
    rdx = 0x5c94f49465310037;

    // 0x180006efc: xor rcx, rax
    rcx = 0x1c2638ce43c368c3;

    // 0x180006f09: imul rax, r14
    rax = 0x94c7e3d3ea54ba39;

    // 0x180006f14: sub r8, rax
    r8 = 0xe27cbda051420664;

    // 0x180006f1c: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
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
    *(uint8_t*)0x7fff001fee7f = t70;
    *(uint8_t*)0x7fff001fee7e = t71;
    *(uint8_t*)0x7fff001fee7d = t72;
    *(uint8_t*)0x7fff001fee7c = t73;
    *(uint8_t*)0x7fff001fee7b = t74;
    *(uint8_t*)0x7fff001fee7a = t75;
    *(uint8_t*)0x7fff001fee79 = t76;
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
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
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
    *(uint8_t*)0x7fff001feebf = t84;
    *(uint8_t*)0x7fff001feebe = t85;
    *(uint8_t*)0x7fff001feebd = t86;
    *(uint8_t*)0x7fff001feebc = t87;
    *(uint8_t*)0x7fff001feebb = t88;
    *(uint8_t*)0x7fff001feeba = t89;
    *(uint8_t*)0x7fff001feeb9 = t90;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t91;
    *(uint8_t*)0x7fff001feec6 = t92;
    *(uint8_t*)0x7fff001feec5 = t93;
    *(uint8_t*)0x7fff001feec4 = t94;
    *(uint8_t*)0x7fff001feec3 = t95;
    *(uint8_t*)0x7fff001feec2 = t96;
    *(uint8_t*)0x7fff001feec1 = t97;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t98;
    *(uint8_t*)0x7fff001feee6 = t99;
    *(uint8_t*)0x7fff001feee5 = t100;
    *(uint8_t*)0x7fff001feee4 = t101;
    *(uint8_t*)0x7fff001feee3 = t102;
    *(uint8_t*)0x7fff001feee2 = t103;
    *(uint8_t*)0x7fff001feee1 = t104;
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
    *(uint8_t*)0x7fff001feeff = t105;
    *(uint8_t*)0x7fff001feefe = t106;
    *(uint8_t*)0x7fff001feefd = t107;
    *(uint8_t*)0x7fff001feefc = t108;
    *(uint8_t*)0x7fff001feefb = t109;
    *(uint8_t*)0x7fff001feefa = t110;
    *(uint8_t*)0x7fff001feef9 = t111;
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
    *(uint8_t*)0x7fff001fef0f = t112;
    *(uint8_t*)0x7fff001fef0e = t113;
    *(uint8_t*)0x7fff001fef0d = t114;
    *(uint8_t*)0x7fff001fef0c = t115;
    *(uint8_t*)0x7fff001fef0b = t116;
    *(uint8_t*)0x7fff001fef0a = t117;
    *(uint8_t*)0x7fff001fef09 = t118;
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
    *(uint8_t*)0x7fff001fef37 = t119;
    *(uint8_t*)0x7fff001fef36 = t120;
    *(uint8_t*)0x7fff001fef35 = t121;
    *(uint8_t*)0x7fff001fef34 = t122;
    *(uint8_t*)0x7fff001fef33 = t123;
    *(uint8_t*)0x7fff001fef32 = t124;
    *(uint8_t*)0x7fff001fef31 = t125;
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
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t133;
    *(uint8_t*)0x7fff001fef7e = t134;
    *(uint8_t*)0x7fff001fef7d = t135;
    *(uint8_t*)0x7fff001fef7c = t136;
    *(uint8_t*)0x7fff001fef7b = t137;
    *(uint8_t*)0x7fff001fef7a = t138;
    *(uint8_t*)0x7fff001fef79 = t139;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t140;
    *(uint8_t*)0x7fff001fefbe = t141;
    *(uint8_t*)0x7fff001fefbd = t142;
    *(uint8_t*)0x7fff001fefbc = t143;
    *(uint8_t*)0x7fff001fefbb = t144;
    *(uint8_t*)0x7fff001fefba = t145;
    *(uint8_t*)0x7fff001fefb9 = t146;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f87d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b3f128: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b3f139: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fe3415: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fe342e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180fe3454: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x180fe347b: cmp r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x180fe348a: cmp rdx, rcx
    *(bytes<0>*)<sym> = v2842;

    // 0x180fe34a0: cmp rdi, r13
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x180fe34a6: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v2955;

    // 0x180fe34ad: cmp ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x80000004;

    // 0x180fe34d0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x85b02978dc69b1ca;

    // 0x180fe34d9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3023;

    // 0x180fe34e7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4a331d44e8d09c2;

    // 0x180fe34fa: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4a331d44e8d09c1;

    // 0x180fe34fd: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0x43;
    *(uint8_t*)0x7fff001fedad = 0xd0;
    *(uint8_t*)0x7fff001fedac = 0xbb;
    *(uint8_t*)0x7fff001fedab = 0x2b;
    *(uint8_t*)0x7fff001fedaa = 0xf3;
    *(uint8_t*)0x7fff001feda9 = 0x5e;
    *(uint64_t*)0x7fff001feda8 = v2990;

    // 0x180fe350a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3080;

    // 0x180fe357c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3218;

    // 0x180fe3584: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3231;

    // 0x180fe3595: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3248;

    // 0x180fe35a6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3268;

    // 0x180fe35bd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3303;

    // 0x180fe35f4: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3182;

    // 0x180fe3607: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3401;

    // 0x180fe360e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3419;

    // 0x180fe3650: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd2359647d2e657ca;

    // 0x180fe3656: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3514;

    // 0x180fe36e4: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t147;
    *(uint8_t*)0x7fff001fed86 = t148;
    *(uint8_t*)0x7fff001fed85 = t149;
    *(uint8_t*)0x7fff001fed84 = t150;
    *(uint8_t*)0x7fff001fed83 = t151;
    *(uint8_t*)0x7fff001fed82 = t152;
    *(uint8_t*)0x7fff001fed81 = t153;
    *(uint64_t*)0x7fff001fed80 = v3531;

    // 0x180fe3710: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t154;
    *(uint8_t*)0x7fff001fedc6 = t155;
    *(uint8_t*)0x7fff001fedc5 = t156;
    *(uint8_t*)0x7fff001fedc4 = t157;
    *(uint8_t*)0x7fff001fedc3 = t158;
    *(uint8_t*)0x7fff001fedc2 = t159;
    *(uint8_t*)0x7fff001fedc1 = t160;
    *(uint64_t*)0x7fff001fedc0 = v3642;

    // 0x180fe377c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3849;

    // 0x180fe378a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3881;

    // 0x180fe3794: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3896;

    // 0x180fe37a2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3916;

    // 0x180fe37d6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t161;
    *(uint8_t*)0x7fff001fed36 = t162;
    *(uint8_t*)0x7fff001fed35 = t163;
    *(uint8_t*)0x7fff001fed34 = t164;
    *(uint8_t*)0x7fff001fed33 = t165;
    *(uint8_t*)0x7fff001fed32 = t166;
    *(uint8_t*)0x7fff001fed31 = t167;
    *(uint64_t*)0x7fff001fed30 = v3963;

    // 0x180fe37f2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t168;
    *(uint8_t*)0x7fff001fed2e = t169;
    *(uint8_t*)0x7fff001fed2d = t170;
    *(uint8_t*)0x7fff001fed2c = t171;
    *(uint8_t*)0x7fff001fed2b = t172;
    *(uint8_t*)0x7fff001fed2a = t173;
    *(uint8_t*)0x7fff001fed29 = t174;
    *(uint64_t*)0x7fff001fed28 = v3992;

    // 0x180fe37fc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xbc;
    *(uint8_t*)0x7fff001fee0e = 0xd9;
    *(uint8_t*)0x7fff001fee0d = 0x44;
    *(uint8_t*)0x7fff001fee0c = 0x38;
    *(uint8_t*)0x7fff001fee0b = 0xa6;
    *(uint8_t*)0x7fff001fee0a = 0xe3;
    *(uint8_t*)0x7fff001fee09 = 0xd7;
    *(uint64_t*)0x7fff001fee08 = v4007;

    // 0x180fe3804: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t175;
    *(uint8_t*)0x7fff001fed96 = t176;
    *(uint8_t*)0x7fff001fed95 = t177;
    *(uint8_t*)0x7fff001fed94 = t178;
    *(uint8_t*)0x7fff001fed93 = t179;
    *(uint8_t*)0x7fff001fed92 = t180;
    *(uint8_t*)0x7fff001fed91 = t181;
    *(uint64_t*)0x7fff001fed90 = v4020;

    // 0x180fe380f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t182;
    *(uint8_t*)0x7fff001fedce = t183;
    *(uint8_t*)0x7fff001fedcd = t184;
    *(uint8_t*)0x7fff001fedcc = t185;
    *(uint8_t*)0x7fff001fedcb = t186;
    *(uint8_t*)0x7fff001fedca = t187;
    *(uint8_t*)0x7fff001fedc9 = t188;
    *(uint64_t*)0x7fff001fedc8 = v4033;

    // 0x180fe3817: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v4046;

    // 0x180fe3822: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t189;
    *(uint8_t*)0x7fff001fed7e = t190;
    *(uint8_t*)0x7fff001fed7d = t191;
    *(uint8_t*)0x7fff001fed7c = t192;
    *(uint8_t*)0x7fff001fed7b = t193;
    *(uint8_t*)0x7fff001fed7a = t194;
    *(uint8_t*)0x7fff001fed79 = t195;
    *(uint64_t*)0x7fff001fed78 = v4059;

    // 0x180fe3830: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t196;
    *(uint8_t*)0x7fff001fed66 = t197;
    *(uint8_t*)0x7fff001fed65 = t198;
    *(uint8_t*)0x7fff001fed64 = t199;
    *(uint8_t*)0x7fff001fed63 = t200;
    *(uint8_t*)0x7fff001fed62 = t201;
    *(uint8_t*)0x7fff001fed61 = t202;
    *(uint64_t*)0x7fff001fed60 = v4072;

    // 0x180fe383e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4085;

    // 0x180fe384c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t203;
    *(uint8_t*)0x7fff001fed4e = t204;
    *(uint8_t*)0x7fff001fed4d = t205;
    *(uint8_t*)0x7fff001fed4c = t206;
    *(uint8_t*)0x7fff001fed4b = t207;
    *(uint8_t*)0x7fff001fed4a = t208;
    *(uint8_t*)0x7fff001fed49 = t209;
    *(uint64_t*)0x7fff001fed48 = v4098;

    // 0x180fe385a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v4111;

    // 0x180fe3868: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t210;
    *(uint8_t*)0x7fff001fed46 = t211;
    *(uint8_t*)0x7fff001fed45 = t212;
    *(uint8_t*)0x7fff001fed44 = t213;
    *(uint8_t*)0x7fff001fed43 = t214;
    *(uint8_t*)0x7fff001fed42 = t215;
    *(uint8_t*)0x7fff001fed41 = t216;
    *(uint64_t*)0x7fff001fed40 = v4124;

    // 0x180fe3876: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4137;

    // 0x180fe3881: mov qword ptr [rax + rbx], r12
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x180fe3899: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x8e;
    *(uint8_t*)0x7fff001fed9e = 0x6e;
    *(uint8_t*)0x7fff001fed9d = 0x81;
    *(uint8_t*)0x7fff001fed9c = 0x30;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0x28;
    *(uint8_t*)0x7fff001fed99 = 0xdd;
    *(uint64_t*)0x7fff001fed98 = v4173;

    // 0x180fe390d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4313;

    // 0x180fe3911: cmp rcx, r13
    *(bytes<0>*)<sym> = 0x1000;

    // 0x180fe3921: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x10;
    *(uint64_t*)0x7fff001feda0 = v4356;

    // 0x180fe39fb: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x6d;
    *(uint8_t*)0x7fff001fedbe = 0xcc;
    *(uint8_t*)0x7fff001fedbd = 0xaa;
    *(uint8_t*)0x7fff001fedbc = 0xf3;
    *(uint8_t*)0x7fff001fedbb = 0xeb;
    *(uint8_t*)0x7fff001fedba = 0x93;
    *(uint8_t*)0x7fff001fedb9 = 0xab;
    *(uint64_t*)0x7fff001fedb8 = v4612;

    // 0x180fe3a4e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x170434d2b0793a88;

    // 0x180fe3a51: mov qword ptr [r15 + r11], rbx
    *(uint64_t*)0x7fff001fed20 = v4320;

    // 0x180fe3a5f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4739;

    // 0x180fe3a7a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf00a20fb7aa1523a;

    // 0x180fe3aaf: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x10;
    *(uint64_t*)0x7fff001fed20 = v4363;

    // 0x180fe3b39: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4984;

    // 0x180fe3b91: cmp r9, rax
    *(bytes<0>*)<sym> = 0x45de8d394b38591;

    // 0x180fe3c2c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5273;

    // 0x180fe3c68: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xeb;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0xf8;
    *(uint8_t*)0x7fff001fedb4 = 0xb2;
    *(uint8_t*)0x7fff001fedb3 = 0x8b;
    *(uint8_t*)0x7fff001fedb2 = 0x38;
    *(uint8_t*)0x7fff001fedb1 = 0x25;
    *(uint64_t*)0x7fff001fedb0 = v5352;

    // 0x180fe3cb9: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5334;

    // 0x180fe3d14: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xdb;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0xfa;
    *(uint8_t*)0x7fff001fede4 = 0x31;
    *(uint8_t*)0x7fff001fede3 = 0x9a;
    *(uint8_t*)0x7fff001fede2 = 0xef;
    *(uint8_t*)0x7fff001fede1 = 0x10;
    *(uint64_t*)0x7fff001fede0 = v5571;

    // 0x180fe3d30: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5241;

    // 0x180fe3d47: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5644;

    // 0x180fe3d6b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5678;

    // 0x180fe3d83: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5711;

    // 0x180fe3de7: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = 0xdb;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x31;
    *(uint8_t*)0x7fff001fee43 = 0x9a;
    *(uint8_t*)0x7fff001fee42 = 0xef;
    *(uint8_t*)0x7fff001fee41 = 0x10;
    *(uint64_t*)0x7fff001fee40 = v5579;

    // 0x180fe3dea: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t217;
    *(uint8_t*)0x7fff001fee7e = t218;
    *(uint8_t*)0x7fff001fee7d = t219;
    *(uint8_t*)0x7fff001fee7c = t220;
    *(uint8_t*)0x7fff001fee7b = t221;
    *(uint8_t*)0x7fff001fee7a = t222;
    *(uint8_t*)0x7fff001fee79 = t223;
    *(uint64_t*)0x7fff001fee78 = v5827;

    // 0x180fe3e8a: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6029;

    // 0x180fe3ecf: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint64_t*)0x7fff001feec0 = v6126;

    // 0x180fe3ef7: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6159;

    // 0x180fe3eff: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t224;
    *(uint8_t*)0x7fff001feefe = t225;
    *(uint8_t*)0x7fff001feefd = t226;
    *(uint8_t*)0x7fff001feefc = t227;
    *(uint8_t*)0x7fff001feefb = t228;
    *(uint8_t*)0x7fff001feefa = t229;
    *(uint8_t*)0x7fff001feef9 = t230;
    *(uint64_t*)0x7fff001feef8 = v5961;

    // 0x180fe3f6f: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x30;
    *(uint8_t*)0x7fff001fef09 = 0x3e;
    *(uint64_t*)0x7fff001fef08 = v6289;

    // 0x180fe3f89: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t231;
    *(uint8_t*)0x7fff001fef36 = t232;
    *(uint8_t*)0x7fff001fef35 = t233;
    *(uint8_t*)0x7fff001fef34 = t234;
    *(uint8_t*)0x7fff001fef33 = t235;
    *(uint8_t*)0x7fff001fef32 = t236;
    *(uint8_t*)0x7fff001fef31 = t237;
    *(uint64_t*)0x7fff001fef30 = v6314;

    // 0x180fe3fa5: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6349;

    // 0x180fe3fb4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
    *(uint64_t*)0x7fff001fef60 = v6368;

    // 0x180fe3fc0: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6381;

    // 0x180fe3fe4: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t245;
    *(uint8_t*)0x7fff001fefbe = t246;
    *(uint8_t*)0x7fff001fefbd = t247;
    *(uint8_t*)0x7fff001fefbc = t248;
    *(uint8_t*)0x7fff001fefbb = t249;
    *(uint8_t*)0x7fff001fefba = t250;
    *(uint8_t*)0x7fff001fefb9 = t251;
    *(uint64_t*)0x7fff001fefb8 = v6406;

    // 0x180fe4008: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6437;

    // 0x180fe4091: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6602;

    // 0x180392d5c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x180392d61;

    // 0x180392d69: call 0x180006dee
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x180392d6e;

    // 0x180006dee: push r15
    *(uint8_t*)0x7fff001feff7 = t252;
    *(uint8_t*)0x7fff001feff6 = t253;
    *(uint8_t*)0x7fff001feff5 = t254;
    *(uint8_t*)0x7fff001feff4 = t255;
    *(uint8_t*)0x7fff001feff3 = t256;
    *(uint8_t*)0x7fff001feff2 = t257;
    *(uint8_t*)0x7fff001feff1 = t258;
    *(uint64_t*)0x7fff001feff0 = v6839;

    // 0x180006df0: push r14
    *(uint8_t*)0x7fff001fefef = t259;
    *(uint8_t*)0x7fff001fefee = t260;
    *(uint8_t*)0x7fff001fefed = t261;
    *(uint8_t*)0x7fff001fefec = t262;
    *(uint8_t*)0x7fff001fefeb = t263;
    *(uint8_t*)0x7fff001fefea = t264;
    *(uint8_t*)0x7fff001fefe9 = t265;
    *(uint64_t*)0x7fff001fefe8 = v6843;

    // 0x180006df2: push r13
    *(uint8_t*)0x7fff001fefe7 = t266;
    *(uint8_t*)0x7fff001fefe6 = t267;
    *(uint8_t*)0x7fff001fefe5 = t268;
    *(uint8_t*)0x7fff001fefe4 = t269;
    *(uint8_t*)0x7fff001fefe3 = t270;
    *(uint8_t*)0x7fff001fefe2 = t271;
    *(uint8_t*)0x7fff001fefe1 = t272;
    *(uint64_t*)0x7fff001fefe0 = v6863;

    // 0x180006df4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6853;

    // 0x180006df6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t273;
    *(uint8_t*)0x7fff001fefd6 = t274;
    *(uint8_t*)0x7fff001fefd5 = t275;
    *(uint8_t*)0x7fff001fefd4 = t276;
    *(uint8_t*)0x7fff001fefd3 = t277;
    *(uint8_t*)0x7fff001fefd2 = t278;
    *(uint8_t*)0x7fff001fefd1 = t279;
    *(uint64_t*)0x7fff001fefd0 = v6859;

    // 0x180006df7: push rdi
    *(uint8_t*)0x7fff001fefcf = t280;
    *(uint8_t*)0x7fff001fefce = t281;
    *(uint8_t*)0x7fff001fefcd = t282;
    *(uint8_t*)0x7fff001fefcc = t283;
    *(uint8_t*)0x7fff001fefcb = t284;
    *(uint8_t*)0x7fff001fefca = t285;
    *(uint8_t*)0x7fff001fefc9 = t286;
    *(uint64_t*)0x7fff001fefc8 = v6817;

    // 0x180006df8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t287;
    *(uint8_t*)0x7fff001fefc6 = t288;
    *(uint8_t*)0x7fff001fefc5 = t289;
    *(uint8_t*)0x7fff001fefc4 = t290;
    *(uint8_t*)0x7fff001fefc3 = t291;
    *(uint8_t*)0x7fff001fefc2 = t292;
    *(uint8_t*)0x7fff001fefc1 = t293;
    *(uint64_t*)0x7fff001fefc0 = v6873;

    // 0x180006df9: push rbx
    *(uint8_t*)0x7fff001fefbf = t294;
    *(uint8_t*)0x7fff001fefbe = t295;
    *(uint8_t*)0x7fff001fefbd = t296;
    *(uint8_t*)0x7fff001fefbc = t297;
    *(uint8_t*)0x7fff001fefbb = t298;
    *(uint8_t*)0x7fff001fefba = t299;
    *(uint8_t*)0x7fff001fefb9 = t300;
    *(uint64_t*)0x7fff001fefb8 = v6851;

    // 0x180006e59: cmp r11, rcx
    *(bytes<0>*)<sym> = v7003;

    // 0x180006e62: mov qword ptr [rsp + 0x30], r11
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7003;

    // 0x180006ea7: test rbp, rbp
    *(bytes<0>*)<sym> = v7074;

    // 0x180006eaa: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x30;
    *(uint8_t*)0x7fff001fefa9 = 0x3e;
    *(uint64_t*)0x7fff001fefa8 = v6845;

    // 0x180006ec0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5739174cd46e8fdf;

    // 0x180006ece: cmp rax, r8
    *(bytes<0>*)<sym> = v7194;

    // 0x180006ef4: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7001;

    // 0x180006f17: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fefb7 = 0x56;
    *(uint8_t*)0x7fff001fefb6 = 0xc7;
    *(uint8_t*)0x7fff001fefb5 = 0xa4;
    *(uint8_t*)0x7fff001fefb4 = 0x62;
    *(uint8_t*)0x7fff001fefb3 = 0x46;
    *(uint8_t*)0x7fff001fefb2 = 0x2d;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v7132;

    // 0x180006f1c: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x6f;
    *(uint64_t*)0x7fff001fef68 = 0x180006f1f;

    // 0xe27cbda051421e54: add byte ptr [rax], al
    *(uint8_t*)0x94c7e3d3ea54ba39 = 0x71;
```
