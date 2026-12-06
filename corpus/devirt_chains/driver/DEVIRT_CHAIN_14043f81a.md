# Devirtualized pseudocode — chain driver_14043f81a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f81a` |
| seed | `0x76a6bf6858110255` |
| insns_emulated | `4000` |
| expected_insns | `992` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d197` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 937 |
| raw mem_writes | 7070 |
| stmts after lifting | 8007 |
| constant-only writes before fold | 7302 |
| constant-only writes after fold  | 7302 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 6691 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d199
```

## CSE common sub-expressions

```
    t1 = (v3756 - v3743)
    t2 = (v3769 - v3736)
    t3 = (v3785 + v3777)
    t4 = (v3825 + v3833)
    t5 = (v4476 + v3883)
    t6 = (v4456 - v4484)
    t7 = (v4502 + v4492)
    t8 = (v4512 + v4500)
    t9 = (v4514 + v4522)
   t10 = (v5313 - v6270)
   t11 = (v6270 + v6302)
   t12 = (v6310 - v6317)
   t13 = (v6333 + v6325)
   t14 = (v6302 + v6345)
   t15 = (v6272 - v6349)
   t16 = (v6365 - v6317)
   t17 = (v6367 - v6345)
   t18 = (v6345 + v6317)
   t19 = (v6375 - v6400)
   t20 = (v6383 + v6400)
   t21 = (v6414 + v6433)
   t22 = (v6470 & v6466)
   t23 = (v6472 | v6479)
   t24 = (v6468 - v6492)
   t25 = (v6557 + v6492)
   t26 = -(v6939)
   t27 = -(v7176)
   t28 = (v7194 - v7176)
   t29 = (v7196 - v7188)
   t30 = (v7214 + v7188)
   t31 = (v7176 + v7218)
   t32 = -(v7218)
   t33 = (v7242 + v7226)
   t34 = (v6939 + v7265)
   t35 = -(v7265)
   t36 = (v7289 + v7273)
   t37 = (v7192 - v7318)
   t38 = (v7333 + v7325)
   t39 = (v7358 - v7352)
   t40 = (v7376 + v7374)
   t41 = (v7335 - v7352)
   t42 = (v7352 + v7318)
   t43 = (v7386 - v7402)
   t44 = (v7394 + v7402)
   t45 = (v7422 + v7414)
   t46 = (v7424 + v7432)
   t47 = (v7466 - v7459)
   t48 = (v7476 + v7468)
   t49 = (v7488 + v7498)
   t50 = (v7530 - v7523)
   t51 = (v7540 + v7532)
   t52 = (v7556 + v7550)
   t53 = (v7592 & v7596)
   t54 = (v7594 - v7585)
   t55 = (v7605 + v7613)
   t56 = (v7585 + v7635)
   t57 = (v7598 - v7639)
   t58 = (v7625 + v7647)
   t59 = (v7615 - v7635)
   t60 = (v7667 - v7663)
   t61 = (v7663 + v7639)
   t62 = (v7702 + v7694)
   t63 = (v7704 + v7690)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v3756)
  t149 = extract<55:48>(v3756)
  t150 = extract<47:40>(v3756)
  t151 = extract<39:32>(v3756)
  t152 = extract<31:24>(v3756)
  t153 = extract<23:16>(v3756)
  t154 = extract<15:8>(v3756)
  t155 = extract<63:56>(v3883)
  t156 = extract<55:48>(v3883)
  t157 = extract<47:40>(v3883)
  t158 = extract<39:32>(v3883)
  t159 = extract<31:24>(v3883)
  t160 = extract<23:16>(v3883)
  t161 = extract<15:8>(v3883)
  t162 = extract<63:56>(v5315)
  t163 = extract<55:48>(v5315)
  t164 = extract<47:40>(v5315)
  t165 = extract<39:32>(v5315)
  t166 = extract<31:24>(v5315)
  t167 = extract<23:16>(v5315)
  t168 = extract<15:8>(v5315)
  t169 = extract<63:56>(v5330)
  t170 = extract<55:48>(v5330)
  t171 = extract<47:40>(v5330)
  t172 = extract<39:32>(v5330)
  t173 = extract<31:24>(v5330)
  t174 = extract<23:16>(v5330)
  t175 = extract<15:8>(v5330)
  t176 = extract<63:56>(v5343)
  t177 = extract<55:48>(v5343)
  t178 = extract<47:40>(v5343)
  t179 = extract<39:32>(v5343)
  t180 = extract<31:24>(v5343)
  t181 = extract<23:16>(v5343)
  t182 = extract<15:8>(v5343)
  t183 = extract<63:56>(v5356)
  t184 = extract<55:48>(v5356)
  t185 = extract<47:40>(v5356)
  t186 = extract<39:32>(v5356)
  t187 = extract<31:24>(v5356)
  t188 = extract<23:16>(v5356)
  t189 = extract<15:8>(v5356)
  t190 = extract<63:56>(v5369)
  t191 = extract<55:48>(v5369)
  t192 = extract<47:40>(v5369)
  t193 = extract<39:32>(v5369)
  t194 = extract<31:24>(v5369)
  t195 = extract<23:16>(v5369)
  t196 = extract<15:8>(v5369)
  t197 = extract<63:56>(v5382)
  t198 = extract<55:48>(v5382)
  t199 = extract<47:40>(v5382)
  t200 = extract<39:32>(v5382)
  t201 = extract<31:24>(v5382)
  t202 = extract<23:16>(v5382)
  t203 = extract<15:8>(v5382)
  t204 = extract<63:56>(v5395)
  t205 = extract<55:48>(v5395)
  t206 = extract<47:40>(v5395)
  t207 = extract<39:32>(v5395)
  t208 = extract<31:24>(v5395)
  t209 = extract<23:16>(v5395)
  t210 = extract<15:8>(v5395)
  t211 = extract<63:56>(v5408)
  t212 = extract<55:48>(v5408)
  t213 = extract<47:40>(v5408)
  t214 = extract<39:32>(v5408)
  t215 = extract<31:24>(v5408)
  t216 = extract<23:16>(v5408)
  t217 = extract<15:8>(v5408)
  t218 = extract<63:56>(v4526)
  t219 = extract<55:48>(v4526)
  t220 = extract<47:40>(v4526)
  t221 = extract<39:32>(v4526)
  t222 = extract<31:24>(v4526)
  t223 = extract<23:16>(v4526)
  t224 = extract<15:8>(v4526)
  t225 = extract<63:56>(v6437)
  t226 = extract<55:48>(v6437)
  t227 = extract<47:40>(v6437)
  t228 = extract<39:32>(v6437)
  t229 = extract<31:24>(v6437)
  t230 = extract<23:16>(v6437)
  t231 = extract<15:8>(v6437)
  t232 = extract<63:56>(v6561)
  t233 = extract<55:48>(v6561)
  t234 = extract<47:40>(v6561)
  t235 = extract<39:32>(v6561)
  t236 = extract<31:24>(v6561)
  t237 = extract<23:16>(v6561)
  t238 = extract<15:8>(v6561)
  t239 = extract<63:56>(v6794)
  t240 = extract<55:48>(v6794)
  t241 = extract<47:40>(v6794)
  t242 = extract<39:32>(v6794)
  t243 = extract<31:24>(v6794)
  t244 = extract<23:16>(v6794)
  t245 = extract<15:8>(v6794)
  t246 = extract<63:56>(v7246)
  t247 = extract<55:48>(v7246)
  t248 = extract<47:40>(v7246)
  t249 = extract<39:32>(v7246)
  t250 = extract<31:24>(v7246)
  t251 = extract<23:16>(v7246)
  t252 = extract<15:8>(v7246)
  t253 = extract<63:56>(v7293)
  t254 = extract<55:48>(v7293)
  t255 = extract<47:40>(v7293)
  t256 = extract<39:32>(v7293)
  t257 = extract<31:24>(v7293)
  t258 = extract<23:16>(v7293)
  t259 = extract<15:8>(v7293)
  t260 = extract<63:56>(v7436)
  t261 = extract<55:48>(v7436)
  t262 = extract<47:40>(v7436)
  t263 = extract<39:32>(v7436)
  t264 = extract<31:24>(v7436)
  t265 = extract<23:16>(v7436)
  t266 = extract<15:8>(v7436)
  t267 = extract<63:56>(v7502)
  t268 = extract<55:48>(v7502)
  t269 = extract<47:40>(v7502)
  t270 = extract<39:32>(v7502)
  t271 = extract<31:24>(v7502)
  t272 = extract<23:16>(v7502)
  t273 = extract<15:8>(v7502)
  t274 = extract<63:56>(v7564)
  t275 = extract<55:48>(v7564)
  t276 = extract<47:40>(v7564)
  t277 = extract<39:32>(v7564)
  t278 = extract<31:24>(v7564)
  t279 = extract<23:16>(v7564)
  t280 = extract<15:8>(v7564)
  t281 = extract<63:56>(v7712)
  t282 = extract<55:48>(v7712)
  t283 = extract<47:40>(v7712)
  t284 = extract<39:32>(v7712)
  t285 = extract<31:24>(v7712)
  t286 = extract<23:16>(v7712)
  t287 = extract<15:8>(v7712)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141215673: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fa147d: mov rbp, rsp
    rbp = v2770;

    // 0x141fa1487: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141fa1493: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141fa149b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141fa14d1: mov r8, r15
    r8 = v2805;

    // 0x141fa14d4: xor r8, rdi
    r8 = v2838;

    // 0x141fa14db: mov rcx, r8
    rcx = v2849;

    // 0x141fa14e2: mov rax, r8
    rax = v2849;

    // 0x141fa1500: mov rdi, r15
    rdi = v2805;

    // 0x141fa1503: xor rdi, rdx
    rdi = v2897;

    // 0x141fa150a: mov rcx, rdi
    rcx = v2908;

    // 0x141fa1511: mov r8, rdi
    r8 = v2908;

    // 0x141fa153c: mov r8, r15
    r8 = v2805;

    // 0x141fa153f: xor r8, rdx
    r8 = v2964;

    // 0x141fa1546: mov rcx, r8
    rcx = v2975;

    // 0x141fa154d: mov r9, r8
    r9 = v2975;

    // 0x141fa1574: or rcx, rdi
    rcx = v2957;

    // 0x141fa1584: mov r8, r15
    r8 = v2805;

    // 0x141fa1587: xor r8, rdi
    r8 = v3058;

    // 0x141fa158e: mov rcx, r8
    rcx = v3069;

    // 0x141fa1595: mov r9, r8
    r9 = v3069;

    // 0x141fa15c7: imul r13, rcx
    r13 = v2878;

    // 0x141fa162b: mov r9, r15
    r9 = v2805;

    // 0x141fa162e: xor r9, rdi
    r9 = v3248;

    // 0x141fa1635: mov rcx, r9
    rcx = v3259;

    // 0x141fa163c: mov rdx, r9
    rdx = v3259;

    // 0x141fa1650: mov rax, r15
    rax = v2805;

    // 0x141fa1653: xor rax, r11
    rax = v3288;

    // 0x141fa165a: mov rcx, rax
    rcx = v3299;

    // 0x141fa1661: mov rbx, rax
    rbx = v3299;

    // 0x141fa1693: mov r9, r15
    r9 = v2805;

    // 0x141fa1696: xor r9, rdx
    r9 = v3366;

    // 0x141fa169d: mov rcx, r9
    rcx = v3377;

    // 0x141fa16a4: mov r11, r9
    r11 = v3377;

    // 0x141fa16cb: or rcx, rdi
    rcx = v3359;

    // 0x141fa16df: mov r9, r15
    r9 = v2805;

    // 0x141fa16e2: xor r9, rdi
    r9 = v3471;

    // 0x141fa16e9: mov rcx, r9
    rcx = v3482;

    // 0x141fa16f0: mov r11, r9
    r11 = v3482;

    // 0x141fa1722: imul r10, rcx
    r10 = v3240;

    // 0x141fa1726: mov r9, rcx
    r9 = v3553;

    // 0x141fa1740: mov r8, qword ptr [rbp - 0x20]
    r8 = v3199;

    // 0x141fa1744: imul rcx, r8
    rcx = v3603;

    // 0x141fa175b: mov rdi, rsi
    rdi = v3634;

    // 0x141fa1789: imul rsi, rdi
    rsi = v3676;

    // 0x141fa17a8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141fa17b7: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141fa17c6: sub rcx, rdx
    rcx = t1;

    // 0x141fa17c9: sub rcx, rax
    rcx = t2;

    // 0x141fa17d6: add rdx, rcx
    rdx = t3;

    // 0x141fa17fa: imul rdx, r9
    rdx = v3787;

    // 0x141fa17fe: add rcx, rdx
    rcx = t4;

    // 0x141fa1801: mov rsi, rcx
    rsi = v3837;

    // 0x141fa1810: mov rdx, r15
    rdx = v2805;

    // 0x141fa181d: imul rsi, r8
    rsi = v3845;

    // 0x141fa182c: mov r13, rcx
    r13 = v3898;

    // 0x141fa183e: add r13, rax
    r13 = v3911;

    // 0x141fa1848: mov r10, rdx
    r10 = v3934;

    // 0x141fa184f: add r10, r13
    r10 = v3926;

    // 0x141fa188e: mov rdi, r10
    rdi = v3947;

    // 0x141fa18e1: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x141fa18e8: mov r11, rax
    r11 = v4159;

    // 0x141fa190d: mov rdx, rsi
    rdx = v3964;

    // 0x141fa19a4: mov rcx, qword ptr [rbp - 8]
    rcx = v3797;

    // 0x141fa19af: add rcx, qword ptr [rbp - 0x70]
    rcx = t5;

    // 0x141fa19b3: sub rax, rcx
    rax = t6;

    // 0x141fa19b6: mov rdx, rcx
    rdx = v4484;

    // 0x141fa19c3: add rcx, rax
    rcx = t7;

    // 0x141fa19d0: add r10, rdx
    r10 = t8;

    // 0x141fa19d3: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4504;

    // 0x141fa19d8: add r10, rcx
    r10 = t9;

    // 0x141fa19e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x141fa19ec: mov rdx, r8
    rdx = v4536;

    // 0x141fa19ef: xor rdx, rax
    rdx = v4534;

    // 0x141fa19f6: mov rcx, rdx
    rcx = v4547;

    // 0x141fa19fd: mov rsi, rdx
    rsi = v4547;

    // 0x141fa1a0a: mov r9, rsi
    r9 = v4576;

    // 0x141fa1a17: mov rdi, r8
    rdi = v4536;

    // 0x141fa1a1a: mov r11, r8
    r11 = v4536;

    // 0x141fa1a1d: xor rdi, rsi
    rdi = v4585;

    // 0x141fa1a24: mov rcx, rdi
    rcx = v4598;

    // 0x141fa1a2b: mov rdx, rdi
    rdx = v4598;

    // 0x141fa1a4a: mov rsi, r8
    rsi = v4536;

    // 0x141fa1a4d: xor rsi, rax
    rsi = v4642;

    // 0x141fa1a54: mov rcx, rsi
    rcx = v4653;

    // 0x141fa1a5b: mov r8, rsi
    r8 = v4653;

    // 0x141fa1a86: mov rsi, r11
    rsi = v4589;

    // 0x141fa1a89: xor rsi, rax
    rsi = v4709;

    // 0x141fa1a90: mov rcx, rsi
    rcx = v4720;

    // 0x141fa1a97: mov r8, rsi
    r8 = v4720;

    // 0x141fa1adf: mov r8, r11
    r8 = v4589;

    // 0x141fa1ae2: xor r8, rdi
    r8 = v4820;

    // 0x141fa1ae9: mov rcx, r8
    rcx = v4831;

    // 0x141fa1af0: mov r9, r8
    r9 = v4831;

    // 0x141fa1af7: shr r9, cl
    r9 = v4846;

    // 0x141fa1b1b: mov rdi, rcx
    rdi = v4892;

    // 0x141fa1b2c: mov rsi, r11
    rsi = v4589;

    // 0x141fa1b2f: xor rsi, rdx
    rsi = v4912;

    // 0x141fa1b36: mov rcx, rsi
    rcx = v4923;

    // 0x141fa1b3d: mov r8, rsi
    r8 = v4923;

    // 0x141fa1b5a: mov rcx, r8
    rcx = v4963;

    // 0x141fa1b5d: sub rcx, rax
    rcx = v4985;

    // 0x141fa1b6d: imul r13, qword ptr [rbp - 0x98]
    r13 = v4997;

    // 0x141fa1b7f: mov rdi, r11
    rdi = v4589;

    // 0x141fa1b82: xor rdi, rsi
    rdi = v5009;

    // 0x141fa1b89: mov rcx, rdi
    rcx = v5020;

    // 0x141fa1b90: mov rdx, rdi
    rdx = v5020;

    // 0x141fa1b9a: add r13, rax
    r13 = v5005;

    // 0x141fa1bae: mov rdi, r11
    rdi = v4589;

    // 0x141fa1bb1: mov r12, r11
    r12 = v4589;

    // 0x141fa1bb4: xor rdi, rsi
    rdi = v5068;

    // 0x141fa1bbb: mov rcx, rdi
    rcx = v5081;

    // 0x141fa1bc2: mov rax, rdi
    rax = v5081;

    // 0x141fa1bed: mov rdi, r11
    rdi = v4589;

    // 0x141fa1bf0: xor rdi, rdx
    rdi = v5137;

    // 0x141fa1bf7: mov rcx, rdi
    rcx = v5148;

    // 0x141fa1bfe: mov r8, rdi
    r8 = v5148;

    // 0x141fa1c1f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2807;

    // 0x141fa1c26: mov r15, qword ptr [rbp - 0x20]
    r15 = v3199;

    // 0x141fa1c41: imul r14, rcx
    r14 = v5228;

    // 0x141fa1c5c: xor r11, rdi
    r11 = v5260;

    // 0x141fa1c63: mov rcx, r11
    rcx = v5269;

    // 0x141fa1c6a: mov rsi, r11
    rsi = v5269;

    // 0x141fa1c74: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x141fa1c7b: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x141fa1c82: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x141fa1c86: mov r9, qword ptr [rcx + 0x30]
    r9 = v2050;

    // 0x141fa1c92: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x141fa1c9d: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x141fa1ca8: mov r9, qword ptr [rcx + 0xf8]
    r9 = v2053;

    // 0x141fa1cb6: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x141fa1cc4: mov r9, qword ptr [rcx + 0x150]
    r9 = v2403;

    // 0x141fa1cd2: mov r9, qword ptr [rcx + 0x158]
    r9 = v2059;

    // 0x141fa1ce0: mov r9, qword ptr [rcx + 0x170]
    r9 = v2049;

    // 0x141fa1cf8: mov r9, qword ptr [rbp - 0x10]
    r9 = v3704;

    // 0x141fa1d0a: mov r9, r15
    r9 = v5206;

    // 0x141fa1d2c: mov r10, rcx
    r10 = v5492;

    // 0x141fa1d39: mov rsi, r12
    rsi = v5072;

    // 0x141fa1d3c: xor rsi, rdx
    rsi = v5496;

    // 0x141fa1d43: mov rcx, rsi
    rcx = v5507;

    // 0x141fa1d4a: mov r11, rsi
    r11 = v5507;

    // 0x141fa1d51: shr r11, cl
    r11 = v5522;

    // 0x141fa1d70: mov rax, r11
    rax = v5567;

    // 0x141fa1d83: mov rdi, r12
    rdi = v5072;

    // 0x141fa1d86: xor rdi, rdx
    rdi = v5603;

    // 0x141fa1d8d: mov rcx, rdi
    rcx = v5614;

    // 0x141fa1d94: mov r11, rdi
    r11 = v5614;

    // 0x141fa1dab: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3553;

    // 0x141fa1dc9: mov rax, r11
    rax = v5684;

    // 0x141fa1dd2: sub rax, rsi
    rax = v5716;

    // 0x141fa1de2: imul rdx, rcx
    rdx = v5734;

    // 0x141fa1de6: lea rax, [r14 + rsi]
    rax = v5236;

    // 0x141fa1dfe: mov r12, rbx
    r12 = v5328;

    // 0x141fa1e08: mov rcx, r12
    rcx = v5786;

    // 0x141fa1e0f: mov rdi, r12
    rdi = v5786;

    // 0x141fa1e37: mov r12, rbx
    r12 = v5328;

    // 0x141fa1e41: mov rcx, r12
    rcx = v5847;

    // 0x141fa1e48: mov rax, r12
    rax = v5847;

    // 0x141fa1e66: mov r9, rbx
    r9 = v5328;

    // 0x141fa1e70: mov rcx, r9
    rcx = v5905;

    // 0x141fa1e77: mov r12, r9
    r12 = v5905;

    // 0x141fa1eb2: mov r11, rbx
    r11 = v5328;

    // 0x141fa1ebc: mov rcx, r11
    rcx = v5988;

    // 0x141fa1ec3: mov r12, r11
    r12 = v5988;

    // 0x141fa1ee4: mov r10, qword ptr [rbp - 0x28]
    r10 = v3634;

    // 0x141fa1eeb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2807;

    // 0x141fa1efd: imul r15, r9
    r15 = v5817;

    // 0x141fa1f18: mov r10, rbx
    r10 = v5328;

    // 0x141fa1f22: mov rcx, r10
    rcx = v6108;

    // 0x141fa1f29: mov r9, r10
    r9 = v6108;

    // 0x141fa1f43: sub r9, rsi
    r9 = v6163;

    // 0x141fa1f78: add rcx, rax
    rcx = v6239;

    // 0x141fa1f7f: mov rax, qword ptr [rbp - 0x40]
    rax = v5343;

    // 0x141fa1f83: sub r8, rax
    r8 = t10;

    // 0x141fa1f86: mov rcx, qword ptr [rbp - 8]
    rcx = v4892;

    // 0x141fa1f8a: mov r13, qword ptr [rbp - 0x98]
    r13 = v3130;

    // 0x141fa1f91: or rcx, r13
    rcx = v6282;

    // 0x141fa1f98: imul rcx, r8
    rcx = v6272;

    // 0x141fa1fa6: mov r9, r12
    r9 = v6048;

    // 0x141fa1fac: add rax, rcx
    rax = t11;

    // 0x141fa1faf: sub rdx, rax
    rdx = t12;

    // 0x141fa1fbc: add rdi, rdx
    rdi = t13;

    // 0x141fa1fbf: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5208;

    // 0x141fa1fc6: imul rdi, r14
    rdi = v6335;

    // 0x141fa1fca: add rcx, rdi
    rcx = t14;

    // 0x141fa1fcd: sub r8, rcx
    r8 = t15;

    // 0x141fa1fd0: mov rcx, rbx
    rcx = v5328;

    // 0x141fa1fd3: sub rcx, rax
    rcx = t16;

    // 0x141fa1fd6: sub rcx, rdi
    rcx = t17;

    // 0x141fa1fd9: add rdi, rax
    rdi = t18;

    // 0x141fa1fdc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5655;

    // 0x141fa1fe0: or rdx, qword ptr [rbp - 0x10]
    rdx = v6391;

    // 0x141fa1fe4: imul r8, rdx
    r8 = v6357;

    // 0x141fa1fe8: mov r12, rdx
    r12 = v6393;

    // 0x141fa1feb: sub rcx, r8
    rcx = t19;

    // 0x141fa1fee: add rdi, r8
    rdi = t20;

    // 0x141fa1ff1: mov r10, r11
    r10 = v6090;

    // 0x141fa1ff4: mov r15, qword ptr [rbp - 0x20]
    r15 = v6057;

    // 0x141fa1ff8: or r10, r15
    r10 = v6424;

    // 0x141fa1ffb: imul rcx, r10
    rcx = v6406;

    // 0x141fa1fff: add rdi, rcx
    rdi = t21;

    // 0x141fa2017: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5315;

    // 0x141fa201b: mov rax, rsi
    rax = v6468;

    // 0x141fa201e: and rax, r8
    rax = t22;

    // 0x141fa2028: or rax, rdx
    rax = t23;

    // 0x141fa202b: sub rsi, rax
    rsi = t24;

    // 0x141fa2034: mov r8, qword ptr [rbp - 0x80]
    r8 = v3169;

    // 0x141fa2038: or rcx, r8
    rcx = v6516;

    // 0x141fa203b: or rcx, r15
    rcx = v6424;

    // 0x141fa203e: or rcx, r11
    rcx = v6525;

    // 0x141fa2041: or rcx, r12
    rcx = v6532;

    // 0x141fa204b: imul rcx, rsi
    rcx = v6499;

    // 0x141fa204f: add rcx, rax
    rcx = t25;

    // 0x141fa2062: mov r9, rdx
    r9 = v6571;

    // 0x141fa2076: mov rax, qword ptr [rbp - 0xc0]
    rax = v5474;

    // 0x141fa2087: mov rsi, r8
    rsi = v6516;

    // 0x141fa208d: mov r8, qword ptr [rbp - 0x60]
    r8 = v3531;

    // 0x141fa2091: or r8, qword ptr [rbp - 0x68]
    r8 = v3451;

    // 0x141fa2095: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x141fa209c: mov rax, qword ptr [rbp - 0x28]
    rax = v6251;

    // 0x141fa20ab: mov rdi, r8
    rdi = v6638;

    // 0x141fa20bc: or rax, r10
    rax = v6426;

    // 0x141fa20bf: mov r8, r10
    r8 = v6426;

    // 0x141fa20c2: imul rax, rdx
    rax = v6601;

    // 0x141fa20da: or r15, r14
    r15 = v6424;

    // 0x141fa20e0: or r15, r11
    r15 = v6746;

    // 0x141fa20e3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2805;

    // 0x141fa20ea: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5330;

    // 0x141fa20f1: sub rdx, rbx
    rdx = v6762;

    // 0x141fa20fb: imul rdx, r15
    rdx = v6764;

    // 0x141fa20ff: add rdx, rbx
    rdx = v6790;

    // 0x141fa2110: mov rax, qword ptr [rbp - 0x18]
    rax = v5300;

    // 0x141fa212c: mov r9, r13
    r9 = v6282;

    // 0x141fa212f: imul rcx, r13
    rcx = v6825;

    // 0x141fa2152: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5538;

    // 0x141fa215a: sub rax, r15
    rax = v6897;

    // 0x141fa216a: mov r12, rcx
    r12 = v6921;

    // 0x141fa217e: mov r13, qword ptr [rbp - 0x108]
    r13 = v3756;

    // 0x141fa2185: sub r10, r13
    r10 = t26;

    // 0x141fa21a5: add rax, r11
    rax = v6959;

    // 0x141fa21a8: imul rax, r9
    rax = v6961;

    // 0x141fa21c0: imul rax, r14
    rax = v6994;

    // 0x141fa21e0: sub rcx, r13
    rcx = t26;

    // 0x141fa21e3: sub rcx, r10
    rcx = v7050;

    // 0x141fa21e6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5655;

    // 0x141fa21ea: imul rcx, rsi
    rcx = v7058;

    // 0x141fa21ee: imul r12, rsi
    r12 = v6929;

    // 0x141fa21f6: sub r11, rax
    r11 = v7017;

    // 0x141fa2206: imul r12, rsi
    r12 = v7097;

    // 0x141fa222a: sub rax, rbx
    rax = v7121;

    // 0x141fa222d: add rax, qword ptr [rbp - 0x78]
    rax = v4456;

    // 0x141fa2231: add rdx, rbx
    rdx = v6760;

    // 0x141fa2234: imul rax, r8
    rax = v7133;

    // 0x141fa2238: add rax, rdx
    rax = v7149;

    // 0x141fa223b: mov r9, rdi
    r9 = v6675;

    // 0x141fa2245: mov rax, rbx
    rax = v6760;

    // 0x141fa2248: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5356;

    // 0x141fa224f: sub rax, rsi
    rax = t27;

    // 0x141fa2252: mov rdi, r14
    rdi = v6343;

    // 0x141fa2255: imul rax, r14
    rax = v7178;

    // 0x141fa2259: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5369;

    // 0x141fa2260: mov rdx, rbx
    rdx = v7192;

    // 0x141fa2263: sub rdx, rsi
    rdx = t28;

    // 0x141fa2266: sub rdx, rax
    rdx = t29;

    // 0x141fa2269: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6404;

    // 0x141fa2270: imul rdx, r14
    rdx = v7204;

    // 0x141fa2274: add rdx, rax
    rdx = t30;

    // 0x141fa2277: add rsi, rdx
    rsi = t31;

    // 0x141fa227a: neg rdx
    rdx = t32;

    // 0x141fa227d: imul rdx, r8
    rdx = v7234;

    // 0x141fa2281: add rdx, rsi
    rdx = t33;

    // 0x141fa228b: add rcx, r10
    rcx = v7068;

    // 0x141fa228e: add r13, rcx
    r13 = t34;

    // 0x141fa2291: neg rcx
    rcx = t35;

    // 0x141fa2294: imul rcx, r8
    rcx = v7281;

    // 0x141fa2298: add rcx, r13
    rcx = t36;

    // 0x141fa22a2: mov r13, r9
    r13 = v7161;

    // 0x141fa22af: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x141fa22b9: sub rbx, rax
    rbx = t37;

    // 0x141fa22c6: add rcx, rbx
    rcx = t38;

    // 0x141fa22c9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3130;

    // 0x141fa22d3: imul rdx, rcx
    rdx = v7335;

    // 0x141fa22d7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6571;

    // 0x141fa22de: sub rsi, rdx
    rsi = t39;

    // 0x141fa22e1: mov r10, rsi
    r10 = v7366;

    // 0x141fa22ee: add rsi, r10
    rsi = t40;

    // 0x141fa22f1: sub rcx, rdx
    rcx = t41;

    // 0x141fa22f4: add rdx, rax
    rdx = t42;

    // 0x141fa22f7: imul rsi, r14
    rsi = v7378;

    // 0x141fa22fb: sub rcx, rsi
    rcx = t43;

    // 0x141fa22fe: add rdx, rsi
    rdx = t44;

    // 0x141fa230b: add rax, rdx
    rax = t45;

    // 0x141fa230e: imul rcx, r8
    rcx = v7406;

    // 0x141fa2312: add rax, rcx
    rax = t46;

    // 0x141fa2326: mov rsi, r9
    rsi = v7316;

    // 0x141fa232c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5382;

    // 0x141fa2333: sub rdx, rax
    rdx = t47;

    // 0x141fa2340: add rcx, rdx
    rcx = t48;

    // 0x141fa2350: mov r9, qword ptr [rbp - 0x20]
    r9 = v6772;

    // 0x141fa2354: imul rcx, r9
    rcx = v7478;

    // 0x141fa2358: add rdx, rcx
    rdx = t49;

    // 0x141fa236f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5395;

    // 0x141fa2376: sub rdx, rax
    rdx = t50;

    // 0x141fa2383: add rcx, rdx
    rcx = t51;

    // 0x141fa2386: imul rcx, r9
    rcx = v7542;

    // 0x141fa2397: add rdx, rcx
    rdx = t52;

    // 0x141fa23ae: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5408;

    // 0x141fa23b5: mov rcx, rsi
    rcx = v7592;

    // 0x141fa23bf: and rsi, rdx
    rsi = t53;

    // 0x141fa23c2: sub rcx, rax
    rcx = t54;

    // 0x141fa23cf: add rcx, rdx
    rcx = t55;

    // 0x141fa23d2: mov r9, qword ptr [rbp - 0x40]
    r9 = v6479;

    // 0x141fa23d9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6284;

    // 0x141fa23dd: imul rdx, rcx
    rdx = v7615;

    // 0x141fa23e1: add rax, rdx
    rax = t56;

    // 0x141fa23e4: sub rsi, rax
    rsi = t57;

    // 0x141fa23e7: add r9, rsi
    r9 = t58;

    // 0x141fa23ea: imul r9, rdi
    r9 = v7655;

    // 0x141fa23ee: sub rcx, rdx
    rcx = t59;

    // 0x141fa23f4: sub rcx, r9
    rcx = t60;

    // 0x141fa23f7: imul rcx, r14
    rcx = v7682;

    // 0x141fa23fb: add r9, rax
    r9 = t61;

    // 0x141fa2408: add rax, r9
    rax = t62;

    // 0x141fa240b: add rax, rcx
    rax = t63;

    // 0x141fa2415: add r15, qword ptr [rbp - 0x68]
    r15 = v6845;

    // 0x141fa2431: mov rax, qword ptr [rbp - 0x80]
    rax = v6862;

    // 0x141fa245f: imul rcx, r8
    rcx = v7805;

    // 0x141fa2463: add rax, qword ptr [rbp - 0xa8]
    rax = v3743;

    // 0x141fa2472: add rax, qword ptr [rbp - 0x10]
    rax = v7833;

    // 0x141fa248d: mov r12, r13
    r12 = v7312;

    // 0x141fa2497: pop rbp
    rbp = v2057;

    // 0x14043c070: mov rsp, r12
    rsp = v7883;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6437;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6561;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6720;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6794;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7153;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7246;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7293;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7436;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7502;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7564;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7712;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043c080: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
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
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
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
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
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

    // 0x14043f831: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141215684: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141215695: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fa147c: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fa148f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x141fa1561: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2893;

    // 0x141fa15b3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa15c0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3130;

    // 0x141fa15d7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6dec3a7965bde26f;

    // 0x141fa15dd: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3169;

    // 0x141fa15ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6dec3a7965bde270;

    // 0x141fa15f3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3199;

    // 0x141fa16b8: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3346;

    // 0x141fa16ce: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3451;

    // 0x141fa1711: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3531;

    // 0x141fa1729: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3553;

    // 0x141fa1754: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x7a1eaee531a34a6;

    // 0x141fa175e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3634;

    // 0x141fa1790: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3704;

    // 0x141fa179e: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0xfd;
    *(uint8_t*)0x7fff001feda6 = 0x5;
    *(uint8_t*)0x7fff001feda5 = 0x11;
    *(uint8_t*)0x7fff001feda4 = 0x30;
    *(uint8_t*)0x7fff001feda3 = 0xc9;
    *(uint8_t*)0x7fff001feda2 = 0x7b;
    *(uint8_t*)0x7fff001feda1 = 0x12;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x141fa17b0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3743;

    // 0x141fa17bf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t148;
    *(uint8_t*)0x7fff001fed2e = t149;
    *(uint8_t*)0x7fff001fed2d = t150;
    *(uint8_t*)0x7fff001fed2c = t151;
    *(uint8_t*)0x7fff001fed2b = t152;
    *(uint8_t*)0x7fff001fed2a = t153;
    *(uint8_t*)0x7fff001fed29 = t154;
    *(uint64_t*)0x7fff001fed28 = v3756;

    // 0x141fa17e6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3797;

    // 0x141fa1809: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141fa1821: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t155;
    *(uint8_t*)0x7fff001fedc6 = t156;
    *(uint8_t*)0x7fff001fedc5 = t157;
    *(uint8_t*)0x7fff001fedc4 = t158;
    *(uint8_t*)0x7fff001fedc3 = t159;
    *(uint8_t*)0x7fff001fedc2 = t160;
    *(uint8_t*)0x7fff001fedc1 = t161;
    *(uint64_t*)0x7fff001fedc0 = v3883;

    // 0x141fa183a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3911;

    // 0x141fa18a3: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa18aa: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141fa18b4: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa1917: cmp qword ptr [rbp - 0x78], r13
    *(bytes<0>*)<sym> = v3911;

    // 0x141fa191f: cmp rsi, r13
    *(bytes<0>*)<sym> = v3964;

    // 0x141fa1933: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa193c: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa1965: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa1974: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa19a0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xb4;
    *(uint8_t*)0x7fff001fedbe = 0x73;
    *(uint8_t*)0x7fff001fedbd = 0xee;
    *(uint8_t*)0x7fff001fedbc = 0x7a;
    *(uint8_t*)0x7fff001fedbb = 0xc7;
    *(uint8_t*)0x7fff001fedba = 0xc8;
    *(uint8_t*)0x7fff001fedb9 = 0xba;
    *(uint64_t*)0x7fff001fedb8 = v4456;

    // 0x141fa1abb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x96;
    *(uint8_t*)0x7fff001fedc6 = 0x1c;
    *(uint8_t*)0x7fff001fedc5 = 0x90;
    *(uint8_t*)0x7fff001fedc4 = 0x14;
    *(uint8_t*)0x7fff001fedc3 = 0x1d;
    *(uint8_t*)0x7fff001fedc2 = 0x38;
    *(uint8_t*)0x7fff001fedc1 = 0x7d;
    *(uint64_t*)0x7fff001fedc0 = v4776;

    // 0x141fa1b0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc3a5d1b8c842b8f5;

    // 0x141fa1b1e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4892;

    // 0x141fa1b52: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4963;

    // 0x141fa1c2d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5208;

    // 0x141fa1c48: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xdd;
    *(uint8_t*)0x7fff001fed6e = 0xf3;
    *(uint8_t*)0x7fff001fed6d = 0xc7;
    *(uint8_t*)0x7fff001fed6c = 0xaf;
    *(uint8_t*)0x7fff001fed6b = 0xfe;
    *(uint8_t*)0x7fff001fed6a = 0x6f;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v5240;

    // 0x141fa1c7e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5300;

    // 0x141fa1c8a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t162;
    *(uint8_t*)0x7fff001fedfe = t163;
    *(uint8_t*)0x7fff001fedfd = t164;
    *(uint8_t*)0x7fff001fedfc = t165;
    *(uint8_t*)0x7fff001fedfb = t166;
    *(uint8_t*)0x7fff001fedfa = t167;
    *(uint8_t*)0x7fff001fedf9 = t168;
    *(uint64_t*)0x7fff001fedf8 = v5315;

    // 0x141fa1c96: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t169;
    *(uint8_t*)0x7fff001fed66 = t170;
    *(uint8_t*)0x7fff001fed65 = t171;
    *(uint8_t*)0x7fff001fed64 = t172;
    *(uint8_t*)0x7fff001fed63 = t173;
    *(uint8_t*)0x7fff001fed62 = t174;
    *(uint8_t*)0x7fff001fed61 = t175;
    *(uint64_t*)0x7fff001fed60 = v5330;

    // 0x141fa1ca4: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t176;
    *(uint8_t*)0x7fff001fedf6 = t177;
    *(uint8_t*)0x7fff001fedf5 = t178;
    *(uint8_t*)0x7fff001fedf4 = t179;
    *(uint8_t*)0x7fff001fedf3 = t180;
    *(uint8_t*)0x7fff001fedf2 = t181;
    *(uint8_t*)0x7fff001fedf1 = t182;
    *(uint64_t*)0x7fff001fedf0 = v5343;

    // 0x141fa1caf: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t183;
    *(uint8_t*)0x7fff001fed56 = t184;
    *(uint8_t*)0x7fff001fed55 = t185;
    *(uint8_t*)0x7fff001fed54 = t186;
    *(uint8_t*)0x7fff001fed53 = t187;
    *(uint8_t*)0x7fff001fed52 = t188;
    *(uint8_t*)0x7fff001fed51 = t189;
    *(uint64_t*)0x7fff001fed50 = v5356;

    // 0x141fa1cbd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t190;
    *(uint8_t*)0x7fff001fed4e = t191;
    *(uint8_t*)0x7fff001fed4d = t192;
    *(uint8_t*)0x7fff001fed4c = t193;
    *(uint8_t*)0x7fff001fed4b = t194;
    *(uint8_t*)0x7fff001fed4a = t195;
    *(uint8_t*)0x7fff001fed49 = t196;
    *(uint64_t*)0x7fff001fed48 = v5369;

    // 0x141fa1ccb: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t197;
    *(uint8_t*)0x7fff001fed46 = t198;
    *(uint8_t*)0x7fff001fed45 = t199;
    *(uint8_t*)0x7fff001fed44 = t200;
    *(uint8_t*)0x7fff001fed43 = t201;
    *(uint8_t*)0x7fff001fed42 = t202;
    *(uint8_t*)0x7fff001fed41 = t203;
    *(uint64_t*)0x7fff001fed40 = v5382;

    // 0x141fa1cd9: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t204;
    *(uint8_t*)0x7fff001fed3e = t205;
    *(uint8_t*)0x7fff001fed3d = t206;
    *(uint8_t*)0x7fff001fed3c = t207;
    *(uint8_t*)0x7fff001fed3b = t208;
    *(uint8_t*)0x7fff001fed3a = t209;
    *(uint8_t*)0x7fff001fed39 = t210;
    *(uint64_t*)0x7fff001fed38 = v5395;

    // 0x141fa1ce7: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t211;
    *(uint8_t*)0x7fff001fed36 = t212;
    *(uint8_t*)0x7fff001fed35 = t213;
    *(uint8_t*)0x7fff001fed34 = t214;
    *(uint8_t*)0x7fff001fed33 = t215;
    *(uint8_t*)0x7fff001fed32 = t216;
    *(uint8_t*)0x7fff001fed31 = t217;
    *(uint64_t*)0x7fff001fed30 = v5408;

    // 0x141fa1cfc: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = t218;
    *(uint8_t*)0x7fff001ff00e = t219;
    *(uint8_t*)0x7fff001ff00d = t220;
    *(uint8_t*)0x7fff001ff00c = t221;
    *(uint8_t*)0x7fff001ff00b = t222;
    *(uint8_t*)0x7fff001ff00a = t223;
    *(uint8_t*)0x7fff001ff009 = t224;
    *(uint64_t*)0x7fff001ff008 = v4526;

    // 0x141fa1d22: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xa;
    *(uint8_t*)0x7fff001fed76 = 0xd9;
    *(uint8_t*)0x7fff001fed75 = 0x83;
    *(uint8_t*)0x7fff001fed74 = 0x20;
    *(uint8_t*)0x7fff001fed73 = 0xfb;
    *(uint8_t*)0x7fff001fed72 = 0x27;
    *(uint8_t*)0x7fff001fed71 = 0xdd;
    *(uint64_t*)0x7fff001fed70 = v5474;

    // 0x141fa1d5b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5538;

    // 0x141fa1d69: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xb2;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x6a;
    *(uint8_t*)0x7fff001fed5c = 0xa1;
    *(uint8_t*)0x7fff001fed5b = 0x42;
    *(uint8_t*)0x7fff001fed5a = 0xf9;
    *(uint8_t*)0x7fff001fed59 = 0xb;
    *(uint64_t*)0x7fff001fed58 = v5567;

    // 0x141fa1db2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5655;

    // 0x141fa1dc1: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xfb;
    *(uint8_t*)0x7fff001fede6 = 0xda;
    *(uint8_t*)0x7fff001fede5 = 0xb1;
    *(uint8_t*)0x7fff001fede4 = 0x4f;
    *(uint8_t*)0x7fff001fede3 = 0xa9;
    *(uint8_t*)0x7fff001fede2 = 0x80;
    *(uint8_t*)0x7fff001fede1 = 0xf9;
    *(uint64_t*)0x7fff001fede0 = v5684;

    // 0x141fa1dea: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5746;

    // 0x141fa1ef9: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6057;

    // 0x141fa1f7b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x8b;
    *(uint8_t*)0x7fff001fee0e = 0x75;
    *(uint8_t*)0x7fff001fee0d = 0x87;
    *(uint8_t*)0x7fff001fee0c = 0xda;
    *(uint8_t*)0x7fff001fee0b = 0x44;
    *(uint8_t*)0x7fff001fee0a = 0x7d;
    *(uint8_t*)0x7fff001fee09 = 0x5c;
    *(uint64_t*)0x7fff001fee08 = v6251;

    // 0x141fa1f94: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6284;

    // 0x141fa2024: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6479;

    // 0x141fa2044: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6404;

    // 0x141fa2065: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x78;
    *(uint8_t*)0x7fff001fedfe = 0xae;
    *(uint8_t*)0x7fff001fedfd = 0x8e;
    *(uint8_t*)0x7fff001fedfc = 0x73;
    *(uint8_t*)0x7fff001fedfb = 0xc9;
    *(uint8_t*)0x7fff001fedfa = 0x54;
    *(uint8_t*)0x7fff001fedf9 = 0x3f;
    *(uint64_t*)0x7fff001fedf8 = v6571;

    // 0x141fa20a0: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x75;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0xda;
    *(uint8_t*)0x7fff001fee43 = 0x44;
    *(uint8_t*)0x7fff001fee42 = 0x7d;
    *(uint8_t*)0x7fff001fee41 = 0x5c;
    *(uint64_t*)0x7fff001fee40 = v6640;

    // 0x141fa20a3: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
    *(uint64_t*)0x7fff001fee48 = v6437;

    // 0x141fa20a7: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
    *(uint64_t*)0x7fff001fee70 = v6561;

    // 0x141fa20d6: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6720;

    // 0x141fa20f7: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6772;

    // 0x141fa2102: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
    *(uint64_t*)0x7fff001fee90 = v6794;

    // 0x141fa2133: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x44;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xb;
    *(uint8_t*)0x7fff001fedcc = 0x45;
    *(uint8_t*)0x7fff001fedcb = 0x59;
    *(uint8_t*)0x7fff001fedca = 0xd4;
    *(uint8_t*)0x7fff001fedc9 = 0x32;
    *(uint64_t*)0x7fff001fedc8 = v6845;

    // 0x141fa2144: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x16;
    *(uint8_t*)0x7fff001fedb6 = 0x9;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0x60;
    *(uint8_t*)0x7fff001fedb3 = 0x58;
    *(uint8_t*)0x7fff001fedb2 = 0xc2;
    *(uint8_t*)0x7fff001fedb1 = 0x27;
    *(uint64_t*)0x7fff001fedb0 = v6862;

    // 0x141fa21ac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xab;
    *(uint8_t*)0x7fff001fee1e = 0x8d;
    *(uint8_t*)0x7fff001fee1d = 0x87;
    *(uint8_t*)0x7fff001fee1c = 0x30;
    *(uint8_t*)0x7fff001fee1b = 0x47;
    *(uint8_t*)0x7fff001fee1a = 0x88;
    *(uint8_t*)0x7fff001fee19 = 0x90;
    *(uint64_t*)0x7fff001fee18 = v6969;

    // 0x141fa21c4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x2d;
    *(uint8_t*)0x7fff001fedd6 = 0x61;
    *(uint8_t*)0x7fff001fedd5 = 0xb3;
    *(uint8_t*)0x7fff001fedd4 = 0xb9;
    *(uint8_t*)0x7fff001fedd3 = 0x11;
    *(uint8_t*)0x7fff001fedd2 = 0x68;
    *(uint8_t*)0x7fff001fedd1 = 0xe1;
    *(uint64_t*)0x7fff001fedd0 = v7002;

    // 0x141fa21dc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7035;

    // 0x141fa21f2: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x5;
    *(uint8_t*)0x7fff001fedde = 0x4;
    *(uint8_t*)0x7fff001feddd = 0xe7;
    *(uint8_t*)0x7fff001feddc = 0xd3;
    *(uint8_t*)0x7fff001feddb = 0xfe;
    *(uint8_t*)0x7fff001fedda = 0x48;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v7072;

    // 0x141fa223e: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v7153;

    // 0x141fa2284: mov qword ptr [r9 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v7246;

    // 0x141fa229b: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
    *(uint64_t*)0x7fff001fef40 = v7293;

    // 0x141fa2315: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
    *(uint64_t*)0x7fff001fef60 = v7436;

    // 0x141fa235b: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v7502;

    // 0x141fa239a: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
    *(uint64_t*)0x7fff001fef98 = v7564;

    // 0x141fa240e: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
    *(uint64_t*)0x7fff001fefb0 = v7712;

    // 0x141fa242a: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0x55;
    *(uint8_t*)0x7fff001fefdd = 0xc;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x55;
    *(uint8_t*)0x7fff001fefd9 = 0x58;
    *(uint64_t*)0x7fff001fefd8 = v7749;

    // 0x141fa2439: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xac;
    *(uint8_t*)0x7fff001fefe6 = 0x26;
    *(uint8_t*)0x7fff001fefe5 = 0x8f;
    *(uint8_t*)0x7fff001fefe4 = 0x74;
    *(uint8_t*)0x7fff001fefe3 = 0x75;
    *(uint8_t*)0x7fff001fefe2 = 0xfa;
    *(uint8_t*)0x7fff001fefe1 = 0xa5;
    *(uint64_t*)0x7fff001fefe0 = v7770;

    // 0x14043c073: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x14043c078;

    // 0x14043c080: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x14043c084;

    // 0xb473ee7ac7c8d197: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x39;
```
