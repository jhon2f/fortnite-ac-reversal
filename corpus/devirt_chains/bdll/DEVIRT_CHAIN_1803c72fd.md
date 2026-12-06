# Devirtualized pseudocode — chain bdll_1803c72fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c72fd` |
| seed | `0x50d666853331298` |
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
| constant-only writes before fold | 1349 |
| constant-only writes after fold  | 1349 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x65b16b86ac8498fe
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
    t7 = (v4147 - v4134)
    t8 = (v4163 + v4155)
    t9 = (v4099 + v4114)
   t10 = (v4173 + v4134)
   t11 = (v4181 + v4229)
   t12 = (v6095 - v6097)
   t13 = -(v6122)
   t14 = (v6099 - v6155)
   t15 = (v6171 - v6122)
   t16 = (v6173 - v6151)
   t17 = (v6163 - v6191)
   t18 = (v6191 + v6151)
   t19 = (v6130 - v6203)
   t20 = (v6203 + v6122)
   t21 = (v6241 + v6256)
   t22 = (v6366 - v6348)
   t23 = (v6368 - v6339)
   t24 = (v6384 + v6376)
   t25 = (v6394 - v6396)
   t26 = (v6435 + v6358)
   t27 = (v6358 - v6396)
   t28 = (v6447 - v6406)
   t29 = (v6463 + v6406)
   t30 = (v6396 + v6467)
   t31 = (v6398 - v6467)
   t32 = -(v6467)
   t33 = (v6519 + v6503)
   t34 = (v6555 - v6595)
   t35 = (v6603 - v6643)
   t36 = (v6741 - v3089)
   t37 = (v6743 - v6544)
   t38 = (v6759 + v6751)
   t39 = (v6775 + v6769)
   t40 = (v6791 - v6793)
   t41 = (v6795 - v6829)
   t42 = (v6845 - v6807)
   t43 = (v6847 - v6825)
   t44 = (v6837 - v6863)
   t45 = (v6863 + v6825)
   t46 = (v6817 - v6875)
   t47 = (v6875 + v6807)
   t48 = (v6911 + v6919)
   t49 = concat(extract<63:8>(v6923), 0x1)
   t50 = concat(extract<63:8>(v6923), 0x0)
   t51 = (v7589 * v7587)
   t52 = (v7595 >> 0x20)
   t53 = (v7604 >> 0x3c)
   t54 = (v7597 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
   t55 = (v7613 ^ v7591)
   t56 = (v7620 * v7587)
   t57 = (v7627 ^ v7585)
   t58 = (v7638 * v7631)
   t59 = (v7644 ^ v7640)
   t60 = (v7631 * v7661)
   t61 = (v7667 ^ v7663)
   t62 = (v7686 * v7583)
   t63 = extract<127:64>((zext<?>(v7686) * 0x12b9807e))
   t64 = extract<63:0>(bvudiv(concat(v7689, v7688), zext<?>(v7475)))
   t65 = extract<63:0>(bvurem(concat(v7689, v7688), zext<?>(v7475)))
   t66 = extract<63:56>(v2059)
   t67 = extract<55:48>(v2059)
   t68 = extract<47:40>(v2059)
   t69 = extract<39:32>(v2059)
   t70 = extract<31:24>(v2059)
   t71 = extract<23:16>(v2059)
   t72 = extract<15:8>(v2059)
   t73 = extract<63:56>(v2050)
   t74 = extract<55:48>(v2050)
   t75 = extract<47:40>(v2050)
   t76 = extract<39:32>(v2050)
   t77 = extract<31:24>(v2050)
   t78 = extract<23:16>(v2050)
   t79 = extract<15:8>(v2050)
   t80 = extract<63:56>(v2056)
   t81 = extract<55:48>(v2056)
   t82 = extract<47:40>(v2056)
   t83 = extract<39:32>(v2056)
   t84 = extract<31:24>(v2056)
   t85 = extract<23:16>(v2056)
   t86 = extract<15:8>(v2056)
   t87 = extract<63:56>(v2048)
   t88 = extract<55:48>(v2048)
   t89 = extract<47:40>(v2048)
   t90 = extract<39:32>(v2048)
   t91 = extract<31:24>(v2048)
   t92 = extract<23:16>(v2048)
   t93 = extract<15:8>(v2048)
   t94 = extract<63:56>(v2049)
   t95 = extract<55:48>(v2049)
   t96 = extract<47:40>(v2049)
   t97 = extract<39:32>(v2049)
   t98 = extract<31:24>(v2049)
   t99 = extract<23:16>(v2049)
  t100 = extract<15:8>(v2049)
  t101 = extract<63:56>(v2055)
  t102 = extract<55:48>(v2055)
  t103 = extract<47:40>(v2055)
  t104 = extract<39:32>(v2055)
  t105 = extract<31:24>(v2055)
  t106 = extract<23:16>(v2055)
  t107 = extract<15:8>(v2055)
  t108 = extract<63:56>(v2054)
  t109 = extract<55:48>(v2054)
  t110 = extract<47:40>(v2054)
  t111 = extract<39:32>(v2054)
  t112 = extract<31:24>(v2054)
  t113 = extract<23:16>(v2054)
  t114 = extract<15:8>(v2054)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2247)
  t123 = extract<55:48>(v2247)
  t124 = extract<47:40>(v2247)
  t125 = extract<39:32>(v2247)
  t126 = extract<31:24>(v2247)
  t127 = extract<23:16>(v2247)
  t128 = extract<15:8>(v2247)
  t129 = extract<63:56>(v2058)
  t130 = extract<55:48>(v2058)
  t131 = extract<47:40>(v2058)
  t132 = extract<39:32>(v2058)
  t133 = extract<31:24>(v2058)
  t134 = extract<23:16>(v2058)
  t135 = extract<15:8>(v2058)
  t136 = extract<63:56>(v2053)
  t137 = extract<55:48>(v2053)
  t138 = extract<47:40>(v2053)
  t139 = extract<39:32>(v2053)
  t140 = extract<31:24>(v2053)
  t141 = extract<23:16>(v2053)
  t142 = extract<15:8>(v2053)
  t143 = extract<63:56>(v2057)
  t144 = extract<55:48>(v2057)
  t145 = extract<47:40>(v2057)
  t146 = extract<39:32>(v2057)
  t147 = extract<31:24>(v2057)
  t148 = extract<23:16>(v2057)
  t149 = extract<15:8>(v2057)
  t150 = extract<63:56>(v2805)
  t151 = extract<55:48>(v2805)
  t152 = extract<47:40>(v2805)
  t153 = extract<39:32>(v2805)
  t154 = extract<31:24>(v2805)
  t155 = extract<23:16>(v2805)
  t156 = extract<15:8>(v2805)
  t157 = extract<63:56>(v2818)
  t158 = extract<55:48>(v2818)
  t159 = extract<47:40>(v2818)
  t160 = extract<39:32>(v2818)
  t161 = extract<31:24>(v2818)
  t162 = extract<23:16>(v2818)
  t163 = extract<15:8>(v2818)
  t164 = extract<63:56>(v3022)
  t165 = extract<55:48>(v3022)
  t166 = extract<47:40>(v3022)
  t167 = extract<39:32>(v3022)
  t168 = extract<31:24>(v3022)
  t169 = extract<23:16>(v3022)
  t170 = extract<15:8>(v3022)
  t171 = extract<63:56>(v3037)
  t172 = extract<55:48>(v3037)
  t173 = extract<47:40>(v3037)
  t174 = extract<39:32>(v3037)
  t175 = extract<31:24>(v3037)
  t176 = extract<23:16>(v3037)
  t177 = extract<15:8>(v3037)
  t178 = extract<63:56>(v3050)
  t179 = extract<55:48>(v3050)
  t180 = extract<47:40>(v3050)
  t181 = extract<39:32>(v3050)
  t182 = extract<31:24>(v3050)
  t183 = extract<23:16>(v3050)
  t184 = extract<15:8>(v3050)
  t185 = extract<63:56>(v3063)
  t186 = extract<55:48>(v3063)
  t187 = extract<47:40>(v3063)
  t188 = extract<39:32>(v3063)
  t189 = extract<31:24>(v3063)
  t190 = extract<23:16>(v3063)
  t191 = extract<15:8>(v3063)
  t192 = extract<63:56>(v3076)
  t193 = extract<55:48>(v3076)
  t194 = extract<47:40>(v3076)
  t195 = extract<39:32>(v3076)
  t196 = extract<31:24>(v3076)
  t197 = extract<23:16>(v3076)
  t198 = extract<15:8>(v3076)
  t199 = extract<63:56>(v3102)
  t200 = extract<55:48>(v3102)
  t201 = extract<47:40>(v3102)
  t202 = extract<39:32>(v3102)
  t203 = extract<31:24>(v3102)
  t204 = extract<23:16>(v3102)
  t205 = extract<15:8>(v3102)
  t206 = extract<63:56>(v3128)
  t207 = extract<55:48>(v3128)
  t208 = extract<47:40>(v3128)
  t209 = extract<39:32>(v3128)
  t210 = extract<31:24>(v3128)
  t211 = extract<23:16>(v3128)
  t212 = extract<15:8>(v3128)
  t213 = extract<63:56>(v3141)
  t214 = extract<55:48>(v3141)
  t215 = extract<47:40>(v3141)
  t216 = extract<39:32>(v3141)
  t217 = extract<31:24>(v3141)
  t218 = extract<23:16>(v3141)
  t219 = extract<15:8>(v3141)
  t220 = extract<63:56>(v3156)
  t221 = extract<55:48>(v3156)
  t222 = extract<47:40>(v3156)
  t223 = extract<39:32>(v3156)
  t224 = extract<31:24>(v3156)
  t225 = extract<23:16>(v3156)
  t226 = extract<15:8>(v3156)
  t227 = extract<63:56>(v6262)
  t228 = extract<55:48>(v6262)
  t229 = extract<47:40>(v6262)
  t230 = extract<39:32>(v6262)
  t231 = extract<31:24>(v6262)
  t232 = extract<23:16>(v6262)
  t233 = extract<15:8>(v6262)
  t234 = extract<63:56>(v6523)
  t235 = extract<55:48>(v6523)
  t236 = extract<47:40>(v6523)
  t237 = extract<39:32>(v6523)
  t238 = extract<31:24>(v6523)
  t239 = extract<23:16>(v6523)
  t240 = extract<15:8>(v6523)
  t241 = extract<63:56>(v6984)
  t242 = extract<55:48>(v6984)
  t243 = extract<47:40>(v6984)
  t244 = extract<39:32>(v6984)
  t245 = extract<31:24>(v6984)
  t246 = extract<23:16>(v6984)
  t247 = extract<15:8>(v6984)
  t248 = extract<63:56>(v6997)
  t249 = extract<55:48>(v6997)
  t250 = extract<47:40>(v6997)
  t251 = extract<39:32>(v6997)
  t252 = extract<31:24>(v6997)
  t253 = extract<23:16>(v6997)
  t254 = extract<15:8>(v6997)
  t255 = extract<63:56>(v6783)
  t256 = extract<55:48>(v6783)
  t257 = extract<47:40>(v6783)
  t258 = extract<39:32>(v6783)
  t259 = extract<31:24>(v6783)
  t260 = extract<23:16>(v6783)
  t261 = extract<15:8>(v6783)
  t262 = extract<63:56>(v6923)
  t263 = extract<55:48>(v6923)
  t264 = extract<47:40>(v6923)
  t265 = extract<39:32>(v6923)
  t266 = extract<31:24>(v6923)
  t267 = extract<23:16>(v6923)
  t268 = extract<15:8>(v6923)
  t269 = extract<63:56>(v6439)
  t270 = extract<55:48>(v6439)
  t271 = extract<47:40>(v6439)
  t272 = extract<39:32>(v6439)
  t273 = extract<31:24>(v6439)
  t274 = extract<23:16>(v6439)
  t275 = extract<15:8>(v6439)
  t276 = extract<63:56>(v7511)
  t277 = extract<55:48>(v7511)
  t278 = extract<47:40>(v7511)
  t279 = extract<39:32>(v7511)
  t280 = extract<31:24>(v7511)
  t281 = extract<23:16>(v7511)
  t282 = extract<15:8>(v7511)
  t283 = extract<63:56>(v7469)
  t284 = extract<55:48>(v7469)
  t285 = extract<47:40>(v7469)
  t286 = extract<39:32>(v7469)
  t287 = extract<31:24>(v7469)
  t288 = extract<23:16>(v7469)
  t289 = extract<15:8>(v7469)
  t290 = extract<63:56>(v7503)
  t291 = extract<55:48>(v7503)
  t292 = extract<47:40>(v7503)
  t293 = extract<39:32>(v7503)
  t294 = extract<31:24>(v7503)
  t295 = extract<23:16>(v7503)
  t296 = extract<15:8>(v7503)
  t297 = (v7497 & v7646)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811a1820: mov rax, qword ptr [r12]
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

    // 0x180202259: imul r15, r8
    r15 = v3261;

    // 0x18020225d: mov r11, rax
    r11 = v3169;

    // 0x18020226f: or r11, r10
    r11 = v3243;

    // 0x1802022b5: imul r15, rdx
    r15 = v3366;

    // 0x1802022bc: imul r11, rdx
    r11 = v3330;

    // 0x1802022fb: imul r11, rdx
    r11 = v3447;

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

    // 0x180202336: imul r14, r8
    r14 = v3533;

    // 0x180202360: imul r15, rdx
    r15 = v3572;

    // 0x1802023ac: imul r15, rdx
    r15 = v3647;

    // 0x1802023eb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2897;

    // 0x1802023ef: imul r10, rsi
    r10 = v3729;

    // 0x180202413: imul r14, qword ptr [rbp - 0x10]
    r14 = v3770;

    // 0x180202445: imul r15, rdx
    r15 = v3809;

    // 0x180202459: mov r14, rdi
    r14 = v3154;

    // 0x1802024ab: mov r11, r8
    r11 = v3269;

    // 0x1802024ae: imul r11, r15
    r11 = v3877;

    // 0x1802024b2: mov r14, r13
    r14 = v3915;

    // 0x1802024b8: imul r14, rdx
    r14 = v3963;

    // 0x1802024c3: add r11, r14
    r11 = v3971;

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

    // 0x180202549: imul rsi, r8
    rsi = v4126;

    // 0x18020255d: sub rcx, rsi
    rcx = t7;

    // 0x18020256a: add r8, rcx
    r8 = t8;

    // 0x18020256d: add r11, rax
    r11 = t9;

    // 0x180202570: add r11, rsi
    r11 = t10;

    // 0x18020257d: mov rsi, r15
    rsi = v4066;

    // 0x180202580: xor rsi, rax
    rsi = v4189;

    // 0x180202587: mov rcx, rsi
    rcx = v4200;

    // 0x18020258e: mov r9, rsi
    r9 = v4200;

    // 0x180202598: imul r8, rdx
    r8 = v4165;

    // 0x18020259c: add r11, r8
    r11 = t11;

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

    // 0x18020292c: imul r14, rsi
    r14 = v5321;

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

    // 0x180202a98: lea r8, [r14 + rbx]
    r8 = v5342;

    // 0x180202ab4: imul r10, rax
    r10 = v5789;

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

    // 0x180202b56: sub rax, rbx
    rax = v6001;

    // 0x180202b85: add rax, rdx
    rax = v6053;

    // 0x180202b8c: mov rax, qword ptr [rbp - 0x48]
    rax = v3022;

    // 0x180202b90: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3076;

    // 0x180202b94: sub rax, rcx
    rax = t12;

    // 0x180202b97: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4671;

    // 0x180202b9f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5049;

    // 0x180202ba3: or r9, qword ptr [rbp - 0x30]
    r9 = v4883;

    // 0x180202ba7: add rcx, rdx
    rcx = v6097;

    // 0x180202baa: sub r11, rcx
    r11 = t13;

    // 0x180202bad: mov rsi, r9
    rsi = v6115;

    // 0x180202bb4: imul rsi, r11
    rsi = v6130;

    // 0x180202bb8: add rdx, rsi
    rdx = v6151;

    // 0x180202bbb: sub rax, rdx
    rax = t14;

    // 0x180202bbe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3128;

    // 0x180202bc2: sub rdx, rcx
    rdx = t15;

    // 0x180202bc5: sub rdx, rsi
    rdx = t16;

    // 0x180202bc8: mov r12, qword ptr [rbp - 0x88]
    r12 = v5329;

    // 0x180202bcf: imul rdx, r12
    rdx = v6181;

    // 0x180202bd3: sub rax, rdx
    rax = t17;

    // 0x180202bd6: add rdx, rsi
    rdx = t18;

    // 0x180202bd9: sub r11, rdx
    r11 = t19;

    // 0x180202bdc: add rdx, rcx
    rdx = t20;

    // 0x180202bdf: mov r14, qword ptr [rbp - 0x80]
    r14 = v5436;

    // 0x180202be7: sub r11, rax
    r11 = v6211;

    // 0x180202bea: add rdx, rax
    rdx = v6219;

    // 0x180202bed: or rdi, qword ptr [rbp - 0x10]
    rdi = v5797;

    // 0x180202bf1: imul r11, rdi
    r11 = v6233;

    // 0x180202bf5: mov r15, rdi
    r15 = v6249;

    // 0x180202bf8: add rdx, r11
    rdx = t21;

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
    rcx = t22;

    // 0x180202c60: sub rcx, r10
    rcx = t23;

    // 0x180202c6d: add r11, rcx
    r11 = t24;

    // 0x180202c70: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3141;

    // 0x180202c74: mov rax, qword ptr [rbp - 0x128]
    rax = v3037;

    // 0x180202c7b: sub rcx, rax
    rcx = t25;

    // 0x180202c7e: imul r8, rcx
    r8 = v6398;

    // 0x180202c82: or rdi, r14
    rdi = v6227;

    // 0x180202c89: or rdi, r15
    rdi = v6260;

    // 0x180202c8c: imul r11, rdi
    r11 = v6386;

    // 0x180202c90: add r11, r9
    r11 = t26;

    // 0x180202c93: sub r9, rax
    r9 = t27;

    // 0x180202c96: sub r9, r8
    r9 = t28;

    // 0x180202c99: imul r9, r12
    r9 = v6455;

    // 0x180202c9d: add r9, r8
    r9 = t29;

    // 0x180202ca0: add rax, r9
    rax = t30;

    // 0x180202ca3: sub rcx, r9
    rcx = t31;

    // 0x180202ca6: neg r9
    r9 = t32;

    // 0x180202cad: add rax, r9
    rax = v6475;

    // 0x180202cb0: sub rcx, r9
    rcx = v6483;

    // 0x180202cb3: imul rcx, r15
    rcx = v6511;

    // 0x180202cb7: add rcx, rax
    rcx = t33;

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
    rsi = t34;

    // 0x180202d06: mov rbx, r9
    rbx = v6611;

    // 0x180202d09: sub rbx, rcx
    rbx = v6613;

    // 0x180202d0c: mov rdx, rcx
    rdx = v6571;

    // 0x180202d1f: imul rbx, r12
    rbx = v6635;

    // 0x180202d23: sub rsi, rbx
    rsi = t35;

    // 0x180202d2a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3619;

    // 0x180202d31: sub rcx, rdx
    rcx = v6659;

    // 0x180202d3a: sub rcx, rsi
    rcx = v6677;

    // 0x180202d4a: add r15, rdx
    r15 = v6591;

    // 0x180202d50: add r15, rsi
    r15 = v6711;

    // 0x180202d53: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6260;

    // 0x180202d57: imul rax, rsi
    rax = v6695;

    // 0x180202d5e: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3063;

    // 0x180202d65: sub rbx, qword ptr [rbp - 0x60]
    rbx = t36;

    // 0x180202d69: sub rbx, r10
    rbx = t37;

    // 0x180202d76: add r10, rbx
    r10 = t38;

    // 0x180202d79: imul r10, rdi
    r10 = v6761;

    // 0x180202d8a: add r9, r10
    r9 = t39;

    // 0x180202d8d: mov r10, qword ptr [rbp - 0x148]
    r10 = v3102;

    // 0x180202d94: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3115;

    // 0x180202d9b: sub r10, rbx
    r10 = t40;

    // 0x180202da2: add rbx, r8
    rbx = v6793;

    // 0x180202da5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4084;

    // 0x180202daf: imul r13, rax
    r13 = v6817;

    // 0x180202db3: add r8, r13
    r8 = v6825;

    // 0x180202db6: sub r10, r8
    r10 = t41;

    // 0x180202db9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2805;

    // 0x180202dc0: sub rdx, rbx
    rdx = t42;

    // 0x180202dc3: sub rdx, r13
    rdx = t43;

    // 0x180202dc6: imul rdx, r12
    rdx = v6855;

    // 0x180202dca: sub r10, rdx
    r10 = t44;

    // 0x180202dcd: add rdx, r13
    rdx = t45;

    // 0x180202dd0: sub rax, rdx
    rax = t46;

    // 0x180202dd3: add rdx, rbx
    rdx = t47;

    // 0x180202dda: sub rax, r10
    rax = v6883;

    // 0x180202ddd: add rdx, r10
    rdx = v6891;

    // 0x180202de0: imul rax, rsi
    rax = v6903;

    // 0x180202de4: add rdx, rax
    rdx = t48;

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

    // 0x180202e50: setne dl
    rdx = t49;

    // 0x180202e53: or dl, bl
    rdx = t49;

    // 0x180202e55: and dl, dil
    rdx = t50;

    // 0x180202e5b: or rdx, rax
    rdx = v6942;

    // 0x180202e5e: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v3877;

    // 0x180202e66: mov rax, qword ptr [rbp - 0xf8]
    rax = v3915;

    // 0x180202e70: imul rax, rsi
    rax = v7085;

    // 0x180202e7b: add rdx, rax
    rdx = v7093;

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

    // 0x180202f40: imul r8, r10
    r8 = v7291;

    // 0x180202f58: sub rsi, r9
    rsi = v7303;

    // 0x180202f68: imul r10, qword ptr [rbp - 0x10]
    r10 = v7335;

    // 0x180202f81: add rax, qword ptr [rbp - 0x110]
    rax = v3035;

    // 0x180202f8b: add rax, rdi
    rax = v7377;

    // 0x180202f91: add rax, r9
    rax = v7393;

    // 0x180202f97: add rax, r11
    rax = v7409;

    // 0x180202fb2: pop rbp
    rbp = v2057;

    // 0x1803c4cd5: mov rsp, r12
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
    rsi = t51;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7591;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t52;

    // 0x18014a193: mov rcx, rsi
    rcx = v7591;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t53;

    // 0x18014a19a: shr rdx, cl
    rdx = t54;

    // 0x18014a19d: xor rdx, rsi
    rdx = t55;

    // 0x18014a1a0: imul rdx, r11
    rdx = t56;

    // 0x18014a1a4: xor rdx, rax
    rdx = t57;

    // 0x18014a1b1: imul rax, rdx
    rax = t58;

    // 0x18014a1bf: xor rcx, rax
    rcx = t59;

    // 0x18014a1d1: imul rdx, rax
    rdx = t60;

    // 0x18014a1df: xor rsi, rdx
    rsi = t61;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7646;

    // 0x18014a1ea: mov rax, r11
    rax = v7676;

    // 0x18014a1ed: mul r10
    rax = t62;
    rdx = t63;

    // 0x18014a1f0: div r8
    rax = t64;
    rdx = t65;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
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
    *(uint8_t*)0x7fff001fee7f = t73;
    *(uint8_t*)0x7fff001fee7e = t74;
    *(uint8_t*)0x7fff001fee7d = t75;
    *(uint8_t*)0x7fff001fee7c = t76;
    *(uint8_t*)0x7fff001fee7b = t77;
    *(uint8_t*)0x7fff001fee7a = t78;
    *(uint8_t*)0x7fff001fee79 = t79;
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
    *(uint8_t*)0x7fff001fee27 = t80;
    *(uint8_t*)0x7fff001fee26 = t81;
    *(uint8_t*)0x7fff001fee25 = t82;
    *(uint8_t*)0x7fff001fee24 = t83;
    *(uint8_t*)0x7fff001fee23 = t84;
    *(uint8_t*)0x7fff001fee22 = t85;
    *(uint8_t*)0x7fff001fee21 = t86;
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
    *(uint8_t*)0x7fff001feebf = t87;
    *(uint8_t*)0x7fff001feebe = t88;
    *(uint8_t*)0x7fff001feebd = t89;
    *(uint8_t*)0x7fff001feebc = t90;
    *(uint8_t*)0x7fff001feebb = t91;
    *(uint8_t*)0x7fff001feeba = t92;
    *(uint8_t*)0x7fff001feeb9 = t93;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t94;
    *(uint8_t*)0x7fff001feec6 = t95;
    *(uint8_t*)0x7fff001feec5 = t96;
    *(uint8_t*)0x7fff001feec4 = t97;
    *(uint8_t*)0x7fff001feec3 = t98;
    *(uint8_t*)0x7fff001feec2 = t99;
    *(uint8_t*)0x7fff001feec1 = t100;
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
    *(uint8_t*)0x7fff001feee7 = t101;
    *(uint8_t*)0x7fff001feee6 = t102;
    *(uint8_t*)0x7fff001feee5 = t103;
    *(uint8_t*)0x7fff001feee4 = t104;
    *(uint8_t*)0x7fff001feee3 = t105;
    *(uint8_t*)0x7fff001feee2 = t106;
    *(uint8_t*)0x7fff001feee1 = t107;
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
    *(uint8_t*)0x7fff001feeff = t108;
    *(uint8_t*)0x7fff001feefe = t109;
    *(uint8_t*)0x7fff001feefd = t110;
    *(uint8_t*)0x7fff001feefc = t111;
    *(uint8_t*)0x7fff001feefb = t112;
    *(uint8_t*)0x7fff001feefa = t113;
    *(uint8_t*)0x7fff001feef9 = t114;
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
    *(uint8_t*)0x7fff001fef0f = t115;
    *(uint8_t*)0x7fff001fef0e = t116;
    *(uint8_t*)0x7fff001fef0d = t117;
    *(uint8_t*)0x7fff001fef0c = t118;
    *(uint8_t*)0x7fff001fef0b = t119;
    *(uint8_t*)0x7fff001fef0a = t120;
    *(uint8_t*)0x7fff001fef09 = t121;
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
    *(uint8_t*)0x7fff001fef37 = t122;
    *(uint8_t*)0x7fff001fef36 = t123;
    *(uint8_t*)0x7fff001fef35 = t124;
    *(uint8_t*)0x7fff001fef34 = t125;
    *(uint8_t*)0x7fff001fef33 = t126;
    *(uint8_t*)0x7fff001fef32 = t127;
    *(uint8_t*)0x7fff001fef31 = t128;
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
    *(uint8_t*)0x7fff001fef67 = t129;
    *(uint8_t*)0x7fff001fef66 = t130;
    *(uint8_t*)0x7fff001fef65 = t131;
    *(uint8_t*)0x7fff001fef64 = t132;
    *(uint8_t*)0x7fff001fef63 = t133;
    *(uint8_t*)0x7fff001fef62 = t134;
    *(uint8_t*)0x7fff001fef61 = t135;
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
    *(uint8_t*)0x7fff001fef7f = t136;
    *(uint8_t*)0x7fff001fef7e = t137;
    *(uint8_t*)0x7fff001fef7d = t138;
    *(uint8_t*)0x7fff001fef7c = t139;
    *(uint8_t*)0x7fff001fef7b = t140;
    *(uint8_t*)0x7fff001fef7a = t141;
    *(uint8_t*)0x7fff001fef79 = t142;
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
    *(uint8_t*)0x7fff001fefbf = t143;
    *(uint8_t*)0x7fff001fefbe = t144;
    *(uint8_t*)0x7fff001fefbd = t145;
    *(uint8_t*)0x7fff001fefbc = t146;
    *(uint8_t*)0x7fff001fefbb = t147;
    *(uint8_t*)0x7fff001fefba = t148;
    *(uint8_t*)0x7fff001fefb9 = t149;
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

    // 0x1803c7314: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811a1831: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811a1842: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1802020a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t143;
    *(uint8_t*)0x7fff001fee36 = t144;
    *(uint8_t*)0x7fff001fee35 = t145;
    *(uint8_t*)0x7fff001fee34 = t146;
    *(uint8_t*)0x7fff001fee33 = t147;
    *(uint8_t*)0x7fff001fee32 = t148;
    *(uint8_t*)0x7fff001fee31 = t149;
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
    *(uint8_t*)0x7fff001fecdf = t150;
    *(uint8_t*)0x7fff001fecde = t151;
    *(uint8_t*)0x7fff001fecdd = t152;
    *(uint8_t*)0x7fff001fecdc = t153;
    *(uint8_t*)0x7fff001fecdb = t154;
    *(uint8_t*)0x7fff001fecda = t155;
    *(uint8_t*)0x7fff001fecd9 = t156;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x1802020ca: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t157;
    *(uint8_t*)0x7fff001fecfe = t158;
    *(uint8_t*)0x7fff001fecfd = t159;
    *(uint8_t*)0x7fff001fecfc = t160;
    *(uint8_t*)0x7fff001fecfb = t161;
    *(uint8_t*)0x7fff001fecfa = t162;
    *(uint8_t*)0x7fff001fecf9 = t163;
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x1802020f2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd930c7b21f497ca;

    // 0x180202102: cmp r12, rax
    *(bytes<0>*)<sym> = 0x66be70eca7681e93;

    // 0x180202109: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180202119: cmp r12, rax
    *(bytes<0>*)<sym> = 0x66be70eca7681e94;

    // 0x180202123: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x180202133: cmp r12, rax
    *(bytes<0>*)<sym> = 0x262d85112cddc722;

    // 0x18020213d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x18020214d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x262d85112cddc721;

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
    *(uint8_t*)0x7fff001fedef = t164;
    *(uint8_t*)0x7fff001fedee = t165;
    *(uint8_t*)0x7fff001feded = t166;
    *(uint8_t*)0x7fff001fedec = t167;
    *(uint8_t*)0x7fff001fedeb = t168;
    *(uint8_t*)0x7fff001fedea = t169;
    *(uint8_t*)0x7fff001fede9 = t170;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x18020218a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t171;
    *(uint8_t*)0x7fff001fed0e = t172;
    *(uint8_t*)0x7fff001fed0d = t173;
    *(uint8_t*)0x7fff001fed0c = t174;
    *(uint8_t*)0x7fff001fed0b = t175;
    *(uint8_t*)0x7fff001fed0a = t176;
    *(uint8_t*)0x7fff001fed09 = t177;
    *(uint64_t*)0x7fff001fed08 = v3037;

    // 0x180202198: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t178;
    *(uint8_t*)0x7fff001fed06 = t179;
    *(uint8_t*)0x7fff001fed05 = t180;
    *(uint8_t*)0x7fff001fed04 = t181;
    *(uint8_t*)0x7fff001fed03 = t182;
    *(uint8_t*)0x7fff001fed02 = t183;
    *(uint8_t*)0x7fff001fed01 = t184;
    *(uint64_t*)0x7fff001fed00 = v3050;

    // 0x1802021a6: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t185;
    *(uint8_t*)0x7fff001fed1e = t186;
    *(uint8_t*)0x7fff001fed1d = t187;
    *(uint8_t*)0x7fff001fed1c = t188;
    *(uint8_t*)0x7fff001fed1b = t189;
    *(uint8_t*)0x7fff001fed1a = t190;
    *(uint8_t*)0x7fff001fed19 = t191;
    *(uint64_t*)0x7fff001fed18 = v3063;

    // 0x1802021b4: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t192;
    *(uint8_t*)0x7fff001fedf6 = t193;
    *(uint8_t*)0x7fff001fedf5 = t194;
    *(uint8_t*)0x7fff001fedf4 = t195;
    *(uint8_t*)0x7fff001fedf3 = t196;
    *(uint8_t*)0x7fff001fedf2 = t197;
    *(uint8_t*)0x7fff001fedf1 = t198;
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
    *(uint8_t*)0x7fff001fecef = t199;
    *(uint8_t*)0x7fff001fecee = t200;
    *(uint8_t*)0x7fff001feced = t201;
    *(uint8_t*)0x7fff001fecec = t202;
    *(uint8_t*)0x7fff001feceb = t203;
    *(uint8_t*)0x7fff001fecea = t204;
    *(uint8_t*)0x7fff001fece9 = t205;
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
    *(uint8_t*)0x7fff001fede7 = t206;
    *(uint8_t*)0x7fff001fede6 = t207;
    *(uint8_t*)0x7fff001fede5 = t208;
    *(uint8_t*)0x7fff001fede4 = t209;
    *(uint8_t*)0x7fff001fede3 = t210;
    *(uint8_t*)0x7fff001fede2 = t211;
    *(uint8_t*)0x7fff001fede1 = t212;
    *(uint64_t*)0x7fff001fede0 = v3128;

    // 0x1802021f1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t213;
    *(uint8_t*)0x7fff001fedde = t214;
    *(uint8_t*)0x7fff001feddd = t215;
    *(uint8_t*)0x7fff001feddc = t216;
    *(uint8_t*)0x7fff001feddb = t217;
    *(uint8_t*)0x7fff001fedda = t218;
    *(uint8_t*)0x7fff001fedd9 = t219;
    *(uint64_t*)0x7fff001fedd8 = v3141;

    // 0x180202203: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t220;
    *(uint8_t*)0x7fff001fee1e = t221;
    *(uint8_t*)0x7fff001fee1d = t222;
    *(uint8_t*)0x7fff001fee1c = t223;
    *(uint8_t*)0x7fff001fee1b = t224;
    *(uint8_t*)0x7fff001fee1a = t225;
    *(uint8_t*)0x7fff001fee19 = t226;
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
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3396;

    // 0x18020230c: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7 = 0xa5;
    *(uint8_t*)0x6 = 0x69;
    *(uint8_t*)0x5 = 0x7f;
    *(uint8_t*)0x4 = 0xc9;
    *(uint8_t*)0x3 = 0xb0;
    *(uint8_t*)0x2 = 0xe5;
    *(uint8_t*)0x1 = 0xf5;
    *(uint64_t*)0x0 = v3469;

    // 0x180202381: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x49;
    *(uint8_t*)0x7fff001fed2e = 0x4b;
    *(uint8_t*)0x7fff001fed2d = 0x2e;
    *(uint8_t*)0x7fff001fed2c = 0xea;
    *(uint8_t*)0x7fff001fed2b = 0xaf;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0xa;
    *(uint64_t*)0x7fff001fed28 = v3619;

    // 0x1802023a5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x8e;
    *(uint8_t*)0x7fff001fed4e = 0x2c;
    *(uint8_t*)0x7fff001fed4d = 0x82;
    *(uint8_t*)0x7fff001fed4c = 0x27;
    *(uint8_t*)0x7fff001fed4b = 0xe4;
    *(uint8_t*)0x7fff001fed4a = 0x51;
    *(uint8_t*)0x7fff001fed49 = 0x6d;
    *(uint64_t*)0x7fff001fed48 = v3657;

    // 0x1802023bd: mov qword ptr [r11 + r10], r15
    *(uint8_t*)0x180320a8f = 0x0;
    *(uint8_t*)0x180320a8e = 0x0;
    *(uint8_t*)0x180320a8d = 0x0;
    *(uint8_t*)0x180320a8c = 0x0;
    *(uint8_t*)0x180320a8b = 0x12;
    *(uint8_t*)0x180320a8a = 0xb9;
    *(uint8_t*)0x180320a89 = 0x80;
    *(uint64_t*)0x180320a88 = v3680;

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
    *(uint8_t*)0x7fff001fed47 = 0x6d;
    *(uint8_t*)0x7fff001fed46 = 0x33;
    *(uint8_t*)0x7fff001fed45 = 0x86;
    *(uint8_t*)0x7fff001fed44 = 0x27;
    *(uint8_t*)0x7fff001fed43 = 0x19;
    *(uint8_t*)0x7fff001fed42 = 0x7b;
    *(uint8_t*)0x7fff001fed41 = 0x96;
    *(uint64_t*)0x7fff001fed40 = v3877;

    // 0x180202490: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x6d;
    *(uint8_t*)0x7fff001fed3e = 0x33;
    *(uint8_t*)0x7fff001fed3d = 0x86;
    *(uint8_t*)0x7fff001fed3c = 0x27;
    *(uint8_t*)0x7fff001fed3b = 0xbe;
    *(uint8_t*)0x7fff001fed3a = 0xef;
    *(uint8_t*)0x7fff001fed39 = 0x42;
    *(uint64_t*)0x7fff001fed38 = v3915;

    // 0x1802024a4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x92;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0x79;
    *(uint8_t*)0x7fff001fed34 = 0xd8;
    *(uint8_t*)0x7fff001fed33 = 0xe6;
    *(uint8_t*)0x7fff001fed32 = 0x84;
    *(uint8_t*)0x7fff001fed31 = 0x69;
    *(uint64_t*)0x7fff001fed30 = v3936;

    // 0x1802024bc: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2862;

    // 0x1802024d0: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x180320a97 = 0x0;
    *(uint8_t*)0x180320a96 = 0x0;
    *(uint8_t*)0x180320a95 = 0x0;
    *(uint8_t*)0x180320a94 = 0x0;
    *(uint8_t*)0x180320a93 = 0xa5;
    *(uint8_t*)0x180320a92 = 0x73;
    *(uint8_t*)0x180320a91 = 0xac;
    *(uint64_t*)0x180320a90 = v3994;

    // 0x18020251f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xa5;
    *(uint8_t*)0x7fff001fed56 = 0x69;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xc9;
    *(uint8_t*)0x7fff001fed53 = 0xb0;
    *(uint8_t*)0x7fff001fed52 = 0xe5;
    *(uint8_t*)0x7fff001fed51 = 0xf5;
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
    *(uint8_t*)0x7fff001feda7 = 0xce;
    *(uint8_t*)0x7fff001feda6 = 0x4;
    *(uint8_t*)0x7fff001feda5 = 0xcc;
    *(uint8_t*)0x7fff001feda4 = 0xe4;
    *(uint8_t*)0x7fff001feda3 = 0xc;
    *(uint8_t*)0x7fff001feda2 = 0x5;
    *(uint8_t*)0x7fff001feda1 = 0x74;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x180202a8b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xce;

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
    *(uint8_t*)0x7fff001fee17 = 0xc0;
    *(uint8_t*)0x7fff001fee16 = 0x23;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xe5;
    *(uint8_t*)0x7fff001fee13 = 0xfa;
    *(uint8_t*)0x7fff001fee12 = 0xfb;
    *(uint8_t*)0x7fff001fee11 = 0xd8;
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
    *(uint8_t*)0x7fff001fede7 = t227;
    *(uint8_t*)0x7fff001fede6 = t228;
    *(uint8_t*)0x7fff001fede5 = t229;
    *(uint8_t*)0x7fff001fede4 = t230;
    *(uint8_t*)0x7fff001fede3 = t231;
    *(uint8_t*)0x7fff001fede2 = t232;
    *(uint8_t*)0x7fff001fede1 = t233;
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
    *(uint8_t*)0x7fff001feddf = t234;
    *(uint8_t*)0x7fff001fedde = t235;
    *(uint8_t*)0x7fff001feddd = t236;
    *(uint8_t*)0x7fff001feddc = t237;
    *(uint8_t*)0x7fff001feddb = t238;
    *(uint8_t*)0x7fff001fedda = t239;
    *(uint8_t*)0x7fff001fedd9 = t240;
    *(uint64_t*)0x7fff001fedd8 = v6523;

    // 0x180202e1a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0x23;
    *(uint8_t*)0x7fff001fee45 = 0xff;
    *(uint8_t*)0x7fff001fee44 = 0xe5;
    *(uint8_t*)0x7fff001fee43 = 0xfa;
    *(uint8_t*)0x7fff001fee42 = 0xfb;
    *(uint8_t*)0x7fff001fee41 = 0xd8;
    *(uint64_t*)0x7fff001fee40 = v6971;

    // 0x180202e22: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t241;
    *(uint8_t*)0x7fff001fee7e = t242;
    *(uint8_t*)0x7fff001fee7d = t243;
    *(uint8_t*)0x7fff001fee7c = t244;
    *(uint8_t*)0x7fff001fee7b = t245;
    *(uint8_t*)0x7fff001fee7a = t246;
    *(uint8_t*)0x7fff001fee79 = t247;
    *(uint64_t*)0x7fff001fee78 = v6984;

    // 0x180202e2b: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v6997;

    // 0x180202e30: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x12;
    *(uint8_t*)0x7fff001feec2 = 0xb9;
    *(uint8_t*)0x7fff001feec1 = 0x80;
    *(uint64_t*)0x7fff001feec0 = v6733;

    // 0x180202e38: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t255;
    *(uint8_t*)0x7fff001feee6 = t256;
    *(uint8_t*)0x7fff001feee5 = t257;
    *(uint8_t*)0x7fff001feee4 = t258;
    *(uint8_t*)0x7fff001feee3 = t259;
    *(uint8_t*)0x7fff001feee2 = t260;
    *(uint8_t*)0x7fff001feee1 = t261;
    *(uint64_t*)0x7fff001feee0 = v6783;

    // 0x180202e40: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
    *(uint64_t*)0x7fff001fef08 = v6923;

    // 0x180202e48: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
    *(uint64_t*)0x7fff001fef30 = v6439;

    // 0x180202e7e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xa5;
    *(uint8_t*)0x7fff001fefb2 = 0x73;
    *(uint8_t*)0x7fff001fefb1 = 0xac;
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

    // 0x1803c4cd8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4cdd;

    // 0x1803c4ce5: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c4cea;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t276;
    *(uint8_t*)0x7fff001feff6 = t277;
    *(uint8_t*)0x7fff001feff5 = t278;
    *(uint8_t*)0x7fff001feff4 = t279;
    *(uint8_t*)0x7fff001feff3 = t280;
    *(uint8_t*)0x7fff001feff2 = t281;
    *(uint8_t*)0x7fff001feff1 = t282;
    *(uint64_t*)0x7fff001feff0 = v7511;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t283;
    *(uint8_t*)0x7fff001fefee = t284;
    *(uint8_t*)0x7fff001fefed = t285;
    *(uint8_t*)0x7fff001fefec = t286;
    *(uint8_t*)0x7fff001fefeb = t287;
    *(uint8_t*)0x7fff001fefea = t288;
    *(uint8_t*)0x7fff001fefe9 = t289;
    *(uint64_t*)0x7fff001fefe8 = v7469;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t290;
    *(uint8_t*)0x7fff001fefe6 = t291;
    *(uint8_t*)0x7fff001fefe5 = t292;
    *(uint8_t*)0x7fff001fefe4 = t293;
    *(uint8_t*)0x7fff001fefe3 = t294;
    *(uint8_t*)0x7fff001fefe2 = t295;
    *(uint8_t*)0x7fff001fefe1 = t296;
    *(uint64_t*)0x7fff001fefe0 = v7503;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7497;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t297;
```
