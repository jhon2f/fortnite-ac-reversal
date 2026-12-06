# Devirtualized pseudocode — chain bdll_1803bcf66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bcf66` |
| seed | `0xb1b4ab9d567b2c0c` |
| insns_emulated | `841` |
| expected_insns | `747` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 757 |
| raw mem_writes | 967 |
| stmts after lifting | 1724 |
| constant-only writes before fold | 1029 |
| constant-only writes after fold  | 1029 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 446 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xf268ca3d8466f715
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3299 ^ v3286)
    t2 = (v3446 ^ v3444)
    t3 = (v3450 * v3444)
    t4 = (v3461 >> 0x3c)
    t5 = (v3470 >> 0x20)
    t6 = (v3472 >> (zext<64>(extract<7:0>(v3463)) & 0x3f))
    t7 = (v3479 ^ v3457)
    t8 = (v3506 * v3444)
    t9 = (v3517 ^ v3519)
   t10 = (v3521 * v3519)
   t11 = (v3532 >> 0x3c)
   t12 = (v3541 >> 0x20)
   t13 = (v3543 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t14 = (v3550 ^ v3528)
   t15 = (v3557 * v3519)
   t16 = (v3564 ^ v3513)
   t17 = (v3575 ^ v3568)
   t18 = (v3584 ^ v3586)
   t19 = (v3588 * v3586)
   t20 = (v3599 >> 0x3c)
   t21 = (v3608 >> 0x20)
   t22 = (v3610 >> (zext<64>(extract<7:0>(v3601)) & 0x3f))
   t23 = (v3617 ^ v3595)
   t24 = (v3624 * v3586)
   t25 = (v3631 ^ v3513)
   t26 = (v3642 ^ v3657)
   t27 = (v3659 * v3657)
   t28 = (v3670 >> 0x3c)
   t29 = (v3679 >> 0x20)
   t30 = (v3681 >> (zext<64>(extract<7:0>(v3672)) & 0x3f))
   t31 = (v3695 ^ v3635)
   t32 = (v3697 | v3577)
   t33 = (v3688 ^ v3666)
   t34 = (v3711 * v3657)
   t35 = (v3718 ^ v3513)
   t36 = (v3729 ^ v3722)
   t37 = (v3731 | v3704)
   t38 = concat(0x0, ((v3790 == 1) ? 0x1 : 0x0))
   t39 = (v3796 ^ v3798)
   t40 = (v3800 * v3798)
   t41 = (v3811 >> 0x3c)
   t42 = (v3820 >> 0x20)
   t43 = (v3822 >> (zext<64>(extract<7:0>(v3813)) & 0x3f))
   t44 = (v3829 ^ v3807)
   t45 = (v3854 * v3798)
   t46 = (v3861 ^ v3513)
   t47 = (v3901 + v3893)
   t48 = (v3954 ^ v3952)
   t49 = (v3958 * v3952)
   t50 = (v3969 >> 0x3c)
   t51 = (v3978 >> 0x20)
   t52 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t53 = (v3987 ^ v3965)
   t54 = (v4003 ^ v4001)
   t55 = (v4005 * v4001)
   t56 = (v4016 >> 0x3c)
   t57 = (v4025 >> 0x20)
   t58 = (v4027 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t59 = (v3994 * v3952)
   t60 = (v4034 ^ v4012)
   t61 = (v4045 * v4001)
   t62 = (v4052 ^ v4041)
   t63 = (v4065 ^ v4063)
   t64 = (v4067 * v4063)
   t65 = (v4078 >> 0x3c)
   t66 = (v4087 >> 0x20)
   t67 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t68 = (v4103 ^ v4056)
   t69 = (v4096 ^ v4074)
   t70 = (v4112 * v4063)
   t71 = (v4119 ^ v4041)
   t72 = (v4130 ^ v4123)
   t73 = (v4132 | v4105)
   t74 = (v4148 ^ v4146)
   t75 = (v4161 * v4146)
   t76 = (v4172 >> 0x3c)
   t77 = (v4181 >> 0x20)
   t78 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t79 = (v4190 ^ v4168)
   t80 = (v4197 * v4146)
   t81 = (v4204 ^ v4041)
   t82 = (v4215 ^ v4208)
   t83 = (v4217 | v4139)
   t84 = concat(0x0, ((v4274 == 1) ? 0x1 : 0x0))
   t85 = (v4298 ^ v4296)
   t86 = (v4300 * v4296)
   t87 = (v4311 >> 0x3c)
   t88 = (v4320 >> 0x20)
   t89 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t90 = (v4329 ^ v4307)
   t91 = (v4336 * v4296)
   t92 = (v4343 ^ v4041)
   t93 = (v4396 + v4388)
   t94 = concat(extract<63:8>(v4347), 0x0)
   t95 = (v5028 >> 0x3d)
   t96 = zext<?>(v5222)
   t97 = (v5214 ^ v3286)
   t98 = (v5246 | v5244)
   t99 = -(v5248)
  t100 = (v5255 + v5223)
  t101 = (v5263 + 0x1ff)
  t102 = (v5223 + v5244)
  t103 = concat(0x0, ((v5296 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5312)
  t105 = (v5321 & v5271)
  t106 = (v5313 << 0x27)
  t107 = (v5323 | v5330)
  t108 = -(v5225)
  t109 = (v5358 * v5337)
  t110 = (v5337 + v5350)
  t111 = (v5360 + v5350)
  t112 = (v5380 + v5350)
  t113 = (v5392 + v5350)
  t114 = (v5471 + v5463)
  t115 = (v5581 ^ v5667)
  t116 = (v5667 - v5676)
  t117 = (v5713 * v5676)
  t118 = (v5709 + v5676)
  t119 = (v5896 - v3319)
  t120 = (v5906 + v5898)
  t121 = (v5916 * v5918)
  t122 = (v5918 - v5924)
  t123 = (v5920 - v5924)
  t124 = (v6281 + v4347)
  t125 = (v6590 * v6588)
  t126 = (v6596 >> 0x20)
  t127 = (v6605 >> 0x3c)
  t128 = (v6598 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t129 = (v6614 ^ v6592)
  t130 = (v6621 * v6588)
  t131 = (v6628 ^ v6476)
  t132 = (v6639 * v6632)
  t133 = (v6645 ^ v6641)
  t134 = (v6654 * v6632)
  t135 = (v6660 ^ v6656)
  t136 = (v6669 * v6632)
  t137 = (v6675 ^ v6671)
  t138 = extract<63:56>(v2059)
  t139 = extract<55:48>(v2059)
  t140 = extract<47:40>(v2059)
  t141 = extract<39:32>(v2059)
  t142 = extract<31:24>(v2059)
  t143 = extract<23:16>(v2059)
  t144 = extract<15:8>(v2059)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2054)
  t181 = extract<55:48>(v2054)
  t182 = extract<47:40>(v2054)
  t183 = extract<39:32>(v2054)
  t184 = extract<31:24>(v2054)
  t185 = extract<23:16>(v2054)
  t186 = extract<15:8>(v2054)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2247)
  t195 = extract<55:48>(v2247)
  t196 = extract<47:40>(v2247)
  t197 = extract<39:32>(v2247)
  t198 = extract<31:24>(v2247)
  t199 = extract<23:16>(v2247)
  t200 = extract<15:8>(v2247)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2053)
  t209 = extract<55:48>(v2053)
  t210 = extract<47:40>(v2053)
  t211 = extract<39:32>(v2053)
  t212 = extract<31:24>(v2053)
  t213 = extract<23:16>(v2053)
  t214 = extract<15:8>(v2053)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v3286)
  t223 = extract<55:48>(v3286)
  t224 = extract<47:40>(v3286)
  t225 = extract<39:32>(v3286)
  t226 = extract<31:24>(v3286)
  t227 = extract<23:16>(v3286)
  t228 = extract<15:8>(v3286)
  t229 = extract<63:56>(v3301)
  t230 = extract<55:48>(v3301)
  t231 = extract<47:40>(v3301)
  t232 = extract<39:32>(v3301)
  t233 = extract<31:24>(v3301)
  t234 = extract<23:16>(v3301)
  t235 = extract<15:8>(v3301)
  t236 = extract<63:56>(v3448)
  t237 = extract<55:48>(v3448)
  t238 = extract<47:40>(v3448)
  t239 = extract<39:32>(v3448)
  t240 = extract<31:24>(v3448)
  t241 = extract<23:16>(v3448)
  t242 = extract<15:8>(v3448)
  t243 = extract<63:56>(v3865)
  t244 = extract<55:48>(v3865)
  t245 = extract<47:40>(v3865)
  t246 = extract<39:32>(v3865)
  t247 = extract<31:24>(v3865)
  t248 = extract<23:16>(v3865)
  t249 = extract<15:8>(v3865)
  t250 = extract<63:56>(v3956)
  t251 = extract<55:48>(v3956)
  t252 = extract<47:40>(v3956)
  t253 = extract<39:32>(v3956)
  t254 = extract<31:24>(v3956)
  t255 = extract<23:16>(v3956)
  t256 = extract<15:8>(v3956)
  t257 = extract<63:56>(v4347)
  t258 = extract<55:48>(v4347)
  t259 = extract<47:40>(v4347)
  t260 = extract<39:32>(v4347)
  t261 = extract<31:24>(v4347)
  t262 = extract<23:16>(v4347)
  t263 = extract<15:8>(v4347)
  t264 = extract<63:56>(v4785)
  t265 = extract<55:48>(v4785)
  t266 = extract<47:40>(v4785)
  t267 = extract<39:32>(v4785)
  t268 = extract<31:24>(v4785)
  t269 = extract<23:16>(v4785)
  t270 = extract<15:8>(v4785)
  t271 = extract<63:56>(v4798)
  t272 = extract<55:48>(v4798)
  t273 = extract<47:40>(v4798)
  t274 = extract<39:32>(v4798)
  t275 = extract<31:24>(v4798)
  t276 = extract<23:16>(v4798)
  t277 = extract<15:8>(v4798)
  t278 = extract<63:56>(v5030)
  t279 = extract<55:48>(v5030)
  t280 = extract<47:40>(v5030)
  t281 = extract<39:32>(v5030)
  t282 = extract<31:24>(v5030)
  t283 = extract<23:16>(v5030)
  t284 = extract<15:8>(v5030)
  t285 = extract<31:0>(v5087)
  t286 = (v5279 - v5244)
  t287 = (v5279 - v5271)
  t288 = (extract<31:0>(v5302) - zext<?>(v5306))
  t289 = extract<63:56>(v5551)
  t290 = extract<55:48>(v5551)
  t291 = extract<47:40>(v5551)
  t292 = extract<39:32>(v5551)
  t293 = extract<31:24>(v5551)
  t294 = extract<23:16>(v5551)
  t295 = extract<15:8>(v5551)
  t296 = extract<63:56>(v5719)
  t297 = extract<55:48>(v5719)
  t298 = extract<47:40>(v5719)
  t299 = extract<39:32>(v5719)
  t300 = extract<31:24>(v5719)
  t301 = extract<23:16>(v5719)
  t302 = extract<15:8>(v5719)
  t303 = extract<63:56>(v6169)
  t304 = extract<55:48>(v6169)
  t305 = extract<47:40>(v6169)
  t306 = extract<39:32>(v6169)
  t307 = extract<31:24>(v6169)
  t308 = extract<23:16>(v6169)
  t309 = extract<15:8>(v6169)
  t310 = extract<63:56>(v6512)
  t311 = extract<55:48>(v6512)
  t312 = extract<47:40>(v6512)
  t313 = extract<39:32>(v6512)
  t314 = extract<31:24>(v6512)
  t315 = extract<23:16>(v6512)
  t316 = extract<15:8>(v6512)
  t317 = extract<63:56>(v6504)
  t318 = extract<55:48>(v6504)
  t319 = extract<47:40>(v6504)
  t320 = extract<39:32>(v6504)
  t321 = extract<31:24>(v6504)
  t322 = extract<23:16>(v6504)
  t323 = extract<15:8>(v6504)
  t324 = (v6662 & v6647)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181308635: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805b961f: mov rbp, rsp
    rbp = v2770;

    // 0x1805b9629: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1805b962e: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1805b9636: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805b9680: mov rdx, rcx
    rdx = v2858;

    // 0x1805b96a1: add r9, rsi
    r9 = v2890;

    // 0x1805b96b5: mov rdx, rcx
    rdx = v2858;

    // 0x1805b96cf: add r9, rsi
    r9 = v2961;

    // 0x1805b96fa: mov r9, rsi
    r9 = v3019;

    // 0x1805b9707: mov r8, r15
    r8 = v2794;

    // 0x1805b970a: xor r8, rdi
    r8 = v3029;

    // 0x1805b9711: mov rcx, r8
    rcx = v3040;

    // 0x1805b9718: mov rsi, r8
    rsi = v3040;

    // 0x1805b9722: add r9, rdx
    r9 = v3027;

    // 0x1805b973a: mov rdi, r15
    rdi = v2794;

    // 0x1805b973d: xor rdi, rdx
    rdi = v3099;

    // 0x1805b9744: mov rcx, rdi
    rcx = v3110;

    // 0x1805b974b: mov r8, rdi
    r8 = v3110;

    // 0x1805b9758: mov r10, r8
    r10 = v3139;

    // 0x1805b9765: mov r9, r15
    r9 = v2794;

    // 0x1805b9768: xor r9, r8
    r9 = v3148;

    // 0x1805b976f: mov rcx, r9
    rcx = v3159;

    // 0x1805b9776: mov rdi, r9
    rdi = v3159;

    // 0x1805b9798: mov r8, r15
    r8 = v2794;

    // 0x1805b979b: xor r8, rdx
    r8 = v3210;

    // 0x1805b97a2: mov rcx, r8
    rcx = v3221;

    // 0x1805b97a9: mov r9, r8
    r9 = v3221;

    // 0x1805b97d7: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1805b97e3: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1805b97eb: xor rdx, rdi
    rdx = t1;

    // 0x1805b981c: mov r9, r15
    r9 = v2794;

    // 0x1805b981f: xor r9, r8
    r9 = v3363;

    // 0x1805b9826: mov rcx, r9
    rcx = v3374;

    // 0x1805b982d: mov r10, r9
    r10 = v3374;

    // 0x1805b9854: mov r10, rsi
    r10 = v3438;

    // 0x1805b9857: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805b9866: mov r9, rcx
    r9 = v3442;

    // 0x1805b9869: mov r11, rcx
    r11 = v3442;

    // 0x1805b986c: xor r9, r8
    r9 = t2;

    // 0x1805b986f: imul r9, r8
    r9 = t3;

    // 0x1805b9873: mov rcx, r9
    rcx = v3457;

    // 0x1805b9876: shr rcx, 0x3c
    rcx = t4;

    // 0x1805b987a: mov rsi, r9
    rsi = v3457;

    // 0x1805b987d: shr rsi, 0x20
    rsi = t5;

    // 0x1805b9881: shr rsi, cl
    rsi = t6;

    // 0x1805b9887: mov rbx, r10
    rbx = v3486;

    // 0x1805b988e: xor rsi, r9
    rsi = t7;

    // 0x1805b9891: imul rsi, r8
    rsi = t8;

    // 0x1805b9895: mov rdi, r11
    rdi = v3448;

    // 0x1805b98a2: xor rdi, r8
    rdi = t9;

    // 0x1805b98a5: imul rdi, r8
    rdi = t10;

    // 0x1805b98a9: mov rcx, rdi
    rcx = v3528;

    // 0x1805b98ac: shr rcx, 0x3c
    rcx = t11;

    // 0x1805b98b0: mov r9, rdi
    r9 = v3528;

    // 0x1805b98b3: shr r9, 0x20
    r9 = t12;

    // 0x1805b98b7: shr r9, cl
    r9 = t13;

    // 0x1805b98ba: xor r9, rdi
    r9 = t14;

    // 0x1805b98bd: imul r9, r8
    r9 = t15;

    // 0x1805b98c1: xor r9, rsi
    r9 = t16;

    // 0x1805b98ce: xor rdi, r9
    rdi = t17;

    // 0x1805b98d1: mov r9, r11
    r9 = v3448;

    // 0x1805b98de: xor r9, r10
    r9 = t18;

    // 0x1805b98e1: imul r9, r10
    r9 = t19;

    // 0x1805b98e5: mov rcx, r9
    rcx = v3595;

    // 0x1805b98e8: shr rcx, 0x3c
    rcx = t20;

    // 0x1805b98ec: mov r8, r9
    r8 = v3595;

    // 0x1805b98ef: shr r8, 0x20
    r8 = t21;

    // 0x1805b98f3: shr r8, cl
    r8 = t22;

    // 0x1805b98f6: xor r8, r9
    r8 = t23;

    // 0x1805b98f9: imul r8, r10
    r8 = t24;

    // 0x1805b98fd: xor r8, rsi
    r8 = t25;

    // 0x1805b9900: mov r9, r11
    r9 = v3448;

    // 0x1805b9903: mov r13, r11
    r13 = v3448;

    // 0x1805b9914: xor r9, r10
    r9 = t26;

    // 0x1805b9917: imul r9, r10
    r9 = t27;

    // 0x1805b991b: mov rcx, r9
    rcx = v3666;

    // 0x1805b991e: shr rcx, 0x3c
    rcx = t28;

    // 0x1805b9922: mov r11, r9
    r11 = v3666;

    // 0x1805b9925: shr r11, 0x20
    r11 = t29;

    // 0x1805b9929: shr r11, cl
    r11 = t30;

    // 0x1805b9936: xor rcx, r8
    rcx = t31;

    // 0x1805b9939: or rcx, rdi
    rcx = t32;

    // 0x1805b993c: xor r11, r9
    r11 = t33;

    // 0x1805b993f: imul r11, r10
    r11 = t34;

    // 0x1805b9943: xor r11, rsi
    r11 = t35;

    // 0x1805b9950: xor r8, r11
    r8 = t36;

    // 0x1805b9957: mov rbx, r14
    rbx = v2796;

    // 0x1805b996e: sub rdi, rdx
    rdi = v3764;

    // 0x1805b9978: or r8, rcx
    r8 = t37;

    // 0x1805b997b: sete r9b
    r9 = t38;

    // 0x1805b997f: mov r11, r9
    r11 = v3792;

    // 0x1805b9982: mov r8, r13
    r8 = v3644;

    // 0x1805b998f: xor r8, r9
    r8 = t39;

    // 0x1805b9992: imul r8, r9
    r8 = t40;

    // 0x1805b9996: mov rcx, r8
    rcx = v3807;

    // 0x1805b9999: shr rcx, 0x3c
    rcx = t41;

    // 0x1805b999d: mov r10, r8
    r10 = v3807;

    // 0x1805b99a0: shr r10, 0x20
    r10 = t42;

    // 0x1805b99a4: shr r10, cl
    r10 = t43;

    // 0x1805b99ae: xor r10, r8
    r10 = t44;

    // 0x1805b99b1: imul r10, r9
    r10 = t45;

    // 0x1805b99b5: xor r10, rsi
    r10 = t46;

    // 0x1805b99bf: add rdi, rdx
    rdi = v3738;

    // 0x1805b99c2: mov rax, r10
    rax = v3865;

    // 0x1805b99c5: sub rax, rdi
    rax = v3891;

    // 0x1805b99d2: add rcx, rax
    rcx = t47;

    // 0x1805b99d9: mov rdx, rcx
    rdx = v3911;

    // 0x1805b99eb: mov r11, r14
    r11 = v2796;

    // 0x1805b99f1: mov r10, rcx
    r10 = v3936;

    // 0x1805b99f4: add rdx, rdi
    rdx = v3883;

    // 0x1805b99f7: mov r13, rdx
    r13 = v3940;

    // 0x1805b99fa: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805b9a09: mov rsi, rcx
    rsi = v3950;

    // 0x1805b9a0c: mov r8, rcx
    r8 = v3950;

    // 0x1805b9a0f: xor rsi, rax
    rsi = t48;

    // 0x1805b9a12: imul rsi, rax
    rsi = t49;

    // 0x1805b9a16: mov rcx, rsi
    rcx = v3965;

    // 0x1805b9a19: shr rcx, 0x3c
    rcx = t50;

    // 0x1805b9a1d: mov rdx, rsi
    rdx = v3965;

    // 0x1805b9a20: shr rdx, 0x20
    rdx = t51;

    // 0x1805b9a24: shr rdx, cl
    rdx = t52;

    // 0x1805b9a27: xor rdx, rsi
    rdx = t53;

    // 0x1805b9a34: mov r9, r8
    r9 = v3956;

    // 0x1805b9a37: xor r9, rdi
    r9 = t54;

    // 0x1805b9a3a: imul r9, rdi
    r9 = t55;

    // 0x1805b9a3e: mov rcx, r9
    rcx = v4012;

    // 0x1805b9a41: shr rcx, 0x3c
    rcx = t56;

    // 0x1805b9a45: mov rsi, r9
    rsi = v4012;

    // 0x1805b9a48: shr rsi, 0x20
    rsi = t57;

    // 0x1805b9a4c: shr rsi, cl
    rsi = t58;

    // 0x1805b9a4f: imul rdx, rax
    rdx = t59;

    // 0x1805b9a53: xor rsi, r9
    rsi = t60;

    // 0x1805b9a56: imul rsi, rdi
    rsi = t61;

    // 0x1805b9a5a: xor rsi, rdx
    rsi = t62;

    // 0x1805b9a67: mov rdi, r8
    rdi = v3956;

    // 0x1805b9a6a: xor rdi, rax
    rdi = t63;

    // 0x1805b9a6d: imul rdi, rax
    rdi = t64;

    // 0x1805b9a71: mov rcx, rdi
    rcx = v4074;

    // 0x1805b9a74: shr rcx, 0x3c
    rcx = t65;

    // 0x1805b9a78: mov r9, rdi
    r9 = v4074;

    // 0x1805b9a7b: shr r9, 0x20
    r9 = t66;

    // 0x1805b9a7f: shr r9, cl
    r9 = t67;

    // 0x1805b9a8c: xor rcx, rsi
    rcx = t68;

    // 0x1805b9a8f: xor r9, rdi
    r9 = t69;

    // 0x1805b9a92: imul r9, rax
    r9 = t70;

    // 0x1805b9a96: xor r9, rdx
    r9 = t71;

    // 0x1805b9aa3: xor rax, r9
    rax = t72;

    // 0x1805b9aa6: or rax, rcx
    rax = t73;

    // 0x1805b9ab3: mov rdi, r8
    rdi = v3956;

    // 0x1805b9aba: xor rdi, rsi
    rdi = t74;

    // 0x1805b9abd: imul rdi, rsi
    rdi = t75;

    // 0x1805b9ac1: mov rcx, rdi
    rcx = v4168;

    // 0x1805b9ac4: shr rcx, 0x3c
    rcx = t76;

    // 0x1805b9ac8: mov r9, rdi
    r9 = v4168;

    // 0x1805b9acb: shr r9, 0x20
    r9 = t77;

    // 0x1805b9acf: shr r9, cl
    r9 = t78;

    // 0x1805b9ad2: xor r9, rdi
    r9 = t79;

    // 0x1805b9ad5: imul r9, rsi
    r9 = t80;

    // 0x1805b9ad9: xor r9, rdx
    r9 = t81;

    // 0x1805b9ae6: xor rcx, r9
    rcx = t82;

    // 0x1805b9aec: mov rdi, r10
    rdi = v3938;

    // 0x1805b9afc: sub r14, r13
    r14 = v4235;

    // 0x1805b9b0c: or rcx, rax
    rcx = t83;

    // 0x1805b9b0f: sete sil
    rsi = t84;

    // 0x1805b9b23: mov rsi, r8
    rsi = v3956;

    // 0x1805b9b26: xor rsi, rax
    rsi = t85;

    // 0x1805b9b29: imul rsi, rax
    rsi = t86;

    // 0x1805b9b2d: mov rcx, rsi
    rcx = v4307;

    // 0x1805b9b30: shr rcx, 0x3c
    rcx = t87;

    // 0x1805b9b34: mov r9, rsi
    r9 = v4307;

    // 0x1805b9b37: shr r9, 0x20
    r9 = t88;

    // 0x1805b9b3b: shr r9, cl
    r9 = t89;

    // 0x1805b9b3e: xor r9, rsi
    r9 = t90;

    // 0x1805b9b41: imul r9, rax
    r9 = t91;

    // 0x1805b9b45: xor r9, rdx
    r9 = t92;

    // 0x1805b9b4f: mov rax, r9
    rax = v4347;

    // 0x1805b9b52: mov r8, r13
    r8 = v3948;

    // 0x1805b9b59: sub rax, r13
    rax = v4365;

    // 0x1805b9b5c: sub rax, r14
    rax = v4380;

    // 0x1805b9b69: add r10, rax
    r10 = t93;

    // 0x1805b9b7a: mov rdi, r11
    rdi = v3934;

    // 0x1805b9b84: seta r9b
    r9 = t94;

    // 0x1805b9b92: mov r13, r15
    r13 = v2794;

    // 0x1805b9b95: mov rsi, r15
    rsi = v2794;

    // 0x1805b9b98: xor rsi, rax
    rsi = v4435;

    // 0x1805b9b9f: mov rcx, rsi
    rcx = v4448;

    // 0x1805b9ba6: mov rdx, rsi
    rdx = v4448;

    // 0x1805b9bc1: mov r11, r15
    r11 = v2794;

    // 0x1805b9bc4: xor r11, rsi
    r11 = v4488;

    // 0x1805b9bcb: mov rcx, r11
    rcx = v4499;

    // 0x1805b9bd2: mov rax, r11
    rax = v4499;

    // 0x1805b9bfd: mov rsi, r15
    rsi = v2794;

    // 0x1805b9c00: xor rsi, rdx
    rsi = v4555;

    // 0x1805b9c07: mov rcx, rsi
    rcx = v4566;

    // 0x1805b9c0e: mov rbx, rsi
    rbx = v4566;

    // 0x1805b9c38: add rdx, r8
    rdx = v4367;

    // 0x1805b9c45: sub r8, rdx
    r8 = v4641;

    // 0x1805b9c63: xor r15, r11
    r15 = v4677;

    // 0x1805b9c6a: mov rcx, r15
    rcx = v4686;

    // 0x1805b9c71: mov rdi, r12
    rdi = v2673;

    // 0x1805b9c74: mov r12, r15
    r12 = v4686;

    // 0x1805b9c9e: mov r9, qword ptr [rdi]
    r9 = v2710;

    // 0x1805b9ca8: mov r11, qword ptr [rdi + 0x78]
    r11 = v2048;

    // 0x1805b9cac: mov rcx, qword ptr [rdi + 0x80]
    rcx = v2049;

    // 0x1805b9cba: mov rcx, qword ptr [rdi + 0xc8]
    rcx = v2051;

    // 0x1805b9cd2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2909;

    // 0x1805b9ceb: mov rdi, qword ptr [rbp - 8]
    rdi = v2969;

    // 0x1805b9cfd: mov r15, qword ptr [rbp - 0x30]
    r15 = v3069;

    // 0x1805b9d1a: mov r12, r13
    r12 = v4437;

    // 0x1805b9d1d: xor r12, r15
    r12 = v4853;

    // 0x1805b9d24: mov rcx, r12
    rcx = v4864;

    // 0x1805b9d2b: mov r13, r12
    r13 = v4864;

    // 0x1805b9d44: sub r13, qword ptr [rbp - 0x28]
    r13 = v4913;

    // 0x1805b9d48: sub r13, r14
    r13 = v4920;

    // 0x1805b9d4b: sub r13, r10
    r13 = v4928;

    // 0x1805b9d4e: sub r13, r8
    r13 = v4936;

    // 0x1805b9d5e: add rdx, r9
    rdx = v4770;

    // 0x1805b9d61: add rdx, r8
    rdx = v4962;

    // 0x1805b9d71: mov r9, rcx
    r9 = v4980;

    // 0x1805b9d74: mov r8, rsi
    r8 = v4895;

    // 0x1805b9d7f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3934;

    // 0x1805b9d8b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3448;

    // 0x1805b9d8f: mov r10, rsi
    r10 = v5026;

    // 0x1805b9d92: shr r10, cl
    r10 = t95;

    // 0x1805b9d9c: add r9, rax
    r9 = v4988;

    // 0x1805b9d9f: mov rbx, r9
    rbx = v5048;

    // 0x1805b9da6: mov rax, r10
    rax = v5030;

    // 0x1805b9da9: sub rax, rdi
    rax = v5069;

    // 0x1805b9dac: mov r12, qword ptr [rbp - 0x60]
    r12 = v3746;

    // 0x1805b9db4: mov rcx, rsi
    rcx = v5026;

    // 0x1805b9db7: mov r10, rsi
    r10 = v5026;

    // 0x1805b9dba: sub rcx, rdi
    rcx = v5085;

    // 0x1805b9dc1: sub rcx, rax
    rcx = v5089;

    // 0x1805b9dc4: mov rax, r8
    rax = v4990;

    // 0x1805b9dc7: or rax, qword ptr [rbp - 0x38]
    rax = v4651;

    // 0x1805b9dcf: mov r15, qword ptr [rbp - 0x48]
    r15 = v4278;

    // 0x1805b9dd3: or r15, qword ptr [rbp - 0x68]
    r15 = v4245;

    // 0x1805b9dd7: mov r8, r15
    r8 = v5129;

    // 0x1805b9dda: or r8, rax
    r8 = v5109;

    // 0x1805b9de1: mov rax, r8
    rax = v5138;

    // 0x1805b9de4: mov r9, qword ptr [rbp - 0x58]
    r9 = v3836;

    // 0x1805b9de8: or rax, r9
    rax = v5158;

    // 0x1805b9def: add rax, rsi
    rax = v5097;

    // 0x1805b9df2: mov r13, qword ptr [rbp - 0x50]
    r13 = v4699;

    // 0x1805b9e18: mov edi, r10d
    rdi = t96;

    // 0x1805b9e1b: xor rax, qword ptr [rbp - 0x70]
    rax = t97;

    // 0x1805b9e1f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3486;

    // 0x1805b9e3b: mov rbx, rdi
    rbx = v5223;

    // 0x1805b9e3e: or rbx, r10
    rbx = t98;

    // 0x1805b9e41: neg rbx
    rbx = t99;

    // 0x1805b9e44: add rbx, rdi
    rbx = t100;

    // 0x1805b9e47: add rbx, 0x1ff
    rbx = t101;

    // 0x1805b9e4e: add rdi, r10
    rdi = t102;

    // 0x1805b9e57: setb r14b
    r14 = t103;

    // 0x1805b9e5e: sbb r14d, 0
    r14 = t104;

    // 0x1805b9e6c: and rdi, rbx
    rdi = t105;

    // 0x1805b9e6f: shl r14, 0x27
    r14 = t106;

    // 0x1805b9e73: or rdi, r14
    rdi = t107;

    // 0x1805b9e84: sub r10, rax
    r10 = t108;

    // 0x1805b9e91: imul rsi, rdi
    rsi = t109;

    // 0x1805b9e95: add rdi, r10
    rdi = t110;

    // 0x1805b9e98: add rsi, r10
    rsi = t111;

    // 0x1805b9e9b: mov r8, qword ptr [rbp - 0x18]
    r8 = v3956;

    // 0x1805b9e9f: add r8, r10
    r8 = t112;

    // 0x1805b9eaf: add rbx, r10
    rbx = t113;

    // 0x1805b9eb6: sub rsi, rdi
    rsi = v5372;

    // 0x1805b9ebd: sub r8, rdi
    r8 = v5382;

    // 0x1805b9ec0: sub r8, rsi
    r8 = v5423;

    // 0x1805b9ec3: mov r10, r8
    r10 = v5431;

    // 0x1805b9eca: mov r12, r15
    r12 = v5129;

    // 0x1805b9ecd: sub rbx, rdi
    rbx = v5399;

    // 0x1805b9ed0: sub rbx, rsi
    rbx = v5447;

    // 0x1805b9ed3: sub rbx, r10
    rbx = v5455;

    // 0x1805b9ee0: add r14, rbx
    r14 = t114;

    // 0x1805b9ee3: add rcx, rax
    rcx = v5225;

    // 0x1805b9ee6: add rcx, rdi
    rcx = v5481;

    // 0x1805b9ee9: add rcx, rsi
    rcx = v5489;

    // 0x1805b9eec: mov rax, r8
    rax = v5431;

    // 0x1805b9eef: sub rax, r10
    rax = v5505;

    // 0x1805b9ef2: add rcx, r10
    rcx = v5497;

    // 0x1805b9ef5: mov r9, qword ptr [rbp - 0x38]
    r9 = v4651;

    // 0x1805b9efd: sub rax, r14
    rax = v5507;

    // 0x1805b9f00: add rcx, r14
    rcx = v5515;

    // 0x1805b9f03: mov r14, qword ptr [rbp - 8]
    r14 = v4895;

    // 0x1805b9f0b: add rcx, rax
    rcx = v5537;

    // 0x1805b9f36: mov rdi, rdx
    rdi = v5007;

    // 0x1805b9f68: or rbx, qword ptr [rbp - 0xd0]
    rbx = v2824;

    // 0x1805b9f6f: or rbx, qword ptr [rbp - 0x68]
    rbx = v5653;

    // 0x1805b9f73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3286;

    // 0x1805b9f77: xor rsi, rdx
    rsi = t115;

    // 0x1805b9f7a: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3301;

    // 0x1805b9f81: sub rdx, r10
    rdx = t116;

    // 0x1805b9f84: mov r15, qword ptr [rbp - 0x58]
    r15 = v3836;

    // 0x1805b9f88: or rbx, r15
    rbx = v5660;

    // 0x1805b9f8b: or rbx, qword ptr [rbp - 0x10]
    rbx = v5688;

    // 0x1805b9f8f: or rbx, qword ptr [rbp - 0x48]
    rbx = v5695;

    // 0x1805b9f93: imul rbx, rdx
    rbx = v5678;

    // 0x1805b9fa1: imul rdi, r10
    rdi = t117;

    // 0x1805b9fa5: add rbx, r10
    rbx = t118;

    // 0x1805b9fa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4815;

    // 0x1805b9faf: sub r10, rcx
    r10 = v5676;

    // 0x1805b9fb2: mov rax, qword ptr [rbp - 0x60]
    rax = v3746;

    // 0x1805b9fba: add r10, rcx
    r10 = v5727;

    // 0x1805b9fbd: sub rdi, r10
    rdi = v5715;

    // 0x1805b9fc4: sub r11, r10
    r11 = v4783;

    // 0x1805b9fc7: sub rsi, r10
    rsi = v5669;

    // 0x1805b9fca: add r10, rdi
    r10 = v5759;

    // 0x1805b9fcd: sub r11, rdi
    r11 = v5763;

    // 0x1805b9fd0: sub rsi, rdi
    rsi = v5771;

    // 0x1805b9fd3: mov rdi, r11
    rdi = v5787;

    // 0x1805b9fda: add r10, rdi
    r10 = v5805;

    // 0x1805b9fdd: sub rsi, rdi
    rsi = v5795;

    // 0x1805b9fe0: sub r11, rdi
    r11 = v5787;

    // 0x1805b9fe7: add r10, rsi
    r10 = v5833;

    // 0x1805b9fea: sub r11, rsi
    r11 = v5825;

    // 0x1805b9ff1: add r11, r10
    r11 = v5837;

    // 0x1805b9ff8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4838;

    // 0x1805b9fff: sub r8, rdx
    r8 = v5593;

    // 0x1805ba00f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3865;

    // 0x1805ba016: sub rdi, qword ptr [rbp - 0x78]
    rdi = t119;

    // 0x1805ba024: add rsi, rdi
    rsi = t120;

    // 0x1805ba031: mov r11, qword ptr [rbp - 0x88]
    r11 = v5030;

    // 0x1805ba038: imul rdi, r11
    rdi = t121;

    // 0x1805ba03c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4798;

    // 0x1805ba043: sub r11, rcx
    r11 = t122;

    // 0x1805ba04a: sub rdi, rcx
    rdi = t123;

    // 0x1805ba04d: sub rdi, r11
    rdi = v5938;

    // 0x1805ba071: add r8, r9
    r8 = v5968;

    // 0x1805ba078: sub r9, r8
    r9 = v5964;

    // 0x1805ba085: add r10, r9
    r10 = v5990;

    // 0x1805ba08c: or r15, rax
    r15 = v5737;

    // 0x1805ba093: add r15, rdx
    r15 = v5876;

    // 0x1805ba096: mov rax, qword ptr [rbp - 0xb0]
    rax = v4785;

    // 0x1805ba09d: sub rax, r15
    rax = v6023;

    // 0x1805ba0a0: mov r14, rax
    r14 = v6025;

    // 0x1805ba0a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5602;

    // 0x1805ba0ab: sub rdx, r15
    rdx = v6039;

    // 0x1805ba0ae: sub rdx, r14
    rdx = v6041;

    // 0x1805ba0c3: add r15, r14
    r15 = v6035;

    // 0x1805ba0c6: sub rax, r14
    rax = v6025;

    // 0x1805ba0c9: add r15, r13
    r15 = v6067;

    // 0x1805ba0cc: sub rax, r13
    rax = v6079;

    // 0x1805ba0d4: add rax, r15
    rax = v6087;

    // 0x1805ba0d7: mov r14, rax
    r14 = v6107;

    // 0x1805ba0da: mov rax, qword ptr [rbp - 0x50]
    rax = v4699;

    // 0x1805ba0ec: add rdi, r11
    rdi = v5934;

    // 0x1805ba0ef: add rcx, rdi
    rcx = v5924;

    // 0x1805ba0fa: add rdi, rcx
    rdi = v6149;

    // 0x1805ba104: mov r11, rax
    r11 = v6117;

    // 0x1805ba107: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3319;

    // 0x1805ba10b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5622;

    // 0x1805ba112: mov rax, qword ptr [rbp - 0xa8]
    rax = v4770;

    // 0x1805ba119: sub rdx, rsi
    rdx = v6194;

    // 0x1805ba12f: mov rdx, rax
    rdx = v6202;

    // 0x1805ba132: add rdi, rsi
    rdi = v6230;

    // 0x1805ba146: add rax, rcx
    rax = v6250;

    // 0x1805ba15a: add rax, qword ptr [rbp - 0xb8]
    rax = t124;

    // 0x1805ba166: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x1805ba17d: add rcx, rax
    rcx = v6307;

    // 0x1805ba196: sub r9, r10
    r9 = v5982;

    // 0x1805ba1a3: add rcx, r9
    rcx = v6348;

    // 0x1805ba1aa: sub r9, rcx
    r9 = v6340;

    // 0x1805ba1b7: add rdx, r9
    rdx = v6370;

    // 0x1805ba1bf: add rax, rsi
    rax = v6295;

    // 0x1805ba1c2: add rax, r8
    rax = v6384;

    // 0x1805ba1c5: add rax, r10
    rax = v6392;

    // 0x1805ba1c8: add rax, rcx
    rax = v6400;

    // 0x1805ba1cb: add rax, rdx
    rax = v6408;

    // 0x1805ba1df: mov r12, r11
    r12 = v6188;

    // 0x1805ba1e9: pop rbp
    rbp = v2057;

    // 0x1803bb3ae: mov rsp, r12
    rsp = v6442;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5171;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5551;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5857;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6115;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5719;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6169;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6486;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6484;

    // 0x18000fb89: mov rdx, r8
    rdx = v6476;

    // 0x18000fb8c: imul rdx, rax
    rdx = t125;

    // 0x18000fb90: mov r10, rdx
    r10 = v6592;

    // 0x18000fb93: shr r10, 0x20
    r10 = t126;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6592;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t127;

    // 0x18000fb9e: shr r10, cl
    r10 = t128;

    // 0x18000fba1: xor r10, rdx
    r10 = t129;

    // 0x18000fba4: imul r10, rax
    r10 = t130;

    // 0x18000fba8: xor r10, r8
    r10 = t131;

    // 0x18000fbb5: imul rax, r10
    rax = t132;

    // 0x18000fbc3: xor rcx, rax
    rcx = t133;

    // 0x18000fbd0: imul rax, r10
    rax = t134;

    // 0x18000fbde: xor r8, rax
    r8 = t135;

    // 0x18000fbeb: imul rax, r10
    rax = t136;

    // 0x18000fbf9: xor rsi, rax
    rsi = t137;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6647;

    // 0x18000fc04: mov rax, r10
    rax = v6684;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee7f = t145;
    *(uint8_t*)0x7fff001fee7e = t146;
    *(uint8_t*)0x7fff001fee7d = t147;
    *(uint8_t*)0x7fff001fee7c = t148;
    *(uint8_t*)0x7fff001fee7b = t149;
    *(uint8_t*)0x7fff001fee7a = t150;
    *(uint8_t*)0x7fff001fee79 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001feebf = t159;
    *(uint8_t*)0x7fff001feebe = t160;
    *(uint8_t*)0x7fff001feebd = t161;
    *(uint8_t*)0x7fff001feebc = t162;
    *(uint8_t*)0x7fff001feebb = t163;
    *(uint8_t*)0x7fff001feeba = t164;
    *(uint8_t*)0x7fff001feeb9 = t165;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t166;
    *(uint8_t*)0x7fff001feec6 = t167;
    *(uint8_t*)0x7fff001feec5 = t168;
    *(uint8_t*)0x7fff001feec4 = t169;
    *(uint8_t*)0x7fff001feec3 = t170;
    *(uint8_t*)0x7fff001feec2 = t171;
    *(uint8_t*)0x7fff001feec1 = t172;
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
    *(uint8_t*)0x7fff001feee7 = t173;
    *(uint8_t*)0x7fff001feee6 = t174;
    *(uint8_t*)0x7fff001feee5 = t175;
    *(uint8_t*)0x7fff001feee4 = t176;
    *(uint8_t*)0x7fff001feee3 = t177;
    *(uint8_t*)0x7fff001feee2 = t178;
    *(uint8_t*)0x7fff001feee1 = t179;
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
    *(uint8_t*)0x7fff001feeff = t180;
    *(uint8_t*)0x7fff001feefe = t181;
    *(uint8_t*)0x7fff001feefd = t182;
    *(uint8_t*)0x7fff001feefc = t183;
    *(uint8_t*)0x7fff001feefb = t184;
    *(uint8_t*)0x7fff001feefa = t185;
    *(uint8_t*)0x7fff001feef9 = t186;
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
    *(uint8_t*)0x7fff001fef0f = t187;
    *(uint8_t*)0x7fff001fef0e = t188;
    *(uint8_t*)0x7fff001fef0d = t189;
    *(uint8_t*)0x7fff001fef0c = t190;
    *(uint8_t*)0x7fff001fef0b = t191;
    *(uint8_t*)0x7fff001fef0a = t192;
    *(uint8_t*)0x7fff001fef09 = t193;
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
    *(uint8_t*)0x7fff001fef37 = t194;
    *(uint8_t*)0x7fff001fef36 = t195;
    *(uint8_t*)0x7fff001fef35 = t196;
    *(uint8_t*)0x7fff001fef34 = t197;
    *(uint8_t*)0x7fff001fef33 = t198;
    *(uint8_t*)0x7fff001fef32 = t199;
    *(uint8_t*)0x7fff001fef31 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef7f = t208;
    *(uint8_t*)0x7fff001fef7e = t209;
    *(uint8_t*)0x7fff001fef7d = t210;
    *(uint8_t*)0x7fff001fef7c = t211;
    *(uint8_t*)0x7fff001fef7b = t212;
    *(uint8_t*)0x7fff001fef7a = t213;
    *(uint8_t*)0x7fff001fef79 = t214;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t215;
    *(uint8_t*)0x7fff001fefbe = t216;
    *(uint8_t*)0x7fff001fefbd = t217;
    *(uint8_t*)0x7fff001fefbc = t218;
    *(uint8_t*)0x7fff001fefbb = t219;
    *(uint8_t*)0x7fff001fefba = t220;
    *(uint8_t*)0x7fff001fefb9 = t221;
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

    // 0x1803bcf7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181308646: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181308657: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805b961e: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805b9657: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc8cce6907e9e0485;

    // 0x1805b965d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2824;

    // 0x1805b9670: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc8cce6907e9e0486;

    // 0x1805b969a: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1805b96a4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x1805b96d2: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2969;

    // 0x1805b9725: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3069;

    // 0x1805b97df: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t222;
    *(uint8_t*)0x7fff001fedc6 = t223;
    *(uint8_t*)0x7fff001fedc5 = t224;
    *(uint8_t*)0x7fff001fedc4 = t225;
    *(uint8_t*)0x7fff001fedc3 = t226;
    *(uint8_t*)0x7fff001fedc2 = t227;
    *(uint8_t*)0x7fff001fedc1 = t228;
    *(uint64_t*)0x7fff001fedc0 = v3286;

    // 0x1805b97ee: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t229;
    *(uint8_t*)0x7fff001fed6e = t230;
    *(uint8_t*)0x7fff001fed6d = t231;
    *(uint8_t*)0x7fff001fed6c = t232;
    *(uint8_t*)0x7fff001fed6b = t233;
    *(uint8_t*)0x7fff001fed6a = t234;
    *(uint8_t*)0x7fff001fed69 = t235;
    *(uint64_t*)0x7fff001fed68 = v3301;

    // 0x1805b97f8: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x6f;
    *(uint8_t*)0x7fff001fedbe = 0x33;
    *(uint8_t*)0x7fff001fedbd = 0x2e;
    *(uint8_t*)0x7fff001fedbc = 0x4b;
    *(uint8_t*)0x7fff001fedbb = 0x34;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xa0;
    *(uint64_t*)0x7fff001fedb8 = v3319;

    // 0x1805b984d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8a80350ca631b22;

    // 0x1805b988a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3486;

    // 0x1805b9906: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t236;
    *(uint8_t*)0x7fff001fee16 = t237;
    *(uint8_t*)0x7fff001fee15 = t238;
    *(uint8_t*)0x7fff001fee14 = t239;
    *(uint8_t*)0x7fff001fee13 = t240;
    *(uint8_t*)0x7fff001fee12 = t241;
    *(uint8_t*)0x7fff001fee11 = t242;
    *(uint64_t*)0x7fff001fee10 = v3448;

    // 0x1805b9960: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3746;

    // 0x1805b99aa: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3836;

    // 0x1805b99b8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t243;
    *(uint8_t*)0x7fff001fed76 = t244;
    *(uint8_t*)0x7fff001fed75 = t245;
    *(uint8_t*)0x7fff001fed74 = t246;
    *(uint8_t*)0x7fff001fed73 = t247;
    *(uint8_t*)0x7fff001fed72 = t248;
    *(uint8_t*)0x7fff001fed71 = t249;
    *(uint64_t*)0x7fff001fed70 = v3865;

    // 0x1805b99e8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x79f7124594749faa;

    // 0x1805b9ab6: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t250;
    *(uint8_t*)0x7fff001fee1e = t251;
    *(uint8_t*)0x7fff001fee1d = t252;
    *(uint8_t*)0x7fff001fee1c = t253;
    *(uint8_t*)0x7fff001fee1b = t254;
    *(uint8_t*)0x7fff001fee1a = t255;
    *(uint8_t*)0x7fff001fee19 = t256;
    *(uint64_t*)0x7fff001fee18 = v3956;

    // 0x1805b9b02: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4245;

    // 0x1805b9b15: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4278;

    // 0x1805b9b48: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t257;
    *(uint8_t*)0x7fff001fed7e = t258;
    *(uint8_t*)0x7fff001fed7d = t259;
    *(uint8_t*)0x7fff001fed7c = t260;
    *(uint8_t*)0x7fff001fed7b = t261;
    *(uint8_t*)0x7fff001fed7a = t262;
    *(uint8_t*)0x7fff001fed79 = t263;
    *(uint64_t*)0x7fff001fed78 = v4347;

    // 0x1805b9b55: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3948;

    // 0x1805b9b7d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x15;
    *(uint8_t*)0x7fff001fedb6 = 0x4c;
    *(uint8_t*)0x7fff001fedb5 = 0x18;
    *(uint8_t*)0x7fff001fedb4 = 0xc2;
    *(uint8_t*)0x7fff001fedb3 = 0xdf;
    *(uint8_t*)0x7fff001fedb2 = 0xa8;
    *(uint8_t*)0x7fff001fedb1 = 0x8c;
    *(uint64_t*)0x7fff001fedb0 = v3934;

    // 0x1805b9b81: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6af1ffe70e12d1be;

    // 0x1805b9c4b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4651;

    // 0x1805b9c97: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x55a1e0c1005d61b0;

    // 0x1805b9c9a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v4699;

    // 0x1805b9ca1: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x65;
    *(uint8_t*)0x7fff001fed8e = 0xa8;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xdb;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0x26;
    *(uint8_t*)0x7fff001fed89 = 0x2a;
    *(uint64_t*)0x7fff001fed88 = v4770;

    // 0x1805b9cb3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t264;
    *(uint8_t*)0x7fff001fed86 = t265;
    *(uint8_t*)0x7fff001fed85 = t266;
    *(uint8_t*)0x7fff001fed84 = t267;
    *(uint8_t*)0x7fff001fed83 = t268;
    *(uint8_t*)0x7fff001fed82 = t269;
    *(uint8_t*)0x7fff001fed81 = t270;
    *(uint64_t*)0x7fff001fed80 = v4785;

    // 0x1805b9cc1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t271;
    *(uint8_t*)0x7fff001fed96 = t272;
    *(uint8_t*)0x7fff001fed95 = t273;
    *(uint8_t*)0x7fff001fed94 = t274;
    *(uint8_t*)0x7fff001fed93 = t275;
    *(uint8_t*)0x7fff001fed92 = t276;
    *(uint8_t*)0x7fff001fed91 = t277;
    *(uint64_t*)0x7fff001fed90 = v4798;

    // 0x1805b9cda: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4815;

    // 0x1805b9d05: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4838;

    // 0x1805b9d77: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4895;

    // 0x1805b9d95: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t278;
    *(uint8_t*)0x7fff001fedae = t279;
    *(uint8_t*)0x7fff001fedad = t280;
    *(uint8_t*)0x7fff001fedac = t281;
    *(uint8_t*)0x7fff001fedab = t282;
    *(uint8_t*)0x7fff001fedaa = t283;
    *(uint8_t*)0x7fff001feda9 = t284;
    *(uint64_t*)0x7fff001feda8 = v5030;

    // 0x1805b9da2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xe1;
    *(uint8_t*)0x7fff001fee06 = 0xb0;
    *(uint8_t*)0x7fff001fee05 = 0x63;
    *(uint8_t*)0x7fff001fee04 = 0x64;
    *(uint8_t*)0x7fff001fee03 = 0x7d;
    *(uint8_t*)0x7fff001fee02 = 0x4;
    *(uint8_t*)0x7fff001fee01 = 0xc0;
    *(uint64_t*)0x7fff001fee00 = v5048;

    // 0x1805b9dcb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x1805b9ddd: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5138;

    // 0x1805b9df6: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = 0xe1;
    *(uint8_t*)0x7fff001fee46 = 0xb0;
    *(uint8_t*)0x7fff001fee45 = 0x63;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0x4;
    *(uint8_t*)0x7fff001fee41 = 0xc0;
    *(uint64_t*)0x7fff001fee40 = v5056;

    // 0x1805b9dfa: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5171;

    // 0x1805b9e18: mov edi, r10d
    *(bytes<0>*)<sym> = t285;

    // 0x1805b9e54: cmp rdi, r10
    *(bytes<0>*)<sym> = t286;

    // 0x1805b9e5b: cmp rdi, rbx
    *(bytes<0>*)<sym> = t287;

    // 0x1805b9e5e: sbb r14d, 0
    *(bytes<0>*)<sym> = t288;

    // 0x1805b9f0e: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t289;
    *(uint8_t*)0x7fff001fee7e = t290;
    *(uint8_t*)0x7fff001fee7d = t291;
    *(uint8_t*)0x7fff001fee7c = t292;
    *(uint8_t*)0x7fff001fee7b = t293;
    *(uint8_t*)0x7fff001fee7a = t294;
    *(uint8_t*)0x7fff001fee79 = t295;
    *(uint64_t*)0x7fff001fee78 = v5551;

    // 0x1805b9f49: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x63;
    *(uint8_t*)0x7fff001fee16 = 0xfe;
    *(uint8_t*)0x7fff001fee15 = 0xe5;
    *(uint8_t*)0x7fff001fee14 = 0x41;
    *(uint8_t*)0x7fff001fee13 = 0x4;
    *(uint8_t*)0x7fff001fee12 = 0x3b;
    *(uint8_t*)0x7fff001fee11 = 0x45;
    *(uint64_t*)0x7fff001fee10 = v5602;

    // 0x1805b9f5a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0x73;
    *(uint8_t*)0x7fff001fee1d = 0x4e;
    *(uint8_t*)0x7fff001fee1c = 0xe8;
    *(uint8_t*)0x7fff001fee1b = 0x8d;
    *(uint8_t*)0x7fff001fee1a = 0x37;
    *(uint8_t*)0x7fff001fee19 = 0xab;
    *(uint64_t*)0x7fff001fee18 = v5622;

    // 0x1805b9ff4: mov qword ptr [r13 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5857;

    // 0x1805ba0de: mov qword ptr [rax + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6115;

    // 0x1805ba0e5: mov qword ptr [rax + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t296;
    *(uint8_t*)0x7fff001feee6 = t297;
    *(uint8_t*)0x7fff001feee5 = t298;
    *(uint8_t*)0x7fff001feee4 = t299;
    *(uint8_t*)0x7fff001feee3 = t300;
    *(uint8_t*)0x7fff001feee2 = t301;
    *(uint8_t*)0x7fff001feee1 = t302;
    *(uint64_t*)0x7fff001feee0 = v5719;

    // 0x1805ba0fd: mov qword ptr [rax + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t303;
    *(uint8_t*)0x7fff001fef0e = t304;
    *(uint8_t*)0x7fff001fef0d = t305;
    *(uint8_t*)0x7fff001fef0c = t306;
    *(uint8_t*)0x7fff001fef0b = t307;
    *(uint8_t*)0x7fff001fef0a = t308;
    *(uint8_t*)0x7fff001fef09 = t309;
    *(uint64_t*)0x7fff001fef08 = v6169;

    // 0x1805ba149: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0x70;
    *(uint8_t*)0x7fff001fefdd = 0x39;
    *(uint8_t*)0x7fff001fefdc = 0x14;
    *(uint8_t*)0x7fff001fefdb = 0x6a;
    *(uint8_t*)0x7fff001fefda = 0x73;
    *(uint8_t*)0x7fff001fefd9 = 0x6d;
    *(uint64_t*)0x7fff001fefd8 = v6262;

    // 0x1805ba180: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6315;

    // 0x1803bb3b1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb3b6;

    // 0x1803bb3be: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1803bb3c3;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t310;
    *(uint8_t*)0x7fff001feff6 = t311;
    *(uint8_t*)0x7fff001feff5 = t312;
    *(uint8_t*)0x7fff001feff4 = t313;
    *(uint8_t*)0x7fff001feff3 = t314;
    *(uint8_t*)0x7fff001feff2 = t315;
    *(uint8_t*)0x7fff001feff1 = t316;
    *(uint64_t*)0x7fff001feff0 = v6512;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v6470;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t317;
    *(uint8_t*)0x7fff001fefe6 = t318;
    *(uint8_t*)0x7fff001fefe5 = t319;
    *(uint8_t*)0x7fff001fefe4 = t320;
    *(uint8_t*)0x7fff001fefe3 = t321;
    *(uint8_t*)0x7fff001fefe2 = t322;
    *(uint8_t*)0x7fff001fefe1 = t323;
    *(uint64_t*)0x7fff001fefe0 = v6504;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t324;
```
