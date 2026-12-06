# Devirtualized pseudocode — chain driver_14041b53b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b53b` |
| seed | `0x44c527f7d72f2718` |
| insns_emulated | `4000` |
| expected_insns | `789` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x694b56f0c4c70401` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 777 |
| raw mem_writes | 7421 |
| stmts after lifting | 8198 |
| constant-only writes before fold | 7496 |
| constant-only writes after fold  | 7496 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 6820 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa35ddbac
   rdx = 0x7fff001ff0e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x694b56f0c4c70403
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v3348 ^ v3346)
    t3 = (v3350 * v3346)
    t4 = (v3361 >> 0x3c)
    t5 = (v3370 >> 0x20)
    t6 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
    t7 = (v3379 ^ v3357)
    t8 = (v3386 * v3346)
    t9 = (v3399 ^ v3397)
   t10 = (v3401 * v3397)
   t11 = (v3412 >> 0x3c)
   t12 = (v3421 >> 0x20)
   t13 = (v3423 >> (zext<64>(extract<7:0>(v3414)) & 0x3f))
   t14 = (v3430 ^ v3408)
   t15 = (v3437 * v3397)
   t16 = (v3393 ^ v3444)
   t17 = (v3457 ^ v3455)
   t18 = (v3459 * v3455)
   t19 = (v3470 >> 0x3c)
   t20 = (v3479 >> 0x20)
   t21 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t22 = (v3495 ^ v3448)
   t23 = (v3488 ^ v3466)
   t24 = (v3504 * v3455)
   t25 = (v3511 ^ v3444)
   t26 = (v3344 ^ v3522)
   t27 = (v3524 * v3522)
   t28 = (v3535 >> 0x3c)
   t29 = (v3544 >> 0x20)
   t30 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t31 = (v3560 ^ v3515)
   t32 = (v3562 | v3497)
   t33 = (v3553 ^ v3531)
   t34 = (v3576 * v3522)
   t35 = (v3583 ^ v3444)
   t36 = (v3594 ^ v3587)
   t37 = (v3596 | v3569)
   t38 = concat(0x0, ((v3615 == 0) ? 0x1 : 0x0))
   t39 = (v3625 ^ v3623)
   t40 = (v3629 * v3623)
   t41 = (v3640 >> 0x3c)
   t42 = (v3649 >> 0x20)
   t43 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t44 = (v3658 ^ v3636)
   t45 = (v3674 ^ v3672)
   t46 = (v3676 * v3672)
   t47 = (v3687 >> 0x3c)
   t48 = (v3696 >> 0x20)
   t49 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t50 = (v3665 * v3623)
   t51 = (v3705 ^ v3683)
   t52 = (v3716 * v3672)
   t53 = (v3712 ^ v3723)
   t54 = concat(0x7fff001fee, ((v3762 == 1) ? 0x1 : 0x0))
   t55 = (v3783 ^ v3770)
   t56 = (v3785 * v3770)
   t57 = (v3796 >> 0x3c)
   t58 = (v3805 >> 0x20)
   t59 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t60 = (v3814 ^ v3792)
   t61 = (v3821 * v3770)
   t62 = (v3828 ^ v3723)
   t63 = concat(0x0, ((v3858 == 1) ? 0x1 : 0x0))
   t64 = (v3868 ^ v3866)
   t65 = (v3870 * v3866)
   t66 = (v3881 >> 0x3c)
   t67 = (v3890 >> 0x20)
   t68 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t69 = (v3899 ^ v3877)
   t70 = (v3906 * v3866)
   t71 = (v3913 ^ v3723)
   t72 = concat(extract<63:8>(v3877), ((v3932 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3964)
   t74 = concat(extract<63:8>(v3965), (((v3932 == 1) ? 0x1 : 0x0) & ((v3858 == 1) ? 0x1 : 0x0)))
   t75 = concat(extract<63:8>(v3965), ((((v3932 == 1) ? 0x1 : 0x0) & ((v3858 == 1) ? 0x1 : 0x0)) & ((v3762 == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v3982)
   t77 = (0x38 + v4392)
   t78 = (v4396 & v4394)
   t79 = (v4392 >> 0x2a)
   t80 = zext<?>(v4471)
   t81 = (v4472 << 0x2a)
   t82 = (v4480 | v4398)
   t83 = (v4518 - v4487)
   t84 = (v4534 + v4526)
   t85 = (v4584 + v4487)
   t86 = concat(0x0, (((v3858 == 1) ? 0x1 : 0x0) & ((v3762 == 1) ? 0x1 : 0x0)))
   t87 = concat(0x0, ((((v3858 == 1) ? 0x1 : 0x0) & ((v3762 == 1) ? 0x1 : 0x0)) & ((v3932 == 1) ? 0x1 : 0x0)))
   t88 = zext<?>(v5262)
   t89 = (v5269 ^ v5265)
   t90 = (v5271 * v5265)
   t91 = (v5282 >> 0x3c)
   t92 = (v5291 >> 0x20)
   t93 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t94 = zext<?>(v5308)
   t95 = (v5300 ^ v5278)
   t96 = (v5331 * v5265)
   t97 = (v5338 ^ v3723)
   t98 = (v5342 - v5178)
   t99 = (v5420 + v5412)
  t100 = (v5491 * v5493)
  t101 = (v5493 + v5483)
  t102 = (v5495 + v5483)
  t103 = (v5499 - v5517)
  t104 = (v5507 - v5517)
  t105 = (v5634 * v5632)
  t106 = (v5636 + v5632)
  t107 = (v5640 + 0x1)
  t108 = (v5729 * v5731)
  t109 = (v5731 - v5550)
  t110 = (v5748 + v5756)
  t111 = (v5733 - v5791)
  t112 = (v5795 - v5550)
  t113 = (v5803 + v5756)
  t114 = (v6041 ^ v6037)
  t115 = (v6043 * v6037)
  t116 = (v6054 >> 0x3c)
  t117 = (v6063 >> 0x20)
  t118 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
  t119 = (v6039 ^ v6094)
  t120 = (v6096 * v6094)
  t121 = (v6107 >> 0x3c)
  t122 = (v6116 >> 0x20)
  t123 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
  t124 = (v6072 ^ v6050)
  t125 = (v6132 * v6139)
  t126 = (v6125 ^ v6103)
  t127 = (v6145 * v6094)
  t128 = (v6152 ^ v6141)
  t129 = (v6163 ^ v6156)
  t130 = (v6092 * v6172)
  t131 = (v6178 * v6165)
  t132 = (v6185 + v6174)
  t133 = (v6205 + v6197)
  t134 = (v5758 - v5791)
  t135 = (v5791 + v5550)
  t136 = (v6326 + v6318)
  t137 = (v6531 + v6529)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2403)
  t202 = extract<55:48>(v2403)
  t203 = extract<47:40>(v2403)
  t204 = extract<39:32>(v2403)
  t205 = extract<31:24>(v2403)
  t206 = extract<23:16>(v2403)
  t207 = extract<15:8>(v2403)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = (v3747 - v3754)
  t223 = ((v3762 == 1) ? 0x1 : 0x0)
  t224 = extract<63:56>(v3627)
  t225 = extract<55:48>(v3627)
  t226 = extract<47:40>(v3627)
  t227 = extract<39:32>(v3627)
  t228 = extract<31:24>(v3627)
  t229 = extract<23:16>(v3627)
  t230 = extract<15:8>(v3627)
  t231 = extract<63:56>(v3723)
  t232 = extract<55:48>(v3723)
  t233 = extract<47:40>(v3723)
  t234 = extract<39:32>(v3723)
  t235 = extract<31:24>(v3723)
  t236 = extract<23:16>(v3723)
  t237 = extract<15:8>(v3723)
  t238 = (v3832 - v3850)
  t239 = ((v3858 == 1) ? 0x1 : 0x0)
  t240 = (v3917 - v3924)
  t241 = extract<31:0>(v3934)
  t242 = ((((v3932 == 1) ? 0x1 : 0x0) & ((v3858 == 1) ? 0x1 : 0x0)) & ((v3762 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v3981)
  t244 = (v4398 - 0x38)
  t245 = (extract<31:0>(v4456) + zext<?>(v4465))
  t246 = extract<63:56>(v4860)
  t247 = extract<55:48>(v4860)
  t248 = extract<47:40>(v4860)
  t249 = extract<39:32>(v4860)
  t250 = extract<31:24>(v4860)
  t251 = extract<23:16>(v4860)
  t252 = extract<15:8>(v4860)
  t253 = extract<63:56>(v4886)
  t254 = extract<55:48>(v4886)
  t255 = extract<47:40>(v4886)
  t256 = extract<39:32>(v4886)
  t257 = extract<31:24>(v4886)
  t258 = extract<23:16>(v4886)
  t259 = extract<15:8>(v4886)
  t260 = extract<63:56>(v4912)
  t261 = extract<55:48>(v4912)
  t262 = extract<47:40>(v4912)
  t263 = extract<39:32>(v4912)
  t264 = extract<31:24>(v4912)
  t265 = extract<23:16>(v4912)
  t266 = extract<15:8>(v4912)
  t267 = extract<63:56>(v4588)
  t268 = extract<55:48>(v4588)
  t269 = extract<47:40>(v4588)
  t270 = extract<39:32>(v4588)
  t271 = extract<31:24>(v4588)
  t272 = extract<23:16>(v4588)
  t273 = extract<15:8>(v4588)
  t274 = extract<31:0>(v5255)
  t275 = ((((v3858 == 1) ? 0x1 : 0x0) & ((v3762 == 1) ? 0x1 : 0x0)) & ((v3932 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v5307)
  t277 = extract<63:56>(v5342)
  t278 = extract<55:48>(v5342)
  t279 = extract<47:40>(v5342)
  t280 = extract<39:32>(v5342)
  t281 = extract<31:24>(v5342)
  t282 = extract<23:16>(v5342)
  t283 = extract<15:8>(v5342)
  t284 = extract<63:56>(v6079)
  t285 = extract<55:48>(v6079)
  t286 = extract<47:40>(v6079)
  t287 = extract<39:32>(v6079)
  t288 = extract<31:24>(v6079)
  t289 = extract<23:16>(v6079)
  t290 = extract<15:8>(v6079)
  t291 = extract<63:56>(v6221)
  t292 = extract<55:48>(v6221)
  t293 = extract<47:40>(v6221)
  t294 = extract<39:32>(v6221)
  t295 = extract<31:24>(v6221)
  t296 = extract<23:16>(v6221)
  t297 = extract<15:8>(v6221)
  t298 = extract<63:56>(v6342)
  t299 = extract<55:48>(v6342)
  t300 = extract<47:40>(v6342)
  t301 = extract<39:32>(v6342)
  t302 = extract<31:24>(v6342)
  t303 = extract<23:16>(v6342)
  t304 = extract<15:8>(v6342)
  t305 = extract<63:56>(v6716)
  t306 = extract<55:48>(v6716)
  t307 = extract<47:40>(v6716)
  t308 = extract<39:32>(v6716)
  t309 = extract<31:24>(v6716)
  t310 = extract<23:16>(v6716)
  t311 = extract<15:8>(v6716)
  t312 = extract<63:56>(v6724)
  t313 = extract<55:48>(v6724)
  t314 = extract<47:40>(v6724)
  t315 = extract<39:32>(v6724)
  t316 = extract<31:24>(v6724)
  t317 = extract<23:16>(v6724)
  t318 = extract<15:8>(v6724)
  t319 = extract<63:56>(v6756)
  t320 = extract<55:48>(v6756)
  t321 = extract<47:40>(v6756)
  t322 = extract<39:32>(v6756)
  t323 = extract<31:24>(v6756)
  t324 = extract<23:16>(v6756)
  t325 = extract<15:8>(v6756)
  t326 = extract<63:56>(v6754)
  t327 = extract<55:48>(v6754)
  t328 = extract<47:40>(v6754)
  t329 = extract<39:32>(v6754)
  t330 = extract<31:24>(v6754)
  t331 = extract<23:16>(v6754)
  t332 = extract<15:8>(v6754)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011112a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14111a093: mov rbp, rsp
    rbp = v2770;

    // 0x14111a09d: mov r14, r12
    r14 = v2673;

    // 0x14111a0a0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14111a0a8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14111a0b7: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14111a0d6: mov rdx, rax
    rdx = v2831;

    // 0x14111a112: mov r8, rsi
    r8 = v2911;

    // 0x14111a143: mov rdx, rsi
    rdx = v2962;

    // 0x14111a146: or rdx, r8
    rdx = v2913;

    // 0x14111a149: mov rbx, r8
    rbx = v2913;

    // 0x14111a15d: sub rax, rcx
    rax = v3007;

    // 0x14111a167: add r10, rcx
    r10 = v3027;

    // 0x14111a16f: add r10, rax
    r10 = v3035;

    // 0x14111a180: mov rdx, r11
    rdx = v3043;

    // 0x14111a18a: mov rcx, rdx
    rcx = v3075;

    // 0x14111a191: mov r9, rdx
    r9 = v3075;

    // 0x14111a1a5: mov rdi, r11
    rdi = v3043;

    // 0x14111a1af: mov rcx, rdi
    rcx = v3115;

    // 0x14111a1b6: mov r8, rdi
    r8 = v3115;

    // 0x14111a1ec: mov rdx, r11
    rdx = v3043;

    // 0x14111a1f6: mov rcx, rdx
    rcx = v3198;

    // 0x14111a1fd: mov rsi, rdx
    rsi = v3198;

    // 0x14111a230: mov rdx, r11
    rdx = v3043;

    // 0x14111a23a: mov rcx, rdx
    rcx = v3281;

    // 0x14111a241: mov rsi, rdx
    rsi = v3281;

    // 0x14111a262: sete r15b
    r15 = t1;

    // 0x14111a26a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14111a27c: mov rdi, rax
    rdi = v3344;

    // 0x14111a27f: xor rdi, rdx
    rdi = t2;

    // 0x14111a282: imul rdi, rdx
    rdi = t3;

    // 0x14111a286: mov rcx, rdi
    rcx = v3357;

    // 0x14111a289: shr rcx, 0x3c
    rcx = t4;

    // 0x14111a28d: mov rsi, rdi
    rsi = v3357;

    // 0x14111a290: shr rsi, 0x20
    rsi = t5;

    // 0x14111a294: shr rsi, cl
    rsi = t6;

    // 0x14111a297: xor rsi, rdi
    rsi = t7;

    // 0x14111a29a: imul rsi, rdx
    rsi = t8;

    // 0x14111a2a8: mov r8, rax
    r8 = v3344;

    // 0x14111a2ab: xor r8, rdi
    r8 = t9;

    // 0x14111a2ae: imul r8, rdi
    r8 = t10;

    // 0x14111a2b2: mov rcx, r8
    rcx = v3408;

    // 0x14111a2b5: shr rcx, 0x3c
    rcx = t11;

    // 0x14111a2b9: mov rdx, r8
    rdx = v3408;

    // 0x14111a2bc: shr rdx, 0x20
    rdx = t12;

    // 0x14111a2c0: shr rdx, cl
    rdx = t13;

    // 0x14111a2c3: xor rdx, r8
    rdx = t14;

    // 0x14111a2c6: imul rdx, rdi
    rdx = t15;

    // 0x14111a2ca: xor rsi, rdx
    rsi = t16;

    // 0x14111a2d7: mov r9, rax
    r9 = v3344;

    // 0x14111a2da: xor r9, r8
    r9 = t17;

    // 0x14111a2dd: imul r9, r8
    r9 = t18;

    // 0x14111a2e1: mov rcx, r9
    rcx = v3466;

    // 0x14111a2e4: shr rcx, 0x3c
    rcx = t19;

    // 0x14111a2e8: mov rdi, r9
    rdi = v3466;

    // 0x14111a2eb: shr rdi, 0x20
    rdi = t20;

    // 0x14111a2ef: shr rdi, cl
    rdi = t21;

    // 0x14111a2fc: xor r10, rsi
    r10 = t22;

    // 0x14111a2ff: xor rdi, r9
    rdi = t23;

    // 0x14111a302: imul rdi, r8
    rdi = t24;

    // 0x14111a306: xor rdi, rdx
    rdi = t25;

    // 0x14111a313: xor rax, rsi
    rax = t26;

    // 0x14111a316: imul rax, rsi
    rax = t27;

    // 0x14111a31a: mov rcx, rax
    rcx = v3531;

    // 0x14111a31d: shr rcx, 0x3c
    rcx = t28;

    // 0x14111a321: mov r8, rax
    r8 = v3531;

    // 0x14111a324: shr r8, 0x20
    r8 = t29;

    // 0x14111a328: shr r8, cl
    r8 = t30;

    // 0x14111a335: xor rcx, rdi
    rcx = t31;

    // 0x14111a338: or rcx, r10
    rcx = t32;

    // 0x14111a33b: xor r8, rax
    r8 = t33;

    // 0x14111a33e: imul r8, rsi
    r8 = t34;

    // 0x14111a342: xor r8, rdx
    r8 = t35;

    // 0x14111a34f: xor rax, r8
    rax = t36;

    // 0x14111a354: or rax, rcx
    rax = t37;

    // 0x14111a357: setne dl
    rdx = t38;

    // 0x14111a35a: mov r10, rdx
    r10 = v3617;

    // 0x14111a35d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14111a36f: mov rsi, rax
    rsi = v3621;

    // 0x14111a372: mov r9, rax
    r9 = v3621;

    // 0x14111a375: xor rsi, rdx
    rsi = t39;

    // 0x14111a378: imul rsi, rdx
    rsi = t40;

    // 0x14111a37c: mov rcx, rsi
    rcx = v3636;

    // 0x14111a37f: shr rcx, 0x3c
    rcx = t41;

    // 0x14111a383: mov rax, rsi
    rax = v3636;

    // 0x14111a386: shr rax, 0x20
    rax = t42;

    // 0x14111a38a: shr rax, cl
    rax = t43;

    // 0x14111a38d: xor rax, rsi
    rax = t44;

    // 0x14111a39a: mov r8, r9
    r8 = v3627;

    // 0x14111a39d: xor r8, rsi
    r8 = t45;

    // 0x14111a3a0: imul r8, rsi
    r8 = t46;

    // 0x14111a3a4: mov rcx, r8
    rcx = v3683;

    // 0x14111a3a7: shr rcx, 0x3c
    rcx = t47;

    // 0x14111a3ab: mov rdi, r8
    rdi = v3683;

    // 0x14111a3ae: shr rdi, 0x20
    rdi = t48;

    // 0x14111a3b2: shr rdi, cl
    rdi = t49;

    // 0x14111a3b5: imul rax, rdx
    rax = t50;

    // 0x14111a3b9: xor rdi, r8
    rdi = t51;

    // 0x14111a3bc: imul rdi, rsi
    rdi = t52;

    // 0x14111a3c0: mov r8, rbx
    r8 = v2984;

    // 0x14111a3ca: xor rax, rdi
    rax = t53;

    // 0x14111a3da: sete r12b
    r12 = t54;

    // 0x14111a3f3: mov rdx, r9
    rdx = v3627;

    // 0x14111a3f6: xor rdx, rax
    rdx = t55;

    // 0x14111a3f9: imul rdx, rax
    rdx = t56;

    // 0x14111a3fd: mov rcx, rdx
    rcx = v3792;

    // 0x14111a400: shr rcx, 0x3c
    rcx = t57;

    // 0x14111a404: mov rsi, rdx
    rsi = v3792;

    // 0x14111a407: shr rsi, 0x20
    rsi = t58;

    // 0x14111a40b: shr rsi, cl
    rsi = t59;

    // 0x14111a40e: xor rsi, rdx
    rsi = t60;

    // 0x14111a411: imul rsi, rax
    rsi = t61;

    // 0x14111a415: xor rsi, rdi
    rsi = t62;

    // 0x14111a429: sete bl
    rbx = t63;

    // 0x14111a439: mov rdx, r9
    rdx = v3627;

    // 0x14111a43c: xor rdx, rax
    rdx = t64;

    // 0x14111a43f: imul rdx, rax
    rdx = t65;

    // 0x14111a443: mov rcx, rdx
    rcx = v3877;

    // 0x14111a446: shr rcx, 0x3c
    rcx = t66;

    // 0x14111a44a: mov rsi, rdx
    rsi = v3877;

    // 0x14111a44d: shr rsi, 0x20
    rsi = t67;

    // 0x14111a451: shr rsi, cl
    rsi = t68;

    // 0x14111a454: xor rsi, rdx
    rsi = t69;

    // 0x14111a457: imul rsi, rax
    rsi = t70;

    // 0x14111a45b: xor rsi, rdi
    rsi = t71;

    // 0x14111a46b: sete dl
    rdx = t72;

    // 0x14111a471: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2831;

    // 0x14111a47d: mov rax, qword ptr [rbp - 0x80]
    rax = v2962;

    // 0x14111a483: mov ecx, edx
    rcx = t73;

    // 0x14111a485: and cl, bl
    rcx = t74;

    // 0x14111a487: and cl, r12b
    rcx = t75;

    // 0x14111a48a: movzx ecx, cl
    rcx = t76;

    // 0x14111a490: mov r12, r8
    r12 = v3727;

    // 0x14111a49d: or rcx, rax
    rcx = v4005;

    // 0x14111a4a0: and r15b, byte ptr [rbp - 0x10]
    r15 = t1;

    // 0x14111a4a4: and r15b, byte ptr [rbp - 0x18]
    r15 = t1;

    // 0x14111a4ac: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2932;

    // 0x14111a4b2: or rsi, r10
    rsi = v3729;

    // 0x14111a4b5: or rsi, rcx
    rsi = v4007;

    // 0x14111a4c2: imul r9, rsi
    r9 = v4053;

    // 0x14111a4d0: mov rax, rsi
    rax = v4046;

    // 0x14111a4d3: mul rcx
    rax = v4059;

    // 0x14111a4d6: mov r8, rax
    r8 = v4063;

    // 0x14111a4d9: mov rcx, rdx
    rcx = v4064;

    // 0x14111a4dc: add rcx, r9
    rcx = v4055;

    // 0x14111a4e9: mov rax, rsi
    rax = v4046;

    // 0x14111a4ec: mul rdx
    rax = v4080;

    // 0x14111a4ef: mov r10, rax
    r10 = v4084;

    // 0x14111a4f2: mov r9, rdx
    r9 = v4085;

    // 0x14111a4ff: imul rax, rsi
    rax = v4093;

    // 0x14111a503: add r9, rax
    r9 = v4095;

    // 0x14111a510: imul r15, rsi
    r15 = v4107;

    // 0x14111a51e: mov rax, rsi
    rax = v4046;

    // 0x14111a521: mul rdx
    rax = v4113;

    // 0x14111a524: add rdx, r15
    rdx = v4109;

    // 0x14111a534: mov r15, rax
    r15 = v4132;

    // 0x14111a55f: mov r10, rax
    r10 = v4176;

    // 0x14111a58a: mov r8, rax
    r8 = v4220;

    // 0x14111a5b2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2809;

    // 0x14111a5bc: mov rax, qword ptr [rbp - 0x78]
    rax = v2853;

    // 0x14111a5f1: add rsi, rdx
    rsi = v4312;

    // 0x14111a5f4: mov rdi, rbx
    rdi = v4030;

    // 0x14111a5f7: imul rsi, rbx
    rsi = v4324;

    // 0x14111a619: add rax, rcx
    rax = v4372;

    // 0x14111a61c: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2057;

    // 0x14111a623: lea rcx, [rsi + 0x38]
    rcx = t77;

    // 0x14111a631: and rdx, rcx
    rdx = t78;

    // 0x14111a667: shr rsi, 0x2a
    rsi = t79;

    // 0x14111a66f: adc esi, 0
    rsi = t80;

    // 0x14111a672: shl rsi, 0x2a
    rsi = t81;

    // 0x14111a676: or rsi, rdx
    rsi = t82;

    // 0x14111a686: mov rbx, r9
    rbx = v4264;

    // 0x14111a689: mov rdx, qword ptr [r14 + 0xc0]
    rdx = v2390;

    // 0x14111a697: sub rcx, rsi
    rcx = t83;

    // 0x14111a6a4: add r8, rcx
    r8 = t84;

    // 0x14111a6b1: mov r10, r11
    r10 = v3043;

    // 0x14111a6bb: mov rcx, r10
    rcx = v4555;

    // 0x14111a6c2: mov rdx, r10
    rdx = v4555;

    // 0x14111a6cc: imul r8, rdi
    r8 = v4536;

    // 0x14111a6d0: add r8, rsi
    r8 = t85;

    // 0x14111a6da: mov rdi, rdx
    rdi = v4603;

    // 0x14111a6e7: mov r9, r11
    r9 = v3043;

    // 0x14111a6f1: mov rcx, r9
    rcx = v4620;

    // 0x14111a6f8: mov r10, r9
    r10 = v4620;

    // 0x14111a70c: mov r12, r11
    r12 = v3043;

    // 0x14111a716: mov rcx, r12
    rcx = v4660;

    // 0x14111a71d: mov r13, r12
    r13 = v4660;

    // 0x14111a74f: mov r15, r11
    r15 = v3043;

    // 0x14111a759: mov rcx, r15
    rcx = v4738;

    // 0x14111a760: mov r12, r15
    r12 = v4738;

    // 0x14111a7a2: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x14111a7ac: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x14111a7c2: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x14111a7db: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x14111a801: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3045;

    // 0x14111a81e: mov r13, r11
    r13 = v3043;

    // 0x14111a828: mov rcx, r13
    rcx = v4968;

    // 0x14111a82f: mov r12, r13
    r12 = v4968;

    // 0x14111a869: mov rdi, rax
    rdi = v5042;

    // 0x14111a880: mov r15, rbx
    r15 = v4503;

    // 0x14111a883: mov rax, qword ptr [rbp - 0x28]
    rax = v2932;

    // 0x14111a8a9: sub rax, r9
    rax = v5126;

    // 0x14111a8bd: mov rcx, r11
    rcx = v5145;

    // 0x14111a8c4: mov r14, r11
    r14 = v5145;

    // 0x14111a8ce: imul rax, rdx
    rax = v5128;

    // 0x14111a8d2: add rax, r9
    rax = v5174;

    // 0x14111a8f8: sub r14, r8
    r14 = v5220;

    // 0x14111a908: mov cl, byte ptr [rbp - 2]
    rcx = t63;

    // 0x14111a90b: and cl, byte ptr [rbp - 1]
    rcx = t86;

    // 0x14111a90e: and cl, byte ptr [rbp - 0x50]
    rcx = t87;

    // 0x14111a911: mov ebx, ecx
    rbx = t88;

    // 0x14111a91d: mov r14, qword ptr [rbp - 0x88]
    r14 = v3627;

    // 0x14111a924: mov rdi, r14
    rdi = v5267;

    // 0x14111a927: xor rdi, r10
    rdi = t89;

    // 0x14111a92a: imul rdi, r10
    rdi = t90;

    // 0x14111a92e: mov rcx, rdi
    rcx = v5278;

    // 0x14111a931: shr rcx, 0x3c
    rcx = t91;

    // 0x14111a935: mov r11, rdi
    r11 = v5278;

    // 0x14111a938: shr r11, 0x20
    r11 = t92;

    // 0x14111a93c: shr r11, cl
    r11 = t93;

    // 0x14111a93f: movzx ecx, bl
    rcx = t94;

    // 0x14111a948: mov rbx, rcx
    rbx = v5311;

    // 0x14111a94f: xor r11, rdi
    r11 = t95;

    // 0x14111a952: imul r11, r10
    r11 = t96;

    // 0x14111a956: xor r11, qword ptr [rbp - 0x60]
    r11 = t97;

    // 0x14111a966: add rcx, rax
    rcx = v5178;

    // 0x14111a969: sub r11, rax
    r11 = t98;

    // 0x14111a96c: sub r11, r8
    r11 = v5374;

    // 0x14111a96f: sub r11, r9
    r11 = v5382;

    // 0x14111a984: sub r11, rax
    r11 = v5390;

    // 0x14111a991: add r8, r11
    r8 = t99;

    // 0x14111a997: add rcx, rax
    rcx = v5430;

    // 0x14111a9ab: add rax, r8
    rax = v5448;

    // 0x14111a9bc: mov r8, qword ptr [rbp - 0x40]
    r8 = v2794;

    // 0x14111a9cd: mov rax, qword ptr [rbp - 0x98]
    rax = v4860;

    // 0x14111a9d4: imul rcx, rax
    rcx = t100;

    // 0x14111a9d8: add rax, rdi
    rax = t101;

    // 0x14111a9db: add rcx, rdi
    rcx = t102;

    // 0x14111a9eb: sub rax, rsi
    rax = t103;

    // 0x14111a9ee: sub rcx, rsi
    rcx = t104;

    // 0x14111aa0c: or rdi, qword ptr [rbp - 0x80]
    rdi = v2962;

    // 0x14111aa10: or rdi, rdx
    rdi = v5214;

    // 0x14111aa13: or rdi, r12
    rdi = v5106;

    // 0x14111aa1e: sub rcx, rax
    rcx = v5532;

    // 0x14111aa21: add rsi, rax
    rsi = v5540;

    // 0x14111aa3b: mov rdi, r14
    rdi = v5267;

    // 0x14111aa3e: imul rdi, rsi
    rdi = t105;

    // 0x14111aa42: lea rbx, [rdi + rsi]
    rbx = t106;

    // 0x14111aa46: inc rbx
    rbx = t107;

    // 0x14111aa57: mov r9, qword ptr [rbp - 0x90]
    r9 = v5042;

    // 0x14111aa6c: sub r14, rsi
    r14 = v5665;

    // 0x14111aa84: mov r8, qword ptr [rbp - 0x30]
    r8 = v5086;

    // 0x14111aa88: imul r15, r8
    r15 = v5681;

    // 0x14111aaa1: mov rdi, rdx
    rdi = v5214;

    // 0x14111aaa4: or rdi, r9
    rdi = v5659;

    // 0x14111aab1: mov r10, qword ptr [rbp - 0x68]
    r10 = v4886;

    // 0x14111aab5: imul r9, r10
    r9 = t108;

    // 0x14111aabd: sub r10, r11
    r10 = t109;

    // 0x14111aaca: add r10, rdx
    r10 = t110;

    // 0x14111aad1: or rdi, r12
    rdi = v5106;

    // 0x14111aad4: or rdi, r8
    rdi = v5689;

    // 0x14111aad7: imul rdi, r10
    rdi = v5758;

    // 0x14111aadb: sub r9, rdi
    r9 = t111;

    // 0x14111aade: sub r9, r11
    r9 = t112;

    // 0x14111aae1: add r9, rdx
    r9 = t113;

    // 0x14111aae4: add r14, rsi
    r14 = v5661;

    // 0x14111aae7: mov r8, qword ptr [rbp - 0x38]
    r8 = v3729;

    // 0x14111ab01: sub rdx, r14
    rdx = v5848;

    // 0x14111ab0c: sub r15, rax
    r15 = v5691;

    // 0x14111ab24: sub r15, rax
    r15 = v5873;

    // 0x14111ab3c: or r8, qword ptr [rbp - 0x10]
    r8 = v5311;

    // 0x14111ab44: add r13, rcx
    r13 = v5624;

    // 0x14111ab47: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x14111ab4e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5460;

    // 0x14111ab5b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4220;

    // 0x14111ab62: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4873;

    // 0x14111ab6c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4243;

    // 0x14111ab77: add rdx, rcx
    rdx = v5995;

    // 0x14111ab7a: add rdx, qword ptr [rbp - 0xf0]
    rdx = v4407;

    // 0x14111ab95: mov r11, qword ptr [rbp - 0x88]
    r11 = v3627;

    // 0x14111ab9c: mov rsi, r11
    rsi = v6039;

    // 0x14111ab9f: xor rsi, rcx
    rsi = t114;

    // 0x14111aba2: imul rsi, rcx
    rsi = t115;

    // 0x14111aba6: mov rcx, rsi
    rcx = v6050;

    // 0x14111aba9: shr rcx, 0x3c
    rcx = t116;

    // 0x14111abad: mov rdx, rsi
    rdx = v6050;

    // 0x14111abb0: shr rdx, 0x20
    rdx = t117;

    // 0x14111abb4: shr rdx, cl
    rdx = t118;

    // 0x14111abb7: lea rcx, [rbx + r11]
    rcx = v6039;

    // 0x14111abbf: mov rbx, r11
    rbx = v6039;

    // 0x14111abcc: xor r11, r13
    r11 = t119;

    // 0x14111abcf: imul r11, r13
    r11 = t120;

    // 0x14111abd3: mov rcx, r11
    rcx = v6103;

    // 0x14111abd6: shr rcx, 0x3c
    rcx = t121;

    // 0x14111abda: mov rax, r11
    rax = v6103;

    // 0x14111abdd: shr rax, 0x20
    rax = t122;

    // 0x14111abe1: shr rax, cl
    rax = t123;

    // 0x14111abe4: xor rdx, rsi
    rdx = t124;

    // 0x14111abf1: imul rdx, rcx
    rdx = t125;

    // 0x14111abf5: xor rax, r11
    rax = t126;

    // 0x14111abf8: imul rax, r13
    rax = t127;

    // 0x14111abfc: xor rax, rdx
    rax = t128;

    // 0x14111ac09: xor rcx, rax
    rcx = t129;

    // 0x14111ac16: imul rbx, rax
    rbx = t130;

    // 0x14111ac1d: imul rax, rcx
    rax = t131;

    // 0x14111ac21: add rax, rbx
    rax = t132;

    // 0x14111ac24: sub rax, qword ptr [rbp - 0x58]
    rax = v6189;

    // 0x14111ac32: add rcx, rax
    rcx = t133;

    // 0x14111ac35: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5311;

    // 0x14111ac3d: add rcx, qword ptr [rbp - 0x38]
    rcx = v6079;

    // 0x14111ac4d: or rax, qword ptr [rbp - 0x80]
    rax = v6240;

    // 0x14111ac51: or rax, qword ptr [rbp - 0x48]
    rax = v6242;

    // 0x14111ac55: or rax, r8
    rax = v6249;

    // 0x14111ac62: imul rcx, rax
    rcx = v6263;

    // 0x14111ac83: sub r10, rdi
    r10 = t134;

    // 0x14111ac86: add rdi, qword ptr [rbp - 0x50]
    rdi = t135;

    // 0x14111ac8a: sub r10, r9
    r10 = v6294;

    // 0x14111ac8d: add rdi, r9
    rdi = v6302;

    // 0x14111ac9a: add rax, rdi
    rax = t136;

    // 0x14111aca1: mov rdi, rdx
    rdi = v6215;

    // 0x14111aca4: add rax, r10
    rax = v6328;

    // 0x14111acaf: mov rax, qword ptr [rbp - 0x100]
    rax = v4176;

    // 0x14111acb6: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4899;

    // 0x14111acc0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4199;

    // 0x14111accb: add rdx, rcx
    rdx = v6372;

    // 0x14111acce: add rdx, qword ptr [rbp - 0x108]
    rdx = v4424;

    // 0x14111ace5: or r8, qword ptr [rbp - 0x40]
    r8 = v5584;

    // 0x14111ace9: mov rax, qword ptr [rbp - 0xd8]
    rax = v4912;

    // 0x14111acf0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4942;

    // 0x14111acf7: sub rax, rcx
    rax = v6421;

    // 0x14111acfe: add r8, rcx
    r8 = v6423;

    // 0x14111ad09: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4155;

    // 0x14111ad10: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4925;

    // 0x14111ad1b: mov rax, qword ptr [rbp - 0x110]
    rax = v4132;

    // 0x14111ad25: add rdx, rcx
    rdx = v6460;

    // 0x14111ad28: add rdx, qword ptr [rbp - 0x118]
    rdx = v4441;

    // 0x14111ad3f: mov rax, qword ptr [rbp - 0x28]
    rax = v5342;

    // 0x14111ad43: sub rax, r14
    rax = v6509;

    // 0x14111ad46: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5858;

    // 0x14111ad4a: sub rax, rdx
    rax = v6511;

    // 0x14111ad4d: mov rcx, rax
    rcx = v6521;

    // 0x14111ad5a: add rax, rcx
    rax = t137;

    // 0x14111ad5d: add r14, qword ptr [rbp - 0xb0]
    r14 = v4847;

    // 0x14111ad64: add r14, rdx
    r14 = v6541;

    // 0x14111ad78: add rcx, rax
    rcx = v6559;

    // 0x14111ad8d: imul rax, qword ptr [rbp - 0x30]
    rax = v6590;

    // 0x14111ad92: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5924;

    // 0x14111ad96: sub r15, rdx
    r15 = v5906;

    // 0x14111adae: add rax, qword ptr [rbp - 0x20]
    rax = v6620;

    // 0x14111adb2: add rax, qword ptr [rbp - 0x70]
    rax = v6628;

    // 0x14111adb6: add rax, rdx
    rax = v6636;

    // 0x14111adb9: add rax, rcx
    rax = v6644;

    // 0x14111add4: pop rbp
    rbp = v2057;

    // 0x1403ec5af: mov rsp, r12
    rsp = v5958;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6221;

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
    rax = v6279;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6342;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6437;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401e3295: mov rsi, rdx
    rsi = v6760;

    // 0x1401e3298: mov rdx, rcx
    rdx = v6704;

    // 0x1401e32a5: mov r8, rsi
    r8 = v6838;

    // 0x1401e32ac: mov r14, r8
    r14 = v6846;

    // 0x1401e32b3: mov rcx, r8
    rcx = v6846;

    // 0x1401e32bd: xor r14, r8
    r14 = v6868;

    // 0x1401e32c4: xor r14, rsi
    r14 = v6882;

    // 0x1401e32cb: lea rdi, [rsp + 0x28]
    rdi = 0x7fff001fefc8;

    // 0x1401e32ef: xor r8, rsi
    r8 = v6914;

    // 0x1401e32f2: xor r8, rax
    r8 = v6916;

    // 0x1401e32fc: xor ecx, 0xa35ddbac
    rcx = 0xa35ddbac;

    // 0x1401e330c: imul rax, r14
    rax = 0x0;

    // 0x1401e3317: sub r10, rax
    r10 = v6947;

    // 0x1401e331f: lea rbx, [rsp + 0x30]
    rbx = 0x7fff001fefd0;

    // 0x1401e3324: mov r8, rbx
    r8 = v6968;

    // 0x1401e3327: mov r9, rdi
    r9 = v6895;

    // 0x1401e332a: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t145;
    *(uint8_t*)0x7fff001fee76 = t146;
    *(uint8_t*)0x7fff001fee75 = t147;
    *(uint8_t*)0x7fff001fee74 = t148;
    *(uint8_t*)0x7fff001fee73 = t149;
    *(uint8_t*)0x7fff001fee72 = t150;
    *(uint8_t*)0x7fff001fee71 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feecf = t159;
    *(uint8_t*)0x7fff001feece = t160;
    *(uint8_t*)0x7fff001feecd = t161;
    *(uint8_t*)0x7fff001feecc = t162;
    *(uint8_t*)0x7fff001feecb = t163;
    *(uint8_t*)0x7fff001feeca = t164;
    *(uint8_t*)0x7fff001feec9 = t165;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001fef2f = t173;
    *(uint8_t*)0x7fff001fef2e = t174;
    *(uint8_t*)0x7fff001fef2d = t175;
    *(uint8_t*)0x7fff001fef2c = t176;
    *(uint8_t*)0x7fff001fef2b = t177;
    *(uint8_t*)0x7fff001fef2a = t178;
    *(uint8_t*)0x7fff001fef29 = t179;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t180;
    *(uint8_t*)0x7fff001fef3e = t181;
    *(uint8_t*)0x7fff001fef3d = t182;
    *(uint8_t*)0x7fff001fef3c = t183;
    *(uint8_t*)0x7fff001fef3b = t184;
    *(uint8_t*)0x7fff001fef3a = t185;
    *(uint8_t*)0x7fff001fef39 = t186;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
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
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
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
    *(uint8_t*)0x7fff001fef97 = t201;
    *(uint8_t*)0x7fff001fef96 = t202;
    *(uint8_t*)0x7fff001fef95 = t203;
    *(uint8_t*)0x7fff001fef94 = t204;
    *(uint8_t*)0x7fff001fef93 = t205;
    *(uint8_t*)0x7fff001fef92 = t206;
    *(uint8_t*)0x7fff001fef91 = t207;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t208;
    *(uint8_t*)0x7fff001fef9e = t209;
    *(uint8_t*)0x7fff001fef9d = t210;
    *(uint8_t*)0x7fff001fef9c = t211;
    *(uint8_t*)0x7fff001fef9b = t212;
    *(uint8_t*)0x7fff001fef9a = t213;
    *(uint8_t*)0x7fff001fef99 = t214;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041b552: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011113b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011114c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14111a092: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14111a0b0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2796;

    // 0x14111a0bf: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xcb;
    *(uint8_t*)0x7fff001fed8e = 0x82;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x4a;
    *(uint8_t*)0x7fff001fed8b = 0x78;
    *(uint8_t*)0x7fff001fed8a = 0xe6;
    *(uint8_t*)0x7fff001fed89 = 0x1a;
    *(uint64_t*)0x7fff001fed88 = v2809;

    // 0x14111a0d9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x14111a0e7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2853;

    // 0x14111a10b: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf71a07605117431e;

    // 0x14111a121: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x356a20b0ca6910f2;

    // 0x14111a128: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2932;

    // 0x14111a138: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x356a20b0ca6910f1;

    // 0x14111a13f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2962;

    // 0x14111a153: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14111a172: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3045;

    // 0x14111a1db: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe168c5c981c8f3f5;

    // 0x14111a20e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3151;

    // 0x14111a21f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd56bddd14b09bdf1;

    // 0x14111a25f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6c67ee4ca9a26f35;

    // 0x14111a3c6: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3729;

    // 0x14111a3d7: cmp rax, rcx
    *(bytes<0>*)<sym> = t222;

    // 0x14111a3de: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t223;
    *(uint8_t*)0x7fff001fee2f = t223;

    // 0x14111a3ec: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t224;
    *(uint8_t*)0x7fff001fedae = t225;
    *(uint8_t*)0x7fff001fedad = t226;
    *(uint8_t*)0x7fff001fedac = t227;
    *(uint8_t*)0x7fff001fedab = t228;
    *(uint8_t*)0x7fff001fedaa = t229;
    *(uint8_t*)0x7fff001feda9 = t230;
    *(uint64_t*)0x7fff001feda8 = v3627;

    // 0x14111a418: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t231;
    *(uint8_t*)0x7fff001fedd6 = t232;
    *(uint8_t*)0x7fff001fedd5 = t233;
    *(uint8_t*)0x7fff001fedd4 = t234;
    *(uint8_t*)0x7fff001fedd3 = t235;
    *(uint8_t*)0x7fff001fedd2 = t236;
    *(uint8_t*)0x7fff001fedd1 = t237;
    *(uint64_t*)0x7fff001fedd0 = v3723;

    // 0x14111a426: cmp rsi, rax
    *(bytes<0>*)<sym> = t238;

    // 0x14111a42c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t239;
    *(uint8_t*)0x7fff001fee2e = t239;

    // 0x14111a468: cmp rsi, rax
    *(bytes<0>*)<sym> = t240;

    // 0x14111a47a: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14111a483: mov ecx, edx
    *(bytes<0>*)<sym> = t241;

    // 0x14111a48a: movzx ecx, cl
    *(bytes<0>*)<sym> = t242;
    *(bytes<0>*)<sym> = t243;

    // 0x14111a493: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3727;

    // 0x14111a537: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4132;

    // 0x14111a54b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4155;

    // 0x14111a562: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4176;

    // 0x14111a576: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4199;

    // 0x14111a58d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4220;

    // 0x14111a5a1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4243;

    // 0x14111a63c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4407;

    // 0x14111a64e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4424;

    // 0x14111a660: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4441;

    // 0x14111a66b: cmp rdx, 0x38
    *(bytes<0>*)<sym> = t244;

    // 0x14111a66f: adc esi, 0
    *(bytes<0>*)<sym> = t245;

    // 0x14111a690: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4505;

    // 0x14111a784: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4794;

    // 0x14111a79b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14111a7a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x96;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0x72;
    *(uint8_t*)0x7fff001fed83 = 0xad;
    *(uint8_t*)0x7fff001fed82 = 0x90;
    *(uint8_t*)0x7fff001fed81 = 0x28;
    *(uint64_t*)0x7fff001fed80 = v4847;

    // 0x14111a7b0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t246;
    *(uint8_t*)0x7fff001fed9e = t247;
    *(uint8_t*)0x7fff001fed9d = t248;
    *(uint8_t*)0x7fff001fed9c = t249;
    *(uint8_t*)0x7fff001fed9b = t250;
    *(uint8_t*)0x7fff001fed9a = t251;
    *(uint8_t*)0x7fff001fed99 = t252;
    *(uint64_t*)0x7fff001fed98 = v4860;

    // 0x14111a7bb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4873;

    // 0x14111a7c9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t253;
    *(uint8_t*)0x7fff001fedce = t254;
    *(uint8_t*)0x7fff001fedcd = t255;
    *(uint8_t*)0x7fff001fedcc = t256;
    *(uint8_t*)0x7fff001fedcb = t257;
    *(uint8_t*)0x7fff001fedca = t258;
    *(uint8_t*)0x7fff001fedc9 = t259;
    *(uint64_t*)0x7fff001fedc8 = v4886;

    // 0x14111a7d4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4899;

    // 0x14111a7e2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t260;
    *(uint8_t*)0x7fff001fed5e = t261;
    *(uint8_t*)0x7fff001fed5d = t262;
    *(uint8_t*)0x7fff001fed5c = t263;
    *(uint8_t*)0x7fff001fed5b = t264;
    *(uint8_t*)0x7fff001fed5a = t265;
    *(uint8_t*)0x7fff001fed59 = t266;
    *(uint64_t*)0x7fff001fed58 = v4912;

    // 0x14111a7f0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4925;

    // 0x14111a809: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4942;

    // 0x14111a843: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff00f = t267;
    *(uint8_t*)0x7fff001ff00e = t268;
    *(uint8_t*)0x7fff001ff00d = t269;
    *(uint8_t*)0x7fff001ff00c = t270;
    *(uint8_t*)0x7fff001ff00b = t271;
    *(uint8_t*)0x7fff001ff00a = t272;
    *(uint8_t*)0x7fff001ff009 = t273;
    *(uint64_t*)0x7fff001ff008 = v4588;

    // 0x14111a85b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x366a14f566314f26;

    // 0x14111a86c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5042;

    // 0x14111a889: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5086;

    // 0x14111a911: mov ebx, ecx
    *(bytes<0>*)<sym> = t274;

    // 0x14111a93f: movzx ecx, bl
    *(bytes<0>*)<sym> = t275;
    *(bytes<0>*)<sym> = t276;

    // 0x14111a94b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5311;

    // 0x14111a95a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t277;
    *(uint8_t*)0x7fff001fee0e = t278;
    *(uint8_t*)0x7fff001fee0d = t279;
    *(uint8_t*)0x7fff001fee0c = t280;
    *(uint8_t*)0x7fff001fee0b = t281;
    *(uint8_t*)0x7fff001fee0a = t282;
    *(uint8_t*)0x7fff001fee09 = t283;
    *(uint64_t*)0x7fff001fee08 = v5342;

    // 0x14111a9ae: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x94;
    *(uint8_t*)0x7fff001fee1e = 0xaa;
    *(uint8_t*)0x7fff001fee1d = 0x9f;
    *(uint8_t*)0x7fff001fee1c = 0x21;
    *(uint8_t*)0x7fff001fee1b = 0xce;
    *(uint8_t*)0x7fff001fee1a = 0xb;
    *(uint8_t*)0x7fff001fee19 = 0x55;
    *(uint64_t*)0x7fff001fee18 = v5460;

    // 0x14111aa16: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5584;

    // 0x14111aa9d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5705;

    // 0x14111aab9: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xc3;
    *(uint8_t*)0x7fff001fede6 = 0x16;
    *(uint8_t*)0x7fff001fede5 = 0x40;
    *(uint8_t*)0x7fff001fede4 = 0x81;
    *(uint8_t*)0x7fff001fede3 = 0x15;
    *(uint8_t*)0x7fff001fede2 = 0x9f;
    *(uint8_t*)0x7fff001fede1 = 0x5a;
    *(uint64_t*)0x7fff001fede0 = v5550;

    // 0x14111aacd: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5106;

    // 0x14111aaef: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5829;

    // 0x14111ab08: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5858;

    // 0x14111ab20: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5891;

    // 0x14111ab38: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5924;

    // 0x14111ab52: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x94;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x9f;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0xb;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v5960;

    // 0x14111ab56: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5950;

    // 0x14111ab81: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6007;

    // 0x14111ab86: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5988;

    // 0x14111abbb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t284;
    *(uint8_t*)0x7fff001fedfe = t285;
    *(uint8_t*)0x7fff001fedfd = t286;
    *(uint8_t*)0x7fff001fedfc = t287;
    *(uint8_t*)0x7fff001fedfb = t288;
    *(uint8_t*)0x7fff001fedfa = t289;
    *(uint8_t*)0x7fff001fedf9 = t290;
    *(uint64_t*)0x7fff001fedf8 = v6079;

    // 0x14111ac41: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
    *(uint64_t*)0x7fff001feec8 = v6221;

    // 0x14111ac7b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6279;

    // 0x14111aca7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v6342;

    // 0x14111acd5: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6365;

    // 0x14111acdd: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6384;

    // 0x14111ad01: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6437;

    // 0x14111ad2f: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v6479;

    // 0x14111ad37: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v6466;

    // 0x14111ad7b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6571;

    // 0x1403ec5b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ec5b7;

    // 0x1403ec5bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ec5c3;

    // 0x1401e328c: push r14
    *(uint8_t*)0x7fff001feff7 = t305;
    *(uint8_t*)0x7fff001feff6 = t306;
    *(uint8_t*)0x7fff001feff5 = t307;
    *(uint8_t*)0x7fff001feff4 = t308;
    *(uint8_t*)0x7fff001feff3 = t309;
    *(uint8_t*)0x7fff001feff2 = t310;
    *(uint8_t*)0x7fff001feff1 = t311;
    *(uint64_t*)0x7fff001feff0 = v6716;

    // 0x1401e328e: push rsi
    *(uint8_t*)0x7fff001fefef = t312;
    *(uint8_t*)0x7fff001fefee = t313;
    *(uint8_t*)0x7fff001fefed = t314;
    *(uint8_t*)0x7fff001fefec = t315;
    *(uint8_t*)0x7fff001fefeb = t316;
    *(uint8_t*)0x7fff001fefea = t317;
    *(uint8_t*)0x7fff001fefe9 = t318;
    *(uint64_t*)0x7fff001fefe8 = v6724;

    // 0x1401e328f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t319;
    *(uint8_t*)0x7fff001fefe6 = t320;
    *(uint8_t*)0x7fff001fefe5 = t321;
    *(uint8_t*)0x7fff001fefe4 = t322;
    *(uint8_t*)0x7fff001fefe3 = t323;
    *(uint8_t*)0x7fff001fefe2 = t324;
    *(uint8_t*)0x7fff001fefe1 = t325;
    *(uint64_t*)0x7fff001fefe0 = v6756;

    // 0x1401e3290: push rbx
    *(uint8_t*)0x7fff001fefdf = t326;
    *(uint8_t*)0x7fff001fefde = t327;
    *(uint8_t*)0x7fff001fefdd = t328;
    *(uint8_t*)0x7fff001fefdc = t329;
    *(uint8_t*)0x7fff001fefdb = t330;
    *(uint8_t*)0x7fff001fefda = t331;
    *(uint8_t*)0x7fff001fefd9 = t332;
    *(uint64_t*)0x7fff001fefd8 = v6754;

    // 0x1401e32d0: mov qword ptr [rdi], 0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = 0x0;

    // 0x1401e331a: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefc7 = 0xee;
    *(uint8_t*)0x7fff001fefc6 = 0xfa;
    *(uint8_t*)0x7fff001fefc5 = 0x53;
    *(uint8_t*)0x7fff001fefc4 = 0xe8;
    *(uint8_t*)0x7fff001fefc3 = 0x12;
    *(uint8_t*)0x7fff001fefc2 = 0xfd;
    *(uint8_t*)0x7fff001fefc1 = 0xb9;
    *(uint64_t*)0x7fff001fefc0 = v6923;

    // 0x1401e332a: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x1e;
    *(uint8_t*)0x7fff001fef99 = 0x33;
    *(uint64_t*)0x7fff001fef98 = 0x1401e332d;

    // 0x694b56f0c4c70401: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
