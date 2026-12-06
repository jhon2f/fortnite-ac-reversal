# Devirtualized pseudocode — chain driver_1403966fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403966fc` |
| seed | `0xaf93295d58d73e7e` |
| insns_emulated | `10000` |
| expected_insns | `1304` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa17d78b4509dfc2a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1233 |
| raw mem_writes | 18488 |
| stmts after lifting | 19721 |
| constant-only writes before fold | 18859 |
| constant-only writes after fold  | 18859 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 18144 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0xa17d78b4509db8b6
   rcx = 0x0
   rdx = 0x7fff001ff04c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa17d78b4509dfc2c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2931)
    t2 = zext<?>(v2934)
    t3 = zext<?>(v2963)
    t4 = zext<?>(v2966)
    t5 = zext<?>(v2975)
    t6 = zext<?>(v3006)
    t7 = concat(extract<63:16>(v2976), (extract<15:0>(v2975) + zext<?>(v3016)))
    t8 = zext<?>(v3030)
    t9 = zext<?>(v3039)
   t10 = zext<?>(v3047)
   t11 = (v3057 ^ v3055)
   t12 = (v3061 * v3055)
   t13 = (v3072 >> 0x3c)
   t14 = (v3081 >> 0x20)
   t15 = (v3083 >> (zext<64>(extract<7:0>(v3074)) & 0x3f))
   t16 = (v3048 ^ v3097)
   t17 = (v3099 * v3097)
   t18 = (v3110 >> 0x3c)
   t19 = (v3119 >> 0x20)
   t20 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t21 = (v3090 ^ v3068)
   t22 = (v3135 * v3055)
   t23 = (v3128 ^ v3106)
   t24 = (v3146 * v3097)
   t25 = (v3153 ^ v3142)
   t26 = concat(extract<63:8>(v3142), ((v3174 == 1) ? 0x1 : 0x0))
   t27 = (v3195 ^ v3182)
   t28 = (v3197 * v3182)
   t29 = (v3208 >> 0x3c)
   t30 = (v3217 >> 0x20)
   t31 = (v3219 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t32 = (v3226 ^ v3204)
   t33 = (v3233 * v3182)
   t34 = (v3240 ^ v3164)
   t35 = concat(0x0, ((v3279 == 1) ? 0x1 : 0x0))
   t36 = (v3298 ^ v3296)
   t37 = (v3300 * v3296)
   t38 = (v3311 >> 0x3c)
   t39 = (v3320 >> 0x20)
   t40 = (v3322 >> (zext<64>(extract<7:0>(v3313)) & 0x3f))
   t41 = (v3329 ^ v3307)
   t42 = (v3336 * v3296)
   t43 = zext<?>(v3347)
   t44 = concat(extract<63:8>(v3348), (((v3279 == 1) ? 0x1 : 0x0) & ((v3174 == 1) ? 0x1 : 0x0)))
   t45 = (v3343 ^ v3244)
   t46 = concat(0x0, ((v3372 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3386)
   t48 = zext<?>(v3389)
   t49 = (v2910 * v3390)
   t50 = (v3397 + v2857)
   t51 = (v3441 - v3437)
   t52 = (v3708 - v3437)
   t53 = (v3710 - v3559)
   t54 = (v3726 * v3401)
   t55 = (v3734 + v3718)
   t56 = (v3559 + v3437)
   t57 = (v4830 & v3437)
   t58 = (v3437 >> 0x24)
   t59 = (v5349 * v5423)
   t60 = (v5425 + v5429)
   t61 = (v5376 * v5423)
   t62 = (v5469 + v5429)
   t63 = (v5550 * v5423)
   t64 = (v5600 + v5523)
   t65 = (v6841 ^ v6839)
   t66 = (v6843 * v6839)
   t67 = (v6854 >> 0x3c)
   t68 = (v6863 >> 0x20)
   t69 = (v6865 >> (zext<64>(extract<7:0>(v6856)) & 0x3f))
   t70 = (v6872 ^ v6850)
   t71 = (v6914 * v6839)
   t72 = (v6921 ^ v3164)
   t73 = (v6998 + v6990)
   t74 = concat(extract<63:8>(v6990), 0x1)
   t75 = (v7120 & v7124)
   t76 = (v7133 | v7126)
   t77 = (v7142 * v7135)
   t78 = zext<?>(v7148)
   t79 = (v7122 - v7149)
   t80 = (v7096 ^ v3654)
   t81 = (v7173 - v7165)
   t82 = (v7144 - v7192)
   t83 = -(v7192)
   t84 = (v7332 * v7334)
   t85 = concat(extract<63:8>(v7315), 0x1)
   t86 = (v7436 * v7430)
   t87 = (v7438 + v7336)
   t88 = (v7334 * v7434)
   t89 = (v7430 * v7330)
   t90 = (v7454 + v7450)
   t91 = -(v7597)
   t92 = zext<?>(v7630)
   t93 = zext<?>(v7639)
   t94 = (v7648 * v7640)
   t95 = (v7650 - v7611)
   t96 = -(v7611)
   t97 = concat(extract<63:8>(v7678), 0x0)
   t98 = (v7822 - v7829)
   t99 = (v7839 + v7831)
  t100 = (v8044 * v8018)
  t101 = (v8050 * v8018)
  t102 = (v8128 - v8135)
  t103 = (v8145 + v8137)
  t104 = (v8159 * v8135)
  t105 = zext<?>(v8422)
  t106 = concat(extract<63:8>(v8423), 0x0)
  t107 = (v8788 & v8786)
  t108 = (v8797 | v8790)
  t109 = (v8806 * v8799)
  t110 = (v8808 + v8812)
  t111 = (v8812 + v8786)
  t112 = (v8976 - v8928)
  t113 = (v9004 + v9002)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2403)
  t178 = extract<55:48>(v2403)
  t179 = extract<47:40>(v2403)
  t180 = extract<39:32>(v2403)
  t181 = extract<31:24>(v2403)
  t182 = extract<23:16>(v2403)
  t183 = extract<15:8>(v2403)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2805)
  t199 = extract<55:48>(v2805)
  t200 = extract<47:40>(v2805)
  t201 = extract<39:32>(v2805)
  t202 = extract<31:24>(v2805)
  t203 = extract<23:16>(v2805)
  t204 = extract<15:8>(v2805)
  t205 = extract<31:0>(v2805)
  t206 = (v2931 & 0x1ffff)
  t207 = (v2963 - 0x27445c00)
  t208 = (extract<31:0>(v2805) >> 0x11)
  t209 = (v2966 & 0x1ffff)
  t210 = (v3006 - v2934)
  t211 = (extract<31:0>(v3022) - 0x13a3)
  t212 = (v3030 << 0x11)
  t213 = (v3039 | v3006)
  t214 = (v3157 - v3166)
  t215 = ((v3174 == 1) ? 0x1 : 0x0)
  t216 = extract<63:56>(v3059)
  t217 = extract<55:48>(v3059)
  t218 = extract<47:40>(v3059)
  t219 = extract<39:32>(v3059)
  t220 = extract<31:24>(v3047)
  t221 = extract<23:16>(v3047)
  t222 = extract<15:8>(v3047)
  t223 = extract<63:56>(v3164)
  t224 = extract<55:48>(v3164)
  t225 = extract<47:40>(v3164)
  t226 = extract<39:32>(v3164)
  t227 = extract<31:24>(v3164)
  t228 = extract<23:16>(v3164)
  t229 = extract<15:8>(v3164)
  t230 = (v3257 - v3264)
  t231 = extract<31:0>(v3283)
  t232 = (v3357 - v3364)
  t233 = ((v3372 == 1) ? 0x1 : 0x0)
  t234 = extract<31:0>(v3376)
  t235 = (((v3279 == 1) ? 0x1 : 0x0) & ((v3174 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v3385)
  t237 = (v3386 & extract<31:0>(v3376))
  t238 = extract<63:56>(v3390)
  t239 = extract<55:48>(v3390)
  t240 = extract<47:40>(v3390)
  t241 = extract<39:32>(v3390)
  t242 = extract<31:24>(v3389)
  t243 = extract<23:16>(v3389)
  t244 = extract<15:8>(v3389)
  t245 = extract<63:56>(v3576)
  t246 = extract<55:48>(v3576)
  t247 = extract<47:40>(v3576)
  t248 = extract<39:32>(v3576)
  t249 = extract<31:24>(v3576)
  t250 = extract<23:16>(v3576)
  t251 = extract<15:8>(v3576)
  t252 = extract<63:56>(v3589)
  t253 = extract<55:48>(v3589)
  t254 = extract<47:40>(v3589)
  t255 = extract<39:32>(v3589)
  t256 = extract<31:24>(v3589)
  t257 = extract<23:16>(v3589)
  t258 = extract<15:8>(v3589)
  t259 = extract<63:56>(v3615)
  t260 = extract<55:48>(v3615)
  t261 = extract<47:40>(v3615)
  t262 = extract<39:32>(v3615)
  t263 = extract<31:24>(v3615)
  t264 = extract<23:16>(v3615)
  t265 = extract<15:8>(v3615)
  t266 = extract<63:56>(v3641)
  t267 = extract<55:48>(v3641)
  t268 = extract<47:40>(v3641)
  t269 = extract<39:32>(v3641)
  t270 = extract<31:24>(v3641)
  t271 = extract<23:16>(v3641)
  t272 = extract<15:8>(v3641)
  t273 = extract<63:56>(v3654)
  t274 = extract<55:48>(v3654)
  t275 = extract<47:40>(v3654)
  t276 = extract<39:32>(v3654)
  t277 = extract<31:24>(v3654)
  t278 = extract<23:16>(v3654)
  t279 = extract<15:8>(v3654)
  t280 = extract<63:56>(v3693)
  t281 = extract<55:48>(v3693)
  t282 = extract<47:40>(v3693)
  t283 = extract<39:32>(v3693)
  t284 = extract<31:24>(v3693)
  t285 = extract<23:16>(v3693)
  t286 = extract<15:8>(v3693)
  t287 = extract<63:56>(v6925)
  t288 = extract<55:48>(v6925)
  t289 = extract<47:40>(v6925)
  t290 = extract<39:32>(v6925)
  t291 = extract<31:24>(v6925)
  t292 = extract<23:16>(v6925)
  t293 = extract<15:8>(v6925)
  t294 = extract<63:56>(v7315)
  t295 = extract<55:48>(v7315)
  t296 = extract<47:40>(v7315)
  t297 = extract<39:32>(v7315)
  t298 = extract<63:56>(v7480)
  t299 = extract<55:48>(v7480)
  t300 = extract<47:40>(v7480)
  t301 = extract<39:32>(v7480)
  t302 = extract<31:24>(v7480)
  t303 = extract<23:16>(v7480)
  t304 = extract<15:8>(v7480)
  t305 = (0x50c66940 + extract<31:0>(v7597))
  t306 = (v7630 + 0x547de84d)
  t307 = extract<63:56>(v7700)
  t308 = extract<55:48>(v7700)
  t309 = extract<47:40>(v7700)
  t310 = extract<39:32>(v7700)
  t311 = extract<31:24>(v7700)
  t312 = extract<23:16>(v7700)
  t313 = extract<15:8>(v7700)
  t314 = extract<63:56>(v7853)
  t315 = extract<55:48>(v7853)
  t316 = extract<47:40>(v7853)
  t317 = extract<39:32>(v7853)
  t318 = extract<31:24>(v7853)
  t319 = extract<23:16>(v7853)
  t320 = extract<15:8>(v7853)
  t321 = extract<63:56>(v8107)
  t322 = extract<55:48>(v8107)
  t323 = extract<47:40>(v8107)
  t324 = extract<39:32>(v8107)
  t325 = extract<31:24>(v8107)
  t326 = extract<23:16>(v8107)
  t327 = extract<15:8>(v8107)
  t328 = extract<63:56>(v8221)
  t329 = extract<55:48>(v8221)
  t330 = extract<47:40>(v8221)
  t331 = extract<39:32>(v8221)
  t332 = extract<31:24>(v8221)
  t333 = extract<23:16>(v8221)
  t334 = extract<15:8>(v8221)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff6cff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14054f2c5: mov rbp, rsp
    rbp = v2770;

    // 0x14054f2db: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14054f2e0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14054f2ec: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14054f306: mov r15, rcx
    r15 = v2839;

    // 0x14054f317: mov rax, rsi
    rax = v2845;

    // 0x14054f31d: mov r13, rax
    r13 = v2849;

    // 0x14054f331: mov rax, r8
    rax = v2807;

    // 0x14054f354: mov edx, r10d
    rdx = t1;

    // 0x14054f357: and edx, ecx
    rdx = t2;

    // 0x14054f365: mov r8d, r10d
    r8 = t3;

    // 0x14054f368: sub r8d, edi
    r8 = t4;

    // 0x14054f36b: shr r10d, 0x11
    r10 = t5;

    // 0x14054f379: and r8d, ecx
    r8 = t6;

    // 0x14054f37f: adc r10w, 0
    r10 = t7;

    // 0x14054f384: sub r10d, edi
    r10 = t8;

    // 0x14054f387: shl r10d, 0x11
    r10 = t9;

    // 0x14054f38b: or r10d, r8d
    r10 = t10;

    // 0x14054f398: mov rdi, r10
    rdi = v3048;

    // 0x14054f39b: mov r14, r10
    r14 = v3048;

    // 0x14054f39e: xor rdi, rdx
    rdi = t11;

    // 0x14054f3a1: imul rdi, rdx
    rdi = t12;

    // 0x14054f3a5: mov rcx, rdi
    rcx = v3068;

    // 0x14054f3a8: shr rcx, 0x3c
    rcx = t13;

    // 0x14054f3ac: mov rbx, rdi
    rbx = v3068;

    // 0x14054f3af: shr rbx, 0x20
    rbx = t14;

    // 0x14054f3b3: shr rbx, cl
    rbx = t15;

    // 0x14054f3c0: xor r10, r8
    r10 = t16;

    // 0x14054f3c3: imul r10, r8
    r10 = t17;

    // 0x14054f3c7: mov rcx, r10
    rcx = v3106;

    // 0x14054f3ca: shr rcx, 0x3c
    rcx = t18;

    // 0x14054f3ce: mov r11, r10
    r11 = v3106;

    // 0x14054f3d1: shr r11, 0x20
    r11 = t19;

    // 0x14054f3d5: shr r11, cl
    r11 = t20;

    // 0x14054f3d8: xor rbx, rdi
    rbx = t21;

    // 0x14054f3db: imul rbx, rdx
    rbx = t22;

    // 0x14054f3df: xor r11, r10
    r11 = t23;

    // 0x14054f3e2: imul r11, r8
    r11 = t24;

    // 0x14054f3e6: xor r11, rbx
    r11 = t25;

    // 0x14054f3e9: mov r10, rbx
    r10 = v3142;

    // 0x14054f3f9: sete bl
    rbx = t26;

    // 0x14054f40d: mov rdi, r14
    rdi = v3059;

    // 0x14054f410: xor rdi, rdx
    rdi = t27;

    // 0x14054f413: imul rdi, rdx
    rdi = t28;

    // 0x14054f417: mov rcx, rdi
    rcx = v3204;

    // 0x14054f41a: shr rcx, 0x3c
    rcx = t29;

    // 0x14054f41e: mov r8, rdi
    r8 = v3204;

    // 0x14054f421: shr r8, 0x20
    r8 = t30;

    // 0x14054f425: shr r8, cl
    r8 = t31;

    // 0x14054f428: xor r8, rdi
    r8 = t32;

    // 0x14054f42b: imul r8, rdx
    r8 = t33;

    // 0x14054f42f: mov r11, r10
    r11 = v3164;

    // 0x14054f436: xor r8, r10
    r8 = t34;

    // 0x14054f448: sete dl
    rdx = t35;

    // 0x14054f44b: mov r10, rdx
    r10 = v3281;

    // 0x14054f45f: mov rdi, r14
    rdi = v3059;

    // 0x14054f462: xor rdi, rdx
    rdi = t36;

    // 0x14054f465: imul rdi, rdx
    rdi = t37;

    // 0x14054f469: mov rcx, rdi
    rcx = v3307;

    // 0x14054f46c: shr rcx, 0x3c
    rcx = t38;

    // 0x14054f470: mov r8, rdi
    r8 = v3307;

    // 0x14054f473: shr r8, 0x20
    r8 = t39;

    // 0x14054f477: shr r8, cl
    r8 = t40;

    // 0x14054f47a: xor r8, rdi
    r8 = t41;

    // 0x14054f47d: imul r8, rdx
    r8 = t42;

    // 0x14054f481: mov ecx, r10d
    rcx = t43;

    // 0x14054f484: and cl, bl
    rcx = t44;

    // 0x14054f486: xor r8, r11
    r8 = t45;

    // 0x14054f49b: sete dl
    rdx = t46;

    // 0x14054f4a4: movzx ecx, cl
    rcx = t47;

    // 0x14054f4a7: and ecx, edx
    rcx = t48;

    // 0x14054f4a9: imul rax, rcx
    rax = t49;

    // 0x14054f4ad: mov rbx, rcx
    rbx = v3390;

    // 0x14054f4b4: add rax, r13
    rax = t50;

    // 0x14054f4c2: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x14054f4d1: mov rcx, r11
    rcx = v3439;

    // 0x14054f4d4: sub rcx, r10
    rcx = t51;

    // 0x14054f527: mov rdx, r9
    rdx = v2820;

    // 0x14054f53b: or r14, rdi
    r14 = v3539;

    // 0x14054f53e: imul r14, rcx
    r14 = v3443;

    // 0x14054f542: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14054f54d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14054f556: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14054f562: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14054f571: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14054f580: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14054f58f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14054f59e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14054f5cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14054f5de: mov rax, rsi
    rax = v2845;

    // 0x14054f5e1: sub rax, r10
    rax = t52;

    // 0x14054f5e4: sub rax, r14
    rax = t53;

    // 0x14054f5ea: imul r13, rbx
    r13 = t54;

    // 0x14054f5ee: add r13, rax
    r13 = t55;

    // 0x14054f5fe: mov r11, rdx
    r11 = v3535;

    // 0x14054f629: mov rdi, rax
    rdi = v3805;

    // 0x14054f62c: mov rdx, rax
    rdx = v3805;

    // 0x14054f62f: xor rdi, rsi
    rdi = v3807;

    // 0x14054f636: mov rcx, rdi
    rcx = v3820;

    // 0x14054f63d: mov rax, rdi
    rax = v3820;

    // 0x14054f654: mov r8, rdx
    r8 = v3811;

    // 0x14054f657: xor r8, rdi
    r8 = v3856;

    // 0x14054f65e: mov rcx, r8
    rcx = v3867;

    // 0x14054f665: mov rbx, r8
    rbx = v3867;

    // 0x14054f67a: add r14, r10
    r14 = t56;

    // 0x14054f691: mov r11, rax
    r11 = v3896;

    // 0x14054f6b5: mov rdi, rdx
    rdi = v3811;

    // 0x14054f6bc: xor rdi, rsi
    rdi = v3961;

    // 0x14054f6c3: mov rcx, rdi
    rcx = v3983;

    // 0x14054f6ca: mov r8, rdi
    r8 = v3983;

    // 0x14054f703: mov rdi, rdx
    rdi = v3811;

    // 0x14054f706: xor rdi, rsi
    rdi = v4061;

    // 0x14054f70d: mov rcx, rdi
    rcx = v4072;

    // 0x14054f714: mov r8, rdi
    r8 = v4072;

    // 0x14054f758: mov r8, rdx
    r8 = v4138;

    // 0x14054f75b: xor r8, rsi
    r8 = v4157;

    // 0x14054f762: mov rcx, r8
    rcx = v4168;

    // 0x14054f769: mov r14, r8
    r14 = v4168;

    // 0x14054f784: mov rbx, rdx
    rbx = v4138;

    // 0x14054f787: xor rbx, rsi
    rbx = v4208;

    // 0x14054f78e: mov rcx, rbx
    rcx = v4219;

    // 0x14054f795: mov r8, rbx
    r8 = v4219;

    // 0x14054f7b3: mov rbx, rdx
    rbx = v4138;

    // 0x14054f7b6: xor rbx, rsi
    rbx = v4266;

    // 0x14054f7bd: mov rcx, rbx
    rcx = v4277;

    // 0x14054f7c4: mov r13, rbx
    r13 = v4277;

    // 0x14054f7ff: mov r14, rdx
    r14 = v4138;

    // 0x14054f802: xor r14, rbx
    r14 = v4349;

    // 0x14054f809: mov rcx, r14
    rcx = v4360;

    // 0x14054f810: mov r13, r14
    r13 = v4360;

    // 0x14054f8e3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3786;

    // 0x14054f8e7: imul rdx, rax
    rdx = v4742;

    // 0x14054f8ee: mov r11, qword ptr [rbp - 0x68]
    r11 = v3512;

    // 0x14054f8fd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x14054f907: sub rax, rcx
    rax = v4774;

    // 0x14054f91a: add r15, rcx
    r15 = v4800;

    // 0x14054f91d: mov r9, qword ptr [rbp - 0x90]
    r9 = v3482;

    // 0x14054f928: add r15, rdx
    r15 = v4808;

    // 0x14054f935: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3628;

    // 0x14054f93c: mov rcx, rsi
    rcx = v4832;

    // 0x14054f942: and rax, r10
    rax = t57;

    // 0x14054f945: mov rdx, rsi
    rdx = v4832;

    // 0x14054f950: shr r10, 0x24
    r10 = t58;

    // 0x14054f958: add r10, rdx
    r10 = v4859;

    // 0x14054f95e: mov rcx, r10
    rcx = v4874;

    // 0x14054f969: add rcx, rax
    rcx = v4882;

    // 0x14054f994: mov rdx, rcx
    rdx = v4903;

    // 0x14054f9a1: mov r14, rcx
    r14 = v4903;

    // 0x14054f9d5: mov rsi, rcx
    rsi = v4903;

    // 0x14054fa3e: mov r10, qword ptr [rbp - 0x60]
    r10 = v3535;

    // 0x14054fa5c: mov r14, r11
    r14 = v4756;

    // 0x14054fa63: add rcx, rdx
    rcx = v5246;

    // 0x14054fa81: mov r15, qword ptr [rbp - 0x30]
    r15 = v2881;

    // 0x14054fabf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x14054fadd: mov r8, qword ptr [rbp - 0x38]
    r8 = v3390;

    // 0x14054fae1: imul rax, r8
    rax = t59;

    // 0x14054fae5: mov r11, qword ptr [rbp - 0x18]
    r11 = v2849;

    // 0x14054fae9: add rax, r11
    rax = t60;

    // 0x14054faec: mov r13, qword ptr [rbp - 0x88]
    r13 = v2841;

    // 0x14054fb09: imul rdx, r8
    rdx = t61;

    // 0x14054fb0d: add rdx, r11
    rdx = t62;

    // 0x14054fb23: mov rbx, r9
    rbx = v4816;

    // 0x14054fb26: add rdi, rcx
    rdi = v5395;

    // 0x14054fb30: sub r11, rcx
    r11 = v5429;

    // 0x14054fb5a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3628;

    // 0x14054fb61: mov rdx, rdi
    rdx = v5560;

    // 0x14054fb64: xor rdx, rax
    rdx = v5558;

    // 0x14054fb6b: mov rcx, rdx
    rcx = v5571;

    // 0x14054fb72: mov rsi, rdx
    rsi = v5571;

    // 0x14054fb7c: imul r9, r8
    r9 = t63;

    // 0x14054fb80: add r9, r11
    r9 = t64;

    // 0x14054fb83: mov r12, r9
    r12 = v5604;

    // 0x14054fb8d: mov r8, rsi
    r8 = v5621;

    // 0x14054fb9a: mov rsi, rdi
    rsi = v5560;

    // 0x14054fb9d: mov r15, rdi
    r15 = v5560;

    // 0x14054fba0: xor rsi, rax
    rsi = v5627;

    // 0x14054fba7: mov rcx, rsi
    rcx = v5640;

    // 0x14054fbae: mov rdx, rsi
    rdx = v5640;

    // 0x14054fbc2: mov r9, r15
    r9 = v5631;

    // 0x14054fbc5: xor r9, rdi
    r9 = v5669;

    // 0x14054fbcc: mov rcx, r9
    rcx = v5680;

    // 0x14054fbd3: mov r11, r9
    r11 = v5680;

    // 0x14054fc05: mov rsi, r15
    rsi = v5631;

    // 0x14054fc08: xor rsi, rax
    rsi = v5747;

    // 0x14054fc0f: mov rcx, rsi
    rcx = v5758;

    // 0x14054fc16: mov r9, rsi
    r9 = v5758;

    // 0x14054fc69: mov r9, r15
    r9 = v5631;

    // 0x14054fc6c: xor r9, rdi
    r9 = v5873;

    // 0x14054fc73: mov rcx, r9
    rcx = v5884;

    // 0x14054fc7a: mov r11, r9
    r11 = v5884;

    // 0x14054fca5: mov r8, rcx
    r8 = v5945;

    // 0x14054fcb6: mov rdi, r15
    rdi = v5631;

    // 0x14054fcb9: xor rdi, rsi
    rdi = v5965;

    // 0x14054fcc0: mov rcx, rdi
    rcx = v5976;

    // 0x14054fcc7: mov rdx, rdi
    rdx = v5976;

    // 0x14054fcde: mov r11, r15
    r11 = v5631;

    // 0x14054fce1: xor r11, r9
    r11 = v6012;

    // 0x14054fce8: mov rcx, r11
    rcx = v6023;

    // 0x14054fcef: mov rdi, r11
    rdi = v6023;

    // 0x14054fd11: mov r9, r15
    r9 = v5631;

    // 0x14054fd14: xor r9, rsi
    r9 = v6074;

    // 0x14054fd1b: mov rcx, r9
    rcx = v6085;

    // 0x14054fd22: mov r11, r9
    r11 = v6085;

    // 0x14054fd5d: mov r9, r15
    r9 = v5631;

    // 0x14054fd60: xor r9, rdi
    r9 = v6157;

    // 0x14054fd67: mov rcx, r9
    rcx = v6168;

    // 0x14054fd6e: mov r11, r9
    r11 = v6168;

    // 0x14054fda7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3811;

    // 0x14054fdab: xor rsi, rdx
    rsi = v6244;

    // 0x14054fdb2: mov rcx, rsi
    rcx = v6255;

    // 0x14054fdb9: mov rdi, rsi
    rdi = v6255;

    // 0x14054fdce: sub rdi, rax
    rdi = v6295;

    // 0x14054fdde: mov rcx, r14
    rcx = v5301;

    // 0x14054fdec: add rsi, rax
    rsi = v6224;

    // 0x14054fdef: mov r15, qword ptr [rbp - 0x70]
    r15 = v4729;

    // 0x14054fe00: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x14054fe07: mov rdi, r8
    rdi = v6363;

    // 0x14054fe11: mov rcx, rdi
    rcx = v6374;

    // 0x14054fe18: mov rdx, rdi
    rdx = v6374;

    // 0x14054fe2f: mov r9, r8
    r9 = v6363;

    // 0x14054fe39: mov rcx, r9
    rcx = v6421;

    // 0x14054fe40: mov r14, r9
    r14 = v6421;

    // 0x14054fe5f: sub r11, rsi
    r11 = v6465;

    // 0x14054fe6e: mov rax, r10
    rax = v5266;

    // 0x14054fe8f: sub r15, rbx
    r15 = v6529;

    // 0x14054febf: mov rdi, r8
    rdi = v6363;

    // 0x14054fec2: mov r14, r8
    r14 = v6363;

    // 0x14054fecc: mov rcx, r14
    rcx = v6589;

    // 0x14054fed3: mov r9, r14
    r9 = v6589;

    // 0x14054ff0d: mov rax, rdi
    rax = v6578;

    // 0x14054ff17: mov rcx, rax
    rcx = v6673;

    // 0x14054ff1e: mov r9, rax
    r9 = v6673;

    // 0x14054ff25: shr r9, cl
    r9 = v6688;

    // 0x14054ff58: mov rcx, rdi
    rcx = v6744;

    // 0x14054ff5f: mov r9, rdi
    r9 = v6744;

    // 0x14054ff73: sub r9, rsi
    r9 = v6784;

    // 0x14054ff76: sub r9, r11
    r9 = v6791;

    // 0x14054ff79: sub r9, r15
    r9 = v6799;

    // 0x14054ff99: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3059;

    // 0x14054ff9d: xor rsi, rdx
    rsi = t65;

    // 0x14054ffa0: imul rsi, rdx
    rsi = t66;

    // 0x14054ffa4: mov rcx, rsi
    rcx = v6850;

    // 0x14054ffa7: shr rcx, 0x3c
    rcx = t67;

    // 0x14054ffab: mov r8, rsi
    r8 = v6850;

    // 0x14054ffae: shr r8, 0x20
    r8 = t68;

    // 0x14054ffb2: shr r8, cl
    r8 = t69;

    // 0x14054ffc3: mov r10, rcx
    r10 = v6881;

    // 0x14054ffd4: sub r11, rcx
    r11 = v6896;

    // 0x14054ffd7: sub r11, rbx
    r11 = v6898;

    // 0x14054ffda: xor r8, rsi
    r8 = t70;

    // 0x14054ffdd: imul r8, rdx
    r8 = t71;

    // 0x14054ffe1: xor r8, qword ptr [rbp - 0x50]
    r8 = t72;

    // 0x14054ffe9: mov rdx, r8
    rdx = v6925;

    // 0x14054ffec: sub rdx, rbx
    rdx = v6943;

    // 0x14054ffef: sub rdx, r15
    rdx = v6945;

    // 0x14054fff2: sub rdx, rax
    rdx = v6953;

    // 0x14054fff5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3535;

    // 0x14054fffb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2841;

    // 0x14055000c: mov r8, rax
    r8 = v6982;

    // 0x14055000f: sub rdx, r11
    rdx = v6961;

    // 0x14055001c: add rax, rdx
    rax = t73;

    // 0x14055001f: add rbx, qword ptr [rbp - 0xe8]
    rbx = v3563;

    // 0x140550026: add rbx, rcx
    rbx = v7008;

    // 0x140550029: add rbx, r11
    rbx = v7016;

    // 0x140550039: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3390;

    // 0x140550047: add rcx, rax
    rcx = v7034;

    // 0x140550068: mov dl, byte ptr [rbp - 5]
    rdx = t74;

    // 0x14055006b: or dl, byte ptr [rbp - 0xe0]
    rdx = t74;

    // 0x140550071: or dl, byte ptr [rbp - 4]
    rdx = t74;

    // 0x140550074: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3576;

    // 0x140550078: mov rax, rsi
    rax = v7120;

    // 0x140550082: and rsi, rdi
    rsi = t75;

    // 0x140550088: or rdx, rsi
    rdx = t76;

    // 0x140550095: imul r9, rdx
    r9 = t77;

    // 0x140550099: mov r11d, dword ptr [rbp - 0x58]
    r11 = t78;

    // 0x14055009d: sub rax, r11
    rax = t79;

    // 0x1405500a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5945;

    // 0x1405500a8: add r11, rdx
    r11 = v7149;

    // 0x1405500ab: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t80;

    // 0x1405500b2: sub rcx, r11
    rcx = t81;

    // 0x1405500ba: add r11, rcx
    r11 = v7165;

    // 0x1405500bd: add rcx, rdx
    rcx = v7161;

    // 0x1405500c0: sub rax, rcx
    rax = v7151;

    // 0x1405500c3: sub r9, r11
    r9 = t82;

    // 0x1405500cb: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5456;

    // 0x1405500d2: sub rcx, r11
    rcx = t83;

    // 0x1405500d5: lea rdx, [r11 + r9]
    rdx = v7192;

    // 0x1405500d9: sub rax, r9
    rax = v7208;

    // 0x1405500dc: sub rcx, r9
    rcx = v7230;

    // 0x1405500df: mov r15, r10
    r15 = v6892;

    // 0x1405500e2: mov r12, r10
    r12 = v6892;

    // 0x1405500e5: or r12, qword ptr [rbp - 0x20]
    r12 = v6509;

    // 0x1405500e9: mov rsi, r12
    rsi = v7260;

    // 0x1405500ec: or rsi, r8
    rsi = v6988;

    // 0x1405500f3: mov r9, r8
    r9 = v6988;

    // 0x1405500fa: add rdx, rax
    rdx = v7238;

    // 0x1405500fd: mov r8, rcx
    r8 = v7248;

    // 0x140550100: sub r8, rax
    r8 = v7301;

    // 0x140550107: add r8, rdx
    r8 = v7293;

    // 0x14055011f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3589;

    // 0x140550126: imul r11, rcx
    r11 = t84;

    // 0x140550143: mov rax, qword ptr [rbp - 0x128]
    rax = v5504;

    // 0x14055014a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5814;

    // 0x140550155: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14055015c: mov r10, qword ptr [rbp - 0x50]
    r10 = v7066;

    // 0x140550168: setne r8b
    r8 = t85;

    // 0x14055016c: or r8b, r14b
    r8 = t85;

    // 0x140550172: mov r14, r9
    r14 = v7287;

    // 0x14055017f: imul rdx, rcx
    rdx = v7334;

    // 0x140550191: imul r10, rdx
    r10 = t86;

    // 0x140550195: add r10, r11
    r10 = t87;

    // 0x140550198: imul rcx, r8
    rcx = t88;

    // 0x14055019c: imul rdx, rbx
    rdx = t89;

    // 0x1405501a0: add rdx, rcx
    rdx = t90;

    // 0x1405501a3: add rdx, rax
    rdx = v7458;

    // 0x1405501a6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7044;

    // 0x1405501ae: add rdx, r10
    rdx = v7442;

    // 0x1405501c3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x1405501ce: or rdi, r15
    rdi = v7355;

    // 0x1405501d8: imul rdi, rsi
    rdi = v7503;

    // 0x140550202: mov rdx, rbx
    rdx = v7474;

    // 0x140550205: or rdx, r14
    rdx = v7417;

    // 0x14055020c: add rdx, r9
    rdx = v7537;

    // 0x140550213: mov r9, r13
    r9 = v7375;

    // 0x140550216: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2805;

    // 0x14055021a: sub rax, rsi
    rax = t91;

    // 0x140550221: add rax, rsi
    rax = v7597;

    // 0x140550224: mov r10, qword ptr [rbp - 0x60]
    r10 = v3535;

    // 0x140550231: add edx, esi
    rdx = t92;

    // 0x140550233: add edx, 0x547de84d
    rdx = t93;

    // 0x140550243: imul rdi, rdx
    rdi = t94;

    // 0x140550247: sub rdi, rax
    rdi = t95;

    // 0x14055024e: mov r11, r14
    r11 = v7417;

    // 0x140550251: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5485;

    // 0x140550258: sub rcx, rax
    rcx = t96;

    // 0x14055025b: add rax, rdi
    rax = v7611;

    // 0x14055025e: sub rcx, rdi
    rcx = v7670;

    // 0x140550261: mov rsi, rbx
    rsi = v7474;

    // 0x140550268: add rcx, rax
    rcx = v7678;

    // 0x14055026f: mov al, byte ptr [rbp - 2]
    rax = t97;

    // 0x140550272: and al, byte ptr [rbp - 3]
    rax = t97;

    // 0x140550275: and al, byte ptr [rbp - 1]
    rax = t97;

    // 0x140550278: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4704;

    // 0x14055028d: mov r13, qword ptr [rbp - 0x48]
    r13 = v7269;

    // 0x140550291: mov rdx, r13
    rdx = v7762;

    // 0x140550294: or rdx, qword ptr [rbp - 0xd8]
    rdx = v3539;

    // 0x14055029b: or rdx, rbx
    rdx = v7766;

    // 0x14055029e: or rdx, rax
    rdx = v7773;

    // 0x1405502ab: imul rax, rdx
    rax = v7787;

    // 0x1405502bc: imul rdx, qword ptr [rbp - 0x40]
    rdx = v2807;

    // 0x1405502c1: mov rdi, r9
    rdi = v7595;

    // 0x1405502d8: mov r8, qword ptr [rbp - 0x148]
    r8 = v3615;

    // 0x1405502df: sub rax, r8
    rax = t98;

    // 0x1405502ec: add rdx, rax
    rdx = t99;

    // 0x1405502f3: add rdx, r8
    rdx = v7829;

    // 0x1405502fd: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5246;

    // 0x140550304: mov rdx, rcx
    rdx = v7872;

    // 0x140550328: add rax, rcx
    rax = v7872;

    // 0x14055032e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4138;

    // 0x140550335: lea rdx, [r8 + rcx]
    rdx = v7900;

    // 0x14055033e: mov r14, qword ptr [rbp - 0x18]
    r14 = v6475;

    // 0x140550342: mov r9, r14
    r9 = v7916;

    // 0x140550345: or r9, r13
    r9 = v7762;

    // 0x140550348: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3628;

    // 0x14055034f: add rbx, r8
    rbx = v7900;

    // 0x140550352: sub rbx, rdx
    rbx = v7929;

    // 0x140550367: add r9, r8
    r9 = v7900;

    // 0x14055036a: add rax, rdx
    rax = v7892;

    // 0x14055036d: sub r9, rdx
    r9 = v7955;

    // 0x140550370: add rax, rbx
    rax = v7963;

    // 0x140550373: sub r9, rbx
    r9 = v7971;

    // 0x14055037a: add r9, rax
    r9 = v7979;

    // 0x140550384: mov r9, qword ptr [rbp - 0x150]
    r9 = v3641;

    // 0x1405503ab: add rax, r9
    rax = v8018;

    // 0x1405503b8: imul rcx, r9
    rcx = t100;

    // 0x1405503c6: imul r8, r9
    r8 = t101;

    // 0x1405503ca: add rcx, rdx
    rcx = v8046;

    // 0x1405503cd: add r8, rdx
    r8 = v8052;

    // 0x1405503db: add rax, rcx
    rax = v8036;

    // 0x1405503de: sub r8, rcx
    r8 = v8064;

    // 0x1405503e5: add r8, rax
    r8 = v8087;

    // 0x1405503fc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3654;

    // 0x140550403: sub rax, rdx
    rax = t102;

    // 0x140550410: add rcx, rax
    rcx = t103;

    // 0x140550421: imul r14, rdx
    r14 = t104;

    // 0x140550425: sub r14, rcx
    r14 = v8161;

    // 0x140550428: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6509;

    // 0x140550430: add r14, rcx
    r14 = v8155;

    // 0x140550433: add rdx, r14
    rdx = v8135;

    // 0x140550436: or r15, r11
    r15 = v7666;

    // 0x140550439: or r15, rsi
    r15 = v7694;

    // 0x140550443: add r14, rdx
    r14 = v8187;

    // 0x140550450: mov r13, qword ptr [rbp - 0x158]
    r13 = v3680;

    // 0x140550457: mov rax, r13
    rax = v8231;

    // 0x14055045d: mov rbx, rax
    rbx = v8235;

    // 0x14055046a: mov rax, r13
    rax = v8231;

    // 0x140550471: add rdx, rax
    rdx = v8246;

    // 0x140550474: mov r8, qword ptr [rbp - 0x160]
    r8 = v3667;

    // 0x14055047f: add r11, rdx
    r11 = v8250;

    // 0x140550494: mov rax, qword ptr [rbp - 0xd8]
    rax = v3539;

    // 0x14055049b: or rax, rdi
    rax = v8297;

    // 0x14055049e: or rcx, rax
    rcx = v8299;

    // 0x1405504b0: or rax, rcx
    rax = v8306;

    // 0x1405504b3: mov rdi, rax
    rdi = v8338;

    // 0x1405504bd: mov r9, rax
    r9 = v8351;

    // 0x1405504c0: mov rsi, rdx
    rsi = v8352;

    // 0x1405504c3: or rsi, rdi
    rsi = v8347;

    // 0x1405504d0: mov rcx, rsi
    rcx = v8360;

    // 0x1405504da: mov r10, rax
    r10 = v8375;

    // 0x1405504dd: mov rdi, rdx
    rdi = v8376;

    // 0x1405504ee: add rdi, rax
    rdi = v8386;

    // 0x1405504f1: add rdi, rcx
    rdi = v8371;

    // 0x1405504f4: add r10, rbx
    r10 = v8240;

    // 0x1405504fa: mov eax, dword ptr [rbp - 0xa4]
    rax = t105;

    // 0x140550500: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2841;

    // 0x140550507: and al, cl
    rax = t106;

    // 0x140550509: and al, byte ptr [rbp - 9]
    rax = t106;

    // 0x14055050f: mov r11, qword ptr [rbp - 0x168]
    r11 = v3281;

    // 0x14055051b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3535;

    // 0x14055052e: mov rax, r13
    rax = v8231;

    // 0x140550534: mov r15, rax
    r15 = v8474;

    // 0x140550545: add rdx, rax
    rdx = v8483;

    // 0x14055054c: add r8, rdx
    r8 = v8487;

    // 0x140550561: mov rax, r9
    rax = v8356;

    // 0x140550567: add rdx, r12
    rdx = v8513;

    // 0x14055056a: add rdx, rsi
    rdx = v8509;

    // 0x14055056d: add rax, r15
    rax = v8479;

    // 0x14055057b: add rax, r10
    rax = v8406;

    // 0x140550581: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1405505a7: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1405505c2: mov r11, qword ptr [rbp - 0x30]
    r11 = v5945;

    // 0x1405505ca: add rcx, rdi
    rcx = v8628;

    // 0x1405505cd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4144;

    // 0x1405505dc: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4704;

    // 0x1405505ea: mov r10, r8
    r10 = v8670;

    // 0x1405505ed: mov r9, rdi
    r9 = v8659;

    // 0x140550603: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4138;

    // 0x14055060a: add r10, rdi
    r10 = v8693;

    // 0x14055060d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6322;

    // 0x14055063e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3693;

    // 0x14055064c: and rdx, rsi
    rdx = t107;

    // 0x140550653: or rax, rdx
    rax = t108;

    // 0x140550660: imul rdx, rax
    rdx = t109;

    // 0x140550664: sub rdi, r10
    rdi = v8693;

    // 0x140550667: add rdx, rdi
    rdx = t110;

    // 0x14055066a: add rdi, rsi
    rdi = t111;

    // 0x14055066d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6475;

    // 0x140550675: mov rax, qword ptr [rbp - 0x48]
    rax = v7269;

    // 0x140550679: mov r15, qword ptr [rbp - 0x38]
    r15 = v7044;

    // 0x14055067d: or rax, r15
    rax = v8844;

    // 0x140550680: sub rdi, rdx
    rdi = v8828;

    // 0x140550687: add r10, rcx
    r10 = v8642;

    // 0x14055068a: add r10, rdx
    r10 = v8865;

    // 0x14055069a: add rax, rdi
    rax = v8883;

    // 0x1405506af: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5829;

    // 0x1405506ba: mov rdi, rsi
    rdi = v8836;

    // 0x1405506bd: add rax, rcx
    rax = v8912;

    // 0x1405506cd: mov r14, qword ptr [rbp - 0x20]
    r14 = v6509;

    // 0x1405506e2: sub rsi, rcx
    rsi = v8954;

    // 0x1405506e5: mov r10, qword ptr [rbp - 0x100]
    r10 = v7666;

    // 0x1405506f0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6925;

    // 0x1405506f4: sub rdx, rax
    rdx = t112;

    // 0x1405506f7: sub rdx, rcx
    rdx = v8978;

    // 0x1405506fa: sub rdx, rsi
    rdx = v8986;

    // 0x1405506fd: mov r8, rdx
    r8 = v8994;

    // 0x14055070a: add rdx, r8
    rdx = t113;

    // 0x140550714: add rax, rcx
    rax = v9014;

    // 0x140550717: add rax, rsi
    rax = v9022;

    // 0x14055072b: add rcx, rdx
    rcx = v9040;

    // 0x140550747: mov rax, r11
    rax = v8636;

    // 0x140550758: add rcx, r9
    rcx = v9087;

    // 0x14055076d: sub r9, rcx
    r9 = v9083;

    // 0x140550770: add rdx, r9
    rdx = v9101;

    // 0x140550777: sub r9, rdx
    r9 = v9107;

    // 0x140550784: add rsi, r9
    rsi = v9135;

    // 0x14055078b: sub r9, rsi
    r9 = v9127;

    // 0x140550798: add rdi, r9
    rdi = v9157;

    // 0x1405507a3: sub r9, rdi
    r9 = v9149;

    // 0x1405507b0: add r8, r9
    r8 = v9179;

    // 0x1405507b7: sub r9, r8
    r9 = v9171;

    // 0x1405507ba: mov r10, r9
    r10 = v9193;

    // 0x1405507c7: add r9, r10
    r9 = v9203;

    // 0x1405507ce: add rax, qword ptr [rbp - 0xf0]
    rax = v3602;

    // 0x1405507d5: add rax, rcx
    rax = v9217;

    // 0x1405507d8: add rax, rdx
    rax = v9225;

    // 0x1405507db: add rax, rsi
    rax = v9233;

    // 0x1405507de: add rax, rdi
    rax = v9241;

    // 0x1405507e1: add rax, r8
    rax = v9249;

    // 0x1405507e4: add rax, r9
    rax = v9257;

    // 0x1405507ff: pop rbp
    rbp = v2057;

    // 0x14043f5a2: mov rsp, r12
    rsp = v8580;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7480;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7576;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7700;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7853;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7999;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8107;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8221;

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
    rdx = v8891;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043f5b2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee77 = t121;
    *(uint8_t*)0x7fff001fee76 = t122;
    *(uint8_t*)0x7fff001fee75 = t123;
    *(uint8_t*)0x7fff001fee74 = t124;
    *(uint8_t*)0x7fff001fee73 = t125;
    *(uint8_t*)0x7fff001fee72 = t126;
    *(uint8_t*)0x7fff001fee71 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feecf = t135;
    *(uint8_t*)0x7fff001feece = t136;
    *(uint8_t*)0x7fff001feecd = t137;
    *(uint8_t*)0x7fff001feecc = t138;
    *(uint8_t*)0x7fff001feecb = t139;
    *(uint8_t*)0x7fff001feeca = t140;
    *(uint8_t*)0x7fff001feec9 = t141;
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
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001fef2f = t149;
    *(uint8_t*)0x7fff001fef2e = t150;
    *(uint8_t*)0x7fff001fef2d = t151;
    *(uint8_t*)0x7fff001fef2c = t152;
    *(uint8_t*)0x7fff001fef2b = t153;
    *(uint8_t*)0x7fff001fef2a = t154;
    *(uint8_t*)0x7fff001fef29 = t155;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t156;
    *(uint8_t*)0x7fff001fef3e = t157;
    *(uint8_t*)0x7fff001fef3d = t158;
    *(uint8_t*)0x7fff001fef3c = t159;
    *(uint8_t*)0x7fff001fef3b = t160;
    *(uint8_t*)0x7fff001fef3a = t161;
    *(uint8_t*)0x7fff001fef39 = t162;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t163;
    *(uint8_t*)0x7fff001fef46 = t164;
    *(uint8_t*)0x7fff001fef45 = t165;
    *(uint8_t*)0x7fff001fef44 = t166;
    *(uint8_t*)0x7fff001fef43 = t167;
    *(uint8_t*)0x7fff001fef42 = t168;
    *(uint8_t*)0x7fff001fef41 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t184;
    *(uint8_t*)0x7fff001fef9e = t185;
    *(uint8_t*)0x7fff001fef9d = t186;
    *(uint8_t*)0x7fff001fef9c = t187;
    *(uint8_t*)0x7fff001fef9b = t188;
    *(uint8_t*)0x7fff001fef9a = t189;
    *(uint8_t*)0x7fff001fef99 = t190;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t191;
    *(uint8_t*)0x7fff001fefb6 = t192;
    *(uint8_t*)0x7fff001fefb5 = t193;
    *(uint8_t*)0x7fff001fefb4 = t194;
    *(uint8_t*)0x7fff001fefb3 = t195;
    *(uint8_t*)0x7fff001fefb2 = t196;
    *(uint8_t*)0x7fff001fefb1 = t197;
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

    // 0x140396713: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff6d10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff6d21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14054f2c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14054f2d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14054f2e8: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x14054f300: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7f4ab751ce5c0bae;

    // 0x14054f320: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x14054f337: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x14054f350: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t198;
    *(uint8_t*)0x7fff001fedde = t199;
    *(uint8_t*)0x7fff001feddd = t200;
    *(uint8_t*)0x7fff001feddc = t201;
    *(uint8_t*)0x7fff001feddb = t202;
    *(uint8_t*)0x7fff001fedda = t203;
    *(uint8_t*)0x7fff001fedd9 = t204;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14054f354: mov edx, r10d
    *(bytes<0>*)<sym> = t205;

    // 0x14054f357: and edx, ecx
    *(bytes<0>*)<sym> = t206;

    // 0x14054f365: mov r8d, r10d
    *(bytes<0>*)<sym> = t205;

    // 0x14054f368: sub r8d, edi
    *(bytes<0>*)<sym> = t207;

    // 0x14054f36b: shr r10d, 0x11
    *(bytes<0>*)<sym> = t208;

    // 0x14054f372: cmp ebx, 1
    *(bytes<0>*)<sym> = 0x1a3ff;

    // 0x14054f379: and r8d, ecx
    *(bytes<0>*)<sym> = t209;

    // 0x14054f37c: cmp r8d, edx
    *(bytes<0>*)<sym> = t210;

    // 0x14054f384: sub r10d, edi
    *(bytes<0>*)<sym> = t211;

    // 0x14054f387: shl r10d, 0x11
    *(bytes<0>*)<sym> = t212;

    // 0x14054f38b: or r10d, r8d
    *(bytes<0>*)<sym> = t213;

    // 0x14054f3f6: cmp r11, rcx
    *(bytes<0>*)<sym> = t214;

    // 0x14054f3fc: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee27 = t215;

    // 0x14054f409: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t216;
    *(uint8_t*)0x7fff001fedb6 = t217;
    *(uint8_t*)0x7fff001fedb5 = t218;
    *(uint8_t*)0x7fff001fedb4 = t219;
    *(uint8_t*)0x7fff001fedb3 = t220;
    *(uint8_t*)0x7fff001fedb2 = t221;
    *(uint8_t*)0x7fff001fedb1 = t222;
    *(uint64_t*)0x7fff001fedb0 = v3059;

    // 0x14054f432: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t223;
    *(uint8_t*)0x7fff001fede6 = t224;
    *(uint8_t*)0x7fff001fede5 = t225;
    *(uint8_t*)0x7fff001fede4 = t226;
    *(uint8_t*)0x7fff001fede3 = t227;
    *(uint8_t*)0x7fff001fede2 = t228;
    *(uint8_t*)0x7fff001fede1 = t229;
    *(uint64_t*)0x7fff001fede0 = v3164;

    // 0x14054f445: cmp r8, rcx
    *(bytes<0>*)<sym> = t230;

    // 0x14054f44e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3281;

    // 0x14054f481: mov ecx, r10d
    *(bytes<0>*)<sym> = t231;

    // 0x14054f493: cmp r8, rdx
    *(bytes<0>*)<sym> = t232;

    // 0x14054f49e: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t233;
    *(uint32_t*)0x7fff001fed8c = t234;

    // 0x14054f4a4: movzx ecx, cl
    *(bytes<0>*)<sym> = t235;
    *(bytes<0>*)<sym> = t236;

    // 0x14054f4a7: and ecx, edx
    *(bytes<0>*)<sym> = t237;

    // 0x14054f4b0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t238;
    *(uint8_t*)0x7fff001fedfe = t239;
    *(uint8_t*)0x7fff001fedfd = t240;
    *(uint8_t*)0x7fff001fedfc = t241;
    *(uint8_t*)0x7fff001fedfb = t242;
    *(uint8_t*)0x7fff001fedfa = t243;
    *(uint8_t*)0x7fff001fedf9 = t244;
    *(uint64_t*)0x7fff001fedf8 = v3390;

    // 0x14054f4b7: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2841;

    // 0x14054f4e1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9a60f7c0e377c3a7;

    // 0x14054f4f4: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9a60f7c0e377c3a8;

    // 0x14054f4fb: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3482;

    // 0x14054f50f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf22802270447c3d2;

    // 0x14054f516: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3512;

    // 0x14054f524: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf22802270447c3d1;

    // 0x14054f534: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3539;

    // 0x14054f546: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x8a;
    *(uint8_t*)0x7fff001fed4e = 0x75;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0xa;
    *(uint8_t*)0x7fff001fed4a = 0x6;
    *(uint8_t*)0x7fff001fed49 = 0x56;
    *(uint64_t*)0x7fff001fed48 = v3563;

    // 0x14054f552: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t245;
    *(uint8_t*)0x7fff001fedee = t246;
    *(uint8_t*)0x7fff001feded = t247;
    *(uint8_t*)0x7fff001fedec = t248;
    *(uint8_t*)0x7fff001fedeb = t249;
    *(uint8_t*)0x7fff001fedea = t250;
    *(uint8_t*)0x7fff001fede9 = t251;
    *(uint64_t*)0x7fff001fede8 = v3576;

    // 0x14054f55b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t252;
    *(uint8_t*)0x7fff001fecf6 = t253;
    *(uint8_t*)0x7fff001fecf5 = t254;
    *(uint8_t*)0x7fff001fecf4 = t255;
    *(uint8_t*)0x7fff001fecf3 = t256;
    *(uint8_t*)0x7fff001fecf2 = t257;
    *(uint8_t*)0x7fff001fecf1 = t258;
    *(uint64_t*)0x7fff001fecf0 = v3589;

    // 0x14054f56a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3602;

    // 0x14054f579: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t259;
    *(uint8_t*)0x7fff001fecee = t260;
    *(uint8_t*)0x7fff001feced = t261;
    *(uint8_t*)0x7fff001fecec = t262;
    *(uint8_t*)0x7fff001feceb = t263;
    *(uint8_t*)0x7fff001fecea = t264;
    *(uint8_t*)0x7fff001fece9 = t265;
    *(uint64_t*)0x7fff001fece8 = v3615;

    // 0x14054f588: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3628;

    // 0x14054f597: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t266;
    *(uint8_t*)0x7fff001fece6 = t267;
    *(uint8_t*)0x7fff001fece5 = t268;
    *(uint8_t*)0x7fff001fece4 = t269;
    *(uint8_t*)0x7fff001fece3 = t270;
    *(uint8_t*)0x7fff001fece2 = t271;
    *(uint8_t*)0x7fff001fece1 = t272;
    *(uint64_t*)0x7fff001fece0 = v3641;

    // 0x14054f5a6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t273;
    *(uint8_t*)0x7fff001fed6e = t274;
    *(uint8_t*)0x7fff001fed6d = t275;
    *(uint8_t*)0x7fff001fed6c = t276;
    *(uint8_t*)0x7fff001fed6b = t277;
    *(uint8_t*)0x7fff001fed6a = t278;
    *(uint8_t*)0x7fff001fed69 = t279;
    *(uint64_t*)0x7fff001fed68 = v3654;

    // 0x14054f5b5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3667;

    // 0x14054f5c4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3680;

    // 0x14054f5d3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t280;
    *(uint8_t*)0x7fff001fecc6 = t281;
    *(uint8_t*)0x7fff001fecc5 = t282;
    *(uint8_t*)0x7fff001fecc4 = t283;
    *(uint8_t*)0x7fff001fecc3 = t284;
    *(uint8_t*)0x7fff001fecc2 = t285;
    *(uint8_t*)0x7fff001fecc1 = t286;
    *(uint64_t*)0x7fff001fecc0 = v3693;

    // 0x14054f601: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x66;
    *(uint8_t*)0x7fff001fedd6 = 0x61;
    *(uint8_t*)0x7fff001fedd5 = 0x22;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x6d;
    *(uint8_t*)0x7fff001fedd2 = 0x6f;
    *(uint8_t*)0x7fff001fedd1 = 0xb1;
    *(uint64_t*)0x7fff001fedd0 = v3535;

    // 0x14054f619: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3786;

    // 0x14054f69e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x916897b71416e3fa;

    // 0x14054f6a1: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14054f6a8: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14054f6b8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3811;

    // 0x14054f6db: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3939;

    // 0x14054f6ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcc1c96105692e5c2;

    // 0x14054f6ef: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14054f6f6: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14054f737: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x35e39d31029c1ed8;

    // 0x14054f73f: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14054f747: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xc;
    *(uint8_t*)0x7fff001fed56 = 0xb;
    *(uint8_t*)0x7fff001fed55 = 0x91;
    *(uint8_t*)0x7fff001fed54 = 0x88;
    *(uint8_t*)0x7fff001fed53 = 0xf9;
    *(uint8_t*)0x7fff001fed52 = 0x4b;
    *(uint8_t*)0x7fff001fed51 = 0x15;
    *(uint64_t*)0x7fff001fed50 = v4144;

    // 0x14054f85b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4138;

    // 0x14054f867: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054f877: cmp ax, bx
    *(bytes<0>*)<sym> = 0x60;

    // 0x14054f885: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054f896: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054f8d1: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4704;

    // 0x14054f8df: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4729;

    // 0x14054f9b2: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054f9b8: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1db8b6;

    // 0x14054f9ff: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054fa08: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x22d142;

    // 0x14054fa2d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xa1;
    *(uint8_t*)0x7fff001fecfe = 0x7d;
    *(uint8_t*)0x7fff001fecfd = 0x78;
    *(uint8_t*)0x7fff001fecfc = 0xb4;
    *(uint8_t*)0x7fff001fecfb = 0x50;
    *(uint8_t*)0x7fff001fecfa = 0x9d;
    *(uint8_t*)0x7fff001fecf9 = 0xb8;
    *(uint64_t*)0x7fff001fecf8 = v5246;

    // 0x14054fa70: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001ff00f = 0xa1;
    *(uint8_t*)0x7fff001ff00e = 0x7d;
    *(uint8_t*)0x7fff001ff00d = 0x78;
    *(uint8_t*)0x7fff001ff00c = 0xb4;
    *(uint8_t*)0x7fff001ff00b = 0x50;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
    *(uint64_t*)0x7fff001ff008 = v5307;

    // 0x14054faf7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14054fb02: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5456;

    // 0x14054fb18: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5485;

    // 0x14054fb29: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v5504;

    // 0x14054fc3b: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5814;

    // 0x14054fc45: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x7a;
    *(uint8_t*)0x7fff001fedbe = 0xf6;
    *(uint8_t*)0x7fff001fedbd = 0x3f;
    *(uint8_t*)0x7fff001fedbc = 0x95;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0xcd;
    *(uint8_t*)0x7fff001fedb9 = 0xa8;
    *(uint64_t*)0x7fff001fedb8 = v5829;

    // 0x14054fc98: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9bec833a6fe4cea;

    // 0x14054fca8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5945;

    // 0x14054fde4: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6322;

    // 0x14054fe66: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6475;

    // 0x14054fe76: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x6e;

    // 0x14054fe7d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6509;

    // 0x14054fea6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xf5;
    *(uint8_t*)0x7fff001fed2e = 0xb8;
    *(uint8_t*)0x7fff001fed2d = 0xce;
    *(uint8_t*)0x7fff001fed2c = 0x9e;
    *(uint8_t*)0x7fff001fed2b = 0x9;
    *(uint8_t*)0x7fff001fed2a = 0x1c;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v6552;

    // 0x14054fef4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xaf;
    *(uint8_t*)0x7fff001fed3e = 0xf3;
    *(uint8_t*)0x7fff001fed3d = 0xfc;
    *(uint8_t*)0x7fff001fed3c = 0xb;
    *(uint8_t*)0x7fff001fed3b = 0x66;
    *(uint8_t*)0x7fff001fed3a = 0x43;
    *(uint8_t*)0x7fff001fed39 = 0x1b;
    *(uint64_t*)0x7fff001fed38 = v6638;

    // 0x14054ff43: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14054ffe5: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v6925;

    // 0x140550043: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7044;

    // 0x14055004a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x12;
    *(uint8_t*)0x7fff001fede6 = 0x5;
    *(uint8_t*)0x7fff001fede5 = 0xfb;
    *(uint8_t*)0x7fff001fede4 = 0x6f;
    *(uint8_t*)0x7fff001fede3 = 0xce;
    *(uint8_t*)0x7fff001fede2 = 0x1d;
    *(uint8_t*)0x7fff001fede1 = 0x86;
    *(uint64_t*)0x7fff001fede0 = v7066;

    // 0x140550099: mov r11d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t205;

    // 0x1405500ef: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7269;

    // 0x140550160: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0x12;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0xfb;
    *(uint8_t*)0x7fff001fee44 = 0x6f;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0x1d;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v7377;

    // 0x140550164: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v7315;

    // 0x1405501b1: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
    *(uint64_t*)0x7fff001fee70 = v7480;

    // 0x1405501d1: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7256;

    // 0x14055020f: mov qword ptr [r13 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7576;

    // 0x140550231: add edx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x140550233: add edx, 0x547de84d
    *(bytes<0>*)<sym> = t306;

    // 0x14055026b: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t307;
    *(uint8_t*)0x7fff001fee96 = t308;
    *(uint8_t*)0x7fff001fee95 = t309;
    *(uint8_t*)0x7fff001fee94 = t310;
    *(uint8_t*)0x7fff001fee93 = t311;
    *(uint8_t*)0x7fff001fee92 = t312;
    *(uint8_t*)0x7fff001fee91 = t313;
    *(uint64_t*)0x7fff001fee90 = v7700;

    // 0x140550285: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1405502c4: mov qword ptr [r9 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7803;

    // 0x1405502f6: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v7853;

    // 0x14055037d: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xa1;
    *(uint8_t*)0x7fff001fef36 = 0x7d;
    *(uint8_t*)0x7fff001fef35 = 0x78;
    *(uint8_t*)0x7fff001fef34 = 0xb4;
    *(uint8_t*)0x7fff001fef33 = 0x50;
    *(uint8_t*)0x7fff001fef32 = 0x9d;
    *(uint8_t*)0x7fff001fef31 = 0xb8;
    *(uint64_t*)0x7fff001fef30 = v7999;

    // 0x1405503d0: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7666;

    // 0x1405503e8: mov qword ptr [rdi + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
    *(uint64_t*)0x7fff001fef40 = v8107;

    // 0x1405504fa: mov eax, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t234;

    // 0x140550588: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
    *(uint64_t*)0x7fff001fef60 = v8221;

    // 0x140550615: cmp r9b, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x14055061c: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8572;

    // 0x140550624: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14055062b: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8564;

    // 0x14055069d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8891;

    // 0x14055072e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd3;
    *(uint8_t*)0x7fff001fefde = 0xa;
    *(uint8_t*)0x7fff001fefdd = 0xb3;
    *(uint8_t*)0x7fff001fefdc = 0xfc;
    *(uint8_t*)0x7fff001fefdb = 0x72;
    *(uint8_t*)0x7fff001fefda = 0x48;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v9052;

    // 0x14043f5a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14043f5aa;

    // 0x14043f5b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14043f5b6;

    // 0xa17d78b4509dfc2a: add byte ptr [rax], al
    *(uint8_t*)0xa17d78b4509db8b6 = 0xf2;
```
