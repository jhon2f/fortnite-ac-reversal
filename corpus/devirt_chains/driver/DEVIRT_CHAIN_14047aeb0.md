# Devirtualized pseudocode — chain driver_14047aeb0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047aeb0` |
| seed | `0xb3d29aacb9416d2a` |
| insns_emulated | `4000` |
| expected_insns | `638` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef97e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 616 |
| raw mem_writes | 7497 |
| stmts after lifting | 8113 |
| constant-only writes before fold | 7458 |
| constant-only writes after fold  | 7458 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 6969 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef980
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2849)
    t2 = zext<?>(v2852)
    t3 = zext<?>(v2860)
    t4 = zext<?>(v2863)
    t5 = zext<?>(v2872)
    t6 = (v2880 >> 0x17)
    t7 = concat(0x0, (((~(v2916) & ~(v2920)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v2924)
    t9 = zext<?>(v2941)
   t10 = concat(0x0, ((v2958 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2966)
   t12 = (v2975 << 0x17)
   t13 = (v2873 | v2977)
   t14 = (v2792 >> 0x2e)
   t15 = zext<?>(v3005)
   t16 = concat(0x0, (((~(v3023) & ~(v3027)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((v3056 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3060)
   t19 = zext<?>(v3068)
   t20 = concat(0x0, ((v3088 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3092)
   t22 = zext<?>(v3100)
   t23 = zext<?>(v3109)
   t24 = (v3110 << 0x2e)
   t25 = (v3125 & v2984)
   t26 = (v3127 | v3118)
   t27 = (v3251 - v3134)
   t28 = (v3559 ^ v3557)
   t29 = (v3561 * v3557)
   t30 = (v3572 >> 0x3c)
   t31 = (v3581 >> 0x20)
   t32 = (v3583 >> (zext<64>(extract<7:0>(v3574)) & 0x3f))
   t33 = (v3599 ^ v3597)
   t34 = (v3601 * v3597)
   t35 = (v3612 >> 0x3c)
   t36 = (v3621 >> 0x20)
   t37 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t38 = (v3590 ^ v3568)
   t39 = (v3637 * v3557)
   t40 = (v3630 ^ v3608)
   t41 = (v3648 * v3597)
   t42 = (v3655 ^ v3644)
   t43 = (v3666 + v3659)
   t44 = (v3678 ^ v3676)
   t45 = (v3680 * v3676)
   t46 = (v3691 >> 0x3c)
   t47 = (v3700 >> 0x20)
   t48 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t49 = (v3709 ^ v3687)
   t50 = (v3716 * v3676)
   t51 = (v3723 ^ v3644)
   t52 = (v3734 ^ v3727)
   t53 = (v3745 ^ v3743)
   t54 = (v3758 * v3743)
   t55 = (v3769 >> 0x3c)
   t56 = (v3778 >> 0x20)
   t57 = (v3780 >> (zext<64>(extract<7:0>(v3771)) & 0x3f))
   t58 = (v3787 ^ v3765)
   t59 = (v3794 * v3743)
   t60 = (v3801 ^ v3644)
   t61 = (v3812 ^ v3805)
   t62 = (v3814 | v3736)
   t63 = concat(0x0, ((v3833 == 1) ? 0x1 : 0x0))
   t64 = (v3555 ^ v3941)
   t65 = (v3943 * v3941)
   t66 = (v3954 >> 0x3c)
   t67 = (v3963 >> 0x20)
   t68 = (v3965 >> (zext<64>(extract<7:0>(v3956)) & 0x3f))
   t69 = (v3972 ^ v3950)
   t70 = (v3992 * v3941)
   t71 = (v3999 ^ v3644)
   t72 = concat(0x0, ((v4036 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4040)
   t74 = (v4041 * v3668)
   t75 = (v4052 * v3874)
   t76 = (v4060 ^ v4058)
   t77 = (v4064 * v4058)
   t78 = (v4075 >> 0x3c)
   t79 = (v4084 >> 0x20)
   t80 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t81 = (v4102 ^ v4100)
   t82 = (v4104 * v4100)
   t83 = (v4115 >> 0x3c)
   t84 = (v4124 >> 0x20)
   t85 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t86 = (v4093 ^ v4071)
   t87 = (v4140 * v4058)
   t88 = (v4133 ^ v4111)
   t89 = (v4151 * v4100)
   t90 = (v4147 ^ v4158)
   t91 = (v4169 ^ v4162)
   t92 = (v4204 ^ v4191)
   t93 = (v4206 * v4191)
   t94 = (v4217 >> 0x3c)
   t95 = (v4226 >> 0x20)
   t96 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
   t97 = (v4235 ^ v4213)
   t98 = (v4242 * v4191)
   t99 = (v4249 ^ v4158)
  t100 = (v4260 ^ v4253)
  t101 = (v4284 ^ v4282)
  t102 = (v4286 * v4282)
  t103 = (v4297 >> 0x3c)
  t104 = (v4306 >> 0x20)
  t105 = (v4308 >> (zext<64>(extract<7:0>(v4299)) & 0x3f))
  t106 = (v4315 ^ v4293)
  t107 = (v4322 * v4282)
  t108 = (v4329 ^ v4158)
  t109 = (v4340 ^ v4333)
  t110 = (v4375 - v4048)
  t111 = (v4377 + 0xe1889)
  t112 = (v4397 | v4178)
  t113 = (v4399 | v4349)
  t114 = concat(0x0, ((v4411 == 0) ? 0x1 : 0x0))
  t115 = zext<?>(v4417)
  t116 = (v4048 + v4393)
  t117 = (v4447 - v4445)
  t118 = (v4511 - v4461)
  t119 = (v4847 - v4048)
  t120 = (v4862 - v4393)
  t121 = (v4872 - v4690)
  t122 = (v4888 + v4880)
  t123 = (v4898 + v4048)
  t124 = (v4393 + v4900)
  t125 = (v4927 + v4690)
  t126 = (v4943 + v4935)
  t127 = (v4965 - v4967)
  t128 = -(v5033)
  t129 = (v5053 - v5043)
  t130 = (v5033 + v5075)
  t131 = -(v5075)
  t132 = (v5110 + v5083)
  t133 = (v5122 | v4262)
  t134 = concat(extract<63:8>(v4690), 0x0)
  t135 = (v5124 | v4171)
  t136 = concat(extract<63:8>(v5140), ((v5145 == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v5140), 0xff)
  t138 = concat(extract<63:8>(v5140), 0xa6)
  t139 = (v5254 * v3874)
  t140 = (v5260 + v4062)
  t141 = -(v5451)
  t142 = (v5451 + v5461)
  t143 = -(v5465)
  t144 = (v5489 - v5465)
  t145 = (v5512 + v5504)
  t146 = (v5522 + v5538)
  t147 = (v5530 + v5538)
  t148 = -(v5550)
  t149 = (v4854 - v5705)
  t150 = (v5715 + v5707)
  t151 = (v5725 + v5705)
  t152 = (v5735 + v5727)
  t153 = (v5862 + v4957)
  t154 = (v5878 + v5870)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<31:0>(v2792)
  t240 = (v2849 & 0x7fffff)
  t241 = (v2860 + 0x14)
  t242 = (v2863 & 0x7fffff)
  t243 = -(v2852)
  t244 = (extract<31:0>(v2882) + extract<31:0>(v2922))
  t245 = (0x7fffff & v2924)
  t246 = (v2872 - 0x14)
  t247 = (v2924 + extract<31:0>(v2964))
  t248 = extract<31:0>(v2991)
  t249 = -(v2941)
  t250 = (v2924 & 0x7fffff)
  t251 = (extract<31:0>(v3058) & extract<31:0>(v2922))
  t252 = (v3060 | extract<31:0>(v3042))
  t253 = (v2966 & 0x7fffff)
  t254 = (extract<31:0>(v3090) & extract<31:0>(v2964))
  t255 = (v3092 + v3005)
  t256 = (v3100 + v3068)
  t257 = extract<63:56>(v3555)
  t258 = extract<55:48>(v3555)
  t259 = extract<47:40>(v3555)
  t260 = extract<39:32>(v3555)
  t261 = extract<31:24>(v3555)
  t262 = extract<23:16>(v3555)
  t263 = extract<15:8>(v3555)
  t264 = extract<63:56>(v3848)
  t265 = extract<55:48>(v3848)
  t266 = extract<47:40>(v3848)
  t267 = extract<39:32>(v3848)
  t268 = extract<31:24>(v3848)
  t269 = extract<23:16>(v3848)
  t270 = extract<15:8>(v3848)
  t271 = extract<63:56>(v3874)
  t272 = extract<55:48>(v3874)
  t273 = extract<47:40>(v3874)
  t274 = extract<39:32>(v3874)
  t275 = extract<31:24>(v3874)
  t276 = extract<23:16>(v3874)
  t277 = extract<15:8>(v3874)
  t278 = extract<63:56>(v3887)
  t279 = extract<55:48>(v3887)
  t280 = extract<47:40>(v3887)
  t281 = extract<39:32>(v3887)
  t282 = extract<31:24>(v3887)
  t283 = extract<23:16>(v3887)
  t284 = extract<15:8>(v3887)
  t285 = extract<63:56>(v3900)
  t286 = extract<55:48>(v3900)
  t287 = extract<47:40>(v3900)
  t288 = extract<39:32>(v3900)
  t289 = extract<31:24>(v3900)
  t290 = extract<23:16>(v3900)
  t291 = extract<15:8>(v3900)
  t292 = extract<63:56>(v3913)
  t293 = extract<55:48>(v3913)
  t294 = extract<47:40>(v3913)
  t295 = extract<39:32>(v3913)
  t296 = extract<31:24>(v3913)
  t297 = extract<23:16>(v3913)
  t298 = extract<15:8>(v3913)
  t299 = (v4003 - v4010)
  t300 = (extract<31:0>(v4038) & extract<31:0>(v3939))
  t301 = extract<63:56>(v4171)
  t302 = extract<55:48>(v4171)
  t303 = extract<47:40>(v4171)
  t304 = extract<39:32>(v4171)
  t305 = extract<31:24>(v4171)
  t306 = extract<23:16>(v4171)
  t307 = extract<15:8>(v4171)
  t308 = extract<63:56>(v4062)
  t309 = extract<55:48>(v4062)
  t310 = extract<47:40>(v4062)
  t311 = extract<39:32>(v4062)
  t312 = extract<31:24>(v4062)
  t313 = extract<23:16>(v4062)
  t314 = extract<15:8>(v4062)
  t315 = extract<63:56>(v4262)
  t316 = extract<55:48>(v4262)
  t317 = extract<47:40>(v4262)
  t318 = extract<39:32>(v4262)
  t319 = extract<31:24>(v4262)
  t320 = extract<23:16>(v4262)
  t321 = extract<15:8>(v4262)
  t322 = extract<63:56>(v4342)
  t323 = extract<55:48>(v4342)
  t324 = extract<47:40>(v4342)
  t325 = extract<39:32>(v4342)
  t326 = extract<31:24>(v4342)
  t327 = extract<23:16>(v4342)
  t328 = extract<15:8>(v4342)
  t329 = (extract<31:0>(v4415) & 0x1)
  t330 = extract<63:56>(v4900)
  t331 = extract<55:48>(v4900)
  t332 = extract<47:40>(v4900)
  t333 = extract<39:32>(v4900)
  t334 = extract<31:24>(v4900)
  t335 = extract<23:16>(v4900)
  t336 = extract<15:8>(v4900)
  t337 = extract<63:56>(v4957)
  t338 = extract<55:48>(v4957)
  t339 = extract<47:40>(v4957)
  t340 = extract<39:32>(v4957)
  t341 = extract<31:24>(v4957)
  t342 = extract<23:16>(v4957)
  t343 = extract<15:8>(v4957)
  t344 = extract<63:56>(v5017)
  t345 = extract<55:48>(v5017)
  t346 = extract<47:40>(v5017)
  t347 = extract<39:32>(v5017)
  t348 = extract<31:24>(v5017)
  t349 = extract<23:16>(v5017)
  t350 = extract<15:8>(v5017)
  t351 = extract<63:56>(v5114)
  t352 = extract<55:48>(v5114)
  t353 = extract<47:40>(v5114)
  t354 = extract<39:32>(v5114)
  t355 = extract<31:24>(v5114)
  t356 = extract<23:16>(v5114)
  t357 = extract<15:8>(v5114)
  t358 = extract<63:56>(v5264)
  t359 = extract<55:48>(v5264)
  t360 = extract<47:40>(v5264)
  t361 = extract<39:32>(v5264)
  t362 = extract<31:24>(v5264)
  t363 = extract<23:16>(v5264)
  t364 = extract<15:8>(v5264)
  t365 = extract<63:56>(v5422)
  t366 = extract<55:48>(v5422)
  t367 = extract<47:40>(v5422)
  t368 = extract<39:32>(v5422)
  t369 = extract<31:24>(v5422)
  t370 = extract<23:16>(v5422)
  t371 = extract<15:8>(v5422)
  t372 = extract<63:56>(v5570)
  t373 = extract<55:48>(v5570)
  t374 = extract<47:40>(v5570)
  t375 = extract<39:32>(v5570)
  t376 = extract<31:24>(v5570)
  t377 = extract<23:16>(v5570)
  t378 = extract<15:8>(v5570)
  t379 = extract<63:56>(v5749)
  t380 = extract<55:48>(v5749)
  t381 = extract<47:40>(v5749)
  t382 = extract<39:32>(v5749)
  t383 = extract<31:24>(v5749)
  t384 = extract<23:16>(v5749)
  t385 = extract<15:8>(v5749)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417101fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141183dd2: mov rbp, rsp
    rbp = v2770;

    // 0x141183ddc: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141183de4: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141183dec: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141183e2e: lea r11d, [rcx + rax]
    r11 = t1;

    // 0x141183e32: and r11d, esi
    r11 = t2;

    // 0x141183e35: lea edx, [rax + rcx]
    rdx = t3;

    // 0x141183e38: add edx, 0x14
    rdx = t4;

    // 0x141183e3b: and edx, esi
    rdx = t5;

    // 0x141183e3d: mov r8, rcx
    r8 = v2792;

    // 0x141183e40: shr r8, 0x17
    r8 = t6;

    // 0x141183e44: mov rdi, rax
    rdi = v2834;

    // 0x141183e56: seta bl
    rbx = t7;

    // 0x141183e59: add r8d, ebx
    r8 = t8;

    // 0x141183e5c: add edi, r8d
    rdi = t8;

    // 0x141183e5f: and esi, edi
    rsi = t9;

    // 0x141183e67: setb r9b
    r9 = t10;

    // 0x141183e6b: add edi, r9d
    rdi = t11;

    // 0x141183e6e: mov r11, rdi
    r11 = v2967;

    // 0x141183e71: shl r11, 0x17
    r11 = t12;

    // 0x141183e75: or rdx, r11
    rdx = t13;

    // 0x141183e78: shr rcx, 0x2e
    rcx = t14;

    // 0x141183e80: add eax, ecx
    rax = t15;

    // 0x141183e87: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141183e96: seta cl
    rcx = t16;

    // 0x141183ea2: sete sil
    rsi = t17;

    // 0x141183ea6: and esi, ebx
    rsi = t18;

    // 0x141183ea8: or esi, ecx
    rsi = t19;

    // 0x141183eb2: sete cl
    rcx = t20;

    // 0x141183eb5: and ecx, r9d
    rcx = t21;

    // 0x141183eb8: add ecx, eax
    rcx = t22;

    // 0x141183eba: add ecx, esi
    rcx = t23;

    // 0x141183ebc: shl rcx, 0x2e
    rcx = t24;

    // 0x141183eca: and r8, rdx
    r8 = t25;

    // 0x141183ecd: or r8, rcx
    r8 = t26;

    // 0x141183f21: mov rdi, rcx
    rdi = v3172;

    // 0x141183f32: mov r11, rdx
    r11 = v3249;

    // 0x141183f35: sub r11, r8
    r11 = t27;

    // 0x141183f38: imul r11, rax
    r11 = v3253;

    // 0x141183f49: mov rcx, r10
    rcx = v3029;

    // 0x141183f63: mov rcx, r15
    rcx = v2794;

    // 0x141183f74: mov rax, rcx
    rax = v3315;

    // 0x141183f7a: mov rsi, rax
    rsi = v3326;

    // 0x141183f9f: imul r9, rdi
    r9 = v3294;

    // 0x141183fa3: add rax, rsi
    rax = v3331;

    // 0x141183fb2: lea rcx, [rax + rsi]
    rcx = v3381;

    // 0x141183fb9: add rsi, rsi
    rsi = v3385;

    // 0x141183fbc: mov r10, rcx
    r10 = v3383;

    // 0x141183fbf: sub rcx, rsi
    rcx = v3383;

    // 0x141183fc2: mov rsi, rax
    rsi = v3365;

    // 0x141183fd8: mov rbx, rax
    rbx = v3365;

    // 0x14118400d: mov r10, rdx
    r10 = v3535;

    // 0x141184017: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141184026: mov rsi, rdi
    rsi = v3555;

    // 0x141184029: xor rsi, rdx
    rsi = t28;

    // 0x14118402c: imul rsi, rdx
    rsi = t29;

    // 0x141184030: mov rcx, rsi
    rcx = v3568;

    // 0x141184033: shr rcx, 0x3c
    rcx = t30;

    // 0x141184037: mov rax, rsi
    rax = v3568;

    // 0x14118403a: shr rax, 0x20
    rax = t31;

    // 0x14118403e: shr rax, cl
    rax = t32;

    // 0x14118404b: mov r14, rdi
    r14 = v3555;

    // 0x14118404e: xor r14, rbx
    r14 = t33;

    // 0x141184051: imul r14, rbx
    r14 = t34;

    // 0x141184055: mov rcx, r14
    rcx = v3608;

    // 0x141184058: shr rcx, 0x3c
    rcx = t35;

    // 0x14118405c: mov r15, r14
    r15 = v3608;

    // 0x14118405f: shr r15, 0x20
    r15 = t36;

    // 0x141184063: shr r15, cl
    r15 = t37;

    // 0x141184066: xor rax, rsi
    rax = t38;

    // 0x141184069: imul rax, rdx
    rax = t39;

    // 0x14118406d: xor r15, r14
    r15 = t40;

    // 0x141184070: imul r15, rbx
    r15 = t41;

    // 0x141184074: xor r15, rax
    r15 = t42;

    // 0x141184081: add rsi, r15
    rsi = t43;

    // 0x14118408e: mov rbx, rdi
    rbx = v3555;

    // 0x141184091: xor rbx, rdx
    rbx = t44;

    // 0x141184094: imul rbx, rdx
    rbx = t45;

    // 0x141184098: mov rcx, rbx
    rcx = v3687;

    // 0x14118409b: shr rcx, 0x3c
    rcx = t46;

    // 0x14118409f: mov r14, rbx
    r14 = v3687;

    // 0x1411840a2: shr r14, 0x20
    r14 = t47;

    // 0x1411840a6: shr r14, cl
    r14 = t48;

    // 0x1411840a9: xor r14, rbx
    r14 = t49;

    // 0x1411840ac: imul r14, rdx
    r14 = t50;

    // 0x1411840b0: xor r14, rax
    r14 = t51;

    // 0x1411840bd: xor rbx, r14
    rbx = t52;

    // 0x1411840ca: mov r14, rdi
    r14 = v3555;

    // 0x1411840d1: xor r14, rdx
    r14 = t53;

    // 0x1411840d4: imul r14, rdx
    r14 = t54;

    // 0x1411840d8: mov rcx, r14
    rcx = v3765;

    // 0x1411840db: shr rcx, 0x3c
    rcx = t55;

    // 0x1411840df: mov r15, r14
    r15 = v3765;

    // 0x1411840e2: shr r15, 0x20
    r15 = t56;

    // 0x1411840e6: shr r15, cl
    r15 = t57;

    // 0x1411840e9: xor r15, r14
    r15 = t58;

    // 0x1411840ec: imul r15, rdx
    r15 = t59;

    // 0x1411840f0: xor r15, rax
    r15 = t60;

    // 0x1411840fd: xor rcx, r15
    rcx = t61;

    // 0x141184102: or rcx, rbx
    rcx = t62;

    // 0x141184105: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14118410d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141184116: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141184125: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x141184131: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14118413d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14118414c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141184164: sete dl
    rdx = t63;

    // 0x141184171: xor rdi, r8
    rdi = t64;

    // 0x141184174: imul rdi, r8
    rdi = t65;

    // 0x141184178: mov rcx, rdi
    rcx = v3950;

    // 0x14118417b: shr rcx, 0x3c
    rcx = t66;

    // 0x14118417f: mov rbx, rdi
    rbx = v3950;

    // 0x141184182: shr rbx, 0x20
    rbx = t67;

    // 0x141184186: shr rbx, cl
    rbx = t68;

    // 0x141184194: xor rbx, rdi
    rbx = t69;

    // 0x141184197: imul rbx, r8
    rbx = t70;

    // 0x14118419b: xor rbx, rax
    rbx = t71;

    // 0x1411841b5: sete r12b
    r12 = t72;

    // 0x1411841b9: and r12d, edx
    r12 = t73;

    // 0x1411841bc: imul r12, rsi
    r12 = t74;

    // 0x1411841ca: imul rax, r14
    rax = t75;

    // 0x1411841d8: mov rdi, rax
    rdi = v4054;

    // 0x1411841db: mov r10, rax
    r10 = v4054;

    // 0x1411841de: xor rdi, rsi
    rdi = t76;

    // 0x1411841e1: imul rdi, rsi
    rdi = t77;

    // 0x1411841e5: mov rcx, rdi
    rcx = v4071;

    // 0x1411841e8: shr rcx, 0x3c
    rcx = t78;

    // 0x1411841ec: mov rdx, rdi
    rdx = v4071;

    // 0x1411841ef: shr rdx, 0x20
    rdx = t79;

    // 0x1411841f3: shr rdx, cl
    rdx = t80;

    // 0x141184200: mov r9, rax
    r9 = v4054;

    // 0x141184203: xor r9, r8
    r9 = t81;

    // 0x141184206: imul r9, r8
    r9 = t82;

    // 0x14118420a: mov rcx, r9
    rcx = v4111;

    // 0x14118420d: shr rcx, 0x3c
    rcx = t83;

    // 0x141184211: mov rax, r9
    rax = v4111;

    // 0x141184214: shr rax, 0x20
    rax = t84;

    // 0x141184218: shr rax, cl
    rax = t85;

    // 0x14118421b: xor rdx, rdi
    rdx = t86;

    // 0x14118421e: imul rdx, rsi
    rdx = t87;

    // 0x141184222: xor rax, r9
    rax = t88;

    // 0x141184225: imul rax, r8
    rax = t89;

    // 0x141184229: xor rdx, rax
    rdx = t90;

    // 0x141184236: xor rcx, rdx
    rcx = t91;

    // 0x141184239: mov r8, rcx
    r8 = v4171;

    // 0x14118424e: mov rsi, r10
    rsi = v4062;

    // 0x141184251: xor rsi, rdx
    rsi = t92;

    // 0x141184254: imul rsi, rdx
    rsi = t93;

    // 0x141184258: mov rcx, rsi
    rcx = v4213;

    // 0x14118425b: shr rcx, 0x3c
    rcx = t94;

    // 0x14118425f: mov rdi, rsi
    rdi = v4213;

    // 0x141184262: shr rdi, 0x20
    rdi = t95;

    // 0x141184266: shr rdi, cl
    rdi = t96;

    // 0x141184269: xor rdi, rsi
    rdi = t97;

    // 0x14118426c: imul rdi, rdx
    rdi = t98;

    // 0x141184270: xor rdi, rax
    rdi = t99;

    // 0x14118427d: xor rcx, rdi
    rcx = t100;

    // 0x141184280: mov r9, rcx
    r9 = v4262;

    // 0x141184291: mov rsi, r10
    rsi = v4062;

    // 0x141184294: xor rsi, rdx
    rsi = t101;

    // 0x141184297: imul rsi, rdx
    rsi = t102;

    // 0x14118429b: mov rcx, rsi
    rcx = v4293;

    // 0x14118429e: shr rcx, 0x3c
    rcx = t103;

    // 0x1411842a2: mov rdi, rsi
    rdi = v4293;

    // 0x1411842a5: shr rdi, 0x20
    rdi = t104;

    // 0x1411842a9: shr rdi, cl
    rdi = t105;

    // 0x1411842ac: xor rdi, rsi
    rdi = t106;

    // 0x1411842af: imul rdi, rdx
    rdi = t107;

    // 0x1411842b3: xor rdi, rax
    rdi = t108;

    // 0x1411842c0: xor rax, rdi
    rax = t109;

    // 0x1411842c3: mov rdx, rax
    rdx = v4342;

    // 0x1411842ca: mov r10, qword ptr [rbp - 0x20]
    r10 = v2796;

    // 0x1411842e1: sub rbx, r12
    rbx = t110;

    // 0x1411842e4: add rbx, 0xe1889
    rbx = t111;

    // 0x1411842eb: imul rbx, r11
    rbx = v4385;

    // 0x1411842ef: mov rax, r9
    rax = v4269;

    // 0x1411842f2: or rax, r8
    rax = t112;

    // 0x1411842f5: or rax, rdx
    rax = t113;

    // 0x1411842fd: setne al
    rax = t114;

    // 0x141184300: and eax, ecx
    rax = t115;

    // 0x141184305: mov rcx, rax
    rcx = v4425;

    // 0x14118430c: lea rax, [r12 + rbx]
    rax = t116;

    // 0x14118431a: sub r9, rax
    r9 = t117;

    // 0x141184321: add rax, r9
    rax = v4445;

    // 0x14118432e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x141184332: mov r13, rsi
    r13 = v4471;

    // 0x141184335: xor r13, rdx
    r13 = v4469;

    // 0x14118433c: mov rcx, r13
    rcx = v4482;

    // 0x141184343: mov r8, r13
    r8 = v4482;

    // 0x14118434a: shr r8, cl
    r8 = v4497;

    // 0x141184357: sub r14, rax
    r14 = t118;

    // 0x14118436b: mov r13, rsi
    r13 = v4471;

    // 0x14118436e: xor r13, rdx
    r13 = v4532;

    // 0x141184375: mov rcx, r13
    rcx = v4543;

    // 0x14118437c: mov rax, r13
    rax = v4543;

    // 0x14118439a: mov rdx, rsi
    rdx = v4471;

    // 0x14118439d: xor rdx, rdi
    rdx = v4590;

    // 0x1411843a4: mov rcx, rdx
    rcx = v4601;

    // 0x1411843ab: mov r13, rdx
    r13 = v4601;

    // 0x1411843dc: mov r10, qword ptr [rbp - 0x18]
    r10 = v3172;

    // 0x1411843ea: imul r14, rdx
    r14 = v4513;

    // 0x1411843fe: mov rdi, rsi
    rdi = v4471;

    // 0x141184401: xor rsi, rdx
    rsi = v4703;

    // 0x141184408: mov rcx, rsi
    rcx = v4714;

    // 0x14118440f: mov r13, rsi
    r13 = v4714;

    // 0x141184444: mov r13, rdi
    r13 = v4705;

    // 0x141184447: xor r13, rsi
    r13 = v4787;

    // 0x14118444e: mov rcx, r13
    rcx = v4798;

    // 0x141184455: mov rdx, r13
    rdx = v4798;

    // 0x14118446f: sub rdx, r12
    rdx = t119;

    // 0x141184472: mov rax, rdx
    rax = v4854;

    // 0x141184475: sub rax, rbx
    rax = t120;

    // 0x141184478: sub rax, r9
    rax = v4864;

    // 0x14118447b: sub rax, r14
    rax = t121;

    // 0x141184488: add rsi, rax
    rsi = t122;

    // 0x14118448b: mov rax, qword ptr [rbp - 0x30]
    rax = v3835;

    // 0x14118448f: add rax, r12
    rax = t123;

    // 0x141184496: add rbx, rax
    rbx = t124;

    // 0x141184499: add rbx, r9
    rbx = v4919;

    // 0x14118449c: add rbx, r14
    rbx = t125;

    // 0x1411844a9: add r15, rbx
    r15 = t126;

    // 0x1411844b0: add r15, rsi
    r15 = v4945;

    // 0x1411844b3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3555;

    // 0x1411844b7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3887;

    // 0x1411844bb: sub rcx, rsi
    rcx = t127;

    // 0x1411844be: mov rax, qword ptr [rbp - 0x20]
    rax = v2796;

    // 0x1411844d4: or r8, r10
    r8 = v4829;

    // 0x1411844db: add r8, rsi
    r8 = v4967;

    // 0x1411844e8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3926;

    // 0x1411844f0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3848;

    // 0x1411844f4: sub rax, rsi
    rax = t128;

    // 0x1411844f7: imul rax, r11
    rax = v5035;

    // 0x141184509: sub r9, rsi
    r9 = t128;

    // 0x14118450c: sub r9, rax
    r9 = t129;

    // 0x14118450f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4425;

    // 0x141184517: add r9, rax
    r9 = v5043;

    // 0x14118451a: add rsi, r9
    rsi = t130;

    // 0x14118451d: mov rax, r10
    rax = v4829;

    // 0x141184520: mov r13, qword ptr [rbp - 0x38]
    r13 = v4677;

    // 0x141184524: or rax, r13
    rax = v5093;

    // 0x141184527: neg r9
    r9 = t131;

    // 0x14118452a: imul r9, rax
    r9 = v5102;

    // 0x14118452e: add r9, rsi
    r9 = t132;

    // 0x141184531: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4342;

    // 0x141184535: or rsi, qword ptr [rbp - 0x50]
    rsi = t133;

    // 0x141184539: mov r14b, byte ptr [rbp - 2]
    r14 = t134;

    // 0x141184540: or rsi, qword ptr [rbp - 0x58]
    rsi = t135;

    // 0x141184544: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x141184559: sete sil
    rsi = t136;

    // 0x14118455d: or sil, r14b
    rsi = t136;

    // 0x141184562: or sil, cl
    rsi = t137;

    // 0x141184565: and sil, bl
    rsi = t138;

    // 0x141184570: or r8, rax
    r8 = v5095;

    // 0x14118457d: imul rax, r8
    rax = v5223;

    // 0x14118458e: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v3029;

    // 0x1411845a8: imul rax, qword ptr [rbp - 0x80]
    rax = t139;

    // 0x1411845ad: imul rax, r8
    rax = v5256;

    // 0x1411845b1: add rax, qword ptr [rbp - 0x60]
    rax = t140;

    // 0x1411845bd: mov rsi, r11
    rsi = v4368;

    // 0x1411845c0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2794;

    // 0x1411845e4: add rax, rbx
    rax = v5285;

    // 0x1411845f5: add rsi, r9
    rsi = v5299;

    // 0x1411845fc: add rax, rsi
    rax = v5325;

    // 0x1411845ff: sub r9, rsi
    r9 = v5299;

    // 0x141184602: mov rsi, r9
    rsi = v5337;

    // 0x141184605: sub rsi, rbx
    rsi = v5345;

    // 0x141184608: add rsi, qword ptr [rbp - 0x90]
    rsi = v3535;

    // 0x14118460f: imul rsi, r13
    rsi = v5355;

    // 0x141184613: add rax, rsi
    rax = v5363;

    // 0x14118461d: add r9, rax
    r9 = v5367;

    // 0x141184632: imul rax, r8
    rax = v5406;

    // 0x141184643: imul rsi, qword ptr [rbp - 0x98]
    rsi = v3900;

    // 0x14118465d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2821;

    // 0x141184676: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3913;

    // 0x14118467d: sub r8, r14
    r8 = t141;

    // 0x141184680: imul r8, r11
    r8 = v5453;

    // 0x141184684: add r14, r8
    r14 = t142;

    // 0x141184687: sub rax, r14
    rax = t143;

    // 0x141184698: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2796;

    // 0x14118469f: sub rsi, r14
    rsi = t144;

    // 0x1411846a2: sub rsi, rax
    rsi = v5496;

    // 0x1411846af: add r9, rsi
    r9 = t145;

    // 0x1411846b2: add r14, rax
    r14 = v5465;

    // 0x1411846b5: add rax, r8
    rax = v5461;

    // 0x1411846b8: imul r9, r13
    r9 = v5514;

    // 0x1411846bc: add r14, r9
    r14 = t146;

    // 0x1411846bf: add rax, r9
    rax = t147;

    // 0x1411846c2: neg rax
    rax = t148;

    // 0x1411846c9: add rax, r14
    rax = v5542;

    // 0x1411846e1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3835;

    // 0x1411846f5: imul rsi, r11
    rsi = v5610;

    // 0x1411846fc: mov r9, r8
    r9 = v5622;

    // 0x141184713: add rsi, r8
    rsi = v5646;

    // 0x141184734: add r8, rax
    r8 = v5674;

    // 0x14118473f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3861;

    // 0x141184746: sub rdx, r9
    rdx = t149;

    // 0x141184753: add rax, rdx
    rax = t150;

    // 0x141184756: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4900;

    // 0x14118475a: add rsi, r9
    rsi = t151;

    // 0x141184767: add rdx, rsi
    rdx = t152;

    // 0x14118476e: add rdx, rax
    rdx = v5737;

    // 0x141184783: imul rax, r11
    rax = v5768;

    // 0x141184791: imul r11, rdx
    r11 = v5774;

    // 0x1411847a6: sub r11, rdx
    r11 = v5776;

    // 0x1411847b6: imul rsi, r13
    rsi = v5804;

    // 0x1411847d1: add rax, rdx
    rax = v5838;

    // 0x1411847d7: add rax, r8
    rax = v5854;

    // 0x1411847da: add rax, r15
    rax = t153;

    // 0x1411847e7: add rcx, rax
    rcx = t154;

    // 0x1411847f1: pop rbp
    rbp = v2057;

    // 0x1403a4caf: mov rsp, r12
    rsp = v5147;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5017;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5114;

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
    r9 = v5264;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5387;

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
    rbx = v5422;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5570;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a4cbf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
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
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x14047aec7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171020c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171021d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141183dd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141183e18: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2821;

    // 0x141183e2e: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t239;

    // 0x141183e32: and r11d, esi
    *(bytes<0>*)<sym> = t240;

    // 0x141183e35: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t239;

    // 0x141183e38: add edx, 0x14
    *(bytes<0>*)<sym> = t241;

    // 0x141183e3b: and edx, esi
    *(bytes<0>*)<sym> = t242;

    // 0x141183e53: cmp r9d, r11d
    *(bytes<0>*)<sym> = t243;

    // 0x141183e59: add r8d, ebx
    *(bytes<0>*)<sym> = t244;

    // 0x141183e5f: and esi, edi
    *(bytes<0>*)<sym> = t245;

    // 0x141183e64: cmp edx, 0x14
    *(bytes<0>*)<sym> = t246;

    // 0x141183e6b: add edi, r9d
    *(bytes<0>*)<sym> = t247;

    // 0x141183e80: add eax, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x141183e84: cmp r10d, esi
    *(bytes<0>*)<sym> = t249;

    // 0x141183e8f: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3029;

    // 0x141183e9b: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t250;

    // 0x141183ea6: and esi, ebx
    *(bytes<0>*)<sym> = t251;

    // 0x141183ea8: or esi, ecx
    *(bytes<0>*)<sym> = t252;

    // 0x141183eac: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t253;

    // 0x141183eb5: and ecx, r9d
    *(bytes<0>*)<sym> = t254;

    // 0x141183eb8: add ecx, eax
    *(bytes<0>*)<sym> = t255;

    // 0x141183eba: add ecx, esi
    *(bytes<0>*)<sym> = t256;

    // 0x141183eda: cmp r14, rax
    *(bytes<0>*)<sym> = 0x97205fe377851d;

    // 0x141183edd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141183eed: cmp r14, rax
    *(bytes<0>*)<sym> = 0x97205fe377851e;

    // 0x141183eff: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66012c6030cb8efa;

    // 0x141183f05: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x141183f12: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66012c6030cb8ef9;

    // 0x141183f15: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xe3;
    *(uint8_t*)0x7fff001fee16 = 0x77;
    *(uint8_t*)0x7fff001fee15 = 0x2e;
    *(uint8_t*)0x7fff001fee14 = 0x4b;
    *(uint8_t*)0x7fff001fee13 = 0x9c;
    *(uint8_t*)0x7fff001fee12 = 0x40;
    *(uint8_t*)0x7fff001fee11 = 0x98;
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x141183f1c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141183f24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3172;

    // 0x141183f5f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x141183fef: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141183ff8: cmp r10, rbx
    *(bytes<0>*)<sym> = v3444;

    // 0x141184010: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x45;
    *(uint8_t*)0x7fff001feda6 = 0x8b;
    *(uint8_t*)0x7fff001feda5 = 0x65;
    *(uint8_t*)0x7fff001feda4 = 0xc3;
    *(uint8_t*)0x7fff001feda3 = 0x4;
    *(uint8_t*)0x7fff001feda2 = 0x6e;
    *(uint8_t*)0x7fff001feda1 = 0xdf;
    *(uint64_t*)0x7fff001feda0 = v3535;

    // 0x1411840cd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v3555;

    // 0x141184109: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xa0;
    *(uint8_t*)0x7fff001fee06 = 0x7a;
    *(uint8_t*)0x7fff001fee05 = 0xdd;
    *(uint8_t*)0x7fff001fee04 = 0x94;
    *(uint8_t*)0x7fff001fee03 = 0x1;
    *(uint8_t*)0x7fff001fee02 = 0xda;
    *(uint8_t*)0x7fff001fee01 = 0x1e;
    *(uint64_t*)0x7fff001fee00 = v3835;

    // 0x141184112: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t264;
    *(uint8_t*)0x7fff001fedbe = t265;
    *(uint8_t*)0x7fff001fedbd = t266;
    *(uint8_t*)0x7fff001fedbc = t267;
    *(uint8_t*)0x7fff001fedbb = t268;
    *(uint8_t*)0x7fff001fedba = t269;
    *(uint8_t*)0x7fff001fedb9 = t270;
    *(uint64_t*)0x7fff001fedb8 = v3848;

    // 0x14118411e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3861;

    // 0x14118412d: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t271;
    *(uint8_t*)0x7fff001fedb6 = t272;
    *(uint8_t*)0x7fff001fedb5 = t273;
    *(uint8_t*)0x7fff001fedb4 = t274;
    *(uint8_t*)0x7fff001fedb3 = t275;
    *(uint8_t*)0x7fff001fedb2 = t276;
    *(uint8_t*)0x7fff001fedb1 = t277;
    *(uint64_t*)0x7fff001fedb0 = v3874;

    // 0x141184139: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t278;
    *(uint8_t*)0x7fff001fedc6 = t279;
    *(uint8_t*)0x7fff001fedc5 = t280;
    *(uint8_t*)0x7fff001fedc4 = t281;
    *(uint8_t*)0x7fff001fedc3 = t282;
    *(uint8_t*)0x7fff001fedc2 = t283;
    *(uint8_t*)0x7fff001fedc1 = t284;
    *(uint64_t*)0x7fff001fedc0 = v3887;

    // 0x141184145: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t285;
    *(uint8_t*)0x7fff001fed9e = t286;
    *(uint8_t*)0x7fff001fed9d = t287;
    *(uint8_t*)0x7fff001fed9c = t288;
    *(uint8_t*)0x7fff001fed9b = t289;
    *(uint8_t*)0x7fff001fed9a = t290;
    *(uint8_t*)0x7fff001fed99 = t291;
    *(uint64_t*)0x7fff001fed98 = v3900;

    // 0x141184154: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t292;
    *(uint8_t*)0x7fff001fed96 = t293;
    *(uint8_t*)0x7fff001fed95 = t294;
    *(uint8_t*)0x7fff001fed94 = t295;
    *(uint8_t*)0x7fff001fed93 = t296;
    *(uint8_t*)0x7fff001fed92 = t297;
    *(uint8_t*)0x7fff001fed91 = t298;
    *(uint64_t*)0x7fff001fed90 = v3913;

    // 0x141184160: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3926;

    // 0x141184190: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v3542;

    // 0x1411841a8: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1411841b2: cmp rbx, rax
    *(bytes<0>*)<sym> = t299;

    // 0x1411841b9: and r12d, edx
    *(bytes<0>*)<sym> = t300;

    // 0x14118423c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t301;
    *(uint8_t*)0x7fff001fedde = t302;
    *(uint8_t*)0x7fff001feddd = t303;
    *(uint8_t*)0x7fff001feddc = t304;
    *(uint8_t*)0x7fff001feddb = t305;
    *(uint8_t*)0x7fff001fedda = t306;
    *(uint8_t*)0x7fff001fedd9 = t307;
    *(uint64_t*)0x7fff001fedd8 = v4171;

    // 0x14118424a: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t308;
    *(uint8_t*)0x7fff001fedd6 = t309;
    *(uint8_t*)0x7fff001fedd5 = t310;
    *(uint8_t*)0x7fff001fedd4 = t311;
    *(uint8_t*)0x7fff001fedd3 = t312;
    *(uint8_t*)0x7fff001fedd2 = t313;
    *(uint8_t*)0x7fff001fedd1 = t314;
    *(uint64_t*)0x7fff001fedd0 = v4062;

    // 0x141184283: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t315;
    *(uint8_t*)0x7fff001fede6 = t316;
    *(uint8_t*)0x7fff001fede5 = t317;
    *(uint8_t*)0x7fff001fede4 = t318;
    *(uint8_t*)0x7fff001fede3 = t319;
    *(uint8_t*)0x7fff001fede2 = t320;
    *(uint8_t*)0x7fff001fede1 = t321;
    *(uint64_t*)0x7fff001fede0 = v4262;

    // 0x1411842c6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t322;
    *(uint8_t*)0x7fff001fedee = t323;
    *(uint8_t*)0x7fff001feded = t324;
    *(uint8_t*)0x7fff001fedec = t325;
    *(uint8_t*)0x7fff001fedeb = t326;
    *(uint8_t*)0x7fff001fedea = t327;
    *(uint8_t*)0x7fff001fede9 = t328;
    *(uint64_t*)0x7fff001fede8 = v4342;

    // 0x141184300: and eax, ecx
    *(bytes<0>*)<sym> = t329;

    // 0x141184308: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4425;

    // 0x1411843e6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4677;

    // 0x141184433: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xee15b647c0b75aeb;

    // 0x141184492: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t330;
    *(uint8_t*)0x7fff001fee1e = t331;
    *(uint8_t*)0x7fff001fee1d = t332;
    *(uint8_t*)0x7fff001fee1c = t333;
    *(uint8_t*)0x7fff001fee1b = t334;
    *(uint8_t*)0x7fff001fee1a = t335;
    *(uint8_t*)0x7fff001fee19 = t336;
    *(uint64_t*)0x7fff001fee18 = v4900;

    // 0x14118454b: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t337;
    *(uint8_t*)0x7fff001fee46 = t338;
    *(uint8_t*)0x7fff001fee45 = t339;
    *(uint8_t*)0x7fff001fee44 = t340;
    *(uint8_t*)0x7fff001fee43 = t341;
    *(uint8_t*)0x7fff001fee42 = t342;
    *(uint8_t*)0x7fff001fee41 = t343;
    *(uint64_t*)0x7fff001fee40 = v4957;

    // 0x14118454f: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
    *(uint64_t*)0x7fff001fee48 = v5017;

    // 0x141184554: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v5114;

    // 0x141184596: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5239;

    // 0x1411845b5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v5264;

    // 0x141184620: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v5387;

    // 0x14118464b: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v5422;

    // 0x1411846cc: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v5570;

    // 0x141184737: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x7a;
    *(uint8_t*)0x7fff001fefde = 0x22;
    *(uint8_t*)0x7fff001fefdd = 0x5e;
    *(uint8_t*)0x7fff001fefdc = 0xf0;
    *(uint8_t*)0x7fff001fefdb = 0xba;
    *(uint8_t*)0x7fff001fefda = 0x74;
    *(uint8_t*)0x7fff001fefd9 = 0x6b;
    *(uint64_t*)0x7fff001fefd8 = v5686;

    // 0x141184771: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t379;
    *(uint8_t*)0x7fff001fefe6 = t380;
    *(uint8_t*)0x7fff001fefe5 = t381;
    *(uint8_t*)0x7fff001fefe4 = t382;
    *(uint8_t*)0x7fff001fefe3 = t383;
    *(uint8_t*)0x7fff001fefe2 = t384;
    *(uint8_t*)0x7fff001fefe1 = t385;
    *(uint64_t*)0x7fff001fefe0 = v5749;

    // 0x1403a4cb2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4cb7;

    // 0x1403a4cbf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4cc3;

    // 0x458b65c3046ef97e: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0xce;
```
