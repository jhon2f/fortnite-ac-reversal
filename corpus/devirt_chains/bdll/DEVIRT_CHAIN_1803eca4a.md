# Devirtualized pseudocode — chain bdll_1803eca4a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eca4a` |
| seed | `0xb8476a6de59bd6c4` |
| insns_emulated | `4000` |
| expected_insns | `6160` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180da6bcf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3576 |
| raw mem_writes | 2403 |
| stmts after lifting | 5979 |
| constant-only writes before fold | 4848 |
| constant-only writes after fold  | 4848 |
| byte-stores coalesced | 306 |
| stmts killed by DCE | 3509 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x383bb69
   rcx = 0x1f100000
   rdx = 0x383bb29
   r12 = 0x5b6c75d28b8d35b9
   r13 = 0xf665b15ec7600465
   rsp = 0x7fff001fea30
   rip = 0x180da6bd2
```

## CSE common sub-expressions

```
    t1 = (v2844 * v2831)
    t2 = (v2878 & v2867)
    t3 = (v2846 >> 0x21)
    t4 = zext<?>(v2909)
    t5 = (v2910 << 0x21)
    t6 = (v2918 | v2880)
    t7 = (v2987 - v2925)
    t8 = (v3241 & v2867)
    t9 = (v3250 & v2867)
   t10 = (v3094 >> 0x21)
   t11 = zext<?>(v3306)
   t12 = (v3307 << 0x21)
   t13 = (v3309 | v3258)
   t14 = (v3323 - v3316)
   t15 = (v3359 * v3068)
   t16 = (v3422 * v3068)
   t17 = (v3424 + v2782)
   t18 = (v3428 + 0xfffffffffffffce0)
   t19 = (v3444 - v3352)
   t20 = (v3460 + v3452)
   t21 = (v3470 + v3352)
   t22 = (v3478 + v3497)
   t23 = (v19043 ^ v19039)
   t24 = (v19045 * v19039)
   t25 = (v19056 >> 0x3c)
   t26 = (v19065 >> 0x20)
   t27 = (v19067 >> (zext<64>(extract<7:0>(v19058)) & 0x3f))
   t28 = (v19083 ^ v19081)
   t29 = (v19085 * v19081)
   t30 = (v19096 >> 0x3c)
   t31 = (v19105 >> 0x20)
   t32 = (v19107 >> (zext<64>(extract<7:0>(v19098)) & 0x3f))
   t33 = (v19074 ^ v19052)
   t34 = (v19121 * v19039)
   t35 = (v19114 ^ v19092)
   t36 = (v19132 * v19081)
   t37 = (v19139 ^ v19128)
   t38 = (v19150 ^ v19143)
   t39 = (v19174 ^ v19172)
   t40 = (v19176 * v19172)
   t41 = (v19187 >> 0x3c)
   t42 = (v19196 >> 0x20)
   t43 = (v19198 >> (zext<64>(extract<7:0>(v19189)) & 0x3f))
   t44 = (v19205 ^ v19183)
   t45 = (v19212 * v19172)
   t46 = (v19219 ^ v19128)
   t47 = (v19230 ^ v19223)
   t48 = (v19286 | v19232)
   t49 = concat(extract<63:8>(v19183), ((v19293 == 1) ? 0x1 : 0x0))
   t50 = (v19299 ^ v19297)
   t51 = (v19301 * v19297)
   t52 = (v19312 >> 0x3c)
   t53 = (v19321 >> 0x20)
   t54 = (v19323 >> (zext<64>(extract<7:0>(v19314)) & 0x3f))
   t55 = concat(0x0, (0x1 & ((v19293 == 1) ? 0x1 : 0x0)))
   t56 = (v19330 ^ v19308)
   t57 = (v19346 * v19297)
   t58 = (v19353 ^ v19128)
   t59 = (v19364 ^ v19357)
   t60 = concat(0x0, ((v19378 == 1) ? 0x1 : 0x0))
   t61 = (v19397 ^ v19395)
   t62 = (v19399 * v19395)
   t63 = (v19410 >> 0x3c)
   t64 = (v19419 >> 0x20)
   t65 = (v19421 >> (zext<64>(extract<7:0>(v19412)) & 0x3f))
   t66 = zext<?>(v19436)
   t67 = zext<?>(v19439)
   t68 = (v19428 ^ v19406)
   t69 = (v19458 * v19395)
   t70 = (v19465 ^ v19128)
   t71 = (v19487 - v19031)
   t72 = (v19489 - v19282)
   t73 = (v19507 + v19499)
   t74 = (v19509 * v19440)
   t75 = (v19633 - v19608)
   t76 = (v19717 + v19654)
   t77 = (v19641 + v19662)
   t78 = (v19806 + v19031)
   t79 = (v19824 - v19816)
   t80 = (v20223 - v19608)
   t81 = (v20239 - v19847)
   t82 = (v20255 + v20247)
   t83 = (v19816 + v2792)
   t84 = (v20265 + v19847)
   t85 = (v20281 + v20273)
   t86 = extract<63:56>(v2059)
   t87 = extract<55:48>(v2059)
   t88 = extract<47:40>(v2059)
   t89 = extract<39:32>(v2059)
   t90 = extract<31:24>(v2059)
   t91 = extract<23:16>(v2059)
   t92 = extract<15:8>(v2059)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2056)
  t101 = extract<55:48>(v2056)
  t102 = extract<47:40>(v2056)
  t103 = extract<39:32>(v2056)
  t104 = extract<31:24>(v2056)
  t105 = extract<23:16>(v2056)
  t106 = extract<15:8>(v2056)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2049)
  t115 = extract<55:48>(v2049)
  t116 = extract<47:40>(v2049)
  t117 = extract<39:32>(v2049)
  t118 = extract<31:24>(v2049)
  t119 = extract<23:16>(v2049)
  t120 = extract<15:8>(v2049)
  t121 = extract<63:56>(v2055)
  t122 = extract<55:48>(v2055)
  t123 = extract<47:40>(v2055)
  t124 = extract<39:32>(v2055)
  t125 = extract<31:24>(v2055)
  t126 = extract<23:16>(v2055)
  t127 = extract<15:8>(v2055)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2051)
  t136 = extract<55:48>(v2051)
  t137 = extract<47:40>(v2051)
  t138 = extract<39:32>(v2051)
  t139 = extract<31:24>(v2051)
  t140 = extract<23:16>(v2051)
  t141 = extract<15:8>(v2051)
  t142 = extract<63:56>(v2247)
  t143 = extract<55:48>(v2247)
  t144 = extract<47:40>(v2247)
  t145 = extract<39:32>(v2247)
  t146 = extract<31:24>(v2247)
  t147 = extract<23:16>(v2247)
  t148 = extract<15:8>(v2247)
  t149 = extract<63:56>(v2058)
  t150 = extract<55:48>(v2058)
  t151 = extract<47:40>(v2058)
  t152 = extract<39:32>(v2058)
  t153 = extract<31:24>(v2058)
  t154 = extract<23:16>(v2058)
  t155 = extract<15:8>(v2058)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2805)
  t171 = extract<55:48>(v2805)
  t172 = extract<47:40>(v2805)
  t173 = extract<39:32>(v2805)
  t174 = extract<31:24>(v2805)
  t175 = extract<23:16>(v2805)
  t176 = extract<15:8>(v2805)
  t177 = extract<63:56>(v2831)
  t178 = extract<55:48>(v2831)
  t179 = extract<47:40>(v2831)
  t180 = extract<39:32>(v2831)
  t181 = extract<31:24>(v2831)
  t182 = extract<23:16>(v2831)
  t183 = extract<15:8>(v2831)
  t184 = (extract<31:0>(v2894) + zext<?>(v2903))
  t185 = extract<63:56>(v3042)
  t186 = extract<55:48>(v3042)
  t187 = extract<47:40>(v3042)
  t188 = extract<39:32>(v3042)
  t189 = extract<31:24>(v3042)
  t190 = extract<23:16>(v3042)
  t191 = extract<15:8>(v3042)
  t192 = extract<63:56>(v3068)
  t193 = extract<55:48>(v3068)
  t194 = extract<47:40>(v3068)
  t195 = extract<39:32>(v3068)
  t196 = extract<31:24>(v3068)
  t197 = extract<23:16>(v3068)
  t198 = extract<15:8>(v3068)
  t199 = extract<63:56>(v3081)
  t200 = extract<55:48>(v3081)
  t201 = extract<47:40>(v3081)
  t202 = extract<39:32>(v3081)
  t203 = extract<31:24>(v3081)
  t204 = extract<23:16>(v3081)
  t205 = extract<15:8>(v3081)
  t206 = extract<63:56>(v3096)
  t207 = extract<55:48>(v3096)
  t208 = extract<47:40>(v3096)
  t209 = extract<39:32>(v3096)
  t210 = extract<31:24>(v3096)
  t211 = extract<23:16>(v3096)
  t212 = extract<15:8>(v3096)
  t213 = extract<63:56>(v3111)
  t214 = extract<55:48>(v3111)
  t215 = extract<47:40>(v3111)
  t216 = extract<39:32>(v3111)
  t217 = extract<31:24>(v3111)
  t218 = extract<23:16>(v3111)
  t219 = extract<15:8>(v3111)
  t220 = extract<63:56>(v3124)
  t221 = extract<55:48>(v3124)
  t222 = extract<47:40>(v3124)
  t223 = extract<39:32>(v3124)
  t224 = extract<31:24>(v3124)
  t225 = extract<23:16>(v3124)
  t226 = extract<15:8>(v3124)
  t227 = extract<63:56>(v3137)
  t228 = extract<55:48>(v3137)
  t229 = extract<47:40>(v3137)
  t230 = extract<39:32>(v3137)
  t231 = extract<31:24>(v3137)
  t232 = extract<23:16>(v3137)
  t233 = extract<15:8>(v3137)
  t234 = extract<63:56>(v3094)
  t235 = extract<55:48>(v3094)
  t236 = extract<47:40>(v3094)
  t237 = extract<39:32>(v3094)
  t238 = extract<31:24>(v3094)
  t239 = extract<23:16>(v3094)
  t240 = extract<15:8>(v3094)
  t241 = extract<63:56>(v3265)
  t242 = extract<55:48>(v3265)
  t243 = extract<47:40>(v3265)
  t244 = extract<39:32>(v3265)
  t245 = extract<31:24>(v3265)
  t246 = extract<23:16>(v3265)
  t247 = extract<15:8>(v3265)
  t248 = extract<31:0>(v3265)
  t249 = extract<63:56>(v3316)
  t250 = extract<55:48>(v3316)
  t251 = extract<47:40>(v3316)
  t252 = extract<39:32>(v3316)
  t253 = extract<31:24>(v3316)
  t254 = extract<23:16>(v3316)
  t255 = extract<15:8>(v3316)
  t256 = extract<63:56>(v3361)
  t257 = extract<55:48>(v3361)
  t258 = extract<47:40>(v3361)
  t259 = extract<39:32>(v3361)
  t260 = extract<31:24>(v3361)
  t261 = extract<23:16>(v3361)
  t262 = extract<15:8>(v3361)
  t263 = extract<63:56>(v19152)
  t264 = extract<55:48>(v19152)
  t265 = extract<47:40>(v19152)
  t266 = extract<39:32>(v19152)
  t267 = extract<31:24>(v19152)
  t268 = extract<23:16>(v19152)
  t269 = extract<15:8>(v19152)
  t270 = extract<63:56>(v19232)
  t271 = extract<55:48>(v19232)
  t272 = extract<47:40>(v19232)
  t273 = extract<39:32>(v19232)
  t274 = extract<31:24>(v19232)
  t275 = extract<23:16>(v19232)
  t276 = extract<15:8>(v19232)
  t277 = extract<63:56>(v19373)
  t278 = extract<55:48>(v19373)
  t279 = extract<47:40>(v19373)
  t280 = extract<39:32>(v19373)
  t281 = extract<31:24>(v19373)
  t282 = extract<23:16>(v19373)
  t283 = extract<15:8>(v19373)
  t284 = (0x1 & ((v19293 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v19435)
  t286 = (extract<31:0>(v19393) & v19436)
  t287 = extract<63:56>(v19440)
  t288 = extract<55:48>(v19440)
  t289 = extract<47:40>(v19440)
  t290 = extract<39:32>(v19440)
  t291 = extract<31:24>(v19439)
  t292 = extract<23:16>(v19439)
  t293 = extract<15:8>(v19439)
  t294 = extract<63:56>(v19469)
  t295 = extract<55:48>(v19469)
  t296 = extract<47:40>(v19469)
  t297 = extract<39:32>(v19469)
  t298 = extract<31:24>(v19469)
  t299 = extract<23:16>(v19469)
  t300 = extract<15:8>(v19469)
  t301 = extract<63:56>(v19608)
  t302 = extract<55:48>(v19608)
  t303 = extract<47:40>(v19608)
  t304 = extract<39:32>(v19608)
  t305 = extract<31:24>(v19608)
  t306 = extract<23:16>(v19608)
  t307 = extract<15:8>(v19608)
  t308 = extract<63:56>(v20313)
  t309 = extract<55:48>(v20313)
  t310 = extract<47:40>(v20313)
  t311 = extract<39:32>(v20313)
  t312 = extract<31:24>(v20313)
  t313 = extract<23:16>(v20313)
  t314 = extract<15:8>(v20313)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eff01e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180da31d2: mov rbp, rsp
    rbp = v2770;

    // 0x180da31d5: sub rsp, 0x400
    rsp = 0x7fff001fea30;

    // 0x180da31dc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180da31e7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180da3202: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180da321b: imul rax, rcx
    rax = t1;

    // 0x180da323e: mov rcx, rsi
    rcx = v2852;

    // 0x180da3244: lea rdx, [rax + rsi]
    rdx = v2846;

    // 0x180da3248: and rdx, rdi
    rdx = t2;

    // 0x180da324f: shr rax, 0x21
    rax = t3;

    // 0x180da3256: adc eax, esi
    rax = t4;

    // 0x180da3258: shl rax, 0x21
    rax = t5;

    // 0x180da325c: or rax, rdx
    rax = t6;

    // 0x180da325f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180da327a: mov r8, rsi
    r8 = v2951;

    // 0x180da329e: mov rcx, rdx
    rcx = v2985;

    // 0x180da32a1: mov rbx, rdx
    rbx = v2985;

    // 0x180da32a4: sub rcx, rax
    rcx = t7;

    // 0x180da32a7: imul rcx, rsi
    rcx = v2991;

    // 0x180da32ab: mov r11, rsi
    r11 = v2983;

    // 0x180da32cd: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180da32d9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180da32e5: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x180da32f1: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180da3300: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180da3308: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180da3317: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180da331f: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180da332e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180da333d: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180da336a: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180da33ad: mov rax, rsi
    rax = v3094;

    // 0x180da33b0: and rax, rdi
    rax = t8;

    // 0x180da33b3: add rcx, rsi
    rcx = v3094;

    // 0x180da33b6: and rcx, rdi
    rcx = t9;

    // 0x180da33b9: shr rsi, 0x21
    rsi = t10;

    // 0x180da33d6: lea edx, [rax + rsi]
    rdx = t11;

    // 0x180da33d9: shl rdx, 0x21
    rdx = t12;

    // 0x180da33dd: or rdx, rcx
    rdx = t13;

    // 0x180da33e0: mov rax, rbx
    rax = v2989;

    // 0x180da33e3: sub rax, rdx
    rax = t14;

    // 0x180da33e6: mov rbx, rdx
    rbx = v3316;

    // 0x180da33f0: imul rax, r11
    rax = v3325;

    // 0x180da340b: imul rcx, r10
    rcx = t15;

    // 0x180da340f: mov r11, rcx
    r11 = v3361;

    // 0x180da343a: mov r15, rdi
    r15 = v3401;

    // 0x180da345c: imul rdi, r10
    rdi = t16;

    // 0x180da3460: add rdi, rbp
    rdi = t17;

    // 0x180da3463: add rdi, -0x320
    rdi = t18;

    // 0x180da346a: add rsi, rdi
    rsi = v3436;

    // 0x180da346d: sub rsi, rdx
    rsi = t19;

    // 0x180da347a: add rdi, rsi
    rdi = t20;

    // 0x180da347d: add rcx, r11
    rcx = v3365;

    // 0x180da3480: add rcx, rdx
    rcx = t21;

    // 0x180da348c: imul rdi, rdx
    rdi = v3462;

    // 0x180da3490: mov r8, rdx
    r8 = v3495;

    // 0x180da349a: add rcx, rdi
    rcx = t22;

    // 0x180da34c8: mov rax, r9
    rax = v3109;

    // 0x180da34ed: add rcx, rax
    rcx = v3583;

    // 0x180da3500: mov r10, rax
    r10 = v3601;

    // 0x180da3517: mov rdi, rax
    rdi = v3631;

    // 0x180da3522: mov rax, qword ptr [rbp - 0x50]
    rax = v3191;

    // 0x180da352c: mov r11, rax
    r11 = v3645;

    // 0x180da3533: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180da3562: imul rdi, r8
    rdi = v3639;

    // 0x180da3581: lea rdx, [rsi + r10]
    rdx = v3616;

    // 0x180da364a: mov r14, r11
    r14 = v3656;

    // 0x180da3711: mov rsi, rdx
    rsi = v4394;

    // 0x180da3714: xor rsi, r8
    rsi = v4401;

    // 0x180da371b: mov rcx, rsi
    rcx = v4412;

    // 0x180da3722: mov rdi, rsi
    rdi = v4412;

    // 0x180da3739: mov r10, rdx
    r10 = v4394;

    // 0x180da373c: xor r10, r9
    r10 = v4448;

    // 0x180da3743: mov rcx, r10
    rcx = v4459;

    // 0x180da374a: mov rsi, r10
    rsi = v4459;

    // 0x180da376c: mov r9, rdx
    r9 = v4394;

    // 0x180da376f: xor r9, r8
    r9 = v4510;

    // 0x180da3776: mov rcx, r9
    rcx = v4521;

    // 0x180da377d: mov r10, r9
    r10 = v4521;

    // 0x180da37b8: xor rdx, r8
    rdx = v4593;

    // 0x180da37bf: mov rcx, rdx
    rcx = v4602;

    // 0x180da37c6: mov r9, rdx
    r9 = v4602;

    // 0x180da3813: mov r11, r15
    r11 = v3641;

    // 0x180da3862: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3909;

    // 0x180da388c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3788;

    // 0x180da38af: mov rbx, rdx
    rbx = v4953;

    // 0x180da38c3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3191;

    // 0x180da38e1: mov rax, rsi
    rax = v5033;

    // 0x180da38e8: mov rcx, r11
    rcx = v4738;

    // 0x180da3909: mov rax, rbx
    rax = v5004;

    // 0x180da3a0b: mov r15, rdx
    r15 = v5563;

    // 0x180da3a0e: xor r15, r14
    r15 = v5570;

    // 0x180da3a15: mov rcx, r15
    rcx = v5581;

    // 0x180da3a1c: mov rsi, r15
    rsi = v5581;

    // 0x180da3a30: mov rbx, rdx
    rbx = v5563;

    // 0x180da3a33: xor rbx, r8
    rbx = v5610;

    // 0x180da3a3a: mov rcx, rbx
    rcx = v5621;

    // 0x180da3a41: mov rdi, rbx
    rdi = v5621;

    // 0x180da3a73: mov rsi, rdx
    rsi = v5563;

    // 0x180da3a76: xor rsi, r14
    rsi = v5688;

    // 0x180da3a7d: mov rcx, rsi
    rcx = v5699;

    // 0x180da3a84: mov rbx, rsi
    rbx = v5699;

    // 0x180da3ab2: xor rdx, r8
    rdx = v5762;

    // 0x180da3ab9: mov rcx, rdx
    rcx = v5771;

    // 0x180da3ac0: mov rbx, rdx
    rbx = v5771;

    // 0x180da3ae6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3191;

    // 0x180da3af4: mov rdi, rdx
    rdi = v5843;

    // 0x180da3b17: mov r8, rdi
    r8 = v5863;

    // 0x180da3b30: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4850;

    // 0x180da3b72: mov r11, rax
    r11 = v6042;

    // 0x180da3b75: xor r11, r10
    r11 = v6049;

    // 0x180da3b7c: mov rcx, r11
    rcx = v6060;

    // 0x180da3b83: mov rsi, r11
    rsi = v6060;

    // 0x180da3b97: mov rbx, rax
    rbx = v6042;

    // 0x180da3b9a: xor rbx, r8
    rbx = v6089;

    // 0x180da3ba1: mov rcx, rbx
    rcx = v6100;

    // 0x180da3ba8: mov r9, rbx
    r9 = v6100;

    // 0x180da3bda: mov r10, rax
    r10 = v6042;

    // 0x180da3bdd: xor r10, rsi
    r10 = v6167;

    // 0x180da3be4: mov rcx, r10
    rcx = v6178;

    // 0x180da3beb: mov r11, r10
    r11 = v6178;

    // 0x180da3c19: xor rax, r8
    rax = v6241;

    // 0x180da3c20: mov rcx, rax
    rcx = v6250;

    // 0x180da3c27: mov r10, rax
    r10 = v6250;

    // 0x180da3c83: mov rax, qword ptr [rbp - 0x90]
    rax = v3927;

    // 0x180da3c8e: mov rsi, rax
    rsi = v6401;

    // 0x180da3cba: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5495;

    // 0x180da3cdd: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3909;

    // 0x180da3d42: mov rax, qword ptr [rbp - 0x108]
    rax = v2932;

    // 0x180da3daa: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3191;

    // 0x180da3dae: mov r9, rsi
    r9 = v6901;

    // 0x180da3db5: mov r8, qword ptr [rbp - 0x38]
    r8 = v4738;

    // 0x180da3db9: mov rdx, r8
    rdx = v6912;

    // 0x180da3dcd: mov rdx, rsi
    rdx = v6901;

    // 0x180da3dd0: mov r14, rsi
    r14 = v6901;

    // 0x180da3dd7: mov rsi, r8
    rsi = v6912;

    // 0x180da3dda: mov rbx, r8
    rbx = v6912;

    // 0x180da3deb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3788;

    // 0x180da3def: mov rdx, rsi
    rdx = v6983;

    // 0x180da3e14: mov r10, rsi
    r10 = v6983;

    // 0x180da3e22: mov r10, rsi
    r10 = v6983;

    // 0x180da3e2d: mov r10, rbx
    r10 = v6957;

    // 0x180da3f10: mov r10, rax
    r10 = v7424;

    // 0x180da3f13: xor r10, rsi
    r10 = v7431;

    // 0x180da3f1a: mov rcx, r10
    rcx = v7442;

    // 0x180da3f21: mov r9, r10
    r9 = v7442;

    // 0x180da3f35: mov r14, rax
    r14 = v7424;

    // 0x180da3f38: xor r14, r11
    r14 = v7471;

    // 0x180da3f3f: mov rcx, r14
    rcx = v7482;

    // 0x180da3f46: mov r15, r14
    r15 = v7482;

    // 0x180da3f78: mov r11, rax
    r11 = v7424;

    // 0x180da3f7b: xor r11, rsi
    r11 = v7549;

    // 0x180da3f82: mov rcx, r11
    rcx = v7560;

    // 0x180da3f89: mov r14, r11
    r14 = v7560;

    // 0x180da3f90: shr r14, cl
    r14 = v7575;

    // 0x180da3fb7: xor rax, r10
    rax = v7623;

    // 0x180da3fbe: mov rcx, rax
    rcx = v7632;

    // 0x180da3fc5: mov r11, rax
    r11 = v7632;

    // 0x180da3fec: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5843;

    // 0x180da406a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3191;

    // 0x180da406e: mov rax, r11
    rax = v7903;

    // 0x180da4075: mov r15, qword ptr [rbp - 0x30]
    r15 = v3788;

    // 0x180da4079: mov rcx, r15
    rcx = v7914;

    // 0x180da4087: mov r12, qword ptr [rbp - 0x38]
    r12 = v4738;

    // 0x180da408b: mov rdx, r12
    rdx = v7936;

    // 0x180da40b7: mov rdi, rax
    rdi = v8012;

    // 0x180da40c0: mov r13, r11
    r13 = v7903;

    // 0x180da40c7: mov rax, r12
    rax = v7936;

    // 0x180da4107: mov rcx, r15
    rcx = v7914;

    // 0x180da4123: mov rdx, r11
    rdx = v7903;

    // 0x180da412a: mov rsi, r15
    rsi = v7914;

    // 0x180da4138: mov r9, r12
    r9 = v7936;

    // 0x180da4161: mov rax, qword ptr [rbp - 0xa8]
    rax = v3178;

    // 0x180da416b: mov rcx, r11
    rcx = v7903;

    // 0x180da4174: mov rdi, r12
    rdi = v7936;

    // 0x180da4177: mov rax, r12
    rax = v7936;

    // 0x180da419c: mov r10, r15
    r10 = v7914;

    // 0x180da419f: mov rax, r15
    rax = v7914;

    // 0x180da41ad: mov rsi, r11
    rsi = v7903;

    // 0x180da41b9: mov rax, r15
    rax = v7914;

    // 0x180da41c7: mov r15, rdi
    r15 = v8319;

    // 0x180da4271: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4738;

    // 0x180da4291: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3178;

    // 0x180da42b0: mov rsi, r8
    rsi = v8803;

    // 0x180da42b3: xor rsi, rdx
    rsi = v8810;

    // 0x180da42ba: mov rcx, rsi
    rcx = v8821;

    // 0x180da42c1: mov r14, rsi
    r14 = v8821;

    // 0x180da42df: mov rsi, r8
    rsi = v8803;

    // 0x180da42e2: xor rsi, rdx
    rsi = v8868;

    // 0x180da42e9: mov rcx, rsi
    rcx = v8879;

    // 0x180da42f0: mov rdi, rsi
    rdi = v8879;

    // 0x180da431b: mov rdi, r8
    rdi = v8803;

    // 0x180da431e: xor rdi, rsi
    rdi = v8935;

    // 0x180da4325: mov rcx, rdi
    rcx = v8946;

    // 0x180da432c: mov rbx, rdi
    rbx = v8946;

    // 0x180da4357: xor r8, rdi
    r8 = v9002;

    // 0x180da435e: mov rcx, r8
    rcx = v9011;

    // 0x180da4365: mov rbx, r8
    rbx = v9011;

    // 0x180da43f5: mov rsi, rax
    rsi = v9239;

    // 0x180da43f8: xor rsi, rdx
    rsi = v9246;

    // 0x180da43ff: mov rcx, rsi
    rcx = v9257;

    // 0x180da4406: mov rdi, rsi
    rdi = v9257;

    // 0x180da440d: shr rdi, cl
    rdi = v9272;

    // 0x180da441a: mov rbx, rax
    rbx = v9239;

    // 0x180da441d: xor rbx, r11
    rbx = v9286;

    // 0x180da4424: mov rcx, rbx
    rcx = v9297;

    // 0x180da442b: mov r15, rbx
    r15 = v9297;

    // 0x180da445d: mov r11, rax
    r11 = v9239;

    // 0x180da4460: xor r11, rsi
    r11 = v9364;

    // 0x180da4467: mov rcx, r11
    rcx = v9375;

    // 0x180da446e: mov rbx, r11
    rbx = v9375;

    // 0x180da449c: xor rax, rdx
    rax = v9438;

    // 0x180da44a3: mov rcx, rax
    rcx = v9447;

    // 0x180da44aa: mov r11, rax
    r11 = v9447;

    // 0x180da44db: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8275;

    // 0x180da450c: mov rsi, qword ptr [rbp - 0x270]
    rsi = v8031;

    // 0x180da453a: mov rsi, qword ptr [rbp - 0x288]
    rsi = v8131;

    // 0x180da4568: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8717;

    // 0x180da45c2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5843;

    // 0x180da461c: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v7884;

    // 0x180da4638: mov rax, rsi
    rax = v10061;

    // 0x180da465a: mov r14, qword ptr [rbp - 0x1f0]
    r14 = v7814;

    // 0x180da46ac: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3163;

    // 0x180da46ca: mov r14, rdx
    r14 = v10233;

    // 0x180da46db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7984;

    // 0x180da471c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3788;

    // 0x180da4720: mov rax, rdx
    rax = v10407;

    // 0x180da4755: mov rdi, r12
    rdi = v8792;

    // 0x180da475d: mov rax, rdx
    rax = v10407;

    // 0x180da476c: mov r10, rax
    r10 = v10500;

    // 0x180da478e: mov r11, r12
    r11 = v8792;

    // 0x180da47bb: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4002;

    // 0x180da47fd: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4040;

    // 0x180da489e: mov rax, r14
    rax = v10875;

    // 0x180da48ee: mov rsi, r10
    rsi = v11107;

    // 0x180da48f1: xor rsi, rax
    rsi = v11114;

    // 0x180da48f8: mov rcx, rsi
    rcx = v11125;

    // 0x180da48ff: mov r11, rsi
    r11 = v11125;

    // 0x180da4913: mov r15, r10
    r15 = v11107;

    // 0x180da4916: xor r15, r9
    r15 = v11154;

    // 0x180da491d: mov rcx, r15
    rcx = v11165;

    // 0x180da4924: mov rdx, r15
    rdx = v11165;

    // 0x180da4938: mov r12, r10
    r12 = v11107;

    // 0x180da493b: xor r12, r14
    r12 = v11194;

    // 0x180da4942: mov rcx, r12
    rcx = v11205;

    // 0x180da4949: mov r13, r12
    r13 = v11205;

    // 0x180da4961: mov rax, qword ptr [rbp - 0xa8]
    rax = v3178;

    // 0x180da498b: xor r10, r8
    r10 = v11311;

    // 0x180da4992: mov rcx, r10
    rcx = v11320;

    // 0x180da4999: mov rax, r10
    rax = v11320;

    // 0x180da4a26: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v10715;

    // 0x180da4a84: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3178;

    // 0x180da4a91: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4957;

    // 0x180da4a9f: mov rsi, rax
    rsi = v11668;

    // 0x180da4abc: mov r14, r8
    r14 = v11651;

    // 0x180da4ac2: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5006;

    // 0x180da4ae2: mov r13, r10
    r13 = v11764;

    // 0x180da4aec: mov r10, r14
    r10 = v11716;

    // 0x180da4aef: mov rdi, r14
    rdi = v11716;

    // 0x180da4af6: mov r8, qword ptr [rbp - 0x110]
    r8 = v5152;

    // 0x180da4b1b: mov r15, r14
    r15 = v11716;

    // 0x180da4b30: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v5188;

    // 0x180da4b9a: mov r8, r11
    r8 = v11949;

    // 0x180da4c08: mov rbx, r11
    rbx = v12194;

    // 0x180da4c0b: xor rbx, rax
    rbx = v12201;

    // 0x180da4c12: mov rcx, rbx
    rcx = v12212;

    // 0x180da4c19: mov r10, rbx
    r10 = v12212;

    // 0x180da4c2d: mov r8, r11
    r8 = v12194;

    // 0x180da4c30: xor r8, rax
    r8 = v12241;

    // 0x180da4c37: mov rcx, r8
    rcx = v12252;

    // 0x180da4c3e: mov rdx, r8
    rdx = v12252;

    // 0x180da4c52: mov rdi, r11
    rdi = v12194;

    // 0x180da4c55: xor rdi, rax
    rdi = v12281;

    // 0x180da4c5c: mov rcx, rdi
    rcx = v12292;

    // 0x180da4c63: mov rsi, rdi
    rsi = v12292;

    // 0x180da4c77: xor r11, r12
    r11 = v12321;

    // 0x180da4c7e: mov rcx, r11
    rcx = v12330;

    // 0x180da4c85: mov r9, r11
    r9 = v12330;

    // 0x180da4c97: mov rax, qword ptr [rbp - 0x30]
    rax = v3788;

    // 0x180da4ca2: mov r15, rax
    r15 = v12375;

    // 0x180da4d8c: mov rdx, r9
    rdx = v12670;

    // 0x180da4d8f: xor rdx, rax
    rdx = v12677;

    // 0x180da4d96: mov rcx, rdx
    rcx = v12688;

    // 0x180da4d9d: mov r11, rdx
    r11 = v12688;

    // 0x180da4db1: mov r8, r9
    r8 = v12670;

    // 0x180da4db4: xor r8, rdi
    r8 = v12717;

    // 0x180da4dbb: mov rcx, r8
    rcx = v12728;

    // 0x180da4dc2: mov rsi, r8
    rsi = v12728;

    // 0x180da4dd6: mov r14, r9
    r14 = v12670;

    // 0x180da4dd9: xor r14, rbx
    r14 = v12757;

    // 0x180da4de0: mov rcx, r14
    rcx = v12768;

    // 0x180da4de7: mov r15, r14
    r15 = v12768;

    // 0x180da4dfb: xor r9, r13
    r9 = v12797;

    // 0x180da4e02: mov rcx, r9
    rcx = v12806;

    // 0x180da4e09: mov rax, r9
    rax = v12806;

    // 0x180da4e7b: mov rax, qword ptr [rbp - 0xd8]
    rax = v11764;

    // 0x180da4e88: mov rdx, rax
    rdx = v12964;

    // 0x180da4eaf: mov rax, qword ptr [rbp - 0x1c8]
    rax = v10690;

    // 0x180da4eba: mov rdx, rax
    rdx = v13029;

    // 0x180da4eea: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v12114;

    // 0x180da4f5b: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v10242;

    // 0x180da4fa7: mov rsi, qword ptr [rbp - 0x190]
    rsi = v11570;

    // 0x180da4fbd: mov rax, rsi
    rax = v13447;

    // 0x180da4fdb: mov rax, qword ptr [rbp - 0x78]
    rax = v7984;

    // 0x180da4fe6: mov rsi, rax
    rsi = v13500;

    // 0x180da5027: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v10517;

    // 0x180da509a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3163;

    // 0x180da513f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3178;

    // 0x180da5146: mov rdx, r8
    rdx = v13994;

    // 0x180da514d: mov rax, qword ptr [rbp - 0x1c0]
    rax = v6987;

    // 0x180da515b: mov rdi, rax
    rdi = v14011;

    // 0x180da5180: mov rdi, r8
    rdi = v13994;

    // 0x180da5183: mov r11, r8
    r11 = v13994;

    // 0x180da518a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7918;

    // 0x180da51a7: mov rdi, r11
    rdi = v14077;

    // 0x180da51ae: mov r8, qword ptr [rbp - 0x120]
    r8 = v7041;

    // 0x180da51e8: mov r8, r11
    r8 = v14077;

    // 0x180da51fd: mov r11, qword ptr [rbp - 0x70]
    r11 = v7061;

    // 0x180da5263: mov r9, r11
    r9 = v14337;

    // 0x180da52d2: mov rdx, r8
    rdx = v14584;

    // 0x180da52d5: xor rdx, rax
    rdx = v14591;

    // 0x180da52dc: mov rcx, rdx
    rcx = v14602;

    // 0x180da52e3: mov rsi, rdx
    rsi = v14602;

    // 0x180da52f7: mov r11, r8
    r11 = v14584;

    // 0x180da52fa: xor r11, rax
    r11 = v14631;

    // 0x180da5301: mov rcx, r11
    rcx = v14642;

    // 0x180da5308: mov rbx, r11
    rbx = v14642;

    // 0x180da531c: mov r10, r8
    r10 = v14584;

    // 0x180da531f: xor r10, r14
    r10 = v14671;

    // 0x180da5326: mov rcx, r10
    rcx = v14682;

    // 0x180da532d: mov r12, r10
    r12 = v14682;

    // 0x180da5341: xor r8, r15
    r8 = v14711;

    // 0x180da5348: mov rcx, r8
    rcx = v14720;

    // 0x180da534f: mov r13, r8
    r13 = v14720;

    // 0x180da5361: mov r9, qword ptr [rbp - 0x30]
    r9 = v12375;

    // 0x180da540b: mov rax, qword ptr [rbp - 0x28]
    rax = v4850;

    // 0x180da540f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14199;

    // 0x180da5420: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3178;

    // 0x180da5427: mov rdx, r10
    rdx = v15025;

    // 0x180da542e: mov r8, qword ptr [rbp - 0x240]
    r8 = v8160;

    // 0x180da546e: mov rdx, r10
    rdx = v15025;

    // 0x180da5475: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8209;

    // 0x180da5492: mov r13, rdi
    r13 = v15183;

    // 0x180da549c: mov rcx, r10
    rcx = v15025;

    // 0x180da54a3: mov rdx, qword ptr [rbp - 0x220]
    rdx = v8393;

    // 0x180da54bc: mov rdx, r10
    rdx = v15025;

    // 0x180da54c3: mov r9, qword ptr [rbp - 0x238]
    r9 = v8431;

    // 0x180da555d: mov rdi, r9
    rdi = v15362;

    // 0x180da55ac: mov r10, r12
    r10 = v15613;

    // 0x180da55b9: xor r10, rax
    r10 = v15622;

    // 0x180da55c0: mov rcx, r10
    rcx = v15631;

    // 0x180da55c7: mov r14, r10
    r14 = v15631;

    // 0x180da55db: mov r9, r12
    r9 = v15613;

    // 0x180da55de: xor r9, rax
    r9 = v15660;

    // 0x180da55e5: mov rcx, r9
    rcx = v15671;

    // 0x180da55ec: mov rax, r9
    rax = v15671;

    // 0x180da5600: mov r8, r12
    r8 = v15613;

    // 0x180da5603: xor r8, r15
    r8 = v15700;

    // 0x180da560a: mov rcx, r8
    rcx = v15711;

    // 0x180da5611: mov rdi, r8
    rdi = v15711;

    // 0x180da5625: xor r12, r11
    r12 = v15740;

    // 0x180da562c: mov rcx, r12
    rcx = v15749;

    // 0x180da5633: mov rsi, r12
    rsi = v15749;

    // 0x180da5647: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12375;

    // 0x180da570f: mov rdx, r8
    rdx = v16067;

    // 0x180da5712: xor rdx, r14
    rdx = v16074;

    // 0x180da5719: mov rcx, rdx
    rcx = v16085;

    // 0x180da5720: mov r9, rdx
    r9 = v16085;

    // 0x180da5734: mov rbx, r8
    rbx = v16067;

    // 0x180da5737: xor rbx, rdi
    rbx = v16114;

    // 0x180da573e: mov rcx, rbx
    rcx = v16125;

    // 0x180da5745: mov r12, rbx
    r12 = v16125;

    // 0x180da5759: mov r11, r8
    r11 = v16067;

    // 0x180da575c: xor r11, r10
    r11 = v16154;

    // 0x180da5763: mov rcx, r11
    rcx = v16165;

    // 0x180da576a: mov r13, r11
    r13 = v16165;

    // 0x180da577e: xor r8, r15
    r8 = v16194;

    // 0x180da5785: mov rcx, r8
    rcx = v16203;

    // 0x180da578c: mov rax, r8
    rax = v16203;

    // 0x180da57f5: mov rax, qword ptr [rbp - 0xc0]
    rax = v15183;

    // 0x180da5802: mov rdi, rax
    rdi = v16361;

    // 0x180da581e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15809;

    // 0x180da5826: mov r10, qword ptr [rbp - 0x68]
    r10 = v14199;

    // 0x180da5842: mov r11, r10
    r11 = v16424;

    // 0x180da5859: mov rax, qword ptr [rbp - 0x110]
    rax = v14174;

    // 0x180da5864: mov r14, rax
    r14 = v16491;

    // 0x180da588d: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v15369;

    // 0x180da58e7: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3178;

    // 0x180da5900: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v10242;

    // 0x180da5952: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15002;

    // 0x180da5965: mov rax, rdx
    rax = v16909;

    // 0x180da5979: mov r10, qword ptr [rbp - 0x208]
    r10 = v10597;

    // 0x180da5a0a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3163;

    // 0x180da5aa7: mov r11, qword ptr [rbp - 0x150]
    r11 = v3721;

    // 0x180da5ac2: mov r10, qword ptr [rbp - 0x88]
    r10 = v3672;

    // 0x180da5ac9: mov rax, r10
    rax = v17382;

    // 0x180da5acc: xor rax, rdi
    rax = v17380;

    // 0x180da5ad3: mov rcx, rax
    rcx = v17393;

    // 0x180da5ada: mov rsi, rax
    rsi = v17393;

    // 0x180da5af1: mov r9, r10
    r9 = v17382;

    // 0x180da5af4: xor r9, r8
    r9 = v17429;

    // 0x180da5afb: mov rcx, r9
    rcx = v17440;

    // 0x180da5b02: mov rax, r9
    rax = v17440;

    // 0x180da5b3d: mov r8, r10
    r8 = v17382;

    // 0x180da5b40: xor r8, rsi
    r8 = v17520;

    // 0x180da5b47: mov rcx, r8
    rcx = v17531;

    // 0x180da5b4e: mov r9, r8
    r9 = v17531;

    // 0x180da5b55: shr r9, cl
    r9 = v17546;

    // 0x180da5b62: mov r14, rax
    r14 = v17480;

    // 0x180da5b96: mov r8, r10
    r8 = v17382;

    // 0x180da5b99: xor r8, rdi
    r8 = v17636;

    // 0x180da5ba0: mov rcx, r8
    rcx = v17647;

    // 0x180da5ba7: mov r9, r8
    r9 = v17647;

    // 0x180da5bb1: mov rax, qword ptr [rbp - 0x160]
    rax = v3704;

    // 0x180da5bb8: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3742;

    // 0x180da5bf0: mov rax, r11
    rax = v17372;

    // 0x180da5bf7: mov r11, rcx
    r11 = v17739;

    // 0x180da5c01: mov rcx, r12
    rcx = v17754;

    // 0x180da5c07: mov rsi, rcx
    rsi = v17758;

    // 0x180da5c0a: sub rsi, rax
    rsi = v17766;

    // 0x180da5c0d: add rax, rdx
    rax = v17360;

    // 0x180da5c10: mov r15, qword ptr [rbp - 0x168]
    r15 = v3495;

    // 0x180da5c17: imul rsi, r15
    rsi = v17768;

    // 0x180da5c2f: mov r9, rdi
    r9 = v17790;

    // 0x180da5c4a: or rsi, r9
    rsi = v17805;

    // 0x180da5c70: add rsi, rdi
    rsi = v17908;

    // 0x180da5c7b: sub rcx, rsi
    rcx = v17758;

    // 0x180da5c7e: imul rcx, r15
    rcx = v17939;

    // 0x180da5c82: add rsi, rdx
    rsi = v17360;

    // 0x180da5c93: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2932;

    // 0x180da5caa: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v3689;

    // 0x180da5cbe: add rbx, rdx
    rbx = v18000;

    // 0x180da5cc1: mov r13, qword ptr [rbp - 0x228]
    r13 = v2983;

    // 0x180da5cc8: imul rbx, r13
    rbx = v18012;

    // 0x180da5cd9: mov rsi, qword ptr [rbp - 0x300]
    rsi = v3055;

    // 0x180da5cf6: mov r15, qword ptr [rbp - 0x290]
    r15 = v3176;

    // 0x180da5cfd: mov rax, r15
    rax = v18071;

    // 0x180da5d00: sub rax, rcx
    rax = v18073;

    // 0x180da5d03: mov r14, qword ptr [rbp - 0x278]
    r14 = v3401;

    // 0x180da5d0e: add rax, rcx
    rax = v17959;

    // 0x180da5d3f: mov r9, qword ptr [rbp - 0x280]
    r9 = v3522;

    // 0x180da5d46: mov rdi, r9
    rdi = v18137;

    // 0x180da5d49: xor rdi, rsi
    rdi = v18135;

    // 0x180da5d50: mov rcx, rdi
    rcx = v18148;

    // 0x180da5d57: mov rdx, rdi
    rdx = v18148;

    // 0x180da5d6e: mov r8, r9
    r8 = v18137;

    // 0x180da5d71: mov r10, r9
    r10 = v18137;

    // 0x180da5d74: xor r8, rdi
    r8 = v18184;

    // 0x180da5d7b: mov rcx, r8
    rcx = v18197;

    // 0x180da5d82: mov r9, r8
    r9 = v18197;

    // 0x180da5d97: mov r8, r9
    r8 = v18237;

    // 0x180da5da4: mov rdi, r10
    rdi = v18188;

    // 0x180da5da7: xor rdi, rsi
    rdi = v18243;

    // 0x180da5dae: mov rcx, rdi
    rcx = v18254;

    // 0x180da5db5: mov r9, rdi
    r9 = v18254;

    // 0x180da5dd0: imul r11, r14
    r11 = v18063;

    // 0x180da5ddb: imul rax, r14
    rax = v18127;

    // 0x180da5e23: mov r9, r10
    r9 = v18188;

    // 0x180da5e26: mov r11, r10
    r11 = v18188;

    // 0x180da5e29: xor r9, rdi
    r9 = v18407;

    // 0x180da5e30: mov rcx, r9
    rcx = v18420;

    // 0x180da5e37: mov r10, r9
    r10 = v18420;

    // 0x180da5e67: or rcx, r8
    rcx = v18387;

    // 0x180da5e78: mov r9, r11
    r9 = v18411;

    // 0x180da5e7b: xor r9, r8
    r9 = v18512;

    // 0x180da5e82: mov rcx, r9
    rcx = v18523;

    // 0x180da5e89: mov r10, r9
    r10 = v18523;

    // 0x180da5ec0: mov rax, rcx
    rax = v18604;

    // 0x180da5ee2: mov rdx, rcx
    rdx = v18626;

    // 0x180da5ee5: mov r11, rcx
    r11 = v18626;

    // 0x180da5ee8: xor rdx, r8
    rdx = v18630;

    // 0x180da5eef: mov rcx, rdx
    rcx = v18643;

    // 0x180da5ef6: mov rdi, rdx
    rdi = v18643;

    // 0x180da5f0d: mov r10, r11
    r10 = v18634;

    // 0x180da5f10: xor r10, r9
    r10 = v18679;

    // 0x180da5f17: mov rcx, r10
    rcx = v18690;

    // 0x180da5f1e: mov rdx, r10
    rdx = v18690;

    // 0x180da5f40: mov r9, r11
    r9 = v18634;

    // 0x180da5f43: xor r9, r8
    r9 = v18741;

    // 0x180da5f4a: mov rcx, r9
    rcx = v18752;

    // 0x180da5f51: mov r10, r9
    r10 = v18752;

    // 0x180da5f7f: imul rsi, rax
    rsi = v18363;

    // 0x180da5f96: mov r9, r11
    r9 = v18634;

    // 0x180da5fa0: xor r9, r8
    r9 = v18837;

    // 0x180da5fa7: mov rcx, r9
    rcx = v18859;

    // 0x180da5fae: mov r10, r9
    r10 = v18859;

    // 0x180da5fd9: mov rax, rcx
    rax = v18920;

    // 0x180da5fed: mov r8, r11
    r8 = v18634;

    // 0x180da5ff0: xor r8, rdi
    r8 = v18940;

    // 0x180da5ff7: mov rcx, r8
    rcx = v18951;

    // 0x180da5ffe: mov r9, r8
    r9 = v18951;

    // 0x180da602d: add r15, rsi
    r15 = v18817;

    // 0x180da603a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3137;

    // 0x180da6041: mov r8, r14
    r8 = v19041;

    // 0x180da6044: xor r8, rsi
    r8 = t23;

    // 0x180da6047: imul r8, rsi
    r8 = t24;

    // 0x180da604b: mov rcx, r8
    rcx = v19052;

    // 0x180da604e: shr rcx, 0x3c
    rcx = t25;

    // 0x180da6052: mov rdi, r8
    rdi = v19052;

    // 0x180da6055: shr rdi, 0x20
    rdi = t26;

    // 0x180da6059: shr rdi, cl
    rdi = t27;

    // 0x180da6066: mov r10, r14
    r10 = v19041;

    // 0x180da6069: xor r10, r9
    r10 = t28;

    // 0x180da606c: imul r10, r9
    r10 = t29;

    // 0x180da6070: mov rcx, r10
    rcx = v19092;

    // 0x180da6073: shr rcx, 0x3c
    rcx = t30;

    // 0x180da6077: mov r11, r10
    r11 = v19092;

    // 0x180da607a: shr r11, 0x20
    r11 = t31;

    // 0x180da607e: shr r11, cl
    r11 = t32;

    // 0x180da6081: xor rdi, r8
    rdi = t33;

    // 0x180da6084: imul rdi, rsi
    rdi = t34;

    // 0x180da6088: xor r11, r10
    r11 = t35;

    // 0x180da608b: imul r11, r9
    r11 = t36;

    // 0x180da608f: xor r11, rdi
    r11 = t37;

    // 0x180da609c: xor rcx, r11
    rcx = t38;

    // 0x180da609f: mov r10, rcx
    r10 = v19152;

    // 0x180da60b3: mov r8, r14
    r8 = v19041;

    // 0x180da60b6: xor r8, rsi
    r8 = t39;

    // 0x180da60b9: imul r8, rsi
    r8 = t40;

    // 0x180da60bd: mov rcx, r8
    rcx = v19183;

    // 0x180da60c0: shr rcx, 0x3c
    rcx = t41;

    // 0x180da60c4: mov r9, r8
    r9 = v19183;

    // 0x180da60c7: shr r9, 0x20
    r9 = t42;

    // 0x180da60cb: shr r9, cl
    r9 = t43;

    // 0x180da60ce: xor r9, r8
    r9 = t44;

    // 0x180da60d1: imul r9, rsi
    r9 = t45;

    // 0x180da60d5: xor r9, rdi
    r9 = t46;

    // 0x180da60e2: xor rax, r9
    rax = t47;

    // 0x180da60ec: mov r12, qword ptr [rbp - 0x108]
    r12 = v2932;

    // 0x180da610d: imul rsi, rcx
    rsi = v19274;

    // 0x180da6111: mov rcx, r10
    rcx = v19159;

    // 0x180da6114: or rcx, rax
    rcx = t48;

    // 0x180da6117: sete r8b
    r8 = t49;

    // 0x180da6125: mov r10, r14
    r10 = v19041;

    // 0x180da6128: xor r10, r9
    r10 = t50;

    // 0x180da612b: imul r10, r9
    r10 = t51;

    // 0x180da612f: mov rcx, r10
    rcx = v19308;

    // 0x180da6132: shr rcx, 0x3c
    rcx = t52;

    // 0x180da6136: mov r11, r10
    r11 = v19308;

    // 0x180da6139: shr r11, 0x20
    r11 = t53;

    // 0x180da613d: shr r11, cl
    r11 = t54;

    // 0x180da6143: and bl, r8b
    rbx = t55;

    // 0x180da6146: xor r11, r10
    r11 = t56;

    // 0x180da6149: imul r11, r9
    r11 = t57;

    // 0x180da614d: xor r11, rdi
    r11 = t58;

    // 0x180da615c: xor rax, r11
    rax = t59;

    // 0x180da6166: sete cl
    rcx = t60;

    // 0x180da6169: mov r10, rcx
    r10 = v19391;

    // 0x180da6176: mov r9, r14
    r9 = v19041;

    // 0x180da6179: xor r9, r8
    r9 = t61;

    // 0x180da617c: imul r9, r8
    r9 = t62;

    // 0x180da6180: mov rcx, r9
    rcx = v19406;

    // 0x180da6183: shr rcx, 0x3c
    rcx = t63;

    // 0x180da6187: mov r11, r9
    r11 = v19406;

    // 0x180da618a: shr r11, 0x20
    r11 = t64;

    // 0x180da618e: shr r11, cl
    r11 = t65;

    // 0x180da6191: movzx ecx, bl
    rcx = t66;

    // 0x180da6194: and r10d, ecx
    r10 = t67;

    // 0x180da619e: xor r11, r9
    r11 = t68;

    // 0x180da61a1: imul r11, r8
    r11 = t69;

    // 0x180da61a5: xor r11, rdi
    r11 = t70;

    // 0x180da61af: mov rcx, r11
    rcx = v19469;

    // 0x180da61b2: sub rcx, r15
    rcx = t71;

    // 0x180da61b5: mov r8, rsi
    r8 = v19282;

    // 0x180da61b8: sub rcx, rsi
    rcx = t72;

    // 0x180da61c5: add r11, rcx
    r11 = t73;

    // 0x180da61c8: mov rax, qword ptr [rbp - 0x78]
    rax = v17752;

    // 0x180da61dd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3672;

    // 0x180da61e4: mov r9, rsi
    r9 = v19539;

    // 0x180da61e7: xor r9, rdi
    r9 = v19537;

    // 0x180da61ee: mov rcx, r9
    rcx = v19550;

    // 0x180da61f5: mov rdx, r9
    rdx = v19550;

    // 0x180da6211: imul r11, r10
    r11 = t74;

    // 0x180da6215: mov rdi, rdx
    rdi = v19590;

    // 0x180da6222: mov r14, r8
    r14 = v19497;

    // 0x180da6229: sub rdi, r11
    rdi = t75;

    // 0x180da622c: mov r13, r11
    r13 = v19608;

    // 0x180da623d: mov rbx, qword ptr [rbp - 0x290]
    rbx = v3176;

    // 0x180da6244: mov r11, rbx
    r11 = v19677;

    // 0x180da6247: xor r11, r10
    r11 = v19675;

    // 0x180da624e: mov rcx, r11
    rcx = v19688;

    // 0x180da6255: mov r8, r11
    r8 = v19688;

    // 0x180da6269: add r9, rdi
    r9 = t76;

    // 0x180da627d: mov r10, rbx
    r10 = v19677;

    // 0x180da6280: mov rdx, rbx
    rdx = v19677;

    // 0x180da6283: xor r10, rdi
    r10 = v19738;

    // 0x180da628a: mov rcx, r10
    rcx = v19751;

    // 0x180da6291: mov rbx, r10
    rbx = v19751;

    // 0x180da62a9: mov r12, qword ptr [rbp - 0x278]
    r12 = v3401;

    // 0x180da62b3: lea r10, [r14 + r13]
    r10 = t77;

    // 0x180da62b7: add r10, r15
    r10 = t78;

    // 0x180da62ba: add r10, r9
    r10 = v19808;

    // 0x180da62c7: sub r11, r10
    r11 = t79;

    // 0x180da62d4: imul r11, rax
    r11 = v19826;

    // 0x180da62fe: mov r15, rdx
    r15 = v19742;

    // 0x180da6301: mov rbx, rdx
    rbx = v19742;

    // 0x180da6304: xor rbx, rdi
    rbx = v19888;

    // 0x180da630b: mov rcx, rbx
    rcx = v19901;

    // 0x180da6312: mov r14, rbx
    r14 = v19901;

    // 0x180da6343: mov rbx, r15
    rbx = v19890;

    // 0x180da6346: xor rbx, rdi
    rbx = v19964;

    // 0x180da634d: mov rcx, rbx
    rcx = v19975;

    // 0x180da6354: mov r14, rbx
    r14 = v19975;

    // 0x180da6391: xor r15, rax
    r15 = v20064;

    // 0x180da6398: mov rcx, r15
    rcx = v20073;

    // 0x180da639f: mov rax, r15
    rax = v20073;

    // 0x180da63b3: mov rdi, rsi
    rdi = v19539;

    // 0x180da63b6: mov r12, rsi
    r12 = v19539;

    // 0x180da63b9: xor r12, r14
    r12 = v20102;

    // 0x180da63c0: mov rcx, r12
    rcx = v20115;

    // 0x180da63c7: mov rsi, r12
    rsi = v20115;

    // 0x180da63db: xor rdi, r13
    rdi = v20144;

    // 0x180da63e2: mov rcx, rdi
    rcx = v20153;

    // 0x180da63e9: mov rdx, rdi
    rdx = v20153;

    // 0x180da6419: sub rax, qword ptr [rbp - 0x10]
    rax = t80;

    // 0x180da641d: sub rax, r9
    rax = v20231;

    // 0x180da6420: sub rax, r11
    rax = t81;

    // 0x180da642d: add rcx, rax
    rcx = t82;

    // 0x180da6430: add r10, qword ptr [rbp - 0x308]
    r10 = t83;

    // 0x180da6437: add r10, r11
    r10 = t84;

    // 0x180da6444: add rax, r10
    rax = t85;

    // 0x180da6458: add rax, rcx
    rax = v20283;

    // 0x180da647e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3163;

    // 0x180da64cb: mov r8, rdx
    r8 = v20472;

    // 0x180da64d9: mov rdi, rax
    rdi = v20494;

    // 0x180da6502: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4307;

    // 0x180da650e: mov rdi, rdx
    rdi = v20573;

    // 0x180da6564: mov rsi, r8
    rsi = v20699;

    // 0x180da656e: mov rcx, rsi
    rcx = v20717;

    // 0x180da6575: mov rdx, rsi
    rdx = v20717;

    // 0x180da6589: mov r10, r8
    r10 = v20699;

    // 0x180da6593: mov rcx, r10
    rcx = v20757;

    // 0x180da659a: mov r11, r10
    r11 = v20757;

    // 0x180da65ae: mov r15, r8
    r15 = v20699;

    // 0x180da65b8: mov rcx, r15
    rcx = v20797;

    // 0x180da65bf: mov r12, r15
    r12 = v20797;

    // 0x180da6608: mov rcx, r8
    rcx = v20914;

    // 0x180da660f: mov rax, r8
    rax = v20914;

    // 0x180da66a5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3909;

    // 0x180da66b4: mov rax, qword ptr [rbp - 0x38]
    rax = v20400;

    // 0x180da66f5: mov rax, qword ptr [rbp - 0x128]
    rax = v5495;

    // 0x180da66fc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20442;

    // 0x180da670d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20494;

    // 0x180da676d: mov rdi, rsi
    rdi = v21419;

    // 0x180da6777: mov rcx, rdi
    rcx = v21437;

    // 0x180da677e: mov r15, rdi
    r15 = v21437;

    // 0x180da6792: mov r13, rsi
    r13 = v21419;

    // 0x180da679c: mov rcx, r13
    rcx = v21477;

    // 0x180da67a3: mov r12, r13
    r12 = v21477;

    // 0x180da67b7: mov r11, rsi
    r11 = v21419;

    // 0x180da67c1: mov rcx, r11
    rcx = v21517;

    // 0x180da67c8: mov r10, r11
    r10 = v21517;

    // 0x180da67e3: mov rcx, rsi
    rcx = v21555;

    // 0x180da67ea: mov r14, rsi
    r14 = v21555;

    // 0x180da67fb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5863;

    // 0x180da6899: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21137;

    // 0x180da68ad: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6334;

    // 0x180da68b6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20472;

    // 0x180da68d8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6401;

    // 0x180da690e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5495;

    // 0x180da6949: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3909;

    // 0x180da6953: mov rdx, qword ptr [rbp - 0x328]
    rdx = v21133;

    // 0x180da6973: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20442;

    // 0x180da6988: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20494;

    // 0x180da6a14: mov r10, r13
    r10 = v22320;

    // 0x180da6a1a: imul r10, rax
    r10 = 0xda2539a5cd861b75;

    // 0x180da6a1e: mov rcx, r10
    rcx = v22338;

    // 0x180da6a25: mov r14, r10
    r14 = v22338;

    // 0x180da6a39: mov r9, r13
    r9 = v22320;

    // 0x180da6a3f: imul r9, rax
    r9 = 0xb44c169ad919ce75;

    // 0x180da6a43: mov rcx, r9
    rcx = v22378;

    // 0x180da6a4a: mov rdx, r9
    rdx = v22378;

    // 0x180da6a54: movabs r12, 0x5b6c75d28b8d35b9
    r12 = 0x5b6c75d28b8d35b9;

    // 0x180da6a5e: mov rdi, r13
    rdi = v22320;

    // 0x180da6a68: mov rcx, rdi
    rcx = v22418;

    // 0x180da6a6f: mov rsi, rdi
    rsi = v22418;

    // 0x180da6a88: xor r15b, bl
    r15 = 0x0;

    // 0x180da6a94: movabs r11, 0x977638b4a48b52b5
    r11 = 0x977638b4a48b52b5;

    // 0x180da6aa1: imul r13, r11
    r13 = 0xf665b15ec7600465;

    // 0x180da6aa5: mov rcx, r13
    rcx = v22506;

    // 0x180da6aac: mov r8, r13
    r8 = v22506;

    // 0x180da6ac3: imul r14, rcx
    r14 = 0xf9afb56b885d792c;

    // 0x180da6b09: xor r8, r14
    r8 = 0xb576dc1aab66462a;

    // 0x180da6b32: mov rdx, qword ptr [rbp - 0x338]
    rdx = v20339;

    // 0x180da6b3b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v20361;

    // 0x180da6b78: mov rsi, qword ptr [rbp - 0x330]
    rsi = v21194;

    // 0x180da6b7f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v22054;

    // 0x180da6b90: sub bl, al
    rbx = 0xbd;

    // 0x180da6ba7: add sil, byte ptr [rbp - 0x28]
    rsi = 0x44;

    // 0x180da6bb5: seta cl
    rcx = 0x1f100000;

    // 0x180da6bb8: mov rdx, qword ptr [rbp - 0x378]
    rdx = v7340;

    // 0x180da6bc1: mov rax, qword ptr [rbp - 0x40]
    rax = v20494;

    // 0x180da6bc5: add eax, edx
    rax = 0x383bb69;

    // 0x180da6bc7: mov rdi, rdx
    rdi = v22872;

    // 0x180da6bcc: and dl, 0x3f
    rdx = 0x383bb29;

    // 0x1803eca52: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803eca57;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee7f = t93;
    *(uint8_t*)0x7fff001fee7e = t94;
    *(uint8_t*)0x7fff001fee7d = t95;
    *(uint8_t*)0x7fff001fee7c = t96;
    *(uint8_t*)0x7fff001fee7b = t97;
    *(uint8_t*)0x7fff001fee7a = t98;
    *(uint8_t*)0x7fff001fee79 = t99;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t100;
    *(uint8_t*)0x7fff001fee26 = t101;
    *(uint8_t*)0x7fff001fee25 = t102;
    *(uint8_t*)0x7fff001fee24 = t103;
    *(uint8_t*)0x7fff001fee23 = t104;
    *(uint8_t*)0x7fff001fee22 = t105;
    *(uint8_t*)0x7fff001fee21 = t106;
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
    *(uint8_t*)0x7fff001feebf = t107;
    *(uint8_t*)0x7fff001feebe = t108;
    *(uint8_t*)0x7fff001feebd = t109;
    *(uint8_t*)0x7fff001feebc = t110;
    *(uint8_t*)0x7fff001feebb = t111;
    *(uint8_t*)0x7fff001feeba = t112;
    *(uint8_t*)0x7fff001feeb9 = t113;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t114;
    *(uint8_t*)0x7fff001feec6 = t115;
    *(uint8_t*)0x7fff001feec5 = t116;
    *(uint8_t*)0x7fff001feec4 = t117;
    *(uint8_t*)0x7fff001feec3 = t118;
    *(uint8_t*)0x7fff001feec2 = t119;
    *(uint8_t*)0x7fff001feec1 = t120;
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
    *(uint8_t*)0x7fff001feee7 = t121;
    *(uint8_t*)0x7fff001feee6 = t122;
    *(uint8_t*)0x7fff001feee5 = t123;
    *(uint8_t*)0x7fff001feee4 = t124;
    *(uint8_t*)0x7fff001feee3 = t125;
    *(uint8_t*)0x7fff001feee2 = t126;
    *(uint8_t*)0x7fff001feee1 = t127;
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
    *(uint8_t*)0x7fff001feeff = t128;
    *(uint8_t*)0x7fff001feefe = t129;
    *(uint8_t*)0x7fff001feefd = t130;
    *(uint8_t*)0x7fff001feefc = t131;
    *(uint8_t*)0x7fff001feefb = t132;
    *(uint8_t*)0x7fff001feefa = t133;
    *(uint8_t*)0x7fff001feef9 = t134;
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
    *(uint8_t*)0x7fff001fef0f = t135;
    *(uint8_t*)0x7fff001fef0e = t136;
    *(uint8_t*)0x7fff001fef0d = t137;
    *(uint8_t*)0x7fff001fef0c = t138;
    *(uint8_t*)0x7fff001fef0b = t139;
    *(uint8_t*)0x7fff001fef0a = t140;
    *(uint8_t*)0x7fff001fef09 = t141;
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
    *(uint8_t*)0x7fff001fef37 = t142;
    *(uint8_t*)0x7fff001fef36 = t143;
    *(uint8_t*)0x7fff001fef35 = t144;
    *(uint8_t*)0x7fff001fef34 = t145;
    *(uint8_t*)0x7fff001fef33 = t146;
    *(uint8_t*)0x7fff001fef32 = t147;
    *(uint8_t*)0x7fff001fef31 = t148;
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
    *(uint8_t*)0x7fff001fef67 = t149;
    *(uint8_t*)0x7fff001fef66 = t150;
    *(uint8_t*)0x7fff001fef65 = t151;
    *(uint8_t*)0x7fff001fef64 = t152;
    *(uint8_t*)0x7fff001fef63 = t153;
    *(uint8_t*)0x7fff001fef62 = t154;
    *(uint8_t*)0x7fff001fef61 = t155;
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
    *(uint8_t*)0x7fff001fef7f = t156;
    *(uint8_t*)0x7fff001fef7e = t157;
    *(uint8_t*)0x7fff001fef7d = t158;
    *(uint8_t*)0x7fff001fef7c = t159;
    *(uint8_t*)0x7fff001fef7b = t160;
    *(uint8_t*)0x7fff001fef7a = t161;
    *(uint8_t*)0x7fff001fef79 = t162;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t163;
    *(uint8_t*)0x7fff001fefbe = t164;
    *(uint8_t*)0x7fff001fefbd = t165;
    *(uint8_t*)0x7fff001fefbc = t166;
    *(uint8_t*)0x7fff001fefbb = t167;
    *(uint8_t*)0x7fff001fefba = t168;
    *(uint8_t*)0x7fff001fefb9 = t169;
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

    // 0x1803eca61: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eff02f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe0;
    *(uint8_t*)0x7fff001fee46 = 0x54;
    *(uint8_t*)0x7fff001fee45 = 0x19;
    *(uint8_t*)0x7fff001fee44 = 0x52;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0x71;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eff040: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xed;
    *(uint8_t*)0x7fff001fefde = 0x4c;
    *(uint8_t*)0x7fff001fefdd = 0x4f;
    *(uint8_t*)0x7fff001fefdc = 0x57;
    *(uint8_t*)0x7fff001fefdb = 0x41;
    *(uint8_t*)0x7fff001fefda = 0x30;
    *(uint8_t*)0x7fff001fefd9 = 0x7b;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180da31d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180da31e0: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0xe0;
    *(uint8_t*)0x7fff001feb2e = 0x54;
    *(uint8_t*)0x7fff001feb2d = 0x19;
    *(uint8_t*)0x7fff001feb2c = 0x52;
    *(uint8_t*)0x7fff001feb2b = 0xaa;
    *(uint8_t*)0x7fff001feb2a = 0xe7;
    *(uint8_t*)0x7fff001feb29 = 0x71;
    *(uint64_t*)0x7fff001feb28 = v2792;

    // 0x180da31ec: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = t170;
    *(uint8_t*)0x7fff001feb46 = t171;
    *(uint8_t*)0x7fff001feb45 = t172;
    *(uint8_t*)0x7fff001feb44 = t173;
    *(uint8_t*)0x7fff001feb43 = t174;
    *(uint8_t*)0x7fff001feb42 = t175;
    *(uint8_t*)0x7fff001feb41 = t176;
    *(uint64_t*)0x7fff001feb40 = v2805;

    // 0x180da31fb: mov qword ptr [rbp - 0x3d8], rdx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v2818;

    // 0x180da320a: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = t177;
    *(uint8_t*)0x7fff001feb3e = t178;
    *(uint8_t*)0x7fff001feb3d = t179;
    *(uint8_t*)0x7fff001feb3c = t180;
    *(uint8_t*)0x7fff001feb3b = t181;
    *(uint8_t*)0x7fff001feb3a = t182;
    *(uint8_t*)0x7fff001feb39 = t183;
    *(uint64_t*)0x7fff001feb38 = v2831;

    // 0x180da322d: mov qword ptr [rbp - 0x3e0], rsi
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v2852;

    // 0x180da3253: cmp rdx, rcx
    *(bytes<0>*)<sym> = v2880;

    // 0x180da3256: adc eax, esi
    *(bytes<0>*)<sym> = t184;

    // 0x180da3273: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7446e31464218187;

    // 0x180da327d: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v2951;

    // 0x180da3290: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7446e31464218188;

    // 0x180da32ae: mov qword ptr [rbp - 0x228], rsi
    *(uint64_t*)0x7fff001fec08 = v2983;

    // 0x180da32ba: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3016;

    // 0x180da32c6: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3029;

    // 0x180da32d2: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = t185;
    *(uint8_t*)0x7fff001fea86 = t186;
    *(uint8_t*)0x7fff001fea85 = t187;
    *(uint8_t*)0x7fff001fea84 = t188;
    *(uint8_t*)0x7fff001fea83 = t189;
    *(uint8_t*)0x7fff001fea82 = t190;
    *(uint8_t*)0x7fff001fea81 = t191;
    *(uint64_t*)0x7fff001fea80 = v3042;

    // 0x180da32de: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint8_t*)0x7fff001feb33 = 0x7f;
    *(uint8_t*)0x7fff001feb32 = 0xff;
    *(uint8_t*)0x7fff001feb31 = 0xb6;
    *(uint64_t*)0x7fff001feb30 = v3055;

    // 0x180da32ea: mov qword ptr [rbp - 0x3c0], r10
    *(uint8_t*)0x7fff001fea77 = t192;
    *(uint8_t*)0x7fff001fea76 = t193;
    *(uint8_t*)0x7fff001fea75 = t194;
    *(uint8_t*)0x7fff001fea74 = t195;
    *(uint8_t*)0x7fff001fea73 = t196;
    *(uint8_t*)0x7fff001fea72 = t197;
    *(uint8_t*)0x7fff001fea71 = t198;
    *(uint64_t*)0x7fff001fea70 = v3068;

    // 0x180da32f9: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = t199;
    *(uint8_t*)0x7fff001fea6e = t200;
    *(uint8_t*)0x7fff001fea6d = t201;
    *(uint8_t*)0x7fff001fea6c = t202;
    *(uint8_t*)0x7fff001fea6b = t203;
    *(uint8_t*)0x7fff001fea6a = t204;
    *(uint8_t*)0x7fff001fea69 = t205;
    *(uint64_t*)0x7fff001fea68 = v3081;

    // 0x180da3310: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = t206;
    *(uint8_t*)0x7fff001feb5e = t207;
    *(uint8_t*)0x7fff001feb5d = t208;
    *(uint8_t*)0x7fff001feb5c = t209;
    *(uint8_t*)0x7fff001feb5b = t210;
    *(uint8_t*)0x7fff001feb5a = t211;
    *(uint8_t*)0x7fff001feb59 = t212;
    *(uint64_t*)0x7fff001feb58 = v3096;

    // 0x180da3327: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001fea4f = t213;
    *(uint8_t*)0x7fff001fea4e = t214;
    *(uint8_t*)0x7fff001fea4d = t215;
    *(uint8_t*)0x7fff001fea4c = t216;
    *(uint8_t*)0x7fff001fea4b = t217;
    *(uint8_t*)0x7fff001fea4a = t218;
    *(uint8_t*)0x7fff001fea49 = t219;
    *(uint64_t*)0x7fff001fea48 = v3111;

    // 0x180da3336: mov qword ptr [rbp - 0x3f0], rdx
    *(uint8_t*)0x7fff001fea47 = t220;
    *(uint8_t*)0x7fff001fea46 = t221;
    *(uint8_t*)0x7fff001fea45 = t222;
    *(uint8_t*)0x7fff001fea44 = t223;
    *(uint8_t*)0x7fff001fea43 = t224;
    *(uint8_t*)0x7fff001fea42 = t225;
    *(uint8_t*)0x7fff001fea41 = t226;
    *(uint64_t*)0x7fff001fea40 = v3124;

    // 0x180da3345: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t227;
    *(uint8_t*)0x7fff001fed86 = t228;
    *(uint8_t*)0x7fff001fed85 = t229;
    *(uint8_t*)0x7fff001fed84 = t230;
    *(uint8_t*)0x7fff001fed83 = t231;
    *(uint8_t*)0x7fff001fed82 = t232;
    *(uint8_t*)0x7fff001fed81 = t233;
    *(uint64_t*)0x7fff001fed80 = v3137;

    // 0x180da3354: mov qword ptr [rbp - 0x2c8], rdx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3150;

    // 0x180da3363: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3163;

    // 0x180da337a: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3178;

    // 0x180da3389: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3191;

    // 0x180da3395: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v3204;

    // 0x180da339f: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v3217;

    // 0x180da33a6: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = t234;
    *(uint8_t*)0x7fff001feaa6 = t235;
    *(uint8_t*)0x7fff001feaa5 = t236;
    *(uint8_t*)0x7fff001feaa4 = t237;
    *(uint8_t*)0x7fff001feaa3 = t238;
    *(uint8_t*)0x7fff001feaa2 = t239;
    *(uint8_t*)0x7fff001feaa1 = t240;
    *(uint64_t*)0x7fff001feaa0 = v3094;

    // 0x180da33bd: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = t241;
    *(uint8_t*)0x7fff001feaae = t242;
    *(uint8_t*)0x7fff001feaad = t243;
    *(uint8_t*)0x7fff001feaac = t244;
    *(uint8_t*)0x7fff001feaab = t245;
    *(uint8_t*)0x7fff001feaaa = t246;
    *(uint8_t*)0x7fff001feaa9 = t247;
    *(uint64_t*)0x7fff001feaa8 = v3265;

    // 0x180da33c4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da33cf: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3293;

    // 0x180da33d6: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t248;

    // 0x180da33e9: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = t249;
    *(uint8_t*)0x7fff001fea8e = t250;
    *(uint8_t*)0x7fff001fea8d = t251;
    *(uint8_t*)0x7fff001fea8c = t252;
    *(uint8_t*)0x7fff001fea8b = t253;
    *(uint8_t*)0x7fff001fea8a = t254;
    *(uint8_t*)0x7fff001fea89 = t255;
    *(uint64_t*)0x7fff001fea88 = v3316;

    // 0x180da3412: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = t256;
    *(uint8_t*)0x7fff001fea7e = t257;
    *(uint8_t*)0x7fff001fea7d = t258;
    *(uint8_t*)0x7fff001fea7c = t259;
    *(uint8_t*)0x7fff001fea7b = t260;
    *(uint8_t*)0x7fff001fea7a = t261;
    *(uint8_t*)0x7fff001fea79 = t262;
    *(uint64_t*)0x7fff001fea78 = v3361;

    // 0x180da3433: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x5b74ac12f7dbd20a;

    // 0x180da343d: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3401;

    // 0x180da3493: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3495;

    // 0x180da34a1: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3522;

    // 0x180da34c1: mov qword ptr [rbp - 0x3d0], r9
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x7f;
    *(uint8_t*)0x7fff001fea64 = 0xff;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x1f;
    *(uint8_t*)0x7fff001fea61 = 0xf0;
    *(uint64_t*)0x7fff001fea60 = v3109;

    // 0x180da34d9: mov qword ptr [rbp - 0x290], r14
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3176;

    // 0x180da3503: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3601;

    // 0x180da3546: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3672;

    // 0x180da355b: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0xc0;
    *(uint8_t*)0x7fff001feb66 = 0xfe;
    *(uint8_t*)0x7fff001feb65 = 0x56;
    *(uint8_t*)0x7fff001feb64 = 0x40;
    *(uint8_t*)0x7fff001feb63 = 0x8c;
    *(uint8_t*)0x7fff001feb62 = 0x62;
    *(uint8_t*)0x7fff001feb61 = 0xf0;
    *(uint64_t*)0x7fff001feb60 = v3689;

    // 0x180da3566: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v3704;

    // 0x180da357a: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3721;

    // 0x180da3588: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3742;

    // 0x180da35bb: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da35c5: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da35eb: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3909;

    // 0x180da35f6: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3927;

    // 0x180da3600: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0xed;
    *(uint8_t*)0x7fff001fed2e = 0x4c;
    *(uint8_t*)0x7fff001fed2d = 0x4f;
    *(uint8_t*)0x7fff001fed2c = 0x57;
    *(uint8_t*)0x7fff001fed2b = 0x41;
    *(uint8_t*)0x7fff001fed2a = 0x30;
    *(uint8_t*)0x7fff001fed29 = 0x7b;
    *(uint64_t*)0x7fff001fed28 = v2932;

    // 0x180da3616: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3788;

    // 0x180da3620: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4002;

    // 0x180da363a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4040;

    // 0x180da3653: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3667: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3672: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3695: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da36a4: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180da36b1: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da36be: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da36cf: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180da36d5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4307;

    // 0x180da36df: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180da382d: mov qword ptr [rbp - 0x298], r12
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x7f;
    *(uint8_t*)0x7fff001feb9c = 0xff;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x1f;
    *(uint8_t*)0x7fff001feb99 = 0xee;
    *(uint64_t*)0x7fff001feb98 = v2673;

    // 0x180da3854: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180da385b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4850;

    // 0x180da3884: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180da3895: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v4957;

    // 0x180da38b5: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5006;

    // 0x180da38d1: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da38d7: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3910: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5152;

    // 0x180da3924: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v5188;

    // 0x180da392e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4738;

    // 0x180da393e: cmp r14b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3952: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da395c: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3972: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3992: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180da399d: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da39b1: test r13b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da39c2: cmp bl, r14b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180da39c8: mov dword ptr [rbp - 0x2bc], esi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x180da39d6: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5495;

    // 0x180da39e8: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x180da3aed: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5843;

    // 0x180da3b1a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5863;

    // 0x180da3c5e: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6334;

    // 0x180da3c7a: mov byte ptr [rbp - 0x5d], r15b
    *(uint8_t*)0x7fff001fedd3 = 0x0;

    // 0x180da3c91: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6401;

    // 0x180da3d0f: cmp bl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180da3d20: cmp r9b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3d27: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180da3d3c: mov dword ptr [rbp - 0xf0], esi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180da3df6: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v6987;

    // 0x180da3e1b: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7041;

    // 0x180da3e29: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7061;

    // 0x180da3e46: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3e5a: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3e65: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3e8b: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3e9a: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180da3ea8: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3eb5: test r10b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da3ec6: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180da3ecc: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v7340;

    // 0x180da3eed: mov dword ptr [rbp - 0x2b8], ecx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x180da4014: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7704;

    // 0x180da402c: mov dword ptr [rbp - 0x210], r12d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x180da4038: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v7814;

    // 0x180da4050: mov byte ptr [rbp - 0xe0], cl
    *(uint8_t*)0x7fff001fed50 = 0x0;

    // 0x180da4063: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7884;

    // 0x180da4080: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v7918;

    // 0x180da4096: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da409f: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da40a6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7984;

    // 0x180da40de: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8031;

    // 0x180da40fb: mov qword ptr [rbp - 0x288], rdx
    *(uint64_t*)0x7fff001feba8 = v8131;

    // 0x180da410e: mov qword ptr [rbp - 0x240], rcx
    *(uint64_t*)0x7fff001febf0 = v8160;

    // 0x180da4131: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8209;

    // 0x180da4145: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da414a: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da415a: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v8275;

    // 0x180da41a6: mov qword ptr [rbp - 0x220], rax
    *(uint64_t*)0x7fff001fec10 = v8393;

    // 0x180da41c0: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v8431;

    // 0x180da41d6: cmp r13b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da41e9: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da41f3: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4214: cmp dl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4222: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180da422d: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da423a: test r15b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da424b: cmp dl, dil
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180da4251: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v8694;

    // 0x180da4260: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8717;

    // 0x180da427d: mov dword ptr [rbp - 0x2b4], ecx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x180da43ab: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8850;

    // 0x180da44eb: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9533;

    // 0x180da4503: mov byte ptr [rbp - 0x5b], r13b
    *(uint8_t*)0x7fff001fedd5 = 0x0;

    // 0x180da4544: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v9653;

    // 0x180da459c: cmp al, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180da45a5: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180da45b4: cmp r11b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da45cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9883;

    // 0x180da46b9: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10242;

    // 0x180da4727: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v10411;

    // 0x180da4735: mov dword ptr [rbp - 0x230], edi
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x180da473e: mov dword ptr [rbp - 0x218], r11d
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180da4748: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180da4752: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180da4772: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v10517;

    // 0x180da477e: mov dword ptr [rbp - 0x198], esi
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x180da479d: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da479f: mov byte ptr [rbp - 0x5e], bl
    *(uint8_t*)0x7fff001fedd2 = 0x0;

    // 0x180da47a6: mov qword ptr [rbp - 0x208], r8
    *(uint64_t*)0x7fff001fec28 = v10597;

    // 0x180da47ad: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da47b2: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180da47d0: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10669;

    // 0x180da47dd: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v10690;

    // 0x180da47e9: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v10715;

    // 0x180da4815: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4828: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4833: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4849: mov byte ptr [rbp - 0x5c], dl
    *(uint8_t*)0x7fff001fedd4 = 0x0;

    // 0x180da484c: cmp dl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180da4856: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4867: mov byte ptr [rbp - 0x5a], sil
    *(uint8_t*)0x7fff001fedd6 = 0x0;

    // 0x180da486f: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4882: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da488d: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4897: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10981;

    // 0x180da48a5: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da48b4: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x180da48c8: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x180da4a10: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180da4a58: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v11570;

    // 0x180da4acf: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4ad5: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4ae5: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v11764;

    // 0x180da4b2e: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4b48: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4b53: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4b77: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4b86: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180da4b93: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4ba3: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4bb4: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180da4bba: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v12101;

    // 0x180da4bc5: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12114;

    // 0x180da4bd0: mov dword ptr [rbp - 0x2a8], ecx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x180da4c9e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12375;

    // 0x180da4d35: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v12395;

    // 0x180da4d57: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180da4e8b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12964;

    // 0x180da4ebd: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13029;

    // 0x180da4f2a: cmp sil, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180da4f33: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180da4f3e: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da4f55: mov dword ptr [rbp - 0x1e0], edx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180da50aa: mov dword ptr [rbp - 0x1b0], edx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x180da50ba: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180da50c9: cmp word ptr [rbp - 0x230], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da50d6: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180da50e1: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da50ea: mov dword ptr [rbp - 0x1a8], eax
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x180da511c: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x180da512b: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180da5138: mov dword ptr [rbp - 0x1b8], r9d
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x180da5167: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v14030;

    // 0x180da5197: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da519d: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da51a0: mov byte ptr [rbp - 0x7c], r10b
    *(uint8_t*)0x7fff001fedb4 = 0x0;

    // 0x180da51bf: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14125;

    // 0x180da51cd: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v14174;

    // 0x180da51db: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14199;

    // 0x180da51fb: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5212: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da521d: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5235: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da524f: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180da525c: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da526c: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da527d: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x180da5283: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v14489;

    // 0x180da528d: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v14502;

    // 0x180da5297: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x180da53ea: mov qword ptr [rbp - 0x218], r9
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v14765;

    // 0x180da541a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15002;

    // 0x180da5450: mov dword ptr [rbp - 0x250], ecx
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180da5480: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5485: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5495: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v15183;

    // 0x180da54d8: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da54ed: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da54f7: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da550c: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v15369;

    // 0x180da551a: mov byte ptr [rbp - 0x59], r14b
    *(uint8_t*)0x7fff001fedd7 = 0x0;

    // 0x180da551e: cmp r14b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x180da5525: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5537: mov byte ptr [rbp - 0x58], dl
    *(uint8_t*)0x7fff001fedd8 = 0x0;

    // 0x180da5544: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da554c: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5557: cmp r8b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5566: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da557a: mov dword ptr [rbp - 0x29c], eax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x180da5590: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x180da56cc: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15809;

    // 0x180da56f4: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180da5805: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16361;

    // 0x180da5867: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16491;

    // 0x180da58c0: cmp al, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x180da58c9: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x180da58d8: cmp r12b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da58f9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16732;

    // 0x180da5a24: cmp word ptr [rbp - 0x78], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5a3a: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5a49: cmp word ptr [rbp - 0x1a0], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5a6b: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5b2c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v17507;

    // 0x180da5b65: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17480;

    // 0x180da5b7c: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v17607;

    // 0x180da5bbf: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x180da5bd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1a98d979fd61ce7;

    // 0x180da5bdf: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17722;

    // 0x180da5c3c: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x20;

    // 0x180da5c51: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5c73: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v17752;

    // 0x180da5d11: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v18089;

    // 0x180da5dc9: mov qword ptr [rbp - 0x358], rbx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xea;
    *(uint64_t*)0x7fff001fead8 = v18294;

    // 0x180da5dd4: mov qword ptr [rbp - 0x350], r11
    *(uint8_t*)0x7fff001feae7 = 0xff;
    *(uint8_t*)0x7fff001feae6 = 0xff;
    *(uint8_t*)0x7fff001feae5 = 0x80;
    *(uint8_t*)0x7fff001feae4 = 0x2;
    *(uint8_t*)0x7fff001feae3 = 0x80;
    *(uint8_t*)0x7fff001feae2 = 0x12;
    *(uint8_t*)0x7fff001feae1 = 0x1e;
    *(uint64_t*)0x7fff001feae0 = v18313;

    // 0x180da5ddf: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0xff;
    *(uint8_t*)0x7fff001febde = 0xff;
    *(uint8_t*)0x7fff001febdd = 0x80;
    *(uint8_t*)0x7fff001febdc = 0x2;
    *(uint8_t*)0x7fff001febdb = 0x80;
    *(uint8_t*)0x7fff001febda = 0x12;
    *(uint8_t*)0x7fff001febd9 = 0x1e;
    *(uint64_t*)0x7fff001febd8 = v18328;

    // 0x180da5de9: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0xb9;
    *(uint8_t*)0x7fff001fec7e = 0xa7;
    *(uint8_t*)0x7fff001fec7d = 0xfc;
    *(uint8_t*)0x7fff001fec7c = 0x5e;
    *(uint8_t*)0x7fff001fec7b = 0x7c;
    *(uint8_t*)0x7fff001fec7a = 0xac;
    *(uint8_t*)0x7fff001fec79 = 0xf4;
    *(uint64_t*)0x7fff001fec78 = v18343;

    // 0x180da5e12: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18394;

    // 0x180da5e5e: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v18483;

    // 0x180da5ea9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da5eaf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v18587;

    // 0x180da5ec3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18604;

    // 0x180da5f99: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v18634;

    // 0x180da5fcc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3b16ba45e29dc849;

    // 0x180da5fdc: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18920;

    // 0x180da601f: mov qword ptr [rbp - 0x1b0], r15
    *(uint8_t*)0x7fff001fec87 = 0x70;
    *(uint8_t*)0x7fff001fec86 = 0xbc;
    *(uint8_t*)0x7fff001fec85 = 0x3f;
    *(uint8_t*)0x7fff001fec84 = 0x3a;
    *(uint8_t*)0x7fff001fec83 = 0xc2;
    *(uint8_t*)0x7fff001fec82 = 0xe4;
    *(uint8_t*)0x7fff001fec81 = 0x98;
    *(uint64_t*)0x7fff001fec80 = v19000;

    // 0x180da60a2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t263;
    *(uint8_t*)0x7fff001fecbe = t264;
    *(uint8_t*)0x7fff001fecbd = t265;
    *(uint8_t*)0x7fff001fecbc = t266;
    *(uint8_t*)0x7fff001fecbb = t267;
    *(uint8_t*)0x7fff001fecba = t268;
    *(uint8_t*)0x7fff001fecb9 = t269;
    *(uint64_t*)0x7fff001fecb8 = v19152;

    // 0x180da60e5: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t270;
    *(uint8_t*)0x7fff001febce = t271;
    *(uint8_t*)0x7fff001febcd = t272;
    *(uint8_t*)0x7fff001febcc = t273;
    *(uint8_t*)0x7fff001febcb = t274;
    *(uint8_t*)0x7fff001febca = t275;
    *(uint8_t*)0x7fff001febc9 = t276;
    *(uint64_t*)0x7fff001febc8 = v19232;

    // 0x180da60f9: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19254;

    // 0x180da615f: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t277;
    *(uint8_t*)0x7fff001febd6 = t278;
    *(uint8_t*)0x7fff001febd5 = t279;
    *(uint8_t*)0x7fff001febd4 = t280;
    *(uint8_t*)0x7fff001febd3 = t281;
    *(uint8_t*)0x7fff001febd2 = t282;
    *(uint8_t*)0x7fff001febd1 = t283;
    *(uint64_t*)0x7fff001febd0 = v19373;

    // 0x180da6191: movzx ecx, bl
    *(bytes<0>*)<sym> = t284;
    *(bytes<0>*)<sym> = t285;

    // 0x180da6194: and r10d, ecx
    *(bytes<0>*)<sym> = t286;

    // 0x180da6197: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t287;
    *(uint8_t*)0x7fff001fece6 = t288;
    *(uint8_t*)0x7fff001fece5 = t289;
    *(uint8_t*)0x7fff001fece4 = t290;
    *(uint8_t*)0x7fff001fece3 = t291;
    *(uint8_t*)0x7fff001fece2 = t292;
    *(uint8_t*)0x7fff001fece1 = t293;
    *(uint64_t*)0x7fff001fece0 = v19440;

    // 0x180da61a8: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t294;
    *(uint8_t*)0x7fff001fec9e = t295;
    *(uint8_t*)0x7fff001fec9d = t296;
    *(uint8_t*)0x7fff001fec9c = t297;
    *(uint8_t*)0x7fff001fec9b = t298;
    *(uint8_t*)0x7fff001fec9a = t299;
    *(uint8_t*)0x7fff001fec99 = t300;
    *(uint64_t*)0x7fff001fec98 = v19469;

    // 0x180da61cf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19519;

    // 0x180da620a: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xa4;
    *(uint8_t*)0x7fff001fec96 = 0xd7;
    *(uint8_t*)0x7fff001fec95 = 0xf0;
    *(uint8_t*)0x7fff001fec94 = 0xd0;
    *(uint8_t*)0x7fff001fec93 = 0x2f;
    *(uint8_t*)0x7fff001fec92 = 0xe8;
    *(uint8_t*)0x7fff001fec91 = 0x93;
    *(uint64_t*)0x7fff001fec90 = v19590;

    // 0x180da621b: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v19031;

    // 0x180da6225: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x23;
    *(uint8_t*)0x7fff001fee1e = 0xb4;
    *(uint8_t*)0x7fff001fee1d = 0x92;
    *(uint8_t*)0x7fff001fee1c = 0x84;
    *(uint64_t*)0x7fff001fee18 = v19497;

    // 0x180da622f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v19608;

    // 0x180da62cd: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v19834;

    // 0x180da62e7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf1b52e3c736a0c9e;

    // 0x180da62ed: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v19875;

    // 0x180da6330: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6c481d1ae80b41a0;

    // 0x180da6336: mov byte ptr [rbp - 0x57], dl
    *(uint8_t*)0x7fff001fedd9 = 0x0;

    // 0x180da637b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd61983b259128431;

    // 0x180da6381: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180da640a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x29;
    *(uint8_t*)0x7fff001fecb6 = 0x57;
    *(uint8_t*)0x7fff001fecb5 = 0x48;
    *(uint8_t*)0x7fff001fecb4 = 0xf4;
    *(uint8_t*)0x7fff001fecb3 = 0x6c;
    *(uint8_t*)0x7fff001fecb2 = 0x37;
    *(uint8_t*)0x7fff001fecb1 = 0x79;
    *(uint64_t*)0x7fff001fecb0 = v20197;

    // 0x180da644d: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v20291;

    // 0x180da645b: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t308;
    *(uint8_t*)0x7fff001fec0e = t309;
    *(uint8_t*)0x7fff001fec0d = t310;
    *(uint8_t*)0x7fff001fec0c = t311;
    *(uint8_t*)0x7fff001fec0b = t312;
    *(uint8_t*)0x7fff001fec0a = t313;
    *(uint8_t*)0x7fff001fec09 = t314;
    *(uint64_t*)0x7fff001fec08 = v20313;

    // 0x180da6469: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0xdf;
    *(uint8_t*)0x7fff001feafe = 0xe7;
    *(uint8_t*)0x7fff001feafd = 0x5f;
    *(uint8_t*)0x7fff001feafc = 0x24;
    *(uint8_t*)0x7fff001feafb = 0x4d;
    *(uint8_t*)0x7fff001feafa = 0xb9;
    *(uint8_t*)0x7fff001feaf9 = 0x45;
    *(uint64_t*)0x7fff001feaf8 = v20339;

    // 0x180da6477: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v20361;

    // 0x180da6492: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v20380;

    // 0x180da649d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v20400;

    // 0x180da64bb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xe0;
    *(uint8_t*)0x7fff001fee0a = 0xee;
    *(uint8_t*)0x7fff001fee09 = 0xda;
    *(uint64_t*)0x7fff001fee08 = v20442;

    // 0x180da64ce: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20472;

    // 0x180da64dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x3;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0xbb;
    *(uint64_t*)0x7fff001fedf0 = v20494;

    // 0x180da64e5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x29;

    // 0x180da64fd: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da6516: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da651b: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da65df: mov dword ptr [rbp - 0x18], r14d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180da6695: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180da66ba: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x1f;
    *(uint8_t*)0x7fff001fedfa = 0x10;
    *(uint8_t*)0x7fff001fedf9 = 0xec;
    *(uint64_t*)0x7fff001fedf8 = v21137;

    // 0x180da66c0: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v21133;

    // 0x180da66cc: mov byte ptr [rbp - 0x56], al
    *(uint8_t*)0x7fff001fedda = 0xbd;

    // 0x180da66d2: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x1f;
    *(uint8_t*)0x7fff001feb02 = 0x10;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v21194;

    // 0x180da66de: mov byte ptr [rbp - 0x55], dl
    *(uint8_t*)0x7fff001feddb = 0x40;

    // 0x180da6707: cmp byte ptr [rbp - 4], cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x180da6721: cmp byte ptr [rbp - 3], bl
    *(bytes<0>*)<sym> = 0xd7;

    // 0x180da6727: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x29;

    // 0x180da688b: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180da68a8: mov byte ptr [rbp - 0x80], dl
    *(uint8_t*)0x7fff001fedb0 = 0xb;

    // 0x180da68d5: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180da6945: mov dword ptr [rbp - 0x44], r11d
    *(uint8_t*)0x7fff001fedef = 0x1f;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0xeb;
    *(uint8_t*)0x7fff001fedec = 0xbd;
    *(uint32_t*)0x7fff001fedec = 0x1f10ebbd;

    // 0x180da6961: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22054;

    // 0x180da6983: cmp al, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x180da6998: cmp bl, sil
    *(bytes<0>*)<sym> = 0xd7;

    // 0x180da69a2: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x29;

    // 0x180da69b6: mov byte ptr [rbp - 0x54], r10b
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x180da6b64: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xf9;
    *(uint8_t*)0x7fff001fedae = 0xfe;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0x17;
    *(uint8_t*)0x7fff001fedab = 0x52;
    *(uint8_t*)0x7fff001fedaa = 0xa9;
    *(uint8_t*)0x7fff001feda9 = 0xa9;
    *(uint64_t*)0x7fff001feda8 = v22737;

    // 0x180da6baf: cmp byte ptr [rbp - 0xb0], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180da6bcf: cmp byte ptr [rbp - 1], dl
    *(bytes<0>*)<sym> = 0x0;
```
