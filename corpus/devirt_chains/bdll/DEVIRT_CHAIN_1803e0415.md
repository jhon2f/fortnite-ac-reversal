# Devirtualized pseudocode — chain bdll_1803e0415

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0415` |
| seed | `0xf94a41d94d4cc27` |
| insns_emulated | `987` |
| expected_insns | `895` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 1112 |
| stmts after lifting | 1990 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 588 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd68fefb00a716434
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2865 - v2859)
    t2 = (v3535 - v2933)
    t3 = (v3699 + v3706)
    t4 = (v3708 - v3679)
    t5 = (v3724 + v3716)
    t6 = (v3991 + v3706)
    t7 = (v3998 - v3982)
    t8 = (v4014 + v4006)
    t9 = (v2863 - v3026)
   t10 = (v4172 - v4138)
   t11 = (v4217 + v4209)
   t12 = (v4138 + v3026)
   t13 = concat(extract<63:8>(v4209), 0x1)
   t14 = (v5177 ^ v5173)
   t15 = (v5179 * v5173)
   t16 = (v5190 >> 0x3c)
   t17 = (v5199 >> 0x20)
   t18 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t19 = (v5217 ^ v5215)
   t20 = (v5219 * v5215)
   t21 = (v5230 >> 0x3c)
   t22 = (v5239 >> 0x20)
   t23 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t24 = (v5208 ^ v5186)
   t25 = (v5255 * v5173)
   t26 = (v5248 ^ v5226)
   t27 = (v5266 * v5215)
   t28 = (v5262 ^ v5273)
   t29 = (v5284 ^ v5277)
   t30 = (v5295 ^ v5293)
   t31 = (v5297 * v5293)
   t32 = (v5308 >> 0x3c)
   t33 = (v5317 >> 0x20)
   t34 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
   t35 = (v5326 ^ v5304)
   t36 = (v5333 * v5293)
   t37 = (v5340 ^ v5273)
   t38 = (v5351 ^ v5344)
   t39 = (v5362 ^ v5360)
   t40 = (v5364 * v5360)
   t41 = (v5375 >> 0x3c)
   t42 = (v5384 >> 0x20)
   t43 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t44 = (v5353 | v5286)
   t45 = (v5393 ^ v5371)
   t46 = (v5407 * v5360)
   t47 = (v5414 ^ v5273)
   t48 = (v5425 ^ v5418)
   t49 = (v5427 | v5400)
   t50 = concat(0x0, ((v5490 == 1) ? 0x1 : 0x0))
   t51 = (v5175 ^ v5514)
   t52 = (v5516 * v5514)
   t53 = (v5527 >> 0x3c)
   t54 = (v5536 >> 0x20)
   t55 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t56 = (v5545 ^ v5523)
   t57 = (v5552 * v5514)
   t58 = (v5559 ^ v5273)
   t59 = (v5599 + v5591)
   t60 = (v6507 - v6509)
   t61 = (v6551 - v6509)
   t62 = (v6553 + v6567)
   t63 = (v6613 - v6615)
   t64 = (v6617 + v6625)
   t65 = (v6861 - v6869)
   t66 = (v6879 + v6871)
   t67 = (v6912 - v6914)
   t68 = (v6968 - v6930)
   t69 = (v6543 - v7037)
   t70 = (v7039 + v6567)
   t71 = (v7186 - v7184)
   t72 = (v7196 + v7188)
   t73 = (v7469 * v7467)
   t74 = (v7475 >> 0x20)
   t75 = (v7484 >> 0x3c)
   t76 = (v7477 >> (zext<64>(extract<7:0>(v7486)) & 0x3f))
   t77 = (v7493 ^ v7471)
   t78 = (v7500 * v7467)
   t79 = (v7507 ^ v7465)
   t80 = (v7518 * v7511)
   t81 = (v7524 ^ v7520)
   t82 = (v7511 * v7541)
   t83 = (v7547 ^ v7543)
   t84 = (v7566 * v7463)
   t85 = extract<127:64>((zext<?>(v7566) * 0x87356134))
   t86 = extract<63:0>(bvudiv(concat(v7569, v7568), 0x0))
   t87 = extract<63:0>(bvurem(concat(v7569, v7568), 0x0))
   t88 = extract<63:56>(v2059)
   t89 = extract<55:48>(v2059)
   t90 = extract<47:40>(v2059)
   t91 = extract<39:32>(v2059)
   t92 = extract<31:24>(v2059)
   t93 = extract<23:16>(v2059)
   t94 = extract<15:8>(v2059)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2056)
  t103 = extract<55:48>(v2056)
  t104 = extract<47:40>(v2056)
  t105 = extract<39:32>(v2056)
  t106 = extract<31:24>(v2056)
  t107 = extract<23:16>(v2056)
  t108 = extract<15:8>(v2056)
  t109 = extract<63:56>(v2048)
  t110 = extract<55:48>(v2048)
  t111 = extract<47:40>(v2048)
  t112 = extract<39:32>(v2048)
  t113 = extract<31:24>(v2048)
  t114 = extract<23:16>(v2048)
  t115 = extract<15:8>(v2048)
  t116 = extract<63:56>(v2049)
  t117 = extract<55:48>(v2049)
  t118 = extract<47:40>(v2049)
  t119 = extract<39:32>(v2049)
  t120 = extract<31:24>(v2049)
  t121 = extract<23:16>(v2049)
  t122 = extract<15:8>(v2049)
  t123 = extract<63:56>(v2055)
  t124 = extract<55:48>(v2055)
  t125 = extract<47:40>(v2055)
  t126 = extract<39:32>(v2055)
  t127 = extract<31:24>(v2055)
  t128 = extract<23:16>(v2055)
  t129 = extract<15:8>(v2055)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2051)
  t138 = extract<55:48>(v2051)
  t139 = extract<47:40>(v2051)
  t140 = extract<39:32>(v2051)
  t141 = extract<31:24>(v2051)
  t142 = extract<23:16>(v2051)
  t143 = extract<15:8>(v2051)
  t144 = extract<63:56>(v2247)
  t145 = extract<55:48>(v2247)
  t146 = extract<47:40>(v2247)
  t147 = extract<39:32>(v2247)
  t148 = extract<31:24>(v2247)
  t149 = extract<23:16>(v2247)
  t150 = extract<15:8>(v2247)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2057)
  t166 = extract<55:48>(v2057)
  t167 = extract<47:40>(v2057)
  t168 = extract<39:32>(v2057)
  t169 = extract<31:24>(v2057)
  t170 = extract<23:16>(v2057)
  t171 = extract<15:8>(v2057)
  t172 = extract<63:56>(v2818)
  t173 = extract<55:48>(v2818)
  t174 = extract<47:40>(v2818)
  t175 = extract<39:32>(v2818)
  t176 = extract<31:24>(v2818)
  t177 = extract<23:16>(v2818)
  t178 = extract<15:8>(v2818)
  t179 = extract<63:56>(v2831)
  t180 = extract<55:48>(v2831)
  t181 = extract<47:40>(v2831)
  t182 = extract<39:32>(v2831)
  t183 = extract<31:24>(v2831)
  t184 = extract<23:16>(v2831)
  t185 = extract<15:8>(v2831)
  t186 = extract<63:56>(v2846)
  t187 = extract<55:48>(v2846)
  t188 = extract<47:40>(v2846)
  t189 = extract<39:32>(v2846)
  t190 = extract<31:24>(v2846)
  t191 = extract<23:16>(v2846)
  t192 = extract<15:8>(v2846)
  t193 = extract<63:56>(v2859)
  t194 = extract<55:48>(v2859)
  t195 = extract<47:40>(v2859)
  t196 = extract<39:32>(v2859)
  t197 = extract<31:24>(v2859)
  t198 = extract<23:16>(v2859)
  t199 = extract<15:8>(v2859)
  t200 = extract<63:56>(v2910)
  t201 = extract<55:48>(v2910)
  t202 = extract<47:40>(v2910)
  t203 = extract<39:32>(v2910)
  t204 = extract<31:24>(v2910)
  t205 = extract<23:16>(v2910)
  t206 = extract<15:8>(v2910)
  t207 = extract<63:56>(v2935)
  t208 = extract<55:48>(v2935)
  t209 = extract<47:40>(v2935)
  t210 = extract<39:32>(v2935)
  t211 = extract<31:24>(v2935)
  t212 = extract<23:16>(v2935)
  t213 = extract<15:8>(v2935)
  t214 = extract<63:56>(v2961)
  t215 = extract<55:48>(v2961)
  t216 = extract<47:40>(v2961)
  t217 = extract<39:32>(v2961)
  t218 = extract<31:24>(v2961)
  t219 = extract<23:16>(v2961)
  t220 = extract<15:8>(v2961)
  t221 = extract<63:56>(v2987)
  t222 = extract<55:48>(v2987)
  t223 = extract<47:40>(v2987)
  t224 = extract<39:32>(v2987)
  t225 = extract<31:24>(v2987)
  t226 = extract<23:16>(v2987)
  t227 = extract<15:8>(v2987)
  t228 = extract<63:56>(v3000)
  t229 = extract<55:48>(v3000)
  t230 = extract<47:40>(v3000)
  t231 = extract<39:32>(v3000)
  t232 = extract<31:24>(v3000)
  t233 = extract<23:16>(v3000)
  t234 = extract<15:8>(v3000)
  t235 = extract<63:56>(v2933)
  t236 = extract<55:48>(v2933)
  t237 = extract<47:40>(v2933)
  t238 = extract<39:32>(v2933)
  t239 = extract<31:24>(v2933)
  t240 = extract<23:16>(v2933)
  t241 = extract<15:8>(v2933)
  t242 = extract<63:56>(v3726)
  t243 = extract<55:48>(v3726)
  t244 = extract<47:40>(v3726)
  t245 = extract<39:32>(v3726)
  t246 = extract<31:24>(v3726)
  t247 = extract<23:16>(v3726)
  t248 = extract<15:8>(v3726)
  t249 = extract<63:56>(v4016)
  t250 = extract<55:48>(v4016)
  t251 = extract<47:40>(v4016)
  t252 = extract<39:32>(v4016)
  t253 = extract<31:24>(v4016)
  t254 = extract<23:16>(v4016)
  t255 = extract<15:8>(v4016)
  t256 = extract<63:56>(v4249)
  t257 = extract<55:48>(v4249)
  t258 = extract<47:40>(v4249)
  t259 = extract<39:32>(v4249)
  t260 = extract<31:24>(v4249)
  t261 = extract<23:16>(v4249)
  t262 = extract<15:8>(v4249)
  t263 = extract<63:56>(v5563)
  t264 = extract<55:48>(v5563)
  t265 = extract<47:40>(v5563)
  t266 = extract<39:32>(v5563)
  t267 = extract<31:24>(v5563)
  t268 = extract<23:16>(v5563)
  t269 = extract<15:8>(v5563)
  t270 = extract<63:56>(v6594)
  t271 = extract<55:48>(v6594)
  t272 = extract<47:40>(v6594)
  t273 = extract<39:32>(v6594)
  t274 = extract<31:24>(v6594)
  t275 = extract<23:16>(v6594)
  t276 = extract<15:8>(v6594)
  t277 = extract<63:56>(v6893)
  t278 = extract<55:48>(v6893)
  t279 = extract<47:40>(v6893)
  t280 = extract<39:32>(v6893)
  t281 = extract<31:24>(v6893)
  t282 = extract<23:16>(v6893)
  t283 = extract<15:8>(v6893)
  t284 = extract<63:56>(v7059)
  t285 = extract<55:48>(v7059)
  t286 = extract<47:40>(v7059)
  t287 = extract<39:32>(v7059)
  t288 = extract<31:24>(v7059)
  t289 = extract<23:16>(v7059)
  t290 = extract<15:8>(v7059)
  t291 = extract<63:56>(v7391)
  t292 = extract<55:48>(v7391)
  t293 = extract<47:40>(v7391)
  t294 = extract<39:32>(v7391)
  t295 = extract<31:24>(v7391)
  t296 = extract<23:16>(v7391)
  t297 = extract<15:8>(v7391)
  t298 = extract<63:56>(v7349)
  t299 = extract<55:48>(v7349)
  t300 = extract<47:40>(v7349)
  t301 = extract<39:32>(v7349)
  t302 = extract<31:24>(v7349)
  t303 = extract<23:16>(v7349)
  t304 = extract<15:8>(v7349)
  t305 = extract<63:56>(v7383)
  t306 = extract<55:48>(v7383)
  t307 = extract<47:40>(v7383)
  t308 = extract<39:32>(v7383)
  t309 = extract<31:24>(v7383)
  t310 = extract<23:16>(v7383)
  t311 = extract<15:8>(v7383)
  t312 = (v7377 & v7526)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b82a20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18150c5ea: mov rbp, rsp
    rbp = v2770;

    // 0x18150c5f4: mov rdi, r12
    rdi = v2673;

    // 0x18150c5fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18150c606: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18150c612: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18150c61b: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x18150c620: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18150c62c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18150c634: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18150c643: mov rdx, rcx
    rdx = v2863;

    // 0x18150c646: sub rdx, rsi
    rdx = t1;

    // 0x18150c66e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18150c689: mov r12, rax
    r12 = v2925;

    // 0x18150c68c: mov r13, qword ptr [rdi + 0xa0]
    r13 = v2055;

    // 0x18150c693: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x18150c69e: mov rax, qword ptr [rdi + 0xc0]
    rax = v2398;

    // 0x18150c6ac: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x18150c6c8: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x18150c6d3: mov rax, qword ptr [rdi + 0x138]
    rax = v2053;

    // 0x18150c6e1: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x18150c6ec: mov rax, qword ptr [rdi + 0x178]
    rax = v2057;

    // 0x18150c702: mov r8, rsi
    r8 = v3028;

    // 0x18150c714: mov r10, r8
    r10 = v3067;

    // 0x18150c71b: or rdx, r10
    rdx = v3034;

    // 0x18150c71e: mov r10, rsi
    r10 = v3028;

    // 0x18150c74a: or r8, r11
    r8 = v3133;

    // 0x18150c776: mov r10, rsi
    r10 = v3028;

    // 0x18150c788: mov r11, r10
    r11 = v3220;

    // 0x18150c78f: or rdi, r11
    rdi = v3187;

    // 0x18150c792: mov r11, rsi
    r11 = v3028;

    // 0x18150c7c1: or r11, r14
    r11 = v3286;

    // 0x18150c7e0: btr r11, 0x3f
    r11 = v3307;

    // 0x18150c7e8: add r11, rsi
    r11 = v3346;

    // 0x18150c7ef: mov rsi, rcx
    rsi = v2863;

    // 0x18150c7f5: lea rdi, [r11 + r8]
    rdi = v3147;

    // 0x18150c7f9: sub rsi, r11
    rsi = v3378;

    // 0x18150c83a: add r10, r11
    r10 = v3442;

    // 0x18150c880: add rdi, r8
    rdi = v3515;

    // 0x18150c883: mov rsi, rcx
    rsi = v2863;

    // 0x18150c88d: sub rsi, r13
    rsi = t2;

    // 0x18150c8c6: mov rsi, rcx
    rsi = v2863;

    // 0x18150c8cc: mov r10, rsi
    r10 = v3613;

    // 0x18150c8d2: sub r10, r8
    r10 = v3623;

    // 0x18150c8e5: add rdi, r8
    rdi = v3649;

    // 0x18150c8ec: add rdi, r11
    rdi = v3657;

    // 0x18150c910: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2987;

    // 0x18150c914: add r8, rbx
    r8 = t3;

    // 0x18150c917: sub r8, r10
    r8 = t4;

    // 0x18150c924: add r11, r8
    r11 = t5;

    // 0x18150c92e: mov r8, r11
    r8 = v3726;

    // 0x18150c949: add r8, r11
    r8 = v3753;

    // 0x18150c988: add rdi, r8
    rdi = v3795;

    // 0x18150c9c0: mov r13, r11
    r13 = v3889;

    // 0x18150c9d3: sub r8, r10
    r8 = v3902;

    // 0x18150c9e6: mov r14, r15
    r14 = v2844;

    // 0x18150c9f0: add rdi, r10
    rdi = v3928;

    // 0x18150c9fb: add rdi, r11
    rdi = v3949;

    // 0x18150ca18: add r10, rbx
    r10 = t6;

    // 0x18150ca1b: sub r10, r8
    r10 = t7;

    // 0x18150ca28: add r11, r10
    r11 = t8;

    // 0x18150ca32: mov r10, qword ptr [rbp - 0x10]
    r10 = v3013;

    // 0x18150ca61: mov r8, r11
    r8 = v4016;

    // 0x18150ca68: mov r10, r15
    r10 = v4047;

    // 0x18150ca6b: sub r10, r8
    r10 = v4093;

    // 0x18150ca72: add r8, rbx
    r8 = v4068;

    // 0x18150ca75: add r8, r10
    r8 = v4107;

    // 0x18150cab0: sub rcx, rax
    rcx = t9;

    // 0x18150cab7: mov rdi, r12
    rdi = v2931;

    // 0x18150cac2: sub rcx, rbx
    rcx = t10;

    // 0x18150cac5: sub rcx, r8
    rcx = v4201;

    // 0x18150cad2: add r10, rcx
    r10 = t11;

    // 0x18150cad5: mov r11, qword ptr [rdi + rax]
    r11 = v3527;

    // 0x18150cad9: add rbx, rax
    rbx = t12;

    // 0x18150cadc: add rbx, r8
    rbx = v4229;

    // 0x18150cae3: add rbx, r10
    rbx = v4237;

    // 0x18150cb07: mov cl, byte ptr [rbp - 2]
    rcx = t13;

    // 0x18150cb0a: or cl, r13b
    rcx = t13;

    // 0x18150cb10: imul rax, rcx
    rax = v4287;

    // 0x18150cb28: mov rdi, r11
    rdi = v4227;

    // 0x18150cb32: mov rcx, rdi
    rcx = v4348;

    // 0x18150cb39: mov rsi, rdi
    rsi = v4348;

    // 0x18150cb4d: mov r10, r11
    r10 = v4227;

    // 0x18150cb57: mov rcx, r10
    rcx = v4388;

    // 0x18150cb5e: mov rbx, r10
    rbx = v4388;

    // 0x18150cb80: mov r8, r11
    r8 = v4227;

    // 0x18150cb8a: mov rcx, r8
    rcx = v4450;

    // 0x18150cb91: mov rax, r8
    rax = v4450;

    // 0x18150cb98: shr rax, cl
    rax = v4465;

    // 0x18150cbaf: mov r8, r11
    r8 = v4227;

    // 0x18150cbc0: mov rcx, r8
    rcx = v4519;

    // 0x18150cbc7: mov r10, r8
    r10 = v4519;

    // 0x18150cc1f: mov r10, r11
    r10 = v4227;

    // 0x18150cc29: mov rcx, r10
    rcx = v4639;

    // 0x18150cc30: mov r11, r10
    r11 = v4639;

    // 0x18150cc57: mov r11, rsi
    r11 = v4703;

    // 0x18150cc64: mov r12, qword ptr [rbp - 0x10]
    r12 = v3013;

    // 0x18150cc68: mov r10, r12
    r10 = v4709;

    // 0x18150cc6b: xor r10, rsi
    r10 = v4707;

    // 0x18150cc72: mov rcx, r10
    rcx = v4720;

    // 0x18150cc79: mov r8, r10
    r8 = v4720;

    // 0x18150cc86: mov rbx, r11
    rbx = v4749;

    // 0x18150cc9e: mov r10, r12
    r10 = v4709;

    // 0x18150cca1: xor r10, rdi
    r10 = v4780;

    // 0x18150cca8: mov rcx, r10
    rcx = v4791;

    // 0x18150ccaf: mov rsi, r10
    rsi = v4791;

    // 0x18150cccd: mov r10, r12
    r10 = v4709;

    // 0x18150ccd0: xor r10, rdi
    r10 = v4838;

    // 0x18150ccd7: mov rcx, r10
    rcx = v4849;

    // 0x18150ccde: mov r11, r10
    r11 = v4849;

    // 0x18150cd10: mov r13, r9
    r13 = v2861;

    // 0x18150cd30: sub r8, rax
    r8 = v4953;

    // 0x18150cd48: mov r11, r12
    r11 = v4709;

    // 0x18150cd4b: xor r11, r10
    r11 = v4976;

    // 0x18150cd52: mov rcx, r11
    rcx = v4987;

    // 0x18150cd59: mov r14, r11
    r14 = v4987;

    // 0x18150cd8b: mov r9, rdi
    r9 = v5057;

    // 0x18150cd9c: mov rdi, r12
    rdi = v4709;

    // 0x18150cd9f: xor rdi, rdx
    rdi = v5077;

    // 0x18150cda6: mov rcx, rdi
    rcx = v5088;

    // 0x18150cdad: mov r10, rdi
    r10 = v5088;

    // 0x18150cdc1: add r8, rax
    r8 = v4914;

    // 0x18150cdc4: sub r10, r8
    r10 = v5128;

    // 0x18150cdd8: add rbx, r8
    rbx = v5135;

    // 0x18150cde5: mov r14, qword ptr [rbp - 0x20]
    r14 = v2935;

    // 0x18150cde9: mov r8, r14
    r8 = v5175;

    // 0x18150cdec: xor r8, rax
    r8 = t14;

    // 0x18150cdef: imul r8, rax
    r8 = t15;

    // 0x18150cdf3: mov rcx, r8
    rcx = v5186;

    // 0x18150cdf6: shr rcx, 0x3c
    rcx = t16;

    // 0x18150cdfa: mov rsi, r8
    rsi = v5186;

    // 0x18150cdfd: shr rsi, 0x20
    rsi = t17;

    // 0x18150ce01: shr rsi, cl
    rsi = t18;

    // 0x18150ce0e: mov r11, r14
    r11 = v5175;

    // 0x18150ce11: xor r11, r10
    r11 = t19;

    // 0x18150ce14: imul r11, r10
    r11 = t20;

    // 0x18150ce18: mov rcx, r11
    rcx = v5226;

    // 0x18150ce1b: shr rcx, 0x3c
    rcx = t21;

    // 0x18150ce1f: mov rdx, r11
    rdx = v5226;

    // 0x18150ce22: shr rdx, 0x20
    rdx = t22;

    // 0x18150ce26: shr rdx, cl
    rdx = t23;

    // 0x18150ce29: xor rsi, r8
    rsi = t24;

    // 0x18150ce2c: imul rsi, rax
    rsi = t25;

    // 0x18150ce30: xor rdx, r11
    rdx = t26;

    // 0x18150ce33: imul rdx, r10
    rdx = t27;

    // 0x18150ce37: xor rsi, rdx
    rsi = t28;

    // 0x18150ce44: xor rax, rsi
    rax = t29;

    // 0x18150ce51: mov r8, r14
    r8 = v5175;

    // 0x18150ce54: xor r8, rsi
    r8 = t30;

    // 0x18150ce57: imul r8, rsi
    r8 = t31;

    // 0x18150ce5b: mov rcx, r8
    rcx = v5304;

    // 0x18150ce5e: shr rcx, 0x3c
    rcx = t32;

    // 0x18150ce62: mov r10, r8
    r10 = v5304;

    // 0x18150ce65: shr r10, 0x20
    r10 = t33;

    // 0x18150ce69: shr r10, cl
    r10 = t34;

    // 0x18150ce6c: xor r10, r8
    r10 = t35;

    // 0x18150ce6f: imul r10, rsi
    r10 = t36;

    // 0x18150ce73: xor r10, rdx
    r10 = t37;

    // 0x18150ce80: xor r8, r10
    r8 = t38;

    // 0x18150ce8d: mov r10, r14
    r10 = v5175;

    // 0x18150ce90: xor r10, rsi
    r10 = t39;

    // 0x18150ce93: imul r10, rsi
    r10 = t40;

    // 0x18150ce97: mov rcx, r10
    rcx = v5371;

    // 0x18150ce9a: shr rcx, 0x3c
    rcx = t41;

    // 0x18150ce9e: mov r11, r10
    r11 = v5371;

    // 0x18150cea1: shr r11, 0x20
    r11 = t42;

    // 0x18150cea5: shr r11, cl
    r11 = t43;

    // 0x18150cea8: or r8, rax
    r8 = t44;

    // 0x18150ceab: xor r11, r10
    r11 = t45;

    // 0x18150ceae: imul r11, rsi
    r11 = t46;

    // 0x18150ceb2: xor r11, rdx
    r11 = t47;

    // 0x18150cebf: xor rax, r11
    rax = t48;

    // 0x18150cec2: mov r9, qword ptr [rbp - 0x18]
    r9 = v2931;

    // 0x18150cec9: mov rsi, r13
    rsi = v4918;

    // 0x18150cee0: sub rdi, rbx
    rdi = v5458;

    // 0x18150ceee: or rax, r8
    rax = t49;

    // 0x18150cef7: sete r15b
    r15 = t50;

    // 0x18150cf0c: xor r14, rax
    r14 = t51;

    // 0x18150cf0f: imul r14, rax
    r14 = t52;

    // 0x18150cf13: mov rcx, r14
    rcx = v5523;

    // 0x18150cf16: shr rcx, 0x3c
    rcx = t53;

    // 0x18150cf1a: mov r9, r14
    r9 = v5523;

    // 0x18150cf1d: shr r9, 0x20
    r9 = t54;

    // 0x18150cf21: shr r9, cl
    r9 = t55;

    // 0x18150cf24: xor r9, r14
    r9 = t56;

    // 0x18150cf27: imul r9, rax
    r9 = t57;

    // 0x18150cf2b: xor r9, rdx
    r9 = t58;

    // 0x18150cf35: mov rax, r9
    rax = v5563;

    // 0x18150cf38: sub rax, rbx
    rax = v5581;

    // 0x18150cf3b: sub rax, rdi
    rax = v5583;

    // 0x18150cf48: add r13, rax
    r13 = t59;

    // 0x18150cf55: mov r9, r12
    r9 = v4709;

    // 0x18150cf58: xor r9, r8
    r9 = v5609;

    // 0x18150cf5f: mov rcx, r9
    rcx = v5620;

    // 0x18150cf66: mov rax, r9
    rax = v5620;

    // 0x18150cf7a: mov r11, r12
    r11 = v4709;

    // 0x18150cf7d: xor r11, r10
    r11 = v5649;

    // 0x18150cf84: mov rcx, r11
    rcx = v5660;

    // 0x18150cf8b: mov rdx, r11
    rdx = v5660;

    // 0x18150cfbd: mov r8, r12
    r8 = v4709;

    // 0x18150cfc0: xor r8, rax
    r8 = v5727;

    // 0x18150cfc7: mov rcx, r8
    rcx = v5738;

    // 0x18150cfce: mov r10, r8
    r10 = v5738;

    // 0x18150cff6: mov rax, qword ptr [rbp - 0x30]
    rax = v3891;

    // 0x18150d001: add r8, rbx
    r8 = v5165;

    // 0x18150d00e: sub rsi, r8
    rsi = v5819;

    // 0x18150d02d: mov rax, r12
    rax = v4709;

    // 0x18150d030: xor rax, r10
    rax = v5851;

    // 0x18150d037: mov rcx, rax
    rcx = v5862;

    // 0x18150d03e: mov r11, rax
    r11 = v5862;

    // 0x18150d06c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4249;

    // 0x18150d07e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4318;

    // 0x18150d09e: xor r12, rax
    r12 = v5960;

    // 0x18150d0a5: mov rcx, r12
    rcx = v5969;

    // 0x18150d0ac: mov r9, r12
    r9 = v5969;

    // 0x18150d0c0: sub r9, rbx
    r9 = v6009;

    // 0x18150d0c3: sub r9, rdi
    r9 = v6016;

    // 0x18150d0c6: sub r9, r13
    r9 = v6024;

    // 0x18150d0c9: sub r9, rsi
    r9 = v6032;

    // 0x18150d0d9: add r8, qword ptr [rbp - 0x78]
    r8 = v2805;

    // 0x18150d0dd: add r8, rsi
    r8 = v6058;

    // 0x18150d0f1: add rcx, rax
    rcx = v6076;

    // 0x18150d0f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x18150d0fc: sub rcx, r11
    rcx = v6107;

    // 0x18150d108: mov r9, qword ptr [rbp - 0x60]
    r9 = v4749;

    // 0x18150d10f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5057;

    // 0x18150d115: mov rax, rdx
    rax = v6139;

    // 0x18150d118: mov r13, rdx
    r13 = v6139;

    // 0x18150d123: add r11, rax
    r11 = v6161;

    // 0x18150d126: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2935;

    // 0x18150d12a: sub rdx, r11
    rdx = v6173;

    // 0x18150d12d: mov r8, qword ptr [rbp - 0x58]
    r8 = v5468;

    // 0x18150d135: add rax, rdx
    rax = v6185;

    // 0x18150d138: sub rcx, rax
    rcx = v6109;

    // 0x18150d153: add rsi, rax
    rsi = v6211;

    // 0x18150d156: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4935;

    // 0x18150d162: sub rax, rsi
    rax = v6207;

    // 0x18150d16f: add rsi, rax
    rsi = v6246;

    // 0x18150d17a: sub rax, rsi
    rax = v6238;

    // 0x18150d187: add rsi, rax
    rsi = v6279;

    // 0x18150d192: sub rax, rsi
    rax = v6271;

    // 0x18150d19f: add rsi, rax
    rsi = v6312;

    // 0x18150d1a2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5496;

    // 0x18150d1ae: sub rax, rsi
    rax = v6304;

    // 0x18150d1bb: add rsi, rax
    rsi = v6347;

    // 0x18150d1c9: sub rax, rsi
    rax = v6339;

    // 0x18150d1cc: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x18150d1dd: add rsi, rax
    rsi = v6382;

    // 0x18150d1e8: or r10, r14
    r10 = v5829;

    // 0x18150d1eb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2987;

    // 0x18150d1ef: sub rsi, r11
    rsi = v6414;

    // 0x18150d1f2: sub rsi, rdx
    rsi = v6416;

    // 0x18150d1f5: add rdx, r11
    rdx = v6165;

    // 0x18150d1f8: mov rax, rcx
    rax = v6197;

    // 0x18150d1ff: sub rsi, rax
    rsi = v6424;

    // 0x18150d202: add rdx, rax
    rdx = v6442;

    // 0x18150d209: add rdx, rsi
    rdx = v6462;

    // 0x18150d20c: mov rax, qword ptr [rbp - 0x10]
    rax = v6088;

    // 0x18150d21f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2846;

    // 0x18150d226: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3000;

    // 0x18150d22d: sub rcx, rdx
    rcx = t60;

    // 0x18150d246: mov r15, qword ptr [rbp - 0x100]
    r15 = v2948;

    // 0x18150d250: mov rcx, rdi
    rcx = v6543;

    // 0x18150d253: sub rcx, rdx
    rcx = t61;

    // 0x18150d256: lea rsi, [rax + rdx]
    rsi = v6509;

    // 0x18150d264: mov r11, qword ptr [rbp - 0x90]
    r11 = v4918;

    // 0x18150d26e: add rcx, r14
    rcx = t62;

    // 0x18150d271: sub rcx, rax
    rcx = v6574;

    // 0x18150d278: add rcx, rsi
    rcx = v6561;

    // 0x18150d280: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2910;

    // 0x18150d287: mov rax, qword ptr [rbp - 0xd0]
    rax = v3679;

    // 0x18150d28e: sub rsi, rax
    rsi = t63;

    // 0x18150d29b: add rsi, r13
    rsi = t64;

    // 0x18150d29e: mov rcx, r9
    rcx = v6128;

    // 0x18150d2a5: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3726;

    // 0x18150d2ac: sub r9, rcx
    r9 = v6641;

    // 0x18150d2b3: add r9, rcx
    r9 = v6637;

    // 0x18150d2b6: lea rcx, [r9 + rax]
    rcx = v6615;

    // 0x18150d2ba: mov rbx, rax
    rbx = v6615;

    // 0x18150d2bd: mov rax, qword ptr [rbp - 0x38]
    rax = v5936;

    // 0x18150d2c4: sub rsi, r9
    rsi = v6627;

    // 0x18150d2c7: mov rdx, rsi
    rdx = v6677;

    // 0x18150d2ca: mov rcx, rsi
    rcx = v6677;

    // 0x18150d2d2: sub rax, rdx
    rax = v6669;

    // 0x18150d2e5: mov rsi, r15
    rsi = v6541;

    // 0x18150d2e8: sub rsi, r9
    rsi = v6718;

    // 0x18150d2f1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5468;

    // 0x18150d2f9: sub rcx, rdx
    rcx = v6687;

    // 0x18150d2fc: sub rcx, rax
    rcx = v6750;

    // 0x18150d2ff: mov r8, qword ptr [rbp - 0x18]
    r8 = v5496;

    // 0x18150d307: sub rsi, rdx
    rsi = v6736;

    // 0x18150d30a: sub rsi, rax
    rsi = v6772;

    // 0x18150d30d: sub rsi, rcx
    rsi = v6780;

    // 0x18150d31d: add r9, qword ptr [rbp - 0xe0]
    r9 = v3753;

    // 0x18150d324: add r9, rdx
    r9 = v6806;

    // 0x18150d327: add r9, rax
    r9 = v6814;

    // 0x18150d32a: add r9, rcx
    r9 = v6822;

    // 0x18150d331: add r9, r11
    r9 = v6830;

    // 0x18150d33f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2933;

    // 0x18150d346: sub r13, rdx
    r13 = t65;

    // 0x18150d353: add rax, r13
    rax = t66;

    // 0x18150d35a: add rax, rdx
    rax = v6869;

    // 0x18150d365: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2961;

    // 0x18150d36c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4227;

    // 0x18150d373: sub rdx, rsi
    rdx = t67;

    // 0x18150d376: mov rax, qword ptr [rbp - 0x80]
    rax = v6139;

    // 0x18150d37e: add rsi, rax
    rsi = v6914;

    // 0x18150d381: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2974;

    // 0x18150d38f: add rax, rcx
    rax = v6948;

    // 0x18150d392: sub rdx, rax
    rdx = v6916;

    // 0x18150d395: mov rax, qword ptr [rbp - 0x130]
    rax = v2818;

    // 0x18150d39c: sub rax, rsi
    rax = t68;

    // 0x18150d39f: sub rax, rcx
    rax = v6970;

    // 0x18150d3a2: add rcx, rsi
    rcx = v6930;

    // 0x18150d3a9: sub rax, rdx
    rax = v6978;

    // 0x18150d3ac: add rcx, rdx
    rcx = v6986;

    // 0x18150d3b3: add rcx, rax
    rcx = v7006;

    // 0x18150d3be: mov rax, qword ptr [rbp - 0x128]
    rax = v2859;

    // 0x18150d3c5: sub rdi, rax
    rdi = t69;

    // 0x18150d3c8: add rdi, r14
    rdi = t70;

    // 0x18150d3cf: add rdi, rax
    rdi = v7037;

    // 0x18150d3e4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4749;

    // 0x18150d3ec: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4047;

    // 0x18150d3f7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4016;

    // 0x18150d3fe: sub rsi, rcx
    rsi = v7092;

    // 0x18150d406: mov rdx, rbx
    rdx = v6744;

    // 0x18150d409: or rdx, r8
    rdx = v6766;

    // 0x18150d40c: or rdx, r10
    rdx = v6407;

    // 0x18150d40f: or rdx, qword ptr [rbp - 0x50]
    rdx = v5057;

    // 0x18150d413: sub rdi, rcx
    rdi = v7086;

    // 0x18150d416: sub rdi, rsi
    rdi = v7129;

    // 0x18150d41d: add rcx, qword ptr [rbp - 0xc8]
    rcx = v4068;

    // 0x18150d424: add rcx, rsi
    rcx = v7149;

    // 0x18150d427: add rcx, rdi
    rcx = v7157;

    // 0x18150d432: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4584;

    // 0x18150d439: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5563;

    // 0x18150d440: sub rsi, rdx
    rsi = t71;

    // 0x18150d44d: add rcx, rsi
    rcx = t72;

    // 0x18150d458: mov rsi, rdx
    rsi = v7210;

    // 0x18150d468: add rdx, rcx
    rdx = v7222;

    // 0x18150d473: add rax, qword ptr [rbp - 0xb0]
    rax = v2844;

    // 0x18150d47a: add rax, qword ptr [rbp - 0x20]
    rax = v7249;

    // 0x18150d47e: add rax, qword ptr [rbp - 0x48]
    rax = v7257;

    // 0x18150d482: add rax, qword ptr [rbp - 0x40]
    rax = v7265;

    // 0x18150d486: add rax, qword ptr [rbp - 0x30]
    rax = v7273;

    // 0x18150d48a: add rax, qword ptr [rbp - 0x88]
    rax = v7281;

    // 0x18150d491: add rax, qword ptr [rbp - 0x28]
    rax = v7289;

    // 0x18150d4ad: pop rbp
    rbp = v2057;

    // 0x1803a2c67: mov rsp, r12
    rsp = v6380;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6466;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6594;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6842;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6893;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7018;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7059;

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
    rax = v7165;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7365;

    // 0x18014a178: mov rax, rcx
    rax = v7363;

    // 0x18014a185: mov rsi, rcx
    rsi = v7363;

    // 0x18014a188: imul rsi, r11
    rsi = t73;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7471;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t74;

    // 0x18014a193: mov rcx, rsi
    rcx = v7471;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t75;

    // 0x18014a19a: shr rdx, cl
    rdx = t76;

    // 0x18014a19d: xor rdx, rsi
    rdx = t77;

    // 0x18014a1a0: imul rdx, r11
    rdx = t78;

    // 0x18014a1a4: xor rdx, rax
    rdx = t79;

    // 0x18014a1b1: imul rax, rdx
    rax = t80;

    // 0x18014a1bf: xor rcx, rax
    rcx = t81;

    // 0x18014a1d1: imul rdx, rax
    rdx = t82;

    // 0x18014a1df: xor rsi, rdx
    rsi = t83;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7526;

    // 0x18014a1ea: mov rax, r11
    rax = v7556;

    // 0x18014a1ed: mul r10
    rax = t84;
    rdx = t85;

    // 0x18014a1f0: div r8
    rax = t86;
    rdx = t87;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t88;
    *(uint8_t*)0x7fff001fee4e = t89;
    *(uint8_t*)0x7fff001fee4d = t90;
    *(uint8_t*)0x7fff001fee4c = t91;
    *(uint8_t*)0x7fff001fee4b = t92;
    *(uint8_t*)0x7fff001fee4a = t93;
    *(uint8_t*)0x7fff001fee49 = t94;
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
    *(uint8_t*)0x7fff001fee7f = t95;
    *(uint8_t*)0x7fff001fee7e = t96;
    *(uint8_t*)0x7fff001fee7d = t97;
    *(uint8_t*)0x7fff001fee7c = t98;
    *(uint8_t*)0x7fff001fee7b = t99;
    *(uint8_t*)0x7fff001fee7a = t100;
    *(uint8_t*)0x7fff001fee79 = t101;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t102;
    *(uint8_t*)0x7fff001fee26 = t103;
    *(uint8_t*)0x7fff001fee25 = t104;
    *(uint8_t*)0x7fff001fee24 = t105;
    *(uint8_t*)0x7fff001fee23 = t106;
    *(uint8_t*)0x7fff001fee22 = t107;
    *(uint8_t*)0x7fff001fee21 = t108;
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
    *(uint8_t*)0x7fff001feebf = t109;
    *(uint8_t*)0x7fff001feebe = t110;
    *(uint8_t*)0x7fff001feebd = t111;
    *(uint8_t*)0x7fff001feebc = t112;
    *(uint8_t*)0x7fff001feebb = t113;
    *(uint8_t*)0x7fff001feeba = t114;
    *(uint8_t*)0x7fff001feeb9 = t115;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t116;
    *(uint8_t*)0x7fff001feec6 = t117;
    *(uint8_t*)0x7fff001feec5 = t118;
    *(uint8_t*)0x7fff001feec4 = t119;
    *(uint8_t*)0x7fff001feec3 = t120;
    *(uint8_t*)0x7fff001feec2 = t121;
    *(uint8_t*)0x7fff001feec1 = t122;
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
    *(uint8_t*)0x7fff001feee7 = t123;
    *(uint8_t*)0x7fff001feee6 = t124;
    *(uint8_t*)0x7fff001feee5 = t125;
    *(uint8_t*)0x7fff001feee4 = t126;
    *(uint8_t*)0x7fff001feee3 = t127;
    *(uint8_t*)0x7fff001feee2 = t128;
    *(uint8_t*)0x7fff001feee1 = t129;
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
    *(uint8_t*)0x7fff001feeff = t130;
    *(uint8_t*)0x7fff001feefe = t131;
    *(uint8_t*)0x7fff001feefd = t132;
    *(uint8_t*)0x7fff001feefc = t133;
    *(uint8_t*)0x7fff001feefb = t134;
    *(uint8_t*)0x7fff001feefa = t135;
    *(uint8_t*)0x7fff001feef9 = t136;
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
    *(uint8_t*)0x7fff001fef0f = t137;
    *(uint8_t*)0x7fff001fef0e = t138;
    *(uint8_t*)0x7fff001fef0d = t139;
    *(uint8_t*)0x7fff001fef0c = t140;
    *(uint8_t*)0x7fff001fef0b = t141;
    *(uint8_t*)0x7fff001fef0a = t142;
    *(uint8_t*)0x7fff001fef09 = t143;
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
    *(uint8_t*)0x7fff001fef37 = t144;
    *(uint8_t*)0x7fff001fef36 = t145;
    *(uint8_t*)0x7fff001fef35 = t146;
    *(uint8_t*)0x7fff001fef34 = t147;
    *(uint8_t*)0x7fff001fef33 = t148;
    *(uint8_t*)0x7fff001fef32 = t149;
    *(uint8_t*)0x7fff001fef31 = t150;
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
    *(uint8_t*)0x7fff001fef67 = t151;
    *(uint8_t*)0x7fff001fef66 = t152;
    *(uint8_t*)0x7fff001fef65 = t153;
    *(uint8_t*)0x7fff001fef64 = t154;
    *(uint8_t*)0x7fff001fef63 = t155;
    *(uint8_t*)0x7fff001fef62 = t156;
    *(uint8_t*)0x7fff001fef61 = t157;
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
    *(uint8_t*)0x7fff001fef7f = t158;
    *(uint8_t*)0x7fff001fef7e = t159;
    *(uint8_t*)0x7fff001fef7d = t160;
    *(uint8_t*)0x7fff001fef7c = t161;
    *(uint8_t*)0x7fff001fef7b = t162;
    *(uint8_t*)0x7fff001fef7a = t163;
    *(uint8_t*)0x7fff001fef79 = t164;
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
    *(uint8_t*)0x7fff001fefbf = t165;
    *(uint8_t*)0x7fff001fefbe = t166;
    *(uint8_t*)0x7fff001fefbd = t167;
    *(uint8_t*)0x7fff001fefbc = t168;
    *(uint8_t*)0x7fff001fefbb = t169;
    *(uint8_t*)0x7fff001fefba = t170;
    *(uint8_t*)0x7fff001fefb9 = t171;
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

    // 0x1803e042c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b82a31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b82a42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18150c5e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t165;
    *(uint8_t*)0x7fff001fee36 = t166;
    *(uint8_t*)0x7fff001fee35 = t167;
    *(uint8_t*)0x7fff001fee34 = t168;
    *(uint8_t*)0x7fff001fee33 = t169;
    *(uint8_t*)0x7fff001fee32 = t170;
    *(uint8_t*)0x7fff001fee31 = t171;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18150c5f7: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18150c602: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x32;
    *(uint8_t*)0x7fff001fedbe = 0xd1;
    *(uint8_t*)0x7fff001fedbd = 0x65;
    *(uint8_t*)0x7fff001fedbc = 0x62;
    *(uint8_t*)0x7fff001fedbb = 0x1c;
    *(uint8_t*)0x7fff001fedba = 0xb7;
    *(uint8_t*)0x7fff001fedb9 = 0x93;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x18150c60b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t172;
    *(uint8_t*)0x7fff001fed06 = t173;
    *(uint8_t*)0x7fff001fed05 = t174;
    *(uint8_t*)0x7fff001fed04 = t175;
    *(uint8_t*)0x7fff001fed03 = t176;
    *(uint8_t*)0x7fff001fed02 = t177;
    *(uint8_t*)0x7fff001fed01 = t178;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x18150c617: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t179;
    *(uint8_t*)0x7fff001fedee = t180;
    *(uint8_t*)0x7fff001feded = t181;
    *(uint8_t*)0x7fff001fedec = t182;
    *(uint8_t*)0x7fff001fedeb = t183;
    *(uint8_t*)0x7fff001fedea = t184;
    *(uint8_t*)0x7fff001fede9 = t185;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x18150c625: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t186;
    *(uint8_t*)0x7fff001fed26 = t187;
    *(uint8_t*)0x7fff001fed25 = t188;
    *(uint8_t*)0x7fff001fed24 = t189;
    *(uint8_t*)0x7fff001fed23 = t190;
    *(uint8_t*)0x7fff001fed22 = t191;
    *(uint8_t*)0x7fff001fed21 = t192;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x18150c649: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t193;
    *(uint8_t*)0x7fff001fed0e = t194;
    *(uint8_t*)0x7fff001fed0d = t195;
    *(uint8_t*)0x7fff001fed0c = t196;
    *(uint8_t*)0x7fff001fed0b = t197;
    *(uint8_t*)0x7fff001fed0a = t198;
    *(uint8_t*)0x7fff001fed09 = t199;
    *(uint64_t*)0x7fff001fed08 = v2859;

    // 0x18150c65a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc22a2e99271d5c7f;

    // 0x18150c65d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18150c66b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc22a2e99271d5c80;

    // 0x18150c676: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t200;
    *(uint8_t*)0x7fff001fed2e = t201;
    *(uint8_t*)0x7fff001fed2d = t202;
    *(uint8_t*)0x7fff001fed2c = t203;
    *(uint8_t*)0x7fff001fed2b = t204;
    *(uint8_t*)0x7fff001fed2a = t205;
    *(uint8_t*)0x7fff001fed29 = t206;
    *(uint64_t*)0x7fff001fed28 = v2910;

    // 0x18150c69a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t207;
    *(uint8_t*)0x7fff001fee16 = t208;
    *(uint8_t*)0x7fff001fee15 = t209;
    *(uint8_t*)0x7fff001fee14 = t210;
    *(uint8_t*)0x7fff001fee13 = t211;
    *(uint8_t*)0x7fff001fee12 = t212;
    *(uint8_t*)0x7fff001fee11 = t213;
    *(uint64_t*)0x7fff001fee10 = v2935;

    // 0x18150c6a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2948;

    // 0x18150c6b3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t214;
    *(uint8_t*)0x7fff001fed1e = t215;
    *(uint8_t*)0x7fff001fed1d = t216;
    *(uint8_t*)0x7fff001fed1c = t217;
    *(uint8_t*)0x7fff001fed1b = t218;
    *(uint8_t*)0x7fff001fed1a = t219;
    *(uint8_t*)0x7fff001fed19 = t220;
    *(uint64_t*)0x7fff001fed18 = v2961;

    // 0x18150c6c1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2974;

    // 0x18150c6cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t221;
    *(uint8_t*)0x7fff001fedc6 = t222;
    *(uint8_t*)0x7fff001fedc5 = t223;
    *(uint8_t*)0x7fff001fedc4 = t224;
    *(uint8_t*)0x7fff001fedc3 = t225;
    *(uint8_t*)0x7fff001fedc2 = t226;
    *(uint8_t*)0x7fff001fedc1 = t227;
    *(uint64_t*)0x7fff001fedc0 = v2987;

    // 0x18150c6da: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t228;
    *(uint8_t*)0x7fff001fed3e = t229;
    *(uint8_t*)0x7fff001fed3d = t230;
    *(uint8_t*)0x7fff001fed3c = t231;
    *(uint8_t*)0x7fff001fed3b = t232;
    *(uint8_t*)0x7fff001fed3a = t233;
    *(uint8_t*)0x7fff001fed39 = t234;
    *(uint64_t*)0x7fff001fed38 = v3000;

    // 0x18150c6e8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x18150c70b: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c728: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c757: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe4bb6834bf3b3b83;

    // 0x18150c76a: cmp r9, r10
    *(bytes<0>*)<sym> = 0xe4bb6834bf3b3b84;

    // 0x18150c77f: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c79c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c7c8: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c841: mov qword ptr [rsi + rdi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3454;

    // 0x18150c886: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t235;
    *(uint8_t*)0x7fff001fed4e = t236;
    *(uint8_t*)0x7fff001fed4d = t237;
    *(uint8_t*)0x7fff001fed4c = t238;
    *(uint8_t*)0x7fff001fed4b = t239;
    *(uint8_t*)0x7fff001fed4a = t240;
    *(uint8_t*)0x7fff001fed49 = t241;
    *(uint64_t*)0x7fff001fed48 = v2933;

    // 0x18150c894: mov qword ptr [rsi + r13], rdi
    *(uint8_t*)0x7 = 0xcb;
    *(uint8_t*)0x6 = 0x93;
    *(uint8_t*)0x5 = 0xd0;
    *(uint8_t*)0x4 = 0x96;
    *(uint8_t*)0x3 = 0xb;
    *(uint8_t*)0x2 = 0xb9;
    *(uint8_t*)0x1 = 0x62;
    *(uint64_t*)0x0 = v3527;

    // 0x18150c8fc: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x62;
    *(uint8_t*)0x7fff001fed66 = 0xf0;
    *(uint8_t*)0x7fff001fed65 = 0x36;
    *(uint8_t*)0x7fff001fed64 = 0xca;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0xbc;
    *(uint8_t*)0x7fff001fed61 = 0xa2;
    *(uint64_t*)0x7fff001fed60 = v3679;

    // 0x18150c927: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t242;
    *(uint8_t*)0x7fff001fed5e = t243;
    *(uint8_t*)0x7fff001fed5d = t244;
    *(uint8_t*)0x7fff001fed5c = t245;
    *(uint8_t*)0x7fff001fed5b = t246;
    *(uint8_t*)0x7fff001fed5a = t247;
    *(uint8_t*)0x7fff001fed59 = t248;
    *(uint64_t*)0x7fff001fed58 = v3726;

    // 0x18150c942: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x87;
    *(uint8_t*)0x7fff001fed52 = 0x35;
    *(uint8_t*)0x7fff001fed51 = 0x61;
    *(uint64_t*)0x7fff001fed50 = v3753;

    // 0x18150c956: mov qword ptr [r10 + rdi], r8
    *(uint8_t*)0x18032083f = 0x0;
    *(uint8_t*)0x18032083e = 0x0;
    *(uint8_t*)0x18032083d = 0x0;
    *(uint8_t*)0x18032083c = 0x0;
    *(uint8_t*)0x18032083b = 0x87;
    *(uint8_t*)0x18032083a = 0x35;
    *(uint8_t*)0x180320839 = 0x61;
    *(uint64_t*)0x180320838 = v3772;

    // 0x18150c9b9: cmp r9, r8
    *(bytes<0>*)<sym> = 0xb4c5ba9b64d6fcfa;

    // 0x18150c9e9: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x18150c9f7: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3891;

    // 0x18150ca2b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t249;
    *(uint8_t*)0x7fff001fed76 = t250;
    *(uint8_t*)0x7fff001fed75 = t251;
    *(uint8_t*)0x7fff001fed74 = t252;
    *(uint8_t*)0x7fff001fed73 = t253;
    *(uint8_t*)0x7fff001fed72 = t254;
    *(uint8_t*)0x7fff001fed71 = t255;
    *(uint64_t*)0x7fff001fed70 = v4016;

    // 0x18150ca46: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xa;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0xdb;
    *(uint64_t*)0x7fff001fed78 = v4047;

    // 0x18150ca5a: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xf5;
    *(uint8_t*)0x7fff001fed6a = 0x84;
    *(uint8_t*)0x7fff001fed69 = 0x24;
    *(uint64_t*)0x7fff001fed68 = v4068;

    // 0x18150ca82: mov qword ptr [r10 + rdi], r8
    *(uint8_t*)0x180320847 = 0x0;
    *(uint8_t*)0x180320846 = 0x0;
    *(uint8_t*)0x180320845 = 0x0;
    *(uint8_t*)0x180320844 = 0x0;
    *(uint8_t*)0x180320843 = 0xf5;
    *(uint8_t*)0x180320842 = 0x84;
    *(uint8_t*)0x180320841 = 0x24;
    *(uint64_t*)0x180320840 = v4115;

    // 0x18150cab3: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2931;

    // 0x18150cae6: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t256;
    *(uint8_t*)0x7fff001fee0e = t257;
    *(uint8_t*)0x7fff001fee0d = t258;
    *(uint8_t*)0x7fff001fee0c = t259;
    *(uint8_t*)0x7fff001fee0b = t260;
    *(uint8_t*)0x7fff001fee0a = t261;
    *(uint8_t*)0x7fff001fee09 = t262;
    *(uint64_t*)0x7fff001fee08 = v4249;

    // 0x18150cb1a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4318;

    // 0x18150cbb2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xcb;
    *(uint8_t*)0x7fff001fed96 = 0x93;
    *(uint8_t*)0x7fff001fed95 = 0xd0;
    *(uint8_t*)0x7fff001fed94 = 0x96;
    *(uint8_t*)0x7fff001fed93 = 0xb;
    *(uint8_t*)0x7fff001fed92 = 0xb9;
    *(uint8_t*)0x7fff001fed91 = 0x62;
    *(uint64_t*)0x7fff001fed90 = v4227;

    // 0x18150cbf8: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x6c;
    *(uint8_t*)0x7fff001fed8e = 0xfe;
    *(uint8_t*)0x7fff001fed8d = 0xdf;
    *(uint8_t*)0x7fff001fed8c = 0xae;
    *(uint8_t*)0x7fff001fed8b = 0x89;
    *(uint8_t*)0x7fff001fed8a = 0xb0;
    *(uint8_t*)0x7fff001fed89 = 0x99;
    *(uint64_t*)0x7fff001fed88 = v4584;

    // 0x18150cc50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x657be16243a0144a;

    // 0x18150cc89: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4749;

    // 0x18150cd19: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x80;

    // 0x18150cd22: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4935;

    // 0x18150cd7a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc7f8819b9d0295b6;

    // 0x18150cd8e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5057;

    // 0x18150cecc: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x2d;
    *(uint8_t*)0x7fff001feda6 = 0x1c;
    *(uint8_t*)0x7fff001feda5 = 0x82;
    *(uint8_t*)0x7fff001feda4 = 0xa;
    *(uint8_t*)0x7fff001feda3 = 0x47;
    *(uint8_t*)0x7fff001feda2 = 0xd9;
    *(uint8_t*)0x7fff001feda1 = 0xa3;
    *(uint64_t*)0x7fff001feda0 = v4918;

    // 0x18150cee6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5468;

    // 0x18150cefe: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5496;

    // 0x18150cf2e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t263;
    *(uint8_t*)0x7fff001fed9e = t264;
    *(uint8_t*)0x7fff001fed9d = t265;
    *(uint8_t*)0x7fff001fed9c = t266;
    *(uint8_t*)0x7fff001fed9b = t267;
    *(uint8_t*)0x7fff001fed9a = t268;
    *(uint8_t*)0x7fff001fed99 = t269;
    *(uint64_t*)0x7fff001fed98 = v5563;

    // 0x18150d05f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xad97d3196417c82c;

    // 0x18150d085: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5936;

    // 0x18150d0f4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xd3;
    *(uint8_t*)0x7fff001fee26 = 0x48;
    *(uint8_t*)0x7fff001fee25 = 0x40;
    *(uint8_t*)0x7fff001fee24 = 0x52;
    *(uint8_t*)0x7fff001fee23 = 0xe7;
    *(uint8_t*)0x7fff001fee22 = 0x62;
    *(uint8_t*)0x7fff001fee21 = 0x51;
    *(uint64_t*)0x7fff001fee20 = v6088;

    // 0x18150d11b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6139;

    // 0x18150d15e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6223;

    // 0x18150d176: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6256;

    // 0x18150d18e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6289;

    // 0x18150d1aa: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6324;

    // 0x18150d1c2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6357;

    // 0x18150d1e4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6392;

    // 0x18150d210: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xd3;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0x52;
    *(uint8_t*)0x7fff001fee43 = 0xe7;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0x51;
    *(uint64_t*)0x7fff001fee40 = v6474;

    // 0x18150d214: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6466;

    // 0x18150d27b: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v6594;

    // 0x18150d334: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x87;
    *(uint8_t*)0x7fff001feec2 = 0x35;
    *(uint8_t*)0x7fff001feec1 = 0x61;
    *(uint64_t*)0x7fff001feec0 = v6842;

    // 0x18150d35d: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t277;
    *(uint8_t*)0x7fff001feee6 = t278;
    *(uint8_t*)0x7fff001feee5 = t279;
    *(uint8_t*)0x7fff001feee4 = t280;
    *(uint8_t*)0x7fff001feee3 = t281;
    *(uint8_t*)0x7fff001feee2 = t282;
    *(uint8_t*)0x7fff001feee1 = t283;
    *(uint64_t*)0x7fff001feee0 = v6893;

    // 0x18150d3b6: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0xcb;
    *(uint8_t*)0x7fff001fef0e = 0x93;
    *(uint8_t*)0x7fff001fef0d = 0xd0;
    *(uint8_t*)0x7fff001fef0c = 0x96;
    *(uint8_t*)0x7fff001fef0b = 0xb;
    *(uint8_t*)0x7fff001fef0a = 0xb9;
    *(uint8_t*)0x7fff001fef09 = 0x62;
    *(uint64_t*)0x7fff001fef08 = v7018;

    // 0x18150d3d2: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t284;
    *(uint8_t*)0x7fff001fef36 = t285;
    *(uint8_t*)0x7fff001fef35 = t286;
    *(uint8_t*)0x7fff001fef34 = t287;
    *(uint8_t*)0x7fff001fef33 = t288;
    *(uint8_t*)0x7fff001fef32 = t289;
    *(uint8_t*)0x7fff001fef31 = t290;
    *(uint64_t*)0x7fff001fef30 = v7059;

    // 0x18150d42a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xf5;
    *(uint8_t*)0x7fff001fefb2 = 0x84;
    *(uint8_t*)0x7fff001fefb1 = 0x24;
    *(uint64_t*)0x7fff001fefb0 = v7165;

    // 0x18150d46b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x12;
    *(uint8_t*)0x7fff001fefde = 0x12;
    *(uint8_t*)0x7fff001fefdd = 0x4c;
    *(uint8_t*)0x7fff001fefdc = 0x59;
    *(uint8_t*)0x7fff001fefdb = 0x1;
    *(uint8_t*)0x7fff001fefda = 0x61;
    *(uint8_t*)0x7fff001fefd9 = 0xd5;
    *(uint64_t*)0x7fff001fefd8 = v7230;

    // 0x1803a2c6a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1803a2c6f;

    // 0x1803a2c77: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1803a2c7c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v7391;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v7349;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t305;
    *(uint8_t*)0x7fff001fefe6 = t306;
    *(uint8_t*)0x7fff001fefe5 = t307;
    *(uint8_t*)0x7fff001fefe4 = t308;
    *(uint8_t*)0x7fff001fefe3 = t309;
    *(uint8_t*)0x7fff001fefe2 = t310;
    *(uint8_t*)0x7fff001fefe1 = t311;
    *(uint64_t*)0x7fff001fefe0 = v7383;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7377;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t312;
```
