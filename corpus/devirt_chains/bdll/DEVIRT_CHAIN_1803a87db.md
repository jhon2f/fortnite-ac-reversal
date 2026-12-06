# Devirtualized pseudocode — chain bdll_1803a87db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a87db` |
| seed | `0x11b07b1a6e349c0e` |
| insns_emulated | `10000` |
| expected_insns | `1789` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47e0220` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1746 |
| raw mem_writes | 17690 |
| stmts after lifting | 19436 |
| constant-only writes before fold | 18385 |
| constant-only writes after fold  | 18385 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 17597 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47e0222
```

## CSE common sub-expressions

```
    t1 = (v2820 & v2818)
    t2 = (0x8 + v2792)
    t3 = (v2792 >> 0x25)
    t4 = (v2829 & v2818)
    t5 = zext<?>(v2864)
    t6 = (v2865 << 0x25)
    t7 = (v2849 - v2880)
    t8 = (v2882 + v2873)
    t9 = (v3378 - v3327)
   t10 = (v3327 + v2880)
   t11 = (v3564 + 0xc)
   t12 = (v3566 & v3574)
   t13 = zext<?>(v3593)
   t14 = (v3594 << 0x25)
   t15 = (v3602 | v3576)
   t16 = (v3879 - v3616)
   t17 = (v4489 - v4491)
   t18 = (v5346 + 0x10)
   t19 = (v5348 & v5356)
   t20 = zext<?>(v5377)
   t21 = (v5378 << 0x25)
   t22 = (v5386 | v5373)
   t23 = (v9151 ^ v9147)
   t24 = (v9153 * v9147)
   t25 = (v9164 >> 0x3c)
   t26 = (v9173 >> 0x20)
   t27 = (v9175 >> (zext<64>(extract<7:0>(v9166)) & 0x3f))
   t28 = (v9182 ^ v9160)
   t29 = (v9199 * v9147)
   t30 = (v9212 ^ v9210)
   t31 = (v9214 * v9210)
   t32 = (v9225 >> 0x3c)
   t33 = (v9234 >> 0x20)
   t34 = (v9236 >> (zext<64>(extract<7:0>(v9227)) & 0x3f))
   t35 = (v9243 ^ v9221)
   t36 = (v9250 * v9210)
   t37 = (v9206 ^ v9257)
   t38 = concat(0x0, ((v9351 == 1) ? 0x1 : 0x0))
   t39 = (v9357 ^ v9355)
   t40 = (v9359 * v9355)
   t41 = (v9370 >> 0x3c)
   t42 = (v9379 >> 0x20)
   t43 = (v9381 >> (zext<64>(extract<7:0>(v9372)) & 0x3f))
   t44 = (v9388 ^ v9366)
   t45 = (v9395 * v9355)
   t46 = (v9402 ^ v9257)
   t47 = concat(0x5a652980994fc8, ((v9421 == 1) ? 0x1 : 0x0))
   t48 = (v9431 ^ v9433)
   t49 = (v9435 * v9433)
   t50 = (v9446 >> 0x3c)
   t51 = (v9455 >> 0x20)
   t52 = (v9457 >> (zext<64>(extract<7:0>(v9448)) & 0x3f))
   t53 = (v9464 ^ v9442)
   t54 = (v9494 * v9433)
   t55 = zext<?>(v9505)
   t56 = concat(extract<63:8>(v9506), (((v9351 == 1) ? 0x1 : 0x0) & ((v9421 == 1) ? 0x1 : 0x0)))
   t57 = zext<?>(v9515)
   t58 = concat(extract<63:8>(v9506), 0x0)
   t59 = (v9501 ^ v9257)
   t60 = concat(0x0, ((v9547 == 1) ? 0x1 : 0x0))
   t61 = (v9553 ^ v9551)
   t62 = (v9555 * v9551)
   t63 = (v9566 >> 0x3c)
   t64 = (v9575 >> 0x20)
   t65 = (v9577 >> (zext<64>(extract<7:0>(v9568)) & 0x3f))
   t66 = (v9584 ^ v9562)
   t67 = (v9591 * v9551)
   t68 = (v9598 ^ v9257)
   t69 = (v9620 - v8220)
   t70 = (v9622 - v8379)
   t71 = (v9670 + v9662)
   t72 = concat(0x0, (((v9547 == 1) ? 0x1 : 0x0) & ((v9421 == 1) ? 0x1 : 0x0)))
   t73 = (v10546 - v10511)
   t74 = (v10556 + v10530)
   t75 = -(v10618)
   t76 = (v10604 - v10638)
   t77 = (v10674 - v10618)
   t78 = (v10694 - v10745)
   t79 = (v10710 - v10745)
   t80 = (v10862 + v10745)
   t81 = (v10956 + v3523)
   t82 = (v10958 + v10952)
   t83 = zext<?>(v11312)
   t84 = zext<?>(v11315)
   t85 = (v11323 >> 0x17)
   t86 = concat(0x0, ((v11343 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v11351)
   t88 = (v11360 << 0x17)
   t89 = (v11316 | v11362)
   t90 = (v11325 >> 0x2e)
   t91 = concat(0x0, ((v11395 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v11399)
   t93 = zext<?>(v11407)
   t94 = (v11416 & v11369)
   t95 = (v11408 << 0x2e)
   t96 = (v11418 | v11425)
   t97 = (v11439 + v11432)
   t98 = (v11457 + v11455)
   t99 = (v11477 + v11475)
  t100 = extract<63:56>(v2059)
  t101 = extract<55:48>(v2059)
  t102 = extract<47:40>(v2059)
  t103 = extract<39:32>(v2059)
  t104 = extract<31:24>(v2059)
  t105 = extract<23:16>(v2059)
  t106 = extract<15:8>(v2059)
  t107 = extract<63:56>(v2050)
  t108 = extract<55:48>(v2050)
  t109 = extract<47:40>(v2050)
  t110 = extract<39:32>(v2050)
  t111 = extract<31:24>(v2050)
  t112 = extract<23:16>(v2050)
  t113 = extract<15:8>(v2050)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2048)
  t122 = extract<55:48>(v2048)
  t123 = extract<47:40>(v2048)
  t124 = extract<39:32>(v2048)
  t125 = extract<31:24>(v2048)
  t126 = extract<23:16>(v2048)
  t127 = extract<15:8>(v2048)
  t128 = extract<63:56>(v2049)
  t129 = extract<55:48>(v2049)
  t130 = extract<47:40>(v2049)
  t131 = extract<39:32>(v2049)
  t132 = extract<31:24>(v2049)
  t133 = extract<23:16>(v2049)
  t134 = extract<15:8>(v2049)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2054)
  t143 = extract<55:48>(v2054)
  t144 = extract<47:40>(v2054)
  t145 = extract<39:32>(v2054)
  t146 = extract<31:24>(v2054)
  t147 = extract<23:16>(v2054)
  t148 = extract<15:8>(v2054)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2247)
  t157 = extract<55:48>(v2247)
  t158 = extract<47:40>(v2247)
  t159 = extract<39:32>(v2247)
  t160 = extract<31:24>(v2247)
  t161 = extract<23:16>(v2247)
  t162 = extract<15:8>(v2247)
  t163 = extract<63:56>(v2058)
  t164 = extract<55:48>(v2058)
  t165 = extract<47:40>(v2058)
  t166 = extract<39:32>(v2058)
  t167 = extract<31:24>(v2058)
  t168 = extract<23:16>(v2058)
  t169 = extract<15:8>(v2058)
  t170 = extract<63:56>(v2053)
  t171 = extract<55:48>(v2053)
  t172 = extract<47:40>(v2053)
  t173 = extract<39:32>(v2053)
  t174 = extract<31:24>(v2053)
  t175 = extract<23:16>(v2053)
  t176 = extract<15:8>(v2053)
  t177 = extract<63:56>(v2057)
  t178 = extract<55:48>(v2057)
  t179 = extract<47:40>(v2057)
  t180 = extract<39:32>(v2057)
  t181 = extract<31:24>(v2057)
  t182 = extract<23:16>(v2057)
  t183 = extract<15:8>(v2057)
  t184 = extract<63:56>(v2792)
  t185 = extract<55:48>(v2792)
  t186 = extract<47:40>(v2792)
  t187 = extract<39:32>(v2792)
  t188 = extract<31:24>(v2792)
  t189 = extract<23:16>(v2792)
  t190 = extract<15:8>(v2792)
  t191 = extract<63:56>(v2831)
  t192 = extract<55:48>(v2831)
  t193 = extract<47:40>(v2831)
  t194 = extract<39:32>(v2831)
  t195 = extract<31:24>(v2831)
  t196 = extract<23:16>(v2831)
  t197 = extract<15:8>(v2831)
  t198 = (v2849 - 0x8)
  t199 = (extract<31:0>(v2831) + zext<?>(v2858))
  t200 = extract<63:56>(v3471)
  t201 = extract<55:48>(v3471)
  t202 = extract<47:40>(v3471)
  t203 = extract<39:32>(v3471)
  t204 = extract<31:24>(v3471)
  t205 = extract<23:16>(v3471)
  t206 = extract<15:8>(v3471)
  t207 = extract<63:56>(v3484)
  t208 = extract<55:48>(v3484)
  t209 = extract<47:40>(v3484)
  t210 = extract<39:32>(v3484)
  t211 = extract<31:24>(v3484)
  t212 = extract<23:16>(v3484)
  t213 = extract<15:8>(v3484)
  t214 = extract<63:56>(v3510)
  t215 = extract<55:48>(v3510)
  t216 = extract<47:40>(v3510)
  t217 = extract<39:32>(v3510)
  t218 = extract<31:24>(v3510)
  t219 = extract<23:16>(v3510)
  t220 = extract<15:8>(v3510)
  t221 = extract<63:56>(v3523)
  t222 = extract<55:48>(v3523)
  t223 = extract<47:40>(v3523)
  t224 = extract<39:32>(v3523)
  t225 = extract<31:24>(v3523)
  t226 = extract<23:16>(v3523)
  t227 = extract<15:8>(v3523)
  t228 = (v3576 - v2822)
  t229 = (extract<31:0>(v3591) + zext<?>(v3585))
  t230 = extract<63:56>(v3609)
  t231 = extract<55:48>(v3609)
  t232 = extract<47:40>(v3609)
  t233 = extract<39:32>(v3609)
  t234 = extract<31:24>(v3609)
  t235 = extract<23:16>(v3609)
  t236 = extract<15:8>(v3609)
  t237 = (v5358 - 0x10)
  t238 = (extract<31:0>(v5375) + zext<?>(v5367))
  t239 = extract<63:56>(v5393)
  t240 = extract<55:48>(v5393)
  t241 = extract<47:40>(v5393)
  t242 = extract<39:32>(v5393)
  t243 = extract<31:24>(v5393)
  t244 = extract<23:16>(v5393)
  t245 = extract<15:8>(v5393)
  t246 = extract<63:56>(v8590)
  t247 = extract<55:48>(v8590)
  t248 = extract<47:40>(v8590)
  t249 = extract<39:32>(v8590)
  t250 = extract<31:24>(v8590)
  t251 = extract<23:16>(v8590)
  t252 = extract<15:8>(v8590)
  t253 = (v9329 - v9336)
  t254 = (v9406 - v9413)
  t255 = extract<31:0>(v9353)
  t256 = extract<31:0>(v9429)
  t257 = (v9525 - v9532)
  t258 = extract<63:56>(v9602)
  t259 = extract<55:48>(v9602)
  t260 = extract<47:40>(v9602)
  t261 = extract<39:32>(v9602)
  t262 = extract<31:24>(v9602)
  t263 = extract<23:16>(v9602)
  t264 = extract<15:8>(v9602)
  t265 = extract<63:56>(v10916)
  t266 = extract<55:48>(v10916)
  t267 = extract<47:40>(v10916)
  t268 = extract<39:32>(v10916)
  t269 = extract<31:24>(v10916)
  t270 = extract<23:16>(v10916)
  t271 = extract<15:8>(v10916)
  t272 = extract<63:56>(v11032)
  t273 = extract<55:48>(v11032)
  t274 = extract<47:40>(v11032)
  t275 = extract<39:32>(v11032)
  t276 = extract<31:24>(v11032)
  t277 = extract<23:16>(v11032)
  t278 = extract<15:8>(v11032)
  t279 = extract<31:0>((0xc + v11310))
  t280 = (v11312 & 0x7fffff)
  t281 = (v11315 - 0xc)
  t282 = (extract<31:0>(v11327) + extract<31:0>(v11349))
  t283 = (v11351 & 0x7fffff)
  t284 = (extract<31:0>(v11397) & extract<31:0>(v11349))
  t285 = (v11399 + extract<31:0>(v11376))
  t286 = extract<63:56>(v11913)
  t287 = extract<55:48>(v11913)
  t288 = extract<47:40>(v11913)
  t289 = extract<39:32>(v11913)
  t290 = extract<31:24>(v11913)
  t291 = extract<23:16>(v11913)
  t292 = extract<15:8>(v11913)
  t293 = extract<63:56>(v11917)
  t294 = extract<55:48>(v11917)
  t295 = extract<47:40>(v11917)
  t296 = extract<39:32>(v11917)
  t297 = extract<31:24>(v11917)
  t298 = extract<23:16>(v11917)
  t299 = extract<15:8>(v11917)
  t300 = extract<63:56>(v11933)
  t301 = extract<55:48>(v11933)
  t302 = extract<47:40>(v11933)
  t303 = extract<39:32>(v11933)
  t304 = extract<31:24>(v11933)
  t305 = extract<23:16>(v11933)
  t306 = extract<15:8>(v11933)
  t307 = extract<63:56>(v11891)
  t308 = extract<55:48>(v11891)
  t309 = extract<47:40>(v11891)
  t310 = extract<39:32>(v11891)
  t311 = extract<31:24>(v11891)
  t312 = extract<23:16>(v11891)
  t313 = extract<15:8>(v11891)
  t314 = extract<63:56>(v11925)
  t315 = extract<55:48>(v11925)
  t316 = extract<47:40>(v11925)
  t317 = extract<39:32>(v11925)
  t318 = extract<31:24>(v11925)
  t319 = extract<23:16>(v11925)
  t320 = extract<15:8>(v11925)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ea020a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809adb63: mov rbp, rsp
    rbp = v2770;

    // 0x1809adb6d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1809adb76: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1809adb8f: mov rax, rcx
    rax = v2792;

    // 0x1809adb92: and rax, rdi
    rax = t1;

    // 0x1809adb95: lea rdx, [rcx + 8]
    rdx = t2;

    // 0x1809adb99: shr rcx, 0x25
    rcx = t3;

    // 0x1809adba1: and rdx, rdi
    rdx = t4;

    // 0x1809adba8: adc ecx, 0
    rcx = t5;

    // 0x1809adbab: shl rcx, 0x25
    rcx = t6;

    // 0x1809adbb6: sub rdx, rbx
    rdx = t7;

    // 0x1809adbb9: add rdx, rcx
    rdx = t8;

    // 0x1809adbc8: mov rdi, rcx
    rdi = v2898;

    // 0x1809adbcb: mov r11, rcx
    r11 = v2898;

    // 0x1809adbce: xor rdi, rsi
    rdi = v2900;

    // 0x1809adbd5: mov rcx, rdi
    rcx = v2913;

    // 0x1809adbdc: mov r14, rdi
    r14 = v2913;

    // 0x1809adbf0: mov r9, r11
    r9 = v2904;

    // 0x1809adbf3: xor r9, r8
    r9 = v2942;

    // 0x1809adbfa: mov rcx, r9
    rcx = v2953;

    // 0x1809adc01: mov r10, r9
    r10 = v2953;

    // 0x1809adc31: mov r10, rsi
    r10 = v3035;

    // 0x1809adc59: mov rdi, r11
    rdi = v2904;

    // 0x1809adc5c: xor rdi, rsi
    rdi = v3061;

    // 0x1809adc63: mov rcx, rdi
    rcx = v3083;

    // 0x1809adc6a: mov r8, rdi
    r8 = v3083;

    // 0x1809adc7e: mov r13, r14
    r13 = v2989;

    // 0x1809adc9a: mov r14, rsi
    r14 = v3167;

    // 0x1809adca8: mov r15, rdi
    r15 = v3182;

    // 0x1809adcbc: mov rdi, r11
    rdi = v2904;

    // 0x1809adcbf: xor rdi, rsi
    rdi = v3197;

    // 0x1809adcc6: mov rcx, rdi
    rcx = v3208;

    // 0x1809adccd: mov r8, rdi
    r8 = v3208;

    // 0x1809adcfa: mov r11, rdi
    r11 = v3281;

    // 0x1809add1f: imul rdx, rcx
    rdx = v2890;

    // 0x1809add23: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1809add60: sub rcx, rdx
    rcx = t9;

    // 0x1809add63: add rdx, rbx
    rdx = t10;

    // 0x1809add66: mov r15, rbx
    r15 = v2880;

    // 0x1809add6d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1809add78: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1809add9c: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1809adda8: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1809addb7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809addc3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1809addd2: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1809ade02: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x1809ade06: add rcx, 0xc
    rcx = t11;

    // 0x1809ade14: and rcx, rdx
    rcx = t12;

    // 0x1809ade1a: mov rax, qword ptr [rbp - 0x58]
    rax = v2831;

    // 0x1809ade1e: adc eax, 0
    rax = t13;

    // 0x1809ade21: shl rax, 0x25
    rax = t14;

    // 0x1809ade25: or rax, rcx
    rax = t15;

    // 0x1809ade28: mov r13, rax
    r13 = v3609;

    // 0x1809ade3c: mov rsi, rbx
    rsi = v3562;

    // 0x1809ade3f: xor rsi, rdx
    rsi = v3629;

    // 0x1809ade46: mov rcx, rsi
    rcx = v3640;

    // 0x1809ade4d: mov rax, rsi
    rax = v3640;

    // 0x1809ade61: mov r8, rbx
    r8 = v3562;

    // 0x1809ade64: xor r8, rdi
    r8 = v3669;

    // 0x1809ade6b: mov rcx, r8
    rcx = v3680;

    // 0x1809ade72: mov r9, r8
    r9 = v3680;

    // 0x1809adea4: mov rdi, rbx
    rdi = v3562;

    // 0x1809adea7: xor rdi, rsi
    rdi = v3747;

    // 0x1809adeae: mov rcx, rdi
    rcx = v3758;

    // 0x1809adeb5: mov r8, rdi
    r8 = v3758;

    // 0x1809adee0: mov rdi, rbx
    rdi = v3562;

    // 0x1809adee3: xor rdi, rsi
    rdi = v3814;

    // 0x1809adeea: mov rcx, rdi
    rcx = v3825;

    // 0x1809adef1: mov r8, rdi
    r8 = v3825;

    // 0x1809adef8: shr r8, cl
    r8 = v3840;

    // 0x1809adefb: or r9, rdx
    r9 = v3740;

    // 0x1809adf08: mov rax, r15
    rax = v3413;

    // 0x1809adf0b: sub rax, r13
    rax = t16;

    // 0x1809adf0e: mov r13, r10
    r13 = v3037;

    // 0x1809adf11: or r13, r11
    r13 = v3283;

    // 0x1809adf14: or r13, r14
    r13 = v3169;

    // 0x1809adf34: or rcx, r9
    rcx = v3854;

    // 0x1809adf44: mov rsi, rbx
    rsi = v3562;

    // 0x1809adf47: xor rsi, rdi
    rsi = v3954;

    // 0x1809adf4e: mov rcx, rsi
    rcx = v3965;

    // 0x1809adf55: mov r8, rsi
    r8 = v3965;

    // 0x1809adf6c: mov r11, rbx
    r11 = v3562;

    // 0x1809adf6f: xor r11, r10
    r11 = v4001;

    // 0x1809adf76: mov rcx, r11
    rcx = v4012;

    // 0x1809adf7d: mov rsi, r11
    rsi = v4012;

    // 0x1809adfb5: mov r11, rbx
    r11 = v3562;

    // 0x1809adfb8: xor r11, r10
    r11 = v4092;

    // 0x1809adfbf: mov rcx, r11
    rcx = v4103;

    // 0x1809adfc6: mov r8, r11
    r8 = v4103;

    // 0x1809adfe4: mov r11, rbx
    r11 = v3562;

    // 0x1809adfe7: xor r11, r10
    r11 = v4150;

    // 0x1809adfee: mov rcx, r11
    rcx = v4161;

    // 0x1809adff5: mov r15, r11
    r15 = v4161;

    // 0x1809ae0a0: mov rcx, rbx
    rcx = v4427;

    // 0x1809ae0a3: or rcx, r13
    rcx = v3898;

    // 0x1809ae0b1: or rcx, rdx
    rcx = v4465;

    // 0x1809ae0bf: mov r13, qword ptr [rbp - 0x100]
    r13 = v3609;

    // 0x1809ae0c6: sub rax, r13
    rax = t17;

    // 0x1809ae0c9: sub rax, rcx
    rax = v4493;

    // 0x1809ae0cc: add rcx, r13
    rcx = v4491;

    // 0x1809ae0e1: mov rsi, rax
    rsi = v4521;

    // 0x1809ae0e4: mov r11, rax
    r11 = v4521;

    // 0x1809ae0e7: xor rsi, rdx
    rsi = v4523;

    // 0x1809ae0ee: mov rcx, rsi
    rcx = v4536;

    // 0x1809ae0f5: mov rax, rsi
    rax = v4536;

    // 0x1809ae10c: mov r10, r11
    r10 = v4527;

    // 0x1809ae10f: xor r10, rdi
    r10 = v4572;

    // 0x1809ae116: mov rcx, r10
    rcx = v4583;

    // 0x1809ae11d: mov rsi, r10
    rsi = v4583;

    // 0x1809ae13f: mov rdi, r11
    rdi = v4527;

    // 0x1809ae146: xor rdi, rdx
    rdi = v4634;

    // 0x1809ae14d: mov rcx, rdi
    rcx = v4656;

    // 0x1809ae154: mov r10, rdi
    r10 = v4656;

    // 0x1809ae1b1: or rsi, rcx
    rsi = v4687;

    // 0x1809ae1c1: mov r10, r11
    r10 = v4527;

    // 0x1809ae1c4: xor r10, rsi
    r10 = v4777;

    // 0x1809ae1cb: mov rcx, r10
    rcx = v4788;

    // 0x1809ae1d2: mov r15, r10
    r15 = v4788;

    // 0x1809ae1f9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2805;

    // 0x1809ae204: add rcx, qword ptr [rbp - 0x90]
    rcx = v3562;

    // 0x1809ae215: mov r10, rcx
    r10 = v4863;

    // 0x1809ae218: mov r8, rcx
    r8 = v4863;

    // 0x1809ae21b: xor r10, rax
    r10 = v4871;

    // 0x1809ae222: mov rcx, r10
    rcx = v4884;

    // 0x1809ae229: mov rdi, r10
    rdi = v4884;

    // 0x1809ae246: mov rdx, r8
    rdx = v4875;

    // 0x1809ae249: xor rdx, rax
    rdx = v4931;

    // 0x1809ae250: mov rcx, rdx
    rcx = v4942;

    // 0x1809ae257: mov r10, rdx
    r10 = v4942;

    // 0x1809ae26b: mov r11, rdi
    r11 = v4927;

    // 0x1809ae28d: mov r9, r8
    r9 = v4875;

    // 0x1809ae297: xor r9, rdi
    r9 = v5016;

    // 0x1809ae29e: mov rcx, r9
    rcx = v5038;

    // 0x1809ae2a5: mov r10, r9
    r10 = v5038;

    // 0x1809ae2af: mov r15, qword ptr [rbp - 0x38]
    r15 = v3932;

    // 0x1809ae2c0: mov rdi, r11
    rdi = v4989;

    // 0x1809ae2e7: mov r11, r8
    r11 = v4875;

    // 0x1809ae2ea: xor r11, r9
    r11 = v5136;

    // 0x1809ae2f1: mov rcx, r11
    rcx = v5147;

    // 0x1809ae2f8: mov r10, r11
    r10 = v5147;

    // 0x1809ae328: or rax, r15
    rax = v5235;

    // 0x1809ae32b: mov r11, r15
    r11 = v5069;

    // 0x1809ae32e: or rax, qword ptr [rbp - 0x88]
    rax = v5237;

    // 0x1809ae33c: imul rax, rcx
    rax = v5260;

    // 0x1809ae340: mov r15, qword ptr [rbp - 0x20]
    r15 = v3497;

    // 0x1809ae361: mov r10, qword ptr [rbp - 0x28]
    r10 = v3361;

    // 0x1809ae369: add rbx, r12
    rbx = v5313;

    // 0x1809ae370: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x1809ae374: add rax, 0x10
    rax = t18;

    // 0x1809ae382: and rax, rcx
    rax = t19;

    // 0x1809ae389: mov rcx, rax
    rcx = v5358;

    // 0x1809ae38c: mov rax, qword ptr [rbp - 0x58]
    rax = v2831;

    // 0x1809ae390: adc eax, 0
    rax = t20;

    // 0x1809ae393: shl rax, 0x25
    rax = t21;

    // 0x1809ae397: or rax, rcx
    rax = t22;

    // 0x1809ae39e: or r14, rsi
    r14 = v4269;

    // 0x1809ae3ab: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3331;

    // 0x1809ae3b2: mov rax, r13
    rax = v4732;

    // 0x1809ae3c5: imul r14, rax
    r14 = v5441;

    // 0x1809ae3ed: imul rdx, r11
    rdx = v5491;

    // 0x1809ae405: sub r8, rax
    r8 = v5539;

    // 0x1809ae414: add r9, rax
    r9 = v5579;

    // 0x1809ae41b: mov r14, r10
    r14 = v5321;

    // 0x1809ae41e: add r9, r8
    r9 = v5587;

    // 0x1809ae441: mov rax, qword ptr [rbp - 0xb0]
    rax = v4230;

    // 0x1809ae452: mov r15, qword ptr [rbp - 0x60]
    r15 = v4079;

    // 0x1809ae463: mov r11, qword ptr [rbp - 0x90]
    r11 = v3562;

    // 0x1809ae46a: mov rdx, r11
    rdx = v5668;

    // 0x1809ae46d: xor rdx, r8
    rdx = v5666;

    // 0x1809ae474: mov rcx, rdx
    rcx = v5679;

    // 0x1809ae47b: mov rsi, rdx
    rsi = v5679;

    // 0x1809ae492: mov rbx, r11
    rbx = v5668;

    // 0x1809ae495: xor rbx, r9
    rbx = v5715;

    // 0x1809ae49c: mov rcx, rbx
    rcx = v5726;

    // 0x1809ae4a3: mov rdx, rbx
    rdx = v5726;

    // 0x1809ae4c5: mov r9, r11
    r9 = v5668;

    // 0x1809ae4c8: xor r9, r8
    r9 = v5777;

    // 0x1809ae4cf: mov rcx, r9
    rcx = v5788;

    // 0x1809ae4d6: mov rbx, r9
    rbx = v5788;

    // 0x1809ae511: mov r9, r11
    r9 = v5668;

    // 0x1809ae514: xor r9, r8
    r9 = v5860;

    // 0x1809ae51b: mov rcx, r9
    rcx = v5871;

    // 0x1809ae522: mov rbx, r9
    rbx = v5871;

    // 0x1809ae557: mov r9, r11
    r9 = v5668;

    // 0x1809ae55a: xor r9, rsi
    r9 = v5943;

    // 0x1809ae561: mov rcx, r9
    rcx = v5954;

    // 0x1809ae568: mov rdx, r9
    rdx = v5954;

    // 0x1809ae57c: mov rax, r11
    rax = v5668;

    // 0x1809ae57f: xor rax, rbx
    rax = v5983;

    // 0x1809ae586: mov rcx, rax
    rcx = v5994;

    // 0x1809ae58d: mov r12, rax
    r12 = v5994;

    // 0x1809ae5bf: mov r9, r11
    r9 = v5668;

    // 0x1809ae5c2: xor r9, rax
    r9 = v6061;

    // 0x1809ae5c9: mov rcx, r9
    rcx = v6072;

    // 0x1809ae5d0: mov rbx, r9
    rbx = v6072;

    // 0x1809ae5d7: shr rbx, cl
    rbx = v6087;

    // 0x1809ae5fb: mov rbx, r11
    rbx = v5668;

    // 0x1809ae5fe: xor rbx, rax
    rbx = v6128;

    // 0x1809ae605: mov rcx, rbx
    rcx = v6139;

    // 0x1809ae60c: mov r12, rbx
    r12 = v6139;

    // 0x1809ae63d: or r9, r15
    r9 = v6218;

    // 0x1809ae645: mov rcx, r9
    rcx = v6220;

    // 0x1809ae648: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3898;

    // 0x1809ae64f: or rcx, r15
    rcx = v6236;

    // 0x1809ae659: imul rax, rcx
    rax = v6254;

    // 0x1809ae65d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5270;

    // 0x1809ae66a: mov r12, qword ptr [rbp - 0x20]
    r12 = v3497;

    // 0x1809ae678: add r10, rdi
    r10 = v6288;

    // 0x1809ae6a0: imul r13, rcx
    r13 = v6338;

    // 0x1809ae6b4: add rdi, rax
    rdi = v6374;

    // 0x1809ae6c5: mov rax, r12
    rax = v6278;

    // 0x1809ae6cf: mov rcx, rax
    rcx = v6417;

    // 0x1809ae6e2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4527;

    // 0x1809ae6ea: or rsi, r11
    rsi = v5668;

    // 0x1809ae6f7: mov rbx, rsi
    rbx = v6453;

    // 0x1809ae6fa: xor rbx, r10
    rbx = v6460;

    // 0x1809ae701: mov rcx, rbx
    rcx = v6471;

    // 0x1809ae708: mov rdi, rbx
    rdi = v6471;

    // 0x1809ae729: mov r10, rsi
    r10 = v6453;

    // 0x1809ae72c: xor r10, rdx
    r10 = v6525;

    // 0x1809ae733: mov rcx, r10
    rcx = v6536;

    // 0x1809ae73a: mov r8, r10
    r8 = v6536;

    // 0x1809ae758: mov rbx, rsi
    rbx = v6453;

    // 0x1809ae75b: xor rbx, r10
    rbx = v6583;

    // 0x1809ae762: mov rcx, rbx
    rcx = v6594;

    // 0x1809ae769: mov rdx, rbx
    rdx = v6594;

    // 0x1809ae794: xor rsi, r8
    rsi = v6650;

    // 0x1809ae79b: mov rcx, rsi
    rcx = v6659;

    // 0x1809ae7a2: mov r10, rsi
    r10 = v6659;

    // 0x1809ae7d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4465;

    // 0x1809ae7eb: or rdx, r15
    rdx = v6238;

    // 0x1809ae7f2: add r13, rdx
    r13 = v6405;

    // 0x1809ae806: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2904;

    // 0x1809ae80d: xor rsi, rax
    rsi = v6795;

    // 0x1809ae814: mov rcx, rsi
    rcx = v6806;

    // 0x1809ae81b: mov rdi, rsi
    rdi = v6806;

    // 0x1809ae825: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3378;

    // 0x1809ae82c: sub r10, rdx
    r10 = v6835;

    // 0x1809ae83a: mov r11, rdi
    r11 = v6856;

    // 0x1809ae847: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4527;

    // 0x1809ae84b: mov rdi, rdx
    rdi = v6867;

    // 0x1809ae84e: xor rdi, rsi
    rdi = v6865;

    // 0x1809ae855: mov rcx, rdi
    rcx = v6878;

    // 0x1809ae85c: mov rax, rdi
    rax = v6878;

    // 0x1809ae870: mov r9, rdx
    r9 = v6867;

    // 0x1809ae873: mov rbx, rdx
    rbx = v6867;

    // 0x1809ae876: xor r9, r8
    r9 = v6907;

    // 0x1809ae87d: mov rcx, r9
    rcx = v6920;

    // 0x1809ae884: mov rdx, r9
    rdx = v6920;

    // 0x1809ae8b6: mov rdi, rbx
    rdi = v6911;

    // 0x1809ae8b9: xor rdi, rax
    rdi = v6987;

    // 0x1809ae8c0: mov rcx, rdi
    rcx = v6998;

    // 0x1809ae8c7: mov r8, rdi
    r8 = v6998;

    // 0x1809ae905: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3309;

    // 0x1809ae90c: mov rax, r12
    rax = v7090;

    // 0x1809ae90f: imul rax, rdi
    rax = v7071;

    // 0x1809ae926: mov r8, rbx
    r8 = v6911;

    // 0x1809ae929: xor r8, rsi
    r8 = v7114;

    // 0x1809ae930: mov rcx, r8
    rcx = v7125;

    // 0x1809ae937: mov r9, r8
    r9 = v7125;

    // 0x1809ae974: mov r14, qword ptr [rbp - 0x128]
    r14 = v4875;

    // 0x1809ae97b: mov r8, r14
    r8 = v7217;

    // 0x1809ae97e: xor r8, rdi
    r8 = v7215;

    // 0x1809ae985: mov rcx, r8
    rcx = v7228;

    // 0x1809ae98c: mov r9, r8
    r9 = v7228;

    // 0x1809ae996: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5123;

    // 0x1809ae99e: mov r15, rcx
    r15 = v7266;

    // 0x1809ae9c0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3562;

    // 0x1809ae9cb: or rdx, rbx
    rdx = v6911;

    // 0x1809ae9d8: mov rdi, rdx
    rdi = v7331;

    // 0x1809ae9db: xor rdi, r9
    rdi = v7338;

    // 0x1809ae9e2: mov rcx, rdi
    rcx = v7349;

    // 0x1809ae9e9: mov r8, rdi
    r8 = v7349;

    // 0x1809aea00: mov rbx, rdx
    rbx = v7331;

    // 0x1809aea03: xor rbx, r10
    rbx = v7385;

    // 0x1809aea0a: mov rcx, rbx
    rcx = v7396;

    // 0x1809aea11: mov rdi, rbx
    rdi = v7396;

    // 0x1809aea54: mov r9, rdx
    r9 = v7331;

    // 0x1809aea57: xor r9, r8
    r9 = v7490;

    // 0x1809aea5e: mov rcx, r9
    rcx = v7501;

    // 0x1809aea65: mov r10, r9
    r10 = v7501;

    // 0x1809aeaa2: mov r10, rdx
    r10 = v7331;

    // 0x1809aeaa5: xor r10, r9
    r10 = v7587;

    // 0x1809aeaac: mov rcx, r10
    rcx = v7598;

    // 0x1809aeab3: mov r15, r10
    r15 = v7598;

    // 0x1809aeaf2: mov r10, rcx
    r10 = v7693;

    // 0x1809aeb03: xor rdx, r8
    rdx = v7713;

    // 0x1809aeb0a: mov rcx, rdx
    rcx = v7722;

    // 0x1809aeb11: mov r9, rdx
    r9 = v7722;

    // 0x1809aeb22: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3331;

    // 0x1809aeb43: add rsi, rax
    rsi = v7094;

    // 0x1809aeb46: mov rax, r11
    rax = v7779;

    // 0x1809aeb66: mov rax, r14
    rax = v7217;

    // 0x1809aeb69: xor rax, rdi
    rax = v7848;

    // 0x1809aeb70: mov rcx, rax
    rcx = v7859;

    // 0x1809aeb77: mov rdx, rax
    rdx = v7859;

    // 0x1809aeb8e: mov r9, r14
    r9 = v7217;

    // 0x1809aeb91: xor r9, r8
    r9 = v7895;

    // 0x1809aeb98: mov rcx, r9
    rcx = v7906;

    // 0x1809aeb9f: mov rax, r9
    rax = v7906;

    // 0x1809aebd8: mov rdi, r14
    rdi = v7217;

    // 0x1809aebdb: xor rdi, rdx
    rdi = v7977;

    // 0x1809aebe2: mov rcx, rdi
    rcx = v7988;

    // 0x1809aebe9: mov r8, rdi
    r8 = v7988;

    // 0x1809aec0f: mov r10, rdx
    r10 = v8052;

    // 0x1809aec23: mov rdi, r14
    rdi = v7217;

    // 0x1809aec26: xor rdi, rdx
    rdi = v8067;

    // 0x1809aec2d: mov rcx, rdi
    rcx = v8078;

    // 0x1809aec34: mov r8, rdi
    r8 = v8078;

    // 0x1809aec72: mov r8, r14
    r8 = v7217;

    // 0x1809aec75: xor r8, rdi
    r8 = v8162;

    // 0x1809aec7c: mov rcx, r8
    rcx = v8173;

    // 0x1809aec83: mov r9, r8
    r9 = v8173;

    // 0x1809aec97: add r11, rsi
    r11 = v7812;

    // 0x1809aecbb: mov rdi, r14
    rdi = v7217;

    // 0x1809aecbe: xor rdi, rsi
    rdi = v8257;

    // 0x1809aecc5: mov rcx, rdi
    rcx = v8268;

    // 0x1809aeccc: mov rax, rdi
    rax = v8268;

    // 0x1809aece3: mov r8, r14
    r8 = v7217;

    // 0x1809aece6: xor r8, rdi
    r8 = v8304;

    // 0x1809aeced: mov rcx, r8
    rcx = v8315;

    // 0x1809aecf4: mov r9, r8
    r9 = v8315;

    // 0x1809aed12: imul r10, rcx
    r10 = v8249;

    // 0x1809aed20: mov r13, qword ptr [rbp - 0x88]
    r13 = v4427;

    // 0x1809aed32: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7071;

    // 0x1809aed3d: mov r8, rdx
    r8 = v8428;

    // 0x1809aed63: mov rdi, r14
    rdi = v7217;

    // 0x1809aed66: xor rdi, rsi
    rdi = v8471;

    // 0x1809aed6d: mov rcx, rdi
    rcx = v8482;

    // 0x1809aed74: mov r9, rdi
    r9 = v8482;

    // 0x1809aeda5: mov r9, r14
    r9 = v7217;

    // 0x1809aeda8: xor r9, rdi
    r9 = v8548;

    // 0x1809aedaf: mov rcx, r9
    rcx = v8559;

    // 0x1809aedb6: mov r10, r9
    r10 = v8559;

    // 0x1809aedca: mov r11, qword ptr [rbp - 0x58]
    r11 = v5393;

    // 0x1809aedce: mov r15, qword ptr [rbp - 0x48]
    r15 = v5327;

    // 0x1809aedfe: mov r10, r14
    r10 = v7217;

    // 0x1809aee01: xor r10, r9
    r10 = v8642;

    // 0x1809aee08: mov rcx, r10
    rcx = v8653;

    // 0x1809aee0f: mov rdi, r10
    rdi = v8653;

    // 0x1809aee28: mov r15, rbx
    r15 = v8416;

    // 0x1809aee2b: add r15, r8
    r15 = v8714;

    // 0x1809aee3b: mov rsi, r14
    rsi = v7217;

    // 0x1809aee3e: xor rsi, rdx
    rsi = v8732;

    // 0x1809aee45: mov rcx, rsi
    rcx = v8743;

    // 0x1809aee4c: mov rax, rsi
    rax = v8743;

    // 0x1809aee63: mov r8, rcx
    r8 = v8774;

    // 0x1809aee77: mov rsi, r14
    rsi = v7217;

    // 0x1809aee7a: xor rsi, rdx
    rsi = v8795;

    // 0x1809aee81: mov rcx, rsi
    rcx = v8806;

    // 0x1809aee88: mov rdi, rsi
    rdi = v8806;

    // 0x1809aeeca: mov rdi, r14
    rdi = v7217;

    // 0x1809aeecd: xor rdi, rsi
    rdi = v8905;

    // 0x1809aeed4: mov rcx, rdi
    rcx = v8916;

    // 0x1809aeedb: mov r9, rdi
    r9 = v8916;

    // 0x1809aef0c: mov r9, r14
    r9 = v7217;

    // 0x1809aef0f: xor r9, rdi
    r9 = v8982;

    // 0x1809aef16: mov rcx, r9
    rcx = v8993;

    // 0x1809aef1d: mov r10, r9
    r10 = v8993;

    // 0x1809aef54: mov rdi, r14
    rdi = v7217;

    // 0x1809aef57: xor rdi, rsi
    rdi = v9073;

    // 0x1809aef5e: mov rcx, rdi
    rcx = v9084;

    // 0x1809aef65: mov rdx, rdi
    rdx = v9084;

    // 0x1809aef79: add r15, r8
    r15 = v8716;

    // 0x1809aef89: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3510;

    // 0x1809aef90: mov rsi, rdi
    rsi = v9149;

    // 0x1809aef93: xor rsi, rax
    rsi = t23;

    // 0x1809aef96: imul rsi, rax
    rsi = t24;

    // 0x1809aef9a: mov rcx, rsi
    rcx = v9160;

    // 0x1809aef9d: shr rcx, 0x3c
    rcx = t25;

    // 0x1809aefa1: mov r10, rsi
    r10 = v9160;

    // 0x1809aefa4: shr r10, 0x20
    r10 = t26;

    // 0x1809aefa8: shr r10, cl
    r10 = t27;

    // 0x1809aefb8: xor r10, rsi
    r10 = t28;

    // 0x1809aefbb: imul r10, rax
    r10 = t29;

    // 0x1809aefc9: mov rsi, rdi
    rsi = v9149;

    // 0x1809aefcc: xor rsi, rdx
    rsi = t30;

    // 0x1809aefcf: imul rsi, rdx
    rsi = t31;

    // 0x1809aefd3: mov rcx, rsi
    rcx = v9221;

    // 0x1809aefd6: shr rcx, 0x3c
    rcx = t32;

    // 0x1809aefda: mov rax, rsi
    rax = v9221;

    // 0x1809aefdd: shr rax, 0x20
    rax = t33;

    // 0x1809aefe1: shr rax, cl
    rax = t34;

    // 0x1809aefe4: xor rax, rsi
    rax = t35;

    // 0x1809aefe7: imul rax, rdx
    rax = t36;

    // 0x1809aeff6: mov r13, qword ptr [rbp - 0x28]
    r13 = v3361;

    // 0x1809af000: add r15, r8
    r15 = v9131;

    // 0x1809af01b: xor r10, rax
    r10 = t37;

    // 0x1809af02e: sete r9b
    r9 = t38;

    // 0x1809af03c: mov r10, rdi
    r10 = v9149;

    // 0x1809af03f: xor r10, rdx
    r10 = t39;

    // 0x1809af042: imul r10, rdx
    r10 = t40;

    // 0x1809af046: mov rcx, r10
    rcx = v9366;

    // 0x1809af049: shr rcx, 0x3c
    rcx = t41;

    // 0x1809af04d: mov r14, r10
    r14 = v9366;

    // 0x1809af050: shr r14, 0x20
    r14 = t42;

    // 0x1809af054: shr r14, cl
    r14 = t43;

    // 0x1809af057: xor r14, r10
    r14 = t44;

    // 0x1809af05a: imul r14, rdx
    r14 = t45;

    // 0x1809af05e: xor r14, rax
    r14 = t46;

    // 0x1809af078: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5601;

    // 0x1809af080: sete bl
    rbx = t47;

    // 0x1809af083: mov rdx, rdi
    rdx = v9149;

    // 0x1809af090: xor rdx, r10
    rdx = t48;

    // 0x1809af093: imul rdx, r10
    rdx = t49;

    // 0x1809af097: mov rcx, rdx
    rcx = v9442;

    // 0x1809af09a: shr rcx, 0x3c
    rcx = t50;

    // 0x1809af09e: mov r14, rdx
    r14 = v9442;

    // 0x1809af0a1: shr r14, 0x20
    r14 = t51;

    // 0x1809af0a5: shr r14, cl
    r14 = t52;

    // 0x1809af0b2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6300;

    // 0x1809af0be: xor r14, rdx
    r14 = t53;

    // 0x1809af0c1: imul r14, r10
    r14 = t54;

    // 0x1809af0c5: mov edx, r9d
    rdx = t55;

    // 0x1809af0c8: and dl, bl
    rdx = t56;

    // 0x1809af0ca: mov r12d, ebx
    r12 = t57;

    // 0x1809af0cd: and dl, r13b
    rdx = t58;

    // 0x1809af0d0: xor r14, rax
    r14 = t59;

    // 0x1809af0e3: sete r10b
    r10 = t60;

    // 0x1809af0f1: mov r13, rdi
    r13 = v9149;

    // 0x1809af0f4: xor r13, r14
    r13 = t61;

    // 0x1809af0f7: imul r13, r14
    r13 = t62;

    // 0x1809af0fb: mov rcx, r13
    rcx = v9562;

    // 0x1809af0fe: shr rcx, 0x3c
    rcx = t63;

    // 0x1809af102: mov rdi, r13
    rdi = v9562;

    // 0x1809af105: shr rdi, 0x20
    rdi = t64;

    // 0x1809af109: shr rdi, cl
    rdi = t65;

    // 0x1809af10c: xor rdi, r13
    rdi = t66;

    // 0x1809af10f: imul rdi, r14
    rdi = t67;

    // 0x1809af113: xor rdi, rax
    rdi = t68;

    // 0x1809af11a: mov rax, rdi
    rax = v9602;

    // 0x1809af11d: sub rax, qword ptr [rbp - 0x130]
    rax = t69;

    // 0x1809af124: sub rax, qword ptr [rbp - 0x98]
    rax = t70;

    // 0x1809af12b: sub rax, qword ptr [rbp - 0x10]
    rax = v9630;

    // 0x1809af12f: sub rax, qword ptr [rbp - 0x120]
    rax = v9638;

    // 0x1809af136: sub rax, r8
    rax = v9646;

    // 0x1809af139: sub rax, rsi
    rax = v9654;

    // 0x1809af146: add rcx, rax
    rcx = t71;

    // 0x1809af150: add r15, rsi
    r15 = v9680;

    // 0x1809af16e: add rax, rcx
    rax = v9698;

    // 0x1809af171: mov rbx, rax
    rbx = v9730;

    // 0x1809af185: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4527;

    // 0x1809af189: mov rsi, rdi
    rsi = v9753;

    // 0x1809af18c: xor rsi, rax
    rsi = v9751;

    // 0x1809af193: mov rcx, rsi
    rcx = v9764;

    // 0x1809af19a: mov rdx, rsi
    rdx = v9764;

    // 0x1809af1b1: xor rdi, rsi
    rdi = v9800;

    // 0x1809af1b8: mov rcx, rdi
    rcx = v9809;

    // 0x1809af1bf: mov r8, rdi
    r8 = v9809;

    // 0x1809af1f5: mov rax, rdi
    rax = v9873;

    // 0x1809af1fb: mov rcx, rax
    rcx = v9884;

    // 0x1809af234: mov rax, rdi
    rax = v9873;

    // 0x1809af24a: add rax, qword ptr [rbp - 0x160]
    rax = v9925;

    // 0x1809af251: adc rdi, qword ptr [rbp - 0x168]
    rdi = v9940;

    // 0x1809af262: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6386;

    // 0x1809af287: and r10b, r12b
    r10 = t72;

    // 0x1809af28a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3361;

    // 0x1809af2ac: mov r8, qword ptr [rbp - 0x138]
    r8 = v8052;

    // 0x1809af2c2: mov rax, qword ptr [rbp - 0x170]
    rax = v3182;

    // 0x1809af2d1: or rax, r8
    rax = v10061;

    // 0x1809af2d4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3167;

    // 0x1809af2db: or rdi, qword ptr [rbp - 0x150]
    rdi = v3281;

    // 0x1809af2e2: or rdi, qword ptr [rbp - 0x158]
    rdi = v3035;

    // 0x1809af2e9: or rdi, r9
    rdi = v10041;

    // 0x1809af2ec: mov r8, qword ptr [rbp - 0x20]
    r8 = v7572;

    // 0x1809af2fb: mov r15, qword ptr [rbp - 0x48]
    r15 = v9261;

    // 0x1809af2ff: or rax, r15
    rax = v10093;

    // 0x1809af302: mov r13, qword ptr [rbp - 0x50]
    r13 = v8846;

    // 0x1809af306: or rax, r13
    rax = v10145;

    // 0x1809af309: or rdi, qword ptr [rbp - 0x78]
    rdi = v7475;

    // 0x1809af31a: mov rax, rdi
    rax = v10175;

    // 0x1809af324: add rdx, rsi
    rdx = v10200;

    // 0x1809af327: add rax, rcx
    rax = v9889;

    // 0x1809af32a: adc rdx, r14
    rdx = v9907;

    // 0x1809af347: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6776;

    // 0x1809af34e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7054;

    // 0x1809af359: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2673;

    // 0x1809af36b: sub r11, rcx
    r11 = v9427;

    // 0x1809af36e: mov r9, qword ptr [rbp - 0x38]
    r9 = v7266;

    // 0x1809af372: mov rsi, r9
    rsi = v10297;

    // 0x1809af37d: mov r8, qword ptr [rbp - 0x178]
    r8 = v3471;

    // 0x1809af384: sub r8, rdx
    r8 = v10307;

    // 0x1809af387: mov r14, qword ptr [rbp - 0x70]
    r14 = v7693;

    // 0x1809af38b: mov rax, r14
    rax = v10317;

    // 0x1809af392: add rsi, rax
    rsi = v10321;

    // 0x1809af395: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3609;

    // 0x1809af39c: mov rdi, rbx
    rdi = v10333;

    // 0x1809af39f: sub rdi, rsi
    rdi = v10335;

    // 0x1809af3a2: sub rdi, rcx
    rdi = v10337;

    // 0x1809af3a5: sub r11, rsi
    r11 = v10289;

    // 0x1809af3ad: add rax, r11
    rax = v10361;

    // 0x1809af3b4: sub rdi, r11
    rdi = v10345;

    // 0x1809af3b7: add rdx, rax
    rdx = v10365;

    // 0x1809af3ba: mov rsi, r8
    rsi = v10309;

    // 0x1809af3bd: sub rsi, rax
    rsi = v10391;

    // 0x1809af3c3: mov r12, qword ptr [rbp - 0x60]
    r12 = v8398;

    // 0x1809af3cb: add rdx, rcx
    rdx = v10411;

    // 0x1809af3ce: sub rdi, rcx
    rdi = v10375;

    // 0x1809af3d1: sub rsi, rcx
    rsi = v10393;

    // 0x1809af3d4: or r15, r13
    r15 = v10152;

    // 0x1809af3db: add rdx, rdi
    rdx = v10446;

    // 0x1809af3de: sub rsi, rdi
    rsi = v10431;

    // 0x1809af3e1: mov rax, qword ptr [rbp - 0x10]
    rax = v9708;

    // 0x1809af3e5: or rax, qword ptr [rbp - 0x68]
    rax = v9312;

    // 0x1809af3f1: add rsi, rdx
    rsi = v10450;

    // 0x1809af406: mov r11, qword ptr [rbp - 0x80]
    r11 = v4527;

    // 0x1809af40a: mov rsi, r11
    rsi = v10518;

    // 0x1809af421: mov rcx, r9
    rcx = v10297;

    // 0x1809af424: mov rax, qword ptr [rbp - 0x180]
    rax = v3484;

    // 0x1809af42b: sub rax, rdx
    rax = t73;

    // 0x1809af42e: sub rax, rsi
    rax = v10548;

    // 0x1809af431: add rax, rdi
    rax = t74;

    // 0x1809af434: mov rdi, rax
    rdi = v10564;

    // 0x1809af43b: add rsi, rdi
    rsi = v10574;

    // 0x1809af43e: sub rax, rdi
    rax = v10564;

    // 0x1809af44f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3510;

    // 0x1809af456: mov r13, qword ptr [rbp - 0x108]
    r13 = v2904;

    // 0x1809af45d: sub rdi, r13
    rdi = v10600;

    // 0x1809af460: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3309;

    // 0x1809af467: imul r10, rdi
    r10 = v10604;

    // 0x1809af46b: add r13, r10
    r13 = v10614;

    // 0x1809af46e: sub r11, r13
    r11 = t75;

    // 0x1809af475: add r10, rcx
    r10 = v10614;

    // 0x1809af478: sub rdi, r10
    rdi = t76;

    // 0x1809af47b: sub r8, r13
    r8 = t75;

    // 0x1809af47e: sub r8, rcx
    r8 = v10654;

    // 0x1809af485: mov r10, rbx
    r10 = v10333;

    // 0x1809af488: sub r10, r13
    r10 = t77;

    // 0x1809af48b: sub r10, rcx
    r10 = v10676;

    // 0x1809af492: sub rdi, r8
    rdi = v10646;

    // 0x1809af495: sub r10, r8
    r10 = v10684;

    // 0x1809af498: mov r9, r10
    r9 = v10702;

    // 0x1809af49b: mov r10, r12
    r10 = v10409;

    // 0x1809af49e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8361;

    // 0x1809af4a2: or r10, rcx
    r10 = v10714;

    // 0x1809af4a5: mov r14, rsi
    r14 = v10578;

    // 0x1809af4af: sub r11, rbx
    r11 = v10626;

    // 0x1809af4b2: imul r11, rcx
    r11 = v10737;

    // 0x1809af4b6: sub rdi, r11
    rdi = t78;

    // 0x1809af4b9: mov r8, rdi
    r8 = v10749;

    // 0x1809af4c0: sub r9, r11
    r9 = t79;

    // 0x1809af4c3: sub r9, r8
    r9 = v10763;

    // 0x1809af4ca: mov r12, r10
    r12 = v10716;

    // 0x1809af4cd: or r10, r15
    r10 = v10716;

    // 0x1809af4d0: mov rcx, r15
    rcx = v10439;

    // 0x1809af4d3: mov r15, qword ptr [rbp - 0x28]
    r15 = v10468;

    // 0x1809af4d7: or rcx, r15
    rcx = v10794;

    // 0x1809af4da: sub rax, r14
    rax = v10586;

    // 0x1809af4e1: add rsi, rdx
    rsi = v10511;

    // 0x1809af4e4: add rsi, r14
    rsi = v10815;

    // 0x1809af4f4: add rcx, rax
    rcx = v10833;

    // 0x1809af4f7: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2673;

    // 0x1809af505: add rbx, r13
    rbx = v10618;

    // 0x1809af508: add rbx, r11
    rbx = t80;

    // 0x1809af50b: add rbx, r8
    rbx = v10870;

    // 0x1809af50e: sub rdi, r8
    rdi = v10749;

    // 0x1809af511: add rbx, r9
    rbx = v10878;

    // 0x1809af514: sub rdi, r9
    rdi = v10886;

    // 0x1809af51b: mov r11, r15
    r11 = v10794;

    // 0x1809af51e: add rdi, rbx
    rdi = v10894;

    // 0x1809af55f: add rcx, qword ptr [rbp - 0x188]
    rcx = t81;

    // 0x1809af566: add rcx, rsi
    rcx = t82;

    // 0x1809af569: mov rax, qword ptr [rbp - 0xf0]
    rax = v3898;

    // 0x1809af570: or rax, r15
    rax = v10794;

    // 0x1809af573: or rax, qword ptr [rbp - 0x78]
    rax = v7475;

    // 0x1809af57b: or r12, qword ptr [rbp - 0x50]
    r12 = v10783;

    // 0x1809af57f: or r12, qword ptr [rbp - 0x48]
    r12 = v10997;

    // 0x1809af586: imul r12, rcx
    r12 = v10966;

    // 0x1809af597: add rcx, r12
    rcx = v11018;

    // 0x1809af5ab: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3562;

    // 0x1809af5b6: mov r9, qword ptr [rbp - 0x118]
    r9 = v2805;

    // 0x1809af5bd: sub rdx, r9
    rdx = v11053;

    // 0x1809af5c0: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3309;

    // 0x1809af5c7: mov rsi, rbx
    rsi = v11069;

    // 0x1809af5d2: mov r8, qword ptr [rbp - 0x58]
    r8 = v5393;

    // 0x1809af5d6: sub r8, rdi
    r8 = v11079;

    // 0x1809af5d9: mov r15, qword ptr [rbp - 0x38]
    r15 = v7266;

    // 0x1809af5e1: add rdi, r8
    rdi = v11091;

    // 0x1809af5e4: add r8, rsi
    r8 = v11073;

    // 0x1809af5ea: mov rsi, r8
    rsi = v11111;

    // 0x1809af5ed: sub rsi, r9
    rsi = v11119;

    // 0x1809af5f0: add rsi, rcx
    rsi = v11055;

    // 0x1809af5f3: mov r13, qword ptr [rbp - 0x70]
    r13 = v7693;

    // 0x1809af5fb: add rdi, rsi
    rdi = v11139;

    // 0x1809af5fe: sub r8, rsi
    r8 = v11111;

    // 0x1809af601: add rdx, r8
    rdx = v11151;

    // 0x1809af608: add rdi, rdx
    rdi = v11167;

    // 0x1809af60b: sub r8, rdx
    r8 = v11151;

    // 0x1809af612: add r8, rdi
    r8 = v11171;

    // 0x1809af61f: mov rax, qword ptr [rbp - 0xd8]
    rax = v10175;

    // 0x1809af626: imul rcx, rax
    rcx = v11199;

    // 0x1809af634: mul rdx
    rax = v11207;

    // 0x1809af637: add rdx, rcx
    rdx = v11203;

    // 0x1809af65b: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3549;

    // 0x1809af666: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3536;

    // 0x1809af674: add rdx, rsi
    rdx = v11261;

    // 0x1809af677: add rdx, rcx
    rdx = v11255;

    // 0x1809af67a: mov r12, r14
    r12 = v10849;

    // 0x1809af68b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3510;

    // 0x1809af692: lea eax, [rdx + 0xc]
    rax = t83;

    // 0x1809af695: and eax, 0x7fffff
    rax = t84;

    // 0x1809af69a: mov rcx, rdx
    rcx = v11310;

    // 0x1809af69d: mov rdi, rdx
    rdi = v11310;

    // 0x1809af6a0: shr rcx, 0x17
    rcx = t85;

    // 0x1809af6a9: setb dl
    rdx = t86;

    // 0x1809af6ac: add ecx, edx
    rcx = t87;

    // 0x1809af6ae: mov rsi, rcx
    rsi = v11352;

    // 0x1809af6b1: shl rsi, 0x17
    rsi = t88;

    // 0x1809af6b5: or rax, rsi
    rax = t89;

    // 0x1809af6b8: shr rdi, 0x2e
    rdi = t90;

    // 0x1809af6c4: sete sil
    rsi = t91;

    // 0x1809af6c8: and esi, edx
    rsi = t92;

    // 0x1809af6ca: add esi, edi
    rsi = t93;

    // 0x1809af6d6: and rcx, rax
    rcx = t94;

    // 0x1809af6d9: shl rsi, 0x2e
    rsi = t95;

    // 0x1809af6dd: or rcx, rsi
    rcx = t96;

    // 0x1809af6ea: add rax, rcx
    rax = t97;

    // 0x1809af6ed: mov r10, qword ptr [rbp - 0x68]
    r10 = v9312;

    // 0x1809af6f5: mov r8, qword ptr [rbp - 0x110]
    r8 = v3419;

    // 0x1809af6fc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9602;

    // 0x1809af700: add rcx, r8
    rcx = t98;

    // 0x1809af703: sub rcx, rax
    rcx = v11459;

    // 0x1809af706: mov rdx, rcx
    rdx = v11467;

    // 0x1809af713: add rcx, rdx
    rcx = t99;

    // 0x1809af720: add rdx, rax
    rdx = v11487;

    // 0x1809af723: mov r14, qword ptr [rbp - 0x10]
    r14 = v9708;

    // 0x1809af72b: add rdx, rcx
    rdx = v11489;

    // 0x1809af736: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7779;

    // 0x1809af74e: mov rax, rbx
    rax = v11069;

    // 0x1809af751: imul rdx, rbx
    rdx = v11532;

    // 0x1809af75f: imul rax, rcx
    rax = v11540;

    // 0x1809af763: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3432;

    // 0x1809af791: mov rbx, r10
    rbx = v11449;

    // 0x1809af794: add rsi, rdi
    rsi = v11584;

    // 0x1809af7b0: sub rdx, rsi
    rdx = v11536;

    // 0x1809af7c4: sub rdx, rdi
    rdx = v11631;

    // 0x1809af7d4: imul r8, qword ptr [rbp - 0x18]
    r8 = v11663;

    // 0x1809af7e4: sub rdx, rcx
    rdx = v11675;

    // 0x1809af7f9: sub rdx, r9
    rdx = v11695;

    // 0x1809af80e: sub rdx, r10
    rdx = v11717;

    // 0x1809af822: sub rdx, r11
    rdx = v11739;

    // 0x1809af836: add rax, rsi
    rax = v11548;

    // 0x1809af839: add rax, rdi
    rax = v11783;

    // 0x1809af83f: add rax, rcx
    rax = v11799;

    // 0x1809af842: add rax, r9
    rax = v11807;

    // 0x1809af845: add rax, r10
    rax = v11815;

    // 0x1809af848: add rax, r11
    rax = v11823;

    // 0x1809af84b: add rax, rbx
    rax = v11831;

    // 0x1809af869: pop rbp
    rbp = v2057;

    // 0x1803dc622: mov rsp, r12
    rsp = v11286;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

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
    rcx = v10490;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10841;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10916;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11032;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11191;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v11907;

    // 0x180185aa0: mov rbx, rcx
    rbx = v11905;

    // 0x180185aad: mov rdx, rcx
    rdx = v11905;

    // 0x180185ab4: mov r15, rdx
    r15 = v12057;

    // 0x180185abb: mov rcx, rdx
    rcx = v12057;

    // 0x180185ac5: xor r15, rdx
    r15 = v12079;

    // 0x180185acc: xor r15, rbx
    r15 = v12093;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v12182;

    // 0x180185b5a: xor r8, rax
    r8 = v12184;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v12204;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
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
    *(uint8_t*)0x7fff001fee7f = t107;
    *(uint8_t*)0x7fff001fee7e = t108;
    *(uint8_t*)0x7fff001fee7d = t109;
    *(uint8_t*)0x7fff001fee7c = t110;
    *(uint8_t*)0x7fff001fee7b = t111;
    *(uint8_t*)0x7fff001fee7a = t112;
    *(uint8_t*)0x7fff001fee79 = t113;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t121;
    *(uint8_t*)0x7fff001feebe = t122;
    *(uint8_t*)0x7fff001feebd = t123;
    *(uint8_t*)0x7fff001feebc = t124;
    *(uint8_t*)0x7fff001feebb = t125;
    *(uint8_t*)0x7fff001feeba = t126;
    *(uint8_t*)0x7fff001feeb9 = t127;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t128;
    *(uint8_t*)0x7fff001feec6 = t129;
    *(uint8_t*)0x7fff001feec5 = t130;
    *(uint8_t*)0x7fff001feec4 = t131;
    *(uint8_t*)0x7fff001feec3 = t132;
    *(uint8_t*)0x7fff001feec2 = t133;
    *(uint8_t*)0x7fff001feec1 = t134;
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
    *(uint8_t*)0x7fff001feee7 = t135;
    *(uint8_t*)0x7fff001feee6 = t136;
    *(uint8_t*)0x7fff001feee5 = t137;
    *(uint8_t*)0x7fff001feee4 = t138;
    *(uint8_t*)0x7fff001feee3 = t139;
    *(uint8_t*)0x7fff001feee2 = t140;
    *(uint8_t*)0x7fff001feee1 = t141;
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
    *(uint8_t*)0x7fff001feeff = t142;
    *(uint8_t*)0x7fff001feefe = t143;
    *(uint8_t*)0x7fff001feefd = t144;
    *(uint8_t*)0x7fff001feefc = t145;
    *(uint8_t*)0x7fff001feefb = t146;
    *(uint8_t*)0x7fff001feefa = t147;
    *(uint8_t*)0x7fff001feef9 = t148;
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
    *(uint8_t*)0x7fff001fef0f = t149;
    *(uint8_t*)0x7fff001fef0e = t150;
    *(uint8_t*)0x7fff001fef0d = t151;
    *(uint8_t*)0x7fff001fef0c = t152;
    *(uint8_t*)0x7fff001fef0b = t153;
    *(uint8_t*)0x7fff001fef0a = t154;
    *(uint8_t*)0x7fff001fef09 = t155;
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
    *(uint8_t*)0x7fff001fef37 = t156;
    *(uint8_t*)0x7fff001fef36 = t157;
    *(uint8_t*)0x7fff001fef35 = t158;
    *(uint8_t*)0x7fff001fef34 = t159;
    *(uint8_t*)0x7fff001fef33 = t160;
    *(uint8_t*)0x7fff001fef32 = t161;
    *(uint8_t*)0x7fff001fef31 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef7f = t170;
    *(uint8_t*)0x7fff001fef7e = t171;
    *(uint8_t*)0x7fff001fef7d = t172;
    *(uint8_t*)0x7fff001fef7c = t173;
    *(uint8_t*)0x7fff001fef7b = t174;
    *(uint8_t*)0x7fff001fef7a = t175;
    *(uint8_t*)0x7fff001fef79 = t176;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t177;
    *(uint8_t*)0x7fff001fefbe = t178;
    *(uint8_t*)0x7fff001fefbd = t179;
    *(uint8_t*)0x7fff001fefbc = t180;
    *(uint8_t*)0x7fff001fefbb = t181;
    *(uint8_t*)0x7fff001fefba = t182;
    *(uint8_t*)0x7fff001fefb9 = t183;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a87f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ea021b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ea022c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809adb62: push rbp
    *(uint8_t*)0x7fff001fee37 = t177;
    *(uint8_t*)0x7fff001fee36 = t178;
    *(uint8_t*)0x7fff001fee35 = t179;
    *(uint8_t*)0x7fff001fee34 = t180;
    *(uint8_t*)0x7fff001fee33 = t181;
    *(uint8_t*)0x7fff001fee32 = t182;
    *(uint8_t*)0x7fff001fee31 = t183;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809adb72: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t184;
    *(uint8_t*)0x7fff001fee1e = t185;
    *(uint8_t*)0x7fff001fee1d = t186;
    *(uint8_t*)0x7fff001fee1c = t187;
    *(uint8_t*)0x7fff001fee1b = t188;
    *(uint8_t*)0x7fff001fee1a = t189;
    *(uint8_t*)0x7fff001fee19 = t190;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1809adb7e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x1809adb9d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t191;
    *(uint8_t*)0x7fff001fedde = t192;
    *(uint8_t*)0x7fff001feddd = t193;
    *(uint8_t*)0x7fff001feddc = t194;
    *(uint8_t*)0x7fff001feddb = t195;
    *(uint8_t*)0x7fff001fedda = t196;
    *(uint8_t*)0x7fff001fedd9 = t197;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x1809adba4: cmp rdx, 8
    *(bytes<0>*)<sym> = t198;

    // 0x1809adba8: adc ecx, 0
    *(bytes<0>*)<sym> = t199;

    // 0x1809adc2a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809adc34: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3035;

    // 0x1809adc42: mov dword ptr [rbp - 0xe4], edi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x1809adc52: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2904;

    // 0x1809adc81: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2989;

    // 0x1809adc93: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809adc9d: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x1809adcab: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3182;

    // 0x1809adcf3: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809adcfd: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3281;

    // 0x1809add0d: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x1809add18: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3309;

    // 0x1809add2b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x67;
    *(uint8_t*)0x7fff001fee06 = 0xcf;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x7d;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0x9d;
    *(uint8_t*)0x7fff001fee01 = 0xe7;
    *(uint64_t*)0x7fff001fee00 = v3331;

    // 0x1809add3b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf2d7ddb36a46fee0;

    // 0x1809add42: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3361;

    // 0x1809add59: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3378;

    // 0x1809add71: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xca;
    *(uint8_t*)0x7fff001fed26 = 0x98;
    *(uint8_t*)0x7fff001fed25 = 0x7d;
    *(uint8_t*)0x7fff001fed24 = 0x2f;
    *(uint8_t*)0x7fff001fed23 = 0xd8;
    *(uint8_t*)0x7fff001fed22 = 0xe2;
    *(uint8_t*)0x7fff001fed21 = 0xc9;
    *(uint64_t*)0x7fff001fed20 = v3419;

    // 0x1809add7d: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3432;

    // 0x1809add89: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3445;

    // 0x1809add95: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3458;

    // 0x1809adda1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t200;
    *(uint8_t*)0x7fff001fecbe = t201;
    *(uint8_t*)0x7fff001fecbd = t202;
    *(uint8_t*)0x7fff001fecbc = t203;
    *(uint8_t*)0x7fff001fecbb = t204;
    *(uint8_t*)0x7fff001fecba = t205;
    *(uint8_t*)0x7fff001fecb9 = t206;
    *(uint64_t*)0x7fff001fecb8 = v3471;

    // 0x1809addb0: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t207;
    *(uint8_t*)0x7fff001fecb6 = t208;
    *(uint8_t*)0x7fff001fecb5 = t209;
    *(uint8_t*)0x7fff001fecb4 = t210;
    *(uint8_t*)0x7fff001fecb3 = t211;
    *(uint8_t*)0x7fff001fecb2 = t212;
    *(uint8_t*)0x7fff001fecb1 = t213;
    *(uint64_t*)0x7fff001fecb0 = v3484;

    // 0x1809addbf: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3497;

    // 0x1809addcb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t214;
    *(uint8_t*)0x7fff001fed66 = t215;
    *(uint8_t*)0x7fff001fed65 = t216;
    *(uint8_t*)0x7fff001fed64 = t217;
    *(uint8_t*)0x7fff001fed63 = t218;
    *(uint8_t*)0x7fff001fed62 = t219;
    *(uint8_t*)0x7fff001fed61 = t220;
    *(uint64_t*)0x7fff001fed60 = v3510;

    // 0x1809addda: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t221;
    *(uint8_t*)0x7fff001fecae = t222;
    *(uint8_t*)0x7fff001fecad = t223;
    *(uint8_t*)0x7fff001fecac = t224;
    *(uint8_t*)0x7fff001fecab = t225;
    *(uint8_t*)0x7fff001fecaa = t226;
    *(uint8_t*)0x7fff001feca9 = t227;
    *(uint64_t*)0x7fff001feca8 = v3523;

    // 0x1809adde9: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3536;

    // 0x1809addf8: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3549;

    // 0x1809ade17: cmp rcx, rax
    *(bytes<0>*)<sym> = t228;

    // 0x1809ade1e: adc eax, 0
    *(bytes<0>*)<sym> = t229;

    // 0x1809ade2b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t230;
    *(uint8_t*)0x7fff001fed36 = t231;
    *(uint8_t*)0x7fff001fed35 = t232;
    *(uint8_t*)0x7fff001fed34 = t233;
    *(uint8_t*)0x7fff001fed33 = t234;
    *(uint8_t*)0x7fff001fed32 = t235;
    *(uint8_t*)0x7fff001fed31 = t236;
    *(uint64_t*)0x7fff001fed30 = v3609;

    // 0x1809adf17: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3898;

    // 0x1809adf30: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3932;

    // 0x1809adfa7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4079;

    // 0x1809ae00c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4192;

    // 0x1809ae02a: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4230;

    // 0x1809ae048: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ae053: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3562;

    // 0x1809ae05f: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ae099: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4427;

    // 0x1809ae0a6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4447;

    // 0x1809ae0ad: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4465;

    // 0x1809ae142: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4527;

    // 0x1809ae19b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1809ae1f2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ae27d: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ae290: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4875;

    // 0x1809ae2c3: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4989;

    // 0x1809ae2d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5123;

    // 0x1809ae31c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5203;

    // 0x1809ae351: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5270;

    // 0x1809ae36c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5327;

    // 0x1809ae385: cmp rax, 0x10
    *(bytes<0>*)<sym> = t237;

    // 0x1809ae390: adc eax, 0
    *(bytes<0>*)<sym> = t238;

    // 0x1809ae39a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t239;
    *(uint8_t*)0x7fff001fedde = t240;
    *(uint8_t*)0x7fff001feddd = t241;
    *(uint8_t*)0x7fff001feddc = t242;
    *(uint8_t*)0x7fff001feddb = t243;
    *(uint8_t*)0x7fff001fedda = t244;
    *(uint8_t*)0x7fff001fedd9 = t245;
    *(uint64_t*)0x7fff001fedd8 = v5393;

    // 0x1809ae3d6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5455;

    // 0x1809ae421: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5601;

    // 0x1809ae67b: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v6300;

    // 0x1809ae6b7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xfa;
    *(uint8_t*)0x7fff001fed8e = 0xe3;
    *(uint8_t*)0x7fff001fed8d = 0xd3;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0xf1;
    *(uint8_t*)0x7fff001fed8a = 0x8d;
    *(uint8_t*)0x7fff001fed89 = 0xf3;
    *(uint64_t*)0x7fff001fed88 = v6386;

    // 0x1809ae7f5: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xec;
    *(uint64_t*)0x7fff001fece8 = v6776;

    // 0x1809ae8ed: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7054;

    // 0x1809ae901: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7071;

    // 0x1809ae957: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc31f179efa933a83;

    // 0x1809ae961: cmp qword ptr [rbp - 0x70], 0
    *(bytes<0>*)<sym> = v5203;

    // 0x1809ae9a1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7266;

    // 0x1809aea3c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3fc2a7b54bf5a350;

    // 0x1809aea43: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7475;

    // 0x1809aea89: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaab176913d7ba7b7;

    // 0x1809aea90: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7572;

    // 0x1809aead4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9623a8e16272f10f;

    // 0x1809aeadb: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7662;

    // 0x1809aeaf5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7693;

    // 0x1809aeb32: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xf4;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0x7;
    *(uint8_t*)0x7fff001fed7c = 0x14;
    *(uint8_t*)0x7fff001fed7b = 0x95;
    *(uint8_t*)0x7fff001fed7a = 0xcd;
    *(uint8_t*)0x7fff001fed79 = 0xa9;
    *(uint64_t*)0x7fff001fed78 = v7779;

    // 0x1809aeb3c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xb9;
    *(uint8_t*)0x7fff001fed86 = 0xd;
    *(uint8_t*)0x7fff001fed85 = 0xb1;
    *(uint8_t*)0x7fff001fed84 = 0xc8;
    *(uint8_t*)0x7fff001fed83 = 0xaf;
    *(uint8_t*)0x7fff001fed82 = 0xdb;
    *(uint8_t*)0x7fff001fed81 = 0x28;
    *(uint64_t*)0x7fff001fed80 = v7794;

    // 0x1809aebc5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809aebcb: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1809aec09: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809aec12: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8052;

    // 0x1809aec59: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809aec62: mov dword ptr [rbp - 0xdc], edi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x1809aec9d: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x5d;
    *(uint8_t*)0x7fff001fed06 = 0xb8;
    *(uint8_t*)0x7fff001fed05 = 0xc0;
    *(uint8_t*)0x7fff001fed04 = 0x80;
    *(uint8_t*)0x7fff001fed03 = 0x1c;
    *(uint8_t*)0x7fff001fed02 = 0xdc;
    *(uint8_t*)0x7fff001fed01 = 0x9a;
    *(uint64_t*)0x7fff001fed00 = v8220;

    // 0x1809aed0e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8361;

    // 0x1809aed16: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8379;

    // 0x1809aed2a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8398;

    // 0x1809aed40: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8428;

    // 0x1809aed53: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8553a7df3a27979;

    // 0x1809aed94: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x158afa1e9b33d347;

    // 0x1809aedd2: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fec87 = t246;
    *(uint8_t*)0x7fff001fec86 = t247;
    *(uint8_t*)0x7fff001fec85 = t248;
    *(uint8_t*)0x7fff001fec84 = t249;
    *(uint8_t*)0x7fff001fec83 = t250;
    *(uint8_t*)0x7fff001fec82 = t251;
    *(uint8_t*)0x7fff001fec81 = t252;
    *(uint64_t*)0x7fff001fec80 = v8590;

    // 0x1809aeded: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f9b5f4b3e717d00;

    // 0x1809aee9c: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8846;

    // 0x1809aeea4: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8864;

    // 0x1809aeeba: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6aa0063bfc3dda41;

    // 0x1809aeefb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5d5f9f5cb875f78;

    // 0x1809aef3e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x185966df82e7e335;

    // 0x1809aefee: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9261;

    // 0x1809af013: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9312;

    // 0x1809af02b: cmp r10, rcx
    *(bytes<0>*)<sym> = t253;

    // 0x1809af06b: cmp r14, rcx
    *(bytes<0>*)<sym> = t254;

    // 0x1809af0c5: mov edx, r9d
    *(bytes<0>*)<sym> = t255;

    // 0x1809af0ca: mov r12d, ebx
    *(bytes<0>*)<sym> = t256;

    // 0x1809af0e0: cmp r14, rcx
    *(bytes<0>*)<sym> = t257;

    // 0x1809af116: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t258;
    *(uint8_t*)0x7fff001fedf6 = t259;
    *(uint8_t*)0x7fff001fedf5 = t260;
    *(uint8_t*)0x7fff001fedf4 = t261;
    *(uint8_t*)0x7fff001fedf3 = t262;
    *(uint8_t*)0x7fff001fedf2 = t263;
    *(uint8_t*)0x7fff001fedf1 = t264;
    *(uint64_t*)0x7fff001fedf0 = v9602;

    // 0x1809af166: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9708;

    // 0x1809af174: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x48;
    *(uint8_t*)0x7fff001fed96 = 0x8f;
    *(uint8_t*)0x7fff001fed95 = 0x73;
    *(uint8_t*)0x7fff001fed94 = 0x58;
    *(uint8_t*)0x7fff001fed93 = 0x36;
    *(uint8_t*)0x7fff001fed92 = 0xfc;
    *(uint8_t*)0x7fff001fed91 = 0x19;
    *(uint64_t*)0x7fff001fed90 = v9730;

    // 0x1809af1d7: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x99;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0xe4;
    *(uint8_t*)0x7fff001fed9c = 0x58;
    *(uint8_t*)0x7fff001fed9b = 0xc3;
    *(uint8_t*)0x7fff001fed9a = 0x4;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v9853;

    // 0x1809af269: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x1809af2f7: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10125;

    // 0x1809af313: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10175;

    // 0x1809af360: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x8f;
    *(uint8_t*)0x7fff001fee45 = 0x73;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0x36;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0x19;
    *(uint64_t*)0x7fff001fee40 = v9738;

    // 0x1809af363: mov qword ptr [r10 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v10240;

    // 0x1809af367: mov qword ptr [r10 + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10230;

    // 0x1809af3e9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10468;

    // 0x1809af3f4: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10490;

    // 0x1809af4fe: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10841;

    // 0x1809af521: mov qword ptr [r14 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
    *(uint64_t*)0x7fff001fef60 = v10916;

    // 0x1809af59a: mov qword ptr [r14 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t272;
    *(uint8_t*)0x7fff001fef7e = t273;
    *(uint8_t*)0x7fff001fef7d = t274;
    *(uint8_t*)0x7fff001fef7c = t275;
    *(uint8_t*)0x7fff001fef7b = t276;
    *(uint8_t*)0x7fff001fef7a = t277;
    *(uint8_t*)0x7fff001fef79 = t278;
    *(uint64_t*)0x7fff001fef78 = v11032;

    // 0x1809af654: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11191;

    // 0x1809af67d: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11278;

    // 0x1809af684: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11265;

    // 0x1809af692: lea eax, [rdx + 0xc]
    *(bytes<0>*)<sym> = t279;

    // 0x1809af695: and eax, 0x7fffff
    *(bytes<0>*)<sym> = t280;

    // 0x1809af6a6: cmp eax, 0xc
    *(bytes<0>*)<sym> = t281;

    // 0x1809af6ac: add ecx, edx
    *(bytes<0>*)<sym> = t282;

    // 0x1809af6be: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t283;

    // 0x1809af6c8: and esi, edx
    *(bytes<0>*)<sym> = t284;

    // 0x1809af6ca: add esi, edi
    *(bytes<0>*)<sym> = t285;

    // 0x1809af72e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11503;

    // 0x1809af797: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11598;

    // 0x1803dc625: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc62a;

    // 0x1803dc632: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x1803dc637;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t286;
    *(uint8_t*)0x7fff001feff6 = t287;
    *(uint8_t*)0x7fff001feff5 = t288;
    *(uint8_t*)0x7fff001feff4 = t289;
    *(uint8_t*)0x7fff001feff3 = t290;
    *(uint8_t*)0x7fff001feff2 = t291;
    *(uint8_t*)0x7fff001feff1 = t292;
    *(uint64_t*)0x7fff001feff0 = v11913;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t293;
    *(uint8_t*)0x7fff001fefee = t294;
    *(uint8_t*)0x7fff001fefed = t295;
    *(uint8_t*)0x7fff001fefec = t296;
    *(uint8_t*)0x7fff001fefeb = t297;
    *(uint8_t*)0x7fff001fefea = t298;
    *(uint8_t*)0x7fff001fefe9 = t299;
    *(uint64_t*)0x7fff001fefe8 = v11917;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v11927;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t300;
    *(uint8_t*)0x7fff001fefde = t301;
    *(uint8_t*)0x7fff001fefdd = t302;
    *(uint8_t*)0x7fff001fefdc = t303;
    *(uint8_t*)0x7fff001fefdb = t304;
    *(uint8_t*)0x7fff001fefda = t305;
    *(uint8_t*)0x7fff001fefd9 = t306;
    *(uint64_t*)0x7fff001fefd8 = v11933;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t307;
    *(uint8_t*)0x7fff001fefd6 = t308;
    *(uint8_t*)0x7fff001fefd5 = t309;
    *(uint8_t*)0x7fff001fefd4 = t310;
    *(uint8_t*)0x7fff001fefd3 = t311;
    *(uint8_t*)0x7fff001fefd2 = t312;
    *(uint8_t*)0x7fff001fefd1 = t313;
    *(uint64_t*)0x7fff001fefd0 = v11891;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t314;
    *(uint8_t*)0x7fff001fefce = t315;
    *(uint8_t*)0x7fff001fefcd = t316;
    *(uint8_t*)0x7fff001fefcc = t317;
    *(uint8_t*)0x7fff001fefcb = t318;
    *(uint8_t*)0x7fff001fefca = t319;
    *(uint8_t*)0x7fff001fefc9 = t320;
    *(uint64_t*)0x7fff001fefc8 = v11925;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47e0220: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
