# Devirtualized pseudocode — chain driver_14041513e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041513e` |
| seed | `0xe03a9f76946bd933` |
| insns_emulated | `4000` |
| expected_insns | `1379` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25648` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1269 |
| raw mem_writes | 6511 |
| stmts after lifting | 7780 |
| constant-only writes before fold | 6939 |
| constant-only writes after fold  | 6939 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 6156 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d2564a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3430)
    t2 = zext<?>(v6533)
    t3 = zext<?>(v6568)
    t4 = zext<?>(v6593)
    t5 = zext<?>(v6601)
    t6 = zext<?>(v6609)
    t7 = (v6581 << 0x1e)
    t8 = zext<?>(v6636)
    t9 = zext<?>(v6687)
   t10 = concat(extract<63:8>(v6688), extract<7:0>(v6687))
   t11 = (v6626 & v6727)
   t12 = zext<?>(v6737)
   t13 = (v6738 << 0x3c)
   t14 = (v6729 | v6740)
   t15 = (v6747 - v6662)
   t16 = (v7269 ^ v7265)
   t17 = (v7271 * v7265)
   t18 = (v7282 >> 0x3c)
   t19 = (v7291 >> 0x20)
   t20 = (v7293 >> (zext<64>(extract<7:0>(v7284)) & 0x3f))
   t21 = (v7300 ^ v7278)
   t22 = (v7331 * v7265)
   t23 = (v7344 ^ v7342)
   t24 = (v7346 * v7342)
   t25 = (v7357 >> 0x3c)
   t26 = (v7366 >> 0x20)
   t27 = (v7368 >> (zext<64>(extract<7:0>(v7359)) & 0x3f))
   t28 = (v7375 ^ v7353)
   t29 = (v7382 * v7342)
   t30 = (v7389 ^ v7338)
   t31 = (v7402 ^ v7400)
   t32 = (v7404 * v7400)
   t33 = (v7415 >> 0x3c)
   t34 = (v7424 >> 0x20)
   t35 = (v7426 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
   t36 = (v7440 ^ v7393)
   t37 = (v7433 ^ v7411)
   t38 = (v7449 * v7400)
   t39 = (v7456 ^ v7338)
   t40 = (v7467 ^ v7460)
   t41 = (v7469 | v7442)
   t42 = (v7485 ^ v7483)
   t43 = (v7487 * v7483)
   t44 = (v7498 >> 0x3c)
   t45 = (v7507 >> 0x20)
   t46 = (v7509 >> (zext<64>(extract<7:0>(v7500)) & 0x3f))
   t47 = (v7516 ^ v7494)
   t48 = (v7523 * v7483)
   t49 = (v7530 ^ v7338)
   t50 = (v7541 ^ v7534)
   t51 = (v7543 | v7476)
   t52 = concat(0x0, ((v7614 == 1) ? 0x1 : 0x0))
   t53 = (v7622 ^ v7620)
   t54 = (v7624 * v7620)
   t55 = (v7635 >> 0x3c)
   t56 = (v7644 >> 0x20)
   t57 = (v7646 >> (zext<64>(extract<7:0>(v7637)) & 0x3f))
   t58 = (v7653 ^ v7631)
   t59 = (v7695 * v7620)
   t60 = (v7702 ^ v7338)
   t61 = (v7742 + v7734)
   t62 = (v7768 ^ v7766)
   t63 = (v7770 * v7766)
   t64 = (v7781 >> 0x3c)
   t65 = (v7790 >> 0x20)
   t66 = (v7792 >> (zext<64>(extract<7:0>(v7783)) & 0x3f))
   t67 = (v7808 ^ v7806)
   t68 = (v7810 * v7806)
   t69 = (v7821 >> 0x3c)
   t70 = (v7830 >> 0x20)
   t71 = (v7832 >> (zext<64>(extract<7:0>(v7823)) & 0x3f))
   t72 = (v7799 ^ v7777)
   t73 = (v7846 * v7766)
   t74 = (v7839 ^ v7817)
   t75 = (v7857 * v7806)
   t76 = (v7853 ^ v7864)
   t77 = (v7875 ^ v7868)
   t78 = (v7886 ^ v7884)
   t79 = (v7888 * v7884)
   t80 = (v7899 >> 0x3c)
   t81 = (v7908 >> 0x20)
   t82 = (v7910 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
   t83 = (v7917 ^ v7895)
   t84 = (v7924 * v7884)
   t85 = (v7931 ^ v7864)
   t86 = (v7942 ^ v7935)
   t87 = (v7953 ^ v7951)
   t88 = (v7957 * v7951)
   t89 = (v7968 >> 0x3c)
   t90 = (v7977 >> 0x20)
   t91 = (v7979 >> (zext<64>(extract<7:0>(v7970)) & 0x3f))
   t92 = (v7944 | v7877)
   t93 = (v7986 ^ v7964)
   t94 = (v8000 * v7951)
   t95 = (v8007 ^ v7864)
   t96 = (v8018 ^ v8011)
   t97 = (v8020 | v7993)
   t98 = concat(0x0, ((v8070 == 1) ? 0x1 : 0x0))
   t99 = (v7955 ^ v8096)
  t100 = (v8098 * v8096)
  t101 = (v8109 >> 0x3c)
  t102 = (v8118 >> 0x20)
  t103 = (v8120 >> (zext<64>(extract<7:0>(v8111)) & 0x3f))
  t104 = (v8127 ^ v8105)
  t105 = (v8134 * v8096)
  t106 = (v8141 ^ v7864)
  t107 = (v8194 + v8186)
  t108 = (v8729 - v7311)
  t109 = (v8739 + v8731)
  t110 = (v8755 - v8757)
  t111 = (v8781 - v8773)
  t112 = (v8925 - v8773)
  t113 = (v8757 - v9129)
  t114 = (v9144 + v9136)
  t115 = (v9156 + v9200)
  t116 = (v9232 - v9225)
  t117 = (v9242 + v9234)
  t118 = (v9258 + v9252)
  t119 = (v9285 * v9287)
  t120 = (v9718 - v9694)
  t121 = (v9738 + v9736)
  t122 = extract<63:56>(v2048)
  t123 = extract<55:48>(v2048)
  t124 = extract<47:40>(v2048)
  t125 = extract<39:32>(v2048)
  t126 = extract<31:24>(v2048)
  t127 = extract<23:16>(v2048)
  t128 = extract<15:8>(v2048)
  t129 = extract<63:56>(v2050)
  t130 = extract<55:48>(v2050)
  t131 = extract<47:40>(v2050)
  t132 = extract<39:32>(v2050)
  t133 = extract<31:24>(v2050)
  t134 = extract<23:16>(v2050)
  t135 = extract<15:8>(v2050)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2058)
  t144 = extract<55:48>(v2058)
  t145 = extract<47:40>(v2058)
  t146 = extract<39:32>(v2058)
  t147 = extract<31:24>(v2058)
  t148 = extract<23:16>(v2058)
  t149 = extract<15:8>(v2058)
  t150 = extract<63:56>(v2056)
  t151 = extract<55:48>(v2056)
  t152 = extract<47:40>(v2056)
  t153 = extract<39:32>(v2056)
  t154 = extract<31:24>(v2056)
  t155 = extract<23:16>(v2056)
  t156 = extract<15:8>(v2056)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2053)
  t165 = extract<55:48>(v2053)
  t166 = extract<47:40>(v2053)
  t167 = extract<39:32>(v2053)
  t168 = extract<31:24>(v2053)
  t169 = extract<23:16>(v2053)
  t170 = extract<15:8>(v2053)
  t171 = extract<63:56>(v2055)
  t172 = extract<55:48>(v2055)
  t173 = extract<47:40>(v2055)
  t174 = extract<39:32>(v2055)
  t175 = extract<31:24>(v2055)
  t176 = extract<23:16>(v2055)
  t177 = extract<15:8>(v2055)
  t178 = extract<63:56>(v2057)
  t179 = extract<55:48>(v2057)
  t180 = extract<47:40>(v2057)
  t181 = extract<39:32>(v2057)
  t182 = extract<31:24>(v2057)
  t183 = extract<23:16>(v2057)
  t184 = extract<15:8>(v2057)
  t185 = extract<63:56>(v2403)
  t186 = extract<55:48>(v2403)
  t187 = extract<47:40>(v2403)
  t188 = extract<39:32>(v2403)
  t189 = extract<31:24>(v2403)
  t190 = extract<23:16>(v2403)
  t191 = extract<15:8>(v2403)
  t192 = extract<63:56>(v2059)
  t193 = extract<55:48>(v2059)
  t194 = extract<47:40>(v2059)
  t195 = extract<39:32>(v2059)
  t196 = extract<31:24>(v2059)
  t197 = extract<23:16>(v2059)
  t198 = extract<15:8>(v2059)
  t199 = extract<63:56>(v2049)
  t200 = extract<55:48>(v2049)
  t201 = extract<47:40>(v2049)
  t202 = extract<39:32>(v2049)
  t203 = extract<31:24>(v2049)
  t204 = extract<23:16>(v2049)
  t205 = extract<15:8>(v2049)
  t206 = extract<63:56>(v3365)
  t207 = extract<55:48>(v3365)
  t208 = extract<47:40>(v3365)
  t209 = extract<39:32>(v3365)
  t210 = extract<31:24>(v3365)
  t211 = extract<23:16>(v3365)
  t212 = extract<15:8>(v3365)
  t213 = extract<63:56>(v3391)
  t214 = extract<55:48>(v3391)
  t215 = extract<47:40>(v3391)
  t216 = extract<39:32>(v3391)
  t217 = extract<31:24>(v3391)
  t218 = extract<23:16>(v3391)
  t219 = extract<15:8>(v3391)
  t220 = extract<63:56>(v3404)
  t221 = extract<55:48>(v3404)
  t222 = extract<47:40>(v3404)
  t223 = extract<39:32>(v3404)
  t224 = extract<31:24>(v3404)
  t225 = extract<23:16>(v3404)
  t226 = extract<15:8>(v3404)
  t227 = extract<63:56>(v3417)
  t228 = extract<55:48>(v3417)
  t229 = extract<47:40>(v3417)
  t230 = extract<39:32>(v3417)
  t231 = extract<31:24>(v3417)
  t232 = extract<23:16>(v3417)
  t233 = extract<15:8>(v3417)
  t234 = extract<31:0>(v2053)
  t235 = extract<63:56>(v3431)
  t236 = extract<55:48>(v3431)
  t237 = extract<47:40>(v3431)
  t238 = extract<39:32>(v3431)
  t239 = extract<63:56>(v3463)
  t240 = extract<55:48>(v3463)
  t241 = extract<47:40>(v3463)
  t242 = extract<39:32>(v3463)
  t243 = extract<31:24>(v3463)
  t244 = extract<23:16>(v3463)
  t245 = extract<15:8>(v3463)
  t246 = extract<63:56>(v3482)
  t247 = extract<55:48>(v3482)
  t248 = extract<47:40>(v3482)
  t249 = extract<39:32>(v3482)
  t250 = extract<31:24>(v3482)
  t251 = extract<23:16>(v3482)
  t252 = extract<15:8>(v3482)
  t253 = extract<31:0>((v6531 * 0x8))
  t254 = extract<31:0>((v6561 + (v6531 * 0x4)))
  t255 = (v6568 & 0x3fffffff)
  t256 = (0x3fffffff & v6568)
  t257 = (v3430 >> 0x1b)
  t258 = (v3430 >> 0x1c)
  t259 = extract<7:0>(v6687)
  t260 = zext<?>(v6736)
  t261 = extract<63:56>(v7706)
  t262 = extract<55:48>(v7706)
  t263 = extract<47:40>(v7706)
  t264 = extract<39:32>(v7706)
  t265 = extract<31:24>(v7706)
  t266 = extract<23:16>(v7706)
  t267 = extract<15:8>(v7706)
  t268 = extract<63:56>(v8145)
  t269 = extract<55:48>(v8145)
  t270 = extract<47:40>(v8145)
  t271 = extract<39:32>(v8145)
  t272 = extract<31:24>(v8145)
  t273 = extract<23:16>(v8145)
  t274 = extract<15:8>(v8145)
  t275 = extract<63:56>(v8985)
  t276 = extract<55:48>(v8985)
  t277 = extract<47:40>(v8985)
  t278 = extract<39:32>(v8985)
  t279 = extract<31:24>(v8985)
  t280 = extract<23:16>(v8985)
  t281 = extract<15:8>(v8985)
  t282 = extract<63:56>(v9204)
  t283 = extract<55:48>(v9204)
  t284 = extract<47:40>(v9204)
  t285 = extract<39:32>(v9204)
  t286 = extract<31:24>(v9204)
  t287 = extract<23:16>(v9204)
  t288 = extract<15:8>(v9204)
  t289 = extract<63:56>(v9266)
  t290 = extract<55:48>(v9266)
  t291 = extract<47:40>(v9266)
  t292 = extract<39:32>(v9266)
  t293 = extract<31:24>(v9266)
  t294 = extract<23:16>(v9266)
  t295 = extract<15:8>(v9266)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412b0d40: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14122c273: mov rbp, rsp
    rbp = v2770;

    // 0x14122c27d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14122c285: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14122c2a1: mov rsi, rdi
    rsi = v2805;

    // 0x14122c2a4: mov r14, rdi
    r14 = v2805;

    // 0x14122c2b2: mov rcx, rsi
    rcx = v2811;

    // 0x14122c302: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14122c325: imul rdi, r15
    rdi = v2853;

    // 0x14122c336: mov r9, rsi
    r9 = v2924;

    // 0x14122c339: xor r9, r8
    r9 = v2970;

    // 0x14122c340: mov rcx, r9
    rcx = v2981;

    // 0x14122c347: mov rdx, r9
    rdx = v2981;

    // 0x14122c365: mov r8, rsi
    r8 = v2924;

    // 0x14122c368: xor r8, rdi
    r8 = v3029;

    // 0x14122c36f: mov rcx, r8
    rcx = v3040;

    // 0x14122c376: mov r9, r8
    r9 = v3040;

    // 0x14122c3a1: mov r9, rsi
    r9 = v2924;

    // 0x14122c3a8: xor r9, rdi
    r9 = v3096;

    // 0x14122c3af: mov rcx, r9
    rcx = v3118;

    // 0x14122c3b6: mov r10, r9
    r10 = v3118;

    // 0x14122c3ca: mov rbx, rdx
    rbx = v3025;

    // 0x14122c412: mov r9, rsi
    r9 = v2924;

    // 0x14122c415: xor r9, r8
    r9 = v3233;

    // 0x14122c41c: mov rcx, r9
    rcx = v3244;

    // 0x14122c423: mov r10, r9
    r10 = v3244;

    // 0x14122c44e: mov rdx, rcx
    rdx = v3305;

    // 0x14122c463: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14122c47b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14122c486: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14122c49e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14122c4aa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14122c4b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14122c4c8: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x14122c4d4: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14122c4d9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14122c4f6: add rdi, r11
    rdi = v3444;

    // 0x14122c500: add rdx, r11
    rdx = v3446;

    // 0x14122c50a: mov r11, r14
    r11 = v2809;

    // 0x14122c50d: mov rax, r14
    rax = v2809;

    // 0x14122c510: sub rax, rcx
    rax = v3503;

    // 0x14122c517: imul rax, r15
    rax = v3505;

    // 0x14122c530: mov rax, rcx
    rax = v3450;

    // 0x14122c54f: mov r8, r10
    r8 = v3596;

    // 0x14122c556: or rdx, r8
    rdx = v3552;

    // 0x14122c559: mov r8, rcx
    r8 = v3450;

    // 0x14122c589: or rdx, r9
    rdx = v3669;

    // 0x14122c590: mov r9, r11
    r9 = v3501;

    // 0x14122c596: imul r9, r15
    r9 = v3696;

    // 0x14122c5b2: or rdx, rax
    rdx = v3721;

    // 0x14122c5cc: add rdx, rax
    rdx = v3799;

    // 0x14122c5d9: mov r9, qword ptr [rbp - 0x28]
    r9 = v2794;

    // 0x14122c5e0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x14122c5ef: sub rcx, rdx
    rcx = v3836;

    // 0x14122c5ff: mov r8, rax
    r8 = v3858;

    // 0x14122c648: add rcx, rdi
    rcx = v3917;

    // 0x14122c652: add rdx, r11
    rdx = v3501;

    // 0x14122c655: mov r15, r11
    r15 = v3501;

    // 0x14122c66a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3378;

    // 0x14122c687: mov r11, rcx
    r11 = v3995;

    // 0x14122c68a: mov r8, rcx
    r8 = v3995;

    // 0x14122c6a4: mov rax, rdi
    rax = v4070;

    // 0x14122c6ae: mov rdx, r8
    rdx = v4028;

    // 0x14122c6cc: or rsi, rcx
    rsi = v4130;

    // 0x14122c6d6: mov rax, r15
    rax = v3967;

    // 0x14122c6dc: mov r14, qword ptr [rbp - 0x10]
    r14 = v2956;

    // 0x14122c6e0: imul rax, r14
    rax = v4157;

    // 0x14122c6eb: mov rsi, r9
    rsi = v3817;

    // 0x14122c719: mov r8, rcx
    r8 = v4237;

    // 0x14122c73d: or rax, rcx
    rax = v4288;

    // 0x14122c747: mov r10, qword ptr [rbp - 0x40]
    r10 = v2924;

    // 0x14122c770: imul r15, r14
    r15 = v4367;

    // 0x14122c77b: mov rax, r10
    rax = v4313;

    // 0x14122c855: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3378;

    // 0x14122c86e: mov rdi, rax
    rdi = v4773;

    // 0x14122c898: or rsi, rax
    rsi = v4826;

    // 0x14122c8ac: imul rax, qword ptr [rbp - 0x10]
    rax = v4853;

    // 0x14122c8b8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x14122c8eb: mov rdi, rsi
    rdi = v4876;

    // 0x14122c8f2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2811;

    // 0x14122c90a: mov rbx, r8
    rbx = v4930;

    // 0x14122c911: add r10, rax
    r10 = v4904;

    // 0x14122c931: mov r8, qword ptr [rbp - 0x20]
    r8 = v2911;

    // 0x14122c949: sub rax, rcx
    rax = v5019;

    // 0x14122c959: mov r14, qword ptr [rbp - 0x18]
    r14 = v2792;

    // 0x14122c960: add r10, rcx
    r10 = v5047;

    // 0x14122c963: mov r9, qword ptr [rbp - 0x60]
    r9 = v2892;

    // 0x14122c96b: add r10, rsi
    r10 = v5055;

    // 0x14122c99d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3524;

    // 0x14122c9a4: mov r10, qword ptr [rbp - 0x80]
    r10 = v3450;

    // 0x14122c9b7: or rcx, rax
    rcx = v5186;

    // 0x14122c9ba: mov rax, qword ptr [rbp - 0xf0]
    rax = v3209;

    // 0x14122c9c1: lea r10, [rax + rcx]
    r10 = v5193;

    // 0x14122c9c9: add rax, r12
    rax = v4745;

    // 0x14122c9cc: sub rax, r10
    rax = v5208;

    // 0x14122c9eb: add r10, rdx
    r10 = v5230;

    // 0x14122c9ee: add r10, rax
    r10 = v5224;

    // 0x14122ca23: add rsi, rax
    rsi = v5278;

    // 0x14122ca26: mov rax, r14
    rax = v5045;

    // 0x14122ca2f: mov r10, rax
    r10 = v5326;

    // 0x14122ca53: sub rax, rdx
    rax = v5363;

    // 0x14122ca63: add rdx, r10
    rdx = v5342;

    // 0x14122ca6a: add rdx, rcx
    rdx = v5393;

    // 0x14122ca77: mov rax, qword ptr [rbp - 0x40]
    rax = v2924;

    // 0x14122ca7b: mov rdx, rax
    rdx = v5426;

    // 0x14122ca85: mov r13, rax
    r13 = v5426;

    // 0x14122ca88: mov r12, rax
    r12 = v5426;

    // 0x14122ca99: mov rcx, r8
    rcx = v5466;

    // 0x14122caa7: mov rax, rsi
    rax = v5479;

    // 0x14122cab5: add rax, r10
    rax = v5492;

    // 0x14122cab8: mov r9, rax
    r9 = v5496;

    // 0x14122cabb: add rax, rcx
    rax = v5472;

    // 0x14122cac8: mov rbx, rax
    rbx = v5506;

    // 0x14122cace: add rbx, rbx
    rbx = v5518;

    // 0x14122cad1: mov rcx, rax
    rcx = v5506;

    // 0x14122cad4: add rax, rdx
    rax = v5514;

    // 0x14122cad7: mov rdi, rax
    rdi = v5535;

    // 0x14122cada: sub rax, rbx
    rax = v5535;

    // 0x14122cafb: mov r14, r12
    r14 = v5450;

    // 0x14122cb2f: mov r11, rcx
    r11 = v5576;

    // 0x14122cb89: mov rdx, r12
    rdx = v5450;

    // 0x14122cb8c: mov rbx, r12
    rbx = v5450;

    // 0x14122cba0: mov r12, r9
    r12 = v5850;

    // 0x14122cbb5: add r12, rax
    r12 = v5863;

    // 0x14122cbbf: mov rsi, rdi
    rsi = v5886;

    // 0x14122cbc6: add rsi, r12
    rsi = v5878;

    // 0x14122cc09: mov r12, rcx
    r12 = v5988;

    // 0x14122cc0c: mov r10, rsi
    r10 = v5899;

    // 0x14122cc35: mov rax, qword ptr [rbp - 0x58]
    rax = v3676;

    // 0x14122cc39: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3704;

    // 0x14122cc6c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2924;

    // 0x14122cc91: mov rdx, r8
    rdx = v5927;

    // 0x14122cc9a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5909;

    // 0x14122ccab: mov rax, qword ptr [rbp - 0x98]
    rax = v3940;

    // 0x14122ccb2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3959;

    // 0x14122ccb9: mov r12, qword ptr [rbp - 0x88]
    r12 = v3980;

    // 0x14122cd21: mov r9, qword ptr [rbp - 0x128]
    r9 = v4137;

    // 0x14122cd28: mov r10, qword ptr [rbp - 0x120]
    r10 = v4167;

    // 0x14122cd5c: mov r8, rax
    r8 = v6500;

    // 0x14122cd66: mov r9, qword ptr [rbp - 0x40]
    r9 = v2924;

    // 0x14122cd6a: mov rax, r9
    rax = v6520;

    // 0x14122cd71: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3431;

    // 0x14122cd75: lea edx, [rsi*8]
    rdx = t2;

    // 0x14122cd7e: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x14122cd8d: lea eax, [rax + rsi*4]
    rax = t3;

    // 0x14122cd90: add r13d, eax
    r13 = t3;

    // 0x14122cd93: mov ecx, r13d
    rcx = t3;

    // 0x14122cd96: sub r13d, edx
    r13 = t3;

    // 0x14122cd99: mov edx, eax
    rdx = t3;

    // 0x14122cda0: and edx, eax
    rdx = t4;

    // 0x14122cda2: and ecx, eax
    rcx = t5;

    // 0x14122cda4: and eax, r13d
    rax = t6;

    // 0x14122cda7: mov ebx, eax
    rbx = t6;

    // 0x14122cda9: shl r13, 0x1e
    r13 = t7;

    // 0x14122cdad: add r13, qword ptr [rbp - 0x10]
    r13 = v6619;

    // 0x14122cdb1: mov rax, rsi
    rax = v6531;

    // 0x14122cdb4: shr eax, 0x1b
    rax = t8;

    // 0x14122cdb7: mov rdi, r9
    rdi = v6520;

    // 0x14122cdc0: mov rax, r8
    rax = v6507;

    // 0x14122cdc3: mov r12, qword ptr [rbp - 0x18]
    r12 = v5805;

    // 0x14122cdd3: shr esi, 0x1c
    rsi = t9;

    // 0x14122cdd8: adc sil, byte ptr [rbp - 0x80]
    rsi = t10;

    // 0x14122cdde: sbb sil, dil
    rsi = t10;

    // 0x14122cdeb: and r13, rcx
    r13 = t11;

    // 0x14122cdee: movzx ecx, sil
    rcx = t12;

    // 0x14122cdf2: shl rcx, 0x3c
    rcx = t13;

    // 0x14122cdf6: or r13, rcx
    r13 = t14;

    // 0x14122cdfe: mov r14, r9
    r14 = v6520;

    // 0x14122ce04: mov rbx, r9
    rbx = v6520;

    // 0x14122ce07: mov r8, r9
    r8 = v6520;

    // 0x14122ce18: mov rdx, rsi
    rdx = v6783;

    // 0x14122ce26: mov rcx, r9
    rcx = v6796;

    // 0x14122ce34: add rcx, r11
    rcx = v6809;

    // 0x14122ce37: mov r10, rcx
    r10 = v6813;

    // 0x14122ce3a: add rcx, rdx
    rcx = v6789;

    // 0x14122ce57: add r15, r15
    r15 = v6849;

    // 0x14122ce64: add rcx, rdi
    rcx = v6864;

    // 0x14122ce67: mov rdi, rcx
    rdi = v6866;

    // 0x14122ce6a: sub rcx, r15
    rcx = v6866;

    // 0x14122ce74: mov r15, r8
    r15 = v6767;

    // 0x14122ce9c: sub r13, r12
    r13 = t15;

    // 0x14122ce9f: sub r13, rax
    r13 = v6951;

    // 0x14122cea7: lea rbx, [rax + r12]
    rbx = v6662;

    // 0x14122ceab: add rbx, r13
    rbx = v6971;

    // 0x14122cebb: mov r14, rdx
    r14 = v6840;

    // 0x14122cecc: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4295;

    // 0x14122ced3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4375;

    // 0x14122ceec: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4833;

    // 0x14122cef3: mov r8, qword ptr [rbp - 0x110]
    r8 = v4861;

    // 0x14122cf58: sub r14, rax
    r14 = v7156;

    // 0x14122cf5b: sub r14, r13
    r14 = v7175;

    // 0x14122cf63: add r14, rbx
    r14 = v6973;

    // 0x14122cf77: mov r13, qword ptr [rbp - 0x40]
    r13 = v2924;

    // 0x14122cf7b: mov rax, r13
    rax = v7216;

    // 0x14122cf7e: xor rax, rdx
    rax = v7214;

    // 0x14122cf85: mov rcx, rax
    rcx = v7227;

    // 0x14122cf8c: mov rsi, rax
    rsi = v7227;

    // 0x14122cf99: mov r9, rsi
    r9 = v7256;

    // 0x14122cfa6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3404;

    // 0x14122cfad: mov r8, rsi
    r8 = v7267;

    // 0x14122cfb0: xor r8, rdi
    r8 = t16;

    // 0x14122cfb3: imul r8, rdi
    r8 = t17;

    // 0x14122cfb7: mov rcx, r8
    rcx = v7278;

    // 0x14122cfba: shr rcx, 0x3c
    rcx = t18;

    // 0x14122cfbe: mov rax, r8
    rax = v7278;

    // 0x14122cfc1: shr rax, 0x20
    rax = t19;

    // 0x14122cfc5: shr rax, cl
    rax = t20;

    // 0x14122cfd0: mov r10, r9
    r10 = v7311;

    // 0x14122cfd7: xor rax, r8
    rax = t21;

    // 0x14122cfda: imul rax, rdi
    rax = t22;

    // 0x14122cfe8: mov r8, rsi
    r8 = v7267;

    // 0x14122cfeb: xor r8, rdi
    r8 = t23;

    // 0x14122cfee: imul r8, rdi
    r8 = t24;

    // 0x14122cff2: mov rcx, r8
    rcx = v7353;

    // 0x14122cff5: shr rcx, 0x3c
    rcx = t25;

    // 0x14122cff9: mov rdx, r8
    rdx = v7353;

    // 0x14122cffc: shr rdx, 0x20
    rdx = t26;

    // 0x14122d000: shr rdx, cl
    rdx = t27;

    // 0x14122d003: xor rdx, r8
    rdx = t28;

    // 0x14122d006: imul rdx, rdi
    rdx = t29;

    // 0x14122d00a: xor rdx, rax
    rdx = t30;

    // 0x14122d017: mov r8, rsi
    r8 = v7267;

    // 0x14122d01a: xor r8, rdi
    r8 = t31;

    // 0x14122d01d: imul r8, rdi
    r8 = t32;

    // 0x14122d021: mov rcx, r8
    rcx = v7411;

    // 0x14122d024: shr rcx, 0x3c
    rcx = t33;

    // 0x14122d028: mov r9, r8
    r9 = v7411;

    // 0x14122d02b: shr r9, 0x20
    r9 = t34;

    // 0x14122d02f: shr r9, cl
    r9 = t35;

    // 0x14122d03c: xor rcx, rdx
    rcx = t36;

    // 0x14122d03f: xor r9, r8
    r9 = t37;

    // 0x14122d042: imul r9, rdi
    r9 = t38;

    // 0x14122d046: xor r9, rax
    r9 = t39;

    // 0x14122d053: xor r8, r9
    r8 = t40;

    // 0x14122d056: or r8, rcx
    r8 = t41;

    // 0x14122d063: mov rdi, rsi
    rdi = v7267;

    // 0x14122d066: xor rdi, rdx
    rdi = t42;

    // 0x14122d069: imul rdi, rdx
    rdi = t43;

    // 0x14122d06d: mov rcx, rdi
    rcx = v7494;

    // 0x14122d070: shr rcx, 0x3c
    rcx = t44;

    // 0x14122d074: mov r9, rdi
    r9 = v7494;

    // 0x14122d077: shr r9, 0x20
    r9 = t45;

    // 0x14122d07b: shr r9, cl
    r9 = t46;

    // 0x14122d07e: xor r9, rdi
    r9 = t47;

    // 0x14122d081: imul r9, rdx
    r9 = t48;

    // 0x14122d085: xor r9, rax
    r9 = t49;

    // 0x14122d092: xor rcx, r9
    rcx = t50;

    // 0x14122d0a7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2794;

    // 0x14122d0ae: mov r10, qword ptr [rbp - 0x38]
    r10 = v4930;

    // 0x14122d0c6: sub rdx, rdi
    rdx = v7588;

    // 0x14122d0d0: or rcx, r8
    rcx = t51;

    // 0x14122d0d3: sete r9b
    r9 = t52;

    // 0x14122d0d7: mov r15, r9
    r15 = v7616;

    // 0x14122d0e4: mov r9, rsi
    r9 = v7267;

    // 0x14122d0e7: xor r9, r8
    r9 = t53;

    // 0x14122d0ea: imul r9, r8
    r9 = t54;

    // 0x14122d0ee: mov rcx, r9
    rcx = v7631;

    // 0x14122d0f1: shr rcx, 0x3c
    rcx = t55;

    // 0x14122d0f5: mov r12, r9
    r12 = v7631;

    // 0x14122d0f8: shr r12, 0x20
    r12 = t56;

    // 0x14122d0fc: shr r12, cl
    r12 = t57;

    // 0x14122d109: mov r11, qword ptr [rbp - 0x30]
    r11 = v5069;

    // 0x14122d10d: mov r14, qword ptr [rbp - 0x48]
    r14 = v5257;

    // 0x14122d11c: xor r12, r9
    r12 = t58;

    // 0x14122d11f: imul r12, r8
    r12 = t59;

    // 0x14122d123: xor r12, rax
    r12 = t60;

    // 0x14122d12d: add rdx, rdi
    rdx = v7560;

    // 0x14122d130: mov rax, r12
    rax = v7706;

    // 0x14122d133: sub rax, rdx
    rax = v7732;

    // 0x14122d140: add rcx, rax
    rcx = t61;

    // 0x14122d147: add rcx, rdx
    rcx = v7724;

    // 0x14122d14a: mov r14, rcx
    r14 = v7756;

    // 0x14122d157: mov r10, rsi
    r10 = v7267;

    // 0x14122d15a: xor r10, rdx
    r10 = t62;

    // 0x14122d15d: imul r10, rdx
    r10 = t63;

    // 0x14122d161: mov rcx, r10
    rcx = v7777;

    // 0x14122d164: shr rcx, 0x3c
    rcx = t64;

    // 0x14122d168: mov rdi, r10
    rdi = v7777;

    // 0x14122d16b: shr rdi, 0x20
    rdi = t65;

    // 0x14122d16f: shr rdi, cl
    rdi = t66;

    // 0x14122d17c: mov r11, rsi
    r11 = v7267;

    // 0x14122d17f: xor r11, r8
    r11 = t67;

    // 0x14122d182: imul r11, r8
    r11 = t68;

    // 0x14122d186: mov rcx, r11
    rcx = v7817;

    // 0x14122d189: shr rcx, 0x3c
    rcx = t69;

    // 0x14122d18d: mov rax, r11
    rax = v7817;

    // 0x14122d190: shr rax, 0x20
    rax = t70;

    // 0x14122d194: shr rax, cl
    rax = t71;

    // 0x14122d197: xor rdi, r10
    rdi = t72;

    // 0x14122d19a: imul rdi, rdx
    rdi = t73;

    // 0x14122d19e: xor rax, r11
    rax = t74;

    // 0x14122d1a1: imul rax, r8
    rax = t75;

    // 0x14122d1a5: xor rdi, rax
    rdi = t76;

    // 0x14122d1b2: xor rdx, rdi
    rdx = t77;

    // 0x14122d1bf: mov r8, rsi
    r8 = v7267;

    // 0x14122d1c2: xor r8, rdi
    r8 = t78;

    // 0x14122d1c5: imul r8, rdi
    r8 = t79;

    // 0x14122d1c9: mov rcx, r8
    rcx = v7895;

    // 0x14122d1cc: shr rcx, 0x3c
    rcx = t80;

    // 0x14122d1d0: mov r10, r8
    r10 = v7895;

    // 0x14122d1d3: shr r10, 0x20
    r10 = t81;

    // 0x14122d1d7: shr r10, cl
    r10 = t82;

    // 0x14122d1da: xor r10, r8
    r10 = t83;

    // 0x14122d1dd: imul r10, rdi
    r10 = t84;

    // 0x14122d1e1: xor r10, rax
    r10 = t85;

    // 0x14122d1ee: xor rdi, r10
    rdi = t86;

    // 0x14122d1fb: mov r10, rsi
    r10 = v7267;

    // 0x14122d1fe: mov r8, rsi
    r8 = v7267;

    // 0x14122d201: xor r10, r9
    r10 = t87;

    // 0x14122d204: imul r10, r9
    r10 = t88;

    // 0x14122d208: mov rcx, r10
    rcx = v7964;

    // 0x14122d20b: shr rcx, 0x3c
    rcx = t89;

    // 0x14122d20f: mov r11, r10
    r11 = v7964;

    // 0x14122d212: shr r11, 0x20
    r11 = t90;

    // 0x14122d216: shr r11, cl
    r11 = t91;

    // 0x14122d219: or rdi, rdx
    rdi = t92;

    // 0x14122d21c: xor r11, r10
    r11 = t93;

    // 0x14122d21f: imul r11, r9
    r11 = t94;

    // 0x14122d223: xor r11, rax
    r11 = t95;

    // 0x14122d230: xor rcx, r11
    rcx = t96;

    // 0x14122d233: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2911;

    // 0x14122d245: sub r12, r14
    r12 = v8038;

    // 0x14122d253: or rcx, rdi
    rcx = t97;

    // 0x14122d25b: sete cl
    rcx = t98;

    // 0x14122d260: mov r15, rcx
    r15 = v8076;

    // 0x14122d271: xor r8, rdx
    r8 = t99;

    // 0x14122d274: imul r8, rdx
    r8 = t100;

    // 0x14122d278: mov rcx, r8
    rcx = v8105;

    // 0x14122d27b: shr rcx, 0x3c
    rcx = t101;

    // 0x14122d27f: mov rsi, r8
    rsi = v8105;

    // 0x14122d282: shr rsi, 0x20
    rsi = t102;

    // 0x14122d286: shr rsi, cl
    rsi = t103;

    // 0x14122d289: xor rsi, r8
    rsi = t104;

    // 0x14122d28c: imul rsi, rdx
    rsi = t105;

    // 0x14122d290: xor rsi, rax
    rsi = t106;

    // 0x14122d29a: mov rax, rsi
    rax = v8145;

    // 0x14122d29d: sub rax, r14
    rax = v8163;

    // 0x14122d2a0: mov r8, r14
    r8 = v7764;

    // 0x14122d2aa: sub rax, r12
    rax = v8165;

    // 0x14122d2b7: add r14, rax
    r14 = t107;

    // 0x14122d2c4: mov rbx, r13
    rbx = v7216;

    // 0x14122d2c7: xor rbx, r10
    rbx = v8204;

    // 0x14122d2ce: mov rcx, rbx
    rcx = v8215;

    // 0x14122d2d5: mov r11, rbx
    r11 = v8215;

    // 0x14122d2e9: mov rax, r13
    rax = v7216;

    // 0x14122d2ec: xor rax, rsi
    rax = v8244;

    // 0x14122d2f3: mov rcx, rax
    rcx = v8255;

    // 0x14122d2fa: mov rdx, rax
    rdx = v8255;

    // 0x14122d301: shr rdx, cl
    rdx = v8270;

    // 0x14122d32c: mov rsi, r13
    rsi = v7216;

    // 0x14122d32f: mov rdi, r13
    rdi = v7216;

    // 0x14122d332: xor rsi, rax
    rsi = v8322;

    // 0x14122d339: mov rcx, rsi
    rcx = v8335;

    // 0x14122d340: mov r11, rsi
    r11 = v8335;

    // 0x14122d365: mov r13, qword ptr [rbp - 0x60]
    r13 = v2892;

    // 0x14122d373: add r11, r8
    r11 = v8173;

    // 0x14122d380: sub rsi, r11
    rsi = v8416;

    // 0x14122d39e: mov rax, rdi
    rax = v8326;

    // 0x14122d3a1: mov r8, rdi
    r8 = v8326;

    // 0x14122d3a4: xor rax, r9
    rax = v8452;

    // 0x14122d3ab: mov rcx, rax
    rcx = v8465;

    // 0x14122d3b2: mov r10, rax
    r10 = v8465;

    // 0x14122d3c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v5405;

    // 0x14122d3ca: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7195;

    // 0x14122d3fc: mov r13, rcx
    r13 = v8552;

    // 0x14122d409: mov rdi, r8
    rdi = v8456;

    // 0x14122d40c: xor rdi, rax
    rdi = v8561;

    // 0x14122d413: mov rcx, rdi
    rcx = v8572;

    // 0x14122d41a: mov r8, rdi
    r8 = v8572;

    // 0x14122d432: mov rax, r8
    rax = v8612;

    // 0x14122d435: sub rax, qword ptr [rbp - 0x88]
    rax = v8630;

    // 0x14122d43c: sub rax, r12
    rax = v8632;

    // 0x14122d43f: sub rax, r14
    rax = v8640;

    // 0x14122d442: sub rax, rsi
    rax = v8648;

    // 0x14122d452: add r11, qword ptr [rbp - 0xf8]
    r11 = v3352;

    // 0x14122d459: add r11, rsi
    r11 = v8674;

    // 0x14122d46d: add rax, rcx
    rax = v8692;

    // 0x14122d486: mov rax, qword ptr [rbp - 0x98]
    rax = v7706;

    // 0x14122d48d: sub rax, qword ptr [rbp - 0x70]
    rax = t108;

    // 0x14122d49b: add rbx, rax
    rbx = t109;

    // 0x14122d4ad: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3404;

    // 0x14122d4b4: mov r11, qword ptr [rbp - 0x140]
    r11 = v3391;

    // 0x14122d4bb: sub r8, r11
    r8 = t110;

    // 0x14122d4be: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7570;

    // 0x14122d4c9: add r8, r11
    r8 = v8757;

    // 0x14122d4cc: mov rax, qword ptr [rbp - 0xc8]
    rax = v3365;

    // 0x14122d4d3: sub rax, r8
    rax = t111;

    // 0x14122d4d6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6664;

    // 0x14122d4e2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5805;

    // 0x14122d4e6: add rdx, rsi
    rdx = v8808;

    // 0x14122d4f0: mov r15, qword ptr [rbp - 0x48]
    r15 = v7677;

    // 0x14122d50d: add r12, rdi
    r12 = v8858;

    // 0x14122d514: sub rdi, r12
    rdi = v8751;

    // 0x14122d521: add rcx, rdi
    rcx = v8880;

    // 0x14122d52c: or r15, qword ptr [rbp - 0x38]
    r15 = v8048;

    // 0x14122d530: or r15, qword ptr [rbp - 0x68]
    r15 = v8076;

    // 0x14122d534: mov rsi, r15
    rsi = v8912;

    // 0x14122d53b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3378;

    // 0x14122d542: sub r9, r8
    r9 = t112;

    // 0x14122d545: add r8, rsi
    r8 = v8773;

    // 0x14122d548: sub r9, rsi
    r9 = v8927;

    // 0x14122d54b: sub rax, rsi
    rax = v8783;

    // 0x14122d54e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8426;

    // 0x14122d556: add r8, r9
    r8 = v8935;

    // 0x14122d559: sub rax, r9
    rax = v8951;

    // 0x14122d560: add rax, r8
    rax = v8965;

    // 0x14122d563: mov r10, qword ptr [rbp - 0x130]
    r10 = v2673;

    // 0x14122d56a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8704;

    // 0x14122d575: or r15, r14
    r15 = v8767;

    // 0x14122d578: mov rax, qword ptr [rbp - 0x138]
    rax = v3879;

    // 0x14122d593: mov rsi, r15
    rsi = v9019;

    // 0x14122d596: mov rax, qword ptr [rbp - 0x148]
    rax = v3463;

    // 0x14122d5a1: mov r9, r8
    r9 = v9038;

    // 0x14122d5a4: sub r9, rsi
    r9 = v9054;

    // 0x14122d5ab: sub rax, rsi
    rax = v9048;

    // 0x14122d5ae: sub rax, r9
    rax = v9068;

    // 0x14122d5b1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5230;

    // 0x14122d5b8: add rsi, rdx
    rsi = v9084;

    // 0x14122d5bb: add rsi, r9
    rsi = v9064;

    // 0x14122d5c2: add rsi, rax
    rsi = v9102;

    // 0x14122d5d3: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x14122d5da: sub r11, rsi
    r11 = t113;

    // 0x14122d5e7: add r9, r11
    r9 = t114;

    // 0x14122d603: or rsi, r13
    rsi = v9175;

    // 0x14122d60a: imul r9, rsi
    r9 = v9146;

    // 0x14122d60e: add r11, r9
    r11 = t115;

    // 0x14122d622: mov rax, qword ptr [rbp - 0xd0]
    rax = v3404;

    // 0x14122d629: sub rax, r9
    rax = t116;

    // 0x14122d636: add r11, rax
    r11 = t117;

    // 0x14122d639: imul r11, rsi
    r11 = v9244;

    // 0x14122d64a: add rsi, r11
    rsi = t118;

    // 0x14122d65e: mov r9, qword ptr [rbp - 0x150]
    r9 = v3417;

    // 0x14122d665: imul rsi, r9
    rsi = t119;

    // 0x14122d669: mov rax, qword ptr [rbp - 0xf0]
    rax = v3209;

    // 0x14122d670: add r9, rax
    r9 = v9287;

    // 0x14122d673: add rsi, rax
    rsi = v9289;

    // 0x14122d67a: sub r8, r9
    r8 = v9038;

    // 0x14122d681: sub rsi, r9
    rsi = v9303;

    // 0x14122d684: sub rsi, r8
    rsi = v9327;

    // 0x14122d687: mov r14, rdx
    r14 = v9084;

    // 0x14122d68a: add r9, rdx
    r9 = v9084;

    // 0x14122d68d: add r9, r8
    r9 = v9323;

    // 0x14122d694: add r9, rsi
    r9 = v9361;

    // 0x14122d69e: mov r13, r10
    r13 = v8993;

    // 0x14122d6a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8810;

    // 0x14122d6a5: mov rax, qword ptr [rbp - 0xc8]
    rax = v8839;

    // 0x14122d6ac: lea rsi, [rcx + rax]
    rsi = v9386;

    // 0x14122d6cc: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x14122d6d6: sub r9, rax
    r9 = v9417;

    // 0x14122d6d9: sub r9, r8
    r9 = v9425;

    // 0x14122d6e9: mov r9, qword ptr [rbp - 0x10]
    r9 = v8793;

    // 0x14122d6ed: add r9, rax
    r9 = v9388;

    // 0x14122d6f0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7156;

    // 0x14122d6f7: sub rdx, r9
    rdx = v9461;

    // 0x14122d6fa: mov r9, qword ptr [rbp - 0x40]
    r9 = v2924;

    // 0x14122d701: sub r9, rax
    r9 = v9473;

    // 0x14122d704: add rsi, r8
    rsi = v9390;

    // 0x14122d707: sub rdx, r8
    rdx = v9463;

    // 0x14122d70a: sub r9, r8
    r9 = v9481;

    // 0x14122d70d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8076;

    // 0x14122d715: add rsi, r11
    rsi = v9489;

    // 0x14122d718: sub rdx, r11
    rdx = v9497;

    // 0x14122d71b: sub r9, r11
    r9 = v9505;

    // 0x14122d71e: mov r11, qword ptr [rbp - 0x30]
    r11 = v8426;

    // 0x14122d726: add rsi, rdx
    rsi = v9519;

    // 0x14122d729: sub r9, rdx
    r9 = v9535;

    // 0x14122d72c: mov rax, qword ptr [rbp - 0x50]
    rax = v8559;

    // 0x14122d734: add r9, rsi
    r9 = v9549;

    // 0x14122d752: mov r8, qword ptr [rbp - 0x158]
    r8 = v3482;

    // 0x14122d75d: sub rdx, r15
    rdx = v9599;

    // 0x14122d76d: sub r8, r15
    r8 = v9607;

    // 0x14122d770: add r15, r14
    r15 = v9343;

    // 0x14122d777: mov r9, r11
    r9 = v9543;

    // 0x14122d77a: sub r8, rsi
    r8 = v9631;

    // 0x14122d77d: add r15, rsi
    r15 = v9647;

    // 0x14122d780: mov r11, rax
    r11 = v9565;

    // 0x14122d787: add r15, r8
    r15 = v9671;

    // 0x14122d791: add rbx, qword ptr [rbp - 0x70]
    rbx = v7311;

    // 0x14122d7a2: mov rax, qword ptr [rbp - 0x38]
    rax = v8048;

    // 0x14122d7aa: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8145;

    // 0x14122d7b1: sub rsi, rbx
    rsi = t120;

    // 0x14122d7b4: sub rsi, rdx
    rsi = v9720;

    // 0x14122d7b7: mov r8, rsi
    r8 = v9728;

    // 0x14122d7c4: add rsi, r8
    rsi = t121;

    // 0x14122d7cb: mov r14, rcx
    r14 = v9513;

    // 0x14122d7ce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8612;

    // 0x14122d7d5: sub rcx, rdx
    rcx = v9756;

    // 0x14122d7d8: sub rcx, rsi
    rcx = v9764;

    // 0x14122d7ef: add rbx, rdx
    rbx = v9790;

    // 0x14122d7f2: add rbx, rsi
    rbx = v9798;

    // 0x14122d806: add rdx, r8
    rdx = v9816;

    // 0x14122d810: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8890;

    // 0x14122d814: sub rdi, rbx
    rdi = v8872;

    // 0x14122d821: add rcx, rdi
    rcx = v9857;

    // 0x14122d828: sub rdi, rcx
    rdi = v9849;

    // 0x14122d835: add rdx, rdi
    rdx = v9879;

    // 0x14122d83c: sub rdi, rdx
    rdi = v9871;

    // 0x14122d849: add rsi, rdi
    rsi = v9901;

    // 0x14122d850: sub rdi, rsi
    rdi = v9893;

    // 0x14122d85d: add r8, rdi
    r8 = v9923;

    // 0x14122d864: add r12, qword ptr [rbp - 0x160]
    r12 = v3331;

    // 0x14122d86b: add r12, rbx
    r12 = v9937;

    // 0x14122d86e: add r12, rcx
    r12 = v9945;

    // 0x14122d871: add r12, rdx
    r12 = v9953;

    // 0x14122d874: add r12, rsi
    r12 = v9961;

    // 0x14122d877: add r12, r8
    r12 = v9969;

    // 0x14122d88b: mov r12, r13
    r12 = v9384;

    // 0x14122d895: pop rbp
    rbp = v2057;

    // 0x140436795: mov rsp, r12
    rsp = v10003;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8985;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9106;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9204;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9266;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9365;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9571;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9675;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404367a5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t122;
    *(uint8_t*)0x7fff001fee4e = t123;
    *(uint8_t*)0x7fff001fee4d = t124;
    *(uint8_t*)0x7fff001fee4c = t125;
    *(uint8_t*)0x7fff001fee4b = t126;
    *(uint8_t*)0x7fff001fee4a = t127;
    *(uint8_t*)0x7fff001fee49 = t128;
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
    *(uint8_t*)0x7fff001fee77 = t129;
    *(uint8_t*)0x7fff001fee76 = t130;
    *(uint8_t*)0x7fff001fee75 = t131;
    *(uint8_t*)0x7fff001fee74 = t132;
    *(uint8_t*)0x7fff001fee73 = t133;
    *(uint8_t*)0x7fff001fee72 = t134;
    *(uint8_t*)0x7fff001fee71 = t135;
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
    *(uint8_t*)0x7fff001fee97 = t136;
    *(uint8_t*)0x7fff001fee96 = t137;
    *(uint8_t*)0x7fff001fee95 = t138;
    *(uint8_t*)0x7fff001fee94 = t139;
    *(uint8_t*)0x7fff001fee93 = t140;
    *(uint8_t*)0x7fff001fee92 = t141;
    *(uint8_t*)0x7fff001fee91 = t142;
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
    *(uint8_t*)0x7fff001feecf = t143;
    *(uint8_t*)0x7fff001feece = t144;
    *(uint8_t*)0x7fff001feecd = t145;
    *(uint8_t*)0x7fff001feecc = t146;
    *(uint8_t*)0x7fff001feecb = t147;
    *(uint8_t*)0x7fff001feeca = t148;
    *(uint8_t*)0x7fff001feec9 = t149;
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
    *(uint8_t*)0x7fff001fee27 = t150;
    *(uint8_t*)0x7fff001fee26 = t151;
    *(uint8_t*)0x7fff001fee25 = t152;
    *(uint8_t*)0x7fff001fee24 = t153;
    *(uint8_t*)0x7fff001fee23 = t154;
    *(uint8_t*)0x7fff001fee22 = t155;
    *(uint8_t*)0x7fff001fee21 = t156;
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
    *(uint8_t*)0x7fff001fef2f = t157;
    *(uint8_t*)0x7fff001fef2e = t158;
    *(uint8_t*)0x7fff001fef2d = t159;
    *(uint8_t*)0x7fff001fef2c = t160;
    *(uint8_t*)0x7fff001fef2b = t161;
    *(uint8_t*)0x7fff001fef2a = t162;
    *(uint8_t*)0x7fff001fef29 = t163;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t164;
    *(uint8_t*)0x7fff001fef3e = t165;
    *(uint8_t*)0x7fff001fef3d = t166;
    *(uint8_t*)0x7fff001fef3c = t167;
    *(uint8_t*)0x7fff001fef3b = t168;
    *(uint8_t*)0x7fff001fef3a = t169;
    *(uint8_t*)0x7fff001fef39 = t170;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t171;
    *(uint8_t*)0x7fff001fef46 = t172;
    *(uint8_t*)0x7fff001fef45 = t173;
    *(uint8_t*)0x7fff001fef44 = t174;
    *(uint8_t*)0x7fff001fef43 = t175;
    *(uint8_t*)0x7fff001fef42 = t176;
    *(uint8_t*)0x7fff001fef41 = t177;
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
    *(uint8_t*)0x7fff001fef67 = t178;
    *(uint8_t*)0x7fff001fef66 = t179;
    *(uint8_t*)0x7fff001fef65 = t180;
    *(uint8_t*)0x7fff001fef64 = t181;
    *(uint8_t*)0x7fff001fef63 = t182;
    *(uint8_t*)0x7fff001fef62 = t183;
    *(uint8_t*)0x7fff001fef61 = t184;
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
    *(uint8_t*)0x7fff001fef97 = t185;
    *(uint8_t*)0x7fff001fef96 = t186;
    *(uint8_t*)0x7fff001fef95 = t187;
    *(uint8_t*)0x7fff001fef94 = t188;
    *(uint8_t*)0x7fff001fef93 = t189;
    *(uint8_t*)0x7fff001fef92 = t190;
    *(uint8_t*)0x7fff001fef91 = t191;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t192;
    *(uint8_t*)0x7fff001fef9e = t193;
    *(uint8_t*)0x7fff001fef9d = t194;
    *(uint8_t*)0x7fff001fef9c = t195;
    *(uint8_t*)0x7fff001fef9b = t196;
    *(uint8_t*)0x7fff001fef9a = t197;
    *(uint8_t*)0x7fff001fef99 = t198;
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
    *(uint8_t*)0x7fff001fefb7 = t199;
    *(uint8_t*)0x7fff001fefb6 = t200;
    *(uint8_t*)0x7fff001fefb5 = t201;
    *(uint8_t*)0x7fff001fefb4 = t202;
    *(uint8_t*)0x7fff001fefb3 = t203;
    *(uint8_t*)0x7fff001fefb2 = t204;
    *(uint8_t*)0x7fff001fefb1 = t205;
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

    // 0x140415155: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412b0d51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412b0d62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14122c272: push rbp
    *(uint8_t*)0x7fff001fee37 = t178;
    *(uint8_t*)0x7fff001fee36 = t179;
    *(uint8_t*)0x7fff001fee35 = t180;
    *(uint8_t*)0x7fff001fee34 = t181;
    *(uint8_t*)0x7fff001fee33 = t182;
    *(uint8_t*)0x7fff001fee32 = t183;
    *(uint8_t*)0x7fff001fee31 = t184;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14122c2aa: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x14122c2ae: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14122c2cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x99a3ae454504bf31;

    // 0x14122c2d2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14122c2e3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x99a3ae454504bf32;

    // 0x14122c2f7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbf2110ccfd4e6f5a;

    // 0x14122c2fe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2911;

    // 0x14122c314: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbf2110ccfd4e6f59;

    // 0x14122c317: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x16;
    *(uint8_t*)0x7fff001fee0e = 0x46;
    *(uint8_t*)0x7fff001fee0d = 0x29;
    *(uint8_t*)0x7fff001fee0c = 0xa9;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0x6;
    *(uint8_t*)0x7fff001fee09 = 0x71;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x14122c3a4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2924;

    // 0x14122c3cd: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3025;

    // 0x14122c3eb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xfc;
    *(uint8_t*)0x7fff001fed55 = 0x73;
    *(uint8_t*)0x7fff001fed54 = 0xe6;
    *(uint8_t*)0x7fff001fed53 = 0xfe;
    *(uint8_t*)0x7fff001fed52 = 0xcc;
    *(uint8_t*)0x7fff001fed51 = 0x90;
    *(uint64_t*)0x7fff001fed50 = v3189;

    // 0x14122c441: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x813819ecf3ea43aa;

    // 0x14122c451: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3305;

    // 0x14122c46b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3331;

    // 0x14122c47f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x9;
    *(uint8_t*)0x7fff001fed3e = 0xc4;
    *(uint8_t*)0x7fff001fed3d = 0xb6;
    *(uint8_t*)0x7fff001fed3c = 0xd7;
    *(uint8_t*)0x7fff001fed3b = 0xae;
    *(uint8_t*)0x7fff001fed3a = 0xc9;
    *(uint8_t*)0x7fff001fed39 = 0xf2;
    *(uint64_t*)0x7fff001fed38 = v3352;

    // 0x14122c48b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t206;
    *(uint8_t*)0x7fff001fed6e = t207;
    *(uint8_t*)0x7fff001fed6d = t208;
    *(uint8_t*)0x7fff001fed6c = t209;
    *(uint8_t*)0x7fff001fed6b = t210;
    *(uint8_t*)0x7fff001fed6a = t211;
    *(uint8_t*)0x7fff001fed69 = t212;
    *(uint64_t*)0x7fff001fed68 = v3365;

    // 0x14122c497: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3378;

    // 0x14122c4a3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t213;
    *(uint8_t*)0x7fff001fecf6 = t214;
    *(uint8_t*)0x7fff001fecf5 = t215;
    *(uint8_t*)0x7fff001fecf4 = t216;
    *(uint8_t*)0x7fff001fecf3 = t217;
    *(uint8_t*)0x7fff001fecf2 = t218;
    *(uint8_t*)0x7fff001fecf1 = t219;
    *(uint64_t*)0x7fff001fecf0 = v3391;

    // 0x14122c4b2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t220;
    *(uint8_t*)0x7fff001fed66 = t221;
    *(uint8_t*)0x7fff001fed65 = t222;
    *(uint8_t*)0x7fff001fed64 = t223;
    *(uint8_t*)0x7fff001fed63 = t224;
    *(uint8_t*)0x7fff001fed62 = t225;
    *(uint8_t*)0x7fff001fed61 = t226;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x14122c4c1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t227;
    *(uint8_t*)0x7fff001fece6 = t228;
    *(uint8_t*)0x7fff001fece5 = t229;
    *(uint8_t*)0x7fff001fece4 = t230;
    *(uint8_t*)0x7fff001fece3 = t231;
    *(uint8_t*)0x7fff001fece2 = t232;
    *(uint8_t*)0x7fff001fece1 = t233;
    *(uint64_t*)0x7fff001fece0 = v3417;

    // 0x14122c4c8: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t234;

    // 0x14122c4d0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t235;
    *(uint8_t*)0x7fff001fedce = t236;
    *(uint8_t*)0x7fff001fedcd = t237;
    *(uint8_t*)0x7fff001fedcc = t238;
    *(uint8_t*)0x7fff001fedcb = t168;
    *(uint8_t*)0x7fff001fedca = t169;
    *(uint8_t*)0x7fff001fedc9 = t170;
    *(uint64_t*)0x7fff001fedc8 = v3431;

    // 0x14122c4ef: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3209;

    // 0x14122c4f9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t239;
    *(uint8_t*)0x7fff001fecee = t240;
    *(uint8_t*)0x7fff001feced = t241;
    *(uint8_t*)0x7fff001fecec = t242;
    *(uint8_t*)0x7fff001feceb = t243;
    *(uint8_t*)0x7fff001fecea = t244;
    *(uint8_t*)0x7fff001fece9 = t245;
    *(uint64_t*)0x7fff001fece8 = v3463;

    // 0x14122c503: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t246;
    *(uint8_t*)0x7fff001fecde = t247;
    *(uint8_t*)0x7fff001fecdd = t248;
    *(uint8_t*)0x7fff001fecdc = t249;
    *(uint8_t*)0x7fff001fecdb = t250;
    *(uint8_t*)0x7fff001fecda = t251;
    *(uint8_t*)0x7fff001fecd9 = t252;
    *(uint64_t*)0x7fff001fecd8 = v3482;

    // 0x14122c513: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2956;

    // 0x14122c51b: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3524;

    // 0x14122c544: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c55c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3450;

    // 0x14122c564: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c58c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3676;

    // 0x14122c59a: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3704;

    // 0x14122c5a7: cmp edx, edi
    *(bytes<0>*)<sym> = 0x20;

    // 0x14122c5b8: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c61c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x8d;
    *(uint8_t*)0x7fff001fecfe = 0x9c;
    *(uint8_t*)0x7fff001fecfd = 0xd0;
    *(uint8_t*)0x7fff001fecfc = 0x23;
    *(uint8_t*)0x7fff001fecfb = 0x6d;
    *(uint8_t*)0x7fff001fecfa = 0xcd;
    *(uint8_t*)0x7fff001fecf9 = 0x8f;
    *(uint64_t*)0x7fff001fecf8 = v3879;

    // 0x14122c640: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2892;

    // 0x14122c64b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3940;

    // 0x14122c658: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3959;

    // 0x14122c663: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3980;

    // 0x14122c67a: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x400;

    // 0x14122c696: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x18000;

    // 0x14122c69b: cmp esi, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x14122c6b5: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x14122c6cf: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v4137;

    // 0x14122c6e4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x1f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xe8;
    *(uint64_t*)0x7fff001fed10 = v4167;

    // 0x14122c6f4: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb2;

    // 0x14122c70f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x14122c723: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x14122c740: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4295;

    // 0x14122c774: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4375;

    // 0x14122c790: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x14122c7b1: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c7e5: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c805: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c823: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c82b: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c836: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c84a: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x12;

    // 0x14122c865: cmp esi, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x14122c878: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x14122c89b: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v4833;

    // 0x14122c8b1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x1f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xe8;
    *(uint64_t*)0x7fff001fed20 = v4861;

    // 0x14122c8c8: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x86;
    *(uint8_t*)0x7fff001fed4a = 0xf9;
    *(uint8_t*)0x7fff001fed49 = 0x8c;
    *(uint8_t*)0x7fff001fed48 = 0xce;
    *(uint32_t*)0x7fff001fed48 = 0x86f98cce;

    // 0x14122c8e8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe5f5e0c12239bae2;

    // 0x14122c90d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4930;

    // 0x14122c96e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5069;

    // 0x14122c983: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xbc;

    // 0x14122c997: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c9e4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5230;

    // 0x14122c9f1: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5257;

    // 0x14122ca6d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5405;

    // 0x14122ca81: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5430;

    // 0x14122caf5: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cb02: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5602;

    // 0x14122cb39: cmp r10, r9
    *(bytes<0>*)<sym> = v5492;

    // 0x14122cb40: cmp rcx, r9
    *(bytes<0>*)<sym> = v5576;

    // 0x14122cb69: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cb80: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5805;

    // 0x14122cbae: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5863;

    // 0x14122cbd6: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5909;

    // 0x14122cc1f: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cc25: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14122cc2e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cc40: movups xmmword ptr [r14 + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14122cc65: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint64_t*)0x7fff001fedd8 = v6141;

    // 0x14122cca1: cmp qword ptr [rbp - 0x108], rcx
    *(bytes<0>*)<sym> = v5863;

    // 0x14122ccc0: mov qword ptr [r12 + rdi], rax
    *(uint8_t*)0x7fff001fecc7 = 0x1e;
    *(uint8_t*)0x7fff001fecc6 = 0xf1;
    *(uint8_t*)0x7fff001fecc5 = 0xe9;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0xfb;
    *(uint8_t*)0x7fff001fecc2 = 0xa4;
    *(uint64_t*)0x7fff001fecc0 = v6254;

    // 0x14122ccc4: cmp r8, rcx
    *(bytes<0>*)<sym> = v5927;

    // 0x14122ccd7: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cce0: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cd0c: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cd1a: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cd5f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x8c;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0x26;
    *(uint8_t*)0x7fff001fed84 = 0xd6;
    *(uint8_t*)0x7fff001fed83 = 0x46;
    *(uint8_t*)0x7fff001fed82 = 0x2b;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v6500;

    // 0x14122cd75: lea edx, [rsi*8]
    *(bytes<0>*)<sym> = t253;

    // 0x14122cd87: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0xde;

    // 0x14122cd8d: lea eax, [rax + rsi*4]
    *(bytes<0>*)<sym> = t254;

    // 0x14122cda0: and edx, eax
    *(bytes<0>*)<sym> = t255;

    // 0x14122cda2: and ecx, eax
    *(bytes<0>*)<sym> = t255;

    // 0x14122cda4: and eax, r13d
    *(bytes<0>*)<sym> = t256;

    // 0x14122cdb4: shr eax, 0x1b
    *(bytes<0>*)<sym> = t257;

    // 0x14122cdca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6664;

    // 0x14122cdd3: shr esi, 0x1c
    *(bytes<0>*)<sym> = t258;

    // 0x14122cdd6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cddc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cdee: movzx ecx, sil
    *(bytes<0>*)<sym> = t259;
    *(bytes<0>*)<sym> = t260;

    // 0x14122cec5: cmp r11, r10
    *(bytes<0>*)<sym> = v6809;

    // 0x14122cee6: cmp rdx, r10
    *(bytes<0>*)<sym> = v6840;

    // 0x14122cf01: mov word ptr [r8 + rsi], r9w
    *(uint8_t*)0x7fff001fecc1 = 0x8c;
    *(uint16_t*)0x7fff001fecc0 = 0x8cce;

    // 0x14122cf27: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cf3a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cf51: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xb3;
    *(uint8_t*)0x7fff001fed7e = 0x9f;
    *(uint8_t*)0x7fff001fed7d = 0x95;
    *(uint8_t*)0x7fff001fed7c = 0x76;
    *(uint8_t*)0x7fff001fed7b = 0xfa;
    *(uint8_t*)0x7fff001fed7a = 0xf3;
    *(uint8_t*)0x7fff001fed79 = 0x81;
    *(uint64_t*)0x7fff001fed78 = v7156;

    // 0x14122cf66: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x13;
    *(uint8_t*)0x7fff001feda6 = 0xd7;
    *(uint8_t*)0x7fff001feda5 = 0x55;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0x38;
    *(uint8_t*)0x7fff001feda2 = 0xd2;
    *(uint8_t*)0x7fff001feda1 = 0x42;
    *(uint64_t*)0x7fff001feda0 = v7195;

    // 0x14122cfd3: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x60;
    *(uint8_t*)0x7fff001fedc6 = 0xf7;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0x39;
    *(uint8_t*)0x7fff001fedc3 = 0xc0;
    *(uint8_t*)0x7fff001fedc2 = 0x6b;
    *(uint8_t*)0x7fff001fedc1 = 0x46;
    *(uint64_t*)0x7fff001fedc0 = v7311;

    // 0x14122d0b5: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7570;

    // 0x14122d111: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7664;

    // 0x14122d118: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7677;

    // 0x14122d126: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t261;
    *(uint8_t*)0x7fff001fed9e = t262;
    *(uint8_t*)0x7fff001fed9d = t263;
    *(uint8_t*)0x7fff001fed9c = t264;
    *(uint8_t*)0x7fff001fed9b = t265;
    *(uint8_t*)0x7fff001fed9a = t266;
    *(uint8_t*)0x7fff001fed99 = t267;
    *(uint64_t*)0x7fff001fed98 = v7706;

    // 0x14122d24b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8048;

    // 0x14122d263: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8076;

    // 0x14122d293: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t268;
    *(uint8_t*)0x7fff001fed96 = t269;
    *(uint8_t*)0x7fff001fed95 = t270;
    *(uint8_t*)0x7fff001fed94 = t271;
    *(uint8_t*)0x7fff001fed93 = t272;
    *(uint8_t*)0x7fff001fed92 = t273;
    *(uint8_t*)0x7fff001fed91 = t274;
    *(uint64_t*)0x7fff001fed90 = v8145;

    // 0x14122d2a3: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7764;

    // 0x14122d386: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8426;

    // 0x14122d3d1: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v8498;

    // 0x14122d3ec: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd87d117809da1a7a;

    // 0x14122d42e: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x71;
    *(uint8_t*)0x7fff001fedd6 = 0xab;
    *(uint8_t*)0x7fff001fedd5 = 0xb0;
    *(uint8_t*)0x7fff001fedd4 = 0xf6;
    *(uint8_t*)0x7fff001fedd3 = 0xd1;
    *(uint8_t*)0x7fff001fedd2 = 0x38;
    *(uint8_t*)0x7fff001fedd1 = 0xc7;
    *(uint64_t*)0x7fff001fedd0 = v8612;

    // 0x14122d470: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xfc;
    *(uint8_t*)0x7fff001fee16 = 0x26;
    *(uint8_t*)0x7fff001fee15 = 0x71;
    *(uint8_t*)0x7fff001fee14 = 0x24;
    *(uint8_t*)0x7fff001fee13 = 0x1b;
    *(uint8_t*)0x7fff001fee12 = 0x46;
    *(uint8_t*)0x7fff001fee11 = 0x3f;
    *(uint64_t*)0x7fff001fee10 = v8704;

    // 0x14122d4de: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8793;

    // 0x14122d4e9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x13;
    *(uint8_t*)0x7fff001fee1e = 0xd7;
    *(uint8_t*)0x7fff001fee1d = 0x55;
    *(uint8_t*)0x7fff001fee1c = 0x1e;
    *(uint8_t*)0x7fff001fee1b = 0x38;
    *(uint8_t*)0x7fff001fee1a = 0xd2;
    *(uint8_t*)0x7fff001fee19 = 0x42;
    *(uint64_t*)0x7fff001fee18 = v8810;

    // 0x14122d4f8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8839;

    // 0x14122d528: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8890;

    // 0x14122d56e: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x26;
    *(uint8_t*)0x7fff001fee45 = 0x71;
    *(uint8_t*)0x7fff001fee44 = 0x24;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0x46;
    *(uint8_t*)0x7fff001fee41 = 0x3f;
    *(uint64_t*)0x7fff001fee40 = v8995;

    // 0x14122d571: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v8985;

    // 0x14122d5c5: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9106;

    // 0x14122d606: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8559;

    // 0x14122d611: mov qword ptr [r10 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
    *(uint64_t*)0x7fff001fee90 = v9204;

    // 0x14122d64d: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t289;
    *(uint8_t*)0x7fff001feece = t290;
    *(uint8_t*)0x7fff001feecd = t291;
    *(uint8_t*)0x7fff001feecc = t292;
    *(uint8_t*)0x7fff001feecb = t293;
    *(uint8_t*)0x7fff001feeca = t294;
    *(uint8_t*)0x7fff001feec9 = t295;
    *(uint64_t*)0x7fff001feec8 = v9266;

    // 0x14122d697: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9365;

    // 0x14122d737: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v9571;

    // 0x14122d78a: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9675;

    // 0x14122d809: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5c;
    *(uint8_t*)0x7fff001fefde = 0x32;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0x28;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0x62;
    *(uint64_t*)0x7fff001fefd8 = v9828;

    // 0x140436798: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x14043679d;

    // 0x1404367a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1404367a9;

    // 0x13d7551e38d25648: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0x0;
```
