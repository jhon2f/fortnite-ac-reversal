# Devirtualized pseudocode — chain driver_140437b45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140437b45` |
| seed | `0xd68590174577ee77` |
| insns_emulated | `4000` |
| expected_insns | `1087` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15d8b71a5f8b2eab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1023 |
| raw mem_writes | 6961 |
| stmts after lifting | 7984 |
| constant-only writes before fold | 7122 |
| constant-only writes after fold  | 7122 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 6435 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x15d8b71a5f8b1865
   rcx = 0x1
   rdx = 0x7fff001ff0b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15d8b71a5f8b2ead
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2824 - v2816)
    t3 = (v2834 + v2826)
    t4 = (v2986 + v2816)
    t5 = (v3392 ^ v3390)
    t6 = (v3396 * v3390)
    t7 = (v3407 >> 0x3c)
    t8 = (v3416 >> 0x20)
    t9 = (v3418 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t10 = (v3434 ^ v3432)
   t11 = (v3436 * v3432)
   t12 = (v3447 >> 0x3c)
   t13 = (v3456 >> 0x20)
   t14 = (v3458 >> (zext<64>(extract<7:0>(v3449)) & 0x3f))
   t15 = (v3425 ^ v3403)
   t16 = (v3472 * v3390)
   t17 = (v3465 ^ v3443)
   t18 = (v3483 * v3432)
   t19 = (v3490 ^ v3479)
   t20 = (v3501 ^ v3494)
   t21 = (v3523 ^ v3510)
   t22 = (v3525 * v3510)
   t23 = (v3536 >> 0x3c)
   t24 = (v3545 >> 0x20)
   t25 = (v3547 >> (zext<64>(extract<7:0>(v3538)) & 0x3f))
   t26 = (v3554 ^ v3532)
   t27 = (v3561 * v3510)
   t28 = (v3568 ^ v3479)
   t29 = (v3590 ^ v3572)
   t30 = (v3601 ^ v3599)
   t31 = (v3603 * v3599)
   t32 = (v3614 >> 0x3c)
   t33 = (v3623 >> 0x20)
   t34 = (v3625 >> (zext<64>(extract<7:0>(v3616)) & 0x3f))
   t35 = (v3592 | v3503)
   t36 = (v3632 ^ v3610)
   t37 = (v3646 * v3599)
   t38 = (v3653 ^ v3479)
   t39 = (v3664 ^ v3657)
   t40 = (v3666 | v3639)
   t41 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t42 = (v4318 - v4260)
   t43 = (v4328 - v4309)
   t44 = (v4338 + v4330)
   t45 = (v4309 + v4260)
   t46 = (v4354 + v4350)
   t47 = (v4320 - v4573)
   t48 = (v4588 + v4580)
   t49 = (v4573 + v4260)
   t50 = (v4602 + v4598)
   t51 = (v5450 - v5443)
   t52 = (v5452 + v5549)
   t53 = (v5549 - v5553)
   t54 = (v5808 - v5471)
   t55 = (v5404 + v5827)
   t56 = (v6193 * v6195)
   t57 = (v6201 * v6195)
   t58 = (v6191 + v6195)
   t59 = (v6197 + v6191)
   t60 = (v6203 + v6191)
   t61 = (v6191 + v6225)
   t62 = (v6191 + v6229)
   t63 = (v6229 ^ v6250)
   t64 = (v6252 * v6250)
   t65 = (v6263 >> 0x3c)
   t66 = (v6272 >> 0x20)
   t67 = (v6274 >> (zext<64>(extract<7:0>(v6265)) & 0x3f))
   t68 = (v6281 ^ v6259)
   t69 = (v6288 * v6250)
   t70 = (v6295 ^ v3479)
   t71 = (v6389 + v6341)
   t72 = (v6550 - v6172)
   t73 = (v6579 + v6560)
   t74 = (v6829 * v4206)
   t75 = (v6831 + v5827)
   t76 = (v6843 + v5452)
   t77 = (v6853 + v5443)
   t78 = (v6915 + v6907)
   t79 = (v7018 & 0xffffffffffff0000)
   t80 = (v7020 - v6992)
   t81 = (v7027 + v7052)
   t82 = (v7818 * v7820)
   t83 = (v7820 + v7810)
   t84 = (v7834 + v7810)
   t85 = (v7822 + v7810)
   t86 = (v8117 - v8083)
   t87 = (v8169 + v8167)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2054)
  t103 = extract<55:48>(v2054)
  t104 = extract<47:40>(v2054)
  t105 = extract<39:32>(v2054)
  t106 = extract<31:24>(v2054)
  t107 = extract<23:16>(v2054)
  t108 = extract<15:8>(v2054)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2056)
  t117 = extract<55:48>(v2056)
  t118 = extract<47:40>(v2056)
  t119 = extract<39:32>(v2056)
  t120 = extract<31:24>(v2056)
  t121 = extract<23:16>(v2056)
  t122 = extract<15:8>(v2056)
  t123 = extract<63:56>(v2051)
  t124 = extract<55:48>(v2051)
  t125 = extract<47:40>(v2051)
  t126 = extract<39:32>(v2051)
  t127 = extract<31:24>(v2051)
  t128 = extract<23:16>(v2051)
  t129 = extract<15:8>(v2051)
  t130 = extract<63:56>(v2053)
  t131 = extract<55:48>(v2053)
  t132 = extract<47:40>(v2053)
  t133 = extract<39:32>(v2053)
  t134 = extract<31:24>(v2053)
  t135 = extract<23:16>(v2053)
  t136 = extract<15:8>(v2053)
  t137 = extract<63:56>(v2055)
  t138 = extract<55:48>(v2055)
  t139 = extract<47:40>(v2055)
  t140 = extract<39:32>(v2055)
  t141 = extract<31:24>(v2055)
  t142 = extract<23:16>(v2055)
  t143 = extract<15:8>(v2055)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v2403)
  t152 = extract<55:48>(v2403)
  t153 = extract<47:40>(v2403)
  t154 = extract<39:32>(v2403)
  t155 = extract<31:24>(v2403)
  t156 = extract<23:16>(v2403)
  t157 = extract<15:8>(v2403)
  t158 = extract<63:56>(v2059)
  t159 = extract<55:48>(v2059)
  t160 = extract<47:40>(v2059)
  t161 = extract<39:32>(v2059)
  t162 = extract<31:24>(v2059)
  t163 = extract<23:16>(v2059)
  t164 = extract<15:8>(v2059)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<63:56>(v2792)
  t173 = extract<55:48>(v2792)
  t174 = extract<47:40>(v2792)
  t175 = extract<39:32>(v2792)
  t176 = extract<31:24>(v2792)
  t177 = extract<23:16>(v2792)
  t178 = extract<15:8>(v2792)
  t179 = extract<63:56>(v2990)
  t180 = extract<55:48>(v2990)
  t181 = extract<47:40>(v2990)
  t182 = extract<39:32>(v2990)
  t183 = extract<31:24>(v2990)
  t184 = extract<23:16>(v2990)
  t185 = extract<15:8>(v2990)
  t186 = extract<63:56>(v3394)
  t187 = extract<55:48>(v3394)
  t188 = extract<47:40>(v3394)
  t189 = extract<39:32>(v3394)
  t190 = extract<31:24>(v3394)
  t191 = extract<23:16>(v3394)
  t192 = extract<15:8>(v3394)
  t193 = extract<63:56>(v3479)
  t194 = extract<55:48>(v3479)
  t195 = extract<47:40>(v3479)
  t196 = extract<39:32>(v3479)
  t197 = extract<31:24>(v3479)
  t198 = extract<23:16>(v3479)
  t199 = extract<15:8>(v3479)
  t200 = extract<63:56>(v4165)
  t201 = extract<55:48>(v4165)
  t202 = extract<47:40>(v4165)
  t203 = extract<39:32>(v4165)
  t204 = extract<31:24>(v4165)
  t205 = extract<23:16>(v4165)
  t206 = extract<15:8>(v4165)
  t207 = extract<63:56>(v4193)
  t208 = extract<55:48>(v4193)
  t209 = extract<47:40>(v4193)
  t210 = extract<39:32>(v4193)
  t211 = extract<31:24>(v4193)
  t212 = extract<23:16>(v4193)
  t213 = extract<15:8>(v4193)
  t214 = extract<63:56>(v4206)
  t215 = extract<55:48>(v4206)
  t216 = extract<47:40>(v4206)
  t217 = extract<39:32>(v4206)
  t218 = extract<31:24>(v4206)
  t219 = extract<23:16>(v4206)
  t220 = extract<15:8>(v4206)
  t221 = extract<63:56>(v4234)
  t222 = extract<55:48>(v4234)
  t223 = extract<47:40>(v4234)
  t224 = extract<39:32>(v4234)
  t225 = extract<31:24>(v4234)
  t226 = extract<23:16>(v4234)
  t227 = extract<15:8>(v4234)
  t228 = extract<63:56>(v4247)
  t229 = extract<55:48>(v4247)
  t230 = extract<47:40>(v4247)
  t231 = extract<39:32>(v4247)
  t232 = extract<31:24>(v4247)
  t233 = extract<23:16>(v4247)
  t234 = extract<15:8>(v4247)
  t235 = extract<63:56>(v4275)
  t236 = extract<55:48>(v4275)
  t237 = extract<47:40>(v4275)
  t238 = extract<39:32>(v4275)
  t239 = extract<31:24>(v4275)
  t240 = extract<23:16>(v4275)
  t241 = extract<15:8>(v4275)
  t242 = extract<63:56>(v4288)
  t243 = extract<55:48>(v4288)
  t244 = extract<47:40>(v4288)
  t245 = extract<39:32>(v4288)
  t246 = extract<31:24>(v4288)
  t247 = extract<23:16>(v4288)
  t248 = extract<15:8>(v4288)
  t249 = extract<63:56>(v4260)
  t250 = extract<55:48>(v4260)
  t251 = extract<47:40>(v4260)
  t252 = extract<39:32>(v4260)
  t253 = extract<31:24>(v4260)
  t254 = extract<23:16>(v4260)
  t255 = extract<15:8>(v4260)
  t256 = extract<63:56>(v5452)
  t257 = extract<55:48>(v5452)
  t258 = extract<47:40>(v5452)
  t259 = extract<39:32>(v5452)
  t260 = extract<31:24>(v5452)
  t261 = extract<23:16>(v5452)
  t262 = extract<15:8>(v5452)
  t263 = extract<63:56>(v5553)
  t264 = extract<55:48>(v5553)
  t265 = extract<47:40>(v5553)
  t266 = extract<39:32>(v5553)
  t267 = extract<31:24>(v5553)
  t268 = extract<23:16>(v5553)
  t269 = extract<15:8>(v5553)
  t270 = extract<63:56>(v5808)
  t271 = extract<55:48>(v5808)
  t272 = extract<47:40>(v5808)
  t273 = extract<39:32>(v5808)
  t274 = extract<31:24>(v5808)
  t275 = extract<23:16>(v5808)
  t276 = extract<15:8>(v5808)
  t277 = extract<63:56>(v5827)
  t278 = extract<55:48>(v5827)
  t279 = extract<47:40>(v5827)
  t280 = extract<39:32>(v5827)
  t281 = extract<31:24>(v5827)
  t282 = extract<23:16>(v5827)
  t283 = extract<15:8>(v5827)
  t284 = extract<63:56>(v5846)
  t285 = extract<55:48>(v5846)
  t286 = extract<47:40>(v5846)
  t287 = extract<39:32>(v5846)
  t288 = extract<31:24>(v5846)
  t289 = extract<23:16>(v5846)
  t290 = extract<15:8>(v5846)
  t291 = extract<63:56>(v6231)
  t292 = extract<55:48>(v6231)
  t293 = extract<47:40>(v6231)
  t294 = extract<39:32>(v6231)
  t295 = extract<31:24>(v6231)
  t296 = extract<23:16>(v6231)
  t297 = extract<15:8>(v6231)
  t298 = extract<63:56>(v6299)
  t299 = extract<55:48>(v6299)
  t300 = extract<47:40>(v6299)
  t301 = extract<39:32>(v6299)
  t302 = extract<31:24>(v6299)
  t303 = extract<23:16>(v6299)
  t304 = extract<15:8>(v6299)
  t305 = extract<63:56>(v6929)
  t306 = extract<55:48>(v6929)
  t307 = extract<47:40>(v6929)
  t308 = extract<39:32>(v6929)
  t309 = extract<31:24>(v6929)
  t310 = extract<23:16>(v6929)
  t311 = extract<15:8>(v6929)
  t312 = extract<63:56>(v7094)
  t313 = extract<55:48>(v7094)
  t314 = extract<47:40>(v7094)
  t315 = extract<39:32>(v7094)
  t316 = extract<31:24>(v7094)
  t317 = extract<23:16>(v7094)
  t318 = extract<15:8>(v7094)
  t319 = extract<63:56>(v7579)
  t320 = extract<55:48>(v7579)
  t321 = extract<47:40>(v7579)
  t322 = extract<39:32>(v7579)
  t323 = extract<31:24>(v7579)
  t324 = extract<23:16>(v7579)
  t325 = extract<15:8>(v7579)
  t326 = extract<63:56>(v7759)
  t327 = extract<55:48>(v7759)
  t328 = extract<47:40>(v7759)
  t329 = extract<39:32>(v7759)
  t330 = extract<31:24>(v7759)
  t331 = extract<23:16>(v7759)
  t332 = extract<15:8>(v7759)
  t333 = extract<63:56>(v7778)
  t334 = extract<55:48>(v7778)
  t335 = extract<47:40>(v7778)
  t336 = extract<39:32>(v7778)
  t337 = extract<31:24>(v7778)
  t338 = extract<23:16>(v7778)
  t339 = extract<15:8>(v7778)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f41254: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401c2ae2: mov rbp, rsp
    rbp = v2770;

    // 0x1401c2aec: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1401c2afb: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1401c2b10: add rcx, rax
    rcx = t1;

    // 0x1401c2b1a: sub rax, rcx
    rax = t2;

    // 0x1401c2b27: add rsi, rax
    rsi = t3;

    // 0x1401c2b55: mov rdi, rax
    rdi = v2891;

    // 0x1401c2b5c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1401c2b90: or rax, rdi
    rax = v2955;

    // 0x1401c2b97: imul rsi, rax
    rsi = v2836;

    // 0x1401c2b9b: add rsi, rcx
    rsi = t4;

    // 0x1401c2bc2: mov rax, r8
    rax = v2906;

    // 0x1401c2bc5: mov r9, r8
    r9 = v2906;

    // 0x1401c2bc8: xor r9, rdi
    r9 = v3039;

    // 0x1401c2bcf: mov rcx, r9
    rcx = v3052;

    // 0x1401c2bd6: mov r8, r9
    r8 = v3052;

    // 0x1401c2bed: mov r10, rax
    r10 = v3041;

    // 0x1401c2bf0: mov rdx, rax
    rdx = v3041;

    // 0x1401c2bf3: xor r10, r9
    r10 = v3088;

    // 0x1401c2bfa: mov rcx, r10
    rcx = v3101;

    // 0x1401c2c01: mov rax, r10
    rax = v3101;

    // 0x1401c2c3e: mov r9, rdx
    r9 = v3092;

    // 0x1401c2c45: xor r9, r8
    r9 = v3192;

    // 0x1401c2c4c: mov rcx, r9
    rcx = v3214;

    // 0x1401c2c53: mov r10, r9
    r10 = v3214;

    // 0x1401c2c8d: mov r10, rdx
    r10 = v3092;

    // 0x1401c2c90: xor r10, r9
    r10 = v3301;

    // 0x1401c2c97: mov rcx, r10
    rcx = v3312;

    // 0x1401c2c9e: mov r11, r10
    r11 = v3312;

    // 0x1401c2cca: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1401c2cdc: mov r11, rax
    r11 = v3388;

    // 0x1401c2cdf: mov rdx, rax
    rdx = v3388;

    // 0x1401c2ce2: xor r11, r10
    r11 = t5;

    // 0x1401c2ce5: imul r11, r10
    r11 = t6;

    // 0x1401c2ce9: mov rcx, r11
    rcx = v3403;

    // 0x1401c2cec: shr rcx, 0x3c
    rcx = t7;

    // 0x1401c2cf0: mov rax, r11
    rax = v3403;

    // 0x1401c2cf3: shr rax, 0x20
    rax = t8;

    // 0x1401c2cf7: shr rax, cl
    rax = t9;

    // 0x1401c2d04: mov r14, rdx
    r14 = v3394;

    // 0x1401c2d07: xor r14, rbx
    r14 = t10;

    // 0x1401c2d0a: imul r14, rbx
    r14 = t11;

    // 0x1401c2d0e: mov rcx, r14
    rcx = v3443;

    // 0x1401c2d11: shr rcx, 0x3c
    rcx = t12;

    // 0x1401c2d15: mov r15, r14
    r15 = v3443;

    // 0x1401c2d18: shr r15, 0x20
    r15 = t13;

    // 0x1401c2d1c: shr r15, cl
    r15 = t14;

    // 0x1401c2d1f: xor rax, r11
    rax = t15;

    // 0x1401c2d22: imul rax, r10
    rax = t16;

    // 0x1401c2d26: xor r15, r14
    r15 = t17;

    // 0x1401c2d29: imul r15, rbx
    r15 = t18;

    // 0x1401c2d2d: xor r15, rax
    r15 = t19;

    // 0x1401c2d3a: xor r10, r15
    r10 = t20;

    // 0x1401c2d4b: mov rbx, rdx
    rbx = v3394;

    // 0x1401c2d4e: xor rbx, r11
    rbx = t21;

    // 0x1401c2d51: imul rbx, r11
    rbx = t22;

    // 0x1401c2d55: mov rcx, rbx
    rcx = v3532;

    // 0x1401c2d58: shr rcx, 0x3c
    rcx = t23;

    // 0x1401c2d5c: mov r14, rbx
    r14 = v3532;

    // 0x1401c2d5f: shr r14, 0x20
    r14 = t24;

    // 0x1401c2d63: shr r14, cl
    r14 = t25;

    // 0x1401c2d66: xor r14, rbx
    r14 = t26;

    // 0x1401c2d69: imul r14, r11
    r14 = t27;

    // 0x1401c2d6d: xor r14, rax
    r14 = t28;

    // 0x1401c2d81: xor r11, r14
    r11 = t29;

    // 0x1401c2d8e: mov r14, rdx
    r14 = v3394;

    // 0x1401c2d91: xor r14, rbx
    r14 = t30;

    // 0x1401c2d94: imul r14, rbx
    r14 = t31;

    // 0x1401c2d98: mov rcx, r14
    rcx = v3610;

    // 0x1401c2d9b: shr rcx, 0x3c
    rcx = t32;

    // 0x1401c2d9f: mov r15, r14
    r15 = v3610;

    // 0x1401c2da2: shr r15, 0x20
    r15 = t33;

    // 0x1401c2da6: shr r15, cl
    r15 = t34;

    // 0x1401c2da9: or r11, r10
    r11 = t35;

    // 0x1401c2dac: xor r15, r14
    r15 = t36;

    // 0x1401c2daf: imul r15, rbx
    r15 = t37;

    // 0x1401c2db3: xor r15, rax
    r15 = t38;

    // 0x1401c2dc0: xor rcx, r15
    rcx = t39;

    // 0x1401c2dc3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2891;

    // 0x1401c2dce: or rcx, r11
    rcx = t40;

    // 0x1401c2dd1: sete dil
    rdi = t41;

    // 0x1401c2de4: mov r11, rax
    r11 = v3700;

    // 0x1401c2dee: mov rcx, r11
    rcx = v3713;

    // 0x1401c2df5: mov rdx, r11
    rdx = v3713;

    // 0x1401c2e10: mov r11, rax
    r11 = v3700;

    // 0x1401c2e1a: mov rcx, r11
    rcx = v3764;

    // 0x1401c2e21: mov r14, r11
    r14 = v3764;

    // 0x1401c2e4c: mov r15, rax
    r15 = v3700;

    // 0x1401c2e5d: mov rcx, r15
    rcx = v3842;

    // 0x1401c2e64: mov r11, r15
    r11 = v3842;

    // 0x1401c2e89: mov r15, rax
    r15 = v3700;

    // 0x1401c2e93: mov rcx, r15
    rcx = v3911;

    // 0x1401c2e9a: mov rax, r12
    rax = v2673;

    // 0x1401c2e9d: mov r12, r15
    r12 = v3911;

    // 0x1401c2ece: mov rdx, rdi
    rdx = v3698;

    // 0x1401c2eda: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3026;

    // 0x1401c2eee: or r9, qword ptr [rbp - 0x18]
    r9 = v3386;

    // 0x1401c2f0a: mov rdi, r14
    rdi = v4046;

    // 0x1401c2f0d: or rdi, rcx
    rdi = v4064;

    // 0x1401c2f17: or r8, qword ptr [rbp - 0x38]
    r8 = v4039;

    // 0x1401c2f22: or r8, rcx
    r8 = v4097;

    // 0x1401c2f25: or r8, rdi
    r8 = v4117;

    // 0x1401c2f28: or r8, rdx
    r8 = v4124;

    // 0x1401c2f35: imul rcx, r8
    rcx = v4138;

    // 0x1401c2f4d: imul rdi, qword ptr [rax + 0x158]
    rdi = v2059;

    // 0x1401c2f5c: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1401c2f66: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1401c2f6e: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1401c2f79: mov r15, qword ptr [rax + 0xa8]
    r15 = v2315;

    // 0x1401c2f80: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1401c2f8e: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1401c2f9c: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1401c2faa: mov r11, qword ptr [rax + 0x120]
    r11 = v2057;

    // 0x1401c2fbf: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1401c2fcd: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1401c2fe5: mov rax, qword ptr [rbp - 0x68]
    rax = v2990;

    // 0x1401c3001: mov rcx, r12
    rcx = v4316;

    // 0x1401c3004: sub rcx, r11
    rcx = t42;

    // 0x1401c3007: mov rdi, rcx
    rdi = v4320;

    // 0x1401c300a: sub rdi, rsi
    rdi = t43;

    // 0x1401c3017: add r8, rdi
    r8 = t44;

    // 0x1401c301a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2968;

    // 0x1401c301e: imul r8, r10
    r8 = v4340;

    // 0x1401c3022: add rsi, r11
    rsi = t45;

    // 0x1401c302c: add rsi, r8
    rsi = t46;

    // 0x1401c303e: mov r9, rax
    r9 = v4390;

    // 0x1401c30b5: sub rcx, r14
    rcx = t47;

    // 0x1401c30c2: add rsi, rcx
    rsi = t48;

    // 0x1401c30c5: imul rsi, r10
    rsi = v4590;

    // 0x1401c30c9: add r14, r11
    r14 = t49;

    // 0x1401c30cc: add r14, rsi
    r14 = t50;

    // 0x1401c30cf: mov r10, r15
    r10 = v4219;

    // 0x1401c30d9: mov rcx, r15
    rcx = v4219;

    // 0x1401c30dc: mov rax, r12
    rax = v4316;

    // 0x1401c3189: add r12, rcx
    r12 = v4764;

    // 0x1401c318c: mov rcx, rax
    rcx = v4633;

    // 0x1401c31b7: sub rax, rdx
    rax = v4851;

    // 0x1401c31ca: add r12, rdx
    r12 = v4877;

    // 0x1401c31cd: mov r10, qword ptr [rbp - 0x20]
    r10 = v3026;

    // 0x1401c31d5: add r12, rcx
    r12 = v4885;

    // 0x1401c31e2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3092;

    // 0x1401c31e9: mov rcx, rsi
    rcx = v4909;

    // 0x1401c31fa: mov rax, rcx
    rax = v4920;

    // 0x1401c3200: mov r9, rax
    r9 = v4931;

    // 0x1401c3203: mov r8, rdx
    r8 = v4932;

    // 0x1401c3210: mov rax, rdi
    rax = v4911;

    // 0x1401c322f: mov rdi, r10
    rdi = v4893;

    // 0x1401c325c: mov r10, qword ptr [rbp - 0x10]
    r10 = v4743;

    // 0x1401c3268: add rax, r9
    rax = v4936;

    // 0x1401c3285: mov r10, rax
    r10 = v5045;

    // 0x1401c328b: add r10, r10
    r10 = v5074;

    // 0x1401c328e: lea rcx, [rax + r8]
    rcx = v5070;

    // 0x1401c3292: mov r9, rcx
    r9 = v5089;

    // 0x1401c3295: sub rcx, r10
    rcx = v5089;

    // 0x1401c329e: mov r10, rax
    r10 = v5045;

    // 0x1401c32ec: mov r11, rax
    r11 = v5193;

    // 0x1401c331a: mov rax, qword ptr [rbp - 0x98]
    rax = v4221;

    // 0x1401c333e: mov r9, qword ptr [rbp - 0x28]
    r9 = v2925;

    // 0x1401c3346: sub rdx, rcx
    rdx = v5327;

    // 0x1401c335a: add rcx, r10
    rcx = v5263;

    // 0x1401c335d: add rax, rcx
    rax = v5363;

    // 0x1401c3360: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3281;

    // 0x1401c336f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5030;

    // 0x1401c3373: mov rsi, qword ptr [rcx + r11]
    rsi = v5020;

    // 0x1401c3398: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4206;

    // 0x1401c339f: sub r8, rdi
    r8 = t51;

    // 0x1401c33a9: mov r13, rdi
    r13 = v5443;

    // 0x1401c33bd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2955;

    // 0x1401c33c1: or rcx, rdi
    rcx = v5504;

    // 0x1401c33c8: or r10, qword ptr [rbp - 0x18]
    r10 = v4104;

    // 0x1401c33d0: or r10, rcx
    r10 = v5506;

    // 0x1401c33dd: lea rcx, [r8 + r14]
    rcx = t52;

    // 0x1401c33e1: imul r10, rcx
    r10 = v5551;

    // 0x1401c33f6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3092;

    // 0x1401c33fa: mov r8, rbx
    r8 = v5570;

    // 0x1401c33fd: xor r8, rdi
    r8 = v5568;

    // 0x1401c3404: mov rcx, r8
    rcx = v5581;

    // 0x1401c340b: mov rdx, r8
    rdx = v5581;

    // 0x1401c341f: mov r11, rbx
    r11 = v5570;

    // 0x1401c3422: mov r15, rbx
    r15 = v5570;

    // 0x1401c3425: xor r11, r9
    r11 = v5610;

    // 0x1401c342c: mov rcx, r11
    rcx = v5623;

    // 0x1401c3433: mov rbx, r11
    rbx = v5623;

    // 0x1401c3455: mov r9, r15
    r9 = v5614;

    // 0x1401c3458: xor r9, r8
    r9 = v5674;

    // 0x1401c345f: mov rcx, r9
    rcx = v5685;

    // 0x1401c3466: mov rdi, r9
    rdi = v5685;

    // 0x1401c3484: mov r9, r15
    r9 = v5614;

    // 0x1401c3487: xor r9, r8
    r9 = v5732;

    // 0x1401c348e: mov rcx, r9
    rcx = v5743;

    // 0x1401c3495: mov r11, r9
    r11 = v5743;

    // 0x1401c34c3: sub r14, r10
    r14 = t53;

    // 0x1401c34cd: sub r14, r13
    r14 = t54;

    // 0x1401c34d7: add rsi, r14
    rsi = t55;

    // 0x1401c3509: mov r11, r15
    r11 = v5614;

    // 0x1401c350c: mov r10, r15
    r10 = v5614;

    // 0x1401c350f: xor r11, r9
    r11 = v5909;

    // 0x1401c3516: mov rcx, r11
    rcx = v5922;

    // 0x1401c351d: mov r15, r11
    r15 = v5922;

    // 0x1401c354d: mov r9, r10
    r9 = v5913;

    // 0x1401c3550: xor r9, rdx
    r9 = v5988;

    // 0x1401c3557: mov rcx, r9
    rcx = v5999;

    // 0x1401c355e: mov r11, r9
    r11 = v5999;

    // 0x1401c3590: mov rax, qword ptr [rbp - 0x28]
    rax = v2925;

    // 0x1401c3594: mov r13, qword ptr [rbp - 0x78]
    r13 = v2805;

    // 0x1401c35af: sub rax, rdi
    rax = v6116;

    // 0x1401c35b6: add rax, rdi
    rax = v6088;

    // 0x1401c35b9: mov rcx, r11
    rcx = v6070;

    // 0x1401c35bc: sub rcx, rax
    rcx = v6138;

    // 0x1401c35d1: add rbx, rax
    rbx = v6130;

    // 0x1401c35e1: mov r14, r13
    r14 = v6094;

    // 0x1401c35f1: mov rcx, rax
    rcx = v6183;

    // 0x1401c35fe: mov rax, qword ptr [rbp - 0x40]
    rax = v4193;

    // 0x1401c3602: imul r13, rax
    r13 = t56;

    // 0x1401c3610: imul rsi, rax
    rsi = t57;

    // 0x1401c3614: lea r10, [rcx + rax]
    r10 = t58;

    // 0x1401c3618: add r13, rcx
    r13 = t59;

    // 0x1401c361b: add rsi, rcx
    rsi = t60;

    // 0x1401c361e: mov rax, qword ptr [rbp - 0xc0]
    rax = v4247;

    // 0x1401c3625: lea r8, [rcx + rax]
    r8 = t61;

    // 0x1401c3629: mov r9, qword ptr [rbp - 0x70]
    r9 = v3394;

    // 0x1401c362d: add rcx, r9
    rcx = t62;

    // 0x1401c363e: xor r9, rdi
    r9 = t63;

    // 0x1401c3641: imul r9, rdi
    r9 = t64;

    // 0x1401c3645: mov rcx, r9
    rcx = v6259;

    // 0x1401c3648: shr rcx, 0x3c
    rcx = t65;

    // 0x1401c364c: mov rax, r9
    rax = v6259;

    // 0x1401c364f: shr rax, 0x20
    rax = t66;

    // 0x1401c3653: shr rax, cl
    rax = t67;

    // 0x1401c3656: xor rax, r9
    rax = t68;

    // 0x1401c3659: imul rax, rdi
    rax = t69;

    // 0x1401c365d: xor rax, qword ptr [rbp - 0x150]
    rax = t70;

    // 0x1401c3672: sub rdi, rbx
    rdi = v6317;

    // 0x1401c367a: mov r9, rax
    r9 = v6299;

    // 0x1401c367d: sub r9, rbx
    r9 = v6331;

    // 0x1401c3680: sub r9, rdi
    r9 = v6333;

    // 0x1401c368d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3700;

    // 0x1401c369b: mov rcx, rdx
    rcx = v6360;

    // 0x1401c36a2: mov rax, rdx
    rax = v6360;

    // 0x1401c36b6: add rcx, r9
    rcx = t71;

    // 0x1401c36c7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3987;

    // 0x1401c36d6: add r9, rbx
    r9 = v6162;

    // 0x1401c36d9: sub rax, rbx
    rax = v6410;

    // 0x1401c36dc: sub rax, rdi
    rax = v6433;

    // 0x1401c36df: sub rax, rcx
    rax = v6441;

    // 0x1401c36ec: sub rcx, r9
    rcx = v6457;

    // 0x1401c36ef: mov r15, qword ptr [rbp - 0x88]
    r15 = v4064;

    // 0x1401c36fa: sub rax, rcx
    rax = v6449;

    // 0x1401c370a: add r9, qword ptr [rbp - 0xc8]
    r9 = v4180;

    // 0x1401c3711: add r9, rcx
    r9 = v6491;

    // 0x1401c3721: mov r11, qword ptr [rbp - 0x90]
    r11 = v4046;

    // 0x1401c372c: add rax, rdi
    rax = v6509;

    // 0x1401c3733: mov rax, r10
    rax = v6207;

    // 0x1401c373b: mov rbx, r12
    rbx = v6172;

    // 0x1401c373e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4260;

    // 0x1401c3745: sub rdi, r12
    rdi = t72;

    // 0x1401c3748: sub rdi, rax
    rdi = v6552;

    // 0x1401c3765: add r9, rdi
    r9 = t73;

    // 0x1401c3768: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6103;

    // 0x1401c3773: sub r13, rax
    r13 = v6209;

    // 0x1401c3776: sub rsi, rax
    rsi = v6217;

    // 0x1401c3779: sub r8, rax
    r8 = v6227;

    // 0x1401c3780: sub r13, r9
    r13 = v6601;

    // 0x1401c3783: sub rsi, r9
    rsi = v6609;

    // 0x1401c3786: sub r8, r9
    r8 = v6617;

    // 0x1401c3796: sub r10, rdi
    r10 = v6207;

    // 0x1401c3799: mov rax, r10
    rax = v6661;

    // 0x1401c379c: mov r14, qword ptr [rbp - 0x10]
    r14 = v5408;

    // 0x1401c37a4: sub r13, rax
    r13 = v6627;

    // 0x1401c37a7: sub rsi, rax
    rsi = v6635;

    // 0x1401c37aa: sub r8, rax
    r8 = v6643;

    // 0x1401c37ad: sub r10, rax
    r10 = v6661;

    // 0x1401c37b0: add rdi, rcx
    rdi = v6653;

    // 0x1401c37b3: add rdi, rax
    rdi = v6709;

    // 0x1401c37b6: mov r9, qword ptr [rbp - 0x18]
    r9 = v4104;

    // 0x1401c37be: sub rsi, r13
    rsi = v6685;

    // 0x1401c37c1: sub r8, r13
    r8 = v6693;

    // 0x1401c37c4: sub r10, r13
    r10 = v6701;

    // 0x1401c37c7: add rdi, r13
    rdi = v6717;

    // 0x1401c37ce: mov rbx, rdx
    rbx = v6417;

    // 0x1401c37d1: sub r8, rsi
    r8 = v6739;

    // 0x1401c37d4: sub r10, rsi
    r10 = v6747;

    // 0x1401c37d7: add rdi, rsi
    rdi = v6755;

    // 0x1401c37da: mov rdx, r15
    rdx = v6467;

    // 0x1401c37e1: sub r10, r8
    r10 = v6777;

    // 0x1401c37e4: add rdi, r8
    rdi = v6785;

    // 0x1401c37e7: mov r13, r11
    r13 = v6517;

    // 0x1401c37ee: add rdi, r10
    rdi = v6807;

    // 0x1401c37fb: imul rax, qword ptr [rbp - 0xb0]
    rax = t74;

    // 0x1401c3803: add rax, qword ptr [rbp - 0xe0]
    rax = t75;

    // 0x1401c380a: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5808;

    // 0x1401c3811: add r15, qword ptr [rbp - 0x108]
    r15 = t76;

    // 0x1401c3818: mov r10, qword ptr [rbp - 0x100]
    r10 = v5553;

    // 0x1401c381f: add r10, qword ptr [rbp - 0xf0]
    r10 = t77;

    // 0x1401c3826: mov rsi, rbx
    rsi = v6767;

    // 0x1401c382d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5846;

    // 0x1401c3834: sub r8, rax
    r8 = v6869;

    // 0x1401c3837: sub r15, rax
    r15 = v6845;

    // 0x1401c383a: add r10, rax
    r10 = v6855;

    // 0x1401c3841: sub r15, r8
    r15 = v6879;

    // 0x1401c3844: add r10, r8
    r10 = v6887;

    // 0x1401c3851: add r11, r10
    r11 = t78;

    // 0x1401c3858: add r11, r15
    r11 = v6917;

    // 0x1401c385b: mov r10, r12
    r10 = v6595;

    // 0x1401c385e: mov rbx, r12
    rbx = v6595;

    // 0x1401c3861: or rbx, r9
    rbx = v6725;

    // 0x1401c3864: mov r8, qword ptr [rbp - 0x20]
    r8 = v6041;

    // 0x1401c3868: or rbx, r8
    rbx = v6948;

    // 0x1401c386b: mov rdx, rsi
    rdx = v6863;

    // 0x1401c386e: or rbx, rsi
    rbx = v6863;

    // 0x1401c3871: or rbx, qword ptr [rbp - 0xb8]
    rbx = v4079;

    // 0x1401c3878: or rbx, r14
    rbx = v6671;

    // 0x1401c3880: add rbx, rcx
    rbx = v6653;

    // 0x1401c3883: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4234;

    // 0x1401c38aa: add rax, rsi
    rax = v6992;

    // 0x1401c38ad: mov rdx, rsi
    rdx = v6992;

    // 0x1401c38b0: and rdx, 0xffffffffffff0000
    rdx = t79;

    // 0x1401c38b7: sub rdx, rsi
    rdx = t80;

    // 0x1401c38ba: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x1401c38cd: add rdx, rsi
    rdx = t81;

    // 0x1401c38d0: add rdx, rcx
    rdx = v7054;

    // 0x1401c38db: add rax, rdx
    rax = v7010;

    // 0x1401c38de: sub rcx, rdx
    rcx = v7006;

    // 0x1401c38e5: add rcx, rax
    rcx = v7074;

    // 0x1401c38e8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3092;

    // 0x1401c38ec: mov rax, rdx
    rax = v7102;

    // 0x1401c38ef: mov r12, qword ptr [rbp - 0x110]
    r12 = v5263;

    // 0x1401c38f9: mov r14, rax
    r14 = v7108;

    // 0x1401c3900: add r12, r14
    r12 = v7106;

    // 0x1401c3917: mov r15, qword ptr [rbp - 0x148]
    r15 = v3924;

    // 0x1401c391e: mov r9, qword ptr [rbp - 0x28]
    r9 = v6523;

    // 0x1401c3958: mov r11, r10
    r11 = v6937;

    // 0x1401c397a: mov r9, rdx
    r9 = v7102;

    // 0x1401c3991: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5195;

    // 0x1401c399b: lea r10, [r12 + rsi]
    r10 = v7122;

    // 0x1401c399f: sub rdi, rsi
    rdi = v7277;

    // 0x1401c39a2: sub r8, rsi
    r8 = v7293;

    // 0x1401c39a5: sub rcx, rsi
    rcx = v7307;

    // 0x1401c39a8: sub rbx, rsi
    rbx = v7317;

    // 0x1401c39ab: add rsi, r14
    rsi = v7118;

    // 0x1401c39ae: sub rax, rsi
    rax = v7108;

    // 0x1401c39b1: mov r12, qword ptr [rbp - 0x10]
    r12 = v5408;

    // 0x1401c39b9: add r10, rdi
    r10 = v7325;

    // 0x1401c39bc: sub r8, rdi
    r8 = v7335;

    // 0x1401c39bf: sub rcx, rdi
    rcx = v7343;

    // 0x1401c39c2: sub rbx, rdi
    rbx = v7351;

    // 0x1401c39c5: sub rax, rdi
    rax = v7367;

    // 0x1401c39c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4104;

    // 0x1401c39d0: add r10, r8
    r10 = v7381;

    // 0x1401c39d3: sub rcx, r8
    rcx = v7397;

    // 0x1401c39d6: mov rdx, rbx
    rdx = v7405;

    // 0x1401c39d9: sub rdx, r8
    rdx = v7443;

    // 0x1401c39dc: sub rax, r8
    rax = v7413;

    // 0x1401c39df: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3987;

    // 0x1401c39ea: add r10, rcx
    r10 = v7427;

    // 0x1401c39ed: sub rdx, rcx
    rdx = v7445;

    // 0x1401c39f0: sub rax, rcx
    rax = v7453;

    // 0x1401c39f3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4064;

    // 0x1401c39fe: add r10, rdx
    r10 = v7467;

    // 0x1401c3a01: sub rax, rdx
    rax = v7483;

    // 0x1401c3a0c: add rax, r10
    rax = v7497;

    // 0x1401c3a16: mov rax, qword ptr [rbp - 0x180]
    rax = v2861;

    // 0x1401c3a1d: or rax, qword ptr [rbp - 0x48]
    rax = v7536;

    // 0x1401c3a21: or rax, r13
    rax = v7538;

    // 0x1401c3a24: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4079;

    // 0x1401c3a2b: or rax, rsi
    rax = v7545;

    // 0x1401c3a2e: mov rcx, rax
    rcx = v7554;

    // 0x1401c3a3b: imul rax, rcx
    rax = v7563;

    // 0x1401c3a4c: imul rcx, qword ptr [rbp - 0x188]
    rcx = v2792;

    // 0x1401c3a65: mov r8, qword ptr [rbp - 0x98]
    r8 = v4221;

    // 0x1401c3a70: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4262;

    // 0x1401c3a77: sub rax, rdx
    rax = v7598;

    // 0x1401c3a87: mov r10, rdi
    r10 = v7421;

    // 0x1401c3a9c: sub rax, rdx
    rax = v7630;

    // 0x1401c3a9f: mov rdi, rdx
    rdi = v7602;

    // 0x1401c3aa2: sub rax, rcx
    rax = v7634;

    // 0x1401c3ab6: add rdx, rcx
    rdx = v7624;

    // 0x1401c3ab9: add rdi, rdx
    rdi = v7666;

    // 0x1401c3ac3: add rdx, rdi
    rdx = v7674;

    // 0x1401c3acd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5506;

    // 0x1401c3ad1: or rcx, r10
    rcx = v7713;

    // 0x1401c3ad4: or rcx, r13
    rcx = v7715;

    // 0x1401c3ad7: or rcx, rsi
    rcx = v7722;

    // 0x1401c3add: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4275;

    // 0x1401c3ae4: sub rdx, rax
    rdx = v7738;

    // 0x1401c3ae7: or rcx, r12
    rcx = v7729;

    // 0x1401c3aea: imul rcx, rdx
    rcx = v7740;

    // 0x1401c3aee: add rcx, rax
    rcx = v7755;

    // 0x1401c3af8: mov rax, qword ptr [rbp - 0x170]
    rax = v4165;

    // 0x1401c3b32: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4288;

    // 0x1401c3b39: imul rsi, rdx
    rsi = t82;

    // 0x1401c3b3d: add rdx, rcx
    rdx = t83;

    // 0x1401c3b40: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4247;

    // 0x1401c3b47: add r9, rcx
    r9 = t84;

    // 0x1401c3b4a: add rsi, rcx
    rsi = t85;

    // 0x1401c3b57: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6041;

    // 0x1401c3b71: sub r9, rcx
    r9 = v7836;

    // 0x1401c3b78: sub rsi, rcx
    rsi = v7844;

    // 0x1401c3b7b: mov r12, qword ptr [rbp - 0x30]
    r12 = v5000;

    // 0x1401c3b82: sub r12, rcx
    r12 = v7892;

    // 0x1401c3b85: add rcx, r9
    rcx = v7878;

    // 0x1401c3b88: sub rsi, r9
    rsi = v7882;

    // 0x1401c3b8b: sub r12, r9
    r12 = v7900;

    // 0x1401c3b8e: sub rdx, rcx
    rdx = v7826;

    // 0x1401c3b91: mov rax, qword ptr [rbp - 0x60]
    rax = v5524;

    // 0x1401c3b99: sub rsi, rax
    rsi = v7916;

    // 0x1401c3ba0: sub r12, rax
    r12 = v7924;

    // 0x1401c3ba3: sub r12, rsi
    r12 = v7958;

    // 0x1401c3bb3: add r10, rcx
    r10 = v7800;

    // 0x1401c3bb6: sub rdx, rax
    rdx = v7932;

    // 0x1401c3bb9: add r10, rax
    r10 = v7984;

    // 0x1401c3bbc: sub rdx, rsi
    rdx = v7992;

    // 0x1401c3bbf: add r10, rsi
    r10 = v8000;

    // 0x1401c3bc6: sub rdx, r9
    rdx = v8008;

    // 0x1401c3bc9: add r10, r9
    r10 = v8016;

    // 0x1401c3bd9: mov r12, qword ptr [rbp - 0x90]
    r12 = v4046;

    // 0x1401c3be4: add rcx, rdx
    rcx = v8046;

    // 0x1401c3bee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5865;

    // 0x1401c3bf2: mov r14, qword ptr [rbp - 0x98]
    r14 = v4221;

    // 0x1401c3bfc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6070;

    // 0x1401c3c10: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5408;

    // 0x1401c3c18: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6299;

    // 0x1401c3c1c: sub rdx, rcx
    rdx = t86;

    // 0x1401c3c1f: add rcx, rax
    rcx = v8083;

    // 0x1401c3c22: sub rdx, rax
    rdx = v8119;

    // 0x1401c3c32: mov r10, qword ptr [rbp - 0x18]
    r10 = v4104;

    // 0x1401c3c3a: sub rdx, rax
    rdx = v8135;

    // 0x1401c3c3d: mov r9, rdx
    r9 = v8159;

    // 0x1401c3c4a: add rdx, r9
    rdx = t87;

    // 0x1401c3c54: add rcx, rax
    rcx = v8179;

    // 0x1401c3c68: add rax, rdx
    rax = v8197;

    // 0x1401c3c7c: add rax, r8
    rax = v8228;

    // 0x1401c3c83: sub r8, rax
    r8 = v7862;

    // 0x1401c3c90: add rcx, r8
    rcx = v8250;

    // 0x1401c3c97: sub r8, rcx
    r8 = v8242;

    // 0x1401c3ca4: add rdx, r8
    rdx = v8272;

    // 0x1401c3cab: sub r8, rdx
    r8 = v8264;

    // 0x1401c3cb8: add rsi, r8
    rsi = v8294;

    // 0x1401c3cbf: sub r8, rsi
    r8 = v8286;

    // 0x1401c3ccc: add r9, r8
    r9 = v8316;

    // 0x1401c3cd3: sub r8, r9
    r8 = v8308;

    // 0x1401c3ce0: add r10, r8
    r10 = v8338;

    // 0x1401c3ce7: add rdi, r14
    rdi = v8081;

    // 0x1401c3cea: add rdi, rax
    rdi = v8352;

    // 0x1401c3ced: add rdi, rcx
    rdi = v8360;

    // 0x1401c3cf0: add rdi, rdx
    rdi = v8368;

    // 0x1401c3cf3: add rdi, rsi
    rdi = v8376;

    // 0x1401c3cf6: add rdi, r9
    rdi = v8384;

    // 0x1401c3cf9: add rdi, r10
    rdi = v8392;

    // 0x1401c3d0d: mov r12, r15
    r12 = v7157;

    // 0x1401c3d17: pop rbp
    rbp = v2057;

    // 0x140445c71: mov rsp, r12
    rsp = v8426;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6821;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6929;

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
    rsi = v6984;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7094;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7517;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7579;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7694;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7759;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7778;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8060;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140445c81: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t88;
    *(uint8_t*)0x7fff001fee4e = t89;
    *(uint8_t*)0x7fff001fee4d = t90;
    *(uint8_t*)0x7fff001fee4c = t91;
    *(uint8_t*)0x7fff001fee4b = t92;
    *(uint8_t*)0x7fff001fee4a = t93;
    *(uint8_t*)0x7fff001fee49 = t94;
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
    *(uint8_t*)0x7fff001fee77 = t95;
    *(uint8_t*)0x7fff001fee76 = t96;
    *(uint8_t*)0x7fff001fee75 = t97;
    *(uint8_t*)0x7fff001fee74 = t98;
    *(uint8_t*)0x7fff001fee73 = t99;
    *(uint8_t*)0x7fff001fee72 = t100;
    *(uint8_t*)0x7fff001fee71 = t101;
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
    *(uint8_t*)0x7fff001fee97 = t102;
    *(uint8_t*)0x7fff001fee96 = t103;
    *(uint8_t*)0x7fff001fee95 = t104;
    *(uint8_t*)0x7fff001fee94 = t105;
    *(uint8_t*)0x7fff001fee93 = t106;
    *(uint8_t*)0x7fff001fee92 = t107;
    *(uint8_t*)0x7fff001fee91 = t108;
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
    *(uint8_t*)0x7fff001feecf = t109;
    *(uint8_t*)0x7fff001feece = t110;
    *(uint8_t*)0x7fff001feecd = t111;
    *(uint8_t*)0x7fff001feecc = t112;
    *(uint8_t*)0x7fff001feecb = t113;
    *(uint8_t*)0x7fff001feeca = t114;
    *(uint8_t*)0x7fff001feec9 = t115;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t116;
    *(uint8_t*)0x7fff001fee26 = t117;
    *(uint8_t*)0x7fff001fee25 = t118;
    *(uint8_t*)0x7fff001fee24 = t119;
    *(uint8_t*)0x7fff001fee23 = t120;
    *(uint8_t*)0x7fff001fee22 = t121;
    *(uint8_t*)0x7fff001fee21 = t122;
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
    *(uint8_t*)0x7fff001fef2f = t123;
    *(uint8_t*)0x7fff001fef2e = t124;
    *(uint8_t*)0x7fff001fef2d = t125;
    *(uint8_t*)0x7fff001fef2c = t126;
    *(uint8_t*)0x7fff001fef2b = t127;
    *(uint8_t*)0x7fff001fef2a = t128;
    *(uint8_t*)0x7fff001fef29 = t129;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t130;
    *(uint8_t*)0x7fff001fef3e = t131;
    *(uint8_t*)0x7fff001fef3d = t132;
    *(uint8_t*)0x7fff001fef3c = t133;
    *(uint8_t*)0x7fff001fef3b = t134;
    *(uint8_t*)0x7fff001fef3a = t135;
    *(uint8_t*)0x7fff001fef39 = t136;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t137;
    *(uint8_t*)0x7fff001fef46 = t138;
    *(uint8_t*)0x7fff001fef45 = t139;
    *(uint8_t*)0x7fff001fef44 = t140;
    *(uint8_t*)0x7fff001fef43 = t141;
    *(uint8_t*)0x7fff001fef42 = t142;
    *(uint8_t*)0x7fff001fef41 = t143;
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
    *(uint8_t*)0x7fff001fef67 = t144;
    *(uint8_t*)0x7fff001fef66 = t145;
    *(uint8_t*)0x7fff001fef65 = t146;
    *(uint8_t*)0x7fff001fef64 = t147;
    *(uint8_t*)0x7fff001fef63 = t148;
    *(uint8_t*)0x7fff001fef62 = t149;
    *(uint8_t*)0x7fff001fef61 = t150;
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
    *(uint8_t*)0x7fff001fef97 = t151;
    *(uint8_t*)0x7fff001fef96 = t152;
    *(uint8_t*)0x7fff001fef95 = t153;
    *(uint8_t*)0x7fff001fef94 = t154;
    *(uint8_t*)0x7fff001fef93 = t155;
    *(uint8_t*)0x7fff001fef92 = t156;
    *(uint8_t*)0x7fff001fef91 = t157;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t158;
    *(uint8_t*)0x7fff001fef9e = t159;
    *(uint8_t*)0x7fff001fef9d = t160;
    *(uint8_t*)0x7fff001fef9c = t161;
    *(uint8_t*)0x7fff001fef9b = t162;
    *(uint8_t*)0x7fff001fef9a = t163;
    *(uint8_t*)0x7fff001fef99 = t164;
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
    *(uint8_t*)0x7fff001fefb7 = t165;
    *(uint8_t*)0x7fff001fefb6 = t166;
    *(uint8_t*)0x7fff001fefb5 = t167;
    *(uint8_t*)0x7fff001fefb4 = t168;
    *(uint8_t*)0x7fff001fefb3 = t169;
    *(uint8_t*)0x7fff001fefb2 = t170;
    *(uint8_t*)0x7fff001fefb1 = t171;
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

    // 0x140437b5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f41265: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f41276: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401c2ae1: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401c2af4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t172;
    *(uint8_t*)0x7fff001fecae = t173;
    *(uint8_t*)0x7fff001fecad = t174;
    *(uint8_t*)0x7fff001fecac = t175;
    *(uint8_t*)0x7fff001fecab = t176;
    *(uint8_t*)0x7fff001fecaa = t177;
    *(uint8_t*)0x7fff001feca9 = t178;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x1401c2b36: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6690930a3247f47;

    // 0x1401c2b3c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2861;

    // 0x1401c2b4f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb6690930a3247f48;

    // 0x1401c2b58: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2891;

    // 0x1401c2b70: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe235fb32d1f03fe0;

    // 0x1401c2b76: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x1401c2b86: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe235fb32d1f03fdf;

    // 0x1401c2b8c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x1401c2b93: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2968;

    // 0x1401c2b9e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t179;
    *(uint8_t*)0x7fff001fedce = t180;
    *(uint8_t*)0x7fff001fedcd = t181;
    *(uint8_t*)0x7fff001fedcc = t182;
    *(uint8_t*)0x7fff001fedcb = t183;
    *(uint8_t*)0x7fff001fedca = t184;
    *(uint8_t*)0x7fff001fedc9 = t185;
    *(uint64_t*)0x7fff001fedc8 = v2990;

    // 0x1401c2bae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4a12867525f831fe;

    // 0x1401c2bb4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3026;

    // 0x1401c2c28: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3161;

    // 0x1401c2c30: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3179;

    // 0x1401c2c41: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3092;

    // 0x1401c2c67: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3141;

    // 0x1401c2c7b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3281;

    // 0x1401c2cc2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3368;

    // 0x1401c2d47: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t186;
    *(uint8_t*)0x7fff001fedc6 = t187;
    *(uint8_t*)0x7fff001fedc5 = t188;
    *(uint8_t*)0x7fff001fedc4 = t189;
    *(uint8_t*)0x7fff001fedc3 = t190;
    *(uint8_t*)0x7fff001fedc2 = t191;
    *(uint8_t*)0x7fff001fedc1 = t192;
    *(uint64_t*)0x7fff001fedc0 = v3394;

    // 0x1401c2d70: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t193;
    *(uint8_t*)0x7fff001fece6 = t194;
    *(uint8_t*)0x7fff001fece5 = t195;
    *(uint8_t*)0x7fff001fece4 = t196;
    *(uint8_t*)0x7fff001fece3 = t197;
    *(uint8_t*)0x7fff001fece2 = t198;
    *(uint8_t*)0x7fff001fece1 = t199;
    *(uint64_t*)0x7fff001fece0 = v3479;

    // 0x1401c2e4f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3700;

    // 0x1401c2e75: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xb8;
    *(uint8_t*)0x7fff001fed0e = 0x8e;
    *(uint8_t*)0x7fff001fed0d = 0xf4;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0x82;
    *(uint8_t*)0x7fff001fed09 = 0xf8;
    *(uint64_t*)0x7fff001fed08 = v3749;

    // 0x1401c2ed3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3987;

    // 0x1401c2ef8: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4046;

    // 0x1401c2f03: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4064;

    // 0x1401c2f10: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4079;

    // 0x1401c2f1e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4104;

    // 0x1401c2f46: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v3924;

    // 0x1401c2f55: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t200;
    *(uint8_t*)0x7fff001fecc6 = t201;
    *(uint8_t*)0x7fff001fecc5 = t202;
    *(uint8_t*)0x7fff001fecc4 = t203;
    *(uint8_t*)0x7fff001fecc3 = t204;
    *(uint8_t*)0x7fff001fecc2 = t205;
    *(uint8_t*)0x7fff001fecc1 = t206;
    *(uint64_t*)0x7fff001fecc0 = v4165;

    // 0x1401c2f5f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x3;
    *(uint8_t*)0x7fff001fed6e = 0x65;
    *(uint8_t*)0x7fff001fed6d = 0xd8;
    *(uint8_t*)0x7fff001fed6c = 0x17;
    *(uint8_t*)0x7fff001fed6b = 0x81;
    *(uint8_t*)0x7fff001fed6a = 0xd8;
    *(uint8_t*)0x7fff001fed69 = 0x37;
    *(uint64_t*)0x7fff001fed68 = v4180;

    // 0x1401c2f6a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t207;
    *(uint8_t*)0x7fff001fedf6 = t208;
    *(uint8_t*)0x7fff001fedf5 = t209;
    *(uint8_t*)0x7fff001fedf4 = t210;
    *(uint8_t*)0x7fff001fedf3 = t211;
    *(uint8_t*)0x7fff001fedf2 = t212;
    *(uint8_t*)0x7fff001fedf1 = t213;
    *(uint64_t*)0x7fff001fedf0 = v4193;

    // 0x1401c2f72: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t214;
    *(uint8_t*)0x7fff001fed86 = t215;
    *(uint8_t*)0x7fff001fed85 = t216;
    *(uint8_t*)0x7fff001fed84 = t217;
    *(uint8_t*)0x7fff001fed83 = t218;
    *(uint8_t*)0x7fff001fed82 = t219;
    *(uint8_t*)0x7fff001fed81 = t220;
    *(uint64_t*)0x7fff001fed80 = v4206;

    // 0x1401c2f87: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v4221;

    // 0x1401c2f95: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t221;
    *(uint8_t*)0x7fff001fecf6 = t222;
    *(uint8_t*)0x7fff001fecf5 = t223;
    *(uint8_t*)0x7fff001fecf4 = t224;
    *(uint8_t*)0x7fff001fecf3 = t225;
    *(uint8_t*)0x7fff001fecf2 = t226;
    *(uint8_t*)0x7fff001fecf1 = t227;
    *(uint64_t*)0x7fff001fecf0 = v4234;

    // 0x1401c2fa3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t228;
    *(uint8_t*)0x7fff001fed76 = t229;
    *(uint8_t*)0x7fff001fed75 = t230;
    *(uint8_t*)0x7fff001fed74 = t231;
    *(uint8_t*)0x7fff001fed73 = t232;
    *(uint8_t*)0x7fff001fed72 = t233;
    *(uint8_t*)0x7fff001fed71 = t234;
    *(uint64_t*)0x7fff001fed70 = v4247;

    // 0x1401c2fb8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4262;

    // 0x1401c2fc6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t235;
    *(uint8_t*)0x7fff001fecce = t236;
    *(uint8_t*)0x7fff001feccd = t237;
    *(uint8_t*)0x7fff001feccc = t238;
    *(uint8_t*)0x7fff001feccb = t239;
    *(uint8_t*)0x7fff001fecca = t240;
    *(uint8_t*)0x7fff001fecc9 = t241;
    *(uint64_t*)0x7fff001fecc8 = v4275;

    // 0x1401c2fd4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t242;
    *(uint8_t*)0x7fff001fecbe = t243;
    *(uint8_t*)0x7fff001fecbd = t244;
    *(uint8_t*)0x7fff001fecbc = t245;
    *(uint8_t*)0x7fff001fecbb = t246;
    *(uint8_t*)0x7fff001fecba = t247;
    *(uint8_t*)0x7fff001fecb9 = t248;
    *(uint64_t*)0x7fff001fecb8 = v4288;

    // 0x1401c3025: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t249;
    *(uint8_t*)0x7fff001fed16 = t250;
    *(uint8_t*)0x7fff001fed15 = t251;
    *(uint8_t*)0x7fff001fed14 = t252;
    *(uint8_t*)0x7fff001fed13 = t253;
    *(uint8_t*)0x7fff001fed12 = t254;
    *(uint8_t*)0x7fff001fed11 = t255;
    *(uint64_t*)0x7fff001fed10 = v4260;

    // 0x1401c3036: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1401c3041: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4390;

    // 0x1401c3062: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1401c3074: cmp al, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c3081: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1401c3086: cmp r8b, 0x17
    *(bytes<0>*)<sym> = 0xf1;

    // 0x1401c3098: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xe6;

    // 0x1401c30d2: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v4219;

    // 0x1401c3156: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4743;

    // 0x1401c324b: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xf5;
    *(uint8_t*)0x7fff001fee06 = 0x61;
    *(uint8_t*)0x7fff001fee05 = 0xd7;
    *(uint8_t*)0x7fff001fee04 = 0xee;
    *(uint8_t*)0x7fff001fee03 = 0xe1;
    *(uint8_t*)0x7fff001fee02 = 0xc4;
    *(uint8_t*)0x7fff001fee01 = 0x8c;
    *(uint64_t*)0x7fff001fee00 = v5000;

    // 0x1401c3264: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5030;

    // 0x1401c3277: mov dword ptr [rcx + r14], r8d
    *(uint32_t*)0x7fff001fed60 = 0x1ab6f812;

    // 0x1401c32c3: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c32cb: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c32d9: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x1a;
    *(uint8_t*)0x7fff001fed1a = 0xb6;
    *(uint8_t*)0x7fff001fed19 = 0xf8;
    *(uint64_t*)0x7fff001fed18 = v5195;

    // 0x1401c32e0: mov qword ptr [r15 + rax], r8
    *(uint64_t*)0x7fff001fed60 = v5195;

    // 0x1401c32e8: mov qword ptr [r11 + rax], rsi
    *(uint8_t*)0x7fff001fed67 = 0xbd;
    *(uint8_t*)0x7fff001fed66 = 0xc7;
    *(uint8_t*)0x7fff001fed65 = 0xbf;
    *(uint8_t*)0x7fff001fed64 = 0x14;
    *(uint8_t*)0x7fff001fed63 = 0x23;
    *(uint8_t*)0x7fff001fed62 = 0x9f;
    *(uint8_t*)0x7fff001fed61 = 0x55;
    *(uint64_t*)0x7fff001fed60 = v5020;

    // 0x1401c3324: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x15;
    *(uint8_t*)0x7fff001fed26 = 0xd8;
    *(uint8_t*)0x7fff001fed25 = 0xb7;
    *(uint8_t*)0x7fff001fed24 = 0x1a;
    *(uint8_t*)0x7fff001fed23 = 0x5f;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0x18;
    *(uint64_t*)0x7fff001fed20 = v5263;

    // 0x1401c337e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5408;

    // 0x1401c3382: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x3c;
    *(uint8_t*)0x7fff001fedbe = 0x9;
    *(uint8_t*)0x7fff001fedbd = 0x8e;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x4e;
    *(uint8_t*)0x7fff001fedba = 0x2a;
    *(uint8_t*)0x7fff001fedb9 = 0x5c;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1401c33a2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t256;
    *(uint8_t*)0x7fff001fed2e = t257;
    *(uint8_t*)0x7fff001fed2d = t258;
    *(uint8_t*)0x7fff001fed2c = t259;
    *(uint8_t*)0x7fff001fed2b = t260;
    *(uint8_t*)0x7fff001fed2a = t261;
    *(uint8_t*)0x7fff001fed29 = t262;
    *(uint64_t*)0x7fff001fed28 = v5452;

    // 0x1401c33ac: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0xec;
    *(uint8_t*)0x7fff001fed45 = 0x8;
    *(uint8_t*)0x7fff001fed44 = 0xd7;
    *(uint8_t*)0x7fff001fed43 = 0xb;
    *(uint8_t*)0x7fff001fed42 = 0x71;
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint64_t*)0x7fff001fed40 = v5443;

    // 0x1401c33b9: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5486;

    // 0x1401c33c4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5506;

    // 0x1401c33cc: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5524;

    // 0x1401c33e5: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t263;
    *(uint8_t*)0x7fff001fed36 = t264;
    *(uint8_t*)0x7fff001fed35 = t265;
    *(uint8_t*)0x7fff001fed34 = t266;
    *(uint8_t*)0x7fff001fed33 = t267;
    *(uint8_t*)0x7fff001fed32 = t268;
    *(uint8_t*)0x7fff001fed31 = t269;
    *(uint64_t*)0x7fff001fed30 = v5553;

    // 0x1401c34c6: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t270;
    *(uint8_t*)0x7fff001fed4e = t271;
    *(uint8_t*)0x7fff001fed4d = t272;
    *(uint8_t*)0x7fff001fed4c = t273;
    *(uint8_t*)0x7fff001fed4b = t274;
    *(uint8_t*)0x7fff001fed4a = t275;
    *(uint8_t*)0x7fff001fed49 = t276;
    *(uint64_t*)0x7fff001fed48 = v5808;

    // 0x1401c34d0: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t277;
    *(uint8_t*)0x7fff001fed56 = t278;
    *(uint8_t*)0x7fff001fed55 = t279;
    *(uint8_t*)0x7fff001fed54 = t280;
    *(uint8_t*)0x7fff001fed53 = t281;
    *(uint8_t*)0x7fff001fed52 = t282;
    *(uint8_t*)0x7fff001fed51 = t283;
    *(uint64_t*)0x7fff001fed50 = v5827;

    // 0x1401c34da: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t284;
    *(uint8_t*)0x7fff001fed3e = t285;
    *(uint8_t*)0x7fff001fed3d = t286;
    *(uint8_t*)0x7fff001fed3c = t287;
    *(uint8_t*)0x7fff001fed3b = t288;
    *(uint8_t*)0x7fff001fed3a = t289;
    *(uint8_t*)0x7fff001fed39 = t290;
    *(uint64_t*)0x7fff001fed38 = v5846;

    // 0x1401c34e4: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xf0;
    *(uint8_t*)0x7fff001fede6 = 0xc4;
    *(uint8_t*)0x7fff001fede5 = 0xa9;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0xb;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v5865;

    // 0x1401c353d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a6374a93b9771e;

    // 0x1401c3572: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x15;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0xb7;
    *(uint8_t*)0x7fff001ff00c = 0x1a;
    *(uint8_t*)0x7fff001ff00b = 0x5f;
    *(uint8_t*)0x7fff001ff00a = 0x8b;
    *(uint8_t*)0x7fff001ff009 = 0x18;
    *(uint64_t*)0x7fff001ff008 = v5371;

    // 0x1401c3579: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6041;

    // 0x1401c3588: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xe5;
    *(uint8_t*)0x7fff001fedde = 0x36;
    *(uint8_t*)0x7fff001feddd = 0x55;
    *(uint8_t*)0x7fff001feddc = 0x97;
    *(uint8_t*)0x7fff001feddb = 0xc;
    *(uint8_t*)0x7fff001fedda = 0x2b;
    *(uint8_t*)0x7fff001fedd9 = 0x41;
    *(uint64_t*)0x7fff001fedd8 = v6070;

    // 0x1401c359e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6103;

    // 0x1401c3630: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t291;
    *(uint8_t*)0x7fff001fedf6 = t292;
    *(uint8_t*)0x7fff001fedf5 = t293;
    *(uint8_t*)0x7fff001fedf4 = t294;
    *(uint8_t*)0x7fff001fedf3 = t295;
    *(uint8_t*)0x7fff001fedf2 = t296;
    *(uint8_t*)0x7fff001fedf1 = t297;
    *(uint64_t*)0x7fff001fedf0 = v6231;

    // 0x1401c3664: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t298;
    *(uint8_t*)0x7fff001fedc6 = t299;
    *(uint8_t*)0x7fff001fedc5 = t300;
    *(uint8_t*)0x7fff001fedc4 = t301;
    *(uint8_t*)0x7fff001fedc3 = t302;
    *(uint8_t*)0x7fff001fedc2 = t303;
    *(uint8_t*)0x7fff001fedc1 = t304;
    *(uint64_t*)0x7fff001fedc0 = v6299;

    // 0x1401c372f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x3c;
    *(uint8_t*)0x7fff001fee0e = 0xa8;
    *(uint8_t*)0x7fff001fee0d = 0x9b;
    *(uint8_t*)0x7fff001fee0c = 0x25;
    *(uint8_t*)0x7fff001fee0b = 0xd1;
    *(uint8_t*)0x7fff001fee0a = 0xfe;
    *(uint8_t*)0x7fff001fee09 = 0xa1;
    *(uint64_t*)0x7fff001fee08 = v6523;

    // 0x1401c3910: cmp dword ptr [rbp - 0x138], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401c3922: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = 0x3c;
    *(uint8_t*)0x7fff001fee46 = 0xa8;
    *(uint8_t*)0x7fff001fee45 = 0x9b;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xd1;
    *(uint8_t*)0x7fff001fee42 = 0xfe;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v7159;

    // 0x1401c3925: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6821;

    // 0x1401c3929: mov qword ptr [r15 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
    *(uint64_t*)0x7fff001fee70 = v6929;

    // 0x1401c392d: mov qword ptr [r15 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6984;

    // 0x1401c3938: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v7094;

    // 0x1401c3a0f: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x15;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0xb7;
    *(uint8_t*)0x7fff001fef34 = 0x1a;
    *(uint8_t*)0x7fff001fef33 = 0x5f;
    *(uint8_t*)0x7fff001fef32 = 0x8b;
    *(uint8_t*)0x7fff001fef31 = 0x18;
    *(uint64_t*)0x7fff001fef30 = v7517;

    // 0x1401c3a54: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
    *(uint64_t*)0x7fff001fef40 = v7579;

    // 0x1401c3ac6: mov qword ptr [r15 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7694;

    // 0x1401c3af1: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t326;
    *(uint8_t*)0x7fff001fef96 = t327;
    *(uint8_t*)0x7fff001fef95 = t328;
    *(uint8_t*)0x7fff001fef94 = t329;
    *(uint8_t*)0x7fff001fef93 = t330;
    *(uint8_t*)0x7fff001fef92 = t331;
    *(uint8_t*)0x7fff001fef91 = t332;
    *(uint64_t*)0x7fff001fef90 = v7759;

    // 0x1401c3aff: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t333;
    *(uint8_t*)0x7fff001fef9e = t334;
    *(uint8_t*)0x7fff001fef9d = t335;
    *(uint8_t*)0x7fff001fef9c = t336;
    *(uint8_t*)0x7fff001fef9b = t337;
    *(uint8_t*)0x7fff001fef9a = t338;
    *(uint8_t*)0x7fff001fef99 = t339;
    *(uint64_t*)0x7fff001fef98 = v7778;

    // 0x1401c3be7: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8060;

    // 0x1401c3c6b: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x3f;
    *(uint8_t*)0x7fff001fefde = 0x21;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0xbf;
    *(uint8_t*)0x7fff001fefdb = 0x30;
    *(uint8_t*)0x7fff001fefda = 0x85;
    *(uint8_t*)0x7fff001fefd9 = 0x69;
    *(uint64_t*)0x7fff001fefd8 = v8209;

    // 0x140445c74: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x140445c79;

    // 0x140445c81: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x140445c85;

    // 0x15d8b71a5f8b2eab: add byte ptr [rax], al
    *(uint8_t*)0x15d8b71a5f8b1865 = 0x34;
```
