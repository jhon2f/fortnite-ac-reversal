# Devirtualized pseudocode — chain bdll_180409fda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409fda` |
| seed | `0x1dfb5a90b1ea3916` |
| insns_emulated | `4000` |
| expected_insns | `1380` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efab17d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1350 |
| raw mem_writes | 6389 |
| stmts after lifting | 2845 |
| constant-only writes before fold | 1973 |
| constant-only writes after fold  | 1973 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 1200 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x40
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efab17f
```

## CSE common sub-expressions

```
    t1 = (v4067 + v3950)
    t2 = zext<?>(v4103)
    t3 = zext<?>(v4106)
    t4 = (v4065 >> 0x1e)
    t5 = concat(0x0, ((v4143 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v4151)
    t7 = (v4160 << 0x1e)
    t8 = (v4107 | v4162)
    t9 = (v4176 >> 0x3c)
   t10 = concat(extract<63:8>(v4152), ((v4190 == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, (((v4143 == 1) ? 0x1 : 0x0) & ((v4190 == 1) ? 0x1 : 0x0)))
   t12 = concat(0x0, ((((v4143 == 1) ? 0x1 : 0x0) & ((v4190 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4178)))
   t13 = (v4209 & v4169)
   t14 = zext<?>(v4219)
   t15 = (v4220 << 0x3c)
   t16 = (v4211 - v4229)
   t17 = (v4231 + v4222)
   t18 = (v6788 - v6781)
   t19 = (v6798 + v6790)
   t20 = (v8741 + v8749)
   t21 = (v8897 - v8899)
   t22 = (v8934 - v8936)
   t23 = (v9114 * v8936)
   t24 = concat(extract<63:8>(v9256), 0x1)
   t25 = (v10029 * v10027)
   t26 = (v10035 >> 0x20)
   t27 = (v10044 >> 0x3c)
   t28 = (v10037 >> (zext<64>(extract<7:0>(v10046)) & 0x3f))
   t29 = (v10031 ^ v10053)
   t30 = (v10093 * v10027)
   t31 = (v10100 ^ v9867)
   t32 = (v10155 * v10104)
   t33 = (v10172 ^ v10157)
   t34 = zext<?>(v10183)
   t35 = (v10193 * v10104)
   t36 = (v10199 ^ v10195)
   t37 = (((~(v10248) & ~(v10252)) == 1) ? v10201 : v10244)
   t38 = (v10256 * v10104)
   t39 = (v10262 ^ v9867)
   t40 = (v10275 ^ v10258)
   t41 = (v10289 * v10104)
   t42 = (v10295 - v10291)
   t43 = extract<63:56>(v2059)
   t44 = extract<55:48>(v2059)
   t45 = extract<47:40>(v2059)
   t46 = extract<39:32>(v2059)
   t47 = extract<31:24>(v2059)
   t48 = extract<23:16>(v2059)
   t49 = extract<15:8>(v2059)
   t50 = extract<63:56>(v2050)
   t51 = extract<55:48>(v2050)
   t52 = extract<47:40>(v2050)
   t53 = extract<39:32>(v2050)
   t54 = extract<31:24>(v2050)
   t55 = extract<23:16>(v2050)
   t56 = extract<15:8>(v2050)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2049)
   t72 = extract<55:48>(v2049)
   t73 = extract<47:40>(v2049)
   t74 = extract<39:32>(v2049)
   t75 = extract<31:24>(v2049)
   t76 = extract<23:16>(v2049)
   t77 = extract<15:8>(v2049)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2247)
  t100 = extract<55:48>(v2247)
  t101 = extract<47:40>(v2247)
  t102 = extract<39:32>(v2247)
  t103 = extract<31:24>(v2247)
  t104 = extract<23:16>(v2247)
  t105 = extract<15:8>(v2247)
  t106 = extract<63:56>(v2058)
  t107 = extract<55:48>(v2058)
  t108 = extract<47:40>(v2058)
  t109 = extract<39:32>(v2058)
  t110 = extract<31:24>(v2058)
  t111 = extract<23:16>(v2058)
  t112 = extract<15:8>(v2058)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v3987)
  t128 = extract<55:48>(v3987)
  t129 = extract<47:40>(v3987)
  t130 = extract<39:32>(v3987)
  t131 = extract<31:24>(v3987)
  t132 = extract<23:16>(v3987)
  t133 = extract<15:8>(v3987)
  t134 = extract<63:56>(v4013)
  t135 = extract<55:48>(v4013)
  t136 = extract<47:40>(v4013)
  t137 = extract<39:32>(v4013)
  t138 = extract<31:24>(v4013)
  t139 = extract<23:16>(v4013)
  t140 = extract<15:8>(v4013)
  t141 = extract<63:56>(v4026)
  t142 = extract<55:48>(v4026)
  t143 = extract<47:40>(v4026)
  t144 = extract<39:32>(v4026)
  t145 = extract<31:24>(v4026)
  t146 = extract<23:16>(v4026)
  t147 = extract<15:8>(v4026)
  t148 = extract<63:56>(v4039)
  t149 = extract<55:48>(v4039)
  t150 = extract<47:40>(v4039)
  t151 = extract<39:32>(v4039)
  t152 = extract<31:24>(v4039)
  t153 = extract<23:16>(v4039)
  t154 = extract<15:8>(v4039)
  t155 = extract<63:56>(v4052)
  t156 = extract<55:48>(v4052)
  t157 = extract<47:40>(v4052)
  t158 = extract<39:32>(v4052)
  t159 = extract<31:24>(v4052)
  t160 = extract<23:16>(v4052)
  t161 = extract<15:8>(v4052)
  t162 = extract<63:56>(v4084)
  t163 = extract<55:48>(v4084)
  t164 = extract<47:40>(v4084)
  t165 = extract<39:32>(v4084)
  t166 = extract<31:24>(v4084)
  t167 = extract<23:16>(v4084)
  t168 = extract<15:8>(v4084)
  t169 = extract<31:0>((0x18 + v4065))
  t170 = (v4103 & 0x3fffffff)
  t171 = extract<63:56>(v4065)
  t172 = extract<55:48>(v4065)
  t173 = extract<47:40>(v4065)
  t174 = extract<39:32>(v4065)
  t175 = extract<31:24>(v4065)
  t176 = extract<23:16>(v4065)
  t177 = extract<15:8>(v4065)
  t178 = (v4106 - 0x18)
  t179 = (extract<31:0>(v4127) + extract<31:0>(v4149))
  t180 = (v4151 & 0x3fffffff)
  t181 = ((((v4143 == 1) ? 0x1 : 0x0) & ((v4190 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4178))
  t182 = zext<?>(v4218)
  t183 = extract<63:56>(v8915)
  t184 = extract<55:48>(v8915)
  t185 = extract<47:40>(v8915)
  t186 = extract<39:32>(v8915)
  t187 = extract<31:24>(v8915)
  t188 = extract<23:16>(v8915)
  t189 = extract<15:8>(v8915)
  t190 = extract<63:56>(v9256)
  t191 = extract<55:48>(v9256)
  t192 = extract<47:40>(v9256)
  t193 = extract<39:32>(v9256)
  t194 = extract<31:24>(v9256)
  t195 = extract<23:16>(v9256)
  t196 = extract<15:8>(v9256)
  t197 = extract<63:56>(v9088)
  t198 = extract<55:48>(v9088)
  t199 = extract<47:40>(v9088)
  t200 = extract<39:32>(v9088)
  t201 = extract<31:24>(v9088)
  t202 = extract<23:16>(v9088)
  t203 = extract<15:8>(v9088)
  t204 = extract<63:56>(v9138)
  t205 = extract<55:48>(v9138)
  t206 = extract<47:40>(v9138)
  t207 = extract<39:32>(v9138)
  t208 = extract<31:24>(v9138)
  t209 = extract<23:16>(v9138)
  t210 = extract<15:8>(v9138)
  t211 = extract<63:56>(v9607)
  t212 = extract<55:48>(v9607)
  t213 = extract<47:40>(v9607)
  t214 = extract<39:32>(v9607)
  t215 = extract<31:24>(v9607)
  t216 = extract<23:16>(v9607)
  t217 = extract<15:8>(v9607)
  t218 = extract<63:56>(v9861)
  t219 = extract<55:48>(v9861)
  t220 = extract<47:40>(v9861)
  t221 = extract<39:32>(v9861)
  t222 = extract<31:24>(v9861)
  t223 = extract<23:16>(v9861)
  t224 = extract<15:8>(v9861)
  t225 = extract<63:56>(v9865)
  t226 = extract<55:48>(v9865)
  t227 = extract<47:40>(v9865)
  t228 = extract<39:32>(v9865)
  t229 = extract<31:24>(v9865)
  t230 = extract<23:16>(v9865)
  t231 = extract<15:8>(v9865)
  t232 = extract<63:56>(v9885)
  t233 = extract<55:48>(v9885)
  t234 = extract<47:40>(v9885)
  t235 = extract<39:32>(v9885)
  t236 = extract<31:24>(v9885)
  t237 = extract<23:16>(v9885)
  t238 = extract<15:8>(v9885)
  t239 = extract<63:56>(v9881)
  t240 = extract<55:48>(v9881)
  t241 = extract<47:40>(v9881)
  t242 = extract<39:32>(v9881)
  t243 = extract<31:24>(v9881)
  t244 = extract<23:16>(v9881)
  t245 = extract<15:8>(v9881)
  t246 = extract<63:56>(v9839)
  t247 = extract<55:48>(v9839)
  t248 = extract<47:40>(v9839)
  t249 = extract<39:32>(v9839)
  t250 = extract<31:24>(v9839)
  t251 = extract<23:16>(v9839)
  t252 = extract<15:8>(v9839)
  t253 = extract<63:56>(v9895)
  t254 = extract<55:48>(v9895)
  t255 = extract<47:40>(v9895)
  t256 = extract<39:32>(v9895)
  t257 = extract<31:24>(v9895)
  t258 = extract<23:16>(v9895)
  t259 = extract<15:8>(v9895)
  t260 = extract<63:56>(v9873)
  t261 = extract<55:48>(v9873)
  t262 = extract<47:40>(v9873)
  t263 = extract<39:32>(v9873)
  t264 = extract<31:24>(v9873)
  t265 = extract<23:16>(v9873)
  t266 = extract<15:8>(v9873)
  t267 = extract<63:56>(v10023)
  t268 = extract<55:48>(v10023)
  t269 = extract<47:40>(v10023)
  t270 = extract<39:32>(v10023)
  t271 = extract<31:24>(v10023)
  t272 = extract<23:16>(v10023)
  t273 = extract<15:8>(v10023)
  t274 = extract<31:0>(v10174)
  t275 = -(v10210)
  t276 = extract<63:56>(v9867)
  t277 = extract<55:48>(v9867)
  t278 = extract<47:40>(v9867)
  t279 = extract<39:32>(v9867)
  t280 = extract<31:24>(v9867)
  t281 = extract<23:16>(v9867)
  t282 = extract<15:8>(v9867)
  t283 = extract<7:0>(v10291)
  t284 = (0x2 * extract<7:0>(v10291))
  t285 = (0x3 * extract<7:0>(v10291))
  t286 = (0x4 * extract<7:0>(v10291))
  t287 = (0x5 * extract<7:0>(v10291))
  t288 = (0x6 * extract<7:0>(v10291))
  t289 = (0x7 * extract<7:0>(v10291))
  t290 = (0x8 * extract<7:0>(v10291))
  t291 = (0x9 * extract<7:0>(v10291))
  t292 = (0xa * extract<7:0>(v10291))
  t293 = (0xb * extract<7:0>(v10291))
  t294 = (0xc * extract<7:0>(v10291))
  t295 = (0xd * extract<7:0>(v10291))
  t296 = (0xe * extract<7:0>(v10291))
  t297 = (0xf * extract<7:0>(v10291))
  t298 = (0x10 * extract<7:0>(v10291))
  t299 = (0x11 * extract<7:0>(v10291))
  t300 = (0x12 * extract<7:0>(v10291))
  t301 = (0x13 * extract<7:0>(v10291))
  t302 = (0x14 * extract<7:0>(v10291))
  t303 = (0x15 * extract<7:0>(v10291))
  t304 = (0x16 * extract<7:0>(v10291))
  t305 = (0x17 * extract<7:0>(v10291))
  t306 = (0x18 * extract<7:0>(v10291))
  t307 = (0x19 * extract<7:0>(v10291))
  t308 = (0x1a * extract<7:0>(v10291))
  t309 = (0x1b * extract<7:0>(v10291))
  t310 = (0x1c * extract<7:0>(v10291))
  t311 = (0x1d * extract<7:0>(v10291))
  t312 = (0x1e * extract<7:0>(v10291))
  t313 = (0x1f * extract<7:0>(v10291))
  t314 = (0x20 * extract<7:0>(v10291))
  t315 = (0x21 * extract<7:0>(v10291))
  t316 = (0x22 * extract<7:0>(v10291))
  t317 = (0x23 * extract<7:0>(v10291))
  t318 = (0x24 * extract<7:0>(v10291))
  t319 = (0x25 * extract<7:0>(v10291))
  t320 = (0x26 * extract<7:0>(v10291))
  t321 = (0x27 * extract<7:0>(v10291))
  t322 = (0x28 * extract<7:0>(v10291))
  t323 = (0x29 * extract<7:0>(v10291))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d62683: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18160f344: mov rbp, rsp
    rbp = v2770;

    // 0x18160f34e: mov r13, r12
    r13 = v2673;

    // 0x18160f351: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18160f359: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18160f361: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18160f3c1: mov rdi, rcx
    rdi = v2798;

    // 0x18160f3d0: or rax, rdx
    rax = v2840;

    // 0x18160f3f8: add r8, rdx
    r8 = v2960;

    // 0x18160f411: mov r14, rsi
    r14 = v2796;

    // 0x18160f429: mov r11, rdx
    r11 = v2995;

    // 0x18160f433: mov rax, rsi
    rax = v2796;

    // 0x18160f443: mov r9, rdx
    r9 = v3062;

    // 0x18160f488: or rcx, r10
    rcx = v3177;

    // 0x18160f492: mov rsi, r14
    rsi = v2993;

    // 0x18160f4cf: or rax, r10
    rax = v3288;

    // 0x18160f4d2: mov r11, rax
    r11 = v3295;

    // 0x18160f4f5: mov rax, r11
    rax = v3352;

    // 0x18160f519: mov r14, r11
    r14 = v3352;

    // 0x18160f51c: xor r14, rax
    r14 = v3390;

    // 0x18160f523: mov rcx, r14
    rcx = v3401;

    // 0x18160f52a: mov r15, r14
    r15 = v3401;

    // 0x18160f53e: mov r12, r11
    r12 = v3352;

    // 0x18160f541: xor r12, r9
    r12 = v3430;

    // 0x18160f548: mov rcx, r12
    rcx = v3441;

    // 0x18160f54f: mov rbx, r12
    rbx = v3441;

    // 0x18160f556: shr rbx, cl
    rbx = v3456;

    // 0x18160f581: mov r9, r11
    r9 = v3352;

    // 0x18160f584: xor r9, rax
    r9 = v3508;

    // 0x18160f58b: mov rcx, r9
    rcx = v3519;

    // 0x18160f592: mov r15, r9
    r15 = v3519;

    // 0x18160f5bd: mov r15, r11
    r15 = v3352;

    // 0x18160f5c0: xor r15, r9
    r15 = v3575;

    // 0x18160f5c7: mov rcx, r15
    rcx = v3586;

    // 0x18160f5ce: mov r12, r15
    r12 = v3586;

    // 0x18160f606: mov rbx, r11
    rbx = v3352;

    // 0x18160f60d: mov r15, r11
    r15 = v3352;

    // 0x18160f695: imul rcx, r10
    rcx = v3382;

    // 0x18160f6b5: mov rdi, rdx
    rdi = v3942;

    // 0x18160f6c6: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x18160f6ce: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x18160f6d6: mov rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x18160f6e1: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x18160f6ec: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x18160f6fa: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x18160f708: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x18160f716: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x18160f71d: mov rdx, qword ptr [r13 + 0x78]
    rdx = v2048;

    // 0x18160f736: add rdx, rdi
    rdx = t1;

    // 0x18160f740: lea edx, [rcx + 0x18]
    rdx = t2;

    // 0x18160f743: and edx, 0x3fffffff
    rdx = t3;

    // 0x18160f749: mov rsi, rcx
    rsi = v4065;

    // 0x18160f753: shr rcx, 0x1e
    rcx = t4;

    // 0x18160f75c: setb al
    rax = t5;

    // 0x18160f75f: add ecx, eax
    rcx = t6;

    // 0x18160f761: mov r8, rcx
    r8 = v4152;

    // 0x18160f764: shl r8, 0x1e
    r8 = t7;

    // 0x18160f768: or rdx, r8
    rdx = t8;

    // 0x18160f76b: mov r8, rsi
    r8 = v4114;

    // 0x18160f76e: shr r8, 0x3c
    r8 = t9;

    // 0x18160f778: sete cl
    rcx = t10;

    // 0x18160f77b: and al, cl
    rax = t11;

    // 0x18160f77d: add al, r8b
    rax = t12;

    // 0x18160f78a: and rcx, rdx
    rcx = t13;

    // 0x18160f78d: movzx eax, al
    rax = t14;

    // 0x18160f790: shl rax, 0x3c
    rax = t15;

    // 0x18160f79b: sub rcx, r13
    rcx = t16;

    // 0x18160f79e: add rcx, rax
    rcx = t17;

    // 0x18160f7ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2893;

    // 0x18160f7b2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x18160f7b6: mov r9, rdx
    r9 = v4258;

    // 0x18160f813: imul r8, qword ptr [rbp - 0x20]
    r8 = v4280;

    // 0x18160f858: mov r11, rsi
    r11 = v4329;

    // 0x18160f85b: xor r11, r13
    r11 = v4478;

    // 0x18160f862: mov rcx, r11
    rcx = v4489;

    // 0x18160f869: mov rax, r11
    rax = v4489;

    // 0x18160f87d: mov r12, rsi
    r12 = v4329;

    // 0x18160f880: xor r12, rdi
    r12 = v4518;

    // 0x18160f887: mov rcx, r12
    rcx = v4529;

    // 0x18160f88e: mov rdx, r12
    rdx = v4529;

    // 0x18160f8c0: mov rdi, rsi
    rdi = v4329;

    // 0x18160f8c7: xor rsi, rax
    rsi = v4596;

    // 0x18160f8ce: mov rcx, rsi
    rcx = v4618;

    // 0x18160f8d5: mov r11, rsi
    r11 = v4618;

    // 0x18160f900: mov r11, rdi
    r11 = v4598;

    // 0x18160f903: xor r11, rsi
    r11 = v4674;

    // 0x18160f90a: mov rcx, r11
    rcx = v4685;

    // 0x18160f911: mov r12, r11
    r12 = v4685;

    // 0x18160f966: imul rbx, rax
    rbx = v4317;

    // 0x18160f96d: mov r9, rdx
    r9 = v4837;

    // 0x18160f97a: mov r12, qword ptr [rbp - 0x28]
    r12 = v2893;

    // 0x18160f995: mov rcx, rdx
    rcx = v4860;

    // 0x18160f998: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x18160f9b9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2840;

    // 0x18160f9ce: add rcx, rax
    rcx = v4935;

    // 0x18160f9e2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3295;

    // 0x18160f9e6: mov rsi, r8
    rsi = v4964;

    // 0x18160f9e9: xor rsi, rax
    rsi = v4962;

    // 0x18160f9f0: mov rcx, rsi
    rcx = v4975;

    // 0x18160f9f7: mov rdx, rsi
    rdx = v4975;

    // 0x18160fa0e: mov rdi, r8
    rdi = v4964;

    // 0x18160fa11: mov r11, r8
    r11 = v4964;

    // 0x18160fa14: xor rdi, rsi
    rdi = v5011;

    // 0x18160fa1b: mov rcx, rdi
    rcx = v5024;

    // 0x18160fa22: mov r8, rdi
    r8 = v5024;

    // 0x18160fa37: mov r10, r8
    r10 = v5064;

    // 0x18160fa44: mov rsi, r11
    rsi = v5015;

    // 0x18160fa47: xor rsi, rax
    rsi = v5070;

    // 0x18160fa4e: mov rcx, rsi
    rcx = v5081;

    // 0x18160fa55: mov rdi, rsi
    rdi = v5081;

    // 0x18160fa80: mov rsi, r11
    rsi = v5015;

    // 0x18160fa83: xor rsi, rax
    rsi = v5137;

    // 0x18160fa8a: mov rcx, rsi
    rcx = v5148;

    // 0x18160fa91: mov rdi, rsi
    rdi = v5148;

    // 0x18160fad6: or rcx, r8
    rcx = v5130;

    // 0x18160fae6: mov r8, r11
    r8 = v5015;

    // 0x18160fae9: xor r8, rdi
    r8 = v5263;

    // 0x18160faf0: mov rcx, r8
    rcx = v5274;

    // 0x18160faf7: mov r10, r8
    r10 = v5274;

    // 0x18160fb22: mov r14, rcx
    r14 = v5335;

    // 0x18160fb33: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2993;

    // 0x18160fb3a: mov r8, r11
    r8 = v5357;

    // 0x18160fb3d: xor r8, rax
    r8 = v5355;

    // 0x18160fb44: mov rcx, r8
    rcx = v5368;

    // 0x18160fb4b: mov rdx, r8
    rdx = v5368;

    // 0x18160fb5f: mov r10, r11
    r10 = v5357;

    // 0x18160fb62: mov r9, r11
    r9 = v5357;

    // 0x18160fb65: xor r10, rdi
    r10 = v5397;

    // 0x18160fb6c: mov rcx, r10
    rcx = v5410;

    // 0x18160fb73: mov r11, r10
    r11 = v5410;

    // 0x18160fba5: mov r8, r9
    r8 = v5401;

    // 0x18160fba8: xor r8, rax
    r8 = v5477;

    // 0x18160fbaf: mov rcx, r8
    rcx = v5488;

    // 0x18160fbb6: mov r10, r8
    r10 = v5488;

    // 0x18160fbd7: imul rsi, r14
    rsi = v5239;

    // 0x18160fbed: mov r8, r9
    r8 = v5401;

    // 0x18160fbf0: xor r8, rdi
    r8 = v5564;

    // 0x18160fbf7: mov rcx, r8
    rcx = v5575;

    // 0x18160fbfe: mov r10, r8
    r10 = v5575;

    // 0x18160fc29: mov r10, rcx
    r10 = v5636;

    // 0x18160fc3d: mov rdi, r9
    rdi = v5401;

    // 0x18160fc40: xor rdi, rax
    rdi = v5656;

    // 0x18160fc47: mov rcx, rdi
    rcx = v5667;

    // 0x18160fc4e: mov r8, rdi
    r8 = v5667;

    // 0x18160fc76: add rdx, rsi
    rdx = v5544;

    // 0x18160fc83: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4071;

    // 0x18160fc8a: mov r10, r8
    r10 = v5746;

    // 0x18160fc8d: xor r10, rsi
    r10 = v5744;

    // 0x18160fc94: mov rcx, r10
    rcx = v5757;

    // 0x18160fc9b: mov rax, r10
    rax = v5757;

    // 0x18160fcaf: mov r11, r8
    r11 = v5746;

    // 0x18160fcb2: mov r9, r8
    r9 = v5746;

    // 0x18160fcb5: xor r11, rdi
    r11 = v5786;

    // 0x18160fcbc: mov rcx, r11
    rcx = v5799;

    // 0x18160fcc3: mov r8, r11
    r8 = v5799;

    // 0x18160fcf5: mov rsi, r9
    rsi = v5790;

    // 0x18160fcf8: xor rsi, rax
    rsi = v5866;

    // 0x18160fcff: mov rcx, rsi
    rcx = v5877;

    // 0x18160fd06: mov rdi, rsi
    rdi = v5877;

    // 0x18160fd2a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2870;

    // 0x18160fd44: imul r13, rcx
    r13 = v5957;

    // 0x18160fd58: mov r10, r9
    r10 = v5790;

    // 0x18160fd5b: xor r10, rdi
    r10 = v5978;

    // 0x18160fd62: mov rcx, r10
    rcx = v5989;

    // 0x18160fd69: mov r11, r10
    r11 = v5989;

    // 0x18160fd7a: mov rdi, rsi
    rdi = v5935;

    // 0x18160fd95: mov rsi, rcx
    rsi = v6062;

    // 0x18160fda6: mov r10, r9
    r10 = v5790;

    // 0x18160fda9: xor r10, rdi
    r10 = v6068;

    // 0x18160fdb0: mov rcx, r10
    rcx = v6079;

    // 0x18160fdb7: mov r11, r10
    r11 = v6079;

    // 0x18160fddb: mov r10, r11
    r10 = v6137;

    // 0x18160fdee: mov r9, qword ptr [rbp - 0x60]
    r9 = v4329;

    // 0x18160fdf2: mov r11, r9
    r11 = v6175;

    // 0x18160fdf5: xor r11, rax
    r11 = v6173;

    // 0x18160fdfc: mov rcx, r11
    rcx = v6186;

    // 0x18160fe03: mov r8, r11
    r8 = v6186;

    // 0x18160fe2b: mov r10, r9
    r10 = v6175;

    // 0x18160fe2e: xor r10, rax
    r10 = v6236;

    // 0x18160fe35: mov rcx, r10
    rcx = v6247;

    // 0x18160fe3c: mov r11, r10
    r11 = v6247;

    // 0x18160fe67: mov r10, r9
    r10 = v6175;

    // 0x18160fe6a: xor r10, rax
    r10 = v6303;

    // 0x18160fe71: mov rcx, r10
    rcx = v6314;

    // 0x18160fe78: mov r11, r10
    r11 = v6314;

    // 0x18160fe99: mov rcx, rax
    rcx = v6363;

    // 0x18160fea3: mov r11, rbx
    r11 = v4927;

    // 0x18160fea9: lea r10, [rdi + r13]
    r10 = v5965;

    // 0x18160fee3: mov r15, r9
    r15 = v6175;

    // 0x18160fee6: xor r15, rsi
    r15 = v6438;

    // 0x18160feed: mov rcx, r15
    rcx = v6449;

    // 0x18160fef4: mov r12, r15
    r12 = v6449;

    // 0x18160ff2c: mov rsi, rcx
    rsi = v6529;

    // 0x18160ff39: xor r9, rax
    r9 = v6538;

    // 0x18160ff40: mov rcx, r9
    rcx = v6547;

    // 0x18160ff47: mov r15, r9
    r15 = v6547;

    // 0x18160ff62: mov rax, r15
    rax = v6587;

    // 0x18160ff6b: sub rax, rdi
    rax = v6615;

    // 0x18160ff6e: sub rax, rbx
    rax = v6623;

    // 0x18160ff7e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4820;

    // 0x18160ff90: add r14, rbx
    r14 = v6389;

    // 0x18160ff93: add r14, rcx
    r14 = v6673;

    // 0x18160ffaa: add rdx, rbx
    rdx = v6707;

    // 0x18160ffad: add rdx, rcx
    rdx = v6715;

    // 0x18160ffc5: mov rdi, rdx
    rdi = v6741;

    // 0x18160ffcc: add rcx, rax
    rcx = v6733;

    // 0x18160ffe1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3987;

    // 0x18160ffe5: sub rcx, rax
    rcx = t18;

    // 0x18160fff2: add rdx, rcx
    rdx = t19;

    // 0x18160fffe: or r8, qword ptr [rbp - 0x58]
    r8 = v2897;

    // 0x18161000f: mov r9, rcx
    r9 = v6826;

    // 0x181610012: or rsi, qword ptr [rbp - 0x98]
    rsi = v6401;

    // 0x181610020: or r8, qword ptr [rbp - 0x90]
    r8 = v6108;

    // 0x181610027: or r8, rsi
    r8 = v6836;

    // 0x18161002a: or r8, rdi
    r8 = v6747;

    // 0x181610042: mov r8, qword ptr [rbp - 0x30]
    r8 = v3295;

    // 0x181610046: mov rsi, r8
    rsi = v6892;

    // 0x181610049: xor rsi, rax
    rsi = v6890;

    // 0x181610050: mov rcx, rsi
    rcx = v6903;

    // 0x181610057: mov r10, rsi
    r10 = v6903;

    // 0x181610061: add r9, rdx
    r9 = v6834;

    // 0x181610075: xor r8, rdx
    r8 = v6951;

    // 0x18161007c: mov rcx, r8
    rcx = v6960;

    // 0x181610083: mov rdi, r8
    rdi = v6960;

    // 0x18161009b: mov rax, rdi
    rax = v7007;

    // 0x1816100a4: mov rbx, r10
    rbx = v7020;

    // 0x1816100f1: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2995;

    // 0x181610152: mov r11, rcx
    r11 = v7103;

    // 0x18161015f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3069;

    // 0x1816101dc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7252;

    // 0x1816101e0: mov r8, qword ptr [rbp - 0x50]
    r8 = v7269;

    // 0x181610211: or r15, r9
    r15 = v7536;

    // 0x181610232: mov rax, qword ptr [rbp - 0x18]
    rax = v7060;

    // 0x181610289: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7320;

    // 0x1816102e8: mov rax, qword ptr [rbp - 0x130]
    rax = v4371;

    // 0x1816102ef: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4943;

    // 0x1816102f6: mov r11, qword ptr [rbp - 0x100]
    r11 = v5204;

    // 0x181610322: or rsi, r10
    rsi = v7992;

    // 0x181610325: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7198;

    // 0x18161032f: mov rax, rsi
    rax = v8008;

    // 0x181610332: mov r12, qword ptr [rbp - 0xd8]
    r12 = v7031;

    // 0x181610356: mov r9, rdx
    r9 = v8039;

    // 0x18161035d: mov rax, rsi
    rax = v8008;

    // 0x181610384: mov rdi, rdx
    rdi = v8039;

    // 0x1816103ec: or rcx, rdi
    rcx = v8094;

    // 0x181610403: or rax, rcx
    rax = v8329;

    // 0x181610410: mov r10, rax
    r10 = v8345;

    // 0x18161041a: mov rcx, r10
    rcx = v8363;

    // 0x181610421: mov rdi, r10
    rdi = v8363;

    // 0x181610438: mov r14, rax
    r14 = v8345;

    // 0x181610442: mov rcx, r14
    rcx = v8410;

    // 0x181610449: mov r10, r14
    r10 = v8410;

    // 0x18161046b: mov r11, rax
    r11 = v8345;

    // 0x181610475: mov rcx, r11
    rcx = v8472;

    // 0x18161047c: mov r14, r11
    r14 = v8472;

    // 0x1816104be: mov rcx, rax
    rcx = v8553;

    // 0x1816104c5: mov r11, rax
    r11 = v8553;

    // 0x181610509: imul rax, r8
    rax = v8029;

    // 0x181610528: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3942;

    // 0x181610535: add rsi, qword ptr [rbp - 0xa0]
    rsi = v8707;

    // 0x18161053c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5335;

    // 0x181610544: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4084;

    // 0x18161054b: sub rdi, rax
    rdi = v8739;

    // 0x181610558: add rdi, rcx
    rdi = t20;

    // 0x18161055b: mov rdx, rdi
    rdx = v8751;

    // 0x18161055e: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5636;

    // 0x181610569: sub rsi, rax
    rsi = v8725;

    // 0x18161056c: sub rsi, rdx
    rsi = v8767;

    // 0x181610572: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5937;

    // 0x18161057d: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6836;

    // 0x181610584: mov rcx, r12
    rcx = v8797;

    // 0x181610587: mov r14, qword ptr [rbp - 0x90]
    r14 = v6108;

    // 0x18161058e: or rcx, r14
    rcx = v8801;

    // 0x181610591: mov r13, qword ptr [rbp - 0x60]
    r13 = v6741;

    // 0x181610595: or rcx, r13
    rcx = v8810;

    // 0x181610598: sub rdi, rdx
    rdi = v8751;

    // 0x18161059b: sub rdi, rsi
    rdi = v8819;

    // 0x1816105a2: mov r8, qword ptr [rbp - 0x168]
    r8 = v3917;

    // 0x1816105be: add rcx, rax
    rcx = v8851;

    // 0x1816105c1: add rcx, rdx
    rcx = v8855;

    // 0x1816105c4: add rcx, rsi
    rcx = v8863;

    // 0x1816105d4: add rax, rdi
    rax = v8835;

    // 0x1816105d7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4013;

    // 0x1816105db: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4039;

    // 0x1816105e2: sub rsi, rcx
    rsi = t21;

    // 0x1816105e5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6868;

    // 0x1816105f0: add rsi, rcx
    rsi = v8899;

    // 0x1816105f7: mov r15, qword ptr [rbp - 0x188]
    r15 = v4026;

    // 0x1816105fe: mov r8, qword ptr [rbp - 0x180]
    r8 = v4052;

    // 0x181610605: sub r15, r8
    r15 = t22;

    // 0x18161061a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2993;

    // 0x181610631: mov rdi, r9
    rdi = v8733;

    // 0x181610634: or rdi, r10
    rdi = v8979;

    // 0x181610637: imul rdi, rcx
    rdi = v8971;

    // 0x18161063e: mov r9, qword ptr [rbp - 0x138]
    r9 = v4890;

    // 0x181610655: imul rsi, r11
    rsi = v9012;

    // 0x18161065f: mov rdi, rcx
    rdi = v9032;

    // 0x181610666: mov r9, qword ptr [rbp - 0x140]
    r9 = v4860;

    // 0x181610673: sub r9, rdi
    r9 = v9056;

    // 0x181610676: mov r10, r9
    r10 = v9064;

    // 0x18161068a: add r15, r8
    r15 = v8936;

    // 0x18161069f: add r11, r8
    r11 = v8936;

    // 0x1816106ac: imul rbx, r8
    rbx = t23;

    // 0x1816106be: add r8, rbx
    r8 = v9116;

    // 0x1816106c5: add r8, r11
    r8 = v9106;

    // 0x1816106cb: sub rcx, rdi
    rcx = v9032;

    // 0x1816106ce: add rsi, rdi
    rsi = v9146;

    // 0x1816106d1: sub rcx, r9
    rcx = v9154;

    // 0x1816106d4: add rsi, r9
    rsi = v9162;

    // 0x1816106e8: add rdx, rcx
    rdx = v9188;

    // 0x1816106eb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6505;

    // 0x1816106f9: mov r12, qword ptr [rbp - 0x190]
    r12 = v2792;

    // 0x181610700: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6760;

    // 0x181610708: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6932;

    // 0x181610719: mov rax, qword ptr [rbp - 0x78]
    rax = v8915;

    // 0x18161073d: setne al
    rax = t24;

    // 0x18161074a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3974;

    // 0x181610751: mov r13, qword ptr [rbp - 0x38]
    r13 = v5335;

    // 0x181610755: imul rcx, r13
    rcx = v9308;

    // 0x181610759: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6137;

    // 0x181610770: mov r11, r14
    r11 = v8801;

    // 0x181610777: add r8, rcx
    r8 = v9318;

    // 0x18161078f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6401;

    // 0x18161079a: add r8, rcx
    r8 = v9348;

    // 0x18161079d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6587;

    // 0x1816107b4: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6536;

    // 0x1816107bf: add r8, rsi
    r8 = v9385;

    // 0x1816107d9: imul r15, r13
    r15 = v9437;

    // 0x1816107f2: sub r15, r8
    r15 = v9439;

    // 0x181610802: imul r9, qword ptr [rbp - 0xa8]
    r9 = v9467;

    // 0x18161081e: sub r15, r10
    r15 = v9479;

    // 0x181610832: mov rdx, rbx
    rdx = v9379;

    // 0x181610835: sub r15, r11
    r15 = v9501;

    // 0x181610849: sub r15, rbx
    r15 = v9525;

    // 0x181610859: or al, byte ptr [rbp - 1]
    rax = t24;

    // 0x18161085c: mov r15, qword ptr [rbp - 0x60]
    r15 = v6741;

    // 0x181610879: imul r15, rax
    r15 = v9591;

    // 0x18161088a: imul rax, qword ptr [rbp - 0x198]
    rax = v4065;

    // 0x18161089a: add rcx, qword ptr [rbp - 0x28]
    rcx = v9356;

    // 0x18161089e: add rcx, rsi
    rcx = v9622;

    // 0x1816108ae: add rax, rdi
    rax = v9640;

    // 0x1816108c3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3974;

    // 0x1816108d8: add rcx, rax
    rcx = v9683;

    // 0x181610909: imul rax, r13
    rax = v9733;

    // 0x181610914: add r8, rax
    r8 = v9739;

    // 0x18161091a: add r8, r10
    r8 = v9755;

    // 0x18161091d: add r8, r11
    r8 = v9763;

    // 0x181610920: add r8, rbx
    r8 = v9771;

    // 0x181610923: add r8, r14
    r8 = v9779;

    // 0x18161093e: pop rbp
    rbp = v2057;

    // 0x180392040: mov rsp, r12
    rsp = v9217;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9232;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8889;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9256;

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
    r9 = v9088;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9138;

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
    rax = v9200;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9607;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v9845;

    // 0x18006d4e7: mov r12, rdx
    r12 = v9855;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v9853;

    // 0x18006d4f7: mov rdi, r9
    rdi = v9867;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t25;

    // 0x18006d4fe: mov r8, rdi
    r8 = v10031;

    // 0x18006d501: shr r8, 0x20
    r8 = t26;

    // 0x18006d505: mov rcx, rdi
    rcx = v10031;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t27;

    // 0x18006d50c: shr r8, cl
    r8 = t28;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v7928;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v10072;

    // 0x18006d52d: sub rcx, r15
    rcx = v10074;

    // 0x18006d539: xor rdi, r8
    rdi = t29;

    // 0x18006d53c: imul rdi, rdx
    rdi = t30;

    // 0x18006d540: xor rdi, r9
    rdi = t31;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v10070;

    // 0x18006d54f: sub rcx, r12
    rcx = v10124;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v10021;

    // 0x18006d55b: sub rax, r12
    rax = v10072;

    // 0x18006d568: imul rcx, rdi
    rcx = t32;

    // 0x18006d57b: xor r13, rcx
    r13 = t33;

    // 0x18006d57e: mov rbp, rax
    rbp = v10147;

    // 0x18006d581: mov ecx, r13d
    rcx = t34;

    // 0x18006d591: imul rcx, rdi
    rcx = t35;

    // 0x18006d59f: xor rdx, rcx
    rdx = t36;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v10201;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v10208;

    // 0x18006d5a8: add rbp, rax
    rbp = v10147;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = v10145;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t37;

    // 0x18006d5c8: imul rax, rdi
    rax = t38;

    // 0x18006d5db: xor rcx, r9
    rcx = t39;

    // 0x18006d5de: xor rcx, rax
    rcx = t40;

    // 0x18006d5eb: imul rax, rdi
    rax = t41;

    // 0x18006d5f6: sub r8, rax
    r8 = t42;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v10254;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t43;
    *(uint8_t*)0x7fff001fee4e = t44;
    *(uint8_t*)0x7fff001fee4d = t45;
    *(uint8_t*)0x7fff001fee4c = t46;
    *(uint8_t*)0x7fff001fee4b = t47;
    *(uint8_t*)0x7fff001fee4a = t48;
    *(uint8_t*)0x7fff001fee49 = t49;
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
    *(uint8_t*)0x7fff001fee7f = t50;
    *(uint8_t*)0x7fff001fee7e = t51;
    *(uint8_t*)0x7fff001fee7d = t52;
    *(uint8_t*)0x7fff001fee7c = t53;
    *(uint8_t*)0x7fff001fee7b = t54;
    *(uint8_t*)0x7fff001fee7a = t55;
    *(uint8_t*)0x7fff001fee79 = t56;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001feebf = t64;
    *(uint8_t*)0x7fff001feebe = t65;
    *(uint8_t*)0x7fff001feebd = t66;
    *(uint8_t*)0x7fff001feebc = t67;
    *(uint8_t*)0x7fff001feebb = t68;
    *(uint8_t*)0x7fff001feeba = t69;
    *(uint8_t*)0x7fff001feeb9 = t70;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t71;
    *(uint8_t*)0x7fff001feec6 = t72;
    *(uint8_t*)0x7fff001feec5 = t73;
    *(uint8_t*)0x7fff001feec4 = t74;
    *(uint8_t*)0x7fff001feec3 = t75;
    *(uint8_t*)0x7fff001feec2 = t76;
    *(uint8_t*)0x7fff001feec1 = t77;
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
    *(uint8_t*)0x7fff001feee7 = t78;
    *(uint8_t*)0x7fff001feee6 = t79;
    *(uint8_t*)0x7fff001feee5 = t80;
    *(uint8_t*)0x7fff001feee4 = t81;
    *(uint8_t*)0x7fff001feee3 = t82;
    *(uint8_t*)0x7fff001feee2 = t83;
    *(uint8_t*)0x7fff001feee1 = t84;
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
    *(uint8_t*)0x7fff001feeff = t85;
    *(uint8_t*)0x7fff001feefe = t86;
    *(uint8_t*)0x7fff001feefd = t87;
    *(uint8_t*)0x7fff001feefc = t88;
    *(uint8_t*)0x7fff001feefb = t89;
    *(uint8_t*)0x7fff001feefa = t90;
    *(uint8_t*)0x7fff001feef9 = t91;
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
    *(uint8_t*)0x7fff001fef0f = t92;
    *(uint8_t*)0x7fff001fef0e = t93;
    *(uint8_t*)0x7fff001fef0d = t94;
    *(uint8_t*)0x7fff001fef0c = t95;
    *(uint8_t*)0x7fff001fef0b = t96;
    *(uint8_t*)0x7fff001fef0a = t97;
    *(uint8_t*)0x7fff001fef09 = t98;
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
    *(uint8_t*)0x7fff001fef37 = t99;
    *(uint8_t*)0x7fff001fef36 = t100;
    *(uint8_t*)0x7fff001fef35 = t101;
    *(uint8_t*)0x7fff001fef34 = t102;
    *(uint8_t*)0x7fff001fef33 = t103;
    *(uint8_t*)0x7fff001fef32 = t104;
    *(uint8_t*)0x7fff001fef31 = t105;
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
    *(uint8_t*)0x7fff001fef67 = t106;
    *(uint8_t*)0x7fff001fef66 = t107;
    *(uint8_t*)0x7fff001fef65 = t108;
    *(uint8_t*)0x7fff001fef64 = t109;
    *(uint8_t*)0x7fff001fef63 = t110;
    *(uint8_t*)0x7fff001fef62 = t111;
    *(uint8_t*)0x7fff001fef61 = t112;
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
    *(uint8_t*)0x7fff001fef7f = t113;
    *(uint8_t*)0x7fff001fef7e = t114;
    *(uint8_t*)0x7fff001fef7d = t115;
    *(uint8_t*)0x7fff001fef7c = t116;
    *(uint8_t*)0x7fff001fef7b = t117;
    *(uint8_t*)0x7fff001fef7a = t118;
    *(uint8_t*)0x7fff001fef79 = t119;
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
    *(uint8_t*)0x7fff001fefbf = t120;
    *(uint8_t*)0x7fff001fefbe = t121;
    *(uint8_t*)0x7fff001fefbd = t122;
    *(uint8_t*)0x7fff001fefbc = t123;
    *(uint8_t*)0x7fff001fefbb = t124;
    *(uint8_t*)0x7fff001fefba = t125;
    *(uint8_t*)0x7fff001fefb9 = t126;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180409ff1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d62694: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d626a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18160f343: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18160f380: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf198ee91fa9cc8a1;

    // 0x18160f383: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18160f393: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf198ee91fa9cc8a2;

    // 0x18160f399: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x18160f3a9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x92964fcb200834e;

    // 0x18160f3b0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x18160f3be: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x92964fcb200834d;

    // 0x18160f3cc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x18160f3da: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x18160f42c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x18160f449: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2993;

    // 0x18160f467: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3069;

    // 0x18160f47b: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f499: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3202;

    // 0x18160f4ac: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f4b3: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f4d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3295;

    // 0x18160f4e8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2893;

    // 0x18160f4fb: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x23;
    *(uint8_t*)0x7fff001fecc6 = 0x88;
    *(uint8_t*)0x7fff001fecc5 = 0xb5;
    *(uint8_t*)0x7fff001fecc4 = 0xd2;
    *(uint8_t*)0x7fff001fecc3 = 0xa3;
    *(uint8_t*)0x7fff001fecc2 = 0xfc;
    *(uint8_t*)0x7fff001fecc1 = 0x30;
    *(uint64_t*)0x7fff001fecc0 = v3317;

    // 0x18160f62b: cmp eax, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f634: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f64a: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f658: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f699: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xfb;
    *(uint8_t*)0x7fff001fecce = 0xb3;
    *(uint8_t*)0x7fff001feccd = 0xa9;
    *(uint8_t*)0x7fff001feccc = 0xf9;
    *(uint8_t*)0x7fff001feccb = 0x44;
    *(uint8_t*)0x7fff001fecca = 0x99;
    *(uint8_t*)0x7fff001fecc9 = 0x94;
    *(uint64_t*)0x7fff001fecc8 = v3917;

    // 0x18160f6b8: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x94;
    *(uint8_t*)0x7fff001fecde = 0x9a;
    *(uint8_t*)0x7fff001fecdd = 0x4f;
    *(uint8_t*)0x7fff001fecdc = 0x34;
    *(uint8_t*)0x7fff001fecdb = 0xf8;
    *(uint8_t*)0x7fff001fecda = 0x15;
    *(uint8_t*)0x7fff001fecd9 = 0x54;
    *(uint64_t*)0x7fff001fecd8 = v3942;

    // 0x18160f6bf: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x18160f6ca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x9f;
    *(uint8_t*)0x7fff001fedb6 = 0xc0;
    *(uint8_t*)0x7fff001fedb5 = 0xdd;
    *(uint8_t*)0x7fff001fedb4 = 0x8c;
    *(uint8_t*)0x7fff001fedb3 = 0xe4;
    *(uint8_t*)0x7fff001fedb2 = 0xc3;
    *(uint8_t*)0x7fff001fedb1 = 0xbb;
    *(uint64_t*)0x7fff001fedb0 = v3974;

    // 0x18160f6d2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t127;
    *(uint8_t*)0x7fff001fede6 = t128;
    *(uint8_t*)0x7fff001fede5 = t129;
    *(uint8_t*)0x7fff001fede4 = t130;
    *(uint8_t*)0x7fff001fede3 = t131;
    *(uint8_t*)0x7fff001fede2 = t132;
    *(uint8_t*)0x7fff001fede1 = t133;
    *(uint64_t*)0x7fff001fede0 = v3987;

    // 0x18160f6da: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v4000;

    // 0x18160f6e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t134;
    *(uint8_t*)0x7fff001fedbe = t135;
    *(uint8_t*)0x7fff001fedbd = t136;
    *(uint8_t*)0x7fff001fedbc = t137;
    *(uint8_t*)0x7fff001fedbb = t138;
    *(uint8_t*)0x7fff001fedba = t139;
    *(uint8_t*)0x7fff001fedb9 = t140;
    *(uint64_t*)0x7fff001fedb8 = v4013;

    // 0x18160f6f3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t141;
    *(uint8_t*)0x7fff001fecae = t142;
    *(uint8_t*)0x7fff001fecad = t143;
    *(uint8_t*)0x7fff001fecac = t144;
    *(uint8_t*)0x7fff001fecab = t145;
    *(uint8_t*)0x7fff001fecaa = t146;
    *(uint8_t*)0x7fff001feca9 = t147;
    *(uint64_t*)0x7fff001feca8 = v4026;

    // 0x18160f701: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t148;
    *(uint8_t*)0x7fff001fecbe = t149;
    *(uint8_t*)0x7fff001fecbd = t150;
    *(uint8_t*)0x7fff001fecbc = t151;
    *(uint8_t*)0x7fff001fecbb = t152;
    *(uint8_t*)0x7fff001fecba = t153;
    *(uint8_t*)0x7fff001fecb9 = t154;
    *(uint64_t*)0x7fff001fecb8 = v4039;

    // 0x18160f70f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t155;
    *(uint8_t*)0x7fff001fecb6 = t156;
    *(uint8_t*)0x7fff001fecb5 = t157;
    *(uint8_t*)0x7fff001fecb4 = t158;
    *(uint8_t*)0x7fff001fecb3 = t159;
    *(uint8_t*)0x7fff001fecb2 = t160;
    *(uint8_t*)0x7fff001fecb1 = t161;
    *(uint64_t*)0x7fff001fecb0 = v4052;

    // 0x18160f72f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4071;

    // 0x18160f739: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t162;
    *(uint8_t*)0x7fff001fecd6 = t163;
    *(uint8_t*)0x7fff001fecd5 = t164;
    *(uint8_t*)0x7fff001fecd4 = t165;
    *(uint8_t*)0x7fff001fecd3 = t166;
    *(uint8_t*)0x7fff001fecd2 = t167;
    *(uint8_t*)0x7fff001fecd1 = t168;
    *(uint64_t*)0x7fff001fecd0 = v4084;

    // 0x18160f740: lea edx, [rcx + 0x18]
    *(bytes<0>*)<sym> = t169;

    // 0x18160f743: and edx, 0x3fffffff
    *(bytes<0>*)<sym> = t170;

    // 0x18160f74c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t171;
    *(uint8_t*)0x7fff001fec9e = t172;
    *(uint8_t*)0x7fff001fec9d = t173;
    *(uint8_t*)0x7fff001fec9c = t174;
    *(uint8_t*)0x7fff001fec9b = t175;
    *(uint8_t*)0x7fff001fec9a = t176;
    *(uint8_t*)0x7fff001fec99 = t177;
    *(uint64_t*)0x7fff001fec98 = v4065;

    // 0x18160f759: cmp edx, 0x18
    *(bytes<0>*)<sym> = t178;

    // 0x18160f75f: add ecx, eax
    *(bytes<0>*)<sym> = t179;

    // 0x18160f772: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t180;

    // 0x18160f78d: movzx eax, al
    *(bytes<0>*)<sym> = t181;
    *(bytes<0>*)<sym> = t182;

    // 0x18160f81b: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v4371;

    // 0x18160f827: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18160f82e: cmp r11d, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160f8c3: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4329;

    // 0x18160f962: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4820;

    // 0x18160f98e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xa6;
    *(uint8_t*)0x7fff001fecf6 = 0xa0;
    *(uint8_t*)0x7fff001fecf5 = 0x76;
    *(uint8_t*)0x7fff001fecf4 = 0xee;
    *(uint8_t*)0x7fff001fecf3 = 0xc6;
    *(uint8_t*)0x7fff001fecf2 = 0x7a;
    *(uint8_t*)0x7fff001fecf1 = 0xba;
    *(uint64_t*)0x7fff001fecf0 = v4860;

    // 0x18160f9a2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x7e;
    *(uint8_t*)0x7fff001fecfe = 0x70;
    *(uint8_t*)0x7fff001fecfd = 0xeb;
    *(uint8_t*)0x7fff001fecfc = 0x7f;
    *(uint8_t*)0x7fff001fecfb = 0x44;
    *(uint8_t*)0x7fff001fecfa = 0x41;
    *(uint8_t*)0x7fff001fecf9 = 0x5a;
    *(uint64_t*)0x7fff001fecf8 = v4890;

    // 0x18160f9d1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf1;
    *(uint64_t*)0x7fff001fed10 = v4943;

    // 0x18160fab6: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5204;

    // 0x18160fac0: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x1b;
    *(uint8_t*)0x7fff001fece6 = 0x92;
    *(uint8_t*)0x7fff001fece5 = 0x41;
    *(uint8_t*)0x7fff001fece4 = 0xb6;
    *(uint8_t*)0x7fff001fece3 = 0x74;
    *(uint8_t*)0x7fff001fece2 = 0x7b;
    *(uint8_t*)0x7fff001fece1 = 0xf2;
    *(uint64_t*)0x7fff001fece0 = v5219;

    // 0x18160fb15: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18160fb25: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5335;

    // 0x18160fc1c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb5ba1cb91b0d7ed6;

    // 0x18160fc2c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5636;

    // 0x18160fd30: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5937;

    // 0x18160fd8f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x98ae93aafe3f2dae;

    // 0x18160fdc3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6108;

    // 0x18160fdd4: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xb7;
    *(uint8_t*)0x7fff001fed0e = 0xf;
    *(uint8_t*)0x7fff001fed0d = 0x54;
    *(uint8_t*)0x7fff001fed0c = 0x68;
    *(uint8_t*)0x7fff001fed0b = 0x43;
    *(uint8_t*)0x7fff001fed0a = 0xc1;
    *(uint8_t*)0x7fff001fed09 = 0x49;
    *(uint64_t*)0x7fff001fed08 = v6137;

    // 0x18160fec1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6401;

    // 0x18160fecf: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xcf;
    *(uint8_t*)0x7fff001fed1d = 0xfb;
    *(uint8_t*)0x7fff001fed1c = 0xd7;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0xef;
    *(uint64_t*)0x7fff001fed18 = v6418;

    // 0x18160ff18: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x32;
    *(uint8_t*)0x7fff001fed2e = 0xa0;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x74;
    *(uint8_t*)0x7fff001fed2b = 0x3c;
    *(uint8_t*)0x7fff001fed2a = 0xbd;
    *(uint8_t*)0x7fff001fed29 = 0x65;
    *(uint64_t*)0x7fff001fed28 = v6505;

    // 0x18160ff5b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0xf1;
    *(uint8_t*)0x7fff001fed26 = 0x10;
    *(uint8_t*)0x7fff001fed25 = 0x8e;
    *(uint8_t*)0x7fff001fed24 = 0x85;
    *(uint8_t*)0x7fff001fed23 = 0xd;
    *(uint8_t*)0x7fff001fed22 = 0x57;
    *(uint8_t*)0x7fff001fed21 = 0xc0;
    *(uint64_t*)0x7fff001fed20 = v6587;

    // 0x18160ff89: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6536;

    // 0x18160ffc8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6741;

    // 0x18160ffcf: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x63;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xbe;
    *(uint8_t*)0x7fff001fedcc = 0x5d;
    *(uint8_t*)0x7fff001fedcb = 0xa2;
    *(uint8_t*)0x7fff001fedca = 0xdd;
    *(uint8_t*)0x7fff001fedc9 = 0x29;
    *(uint64_t*)0x7fff001fedc8 = v6760;

    // 0x181610019: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6836;

    // 0x18161002d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6868;

    // 0x181610064: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6932;

    // 0x1816100b4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x9;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0xb;
    *(uint8_t*)0x7fff001fed5c = 0x5b;
    *(uint8_t*)0x7fff001fed5b = 0xc5;
    *(uint8_t*)0x7fff001fed5a = 0x82;
    *(uint8_t*)0x7fff001fed59 = 0x7a;
    *(uint64_t*)0x7fff001fed58 = v7031;

    // 0x1816100e2: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v7060;

    // 0x18161013d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x81;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0xb9;
    *(uint64_t*)0x7fff001fed60 = v7198;

    // 0x181610159: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181610166: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7252;

    // 0x181610170: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7269;

    // 0x18161018c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7320;

    // 0x1816101bf: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7390;

    // 0x1816101c8: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816101ce: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1816101d3: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816101d9: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x18161021b: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x181610227: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181610241: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7591;

    // 0x18161024e: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181610254: shr dword ptr [rbp - 0x58], 0xe
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x181610258: shr dword ptr [rbp - 0x30], 0xe
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18161026e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181610274: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x18161029a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816102bb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816102c2: cmp ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816102e0: cmp r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816102fd: mov qword ptr [r11 + rax], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf1;
    *(uint64_t*)0x7fff001ff020 = v7928;

    // 0x181610301: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18161037e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x18161038e: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816103a2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816103ba: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816103c2: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816105f3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t183;
    *(uint8_t*)0x7fff001fedbe = t184;
    *(uint8_t*)0x7fff001fedbd = t185;
    *(uint8_t*)0x7fff001fedbc = t186;
    *(uint8_t*)0x7fff001fedbb = t187;
    *(uint8_t*)0x7fff001fedba = t188;
    *(uint8_t*)0x7fff001fedb9 = t189;
    *(uint64_t*)0x7fff001fedb8 = v8915;

    // 0x181610704: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x63;
    *(uint8_t*)0x7fff001fee46 = 0x52;
    *(uint8_t*)0x7fff001fee45 = 0xbe;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0xa2;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x29;
    *(uint64_t*)0x7fff001fee40 = v9219;

    // 0x18161070f: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9232;

    // 0x181610714: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8889;

    // 0x18161071d: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t190;
    *(uint8_t*)0x7fff001feec6 = t191;
    *(uint8_t*)0x7fff001feec5 = t192;
    *(uint8_t*)0x7fff001feec4 = t193;
    *(uint8_t*)0x7fff001feec3 = t194;
    *(uint8_t*)0x7fff001feec2 = t195;
    *(uint8_t*)0x7fff001feec1 = t196;
    *(uint64_t*)0x7fff001feec0 = v9256;

    // 0x181610725: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t197;
    *(uint8_t*)0x7fff001fef0e = t198;
    *(uint8_t*)0x7fff001fef0d = t199;
    *(uint8_t*)0x7fff001fef0c = t200;
    *(uint8_t*)0x7fff001fef0b = t201;
    *(uint8_t*)0x7fff001fef0a = t202;
    *(uint8_t*)0x7fff001fef09 = t203;
    *(uint64_t*)0x7fff001fef08 = v9088;

    // 0x18161072d: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
    *(uint64_t*)0x7fff001fef60 = v9138;

    // 0x181610735: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v9200;

    // 0x18161077e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x6a;
    *(uint8_t*)0x7fff001fee0e = 0xc;
    *(uint8_t*)0x7fff001fee0d = 0x7d;
    *(uint8_t*)0x7fff001fee0c = 0xf7;
    *(uint8_t*)0x7fff001fee0b = 0x4f;
    *(uint8_t*)0x7fff001fee0a = 0xeb;
    *(uint8_t*)0x7fff001fee09 = 0xa3;
    *(uint64_t*)0x7fff001fee08 = v9356;

    // 0x181610892: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t211;
    *(uint8_t*)0x7fff001fefbe = t212;
    *(uint8_t*)0x7fff001fefbd = t213;
    *(uint8_t*)0x7fff001fefbc = t214;
    *(uint8_t*)0x7fff001fefbb = t215;
    *(uint8_t*)0x7fff001fefba = t216;
    *(uint8_t*)0x7fff001fefb9 = t217;
    *(uint64_t*)0x7fff001fefb8 = v9607;

    // 0x1816108b1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9648;

    // 0x1816108db: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9685;

    // 0x1816108f7: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9714;

    // 0x180392043: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x180392048;

    // 0x180392050: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x180392055;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t218;
    *(uint8_t*)0x7fff001feff6 = t219;
    *(uint8_t*)0x7fff001feff5 = t220;
    *(uint8_t*)0x7fff001feff4 = t221;
    *(uint8_t*)0x7fff001feff3 = t222;
    *(uint8_t*)0x7fff001feff2 = t223;
    *(uint8_t*)0x7fff001feff1 = t224;
    *(uint64_t*)0x7fff001feff0 = v9861;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t225;
    *(uint8_t*)0x7fff001fefee = t226;
    *(uint8_t*)0x7fff001fefed = t227;
    *(uint8_t*)0x7fff001fefec = t228;
    *(uint8_t*)0x7fff001fefeb = t229;
    *(uint8_t*)0x7fff001fefea = t230;
    *(uint8_t*)0x7fff001fefe9 = t231;
    *(uint64_t*)0x7fff001fefe8 = v9865;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t232;
    *(uint8_t*)0x7fff001fefe6 = t233;
    *(uint8_t*)0x7fff001fefe5 = t234;
    *(uint8_t*)0x7fff001fefe4 = t235;
    *(uint8_t*)0x7fff001fefe3 = t236;
    *(uint8_t*)0x7fff001fefe2 = t237;
    *(uint8_t*)0x7fff001fefe1 = t238;
    *(uint64_t*)0x7fff001fefe0 = v9885;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9875;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t239;
    *(uint8_t*)0x7fff001fefd6 = t240;
    *(uint8_t*)0x7fff001fefd5 = t241;
    *(uint8_t*)0x7fff001fefd4 = t242;
    *(uint8_t*)0x7fff001fefd3 = t243;
    *(uint8_t*)0x7fff001fefd2 = t244;
    *(uint8_t*)0x7fff001fefd1 = t245;
    *(uint64_t*)0x7fff001fefd0 = v9881;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t246;
    *(uint8_t*)0x7fff001fefce = t247;
    *(uint8_t*)0x7fff001fefcd = t248;
    *(uint8_t*)0x7fff001fefcc = t249;
    *(uint8_t*)0x7fff001fefcb = t250;
    *(uint8_t*)0x7fff001fefca = t251;
    *(uint8_t*)0x7fff001fefc9 = t252;
    *(uint64_t*)0x7fff001fefc8 = v9839;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t253;
    *(uint8_t*)0x7fff001fefc6 = t254;
    *(uint8_t*)0x7fff001fefc5 = t255;
    *(uint8_t*)0x7fff001fefc4 = t256;
    *(uint8_t*)0x7fff001fefc3 = t257;
    *(uint8_t*)0x7fff001fefc2 = t258;
    *(uint8_t*)0x7fff001fefc1 = t259;
    *(uint64_t*)0x7fff001fefc0 = v9895;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t260;
    *(uint8_t*)0x7fff001fefbe = t261;
    *(uint8_t*)0x7fff001fefbd = t262;
    *(uint8_t*)0x7fff001fefbc = t263;
    *(uint8_t*)0x7fff001fefbb = t264;
    *(uint8_t*)0x7fff001fefba = t265;
    *(uint8_t*)0x7fff001fefb9 = t266;
    *(uint64_t*)0x7fff001fefb8 = v9873;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v10021;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v10021;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
    *(uint64_t*)0x7fff001fefb0 = v10023;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10126;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf1;
    *(uint64_t*)0x7fff001fef80 = v10068;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t274;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10145;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t275;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t276;
    *(uint8_t*)0x7fff001fefa6 = t277;
    *(uint8_t*)0x7fff001fefa5 = t278;
    *(uint8_t*)0x7fff001fefa4 = t279;
    *(uint8_t*)0x7fff001fefa3 = t280;
    *(uint8_t*)0x7fff001fefa2 = t281;
    *(uint8_t*)0x7fff001fefa1 = t282;
    *(uint64_t*)0x7fff001fefa0 = v9867;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;
```
