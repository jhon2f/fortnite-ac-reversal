# Devirtualized pseudocode — chain driver_14041a6ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041a6ec` |
| seed | `0xe9a5ef2441c2ae0f` |
| insns_emulated | `4000` |
| expected_insns | `1263` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1176 |
| raw mem_writes | 6641 |
| stmts after lifting | 7817 |
| constant-only writes before fold | 6972 |
| constant-only writes after fold  | 6972 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 6230 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff090
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14e8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2050), 0x1)
    t2 = zext<?>(v2968)
    t3 = concat(extract<63:8>(v2969), 0x1)
    t4 = (v2997 ^ v2995)
    t5 = (v2999 * v2995)
    t6 = (v3010 >> 0x3c)
    t7 = (v3019 >> 0x20)
    t8 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
    t9 = (v3028 ^ v3006)
   t10 = (v3062 * v2995)
   t11 = (v3075 ^ v3073)
   t12 = (v3079 * v3073)
   t13 = (v3090 >> 0x3c)
   t14 = (v3099 >> 0x20)
   t15 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t16 = (v3108 ^ v3086)
   t17 = (v3115 * v3073)
   t18 = (v3122 ^ v3069)
   t19 = (v2792 ^ v3133)
   t20 = (v3146 * v3133)
   t21 = (v3157 >> 0x3c)
   t22 = (v3166 >> 0x20)
   t23 = (v3168 >> (zext<64>(extract<7:0>(v3159)) & 0x3f))
   t24 = (v3182 ^ v3126)
   t25 = (v3175 ^ v3153)
   t26 = (v3202 * v3133)
   t27 = (v3209 ^ v3069)
   t28 = (v3233 ^ v3231)
   t29 = (v3235 * v3231)
   t30 = (v3246 >> 0x3c)
   t31 = (v3255 >> 0x20)
   t32 = (v3257 >> (zext<64>(extract<7:0>(v3248)) & 0x3f))
   t33 = (v3271 ^ v3213)
   t34 = (v3264 ^ v3242)
   t35 = (v3291 * v3231)
   t36 = (v3298 ^ v3069)
   t37 = (v3309 ^ v3302)
   t38 = (v3684 ^ v3682)
   t39 = (v3686 * v3682)
   t40 = (v3697 >> 0x3c)
   t41 = (v3706 >> 0x20)
   t42 = (v3708 >> (zext<64>(extract<7:0>(v3699)) & 0x3f))
   t43 = (v3715 ^ v3693)
   t44 = (v3722 * v3682)
   t45 = (v3735 ^ v3733)
   t46 = (v3737 * v3733)
   t47 = (v3748 >> 0x3c)
   t48 = (v3757 >> 0x20)
   t49 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t50 = (v3766 ^ v3744)
   t51 = (v3773 * v3733)
   t52 = (v3729 ^ v3780)
   t53 = concat(0x0, ((v3810 == 1) ? 0x1 : 0x0))
   t54 = (v3820 ^ v3818)
   t55 = (v3833 * v3818)
   t56 = (v3844 >> 0x3c)
   t57 = (v3853 >> 0x20)
   t58 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
   t59 = (v3862 ^ v3840)
   t60 = (v3869 * v3818)
   t61 = (v3876 ^ v3780)
   t62 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t63 = (v3680 ^ v3928)
   t64 = (v3930 * v3928)
   t65 = (v3941 >> 0x3c)
   t66 = (v3950 >> 0x20)
   t67 = (v3952 >> (zext<64>(extract<7:0>(v3943)) & 0x3f))
   t68 = (v3959 ^ v3937)
   t69 = (v3966 * v3928)
   t70 = concat(0x0, (((v3810 == 1) ? 0x1 : 0x0) & ((v3913 == 1) ? 0x1 : 0x0)))
   t71 = (v3973 ^ v3780)
   t72 = concat(0x0, ((v4013 == 1) ? 0x1 : 0x0))
   t73 = (v4157 | v3311)
   t74 = (v4159 | v3273)
   t75 = concat(extract<63:8>(v4166), ((v4171 == 0) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v4166), (((v4171 == 0) ? 0x1 : 0x0) | 0x1))
   t77 = concat(extract<63:8>(v4166), ((((v4171 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd))
   t78 = zext<?>(v4190)
   t79 = (v4200 * v4193)
   t80 = (v4206 + v4202)
   t81 = (v4216 * v4193)
   t82 = (v4222 + v4218)
   t83 = (v4208 * v2053)
   t84 = (v4224 * v2055)
   t85 = (v5202 - v6028)
   t86 = (v6050 - v6042)
   t87 = (v6082 - v6064)
   t88 = (v7481 | v3184)
   t89 = (v7483 | v3311)
   t90 = concat(0x0, ((v7524 == 1) ? 0x1 : 0x0))
   t91 = (v7541 ^ v7539)
   t92 = (v7543 * v7539)
   t93 = (v7554 >> 0x3c)
   t94 = (v7563 >> 0x20)
   t95 = (v7565 >> (zext<64>(extract<7:0>(v7556)) & 0x3f))
   t96 = (v7572 ^ v7550)
   t97 = (v7579 * v7539)
   t98 = (v7586 ^ v3069)
   t99 = (v7626 + v7618)
  t100 = (v7782 ^ v7780)
  t101 = (v7784 * v7780)
  t102 = (v7795 >> 0x3c)
  t103 = (v7804 >> 0x20)
  t104 = (v7806 >> (zext<64>(extract<7:0>(v7797)) & 0x3f))
  t105 = (v7813 ^ v7791)
  t106 = (v7820 * v7780)
  t107 = (v7827 ^ v3780)
  t108 = (v7904 + v7896)
  t109 = (v8045 + v8053)
  t110 = (v8067 * v8053)
  t111 = (v8069 + v8073)
  t112 = (v8173 * v8175)
  t113 = (v8175 - v8181)
  t114 = (v8230 - v8222)
  t115 = (v8177 - v8222)
  t116 = (v8291 * v8293)
  t117 = (v8352 * v8326)
  t118 = (v8386 * v8326)
  t119 = (v8456 - v8458)
  t120 = (v8460 - v8449)
  t121 = (v8478 + v8476)
  t122 = zext<?>(v8653)
  t123 = concat(extract<63:8>(v8654), (((v4013 == 1) ? 0x1 : 0x0) & ((v3810 == 1) ? 0x1 : 0x0)))
  t124 = concat(extract<63:8>(v8654), 0x0)
  t125 = (v8798 + v8806)
  t126 = (v8814 * v8806)
  t127 = concat(extract<63:8>(v8806), 0x0)
  t128 = (v8824 * v8822)
  t129 = (v8826 + v8830)
  t130 = (v8816 + v8830)
  t131 = (v8919 + v7590)
  t132 = (v9025 + v9017)
  t133 = extract<63:56>(v2048)
  t134 = extract<55:48>(v2048)
  t135 = extract<47:40>(v2048)
  t136 = extract<39:32>(v2048)
  t137 = extract<31:24>(v2048)
  t138 = extract<23:16>(v2048)
  t139 = extract<15:8>(v2048)
  t140 = extract<63:56>(v2050)
  t141 = extract<55:48>(v2050)
  t142 = extract<47:40>(v2050)
  t143 = extract<39:32>(v2050)
  t144 = extract<31:24>(v2050)
  t145 = extract<23:16>(v2050)
  t146 = extract<15:8>(v2050)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2058)
  t155 = extract<55:48>(v2058)
  t156 = extract<47:40>(v2058)
  t157 = extract<39:32>(v2058)
  t158 = extract<31:24>(v2058)
  t159 = extract<23:16>(v2058)
  t160 = extract<15:8>(v2058)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2051)
  t169 = extract<55:48>(v2051)
  t170 = extract<47:40>(v2051)
  t171 = extract<39:32>(v2051)
  t172 = extract<31:24>(v2051)
  t173 = extract<23:16>(v2051)
  t174 = extract<15:8>(v2051)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2057)
  t190 = extract<55:48>(v2057)
  t191 = extract<47:40>(v2057)
  t192 = extract<39:32>(v2057)
  t193 = extract<31:24>(v2057)
  t194 = extract<23:16>(v2057)
  t195 = extract<15:8>(v2057)
  t196 = extract<63:56>(v2403)
  t197 = extract<55:48>(v2403)
  t198 = extract<47:40>(v2403)
  t199 = extract<39:32>(v2403)
  t200 = extract<31:24>(v2403)
  t201 = extract<23:16>(v2403)
  t202 = extract<15:8>(v2403)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2049)
  t211 = extract<55:48>(v2049)
  t212 = extract<47:40>(v2049)
  t213 = extract<39:32>(v2049)
  t214 = extract<31:24>(v2049)
  t215 = extract<23:16>(v2049)
  t216 = extract<15:8>(v2049)
  t217 = extract<31:0>(v2882)
  t218 = extract<63:56>(v2792)
  t219 = extract<55:48>(v2792)
  t220 = extract<47:40>(v2792)
  t221 = extract<39:32>(v2792)
  t222 = extract<31:24>(v2792)
  t223 = extract<23:16>(v2792)
  t224 = extract<15:8>(v2792)
  t225 = extract<63:56>(v3184)
  t226 = extract<55:48>(v3184)
  t227 = extract<47:40>(v3184)
  t228 = extract<39:32>(v3184)
  t229 = extract<31:24>(v3184)
  t230 = extract<23:16>(v3184)
  t231 = extract<15:8>(v3184)
  t232 = extract<63:56>(v3069)
  t233 = extract<55:48>(v3069)
  t234 = extract<47:40>(v3069)
  t235 = extract<39:32>(v3069)
  t236 = extract<31:24>(v3069)
  t237 = extract<23:16>(v3069)
  t238 = extract<15:8>(v3069)
  t239 = extract<63:56>(v3273)
  t240 = extract<55:48>(v3273)
  t241 = extract<47:40>(v3273)
  t242 = extract<39:32>(v3273)
  t243 = extract<31:24>(v3273)
  t244 = extract<23:16>(v3273)
  t245 = extract<15:8>(v3273)
  t246 = extract<63:56>(v3311)
  t247 = extract<55:48>(v3311)
  t248 = extract<47:40>(v3311)
  t249 = extract<39:32>(v3311)
  t250 = extract<31:24>(v3311)
  t251 = extract<23:16>(v3311)
  t252 = extract<15:8>(v3311)
  t253 = (v3795 - v3802)
  t254 = ((v3810 == 1) ? 0x1 : 0x0)
  t255 = extract<63:56>(v3680)
  t256 = extract<55:48>(v3680)
  t257 = extract<47:40>(v3680)
  t258 = extract<39:32>(v3680)
  t259 = extract<31:24>(v3680)
  t260 = extract<23:16>(v3680)
  t261 = extract<15:8>(v3680)
  t262 = extract<63:56>(v3780)
  t263 = extract<55:48>(v3780)
  t264 = extract<47:40>(v3780)
  t265 = extract<39:32>(v3780)
  t266 = extract<31:24>(v3780)
  t267 = extract<23:16>(v3780)
  t268 = extract<15:8>(v3780)
  t269 = (v3880 - v3898)
  t270 = (v3991 - v3998)
  t271 = ((v4013 == 1) ? 0x1 : 0x0)
  t272 = extract<31:0>(v4015)
  t273 = ((((v4171 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd)
  t274 = zext<?>(v4189)
  t275 = extract<63:56>(v4232)
  t276 = extract<55:48>(v4232)
  t277 = extract<47:40>(v4232)
  t278 = extract<39:32>(v4232)
  t279 = extract<31:24>(v4232)
  t280 = extract<23:16>(v4232)
  t281 = extract<15:8>(v4232)
  t282 = extract<63:56>(v4247)
  t283 = extract<55:48>(v4247)
  t284 = extract<47:40>(v4247)
  t285 = extract<39:32>(v4247)
  t286 = extract<31:24>(v4247)
  t287 = extract<23:16>(v4247)
  t288 = extract<15:8>(v4247)
  t289 = extract<63:56>(v4275)
  t290 = extract<55:48>(v4275)
  t291 = extract<47:40>(v4275)
  t292 = extract<39:32>(v4275)
  t293 = extract<31:24>(v4275)
  t294 = extract<23:16>(v4275)
  t295 = extract<15:8>(v4275)
  t296 = extract<63:56>(v4288)
  t297 = extract<55:48>(v4288)
  t298 = extract<47:40>(v4288)
  t299 = extract<39:32>(v4288)
  t300 = extract<31:24>(v4288)
  t301 = extract<23:16>(v4288)
  t302 = extract<15:8>(v4288)
  t303 = extract<63:56>(v4301)
  t304 = extract<55:48>(v4301)
  t305 = extract<47:40>(v4301)
  t306 = extract<39:32>(v4301)
  t307 = extract<31:24>(v4301)
  t308 = extract<23:16>(v4301)
  t309 = extract<15:8>(v4301)
  t310 = extract<63:56>(v4327)
  t311 = extract<55:48>(v4327)
  t312 = extract<47:40>(v4327)
  t313 = extract<39:32>(v4327)
  t314 = extract<31:24>(v4327)
  t315 = extract<23:16>(v4327)
  t316 = extract<15:8>(v4327)
  t317 = extract<63:56>(v4340)
  t318 = extract<55:48>(v4340)
  t319 = extract<47:40>(v4340)
  t320 = extract<39:32>(v4340)
  t321 = extract<31:24>(v4340)
  t322 = extract<23:16>(v4340)
  t323 = extract<15:8>(v4340)
  t324 = extract<63:56>(v4379)
  t325 = extract<55:48>(v4379)
  t326 = extract<47:40>(v4379)
  t327 = extract<39:32>(v4379)
  t328 = extract<31:24>(v4379)
  t329 = extract<23:16>(v4379)
  t330 = extract<15:8>(v4379)
  t331 = extract<63:56>(v7590)
  t332 = extract<55:48>(v7590)
  t333 = extract<47:40>(v7590)
  t334 = extract<39:32>(v7590)
  t335 = extract<31:24>(v7590)
  t336 = extract<23:16>(v7590)
  t337 = extract<15:8>(v7590)
  t338 = extract<63:56>(v8272)
  t339 = extract<55:48>(v8272)
  t340 = extract<47:40>(v8272)
  t341 = extract<39:32>(v8272)
  t342 = extract<31:24>(v8272)
  t343 = extract<23:16>(v8272)
  t344 = extract<15:8>(v8272)
  t345 = extract<63:56>(v8303)
  t346 = extract<55:48>(v8303)
  t347 = extract<47:40>(v8303)
  t348 = extract<39:32>(v8303)
  t349 = extract<31:24>(v8303)
  t350 = extract<23:16>(v8303)
  t351 = extract<15:8>(v8303)
  t352 = extract<63:56>(v8426)
  t353 = extract<55:48>(v8426)
  t354 = extract<47:40>(v8426)
  t355 = extract<39:32>(v8426)
  t356 = extract<31:24>(v8426)
  t357 = extract<23:16>(v8426)
  t358 = extract<15:8>(v8426)
  t359 = extract<63:56>(v8600)
  t360 = extract<55:48>(v8600)
  t361 = extract<47:40>(v8600)
  t362 = extract<39:32>(v8600)
  t363 = extract<31:24>(v8600)
  t364 = extract<23:16>(v8600)
  t365 = extract<15:8>(v8600)
  t366 = extract<63:56>(v8750)
  t367 = extract<55:48>(v8750)
  t368 = extract<47:40>(v8750)
  t369 = extract<39:32>(v8750)
  t370 = extract<31:24>(v8750)
  t371 = extract<23:16>(v8750)
  t372 = extract<15:8>(v8750)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142929e5a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14152a921: mov rbp, rsp
    rbp = v2770;

    // 0x14152a92b: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x14152a930: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14152a938: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14152a98a: setb r8b
    r8 = t1;

    // 0x14152a9a4: mov rsi, rdx
    rsi = v2905;

    // 0x14152a9d6: mov ecx, r8d
    rcx = t2;

    // 0x14152a9d9: or cl, sil
    rcx = t3;

    // 0x14152a9e3: imul rdx, rax
    rdx = v2960;

    // 0x14152a9f1: mov r8, r9
    r8 = v2792;

    // 0x14152a9f4: xor r8, rdi
    r8 = t4;

    // 0x14152a9f7: imul r8, rdi
    r8 = t5;

    // 0x14152a9fb: mov rcx, r8
    rcx = v3006;

    // 0x14152a9fe: shr rcx, 0x3c
    rcx = t6;

    // 0x14152aa02: mov rax, r8
    rax = v3006;

    // 0x14152aa05: shr rax, 0x20
    rax = t7;

    // 0x14152aa09: shr rax, cl
    rax = t8;

    // 0x14152aa16: xor rax, r8
    rax = t9;

    // 0x14152aa19: imul rax, rdi
    rax = t10;

    // 0x14152aa27: mov r8, r9
    r8 = v2792;

    // 0x14152aa2a: mov r10, r9
    r10 = v2792;

    // 0x14152aa2d: xor r8, rdx
    r8 = t11;

    // 0x14152aa30: imul r8, rdx
    r8 = t12;

    // 0x14152aa34: mov rcx, r8
    rcx = v3086;

    // 0x14152aa37: shr rcx, 0x3c
    rcx = t13;

    // 0x14152aa3b: mov rdi, r8
    rdi = v3086;

    // 0x14152aa3e: shr rdi, 0x20
    rdi = t14;

    // 0x14152aa42: shr rdi, cl
    rdi = t15;

    // 0x14152aa45: xor rdi, r8
    rdi = t16;

    // 0x14152aa48: imul rdi, rdx
    rdi = t17;

    // 0x14152aa4c: xor rdi, rax
    rdi = t18;

    // 0x14152aa60: xor r9, r8
    r9 = t19;

    // 0x14152aa63: imul r9, r8
    r9 = t20;

    // 0x14152aa67: mov rcx, r9
    rcx = v3153;

    // 0x14152aa6a: shr rcx, 0x3c
    rcx = t21;

    // 0x14152aa6e: mov rdx, r9
    rdx = v3153;

    // 0x14152aa71: shr rdx, 0x20
    rdx = t22;

    // 0x14152aa75: shr rdx, cl
    rdx = t23;

    // 0x14152aa82: xor rcx, rdi
    rcx = t24;

    // 0x14152aa89: xor rdx, r9
    rdx = t25;

    // 0x14152aa8c: imul rdx, r8
    rdx = t26;

    // 0x14152aa90: xor rdx, rax
    rdx = t27;

    // 0x14152aaa4: mov r8, r10
    r8 = v3077;

    // 0x14152aaa7: xor r8, rdi
    r8 = t28;

    // 0x14152aaaa: imul r8, rdi
    r8 = t29;

    // 0x14152aaae: mov rcx, r8
    rcx = v3242;

    // 0x14152aab1: shr rcx, 0x3c
    rcx = t30;

    // 0x14152aab5: mov r9, r8
    r9 = v3242;

    // 0x14152aab8: shr r9, 0x20
    r9 = t31;

    // 0x14152aabc: shr r9, cl
    r9 = t32;

    // 0x14152aac9: xor rcx, rdx
    rcx = t33;

    // 0x14152aad3: xor r9, r8
    r9 = t34;

    // 0x14152aad6: imul r9, rdi
    r9 = t35;

    // 0x14152aada: xor r9, rax
    r9 = t36;

    // 0x14152aae7: xor rax, r9
    rax = t37;

    // 0x14152aaee: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14152ab00: mov r8, rax
    r8 = v3329;

    // 0x14152ab03: xor r8, rdi
    r8 = v3331;

    // 0x14152ab0a: mov rcx, r8
    rcx = v3342;

    // 0x14152ab11: mov rdx, r8
    rdx = v3342;

    // 0x14152ab25: mov r10, rax
    r10 = v3329;

    // 0x14152ab28: mov rbx, rax
    rbx = v3329;

    // 0x14152ab2b: xor r10, r9
    r10 = v3371;

    // 0x14152ab32: mov rcx, r10
    rcx = v3384;

    // 0x14152ab39: mov rax, r10
    rax = v3384;

    // 0x14152ab72: mov r8, rbx
    r8 = v3375;

    // 0x14152ab75: xor r8, rdx
    r8 = v3451;

    // 0x14152ab7c: mov rcx, r8
    rcx = v3473;

    // 0x14152ab83: mov r9, r8
    r9 = v3473;

    // 0x14152abbf: mov r13, r11
    r13 = v2796;

    // 0x14152abdc: mov r8, rbx
    r8 = v3375;

    // 0x14152abdf: xor r8, rdi
    r8 = v3592;

    // 0x14152abe6: mov rcx, r8
    rcx = v3603;

    // 0x14152abed: mov r10, r8
    r10 = v3603;

    // 0x14152ac1b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14152ac2d: mov r10, rdx
    r10 = v3680;

    // 0x14152ac30: xor r10, rdi
    r10 = t38;

    // 0x14152ac33: imul r10, rdi
    r10 = t39;

    // 0x14152ac37: mov rcx, r10
    rcx = v3693;

    // 0x14152ac3a: shr rcx, 0x3c
    rcx = t40;

    // 0x14152ac3e: mov r8, r10
    r8 = v3693;

    // 0x14152ac41: shr r8, 0x20
    r8 = t41;

    // 0x14152ac45: shr r8, cl
    r8 = t42;

    // 0x14152ac48: xor r8, r10
    r8 = t43;

    // 0x14152ac4b: imul r8, rdi
    r8 = t44;

    // 0x14152ac59: mov r10, rdx
    r10 = v3680;

    // 0x14152ac5c: xor r10, rdi
    r10 = t45;

    // 0x14152ac5f: imul r10, rdi
    r10 = t46;

    // 0x14152ac63: mov rcx, r10
    rcx = v3744;

    // 0x14152ac66: shr rcx, 0x3c
    rcx = t47;

    // 0x14152ac6a: mov rax, r10
    rax = v3744;

    // 0x14152ac6d: shr rax, 0x20
    rax = t48;

    // 0x14152ac71: shr rax, cl
    rax = t49;

    // 0x14152ac74: xor rax, r10
    rax = t50;

    // 0x14152ac77: imul rax, rdi
    rax = t51;

    // 0x14152ac7b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2859;

    // 0x14152ac85: xor r8, rax
    r8 = t52;

    // 0x14152ac95: sete bl
    rbx = t53;

    // 0x14152aca5: mov r10, rdx
    r10 = v3680;

    // 0x14152acaf: xor r10, r8
    r10 = t54;

    // 0x14152acb2: imul r10, r8
    r10 = t55;

    // 0x14152acb6: mov rcx, r10
    rcx = v3840;

    // 0x14152acb9: shr rcx, 0x3c
    rcx = t56;

    // 0x14152acbd: mov r11, r10
    r11 = v3840;

    // 0x14152acc0: shr r11, 0x20
    r11 = t57;

    // 0x14152acc4: shr r11, cl
    r11 = t58;

    // 0x14152acc7: xor r11, r10
    r11 = t59;

    // 0x14152acca: imul r11, r8
    r11 = t60;

    // 0x14152acce: xor r11, rax
    r11 = t61;

    // 0x14152ace8: sete r8b
    r8 = t62;

    // 0x14152acfd: xor rdx, rdi
    rdx = t63;

    // 0x14152ad00: imul rdx, rdi
    rdx = t64;

    // 0x14152ad04: mov rcx, rdx
    rcx = v3937;

    // 0x14152ad07: shr rcx, 0x3c
    rcx = t65;

    // 0x14152ad0b: mov r11, rdx
    r11 = v3937;

    // 0x14152ad0e: shr r11, 0x20
    r11 = t66;

    // 0x14152ad12: shr r11, cl
    r11 = t67;

    // 0x14152ad15: xor r11, rdx
    r11 = t68;

    // 0x14152ad18: imul r11, rdi
    r11 = t69;

    // 0x14152ad1c: and bl, r8b
    rbx = t70;

    // 0x14152ad22: xor r11, rax
    r11 = t71;

    // 0x14152ad34: sete al
    rax = t72;

    // 0x14152ad5f: mov rdi, r15
    rdi = v4026;

    // 0x14152ad62: or rdi, rdx
    rdi = v4064;

    // 0x14152ad74: or rax, rcx
    rax = v4046;

    // 0x14152ad77: or rax, rdi
    rax = v4079;

    // 0x14152ad8f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3184;

    // 0x14152ad93: or rdx, qword ptr [rbp - 0x48]
    rdx = t73;

    // 0x14152ad97: or rdx, qword ptr [rbp - 0x98]
    rdx = t74;

    // 0x14152ad9e: setne dl
    rdx = t75;

    // 0x14152ada1: or dl, bl
    rdx = t76;

    // 0x14152ada3: and dl, cl
    rdx = t77;

    // 0x14152ada5: movzx ecx, dl
    rcx = t78;

    // 0x14152ada8: or rcx, rax
    rcx = v4191;

    // 0x14152adb5: imul rdx, rcx
    rdx = t79;

    // 0x14152adc3: add rsi, rdx
    rsi = t80;

    // 0x14152add0: imul rdx, rcx
    rdx = t81;

    // 0x14152adde: add rax, rdx
    rax = t82;

    // 0x14152ade1: imul rsi, qword ptr [r12 + 0xf8]
    rsi = t83;

    // 0x14152adf1: imul rax, qword ptr [r12 + 0x100]
    rax = t84;

    // 0x14152ae01: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14152ae09: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14152ae15: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x14152ae21: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14152ae30: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14152ae3f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14152ae4e: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14152ae7b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14152ae94: mov rax, qword ptr [rbp - 0x58]
    rax = v3043;

    // 0x14152aeaa: mov r14, qword ptr [rbp - 0x40]
    r14 = v2920;

    // 0x14152aeae: mov rcx, r14
    rcx = v4410;

    // 0x14152aec1: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4424;

    // 0x14152aec6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x14152af2d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2829;

    // 0x14152af35: mov rcx, r14
    rcx = v4410;

    // 0x14152af3b: sub rcx, rdx
    rcx = v4552;

    // 0x14152af4e: add rax, rdx
    rax = v4578;

    // 0x14152af51: mov r11, qword ptr [rbp - 0x28]
    r11 = v2907;

    // 0x14152af59: add rax, rsi
    rax = v4586;

    // 0x14152af7d: mov rsi, rdx
    rsi = v4610;

    // 0x14152afa1: mov r10, rsi
    r10 = v4645;

    // 0x14152afab: add rdx, rcx
    rdx = v4671;

    // 0x14152afae: mov r9, rcx
    r9 = v4671;

    // 0x14152afe0: mov rdx, rax
    rdx = v4737;

    // 0x14152aff7: mov rdx, r14
    rdx = v4410;

    // 0x14152affd: sub rdx, rsi
    rdx = v4770;

    // 0x14152b010: add rcx, rsi
    rcx = v4796;

    // 0x14152b017: add rcx, rdi
    rcx = v4804;

    // 0x14152b02b: add rdx, r15
    rdx = v4288;

    // 0x14152b032: add rdx, r9
    rdx = v4700;

    // 0x14152b050: mov rdx, r14
    rdx = v4410;

    // 0x14152b06a: add rcx, rsi
    rcx = v4911;

    // 0x14152b096: mov rdx, r14
    rdx = v4410;

    // 0x14152b0b0: add rcx, rsi
    rcx = v4986;

    // 0x14152b0dc: mov rdx, r14
    rdx = v4410;

    // 0x14152b0f6: add rcx, rsi
    rcx = v5061;

    // 0x14152b122: mov rdx, r14
    rdx = v4410;

    // 0x14152b139: mov r15, r8
    r15 = v4544;

    // 0x14152b13f: add rcx, rsi
    rcx = v5138;

    // 0x14152b15e: mov rcx, r14
    rcx = v4410;

    // 0x14152b16e: mov rdx, rbx
    rdx = v4436;

    // 0x14152b177: mov rax, r14
    rax = v4410;

    // 0x14152b17a: mov rbx, r14
    rbx = v4410;

    // 0x14152b17d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4508;

    // 0x14152b191: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2978;

    // 0x14152b195: imul r14, rsi
    r14 = v5226;

    // 0x14152b1a4: mov rdi, rdx
    rdi = v5192;

    // 0x14152b1b4: mov rax, qword ptr [rax + r12]
    rax = v4476;

    // 0x14152b1c2: imul rdx, rsi
    rdx = v5269;

    // 0x14152b1d7: imul rax, rsi
    rax = v5285;

    // 0x14152b1f9: mov rdx, rcx
    rdx = v5319;

    // 0x14152b20a: sub rcx, rdx
    rcx = v5349;

    // 0x14152b210: add r9, rdx
    r9 = v5365;

    // 0x14152b217: add r9, rcx
    r9 = v5373;

    // 0x14152b2eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v2829;

    // 0x14152b320: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3559;

    // 0x14152b33b: mov r13, qword ptr [rbp - 0x80]
    r13 = v2859;

    // 0x14152b343: mov rsi, qword ptr [rdx + rax]
    rsi = v4476;

    // 0x14152b351: mov rcx, rsi
    rcx = v5832;

    // 0x14152b354: mov r8, rsi
    r8 = v5832;

    // 0x14152b366: mov rdi, rcx
    rdi = v5873;

    // 0x14152b370: mov rdi, r8
    rdi = v5847;

    // 0x14152b3a9: mov rcx, r12
    rcx = v5971;

    // 0x14152b3af: mov r14, qword ptr [rbp - 0x18]
    r14 = v2978;

    // 0x14152b3b3: imul rcx, r14
    rcx = v5975;

    // 0x14152b3c7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x14152b3de: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4301;

    // 0x14152b3e5: sub r10, rdi
    r10 = t85;

    // 0x14152b3ec: add r10, rdi
    r10 = v6028;

    // 0x14152b3ef: mov rdi, r12
    rdi = v5971;

    // 0x14152b3f2: sub rdi, r10
    rdi = t86;

    // 0x14152b3fa: add rdi, r10
    rdi = v6042;

    // 0x14152b408: mov rcx, r8
    rcx = v5847;

    // 0x14152b40b: sub rcx, rdi
    rcx = t87;

    // 0x14152b421: mov r10, r9
    r10 = v6096;

    // 0x14152b43a: or rcx, r10
    rcx = v6109;

    // 0x14152b43d: mov rdi, r9
    rdi = v6096;

    // 0x14152b454: or rcx, rdx
    rcx = v6196;

    // 0x14152b45a: imul r12, r14
    r12 = v6219;

    // 0x14152b45e: mov r8, r14
    r8 = v5983;

    // 0x14152b538: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3559;

    // 0x14152b53f: mov r12, qword ptr [rbp - 0x40]
    r12 = v2920;

    // 0x14152b543: mov rcx, r12
    rcx = v6581;

    // 0x14152b556: imul rdx, r8
    rdx = v6595;

    // 0x14152b55a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2794;

    // 0x14152b59a: mov r11, rsi
    r11 = v6572;

    // 0x14152b5ad: mov r14, qword ptr [rbp - 0x10]
    r14 = v2829;

    // 0x14152b5c6: sub rsi, rdx
    rsi = v6702;

    // 0x14152b5d1: sub rcx, rdx
    rcx = v6716;

    // 0x14152b5d7: add rax, rdx
    rax = v6732;

    // 0x14152b5da: sub rcx, rsi
    rcx = v6724;

    // 0x14152b5dd: add rax, rsi
    rax = v6740;

    // 0x14152b5e8: add rax, rcx
    rax = v6756;

    // 0x14152b5eb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4288;

    // 0x14152b5f2: sub rcx, r9
    rcx = v6784;

    // 0x14152b5f9: add rcx, r9
    rcx = v6096;

    // 0x14152b60c: mov r10, r9
    r10 = v6096;

    // 0x14152b625: or rdx, r10
    rdx = v6819;

    // 0x14152b647: or rbx, rdx
    rbx = v6906;

    // 0x14152b64a: mov rdx, rbx
    rdx = v6922;

    // 0x14152b64d: sub rdx, rcx
    rdx = v6929;

    // 0x14152b654: add rdx, rcx
    rdx = v6798;

    // 0x14152b672: mov rdx, r12
    rdx = v6581;

    // 0x14152b68e: imul rcx, rdx
    rcx = v6985;

    // 0x14152b6ee: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3375;

    // 0x14152b6f5: mov rsi, r15
    rsi = v7120;

    // 0x14152b6f8: xor rsi, rax
    rsi = v7118;

    // 0x14152b6ff: mov rcx, rsi
    rcx = v7131;

    // 0x14152b706: mov rdx, rsi
    rdx = v7131;

    // 0x14152b71a: mov r9, r15
    r9 = v7120;

    // 0x14152b71d: xor r9, rdi
    r9 = v7160;

    // 0x14152b724: mov rcx, r9
    rcx = v7171;

    // 0x14152b72b: mov r10, r9
    r10 = v7171;

    // 0x14152b75d: mov rdi, r15
    rdi = v7120;

    // 0x14152b760: xor rdi, rsi
    rdi = v7239;

    // 0x14152b767: mov rcx, rdi
    rcx = v7250;

    // 0x14152b76e: mov r9, rdi
    r9 = v7250;

    // 0x14152b799: mov r9, r15
    r9 = v7120;

    // 0x14152b79c: xor r9, rsi
    r9 = v7306;

    // 0x14152b7a3: mov rcx, r9
    rcx = v7317;

    // 0x14152b7aa: mov r10, r9
    r10 = v7317;

    // 0x14152b7de: mov r9, r15
    r9 = v7120;

    // 0x14152b7e1: xor r9, rdi
    r9 = v7389;

    // 0x14152b7e8: mov rcx, r9
    rcx = v7400;

    // 0x14152b7ef: mov r10, r9
    r10 = v7400;

    // 0x14152b81a: mov rdx, rcx
    rdx = v7461;

    // 0x14152b821: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3273;

    // 0x14152b828: or rcx, qword ptr [rbp - 0x50]
    rcx = t88;

    // 0x14152b833: mov rsi, r14
    rsi = v6686;

    // 0x14152b843: sub rdx, rax
    rdx = v7505;

    // 0x14152b84a: or rcx, qword ptr [rbp - 0x48]
    rcx = t89;

    // 0x14152b853: sete cl
    rcx = t90;

    // 0x14152b858: mov r9, rcx
    r9 = v7530;

    // 0x14152b865: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2792;

    // 0x14152b86c: xor r11, r10
    r11 = t91;

    // 0x14152b86f: imul r11, r10
    r11 = t92;

    // 0x14152b873: mov rcx, r11
    rcx = v7550;

    // 0x14152b876: shr rcx, 0x3c
    rcx = t93;

    // 0x14152b87a: mov rsi, r11
    rsi = v7550;

    // 0x14152b87d: shr rsi, 0x20
    rsi = t94;

    // 0x14152b881: shr rsi, cl
    rsi = t95;

    // 0x14152b884: xor rsi, r11
    rsi = t96;

    // 0x14152b887: imul rsi, r10
    rsi = t97;

    // 0x14152b88b: xor rsi, qword ptr [rbp - 0xd8]
    rsi = t98;

    // 0x14152b896: add rdx, rax
    rdx = v7490;

    // 0x14152b899: mov rax, rsi
    rax = v7590;

    // 0x14152b89c: sub rax, rdx
    rax = v7616;

    // 0x14152b8a9: add rdi, rax
    rdi = t99;

    // 0x14152b8ac: mov r10, r15
    r10 = v7120;

    // 0x14152b8bd: xor r10, r11
    r10 = v7655;

    // 0x14152b8c4: mov rcx, r10
    rcx = v7664;

    // 0x14152b8cb: mov r14, r10
    r14 = v7664;

    // 0x14152b8d5: mov rsi, r9
    rsi = v7537;

    // 0x14152b8e0: add rdi, rdx
    rdi = v7608;

    // 0x14152b8fb: sub r10, rdi
    r10 = v7736;

    // 0x14152b8fe: mov r13, qword ptr [rbp - 0x30]
    r13 = v4097;

    // 0x14152b906: mov rcx, r14
    rcx = v7729;

    // 0x14152b909: sub rcx, rdi
    rcx = v7752;

    // 0x14152b90c: sub rcx, r10
    rcx = v7754;

    // 0x14152b926: mov r9, qword ptr [rbp - 0x110]
    r9 = v3680;

    // 0x14152b92d: xor r9, r15
    r9 = t100;

    // 0x14152b930: imul r9, r15
    r9 = t101;

    // 0x14152b934: mov rcx, r9
    rcx = v7791;

    // 0x14152b937: shr rcx, 0x3c
    rcx = t102;

    // 0x14152b93b: mov rdx, r9
    rdx = v7791;

    // 0x14152b93e: shr rdx, 0x20
    rdx = t103;

    // 0x14152b942: shr rdx, cl
    rdx = t104;

    // 0x14152b945: xor rdx, r9
    rdx = t105;

    // 0x14152b948: imul rdx, r15
    rdx = t106;

    // 0x14152b94c: xor rdx, qword ptr [rbp - 0x108]
    rdx = t107;

    // 0x14152b953: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4026;

    // 0x14152b962: add r15, rdi
    r15 = v7710;

    // 0x14152b965: mov rcx, rdx
    rcx = v7831;

    // 0x14152b968: sub rcx, rdi
    rcx = v7854;

    // 0x14152b96b: sub rcx, r10
    rcx = v7856;

    // 0x14152b96e: sub rcx, r11
    rcx = v7864;

    // 0x14152b97b: sub r10, r15
    r10 = v7880;

    // 0x14152b97e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4064;

    // 0x14152b989: sub rcx, r10
    rcx = v7872;

    // 0x14152b996: add r11, rcx
    r11 = t108;

    // 0x14152b999: add r15, qword ptr [rbp - 0x68]
    r15 = v4262;

    // 0x14152b99d: add r15, r10
    r15 = v7914;

    // 0x14152b9ad: mov rax, qword ptr [rbp - 0x60]
    rax = v4046;

    // 0x14152b9b5: add rdi, r11
    rdi = v7932;

    // 0x14152b9ce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4456;

    // 0x14152b9e5: or rsi, r8
    rsi = v7498;

    // 0x14152b9f0: add r11, r10
    r11 = v7974;

    // 0x14152b9f3: mov r10, r12
    r10 = v7838;

    // 0x14152b9f6: mov rcx, r12
    rcx = v7838;

    // 0x14152b9f9: or r10, r13
    r10 = v7746;

    // 0x14152ba09: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4275;

    // 0x14152ba10: lea r12, [r15 + r13]
    r12 = t109;

    // 0x14152ba30: imul rbx, r13
    rbx = t110;

    // 0x14152ba34: sub r15, r12
    r15 = v8045;

    // 0x14152ba3a: add rbx, r15
    rbx = t111;

    // 0x14152ba3d: add r12, r11
    r12 = v8024;

    // 0x14152ba44: sub rbx, r10
    rbx = v8089;

    // 0x14152ba47: add r12, r10
    r12 = v8097;

    // 0x14152ba57: mov r12, rax
    r12 = v7940;

    // 0x14152ba5e: add r10, rbx
    r10 = v8127;

    // 0x14152ba61: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2673;

    // 0x14152ba79: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2792;

    // 0x14152ba80: imul r10, rbx
    r10 = t112;

    // 0x14152ba84: mov rax, qword ptr [rbp - 0x100]
    rax = v4340;

    // 0x14152ba8b: sub rbx, rax
    rbx = t113;

    // 0x14152ba8e: mov r15, qword ptr [rbp - 0x30]
    r15 = v4097;

    // 0x14152ba92: or r8, r15
    r8 = v8191;

    // 0x14152ba95: or r8, qword ptr [rbp - 0x18]
    r8 = v7537;

    // 0x14152ba99: mov rdi, r8
    rdi = v8200;

    // 0x14152ba9c: mov r11, r8
    r11 = v8200;

    // 0x14152ba9f: or r11, rcx
    r11 = v8034;

    // 0x14152baa6: add rbx, rax
    rbx = v8181;

    // 0x14152baa9: mov rax, qword ptr [rbp - 0x20]
    rax = v5847;

    // 0x14152baad: sub rax, rbx
    rax = t114;

    // 0x14152bab4: sub r10, rbx
    r10 = t115;

    // 0x14152bab7: add rbx, rax
    rbx = v8222;

    // 0x14152baba: sub r10, rax
    r10 = v8244;

    // 0x14152bac1: add r10, rbx
    r10 = v8252;

    // 0x14152bad2: mov rax, qword ptr [rbp - 0xa0]
    rax = v4288;

    // 0x14152bad9: imul r8, rax
    r8 = t116;

    // 0x14152bae1: add r8, rax
    r8 = v8293;

    // 0x14152bae8: mov r9, qword ptr [rbp - 0x10]
    r9 = v8002;

    // 0x14152baec: mov r8, r9
    r8 = v8322;

    // 0x14152baef: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4301;

    // 0x14152bb16: add r10, rcx
    r10 = v8326;

    // 0x14152bb23: imul r8, rcx
    r8 = t117;

    // 0x14152bb27: add r8, rbx
    r8 = v8354;

    // 0x14152bb2e: add r10, r8
    r10 = v8344;

    // 0x14152bb31: sub rbx, r8
    rbx = v8340;

    // 0x14152bb3e: imul r8, rcx
    r8 = t118;

    // 0x14152bb42: add r8, rbx
    r8 = v8388;

    // 0x14152bb45: mov r15, qword ptr [rbp - 0x130]
    r15 = v4079;

    // 0x14152bb50: add r10, rbx
    r10 = v8370;

    // 0x14152bb53: sub r8, rbx
    r8 = v8392;

    // 0x14152bb5a: add r8, r10
    r8 = v8406;

    // 0x14152bb6e: mov r13, qword ptr [rbp - 0x70]
    r13 = v3559;

    // 0x14152bb75: mov r10, qword ptr [rbp - 0x118]
    r10 = v4327;

    // 0x14152bb7c: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x14152bb80: sub r10, rax
    r10 = t119;

    // 0x14152bb83: sub r10, r8
    r10 = t120;

    // 0x14152bb86: mov rbx, r10
    rbx = v8468;

    // 0x14152bb93: add r10, rbx
    r10 = t121;

    // 0x14152bb96: mov rcx, rdi
    rcx = v8207;

    // 0x14152bb99: or rcx, r15
    rcx = v8400;

    // 0x14152bb9c: or rcx, r12
    rcx = v8135;

    // 0x14152bbb3: add r10, rcx
    r10 = v8518;

    // 0x14152bbd2: mov rax, qword ptr [rbp - 0x58]
    rax = v7120;

    // 0x14152bbd6: sub rax, rdi
    rax = v8559;

    // 0x14152bbe1: add rdi, qword ptr [rbp - 0xf0]
    rdi = v4671;

    // 0x14152bbe8: add rdi, rax
    rdi = v8569;

    // 0x14152bbf2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4232;

    // 0x14152bc00: mov r10, qword ptr [rbp - 0x120]
    r10 = v4366;

    // 0x14152bc18: mov r15, qword ptr [rbp - 0x128]
    r15 = v4353;

    // 0x14152bc32: mov ebx, dword ptr [rbp - 0x84]
    rbx = t122;

    // 0x14152bc38: and bl, byte ptr [rbp - 4]
    rbx = t123;

    // 0x14152bc3b: and bl, byte ptr [rbp - 0x80]
    rbx = t124;

    // 0x14152bc41: mov r10, qword ptr [rbp - 0x160]
    r10 = v3915;

    // 0x14152bc53: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4064;

    // 0x14152bc68: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4026;

    // 0x14152bc6f: or r8, r12
    r8 = v8703;

    // 0x14152bc72: or r8, r10
    r8 = v8712;

    // 0x14152bc79: imul r8, rdi
    r8 = v8637;

    // 0x14152bc85: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4247;

    // 0x14152bc8c: mov rcx, rsi
    rcx = v8149;

    // 0x14152bcbe: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4379;

    // 0x14152bcc5: lea rdi, [r10 + rbx]
    rdi = t125;

    // 0x14152bcd7: imul r11, rbx
    r11 = t126;

    // 0x14152bcde: mov bl, al
    rbx = t127;

    // 0x14152bcea: imul r15, rbx
    r15 = t128;

    // 0x14152bcee: sub r10, rdi
    r10 = v8798;

    // 0x14152bcf1: add r15, r10
    r15 = t129;

    // 0x14152bcf4: add r11, r10
    r11 = t130;

    // 0x14152bcf7: add rdi, r8
    rdi = v8789;

    // 0x14152bcfa: mov r10, r9
    r10 = v8690;

    // 0x14152bd01: sub r11, r15
    r11 = v8846;

    // 0x14152bd04: add rdi, r15
    rdi = v8854;

    // 0x14152bd14: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4046;

    // 0x14152bd1c: add r8, r11
    r8 = v8886;

    // 0x14152bd30: add rdi, qword ptr [rbp - 0x50]
    rdi = t131;

    // 0x14152bd43: sub rsi, rdi
    rsi = v8933;

    // 0x14152bd46: mov r11, qword ptr [rbp - 0x30]
    r11 = v4097;

    // 0x14152bd4e: add rsi, rdi
    rsi = v8929;

    // 0x14152bd51: sub r14, rsi
    r14 = v7729;

    // 0x14152bd6f: sub r8, rsi
    r8 = v8979;

    // 0x14152bd72: sub r8, rdi
    r8 = v8981;

    // 0x14152bd79: sub rdx, rsi
    rdx = v7831;

    // 0x14152bd7c: sub rdx, rdi
    rdx = v9001;

    // 0x14152bd7f: sub rdx, r8
    rdx = v9009;

    // 0x14152bd8c: add rax, rdx
    rax = t132;

    // 0x14152bd8f: add rsi, qword ptr [rbp - 0x68]
    rsi = v4262;

    // 0x14152bd93: add rsi, rdi
    rsi = v9035;

    // 0x14152bd96: add rsi, r8
    rsi = v9043;

    // 0x14152bdaa: add rdx, rax
    rdx = v9061;

    // 0x14152bdbe: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7461;

    // 0x14152bdde: add rdx, rsi
    rdx = v9106;

    // 0x14152bde6: sub rsi, rdx
    rsi = v9102;

    // 0x14152bdf3: add rdi, rsi
    rdi = v9128;

    // 0x14152bdfa: sub rsi, rdi
    rsi = v9120;

    // 0x14152be07: add r8, rsi
    r8 = v9150;

    // 0x14152be0e: sub rsi, r8
    rsi = v9142;

    // 0x14152be1b: add r9, rsi
    r9 = v9172;

    // 0x14152be22: sub rsi, r9
    rsi = v9164;

    // 0x14152be2f: add r10, rsi
    r10 = v9194;

    // 0x14152be36: add rax, qword ptr [rbp - 0x168]
    rax = v4314;

    // 0x14152be3d: add rax, rdx
    rax = v9208;

    // 0x14152be40: add rax, rdi
    rax = v9216;

    // 0x14152be43: add rax, r8
    rax = v9224;

    // 0x14152be46: add rax, r9
    rax = v9232;

    // 0x14152be49: add rax, r10
    rax = v9240;

    // 0x14152be5d: mov r12, rcx
    r12 = v8752;

    // 0x14152be67: pop rbp
    rbp = v2057;

    // 0x1403f72e2: mov rsp, r12
    rsp = v9274;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8141;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8272;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8303;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8426;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8526;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8581;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8600;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8750;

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
    rdx = v8900;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f72f2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t133;
    *(uint8_t*)0x7fff001fee4e = t134;
    *(uint8_t*)0x7fff001fee4d = t135;
    *(uint8_t*)0x7fff001fee4c = t136;
    *(uint8_t*)0x7fff001fee4b = t137;
    *(uint8_t*)0x7fff001fee4a = t138;
    *(uint8_t*)0x7fff001fee49 = t139;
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
    *(uint8_t*)0x7fff001fee77 = t140;
    *(uint8_t*)0x7fff001fee76 = t141;
    *(uint8_t*)0x7fff001fee75 = t142;
    *(uint8_t*)0x7fff001fee74 = t143;
    *(uint8_t*)0x7fff001fee73 = t144;
    *(uint8_t*)0x7fff001fee72 = t145;
    *(uint8_t*)0x7fff001fee71 = t146;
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
    *(uint8_t*)0x7fff001fee97 = t147;
    *(uint8_t*)0x7fff001fee96 = t148;
    *(uint8_t*)0x7fff001fee95 = t149;
    *(uint8_t*)0x7fff001fee94 = t150;
    *(uint8_t*)0x7fff001fee93 = t151;
    *(uint8_t*)0x7fff001fee92 = t152;
    *(uint8_t*)0x7fff001fee91 = t153;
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
    *(uint8_t*)0x7fff001feecf = t154;
    *(uint8_t*)0x7fff001feece = t155;
    *(uint8_t*)0x7fff001feecd = t156;
    *(uint8_t*)0x7fff001feecc = t157;
    *(uint8_t*)0x7fff001feecb = t158;
    *(uint8_t*)0x7fff001feeca = t159;
    *(uint8_t*)0x7fff001feec9 = t160;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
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
    *(uint8_t*)0x7fff001fef2f = t168;
    *(uint8_t*)0x7fff001fef2e = t169;
    *(uint8_t*)0x7fff001fef2d = t170;
    *(uint8_t*)0x7fff001fef2c = t171;
    *(uint8_t*)0x7fff001fef2b = t172;
    *(uint8_t*)0x7fff001fef2a = t173;
    *(uint8_t*)0x7fff001fef29 = t174;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t175;
    *(uint8_t*)0x7fff001fef3e = t176;
    *(uint8_t*)0x7fff001fef3d = t177;
    *(uint8_t*)0x7fff001fef3c = t178;
    *(uint8_t*)0x7fff001fef3b = t179;
    *(uint8_t*)0x7fff001fef3a = t180;
    *(uint8_t*)0x7fff001fef39 = t181;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t182;
    *(uint8_t*)0x7fff001fef46 = t183;
    *(uint8_t*)0x7fff001fef45 = t184;
    *(uint8_t*)0x7fff001fef44 = t185;
    *(uint8_t*)0x7fff001fef43 = t186;
    *(uint8_t*)0x7fff001fef42 = t187;
    *(uint8_t*)0x7fff001fef41 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef97 = t196;
    *(uint8_t*)0x7fff001fef96 = t197;
    *(uint8_t*)0x7fff001fef95 = t198;
    *(uint8_t*)0x7fff001fef94 = t199;
    *(uint8_t*)0x7fff001fef93 = t200;
    *(uint8_t*)0x7fff001fef92 = t201;
    *(uint8_t*)0x7fff001fef91 = t202;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t203;
    *(uint8_t*)0x7fff001fef9e = t204;
    *(uint8_t*)0x7fff001fef9d = t205;
    *(uint8_t*)0x7fff001fef9c = t206;
    *(uint8_t*)0x7fff001fef9b = t207;
    *(uint8_t*)0x7fff001fef9a = t208;
    *(uint8_t*)0x7fff001fef99 = t209;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t210;
    *(uint8_t*)0x7fff001fefb6 = t211;
    *(uint8_t*)0x7fff001fefb5 = t212;
    *(uint8_t*)0x7fff001fefb4 = t213;
    *(uint8_t*)0x7fff001fefb3 = t214;
    *(uint8_t*)0x7fff001fefb2 = t215;
    *(uint8_t*)0x7fff001fefb1 = t216;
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

    // 0x14041a703: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142929e6b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142929e7c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14152a920: push rbp
    *(uint8_t*)0x7fff001fee37 = t189;
    *(uint8_t*)0x7fff001fee36 = t190;
    *(uint8_t*)0x7fff001fee35 = t191;
    *(uint8_t*)0x7fff001fee34 = t192;
    *(uint8_t*)0x7fff001fee33 = t193;
    *(uint8_t*)0x7fff001fee32 = t194;
    *(uint8_t*)0x7fff001fee31 = t195;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14152a94a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xab987cc0b4fbcd2d;

    // 0x14152a94d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14152a95d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdd04b18fc17060ac;

    // 0x14152a963: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x14152a973: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9e14763be878e662;

    // 0x14152a979: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2859;

    // 0x14152a987: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdd04b18fc17060ab;

    // 0x14152a99e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xab987cc0b4fbcd2e;

    // 0x14152a9be: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2920;

    // 0x14152a9c2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x14152a9d6: mov ecx, r8d
    *(bytes<0>*)<sym> = t217;

    // 0x14152a9df: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2978;

    // 0x14152aa12: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3043;

    // 0x14152aa59: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t218;
    *(uint8_t*)0x7fff001fed7e = t219;
    *(uint8_t*)0x7fff001fed7d = t220;
    *(uint8_t*)0x7fff001fed7c = t221;
    *(uint8_t*)0x7fff001fed7b = t222;
    *(uint8_t*)0x7fff001fed7a = t223;
    *(uint8_t*)0x7fff001fed79 = t224;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14152aa85: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t225;
    *(uint8_t*)0x7fff001fede6 = t226;
    *(uint8_t*)0x7fff001fede5 = t227;
    *(uint8_t*)0x7fff001fede4 = t228;
    *(uint8_t*)0x7fff001fede3 = t229;
    *(uint8_t*)0x7fff001fede2 = t230;
    *(uint8_t*)0x7fff001fede1 = t231;
    *(uint64_t*)0x7fff001fede0 = v3184;

    // 0x14152aa93: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t232;
    *(uint8_t*)0x7fff001fed5e = t233;
    *(uint8_t*)0x7fff001fed5d = t234;
    *(uint8_t*)0x7fff001fed5c = t235;
    *(uint8_t*)0x7fff001fed5b = t236;
    *(uint8_t*)0x7fff001fed5a = t237;
    *(uint8_t*)0x7fff001fed59 = t238;
    *(uint64_t*)0x7fff001fed58 = v3069;

    // 0x14152aacc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t239;
    *(uint8_t*)0x7fff001fed9e = t240;
    *(uint8_t*)0x7fff001fed9d = t241;
    *(uint8_t*)0x7fff001fed9c = t242;
    *(uint8_t*)0x7fff001fed9b = t243;
    *(uint8_t*)0x7fff001fed9a = t244;
    *(uint8_t*)0x7fff001fed99 = t245;
    *(uint64_t*)0x7fff001fed98 = v3273;

    // 0x14152aaea: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t246;
    *(uint8_t*)0x7fff001fedee = t247;
    *(uint8_t*)0x7fff001feded = t248;
    *(uint8_t*)0x7fff001fedec = t249;
    *(uint8_t*)0x7fff001fedeb = t250;
    *(uint8_t*)0x7fff001fedea = t251;
    *(uint8_t*)0x7fff001fede9 = t252;
    *(uint64_t*)0x7fff001fede8 = v3311;

    // 0x14152ab6b: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3375;

    // 0x14152ab94: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xfd;
    *(uint8_t*)0x7fff001fecee = 0xfe;
    *(uint8_t*)0x7fff001feced = 0xd8;
    *(uint8_t*)0x7fff001fecec = 0x49;
    *(uint8_t*)0x7fff001feceb = 0x83;
    *(uint8_t*)0x7fff001fecea = 0xd8;
    *(uint8_t*)0x7fff001fece9 = 0xa0;
    *(uint64_t*)0x7fff001fece8 = v3431;

    // 0x14152abc2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2907;

    // 0x14152ac14: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x49eec4f51134fe1a;

    // 0x14152ac92: cmp r8, rcx
    *(bytes<0>*)<sym> = t253;

    // 0x14152ac98: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t254;
    *(uint8_t*)0x7fff001fee2c = t254;

    // 0x14152aca8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t255;
    *(uint8_t*)0x7fff001fed26 = t256;
    *(uint8_t*)0x7fff001fed25 = t257;
    *(uint8_t*)0x7fff001fed24 = t258;
    *(uint8_t*)0x7fff001fed23 = t259;
    *(uint8_t*)0x7fff001fed22 = t260;
    *(uint8_t*)0x7fff001fed21 = t261;
    *(uint64_t*)0x7fff001fed20 = v3680;

    // 0x14152acd1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t262;
    *(uint8_t*)0x7fff001fed2e = t263;
    *(uint8_t*)0x7fff001fed2d = t264;
    *(uint8_t*)0x7fff001fed2c = t265;
    *(uint8_t*)0x7fff001fed2b = t266;
    *(uint8_t*)0x7fff001fed2a = t267;
    *(uint8_t*)0x7fff001fed29 = t268;
    *(uint64_t*)0x7fff001fed28 = v3780;

    // 0x14152ace5: cmp r11, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x14152acec: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3915;

    // 0x14152ad31: cmp r11, r8
    *(bytes<0>*)<sym> = t270;

    // 0x14152ad37: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t271;
    *(uint32_t*)0x7fff001fedac = t272;

    // 0x14152ad44: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4026;

    // 0x14152ad50: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4046;

    // 0x14152ad58: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4064;

    // 0x14152ad65: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4079;

    // 0x14152ad70: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4097;

    // 0x14152ad7a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4117;

    // 0x14152ad87: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xdc;

    // 0x14152ada5: movzx ecx, dl
    *(bytes<0>*)<sym> = t273;
    *(bytes<0>*)<sym> = t274;

    // 0x14152adea: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t275;
    *(uint8_t*)0x7fff001fecfe = t276;
    *(uint8_t*)0x7fff001fecfd = t277;
    *(uint8_t*)0x7fff001fecfc = t278;
    *(uint8_t*)0x7fff001fecfb = t279;
    *(uint8_t*)0x7fff001fecfa = t280;
    *(uint8_t*)0x7fff001fecf9 = t281;
    *(uint64_t*)0x7fff001fecf8 = v4232;

    // 0x14152adfa: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t282;
    *(uint8_t*)0x7fff001fecde = t283;
    *(uint8_t*)0x7fff001fecdd = t284;
    *(uint8_t*)0x7fff001fecdc = t285;
    *(uint8_t*)0x7fff001fecdb = t286;
    *(uint8_t*)0x7fff001fecda = t287;
    *(uint8_t*)0x7fff001fecd9 = t288;
    *(uint64_t*)0x7fff001fecd8 = v4247;

    // 0x14152ae05: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb0;
    *(uint8_t*)0x7fff001fedce = 0x26;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0xf4;
    *(uint8_t*)0x7fff001fedcb = 0xf;
    *(uint8_t*)0x7fff001fedca = 0x52;
    *(uint8_t*)0x7fff001fedc9 = 0x92;
    *(uint64_t*)0x7fff001fedc8 = v4262;

    // 0x14152ae0e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t289;
    *(uint8_t*)0x7fff001fed3e = t290;
    *(uint8_t*)0x7fff001fed3d = t291;
    *(uint8_t*)0x7fff001fed3c = t292;
    *(uint8_t*)0x7fff001fed3b = t293;
    *(uint8_t*)0x7fff001fed3a = t294;
    *(uint8_t*)0x7fff001fed39 = t295;
    *(uint64_t*)0x7fff001fed38 = v4275;

    // 0x14152ae1a: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t296;
    *(uint8_t*)0x7fff001fed96 = t297;
    *(uint8_t*)0x7fff001fed95 = t298;
    *(uint8_t*)0x7fff001fed94 = t299;
    *(uint8_t*)0x7fff001fed93 = t300;
    *(uint8_t*)0x7fff001fed92 = t301;
    *(uint8_t*)0x7fff001fed91 = t302;
    *(uint64_t*)0x7fff001fed90 = v4288;

    // 0x14152ae29: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t303;
    *(uint8_t*)0x7fff001feda6 = t304;
    *(uint8_t*)0x7fff001feda5 = t305;
    *(uint8_t*)0x7fff001feda4 = t306;
    *(uint8_t*)0x7fff001feda3 = t307;
    *(uint8_t*)0x7fff001feda2 = t308;
    *(uint8_t*)0x7fff001feda1 = t309;
    *(uint64_t*)0x7fff001feda0 = v4301;

    // 0x14152ae38: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v4314;

    // 0x14152ae47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t310;
    *(uint8_t*)0x7fff001fed1e = t311;
    *(uint8_t*)0x7fff001fed1d = t312;
    *(uint8_t*)0x7fff001fed1c = t313;
    *(uint8_t*)0x7fff001fed1b = t314;
    *(uint8_t*)0x7fff001fed1a = t315;
    *(uint8_t*)0x7fff001fed19 = t316;
    *(uint64_t*)0x7fff001fed18 = v4327;

    // 0x14152ae56: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t317;
    *(uint8_t*)0x7fff001fed36 = t318;
    *(uint8_t*)0x7fff001fed35 = t319;
    *(uint8_t*)0x7fff001fed34 = t320;
    *(uint8_t*)0x7fff001fed33 = t321;
    *(uint8_t*)0x7fff001fed32 = t322;
    *(uint8_t*)0x7fff001fed31 = t323;
    *(uint64_t*)0x7fff001fed30 = v4340;

    // 0x14152ae65: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4353;

    // 0x14152ae74: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4366;

    // 0x14152ae83: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t324;
    *(uint8_t*)0x7fff001fece6 = t325;
    *(uint8_t*)0x7fff001fece5 = t326;
    *(uint8_t*)0x7fff001fece4 = t327;
    *(uint8_t*)0x7fff001fece3 = t328;
    *(uint8_t*)0x7fff001fece2 = t329;
    *(uint8_t*)0x7fff001fece1 = t330;
    *(uint64_t*)0x7fff001fece0 = v4379;

    // 0x14152ae98: mov word ptr [rcx + rax], r14w
    *(uint16_t*)0x7fff001fecb0 = 0xa600;

    // 0x14152aedd: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xe;
    *(uint8_t*)0x7fff001fed56 = 0x72;
    *(uint8_t*)0x7fff001fed55 = 0x9d;
    *(uint8_t*)0x7fff001fed54 = 0x86;
    *(uint8_t*)0x7fff001fed53 = 0x39;
    *(uint8_t*)0x7fff001fed52 = 0xbf;
    *(uint8_t*)0x7fff001fed51 = 0xc2;
    *(uint64_t*)0x7fff001fed50 = v4456;

    // 0x14152aefb: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fecb0 = v4476;

    // 0x14152af19: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4508;

    // 0x14152af79: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4626;

    // 0x14152afa4: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xfb;
    *(uint8_t*)0x7fff001fed4e = 0x7b;
    *(uint8_t*)0x7fff001fed4d = 0x5c;
    *(uint8_t*)0x7fff001fed4c = 0x37;
    *(uint8_t*)0x7fff001fed4b = 0x4f;
    *(uint8_t*)0x7fff001fed4a = 0xe4;
    *(uint8_t*)0x7fff001fed49 = 0x61;
    *(uint64_t*)0x7fff001fed48 = v4645;

    // 0x14152afb1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4671;

    // 0x14152afc2: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v4692;

    // 0x14152b027: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4826;

    // 0x14152b03f: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4857;

    // 0x14152b086: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x14152b0cc: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x21;
    *(uint32_t*)0x7fff001ff040 = 0x21;

    // 0x14152b112: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x14152b15b: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x7;
    *(uint32_t*)0x7fff001ff030 = 0x7;

    // 0x14152b199: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14152b1e5: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x70;
    *(uint8_t*)0x7fff001fedc6 = 0x88;
    *(uint8_t*)0x7fff001fedc5 = 0xeb;
    *(uint8_t*)0x7fff001fedc4 = 0x87;
    *(uint8_t*)0x7fff001fedc3 = 0x47;
    *(uint8_t*)0x7fff001fedc2 = 0x6d;
    *(uint8_t*)0x7fff001fedc1 = 0xa5;
    *(uint64_t*)0x7fff001fedc0 = v3559;

    // 0x14152b275: cmp dx, ax
    *(bytes<0>*)<sym> = 0xfc00;

    // 0x14152b27c: cmp ax, bx
    *(bytes<0>*)<sym> = 0xfffb;

    // 0x14152b2ae: cmp bx, si
    *(bytes<0>*)<sym> = 0xfb9f;

    // 0x14152b2bc: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x39f;

    // 0x14152b2cd: cmp si, r11w
    *(bytes<0>*)<sym> = 0x3b3;

    // 0x14152b305: mov dword ptr [rcx + r9], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x80;
    *(uint32_t*)0x7fff001ff028 = 0x80;

    // 0x14152b35d: cmp eax, 4
    *(bytes<0>*)<sym> = 0xd38600;

    // 0x14152b373: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x44;
    *(uint8_t*)0x7fff001fee16 = 0xb7;
    *(uint8_t*)0x7fff001fee15 = 0xb7;
    *(uint8_t*)0x7fff001fee14 = 0xf;
    *(uint8_t*)0x7fff001fee13 = 0xa9;
    *(uint8_t*)0x7fff001fee12 = 0xd3;
    *(uint8_t*)0x7fff001fee11 = 0x86;
    *(uint64_t*)0x7fff001fee10 = v5847;

    // 0x14152b37e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0xb70fa9;

    // 0x14152b405: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14152b42d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x4;

    // 0x14152b444: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152b4af: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152b4b7: cmp r14w, di
    *(bytes<0>*)<sym> = 0xfdb5;

    // 0x14152b4e9: cmp r14w, dx
    *(bytes<0>*)<sym> = 0xff3f;

    // 0x14152b4fa: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x73f;

    // 0x14152b50e: cmp dx, si
    *(bytes<0>*)<sym> = 0x1e2;

    // 0x14152b52a: mov dword ptr [r12 + rcx], eax
    *(uint32_t*)0x7fff001fecb0 = 0xa39c8bb5;

    // 0x14152b57c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fecb0 = v6627;

    // 0x14152b618: cmp edx, edi
    *(bytes<0>*)<sym> = 0x45;

    // 0x14152b62c: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152b661: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6943;

    // 0x14152b6a5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x1;
    *(uint8_t*)0x7fff001fed76 = 0x63;
    *(uint8_t*)0x7fff001fed75 = 0x91;
    *(uint8_t*)0x7fff001fed74 = 0xdd;
    *(uint8_t*)0x7fff001fed73 = 0x62;
    *(uint8_t*)0x7fff001fed72 = 0x16;
    *(uint8_t*)0x7fff001fed71 = 0xd4;
    *(uint64_t*)0x7fff001fed70 = v7026;

    // 0x14152b6bb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0xdc;
    *(uint8_t*)0x7fff001fedf5 = 0x49;
    *(uint8_t*)0x7fff001fedf4 = 0xba;
    *(uint8_t*)0x7fff001fedf3 = 0xcf;
    *(uint8_t*)0x7fff001fedf2 = 0x1a;
    *(uint8_t*)0x7fff001fedf1 = 0xc4;
    *(uint64_t*)0x7fff001fedf0 = v7053;

    // 0x14152b6c3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v7072;

    // 0x14152b6df: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0x4c;
    *(uint8_t*)0x7fff001fecb6 = 0xdc;
    *(uint8_t*)0x7fff001fecb5 = 0x49;
    *(uint8_t*)0x7fff001fecb4 = 0xba;
    *(uint8_t*)0x7fff001fecb3 = 0xcf;
    *(uint8_t*)0x7fff001fecb2 = 0x1a;
    *(uint8_t*)0x7fff001fecb1 = 0xc4;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffff4cdc49bacf1ac4ae;

    // 0x14152b80d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcfa645c03ea45bd2;

    // 0x14152b81d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7461;

    // 0x14152b892: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t331;
    *(uint8_t*)0x7fff001fede6 = t332;
    *(uint8_t*)0x7fff001fede5 = t333;
    *(uint8_t*)0x7fff001fede4 = t334;
    *(uint8_t*)0x7fff001fede3 = t335;
    *(uint8_t*)0x7fff001fede2 = t336;
    *(uint8_t*)0x7fff001fede1 = t337;
    *(uint64_t*)0x7fff001fede0 = v7590;

    // 0x14152b8af: add qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7120;

    // 0x14152b8d8: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7537;

    // 0x14152b9b8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x2d;
    *(uint8_t*)0x7fff001fedee = 0xdd;
    *(uint8_t*)0x7fff001feded = 0xe8;
    *(uint8_t*)0x7fff001fedec = 0xa3;
    *(uint8_t*)0x7fff001fedeb = 0xfd;
    *(uint8_t*)0x7fff001fedea = 0x33;
    *(uint8_t*)0x7fff001fede9 = 0xf4;
    *(uint64_t*)0x7fff001fede8 = v7946;

    // 0x14152b9e8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8002;

    // 0x14152ba68: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0x2d;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0xe8;
    *(uint8_t*)0x7fff001fee44 = 0xa3;
    *(uint8_t*)0x7fff001fee43 = 0xfd;
    *(uint8_t*)0x7fff001fee42 = 0x33;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v7946;

    // 0x14152ba6b: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v8141;

    // 0x14152bac4: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
    *(uint64_t*)0x7fff001fee70 = v8272;

    // 0x14152bae4: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
    *(uint64_t*)0x7fff001fee90 = v8303;

    // 0x14152bb5d: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t352;
    *(uint8_t*)0x7fff001feece = t353;
    *(uint8_t*)0x7fff001feecd = t354;
    *(uint8_t*)0x7fff001feecc = t355;
    *(uint8_t*)0x7fff001feecb = t356;
    *(uint8_t*)0x7fff001feeca = t357;
    *(uint8_t*)0x7fff001feec9 = t358;
    *(uint64_t*)0x7fff001feec8 = v8426;

    // 0x14152bbb6: mov qword ptr [rsi + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8526;

    // 0x14152bbeb: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8581;

    // 0x14152bbf9: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t359;
    *(uint8_t*)0x7fff001fef3e = t360;
    *(uint8_t*)0x7fff001fef3d = t361;
    *(uint8_t*)0x7fff001fef3c = t362;
    *(uint8_t*)0x7fff001fef3b = t363;
    *(uint8_t*)0x7fff001fef3a = t364;
    *(uint8_t*)0x7fff001fef39 = t365;
    *(uint64_t*)0x7fff001fef38 = v8600;

    // 0x14152bc32: mov ebx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t272;

    // 0x14152bc8f: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
    *(uint64_t*)0x7fff001fef40 = v8750;

    // 0x14152bc96: mov qword ptr [rsi + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8742;

    // 0x14152bc9d: mov qword ptr [rsi + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8734;

    // 0x14152bd1f: mov qword ptr [rsi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8900;

    // 0x14152bdad: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc2;
    *(uint8_t*)0x7fff001fefde = 0xc7;
    *(uint8_t*)0x7fff001fefdd = 0xf9;
    *(uint8_t*)0x7fff001fefdc = 0x73;
    *(uint8_t*)0x7fff001fefdb = 0x5c;
    *(uint8_t*)0x7fff001fefda = 0x5;
    *(uint8_t*)0x7fff001fefd9 = 0x9e;
    *(uint64_t*)0x7fff001fefd8 = v9073;

    // 0x1403f72e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1403f72ea;

    // 0x1403f72f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1403f72f6;

    // 0x14e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
