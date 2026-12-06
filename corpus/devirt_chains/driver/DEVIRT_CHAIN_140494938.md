# Devirtualized pseudocode — chain driver_140494938

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494938` |
| seed | `0xda66df90e27db21a` |
| insns_emulated | `4000` |
| expected_insns | `1516` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25536` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1407 |
| raw mem_writes | 6358 |
| stmts after lifting | 7765 |
| constant-only writes before fold | 6725 |
| constant-only writes after fold  | 6725 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 5956 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x178
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25538
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2792)
    t2 = (v2830 * v2828)
    t3 = (v2832 + v2836)
    t4 = (v2962 - v2836)
    t5 = (v2964 + v2955)
    t6 = (v2985 + v2983)
    t7 = (v3008 - v2805)
    t8 = (v3010 - v2955)
    t9 = (v3067 - v2805)
   t10 = (v3069 + v2059)
   t11 = (v3109 + v3029)
   t12 = -(v3077)
   t13 = (v3720 + v2987)
   t14 = (v3059 + v3901)
   t15 = (v3917 + v3915)
   t16 = (v3919 + v3921)
   t17 = (v3923 + v3911)
   t18 = (v3950 - v3943)
   t19 = (v3960 + v3952)
   t20 = (v3943 + v3917)
   t21 = (v3980 + v3970)
   t22 = (v3982 + v3990)
   t23 = (v4286 - v4277)
   t24 = (v4296 + v4288)
   t25 = (v4277 + v3978)
   t26 = (v4314 + v4306)
   t27 = (v4316 + v4324)
   t28 = (v4358 - v4351)
   t29 = (v4368 + v4360)
   t30 = (v4351 + v3978)
   t31 = (v4386 + v4378)
   t32 = (v4388 + v4396)
   t33 = (v4512 - v4514)
   t34 = (v4494 + v4516)
   t35 = (v4535 - v4455)
   t36 = (v4551 + v4543)
   t37 = (v5200 - v5184)
   t38 = (v5212 + v5202)
   t39 = (v5202 + v5287)
   t40 = (v5343 + v5335)
   t41 = (v5254 + v2805)
   t42 = (v5369 + v5361)
   t43 = (v5406 + v4516)
   t44 = (v5413 - v5423)
   t45 = (v5438 + v5430)
   t46 = (v7918 - v7911)
   t47 = (v7928 + v7930)
   t48 = (v7932 + v7920)
   t49 = (v8051 + v7920)
   t50 = (v8092 + v8084)
   t51 = (v8102 * v7930)
   t52 = (v8104 + v7920)
   t53 = (v8146 + v8154)
   t54 = (v7911 + v8164)
   t55 = (v8198 + v8190)
   t56 = (v8323 + v8164)
   t57 = (v8295 + v8325)
   t58 = (v8373 + v8365)
   t59 = (v8706 + v3158)
   t60 = (v8708 + v8702)
   t61 = (v8759 - v8757)
   t62 = (v8797 * v8757)
   t63 = -(v8757)
   t64 = (v8843 + v8325)
   t65 = (v8845 + v8835)
   t66 = (v8914 + v2805)
   t67 = (v8924 + v8916)
   t68 = (v8926 + v8944)
   t69 = (v9138 + v9136)
   t70 = (v9136 - v9128)
   t71 = (v9096 + v9148)
   t72 = (v9305 + v3223)
   t73 = (v9307 + v9301)
   t74 = (v9329 + v9323)
   t75 = (v9378 * v2792)
   t76 = (v9485 + v9487)
   t77 = (v9489 + v9481)
   t78 = (v9418 + v9516)
   t79 = (v10194 * v3262)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2050)
   t88 = extract<55:48>(v2050)
   t89 = extract<47:40>(v2050)
   t90 = extract<39:32>(v2050)
   t91 = extract<31:24>(v2050)
   t92 = extract<23:16>(v2050)
   t93 = extract<15:8>(v2050)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2403)
  t144 = extract<55:48>(v2403)
  t145 = extract<47:40>(v2403)
  t146 = extract<39:32>(v2403)
  t147 = extract<31:24>(v2403)
  t148 = extract<23:16>(v2403)
  t149 = extract<15:8>(v2403)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2049)
  t158 = extract<55:48>(v2049)
  t159 = extract<47:40>(v2049)
  t160 = extract<39:32>(v2049)
  t161 = extract<31:24>(v2049)
  t162 = extract<23:16>(v2049)
  t163 = extract<15:8>(v2049)
  t164 = extract<63:56>(v2792)
  t165 = extract<55:48>(v2792)
  t166 = extract<47:40>(v2792)
  t167 = extract<39:32>(v2792)
  t168 = extract<31:24>(v2792)
  t169 = extract<23:16>(v2792)
  t170 = extract<15:8>(v2792)
  t171 = extract<63:56>(v2811)
  t172 = extract<55:48>(v2811)
  t173 = extract<47:40>(v2811)
  t174 = extract<39:32>(v2811)
  t175 = extract<31:24>(v2811)
  t176 = extract<23:16>(v2811)
  t177 = extract<15:8>(v2811)
  t178 = extract<63:56>(v2964)
  t179 = extract<55:48>(v2964)
  t180 = extract<47:40>(v2964)
  t181 = extract<39:32>(v2964)
  t182 = extract<31:24>(v2964)
  t183 = extract<23:16>(v2964)
  t184 = extract<15:8>(v2964)
  t185 = extract<63:56>(v2987)
  t186 = extract<55:48>(v2987)
  t187 = extract<47:40>(v2987)
  t188 = extract<39:32>(v2987)
  t189 = extract<31:24>(v2987)
  t190 = extract<23:16>(v2987)
  t191 = extract<15:8>(v2987)
  t192 = extract<63:56>(v3010)
  t193 = extract<55:48>(v3010)
  t194 = extract<47:40>(v3010)
  t195 = extract<39:32>(v3010)
  t196 = extract<31:24>(v3010)
  t197 = extract<23:16>(v3010)
  t198 = extract<15:8>(v3010)
  t199 = extract<63:56>(v2805)
  t200 = extract<55:48>(v2805)
  t201 = extract<47:40>(v2805)
  t202 = extract<39:32>(v2805)
  t203 = extract<31:24>(v2805)
  t204 = extract<23:16>(v2805)
  t205 = extract<15:8>(v2805)
  t206 = extract<63:56>(v3090)
  t207 = extract<55:48>(v3090)
  t208 = extract<47:40>(v3090)
  t209 = extract<39:32>(v3090)
  t210 = extract<31:24>(v3090)
  t211 = extract<23:16>(v3090)
  t212 = extract<15:8>(v3090)
  t213 = extract<63:56>(v3132)
  t214 = extract<55:48>(v3132)
  t215 = extract<47:40>(v3132)
  t216 = extract<39:32>(v3132)
  t217 = extract<31:24>(v3132)
  t218 = extract<23:16>(v3132)
  t219 = extract<15:8>(v3132)
  t220 = extract<63:56>(v3158)
  t221 = extract<55:48>(v3158)
  t222 = extract<47:40>(v3158)
  t223 = extract<39:32>(v3158)
  t224 = extract<31:24>(v3158)
  t225 = extract<23:16>(v3158)
  t226 = extract<15:8>(v3158)
  t227 = extract<63:56>(v3171)
  t228 = extract<55:48>(v3171)
  t229 = extract<47:40>(v3171)
  t230 = extract<39:32>(v3171)
  t231 = extract<31:24>(v3171)
  t232 = extract<23:16>(v3171)
  t233 = extract<15:8>(v3171)
  t234 = extract<63:56>(v3223)
  t235 = extract<55:48>(v3223)
  t236 = extract<47:40>(v3223)
  t237 = extract<39:32>(v3223)
  t238 = extract<31:24>(v3223)
  t239 = extract<23:16>(v3223)
  t240 = extract<15:8>(v3223)
  t241 = extract<63:56>(v3249)
  t242 = extract<55:48>(v3249)
  t243 = extract<47:40>(v3249)
  t244 = extract<39:32>(v3249)
  t245 = extract<31:24>(v3249)
  t246 = extract<23:16>(v3249)
  t247 = extract<15:8>(v3249)
  t248 = extract<63:56>(v3262)
  t249 = extract<55:48>(v3262)
  t250 = extract<47:40>(v3262)
  t251 = extract<39:32>(v3262)
  t252 = extract<31:24>(v3262)
  t253 = extract<23:16>(v3262)
  t254 = extract<15:8>(v3262)
  t255 = extract<63:56>(v3443)
  t256 = extract<55:48>(v3443)
  t257 = extract<47:40>(v3443)
  t258 = extract<39:32>(v3443)
  t259 = extract<31:24>(v3443)
  t260 = extract<23:16>(v3443)
  t261 = extract<15:8>(v3443)
  t262 = extract<63:56>(v3462)
  t263 = extract<55:48>(v3462)
  t264 = extract<47:40>(v3462)
  t265 = extract<39:32>(v3462)
  t266 = extract<31:24>(v3462)
  t267 = extract<23:16>(v3462)
  t268 = extract<15:8>(v3462)
  t269 = extract<63:56>(v3481)
  t270 = extract<55:48>(v3481)
  t271 = extract<47:40>(v3481)
  t272 = extract<39:32>(v3481)
  t273 = extract<31:24>(v3481)
  t274 = extract<23:16>(v3481)
  t275 = extract<15:8>(v3481)
  t276 = extract<63:56>(v4516)
  t277 = extract<55:48>(v4516)
  t278 = extract<47:40>(v4516)
  t279 = extract<39:32>(v4516)
  t280 = extract<31:24>(v4516)
  t281 = extract<23:16>(v4516)
  t282 = extract<15:8>(v4516)
  t283 = extract<63:56>(v5385)
  t284 = extract<55:48>(v5385)
  t285 = extract<47:40>(v5385)
  t286 = extract<39:32>(v5385)
  t287 = extract<31:24>(v5385)
  t288 = extract<23:16>(v5385)
  t289 = extract<15:8>(v5385)
  t290 = extract<63:56>(v6826)
  t291 = extract<55:48>(v6826)
  t292 = extract<47:40>(v6826)
  t293 = extract<39:32>(v6826)
  t294 = extract<31:24>(v6826)
  t295 = extract<23:16>(v6826)
  t296 = extract<15:8>(v6826)
  t297 = extract<63:56>(v8214)
  t298 = extract<55:48>(v8214)
  t299 = extract<47:40>(v8214)
  t300 = extract<39:32>(v8214)
  t301 = extract<31:24>(v8214)
  t302 = extract<23:16>(v8214)
  t303 = extract<15:8>(v8214)
  t304 = extract<63:56>(v8738)
  t305 = extract<55:48>(v8738)
  t306 = extract<47:40>(v8738)
  t307 = extract<39:32>(v8738)
  t308 = extract<31:24>(v8738)
  t309 = extract<23:16>(v8738)
  t310 = extract<15:8>(v8738)
  t311 = extract<63:56>(v9337)
  t312 = extract<55:48>(v9337)
  t313 = extract<47:40>(v9337)
  t314 = extract<39:32>(v9337)
  t315 = extract<31:24>(v9337)
  t316 = extract<23:16>(v9337)
  t317 = extract<15:8>(v9337)
  t318 = extract<63:56>(v9497)
  t319 = extract<55:48>(v9497)
  t320 = extract<47:40>(v9497)
  t321 = extract<39:32>(v9497)
  t322 = extract<31:24>(v9497)
  t323 = extract<23:16>(v9497)
  t324 = extract<15:8>(v9497)
  t325 = extract<63:56>(v9518)
  t326 = extract<55:48>(v9518)
  t327 = extract<47:40>(v9518)
  t328 = extract<39:32>(v9518)
  t329 = extract<31:24>(v9518)
  t330 = extract<23:16>(v9518)
  t331 = extract<15:8>(v9518)
  t332 = extract<63:56>(v9537)
  t333 = extract<55:48>(v9537)
  t334 = extract<47:40>(v9537)
  t335 = extract<39:32>(v9537)
  t336 = extract<31:24>(v9537)
  t337 = extract<23:16>(v9537)
  t338 = extract<15:8>(v9537)
  t339 = extract<63:56>(v9966)
  t340 = extract<55:48>(v9966)
  t341 = extract<47:40>(v9966)
  t342 = extract<39:32>(v9966)
  t343 = extract<31:24>(v9966)
  t344 = extract<23:16>(v9966)
  t345 = extract<15:8>(v9966)
  t346 = extract<63:56>(v10005)
  t347 = extract<55:48>(v10005)
  t348 = extract<47:40>(v10005)
  t349 = extract<39:32>(v10005)
  t350 = extract<31:24>(v10005)
  t351 = extract<23:16>(v10005)
  t352 = extract<15:8>(v10005)
  t353 = extract<63:56>(v8906)
  t354 = extract<55:48>(v8906)
  t355 = extract<47:40>(v8906)
  t356 = extract<39:32>(v8906)
  t357 = extract<31:24>(v8906)
  t358 = extract<23:16>(v8906)
  t359 = extract<15:8>(v8906)
  t360 = extract<63:56>(v10051)
  t361 = extract<55:48>(v10051)
  t362 = extract<47:40>(v10051)
  t363 = extract<39:32>(v10051)
  t364 = extract<31:24>(v10051)
  t365 = extract<23:16>(v10051)
  t366 = extract<15:8>(v10051)
  t367 = extract<63:56>(v10064)
  t368 = extract<55:48>(v10064)
  t369 = extract<47:40>(v10064)
  t370 = extract<39:32>(v10064)
  t371 = extract<31:24>(v10064)
  t372 = extract<23:16>(v10064)
  t373 = extract<15:8>(v10064)
  t374 = extract<63:56>(v10088)
  t375 = extract<55:48>(v10088)
  t376 = extract<47:40>(v10088)
  t377 = extract<39:32>(v10088)
  t378 = extract<31:24>(v10088)
  t379 = extract<23:16>(v10088)
  t380 = extract<15:8>(v10088)
  t381 = extract<63:56>(v10101)
  t382 = extract<55:48>(v10101)
  t383 = extract<47:40>(v10101)
  t384 = extract<39:32>(v10101)
  t385 = extract<31:24>(v10101)
  t386 = extract<23:16>(v10101)
  t387 = extract<15:8>(v10101)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14206e81b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418b7a8b: mov rbp, rsp
    rbp = v2770;

    // 0x1418b7a95: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1418b7aa4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1418b7aac: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1418b7abe: imul rax, rcx
    rax = t1;

    // 0x1418b7ac2: mov r9, rax
    r9 = v2811;

    // 0x1418b7ad6: mov rax, rcx
    rax = v2792;

    // 0x1418b7ad9: imul rax, rdx
    rax = t2;

    // 0x1418b7ae4: add rax, r8
    rax = t3;

    // 0x1418b7b0a: mov rsi, rdx
    rsi = v2877;

    // 0x1418b7b39: mov rbx, rsi
    rbx = v2879;

    // 0x1418b7b43: imul rcx, rax
    rcx = v2838;

    // 0x1418b7b54: mov rax, rdi
    rax = v2805;

    // 0x1418b7b57: sub rax, r8
    rax = t4;

    // 0x1418b7b5e: lea rsi, [rax + rdx]
    rsi = t5;

    // 0x1418b7b6c: add rax, rsi
    rax = t6;

    // 0x1418b7b6f: mov r14, rax
    r14 = v2987;

    // 0x1418b7b7d: sub rsi, rdi
    rsi = t7;

    // 0x1418b7b84: sub rsi, rdx
    rsi = t8;

    // 0x1418b7ba5: mov r10, r11
    r10 = v3059;

    // 0x1418b7ba8: sub r10, rdi
    r10 = t9;

    // 0x1418b7bab: mov rax, rdi
    rax = v2805;

    // 0x1418b7bb2: add r10, qword ptr [r12 + 0x158]
    r10 = t10;

    // 0x1418b7bcb: add rdi, rsi
    rdi = t11;

    // 0x1418b7bce: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1418b7bd9: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1418b7bee: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1418b7bfa: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1418b7c09: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1418b7c15: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1418b7c24: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1418b7c33: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1418b7c51: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1418b7c60: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1418b7c6f: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x1418b7c74: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x1418b7c85: mov rcx, r14
    rcx = v2995;

    // 0x1418b7c9a: mov r9, r8
    r9 = v3298;

    // 0x1418b7c9d: xor r9, rsi
    r9 = v3300;

    // 0x1418b7ca4: mov rcx, r9
    rcx = v3311;

    // 0x1418b7cab: mov rdx, r9
    rdx = v3311;

    // 0x1418b7cc2: mov rbx, r8
    rbx = v3298;

    // 0x1418b7cc5: xor rbx, r9
    rbx = v3347;

    // 0x1418b7ccc: mov rcx, rbx
    rcx = v3358;

    // 0x1418b7cd3: mov r14, rbx
    r14 = v3358;

    // 0x1418b7d0d: add r15, rcx
    r15 = v3275;

    // 0x1418b7d17: add r10, rcx
    r10 = v3277;

    // 0x1418b7d21: neg rax
    rax = t12;

    // 0x1418b7d4f: mov rbx, r8
    rbx = v3298;

    // 0x1418b7d52: xor rbx, r9
    rbx = v3526;

    // 0x1418b7d59: mov rcx, rbx
    rcx = v3548;

    // 0x1418b7d60: mov r14, rbx
    r14 = v3548;

    // 0x1418b7d9f: xor r8, rsi
    r8 = v3634;

    // 0x1418b7da6: mov rcx, r8
    rcx = v3643;

    // 0x1418b7dad: mov rbx, r8
    rbx = v3643;

    // 0x1418b7de2: imul rdi, r10
    rdi = v3111;

    // 0x1418b7de6: add rdi, qword ptr [rbp - 0x30]
    rdi = t13;

    // 0x1418b7e0d: mov rcx, r14
    rcx = v3738;

    // 0x1418b7e26: or rax, rsi
    rax = v3753;

    // 0x1418b7e2c: mov rdi, r14
    rdi = v3738;

    // 0x1418b7e50: or rax, rsi
    rax = v3857;

    // 0x1418b7e60: imul rbx, r10
    rbx = v3873;

    // 0x1418b7e67: mov r15, qword ptr [rbp - 0x20]
    r15 = v3010;

    // 0x1418b7e6b: add r11, r15
    r11 = t14;

    // 0x1418b7e6e: imul r11, r10
    r11 = v3903;

    // 0x1418b7e72: mov rax, qword ptr [rbp - 0x80]
    rax = v3039;

    // 0x1418b7e76: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2964;

    // 0x1418b7e7a: lea rdx, [rsi + rax]
    rdx = t15;

    // 0x1418b7e88: add rdx, rax
    rdx = t16;

    // 0x1418b7e8b: add rdx, r11
    rdx = t17;

    // 0x1418b7e8e: mov r9, rdx
    r9 = v3931;

    // 0x1418b7e9e: mov rdx, r15
    rdx = v3901;

    // 0x1418b7ea1: sub rdx, rax
    rdx = t18;

    // 0x1418b7eae: add r15, rdx
    r15 = t19;

    // 0x1418b7eb1: add rax, rsi
    rax = t20;

    // 0x1418b7eb4: mov r11, rsi
    r11 = v3917;

    // 0x1418b7ec1: add rdx, rax
    rdx = t21;

    // 0x1418b7ec4: imul r15, r10
    r15 = v3962;

    // 0x1418b7ec8: add rdx, r15
    rdx = t22;

    // 0x1418b7ecb: mov r8, rdx
    r8 = v3994;

    // 0x1418b7ed7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2879;

    // 0x1418b7ef5: mov r8, rsi
    r8 = v4008;

    // 0x1418b7f0d: mov rax, rcx
    rax = v4072;

    // 0x1418b7f14: or rdx, rax
    rdx = v4048;

    // 0x1418b7f7a: mov rax, r12
    rax = v4239;

    // 0x1418b7f8a: imul rax, r10
    rax = v4243;

    // 0x1418b7f91: mov rsi, rax
    rsi = v4265;

    // 0x1418b7fa1: mov r9, qword ptr [rbp - 0x20]
    r9 = v3010;

    // 0x1418b7fa5: mov rcx, r9
    rcx = v4284;

    // 0x1418b7fa8: sub rcx, rax
    rcx = t23;

    // 0x1418b7fb5: add rdx, rcx
    rdx = t24;

    // 0x1418b7fb8: add rax, r11
    rax = t25;

    // 0x1418b7fc5: add rcx, rax
    rcx = t26;

    // 0x1418b7fc8: imul rdx, r10
    rdx = v4298;

    // 0x1418b7fd3: add rcx, rdx
    rcx = t27;

    // 0x1418b7fd6: mov rdi, rcx
    rdi = v4339;

    // 0x1418b7fe6: mov rdx, r9
    rdx = v4284;

    // 0x1418b7fe9: sub rdx, rax
    rdx = t28;

    // 0x1418b7ff6: add rcx, rdx
    rcx = t29;

    // 0x1418b7ff9: add rax, r11
    rax = t30;

    // 0x1418b8006: add rdx, rax
    rdx = t31;

    // 0x1418b8009: imul rcx, r10
    rcx = v4370;

    // 0x1418b800d: add rdx, rcx
    rdx = t32;

    // 0x1418b8063: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x1418b8067: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3184;

    // 0x1418b806b: sub rdx, rcx
    rdx = t33;

    // 0x1418b8075: add rax, rdx
    rax = t34;

    // 0x1418b8078: sub rax, r9
    rax = t35;

    // 0x1418b8085: add r11, rax
    r11 = t36;

    // 0x1418b8098: mov r8, r12
    r8 = v4570;

    // 0x1418b809e: mov r10, rax
    r10 = v4563;

    // 0x1418b80b2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3279;

    // 0x1418b80b6: mov rdx, rsi
    rdx = v4603;

    // 0x1418b80b9: xor rdx, r15
    rdx = v4601;

    // 0x1418b80c0: mov rcx, rdx
    rcx = v4614;

    // 0x1418b80c7: mov rax, rdx
    rax = v4614;

    // 0x1418b80ef: mov r15, rsi
    r15 = v4603;

    // 0x1418b80f2: mov r13, rsi
    r13 = v4603;

    // 0x1418b80f5: xor r15, rdx
    r15 = v4664;

    // 0x1418b80fc: mov rcx, r15
    rcx = v4677;

    // 0x1418b8103: mov rsi, r15
    rsi = v4677;

    // 0x1418b811b: mov r8, rsi
    r8 = v4713;

    // 0x1418b8140: mov rax, r13
    rax = v4668;

    // 0x1418b8143: xor rax, rsi
    rax = v4753;

    // 0x1418b814a: mov rcx, rax
    rcx = v4764;

    // 0x1418b8151: mov rdx, rax
    rdx = v4764;

    // 0x1418b8198: mov rdx, r13
    rdx = v4668;

    // 0x1418b819b: xor rdx, rax
    rdx = v4856;

    // 0x1418b81a2: mov rcx, rdx
    rcx = v4867;

    // 0x1418b81a9: mov rsi, rdx
    rsi = v4867;

    // 0x1418b81de: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4014;

    // 0x1418b81f8: add r11, r9
    r11 = v4455;

    // 0x1418b81fb: mov rax, r10
    rax = v4588;

    // 0x1418b8214: imul r14, r8
    r14 = v4645;

    // 0x1418b8225: mov r13, qword ptr [rbp - 0x128]
    r13 = v2807;

    // 0x1418b8236: mov rdx, r12
    rdx = v4570;

    // 0x1418b8249: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3713;

    // 0x1418b8250: imul rsi, rbx
    rsi = v5045;

    // 0x1418b8254: mov rdx, rdi
    rdx = v5015;

    // 0x1418b825d: mov r15, qword ptr [rbp - 0x40]
    r15 = v2898;

    // 0x1418b8265: sub rdx, rcx
    rdx = v5069;

    // 0x1418b8279: add r11, rcx
    r11 = v5101;

    // 0x1418b827c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2879;

    // 0x1418b8284: add r11, rsi
    r11 = v5109;

    // 0x1418b82af: mov r10, rdx
    r10 = v5161;

    // 0x1418b82d3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3481;

    // 0x1418b82d7: sub rsi, r14
    rsi = t37;

    // 0x1418b82e7: add rdx, rsi
    rdx = t38;

    // 0x1418b82ea: mov rax, qword ptr [rbp - 0x90]
    rax = v4479;

    // 0x1418b8309: add r14, rdx
    r14 = v5184;

    // 0x1418b832f: add rsi, r10
    rsi = t39;

    // 0x1418b8332: sub rsi, rdx
    rsi = v5315;

    // 0x1418b8339: sub rsi, rcx
    rsi = v5323;

    // 0x1418b8346: add rdx, rsi
    rdx = t40;

    // 0x1418b8349: add r14, qword ptr [rbp - 0x28]
    r14 = t41;

    // 0x1418b834d: add r14, rcx
    r14 = v5353;

    // 0x1418b835a: add rcx, r14
    rcx = t42;

    // 0x1418b835d: mov r14, rdi
    r14 = v5117;

    // 0x1418b8364: add rcx, rdx
    rcx = v5371;

    // 0x1418b837b: add rcx, qword ptr [rbp - 0xe8]
    rcx = t43;

    // 0x1418b838f: sub rcx, rdx
    rcx = t44;

    // 0x1418b839c: add r10, rcx
    r10 = t45;

    // 0x1418b83ac: mov rsi, r12
    rsi = v4570;

    // 0x1418b83bf: imul r9, r8
    r9 = v5469;

    // 0x1418b83c7: mov rdi, rax
    rdi = v5228;

    // 0x1418b83ca: add r10, rdx
    r10 = v5423;

    // 0x1418b83fd: imul rdx, rbx
    rdx = v5540;

    // 0x1418b840b: sub rcx, rax
    rcx = v5560;

    // 0x1418b841f: add r10, rax
    r10 = v5590;

    // 0x1418b8426: mov r12, r14
    r12 = v5379;

    // 0x1418b8429: mov r8, qword ptr [rbp - 0x130]
    r8 = v3210;

    // 0x1418b8430: mov rsi, r8
    rsi = v5612;

    // 0x1418b8441: mov rax, rsi
    rax = v5616;

    // 0x1418b8447: mov rcx, rax
    rcx = v5627;

    // 0x1418b844a: add r10, r9
    r10 = v5598;

    // 0x1418b8463: mov rdx, r8
    rdx = v5612;

    // 0x1418b8473: mov r14, r8
    r14 = v5612;

    // 0x1418b8486: add rax, rcx
    rax = v5632;

    // 0x1418b848b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4029;

    // 0x1418b84b2: add rsi, rsi
    rsi = v5739;

    // 0x1418b84bf: lea rcx, [rax + r10]
    rcx = v5754;

    // 0x1418b84c3: mov rbx, rcx
    rbx = v5756;

    // 0x1418b84c6: sub rcx, rsi
    rcx = v5756;

    // 0x1418b84cc: mov rsi, rax
    rsi = v5710;

    // 0x1418b851d: mov r9, rdi
    r9 = v5485;

    // 0x1418b8531: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3197;

    // 0x1418b853b: mov rdi, rsi
    rdi = v5868;

    // 0x1418b8548: sub rcx, rax
    rcx = v5942;

    // 0x1418b8568: sub rcx, rax
    rcx = v5977;

    // 0x1418b856b: add rax, rdi
    rax = v5929;

    // 0x1418b8572: add rax, rsi
    rax = v5993;

    // 0x1418b8575: sub rcx, rsi
    rcx = v5985;

    // 0x1418b8589: add rdx, rax
    rdx = v6005;

    // 0x1418b859d: mov rdx, r14
    rdx = v5693;

    // 0x1418b85a0: xor rdx, rax
    rdx = v6054;

    // 0x1418b85a7: mov rcx, rdx
    rcx = v6065;

    // 0x1418b85ae: mov rsi, rdx
    rsi = v6065;

    // 0x1418b85c5: mov r10, r14
    r10 = v5693;

    // 0x1418b85c8: mov r12, r14
    r12 = v5693;

    // 0x1418b85cb: xor r10, rdi
    r10 = v6101;

    // 0x1418b85d2: mov rcx, r10
    rcx = v6114;

    // 0x1418b85d9: mov rdx, r10
    rdx = v6114;

    // 0x1418b85fb: mov r10, r14
    r10 = v5693;

    // 0x1418b85fe: xor r10, rdi
    r10 = v6165;

    // 0x1418b8605: mov rcx, r10
    rcx = v6176;

    // 0x1418b860c: mov rbx, r10
    rbx = v6176;

    // 0x1418b8644: mov r10, r14
    r10 = v5693;

    // 0x1418b8647: xor r10, rsi
    r10 = v6242;

    // 0x1418b864e: mov rcx, r10
    rcx = v6253;

    // 0x1418b8655: mov rbx, r10
    rbx = v6253;

    // 0x1418b867b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4408;

    // 0x1418b8691: mov rbx, r14
    rbx = v5693;

    // 0x1418b8694: xor rbx, r10
    rbx = v6329;

    // 0x1418b869b: mov rcx, rbx
    rcx = v6340;

    // 0x1418b86a2: mov r14, rbx
    r14 = v6340;

    // 0x1418b86ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4423;

    // 0x1418b86b4: mov r11, r8
    r11 = v5728;

    // 0x1418b86d3: mov r8, rdx
    r8 = v6419;

    // 0x1418b86e0: mov r10, r12
    r10 = v6105;

    // 0x1418b86e3: xor r10, rdi
    r10 = v6423;

    // 0x1418b86ea: mov rcx, r10
    rcx = v6434;

    // 0x1418b86f1: mov rdx, r10
    rdx = v6434;

    // 0x1418b8713: mov rdi, r12
    rdi = v6105;

    // 0x1418b8716: xor rdi, rsi
    rdi = v6492;

    // 0x1418b871d: mov rcx, rdi
    rcx = v6503;

    // 0x1418b8724: mov r10, rdi
    r10 = v6503;

    // 0x1418b874f: mov rbx, r12
    rbx = v6105;

    // 0x1418b8752: xor rbx, r10
    rbx = v6559;

    // 0x1418b8759: mov rcx, rbx
    rcx = v6570;

    // 0x1418b8760: mov rdi, rbx
    rdi = v6570;

    // 0x1418b877e: mov rbx, r12
    rbx = v6105;

    // 0x1418b8781: xor rbx, r10
    rbx = v6617;

    // 0x1418b8788: mov rcx, rbx
    rcx = v6628;

    // 0x1418b878f: mov r14, rbx
    r14 = v6628;

    // 0x1418b87c4: mov r15, r13
    r15 = v5013;

    // 0x1418b87e4: sub rsi, rax
    rsi = v6739;

    // 0x1418b87f1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4438;

    // 0x1418b87f5: mov rcx, qword ptr [rcx + r11]
    rcx = v6325;

    // 0x1418b880e: mov r10, r12
    r10 = v6105;

    // 0x1418b8811: xor r10, rdi
    r10 = v6784;

    // 0x1418b8818: mov rcx, r10
    rcx = v6795;

    // 0x1418b881f: mov rbx, r10
    rbx = v6795;

    // 0x1418b8826: shr rbx, cl
    rbx = v6810;

    // 0x1418b8833: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5385;

    // 0x1418b883a: mov r11, qword ptr [rbp - 0x98]
    r11 = v5123;

    // 0x1418b8856: add rsi, rax
    rsi = v6700;

    // 0x1418b8859: sub rbx, rsi
    rbx = v6870;

    // 0x1418b886d: add rax, rsi
    rax = v6877;

    // 0x1418b887a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3279;

    // 0x1418b887e: mov rdi, r8
    rdi = v6917;

    // 0x1418b8881: xor rdi, rdx
    rdi = v6915;

    // 0x1418b8888: mov rcx, rdi
    rcx = v6928;

    // 0x1418b888f: mov rsi, rdi
    rsi = v6928;

    // 0x1418b88a6: mov r10, r8
    r10 = v6917;

    // 0x1418b88a9: xor r10, rdi
    r10 = v6964;

    // 0x1418b88b0: mov rcx, r10
    rcx = v6975;

    // 0x1418b88b7: mov r11, r10
    r11 = v6975;

    // 0x1418b88cc: mov r9, qword ptr [rbp - 0x40]
    r9 = v2898;

    // 0x1418b88e0: sub rdx, rax
    rdx = v7030;

    // 0x1418b8914: mov r11, r8
    r11 = v6917;

    // 0x1418b8917: xor r11, r10
    r11 = v7093;

    // 0x1418b891e: mov rcx, r11
    rcx = v7104;

    // 0x1418b8925: mov rbx, r11
    rbx = v7104;

    // 0x1418b8946: mov r14, rcx
    r14 = v7153;

    // 0x1418b895a: mov r11, r8
    r11 = v6917;

    // 0x1418b895d: xor r11, r10
    r11 = v7173;

    // 0x1418b8964: mov rcx, r11
    rcx = v7184;

    // 0x1418b896b: mov rbx, r11
    rbx = v7184;

    // 0x1418b899f: mov rcx, r9
    rcx = v7019;

    // 0x1418b89ad: mov r9, rsi
    r9 = v7290;

    // 0x1418b89ba: mov rdi, r8
    rdi = v6917;

    // 0x1418b89bd: xor rdi, rsi
    rdi = v7299;

    // 0x1418b89c4: mov rcx, rdi
    rcx = v7310;

    // 0x1418b89cb: mov r8, rdi
    r8 = v7310;

    // 0x1418b89ea: mov rcx, r8
    rcx = v7350;

    // 0x1418b89ed: sub rcx, rax
    rcx = v7368;

    // 0x1418b89f0: sub rcx, rdx
    rcx = v7370;

    // 0x1418b8a0a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3145;

    // 0x1418b8a0e: mov rbx, rdi
    rbx = v7398;

    // 0x1418b8a18: mov rcx, rbx
    rcx = v7409;

    // 0x1418b8a1f: mov r11, rbx
    r11 = v7409;

    // 0x1418b8a33: mov r12, rdi
    r12 = v7398;

    // 0x1418b8a36: mov r13, rdi
    r13 = v7398;

    // 0x1418b8a40: mov rcx, r12
    rcx = v7451;

    // 0x1418b8a47: mov rdi, r12
    rdi = v7451;

    // 0x1418b8a79: mov rbx, r13
    rbx = v7442;

    // 0x1418b8a83: mov rcx, rbx
    rcx = v7529;

    // 0x1418b8a8a: mov r14, rbx
    r14 = v7529;

    // 0x1418b8ab5: mov r14, r13
    r14 = v7442;

    // 0x1418b8abf: mov rcx, r14
    rcx = v7596;

    // 0x1418b8ac6: mov r12, r14
    r12 = v7596;

    // 0x1418b8aee: mov r13, r9
    r13 = v7297;

    // 0x1418b8af1: mov r9, qword ptr [rbp - 0x10]
    r9 = v2879;

    // 0x1418b8af8: mov r10, r15
    r10 = v6704;

    // 0x1418b8b02: add rdi, rax
    rdi = v6907;

    // 0x1418b8b0f: sub r8, rdi
    r8 = v7688;

    // 0x1418b8b42: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3298;

    // 0x1418b8b49: xor rbx, r11
    rbx = v7747;

    // 0x1418b8b50: mov rcx, rbx
    rcx = v7758;

    // 0x1418b8b57: mov r9, rbx
    r9 = v7758;

    // 0x1418b8b76: mov rcx, r9
    rcx = v7798;

    // 0x1418b8b79: sub rcx, rax
    rcx = v7816;

    // 0x1418b8b7c: sub rcx, rdx
    rcx = v7818;

    // 0x1418b8b7f: sub rcx, rsi
    rcx = v7826;

    // 0x1418b8b82: sub rcx, r8
    rcx = v7834;

    // 0x1418b8b92: add rdi, qword ptr [rbp - 0x140]
    rdi = v3119;

    // 0x1418b8b99: add rdi, r8
    rdi = v7860;

    // 0x1418b8bad: add rcx, rax
    rcx = v7878;

    // 0x1418b8bc4: mov r12, qword ptr [rbp - 0x48]
    r12 = v3481;

    // 0x1418b8bc8: sub r12, rax
    r12 = t46;

    // 0x1418b8bd5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3132;

    // 0x1418b8bdc: add rcx, r14
    rcx = t47;

    // 0x1418b8bdf: add rcx, r12
    rcx = t48;

    // 0x1418b8be2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6841;

    // 0x1418b8be6: or rsi, qword ptr [rbp - 0x38]
    rsi = v6721;

    // 0x1418b8bf1: mov rdi, rsi
    rdi = v7950;

    // 0x1418b8bf4: or rdi, qword ptr [rbp - 0x20]
    rdi = v6463;

    // 0x1418b8c10: sub rsi, rdi
    rsi = v8001;

    // 0x1418b8c20: mov r9, qword ptr [rbp - 0x18]
    r9 = v7040;

    // 0x1418b8c2c: sub rcx, rsi
    rcx = v7940;

    // 0x1418b8c2f: mov rdx, r13
    rdx = v7663;

    // 0x1418b8c43: mov r13, r10
    r13 = v7669;

    // 0x1418b8c46: add r11, r12
    r11 = t49;

    // 0x1418b8c49: sub r11, rdi
    r11 = v8060;

    // 0x1418b8c4c: sub r11, r8
    r11 = v8068;

    // 0x1418b8c4f: sub r11, rcx
    r11 = v8076;

    // 0x1418b8c5c: add rbx, r11
    rbx = t50;

    // 0x1418b8c69: imul r11, r14
    r11 = t51;

    // 0x1418b8c6d: add r11, r12
    r11 = t52;

    // 0x1418b8c70: sub r11, rdi
    r11 = v8108;

    // 0x1418b8c73: sub r11, r8
    r11 = v8116;

    // 0x1418b8c76: mov r10, qword ptr [rbp - 0x40]
    r10 = v7698;

    // 0x1418b8c7e: sub r11, rcx
    r11 = v8124;

    // 0x1418b8c81: sub r11, rbx
    r11 = v8138;

    // 0x1418b8c8e: add r11, rdi
    r11 = t53;

    // 0x1418b8c91: mov r12, qword ptr [rbp - 0x28]
    r12 = v2805;

    // 0x1418b8c95: add rax, r12
    rax = t54;

    // 0x1418b8c98: add rax, rsi
    rax = v8166;

    // 0x1418b8c9b: add rax, rcx
    rax = v8174;

    // 0x1418b8c9e: add rax, rbx
    rax = v8182;

    // 0x1418b8cab: add rcx, rax
    rcx = t55;

    // 0x1418b8cae: mov rbx, r15
    rbx = v7740;

    // 0x1418b8cb5: add rcx, r11
    rcx = v8200;

    // 0x1418b8ce3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3404;

    // 0x1418b8ced: mov rdi, rcx
    rdi = v8256;

    // 0x1418b8cf7: mov r8, qword ptr [rbp - 0x10]
    r8 = v7970;

    // 0x1418b8cfb: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3443;

    // 0x1418b8d06: mov rcx, r11
    rcx = v8277;

    // 0x1418b8d09: sub rcx, r8
    rcx = v8293;

    // 0x1418b8d13: add r8, rax
    r8 = v8311;

    // 0x1418b8d16: mov r14, qword ptr [rbp - 0x158]
    r14 = v5015;

    // 0x1418b8d1d: add r14, r12
    r14 = t56;

    // 0x1418b8d20: add rcx, r14
    rcx = t57;

    // 0x1418b8d23: sub rcx, rax
    rcx = v8333;

    // 0x1418b8d26: sub rsi, r8
    rsi = v8287;

    // 0x1418b8d29: mov rax, rdx
    rax = v8043;

    // 0x1418b8d2c: mov r12, rdx
    r12 = v8043;

    // 0x1418b8d33: sub rcx, rax
    rcx = v8341;

    // 0x1418b8d40: add rdx, rcx
    rdx = t58;

    // 0x1418b8d43: sub rsi, rax
    rsi = v8349;

    // 0x1418b8d46: add r8, rdi
    r8 = v8264;

    // 0x1418b8d49: add r8, rax
    r8 = v8361;

    // 0x1418b8d50: sub rsi, rdx
    rsi = v8383;

    // 0x1418b8d53: add r8, rdx
    r8 = v8407;

    // 0x1418b8d5a: add r8, rsi
    r8 = v8427;

    // 0x1418b8d66: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7233;

    // 0x1418b8d77: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7080;

    // 0x1418b8d92: mov r13, r10
    r13 = v8132;

    // 0x1418b8da3: or r9, r15
    r9 = v7740;

    // 0x1418b8da9: or r9, rax
    r9 = v8536;

    // 0x1418b8db6: imul rax, r9
    rax = v8545;

    // 0x1418b8dc7: imul rcx, qword ptr [rbp - 0x68]
    rcx = v3145;

    // 0x1418b8dda: mov r8, qword ptr [rbp - 0x50]
    r8 = v3279;

    // 0x1418b8dde: mov rsi, r8
    rsi = v8578;

    // 0x1418b8de1: xor rsi, rax
    rsi = v8576;

    // 0x1418b8de8: mov rcx, rsi
    rcx = v8589;

    // 0x1418b8def: mov rdi, rsi
    rdi = v8589;

    // 0x1418b8e0a: xor r8, rsi
    r8 = v8629;

    // 0x1418b8e11: mov rcx, r8
    rcx = v8638;

    // 0x1418b8e18: mov rax, r8
    rax = v8638;

    // 0x1418b8e5f: add rcx, qword ptr [rbp - 0x188]
    rcx = t59;

    // 0x1418b8e66: add rcx, rdi
    rcx = t60;

    // 0x1418b8e76: imul rcx, r9
    rcx = v8716;

    // 0x1418b8e7a: add rdx, rcx
    rdx = v8734;

    // 0x1418b8e81: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3171;

    // 0x1418b8e88: mov r15, qword ptr [rbp - 0x150]
    r15 = v5877;

    // 0x1418b8e8f: sub r15, rdi
    r15 = t61;

    // 0x1418b8e9a: mov rdx, r12
    rdx = v8359;

    // 0x1418b8ea1: mov rcx, r12
    rcx = v8359;

    // 0x1418b8ea4: mov r8, qword ptr [rbp - 0x18]
    r8 = v7040;

    // 0x1418b8ea8: or rcx, r8
    rcx = v8788;

    // 0x1418b8eb5: imul r10, rdi
    r10 = t62;

    // 0x1418b8eb9: sub r10, r15
    r10 = v8799;

    // 0x1418b8ec0: lea rcx, [r15 + rdi]
    rcx = v8757;

    // 0x1418b8ec4: add r15, r10
    r15 = v8811;

    // 0x1418b8eca: mov rsi, r15
    rsi = v8825;

    // 0x1418b8ecd: sub rsi, rdi
    rsi = t63;

    // 0x1418b8eda: add rdi, r14
    rdi = t64;

    // 0x1418b8edd: add rdi, rsi
    rdi = t65;

    // 0x1418b8ee0: add r10, rcx
    r10 = v8815;

    // 0x1418b8ee3: mov r14, r13
    r14 = v8504;

    // 0x1418b8eea: sub r15, rdi
    r15 = v8825;

    // 0x1418b8eed: add r10, rdi
    r10 = v8861;

    // 0x1418b8ef8: add r10, r15
    r10 = v8883;

    // 0x1418b8efb: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4563;

    // 0x1418b8f02: add rsi, qword ptr [rbp - 0x28]
    rsi = t66;

    // 0x1418b8f10: add rcx, rsi
    rcx = t67;

    // 0x1418b8f13: mov r13, qword ptr [rbp - 0x10]
    r13 = v7970;

    // 0x1418b8f17: mov rsi, r13
    rsi = v8934;

    // 0x1418b8f1a: mov r15, qword ptr [rbp - 0x178]
    r15 = v3462;

    // 0x1418b8f25: sub r11, rsi
    r11 = v8277;

    // 0x1418b8f28: add rcx, r11
    rcx = t68;

    // 0x1418b8f54: add r11, qword ptr [rbp - 0x78]
    r11 = v8979;

    // 0x1418b8f58: sub r11, rsi
    r11 = v8990;

    // 0x1418b8f5f: sub r11, rcx
    r11 = v8998;

    // 0x1418b8f62: mov rsi, r15
    rsi = v8938;

    // 0x1418b8f65: sub rsi, r12
    rsi = v9016;

    // 0x1418b8f6c: sub r11, rdx
    r11 = v9008;

    // 0x1418b8f6f: sub rsi, rdx
    rsi = v9018;

    // 0x1418b8f72: add r12, qword ptr [rbp - 0x48]
    r12 = v8256;

    // 0x1418b8f76: add r12, rdx
    r12 = v9026;

    // 0x1418b8f7d: sub rsi, r11
    rsi = v9038;

    // 0x1418b8f80: add r12, r11
    r12 = v9062;

    // 0x1418b8f87: add r12, rsi
    r12 = v9082;

    // 0x1418b8fa5: mov r15, qword ptr [rbp - 0x130]
    r15 = v3210;

    // 0x1418b8fb0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5868;

    // 0x1418b8fba: mov rdi, r15
    rdi = v9114;

    // 0x1418b8fc1: add rdx, rdi
    rdx = v9112;

    // 0x1418b8fc4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x1418b8fc8: mov r13, qword ptr [rbp - 0x80]
    r13 = v3039;

    // 0x1418b8fcc: add r13, rcx
    r13 = t69;

    // 0x1418b8fcf: sub rcx, rdx
    rcx = t70;

    // 0x1418b8fd2: add rsi, rcx
    rsi = t71;

    // 0x1418b8fd9: add rdi, rsi
    rdi = v9164;

    // 0x1418b8fdc: sub r15, rdi
    r15 = v9114;

    // 0x1418b8fdf: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5287;

    // 0x1418b8fec: lea rcx, [rdx + rsi]
    rcx = v9128;

    // 0x1418b8ff0: sub rdi, rsi
    rdi = v9186;

    // 0x1418b8ff3: sub r11, rsi
    r11 = v9194;

    // 0x1418b8ff6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8359;

    // 0x1418b8ffe: add rcx, r15
    rcx = v9202;

    // 0x1418b9001: sub rdi, r15
    rdi = v9204;

    // 0x1418b9004: sub r11, r15
    r11 = v9212;

    // 0x1418b900b: add rcx, rdi
    rcx = v9226;

    // 0x1418b900e: sub r11, rdi
    r11 = v9242;

    // 0x1418b9011: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8208;

    // 0x1418b9019: add r11, rcx
    r11 = v9254;

    // 0x1418b904f: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t72;

    // 0x1418b9056: add rcx, rsi
    rcx = t73;

    // 0x1418b9059: imul rcx, r9
    rcx = v9315;

    // 0x1418b906a: add rdx, rcx
    rdx = t74;

    // 0x1418b9091: imul rdx, qword ptr [rbp - 0x1b8]
    rdx = t75;

    // 0x1418b9099: mov rcx, rdi
    rcx = v9270;

    // 0x1418b909c: mov r8, rdi
    r8 = v9270;

    // 0x1418b909f: or rcx, r14
    rcx = v8869;

    // 0x1418b90a5: or rax, rcx
    rax = v9400;

    // 0x1418b90a8: imul rdx, rax
    rdx = v9385;

    // 0x1418b90ac: mov r14, rdx
    r14 = v9414;

    // 0x1418b90b9: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3236;

    // 0x1418b90c8: add r9, rax
    r9 = v9422;

    // 0x1418b90d0: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3249;

    // 0x1418b90d7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6769;

    // 0x1418b90de: sub rdx, rdi
    rdx = v9449;

    // 0x1418b90e7: or rax, r8
    rax = v9463;

    // 0x1418b90ea: imul rdx, rax
    rdx = v9453;

    // 0x1418b90ee: imul rax, qword ptr [rbp - 0x1b0]
    rax = v3090;

    // 0x1418b90f6: mov rcx, r13
    rcx = v9140;

    // 0x1418b9103: add rcx, rsi
    rcx = t76;

    // 0x1418b9106: add rcx, rax
    rcx = t77;

    // 0x1418b910d: mov rax, qword ptr [rbp - 0x118]
    rax = v2811;

    // 0x1418b9114: add r14, rax
    r14 = t78;

    // 0x1418b911b: add rdx, rdi
    rdx = v9477;

    // 0x1418b9125: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3262;

    // 0x1418b912c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3424;

    // 0x1418b9130: lea r8, [rdx + rcx]
    r8 = v9556;

    // 0x1418b9134: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7970;

    // 0x1418b9140: sub rdx, rcx
    rdx = v9558;

    // 0x1418b9147: add rax, rdx
    rax = v9516;

    // 0x1418b9156: sub r8, rcx
    r8 = v9560;

    // 0x1418b9159: sub r8, rax
    r8 = v9621;

    // 0x1418b918f: mov r13, rdi
    r13 = v9451;

    // 0x1418b919c: mov rax, rdi
    rax = v9451;

    // 0x1418b919f: mov rbx, rdi
    rbx = v9451;

    // 0x1418b91c7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5634;

    // 0x1418b91ce: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6035;

    // 0x1418b91fd: mov rdx, rbx
    rdx = v9725;

    // 0x1418b9229: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2673;

    // 0x1418b9230: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7890;

    // 0x1418b923a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8214;

    // 0x1418b9245: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8431;

    // 0x1418b9250: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8561;

    // 0x1418b9258: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8738;

    // 0x1418b9275: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9337;

    // 0x1418b9280: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9518;

    // 0x1418b9292: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9537;

    // 0x1418b92a0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9497;

    // 0x1418b92ab: mov r12, rcx
    r12 = v9951;

    // 0x1418b92cb: mov rax, qword ptr [rbp - 0x78]
    rax = v9579;

    // 0x1418b92cf: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9606;

    // 0x1418b92d6: sub rax, rsi
    rax = v10156;

    // 0x1418b92d9: sub rax, r8
    rax = v10160;

    // 0x1418b92dc: add r15, rax
    r15 = v10134;

    // 0x1418b92df: mov rcx, rax
    rcx = v10168;

    // 0x1418b92ef: imul rax, qword ptr [rbp - 0x138]
    rax = t79;

    // 0x1418b92f7: add rax, rcx
    rax = v10196;

    // 0x1418b92fa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9564;

    // 0x1418b92fe: add rcx, qword ptr [rbp - 0x48]
    rcx = v8256;

    // 0x1418b9302: add rcx, rsi
    rcx = v10158;

    // 0x1418b9305: add rcx, r8
    rcx = v9637;

    // 0x1418b9308: mov r10, qword ptr [rbp - 0x40]
    r10 = v7698;

    // 0x1418b9310: sub rax, r15
    rax = v10200;

    // 0x1418b9313: add rcx, r15
    rcx = v10236;

    // 0x1418b9316: mov r11, qword ptr [rbp - 0x60]
    r11 = v8208;

    // 0x1418b931e: add rcx, rax
    rcx = v10258;

    // 0x1418b933a: mov r8, qword ptr [rbp - 0x58]
    r8 = v8359;

    // 0x1418b9342: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7798;

    // 0x1418b9349: sub rdx, rax
    rdx = v10297;

    // 0x1418b9359: add rax, qword ptr [rbp - 0x140]
    rax = v3119;

    // 0x1418b9371: add rdx, rcx
    rdx = v10327;

    // 0x1418b938d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6463;

    // 0x1418b939f: add rax, r9
    rax = v10374;

    // 0x1418b93a7: sub r9, rax
    r9 = v10370;

    // 0x1418b93b4: add rdx, r9
    rdx = v10396;

    // 0x1418b93ca: sub r9, rdx
    r9 = v10388;

    // 0x1418b93cd: add rsi, r9
    rsi = v10410;

    // 0x1418b93d5: sub r9, rsi
    r9 = v10416;

    // 0x1418b93e2: add rdi, r9
    rdi = v10444;

    // 0x1418b93e9: sub r9, rdi
    r9 = v10436;

    // 0x1418b93f6: add r8, r9
    r8 = v10466;

    // 0x1418b93fd: sub r9, r8
    r9 = v10458;

    // 0x1418b9400: mov r10, r9
    r10 = v10480;

    // 0x1418b940d: add r9, r10
    r9 = v10490;

    // 0x1418b9414: add rcx, qword ptr [rbp - 0x108]
    rcx = v3197;

    // 0x1418b941b: add rcx, rax
    rcx = v10504;

    // 0x1418b941e: add rcx, rdx
    rcx = v10512;

    // 0x1418b9421: add rcx, rsi
    rcx = v10520;

    // 0x1418b9424: add rcx, rdi
    rcx = v10528;

    // 0x1418b9427: add rcx, r8
    rcx = v10536;

    // 0x1418b942a: add rcx, r9
    rcx = v10544;

    // 0x1418b9444: pop rbp
    rbp = v2057;

    // 0x1403d68dd: mov rsp, r12
    rsp = v10114;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9966;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9979;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9992;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10005;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8906;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9086;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9276;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10051;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10064;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9432;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10088;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10101;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10262;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d68ed: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t80;
    *(uint8_t*)0x7fff001fee4e = t81;
    *(uint8_t*)0x7fff001fee4d = t82;
    *(uint8_t*)0x7fff001fee4c = t83;
    *(uint8_t*)0x7fff001fee4b = t84;
    *(uint8_t*)0x7fff001fee4a = t85;
    *(uint8_t*)0x7fff001fee49 = t86;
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
    *(uint8_t*)0x7fff001fee77 = t87;
    *(uint8_t*)0x7fff001fee76 = t88;
    *(uint8_t*)0x7fff001fee75 = t89;
    *(uint8_t*)0x7fff001fee74 = t90;
    *(uint8_t*)0x7fff001fee73 = t91;
    *(uint8_t*)0x7fff001fee72 = t92;
    *(uint8_t*)0x7fff001fee71 = t93;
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
    *(uint8_t*)0x7fff001fee97 = t94;
    *(uint8_t*)0x7fff001fee96 = t95;
    *(uint8_t*)0x7fff001fee95 = t96;
    *(uint8_t*)0x7fff001fee94 = t97;
    *(uint8_t*)0x7fff001fee93 = t98;
    *(uint8_t*)0x7fff001fee92 = t99;
    *(uint8_t*)0x7fff001fee91 = t100;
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
    *(uint8_t*)0x7fff001feecf = t101;
    *(uint8_t*)0x7fff001feece = t102;
    *(uint8_t*)0x7fff001feecd = t103;
    *(uint8_t*)0x7fff001feecc = t104;
    *(uint8_t*)0x7fff001feecb = t105;
    *(uint8_t*)0x7fff001feeca = t106;
    *(uint8_t*)0x7fff001feec9 = t107;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001fef2f = t115;
    *(uint8_t*)0x7fff001fef2e = t116;
    *(uint8_t*)0x7fff001fef2d = t117;
    *(uint8_t*)0x7fff001fef2c = t118;
    *(uint8_t*)0x7fff001fef2b = t119;
    *(uint8_t*)0x7fff001fef2a = t120;
    *(uint8_t*)0x7fff001fef29 = t121;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t122;
    *(uint8_t*)0x7fff001fef3e = t123;
    *(uint8_t*)0x7fff001fef3d = t124;
    *(uint8_t*)0x7fff001fef3c = t125;
    *(uint8_t*)0x7fff001fef3b = t126;
    *(uint8_t*)0x7fff001fef3a = t127;
    *(uint8_t*)0x7fff001fef39 = t128;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t129;
    *(uint8_t*)0x7fff001fef46 = t130;
    *(uint8_t*)0x7fff001fef45 = t131;
    *(uint8_t*)0x7fff001fef44 = t132;
    *(uint8_t*)0x7fff001fef43 = t133;
    *(uint8_t*)0x7fff001fef42 = t134;
    *(uint8_t*)0x7fff001fef41 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t143;
    *(uint8_t*)0x7fff001fef96 = t144;
    *(uint8_t*)0x7fff001fef95 = t145;
    *(uint8_t*)0x7fff001fef94 = t146;
    *(uint8_t*)0x7fff001fef93 = t147;
    *(uint8_t*)0x7fff001fef92 = t148;
    *(uint8_t*)0x7fff001fef91 = t149;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t150;
    *(uint8_t*)0x7fff001fef9e = t151;
    *(uint8_t*)0x7fff001fef9d = t152;
    *(uint8_t*)0x7fff001fef9c = t153;
    *(uint8_t*)0x7fff001fef9b = t154;
    *(uint8_t*)0x7fff001fef9a = t155;
    *(uint8_t*)0x7fff001fef99 = t156;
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
    *(uint8_t*)0x7fff001fefb7 = t157;
    *(uint8_t*)0x7fff001fefb6 = t158;
    *(uint8_t*)0x7fff001fefb5 = t159;
    *(uint8_t*)0x7fff001fefb4 = t160;
    *(uint8_t*)0x7fff001fefb3 = t161;
    *(uint8_t*)0x7fff001fefb2 = t162;
    *(uint8_t*)0x7fff001fefb1 = t163;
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

    // 0x14049494f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14206e82c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14206e83d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418b7a8a: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418b7a9d: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t164;
    *(uint8_t*)0x7fff001fec7e = t165;
    *(uint8_t*)0x7fff001fec7d = t166;
    *(uint8_t*)0x7fff001fec7c = t167;
    *(uint8_t*)0x7fff001fec7b = t168;
    *(uint8_t*)0x7fff001fec7a = t169;
    *(uint8_t*)0x7fff001fec79 = t170;
    *(uint64_t*)0x7fff001fec78 = v2792;

    // 0x1418b7ac5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t171;
    *(uint8_t*)0x7fff001fed1e = t172;
    *(uint8_t*)0x7fff001fed1d = t173;
    *(uint8_t*)0x7fff001fed1c = t174;
    *(uint8_t*)0x7fff001fed1b = t175;
    *(uint8_t*)0x7fff001fed1a = t176;
    *(uint8_t*)0x7fff001fed19 = t177;
    *(uint64_t*)0x7fff001fed18 = v2811;

    // 0x1418b7af1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x43dcc087ca805ca3;

    // 0x1418b7af4: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1418b7b04: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x43dcc087ca805ca4;

    // 0x1418b7b19: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa8dd475071459eee;

    // 0x1418b7b1f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2898;

    // 0x1418b7b2d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa8dd475071459eed;

    // 0x1418b7b3c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1418b7b5a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t178;
    *(uint8_t*)0x7fff001fedfe = t179;
    *(uint8_t*)0x7fff001fedfd = t180;
    *(uint8_t*)0x7fff001fedfc = t181;
    *(uint8_t*)0x7fff001fedfb = t182;
    *(uint8_t*)0x7fff001fedfa = t183;
    *(uint8_t*)0x7fff001fedf9 = t184;
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x1418b7b72: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t185;
    *(uint8_t*)0x7fff001fee06 = t186;
    *(uint8_t*)0x7fff001fee05 = t187;
    *(uint8_t*)0x7fff001fee04 = t188;
    *(uint8_t*)0x7fff001fee03 = t189;
    *(uint8_t*)0x7fff001fee02 = t190;
    *(uint8_t*)0x7fff001fee01 = t191;
    *(uint64_t*)0x7fff001fee00 = v2987;

    // 0x1418b7b80: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t192;
    *(uint8_t*)0x7fff001fee16 = t193;
    *(uint8_t*)0x7fff001fee15 = t194;
    *(uint8_t*)0x7fff001fee14 = t195;
    *(uint8_t*)0x7fff001fee13 = t196;
    *(uint8_t*)0x7fff001fee12 = t197;
    *(uint8_t*)0x7fff001fee11 = t198;
    *(uint64_t*)0x7fff001fee10 = v3010;

    // 0x1418b7b94: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3039;

    // 0x1418b7bae: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t199;
    *(uint8_t*)0x7fff001fee0e = t200;
    *(uint8_t*)0x7fff001fee0d = t201;
    *(uint8_t*)0x7fff001fee0c = t202;
    *(uint8_t*)0x7fff001fee0b = t203;
    *(uint8_t*)0x7fff001fee0a = t204;
    *(uint8_t*)0x7fff001fee09 = t205;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1418b7bba: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t206;
    *(uint8_t*)0x7fff001fec86 = t207;
    *(uint8_t*)0x7fff001fec85 = t208;
    *(uint8_t*)0x7fff001fec84 = t209;
    *(uint8_t*)0x7fff001fec83 = t210;
    *(uint8_t*)0x7fff001fec82 = t211;
    *(uint8_t*)0x7fff001fec81 = t212;
    *(uint64_t*)0x7fff001fec80 = v3090;

    // 0x1418b7bd2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x32;
    *(uint8_t*)0x7fff001fecf6 = 0x6a;
    *(uint8_t*)0x7fff001fecf5 = 0x84;
    *(uint8_t*)0x7fff001fecf4 = 0xad;
    *(uint8_t*)0x7fff001fecf3 = 0x14;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0x48;
    *(uint64_t*)0x7fff001fecf0 = v3119;

    // 0x1418b7bde: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t213;
    *(uint8_t*)0x7fff001fed46 = t214;
    *(uint8_t*)0x7fff001fed45 = t215;
    *(uint8_t*)0x7fff001fed44 = t216;
    *(uint8_t*)0x7fff001fed43 = t217;
    *(uint8_t*)0x7fff001fed42 = t218;
    *(uint8_t*)0x7fff001fed41 = t219;
    *(uint64_t*)0x7fff001fed40 = v3132;

    // 0x1418b7bea: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3145;

    // 0x1418b7bf3: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t220;
    *(uint8_t*)0x7fff001fecae = t221;
    *(uint8_t*)0x7fff001fecad = t222;
    *(uint8_t*)0x7fff001fecac = t223;
    *(uint8_t*)0x7fff001fecab = t224;
    *(uint8_t*)0x7fff001fecaa = t225;
    *(uint8_t*)0x7fff001feca9 = t226;
    *(uint64_t*)0x7fff001feca8 = v3158;

    // 0x1418b7c02: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t227;
    *(uint8_t*)0x7fff001feca6 = t228;
    *(uint8_t*)0x7fff001feca5 = t229;
    *(uint8_t*)0x7fff001feca4 = t230;
    *(uint8_t*)0x7fff001feca3 = t231;
    *(uint8_t*)0x7fff001feca2 = t232;
    *(uint8_t*)0x7fff001feca1 = t233;
    *(uint64_t*)0x7fff001feca0 = v3171;

    // 0x1418b7c11: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3184;

    // 0x1418b7c1d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3197;

    // 0x1418b7c2c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3210;

    // 0x1418b7c3b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t234;
    *(uint8_t*)0x7fff001fec96 = t235;
    *(uint8_t*)0x7fff001fec95 = t236;
    *(uint8_t*)0x7fff001fec94 = t237;
    *(uint8_t*)0x7fff001fec93 = t238;
    *(uint8_t*)0x7fff001fec92 = t239;
    *(uint8_t*)0x7fff001fec91 = t240;
    *(uint64_t*)0x7fff001fec90 = v3223;

    // 0x1418b7c4a: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3236;

    // 0x1418b7c59: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t241;
    *(uint8_t*)0x7fff001fed26 = t242;
    *(uint8_t*)0x7fff001fed25 = t243;
    *(uint8_t*)0x7fff001fed24 = t244;
    *(uint8_t*)0x7fff001fed23 = t245;
    *(uint8_t*)0x7fff001fed22 = t246;
    *(uint8_t*)0x7fff001fed21 = t247;
    *(uint64_t*)0x7fff001fed20 = v3249;

    // 0x1418b7c68: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t248;
    *(uint8_t*)0x7fff001fecfe = t249;
    *(uint8_t*)0x7fff001fecfd = t250;
    *(uint8_t*)0x7fff001fecfc = t251;
    *(uint8_t*)0x7fff001fecfb = t252;
    *(uint8_t*)0x7fff001fecfa = t253;
    *(uint8_t*)0x7fff001fecf9 = t254;
    *(uint64_t*)0x7fff001fecf8 = v3262;

    // 0x1418b7c81: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3279;

    // 0x1418b7cf5: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x65;
    *(uint8_t*)0x7fff001fed3e = 0x90;
    *(uint8_t*)0x7fff001fed3d = 0xb0;
    *(uint8_t*)0x7fff001fed3c = 0x9d;
    *(uint64_t*)0x7fff001fed38 = v3404;

    // 0x1418b7d09: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3424;

    // 0x1418b7d10: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t255;
    *(uint8_t*)0x7fff001fed36 = t256;
    *(uint8_t*)0x7fff001fed35 = t257;
    *(uint8_t*)0x7fff001fed34 = t258;
    *(uint8_t*)0x7fff001fed33 = t259;
    *(uint8_t*)0x7fff001fed32 = t260;
    *(uint8_t*)0x7fff001fed31 = t261;
    *(uint64_t*)0x7fff001fed30 = v3443;

    // 0x1418b7d1a: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t262;
    *(uint8_t*)0x7fff001fecbe = t263;
    *(uint8_t*)0x7fff001fecbd = t264;
    *(uint8_t*)0x7fff001fecbc = t265;
    *(uint8_t*)0x7fff001fecbb = t266;
    *(uint8_t*)0x7fff001fecba = t267;
    *(uint8_t*)0x7fff001fecb9 = t268;
    *(uint64_t*)0x7fff001fecb8 = v3462;

    // 0x1418b7d24: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t269;
    *(uint8_t*)0x7fff001fedee = t270;
    *(uint8_t*)0x7fff001feded = t271;
    *(uint8_t*)0x7fff001fedec = t272;
    *(uint8_t*)0x7fff001fedeb = t273;
    *(uint8_t*)0x7fff001fedea = t274;
    *(uint8_t*)0x7fff001fede9 = t275;
    *(uint64_t*)0x7fff001fede8 = v3481;

    // 0x1418b7d37: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b7d48: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3298;

    // 0x1418b7d74: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3387;

    // 0x1418b7d85: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b7d92: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1418b7dcb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b7dd6: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1418b7e18: cmp eax, esi
    *(bytes<0>*)<sym> = 0x128;

    // 0x1418b7e33: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b7ee3: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4014;

    // 0x1418b7eee: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4029;

    // 0x1418b7f04: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b7f2c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xde;
    *(uint8_t*)0x7fff001fecb2 = 0x76;
    *(uint8_t*)0x7fff001fecb1 = 0x95;
    *(uint64_t*)0x7fff001fecb0 = v4107;

    // 0x1418b7f36: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x1418b7f40: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfd2888;

    // 0x1418b7f4e: cmp ecx, 0x86935b
    *(bytes<0>*)<sym> = 0x2d778;

    // 0x1418b7fcc: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3713;

    // 0x1418b8014: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4408;

    // 0x1418b801c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4423;

    // 0x1418b8024: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4438;

    // 0x1418b8041: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf90dfaabe722aa4e;

    // 0x1418b8048: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4479;

    // 0x1418b805c: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x16;
    *(uint8_t*)0x7fff001fed0e = 0x81;
    *(uint8_t*)0x7fff001fed0d = 0xe6;
    *(uint8_t*)0x7fff001fed0c = 0x64;
    *(uint8_t*)0x7fff001fed0b = 0x21;
    *(uint8_t*)0x7fff001fed0a = 0xd4;
    *(uint8_t*)0x7fff001fed09 = 0x54;
    *(uint64_t*)0x7fff001fed08 = v2807;

    // 0x1418b806e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t276;
    *(uint8_t*)0x7fff001fed4e = t277;
    *(uint8_t*)0x7fff001fed4d = t278;
    *(uint8_t*)0x7fff001fed4c = t279;
    *(uint8_t*)0x7fff001fed4b = t280;
    *(uint8_t*)0x7fff001fed4a = t281;
    *(uint8_t*)0x7fff001fed49 = t282;
    *(uint64_t*)0x7fff001fed48 = v4516;

    // 0x1418b80a1: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x2c;
    *(uint8_t*)0x7fff001fecc6 = 0x4b;
    *(uint8_t*)0x7fff001fecc5 = 0x9a;
    *(uint8_t*)0x7fff001fecc4 = 0xda;
    *(uint8_t*)0x7fff001fecc3 = 0x94;
    *(uint8_t*)0x7fff001fecc2 = 0x4d;
    *(uint8_t*)0x7fff001fecc1 = 0xa3;
    *(uint64_t*)0x7fff001fecc0 = v4563;

    // 0x1418b812b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b8132: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1418b8165: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4728;

    // 0x1418b8176: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b8181: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1418b818b: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1418b81c9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b81d7: mov word ptr [rbp - 0xb8], dx
    *(uint16_t*)0x7fff001fed78 = 0x0;

    // 0x1418b81ee: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint32_t*)0x7fff001fed14 = 0x1;

    // 0x1418b81f4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418b822f: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xde;
    *(uint8_t*)0x7fff001fecde = 0x2d;
    *(uint8_t*)0x7fff001fecdd = 0x33;
    *(uint8_t*)0x7fff001fecdc = 0x16;
    *(uint8_t*)0x7fff001fecdb = 0x9c;
    *(uint8_t*)0x7fff001fecda = 0x2;
    *(uint8_t*)0x7fff001fecd9 = 0x79;
    *(uint64_t*)0x7fff001fecd8 = v5015;

    // 0x1418b8287: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5123;

    // 0x1418b82b2: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x33;
    *(uint8_t*)0x7fff001fecd6 = 0x8d;
    *(uint8_t*)0x7fff001fecd5 = 0x41;
    *(uint8_t*)0x7fff001fecd4 = 0x60;
    *(uint8_t*)0x7fff001fecd3 = 0x1f;
    *(uint8_t*)0x7fff001fecd2 = 0x36;
    *(uint8_t*)0x7fff001fecd1 = 0x97;
    *(uint64_t*)0x7fff001fecd0 = v5161;

    // 0x1418b8302: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x4;
    *(uint8_t*)0x7fff001fecce = 0x79;
    *(uint8_t*)0x7fff001feccd = 0xac;
    *(uint8_t*)0x7fff001feccc = 0xe0;
    *(uint8_t*)0x7fff001feccb = 0x37;
    *(uint8_t*)0x7fff001fecca = 0xcc;
    *(uint8_t*)0x7fff001fecc9 = 0xf2;
    *(uint64_t*)0x7fff001fecc8 = v5236;

    // 0x1418b831b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3;
    *(uint64_t*)0x7fff001fed50 = v5287;

    // 0x1418b8367: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t283;
    *(uint8_t*)0x7fff001fed96 = t284;
    *(uint8_t*)0x7fff001fed95 = t285;
    *(uint8_t*)0x7fff001fed94 = t286;
    *(uint8_t*)0x7fff001fed93 = t287;
    *(uint8_t*)0x7fff001fed92 = t288;
    *(uint8_t*)0x7fff001fed91 = t289;
    *(uint64_t*)0x7fff001fed90 = v5385;

    // 0x1418b844d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x1b;
    *(uint8_t*)0x7fff001fed4e = 0x34;
    *(uint8_t*)0x7fff001fed4d = 0xd6;
    *(uint8_t*)0x7fff001fed4c = 0x3;
    *(uint8_t*)0x7fff001fed4b = 0x25;
    *(uint8_t*)0x7fff001fed4a = 0xdd;
    *(uint8_t*)0x7fff001fed49 = 0xa6;
    *(uint64_t*)0x7fff001fed48 = v5634;

    // 0x1418b84a0: mov word ptr [rcx + r8], si
    *(uint16_t*)0x7fff001feda8 = 0x0;

    // 0x1418b84eb: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b84f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b8513: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xac;
    *(uint8_t*)0x7fff001fece6 = 0x13;
    *(uint8_t*)0x7fff001fece5 = 0x72;
    *(uint8_t*)0x7fff001fece4 = 0x95;
    *(uint8_t*)0x7fff001fece3 = 0xc;
    *(uint8_t*)0x7fff001fece2 = 0xa8;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5877;

    // 0x1418b853e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x13;
    *(uint8_t*)0x7fff001fed7e = 0xd7;
    *(uint8_t*)0x7fff001fed7d = 0x55;
    *(uint8_t*)0x7fff001fed7c = 0x1e;
    *(uint8_t*)0x7fff001fed7b = 0x38;
    *(uint8_t*)0x7fff001fed7a = 0xd2;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v5868;

    // 0x1418b858c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0xd7;
    *(uint8_t*)0x7fff001fed5d = 0x55;
    *(uint8_t*)0x7fff001fed5c = 0x1e;
    *(uint8_t*)0x7fff001fed5b = 0x38;
    *(uint8_t*)0x7fff001fed5a = 0xd2;
    *(uint8_t*)0x7fff001fed59 = 0x42;
    *(uint64_t*)0x7fff001fed58 = v6035;

    // 0x1418b86b0: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6325;

    // 0x1418b86cd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xae5e5d3b95a13479;

    // 0x1418b86fe: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6463;

    // 0x1418b87cd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xb2;

    // 0x1418b87d6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6721;

    // 0x1418b87f9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6769;

    // 0x1418b8841: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff027 = t290;
    *(uint8_t*)0x7fff001ff026 = t291;
    *(uint8_t*)0x7fff001ff025 = t292;
    *(uint8_t*)0x7fff001ff024 = t293;
    *(uint8_t*)0x7fff001ff023 = t294;
    *(uint8_t*)0x7fff001ff022 = t295;
    *(uint8_t*)0x7fff001ff021 = t296;
    *(uint64_t*)0x7fff001ff020 = v6826;

    // 0x1418b8848: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6841;

    // 0x1418b88e6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7040;

    // 0x1418b8903: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7080;

    // 0x1418b8949: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xe7;
    *(uint8_t*)0x7fff001fed9e = 0xfc;
    *(uint8_t*)0x7fff001fed9d = 0xfe;
    *(uint8_t*)0x7fff001fed9c = 0xeb;
    *(uint8_t*)0x7fff001fed9b = 0x9f;
    *(uint8_t*)0x7fff001fed9a = 0x72;
    *(uint8_t*)0x7fff001fed99 = 0xdc;
    *(uint64_t*)0x7fff001fed98 = v7153;

    // 0x1418b898c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x80;
    *(uint8_t*)0x7fff001feda6 = 0x58;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint8_t*)0x7fff001feda3 = 0x80;
    *(uint8_t*)0x7fff001feda2 = 0x72;
    *(uint8_t*)0x7fff001feda1 = 0x3a;
    *(uint64_t*)0x7fff001feda0 = v7233;

    // 0x1418b89e3: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xb;
    *(uint8_t*)0x7fff001fed86 = 0xb5;
    *(uint8_t*)0x7fff001fed85 = 0x41;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0xa6;
    *(uint8_t*)0x7fff001fed82 = 0x6b;
    *(uint8_t*)0x7fff001fed81 = 0x71;
    *(uint64_t*)0x7fff001fed80 = v7350;

    // 0x1418b8b15: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7698;

    // 0x1418b8b6f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xa5;
    *(uint8_t*)0x7fff001fed66 = 0x1f;
    *(uint8_t*)0x7fff001fed65 = 0x18;
    *(uint8_t*)0x7fff001fed64 = 0x54;
    *(uint8_t*)0x7fff001fed63 = 0xae;
    *(uint8_t*)0x7fff001fed62 = 0x5d;
    *(uint8_t*)0x7fff001fed61 = 0xed;
    *(uint64_t*)0x7fff001fed60 = v7798;

    // 0x1418b8bb0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xf2;
    *(uint8_t*)0x7fff001fed6e = 0x89;
    *(uint8_t*)0x7fff001fed6d = 0x16;
    *(uint8_t*)0x7fff001fed6c = 0x1d;
    *(uint8_t*)0x7fff001fed6b = 0x1b;
    *(uint8_t*)0x7fff001fed6a = 0x42;
    *(uint8_t*)0x7fff001fed69 = 0x97;
    *(uint64_t*)0x7fff001fed68 = v7890;

    // 0x1418b8bea: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7950;

    // 0x1418b8bf8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7970;

    // 0x1418b8cb8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t297;
    *(uint8_t*)0x7fff001fed46 = t298;
    *(uint8_t*)0x7fff001fed45 = t299;
    *(uint8_t*)0x7fff001fed44 = t300;
    *(uint8_t*)0x7fff001fed43 = t301;
    *(uint8_t*)0x7fff001fed42 = t302;
    *(uint8_t*)0x7fff001fed41 = t303;
    *(uint64_t*)0x7fff001fed40 = v8214;

    // 0x1418b8cf0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8256;

    // 0x1418b8d5d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8431;

    // 0x1418b8d9d: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1418b8dcc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v8561;

    // 0x1418b8e7d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v8738;

    // 0x1418b8e9d: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8359;

    // 0x1418b8ef4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8208;

    // 0x1418b906d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t311;
    *(uint8_t*)0x7fff001fee0e = t312;
    *(uint8_t*)0x7fff001fee0d = t313;
    *(uint8_t*)0x7fff001fee0c = t314;
    *(uint8_t*)0x7fff001fee0b = t315;
    *(uint8_t*)0x7fff001fee0a = t316;
    *(uint8_t*)0x7fff001fee09 = t317;
    *(uint64_t*)0x7fff001fee08 = v9337;

    // 0x1418b9109: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t318;
    *(uint8_t*)0x7fff001fedb6 = t319;
    *(uint8_t*)0x7fff001fedb5 = t320;
    *(uint8_t*)0x7fff001fedb4 = t321;
    *(uint8_t*)0x7fff001fedb3 = t322;
    *(uint8_t*)0x7fff001fedb2 = t323;
    *(uint8_t*)0x7fff001fedb1 = t324;
    *(uint64_t*)0x7fff001fedb0 = v9497;

    // 0x1418b9117: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t325;
    *(uint8_t*)0x7fff001fedc6 = t326;
    *(uint8_t*)0x7fff001fedc5 = t327;
    *(uint8_t*)0x7fff001fedc4 = t328;
    *(uint8_t*)0x7fff001fedc3 = t329;
    *(uint8_t*)0x7fff001fedc2 = t330;
    *(uint8_t*)0x7fff001fedc1 = t331;
    *(uint64_t*)0x7fff001fedc0 = v9518;

    // 0x1418b911e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t332;
    *(uint8_t*)0x7fff001fed26 = t333;
    *(uint8_t*)0x7fff001fed25 = t334;
    *(uint8_t*)0x7fff001fed24 = t335;
    *(uint8_t*)0x7fff001fed23 = t336;
    *(uint8_t*)0x7fff001fed22 = t337;
    *(uint8_t*)0x7fff001fed21 = t338;
    *(uint64_t*)0x7fff001fed20 = v9537;

    // 0x1418b913c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9564;

    // 0x1418b9143: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9579;

    // 0x1418b914f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9606;

    // 0x1418b91ad: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b91b4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xd709eb;

    // 0x1418b91d5: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v9778;

    // 0x1418b9210: cmp eax, 0x796ca5
    *(bytes<0>*)<sym> = 0xfffd2888;

    // 0x1418b921c: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b9226: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xbc7d6e;

    // 0x1418b9237: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0x89;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0x42;
    *(uint8_t*)0x7fff001fee41 = 0x97;
    *(uint64_t*)0x7fff001fee40 = v9953;

    // 0x1418b9241: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v9966;

    // 0x1418b924c: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9979;

    // 0x1418b9254: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9992;

    // 0x1418b925c: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t346;
    *(uint8_t*)0x7fff001fee96 = t347;
    *(uint8_t*)0x7fff001fee95 = t348;
    *(uint8_t*)0x7fff001fee94 = t349;
    *(uint8_t*)0x7fff001fee93 = t350;
    *(uint8_t*)0x7fff001fee92 = t351;
    *(uint8_t*)0x7fff001fee91 = t352;
    *(uint64_t*)0x7fff001fee90 = v10005;

    // 0x1418b9260: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t353;
    *(uint8_t*)0x7fff001feece = t354;
    *(uint8_t*)0x7fff001feecd = t355;
    *(uint8_t*)0x7fff001feecc = t356;
    *(uint8_t*)0x7fff001feecb = t357;
    *(uint8_t*)0x7fff001feeca = t358;
    *(uint8_t*)0x7fff001feec9 = t359;
    *(uint64_t*)0x7fff001feec8 = v8906;

    // 0x1418b9267: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9086;

    // 0x1418b926e: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v9276;

    // 0x1418b9279: mov qword ptr [rcx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v10051;

    // 0x1418b9284: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t367;
    *(uint8_t*)0x7fff001fef46 = t368;
    *(uint8_t*)0x7fff001fef45 = t369;
    *(uint8_t*)0x7fff001fef44 = t370;
    *(uint8_t*)0x7fff001fef43 = t371;
    *(uint8_t*)0x7fff001fef42 = t372;
    *(uint8_t*)0x7fff001fef41 = t373;
    *(uint64_t*)0x7fff001fef40 = v10064;

    // 0x1418b928b: mov qword ptr [rcx + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9432;

    // 0x1418b9299: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v10088;

    // 0x1418b92a4: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v10101;

    // 0x1418b9321: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10262;

    // 0x1418b9374: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x23;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x81;
    *(uint8_t*)0x7fff001fefdc = 0xd5;
    *(uint8_t*)0x7fff001fefdb = 0x41;
    *(uint8_t*)0x7fff001fefda = 0xe5;
    *(uint8_t*)0x7fff001fefd9 = 0xee;
    *(uint64_t*)0x7fff001fefd8 = v10339;

    // 0x1403d68e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1403d68e5;

    // 0x1403d68ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1403d68f1;

    // 0x13d7551e38d25536: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0x66;
```
