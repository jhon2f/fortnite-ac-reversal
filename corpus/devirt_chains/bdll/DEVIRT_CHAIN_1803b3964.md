# Devirtualized pseudocode — chain bdll_1803b3964

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3964` |
| seed | `0xe506f41f0f63d83d` |
| insns_emulated | `10000` |
| expected_insns | `1297` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd01158ce3b5d091` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 18672 |
| stmts after lifting | 19879 |
| constant-only writes before fold | 19005 |
| constant-only writes after fold  | 19005 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 18221 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0xbd01158ce3b58d0f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbd01158ce3b5d093
```

## CSE common sub-expressions

```
    t1 = (v2916 - v2831)
    t2 = (v2959 + v2831)
    t3 = (0x48 + v3583)
    t4 = (v3587 & v3585)
    t5 = (v3583 >> 0x27)
    t6 = zext<?>(v3619)
    t7 = (v3620 << 0x27)
    t8 = (v3641 | v3589)
    t9 = (v3759 - v3648)
   t10 = (v3648 - v4024)
   t11 = (v4026 - v3549)
   t12 = (v4050 + v4042)
   t13 = (v4052 + v4067)
   t14 = (v4287 - v4140)
   t15 = (v4289 - v4280)
   t16 = (v4347 + v4297)
   t17 = (v4650 - v4100)
   t18 = (v4652 + v4280)
   t19 = (v4660 - v4510)
   t20 = (v4678 + v4676)
   t21 = (v4680 + v4688)
   t22 = (v6552 - v6550)
   t23 = (v6689 + v6550)
   t24 = (v6723 - v6716)
   t25 = (v6733 + v6725)
   t26 = (v6973 - v6975)
   t27 = (v6868 - v6975)
   t28 = (v7448 & v7435)
   t29 = (v7459 >> 0x30)
   t30 = (v7478 >> 0x18)
   t31 = (v7480 & v7487)
   t32 = (v7564 + v6975)
   t33 = zext<?>(v7585)
   t34 = (v7586 + v7586)
   t35 = (v7583 - v7593)
   t36 = (v7635 & v7633)
   t37 = (v7644 & v7633)
   t38 = (v7601 & v7633)
   t39 = (v7716 >> 0x21)
   t40 = (v7725 >> 0x21)
   t41 = (v6975 >> 0x20)
   t42 = (v7564 & v7633)
   t43 = (v7845 >> 0x20)
   t44 = zext<?>(v7862)
   t45 = zext<?>(v7873)
   t46 = zext<?>(v7876)
   t47 = zext<?>(v7894)
   t48 = (v7603 & v7911)
   t49 = zext<?>(v7928)
   t50 = (v7929 << 0x21)
   t51 = (v7937 | v7913)
   t52 = (v7999 - v7944)
   t53 = (v8009 + v7944)
   t54 = (v8732 - v8730)
   t55 = (v8742 + v8730)
   t56 = extract<63:56>(v2059)
   t57 = extract<55:48>(v2059)
   t58 = extract<47:40>(v2059)
   t59 = extract<39:32>(v2059)
   t60 = extract<31:24>(v2059)
   t61 = extract<23:16>(v2059)
   t62 = extract<15:8>(v2059)
   t63 = extract<63:56>(v2050)
   t64 = extract<55:48>(v2050)
   t65 = extract<47:40>(v2050)
   t66 = extract<39:32>(v2050)
   t67 = extract<31:24>(v2050)
   t68 = extract<23:16>(v2050)
   t69 = extract<15:8>(v2050)
   t70 = extract<63:56>(v2056)
   t71 = extract<55:48>(v2056)
   t72 = extract<47:40>(v2056)
   t73 = extract<39:32>(v2056)
   t74 = extract<31:24>(v2056)
   t75 = extract<23:16>(v2056)
   t76 = extract<15:8>(v2056)
   t77 = extract<63:56>(v2048)
   t78 = extract<55:48>(v2048)
   t79 = extract<47:40>(v2048)
   t80 = extract<39:32>(v2048)
   t81 = extract<31:24>(v2048)
   t82 = extract<23:16>(v2048)
   t83 = extract<15:8>(v2048)
   t84 = extract<63:56>(v2049)
   t85 = extract<55:48>(v2049)
   t86 = extract<47:40>(v2049)
   t87 = extract<39:32>(v2049)
   t88 = extract<31:24>(v2049)
   t89 = extract<23:16>(v2049)
   t90 = extract<15:8>(v2049)
   t91 = extract<63:56>(v2055)
   t92 = extract<55:48>(v2055)
   t93 = extract<47:40>(v2055)
   t94 = extract<39:32>(v2055)
   t95 = extract<31:24>(v2055)
   t96 = extract<23:16>(v2055)
   t97 = extract<15:8>(v2055)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2247)
  t113 = extract<55:48>(v2247)
  t114 = extract<47:40>(v2247)
  t115 = extract<39:32>(v2247)
  t116 = extract<31:24>(v2247)
  t117 = extract<23:16>(v2247)
  t118 = extract<15:8>(v2247)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2053)
  t127 = extract<55:48>(v2053)
  t128 = extract<47:40>(v2053)
  t129 = extract<39:32>(v2053)
  t130 = extract<31:24>(v2053)
  t131 = extract<23:16>(v2053)
  t132 = extract<15:8>(v2053)
  t133 = extract<63:56>(v2057)
  t134 = extract<55:48>(v2057)
  t135 = extract<47:40>(v2057)
  t136 = extract<39:32>(v2057)
  t137 = extract<31:24>(v2057)
  t138 = extract<23:16>(v2057)
  t139 = extract<15:8>(v2057)
  t140 = extract<63:56>(v2805)
  t141 = extract<55:48>(v2805)
  t142 = extract<47:40>(v2805)
  t143 = extract<39:32>(v2805)
  t144 = extract<31:24>(v2805)
  t145 = extract<23:16>(v2805)
  t146 = extract<15:8>(v2805)
  t147 = extract<63:56>(v2818)
  t148 = extract<55:48>(v2818)
  t149 = extract<47:40>(v2818)
  t150 = extract<39:32>(v2818)
  t151 = extract<31:24>(v2818)
  t152 = extract<23:16>(v2818)
  t153 = extract<15:8>(v2818)
  t154 = extract<63:56>(v2831)
  t155 = extract<55:48>(v2831)
  t156 = extract<47:40>(v2831)
  t157 = extract<39:32>(v2831)
  t158 = extract<31:24>(v2831)
  t159 = extract<23:16>(v2831)
  t160 = extract<15:8>(v2831)
  t161 = extract<63:56>(v2985)
  t162 = extract<55:48>(v2985)
  t163 = extract<47:40>(v2985)
  t164 = extract<39:32>(v2985)
  t165 = extract<31:24>(v2985)
  t166 = extract<23:16>(v2985)
  t167 = extract<15:8>(v2985)
  t168 = extract<63:56>(v2998)
  t169 = extract<55:48>(v2998)
  t170 = extract<47:40>(v2998)
  t171 = extract<39:32>(v2998)
  t172 = extract<31:24>(v2998)
  t173 = extract<23:16>(v2998)
  t174 = extract<15:8>(v2998)
  t175 = extract<63:56>(v3011)
  t176 = extract<55:48>(v3011)
  t177 = extract<47:40>(v3011)
  t178 = extract<39:32>(v3011)
  t179 = extract<31:24>(v3011)
  t180 = extract<23:16>(v3011)
  t181 = extract<15:8>(v3011)
  t182 = extract<63:56>(v3026)
  t183 = extract<55:48>(v3026)
  t184 = extract<47:40>(v3026)
  t185 = extract<39:32>(v3026)
  t186 = extract<31:24>(v3026)
  t187 = extract<23:16>(v3026)
  t188 = extract<15:8>(v3026)
  t189 = extract<63:56>(v3039)
  t190 = extract<55:48>(v3039)
  t191 = extract<47:40>(v3039)
  t192 = extract<39:32>(v3039)
  t193 = extract<31:24>(v3039)
  t194 = extract<23:16>(v3039)
  t195 = extract<15:8>(v3039)
  t196 = extract<63:56>(v3065)
  t197 = extract<55:48>(v3065)
  t198 = extract<47:40>(v3065)
  t199 = extract<39:32>(v3065)
  t200 = extract<31:24>(v3065)
  t201 = extract<23:16>(v3065)
  t202 = extract<15:8>(v3065)
  t203 = extract<63:56>(v3078)
  t204 = extract<55:48>(v3078)
  t205 = extract<47:40>(v3078)
  t206 = extract<39:32>(v3078)
  t207 = extract<31:24>(v3078)
  t208 = extract<23:16>(v3078)
  t209 = extract<15:8>(v3078)
  t210 = extract<63:56>(v3104)
  t211 = extract<55:48>(v3104)
  t212 = extract<47:40>(v3104)
  t213 = extract<39:32>(v3104)
  t214 = extract<31:24>(v3104)
  t215 = extract<23:16>(v3104)
  t216 = extract<15:8>(v3104)
  t217 = (v3589 - 0x48)
  t218 = (extract<31:0>(v3604) + zext<?>(v3613))
  t219 = extract<63:56>(v6693)
  t220 = extract<55:48>(v6693)
  t221 = extract<47:40>(v6693)
  t222 = extract<39:32>(v6693)
  t223 = extract<31:24>(v6693)
  t224 = extract<23:16>(v6693)
  t225 = extract<15:8>(v6693)
  t226 = extract<63:56>(v7049)
  t227 = extract<55:48>(v7049)
  t228 = extract<47:40>(v7049)
  t229 = extract<39:32>(v7049)
  t230 = extract<31:24>(v7049)
  t231 = extract<23:16>(v7049)
  t232 = extract<15:8>(v7049)
  t233 = extract<63:56>(v7564)
  t234 = extract<55:48>(v7564)
  t235 = extract<47:40>(v7564)
  t236 = extract<39:32>(v7564)
  t237 = extract<31:24>(v7564)
  t238 = extract<23:16>(v7564)
  t239 = extract<15:8>(v7564)
  t240 = (extract<31:0>(v7564) & extract<31:0>(v6975))
  t241 = extract<63:56>(v7646)
  t242 = extract<55:48>(v7646)
  t243 = extract<47:40>(v7646)
  t244 = extract<39:32>(v7646)
  t245 = extract<31:24>(v7646)
  t246 = extract<23:16>(v7646)
  t247 = extract<15:8>(v7646)
  t248 = extract<63:56>((v7564 & v7633))
  t249 = extract<55:48>((v7564 & v7633))
  t250 = extract<47:40>((v7564 & v7633))
  t251 = extract<39:32>((v7564 & v7633))
  t252 = extract<31:24>((v7564 & v7633))
  t253 = extract<23:16>((v7564 & v7633))
  t254 = extract<15:8>((v7564 & v7633))
  t255 = extract<63:56>(v7698)
  t256 = extract<55:48>(v7698)
  t257 = extract<47:40>(v7698)
  t258 = extract<39:32>(v7698)
  t259 = extract<31:24>(v7698)
  t260 = extract<23:16>(v7698)
  t261 = extract<15:8>(v7698)
  t262 = extract<31:0>(v7718)
  t263 = extract<31:0>((v7847 + (v7871 * 0x2)))
  t264 = (v7873 & extract<31:0>(v7836))
  t265 = (v7884 - v7646)
  t266 = ((v7862 + extract<31:0>(v7727)) + zext<?>(v7888))
  t267 = (v7884 - v7913)
  t268 = (v7894 - (v7876 + zext<?>(v7922)))
  t269 = extract<63:56>(v8351)
  t270 = extract<55:48>(v8351)
  t271 = extract<47:40>(v8351)
  t272 = extract<39:32>(v8351)
  t273 = extract<31:24>(v8351)
  t274 = extract<23:16>(v8351)
  t275 = extract<15:8>(v8351)
  t276 = extract<63:56>(v8390)
  t277 = extract<55:48>(v8390)
  t278 = extract<47:40>(v8390)
  t279 = extract<39:32>(v8390)
  t280 = extract<31:24>(v8390)
  t281 = extract<23:16>(v8390)
  t282 = extract<15:8>(v8390)
  t283 = extract<63:56>(v8013)
  t284 = extract<55:48>(v8013)
  t285 = extract<47:40>(v8013)
  t286 = extract<39:32>(v8013)
  t287 = extract<31:24>(v8013)
  t288 = extract<23:16>(v8013)
  t289 = extract<15:8>(v8013)
  t290 = extract<63:56>(v8746)
  t291 = extract<55:48>(v8746)
  t292 = extract<47:40>(v8746)
  t293 = extract<39:32>(v8746)
  t294 = extract<31:24>(v8746)
  t295 = extract<23:16>(v8746)
  t296 = extract<15:8>(v8746)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816ca06d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804274b5: mov rbp, rsp
    rbp = v2770;

    // 0x1804274bf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804274ca: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1804274d3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804274dc: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1804274e4: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18042753f: sub rax, r9
    rax = t1;

    // 0x18042754a: mov r14, rcx
    r14 = v2891;

    // 0x18042755a: mov rsi, rcx
    rsi = v2951;

    // 0x180427561: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18042756d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180427579: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180427588: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180427597: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18042759f: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1804275ae: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1804275cc: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1804275db: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1804275ea: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1804275f6: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180427623: lea rdx, [rsi + r9]
    rdx = t2;

    // 0x180427642: mov rax, r11
    rax = v3167;

    // 0x18042765c: add r8, rdx
    r8 = v3199;

    // 0x18042769d: mov rax, r11
    rax = v3167;

    // 0x1804276b7: add r12, rdx
    r12 = v3296;

    // 0x18042773b: sub r11, rdx
    r11 = v3424;

    // 0x180427742: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2951;

    // 0x180427749: add rsi, rdx
    rsi = v3453;

    // 0x18042775a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3091;

    // 0x18042775e: add r9, rsi
    r9 = v3493;

    // 0x180427761: mov rdx, r14
    rdx = v2947;

    // 0x18042776c: add r9, rbx
    r9 = v3244;

    // 0x18042779d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x1804277a1: lea rax, [rdi + 0x48]
    rax = t3;

    // 0x1804277af: and rcx, rax
    rcx = t4;

    // 0x1804277ba: shr rdi, 0x27
    rdi = t5;

    // 0x1804277c2: adc edi, 0
    rdi = t6;

    // 0x1804277d3: shl rdi, 0x27
    rdi = t7;

    // 0x1804277d7: or rdi, rcx
    rdi = t8;

    // 0x1804277e6: mov rdx, rsi
    rdx = v3655;

    // 0x1804277e9: xor rdx, r15
    rdx = v3657;

    // 0x1804277f0: mov rcx, rdx
    rcx = v3668;

    // 0x1804277f7: mov rax, rdx
    rax = v3668;

    // 0x1804277fe: shr rax, cl
    rax = v3683;

    // 0x18042780b: mov r12, rsi
    r12 = v3655;

    // 0x18042780e: xor r12, r8
    r12 = v3697;

    // 0x180427815: mov rcx, r12
    rcx = v3708;

    // 0x18042781c: mov r10, r12
    r10 = v3708;

    // 0x18042783b: sub r15, rdi
    r15 = t9;

    // 0x180427866: mov rdx, rsi
    rdx = v3655;

    // 0x180427869: mov r8, rsi
    r8 = v3655;

    // 0x180427870: xor rdx, rax
    rdx = v3804;

    // 0x180427877: mov rcx, rdx
    rcx = v3828;

    // 0x18042787e: mov rsi, rdx
    rsi = v3828;

    // 0x180427888: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3461;

    // 0x1804278c3: mov rdx, r8
    rdx = v3808;

    // 0x1804278c6: xor rdx, rax
    rdx = v3927;

    // 0x1804278cd: mov rcx, rdx
    rcx = v3938;

    // 0x1804278d4: mov rsi, rdx
    rsi = v3938;

    // 0x180427907: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3024;

    // 0x18042790b: sub rdi, rsi
    rdi = t10;

    // 0x18042790e: sub rdi, rbx
    rdi = t11;

    // 0x180427911: sub rdi, r14
    rdi = v4034;

    // 0x18042791e: add rax, rdi
    rax = t12;

    // 0x180427923: imul r15, rdx
    r15 = v3761;

    // 0x180427927: mov r11, rdx
    r11 = v4060;

    // 0x18042792e: add rax, r15
    rax = t13;

    // 0x180427934: mov r15, rsi
    r15 = v4024;

    // 0x180427937: add rbx, r14
    rbx = v4092;

    // 0x18042793a: mov r12, r13
    r12 = v3407;

    // 0x180427941: add rbx, rax
    rbx = v4102;

    // 0x180427944: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x180427948: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3411;

    // 0x18042794c: sub rax, rdx
    rax = v4124;

    // 0x180427954: mov r14, qword ptr [rbp - 0x30]
    r14 = v2831;

    // 0x180427958: mov rcx, r14
    rcx = v4140;

    // 0x18042795b: sub rcx, rdx
    rcx = v4142;

    // 0x18042795e: add rdx, rax
    rdx = v4136;

    // 0x180427961: sub rcx, rax
    rcx = v4144;

    // 0x180427968: add rcx, rdx
    rcx = v4152;

    // 0x180427983: mov r13, qword ptr [rbp - 0x20]
    r13 = v2833;

    // 0x180427991: mov rdx, r10
    rdx = v4204;

    // 0x180427997: mov rcx, rdx
    rcx = v4208;

    // 0x1804279aa: mov rcx, r15
    rcx = v4100;

    // 0x1804279c7: imul rsi, r11
    rsi = v4228;

    // 0x1804279db: mov rax, r10
    rax = v4204;

    // 0x1804279de: sub rax, r14
    rax = t14;

    // 0x1804279e1: sub rax, rdi
    rax = t15;

    // 0x1804279ee: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3091;

    // 0x1804279f2: mov r10, rbx
    r10 = v4307;

    // 0x1804279f5: xor r10, rsi
    r10 = v4305;

    // 0x1804279fc: mov rcx, r10
    rcx = v4318;

    // 0x180427a03: mov r11, r10
    r11 = v4318;

    // 0x180427a17: add r9, rax
    r9 = t16;

    // 0x180427a2b: mov r10, rbx
    r10 = v4307;

    // 0x180427a2e: xor r10, rsi
    r10 = v4368;

    // 0x180427a35: mov rcx, r10
    rcx = v4379;

    // 0x180427a3c: mov rax, r10
    rax = v4379;

    // 0x180427a5a: mov r10, rbx
    r10 = v4307;

    // 0x180427a5d: mov r14, rbx
    r14 = v4307;

    // 0x180427a60: xor r10, rsi
    r10 = v4426;

    // 0x180427a67: mov rcx, r10
    rcx = v4439;

    // 0x180427a6e: mov rbx, r10
    rbx = v4439;

    // 0x180427aaf: or rsi, rcx
    rsi = v4470;

    // 0x180427ac3: mov r10, r14
    r10 = v4430;

    // 0x180427ac6: xor r10, rsi
    r10 = v4544;

    // 0x180427acd: mov rcx, r10
    rcx = v4555;

    // 0x180427ad4: mov r14, r10
    r14 = v4555;

    // 0x180427aeb: mov r8, rcx
    r8 = v4584;

    // 0x180427b17: mov rax, qword ptr [rbp - 0x30]
    rax = v2831;

    // 0x180427b1b: sub rax, r15
    rax = t17;

    // 0x180427b1e: add rax, rdi
    rax = t18;

    // 0x180427b21: sub rax, rbx
    rax = t19;

    // 0x180427b24: mov rsi, rax
    rsi = v4668;

    // 0x180427b31: add rax, rsi
    rax = t20;

    // 0x180427b34: imul r9, rcx
    r9 = v4349;

    // 0x180427b38: add rax, r9
    rax = t21;

    // 0x180427b58: mov r13, qword ptr [rbp - 0x10]
    r13 = v4060;

    // 0x180427b5c: imul rsi, r13
    rsi = v4719;

    // 0x180427b66: mov r14, qword ptr [rbp - 0x28]
    r14 = v2947;

    // 0x180427b6e: sub rcx, rax
    rcx = v4741;

    // 0x180427b81: add rbx, rax
    rbx = v4773;

    // 0x180427b8f: add rbx, rdx
    rbx = v4781;

    // 0x180427ba0: mov rax, rdx
    rax = v4814;

    // 0x180427bad: sub rcx, rdx
    rcx = v4826;

    // 0x180427bb0: mov r15, rdx
    r15 = v4814;

    // 0x180427bb3: imul rcx, r13
    rcx = v4828;

    // 0x180427bba: mov r10, rcx
    r10 = v4842;

    // 0x180427bc7: mov r9, qword ptr [rbp - 0x58]
    r9 = v3480;

    // 0x180427bcb: mov rax, r9
    rax = v4854;

    // 0x180427bce: xor rax, rsi
    rax = v4852;

    // 0x180427bd5: mov rcx, rax
    rcx = v4865;

    // 0x180427bdc: mov rdx, rax
    rdx = v4865;

    // 0x180427bf3: mov r8, r9
    r8 = v4854;

    // 0x180427bf6: xor r8, rdi
    r8 = v4901;

    // 0x180427bfd: mov rcx, r8
    rcx = v4912;

    // 0x180427c04: mov rax, r8
    rax = v4912;

    // 0x180427c26: mov r8, r9
    r8 = v4854;

    // 0x180427c29: mov rbx, r9
    rbx = v4854;

    // 0x180427c2c: xor r8, rdi
    r8 = v4963;

    // 0x180427c33: mov rcx, r8
    rcx = v4976;

    // 0x180427c3a: mov r9, r8
    r9 = v4976;

    // 0x180427c72: mov r8, rbx
    r8 = v4967;

    // 0x180427c75: xor r8, rdx
    r8 = v5042;

    // 0x180427c7c: mov rcx, r8
    rcx = v5053;

    // 0x180427c83: mov r9, r8
    r9 = v5053;

    // 0x180427cc1: mov r8, rbx
    r8 = v4967;

    // 0x180427cc4: xor r8, rdi
    r8 = v5140;

    // 0x180427ccb: mov rcx, r8
    rcx = v5151;

    // 0x180427cd2: mov r9, r8
    r9 = v5151;

    // 0x180427cf8: mov r9, rcx
    r9 = v5215;

    // 0x180427d05: mov r8, r15
    r8 = v4836;

    // 0x180427d08: xor r8, rax
    r8 = v5219;

    // 0x180427d0f: mov rcx, r8
    rcx = v5230;

    // 0x180427d16: mov rdi, r8
    rdi = v5230;

    // 0x180427d3b: mov r8, r15
    r8 = v4836;

    // 0x180427d3e: mov r13, r15
    r13 = v4836;

    // 0x180427d41: xor r8, rdx
    r8 = v5288;

    // 0x180427d48: mov rcx, r8
    rcx = v5301;

    // 0x180427d4f: mov rax, r8
    rax = v5301;

    // 0x180427d70: mov r10, rcx
    r10 = v5350;

    // 0x180427d84: mov rdi, r15
    rdi = v4836;

    // 0x180427d87: xor rdi, rdx
    rdi = v5370;

    // 0x180427d8e: mov rcx, rdi
    rcx = v5381;

    // 0x180427d95: mov r8, rdi
    r8 = v5381;

    // 0x180427dc1: mov r15, qword ptr [rbp - 0x20]
    r15 = v2833;

    // 0x180427dd1: mov r12, r15
    r12 = v5452;

    // 0x180427de5: sub rdx, rsi
    rdx = v5489;

    // 0x180427dec: mov rcx, r10
    rcx = v5357;

    // 0x180427e03: mov r8, r13
    r8 = v5292;

    // 0x180427e06: xor r8, rdi
    r8 = v5514;

    // 0x180427e0d: mov rcx, r8
    rcx = v5536;

    // 0x180427e14: mov r10, r8
    r10 = v5536;

    // 0x180427e28: mov r9, r14
    r9 = v4749;

    // 0x180427e4a: mov rbx, rcx
    rbx = v5621;

    // 0x180427e57: mov r10, r13
    r10 = v5292;

    // 0x180427e5a: xor r10, r8
    r10 = v5625;

    // 0x180427e61: mov rcx, r10
    rcx = v5636;

    // 0x180427e68: mov r13, r10
    r13 = v5636;

    // 0x180427e8d: add rdx, rsi
    rdx = v5448;

    // 0x180427e90: mov rsi, r13
    rsi = v5696;

    // 0x180427e93: sub rsi, rdx
    rsi = v5722;

    // 0x180427ea0: mov r8, qword ptr [rbp - 0x70]
    r8 = v3091;

    // 0x180427ea4: xor r8, rdi
    r8 = v5732;

    // 0x180427eab: mov rcx, r8
    rcx = v5743;

    // 0x180427eb2: mov r10, r8
    r10 = v5743;

    // 0x180427eb9: shr r10, cl
    r10 = v5758;

    // 0x180427ec9: mov r14, qword ptr [rbp - 0x38]
    r14 = v4632;

    // 0x180427ee9: add rax, rdx
    rax = v5714;

    // 0x180427eec: mov rcx, r10
    rcx = v5813;

    // 0x180427eef: sub rcx, rax
    rcx = v5843;

    // 0x180427f09: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3655;

    // 0x180427f0d: xor rsi, rdx
    rsi = v5863;

    // 0x180427f14: mov rcx, rsi
    rcx = v5874;

    // 0x180427f1b: mov r8, rsi
    r8 = v5874;

    // 0x180427f3b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4110;

    // 0x180427f55: sub rsi, rdx
    rsi = v5949;

    // 0x180427f63: mov rcx, r8
    rcx = v5914;

    // 0x180427f66: sub rcx, rax
    rcx = v5976;

    // 0x180427f69: sub rcx, r15
    rcx = v5978;

    // 0x180427f6c: sub rcx, rsi
    rcx = v5986;

    // 0x180427f86: mov r9, qword ptr [rbp - 0x48]
    r9 = v5292;

    // 0x180427f8a: mov r11, r9
    r11 = v6014;

    // 0x180427f8d: xor r11, r10
    r11 = v6012;

    // 0x180427f94: mov rcx, r11
    rcx = v6025;

    // 0x180427f9b: mov r8, r11
    r8 = v6025;

    // 0x180427faf: mov r14, r9
    r14 = v6014;

    // 0x180427fb2: xor r14, rbx
    r14 = v6054;

    // 0x180427fb9: mov rcx, r14
    rcx = v6065;

    // 0x180427fc0: mov r13, r14
    r13 = v6065;

    // 0x180427fd8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4060;

    // 0x18042800b: mov r10, r9
    r10 = v6014;

    // 0x18042800e: xor r10, r8
    r10 = v6173;

    // 0x180428015: mov rcx, r10
    rcx = v6184;

    // 0x18042801c: mov r11, r10
    r11 = v6184;

    // 0x18042804a: mov r14, r10
    r14 = v6257;

    // 0x18042805e: mov r10, r9
    r10 = v6014;

    // 0x180428061: xor r10, rbx
    r10 = v6272;

    // 0x180428068: mov rcx, r10
    rcx = v6283;

    // 0x18042806f: mov r11, r10
    r11 = v6283;

    // 0x1804280a6: mov r11, rcx
    r11 = v6360;

    // 0x1804280b3: mov r10, r9
    r10 = v6014;

    // 0x1804280b6: xor r10, r8
    r10 = v6369;

    // 0x1804280bd: mov rcx, r10
    rcx = v6380;

    // 0x1804280c4: mov rbx, r10
    rbx = v6380;

    // 0x1804280cb: shr rbx, cl
    rbx = v6395;

    // 0x1804280df: mov rcx, rbx
    rcx = v6420;

    // 0x1804280e2: sub rcx, rax
    rcx = v6438;

    // 0x1804280e5: sub rcx, r15
    rcx = v6440;

    // 0x1804280e8: sub rcx, rsi
    rcx = v6448;

    // 0x1804280eb: sub rcx, r12
    rcx = v6456;

    // 0x1804280fb: add rdx, qword ptr [rbp - 0xe8]
    rdx = v2792;

    // 0x180428102: add rdx, rsi
    rdx = v6482;

    // 0x180428105: add rdx, r12
    rdx = v6490;

    // 0x18042811d: add rcx, rax
    rcx = v6508;

    // 0x180428127: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3078;

    // 0x18042812e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x180428132: sub r8, rdi
    r8 = t22;

    // 0x180428135: mov rcx, r11
    rcx = v6367;

    // 0x180428138: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5959;

    // 0x18042813c: or rcx, rbx
    rcx = v6564;

    // 0x18042813f: mov rax, qword ptr [rbp - 0x78]
    rax = v4610;

    // 0x180428143: or rax, qword ptr [rbp - 0x80]
    rax = v4524;

    // 0x18042814a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5603;

    // 0x180428158: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2861;

    // 0x180428177: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6118;

    // 0x18042817b: mov rax, rsi
    rax = v6629;

    // 0x18042817e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5784;

    // 0x180428182: or rax, r10
    rax = v6633;

    // 0x180428185: mov r9, qword ptr [rbp - 0x30]
    r9 = v5667;

    // 0x180428189: or rax, r9
    rax = v6642;

    // 0x18042818c: or rax, rcx
    rax = v6566;

    // 0x18042818f: mov r14, rcx
    r14 = v6566;

    // 0x180428192: or r14, rsi
    r14 = v6629;

    // 0x180428195: mov r11, rsi
    r11 = v6629;

    // 0x180428198: or r14, rdx
    r14 = v6622;

    // 0x18042819f: mov rcx, r8
    rcx = v6554;

    // 0x1804281a2: imul rcx, r14
    rcx = v6687;

    // 0x1804281a6: add rcx, rdi
    rcx = t23;

    // 0x1804281b7: mov r13, qword ptr [rbp - 0x20]
    r13 = v2833;

    // 0x1804281be: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2818;

    // 0x1804281c2: sub rsi, rcx
    rsi = t24;

    // 0x1804281cf: add rdx, rsi
    rdx = t25;

    // 0x1804281d2: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5259;

    // 0x1804281d9: mov rsi, r14
    rsi = v6743;

    // 0x1804281f0: sub rdi, rsi
    rdi = v6760;

    // 0x180428200: sub rdx, rsi
    rdx = v6735;

    // 0x180428203: add rsi, rcx
    rsi = v6716;

    // 0x180428206: mov r15, qword ptr [rbp - 0x68]
    r15 = v5471;

    // 0x18042820e: sub rdx, r8
    rdx = v6786;

    // 0x180428211: add rsi, r8
    rsi = v6794;

    // 0x180428225: add rcx, rdx
    rcx = v6834;

    // 0x180428246: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2985;

    // 0x18042824d: mov r12, qword ptr [rbp - 0x48]
    r12 = v5292;

    // 0x180428251: sub rdi, r12
    rdi = v6876;

    // 0x180428254: mov r8, r14
    r8 = v6743;

    // 0x180428257: mov rdx, r14
    rdx = v6743;

    // 0x18042825e: mov rsi, rcx
    rsi = v6868;

    // 0x180428261: sub rsi, r12
    rsi = v6896;

    // 0x180428264: sub rsi, rdx
    rsi = v6898;

    // 0x180428267: sub rdi, rdx
    rdi = v6880;

    // 0x18042826a: add rdx, r12
    rdx = v6878;

    // 0x180428271: add rdx, rsi
    rdx = v6930;

    // 0x180428274: sub rdi, rsi
    rdi = v6914;

    // 0x18042827b: add rdi, rdx
    rdi = v6934;

    // 0x180428285: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2998;

    // 0x18042828c: mov r14, qword ptr [rbp - 0x158]
    r14 = v3039;

    // 0x180428293: sub rsi, r14
    rsi = t26;

    // 0x180428296: mov rdx, r8
    rdx = v6888;

    // 0x18042829d: sub rcx, r14
    rcx = t27;

    // 0x1804282a0: sub rcx, rdx
    rcx = v6991;

    // 0x1804282a3: sub rsi, rdx
    rsi = v6977;

    // 0x1804282a6: add rdx, r14
    rdx = v6975;

    // 0x1804282a9: mov rdi, r15
    rdi = v6802;

    // 0x1804282b0: add rdx, rcx
    rdx = v7015;

    // 0x1804282b3: sub rsi, rcx
    rsi = v7007;

    // 0x1804282ba: add rsi, rdx
    rsi = v7029;

    // 0x1804282c4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3026;

    // 0x1804282cb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3480;

    // 0x1804282cf: sub rax, rdx
    rax = v7068;

    // 0x1804282d2: mov rcx, r11
    rcx = v6667;

    // 0x1804282d5: mov r15, r11
    r15 = v6667;

    // 0x1804282d8: mov r11, rbx
    r11 = v6564;

    // 0x1804282db: or rcx, rbx
    rcx = v6564;

    // 0x1804282e2: or rdi, r10
    rdi = v6633;

    // 0x1804282e5: or rdi, rcx
    rdi = v7086;

    // 0x1804282e8: or rdi, r8
    rdi = v6888;

    // 0x1804282eb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6367;

    // 0x1804282ef: or rdi, rbx
    rdi = v7125;

    // 0x1804282f2: or rdi, r9
    rdi = v6642;

    // 0x180428300: add rax, rdx
    rax = v7070;

    // 0x18042830a: mov rax, r13
    rax = v6714;

    // 0x180428311: mov rcx, rax
    rcx = v7184;

    // 0x180428314: mov r8, qword ptr [rbp - 0x90]
    r8 = v3052;

    // 0x18042831b: mov rax, r8
    rax = v7194;

    // 0x180428334: mov r9, qword ptr [rbp - 0x18]
    r9 = v3655;

    // 0x180428338: mov rsi, r9
    rsi = v7216;

    // 0x18042833b: xor rsi, rax
    rsi = v7214;

    // 0x180428342: mov rcx, rsi
    rcx = v7227;

    // 0x180428349: mov rdi, rsi
    rdi = v7227;

    // 0x180428364: mov rsi, r9
    rsi = v7216;

    // 0x180428367: xor rsi, rax
    rsi = v7267;

    // 0x18042836e: mov rcx, rsi
    rcx = v7278;

    // 0x180428371: mov r9, rsi
    r9 = v7278;

    // 0x1804283a8: mov rcx, r8
    rcx = v7194;

    // 0x1804283b5: sub rax, rdx
    rax = v7358;

    // 0x1804283c9: add rsi, rdx
    rsi = v7354;

    // 0x1804283cc: add rcx, rsi
    rcx = v7344;

    // 0x1804283d6: add rsi, rcx
    rsi = v7396;

    // 0x1804283e2: mov rbx, r12
    rbx = v6878;

    // 0x1804283e8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3065;

    // 0x1804283ef: mov rsi, rcx
    rsi = v7446;

    // 0x1804283f2: and rsi, rdx
    rsi = t28;

    // 0x1804283f5: mov rdi, rsi
    rdi = v7450;

    // 0x1804283f8: mov r13, rcx
    r13 = v7446;

    // 0x1804283fb: shr r13, 0x30
    r13 = t29;

    // 0x180428403: mov r10, rbx
    r10 = v7439;

    // 0x18042840a: mov rsi, rcx
    rsi = v7446;

    // 0x18042840d: shr rsi, 0x18
    rsi = t30;

    // 0x180428416: and rsi, rcx
    rsi = t31;

    // 0x18042841d: mov rdx, r10
    rdx = v7496;

    // 0x180428424: add rdx, rbx
    rdx = v7474;

    // 0x180428427: mov rax, r12
    rax = v6878;

    // 0x180428434: mov rcx, rax
    rcx = v7526;

    // 0x18042843b: mov r9, rcx
    r9 = v7539;

    // 0x180428442: add r9, rdx
    r9 = v7509;

    // 0x180428445: mov r11, r9
    r11 = v7552;

    // 0x180428448: mov rax, qword ptr [rbp - 0xe0]
    rax = v3011;

    // 0x18042844f: add r9, rax
    r9 = v7562;

    // 0x180428456: lea r8, [r9 + r14]
    r8 = t32;

    // 0x18042845a: and r9d, r14d
    r9 = t33;

    // 0x18042845d: add r9, r9
    r9 = t34;

    // 0x180428460: mov r15, r8
    r15 = v7583;

    // 0x180428463: sub r8, r9
    r8 = t35;

    // 0x18042847f: mov r9, rax
    r9 = v7562;

    // 0x180428482: and r9, r12
    r9 = t36;

    // 0x180428485: mov rdi, r14
    rdi = v6975;

    // 0x180428488: and rdi, r12
    rdi = t37;

    // 0x18042848f: mov rdi, rdx
    rdi = v7509;

    // 0x1804284a6: and r15, r12
    r15 = t38;

    // 0x1804284ad: mov r12, rax
    r12 = v7562;

    // 0x1804284b0: shr r12, 0x21
    r12 = t39;

    // 0x1804284b4: mov r15, r14
    r15 = v6975;

    // 0x1804284b7: shr r15, 0x21
    r15 = t40;

    // 0x1804284bb: mov rdx, r11
    rdx = v7675;

    // 0x1804284eb: shr r14, 0x20
    r14 = t41;

    // 0x1804284ef: mov rcx, qword ptr [rbp - 0x20]
    rcx = t42;

    // 0x1804284f3: mov rax, rcx
    rax = v7843;

    // 0x1804284f6: shr rax, 0x20
    rax = t43;

    // 0x1804284fd: adc r12d, 0
    r12 = t44;

    // 0x180428501: lea ecx, [r12 + rdx]
    rcx = t44;

    // 0x180428505: lea eax, [rax + rcx*2]
    rax = t45;

    // 0x180428508: and eax, r14d
    rax = t46;

    // 0x18042850b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7698;

    // 0x180428513: adc r12d, r15d
    r12 = t47;

    // 0x180428516: add r12d, edx
    r12 = t47;

    // 0x180428523: and r8, rdx
    r8 = t48;

    // 0x180428529: sbb r12d, eax
    r12 = t49;

    // 0x18042852c: shl r12, 0x21
    r12 = t50;

    // 0x180428530: or r12, r8
    r12 = t51;

    // 0x18042853c: or rax, qword ptr [rbp - 0xd0]
    rax = v2861;

    // 0x180428543: mov r13, qword ptr [rbp - 0x38]
    r13 = v5784;

    // 0x180428547: or rax, r13
    rax = v7962;

    // 0x18042854a: or rax, qword ptr [rbp - 0x60]
    rax = v7971;

    // 0x18042854e: or rax, qword ptr [rbp - 0x28]
    rax = v7978;

    // 0x180428552: or rax, qword ptr [rbp - 0x30]
    rax = v7985;

    // 0x180428556: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3065;

    // 0x18042855d: sub r9, r12
    r9 = t52;

    // 0x180428560: imul r9, rax
    r9 = v8001;

    // 0x180428564: add r9, r12
    r9 = t53;

    // 0x18042856c: mov r11, qword ptr [rbp - 0x168]
    r11 = v3145;

    // 0x18042859c: mov r15, r11
    r15 = v8023;

    // 0x1804285a8: mov rsi, r11
    rsi = v8023;

    // 0x1804285e0: mov r8, r11
    r8 = v8023;

    // 0x1804285e3: mov rcx, r11
    rcx = v8023;

    // 0x1804285f5: mov r11, r8
    r11 = v8226;

    // 0x18042861c: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5109;

    // 0x180428631: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x180428638: mov r14, qword ptr [rbp - 0x120]
    r14 = v6531;

    // 0x180428643: mov rax, qword ptr [rbp - 0x40]
    rax = v6693;

    // 0x18042864c: mov rax, qword ptr [rbp - 0x78]
    rax = v6838;

    // 0x180428655: mov rax, qword ptr [rbp - 0x98]
    rax = v6954;

    // 0x180428661: mov rax, qword ptr [rbp - 0xa0]
    rax = v7049;

    // 0x180428670: mov rax, qword ptr [rbp - 0xa8]
    rax = v7156;

    // 0x18042867f: mov rax, qword ptr [rbp - 0x18]
    rax = v7416;

    // 0x1804286b4: mov r9, rax
    r9 = v8482;

    // 0x1804286cd: mov r11, r8
    r11 = v8514;

    // 0x1804286e5: mov rcx, rsi
    rcx = v8539;

    // 0x180428741: mov r9, qword ptr [rbp - 0x70]
    r9 = v3091;

    // 0x180428745: mov rcx, r9
    rcx = v8695;

    // 0x180428753: add rcx, rax
    rcx = v8688;

    // 0x18042875e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3011;

    // 0x180428765: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3104;

    // 0x18042876c: sub rcx, rax
    rcx = t54;

    // 0x18042876f: imul rcx, qword ptr [rbp - 0x80]
    rcx = v8734;

    // 0x180428774: add rcx, rax
    rcx = t55;

    // 0x180428789: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3130;

    // 0x180428790: sub rsi, rax
    rsi = v8769;

    // 0x180428798: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3117;

    // 0x18042879f: sbb rdi, rcx
    rdi = v8781;

    // 0x1804287a2: mov r10, qword ptr [rbp - 0x128]
    r10 = v6257;

    // 0x1804287b0: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4110;

    // 0x1804287cc: mov r8, qword ptr [rbp - 0x160]
    r8 = v4011;

    // 0x1804287e6: or r8, rdx
    r8 = v8852;

    // 0x1804287e9: or r8, r10
    r8 = v8859;

    // 0x1804287ec: mov rdx, rdi
    rdx = v8783;

    // 0x1804287f7: add r8, rax
    r8 = v8767;

    // 0x1804287fd: mov rdi, rdx
    rdi = v8891;

    // 0x18042880a: mov rsi, r9
    rsi = v8695;

    // 0x18042880d: xor rsi, rdx
    rsi = v8901;

    // 0x180428814: mov rcx, rsi
    rcx = v8912;

    // 0x18042881b: mov rax, rsi
    rax = v8912;

    // 0x180428846: mov rsi, r9
    rsi = v8695;

    // 0x180428849: xor rsi, rdx
    rsi = v8974;

    // 0x180428850: mov rcx, rsi
    rcx = v8985;

    // 0x180428853: mov rdi, rsi
    rdi = v8985;

    // 0x180428878: mov r10, qword ptr [rbp - 0x190]
    r10 = v2972;

    // 0x18042887f: mov r9, qword ptr [rbp - 0x148]
    r9 = v5813;

    // 0x180428889: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5696;

    // 0x180428893: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x18042889d: mov r8, rdx
    r8 = v9065;

    // 0x1804288c6: sub rcx, rdx
    rcx = v9075;

    // 0x1804288d1: sub rcx, rsi
    rcx = v9107;

    // 0x1804288e8: add rdx, rax
    rdx = v9034;

    // 0x1804288eb: add rdx, rsi
    rdx = v9153;

    // 0x1804288fb: mov r11, qword ptr [rbp - 0x28]
    r11 = v6367;

    // 0x180428903: add rax, rdi
    rax = v9171;

    // 0x18042892c: add rcx, rax
    rcx = v9216;

    // 0x180428941: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5259;

    // 0x180428964: add rcx, rdx
    rcx = v9261;

    // 0x18042896c: sub rdx, rcx
    rdx = v9257;

    // 0x180428979: add rsi, rdx
    rsi = v9283;

    // 0x180428981: sub rdx, rsi
    rdx = v9275;

    // 0x18042898e: add rdi, rdx
    rdi = v9305;

    // 0x180428995: sub rdx, rdi
    rdx = v9297;

    // 0x1804289a2: add r8, rdx
    r8 = v9327;

    // 0x1804289aa: sub rdx, r8
    rdx = v9319;

    // 0x1804289b7: add r9, rdx
    r9 = v9349;

    // 0x1804289be: add rax, r10
    rax = v9041;

    // 0x1804289c1: add rax, rcx
    rax = v9363;

    // 0x1804289c4: add rax, rsi
    rax = v9371;

    // 0x1804289c7: add rax, rdi
    rax = v9379;

    // 0x1804289ca: add rax, r8
    rax = v9387;

    // 0x1804289cd: add rax, r9
    rax = v9395;

    // 0x1804289e7: pop rbp
    rbp = v2057;

    // 0x1803945e9: mov rsp, r12
    rsp = v8336;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8351;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8364;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8377;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8390;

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
    r9 = v8403;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8416;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8013;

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
    rax = v8711;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8746;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803945f9: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t56;
    *(uint8_t*)0x7fff001fee4e = t57;
    *(uint8_t*)0x7fff001fee4d = t58;
    *(uint8_t*)0x7fff001fee4c = t59;
    *(uint8_t*)0x7fff001fee4b = t60;
    *(uint8_t*)0x7fff001fee4a = t61;
    *(uint8_t*)0x7fff001fee49 = t62;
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
    *(uint8_t*)0x7fff001fee7f = t63;
    *(uint8_t*)0x7fff001fee7e = t64;
    *(uint8_t*)0x7fff001fee7d = t65;
    *(uint8_t*)0x7fff001fee7c = t66;
    *(uint8_t*)0x7fff001fee7b = t67;
    *(uint8_t*)0x7fff001fee7a = t68;
    *(uint8_t*)0x7fff001fee79 = t69;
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
    *(uint8_t*)0x7fff001fee27 = t70;
    *(uint8_t*)0x7fff001fee26 = t71;
    *(uint8_t*)0x7fff001fee25 = t72;
    *(uint8_t*)0x7fff001fee24 = t73;
    *(uint8_t*)0x7fff001fee23 = t74;
    *(uint8_t*)0x7fff001fee22 = t75;
    *(uint8_t*)0x7fff001fee21 = t76;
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
    *(uint8_t*)0x7fff001feebf = t77;
    *(uint8_t*)0x7fff001feebe = t78;
    *(uint8_t*)0x7fff001feebd = t79;
    *(uint8_t*)0x7fff001feebc = t80;
    *(uint8_t*)0x7fff001feebb = t81;
    *(uint8_t*)0x7fff001feeba = t82;
    *(uint8_t*)0x7fff001feeb9 = t83;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t84;
    *(uint8_t*)0x7fff001feec6 = t85;
    *(uint8_t*)0x7fff001feec5 = t86;
    *(uint8_t*)0x7fff001feec4 = t87;
    *(uint8_t*)0x7fff001feec3 = t88;
    *(uint8_t*)0x7fff001feec2 = t89;
    *(uint8_t*)0x7fff001feec1 = t90;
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
    *(uint8_t*)0x7fff001feee7 = t91;
    *(uint8_t*)0x7fff001feee6 = t92;
    *(uint8_t*)0x7fff001feee5 = t93;
    *(uint8_t*)0x7fff001feee4 = t94;
    *(uint8_t*)0x7fff001feee3 = t95;
    *(uint8_t*)0x7fff001feee2 = t96;
    *(uint8_t*)0x7fff001feee1 = t97;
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
    *(uint8_t*)0x7fff001feeff = t98;
    *(uint8_t*)0x7fff001feefe = t99;
    *(uint8_t*)0x7fff001feefd = t100;
    *(uint8_t*)0x7fff001feefc = t101;
    *(uint8_t*)0x7fff001feefb = t102;
    *(uint8_t*)0x7fff001feefa = t103;
    *(uint8_t*)0x7fff001feef9 = t104;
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
    *(uint8_t*)0x7fff001fef0f = t105;
    *(uint8_t*)0x7fff001fef0e = t106;
    *(uint8_t*)0x7fff001fef0d = t107;
    *(uint8_t*)0x7fff001fef0c = t108;
    *(uint8_t*)0x7fff001fef0b = t109;
    *(uint8_t*)0x7fff001fef0a = t110;
    *(uint8_t*)0x7fff001fef09 = t111;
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
    *(uint8_t*)0x7fff001fef37 = t112;
    *(uint8_t*)0x7fff001fef36 = t113;
    *(uint8_t*)0x7fff001fef35 = t114;
    *(uint8_t*)0x7fff001fef34 = t115;
    *(uint8_t*)0x7fff001fef33 = t116;
    *(uint8_t*)0x7fff001fef32 = t117;
    *(uint8_t*)0x7fff001fef31 = t118;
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
    *(uint8_t*)0x7fff001fef67 = t119;
    *(uint8_t*)0x7fff001fef66 = t120;
    *(uint8_t*)0x7fff001fef65 = t121;
    *(uint8_t*)0x7fff001fef64 = t122;
    *(uint8_t*)0x7fff001fef63 = t123;
    *(uint8_t*)0x7fff001fef62 = t124;
    *(uint8_t*)0x7fff001fef61 = t125;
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
    *(uint8_t*)0x7fff001fef7f = t126;
    *(uint8_t*)0x7fff001fef7e = t127;
    *(uint8_t*)0x7fff001fef7d = t128;
    *(uint8_t*)0x7fff001fef7c = t129;
    *(uint8_t*)0x7fff001fef7b = t130;
    *(uint8_t*)0x7fff001fef7a = t131;
    *(uint8_t*)0x7fff001fef79 = t132;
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
    *(uint8_t*)0x7fff001fefbf = t133;
    *(uint8_t*)0x7fff001fefbe = t134;
    *(uint8_t*)0x7fff001fefbd = t135;
    *(uint8_t*)0x7fff001fefbc = t136;
    *(uint8_t*)0x7fff001fefbb = t137;
    *(uint8_t*)0x7fff001fefba = t138;
    *(uint8_t*)0x7fff001fefb9 = t139;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803b397b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816ca07e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816ca08f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804274b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t133;
    *(uint8_t*)0x7fff001fee36 = t134;
    *(uint8_t*)0x7fff001fee35 = t135;
    *(uint8_t*)0x7fff001fee34 = t136;
    *(uint8_t*)0x7fff001fee33 = t137;
    *(uint8_t*)0x7fff001fee32 = t138;
    *(uint8_t*)0x7fff001fee31 = t139;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804274c3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb0;
    *(uint8_t*)0x7fff001fed4e = 0x6e;
    *(uint8_t*)0x7fff001fed4d = 0xea;
    *(uint8_t*)0x7fff001fed4c = 0x84;
    *(uint8_t*)0x7fff001fed4b = 0x23;
    *(uint8_t*)0x7fff001fed4a = 0x4c;
    *(uint8_t*)0x7fff001fed49 = 0xc4;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1804274cf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t140;
    *(uint8_t*)0x7fff001fedf6 = t141;
    *(uint8_t*)0x7fff001fedf5 = t142;
    *(uint8_t*)0x7fff001fedf4 = t143;
    *(uint8_t*)0x7fff001fedf3 = t144;
    *(uint8_t*)0x7fff001fedf2 = t145;
    *(uint8_t*)0x7fff001fedf1 = t146;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1804274d8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t147;
    *(uint8_t*)0x7fff001fedd6 = t148;
    *(uint8_t*)0x7fff001fedd5 = t149;
    *(uint8_t*)0x7fff001fedd4 = t150;
    *(uint8_t*)0x7fff001fedd3 = t151;
    *(uint8_t*)0x7fff001fedd2 = t152;
    *(uint8_t*)0x7fff001fedd1 = t153;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x180427505: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfe55f4724530139f;

    // 0x18042750b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2861;

    // 0x18042751e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfe55f472453013a0;

    // 0x180427531: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x180427542: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t154;
    *(uint8_t*)0x7fff001fee06 = t155;
    *(uint8_t*)0x7fff001fee05 = t156;
    *(uint8_t*)0x7fff001fee04 = t157;
    *(uint8_t*)0x7fff001fee03 = t158;
    *(uint8_t*)0x7fff001fee02 = t159;
    *(uint8_t*)0x7fff001fee01 = t160;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x18042755d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x180427566: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2972;

    // 0x180427572: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t161;
    *(uint8_t*)0x7fff001fed9e = t162;
    *(uint8_t*)0x7fff001fed9d = t163;
    *(uint8_t*)0x7fff001fed9c = t164;
    *(uint8_t*)0x7fff001fed9b = t165;
    *(uint8_t*)0x7fff001fed9a = t166;
    *(uint8_t*)0x7fff001fed99 = t167;
    *(uint64_t*)0x7fff001fed98 = v2985;

    // 0x180427581: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t168;
    *(uint8_t*)0x7fff001fed96 = t169;
    *(uint8_t*)0x7fff001fed95 = t170;
    *(uint8_t*)0x7fff001fed94 = t171;
    *(uint8_t*)0x7fff001fed93 = t172;
    *(uint8_t*)0x7fff001fed92 = t173;
    *(uint8_t*)0x7fff001fed91 = t174;
    *(uint64_t*)0x7fff001fed90 = v2998;

    // 0x180427590: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t175;
    *(uint8_t*)0x7fff001fed56 = t176;
    *(uint8_t*)0x7fff001fed55 = t177;
    *(uint8_t*)0x7fff001fed54 = t178;
    *(uint8_t*)0x7fff001fed53 = t179;
    *(uint8_t*)0x7fff001fed52 = t180;
    *(uint8_t*)0x7fff001fed51 = t181;
    *(uint64_t*)0x7fff001fed50 = v3011;

    // 0x1804275a7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t182;
    *(uint8_t*)0x7fff001fed8e = t183;
    *(uint8_t*)0x7fff001fed8d = t184;
    *(uint8_t*)0x7fff001fed8c = t185;
    *(uint8_t*)0x7fff001fed8b = t186;
    *(uint8_t*)0x7fff001fed8a = t187;
    *(uint8_t*)0x7fff001fed89 = t188;
    *(uint64_t*)0x7fff001fed88 = v3026;

    // 0x1804275b6: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t189;
    *(uint8_t*)0x7fff001fecde = t190;
    *(uint8_t*)0x7fff001fecdd = t191;
    *(uint8_t*)0x7fff001fecdc = t192;
    *(uint8_t*)0x7fff001fecdb = t193;
    *(uint8_t*)0x7fff001fecda = t194;
    *(uint8_t*)0x7fff001fecd9 = t195;
    *(uint64_t*)0x7fff001fecd8 = v3039;

    // 0x1804275c5: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3052;

    // 0x1804275d4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t196;
    *(uint8_t*)0x7fff001fed5e = t197;
    *(uint8_t*)0x7fff001fed5d = t198;
    *(uint8_t*)0x7fff001fed5c = t199;
    *(uint8_t*)0x7fff001fed5b = t200;
    *(uint8_t*)0x7fff001fed5a = t201;
    *(uint8_t*)0x7fff001fed59 = t202;
    *(uint64_t*)0x7fff001fed58 = v3065;

    // 0x1804275e3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t203;
    *(uint8_t*)0x7fff001fedae = t204;
    *(uint8_t*)0x7fff001fedad = t205;
    *(uint8_t*)0x7fff001fedac = t206;
    *(uint8_t*)0x7fff001fedab = t207;
    *(uint8_t*)0x7fff001fedaa = t208;
    *(uint8_t*)0x7fff001feda9 = t209;
    *(uint64_t*)0x7fff001feda8 = v3078;

    // 0x1804275f2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3091;

    // 0x1804275fe: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t210;
    *(uint8_t*)0x7fff001fecbe = t211;
    *(uint8_t*)0x7fff001fecbd = t212;
    *(uint8_t*)0x7fff001fecbc = t213;
    *(uint8_t*)0x7fff001fecbb = t214;
    *(uint8_t*)0x7fff001fecba = t215;
    *(uint8_t*)0x7fff001fecb9 = t216;
    *(uint64_t*)0x7fff001fecb8 = v3104;

    // 0x18042760d: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3117;

    // 0x18042761c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3130;

    // 0x18042762b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3145;

    // 0x180427689: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x18042770a: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x89db7b70a261a6db;

    // 0x18042770d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18042771e: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x89db7b70a261a6dc;

    // 0x180427733: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3411;

    // 0x18042773e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3024;

    // 0x18042774c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3461;

    // 0x180427753: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3480;

    // 0x180427764: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2947;

    // 0x180427779: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x1804277be: cmp rcx, 0x48
    *(bytes<0>*)<sym> = t217;

    // 0x1804277c2: adc edi, 0
    *(bytes<0>*)<sym> = t218;

    // 0x1804277cf: mov qword ptr [rax + r12], r15
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf1;
    *(uint64_t*)0x7fff001ff030 = v3331;

    // 0x18042784d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180427856: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x18042786c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3655;

    // 0x18042788c: mov qword ptr [r11 + rcx], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf1;
    *(uint64_t*)0x7fff001ff028 = v3528;

    // 0x180427897: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3755;

    // 0x1804278aa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804278b3: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x1804278fa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180427900: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4011;

    // 0x18042792a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4060;

    // 0x180427975: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4172;

    // 0x180427ab2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4524;

    // 0x180427b05: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4610;

    // 0x180427b13: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4632;

    // 0x180427b84: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4110;

    // 0x180427ca8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5109;

    // 0x180427cf2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa77ff9baf651cc8;

    // 0x180427d23: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5259;

    // 0x180427d73: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xf4;
    *(uint8_t*)0x7fff001fed1e = 0xbc;
    *(uint8_t*)0x7fff001fed1d = 0x27;
    *(uint8_t*)0x7fff001fed1c = 0xad;
    *(uint8_t*)0x7fff001fed1b = 0xc2;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x9c;
    *(uint64_t*)0x7fff001fed18 = v5350;

    // 0x180427db6: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x5e;
    *(uint8_t*)0x7fff001fed26 = 0x64;
    *(uint8_t*)0x7fff001fed25 = 0x80;
    *(uint8_t*)0x7fff001fed24 = 0xa4;
    *(uint8_t*)0x7fff001fed23 = 0x9b;
    *(uint8_t*)0x7fff001fed22 = 0x4d;
    *(uint8_t*)0x7fff001fed21 = 0x14;
    *(uint64_t*)0x7fff001fed20 = v5430;

    // 0x180427dcb: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x180427dd7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5471;

    // 0x180427dff: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v5292;

    // 0x180427e40: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x14;
    *(uint8_t*)0x7fff001fed2e = 0xd9;
    *(uint8_t*)0x7fff001fed2d = 0xa;
    *(uint8_t*)0x7fff001fed2c = 0x1e;
    *(uint8_t*)0x7fff001fed2b = 0xe4;
    *(uint8_t*)0x7fff001fed2a = 0x84;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v5603;

    // 0x180427e78: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5667;

    // 0x180427e86: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x91;
    *(uint8_t*)0x7fff001fece6 = 0x7b;
    *(uint8_t*)0x7fff001fece5 = 0x20;
    *(uint8_t*)0x7fff001fece4 = 0xee;
    *(uint8_t*)0x7fff001fece3 = 0x5a;
    *(uint8_t*)0x7fff001fece2 = 0x57;
    *(uint8_t*)0x7fff001fece1 = 0xbe;
    *(uint64_t*)0x7fff001fece0 = v5696;

    // 0x180427ed0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5784;

    // 0x180427ede: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x83;
    *(uint8_t*)0x7fff001fecee = 0x51;
    *(uint8_t*)0x7fff001feced = 0x3c;
    *(uint8_t*)0x7fff001fecec = 0xd3;
    *(uint8_t*)0x7fff001feceb = 0x81;
    *(uint8_t*)0x7fff001fecea = 0xd4;
    *(uint8_t*)0x7fff001fece9 = 0x98;
    *(uint64_t*)0x7fff001fece8 = v5813;

    // 0x180427f30: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x48;
    *(uint8_t*)0x7fff001fecfe = 0xb9;
    *(uint8_t*)0x7fff001fecfd = 0xe1;
    *(uint8_t*)0x7fff001fecfc = 0xd1;
    *(uint8_t*)0x7fff001fecfb = 0xe5;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0xdc;
    *(uint64_t*)0x7fff001fecf8 = v5914;

    // 0x180427f5b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5959;

    // 0x180427fde: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6118;

    // 0x180427ff5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc810dbc5e0ad78c3;

    // 0x180427ffb: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180428043: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48e3f70da753b763;

    // 0x18042804d: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6257;

    // 0x18042808d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd546fa7ab6e4ade;

    // 0x180428098: mov dword ptr [rbp - 0xac], ebx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1804280d8: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x37;
    *(uint8_t*)0x7fff001fed06 = 0x56;
    *(uint8_t*)0x7fff001fed05 = 0x49;
    *(uint8_t*)0x7fff001fed04 = 0x91;
    *(uint8_t*)0x7fff001fed03 = 0x1;
    *(uint8_t*)0x7fff001fed02 = 0x5d;
    *(uint8_t*)0x7fff001fed01 = 0x4a;
    *(uint64_t*)0x7fff001fed00 = v6420;

    // 0x180428115: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6367;

    // 0x180428120: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc0;
    *(uint8_t*)0x7fff001fed16 = 0x49;
    *(uint8_t*)0x7fff001fed15 = 0xe1;
    *(uint8_t*)0x7fff001fed14 = 0xdb;
    *(uint8_t*)0x7fff001fed13 = 0x46;
    *(uint8_t*)0x7fff001fed12 = 0x2f;
    *(uint8_t*)0x7fff001fed11 = 0xa6;
    *(uint64_t*)0x7fff001fed10 = v6531;

    // 0x18042819b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6669;

    // 0x1804281a9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t219;
    *(uint8_t*)0x7fff001fedf6 = t220;
    *(uint8_t*)0x7fff001fedf5 = t221;
    *(uint8_t*)0x7fff001fedf4 = t222;
    *(uint8_t*)0x7fff001fedf3 = t223;
    *(uint8_t*)0x7fff001fedf2 = t224;
    *(uint8_t*)0x7fff001fedf1 = t225;
    *(uint64_t*)0x7fff001fedf0 = v6693;

    // 0x180428228: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6838;

    // 0x18042827e: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6954;

    // 0x1804282bd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t226;
    *(uint8_t*)0x7fff001fed96 = t227;
    *(uint8_t*)0x7fff001fed95 = t228;
    *(uint8_t*)0x7fff001fed94 = t229;
    *(uint8_t*)0x7fff001fed93 = t230;
    *(uint8_t*)0x7fff001fed92 = t231;
    *(uint8_t*)0x7fff001fed91 = t232;
    *(uint64_t*)0x7fff001fed90 = v7049;

    // 0x1804282de: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7086;

    // 0x1804282f5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7134;

    // 0x180428303: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7156;

    // 0x1804283d9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v7416;

    // 0x180428452: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t233;
    *(uint8_t*)0x7fff001fee16 = t234;
    *(uint8_t*)0x7fff001fee15 = t235;
    *(uint8_t*)0x7fff001fee14 = t236;
    *(uint8_t*)0x7fff001fee13 = t237;
    *(uint8_t*)0x7fff001fee12 = t238;
    *(uint8_t*)0x7fff001fee11 = t239;
    *(uint64_t*)0x7fff001fee10 = v7564;

    // 0x18042845a: and r9d, r14d
    *(bytes<0>*)<sym> = t240;

    // 0x18042846e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7618;

    // 0x18042848b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t241;
    *(uint8_t*)0x7fff001fedde = t242;
    *(uint8_t*)0x7fff001feddd = t243;
    *(uint8_t*)0x7fff001feddc = t244;
    *(uint8_t*)0x7fff001feddb = t245;
    *(uint8_t*)0x7fff001fedda = t246;
    *(uint8_t*)0x7fff001fedd9 = t247;
    *(uint64_t*)0x7fff001fedd8 = v7646;

    // 0x1804284a2: and qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t248;
    *(uint8_t*)0x7fff001fee16 = t249;
    *(uint8_t*)0x7fff001fee15 = t250;
    *(uint8_t*)0x7fff001fee14 = t251;
    *(uint8_t*)0x7fff001fee13 = t252;
    *(uint8_t*)0x7fff001fee12 = t253;
    *(uint8_t*)0x7fff001fee11 = t254;
    *(uint64_t*)0x7fff001fee10 = t42;

    // 0x1804284a9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t255;
    *(uint8_t*)0x7fff001fedee = t256;
    *(uint8_t*)0x7fff001feded = t257;
    *(uint8_t*)0x7fff001fedec = t258;
    *(uint8_t*)0x7fff001fedeb = t259;
    *(uint8_t*)0x7fff001fedea = t260;
    *(uint8_t*)0x7fff001fede9 = t261;
    *(uint64_t*)0x7fff001fede8 = v7698;

    // 0x1804284cc: cmp rbx, rdi
    *(bytes<0>*)<sym> = v7474;

    // 0x1804284e1: cmp r11, rdi
    *(bytes<0>*)<sym> = v7675;

    // 0x1804284fa: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804284fd: adc r12d, 0
    *(bytes<0>*)<sym> = t262;

    // 0x180428505: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t263;

    // 0x180428508: and eax, r14d
    *(bytes<0>*)<sym> = t264;

    // 0x18042850f: cmp rcx, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t265;

    // 0x180428513: adc r12d, r15d
    *(bytes<0>*)<sym> = t266;

    // 0x180428526: cmp rcx, r8
    *(bytes<0>*)<sym> = t267;

    // 0x180428529: sbb r12d, eax
    *(bytes<0>*)<sym> = t268;

    // 0x1804285b7: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804285be: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xc869d;

    // 0x1804285ff: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042860e: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180428623: movdqu xmmword ptr [rbx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x18042862e: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x2c8c4d;

    // 0x18042863f: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0x49;
    *(uint8_t*)0x7fff001fee45 = 0xe1;
    *(uint8_t*)0x7fff001fee44 = 0xdb;
    *(uint8_t*)0x7fff001fee43 = 0x46;
    *(uint8_t*)0x7fff001fee42 = 0x2f;
    *(uint8_t*)0x7fff001fee41 = 0xa6;
    *(uint64_t*)0x7fff001fee40 = v8338;

    // 0x180428647: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
    *(uint64_t*)0x7fff001fee48 = v8351;

    // 0x180428650: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8364;

    // 0x18042865c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8377;

    // 0x180428668: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t276;
    *(uint8_t*)0x7fff001feec6 = t277;
    *(uint8_t*)0x7fff001feec5 = t278;
    *(uint8_t*)0x7fff001feec4 = t279;
    *(uint8_t*)0x7fff001feec3 = t280;
    *(uint8_t*)0x7fff001feec2 = t281;
    *(uint8_t*)0x7fff001feec1 = t282;
    *(uint64_t*)0x7fff001feec0 = v8390;

    // 0x180428677: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8403;

    // 0x180428683: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8416;

    // 0x18042868b: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
    *(uint64_t*)0x7fff001fef60 = v8013;

    // 0x18042872f: cmp r10, r11
    *(bytes<0>*)<sym> = 0xffff326796000000;

    // 0x180428735: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xffff3f7081000000;

    // 0x180428756: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xbd;
    *(uint8_t*)0x7fff001fefb6 = 0x1;
    *(uint8_t*)0x7fff001fefb5 = 0x15;
    *(uint8_t*)0x7fff001fefb4 = 0x8c;
    *(uint8_t*)0x7fff001fefb3 = 0xe3;
    *(uint8_t*)0x7fff001fefb2 = 0xb5;
    *(uint8_t*)0x7fff001fefb1 = 0x8d;
    *(uint64_t*)0x7fff001fefb0 = v8711;

    // 0x180428777: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
    *(uint64_t*)0x7fff001fefb8 = v8746;

    // 0x180428825: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8883;

    // 0x18042882d: mov qword ptr [r12 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8899;

    // 0x180428906: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9185;

    // 0x18042892f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x3d;
    *(uint8_t*)0x7fff001fefe6 = 0x32;
    *(uint8_t*)0x7fff001fefe5 = 0x45;
    *(uint8_t*)0x7fff001fefe4 = 0xd0;
    *(uint8_t*)0x7fff001fefe3 = 0x46;
    *(uint8_t*)0x7fff001fefe2 = 0x10;
    *(uint8_t*)0x7fff001fefe1 = 0xfd;
    *(uint64_t*)0x7fff001fefe0 = v9228;

    // 0x1803945ec: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x1803945f1;

    // 0x1803945f9: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x1803945fb;

    // 0xbd01158ce3b5d091: add byte ptr [rax], al
    *(uint8_t*)0xbd01158ce3b58d0f = 0x5e;
```
