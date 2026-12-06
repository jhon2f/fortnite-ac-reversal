# Devirtualized pseudocode — chain bdll_1803b639f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b639f` |
| seed | `0xde42fd41a2716917` |
| insns_emulated | `3029` |
| expected_insns | `528` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efab08f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 578 |
| raw mem_writes | 5682 |
| stmts after lifting | 1608 |
| constant-only writes before fold | 914 |
| constant-only writes after fold  | 914 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 454 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x4
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efab091
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2865)
    t2 = zext<?>(v2868)
    t3 = (v2876 >> 0x18)
    t4 = concat(0x0, ((v2894 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2902)
    t6 = (v2911 << 0x18)
    t7 = (v2869 | v2913)
    t8 = (v2927 >> 0x30)
    t9 = concat(0x0, ((v2948 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2952)
   t11 = zext<?>(v2960)
   t12 = (v2961 << 0x30)
   t13 = (v2976 & v2920)
   t14 = (v2997 + v2978)
   t15 = (v3005 + v2969)
   t16 = (0x8 + v2818)
   t17 = (v3343 & v3341)
   t18 = (v3352 >> 0x25)
   t19 = zext<?>(v3369)
   t20 = (v3370 << 0x25)
   t21 = (v3378 | v3345)
   t22 = (v2833 - v3385)
   t23 = (v3403 + v3472)
   t24 = (v3044 - v3385)
   t25 = (v4354 ^ v4350)
   t26 = (v4356 * v4350)
   t27 = (v4367 >> 0x3c)
   t28 = (v4376 >> 0x20)
   t29 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
   t30 = (v4385 ^ v4363)
   t31 = (v4424 * v4350)
   t32 = (v4437 ^ v4435)
   t33 = (v4439 * v4435)
   t34 = (v4450 >> 0x3c)
   t35 = (v4459 >> 0x20)
   t36 = (v4461 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t37 = (v4468 ^ v4446)
   t38 = (v4475 * v4435)
   t39 = (v4431 ^ v4482)
   t40 = (v4493 ^ v4486)
   t41 = (v4504 ^ v4502)
   t42 = (v4506 * v4502)
   t43 = (v4517 >> 0x3c)
   t44 = (v4526 >> 0x20)
   t45 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t46 = (v4535 ^ v4513)
   t47 = (v4542 * v4502)
   t48 = (v4549 ^ v4482)
   t49 = (v4560 ^ v4553)
   t50 = (v4562 | v4495)
   t51 = concat(extract<63:8>(v4597), ((v4602 == 1) ? 0x1 : 0x0))
   t52 = concat(extract<63:8>(v4597), 0x0)
   t53 = (v4615 ^ v4613)
   t54 = (v4617 * v4613)
   t55 = (v4628 >> 0x3c)
   t56 = (v4637 >> 0x20)
   t57 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
   t58 = (v4646 ^ v4624)
   t59 = (v4653 * v4613)
   t60 = (v4660 ^ v4482)
   t61 = concat(0x0, ((v4686 == 1) ? 0x1 : 0x0))
   t62 = (v4352 ^ v4699)
   t63 = (v4701 * v4699)
   t64 = (v4712 >> 0x3c)
   t65 = (v4721 >> 0x20)
   t66 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t67 = (v4730 ^ v4708)
   t68 = (v4737 * v4699)
   t69 = (v4744 ^ v4482)
   t70 = (v4779 + v4771)
   t71 = (v4879 - v4839)
   t72 = (v4899 + v4897)
   t73 = (v5074 - v5072)
   t74 = (v5109 - v5107)
   t75 = (v5142 - v5107)
   t76 = (v5539 * v5537)
   t77 = (v5545 >> 0x20)
   t78 = (v5554 >> 0x3c)
   t79 = (v5547 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t80 = (v5541 ^ v5563)
   t81 = (v5603 * v5537)
   t82 = (v5610 ^ v5377)
   t83 = (v5665 * v5614)
   t84 = (v5682 ^ v5667)
   t85 = zext<?>(v5693)
   t86 = (v5703 * v5614)
   t87 = (v5709 ^ v5705)
   t88 = (((~(v5758) & ~(v5762)) == 1) ? v5711 : v5754)
   t89 = (v5766 * v5614)
   t90 = (v5772 ^ v5377)
   t91 = (v5785 ^ v5768)
   t92 = (v5799 * v5614)
   t93 = (v5805 - v5801)
   t94 = extract<63:56>(v2059)
   t95 = extract<55:48>(v2059)
   t96 = extract<47:40>(v2059)
   t97 = extract<39:32>(v2059)
   t98 = extract<31:24>(v2059)
   t99 = extract<23:16>(v2059)
  t100 = extract<15:8>(v2059)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2247)
  t151 = extract<55:48>(v2247)
  t152 = extract<47:40>(v2247)
  t153 = extract<39:32>(v2247)
  t154 = extract<31:24>(v2247)
  t155 = extract<23:16>(v2247)
  t156 = extract<15:8>(v2247)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2053)
  t165 = extract<55:48>(v2053)
  t166 = extract<47:40>(v2053)
  t167 = extract<39:32>(v2053)
  t168 = extract<31:24>(v2053)
  t169 = extract<23:16>(v2053)
  t170 = extract<15:8>(v2053)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2820)
  t179 = extract<55:48>(v2820)
  t180 = extract<47:40>(v2820)
  t181 = extract<39:32>(v2820)
  t182 = extract<31:24>(v2820)
  t183 = extract<23:16>(v2820)
  t184 = extract<15:8>(v2820)
  t185 = extract<31:0>((0x8 + v2818))
  t186 = (v2865 & 0xffffff)
  t187 = (v2868 - 0x8)
  t188 = (extract<31:0>(v2878) + extract<31:0>(v2900))
  t189 = (v2902 & 0xffffff)
  t190 = (extract<31:0>(v2950) & extract<31:0>(v2900))
  t191 = (v2952 + extract<31:0>(v2929))
  t192 = extract<63:56>(v3147)
  t193 = extract<55:48>(v3147)
  t194 = extract<47:40>(v3147)
  t195 = extract<39:32>(v3147)
  t196 = extract<31:24>(v3147)
  t197 = extract<23:16>(v3147)
  t198 = extract<15:8>(v3147)
  t199 = extract<63:56>(v3160)
  t200 = extract<55:48>(v3160)
  t201 = extract<47:40>(v3160)
  t202 = extract<39:32>(v3160)
  t203 = extract<31:24>(v3160)
  t204 = extract<23:16>(v3160)
  t205 = extract<15:8>(v3160)
  t206 = extract<63:56>(v3173)
  t207 = extract<55:48>(v3173)
  t208 = extract<47:40>(v3173)
  t209 = extract<39:32>(v3173)
  t210 = extract<31:24>(v3173)
  t211 = extract<23:16>(v3173)
  t212 = extract<15:8>(v3173)
  t213 = extract<63:56>(v3186)
  t214 = extract<55:48>(v3186)
  t215 = extract<47:40>(v3186)
  t216 = extract<39:32>(v3186)
  t217 = extract<31:24>(v3186)
  t218 = extract<23:16>(v3186)
  t219 = extract<15:8>(v3186)
  t220 = extract<63:56>(v3199)
  t221 = extract<55:48>(v3199)
  t222 = extract<47:40>(v3199)
  t223 = extract<39:32>(v3199)
  t224 = extract<31:24>(v3199)
  t225 = extract<23:16>(v3199)
  t226 = extract<15:8>(v3199)
  t227 = extract<63:56>(v2818)
  t228 = extract<55:48>(v2818)
  t229 = extract<47:40>(v2818)
  t230 = extract<39:32>(v2818)
  t231 = extract<31:24>(v2818)
  t232 = extract<23:16>(v2818)
  t233 = extract<15:8>(v2818)
  t234 = (v3345 - 0x8)
  t235 = (extract<31:0>(v3354) + zext<?>(v3363))
  t236 = (v4664 - v4671)
  t237 = extract<63:56>(v5088)
  t238 = extract<55:48>(v5088)
  t239 = extract<47:40>(v5088)
  t240 = extract<39:32>(v5088)
  t241 = extract<31:24>(v5088)
  t242 = extract<23:16>(v5088)
  t243 = extract<15:8>(v5088)
  t244 = extract<63:56>(v5123)
  t245 = extract<55:48>(v5123)
  t246 = extract<47:40>(v5123)
  t247 = extract<39:32>(v5123)
  t248 = extract<31:24>(v5123)
  t249 = extract<23:16>(v5123)
  t250 = extract<15:8>(v5123)
  t251 = extract<63:56>(v5156)
  t252 = extract<55:48>(v5156)
  t253 = extract<47:40>(v5156)
  t254 = extract<39:32>(v5156)
  t255 = extract<31:24>(v5156)
  t256 = extract<23:16>(v5156)
  t257 = extract<15:8>(v5156)
  t258 = extract<63:56>(v5371)
  t259 = extract<55:48>(v5371)
  t260 = extract<47:40>(v5371)
  t261 = extract<39:32>(v5371)
  t262 = extract<31:24>(v5371)
  t263 = extract<23:16>(v5371)
  t264 = extract<15:8>(v5371)
  t265 = extract<63:56>(v5375)
  t266 = extract<55:48>(v5375)
  t267 = extract<47:40>(v5375)
  t268 = extract<39:32>(v5375)
  t269 = extract<31:24>(v5375)
  t270 = extract<23:16>(v5375)
  t271 = extract<15:8>(v5375)
  t272 = extract<63:56>(v5395)
  t273 = extract<55:48>(v5395)
  t274 = extract<47:40>(v5395)
  t275 = extract<39:32>(v5395)
  t276 = extract<31:24>(v5395)
  t277 = extract<23:16>(v5395)
  t278 = extract<15:8>(v5395)
  t279 = extract<63:56>(v5391)
  t280 = extract<55:48>(v5391)
  t281 = extract<47:40>(v5391)
  t282 = extract<39:32>(v5391)
  t283 = extract<31:24>(v5391)
  t284 = extract<23:16>(v5391)
  t285 = extract<15:8>(v5391)
  t286 = extract<63:56>(v5349)
  t287 = extract<55:48>(v5349)
  t288 = extract<47:40>(v5349)
  t289 = extract<39:32>(v5349)
  t290 = extract<31:24>(v5349)
  t291 = extract<23:16>(v5349)
  t292 = extract<15:8>(v5349)
  t293 = extract<63:56>(v5405)
  t294 = extract<55:48>(v5405)
  t295 = extract<47:40>(v5405)
  t296 = extract<39:32>(v5405)
  t297 = extract<31:24>(v5405)
  t298 = extract<23:16>(v5405)
  t299 = extract<15:8>(v5405)
  t300 = extract<63:56>(v5383)
  t301 = extract<55:48>(v5383)
  t302 = extract<47:40>(v5383)
  t303 = extract<39:32>(v5383)
  t304 = extract<31:24>(v5383)
  t305 = extract<23:16>(v5383)
  t306 = extract<15:8>(v5383)
  t307 = extract<63:56>(v5533)
  t308 = extract<55:48>(v5533)
  t309 = extract<47:40>(v5533)
  t310 = extract<39:32>(v5533)
  t311 = extract<31:24>(v5533)
  t312 = extract<23:16>(v5533)
  t313 = extract<15:8>(v5533)
  t314 = extract<31:0>(v5684)
  t315 = -(v5720)
  t316 = extract<63:56>(v5377)
  t317 = extract<55:48>(v5377)
  t318 = extract<47:40>(v5377)
  t319 = extract<39:32>(v5377)
  t320 = extract<31:24>(v5377)
  t321 = extract<23:16>(v5377)
  t322 = extract<15:8>(v5377)
  t323 = extract<7:0>(v5801)
  t324 = (0x2 * extract<7:0>(v5801))
  t325 = (0x3 * extract<7:0>(v5801))
  t326 = (0x4 * extract<7:0>(v5801))
  t327 = (0x5 * extract<7:0>(v5801))
  t328 = (0x6 * extract<7:0>(v5801))
  t329 = (0x7 * extract<7:0>(v5801))
  t330 = (0x8 * extract<7:0>(v5801))
  t331 = (0x9 * extract<7:0>(v5801))
  t332 = (0xa * extract<7:0>(v5801))
  t333 = (0xb * extract<7:0>(v5801))
  t334 = (0xc * extract<7:0>(v5801))
  t335 = (0xd * extract<7:0>(v5801))
  t336 = (0xe * extract<7:0>(v5801))
  t337 = (0xf * extract<7:0>(v5801))
  t338 = (0x10 * extract<7:0>(v5801))
  t339 = (0x11 * extract<7:0>(v5801))
  t340 = (0x12 * extract<7:0>(v5801))
  t341 = (0x13 * extract<7:0>(v5801))
  t342 = (0x14 * extract<7:0>(v5801))
  t343 = (0x15 * extract<7:0>(v5801))
  t344 = (0x16 * extract<7:0>(v5801))
  t345 = (0x17 * extract<7:0>(v5801))
  t346 = (0x18 * extract<7:0>(v5801))
  t347 = (0x19 * extract<7:0>(v5801))
  t348 = (0x1a * extract<7:0>(v5801))
  t349 = (0x1b * extract<7:0>(v5801))
  t350 = (0x1c * extract<7:0>(v5801))
  t351 = (0x1d * extract<7:0>(v5801))
  t352 = (0x1e * extract<7:0>(v5801))
  t353 = (0x1f * extract<7:0>(v5801))
  t354 = (0x20 * extract<7:0>(v5801))
  t355 = (0x21 * extract<7:0>(v5801))
  t356 = (0x22 * extract<7:0>(v5801))
  t357 = (0x23 * extract<7:0>(v5801))
  t358 = (0x24 * extract<7:0>(v5801))
  t359 = (0x25 * extract<7:0>(v5801))
  t360 = (0x26 * extract<7:0>(v5801))
  t361 = (0x27 * extract<7:0>(v5801))
  t362 = (0x28 * extract<7:0>(v5801))
  t363 = (0x29 * extract<7:0>(v5801))
  t364 = (0x2a * extract<7:0>(v5801))
  t365 = (0x2b * extract<7:0>(v5801))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b77e3a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801c3276: mov rbp, rsp
    rbp = v2783;

    // 0x1801c3280: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1801c3288: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1801c328d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1801c3296: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1801c329e: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1801c32c6: lea ecx, [r11 + 8]
    rcx = t1;

    // 0x1801c32ca: and ecx, 0xffffff
    rcx = t2;

    // 0x1801c32d0: mov rdx, r11
    rdx = v2818;

    // 0x1801c32d3: shr rdx, 0x18
    rdx = t3;

    // 0x1801c32dc: setb bl
    rbx = t4;

    // 0x1801c32df: add edx, ebx
    rdx = t5;

    // 0x1801c32e1: mov r8, rdx
    r8 = v2903;

    // 0x1801c32e4: shl r8, 0x18
    r8 = t6;

    // 0x1801c32e8: or rcx, r8
    rcx = t7;

    // 0x1801c32eb: mov r8, r11
    r8 = v2818;

    // 0x1801c32ee: shr r8, 0x30
    r8 = t8;

    // 0x1801c32fb: sete r9b
    r9 = t9;

    // 0x1801c32ff: and r9d, ebx
    r9 = t10;

    // 0x1801c3302: add r9d, r8d
    r9 = t11;

    // 0x1801c3305: shl r9, 0x30
    r9 = t12;

    // 0x1801c3313: and rdx, rcx
    rdx = t13;

    // 0x1801c3323: mov r10, r8
    r10 = v2987;

    // 0x1801c3329: add r10, rdx
    r10 = t14;

    // 0x1801c332c: add r10, r9
    r10 = t15;

    // 0x1801c334c: mov rcx, rdx
    rcx = v3044;

    // 0x1801c3355: sub r8, r10
    r8 = v3056;

    // 0x1801c335f: add rsi, r10
    rsi = v3076;

    // 0x1801c3362: add rsi, r8
    rsi = v3084;

    // 0x1801c3381: add r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1801c338d: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1801c3396: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1801c33a2: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1801c33ae: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1801c33ba: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1801c33c6: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1801c33d2: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x1801c341a: mov r8, rdx
    r8 = v3044;

    // 0x1801c341d: sub r8, r10
    r8 = v3290;

    // 0x1801c343c: lea r8, [r11 + 8]
    r8 = t16;

    // 0x1801c344a: and r10, r8
    r10 = t17;

    // 0x1801c344d: mov r8, r11
    r8 = v2818;

    // 0x1801c3450: shr r8, 0x25
    r8 = t18;

    // 0x1801c3458: adc r8d, 0
    r8 = t19;

    // 0x1801c345c: shl r8, 0x25
    r8 = t20;

    // 0x1801c3460: or r8, r10
    r8 = t21;

    // 0x1801c34a7: sub rax, r8
    rax = t22;

    // 0x1801c34aa: add r10, rax
    r10 = t23;

    // 0x1801c34b1: sub rdx, r8
    rdx = t24;

    // 0x1801c34b4: lea rax, [r10 + r8]
    rax = v3385;

    // 0x1801c34b8: sub rdx, r10
    rdx = v3492;

    // 0x1801c34d4: sub rcx, rax
    rcx = v3448;

    // 0x1801c34e4: add r11, rax
    r11 = v3456;

    // 0x1801c34eb: add r11, rdx
    r11 = v3548;

    // 0x1801c34ee: add rsi, r15
    rsi = v3464;

    // 0x1801c34f5: add rsi, r9
    rsi = v3282;

    // 0x1801c3510: mov r8, r15
    r8 = v3514;

    // 0x1801c3513: xor r8, rdx
    r8 = v3601;

    // 0x1801c351a: mov rcx, r8
    rcx = v3612;

    // 0x1801c3521: mov rsi, r8
    rsi = v3612;

    // 0x1801c3528: shr rsi, cl
    rsi = v3627;

    // 0x1801c3535: mov r11, r15
    r11 = v3514;

    // 0x1801c3538: xor r11, r9
    r11 = v3641;

    // 0x1801c353f: mov rcx, r11
    rcx = v3652;

    // 0x1801c3546: mov rax, r11
    rax = v3652;

    // 0x1801c3578: mov r8, r15
    r8 = v3514;

    // 0x1801c357b: xor r8, rsi
    r8 = v3720;

    // 0x1801c3582: mov rcx, r8
    rcx = v3731;

    // 0x1801c3589: mov r9, r8
    r9 = v3731;

    // 0x1801c35b4: mov r9, r15
    r9 = v3514;

    // 0x1801c35b7: xor r9, rsi
    r9 = v3787;

    // 0x1801c35be: mov rcx, r9
    rcx = v3798;

    // 0x1801c35c5: mov r11, r9
    r11 = v3798;

    // 0x1801c35cc: shr r11, cl
    r11 = v3813;

    // 0x1801c35f9: mov r9, r15
    r9 = v3514;

    // 0x1801c35fc: xor r9, r8
    r9 = v3870;

    // 0x1801c3603: mov rcx, r9
    rcx = v3881;

    // 0x1801c360a: mov r11, r9
    r11 = v3881;

    // 0x1801c363c: mov r10, qword ptr [rbp - 8]
    r10 = v3212;

    // 0x1801c3640: mov r9, r10
    r9 = v3956;

    // 0x1801c3643: xor r9, r8
    r9 = v3954;

    // 0x1801c364a: mov rcx, r9
    rcx = v3967;

    // 0x1801c3651: mov rsi, r9
    rsi = v3967;

    // 0x1801c3658: shr rsi, cl
    rsi = v3982;

    // 0x1801c3670: mov r8, r10
    r8 = v3956;

    // 0x1801c3673: xor r8, rdx
    r8 = v4011;

    // 0x1801c367a: mov rcx, r8
    rcx = v4022;

    // 0x1801c3681: mov r9, r8
    r9 = v4022;

    // 0x1801c36ac: mov r9, r10
    r9 = v3956;

    // 0x1801c36af: xor r9, rdx
    r9 = v4078;

    // 0x1801c36b6: mov rcx, r9
    rcx = v4089;

    // 0x1801c36bd: mov r11, r9
    r11 = v4089;

    // 0x1801c36c4: shr r11, cl
    r11 = v4104;

    // 0x1801c36e8: sub r9, rax
    r9 = v4145;

    // 0x1801c3703: mov rdi, r10
    rdi = v3956;

    // 0x1801c3706: xor rdi, rdx
    rdi = v4175;

    // 0x1801c370d: mov rcx, rdi
    rcx = v4186;

    // 0x1801c3714: mov r8, rdi
    r8 = v4186;

    // 0x1801c373a: mov r8, rdx
    r8 = v4250;

    // 0x1801c3747: mov rdi, r10
    rdi = v3956;

    // 0x1801c374a: xor rdi, rdx
    rdi = v4254;

    // 0x1801c3751: mov rcx, rdi
    rcx = v4265;

    // 0x1801c3758: mov r10, rdi
    r10 = v4265;

    // 0x1801c3777: add r9, rax
    r9 = v3996;

    // 0x1801c377a: mov rax, r10
    rax = v4325;

    // 0x1801c377d: sub rax, r9
    rax = v4340;

    // 0x1801c378a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3199;

    // 0x1801c378e: mov r13, r11
    r13 = v4352;

    // 0x1801c3791: xor r13, rdx
    r13 = t25;

    // 0x1801c3794: imul r13, rdx
    r13 = t26;

    // 0x1801c3798: mov rcx, r13
    rcx = v4363;

    // 0x1801c379b: shr rcx, 0x3c
    rcx = t27;

    // 0x1801c379f: mov r14, r13
    r14 = v4363;

    // 0x1801c37a2: shr r14, 0x20
    r14 = t28;

    // 0x1801c37a6: shr r14, cl
    r14 = t29;

    // 0x1801c37c4: sub r8, r9
    r8 = v4406;

    // 0x1801c37c7: sub r8, rdi
    r8 = v4408;

    // 0x1801c37ca: xor r14, r13
    r14 = t30;

    // 0x1801c37cd: imul r14, rdx
    r14 = t31;

    // 0x1801c37db: mov r13, r11
    r13 = v4352;

    // 0x1801c37de: xor r13, rax
    r13 = t32;

    // 0x1801c37e1: imul r13, rax
    r13 = t33;

    // 0x1801c37e5: mov rcx, r13
    rcx = v4446;

    // 0x1801c37e8: shr rcx, 0x3c
    rcx = t34;

    // 0x1801c37ec: mov rdx, r13
    rdx = v4446;

    // 0x1801c37ef: shr rdx, 0x20
    rdx = t35;

    // 0x1801c37f3: shr rdx, cl
    rdx = t36;

    // 0x1801c37f6: xor rdx, r13
    rdx = t37;

    // 0x1801c37f9: imul rdx, rax
    rdx = t38;

    // 0x1801c37fd: xor r14, rdx
    r14 = t39;

    // 0x1801c380a: xor rsi, r14
    rsi = t40;

    // 0x1801c3817: mov rax, r11
    rax = v4352;

    // 0x1801c381a: xor rax, r14
    rax = t41;

    // 0x1801c381d: imul rax, r14
    rax = t42;

    // 0x1801c3821: mov rcx, rax
    rcx = v4513;

    // 0x1801c3824: shr rcx, 0x3c
    rcx = t43;

    // 0x1801c3828: mov r13, rax
    r13 = v4513;

    // 0x1801c382b: shr r13, 0x20
    r13 = t44;

    // 0x1801c382f: shr r13, cl
    r13 = t45;

    // 0x1801c3832: xor r13, rax
    r13 = t46;

    // 0x1801c3835: imul r13, r14
    r13 = t47;

    // 0x1801c3839: xor r13, rdx
    r13 = t48;

    // 0x1801c3846: xor rax, r13
    rax = t49;

    // 0x1801c3849: mov r14, qword ptr [rbp - 0x28]
    r14 = v2835;

    // 0x1801c385d: or rax, rsi
    rax = t50;

    // 0x1801c3860: sete al
    rax = t51;

    // 0x1801c3863: and al, bl
    rax = t52;

    // 0x1801c386f: mov rbx, r11
    rbx = v4352;

    // 0x1801c3872: xor rbx, rsi
    rbx = t53;

    // 0x1801c3875: imul rbx, rsi
    rbx = t54;

    // 0x1801c3879: mov rcx, rbx
    rcx = v4624;

    // 0x1801c387c: shr rcx, 0x3c
    rcx = t55;

    // 0x1801c3880: mov r13, rbx
    r13 = v4624;

    // 0x1801c3883: shr r13, 0x20
    r13 = t56;

    // 0x1801c3887: shr r13, cl
    r13 = t57;

    // 0x1801c388a: xor r13, rbx
    r13 = t58;

    // 0x1801c388d: imul r13, rsi
    r13 = t59;

    // 0x1801c3891: xor r13, rdx
    r13 = t60;

    // 0x1801c38a3: sete bl
    rbx = t61;

    // 0x1801c38b5: xor r11, rax
    r11 = t62;

    // 0x1801c38b8: imul r11, rax
    r11 = t63;

    // 0x1801c38bc: mov rcx, r11
    rcx = v4708;

    // 0x1801c38bf: shr rcx, 0x3c
    rcx = t64;

    // 0x1801c38c3: mov rsi, r11
    rsi = v4708;

    // 0x1801c38c6: shr rsi, 0x20
    rsi = t65;

    // 0x1801c38ca: shr rsi, cl
    rsi = t66;

    // 0x1801c38cd: xor rsi, r11
    rsi = t67;

    // 0x1801c38d0: imul rsi, rax
    rsi = t68;

    // 0x1801c38d4: xor rsi, rdx
    rsi = t69;

    // 0x1801c38d7: sub rsi, r9
    rsi = v4748;

    // 0x1801c38da: sub rsi, rdi
    rsi = v4755;

    // 0x1801c38dd: sub rsi, r8
    rsi = v4763;

    // 0x1801c38ea: add rax, rsi
    rax = t70;

    // 0x1801c38ed: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1801c38f1: add r9, r13
    r9 = v4789;

    // 0x1801c38f4: add r9, rdi
    r9 = v4791;

    // 0x1801c38f7: add r9, r8
    r9 = v4799;

    // 0x1801c390b: add rcx, rax
    rcx = v4817;

    // 0x1801c3938: mov r8, qword ptr [rbp - 0x20]
    r8 = v3109;

    // 0x1801c3940: mov rax, qword ptr [rbp - 0x78]
    rax = v2820;

    // 0x1801c3944: sub rax, rdx
    rax = t71;

    // 0x1801c3947: sub rax, rsi
    rax = v4881;

    // 0x1801c394a: mov rdi, rax
    rdi = v4889;

    // 0x1801c3957: add rax, rdi
    rax = t72;

    // 0x1801c395a: or rbx, qword ptr [rbp - 0x10]
    rbx = v4580;

    // 0x1801c395e: add rsi, rdx
    rsi = v4839;

    // 0x1801c397f: mov rdi, r8
    rdi = v4873;

    // 0x1801c3990: add rsi, r9
    rsi = v4950;

    // 0x1801c3993: mov r8, r9
    r8 = v4946;

    // 0x1801c3996: mov r11, qword ptr [rbp - 0x18]
    r11 = v4296;

    // 0x1801c399e: or r11, rbx
    r11 = v4909;

    // 0x1801c39a5: add rdx, rax
    rdx = v4926;

    // 0x1801c39b1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3240;

    // 0x1801c39b5: sub rdx, r15
    rdx = v5009;

    // 0x1801c39bc: mov rax, qword ptr [rbp - 0x58]
    rax = v3147;

    // 0x1801c39c0: sub rax, r15
    rax = v5023;

    // 0x1801c39c3: sub rax, rdx
    rax = v5025;

    // 0x1801c39c6: add rdx, r15
    rdx = v3514;

    // 0x1801c39cd: add rax, rdx
    rax = v5041;

    // 0x1801c39d5: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x1801c39d9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3160;

    // 0x1801c39dd: sub rdx, rax
    rdx = t73;

    // 0x1801c39e4: add rdx, rax
    rdx = v5072;

    // 0x1801c39ef: mov rax, qword ptr [rbp - 0x70]
    rax = v3173;

    // 0x1801c39f3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3225;

    // 0x1801c39f7: sub rdx, rax
    rdx = t74;

    // 0x1801c39fe: add rdx, rax
    rdx = v5107;

    // 0x1801c3a09: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3186;

    // 0x1801c3a0d: sub rdx, rax
    rdx = t75;

    // 0x1801c3a14: add rdx, rax
    rdx = v5107;

    // 0x1801c3a1f: mov rax, qword ptr [rbp - 0x48]
    rax = v3304;

    // 0x1801c3a23: sub r15, rax
    r15 = v3514;

    // 0x1801c3a2a: mov rdx, qword ptr [rbp - 8]
    rdx = v3212;

    // 0x1801c3a2e: sub rdx, rax
    rdx = v5189;

    // 0x1801c3a31: add rax, r15
    rax = v5185;

    // 0x1801c3a34: sub rdx, r15
    rdx = v5191;

    // 0x1801c3a3b: add rdx, rax
    rdx = v5199;

    // 0x1801c3a5e: sub r8, rsi
    r8 = v4960;

    // 0x1801c3a6b: add rax, r8
    rax = v5275;

    // 0x1801c3a72: add rsi, qword ptr [rbp - 0x88]
    rsi = v3128;

    // 0x1801c3a79: add rsi, rax
    rsi = v5289;

    // 0x1801c3a93: pop rbp
    rbp = v2057;

    // 0x1803ed961: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4979;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5053;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5088;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5123;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5156;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v5219;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v5355;

    // 0x18006d4e7: mov r12, rdx
    r12 = v5365;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v5363;

    // 0x18006d4f7: mov rdi, r9
    rdi = v5377;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t76;

    // 0x18006d4fe: mov r8, rdi
    r8 = v5541;

    // 0x18006d501: shr r8, 0x20
    r8 = t77;

    // 0x18006d505: mov rcx, rdi
    rcx = v5541;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t78;

    // 0x18006d50c: shr r8, cl
    r8 = t79;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v3580;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v5582;

    // 0x18006d52d: sub rcx, r15
    rcx = v5584;

    // 0x18006d539: xor rdi, r8
    rdi = t80;

    // 0x18006d53c: imul rdi, rdx
    rdi = t81;

    // 0x18006d540: xor rdi, r9
    rdi = t82;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v5580;

    // 0x18006d54f: sub rcx, r12
    rcx = v5634;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v5531;

    // 0x18006d55b: sub rax, r12
    rax = v5582;

    // 0x18006d568: imul rcx, rdi
    rcx = t83;

    // 0x18006d57b: xor r13, rcx
    r13 = t84;

    // 0x18006d57e: mov rbp, rax
    rbp = v5657;

    // 0x18006d581: mov ecx, r13d
    rcx = t85;

    // 0x18006d591: imul rcx, rdi
    rcx = t86;

    // 0x18006d59f: xor rdx, rcx
    rdx = t87;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v5711;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v5718;

    // 0x18006d5a8: add rbp, rax
    rbp = v5657;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = v5655;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t88;

    // 0x18006d5c8: imul rax, rdi
    rax = t89;

    // 0x18006d5db: xor rcx, r9
    rcx = t90;

    // 0x18006d5de: xor rcx, rax
    rcx = t91;

    // 0x18006d5eb: imul rax, rdi
    rax = t92;

    // 0x18006d5f6: sub r8, rax
    r8 = t93;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v5764;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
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
    *(uint8_t*)0x7fff001fee7f = t101;
    *(uint8_t*)0x7fff001fee7e = t102;
    *(uint8_t*)0x7fff001fee7d = t103;
    *(uint8_t*)0x7fff001fee7c = t104;
    *(uint8_t*)0x7fff001fee7b = t105;
    *(uint8_t*)0x7fff001fee7a = t106;
    *(uint8_t*)0x7fff001fee79 = t107;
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
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001feebf = t115;
    *(uint8_t*)0x7fff001feebe = t116;
    *(uint8_t*)0x7fff001feebd = t117;
    *(uint8_t*)0x7fff001feebc = t118;
    *(uint8_t*)0x7fff001feebb = t119;
    *(uint8_t*)0x7fff001feeba = t120;
    *(uint8_t*)0x7fff001feeb9 = t121;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t122;
    *(uint8_t*)0x7fff001feec6 = t123;
    *(uint8_t*)0x7fff001feec5 = t124;
    *(uint8_t*)0x7fff001feec4 = t125;
    *(uint8_t*)0x7fff001feec3 = t126;
    *(uint8_t*)0x7fff001feec2 = t127;
    *(uint8_t*)0x7fff001feec1 = t128;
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
    *(uint8_t*)0x7fff001feee7 = t129;
    *(uint8_t*)0x7fff001feee6 = t130;
    *(uint8_t*)0x7fff001feee5 = t131;
    *(uint8_t*)0x7fff001feee4 = t132;
    *(uint8_t*)0x7fff001feee3 = t133;
    *(uint8_t*)0x7fff001feee2 = t134;
    *(uint8_t*)0x7fff001feee1 = t135;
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
    *(uint8_t*)0x7fff001feeff = t136;
    *(uint8_t*)0x7fff001feefe = t137;
    *(uint8_t*)0x7fff001feefd = t138;
    *(uint8_t*)0x7fff001feefc = t139;
    *(uint8_t*)0x7fff001feefb = t140;
    *(uint8_t*)0x7fff001feefa = t141;
    *(uint8_t*)0x7fff001feef9 = t142;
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
    *(uint8_t*)0x7fff001fef0f = t143;
    *(uint8_t*)0x7fff001fef0e = t144;
    *(uint8_t*)0x7fff001fef0d = t145;
    *(uint8_t*)0x7fff001fef0c = t146;
    *(uint8_t*)0x7fff001fef0b = t147;
    *(uint8_t*)0x7fff001fef0a = t148;
    *(uint8_t*)0x7fff001fef09 = t149;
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
    *(uint8_t*)0x7fff001fef37 = t150;
    *(uint8_t*)0x7fff001fef36 = t151;
    *(uint8_t*)0x7fff001fef35 = t152;
    *(uint8_t*)0x7fff001fef34 = t153;
    *(uint8_t*)0x7fff001fef33 = t154;
    *(uint8_t*)0x7fff001fef32 = t155;
    *(uint8_t*)0x7fff001fef31 = t156;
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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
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
    *(uint8_t*)0x7fff001fef7f = t164;
    *(uint8_t*)0x7fff001fef7e = t165;
    *(uint8_t*)0x7fff001fef7d = t166;
    *(uint8_t*)0x7fff001fef7c = t167;
    *(uint8_t*)0x7fff001fef7b = t168;
    *(uint8_t*)0x7fff001fef7a = t169;
    *(uint8_t*)0x7fff001fef79 = t170;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t171;
    *(uint8_t*)0x7fff001fefbe = t172;
    *(uint8_t*)0x7fff001fefbd = t173;
    *(uint8_t*)0x7fff001fefbc = t174;
    *(uint8_t*)0x7fff001fefbb = t175;
    *(uint8_t*)0x7fff001fefba = t176;
    *(uint8_t*)0x7fff001fefb9 = t177;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b63b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b77e4b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b77e59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b77e6e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1801c3275: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801c3284: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa8;
    *(uint8_t*)0x7fff001fede6 = 0x81;
    *(uint8_t*)0x7fff001fede5 = 0x1c;
    *(uint8_t*)0x7fff001fede4 = 0xa3;
    *(uint8_t*)0x7fff001fede3 = 0xf0;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1801c3292: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t178;
    *(uint8_t*)0x7fff001fedbe = t179;
    *(uint8_t*)0x7fff001fedbd = t180;
    *(uint8_t*)0x7fff001fedbc = t181;
    *(uint8_t*)0x7fff001fedbb = t182;
    *(uint8_t*)0x7fff001fedba = t183;
    *(uint8_t*)0x7fff001fedb9 = t184;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x1801c32bf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf39e390a8f226514;

    // 0x1801c32c6: lea ecx, [r11 + 8]
    *(bytes<0>*)<sym> = t185;

    // 0x1801c32ca: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t186;

    // 0x1801c32d9: cmp ecx, 8
    *(bytes<0>*)<sym> = t187;

    // 0x1801c32df: add edx, ebx
    *(bytes<0>*)<sym> = t188;

    // 0x1801c32f5: test edx, 0xffffff
    *(bytes<0>*)<sym> = t189;

    // 0x1801c32ff: and r9d, ebx
    *(bytes<0>*)<sym> = t190;

    // 0x1801c3302: add r9d, r8d
    *(bytes<0>*)<sym> = t191;

    // 0x1801c333f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea36c55f1c184a8e;

    // 0x1801c337d: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3109;

    // 0x1801c3386: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3128;

    // 0x1801c3392: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t192;
    *(uint8_t*)0x7fff001fedde = t193;
    *(uint8_t*)0x7fff001feddd = t194;
    *(uint8_t*)0x7fff001feddc = t195;
    *(uint8_t*)0x7fff001feddb = t196;
    *(uint8_t*)0x7fff001fedda = t197;
    *(uint8_t*)0x7fff001fedd9 = t198;
    *(uint64_t*)0x7fff001fedd8 = v3147;

    // 0x1801c339e: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t199;
    *(uint8_t*)0x7fff001fedce = t200;
    *(uint8_t*)0x7fff001fedcd = t201;
    *(uint8_t*)0x7fff001fedcc = t202;
    *(uint8_t*)0x7fff001fedcb = t203;
    *(uint8_t*)0x7fff001fedca = t204;
    *(uint8_t*)0x7fff001fedc9 = t205;
    *(uint64_t*)0x7fff001fedc8 = v3160;

    // 0x1801c33aa: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t206;
    *(uint8_t*)0x7fff001fedc6 = t207;
    *(uint8_t*)0x7fff001fedc5 = t208;
    *(uint8_t*)0x7fff001fedc4 = t209;
    *(uint8_t*)0x7fff001fedc3 = t210;
    *(uint8_t*)0x7fff001fedc2 = t211;
    *(uint8_t*)0x7fff001fedc1 = t212;
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x1801c33b6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t213;
    *(uint8_t*)0x7fff001fedb6 = t214;
    *(uint8_t*)0x7fff001fedb5 = t215;
    *(uint8_t*)0x7fff001fedb4 = t216;
    *(uint8_t*)0x7fff001fedb3 = t217;
    *(uint8_t*)0x7fff001fedb2 = t218;
    *(uint8_t*)0x7fff001fedb1 = t219;
    *(uint64_t*)0x7fff001fedb0 = v3186;

    // 0x1801c33c2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t220;
    *(uint8_t*)0x7fff001fee06 = t221;
    *(uint8_t*)0x7fff001fee05 = t222;
    *(uint8_t*)0x7fff001fee04 = t223;
    *(uint8_t*)0x7fff001fee03 = t224;
    *(uint8_t*)0x7fff001fee02 = t225;
    *(uint8_t*)0x7fff001fee01 = t226;
    *(uint64_t*)0x7fff001fee00 = v3199;

    // 0x1801c33ce: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3212;

    // 0x1801c33da: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xe8;
    *(uint8_t*)0x7fff001fedd6 = 0x1c;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x94;
    *(uint8_t*)0x7fff001fedd3 = 0xcc;
    *(uint8_t*)0x7fff001fedd2 = 0x6d;
    *(uint8_t*)0x7fff001fedd1 = 0x85;
    *(uint64_t*)0x7fff001fedd0 = v3225;

    // 0x1801c33ec: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3240;

    // 0x1801c3428: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3304;

    // 0x1801c3434: mov dword ptr [r8 + r9], r14d
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint32_t*)0x7fff001ff034 = 0x0;

    // 0x1801c3438: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t227;
    *(uint8_t*)0x7fff001fedfe = t228;
    *(uint8_t*)0x7fff001fedfd = t229;
    *(uint8_t*)0x7fff001fedfc = t230;
    *(uint8_t*)0x7fff001fedfb = t231;
    *(uint8_t*)0x7fff001fedfa = t232;
    *(uint8_t*)0x7fff001fedf9 = t233;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1801c3454: cmp r10, 8
    *(bytes<0>*)<sym> = t234;

    // 0x1801c3458: adc r8d, 0
    *(bytes<0>*)<sym> = t235;

    // 0x1801c348a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x22;
    *(uint8_t*)0x7fff001fee0e = 0x1d;
    *(uint8_t*)0x7fff001fee0d = 0x5f;
    *(uint8_t*)0x7fff001fee0c = 0x92;
    *(uint8_t*)0x7fff001fee0b = 0xe0;
    *(uint8_t*)0x7fff001fee0a = 0xe2;
    *(uint8_t*)0x7fff001fee09 = 0xc6;
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x1801c3502: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3580;

    // 0x1801c362a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x88992ab20e881fa9;

    // 0x1801c3734: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x892cffa9f3cf8bba;

    // 0x1801c3769: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4296;

    // 0x1801c3855: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4580;

    // 0x1801c38a0: cmp r13, rcx
    *(bytes<0>*)<sym> = t236;

    // 0x1801c39a8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0xbd;
    *(uint8_t*)0x7fff001fee43 = 0xb2;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v4829;

    // 0x1801c39ac: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v4979;

    // 0x1801c39d0: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5053;

    // 0x1801c39e7: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t237;
    *(uint8_t*)0x7fff001feec6 = t238;
    *(uint8_t*)0x7fff001feec5 = t239;
    *(uint8_t*)0x7fff001feec4 = t240;
    *(uint8_t*)0x7fff001feec3 = t241;
    *(uint8_t*)0x7fff001feec2 = t242;
    *(uint8_t*)0x7fff001feec1 = t243;
    *(uint64_t*)0x7fff001feec0 = v5088;

    // 0x1801c3a01: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t244;
    *(uint8_t*)0x7fff001feee6 = t245;
    *(uint8_t*)0x7fff001feee5 = t246;
    *(uint8_t*)0x7fff001feee4 = t247;
    *(uint8_t*)0x7fff001feee3 = t248;
    *(uint8_t*)0x7fff001feee2 = t249;
    *(uint8_t*)0x7fff001feee1 = t250;
    *(uint64_t*)0x7fff001feee0 = v5123;

    // 0x1801c3a17: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t251;
    *(uint8_t*)0x7fff001fef0e = t252;
    *(uint8_t*)0x7fff001fef0d = t253;
    *(uint8_t*)0x7fff001fef0c = t254;
    *(uint8_t*)0x7fff001fef0b = t255;
    *(uint8_t*)0x7fff001fef0a = t256;
    *(uint8_t*)0x7fff001fef09 = t257;
    *(uint64_t*)0x7fff001fef08 = v5156;

    // 0x1801c3a3e: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5219;

    // 0x1801c3a56: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5248;

    // 0x1803ed964: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ed969;

    // 0x1803ed971: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ed976;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t258;
    *(uint8_t*)0x7fff001feff6 = t259;
    *(uint8_t*)0x7fff001feff5 = t260;
    *(uint8_t*)0x7fff001feff4 = t261;
    *(uint8_t*)0x7fff001feff3 = t262;
    *(uint8_t*)0x7fff001feff2 = t263;
    *(uint8_t*)0x7fff001feff1 = t264;
    *(uint64_t*)0x7fff001feff0 = v5371;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t265;
    *(uint8_t*)0x7fff001fefee = t266;
    *(uint8_t*)0x7fff001fefed = t267;
    *(uint8_t*)0x7fff001fefec = t268;
    *(uint8_t*)0x7fff001fefeb = t269;
    *(uint8_t*)0x7fff001fefea = t270;
    *(uint8_t*)0x7fff001fefe9 = t271;
    *(uint64_t*)0x7fff001fefe8 = v5375;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t272;
    *(uint8_t*)0x7fff001fefe6 = t273;
    *(uint8_t*)0x7fff001fefe5 = t274;
    *(uint8_t*)0x7fff001fefe4 = t275;
    *(uint8_t*)0x7fff001fefe3 = t276;
    *(uint8_t*)0x7fff001fefe2 = t277;
    *(uint8_t*)0x7fff001fefe1 = t278;
    *(uint64_t*)0x7fff001fefe0 = v5395;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5385;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t279;
    *(uint8_t*)0x7fff001fefd6 = t280;
    *(uint8_t*)0x7fff001fefd5 = t281;
    *(uint8_t*)0x7fff001fefd4 = t282;
    *(uint8_t*)0x7fff001fefd3 = t283;
    *(uint8_t*)0x7fff001fefd2 = t284;
    *(uint8_t*)0x7fff001fefd1 = t285;
    *(uint64_t*)0x7fff001fefd0 = v5391;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t286;
    *(uint8_t*)0x7fff001fefce = t287;
    *(uint8_t*)0x7fff001fefcd = t288;
    *(uint8_t*)0x7fff001fefcc = t289;
    *(uint8_t*)0x7fff001fefcb = t290;
    *(uint8_t*)0x7fff001fefca = t291;
    *(uint8_t*)0x7fff001fefc9 = t292;
    *(uint64_t*)0x7fff001fefc8 = v5349;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t293;
    *(uint8_t*)0x7fff001fefc6 = t294;
    *(uint8_t*)0x7fff001fefc5 = t295;
    *(uint8_t*)0x7fff001fefc4 = t296;
    *(uint8_t*)0x7fff001fefc3 = t297;
    *(uint8_t*)0x7fff001fefc2 = t298;
    *(uint8_t*)0x7fff001fefc1 = t299;
    *(uint64_t*)0x7fff001fefc0 = v5405;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t300;
    *(uint8_t*)0x7fff001fefbe = t301;
    *(uint8_t*)0x7fff001fefbd = t302;
    *(uint8_t*)0x7fff001fefbc = t303;
    *(uint8_t*)0x7fff001fefbb = t304;
    *(uint8_t*)0x7fff001fefba = t305;
    *(uint8_t*)0x7fff001fefb9 = t306;
    *(uint64_t*)0x7fff001fefb8 = v5383;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v5531;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v5531;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
    *(uint64_t*)0x7fff001fefb0 = v5533;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v5636;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v5578;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t314;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5655;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t316;
    *(uint8_t*)0x7fff001fefa6 = t317;
    *(uint8_t*)0x7fff001fefa5 = t318;
    *(uint8_t*)0x7fff001fefa4 = t319;
    *(uint8_t*)0x7fff001fefa3 = t320;
    *(uint8_t*)0x7fff001fefa2 = t321;
    *(uint8_t*)0x7fff001fefa1 = t322;
    *(uint64_t*)0x7fff001fefa0 = v5377;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x57523b773efa9e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x57523b773efa9e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;
```
