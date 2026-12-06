# Devirtualized pseudocode — chain driver_14041c6d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c6d8` |
| seed | `0xceb409be84f120d7` |
| insns_emulated | `4000` |
| expected_insns | `7571` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140a78d6b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3582 |
| raw mem_writes | 2420 |
| stmts after lifting | 6002 |
| constant-only writes before fold | 4607 |
| constant-only writes after fold  | 4607 |
| byte-stores coalesced | 244 |
| stmts killed by DCE | 3175 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xffff
   r12 = 0x3758dc0e6ecbcf1b
   r13 = 0x7ff
   rsp = 0x7fff001fea60
   rip = 0x140a78d75
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2824)
    t2 = (v2851 - v2798)
    t3 = (v2861 + v2853)
    t4 = (v2798 + v2824)
    t5 = (v3024 >> 0x28)
    t6 = (v2991 & v3062)
    t7 = (v3078 + v2993)
    t8 = (v2993 & v3062)
    t9 = (v3080 & v3062)
   t10 = (v3102 >> 0x29)
   t11 = concat(0x0, (((~(v3120) & ~(v3124)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3128)
   t13 = zext<?>(v3145)
   t14 = zext<?>(v3170)
   t15 = (v3171 << 0x29)
   t16 = (v3179 | v3095)
   t17 = (v3488 + v3401)
   t18 = (v3512 - v3504)
   t19 = (v3528 + v3520)
   t20 = (v3601 + v2843)
   t21 = (v3616 + v3827)
   t22 = (v2843 - v3844)
   t23 = (v3859 + v3851)
   t24 = (v3844 + v3827)
   t25 = (v3900 * v3401)
   t26 = (v3919 + v3927)
   t27 = (v4176 + v4194)
   t28 = -(v4196)
   t29 = (v4204 + v2782)
   t30 = (v4212 + 0xfffffffffffffdc8)
   t31 = (v4228 + v4220)
   t32 = (v13273 - v13275)
   t33 = (v13277 + v4176)
   t34 = (v13293 + v13285)
   t35 = concat(v1663, v1661, v1659, v1657, v1655, v1653, v1651, v1649)
   t36 = zext<?>(v13397)
   t37 = zext<?>(v13400)
   t38 = zext<?>(v13408)
   t39 = zext<?>(v13411)
   t40 = (v13419 >> 0x19)
   t41 = zext<?>(v13430)
   t42 = zext<?>(v13433)
   t43 = zext<?>(v13449)
   t44 = (v13450 << 0x19)
   t45 = (v13412 | v13460)
   t46 = zext<?>(v13474)
   t47 = (v13482 >> 0x32)
   t48 = concat(extract<63:16>(v13484), (extract<15:0>(v13484) + zext<?>(v13493)))
   t49 = zext<?>(v13508)
   t50 = (v13509 << 0x32)
   t51 = (v13467 & v13518)
   t52 = (v13520 | v13511)
   t53 = (v13536 - v13527)
   t54 = (v13550 + v13527)
   t55 = (v13421 >> 0x29)
   t56 = (0x30 + v13603)
   t57 = (v13612 & v13614)
   t58 = zext<?>(v13631)
   t59 = (v13632 << 0x29)
   t60 = (v13649 ^ v13647)
   t61 = (v13653 * v13647)
   t62 = (v13664 >> 0x3c)
   t63 = (v13673 >> 0x20)
   t64 = (v13675 >> (zext<64>(extract<7:0>(v13666)) & 0x3f))
   t65 = (v13640 | v13616)
   t66 = (v13682 ^ v13660)
   t67 = (v13696 * v13647)
   t68 = (v13709 ^ v13707)
   t69 = (v13711 * v13707)
   t70 = (v13722 >> 0x3c)
   t71 = (v13731 >> 0x20)
   t72 = (v13733 >> (zext<64>(extract<7:0>(v13724)) & 0x3f))
   t73 = (v13740 ^ v13718)
   t74 = (v13747 * v13707)
   t75 = (v13758 - v13689)
   t76 = (v13754 ^ v13703)
   t77 = (v13775 ^ v13768)
   t78 = (v13790 ^ v13788)
   t79 = (v13805 * v13788)
   t80 = (v13816 >> 0x3c)
   t81 = (v13825 >> 0x20)
   t82 = (v13827 >> (zext<64>(extract<7:0>(v13818)) & 0x3f))
   t83 = (v13834 ^ v13812)
   t84 = (v13841 * v13788)
   t85 = (v13848 ^ v13703)
   t86 = (v13859 ^ v13852)
   t87 = (v13861 | v13777)
   t88 = concat(0x0, ((v13884 == 1) ? 0x1 : 0x0))
   t89 = (v13890 ^ v13888)
   t90 = (v13892 * v13888)
   t91 = (v13903 >> 0x3c)
   t92 = (v13912 >> 0x20)
   t93 = (v13914 >> (zext<64>(extract<7:0>(v13905)) & 0x3f))
   t94 = (v13921 ^ v13899)
   t95 = (v13928 * v13888)
   t96 = (v13935 ^ v13703)
   t97 = concat(0x0, ((v13954 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v13966)
   t99 = (v13760 * v13967)
  t100 = (v14137 - v13689)
  t101 = (v13985 + v13689)
  t102 = (v14152 - v13985)
  t103 = (v14557 | v13967)
  t104 = (v14451 * v14575)
  t105 = (v14593 + v14351)
  t106 = (v14721 - v14593)
  t107 = (v15260 - v15262)
  t108 = (v15264 - v15242)
  t109 = (v15280 + v15272)
  t110 = (v15718 - v15720)
  t111 = (v15722 + v15242)
  t112 = (v15738 + v15730)
  t113 = (v15740 + v15748)
  t114 = (v18256 + v2824)
  t115 = (v18283 | v13967)
  t116 = (v18305 | v18285)
  t117 = (v18323 * v18275)
  t118 = (v18334 - v18330)
  t119 = (v18350 + v18342)
  t120 = (v18275 - v18330)
  t121 = concat(0x0, ((v13782 == 0) ? 0x1 : 0x0))
  t122 = concat(0x0, (((v13782 == 0) ? 0x1 : 0x0) | ((v13954 == 0) ? 0x1 : 0x0)))
  t123 = concat(0x0, ((((v13782 == 0) ? 0x1 : 0x0) | ((v13954 == 0) ? 0x1 : 0x0)) | ((v13866 == 0) ? 0x1 : 0x0)))
  t124 = (v21296 | v18305)
  t125 = (v21303 | v16811)
  t126 = (v21331 * v21324)
  t127 = (v21337 + v21333)
  t128 = (v21339 * v3282)
  t129 = concat(0x0, ((v13866 == 0) ? 0x1 : 0x0))
  t130 = concat(0x0, (((v13866 == 0) ? 0x1 : 0x0) | ((v13782 == 0) ? 0x1 : 0x0)))
  t131 = concat(0x0, ((((v13866 == 0) ? 0x1 : 0x0) | ((v13782 == 0) ? 0x1 : 0x0)) | ((v13954 == 0) ? 0x1 : 0x0)))
  t132 = (v21932 * v21934)
  t133 = (v21934 * v22350)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2050)
  t142 = extract<55:48>(v2050)
  t143 = extract<47:40>(v2050)
  t144 = extract<39:32>(v2050)
  t145 = extract<31:24>(v2050)
  t146 = extract<23:16>(v2050)
  t147 = extract<15:8>(v2050)
  t148 = extract<63:56>(v2054)
  t149 = extract<55:48>(v2054)
  t150 = extract<47:40>(v2054)
  t151 = extract<39:32>(v2054)
  t152 = extract<31:24>(v2054)
  t153 = extract<23:16>(v2054)
  t154 = extract<15:8>(v2054)
  t155 = extract<63:56>(v2058)
  t156 = extract<55:48>(v2058)
  t157 = extract<47:40>(v2058)
  t158 = extract<39:32>(v2058)
  t159 = extract<31:24>(v2058)
  t160 = extract<23:16>(v2058)
  t161 = extract<15:8>(v2058)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2051)
  t170 = extract<55:48>(v2051)
  t171 = extract<47:40>(v2051)
  t172 = extract<39:32>(v2051)
  t173 = extract<31:24>(v2051)
  t174 = extract<23:16>(v2051)
  t175 = extract<15:8>(v2051)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2403)
  t198 = extract<55:48>(v2403)
  t199 = extract<47:40>(v2403)
  t200 = extract<39:32>(v2403)
  t201 = extract<31:24>(v2403)
  t202 = extract<23:16>(v2403)
  t203 = extract<15:8>(v2403)
  t204 = extract<63:56>(v2059)
  t205 = extract<55:48>(v2059)
  t206 = extract<47:40>(v2059)
  t207 = extract<39:32>(v2059)
  t208 = extract<31:24>(v2059)
  t209 = extract<23:16>(v2059)
  t210 = extract<15:8>(v2059)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2824)
  t219 = extract<55:48>(v2824)
  t220 = extract<47:40>(v2824)
  t221 = extract<39:32>(v2824)
  t222 = extract<31:24>(v2824)
  t223 = extract<23:16>(v2824)
  t224 = extract<15:8>(v2824)
  t225 = extract<63:56>(v2962)
  t226 = extract<55:48>(v2962)
  t227 = extract<47:40>(v2962)
  t228 = extract<39:32>(v2962)
  t229 = extract<31:24>(v2962)
  t230 = extract<23:16>(v2962)
  t231 = extract<15:8>(v2962)
  t232 = -(v3071)
  t233 = extract<31:0>(v3104)
  t234 = (v3095 - v3088)
  t235 = ((v3128 + extract<31:0>(v3126)) + zext<?>(v3139))
  t236 = (v3145 + 0x63f291)
  t237 = extract<63:56>(v3217)
  t238 = extract<55:48>(v3217)
  t239 = extract<47:40>(v3217)
  t240 = extract<39:32>(v3217)
  t241 = extract<31:24>(v3217)
  t242 = extract<23:16>(v3217)
  t243 = extract<15:8>(v3217)
  t244 = extract<63:56>(v3256)
  t245 = extract<55:48>(v3256)
  t246 = extract<47:40>(v3256)
  t247 = extract<39:32>(v3256)
  t248 = extract<31:24>(v3256)
  t249 = extract<23:16>(v3256)
  t250 = extract<15:8>(v3256)
  t251 = extract<63:56>(v3282)
  t252 = extract<55:48>(v3282)
  t253 = extract<47:40>(v3282)
  t254 = extract<39:32>(v3282)
  t255 = extract<31:24>(v3282)
  t256 = extract<23:16>(v3282)
  t257 = extract<15:8>(v3282)
  t258 = extract<63:56>(v3362)
  t259 = extract<55:48>(v3362)
  t260 = extract<47:40>(v3362)
  t261 = extract<39:32>(v3362)
  t262 = extract<31:24>(v3362)
  t263 = extract<23:16>(v3362)
  t264 = extract<15:8>(v3362)
  t265 = extract<63:56>(v3401)
  t266 = extract<55:48>(v3401)
  t267 = extract<47:40>(v3401)
  t268 = extract<39:32>(v3401)
  t269 = extract<31:24>(v3401)
  t270 = extract<23:16>(v3401)
  t271 = extract<15:8>(v3401)
  t272 = extract<63:56>(v3186)
  t273 = extract<55:48>(v3186)
  t274 = extract<47:40>(v3186)
  t275 = extract<39:32>(v3186)
  t276 = extract<31:24>(v3186)
  t277 = extract<23:16>(v3186)
  t278 = extract<15:8>(v3186)
  t279 = extract<63:56>(v3931)
  t280 = extract<55:48>(v3931)
  t281 = extract<47:40>(v3931)
  t282 = extract<39:32>(v3931)
  t283 = extract<31:24>(v3931)
  t284 = extract<23:16>(v3931)
  t285 = extract<15:8>(v3931)
  t286 = extract<63:56>(v4230)
  t287 = extract<55:48>(v4230)
  t288 = extract<47:40>(v4230)
  t289 = extract<39:32>(v4230)
  t290 = extract<31:24>(v4230)
  t291 = extract<23:16>(v4230)
  t292 = extract<15:8>(v4230)
  t293 = extract<31:0>(v13393)
  t294 = (v13397 & 0x1ffffff)
  t295 = extract<31:0>((0x10 + v13393))
  t296 = (v13408 & 0x1ffffff)
  t297 = extract<31:0>(v13423)
  t298 = (v13430 & 0x1ffffff)
  t299 = (v13411 - v13400)
  t300 = (extract<31:0>(v13423) + zext<?>(v13443))
  t301 = (v13449 & 0x1ffffff)
  t302 = (v13474 - v13433)
  t303 = (extract<15:0>(v13484) + zext<?>(v13493))
  t304 = zext<?>(v13507)
  t305 = (v13616 - 0x30)
  t306 = (extract<31:0>(v13605) + zext<?>(v13625))
  t307 = (v13939 - v13946)
  t308 = (extract<31:0>(v13960) & extract<31:0>(v13886))
  t309 = extract<63:56>(v13967)
  t310 = extract<55:48>(v13967)
  t311 = extract<47:40>(v13967)
  t312 = extract<39:32>(v13967)
  t313 = extract<31:24>(v13966)
  t314 = extract<23:16>(v13966)
  t315 = extract<15:8>(v13966)
  t316 = extract<63:56>(v14575)
  t317 = extract<55:48>(v14575)
  t318 = extract<47:40>(v14575)
  t319 = extract<39:32>(v14575)
  t320 = extract<31:24>(v14575)
  t321 = extract<23:16>(v14575)
  t322 = extract<15:8>(v14575)
  t323 = extract<63:56>(v18285)
  t324 = extract<55:48>(v18285)
  t325 = extract<47:40>(v18285)
  t326 = extract<39:32>(v18285)
  t327 = extract<31:24>(v18285)
  t328 = extract<23:16>(v18285)
  t329 = extract<15:8>(v18285)
  t330 = extract<63:56>(v18421)
  t331 = extract<55:48>(v18421)
  t332 = extract<47:40>(v18421)
  t333 = extract<39:32>(v18421)
  t334 = extract<31:24>(v18421)
  t335 = extract<23:16>(v18421)
  t336 = extract<15:8>(v18421)
  t337 = extract<63:56>(v21347)
  t338 = extract<55:48>(v21347)
  t339 = extract<47:40>(v21347)
  t340 = extract<39:32>(v21347)
  t341 = extract<31:24>(v21347)
  t342 = extract<23:16>(v21347)
  t343 = extract<15:8>(v21347)
  t344 = extract<63:56>(v22352)
  t345 = extract<55:48>(v22352)
  t346 = extract<47:40>(v22352)
  t347 = extract<39:32>(v22352)
  t348 = extract<31:24>(v22352)
  t349 = extract<23:16>(v22352)
  t350 = extract<15:8>(v22352)
  t351 = extract<63:56>(v22390)
  t352 = extract<55:48>(v22390)
  t353 = extract<47:40>(v22390)
  t354 = extract<39:32>(v22390)
  t355 = extract<31:24>(v22390)
  t356 = extract<23:16>(v22390)
  t357 = extract<15:8>(v22390)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f45304: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a75046: mov rbp, rsp
    rbp = v2770;

    // 0x140a75049: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x140a75050: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140a75058: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140a75081: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140a75094: mov r14, rax
    r14 = v2837;

    // 0x140a75097: mov r8, rax
    r8 = v2837;

    // 0x140a7509a: sub r14, rsi
    r14 = t1;

    // 0x140a7509d: mov rax, r14
    rax = v2843;

    // 0x140a750a0: sub rax, r9
    rax = t2;

    // 0x140a750ad: add rcx, rax
    rcx = t3;

    // 0x140a750b4: add r9, rsi
    r9 = t4;

    // 0x140a750b7: add r9, rcx
    r9 = v2875;

    // 0x140a750cb: mov rcx, rdx
    rcx = v2792;

    // 0x140a750d1: mov rsi, rdx
    rsi = v2792;

    // 0x140a750e2: mov rax, rsi
    rax = v2915;

    // 0x140a750e8: mov rdi, rax
    rdi = v2926;

    // 0x140a750fd: mov rax, rcx
    rax = v2906;

    // 0x140a75103: add rax, rdi
    rax = v2931;

    // 0x140a75106: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140a75110: mov rdi, rax
    rdi = v2954;

    // 0x140a75116: add rdi, rdi
    rdi = v2974;

    // 0x140a75119: lea rsi, [rax + r10]
    rsi = v2962;

    // 0x140a7511d: mov rcx, rsi
    rcx = v2989;

    // 0x140a75120: sub rsi, rdi
    rsi = v2989;

    // 0x140a75123: mov rdi, rax
    rdi = v2954;

    // 0x140a7512f: mov rdi, r10
    rdi = v2962;

    // 0x140a75132: mov rbx, r10
    rbx = v2962;

    // 0x140a7513c: shr rdi, 0x28
    rdi = t5;

    // 0x140a75140: mov r10, rax
    r10 = v2954;

    // 0x140a75156: and rcx, r11
    rcx = t6;

    // 0x140a75163: add rdi, rsi
    rdi = t7;

    // 0x140a75166: and rsi, r11
    rsi = t8;

    // 0x140a75169: and rdi, r11
    rdi = t9;

    // 0x140a7516c: mov r11, rbx
    r11 = v3026;

    // 0x140a7516f: shr r11, 0x29
    r11 = t10;

    // 0x140a75178: seta bl
    rbx = t11;

    // 0x140a7517b: add edx, r11d
    rdx = t12;

    // 0x140a75181: adc edx, ebx
    rdx = t13;

    // 0x140a75186: sbb edx, eax
    rdx = t13;

    // 0x140a75188: add edx, 0x63f291
    rdx = t14;

    // 0x140a7518e: shl rdx, 0x29
    rdx = t15;

    // 0x140a75192: or rdx, rdi
    rdx = t16;

    // 0x140a7519c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a751a7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a751cb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a751e3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140a751ef: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140a751f7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a75242: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140a7526f: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140a7528c: mov rcx, rdi
    rcx = v3295;

    // 0x140a752d1: add rax, rsi
    rax = t17;

    // 0x140a752d7: sub rdx, rax
    rdx = t18;

    // 0x140a752e4: add rsi, rdx
    rsi = t19;

    // 0x140a752eb: add rsi, rax
    rsi = v3504;

    // 0x140a7532c: mov rdi, rcx
    rdi = v3593;

    // 0x140a75354: add rcx, r11
    rcx = v3635;

    // 0x140a75357: mov r9, rcx
    r9 = v3637;

    // 0x140a75374: add rax, r11
    rax = v3664;

    // 0x140a75377: mov rsi, rax
    rsi = v3666;

    // 0x140a7537d: lea rcx, [rdi + r14]
    rcx = t20;

    // 0x140a75385: mov r10, r11
    r10 = v3569;

    // 0x140a753e0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2824;

    // 0x140a753e4: lea rax, [r8 + rdx]
    rax = t21;

    // 0x140a753f9: sub r14, rax
    r14 = t22;

    // 0x140a75406: add rcx, r14
    rcx = t23;

    // 0x140a7540d: add rax, rdx
    rax = t24;

    // 0x140a75410: add rax, rcx
    rax = v3873;

    // 0x140a75447: imul rdx, qword ptr [rbp - 0x170]
    rdx = t25;

    // 0x140a7544f: add rsi, rdx
    rsi = t26;

    // 0x140a7546d: mov r8, qword ptr [rbp - 0x48]
    r8 = v3440;

    // 0x140a754ec: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3269;

    // 0x140a754f3: mov rdi, r10
    rdi = v4089;

    // 0x140a7551f: movdqu xmm0, xmmword ptr [rdx + rax]
    zmm0 = 0x0;

    // 0x140a7554d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2962;

    // 0x140a75554: add rdx, rdi
    rdx = t27;

    // 0x140a75557: neg rdx
    rdx = t28;

    // 0x140a7555a: add rdx, rbp
    rdx = t29;

    // 0x140a7555d: add rdx, -0x238
    rdx = t30;

    // 0x140a7556e: add rdi, rdx
    rdi = t31;

    // 0x140a7558e: mov rax, r8
    rax = v4249;

    // 0x140a75611: movdqu xmm1, xmmword ptr [r14 + rax]
    zmm1 = 0x0;

    // 0x140a75660: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x140a75665: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x140a7567b: mov r9, rdx
    r9 = v4665;

    // 0x140a756a5: mov r10, r9
    r10 = v4677;

    // 0x140a75770: mov r9, rcx
    r9 = v5068;

    // 0x140a75778: mov r8, rcx
    r8 = v5080;

    // 0x140a75790: mov rcx, rdx
    rcx = v5064;

    // 0x140a757a1: mov r14, rdx
    r14 = v5064;

    // 0x140a757af: mov r12, r9
    r12 = v5078;

    // 0x140a7585b: mov rdx, r12
    rdx = v5168;

    // 0x140a75863: mov rsi, r14
    rsi = v5148;

    // 0x140a75872: mov rdi, rcx
    rdi = v5498;

    // 0x140a7588a: mov r10, r11
    r10 = v4661;

    // 0x140a75899: mov r11, qword ptr [rbp - 0x58]
    r11 = v4677;

    // 0x140a758ae: mov r9, r10
    r9 = v5538;

    // 0x140a758ba: mov r8, r12
    r8 = v5168;

    // 0x140a758c8: mov r10, r11
    r10 = v5556;

    // 0x140a7593c: mov rbx, r10
    rbx = v5629;

    // 0x140a759ab: mov r11, r13
    r11 = v5760;

    // 0x140a759be: mov r10, r11
    r10 = v6002;

    // 0x140a759c1: mov r15, r11
    r15 = v6002;

    // 0x140a759c4: xor r10, r8
    r10 = v6009;

    // 0x140a759cb: mov rcx, r10
    rcx = v6022;

    // 0x140a759d2: mov rdi, r10
    rdi = v6022;

    // 0x140a759e6: mov r14, r15
    r14 = v6013;

    // 0x140a759e9: mov r12, r15
    r12 = v6013;

    // 0x140a759ec: xor r14, r11
    r14 = v6051;

    // 0x140a759f3: mov rcx, r14
    rcx = v6064;

    // 0x140a759fa: mov r15, r14
    r15 = v6064;

    // 0x140a75a34: mov r8, r12
    r8 = v6055;

    // 0x140a75a3e: xor r8, rdi
    r8 = v6138;

    // 0x140a75a45: mov rcx, r8
    rcx = v6160;

    // 0x140a75a4c: mov r10, r8
    r10 = v6160;

    // 0x140a75a86: mov r8, r12
    r8 = v6055;

    // 0x140a75a89: xor r8, rdi
    r8 = v6234;

    // 0x140a75a90: mov rcx, r8
    rcx = v6245;

    // 0x140a75a97: mov r10, r8
    r10 = v6245;

    // 0x140a75acb: mov rsi, r9
    rsi = v5591;

    // 0x140a75ace: mov rdi, r9
    rdi = v5591;

    // 0x140a75adc: mov r11, rbx
    r11 = v5816;

    // 0x140a75aed: mov rcx, r9
    rcx = v5591;

    // 0x140a75afb: mov r15, rbx
    r15 = v5816;

    // 0x140a75afe: mov r9, rbx
    r9 = v5816;

    // 0x140a75b38: mov rdi, rsi
    rdi = v6326;

    // 0x140a75b3f: mov r14, r9
    r14 = v6398;

    // 0x140a75b9a: mov rax, r9
    rax = v6398;

    // 0x140a75ba8: mov r11, qword ptr [rbp - 0x10]
    r11 = v5148;

    // 0x140a75bac: mov rdi, r11
    rdi = v6685;

    // 0x140a75bb3: mov rax, rsi
    rax = v6326;

    // 0x140a75bc1: mov rax, qword ptr [rbp - 0x50]
    rax = v5168;

    // 0x140a75bc5: mov r10, rax
    r10 = v6716;

    // 0x140a75bee: mov rcx, r9
    rcx = v6398;

    // 0x140a75bfc: mov r8, r11
    r8 = v6685;

    // 0x140a75bff: mov r15, r11
    r15 = v6685;

    // 0x140a75c06: mov rcx, rsi
    rcx = v6326;

    // 0x140a75c18: mov rcx, rax
    rcx = v6716;

    // 0x140a75c1b: mov rdx, rax
    rdx = v6716;

    // 0x140a75c6e: mov rax, r9
    rax = v6398;

    // 0x140a75c7c: mov r10, r15
    r10 = v6803;

    // 0x140a75c83: mov rax, rsi
    rax = v6326;

    // 0x140a75c91: mov r15, rdx
    r15 = v6845;

    // 0x140a75c9b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4375;

    // 0x140a75d04: mov rax, qword ptr [rbp - 0x178]
    rax = v4273;

    // 0x140a75df4: mov rsi, qword ptr [rbp - 8]
    rsi = v6326;

    // 0x140a75e23: mov r8, rsi
    r8 = v7564;

    // 0x140a75e2a: mov rcx, r9
    rcx = v6398;

    // 0x140a75e7f: mov r10, rsi
    r10 = v7564;

    // 0x140a75e8a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4375;

    // 0x140a75efa: mov rcx, rdx
    rcx = v7956;

    // 0x140a75f01: or r13, rcx
    r13 = v7960;

    // 0x140a75f28: mov r9, qword ptr [rbp - 0x160]
    r9 = v5631;

    // 0x140a75f55: or r13, rdi
    r13 = v8072;

    // 0x140a75fc6: or r13, rax
    r13 = v8260;

    // 0x140a75fd1: mov r9, qword ptr [rbp - 0x178]
    r9 = v4273;

    // 0x140a75fe5: mov rdx, rsi
    rdx = v8315;

    // 0x140a75fe8: mov r8, rsi
    r8 = v8315;

    // 0x140a76003: or r13, rdx
    r13 = v8332;

    // 0x140a7601d: mov r11, r9
    r11 = v8294;

    // 0x140a7605e: or r13, r8
    r13 = v8472;

    // 0x140a760d2: or r13, rax
    r13 = v8684;

    // 0x140a760d5: mov r8, qword ptr [rbp - 0x10]
    r8 = v5148;

    // 0x140a760df: mov r14, qword ptr [rbp - 0x50]
    r14 = v5168;

    // 0x140a760f0: mov rdx, rsi
    rdx = v8739;

    // 0x140a760f3: mov rdi, rsi
    rdi = v8739;

    // 0x140a7610e: or r13, rdx
    r13 = v8756;

    // 0x140a76111: mov r10, qword ptr [rbp - 0x58]
    r10 = v4677;

    // 0x140a7611f: mov rdx, qword ptr [rbp - 8]
    rdx = v6326;

    // 0x140a76182: or r13, rax
    r13 = v8933;

    // 0x140a7618e: mov rax, qword ptr [rbp - 0x58]
    rax = v4677;

    // 0x140a76197: mov rax, qword ptr [rbp - 0x10]
    rax = v5148;

    // 0x140a7619e: mov rdx, qword ptr [rbp - 8]
    rdx = v6326;

    // 0x140a7621a: or r13, rax
    r13 = v9174;

    // 0x140a76224: mov rax, rcx
    rax = v9205;

    // 0x140a76238: or r13, rax
    r13 = v9209;

    // 0x140a76285: or r13, rdx
    r13 = v9328;

    // 0x140a762eb: mov rcx, r13
    rcx = v9344;

    // 0x140a762f1: or rcx, rax
    rcx = v9516;

    // 0x140a762fe: mov rsi, rcx
    rsi = v9534;

    // 0x140a76301: mov r8, rcx
    r8 = v9534;

    // 0x140a76308: xor rsi, rdx
    rsi = v9541;

    // 0x140a7630f: mov rcx, rsi
    rcx = v9565;

    // 0x140a76316: mov rax, rsi
    rax = v9565;

    // 0x140a7632a: xor r8, rdi
    r8 = v9594;

    // 0x140a76331: mov rcx, r8
    rcx = v9603;

    // 0x140a76338: mov r9, r8
    r9 = v9603;

    // 0x140a7636b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4677;

    // 0x140a7636f: mov rdx, rdi
    rdx = v9686;

    // 0x140a7637b: mov r9, qword ptr [rbp - 8]
    r9 = v6326;

    // 0x140a7637f: mov rsi, r9
    rsi = v9706;

    // 0x140a76390: mov rax, rdi
    rax = v9686;

    // 0x140a76393: mov r14, rdi
    r14 = v9686;

    // 0x140a763a1: mov rdi, r9
    rdi = v9706;

    // 0x140a763a4: mov r12, r9
    r12 = v9706;

    // 0x140a763d7: mov rdx, r14
    rdx = v9742;

    // 0x140a76432: mov r15, r12
    r15 = v9762;

    // 0x140a76435: mov r11, r12
    r11 = v9762;

    // 0x140a7643c: mov r13, qword ptr [rbp - 0x50]
    r13 = v5168;

    // 0x140a76440: mov rcx, r13
    rcx = v10038;

    // 0x140a76447: mov r12, r14
    r12 = v9742;

    // 0x140a7644e: mov r9, qword ptr [rbp - 0x10]
    r9 = v5148;

    // 0x140a76452: mov rdx, r9
    rdx = v10058;

    // 0x140a76477: mov rax, r15
    rax = v10027;

    // 0x140a76485: mov r8, r13
    r8 = v10038;

    // 0x140a7648c: mov rdi, r14
    rdi = v9742;

    // 0x140a76493: mov rsi, r9
    rsi = v10058;

    // 0x140a764ed: mov rdx, r13
    rdx = v10038;

    // 0x140a764f4: mov r9, r14
    r9 = v9742;

    // 0x140a764fb: mov r13, qword ptr [rbp - 0x10]
    r13 = v5148;

    // 0x140a764ff: mov r14, r13
    r14 = v10326;

    // 0x140a765b0: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v10125;

    // 0x140a7663f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4273;

    // 0x140a7666f: mov r9, rsi
    r9 = v10862;

    // 0x140a766d1: mov r11, qword ptr [rbp - 0x18]
    r11 = v4375;

    // 0x140a76723: mov r14, qword ptr [rbp - 0x50]
    r14 = v5168;

    // 0x140a7672d: mov r15, r13
    r15 = v10326;

    // 0x140a7673b: mov rax, rsi
    rax = v11277;

    // 0x140a76742: or r10, rax
    r10 = v11281;

    // 0x140a7674a: mov rdx, r14
    rdx = v11247;

    // 0x140a7674d: mov r13, r14
    r13 = v11247;

    // 0x140a76754: mov rax, r15
    rax = v11258;

    // 0x140a7679c: or r10, rsi
    r10 = v11418;

    // 0x140a767ad: mov rsi, r13
    rsi = v11312;

    // 0x140a767b4: mov rdi, r15
    rdi = v11258;

    // 0x140a76816: or r10, rax
    r10 = v11621;

    // 0x140a76819: mov rcx, r15
    rcx = v11258;

    // 0x140a76820: mov rax, r13
    rax = v11312;

    // 0x140a7682e: mov rcx, rsi
    rcx = v11672;

    // 0x140a76831: mov rdi, rsi
    rdi = v11672;

    // 0x140a76845: or r10, rcx
    r10 = v11678;

    // 0x140a76848: mov rsi, r15
    rsi = v11258;

    // 0x140a7684f: mov r14, qword ptr [rbp - 0x58]
    r14 = v4677;

    // 0x140a76867: mov r11, qword ptr [rbp - 8]
    r11 = v6326;

    // 0x140a7686b: mov rsi, r11
    rsi = v11759;

    // 0x140a768b1: or r10, r8
    r10 = v11850;

    // 0x140a768be: mov r8, r15
    r8 = v11258;

    // 0x140a768c5: mov r9, r13
    r9 = v11312;

    // 0x140a76936: or r10, rax
    r10 = v12057;

    // 0x140a76939: mov rdx, r13
    rdx = v11312;

    // 0x140a76940: mov rax, r15
    rax = v11258;

    // 0x140a7694e: mov rdx, rsi
    rdx = v12108;

    // 0x140a76951: mov rdi, rsi
    rdi = v12108;

    // 0x140a76965: or r10, rdx
    r10 = v12114;

    // 0x140a7696f: mov rdx, r13
    rdx = v11312;

    // 0x140a7697b: mov rsi, r15
    rsi = v11258;

    // 0x140a769bd: or r10, r8
    r10 = v12264;

    // 0x140a76a28: or r10, rax
    r10 = v12470;

    // 0x140a76a38: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6667;

    // 0x140a76a3f: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6698;

    // 0x140a76a4b: mov rax, rcx
    rax = v12505;

    // 0x140a76a52: or r10, rax
    r10 = v12509;

    // 0x140a76a7c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6783;

    // 0x140a76a86: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6825;

    // 0x140a76a94: mov rdi, rsi
    rdi = v12587;

    // 0x140a76aa9: or r10, rsi
    r10 = v12630;

    // 0x140a76b0f: or r10, rax
    r10 = v12814;

    // 0x140a76b1c: mov rdx, r10
    rdx = v12821;

    // 0x140a76b1f: xor rdx, rax
    rdx = v12828;

    // 0x140a76b26: mov rcx, rdx
    rcx = v12839;

    // 0x140a76b2d: mov r9, rdx
    r9 = v12839;

    // 0x140a76b41: mov rdi, r10
    rdi = v12821;

    // 0x140a76b44: xor rdi, rsi
    rdi = v12868;

    // 0x140a76b4b: mov rcx, rdi
    rcx = v12879;

    // 0x140a76b52: mov r8, rdi
    r8 = v12879;

    // 0x140a76b8e: mov rdx, r10
    rdx = v12821;

    // 0x140a76b91: xor rdx, rax
    rdx = v12953;

    // 0x140a76b98: mov rcx, rdx
    rcx = v12975;

    // 0x140a76b9f: mov rsi, rdx
    rsi = v12975;

    // 0x140a76bd9: xor r10, rax
    r10 = v13049;

    // 0x140a76be0: mov rcx, r10
    rcx = v13058;

    // 0x140a76be7: mov rsi, r10
    rsi = v13058;

    // 0x140a76c1a: mov r11, qword ptr [rbp - 0x30]
    r11 = v9534;

    // 0x140a76c1e: mov rdx, r11
    rdx = v13123;

    // 0x140a76c21: xor rdx, rax
    rdx = v13121;

    // 0x140a76c28: mov rcx, rdx
    rcx = v13134;

    // 0x140a76c2f: mov rsi, rdx
    rsi = v13134;

    // 0x140a76c40: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9650;

    // 0x140a76c66: mov rdx, r11
    rdx = v13123;

    // 0x140a76c69: xor rdx, rax
    rdx = v13199;

    // 0x140a76c70: mov rcx, rdx
    rcx = v13210;

    // 0x140a76c77: mov rsi, rdx
    rsi = v13210;

    // 0x140a76ca0: mov rax, qword ptr [rbp - 0xa8]
    rax = v2962;

    // 0x140a76ca7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4145;

    // 0x140a76cae: sub rax, rsi
    rax = t32;

    // 0x140a76cb1: add rax, qword ptr [rbp - 0xe8]
    rax = t33;

    // 0x140a76cc2: add rcx, rax
    rcx = t34;

    // 0x140a76cf4: mov rax, qword ptr [rbp - 0xf0]
    rax = v4230;

    // 0x140a76cff: add rcx, rax
    rcx = v13295;

    // 0x140a76d02: mov r13, qword ptr [rbp - 0x60]
    r13 = v2822;

    // 0x140a76d0a: mov rsi, qword ptr [rcx + rsi]
    rsi = t35;

    // 0x140a76d13: mov ecx, esi
    rcx = t36;

    // 0x140a76d15: and ecx, edi
    rcx = t37;

    // 0x140a76d17: lea eax, [rsi + 0x10]
    rax = t38;

    // 0x140a76d1a: and eax, edi
    rax = t39;

    // 0x140a76d1c: mov rdx, rsi
    rdx = v13393;

    // 0x140a76d1f: mov r9, rsi
    r9 = v13393;

    // 0x140a76d22: shr rdx, 0x19
    rdx = t40;

    // 0x140a76d26: mov esi, edx
    rsi = t41;

    // 0x140a76d28: and esi, edi
    rsi = t42;

    // 0x140a76d2c: adc edx, 0
    rdx = t43;

    // 0x140a76d2f: mov ecx, edx
    rcx = t43;

    // 0x140a76d31: shl rdx, 0x19
    rdx = t44;

    // 0x140a76d35: or rax, rdx
    rax = t45;

    // 0x140a76d38: and ecx, edi
    rcx = t46;

    // 0x140a76d3a: mov rdx, r9
    rdx = v13421;

    // 0x140a76d3d: shr rdx, 0x32
    rdx = t47;

    // 0x140a76d43: adc dx, 0
    rdx = t48;

    // 0x140a76d47: movzx ecx, dx
    rcx = t49;

    // 0x140a76d4a: shl rcx, 0x32
    rcx = t50;

    // 0x140a76d58: and rax, rdx
    rax = t51;

    // 0x140a76d5b: or rax, rcx
    rax = t52;

    // 0x140a76d65: mov rcx, r15
    rcx = v13534;

    // 0x140a76d68: sub rcx, rax
    rcx = t53;

    // 0x140a76d6b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3295;

    // 0x140a76d6f: mov r11, qword ptr [rbp - 0x158]
    r11 = v3593;

    // 0x140a76d79: add r11, rax
    r11 = t54;

    // 0x140a76d84: add r11, rcx
    r11 = v13558;

    // 0x140a76d8b: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3616;

    // 0x140a76d95: mov rcx, r9
    rcx = v13421;

    // 0x140a76d98: shr r9, 0x29
    r9 = t55;

    // 0x140a76d9c: lea rax, [rcx + 0x30]
    rax = t56;

    // 0x140a76daa: and rax, rdx
    rax = t57;

    // 0x140a76db1: adc r9d, 0
    r9 = t58;

    // 0x140a76db5: shl r9, 0x29
    r9 = t59;

    // 0x140a76dc3: mov rdi, rcx
    rdi = v13603;

    // 0x140a76dc6: mov r8, rcx
    r8 = v13603;

    // 0x140a76dc9: xor rdi, rdx
    rdi = t60;

    // 0x140a76dcc: imul rdi, rdx
    rdi = t61;

    // 0x140a76dd0: mov rcx, rdi
    rcx = v13660;

    // 0x140a76dd3: shr rcx, 0x3c
    rcx = t62;

    // 0x140a76dd7: mov rsi, rdi
    rsi = v13660;

    // 0x140a76dda: shr rsi, 0x20
    rsi = t63;

    // 0x140a76dde: shr rsi, cl
    rsi = t64;

    // 0x140a76de1: or r9, rax
    r9 = t65;

    // 0x140a76de4: xor rsi, rdi
    rsi = t66;

    // 0x140a76de7: imul rsi, rdx
    rsi = t67;

    // 0x140a76df5: mov rdx, r8
    rdx = v13651;

    // 0x140a76df8: xor rdx, rax
    rdx = t68;

    // 0x140a76dfb: imul rdx, rax
    rdx = t69;

    // 0x140a76dff: mov rcx, rdx
    rcx = v13718;

    // 0x140a76e02: shr rcx, 0x3c
    rcx = t70;

    // 0x140a76e06: mov rdi, rdx
    rdi = v13718;

    // 0x140a76e09: shr rdi, 0x20
    rdi = t71;

    // 0x140a76e0d: shr rdi, cl
    rdi = t72;

    // 0x140a76e10: xor rdi, rdx
    rdi = t73;

    // 0x140a76e13: imul rdi, rax
    rdi = t74;

    // 0x140a76e17: mov r10, r15
    r10 = v13534;

    // 0x140a76e1a: sub r10, r9
    r10 = t75;

    // 0x140a76e1d: xor rdi, rsi
    rdi = t76;

    // 0x140a76e2a: xor rdx, rdi
    rdx = t77;

    // 0x140a76e3e: mov rdi, r8
    rdi = v13651;

    // 0x140a76e41: mov r14, r8
    r14 = v13651;

    // 0x140a76e4b: xor rdi, rax
    rdi = t78;

    // 0x140a76e4e: imul rdi, rax
    rdi = t79;

    // 0x140a76e52: mov rcx, rdi
    rcx = v13812;

    // 0x140a76e55: shr rcx, 0x3c
    rcx = t80;

    // 0x140a76e59: mov r8, rdi
    r8 = v13812;

    // 0x140a76e5c: shr r8, 0x20
    r8 = t81;

    // 0x140a76e60: shr r8, cl
    r8 = t82;

    // 0x140a76e63: xor r8, rdi
    r8 = t83;

    // 0x140a76e66: imul r8, rax
    r8 = t84;

    // 0x140a76e6a: xor r8, rsi
    r8 = t85;

    // 0x140a76e77: xor rcx, r8
    rcx = t86;

    // 0x140a76e83: or rcx, rdx
    rcx = t87;

    // 0x140a76e86: sete al
    rax = t88;

    // 0x140a76e93: mov rdi, r14
    rdi = v13792;

    // 0x140a76e96: xor rdi, rdx
    rdi = t89;

    // 0x140a76e99: imul rdi, rdx
    rdi = t90;

    // 0x140a76e9d: mov rcx, rdi
    rcx = v13899;

    // 0x140a76ea0: shr rcx, 0x3c
    rcx = t91;

    // 0x140a76ea4: mov r8, rdi
    r8 = v13899;

    // 0x140a76ea7: shr r8, 0x20
    r8 = t92;

    // 0x140a76eab: shr r8, cl
    r8 = t93;

    // 0x140a76eae: xor r8, rdi
    r8 = t94;

    // 0x140a76eb1: imul r8, rdx
    r8 = t95;

    // 0x140a76eb5: xor r8, rsi
    r8 = t96;

    // 0x140a76ece: sete cl
    rcx = t97;

    // 0x140a76ed8: and ecx, eax
    rcx = t98;

    // 0x140a76ede: imul r10, rcx
    r10 = t99;

    // 0x140a76ef0: mov rdi, rdx
    rdi = v13956;

    // 0x140a76ef3: mov r8, rdx
    r8 = v13956;

    // 0x140a76f17: or rax, rcx
    rax = v14002;

    // 0x140a76f41: or rax, rcx
    rax = v14130;

    // 0x140a76f47: sub rax, r9
    rax = t100;

    // 0x140a76f4a: lea rdx, [r10 + r9]
    rdx = t101;

    // 0x140a76f4e: sub rax, r10
    rax = t102;

    // 0x140a76f55: add r15, rax
    r15 = v14162;

    // 0x140a76f71: mov r9, rbx
    r9 = v14186;

    // 0x140a76f8a: mov rdx, rbx
    rdx = v14186;

    // 0x140a76f8d: xor rdx, r13
    rdx = v14224;

    // 0x140a76f94: mov rcx, rdx
    rcx = v14235;

    // 0x140a76f9b: mov rsi, rdx
    rsi = v14235;

    // 0x140a76faf: mov r14, rbx
    r14 = v14186;

    // 0x140a76fb2: xor r14, r8
    r14 = v14264;

    // 0x140a76fb9: mov rcx, r14
    rcx = v14275;

    // 0x140a76fc0: mov r15, r14
    r15 = v14275;

    // 0x140a76fd4: mov rax, rbx
    rax = v14186;

    // 0x140a76fd7: xor rax, r11
    rax = v14304;

    // 0x140a76fde: mov rcx, rax
    rcx = v14315;

    // 0x140a76fe5: mov r12, rax
    r12 = v14315;

    // 0x140a76ff3: or r9, r10
    r9 = v14192;

    // 0x140a77014: mov rdx, rcx
    rdx = v14389;

    // 0x140a77043: mov r10, r15
    r10 = v14447;

    // 0x140a7704b: or rcx, rdx
    rcx = v14396;

    // 0x140a7705b: mov r8, rbx
    r8 = v14186;

    // 0x140a7705e: xor r8, rdx
    r8 = v14475;

    // 0x140a77065: mov rcx, r8
    rcx = v14486;

    // 0x140a7706c: mov r11, r8
    r11 = v14486;

    // 0x140a770a5: or rcx, qword ptr [rbp - 0x50]
    rcx = t103;

    // 0x140a770b0: imul r10, rcx
    r10 = t104;

    // 0x140a770b4: mov rax, qword ptr [rbp - 0xd8]
    rax = v13956;

    // 0x140a770cf: mov rdx, rdi
    rdx = v14633;

    // 0x140a770d6: or rax, rdx
    rax = v14609;

    // 0x140a770fa: or rax, rdx
    rax = v14697;

    // 0x140a770fd: mov rcx, r15
    rcx = v14447;

    // 0x140a77106: lea rdx, [r10 + r9]
    rdx = t105;

    // 0x140a7710a: sub rax, r10
    rax = t106;

    // 0x140a7710d: mov r14, qword ptr [rbp - 8]
    r14 = v13366;

    // 0x140a77115: add rcx, rax
    rcx = v14731;

    // 0x140a77118: mov r11, qword ptr [rbp - 0x60]
    r11 = v2822;

    // 0x140a77129: mov rcx, rbx
    rcx = v14186;

    // 0x140a77141: mov rsi, rcx
    rsi = v14807;

    // 0x140a77148: or rax, rsi
    rax = v14763;

    // 0x140a77166: mov r10, r8
    r10 = v14695;

    // 0x140a77169: or rax, rdi
    rax = v14876;

    // 0x140a7716c: mov rcx, r15
    rcx = v14447;

    // 0x140a77180: add rcx, rax
    rcx = v14904;

    // 0x140a7719d: mov rdi, r9
    rdi = v14759;

    // 0x140a771c4: mov rdi, rsi
    rdi = v15019;

    // 0x140a771cb: or rax, rdi
    rax = v14948;

    // 0x140a771ce: mov rdi, r9
    rdi = v14759;

    // 0x140a771d5: mov r8, rdi
    r8 = v15039;

    // 0x140a771f7: or rax, rdi
    rax = v15097;

    // 0x140a771fa: mov rdx, r15
    rdx = v14447;

    // 0x140a77207: add rdx, rax
    rdx = v15121;

    // 0x140a77226: mov rsi, r10
    rsi = v15158;

    // 0x140a77229: xor rsi, rdx
    rsi = v15160;

    // 0x140a77230: mov rcx, rsi
    rcx = v15171;

    // 0x140a77237: mov rax, rsi
    rax = v15171;

    // 0x140a7724b: mov r8, r10
    r8 = v15158;

    // 0x140a7724e: xor r8, rdi
    r8 = v15200;

    // 0x140a77255: mov rcx, r8
    rcx = v15211;

    // 0x140a7725c: mov r11, r8
    r11 = v15211;

    // 0x140a7727b: mov rcx, r15
    rcx = v14447;

    // 0x140a7727e: mov r9, qword ptr [rbp - 0x70]
    r9 = v2824;

    // 0x140a77282: sub rcx, r9
    rcx = t107;

    // 0x140a77285: sub rcx, rbx
    rcx = t108;

    // 0x140a77292: add r13, rcx
    r13 = t109;

    // 0x140a772bd: mov rdx, r10
    rdx = v15158;

    // 0x140a772c6: xor rdx, rax
    rdx = v15329;

    // 0x140a772cd: mov rcx, rdx
    rcx = v15346;

    // 0x140a772d4: mov rsi, rdx
    rsi = v15346;

    // 0x140a77318: mov rdx, r10
    rdx = v15158;

    // 0x140a7731b: xor rdx, rax
    rdx = v15438;

    // 0x140a77322: mov rcx, rdx
    rcx = v15449;

    // 0x140a77329: mov rsi, rdx
    rsi = v15449;

    // 0x140a77362: mov r9, r10
    r9 = v15158;

    // 0x140a77365: xor r9, rax
    r9 = v15522;

    // 0x140a7736c: mov rcx, r9
    rcx = v15533;

    // 0x140a77373: mov rbx, r9
    rbx = v15533;

    // 0x140a77387: mov r14, r10
    r14 = v15158;

    // 0x140a7738a: xor r14, rax
    r14 = v15562;

    // 0x140a77391: mov rcx, r14
    rcx = v15573;

    // 0x140a77398: mov r15, r14
    r15 = v15573;

    // 0x140a773ac: mov rdi, r10
    rdi = v15158;

    // 0x140a773af: xor rdi, rax
    rdi = v15602;

    // 0x140a773b6: mov rcx, rdi
    rcx = v15613;

    // 0x140a773bd: mov rdx, rdi
    rdx = v15613;

    // 0x140a773d1: mov rsi, r10
    rsi = v15158;

    // 0x140a773d4: xor rsi, r12
    rsi = v15642;

    // 0x140a773db: mov rcx, rsi
    rcx = v15653;

    // 0x140a773e2: mov rax, rsi
    rax = v15653;

    // 0x140a773f3: or r8, qword ptr [rbp - 8]
    r8 = v15682;

    // 0x140a773fb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2824;

    // 0x140a77406: sub rcx, r11
    rcx = t110;

    // 0x140a77409: add rcx, qword ptr [rbp - 0x40]
    rcx = t111;

    // 0x140a77417: add r11, rcx
    r11 = t112;

    // 0x140a7741a: imul r13, r8
    r13 = v15282;

    // 0x140a7741e: add r11, r13
    r11 = t113;

    // 0x140a7749a: mov r12, qword ptr [rbp - 0x90]
    r12 = v2794;

    // 0x140a7754d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14759;

    // 0x140a77551: mov r9, rsi
    r9 = v16210;

    // 0x140a77554: xor r9, rax
    r9 = v16208;

    // 0x140a7755b: mov rcx, r9
    rcx = v16221;

    // 0x140a77562: mov r15, r9
    r15 = v16221;

    // 0x140a77576: mov r10, rsi
    r10 = v16210;

    // 0x140a77579: xor r10, rax
    r10 = v16250;

    // 0x140a77580: mov rcx, r10
    rcx = v16261;

    // 0x140a77587: mov r8, r10
    r8 = v16261;

    // 0x140a7759b: mov r14, rsi
    r14 = v16210;

    // 0x140a7759e: xor r14, rdi
    r14 = v16290;

    // 0x140a775a5: mov rcx, r14
    rcx = v16301;

    // 0x140a775ac: mov rbx, r14
    rbx = v16301;

    // 0x140a775d1: mov r13, r11
    r13 = v16349;

    // 0x140a775e1: imul r11, qword ptr [rbp - 8]
    r11 = v16361;

    // 0x140a7764a: mov rax, qword ptr [rbp - 0x40]
    rax = v15912;

    // 0x140a77692: mov r9, rsi
    r9 = v16210;

    // 0x140a7769c: xor rsi, rax
    rsi = v16557;

    // 0x140a776a3: mov rcx, rsi
    rcx = v16572;

    // 0x140a776aa: mov rdi, rsi
    rdi = v16572;

    // 0x140a776d4: or rcx, rdx
    rcx = v16550;

    // 0x140a776e4: mov rsi, r9
    rsi = v16559;

    // 0x140a776e7: xor rsi, rdx
    rsi = v16648;

    // 0x140a776ee: mov rcx, rsi
    rcx = v16659;

    // 0x140a776f5: mov rdi, rsi
    rdi = v16659;

    // 0x140a77727: mov r10, qword ptr [rbp - 0x110]
    r10 = v2792;

    // 0x140a7772e: mov rdi, r10
    rdi = v16727;

    // 0x140a77738: xor rdi, rsi
    rdi = v16725;

    // 0x140a7773f: mov rcx, rdi
    rcx = v16742;

    // 0x140a77746: mov rdx, rdi
    rdx = v16742;

    // 0x140a7775a: mov r9, r10
    r9 = v16727;

    // 0x140a7775d: xor r9, r8
    r9 = v16771;

    // 0x140a77764: mov rcx, r9
    rcx = v16782;

    // 0x140a7776b: mov r15, r9
    r15 = v16782;

    // 0x140a7778d: mov rax, r14
    rax = v16533;

    // 0x140a77790: imul rax, r11
    rax = v16851;

    // 0x140a777ce: mov r14, r10
    r14 = v16727;

    // 0x140a777d1: mov rdx, r10
    rdx = v16727;

    // 0x140a777dd: xor rdx, rax
    rdx = v16910;

    // 0x140a777e4: mov rcx, rdx
    rcx = v16929;

    // 0x140a777eb: mov rsi, rdx
    rsi = v16929;

    // 0x140a77820: mov rdx, r10
    rdx = v16727;

    // 0x140a77823: xor rdx, rax
    rdx = v17004;

    // 0x140a7782a: mov rcx, rdx
    rcx = v17015;

    // 0x140a77831: mov rsi, rdx
    rsi = v17015;

    // 0x140a7786e: xor r14, rax
    r14 = v17101;

    // 0x140a77875: mov rcx, r14
    rcx = v17110;

    // 0x140a7787c: mov r11, r14
    r11 = v17110;

    // 0x140a77890: mov r9, qword ptr [rbp - 0x30]
    r9 = v9534;

    // 0x140a77894: xor r9, rcx
    r9 = v17139;

    // 0x140a7789f: mov rcx, r9
    rcx = v17150;

    // 0x140a778b7: mov r12, qword ptr [rbp - 0x98]
    r12 = v6055;

    // 0x140a778be: xor r12, rcx
    r12 = v17188;

    // 0x140a778cc: mov rcx, r12
    rcx = v17199;

    // 0x140a778e4: mov r13, qword ptr [rbp - 0x10]
    r13 = v12821;

    // 0x140a778e8: xor r13, rcx
    r13 = v17237;

    // 0x140a778f3: mov rcx, r13
    rcx = v17248;

    // 0x140a7790b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15158;

    // 0x140a7790f: xor rsi, rax
    rsi = v17286;

    // 0x140a77916: mov rcx, rsi
    rcx = v17297;

    // 0x140a7791d: mov r10, rsi
    r10 = v17297;

    // 0x140a77931: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3569;

    // 0x140a77938: mov rdx, rdi
    rdx = v17328;

    // 0x140a7793b: xor rdx, rax
    rdx = v17326;

    // 0x140a77942: mov rcx, rdx
    rcx = v17339;

    // 0x140a77949: mov rax, rdx
    rax = v17339;

    // 0x140a7795d: xor rdi, rcx
    rdi = v17368;

    // 0x140a77964: mov rcx, rdi
    rcx = v17377;

    // 0x140a7796b: mov rbx, rdi
    rbx = v17377;

    // 0x140a77972: shr rbx, cl
    rbx = v17392;

    // 0x140a77991: mov rcx, r11
    rcx = v17421;

    // 0x140a7799b: mov r11, qword ptr [rbp - 0x180]
    r11 = v16878;

    // 0x140a779a2: add r11, qword ptr [rbp - 8]
    r11 = v16853;

    // 0x140a779a9: mov r14, r11
    r14 = v17443;

    // 0x140a779c5: add r11, r14
    r11 = v17459;

    // 0x140a77a1f: mov rcx, r13
    rcx = v17577;

    // 0x140a77a51: mov r8, qword ptr [rbp - 0x90]
    r8 = v2794;

    // 0x140a77a58: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2822;

    // 0x140a77a77: sub r10, r15
    r10 = v17685;

    // 0x140a77aa9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15682;

    // 0x140a77aad: mov rdx, rsi
    rdx = v17638;

    // 0x140a77aba: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v13351;

    // 0x140a77ac3: mov r8, rsi
    r8 = v17638;

    // 0x140a77ad1: add r9, r11
    r9 = v17493;

    // 0x140a77b0d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3569;

    // 0x140a77b14: mov rdx, rdi
    rdx = v17848;

    // 0x140a77b17: xor rdx, rax
    rdx = v17846;

    // 0x140a77b1e: mov rcx, rdx
    rcx = v17859;

    // 0x140a77b25: mov rsi, rdx
    rsi = v17859;

    // 0x140a77b64: mov rsi, rdi
    rsi = v17848;

    // 0x140a77b67: mov r14, rdi
    r14 = v17848;

    // 0x140a77b6a: xor rsi, rdx
    rsi = v17941;

    // 0x140a77b71: mov rcx, rsi
    rcx = v17954;

    // 0x140a77b78: mov rdi, rsi
    rdi = v17954;

    // 0x140a77bae: mov rsi, r14
    rsi = v17945;

    // 0x140a77bb1: xor rsi, r13
    rsi = v18027;

    // 0x140a77bb8: mov rcx, rsi
    rcx = v18038;

    // 0x140a77bbf: mov rdi, rsi
    rdi = v18038;

    // 0x140a77bf3: mov rdx, rcx
    rdx = v18110;

    // 0x140a77bf6: mov rax, rdi
    rax = v18060;

    // 0x140a77c0d: sub rax, r15
    rax = v18150;

    // 0x140a77c10: sub rax, r12
    rax = v18158;

    // 0x140a77c13: sub rax, r10
    rax = v18166;

    // 0x140a77c2a: add r9, r10
    r9 = v18192;

    // 0x140a77c3e: mov r8, rdx
    r8 = v18117;

    // 0x140a77c48: add rax, rcx
    rax = v18210;

    // 0x140a77c60: add rax, qword ptr [rbp - 0x70]
    rax = t114;

    // 0x140a77c64: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14759;

    // 0x140a77c68: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3217;

    // 0x140a77c6f: sub r9, rdi
    r9 = v18273;

    // 0x140a77c72: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16811;

    // 0x140a77c79: or rdx, qword ptr [rbp - 0x50]
    rdx = t115;

    // 0x140a77c84: mov rcx, qword ptr [rbp - 0x158]
    rcx = v14557;

    // 0x140a77c8b: or rcx, qword ptr [rbp - 8]
    rcx = v18303;

    // 0x140a77c96: or rcx, rdx
    rcx = t116;

    // 0x140a77c99: imul rcx, r9
    rcx = t117;

    // 0x140a77c9d: sub rax, rdi
    rax = v18263;

    // 0x140a77ca0: sub rax, rcx
    rax = t118;

    // 0x140a77cad: add rdx, rax
    rdx = t119;

    // 0x140a77cb0: sub r9, rcx
    r9 = t120;

    // 0x140a77cb3: lea rax, [rcx + rdi]
    rax = v18330;

    // 0x140a77cbc: add rax, rdx
    rax = v18368;

    // 0x140a77cbf: sub r9, rdx
    r9 = v18360;

    // 0x140a77cc2: mov r13, qword ptr [rbp - 0x30]
    r13 = v17774;

    // 0x140a77cc6: or r13, r8
    r13 = v18222;

    // 0x140a77ccd: or r13, qword ptr [rbp - 0x18]
    r13 = v17741;

    // 0x140a77cd5: add r13, rax
    r13 = v18374;

    // 0x140a77ce9: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v3243;

    // 0x140a77cf0: mov rdi, r11
    rdi = v18442;

    // 0x140a77cfd: mov rax, r11
    rax = v18442;

    // 0x140a77d03: mov rcx, rax
    rcx = v18450;

    // 0x140a77d0a: add rdx, rdi
    rdx = v18457;

    // 0x140a77d0d: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3230;

    // 0x140a77d14: mov rdi, r10
    rdi = v18469;

    // 0x140a77d1b: add rdi, rdx
    rdi = v18461;

    // 0x140a77d27: mov rdx, qword ptr [rbp - 0x188]
    rdx = v14535;

    // 0x140a77d2e: or rdx, qword ptr [rbp - 0x190]
    rdx = v14389;

    // 0x140a77d35: mov al, byte ptr [rbp - 0xf0]
    rax = t121;

    // 0x140a77d3b: or al, byte ptr [rbp - 0xe0]
    rax = t122;

    // 0x140a77d41: or al, byte ptr [rbp - 0xe8]
    rax = t123;

    // 0x140a77d47: or rdx, qword ptr [rbp - 0x198]
    rdx = v14429;

    // 0x140a77d61: mov rsi, rax
    rsi = v18550;

    // 0x140a77d64: mov rbx, rax
    rbx = v18550;

    // 0x140a77d79: mov r9, rsi
    r9 = v18572;

    // 0x140a77d8a: mov rax, rsi
    rax = v18572;

    // 0x140a77d90: add rdx, r9
    rdx = v18580;

    // 0x140a77d9b: add r14, rdx
    r14 = v18593;

    // 0x140a77d9e: add rax, rcx
    rax = v18455;

    // 0x140a77dc0: mov rax, r11
    rax = v18442;

    // 0x140a77dc6: mov rcx, rax
    rcx = v18663;

    // 0x140a77dc9: add rdx, r8
    rdx = v18655;

    // 0x140a77dcc: mov rax, r10
    rax = v18469;

    // 0x140a77dd3: add rax, rdx
    rax = v18670;

    // 0x140a77dd6: mov r9, rax
    r9 = v18684;

    // 0x140a77dd9: mov rdi, rsi
    rdi = v18572;

    // 0x140a77dea: mov rax, rsi
    rax = v18572;

    // 0x140a77df0: add rdx, rdi
    rdx = v18696;

    // 0x140a77df7: add rbx, rdx
    rbx = v18709;

    // 0x140a77dfa: add rax, rcx
    rax = v18668;

    // 0x140a77e34: mov rsi, rax
    rsi = v18807;

    // 0x140a77e37: mov r9, rax
    r9 = v18807;

    // 0x140a77e3a: xor rsi, rdx
    rsi = v18809;

    // 0x140a77e41: mov rcx, rsi
    rcx = v18822;

    // 0x140a77e48: mov rax, rsi
    rax = v18822;

    // 0x140a77e5c: mov r8, r9
    r8 = v18813;

    // 0x140a77e5f: mov r11, r9
    r11 = v18813;

    // 0x140a77e62: xor r8, rdi
    r8 = v18851;

    // 0x140a77e69: mov rcx, r8
    rcx = v18864;

    // 0x140a77e70: mov r9, r8
    r9 = v18864;

    // 0x140a77e84: mov r10, r11
    r10 = v18855;

    // 0x140a77e87: mov r15, r11
    r15 = v18855;

    // 0x140a77e91: xor r10, rbx
    r10 = v18893;

    // 0x140a77e98: mov rcx, r10
    rcx = v18917;

    // 0x140a77e9f: mov r14, r10
    r14 = v18917;

    // 0x140a77eb3: xor r15, r11
    r15 = v18946;

    // 0x140a77eba: mov rcx, r15
    rcx = v18955;

    // 0x140a77ec1: mov r13, r15
    r13 = v18955;

    // 0x140a77ec8: shr r13, cl
    r13 = v18970;

    // 0x140a77f00: or rdx, rcx
    rdx = v19015;

    // 0x140a77f1a: or rax, rdx
    rax = v19049;

    // 0x140a77f4a: mov rsi, rax
    rsi = v19132;

    // 0x140a77f4d: mov rdi, rax
    rdi = v19132;

    // 0x140a77f50: xor rsi, rdx
    rsi = v19134;

    // 0x140a77f57: mov rcx, rsi
    rcx = v19147;

    // 0x140a77f5e: mov r9, rsi
    r9 = v19147;

    // 0x140a77f72: mov rbx, rdi
    rbx = v19138;

    // 0x140a77f75: mov r11, rdi
    r11 = v19138;

    // 0x140a77f78: xor rbx, rax
    rbx = v19176;

    // 0x140a77f7f: mov rcx, rbx
    rcx = v19189;

    // 0x140a77f86: mov rdi, rbx
    rdi = v19189;

    // 0x140a77f9a: mov r10, r11
    r10 = v19180;

    // 0x140a77f9d: mov r15, r11
    r15 = v19180;

    // 0x140a77fa7: xor r10, r8
    r10 = v19218;

    // 0x140a77fae: mov rcx, r10
    rcx = v19242;

    // 0x140a77fb5: mov r14, r10
    r14 = v19242;

    // 0x140a77fc9: xor r15, r11
    r15 = v19271;

    // 0x140a77fd0: mov rcx, r15
    rcx = v19280;

    // 0x140a77fd7: mov r13, r15
    r13 = v19280;

    // 0x140a78016: or rcx, rax
    rcx = v19340;

    // 0x140a78036: or rax, rcx
    rax = v19374;

    // 0x140a78047: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4705;

    // 0x140a7804e: mov r9, rsi
    r9 = v19434;

    // 0x140a78051: xor r9, rcx
    r9 = v19432;

    // 0x140a78058: mov rcx, r9
    rcx = v19445;

    // 0x140a7805f: mov rbx, r9
    rbx = v19445;

    // 0x140a78073: mov r8, rsi
    r8 = v19434;

    // 0x140a78076: xor r8, rcx
    r8 = v19474;

    // 0x140a7807d: mov rcx, r8
    rcx = v19485;

    // 0x140a78084: mov r13, r8
    r13 = v19485;

    // 0x140a78098: mov rdi, rsi
    rdi = v19434;

    // 0x140a7809b: xor rdi, r15
    rdi = v19514;

    // 0x140a780a2: mov rcx, rdi
    rcx = v19525;

    // 0x140a780a9: mov rdx, rdi
    rdx = v19525;

    // 0x140a780bd: xor rsi, r11
    rsi = v19554;

    // 0x140a780c4: mov rcx, rsi
    rcx = v19563;

    // 0x140a780cb: mov rax, rsi
    rax = v19563;

    // 0x140a78129: or rdi, rcx
    rdi = v19644;

    // 0x140a78145: or rcx, rdi
    rcx = v19678;

    // 0x140a7814b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8459;

    // 0x140a7815c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8671;

    // 0x140a78178: mov r9, rdx
    r9 = v19763;

    // 0x140a7817b: xor r9, r12
    r9 = v19765;

    // 0x140a78182: mov rcx, r9
    rcx = v19776;

    // 0x140a78189: mov rbx, r9
    rbx = v19776;

    // 0x140a7819d: mov r8, rdx
    r8 = v19763;

    // 0x140a781a0: xor r8, rcx
    r8 = v19805;

    // 0x140a781a7: mov rcx, r8
    rcx = v19816;

    // 0x140a781ae: mov r13, r8
    r13 = v19816;

    // 0x140a781c2: mov r15, rdx
    r15 = v19763;

    // 0x140a781c5: xor r15, rdi
    r15 = v19845;

    // 0x140a781cc: mov rcx, r15
    rcx = v19856;

    // 0x140a781d3: mov r10, r15
    r10 = v19856;

    // 0x140a781e7: xor rdx, rsi
    rdx = v19885;

    // 0x140a781ee: mov rcx, rdx
    rcx = v19894;

    // 0x140a781f5: mov r11, rdx
    r11 = v19894;

    // 0x140a7824c: or rcx, rax
    rcx = v19980;

    // 0x140a78268: or rax, rcx
    rax = v20014;

    // 0x140a782b4: mov rdi, rcx
    rdi = v20147;

    // 0x140a782b7: mov r15, qword ptr [rbp - 0x68]
    r15 = v18729;

    // 0x140a782bb: add rdi, r15
    rdi = v20154;

    // 0x140a782be: mov rsi, r10
    rsi = v20133;

    // 0x140a782c1: mov r12, qword ptr [rbp - 0x2a8]
    r12 = v18748;

    // 0x140a782c8: adc rsi, r12
    rsi = v20166;

    // 0x140a782cb: mov rax, qword ptr [rbp - 0x10]
    rax = v17640;

    // 0x140a782d7: mov r14, qword ptr [rbp - 0x188]
    r14 = v18617;

    // 0x140a782de: add r14, rdi
    r14 = v20184;

    // 0x140a782e1: mov rbx, qword ptr [rbp - 0x190]
    rbx = v18636;

    // 0x140a782fa: mov r8, qword ptr [rbp - 0x58]
    r8 = v15416;

    // 0x140a7830b: mov rax, rcx
    rax = v20147;

    // 0x140a78311: mov r13, rax
    r13 = v20239;

    // 0x140a7832c: sub r15, rdi
    r15 = v20156;

    // 0x140a7832f: sbb r12, rsi
    r12 = v20168;

    // 0x140a78332: add r13, r15
    r13 = v20244;

    // 0x140a78335: mov rdi, r15
    rdi = v20272;

    // 0x140a7833c: adc r9, r12
    r9 = v20264;

    // 0x140a7834b: add r14, r13
    r14 = v20332;

    // 0x140a78351: mov r15, rbx
    r15 = v20344;

    // 0x140a78354: mov rax, rcx
    rax = v20147;

    // 0x140a78364: mov rsi, rax
    rsi = v20358;

    // 0x140a7837f: add rsi, rdi
    rsi = v20363;

    // 0x140a78382: adc r11, r12
    r11 = v20383;

    // 0x140a78385: sub rsi, r13
    rsi = v20391;

    // 0x140a78388: sbb r11, r9
    r11 = v20399;

    // 0x140a783b0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2822;

    // 0x140a783c5: add r14, rsi
    r14 = v20511;

    // 0x140a783fe: mov rax, rcx
    rax = v20147;

    // 0x140a7840e: add rax, qword ptr [rbp - 0x68]
    rax = v20568;

    // 0x140a78412: adc r10, r12
    r10 = v20585;

    // 0x140a78415: sub rax, r13
    rax = v20593;

    // 0x140a78418: sbb r10, r9
    r10 = v20601;

    // 0x140a7841b: sub rax, rsi
    rax = v20609;

    // 0x140a7841e: sbb r10, r11
    r10 = v20617;

    // 0x140a7842d: add rax, r14
    rax = v20515;

    // 0x140a7843e: mov r15, qword ptr [rbp - 0x200]
    r15 = v3256;

    // 0x140a78445: mov r12, qword ptr [rbp - 0xd8]
    r12 = v13956;

    // 0x140a7844c: sub r15, r12
    r15 = v20698;

    // 0x140a7844f: mov rax, r15
    rax = v20702;

    // 0x140a78457: add r12, rax
    r12 = v20712;

    // 0x140a7845a: mov r8, qword ptr [rbp - 0x38]
    r8 = v15158;

    // 0x140a78484: mov r14, r8
    r14 = v20724;

    // 0x140a78578: sub rsi, r12
    rsi = v21177;

    // 0x140a7857b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17640;

    // 0x140a78583: add rax, rsi
    rax = v21194;

    // 0x140a78586: mov rcx, r15
    rcx = v20702;

    // 0x140a78589: sub rcx, rax
    rcx = v21206;

    // 0x140a7858c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17741;

    // 0x140a78594: mov rax, qword ptr [rbp - 0x88]
    rax = v3569;

    // 0x140a7859b: sub rax, r12
    rax = v21222;

    // 0x140a7859e: sub rax, rcx
    rax = v21224;

    // 0x140a785a1: sub rax, rsi
    rax = v21232;

    // 0x140a785a4: add rsi, r12
    rsi = v20716;

    // 0x140a785a7: add rsi, rcx
    rsi = v21218;

    // 0x140a785af: add rsi, rax
    rsi = v21264;

    // 0x140a785b9: mov rax, rdi
    rax = v21192;

    // 0x140a785bc: or rax, qword ptr [rbp - 0x98]
    rax = v18117;

    // 0x140a785c3: or rax, qword ptr [rbp - 0x50]
    rax = v13967;

    // 0x140a785c7: or rax, qword ptr [rbp - 0xf8]
    rax = t124;

    // 0x140a785ce: or rax, qword ptr [rbp - 0xa0]
    rax = t125;

    // 0x140a785d5: or rax, qword ptr [rbp - 0x30]
    rax = v21310;

    // 0x140a785d9: or rax, rdx
    rax = v21317;

    // 0x140a785e6: imul rcx, rax
    rcx = t126;

    // 0x140a785f4: add rax, rcx
    rax = t127;

    // 0x140a785f7: imul rax, qword ptr [rbp - 0x208]
    rax = t128;

    // 0x140a78610: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3323;

    // 0x140a78617: mov rax, rbx
    rax = v21364;

    // 0x140a7862e: mov rax, rbx
    rax = v21364;

    // 0x140a78631: mov rdi, rbx
    rdi = v21364;

    // 0x140a78638: add rdx, rax
    rdx = v21390;

    // 0x140a7863b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3310;

    // 0x140a78646: add r14, rdx
    r14 = v21394;

    // 0x140a78649: mov r11, qword ptr [rbp - 0x48]
    r11 = v18550;

    // 0x140a7864d: mov rsi, r11
    rsi = v21416;

    // 0x140a7865e: mov r8, rsi
    r8 = v21420;

    // 0x140a7866f: mov rax, rsi
    rax = v21420;

    // 0x140a7867c: add rdx, r8
    rdx = v21428;

    // 0x140a78683: mov rbx, r11
    rbx = v21460;

    // 0x140a7868a: add rbx, rdx
    rbx = v21452;

    // 0x140a78697: mov rax, rdi
    rax = v21388;

    // 0x140a7869d: mov r15, rax
    r15 = v21482;

    // 0x140a786a4: add rdx, r10
    rdx = v21489;

    // 0x140a786ab: add r9, rdx
    r9 = v21493;

    // 0x140a786bc: mov rax, rsi
    rax = v21420;

    // 0x140a786c2: mov rsi, rax
    rsi = v21521;

    // 0x140a786c5: add rdx, r12
    rdx = v21513;

    // 0x140a786cc: add r11, rdx
    r11 = v21528;

    // 0x140a786cf: mov rdi, rax
    rdi = v21521;

    // 0x140a786d2: add rdi, r15
    rdi = v21487;

    // 0x140a786d5: mov r8, r11
    r8 = v21540;

    // 0x140a786db: mov r13, qword ptr [rbp - 0x128]
    r13 = v15141;

    // 0x140a786e2: add rdi, r13
    rdi = v21568;

    // 0x140a786f3: mov rax, r13
    rax = v21568;

    // 0x140a78707: add rdx, r12
    rdx = v21597;

    // 0x140a7870a: mov r13, qword ptr [rbp - 0x10]
    r13 = v17640;

    // 0x140a78716: sub rsi, rdi
    rsi = v21526;

    // 0x140a78719: sbb r11, r8
    r11 = v21540;

    // 0x140a7871c: add r15, rsi
    r15 = v21619;

    // 0x140a78722: add r15, rax
    r15 = v21590;

    // 0x140a78728: mov rax, qword ptr [rbp - 0x58]
    rax = v20228;

    // 0x140a78734: sub rsi, r15
    rsi = v21619;

    // 0x140a78737: sbb r11, r9
    r11 = v21627;

    // 0x140a7873a: mov rax, qword ptr [rbp - 0x140]
    rax = v3323;

    // 0x140a7874e: add rdx, r10
    rdx = v21489;

    // 0x140a78751: mov r12, qword ptr [rbp - 0x148]
    r12 = v3310;

    // 0x140a7875c: add r12, rdx
    r12 = v21702;

    // 0x140a7875f: mov r10, qword ptr [rbp - 0x90]
    r10 = v20489;

    // 0x140a78766: mov rdx, r10
    rdx = v21724;

    // 0x140a78771: add rax, rsi
    rax = v21677;

    // 0x140a78777: sub rax, r10
    rax = v21736;

    // 0x140a7877a: sbb r12, rdx
    r12 = v21744;

    // 0x140a7877d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v20551;

    // 0x140a78789: add rdi, qword ptr [rbp - 0x88]
    rdi = v21368;

    // 0x140a78793: add rdi, qword ptr [rbp - 0x200]
    rdi = v21436;

    // 0x140a7879d: add rdi, r15
    rdi = v21673;

    // 0x140a787a3: add rdi, r10
    rdi = v21732;

    // 0x140a787a9: add rdi, rax
    rdi = v21774;

    // 0x140a787bd: mov al, byte ptr [rbp - 0xe8]
    rax = t129;

    // 0x140a787c3: or al, byte ptr [rbp - 0xf0]
    rax = t130;

    // 0x140a787c9: or al, byte ptr [rbp - 0xe0]
    rax = t131;

    // 0x140a787fb: mov r15, qword ptr [rbp - 0x2b0]
    r15 = v13651;

    // 0x140a78802: imul r12, r15
    r12 = t132;

    // 0x140a78809: mov rax, qword ptr [rbp - 0x110]
    rax = v2792;

    // 0x140a78810: lea rbx, [r12 + rax]
    rbx = v21936;

    // 0x140a7881f: sub r12, rdx
    r12 = v21936;

    // 0x140a78822: mov rax, qword ptr [rbp - 0x38]
    rax = v15158;

    // 0x140a78826: add rax, r12
    rax = v21966;

    // 0x140a7882d: mov r13, rax
    r13 = v21984;

    // 0x140a78834: sub rbx, rdx
    rbx = v21949;

    // 0x140a78837: sub rbx, rax
    rbx = v22001;

    // 0x140a7883a: mov r14, qword ptr [rbp - 0x378]
    r14 = v5080;

    // 0x140a78874: mov edx, 0xffff
    rdx = 0xffff;

    // 0x140a78886: mov r8, r14
    r8 = v22086;

    // 0x140a78889: xor r8, rdi
    r8 = v22093;

    // 0x140a78890: mov rcx, r8
    rcx = v22104;

    // 0x140a78897: mov rsi, r8
    rsi = v22104;

    // 0x140a788ab: mov r10, r14
    r10 = v22086;

    // 0x140a788ae: xor r10, r9
    r10 = v22133;

    // 0x140a788b5: mov rcx, r10
    rcx = v22144;

    // 0x140a788bc: mov r11, r10
    r11 = v22144;

    // 0x140a788ee: mov r9, r14
    r9 = v22086;

    // 0x140a788f1: xor r9, rdi
    r9 = v22211;

    // 0x140a788f8: mov rcx, r9
    rcx = v22222;

    // 0x140a788ff: mov r10, r9
    r10 = v22222;

    // 0x140a78920: or rdi, r8
    rdi = v22204;

    // 0x140a7892d: xor r14, r8
    r14 = v22285;

    // 0x140a78934: mov rcx, r14
    rcx = v22294;

    // 0x140a7893b: mov r9, r14
    r9 = v22294;

    // 0x140a7895c: movabs r9, 0x48a9de601c106829
    r9 = 0x48a9de601c106829;

    // 0x140a78966: imul r15, r9
    r15 = t133;

    // 0x140a7897d: sub r12, r13
    r12 = v21966;

    // 0x140a78980: sub r12, rbx
    r12 = v22382;

    // 0x140a7898a: or rcx, rdi
    rcx = v22278;

    // 0x140a78991: mov r10, qword ptr [rbp - 0x300]
    r10 = v8739;

    // 0x140a789a3: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8920;

    // 0x140a789b5: mov r13d, 0x7ff
    r13 = 0x7ff;

    // 0x140a789be: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9161;

    // 0x140a789e1: mov r11, r10
    r11 = v22487;

    // 0x140a789e4: mov rax, r10
    rax = v22487;

    // 0x140a789e7: xor r11, rdi
    r11 = v22494;

    // 0x140a789ee: mov rcx, r11
    rcx = v22507;

    // 0x140a789f5: mov r10, r11
    r10 = v22507;

    // 0x140a78a10: mov rbx, rax
    rbx = v22498;

    // 0x140a78a13: xor rbx, r11
    rbx = v22547;

    // 0x140a78a1a: mov rcx, rbx
    rcx = v22558;

    // 0x140a78a21: mov rdi, rbx
    rdi = v22558;

    // 0x140a78a3f: mov r14, rax
    r14 = v22498;

    // 0x140a78a42: xor r14, rbx
    r14 = v22605;

    // 0x140a78a49: mov rcx, r14
    rcx = v22616;

    // 0x140a78a50: mov r11, r14
    r11 = v22616;

    // 0x140a78a7b: xor rax, r10
    rax = v22672;

    // 0x140a78a82: mov rcx, rax
    rcx = v22681;

    // 0x140a78a89: mov rbx, rax
    rbx = v22681;

    // 0x140a78aa0: or rcx, r15
    rcx = v22647;

    // 0x140a78aba: or rdi, rcx
    rdi = v22719;

    // 0x140a78ac0: mov rax, qword ptr [rbp - 0x380]
    rax = v5498;

    // 0x140a78aea: mov esi, 0x3fff
    rsi = 0x3fff;

    // 0x140a78afd: mov r11, rax
    r11 = v22827;

    // 0x140a78b00: xor r11, r10
    r11 = v22834;

    // 0x140a78b07: mov rcx, r11
    rcx = v22845;

    // 0x140a78b0e: mov rdi, r11
    rdi = v22845;

    // 0x140a78b22: mov r15, rax
    r15 = v22827;

    // 0x140a78b25: xor r15, r14
    r15 = v22874;

    // 0x140a78b2c: mov rcx, r15
    rcx = v22885;

    // 0x140a78b33: mov r12, r15
    r12 = v22885;

    // 0x140a78b65: mov r14, rax
    r14 = v22827;

    // 0x140a78b68: xor r14, r10
    r14 = v22952;

    // 0x140a78b6f: mov rcx, r14
    rcx = v22963;

    // 0x140a78b76: mov r15, r14
    r15 = v22963;

    // 0x140a78b97: or r10, r11
    r10 = v22945;

    // 0x140a78ba4: xor rax, r11
    rax = v23026;

    // 0x140a78bab: mov rcx, rax
    rcx = v23035;

    // 0x140a78bb2: mov r14, rax
    r14 = v23035;

    // 0x140a78bd8: or rcx, r10
    rcx = v23019;

    // 0x140a78bdf: mov rax, qword ptr [rbp - 0x2d8]
    rax = v11405;

    // 0x140a78bef: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v11608;

    // 0x140a78bfd: mov rcx, rax
    rcx = v23148;

    // 0x140a78c00: mov rax, qword ptr [rbp - 0x328]
    rax = v8315;

    // 0x140a78c19: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8459;

    // 0x140a78c25: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8671;

    // 0x140a78c3f: mov r11, rax
    r11 = v23232;

    // 0x140a78c42: xor r11, r10
    r11 = v23239;

    // 0x140a78c49: mov rcx, r11
    rcx = v23250;

    // 0x140a78c50: mov rdi, r11
    rdi = v23250;

    // 0x140a78c64: mov r15, rax
    r15 = v23232;

    // 0x140a78c67: xor r15, r14
    r15 = v23279;

    // 0x140a78c6e: mov rcx, r15
    rcx = v23290;

    // 0x140a78c75: mov r12, r15
    r12 = v23290;

    // 0x140a78c8d: xor r12, rdi
    r12 = 0x3758dc0e6ecbcf1b;

    // 0x140a78ca7: mov r14, rax
    r14 = v23232;

    // 0x140a78caa: xor r14, r10
    r14 = v23357;

    // 0x140a78cb1: mov rcx, r14
    rcx = v23368;

    // 0x140a78cb8: mov r15, r14
    r15 = v23368;

    // 0x140a78cd9: or r10, r11
    r10 = v23350;

    // 0x140a78ce6: xor rax, r11
    rax = v23431;

    // 0x140a78ced: mov rcx, rax
    rcx = v23440;

    // 0x140a78cf4: mov r14, rax
    r14 = v23440;

    // 0x140a78d19: or r8b, bl
    r8 = 0x8a9d956b5bb18d07;

    // 0x140a78d1c: or rcx, r10
    rcx = v23424;

    // 0x140a78d1f: sete bl
    rbx = 0x27dc012772718801;

    // 0x140a78d22: mov rax, qword ptr [rbp - 0x2c0]
    rax = v12251;

    // 0x140a78d32: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v12457;

    // 0x140a78d3e: or al, cl
    rax = 0x0;

    // 0x140a78d40: movzx edi, al
    rdi = 0x0;

    // 0x140a78d43: movabs r14, 0x51139b6b6ec5ae4f
    r14 = 0x51139b6b6ec5ae4f;

    // 0x140a78d4d: mov r10, rdi
    r10 = v23559;

    // 0x140a78d50: xor r10, r14
    r10 = v23561;

    // 0x140a78d53: imul r10, r14
    r10 = 0x7fbda7ba0457c61;

    // 0x140a78d57: mov rcx, r10
    rcx = v23572;

    // 0x140a78d5a: shr rcx, 0x3c
    rcx = 0x0;

    // 0x140a78d5e: mov r11, r10
    r11 = v23572;

    // 0x140a78d65: shr r11, cl
    r11 = v23587;

    // 0x140a78d68: xor r11, r10
    r11 = 0x7fbda7ba7bea61a;

    // 0x140a78d6b: movabs r15, 0x596273a3b3476b23
    r15 = 0x596273a3b3476b23;

    // 0x14041c6e0: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14041c6e5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t134;
    *(uint8_t*)0x7fff001fee4e = t135;
    *(uint8_t*)0x7fff001fee4d = t136;
    *(uint8_t*)0x7fff001fee4c = t137;
    *(uint8_t*)0x7fff001fee4b = t138;
    *(uint8_t*)0x7fff001fee4a = t139;
    *(uint8_t*)0x7fff001fee49 = t140;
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
    *(uint8_t*)0x7fff001fee77 = t141;
    *(uint8_t*)0x7fff001fee76 = t142;
    *(uint8_t*)0x7fff001fee75 = t143;
    *(uint8_t*)0x7fff001fee74 = t144;
    *(uint8_t*)0x7fff001fee73 = t145;
    *(uint8_t*)0x7fff001fee72 = t146;
    *(uint8_t*)0x7fff001fee71 = t147;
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
    *(uint8_t*)0x7fff001fee97 = t148;
    *(uint8_t*)0x7fff001fee96 = t149;
    *(uint8_t*)0x7fff001fee95 = t150;
    *(uint8_t*)0x7fff001fee94 = t151;
    *(uint8_t*)0x7fff001fee93 = t152;
    *(uint8_t*)0x7fff001fee92 = t153;
    *(uint8_t*)0x7fff001fee91 = t154;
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
    *(uint8_t*)0x7fff001feecf = t155;
    *(uint8_t*)0x7fff001feece = t156;
    *(uint8_t*)0x7fff001feecd = t157;
    *(uint8_t*)0x7fff001feecc = t158;
    *(uint8_t*)0x7fff001feecb = t159;
    *(uint8_t*)0x7fff001feeca = t160;
    *(uint8_t*)0x7fff001feec9 = t161;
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
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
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
    *(uint8_t*)0x7fff001fef2f = t169;
    *(uint8_t*)0x7fff001fef2e = t170;
    *(uint8_t*)0x7fff001fef2d = t171;
    *(uint8_t*)0x7fff001fef2c = t172;
    *(uint8_t*)0x7fff001fef2b = t173;
    *(uint8_t*)0x7fff001fef2a = t174;
    *(uint8_t*)0x7fff001fef29 = t175;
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
    *(uint8_t*)0x7fff001fef3f = t176;
    *(uint8_t*)0x7fff001fef3e = t177;
    *(uint8_t*)0x7fff001fef3d = t178;
    *(uint8_t*)0x7fff001fef3c = t179;
    *(uint8_t*)0x7fff001fef3b = t180;
    *(uint8_t*)0x7fff001fef3a = t181;
    *(uint8_t*)0x7fff001fef39 = t182;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t183;
    *(uint8_t*)0x7fff001fef46 = t184;
    *(uint8_t*)0x7fff001fef45 = t185;
    *(uint8_t*)0x7fff001fef44 = t186;
    *(uint8_t*)0x7fff001fef43 = t187;
    *(uint8_t*)0x7fff001fef42 = t188;
    *(uint8_t*)0x7fff001fef41 = t189;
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
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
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
    *(uint8_t*)0x7fff001fef97 = t197;
    *(uint8_t*)0x7fff001fef96 = t198;
    *(uint8_t*)0x7fff001fef95 = t199;
    *(uint8_t*)0x7fff001fef94 = t200;
    *(uint8_t*)0x7fff001fef93 = t201;
    *(uint8_t*)0x7fff001fef92 = t202;
    *(uint8_t*)0x7fff001fef91 = t203;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t204;
    *(uint8_t*)0x7fff001fef9e = t205;
    *(uint8_t*)0x7fff001fef9d = t206;
    *(uint8_t*)0x7fff001fef9c = t207;
    *(uint8_t*)0x7fff001fef9b = t208;
    *(uint8_t*)0x7fff001fef9a = t209;
    *(uint8_t*)0x7fff001fef99 = t210;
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
    *(uint8_t*)0x7fff001fefb7 = t211;
    *(uint8_t*)0x7fff001fefb6 = t212;
    *(uint8_t*)0x7fff001fefb5 = t213;
    *(uint8_t*)0x7fff001fefb4 = t214;
    *(uint8_t*)0x7fff001fefb3 = t215;
    *(uint8_t*)0x7fff001fefb2 = t216;
    *(uint8_t*)0x7fff001fefb1 = t217;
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

    // 0x14041c6ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f45315: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x6e;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0x2c;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0x7f;
    *(uint8_t*)0x7fff001fee42 = 0x91;
    *(uint8_t*)0x7fff001fee41 = 0x19;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f45326: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x19;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0x16;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0xe1;
    *(uint8_t*)0x7fff001fefda = 0x44;
    *(uint8_t*)0x7fff001fefd9 = 0x29;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a75045: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a7507a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xad5fb52fa4502086;

    // 0x140a75089: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t218;
    *(uint8_t*)0x7fff001fedc6 = t219;
    *(uint8_t*)0x7fff001fedc5 = t220;
    *(uint8_t*)0x7fff001fedc4 = t221;
    *(uint8_t*)0x7fff001fedc3 = t222;
    *(uint8_t*)0x7fff001fedc2 = t223;
    *(uint8_t*)0x7fff001fedc1 = t224;
    *(uint64_t*)0x7fff001fedc0 = v2824;

    // 0x140a750c4: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x140a75135: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t225;
    *(uint8_t*)0x7fff001fed8e = t226;
    *(uint8_t*)0x7fff001fed8d = t227;
    *(uint8_t*)0x7fff001fed8c = t228;
    *(uint8_t*)0x7fff001fed8b = t229;
    *(uint8_t*)0x7fff001fed8a = t230;
    *(uint8_t*)0x7fff001fed89 = t231;
    *(uint64_t*)0x7fff001fed88 = v2962;

    // 0x140a75175: cmp r10, rcx
    *(bytes<0>*)<sym> = t232;

    // 0x140a7517b: add edx, r11d
    *(bytes<0>*)<sym> = t233;

    // 0x140a7517e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t234;

    // 0x140a75181: adc edx, ebx
    *(bytes<0>*)<sym> = t235;

    // 0x140a75183: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75188: add edx, 0x63f291
    *(bytes<0>*)<sym> = t236;

    // 0x140a75195: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v2673;

    // 0x140a751a0: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x6e;
    *(uint8_t*)0x7fff001feb9e = 0xe;
    *(uint8_t*)0x7fff001feb9d = 0x2c;
    *(uint8_t*)0x7fff001feb9c = 0x39;
    *(uint8_t*)0x7fff001feb9b = 0x7f;
    *(uint8_t*)0x7fff001feb9a = 0x91;
    *(uint8_t*)0x7fff001feb99 = 0x19;
    *(uint64_t*)0x7fff001feb98 = v3204;

    // 0x140a751ac: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t237;
    *(uint8_t*)0x7fff001fed3e = t238;
    *(uint8_t*)0x7fff001fed3d = t239;
    *(uint8_t*)0x7fff001fed3c = t240;
    *(uint8_t*)0x7fff001fed3b = t241;
    *(uint8_t*)0x7fff001fed3a = t242;
    *(uint8_t*)0x7fff001fed39 = t243;
    *(uint64_t*)0x7fff001fed38 = v3217;

    // 0x140a751b8: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v3230;

    // 0x140a751c4: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v3243;

    // 0x140a751d0: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t244;
    *(uint8_t*)0x7fff001fec36 = t245;
    *(uint8_t*)0x7fff001fec35 = t246;
    *(uint8_t*)0x7fff001fec34 = t247;
    *(uint8_t*)0x7fff001fec33 = t248;
    *(uint8_t*)0x7fff001fec32 = t249;
    *(uint8_t*)0x7fff001fec31 = t250;
    *(uint64_t*)0x7fff001fec30 = v3256;

    // 0x140a751dc: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3269;

    // 0x140a751e8: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t251;
    *(uint8_t*)0x7fff001fec2e = t252;
    *(uint8_t*)0x7fff001fec2d = t253;
    *(uint8_t*)0x7fff001fec2c = t254;
    *(uint8_t*)0x7fff001fec2b = t255;
    *(uint8_t*)0x7fff001fec2a = t256;
    *(uint8_t*)0x7fff001fec29 = t257;
    *(uint64_t*)0x7fff001fec28 = v3282;

    // 0x140a751ff: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x1;
    *(uint8_t*)0x7fff001feb93 = 0x40;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x3d;
    *(uint64_t*)0x7fff001feb90 = v3297;

    // 0x140a7520e: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3310;

    // 0x140a7521d: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3323;

    // 0x140a7522c: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3336;

    // 0x140a7523b: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v3349;

    // 0x140a7524a: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = t258;
    *(uint8_t*)0x7fff001fea7e = t259;
    *(uint8_t*)0x7fff001fea7d = t260;
    *(uint8_t*)0x7fff001fea7c = t261;
    *(uint8_t*)0x7fff001fea7b = t262;
    *(uint8_t*)0x7fff001fea7a = t263;
    *(uint8_t*)0x7fff001fea79 = t264;
    *(uint64_t*)0x7fff001fea78 = v3362;

    // 0x140a75259: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v3375;

    // 0x140a75268: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v3388;

    // 0x140a75277: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t265;
    *(uint8_t*)0x7fff001fecc6 = t266;
    *(uint8_t*)0x7fff001fecc5 = t267;
    *(uint8_t*)0x7fff001fecc4 = t268;
    *(uint8_t*)0x7fff001fecc3 = t269;
    *(uint8_t*)0x7fff001fecc2 = t270;
    *(uint8_t*)0x7fff001fecc1 = t271;
    *(uint64_t*)0x7fff001fecc0 = v3401;

    // 0x140a75288: mov qword ptr [rax + r9], rdx
    *(uint8_t*)0x1f = t272;
    *(uint8_t*)0x1e = t273;
    *(uint8_t*)0x1d = t274;
    *(uint8_t*)0x1c = t275;
    *(uint8_t*)0x1b = t276;
    *(uint8_t*)0x1a = t277;
    *(uint8_t*)0x19 = t278;
    *(uint64_t*)0x18 = v3186;

    // 0x140a7528f: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3295;

    // 0x140a75296: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3440;

    // 0x140a752f6: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3554;

    // 0x140a7530b: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3569;

    // 0x140a7532f: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3593;

    // 0x140a75343: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v3616;

    // 0x140a753a1: cmp r10, r9
    *(bytes<0>*)<sym> = 0xfffffeeabba68be2;

    // 0x140a753c0: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffffffdff75f7ffc;

    // 0x140a753ca: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x1154459741e;

    // 0x140a753e8: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x37 = 0x3c;
    *(uint8_t*)0x36 = 0xd3;
    *(uint8_t*)0x35 = 0x91;
    *(uint8_t*)0x34 = 0x2d;
    *(uint8_t*)0x33 = 0x58;
    *(uint8_t*)0x32 = 0xab;
    *(uint8_t*)0x31 = 0x3d;
    *(uint64_t*)0x30 = v3820;

    // 0x140a7545c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x2f = t279;
    *(uint8_t*)0x2e = t280;
    *(uint8_t*)0x2d = t281;
    *(uint8_t*)0x2c = t282;
    *(uint8_t*)0x2b = t283;
    *(uint8_t*)0x2a = t284;
    *(uint8_t*)0x29 = t285;
    *(uint64_t*)0x28 = v3931;

    // 0x140a754d8: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x140a75511: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x138;

    // 0x140a7552b: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4145;

    // 0x140a7553c: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x140a75546: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4176;

    // 0x140a75571: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t286;
    *(uint8_t*)0x7fff001fed46 = t287;
    *(uint8_t*)0x7fff001fed45 = t288;
    *(uint8_t*)0x7fff001fed44 = t289;
    *(uint8_t*)0x7fff001fed43 = t290;
    *(uint8_t*)0x7fff001fed42 = t291;
    *(uint8_t*)0x7fff001fed41 = t292;
    *(uint64_t*)0x7fff001fed40 = v4230;

    // 0x140a755a1: mov dword ptr [rbp - 0x80], r12d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140a755b1: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4273;

    // 0x140a755c1: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a755d3: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75603: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75622: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4375;

    // 0x140a75632: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75640: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75646: cmp al, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75692: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4705;

    // 0x140a756a8: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4677;

    // 0x140a756b3: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140a756b9: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a756bf: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a756d6: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x140a7570e: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75716: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7571e: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75738: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7574e: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140a7577b: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v5080;

    // 0x140a757bb: mov byte ptr [rbp - 0x24], cl
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x140a757be: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a757c3: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a757d5: mov dword ptr [rbp - 0x118], r8d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140a75804: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7581c: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75829: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7582f: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75847: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140a75875: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v5498;

    // 0x140a75893: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140a758b4: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140a758bd: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v5168;

    // 0x140a758ce: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v5631;

    // 0x140a758d7: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5148;

    // 0x140a758e2: mov byte ptr [rbp - 0x25], dil
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x140a758e6: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a758f0: mov dword ptr [rbp - 0x40], r15d
    *(uint32_t*)0x7fff001fedf0 = 0xe1442900;

    // 0x140a758f4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7590a: mov dword ptr [rbp - 0x120], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140a75942: mov dword ptr [rbp - 0x168], eax
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x140a7594f: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75961: cmp r12b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7596f: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75983: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7599d: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140a75a1f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75a26: mov byte ptr [rbp - 0x21], r11b
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x140a75a37: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v6055;

    // 0x140a75a60: mov qword ptr [rbp - 0x1d8], r15
    *(uint64_t*)0x7fff001fec58 = v6111;

    // 0x140a75a71: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75a78: mov byte ptr [rbp - 0x22], r14b
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x140a75ab8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75abe: mov byte ptr [rbp - 0x20], cl
    *(uint8_t*)0x7fff001fee10 = 0x0;

    // 0x140a75b09: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75b13: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75b46: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75b64: cmp r13b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75b72: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75b79: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75ba1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6667;

    // 0x140a75bba: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6698;

    // 0x140a75be4: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v6761;

    // 0x140a75bf5: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6783;

    // 0x140a75c09: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6326;

    // 0x140a75c11: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6825;

    // 0x140a75c26: mov dword ptr [rbp - 0x27c], edi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x140a75c2c: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75c33: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75c4a: mov dword ptr [rbp - 0x278], r10d
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x140a75c75: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6972;

    // 0x140a75c8a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7001;

    // 0x140a75ca6: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75cb1: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75cbb: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75ccf: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75ce9: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x140a75d40: mov dword ptr [rbp - 0x1a0], r11d
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140a75d47: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75d4e: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75d66: mov dword ptr [rbp - 0x25c], r10d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x140a75da0: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75dab: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75db5: cmp r15b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75dc6: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75de0: mov dword ptr [rbp - 0x258], ecx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x140a75e35: mov dword ptr [rbp - 0xb4], r11d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x140a75e3c: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75e43: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75e5b: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140a75e95: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75ea0: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75eaa: cmp r15b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75ebe: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75ed8: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x140a75f0b: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v7989;

    // 0x140a75f12: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75f1a: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75f3d: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v8059;

    // 0x140a75f6b: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75f73: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75f7b: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75f8e: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a75fae: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v8247;

    // 0x140a75feb: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v8315;

    // 0x140a7602a: mov byte ptr [rbp - 0x1f], sil
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x140a7602e: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76034: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76046: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8459;

    // 0x140a76079: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76091: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7609e: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a760a4: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a760ba: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8671;

    // 0x140a760f6: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v8739;

    // 0x140a7613e: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140a7614c: mov byte ptr [rbp - 0x23], dl
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x140a7614f: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76155: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7616a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8920;

    // 0x140a761a5: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140a761ae: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a761d0: cmp r12b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a761e2: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a761e8: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76202: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9161;

    // 0x140a76243: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v9247;

    // 0x140a7624a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76252: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7626d: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v9315;

    // 0x140a7629a: cmp cl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a762a2: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a762aa: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a762bf: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a762d6: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v9503;

    // 0x140a76304: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9534;

    // 0x140a76350: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v9650;

    // 0x140a76361: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a763ae: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a763b6: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a763e2: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76400: cmp r10b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7640e: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76414: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7646d: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v10103;

    // 0x140a7647e: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v10125;

    // 0x140a7649d: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x140a764a3: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a764a8: cmp dl, byte ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a764c3: mov dword ptr [rbp - 0x264], r9d
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x140a764e6: mov qword ptr [rbp - 0x1f0], r15
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v10290;

    // 0x140a76506: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76516: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76527: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76539: cmp cl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76554: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140a76593: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140a76599: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a765a1: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a765c5: mov dword ptr [rbp - 0x270], edx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x140a765da: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a765f7: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76601: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76607: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76623: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x140a76679: mov dword ptr [rbp - 0x254], edi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x140a7667f: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76685: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a766a4: mov dword ptr [rbp - 0x250], esi
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x140a766c8: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a766db: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a766e6: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a766f9: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7670f: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x140a7675f: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v11330;

    // 0x140a76766: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7676f: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76791: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v11405;

    // 0x140a767bb: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a767ca: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a767d5: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a767e8: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a767fe: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v11608;

    // 0x140a76877: mov qword ptr [rbp - 0x2f8], rdi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11770;

    // 0x140a7687e: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76884: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a768a6: mov qword ptr [rbp - 0x2f0], r8
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v11837;

    // 0x140a768cc: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a768f4: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76902: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76908: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7691e: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v12044;

    // 0x140a76986: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v12186;

    // 0x140a7698d: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76993: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a769b2: mov qword ptr [rbp - 0x2c0], r8
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12251;

    // 0x140a769d2: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a769ea: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a769f4: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a769fa: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76a1d: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v12457;

    // 0x140a76a5d: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12538;

    // 0x140a76a64: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76a69: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76a9e: mov qword ptr [rbp - 0x330], rsi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v12617;

    // 0x140a76abd: cmp dl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76ac5: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76acd: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76adc: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76b04: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v12801;

    // 0x140a76b77: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76b7d: mov byte ptr [rbp - 0x1d], bl
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x140a76b8a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v12821;

    // 0x140a76bb3: mov qword ptr [rbp - 0x1d0], r9
    *(uint64_t*)0x7fff001fec60 = v12915;

    // 0x140a76bc4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76bcb: mov byte ptr [rbp - 0x1c], r8b
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x140a76c05: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76c0c: mov byte ptr [rbp - 0x1a], r9b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x140a76c51: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76c58: mov byte ptr [rbp - 0x1e], r10b
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x140a76c95: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76c9c: mov byte ptr [rbp - 0x1b], dil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x140a76ce6: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v13351;

    // 0x140a76d13: mov ecx, esi
    *(bytes<0>*)<sym> = t293;

    // 0x140a76d15: and ecx, edi
    *(bytes<0>*)<sym> = t294;

    // 0x140a76d17: lea eax, [rsi + 0x10]
    *(bytes<0>*)<sym> = t295;

    // 0x140a76d1a: and eax, edi
    *(bytes<0>*)<sym> = t296;

    // 0x140a76d26: mov esi, edx
    *(bytes<0>*)<sym> = t297;

    // 0x140a76d28: and esi, edi
    *(bytes<0>*)<sym> = t298;

    // 0x140a76d2a: cmp eax, ecx
    *(bytes<0>*)<sym> = t299;

    // 0x140a76d2c: adc edx, 0
    *(bytes<0>*)<sym> = t300;

    // 0x140a76d38: and ecx, edi
    *(bytes<0>*)<sym> = t301;

    // 0x140a76d41: cmp ecx, esi
    *(bytes<0>*)<sym> = t302;

    // 0x140a76d47: movzx ecx, dx
    *(bytes<0>*)<sym> = t303;
    *(bytes<0>*)<sym> = t304;

    // 0x140a76d80: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v13366;

    // 0x140a76dad: cmp rax, 0x30
    *(bytes<0>*)<sym> = t305;

    // 0x140a76db1: adc r9d, 0
    *(bytes<0>*)<sym> = t306;

    // 0x140a76e44: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = v1663;
    *(uint8_t*)0x7fff001feb86 = v1661;
    *(uint8_t*)0x7fff001feb85 = v1659;
    *(uint8_t*)0x7fff001feb84 = v1657;
    *(uint8_t*)0x7fff001feb83 = v1655;
    *(uint8_t*)0x7fff001feb82 = v1653;
    *(uint8_t*)0x7fff001feb81 = v1651;
    *(uint64_t*)0x7fff001feb80 = v13651;

    // 0x140a76ec2: cmp r8, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x140a76ed8: and ecx, eax
    *(bytes<0>*)<sym> = t308;

    // 0x140a76eda: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t309;
    *(uint8_t*)0x7fff001fede6 = t310;
    *(uint8_t*)0x7fff001fede5 = t311;
    *(uint8_t*)0x7fff001fede4 = t312;
    *(uint8_t*)0x7fff001fede3 = t313;
    *(uint8_t*)0x7fff001fede2 = t314;
    *(uint8_t*)0x7fff001fede1 = t315;
    *(uint64_t*)0x7fff001fede0 = v13967;

    // 0x140a76ef6: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v13956;

    // 0x140a76f0a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x140a76f20: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v14083;

    // 0x140a76f24: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a76f78: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77017: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v14389;

    // 0x140a77035: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14429;

    // 0x140a7708d: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v14535;

    // 0x140a7709e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14557;

    // 0x140a770a9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t316;
    *(uint8_t*)0x7fff001fece6 = t317;
    *(uint8_t*)0x7fff001fece5 = t318;
    *(uint8_t*)0x7fff001fece4 = t319;
    *(uint8_t*)0x7fff001fece3 = t320;
    *(uint8_t*)0x7fff001fece2 = t321;
    *(uint8_t*)0x7fff001fece1 = t322;
    *(uint64_t*)0x7fff001fece0 = v14575;

    // 0x140a770c7: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a770db: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7712c: mov qword ptr [rbp - 0x308], rbx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v14186;

    // 0x140a77139: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77151: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77191: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x140a771a0: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14759;

    // 0x140a771aa: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v14968;

    // 0x140a771b3: mov dword ptr [rbp - 0x1f8], esi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x140a771bb: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a771d8: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v15039;

    // 0x140a771e1: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7720d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15141;

    // 0x140a77277: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v15242;

    // 0x140a772b0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a772c3: mov byte ptr [rbp - 0x19], bl
    *(uint8_t*)0x7fff001fee17 = 0x1;

    // 0x140a772e8: mov qword ptr [rbp - 0x1b0], r11
    *(uint64_t*)0x7fff001fec80 = v15308;

    // 0x140a772f9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77304: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15416;

    // 0x140a7734a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77351: mov dword ptr [rbp - 0x248], r11d
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x1;
    *(uint32_t*)0x7fff001febe8 = 0x1;

    // 0x140a773ef: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v15682;

    // 0x140a773f7: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v15700;

    // 0x140a77493: mov qword ptr [rbp - 0x348], r11
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v15865;

    // 0x140a774a9: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0xc1;
    *(uint8_t*)0x7fff001feaf2 = 0xe6;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v15884;

    // 0x140a774bb: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v15912;

    // 0x140a774f7: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v15158;

    // 0x140a774fe: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xa;

    // 0x140a77510: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77520: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7761b: mov qword ptr [rbp - 0x318], r11
    *(uint8_t*)0x7fff001feb1f = 0xa1;
    *(uint8_t*)0x7fff001feb1e = 0x5c;
    *(uint8_t*)0x7fff001feb1d = 0xa0;
    *(uint8_t*)0x7fff001feb1c = 0x7d;
    *(uint8_t*)0x7fff001feb1b = 0x42;
    *(uint8_t*)0x7fff001feb1a = 0xb0;
    *(uint8_t*)0x7fff001feb19 = 0x64;
    *(uint64_t*)0x7fff001feb18 = v16418;

    // 0x140a77644: mov dword ptr [rbp - 0x244], ecx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint32_t*)0x7fff001febec = 0x1;

    // 0x140a77651: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x1c;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0x5d;
    *(uint64_t*)0x7fff001fedf0 = v16483;

    // 0x140a7765a: mov qword ptr [rbp - 0x310], r13
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v16498;

    // 0x140a77664: mov qword ptr [rbp - 0x350], r15
    *(uint8_t*)0x7fff001feae7 = 0x61;
    *(uint8_t*)0x7fff001feae6 = 0x69;
    *(uint8_t*)0x7fff001feae5 = 0xb5;
    *(uint8_t*)0x7fff001feae4 = 0x73;
    *(uint8_t*)0x7fff001feae3 = 0x31;
    *(uint8_t*)0x7fff001feae2 = 0x54;
    *(uint8_t*)0x7fff001feae1 = 0x77;
    *(uint64_t*)0x7fff001feae0 = v16513;

    // 0x140a77716: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a77778: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16811;

    // 0x140a77794: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16853;

    // 0x140a777ad: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v16878;

    // 0x140a777c1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x19b37f3551b8621e;

    // 0x140a7780b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1de5e96f31e78568;

    // 0x140a77813: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140a7785b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9b44cf666d14ddf3;

    // 0x140a7789b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v17150;

    // 0x140a778c5: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v17199;

    // 0x140a778ef: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v17248;

    // 0x140a77994: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x7a;
    *(uint8_t*)0x7fff001fec56 = 0x71;
    *(uint8_t*)0x7fff001fec55 = 0xa8;
    *(uint8_t*)0x7fff001fec54 = 0xb4;
    *(uint8_t*)0x7fff001fec53 = 0x17;
    *(uint8_t*)0x7fff001fec52 = 0xdf;
    *(uint8_t*)0x7fff001fec51 = 0x9f;
    *(uint64_t*)0x7fff001fec50 = v17421;

    // 0x140a779bd: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17471;

    // 0x140a77a4a: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0xf2;
    *(uint8_t*)0x7fff001fec5e = 0xf0;
    *(uint8_t*)0x7fff001fec5d = 0xf3;
    *(uint8_t*)0x7fff001fec5c = 0x8e;
    *(uint8_t*)0x7fff001fec5b = 0x6;
    *(uint8_t*)0x7fff001fec5a = 0xa6;
    *(uint8_t*)0x7fff001fec59 = 0x89;
    *(uint64_t*)0x7fff001fec58 = v17618;

    // 0x140a77a5f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17640;

    // 0x140a77a6a: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = 0x5b;
    *(uint8_t*)0x7fff001fec66 = 0xa9;
    *(uint8_t*)0x7fff001fec65 = 0x3d;
    *(uint8_t*)0x7fff001fec64 = 0x68;
    *(uint8_t*)0x7fff001fec63 = 0x61;
    *(uint8_t*)0x7fff001fec62 = 0xac;
    *(uint8_t*)0x7fff001fec61 = 0x6b;
    *(uint64_t*)0x7fff001fec60 = v17662;

    // 0x140a77ab2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17741;

    // 0x140a77ac9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17774;

    // 0x140a77af4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf56f416a66be1512;

    // 0x140a77afd: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140a77b4c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16c190f90e0097f3;

    // 0x140a77b53: mov dword ptr [rbp - 0x23c], r8d
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x140a77b98: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf1139f80e60c2ad6;

    // 0x140a77b9e: mov dword ptr [rbp - 0x240], edx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x140a77be9: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140a77c03: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x2b;
    *(uint8_t*)0x7fff001fec86 = 0xc;
    *(uint8_t*)0x7fff001fec85 = 0xb5;
    *(uint8_t*)0x7fff001fec84 = 0x6b;
    *(uint8_t*)0x7fff001fec83 = 0x79;
    *(uint8_t*)0x7fff001fec82 = 0x98;
    *(uint8_t*)0x7fff001fec81 = 0x2;
    *(uint64_t*)0x7fff001fec80 = v18132;

    // 0x140a77c41: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18117;

    // 0x140a77c4b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xb3;
    *(uint8_t*)0x7fff001fedbe = 0x60;
    *(uint8_t*)0x7fff001fedbd = 0x76;
    *(uint8_t*)0x7fff001fedbc = 0x79;
    *(uint8_t*)0x7fff001fedbb = 0x7c;
    *(uint8_t*)0x7fff001fedba = 0xea;
    *(uint8_t*)0x7fff001fedb9 = 0x7e;
    *(uint64_t*)0x7fff001fedb8 = v18235;

    // 0x140a77c7d: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t323;
    *(uint8_t*)0x7fff001fec7e = t324;
    *(uint8_t*)0x7fff001fec7d = t325;
    *(uint8_t*)0x7fff001fec7c = t326;
    *(uint8_t*)0x7fff001fec7b = t327;
    *(uint8_t*)0x7fff001fec7a = t328;
    *(uint8_t*)0x7fff001fec79 = t329;
    *(uint64_t*)0x7fff001fec78 = v18285;

    // 0x140a77c8f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v18305;

    // 0x140a77cc9: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18392;

    // 0x140a77cd8: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t330;
    *(uint8_t*)0x7fff001fec8e = t331;
    *(uint8_t*)0x7fff001fec8d = t332;
    *(uint8_t*)0x7fff001fec8c = t333;
    *(uint8_t*)0x7fff001fec8b = t334;
    *(uint8_t*)0x7fff001fec8a = t335;
    *(uint8_t*)0x7fff001fec89 = t336;
    *(uint64_t*)0x7fff001fec88 = v18421;

    // 0x140a77d67: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18550;

    // 0x140a77da1: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v18617;

    // 0x140a77dab: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18636;

    // 0x140a77dfd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v18729;

    // 0x140a77e04: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v18748;

    // 0x140a77e8a: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v18855;

    // 0x140a77fa0: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19180;

    // 0x140a7827c: mov qword ptr [rbp - 0x1c8], r14
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint64_t*)0x7fff001fec68 = v20080;

    // 0x140a78338: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v20272;

    // 0x140a7833f: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20228;

    // 0x140a783b6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20489;

    // 0x140a78421: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20551;

    // 0x140a78430: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20660;

    // 0x140a78437: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20679;

    // 0x140a784ac: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a784eb: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a784f3: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a78537: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a7854b: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a78558: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a785b2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21268;

    // 0x140a785ff: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t337;
    *(uint8_t*)0x7fff001fec2e = t338;
    *(uint8_t*)0x7fff001fec2d = t339;
    *(uint8_t*)0x7fff001fec2c = t340;
    *(uint8_t*)0x7fff001fec2b = t341;
    *(uint8_t*)0x7fff001fec2a = t342;
    *(uint8_t*)0x7fff001fec29 = t343;
    *(uint64_t*)0x7fff001fec28 = v21347;

    // 0x140a7861d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v21368;

    // 0x140a78675: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v21436;

    // 0x140a787ac: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21842;

    // 0x140a787b6: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21861;

    // 0x140a78818: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21951;

    // 0x140a78830: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21984;

    // 0x140a7896a: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t344;
    *(uint8_t*)0x7fff001fed4e = t345;
    *(uint8_t*)0x7fff001fed4d = t346;
    *(uint8_t*)0x7fff001fed4c = t347;
    *(uint8_t*)0x7fff001fed4b = t348;
    *(uint8_t*)0x7fff001fed4a = t349;
    *(uint8_t*)0x7fff001fed49 = t350;
    *(uint64_t*)0x7fff001fed48 = v22352;

    // 0x140a78976: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22367;

    // 0x140a78983: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t351;
    *(uint8_t*)0x7fff001fed56 = t352;
    *(uint8_t*)0x7fff001fed55 = t353;
    *(uint8_t*)0x7fff001fed54 = t354;
    *(uint8_t*)0x7fff001fed53 = t355;
    *(uint8_t*)0x7fff001fed52 = t356;
    *(uint8_t*)0x7fff001fed51 = t357;
    *(uint64_t*)0x7fff001fed50 = v22390;

    // 0x140a78c0d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v23166;
```
