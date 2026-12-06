# Devirtualized pseudocode — chain driver_1403a352e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a352e` |
| seed | `0x8f6e0bc3b8b4c995` |
| insns_emulated | `10000` |
| expected_insns | `623` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b3d6333f40a71b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 593 |
| raw mem_writes | 19554 |
| stmts after lifting | 20147 |
| constant-only writes before fold | 19550 |
| constant-only writes after fold  | 19550 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 19041 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.18 |

## Final register state (meta.final_regs)

```
   rax = 0x8b3d6333f405e55
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xfffffffff
   rsp = 0x7fff001feff8
   rip = 0x8b3d6333f40a71d
```

## CSE common sub-expressions

```
    t1 = (0x18 + v2818)
    t2 = (v2818 >> 0x26)
    t3 = (v2833 & v2842)
    t4 = zext<?>(v2859)
    t5 = (v2860 << 0x26)
    t6 = (v2870 | v2844)
    t7 = (v2918 - v2877)
    t8 = (v2932 + v2055)
    t9 = (v3329 & v2842)
   t10 = (v3338 & v2842)
   t11 = (v3003 >> 0x26)
   t12 = zext<?>(v3368)
   t13 = (v3369 << 0x26)
   t14 = (v3377 | v3346)
   t15 = (v3411 - v3384)
   t16 = (v3427 + v3419)
   t17 = (v3439 + v2939)
   t18 = (v3512 - v3482)
   t19 = (v3514 - v3545)
   t20 = (v3552 + v3478)
   t21 = (v3560 & v3640)
   t22 = (v3587 & v3640)
   t23 = (v3441 >> 0x26)
   t24 = concat(0x0, (((~(v3743) & ~(v3747)) == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, (((~(v3815) & ~(v3819)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3825)
   t27 = zext<?>(v3867)
   t28 = zext<?>(v3870)
   t29 = zext<?>(v3879)
   t30 = zext<?>(v3888)
   t31 = zext<?>(v3904)
   t32 = zext<?>(v3913)
   t33 = zext<?>(v3938)
   t34 = zext<?>(v3957)
   t35 = zext<?>(v3966)
   t36 = (v3589 & v3975)
   t37 = zext<?>(v3992)
   t38 = zext<?>(v4001)
   t39 = zext<?>(v4010)
   t40 = zext<?>(v4018)
   t41 = zext<?>(v4027)
   t42 = zext<?>(v4030)
   t43 = (v4031 << 0x26)
   t44 = (v4039 | v3977)
   t45 = (v4507 ^ v4503)
   t46 = (v4509 * v4503)
   t47 = (v4520 >> 0x3c)
   t48 = (v4529 >> 0x20)
   t49 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t50 = (v4538 ^ v4516)
   t51 = (v4553 * v4503)
   t52 = (v4566 ^ v4564)
   t53 = (v4568 * v4564)
   t54 = (v4579 >> 0x3c)
   t55 = (v4588 >> 0x20)
   t56 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t57 = (v4597 ^ v4575)
   t58 = (v4604 * v4564)
   t59 = (v4611 ^ v4560)
   t60 = (v4622 + v4615)
   t61 = (v4634 ^ v4632)
   t62 = (v4636 * v4632)
   t63 = (v4647 >> 0x3c)
   t64 = (v4656 >> 0x20)
   t65 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
   t66 = (v4665 ^ v4643)
   t67 = (v4672 * v4632)
   t68 = (v4679 ^ v4560)
   t69 = (v4692 ^ v4690)
   t70 = (v4694 * v4690)
   t71 = (v4705 >> 0x3c)
   t72 = (v4714 >> 0x20)
   t73 = (v4716 >> (zext<64>(extract<7:0>(v4707)) & 0x3f))
   t74 = (v4730 ^ v4683)
   t75 = (v4723 ^ v4701)
   t76 = (v4739 * v4690)
   t77 = (v4746 ^ v4560)
   t78 = (v4757 ^ v4750)
   t79 = (v4766 - v4046)
   t80 = (v4787 + v4046)
   t81 = (v4759 | v4732)
   t82 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
   t83 = (v4505 ^ v4815)
   t84 = (v4817 * v4815)
   t85 = (v4828 >> 0x3c)
   t86 = (v4837 >> 0x20)
   t87 = (v4841 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t88 = (v4848 ^ v4839)
   t89 = (v4883 * v4815)
   t90 = (v4890 ^ v4560)
   t91 = concat(0x0, ((v4916 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4920)
   t93 = (v4921 * v4624)
   t94 = (v5128 - v4928)
   t95 = (v5130 + 0xd5e2a)
   t96 = (v4928 + v5318)
   t97 = (v5309 - v4928)
   t98 = (v5338 - v5146)
   t99 = (v5354 + v5346)
  t100 = (v5146 + v5328)
  t101 = (v5372 + v5364)
  t102 = (v5394 * v5396)
  t103 = (v5402 * v5396)
  t104 = (v5408 * v5410)
  t105 = (v5412 + v5404)
  t106 = (v5404 + v5410)
  t107 = (v5398 + v5432)
  t108 = (v5416 - v5432)
  t109 = (v5490 - v5497)
  t110 = (v5507 + v5499)
  t111 = (v5517 + v5497)
  t112 = (v5529 - v5521)
  t113 = -(v5583)
  t114 = (v5602 + v5583)
  t115 = (v5706 - v5410)
  t116 = (v5721 + v5713)
  t117 = (v5731 + v5410)
  t118 = -(v5785)
  t119 = (v5795 + v5785)
  t120 = (v5843 + v5328)
  t121 = (v5908 + v5386)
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
  t206 = extract<63:56>(v2805)
  t207 = extract<55:48>(v2805)
  t208 = extract<47:40>(v2805)
  t209 = extract<39:32>(v2805)
  t210 = extract<31:24>(v2805)
  t211 = extract<23:16>(v2805)
  t212 = extract<15:8>(v2805)
  t213 = extract<63:56>(v2818)
  t214 = extract<55:48>(v2818)
  t215 = extract<47:40>(v2818)
  t216 = extract<39:32>(v2818)
  t217 = extract<31:24>(v2818)
  t218 = extract<23:16>(v2818)
  t219 = extract<15:8>(v2818)
  t220 = (v2844 - 0x18)
  t221 = (extract<31:0>(v2835) + zext<?>(v2853))
  t222 = extract<63:56>(v2951)
  t223 = extract<55:48>(v2951)
  t224 = extract<47:40>(v2951)
  t225 = extract<39:32>(v2951)
  t226 = extract<31:24>(v2951)
  t227 = extract<23:16>(v2951)
  t228 = extract<15:8>(v2951)
  t229 = extract<63:56>(v2977)
  t230 = extract<55:48>(v2977)
  t231 = extract<47:40>(v2977)
  t232 = extract<39:32>(v2977)
  t233 = extract<31:24>(v2977)
  t234 = extract<23:16>(v2977)
  t235 = extract<15:8>(v2977)
  t236 = extract<63:56>(v3003)
  t237 = extract<55:48>(v3003)
  t238 = extract<47:40>(v3003)
  t239 = extract<39:32>(v3003)
  t240 = extract<31:24>(v3003)
  t241 = extract<23:16>(v3003)
  t242 = extract<15:8>(v3003)
  t243 = extract<31:0>(v3353)
  t244 = extract<63:56>(v3384)
  t245 = extract<55:48>(v3384)
  t246 = extract<47:40>(v3384)
  t247 = extract<39:32>(v3384)
  t248 = extract<31:24>(v3384)
  t249 = extract<23:16>(v3384)
  t250 = extract<15:8>(v3384)
  t251 = extract<63:56>(v3625)
  t252 = extract<55:48>(v3625)
  t253 = extract<47:40>(v3625)
  t254 = extract<39:32>(v3625)
  t255 = extract<31:24>(v3625)
  t256 = extract<23:16>(v3625)
  t257 = extract<15:8>(v3625)
  t258 = extract<63:56>(v3690)
  t259 = extract<55:48>(v3690)
  t260 = extract<47:40>(v3690)
  t261 = extract<39:32>(v3690)
  t262 = extract<31:24>(v3690)
  t263 = extract<23:16>(v3690)
  t264 = extract<15:8>(v3690)
  t265 = -(v3669)
  t266 = extract<31:0>(v3708)
  t267 = (v3867 + extract<31:0>(v3749))
  t268 = (v3870 - extract<31:0>(v3821))
  t269 = (v3879 - v3825)
  t270 = (0xfd000400 + extract<31:0>(v3708))
  t271 = (v3904 + extract<31:0>(v3749))
  t272 = (v3913 - extract<31:0>(v3821))
  t273 = (v3938 + zext<?>(v3951))
  t274 = (v3957 - v3825)
  t275 = (v3947 - v3977)
  t276 = (v3966 - zext<?>(v3986))
  t277 = (0x2fffc00 + v3992)
  t278 = (v4001 & 0x1000000)
  t279 = -(v4010)
  t280 = extract<31:0>((v3993 + v4019))
  t281 = (v4027 + 0x3fffc00)
  t282 = extract<63:56>(v4046)
  t283 = extract<55:48>(v4046)
  t284 = extract<47:40>(v4046)
  t285 = extract<39:32>(v4046)
  t286 = extract<31:24>(v4046)
  t287 = extract<23:16>(v4046)
  t288 = extract<15:8>(v4046)
  t289 = extract<63:56>(v4791)
  t290 = extract<55:48>(v4791)
  t291 = extract<47:40>(v4791)
  t292 = extract<39:32>(v4791)
  t293 = extract<31:24>(v4791)
  t294 = extract<23:16>(v4791)
  t295 = extract<15:8>(v4791)
  t296 = (v4894 - v4901)
  t297 = (extract<31:0>(v4918) & extract<31:0>(v4813))
  t298 = extract<63:56>(v5386)
  t299 = extract<55:48>(v5386)
  t300 = extract<47:40>(v5386)
  t301 = extract<39:32>(v5386)
  t302 = extract<31:24>(v5386)
  t303 = extract<23:16>(v5386)
  t304 = extract<15:8>(v5386)
  t305 = extract<63:56>(v5456)
  t306 = extract<55:48>(v5456)
  t307 = extract<47:40>(v5456)
  t308 = extract<39:32>(v5456)
  t309 = extract<31:24>(v5456)
  t310 = extract<23:16>(v5456)
  t311 = extract<15:8>(v5456)
  t312 = extract<63:56>(v5543)
  t313 = extract<55:48>(v5543)
  t314 = extract<47:40>(v5543)
  t315 = extract<39:32>(v5543)
  t316 = extract<31:24>(v5543)
  t317 = extract<23:16>(v5543)
  t318 = extract<15:8>(v5543)
  t319 = extract<63:56>(v5606)
  t320 = extract<55:48>(v5606)
  t321 = extract<47:40>(v5606)
  t322 = extract<39:32>(v5606)
  t323 = extract<31:24>(v5606)
  t324 = extract<23:16>(v5606)
  t325 = extract<15:8>(v5606)
  t326 = extract<63:56>(v5735)
  t327 = extract<55:48>(v5735)
  t328 = extract<47:40>(v5735)
  t329 = extract<39:32>(v5735)
  t330 = extract<31:24>(v5735)
  t331 = extract<23:16>(v5735)
  t332 = extract<15:8>(v5735)
  t333 = extract<63:56>(v5799)
  t334 = extract<55:48>(v5799)
  t335 = extract<47:40>(v5799)
  t336 = extract<39:32>(v5799)
  t337 = extract<31:24>(v5799)
  t338 = extract<23:16>(v5799)
  t339 = extract<15:8>(v5799)
  t340 = extract<63:56>(v5845)
  t341 = extract<55:48>(v5845)
  t342 = extract<47:40>(v5845)
  t343 = extract<39:32>(v5845)
  t344 = extract<31:24>(v5845)
  t345 = extract<23:16>(v5845)
  t346 = extract<15:8>(v5845)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017b7d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14130a4c8: mov rbp, rsp
    rbp = v2770;

    // 0x14130a4d2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14130a4dd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14130a4e9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14130a4f5: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14130a4fd: lea rcx, [rax + 0x18]
    rcx = t1;

    // 0x14130a501: shr rax, 0x26
    rax = t2;

    // 0x14130a50f: and rcx, r14
    rcx = t3;

    // 0x14130a516: adc eax, 0
    rax = t4;

    // 0x14130a519: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14130a521: shl rax, 0x26
    rax = t5;

    // 0x14130a525: or rax, rcx
    rax = t6;

    // 0x14130a53c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14130a54f: mov rdx, rcx
    rdx = v2916;

    // 0x14130a552: mov r11, rcx
    r11 = v2916;

    // 0x14130a555: sub rdx, rax
    rdx = t7;

    // 0x14130a565: add rcx, qword ptr [r12 + 0x100]
    rcx = t8;

    // 0x14130a56d: imul rdx, r10
    rdx = v2922;

    // 0x14130a571: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14130a580: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14130a58c: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14130a5aa: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14130a5ca: mov rdx, r11
    rdx = v2920;

    // 0x14130a5e4: imul rsi, r10
    rsi = v3058;

    // 0x14130a60c: mov rsi, r11
    rsi = v2920;

    // 0x14130a61f: imul rdi, r10
    rdi = v3119;

    // 0x14130a640: mov rdi, rbx
    rdi = v2831;

    // 0x14130a67b: imul r11, r10
    r11 = v3183;

    // 0x14130a695: imul rdi, r10
    rdi = v3210;

    // 0x14130a6b7: mov rsi, r9
    rsi = v3003;

    // 0x14130a6ba: and rsi, r14
    rsi = t9;

    // 0x14130a6bd: add rdx, r9
    rdx = v3003;

    // 0x14130a6c0: and rdx, r14
    rdx = t10;

    // 0x14130a6c3: shr r9, 0x26
    r9 = t11;

    // 0x14130a6ca: adc r9d, 0
    r9 = t12;

    // 0x14130a6ce: shl r9, 0x26
    r9 = t13;

    // 0x14130a6d2: or r9, rdx
    r9 = t14;

    // 0x14130a6e9: sub rdx, r9
    rdx = t15;

    // 0x14130a6f6: add rsi, rdx
    rsi = t16;

    // 0x14130a6f9: mov r15, rsi
    r15 = v3429;

    // 0x14130a706: add rdi, rcx
    rdi = t17;

    // 0x14130a709: mov r9, r13
    r9 = v3016;

    // 0x14130a723: mov r11, r12
    r11 = v3088;

    // 0x14130a726: or r11, rcx
    r11 = v3478;

    // 0x14130a734: or r9, r14
    r9 = v3471;

    // 0x14130a737: lea r10, [r9 + rdi]
    r10 = v3441;

    // 0x14130a73b: lea rsi, [r10 + r12]
    rsi = v3510;

    // 0x14130a73f: sub rsi, r11
    rsi = t18;

    // 0x14130a742: lea r13, [r12 + rcx]
    r13 = v3478;

    // 0x14130a74d: mov rbx, r9
    rbx = v3503;

    // 0x14130a750: or rbx, rdi
    rbx = v3441;

    // 0x14130a753: sub rsi, rbx
    rsi = t19;

    // 0x14130a756: mov r11, r10
    r11 = v3510;

    // 0x14130a75c: add rsi, rcx
    rsi = t20;

    // 0x14130a75f: mov rdx, r10
    rdx = v3562;

    // 0x14130a765: mov rcx, rsi
    rcx = v3570;

    // 0x14130a768: sub rsi, r10
    rsi = v3570;

    // 0x14130a76b: mov rax, r12
    rax = v3088;

    // 0x14130a781: imul r15, qword ptr [rbp - 0x20]
    r15 = v3437;

    // 0x14130a79b: mov rbx, qword ptr [rbp - 8]
    rbx = v3522;

    // 0x14130a7a2: and r11, r10
    r11 = t21;

    // 0x14130a7ab: and rcx, r10
    rcx = t22;

    // 0x14130a7b2: shr rdi, 0x26
    rdi = t23;

    // 0x14130a7bc: mov rcx, rbx
    rcx = v3662;

    // 0x14130a7c8: seta bl
    rbx = t24;

    // 0x14130a7cb: mov r15, qword ptr [rbp - 0x38]
    r15 = v3016;

    // 0x14130a7cf: mov rax, r15
    rax = v3751;

    // 0x14130a7f3: seta r9b
    r9 = t25;

    // 0x14130a7fa: or edx, edi
    rdx = t26;

    // 0x14130a80d: lea r14d, [rdi + r15]
    r14 = t27;

    // 0x14130a811: add r14d, ebx
    r14 = t28;

    // 0x14130a814: sub r14d, r9d
    r14 = t29;

    // 0x14130a817: sub r14d, edx
    r14 = t30;

    // 0x14130a81d: add r12d, edi
    r12 = t31;

    // 0x14130a820: add r12d, ebx
    r12 = t32;

    // 0x14130a823: sub r12d, r10d
    r12 = t32;

    // 0x14130a826: add r12d, r15d
    r12 = t32;

    // 0x14130a829: sub r12d, r9d
    r12 = t33;

    // 0x14130a82c: mov rdi, qword ptr [rbp - 8]
    rdi = v3690;

    // 0x14130a833: adc r12d, 0
    r12 = t34;

    // 0x14130a837: sub r12d, edx
    r12 = t35;

    // 0x14130a844: and rsi, rcx
    rsi = t36;

    // 0x14130a84a: sbb r12d, r14d
    r12 = t37;

    // 0x14130a84d: add r8d, r12d
    r8 = t38;

    // 0x14130a850: and r8d, 0x1000000
    r8 = t39;

    // 0x14130a857: neg r8d
    r8 = t40;

    // 0x14130a85a: lea r15d, [r12 + r8]
    r15 = t41;

    // 0x14130a85e: add r15d, 0x3fffc00
    r15 = t42;

    // 0x14130a865: shl r15, 0x26
    r15 = t43;

    // 0x14130a869: or r15, rsi
    r15 = t44;

    // 0x14130a86c: mov r12, qword ptr [rbp - 0x40]
    r12 = v2964;

    // 0x14130a870: mov rax, r12
    rax = v4053;

    // 0x14130a8a0: add rax, rcx
    rax = v4066;

    // 0x14130a8cd: mov rdx, rax
    rdx = v4085;

    // 0x14130a8d8: mov r8, rax
    r8 = v4085;

    // 0x14130a8f2: mov r14, qword ptr [rbp - 0x10]
    r14 = v3229;

    // 0x14130a91f: mov r9, rax
    r9 = v4085;

    // 0x14130a975: mov rbx, rax
    rbx = v4438;

    // 0x14130a986: mov r14, qword ptr [rbp - 0x48]
    r14 = v2868;

    // 0x14130a98d: mov rax, qword ptr [rbp - 0x60]
    rax = v3029;

    // 0x14130a9a5: mov r13, qword ptr [rbp - 0x20]
    r13 = v2901;

    // 0x14130a9a9: imul rsi, r13
    rsi = v4481;

    // 0x14130a9b7: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x14130a9bb: mov r9, rax
    r9 = v4505;

    // 0x14130a9be: xor r9, r8
    r9 = t45;

    // 0x14130a9c1: imul r9, r8
    r9 = t46;

    // 0x14130a9c5: mov rcx, r9
    rcx = v4516;

    // 0x14130a9c8: shr rcx, 0x3c
    rcx = t47;

    // 0x14130a9cc: mov rdx, r9
    rdx = v4516;

    // 0x14130a9cf: shr rdx, 0x20
    rdx = t48;

    // 0x14130a9d3: shr rdx, cl
    rdx = t49;

    // 0x14130a9d9: xor rdx, r9
    rdx = t50;

    // 0x14130a9dc: imul rdx, r8
    rdx = t51;

    // 0x14130a9ea: mov r8, rax
    r8 = v4505;

    // 0x14130a9ed: xor r8, rsi
    r8 = t52;

    // 0x14130a9f0: imul r8, rsi
    r8 = t53;

    // 0x14130a9f4: mov rcx, r8
    rcx = v4575;

    // 0x14130a9f7: shr rcx, 0x3c
    rcx = t54;

    // 0x14130a9fb: mov r9, r8
    r9 = v4575;

    // 0x14130a9fe: shr r9, 0x20
    r9 = t55;

    // 0x14130aa02: shr r9, cl
    r9 = t56;

    // 0x14130aa05: xor r9, r8
    r9 = t57;

    // 0x14130aa08: imul r9, rsi
    r9 = t58;

    // 0x14130aa0c: xor r9, rdx
    r9 = t59;

    // 0x14130aa19: add rsi, r9
    rsi = t60;

    // 0x14130aa26: mov r10, rax
    r10 = v4505;

    // 0x14130aa29: xor r10, r9
    r10 = t61;

    // 0x14130aa2c: imul r10, r9
    r10 = t62;

    // 0x14130aa30: mov rcx, r10
    rcx = v4643;

    // 0x14130aa33: shr rcx, 0x3c
    rcx = t63;

    // 0x14130aa37: mov r8, r10
    r8 = v4643;

    // 0x14130aa3a: shr r8, 0x20
    r8 = t64;

    // 0x14130aa3e: shr r8, cl
    r8 = t65;

    // 0x14130aa41: xor r8, r10
    r8 = t66;

    // 0x14130aa44: imul r8, r9
    r8 = t67;

    // 0x14130aa48: xor r8, rdx
    r8 = t68;

    // 0x14130aa55: mov r10, rax
    r10 = v4505;

    // 0x14130aa58: xor r10, r9
    r10 = t69;

    // 0x14130aa5b: imul r10, r9
    r10 = t70;

    // 0x14130aa5f: mov rcx, r10
    rcx = v4701;

    // 0x14130aa62: shr rcx, 0x3c
    rcx = t71;

    // 0x14130aa66: mov r11, r10
    r11 = v4701;

    // 0x14130aa69: shr r11, 0x20
    r11 = t72;

    // 0x14130aa6d: shr r11, cl
    r11 = t73;

    // 0x14130aa7a: xor rcx, r8
    rcx = t74;

    // 0x14130aa7d: xor r11, r10
    r11 = t75;

    // 0x14130aa80: imul r11, r9
    r11 = t76;

    // 0x14130aa84: xor r11, rdx
    r11 = t77;

    // 0x14130aa91: xor r8, r11
    r8 = t78;

    // 0x14130aa94: mov r9, rbx
    r9 = v4445;

    // 0x14130aa9b: sub r9, r15
    r9 = t79;

    // 0x14130aa9e: imul r9, r13
    r9 = v4779;

    // 0x14130aaa2: add r9, r15
    r9 = t80;

    // 0x14130aaa7: or r8, rcx
    r8 = t81;

    // 0x14130aaaa: sete bl
    rbx = t82;

    // 0x14130aab7: xor rax, r8
    rax = t83;

    // 0x14130aaba: imul rax, r8
    rax = t84;

    // 0x14130aabe: mov rcx, rax
    rcx = v4824;

    // 0x14130aac1: shr rcx, 0x3c
    rcx = t85;

    // 0x14130aac5: mov r10, rax
    r10 = v4824;

    // 0x14130aac8: mov r11, rax
    r11 = v4824;

    // 0x14130aacb: shr r10, 0x20
    r10 = t86;

    // 0x14130aacf: shr r10, cl
    r10 = t87;

    // 0x14130aad6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3268;

    // 0x14130aae2: mov rax, qword ptr [rbp - 0x68]
    rax = v3384;

    // 0x14130aae6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3625;

    // 0x14130aaee: xor r10, r11
    r10 = t88;

    // 0x14130aaf1: imul r10, r8
    r10 = t89;

    // 0x14130aaf5: xor r10, rdx
    r10 = t90;

    // 0x14130ab08: sete r8b
    r8 = t91;

    // 0x14130ab0c: and r8d, ebx
    r8 = t92;

    // 0x14130ab0f: imul r8, rsi
    r8 = t93;

    // 0x14130ab1d: mov rsi, r12
    rsi = v4053;

    // 0x14130ab20: xor rsi, rdx
    rsi = v4932;

    // 0x14130ab27: mov rcx, rsi
    rcx = v4943;

    // 0x14130ab2e: mov r15, rsi
    r15 = v4943;

    // 0x14130ab45: mov r10, r12
    r10 = v4053;

    // 0x14130ab48: xor r10, r9
    r10 = v4979;

    // 0x14130ab4f: mov rcx, r10
    rcx = v4990;

    // 0x14130ab56: mov rsi, r10
    rsi = v4990;

    // 0x14130ab78: mov r9, r12
    r9 = v4053;

    // 0x14130ab7b: xor r9, rdx
    r9 = v5041;

    // 0x14130ab82: mov rcx, r9
    rcx = v5052;

    // 0x14130ab89: mov r10, r9
    r10 = v5052;

    // 0x14130abba: mov rdx, r14
    rdx = v4460;

    // 0x14130abca: sub r11, r8
    r11 = t94;

    // 0x14130abcd: add r11, 0xd5e2a
    r11 = t95;

    // 0x14130abd4: imul r11, rsi
    r11 = v5138;

    // 0x14130abe8: mov r10, r12
    r10 = v4053;

    // 0x14130abeb: xor r10, r9
    r10 = v5159;

    // 0x14130abf2: mov rcx, r10
    rcx = v5170;

    // 0x14130abf9: mov r14, r10
    r14 = v5170;

    // 0x14130ac00: shr r14, cl
    r14 = v5185;

    // 0x14130ac0a: mov r10, r13
    r10 = v4497;

    // 0x14130ac46: mov rbx, r12
    rbx = v4053;

    // 0x14130ac49: xor rbx, r10
    rbx = v5258;

    // 0x14130ac50: mov rcx, rbx
    rcx = v5269;

    // 0x14130ac57: mov r14, rbx
    r14 = v5269;

    // 0x14130ac75: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2792;

    // 0x14130ac7f: lea r10, [r8 + rcx]
    r10 = t96;

    // 0x14130ac86: sub r14, r8
    r14 = t97;

    // 0x14130ac89: sub r14, r11
    r14 = t98;

    // 0x14130ac96: add r8, r14
    r8 = t99;

    // 0x14130ac99: add r11, r10
    r11 = t100;

    // 0x14130aca6: add rcx, r11
    rcx = t101;

    // 0x14130acad: add rcx, r8
    rcx = v5374;

    // 0x14130acba: mov rdi, qword ptr [rbp - 8]
    rdi = v4046;

    // 0x14130acbe: imul r8, rdi
    r8 = t102;

    // 0x14130accc: imul r11, rdi
    r11 = t103;

    // 0x14130acda: mov r13, qword ptr [rbp - 0x88]
    r13 = v2977;

    // 0x14130ace1: imul r14, r13
    r14 = t104;

    // 0x14130ace5: add r14, r11
    r14 = t105;

    // 0x14130ace8: add r11, r13
    r11 = t106;

    // 0x14130aceb: imul r11, rsi
    r11 = v5424;

    // 0x14130acef: add r8, r11
    r8 = t107;

    // 0x14130acf2: sub r14, r11
    r14 = t108;

    // 0x14130acf9: add r14, r8
    r14 = v5436;

    // 0x14130acfc: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x14130ad19: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2805;

    // 0x14130ad20: sub r8, r14
    r8 = t109;

    // 0x14130ad2d: add r11, r8
    r11 = t110;

    // 0x14130ad30: imul r11, rsi
    r11 = v5509;

    // 0x14130ad34: add r11, r14
    r11 = t111;

    // 0x14130ad41: sub r8, r11
    r8 = t112;

    // 0x14130ad48: add r8, r11
    r8 = v5521;

    // 0x14130ad6a: mov r14, r8
    r14 = v5573;

    // 0x14130ad6d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2951;

    // 0x14130ad74: sub r14, r15
    r14 = t113;

    // 0x14130ad77: mov r11, r9
    r11 = v5251;

    // 0x14130ad7a: or r11, rsi
    r11 = v5121;

    // 0x14130ad7d: imul r14, r11
    r14 = v5585;

    // 0x14130ad81: add r14, r15
    r14 = t114;

    // 0x14130adb2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4438;

    // 0x14130adba: add rdi, r15
    rdi = v5639;

    // 0x14130adbd: add rax, r15
    rax = v5641;

    // 0x14130adc0: imul rdi, rsi
    rdi = v5645;

    // 0x14130adc4: add r14, rdi
    r14 = v5661;

    // 0x14130adce: add rax, r14
    rax = v5665;

    // 0x14130ade6: sub rax, r13
    rax = t115;

    // 0x14130adf3: add rdi, rax
    rdi = t116;

    // 0x14130adf6: imul rdi, r11
    rdi = v5723;

    // 0x14130adfa: add rdi, r13
    rdi = t117;

    // 0x14130ae0f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2990;

    // 0x14130ae1e: add rax, rdi
    rax = v5756;

    // 0x14130ae29: mov rax, qword ptr [rbp - 0x80]
    rax = v3003;

    // 0x14130ae2d: sub r8, rax
    r8 = t118;

    // 0x14130ae30: imul r8, r11
    r8 = v5787;

    // 0x14130ae34: add r8, rax
    r8 = t119;

    // 0x14130ae4d: add rax, rbx
    rax = v5822;

    // 0x14130ae62: add rax, r10
    rax = t120;

    // 0x14130ae77: imul rax, rsi
    rax = v5864;

    // 0x14130ae85: imul rsi, rdx
    rsi = v5870;

    // 0x14130aea1: add rax, rdx
    rax = v5890;

    // 0x14130aeb1: add rdx, rcx
    rdx = t121;

    // 0x14130aebb: pop rbp
    rbp = v2057;

    // 0x14048fee7: mov rsp, r12
    rsp = v5464;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5456;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5543;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v5606;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5685;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5735;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v5766;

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
    rdx = v5799;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048fef7: call qword ptr [rsp + 8]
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

    // 0x1403a3545: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017b7e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017b7f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14130a4c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t178;
    *(uint8_t*)0x7fff001fee36 = t179;
    *(uint8_t*)0x7fff001fee35 = t180;
    *(uint8_t*)0x7fff001fee34 = t181;
    *(uint8_t*)0x7fff001fee33 = t182;
    *(uint8_t*)0x7fff001fee32 = t183;
    *(uint8_t*)0x7fff001fee31 = t184;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14130a4d6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0xd7;
    *(uint8_t*)0x7fff001fed9d = 0xbd;
    *(uint8_t*)0x7fff001fed9c = 0x91;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x2;
    *(uint8_t*)0x7fff001fed99 = 0xad;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x14130a4e2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t206;
    *(uint8_t*)0x7fff001fed86 = t207;
    *(uint8_t*)0x7fff001fed85 = t208;
    *(uint8_t*)0x7fff001fed84 = t209;
    *(uint8_t*)0x7fff001fed83 = t210;
    *(uint8_t*)0x7fff001fed82 = t211;
    *(uint8_t*)0x7fff001fed81 = t212;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14130a4f1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t213;
    *(uint8_t*)0x7fff001fedc6 = t214;
    *(uint8_t*)0x7fff001fedc5 = t215;
    *(uint8_t*)0x7fff001fedc4 = t216;
    *(uint8_t*)0x7fff001fedc3 = t217;
    *(uint8_t*)0x7fff001fedc2 = t218;
    *(uint8_t*)0x7fff001fedc1 = t219;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x14130a512: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t220;

    // 0x14130a516: adc eax, 0
    *(bytes<0>*)<sym> = t221;

    // 0x14130a535: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x256d3606811df77e;

    // 0x14130a544: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2903;

    // 0x14130a579: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t222;
    *(uint8_t*)0x7fff001fed96 = t223;
    *(uint8_t*)0x7fff001fed95 = t224;
    *(uint8_t*)0x7fff001fed94 = t225;
    *(uint8_t*)0x7fff001fed93 = t226;
    *(uint8_t*)0x7fff001fed92 = t227;
    *(uint8_t*)0x7fff001fed91 = t228;
    *(uint64_t*)0x7fff001fed90 = v2951;

    // 0x14130a588: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2964;

    // 0x14130a594: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t229;
    *(uint8_t*)0x7fff001fedae = t230;
    *(uint8_t*)0x7fff001fedad = t231;
    *(uint8_t*)0x7fff001fedac = t232;
    *(uint8_t*)0x7fff001fedab = t233;
    *(uint8_t*)0x7fff001fedaa = t234;
    *(uint8_t*)0x7fff001feda9 = t235;
    *(uint64_t*)0x7fff001feda8 = v2977;

    // 0x14130a5a3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2990;

    // 0x14130a5b2: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14130a5d0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v3029;

    // 0x14130a643: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x14130a677: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2901;

    // 0x14130a67f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3229;

    // 0x14130a692: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x80;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x80000000;

    // 0x14130a699: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x2;
    *(uint64_t*)0x7fff001fedb8 = v3268;

    // 0x14130a6a0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xec;
    *(uint8_t*)0x7fff001fedee = 0x49;
    *(uint8_t*)0x7fff001feded = 0x27;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0x2e;
    *(uint8_t*)0x7fff001fedea = 0x44;
    *(uint8_t*)0x7fff001fede9 = 0x68;
    *(uint64_t*)0x7fff001fede8 = v2868;

    // 0x14130a6b0: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x4;
    *(uint32_t*)0x7fff001fee18 = 0x4;

    // 0x14130a6b3: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t236;
    *(uint8_t*)0x7fff001fedb6 = t237;
    *(uint8_t*)0x7fff001fedb5 = t238;
    *(uint8_t*)0x7fff001fedb4 = t239;
    *(uint8_t*)0x7fff001fedb3 = t240;
    *(uint8_t*)0x7fff001fedb2 = t241;
    *(uint8_t*)0x7fff001fedb1 = t242;
    *(uint64_t*)0x7fff001fedb0 = v3003;

    // 0x14130a6c7: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130a6ca: adc r9d, 0
    *(bytes<0>*)<sym> = t243;

    // 0x14130a6d5: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t244;
    *(uint8_t*)0x7fff001fedce = t245;
    *(uint8_t*)0x7fff001fedcd = t246;
    *(uint8_t*)0x7fff001fedcc = t247;
    *(uint8_t*)0x7fff001fedcb = t248;
    *(uint8_t*)0x7fff001fedca = t249;
    *(uint8_t*)0x7fff001fedc9 = t250;
    *(uint64_t*)0x7fff001fedc8 = v3384;

    // 0x14130a70c: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3016;

    // 0x14130a746: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3522;

    // 0x14130a786: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t251;
    *(uint8_t*)0x7fff001fedde = t252;
    *(uint8_t*)0x7fff001feddd = t253;
    *(uint8_t*)0x7fff001feddc = t254;
    *(uint8_t*)0x7fff001feddb = t255;
    *(uint8_t*)0x7fff001fedda = t256;
    *(uint8_t*)0x7fff001fedd9 = t257;
    *(uint64_t*)0x7fff001fedd8 = v3625;

    // 0x14130a797: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3642;

    // 0x14130a7ae: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t258;
    *(uint8_t*)0x7fff001fee2e = t259;
    *(uint8_t*)0x7fff001fee2d = t260;
    *(uint8_t*)0x7fff001fee2c = t261;
    *(uint8_t*)0x7fff001fee2b = t262;
    *(uint8_t*)0x7fff001fee2a = t263;
    *(uint8_t*)0x7fff001fee29 = t264;
    *(uint64_t*)0x7fff001fee28 = v3690;

    // 0x14130a7b9: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffff001;

    // 0x14130a7c5: cmp r9, r11
    *(bytes<0>*)<sym> = t265;

    // 0x14130a7e6: cmp r9, r14
    *(bytes<0>*)<sym> = v3503;

    // 0x14130a7f0: cmp rdx, r11
    *(bytes<0>*)<sym> = t265;

    // 0x14130a7fa: or edx, edi
    *(bytes<0>*)<sym> = t266;

    // 0x14130a7fc: cmp rcx, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = v3730;

    // 0x14130a80d: lea r14d, [rdi + r15]
    *(bytes<0>*)<sym> = t266;

    // 0x14130a811: add r14d, ebx
    *(bytes<0>*)<sym> = t267;

    // 0x14130a814: sub r14d, r9d
    *(bytes<0>*)<sym> = t268;

    // 0x14130a817: sub r14d, edx
    *(bytes<0>*)<sym> = t269;

    // 0x14130a81d: add r12d, edi
    *(bytes<0>*)<sym> = t270;

    // 0x14130a820: add r12d, ebx
    *(bytes<0>*)<sym> = t271;

    // 0x14130a829: sub r12d, r9d
    *(bytes<0>*)<sym> = t272;

    // 0x14130a830: cmp rdi, r13
    *(bytes<0>*)<sym> = v3947;

    // 0x14130a833: adc r12d, 0
    *(bytes<0>*)<sym> = t273;

    // 0x14130a837: sub r12d, edx
    *(bytes<0>*)<sym> = t274;

    // 0x14130a847: cmp rdi, rsi
    *(bytes<0>*)<sym> = t275;

    // 0x14130a84a: sbb r12d, r14d
    *(bytes<0>*)<sym> = t276;

    // 0x14130a84d: add r8d, r12d
    *(bytes<0>*)<sym> = t277;

    // 0x14130a850: and r8d, 0x1000000
    *(bytes<0>*)<sym> = t278;

    // 0x14130a857: neg r8d
    *(bytes<0>*)<sym> = t279;

    // 0x14130a85a: lea r15d, [r12 + r8]
    *(bytes<0>*)<sym> = t280;

    // 0x14130a85e: add r15d, 0x3fffc00
    *(bytes<0>*)<sym> = t281;

    // 0x14130a8e8: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130a8fa: mov dword ptr [r14 + r11], r13d
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x14130a8fe: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x405e55;

    // 0x14130a937: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130a946: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130a950: cmp edx, esi
    *(bytes<0>*)<sym> = 0xd6333f;

    // 0x14130a978: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x8;
    *(uint8_t*)0x7fff001fee26 = 0xb3;
    *(uint8_t*)0x7fff001fee25 = 0xd6;
    *(uint8_t*)0x7fff001fee24 = 0x33;
    *(uint8_t*)0x7fff001fee23 = 0x3f;
    *(uint8_t*)0x7fff001fee22 = 0x40;
    *(uint8_t*)0x7fff001fee21 = 0x5e;
    *(uint64_t*)0x7fff001fee20 = v4438;

    // 0x14130aa97: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t282;
    *(uint8_t*)0x7fff001fee2e = t283;
    *(uint8_t*)0x7fff001fee2d = t284;
    *(uint8_t*)0x7fff001fee2c = t285;
    *(uint8_t*)0x7fff001fee2b = t286;
    *(uint8_t*)0x7fff001fee2a = t287;
    *(uint8_t*)0x7fff001fee29 = t288;
    *(uint64_t*)0x7fff001fee28 = v4046;

    // 0x14130aade: mov dword ptr [rcx + rax], r15d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x4;

    // 0x14130aaea: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = t289;
    *(uint8_t*)0x7fff001ff00e = t290;
    *(uint8_t*)0x7fff001ff00d = t291;
    *(uint8_t*)0x7fff001ff00c = t292;
    *(uint8_t*)0x7fff001ff00b = t293;
    *(uint8_t*)0x7fff001ff00a = t294;
    *(uint8_t*)0x7fff001ff009 = t295;
    *(uint64_t*)0x7fff001ff008 = v4791;

    // 0x14130ab05: cmp r10, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x14130ab0c: and r8d, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x14130ac20: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x649166de28bc140c;

    // 0x14130ad03: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t298;
    *(uint8_t*)0x7fff001fee46 = t299;
    *(uint8_t*)0x7fff001fee45 = t300;
    *(uint8_t*)0x7fff001fee44 = t301;
    *(uint8_t*)0x7fff001fee43 = t302;
    *(uint8_t*)0x7fff001fee42 = t303;
    *(uint8_t*)0x7fff001fee41 = t304;
    *(uint64_t*)0x7fff001fee40 = v5386;

    // 0x14130ad07: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
    *(uint64_t*)0x7fff001fee48 = v5456;

    // 0x14130ad4b: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
    *(uint64_t*)0x7fff001fee70 = v5543;

    // 0x14130ad84: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v5606;

    // 0x14130add1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x8;
    *(uint8_t*)0x7fff001fef36 = 0xb3;
    *(uint8_t*)0x7fff001fef35 = 0xd6;
    *(uint8_t*)0x7fff001fef34 = 0x33;
    *(uint8_t*)0x7fff001fef33 = 0x3f;
    *(uint8_t*)0x7fff001fef32 = 0x40;
    *(uint8_t*)0x7fff001fef31 = 0x5e;
    *(uint64_t*)0x7fff001fef30 = v5685;

    // 0x14130adfd: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v5735;

    // 0x14130ae21: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5766;

    // 0x14130ae37: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
    *(uint64_t*)0x7fff001fefb0 = v5799;

    // 0x14130ae50: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0x37;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0x9c;
    *(uint8_t*)0x7fff001fefdb = 0x28;
    *(uint8_t*)0x7fff001fefda = 0x5e;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v5824;

    // 0x14130ae65: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t340;
    *(uint8_t*)0x7fff001fefe6 = t341;
    *(uint8_t*)0x7fff001fefe5 = t342;
    *(uint8_t*)0x7fff001fefe4 = t343;
    *(uint8_t*)0x7fff001fefe3 = t344;
    *(uint8_t*)0x7fff001fefe2 = t345;
    *(uint8_t*)0x7fff001fefe1 = t346;
    *(uint64_t*)0x7fff001fefe0 = v5845;

    // 0x14048feea: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14048feef;

    // 0x14048fef7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x14048fefb;

    // 0x8b3d6333f40a71b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = 0x34;
```
