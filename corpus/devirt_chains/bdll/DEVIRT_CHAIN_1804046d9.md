# Devirtualized pseudocode — chain bdll_1804046d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804046d9` |
| seed | `0xf935e101c7ccf236` |
| insns_emulated | `961` |
| expected_insns | `869` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 1192 |
| stmts after lifting | 2041 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x930a556789971663
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3099 + v2957)
    t3 = (v3101 + v2957)
    t4 = (v3114 + v3198)
    t5 = (v3346 - v3032)
    t6 = -(v3676)
    t7 = (v3678 - v3665)
    t8 = (v3694 + v3686)
    t9 = (v3715 + v3676)
   t10 = (v3717 + v3665)
   t11 = (v2809 - v3771)
   t12 = (v3773 - v3800)
   t13 = (v3815 + v3807)
   t14 = (v3800 + v3771)
   t15 = (v5629 - v5631)
   t16 = -(v5660)
   t17 = (v5660 + v5672)
   t18 = (v5846 - v5695)
   t19 = (v5848 - v5631)
   t20 = (v6108 - v5695)
   t21 = -(v6164)
   t22 = (v6222 - v6242)
   t23 = (v6322 - v6242)
   t24 = (v6340 - v6242)
   t25 = (v6242 + v6297)
   t26 = (v6332 + v6374)
   t27 = (v6388 + v6404)
   t28 = (v6441 + v6439)
   t29 = (v6443 - v6491)
   t30 = (v6668 + v6670)
   t31 = (v6672 + v3198)
   t32 = (v6511 - v6708)
   t33 = (v6712 + v6720)
   t34 = (v6519 - v6708)
   t35 = (v6744 + v6752)
   t36 = (v6708 + v6527)
   t37 = (v6813 - v6811)
   t38 = (v6827 - v6811)
   t39 = (v6811 + v6849)
   t40 = (v6815 - v6849)
   t41 = (v6893 + v2805)
   t42 = (v6907 - v6903)
   t43 = (v6909 + v6917)
   t44 = -(v6885)
   t45 = (v6271 - v6903)
   t46 = (v6986 + v6994)
   t47 = (v6903 + v6289)
   t48 = (v7344 * v7342)
   t49 = (v7350 >> 0x20)
   t50 = (v7359 >> 0x3c)
   t51 = (v7352 >> (zext<64>(extract<7:0>(v7361)) & 0x3f))
   t52 = (v7368 ^ v7346)
   t53 = (v7375 * v7342)
   t54 = (v7382 ^ v7340)
   t55 = (v7393 * v7386)
   t56 = (v7399 ^ v7395)
   t57 = (v7386 * v7416)
   t58 = (v7422 ^ v7418)
   t59 = (v7441 * v7338)
   t60 = extract<127:64>((zext<?>(v7441) * 0x39413323))
   t61 = extract<63:0>(bvudiv(concat(v7444, v7443), zext<?>(v7230)))
   t62 = extract<63:0>(bvurem(concat(v7444, v7443), zext<?>(v7230)))
   t63 = extract<63:56>(v2059)
   t64 = extract<55:48>(v2059)
   t65 = extract<47:40>(v2059)
   t66 = extract<39:32>(v2059)
   t67 = extract<31:24>(v2059)
   t68 = extract<23:16>(v2059)
   t69 = extract<15:8>(v2059)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2049)
   t92 = extract<55:48>(v2049)
   t93 = extract<47:40>(v2049)
   t94 = extract<39:32>(v2049)
   t95 = extract<31:24>(v2049)
   t96 = extract<23:16>(v2049)
   t97 = extract<15:8>(v2049)
   t98 = extract<63:56>(v2055)
   t99 = extract<55:48>(v2055)
  t100 = extract<47:40>(v2055)
  t101 = extract<39:32>(v2055)
  t102 = extract<31:24>(v2055)
  t103 = extract<23:16>(v2055)
  t104 = extract<15:8>(v2055)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2051)
  t113 = extract<55:48>(v2051)
  t114 = extract<47:40>(v2051)
  t115 = extract<39:32>(v2051)
  t116 = extract<31:24>(v2051)
  t117 = extract<23:16>(v2051)
  t118 = extract<15:8>(v2051)
  t119 = extract<63:56>(v2247)
  t120 = extract<55:48>(v2247)
  t121 = extract<47:40>(v2247)
  t122 = extract<39:32>(v2247)
  t123 = extract<31:24>(v2247)
  t124 = extract<23:16>(v2247)
  t125 = extract<15:8>(v2247)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2805)
  t148 = extract<55:48>(v2805)
  t149 = extract<47:40>(v2805)
  t150 = extract<39:32>(v2805)
  t151 = extract<31:24>(v2805)
  t152 = extract<23:16>(v2805)
  t153 = extract<15:8>(v2805)
  t154 = extract<63:56>(v3004)
  t155 = extract<55:48>(v3004)
  t156 = extract<47:40>(v3004)
  t157 = extract<39:32>(v3004)
  t158 = extract<31:24>(v3004)
  t159 = extract<23:16>(v3004)
  t160 = extract<15:8>(v3004)
  t161 = extract<63:56>(v3017)
  t162 = extract<55:48>(v3017)
  t163 = extract<47:40>(v3017)
  t164 = extract<39:32>(v3017)
  t165 = extract<31:24>(v3017)
  t166 = extract<23:16>(v3017)
  t167 = extract<15:8>(v3017)
  t168 = extract<63:56>(v3034)
  t169 = extract<55:48>(v3034)
  t170 = extract<47:40>(v3034)
  t171 = extract<39:32>(v3034)
  t172 = extract<31:24>(v3034)
  t173 = extract<23:16>(v3034)
  t174 = extract<15:8>(v3034)
  t175 = extract<63:56>(v3060)
  t176 = extract<55:48>(v3060)
  t177 = extract<47:40>(v3060)
  t178 = extract<39:32>(v3060)
  t179 = extract<31:24>(v3060)
  t180 = extract<23:16>(v3060)
  t181 = extract<15:8>(v3060)
  t182 = extract<63:56>(v3086)
  t183 = extract<55:48>(v3086)
  t184 = extract<47:40>(v3086)
  t185 = extract<39:32>(v3086)
  t186 = extract<31:24>(v3086)
  t187 = extract<23:16>(v3086)
  t188 = extract<15:8>(v3086)
  t189 = extract<63:56>(v3140)
  t190 = extract<55:48>(v3140)
  t191 = extract<47:40>(v3140)
  t192 = extract<39:32>(v3140)
  t193 = extract<31:24>(v3140)
  t194 = extract<23:16>(v3140)
  t195 = extract<15:8>(v3140)
  t196 = extract<63:56>(v3159)
  t197 = extract<55:48>(v3159)
  t198 = extract<47:40>(v3159)
  t199 = extract<39:32>(v3159)
  t200 = extract<31:24>(v3159)
  t201 = extract<23:16>(v3159)
  t202 = extract<15:8>(v3159)
  t203 = extract<63:56>(v3217)
  t204 = extract<55:48>(v3217)
  t205 = extract<47:40>(v3217)
  t206 = extract<39:32>(v3217)
  t207 = extract<31:24>(v3217)
  t208 = extract<23:16>(v3217)
  t209 = extract<15:8>(v3217)
  t210 = extract<63:56>(v3032)
  t211 = extract<55:48>(v3032)
  t212 = extract<47:40>(v3032)
  t213 = extract<39:32>(v3032)
  t214 = extract<31:24>(v3032)
  t215 = extract<23:16>(v3032)
  t216 = extract<15:8>(v3032)
  t217 = extract<63:56>(v3696)
  t218 = extract<55:48>(v3696)
  t219 = extract<47:40>(v3696)
  t220 = extract<39:32>(v3696)
  t221 = extract<31:24>(v3696)
  t222 = extract<23:16>(v3696)
  t223 = extract<15:8>(v3696)
  t224 = extract<63:56>(v3725)
  t225 = extract<55:48>(v3725)
  t226 = extract<47:40>(v3725)
  t227 = extract<39:32>(v3725)
  t228 = extract<31:24>(v3725)
  t229 = extract<23:16>(v3725)
  t230 = extract<15:8>(v3725)
  t231 = extract<63:56>(v3750)
  t232 = extract<55:48>(v3750)
  t233 = extract<47:40>(v3750)
  t234 = extract<39:32>(v3750)
  t235 = extract<31:24>(v3750)
  t236 = extract<23:16>(v3750)
  t237 = extract<15:8>(v3750)
  t238 = extract<63:56>(v3837)
  t239 = extract<55:48>(v3837)
  t240 = extract<47:40>(v3837)
  t241 = extract<39:32>(v3837)
  t242 = extract<31:24>(v3837)
  t243 = extract<23:16>(v3837)
  t244 = extract<15:8>(v3837)
  t245 = extract<63:56>(v5633)
  t246 = extract<55:48>(v5633)
  t247 = extract<47:40>(v5633)
  t248 = extract<39:32>(v5633)
  t249 = extract<31:24>(v5633)
  t250 = extract<23:16>(v5633)
  t251 = extract<15:8>(v5633)
  t252 = extract<63:56>(v5676)
  t253 = extract<55:48>(v5676)
  t254 = extract<47:40>(v5676)
  t255 = extract<39:32>(v5676)
  t256 = extract<31:24>(v5676)
  t257 = extract<23:16>(v5676)
  t258 = extract<15:8>(v5676)
  t259 = extract<63:56>(v5856)
  t260 = extract<55:48>(v5856)
  t261 = extract<47:40>(v5856)
  t262 = extract<39:32>(v5856)
  t263 = extract<31:24>(v5856)
  t264 = extract<23:16>(v5856)
  t265 = extract<15:8>(v5856)
  t266 = extract<63:56>(v6184)
  t267 = extract<55:48>(v6184)
  t268 = extract<47:40>(v6184)
  t269 = extract<39:32>(v6184)
  t270 = extract<31:24>(v6184)
  t271 = extract<23:16>(v6184)
  t272 = extract<15:8>(v6184)
  t273 = extract<63:56>(v6418)
  t274 = extract<55:48>(v6418)
  t275 = extract<47:40>(v6418)
  t276 = extract<39:32>(v6418)
  t277 = extract<31:24>(v6418)
  t278 = extract<23:16>(v6418)
  t279 = extract<15:8>(v6418)
  t280 = extract<63:56>(v6782)
  t281 = extract<55:48>(v6782)
  t282 = extract<47:40>(v6782)
  t283 = extract<39:32>(v6782)
  t284 = extract<31:24>(v6782)
  t285 = extract<23:16>(v6782)
  t286 = extract<15:8>(v6782)
  t287 = extract<63:56>(v6959)
  t288 = extract<55:48>(v6959)
  t289 = extract<47:40>(v6959)
  t290 = extract<39:32>(v6959)
  t291 = extract<31:24>(v6959)
  t292 = extract<23:16>(v6959)
  t293 = extract<15:8>(v6959)
  t294 = extract<63:56>(v7024)
  t295 = extract<55:48>(v7024)
  t296 = extract<47:40>(v7024)
  t297 = extract<39:32>(v7024)
  t298 = extract<31:24>(v7024)
  t299 = extract<23:16>(v7024)
  t300 = extract<15:8>(v7024)
  t301 = extract<63:56>(v7054)
  t302 = extract<55:48>(v7054)
  t303 = extract<47:40>(v7054)
  t304 = extract<39:32>(v7054)
  t305 = extract<31:24>(v7054)
  t306 = extract<23:16>(v7054)
  t307 = extract<15:8>(v7054)
  t308 = extract<63:56>(v7266)
  t309 = extract<55:48>(v7266)
  t310 = extract<47:40>(v7266)
  t311 = extract<39:32>(v7266)
  t312 = extract<31:24>(v7266)
  t313 = extract<23:16>(v7266)
  t314 = extract<15:8>(v7266)
  t315 = extract<63:56>(v7224)
  t316 = extract<55:48>(v7224)
  t317 = extract<47:40>(v7224)
  t318 = extract<39:32>(v7224)
  t319 = extract<31:24>(v7224)
  t320 = extract<23:16>(v7224)
  t321 = extract<15:8>(v7224)
  t322 = extract<63:56>(v7258)
  t323 = extract<55:48>(v7258)
  t324 = extract<47:40>(v7258)
  t325 = extract<39:32>(v7258)
  t326 = extract<31:24>(v7258)
  t327 = extract<23:16>(v7258)
  t328 = extract<15:8>(v7258)
  t329 = (v7252 & v7401)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ea52c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d08fca: mov rbp, rsp
    rbp = v2770;

    // 0x180d08fd4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180d08fe3: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180d08feb: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180d08ffa: mov rsi, r11
    rsi = v2809;

    // 0x180d08ffd: sub rsi, r8
    rsi = t1;

    // 0x180d09019: mov r14, rdx
    r14 = v2849;

    // 0x180d09046: mov r10, r9
    r10 = v2900;

    // 0x180d09064: mov rdx, rdi
    rdx = v2935;

    // 0x180d09067: mov rbx, rdi
    rbx = v2935;

    // 0x180d0907a: mov rdx, r10
    rdx = v2902;

    // 0x180d0907d: or rdx, r14
    rdx = v2851;

    // 0x180d09080: mov rax, r14
    rax = v2851;

    // 0x180d0908b: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x180d09096: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180d090a2: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180d090ab: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180d090b0: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x180d090b8: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180d090d3: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180d090df: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180d090eb: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180d090f7: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x180d090fc: mov r13, qword ptr [r12 + 0x138]
    r13 = v2053;

    // 0x180d0910b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180d09130: add r15, r9
    r15 = t2;

    // 0x180d0913a: add r13, r9
    r13 = t3;

    // 0x180d09162: add rdi, rbx
    rdi = t4;

    // 0x180d0916c: mov rsi, r12
    rsi = v3116;

    // 0x180d0917e: or rsi, r8
    rsi = v3122;

    // 0x180d0919e: mov r8, r11
    r8 = v2809;

    // 0x180d091c6: mov rsi, r11
    rsi = v2809;

    // 0x180d091d0: sub rsi, r14
    rsi = t5;

    // 0x180d091eb: mov rdi, r10
    rdi = v3030;

    // 0x180d091f5: mov r8, r11
    r8 = v2809;

    // 0x180d0920c: add r9, rsi
    r9 = v3391;

    // 0x180d09248: mov r13, rcx
    r13 = v2807;

    // 0x180d0926b: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3517;

    // 0x180d092a8: mov rax, r10
    rax = v3585;

    // 0x180d092bf: sub r8, r9
    r8 = v3609;

    // 0x180d092d2: add rsi, r9
    rsi = v3635;

    // 0x180d092d9: add rsi, r10
    rsi = v3643;

    // 0x180d092e9: mov r14, qword ptr [rbp - 0x30]
    r14 = v3073;

    // 0x180d092ed: mov r9, r14
    r9 = v3672;

    // 0x180d092f0: mov r10, qword ptr [rbp - 0x28]
    r10 = v3060;

    // 0x180d092f4: sub r9, r10
    r9 = t6;

    // 0x180d092f7: sub r9, r8
    r9 = t7;

    // 0x180d09304: add rcx, r9
    rcx = t8;

    // 0x180d09318: add rdi, r10
    rdi = t9;

    // 0x180d0931b: add rdi, r8
    rdi = t10;

    // 0x180d09325: mov r8, rcx
    r8 = v3696;

    // 0x180d0932c: add r8, rdi
    r8 = v3725;

    // 0x180d0933d: mov rcx, qword ptr [rbp - 8]
    rcx = v3086;

    // 0x180d09341: sub r11, rcx
    r11 = t11;

    // 0x180d09344: mov rax, rdx
    rax = v2967;

    // 0x180d0935c: sub r11, rax
    r11 = t12;

    // 0x180d09369: add rsi, r11
    rsi = t13;

    // 0x180d09370: add rax, rcx
    rax = t14;

    // 0x180d09373: add rax, rsi
    rax = v3829;

    // 0x180d09384: mov r10, r14
    r10 = v3672;

    // 0x180d09387: mov r8, r14
    r8 = v3672;

    // 0x180d0938a: xor r8, rdx
    r8 = v3856;

    // 0x180d09391: mov rcx, r8
    rcx = v3869;

    // 0x180d09398: mov rdi, r8
    rdi = v3869;

    // 0x180d093ac: mov rbx, r14
    rbx = v3672;

    // 0x180d093af: xor rbx, r9
    rbx = v3898;

    // 0x180d093b6: mov rcx, rbx
    rcx = v3909;

    // 0x180d093bd: mov rsi, rbx
    rsi = v3909;

    // 0x180d093df: mov r9, r14
    r9 = v3672;

    // 0x180d093e2: xor r9, r8
    r9 = v3960;

    // 0x180d093e9: mov rcx, r9
    rcx = v3971;

    // 0x180d093f0: mov rdx, r9
    rdx = v3971;

    // 0x180d093f7: shr rdx, cl
    rdx = v3986;

    // 0x180d0940e: mov r9, r14
    r9 = v3672;

    // 0x180d09411: xor r9, r8
    r9 = v4018;

    // 0x180d09418: mov rcx, r9
    rcx = v4029;

    // 0x180d0941f: mov rbx, r9
    rbx = v4029;

    // 0x180d09426: shr rbx, cl
    rbx = v4044;

    // 0x180d09473: mov r9, r14
    r9 = v3672;

    // 0x180d09476: xor r9, r8
    r9 = v4138;

    // 0x180d0947d: mov rcx, r9
    rcx = v4149;

    // 0x180d09484: mov r14, r9
    r14 = v4149;

    // 0x180d094af: mov rax, rcx
    rax = v4210;

    // 0x180d094c0: mov r9, r12
    r9 = v3116;

    // 0x180d094c3: xor r9, r8
    r9 = v4230;

    // 0x180d094ca: mov rcx, r9
    rcx = v4241;

    // 0x180d094d1: mov rsi, r9
    rsi = v4241;

    // 0x180d094e5: mov r14, r12
    r14 = v3116;

    // 0x180d094e8: xor r14, rbx
    r14 = v4270;

    // 0x180d094ef: mov rcx, r14
    rcx = v4281;

    // 0x180d094f6: mov r15, r14
    r15 = v4281;

    // 0x180d09528: mov rbx, r12
    rbx = v3116;

    // 0x180d0952b: xor rbx, r8
    rbx = v4348;

    // 0x180d09532: mov rcx, rbx
    rcx = v4359;

    // 0x180d09539: mov r14, rbx
    r14 = v4359;

    // 0x180d09561: mov rax, qword ptr [rbp - 0x10]
    rax = v2870;

    // 0x180d09575: sub r8, rdx
    r8 = v4441;

    // 0x180d09578: imul r8, rdi
    r8 = v4443;

    // 0x180d0958c: mov r14, r12
    r14 = v3116;

    // 0x180d0958f: xor r14, r9
    r14 = v4464;

    // 0x180d09596: mov rcx, r14
    rcx = v4475;

    // 0x180d0959d: mov r15, r14
    r15 = v4475;

    // 0x180d095d3: xor r12, r9
    r12 = v4550;

    // 0x180d095da: mov rcx, r12
    rcx = v4559;

    // 0x180d095e1: mov r11, r12
    r11 = v4559;

    // 0x180d09602: add r8, rdx
    r8 = v4451;

    // 0x180d09605: mov rax, r11
    rax = v4617;

    // 0x180d0961c: add rdx, r8
    rdx = v4635;

    // 0x180d09629: mov rax, r10
    rax = v3858;

    // 0x180d0962c: xor rax, r8
    rax = v4675;

    // 0x180d09633: mov rcx, rax
    rcx = v4686;

    // 0x180d0963a: mov rsi, rax
    rsi = v4686;

    // 0x180d09651: mov r11, r10
    r11 = v3858;

    // 0x180d09654: xor r11, r9
    r11 = v4722;

    // 0x180d0965b: mov rcx, r11
    rcx = v4733;

    // 0x180d09662: mov rax, r11
    rax = v4733;

    // 0x180d09684: mov r9, r10
    r9 = v3858;

    // 0x180d09687: xor r9, r8
    r9 = v4784;

    // 0x180d0968e: mov rcx, r9
    rcx = v4795;

    // 0x180d09695: mov r11, r9
    r11 = v4795;

    // 0x180d096c3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2851;

    // 0x180d096c9: mov r12, r13
    r12 = v3489;

    // 0x180d096fb: mov r9, r10
    r9 = v3858;

    // 0x180d096fe: xor r9, r8
    r9 = v4916;

    // 0x180d09705: mov rcx, r9
    rcx = v4927;

    // 0x180d0970c: mov r11, r9
    r11 = v4927;

    // 0x180d0973d: mov r9, r10
    r9 = v3858;

    // 0x180d09740: xor r9, r8
    r9 = v4993;

    // 0x180d09747: mov rcx, r9
    rcx = v5004;

    // 0x180d0974e: mov r11, r9
    r11 = v5004;

    // 0x180d0976e: sub r11, rsi
    r11 = v5071;

    // 0x180d09788: mov rax, r10
    rax = v3858;

    // 0x180d0978b: xor rax, r9
    rax = v5097;

    // 0x180d09792: mov rcx, rax
    rcx = v5108;

    // 0x180d09799: mov r11, rax
    r11 = v5108;

    // 0x180d097ad: mov r13, r10
    r13 = v3858;

    // 0x180d097b0: xor r13, rbx
    r13 = v5137;

    // 0x180d097b7: mov rcx, r13
    rcx = v5148;

    // 0x180d097be: mov r8, r13
    r8 = v5148;

    // 0x180d097f0: mov r11, r10
    r11 = v3858;

    // 0x180d097f3: xor r11, rax
    r11 = v5215;

    // 0x180d097fa: mov rcx, r11
    rcx = v5226;

    // 0x180d09801: mov rbx, r11
    rbx = v5226;

    // 0x180d09829: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3585;

    // 0x180d09834: add r11, rdx
    r11 = v4667;

    // 0x180d09862: mov rdi, r10
    rdi = v3858;

    // 0x180d09865: xor rdi, r9
    rdi = v5350;

    // 0x180d0986c: mov rcx, rdi
    rcx = v5361;

    // 0x180d09873: mov r13, rdi
    r13 = v5361;

    // 0x180d09894: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3783;

    // 0x180d09898: mov rdi, qword ptr [rbp - 8]
    rdi = v3086;

    // 0x180d0989c: mov rcx, qword ptr [rcx + rdi]
    rcx = v3338;

    // 0x180d098ae: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3837;

    // 0x180d098c3: mov rax, rcx
    rax = v5447;

    // 0x180d098d4: mov r9, r10
    r9 = v3858;

    // 0x180d098d7: xor r9, rdi
    r9 = v5467;

    // 0x180d098de: mov rcx, r9
    rcx = v5478;

    // 0x180d098e5: mov r10, r9
    r10 = v5478;

    // 0x180d098fd: mov rcx, r10
    rcx = v5518;

    // 0x180d09903: sub rcx, rsi
    rcx = v5538;

    // 0x180d09906: sub rcx, r14
    rcx = v5546;

    // 0x180d09909: sub rcx, rbx
    rcx = v5554;

    // 0x180d09920: add r11, rbx
    r11 = v5580;

    // 0x180d09934: add rcx, rdx
    rcx = v5598;

    // 0x180d0993b: mov rax, qword ptr [rbp - 0x18]
    rax = v3017;

    // 0x180d0993f: mov r8, qword ptr [rbp - 0x28]
    r8 = v3060;

    // 0x180d09943: sub rax, r8
    rax = t15;

    // 0x180d0994a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4210;

    // 0x180d0994e: mov rcx, rsi
    rcx = v5652;

    // 0x180d09955: lea rax, [rcx + r8]
    rax = v5631;

    // 0x180d09959: sub r15, rax
    r15 = t16;

    // 0x180d0995c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4423;

    // 0x180d09960: imul r15, rdx
    r15 = v5662;

    // 0x180d09964: add rax, r15
    rax = t17;

    // 0x180d0996b: add r15, rcx
    r15 = v5672;

    // 0x180d09986: add rcx, rdi
    rcx = v5709;

    // 0x180d09989: imul rcx, rdx
    rcx = v5711;

    // 0x180d099a4: mov r14, qword ptr [rbp - 0x10]
    r14 = v4588;

    // 0x180d099b3: sub rdi, rcx
    rdi = v5734;

    // 0x180d099c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4883;

    // 0x180d099d2: sub rdi, rsi
    rdi = v5769;

    // 0x180d099e2: mov r10, qword ptr [rbp - 0x38]
    r10 = v5035;

    // 0x180d099f1: or r10, rcx
    r10 = v5787;

    // 0x180d099f4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3047;

    // 0x180d099f8: sub rcx, r15
    rcx = t18;

    // 0x180d099fb: sub rcx, r8
    rcx = t19;

    // 0x180d09a0c: mov rcx, r12
    rcx = v4864;

    // 0x180d09a43: or r12, qword ptr [rbp - 0x68]
    r12 = v2900;

    // 0x180d09a47: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4094;

    // 0x180d09a4b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4617;

    // 0x180d09a6a: mov rsi, r14
    rsi = v5752;

    // 0x180d09a6d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5518;

    // 0x180d09a74: sub rcx, rax
    rcx = v5972;

    // 0x180d09a77: mov rax, rcx
    rax = v5980;

    // 0x180d09a87: mov rdx, rcx
    rdx = v5992;

    // 0x180d09a8a: sub rdi, rbx
    rdi = v5804;

    // 0x180d09a9a: mov rax, qword ptr [rbp - 0x40]
    rax = v5317;

    // 0x180d09aa6: sub rdi, rcx
    rdi = v6002;

    // 0x180d09ab6: or r12, rax
    r12 = v6020;

    // 0x180d09ab9: mov r14, qword ptr [rbp - 0x50]
    r14 = v5447;

    // 0x180d09abd: or r12, r14
    r12 = v6062;

    // 0x180d09ad0: or r14, rax
    r14 = v6020;

    // 0x180d09ad3: mov rax, qword ptr [rbp - 0x18]
    rax = v5633;

    // 0x180d09ad7: sub rax, r15
    rax = t20;

    // 0x180d09ada: mov rbx, rsi
    rbx = v5968;

    // 0x180d09ae1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5676;

    // 0x180d09ae5: add rdi, rax
    rdi = v6124;

    // 0x180d09ae8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5856;

    // 0x180d09aec: sub rcx, rax
    rcx = v6134;

    // 0x180d09aef: add rax, r15
    rax = v5695;

    // 0x180d09af6: add rdi, rcx
    rdi = v6126;

    // 0x180d09af9: add rax, rcx
    rax = v6144;

    // 0x180d09afc: neg rax
    rax = t21;

    // 0x180d09b03: add rax, rdi
    rax = v6156;

    // 0x180d09b06: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x180d09b0d: mov rcx, qword ptr [rbp - 8]
    rcx = v5610;

    // 0x180d09b18: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4210;

    // 0x180d09b1c: mov rax, rdx
    rax = v6218;

    // 0x180d09b1f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3140;

    // 0x180d09b2a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3159;

    // 0x180d09b31: sub rsi, rax
    rsi = v6228;

    // 0x180d09b34: imul rsi, qword ptr [rbp - 0x78]
    rsi = v6230;

    // 0x180d09b39: add rsi, rax
    rsi = v6238;

    // 0x180d09b3c: mov rax, qword ptr [rbp - 0x118]
    rax = v2917;

    // 0x180d09b61: mov r15, rcx
    r15 = v6289;

    // 0x180d09b68: sub rdi, rsi
    rdi = t22;

    // 0x180d09b6f: mov rax, r11
    rax = v6252;

    // 0x180d09b72: sub rax, rsi
    rax = t23;

    // 0x180d09b75: sub rax, rdi
    rax = v6324;

    // 0x180d09b78: mov rcx, r13
    rcx = v6271;

    // 0x180d09b7b: sub rcx, rsi
    rcx = t24;

    // 0x180d09b7e: sub rcx, rdi
    rcx = v6342;

    // 0x180d09b81: add rsi, r15
    rsi = t25;

    // 0x180d09b84: add rsi, rdi
    rsi = v6358;

    // 0x180d09b91: add rax, rdi
    rax = t26;

    // 0x180d09b98: sub rcx, rax
    rcx = v6350;

    // 0x180d09b9b: add rsi, rax
    rsi = v6366;

    // 0x180d09ba8: add rcx, rax
    rcx = t27;

    // 0x180d09baf: add rsi, rcx
    rsi = v6396;

    // 0x180d09bb2: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x180d09bc7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3217;

    // 0x180d09bce: add rsi, rax
    rsi = t28;

    // 0x180d09bd5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3446;

    // 0x180d09be3: sub rcx, rdx
    rcx = v6457;

    // 0x180d09be6: mov rdi, rcx
    rdi = v6465;

    // 0x180d09bf6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4423;

    // 0x180d09bfa: imul rcx, rbx
    rcx = v6477;

    // 0x180d09bfe: add rcx, rdx
    rcx = v6487;

    // 0x180d09c12: mov rax, qword ptr [rbp - 0x110]
    rax = v3180;

    // 0x180d09c22: sub rsi, rcx
    rsi = t29;

    // 0x180d09c25: mov r15, qword ptr [rbp - 0x10]
    r15 = v4588;

    // 0x180d09c2d: mov rax, rsi
    rax = v6545;

    // 0x180d09c30: mov rsi, r9
    rsi = v6511;

    // 0x180d09c36: sub rsi, rax
    rsi = v6553;

    // 0x180d09c39: mov rdx, r8
    rdx = v6519;

    // 0x180d09c3f: sub rdx, rax
    rdx = v6571;

    // 0x180d09c45: add rcx, rax
    rcx = v6587;

    // 0x180d09c59: sub rdx, rsi
    rdx = v6579;

    // 0x180d09c5c: add rcx, rsi
    rcx = v6595;

    // 0x180d09c70: add rcx, rdx
    rcx = v6625;

    // 0x180d09c7a: mov rax, r11
    rax = v6426;

    // 0x180d09c7d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3032;

    // 0x180d09c8e: add rdx, rcx
    rdx = t30;

    // 0x180d09c91: add rdx, qword ptr [rbp - 0x98]
    rdx = t31;

    // 0x180d09c98: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4210;

    // 0x180d09c9c: mov rcx, rsi
    rcx = v6688;

    // 0x180d09c9f: or rcx, rbx
    rcx = v6485;

    // 0x180d09ca2: mov r11, r15
    r11 = v6543;

    // 0x180d09ca5: or rcx, r15
    rcx = v6692;

    // 0x180d09ca8: imul rdx, rcx
    rdx = v6680;

    // 0x180d09cac: sub r9, rdx
    r9 = t32;

    // 0x180d09cb9: add r9, r15
    r9 = t33;

    // 0x180d09cc0: mov r15, r10
    r15 = v5839;

    // 0x180d09cc3: sub r8, rdx
    r8 = t34;

    // 0x180d09cc6: sub r8, r9
    r8 = v6736;

    // 0x180d09cd3: add r8, r10
    r8 = t35;

    // 0x180d09cd6: add rdx, rdi
    rdx = t36;

    // 0x180d09cd9: add rdx, r9
    rdx = v6762;

    // 0x180d09ce0: add rdx, r8
    rdx = v6770;

    // 0x180d09ce3: mov r9, rax
    r9 = v6666;

    // 0x180d09cfb: mov rdx, rsi
    rdx = v6688;

    // 0x180d09cfe: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3004;

    // 0x180d09d05: mov r8, qword ptr [rbp - 0x130]
    r8 = v3034;

    // 0x180d09d0c: sub r8, rsi
    r8 = t37;

    // 0x180d09d13: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5422;

    // 0x180d09d17: sub rdi, rsi
    rdi = t38;

    // 0x180d09d1a: sub rdi, rdx
    rdi = v6829;

    // 0x180d09d1d: imul rdi, rbx
    rdi = v6837;

    // 0x180d09d21: add rdi, rdx
    rdi = v6845;

    // 0x180d09d24: add rsi, rdi
    rsi = t39;

    // 0x180d09d27: sub r8, rdi
    r8 = t40;

    // 0x180d09d2e: add rsi, r8
    rsi = v6857;

    // 0x180d09d31: add r8, rdi
    r8 = v6849;

    // 0x180d09d34: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2957;

    // 0x180d09d3b: add rdx, qword ptr [rbp - 0x128]
    rdx = t41;

    // 0x180d09d42: imul rdx, rcx
    rdx = v6895;

    // 0x180d09d46: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6252;

    // 0x180d09d4a: sub rcx, rdx
    rcx = t42;

    // 0x180d09d57: add rcx, rdi
    rcx = t43;

    // 0x180d09d5a: mov rbx, r15
    rbx = v6734;

    // 0x180d09d61: or r12, r15
    r12 = v6734;

    // 0x180d09d64: or rbx, r14
    rbx = v6101;

    // 0x180d09d67: neg r8
    r8 = t44;

    // 0x180d09d6e: add r8, rsi
    r8 = v6877;

    // 0x180d09d78: sub r13, rdx
    r13 = t45;

    // 0x180d09d7b: sub r13, rcx
    r13 = v6978;

    // 0x180d09d88: add r13, rdi
    r13 = t46;

    // 0x180d09d8f: add rdx, qword ptr [rbp - 0x18]
    rdx = t47;

    // 0x180d09d93: add rdx, rcx
    rdx = v7008;

    // 0x180d09d96: add rdx, r13
    rdx = v7016;

    // 0x180d09da0: or r12, r11
    r12 = v6699;

    // 0x180d09dab: add r12, qword ptr [rbp - 0xd8]
    r12 = v3725;

    // 0x180d09db9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4094;

    // 0x180d09dc4: add rcx, qword ptr [rbp - 0x68]
    rcx = v7075;

    // 0x180d09dc8: mov rdx, rcx
    rdx = v7083;

    // 0x180d09dd8: add rcx, qword ptr [rbp - 0x38]
    rcx = v7095;

    // 0x180d09de3: mov r12, r9
    r12 = v6790;

    // 0x180d09de6: add rax, qword ptr [rbp - 0xf8]
    rax = v3030;

    // 0x180d09df4: add rax, qword ptr [rbp - 0xb8]
    rax = v7132;

    // 0x180d09dfb: add rax, qword ptr [rbp - 0xb0]
    rax = v7140;

    // 0x180d09e02: add rax, qword ptr [rbp - 0xa8]
    rax = v7148;

    // 0x180d09e09: add rax, qword ptr [rbp - 0x28]
    rax = v7156;

    // 0x180d09e0d: add rax, qword ptr [rbp - 0x60]
    rax = v7164;

    // 0x180d09e29: pop rbp
    rbp = v2057;

    // 0x1803e4c59: mov rsp, r12
    rsp = v7122;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6184;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6418;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6647;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6782;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6959;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7024;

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
    rax = v7054;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7240;

    // 0x18014a178: mov rax, rcx
    rax = v7238;

    // 0x18014a185: mov rsi, rcx
    rsi = v7238;

    // 0x18014a188: imul rsi, r11
    rsi = t48;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7346;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t49;

    // 0x18014a193: mov rcx, rsi
    rcx = v7346;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t50;

    // 0x18014a19a: shr rdx, cl
    rdx = t51;

    // 0x18014a19d: xor rdx, rsi
    rdx = t52;

    // 0x18014a1a0: imul rdx, r11
    rdx = t53;

    // 0x18014a1a4: xor rdx, rax
    rdx = t54;

    // 0x18014a1b1: imul rax, rdx
    rax = t55;

    // 0x18014a1bf: xor rcx, rax
    rcx = t56;

    // 0x18014a1d1: imul rdx, rax
    rdx = t57;

    // 0x18014a1df: xor rsi, rdx
    rsi = t58;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7401;

    // 0x18014a1ea: mov rax, r11
    rax = v7431;

    // 0x18014a1ed: mul r10
    rax = t59;
    rdx = t60;

    // 0x18014a1f0: div r8
    rax = t61;
    rdx = t62;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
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
    *(uint8_t*)0x7fff001fee7f = t70;
    *(uint8_t*)0x7fff001fee7e = t71;
    *(uint8_t*)0x7fff001fee7d = t72;
    *(uint8_t*)0x7fff001fee7c = t73;
    *(uint8_t*)0x7fff001fee7b = t74;
    *(uint8_t*)0x7fff001fee7a = t75;
    *(uint8_t*)0x7fff001fee79 = t76;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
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
    *(uint8_t*)0x7fff001feebf = t84;
    *(uint8_t*)0x7fff001feebe = t85;
    *(uint8_t*)0x7fff001feebd = t86;
    *(uint8_t*)0x7fff001feebc = t87;
    *(uint8_t*)0x7fff001feebb = t88;
    *(uint8_t*)0x7fff001feeba = t89;
    *(uint8_t*)0x7fff001feeb9 = t90;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t91;
    *(uint8_t*)0x7fff001feec6 = t92;
    *(uint8_t*)0x7fff001feec5 = t93;
    *(uint8_t*)0x7fff001feec4 = t94;
    *(uint8_t*)0x7fff001feec3 = t95;
    *(uint8_t*)0x7fff001feec2 = t96;
    *(uint8_t*)0x7fff001feec1 = t97;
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
    *(uint8_t*)0x7fff001feee7 = t98;
    *(uint8_t*)0x7fff001feee6 = t99;
    *(uint8_t*)0x7fff001feee5 = t100;
    *(uint8_t*)0x7fff001feee4 = t101;
    *(uint8_t*)0x7fff001feee3 = t102;
    *(uint8_t*)0x7fff001feee2 = t103;
    *(uint8_t*)0x7fff001feee1 = t104;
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
    *(uint8_t*)0x7fff001feeff = t105;
    *(uint8_t*)0x7fff001feefe = t106;
    *(uint8_t*)0x7fff001feefd = t107;
    *(uint8_t*)0x7fff001feefc = t108;
    *(uint8_t*)0x7fff001feefb = t109;
    *(uint8_t*)0x7fff001feefa = t110;
    *(uint8_t*)0x7fff001feef9 = t111;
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
    *(uint8_t*)0x7fff001fef0f = t112;
    *(uint8_t*)0x7fff001fef0e = t113;
    *(uint8_t*)0x7fff001fef0d = t114;
    *(uint8_t*)0x7fff001fef0c = t115;
    *(uint8_t*)0x7fff001fef0b = t116;
    *(uint8_t*)0x7fff001fef0a = t117;
    *(uint8_t*)0x7fff001fef09 = t118;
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
    *(uint8_t*)0x7fff001fef37 = t119;
    *(uint8_t*)0x7fff001fef36 = t120;
    *(uint8_t*)0x7fff001fef35 = t121;
    *(uint8_t*)0x7fff001fef34 = t122;
    *(uint8_t*)0x7fff001fef33 = t123;
    *(uint8_t*)0x7fff001fef32 = t124;
    *(uint8_t*)0x7fff001fef31 = t125;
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
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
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
    *(uint8_t*)0x7fff001fef7f = t133;
    *(uint8_t*)0x7fff001fef7e = t134;
    *(uint8_t*)0x7fff001fef7d = t135;
    *(uint8_t*)0x7fff001fef7c = t136;
    *(uint8_t*)0x7fff001fef7b = t137;
    *(uint8_t*)0x7fff001fef7a = t138;
    *(uint8_t*)0x7fff001fef79 = t139;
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
    *(uint8_t*)0x7fff001fefbf = t140;
    *(uint8_t*)0x7fff001fefbe = t141;
    *(uint8_t*)0x7fff001fefbd = t142;
    *(uint8_t*)0x7fff001fefbc = t143;
    *(uint8_t*)0x7fff001fefbb = t144;
    *(uint8_t*)0x7fff001fefba = t145;
    *(uint8_t*)0x7fff001fefb9 = t146;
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

    // 0x1804046f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ea52d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ea52e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d08fc9: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d08fdc: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180d09000: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t147;
    *(uint8_t*)0x7fff001fed0e = t148;
    *(uint8_t*)0x7fff001fed0d = t149;
    *(uint8_t*)0x7fff001fed0c = t150;
    *(uint8_t*)0x7fff001fed0b = t151;
    *(uint8_t*)0x7fff001fed0a = t152;
    *(uint8_t*)0x7fff001fed09 = t153;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x180d09013: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf23d37fd6962ef6c;

    // 0x180d09028: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x3f2d2d7ae96fe72;

    // 0x180d0902e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2870;

    // 0x180d0903f: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x3f2d2d7ae96fe71;

    // 0x180d09049: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2900;

    // 0x180d0905a: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x29;
    *(uint8_t*)0x7fff001fed1e = 0x8;
    *(uint8_t*)0x7fff001fed1d = 0x6c;
    *(uint8_t*)0x7fff001fed1c = 0x2c;
    *(uint8_t*)0x7fff001fed1b = 0x53;
    *(uint8_t*)0x7fff001fed1a = 0xcb;
    *(uint8_t*)0x7fff001fed19 = 0x21;
    *(uint64_t*)0x7fff001fed18 = v2917;

    // 0x180d09083: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x180d0908f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x87;
    *(uint8_t*)0x7fff001fed96 = 0x62;
    *(uint8_t*)0x7fff001fed95 = 0xea;
    *(uint8_t*)0x7fff001fed94 = 0xe5;
    *(uint8_t*)0x7fff001fed93 = 0x1b;
    *(uint8_t*)0x7fff001fed92 = 0x37;
    *(uint8_t*)0x7fff001fed91 = 0x5c;
    *(uint64_t*)0x7fff001fed90 = v2991;

    // 0x180d0909b: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t154;
    *(uint8_t*)0x7fff001fecfe = t155;
    *(uint8_t*)0x7fff001fecfd = t156;
    *(uint8_t*)0x7fff001fecfc = t157;
    *(uint8_t*)0x7fff001fecfb = t158;
    *(uint8_t*)0x7fff001fecfa = t159;
    *(uint8_t*)0x7fff001fecf9 = t160;
    *(uint64_t*)0x7fff001fecf8 = v3004;

    // 0x180d090a7: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t161;
    *(uint8_t*)0x7fff001fee1e = t162;
    *(uint8_t*)0x7fff001fee1d = t163;
    *(uint8_t*)0x7fff001fee1c = t164;
    *(uint8_t*)0x7fff001fee1b = t165;
    *(uint8_t*)0x7fff001fee1a = t166;
    *(uint8_t*)0x7fff001fee19 = t167;
    *(uint64_t*)0x7fff001fee18 = v3017;

    // 0x180d090c0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t168;
    *(uint8_t*)0x7fff001fed06 = t169;
    *(uint8_t*)0x7fff001fed05 = t170;
    *(uint8_t*)0x7fff001fed04 = t171;
    *(uint8_t*)0x7fff001fed03 = t172;
    *(uint8_t*)0x7fff001fed02 = t173;
    *(uint8_t*)0x7fff001fed01 = t174;
    *(uint64_t*)0x7fff001fed00 = v3034;

    // 0x180d090cf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3047;

    // 0x180d090db: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t175;
    *(uint8_t*)0x7fff001fee0e = t176;
    *(uint8_t*)0x7fff001fee0d = t177;
    *(uint8_t*)0x7fff001fee0c = t178;
    *(uint8_t*)0x7fff001fee0b = t179;
    *(uint8_t*)0x7fff001fee0a = t180;
    *(uint8_t*)0x7fff001fee09 = t181;
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x180d090e7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3073;

    // 0x180d090f3: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t182;
    *(uint8_t*)0x7fff001fee2e = t183;
    *(uint8_t*)0x7fff001fee2d = t184;
    *(uint8_t*)0x7fff001fee2c = t185;
    *(uint8_t*)0x7fff001fee2b = t186;
    *(uint8_t*)0x7fff001fee2a = t187;
    *(uint8_t*)0x7fff001fee29 = t188;
    *(uint64_t*)0x7fff001fee28 = v3086;

    // 0x180d09104: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180d09129: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x52;
    *(uint8_t*)0x7fff001fed16 = 0xc0;
    *(uint8_t*)0x7fff001fed15 = 0xe1;
    *(uint8_t*)0x7fff001fed14 = 0x8a;
    *(uint8_t*)0x7fff001fed13 = 0xb3;
    *(uint8_t*)0x7fff001fed12 = 0x34;
    *(uint8_t*)0x7fff001fed11 = 0x4e;
    *(uint64_t*)0x7fff001fed10 = v2957;

    // 0x180d09133: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t189;
    *(uint8_t*)0x7fff001fed4e = t190;
    *(uint8_t*)0x7fff001fed4d = t191;
    *(uint8_t*)0x7fff001fed4c = t192;
    *(uint8_t*)0x7fff001fed4b = t193;
    *(uint8_t*)0x7fff001fed4a = t194;
    *(uint8_t*)0x7fff001fed49 = t195;
    *(uint64_t*)0x7fff001fed48 = v3140;

    // 0x180d0913d: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t196;
    *(uint8_t*)0x7fff001fed46 = t197;
    *(uint8_t*)0x7fff001fed45 = t198;
    *(uint8_t*)0x7fff001fed44 = t199;
    *(uint8_t*)0x7fff001fed43 = t200;
    *(uint8_t*)0x7fff001fed42 = t201;
    *(uint8_t*)0x7fff001fed41 = t202;
    *(uint64_t*)0x7fff001fed40 = v3159;

    // 0x180d09151: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x6c;
    *(uint8_t*)0x7fff001fed26 = 0x6b;
    *(uint8_t*)0x7fff001fed25 = 0xfa;
    *(uint8_t*)0x7fff001fed24 = 0xd;
    *(uint8_t*)0x7fff001fed23 = 0xdf;
    *(uint8_t*)0x7fff001fed22 = 0x1b;
    *(uint8_t*)0x7fff001fed21 = 0x4d;
    *(uint64_t*)0x7fff001fed20 = v3180;

    // 0x180d0915b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x93;
    *(uint8_t*)0x7fff001fed9e = 0x93;
    *(uint8_t*)0x7fff001fed9d = 0x85;
    *(uint8_t*)0x7fff001fed9c = 0xf3;
    *(uint8_t*)0x7fff001fed9b = 0x20;
    *(uint8_t*)0x7fff001fed9a = 0xc4;
    *(uint8_t*)0x7fff001fed99 = 0xc2;
    *(uint64_t*)0x7fff001fed98 = v3198;

    // 0x180d09165: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t203;
    *(uint8_t*)0x7fff001fed2e = t204;
    *(uint8_t*)0x7fff001fed2d = t205;
    *(uint8_t*)0x7fff001fed2c = t206;
    *(uint8_t*)0x7fff001fed2b = t207;
    *(uint8_t*)0x7fff001fed2a = t208;
    *(uint8_t*)0x7fff001fed29 = t209;
    *(uint64_t*)0x7fff001fed28 = v3217;

    // 0x180d09173: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d091a8: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0x11;
    *(uint64_t*)0x18 = v3294;

    // 0x180d091c9: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t210;
    *(uint8_t*)0x7fff001fed36 = t211;
    *(uint8_t*)0x7fff001fed35 = t212;
    *(uint8_t*)0x7fff001fed34 = t213;
    *(uint8_t*)0x7fff001fed33 = t214;
    *(uint8_t*)0x7fff001fed32 = t215;
    *(uint8_t*)0x7fff001fed31 = t216;
    *(uint64_t*)0x7fff001fed30 = v3032;

    // 0x180d091d7: mov qword ptr [rsi + r14], r8
    *(uint8_t*)0x7 = 0xc6;
    *(uint8_t*)0x6 = 0xf6;
    *(uint8_t*)0x5 = 0xc8;
    *(uint8_t*)0x4 = 0xae;
    *(uint8_t*)0x3 = 0xeb;
    *(uint8_t*)0x2 = 0x28;
    *(uint8_t*)0x1 = 0x8;
    *(uint64_t*)0x0 = v3338;

    // 0x180d091ee: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3030;

    // 0x180d0921c: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xf;
    *(uint8_t*)0x7fff001fed66 = 0x41;
    *(uint8_t*)0x7fff001fed65 = 0x90;
    *(uint8_t*)0x7fff001fed64 = 0xfa;
    *(uint8_t*)0x7fff001fed63 = 0xf;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xe5;
    *(uint64_t*)0x7fff001fed60 = v3446;

    // 0x180d0923a: mov qword ptr [r8 + r9], rsi
    *(uint8_t*)0x18032099f = 0x0;
    *(uint8_t*)0x18032099e = 0x0;
    *(uint8_t*)0x18032099d = 0x0;
    *(uint8_t*)0x18032099c = 0x0;
    *(uint8_t*)0x18032099b = 0x39;
    *(uint8_t*)0x18032099a = 0x41;
    *(uint8_t*)0x180320999 = 0x33;
    *(uint64_t*)0x180320998 = v3466;

    // 0x180d092a1: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xc1b2940e524ffb7e;

    // 0x180d092ab: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3585;

    // 0x180d09307: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t217;
    *(uint8_t*)0x7fff001fed56 = t218;
    *(uint8_t*)0x7fff001fed55 = t219;
    *(uint8_t*)0x7fff001fed54 = t220;
    *(uint8_t*)0x7fff001fed53 = t221;
    *(uint8_t*)0x7fff001fed52 = t222;
    *(uint8_t*)0x7fff001fed51 = t223;
    *(uint64_t*)0x7fff001fed50 = v3696;

    // 0x180d0931e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t224;
    *(uint8_t*)0x7fff001fed5e = t225;
    *(uint8_t*)0x7fff001fed5d = t226;
    *(uint8_t*)0x7fff001fed5c = t227;
    *(uint8_t*)0x7fff001fed5b = t228;
    *(uint8_t*)0x7fff001fed5a = t229;
    *(uint8_t*)0x7fff001fed59 = t230;
    *(uint64_t*)0x7fff001fed58 = v3725;

    // 0x180d09339: mov qword ptr [r9 + rsi], r8
    *(uint8_t*)0x1803209a7 = t231;
    *(uint8_t*)0x1803209a6 = t232;
    *(uint8_t*)0x1803209a5 = t233;
    *(uint8_t*)0x1803209a4 = t234;
    *(uint8_t*)0x1803209a3 = t235;
    *(uint8_t*)0x1803209a2 = t236;
    *(uint8_t*)0x1803209a1 = t237;
    *(uint64_t*)0x1803209a0 = v3750;

    // 0x180d0934b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3783;

    // 0x180d09376: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t238;
    *(uint8_t*)0x7fff001fedee = t239;
    *(uint8_t*)0x7fff001feded = t240;
    *(uint8_t*)0x7fff001fedec = t241;
    *(uint8_t*)0x7fff001fedeb = t242;
    *(uint8_t*)0x7fff001fedea = t243;
    *(uint8_t*)0x7fff001fede9 = t244;
    *(uint64_t*)0x7fff001fede8 = v3837;

    // 0x180d09450: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xc5;
    *(uint8_t*)0x7fff001fedb6 = 0xe2;
    *(uint8_t*)0x7fff001fedb5 = 0xc1;
    *(uint8_t*)0x7fff001fedb4 = 0x63;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0x25;
    *(uint8_t*)0x7fff001fedb1 = 0x6c;
    *(uint64_t*)0x7fff001fedb0 = v4094;

    // 0x180d094a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc535899aca92f127;

    // 0x180d094b2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4210;

    // 0x180d09567: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4423;

    // 0x180d095bf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4cf506ba80093ed2;

    // 0x180d095ed: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4588;

    // 0x180d095fb: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xf0;
    *(uint8_t*)0x7fff001fed6e = 0x9f;
    *(uint8_t*)0x7fff001fed6d = 0x4f;
    *(uint8_t*)0x7fff001fed6c = 0x84;
    *(uint8_t*)0x7fff001fed6b = 0x71;
    *(uint8_t*)0x7fff001fed6a = 0x26;
    *(uint8_t*)0x7fff001fed69 = 0xd8;
    *(uint64_t*)0x7fff001fed68 = v4617;

    // 0x180d096e0: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4883;

    // 0x180d0972c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7677403ba8b6c9e2;

    // 0x180d0975d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5035;

    // 0x180d09847: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5317;

    // 0x180d09891: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x21f015a602e62ba6;

    // 0x180d098a0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xc6;
    *(uint8_t*)0x7fff001fedde = 0xf6;
    *(uint8_t*)0x7fff001feddd = 0xc8;
    *(uint8_t*)0x7fff001feddc = 0xae;
    *(uint8_t*)0x7fff001feddb = 0xeb;
    *(uint8_t*)0x7fff001fedda = 0x28;
    *(uint8_t*)0x7fff001fedd9 = 0x8;
    *(uint64_t*)0x7fff001fedd8 = v5422;

    // 0x180d098c6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5447;

    // 0x180d098f9: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xbd;
    *(uint8_t*)0x7fff001fee06 = 0xb;
    *(uint8_t*)0x7fff001fee05 = 0x33;
    *(uint8_t*)0x7fff001fee04 = 0x9a;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0xd6;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v5518;

    // 0x180d09937: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x4c;
    *(uint8_t*)0x7fff001fee2e = 0x44;
    *(uint8_t*)0x7fff001fee2d = 0x95;
    *(uint8_t*)0x7fff001fee2c = 0x33;
    *(uint8_t*)0x7fff001fee2b = 0xe1;
    *(uint8_t*)0x7fff001fee2a = 0x22;
    *(uint8_t*)0x7fff001fee29 = 0x8d;
    *(uint64_t*)0x7fff001fee28 = v5610;

    // 0x180d09946: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t245;
    *(uint8_t*)0x7fff001fee1e = t246;
    *(uint8_t*)0x7fff001fee1d = t247;
    *(uint8_t*)0x7fff001fee1c = t248;
    *(uint8_t*)0x7fff001fee1b = t249;
    *(uint8_t*)0x7fff001fee1a = t250;
    *(uint8_t*)0x7fff001fee19 = t251;
    *(uint64_t*)0x7fff001fee18 = v5633;

    // 0x180d09967: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t252;
    *(uint8_t*)0x7fff001fedee = t253;
    *(uint8_t*)0x7fff001feded = t254;
    *(uint8_t*)0x7fff001fedec = t255;
    *(uint8_t*)0x7fff001fedeb = t256;
    *(uint8_t*)0x7fff001fedea = t257;
    *(uint8_t*)0x7fff001fede9 = t258;
    *(uint64_t*)0x7fff001fede8 = v5676;

    // 0x180d0998d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe2;
    *(uint8_t*)0x7fff001fed76 = 0x97;
    *(uint8_t*)0x7fff001fed75 = 0xb5;
    *(uint8_t*)0x7fff001fed74 = 0xd;
    *(uint8_t*)0x7fff001fed73 = 0xe1;
    *(uint8_t*)0x7fff001fed72 = 0xdf;
    *(uint8_t*)0x7fff001fed71 = 0x96;
    *(uint64_t*)0x7fff001fed70 = v5719;

    // 0x180d099ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5754;

    // 0x180d099cb: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5789;

    // 0x180d099ea: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5824;

    // 0x180d099fe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t259;
    *(uint8_t*)0x7fff001fee16 = t260;
    *(uint8_t*)0x7fff001fee15 = t261;
    *(uint8_t*)0x7fff001fee14 = t262;
    *(uint8_t*)0x7fff001fee13 = t263;
    *(uint8_t*)0x7fff001fee12 = t264;
    *(uint8_t*)0x7fff001fee11 = t265;
    *(uint64_t*)0x7fff001fee10 = v5856;

    // 0x180d09a66: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5953;

    // 0x180d09aa2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6022;

    // 0x180d09ac4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6071;

    // 0x180d09acc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6086;

    // 0x180d09b11: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4c;
    *(uint8_t*)0x7fff001fee46 = 0x44;
    *(uint8_t*)0x7fff001fee45 = 0x95;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0x22;
    *(uint8_t*)0x7fff001fee41 = 0x8d;
    *(uint64_t*)0x7fff001fee40 = v6194;

    // 0x180d09b14: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t266;
    *(uint8_t*)0x7fff001fee7e = t267;
    *(uint8_t*)0x7fff001fee7d = t268;
    *(uint8_t*)0x7fff001fee7c = t269;
    *(uint8_t*)0x7fff001fee7b = t270;
    *(uint8_t*)0x7fff001fee7a = t271;
    *(uint8_t*)0x7fff001fee79 = t272;
    *(uint64_t*)0x7fff001fee78 = v6184;

    // 0x180d09b46: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x26;
    *(uint8_t*)0x7fff001fee16 = 0x84;
    *(uint8_t*)0x7fff001fee15 = 0x74;
    *(uint8_t*)0x7fff001fee14 = 0x91;
    *(uint8_t*)0x7fff001fee13 = 0x3e;
    *(uint8_t*)0x7fff001fee12 = 0xd6;
    *(uint8_t*)0x7fff001fee11 = 0x1f;
    *(uint64_t*)0x7fff001fee10 = v6252;

    // 0x180d09b64: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xad;
    *(uint8_t*)0x7fff001fee1e = 0x3f;
    *(uint8_t*)0x7fff001fee1d = 0x1e;
    *(uint8_t*)0x7fff001fee1c = 0x75;
    *(uint8_t*)0x7fff001fee1b = 0x4c;
    *(uint8_t*)0x7fff001fee1a = 0xcb;
    *(uint8_t*)0x7fff001fee19 = 0xb1;
    *(uint64_t*)0x7fff001fee18 = v6289;

    // 0x180d09bb9: mov qword ptr [r11 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v6418;

    // 0x180d09c73: mov qword ptr [r11 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x39;
    *(uint8_t*)0x7fff001feec2 = 0x41;
    *(uint8_t*)0x7fff001feec1 = 0x33;
    *(uint64_t*)0x7fff001feec0 = v6647;

    // 0x180d09ce6: mov qword ptr [rax + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
    *(uint64_t*)0x7fff001feee0 = v6782;

    // 0x180d09d71: mov qword ptr [r9 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t287;
    *(uint8_t*)0x7fff001fef0e = t288;
    *(uint8_t*)0x7fff001fef0d = t289;
    *(uint8_t*)0x7fff001fef0c = t290;
    *(uint8_t*)0x7fff001fef0b = t291;
    *(uint8_t*)0x7fff001fef0a = t292;
    *(uint8_t*)0x7fff001fef09 = t293;
    *(uint64_t*)0x7fff001fef08 = v6959;

    // 0x180d09d99: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t294;
    *(uint8_t*)0x7fff001fef36 = t295;
    *(uint8_t*)0x7fff001fef35 = t296;
    *(uint8_t*)0x7fff001fef34 = t297;
    *(uint8_t*)0x7fff001fef33 = t298;
    *(uint8_t*)0x7fff001fef32 = t299;
    *(uint8_t*)0x7fff001fef31 = t300;
    *(uint64_t*)0x7fff001fef30 = v7024;

    // 0x180d09db2: mov qword ptr [r9 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
    *(uint64_t*)0x7fff001fefb0 = v7054;

    // 0x180d09ddc: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x71;
    *(uint8_t*)0x7fff001fefde = 0x41;
    *(uint8_t*)0x7fff001fefdd = 0x8c;
    *(uint8_t*)0x7fff001fefdc = 0x8e;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0x2d;
    *(uint8_t*)0x7fff001fefd9 = 0x72;
    *(uint64_t*)0x7fff001fefd8 = v7103;

    // 0x1803e4c5c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4c61;

    // 0x1803e4c69: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4c6e;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t308;
    *(uint8_t*)0x7fff001feff6 = t309;
    *(uint8_t*)0x7fff001feff5 = t310;
    *(uint8_t*)0x7fff001feff4 = t311;
    *(uint8_t*)0x7fff001feff3 = t312;
    *(uint8_t*)0x7fff001feff2 = t313;
    *(uint8_t*)0x7fff001feff1 = t314;
    *(uint64_t*)0x7fff001feff0 = v7266;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t315;
    *(uint8_t*)0x7fff001fefee = t316;
    *(uint8_t*)0x7fff001fefed = t317;
    *(uint8_t*)0x7fff001fefec = t318;
    *(uint8_t*)0x7fff001fefeb = t319;
    *(uint8_t*)0x7fff001fefea = t320;
    *(uint8_t*)0x7fff001fefe9 = t321;
    *(uint64_t*)0x7fff001fefe8 = v7224;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t322;
    *(uint8_t*)0x7fff001fefe6 = t323;
    *(uint8_t*)0x7fff001fefe5 = t324;
    *(uint8_t*)0x7fff001fefe4 = t325;
    *(uint8_t*)0x7fff001fefe3 = t326;
    *(uint8_t*)0x7fff001fefe2 = t327;
    *(uint8_t*)0x7fff001fefe1 = t328;
    *(uint64_t*)0x7fff001fefe0 = v7258;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7252;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t329;
```
