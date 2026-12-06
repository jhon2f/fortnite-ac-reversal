# Devirtualized pseudocode — chain bdll_1803e181d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e181d` |
| seed | `0xab49eb3326f1b093` |
| insns_emulated | `3943` |
| expected_insns | `1236` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd720` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1185 |
| raw mem_writes | 6671 |
| stmts after lifting | 2748 |
| constant-only writes before fold | 1811 |
| constant-only writes after fold  | 1811 |
| byte-stores coalesced | 237 |
| stmts killed by DCE | 1029 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd722
```

## CSE common sub-expressions

```
    t1 = -(v3385)
    t2 = (v3397 + v3385)
    t3 = (v4683 - v4658)
    t4 = (v4671 + v4685)
    t5 = (v4707 - v4701)
    t6 = (v4701 + v4658)
    t7 = (v4825 - v4827)
    t8 = (v4817 + v4829)
    t9 = (v4871 + v4845)
   t10 = (v4864 - v4873)
   t11 = (v4891 + v4883)
   t12 = (v4952 - v4881)
   t13 = (v4976 + v4968)
   t14 = (v4881 + v4827)
   t15 = zext<?>(v5088)
   t16 = zext<?>(v5091)
   t17 = zext<?>(v5099)
   t18 = zext<?>(v5102)
   t19 = (v5110 >> 0x1b)
   t20 = zext<?>(v5119)
   t21 = zext<?>(v5122)
   t22 = zext<?>(v5138)
   t23 = zext<?>(v5147)
   t24 = (v5139 << 0x1b)
   t25 = (v5103 | v5155)
   t26 = (v5180 >> 0x36)
   t27 = concat(extract<63:16>(v5182), (extract<15:0>(v5182) + zext<?>(v5191)))
   t28 = (v5205 & v5162)
   t29 = zext<?>(v5215)
   t30 = (v5216 << 0x36)
   t31 = (v5207 | v5218)
   t32 = (v5243 - v5027)
   t33 = (v4681 - zext<?>(v5247))
   t34 = (v5245 - v5062)
   t35 = (v5264 - (v5058 + zext<?>(v5285)))
   t36 = (v7604 - v7606)
   t37 = (v7762 - v7754)
   t38 = (v7772 + v7764)
   t39 = (v7887 & 0xffffffffffff0000)
   t40 = (v7896 | v7889)
   t41 = (v7885 - v7898)
   t42 = (v8000 - v8002)
   t43 = (v8026 + v8002)
   t44 = (v8163 - v8126)
   t45 = (v8173 - (v8120 + zext<?>(v8167)))
   t46 = -(zext<?>(v8532))
   t47 = (v8538 - zext<?>(v8548))
   t48 = (v9115 * v9113)
   t49 = (v9121 >> 0x20)
   t50 = (v9130 >> 0x3c)
   t51 = (v9123 >> (zext<64>(extract<7:0>(v9132)) & 0x3f))
   t52 = (v9139 ^ v9117)
   t53 = (v9146 * v9113)
   t54 = (v9153 ^ v9111)
   t55 = (v9164 * v9157)
   t56 = -(v9166)
   t57 = (v9182 * v9157)
   t58 = -(v9184)
   t59 = (v9200 * v9157)
   t60 = -(v9202)
   t61 = (v9218 * v9157)
   t62 = -(v9220)
   t63 = (v9236 * v9157)
   t64 = (v9242 ^ v9111)
   t65 = (v9244 ^ v9238)
   t66 = (v9258 * v9157)
   t67 = (v9264 - v9260)
   t68 = extract<63:56>(v2059)
   t69 = extract<55:48>(v2059)
   t70 = extract<47:40>(v2059)
   t71 = extract<39:32>(v2059)
   t72 = extract<31:24>(v2059)
   t73 = extract<23:16>(v2059)
   t74 = extract<15:8>(v2059)
   t75 = extract<63:56>(v2050)
   t76 = extract<55:48>(v2050)
   t77 = extract<47:40>(v2050)
   t78 = extract<39:32>(v2050)
   t79 = extract<31:24>(v2050)
   t80 = extract<23:16>(v2050)
   t81 = extract<15:8>(v2050)
   t82 = extract<63:56>(v2056)
   t83 = extract<55:48>(v2056)
   t84 = extract<47:40>(v2056)
   t85 = extract<39:32>(v2056)
   t86 = extract<31:24>(v2056)
   t87 = extract<23:16>(v2056)
   t88 = extract<15:8>(v2056)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2049)
   t97 = extract<55:48>(v2049)
   t98 = extract<47:40>(v2049)
   t99 = extract<39:32>(v2049)
  t100 = extract<31:24>(v2049)
  t101 = extract<23:16>(v2049)
  t102 = extract<15:8>(v2049)
  t103 = extract<63:56>(v2055)
  t104 = extract<55:48>(v2055)
  t105 = extract<47:40>(v2055)
  t106 = extract<39:32>(v2055)
  t107 = extract<31:24>(v2055)
  t108 = extract<23:16>(v2055)
  t109 = extract<15:8>(v2055)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2247)
  t125 = extract<55:48>(v2247)
  t126 = extract<47:40>(v2247)
  t127 = extract<39:32>(v2247)
  t128 = extract<31:24>(v2247)
  t129 = extract<23:16>(v2247)
  t130 = extract<15:8>(v2247)
  t131 = extract<63:56>(v2058)
  t132 = extract<55:48>(v2058)
  t133 = extract<47:40>(v2058)
  t134 = extract<39:32>(v2058)
  t135 = extract<31:24>(v2058)
  t136 = extract<23:16>(v2058)
  t137 = extract<15:8>(v2058)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v3401)
  t153 = extract<55:48>(v3401)
  t154 = extract<47:40>(v3401)
  t155 = extract<39:32>(v3401)
  t156 = extract<31:24>(v3401)
  t157 = extract<23:16>(v3401)
  t158 = extract<15:8>(v3401)
  t159 = extract<63:56>(v4725)
  t160 = extract<55:48>(v4725)
  t161 = extract<47:40>(v4725)
  t162 = extract<39:32>(v4725)
  t163 = extract<31:24>(v4725)
  t164 = extract<23:16>(v4725)
  t165 = extract<15:8>(v4725)
  t166 = extract<63:56>(v5006)
  t167 = extract<55:48>(v5006)
  t168 = extract<47:40>(v5006)
  t169 = extract<39:32>(v5006)
  t170 = extract<31:24>(v5006)
  t171 = extract<23:16>(v5006)
  t172 = extract<15:8>(v5006)
  t173 = extract<31:0>(v4681)
  t174 = (v5088 & 0x7ffffff)
  t175 = extract<31:0>((0x10 + v4681))
  t176 = (v5099 & 0x7ffffff)
  t177 = extract<31:0>(v5112)
  t178 = (v5119 & 0x7ffffff)
  t179 = (v5102 - v5091)
  t180 = (extract<31:0>(v5112) + zext<?>(v5132))
  t181 = (0x7ffffff & v5138)
  t182 = extract<63:56>(v4681)
  t183 = extract<55:48>(v4681)
  t184 = extract<47:40>(v4681)
  t185 = extract<39:32>(v4681)
  t186 = extract<31:24>(v4681)
  t187 = extract<23:16>(v4681)
  t188 = extract<15:8>(v4681)
  t189 = (v5147 - v5122)
  t190 = (extract<15:0>(v5182) + zext<?>(v5191))
  t191 = zext<?>(v5214)
  t192 = extract<63:56>(v5225)
  t193 = extract<55:48>(v5225)
  t194 = extract<47:40>(v5225)
  t195 = extract<39:32>(v5225)
  t196 = extract<31:24>(v5225)
  t197 = extract<23:16>(v5225)
  t198 = extract<15:8>(v5225)
  t199 = extract<63:56>(v5245)
  t200 = extract<55:48>(v5245)
  t201 = extract<47:40>(v5245)
  t202 = extract<39:32>(v5245)
  t203 = extract<31:24>(v5245)
  t204 = extract<23:16>(v5245)
  t205 = extract<15:8>(v5245)
  t206 = extract<63:56>(v5264)
  t207 = extract<55:48>(v5264)
  t208 = extract<47:40>(v5264)
  t209 = extract<39:32>(v5264)
  t210 = extract<31:24>(v5264)
  t211 = extract<23:16>(v5264)
  t212 = extract<15:8>(v5264)
  t213 = extract<63:56>(v5358)
  t214 = extract<55:48>(v5358)
  t215 = extract<47:40>(v5358)
  t216 = extract<39:32>(v5358)
  t217 = extract<31:24>(v5358)
  t218 = extract<23:16>(v5358)
  t219 = extract<15:8>(v5358)
  t220 = extract<63:56>(v5371)
  t221 = extract<55:48>(v5371)
  t222 = extract<47:40>(v5371)
  t223 = extract<39:32>(v5371)
  t224 = extract<31:24>(v5371)
  t225 = extract<23:16>(v5371)
  t226 = extract<15:8>(v5371)
  t227 = extract<63:56>(v5384)
  t228 = extract<55:48>(v5384)
  t229 = extract<47:40>(v5384)
  t230 = extract<39:32>(v5384)
  t231 = extract<31:24>(v5384)
  t232 = extract<23:16>(v5384)
  t233 = extract<15:8>(v5384)
  t234 = extract<63:56>(v5397)
  t235 = extract<55:48>(v5397)
  t236 = extract<47:40>(v5397)
  t237 = extract<39:32>(v5397)
  t238 = extract<31:24>(v5397)
  t239 = extract<23:16>(v5397)
  t240 = extract<15:8>(v5397)
  t241 = extract<63:56>(v5464)
  t242 = extract<55:48>(v5464)
  t243 = extract<47:40>(v5464)
  t244 = extract<39:32>(v5464)
  t245 = extract<31:24>(v5464)
  t246 = extract<23:16>(v5464)
  t247 = extract<15:8>(v5464)
  t248 = extract<63:56>(v7678)
  t249 = extract<55:48>(v7678)
  t250 = extract<47:40>(v7678)
  t251 = extract<39:32>(v7678)
  t252 = extract<31:24>(v7678)
  t253 = extract<23:16>(v7678)
  t254 = extract<15:8>(v7678)
  t255 = extract<63:56>(v7974)
  t256 = extract<55:48>(v7974)
  t257 = extract<47:40>(v7974)
  t258 = extract<39:32>(v7974)
  t259 = extract<31:24>(v7974)
  t260 = extract<23:16>(v7974)
  t261 = extract<15:8>(v7974)
  t262 = extract<63:56>(v8330)
  t263 = extract<55:48>(v8330)
  t264 = extract<47:40>(v8330)
  t265 = extract<39:32>(v8330)
  t266 = extract<31:24>(v8330)
  t267 = extract<23:16>(v8330)
  t268 = extract<15:8>(v8330)
  t269 = extract<63:56>(v8030)
  t270 = extract<55:48>(v8030)
  t271 = extract<47:40>(v8030)
  t272 = extract<39:32>(v8030)
  t273 = extract<31:24>(v8030)
  t274 = extract<23:16>(v8030)
  t275 = extract<15:8>(v8030)
  t276 = extract<63:56>(v8973)
  t277 = extract<55:48>(v8973)
  t278 = extract<47:40>(v8973)
  t279 = extract<39:32>(v8973)
  t280 = extract<31:24>(v8973)
  t281 = extract<23:16>(v8973)
  t282 = extract<15:8>(v8973)
  t283 = extract<63:56>(v8977)
  t284 = extract<55:48>(v8977)
  t285 = extract<47:40>(v8977)
  t286 = extract<39:32>(v8977)
  t287 = extract<31:24>(v8977)
  t288 = extract<23:16>(v8977)
  t289 = extract<15:8>(v8977)
  t290 = extract<63:56>(v8993)
  t291 = extract<55:48>(v8993)
  t292 = extract<47:40>(v8993)
  t293 = extract<39:32>(v8993)
  t294 = extract<31:24>(v8993)
  t295 = extract<23:16>(v8993)
  t296 = extract<15:8>(v8993)
  t297 = extract<63:56>(v8951)
  t298 = extract<55:48>(v8951)
  t299 = extract<47:40>(v8951)
  t300 = extract<39:32>(v8951)
  t301 = extract<31:24>(v8951)
  t302 = extract<23:16>(v8951)
  t303 = extract<15:8>(v8951)
  t304 = extract<63:56>(v8985)
  t305 = extract<55:48>(v8985)
  t306 = extract<47:40>(v8985)
  t307 = extract<39:32>(v8985)
  t308 = extract<31:24>(v8985)
  t309 = extract<23:16>(v8985)
  t310 = extract<15:8>(v8985)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fa11f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18089a288: mov rbp, rsp
    rbp = v2770;

    // 0x18089a292: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18089a2a4: mov rcx, r14
    rcx = v2792;

    // 0x18089a2b2: mov rsi, r14
    rsi = v2792;

    // 0x18089a2d5: mov r8, r14
    r8 = v2792;

    // 0x18089a2d8: xor r8, rdi
    r8 = v2868;

    // 0x18089a2df: mov rax, r8
    rax = v2879;

    // 0x18089a2e6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18089a2f9: mov rdx, r8
    rdx = v2879;

    // 0x18089a307: or rsi, r9
    rsi = v2838;

    // 0x18089a314: mov rbx, r14
    rbx = v2792;

    // 0x18089a317: xor rbx, r10
    rbx = v2938;

    // 0x18089a31e: mov rax, rbx
    rax = v2949;

    // 0x18089a325: mov r9, rbx
    r9 = v2949;

    // 0x18089a34e: mov r8, r14
    r8 = v2792;

    // 0x18089a351: xor r8, rdi
    r8 = v3011;

    // 0x18089a358: mov rax, r8
    rax = v3022;

    // 0x18089a35f: mov r10, r8
    r10 = v3022;

    // 0x18089a39c: mov rdi, rdx
    rdi = v3075;

    // 0x18089a3b4: mov rbx, r14
    rbx = v2792;

    // 0x18089a3b7: xor rbx, r10
    rbx = v3123;

    // 0x18089a3be: mov rax, rbx
    rax = v3134;

    // 0x18089a3c5: mov r15, rbx
    r15 = v3134;

    // 0x18089a3f8: mov r9, rax
    r9 = v3199;

    // 0x18089a40b: mov r10, r13
    r10 = v2892;

    // 0x18089a432: add rdi, rsi
    rdi = v2931;

    // 0x18089a435: mov rcx, r14
    rcx = v2792;

    // 0x18089a43b: imul rcx, r13
    rcx = v3279;

    // 0x18089a43f: mov rdx, rcx
    rdx = v3287;

    // 0x18089a46d: mov rsi, rcx
    rsi = v3340;

    // 0x18089a477: mov rax, r15
    rax = v3344;

    // 0x18089a480: mov rcx, rax
    rcx = v3356;

    // 0x18089a48d: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18089a495: mov rdx, r14
    rdx = v2792;

    // 0x18089a498: sub rdx, rax
    rdx = t1;

    // 0x18089a49b: imul rdx, r13
    rdx = v3389;

    // 0x18089a49f: add rdx, rax
    rdx = t2;

    // 0x18089a4ad: mov r8, rsi
    r8 = v3342;

    // 0x18089a4cf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18089a4de: mov rcx, r12
    rcx = v2673;

    // 0x18089a4ef: sub r12, r14
    r12 = v3502;

    // 0x18089a506: mov r9, r14
    r9 = v2792;

    // 0x18089a520: or rsi, rax
    rsi = v3529;

    // 0x18089a525: mov rax, r14
    rax = v2792;

    // 0x18089a549: mov rdi, rsi
    rdi = v3581;

    // 0x18089a54f: add r12, r14
    r12 = v2792;

    // 0x18089a552: sub rdi, r12
    rdi = v3646;

    // 0x18089a555: add rdi, rdx
    rdi = v3661;

    // 0x18089a558: imul rdi, r13
    rdi = v3669;

    // 0x18089a55c: mov rax, r15
    rax = v3344;

    // 0x18089a55f: sub rax, r12
    rax = v3681;

    // 0x18089a565: mov rsi, rax
    rsi = v3691;

    // 0x18089a568: add rdi, r12
    rdi = v3677;

    // 0x18089a57f: mov rcx, qword ptr [rcx + 0x50]
    rcx = v2234;

    // 0x18089a58a: mov r12, r14
    r12 = v2792;

    // 0x18089a590: mov rbx, r12
    rbx = v3744;

    // 0x18089a5b3: imul rax, r13
    rax = v3764;

    // 0x18089a5dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2798;

    // 0x18089a5e4: mov r11, qword ptr [rbp - 0x20]
    r11 = v2820;

    // 0x18089a5f2: or rcx, rax
    rcx = v3832;

    // 0x18089a600: mov rax, rdi
    rax = v3886;

    // 0x18089a606: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3199;

    // 0x18089a612: mov rdx, r15
    rdx = v3344;

    // 0x18089a618: sub rdx, rax
    rdx = v3917;

    // 0x18089a61b: imul rdx, r13
    rdx = v3925;

    // 0x18089a641: or rcx, rax
    rcx = v3971;

    // 0x18089a648: mov rsi, rdi
    rsi = v3886;

    // 0x18089a64b: mov rdx, rdi
    rdx = v3886;

    // 0x18089a659: mov rax, r15
    rax = v3344;

    // 0x18089a65f: sub rax, rdx
    rax = v4050;

    // 0x18089a662: imul rax, r13
    rax = v4058;

    // 0x18089a699: or rdi, rax
    rdi = v4109;

    // 0x18089a69c: mov rdx, rsi
    rdx = v4021;

    // 0x18089a6c1: mov rcx, rsi
    rcx = v4201;

    // 0x18089a6c8: or rbx, rcx
    rbx = v4177;

    // 0x18089a6d8: mov r8, qword ptr [rbp - 0x78]
    r8 = v3597;

    // 0x18089a6f0: add rdx, rdi
    rdx = v4141;

    // 0x18089a6f6: add rbx, rcx
    rbx = v4252;

    // 0x18089a6fd: mov rax, r15
    rax = v3344;

    // 0x18089a703: sub rax, rbx
    rax = v4298;

    // 0x18089a706: mov rsi, rax
    rsi = v4306;

    // 0x18089a709: add rbx, rdx
    rbx = v4268;

    // 0x18089a744: imul rcx, r13
    rcx = v4354;

    // 0x18089a75d: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3342;

    // 0x18089a77a: mov rcx, r9
    rcx = v4448;

    // 0x18089a781: or rdx, rcx
    rdx = v4407;

    // 0x18089a79c: or rdx, rcx
    rdx = v4503;

    // 0x18089a7a6: mov rax, qword ptr [rbp - 0x90]
    rax = v3242;

    // 0x18089a7ad: or rax, r12
    rax = v4414;

    // 0x18089a7b0: mov rcx, r15
    rcx = v3344;

    // 0x18089a7e8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2820;

    // 0x18089a7f3: or rcx, rax
    rcx = v4573;

    // 0x18089a805: add rax, rcx
    rax = v4629;

    // 0x18089a808: mov rdx, rax
    rdx = v4650;

    // 0x18089a825: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2673;

    // 0x18089a82c: mov r11, qword ptr [rbx + 0xb8]
    r11 = v2054;

    // 0x18089a833: mov rax, r11
    rax = v4681;

    // 0x18089a836: sub rax, rdx
    rax = t3;

    // 0x18089a839: add rcx, rax
    rcx = t4;

    // 0x18089a83c: imul rcx, r13
    rcx = v4693;

    // 0x18089a840: mov rax, r15
    rax = v3344;

    // 0x18089a846: sub rax, rcx
    rax = t5;

    // 0x18089a849: mov rdi, rax
    rdi = v4715;

    // 0x18089a84c: add rcx, rdx
    rcx = t6;

    // 0x18089a863: mov rcx, r14
    rcx = v2792;

    // 0x18089a883: imul rdx, r13
    rdx = v4765;

    // 0x18089a8ab: mov rax, r11
    rax = v4681;

    // 0x18089a8ae: mov r8, qword ptr [rbp - 0x80]
    r8 = v3470;

    // 0x18089a8b2: sub rax, r8
    rax = t7;

    // 0x18089a8b5: add rcx, rax
    rcx = t8;

    // 0x18089a8b8: imul rcx, r13
    rcx = v4837;

    // 0x18089a8c6: mov r9, r10
    r9 = v3232;

    // 0x18089a8d3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3450;

    // 0x18089a8d7: add rdx, rcx
    rdx = t9;

    // 0x18089a8da: mov rsi, rcx
    rsi = v4845;

    // 0x18089a8dd: sub rax, rdx
    rax = t10;

    // 0x18089a8ea: add rcx, rax
    rcx = t11;

    // 0x18089a8fc: mov r10, r12
    r10 = v4414;

    // 0x18089a91b: sub r15, rsi
    r15 = t12;

    // 0x18089a91e: sub r15, rcx
    r15 = v4960;

    // 0x18089a92b: add rax, r15
    rax = t13;

    // 0x18089a92e: add rsi, r8
    rsi = t14;

    // 0x18089a931: add rsi, rcx
    rsi = v4986;

    // 0x18089a938: add rsi, rax
    rsi = v4994;

    // 0x18089a949: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4141;

    // 0x18089a961: imul rcx, r13
    rcx = v5039;

    // 0x18089a965: imul rax, r13
    rax = v5029;

    // 0x18089a969: mov rdx, rax
    rdx = v5062;

    // 0x18089a96f: mov r9, rcx
    r9 = v5058;

    // 0x18089a97a: mov r15d, r11d
    r15 = t15;

    // 0x18089a97d: and r15d, esi
    r15 = t16;

    // 0x18089a980: lea r8d, [r11 + 0x10]
    r8 = t17;

    // 0x18089a984: and r8d, esi
    r8 = t18;

    // 0x18089a987: mov r12, r11
    r12 = v4681;

    // 0x18089a98a: shr r12, 0x1b
    r12 = t19;

    // 0x18089a98e: mov r13d, r12d
    r13 = t20;

    // 0x18089a991: and r13d, esi
    r13 = t21;

    // 0x18089a997: adc r12d, 0
    r12 = t22;

    // 0x18089a99b: and esi, r12d
    rsi = t23;

    // 0x18089a99e: shl r12, 0x1b
    r12 = t24;

    // 0x18089a9a2: or r8, r12
    r8 = t25;

    // 0x18089a9a9: mov r15, r11
    r15 = v4681;

    // 0x18089a9ac: shr r15, 0x36
    r15 = t26;

    // 0x18089a9b3: adc r15w, 0
    r15 = t27;

    // 0x18089a9c2: and r12, r8
    r12 = t28;

    // 0x18089a9c5: movzx esi, r15w
    rsi = t29;

    // 0x18089a9c9: shl rsi, 0x36
    rsi = t30;

    // 0x18089a9cd: or r12, rsi
    r12 = t31;

    // 0x18089a9d7: mov rsi, r12
    rsi = v5225;

    // 0x18089a9da: sub rsi, rdi
    rsi = t32;

    // 0x18089a9e1: sbb r11, r14
    r11 = t33;

    // 0x18089a9eb: sub rsi, rax
    rsi = t34;

    // 0x18089a9ee: sbb r11, rcx
    r11 = t35;

    // 0x18089a9f9: add rsi, rdx
    rsi = v5068;

    // 0x18089aa0d: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x18089aa14: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x18089aa1f: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x18089aa2d: mov rcx, qword ptr [rbx + 0xa0]
    rcx = v2055;

    // 0x18089aa3b: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2058;

    // 0x18089aa7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3366;

    // 0x18089aa82: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3401;

    // 0x18089aa89: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3420;

    // 0x18089aa9e: mov r8, r14
    r8 = v2792;

    // 0x18089aaa1: xor r8, rax
    r8 = v5479;

    // 0x18089aaa8: mov rsi, r8
    rsi = v5490;

    // 0x18089aaaf: mov rdx, r8
    rdx = v5490;

    // 0x18089aacd: mov r15, r14
    r15 = v2792;

    // 0x18089aad0: xor r15, r8
    r15 = v5532;

    // 0x18089aad7: mov rsi, r15
    rsi = v5543;

    // 0x18089aade: mov r9, r15
    r9 = v5543;

    // 0x18089ab03: mov r12, r14
    r12 = v2792;

    // 0x18089ab06: xor r12, r15
    r12 = v5598;

    // 0x18089ab0d: mov rsi, r12
    rsi = v5609;

    // 0x18089ab14: mov r8, r12
    r8 = v5609;

    // 0x18089ab42: mov r15, r14
    r15 = v2792;

    // 0x18089ab45: xor r15, r9
    r15 = v5670;

    // 0x18089ab4c: mov rsi, r15
    rsi = v5681;

    // 0x18089ab53: mov r12, r15
    r12 = v5681;

    // 0x18089ab98: mov r15, r14
    r15 = v2792;

    // 0x18089ab9b: xor r15, r9
    r15 = v5766;

    // 0x18089aba2: mov rsi, r15
    rsi = v5777;

    // 0x18089aba9: mov r12, r15
    r12 = v5777;

    // 0x18089abb6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3794;

    // 0x18089abbd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3813;

    // 0x18089abc4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3701;

    // 0x18089abf1: mov rdi, rcx
    rdi = v5859;

    // 0x18089ac05: mov r10, r14
    r10 = v2792;

    // 0x18089ac08: xor r10, r8
    r10 = v5879;

    // 0x18089ac0f: mov rsi, r10
    rsi = v5890;

    // 0x18089ac16: mov r11, qword ptr [rbp - 0x88]
    r11 = v3232;

    // 0x18089ac26: mov r9, r10
    r9 = v5890;

    // 0x18089ac44: mov r10, r14
    r10 = v2792;

    // 0x18089ac47: mov rbx, r14
    rbx = v2792;

    // 0x18089ac4a: xor r10, r8
    r10 = v5953;

    // 0x18089ac51: mov rsi, r10
    rsi = v5966;

    // 0x18089ac58: mov r15, r10
    r15 = v5966;

    // 0x18089ac73: mov r14, r11
    r14 = v5903;

    // 0x18089ac76: mov r11, qword ptr [rbp - 0x100]
    r11 = v3267;

    // 0x18089ac8e: sub r8, rax
    r8 = v6038;

    // 0x18089ac91: imul r8, rcx
    r8 = v6040;

    // 0x18089acbd: mov r15, rbx
    r15 = v5957;

    // 0x18089acc0: xor r15, r10
    r15 = v6087;

    // 0x18089acc7: mov rsi, r15
    rsi = v6098;

    // 0x18089acce: mov r12, r15
    r12 = v6098;

    // 0x18089ad11: mov r12, rbx
    r12 = v5957;

    // 0x18089ad14: xor r12, r15
    r12 = v6186;

    // 0x18089ad1b: mov rsi, r12
    rsi = v6197;

    // 0x18089ad22: mov r13, r12
    r13 = v6197;

    // 0x18089ad2f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3868;

    // 0x18089ad33: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3900;

    // 0x18089ad37: add rcx, rsi
    rcx = v6230;

    // 0x18089ad3a: mov rsi, qword ptr [rbp - 8]
    rsi = v3933;

    // 0x18089ad71: mov rdi, rcx
    rdi = v6298;

    // 0x18089ad82: mov r15, rbx
    r15 = v5957;

    // 0x18089ad85: xor r15, r10
    r15 = v6318;

    // 0x18089ad8c: mov rsi, r15
    rsi = v6329;

    // 0x18089ad93: mov r12, r15
    r12 = v6329;

    // 0x18089ad9d: shr r12, cl
    r12 = v6346;

    // 0x18089adaa: add r8, rax
    r8 = v6048;

    // 0x18089adc7: mov r10, rbx
    r10 = v5957;

    // 0x18089adca: xor r10, r9
    r10 = v6406;

    // 0x18089add1: mov rsi, r10
    rsi = v6417;

    // 0x18089ade1: mov r12, r10
    r12 = v6417;

    // 0x18089adeb: shr r12, cl
    r12 = v6451;

    // 0x18089adf2: add rax, r8
    rax = v6380;

    // 0x18089ae06: mov r9, rbx
    r9 = v5957;

    // 0x18089ae09: xor r9, r8
    r9 = v6490;

    // 0x18089ae10: mov rsi, r9
    rsi = v6501;

    // 0x18089ae17: mov r10, r9
    r10 = v6501;

    // 0x18089ae2e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3342;

    // 0x18089ae45: mov r13, rax
    r13 = v6471;

    // 0x18089ae57: mov r14, rsi
    r14 = v6592;

    // 0x18089ae6c: mov rax, qword ptr [rbp - 0x60]
    rax = v4003;

    // 0x18089ae70: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4033;

    // 0x18089ae74: lea r8, [rcx + rax]
    r8 = v6622;

    // 0x18089ae7c: mov rdi, rsi
    rdi = v6628;

    // 0x18089ae90: mov r10, rbx
    r10 = v5957;

    // 0x18089ae93: xor r10, r9
    r10 = v6643;

    // 0x18089ae9a: mov rsi, r10
    rsi = v6654;

    // 0x18089aea1: mov r15, r10
    r15 = v6654;

    // 0x18089aeab: shr r15, cl
    r15 = v6671;

    // 0x18089aeae: mov rax, qword ptr [rbp - 0x70]
    rax = v4066;

    // 0x18089aeb9: mov rax, qword ptr [rbp - 0xc8]
    rax = v4384;

    // 0x18089aec0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4416;

    // 0x18089aec7: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4316;

    // 0x18089aefc: mov r15, rbx
    r15 = v5957;

    // 0x18089aeff: mov r9, rbx
    r9 = v5957;

    // 0x18089af02: xor r9, r8
    r9 = v6749;

    // 0x18089af09: mov rsi, r9
    rsi = v6762;

    // 0x18089af10: mov r10, r9
    r10 = v6762;

    // 0x18089af4d: mov r9, r15
    r9 = v6751;

    // 0x18089af50: xor r9, r8
    r9 = v6855;

    // 0x18089af57: mov rsi, r9
    rsi = v6866;

    // 0x18089af5e: mov r10, r9
    r10 = v6866;

    // 0x18089af6e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4517;

    // 0x18089af75: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4554;

    // 0x18089af80: mov rax, qword ptr [rbp - 0xb8]
    rax = v4725;

    // 0x18089af87: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4787;

    // 0x18089af8e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4901;

    // 0x18089afa6: sub r10, r14
    r10 = v6945;

    // 0x18089afa9: mov r11, r14
    r11 = v6596;

    // 0x18089afca: mov r13, r15
    r13 = v6751;

    // 0x18089afcd: mov r10, r15
    r10 = v6751;

    // 0x18089afd0: xor r10, r9
    r10 = v6984;

    // 0x18089afd7: mov rsi, r10
    rsi = v6997;

    // 0x18089afde: mov r12, qword ptr [rbp - 0x88]
    r12 = v3232;

    // 0x18089aff6: mov rdi, r10
    rdi = v6997;

    // 0x18089b001: shr rdi, cl
    rdi = v7038;

    // 0x18089b015: xor r15, r9
    r15 = v7065;

    // 0x18089b01c: mov rsi, r15
    rsi = v7074;

    // 0x18089b023: mov r10, r15
    r10 = v7074;

    // 0x18089b046: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4939;

    // 0x18089b056: add r9, qword ptr [rbp - 8]
    r9 = v6471;

    // 0x18089b0aa: mov rsi, r13
    rsi = v6986;

    // 0x18089b0ad: xor rsi, rdi
    rsi = v7219;

    // 0x18089b0b4: mov rax, rsi
    rax = v7230;

    // 0x18089b0bb: mov r15, rsi
    r15 = v7230;

    // 0x18089b0d3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5006;

    // 0x18089b10d: mov r15, r13
    r15 = v6986;

    // 0x18089b117: xor r15, rax
    r15 = v7332;

    // 0x18089b11e: mov rsi, r15
    rsi = v7354;

    // 0x18089b125: mov rdi, r15
    rdi = v7354;

    // 0x18089b164: xor r13, rdx
    r13 = v7440;

    // 0x18089b16b: mov rax, r13
    rax = v7449;

    // 0x18089b172: mov rdi, r13
    rdi = v7449;

    // 0x18089b18e: sub rdi, qword ptr [rbp - 0x98]
    rdi = v7500;

    // 0x18089b195: sub rdi, r14
    rdi = v7508;

    // 0x18089b198: sub rdi, rbx
    rdi = v7516;

    // 0x18089b1ac: add r9, rbx
    r9 = v7542;

    // 0x18089b1c7: mov r13, rdx
    r13 = v7570;

    // 0x18089b1ca: add rcx, rax
    rcx = v7560;

    // 0x18089b1cd: mov rdi, rcx
    rdi = v7583;

    // 0x18089b1d7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5358;

    // 0x18089b1de: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5397;

    // 0x18089b1e5: sub rcx, rsi
    rcx = t36;

    // 0x18089b1e8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7120;

    // 0x18089b1ec: or rdx, qword ptr [rbp - 0x68]
    rdx = v7173;

    // 0x18089b1f4: or rdx, r13
    rdx = v7581;

    // 0x18089b202: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v3310;

    // 0x18089b210: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6298;

    // 0x18089b217: or r8, rdx
    r8 = v7636;

    // 0x18089b21e: add r8, rsi
    r8 = v7606;

    // 0x18089b221: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x18089b239: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3232;

    // 0x18089b260: mov r12, qword ptr [rbp - 0x38]
    r12 = v6020;

    // 0x18089b264: imul r9, r12
    r9 = v7740;

    // 0x18089b26b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5371;

    // 0x18089b272: sub rcx, r9
    rcx = t37;

    // 0x18089b27f: add r10, rcx
    r10 = t38;

    // 0x18089b282: mov r8, rbx
    r8 = v7658;

    // 0x18089b285: mov rdi, rbx
    rdi = v7658;

    // 0x18089b29c: sub rbx, r8
    rbx = v7799;

    // 0x18089b2ac: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6579;

    // 0x18089b2b4: sub r10, r8
    r10 = v7774;

    // 0x18089b2b7: sub r10, r14
    r10 = v7831;

    // 0x18089b2be: add r8, r9
    r8 = v7754;

    // 0x18089b2c1: add r8, r14
    r8 = v7851;

    // 0x18089b2d1: add rdx, r10
    rdx = v7869;

    // 0x18089b2d4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5384;

    // 0x18089b2db: mov r8, rcx
    r8 = v7885;

    // 0x18089b2de: and r8, 0xffffffffffff0000
    r8 = t39;

    // 0x18089b2ea: or r9, r8
    r9 = t40;

    // 0x18089b2f0: sub rcx, r9
    rcx = t41;

    // 0x18089b2f3: mov r8, qword ptr [rbp - 0x90]
    r8 = v3242;

    // 0x18089b2fa: or r8, rax
    r8 = v7905;

    // 0x18089b2fd: or r8, rsi
    r8 = v7825;

    // 0x18089b304: or r8, r13
    r8 = v7581;

    // 0x18089b307: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7618;

    // 0x18089b30b: or r8, rsi
    r8 = v7954;

    // 0x18089b30e: or r8, rdi
    r8 = v7784;

    // 0x18089b315: add r8, r9
    r8 = v7898;

    // 0x18089b31f: or rax, r15
    rax = v7647;

    // 0x18089b322: mov r8, qword ptr [rbp - 0x78]
    r8 = v4681;

    // 0x18089b326: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5225;

    // 0x18089b32d: sub r8, rcx
    r8 = t42;

    // 0x18089b330: or rax, r13
    rax = v7993;

    // 0x18089b333: or rax, rsi
    rax = v8012;

    // 0x18089b336: imul rax, r8
    rax = v8004;

    // 0x18089b33a: add rax, rcx
    rax = t43;

    // 0x18089b33d: mov r8, qword ptr [rbp - 0x48]
    r8 = v4141;

    // 0x18089b341: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5423;

    // 0x18089b34c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6986;

    // 0x18089b353: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5410;

    // 0x18089b37e: mov r12, r9
    r12 = v8111;

    // 0x18089b381: imul r12, rcx
    r12 = v8065;

    // 0x18089b385: mov r13, r9
    r13 = v8111;

    // 0x18089b388: imul r13, rsi
    r13 = v8042;

    // 0x18089b38c: mov rbx, r13
    rbx = v8126;

    // 0x18089b392: mov r15, r12
    r15 = v8120;

    // 0x18089b398: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3342;

    // 0x18089b3a2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3232;

    // 0x18089b3ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5245;

    // 0x18089b3b0: sub rcx, r13
    rcx = t44;

    // 0x18089b3b3: mov r14, qword ptr [rbp - 0x188]
    r14 = v5264;

    // 0x18089b3ba: sbb r14, r12
    r14 = t45;

    // 0x18089b3c9: add rbx, rcx
    rbx = v8187;

    // 0x18089b3cf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x18089b3e4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4939;

    // 0x18089b412: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6628;

    // 0x18089b41e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8042;

    // 0x18089b425: mov r8, qword ptr [rbp - 0x18]
    r8 = v8065;

    // 0x18089b42c: mov r13, rcx
    r13 = v8218;

    // 0x18089b42f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7974;

    // 0x18089b43d: sub rdx, qword ptr [rbp - 0x20]
    rdx = v8310;

    // 0x18089b441: sbb r8, r14
    r8 = v8320;

    // 0x18089b44b: mov rax, rdx
    rax = v8343;

    // 0x18089b455: or rdx, r8
    rdx = v8377;

    // 0x18089b458: add rax, rbx
    rax = v8202;

    // 0x18089b465: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6579;

    // 0x18089b469: or rdx, qword ptr [rbp - 0x38]
    rdx = v6020;

    // 0x18089b46d: or rdx, qword ptr [rbp - 8]
    rdx = v8417;

    // 0x18089b471: or rdx, qword ptr [rbp - 0x58]
    rdx = v8424;

    // 0x18089b475: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6986;

    // 0x18089b47c: mov rdi, rcx
    rdi = v8438;

    // 0x18089b47f: mov r8, qword ptr [rbp - 0x48]
    r8 = v4141;

    // 0x18089b486: or rdx, qword ptr [rbp - 0x28]
    rdx = v8431;

    // 0x18089b48a: imul rdx, rdi
    rdx = v8444;

    // 0x18089b491: mov r12, qword ptr [rbp - 0x190]
    r12 = v5449;

    // 0x18089b498: sub r12, rcx
    r12 = v8471;

    // 0x18089b49b: mov r15, qword ptr [rbp - 0x198]
    r15 = v5436;

    // 0x18089b4a2: sbb r15, 0
    r15 = v8481;

    // 0x18089b4a6: mov rbx, r9
    rbx = v8111;

    // 0x18089b4b1: mov rdi, r9
    rdi = v8497;

    // 0x18089b4b4: add rdi, rcx
    rdi = v8438;

    // 0x18089b4b7: mov r8, rbx
    r8 = v8493;

    // 0x18089b4c1: mov r14, qword ptr [rbp - 0x78]
    r14 = v4681;

    // 0x18089b4c5: sub r14, rcx
    r14 = v8528;

    // 0x18089b4c8: sbb r11, r11
    r11 = t46;

    // 0x18089b4cb: sub r14, r9
    r14 = v8530;

    // 0x18089b4ce: sbb r11, rbx
    r11 = t47;

    // 0x18089b4d9: add rdi, r14
    rdi = v8566;

    // 0x18089b4e6: mov rax, r12
    rax = v8473;

    // 0x18089b4e9: sub rax, r9
    rax = v8597;

    // 0x18089b4ec: mov rcx, r15
    rcx = v8483;

    // 0x18089b4ef: sbb rcx, rbx
    rcx = v8607;

    // 0x18089b4f2: sub rax, r14
    rax = v8599;

    // 0x18089b4f5: sbb rcx, r11
    rcx = v8609;

    // 0x18089b500: add rax, rdi
    rax = v8570;

    // 0x18089b506: mov r12, r13
    r12 = v8328;

    // 0x18089b53d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5859;

    // 0x18089b560: add rdx, rdi
    rdx = v8727;

    // 0x18089b563: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8729;

    // 0x18089b57d: sub rdi, r8
    rdi = v8741;

    // 0x18089b592: sub rdi, r9
    rdi = v8763;

    // 0x18089b5a7: sub rdi, r10
    rdi = v8785;

    // 0x18089b5bc: sub rdi, r11
    rdi = v8807;

    // 0x18089b5d1: add rax, qword ptr [rbp - 0x110]
    rax = v3729;

    // 0x18089b5db: add rax, r8
    rax = v8859;

    // 0x18089b5de: add rax, r9
    rax = v8867;

    // 0x18089b5e1: add rax, r10
    rax = v8875;

    // 0x18089b5e4: add rax, r11
    rax = v8883;

    // 0x18089b5e7: add rax, rbx
    rax = v8891;

    // 0x18089b605: pop rbp
    rbp = v2057;

    // 0x1803b2f5f: mov rsp, r12
    rsp = v8657;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7678;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7877;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8330;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8030;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v8463;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8967;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8965;

    // 0x180185aad: mov rdx, rcx
    rdx = v8965;

    // 0x180185ab0: imul rdx, rax
    rdx = t48;

    // 0x180185ab4: mov r15, rdx
    r15 = v9117;

    // 0x180185ab7: shr r15, 0x20
    r15 = t49;

    // 0x180185abb: mov rcx, rdx
    rcx = v9117;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t50;

    // 0x180185ac2: shr r15, cl
    r15 = t51;

    // 0x180185ac5: xor r15, rdx
    r15 = t52;

    // 0x180185ac8: imul r15, rax
    r15 = t53;

    // 0x180185acc: xor r15, rbx
    r15 = t54;

    // 0x180185ad9: imul rax, r15
    rax = t55;

    // 0x180185ae4: neg rax
    rax = t56;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t57;

    // 0x180185b00: neg rax
    rax = t58;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t59;

    // 0x180185b1c: neg rax
    rax = t60;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t61;

    // 0x180185b38: neg rax
    rax = t62;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t63;

    // 0x180185b57: xor r8, rbx
    r8 = t64;

    // 0x180185b5a: xor r8, rax
    r8 = t65;

    // 0x180185b67: imul rax, r15
    rax = t66;

    // 0x180185b72: sub r9, rax
    r9 = t67;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t68;
    *(uint8_t*)0x7fff001fee4e = t69;
    *(uint8_t*)0x7fff001fee4d = t70;
    *(uint8_t*)0x7fff001fee4c = t71;
    *(uint8_t*)0x7fff001fee4b = t72;
    *(uint8_t*)0x7fff001fee4a = t73;
    *(uint8_t*)0x7fff001fee49 = t74;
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
    *(uint8_t*)0x7fff001fee7f = t75;
    *(uint8_t*)0x7fff001fee7e = t76;
    *(uint8_t*)0x7fff001fee7d = t77;
    *(uint8_t*)0x7fff001fee7c = t78;
    *(uint8_t*)0x7fff001fee7b = t79;
    *(uint8_t*)0x7fff001fee7a = t80;
    *(uint8_t*)0x7fff001fee79 = t81;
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
    *(uint8_t*)0x7fff001fee27 = t82;
    *(uint8_t*)0x7fff001fee26 = t83;
    *(uint8_t*)0x7fff001fee25 = t84;
    *(uint8_t*)0x7fff001fee24 = t85;
    *(uint8_t*)0x7fff001fee23 = t86;
    *(uint8_t*)0x7fff001fee22 = t87;
    *(uint8_t*)0x7fff001fee21 = t88;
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
    *(uint8_t*)0x7fff001feebf = t89;
    *(uint8_t*)0x7fff001feebe = t90;
    *(uint8_t*)0x7fff001feebd = t91;
    *(uint8_t*)0x7fff001feebc = t92;
    *(uint8_t*)0x7fff001feebb = t93;
    *(uint8_t*)0x7fff001feeba = t94;
    *(uint8_t*)0x7fff001feeb9 = t95;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t96;
    *(uint8_t*)0x7fff001feec6 = t97;
    *(uint8_t*)0x7fff001feec5 = t98;
    *(uint8_t*)0x7fff001feec4 = t99;
    *(uint8_t*)0x7fff001feec3 = t100;
    *(uint8_t*)0x7fff001feec2 = t101;
    *(uint8_t*)0x7fff001feec1 = t102;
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
    *(uint8_t*)0x7fff001feee7 = t103;
    *(uint8_t*)0x7fff001feee6 = t104;
    *(uint8_t*)0x7fff001feee5 = t105;
    *(uint8_t*)0x7fff001feee4 = t106;
    *(uint8_t*)0x7fff001feee3 = t107;
    *(uint8_t*)0x7fff001feee2 = t108;
    *(uint8_t*)0x7fff001feee1 = t109;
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
    *(uint8_t*)0x7fff001feeff = t110;
    *(uint8_t*)0x7fff001feefe = t111;
    *(uint8_t*)0x7fff001feefd = t112;
    *(uint8_t*)0x7fff001feefc = t113;
    *(uint8_t*)0x7fff001feefb = t114;
    *(uint8_t*)0x7fff001feefa = t115;
    *(uint8_t*)0x7fff001feef9 = t116;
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
    *(uint8_t*)0x7fff001fef0f = t117;
    *(uint8_t*)0x7fff001fef0e = t118;
    *(uint8_t*)0x7fff001fef0d = t119;
    *(uint8_t*)0x7fff001fef0c = t120;
    *(uint8_t*)0x7fff001fef0b = t121;
    *(uint8_t*)0x7fff001fef0a = t122;
    *(uint8_t*)0x7fff001fef09 = t123;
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
    *(uint8_t*)0x7fff001fef37 = t124;
    *(uint8_t*)0x7fff001fef36 = t125;
    *(uint8_t*)0x7fff001fef35 = t126;
    *(uint8_t*)0x7fff001fef34 = t127;
    *(uint8_t*)0x7fff001fef33 = t128;
    *(uint8_t*)0x7fff001fef32 = t129;
    *(uint8_t*)0x7fff001fef31 = t130;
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
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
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
    *(uint8_t*)0x7fff001fef7f = t138;
    *(uint8_t*)0x7fff001fef7e = t139;
    *(uint8_t*)0x7fff001fef7d = t140;
    *(uint8_t*)0x7fff001fef7c = t141;
    *(uint8_t*)0x7fff001fef7b = t142;
    *(uint8_t*)0x7fff001fef7a = t143;
    *(uint8_t*)0x7fff001fef79 = t144;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t145;
    *(uint8_t*)0x7fff001fefbe = t146;
    *(uint8_t*)0x7fff001fefbd = t147;
    *(uint8_t*)0x7fff001fefbc = t148;
    *(uint8_t*)0x7fff001fefbb = t149;
    *(uint8_t*)0x7fff001fefba = t150;
    *(uint8_t*)0x7fff001fefb9 = t151;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e1834: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fa1201: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fa1212: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18089a287: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18089a2aa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2798;

    // 0x18089a2b9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x18089a2c0: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a3e7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8555c57c35206a7;

    // 0x18089a3fb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3199;

    // 0x18089a40e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb84b710bb9cc87;

    // 0x18089a414: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3242;

    // 0x18089a425: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb84b710bb9cc88;

    // 0x18089a44e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfa051b0a95542ad7;

    // 0x18089a454: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3310;

    // 0x18089a467: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfa051b0a95542ad8;

    // 0x18089a486: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3366;

    // 0x18089a4a2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t152;
    *(uint8_t*)0x7fff001fed96 = t153;
    *(uint8_t*)0x7fff001fed95 = t154;
    *(uint8_t*)0x7fff001fed94 = t155;
    *(uint8_t*)0x7fff001fed93 = t156;
    *(uint8_t*)0x7fff001fed92 = t157;
    *(uint8_t*)0x7fff001fed91 = t158;
    *(uint64_t*)0x7fff001fed90 = v3401;

    // 0x18089a4b0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3342;

    // 0x18089a4b7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3420;

    // 0x18089a4cb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3450;

    // 0x18089a4da: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3470;

    // 0x18089a4e1: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18089a512: cmp esi, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x18089a52c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3597;

    // 0x18089a530: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a56b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3701;

    // 0x18089a583: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3729;

    // 0x18089a5ba: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3794;

    // 0x18089a5c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3813;

    // 0x18089a5e1: cmp rax, rsi
    *(bytes<0>*)<sym> = v3832;

    // 0x18089a5f5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3868;

    // 0x18089a60e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3900;

    // 0x18089a61f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3933;

    // 0x18089a634: cmp rax, rsi
    *(bytes<0>*)<sym> = v3971;

    // 0x18089a644: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4003;

    // 0x18089a655: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4033;

    // 0x18089a666: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4066;

    // 0x18089a677: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0xcadccff1;

    // 0x18089a68b: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a6a2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4141;

    // 0x18089a6b7: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a6cd: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a70c: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4316;

    // 0x18089a74b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4384;

    // 0x18089a768: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4416;

    // 0x18089a771: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a786: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a79f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4517;

    // 0x18089a7ba: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4554;

    // 0x18089a7e1: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0xa4;
    *(uint8_t*)0x7fff001fede6 = 0x3;
    *(uint8_t*)0x7fff001fede5 = 0x1;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0xa4030101;

    // 0x18089a7e4: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a84f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t159;
    *(uint8_t*)0x7fff001fed7e = t160;
    *(uint8_t*)0x7fff001fed7d = t161;
    *(uint8_t*)0x7fff001fed7c = t162;
    *(uint8_t*)0x7fff001fed7b = t163;
    *(uint8_t*)0x7fff001fed7a = t164;
    *(uint8_t*)0x7fff001fed79 = t165;
    *(uint64_t*)0x7fff001fed78 = v4725;

    // 0x18089a88a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4787;

    // 0x18089a8c9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x46;
    *(uint8_t*)0x7fff001fedae = 0x84;
    *(uint8_t*)0x7fff001fedad = 0xb1;
    *(uint8_t*)0x7fff001fedac = 0xa8;
    *(uint8_t*)0x7fff001fedab = 0x5b;
    *(uint8_t*)0x7fff001fedaa = 0xfc;
    *(uint8_t*)0x7fff001feda9 = 0xcf;
    *(uint64_t*)0x7fff001feda8 = v3232;

    // 0x18089a8f1: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4901;

    // 0x18089a90b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9ecf8068586efb98;

    // 0x18089a911: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4939;

    // 0x18089a93b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t166;
    *(uint8_t*)0x7fff001fecde = t167;
    *(uint8_t*)0x7fff001fecdd = t168;
    *(uint8_t*)0x7fff001fecdc = t169;
    *(uint8_t*)0x7fff001fecdb = t170;
    *(uint8_t*)0x7fff001fecda = t171;
    *(uint8_t*)0x7fff001fecd9 = t172;
    *(uint64_t*)0x7fff001fecd8 = v5006;

    // 0x18089a95a: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3267;

    // 0x18089a97a: mov r15d, r11d
    *(bytes<0>*)<sym> = t173;

    // 0x18089a97d: and r15d, esi
    *(bytes<0>*)<sym> = t174;

    // 0x18089a980: lea r8d, [r11 + 0x10]
    *(bytes<0>*)<sym> = t175;

    // 0x18089a984: and r8d, esi
    *(bytes<0>*)<sym> = t176;

    // 0x18089a98e: mov r13d, r12d
    *(bytes<0>*)<sym> = t177;

    // 0x18089a991: and r13d, esi
    *(bytes<0>*)<sym> = t178;

    // 0x18089a994: cmp r8d, r15d
    *(bytes<0>*)<sym> = t179;

    // 0x18089a997: adc r12d, 0
    *(bytes<0>*)<sym> = t180;

    // 0x18089a99b: and esi, r12d
    *(bytes<0>*)<sym> = t181;

    // 0x18089a9a5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t182;
    *(uint8_t*)0x7fff001fedbe = t183;
    *(uint8_t*)0x7fff001fedbd = t184;
    *(uint8_t*)0x7fff001fedbc = t185;
    *(uint8_t*)0x7fff001fedbb = t186;
    *(uint8_t*)0x7fff001fedba = t187;
    *(uint8_t*)0x7fff001fedb9 = t188;
    *(uint64_t*)0x7fff001fedb8 = v4681;

    // 0x18089a9b0: cmp esi, r13d
    *(bytes<0>*)<sym> = t189;

    // 0x18089a9c5: movzx esi, r15w
    *(bytes<0>*)<sym> = t190;
    *(bytes<0>*)<sym> = t191;

    // 0x18089a9d0: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t192;
    *(uint8_t*)0x7fff001fecb6 = t193;
    *(uint8_t*)0x7fff001fecb5 = t194;
    *(uint8_t*)0x7fff001fecb4 = t195;
    *(uint8_t*)0x7fff001fecb3 = t196;
    *(uint8_t*)0x7fff001fecb2 = t197;
    *(uint8_t*)0x7fff001fecb1 = t198;
    *(uint64_t*)0x7fff001fecb0 = v5225;

    // 0x18089a9dd: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t199;
    *(uint8_t*)0x7fff001fee16 = t200;
    *(uint8_t*)0x7fff001fee15 = t201;
    *(uint8_t*)0x7fff001fee14 = t202;
    *(uint8_t*)0x7fff001fee13 = t203;
    *(uint8_t*)0x7fff001fee12 = t204;
    *(uint8_t*)0x7fff001fee11 = t205;
    *(uint64_t*)0x7fff001fee10 = v5245;

    // 0x18089a9e4: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t206;
    *(uint8_t*)0x7fff001fecae = t207;
    *(uint8_t*)0x7fff001fecad = t208;
    *(uint8_t*)0x7fff001fecac = t209;
    *(uint8_t*)0x7fff001fecab = t210;
    *(uint8_t*)0x7fff001fecaa = t211;
    *(uint8_t*)0x7fff001feca9 = t212;
    *(uint64_t*)0x7fff001feca8 = v5264;

    // 0x18089a9fc: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5307;

    // 0x18089aa06: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5326;

    // 0x18089aa10: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0x26;
    *(uint8_t*)0x7fff001fedb4 = 0xb3;
    *(uint8_t*)0x7fff001fedb3 = 0xd7;
    *(uint8_t*)0x7fff001fedb2 = 0xa1;
    *(uint8_t*)0x7fff001fedb1 = 0xd3;
    *(uint64_t*)0x7fff001fedb0 = v5345;

    // 0x18089aa18: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t213;
    *(uint8_t*)0x7fff001fecce = t214;
    *(uint8_t*)0x7fff001feccd = t215;
    *(uint8_t*)0x7fff001feccc = t216;
    *(uint8_t*)0x7fff001feccb = t217;
    *(uint8_t*)0x7fff001fecca = t218;
    *(uint8_t*)0x7fff001fecc9 = t219;
    *(uint64_t*)0x7fff001fecc8 = v5358;

    // 0x18089aa26: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t220;
    *(uint8_t*)0x7fff001fecc6 = t221;
    *(uint8_t*)0x7fff001fecc5 = t222;
    *(uint8_t*)0x7fff001fecc4 = t223;
    *(uint8_t*)0x7fff001fecc3 = t224;
    *(uint8_t*)0x7fff001fecc2 = t225;
    *(uint8_t*)0x7fff001fecc1 = t226;
    *(uint64_t*)0x7fff001fecc0 = v5371;

    // 0x18089aa34: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t227;
    *(uint8_t*)0x7fff001fecbe = t228;
    *(uint8_t*)0x7fff001fecbd = t229;
    *(uint8_t*)0x7fff001fecbc = t230;
    *(uint8_t*)0x7fff001fecbb = t231;
    *(uint8_t*)0x7fff001fecba = t232;
    *(uint8_t*)0x7fff001fecb9 = t233;
    *(uint64_t*)0x7fff001fecb8 = v5384;

    // 0x18089aa42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t234;
    *(uint8_t*)0x7fff001fecd6 = t235;
    *(uint8_t*)0x7fff001fecd5 = t236;
    *(uint8_t*)0x7fff001fecd4 = t237;
    *(uint8_t*)0x7fff001fecd3 = t238;
    *(uint8_t*)0x7fff001fecd2 = t239;
    *(uint8_t*)0x7fff001fecd1 = t240;
    *(uint64_t*)0x7fff001fecd0 = v5397;

    // 0x18089aa50: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5410;

    // 0x18089aa5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5423;

    // 0x18089aa66: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5436;

    // 0x18089aa74: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5449;

    // 0x18089aa90: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7 = t241;
    *(uint8_t*)0x6 = t242;
    *(uint8_t*)0x5 = t243;
    *(uint8_t*)0x4 = t244;
    *(uint8_t*)0x3 = t245;
    *(uint8_t*)0x2 = t246;
    *(uint8_t*)0x1 = t247;
    *(uint64_t*)0x0 = v5464;

    // 0x18089abcb: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v5810;

    // 0x18089abe3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4dbbc8d2afd8b503;

    // 0x18089abf4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5859;

    // 0x18089ac80: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6020;

    // 0x18089aca4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf798e0c28156ae4b;

    // 0x18089acad: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18089acf7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7f48b488df5bebd7;

    // 0x18089ad01: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18089ad5a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7996846f987b8358;

    // 0x18089ad66: mov dword ptr [rbp - 0xc], esi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x18089ad74: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6298;

    // 0x18089ae48: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6471;

    // 0x18089ae4f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6579;

    // 0x18089ae69: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe78a307a6d4dbc46;

    // 0x18089ae7f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6628;

    // 0x18089aeb5: mov dword ptr [rax + r8], ecx
    *(uint8_t*)0x7fff001fec83 = 0xca;
    *(uint8_t*)0x7fff001fec82 = 0xdc;
    *(uint8_t*)0x7fff001fec81 = 0xcf;
    *(uint8_t*)0x7fff001fec80 = 0xf1;
    *(uint32_t*)0x7fff001fec80 = 0xcadccff1;

    // 0x18089aece: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v6698;

    // 0x18089aee6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x15289caa99cbcb36;

    // 0x18089af3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x46cd284b36e85f66;

    // 0x18089af40: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18089af7c: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x18089af95: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v6912;

    // 0x18089afac: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6596;

    // 0x18089afeb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0xfc;
    *(uint8_t*)0x7fff001fed79 = 0xcf;
    *(uint64_t*)0x7fff001fed78 = v7014;

    // 0x18089b03e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7120;

    // 0x18089b06a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7173;

    // 0x18089b07f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x81b55a49c190f44e;

    // 0x18089b0da: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x18089b0f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x74806e31d5f095c0;

    // 0x18089b0fd: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18089b110: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6986;

    // 0x18089b153: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbe81322655c5afd9;

    // 0x18089b1d0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x38;
    *(uint8_t*)0x7fff001fed5e = 0x4d;
    *(uint8_t*)0x7fff001fed5d = 0x11;
    *(uint8_t*)0x7fff001fed5c = 0x10;
    *(uint8_t*)0x7fff001fed5b = 0xfb;
    *(uint8_t*)0x7fff001fed5a = 0xde;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v7583;

    // 0x18089b1f0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7618;

    // 0x18089b228: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0x11;
    *(uint8_t*)0x7fff001fee44 = 0x10;
    *(uint8_t*)0x7fff001fee43 = 0xfb;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0xbd;
    *(uint64_t*)0x7fff001fee40 = v7591;

    // 0x18089b22b: mov qword ptr [rcx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v7678;

    // 0x18089b300: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7581;

    // 0x18089b318: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v7974;

    // 0x18089b348: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v8042;

    // 0x18089b35a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v8065;

    // 0x18089b3c5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8187;

    // 0x18089b3d6: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7877;

    // 0x18089b436: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
    *(uint64_t*)0x7fff001feee0 = v8330;

    // 0x18089b444: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
    *(uint64_t*)0x7fff001feef8 = v8030;

    // 0x18089b45e: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8396;

    // 0x18089b4df: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8388;

    // 0x18089b509: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8463;

    // 0x18089b510: mov qword ptr [r13 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v8649;

    // 0x18089b517: mov qword ptr [r13 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8641;

    // 0x18089b52c: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8694;

    // 0x1803b2f62: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2f67;

    // 0x1803b2f6f: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2f74;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t276;
    *(uint8_t*)0x7fff001feff6 = t277;
    *(uint8_t*)0x7fff001feff5 = t278;
    *(uint8_t*)0x7fff001feff4 = t279;
    *(uint8_t*)0x7fff001feff3 = t280;
    *(uint8_t*)0x7fff001feff2 = t281;
    *(uint8_t*)0x7fff001feff1 = t282;
    *(uint64_t*)0x7fff001feff0 = v8973;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t283;
    *(uint8_t*)0x7fff001fefee = t284;
    *(uint8_t*)0x7fff001fefed = t285;
    *(uint8_t*)0x7fff001fefec = t286;
    *(uint8_t*)0x7fff001fefeb = t287;
    *(uint8_t*)0x7fff001fefea = t288;
    *(uint8_t*)0x7fff001fefe9 = t289;
    *(uint64_t*)0x7fff001fefe8 = v8977;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8987;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t290;
    *(uint8_t*)0x7fff001fefde = t291;
    *(uint8_t*)0x7fff001fefdd = t292;
    *(uint8_t*)0x7fff001fefdc = t293;
    *(uint8_t*)0x7fff001fefdb = t294;
    *(uint8_t*)0x7fff001fefda = t295;
    *(uint8_t*)0x7fff001fefd9 = t296;
    *(uint64_t*)0x7fff001fefd8 = v8993;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t297;
    *(uint8_t*)0x7fff001fefd6 = t298;
    *(uint8_t*)0x7fff001fefd5 = t299;
    *(uint8_t*)0x7fff001fefd4 = t300;
    *(uint8_t*)0x7fff001fefd3 = t301;
    *(uint8_t*)0x7fff001fefd2 = t302;
    *(uint8_t*)0x7fff001fefd1 = t303;
    *(uint64_t*)0x7fff001fefd0 = v8951;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t304;
    *(uint8_t*)0x7fff001fefce = t305;
    *(uint8_t*)0x7fff001fefcd = t306;
    *(uint8_t*)0x7fff001fefcc = t307;
    *(uint8_t*)0x7fff001fefcb = t308;
    *(uint8_t*)0x7fff001fefca = t309;
    *(uint8_t*)0x7fff001fefc9 = t310;
    *(uint64_t*)0x7fff001fefc8 = v8985;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
