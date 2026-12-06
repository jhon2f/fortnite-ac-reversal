# Devirtualized pseudocode — chain driver_1403de781

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de781` |
| seed | `0x838a5e909422b24` |
| insns_emulated | `4000` |
| expected_insns | `13752` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141f03a4d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3469 |
| raw mem_writes | 3017 |
| stmts after lifting | 6486 |
| constant-only writes before fold | 5255 |
| constant-only writes after fold  | 5255 |
| byte-stores coalesced | 277 |
| stmts killed by DCE | 3159 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x9749f9c4e27bff7c
   rcx = 0x40259daf
   rdx = 0x40259daf
   r12 = 0xcd36864ff50ee617
   r13 = 0xcefc0ca70aefdc9b
   rsp = 0x7fff001fe7f0
   rip = 0x141f03a51
```

## CSE common sub-expressions

```
    t1 = (v2897 - v2833)
    t2 = (v2907 - v2839)
    t3 = (v2930 + v2922)
    t4 = (v2839 + v2833)
    t5 = (v2968 + v2953)
    t6 = concat(extract<63:8>(v2403), 0x0)
    t7 = (v3307 - v3224)
    t8 = (v3309 - v3271)
    t9 = (v3325 + v3317)
   t10 = (v3224 + v2833)
   t11 = (v3348 + v3271)
   t12 = (v3555 - v3335)
   t13 = concat(extract<63:8>(v2403), 0x1)
   t14 = zext<?>(v3589)
   t15 = concat(extract<63:8>(v3590), 0x1)
   t16 = zext<?>(v3814)
   t17 = concat(extract<63:8>(v3815), 0x1)
   t18 = (v3567 + v3557)
   t19 = (v3567 + v3850)
   t20 = (v3852 - v3844)
   t21 = (v3548 + v3868)
   t22 = (v3870 + v3844)
   t23 = (v3878 + v3888)
   t24 = (v3934 + v3557)
   t25 = (v3934 + v3850)
   t26 = (v3961 - v3957)
   t27 = (v3925 + v3868)
   t28 = (v3977 + v3957)
   t29 = (v3985 + v3993)
   t30 = (v4033 + v3557)
   t31 = (v4222 + v3868)
   t32 = (v4224 + v4024)
   t33 = (v4253 - v3868)
   t34 = (v4255 + v4209)
   t35 = (v4263 - v4067)
   t36 = (v4251 + v4283)
   t37 = (v4285 - v4067)
   t38 = (v4304 - v4279)
   t39 = (v4067 + v4232)
   t40 = (v4320 + v4279)
   t41 = (v3840 - v4338)
   t42 = (v4345 + v4353)
   t43 = (v4283 - v4338)
   t44 = (v4374 + v4353)
   t45 = (v4401 + v3868)
   t46 = (v4403 + v4338)
   t47 = (v4814 - v4810)
   t48 = (v4810 + v4411)
   t49 = (v12454 + v12452)
   t50 = (v12454 + v12464)
   t51 = (v12466 - v12458)
   t52 = (v12484 + v12482)
   t53 = (v12486 + v12458)
   t54 = (v12494 + v12504)
   t55 = (v12537 - v12482)
   t56 = (v12539 + v4202)
   t57 = (v12529 + v12452)
   t58 = (v12547 - v12557)
   t59 = (v12529 + v12464)
   t60 = (v12569 - v12557)
   t61 = (v12520 + v12482)
   t62 = (v12585 + v12557)
   t63 = (v12577 - v12603)
   t64 = (v12595 + v12603)
   t65 = (v12837 - v12833)
   t66 = (v12833 + v4232)
   t67 = (v12874 - v12870)
   t68 = (v12870 + v4411)
   t69 = (v12907 - v12900)
   t70 = (v12917 + v12909)
   t71 = (v12900 + v12593)
   t72 = (v12931 + v12927)
   t73 = (v21296 + v21294)
   t74 = -(v21300)
   t75 = (v21296 + v2899)
   t76 = (v21318 - v21300)
   t77 = (v21334 + v2833)
   t78 = (v21336 + v21300)
   t79 = (v21326 - v21356)
   t80 = (v21344 + v21356)
   t81 = (v21368 + v21378)
   t82 = concat(extract<63:8>(v21310), v12744)
   t83 = concat(extract<63:8>(v21310), v12959)
   t84 = (v21495 + v21294)
   t85 = -(v21523)
   t86 = (v21486 + v21523)
   t87 = (v21547 - v21554)
   t88 = (v21562 - v21539)
   t89 = (v21578 + v21570)
   t90 = (v21495 + v21588)
   t91 = (v21590 - v21523)
   t92 = (v21598 - v21539)
   t93 = (v21554 + v21614)
   t94 = (v21616 + v21539)
   t95 = (v21606 - v21632)
   t96 = (v21624 + v21632)
   t97 = concat(extract<63:8>(v21656), 0x0)
   t98 = (v21687 + v21679)
   t99 = (v21679 + v21588)
  t100 = -(v21697)
  t101 = (v21705 - v21697)
  t102 = (v21670 + v21614)
  t103 = (v21729 + v21697)
  t104 = (v21721 - v21745)
  t105 = (v21737 + v21745)
  t106 = (v21757 + v21765)
  t107 = (v21792 - v21796)
  t108 = (v21785 + v21798)
  t109 = (v21814 + v21806)
  t110 = (v22307 - v22282)
  t111 = (v22282 + v22297)
  t112 = (v22335 + v21794)
  t113 = (v22337 + v22349)
  t114 = (v22375 - v22327)
  t115 = (v22389 - v22385)
  t116 = (v22385 + v22327)
  t117 = (v22424 + v21798)
  t118 = (v22450 + v22442)
  t119 = (v22464 - v22460)
  t120 = (v22460 + v22327)
  t121 = (v22501 + v21798)
  t122 = (v22516 + v22508)
  t123 = (v22530 - v22526)
  t124 = (v22526 + v22327)
  t125 = (v22767 + v22774)
  t126 = (v22784 + v22776)
  t127 = (v22800 - v22794)
  t128 = (v22794 + v22810)
  t129 = (v22913 + v22774)
  t130 = (v22928 + v22920)
  t131 = (v22940 + v22774)
  t132 = (v22955 + v22947)
  t133 = (v23004 - v22998)
  t134 = (v22998 + v22810)
  t135 = (v23041 - v23037)
  t136 = (v23037 + v22810)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2805)
  t222 = extract<55:48>(v2805)
  t223 = extract<47:40>(v2805)
  t224 = extract<39:32>(v2805)
  t225 = extract<31:24>(v2805)
  t226 = extract<23:16>(v2805)
  t227 = extract<15:8>(v2805)
  t228 = extract<63:56>(v2899)
  t229 = extract<55:48>(v2899)
  t230 = extract<47:40>(v2899)
  t231 = extract<39:32>(v2899)
  t232 = extract<31:24>(v2899)
  t233 = extract<23:16>(v2899)
  t234 = extract<15:8>(v2899)
  t235 = extract<63:56>(v2995)
  t236 = extract<55:48>(v2995)
  t237 = extract<47:40>(v2995)
  t238 = extract<39:32>(v2995)
  t239 = extract<31:24>(v2995)
  t240 = extract<23:16>(v2995)
  t241 = extract<15:8>(v2995)
  t242 = extract<63:56>(v3010)
  t243 = extract<55:48>(v3010)
  t244 = extract<47:40>(v3010)
  t245 = extract<39:32>(v3010)
  t246 = extract<31:24>(v3010)
  t247 = extract<23:16>(v3010)
  t248 = extract<15:8>(v3010)
  t249 = extract<63:56>(v3049)
  t250 = extract<55:48>(v3049)
  t251 = extract<47:40>(v3049)
  t252 = extract<39:32>(v3049)
  t253 = extract<31:24>(v3049)
  t254 = extract<23:16>(v3049)
  t255 = extract<15:8>(v3049)
  t256 = extract<63:56>(v3140)
  t257 = extract<55:48>(v3140)
  t258 = extract<47:40>(v3140)
  t259 = extract<39:32>(v3140)
  t260 = extract<31:24>(v3140)
  t261 = extract<23:16>(v3140)
  t262 = extract<15:8>(v3140)
  t263 = extract<63:56>(v2833)
  t264 = extract<55:48>(v2833)
  t265 = extract<47:40>(v2833)
  t266 = extract<39:32>(v2833)
  t267 = extract<31:24>(v2833)
  t268 = extract<23:16>(v2833)
  t269 = extract<15:8>(v2833)
  t270 = extract<31:0>(v3582)
  t271 = extract<31:0>(v3730)
  t272 = extract<63:56>(v3557)
  t273 = extract<55:48>(v3557)
  t274 = extract<47:40>(v3557)
  t275 = extract<39:32>(v3557)
  t276 = extract<31:24>(v3557)
  t277 = extract<23:16>(v3557)
  t278 = extract<15:8>(v3557)
  t279 = extract<63:56>(v4041)
  t280 = extract<55:48>(v4041)
  t281 = extract<47:40>(v4041)
  t282 = extract<39:32>(v4041)
  t283 = extract<31:24>(v4041)
  t284 = extract<23:16>(v4041)
  t285 = extract<15:8>(v4041)
  t286 = extract<63:56>(v4232)
  t287 = extract<55:48>(v4232)
  t288 = extract<47:40>(v4232)
  t289 = extract<39:32>(v4232)
  t290 = extract<31:24>(v4232)
  t291 = extract<23:16>(v4232)
  t292 = extract<15:8>(v4232)
  t293 = extract<63:56>(v4285)
  t294 = extract<55:48>(v4285)
  t295 = extract<47:40>(v4285)
  t296 = extract<39:32>(v4285)
  t297 = extract<31:24>(v4285)
  t298 = extract<23:16>(v4285)
  t299 = extract<15:8>(v4285)
  t300 = extract<63:56>(v4355)
  t301 = extract<55:48>(v4355)
  t302 = extract<47:40>(v4355)
  t303 = extract<39:32>(v4355)
  t304 = extract<31:24>(v4355)
  t305 = extract<23:16>(v4355)
  t306 = extract<15:8>(v4355)
  t307 = extract<63:56>(v4382)
  t308 = extract<55:48>(v4382)
  t309 = extract<47:40>(v4382)
  t310 = extract<39:32>(v4382)
  t311 = extract<31:24>(v4382)
  t312 = extract<23:16>(v4382)
  t313 = extract<15:8>(v4382)
  t314 = extract<63:56>(v4411)
  t315 = extract<55:48>(v4411)
  t316 = extract<47:40>(v4411)
  t317 = extract<39:32>(v4411)
  t318 = extract<31:24>(v4411)
  t319 = extract<23:16>(v4411)
  t320 = extract<15:8>(v4411)
  t321 = extract<63:56>(v22356)
  t322 = extract<55:48>(v22356)
  t323 = extract<47:40>(v22356)
  t324 = extract<39:32>(v22356)
  t325 = extract<31:24>(v22356)
  t326 = extract<23:16>(v22356)
  t327 = extract<15:8>(v22356)
  t328 = extract<63:56>(v21798)
  t329 = extract<55:48>(v21798)
  t330 = extract<47:40>(v21798)
  t331 = extract<39:32>(v21798)
  t332 = extract<31:24>(v21798)
  t333 = extract<23:16>(v21798)
  t334 = extract<15:8>(v21798)
  t335 = extract<63:56>(v23018)
  t336 = extract<55:48>(v23018)
  t337 = extract<47:40>(v23018)
  t338 = extract<39:32>(v23018)
  t339 = extract<31:24>(v23018)
  t340 = extract<23:16>(v23018)
  t341 = extract<15:8>(v23018)
  t342 = extract<63:56>(v23051)
  t343 = extract<55:48>(v23051)
  t344 = extract<47:40>(v23051)
  t345 = extract<39:32>(v23051)
  t346 = extract<31:24>(v23051)
  t347 = extract<23:16>(v23051)
  t348 = extract<15:8>(v23051)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142532303: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141efff5b: mov rbp, rsp
    rbp = v2770;

    // 0x141efff5e: sub rsp, 0x640
    rsp = 0x7fff001fe7f0;

    // 0x141efff65: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141efff70: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141efff8b: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141efff93: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141efffce: mov rsi, rdx
    rsi = v2835;

    // 0x141efffdc: sub rdx, r10
    rdx = t1;

    // 0x141efffdf: mov rcx, rdx
    rcx = v2899;

    // 0x141efffe2: mov r9, rdx
    r9 = v2899;

    // 0x141efffe9: sub rcx, rax
    rcx = t2;

    // 0x141effff6: add rdx, rcx
    rdx = t3;

    // 0x141f00002: imul rdx, rdi
    rdx = v2932;

    // 0x141f0000d: add rax, r10
    rax = t4;

    // 0x141f00010: add rax, rdx
    rax = t5;

    // 0x141f0001a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141f0002f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141f0003e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141f0004d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141f0005c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141f0006b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141f000c2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141f00123: mov bl, byte ptr [rcx + rax]
    rbx = t6;

    // 0x141f00147: mov r8, rsi
    r8 = v2893;

    // 0x141f0015a: imul rdx, rdi
    rdx = v3263;

    // 0x141f00171: mov rdi, rsi
    rdi = v3292;

    // 0x141f0017b: mov rcx, r9
    rcx = v2909;

    // 0x141f0017e: sub rcx, rax
    rcx = t7;

    // 0x141f00181: sub rcx, rdx
    rcx = t8;

    // 0x141f0018e: add rsi, rcx
    rsi = t9;

    // 0x141f00191: mov r14, r10
    r14 = v2833;

    // 0x141f00198: add rax, r10
    rax = t10;

    // 0x141f0019b: add rax, rdx
    rax = t11;

    // 0x141f001a2: add rax, rsi
    rax = v3356;

    // 0x141f001cc: mov rdi, rcx
    rdi = v3393;

    // 0x141f001cf: mov r9, rcx
    r9 = v3393;

    // 0x141f001d2: xor rdi, rdx
    rdi = v3400;

    // 0x141f001d9: mov rax, rdi
    rax = v3413;

    // 0x141f001e3: mov r15, r8
    r15 = v3251;

    // 0x141f001f2: mov r11, rdi
    r11 = v3413;

    // 0x141f0020a: mov r8, r9
    r8 = v3404;

    // 0x141f0020d: mov r13, r9
    r13 = v3404;

    // 0x141f00210: xor r8, rsi
    r8 = v3476;

    // 0x141f00217: mov rax, r8
    rax = v3489;

    // 0x141f0021e: mov r9, r8
    r9 = v3489;

    // 0x141f00233: mov rax, r11
    rax = v3529;

    // 0x141f00251: sub r12, r14
    r12 = t12;

    // 0x141f00261: shr bl, 1
    rbx = t6;

    // 0x141f00263: xor bl, 1
    rbx = t13;

    // 0x141f00266: mov r11d, ebx
    r11 = t14;

    // 0x141f0026f: mov rsi, rax
    rsi = v3533;

    // 0x141f0027f: setne bl
    rbx = t13;

    // 0x141f0028f: mov r8, r13
    r8 = v3480;

    // 0x141f00299: xor r8, r15
    r8 = v3621;

    // 0x141f002a0: mov rax, r8
    rax = v3643;

    // 0x141f002a7: mov r9, r8
    r9 = v3643;

    // 0x141f002b9: shr r9, cl
    r9 = v3666;

    // 0x141f002c3: or bl, r11b
    rbx = t13;

    // 0x141f002c9: mov r10, rsi
    r10 = v3603;

    // 0x141f002e0: setne r11b
    r11 = t15;

    // 0x141f002f2: mov r8, r13
    r8 = v3480;

    // 0x141f002f5: xor r8, rsi
    r8 = v3736;

    // 0x141f002fc: mov rax, r8
    rax = v3747;

    // 0x141f00303: mov r9, r8
    r9 = v3747;

    // 0x141f0032e: mov eax, r11d
    rax = t16;

    // 0x141f00331: or al, cl
    rax = t17;

    // 0x141f00333: or al, bl
    rax = t17;

    // 0x141f0033b: mov r14, r12
    r14 = v3557;

    // 0x141f0033e: lea rax, [rdi + r12]
    rax = t18;

    // 0x141f00342: imul rax, rcx
    rax = v3842;

    // 0x141f00346: mov rsi, rcx
    rsi = v3833;

    // 0x141f00349: mov r9, qword ptr [rbp - 0x80]
    r9 = v2899;

    // 0x141f0034d: add rdi, r9
    rdi = t19;

    // 0x141f00350: sub rdi, rax
    rdi = t20;

    // 0x141f00353: mov r15, qword ptr [rbp - 0x70]
    r15 = v2833;

    // 0x141f00357: add rdx, r15
    rdx = t21;

    // 0x141f0035a: add rdx, rax
    rdx = t22;

    // 0x141f0035d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2895;

    // 0x141f00364: imul rdi, r8
    rdi = v3860;

    // 0x141f00368: add rdx, rdi
    rdx = t23;

    // 0x141f00383: mov r13, qword ptr [rbp - 0x30]
    r13 = v3251;

    // 0x141f00397: lea rdx, [rax + r12]
    rdx = t24;

    // 0x141f0039b: mov rdi, rsi
    rdi = v3848;

    // 0x141f003a5: imul rdx, rsi
    rdx = v3942;

    // 0x141f003a9: add rax, r9
    rax = t25;

    // 0x141f003ac: sub rax, rdx
    rax = t26;

    // 0x141f003af: add rcx, r15
    rcx = t27;

    // 0x141f003b2: add rcx, rdx
    rcx = t28;

    // 0x141f003b5: imul rax, r8
    rax = v3969;

    // 0x141f003b9: add rcx, rax
    rcx = t29;

    // 0x141f003e5: lea r8, [r11 + r12]
    r8 = t30;

    // 0x141f003f7: mov r12, rdi
    r12 = v3944;

    // 0x141f003fa: imul r12, r8
    r12 = v4041;

    // 0x141f00404: mov r9, qword ptr [rbp - 0x170]
    r9 = v3378;

    // 0x141f00418: mov r8, r9
    r8 = v4073;

    // 0x141f0043f: or rax, r8
    rax = v4086;

    // 0x141f00445: mov rsi, r9
    rsi = v4073;

    // 0x141f00467: or rax, rcx
    rax = v4195;

    // 0x141f0046a: mov rsi, rax
    rsi = v4202;

    // 0x141f0047e: add rcx, r15
    rcx = t31;

    // 0x141f00481: add rcx, rdx
    rcx = t32;

    // 0x141f0048b: mov rdi, r11
    rdi = v4033;

    // 0x141f0048e: mov rax, r11
    rax = v4033;

    // 0x141f00491: sub rax, r15
    rax = t33;

    // 0x141f00494: add rax, rsi
    rax = t34;

    // 0x141f00497: sub rax, r12
    rax = t35;

    // 0x141f0049a: imul rax, qword ptr [rbp - 0xb8]
    rax = v4271;

    // 0x141f004a2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2899;

    // 0x141f004a6: add rdi, rsi
    rdi = t36;

    // 0x141f004b0: sub rdi, r12
    rdi = t37;

    // 0x141f004b3: sub rdi, rax
    rdi = t38;

    // 0x141f004b6: add r12, rcx
    r12 = t39;

    // 0x141f004b9: add r12, rax
    r12 = t40;

    // 0x141f004c9: sub r14, rax
    r14 = t41;

    // 0x141f004d6: add r14, rcx
    r14 = t42;

    // 0x141f004e0: sub rsi, rax
    rsi = t43;

    // 0x141f004e3: add rsi, rcx
    rsi = t44;

    // 0x141f004f7: add r13, r15
    r13 = t45;

    // 0x141f004fa: add r13, rax
    r13 = t46;

    // 0x141f00504: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3075;

    // 0x141f0050b: mov r8, r14
    r8 = v4430;

    // 0x141f00519: mov rax, r14
    rax = v4430;

    // 0x141f0051c: mov r11, r14
    r11 = v4430;

    // 0x141f0053b: mov rcx, r14
    rcx = v4430;

    // 0x141f00555: mov r10, qword ptr [rbp - 0x48]
    r10 = v3192;

    // 0x141f00559: mov rcx, r10
    rcx = v4544;

    // 0x141f0056b: or rax, rcx
    rax = v4566;

    // 0x141f0056e: mov rcx, r14
    rcx = v4430;

    // 0x141f0058d: or rax, rcx
    rax = v4600;

    // 0x141f00590: mov rcx, r14
    rcx = v4430;

    // 0x141f0059e: mov r9, rcx
    r9 = v4625;

    // 0x141f005a5: or r9, rax
    r9 = v4616;

    // 0x141f005c2: or r9, rax
    r9 = v4661;

    // 0x141f005cf: mov r8, r9
    r8 = v4677;

    // 0x141f005d2: mov r14, r9
    r14 = v4677;

    // 0x141f005d5: xor r8, rsi
    r8 = v4684;

    // 0x141f005dc: mov rax, r8
    rax = v4697;

    // 0x141f005e3: mov r9, r8
    r9 = v4697;

    // 0x141f005fa: mov rbx, r9
    rbx = v4739;

    // 0x141f00607: mov r8, r14
    r8 = v4688;

    // 0x141f0060a: mov r15, r14
    r15 = v4688;

    // 0x141f0060d: xor r8, rsi
    r8 = v4745;

    // 0x141f00614: mov rax, r8
    rax = v4758;

    // 0x141f0061b: mov r9, r8
    r9 = v4758;

    // 0x141f0063a: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3848;

    // 0x141f00641: imul r8, qword ptr [rbp - 0xa0]
    r8 = v4355;

    // 0x141f00649: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4382;

    // 0x141f00650: sub rsi, r8
    rsi = t47;

    // 0x141f00653: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v4816;

    // 0x141f0065b: add r8, r13
    r8 = t48;

    // 0x141f00681: mov rax, r10
    rax = v4544;

    // 0x141f00692: mov r13, rbx
    r13 = v4743;

    // 0x141f006c4: mov rdi, r15
    rdi = v4749;

    // 0x141f006ce: xor rdi, rdx
    rdi = v4947;

    // 0x141f006d5: mov rax, rdi
    rax = v4969;

    // 0x141f006dc: mov r9, rdi
    r9 = v4969;

    // 0x141f00726: mov rsi, r15
    rsi = v4749;

    // 0x141f00729: xor rsi, rdx
    rsi = v5061;

    // 0x141f00730: mov rax, rsi
    rax = v5072;

    // 0x141f00737: mov rdi, rsi
    rdi = v5072;

    // 0x141f0076d: mov rdi, r10
    rdi = v4544;

    // 0x141f0078a: mov rax, r11
    rax = v4454;

    // 0x141f007be: mov rdx, rdi
    rdx = v5282;

    // 0x141f007c1: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x141f007c6: mov r14, qword ptr [rbp - 0x18]
    r14 = v3101;

    // 0x141f007ca: mov rax, r14
    rax = v5293;

    // 0x141f007d6: mov rsi, r13
    rsi = v5304;

    // 0x141f007e4: mov rax, r8
    rax = v5323;

    // 0x141f007eb: or rdx, rax
    rdx = v5327;

    // 0x141f007f8: mov rdi, r14
    rdi = v5293;

    // 0x141f007ff: mov rax, r13
    rax = v5304;

    // 0x141f00845: or rdx, rsi
    rdx = v5457;

    // 0x141f0084c: mov rsi, r14
    rsi = v5293;

    // 0x141f00853: mov r9, r13
    r9 = v5304;

    // 0x141f008a6: or rdx, rax
    rdx = v5623;

    // 0x141f008a9: mov rax, qword ptr [rbp - 0xb0]
    rax = v3088;

    // 0x141f008b5: mov rax, qword ptr [rbp - 0x30]
    rax = v3251;

    // 0x141f008f2: or rdx, rcx
    rdx = v5709;

    // 0x141f0095e: or rdx, rsi
    rdx = v5867;

    // 0x141f009aa: mov rax, r14
    rax = v5293;

    // 0x141f009b1: mov rsi, r13
    rsi = v5304;

    // 0x141f009be: mov rax, rdi
    rax = v6040;

    // 0x141f009d2: or rdx, rax
    rdx = v6053;

    // 0x141f009dc: mov rcx, r14
    rcx = v5293;

    // 0x141f009e3: mov rax, r13
    rax = v5304;

    // 0x141f00a29: or rdx, rsi
    rdx = v6185;

    // 0x141f00a30: mov rsi, r14
    rsi = v5293;

    // 0x141f00a37: mov r11, r13
    r11 = v5304;

    // 0x141f00a87: or rdx, rax
    rdx = v6351;

    // 0x141f00a8a: mov rcx, r14
    rcx = v5293;

    // 0x141f00a96: mov rdi, r13
    rdi = v5304;

    // 0x141f00aa6: mov r9, rdi
    r9 = v6391;

    // 0x141f00aba: or rdx, rcx
    rdx = v6412;

    // 0x141f00acc: mov rcx, r13
    rcx = v5304;

    // 0x141f00b07: or rdx, r9
    rdx = v6526;

    // 0x141f00b0a: mov r9, r13
    r9 = v5304;

    // 0x141f00b48: or rdx, rax
    rdx = v6634;

    // 0x141f00b55: mov r9, rdx
    r9 = v6641;

    // 0x141f00b58: mov r12, rdx
    r12 = v6641;

    // 0x141f00b62: mov rax, r9
    rax = v6661;

    // 0x141f00b69: mov rdx, r9
    rdx = v6661;

    // 0x141f00b85: mov r11, r12
    r11 = v6652;

    // 0x141f00b8f: mov rax, r11
    rax = v6707;

    // 0x141f00b96: mov rbx, r11
    rbx = v6707;

    // 0x141f00be0: mov rdi, r12
    rdi = v6652;

    // 0x141f00bea: mov rax, rdi
    rax = v6819;

    // 0x141f00bf1: mov r9, rdi
    r9 = v6819;

    // 0x141f00c37: mov rdi, r12
    rdi = v6652;

    // 0x141f00c41: mov rax, rdi
    rax = v6927;

    // 0x141f00c48: mov r9, rdi
    r9 = v6927;

    // 0x141f00c88: mov rdi, r14
    rdi = v5293;

    // 0x141f00c8f: mov rcx, r13
    rcx = v5304;

    // 0x141f00c9e: mov rsi, r14
    rsi = v5293;

    // 0x141f00ca5: mov rax, r13
    rax = v5304;

    // 0x141f00cd1: mov rdi, r14
    rdi = v5293;

    // 0x141f00cd4: mov r8, r14
    r8 = v5293;

    // 0x141f00cdb: mov r11, r13
    r11 = v5304;

    // 0x141f00d1c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3088;

    // 0x141f00d47: mov r12, r8
    r12 = v7155;

    // 0x141f00e4d: mov rcx, r13
    rcx = v5304;

    // 0x141f00e5b: mov rcx, r10
    rcx = v5686;

    // 0x141f00e92: mov r11, r10
    r11 = v5686;

    // 0x141f00ea2: mov rsi, r13
    rsi = v5304;

    // 0x141f00fd3: or r8, rdx
    r8 = v8331;

    // 0x141f0101a: or r8, rsi
    r8 = v8463;

    // 0x141f01054: or r8, rax
    r8 = v8562;

    // 0x141f01057: mov rax, r14
    rax = v7299;

    // 0x141f0105e: mov rcx, r10
    rcx = v5686;

    // 0x141f0106a: mov rax, rsi
    rax = v8602;

    // 0x141f0107e: or r8, rax
    r8 = v8615;

    // 0x141f01081: mov rdx, r10
    rdx = v5686;

    // 0x141f01095: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3101;

    // 0x141f01099: mov r9, rdi
    r9 = v8669;

    // 0x141f010dd: or r8, rsi
    r8 = v8765;

    // 0x141f010e3: mov rbx, rdi
    rbx = v8669;

    // 0x141f010eb: mov rsi, r10
    rsi = v5686;

    // 0x141f0113f: or r8, rax
    r8 = v8933;

    // 0x141f01142: mov rax, r14
    rax = v7299;

    // 0x141f01149: mov rdx, r10
    rdx = v5686;

    // 0x141f01157: mov rax, rdi
    rax = v8975;

    // 0x141f0116b: or r8, rax
    r8 = v8988;

    // 0x141f01174: mov rcx, r14
    rcx = v7299;

    // 0x141f01180: mov rax, r10
    rax = v5686;

    // 0x141f011c5: or r8, rsi
    r8 = v9129;

    // 0x141f011cd: mov rsi, r14
    rsi = v7299;

    // 0x141f011d4: mov rdi, r10
    rdi = v5686;

    // 0x141f0121b: or r8, rax
    r8 = v9280;

    // 0x141f0121e: mov r14, qword ptr [rbp - 0x48]
    r14 = v3192;

    // 0x141f0122d: mov r12, qword ptr [rbp - 0x180]
    r12 = v4923;

    // 0x141f01252: or r8, rcx
    r8 = v9343;

    // 0x141f0129a: or r8, rdi
    r8 = v9455;

    // 0x141f012d9: or r8, rax
    r8 = v9563;

    // 0x141f012e6: mov rdx, r8
    rdx = v9570;

    // 0x141f012f0: mov rax, rdx
    rax = v9588;

    // 0x141f012f7: mov r9, rdx
    r9 = v9588;

    // 0x141f01311: mov rdi, r8
    rdi = v9570;

    // 0x141f0131b: mov rax, rdi
    rax = v9634;

    // 0x141f01322: mov r15, rdi
    r15 = v9634;

    // 0x141f01366: mov rsi, r8
    rsi = v9570;

    // 0x141f01370: mov rax, rsi
    rax = v9744;

    // 0x141f01377: mov rdi, rsi
    rdi = v9744;

    // 0x141f013be: mov rax, r8
    rax = v9841;

    // 0x141f013c5: mov rdi, r8
    rdi = v9841;

    // 0x141f013f1: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3088;

    // 0x141f013f8: mov rcx, r15
    rcx = v9918;

    // 0x141f01408: mov rsi, r10
    rsi = v5686;

    // 0x141f0141b: mov rdx, r10
    rdx = v5686;

    // 0x141f01440: mov rsi, r10
    rsi = v5686;

    // 0x141f0147e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3075;

    // 0x141f014bb: mov r11, r12
    r11 = v9311;

    // 0x141f0156c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7758;

    // 0x141f01579: mov rdi, rsi
    rdi = v10527;

    // 0x141f01670: mov rdx, r10
    rdx = v5686;

    // 0x141f0167c: mov rdi, rdx
    rdi = v10931;

    // 0x141f01683: or r9, rcx
    r9 = v10943;

    // 0x141f01696: mov rcx, r10
    rcx = v5686;

    // 0x141f016cd: or r9, rdi
    r9 = v11050;

    // 0x141f0170a: or r9, rax
    r9 = v11156;

    // 0x141f0172b: or r9, rcx
    r9 = v11195;

    // 0x141f01777: or r9, rsi
    r9 = v11306;

    // 0x141f017b3: or r9, rax
    r9 = v11405;

    // 0x141f017b6: mov r13, qword ptr [rbp - 0x48]
    r13 = v3192;

    // 0x141f017c3: mov rax, rcx
    rax = v11440;

    // 0x141f017c6: mov rdi, rcx
    rdi = v11440;

    // 0x141f017da: or r9, rax
    r9 = v11446;

    // 0x141f01837: or r9, r8
    r9 = v11591;

    // 0x141f01892: or r9, rax
    r9 = v11742;

    // 0x141f018bd: or r9, rcx
    r9 = v11799;

    // 0x141f01907: or r9, rdx
    r9 = v11911;

    // 0x141f01946: or r9, rax
    r9 = v12019;

    // 0x141f01953: mov r8, r9
    r8 = v12035;

    // 0x141f01956: xor r8, rdi
    r8 = v12042;

    // 0x141f0195d: mov rax, r8
    rax = v12053;

    // 0x141f01964: mov rsi, r8
    rsi = v12053;

    // 0x141f01980: mov r12, r9
    r12 = v12035;

    // 0x141f01983: xor r9, rbx
    r9 = v12088;

    // 0x141f0198a: mov rax, r9
    rax = v12099;

    // 0x141f01991: mov r14, r9
    r14 = v12099;

    // 0x141f019d4: mov rdi, r12
    rdi = v12090;

    // 0x141f019de: xor rdi, rsi
    rdi = v12189;

    // 0x141f019e5: mov rax, rdi
    rax = v12211;

    // 0x141f019ec: mov r8, rdi
    r8 = v12211;

    // 0x141f01a30: mov rdi, r12
    rdi = v12090;

    // 0x141f01a33: xor rdi, rsi
    rdi = v12301;

    // 0x141f01a3a: mov rax, rdi
    rax = v12312;

    // 0x141f01a41: mov r8, rdi
    r8 = v12312;

    // 0x141f01a9e: or rcx, qword ptr [rbp - 0xd8]
    rcx = v3848;

    // 0x141f01aa5: mov r8, qword ptr [rbp - 0x188]
    r8 = v3557;

    // 0x141f01aac: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4858;

    // 0x141f01ab0: lea rax, [rsi + r8]
    rax = t49;

    // 0x141f01ab4: imul rax, rcx
    rax = v12456;

    // 0x141f01ab8: mov r15, rcx
    r15 = v12445;

    // 0x141f01abb: mov r11, qword ptr [rbp - 0x80]
    r11 = v2899;

    // 0x141f01abf: add rsi, r11
    rsi = t50;

    // 0x141f01ac2: sub rsi, rax
    rsi = t51;

    // 0x141f01ac5: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2833;

    // 0x141f01ac9: mov r12, qword ptr [rbp - 0x60]
    r12 = v4838;

    // 0x141f01acd: add r12, rbx
    r12 = t52;

    // 0x141f01ad0: add r12, rax
    r12 = t53;

    // 0x141f01ad3: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2895;

    // 0x141f01ada: imul rsi, r14
    rsi = v12474;

    // 0x141f01ade: add r12, rsi
    r12 = t54;

    // 0x141f01aeb: mov r9, qword ptr [rbp - 0x30]
    r9 = v3251;

    // 0x141f01aff: mov rsi, rcx
    rsi = v12529;

    // 0x141f01b02: sub rsi, rbx
    rsi = t55;

    // 0x141f01b05: add rsi, qword ptr [rbp - 0x148]
    rsi = t56;

    // 0x141f01b0c: lea rdi, [rcx + r8]
    rdi = t57;

    // 0x141f01b10: imul rdi, r15
    rdi = v12555;

    // 0x141f01b14: sub rsi, rdi
    rsi = t58;

    // 0x141f01b17: add rcx, r11
    rcx = t59;

    // 0x141f01b1a: sub rcx, rdi
    rcx = t60;

    // 0x141f01b1d: add rax, rbx
    rax = t61;

    // 0x141f01b20: mov r8, rbx
    r8 = v12482;

    // 0x141f01b23: add rax, rdi
    rax = t62;

    // 0x141f01b26: imul rsi, r14
    rsi = v12561;

    // 0x141f01b2a: sub rcx, rsi
    rcx = t63;

    // 0x141f01b2d: add rax, rsi
    rax = t64;

    // 0x141f01b38: add rax, rcx
    rax = v12615;

    // 0x141f01b44: mov r13, qword ptr [rbp - 0x180]
    r13 = v4923;

    // 0x141f01ba1: mov rsi, r14
    rsi = v12502;

    // 0x141f01bc3: mov rax, qword ptr [rbp - 0xc8]
    rax = v4041;

    // 0x141f01bca: imul rax, r15
    rax = v12831;

    // 0x141f01bce: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v4285;

    // 0x141f01bd5: sub rdx, rax
    rdx = t65;

    // 0x141f01bd8: add rax, qword ptr [rbp - 0x1d0]
    rax = t66;

    // 0x141f01bdf: imul rdx, r14
    rdx = v12839;

    // 0x141f01bec: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4355;

    // 0x141f01bf3: imul rcx, r15
    rcx = v12868;

    // 0x141f01bf7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4382;

    // 0x141f01bfe: sub rdx, rcx
    rdx = t67;

    // 0x141f01c01: add rcx, qword ptr [rbp - 0x140]
    rcx = t68;

    // 0x141f01c08: imul rdx, r14
    rdx = v12876;

    // 0x141f01c0c: movdqu xmm0, xmmword ptr [rdx + rcx]
    zmm0 = 0x0;

    // 0x141f01c1e: mov rcx, r11
    rcx = v12464;

    // 0x141f01c21: sub rcx, rax
    rcx = t69;

    // 0x141f01c2e: add rdx, rcx
    rdx = t70;

    // 0x141f01c31: imul rdx, r14
    rdx = v12919;

    // 0x141f01c35: add rax, r8
    rax = t71;

    // 0x141f01c38: add rax, rdx
    rax = t72;

    // 0x141f01c51: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3179;

    // 0x141f01c58: mov rdx, r14
    rdx = v12962;

    // 0x141f01c66: mov rcx, r14
    rcx = v12962;

    // 0x141f01c8a: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3205;

    // 0x141f01c91: mov rcx, r12
    rcx = v13038;

    // 0x141f01ca4: mov rax, r14
    rax = v12962;

    // 0x141f01ccb: or rcx, rax
    rcx = v13119;

    // 0x141f01cce: mov rdx, r14
    rdx = v12962;

    // 0x141f01ce0: or rdx, rcx
    rdx = v13126;

    // 0x141f01ce3: mov rax, r12
    rax = v13038;

    // 0x141f01cea: mov r15, rax
    r15 = v13169;

    // 0x141f01cfe: or rdx, rax
    rdx = v13178;

    // 0x141f01d0b: mov rsi, rdx
    rsi = v13194;

    // 0x141f01d0e: xor rsi, r8
    rsi = v13201;

    // 0x141f01d15: mov rax, rsi
    rax = v13212;

    // 0x141f01d1c: mov rdi, rsi
    rdi = v13212;

    // 0x141f01d3a: mov r10, rdx
    r10 = v13194;

    // 0x141f01d3d: xor r10, r9
    r10 = v13254;

    // 0x141f01d44: mov rax, r10
    rax = v13265;

    // 0x141f01d4b: mov rsi, r10
    rsi = v13265;

    // 0x141f01d9a: mov rax, r14
    rax = v12962;

    // 0x141f01dcc: mov r10, rcx
    r10 = v13438;

    // 0x141f01de0: mov r8, rdx
    r8 = v13194;

    // 0x141f01de3: xor r8, rdi
    r8 = v13453;

    // 0x141f01dea: mov rax, r8
    rax = v13464;

    // 0x141f01df1: mov r9, r8
    r9 = v13464;

    // 0x141f01e06: mov rdi, r10
    rdi = v13440;

    // 0x141f01e09: or rdi, rbx
    rdi = v13508;

    // 0x141f01e21: mov r10, rcx
    r10 = v13541;

    // 0x141f01e35: xor rdx, r8
    rdx = v13556;

    // 0x141f01e3c: mov rax, rdx
    rax = v13565;

    // 0x141f01e43: mov r9, rdx
    r9 = v13565;

    // 0x141f01e81: mov r11, r14
    r11 = v12962;

    // 0x141f01ea7: mov rax, r14
    rax = v12962;

    // 0x141f01ee0: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x141f01ee5: mov r15, qword ptr [rbp - 0x20]
    r15 = v2940;

    // 0x141f01ee9: mov rax, r15
    rax = v13806;

    // 0x141f01ef5: mov rdx, r14
    rdx = v13817;

    // 0x141f01f01: mov rax, rcx
    rax = v13836;

    // 0x141f01f04: mov rsi, rcx
    rsi = v13836;

    // 0x141f01f12: or r11, rax
    r11 = v13853;

    // 0x141f01f1a: mov rcx, r15
    rcx = v13806;

    // 0x141f01f21: mov rax, r14
    rax = v13817;

    // 0x141f01f60: or r11, rsi
    r11 = v13971;

    // 0x141f01f67: mov rsi, r15
    rsi = v13806;

    // 0x141f01f6e: mov r9, r14
    r9 = v13817;

    // 0x141f01fbc: or r11, rax
    r11 = v14137;

    // 0x141f01fbf: mov rax, r15
    rax = v13806;

    // 0x141f01fc6: mov rcx, r14
    rcx = v13817;

    // 0x141f01fd4: mov rax, rdx
    rax = v14188;

    // 0x141f01fd7: mov rdi, rdx
    rdi = v14188;

    // 0x141f01ff2: or r11, rax
    r11 = v14205;

    // 0x141f01ffb: mov rdx, r15
    rdx = v13806;

    // 0x141f02007: mov rax, r14
    rax = v13817;

    // 0x141f02049: or r11, r9
    r11 = v14339;

    // 0x141f02051: mov r9, r15
    r9 = v13806;

    // 0x141f02058: mov r10, r14
    r10 = v13817;

    // 0x141f0209f: or r11, rax
    r11 = v14490;

    // 0x141f020a2: mov r8, qword ptr [rbp - 0x28]
    r8 = v2818;

    // 0x141f020b8: mov rsi, rcx
    rsi = v14530;

    // 0x141f020d8: or r11, rcx
    r11 = v14557;

    // 0x141f0210c: mov r10, rsi
    r10 = v14534;

    // 0x141f02147: or r11, rdi
    r11 = v14717;

    // 0x141f02159: mov r9, r14
    r9 = v13817;

    // 0x141f02195: or r11, rax
    r11 = v14843;

    // 0x141f02198: mov rdi, r8
    rdi = v14513;

    // 0x141f0219b: mov rax, r8
    rax = v14513;

    // 0x141f021a2: mov r14, r10
    r14 = v14649;

    // 0x141f021a5: mov rsi, r10
    rsi = v14649;

    // 0x141f021b2: mov rax, rcx
    rax = v14896;

    // 0x141f021c6: or r11, rax
    r11 = v14900;

    // 0x141f021c9: mov r12, r15
    r12 = v13806;

    // 0x141f021d0: mov rdx, r9
    rdx = v14771;

    // 0x141f021e2: mov rdx, r15
    rdx = v13806;

    // 0x141f021e5: mov r8, r15
    r8 = v13806;

    // 0x141f021f0: mov rdx, rdi
    rdx = v14866;

    // 0x141f021f7: mov r13, r9
    r13 = v14771;

    // 0x141f021fa: mov r15, r9
    r15 = v14771;

    // 0x141f02208: mov rax, r10
    rax = v14649;

    // 0x141f0224c: or r11, rsi
    r11 = v15105;

    // 0x141f02262: mov rcx, r14
    rcx = v14877;

    // 0x141f022af: or r11, rax
    r11 = v15294;

    // 0x141f022bc: mov rdi, r11
    rdi = v15310;

    // 0x141f022bf: xor rdi, rsi
    rdi = v15317;

    // 0x141f022c6: mov rax, rdi
    rax = v15328;

    // 0x141f022cd: mov rdx, rdi
    rdx = v15328;

    // 0x141f022e7: mov r8, r11
    r8 = v15310;

    // 0x141f022ea: xor r8, r9
    r8 = v15363;

    // 0x141f022f1: mov rax, r8
    rax = v15374;

    // 0x141f022f8: mov r10, r8
    r10 = v15374;

    // 0x141f02328: mov r10, rcx
    r10 = v15453;

    // 0x141f0233c: mov r8, r11
    r8 = v15310;

    // 0x141f0233f: xor r8, rdi
    r8 = v15468;

    // 0x141f02346: mov rax, r8
    rax = v15479;

    // 0x141f0234d: mov r9, r8
    r9 = v15479;

    // 0x141f02361: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13648;

    // 0x141f02365: or rsi, r10
    rsi = v15523;

    // 0x141f0237d: mov r9, rcx
    r9 = v15556;

    // 0x141f02391: xor r11, rdi
    r11 = v15571;

    // 0x141f02398: mov rax, r11
    rax = v15580;

    // 0x141f0239f: mov r8, r11
    r8 = v15580;

    // 0x141f023df: mov rax, qword ptr [rbp - 0x58]
    rax = v14934;

    // 0x141f02401: mov rax, qword ptr [rbp - 0x60]
    rax = v14971;

    // 0x141f02409: mov rsi, rax
    rsi = v15747;

    // 0x141f02468: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2940;

    // 0x141f02472: mov r12, qword ptr [rbp - 0x28]
    r12 = v2818;

    // 0x141f02481: mov r11, qword ptr [rbp - 0xa0]
    r11 = v14771;

    // 0x141f024af: mov rax, r12
    rax = v15952;

    // 0x141f024bb: mov r8, r11
    r8 = v15972;

    // 0x141f024c6: mov r8, r14
    r8 = v14877;

    // 0x141f0250e: mov r9, r12
    r9 = v15952;

    // 0x141f02515: mov r10, r11
    r10 = v15972;

    // 0x141f02523: mov r10, r14
    r10 = v14877;

    // 0x141f0256a: mov rcx, r12
    rcx = v15952;

    // 0x141f0257a: mov rdx, r14
    rdx = v14877;

    // 0x141f02586: mov r8, rdx
    r8 = v16377;

    // 0x141f025a5: mov rcx, r14
    rcx = v14877;

    // 0x141f025dc: mov r8, r14
    r8 = v14877;

    // 0x141f02613: mov rax, r12
    rax = v15952;

    // 0x141f0261a: mov rdx, r14
    rdx = v14877;

    // 0x141f02634: mov rcx, r14
    rcx = v14877;

    // 0x141f0264a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2940;

    // 0x141f0264e: mov rsi, r13
    rsi = v16717;

    // 0x141f0265c: mov rsi, r11
    rsi = v15972;

    // 0x141f0266c: mov rsi, r13
    rsi = v16717;

    // 0x141f02674: mov rcx, r11
    rcx = v15972;

    // 0x141f026c4: mov r8, r11
    r8 = v15972;

    // 0x141f0271a: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3205;

    // 0x141f02749: or rdi, rcx
    rdi = v17118;

    // 0x141f02793: or rdi, r9
    rdi = v17219;

    // 0x141f027d3: or rdi, rax
    rdi = v17327;

    // 0x141f027df: mov rax, rcx
    rax = v17360;

    // 0x141f027e2: mov r9, rcx
    r9 = v17360;

    // 0x141f027fd: or rdi, rax
    rdi = v17377;

    // 0x141f0284f: or rdi, r10
    rdi = v17506;

    // 0x141f028af: or rdi, rax
    rdi = v17672;

    // 0x141f028db: or rdi, rcx
    rdi = v17724;

    // 0x141f028fb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16066;

    // 0x141f02905: mov r11, rsi
    r11 = v17800;

    // 0x141f02920: or rdi, rsi
    rdi = v17831;

    // 0x141f02959: or rdi, rax
    rdi = v17930;

    // 0x141f02986: or rdi, rcx
    rdi = v17989;

    // 0x141f02989: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3179;

    // 0x141f029e2: or rdi, r9
    rdi = v18121;

    // 0x141f02a22: or rdi, rax
    rdi = v18229;

    // 0x141f02a2f: mov r9, rdi
    r9 = v18245;

    // 0x141f02a32: xor r9, rsi
    r9 = v18252;

    // 0x141f02a39: mov rax, r9
    rax = v18263;

    // 0x141f02a40: mov rdx, r9
    rdx = v18263;

    // 0x141f02a5f: mov r10, rdi
    r10 = v18245;

    // 0x141f02a62: xor r10, r9
    r10 = v18305;

    // 0x141f02a69: mov rax, r10
    rax = v18316;

    // 0x141f02a70: mov r11, r10
    r11 = v18316;

    // 0x141f02aaf: mov r9, rdi
    r9 = v18245;

    // 0x141f02ab2: xor r9, rsi
    r9 = v18401;

    // 0x141f02ab9: mov rax, r9
    rax = v18412;

    // 0x141f02ac0: mov r10, r9
    r10 = v18412;

    // 0x141f02afb: xor rdi, rsi
    rdi = v18493;

    // 0x141f02b02: mov rax, rdi
    rax = v18502;

    // 0x141f02b09: mov r9, rdi
    r9 = v18502;

    // 0x141f02be6: mov r9, rcx
    r9 = v18876;

    // 0x141f02bf0: mov r13, qword ptr [rbp - 0x20]
    r13 = v2940;

    // 0x141f02cb8: mov r15, qword ptr [rbp - 0x48]
    r15 = v16741;

    // 0x141f02cfb: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v16785;

    // 0x141f02d08: mov r8, rdi
    r8 = v19302;

    // 0x141f02d58: mov r10, qword ptr [rbp - 0x28]
    r10 = v2818;

    // 0x141f02d5f: mov r12, qword ptr [rbp - 0x2a0]
    r12 = v14877;

    // 0x141f02e1e: or rdx, rcx
    rdx = v19727;

    // 0x141f02e21: mov r14, qword ptr [rbp - 0xa0]
    r14 = v14771;

    // 0x141f02e86: or rdx, r9
    rdx = v19866;

    // 0x141f02ed1: or rdx, rax
    rdx = v19981;

    // 0x141f02edd: mov rax, rdi
    rax = v20005;

    // 0x141f02ee0: mov r9, rdi
    r9 = v20005;

    // 0x141f02efb: or rdx, rax
    rdx = v20022;

    // 0x141f02f52: or rdx, r9
    rdx = v20158;

    // 0x141f02fa2: or rdx, rax
    rdx = v20298;

    // 0x141f02fa5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3205;

    // 0x141f02fda: or rdx, rcx
    rdx = v20350;

    // 0x141f03028: or rdx, r8
    rdx = v20473;

    // 0x141f0306e: or rdx, rax
    rdx = v20581;

    // 0x141f03071: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2818;

    // 0x141f03075: mov rax, rdi
    rax = v20595;

    // 0x141f0307c: mov rsi, r12
    rsi = v19448;

    // 0x141f0308c: mov rax, r8
    rax = v20625;

    // 0x141f030a0: or rdx, rax
    rdx = v20629;

    // 0x141f030a9: mov rcx, rdi
    rcx = v20595;

    // 0x141f030ac: mov r10, rdi
    r10 = v20595;

    // 0x141f030b9: mov rax, r12
    rax = v19448;

    // 0x141f03100: or rdx, r9
    rdx = v20781;

    // 0x141f03151: or rdx, rax
    rdx = v20919;

    // 0x141f0315e: mov r10, rdx
    r10 = v20935;

    // 0x141f03161: xor r10, rsi
    r10 = v20942;

    // 0x141f03168: mov rax, r10
    rax = v20953;

    // 0x141f0316f: mov rdi, r10
    rdi = v20953;

    // 0x141f0317c: shr rdi, cl
    rdi = v20972;

    // 0x141f03189: mov r11, rdx
    r11 = v20935;

    // 0x141f0318c: xor r11, r9
    r11 = v20988;

    // 0x141f03193: mov rax, r11
    rax = v20999;

    // 0x141f0319a: mov r8, r11
    r8 = v20999;

    // 0x141f031d5: mov r9, rdx
    r9 = v20935;

    // 0x141f031d8: xor r9, rdi
    r9 = v21080;

    // 0x141f031df: mov rax, r9
    rax = v21091;

    // 0x141f031e6: mov r10, r9
    r10 = v21091;

    // 0x141f0321a: xor rdx, r9
    rdx = v21161;

    // 0x141f03221: mov rax, rdx
    rax = v21170;

    // 0x141f03228: mov r10, rdx
    r10 = v21170;

    // 0x141f03251: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v15663;

    // 0x141f0325b: mov rcx, rdi
    rcx = v21159;

    // 0x141f03261: or rcx, rdx
    rcx = v21251;

    // 0x141f03264: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v18388;

    // 0x141f0326b: or rcx, r11
    rcx = v21258;

    // 0x141f0326e: mov r15, qword ptr [rbp - 0x1e0]
    r15 = v18480;

    // 0x141f03275: mov rdx, r15
    rdx = v21274;

    // 0x141f03278: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v18570;

    // 0x141f03285: mov r14, qword ptr [rbp - 0x188]
    r14 = v3557;

    // 0x141f0328c: mov r9, qword ptr [rbp - 0x298]
    r9 = v13335;

    // 0x141f03293: lea rcx, [r9 + r14]
    rcx = t73;

    // 0x141f03297: imul rdx, rcx
    rdx = v21298;

    // 0x141f0329b: mov rbx, qword ptr [rbp - 0x210]
    rbx = v13356;

    // 0x141f032a6: sub rbx, rdx
    rbx = t74;

    // 0x141f032a9: add r9, qword ptr [rbp - 0x80]
    r9 = t75;

    // 0x141f032ad: sub r9, rdx
    r9 = t76;

    // 0x141f032b0: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v13315;

    // 0x141f032b7: add rcx, qword ptr [rbp - 0x70]
    rcx = t77;

    // 0x141f032bb: add rcx, rdx
    rcx = t78;

    // 0x141f032be: mov r8, qword ptr [rbp - 0x168]
    r8 = v12462;

    // 0x141f032c5: mov rdx, rbx
    rdx = v21310;

    // 0x141f032c8: imul rdx, r8
    rdx = v21354;

    // 0x141f032cc: sub r9, rdx
    r9 = t79;

    // 0x141f032cf: add rcx, rdx
    rcx = t80;

    // 0x141f032d2: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2895;

    // 0x141f032d9: imul r9, r12
    r9 = v21360;

    // 0x141f032dd: add rcx, r9
    rcx = t81;

    // 0x141f032e0: mov rdx, rcx
    rdx = v21382;

    // 0x141f032ed: mov bl, byte ptr [rcx + rdx]
    rbx = t82;

    // 0x141f032f0: mov r13, qword ptr [rbp - 0x2d8]
    r13 = v13438;

    // 0x141f032fe: or r13, qword ptr [rbp - 0x290]
    r13 = v21398;

    // 0x141f0330c: or r13, qword ptr [rbp - 0x1f8]
    r13 = v21412;

    // 0x141f0331a: or r13, rsi
    r13 = v21426;

    // 0x141f03320: or r13, rax
    r13 = v21440;

    // 0x141f03323: or r13, r11
    r13 = v21447;

    // 0x141f03329: or bl, byte ptr [rbp - 0x1a8]
    rbx = t83;

    // 0x141f0333c: mov r15, qword ptr [rbp - 0x30]
    r15 = v3251;

    // 0x141f03356: or r13, rax
    r13 = v21475;

    // 0x141f03359: lea rsi, [rdx + r14]
    rsi = t84;

    // 0x141f0335d: mov rdi, r13
    rdi = v21512;

    // 0x141f03360: imul rdi, rsi
    rdi = v21519;

    // 0x141f03368: sub rsi, rdi
    rsi = t85;

    // 0x141f0336b: imul rsi, r8
    rsi = v21531;

    // 0x141f0336f: mov r11, r8
    r11 = v21352;

    // 0x141f0337f: add rcx, rdi
    rcx = t86;

    // 0x141f03382: sub r8, rcx
    r8 = t87;

    // 0x141f03385: sub r8, rsi
    r8 = t88;

    // 0x141f03392: add r9, r8
    r9 = t89;

    // 0x141f03395: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2899;

    // 0x141f03399: add rdx, rbx
    rdx = t90;

    // 0x141f0339c: sub rdx, rdi
    rdx = t91;

    // 0x141f0339f: sub rdx, rsi
    rdx = t92;

    // 0x141f033a2: mov r8, qword ptr [rbp - 0x70]
    r8 = v2833;

    // 0x141f033a6: add rcx, r8
    rcx = t93;

    // 0x141f033a9: add rcx, rsi
    rcx = t94;

    // 0x141f033ac: imul r9, r12
    r9 = v21580;

    // 0x141f033b0: sub rdx, r9
    rdx = t95;

    // 0x141f033b3: add rcx, r9
    rcx = t96;

    // 0x141f033be: add rcx, rdx
    rcx = v21644;

    // 0x141f033cb: mov cl, byte ptr [rdx + rcx]
    rcx = t97;

    // 0x141f033e8: mov rdi, r14
    rdi = v21294;

    // 0x141f033eb: add rdi, rsi
    rdi = t98;

    // 0x141f033ee: imul r13, rdi
    r13 = v21689;

    // 0x141f033f6: add rsi, rbx
    rsi = t99;

    // 0x141f033f9: sub rdi, r13
    rdi = t100;

    // 0x141f033fc: sub rsi, r13
    rsi = t101;

    // 0x141f033ff: add rdx, r8
    rdx = t102;

    // 0x141f03402: add rdx, r13
    rdx = t103;

    // 0x141f03405: imul rdi, r11
    rdi = v21713;

    // 0x141f03409: sub rsi, rdi
    rsi = t104;

    // 0x141f0340c: add rdx, rdi
    rdx = t105;

    // 0x141f0340f: imul rsi, r12
    rsi = v21749;

    // 0x141f03413: add rdx, rsi
    rdx = t106;

    // 0x141f03430: mov r14, r8
    r14 = v21614;

    // 0x141f03433: mov r13, r8
    r13 = v21614;

    // 0x141f0343d: sub r14, rsi
    r14 = t107;

    // 0x141f03440: add rax, r14
    rax = t108;

    // 0x141f0344d: add rdi, rax
    rdi = t109;

    // 0x141f03450: shr cl, 4
    rcx = t97;

    // 0x141f03460: mov r9, rax
    r9 = v21831;

    // 0x141f03463: mov rsi, rax
    rsi = v21831;

    // 0x141f03466: xor r9, r8
    r9 = v21833;

    // 0x141f0346d: mov rdx, r9
    rdx = v21846;

    // 0x141f0347f: mov rax, r9
    rax = v21846;

    // 0x141f0349e: mov r9, rsi
    r9 = v21837;

    // 0x141f034a1: mov r11, rsi
    r11 = v21837;

    // 0x141f034a4: xor r9, r8
    r9 = v21907;

    // 0x141f034ab: mov rdx, r9
    rdx = v21920;

    // 0x141f034b2: mov rsi, r9
    rsi = v21920;

    // 0x141f034ca: mov r10, rsi
    r10 = v21960;

    // 0x141f034fe: mov r8, r11
    r8 = v21911;

    // 0x141f03508: xor r8, rax
    r8 = v22021;

    // 0x141f0350f: mov rdx, r8
    rdx = v22043;

    // 0x141f03516: mov r9, r8
    r9 = v22043;

    // 0x141f03557: mov rbx, rcx
    rbx = v22146;

    // 0x141f0356b: mov r8, r11
    r8 = v21911;

    // 0x141f0356e: xor r8, rax
    r8 = v22161;

    // 0x141f03575: mov rdx, r8
    rdx = v22172;

    // 0x141f0357c: mov r9, r8
    r9 = v22172;

    // 0x141f035c7: imul rdi, r11
    rdi = v21816;

    // 0x141f035cb: mov r12, qword ptr [rbp - 0x78]
    r12 = v2863;

    // 0x141f035cf: or r12, qword ptr [rbp - 0xf0]
    r12 = v3292;

    // 0x141f035e7: mov rax, rcx
    rax = v22299;

    // 0x141f035ea: mov r8, rcx
    r8 = v22299;

    // 0x141f035ed: sub rax, rdi
    rax = t110;

    // 0x141f035f0: add rdi, rdx
    rdi = t111;

    // 0x141f035f3: mov rcx, rdx
    rcx = v22297;

    // 0x141f03608: add rdi, r13
    rdi = t112;

    // 0x141f03615: mov r13, r15
    r13 = v21484;

    // 0x141f0361b: add rdi, rdx
    rdi = t113;

    // 0x141f03625: mov rdx, rdi
    rdx = v22356;

    // 0x141f03628: sub rdx, rcx
    rdx = t114;

    // 0x141f0362b: imul rdx, r11
    rdx = v22377;

    // 0x141f0362f: mov rdi, r8
    rdi = v22309;

    // 0x141f03632: sub rdi, rdx
    rdi = t115;

    // 0x141f03635: add rdx, rcx
    rdx = t116;

    // 0x141f03651: add rdx, r14
    rdx = t117;

    // 0x141f0365e: add rdi, rdx
    rdi = t118;

    // 0x141f03661: imul rdi, r11
    rdi = v22452;

    // 0x141f03665: mov rdx, r8
    rdx = v22309;

    // 0x141f0366c: sub rdx, rdi
    rdx = t119;

    // 0x141f0366f: add rdi, rcx
    rdi = t120;

    // 0x141f03687: add rdi, r14
    rdi = t121;

    // 0x141f03694: add rdx, rdi
    rdx = t122;

    // 0x141f03697: imul rdx, r11
    rdx = v22518;

    // 0x141f0369b: mov rdi, r8
    rdi = v22309;

    // 0x141f0369e: sub rdi, rdx
    rdi = t123;

    // 0x141f036a1: add rdx, rcx
    rdx = t124;

    // 0x141f036bb: mov rax, rsi
    rax = v22333;

    // 0x141f036cc: mov r9, r10
    r9 = v22497;

    // 0x141f036ed: or r8, rax
    r8 = v22652;

    // 0x141f03728: or r8, rax
    r8 = v22740;

    // 0x141f0373c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21798;

    // 0x141f03740: add rax, rdi
    rax = t125;

    // 0x141f0374d: add rcx, rax
    rcx = t126;

    // 0x141f03750: imul rcx, r11
    rcx = v22786;

    // 0x141f03754: mov r8, qword ptr [rbp - 0x68]
    r8 = v22309;

    // 0x141f03758: mov rax, r8
    rax = v22798;

    // 0x141f0375b: sub rax, rcx
    rax = t127;

    // 0x141f03765: add rcx, r9
    rcx = t128;

    // 0x141f03784: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3023;

    // 0x141f0379e: imul rcx, r11
    rcx = v22866;

    // 0x141f037a2: mov rax, r8
    rax = v22798;

    // 0x141f037c0: add rax, rdi
    rax = t129;

    // 0x141f037cd: add rcx, rax
    rcx = t130;

    // 0x141f037dd: add rax, rdi
    rax = t131;

    // 0x141f037ea: add rdi, rax
    rdi = t132;

    // 0x141f03801: mov rdx, r11
    rdx = v22275;

    // 0x141f03808: mov rsi, rcx
    rsi = v22930;

    // 0x141f0380b: imul rsi, r11
    rsi = v22996;

    // 0x141f0380f: mov r11, r8
    r11 = v22798;

    // 0x141f03812: mov rcx, r8
    rcx = v22798;

    // 0x141f03815: sub rcx, rsi
    rcx = t133;

    // 0x141f03818: mov r8, rcx
    r8 = v23006;

    // 0x141f0381b: mov rcx, r9
    rcx = v22810;

    // 0x141f0381e: add rsi, r9
    rsi = t134;

    // 0x141f03828: imul rdi, rdx
    rdi = v22957;

    // 0x141f0382c: mov rsi, r11
    rsi = v23002;

    // 0x141f0382f: sub rsi, rdi
    rsi = t135;

    // 0x141f03832: add rdi, r9
    rdi = t136;

    // 0x141f0383c: imul rax, rdx
    rax = v22975;

    // 0x141f03878: mov r9, r13
    r9 = v22347;

    // 0x141f03885: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3480;

    // 0x141f0388c: xor rcx, rsi
    rcx = v23157;

    // 0x141f03893: mov rdx, rcx
    rdx = v23168;

    // 0x141f0389a: mov r13, rcx
    r13 = v23168;

    // 0x141f0389d: mov rdi, rcx
    rdi = v23168;

    // 0x141f038e2: mov rcx, qword ptr [rbp - 0x310]
    rcx = v4749;

    // 0x141f038e9: xor rcx, rsi
    rcx = v23252;

    // 0x141f038f0: mov rdx, rcx
    rdx = v23263;

    // 0x141f038f7: mov rax, rcx
    rax = v23263;

    // 0x141f038fa: mov rdi, rcx
    rdi = v23263;

    // 0x141f03920: mov rcx, qword ptr [rbp - 0x280]
    rcx = v6652;

    // 0x141f0392e: mov rdx, rcx
    rdx = v23327;

    // 0x141f03935: mov rsi, rcx
    rsi = v23327;

    // 0x141f03938: mov r8, rcx
    r8 = v23327;

    // 0x141f03950: mov r12, r9
    r12 = v23155;

    // 0x141f03959: add edx, 0x4b16b708
    rdx = 0x40259daf;

    // 0x141f03969: mov rcx, qword ptr [rbp - 0x220]
    rcx = v12090;

    // 0x141f03970: xor rcx, rdi
    rcx = v23392;

    // 0x141f03977: mov r8, rcx
    r8 = v23403;

    // 0x141f0397e: mov r15, rcx
    r15 = v23403;

    // 0x141f03981: mov r10, rcx
    r10 = v23403;

    // 0x141f03990: mov r9, r13
    r9 = v23245;

    // 0x141f03995: rol r9, cl
    r9 = 0xee4de77e06538577;

    // 0x141f039a2: movabs r10, 0xd234e96eb591d467
    r10 = 0xd234e96eb591d467;

    // 0x141f039ac: mov rcx, qword ptr [rbp - 0x278]
    rcx = v9570;

    // 0x141f039ba: mov r8, rcx
    r8 = v23471;

    // 0x141f039bd: shr r8, 0x3c
    r8 = 0x4;

    // 0x141f039c1: mov rbx, rcx
    rbx = v23471;

    // 0x141f039c4: mov r11, rcx
    r11 = v23471;

    // 0x141f039e4: mov ecx, edx
    rcx = 0x40259daf;

    // 0x141f039ed: xor r15, qword ptr [rbp - 0x230]
    r15 = 0x49194e93a8be1888;

    // 0x141f03a00: add rbx, rax
    rbx = 0xc51d30259a4ec07f;

    // 0x141f03a0a: mov rax, rbx
    rax = v23573;

    // 0x141f03a1d: imul r14, qword ptr [rbp - 0x228]
    r14 = 0x0;

    // 0x141f03a25: mov rax, qword ptr [rbp - 0x348]
    rax = v2792;

    // 0x141f03a2c: add rax, r13
    rax = 0x9749f9c4e27bff7c;

    // 0x141f03a36: add r13, r14
    r13 = v23245;

    // 0x141f03a39: movabs rsi, 0xcc73491976ccb2d5
    rsi = 0xcc73491976ccb2d5;

    // 0x141f03a43: mov r11, qword ptr [rbp - 0x70]
    r11 = v22497;

    // 0x141f03a47: mov rdi, r11
    rdi = v23647;

    // 0x141f03a4a: xor rdi, rsi
    rdi = v23645;

    // 0x141f03a4d: imul rdi, rsi
    rdi = 0x4c77c023dc64e539;

    // 0x1403de789: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x1403de78e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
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
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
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

    // 0x1403de798: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142532314: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0xed;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142532325: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xcd;
    *(uint8_t*)0x7fff001fefde = 0x36;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x4f;
    *(uint8_t*)0x7fff001fefdb = 0xf5;
    *(uint8_t*)0x7fff001fefda = 0xe;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141efff5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141efff69: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0xc8;
    *(uint8_t*)0x7fff001feaee = 0x4d;
    *(uint8_t*)0x7fff001feaed = 0xed;
    *(uint8_t*)0x7fff001feaec = 0x1d;
    *(uint8_t*)0x7fff001feaeb = 0xd7;
    *(uint8_t*)0x7fff001feaea = 0x8c;
    *(uint8_t*)0x7fff001feae9 = 0x22;
    *(uint64_t*)0x7fff001feae8 = v2792;

    // 0x141efff75: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t221;
    *(uint8_t*)0x7fff001feafe = t222;
    *(uint8_t*)0x7fff001feafd = t223;
    *(uint8_t*)0x7fff001feafc = t224;
    *(uint8_t*)0x7fff001feafb = t225;
    *(uint8_t*)0x7fff001feafa = t226;
    *(uint8_t*)0x7fff001feaf9 = t227;
    *(uint64_t*)0x7fff001feaf8 = v2805;

    // 0x141efff81: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141efffb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2c7335189c080e43;

    // 0x141efffbb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2863;

    // 0x141efffcb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2c7335189c080e44;

    // 0x141efffe5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t228;
    *(uint8_t*)0x7fff001fedb6 = t229;
    *(uint8_t*)0x7fff001fedb5 = t230;
    *(uint8_t*)0x7fff001fedb4 = t231;
    *(uint8_t*)0x7fff001fedb3 = t232;
    *(uint8_t*)0x7fff001fedb2 = t233;
    *(uint8_t*)0x7fff001fedb1 = t234;
    *(uint64_t*)0x7fff001fedb0 = v2899;

    // 0x141effffe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2940;

    // 0x141f00006: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2895;

    // 0x141f00013: mov qword ptr [rbp - 0x408], r12
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x7f;
    *(uint8_t*)0x7fff001fea2c = 0xff;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x1f;
    *(uint8_t*)0x7fff001fea29 = 0xee;
    *(uint64_t*)0x7fff001fea28 = v2673;

    // 0x141f0001f: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = t235;
    *(uint8_t*)0x7fff001feb06 = t236;
    *(uint8_t*)0x7fff001feb05 = t237;
    *(uint8_t*)0x7fff001feb04 = t238;
    *(uint8_t*)0x7fff001feb03 = t239;
    *(uint8_t*)0x7fff001feb02 = t240;
    *(uint8_t*)0x7fff001feb01 = t241;
    *(uint64_t*)0x7fff001feb00 = v2995;

    // 0x141f00037: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t242;
    *(uint8_t*)0x7fff001fecbe = t243;
    *(uint8_t*)0x7fff001fecbd = t244;
    *(uint8_t*)0x7fff001fecbc = t245;
    *(uint8_t*)0x7fff001fecbb = t246;
    *(uint8_t*)0x7fff001fecba = t247;
    *(uint8_t*)0x7fff001fecb9 = t248;
    *(uint64_t*)0x7fff001fecb8 = v3010;

    // 0x141f00046: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3023;

    // 0x141f00055: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint8_t*)0x7fff001feae3 = 0x40;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x3d;
    *(uint64_t*)0x7fff001feae0 = v3036;

    // 0x141f00064: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t249;
    *(uint8_t*)0x7fff001feb0e = t250;
    *(uint8_t*)0x7fff001feb0d = t251;
    *(uint8_t*)0x7fff001feb0c = t252;
    *(uint8_t*)0x7fff001feb0b = t253;
    *(uint8_t*)0x7fff001feb0a = t254;
    *(uint8_t*)0x7fff001feb09 = t255;
    *(uint64_t*)0x7fff001feb08 = v3049;

    // 0x141f00073: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3062;

    // 0x141f00082: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3075;

    // 0x141f00091: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3088;

    // 0x141f000a0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3101;

    // 0x141f000ac: mov qword ptr [rbp - 0x540], rcx
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v3114;

    // 0x141f000bb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3127;

    // 0x141f000ca: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = t256;
    *(uint8_t*)0x7fff001feaf6 = t257;
    *(uint8_t*)0x7fff001feaf5 = t258;
    *(uint8_t*)0x7fff001feaf4 = t259;
    *(uint8_t*)0x7fff001feaf3 = t260;
    *(uint8_t*)0x7fff001feaf2 = t261;
    *(uint8_t*)0x7fff001feaf1 = t262;
    *(uint64_t*)0x7fff001feaf0 = v3140;

    // 0x141f000d9: mov qword ptr [rbp - 0x628], rcx
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v3153;

    // 0x141f000e8: mov qword ptr [rbp - 0x620], rcx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v3166;

    // 0x141f000f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3179;

    // 0x141f00106: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3192;

    // 0x141f00112: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3205;

    // 0x141f00140: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x2c;
    *(uint8_t*)0x7fff001fec76 = 0x3;
    *(uint8_t*)0x7fff001fec75 = 0xaa;
    *(uint8_t*)0x7fff001fec74 = 0x29;
    *(uint8_t*)0x7fff001fec73 = 0x34;
    *(uint8_t*)0x7fff001fec72 = 0xbe;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint64_t*)0x7fff001fec70 = v3233;

    // 0x141f0016a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff7f1c2f25b5e70c;

    // 0x141f00174: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3292;

    // 0x141f00194: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t263;
    *(uint8_t*)0x7fff001fedc6 = t264;
    *(uint8_t*)0x7fff001fedc5 = t265;
    *(uint8_t*)0x7fff001fedc4 = t266;
    *(uint8_t*)0x7fff001fedc3 = t267;
    *(uint8_t*)0x7fff001fedc2 = t268;
    *(uint8_t*)0x7fff001fedc1 = t269;
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x141f001b3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3378;

    // 0x141f001e6: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xcd;
    *(uint8_t*)0x7fff001fee06 = 0x36;
    *(uint8_t*)0x7fff001fee05 = 0x86;
    *(uint8_t*)0x7fff001fee04 = 0x4f;
    *(uint8_t*)0x7fff001fee03 = 0xf5;
    *(uint8_t*)0x7fff001fee02 = 0xe;
    *(uint8_t*)0x7fff001fee01 = 0xe6;
    *(uint64_t*)0x7fff001fee00 = v3251;

    // 0x141f00266: mov r11d, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x141f0027c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf76a45ba8978cf7c;

    // 0x141f00282: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x141f00292: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3480;

    // 0x141f002b0: mov byte ptr [rbp - 0x40], r10b
    *(uint8_t*)0x7fff001fedf0 = 0x62;

    // 0x141f002cc: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0xe0;
    *(uint8_t*)0x7fff001fec7e = 0x73;
    *(uint8_t*)0x7fff001fec7d = 0xf9;
    *(uint8_t*)0x7fff001fec7c = 0x39;
    *(uint8_t*)0x7fff001fec7b = 0x12;
    *(uint8_t*)0x7fff001fec7a = 0x3a;
    *(uint8_t*)0x7fff001fec79 = 0xca;
    *(uint64_t*)0x7fff001fec78 = v3603;

    // 0x141f002dd: cmp r9, rax
    *(bytes<0>*)<sym> = 0x99061ff17f9b8223;

    // 0x141f002e4: mov byte ptr [rbp - 7], r11b
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x141f00325: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7a3fd38a19559a72;

    // 0x141f0032b: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x141f0032e: mov eax, r11d
    *(bytes<0>*)<sym> = t271;

    // 0x141f0039e: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3848;

    // 0x141f003e9: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = t272;
    *(uint8_t*)0x7fff001fecae = t273;
    *(uint8_t*)0x7fff001fecad = t274;
    *(uint8_t*)0x7fff001fecac = t275;
    *(uint8_t*)0x7fff001fecab = t276;
    *(uint8_t*)0x7fff001fecaa = t277;
    *(uint8_t*)0x7fff001feca9 = t278;
    *(uint64_t*)0x7fff001feca8 = v3557;

    // 0x141f003f0: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t279;
    *(uint8_t*)0x7fff001fed6e = t280;
    *(uint8_t*)0x7fff001fed6d = t281;
    *(uint8_t*)0x7fff001fed6c = t282;
    *(uint8_t*)0x7fff001fed6b = t283;
    *(uint8_t*)0x7fff001fed6a = t284;
    *(uint8_t*)0x7fff001fed69 = t285;
    *(uint64_t*)0x7fff001fed68 = v4041;

    // 0x141f00425: cmp eax, edi
    *(bytes<0>*)<sym> = 0x78;

    // 0x141f00435: mov dword ptr [rdi + rcx], esi
    *(uint32_t*)0x7fff001fe7f0 = 0xc967d816;

    // 0x141f0044c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0046d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4202;

    // 0x141f00484: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t286;
    *(uint8_t*)0x7fff001fec66 = t287;
    *(uint8_t*)0x7fff001fec65 = t288;
    *(uint8_t*)0x7fff001fec64 = t289;
    *(uint8_t*)0x7fff001fec63 = t290;
    *(uint8_t*)0x7fff001fec62 = t291;
    *(uint8_t*)0x7fff001fec61 = t292;
    *(uint64_t*)0x7fff001fec60 = v4232;

    // 0x141f004a9: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t293;
    *(uint8_t*)0x7fff001fec6e = t294;
    *(uint8_t*)0x7fff001fec6d = t295;
    *(uint8_t*)0x7fff001fec6c = t296;
    *(uint8_t*)0x7fff001fec6b = t297;
    *(uint8_t*)0x7fff001fec6a = t298;
    *(uint8_t*)0x7fff001fec69 = t299;
    *(uint64_t*)0x7fff001fec68 = v4285;

    // 0x141f004d9: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t300;
    *(uint8_t*)0x7fff001fed96 = t301;
    *(uint8_t*)0x7fff001fed95 = t302;
    *(uint8_t*)0x7fff001fed94 = t303;
    *(uint8_t*)0x7fff001fed93 = t304;
    *(uint8_t*)0x7fff001fed92 = t305;
    *(uint8_t*)0x7fff001fed91 = t306;
    *(uint64_t*)0x7fff001fed90 = v4355;

    // 0x141f004e6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t307;
    *(uint8_t*)0x7fff001fed66 = t308;
    *(uint8_t*)0x7fff001fed65 = t309;
    *(uint8_t*)0x7fff001fed64 = t310;
    *(uint8_t*)0x7fff001fed63 = t311;
    *(uint8_t*)0x7fff001fed62 = t312;
    *(uint8_t*)0x7fff001fed61 = t313;
    *(uint64_t*)0x7fff001fed60 = v4382;

    // 0x141f004fd: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t314;
    *(uint8_t*)0x7fff001fecf6 = t315;
    *(uint8_t*)0x7fff001fecf5 = t316;
    *(uint8_t*)0x7fff001fecf4 = t317;
    *(uint8_t*)0x7fff001fecf3 = t318;
    *(uint8_t*)0x7fff001fecf2 = t319;
    *(uint8_t*)0x7fff001fecf1 = t320;
    *(uint64_t*)0x7fff001fecf0 = v4411;

    // 0x141f00512: mov qword ptr [rbp - 0x300], r8
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v4434;

    // 0x141f00523: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4456;

    // 0x141f00542: mov qword ptr [rbp - 0x530], rcx
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v4503;

    // 0x141f00560: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4548;

    // 0x141f00575: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v4582;

    // 0x141f00597: mov qword ptr [rbp - 0x538], rcx
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v4625;

    // 0x141f0066c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4838;

    // 0x141f0067d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4858;

    // 0x141f00688: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v4879;

    // 0x141f006a1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe2e7778504a7f2bf;

    // 0x141f006a8: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4923;

    // 0x141f006b4: mov dword ptr [rbp - 0x3c8], ecx
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint8_t*)0x7fff001fea68 = 0x0;
    *(uint32_t*)0x7fff001fea68 = 0x0;

    // 0x141f006c7: mov qword ptr [rbp - 0x310], r15
    *(uint64_t*)0x7fff001feb20 = v4749;

    // 0x141f006fa: mov qword ptr [rbp - 0x308], r13
    *(uint8_t*)0x7fff001feb2f = 0xfa;
    *(uint8_t*)0x7fff001feb2e = 0x52;
    *(uint8_t*)0x7fff001feb2d = 0xd6;
    *(uint8_t*)0x7fff001feb2c = 0x93;
    *(uint8_t*)0x7fff001feb2b = 0xde;
    *(uint8_t*)0x7fff001feb2a = 0x9;
    *(uint8_t*)0x7fff001feb29 = 0xb5;
    *(uint64_t*)0x7fff001feb28 = v4904;

    // 0x141f0070d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc69d9ef2762937a8;

    // 0x141f00716: mov dword ptr [rbp - 0x3c4], ecx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint32_t*)0x7fff001fea6c = 0x0;

    // 0x141f00761: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2385589994d24c1f;

    // 0x141f00767: mov dword ptr [rbp - 0x3c0], ecx
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint8_t*)0x7fff001fea70 = 0x0;
    *(uint32_t*)0x7fff001fea70 = 0x0;

    // 0x141f00774: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5160;

    // 0x141f00791: mov qword ptr [rbp - 0x528], rax
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v5205;

    // 0x141f007a8: mov qword ptr [rbp - 0x2c8], r10
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5246;

    // 0x141f00806: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00810: mov qword ptr [rbp - 0x600], r8
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v5390;

    // 0x141f00817: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0082d: mov qword ptr [rbp - 0x5f8], rsi
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v5444;

    // 0x141f00860: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00867: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00875: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0088e: mov qword ptr [rbp - 0x5f0], rax
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v5610;

    // 0x141f00915: mov dword ptr [rbp - 0x400], edi
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0xc9;
    *(uint8_t*)0x7fff001fea31 = 0x67;
    *(uint8_t*)0x7fff001fea30 = 0x0;
    *(uint32_t*)0x7fff001fea30 = 0xc96700;

    // 0x141f00936: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00946: mov qword ptr [rbp - 0x5b8], rsi
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v5854;

    // 0x141f00979: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0097e: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0098f: mov qword ptr [rbp - 0x5a0], rax
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v5978;

    // 0x141f009ee: mov qword ptr [rbp - 0x618], rdi
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v6100;

    // 0x141f009f5: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f009fb: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00a11: mov qword ptr [rbp - 0x610], rsi
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v6163;

    // 0x141f00a45: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00a4c: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00a57: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00a6f: mov qword ptr [rbp - 0x608], rax
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v6329;

    // 0x141f00ac5: mov qword ptr [rbp - 0x5e8], r9
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v6433;

    // 0x141f00ade: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00aef: mov qword ptr [rbp - 0x5e0], r9
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v6504;

    // 0x141f00b1a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00b1f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00b30: mov qword ptr [rbp - 0x5d8], rax
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v6612;

    // 0x141f00bc1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd991d5950f271816;

    // 0x141f00bc9: mov dword ptr [rbp - 0x3bc], ecx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint32_t*)0x7fff001fea74 = 0x0;

    // 0x141f00bd9: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0xd8;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v6652;

    // 0x141f00c0c: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0xe3;
    *(uint8_t*)0x7fff001feb3e = 0x6e;
    *(uint8_t*)0x7fff001feb3d = 0x9f;
    *(uint8_t*)0x7fff001feb3c = 0xc5;
    *(uint8_t*)0x7fff001feb3b = 0xca;
    *(uint8_t*)0x7fff001feb3a = 0x33;
    *(uint8_t*)0x7fff001feb39 = 0xf8;
    *(uint64_t*)0x7fff001feb38 = v6747;

    // 0x141f00c1f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xba4ed33615d95b72;

    // 0x141f00c27: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x141f00c6a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3d03818008810fb8;

    // 0x141f00c75: mov dword ptr [rbp - 0x3b8], eax
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint8_t*)0x7fff001fea78 = 0x0;
    *(uint32_t*)0x7fff001fea78 = 0x0;

    // 0x141f00cac: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00cb5: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00ce2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00cf3: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00cfc: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f00d63: mov dword ptr [rbp - 0x3e4], esi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0xc9;
    *(uint8_t*)0x7fff001fea4c = 0x7;
    *(uint32_t*)0x7fff001fea4c = 0xc907;

    // 0x141f00d70: mov qword ptr [rbp - 0x5d0], rcx
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint64_t*)0x7fff001fe860 = v7401;

    // 0x141f00d97: cmp dl, sil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141f00da5: mov dword ptr [rbp - 0x3dc], r9d
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x2c;
    *(uint32_t*)0x7fff001fea54 = 0x2c;

    // 0x141f00dd1: mov dword ptr [rbp - 0x130], esi
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141f00dd7: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141f00ddd: test cl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x141f00dec: mov dword ptr [rbp - 0x3d8], eax
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint8_t*)0x7fff001fea58 = 0x25;
    *(uint32_t*)0x7fff001fea58 = 0x25;

    // 0x141f00e38: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141f00e47: mov dword ptr [rbp - 0x3ec], esi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x1;
    *(uint32_t*)0x7fff001fea44 = 0x1;

    // 0x141f00e54: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7758;

    // 0x141f00e6e: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141f00e7c: mov dword ptr [rbp - 0x3e8], r11d
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint8_t*)0x7fff001fea48 = 0x19;
    *(uint32_t*)0x7fff001fea48 = 0x19;

    // 0x141f00ea9: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7894;

    // 0x141f00eb0: cmp r9b, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141f00eb6: test cl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141f00ec5: mov dword ptr [rbp - 0x3e0], eax
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint8_t*)0x7fff001fea50 = 0x3;
    *(uint32_t*)0x7fff001fea50 = 0x3;

    // 0x141f00f20: mov dword ptr [rbp - 0x3d4], edi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x2;
    *(uint32_t*)0x7fff001fea5c = 0x2;

    // 0x141f00f26: cmp dl, dil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141f00f2d: test r9b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141f00f45: mov dword ptr [rbp - 0x3d0], r12d
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint8_t*)0x7fff001fea60 = 0xfd;
    *(uint32_t*)0x7fff001fea60 = 0xfd;

    // 0x141f00f79: test bl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141f00f87: cmp sil, cl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141f00f8d: test r9b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141f00fa3: mov dword ptr [rbp - 0x3cc], eax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x9f;
    *(uint32_t*)0x7fff001fea64 = 0x9f;

    // 0x141f00fdd: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141f00ff0: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01002: mov qword ptr [rbp - 0x5c8], rsi
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v8439;

    // 0x141f01027: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0102d: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0103c: mov qword ptr [rbp - 0x5c0], rax
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v8540;

    // 0x141f010a5: mov qword ptr [rbp - 0x5b0], rsi
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v8680;

    // 0x141f010ac: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f010b3: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f010c5: mov qword ptr [rbp - 0x5a8], rsi
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v8743;

    // 0x141f010f8: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f010fd: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0110b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01127: mov qword ptr [rbp - 0x598], rax
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v8911;

    // 0x141f0118b: mov qword ptr [rbp - 0x590], rdi
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v9044;

    // 0x141f01192: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01199: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f011ad: mov qword ptr [rbp - 0x588], rsi
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v9107;

    // 0x141f011db: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f011e0: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f011eb: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01203: mov qword ptr [rbp - 0x580], rax
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v9258;

    // 0x141f0125e: mov dword ptr [rbp - 0x388], edi
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint8_t*)0x7fff001feaa8 = 0x0;
    *(uint32_t*)0x7fff001feaa8 = 0x0;

    // 0x141f01275: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01282: mov qword ptr [rbp - 0x4e0], rdi
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v9433;

    // 0x141f012ac: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f012b2: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f012c1: mov qword ptr [rbp - 0x4d8], rax
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v9541;

    // 0x141f0134c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbc74bdaf55bc7a31;

    // 0x141f01352: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x141f0135f: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0xea;
    *(uint8_t*)0x7fff001febba = 0xc9;
    *(uint8_t*)0x7fff001febb9 = 0x67;
    *(uint64_t*)0x7fff001febb8 = v9570;

    // 0x141f0138b: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0xc6;
    *(uint8_t*)0x7fff001fecd6 = 0xa8;
    *(uint8_t*)0x7fff001fecd5 = 0xb;
    *(uint8_t*)0x7fff001fecd4 = 0x6;
    *(uint8_t*)0x7fff001fecd3 = 0x41;
    *(uint8_t*)0x7fff001fecd2 = 0xc9;
    *(uint8_t*)0x7fff001fecd1 = 0xb8;
    *(uint64_t*)0x7fff001fecd0 = v9685;

    // 0x141f013a1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xca7fbc44898309ce;

    // 0x141f013a7: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x141f013e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb9771aad31af2614;

    // 0x141f013ee: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x141f0142d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01451: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01458: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01488: mov qword ptr [rbp - 0x500], rdx
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v10158;

    // 0x141f014a1: mov dword ptr [rbp - 0x384], esi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint32_t*)0x7fff001feaac = 0x0;

    // 0x141f014ae: mov qword ptr [rbp - 0x560], rcx
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v10218;

    // 0x141f014cc: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f014d9: mov dword ptr [rbp - 0x380], edi
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint8_t*)0x7fff001feab0 = 0x0;
    *(uint32_t*)0x7fff001feab0 = 0x0;

    // 0x141f014fd: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01503: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01512: mov dword ptr [rbp - 0x37c], eax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint32_t*)0x7fff001feab4 = 0x0;

    // 0x141f01556: mov dword ptr [rbp - 0x198], esi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x141f01566: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0157f: mov dword ptr [rbp - 0x3fc], esi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint32_t*)0x7fff001fea34 = 0x0;

    // 0x141f015a0: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f015a5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f015b5: mov dword ptr [rbp - 0x3f8], eax
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint8_t*)0x7fff001fea38 = 0x0;
    *(uint32_t*)0x7fff001fea38 = 0x0;

    // 0x141f015f6: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x141f0160c: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0161b: mov dword ptr [rbp - 0x3f4], esi
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint32_t*)0x7fff001fea3c = 0x0;

    // 0x141f0163d: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01643: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01652: mov dword ptr [rbp - 0x3f0], eax
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint8_t*)0x7fff001fea40 = 0x0;
    *(uint32_t*)0x7fff001fea40 = 0x0;

    // 0x141f0168f: mov qword ptr [rbp - 0x558], rdi
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v10966;

    // 0x141f016a8: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f016b5: mov qword ptr [rbp - 0x550], rdi
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v11037;

    // 0x141f016dd: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f016e3: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f016f2: mov qword ptr [rbp - 0x548], rax
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v11143;

    // 0x141f01737: mov qword ptr [rbp - 0x578], r13
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v11227;

    // 0x141f01748: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0175f: mov qword ptr [rbp - 0x570], rsi
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v11293;

    // 0x141f01786: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0178b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0179b: mov qword ptr [rbp - 0x568], rax
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v11392;

    // 0x141f017fd: mov qword ptr [rbp - 0x4b0], rdi
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v11515;

    // 0x141f01804: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0180a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0181f: mov qword ptr [rbp - 0x4a0], r8
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v11578;

    // 0x141f0184d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0185f: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01864: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0187a: mov qword ptr [rbp - 0x498], rax
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v11729;

    // 0x141f018c9: mov dword ptr [rbp - 0x378], edi
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x141f018e0: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f018ef: mov qword ptr [rbp - 0x4c8], rdx
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v11898;

    // 0x141f01918: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0191e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0192e: mov qword ptr [rbp - 0x4c0], rax
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v12006;

    // 0x141f019bc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x27451d49ca0bbadb;

    // 0x141f019c4: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141f019d7: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12090;

    // 0x141f01a04: mov qword ptr [rbp - 0x230], r14
    *(uint8_t*)0x7fff001fec07 = 0x84;
    *(uint8_t*)0x7fff001fec06 = 0x70;
    *(uint8_t*)0x7fff001fec05 = 0x83;
    *(uint8_t*)0x7fff001fec04 = 0x72;
    *(uint8_t*)0x7fff001fec03 = 0x97;
    *(uint8_t*)0x7fff001fec02 = 0x5b;
    *(uint8_t*)0x7fff001fec01 = 0x9c;
    *(uint64_t*)0x7fff001fec00 = v12150;

    // 0x141f01a17: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdd761e0e45d4cf96;

    // 0x141f01a20: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141f01a63: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc08adfd16cab51cd;

    // 0x141f01a6e: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141f01a97: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12427;

    // 0x141f01b5c: cmp bx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01b71: cmp si, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01b82: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint8_t*)0x7fff001fe7f8 = 0x0;
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint128_t*)0x7fff001fe7f0 = 0x0;

    // 0x141f01bb9: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint8_t*)0x78 = 0x1;
    *(uint32_t*)0x78 = 0x1;

    // 0x141f01bbc: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12462;

    // 0x141f01be6: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141f01c4a: mov qword ptr [rbp - 0x1a8], r13
    *(uint64_t*)0x7fff001fec88 = v12949;

    // 0x141f01c5f: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12966;

    // 0x141f01c6d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12986;

    // 0x141f01c82: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x141f01c98: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v13042;

    // 0x141f01cab: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13076;

    // 0x141f01cd5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13135;

    // 0x141f01d72: mov qword ptr [rbp - 0x2e0], rax
    *(uint64_t*)0x7fff001feb50 = v13315;

    // 0x141f01d86: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x4f;
    *(uint8_t*)0x7fff001feb9e = 0x1;
    *(uint8_t*)0x7fff001feb9d = 0xcf;
    *(uint8_t*)0x7fff001feb9c = 0xc7;
    *(uint64_t*)0x7fff001feb98 = v13335;

    // 0x141f01d93: mov qword ptr [rbp - 0x210], rbx
    *(uint64_t*)0x7fff001fec20 = v13356;

    // 0x141f01da1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13376;

    // 0x141f01db0: mov qword ptr [rbp - 0x268], r15
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13396;

    // 0x141f01dc6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7d08a14f4167618e;

    // 0x141f01dcf: mov qword ptr [rbp - 0x2d8], rcx
    *(uint64_t*)0x7fff001feb58 = v13438;

    // 0x141f01e1b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf2709885b619c3b1;

    // 0x141f01e24: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v13541;

    // 0x141f01e65: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6fdb1eb3cc98aacb;

    // 0x141f01e70: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v13628;

    // 0x141f01e7d: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v13648;

    // 0x141f01e89: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v13668;

    // 0x141f01e9e: mov dword ptr [rbp - 0x360], eax
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x141f01eae: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13720;

    // 0x141f01ec8: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v13761;

    // 0x141f01f07: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13836;

    // 0x141f01f2d: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141f01f30: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01f35: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01f48: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13958;

    // 0x141f01f7b: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01f82: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01f8d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f01fa4: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v14124;

    // 0x141f01fda: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v14188;

    // 0x141f0200e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02018: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141f0201c: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02031: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14326;

    // 0x141f0205f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02064: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02070: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02087: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14477;

    // 0x141f020e1: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x141f020f0: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141f020fa: mov dword ptr [rbp - 0x3a8], edi
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint8_t*)0x7fff001fea88 = 0x0;
    *(uint32_t*)0x7fff001fea88 = 0x0;

    // 0x141f02120: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0212f: mov qword ptr [rbp - 0x4f8], rdi
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v14704;

    // 0x141f02168: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0216d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0217d: mov qword ptr [rbp - 0x4f0], rax
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v14830;

    // 0x141f021d7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v14934;

    // 0x141f021ec: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v14971;

    // 0x141f021fd: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v14771;

    // 0x141f0220f: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02219: mov qword ptr [rbp - 0x518], rcx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v15038;

    // 0x141f02220: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02234: mov qword ptr [rbp - 0x510], rsi
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v15092;

    // 0x141f02256: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15135;

    // 0x141f02269: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02279: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02280: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02297: mov qword ptr [rbp - 0x508], rax
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v15281;

    // 0x141f02322: cmp r10, rax
    *(bytes<0>*)<sym> = 0x28300bb66b6f155d;

    // 0x141f0232b: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v15453;

    // 0x141f02377: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc946312c38c2dc9d;

    // 0x141f02380: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v15556;

    // 0x141f023c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x935ea373f8efc5f9;

    // 0x141f023cb: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v15643;

    // 0x141f023d8: mov qword ptr [rbp - 0x1f0], r9
    *(uint64_t*)0x7fff001fec40 = v15663;

    // 0x141f023e6: mov qword ptr [rbp - 0x470], r12
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v15683;

    // 0x141f023f7: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f023fc: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02412: mov qword ptr [rbp - 0x468], rdi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v15767;

    // 0x141f02427: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0243c: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02446: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0245e: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f0246f: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141f024a6: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v16026;

    // 0x141f024c2: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v16066;

    // 0x141f024d1: mov dword ptr [rbp - 0x39c], esi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint32_t*)0x7fff001fea94 = 0x0;

    // 0x141f024d7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f024de: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f024f2: mov dword ptr [rbp - 0x390], r9d
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint8_t*)0x7fff001feaa0 = 0x0;
    *(uint32_t*)0x7fff001feaa0 = 0x0;

    // 0x141f0251c: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v16210;

    // 0x141f0252a: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0253c: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02541: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02558: mov dword ptr [rbp - 0x38c], eax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint32_t*)0x7fff001feaa4 = 0x0;

    // 0x141f0259e: mov qword ptr [rbp - 0x4e8], r8
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v16421;

    // 0x141f025b7: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f025c5: mov dword ptr [rbp - 0x3a0], r8d
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint8_t*)0x7fff001fea90 = 0x0;
    *(uint32_t*)0x7fff001fea90 = 0x0;

    // 0x141f025ec: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f025f2: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02601: mov dword ptr [rbp - 0x394], eax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint32_t*)0x7fff001fea9c = 0x0;

    // 0x141f02637: mov qword ptr [rbp - 0x2a0], r14
    *(uint64_t*)0x7fff001feb90 = v14877;

    // 0x141f02655: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint64_t*)0x7fff001feb78 = v16721;

    // 0x141f02663: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v16741;

    // 0x141f0267b: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v16785;

    // 0x141f02685: mov dword ptr [rbp - 0x3b4], ebx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint32_t*)0x7fff001fea7c = 0x0;

    // 0x141f0268b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02690: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f026a2: mov dword ptr [rbp - 0x3b0], r9d
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint8_t*)0x7fff001fea80 = 0x0;
    *(uint32_t*)0x7fff001fea80 = 0x0;

    // 0x141f026cb: mov qword ptr [rbp - 0x2a8], r8
    *(uint64_t*)0x7fff001feb88 = v16917;

    // 0x141f026d2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f026e3: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f026eb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02708: mov dword ptr [rbp - 0x3ac], eax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint32_t*)0x7fff001fea84 = 0x0;

    // 0x141f02753: mov dword ptr [rbp - 0x364], r9d
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x141f0276b: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0277b: mov qword ptr [rbp - 0x488], r9
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v17206;

    // 0x141f027a6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f027ab: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f027bb: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v17314;

    // 0x141f027e5: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v17360;

    // 0x141f02814: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0281f: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141f02822: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02837: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17493;

    // 0x141f02869: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02870: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0287e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02897: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17659;

    // 0x141f028c3: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v17711;

    // 0x141f028e7: mov dword ptr [rbp - 0x18], r13d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141f028f5: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0290b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17818;

    // 0x141f0292f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02934: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02944: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17917;

    // 0x141f02994: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18014;

    // 0x141f029a4: mov dword ptr [rbp - 0x238], r9d
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x141f029bc: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f029ca: mov qword ptr [rbp - 0x490], r9
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v18108;

    // 0x141f029f5: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f029fb: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02a0a: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v18216;

    // 0x141f02a98: cmp r11, rax
    *(bytes<0>*)<sym> = 0x191c9e638520f988;

    // 0x141f02a9e: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v18388;

    // 0x141f02ae4: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf208f80a903e72ee;

    // 0x141f02aea: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v18480;

    // 0x141f02b2d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea7f5fd13dbfa91f;

    // 0x141f02b33: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v18570;

    // 0x141f02b5c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02b66: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02b96: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02ba8: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02bae: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02be9: mov qword ptr [rbp - 0x430], rcx
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v18876;

    // 0x141f02bfd: mov dword ptr [rbp - 0x3a4], edx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint32_t*)0x7fff001fea8c = 0x0;

    // 0x141f02c03: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02c09: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02c0f: mov qword ptr [rbp - 0x460], rdi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v18938;

    // 0x141f02c2e: mov dword ptr [rbp - 0x398], r10d
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint8_t*)0x7fff001fea98 = 0x0;
    *(uint32_t*)0x7fff001fea98 = 0x0;

    // 0x141f02c3d: mov dword ptr [rbp - 0x358], r10d
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x141f02c62: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02c69: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02c74: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02ca0: mov dword ptr [rbp - 0x2b8], esi
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x141f02ca9: mov dword ptr [rbp - 0x354], esi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x141f02cc3: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v19200;

    // 0x141f02cdf: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19245;

    // 0x141f02cee: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02d0e: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x141f02d25: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02d2b: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02d47: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141f02d83: mov dword ptr [rbp - 0x370], r8d
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x141f02d9c: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02db4: mov dword ptr [rbp - 0x36c], r8d
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x141f02dd3: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02dda: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02df1: mov dword ptr [rbp - 0x368], eax
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x141f02e3c: mov dword ptr [rbp - 0x374], r9d
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x141f02e5d: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02e7b: mov qword ptr [rbp - 0x4b8], r9
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v19853;

    // 0x141f02e9e: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02ea4: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02ec6: mov qword ptr [rbp - 0x4a8], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v19968;

    // 0x141f02ee3: mov qword ptr [rbp - 0x428], rdi
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v20005;

    // 0x141f02f10: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02f26: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02f47: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20145;

    // 0x141f02f5d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02f6d: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02f73: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f02f97: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20285;

    // 0x141f02fe6: mov dword ptr [rbp - 0x35c], r8d
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x141f03000: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0301d: mov qword ptr [rbp - 0x458], r8
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v20460;

    // 0x141f0303b: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f03041: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f03063: mov qword ptr [rbp - 0x450], rax
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v20568;

    // 0x141f030c4: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v20696;

    // 0x141f030cb: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f030d2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f030f5: mov qword ptr [rbp - 0x4d0], r9
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v20768;

    // 0x141f03110: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f03116: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f03121: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f03139: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v20906;

    // 0x141f031c4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb5c7858972d2dc52;

    // 0x141f03209: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10308962aa046f3b;

    // 0x141f0324b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf22aed505959901;

    // 0x141f034db: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f034e2: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v21997;

    // 0x141f034ee: mov dword ptr [rbp - 0x298], edx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x1;

    // 0x141f03501: mov qword ptr [rbp - 0x1f8], r11
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v21911;

    // 0x141f0351c: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141f03532: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x23;
    *(uint8_t*)0x7fff001fec46 = 0x8e;
    *(uint8_t*)0x7fff001fec45 = 0x11;
    *(uint8_t*)0x7fff001fec44 = 0x4a;
    *(uint8_t*)0x7fff001fec43 = 0x82;
    *(uint8_t*)0x7fff001fec42 = 0xb1;
    *(uint8_t*)0x7fff001fec41 = 0xde;
    *(uint64_t*)0x7fff001fec40 = v21971;

    // 0x141f03547: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0354d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v22133;

    // 0x141f0355a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22146;

    // 0x141f035a5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f035ab: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v22249;

    // 0x141f035ba: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x1;

    // 0x141f0361e: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t321;
    *(uint8_t*)0x7fff001fec8e = t322;
    *(uint8_t*)0x7fff001fec8d = t323;
    *(uint8_t*)0x7fff001fec8c = t324;
    *(uint8_t*)0x7fff001fec8b = t325;
    *(uint8_t*)0x7fff001fec8a = t326;
    *(uint8_t*)0x7fff001fec89 = t327;
    *(uint64_t*)0x7fff001fec88 = v22356;

    // 0x141f0363c: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint64_t*)0x450 = v22333;

    // 0x141f0364d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t328;
    *(uint8_t*)0x7fff001fee0e = t329;
    *(uint8_t*)0x7fff001fee0d = t330;
    *(uint8_t*)0x7fff001fee0c = t331;
    *(uint8_t*)0x7fff001fee0b = t332;
    *(uint8_t*)0x7fff001fee0a = t333;
    *(uint8_t*)0x7fff001fee09 = t334;
    *(uint64_t*)0x7fff001fee08 = v21798;

    // 0x141f03668: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v22309;

    // 0x141f036cf: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22497;

    // 0x141f036da: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f036fb: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f03700: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0372b: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x45f = 0x0;
    *(uint8_t*)0x45e = 0x0;
    *(uint8_t*)0x45d = 0x0;
    *(uint8_t*)0x45c = 0x0;
    *(uint8_t*)0x45b = 0x0;
    *(uint8_t*)0x45a = 0x0;
    *(uint8_t*)0x459 = 0x0;
    *(uint64_t*)0x458 = v22747;

    // 0x141f03770: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v22824;

    // 0x141f037af: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v22824;

    // 0x141f03804: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22275;

    // 0x141f03821: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t335;
    *(uint8_t*)0x7fff001fecde = t336;
    *(uint8_t*)0x7fff001fecdd = t337;
    *(uint8_t*)0x7fff001fecdc = t338;
    *(uint8_t*)0x7fff001fecdb = t339;
    *(uint8_t*)0x7fff001fecda = t340;
    *(uint8_t*)0x7fff001fecd9 = t341;
    *(uint64_t*)0x7fff001fecd8 = v23018;

    // 0x141f03835: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t342;
    *(uint8_t*)0x7fff001fec4e = t343;
    *(uint8_t*)0x7fff001fec4d = t344;
    *(uint8_t*)0x7fff001fec4c = t345;
    *(uint8_t*)0x7fff001fec4b = t346;
    *(uint8_t*)0x7fff001fec4a = t347;
    *(uint8_t*)0x7fff001fec49 = t348;
    *(uint64_t*)0x7fff001fec48 = v23051;

    // 0x141f03843: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x7f;
    *(uint8_t*)0x7fff001feb54 = 0xff;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x1f;
    *(uint8_t*)0x7fff001feb51 = 0xf0;
    *(uint64_t*)0x7fff001feb50 = v23074;

    // 0x141f03851: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v23101;

    // 0x141f0385c: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v23116;

    // 0x141f03867: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23131;

    // 0x141f038c3: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x15;
    *(uint8_t*)0x7fff001feb59 = 0xfd;
    *(uint64_t*)0x7fff001feb58 = v23215;

    // 0x141f03a03: mov qword ptr [rbp - 0x310], rbx
    *(uint8_t*)0x7fff001feb27 = 0xc5;
    *(uint8_t*)0x7fff001feb26 = 0x1d;
    *(uint8_t*)0x7fff001feb25 = 0x30;
    *(uint8_t*)0x7fff001feb24 = 0x25;
    *(uint8_t*)0x7fff001feb23 = 0x9a;
    *(uint8_t*)0x7fff001feb22 = 0x4e;
    *(uint8_t*)0x7fff001feb21 = 0xc0;
    *(uint64_t*)0x7fff001feb20 = v23573;

    // 0x141f03a2f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x97;
    *(uint8_t*)0x7fff001fed96 = 0x49;
    *(uint8_t*)0x7fff001fed95 = 0xf9;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint8_t*)0x7fff001fed93 = 0xe2;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v23618;
```
