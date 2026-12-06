# Devirtualized pseudocode — chain driver_1404390b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404390b0` |
| seed | `0x57a92060364ce2a1` |
| insns_emulated | `4000` |
| expected_insns | `6376` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1406421a3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3630 |
| raw mem_writes | 2400 |
| stmts after lifting | 6030 |
| constant-only writes before fold | 4587 |
| constant-only writes after fold  | 4587 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 3074 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x2d5aa3b96976abf9
   rcx = 0xa
   rdx = 0xc9934d2b26a5cdbb
   r12 = 0x0
   r13 = 0x3fff
   rsp = 0x7fff001fe9c0
   rip = 0x1406421a6
```

## CSE common sub-expressions

```
    t1 = (v3481 - v3468)
    t2 = (v3483 - v3450)
    t3 = (v3552 + v3502)
    t4 = (v11833 - v11835)
    t5 = (v11856 + v11837)
    t6 = (v11866 + v11858)
    t7 = (v11904 - v11886)
    t8 = (v11914 + v11906)
    t9 = (v12447 + v11837)
   t10 = (v12457 + v12449)
   t11 = concat(extract<63:8>(v12449), 0x0)
   t12 = concat(extract<63:8>(v12449), v6002)
   t13 = concat(extract<63:8>(v12449), v6081)
   t14 = concat(extract<63:8>(v12449), v11593)
   t15 = concat(extract<63:8>(v12449), v11690)
   t16 = concat(extract<63:8>(v12449), v11769)
   t17 = concat(extract<63:8>(v12449), v8925)
   t18 = concat(extract<63:8>(v12449), v9020)
   t19 = concat(extract<63:8>(v12449), v9104)
   t20 = concat(extract<63:8>(v12449), 0x1)
   t21 = (v12459 + v12585)
   t22 = (v15611 * v15613)
   t23 = (v15615 - v15604)
   t24 = (v15619 + v15627)
   t25 = (v15637 + v15604)
   t26 = (v15649 * v15613)
   t27 = (v15651 - v15641)
   t28 = (v15657 + v15627)
   t29 = (v15691 - v15641)
   t30 = (v15709 + v15701)
   t31 = (v15723 - v15641)
   t32 = (v15653 + v15725)
   t33 = (v15741 - v15719)
   t34 = (v15657 - v15763)
   t35 = (v15765 - v15759)
   t36 = (v15773 + v15627)
   t37 = (v15725 + v3847)
   t38 = (v15797 - v15719)
   t39 = (v15641 + v15763)
   t40 = (v15805 - v15759)
   t41 = (v15813 + v15759)
   t42 = (v15889 + v15881)
   t43 = (v15935 - v15926)
   t44 = (v15945 + v15937)
   t45 = (v16111 - v16098)
   t46 = (v16127 + v16119)
   t47 = (v15947 - v16098)
   t48 = (v16098 + v15926)
   t49 = (v16173 + v16165)
   t50 = (v16320 + v16328)
   t51 = (v16328 * v16336)
   t52 = (v16346 + v16320)
   t53 = (v16350 - v16332)
   t54 = (v16340 - v16332)
   t55 = (v16358 - v16332)
   t56 = (v16332 + v16368)
   t57 = (v16568 - v16561)
   t58 = (v16578 + v16561)
   t59 = (v22937 * v22939)
   t60 = (v22971 * v22939)
   t61 = (v22973 + v15673)
   t62 = (v22985 + v22977)
   t63 = (v22995 * v22951)
   t64 = (v22959 + v23017)
   t65 = (v23009 - v23017)
   t66 = (v23037 + v23021)
   t67 = extract<63:56>(v2048)
   t68 = extract<55:48>(v2048)
   t69 = extract<47:40>(v2048)
   t70 = extract<39:32>(v2048)
   t71 = extract<31:24>(v2048)
   t72 = extract<23:16>(v2048)
   t73 = extract<15:8>(v2048)
   t74 = extract<63:56>(v2050)
   t75 = extract<55:48>(v2050)
   t76 = extract<47:40>(v2050)
   t77 = extract<39:32>(v2050)
   t78 = extract<31:24>(v2050)
   t79 = extract<23:16>(v2050)
   t80 = extract<15:8>(v2050)
   t81 = extract<63:56>(v2054)
   t82 = extract<55:48>(v2054)
   t83 = extract<47:40>(v2054)
   t84 = extract<39:32>(v2054)
   t85 = extract<31:24>(v2054)
   t86 = extract<23:16>(v2054)
   t87 = extract<15:8>(v2054)
   t88 = extract<63:56>(v2058)
   t89 = extract<55:48>(v2058)
   t90 = extract<47:40>(v2058)
   t91 = extract<39:32>(v2058)
   t92 = extract<31:24>(v2058)
   t93 = extract<23:16>(v2058)
   t94 = extract<15:8>(v2058)
   t95 = extract<63:56>(v2056)
   t96 = extract<55:48>(v2056)
   t97 = extract<47:40>(v2056)
   t98 = extract<39:32>(v2056)
   t99 = extract<31:24>(v2056)
  t100 = extract<23:16>(v2056)
  t101 = extract<15:8>(v2056)
  t102 = extract<63:56>(v2051)
  t103 = extract<55:48>(v2051)
  t104 = extract<47:40>(v2051)
  t105 = extract<39:32>(v2051)
  t106 = extract<31:24>(v2051)
  t107 = extract<23:16>(v2051)
  t108 = extract<15:8>(v2051)
  t109 = extract<63:56>(v2053)
  t110 = extract<55:48>(v2053)
  t111 = extract<47:40>(v2053)
  t112 = extract<39:32>(v2053)
  t113 = extract<31:24>(v2053)
  t114 = extract<23:16>(v2053)
  t115 = extract<15:8>(v2053)
  t116 = extract<63:56>(v2055)
  t117 = extract<55:48>(v2055)
  t118 = extract<47:40>(v2055)
  t119 = extract<39:32>(v2055)
  t120 = extract<31:24>(v2055)
  t121 = extract<23:16>(v2055)
  t122 = extract<15:8>(v2055)
  t123 = extract<63:56>(v2057)
  t124 = extract<55:48>(v2057)
  t125 = extract<47:40>(v2057)
  t126 = extract<39:32>(v2057)
  t127 = extract<31:24>(v2057)
  t128 = extract<23:16>(v2057)
  t129 = extract<15:8>(v2057)
  t130 = extract<63:56>(v2403)
  t131 = extract<55:48>(v2403)
  t132 = extract<47:40>(v2403)
  t133 = extract<39:32>(v2403)
  t134 = extract<31:24>(v2403)
  t135 = extract<23:16>(v2403)
  t136 = extract<15:8>(v2403)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2049)
  t145 = extract<55:48>(v2049)
  t146 = extract<47:40>(v2049)
  t147 = extract<39:32>(v2049)
  t148 = extract<31:24>(v2049)
  t149 = extract<23:16>(v2049)
  t150 = extract<15:8>(v2049)
  t151 = extract<63:56>(v3468)
  t152 = extract<55:48>(v3468)
  t153 = extract<47:40>(v3468)
  t154 = extract<39:32>(v3468)
  t155 = extract<31:24>(v3468)
  t156 = extract<23:16>(v3468)
  t157 = extract<15:8>(v3468)
  t158 = extract<63:56>(v3483)
  t159 = extract<55:48>(v3483)
  t160 = extract<47:40>(v3483)
  t161 = extract<39:32>(v3483)
  t162 = extract<31:24>(v3483)
  t163 = extract<23:16>(v3483)
  t164 = extract<15:8>(v3483)
  t165 = extract<63:56>(v3554)
  t166 = extract<55:48>(v3554)
  t167 = extract<47:40>(v3554)
  t168 = extract<39:32>(v3554)
  t169 = extract<31:24>(v3554)
  t170 = extract<23:16>(v3554)
  t171 = extract<15:8>(v3554)
  t172 = extract<63:56>(v3730)
  t173 = extract<55:48>(v3730)
  t174 = extract<47:40>(v3730)
  t175 = extract<39:32>(v3730)
  t176 = extract<31:24>(v3730)
  t177 = extract<23:16>(v3730)
  t178 = extract<15:8>(v3730)
  t179 = extract<63:56>(v3743)
  t180 = extract<55:48>(v3743)
  t181 = extract<47:40>(v3743)
  t182 = extract<39:32>(v3743)
  t183 = extract<31:24>(v3743)
  t184 = extract<23:16>(v3743)
  t185 = extract<15:8>(v3743)
  t186 = extract<63:56>(v3782)
  t187 = extract<55:48>(v3782)
  t188 = extract<47:40>(v3782)
  t189 = extract<39:32>(v3782)
  t190 = extract<31:24>(v3782)
  t191 = extract<23:16>(v3782)
  t192 = extract<15:8>(v3782)
  t193 = extract<63:56>(v3795)
  t194 = extract<55:48>(v3795)
  t195 = extract<47:40>(v3795)
  t196 = extract<39:32>(v3795)
  t197 = extract<31:24>(v3795)
  t198 = extract<23:16>(v3795)
  t199 = extract<15:8>(v3795)
  t200 = extract<63:56>(v3821)
  t201 = extract<55:48>(v3821)
  t202 = extract<47:40>(v3821)
  t203 = extract<39:32>(v3821)
  t204 = extract<31:24>(v3821)
  t205 = extract<23:16>(v3821)
  t206 = extract<15:8>(v3821)
  t207 = extract<63:56>(v3847)
  t208 = extract<55:48>(v3847)
  t209 = extract<47:40>(v3847)
  t210 = extract<39:32>(v3847)
  t211 = extract<31:24>(v3847)
  t212 = extract<23:16>(v3847)
  t213 = extract<15:8>(v3847)
  t214 = extract<63:56>(v3860)
  t215 = extract<55:48>(v3860)
  t216 = extract<47:40>(v3860)
  t217 = extract<39:32>(v3860)
  t218 = extract<31:24>(v3860)
  t219 = extract<23:16>(v3860)
  t220 = extract<15:8>(v3860)
  t221 = extract<63:56>(v3873)
  t222 = extract<55:48>(v3873)
  t223 = extract<47:40>(v3873)
  t224 = extract<39:32>(v3873)
  t225 = extract<31:24>(v3873)
  t226 = extract<23:16>(v3873)
  t227 = extract<15:8>(v3873)
  t228 = extract<63:56>(v3912)
  t229 = extract<55:48>(v3912)
  t230 = extract<47:40>(v3912)
  t231 = extract<39:32>(v3912)
  t232 = extract<31:24>(v3912)
  t233 = extract<23:16>(v3912)
  t234 = extract<15:8>(v3912)
  t235 = extract<63:56>(v11837)
  t236 = extract<55:48>(v11837)
  t237 = extract<47:40>(v11837)
  t238 = extract<39:32>(v11837)
  t239 = extract<31:24>(v11837)
  t240 = extract<23:16>(v11837)
  t241 = extract<15:8>(v11837)
  t242 = extract<63:56>(v11916)
  t243 = extract<55:48>(v11916)
  t244 = extract<47:40>(v11916)
  t245 = extract<39:32>(v11916)
  t246 = extract<31:24>(v11916)
  t247 = extract<23:16>(v11916)
  t248 = extract<15:8>(v11916)
  t249 = extract<63:56>(v15905)
  t250 = extract<55:48>(v15905)
  t251 = extract<47:40>(v15905)
  t252 = extract<39:32>(v15905)
  t253 = extract<31:24>(v15905)
  t254 = extract<23:16>(v15905)
  t255 = extract<15:8>(v15905)
  t256 = extract<63:56>(v16200)
  t257 = extract<55:48>(v16200)
  t258 = extract<47:40>(v16200)
  t259 = extract<39:32>(v16200)
  t260 = extract<31:24>(v16200)
  t261 = extract<23:16>(v16200)
  t262 = extract<15:8>(v16200)
  t263 = extract<63:56>(v16287)
  t264 = extract<55:48>(v16287)
  t265 = extract<47:40>(v16287)
  t266 = extract<39:32>(v16287)
  t267 = extract<31:24>(v16287)
  t268 = extract<23:16>(v16287)
  t269 = extract<15:8>(v16287)
  t270 = extract<63:56>(v16471)
  t271 = extract<55:48>(v16471)
  t272 = extract<47:40>(v16471)
  t273 = extract<39:32>(v16471)
  t274 = extract<31:24>(v16471)
  t275 = extract<23:16>(v16471)
  t276 = extract<15:8>(v16471)
  t277 = extract<63:56>(v16582)
  t278 = extract<55:48>(v16582)
  t279 = extract<47:40>(v16582)
  t280 = extract<39:32>(v16582)
  t281 = extract<31:24>(v16582)
  t282 = extract<23:16>(v16582)
  t283 = extract<15:8>(v16582)
  t284 = extract<63:56>(v22862)
  t285 = extract<55:48>(v22862)
  t286 = extract<47:40>(v22862)
  t287 = extract<39:32>(v22862)
  t288 = extract<31:24>(v22862)
  t289 = extract<23:16>(v22862)
  t290 = extract<15:8>(v22862)
  t291 = extract<63:56>(v22916)
  t292 = extract<55:48>(v22916)
  t293 = extract<47:40>(v22916)
  t294 = extract<39:32>(v22916)
  t295 = extract<31:24>(v22916)
  t296 = extract<23:16>(v22916)
  t297 = extract<15:8>(v22916)
  t298 = extract<63:56>(v23041)
  t299 = extract<55:48>(v23041)
  t300 = extract<47:40>(v23041)
  t301 = extract<39:32>(v23041)
  t302 = extract<31:24>(v23041)
  t303 = extract<23:16>(v23041)
  t304 = extract<15:8>(v23041)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142793bb1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14063e313: mov rbp, rsp
    rbp = v2770;

    // 0x14063e316: sub rsp, 0x470
    rsp = 0x7fff001fe9c0;

    // 0x14063e31d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14063e325: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14063e34d: mov r8, rsi
    r8 = v2822;

    // 0x14063e36a: mov rdi, rsi
    rdi = v2854;

    // 0x14063e37b: mov rcx, rdx
    rcx = v2869;

    // 0x14063e37e: mov r10, rdx
    r10 = v2869;

    // 0x14063e384: mov rdx, rcx
    rdx = v2875;

    // 0x14063e397: imul rsi, rdi
    rsi = v2895;

    // 0x14063e3d6: mov rsi, r8
    rsi = v2824;

    // 0x14063e3d9: or rsi, r14
    rsi = v2963;

    // 0x14063e3f0: mov rcx, rax
    rcx = v2792;

    // 0x14063e3fd: add r15, rdi
    r15 = v3009;

    // 0x14063e420: mov rdi, rax
    rdi = v3052;

    // 0x14063e44d: mov rcx, r8
    rcx = v3111;

    // 0x14063e460: mov rcx, r8
    rcx = v3111;

    // 0x14063e470: mov rcx, r8
    rcx = v3111;

    // 0x14063e493: mov rcx, r8
    rcx = v3111;

    // 0x14063e4b5: mov rcx, r8
    rcx = v3111;

    // 0x14063e4c7: or rax, rcx
    rax = v3299;

    // 0x14063e4ca: mov rcx, r8
    rcx = v3111;

    // 0x14063e4e9: or rax, rcx
    rax = v3333;

    // 0x14063e4ec: mov rcx, r8
    rcx = v3111;

    // 0x14063e50b: or rax, rcx
    rax = v3376;

    // 0x14063e50e: mov r10, rax
    r10 = v3392;

    // 0x14063e511: mov rax, r8
    rax = v3111;

    // 0x14063e518: mov rcx, rax
    rcx = v3403;

    // 0x14063e533: or r10, rcx
    r10 = v3423;

    // 0x14063e536: mov r8, r10
    r8 = v3439;

    // 0x14063e54d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14063e563: sub r9, rcx
    r9 = t1;

    // 0x14063e56a: sub r9, rsi
    r9 = t2;

    // 0x14063e577: mov r11, r8
    r11 = v3446;

    // 0x14063e57a: mov rsi, r8
    rsi = v3446;

    // 0x14063e57d: xor r11, r10
    r11 = v3510;

    // 0x14063e584: mov rcx, r11
    rcx = v3523;

    // 0x14063e58b: mov r8, r11
    r8 = v3523;

    // 0x14063e59f: add rcx, r9
    rcx = t3;

    // 0x14063e5b7: mov r10, rsi
    r10 = v3514;

    // 0x14063e5ba: xor r10, r9
    r10 = v3584;

    // 0x14063e5c1: mov rcx, r10
    rcx = v3595;

    // 0x14063e5c8: mov r11, r10
    r11 = v3595;

    // 0x14063e5e4: mov rbx, qword ptr [rbp - 8]
    rbx = v3092;

    // 0x14063e5ec: mov r14, qword ptr [rbp - 0x28]
    r14 = v3212;

    // 0x14063e5f0: mov rcx, r14
    rcx = v3656;

    // 0x14063e610: mov r10, r11
    r10 = v3631;

    // 0x14063e620: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14063e62b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14063e637: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14063e655: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14063e661: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14063e670: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14063e67f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14063e68e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14063e69a: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14063e6a9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14063e6b8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14063e6e5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14063e740: mov r8, rsi
    r8 = v3514;

    // 0x14063e743: xor r8, rax
    r8 = v3972;

    // 0x14063e74a: mov rcx, r8
    rcx = v3994;

    // 0x14063e751: mov r9, r8
    r9 = v3994;

    // 0x14063e799: xor rsi, r9
    rsi = v4081;

    // 0x14063e7a0: mov rcx, rsi
    rcx = v4090;

    // 0x14063e7a7: mov rdx, rsi
    rdx = v4090;

    // 0x14063e7e7: mov rax, r14
    rax = v3656;

    // 0x14063e7ff: mov r15, qword ptr [rbp - 0x128]
    r15 = v3111;

    // 0x14063e813: mov rax, r14
    rax = v3656;

    // 0x14063e848: mov r11, qword ptr [rbp - 0x48]
    r11 = v3769;

    // 0x14063e856: mov r10, rdx
    r10 = v4325;

    // 0x14063e85c: mov rax, rdx
    rax = v4337;

    // 0x14063e85f: mov r8, rdx
    r8 = v4337;

    // 0x14063e86d: or rdi, rax
    rdi = v4354;

    // 0x14063e870: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x14063e87f: mov rax, r14
    rax = v3656;

    // 0x14063e88d: mov rcx, r11
    rcx = v4321;

    // 0x14063e897: mov rdx, r10
    rdx = v4335;

    // 0x14063e8a0: mov r10, r11
    r10 = v4321;

    // 0x14063e8ff: or rdi, r11
    rdi = v4551;

    // 0x14063e96c: or rdi, rax
    rdi = v4729;

    // 0x14063e96f: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14063e98b: mov r14, qword ptr [rbp - 0x38]
    r14 = v4158;

    // 0x14063e9a8: or rdi, rcx
    rdi = v4787;

    // 0x14063e9c0: mov rdx, r14
    rdx = v4781;

    // 0x14063e9fb: or rdi, r9
    rdi = v4901;

    // 0x14063ea3c: or rdi, rax
    rdi = v5009;

    // 0x14063ea3f: mov rdx, qword ptr [rbp - 8]
    rdx = v3756;

    // 0x14063ea65: mov rcx, r8
    rcx = v5068;

    // 0x14063ea79: or rdi, rcx
    rdi = v5085;

    // 0x14063eac6: or rdi, r9
    rdi = v5195;

    // 0x14063eb07: or rdi, rax
    rdi = v5303;

    // 0x14063eb10: mov r12, qword ptr [rbp - 0x60]
    r12 = v4412;

    // 0x14063eb1f: mov rax, rcx
    rax = v5354;

    // 0x14063eb22: mov r8, rcx
    r8 = v5354;

    // 0x14063eb3d: or rdi, rax
    rdi = v5371;

    // 0x14063eb54: mov r11, r10
    r11 = v4426;

    // 0x14063eb5d: mov r10, r13
    r10 = v4444;

    // 0x14063eba5: or rdi, r8
    rdi = v5532;

    // 0x14063ebae: mov r13, r11
    r13 = v5427;

    // 0x14063ec13: or rdi, rax
    rdi = v5716;

    // 0x14063ec20: mov rax, rdi
    rax = v5732;

    // 0x14063ec23: mov r8, rdi
    r8 = v5732;

    // 0x14063ec26: xor rax, r9
    rax = v5739;

    // 0x14063ec2d: mov rcx, rax
    rcx = v5752;

    // 0x14063ec34: mov rsi, rax
    rsi = v5752;

    // 0x14063ec41: mov rdi, rsi
    rdi = v5781;

    // 0x14063ec4e: mov rsi, r8
    rsi = v5743;

    // 0x14063ec51: mov r15, r8
    r15 = v5743;

    // 0x14063ec54: xor rsi, rax
    rsi = v5790;

    // 0x14063ec5b: mov rcx, rsi
    rcx = v5803;

    // 0x14063ec62: mov r8, rsi
    r8 = v5803;

    // 0x14063ec9e: mov rsi, r15
    rsi = v5794;

    // 0x14063eca8: xor rsi, rax
    rsi = v5882;

    // 0x14063ecaf: mov rcx, rsi
    rcx = v5904;

    // 0x14063ecb6: mov r8, rsi
    r8 = v5904;

    // 0x14063ed06: mov rsi, r15
    rsi = v5794;

    // 0x14063ed09: xor rsi, rax
    rsi = v6005;

    // 0x14063ed10: mov rcx, rsi
    rcx = v6016;

    // 0x14063ed17: mov r8, rsi
    r8 = v6016;

    // 0x14063ed50: mov r14, rdx
    r14 = v5032;

    // 0x14063ede2: mov r15, r13
    r15 = v5564;

    // 0x14063edeb: mov r13, r12
    r13 = v5335;

    // 0x14063eeaa: mov r8, qword ptr [rbp - 0x28]
    r8 = v3212;

    // 0x14063eeb4: mov r9, qword ptr [rbp - 0x38]
    r9 = v4158;

    // 0x14063eec6: mov rdi, rcx
    rdi = v6749;

    // 0x14063eee8: mov r11, r8
    r11 = v6719;

    // 0x14063efc7: mov rcx, r10
    rcx = v5438;

    // 0x14063efca: mov r14, r10
    r14 = v5438;

    // 0x14063efd1: mov rsi, r13
    rsi = v6383;

    // 0x14063f00a: mov rdx, r13
    rdx = v6383;

    // 0x14063f01a: mov rdx, r14
    rdx = v7184;

    // 0x14063f050: mov r9, qword ptr [rbp - 8]
    r9 = v3756;

    // 0x14063f060: mov rax, rsi
    rax = v7410;

    // 0x14063f063: mov rdi, rsi
    rdi = v7410;

    // 0x14063f071: or r12, rax
    r12 = v7427;

    // 0x14063f07b: mov rsi, r9
    rsi = v7391;

    // 0x14063f07e: mov r10, r9
    r10 = v7391;

    // 0x14063f0bf: or r12, r8
    r12 = v7538;

    // 0x14063f0c5: mov r8, r10
    r8 = v7458;

    // 0x14063f119: or r12, rax
    r12 = v7695;

    // 0x14063f126: mov rcx, r13
    rcx = v6383;

    // 0x14063f13b: mov rdi, rcx
    rdi = v7742;

    // 0x14063f13e: mov rcx, rdx
    rcx = v7750;

    // 0x14063f152: or r12, rcx
    r12 = v7767;

    // 0x14063f155: mov rcx, r14
    rcx = v7184;

    // 0x14063f171: mov rcx, r14
    rcx = v7184;

    // 0x14063f17f: mov rcx, r13
    rcx = v6383;

    // 0x14063f1b8: or r12, rdi
    r12 = v7921;

    // 0x14063f1bb: mov rdi, r13
    rdi = v6383;

    // 0x14063f1cb: mov rdi, r14
    rdi = v7184;

    // 0x14063f206: or r12, rax
    r12 = v8049;

    // 0x14063f209: mov rax, r10
    rax = v7458;

    // 0x14063f210: mov rcx, r14
    rcx = v7184;

    // 0x14063f21c: mov rax, rdx
    rax = v8098;

    // 0x14063f237: or r12, rax
    r12 = v8113;

    // 0x14063f23f: mov rsi, r10
    rsi = v7458;

    // 0x14063f246: mov rax, r14
    rax = v7184;

    // 0x14063f285: or r12, rdi
    r12 = v8249;

    // 0x14063f28b: mov rdi, r10
    rdi = v7458;

    // 0x14063f292: mov r8, r14
    r8 = v7184;

    // 0x14063f2e1: or r12, rax
    r12 = v8415;

    // 0x14063f2e4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3212;

    // 0x14063f2ed: mov r15, qword ptr [rbp - 0x38]
    r15 = v4158;

    // 0x14063f300: mov rax, r9
    rax = v8470;

    // 0x14063f314: or r12, rax
    r12 = v8474;

    // 0x14063f31d: mov rax, rcx
    rax = v8438;

    // 0x14063f320: mov r11, rcx
    r11 = v8438;

    // 0x14063f372: or r12, r9
    r12 = v8617;

    // 0x14063f37a: mov r9, r11
    r9 = v8514;

    // 0x14063f3cd: or r12, rax
    r12 = v8768;

    // 0x14063f3da: mov rdx, r12
    rdx = v8784;

    // 0x14063f3dd: xor rdx, rax
    rdx = v8791;

    // 0x14063f3e4: mov rcx, rdx
    rcx = v8802;

    // 0x14063f3eb: mov rsi, rdx
    rsi = v8802;

    // 0x14063f3f8: mov r8, rsi
    r8 = v8831;

    // 0x14063f405: mov rsi, r12
    rsi = v8784;

    // 0x14063f408: xor rsi, rdx
    rsi = v8840;

    // 0x14063f40f: mov rcx, rsi
    rcx = v8851;

    // 0x14063f416: mov rdi, rsi
    rdi = v8851;

    // 0x14063f44d: mov rdx, r12
    rdx = v8784;

    // 0x14063f450: xor rdx, rax
    rdx = v8928;

    // 0x14063f457: mov rcx, rdx
    rcx = v8939;

    // 0x14063f45e: mov rsi, rdx
    rsi = v8939;

    // 0x14063f498: mov rdx, r12
    rdx = v8784;

    // 0x14063f49b: xor rdx, rax
    rdx = v9023;

    // 0x14063f4a2: mov rcx, rdx
    rcx = v9034;

    // 0x14063f4a9: mov rsi, rdx
    rsi = v9034;

    // 0x14063f4d5: mov r14, qword ptr [rbp - 0x48]
    r14 = v3769;

    // 0x14063f4d9: mov rcx, r14
    rcx = v9107;

    // 0x14063f4ec: mov rdx, r13
    rdx = v6383;

    // 0x14063f506: mov r10, qword ptr [rbp - 0x30]
    r10 = v7184;

    // 0x14063f50a: mov rsi, r10
    rsi = v9172;

    // 0x14063f533: mov r9, r8
    r9 = v9219;

    // 0x14063f53f: mov r8, r13
    r8 = v6383;

    // 0x14063f57a: mov r11, qword ptr [rbp - 8]
    r11 = v3756;

    // 0x14063f57e: mov rax, r11
    rax = v9352;

    // 0x14063f585: mov rdx, r10
    rdx = v9172;

    // 0x14063f59b: mov r9, rax
    r9 = v9399;

    // 0x14063f5a5: mov rsi, r11
    rsi = v9352;

    // 0x14063f5ac: mov rax, r10
    rax = v9172;

    // 0x14063f605: mov r8, r10
    r8 = v9172;

    // 0x14063f662: mov r14, qword ptr [rbp - 0x60]
    r14 = v4412;

    // 0x14063f666: mov rax, r14
    rax = v9732;

    // 0x14063f67a: mov rbx, rax
    rbx = v9745;

    // 0x14063f68d: mov r11, r10
    r11 = v9172;

    // 0x14063f6a1: mov r9, r10
    r9 = v9172;

    // 0x14063f6a8: mov rdi, r14
    rdi = v9732;

    // 0x14063f6df: mov rbx, r14
    rbx = v9732;

    // 0x14063f720: mov r8, qword ptr [rbp - 8]
    r8 = v3756;

    // 0x14063f7c3: mov rcx, r8
    rcx = v10039;

    // 0x14063f7cf: mov rcx, qword ptr [rbp - 0x200]
    rcx = v7792;

    // 0x14063f7e2: mov rdi, rcx
    rdi = v10315;

    // 0x14063f7e5: mov rcx, rdx
    rcx = v10323;

    // 0x14063f7ec: or r13, rcx
    r13 = v10340;

    // 0x14063f81c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7837;

    // 0x14063f837: or r13, rdi
    r13 = v10449;

    // 0x14063f873: or r13, rax
    r13 = v10548;

    // 0x14063f876: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3769;

    // 0x14063f883: mov rcx, r14
    rcx = v9732;

    // 0x14063f898: mov rsi, rcx
    rsi = v10588;

    // 0x14063f89b: mov rcx, rdx
    rcx = v10596;

    // 0x14063f8af: or r13, rcx
    r13 = v10613;

    // 0x14063f8c0: mov rdx, r14
    rdx = v9732;

    // 0x14063f8fa: or r13, r8
    r13 = v10736;

    // 0x14063f937: or r13, rax
    r13 = v10842;

    // 0x14063f93a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3212;

    // 0x14063f946: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4158;

    // 0x14063f96a: or r13, rcx
    r13 = v10886;

    // 0x14063f97d: mov r10, rdi
    r10 = v10871;

    // 0x14063f9b6: or r13, r8
    r13 = v11007;

    // 0x14063f9b9: mov rsi, r10
    rsi = v10932;

    // 0x14063f9f5: or r13, rax
    r13 = v11115;

    // 0x14063f9f8: mov rdi, qword ptr [rbp - 8]
    rdi = v3756;

    // 0x14063f9fc: mov rax, rdi
    rax = v11129;

    // 0x14063fa0b: mov rax, rdx
    rax = v11150;

    // 0x14063fa0e: mov rsi, rdx
    rsi = v11150;

    // 0x14063fa29: or r13, rax
    r13 = v11167;

    // 0x14063fa32: mov rdx, rdi
    rdx = v11129;

    // 0x14063fa35: mov r10, rdi
    r10 = v11129;

    // 0x14063fa7d: or r13, r8
    r13 = v11305;

    // 0x14063facc: or r13, rax
    r13 = v11445;

    // 0x14063fad9: mov rsi, r13
    rsi = v11452;

    // 0x14063fadc: xor rsi, rdx
    rsi = v11459;

    // 0x14063fae3: mov rcx, rsi
    rcx = v11470;

    // 0x14063faea: mov rax, rsi
    rax = v11470;

    // 0x14063fafe: mov rdi, r13
    rdi = v11452;

    // 0x14063fb01: xor rdi, r8
    rdi = v11499;

    // 0x14063fb08: mov rcx, rdi
    rcx = v11510;

    // 0x14063fb0f: mov r9, rdi
    r9 = v11510;

    // 0x14063fb4b: mov rdx, r13
    rdx = v11452;

    // 0x14063fb4e: xor rdx, rax
    rdx = v11596;

    // 0x14063fb55: mov rcx, rdx
    rcx = v11607;

    // 0x14063fb5c: mov rsi, rdx
    rsi = v11607;

    // 0x14063fb95: mov rdx, r13
    rdx = v11452;

    // 0x14063fb98: xor rdx, rax
    rdx = v11693;

    // 0x14063fb9f: mov rcx, rdx
    rcx = v11704;

    // 0x14063fba6: mov rsi, rdx
    rsi = v11704;

    // 0x14063fbfa: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3468;

    // 0x14063fc08: sub rcx, rdx
    rcx = t4;

    // 0x14063fc0f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3450;

    // 0x14063fc16: add rsi, rcx
    rsi = t5;

    // 0x14063fc23: add rcx, rsi
    rcx = t6;

    // 0x14063fc26: add rcx, rax
    rcx = v11868;

    // 0x14063fc3b: mov rax, qword ptr [rbp - 0x80]
    rax = v3483;

    // 0x14063fc3f: sub rax, rsi
    rax = t7;

    // 0x14063fc4c: add rsi, rax
    rsi = t8;

    // 0x14063fcae: mov rsi, rdi
    rsi = v12009;

    // 0x14063fcc3: mov r14, rsi
    r14 = v12077;

    // 0x14063fccd: mov rcx, r14
    rcx = v12102;

    // 0x14063fcd4: mov r11, r14
    r11 = v12102;

    // 0x14063fcdb: shr r11, cl
    r11 = v12117;

    // 0x14063fce8: mov r9, rsi
    r9 = v12077;

    // 0x14063fcf2: mov rcx, r9
    rcx = v12142;

    // 0x14063fcf9: mov rdi, r9
    rdi = v12142;

    // 0x14063fd0d: mov r8, rsi
    r8 = v12077;

    // 0x14063fd1e: mov rcx, r8
    rcx = v12193;

    // 0x14063fd25: mov rdx, r8
    rdx = v12193;

    // 0x14063fd40: mov rcx, rsi
    rcx = v12231;

    // 0x14063fd47: mov rax, rsi
    rax = v12231;

    // 0x14063fd57: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2794;

    // 0x14063fdbe: or rdi, r9
    rdi = v12343;

    // 0x14063fde2: or rdx, rdi
    rdx = v12379;

    // 0x14063fdf2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11886;

    // 0x14063fdf6: add rdx, qword ptr [rbp - 8]
    rdx = t9;

    // 0x14063fe04: add rcx, rdx
    rcx = t10;

    // 0x14063fe19: mov dl, byte ptr [rbp - 0x1e8]
    rdx = t11;

    // 0x14063fe1f: or dl, byte ptr [rbp - 0xd8]
    rdx = t12;

    // 0x14063fe25: or dl, byte ptr [rbp - 0xe0]
    rdx = t13;

    // 0x14063fe2b: or dl, byte ptr [rbp - 0x3c]
    rdx = t14;

    // 0x14063fe2e: or dl, byte ptr [rbp - 0x40]
    rdx = t15;

    // 0x14063fe31: or dl, byte ptr [rbp - 0xd0]
    rdx = t16;

    // 0x14063fe37: or dl, byte ptr [rbp - 0x70]
    rdx = t17;

    // 0x14063fe3a: or dl, byte ptr [rbp - 0x68]
    rdx = t18;

    // 0x14063fe3d: or dl, byte ptr [rbp - 0xb8]
    rdx = t19;

    // 0x14063fe43: or dl, al
    rdx = t20;

    // 0x14063fe4f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11916;

    // 0x14063fe53: imul rdx, rax
    rdx = v12583;

    // 0x14063fe57: add rcx, rdx
    rcx = t21;

    // 0x14063fe5a: mov r10, rcx
    r10 = v12589;

    // 0x14063fe67: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x14063fe83: mov rax, rcx
    rax = v12623;

    // 0x14063fe86: mov rbx, rcx
    rbx = v12623;

    // 0x14063fe9a: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3953;

    // 0x14063fea1: mov r8, r9
    r8 = v12656;

    // 0x14063fea4: xor r8, rdi
    r8 = v12654;

    // 0x14063feab: mov rcx, r8
    rcx = v12667;

    // 0x14063feb2: mov r15, r8
    r15 = v12667;

    // 0x14063fede: mov rdi, r9
    rdi = v12656;

    // 0x14063fee1: xor rdi, rax
    rdi = v12728;

    // 0x14063fee8: mov rcx, rdi
    rcx = v12739;

    // 0x14063feef: mov r8, rdi
    r8 = v12739;

    // 0x14063fef6: shr r8, cl
    r8 = v12754;

    // 0x14063ff32: mov rsi, r9
    rsi = v12656;

    // 0x14063ff35: mov r8, r9
    r8 = v12656;

    // 0x14063ff38: xor r8, rax
    r8 = v12830;

    // 0x14063ff3f: mov rcx, r8
    rcx = v12843;

    // 0x14063ff46: mov r9, r8
    r9 = v12843;

    // 0x14063ff75: or rcx, rdi
    rcx = v12810;

    // 0x14063ff85: mov r8, rsi
    r8 = v12832;

    // 0x14063ff88: xor r8, rdi
    r8 = v12935;

    // 0x14063ff8f: mov rcx, r8
    rcx = v12946;

    // 0x14063ff96: mov r9, r8
    r9 = v12946;

    // 0x14063ffcb: mov r14, rcx
    r14 = v13027;

    // 0x14063ffdf: mov r9, rbx
    r9 = v12633;

    // 0x14063ffef: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3834;

    // 0x14063fff3: mov rbx, rsi
    rbx = v13068;

    // 0x14063fff6: xor rbx, r10
    rbx = v13066;

    // 0x14063fffd: mov rcx, rbx
    rcx = v13079;

    // 0x140640004: mov rdi, rbx
    rdi = v13079;

    // 0x14064002c: mov rbx, rsi
    rbx = v13068;

    // 0x14064002f: xor rbx, r10
    rbx = v13129;

    // 0x140640036: mov rcx, rbx
    rcx = v13140;

    // 0x14064003d: mov rdx, rbx
    rdx = v13140;

    // 0x14064004e: mov r9, qword ptr [rbp - 0x28]
    r9 = v12698;

    // 0x140640052: imul r9, r14
    r9 = v13180;

    // 0x14064007c: mov rbx, rsi
    rbx = v13068;

    // 0x14064007f: xor rbx, rdi
    rbx = v13222;

    // 0x140640086: mov rcx, rbx
    rcx = v13233;

    // 0x14064008d: mov r14, rbx
    r14 = v13233;

    // 0x1406400c3: or rcx, r10
    rcx = v13202;

    // 0x1406400da: xor rsi, r14
    rsi = v13343;

    // 0x1406400e1: mov rcx, rsi
    rcx = v13352;

    // 0x1406400e8: mov rbx, rsi
    rbx = v13352;

    // 0x140640126: imul r8, r14
    r8 = v13110;

    // 0x140640137: mov rbx, r9
    rbx = v13182;

    // 0x14064013a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v12603;

    // 0x140640155: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x14064015c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12623;

    // 0x140640170: imul r8, qword ptr [rbp - 8]
    r8 = v13508;

    // 0x140640178: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2854;

    // 0x140640183: sub rdi, rcx
    rdi = v13520;

    // 0x140640196: mov r11, r9
    r11 = v13465;

    // 0x1406401a3: add r11, rcx
    r11 = v13570;

    // 0x1406401a6: mov r8, qword ptr [rbp - 0x90]
    r8 = v2963;

    // 0x1406401b1: add r11, rax
    r11 = v13578;

    // 0x1406401e5: imul rsi, r10
    rsi = v13639;

    // 0x140640224: add rcx, rdi
    rcx = v13704;

    // 0x140640238: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3953;

    // 0x14064023f: mov rsi, rdx
    rsi = v13737;

    // 0x140640242: xor rsi, rax
    rsi = v13735;

    // 0x140640249: mov rcx, rsi
    rcx = v13748;

    // 0x140640250: mov rdi, rsi
    rdi = v13748;

    // 0x14064025d: mov r10, rdi
    r10 = v13777;

    // 0x14064026a: mov r8, rdx
    r8 = v13737;

    // 0x14064026d: mov r11, rdx
    r11 = v13737;

    // 0x140640270: xor r8, rdi
    r8 = v13786;

    // 0x140640277: mov rcx, r8
    rcx = v13799;

    // 0x14064027e: mov rsi, r8
    rsi = v13799;

    // 0x1406402a7: mov rdi, r11
    rdi = v13790;

    // 0x1406402aa: xor rdi, rdx
    rdi = v13861;

    // 0x1406402b1: mov rcx, rdi
    rcx = v13872;

    // 0x1406402b8: mov rax, rdi
    rax = v13872;

    // 0x1406402d6: mov rdi, r11
    rdi = v13790;

    // 0x1406402d9: xor rdi, rdx
    rdi = v13919;

    // 0x1406402e0: mov rcx, rdi
    rcx = v13930;

    // 0x1406402e7: mov r8, rdi
    r8 = v13930;

    // 0x140640322: imul rdx, qword ptr [rbp - 0x38]
    rdx = v13997;

    // 0x14064033a: mov r8, r11
    r8 = v13790;

    // 0x14064033d: xor r8, rdi
    r8 = v14025;

    // 0x140640344: mov rcx, r8
    rcx = v14036;

    // 0x14064034b: mov r10, r8
    r10 = v14036;

    // 0x140640376: mov r15, rcx
    r15 = v14097;

    // 0x140640387: mov rdi, r11
    rdi = v13790;

    // 0x14064038a: xor rdi, rsi
    rdi = v14117;

    // 0x140640391: mov rcx, rdi
    rcx = v14128;

    // 0x140640398: mov r8, rdi
    r8 = v14128;

    // 0x1406403b3: mov rax, r8
    rax = v14168;

    // 0x1406403d0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3834;

    // 0x1406403d4: mov rdi, rbx
    rdi = v14208;

    // 0x1406403d7: xor rdi, rsi
    rdi = v14206;

    // 0x1406403de: mov rcx, rdi
    rcx = v14219;

    // 0x1406403e5: mov rax, rdi
    rax = v14219;

    // 0x1406403fc: mov r11, rbx
    r11 = v14208;

    // 0x1406403ff: xor r11, r10
    r11 = v14255;

    // 0x140640406: mov rcx, r11
    rcx = v14266;

    // 0x14064040d: mov rdi, r11
    rdi = v14266;

    // 0x14064042f: mov r11, rbx
    r11 = v14208;

    // 0x140640432: mov r10, rbx
    r10 = v14208;

    // 0x140640435: xor r10, rsi
    r10 = v14317;

    // 0x14064043c: mov rcx, r10
    rcx = v14330;

    // 0x140640443: mov rbx, r10
    rbx = v14330;

    // 0x140640474: mov rbx, rsi
    rbx = v14395;

    // 0x140640488: mov rdi, r11
    rdi = v14319;

    // 0x14064048b: xor rdi, rsi
    rdi = v14415;

    // 0x140640492: mov rcx, rdi
    rcx = v14426;

    // 0x140640499: mov r10, rdi
    r10 = v14426;

    // 0x1406404d0: add r8, rdx
    r8 = v14005;

    // 0x1406404dd: mov rdx, r11
    rdx = v14319;

    // 0x1406404e0: xor rdx, rax
    rdx = v14530;

    // 0x1406404e7: mov rcx, rdx
    rcx = v14541;

    // 0x1406404ee: mov rdi, rdx
    rdi = v14541;

    // 0x14064050d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2854;

    // 0x140640528: imul rcx, rsi
    rcx = v14621;

    // 0x14064052c: mov rax, rdi
    rax = v14581;

    // 0x140640535: mov r11, rcx
    r11 = v14629;

    // 0x14064054c: mov r15, rcx
    r15 = v14666;

    // 0x140640559: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3514;

    // 0x140640560: xor rsi, rax
    rsi = v14676;

    // 0x140640567: mov rcx, rsi
    rcx = v14687;

    // 0x14064056e: mov rdx, rsi
    rdx = v14687;

    // 0x14064057f: mov rdi, rdx
    rdi = v14723;

    // 0x14064058c: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v5794;

    // 0x140640593: xor rsi, rax
    rsi = v14729;

    // 0x14064059a: mov rcx, rsi
    rcx = v14740;

    // 0x1406405a1: mov rdx, rsi
    rdx = v14740;

    // 0x1406405b2: mov rbx, rdi
    rbx = v14769;

    // 0x1406405c6: xor r12, r10
    r12 = v14789;

    // 0x1406405cd: mov rcx, r12
    rcx = v14798;

    // 0x1406405d4: mov rdi, r12
    rdi = v14798;

    // 0x1406405f3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x140640617: xor r13, r10
    r13 = v14888;

    // 0x14064061e: mov rcx, r13
    rcx = v14897;

    // 0x140640625: mov r12, r13
    r12 = v14897;

    // 0x14064064c: mov r13, r15
    r13 = v14674;

    // 0x14064064f: imul r13, r14
    r13 = v14984;

    // 0x14064065f: mov rax, qword ptr [rbp - 0x90]
    rax = v2963;

    // 0x140640668: mov rdx, rcx
    rdx = v15009;

    // 0x140640672: mov rcx, rbx
    rcx = v14776;

    // 0x140640692: sub rcx, r9
    rcx = v15055;

    // 0x1406406ac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11939;

    // 0x1406406b0: mov r14, rsi
    r14 = v15097;

    // 0x1406406b3: xor r14, rbx
    r14 = v15095;

    // 0x1406406ba: mov rcx, r14
    rcx = v15108;

    // 0x1406406c1: mov r10, r14
    r10 = v15108;

    // 0x1406406d5: mov r12, rsi
    r12 = v15097;

    // 0x1406406d8: xor r12, r15
    r12 = v15137;

    // 0x1406406df: mov rcx, r12
    rcx = v15148;

    // 0x1406406e6: mov rdi, r12
    rdi = v15148;

    // 0x140640707: mov r15, rax
    r15 = v15007;

    // 0x14064070e: mov r12, rcx
    r12 = v15201;

    // 0x140640736: mov r10, rsi
    r10 = v15097;

    // 0x140640739: xor r10, rax
    r10 = v15249;

    // 0x140640740: mov rcx, r10
    rcx = v15260;

    // 0x140640747: mov rbx, r10
    rbx = v15260;

    // 0x140640778: xor rsi, r10
    rsi = v15323;

    // 0x14064077f: mov rcx, rsi
    rcx = v15332;

    // 0x140640786: mov r14, rsi
    r14 = v15332;

    // 0x1406407ef: mov r10, rdi
    r10 = v15481;

    // 0x1406407fd: add rcx, r9
    rcx = v15498;

    // 0x140640800: add rcx, r11
    rcx = v15500;

    // 0x14064081a: add r8, r9
    r8 = v15534;

    // 0x14064081d: add r8, r11
    r8 = v15542;

    // 0x140640834: mov rbx, r10
    rbx = v15568;

    // 0x140640837: add rax, rdi
    rax = v15560;

    // 0x14064084b: mov r11, qword ptr [rbp - 0x50]
    r11 = v2794;

    // 0x14064085c: mov r8, qword ptr [rbp - 0x178]
    r8 = v3730;

    // 0x140640863: imul rax, r8
    rax = t22;

    // 0x140640867: sub rax, rcx
    rax = t23;

    // 0x140640874: add rax, rsi
    rax = t24;

    // 0x140640877: imul rax, qword ptr [rbp - 0x38]
    rax = v15629;

    // 0x14064087c: add rax, rcx
    rax = t25;

    // 0x140640889: mov rcx, r8
    rcx = v15613;

    // 0x14064088c: imul rdx, r8
    rdx = t26;

    // 0x140640890: sub rcx, rax
    rcx = t27;

    // 0x140640893: lea r8, [rcx + rsi]
    r8 = t28;

    // 0x1406408b0: mov rdi, r9
    rdi = v15673;

    // 0x1406408b3: sub rdi, rax
    rdi = t29;

    // 0x1406408b6: sub rdi, r8
    rdi = v15693;

    // 0x1406408c3: add r9, rdi
    r9 = t30;

    // 0x1406408c6: imul r9, qword ptr [rbp - 8]
    r9 = v15711;

    // 0x1406408cb: mov rdi, rsi
    rdi = v15627;

    // 0x1406408ce: sub rdi, rax
    rdi = t31;

    // 0x1406408d1: add rdx, rdi
    rdx = t32;

    // 0x1406408d4: sub rdx, r8
    rdx = v15733;

    // 0x1406408d7: sub rdx, r9
    rdx = t33;

    // 0x1406408da: mov r15, qword ptr [rbp - 0x48]
    r15 = v14966;

    // 0x1406408de: imul rdx, r15
    rdx = v15749;

    // 0x1406408e2: lea r10, [r8 + r9]
    r10 = v15719;

    // 0x1406408e6: sub rcx, r10
    rcx = t34;

    // 0x1406408e9: sub rcx, rdx
    rcx = t35;

    // 0x1406408ec: add rcx, rsi
    rcx = t36;

    // 0x1406408ef: add rdi, qword ptr [rbp - 0x1c0]
    rdi = t37;

    // 0x1406408f6: sub rdi, r8
    rdi = v15789;

    // 0x1406408f9: sub rdi, r9
    rdi = t38;

    // 0x1406408fc: add rax, r10
    rax = t39;

    // 0x1406408ff: sub rdi, rdx
    rdi = t40;

    // 0x140640902: add rax, rdx
    rax = t41;

    // 0x140640905: mov rdx, rcx
    rdx = v15781;

    // 0x140640908: mov r14, qword ptr [rbp - 0xc8]
    r14 = v15009;

    // 0x140640913: sub rdi, rdx
    rdi = v15821;

    // 0x140640916: sub rcx, rdx
    rcx = v15781;

    // 0x140640919: add rax, rdx
    rax = v15829;

    // 0x140640920: sub rcx, rdi
    rcx = v15853;

    // 0x140640923: add rax, rdi
    rax = v15861;

    // 0x140640930: add rdx, rax
    rdx = t42;

    // 0x140640937: mov r8, rbx
    r8 = v15579;

    // 0x14064093a: add rdx, rcx
    rdx = v15891;

    // 0x140640951: mov rbx, r11
    rbx = v15602;

    // 0x140640954: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3743;

    // 0x14064095b: sub rdx, rcx
    rdx = t43;

    // 0x140640968: add rax, rdx
    rax = t44;

    // 0x14064096b: mov rdx, r14
    rdx = v15839;

    // 0x14064096e: or rdx, qword ptr [rbp - 0x110]
    rdx = v2822;

    // 0x140640983: mov r11, qword ptr [rbp - 0x60]
    r11 = v14493;

    // 0x14064098a: mov rsi, qword ptr [rbp - 0x170]
    rsi = v13209;

    // 0x140640991: or rsi, qword ptr [rbp - 0x168]
    rsi = v13307;

    // 0x140640998: mov r9, qword ptr [rbp - 0x80]
    r9 = v13416;

    // 0x14064099c: or r9, rsi
    r9 = v15992;

    // 0x14064099f: mov rdi, r15
    rdi = v15757;

    // 0x1406409a5: mov rsi, r11
    rsi = v16010;

    // 0x1406409a8: or rsi, rdx
    rsi = v16017;

    // 0x1406409ab: or r9, rdx
    r9 = v15957;

    // 0x1406409ae: mov rdx, r8
    rdx = v15903;

    // 0x1406409b1: or rdx, r12
    rdx = v15214;

    // 0x1406409b4: mov r10, r14
    r10 = v15839;

    // 0x1406409b7: or r10, r15
    r10 = v15757;

    // 0x1406409ba: or r10, rdx
    r10 = v16044;

    // 0x1406409bd: mov r15, r10
    r15 = v16051;

    // 0x1406409c7: or r9, rdx
    r9 = v16035;

    // 0x1406409ce: mov r10, rdx
    r10 = v16035;

    // 0x1406409d1: or r10, rsi
    r10 = v16019;

    // 0x1406409d4: imul rsi, rax
    rsi = v15947;

    // 0x1406409e8: sub rdx, rsi
    rdx = t45;

    // 0x1406409f5: add rdi, rdx
    rdi = t46;

    // 0x1406409f8: sub rax, rsi
    rax = t47;

    // 0x1406409fb: add rsi, rcx
    rsi = t48;

    // 0x140640a02: sub rax, rdi
    rax = v16137;

    // 0x140640a05: add rsi, rdi
    rsi = v16145;

    // 0x140640a12: add rcx, rsi
    rcx = t49;

    // 0x140640a19: mov r13, r8
    r13 = v15903;

    // 0x140640a23: add rcx, rax
    rcx = v16175;

    // 0x140640a2d: mov r9, qword ptr [rbp - 8]
    r9 = v14601;

    // 0x140640a31: mov rcx, r9
    rcx = v16219;

    // 0x140640a34: or rcx, qword ptr [rbp - 0xa0]
    rcx = v16221;

    // 0x140640a3b: or rcx, qword ptr [rbp - 0x30]
    rcx = v16223;

    // 0x140640a3f: or rcx, qword ptr [rbp - 0x58]
    rcx = v16230;

    // 0x140640a43: mov r8, qword ptr [rbp - 0x28]
    r8 = v14097;

    // 0x140640a47: or rcx, r8
    rcx = v16237;

    // 0x140640a5e: imul rax, rcx
    rax = v16271;

    // 0x140640a6f: imul rcx, qword ptr [rbp - 0x1b0]
    rcx = v3782;

    // 0x140640a7e: or r11, qword ptr [rbp - 0x110]
    r11 = v16010;

    // 0x140640a9f: mov r15, qword ptr [rbp - 0x188]
    r15 = v3795;

    // 0x140640aa6: lea rdx, [rax + r15]
    rdx = t50;

    // 0x140640aaa: imul r11, rdx
    r11 = v16330;

    // 0x140640ab8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11939;

    // 0x140640abc: lea rsi, [rax + rdx]
    rsi = v16320;

    // 0x140640ac4: imul r15, rdi
    r15 = t51;

    // 0x140640ac8: add rdx, rax
    rdx = v16320;

    // 0x140640acb: add r15, rax
    r15 = t52;

    // 0x140640adb: sub rdx, r11
    rdx = t53;

    // 0x140640ae2: sub rsi, r11
    rsi = t54;

    // 0x140640ae5: sub rsi, rdx
    rsi = v16388;

    // 0x140640ae8: sub r15, r11
    r15 = t55;

    // 0x140640aeb: sub r15, rdx
    r15 = v16404;

    // 0x140640aee: add r11, rax
    r11 = t56;

    // 0x140640af1: add r11, rdx
    r11 = v16420;

    // 0x140640aff: sub r15, rsi
    r15 = v16412;

    // 0x140640b02: add r11, rsi
    r11 = v16428;

    // 0x140640b09: add r11, r15
    r11 = v16459;

    // 0x140640b29: add rdx, rcx
    rdx = v16496;

    // 0x140640b2c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x140640b62: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3821;

    // 0x140640b69: sub rcx, rax
    rcx = t57;

    // 0x140640b6c: imul r10, rcx
    r10 = v16570;

    // 0x140640b70: add r10, rax
    r10 = t58;

    // 0x140640b7a: mov rax, qword ptr [rbp - 0x30]
    rax = v12817;

    // 0x140640b7e: or rax, qword ptr [rbp - 0xa0]
    rax = v12906;

    // 0x140640b85: or rax, qword ptr [rbp - 0x58]
    rax = v13010;

    // 0x140640b97: mov r10, qword ptr [rbp - 0x78]
    r10 = v3834;

    // 0x140640b9f: or rax, r8
    rax = v16244;

    // 0x140640ba6: or rax, r9
    rax = v16219;

    // 0x140640bbf: add rdi, rdx
    rdi = v16623;

    // 0x140640bd8: add rcx, rax
    rcx = v16672;

    // 0x140640bdb: add r10, rax
    r10 = v16672;

    // 0x140640be3: add rdi, rcx
    rdi = v16702;

    // 0x140640be6: sub r10, rcx
    r10 = v16694;

    // 0x140640bf3: mov rdx, qword ptr [rbp - 0x318]
    rdx = v12077;

    // 0x140640bfa: mov rax, rdx
    rax = v16724;

    // 0x140640c01: add rax, r10
    rax = v16728;

    // 0x140640c08: add rdi, rax
    rdi = v16740;

    // 0x140640c0b: sub r10, rax
    r10 = v16714;

    // 0x140640c0e: mov rax, rdx
    rax = v16724;

    // 0x140640c11: add rax, r10
    rax = v16760;

    // 0x140640c18: add rdi, rax
    rdi = v16770;

    // 0x140640c1f: sub r10, rax
    r10 = v16752;

    // 0x140640c26: mov rax, qword ptr [rbp - 0x390]
    rax = v4888;

    // 0x140640c36: mov rcx, qword ptr [rbp - 0x380]
    rcx = v4996;

    // 0x140640c44: mov r14, qword ptr [rbp - 0x180]
    r14 = v4337;

    // 0x140640c5c: mov rax, qword ptr [rbp - 0x2b0]
    rax = v4538;

    // 0x140640c72: mov rax, qword ptr [rbp - 0x2a8]
    rax = v4716;

    // 0x140640c9a: mov rdx, r14
    rdx = v16933;

    // 0x140640c9d: xor rdx, rax
    rdx = v16940;

    // 0x140640ca4: mov rcx, rdx
    rcx = v16951;

    // 0x140640cab: mov rsi, rdx
    rsi = v16951;

    // 0x140640cbf: mov r8, r14
    r8 = v16933;

    // 0x140640cc2: xor r8, rdi
    r8 = v16980;

    // 0x140640cc9: mov rcx, r8
    rcx = v16991;

    // 0x140640cd0: mov r9, r8
    r9 = v16991;

    // 0x140640d02: mov rdi, r14
    rdi = v16933;

    // 0x140640d05: xor rdi, rdx
    rdi = v17058;

    // 0x140640d0c: mov rcx, rdi
    rcx = v17069;

    // 0x140640d13: mov r8, rdi
    r8 = v17069;

    // 0x140640d34: or rdx, rax
    rdx = v17051;

    // 0x140640d41: xor r14, rax
    r14 = v17132;

    // 0x140640d48: mov rcx, r14
    rcx = v17141;

    // 0x140640d4f: mov rdi, r14
    rdi = v17141;

    // 0x140640d56: shr rdi, cl
    rdi = v17156;

    // 0x140640d70: or rax, rdx
    rax = v17125;

    // 0x140640d77: mov rax, qword ptr [rbp - 0x328]
    rax = v10994;

    // 0x140640d87: mov rcx, qword ptr [rbp - 0x320]
    rcx = v11102;

    // 0x140640d95: mov r13, qword ptr [rbp - 0x388]
    r13 = v5354;

    // 0x140640dad: mov rax, qword ptr [rbp - 0x298]
    rax = v5519;

    // 0x140640dbd: mov rax, qword ptr [rbp - 0x280]
    rax = v5703;

    // 0x140640dda: mov r9, r13
    r9 = v17323;

    // 0x140640ddd: xor r9, r8
    r9 = v17330;

    // 0x140640de4: mov rcx, r9
    rcx = v17341;

    // 0x140640deb: mov r10, r9
    r10 = v17341;

    // 0x140640dff: mov rax, r13
    rax = v17323;

    // 0x140640e02: xor rax, r14
    rax = v17370;

    // 0x140640e09: mov rcx, rax
    rcx = v17381;

    // 0x140640e10: mov r11, rax
    r11 = v17381;

    // 0x140640e24: mov rsi, r13
    rsi = v17323;

    // 0x140640e27: xor rsi, rdx
    rsi = v17410;

    // 0x140640e2e: mov rcx, rsi
    rcx = v17421;

    // 0x140640e35: mov r15, rsi
    r15 = v17421;

    // 0x140640e49: xor r13, rbx
    r13 = v17450;

    // 0x140640e50: mov rcx, r13
    rcx = v17459;

    // 0x140640e57: mov r12, r13
    r12 = v17459;

    // 0x140640e96: or rcx, rax
    rcx = v17519;

    // 0x140640eb0: or rax, rcx
    rax = v17553;

    // 0x140640ed3: mov rdi, qword ptr [rbp - 0x350]
    rdi = v6749;

    // 0x140640f1e: mov r10, rdi
    r10 = v17717;

    // 0x140640f21: xor r10, r9
    r10 = v17724;

    // 0x140640f28: mov rcx, r10
    rcx = v17735;

    // 0x140640f2f: mov r11, r10
    r11 = v17735;

    // 0x140640f43: mov r12, rdi
    r12 = v17717;

    // 0x140640f46: xor r12, r15
    r12 = v17764;

    // 0x140640f4d: mov rcx, r12
    rcx = v17775;

    // 0x140640f54: mov r14, r12
    r14 = v17775;

    // 0x140640f68: mov rdx, rdi
    rdx = v17717;

    // 0x140640f6b: xor rdx, rax
    rdx = v17804;

    // 0x140640f72: mov rcx, rdx
    rcx = v17815;

    // 0x140640f79: mov rsi, rdx
    rsi = v17815;

    // 0x140640f8d: xor rdi, r13
    rdi = v17844;

    // 0x140640f94: mov rcx, rdi
    rcx = v17853;

    // 0x140640f9b: mov rbx, rdi
    rbx = v17853;

    // 0x140640fa2: shr rbx, cl
    rbx = v17868;

    // 0x140640fe1: or rax, rcx
    rax = v17929;

    // 0x140640ffb: or rcx, rax
    rcx = v17963;

    // 0x14064100a: mov rax, qword ptr [rbp - 0x340]
    rax = v8604;

    // 0x14064101a: mov rcx, qword ptr [rbp - 0x338]
    rcx = v8755;

    // 0x140641028: mov r12, qword ptr [rbp - 0x370]
    r12 = v7112;

    // 0x14064107b: mov r11, r12
    r11 = v18145;

    // 0x14064107e: xor r11, r10
    r11 = v18152;

    // 0x140641085: mov rcx, r11
    rcx = v18163;

    // 0x14064108c: mov r8, r11
    r8 = v18163;

    // 0x1406410a0: mov rax, r12
    rax = v18145;

    // 0x1406410a3: xor rax, r14
    rax = v18192;

    // 0x1406410aa: mov rcx, rax
    rcx = v18203;

    // 0x1406410b1: mov r15, rax
    r15 = v18203;

    // 0x1406410c5: mov rsi, r12
    rsi = v18145;

    // 0x1406410c8: xor rsi, rdx
    rsi = v18232;

    // 0x1406410cf: mov rcx, rsi
    rcx = v18243;

    // 0x1406410d6: mov rdi, rsi
    rdi = v18243;

    // 0x1406410ea: xor r12, rbx
    r12 = v18272;

    // 0x1406410f1: mov rcx, r12
    rcx = v18281;

    // 0x1406410f8: mov r9, r12
    r9 = v18281;

    // 0x140641137: or rcx, rax
    rcx = v18341;

    // 0x140641151: or rax, rcx
    rax = v18375;

    // 0x140641158: mov rax, qword ptr [rbp - 0x358]
    rax = v7750;

    // 0x140641162: mov r12, qword ptr [rbp - 0x250]
    r12 = v4237;

    // 0x140641174: mov rax, qword ptr [rbp - 0x278]
    rax = v7908;

    // 0x140641189: mov rax, qword ptr [rbp - 0x270]
    rax = v8036;

    // 0x1406411ab: mov rdi, r12
    rdi = v18495;

    // 0x1406411ae: xor rdi, rbx
    rdi = v18502;

    // 0x1406411b5: mov rcx, rdi
    rcx = v18513;

    // 0x1406411bc: mov r14, rdi
    r14 = v18513;

    // 0x1406411d0: mov r13, r12
    r13 = v18495;

    // 0x1406411d3: xor r13, r15
    r13 = v18542;

    // 0x1406411da: mov rcx, r13
    rcx = v18553;

    // 0x1406411e1: mov rax, r13
    rax = v18553;

    // 0x1406411f5: mov rsi, r12
    rsi = v18495;

    // 0x1406411f8: xor rsi, r9
    rsi = v18582;

    // 0x1406411ff: mov rcx, rsi
    rcx = v18593;

    // 0x140641206: mov rdx, rsi
    rdx = v18593;

    // 0x14064121a: xor r12, r8
    r12 = v18622;

    // 0x140641221: mov rcx, r12
    rcx = v18631;

    // 0x140641228: mov r10, r12
    r10 = v18631;

    // 0x14064126f: or rax, rcx
    rax = v18706;

    // 0x140641289: or rcx, rax
    rcx = v18740;

    // 0x140641297: mov rax, qword ptr [rbp - 0x330]
    rax = v10596;

    // 0x1406412a1: mov r14, qword ptr [rbp - 0x258]
    r14 = v4181;

    // 0x1406412b3: mov rax, qword ptr [rbp - 0x268]
    rax = v10723;

    // 0x1406412c8: mov rax, qword ptr [rbp - 0x260]
    rax = v10820;

    // 0x1406412ef: mov rdx, r14
    rdx = v18876;

    // 0x1406412f2: xor rdx, r15
    rdx = v18883;

    // 0x1406412f9: mov rcx, rdx
    rcx = v18894;

    // 0x140641300: mov r11, rdx
    r11 = v18894;

    // 0x140641314: mov rax, r14
    rax = v18876;

    // 0x140641317: xor rax, r12
    rax = v18923;

    // 0x14064131e: mov rcx, rax
    rcx = v18934;

    // 0x140641325: mov r13, rax
    r13 = v18934;

    // 0x140641339: mov rsi, r14
    rsi = v18876;

    // 0x14064133c: xor rsi, r8
    rsi = v18963;

    // 0x140641343: mov rcx, rsi
    rcx = v18974;

    // 0x14064134a: mov rdi, rsi
    rdi = v18974;

    // 0x14064135e: xor r14, rbx
    r14 = v19003;

    // 0x140641365: mov rcx, r14
    rcx = v19012;

    // 0x14064136c: mov r9, r14
    r9 = v19012;

    // 0x140641373: shr r9, cl
    r9 = v19027;

    // 0x1406413ab: or rcx, rax
    rcx = v19072;

    // 0x1406413c5: or rax, rcx
    rax = v19106;

    // 0x1406413d4: mov r15, qword ptr [rbp - 0x3c8]
    r15 = v3660;

    // 0x140641421: mov r11, r15
    r11 = v19228;

    // 0x140641424: xor r11, r8
    r11 = v19235;

    // 0x14064142b: mov rcx, r11
    rcx = v19246;

    // 0x140641432: mov r14, r11
    r14 = v19246;

    // 0x140641446: mov rax, r15
    rax = v19228;

    // 0x140641449: xor rax, r13
    rax = v19275;

    // 0x140641450: mov rcx, rax
    rcx = v19286;

    // 0x140641457: mov r12, rax
    r12 = v19286;

    // 0x14064146b: mov rsi, r15
    rsi = v19228;

    // 0x14064146e: xor rsi, rdx
    rsi = v19315;

    // 0x140641475: mov rcx, rsi
    rcx = v19326;

    // 0x14064147c: mov rdi, rsi
    rdi = v19326;

    // 0x140641499: xor r15, r10
    r15 = v19373;

    // 0x1406414a0: mov rcx, r15
    rcx = v19382;

    // 0x1406414a7: mov rbx, r15
    rbx = v19382;

    // 0x1406414ae: shr rbx, cl
    rbx = v19397;

    // 0x1406414e6: or rcx, rax
    rcx = v19442;

    // 0x140641500: or rax, rcx
    rax = v19476;

    // 0x140641515: mov rdx, qword ptr [rbp - 0x3d0]
    rdx = v4383;

    // 0x14064154a: mov r11, rdx
    r11 = v19587;

    // 0x14064154d: xor r11, r9
    r11 = v19594;

    // 0x140641554: mov rcx, r11
    rcx = v19605;

    // 0x14064155b: mov r14, r11
    r14 = v19605;

    // 0x14064156f: mov r13, rdx
    r13 = v19587;

    // 0x140641572: xor r13, rax
    r13 = v19634;

    // 0x140641579: mov rcx, r13
    rcx = v19645;

    // 0x140641580: mov r12, r13
    r12 = v19645;

    // 0x140641594: mov rsi, rdx
    rsi = v19587;

    // 0x140641597: xor rsi, r8
    rsi = v19674;

    // 0x14064159e: mov rcx, rsi
    rcx = v19685;

    // 0x1406415a5: mov rdi, rsi
    rdi = v19685;

    // 0x1406415b9: xor rdx, rbx
    rdx = v19714;

    // 0x1406415c0: mov rcx, rdx
    rcx = v19723;

    // 0x1406415c7: mov r15, rdx
    r15 = v19723;

    // 0x140641606: or rcx, rax
    rcx = v19783;

    // 0x140641624: or rax, rcx
    rax = v19817;

    // 0x140641658: mov r13d, 0x3fff
    r13 = 0x3fff;

    // 0x140641676: mov rdx, r14
    rdx = v19936;

    // 0x140641679: xor rdx, rax
    rdx = v19943;

    // 0x140641680: mov rcx, rdx
    rcx = v19954;

    // 0x140641687: mov rsi, rdx
    rsi = v19954;

    // 0x1406416a2: mov rdi, r14
    rdi = v19936;

    // 0x1406416a5: xor rdi, rdx
    rdi = v19994;

    // 0x1406416ac: mov rcx, rdi
    rcx = v20005;

    // 0x1406416b3: mov rax, rdi
    rax = v20005;

    // 0x1406416de: mov rdi, r14
    rdi = v19936;

    // 0x1406416e1: xor rdi, rsi
    rdi = v20061;

    // 0x1406416e8: mov rcx, rdi
    rcx = v20072;

    // 0x1406416ef: mov r8, rdi
    r8 = v20072;

    // 0x14064171a: xor r14, rdi
    r14 = v20128;

    // 0x140641721: mov rcx, r14
    rcx = v20137;

    // 0x140641728: mov r8, r14
    r8 = v20137;

    // 0x140641732: or rsi, rdx
    rsi = v20054;

    // 0x140641759: or rax, rsi
    rax = v20166;

    // 0x140641774: mov r10, qword ptr [rbp - 0x130]
    r10 = v3281;

    // 0x1406417bd: mov rdi, r10
    rdi = v20337;

    // 0x1406417c0: xor rdi, rsi
    rdi = v20344;

    // 0x1406417c7: mov rcx, rdi
    rcx = v20355;

    // 0x1406417ce: mov rdx, rdi
    rdx = v20355;

    // 0x1406417e2: mov r11, r10
    r11 = v20337;

    // 0x1406417e5: xor r11, r8
    r11 = v20384;

    // 0x1406417ec: mov rcx, r11
    rcx = v20395;

    // 0x1406417f3: mov rax, r11
    rax = v20395;

    // 0x140641825: mov rdi, r10
    rdi = v20337;

    // 0x140641828: xor rdi, rdx
    rdi = v20462;

    // 0x14064182f: mov rcx, rdi
    rcx = v20473;

    // 0x140641836: mov r8, rdi
    r8 = v20473;

    // 0x140641857: or rdx, rsi
    rdx = v20455;

    // 0x140641864: xor r10, rsi
    r10 = v20536;

    // 0x14064186b: mov rcx, r10
    rcx = v20545;

    // 0x140641872: mov rdi, r10
    rdi = v20545;

    // 0x140641896: or rax, rdx
    rax = v20529;

    // 0x14064189d: mov rax, qword ptr [rbp - 0x3d8]
    rax = v5068;

    // 0x1406418a7: mov rcx, qword ptr [rbp - 0x3e0]
    rcx = v3403;

    // 0x1406418b2: mov rax, qword ptr [rbp - 0x2e0]
    rax = v5182;

    // 0x1406418c1: mov rax, qword ptr [rbp - 0x2d8]
    rax = v5290;

    // 0x1406418d3: mov r15d, 0xffff
    r15 = 0xffff;

    // 0x1406418e3: mov rsi, rcx
    rsi = v20688;

    // 0x1406418e6: mov rbx, rcx
    rbx = v20688;

    // 0x1406418e9: xor rsi, rax
    rsi = v20697;

    // 0x1406418f0: mov rcx, rsi
    rcx = v20710;

    // 0x1406418f7: mov rdx, rsi
    rdx = v20710;

    // 0x1406418fe: shr rdx, cl
    rdx = v20725;

    // 0x140641912: mov rdi, rbx
    rdi = v20701;

    // 0x140641915: xor rdi, rsi
    rdi = v20750;

    // 0x14064191c: mov rcx, rdi
    rcx = v20761;

    // 0x140641923: mov rax, rdi
    rax = v20761;

    // 0x140641941: mov r8, rbx
    r8 = v20701;

    // 0x140641944: xor r8, rdi
    r8 = v20808;

    // 0x14064194b: mov rcx, r8
    rcx = v20819;

    // 0x140641952: mov rsi, r8
    rsi = v20819;

    // 0x14064197d: xor rbx, rdx
    rbx = v20875;

    // 0x140641984: mov rcx, rbx
    rcx = v20884;

    // 0x14064198b: mov rdi, rbx
    rdi = v20884;

    // 0x1406419a2: or rcx, r10
    rcx = v20850;

    // 0x1406419c3: or rax, rcx
    rax = v20922;

    // 0x1406419ca: mov rax, qword ptr [rbp - 0x3b8]
    rax = v7410;

    // 0x1406419d4: mov r14, qword ptr [rbp - 0x138]
    r14 = v3171;

    // 0x1406419e6: mov rax, qword ptr [rbp - 0x2c0]
    rax = v7525;

    // 0x1406419f6: mov rax, qword ptr [rbp - 0x2b8]
    rax = v7682;

    // 0x140641a13: mov rdx, r14
    rdx = v21052;

    // 0x140641a16: xor rdx, rax
    rdx = v21059;

    // 0x140641a1d: mov rcx, rdx
    rcx = v21070;

    // 0x140641a24: mov r8, rdx
    r8 = v21070;

    // 0x140641a46: mov rsi, r14
    rsi = v21052;

    // 0x140641a49: xor rsi, rdx
    rsi = v21124;

    // 0x140641a50: mov rcx, rsi
    rcx = v21135;

    // 0x140641a57: mov rax, rsi
    rax = v21135;

    // 0x140641a75: mov rdi, r14
    rdi = v21052;

    // 0x140641a78: xor rdi, rsi
    rdi = v21182;

    // 0x140641a7f: mov rcx, rdi
    rcx = v21193;

    // 0x140641a86: mov rdx, rdi
    rdx = v21193;

    // 0x140641ab1: xor r14, rsi
    r14 = v21249;

    // 0x140641ab8: mov rcx, r14
    rcx = v21258;

    // 0x140641abf: mov rdi, r14
    rdi = v21258;

    // 0x140641ad6: or rcx, r11
    rcx = v21224;

    // 0x140641af3: or rax, rcx
    rax = v21296;

    // 0x140641afa: mov rax, qword ptr [rbp - 0x3a0]
    rax = v10323;

    // 0x140641b04: mov r11, qword ptr [rbp - 0x140]
    r11 = v3358;

    // 0x140641b11: mov rax, qword ptr [rbp - 0x2a0]
    rax = v10436;

    // 0x140641b21: mov rax, qword ptr [rbp - 0x290]
    rax = v10526;

    // 0x140641b42: mov rdx, r11
    rdx = v21424;

    // 0x140641b45: xor rdx, rax
    rdx = v21431;

    // 0x140641b4c: mov rcx, rdx
    rcx = v21442;

    // 0x140641b53: mov r8, rdx
    r8 = v21442;

    // 0x140641b71: mov rdx, r11
    rdx = v21424;

    // 0x140641b74: xor rdx, rax
    rdx = v21489;

    // 0x140641b7b: mov rcx, rdx
    rcx = v21500;

    // 0x140641b82: mov rsi, rdx
    rsi = v21500;

    // 0x140641bad: mov rsi, r11
    rsi = v21424;

    // 0x140641bb0: xor rsi, rdx
    rsi = v21556;

    // 0x140641bb7: mov rcx, rsi
    rcx = v21567;

    // 0x140641bbe: mov rdi, rsi
    rdi = v21567;

    // 0x140641be9: xor r11, rsi
    r11 = v21623;

    // 0x140641bf0: mov rcx, r11
    rcx = v21632;

    // 0x140641bf7: mov rdi, r11
    rdi = v21632;

    // 0x140641c01: or rdx, rax
    rdx = v21549;

    // 0x140641c1e: or rax, rdx
    rax = v21661;

    // 0x140641c2c: mov r10, qword ptr [rbp - 0x148]
    r10 = v3115;

    // 0x140641c64: mov rsi, r10
    rsi = v21774;

    // 0x140641c67: xor rsi, rax
    rsi = v21781;

    // 0x140641c6e: mov rcx, rsi
    rcx = v21792;

    // 0x140641c75: mov rdx, rsi
    rdx = v21792;

    // 0x140641c86: mov rsi, r10
    rsi = v21774;

    // 0x140641c93: xor rsi, rdi
    rsi = v21834;

    // 0x140641c9a: mov rcx, rsi
    rcx = v21843;

    // 0x140641ca1: mov rax, rsi
    rax = v21843;

    // 0x140641cbf: mov r8, r10
    r8 = v21774;

    // 0x140641cc2: xor r8, rdi
    r8 = v21890;

    // 0x140641cc9: mov rcx, r8
    rcx = v21901;

    // 0x140641cd0: mov rsi, r8
    rsi = v21901;

    // 0x140641cd7: shr rsi, cl
    rsi = v21916;

    // 0x140641cfb: xor r10, rdx
    r10 = v21957;

    // 0x140641d02: mov rcx, r10
    rcx = v21966;

    // 0x140641d09: mov rdi, r10
    rdi = v21966;

    // 0x140641d20: or rcx, rbx
    rcx = v21932;

    // 0x140641d3d: or rax, rcx
    rax = v22004;

    // 0x140641d44: mov rax, qword ptr [rbp - 0x398]
    rax = v11150;

    // 0x140641d4e: mov r14, qword ptr [rbp - 0x150]
    r14 = v3315;

    // 0x140641d5b: mov rax, qword ptr [rbp - 0x158]
    rax = v11292;

    // 0x140641d6b: mov rax, qword ptr [rbp - 0x288]
    rax = v11423;

    // 0x140641d8c: mov rdx, r14
    rdx = v22132;

    // 0x140641d8f: xor rdx, rax
    rdx = v22139;

    // 0x140641d96: mov rcx, rdx
    rcx = v22150;

    // 0x140641d9d: mov r8, rdx
    r8 = v22150;

    // 0x140641dbb: mov rdx, r14
    rdx = v22132;

    // 0x140641dbe: xor rdx, rax
    rdx = v22197;

    // 0x140641dc5: mov rcx, rdx
    rcx = v22208;

    // 0x140641dcc: mov rsi, rdx
    rsi = v22208;

    // 0x140641df7: mov rsi, r14
    rsi = v22132;

    // 0x140641dfa: xor rsi, rdx
    rsi = v22264;

    // 0x140641e01: mov rcx, rsi
    rcx = v22275;

    // 0x140641e08: mov rdi, rsi
    rdi = v22275;

    // 0x140641e33: xor r14, rsi
    r14 = v22331;

    // 0x140641e3a: mov rcx, r14
    rcx = v22340;

    // 0x140641e41: mov rdi, r14
    rdi = v22340;

    // 0x140641e4b: or rdx, rax
    rdx = v22257;

    // 0x140641e68: or rax, rdx
    rax = v22369;

    // 0x140641e6f: mov r14, qword ptr [rbp - 0x3c0]
    r14 = v8098;

    // 0x140641e84: mov rax, qword ptr [rbp - 0x2d0]
    rax = v8236;

    // 0x140641e94: mov rax, qword ptr [rbp - 0x2c8]
    rax = v8402;

    // 0x140641eb3: mov rdx, r14
    rdx = v22484;

    // 0x140641eb6: xor rdx, rax
    rdx = v22491;

    // 0x140641ebd: mov rcx, rdx
    rcx = v22502;

    // 0x140641ec4: mov r8, rdx
    r8 = v22502;

    // 0x140641ed2: or r11d, r10d
    r11 = 0x7e00;

    // 0x140641ee6: mov rsi, r14
    rsi = v22484;

    // 0x140641ee9: xor rsi, rdx
    rsi = v22556;

    // 0x140641ef0: mov rcx, rsi
    rcx = v22567;

    // 0x140641ef7: mov rax, rsi
    rax = v22567;

    // 0x140641f15: mov rdi, r14
    rdi = v22484;

    // 0x140641f18: xor rdi, rsi
    rdi = v22614;

    // 0x140641f1f: mov rcx, rdi
    rcx = v22625;

    // 0x140641f26: mov rdx, rdi
    rdx = v22625;

    // 0x140641f2d: shr rdx, cl
    rdx = v22640;

    // 0x140641f3a: xor r10, r8
    r10 = 0x0;

    // 0x140641f51: xor r14, rsi
    r14 = v22681;

    // 0x140641f58: mov rcx, r14
    rcx = v22690;

    // 0x140641f5f: mov rdi, r14
    rdi = v22690;

    // 0x140641f76: or rcx, r10
    rcx = v22656;

    // 0x140641f90: or rax, rcx
    rax = v22728;

    // 0x140641f9a: mov rcx, qword ptr [rbp - 0x378]
    rcx = v12779;

    // 0x140641fc5: add rcx, qword ptr [rbp - 0x78]
    rcx = v22809;

    // 0x140641fc9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v15903;

    // 0x140641fd4: add rcx, qword ptr [rbp - 0x58]
    rcx = v16774;

    // 0x140641fe6: imul rcx, qword ptr [rbp - 0x168]
    rcx = v22846;

    // 0x140641ffb: imul rsi, qword ptr [rbp - 0x120]
    rsi = v3468;

    // 0x14064200d: or bl, byte ptr [rbp - 0x1a8]
    rbx = 0xff01;

    // 0x140642013: mov rcx, qword ptr [rbp - 0x3e8]
    rcx = v3860;

    // 0x14064201a: sub rcx, rax
    rcx = v22886;

    // 0x140642023: or rsi, rdx
    rsi = v22898;

    // 0x140642026: imul rsi, rcx
    rsi = v22888;

    // 0x14064202a: add rsi, rax
    rsi = v22912;

    // 0x14064203f: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v3873;

    // 0x140642046: imul rdx, rdi
    rdx = t59;

    // 0x14064204a: mov r8, qword ptr [rbp - 0x30]
    r8 = v16627;

    // 0x14064205c: mov rax, r8
    rax = v22947;

    // 0x140642063: add rax, rdx
    rax = v22941;

    // 0x14064206e: imul rcx, rdi
    rcx = t60;

    // 0x140642072: add rcx, qword ptr [rbp - 0x178]
    rcx = t61;

    // 0x140642083: add rdx, rcx
    rdx = t62;

    // 0x140642086: mov rcx, rdi
    rcx = v22939;

    // 0x140642089: imul rcx, rsi
    rcx = t63;

    // 0x14064208d: add rdx, r8
    rdx = v22987;

    // 0x140642090: add rcx, r8
    rcx = v22997;

    // 0x140642093: imul rdx, qword ptr [rbp - 8]
    rdx = v23001;

    // 0x140642098: add rax, rdx
    rax = t64;

    // 0x14064209b: sub rcx, rdx
    rcx = t65;

    // 0x14064209e: imul rcx, qword ptr [rbp - 0x170]
    rcx = v23029;

    // 0x1406420a6: add rcx, rax
    rcx = t66;

    // 0x1406420c7: mov rcx, r14
    rcx = v23071;

    // 0x1406420ce: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3886;

    // 0x1406420f1: mov rax, rcx
    rax = v23093;

    // 0x1406420f7: add rdx, rsi
    rdx = v23099;

    // 0x1406420fa: mov r8, qword ptr [rbp - 0x3f0]
    r8 = v3899;

    // 0x140642109: add r12, rdx
    r12 = v23112;

    // 0x14064210c: add rax, r9
    rax = v23091;

    // 0x140642116: adc r12, r8
    r12 = 0x0;

    // 0x140642131: mov rax, rcx
    rax = v23093;

    // 0x140642137: add rdx, rsi
    rdx = v23167;

    // 0x14064213e: add r14, rdx
    r14 = v23180;

    // 0x140642141: sub rax, r9
    rax = v23175;

    // 0x14064214b: sbb r14, r8
    r14 = v23192;

    // 0x140642158: mov r8, qword ptr [rbp - 0x190]
    r8 = v16861;

    // 0x14064215f: mov rsi, r8
    rsi = v23229;

    // 0x140642162: xor rsi, rdx
    rsi = v23227;

    // 0x140642169: mov rcx, rsi
    rcx = v23240;

    // 0x140642170: mov rax, rsi
    rax = v23240;

    // 0x140642177: shr rax, cl
    rax = v23255;

    // 0x14064217d: imul rax, rdx
    rax = 0x2d5aa3b96976abf9;

    // 0x140642181: movabs rdx, 0xc9934d2b26a5cdbb
    rdx = 0xc9934d2b26a5cdbb;

    // 0x14064218b: mov rsi, r8
    rsi = v23229;

    // 0x14064218e: xor rsi, rdx
    rsi = v23280;

    // 0x140642191: imul rsi, rdx
    rsi = 0xaa0d3f485c630699;

    // 0x140642195: mov rcx, rsi
    rcx = v23291;

    // 0x140642198: shr rcx, 0x3c
    rcx = 0xa;

    // 0x14064219c: mov rdi, rsi
    rdi = v23291;

    // 0x1406421a3: shr rdi, cl
    rdi = 0x2a834f;

    // 0x1404390b8: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1404390bd;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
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
    *(uint8_t*)0x7fff001fee77 = t74;
    *(uint8_t*)0x7fff001fee76 = t75;
    *(uint8_t*)0x7fff001fee75 = t76;
    *(uint8_t*)0x7fff001fee74 = t77;
    *(uint8_t*)0x7fff001fee73 = t78;
    *(uint8_t*)0x7fff001fee72 = t79;
    *(uint8_t*)0x7fff001fee71 = t80;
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
    *(uint8_t*)0x7fff001fee97 = t81;
    *(uint8_t*)0x7fff001fee96 = t82;
    *(uint8_t*)0x7fff001fee95 = t83;
    *(uint8_t*)0x7fff001fee94 = t84;
    *(uint8_t*)0x7fff001fee93 = t85;
    *(uint8_t*)0x7fff001fee92 = t86;
    *(uint8_t*)0x7fff001fee91 = t87;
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
    *(uint8_t*)0x7fff001feecf = t88;
    *(uint8_t*)0x7fff001feece = t89;
    *(uint8_t*)0x7fff001feecd = t90;
    *(uint8_t*)0x7fff001feecc = t91;
    *(uint8_t*)0x7fff001feecb = t92;
    *(uint8_t*)0x7fff001feeca = t93;
    *(uint8_t*)0x7fff001feec9 = t94;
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
    *(uint8_t*)0x7fff001fee27 = t95;
    *(uint8_t*)0x7fff001fee26 = t96;
    *(uint8_t*)0x7fff001fee25 = t97;
    *(uint8_t*)0x7fff001fee24 = t98;
    *(uint8_t*)0x7fff001fee23 = t99;
    *(uint8_t*)0x7fff001fee22 = t100;
    *(uint8_t*)0x7fff001fee21 = t101;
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
    *(uint8_t*)0x7fff001fef2f = t102;
    *(uint8_t*)0x7fff001fef2e = t103;
    *(uint8_t*)0x7fff001fef2d = t104;
    *(uint8_t*)0x7fff001fef2c = t105;
    *(uint8_t*)0x7fff001fef2b = t106;
    *(uint8_t*)0x7fff001fef2a = t107;
    *(uint8_t*)0x7fff001fef29 = t108;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t109;
    *(uint8_t*)0x7fff001fef3e = t110;
    *(uint8_t*)0x7fff001fef3d = t111;
    *(uint8_t*)0x7fff001fef3c = t112;
    *(uint8_t*)0x7fff001fef3b = t113;
    *(uint8_t*)0x7fff001fef3a = t114;
    *(uint8_t*)0x7fff001fef39 = t115;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t116;
    *(uint8_t*)0x7fff001fef46 = t117;
    *(uint8_t*)0x7fff001fef45 = t118;
    *(uint8_t*)0x7fff001fef44 = t119;
    *(uint8_t*)0x7fff001fef43 = t120;
    *(uint8_t*)0x7fff001fef42 = t121;
    *(uint8_t*)0x7fff001fef41 = t122;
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
    *(uint8_t*)0x7fff001fef67 = t123;
    *(uint8_t*)0x7fff001fef66 = t124;
    *(uint8_t*)0x7fff001fef65 = t125;
    *(uint8_t*)0x7fff001fef64 = t126;
    *(uint8_t*)0x7fff001fef63 = t127;
    *(uint8_t*)0x7fff001fef62 = t128;
    *(uint8_t*)0x7fff001fef61 = t129;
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
    *(uint8_t*)0x7fff001fef97 = t130;
    *(uint8_t*)0x7fff001fef96 = t131;
    *(uint8_t*)0x7fff001fef95 = t132;
    *(uint8_t*)0x7fff001fef94 = t133;
    *(uint8_t*)0x7fff001fef93 = t134;
    *(uint8_t*)0x7fff001fef92 = t135;
    *(uint8_t*)0x7fff001fef91 = t136;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t137;
    *(uint8_t*)0x7fff001fef9e = t138;
    *(uint8_t*)0x7fff001fef9d = t139;
    *(uint8_t*)0x7fff001fef9c = t140;
    *(uint8_t*)0x7fff001fef9b = t141;
    *(uint8_t*)0x7fff001fef9a = t142;
    *(uint8_t*)0x7fff001fef99 = t143;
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
    *(uint8_t*)0x7fff001fefb7 = t144;
    *(uint8_t*)0x7fff001fefb6 = t145;
    *(uint8_t*)0x7fff001fefb5 = t146;
    *(uint8_t*)0x7fff001fefb4 = t147;
    *(uint8_t*)0x7fff001fefb3 = t148;
    *(uint8_t*)0x7fff001fefb2 = t149;
    *(uint8_t*)0x7fff001fefb1 = t150;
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

    // 0x1404390c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142793bc2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x21;
    *(uint8_t*)0x7fff001fee45 = 0x9;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x12;
    *(uint8_t*)0x7fff001fee42 = 0x3c;
    *(uint8_t*)0x7fff001fee41 = 0x9d;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142793bd3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x28;
    *(uint8_t*)0x7fff001fefde = 0xf2;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x7e;
    *(uint8_t*)0x7fff001fefdb = 0x53;
    *(uint8_t*)0x7fff001fefda = 0xfc;
    *(uint8_t*)0x7fff001fefd9 = 0x4b;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14063e312: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14063e346: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdffacf3a8cea791;

    // 0x14063e350: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2822;

    // 0x14063e363: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdffacf3a8cea792;

    // 0x14063e36d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2854;

    // 0x14063e3b8: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xfa6c69ace1539cb9;

    // 0x14063e3cf: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xfa6c69ace1539cba;

    // 0x14063e3f3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x14063e430: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x28;
    *(uint8_t*)0x7fff001fede6 = 0xf2;
    *(uint8_t*)0x7fff001fede5 = 0x86;
    *(uint8_t*)0x7fff001fede4 = 0x7e;
    *(uint8_t*)0x7fff001fede3 = 0x53;
    *(uint8_t*)0x7fff001fede2 = 0xfc;
    *(uint8_t*)0x7fff001fede1 = 0x4b;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14063e444: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3092;

    // 0x14063e454: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3115;

    // 0x14063e467: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3144;

    // 0x14063e477: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3171;

    // 0x14063e48f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3212;

    // 0x14063e49b: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v3227;

    // 0x14063e4ae: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3111;

    // 0x14063e4bc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3281;

    // 0x14063e4d1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3315;

    // 0x14063e4f3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3358;

    // 0x14063e51b: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v3403;

    // 0x14063e546: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3450;

    // 0x14063e555: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t151;
    *(uint8_t*)0x7fff001fed16 = t152;
    *(uint8_t*)0x7fff001fed15 = t153;
    *(uint8_t*)0x7fff001fed14 = t154;
    *(uint8_t*)0x7fff001fed13 = t155;
    *(uint8_t*)0x7fff001fed12 = t156;
    *(uint8_t*)0x7fff001fed11 = t157;
    *(uint64_t*)0x7fff001fed10 = v3468;

    // 0x14063e566: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t158;
    *(uint8_t*)0x7fff001fedb6 = t159;
    *(uint8_t*)0x7fff001fedb5 = t160;
    *(uint8_t*)0x7fff001fedb4 = t161;
    *(uint8_t*)0x7fff001fedb3 = t162;
    *(uint8_t*)0x7fff001fedb2 = t163;
    *(uint8_t*)0x7fff001fedb1 = t164;
    *(uint64_t*)0x7fff001fedb0 = v3483;

    // 0x14063e5a2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t165;
    *(uint8_t*)0x7fff001fedde = t166;
    *(uint8_t*)0x7fff001feddd = t167;
    *(uint8_t*)0x7fff001feddc = t168;
    *(uint8_t*)0x7fff001feddb = t169;
    *(uint8_t*)0x7fff001fedda = t170;
    *(uint8_t*)0x7fff001fedd9 = t171;
    *(uint64_t*)0x7fff001fedd8 = v3554;

    // 0x14063e5d9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2963;

    // 0x14063e5f7: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v3660;

    // 0x14063e606: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v3680;

    // 0x14063e61d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e624: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x58;
    *(uint8_t*)0x7fff001feb4e = 0x21;
    *(uint8_t*)0x7fff001feb4d = 0x9;
    *(uint8_t*)0x7fff001feb4c = 0x9b;
    *(uint8_t*)0x7fff001feb4b = 0x12;
    *(uint8_t*)0x7fff001feb4a = 0x3c;
    *(uint8_t*)0x7fff001feb49 = 0x9d;
    *(uint64_t*)0x7fff001feb48 = v3717;

    // 0x14063e630: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t172;
    *(uint8_t*)0x7fff001fecbe = t173;
    *(uint8_t*)0x7fff001fecbd = t174;
    *(uint8_t*)0x7fff001fecbc = t175;
    *(uint8_t*)0x7fff001fecbb = t176;
    *(uint8_t*)0x7fff001fecba = t177;
    *(uint8_t*)0x7fff001fecb9 = t178;
    *(uint64_t*)0x7fff001fecb8 = v3730;

    // 0x14063e63c: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t179;
    *(uint8_t*)0x7fff001fec7e = t180;
    *(uint8_t*)0x7fff001fec7d = t181;
    *(uint8_t*)0x7fff001fec7c = t182;
    *(uint8_t*)0x7fff001fec7b = t183;
    *(uint8_t*)0x7fff001fec7a = t184;
    *(uint8_t*)0x7fff001fec79 = t185;
    *(uint64_t*)0x7fff001fec78 = v3743;

    // 0x14063e648: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3756;

    // 0x14063e651: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3769;

    // 0x14063e65a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t186;
    *(uint8_t*)0x7fff001fec86 = t187;
    *(uint8_t*)0x7fff001fec85 = t188;
    *(uint8_t*)0x7fff001fec84 = t189;
    *(uint8_t*)0x7fff001fec83 = t190;
    *(uint8_t*)0x7fff001fec82 = t191;
    *(uint8_t*)0x7fff001fec81 = t192;
    *(uint64_t*)0x7fff001fec80 = v3782;

    // 0x14063e669: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t193;
    *(uint8_t*)0x7fff001fecae = t194;
    *(uint8_t*)0x7fff001fecad = t195;
    *(uint8_t*)0x7fff001fecac = t196;
    *(uint8_t*)0x7fff001fecab = t197;
    *(uint8_t*)0x7fff001fecaa = t198;
    *(uint8_t*)0x7fff001feca9 = t199;
    *(uint64_t*)0x7fff001feca8 = v3795;

    // 0x14063e678: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint8_t*)0x7fff001feb43 = 0x40;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x3d;
    *(uint64_t*)0x7fff001feb40 = v3808;

    // 0x14063e687: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t200;
    *(uint8_t*)0x7fff001feca6 = t201;
    *(uint8_t*)0x7fff001feca5 = t202;
    *(uint8_t*)0x7fff001feca4 = t203;
    *(uint8_t*)0x7fff001feca3 = t204;
    *(uint8_t*)0x7fff001feca2 = t205;
    *(uint8_t*)0x7fff001feca1 = t206;
    *(uint64_t*)0x7fff001feca0 = v3821;

    // 0x14063e696: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3834;

    // 0x14063e6a2: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t207;
    *(uint8_t*)0x7fff001fec76 = t208;
    *(uint8_t*)0x7fff001fec75 = t209;
    *(uint8_t*)0x7fff001fec74 = t210;
    *(uint8_t*)0x7fff001fec73 = t211;
    *(uint8_t*)0x7fff001fec72 = t212;
    *(uint8_t*)0x7fff001fec71 = t213;
    *(uint64_t*)0x7fff001fec70 = v3847;

    // 0x14063e6b1: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = t214;
    *(uint8_t*)0x7fff001fea4e = t215;
    *(uint8_t*)0x7fff001fea4d = t216;
    *(uint8_t*)0x7fff001fea4c = t217;
    *(uint8_t*)0x7fff001fea4b = t218;
    *(uint8_t*)0x7fff001fea4a = t219;
    *(uint8_t*)0x7fff001fea49 = t220;
    *(uint64_t*)0x7fff001fea48 = v3860;

    // 0x14063e6c0: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t221;
    *(uint8_t*)0x7fff001fec3e = t222;
    *(uint8_t*)0x7fff001fec3d = t223;
    *(uint8_t*)0x7fff001fec3c = t224;
    *(uint8_t*)0x7fff001fec3b = t225;
    *(uint8_t*)0x7fff001fec3a = t226;
    *(uint8_t*)0x7fff001fec39 = t227;
    *(uint64_t*)0x7fff001fec38 = v3873;

    // 0x14063e6cf: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3886;

    // 0x14063e6de: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v3899;

    // 0x14063e6ed: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = t228;
    *(uint8_t*)0x7fff001fe9f6 = t229;
    *(uint8_t*)0x7fff001fe9f5 = t230;
    *(uint8_t*)0x7fff001fe9f4 = t231;
    *(uint8_t*)0x7fff001fe9f3 = t232;
    *(uint8_t*)0x7fff001fe9f2 = t233;
    *(uint8_t*)0x7fff001fe9f1 = t234;
    *(uint64_t*)0x7fff001fe9f0 = v3912;

    // 0x14063e6fc: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v3925;

    // 0x14063e70b: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v3938;

    // 0x14063e720: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3953;

    // 0x14063e72b: mov byte ptr [rbp - 0x12], r11b
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x14063e739: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3514;

    // 0x14063e765: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v3834;

    // 0x14063e773: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3705;

    // 0x14063e784: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e78b: mov byte ptr [rbp - 0x13], r8b
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x14063e7cb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e7d8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4158;

    // 0x14063e7e4: mov byte ptr [rbp - 0xf], cl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x14063e7ee: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4181;

    // 0x14063e80b: mov dword ptr [rbp - 0x234], edx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x14063e81a: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4237;

    // 0x14063e832: mov qword ptr [rbp - 0x400], r15
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v4278;

    // 0x14063e862: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v4337;

    // 0x14063e886: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v4383;

    // 0x14063e8bc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4412;

    // 0x14063e8c3: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e8cd: mov byte ptr [rbp - 0x14], r8b
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x14063e8d1: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e8e7: mov qword ptr [rbp - 0x2b0], r11
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v4538;

    // 0x14063e918: mov qword ptr [rbp - 0x460], r12
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x7f;
    *(uint8_t*)0x7fff001fe9d4 = 0xff;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x1f;
    *(uint8_t*)0x7fff001fe9d1 = 0xee;
    *(uint64_t*)0x7fff001fe9d0 = v2673;

    // 0x14063e926: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e92c: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e93a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e954: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v4716;

    // 0x14063e9b6: mov dword ptr [rbp - 0x224], r9d
    *(uint8_t*)0x7fff001fec0f = 0x53;
    *(uint8_t*)0x7fff001fec0e = 0xfc;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x53fc0000;

    // 0x14063e9d2: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063e9e3: mov qword ptr [rbp - 0x390], r9
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v4888;

    // 0x14063ea0e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ea13: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ea24: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v4996;

    // 0x14063ea5b: mov qword ptr [rbp - 0x3d8], r8
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v5068;

    // 0x14063ea84: mov dword ptr [rbp - 0x248], r9d
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x14063ea9d: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eaae: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v5182;

    // 0x14063ead9: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eade: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eaef: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v5290;

    // 0x14063eb25: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v5354;

    // 0x14063eb6c: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eb79: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eb8d: mov qword ptr [rbp - 0x298], r8
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v5519;

    // 0x14063ebc7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ebd8: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ebe0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ebfb: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v5703;

    // 0x14063ec86: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ec8e: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14063eca1: mov qword ptr [rbp - 0x1d8], r15
    *(uint64_t*)0x7fff001fec58 = v5794;

    // 0x14063ecdb: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v5843;

    // 0x14063ecee: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ecf6: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14063ed35: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ed40: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14063ed5b: mov byte ptr [rbp - 0xc], al
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x14063ed6b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ed73: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ed88: mov qword ptr [rbp - 0x3b0], r9
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v6194;

    // 0x14063eda6: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063edb8: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063edc1: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063edd8: mov byte ptr [rbp - 0xb], cl
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x14063ee0b: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v6428;

    // 0x14063ee21: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ee2b: mov dword ptr [rbp - 0x220], edi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x14063ee31: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ee44: mov dword ptr [rbp - 0x21c], edi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x14063ee6f: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ee74: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ee7f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ee96: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x14063eec9: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v6749;

    // 0x14063eef4: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eeff: mov byte ptr [rbp - 0xe], bl
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x14063ef02: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ef15: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x14063ef3a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ef49: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ef50: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ef67: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14063ef9a: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v7112;

    // 0x14063efc1: mov dword ptr [rbp - 0x238], edi
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x14063efe4: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063eff5: mov dword ptr [rbp - 0x104], edx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x14063f021: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f027: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f03c: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x14063f066: mov qword ptr [rbp - 0x3b8], rsi
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v7410;

    // 0x14063f085: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f090: mov byte ptr [rbp - 0x15], bl
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x14063f093: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f0a7: mov qword ptr [rbp - 0x2c0], r8
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v7525;

    // 0x14063f0cc: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f0de: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f0e6: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f101: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7682;

    // 0x14063f134: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v7750;

    // 0x14063f15c: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v7792;

    // 0x14063f16a: mov qword ptr [rbp - 0x438], rdi
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v7817;

    // 0x14063f178: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7837;

    // 0x14063f191: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f1a0: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7908;

    // 0x14063f1d2: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v7977;

    // 0x14063f1d9: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f1de: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f1ee: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8036;

    // 0x14063f21f: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v8098;

    // 0x14063f249: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v7184;

    // 0x14063f254: mov byte ptr [rbp - 0x16], dl
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x14063f257: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f25c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f26d: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v8236;

    // 0x14063f299: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f2aa: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f2b2: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f2c9: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8402;

    // 0x14063f332: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f33e: mov qword ptr [rbp - 0x348], r9
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v8550;

    // 0x14063f345: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f35a: mov qword ptr [rbp - 0x340], r9
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8604;

    // 0x14063f387: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f399: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f39e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f3b5: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v8755;

    // 0x14063f43a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f440: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14063f46f: mov qword ptr [rbp - 0x1c8], r8
    *(uint64_t*)0x7fff001fec68 = v8880;

    // 0x14063f485: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f48b: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14063f4c9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f4cf: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14063f4fa: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v9144;

    // 0x14063f520: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f536: mov qword ptr [rbp - 0x360], r8
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v9219;

    // 0x14063f555: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f55b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f56c: mov byte ptr [rbp - 9], sil
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14063f59e: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v9399;

    // 0x14063f5b7: mov dword ptr [rbp - 0x244], edi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x14063f5bd: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f5c3: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f5c9: mov qword ptr [rbp - 0x430], r8
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v9468;

    // 0x14063f5df: mov dword ptr [rbp - 0x240], edi
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x14063f5eb: mov dword ptr [rbp - 0x22c], edi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x14063f60c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f61d: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f625: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f63c: mov dword ptr [rbp - 0x23c], esi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x14063f651: mov dword ptr [rbp - 0x228], esi
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x14063f674: mov dword ptr [rbp - 0x208], esi
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x14063f69a: mov qword ptr [rbp - 0x418], rbx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v9805;

    // 0x14063f6bb: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f6d3: mov dword ptr [rbp - 0xf0], ebx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14063f6f3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9948;

    // 0x14063f6f7: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f6fd: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f70c: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x14063f73a: mov dword ptr [rbp - 0x218], edx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x14063f75b: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x14063f76b: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f785: mov dword ptr [rbp - 0xfc], edi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x14063f79a: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f79f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f7af: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14063f7db: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v10323;

    // 0x14063f7f8: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v10363;

    // 0x14063f809: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f82c: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10436;

    // 0x14063f846: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f84b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f85b: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v10526;

    // 0x14063f891: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v10596;

    // 0x14063f8b9: mov qword ptr [rbp - 0x408], rsi
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v10643;

    // 0x14063f8d2: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f8ef: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v10723;

    // 0x14063f90a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f90f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f91f: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10820;

    // 0x14063f975: mov dword ptr [rbp - 0x204], esi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x14063f98e: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f9ab: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v10994;

    // 0x14063f9c8: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f9cd: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063f9ea: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v11102;

    // 0x14063fa11: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v11150;

    // 0x14063fa42: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fa4e: mov byte ptr [rbp - 0x11], bl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x14063fa51: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fa72: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11292;

    // 0x14063fa8a: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fa90: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fa9b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fab4: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v11423;

    // 0x14063fb36: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fb3e: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x14063fb70: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v11557;

    // 0x14063fb80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fb88: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14063fbc4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fbcf: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14063fc0b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t235;
    *(uint8_t*)0x7fff001fee2e = t236;
    *(uint8_t*)0x7fff001fee2d = t237;
    *(uint8_t*)0x7fff001fee2c = t238;
    *(uint8_t*)0x7fff001fee2b = t239;
    *(uint8_t*)0x7fff001fee2a = t240;
    *(uint8_t*)0x7fff001fee29 = t241;
    *(uint64_t*)0x7fff001fee28 = v11837;

    // 0x14063fc37: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11886;

    // 0x14063fc4f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t242;
    *(uint8_t*)0x7fff001fedfe = t243;
    *(uint8_t*)0x7fff001fedfd = t244;
    *(uint8_t*)0x7fff001fedfc = t245;
    *(uint8_t*)0x7fff001fedfb = t246;
    *(uint8_t*)0x7fff001fedfa = t247;
    *(uint8_t*)0x7fff001fedf9 = t248;
    *(uint64_t*)0x7fff001fedf8 = v11916;

    // 0x14063fc5e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11939;

    // 0x14063fc88: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063fc9f: cmp edx, 0x411
    *(bytes<0>*)<sym> = 0xfffffbef;

    // 0x14063fd10: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0xff;
    *(uint8_t*)0x7fff001feb1a = 0xff;
    *(uint8_t*)0x7fff001feb19 = 0xfb;
    *(uint64_t*)0x7fff001feb18 = v12077;

    // 0x14063fe0a: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12467;

    // 0x14063fe16: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x14063fe4b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12565;

    // 0x14063fe6e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v12603;

    // 0x14063fe89: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v12623;

    // 0x14063fec9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12698;

    // 0x14063ff08: mov qword ptr [rbp - 0x378], r10
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12779;

    // 0x14063ff24: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12817;

    // 0x14063ff6c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v12906;

    // 0x14063ffb6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14063ffbd: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13010;

    // 0x14063ffce: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13027;

    // 0x14064006b: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v13209;

    // 0x1406400a1: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v13176;

    // 0x1406400ba: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v13307;

    // 0x1406400ca: mov dword ptr [rbp - 0x210], edi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x1;
    *(uint32_t*)0x7fff001fec20 = 0x1;

    // 0x140640108: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14064010e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13416;

    // 0x14064011a: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint32_t*)0x7fff001fec24 = 0x1;

    // 0x1406401b4: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x87;
    *(uint8_t*)0x7fff001fed86 = 0xbd;
    *(uint8_t*)0x7fff001fed85 = 0xaa;
    *(uint8_t*)0x7fff001fed84 = 0xf9;
    *(uint8_t*)0x7fff001fed83 = 0x1c;
    *(uint8_t*)0x7fff001fed82 = 0x60;
    *(uint8_t*)0x7fff001fed81 = 0xc1;
    *(uint64_t*)0x7fff001fed80 = v13592;

    // 0x140640227: mov qword ptr [rbp - 0x3f8], rcx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x1;
    *(uint8_t*)0x7fff001fea3b = 0x40;
    *(uint8_t*)0x7fff001fea3a = 0xb;
    *(uint8_t*)0x7fff001fea39 = 0xe3;
    *(uint64_t*)0x7fff001fea38 = v13716;

    // 0x14064028f: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x7;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0xab;
    *(uint8_t*)0x7fff001fec4c = 0xad;
    *(uint8_t*)0x7fff001fec4b = 0xbc;
    *(uint8_t*)0x7fff001fec4a = 0x4;
    *(uint8_t*)0x7fff001fec49 = 0x30;
    *(uint64_t*)0x7fff001fec48 = v13832;

    // 0x140640369: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7ec5af034979906;

    // 0x140640379: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14097;

    // 0x1406403ac: mov qword ptr [rbp - 0x428], r8
    *(uint8_t*)0x7fff001fea0f = 0x75;
    *(uint8_t*)0x7fff001fea0e = 0x90;
    *(uint8_t*)0x7fff001fea0d = 0xa8;
    *(uint8_t*)0x7fff001fea0c = 0xaf;
    *(uint8_t*)0x7fff001fea0b = 0xb4;
    *(uint8_t*)0x7fff001fea0a = 0x15;
    *(uint8_t*)0x7fff001fea09 = 0x8f;
    *(uint64_t*)0x7fff001fea08 = v14168;

    // 0x140640477: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0xf7;
    *(uint8_t*)0x7fff001feb26 = 0xc7;
    *(uint8_t*)0x7fff001feb25 = 0xff;
    *(uint8_t*)0x7fff001feb24 = 0x6d;
    *(uint8_t*)0x7fff001feb23 = 0xfe;
    *(uint8_t*)0x7fff001feb22 = 0x7b;
    *(uint8_t*)0x7fff001feb21 = 0xaf;
    *(uint64_t*)0x7fff001feb20 = v14395;

    // 0x1406404c3: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14493;

    // 0x140640506: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x3a;
    *(uint8_t*)0x7fff001fec56 = 0x98;
    *(uint8_t*)0x7fff001fec55 = 0x88;
    *(uint8_t*)0x7fff001fec54 = 0x1c;
    *(uint8_t*)0x7fff001fec53 = 0x2c;
    *(uint8_t*)0x7fff001fec52 = 0x2e;
    *(uint8_t*)0x7fff001fec51 = 0x95;
    *(uint64_t*)0x7fff001fec50 = v14581;

    // 0x140640517: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14601;

    // 0x140640538: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0xb;
    *(uint8_t*)0x7fff001feb2e = 0x38;
    *(uint8_t*)0x7fff001feb2d = 0x77;
    *(uint8_t*)0x7fff001feb2c = 0x20;
    *(uint8_t*)0x7fff001feb2b = 0xd0;
    *(uint8_t*)0x7fff001feb2a = 0xe8;
    *(uint8_t*)0x7fff001feb29 = 0x17;
    *(uint64_t*)0x7fff001feb28 = v14629;

    // 0x1406405b5: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x86;
    *(uint8_t*)0x7fff001fec5e = 0xbd;
    *(uint8_t*)0x7fff001fec5d = 0x8e;
    *(uint8_t*)0x7fff001fec5c = 0x12;
    *(uint8_t*)0x7fff001fec5b = 0x8a;
    *(uint8_t*)0x7fff001fec5a = 0x26;
    *(uint8_t*)0x7fff001fec59 = 0x39;
    *(uint64_t*)0x7fff001fec58 = v14769;

    // 0x140640648: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14966;

    // 0x140640656: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x58;
    *(uint8_t*)0x7fff001fec66 = 0xd9;
    *(uint8_t*)0x7fff001fec65 = 0xa5;
    *(uint8_t*)0x7fff001fec64 = 0xb2;
    *(uint8_t*)0x7fff001fec63 = 0x8a;
    *(uint8_t*)0x7fff001fec62 = 0x3;
    *(uint8_t*)0x7fff001fec61 = 0xd4;
    *(uint64_t*)0x7fff001fec60 = v14990;

    // 0x14064066b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15009;

    // 0x140640720: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf27e4e92dc056381;

    // 0x140640726: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140640765: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x72b6af5d6dbc2783;

    // 0x14064076b: mov byte ptr [rbp - 0xd], al
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x1406407a9: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xe68f7bf94eda6c40;

    // 0x1406407b4: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x14064083a: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x7;
    *(uint8_t*)0x7fff001fec6e = 0x10;
    *(uint8_t*)0x7fff001fec6d = 0x26;
    *(uint8_t*)0x7fff001fec6c = 0x7b;
    *(uint8_t*)0x7fff001fec6b = 0x4d;
    *(uint8_t*)0x7fff001fec6a = 0x99;
    *(uint8_t*)0x7fff001fec69 = 0xe;
    *(uint64_t*)0x7fff001fec68 = v15581;

    // 0x1406408a9: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xb7;
    *(uint8_t*)0x7fff001fecbe = 0xa3;
    *(uint8_t*)0x7fff001fecbd = 0x52;
    *(uint8_t*)0x7fff001fecbc = 0x53;
    *(uint8_t*)0x7fff001fecbb = 0x35;
    *(uint8_t*)0x7fff001fecba = 0x78;
    *(uint8_t*)0x7fff001fecb9 = 0x6c;
    *(uint64_t*)0x7fff001fecb8 = v15673;

    // 0x14064093d: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t249;
    *(uint8_t*)0x7fff001fec76 = t250;
    *(uint8_t*)0x7fff001fec75 = t251;
    *(uint8_t*)0x7fff001fec74 = t252;
    *(uint8_t*)0x7fff001fec73 = t253;
    *(uint8_t*)0x7fff001fec72 = t254;
    *(uint8_t*)0x7fff001fec71 = t255;
    *(uint64_t*)0x7fff001fec70 = v15905;

    // 0x140640977: cmp qword ptr [rbp - 0x310], 0
    *(bytes<0>*)<sym> = v14395;

    // 0x1406409c0: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16051;

    // 0x1406409ca: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v16071;

    // 0x140640a1c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15903;

    // 0x140640a26: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t256;
    *(uint8_t*)0x7fff001fec7e = t257;
    *(uint8_t*)0x7fff001fec7d = t258;
    *(uint8_t*)0x7fff001fec7c = t259;
    *(uint8_t*)0x7fff001fec7b = t260;
    *(uint8_t*)0x7fff001fec7a = t261;
    *(uint8_t*)0x7fff001fec79 = t262;
    *(uint64_t*)0x7fff001fec78 = v16200;

    // 0x140640a4d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16253;

    // 0x140640a77: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t263;
    *(uint8_t*)0x7fff001fec86 = t264;
    *(uint8_t*)0x7fff001fec85 = t265;
    *(uint8_t*)0x7fff001fec84 = t266;
    *(uint8_t*)0x7fff001fec83 = t267;
    *(uint8_t*)0x7fff001fec82 = t268;
    *(uint8_t*)0x7fff001fec81 = t269;
    *(uint64_t*)0x7fff001fec80 = v16287;

    // 0x140640af8: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15214;

    // 0x140640b0c: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t270;
    *(uint8_t*)0x7fff001fedd6 = t271;
    *(uint8_t*)0x7fff001fedd5 = t272;
    *(uint8_t*)0x7fff001fedd4 = t273;
    *(uint8_t*)0x7fff001fedd3 = t274;
    *(uint8_t*)0x7fff001fedd2 = t275;
    *(uint8_t*)0x7fff001fedd1 = t276;
    *(uint64_t*)0x7fff001fedd0 = v16471;

    // 0x140640b37: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x97;
    *(uint8_t*)0x7fff001fedb6 = 0xf1;
    *(uint8_t*)0x7fff001fedb5 = 0x70;
    *(uint8_t*)0x7fff001fedb4 = 0x67;
    *(uint8_t*)0x7fff001fedb3 = 0x44;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0x70;
    *(uint64_t*)0x7fff001fedb0 = v16508;

    // 0x140640b58: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v16542;

    // 0x140640b73: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t277;
    *(uint8_t*)0x7fff001fed26 = t278;
    *(uint8_t*)0x7fff001fed25 = t279;
    *(uint8_t*)0x7fff001fed24 = t280;
    *(uint8_t*)0x7fff001fed23 = t281;
    *(uint8_t*)0x7fff001fed22 = t282;
    *(uint8_t*)0x7fff001fed21 = t283;
    *(uint64_t*)0x7fff001fed20 = v16582;

    // 0x140640ba2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v16627;

    // 0x140640c1b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v16774;

    // 0x140640c22: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16793;

    // 0x140640c52: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16861;

    // 0x140640da3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17257;

    // 0x140640ee0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17645;

    // 0x140641036: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18073;

    // 0x140641768: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1ff;

    // 0x140641fd8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22827;

    // 0x140642003: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t284;
    *(uint8_t*)0x7fff001fed16 = t285;
    *(uint8_t*)0x7fff001fed15 = t286;
    *(uint8_t*)0x7fff001fed14 = t287;
    *(uint8_t*)0x7fff001fed13 = t288;
    *(uint8_t*)0x7fff001fed12 = t289;
    *(uint8_t*)0x7fff001fed11 = t290;
    *(uint64_t*)0x7fff001fed10 = v22862;

    // 0x14064202d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t291;
    *(uint8_t*)0x7fff001fee16 = t292;
    *(uint8_t*)0x7fff001fee15 = t293;
    *(uint8_t*)0x7fff001fee14 = t294;
    *(uint8_t*)0x7fff001fee13 = t295;
    *(uint8_t*)0x7fff001fee12 = t296;
    *(uint8_t*)0x7fff001fee11 = t297;
    *(uint64_t*)0x7fff001fee10 = v22916;

    // 0x1406420a9: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t298;
    *(uint8_t*)0x7fff001fec3e = t299;
    *(uint8_t*)0x7fff001fec3d = t300;
    *(uint8_t*)0x7fff001fec3c = t301;
    *(uint8_t*)0x7fff001fec3b = t302;
    *(uint8_t*)0x7fff001fec3a = t303;
    *(uint8_t*)0x7fff001fec39 = t304;
    *(uint64_t*)0x7fff001fec38 = v23041;

    // 0x1406420ca: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23071;

    // 0x14064210f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v23138;

    // 0x140642144: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v23200;
```
