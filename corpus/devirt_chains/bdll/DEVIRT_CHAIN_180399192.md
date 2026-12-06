# Devirtualized pseudocode — chain bdll_180399192

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180399192` |
| seed | `0x9b7492bb0419f765` |
| insns_emulated | `10000` |
| expected_insns | `888` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x46b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 19197 |
| stmts after lifting | 20043 |
| constant-only writes before fold | 19304 |
| constant-only writes after fold  | 19304 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 18735 |
| CSE duplicate RHS avoided | 42 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001ff068
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x46b6
```

## CSE common sub-expressions

```
    t1 = (v3348 - v3333)
    t2 = (v3391 & v3389)
    t3 = (0x30 + v3346)
    t4 = (v3400 & v3389)
    t5 = (v3409 >> 0x29)
    t6 = zext<?>(v3439)
    t7 = (v3440 << 0x29)
    t8 = (v3448 | v3402)
    t9 = (v3575 - v3379)
   t10 = (0x18 + v3924)
   t11 = (v3926 & v3928)
   t12 = zext<?>(v3947)
   t13 = (v3948 << 0x29)
   t14 = (v3956 | v3930)
   t15 = (v4079 - v3963)
   t16 = (v3963 - v4386)
   t17 = (v4388 - v3866)
   t18 = (v4412 + v4404)
   t19 = (v4414 + v4382)
   t20 = (v3866 + v4386)
   t21 = (v4541 ^ v4537)
   t22 = (v4543 * v4537)
   t23 = (v4554 >> 0x3c)
   t24 = (v4563 >> 0x20)
   t25 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t26 = (v4572 ^ v4550)
   t27 = (v4588 ^ v4586)
   t28 = (v4590 * v4586)
   t29 = (v4601 >> 0x3c)
   t30 = (v4610 >> 0x20)
   t31 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t32 = (v4579 * v4537)
   t33 = (v4619 ^ v4597)
   t34 = (v4630 * v4586)
   t35 = (v4637 ^ v4626)
   t36 = (v4650 ^ v4648)
   t37 = (v4652 * v4648)
   t38 = (v4663 >> 0x3c)
   t39 = (v4672 >> 0x20)
   t40 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t41 = (v4688 + v4641)
   t42 = (v4681 ^ v4659)
   t43 = (v4698 * v4648)
   t44 = (v4705 ^ v4626)
   t45 = (v4716 ^ v4709)
   t46 = (v4727 ^ v4725)
   t47 = (v4729 * v4725)
   t48 = (v4740 >> 0x3c)
   t49 = (v4749 >> 0x20)
   t50 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t51 = (v4758 ^ v4736)
   t52 = (v4765 * v4725)
   t53 = (v4772 ^ v4626)
   t54 = (v4783 ^ v4776)
   t55 = (v4785 | v4718)
   t56 = concat(0x0, ((v4804 == 1) ? 0x1 : 0x0))
   t57 = (v4810 ^ v4808)
   t58 = (v4812 * v4808)
   t59 = (v4823 >> 0x3c)
   t60 = (v4832 >> 0x20)
   t61 = (v4834 >> (zext<64>(extract<7:0>(v4825)) & 0x3f))
   t62 = (v4841 ^ v4819)
   t63 = (v4848 * v4808)
   t64 = (v4855 ^ v4626)
   t65 = concat(0x0, ((v4874 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4880)
   t67 = (v4690 * v4881)
   t68 = (v4903 - v4899)
   t69 = (v5005 - v4917)
   t70 = (v5032 - v5019)
   t71 = (v5084 + v5034)
   t72 = (v5441 - v5459)
   t73 = (v5477 + v5469)
   t74 = (v5608 - v5459)
   t75 = (v5638 + v5630)
   t76 = (v4917 + v2792)
   t77 = (v5680 + v5672)
   t78 = (v5715 - v5717)
   t79 = (v5925 - v5917)
   t80 = (v5935 + v5927)
   t81 = (v5977 * v5937)
   t82 = (v5990 + v5984)
   t83 = (v6006 - v6008)
   t84 = (v6025 + v6008)
   t85 = (v6157 + v5833)
   t86 = (v6176 & v6167)
   t87 = zext<?>(v6200)
   t88 = (v6201 << 0x29)
   t89 = (v6220 | v6178)
   t90 = (v6234 * v6227)
   t91 = (v6236 - v6029)
   t92 = (v6605 - v6607)
   t93 = (v6642 - v6644)
   t94 = (v6733 & 0xffffffffffffff00)
   t95 = (v6742 | v6735)
   t96 = (v6751 * v6744)
   t97 = (v6779 | v6735)
   t98 = (v6753 - v6731)
   t99 = (v6814 * v6781)
  t100 = (v6781 - v6812)
  t101 = (v6816 - v6812)
  t102 = (v6992 * v6994)
  t103 = (v7000 * v6994)
  t104 = (v7006 + v7002)
  t105 = (v7028 + v7020)
  t106 = (v7050 + v7042)
  t107 = (v7072 + v7064)
  t108 = (v7094 + v7086)
  t109 = (v6996 + v2831)
  t110 = (v7156 + v7148)
  t111 = (v7158 + v5694)
  t112 = extract<63:56>(v2059)
  t113 = extract<55:48>(v2059)
  t114 = extract<47:40>(v2059)
  t115 = extract<39:32>(v2059)
  t116 = extract<31:24>(v2059)
  t117 = extract<23:16>(v2059)
  t118 = extract<15:8>(v2059)
  t119 = extract<63:56>(v2050)
  t120 = extract<55:48>(v2050)
  t121 = extract<47:40>(v2050)
  t122 = extract<39:32>(v2050)
  t123 = extract<31:24>(v2050)
  t124 = extract<23:16>(v2050)
  t125 = extract<15:8>(v2050)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2048)
  t134 = extract<55:48>(v2048)
  t135 = extract<47:40>(v2048)
  t136 = extract<39:32>(v2048)
  t137 = extract<31:24>(v2048)
  t138 = extract<23:16>(v2048)
  t139 = extract<15:8>(v2048)
  t140 = extract<63:56>(v2049)
  t141 = extract<55:48>(v2049)
  t142 = extract<47:40>(v2049)
  t143 = extract<39:32>(v2049)
  t144 = extract<31:24>(v2049)
  t145 = extract<23:16>(v2049)
  t146 = extract<15:8>(v2049)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2051)
  t162 = extract<55:48>(v2051)
  t163 = extract<47:40>(v2051)
  t164 = extract<39:32>(v2051)
  t165 = extract<31:24>(v2051)
  t166 = extract<23:16>(v2051)
  t167 = extract<15:8>(v2051)
  t168 = extract<63:56>(v2247)
  t169 = extract<55:48>(v2247)
  t170 = extract<47:40>(v2247)
  t171 = extract<39:32>(v2247)
  t172 = extract<31:24>(v2247)
  t173 = extract<23:16>(v2247)
  t174 = extract<15:8>(v2247)
  t175 = extract<63:56>(v2058)
  t176 = extract<55:48>(v2058)
  t177 = extract<47:40>(v2058)
  t178 = extract<39:32>(v2058)
  t179 = extract<31:24>(v2058)
  t180 = extract<23:16>(v2058)
  t181 = extract<15:8>(v2058)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2057)
  t190 = extract<55:48>(v2057)
  t191 = extract<47:40>(v2057)
  t192 = extract<39:32>(v2057)
  t193 = extract<31:24>(v2057)
  t194 = extract<23:16>(v2057)
  t195 = extract<15:8>(v2057)
  t196 = extract<63:56>(v2805)
  t197 = extract<55:48>(v2805)
  t198 = extract<47:40>(v2805)
  t199 = extract<39:32>(v2805)
  t200 = extract<31:24>(v2805)
  t201 = extract<23:16>(v2805)
  t202 = extract<15:8>(v2805)
  t203 = extract<63:56>(v2818)
  t204 = extract<55:48>(v2818)
  t205 = extract<47:40>(v2818)
  t206 = extract<39:32>(v2818)
  t207 = extract<31:24>(v2818)
  t208 = extract<23:16>(v2818)
  t209 = extract<15:8>(v2818)
  t210 = extract<63:56>(v2949)
  t211 = extract<55:48>(v2949)
  t212 = extract<47:40>(v2949)
  t213 = extract<39:32>(v2949)
  t214 = extract<31:24>(v2949)
  t215 = extract<23:16>(v2949)
  t216 = extract<15:8>(v2949)
  t217 = extract<63:56>(v2966)
  t218 = extract<55:48>(v2966)
  t219 = extract<47:40>(v2966)
  t220 = extract<39:32>(v2966)
  t221 = extract<31:24>(v2966)
  t222 = extract<23:16>(v2966)
  t223 = extract<15:8>(v2966)
  t224 = extract<63:56>(v2979)
  t225 = extract<55:48>(v2979)
  t226 = extract<47:40>(v2979)
  t227 = extract<39:32>(v2979)
  t228 = extract<31:24>(v2979)
  t229 = extract<23:16>(v2979)
  t230 = extract<15:8>(v2979)
  t231 = extract<63:56>(v2992)
  t232 = extract<55:48>(v2992)
  t233 = extract<47:40>(v2992)
  t234 = extract<39:32>(v2992)
  t235 = extract<31:24>(v2992)
  t236 = extract<23:16>(v2992)
  t237 = extract<15:8>(v2992)
  t238 = extract<63:56>(v3005)
  t239 = extract<55:48>(v3005)
  t240 = extract<47:40>(v3005)
  t241 = extract<39:32>(v3005)
  t242 = extract<31:24>(v3005)
  t243 = extract<23:16>(v3005)
  t244 = extract<15:8>(v3005)
  t245 = extract<63:56>(v3031)
  t246 = extract<55:48>(v3031)
  t247 = extract<47:40>(v3031)
  t248 = extract<39:32>(v3031)
  t249 = extract<31:24>(v3031)
  t250 = extract<23:16>(v3031)
  t251 = extract<15:8>(v3031)
  t252 = extract<63:56>(v3411)
  t253 = extract<55:48>(v3411)
  t254 = extract<47:40>(v3411)
  t255 = extract<39:32>(v3411)
  t256 = extract<31:24>(v3411)
  t257 = extract<23:16>(v3411)
  t258 = extract<15:8>(v3411)
  t259 = (v3402 - v3393)
  t260 = (extract<31:0>(v3411) + zext<?>(v3431))
  t261 = extract<63:56>(v3495)
  t262 = extract<55:48>(v3495)
  t263 = extract<47:40>(v3495)
  t264 = extract<39:32>(v3495)
  t265 = extract<31:24>(v3495)
  t266 = extract<23:16>(v3495)
  t267 = extract<15:8>(v3495)
  t268 = (v3930 - 0x18)
  t269 = (extract<31:0>(v3945) + zext<?>(v3939))
  t270 = (v4859 - v4866)
  t271 = (extract<31:0>(v4878) & extract<31:0>(v4806))
  t272 = extract<63:56>(v4881)
  t273 = extract<55:48>(v4881)
  t274 = extract<47:40>(v4881)
  t275 = extract<39:32>(v4881)
  t276 = extract<31:24>(v4880)
  t277 = extract<23:16>(v4880)
  t278 = extract<15:8>(v4880)
  t279 = extract<63:56>(v5019)
  t280 = extract<55:48>(v5019)
  t281 = extract<47:40>(v5019)
  t282 = extract<39:32>(v5019)
  t283 = extract<31:24>(v5019)
  t284 = extract<23:16>(v5019)
  t285 = extract<15:8>(v5019)
  t286 = extract<63:56>(v5694)
  t287 = extract<55:48>(v5694)
  t288 = extract<47:40>(v5694)
  t289 = extract<39:32>(v5694)
  t290 = extract<31:24>(v5694)
  t291 = extract<23:16>(v5694)
  t292 = extract<15:8>(v5694)
  t293 = extract<63:56>(v5702)
  t294 = extract<55:48>(v5702)
  t295 = extract<47:40>(v5702)
  t296 = extract<39:32>(v5702)
  t297 = extract<31:24>(v5702)
  t298 = extract<23:16>(v5702)
  t299 = extract<15:8>(v5702)
  t300 = extract<63:56>(v5801)
  t301 = extract<55:48>(v5801)
  t302 = extract<47:40>(v5801)
  t303 = extract<39:32>(v5801)
  t304 = extract<31:24>(v5801)
  t305 = extract<23:16>(v5801)
  t306 = extract<15:8>(v5801)
  t307 = (v6178 - v6169)
  t308 = ((0x2d62eb + extract<31:0>(v3411)) + zext<?>(v6194))
  t309 = extract<63:56>(v5998)
  t310 = extract<55:48>(v5998)
  t311 = extract<47:40>(v5998)
  t312 = extract<39:32>(v5998)
  t313 = extract<31:24>(v5998)
  t314 = extract<23:16>(v5998)
  t315 = extract<15:8>(v5998)
  t316 = extract<63:56>(v6254)
  t317 = extract<55:48>(v6254)
  t318 = extract<47:40>(v6254)
  t319 = extract<39:32>(v6254)
  t320 = extract<31:24>(v6254)
  t321 = extract<23:16>(v6254)
  t322 = extract<15:8>(v6254)
  t323 = extract<63:56>(v6623)
  t324 = extract<55:48>(v6623)
  t325 = extract<47:40>(v6623)
  t326 = extract<39:32>(v6623)
  t327 = extract<31:24>(v6623)
  t328 = extract<23:16>(v6623)
  t329 = extract<15:8>(v6623)
  t330 = extract<63:56>(v6658)
  t331 = extract<55:48>(v6658)
  t332 = extract<47:40>(v6658)
  t333 = extract<39:32>(v6658)
  t334 = extract<31:24>(v6658)
  t335 = extract<23:16>(v6658)
  t336 = extract<15:8>(v6658)
  t337 = extract<63:56>(v6900)
  t338 = extract<55:48>(v6900)
  t339 = extract<47:40>(v6900)
  t340 = extract<39:32>(v6900)
  t341 = extract<31:24>(v6900)
  t342 = extract<23:16>(v6900)
  t343 = extract<15:8>(v6900)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180009ed7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181560109: mov rbp, rsp
    rbp = v2770;

    // 0x181560113: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18156011e: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18156012a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181560133: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18156013f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181560147: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18156018d: mov rcx, rsi
    rcx = v2844;

    // 0x181560190: mov r11, rsi
    r11 = v2844;

    // 0x1815601ad: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1815601ba: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1815601c9: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x1815601d8: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1815601e7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1815601f6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x181560205: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1815602e3: mov rdx, rcx
    rdx = v3242;

    // 0x181560315: mov rax, rdi
    rax = v2906;

    // 0x18156031c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2949;

    // 0x181560320: mov rcx, rdi
    rcx = v3346;

    // 0x181560323: sub rcx, rax
    rcx = t1;

    // 0x18156032a: mov r10, r14
    r10 = v2895;

    // 0x181560335: mov r8, rdx
    r8 = v3375;

    // 0x181560338: mov rbx, rdx
    rbx = v3375;

    // 0x181560348: mov rsi, rdi
    rsi = v3346;

    // 0x18156034b: and rsi, r9
    rsi = t2;

    // 0x18156034e: lea rdx, [rdi + 0x30]
    rdx = t3;

    // 0x181560352: and rdx, r9
    rdx = t4;

    // 0x181560355: mov r9, rdi
    r9 = v3346;

    // 0x181560358: shr r9, 0x29
    r9 = t5;

    // 0x18156036a: adc r9d, 0
    r9 = t6;

    // 0x18156036e: shl r9, 0x29
    r9 = t7;

    // 0x18156037c: mov rdi, rax
    rdi = v3437;

    // 0x181560386: mov rcx, rdi
    rcx = v3466;

    // 0x18156038d: mov r11, rdi
    r11 = v3466;

    // 0x181560397: or r9, rdx
    r9 = t8;

    // 0x1815603b2: mov rsi, rax
    rsi = v3437;

    // 0x1815603bc: mov rcx, rsi
    rcx = v3535;

    // 0x1815603c3: mov r15, rsi
    r15 = v3535;

    // 0x1815603d4: mov rdx, r9
    rdx = v3495;

    // 0x1815603d7: sub rdx, rbx
    rdx = t9;

    // 0x1815603fa: mov rbx, rax
    rbx = v3437;

    // 0x181560408: mov rcx, rbx
    rcx = v3632;

    // 0x18156040f: mov r14, rbx
    r14 = v3632;

    // 0x181560423: mov rdi, r15
    rdi = v3571;

    // 0x181560453: mov rcx, rax
    rcx = v3732;

    // 0x18156045a: mov r15, rax
    r15 = v3732;

    // 0x181560497: add rdx, r8
    rdx = v3381;

    // 0x1815604a5: mov rsi, qword ptr [rdx + rax]
    rsi = v3242;

    // 0x1815604d7: mov rax, qword ptr [rbp - 0xc0]
    rax = v3018;

    // 0x1815604e9: mov rax, qword ptr [rbp - 0x30]
    rax = v2949;

    // 0x1815604ed: lea rcx, [rax + 0x18]
    rcx = t10;

    // 0x1815604fb: and rcx, rax
    rcx = t11;

    // 0x181560502: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3411;

    // 0x181560509: adc r13d, 0
    r13 = t12;

    // 0x18156050d: shl r13, 0x29
    r13 = t13;

    // 0x181560511: or r13, rcx
    r13 = t14;

    // 0x18156051e: mov r8, rsi
    r8 = v3851;

    // 0x181560528: mov rcx, r8
    rcx = v3981;

    // 0x18156052f: mov r10, r8
    r10 = v3981;

    // 0x18156054d: mov r8, rsi
    r8 = v3851;

    // 0x181560557: mov rcx, r8
    rcx = v4039;

    // 0x18156055e: mov r9, r8
    r9 = v4039;

    // 0x181560573: sub r11, r13
    r11 = t15;

    // 0x181560576: mov r8, r10
    r8 = v4024;

    // 0x18156059f: mov rax, rsi
    rax = v3851;

    // 0x1815605b0: mov rcx, rax
    rcx = v4156;

    // 0x1815605be: mov r12, rax
    r12 = v4156;

    // 0x181560600: mov rcx, rsi
    rcx = v4263;

    // 0x181560607: mov r12, rsi
    r12 = v4263;

    // 0x18156064d: or rax, rsi
    rax = v4362;

    // 0x181560650: imul rax, r11
    rax = v4081;

    // 0x181560654: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3005;

    // 0x18156065b: sub r13, r9
    r13 = t16;

    // 0x18156065e: sub r13, rdi
    r13 = t17;

    // 0x181560661: sub r13, r15
    r13 = v4396;

    // 0x18156066e: add rsi, r13
    rsi = t18;

    // 0x181560671: add rsi, rax
    rsi = t19;

    // 0x181560674: add rdi, r9
    rdi = t20;

    // 0x181560677: add rdi, r15
    rdi = v4430;

    // 0x18156067a: mov r14, qword ptr [rbp - 0x48]
    r14 = v2895;

    // 0x181560682: add rdi, rsi
    rdi = v4438;

    // 0x1815606b0: or rdx, qword ptr [rbp - 0x68]
    rdx = v2865;

    // 0x1815606b4: imul rdx, rax
    rdx = v4484;

    // 0x1815606c6: mov r9, qword ptr [rbp - 0x88]
    r9 = v2805;

    // 0x1815606cd: mov rsi, r9
    rsi = v4539;

    // 0x1815606d0: xor rsi, rdx
    rsi = t21;

    // 0x1815606d3: imul rsi, rdx
    rsi = t22;

    // 0x1815606d7: mov rcx, rsi
    rcx = v4550;

    // 0x1815606da: shr rcx, 0x3c
    rcx = t23;

    // 0x1815606de: mov rax, rsi
    rax = v4550;

    // 0x1815606e1: shr rax, 0x20
    rax = t24;

    // 0x1815606e5: shr rax, cl
    rax = t25;

    // 0x1815606e8: xor rax, rsi
    rax = t26;

    // 0x1815606f5: mov r8, r9
    r8 = v4539;

    // 0x1815606f8: xor r8, rdi
    r8 = t27;

    // 0x1815606fb: imul r8, rdi
    r8 = t28;

    // 0x1815606ff: mov rcx, r8
    rcx = v4597;

    // 0x181560702: shr rcx, 0x3c
    rcx = t29;

    // 0x181560706: mov rsi, r8
    rsi = v4597;

    // 0x181560709: shr rsi, 0x20
    rsi = t30;

    // 0x18156070d: shr rsi, cl
    rsi = t31;

    // 0x181560710: imul rax, rdx
    rax = t32;

    // 0x181560714: xor rsi, r8
    rsi = t33;

    // 0x181560717: imul rsi, rdi
    rsi = t34;

    // 0x18156071b: xor rsi, rax
    rsi = t35;

    // 0x181560728: mov r8, r9
    r8 = v4539;

    // 0x18156072b: xor r8, rdi
    r8 = t36;

    // 0x18156072e: imul r8, rdi
    r8 = t37;

    // 0x181560732: mov rcx, r8
    rcx = v4659;

    // 0x181560735: shr rcx, 0x3c
    rcx = t38;

    // 0x181560739: mov rbx, r8
    rbx = v4659;

    // 0x18156073c: shr rbx, 0x20
    rbx = t39;

    // 0x181560740: shr rbx, cl
    rbx = t40;

    // 0x18156074d: add rdx, rsi
    rdx = t41;

    // 0x181560750: xor rbx, r8
    rbx = t42;

    // 0x181560753: imul rbx, rdi
    rbx = t43;

    // 0x181560757: xor rbx, rax
    rbx = t44;

    // 0x181560764: xor rdi, rbx
    rdi = t45;

    // 0x181560771: mov r8, r9
    r8 = v4539;

    // 0x181560774: xor r8, rsi
    r8 = t46;

    // 0x181560777: imul r8, rsi
    r8 = t47;

    // 0x18156077b: mov rcx, r8
    rcx = v4736;

    // 0x18156077e: shr rcx, 0x3c
    rcx = t48;

    // 0x181560782: mov rbx, r8
    rbx = v4736;

    // 0x181560785: shr rbx, 0x20
    rbx = t49;

    // 0x181560789: shr rbx, cl
    rbx = t50;

    // 0x18156078c: xor rbx, r8
    rbx = t51;

    // 0x18156078f: imul rbx, rsi
    rbx = t52;

    // 0x181560793: xor rbx, rax
    rbx = t53;

    // 0x1815607a0: xor rcx, rbx
    rcx = t54;

    // 0x1815607a5: or rcx, rdi
    rcx = t55;

    // 0x1815607a8: sete sil
    rsi = t56;

    // 0x1815607b6: mov r8, r9
    r8 = v4539;

    // 0x1815607b9: xor r8, rdi
    r8 = t57;

    // 0x1815607bc: imul r8, rdi
    r8 = t58;

    // 0x1815607c0: mov rcx, r8
    rcx = v4819;

    // 0x1815607c3: shr rcx, 0x3c
    rcx = t59;

    // 0x1815607c7: mov rbx, r8
    rbx = v4819;

    // 0x1815607ca: shr rbx, 0x20
    rbx = t60;

    // 0x1815607ce: shr rbx, cl
    rbx = t61;

    // 0x1815607d1: xor rbx, r8
    rbx = t62;

    // 0x1815607d4: imul rbx, rdi
    rbx = t63;

    // 0x1815607d8: xor rbx, rax
    rbx = t64;

    // 0x1815607ed: sete al
    rax = t65;

    // 0x1815607f0: and eax, esi
    rax = t66;

    // 0x1815607f6: imul rdx, rax
    rdx = t67;

    // 0x181560804: sub r15, rdx
    r15 = t68;

    // 0x18156080c: add r15, rdx
    r15 = v4899;

    // 0x181560819: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3437;

    // 0x18156081d: mov rsi, rdx
    rsi = v4927;

    // 0x181560827: mov rcx, rsi
    rcx = v4938;

    // 0x18156082e: mov r8, rsi
    r8 = v4938;

    // 0x181560843: mov rax, qword ptr [rbp - 0x58]
    rax = v2846;

    // 0x181560858: sub r11, r15
    r11 = t69;

    // 0x18156085f: lea rax, [r15 + r11]
    rax = v4917;

    // 0x18156086a: mov rdi, r8
    rdi = v4978;

    // 0x18156086d: sub rdi, rax
    rdi = t70;

    // 0x18156087a: mov rax, rdx
    rax = v4927;

    // 0x18156087d: mov rbx, rdx
    rbx = v4927;

    // 0x181560887: mov rcx, rbx
    rcx = v5055;

    // 0x18156088e: mov rdx, rbx
    rdx = v5055;

    // 0x1815608a2: add r9, rdi
    r9 = t71;

    // 0x1815608b6: mov r10, rax
    r10 = v5044;

    // 0x1815608c0: mov rcx, r10
    rcx = v5116;

    // 0x1815608c7: mov rbx, r10
    rbx = v5116;

    // 0x1815608f2: mov rbx, rax
    rbx = v5044;

    // 0x1815608fc: mov rcx, rbx
    rcx = v5183;

    // 0x181560903: mov r12, rbx
    r12 = v5183;

    // 0x181560924: mov rsi, r14
    rsi = v4446;

    // 0x18156093f: mov rdi, r10
    rdi = v5274;

    // 0x18156094f: mov r12, rax
    r12 = v5044;

    // 0x181560959: mov rcx, r12
    rcx = v5296;

    // 0x181560960: mov r10, r12
    r10 = v5296;

    // 0x181560971: mov rcx, rsi
    rcx = v5239;

    // 0x18156098c: mov r12, rsi
    r12 = v5368;

    // 0x1815609a3: mov rcx, rax
    rcx = v5383;

    // 0x1815609aa: mov r10, rax
    r10 = v5383;

    // 0x1815609c9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5019;

    // 0x1815609d0: sub r10, rdx
    r10 = t72;

    // 0x1815609d3: sub r10, r9
    r10 = v5461;

    // 0x1815609e0: add rax, r10
    rax = t73;

    // 0x1815609e9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4241;

    // 0x181560a01: mov r10, qword ptr [rbp - 0x98]
    r10 = v3851;

    // 0x181560a0f: mov rcx, r10
    rcx = v5523;

    // 0x181560a16: mov rbx, r10
    rbx = v5523;

    // 0x181560a2f: mov r10, qword ptr [rbp - 0x58]
    r10 = v2846;

    // 0x181560a45: mov rcx, rbx
    rcx = v5600;

    // 0x181560a48: sub rcx, rdx
    rcx = t74;

    // 0x181560a4f: sub rcx, r9
    rcx = v5610;

    // 0x181560a52: sub rcx, rax
    rcx = v5622;

    // 0x181560a5f: add rdx, rcx
    rdx = t75;

    // 0x181560a62: add r15, qword ptr [rbp - 0xc8]
    r15 = t76;

    // 0x181560a69: add r15, r11
    r15 = v5648;

    // 0x181560a6c: add r15, r9
    r15 = v5656;

    // 0x181560a6f: add r15, rax
    r15 = v5664;

    // 0x181560a7c: add rax, r15
    rax = t77;

    // 0x181560a83: add rax, rdx
    rax = v5682;

    // 0x181560a86: mov r8, rax
    r8 = v5694;

    // 0x181560a8d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2818;

    // 0x181560a91: mov r11, qword ptr [rbp - 0x88]
    r11 = v2805;

    // 0x181560a98: sub rsi, r11
    rsi = t78;

    // 0x181560aa2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4522;

    // 0x181560ab1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2865;

    // 0x181560abc: mov r9, qword ptr [rbp - 0x18]
    r9 = v5252;

    // 0x181560aca: mov rdi, r14
    rdi = v5552;

    // 0x181560acd: mov rax, rsi
    rax = v5719;

    // 0x181560ad4: add rax, r11
    rax = v5717;

    // 0x181560ad7: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x181560ae6: mov r14, qword ptr [rbp - 0x30]
    r14 = v2949;

    // 0x181560aea: mov rcx, r14
    rcx = v5833;

    // 0x181560aed: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4462;

    // 0x181560af4: sub rcx, rsi
    rcx = v5835;

    // 0x181560af7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4362;

    // 0x181560afe: or r15, rdx
    r15 = v5847;

    // 0x181560b01: mov rax, qword ptr [rbp - 8]
    rax = v4987;

    // 0x181560b0b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5412;

    // 0x181560b0f: or r12, r11
    r12 = v5867;

    // 0x181560b12: or r12, rdi
    r12 = v5793;

    // 0x181560b15: mov r8, rdi
    r8 = v5793;

    // 0x181560b1c: add rcx, rsi
    rcx = v5837;

    // 0x181560b37: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2966;

    // 0x181560b3e: sub rdx, rcx
    rdx = t79;

    // 0x181560b4b: add rdi, rdx
    rdi = t80;

    // 0x181560b4e: mov rsi, r11
    rsi = v5867;

    // 0x181560b51: or rsi, r9
    rsi = v5766;

    // 0x181560b54: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4881;

    // 0x181560b58: or rdx, qword ptr [rbp - 0x60]
    rdx = v5954;

    // 0x181560b5c: or rdx, rax
    rdx = v5956;

    // 0x181560b5f: or rdx, rsi
    rdx = v5963;

    // 0x181560b62: or rdx, r8
    rdx = v5970;

    // 0x181560b65: imul rdx, rdi
    rdx = t81;

    // 0x181560b76: add rdi, rdx
    rdi = t82;

    // 0x181560b79: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2979;

    // 0x181560b80: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3495;

    // 0x181560b87: sub rcx, rdx
    rcx = t83;

    // 0x181560b8a: or r15, r11
    r15 = v5849;

    // 0x181560b8d: imul r15, rcx
    r15 = v6010;

    // 0x181560b91: add r15, rdx
    r15 = t84;

    // 0x181560b9e: mov rax, qword ptr [rbp - 0x98]
    rax = v3851;

    // 0x181560ba5: mov r9, rax
    r9 = v6039;

    // 0x181560baf: mov rcx, r9
    rcx = v6050;

    // 0x181560bb6: mov rdx, r9
    rdx = v6050;

    // 0x181560bd4: mov rcx, rax
    rcx = v6095;

    // 0x181560bdb: mov r10, rax
    r10 = v6095;

    // 0x181560c0d: mov rcx, rdx
    rcx = v6157;

    // 0x181560c1d: lea r9, [rdx + r14]
    r9 = t85;

    // 0x181560c21: and r9, rax
    r9 = t86;

    // 0x181560c2b: adc edx, dword ptr [rbp - 0xb0]
    rdx = t87;

    // 0x181560c38: shl rdx, 0x29
    rdx = t88;

    // 0x181560c3c: or rdx, r9
    rdx = t89;

    // 0x181560c49: imul rcx, rdx
    rcx = t90;

    // 0x181560c4d: sub rcx, r15
    rcx = t91;

    // 0x181560c50: mov r14, r8
    r14 = v5883;

    // 0x181560c57: add rcx, r15
    rcx = v6029;

    // 0x181560c61: mov r15, qword ptr [rbp - 0x58]
    r15 = v2846;

    // 0x181560c72: or r9, qword ptr [rbp - 0x68]
    r9 = v2865;

    // 0x181560c76: or r9, rsi
    r9 = v6288;

    // 0x181560c87: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2844;

    // 0x181560ca9: mov rax, qword ptr [rbp - 0x80]
    rax = v3437;

    // 0x181560cad: mov rsi, rax
    rsi = v6324;

    // 0x181560cb7: mov rcx, rsi
    rcx = v6335;

    // 0x181560cbe: mov rdx, rsi
    rdx = v6335;

    // 0x181560cc8: imul r9, rdi
    r9 = v6314;

    // 0x181560cdd: mov rcx, rax
    rcx = v6377;

    // 0x181560ce4: mov rdi, rax
    rdi = v6377;

    // 0x181560cfc: mov rax, rdx
    rax = v6413;

    // 0x181560d1c: mov rsi, rax
    rsi = v6448;

    // 0x181560d8f: add rax, rsi
    rax = v6572;

    // 0x181560d92: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2673;

    // 0x181560da0: mov rax, qword ptr [rbp - 0xb8]
    rax = v2966;

    // 0x181560da7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2992;

    // 0x181560dae: sub rax, rcx
    rax = t92;

    // 0x181560db1: mov r8, qword ptr [rbp - 0x40]
    r8 = v5775;

    // 0x181560db9: add rax, rcx
    rax = v6607;

    // 0x181560dc3: mov rax, qword ptr [rbp - 0x30]
    rax = v2949;

    // 0x181560dc7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3005;

    // 0x181560dce: sub rax, rcx
    rax = t93;

    // 0x181560dd5: add rax, rcx
    rax = v6644;

    // 0x181560ddf: mov rax, qword ptr [rbp - 0xc0]
    rax = v3018;

    // 0x181560de6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5738;

    // 0x181560dea: sub rax, rcx
    rax = v6677;

    // 0x181560df1: add rax, rcx
    rax = v6679;

    // 0x181560dfb: mov r12, rsi
    r12 = v6592;

    // 0x181560dfe: mov rax, r15
    rax = v6273;

    // 0x181560e05: mov r8, qword ptr [rbp - 0x108]
    r8 = v3031;

    // 0x181560e0c: mov rcx, r8
    rcx = v6731;

    // 0x181560e0f: and rcx, 0xffffffffffffff00
    rcx = t94;

    // 0x181560e19: or rsi, rcx
    rsi = t95;

    // 0x181560e26: imul rax, rsi
    rax = t96;

    // 0x181560e38: or rdx, rcx
    rdx = t97;

    // 0x181560e3b: mov rcx, r8
    rcx = v6731;

    // 0x181560e3e: sub rax, r8
    rax = t98;

    // 0x181560e41: mov r11, qword ptr [rbp - 8]
    r11 = v4987;

    // 0x181560e49: add rcx, rax
    rcx = v6788;

    // 0x181560e4c: mov rsi, rcx
    rsi = v6804;

    // 0x181560e59: imul rcx, rdx
    rcx = t99;

    // 0x181560e5d: sub rdx, rsi
    rdx = t100;

    // 0x181560e60: mov r8, qword ptr [rbp - 0x18]
    r8 = v5252;

    // 0x181560e68: sub rcx, rsi
    rcx = t101;

    // 0x181560e6b: add rsi, rdx
    rsi = v6812;

    // 0x181560e6e: add rax, rdx
    rax = v6830;

    // 0x181560e71: sub rcx, rdx
    rcx = v6834;

    // 0x181560e77: mov r9, qword ptr [rbp - 0x10]
    r9 = v5412;

    // 0x181560e7f: add rsi, rax
    rsi = v6842;

    // 0x181560e82: sub rcx, rax
    rcx = v6858;

    // 0x181560e89: add rcx, rsi
    rcx = v6880;

    // 0x181560ea6: sub rbx, rax
    rbx = v5600;

    // 0x181560eb6: add rax, qword ptr [rbp - 0xc8]
    rax = v2792;

    // 0x181560ece: add rdx, rcx
    rdx = v6961;

    // 0x181560ee3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4881;

    // 0x181560ee7: imul rax, rcx
    rax = t102;

    // 0x181560ef5: imul rsi, rcx
    rsi = t103;

    // 0x181560f03: add rcx, rsi
    rcx = t104;

    // 0x181560f0b: sub rsi, rcx
    rsi = v7002;

    // 0x181560f18: add rdi, rsi
    rdi = t105;

    // 0x181560f1f: sub rsi, rdi
    rsi = v7020;

    // 0x181560f2c: add rdx, rsi
    rdx = t106;

    // 0x181560f33: sub rsi, rdx
    rsi = v7042;

    // 0x181560f40: add r8, rsi
    r8 = t107;

    // 0x181560f47: sub rsi, r8
    rsi = v7064;

    // 0x181560f54: add r9, rsi
    r9 = t108;

    // 0x181560f5b: add rax, qword ptr [rbp - 0x110]
    rax = t109;

    // 0x181560f62: add rax, rcx
    rax = v7108;

    // 0x181560f65: add rax, rdi
    rax = v7116;

    // 0x181560f68: add rax, rdx
    rax = v7124;

    // 0x181560f6b: add rax, r8
    rax = v7132;

    // 0x181560f6e: add rax, r9
    rax = v7140;

    // 0x181560f7b: add rcx, rax
    rcx = t110;

    // 0x181560f7e: add rcx, qword ptr [rbp - 0x20]
    rcx = t111;

    // 0x181560f89: pop rbp
    rbp = v2057;

    // 0x1803b5c37: mov rsp, r12
    rsp = v6712;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5801;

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
    rcx = v5889;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5998;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6254;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6623;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6658;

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
    rax = v6693;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6900;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b5c47: call qword ptr [rax + 0x50]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t112;
    *(uint8_t*)0x7fff001fee4e = t113;
    *(uint8_t*)0x7fff001fee4d = t114;
    *(uint8_t*)0x7fff001fee4c = t115;
    *(uint8_t*)0x7fff001fee4b = t116;
    *(uint8_t*)0x7fff001fee4a = t117;
    *(uint8_t*)0x7fff001fee49 = t118;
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
    *(uint8_t*)0x7fff001fee7f = t119;
    *(uint8_t*)0x7fff001fee7e = t120;
    *(uint8_t*)0x7fff001fee7d = t121;
    *(uint8_t*)0x7fff001fee7c = t122;
    *(uint8_t*)0x7fff001fee7b = t123;
    *(uint8_t*)0x7fff001fee7a = t124;
    *(uint8_t*)0x7fff001fee79 = t125;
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
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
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
    *(uint8_t*)0x7fff001feebf = t133;
    *(uint8_t*)0x7fff001feebe = t134;
    *(uint8_t*)0x7fff001feebd = t135;
    *(uint8_t*)0x7fff001feebc = t136;
    *(uint8_t*)0x7fff001feebb = t137;
    *(uint8_t*)0x7fff001feeba = t138;
    *(uint8_t*)0x7fff001feeb9 = t139;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t140;
    *(uint8_t*)0x7fff001feec6 = t141;
    *(uint8_t*)0x7fff001feec5 = t142;
    *(uint8_t*)0x7fff001feec4 = t143;
    *(uint8_t*)0x7fff001feec3 = t144;
    *(uint8_t*)0x7fff001feec2 = t145;
    *(uint8_t*)0x7fff001feec1 = t146;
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
    *(uint8_t*)0x7fff001feee7 = t147;
    *(uint8_t*)0x7fff001feee6 = t148;
    *(uint8_t*)0x7fff001feee5 = t149;
    *(uint8_t*)0x7fff001feee4 = t150;
    *(uint8_t*)0x7fff001feee3 = t151;
    *(uint8_t*)0x7fff001feee2 = t152;
    *(uint8_t*)0x7fff001feee1 = t153;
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
    *(uint8_t*)0x7fff001feeff = t154;
    *(uint8_t*)0x7fff001feefe = t155;
    *(uint8_t*)0x7fff001feefd = t156;
    *(uint8_t*)0x7fff001feefc = t157;
    *(uint8_t*)0x7fff001feefb = t158;
    *(uint8_t*)0x7fff001feefa = t159;
    *(uint8_t*)0x7fff001feef9 = t160;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t161;
    *(uint8_t*)0x7fff001fef0e = t162;
    *(uint8_t*)0x7fff001fef0d = t163;
    *(uint8_t*)0x7fff001fef0c = t164;
    *(uint8_t*)0x7fff001fef0b = t165;
    *(uint8_t*)0x7fff001fef0a = t166;
    *(uint8_t*)0x7fff001fef09 = t167;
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
    *(uint8_t*)0x7fff001fef37 = t168;
    *(uint8_t*)0x7fff001fef36 = t169;
    *(uint8_t*)0x7fff001fef35 = t170;
    *(uint8_t*)0x7fff001fef34 = t171;
    *(uint8_t*)0x7fff001fef33 = t172;
    *(uint8_t*)0x7fff001fef32 = t173;
    *(uint8_t*)0x7fff001fef31 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef7f = t182;
    *(uint8_t*)0x7fff001fef7e = t183;
    *(uint8_t*)0x7fff001fef7d = t184;
    *(uint8_t*)0x7fff001fef7c = t185;
    *(uint8_t*)0x7fff001fef7b = t186;
    *(uint8_t*)0x7fff001fef7a = t187;
    *(uint8_t*)0x7fff001fef79 = t188;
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
    *(uint8_t*)0x7fff001fefbf = t189;
    *(uint8_t*)0x7fff001fefbe = t190;
    *(uint8_t*)0x7fff001fefbd = t191;
    *(uint8_t*)0x7fff001fefbc = t192;
    *(uint8_t*)0x7fff001fefbb = t193;
    *(uint8_t*)0x7fff001fefba = t194;
    *(uint8_t*)0x7fff001fefb9 = t195;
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

    // 0x1803991a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180009ee8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180009ef9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181560108: push rbp
    *(uint8_t*)0x7fff001fee37 = t189;
    *(uint8_t*)0x7fff001fee36 = t190;
    *(uint8_t*)0x7fff001fee35 = t191;
    *(uint8_t*)0x7fff001fee34 = t192;
    *(uint8_t*)0x7fff001fee33 = t193;
    *(uint8_t*)0x7fff001fee32 = t194;
    *(uint8_t*)0x7fff001fee31 = t195;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181560117: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xbf;
    *(uint8_t*)0x7fff001fed6e = 0xc7;
    *(uint8_t*)0x7fff001fed6d = 0xc8;
    *(uint8_t*)0x7fff001fed6c = 0x3a;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0x53;
    *(uint8_t*)0x7fff001fed69 = 0x5c;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x181560123: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t196;
    *(uint8_t*)0x7fff001fedae = t197;
    *(uint8_t*)0x7fff001fedad = t198;
    *(uint8_t*)0x7fff001fedac = t199;
    *(uint8_t*)0x7fff001fedab = t200;
    *(uint8_t*)0x7fff001fedaa = t201;
    *(uint8_t*)0x7fff001feda9 = t202;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x18156012f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t203;
    *(uint8_t*)0x7fff001fede6 = t204;
    *(uint8_t*)0x7fff001fede5 = t205;
    *(uint8_t*)0x7fff001fede4 = t206;
    *(uint8_t*)0x7fff001fede3 = t207;
    *(uint8_t*)0x7fff001fede2 = t208;
    *(uint8_t*)0x7fff001fede1 = t209;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x181560138: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x18156015b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xedff7c9413ccf521;

    // 0x181560161: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2865;

    // 0x181560172: cmp r13, rax
    *(bytes<0>*)<sym> = 0xedff7c9413ccf522;

    // 0x181560193: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x1815601b2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t210;
    *(uint8_t*)0x7fff001fee06 = t211;
    *(uint8_t*)0x7fff001fee05 = t212;
    *(uint8_t*)0x7fff001fee04 = t213;
    *(uint8_t*)0x7fff001fee03 = t214;
    *(uint8_t*)0x7fff001fee02 = t215;
    *(uint8_t*)0x7fff001fee01 = t216;
    *(uint64_t*)0x7fff001fee00 = v2949;

    // 0x1815601c2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t217;
    *(uint8_t*)0x7fff001fed7e = t218;
    *(uint8_t*)0x7fff001fed7d = t219;
    *(uint8_t*)0x7fff001fed7c = t220;
    *(uint8_t*)0x7fff001fed7b = t221;
    *(uint8_t*)0x7fff001fed7a = t222;
    *(uint8_t*)0x7fff001fed79 = t223;
    *(uint64_t*)0x7fff001fed78 = v2966;

    // 0x1815601d1: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t224;
    *(uint8_t*)0x7fff001fed3e = t225;
    *(uint8_t*)0x7fff001fed3d = t226;
    *(uint8_t*)0x7fff001fed3c = t227;
    *(uint8_t*)0x7fff001fed3b = t228;
    *(uint8_t*)0x7fff001fed3a = t229;
    *(uint8_t*)0x7fff001fed39 = t230;
    *(uint64_t*)0x7fff001fed38 = v2979;

    // 0x1815601e0: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t231;
    *(uint8_t*)0x7fff001fed36 = t232;
    *(uint8_t*)0x7fff001fed35 = t233;
    *(uint8_t*)0x7fff001fed34 = t234;
    *(uint8_t*)0x7fff001fed33 = t235;
    *(uint8_t*)0x7fff001fed32 = t236;
    *(uint8_t*)0x7fff001fed31 = t237;
    *(uint64_t*)0x7fff001fed30 = v2992;

    // 0x1815601ef: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t238;
    *(uint8_t*)0x7fff001fed96 = t239;
    *(uint8_t*)0x7fff001fed95 = t240;
    *(uint8_t*)0x7fff001fed94 = t241;
    *(uint8_t*)0x7fff001fed93 = t242;
    *(uint8_t*)0x7fff001fed92 = t243;
    *(uint8_t*)0x7fff001fed91 = t244;
    *(uint64_t*)0x7fff001fed90 = v3005;

    // 0x1815601fe: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3018;

    // 0x18156020d: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t245;
    *(uint8_t*)0x7fff001fed2e = t246;
    *(uint8_t*)0x7fff001fed2d = t247;
    *(uint8_t*)0x7fff001fed2c = t248;
    *(uint8_t*)0x7fff001fed2b = t249;
    *(uint8_t*)0x7fff001fed2a = t250;
    *(uint8_t*)0x7fff001fed29 = t251;
    *(uint64_t*)0x7fff001fed28 = v3031;

    // 0x181560214: mov qword ptr [rsi + rdi], rbx
    *(uint8_t*)0x7fff001fed1f = t224;
    *(uint8_t*)0x7fff001fed1e = t225;
    *(uint8_t*)0x7fff001fed1d = t226;
    *(uint8_t*)0x7fff001fed1c = t227;
    *(uint8_t*)0x7fff001fed1b = t228;
    *(uint8_t*)0x7fff001fed1a = t229;
    *(uint8_t*)0x7fff001fed19 = t230;
    *(uint64_t*)0x7fff001fed18 = v2979;

    // 0x181560239: mov qword ptr [rsi + rdi], rax
    *(uint8_t*)0x7fff001fed1f = t238;
    *(uint8_t*)0x7fff001fed1e = t239;
    *(uint8_t*)0x7fff001fed1d = t240;
    *(uint8_t*)0x7fff001fed1c = t241;
    *(uint8_t*)0x7fff001fed1b = t242;
    *(uint8_t*)0x7fff001fed1a = t243;
    *(uint8_t*)0x7fff001fed19 = t244;
    *(uint64_t*)0x7fff001fed18 = v3005;

    // 0x18156025e: mov qword ptr [rsi + rdi], r15
    *(uint8_t*)0x7fff001fed1f = t196;
    *(uint8_t*)0x7fff001fed1e = t197;
    *(uint8_t*)0x7fff001fed1d = t198;
    *(uint8_t*)0x7fff001fed1c = t199;
    *(uint8_t*)0x7fff001fed1b = t200;
    *(uint8_t*)0x7fff001fed1a = t201;
    *(uint8_t*)0x7fff001fed19 = t202;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x181560283: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001fed1f = t245;
    *(uint8_t*)0x7fff001fed1e = t246;
    *(uint8_t*)0x7fff001fed1d = t247;
    *(uint8_t*)0x7fff001fed1c = t248;
    *(uint8_t*)0x7fff001fed1b = t249;
    *(uint8_t*)0x7fff001fed1a = t250;
    *(uint8_t*)0x7fff001fed19 = t251;
    *(uint64_t*)0x7fff001fed18 = v3031;

    // 0x1815602a8: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001fed1f = t231;
    *(uint8_t*)0x7fff001fed1e = t232;
    *(uint8_t*)0x7fff001fed1d = t233;
    *(uint8_t*)0x7fff001fed1c = t234;
    *(uint8_t*)0x7fff001fed1b = t235;
    *(uint8_t*)0x7fff001fed1a = t236;
    *(uint8_t*)0x7fff001fed19 = t237;
    *(uint64_t*)0x7fff001fed18 = v2992;

    // 0x1815602ed: mov qword ptr [rdx + rdi], rsi
    *(uint64_t*)0x7fff001fed18 = v3261;

    // 0x181560318: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001fed1f = 0x6a;
    *(uint8_t*)0x7fff001fed1e = 0x4a;
    *(uint8_t*)0x7fff001fed1d = 0xf6;
    *(uint8_t*)0x7fff001fed1c = 0xfe;
    *(uint8_t*)0x7fff001fed1b = 0x29;
    *(uint8_t*)0x7fff001fed1a = 0x24;
    *(uint8_t*)0x7fff001fed19 = 0x70;
    *(uint64_t*)0x7fff001fed18 = v3242;

    // 0x18156032d: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2895;

    // 0x18156035c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t252;
    *(uint8_t*)0x7fff001fed86 = t253;
    *(uint8_t*)0x7fff001fed85 = t254;
    *(uint8_t*)0x7fff001fed84 = t255;
    *(uint8_t*)0x7fff001fed83 = t256;
    *(uint8_t*)0x7fff001fed82 = t257;
    *(uint8_t*)0x7fff001fed81 = t258;
    *(uint64_t*)0x7fff001fed80 = v3411;

    // 0x181560363: cmp rdx, rsi
    *(bytes<0>*)<sym> = t259;

    // 0x18156036a: adc r9d, 0
    *(bytes<0>*)<sym> = t260;

    // 0x18156039a: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t261;
    *(uint8_t*)0x7fff001fed46 = t262;
    *(uint8_t*)0x7fff001fed45 = t263;
    *(uint8_t*)0x7fff001fed44 = t264;
    *(uint8_t*)0x7fff001fed43 = t265;
    *(uint8_t*)0x7fff001fed42 = t266;
    *(uint8_t*)0x7fff001fed41 = t267;
    *(uint64_t*)0x7fff001fed40 = v3495;

    // 0x1815603fd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3437;

    // 0x181560426: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3571;

    // 0x181560439: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3701;

    // 0x181560466: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x181560488: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18156048f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3815;

    // 0x1815604b3: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x55;
    *(uint8_t*)0x7fff001fedde = 0x8f;
    *(uint8_t*)0x7fff001feddd = 0x10;
    *(uint8_t*)0x7fff001feddc = 0x9c;
    *(uint8_t*)0x7fff001feddb = 0xc8;
    *(uint8_t*)0x7fff001fedda = 0x3;
    *(uint8_t*)0x7fff001fedd9 = 0xe6;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x1815604e1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3902;

    // 0x1815604fe: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t268;

    // 0x181560509: adc r13d, 0
    *(bytes<0>*)<sym> = t269;

    // 0x18156058b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4107;

    // 0x181560592: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1815605a2: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x6a;
    *(uint8_t*)0x7fff001fed9e = 0x4a;
    *(uint8_t*)0x7fff001fed9d = 0xf6;
    *(uint8_t*)0x7fff001fed9c = 0xfe;
    *(uint8_t*)0x7fff001fed9b = 0x29;
    *(uint8_t*)0x7fff001fed9a = 0x24;
    *(uint8_t*)0x7fff001fed99 = 0x70;
    *(uint64_t*)0x7fff001fed98 = v3851;

    // 0x1815605b7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1815605d2: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4024;

    // 0x1815605e8: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4241;

    // 0x181560634: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x181560646: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4362;

    // 0x181560693: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4462;

    // 0x1815606b8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xff;
    *(uint8_t*)0x7fff001fedfe = 0xff;
    *(uint8_t*)0x7fff001fedfd = 0x80;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xe0;
    *(uint8_t*)0x7fff001fedf9 = 0x12;
    *(uint64_t*)0x7fff001fedf8 = v4522;

    // 0x1815607e5: cmp rbx, rax
    *(bytes<0>*)<sym> = t270;

    // 0x1815607f0: and eax, esi
    *(bytes<0>*)<sym> = t271;

    // 0x1815607f2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = v4881;

    // 0x18156084a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4987;

    // 0x181560863: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t279;
    *(uint8_t*)0x7fff001fed66 = t280;
    *(uint8_t*)0x7fff001fed65 = t281;
    *(uint8_t*)0x7fff001fed64 = t282;
    *(uint8_t*)0x7fff001fed63 = t283;
    *(uint8_t*)0x7fff001fed62 = t284;
    *(uint8_t*)0x7fff001fed61 = t285;
    *(uint64_t*)0x7fff001fed60 = v5019;

    // 0x181560934: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5252;

    // 0x1815609b7: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5412;

    // 0x1815609c5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x1b;
    *(uint8_t*)0x7fff001fedee = 0x67;
    *(uint8_t*)0x7fff001feded = 0x29;
    *(uint8_t*)0x7fff001fedec = 0xac;
    *(uint8_t*)0x7fff001fedeb = 0x83;
    *(uint8_t*)0x7fff001fedea = 0xc8;
    *(uint8_t*)0x7fff001fede9 = 0x5f;
    *(uint64_t*)0x7fff001fede8 = v5441;

    // 0x181560a89: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v5694;

    // 0x181560aaa: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5738;

    // 0x181560ac6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5775;

    // 0x181560ade: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t293;
    *(uint8_t*)0x7fff001fee46 = t294;
    *(uint8_t*)0x7fff001fee45 = t295;
    *(uint8_t*)0x7fff001fee44 = t296;
    *(uint8_t*)0x7fff001fee43 = t297;
    *(uint8_t*)0x7fff001fee42 = t298;
    *(uint8_t*)0x7fff001fee41 = t299;
    *(uint64_t*)0x7fff001fee40 = v5702;

    // 0x181560ae2: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
    *(uint64_t*)0x7fff001fee48 = v5801;

    // 0x181560b1f: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5889;

    // 0x181560c28: cmp r9, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x181560c2b: adc edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t308;

    // 0x181560c31: mov qword ptr [r13 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t309;
    *(uint8_t*)0x7fff001feec6 = t310;
    *(uint8_t*)0x7fff001feec5 = t311;
    *(uint8_t*)0x7fff001feec4 = t312;
    *(uint8_t*)0x7fff001feec3 = t313;
    *(uint8_t*)0x7fff001feec2 = t314;
    *(uint8_t*)0x7fff001feec1 = t315;
    *(uint64_t*)0x7fff001feec0 = v5998;

    // 0x181560c5a: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t316;
    *(uint8_t*)0x7fff001feefe = t317;
    *(uint8_t*)0x7fff001feefd = t318;
    *(uint8_t*)0x7fff001feefc = t319;
    *(uint8_t*)0x7fff001feefb = t320;
    *(uint8_t*)0x7fff001feefa = t321;
    *(uint8_t*)0x7fff001feef9 = t322;
    *(uint64_t*)0x7fff001feef8 = v6254;

    // 0x181560d4d: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x181560d99: mov qword ptr [rsi + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6584;

    // 0x181560dbc: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t323;
    *(uint8_t*)0x7fff001fef36 = t324;
    *(uint8_t*)0x7fff001fef35 = t325;
    *(uint8_t*)0x7fff001fef34 = t326;
    *(uint8_t*)0x7fff001fef33 = t327;
    *(uint8_t*)0x7fff001fef32 = t328;
    *(uint8_t*)0x7fff001fef31 = t329;
    *(uint64_t*)0x7fff001fef30 = v6623;

    // 0x181560dd8: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
    *(uint64_t*)0x7fff001fef60 = v6658;

    // 0x181560df4: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6693;

    // 0x181560e8c: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t337;
    *(uint8_t*)0x7fff001fefbe = t338;
    *(uint8_t*)0x7fff001fefbd = t339;
    *(uint8_t*)0x7fff001fefbc = t340;
    *(uint8_t*)0x7fff001fefbb = t341;
    *(uint8_t*)0x7fff001fefba = t342;
    *(uint8_t*)0x7fff001fefb9 = t343;
    *(uint64_t*)0x7fff001fefb8 = v6900;

    // 0x181560ed1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0x1d;
    *(uint8_t*)0x7fff001fefdd = 0x35;
    *(uint8_t*)0x7fff001fefdc = 0x2b;
    *(uint8_t*)0x7fff001fefdb = 0x75;
    *(uint8_t*)0x7fff001fefda = 0x2f;
    *(uint8_t*)0x7fff001fefd9 = 0xfa;
    *(uint64_t*)0x7fff001fefd8 = v6973;

    // 0x1803b5c3a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b5c3f;

    // 0x1803b5c47: call qword ptr [rax + 0x50]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b5c4a;

    // 0x46b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
