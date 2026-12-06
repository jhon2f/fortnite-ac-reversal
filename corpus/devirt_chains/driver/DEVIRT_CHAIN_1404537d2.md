# Devirtualized pseudocode — chain driver_1404537d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404537d2` |
| seed | `0xa52e3e0cd9a1f7fd` |
| insns_emulated | `4000` |
| expected_insns | `725` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x191a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 690 |
| raw mem_writes | 7444 |
| stmts after lifting | 8134 |
| constant-only writes before fold | 7465 |
| constant-only writes after fold  | 7465 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 6921 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x191c
```

## CSE common sub-expressions

```
    t1 = (v2868 - v2866)
    t2 = (v2878 + v2866)
    t3 = (v2932 - v2878)
    t4 = (v3011 - v2878)
    t5 = (v3035 + v3027)
    t6 = (v3678 ^ v3676)
    t7 = (v3680 * v3676)
    t8 = (v3691 >> 0x3c)
    t9 = (v3700 >> 0x20)
   t10 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t11 = (v3709 ^ v3687)
   t12 = (v3738 * v3676)
   t13 = (v3751 ^ v3749)
   t14 = (v3753 * v3749)
   t15 = (v3764 >> 0x3c)
   t16 = (v3773 >> 0x20)
   t17 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t18 = (v3782 ^ v3760)
   t19 = (v3789 * v3749)
   t20 = (v3745 ^ v3796)
   t21 = (v3809 ^ v3807)
   t22 = (v3811 * v3807)
   t23 = (v3822 >> 0x3c)
   t24 = (v3831 >> 0x20)
   t25 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t26 = (v3847 ^ v3800)
   t27 = (v3840 ^ v3818)
   t28 = (v3856 * v3807)
   t29 = (v3863 ^ v3796)
   t30 = (v3874 ^ v3867)
   t31 = (v3876 | v3849)
   t32 = (v3892 ^ v3890)
   t33 = (v3894 * v3890)
   t34 = (v3905 >> 0x3c)
   t35 = (v3914 >> 0x20)
   t36 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t37 = (v3923 ^ v3901)
   t38 = (v3930 * v3890)
   t39 = (v3937 ^ v3796)
   t40 = (v3948 ^ v3941)
   t41 = (v3989 * v3368)
   t42 = (v3435 + v4014)
   t43 = (v3950 | v3883)
   t44 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t45 = (v3383 ^ v4138)
   t46 = (v4140 * v4138)
   t47 = (v4151 >> 0x3c)
   t48 = (v4160 >> 0x20)
   t49 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t50 = zext<?>(v4178)
   t51 = (v4169 ^ v4147)
   t52 = (v4197 * v4138)
   t53 = (v4204 ^ v3796)
   t54 = (v4234 - v4226)
   t55 = (v4244 + v4236)
   t56 = (v4246 * v4179)
   t57 = (v4254 + v4226)
   t58 = (v4381 - v4258)
   t59 = (v4750 - v4258)
   t60 = (v4810 + v4760)
   t61 = (v5018 - v5010)
   t62 = (v5204 * v3411)
   t63 = (v5252 - v4258)
   t64 = (v5286 + v5278)
   t65 = (v5010 + v3355)
   t66 = (v5312 + v5304)
   t67 = (v5347 * v5354)
   t68 = (v5402 + v5394)
   t69 = (v5404 * v5412)
   t70 = (v4743 - v5418)
   t71 = (v5434 + v5426)
   t72 = concat(extract<63:8>(v5436), 0xed)
   t73 = concat(extract<63:8>(v5436), 0x12)
   t74 = (v5497 * v5479)
   t75 = (v5503 + v5499)
   t76 = (v5553 + v5545)
   t77 = (v5595 * v5362)
   t78 = (v5601 | v5461)
   t79 = (v5610 * v5603)
   t80 = (v5368 + v5612)
   t81 = (v5587 - v5612)
   t82 = -(v5612)
   t83 = (v5634 + v5597)
   t84 = (v5719 | v5578)
   t85 = (v5744 * v5737)
   t86 = (v5750 + v5746)
   t87 = (v5752 * v3370)
   t88 = (v5728 * v5779)
   t89 = (v5789 * v5785)
   t90 = (v5791 + v5781)
   t91 = (v5785 * v5775)
   t92 = (v5809 + v5805)
   t93 = (v5866 * v5873)
   t94 = (v5875 * v5879)
   t95 = (v5887 + v5883)
   t96 = (v5920 + v5912)
   t97 = (v5997 * v5737)
   t98 = (v6003 + v5999)
   t99 = (v6005 * v2807)
  t100 = (v6028 * v5873)
  t101 = (v5881 * v6036)
  t102 = (v6038 + v6032)
  t103 = (v6030 * v6036)
  t104 = (v6050 + v5883)
  t105 = (v5245 - v5418)
  t106 = (v6121 + v6113)
  t107 = (v5418 + v3355)
  t108 = (v6147 + v6139)
  t109 = (v6182 * v5479)
  t110 = (v6202 + v6194)
  t111 = (v6190 + v3385)
  t112 = (v6256 + v6248)
  t113 = (v6258 + v5326)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2403)
  t178 = extract<55:48>(v2403)
  t179 = extract<47:40>(v2403)
  t180 = extract<39:32>(v2403)
  t181 = extract<31:24>(v2403)
  t182 = extract<23:16>(v2403)
  t183 = extract<15:8>(v2403)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2807)
  t199 = extract<55:48>(v2807)
  t200 = extract<47:40>(v2807)
  t201 = extract<39:32>(v2807)
  t202 = extract<31:24>(v2807)
  t203 = extract<23:16>(v2807)
  t204 = extract<15:8>(v2807)
  t205 = extract<63:56>(v3370)
  t206 = extract<55:48>(v3370)
  t207 = extract<47:40>(v3370)
  t208 = extract<39:32>(v3370)
  t209 = extract<31:24>(v3370)
  t210 = extract<23:16>(v3370)
  t211 = extract<15:8>(v3370)
  t212 = extract<63:56>(v3398)
  t213 = extract<55:48>(v3398)
  t214 = extract<47:40>(v3398)
  t215 = extract<39:32>(v3398)
  t216 = extract<31:24>(v3398)
  t217 = extract<23:16>(v3398)
  t218 = extract<15:8>(v3398)
  t219 = extract<63:56>(v3411)
  t220 = extract<55:48>(v3411)
  t221 = extract<47:40>(v3411)
  t222 = extract<39:32>(v3411)
  t223 = extract<31:24>(v3411)
  t224 = extract<23:16>(v3411)
  t225 = extract<15:8>(v3411)
  t226 = extract<63:56>(v3368)
  t227 = extract<55:48>(v3368)
  t228 = extract<47:40>(v3368)
  t229 = extract<39:32>(v3368)
  t230 = extract<31:24>(v3368)
  t231 = extract<23:16>(v3368)
  t232 = extract<15:8>(v3368)
  t233 = extract<63:56>(v4014)
  t234 = extract<55:48>(v4014)
  t235 = extract<47:40>(v4014)
  t236 = extract<39:32>(v4014)
  t237 = extract<31:24>(v4014)
  t238 = extract<23:16>(v4014)
  t239 = extract<15:8>(v4014)
  t240 = extract<63:56>(v4033)
  t241 = extract<55:48>(v4033)
  t242 = extract<47:40>(v4033)
  t243 = extract<39:32>(v4033)
  t244 = extract<31:24>(v4033)
  t245 = extract<23:16>(v4033)
  t246 = extract<15:8>(v4033)
  t247 = (extract<31:0>(v4176) & 0x1)
  t248 = extract<63:56>(v4179)
  t249 = extract<55:48>(v4179)
  t250 = extract<47:40>(v4179)
  t251 = extract<39:32>(v4179)
  t252 = extract<31:24>(v4178)
  t253 = extract<23:16>(v4178)
  t254 = extract<15:8>(v4178)
  t255 = extract<63:56>(v4208)
  t256 = extract<55:48>(v4208)
  t257 = extract<47:40>(v4208)
  t258 = extract<39:32>(v4208)
  t259 = extract<31:24>(v4208)
  t260 = extract<23:16>(v4208)
  t261 = extract<15:8>(v4208)
  t262 = extract<63:56>(v5215)
  t263 = extract<55:48>(v5215)
  t264 = extract<47:40>(v5215)
  t265 = extract<39:32>(v5215)
  t266 = extract<31:24>(v5215)
  t267 = extract<23:16>(v5215)
  t268 = extract<15:8>(v5215)
  t269 = extract<63:56>(v5326)
  t270 = extract<55:48>(v5326)
  t271 = extract<47:40>(v5326)
  t272 = extract<39:32>(v5326)
  t273 = extract<31:24>(v5326)
  t274 = extract<23:16>(v5326)
  t275 = extract<15:8>(v5326)
  t276 = extract<63:56>(v5479)
  t277 = extract<55:48>(v5479)
  t278 = extract<47:40>(v5479)
  t279 = extract<39:32>(v5479)
  t280 = extract<63:56>(v5686)
  t281 = extract<55:48>(v5686)
  t282 = extract<47:40>(v5686)
  t283 = extract<39:32>(v5686)
  t284 = extract<31:24>(v5686)
  t285 = extract<23:16>(v5686)
  t286 = extract<15:8>(v5686)
  t287 = extract<63:56>(v5676)
  t288 = extract<55:48>(v5676)
  t289 = extract<47:40>(v5676)
  t290 = extract<39:32>(v5676)
  t291 = extract<31:24>(v5676)
  t292 = extract<23:16>(v5676)
  t293 = extract<15:8>(v5676)
  t294 = extract<63:56>(v5760)
  t295 = extract<55:48>(v5760)
  t296 = extract<47:40>(v5760)
  t297 = extract<39:32>(v5760)
  t298 = extract<31:24>(v5760)
  t299 = extract<23:16>(v5760)
  t300 = extract<15:8>(v5760)
  t301 = extract<63:56>(v5825)
  t302 = extract<55:48>(v5825)
  t303 = extract<47:40>(v5825)
  t304 = extract<39:32>(v5825)
  t305 = extract<31:24>(v5825)
  t306 = extract<23:16>(v5825)
  t307 = extract<15:8>(v5825)
  t308 = extract<63:56>(v5982)
  t309 = extract<55:48>(v5982)
  t310 = extract<47:40>(v5982)
  t311 = extract<39:32>(v5982)
  t312 = extract<31:24>(v5982)
  t313 = extract<23:16>(v5982)
  t314 = extract<15:8>(v5982)
  t315 = extract<63:56>(v6013)
  t316 = extract<55:48>(v6013)
  t317 = extract<47:40>(v6013)
  t318 = extract<39:32>(v6013)
  t319 = extract<31:24>(v6013)
  t320 = extract<23:16>(v6013)
  t321 = extract<15:8>(v6013)
  t322 = extract<63:56>(v6084)
  t323 = extract<55:48>(v6084)
  t324 = extract<47:40>(v6084)
  t325 = extract<39:32>(v6084)
  t326 = extract<31:24>(v6084)
  t327 = extract<23:16>(v6084)
  t328 = extract<15:8>(v6084)
  t329 = extract<63:56>(v6161)
  t330 = extract<55:48>(v6161)
  t331 = extract<47:40>(v6161)
  t332 = extract<39:32>(v6161)
  t333 = extract<31:24>(v6161)
  t334 = extract<23:16>(v6161)
  t335 = extract<15:8>(v6161)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425c9100: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417ebd94: mov rbp, rsp
    rbp = v2770;

    // 0x1417ebd9e: mov r13, r12
    r13 = v2673;

    // 0x1417ebdad: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1417ebdbc: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1417ebdf3: mov rcx, rdx
    rcx = v2807;

    // 0x1417ebdf6: sub rcx, rax
    rcx = t1;

    // 0x1417ebdf9: imul rcx, rsi
    rcx = v2870;

    // 0x1417ebdfd: lea r10, [rcx + rax]
    r10 = t2;

    // 0x1417ebe01: mov rdx, rax
    rdx = v2866;

    // 0x1417ebe2b: mov rsi, rdi
    rsi = v2794;

    // 0x1417ebe31: mov r9, rdx
    r9 = v2884;

    // 0x1417ebe34: sub rsi, rcx
    rsi = t3;

    // 0x1417ebe3b: add r10, rsi
    r10 = v2882;

    // 0x1417ebe4d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1417ebe6f: sub r9, rcx
    r9 = t4;

    // 0x1417ebe72: sub r9, rsi
    r9 = v3019;

    // 0x1417ebe7f: add r11, r9
    r11 = t5;

    // 0x1417ebe82: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417ebe94: mov rbx, rax
    rbx = v3045;

    // 0x1417ebe97: xor rbx, r9
    rbx = v3047;

    // 0x1417ebe9e: mov rcx, rbx
    rcx = v3058;

    // 0x1417ebea5: mov rsi, rbx
    rsi = v3058;

    // 0x1417ebeb9: mov r15, rax
    r15 = v3045;

    // 0x1417ebebc: xor r15, r14
    r15 = v3087;

    // 0x1417ebec3: mov rcx, r15
    rcx = v3098;

    // 0x1417ebeca: mov r12, r15
    r12 = v3098;

    // 0x1417ebefc: mov r14, rax
    r14 = v3045;

    // 0x1417ebeff: xor r14, rbx
    r14 = v3165;

    // 0x1417ebf06: mov rcx, r14
    rcx = v3176;

    // 0x1417ebf0d: mov r15, r14
    r15 = v3176;

    // 0x1417ebf44: mov r14, rax
    r14 = v3045;

    // 0x1417ebf4b: xor r14, r9
    r14 = v3252;

    // 0x1417ebf52: mov rcx, r14
    rcx = v3274;

    // 0x1417ebf59: mov r15, r14
    r15 = v3274;

    // 0x1417ebf60: shr r15, cl
    r15 = v3289;

    // 0x1417ebf88: mov rdx, r13
    rdx = v2792;

    // 0x1417ebf8b: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1417ebf93: mov r13, qword ptr [r13 + 8]
    r13 = v2048;

    // 0x1417ebf97: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1417ebfa2: mov r9, qword ptr [rdx + 0x88]
    r9 = v2058;

    // 0x1417ebfa9: mov rbx, qword ptr [rdx + 0xc0]
    rbx = v2390;

    // 0x1417ebfb7: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1417ebfc5: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1417ebfd7: mov r12, qword ptr [rdx + 0xf8]
    r12 = v2053;

    // 0x1417ebfff: imul r10, qword ptr [rbp - 0x18]
    r10 = v3458;

    // 0x1417ec046: add rdx, r11
    rdx = v3524;

    // 0x1417ec04d: sub rcx, r11
    rcx = v3532;

    // 0x1417ec071: sub rcx, r14
    rcx = v3601;

    // 0x1417ec074: mov rdi, r14
    rdi = v3437;

    // 0x1417ec08e: mov r11, rax
    r11 = v3045;

    // 0x1417ec091: xor r11, r10
    r11 = v3629;

    // 0x1417ec098: mov rcx, r11
    rcx = v3640;

    // 0x1417ec09f: mov rax, r11
    rax = v3640;

    // 0x1417ec0b6: mov r14, r9
    r14 = v3383;

    // 0x1417ec0b9: xor r14, rbx
    r14 = t6;

    // 0x1417ec0bc: imul r14, rbx
    r14 = t7;

    // 0x1417ec0c0: mov rcx, r14
    rcx = v3687;

    // 0x1417ec0c3: shr rcx, 0x3c
    rcx = t8;

    // 0x1417ec0c7: mov r11, r14
    r11 = v3687;

    // 0x1417ec0ca: shr r11, 0x20
    r11 = t9;

    // 0x1417ec0ce: shr r11, cl
    r11 = t10;

    // 0x1417ec0dc: xor r11, r14
    r11 = t11;

    // 0x1417ec0df: imul r11, rbx
    r11 = t12;

    // 0x1417ec0ed: mov rbx, r9
    rbx = v3383;

    // 0x1417ec0f0: xor rbx, rsi
    rbx = t13;

    // 0x1417ec0f3: imul rbx, rsi
    rbx = t14;

    // 0x1417ec0f7: mov rcx, rbx
    rcx = v3760;

    // 0x1417ec0fa: shr rcx, 0x3c
    rcx = t15;

    // 0x1417ec0fe: mov r10, rbx
    r10 = v3760;

    // 0x1417ec101: shr r10, 0x20
    r10 = t16;

    // 0x1417ec105: shr r10, cl
    r10 = t17;

    // 0x1417ec108: xor r10, rbx
    r10 = t18;

    // 0x1417ec10b: imul r10, rsi
    r10 = t19;

    // 0x1417ec10f: xor r11, r10
    r11 = t20;

    // 0x1417ec11c: mov rbx, r9
    rbx = v3383;

    // 0x1417ec11f: xor rbx, rsi
    rbx = t21;

    // 0x1417ec122: imul rbx, rsi
    rbx = t22;

    // 0x1417ec126: mov rcx, rbx
    rcx = v3818;

    // 0x1417ec129: shr rcx, 0x3c
    rcx = t23;

    // 0x1417ec12d: mov r14, rbx
    r14 = v3818;

    // 0x1417ec130: shr r14, 0x20
    r14 = t24;

    // 0x1417ec134: shr r14, cl
    r14 = t25;

    // 0x1417ec141: xor rcx, r11
    rcx = t26;

    // 0x1417ec144: xor r14, rbx
    r14 = t27;

    // 0x1417ec147: imul r14, rsi
    r14 = t28;

    // 0x1417ec14b: xor r14, r10
    r14 = t29;

    // 0x1417ec158: xor rsi, r14
    rsi = t30;

    // 0x1417ec15b: or rsi, rcx
    rsi = t31;

    // 0x1417ec168: mov rbx, r9
    rbx = v3383;

    // 0x1417ec16b: xor rbx, r11
    rbx = t32;

    // 0x1417ec16e: imul rbx, r11
    rbx = t33;

    // 0x1417ec172: mov rcx, rbx
    rcx = v3901;

    // 0x1417ec175: shr rcx, 0x3c
    rcx = t34;

    // 0x1417ec179: mov r14, rbx
    r14 = v3901;

    // 0x1417ec17c: shr r14, 0x20
    r14 = t35;

    // 0x1417ec180: shr r14, cl
    r14 = t36;

    // 0x1417ec183: xor r14, rbx
    r14 = t37;

    // 0x1417ec186: imul r14, r11
    r14 = t38;

    // 0x1417ec18a: xor r14, r10
    r14 = t39;

    // 0x1417ec197: xor rcx, r14
    rcx = t40;

    // 0x1417ec19a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3335;

    // 0x1417ec19e: mov r14, rdx
    r14 = v3957;

    // 0x1417ec1be: imul rbx, r13
    rbx = t41;

    // 0x1417ec1cc: mov r11, r14
    r11 = v3972;

    // 0x1417ec1da: add rbx, r11
    rbx = v3991;

    // 0x1417ec1e4: add r12, rbx
    r12 = t42;

    // 0x1417ec1ee: mov r11, qword ptr [rbp - 0x20]
    r11 = v2981;

    // 0x1417ec1f2: mov r13, qword ptr [rbp - 0x40]
    r13 = v3573;

    // 0x1417ec1fe: add r15, rdi
    r15 = v3617;

    // 0x1417ec215: mov r11, qword ptr [rbp - 0x18]
    r11 = v2853;

    // 0x1417ec22d: sub rbx, r12
    rbx = v4108;

    // 0x1417ec230: imul rbx, rax
    rbx = v4110;

    // 0x1417ec236: or rcx, rsi
    rcx = t43;

    // 0x1417ec239: sete al
    rax = t44;

    // 0x1417ec246: xor r9, rsi
    r9 = t45;

    // 0x1417ec249: imul r9, rsi
    r9 = t46;

    // 0x1417ec24d: mov rcx, r9
    rcx = v4147;

    // 0x1417ec250: shr rcx, 0x3c
    rcx = t47;

    // 0x1417ec254: mov rdx, r9
    rdx = v4147;

    // 0x1417ec257: shr rdx, 0x20
    rdx = t48;

    // 0x1417ec25b: shr rdx, cl
    rdx = t49;

    // 0x1417ec25e: mov rcx, rax
    rcx = v4136;

    // 0x1417ec261: and ecx, r11d
    rcx = t50;

    // 0x1417ec26b: xor rdx, r9
    rdx = t51;

    // 0x1417ec26e: imul rdx, rsi
    rdx = t52;

    // 0x1417ec272: xor rdx, r10
    rdx = t53;

    // 0x1417ec27c: add rbx, r12
    rbx = v4118;

    // 0x1417ec27f: mov rax, rdx
    rax = v4208;

    // 0x1417ec282: sub rax, rbx
    rax = t54;

    // 0x1417ec28f: add r12, rax
    r12 = t55;

    // 0x1417ec292: imul r12, rcx
    r12 = t56;

    // 0x1417ec296: add r12, rbx
    r12 = t57;

    // 0x1417ec2a3: mov r9, rdi
    r9 = v3617;

    // 0x1417ec2a6: xor r9, rsi
    r9 = v4266;

    // 0x1417ec2ad: mov rcx, r9
    rcx = v4277;

    // 0x1417ec2b4: mov rdx, r9
    rdx = v4277;

    // 0x1417ec2c8: mov rax, rdi
    rax = v3617;

    // 0x1417ec2cb: mov r11, rdi
    r11 = v3617;

    // 0x1417ec2ce: xor rax, r10
    rax = v4306;

    // 0x1417ec2d5: mov rcx, rax
    rcx = v4319;

    // 0x1417ec2dc: mov rbx, rax
    rbx = v4319;

    // 0x1417ec2f7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2917;

    // 0x1417ec308: sub r14, r12
    r14 = t58;

    // 0x1417ec33c: mov r9, r11
    r9 = v4310;

    // 0x1417ec33f: xor r9, rax
    r9 = v4444;

    // 0x1417ec346: mov rcx, r9
    rcx = v4455;

    // 0x1417ec34d: mov r10, r9
    r10 = v4455;

    // 0x1417ec391: mov rsi, r11
    rsi = v4310;

    // 0x1417ec394: xor rsi, rax
    rsi = v4540;

    // 0x1417ec39b: mov rcx, rsi
    rcx = v4562;

    // 0x1417ec3a2: mov r9, rsi
    r9 = v4562;

    // 0x1417ec3ac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3544;

    // 0x1417ec3de: mov rdi, rsi
    rdi = v4666;

    // 0x1417ec3eb: mov rsi, r11
    rsi = v4310;

    // 0x1417ec3ee: xor rsi, rax
    rsi = v4670;

    // 0x1417ec3f5: mov rcx, rsi
    rcx = v4681;

    // 0x1417ec3fc: mov r15, rsi
    r15 = v4681;

    // 0x1417ec40b: mov rbx, rdi
    rbx = v4712;

    // 0x1417ec41c: mov rdx, r15
    rdx = v4743;

    // 0x1417ec41f: sub rdx, r12
    rdx = t59;

    // 0x1417ec422: sub rdx, r14
    rdx = v4752;

    // 0x1417ec42f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3045;

    // 0x1417ec433: mov r9, rdi
    r9 = v4770;

    // 0x1417ec436: xor r9, rsi
    r9 = v4768;

    // 0x1417ec43d: mov rcx, r9
    rcx = v4781;

    // 0x1417ec444: mov rax, r9
    rax = v4781;

    // 0x1417ec458: add r13, rdx
    r13 = t60;

    // 0x1417ec46c: mov rsi, rdi
    rsi = v4770;

    // 0x1417ec46f: mov r11, rdi
    r11 = v4770;

    // 0x1417ec472: xor rsi, rdx
    rsi = v4831;

    // 0x1417ec479: mov rcx, rsi
    rcx = v4844;

    // 0x1417ec480: mov r9, rsi
    r9 = v4844;

    // 0x1417ec4ab: mov r9, rdi
    r9 = v4770;

    // 0x1417ec4ae: xor r9, rsi
    r9 = v4900;

    // 0x1417ec4b5: mov rcx, r9
    rcx = v4911;

    // 0x1417ec4bc: mov r10, r9
    r10 = v4911;

    // 0x1417ec4e9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2981;

    // 0x1417ec4fc: add r8, r12
    r8 = v4258;

    // 0x1417ec509: sub rdi, r8
    rdi = t61;

    // 0x1417ec520: mov r10, r11
    r10 = v4835;

    // 0x1417ec523: xor r10, rsi
    r10 = v5041;

    // 0x1417ec52a: mov rcx, r10
    rcx = v5052;

    // 0x1417ec531: mov r9, r10
    r9 = v5052;

    // 0x1417ec56b: mov rcx, r11
    rcx = v4835;

    // 0x1417ec57c: mov rdx, rcx
    rdx = v5131;

    // 0x1417ec57f: mov rsi, rcx
    rsi = v5131;

    // 0x1417ec582: xor rdx, r11
    rdx = v5137;

    // 0x1417ec589: mov rcx, rdx
    rcx = v5150;

    // 0x1417ec590: mov r13, rdx
    r13 = v5150;

    // 0x1417ec59e: add r10, rsi
    r10 = v5141;

    // 0x1417ec5b2: imul rcx, qword ptr [rbp - 0x58]
    rcx = t62;

    // 0x1417ec5b7: add rcx, rsi
    rcx = v5211;

    // 0x1417ec5c8: mov rax, r13
    rax = v5245;

    // 0x1417ec5cb: sub rax, r12
    rax = t63;

    // 0x1417ec5ce: sub rax, r14
    rax = v5254;

    // 0x1417ec5d1: sub rax, qword ptr [rbp - 0x10]
    rax = v5262;

    // 0x1417ec5d5: sub rax, rdi
    rax = v5270;

    // 0x1417ec5e2: add r12, rax
    r12 = t64;

    // 0x1417ec5e5: add r8, qword ptr [rbp - 0x60]
    r8 = t65;

    // 0x1417ec5e9: add r8, rdi
    r8 = v5296;

    // 0x1417ec5f6: add rax, r8
    rax = t66;

    // 0x1417ec5fd: add rax, r12
    rax = v5314;

    // 0x1417ec611: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3368;

    // 0x1417ec618: imul rax, rdi
    rax = t67;

    // 0x1417ec61c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3972;

    // 0x1417ec62e: add rsi, rax
    rsi = v5356;

    // 0x1417ec63f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3335;

    // 0x1417ec647: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4208;

    // 0x1417ec64e: sub rcx, rax
    rcx = v5392;

    // 0x1417ec65b: add r8, rcx
    r8 = t68;

    // 0x1417ec65e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4179;

    // 0x1417ec665: imul r8, rcx
    r8 = t69;

    // 0x1417ec669: add r8, rax
    r8 = v5414;

    // 0x1417ec66c: sub r15, r8
    r15 = t70;

    // 0x1417ec679: add rax, r15
    rax = t71;

    // 0x1417ec67c: mov r11, rax
    r11 = v5436;

    // 0x1417ec67f: mov al, byte ptr [rbp - 1]
    rax = t72;

    // 0x1417ec682: not al
    rax = t73;

    // 0x1417ec684: or al, byte ptr [rbp - 0x48]
    rax = t73;

    // 0x1417ec687: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4391;

    // 0x1417ec68e: mov r14, qword ptr [rbp - 0x90]
    r14 = v4090;

    // 0x1417ec695: or r14, r10
    r14 = v5459;

    // 0x1417ec6a0: mov rax, rcx
    rax = v5412;

    // 0x1417ec6a3: or r15, rcx
    r15 = v5412;

    // 0x1417ec6b4: imul r12, r15
    r12 = t74;

    // 0x1417ec6c2: add r15, r12
    r15 = t75;

    // 0x1417ec6cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4712;

    // 0x1417ec6d9: sub r12, r15
    r12 = v5499;

    // 0x1417ec6e6: add r10, r12
    r10 = t76;

    // 0x1417ec6f1: or rcx, rax
    rcx = v5477;

    // 0x1417ec6f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4014;

    // 0x1417ec6fb: add r10, qword ptr [rbp - 0x98]
    r10 = v5585;

    // 0x1417ec702: mov r15, rdi
    r15 = v5354;

    // 0x1417ec705: imul r15, rdx
    r15 = t77;

    // 0x1417ec709: mov rdx, rcx
    rdx = v5578;

    // 0x1417ec70c: or rdx, r14
    rdx = t78;

    // 0x1417ec70f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4033;

    // 0x1417ec716: imul rax, rdx
    rax = t79;

    // 0x1417ec71a: add rsi, rax
    rsi = t80;

    // 0x1417ec71d: sub r10, rax
    r10 = t81;

    // 0x1417ec720: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3999;

    // 0x1417ec727: sub rdi, rax
    rdi = t82;

    // 0x1417ec72a: add rdi, r15
    rdi = t83;

    // 0x1417ec72d: mov r11, qword ptr [rbp - 0x70]
    r11 = v4995;

    // 0x1417ec735: add rsi, r10
    rsi = v5616;

    // 0x1417ec738: sub rdi, r10
    rdi = v5642;

    // 0x1417ec73f: add rdi, rsi
    rdi = v5656;

    // 0x1417ec742: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3353;

    // 0x1417ec749: mov rax, qword ptr [rbp - 0x10]
    rax = v5326;

    // 0x1417ec754: mov rax, r14
    rax = v5461;

    // 0x1417ec757: or rax, r11
    rax = v5710;

    // 0x1417ec75a: or rax, r9
    rax = v5712;

    // 0x1417ec75d: mov r14, r9
    r14 = v5386;

    // 0x1417ec760: or rax, rcx
    rax = t84;

    // 0x1417ec763: mov r15, rax
    r15 = v5728;

    // 0x1417ec766: or r15, rbx
    r15 = v5735;

    // 0x1417ec773: imul rcx, r15
    rcx = t85;

    // 0x1417ec781: add r10, rcx
    r10 = t86;

    // 0x1417ec784: imul r10, qword ptr [rbp - 0xe0]
    r10 = t87;

    // 0x1417ec79e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2794;

    // 0x1417ec7a9: imul rax, rdi
    rax = t88;

    // 0x1417ec7b7: imul rcx, rax
    rcx = t89;

    // 0x1417ec7bb: add rcx, r10
    rcx = t90;

    // 0x1417ec7cc: imul rax, r9
    rax = t91;

    // 0x1417ec7d0: add rax, r10
    rax = t92;

    // 0x1417ec7d7: add rax, rcx
    rax = v5795;

    // 0x1417ec7de: mov rax, qword ptr [rbp - 0x68]
    rax = v5183;

    // 0x1417ec7e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4653;

    // 0x1417ec7f4: or rdx, r14
    rdx = v5603;

    // 0x1417ec7f7: mov r10, qword ptr [rbp - 0x58]
    r10 = v3411;

    // 0x1417ec7fb: imul rdx, r10
    rdx = t93;

    // 0x1417ec809: mov r14, rdx
    r14 = v5875;

    // 0x1417ec80c: imul rdx, rdi
    rdx = t94;

    // 0x1417ec810: mov rax, qword ptr [rbp - 0x18]
    rax = v5215;

    // 0x1417ec814: add rax, rdx
    rax = t95;

    // 0x1417ec81f: sub r12, qword ptr [rbp - 0x20]
    r12 = v5545;

    // 0x1417ec82d: add r9, r12
    r9 = t96;

    // 0x1417ec83d: or rax, rbx
    rax = v5943;

    // 0x1417ec844: or rax, rcx
    rax = v5952;

    // 0x1417ec851: imul rcx, rax
    rcx = v5966;

    // 0x1417ec862: imul rax, qword ptr [rbp - 0xf0]
    rax = v3398;

    // 0x1417ec87b: imul rax, r15
    rax = t97;

    // 0x1417ec889: add rcx, rax
    rcx = t98;

    // 0x1417ec88c: imul rcx, qword ptr [rbp - 0x100]
    rcx = t99;

    // 0x1417ec89f: mov rcx, r10
    rcx = v5873;

    // 0x1417ec8a2: imul rax, r10
    rax = t100;

    // 0x1417ec8b0: imul r14, rdi
    r14 = t101;

    // 0x1417ec8b4: add r14, rax
    r14 = t102;

    // 0x1417ec8b7: imul rcx, rdi
    rcx = t103;

    // 0x1417ec8bb: add rcx, rdx
    rcx = t104;

    // 0x1417ec8be: mov rax, qword ptr [rbp - 0x18]
    rax = v5897;

    // 0x1417ec8c2: add r14, rax
    r14 = v6042;

    // 0x1417ec8c5: sub rcx, rax
    rcx = v6054;

    // 0x1417ec8cc: add rcx, r14
    rcx = v6064;

    // 0x1417ec8d6: sub r13, r8
    r13 = t105;

    // 0x1417ec8d9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5530;

    // 0x1417ec8dd: sub r13, rcx
    r13 = v6103;

    // 0x1417ec8ea: add rax, r13
    rax = t106;

    // 0x1417ec8ed: add r8, qword ptr [rbp - 0x60]
    r8 = t107;

    // 0x1417ec8f1: add r8, rcx
    r8 = v6131;

    // 0x1417ec8fe: add rcx, r8
    rcx = t108;

    // 0x1417ec905: add rcx, rax
    rcx = v6149;

    // 0x1417ec920: imul rcx, qword ptr [rbp - 0x38]
    rcx = t109;

    // 0x1417ec925: sub r12, r9
    r12 = v5912;

    // 0x1417ec932: add rax, r12
    rax = t110;

    // 0x1417ec939: add rcx, qword ptr [rbp - 0xe8]
    rcx = t111;

    // 0x1417ec940: add rcx, qword ptr [rbp - 0x48]
    rcx = v6216;

    // 0x1417ec944: add rcx, qword ptr [rbp - 0x20]
    rcx = v6224;

    // 0x1417ec948: add rcx, r9
    rcx = v6232;

    // 0x1417ec94b: add rcx, rax
    rcx = v6240;

    // 0x1417ec958: add rax, rcx
    rax = t112;

    // 0x1417ec95b: add rax, qword ptr [rbp - 0x10]
    rax = t113;

    // 0x1417ec95f: mov r12, rsi
    r12 = v5684;

    // 0x1417ec969: pop rbp
    rbp = v2057;

    // 0x1403a97e9: mov rsp, r12
    rsp = v6274;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5676;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5760;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5825;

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
    rax = v5844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5982;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6013;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6084;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a97f9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee77 = t121;
    *(uint8_t*)0x7fff001fee76 = t122;
    *(uint8_t*)0x7fff001fee75 = t123;
    *(uint8_t*)0x7fff001fee74 = t124;
    *(uint8_t*)0x7fff001fee73 = t125;
    *(uint8_t*)0x7fff001fee72 = t126;
    *(uint8_t*)0x7fff001fee71 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feecf = t135;
    *(uint8_t*)0x7fff001feece = t136;
    *(uint8_t*)0x7fff001feecd = t137;
    *(uint8_t*)0x7fff001feecc = t138;
    *(uint8_t*)0x7fff001feecb = t139;
    *(uint8_t*)0x7fff001feeca = t140;
    *(uint8_t*)0x7fff001feec9 = t141;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001fef2f = t149;
    *(uint8_t*)0x7fff001fef2e = t150;
    *(uint8_t*)0x7fff001fef2d = t151;
    *(uint8_t*)0x7fff001fef2c = t152;
    *(uint8_t*)0x7fff001fef2b = t153;
    *(uint8_t*)0x7fff001fef2a = t154;
    *(uint8_t*)0x7fff001fef29 = t155;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t156;
    *(uint8_t*)0x7fff001fef3e = t157;
    *(uint8_t*)0x7fff001fef3d = t158;
    *(uint8_t*)0x7fff001fef3c = t159;
    *(uint8_t*)0x7fff001fef3b = t160;
    *(uint8_t*)0x7fff001fef3a = t161;
    *(uint8_t*)0x7fff001fef39 = t162;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t163;
    *(uint8_t*)0x7fff001fef46 = t164;
    *(uint8_t*)0x7fff001fef45 = t165;
    *(uint8_t*)0x7fff001fef44 = t166;
    *(uint8_t*)0x7fff001fef43 = t167;
    *(uint8_t*)0x7fff001fef42 = t168;
    *(uint8_t*)0x7fff001fef41 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t184;
    *(uint8_t*)0x7fff001fef9e = t185;
    *(uint8_t*)0x7fff001fef9d = t186;
    *(uint8_t*)0x7fff001fef9c = t187;
    *(uint8_t*)0x7fff001fef9b = t188;
    *(uint8_t*)0x7fff001fef9a = t189;
    *(uint8_t*)0x7fff001fef99 = t190;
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
    *(uint8_t*)0x7fff001fefb7 = t191;
    *(uint8_t*)0x7fff001fefb6 = t192;
    *(uint8_t*)0x7fff001fefb5 = t193;
    *(uint8_t*)0x7fff001fefb4 = t194;
    *(uint8_t*)0x7fff001fefb3 = t195;
    *(uint8_t*)0x7fff001fefb2 = t196;
    *(uint8_t*)0x7fff001fefb1 = t197;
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

    // 0x1404537e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425c9111: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425c9122: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417ebd93: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417ebda6: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x1417ebdb5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t198;
    *(uint8_t*)0x7fff001fed36 = t199;
    *(uint8_t*)0x7fff001fed35 = t200;
    *(uint8_t*)0x7fff001fed34 = t201;
    *(uint8_t*)0x7fff001fed33 = t202;
    *(uint8_t*)0x7fff001fed32 = t203;
    *(uint8_t*)0x7fff001fed31 = t204;
    *(uint64_t*)0x7fff001fed30 = v2807;

    // 0x1417ebdce: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc55d8950d94376f;

    // 0x1417ebde1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc55d8950d943770;

    // 0x1417ebde8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x1417ebe0e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xf5d450bc30dfb55d;

    // 0x1417ebe11: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1417ebe21: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xf5d450bc30dfb55e;

    // 0x1417ebe27: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2917;

    // 0x1417ebe4a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xbb2d3b5fc331a056;

    // 0x1417ebe58: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x1417ebf47: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3045;

    // 0x1417ebf77: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x33297b1d5bd480f1;

    // 0x1417ebf84: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3335;

    // 0x1417ebf8f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x5f;
    *(uint8_t*)0x7fff001fedd6 = 0xd1;
    *(uint8_t*)0x7fff001fedd5 = 0x6;
    *(uint8_t*)0x7fff001fedd4 = 0x8d;
    *(uint8_t*)0x7fff001fedd3 = 0x7d;
    *(uint8_t*)0x7fff001fedd2 = 0x44;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v3355;

    // 0x1417ebf9b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t205;
    *(uint8_t*)0x7fff001fed56 = t206;
    *(uint8_t*)0x7fff001fed55 = t207;
    *(uint8_t*)0x7fff001fed54 = t208;
    *(uint8_t*)0x7fff001fed53 = t209;
    *(uint8_t*)0x7fff001fed52 = t210;
    *(uint8_t*)0x7fff001fed51 = t211;
    *(uint64_t*)0x7fff001fed50 = v3370;

    // 0x1417ebfb0: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3385;

    // 0x1417ebfbe: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t212;
    *(uint8_t*)0x7fff001fed46 = t213;
    *(uint8_t*)0x7fff001fed45 = t214;
    *(uint8_t*)0x7fff001fed44 = t215;
    *(uint8_t*)0x7fff001fed43 = t216;
    *(uint8_t*)0x7fff001fed42 = t217;
    *(uint8_t*)0x7fff001fed41 = t218;
    *(uint64_t*)0x7fff001fed40 = v3398;

    // 0x1417ebfcc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t219;
    *(uint8_t*)0x7fff001fedde = t220;
    *(uint8_t*)0x7fff001feddd = t221;
    *(uint8_t*)0x7fff001feddc = t222;
    *(uint8_t*)0x7fff001feddb = t223;
    *(uint8_t*)0x7fff001fedda = t224;
    *(uint8_t*)0x7fff001fedd9 = t225;
    *(uint64_t*)0x7fff001fedd8 = v3411;

    // 0x1417ebfd0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3353;

    // 0x1417ec049: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3544;

    // 0x1417ec05d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3573;

    // 0x1417ec0d8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3720;

    // 0x1417ec1a1: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t226;
    *(uint8_t*)0x7fff001fed7e = t227;
    *(uint8_t*)0x7fff001fed7d = t228;
    *(uint8_t*)0x7fff001fed7c = t229;
    *(uint8_t*)0x7fff001fed7b = t230;
    *(uint8_t*)0x7fff001fed7a = t231;
    *(uint8_t*)0x7fff001fed79 = t232;
    *(uint64_t*)0x7fff001fed78 = v3368;

    // 0x1417ec1ac: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3972;

    // 0x1417ec1d3: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3999;

    // 0x1417ec1dd: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t233;
    *(uint8_t*)0x7fff001fed76 = t234;
    *(uint8_t*)0x7fff001fed75 = t235;
    *(uint8_t*)0x7fff001fed74 = t236;
    *(uint8_t*)0x7fff001fed73 = t237;
    *(uint8_t*)0x7fff001fed72 = t238;
    *(uint8_t*)0x7fff001fed71 = t239;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x1417ec1e7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t240;
    *(uint8_t*)0x7fff001fed6e = t241;
    *(uint8_t*)0x7fff001fed6d = t242;
    *(uint8_t*)0x7fff001fed6c = t243;
    *(uint8_t*)0x7fff001fed6b = t244;
    *(uint8_t*)0x7fff001fed6a = t245;
    *(uint8_t*)0x7fff001fed69 = t246;
    *(uint64_t*)0x7fff001fed68 = v4033;

    // 0x1417ec21c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4090;

    // 0x1417ec261: and ecx, r11d
    *(bytes<0>*)<sym> = t247;

    // 0x1417ec264: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t248;
    *(uint8_t*)0x7fff001fed8e = t249;
    *(uint8_t*)0x7fff001fed8d = t250;
    *(uint8_t*)0x7fff001fed8c = t251;
    *(uint8_t*)0x7fff001fed8b = t252;
    *(uint8_t*)0x7fff001fed8a = t253;
    *(uint8_t*)0x7fff001fed89 = t254;
    *(uint64_t*)0x7fff001fed88 = v4179;

    // 0x1417ec275: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t255;
    *(uint8_t*)0x7fff001fedae = t256;
    *(uint8_t*)0x7fff001fedad = t257;
    *(uint8_t*)0x7fff001fedac = t258;
    *(uint8_t*)0x7fff001fedab = t259;
    *(uint8_t*)0x7fff001fedaa = t260;
    *(uint8_t*)0x7fff001feda9 = t261;
    *(uint64_t*)0x7fff001feda8 = v4208;

    // 0x1417ec30e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4391;

    // 0x1417ec32e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4431;

    // 0x1417ec373: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4518;

    // 0x1417ec38a: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4310;

    // 0x1417ec3b0: mov qword ptr [r13 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4064;

    // 0x1417ec3d0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2fac3d1621509a86;

    // 0x1417ec3d6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4653;

    // 0x1417ec40e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4712;

    // 0x1417ec4e1: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4967;

    // 0x1417ec4e5: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xed;

    // 0x1417ec4f4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4995;

    // 0x1417ec551: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8644b42bdcaeec02;

    // 0x1417ec5a1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5183;

    // 0x1417ec5ba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t262;
    *(uint8_t*)0x7fff001fee1e = t263;
    *(uint8_t*)0x7fff001fee1d = t264;
    *(uint8_t*)0x7fff001fee1c = t265;
    *(uint8_t*)0x7fff001fee1b = t266;
    *(uint8_t*)0x7fff001fee1a = t267;
    *(uint8_t*)0x7fff001fee19 = t268;
    *(uint64_t*)0x7fff001fee18 = v5215;

    // 0x1417ec600: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x1417ec6a6: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t276;
    *(uint8_t*)0x7fff001fedfe = t277;
    *(uint8_t*)0x7fff001fedfd = t278;
    *(uint8_t*)0x7fff001fedfc = t279;
    *(uint8_t*)0x7fff001fedfb = t252;
    *(uint8_t*)0x7fff001fedfa = t253;
    *(uint8_t*)0x7fff001fedf9 = t254;
    *(uint64_t*)0x7fff001fedf8 = v5479;

    // 0x1417ec6c9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5513;

    // 0x1417ec6d5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5530;

    // 0x1417ec6ed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5563;

    // 0x1417ec74d: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t280;
    *(uint8_t*)0x7fff001fee46 = t281;
    *(uint8_t*)0x7fff001fee45 = t282;
    *(uint8_t*)0x7fff001fee44 = t283;
    *(uint8_t*)0x7fff001fee43 = t284;
    *(uint8_t*)0x7fff001fee42 = t285;
    *(uint8_t*)0x7fff001fee41 = t286;
    *(uint64_t*)0x7fff001fee40 = v5686;

    // 0x1417ec750: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v5676;

    // 0x1417ec78c: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
    *(uint64_t*)0x7fff001fee70 = v5760;

    // 0x1417ec7da: mov qword ptr [rsi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t301;
    *(uint8_t*)0x7fff001fee8e = t302;
    *(uint8_t*)0x7fff001fee8d = t303;
    *(uint8_t*)0x7fff001fee8c = t304;
    *(uint8_t*)0x7fff001fee8b = t305;
    *(uint8_t*)0x7fff001fee8a = t306;
    *(uint8_t*)0x7fff001fee89 = t307;
    *(uint64_t*)0x7fff001fee88 = v5825;

    // 0x1417ec7e2: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5844;

    // 0x1417ec81b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5897;

    // 0x1417ec86a: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
    *(uint64_t*)0x7fff001fef60 = v5982;

    // 0x1417ec894: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v6013;

    // 0x1417ec8cf: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v6084;

    // 0x1417ec908: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t329;
    *(uint8_t*)0x7fff001fefde = t330;
    *(uint8_t*)0x7fff001fefdd = t331;
    *(uint8_t*)0x7fff001fefdc = t332;
    *(uint8_t*)0x7fff001fefdb = t333;
    *(uint8_t*)0x7fff001fefda = t334;
    *(uint8_t*)0x7fff001fefd9 = t335;
    *(uint64_t*)0x7fff001fefd8 = v6161;

    // 0x1403a97ec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1403a97f1;

    // 0x1403a97f9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1403a97fd;

    // 0x191a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
