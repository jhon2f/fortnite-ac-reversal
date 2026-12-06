# Devirtualized pseudocode — chain driver_1403d0cf0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d0cf0` |
| seed | `0xdd8152b9a1915c63` |
| insns_emulated | `4000` |
| expected_insns | `1061` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x167a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 7010 |
| stmts after lifting | 7998 |
| constant-only writes before fold | 7186 |
| constant-only writes after fold  | 7186 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 6490 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x167c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3198)
    t2 = zext<?>(v3222)
    t3 = zext<?>(v3225)
    t4 = zext<?>(v3240)
    t5 = zext<?>(v3248)
    t6 = (v3274 >> 0x1a)
    t7 = zext<?>(v3283)
    t8 = zext<?>(v3286)
    t9 = zext<?>(v3301)
   t10 = (v3310 >> 0x19)
   t11 = concat(0x0, (((~(v3355) & ~(v3359)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3380)
   t13 = (v3399 << 0x1a)
   t14 = (v3249 | v3409)
   t15 = zext<?>(v3423)
   t16 = zext<?>(v3431)
   t17 = (v3450 >> 0x34)
   t18 = (v3136 >> 0x33)
   t19 = concat(0x0, (((~(v3520) & ~(v3524)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3528)
   t21 = concat(0x0, ((v3543 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3547)
   t23 = zext<?>(v3555)
   t24 = zext<?>(v3634)
   t25 = zext<?>(v3643)
   t26 = (v3652 << 0x34)
   t27 = (v3416 & v3667)
   t28 = (v3669 | v3660)
   t29 = zext<?>(v4026)
   t30 = zext<?>(v4055)
   t31 = zext<?>(v4063)
   t32 = zext<?>(v4082)
   t33 = concat(0x0, (((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4125)
   t35 = zext<?>(v4136)
   t36 = zext<?>(v4160)
   t37 = (v4152 << 0x1a)
   t38 = (v4064 | v4168)
   t39 = concat(0x0, (((~(v4218) & ~(v4222)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4226)
   t41 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4251)
   t43 = zext<?>(v4259)
   t44 = zext<?>(v4338)
   t45 = zext<?>(v4347)
   t46 = (v4175 & v4364)
   t47 = (v4356 << 0x34)
   t48 = (v4380 + v4373)
   t49 = (v6430 - v6423)
   t50 = (v6432 + v6440)
   t51 = (v6525 - v6423)
   t52 = (v6533 + v6440)
   t53 = (v6795 - v6799)
   t54 = (v6809 + v6801)
   t55 = (v6793 - v6799)
   t56 = (v6830 + v6823)
   t57 = (v6858 + v6850)
   t58 = (v7272 - v7276)
   t59 = (v7286 + v7278)
   t60 = (v7305 - v7276)
   t61 = (v7307 + v7298)
   t62 = (v7337 + v7329)
   t63 = (v7453 - v7457)
   t64 = (v7467 + v7459)
   t65 = (v7451 - v7457)
   t66 = (v7486 + v7479)
   t67 = (v7516 + v7508)
   t68 = -(v7412)
   t69 = (v7441 + v7582)
   t70 = (v7803 - v7412)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2056)
  t100 = extract<55:48>(v2056)
  t101 = extract<47:40>(v2056)
  t102 = extract<39:32>(v2056)
  t103 = extract<31:24>(v2056)
  t104 = extract<23:16>(v2056)
  t105 = extract<15:8>(v2056)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2055)
  t121 = extract<55:48>(v2055)
  t122 = extract<47:40>(v2055)
  t123 = extract<39:32>(v2055)
  t124 = extract<31:24>(v2055)
  t125 = extract<23:16>(v2055)
  t126 = extract<15:8>(v2055)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v2403)
  t135 = extract<55:48>(v2403)
  t136 = extract<47:40>(v2403)
  t137 = extract<39:32>(v2403)
  t138 = extract<31:24>(v2403)
  t139 = extract<23:16>(v2403)
  t140 = extract<15:8>(v2403)
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v2805)
  t156 = extract<55:48>(v2805)
  t157 = extract<47:40>(v2805)
  t158 = extract<39:32>(v2805)
  t159 = extract<31:24>(v2805)
  t160 = extract<23:16>(v2805)
  t161 = extract<15:8>(v2805)
  t162 = extract<63:56>(v2994)
  t163 = extract<55:48>(v2994)
  t164 = extract<47:40>(v2994)
  t165 = extract<39:32>(v2994)
  t166 = extract<31:24>(v2994)
  t167 = extract<23:16>(v2994)
  t168 = extract<15:8>(v2994)
  t169 = extract<63:56>(v3045)
  t170 = extract<55:48>(v3045)
  t171 = extract<47:40>(v3045)
  t172 = extract<39:32>(v3045)
  t173 = extract<31:24>(v3045)
  t174 = extract<23:16>(v3045)
  t175 = extract<15:8>(v3045)
  t176 = extract<63:56>(v3097)
  t177 = extract<55:48>(v3097)
  t178 = extract<47:40>(v3097)
  t179 = extract<39:32>(v3097)
  t180 = extract<31:24>(v3097)
  t181 = extract<23:16>(v3097)
  t182 = extract<15:8>(v3097)
  t183 = extract<63:56>(v3123)
  t184 = extract<55:48>(v3123)
  t185 = extract<47:40>(v3123)
  t186 = extract<39:32>(v3123)
  t187 = extract<31:24>(v3123)
  t188 = extract<23:16>(v3123)
  t189 = extract<15:8>(v3123)
  t190 = extract<63:56>(v3138)
  t191 = extract<55:48>(v3138)
  t192 = extract<47:40>(v3138)
  t193 = extract<39:32>(v3138)
  t194 = extract<31:24>(v3138)
  t195 = extract<23:16>(v3138)
  t196 = extract<15:8>(v3138)
  t197 = extract<63:56>(v3151)
  t198 = extract<55:48>(v3151)
  t199 = extract<47:40>(v3151)
  t200 = extract<39:32>(v3151)
  t201 = extract<31:24>(v3151)
  t202 = extract<23:16>(v3151)
  t203 = extract<15:8>(v3151)
  t204 = extract<63:56>(v3164)
  t205 = extract<55:48>(v3164)
  t206 = extract<47:40>(v3164)
  t207 = extract<39:32>(v3164)
  t208 = extract<31:24>(v3164)
  t209 = extract<23:16>(v3164)
  t210 = extract<15:8>(v3164)
  t211 = extract<31:0>(v3136)
  t212 = (v3222 & 0x3ffffff)
  t213 = extract<31:24>(v3225)
  t214 = extract<23:16>(v3225)
  t215 = extract<15:8>(v3225)
  t216 = (v3198 & 0x3ffffff)
  t217 = extract<31:0>(v3276)
  t218 = (v3283 & 0x3ffffff)
  t219 = extract<31:24>(v3286)
  t220 = extract<23:16>(v3286)
  t221 = extract<15:8>(v3286)
  t222 = extract<63:56>(v3312)
  t223 = extract<55:48>(v3312)
  t224 = extract<47:40>(v3312)
  t225 = extract<39:32>(v3312)
  t226 = extract<31:24>(v3312)
  t227 = extract<23:16>(v3312)
  t228 = extract<15:8>(v3312)
  t229 = -(v3240)
  t230 = (v3301 + extract<31:0>(v3361))
  t231 = (v3380 & 0x3ffffff)
  t232 = extract<63:56>(v3136)
  t233 = extract<55:48>(v3136)
  t234 = extract<47:40>(v3136)
  t235 = extract<39:32>(v3136)
  t236 = extract<31:24>(v3136)
  t237 = extract<23:16>(v3136)
  t238 = extract<15:8>(v3136)
  t239 = extract<63:56>(v3452)
  t240 = extract<55:48>(v3452)
  t241 = extract<47:40>(v3452)
  t242 = extract<39:32>(v3452)
  t243 = extract<31:24>(v3452)
  t244 = extract<23:16>(v3452)
  t245 = extract<15:8>(v3452)
  t246 = extract<63:56>(v3479)
  t247 = extract<55:48>(v3479)
  t248 = extract<47:40>(v3479)
  t249 = extract<39:32>(v3479)
  t250 = extract<31:24>(v3479)
  t251 = extract<23:16>(v3479)
  t252 = extract<15:8>(v3479)
  t253 = -(v3423)
  t254 = extract<31:0>((v3361 + v3276))
  t255 = (v3528 & 0x3ffffff)
  t256 = (extract<31:0>(v3545) & extract<31:0>(v3361))
  t257 = (v3547 | extract<31:0>(v3526))
  t258 = extract<31:0>(v3452)
  t259 = (v3634 + v3555)
  t260 = extract<63:56>(v3676)
  t261 = extract<55:48>(v3676)
  t262 = extract<47:40>(v3676)
  t263 = extract<39:32>(v3676)
  t264 = extract<31:24>(v3676)
  t265 = extract<23:16>(v3676)
  t266 = extract<15:8>(v3676)
  t267 = extract<31:0>(v4009)
  t268 = (v4026 & 0x3ffffff)
  t269 = (v3225 - v4055)
  t270 = (v4082 + extract<31:0>(v4106))
  t271 = (v4125 & 0x3ffffff)
  t272 = (0x3ffffff & v4125)
  t273 = (v3286 - v4136)
  t274 = extract<31:0>(v4106)
  t275 = (v4226 & 0x3ffffff)
  t276 = (extract<31:0>(v4249) & extract<31:0>(v4106))
  t277 = (v4251 | extract<31:0>(v4224))
  t278 = (v4338 + v4259)
  t279 = extract<63:56>(v6776)
  t280 = extract<55:48>(v6776)
  t281 = extract<47:40>(v6776)
  t282 = extract<39:32>(v6776)
  t283 = extract<31:24>(v6776)
  t284 = extract<23:16>(v6776)
  t285 = extract<15:8>(v6776)
  t286 = extract<63:56>(v6915)
  t287 = extract<55:48>(v6915)
  t288 = extract<47:40>(v6915)
  t289 = extract<39:32>(v6915)
  t290 = extract<31:24>(v6915)
  t291 = extract<23:16>(v6915)
  t292 = extract<15:8>(v6915)
  t293 = extract<63:56>(v7222)
  t294 = extract<55:48>(v7222)
  t295 = extract<47:40>(v7222)
  t296 = extract<39:32>(v7222)
  t297 = extract<31:24>(v7222)
  t298 = extract<23:16>(v7222)
  t299 = extract<15:8>(v7222)
  t300 = extract<63:56>(v7379)
  t301 = extract<55:48>(v7379)
  t302 = extract<47:40>(v7379)
  t303 = extract<39:32>(v7379)
  t304 = extract<31:24>(v7379)
  t305 = extract<23:16>(v7379)
  t306 = extract<15:8>(v7379)
  t307 = extract<63:56>(v7702)
  t308 = extract<55:48>(v7702)
  t309 = extract<47:40>(v7702)
  t310 = extract<39:32>(v7702)
  t311 = extract<31:24>(v7702)
  t312 = extract<23:16>(v7702)
  t313 = extract<15:8>(v7702)
  t314 = extract<63:56>(v7739)
  t315 = extract<55:48>(v7739)
  t316 = extract<47:40>(v7739)
  t317 = extract<39:32>(v7739)
  t318 = extract<31:24>(v7739)
  t319 = extract<23:16>(v7739)
  t320 = extract<15:8>(v7739)
  t321 = extract<63:56>(v7782)
  t322 = extract<55:48>(v7782)
  t323 = extract<47:40>(v7782)
  t324 = extract<39:32>(v7782)
  t325 = extract<31:24>(v7782)
  t326 = extract<23:16>(v7782)
  t327 = extract<15:8>(v7782)
  t328 = extract<63:56>(v7871)
  t329 = extract<55:48>(v7871)
  t330 = extract<47:40>(v7871)
  t331 = extract<39:32>(v7871)
  t332 = extract<31:24>(v7871)
  t333 = extract<23:16>(v7871)
  t334 = extract<15:8>(v7871)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fa250f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140662386: mov rbp, rsp
    rbp = v2770;

    // 0x140662390: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14066239b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406623ad: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1406623b5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140662439: imul rdx, rax
    rdx = v2980;

    // 0x14066243d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14066245a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140662469: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140662496: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1406624a5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406624b4: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1406624c3: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1406624cb: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1406624da: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1406624e9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14066250d: lea r13d, [rdx + r10]
    r13 = t1;

    // 0x140662511: mov esi, r13d
    rsi = t1;

    // 0x140662514: sub r13d, eax
    r13 = t1;

    // 0x140662522: mov eax, r10d
    rax = t2;

    // 0x140662525: and eax, r12d
    rax = t3;

    // 0x14066252b: and esi, r12d
    rsi = t4;

    // 0x14066252e: and r13d, r12d
    r13 = t5;

    // 0x140662531: mov rax, rdx
    rax = v3179;

    // 0x14066253e: mov r14, r10
    r14 = v3136;

    // 0x140662541: shr r14, 0x1a
    r14 = t6;

    // 0x140662545: mov ecx, r14d
    rcx = t7;

    // 0x140662548: and ecx, r12d
    rcx = t8;

    // 0x14066254e: add eax, r14d
    rax = t9;

    // 0x140662551: mov rcx, r10
    rcx = v3136;

    // 0x140662554: shr rcx, 0x19
    rcx = t10;

    // 0x14066255c: mov r8, rdx
    r8 = v3179;

    // 0x14066256a: seta dil
    rdi = t11;

    // 0x140662578: add eax, edi
    rax = t12;

    // 0x14066257a: mov ebx, eax
    rbx = t12;

    // 0x14066257c: sub eax, r8d
    rax = t12;

    // 0x14066257f: sub eax, r9d
    rax = t12;

    // 0x140662582: mov r11d, eax
    r11 = t12;

    // 0x140662585: shl rax, 0x1a
    rax = t13;

    // 0x140662589: or r13, rax
    r13 = t14;

    // 0x14066258c: and ebx, r12d
    rbx = t15;

    // 0x14066258f: and r11d, r12d
    r11 = t16;

    // 0x140662599: mov rax, r10
    rax = v3136;

    // 0x14066259c: shr rax, 0x34
    rax = t17;

    // 0x1406625a4: mov rax, rdx
    rax = v3179;

    // 0x1406625ab: shr r10, 0x33
    r10 = t18;

    // 0x1406625bf: seta cl
    rcx = t19;

    // 0x1406625c2: lea esi, [rdi + r14]
    rsi = t20;

    // 0x1406625cf: sete r10b
    r10 = t21;

    // 0x1406625d3: and r10d, edi
    r10 = t22;

    // 0x1406625d6: or r10d, ecx
    r10 = t23;

    // 0x1406625fb: add eax, dword ptr [rbp - 0x20]
    rax = t24;

    // 0x1406625fe: add eax, r10d
    rax = t25;

    // 0x140662601: sub eax, esi
    rax = t25;

    // 0x140662603: shl rax, 0x34
    rax = t26;

    // 0x140662611: and r13, rcx
    r13 = t27;

    // 0x140662614: or r13, rax
    r13 = t28;

    // 0x140662621: mov r8, qword ptr [rbp - 0x28]
    r8 = v2833;

    // 0x140662635: mov rsi, rax
    rsi = v3696;

    // 0x140662648: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2902;

    // 0x140662650: add rcx, rdx
    rcx = v3687;

    // 0x140662653: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2951;

    // 0x140662667: mov r11, qword ptr [rbp - 0x80]
    r11 = v2872;

    // 0x140662682: mov r10, rdi
    r10 = v3780;

    // 0x14066268f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3015;

    // 0x1406626a7: sub rdx, rsi
    rdx = v3808;

    // 0x1406626b7: mov r9, qword ptr [rbp - 0x90]
    r9 = v2831;

    // 0x1406626c1: add rcx, rsi
    rcx = v3836;

    // 0x1406626c8: add rcx, rdi
    rcx = v3844;

    // 0x1406626fa: add r13, rcx
    r13 = v3870;

    // 0x1406626fd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2951;

    // 0x140662725: sub rcx, rax
    rcx = v3940;

    // 0x140662738: add r13, rax
    r13 = v3966;

    // 0x14066273f: mov r8, r10
    r8 = v3782;

    // 0x140662749: add r13, rdx
    r13 = v3974;

    // 0x14066274e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3136;

    // 0x140662759: lea r9d, [rsi + rcx]
    r9 = t29;

    // 0x14066275d: mov edx, r9d
    rdx = t29;

    // 0x140662760: sub r9d, eax
    r9 = t29;

    // 0x140662763: mov rax, rsi
    rax = v3866;

    // 0x14066276d: and edx, r12d
    rdx = t30;

    // 0x140662770: and r9d, r12d
    r9 = t31;

    // 0x140662773: mov r11, rsi
    r11 = v3866;

    // 0x140662776: mov rdi, rsi
    rdi = v3866;

    // 0x14066277d: add r14d, r11d
    r14 = t32;

    // 0x140662785: seta sil
    rsi = t33;

    // 0x140662791: add r14d, esi
    r14 = t34;

    // 0x140662794: mov ebx, r14d
    rbx = t34;

    // 0x140662797: and ebx, r12d
    rbx = t35;

    // 0x14066279a: sub r14d, eax
    r14 = t34;

    // 0x14066279d: sub r14d, ecx
    r14 = t34;

    // 0x1406627a0: and r12d, r14d
    r12 = t36;

    // 0x1406627a3: shl r14, 0x1a
    r14 = t37;

    // 0x1406627a7: or r9, r14
    r9 = t38;

    // 0x1406627aa: mov r10, rdi
    r10 = v4073;

    // 0x1406627b4: mov rdx, r10
    rdx = v4182;

    // 0x1406627b7: mov r15, r10
    r15 = v4182;

    // 0x1406627c4: seta r14b
    r14 = t39;

    // 0x1406627c8: add r11d, esi
    r11 = t40;

    // 0x1406627d5: sete r10b
    r10 = t41;

    // 0x1406627d9: and r10d, esi
    r10 = t42;

    // 0x1406627dc: or r10d, r14d
    r10 = t43;

    // 0x1406627fc: add edx, dword ptr [rbp - 0x20]
    rdx = t44;

    // 0x1406627ff: add edx, r10d
    rdx = t45;

    // 0x140662802: sub edx, ebx
    rdx = t45;

    // 0x14066280e: and r9, rax
    r9 = t46;

    // 0x140662811: shl rdx, 0x34
    rdx = t47;

    // 0x140662815: sub r9, r15
    r9 = v4366;

    // 0x140662818: add r9, rdx
    r9 = t48;

    // 0x14066282a: mov r14, qword ptr [rbp - 0x28]
    r14 = v2833;

    // 0x14066283c: sub rax, r15
    rax = v4411;

    // 0x14066283f: sub rax, r9
    rax = v4430;

    // 0x14066284f: add r9, r15
    r9 = v4200;

    // 0x14066285c: mov r15, qword ptr [rbp - 0x88]
    r15 = v3110;

    // 0x140662863: mov rdx, r15
    rdx = v4466;

    // 0x140662866: xor rdx, rax
    rdx = v4464;

    // 0x14066286d: mov rcx, rdx
    rcx = v4477;

    // 0x140662874: mov rdi, rdx
    rdi = v4477;

    // 0x14066287b: shr rdi, cl
    rdi = v4492;

    // 0x140662882: add rsi, r9
    rsi = v4456;

    // 0x14066289a: mov rdx, r15
    rdx = v4466;

    // 0x14066289d: xor rdx, rax
    rdx = v4540;

    // 0x1406628a4: mov rcx, rdx
    rcx = v4551;

    // 0x1406628ab: mov r10, rdx
    r10 = v4551;

    // 0x1406628bf: mov r8, r15
    r8 = v4466;

    // 0x1406628c2: xor r8, rsi
    r8 = v4580;

    // 0x1406628c9: mov rcx, r8
    rcx = v4591;

    // 0x1406628d0: mov r9, r8
    r9 = v4591;

    // 0x140662925: mov r8, r15
    r8 = v4466;

    // 0x140662928: xor r8, rax
    r8 = v4706;

    // 0x14066292f: mov rcx, r8
    rcx = v4717;

    // 0x140662936: mov r9, r8
    r9 = v4717;

    // 0x140662975: mov r8, r15
    r8 = v4466;

    // 0x140662978: xor r8, rsi
    r8 = v4809;

    // 0x14066297f: mov rcx, r8
    rcx = v4820;

    // 0x140662986: mov r9, r8
    r9 = v4820;

    // 0x1406629be: mov r11, rcx
    r11 = v4901;

    // 0x1406629de: mov rsi, rcx
    rsi = v4923;

    // 0x1406629e1: mov rbx, rcx
    rbx = v4923;

    // 0x1406629eb: mov rcx, rsi
    rcx = v4940;

    // 0x1406629f2: mov rdi, rsi
    rdi = v4940;

    // 0x140662a06: mov r9, rbx
    r9 = v4931;

    // 0x140662a10: mov rcx, r9
    rcx = v4980;

    // 0x140662a17: mov r10, r9
    r10 = v4980;

    // 0x140662a33: mov r9, qword ptr [rbp - 0x10]
    r9 = v2902;

    // 0x140662a3d: mov r12, r14
    r12 = v4402;

    // 0x140662a4a: sub rax, rdx
    rax = v5048;

    // 0x140662a76: mov r10, rbx
    r10 = v4931;

    // 0x140662a80: mov rcx, r10
    rcx = v5106;

    // 0x140662a87: mov r11, r10
    r11 = v5106;

    // 0x140662ab6: mov r11, rbx
    r11 = v4931;

    // 0x140662ac7: mov rcx, r11
    rcx = v5188;

    // 0x140662ace: mov r14, r11
    r14 = v5188;

    // 0x140662aff: mov r10, rsi
    r10 = v5269;

    // 0x140662b0c: mov r8, rbx
    r8 = v4931;

    // 0x140662b16: mov rcx, r8
    rcx = v5284;

    // 0x140662b1d: mov r11, r8
    r11 = v5284;

    // 0x140662b27: mov rcx, r10
    rcx = v5271;

    // 0x140662b3e: add rax, rdx
    rax = v5031;

    // 0x140662b41: sub r11, rax
    r11 = v5344;

    // 0x140662b55: add rdx, rax
    rdx = v5351;

    // 0x140662b58: mov r10, rdx
    r10 = v5381;

    // 0x140662b65: mov rsi, r15
    rsi = v4466;

    // 0x140662b68: xor rsi, rax
    rsi = v5391;

    // 0x140662b6f: mov rcx, rsi
    rcx = v5402;

    // 0x140662b76: mov rdx, rsi
    rdx = v5402;

    // 0x140662b8d: mov r8, r15
    r8 = v4466;

    // 0x140662b90: xor r8, rdi
    r8 = v5438;

    // 0x140662b97: mov rcx, r8
    rcx = v5449;

    // 0x140662b9e: mov rsi, r8
    rsi = v5449;

    // 0x140662bc0: mov rdi, r15
    rdi = v4466;

    // 0x140662bc3: mov r14, r15
    r14 = v4466;

    // 0x140662bc6: xor rdi, rax
    rdi = v5500;

    // 0x140662bcd: mov rcx, rdi
    rcx = v5513;

    // 0x140662bd4: mov r8, rdi
    r8 = v5513;

    // 0x140662c0e: mov r15, r12
    r15 = v5046;

    // 0x140662c11: mov r11, qword ptr [rbp - 0x80]
    r11 = v2872;

    // 0x140662c22: sub r9, r10
    r9 = v5604;

    // 0x140662c41: mov rdi, r14
    rdi = v5504;

    // 0x140662c44: xor rdi, rsi
    rdi = v5640;

    // 0x140662c4b: mov rcx, rdi
    rcx = v5651;

    // 0x140662c52: mov r8, rdi
    r8 = v5651;

    // 0x140662c7c: mov r8, rsi
    r8 = v5722;

    // 0x140662c89: mov rdi, r14
    rdi = v5504;

    // 0x140662c8c: xor rdi, rsi
    rdi = v5726;

    // 0x140662c93: mov rcx, rdi
    rcx = v5737;

    // 0x140662c9a: mov r11, rdi
    r11 = v5737;

    // 0x140662caa: mov r14, r8
    r14 = v5768;

    // 0x140662cc2: mov rax, r11
    rax = v5799;

    // 0x140662cc5: sub rax, r10
    rax = v5817;

    // 0x140662ccc: mov rdi, r9
    rdi = v5627;

    // 0x140662cd3: sub rax, r9
    rax = v5819;

    // 0x140662ce0: mov r12, qword ptr [rbp - 0x50]
    r12 = v4200;

    // 0x140662ce4: mov r8, r12
    r8 = v5861;

    // 0x140662ce7: xor r8, rdx
    r8 = v5859;

    // 0x140662cee: mov rcx, r8
    rcx = v5872;

    // 0x140662cf5: mov rsi, r8
    rsi = v5872;

    // 0x140662d1d: mov r8, r12
    r8 = v5861;

    // 0x140662d20: mov rbx, r12
    rbx = v5861;

    // 0x140662d23: xor r8, rdx
    r8 = v5922;

    // 0x140662d2a: mov rcx, r8
    rcx = v5935;

    // 0x140662d31: mov rax, r8
    rax = v5935;

    // 0x140662d49: mov r12, qword ptr [rbp - 0x98]
    r12 = v3782;

    // 0x140662d57: add r14, r10
    r14 = v5389;

    // 0x140662d64: sub rdi, r14
    rdi = v6000;

    // 0x140662d9a: mov r11, rbx
    r11 = v5926;

    // 0x140662d9d: xor r11, rsi
    r11 = v6064;

    // 0x140662da4: mov rcx, r11
    rcx = v6075;

    // 0x140662dab: mov r15, r11
    r15 = v6075;

    // 0x140662ddc: mov r11, rbx
    r11 = v5926;

    // 0x140662ddf: xor r11, rsi
    r11 = v6138;

    // 0x140662de6: mov rcx, r11
    rcx = v6149;

    // 0x140662ded: mov r15, r11
    r15 = v6149;

    // 0x140662e01: mov r8, qword ptr [rbp - 0x40]
    r8 = v4510;

    // 0x140662e39: mov r12, rbx
    r12 = v5926;

    // 0x140662e3c: xor r12, r11
    r12 = v6246;

    // 0x140662e43: mov rcx, r12
    rcx = v6257;

    // 0x140662e4a: mov rbx, r12
    rbx = v6257;

    // 0x140662e65: mov rax, rbx
    rax = v6297;

    // 0x140662e68: sub rax, qword ptr [rbp - 0x68]
    rax = v6315;

    // 0x140662e6c: sub rax, qword ptr [rbp - 0x70]
    rax = v6317;

    // 0x140662e70: sub rax, r9
    rax = v6325;

    // 0x140662e73: sub rax, rdi
    rax = v6333;

    // 0x140662e83: add r14, qword ptr [rbp - 0xc0]
    r14 = v2792;

    // 0x140662e8a: add r14, rdi
    r14 = v6359;

    // 0x140662ea4: mov rbx, rdx
    rbx = v6387;

    // 0x140662ea7: add rax, rcx
    rax = v6377;

    // 0x140662eaa: mov r8, rax
    r8 = v6400;

    // 0x140662ebf: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x140662ec3: sub r10, rax
    r10 = t49;

    // 0x140662ed0: add r10, rcx
    r10 = t50;

    // 0x140662ed3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5768;

    // 0x140662ed7: or r9, qword ptr [rbp - 0x58]
    r9 = v5614;

    // 0x140662edb: mov rdx, r9
    rdx = v6452;

    // 0x140662ee2: mov r13, qword ptr [rbp - 0x20]
    r13 = v5058;

    // 0x140662ee6: or rdx, r13
    rdx = v6472;

    // 0x140662ef0: or rdx, qword ptr [rbp - 0x60]
    rdx = v4901;

    // 0x140662ef4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5315;

    // 0x140662efb: or rdx, r12
    rdx = v6499;

    // 0x140662f06: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3151;

    // 0x140662f0d: sub rdi, rdx
    rdi = v6523;

    // 0x140662f10: sub rdi, rax
    rdi = t51;

    // 0x140662f13: add rdi, rcx
    rdi = t52;

    // 0x140662f16: mov r11, qword ptr [rbp - 0x38]
    r11 = v6010;

    // 0x140662f1e: sub r10, rdi
    r10 = v6442;

    // 0x140662f21: sub r10, rdx
    r10 = v6555;

    // 0x140662f24: add rdx, rax
    rdx = v6423;

    // 0x140662f27: add rdx, rdi
    rdx = v6571;

    // 0x140662f37: mov rdi, rbx
    rdi = v6398;

    // 0x140662f42: add rax, r10
    rax = v6589;

    // 0x140662f45: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2673;

    // 0x140662f53: mov r8, r15
    r8 = v6622;

    // 0x140662f79: or r9, r11
    r9 = v6549;

    // 0x140662f7c: or r9, rdi
    r9 = v6597;

    // 0x140662f90: or rdx, r9
    rdx = v6717;

    // 0x140662f97: imul rax, rdx
    rax = v6650;

    // 0x140662fb0: imul rax, rdx
    rax = v6760;

    // 0x140662fc1: imul rcx, qword ptr [rbp - 0x120]
    rcx = v2994;

    // 0x140662fd7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2831;

    // 0x140662fe2: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3045;

    // 0x140662fe9: sub rax, rdi
    rax = t53;

    // 0x140662ff6: add rcx, rax
    rcx = t54;

    // 0x140663003: mov r14, qword ptr [rbp - 0x28]
    r14 = v2833;

    // 0x14066300a: sub rdx, rdi
    rdx = t55;

    // 0x14066300d: add rdx, rax
    rdx = t56;

    // 0x140663014: sub rdx, rcx
    rdx = v6838;

    // 0x140663021: add rax, rdx
    rax = t57;

    // 0x140663028: mov r10, r12
    r10 = v6499;

    // 0x14066302b: add rax, rcx
    rax = v6846;

    // 0x14066302e: add rdi, rax
    rdi = v6799;

    // 0x140663038: mov r13, r9
    r13 = v6690;

    // 0x140663042: add rax, rdi
    rax = v6882;

    // 0x140663052: mov r12, qword ptr [rbp - 0x130]
    r12 = v3084;

    // 0x140663066: mov r15, qword ptr [rbp - 0x138]
    r15 = v3071;

    // 0x14066308b: mov rax, qword ptr [rbp - 0x98]
    rax = v3782;

    // 0x140663092: mov r12, qword ptr [rbp - 0x80]
    r12 = v2872;

    // 0x1406630a0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6051;

    // 0x1406630c9: or rax, rsi
    rax = v7067;

    // 0x1406630cc: or rax, rcx
    rax = v7069;

    // 0x1406630cf: imul r15, rax
    r15 = v6964;

    // 0x1406630d3: mul rdx
    rax = v6956;

    // 0x1406630d6: add rdx, r15
    rdx = v7083;

    // 0x140663107: mov rax, qword ptr [rbp - 0xf8]
    rax = v4693;

    // 0x14066310e: or rax, r11
    rax = v7158;

    // 0x140663118: or rax, qword ptr [rbp - 0x100]
    rax = v7167;

    // 0x14066311f: or rax, qword ptr [rbp - 0xc8]
    rax = v7174;

    // 0x140663126: mov r12, r10
    r12 = v6872;

    // 0x140663129: or rax, r10
    rax = v7181;

    // 0x14066312c: or rax, qword ptr [rbp - 0x40]
    rax = v7190;

    // 0x140663130: mov rcx, rax
    rcx = v7197;

    // 0x14066313d: imul rax, rcx
    rax = v7206;

    // 0x14066314e: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3097;

    // 0x140663167: imul rax, qword ptr [rbp - 0x30]
    rax = v7237;

    // 0x140663192: mov r10, qword ptr [rbp - 0x90]
    r10 = v2831;

    // 0x14066319d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3123;

    // 0x1406631a4: sub rax, rsi
    rax = t58;

    // 0x1406631b1: add rcx, rax
    rcx = t59;

    // 0x1406631c1: mov rdx, r10
    rdx = v7270;

    // 0x1406631c4: sub rdx, rsi
    rdx = t60;

    // 0x1406631c7: add rdx, rax
    rdx = t61;

    // 0x1406631ca: mov r11, qword ptr [rbp - 0x20]
    r11 = v5058;

    // 0x1406631d2: sub rdx, rcx
    rdx = v7315;

    // 0x1406631df: add rax, rdx
    rax = t62;

    // 0x1406631e6: add rax, rcx
    rax = v7325;

    // 0x1406631e9: add rsi, rax
    rsi = v7276;

    // 0x1406631f3: add rax, rsi
    rax = v7359;

    // 0x140663207: mov rax, qword ptr [rbp - 0x60]
    rax = v4901;

    // 0x14066321d: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3136;

    // 0x140663268: mov rcx, r10
    rcx = v7270;

    // 0x14066326f: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3151;

    // 0x140663276: sub rax, rbx
    rax = t63;

    // 0x140663283: add r10, rax
    r10 = t64;

    // 0x140663293: sub rcx, rbx
    rcx = t65;

    // 0x140663296: add rcx, rax
    rcx = t66;

    // 0x140663299: mov r14, r11
    r14 = v7323;

    // 0x1406632a0: sub rcx, r10
    rcx = v7494;

    // 0x1406632ad: add rax, rcx
    rax = t67;

    // 0x1406632be: lea r11, [r8 + r13]
    r11 = v7530;

    // 0x1406632c2: mov rcx, r14
    rcx = v7502;

    // 0x1406632cd: sub r8, r11
    r8 = v7408;

    // 0x1406632da: add r14, r8
    r14 = v7559;

    // 0x1406632e1: or r12, rcx
    r12 = v7534;

    // 0x1406632e4: mov rcx, rdi
    rcx = v7426;

    // 0x1406632e7: sub rcx, r15
    rcx = t68;

    // 0x1406632ea: add rdx, rcx
    rdx = t69;

    // 0x1406632f8: add r12, rcx
    r12 = v7582;

    // 0x1406632fb: add rsi, r15
    rsi = v7412;

    // 0x1406632fe: add rsi, rdx
    rsi = v7612;

    // 0x140663301: sub rdi, rdx
    rdi = v7426;

    // 0x140663304: sub r12, rdx
    r12 = v7604;

    // 0x140663307: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6452;

    // 0x14066330f: add rsi, rcx
    rsi = v7620;

    // 0x140663312: sub r12, rcx
    r12 = v7636;

    // 0x140663315: sub rdi, rcx
    rdi = v7628;

    // 0x140663318: mov r11, qword ptr [rbp - 0x38]
    r11 = v6010;

    // 0x140663320: add rsi, r12
    rsi = v7650;

    // 0x140663323: sub rdi, r12
    rdi = v7666;

    // 0x140663326: mov r12, qword ptr [rbp - 0x40]
    r12 = v6398;

    // 0x14066332e: add rdi, rsi
    rdi = v7680;

    // 0x140663331: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x140663349: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7723;

    // 0x14066335b: imul rdx, qword ptr [rbp - 0x150]
    rdx = v3138;

    // 0x14066336a: add rax, r10
    rax = v7504;

    // 0x14066336d: add rbx, rax
    rbx = v7457;

    // 0x14066337b: add rax, rbx
    rax = v7762;

    // 0x140663385: mov rdi, rsi
    rdi = v7710;

    // 0x140663388: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3164;

    // 0x14066338f: sub rcx, r15
    rcx = t70;

    // 0x140663392: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6501;

    // 0x14066339a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4200;

    // 0x14066339e: sub rdx, r15
    rdx = t68;

    // 0x1406633a1: lea rax, [rsi + r15]
    rax = v7412;

    // 0x1406633a5: sub rdx, rsi
    rdx = v7821;

    // 0x1406633a8: sub rcx, rsi
    rcx = v7805;

    // 0x1406633af: add rax, rdx
    rax = v7829;

    // 0x1406633b2: sub rcx, rdx
    rcx = v7839;

    // 0x1406633b9: add rcx, rax
    rcx = v7851;

    // 0x1406633c3: mov r11, rdi
    r11 = v7801;

    // 0x1406633d0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4642;

    // 0x1406633df: add rax, rcx
    rax = v7894;

    // 0x1406633ef: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5614;

    // 0x1406633f7: lea rdx, [rax + rcx]
    rdx = v7908;

    // 0x1406633fb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5799;

    // 0x140663412: mov r15, qword ptr [rbp - 0x10]
    r15 = v5768;

    // 0x14066341d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x140663424: sub rdx, rsi
    rdx = v7960;

    // 0x14066343a: add rax, rcx
    rax = v7996;

    // 0x14066343d: add rax, rsi
    rax = v8004;

    // 0x140663451: add rcx, rdi
    rcx = v8022;

    // 0x140663476: sub r8, r14
    r8 = v7551;

    // 0x140663479: add r13, r8
    r13 = v7530;

    // 0x140663480: sub r8, r13
    r8 = v8082;

    // 0x14066348d: add rax, r8
    rax = v8110;

    // 0x140663494: sub r8, rax
    r8 = v8102;

    // 0x1406634a1: add rcx, r8
    rcx = v8132;

    // 0x1406634a9: sub r8, rcx
    r8 = v8124;

    // 0x1406634b6: add rdx, r8
    rdx = v8154;

    // 0x1406634bd: add r9, qword ptr [rbp - 0xb8]
    r9 = v3058;

    // 0x1406634c4: add r9, qword ptr [rbp - 0x28]
    r9 = v8168;

    // 0x1406634c8: add r9, r14
    r9 = v8176;

    // 0x1406634cb: add r9, r13
    r9 = v8184;

    // 0x1406634ce: add r9, rax
    r9 = v8192;

    // 0x1406634d1: add r9, rcx
    r9 = v8200;

    // 0x1406634d4: add r9, rdx
    r9 = v8208;

    // 0x1406634e8: mov r12, r11
    r12 = v7890;

    // 0x1406634f2: pop rbp
    rbp = v2057;

    // 0x1403ee5d7: mov rsp, r12
    rsp = v8242;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6614;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6741;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6776;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6915;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7222;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7253;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7379;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7702;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7739;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7782;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7871;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ee5e7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee77 = t78;
    *(uint8_t*)0x7fff001fee76 = t79;
    *(uint8_t*)0x7fff001fee75 = t80;
    *(uint8_t*)0x7fff001fee74 = t81;
    *(uint8_t*)0x7fff001fee73 = t82;
    *(uint8_t*)0x7fff001fee72 = t83;
    *(uint8_t*)0x7fff001fee71 = t84;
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
    *(uint8_t*)0x7fff001fee97 = t85;
    *(uint8_t*)0x7fff001fee96 = t86;
    *(uint8_t*)0x7fff001fee95 = t87;
    *(uint8_t*)0x7fff001fee94 = t88;
    *(uint8_t*)0x7fff001fee93 = t89;
    *(uint8_t*)0x7fff001fee92 = t90;
    *(uint8_t*)0x7fff001fee91 = t91;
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
    *(uint8_t*)0x7fff001feecf = t92;
    *(uint8_t*)0x7fff001feece = t93;
    *(uint8_t*)0x7fff001feecd = t94;
    *(uint8_t*)0x7fff001feecc = t95;
    *(uint8_t*)0x7fff001feecb = t96;
    *(uint8_t*)0x7fff001feeca = t97;
    *(uint8_t*)0x7fff001feec9 = t98;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t99;
    *(uint8_t*)0x7fff001fee26 = t100;
    *(uint8_t*)0x7fff001fee25 = t101;
    *(uint8_t*)0x7fff001fee24 = t102;
    *(uint8_t*)0x7fff001fee23 = t103;
    *(uint8_t*)0x7fff001fee22 = t104;
    *(uint8_t*)0x7fff001fee21 = t105;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t106;
    *(uint8_t*)0x7fff001fef2e = t107;
    *(uint8_t*)0x7fff001fef2d = t108;
    *(uint8_t*)0x7fff001fef2c = t109;
    *(uint8_t*)0x7fff001fef2b = t110;
    *(uint8_t*)0x7fff001fef2a = t111;
    *(uint8_t*)0x7fff001fef29 = t112;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t113;
    *(uint8_t*)0x7fff001fef3e = t114;
    *(uint8_t*)0x7fff001fef3d = t115;
    *(uint8_t*)0x7fff001fef3c = t116;
    *(uint8_t*)0x7fff001fef3b = t117;
    *(uint8_t*)0x7fff001fef3a = t118;
    *(uint8_t*)0x7fff001fef39 = t119;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t120;
    *(uint8_t*)0x7fff001fef46 = t121;
    *(uint8_t*)0x7fff001fef45 = t122;
    *(uint8_t*)0x7fff001fef44 = t123;
    *(uint8_t*)0x7fff001fef43 = t124;
    *(uint8_t*)0x7fff001fef42 = t125;
    *(uint8_t*)0x7fff001fef41 = t126;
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
    *(uint8_t*)0x7fff001fef67 = t127;
    *(uint8_t*)0x7fff001fef66 = t128;
    *(uint8_t*)0x7fff001fef65 = t129;
    *(uint8_t*)0x7fff001fef64 = t130;
    *(uint8_t*)0x7fff001fef63 = t131;
    *(uint8_t*)0x7fff001fef62 = t132;
    *(uint8_t*)0x7fff001fef61 = t133;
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
    *(uint8_t*)0x7fff001fef97 = t134;
    *(uint8_t*)0x7fff001fef96 = t135;
    *(uint8_t*)0x7fff001fef95 = t136;
    *(uint8_t*)0x7fff001fef94 = t137;
    *(uint8_t*)0x7fff001fef93 = t138;
    *(uint8_t*)0x7fff001fef92 = t139;
    *(uint8_t*)0x7fff001fef91 = t140;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t141;
    *(uint8_t*)0x7fff001fef9e = t142;
    *(uint8_t*)0x7fff001fef9d = t143;
    *(uint8_t*)0x7fff001fef9c = t144;
    *(uint8_t*)0x7fff001fef9b = t145;
    *(uint8_t*)0x7fff001fef9a = t146;
    *(uint8_t*)0x7fff001fef99 = t147;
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
    *(uint8_t*)0x7fff001fefb7 = t148;
    *(uint8_t*)0x7fff001fefb6 = t149;
    *(uint8_t*)0x7fff001fefb5 = t150;
    *(uint8_t*)0x7fff001fefb4 = t151;
    *(uint8_t*)0x7fff001fefb3 = t152;
    *(uint8_t*)0x7fff001fefb2 = t153;
    *(uint8_t*)0x7fff001fefb1 = t154;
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

    // 0x1403d0d07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fa2520: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fa2531: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140662385: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140662394: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x94;
    *(uint8_t*)0x7fff001fed75 = 0x9f;
    *(uint8_t*)0x7fff001fed74 = 0xf3;
    *(uint8_t*)0x7fff001fed73 = 0x3e;
    *(uint8_t*)0x7fff001fed72 = 0x67;
    *(uint8_t*)0x7fff001fed71 = 0xa6;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1406623a0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t155;
    *(uint8_t*)0x7fff001fedbe = t156;
    *(uint8_t*)0x7fff001fedbd = t157;
    *(uint8_t*)0x7fff001fedbc = t158;
    *(uint8_t*)0x7fff001fedbb = t159;
    *(uint8_t*)0x7fff001fedba = t160;
    *(uint8_t*)0x7fff001fedb9 = t161;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1406623a9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1406623bd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1406623da: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xbdf408cd66682de0;

    // 0x1406623e0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2872;

    // 0x1406623f1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc1d3eb49e283cdc;

    // 0x1406623f8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x140662406: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc1d3eb49e283cdb;

    // 0x14066240c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140662418: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x140662422: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xfc;
    *(uint64_t*)0x7fff001fee18 = v2951;

    // 0x140662442: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t162;
    *(uint8_t*)0x7fff001fed16 = t163;
    *(uint8_t*)0x7fff001fed15 = t164;
    *(uint8_t*)0x7fff001fed14 = t165;
    *(uint8_t*)0x7fff001fed13 = t166;
    *(uint8_t*)0x7fff001fed12 = t167;
    *(uint8_t*)0x7fff001fed11 = t168;
    *(uint64_t*)0x7fff001fed10 = v2994;

    // 0x14066244f: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3015;

    // 0x140662453: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140662462: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t169;
    *(uint8_t*)0x7fff001fed0e = t170;
    *(uint8_t*)0x7fff001fed0d = t171;
    *(uint8_t*)0x7fff001fed0c = t172;
    *(uint8_t*)0x7fff001fed0b = t173;
    *(uint8_t*)0x7fff001fed0a = t174;
    *(uint8_t*)0x7fff001fed09 = t175;
    *(uint64_t*)0x7fff001fed08 = v3045;

    // 0x140662471: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3058;

    // 0x140662480: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3071;

    // 0x14066248f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3084;

    // 0x14066249e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t176;
    *(uint8_t*)0x7fff001fecf6 = t177;
    *(uint8_t*)0x7fff001fecf5 = t178;
    *(uint8_t*)0x7fff001fecf4 = t179;
    *(uint8_t*)0x7fff001fecf3 = t180;
    *(uint8_t*)0x7fff001fecf2 = t181;
    *(uint8_t*)0x7fff001fecf1 = t182;
    *(uint64_t*)0x7fff001fecf0 = v3097;

    // 0x1406624ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3110;

    // 0x1406624bc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t183;
    *(uint8_t*)0x7fff001fecee = t184;
    *(uint8_t*)0x7fff001feced = t185;
    *(uint8_t*)0x7fff001fecec = t186;
    *(uint8_t*)0x7fff001feceb = t187;
    *(uint8_t*)0x7fff001fecea = t188;
    *(uint8_t*)0x7fff001fece9 = t189;
    *(uint64_t*)0x7fff001fece8 = v3123;

    // 0x1406624d3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t190;
    *(uint8_t*)0x7fff001fece6 = t191;
    *(uint8_t*)0x7fff001fece5 = t192;
    *(uint8_t*)0x7fff001fece4 = t193;
    *(uint8_t*)0x7fff001fece3 = t194;
    *(uint8_t*)0x7fff001fece2 = t195;
    *(uint8_t*)0x7fff001fece1 = t196;
    *(uint64_t*)0x7fff001fece0 = v3138;

    // 0x1406624e2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t197;
    *(uint8_t*)0x7fff001fed96 = t198;
    *(uint8_t*)0x7fff001fed95 = t199;
    *(uint8_t*)0x7fff001fed94 = t200;
    *(uint8_t*)0x7fff001fed93 = t201;
    *(uint8_t*)0x7fff001fed92 = t202;
    *(uint8_t*)0x7fff001fed91 = t203;
    *(uint64_t*)0x7fff001fed90 = v3151;

    // 0x1406624f1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t204;
    *(uint8_t*)0x7fff001fecde = t205;
    *(uint8_t*)0x7fff001fecdd = t206;
    *(uint8_t*)0x7fff001fecdc = t207;
    *(uint8_t*)0x7fff001fecdb = t208;
    *(uint8_t*)0x7fff001fecda = t209;
    *(uint8_t*)0x7fff001fecd9 = t210;
    *(uint64_t*)0x7fff001fecd8 = v3164;

    // 0x14066250d: lea r13d, [rdx + r10]
    *(bytes<0>*)<sym> = t211;

    // 0x140662522: mov eax, r10d
    *(bytes<0>*)<sym> = t211;

    // 0x140662525: and eax, r12d
    *(bytes<0>*)<sym> = t212;

    // 0x140662528: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t213;
    *(uint8_t*)0x7fff001fedd2 = t214;
    *(uint8_t*)0x7fff001fedd1 = t215;
    *(uint32_t*)0x7fff001fedd0 = v3225;

    // 0x14066252b: and esi, r12d
    *(bytes<0>*)<sym> = t216;

    // 0x14066252e: and r13d, r12d
    *(bytes<0>*)<sym> = t216;

    // 0x140662545: mov ecx, r14d
    *(bytes<0>*)<sym> = t217;

    // 0x140662548: and ecx, r12d
    *(bytes<0>*)<sym> = t218;

    // 0x14066254b: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t219;
    *(uint8_t*)0x7fff001fedfa = t220;
    *(uint8_t*)0x7fff001fedf9 = t221;
    *(uint32_t*)0x7fff001fedf8 = v3286;

    // 0x14066254e: add eax, r14d
    *(bytes<0>*)<sym> = t217;

    // 0x140662558: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t222;
    *(uint8_t*)0x7fff001fedde = t223;
    *(uint8_t*)0x7fff001feddd = t224;
    *(uint8_t*)0x7fff001feddc = t225;
    *(uint8_t*)0x7fff001feddb = t226;
    *(uint8_t*)0x7fff001fedda = t227;
    *(uint8_t*)0x7fff001fedd9 = t228;
    *(uint64_t*)0x7fff001fedd8 = v3312;

    // 0x140662568: cmp ebx, esi
    *(bytes<0>*)<sym> = t229;

    // 0x140662571: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140662578: add eax, edi
    *(bytes<0>*)<sym> = t230;

    // 0x14066258c: and ebx, r12d
    *(bytes<0>*)<sym> = t231;

    // 0x14066258f: and r11d, r12d
    *(bytes<0>*)<sym> = t231;

    // 0x140662592: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t232;
    *(uint8_t*)0x7fff001fed86 = t233;
    *(uint8_t*)0x7fff001fed85 = t234;
    *(uint8_t*)0x7fff001fed84 = t235;
    *(uint8_t*)0x7fff001fed83 = t236;
    *(uint8_t*)0x7fff001fed82 = t237;
    *(uint8_t*)0x7fff001fed81 = t238;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x1406625a0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t239;
    *(uint8_t*)0x7fff001fee16 = t240;
    *(uint8_t*)0x7fff001fee15 = t241;
    *(uint8_t*)0x7fff001fee14 = t242;
    *(uint8_t*)0x7fff001fee13 = t243;
    *(uint8_t*)0x7fff001fee12 = t244;
    *(uint8_t*)0x7fff001fee11 = t245;
    *(uint64_t*)0x7fff001fee10 = v3452;

    // 0x1406625af: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t246;
    *(uint8_t*)0x7fff001fedee = t247;
    *(uint8_t*)0x7fff001feded = t248;
    *(uint8_t*)0x7fff001fedec = t249;
    *(uint8_t*)0x7fff001fedeb = t250;
    *(uint8_t*)0x7fff001fedea = t251;
    *(uint8_t*)0x7fff001fede9 = t252;
    *(uint64_t*)0x7fff001fede8 = v3479;

    // 0x1406625bc: cmp r15d, ebx
    *(bytes<0>*)<sym> = t253;

    // 0x1406625c2: lea esi, [rdi + r14]
    *(bytes<0>*)<sym> = t254;

    // 0x1406625c9: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t255;

    // 0x1406625d3: and r10d, edi
    *(bytes<0>*)<sym> = t256;

    // 0x1406625d6: or r10d, ecx
    *(bytes<0>*)<sym> = t257;

    // 0x1406625db: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406625e9: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406625fb: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t258;

    // 0x1406625fe: add eax, r10d
    *(bytes<0>*)<sym> = t259;

    // 0x14066267b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x5e5554e4a22b63ec;

    // 0x140662693: mov qword ptr [rdx + rdi], r13
    *(uint8_t*)0x7fff001fecd7 = t260;
    *(uint8_t*)0x7fff001fecd6 = t261;
    *(uint8_t*)0x7fff001fecd5 = t262;
    *(uint8_t*)0x7fff001fecd4 = t263;
    *(uint8_t*)0x7fff001fecd3 = t264;
    *(uint8_t*)0x7fff001fecd2 = t265;
    *(uint8_t*)0x7fff001fecd1 = t266;
    *(uint64_t*)0x7fff001fecd0 = v3676;

    // 0x140662742: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3782;

    // 0x140662759: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t267;

    // 0x14066276d: and edx, r12d
    *(bytes<0>*)<sym> = t268;

    // 0x140662770: and r9d, r12d
    *(bytes<0>*)<sym> = t268;

    // 0x14066277d: add r14d, r11d
    *(bytes<0>*)<sym> = t217;

    // 0x140662782: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = t269;

    // 0x14066278b: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140662791: add r14d, esi
    *(bytes<0>*)<sym> = t270;

    // 0x140662797: and ebx, r12d
    *(bytes<0>*)<sym> = t271;

    // 0x1406627a0: and r12d, r14d
    *(bytes<0>*)<sym> = t272;

    // 0x1406627c1: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = t273;

    // 0x1406627c8: add r11d, esi
    *(bytes<0>*)<sym> = t274;

    // 0x1406627ce: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t275;

    // 0x1406627d9: and r10d, esi
    *(bytes<0>*)<sym> = t276;

    // 0x1406627dc: or r10d, r14d
    *(bytes<0>*)<sym> = t277;

    // 0x1406627e1: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406627ee: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406627fc: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t258;

    // 0x1406627ff: add edx, r10d
    *(bytes<0>*)<sym> = t278;

    // 0x140662838: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4200;

    // 0x140662885: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4510;

    // 0x1406628eb: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0xb;
    *(uint8_t*)0x7fff001fed1d = 0x9b;
    *(uint8_t*)0x7fff001fed1c = 0x5c;
    *(uint8_t*)0x7fff001fed1b = 0x85;
    *(uint8_t*)0x7fff001fed1a = 0x95;
    *(uint8_t*)0x7fff001fed19 = 0x7a;
    *(uint64_t*)0x7fff001fed18 = v4642;

    // 0x140662914: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4693;

    // 0x14066295c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4780;

    // 0x1406629a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcb10726e78ac95e9;

    // 0x1406629ad: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4884;

    // 0x1406629c1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4901;

    // 0x140662a50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5058;

    // 0x140662a68: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140662aa8: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140662ab9: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x52;
    *(uint8_t*)0x7fff001fed4e = 0xc4;
    *(uint8_t*)0x7fff001fed4d = 0x82;
    *(uint8_t*)0x7fff001fed4c = 0xfe;
    *(uint8_t*)0x7fff001fed4b = 0x8d;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v4931;

    // 0x140662b2d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5315;

    // 0x140662c29: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5614;

    // 0x140662c75: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf65be263f5ae76fc;

    // 0x140662cad: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5768;

    // 0x140662cbb: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x99;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0xa1;
    *(uint8_t*)0x7fff001fed2c = 0xae;
    *(uint8_t*)0x7fff001fed2b = 0xad;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0xaa;
    *(uint64_t*)0x7fff001fed28 = v5799;

    // 0x140662cc8: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5389;

    // 0x140662ccf: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5627;

    // 0x140662d6a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6010;

    // 0x140662d82: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfc0796ff1a0b21b4;

    // 0x140662d89: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6051;

    // 0x140662dc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x55f5586b80d827a6;

    // 0x140662dcf: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140662e05: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6180;

    // 0x140662e28: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x28ce41e5f2364170;

    // 0x140662e5e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x85;
    *(uint8_t*)0x7fff001fed46 = 0xe8;
    *(uint8_t*)0x7fff001fed45 = 0xf8;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x41;
    *(uint8_t*)0x7fff001fed42 = 0x46;
    *(uint8_t*)0x7fff001fed41 = 0x8c;
    *(uint64_t*)0x7fff001fed40 = v6297;

    // 0x140662ead: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x22;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x6a;
    *(uint8_t*)0x7fff001fedc4 = 0x6;
    *(uint8_t*)0x7fff001fedc3 = 0x6;
    *(uint8_t*)0x7fff001fedc2 = 0xb;
    *(uint8_t*)0x7fff001fedc1 = 0xdf;
    *(uint64_t*)0x7fff001fedc0 = v6400;

    // 0x140662ede: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6452;

    // 0x140662ee9: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6474;

    // 0x140662efe: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6501;

    // 0x140662f3a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6398;

    // 0x140662f4c: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = 0x22;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x6;
    *(uint8_t*)0x7fff001fee43 = 0x6;
    *(uint8_t*)0x7fff001fee42 = 0xb;
    *(uint8_t*)0x7fff001fee41 = 0xdf;
    *(uint64_t*)0x7fff001fee40 = v6408;

    // 0x140662f4f: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0xff;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0xff;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v6614;

    // 0x140662f93: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6719;

    // 0x140662fa2: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6741;

    // 0x140662fc9: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
    *(uint64_t*)0x7fff001fee90 = v6776;

    // 0x14066303b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6690;

    // 0x140663080: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
    *(uint64_t*)0x7fff001feec8 = v6915;

    // 0x1406630f9: mov qword ptr [r8 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7128;

    // 0x140663100: mov qword ptr [r8 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7118;

    // 0x140663156: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t293;
    *(uint8_t*)0x7fff001fef2e = t294;
    *(uint8_t*)0x7fff001fef2d = t295;
    *(uint8_t*)0x7fff001fef2c = t296;
    *(uint8_t*)0x7fff001fef2b = t297;
    *(uint8_t*)0x7fff001fef2a = t298;
    *(uint8_t*)0x7fff001fef29 = t299;
    *(uint64_t*)0x7fff001fef28 = v7222;

    // 0x140663181: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7253;

    // 0x1406631f6: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t300;
    *(uint8_t*)0x7fff001fef3e = t301;
    *(uint8_t*)0x7fff001fef3d = t302;
    *(uint8_t*)0x7fff001fef3c = t303;
    *(uint8_t*)0x7fff001fef3b = t304;
    *(uint8_t*)0x7fff001fef3a = t305;
    *(uint8_t*)0x7fff001fef39 = t306;
    *(uint64_t*)0x7fff001fef38 = v7379;

    // 0x1406632c9: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7536;

    // 0x140663338: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t307;
    *(uint8_t*)0x7fff001fef46 = t308;
    *(uint8_t*)0x7fff001fef45 = t309;
    *(uint8_t*)0x7fff001fef44 = t310;
    *(uint8_t*)0x7fff001fef43 = t311;
    *(uint8_t*)0x7fff001fef42 = t312;
    *(uint8_t*)0x7fff001fef41 = t313;
    *(uint64_t*)0x7fff001fef40 = v7702;

    // 0x140663363: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
    *(uint64_t*)0x7fff001fef60 = v7739;

    // 0x14066337e: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
    *(uint64_t*)0x7fff001fef98 = v7782;

    // 0x1406633bc: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
    *(uint64_t*)0x7fff001fefb0 = v7871;

    // 0x140663454: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb2;
    *(uint8_t*)0x7fff001fefde = 0x45;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0xf1;
    *(uint8_t*)0x7fff001fefdb = 0xce;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v8034;

    // 0x14066346f: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x48;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0x64;
    *(uint8_t*)0x7fff001fefe4 = 0xea;
    *(uint8_t*)0x7fff001fefe3 = 0x8;
    *(uint8_t*)0x7fff001fefe2 = 0x7;
    *(uint8_t*)0x7fff001fefe1 = 0xac;
    *(uint64_t*)0x7fff001fefe0 = v8063;

    // 0x1403ee5da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ee5df;

    // 0x1403ee5e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ee5eb;

    // 0x167a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
