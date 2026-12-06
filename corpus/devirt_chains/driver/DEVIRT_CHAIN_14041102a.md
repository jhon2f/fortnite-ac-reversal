# Devirtualized pseudocode — chain driver_14041102a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041102a` |
| seed | `0x395386ce0e1aa88e` |
| insns_emulated | `4000` |
| expected_insns | `1091` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3b177c37d5ae2f76` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 7032 |
| stmts after lifting | 8039 |
| constant-only writes before fold | 7295 |
| constant-only writes after fold  | 7295 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 6516 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x3b177c37d5ae1938
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3b177c37d5ae2f78
```

## CSE common sub-expressions

```
    t1 = (v2812 - v2814)
    t2 = (v2899 + v2889)
    t3 = (v2914 + v2906)
    t4 = (v2924 + v2814)
    t5 = (v3001 - v2814)
    t6 = (v3003 - v2924)
    t7 = (v3065 + v2889)
    t8 = (v3072 - v2924)
    t9 = (v3098 + v3090)
   t10 = (v5969 - v5967)
   t11 = (v5994 * v5967)
   t12 = (v5996 - v5990)
   t13 = (v6012 + v5967)
   t14 = -(v6012)
   t15 = (v6022 - v5967)
   t16 = (v6087 * v6074)
   t17 = (v6089 + v6032)
   t18 = (v6032 + v6074)
   t19 = (v6138 + v2054)
   t20 = (v6236 + v2055)
   t21 = concat(extract<63:8>(v6240), v2745)
   t22 = zext<?>(v6261)
   t23 = concat(extract<63:8>(v6262), 0xf3)
   t24 = concat(extract<63:8>(v6240), 0xf3)
   t25 = zext<?>(v6278)
   t26 = concat(extract<63:8>(v6240), 0x0)
   t27 = concat(extract<63:8>(v6279), 0x3)
   t28 = zext<?>(v6305)
   t29 = concat(extract<63:8>(v6306), 0x0)
   t30 = (v6428 & 0xffffffffffffff00)
   t31 = (v6498 * v6439)
   t32 = (v6504 * v6439)
   t33 = (v6506 + v6349)
   t34 = (v6518 + v6500)
   t35 = (v6610 + v6142)
   t36 = (v6622 + v6630)
   t37 = (v6687 * v6689)
   t38 = (v6706 * v6702)
   t39 = (v6708 + v6691)
   t40 = (v6720 * v6689)
   t41 = (v6702 * v6685)
   t42 = (v6726 + v6722)
   t43 = (v6924 + v6240)
   t44 = (v6936 + v6946)
   t45 = (v7058 - v7060)
   t46 = (v7259 + v7060)
   t47 = (v7303 + v5969)
   t48 = (v7305 + v7299)
   t49 = (v7327 + v7321)
   t50 = (v7376 * v7372)
   t51 = (v7382 * v7372)
   t52 = (v7388 - v7370)
   t53 = (v7390 + v2814)
   t54 = (v7419 * v7370)
   t55 = (v7384 - v7415)
   t56 = (v7421 + v7425)
   t57 = (v7425 - v7370)
   t58 = (v7443 + v7408)
   t59 = (v7495 + v7487)
   t60 = (v7465 - v7370)
   t61 = (v7533 + v7525)
   t62 = (v7378 + v7370)
   t63 = (v7543 + v7415)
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
  t148 = extract<63:56>(v2814)
  t149 = extract<55:48>(v2814)
  t150 = extract<47:40>(v2814)
  t151 = extract<39:32>(v2814)
  t152 = extract<31:24>(v2814)
  t153 = extract<23:16>(v2814)
  t154 = extract<15:8>(v2814)
  t155 = extract<63:56>(v3023)
  t156 = extract<55:48>(v3023)
  t157 = extract<47:40>(v3023)
  t158 = extract<39:32>(v3023)
  t159 = extract<31:24>(v3023)
  t160 = extract<23:16>(v3023)
  t161 = extract<15:8>(v3023)
  t162 = extract<63:56>(v5969)
  t163 = extract<55:48>(v5969)
  t164 = extract<47:40>(v5969)
  t165 = extract<39:32>(v5969)
  t166 = extract<31:24>(v5969)
  t167 = extract<23:16>(v5969)
  t168 = extract<15:8>(v5969)
  t169 = extract<63:56>(v6074)
  t170 = extract<55:48>(v6074)
  t171 = extract<47:40>(v6074)
  t172 = extract<39:32>(v6074)
  t173 = extract<31:24>(v6074)
  t174 = extract<23:16>(v6074)
  t175 = extract<15:8>(v6074)
  t176 = extract<63:56>(v6174)
  t177 = extract<55:48>(v6174)
  t178 = extract<47:40>(v6174)
  t179 = extract<39:32>(v6174)
  t180 = extract<31:24>(v6174)
  t181 = extract<23:16>(v6174)
  t182 = extract<15:8>(v6174)
  t183 = extract<63:56>(v6195)
  t184 = extract<55:48>(v6195)
  t185 = extract<47:40>(v6195)
  t186 = extract<39:32>(v6195)
  t187 = extract<31:24>(v6195)
  t188 = extract<23:16>(v6195)
  t189 = extract<15:8>(v6195)
  t190 = extract<63:56>(v6240)
  t191 = extract<55:48>(v6240)
  t192 = extract<47:40>(v6240)
  t193 = extract<39:32>(v6240)
  t194 = extract<31:24>(v6240)
  t195 = extract<23:16>(v6240)
  t196 = extract<15:8>(v6240)
  t197 = extract<31:0>(v6259)
  t198 = extract<31:0>(v6271)
  t199 = extract<31:0>(v6281)
  t200 = extract<63:56>(v6366)
  t201 = extract<55:48>(v6366)
  t202 = extract<47:40>(v6366)
  t203 = extract<39:32>(v6366)
  t204 = extract<31:24>(v6366)
  t205 = extract<23:16>(v6366)
  t206 = extract<15:8>(v6366)
  t207 = extract<63:56>(v6349)
  t208 = extract<55:48>(v6349)
  t209 = extract<47:40>(v6349)
  t210 = extract<39:32>(v6349)
  t211 = extract<31:24>(v6349)
  t212 = extract<23:16>(v6349)
  t213 = extract<15:8>(v6349)
  t214 = extract<63:56>(v6634)
  t215 = extract<55:48>(v6634)
  t216 = extract<47:40>(v6634)
  t217 = extract<39:32>(v6634)
  t218 = extract<31:24>(v6634)
  t219 = extract<23:16>(v6634)
  t220 = extract<15:8>(v6634)
  t221 = extract<63:56>(v6744)
  t222 = extract<55:48>(v6744)
  t223 = extract<47:40>(v6744)
  t224 = extract<39:32>(v6744)
  t225 = extract<31:24>(v6744)
  t226 = extract<23:16>(v6744)
  t227 = extract<15:8>(v6744)
  t228 = extract<63:56>(v7114)
  t229 = extract<55:48>(v7114)
  t230 = extract<47:40>(v7114)
  t231 = extract<39:32>(v7114)
  t232 = extract<31:24>(v7114)
  t233 = extract<23:16>(v7114)
  t234 = extract<15:8>(v7114)
  t235 = extract<63:56>(v6522)
  t236 = extract<55:48>(v6522)
  t237 = extract<47:40>(v6522)
  t238 = extract<39:32>(v6522)
  t239 = extract<31:24>(v6522)
  t240 = extract<23:16>(v6522)
  t241 = extract<15:8>(v6522)
  t242 = extract<63:56>(v7151)
  t243 = extract<55:48>(v7151)
  t244 = extract<47:40>(v7151)
  t245 = extract<39:32>(v7151)
  t246 = extract<31:24>(v7151)
  t247 = extract<23:16>(v7151)
  t248 = extract<15:8>(v7151)
  t249 = extract<63:56>(v7164)
  t250 = extract<55:48>(v7164)
  t251 = extract<47:40>(v7164)
  t252 = extract<39:32>(v7164)
  t253 = extract<31:24>(v7164)
  t254 = extract<23:16>(v7164)
  t255 = extract<15:8>(v7164)
  t256 = extract<63:56>(v7177)
  t257 = extract<55:48>(v7177)
  t258 = extract<47:40>(v7177)
  t259 = extract<39:32>(v7177)
  t260 = extract<31:24>(v7177)
  t261 = extract<23:16>(v7177)
  t262 = extract<15:8>(v7177)
  t263 = extract<63:56>(v6950)
  t264 = extract<55:48>(v6950)
  t265 = extract<47:40>(v6950)
  t266 = extract<39:32>(v6950)
  t267 = extract<31:24>(v6950)
  t268 = extract<23:16>(v6950)
  t269 = extract<15:8>(v6950)
  t270 = extract<63:56>(v7263)
  t271 = extract<55:48>(v7263)
  t272 = extract<47:40>(v7263)
  t273 = extract<39:32>(v7263)
  t274 = extract<31:24>(v7263)
  t275 = extract<23:16>(v7263)
  t276 = extract<15:8>(v7263)
  t277 = extract<63:56>(v7335)
  t278 = extract<55:48>(v7335)
  t279 = extract<47:40>(v7335)
  t280 = extract<39:32>(v7335)
  t281 = extract<31:24>(v7335)
  t282 = extract<23:16>(v7335)
  t283 = extract<15:8>(v7335)
  t284 = extract<63:56>(v7587)
  t285 = extract<55:48>(v7587)
  t286 = extract<47:40>(v7587)
  t287 = extract<39:32>(v7587)
  t288 = extract<31:24>(v7587)
  t289 = extract<23:16>(v7587)
  t290 = extract<15:8>(v7587)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14287a848: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14261330d: mov rbp, rsp
    rbp = v2790;

    // 0x142613317: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14261331f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14261332e: mov r9, qword ptr [r12 + 0x1a4]
    r9 = v2751;

    // 0x142613365: sub rcx, r8
    rcx = t1;

    // 0x142613375: add rsi, rcx
    rsi = t2;

    // 0x142613382: add rdx, rsi
    rdx = t3;

    // 0x142613385: imul rdx, rax
    rdx = v2916;

    // 0x142613389: lea r10, [rdx + r8]
    r10 = t4;

    // 0x1426133cb: sub rsi, r8
    rsi = t5;

    // 0x1426133ce: sub rsi, rdx
    rsi = t6;

    // 0x1426133d5: add r10, rsi
    r10 = v2928;

    // 0x1426133f0: mov r14, r8
    r14 = v3059;

    // 0x142613400: add rdi, rcx
    rdi = t7;

    // 0x142613403: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14261340b: sub rdi, rdx
    rdi = t8;

    // 0x14261340e: sub rdi, rsi
    rdi = v3082;

    // 0x14261341b: add rax, rdi
    rax = t9;

    // 0x142613423: mov r11, r8
    r11 = v3080;

    // 0x142613429: mov r10, r8
    r10 = v3080;

    // 0x14261342c: mov r15, r8
    r15 = v3080;

    // 0x14261343d: mov rdx, rcx
    rdx = v3137;

    // 0x14261344b: mov r8, r9
    r8 = v3150;

    // 0x142613459: add r8, rsi
    r8 = v3163;

    // 0x14261345c: mov rdi, r8
    rdi = v3167;

    // 0x14261345f: add r8, rdx
    r8 = v3143;

    // 0x14261346b: add rbx, rbx
    rbx = v3187;

    // 0x142613478: add r13, r8
    r13 = v3202;

    // 0x14261347b: mov rdx, r13
    rdx = v3204;

    // 0x14261347e: sub r13, rbx
    r13 = v3204;

    // 0x142613489: mov r11, r15
    r11 = v3121;

    // 0x1426134d1: mov r11, r8
    r11 = v3177;

    // 0x1426134e4: mov r8, r9
    r8 = v3329;

    // 0x142613528: sub r13, r15
    r13 = v3449;

    // 0x14261352e: mov rdi, r13
    rdi = v3495;

    // 0x142613546: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142613555: sub rdx, r15
    rdx = v3525;

    // 0x14261355b: mov r13, qword ptr [rbp - 0x20]
    r13 = v2876;

    // 0x14261355f: imul rdi, r13
    rdi = v3503;

    // 0x142613573: add rdi, r15
    rdi = v3556;

    // 0x142613584: mov r8, r15
    r8 = v3121;

    // 0x142613587: xor r8, rdx
    r8 = v3590;

    // 0x14261358e: mov rcx, r8
    rcx = v3601;

    // 0x142613595: mov rsi, r8
    rsi = v3601;

    // 0x14261359f: add rax, rdi
    rax = v3578;

    // 0x1426135ba: mov rdi, r15
    rdi = v3121;

    // 0x1426135bd: xor rdi, r8
    rdi = v3660;

    // 0x1426135c4: mov rcx, rdi
    rcx = v3671;

    // 0x1426135cb: mov rdx, rdi
    rdx = v3671;

    // 0x1426135e2: mov r10, r15
    r10 = v3121;

    // 0x1426135e5: mov r11, r15
    r11 = v3121;

    // 0x1426135ec: xor r10, r9
    r10 = v3707;

    // 0x1426135f3: mov rcx, r10
    rcx = v3731;

    // 0x1426135fa: mov rdi, r10
    rdi = v3731;

    // 0x142613619: xor r11, r9
    r11 = v3775;

    // 0x142613620: mov rcx, r11
    rcx = v3784;

    // 0x142613627: mov r8, r11
    r8 = v3784;

    // 0x142613640: mov r14, rax
    r14 = v3813;

    // 0x142613643: mov r10, rax
    r10 = v3813;

    // 0x14261364d: mov rcx, r14
    rcx = v3828;

    // 0x142613654: mov rax, r14
    rax = v3828;

    // 0x142613676: mov r14, r10
    r14 = v3819;

    // 0x142613680: mov rcx, r14
    rcx = v3890;

    // 0x142613687: mov r11, r14
    r11 = v3890;

    // 0x1426136a2: mov r12, r10
    r12 = v3819;

    // 0x1426136ac: mov rcx, r12
    rcx = v3941;

    // 0x1426136b3: mov r9, r12
    r9 = v3941;

    // 0x1426136d5: mov r14, r10
    r14 = v3819;

    // 0x1426136df: mov rcx, r14
    rcx = v4003;

    // 0x1426136e6: mov r15, r14
    r15 = v4003;

    // 0x1426137bf: mov r11, qword ptr [rbp - 0x50]
    r11 = v2827;

    // 0x1426137c6: mov rax, r13
    rax = v3554;

    // 0x1426137d7: mov rsi, rdx
    rsi = v4377;

    // 0x1426137e4: mov r9, r10
    r9 = v3819;

    // 0x1426137ee: mov rcx, r9
    rcx = v4392;

    // 0x1426137f5: mov r8, r9
    r8 = v4392;

    // 0x142613816: mov r9, r10
    r9 = v3819;

    // 0x142613819: mov rdi, r10
    rdi = v3819;

    // 0x142613823: mov rcx, r9
    rcx = v4463;

    // 0x14261382a: mov r10, r9
    r10 = v4463;

    // 0x14261383b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2988;

    // 0x14261384b: mov rdx, r11
    rdx = v4339;

    // 0x142613880: mov r8, rdi
    r8 = v4454;

    // 0x14261388a: mov rcx, r8
    rcx = v4587;

    // 0x142613891: mov r11, r8
    r11 = v4587;

    // 0x1426138ce: mov r8, rdi
    r8 = v4454;

    // 0x1426138d8: mov rcx, r8
    rcx = v4683;

    // 0x1426138df: mov r11, r8
    r11 = v4683;

    // 0x142613928: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3121;

    // 0x14261392c: mov r14, rdi
    r14 = v4779;

    // 0x14261392f: xor r14, r11
    r14 = v4777;

    // 0x142613936: mov rcx, r14
    rcx = v4790;

    // 0x14261393d: mov r13, r14
    r13 = v4790;

    // 0x142613965: mov r11, rdi
    r11 = v4779;

    // 0x142613968: mov rax, rdi
    rax = v4779;

    // 0x14261396b: xor r11, r8
    r11 = v4850;

    // 0x142613972: mov rcx, r11
    rcx = v4863;

    // 0x142613979: mov r14, r11
    r14 = v4863;

    // 0x14261398a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3061;

    // 0x1426139b9: mov r14, rdi
    r14 = v4779;

    // 0x1426139bc: xor r14, r11
    r14 = v4937;

    // 0x1426139c3: mov rcx, r14
    rcx = v4948;

    // 0x1426139ca: mov r15, r14
    r15 = v4948;

    // 0x1426139fd: mov r14, rax
    r14 = v4854;

    // 0x142613a00: xor r14, r11
    r14 = v5011;

    // 0x142613a07: mov rcx, r14
    rcx = v5022;

    // 0x142613a0e: mov r15, r14
    r15 = v5022;

    // 0x142613a3f: mov r15, rax
    r15 = v4854;

    // 0x142613a42: xor r15, r11
    r15 = v5085;

    // 0x142613a49: mov rcx, r15
    rcx = v5096;

    // 0x142613a50: mov r14, r15
    r14 = v5096;

    // 0x142613a67: xor rax, r12
    rax = v5132;

    // 0x142613a6e: mov rcx, rax
    rcx = v5141;

    // 0x142613a75: mov rdx, rax
    rdx = v5141;

    // 0x142613a94: mov r15, qword ptr [rbp - 0x80]
    r15 = v4227;

    // 0x142613a98: or r15, qword ptr [rbp - 0x18]
    r15 = v4319;

    // 0x142613aac: mov rdx, rcx
    rdx = v5239;

    // 0x142613abf: mov rdi, rax
    rdi = v5261;

    // 0x142613ac2: or rdi, rsi
    rdi = v5259;

    // 0x142613acc: mov r14, rsi
    r14 = v5259;

    // 0x142613acf: mov rax, qword ptr [rbp - 0x90]
    rax = v4821;

    // 0x142613ad6: or rax, rdi
    rax = v5276;

    // 0x142613ae0: mov rcx, r15
    rcx = v5205;

    // 0x142613ae3: or rcx, qword ptr [rbp - 0xb8]
    rcx = v4273;

    // 0x142613aea: mov r15, qword ptr [rbp - 0x48]
    r15 = v4345;

    // 0x142613aee: or rcx, r15
    rcx = v5325;

    // 0x142613af1: or rcx, rax
    rcx = v5327;

    // 0x142613af4: mov rax, rdx
    rax = v5246;

    // 0x142613af7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4421;

    // 0x142613afb: or rax, rbx
    rax = v5343;

    // 0x142613afe: or rax, rcx
    rax = v5334;

    // 0x142613b12: imul rcx, rax
    rcx = v5370;

    // 0x142613b31: mov r11, qword ptr [rbp - 0x68]
    r11 = v3121;

    // 0x142613b35: mov r8, r11
    r8 = v5399;

    // 0x142613b38: xor r8, rdi
    r8 = v5397;

    // 0x142613b3f: mov rcx, r8
    rcx = v5410;

    // 0x142613b46: mov rdx, r8
    rdx = v5410;

    // 0x142613b53: mov rsi, rdx
    rsi = v5439;

    // 0x142613b60: mov rax, qword ptr [rbp - 0x30]
    rax = v4454;

    // 0x142613b64: mov r9, rax
    r9 = v5450;

    // 0x142613b6e: mov rcx, r9
    rcx = v5461;

    // 0x142613b75: mov rdx, r9
    rdx = v5461;

    // 0x142613bbd: imul rcx, rsi
    rcx = v5543;

    // 0x142613bce: imul rdi, r15
    rdi = v5584;

    // 0x142613bd5: mov rcx, rdx
    rcx = v5523;

    // 0x142613bf6: mov r9, rax
    r9 = v5450;

    // 0x142613c00: mov rcx, r9
    rcx = v5639;

    // 0x142613c07: mov r12, r9
    r12 = v5639;

    // 0x142613c11: add rsi, rdi
    rsi = v5596;

    // 0x142613c3d: mov rcx, r12
    rcx = v5687;

    // 0x142613c43: sub rcx, rdx
    rcx = v5732;

    // 0x142613c5d: xor r11, r8
    r11 = v5758;

    // 0x142613c64: mov rcx, r11
    rcx = v5767;

    // 0x142613c6b: mov r10, r11
    r10 = v5767;

    // 0x142613c86: mov r8, qword ptr [rbp - 0x90]
    r8 = v4821;

    // 0x142613c95: add rax, rsi
    rax = v5668;

    // 0x142613c98: mov rcx, r10
    rcx = v5807;

    // 0x142613c9e: sub rcx, rdx
    rcx = v5843;

    // 0x142613ca1: sub rcx, rdi
    rcx = v5851;

    // 0x142613cb1: mov r11, qword ptr [rbp - 0x10]
    r11 = v5261;

    // 0x142613cb9: sub rcx, rdx
    rcx = v5859;

    // 0x142613cc9: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142613cd0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142613cdb: add rax, rdx
    rax = v5916;

    // 0x142613ceb: mov r10, qword ptr [rbp - 0x78]
    r10 = v5239;

    // 0x142613cf3: add rcx, rsi
    rcx = v5934;

    // 0x142613cfa: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142613cff: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142613d0e: sub rax, rdx
    rax = t10;

    // 0x142613d11: imul rax, r15
    rax = v5982;

    // 0x142613d1f: imul rcx, rdx
    rcx = t11;

    // 0x142613d23: sub rcx, rax
    rcx = t12;

    // 0x142613d2a: add rcx, rax
    rcx = v5990;

    // 0x142613d2d: lea rax, [rcx + rdx]
    rax = t13;

    // 0x142613d31: neg rcx
    rcx = t14;

    // 0x142613d34: mov rsi, rcx
    rsi = v6022;

    // 0x142613d37: sub rcx, rdx
    rcx = t15;

    // 0x142613d3a: mov rdx, r8
    rdx = v5825;

    // 0x142613d3d: mov r13, r8
    r13 = v5825;

    // 0x142613d40: or rdx, r14
    rdx = v5294;

    // 0x142613d4e: add rax, rsi
    rax = v6020;

    // 0x142613d51: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142613d6a: imul rdx, rdi
    rdx = t16;

    // 0x142613d6e: add rdx, rcx
    rdx = t17;

    // 0x142613d71: add rcx, rdi
    rcx = t18;

    // 0x142613d74: sub rcx, rsi
    rcx = v6101;

    // 0x142613d77: sub rdx, rsi
    rdx = v6093;

    // 0x142613d84: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5185;

    // 0x142613d9c: add rsi, qword ptr [r12 + 0x50]
    rsi = t19;

    // 0x142613da5: mov rdi, r11
    rdi = v5877;

    // 0x142613da8: add rax, rcx
    rax = v6066;

    // 0x142613dab: sub rdx, rcx
    rdx = v6117;

    // 0x142613dae: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5378;

    // 0x142613db2: imul rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142613dc3: mov r8, r10
    r8 = v5942;

    // 0x142613dc6: add rdx, rax
    rdx = v6156;

    // 0x142613df2: add rcx, qword ptr [r12 + 0x100]
    rcx = t20;

    // 0x142613e01: mov cl, byte ptr [r12 + 0x1a1]
    rcx = t21;

    // 0x142613e09: mov eax, ecx
    rax = t22;

    // 0x142613e0b: or al, 1
    rax = t23;

    // 0x142613e0d: inc cl
    rcx = t24;

    // 0x142613e0f: mov r9d, ecx
    r9 = t25;

    // 0x142613e12: sub cl, al
    rcx = t26;

    // 0x142613e14: mov rax, qword ptr [rbp - 0x50]
    rax = v2827;

    // 0x142613e1a: and r9b, 7
    r9 = t27;

    // 0x142613e1e: mov r10d, ecx
    r10 = t28;

    // 0x142613e21: and r10b, 7
    r10 = t29;

    // 0x142613e25: shl cl, 3
    rcx = t26;

    // 0x142613e36: mov r9, r12
    r9 = v5901;

    // 0x142613e39: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142613e55: mov r9, qword ptr [r9 + 0x170]
    r9 = v2049;

    // 0x142613e63: mov r9, qword ptr [rbp - 0x60]
    r9 = v3023;

    // 0x142613e67: mov r10, qword ptr [rbp - 0x58]
    r10 = v3294;

    // 0x142613e6b: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3630;

    // 0x142613e7a: and cl, 0x38
    rcx = t26;

    // 0x142613e7d: or cl, r11b
    rcx = t26;

    // 0x142613e87: mov r9, rdx
    r9 = v6349;

    // 0x142613e8a: and r9, 0xffffffffffffff00
    r9 = t30;

    // 0x142613e94: or rcx, r9
    rcx = v6430;

    // 0x142613ea1: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2947;

    // 0x142613ea8: or r9, r13
    r9 = v6466;

    // 0x142613eab: mov r11, r8
    r11 = v6193;

    // 0x142613eae: or r9, r8
    r9 = v6468;

    // 0x142613eb1: or rax, rdi
    rax = v6154;

    // 0x142613eb4: or rax, r9
    rax = v6477;

    // 0x142613ec1: imul r10, rcx
    r10 = t31;

    // 0x142613ecf: imul r9, rcx
    r9 = t32;

    // 0x142613ed3: add r9, rdx
    r9 = t33;

    // 0x142613ed6: imul r9, rax
    r9 = v6510;

    // 0x142613eda: add r9, r10
    r9 = t34;

    // 0x142613f24: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5352;

    // 0x142613f2b: imul rax, rdi
    rax = v6561;

    // 0x142613f4e: add rcx, rsi
    rcx = t35;

    // 0x142613f5e: imul rcx, rdi
    rcx = v6612;

    // 0x142613f62: add rdx, rcx
    rdx = t36;

    // 0x142613f69: mov rax, qword ptr [rbp - 0x140]
    rax = v4181;

    // 0x142613f77: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4123;

    // 0x142613f7e: or rsi, qword ptr [rbp - 0x118]
    rsi = v6662;

    // 0x142613f88: or rsi, qword ptr [rbp - 0x1a0]
    rsi = v6671;

    // 0x142613f9d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6074;

    // 0x142613fa4: imul rcx, r8
    rcx = t37;

    // 0x142613fa8: or rsi, r13
    rsi = v6678;

    // 0x142613fab: imul rsi, r8
    rsi = v6689;

    // 0x142613fb9: imul rdx, rsi
    rdx = t38;

    // 0x142613fbd: add rdx, rcx
    rdx = t39;

    // 0x142613fca: imul rcx, r8
    rcx = t40;

    // 0x142613fce: imul rsi, rax
    rsi = t41;

    // 0x142613fd2: add rsi, rcx
    rsi = t42;

    // 0x142613fd5: mov r8, r11
    r8 = v6475;

    // 0x142613fdc: add rsi, rdx
    rsi = v6712;

    // 0x142613fe6: mov rax, qword ptr [rbp - 0x48]
    rax = v4345;

    // 0x142613fea: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3495;

    // 0x142613ff1: imul rcx, rax
    rcx = v6765;

    // 0x142613fff: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3121;

    // 0x14261400a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4421;

    // 0x142614012: add rdx, rcx
    rdx = v6767;

    // 0x142614015: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4273;

    // 0x14261401c: or r10, rax
    r10 = v6763;

    // 0x14261401f: or r10, qword ptr [rbp - 0x80]
    r10 = v6803;

    // 0x142614023: add rdi, rdx
    rdi = v6793;

    // 0x142614026: mov r14, rdi
    r14 = v6817;

    // 0x142614037: mov rdi, r10
    rdi = v6827;

    // 0x14261405a: add rax, r10
    rax = v6847;

    // 0x142614065: sub r10, rax
    r10 = v6847;

    // 0x142614068: add rcx, r10
    rcx = v6867;

    // 0x14261406b: mov r15, qword ptr [rbp - 0x120]
    r15 = v5298;

    // 0x142614076: mov rsi, r8
    rsi = v6738;

    // 0x142614079: or r15, r8
    r15 = v6738;

    // 0x142614083: add rdx, r14
    rdx = v6825;

    // 0x1426140a2: add r13, qword ptr [rbp - 0x100]
    r13 = t43;

    // 0x1426140b6: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5352;

    // 0x1426140bd: imul r13, rbx
    r13 = v6926;

    // 0x1426140c1: add r14, r13
    r14 = t44;

    // 0x1426140ce: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6351;

    // 0x1426140dd: add r13, r8
    r13 = v6960;

    // 0x1426140e7: add rdi, r11
    rdi = v6985;

    // 0x1426140ea: add rdi, rax
    rdi = v6859;

    // 0x1426140fb: add rax, r10
    rax = v6867;

    // 0x1426140fe: add rdi, rcx
    rdi = v6885;

    // 0x142614101: sub rax, rcx
    rax = v7011;

    // 0x142614108: mov r15, rsi
    r15 = v6889;

    // 0x14261410b: add rax, rdi
    rax = v7019;

    // 0x14261410e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4643;

    // 0x14261411c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2814;

    // 0x142614123: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6349;

    // 0x14261412a: sub rcx, r8
    rcx = t45;

    // 0x14261412d: mov rdi, r15
    rdi = v7039;

    // 0x142614130: mov r11, qword ptr [rbp - 0x10]
    r11 = v5261;

    // 0x142614134: or rdi, r11
    rdi = v7072;

    // 0x142614137: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2947;

    // 0x14261413e: mov r10, qword ptr [rbp - 0x60]
    r10 = v6446;

    // 0x14261414c: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142614153: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5948;

    // 0x14261415b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6195;

    // 0x14261416c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6585;

    // 0x142614175: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6634;

    // 0x14261417e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6744;

    // 0x14261418d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6174;

    // 0x1426141c5: or rax, rdi
    rax = v7250;

    // 0x1426141c8: imul rax, rcx
    rax = v7062;

    // 0x1426141cc: add rax, r8
    rax = t46;

    // 0x14261420e: add rax, qword ptr [rbp - 0x110]
    rax = t47;

    // 0x142614215: add rax, rdx
    rax = t48;

    // 0x142614218: imul rax, rbx
    rax = v7313;

    // 0x142614229: add rdx, rax
    rdx = t49;

    // 0x142614234: mov r15, r12
    r15 = v7099;

    // 0x142614241: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5560;

    // 0x142614248: imul rax, rsi
    rax = v7356;

    // 0x142614256: imul rcx, rsi
    rcx = v7364;

    // 0x14261425a: mov r14, qword ptr [rbp - 0x128]
    r14 = v6366;

    // 0x142614261: imul rsi, r14
    rsi = v7370;

    // 0x14261426f: imul rdx, rsi
    rdx = t50;

    // 0x14261427d: imul rdi, rsi
    rdi = t51;

    // 0x142614281: mov rsi, rdi
    rsi = v7384;

    // 0x142614284: sub rsi, r14
    rsi = t52;

    // 0x142614287: add rsi, qword ptr [rbp - 0xd0]
    rsi = t53;

    // 0x14261429c: imul rsi, qword ptr [rbp - 0x48]
    rsi = v7398;

    // 0x1426142ab: imul r9, r14
    r9 = t54;

    // 0x1426142af: sub rdi, rsi
    rdi = t55;

    // 0x1426142b2: add r9, rdi
    r9 = t56;

    // 0x1426142b5: mov r10, rdi
    r10 = v7425;

    // 0x1426142b8: sub rdi, r14
    rdi = t57;

    // 0x1426142bb: add rdi, r8
    rdi = t58;

    // 0x1426142be: mov r12, qword ptr [rbp - 0x70]
    r12 = v4421;

    // 0x1426142c6: sub r10, r9
    r10 = v7441;

    // 0x1426142c9: mov rbx, qword ptr [rbp - 0x130]
    rbx = v6044;

    // 0x1426142d4: sub rdi, r9
    rdi = v7451;

    // 0x1426142d7: sub rdi, rbx
    rdi = v7479;

    // 0x1426142e4: add r8, rdi
    r8 = t59;

    // 0x1426142eb: sub r10, r14
    r10 = t60;

    // 0x1426142ee: sub r10, rbx
    r10 = v7509;

    // 0x1426142f1: sub r10, r8
    r10 = v7517;

    // 0x1426142fe: add rdi, r10
    rdi = t61;

    // 0x142614301: add rdx, r14
    rdx = t62;

    // 0x142614304: add rdx, rsi
    rdx = t63;

    // 0x142614307: add rdx, r9
    rdx = v7551;

    // 0x14261430a: add rdx, rbx
    rdx = v7559;

    // 0x14261430d: add rdx, r8
    rdx = v7567;

    // 0x142614315: add rdx, rdi
    rdx = v7575;

    // 0x142614329: mov r14, qword ptr [rbp - 0x38]
    r14 = v5903;

    // 0x1426143eb: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5294;

    // 0x142614414: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x1426144d0: imul rdx, qword ptr [rbp - 0x48]
    rdx = v8184;

    // 0x1426144e9: sub rcx, rsi
    rcx = v8196;

    // 0x1426144fd: sub rcx, rdi
    rcx = v8218;

    // 0x142614515: sub rcx, r8
    rcx = v8240;

    // 0x14261452a: sub rcx, r9
    rcx = v8262;

    // 0x142614549: add rax, rsi
    rax = v8314;

    // 0x14261454c: add rax, rdi
    rax = v8322;

    // 0x14261454f: add rax, r8
    rax = v8330;

    // 0x142614552: add rax, r9
    rax = v8338;

    // 0x142614555: add rax, r10
    rax = v8346;

    // 0x142614569: mov r12, r15
    r12 = v7926;

    // 0x142614573: pop rbp
    rbp = v2057;

    // 0x140424980: mov rsp, r12
    rsp = v8380;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7114;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6522;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7138;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7151;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7164;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7177;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6910;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6950;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6970;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7041;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7263;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7335;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7587;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140424990: call qword ptr [rsp + 8]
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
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

    // 0x140411041: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14287a859: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14287a867: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14287a86f: mov dword ptr [r12 + 0x1a0], 0x51c1f283
    *(uint32_t*)0x7fff001fefe0 = 0x51c1f283;

    // 0x14287a888: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2751;

    // 0x14261330c: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142613327: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t148;
    *(uint8_t*)0x7fff001fed66 = t149;
    *(uint8_t*)0x7fff001fed65 = t150;
    *(uint8_t*)0x7fff001fed64 = t151;
    *(uint8_t*)0x7fff001fed63 = t152;
    *(uint8_t*)0x7fff001fed62 = t153;
    *(uint8_t*)0x7fff001fed61 = t154;
    *(uint64_t*)0x7fff001fed60 = v2814;

    // 0x142613342: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4275afa67a14eda7;

    // 0x142613348: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v2846;

    // 0x14261335b: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x4275afa67a14eda8;

    // 0x142613361: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x142613399: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x8cfc43f466e1b817;

    // 0x1426133a0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2947;

    // 0x1426133b3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x8cfc43f466e1b818;

    // 0x1426133b6: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x58;
    *(uint8_t*)0x7fff001fede6 = 0xcf;
    *(uint8_t*)0x7fff001fede5 = 0xde;
    *(uint8_t*)0x7fff001fede4 = 0xab;
    *(uint8_t*)0x7fff001fede3 = 0x33;
    *(uint8_t*)0x7fff001fede2 = 0x2c;
    *(uint8_t*)0x7fff001fede1 = 0x82;
    *(uint64_t*)0x7fff001fede0 = v2827;

    // 0x1426133bd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2988;

    // 0x1426133d8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t155;
    *(uint8_t*)0x7fff001fedd6 = t156;
    *(uint8_t*)0x7fff001fedd5 = t157;
    *(uint8_t*)0x7fff001fedd4 = t158;
    *(uint8_t*)0x7fff001fedd3 = t159;
    *(uint8_t*)0x7fff001fedd2 = t160;
    *(uint8_t*)0x7fff001fedd1 = t161;
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x1426133e9: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x7f95765d65a7ff2e;

    // 0x1426134b6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3294;

    // 0x1426134ba: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3061;

    // 0x1426134ed: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3163;

    // 0x1426134f3: cmp r9, rdi
    *(bytes<0>*)<sym> = v3329;

    // 0x14261350e: cmp rdx, r11
    *(bytes<0>*)<sym> = v3347;

    // 0x142613517: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x142613531: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x3b;
    *(uint8_t*)0x7fff001fec9e = 0x17;
    *(uint8_t*)0x7fff001fec9d = 0x7c;
    *(uint8_t*)0x7fff001fec9c = 0x37;
    *(uint8_t*)0x7fff001fec9b = 0xd5;
    *(uint8_t*)0x7fff001fec9a = 0xae;
    *(uint8_t*)0x7fff001fec99 = 0x19;
    *(uint64_t*)0x7fff001fec98 = v3495;

    // 0x14261354e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3525;

    // 0x1426135a2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x3b;
    *(uint8_t*)0x7fff001fecbe = 0x17;
    *(uint8_t*)0x7fff001fecbd = 0x7c;
    *(uint8_t*)0x7fff001fecbc = 0x37;
    *(uint8_t*)0x7fff001fecbb = 0xd5;
    *(uint8_t*)0x7fff001fecba = 0xae;
    *(uint8_t*)0x7fff001fecb9 = 0x19;
    *(uint64_t*)0x7fff001fecb8 = v3630;

    // 0x1426135e8: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x14261369b: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1426136f7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3656;

    // 0x142613704: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3875;

    // 0x142613723: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4123;

    // 0x14261373c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4152;

    // 0x142613755: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4181;

    // 0x14261376a: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142613771: mov dword ptr [rbp - 0x28], esi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x1;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x142613777: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4227;

    // 0x142613789: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142613790: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x142613796: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4273;

    // 0x1426137ab: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426137b8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4319;

    // 0x1426137cb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4345;

    // 0x142613801: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4421;

    // 0x142613860: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x3c;
    *(uint8_t*)0x7fff001fecb6 = 0x7c;
    *(uint8_t*)0x7fff001fecb5 = 0x48;
    *(uint8_t*)0x7fff001fecb4 = 0x33;
    *(uint8_t*)0x7fff001fecb3 = 0x6e;
    *(uint8_t*)0x7fff001fecb2 = 0xda;
    *(uint8_t*)0x7fff001fecb1 = 0x91;
    *(uint64_t*)0x7fff001fecb0 = v4536;

    // 0x14261386c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14261387c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4454;

    // 0x1426138b4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xd6;
    *(uint8_t*)0x7fff001fecc6 = 0x7c;
    *(uint8_t*)0x7fff001fecc5 = 0xba;
    *(uint8_t*)0x7fff001fecc4 = 0xab;
    *(uint8_t*)0x7fff001fecc3 = 0xe2;
    *(uint8_t*)0x7fff001fecc2 = 0xba;
    *(uint8_t*)0x7fff001fecc1 = 0x5;
    *(uint64_t*)0x7fff001fecc0 = v4643;

    // 0x142613900: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x89;
    *(uint8_t*)0x7fff001fecde = 0xfe;
    *(uint8_t*)0x7fff001fecdd = 0x4b;
    *(uint8_t*)0x7fff001fecdc = 0xc8;
    *(uint8_t*)0x7fff001fecdb = 0xf6;
    *(uint8_t*)0x7fff001fecda = 0x4f;
    *(uint8_t*)0x7fff001fecd9 = 0x50;
    *(uint64_t*)0x7fff001fecd8 = v4732;

    // 0x14261390f: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x14261394d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4821;

    // 0x1426139a4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbe1d41c1de7015c5;

    // 0x1426139ab: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1426139e8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1db51ef51ff6854d;

    // 0x1426139ef: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142613a2c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5d10874def1cdc4f;

    // 0x142613a32: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142613a8d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x3c;
    *(uint8_t*)0x7fff001fed8e = 0x9d;
    *(uint8_t*)0x7fff001fed8d = 0x9d;
    *(uint8_t*)0x7fff001fed8c = 0x14;
    *(uint8_t*)0x7fff001fed8b = 0xc6;
    *(uint8_t*)0x7fff001fed8a = 0x67;
    *(uint8_t*)0x7fff001fed89 = 0x7e;
    *(uint64_t*)0x7fff001fed88 = v5185;

    // 0x142613a9c: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5205;

    // 0x142613aaf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5239;

    // 0x142613abb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5261;

    // 0x142613ac5: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5276;

    // 0x142613ad9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5298;

    // 0x142613b01: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5352;

    // 0x142613b23: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5378;

    // 0x142613b87: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x31;
    *(uint8_t*)0x7fff001fecae = 0x7;
    *(uint8_t*)0x7fff001fecad = 0xd8;
    *(uint8_t*)0x7fff001fecac = 0x65;
    *(uint8_t*)0x7fff001fecab = 0x3;
    *(uint8_t*)0x7fff001fecaa = 0xcc;
    *(uint8_t*)0x7fff001feca9 = 0x5b;
    *(uint64_t*)0x7fff001feca8 = v5494;

    // 0x142613b99: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xcf;
    *(uint8_t*)0x7fff001feca6 = 0xbb;
    *(uint8_t*)0x7fff001feca5 = 0x5b;
    *(uint8_t*)0x7fff001feca4 = 0x37;
    *(uint8_t*)0x7fff001feca3 = 0xba;
    *(uint8_t*)0x7fff001feca2 = 0xa0;
    *(uint8_t*)0x7fff001feca1 = 0xe3;
    *(uint64_t*)0x7fff001feca0 = v5523;

    // 0x142613bb6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5560;

    // 0x142613c1e: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0xa5;
    *(uint8_t*)0x7fff001fecce = 0xe2;
    *(uint8_t*)0x7fff001feccd = 0x3f;
    *(uint8_t*)0x7fff001feccc = 0x85;
    *(uint8_t*)0x7fff001feccb = 0x1f;
    *(uint8_t*)0x7fff001fecca = 0xc1;
    *(uint8_t*)0x7fff001fecc9 = 0x47;
    *(uint64_t*)0x7fff001fecc8 = v5687;

    // 0x142613c32: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5294;

    // 0x142613c7f: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xd2;
    *(uint8_t*)0x7fff001fece6 = 0x9e;
    *(uint8_t*)0x7fff001fece5 = 0xd;
    *(uint8_t*)0x7fff001fece4 = 0x58;
    *(uint8_t*)0x7fff001fece3 = 0x83;
    *(uint8_t*)0x7fff001fece2 = 0x73;
    *(uint8_t*)0x7fff001fece1 = 0x17;
    *(uint64_t*)0x7fff001fece0 = v5807;

    // 0x142613cd4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xcd;
    *(uint8_t*)0x7fff001fedfe = 0x67;
    *(uint8_t*)0x7fff001fedfd = 0x44;
    *(uint8_t*)0x7fff001fedfc = 0x5a;
    *(uint8_t*)0x7fff001fedfb = 0x96;
    *(uint8_t*)0x7fff001fedfa = 0x7a;
    *(uint8_t*)0x7fff001fedf9 = 0xd;
    *(uint64_t*)0x7fff001fedf8 = v5903;

    // 0x142613cf6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x56;
    *(uint8_t*)0x7fff001fedf6 = 0x4c;
    *(uint8_t*)0x7fff001fedf5 = 0xc9;
    *(uint8_t*)0x7fff001fedf4 = 0xab;
    *(uint8_t*)0x7fff001fedf3 = 0x1f;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0xdf;
    *(uint64_t*)0x7fff001fedf0 = v5948;

    // 0x142613d07: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t162;
    *(uint8_t*)0x7fff001fed26 = t163;
    *(uint8_t*)0x7fff001fed25 = t164;
    *(uint8_t*)0x7fff001fed24 = t165;
    *(uint8_t*)0x7fff001fed23 = t166;
    *(uint8_t*)0x7fff001fed22 = t167;
    *(uint8_t*)0x7fff001fed21 = t168;
    *(uint64_t*)0x7fff001fed20 = v5969;

    // 0x142613d43: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6044;

    // 0x142613d59: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t169;
    *(uint8_t*)0x7fff001fed56 = t170;
    *(uint8_t*)0x7fff001fed55 = t171;
    *(uint8_t*)0x7fff001fed54 = t172;
    *(uint8_t*)0x7fff001fed53 = t173;
    *(uint8_t*)0x7fff001fed52 = t174;
    *(uint8_t*)0x7fff001fed51 = t175;
    *(uint64_t*)0x7fff001fed50 = v6074;

    // 0x142613dbb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t176;
    *(uint8_t*)0x7fff001fee1e = t177;
    *(uint8_t*)0x7fff001fee1d = t178;
    *(uint8_t*)0x7fff001fee1c = t179;
    *(uint8_t*)0x7fff001fee1b = t180;
    *(uint8_t*)0x7fff001fee1a = t181;
    *(uint8_t*)0x7fff001fee19 = t182;
    *(uint64_t*)0x7fff001fee18 = v6174;

    // 0x142613dc9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t183;
    *(uint8_t*)0x7fff001fed2e = t184;
    *(uint8_t*)0x7fff001fed2d = t185;
    *(uint8_t*)0x7fff001fed2c = t186;
    *(uint8_t*)0x7fff001fed2b = t187;
    *(uint8_t*)0x7fff001fed2a = t188;
    *(uint8_t*)0x7fff001fed29 = t189;
    *(uint64_t*)0x7fff001fed28 = v6195;

    // 0x142613ddd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x46;
    *(uint8_t*)0x7fff001fed3e = 0x45;
    *(uint8_t*)0x7fff001fed3d = 0xb5;
    *(uint8_t*)0x7fff001fed3c = 0xac;
    *(uint8_t*)0x7fff001fed3b = 0x5d;
    *(uint8_t*)0x7fff001fed3a = 0xe0;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v6216;

    // 0x142613dfa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t190;
    *(uint8_t*)0x7fff001fed36 = t191;
    *(uint8_t*)0x7fff001fed35 = t192;
    *(uint8_t*)0x7fff001fed34 = t193;
    *(uint8_t*)0x7fff001fed33 = t194;
    *(uint8_t*)0x7fff001fed32 = t195;
    *(uint8_t*)0x7fff001fed31 = t196;
    *(uint64_t*)0x7fff001fed30 = v6240;

    // 0x142613e09: mov eax, ecx
    *(bytes<0>*)<sym> = t197;

    // 0x142613e0f: mov r9d, ecx
    *(bytes<0>*)<sym> = t198;

    // 0x142613e1e: mov r10d, ecx
    *(bytes<0>*)<sym> = t199;

    // 0x142613e28: test r9b, r9b
    *(bytes<0>*)<sym> = 0x3;

    // 0x142613e2f: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x3;

    // 0x142613e46: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6351;

    // 0x142613e5c: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t200;
    *(uint8_t*)0x7fff001fed0e = t201;
    *(uint8_t*)0x7fff001fed0d = t202;
    *(uint8_t*)0x7fff001fed0c = t203;
    *(uint8_t*)0x7fff001fed0b = t204;
    *(uint8_t*)0x7fff001fed0a = t205;
    *(uint8_t*)0x7fff001fed09 = t206;
    *(uint64_t*)0x7fff001fed08 = v6366;

    // 0x142613e72: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x3b;
    *(uint8_t*)0x7fff001ff00e = 0x17;
    *(uint8_t*)0x7fff001ff00d = 0x7c;
    *(uint8_t*)0x7fff001ff00c = 0x37;
    *(uint8_t*)0x7fff001ff00b = 0xd5;
    *(uint8_t*)0x7fff001ff00a = 0xae;
    *(uint8_t*)0x7fff001ff009 = 0x19;
    *(uint64_t*)0x7fff001ff008 = v6383;

    // 0x142613e80: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t207;
    *(uint8_t*)0x7fff001fed4e = t208;
    *(uint8_t*)0x7fff001fed4d = t209;
    *(uint8_t*)0x7fff001fed4c = t210;
    *(uint8_t*)0x7fff001fed4b = t211;
    *(uint8_t*)0x7fff001fed4a = t212;
    *(uint8_t*)0x7fff001fed49 = t213;
    *(uint64_t*)0x7fff001fed48 = v6349;

    // 0x142613e9a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6446;

    // 0x142613f32: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v6585;

    // 0x142613f65: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t214;
    *(uint8_t*)0x7fff001fedde = t215;
    *(uint8_t*)0x7fff001feddd = t216;
    *(uint8_t*)0x7fff001feddc = t217;
    *(uint8_t*)0x7fff001feddb = t218;
    *(uint8_t*)0x7fff001fedda = t219;
    *(uint8_t*)0x7fff001fedd9 = t220;
    *(uint64_t*)0x7fff001fedd8 = v6634;

    // 0x142613fdf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t221;
    *(uint8_t*)0x7fff001fed9e = t222;
    *(uint8_t*)0x7fff001fed9d = t223;
    *(uint8_t*)0x7fff001fed9c = t224;
    *(uint8_t*)0x7fff001fed9b = t225;
    *(uint8_t*)0x7fff001fed9a = t226;
    *(uint8_t*)0x7fff001fed99 = t227;
    *(uint64_t*)0x7fff001fed98 = v6744;

    // 0x142614157: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x56;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0xc9;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0x7d;
    *(uint8_t*)0x7fff001fee41 = 0xdf;
    *(uint64_t*)0x7fff001fee40 = v7101;

    // 0x142614162: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
    *(uint64_t*)0x7fff001fee48 = v7114;

    // 0x142614167: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
    *(uint64_t*)0x7fff001fee70 = v6522;

    // 0x142614170: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7138;

    // 0x142614179: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
    *(uint64_t*)0x7fff001fee90 = v7151;

    // 0x142614185: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
    *(uint64_t*)0x7fff001feec8 = v7164;

    // 0x142614191: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v7177;

    // 0x142614199: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x3b;
    *(uint8_t*)0x7fff001fef36 = 0x17;
    *(uint8_t*)0x7fff001fef35 = 0x7c;
    *(uint8_t*)0x7fff001fef34 = 0x37;
    *(uint8_t*)0x7fff001fef33 = 0xd5;
    *(uint8_t*)0x7fff001fef32 = 0xae;
    *(uint8_t*)0x7fff001fef31 = 0x19;
    *(uint64_t*)0x7fff001fef30 = v6910;

    // 0x1426141a1: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
    *(uint64_t*)0x7fff001fef40 = v6950;

    // 0x1426141a9: mov qword ptr [r12 + 0x108], r13
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6970;

    // 0x1426141b1: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7041;

    // 0x1426141cf: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t270;
    *(uint8_t*)0x7fff001fef96 = t271;
    *(uint8_t*)0x7fff001fef95 = t272;
    *(uint8_t*)0x7fff001fef94 = t273;
    *(uint8_t*)0x7fff001fef93 = t274;
    *(uint8_t*)0x7fff001fef92 = t275;
    *(uint8_t*)0x7fff001fef91 = t276;
    *(uint64_t*)0x7fff001fef90 = v7263;

    // 0x14261422c: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t277;
    *(uint8_t*)0x7fff001fef9e = t278;
    *(uint8_t*)0x7fff001fef9d = t279;
    *(uint8_t*)0x7fff001fef9c = t280;
    *(uint8_t*)0x7fff001fef9b = t281;
    *(uint8_t*)0x7fff001fef9a = t282;
    *(uint8_t*)0x7fff001fef99 = t283;
    *(uint64_t*)0x7fff001fef98 = v7335;

    // 0x142614318: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t284;
    *(uint8_t*)0x7fff001fefb6 = t285;
    *(uint8_t*)0x7fff001fefb5 = t286;
    *(uint8_t*)0x7fff001fefb4 = t287;
    *(uint8_t*)0x7fff001fefb3 = t288;
    *(uint8_t*)0x7fff001fefb2 = t289;
    *(uint8_t*)0x7fff001fefb1 = t290;
    *(uint64_t*)0x7fff001fefb0 = v7587;

    // 0x142614343: mov dword ptr [rbp - 8], esi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x14261435d: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14261441b: mov dword ptr [r15 + 0x198], r13d
    *(uint8_t*)0x7fff001fefdb = 0x15;
    *(uint8_t*)0x7fff001fefda = 0x45;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint32_t*)0x7fff001fefd8 = 0x1545f165;

    // 0x14261447e: mov dword ptr [r15 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = 0xe8;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0xd7;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint32_t*)0x7fff001fefdc = 0xe8a1d707;

    // 0x14261448f: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x76;
    *(uint8_t*)0x7fff001fefe6 = 0xd0;
    *(uint8_t*)0x7fff001fefe5 = 0x6d;
    *(uint8_t*)0x7fff001fefe3 = 0x39;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0xd2;
    *(uint64_t*)0x7fff001fefe0 = v8127;

    // 0x1426144a0: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x1a;
    *(uint8_t*)0x7fff001fefee = 0x5c;
    *(uint8_t*)0x7fff001fefed = 0xc2;
    *(uint8_t*)0x7fff001fefec = 0x86;
    *(uint8_t*)0x7fff001fefeb = 0xd1;
    *(uint8_t*)0x7fff001fefea = 0x5f;
    *(uint8_t*)0x7fff001fefe9 = 0x85;
    *(uint64_t*)0x7fff001fefe8 = v8140;

    // 0x1426144bc: mov qword ptr [r15 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xb9;
    *(uint8_t*)0x7fff001feff6 = 0x8d;
    *(uint8_t*)0x7fff001feff5 = 0xa2;
    *(uint8_t*)0x7fff001feff4 = 0x63;
    *(uint8_t*)0x7fff001feff3 = 0xaa;
    *(uint8_t*)0x7fff001feff2 = 0xce;
    *(uint8_t*)0x7fff001feff1 = 0x58;
    *(uint64_t*)0x7fff001feff0 = v8163;

    // 0x140424983: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x140424988;

    // 0x140424990: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140424994;

    // 0x3b177c37d5ae2f76: add byte ptr [rax], al
    *(uint8_t*)0x3b177c37d5ae1938 = 0x0;
```
