# Devirtualized pseudocode — chain bdll_18040688e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040688e` |
| seed | `0x3a3f6ede5f45d56a` |
| insns_emulated | `3607` |
| expected_insns | `873` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd756` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 6342 |
| stmts after lifting | 2058 |
| constant-only writes before fold | 1255 |
| constant-only writes after fold  | 1255 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd758
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = zext<?>(v4558)
    t3 = zext<?>(v4571)
    t4 = -(v4821)
    t5 = (v5268 ^ v5264)
    t6 = (v5270 * v5264)
    t7 = (v5281 >> 0x3c)
    t8 = (v5290 >> 0x20)
    t9 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
   t10 = (v5299 ^ v5277)
   t11 = (v5324 * v5264)
   t12 = (v5337 ^ v5335)
   t13 = (v5339 * v5335)
   t14 = (v5350 >> 0x3c)
   t15 = (v5359 >> 0x20)
   t16 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t17 = (v5368 ^ v5346)
   t18 = (v5375 * v5335)
   t19 = (v5331 ^ v5382)
   t20 = (v5393 ^ v5386)
   t21 = (v5404 ^ v5402)
   t22 = (v5406 * v5402)
   t23 = (v5417 >> 0x3c)
   t24 = (v5426 >> 0x20)
   t25 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t26 = (v5435 ^ v5413)
   t27 = (v5442 * v5402)
   t28 = (v5449 ^ v5382)
   t29 = (v5462 ^ v5460)
   t30 = (v5464 * v5460)
   t31 = (v5475 >> 0x3c)
   t32 = (v5484 >> 0x20)
   t33 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t34 = (v5500 ^ v5453)
   t35 = (v5502 | v5395)
   t36 = (v5493 ^ v5471)
   t37 = (v5516 * v5460)
   t38 = (v5523 ^ v5382)
   t39 = (v5534 ^ v5527)
   t40 = (v5536 | v5509)
   t41 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
   t42 = (v5603 ^ v5601)
   t43 = (v5605 * v5601)
   t44 = (v5616 >> 0x3c)
   t45 = (v5625 >> 0x20)
   t46 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t47 = (v5634 ^ v5612)
   t48 = (v5650 * v5601)
   t49 = (v5657 ^ v5382)
   t50 = (v5686 + v5678)
   t51 = (v6022 - v6024)
   t52 = (v6056 - v6024)
   t53 = (v6020 - v6148)
   t54 = (v6163 + v6155)
   t55 = (v6297 - v6290)
   t56 = (v6307 + v6299)
   t57 = (v6430 + v6424)
   t58 = (v6476 - v6478)
   t59 = (v6492 * v6478)
   t60 = (v6468 - v6579)
   t61 = (v6593 * v6579)
   t62 = (v6664 & 0xffffffffffff0000)
   t63 = (v6660 | v6666)
   t64 = (v6662 - v6673)
   t65 = (v6704 + v6673)
   t66 = (v6839 + v5661)
   t67 = (v7300 * v7298)
   t68 = (v7306 >> 0x20)
   t69 = (v7315 >> 0x3c)
   t70 = (v7308 >> (zext<64>(extract<7:0>(v7317)) & 0x3f))
   t71 = (v7324 ^ v7302)
   t72 = (v7331 * v7298)
   t73 = (v7338 ^ v7296)
   t74 = (v7349 * v7342)
   t75 = -(v7351)
   t76 = (v7367 * v7342)
   t77 = -(v7369)
   t78 = (v7385 * v7342)
   t79 = -(v7387)
   t80 = (v7403 * v7342)
   t81 = -(v7405)
   t82 = (v7421 * v7342)
   t83 = (v7427 ^ v7296)
   t84 = (v7429 ^ v7423)
   t85 = (v7443 * v7342)
   t86 = (v7449 - v7445)
   t87 = extract<63:56>(v2059)
   t88 = extract<55:48>(v2059)
   t89 = extract<47:40>(v2059)
   t90 = extract<39:32>(v2059)
   t91 = extract<31:24>(v2059)
   t92 = extract<23:16>(v2059)
   t93 = extract<15:8>(v2059)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2048)
  t109 = extract<55:48>(v2048)
  t110 = extract<47:40>(v2048)
  t111 = extract<39:32>(v2048)
  t112 = extract<31:24>(v2048)
  t113 = extract<23:16>(v2048)
  t114 = extract<15:8>(v2048)
  t115 = extract<63:56>(v2049)
  t116 = extract<55:48>(v2049)
  t117 = extract<47:40>(v2049)
  t118 = extract<39:32>(v2049)
  t119 = extract<31:24>(v2049)
  t120 = extract<23:16>(v2049)
  t121 = extract<15:8>(v2049)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2247)
  t144 = extract<55:48>(v2247)
  t145 = extract<47:40>(v2247)
  t146 = extract<39:32>(v2247)
  t147 = extract<31:24>(v2247)
  t148 = extract<23:16>(v2247)
  t149 = extract<15:8>(v2247)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v3727)
  t172 = extract<55:48>(v3727)
  t173 = extract<47:40>(v3727)
  t174 = extract<39:32>(v3727)
  t175 = extract<31:24>(v3727)
  t176 = extract<23:16>(v3727)
  t177 = extract<15:8>(v3727)
  t178 = extract<63:56>(v3783)
  t179 = extract<55:48>(v3783)
  t180 = extract<47:40>(v3783)
  t181 = extract<39:32>(v3783)
  t182 = extract<31:24>(v3783)
  t183 = extract<23:16>(v3783)
  t184 = extract<15:8>(v3783)
  t185 = extract<63:56>(v3796)
  t186 = extract<55:48>(v3796)
  t187 = extract<47:40>(v3796)
  t188 = extract<39:32>(v3796)
  t189 = extract<31:24>(v3796)
  t190 = extract<23:16>(v3796)
  t191 = extract<15:8>(v3796)
  t192 = extract<63:56>(v3809)
  t193 = extract<55:48>(v3809)
  t194 = extract<47:40>(v3809)
  t195 = extract<39:32>(v3809)
  t196 = extract<31:24>(v3809)
  t197 = extract<23:16>(v3809)
  t198 = extract<15:8>(v3809)
  t199 = extract<63:56>(v3822)
  t200 = extract<55:48>(v3822)
  t201 = extract<47:40>(v3822)
  t202 = extract<39:32>(v3822)
  t203 = extract<31:24>(v3822)
  t204 = extract<23:16>(v3822)
  t205 = extract<15:8>(v3822)
  t206 = extract<63:56>(v3837)
  t207 = extract<55:48>(v3837)
  t208 = extract<47:40>(v3837)
  t209 = extract<39:32>(v3837)
  t210 = extract<31:24>(v3837)
  t211 = extract<23:16>(v3837)
  t212 = extract<15:8>(v3837)
  t213 = extract<63:56>(v3850)
  t214 = extract<55:48>(v3850)
  t215 = extract<47:40>(v3850)
  t216 = extract<39:32>(v3850)
  t217 = extract<31:24>(v3850)
  t218 = extract<23:16>(v3850)
  t219 = extract<15:8>(v3850)
  t220 = extract<63:56>(v3863)
  t221 = extract<55:48>(v3863)
  t222 = extract<47:40>(v3863)
  t223 = extract<39:32>(v3863)
  t224 = extract<31:24>(v3863)
  t225 = extract<23:16>(v3863)
  t226 = extract<15:8>(v3863)
  t227 = (0xf8f3585f - extract<31:0>(v4556))
  t228 = extract<31:0>(v4556)
  t229 = extract<15:8>(v4556)
  t230 = extract<7:0>(v4556)
  t231 = extract<15:0>(v4556)
  t232 = extract<63:56>(v4712)
  t233 = extract<55:48>(v4712)
  t234 = extract<47:40>(v4712)
  t235 = extract<39:32>(v4712)
  t236 = extract<31:24>(v4712)
  t237 = extract<23:16>(v4712)
  t238 = extract<15:8>(v4712)
  t239 = extract<63:56>(v4835)
  t240 = extract<55:48>(v4835)
  t241 = extract<47:40>(v4835)
  t242 = extract<39:32>(v4835)
  t243 = extract<31:24>(v4835)
  t244 = extract<23:16>(v4835)
  t245 = extract<15:8>(v4835)
  t246 = extract<63:56>(v6364)
  t247 = extract<55:48>(v6364)
  t248 = extract<47:40>(v6364)
  t249 = extract<39:32>(v6364)
  t250 = extract<31:24>(v6364)
  t251 = extract<23:16>(v6364)
  t252 = extract<15:8>(v6364)
  t253 = extract<63:56>(v6136)
  t254 = extract<55:48>(v6136)
  t255 = extract<47:40>(v6136)
  t256 = extract<39:32>(v6136)
  t257 = extract<31:24>(v6136)
  t258 = extract<23:16>(v6136)
  t259 = extract<15:8>(v6136)
  t260 = extract<63:56>(v6438)
  t261 = extract<55:48>(v6438)
  t262 = extract<47:40>(v6438)
  t263 = extract<39:32>(v6438)
  t264 = extract<31:24>(v6438)
  t265 = extract<23:16>(v6438)
  t266 = extract<15:8>(v6438)
  t267 = extract<63:56>(v6547)
  t268 = extract<55:48>(v6547)
  t269 = extract<47:40>(v6547)
  t270 = extract<39:32>(v6547)
  t271 = extract<31:24>(v6547)
  t272 = extract<23:16>(v6547)
  t273 = extract<15:8>(v6547)
  t274 = extract<63:56>(v6641)
  t275 = extract<55:48>(v6641)
  t276 = extract<47:40>(v6641)
  t277 = extract<39:32>(v6641)
  t278 = extract<31:24>(v6641)
  t279 = extract<23:16>(v6641)
  t280 = extract<15:8>(v6641)
  t281 = extract<63:56>(v6708)
  t282 = extract<55:48>(v6708)
  t283 = extract<47:40>(v6708)
  t284 = extract<39:32>(v6708)
  t285 = extract<31:24>(v6708)
  t286 = extract<23:16>(v6708)
  t287 = extract<15:8>(v6708)
  t288 = extract<63:56>(v7158)
  t289 = extract<55:48>(v7158)
  t290 = extract<47:40>(v7158)
  t291 = extract<39:32>(v7158)
  t292 = extract<31:24>(v7158)
  t293 = extract<23:16>(v7158)
  t294 = extract<15:8>(v7158)
  t295 = extract<63:56>(v7162)
  t296 = extract<55:48>(v7162)
  t297 = extract<47:40>(v7162)
  t298 = extract<39:32>(v7162)
  t299 = extract<31:24>(v7162)
  t300 = extract<23:16>(v7162)
  t301 = extract<15:8>(v7162)
  t302 = extract<63:56>(v7178)
  t303 = extract<55:48>(v7178)
  t304 = extract<47:40>(v7178)
  t305 = extract<39:32>(v7178)
  t306 = extract<31:24>(v7178)
  t307 = extract<23:16>(v7178)
  t308 = extract<15:8>(v7178)
  t309 = extract<63:56>(v7136)
  t310 = extract<55:48>(v7136)
  t311 = extract<47:40>(v7136)
  t312 = extract<39:32>(v7136)
  t313 = extract<31:24>(v7136)
  t314 = extract<23:16>(v7136)
  t315 = extract<15:8>(v7136)
  t316 = extract<63:56>(v7170)
  t317 = extract<55:48>(v7170)
  t318 = extract<47:40>(v7170)
  t319 = extract<39:32>(v7170)
  t320 = extract<31:24>(v7170)
  t321 = extract<23:16>(v7170)
  t322 = extract<15:8>(v7170)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810f2d15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18108f2d1: mov rbp, rsp
    rbp = v2770;

    // 0x18108f2db: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18108f2e3: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18108f2ef: mov rax, r11
    rax = v2792;

    // 0x18108f34f: imul r9, rax
    r9 = v2800;

    // 0x18108f353: mov rdx, rsi
    rdx = v2794;

    // 0x18108f36a: setb bl
    rbx = t1;

    // 0x18108f393: mov rsi, r11
    rsi = v2792;

    // 0x18108f396: xor rsi, rax
    rsi = v2970;

    // 0x18108f39d: mov rcx, rsi
    rcx = v2981;

    // 0x18108f3a4: mov rdi, rsi
    rdi = v2981;

    // 0x18108f3b5: mov r8, rdi
    r8 = v3017;

    // 0x18108f3c2: mov rsi, r11
    rsi = v2792;

    // 0x18108f3c5: xor rsi, rax
    rsi = v3023;

    // 0x18108f3cc: mov rcx, rsi
    rcx = v3034;

    // 0x18108f3d3: mov rdi, rsi
    rdi = v3034;

    // 0x18108f3e7: mov r14, r8
    r14 = v3021;

    // 0x18108f3f7: mov r8, rax
    r8 = v3085;

    // 0x18108f40b: mov rsi, r11
    rsi = v2792;

    // 0x18108f40e: xor rsi, rax
    rsi = v3105;

    // 0x18108f415: mov rcx, rsi
    rcx = v3116;

    // 0x18108f41c: mov rdi, rsi
    rdi = v3116;

    // 0x18108f448: mov rax, r8
    rax = v3092;

    // 0x18108f45b: mov rdi, r11
    rdi = v2792;

    // 0x18108f45e: xor rdi, rsi
    rdi = v3205;

    // 0x18108f465: mov rcx, rdi
    rcx = v3216;

    // 0x18108f46c: mov r8, rdi
    r8 = v3216;

    // 0x18108f4a4: mov r10, rcx
    r10 = v3296;

    // 0x18108f4b5: mov rsi, r11
    rsi = v2792;

    // 0x18108f4b8: xor rsi, rax
    rsi = v3316;

    // 0x18108f4bf: mov rcx, rsi
    rcx = v3327;

    // 0x18108f4c6: mov rdi, rsi
    rdi = v3327;

    // 0x18108f4d3: mov r14, rdi
    r14 = v3356;

    // 0x18108f4e0: mov r8, r11
    r8 = v2792;

    // 0x18108f4e3: xor r8, rdi
    r8 = v3365;

    // 0x18108f4ea: mov rcx, r8
    rcx = v3376;

    // 0x18108f4f1: mov rsi, r8
    rsi = v3376;

    // 0x18108f513: mov rdi, r11
    rdi = v2792;

    // 0x18108f516: xor rdi, rax
    rdi = v3427;

    // 0x18108f51d: mov rcx, rdi
    rcx = v3438;

    // 0x18108f524: mov r8, rdi
    r8 = v3438;

    // 0x18108f545: mov r15, r14
    r15 = v3405;

    // 0x18108f57c: mov rdi, r11
    rdi = v2792;

    // 0x18108f57f: xor rdi, rsi
    rdi = v3551;

    // 0x18108f586: mov rcx, rdi
    rcx = v3562;

    // 0x18108f58d: mov r8, rdi
    r8 = v3562;

    // 0x18108f5d6: or rax, rcx
    rax = v3672;

    // 0x18108f5d9: or rax, r10
    rax = v3679;

    // 0x18108f5e6: imul rcx, rax
    rcx = v3693;

    // 0x18108f601: imul rcx, rax
    rcx = v3709;

    // 0x18108f61b: imul rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18108f638: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18108f640: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18108f64c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18108f655: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18108f664: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18108f670: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18108f67f: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18108f687: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18108f693: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18108f6a2: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18108f6c9: mov r8, r11
    r8 = v2792;

    // 0x18108f6e9: mov rsi, rdx
    rsi = v3962;

    // 0x18108f6f0: or rax, rsi
    rax = v3909;

    // 0x18108f6f3: mov r13, r11
    r13 = v2792;

    // 0x18108f71c: or rax, rcx
    rax = v4024;

    // 0x18108f71f: mov rcx, rdi
    rcx = v3876;

    // 0x18108f725: mov r10, qword ptr [rbp - 0x10]
    r10 = v2874;

    // 0x18108f737: mov rdx, r11
    rdx = v2792;

    // 0x18108f744: mov r9, r11
    r9 = v2792;

    // 0x18108f758: or rdi, rsi
    rdi = v4067;

    // 0x18108f75e: add rax, rcx
    rax = v4031;

    // 0x18108f765: sub rdi, rcx
    rdi = v4115;

    // 0x18108f768: mov r14, qword ptr [rbp - 0x20]
    r14 = v2855;

    // 0x18108f782: mov rsi, rdx
    rsi = v4182;

    // 0x18108f789: or rcx, rsi
    rcx = v4158;

    // 0x18108f7ae: or rcx, rax
    rcx = v4235;

    // 0x18108f7db: or rsi, rax
    rsi = v4267;

    // 0x18108f7e1: sub rsi, rdx
    rsi = v4306;

    // 0x18108f7e4: mov r10, r14
    r10 = v4150;

    // 0x18108f7f8: mov r14, qword ptr [rbp - 0x28]
    r14 = v4123;

    // 0x18108f807: or rax, r8
    rax = v4330;

    // 0x18108f80d: lea rcx, [rdx + rcx]
    rcx = v4242;

    // 0x18108f82a: or rax, rdx
    rax = v4407;

    // 0x18108f842: mov rdi, r8
    rdi = v4441;

    // 0x18108f848: mov r13, qword ptr [rbp - 0x10]
    r13 = v2874;

    // 0x18108f860: or r9, rdx
    r9 = v4434;

    // 0x18108f866: add rax, rdi
    rax = v4423;

    // 0x18108f869: sub r9, rdi
    r9 = v4500;

    // 0x18108f86c: mov rbx, r10
    rbx = v4322;

    // 0x18108f873: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x18108f888: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3863;

    // 0x18108f88c: sub ecx, edx
    rcx = t2;

    // 0x18108f891: add ecx, edx
    rcx = t3;

    // 0x18108f8a5: mov r9, rsi
    r9 = v4530;

    // 0x18108f8a8: mov rax, r8
    rax = v4441;

    // 0x18108f8ab: mov rdi, r8
    rdi = v4441;

    // 0x18108f8b1: mov rdx, rax
    rdx = v4600;

    // 0x18108f8cb: add rcx, rsi
    rcx = v4632;

    // 0x18108f8e9: mov rdx, rax
    rdx = v4600;

    // 0x18108f903: add rcx, rsi
    rcx = v4694;

    // 0x18108f910: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3837;

    // 0x18108f949: sub rax, rdx
    rax = v4765;

    // 0x18108f95c: add rcx, rdx
    rcx = v4791;

    // 0x18108f963: add rcx, rsi
    rcx = v4799;

    // 0x18108f966: mov rax, r11
    rax = v2792;

    // 0x18108f969: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3809;

    // 0x18108f96d: sub rax, rdx
    rax = t4;

    // 0x18108f974: add rax, rdx
    rax = v4821;

    // 0x18108f992: mov r12, r9
    r12 = v4594;

    // 0x18108f9b6: mov rsi, r11
    rsi = v2792;

    // 0x18108f9b9: xor rsi, rax
    rsi = v4897;

    // 0x18108f9c0: mov rcx, rsi
    rcx = v4908;

    // 0x18108f9c7: mov r13, rsi
    r13 = v4908;

    // 0x18108f9db: mov r10, r11
    r10 = v2792;

    // 0x18108f9de: xor r10, r9
    r10 = v4937;

    // 0x18108f9e5: mov rcx, r10
    rcx = v4948;

    // 0x18108f9ec: mov r8, r10
    r8 = v4948;

    // 0x18108fa0e: mov r9, r11
    r9 = v2792;

    // 0x18108fa11: xor r9, rsi
    r9 = v4999;

    // 0x18108fa18: mov rcx, r9
    rcx = v5010;

    // 0x18108fa1f: mov rax, r9
    rax = v5010;

    // 0x18108fa3d: mov r9, r11
    r9 = v2792;

    // 0x18108fa40: xor r9, rsi
    r9 = v5057;

    // 0x18108fa47: mov rcx, r9
    rcx = v5068;

    // 0x18108fa4e: mov r10, r9
    r10 = v5068;

    // 0x18108fa9f: mov r10, r11
    r10 = v2792;

    // 0x18108faa2: xor r10, r9
    r10 = v5166;

    // 0x18108faa9: mov rcx, r10
    rcx = v5177;

    // 0x18108fab0: mov rbx, r10
    rbx = v5177;

    // 0x18108fada: mov r9, rdx
    r9 = v5260;

    // 0x18108fae7: mov r14, qword ptr [rbp - 0x58]
    r14 = v3783;

    // 0x18108faeb: mov r10, r14
    r10 = v5266;

    // 0x18108faee: xor r10, rdx
    r10 = t5;

    // 0x18108faf1: imul r10, rdx
    r10 = t6;

    // 0x18108faf5: mov rcx, r10
    rcx = v5277;

    // 0x18108faf8: shr rcx, 0x3c
    rcx = t7;

    // 0x18108fafc: mov r8, r10
    r8 = v5277;

    // 0x18108faff: shr r8, 0x20
    r8 = t8;

    // 0x18108fb03: shr r8, cl
    r8 = t9;

    // 0x18108fb0d: xor r8, r10
    r8 = t10;

    // 0x18108fb10: imul r8, rdx
    r8 = t11;

    // 0x18108fb1e: mov rsi, r14
    rsi = v5266;

    // 0x18108fb21: xor rsi, rdx
    rsi = t12;

    // 0x18108fb24: imul rsi, rdx
    rsi = t13;

    // 0x18108fb28: mov rcx, rsi
    rcx = v5346;

    // 0x18108fb2b: shr rcx, 0x3c
    rcx = t14;

    // 0x18108fb2f: mov r10, rsi
    r10 = v5346;

    // 0x18108fb32: shr r10, 0x20
    r10 = t15;

    // 0x18108fb36: shr r10, cl
    r10 = t16;

    // 0x18108fb39: xor r10, rsi
    r10 = t17;

    // 0x18108fb3c: imul r10, rdx
    r10 = t18;

    // 0x18108fb40: xor r8, r10
    r8 = t19;

    // 0x18108fb4d: xor rdx, r8
    rdx = t20;

    // 0x18108fb5a: mov rbx, r14
    rbx = v5266;

    // 0x18108fb5d: xor rbx, r8
    rbx = t21;

    // 0x18108fb60: imul rbx, r8
    rbx = t22;

    // 0x18108fb64: mov rcx, rbx
    rcx = v5413;

    // 0x18108fb67: shr rcx, 0x3c
    rcx = t23;

    // 0x18108fb6b: mov rsi, rbx
    rsi = v5413;

    // 0x18108fb6e: shr rsi, 0x20
    rsi = t24;

    // 0x18108fb72: shr rsi, cl
    rsi = t25;

    // 0x18108fb75: xor rsi, rbx
    rsi = t26;

    // 0x18108fb78: imul rsi, r8
    rsi = t27;

    // 0x18108fb7c: xor rsi, r10
    rsi = t28;

    // 0x18108fb89: mov rbx, r14
    rbx = v5266;

    // 0x18108fb8c: xor rbx, r8
    rbx = t29;

    // 0x18108fb8f: imul rbx, r8
    rbx = t30;

    // 0x18108fb93: mov rcx, rbx
    rcx = v5471;

    // 0x18108fb96: shr rcx, 0x3c
    rcx = t31;

    // 0x18108fb9a: mov r15, rbx
    r15 = v5471;

    // 0x18108fb9d: shr r15, 0x20
    r15 = t32;

    // 0x18108fba1: shr r15, cl
    r15 = t33;

    // 0x18108fbae: xor rcx, rsi
    rcx = t34;

    // 0x18108fbb1: or rcx, rdx
    rcx = t35;

    // 0x18108fbb4: xor r15, rbx
    r15 = t36;

    // 0x18108fbb7: imul r15, r8
    r15 = t37;

    // 0x18108fbbb: xor r15, r10
    r15 = t38;

    // 0x18108fbc8: xor rdx, r15
    rdx = t39;

    // 0x18108fbcf: mov r9, r12
    r9 = v4865;

    // 0x18108fbd5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2874;

    // 0x18108fbe9: sub rsi, rax
    rsi = v5571;

    // 0x18108fbf3: or rdx, rcx
    rdx = t40;

    // 0x18108fbf6: sete r8b
    r8 = t41;

    // 0x18108fc04: mov r12, r14
    r12 = v5266;

    // 0x18108fc07: xor r12, r15
    r12 = t42;

    // 0x18108fc0a: imul r12, r15
    r12 = t43;

    // 0x18108fc0e: mov rcx, r12
    rcx = v5612;

    // 0x18108fc11: shr rcx, 0x3c
    rcx = t44;

    // 0x18108fc15: mov rdx, r12
    rdx = v5612;

    // 0x18108fc18: shr rdx, 0x20
    rdx = t45;

    // 0x18108fc1c: shr rdx, cl
    rdx = t46;

    // 0x18108fc1f: mov r14, r8
    r14 = v5599;

    // 0x18108fc25: xor rdx, r12
    rdx = t47;

    // 0x18108fc28: imul rdx, r15
    rdx = t48;

    // 0x18108fc2c: xor rdx, r10
    rdx = t49;

    // 0x18108fc2f: add rsi, rax
    rsi = v5543;

    // 0x18108fc32: mov rax, rdx
    rax = v5661;

    // 0x18108fc35: sub rax, rsi
    rax = v5676;

    // 0x18108fc42: add r10, rax
    r10 = t50;

    // 0x18108fc4d: add r10, rsi
    r10 = v5668;

    // 0x18108fc5a: mov r15, r11
    r15 = v2792;

    // 0x18108fc5d: xor r15, rax
    r15 = v5719;

    // 0x18108fc64: mov rcx, r15
    rcx = v5730;

    // 0x18108fc6b: mov rsi, r15
    rsi = v5730;

    // 0x18108fc90: sub rax, r10
    rax = v5786;

    // 0x18108fca1: sub rsi, r10
    rsi = v5770;

    // 0x18108fca4: sub rsi, rax
    rsi = v5813;

    // 0x18108fcb1: xor r11, r12
    r11 = v5829;

    // 0x18108fcb8: mov rcx, r11
    rcx = v5838;

    // 0x18108fcbf: mov r15, r11
    r15 = v5838;

    // 0x18108fce4: mov r11, qword ptr [rbp - 0x40]
    r11 = v3296;

    // 0x18108fcf0: add rsi, r10
    rsi = v5711;

    // 0x18108fcf3: sub r15, r10
    r15 = v5888;

    // 0x18108fcf6: sub r15, rax
    r15 = v5911;

    // 0x18108fcf9: sub r15, rcx
    r15 = v5919;

    // 0x18108fd06: sub rcx, rsi
    rcx = v5935;

    // 0x18108fd12: sub r15, rcx
    r15 = v5927;

    // 0x18108fd22: add rsi, qword ptr [rbp - 0x70]
    rsi = v3757;

    // 0x18108fd26: add rsi, rcx
    rsi = v5969;

    // 0x18108fd36: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3632;

    // 0x18108fd41: add r9, r10
    r9 = v5987;

    // 0x18108fd48: mov rax, qword ptr [rbp - 0x90]
    rax = v3796;

    // 0x18108fd4f: mov r10, rax
    r10 = v6020;

    // 0x18108fd52: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3809;

    // 0x18108fd56: sub r10, rcx
    r10 = t51;

    // 0x18108fd59: mov r15, r14
    r15 = v5643;

    // 0x18108fd5c: or r15, qword ptr [rbp - 0x18]
    r15 = v5553;

    // 0x18108fd64: mov rsi, r11
    rsi = v5895;

    // 0x18108fd67: or rsi, rdi
    rsi = v5796;

    // 0x18108fd6a: mov r14, qword ptr [rbp - 0x58]
    r14 = v3783;

    // 0x18108fd6e: sub r14, rcx
    r14 = t52;

    // 0x18108fd71: sub r14, r10
    r14 = v6058;

    // 0x18108fd74: mov r11, rsi
    r11 = v6049;

    // 0x18108fd7b: add r10, r11
    r10 = v6076;

    // 0x18108fd7e: sub r14, r11
    r14 = v6066;

    // 0x18108fd81: add rcx, r10
    rcx = v6024;

    // 0x18108fd8b: add rcx, r10
    rcx = v6096;

    // 0x18108fd8e: sub r14, r10
    r14 = v6088;

    // 0x18108fd95: add r14, rcx
    r14 = v6116;

    // 0x18108fda2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x18108fda9: sub rax, r11
    rax = t53;

    // 0x18108fdb6: add r10, rax
    r10 = t54;

    // 0x18108fdb9: or rsi, r15
    rsi = v6036;

    // 0x18108fdd0: sub r12, rsi
    r12 = v6193;

    // 0x18108fde0: sub r10, rsi
    r10 = v6165;

    // 0x18108fde3: add rsi, r11
    rsi = v6148;

    // 0x18108fdee: sub r10, rax
    r10 = v6219;

    // 0x18108fdf1: add rsi, rax
    rsi = v6227;

    // 0x18108fe05: add rax, r10
    rax = v6268;

    // 0x18108fe15: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3822;

    // 0x18108fe1c: sub rcx, r11
    rcx = t55;

    // 0x18108fe29: add r12, rcx
    r12 = t56;

    // 0x18108fe2c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3272;

    // 0x18108fe43: mov rsi, rbx
    rsi = v5995;

    // 0x18108fe46: or rsi, r8
    rsi = v5945;

    // 0x18108fe50: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x18108fe5a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3727;

    // 0x18108fe7c: or rax, rsi
    rax = v6415;

    // 0x18108fe7f: imul rax, r12
    rax = v6309;

    // 0x18108fe90: add r14, rax
    r14 = t57;

    // 0x18108feb4: mov rax, r11
    rax = v6468;

    // 0x18108feb7: mov r12, qword ptr [rbp - 0x68]
    r12 = v3837;

    // 0x18108febb: sub rax, r12
    rax = t58;

    // 0x18108fecc: imul r14, r12
    r14 = t59;

    // 0x18108fed0: sub r14, rax
    r14 = v6494;

    // 0x18108fed3: mov r9, qword ptr [rbp - 0x88]
    r9 = v5796;

    // 0x18108fede: add r14, rax
    r14 = v6488;

    // 0x18108fee1: add r12, r14
    r12 = v6478;

    // 0x18108fee4: or rsi, qword ptr [rbp - 0x40]
    rsi = v3296;

    // 0x18108feef: add r14, r12
    r14 = v6520;

    // 0x18108fef9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3742;

    // 0x18108ff07: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3850;

    // 0x18108ff0e: sub r11, r14
    r11 = t60;

    // 0x18108ff1f: imul rax, r14
    rax = t61;

    // 0x18108ff23: sub rax, r11
    rax = v6595;

    // 0x18108ff2a: mov r12, r9
    r12 = v6506;

    // 0x18108ff2d: add rax, r11
    rax = v6589;

    // 0x18108ff30: add r14, rax
    r14 = v6579;

    // 0x18108ff3a: add rax, r14
    rax = v6621;

    // 0x18108ff48: mov r9, qword ptr [rbp - 0x60]
    r9 = v3863;

    // 0x18108ff4c: mov rsi, r9
    rsi = v6662;

    // 0x18108ff4f: and rsi, 0xffffffffffff0000
    rsi = t62;

    // 0x18108ff56: or rax, rsi
    rax = t63;

    // 0x18108ff59: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2825;

    // 0x18108ff60: or rsi, r10
    rsi = v6680;

    // 0x18108ff63: sub r9, rax
    r9 = t64;

    // 0x18108ff66: or rsi, rbx
    rsi = v6682;

    // 0x18108ff69: imul rsi, r9
    rsi = v6689;

    // 0x18108ff6d: add rsi, rax
    rsi = t65;

    // 0x18108ff84: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3770;

    // 0x18108ff8b: mov rsi, r10
    rsi = v6736;

    // 0x18108ff8e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3757;

    // 0x18108ffac: add rax, r13
    rax = v5133;

    // 0x18108ffd0: add rdi, rsi
    rdi = v6808;

    // 0x18108ffe4: add rax, rdx
    rax = t66;

    // 0x18108ffe7: mov rsi, r11
    rsi = v6740;

    // 0x18108ffed: mov r14, r10
    r14 = v6736;

    // 0x18108fffd: mov r8, qword ptr [rbp - 0x10]
    r8 = v5643;

    // 0x181090005: add rdx, rax
    rdx = v6863;

    // 0x181090019: mov rax, qword ptr [rbp - 0x20]
    rax = v5306;

    // 0x181090039: add rsi, rdi
    rsi = v6910;

    // 0x181090041: sub rdi, rsi
    rdi = v6906;

    // 0x18109004e: add r9, rdi
    r9 = v6932;

    // 0x181090055: sub rdi, r9
    rdi = v6924;

    // 0x181090062: add r8, rdi
    r8 = v6954;

    // 0x181090069: sub rdi, r8
    rdi = v6946;

    // 0x181090076: add rax, rdi
    rax = v6976;

    // 0x18109007e: sub rdi, rax
    rdi = v6968;

    // 0x18109008b: add r10, rdi
    r10 = v6998;

    // 0x181090093: sub rdi, r10
    rdi = v6990;

    // 0x1810900a0: add r11, rdi
    r11 = v7020;

    // 0x1810900a7: add rdx, r14
    rdx = v6859;

    // 0x1810900aa: add rdx, rsi
    rdx = v7034;

    // 0x1810900ad: add rdx, r9
    rdx = v7042;

    // 0x1810900b0: add rdx, r8
    rdx = v7050;

    // 0x1810900b3: add rdx, rax
    rdx = v7058;

    // 0x1810900b6: add rdx, r10
    rdx = v7066;

    // 0x1810900b9: add rdx, r11
    rdx = v7074;

    // 0x1810900cd: mov r12, rcx
    r12 = v6351;

    // 0x1810900d7: pop rbp
    rbp = v2057;

    // 0x1803b6d46: mov rsp, r12
    rsp = v7108;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6364;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6136;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6280;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6438;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6547;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6566;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6641;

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
    rbp = v6708;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7152;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7150;

    // 0x180185aad: mov rdx, rcx
    rdx = v7150;

    // 0x180185ab0: imul rdx, rax
    rdx = t67;

    // 0x180185ab4: mov r15, rdx
    r15 = v7302;

    // 0x180185ab7: shr r15, 0x20
    r15 = t68;

    // 0x180185abb: mov rcx, rdx
    rcx = v7302;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t69;

    // 0x180185ac2: shr r15, cl
    r15 = t70;

    // 0x180185ac5: xor r15, rdx
    r15 = t71;

    // 0x180185ac8: imul r15, rax
    r15 = t72;

    // 0x180185acc: xor r15, rbx
    r15 = t73;

    // 0x180185ad9: imul rax, r15
    rax = t74;

    // 0x180185ae4: neg rax
    rax = t75;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t76;

    // 0x180185b00: neg rax
    rax = t77;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t78;

    // 0x180185b1c: neg rax
    rax = t79;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t80;

    // 0x180185b38: neg rax
    rax = t81;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t82;

    // 0x180185b57: xor r8, rbx
    r8 = t83;

    // 0x180185b5a: xor r8, rax
    r8 = t84;

    // 0x180185b67: imul rax, r15
    rax = t85;

    // 0x180185b72: sub r9, rax
    r9 = t86;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t87;
    *(uint8_t*)0x7fff001fee4e = t88;
    *(uint8_t*)0x7fff001fee4d = t89;
    *(uint8_t*)0x7fff001fee4c = t90;
    *(uint8_t*)0x7fff001fee4b = t91;
    *(uint8_t*)0x7fff001fee4a = t92;
    *(uint8_t*)0x7fff001fee49 = t93;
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
    *(uint8_t*)0x7fff001fee7f = t94;
    *(uint8_t*)0x7fff001fee7e = t95;
    *(uint8_t*)0x7fff001fee7d = t96;
    *(uint8_t*)0x7fff001fee7c = t97;
    *(uint8_t*)0x7fff001fee7b = t98;
    *(uint8_t*)0x7fff001fee7a = t99;
    *(uint8_t*)0x7fff001fee79 = t100;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001feebf = t108;
    *(uint8_t*)0x7fff001feebe = t109;
    *(uint8_t*)0x7fff001feebd = t110;
    *(uint8_t*)0x7fff001feebc = t111;
    *(uint8_t*)0x7fff001feebb = t112;
    *(uint8_t*)0x7fff001feeba = t113;
    *(uint8_t*)0x7fff001feeb9 = t114;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t115;
    *(uint8_t*)0x7fff001feec6 = t116;
    *(uint8_t*)0x7fff001feec5 = t117;
    *(uint8_t*)0x7fff001feec4 = t118;
    *(uint8_t*)0x7fff001feec3 = t119;
    *(uint8_t*)0x7fff001feec2 = t120;
    *(uint8_t*)0x7fff001feec1 = t121;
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
    *(uint8_t*)0x7fff001feee7 = t122;
    *(uint8_t*)0x7fff001feee6 = t123;
    *(uint8_t*)0x7fff001feee5 = t124;
    *(uint8_t*)0x7fff001feee4 = t125;
    *(uint8_t*)0x7fff001feee3 = t126;
    *(uint8_t*)0x7fff001feee2 = t127;
    *(uint8_t*)0x7fff001feee1 = t128;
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
    *(uint8_t*)0x7fff001feeff = t129;
    *(uint8_t*)0x7fff001feefe = t130;
    *(uint8_t*)0x7fff001feefd = t131;
    *(uint8_t*)0x7fff001feefc = t132;
    *(uint8_t*)0x7fff001feefb = t133;
    *(uint8_t*)0x7fff001feefa = t134;
    *(uint8_t*)0x7fff001feef9 = t135;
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
    *(uint8_t*)0x7fff001fef0f = t136;
    *(uint8_t*)0x7fff001fef0e = t137;
    *(uint8_t*)0x7fff001fef0d = t138;
    *(uint8_t*)0x7fff001fef0c = t139;
    *(uint8_t*)0x7fff001fef0b = t140;
    *(uint8_t*)0x7fff001fef0a = t141;
    *(uint8_t*)0x7fff001fef09 = t142;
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
    *(uint8_t*)0x7fff001fef37 = t143;
    *(uint8_t*)0x7fff001fef36 = t144;
    *(uint8_t*)0x7fff001fef35 = t145;
    *(uint8_t*)0x7fff001fef34 = t146;
    *(uint8_t*)0x7fff001fef33 = t147;
    *(uint8_t*)0x7fff001fef32 = t148;
    *(uint8_t*)0x7fff001fef31 = t149;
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
    *(uint8_t*)0x7fff001fef67 = t150;
    *(uint8_t*)0x7fff001fef66 = t151;
    *(uint8_t*)0x7fff001fef65 = t152;
    *(uint8_t*)0x7fff001fef64 = t153;
    *(uint8_t*)0x7fff001fef63 = t154;
    *(uint8_t*)0x7fff001fef62 = t155;
    *(uint8_t*)0x7fff001fef61 = t156;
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
    *(uint8_t*)0x7fff001fef7f = t157;
    *(uint8_t*)0x7fff001fef7e = t158;
    *(uint8_t*)0x7fff001fef7d = t159;
    *(uint8_t*)0x7fff001fef7c = t160;
    *(uint8_t*)0x7fff001fef7b = t161;
    *(uint8_t*)0x7fff001fef7a = t162;
    *(uint8_t*)0x7fff001fef79 = t163;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t164;
    *(uint8_t*)0x7fff001fefbe = t165;
    *(uint8_t*)0x7fff001fefbd = t166;
    *(uint8_t*)0x7fff001fefbc = t167;
    *(uint8_t*)0x7fff001fefbb = t168;
    *(uint8_t*)0x7fff001fefba = t169;
    *(uint8_t*)0x7fff001fefb9 = t170;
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

    // 0x1804068a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810f2d26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810f2d37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18108f2d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18108f301: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x75449acaa44d0e21;

    // 0x18108f307: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2825;

    // 0x18108f31b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x75449acaa44d0e22;

    // 0x18108f32e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb0c42933a752b352;

    // 0x18108f334: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x18108f342: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb0c42933a752b351;

    // 0x18108f35a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xc4;

    // 0x18108f367: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x94c8e78757e300cb;

    // 0x18108f36d: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18108f37a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x94c8e78757e300cc;

    // 0x18108f37d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x30;
    *(uint8_t*)0x7fff001fedee = 0x56;
    *(uint8_t*)0x7fff001feded = 0x4d;
    *(uint8_t*)0x7fff001fedec = 0x6e;
    *(uint8_t*)0x7fff001fedeb = 0x7;
    *(uint8_t*)0x7fff001fedea = 0xc;
    *(uint8_t*)0x7fff001fede9 = 0x99;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x18108f3fa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x90;
    *(uint8_t*)0x7fff001fed4e = 0x7d;
    *(uint8_t*)0x7fff001fed4d = 0xb1;
    *(uint8_t*)0x7fff001fed4c = 0x37;
    *(uint8_t*)0x7fff001fed4b = 0xcc;
    *(uint8_t*)0x7fff001fed4a = 0x5a;
    *(uint8_t*)0x7fff001fed49 = 0x39;
    *(uint64_t*)0x7fff001fed48 = v3085;

    // 0x18108f430: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x18108f441: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x5b;
    *(uint8_t*)0x7fff001fed56 = 0xd5;
    *(uint8_t*)0x7fff001fed55 = 0x76;
    *(uint8_t*)0x7fff001fed54 = 0xbd;
    *(uint8_t*)0x7fff001fed53 = 0x4b;
    *(uint8_t*)0x7fff001fed52 = 0xda;
    *(uint8_t*)0x7fff001fed51 = 0x9e;
    *(uint64_t*)0x7fff001fed50 = v3176;

    // 0x18108f490: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6a;
    *(uint8_t*)0x7fff001fed5e = 0x28;
    *(uint8_t*)0x7fff001fed5d = 0x3a;
    *(uint8_t*)0x7fff001fed5c = 0x13;
    *(uint8_t*)0x7fff001fed5b = 0x85;
    *(uint8_t*)0x7fff001fed5a = 0x3f;
    *(uint8_t*)0x7fff001fed59 = 0x47;
    *(uint64_t*)0x7fff001fed58 = v3272;

    // 0x18108f4a7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3296;

    // 0x18108f548: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x3a;
    *(uint8_t*)0x7fff001fed9e = 0xa6;
    *(uint8_t*)0x7fff001fed9d = 0x63;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0x13;
    *(uint8_t*)0x7fff001fed9a = 0x2b;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v3405;

    // 0x18108f55e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2855;

    // 0x18108f568: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18108f5ae: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71b978fead8f1d07;

    // 0x18108f5be: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3632;

    // 0x18108f5ca: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0xc5;

    // 0x18108f621: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t171;
    *(uint8_t*)0x7fff001fed7e = t172;
    *(uint8_t*)0x7fff001fed7d = t173;
    *(uint8_t*)0x7fff001fed7c = t174;
    *(uint8_t*)0x7fff001fed7b = t175;
    *(uint8_t*)0x7fff001fed7a = t176;
    *(uint8_t*)0x7fff001fed79 = t177;
    *(uint64_t*)0x7fff001fed78 = v3727;

    // 0x18108f631: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3742;

    // 0x18108f63c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe9;
    *(uint8_t*)0x7fff001fedc6 = 0x50;
    *(uint8_t*)0x7fff001fedc5 = 0x9c;
    *(uint8_t*)0x7fff001fedc4 = 0x69;
    *(uint8_t*)0x7fff001fedc3 = 0xd8;
    *(uint8_t*)0x7fff001fedc2 = 0x8b;
    *(uint8_t*)0x7fff001fedc1 = 0x42;
    *(uint64_t*)0x7fff001fedc0 = v3757;

    // 0x18108f645: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3770;

    // 0x18108f651: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t178;
    *(uint8_t*)0x7fff001fedde = t179;
    *(uint8_t*)0x7fff001feddd = t180;
    *(uint8_t*)0x7fff001feddc = t181;
    *(uint8_t*)0x7fff001feddb = t182;
    *(uint8_t*)0x7fff001fedda = t183;
    *(uint8_t*)0x7fff001fedd9 = t184;
    *(uint64_t*)0x7fff001fedd8 = v3783;

    // 0x18108f65d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t185;
    *(uint8_t*)0x7fff001feda6 = t186;
    *(uint8_t*)0x7fff001feda5 = t187;
    *(uint8_t*)0x7fff001feda4 = t188;
    *(uint8_t*)0x7fff001feda3 = t189;
    *(uint8_t*)0x7fff001feda2 = t190;
    *(uint8_t*)0x7fff001feda1 = t191;
    *(uint64_t*)0x7fff001feda0 = v3796;

    // 0x18108f66c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t192;
    *(uint8_t*)0x7fff001fede6 = t193;
    *(uint8_t*)0x7fff001fede5 = t194;
    *(uint8_t*)0x7fff001fede4 = t195;
    *(uint8_t*)0x7fff001fede3 = t196;
    *(uint8_t*)0x7fff001fede2 = t197;
    *(uint8_t*)0x7fff001fede1 = t198;
    *(uint64_t*)0x7fff001fede0 = v3809;

    // 0x18108f678: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t199;
    *(uint8_t*)0x7fff001fed86 = t200;
    *(uint8_t*)0x7fff001fed85 = t201;
    *(uint8_t*)0x7fff001fed84 = t202;
    *(uint8_t*)0x7fff001fed83 = t203;
    *(uint8_t*)0x7fff001fed82 = t204;
    *(uint8_t*)0x7fff001fed81 = t205;
    *(uint64_t*)0x7fff001fed80 = v3822;

    // 0x18108f68f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t206;
    *(uint8_t*)0x7fff001fedce = t207;
    *(uint8_t*)0x7fff001fedcd = t208;
    *(uint8_t*)0x7fff001fedcc = t209;
    *(uint8_t*)0x7fff001fedcb = t210;
    *(uint8_t*)0x7fff001fedca = t211;
    *(uint8_t*)0x7fff001fedc9 = t212;
    *(uint64_t*)0x7fff001fedc8 = v3837;

    // 0x18108f69b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t213;
    *(uint8_t*)0x7fff001fed76 = t214;
    *(uint8_t*)0x7fff001fed75 = t215;
    *(uint8_t*)0x7fff001fed74 = t216;
    *(uint8_t*)0x7fff001fed73 = t217;
    *(uint8_t*)0x7fff001fed72 = t218;
    *(uint8_t*)0x7fff001fed71 = t219;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x18108f6aa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t220;
    *(uint8_t*)0x7fff001fedd6 = t221;
    *(uint8_t*)0x7fff001fedd5 = t222;
    *(uint8_t*)0x7fff001fedd4 = t223;
    *(uint8_t*)0x7fff001fedd3 = t224;
    *(uint8_t*)0x7fff001fedd2 = t225;
    *(uint8_t*)0x7fff001fedd1 = t226;
    *(uint64_t*)0x7fff001fedd0 = v3863;

    // 0x18108f6b2: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2792;

    // 0x18108f6c0: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18108f6d0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18108f6df: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f6fa: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f74b: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4067;

    // 0x18108f761: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4123;

    // 0x18108f778: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f78c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f7cd: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f7f1: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18108f7fc: mov qword ptr [rdi + r14], r11
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2792;

    // 0x18108f80a: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f850: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f858: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v2792;

    // 0x18108f885: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0xf8;
    *(uint8_t*)0x7fff001fee0a = 0xf3;
    *(uint8_t*)0x7fff001fee09 = 0x58;
    *(uint32_t*)0x7fff001fee08 = 0xf8f3585f;

    // 0x18108f88c: sub ecx, edx
    *(bytes<0>*)<sym> = t227;

    // 0x18108f891: add ecx, edx
    *(bytes<0>*)<sym> = t228;

    // 0x18108f893: mov word ptr [r9 + rax], cx
    *(uint8_t*)0x19 = t229;
    *(uint8_t*)0x18 = t230;
    *(uint16_t*)0x18 = t231;

    // 0x18108f8d8: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v2792;

    // 0x18108f914: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff0cf = t232;
    *(uint8_t*)0x7fff001ff0ce = t233;
    *(uint8_t*)0x7fff001ff0cd = t234;
    *(uint8_t*)0x7fff001ff0cc = t235;
    *(uint8_t*)0x7fff001ff0cb = t236;
    *(uint8_t*)0x7fff001ff0ca = t237;
    *(uint8_t*)0x7fff001ff0c9 = t238;
    *(uint64_t*)0x7fff001ff0c8 = v4712;

    // 0x18108f981: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff0ff = t239;
    *(uint8_t*)0x7fff001ff0fe = t240;
    *(uint8_t*)0x7fff001ff0fd = t241;
    *(uint8_t*)0x7fff001ff0fc = t242;
    *(uint8_t*)0x7fff001ff0fb = t243;
    *(uint8_t*)0x7fff001ff0fa = t244;
    *(uint8_t*)0x7fff001ff0f9 = t245;
    *(uint64_t*)0x7fff001ff0f8 = v4835;

    // 0x18108faba: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x18108fad4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5ea5dbdc70b8daf9;

    // 0x18108fb09: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5306;

    // 0x18108fbdb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5553;

    // 0x18108fc49: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5643;

    // 0x18108fc9a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5796;

    // 0x18108fd44: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x5b;
    *(uint8_t*)0x7fff001fedfe = 0xb8;
    *(uint8_t*)0x7fff001fedfd = 0xe6;
    *(uint8_t*)0x7fff001fedfc = 0x1d;
    *(uint8_t*)0x7fff001fedfb = 0x8b;
    *(uint8_t*)0x7fff001fedfa = 0xbf;
    *(uint8_t*)0x7fff001fedf9 = 0xe3;
    *(uint64_t*)0x7fff001fedf8 = v6001;

    // 0x18108fde6: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5945;

    // 0x18108fe57: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0xe3;
    *(uint64_t*)0x7fff001fee40 = v6001;

    // 0x18108fe61: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
    *(uint64_t*)0x7fff001fee48 = v6364;

    // 0x18108fe65: mov qword ptr [rcx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t253;
    *(uint8_t*)0x7fff001feebe = t254;
    *(uint8_t*)0x7fff001feebd = t255;
    *(uint8_t*)0x7fff001feebc = t256;
    *(uint8_t*)0x7fff001feebb = t257;
    *(uint8_t*)0x7fff001feeba = t258;
    *(uint8_t*)0x7fff001feeb9 = t259;
    *(uint64_t*)0x7fff001feeb8 = v6136;

    // 0x18108fe69: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6280;

    // 0x18108fe93: mov qword ptr [rcx + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t260;
    *(uint8_t*)0x7fff001feefe = t261;
    *(uint8_t*)0x7fff001feefd = t262;
    *(uint8_t*)0x7fff001feefc = t263;
    *(uint8_t*)0x7fff001feefb = t264;
    *(uint8_t*)0x7fff001feefa = t265;
    *(uint8_t*)0x7fff001feef9 = t266;
    *(uint64_t*)0x7fff001feef8 = v6438;

    // 0x18108fef2: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t267;
    *(uint8_t*)0x7fff001fef36 = t268;
    *(uint8_t*)0x7fff001fef35 = t269;
    *(uint8_t*)0x7fff001fef34 = t270;
    *(uint8_t*)0x7fff001fef33 = t271;
    *(uint8_t*)0x7fff001fef32 = t272;
    *(uint8_t*)0x7fff001fef31 = t273;
    *(uint64_t*)0x7fff001fef30 = v6547;

    // 0x18108ff00: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6566;

    // 0x18108ff3d: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
    *(uint64_t*)0x7fff001fef60 = v6641;

    // 0x18108ff70: mov qword ptr [rcx + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t281;
    *(uint8_t*)0x7fff001fefbe = t282;
    *(uint8_t*)0x7fff001fefbd = t283;
    *(uint8_t*)0x7fff001fefbc = t284;
    *(uint8_t*)0x7fff001fefbb = t285;
    *(uint8_t*)0x7fff001fefba = t286;
    *(uint8_t*)0x7fff001fefb9 = t287;
    *(uint64_t*)0x7fff001fefb8 = v6708;

    // 0x18108ffd3: mov qword ptr [rcx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6820;

    // 0x181090008: mov qword ptr [rcx + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6877;

    // 0x1803b6d49: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6d4e;

    // 0x1803b6d56: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b6d5b;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t288;
    *(uint8_t*)0x7fff001feff6 = t289;
    *(uint8_t*)0x7fff001feff5 = t290;
    *(uint8_t*)0x7fff001feff4 = t291;
    *(uint8_t*)0x7fff001feff3 = t292;
    *(uint8_t*)0x7fff001feff2 = t293;
    *(uint8_t*)0x7fff001feff1 = t294;
    *(uint64_t*)0x7fff001feff0 = v7158;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t295;
    *(uint8_t*)0x7fff001fefee = t296;
    *(uint8_t*)0x7fff001fefed = t297;
    *(uint8_t*)0x7fff001fefec = t298;
    *(uint8_t*)0x7fff001fefeb = t299;
    *(uint8_t*)0x7fff001fefea = t300;
    *(uint8_t*)0x7fff001fefe9 = t301;
    *(uint64_t*)0x7fff001fefe8 = v7162;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7172;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t302;
    *(uint8_t*)0x7fff001fefde = t303;
    *(uint8_t*)0x7fff001fefdd = t304;
    *(uint8_t*)0x7fff001fefdc = t305;
    *(uint8_t*)0x7fff001fefdb = t306;
    *(uint8_t*)0x7fff001fefda = t307;
    *(uint8_t*)0x7fff001fefd9 = t308;
    *(uint64_t*)0x7fff001fefd8 = v7178;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t309;
    *(uint8_t*)0x7fff001fefd6 = t310;
    *(uint8_t*)0x7fff001fefd5 = t311;
    *(uint8_t*)0x7fff001fefd4 = t312;
    *(uint8_t*)0x7fff001fefd3 = t313;
    *(uint8_t*)0x7fff001fefd2 = t314;
    *(uint8_t*)0x7fff001fefd1 = t315;
    *(uint64_t*)0x7fff001fefd0 = v7136;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t316;
    *(uint8_t*)0x7fff001fefce = t317;
    *(uint8_t*)0x7fff001fefcd = t318;
    *(uint8_t*)0x7fff001fefcc = t319;
    *(uint8_t*)0x7fff001fefcb = t320;
    *(uint8_t*)0x7fff001fefca = t321;
    *(uint8_t*)0x7fff001fefc9 = t322;
    *(uint64_t*)0x7fff001fefc8 = v7170;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
