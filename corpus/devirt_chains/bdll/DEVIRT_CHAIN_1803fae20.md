# Devirtualized pseudocode — chain bdll_1803fae20

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fae20` |
| seed | `0x43da33dafe95ca59` |
| insns_emulated | `1003` |
| expected_insns | `911` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 890 |
| raw mem_writes | 1179 |
| stmts after lifting | 2069 |
| constant-only writes before fold | 1364 |
| constant-only writes after fold  | 1364 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 644 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x6a880813800511e3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2835)
    t2 = (v3477 - v2835)
    t3 = (v4070 - v2835)
    t4 = (v2835 - v4068)
    t5 = (v4106 - v4099)
    t6 = (v4124 + v4116)
    t7 = (v4099 + v4114)
    t8 = (v6095 - v6097)
    t9 = -(v6122)
   t10 = (v6099 - v6155)
   t11 = (v6171 - v6122)
   t12 = (v6173 - v6151)
   t13 = (v6130 - v6203)
   t14 = (v6203 + v6122)
   t15 = (v6366 - v6348)
   t16 = (v6368 - v6339)
   t17 = (v6384 + v6376)
   t18 = (v6394 - v6396)
   t19 = (v6435 + v6358)
   t20 = (v6358 - v6396)
   t21 = (v6447 - v6406)
   t22 = (v6396 + v6467)
   t23 = (v6398 - v6467)
   t24 = -(v6467)
   t25 = (v6555 - v6595)
   t26 = (v6741 - v3089)
   t27 = (v6743 - v6544)
   t28 = (v6759 + v6751)
   t29 = (v6775 + v6769)
   t30 = (v6791 - v6793)
   t31 = (v6795 - v6829)
   t32 = (v6845 - v6807)
   t33 = (v6847 - v6825)
   t34 = (v7589 * v7587)
   t35 = (v7595 >> 0x20)
   t36 = (v7604 >> 0x3c)
   t37 = (v7597 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
   t38 = (v7613 ^ v7591)
   t39 = (v7620 * v7587)
   t40 = (v7627 ^ v7585)
   t41 = (v7638 * v7631)
   t42 = (v7644 ^ v7640)
   t43 = (v7631 * v7661)
   t44 = (v7667 ^ v7663)
   t45 = (v7686 * v7583)
   t46 = extract<127:64>((zext<?>(v7686) * 0x49280ea3))
   t47 = extract<63:0>(bvudiv(concat(v7689, v7688), zext<?>(v7475)))
   t48 = extract<63:0>(bvurem(concat(v7689, v7688), zext<?>(v7475)))
   t49 = extract<63:56>(v2059)
   t50 = extract<55:48>(v2059)
   t51 = extract<47:40>(v2059)
   t52 = extract<39:32>(v2059)
   t53 = extract<31:24>(v2059)
   t54 = extract<23:16>(v2059)
   t55 = extract<15:8>(v2059)
   t56 = extract<63:56>(v2050)
   t57 = extract<55:48>(v2050)
   t58 = extract<47:40>(v2050)
   t59 = extract<39:32>(v2050)
   t60 = extract<31:24>(v2050)
   t61 = extract<23:16>(v2050)
   t62 = extract<15:8>(v2050)
   t63 = extract<63:56>(v2056)
   t64 = extract<55:48>(v2056)
   t65 = extract<47:40>(v2056)
   t66 = extract<39:32>(v2056)
   t67 = extract<31:24>(v2056)
   t68 = extract<23:16>(v2056)
   t69 = extract<15:8>(v2056)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2049)
   t78 = extract<55:48>(v2049)
   t79 = extract<47:40>(v2049)
   t80 = extract<39:32>(v2049)
   t81 = extract<31:24>(v2049)
   t82 = extract<23:16>(v2049)
   t83 = extract<15:8>(v2049)
   t84 = extract<63:56>(v2055)
   t85 = extract<55:48>(v2055)
   t86 = extract<47:40>(v2055)
   t87 = extract<39:32>(v2055)
   t88 = extract<31:24>(v2055)
   t89 = extract<23:16>(v2055)
   t90 = extract<15:8>(v2055)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2051)
   t99 = extract<55:48>(v2051)
  t100 = extract<47:40>(v2051)
  t101 = extract<39:32>(v2051)
  t102 = extract<31:24>(v2051)
  t103 = extract<23:16>(v2051)
  t104 = extract<15:8>(v2051)
  t105 = extract<63:56>(v2247)
  t106 = extract<55:48>(v2247)
  t107 = extract<47:40>(v2247)
  t108 = extract<39:32>(v2247)
  t109 = extract<31:24>(v2247)
  t110 = extract<23:16>(v2247)
  t111 = extract<15:8>(v2247)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2053)
  t120 = extract<55:48>(v2053)
  t121 = extract<47:40>(v2053)
  t122 = extract<39:32>(v2053)
  t123 = extract<31:24>(v2053)
  t124 = extract<23:16>(v2053)
  t125 = extract<15:8>(v2053)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2805)
  t134 = extract<55:48>(v2805)
  t135 = extract<47:40>(v2805)
  t136 = extract<39:32>(v2805)
  t137 = extract<31:24>(v2805)
  t138 = extract<23:16>(v2805)
  t139 = extract<15:8>(v2805)
  t140 = extract<63:56>(v2818)
  t141 = extract<55:48>(v2818)
  t142 = extract<47:40>(v2818)
  t143 = extract<39:32>(v2818)
  t144 = extract<31:24>(v2818)
  t145 = extract<23:16>(v2818)
  t146 = extract<15:8>(v2818)
  t147 = extract<63:56>(v3022)
  t148 = extract<55:48>(v3022)
  t149 = extract<47:40>(v3022)
  t150 = extract<39:32>(v3022)
  t151 = extract<31:24>(v3022)
  t152 = extract<23:16>(v3022)
  t153 = extract<15:8>(v3022)
  t154 = extract<63:56>(v3037)
  t155 = extract<55:48>(v3037)
  t156 = extract<47:40>(v3037)
  t157 = extract<39:32>(v3037)
  t158 = extract<31:24>(v3037)
  t159 = extract<23:16>(v3037)
  t160 = extract<15:8>(v3037)
  t161 = extract<63:56>(v3050)
  t162 = extract<55:48>(v3050)
  t163 = extract<47:40>(v3050)
  t164 = extract<39:32>(v3050)
  t165 = extract<31:24>(v3050)
  t166 = extract<23:16>(v3050)
  t167 = extract<15:8>(v3050)
  t168 = extract<63:56>(v3063)
  t169 = extract<55:48>(v3063)
  t170 = extract<47:40>(v3063)
  t171 = extract<39:32>(v3063)
  t172 = extract<31:24>(v3063)
  t173 = extract<23:16>(v3063)
  t174 = extract<15:8>(v3063)
  t175 = extract<63:56>(v3076)
  t176 = extract<55:48>(v3076)
  t177 = extract<47:40>(v3076)
  t178 = extract<39:32>(v3076)
  t179 = extract<31:24>(v3076)
  t180 = extract<23:16>(v3076)
  t181 = extract<15:8>(v3076)
  t182 = extract<63:56>(v3102)
  t183 = extract<55:48>(v3102)
  t184 = extract<47:40>(v3102)
  t185 = extract<39:32>(v3102)
  t186 = extract<31:24>(v3102)
  t187 = extract<23:16>(v3102)
  t188 = extract<15:8>(v3102)
  t189 = extract<63:56>(v3128)
  t190 = extract<55:48>(v3128)
  t191 = extract<47:40>(v3128)
  t192 = extract<39:32>(v3128)
  t193 = extract<31:24>(v3128)
  t194 = extract<23:16>(v3128)
  t195 = extract<15:8>(v3128)
  t196 = extract<63:56>(v3141)
  t197 = extract<55:48>(v3141)
  t198 = extract<47:40>(v3141)
  t199 = extract<39:32>(v3141)
  t200 = extract<31:24>(v3141)
  t201 = extract<23:16>(v3141)
  t202 = extract<15:8>(v3141)
  t203 = extract<63:56>(v3156)
  t204 = extract<55:48>(v3156)
  t205 = extract<47:40>(v3156)
  t206 = extract<39:32>(v3156)
  t207 = extract<31:24>(v3156)
  t208 = extract<23:16>(v3156)
  t209 = extract<15:8>(v3156)
  t210 = extract<63:56>(v6262)
  t211 = extract<55:48>(v6262)
  t212 = extract<47:40>(v6262)
  t213 = extract<39:32>(v6262)
  t214 = extract<31:24>(v6262)
  t215 = extract<23:16>(v6262)
  t216 = extract<15:8>(v6262)
  t217 = extract<63:56>(v6523)
  t218 = extract<55:48>(v6523)
  t219 = extract<47:40>(v6523)
  t220 = extract<39:32>(v6523)
  t221 = extract<31:24>(v6523)
  t222 = extract<23:16>(v6523)
  t223 = extract<15:8>(v6523)
  t224 = extract<63:56>(v6984)
  t225 = extract<55:48>(v6984)
  t226 = extract<47:40>(v6984)
  t227 = extract<39:32>(v6984)
  t228 = extract<31:24>(v6984)
  t229 = extract<23:16>(v6984)
  t230 = extract<15:8>(v6984)
  t231 = extract<63:56>(v6997)
  t232 = extract<55:48>(v6997)
  t233 = extract<47:40>(v6997)
  t234 = extract<39:32>(v6997)
  t235 = extract<31:24>(v6997)
  t236 = extract<23:16>(v6997)
  t237 = extract<15:8>(v6997)
  t238 = extract<63:56>(v6783)
  t239 = extract<55:48>(v6783)
  t240 = extract<47:40>(v6783)
  t241 = extract<39:32>(v6783)
  t242 = extract<31:24>(v6783)
  t243 = extract<23:16>(v6783)
  t244 = extract<15:8>(v6783)
  t245 = extract<63:56>(v6439)
  t246 = extract<55:48>(v6439)
  t247 = extract<47:40>(v6439)
  t248 = extract<39:32>(v6439)
  t249 = extract<31:24>(v6439)
  t250 = extract<23:16>(v6439)
  t251 = extract<15:8>(v6439)
  t252 = extract<63:56>(v7511)
  t253 = extract<55:48>(v7511)
  t254 = extract<47:40>(v7511)
  t255 = extract<39:32>(v7511)
  t256 = extract<31:24>(v7511)
  t257 = extract<23:16>(v7511)
  t258 = extract<15:8>(v7511)
  t259 = extract<63:56>(v7469)
  t260 = extract<55:48>(v7469)
  t261 = extract<47:40>(v7469)
  t262 = extract<39:32>(v7469)
  t263 = extract<31:24>(v7469)
  t264 = extract<23:16>(v7469)
  t265 = extract<15:8>(v7469)
  t266 = extract<63:56>(v7503)
  t267 = extract<55:48>(v7503)
  t268 = extract<47:40>(v7503)
  t269 = extract<39:32>(v7503)
  t270 = extract<31:24>(v7503)
  t271 = extract<23:16>(v7503)
  t272 = extract<15:8>(v7503)
  t273 = (v7497 & v7646)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a8c4cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1802020a4: mov rbp, rsp
    rbp = v2770;

    // 0x1802020ae: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1802020b6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1802020c2: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1802020d1: mov rdi, r12
    rdi = v2673;

    // 0x1802020d4: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1802020e3: sub r8, rcx
    r8 = t1;

    // 0x180202120: mov r9, rsi
    r9 = v2897;

    // 0x18020213a: mov r15, rsi
    r15 = v2929;

    // 0x180202165: imul r8, rax
    r8 = v2837;

    // 0x180202169: mov rsi, rax
    rsi = v2990;

    // 0x180202170: mov rax, rdi
    rax = v2831;

    // 0x18020217a: mov rdi, qword ptr [rdi + 0x38]
    rdi = v2050;

    // 0x180202182: mov rbx, qword ptr [rax + 0x50]
    rbx = v2234;

    // 0x180202186: mov rdi, qword ptr [rax + 0x78]
    rdi = v2048;

    // 0x180202191: mov rdi, qword ptr [rax + 0x80]
    rdi = v2049;

    // 0x18020219f: mov r13, qword ptr [rax + 0xa0]
    r13 = v2055;

    // 0x1802021ad: mov rdi, qword ptr [rax + 0xb8]
    rdi = v2054;

    // 0x1802021b8: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2398;

    // 0x1802021c3: mov rdi, qword ptr [rax + 0xc8]
    rdi = v2051;

    // 0x1802021df: mov rdi, qword ptr [rax + 0x120]
    rdi = v2058;

    // 0x1802021ea: mov rdi, qword ptr [rax + 0x138]
    rdi = v2053;

    // 0x1802021f5: mov rdi, qword ptr [rax + 0x170]
    rdi = v2411;

    // 0x1802021fc: mov rax, qword ptr [rax + 0x178]
    rax = v2057;

    // 0x18020220b: mov r9, rax
    r9 = v3169;

    // 0x180202233: or r9, r8
    r9 = v3195;

    // 0x180202240: mov r14, rax
    r14 = v3169;

    // 0x18020224f: mov r15, rcx
    r15 = v2835;

    // 0x18020225d: mov r11, rax
    r11 = v3169;

    // 0x18020226f: or r11, r10
    r11 = v3243;

    // 0x180202275: add r9, r15
    r9 = v3225;

    // 0x180202278: sub r11, r15
    r11 = v3314;

    // 0x1802022b9: add r14, r15
    r14 = v3384;

    // 0x1802022ff: add r10, r11
    r10 = v3457;

    // 0x180202302: mov r9, r13
    r9 = v3063;

    // 0x180202305: sub r9, rcx
    r9 = t2;

    // 0x180202308: imul r9, rsi
    r9 = v3479;

    // 0x18020231d: mov r9, rcx
    r9 = v2835;

    // 0x180202323: mov r11, r9
    r11 = v3513;

    // 0x18020234a: sub r11, r14
    r11 = v3554;

    // 0x18020235d: add r10, r14
    r10 = v3580;

    // 0x180202364: add r10, r15
    r10 = v3588;

    // 0x1802023b0: add r15, rax
    r15 = v3657;

    // 0x1802023eb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2897;

    // 0x1802023ef: imul r10, rsi
    r10 = v3729;

    // 0x180202428: sub r11, r14
    r11 = v3791;

    // 0x180202442: add r10, r14
    r10 = v3817;

    // 0x180202449: add r10, r15
    r10 = v3836;

    // 0x180202459: mov r14, rdi
    r14 = v3154;

    // 0x1802024ab: mov r11, r8
    r11 = v3269;

    // 0x1802024b2: mov r14, r13
    r14 = v3915;

    // 0x1802024b5: sub r14, r11
    r14 = v3961;

    // 0x1802024c0: add r11, rax
    r11 = v3936;

    // 0x1802024c3: add r11, r14
    r11 = v3986;

    // 0x1802024f1: imul r11, rsi
    r11 = v4034;

    // 0x1802024f5: mov r13, rsi
    r13 = v3737;

    // 0x18020250c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3156;

    // 0x180202510: mov r9, rsi
    r9 = v4068;

    // 0x180202513: sub r9, rcx
    r9 = t3;

    // 0x180202516: imul r9, qword ptr [rbp - 0x30]
    r9 = v4072;

    // 0x18020251b: mov rax, qword ptr [r9 + rcx]
    rax = v3469;

    // 0x180202533: sub rcx, rsi
    rcx = t4;

    // 0x180202536: mov rax, rsi
    rax = v4068;

    // 0x180202539: sub rcx, r11
    rcx = t5;

    // 0x180202546: add rsi, rcx
    rsi = t6;

    // 0x18020255d: sub rcx, rsi
    rcx = v4147;

    // 0x18020256d: add r11, rax
    r11 = t7;

    // 0x180202570: add r11, rsi
    r11 = v4173;

    // 0x18020257d: mov rsi, r15
    rsi = v4066;

    // 0x180202580: xor rsi, rax
    rsi = v4189;

    // 0x180202587: mov rcx, rsi
    rcx = v4200;

    // 0x18020258e: mov r9, rsi
    r9 = v4200;

    // 0x18020259c: add r11, r8
    r11 = v4181;

    // 0x1802025a6: mov rbx, r9
    rbx = v4248;

    // 0x1802025b3: mov r8, r15
    r8 = v4066;

    // 0x1802025b6: xor r8, rax
    r8 = v4254;

    // 0x1802025bd: mov rcx, r8
    rcx = v4265;

    // 0x1802025c4: mov rsi, r8
    rsi = v4265;

    // 0x1802025cb: shr rsi, cl
    rsi = v4280;

    // 0x1802025d8: mov r10, r15
    r10 = v4066;

    // 0x1802025db: xor r10, r9
    r10 = v4294;

    // 0x1802025e2: mov rcx, r10
    rcx = v4305;

    // 0x1802025e9: mov r14, r10
    r14 = v4305;

    // 0x180202645: mov r10, r15
    r10 = v4066;

    // 0x180202648: xor r10, r8
    r10 = v4420;

    // 0x18020264f: mov rcx, r10
    rcx = v4442;

    // 0x180202656: mov r14, r10
    r14 = v4442;

    // 0x180202697: mov r10, r15
    r10 = v4066;

    // 0x18020269a: xor r10, r9
    r10 = v4534;

    // 0x1802026a1: mov rcx, r10
    rcx = v4545;

    // 0x1802026a8: mov r14, r10
    r14 = v4545;

    // 0x1802026e5: mov r10, rdi
    r10 = v3154;

    // 0x1802026e8: xor r10, rsi
    r10 = v4631;

    // 0x1802026ef: mov rcx, r10
    rcx = v4642;

    // 0x1802026f6: mov r9, r10
    r9 = v4642;

    // 0x180202718: mov r10, rdi
    r10 = v3154;

    // 0x18020271b: xor r10, r8
    r10 = v4700;

    // 0x180202722: mov rcx, r10
    rcx = v4711;

    // 0x180202729: mov rsi, r10
    rsi = v4711;

    // 0x18020274a: mov rbx, rcx
    rbx = v4760;

    // 0x18020275e: mov r9, rdi
    r9 = v3154;

    // 0x180202761: xor r9, r8
    r9 = v4780;

    // 0x180202768: mov rcx, r9
    rcx = v4791;

    // 0x18020276f: mov r10, r9
    r10 = v4791;

    // 0x18020279b: mov rdx, r13
    rdx = v4046;

    // 0x1802027ad: sub r8, rax
    r8 = v4873;

    // 0x1802027b7: imul r8, rcx
    r8 = v4875;

    // 0x1802027bb: mov rcx, rbx
    rcx = v4767;

    // 0x1802027d2: mov r10, rdi
    r10 = v3154;

    // 0x1802027d5: xor r10, rdx
    r10 = v4918;

    // 0x1802027dc: mov rcx, r10
    rcx = v4929;

    // 0x1802027e3: mov r14, r10
    r14 = v4929;

    // 0x180202810: mov rbx, rcx
    rbx = v5003;

    // 0x18020281d: mov r10, rdi
    r10 = v3154;

    // 0x180202820: xor r10, rdx
    r10 = v5007;

    // 0x180202827: mov rcx, r10
    rcx = v5018;

    // 0x18020282e: mov r14, r10
    r14 = v5018;

    // 0x18020284c: add r8, rax
    r8 = v4896;

    // 0x180202869: mov rsi, rdi
    rsi = v3154;

    // 0x18020286c: xor rsi, rdx
    rsi = v5111;

    // 0x180202873: mov rcx, rsi
    rcx = v5122;

    // 0x18020287a: mov rax, rsi
    rax = v5122;

    // 0x180202888: add r15, r8
    r15 = v5085;

    // 0x18020289c: mov r8, rdi
    r8 = v3154;

    // 0x18020289f: xor r8, rsi
    r8 = v5174;

    // 0x1802028a6: mov rcx, r8
    rcx = v5185;

    // 0x1802028ad: mov rdx, r8
    rdx = v5185;

    // 0x1802028cb: mov r8, rdi
    r8 = v3154;

    // 0x1802028ce: xor r8, rsi
    r8 = v5232;

    // 0x1802028d5: mov rcx, r8
    rcx = v5243;

    // 0x1802028dc: mov r10, r8
    r10 = v5243;

    // 0x18020290d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2929;

    // 0x180202943: mov r8, rdi
    r8 = v3154;

    // 0x180202946: xor r8, rsi
    r8 = v5362;

    // 0x18020294d: mov rcx, r8
    rcx = v5373;

    // 0x180202954: mov r13, r8
    r13 = v5373;

    // 0x180202983: mov r8, rsi
    r8 = v5436;

    // 0x180202994: xor rdi, rdx
    rdi = v5456;

    // 0x18020299b: mov rcx, rdi
    rcx = v5465;

    // 0x1802029a2: mov rsi, rdi
    rsi = v5465;

    // 0x1802029a9: shr rsi, cl
    rsi = v5480;

    // 0x1802029bd: mov rax, rsi
    rax = v5505;

    // 0x1802029c3: sub rax, r14
    rax = v5525;

    // 0x1802029dd: mov r13, qword ptr [rbp - 0x20]
    r13 = v3169;

    // 0x1802029e1: mov rax, r13
    rax = v5553;

    // 0x1802029e4: xor rax, r9
    rax = v5551;

    // 0x1802029eb: mov rcx, rax
    rcx = v5564;

    // 0x1802029f2: mov rdx, rax
    rdx = v5564;

    // 0x180202a09: mov rax, r13
    rax = v5553;

    // 0x180202a0c: xor rax, rdi
    rax = v5600;

    // 0x180202a13: mov rcx, rax
    rcx = v5611;

    // 0x180202a1a: mov rsi, rax
    rsi = v5611;

    // 0x180202a3c: mov rdi, r13
    rdi = v5553;

    // 0x180202a3f: xor rdi, rax
    rdi = v5662;

    // 0x180202a46: mov rcx, rdi
    rcx = v5673;

    // 0x180202a4d: mov r9, rdi
    r9 = v5673;

    // 0x180202a91: mov r12, qword ptr [rbp - 0x38]
    r12 = v2862;

    // 0x180202a9c: add r8, r15
    r8 = v5155;

    // 0x180202ac9: mov rdx, r13
    rdx = v5553;

    // 0x180202acc: xor rdx, r9
    rdx = v5823;

    // 0x180202ad3: mov rcx, rdx
    rcx = v5834;

    // 0x180202ada: mov rax, rdx
    rax = v5834;

    // 0x180202b17: mov rdi, rdx
    rdi = v5913;

    // 0x180202b24: mov rdx, r13
    rdx = v5553;

    // 0x180202b27: xor rdx, rax
    rdx = v5922;

    // 0x180202b2e: mov rcx, rdx
    rcx = v5933;

    // 0x180202b35: mov r9, rdx
    r9 = v5933;

    // 0x180202b4d: mov rax, r9
    rax = v5973;

    // 0x180202b53: sub rax, r14
    rax = v5993;

    // 0x180202b56: sub rax, rbx
    rax = v6001;

    // 0x180202b59: sub rax, r10
    rax = v6009;

    // 0x180202b6d: add r8, r10
    r8 = v6035;

    // 0x180202b85: add rax, rdx
    rax = v6053;

    // 0x180202b8c: mov rax, qword ptr [rbp - 0x48]
    rax = v3022;

    // 0x180202b90: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3076;

    // 0x180202b94: sub rax, rcx
    rax = t8;

    // 0x180202b97: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4671;

    // 0x180202b9f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5049;

    // 0x180202ba3: or r9, qword ptr [rbp - 0x30]
    r9 = v4883;

    // 0x180202ba7: add rcx, rdx
    rcx = v6097;

    // 0x180202baa: sub r11, rcx
    r11 = t9;

    // 0x180202bad: mov rsi, r9
    rsi = v6115;

    // 0x180202bb4: imul rsi, r11
    rsi = v6130;

    // 0x180202bb8: add rdx, rsi
    rdx = v6151;

    // 0x180202bbb: sub rax, rdx
    rax = t10;

    // 0x180202bbe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3128;

    // 0x180202bc2: sub rdx, rcx
    rdx = t11;

    // 0x180202bc5: sub rdx, rsi
    rdx = t12;

    // 0x180202bc8: mov r12, qword ptr [rbp - 0x88]
    r12 = v5329;

    // 0x180202bd3: sub rax, rdx
    rax = v6163;

    // 0x180202bd6: add rdx, rsi
    rdx = v6151;

    // 0x180202bd9: sub r11, rdx
    r11 = t13;

    // 0x180202bdc: add rdx, rcx
    rdx = t14;

    // 0x180202bdf: mov r14, qword ptr [rbp - 0x80]
    r14 = v5436;

    // 0x180202be7: sub r11, rax
    r11 = v6211;

    // 0x180202bea: add rdx, rax
    rdx = v6219;

    // 0x180202bed: or rdi, qword ptr [rbp - 0x10]
    rdi = v5797;

    // 0x180202bf5: mov r15, rdi
    r15 = v6249;

    // 0x180202bf8: add rdx, r11
    rdx = v6241;

    // 0x180202bff: mov rax, qword ptr [rbp - 0xa0]
    rax = v4616;

    // 0x180202c0d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4407;

    // 0x180202c14: or r8, r9
    r8 = v6290;

    // 0x180202c27: or rdi, qword ptr [rbp - 0x120]
    rdi = v2961;

    // 0x180202c38: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2833;

    // 0x180202c4c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3089;

    // 0x180202c56: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2818;

    // 0x180202c5d: sub rcx, rdx
    rcx = t15;

    // 0x180202c60: sub rcx, r10
    rcx = t16;

    // 0x180202c6d: add r11, rcx
    r11 = t17;

    // 0x180202c70: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3141;

    // 0x180202c74: mov rax, qword ptr [rbp - 0x128]
    rax = v3037;

    // 0x180202c7b: sub rcx, rax
    rcx = t18;

    // 0x180202c7e: imul r8, rcx
    r8 = v6398;

    // 0x180202c82: or rdi, r14
    rdi = v6328;

    // 0x180202c89: or rdi, r15
    rdi = v6410;

    // 0x180202c8c: imul r11, rdi
    r11 = v6386;

    // 0x180202c90: add r11, r9
    r11 = t19;

    // 0x180202c93: sub r9, rax
    r9 = t20;

    // 0x180202c96: sub r9, r8
    r9 = t21;

    // 0x180202c9d: add r9, r8
    r9 = v6406;

    // 0x180202ca0: add rax, r9
    rax = t22;

    // 0x180202ca3: sub rcx, r9
    rcx = t23;

    // 0x180202ca6: neg r9
    r9 = t24;

    // 0x180202cad: add rax, r9
    rax = v6475;

    // 0x180202cb0: sub rcx, r9
    rcx = v6483;

    // 0x180202cb7: add rcx, rax
    rcx = v6503;

    // 0x180202ccb: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3050;

    // 0x180202cd2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4066;

    // 0x180202cd9: sub rsi, rcx
    rsi = v6551;

    // 0x180202cdc: mov r8, qword ptr [rbp - 0x18]
    r8 = v4671;

    // 0x180202ce0: mov r9, r8
    r9 = v6563;

    // 0x180202ce7: add rcx, r9
    rcx = v6567;

    // 0x180202cea: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3657;

    // 0x180202cf1: sub r15, rcx
    r15 = v6579;

    // 0x180202cf4: mov r13, qword ptr [rbp - 0x48]
    r13 = v6115;

    // 0x180202cf8: imul r15, r13
    r15 = v6581;

    // 0x180202cfc: add r9, r15
    r9 = v6591;

    // 0x180202cff: sub rsi, r9
    rsi = t25;

    // 0x180202d06: mov rbx, r9
    rbx = v6611;

    // 0x180202d09: sub rbx, rcx
    rbx = v6613;

    // 0x180202d0c: mov rdx, rcx
    rdx = v6571;

    // 0x180202d23: sub rsi, rbx
    rsi = v6603;

    // 0x180202d2a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3619;

    // 0x180202d31: sub rcx, rdx
    rcx = v6659;

    // 0x180202d37: sub rcx, rbx
    rcx = v6669;

    // 0x180202d3a: sub rcx, rsi
    rcx = v6677;

    // 0x180202d4a: add r15, rdx
    r15 = v6591;

    // 0x180202d4d: add r15, rbx
    r15 = v6703;

    // 0x180202d50: add r15, rsi
    r15 = v6711;

    // 0x180202d53: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6260;

    // 0x180202d5b: add r15, rax
    r15 = v6719;

    // 0x180202d5e: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3063;

    // 0x180202d65: sub rbx, qword ptr [rbp - 0x60]
    rbx = t26;

    // 0x180202d69: sub rbx, r10
    rbx = t27;

    // 0x180202d76: add r10, rbx
    r10 = t28;

    // 0x180202d79: imul r10, rdi
    r10 = v6761;

    // 0x180202d8a: add r9, r10
    r9 = t29;

    // 0x180202d8d: mov r10, qword ptr [rbp - 0x148]
    r10 = v3102;

    // 0x180202d94: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3115;

    // 0x180202d9b: sub r10, rbx
    r10 = t30;

    // 0x180202da2: add rbx, r8
    rbx = v6793;

    // 0x180202da5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4084;

    // 0x180202daf: imul r13, rax
    r13 = v6817;

    // 0x180202db3: add r8, r13
    r8 = v6825;

    // 0x180202db6: sub r10, r8
    r10 = t31;

    // 0x180202db9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2805;

    // 0x180202dc0: sub rdx, rbx
    rdx = t32;

    // 0x180202dc3: sub rdx, r13
    rdx = t33;

    // 0x180202dca: sub r10, rdx
    r10 = v6837;

    // 0x180202dcd: add rdx, r13
    rdx = v6825;

    // 0x180202dda: sub rax, r10
    rax = v6883;

    // 0x180202ddd: add rdx, r10
    rdx = v6891;

    // 0x180202de4: add rdx, rax
    rdx = v6911;

    // 0x180202de7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4985;

    // 0x180202df5: mov rax, r14
    rax = v6227;

    // 0x180202df8: or rax, r12
    rax = v6189;

    // 0x180202dfb: mov r10, r12
    r10 = v6189;

    // 0x180202e01: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6306;

    // 0x180202e0f: mov r12, qword ptr [rbp - 0x150]
    r12 = v2831;

    // 0x180202e16: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6076;

    // 0x180202e1e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6262;

    // 0x180202e27: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6523;

    // 0x180202e5b: or rdx, rax
    rdx = v6942;

    // 0x180202e66: mov rax, qword ptr [rbp - 0xf8]
    rax = v3915;

    // 0x180202e6d: sub rax, rdx
    rax = v7083;

    // 0x180202e74: add rdx, qword ptr [rbp - 0x100]
    rdx = v3936;

    // 0x180202e7b: add rdx, rax
    rdx = v7097;

    // 0x180202e86: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4356;

    // 0x180202e8d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5505;

    // 0x180202ea8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5973;

    // 0x180202eaf: sub rdx, rax
    rdx = v7152;

    // 0x180202eb2: mov rsi, rdx
    rsi = v7160;

    // 0x180202ec6: add rcx, rax
    rcx = v7180;

    // 0x180202ed6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5920;

    // 0x180202ede: add rax, rdx
    rax = v7198;

    // 0x180202ef3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4671;

    // 0x180202f13: add rdx, rsi
    rdx = v7245;

    // 0x180202f16: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7247;

    // 0x180202f30: sub rsi, rdi
    rsi = v7259;

    // 0x180202f44: sub rsi, r8
    rsi = v7281;

    // 0x180202f58: sub rsi, r9
    rsi = v7303;

    // 0x180202f6d: sub rsi, r10
    rsi = v7325;

    // 0x180202f81: add rax, qword ptr [rbp - 0x110]
    rax = v3035;

    // 0x180202f8b: add rax, rdi
    rax = v7377;

    // 0x180202f8e: add rax, r8
    rax = v7385;

    // 0x180202f91: add rax, r9
    rax = v7393;

    // 0x180202f94: add rax, r10
    rax = v7401;

    // 0x180202f97: add rax, r11
    rax = v7409;

    // 0x180202fb2: pop rbp
    rbp = v2057;

    // 0x1803fea8b: mov rsp, r12
    rsp = v6969;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6984;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6997;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6733;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6783;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6923;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6439;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v7105;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7485;

    // 0x18014a178: mov rax, rcx
    rax = v7483;

    // 0x18014a185: mov rsi, rcx
    rsi = v7483;

    // 0x18014a188: imul rsi, r11
    rsi = t34;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7591;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t35;

    // 0x18014a193: mov rcx, rsi
    rcx = v7591;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t36;

    // 0x18014a19a: shr rdx, cl
    rdx = t37;

    // 0x18014a19d: xor rdx, rsi
    rdx = t38;

    // 0x18014a1a0: imul rdx, r11
    rdx = t39;

    // 0x18014a1a4: xor rdx, rax
    rdx = t40;

    // 0x18014a1b1: imul rax, rdx
    rax = t41;

    // 0x18014a1bf: xor rcx, rax
    rcx = t42;

    // 0x18014a1d1: imul rdx, rax
    rdx = t43;

    // 0x18014a1df: xor rsi, rdx
    rsi = t44;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7646;

    // 0x18014a1ea: mov rax, r11
    rax = v7676;

    // 0x18014a1ed: mul r10
    rax = t45;
    rdx = t46;

    // 0x18014a1f0: div r8
    rax = t47;
    rdx = t48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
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
    *(uint8_t*)0x7fff001fee7f = t56;
    *(uint8_t*)0x7fff001fee7e = t57;
    *(uint8_t*)0x7fff001fee7d = t58;
    *(uint8_t*)0x7fff001fee7c = t59;
    *(uint8_t*)0x7fff001fee7b = t60;
    *(uint8_t*)0x7fff001fee7a = t61;
    *(uint8_t*)0x7fff001fee79 = t62;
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
    *(uint8_t*)0x7fff001fee27 = t63;
    *(uint8_t*)0x7fff001fee26 = t64;
    *(uint8_t*)0x7fff001fee25 = t65;
    *(uint8_t*)0x7fff001fee24 = t66;
    *(uint8_t*)0x7fff001fee23 = t67;
    *(uint8_t*)0x7fff001fee22 = t68;
    *(uint8_t*)0x7fff001fee21 = t69;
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
    *(uint8_t*)0x7fff001feebf = t70;
    *(uint8_t*)0x7fff001feebe = t71;
    *(uint8_t*)0x7fff001feebd = t72;
    *(uint8_t*)0x7fff001feebc = t73;
    *(uint8_t*)0x7fff001feebb = t74;
    *(uint8_t*)0x7fff001feeba = t75;
    *(uint8_t*)0x7fff001feeb9 = t76;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t77;
    *(uint8_t*)0x7fff001feec6 = t78;
    *(uint8_t*)0x7fff001feec5 = t79;
    *(uint8_t*)0x7fff001feec4 = t80;
    *(uint8_t*)0x7fff001feec3 = t81;
    *(uint8_t*)0x7fff001feec2 = t82;
    *(uint8_t*)0x7fff001feec1 = t83;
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
    *(uint8_t*)0x7fff001feee7 = t84;
    *(uint8_t*)0x7fff001feee6 = t85;
    *(uint8_t*)0x7fff001feee5 = t86;
    *(uint8_t*)0x7fff001feee4 = t87;
    *(uint8_t*)0x7fff001feee3 = t88;
    *(uint8_t*)0x7fff001feee2 = t89;
    *(uint8_t*)0x7fff001feee1 = t90;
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
    *(uint8_t*)0x7fff001feeff = t91;
    *(uint8_t*)0x7fff001feefe = t92;
    *(uint8_t*)0x7fff001feefd = t93;
    *(uint8_t*)0x7fff001feefc = t94;
    *(uint8_t*)0x7fff001feefb = t95;
    *(uint8_t*)0x7fff001feefa = t96;
    *(uint8_t*)0x7fff001feef9 = t97;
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
    *(uint8_t*)0x7fff001fef0f = t98;
    *(uint8_t*)0x7fff001fef0e = t99;
    *(uint8_t*)0x7fff001fef0d = t100;
    *(uint8_t*)0x7fff001fef0c = t101;
    *(uint8_t*)0x7fff001fef0b = t102;
    *(uint8_t*)0x7fff001fef0a = t103;
    *(uint8_t*)0x7fff001fef09 = t104;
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
    *(uint8_t*)0x7fff001fef37 = t105;
    *(uint8_t*)0x7fff001fef36 = t106;
    *(uint8_t*)0x7fff001fef35 = t107;
    *(uint8_t*)0x7fff001fef34 = t108;
    *(uint8_t*)0x7fff001fef33 = t109;
    *(uint8_t*)0x7fff001fef32 = t110;
    *(uint8_t*)0x7fff001fef31 = t111;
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
    *(uint8_t*)0x7fff001fef67 = t112;
    *(uint8_t*)0x7fff001fef66 = t113;
    *(uint8_t*)0x7fff001fef65 = t114;
    *(uint8_t*)0x7fff001fef64 = t115;
    *(uint8_t*)0x7fff001fef63 = t116;
    *(uint8_t*)0x7fff001fef62 = t117;
    *(uint8_t*)0x7fff001fef61 = t118;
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
    *(uint8_t*)0x7fff001fef7f = t119;
    *(uint8_t*)0x7fff001fef7e = t120;
    *(uint8_t*)0x7fff001fef7d = t121;
    *(uint8_t*)0x7fff001fef7c = t122;
    *(uint8_t*)0x7fff001fef7b = t123;
    *(uint8_t*)0x7fff001fef7a = t124;
    *(uint8_t*)0x7fff001fef79 = t125;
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
    *(uint8_t*)0x7fff001fefbf = t126;
    *(uint8_t*)0x7fff001fefbe = t127;
    *(uint8_t*)0x7fff001fefbd = t128;
    *(uint8_t*)0x7fff001fefbc = t129;
    *(uint8_t*)0x7fff001fefbb = t130;
    *(uint8_t*)0x7fff001fefba = t131;
    *(uint8_t*)0x7fff001fefb9 = t132;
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

    // 0x1803fae37: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a8c4dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a8c4ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1802020a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1802020b2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x19;
    *(uint8_t*)0x7fff001fedce = 0xcc;
    *(uint8_t*)0x7fff001fedcd = 0xc2;
    *(uint8_t*)0x7fff001fedcc = 0x3d;
    *(uint8_t*)0x7fff001fedcb = 0xa6;
    *(uint8_t*)0x7fff001fedca = 0x5a;
    *(uint8_t*)0x7fff001fedc9 = 0x5b;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1802020bb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t133;
    *(uint8_t*)0x7fff001fecde = t134;
    *(uint8_t*)0x7fff001fecdd = t135;
    *(uint8_t*)0x7fff001fecdc = t136;
    *(uint8_t*)0x7fff001fecdb = t137;
    *(uint8_t*)0x7fff001fecda = t138;
    *(uint8_t*)0x7fff001fecd9 = t139;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x1802020ca: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t140;
    *(uint8_t*)0x7fff001fecfe = t141;
    *(uint8_t*)0x7fff001fecfd = t142;
    *(uint8_t*)0x7fff001fecfc = t143;
    *(uint8_t*)0x7fff001fecfb = t144;
    *(uint8_t*)0x7fff001fecfa = t145;
    *(uint8_t*)0x7fff001fecf9 = t146;
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x1802020f2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbc5e8a66ad42b60a;

    // 0x180202102: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1589eed832b63cd3;

    // 0x180202109: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180202119: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1589eed832b63cd4;

    // 0x180202123: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x180202133: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd4f902fcb82be562;

    // 0x18020213d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x18020214d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd4f902fcb82be561;

    // 0x180202154: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2961;

    // 0x18020216c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2990;

    // 0x180202173: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2831;

    // 0x18020217e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t147;
    *(uint8_t*)0x7fff001fedee = t148;
    *(uint8_t*)0x7fff001feded = t149;
    *(uint8_t*)0x7fff001fedec = t150;
    *(uint8_t*)0x7fff001fedeb = t151;
    *(uint8_t*)0x7fff001fedea = t152;
    *(uint8_t*)0x7fff001fede9 = t153;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x18020218a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t154;
    *(uint8_t*)0x7fff001fed0e = t155;
    *(uint8_t*)0x7fff001fed0d = t156;
    *(uint8_t*)0x7fff001fed0c = t157;
    *(uint8_t*)0x7fff001fed0b = t158;
    *(uint8_t*)0x7fff001fed0a = t159;
    *(uint8_t*)0x7fff001fed09 = t160;
    *(uint64_t*)0x7fff001fed08 = v3037;

    // 0x180202198: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t161;
    *(uint8_t*)0x7fff001fed06 = t162;
    *(uint8_t*)0x7fff001fed05 = t163;
    *(uint8_t*)0x7fff001fed04 = t164;
    *(uint8_t*)0x7fff001fed03 = t165;
    *(uint8_t*)0x7fff001fed02 = t166;
    *(uint8_t*)0x7fff001fed01 = t167;
    *(uint64_t*)0x7fff001fed00 = v3050;

    // 0x1802021a6: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t168;
    *(uint8_t*)0x7fff001fed1e = t169;
    *(uint8_t*)0x7fff001fed1d = t170;
    *(uint8_t*)0x7fff001fed1c = t171;
    *(uint8_t*)0x7fff001fed1b = t172;
    *(uint8_t*)0x7fff001fed1a = t173;
    *(uint8_t*)0x7fff001fed19 = t174;
    *(uint64_t*)0x7fff001fed18 = v3063;

    // 0x1802021b4: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t175;
    *(uint8_t*)0x7fff001fedf6 = t176;
    *(uint8_t*)0x7fff001fedf5 = t177;
    *(uint8_t*)0x7fff001fedf4 = t178;
    *(uint8_t*)0x7fff001fedf3 = t179;
    *(uint8_t*)0x7fff001fedf2 = t180;
    *(uint8_t*)0x7fff001fedf1 = t181;
    *(uint64_t*)0x7fff001fedf0 = v3076;

    // 0x1802021bf: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3089;

    // 0x1802021ca: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t182;
    *(uint8_t*)0x7fff001fecee = t183;
    *(uint8_t*)0x7fff001feced = t184;
    *(uint8_t*)0x7fff001fecec = t185;
    *(uint8_t*)0x7fff001feceb = t186;
    *(uint8_t*)0x7fff001fecea = t187;
    *(uint8_t*)0x7fff001fece9 = t188;
    *(uint64_t*)0x7fff001fece8 = v3102;

    // 0x1802021d8: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3115;

    // 0x1802021e6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t189;
    *(uint8_t*)0x7fff001fede6 = t190;
    *(uint8_t*)0x7fff001fede5 = t191;
    *(uint8_t*)0x7fff001fede4 = t192;
    *(uint8_t*)0x7fff001fede3 = t193;
    *(uint8_t*)0x7fff001fede2 = t194;
    *(uint8_t*)0x7fff001fede1 = t195;
    *(uint64_t*)0x7fff001fede0 = v3128;

    // 0x1802021f1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t196;
    *(uint8_t*)0x7fff001fedde = t197;
    *(uint8_t*)0x7fff001feddd = t198;
    *(uint8_t*)0x7fff001feddc = t199;
    *(uint8_t*)0x7fff001feddb = t200;
    *(uint8_t*)0x7fff001fedda = t201;
    *(uint8_t*)0x7fff001fedd9 = t202;
    *(uint64_t*)0x7fff001fedd8 = v3141;

    // 0x180202203: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t203;
    *(uint8_t*)0x7fff001fee1e = t204;
    *(uint8_t*)0x7fff001fee1d = t205;
    *(uint8_t*)0x7fff001fee1c = t206;
    *(uint8_t*)0x7fff001fee1b = t207;
    *(uint8_t*)0x7fff001fee1a = t208;
    *(uint8_t*)0x7fff001fee19 = t209;
    *(uint64_t*)0x7fff001fee18 = v3156;

    // 0x180202216: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3169;

    // 0x180202227: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180202264: cmp r10, r14
    *(bytes<0>*)<sym> = v3243;

    // 0x1802022c0: mov qword ptr [r11 + r9], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0x11;
    *(uint64_t*)0x18 = v3396;

    // 0x18020230c: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7 = 0xb0;
    *(uint8_t*)0x6 = 0x7c;
    *(uint8_t*)0x5 = 0x3b;
    *(uint8_t*)0x4 = 0x37;
    *(uint8_t*)0x3 = 0xb2;
    *(uint8_t*)0x2 = 0x4c;
    *(uint8_t*)0x1 = 0x9e;
    *(uint64_t*)0x0 = v3469;

    // 0x180202381: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xfb;
    *(uint8_t*)0x7fff001fed2e = 0x9f;
    *(uint8_t*)0x7fff001fed2d = 0xa8;
    *(uint8_t*)0x7fff001fed2c = 0xc1;
    *(uint8_t*)0x7fff001fed2b = 0x34;
    *(uint8_t*)0x7fff001fed2a = 0x56;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v3619;

    // 0x1802023a5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x49;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0xe;
    *(uint64_t*)0x7fff001fed48 = v3657;

    // 0x1802023bd: mov qword ptr [r11 + r10], r15
    *(uint8_t*)0x18033101f = 0x0;
    *(uint8_t*)0x18033101e = 0x0;
    *(uint8_t*)0x18033101d = 0x0;
    *(uint8_t*)0x18033101c = 0x0;
    *(uint8_t*)0x18033101b = 0x49;
    *(uint8_t*)0x18033101a = 0x28;
    *(uint8_t*)0x180331019 = 0xe;
    *(uint64_t*)0x180331018 = v3680;

    // 0x18020243b: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3035;

    // 0x18020246c: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x7e;
    *(uint8_t*)0x7fff001fed42 = 0x29;
    *(uint8_t*)0x7fff001fed41 = 0xf4;
    *(uint64_t*)0x7fff001fed40 = v3877;

    // 0x180202490: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x51;
    *(uint8_t*)0x7fff001fed3e = 0xd3;
    *(uint8_t*)0x7fff001fed3d = 0x7e;
    *(uint8_t*)0x7fff001fed3c = 0x1a;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0xeb;
    *(uint8_t*)0x7fff001fed39 = 0x87;
    *(uint64_t*)0x7fff001fed38 = v3915;

    // 0x1802024a4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x81;
    *(uint8_t*)0x7fff001fed32 = 0xd6;
    *(uint8_t*)0x7fff001fed31 = 0xb;
    *(uint64_t*)0x7fff001fed30 = v3936;

    // 0x1802024bc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2862;

    // 0x1802024d0: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x180331027 = 0x0;
    *(uint8_t*)0x180331026 = 0x0;
    *(uint8_t*)0x180331025 = 0x0;
    *(uint8_t*)0x180331024 = 0x0;
    *(uint8_t*)0x180331023 = 0x81;
    *(uint8_t*)0x180331022 = 0xd6;
    *(uint8_t*)0x180331021 = 0xb;
    *(uint64_t*)0x180331020 = v3994;

    // 0x18020251f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb0;
    *(uint8_t*)0x7fff001fed56 = 0x7c;
    *(uint8_t*)0x7fff001fed55 = 0x3b;
    *(uint8_t*)0x7fff001fed54 = 0x37;
    *(uint8_t*)0x7fff001fed53 = 0xb2;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x9e;
    *(uint64_t*)0x7fff001fed50 = v4084;

    // 0x180202604: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x7c;
    *(uint8_t*)0x7fff001fed5e = 0x99;
    *(uint8_t*)0x7fff001fed5d = 0xc7;
    *(uint8_t*)0x7fff001fed5c = 0x59;
    *(uint8_t*)0x7fff001fed5b = 0xc8;
    *(uint8_t*)0x7fff001fed5a = 0xe6;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v4356;

    // 0x18020262d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4407;

    // 0x18020263e: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4066;

    // 0x18020267c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4505;

    // 0x1802026ca: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3d5efcb18b6eb8fb;

    // 0x1802026d1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4616;

    // 0x180202703: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4671;

    // 0x18020274d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x9e;
    *(uint8_t*)0x7fff001fed6e = 0x5f;
    *(uint8_t*)0x7fff001fed6d = 0xca;
    *(uint8_t*)0x7fff001fed6c = 0x66;
    *(uint8_t*)0x7fff001fed6b = 0x84;
    *(uint8_t*)0x7fff001fed6a = 0xe1;
    *(uint8_t*)0x7fff001fed69 = 0xcf;
    *(uint64_t*)0x7fff001fed68 = v4760;

    // 0x180202790: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xba;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0xf8;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x1d;
    *(uint8_t*)0x7fff001fed72 = 0x52;
    *(uint8_t*)0x7fff001fed71 = 0x5f;
    *(uint64_t*)0x7fff001fed70 = v4840;

    // 0x1802027b3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4883;

    // 0x180202806: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xc4;
    *(uint8_t*)0x7fff001fed7e = 0xfd;
    *(uint8_t*)0x7fff001fed7d = 0xae;
    *(uint8_t*)0x7fff001fed7c = 0xee;
    *(uint8_t*)0x7fff001fed7b = 0xd5;
    *(uint8_t*)0x7fff001fed7a = 0x2b;
    *(uint8_t*)0x7fff001fed79 = 0x10;
    *(uint64_t*)0x7fff001fed78 = v4985;

    // 0x18020283e: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5049;

    // 0x180202925: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5329;

    // 0x180202972: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8bb43573b2608e7e;

    // 0x180202986: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5436;

    // 0x1802029b6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x44;
    *(uint8_t*)0x7fff001fed9e = 0xe2;
    *(uint8_t*)0x7fff001fed9d = 0x68;
    *(uint8_t*)0x7fff001fed9c = 0x7b;
    *(uint8_t*)0x7fff001fed9b = 0x3;
    *(uint8_t*)0x7fff001fed9a = 0xbe;
    *(uint8_t*)0x7fff001fed99 = 0xc5;
    *(uint64_t*)0x7fff001fed98 = v5505;

    // 0x180202a7f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x7c;
    *(uint8_t*)0x7fff001feda6 = 0xd0;
    *(uint8_t*)0x7fff001feda5 = 0x4a;
    *(uint8_t*)0x7fff001feda4 = 0xcf;
    *(uint8_t*)0x7fff001feda3 = 0x97;
    *(uint8_t*)0x7fff001feda2 = 0x53;
    *(uint8_t*)0x7fff001feda1 = 0x93;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x180202a8b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x180202ab0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5797;

    // 0x180202afd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xcfd01a3874fde4e7;

    // 0x180202b49: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xc3;
    *(uint8_t*)0x7fff001fedbe = 0x6e;
    *(uint8_t*)0x7fff001fedbd = 0xcb;
    *(uint8_t*)0x7fff001fedbc = 0x92;
    *(uint8_t*)0x7fff001fedbb = 0xc9;
    *(uint8_t*)0x7fff001fedba = 0x6;
    *(uint8_t*)0x7fff001fedb9 = 0x18;
    *(uint64_t*)0x7fff001fedb8 = v5973;

    // 0x180202b7d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5920;

    // 0x180202b88: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x2e;
    *(uint8_t*)0x7fff001fee16 = 0xf;
    *(uint8_t*)0x7fff001fee15 = 0xe6;
    *(uint8_t*)0x7fff001fee14 = 0x90;
    *(uint8_t*)0x7fff001fee13 = 0x2f;
    *(uint8_t*)0x7fff001fee12 = 0xa3;
    *(uint8_t*)0x7fff001fee11 = 0x8c;
    *(uint64_t*)0x7fff001fee10 = v6076;

    // 0x180202bb0: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6115;

    // 0x180202bfb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t210;
    *(uint8_t*)0x7fff001fede6 = t211;
    *(uint8_t*)0x7fff001fede5 = t212;
    *(uint8_t*)0x7fff001fede4 = t213;
    *(uint8_t*)0x7fff001fede3 = t214;
    *(uint8_t*)0x7fff001fede2 = t215;
    *(uint8_t*)0x7fff001fede1 = t216;
    *(uint64_t*)0x7fff001fede0 = v6262;

    // 0x180202c1e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6306;

    // 0x180202c85: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6260;

    // 0x180202cba: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t217;
    *(uint8_t*)0x7fff001fedde = t218;
    *(uint8_t*)0x7fff001feddd = t219;
    *(uint8_t*)0x7fff001feddc = t220;
    *(uint8_t*)0x7fff001feddb = t221;
    *(uint8_t*)0x7fff001fedda = t222;
    *(uint8_t*)0x7fff001fedd9 = t223;
    *(uint64_t*)0x7fff001fedd8 = v6523;

    // 0x180202e1a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0xf;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0x90;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xa3;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v6971;

    // 0x180202e22: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t224;
    *(uint8_t*)0x7fff001fee7e = t225;
    *(uint8_t*)0x7fff001fee7d = t226;
    *(uint8_t*)0x7fff001fee7c = t227;
    *(uint8_t*)0x7fff001fee7b = t228;
    *(uint8_t*)0x7fff001fee7a = t229;
    *(uint8_t*)0x7fff001fee79 = t230;
    *(uint64_t*)0x7fff001fee78 = v6984;

    // 0x180202e2b: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t231;
    *(uint8_t*)0x7fff001feebe = t232;
    *(uint8_t*)0x7fff001feebd = t233;
    *(uint8_t*)0x7fff001feebc = t234;
    *(uint8_t*)0x7fff001feebb = t235;
    *(uint8_t*)0x7fff001feeba = t236;
    *(uint8_t*)0x7fff001feeb9 = t237;
    *(uint64_t*)0x7fff001feeb8 = v6997;

    // 0x180202e30: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x49;
    *(uint8_t*)0x7fff001feec2 = 0x28;
    *(uint8_t*)0x7fff001feec1 = 0xe;
    *(uint64_t*)0x7fff001feec0 = v6733;

    // 0x180202e38: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t238;
    *(uint8_t*)0x7fff001feee6 = t239;
    *(uint8_t*)0x7fff001feee5 = t240;
    *(uint8_t*)0x7fff001feee4 = t241;
    *(uint8_t*)0x7fff001feee3 = t242;
    *(uint8_t*)0x7fff001feee2 = t243;
    *(uint8_t*)0x7fff001feee1 = t244;
    *(uint64_t*)0x7fff001feee0 = v6783;

    // 0x180202e40: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0xb0;
    *(uint8_t*)0x7fff001fef0e = 0x7c;
    *(uint8_t*)0x7fff001fef0d = 0x3b;
    *(uint8_t*)0x7fff001fef0c = 0x37;
    *(uint8_t*)0x7fff001fef0b = 0xb2;
    *(uint8_t*)0x7fff001fef0a = 0x4c;
    *(uint8_t*)0x7fff001fef09 = 0x9e;
    *(uint64_t*)0x7fff001fef08 = v6923;

    // 0x180202e48: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t245;
    *(uint8_t*)0x7fff001fef36 = t246;
    *(uint8_t*)0x7fff001fef35 = t247;
    *(uint8_t*)0x7fff001fef34 = t248;
    *(uint8_t*)0x7fff001fef33 = t249;
    *(uint8_t*)0x7fff001fef32 = t250;
    *(uint8_t*)0x7fff001fef31 = t251;
    *(uint64_t*)0x7fff001fef30 = v6439;

    // 0x180202e7e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x81;
    *(uint8_t*)0x7fff001fefb2 = 0xd6;
    *(uint8_t*)0x7fff001fefb1 = 0xb;
    *(uint64_t*)0x7fff001fefb0 = v7105;

    // 0x180202ee1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x3f;
    *(uint8_t*)0x7fff001fefde = 0x35;
    *(uint8_t*)0x7fff001fefdd = 0xef;
    *(uint8_t*)0x7fff001fefdc = 0xc5;
    *(uint8_t*)0x7fff001fefdb = 0x68;
    *(uint8_t*)0x7fff001fefda = 0xa4;
    *(uint8_t*)0x7fff001fefd9 = 0x76;
    *(uint64_t*)0x7fff001fefd8 = v7212;

    // 0x1803fea8e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x1803fea93;

    // 0x1803fea9b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1803feaa0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t252;
    *(uint8_t*)0x7fff001feff6 = t253;
    *(uint8_t*)0x7fff001feff5 = t254;
    *(uint8_t*)0x7fff001feff4 = t255;
    *(uint8_t*)0x7fff001feff3 = t256;
    *(uint8_t*)0x7fff001feff2 = t257;
    *(uint8_t*)0x7fff001feff1 = t258;
    *(uint64_t*)0x7fff001feff0 = v7511;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t259;
    *(uint8_t*)0x7fff001fefee = t260;
    *(uint8_t*)0x7fff001fefed = t261;
    *(uint8_t*)0x7fff001fefec = t262;
    *(uint8_t*)0x7fff001fefeb = t263;
    *(uint8_t*)0x7fff001fefea = t264;
    *(uint8_t*)0x7fff001fefe9 = t265;
    *(uint64_t*)0x7fff001fefe8 = v7469;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t266;
    *(uint8_t*)0x7fff001fefe6 = t267;
    *(uint8_t*)0x7fff001fefe5 = t268;
    *(uint8_t*)0x7fff001fefe4 = t269;
    *(uint8_t*)0x7fff001fefe3 = t270;
    *(uint8_t*)0x7fff001fefe2 = t271;
    *(uint8_t*)0x7fff001fefe1 = t272;
    *(uint64_t*)0x7fff001fefe0 = v7503;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7497;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t273;
```
