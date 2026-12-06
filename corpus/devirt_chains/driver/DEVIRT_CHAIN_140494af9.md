# Devirtualized pseudocode — chain driver_140494af9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494af9` |
| seed | `0xf3c24a88fd10ec67` |
| insns_emulated | `4000` |
| expected_insns | `901` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe4d7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 839 |
| raw mem_writes | 7241 |
| stmts after lifting | 8080 |
| constant-only writes before fold | 7427 |
| constant-only writes after fold  | 7427 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 6777 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe4d9
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3858 * v3856)
    t3 = (v5103 ^ v5099)
    t4 = (v5105 * v5099)
    t5 = (v5116 >> 0x3c)
    t6 = (v5125 >> 0x20)
    t7 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
    t8 = (v5143 ^ v5141)
    t9 = (v5145 * v5141)
   t10 = (v5156 >> 0x3c)
   t11 = (v5165 >> 0x20)
   t12 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
   t13 = (v5134 ^ v5112)
   t14 = (v5181 * v5099)
   t15 = (v5174 ^ v5152)
   t16 = (v5192 * v5141)
   t17 = (v5199 ^ v5188)
   t18 = (v5210 ^ v5203)
   t19 = (v5221 ^ v5219)
   t20 = (v5223 * v5219)
   t21 = (v5234 >> 0x3c)
   t22 = (v5243 >> 0x20)
   t23 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t24 = (v5252 ^ v5230)
   t25 = (v5259 * v5219)
   t26 = (v5266 ^ v5188)
   t27 = (v5277 ^ v5270)
   t28 = (v5279 | v5212)
   t29 = concat(extract<63:8>(v5270), ((v5331 == 1) ? 0x1 : 0x0))
   t30 = (v5337 ^ v5335)
   t31 = (v5339 * v5335)
   t32 = (v5350 >> 0x3c)
   t33 = (v5359 >> 0x20)
   t34 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t35 = (v5368 ^ v5346)
   t36 = (v5375 * v5335)
   t37 = concat(extract<63:8>(v5270), 0x0)
   t38 = (v5382 ^ v5188)
   t39 = concat(0x0, ((v5415 == 1) ? 0x1 : 0x0))
   t40 = (v5500 ^ v5498)
   t41 = (v5502 * v5498)
   t42 = (v5513 >> 0x3c)
   t43 = (v5522 >> 0x20)
   t44 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t45 = (v5531 ^ v5509)
   t46 = (v5558 * v5498)
   t47 = (v5565 ^ v5188)
   t48 = (v5586 + v5569)
   t49 = (v5588 + v5578)
   t50 = (v6209 * v6205)
   t51 = (v6198 + v6211)
   t52 = (v6242 + v5569)
   t53 = (v6293 + v6285)
   t54 = (v6447 * v6207)
   t55 = (v6454 - v6371)
   t56 = (v6470 * v6207)
   t57 = (v6476 * v6207)
   t58 = (v6472 + v6371)
   t59 = (v6478 - v6371)
   t60 = -(v6596)
   t61 = -(v6631)
   t62 = zext<?>(v6773)
   t63 = (v6774 - v6757)
   t64 = -(v6825)
   t65 = (v6862 * v6771)
   t66 = (v6874 * v6868)
   t67 = (v6881 + v6864)
   t68 = (v6868 * v6860)
   t69 = (v6893 + v3864)
   t70 = -(v6928)
   t71 = -(v6963)
   t72 = extract<63:56>(v2048)
   t73 = extract<55:48>(v2048)
   t74 = extract<47:40>(v2048)
   t75 = extract<39:32>(v2048)
   t76 = extract<31:24>(v2048)
   t77 = extract<23:16>(v2048)
   t78 = extract<15:8>(v2048)
   t79 = extract<63:56>(v2050)
   t80 = extract<55:48>(v2050)
   t81 = extract<47:40>(v2050)
   t82 = extract<39:32>(v2050)
   t83 = extract<31:24>(v2050)
   t84 = extract<23:16>(v2050)
   t85 = extract<15:8>(v2050)
   t86 = extract<63:56>(v2054)
   t87 = extract<55:48>(v2054)
   t88 = extract<47:40>(v2054)
   t89 = extract<39:32>(v2054)
   t90 = extract<31:24>(v2054)
   t91 = extract<23:16>(v2054)
   t92 = extract<15:8>(v2054)
   t93 = extract<63:56>(v2058)
   t94 = extract<55:48>(v2058)
   t95 = extract<47:40>(v2058)
   t96 = extract<39:32>(v2058)
   t97 = extract<31:24>(v2058)
   t98 = extract<23:16>(v2058)
   t99 = extract<15:8>(v2058)
  t100 = extract<63:56>(v2056)
  t101 = extract<55:48>(v2056)
  t102 = extract<47:40>(v2056)
  t103 = extract<39:32>(v2056)
  t104 = extract<31:24>(v2056)
  t105 = extract<23:16>(v2056)
  t106 = extract<15:8>(v2056)
  t107 = extract<63:56>(v2051)
  t108 = extract<55:48>(v2051)
  t109 = extract<47:40>(v2051)
  t110 = extract<39:32>(v2051)
  t111 = extract<31:24>(v2051)
  t112 = extract<23:16>(v2051)
  t113 = extract<15:8>(v2051)
  t114 = extract<63:56>(v2053)
  t115 = extract<55:48>(v2053)
  t116 = extract<47:40>(v2053)
  t117 = extract<39:32>(v2053)
  t118 = extract<31:24>(v2053)
  t119 = extract<23:16>(v2053)
  t120 = extract<15:8>(v2053)
  t121 = extract<63:56>(v2055)
  t122 = extract<55:48>(v2055)
  t123 = extract<47:40>(v2055)
  t124 = extract<39:32>(v2055)
  t125 = extract<31:24>(v2055)
  t126 = extract<23:16>(v2055)
  t127 = extract<15:8>(v2055)
  t128 = extract<63:56>(v2057)
  t129 = extract<55:48>(v2057)
  t130 = extract<47:40>(v2057)
  t131 = extract<39:32>(v2057)
  t132 = extract<31:24>(v2057)
  t133 = extract<23:16>(v2057)
  t134 = extract<15:8>(v2057)
  t135 = extract<63:56>(v2403)
  t136 = extract<55:48>(v2403)
  t137 = extract<47:40>(v2403)
  t138 = extract<39:32>(v2403)
  t139 = extract<31:24>(v2403)
  t140 = extract<23:16>(v2403)
  t141 = extract<15:8>(v2403)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2049)
  t150 = extract<55:48>(v2049)
  t151 = extract<47:40>(v2049)
  t152 = extract<39:32>(v2049)
  t153 = extract<31:24>(v2049)
  t154 = extract<23:16>(v2049)
  t155 = extract<15:8>(v2049)
  t156 = extract<63:56>(v3568)
  t157 = extract<55:48>(v3568)
  t158 = extract<47:40>(v3568)
  t159 = extract<39:32>(v3568)
  t160 = extract<31:24>(v3568)
  t161 = extract<23:16>(v3568)
  t162 = extract<15:8>(v3568)
  t163 = extract<63:56>(v3583)
  t164 = extract<55:48>(v3583)
  t165 = extract<47:40>(v3583)
  t166 = extract<39:32>(v3583)
  t167 = extract<31:24>(v3583)
  t168 = extract<23:16>(v3583)
  t169 = extract<15:8>(v3583)
  t170 = extract<63:56>(v3596)
  t171 = extract<55:48>(v3596)
  t172 = extract<47:40>(v3596)
  t173 = extract<39:32>(v3596)
  t174 = extract<31:24>(v3596)
  t175 = extract<23:16>(v3596)
  t176 = extract<15:8>(v3596)
  t177 = extract<63:56>(v3622)
  t178 = extract<55:48>(v3622)
  t179 = extract<47:40>(v3622)
  t180 = extract<39:32>(v3622)
  t181 = extract<31:24>(v3622)
  t182 = extract<23:16>(v3622)
  t183 = extract<15:8>(v3622)
  t184 = extract<63:56>(v3635)
  t185 = extract<55:48>(v3635)
  t186 = extract<47:40>(v3635)
  t187 = extract<39:32>(v3635)
  t188 = extract<31:24>(v3635)
  t189 = extract<23:16>(v3635)
  t190 = extract<15:8>(v3635)
  t191 = extract<63:56>(v3648)
  t192 = extract<55:48>(v3648)
  t193 = extract<47:40>(v3648)
  t194 = extract<39:32>(v3648)
  t195 = extract<31:24>(v3648)
  t196 = extract<23:16>(v3648)
  t197 = extract<15:8>(v3648)
  t198 = extract<63:56>(v3661)
  t199 = extract<55:48>(v3661)
  t200 = extract<47:40>(v3661)
  t201 = extract<39:32>(v3661)
  t202 = extract<31:24>(v3661)
  t203 = extract<23:16>(v3661)
  t204 = extract<15:8>(v3661)
  t205 = extract<63:56>(v3674)
  t206 = extract<55:48>(v3674)
  t207 = extract<47:40>(v3674)
  t208 = extract<39:32>(v3674)
  t209 = extract<31:24>(v3674)
  t210 = extract<23:16>(v3674)
  t211 = extract<15:8>(v3674)
  t212 = extract<63:56>(v3864)
  t213 = extract<55:48>(v3864)
  t214 = extract<47:40>(v3864)
  t215 = extract<39:32>(v3864)
  t216 = extract<31:24>(v3864)
  t217 = extract<23:16>(v3864)
  t218 = extract<15:8>(v3864)
  t219 = (v5393 - v5400)
  t220 = extract<63:56>(v6527)
  t221 = extract<55:48>(v6527)
  t222 = extract<47:40>(v6527)
  t223 = extract<39:32>(v6527)
  t224 = extract<31:24>(v6527)
  t225 = extract<23:16>(v6527)
  t226 = extract<15:8>(v6527)
  t227 = extract<63:56>(v6612)
  t228 = extract<55:48>(v6612)
  t229 = extract<47:40>(v6612)
  t230 = extract<39:32>(v6612)
  t231 = extract<31:24>(v6612)
  t232 = extract<23:16>(v6612)
  t233 = extract<15:8>(v6612)
  t234 = extract<63:56>(v6647)
  t235 = extract<55:48>(v6647)
  t236 = extract<47:40>(v6647)
  t237 = extract<39:32>(v6647)
  t238 = extract<31:24>(v6647)
  t239 = extract<23:16>(v6647)
  t240 = extract<15:8>(v6647)
  t241 = (extract<31:0>(v6771) * 0x281c3167)
  t242 = extract<63:56>(v6841)
  t243 = extract<55:48>(v6841)
  t244 = extract<47:40>(v6841)
  t245 = extract<39:32>(v6841)
  t246 = extract<31:24>(v6841)
  t247 = extract<23:16>(v6841)
  t248 = extract<15:8>(v6841)
  t249 = extract<63:56>(v6909)
  t250 = extract<55:48>(v6909)
  t251 = extract<47:40>(v6909)
  t252 = extract<39:32>(v6909)
  t253 = extract<31:24>(v6909)
  t254 = extract<23:16>(v6909)
  t255 = extract<15:8>(v6909)
  t256 = extract<63:56>(v6944)
  t257 = extract<55:48>(v6944)
  t258 = extract<47:40>(v6944)
  t259 = extract<39:32>(v6944)
  t260 = extract<31:24>(v6944)
  t261 = extract<23:16>(v6944)
  t262 = extract<15:8>(v6944)
  t263 = extract<63:56>(v6979)
  t264 = extract<55:48>(v6979)
  t265 = extract<47:40>(v6979)
  t266 = extract<39:32>(v6979)
  t267 = extract<31:24>(v6979)
  t268 = extract<23:16>(v6979)
  t269 = extract<15:8>(v6979)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419160d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141843ced: mov rbp, rsp
    rbp = v2770;

    // 0x141843cf7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141843cff: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141843d21: seta bl
    rbx = t1;

    // 0x141843d4a: mov rdi, rcx
    rdi = v2794;

    // 0x141843d97: mov r14, r9
    r14 = v2943;

    // 0x141843dac: mov rcx, rsi
    rcx = v2792;

    // 0x141843dc0: mov rsi, r11
    rsi = v2960;

    // 0x141843dca: mov rdi, r11
    rdi = v2960;

    // 0x141843dee: sub r10, r8
    r10 = v3058;

    // 0x141843df4: add rdx, r8
    rdx = v3074;

    // 0x141843dfb: add rdx, r10
    rdx = v3082;

    // 0x141843dfe: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141843e0c: mov rcx, rsi
    rcx = v3102;

    // 0x141843e12: mov r13, rsi
    r13 = v3102;

    // 0x141843e2e: mov r15, r12
    r15 = v3153;

    // 0x141843e3c: add r15, r14
    r15 = v3166;

    // 0x141843e46: mov r9, rbx
    r9 = v3178;

    // 0x141843e4d: add r9, r15
    r9 = v3170;

    // 0x141843e5d: add rax, rax
    rax = v3201;

    // 0x141843e6a: add r8, r9
    r8 = v3216;

    // 0x141843e6d: mov r10, r8
    r10 = v3218;

    // 0x141843e70: sub r8, rax
    r8 = v3218;

    // 0x141843e85: add rcx, rax
    rcx = v3236;

    // 0x141843e8f: add rcx, rax
    rcx = v3259;

    // 0x141843e96: add r12, rcx
    r12 = v3263;

    // 0x141843e9d: add rbx, r12
    rbx = v3278;

    // 0x141843ea0: mov rcx, r15
    rcx = v3170;

    // 0x141843ec7: mov r13, rax
    r13 = v3323;

    // 0x141843f1d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2794;

    // 0x141843f3b: mov r10, qword ptr [rbp - 0x20]
    r10 = v2943;

    // 0x141843f43: add rcx, r13
    rcx = v3492;

    // 0x141843f46: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x141843f4d: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x141843f54: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x141843f63: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x141843f6e: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x141843f7c: mov rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x141843f8a: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x141843f95: mov rax, qword ptr [r9 + 0xf8]
    rax = v2053;

    // 0x141843fa3: mov r8, qword ptr [r9 + 0x120]
    r8 = v2057;

    // 0x141843fb1: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x141843fbf: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x14184402f: mov r15, qword ptr [rbp - 0x18]
    r15 = v2981;

    // 0x14184403b: mov rsi, r9
    rsi = v3736;

    // 0x141844053: mov rax, r8
    rax = v3648;

    // 0x141844056: imul rax, r9
    rax = t2;

    // 0x14184405a: add rax, qword ptr [rdx + rsi]
    rax = v3860;

    // 0x141844081: mov rdx, r15
    rdx = v3821;

    // 0x14184410f: mov rdx, r11
    rdx = v4207;

    // 0x14184411c: mov r9, r12
    r9 = v3581;

    // 0x14184411f: mov rdi, r12
    rdi = v3581;

    // 0x141844129: mov rcx, rdi
    rcx = v4230;

    // 0x141844130: mov rsi, rdi
    rsi = v4230;

    // 0x141844147: mov r11, r12
    r11 = v3581;

    // 0x141844151: mov rcx, r11
    rcx = v4277;

    // 0x141844158: mov r12, r11
    r12 = v4277;

    // 0x14184417a: mov rdi, r9
    rdi = v4219;

    // 0x141844184: mov rcx, rdi
    rcx = v4339;

    // 0x14184418b: mov r13, rdi
    r13 = v4339;

    // 0x1418441c3: mov r12, r9
    r12 = v4219;

    // 0x1418441d4: mov rcx, r12
    rcx = v4427;

    // 0x1418441db: mov r13, r12
    r13 = v4427;

    // 0x141844218: mov rdi, r9
    rdi = v4219;

    // 0x141844222: mov rcx, rdi
    rcx = v4525;

    // 0x141844229: mov r13, rdi
    r13 = v4525;

    // 0x14184425b: mov r9, qword ptr [rbp - 0x78]
    r9 = v3102;

    // 0x14184425f: mov rdi, r9
    rdi = v4593;

    // 0x141844262: xor rdi, rax
    rdi = v4591;

    // 0x141844269: mov rcx, rdi
    rcx = v4604;

    // 0x141844270: mov rsi, rdi
    rsi = v4604;

    // 0x141844292: mov r11, r9
    r11 = v4593;

    // 0x141844295: xor r11, rdi
    r11 = v4655;

    // 0x14184429c: mov rcx, r11
    rcx = v4666;

    // 0x1418442a3: mov rax, r11
    rax = v4666;

    // 0x1418442c1: mov r11, r9
    r11 = v4593;

    // 0x1418442c4: xor r11, rdi
    r11 = v4713;

    // 0x1418442cb: mov rcx, r11
    rcx = v4724;

    // 0x1418442d2: mov r12, r11
    r12 = v4724;

    // 0x141844300: mov r12, rbx
    r12 = v3501;

    // 0x14184431a: sub r11, r8
    r11 = v4811;

    // 0x14184431d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3555;

    // 0x141844321: lea r10, [r8 + rdi]
    r10 = v4821;

    // 0x141844333: imul r11, r12
    r11 = v4813;

    // 0x141844347: mov r12, r9
    r12 = v4593;

    // 0x14184434a: xor r12, rdi
    r12 = v4868;

    // 0x141844351: mov rcx, r12
    rcx = v4879;

    // 0x141844358: mov r13, r12
    r13 = v4879;

    // 0x141844388: mov r12, rcx
    r12 = v4949;

    // 0x14184439c: mov rdi, r9
    rdi = v4593;

    // 0x14184439f: xor rdi, rax
    rdi = v4969;

    // 0x1418443a6: mov rcx, rdi
    rcx = v4980;

    // 0x1418443ad: mov rdx, rdi
    rdx = v4980;

    // 0x1418443c5: mov rsi, r8
    rsi = v4836;

    // 0x1418443e3: add rcx, rax
    rcx = v5048;

    // 0x1418443ea: sub rsi, rax
    rsi = v5040;

    // 0x1418443f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v3622;

    // 0x1418443fb: mov r11, r8
    r11 = v5101;

    // 0x1418443fe: xor r11, rax
    r11 = t3;

    // 0x141844401: imul r11, rax
    r11 = t4;

    // 0x141844405: mov rcx, r11
    rcx = v5112;

    // 0x141844408: shr rcx, 0x3c
    rcx = t5;

    // 0x14184440c: mov r9, r11
    r9 = v5112;

    // 0x14184440f: shr r9, 0x20
    r9 = t6;

    // 0x141844413: shr r9, cl
    r9 = t7;

    // 0x141844420: mov r12, r8
    r12 = v5101;

    // 0x141844423: xor r12, rdi
    r12 = t8;

    // 0x141844426: imul r12, rdi
    r12 = t9;

    // 0x14184442a: mov rcx, r12
    rcx = v5152;

    // 0x14184442d: shr rcx, 0x3c
    rcx = t10;

    // 0x141844431: mov r13, r12
    r13 = v5152;

    // 0x141844434: shr r13, 0x20
    r13 = t11;

    // 0x141844438: shr r13, cl
    r13 = t12;

    // 0x14184443b: xor r9, r11
    r9 = t13;

    // 0x14184443e: imul r9, rax
    r9 = t14;

    // 0x141844442: xor r13, r12
    r13 = t15;

    // 0x141844445: imul r13, rdi
    r13 = t16;

    // 0x141844449: xor r13, r9
    r13 = t17;

    // 0x141844456: xor rax, r13
    rax = t18;

    // 0x141844463: mov r11, r8
    r11 = v5101;

    // 0x141844466: xor r11, rdi
    r11 = t19;

    // 0x141844469: imul r11, rdi
    r11 = t20;

    // 0x14184446d: mov rcx, r11
    rcx = v5230;

    // 0x141844470: shr rcx, 0x3c
    rcx = t21;

    // 0x141844474: mov r12, r11
    r12 = v5230;

    // 0x141844477: shr r12, 0x20
    r12 = t22;

    // 0x14184447b: shr r12, cl
    r12 = t23;

    // 0x14184447e: xor r12, r11
    r12 = t24;

    // 0x141844481: imul r12, rdi
    r12 = t25;

    // 0x141844485: xor r12, r9
    r12 = t26;

    // 0x141844492: xor rcx, r12
    rcx = t27;

    // 0x141844495: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x1418444ba: or rcx, rax
    rcx = t28;

    // 0x1418444bd: sete r12b
    r12 = t29;

    // 0x1418444cb: mov rdi, r8
    rdi = v5101;

    // 0x1418444ce: xor rdi, rax
    rdi = t30;

    // 0x1418444d1: imul rdi, rax
    rdi = t31;

    // 0x1418444d5: mov rcx, rdi
    rcx = v5346;

    // 0x1418444d8: shr rcx, 0x3c
    rcx = t32;

    // 0x1418444dc: mov r13, rdi
    r13 = v5346;

    // 0x1418444df: shr r13, 0x20
    r13 = t33;

    // 0x1418444e3: shr r13, cl
    r13 = t34;

    // 0x1418444e6: xor r13, rdi
    r13 = t35;

    // 0x1418444e9: imul r13, rax
    r13 = t36;

    // 0x1418444ed: and r12b, dl
    r12 = t37;

    // 0x1418444f0: xor r13, r9
    r13 = t38;

    // 0x141844509: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3906;

    // 0x141844515: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3973;

    // 0x141844521: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4038;

    // 0x141844540: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4483;

    // 0x141844548: sete dl
    rdx = t39;

    // 0x14184454b: mov rdi, rdx
    rdi = v5494;

    // 0x141844558: mov rdx, r8
    rdx = v5101;

    // 0x14184455b: xor rdx, rax
    rdx = t40;

    // 0x14184455e: imul rdx, rax
    rdx = t41;

    // 0x141844562: mov rcx, rdx
    rcx = v5509;

    // 0x141844565: shr rcx, 0x3c
    rcx = t42;

    // 0x141844569: mov r15, rdx
    r15 = v5509;

    // 0x14184456c: shr r15, 0x20
    r15 = t43;

    // 0x141844570: shr r15, cl
    r15 = t44;

    // 0x14184457d: xor r15, rdx
    r15 = t45;

    // 0x141844580: imul r15, rax
    r15 = t46;

    // 0x141844584: xor r15, r9
    r15 = t47;

    // 0x141844587: mov r10, rsi
    r10 = v5091;

    // 0x14184458a: sub r10, r11
    r10 = v5576;

    // 0x141844597: add rbx, r15
    rbx = t48;

    // 0x14184459a: add rbx, r10
    rbx = t49;

    // 0x1418445a1: add r11, rbx
    r11 = v5604;

    // 0x1418445a4: mov r8, qword ptr [rbp - 8]
    r8 = v5072;

    // 0x1418445a8: add r8, r11
    r8 = v5616;

    // 0x1418445ab: sub rsi, r11
    rsi = v5091;

    // 0x1418445c5: mov rax, r14
    rax = v5492;

    // 0x1418445c8: xor rax, rsi
    rax = v5644;

    // 0x1418445cf: mov rcx, rax
    rcx = v5655;

    // 0x1418445d6: mov rdx, rax
    rdx = v5655;

    // 0x1418445ed: mov r9, r14
    r9 = v5492;

    // 0x1418445f0: xor r9, rdi
    r9 = v5691;

    // 0x1418445f7: mov rcx, r9
    rcx = v5702;

    // 0x1418445fe: mov rax, r9
    rax = v5702;

    // 0x141844620: mov rdi, r14
    rdi = v5492;

    // 0x141844623: xor rdi, rsi
    rdi = v5753;

    // 0x14184462a: mov rcx, rdi
    rcx = v5764;

    // 0x141844631: mov r9, rdi
    r9 = v5764;

    // 0x14184465f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2943;

    // 0x141844665: mov r11, qword ptr [rbp - 0x10]
    r11 = v2794;

    // 0x141844678: add r8, r13
    r8 = v5618;

    // 0x141844692: mov rdi, r14
    rdi = v5492;

    // 0x141844695: xor rdi, rsi
    rdi = v5894;

    // 0x14184469c: mov rcx, rdi
    rcx = v5905;

    // 0x1418446a3: mov r9, rdi
    r9 = v5905;

    // 0x1418446aa: shr r9, cl
    r9 = v5920;

    // 0x1418446d4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4836;

    // 0x1418446f3: mov rdx, r11
    rdx = v5833;

    // 0x141844700: add rcx, r14
    rcx = v5977;

    // 0x141844707: mov rsi, r14
    rsi = v5492;

    // 0x141844714: xor rsi, rdi
    rsi = v6046;

    // 0x14184471b: mov rcx, rsi
    rcx = v6055;

    // 0x141844722: mov r14, rsi
    r14 = v6055;

    // 0x141844739: sub r10, rbx
    r10 = v6102;

    // 0x14184473c: sub r10, r13
    r10 = v6110;

    // 0x141844757: add rax, qword ptr [rbp - 8]
    rax = v5859;

    // 0x14184477e: or rcx, rax
    rcx = v6196;

    // 0x14184478b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3568;

    // 0x141844792: mov rax, r10
    rax = v6207;

    // 0x141844795: imul rax, r13
    rax = t50;

    // 0x141844799: add rcx, rax
    rcx = t51;

    // 0x14184479c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3380;

    // 0x1418447a4: add rdi, rcx
    rdi = v6215;

    // 0x1418447a7: mov rax, qword ptr [rbp - 0x90]
    rax = v3609;

    // 0x1418447bf: add rax, r15
    rax = t52;

    // 0x1418447c2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5309;

    // 0x1418447ce: sub rax, rsi
    rax = v6260;

    // 0x1418447db: add rsi, rax
    rsi = t53;

    // 0x1418447de: mov rax, qword ptr [rbp - 0x30]
    rax = v5540;

    // 0x1418447ea: or rax, rcx
    rax = v6268;

    // 0x1418447ed: mov r8, rax
    r8 = v6320;

    // 0x1418447fe: mov rax, r11
    rax = v5833;

    // 0x14184480c: or rsi, qword ptr [rbp - 0x120]
    rsi = v2872;

    // 0x141844813: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4793;

    // 0x14184481a: imul rdi, rdx
    rdi = v6232;

    // 0x141844828: imul r15, rdx
    r15 = v6375;

    // 0x14184483c: imul rax, rdx
    rax = v6383;

    // 0x141844844: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4949;

    // 0x14184484b: or rdx, rcx
    rdx = v6369;

    // 0x14184484e: or rsi, rcx
    rsi = v6406;

    // 0x141844866: or rcx, r8
    rcx = v6327;

    // 0x14184486c: imul r13, r10
    r13 = t54;

    // 0x141844870: sub r13, rdi
    r13 = t55;

    // 0x141844881: imul rcx, r10
    rcx = t56;

    // 0x14184488f: imul rax, r10
    rax = t57;

    // 0x141844893: add rcx, rdi
    rcx = t58;

    // 0x141844896: sub rax, rdi
    rax = t59;

    // 0x141844899: add rcx, r13
    rcx = v6482;

    // 0x14184489c: sub rax, r13
    rax = v6490;

    // 0x14184489f: mov r8, qword ptr [rbp - 0x28]
    r8 = v5842;

    // 0x1418448a3: or r8, r12
    r8 = v5968;

    // 0x1418448aa: add rax, rcx
    rax = v6498;

    // 0x1418448ad: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1418448b4: mov rcx, qword ptr [rbp - 8]
    rcx = v6151;

    // 0x1418448c1: mov rax, qword ptr [rbp - 0xc8]
    rax = v4219;

    // 0x1418448c8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5451;

    // 0x1418448d6: add rcx, rax
    rcx = v6561;

    // 0x1418448de: mov rax, qword ptr [rbp - 0xe8]
    rax = v3583;

    // 0x1418448e5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5477;

    // 0x1418448e9: sub rcx, rax
    rcx = t60;

    // 0x1418448f0: add rcx, rax
    rcx = v6596;

    // 0x1418448f8: mov rax, qword ptr [rbp - 0xf0]
    rax = v3596;

    // 0x1418448ff: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5436;

    // 0x141844903: sub rcx, rax
    rcx = t61;

    // 0x14184490a: add rcx, rax
    rcx = v6631;

    // 0x141844923: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x14184492e: mov r10, qword ptr [rbp - 0x38]
    r10 = v6320;

    // 0x141844932: or rdx, r10
    rdx = v6408;

    // 0x141844935: mov r13, rdx
    r13 = v6678;

    // 0x141844938: imul r13, rdi
    r13 = v6670;

    // 0x141844970: add r13, rax
    r13 = v6697;

    // 0x14184497b: or rsi, r10
    rsi = v6676;

    // 0x14184497e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3102;

    // 0x141844982: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3492;

    // 0x141844990: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3648;

    // 0x141844997: imul eax, esi, 0x281c3167
    rax = t62;

    // 0x14184499d: sub rax, rcx
    rax = t63;

    // 0x1418449a0: add rcx, rdi
    rcx = v6757;

    // 0x1418449a3: sub rax, rdi
    rax = v6778;

    // 0x1418449aa: add rax, rcx
    rax = v6786;

    // 0x1418449b5: mov rax, qword ptr [rbp - 0x108]
    rax = v3635;

    // 0x1418449bc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5464;

    // 0x1418449c0: sub rcx, rax
    rcx = t64;

    // 0x1418449c7: add rcx, rax
    rcx = v6825;

    // 0x1418449e0: imul rcx, rsi
    rcx = t65;

    // 0x1418449e4: imul rdx, rsi
    rdx = v6771;

    // 0x1418449f5: imul rsi, rdx
    rsi = t66;

    // 0x1418449f9: add rsi, rcx
    rsi = t67;

    // 0x1418449fc: imul rdx, rax
    rdx = t68;

    // 0x141844a00: add rdx, qword ptr [rbp - 0xe0]
    rdx = t69;

    // 0x141844a0b: add rdx, rsi
    rdx = v6885;

    // 0x141844a16: mov rax, qword ptr [rbp - 0x110]
    rax = v3661;

    // 0x141844a1d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3843;

    // 0x141844a24: sub rcx, rax
    rcx = t70;

    // 0x141844a2b: add rcx, rax
    rcx = v6928;

    // 0x141844a36: mov rax, qword ptr [rbp - 0x118]
    rax = v3674;

    // 0x141844a3d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5421;

    // 0x141844a41: sub rcx, rax
    rcx = t71;

    // 0x141844a48: add rcx, rax
    rcx = v6963;

    // 0x141844a53: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6006;

    // 0x141844a57: sub rcx, r9
    rcx = v6998;

    // 0x141844a6b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6025;

    // 0x141844a6f: sub rcx, r9
    rcx = v7022;

    // 0x141844a72: sub rcx, rax
    rcx = v7024;

    // 0x141844a75: mov rdx, rcx
    rdx = v7032;

    // 0x141844a85: add r9, qword ptr [rbp - 0xc0]
    r9 = v4823;

    // 0x141844a8c: add r9, rax
    r9 = v7052;

    // 0x141844aa0: add rax, rcx
    rax = v7070;

    // 0x141844aab: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3555;

    // 0x141844aaf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5020;

    // 0x141844ab6: add rcx, qword ptr [rbp - 0x68]
    rcx = v7105;

    // 0x141844abd: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6305;

    // 0x141844ac1: sub rbx, rsi
    rbx = v7121;

    // 0x141844ad1: add rcx, rsi
    rcx = v7113;

    // 0x141844ad4: mov rsi, rcx
    rsi = v7149;

    // 0x141844ae8: add rcx, rax
    rcx = v7161;

    // 0x141844b08: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3609;

    // 0x141844b1f: add rdx, rax
    rdx = v7218;

    // 0x141844b2a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6391;

    // 0x141844b2e: sub rdx, r11
    rdx = v7245;

    // 0x141844b42: sub rdx, rax
    rdx = v7247;

    // 0x141844b45: mov rdi, rdx
    rdi = v7269;

    // 0x141844b5c: add r15, r11
    r15 = v7293;

    // 0x141844b5f: add r15, rax
    r15 = v7301;

    // 0x141844b62: add r15, rdx
    r15 = v7309;

    // 0x141844b7a: pop rbp
    rbp = v2057;

    // 0x1403b2c99: mov rsp, r12
    rsp = v6535;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6527;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6577;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6612;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6647;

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
    rax = v6806;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6841;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6909;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6944;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6979;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b2ca9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t72;
    *(uint8_t*)0x7fff001fee4e = t73;
    *(uint8_t*)0x7fff001fee4d = t74;
    *(uint8_t*)0x7fff001fee4c = t75;
    *(uint8_t*)0x7fff001fee4b = t76;
    *(uint8_t*)0x7fff001fee4a = t77;
    *(uint8_t*)0x7fff001fee49 = t78;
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
    *(uint8_t*)0x7fff001fee77 = t79;
    *(uint8_t*)0x7fff001fee76 = t80;
    *(uint8_t*)0x7fff001fee75 = t81;
    *(uint8_t*)0x7fff001fee74 = t82;
    *(uint8_t*)0x7fff001fee73 = t83;
    *(uint8_t*)0x7fff001fee72 = t84;
    *(uint8_t*)0x7fff001fee71 = t85;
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
    *(uint8_t*)0x7fff001fee97 = t86;
    *(uint8_t*)0x7fff001fee96 = t87;
    *(uint8_t*)0x7fff001fee95 = t88;
    *(uint8_t*)0x7fff001fee94 = t89;
    *(uint8_t*)0x7fff001fee93 = t90;
    *(uint8_t*)0x7fff001fee92 = t91;
    *(uint8_t*)0x7fff001fee91 = t92;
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
    *(uint8_t*)0x7fff001feecf = t93;
    *(uint8_t*)0x7fff001feece = t94;
    *(uint8_t*)0x7fff001feecd = t95;
    *(uint8_t*)0x7fff001feecc = t96;
    *(uint8_t*)0x7fff001feecb = t97;
    *(uint8_t*)0x7fff001feeca = t98;
    *(uint8_t*)0x7fff001feec9 = t99;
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
    *(uint8_t*)0x7fff001fee27 = t100;
    *(uint8_t*)0x7fff001fee26 = t101;
    *(uint8_t*)0x7fff001fee25 = t102;
    *(uint8_t*)0x7fff001fee24 = t103;
    *(uint8_t*)0x7fff001fee23 = t104;
    *(uint8_t*)0x7fff001fee22 = t105;
    *(uint8_t*)0x7fff001fee21 = t106;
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
    *(uint8_t*)0x7fff001fef2f = t107;
    *(uint8_t*)0x7fff001fef2e = t108;
    *(uint8_t*)0x7fff001fef2d = t109;
    *(uint8_t*)0x7fff001fef2c = t110;
    *(uint8_t*)0x7fff001fef2b = t111;
    *(uint8_t*)0x7fff001fef2a = t112;
    *(uint8_t*)0x7fff001fef29 = t113;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t114;
    *(uint8_t*)0x7fff001fef3e = t115;
    *(uint8_t*)0x7fff001fef3d = t116;
    *(uint8_t*)0x7fff001fef3c = t117;
    *(uint8_t*)0x7fff001fef3b = t118;
    *(uint8_t*)0x7fff001fef3a = t119;
    *(uint8_t*)0x7fff001fef39 = t120;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t121;
    *(uint8_t*)0x7fff001fef46 = t122;
    *(uint8_t*)0x7fff001fef45 = t123;
    *(uint8_t*)0x7fff001fef44 = t124;
    *(uint8_t*)0x7fff001fef43 = t125;
    *(uint8_t*)0x7fff001fef42 = t126;
    *(uint8_t*)0x7fff001fef41 = t127;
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
    *(uint8_t*)0x7fff001fef67 = t128;
    *(uint8_t*)0x7fff001fef66 = t129;
    *(uint8_t*)0x7fff001fef65 = t130;
    *(uint8_t*)0x7fff001fef64 = t131;
    *(uint8_t*)0x7fff001fef63 = t132;
    *(uint8_t*)0x7fff001fef62 = t133;
    *(uint8_t*)0x7fff001fef61 = t134;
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
    *(uint8_t*)0x7fff001fef97 = t135;
    *(uint8_t*)0x7fff001fef96 = t136;
    *(uint8_t*)0x7fff001fef95 = t137;
    *(uint8_t*)0x7fff001fef94 = t138;
    *(uint8_t*)0x7fff001fef93 = t139;
    *(uint8_t*)0x7fff001fef92 = t140;
    *(uint8_t*)0x7fff001fef91 = t141;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t142;
    *(uint8_t*)0x7fff001fef9e = t143;
    *(uint8_t*)0x7fff001fef9d = t144;
    *(uint8_t*)0x7fff001fef9c = t145;
    *(uint8_t*)0x7fff001fef9b = t146;
    *(uint8_t*)0x7fff001fef9a = t147;
    *(uint8_t*)0x7fff001fef99 = t148;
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
    *(uint8_t*)0x7fff001fefb7 = t149;
    *(uint8_t*)0x7fff001fefb6 = t150;
    *(uint8_t*)0x7fff001fefb5 = t151;
    *(uint8_t*)0x7fff001fefb4 = t152;
    *(uint8_t*)0x7fff001fefb3 = t153;
    *(uint8_t*)0x7fff001fefb2 = t154;
    *(uint8_t*)0x7fff001fefb1 = t155;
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

    // 0x140494b10: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419160e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419160f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141843cec: push rbp
    *(uint8_t*)0x7fff001fee37 = t128;
    *(uint8_t*)0x7fff001fee36 = t129;
    *(uint8_t*)0x7fff001fee35 = t130;
    *(uint8_t*)0x7fff001fee34 = t131;
    *(uint8_t*)0x7fff001fee33 = t132;
    *(uint8_t*)0x7fff001fee32 = t133;
    *(uint8_t*)0x7fff001fee31 = t134;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141843d1e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd892dfa1ef0b9872;

    // 0x141843d33: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x26b539f73d8d26d8;

    // 0x141843d3a: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x141843d47: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x26b539f73d8d26d7;

    // 0x141843d4d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141843d59: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2872;

    // 0x141843d90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc4901ebbe2fb628c;

    // 0x141843d9a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x141843daf: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141843dc6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2981;

    // 0x141843dd8: cmp r10, 0x40
    *(bytes<0>*)<sym> = 0xa976ecd000;

    // 0x141843e15: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3102;

    // 0x141843e20: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141843eb0: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3191;

    // 0x141843ed0: cmp r14, rcx
    *(bytes<0>*)<sym> = v3166;

    // 0x141843ed7: cmp rax, rcx
    *(bytes<0>*)<sym> = v3323;

    // 0x141843edd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3380;

    // 0x141843ef6: cmp r10, r9
    *(bytes<0>*)<sym> = v3339;

    // 0x141843eff: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141843f27: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x80;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x9b;
    *(uint8_t*)0x7fff001fed33 = 0x3e;
    *(uint8_t*)0x7fff001fed32 = 0xaf;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v3492;

    // 0x141843f50: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xc9;
    *(uint8_t*)0x7fff001fedc6 = 0x72;
    *(uint8_t*)0x7fff001fedc5 = 0x14;
    *(uint8_t*)0x7fff001fedc4 = 0x7;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0x38;
    *(uint8_t*)0x7fff001fedc1 = 0xac;
    *(uint64_t*)0x7fff001fedc0 = v3555;

    // 0x141843f58: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t156;
    *(uint8_t*)0x7fff001fed66 = t157;
    *(uint8_t*)0x7fff001fed65 = t158;
    *(uint8_t*)0x7fff001fed64 = t159;
    *(uint8_t*)0x7fff001fed63 = t160;
    *(uint8_t*)0x7fff001fed62 = t161;
    *(uint8_t*)0x7fff001fed61 = t162;
    *(uint64_t*)0x7fff001fed60 = v3568;

    // 0x141843f67: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t163;
    *(uint8_t*)0x7fff001fed4e = t164;
    *(uint8_t*)0x7fff001fed4d = t165;
    *(uint8_t*)0x7fff001fed4c = t166;
    *(uint8_t*)0x7fff001fed4b = t167;
    *(uint8_t*)0x7fff001fed4a = t168;
    *(uint8_t*)0x7fff001fed49 = t169;
    *(uint64_t*)0x7fff001fed48 = v3583;

    // 0x141843f75: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t170;
    *(uint8_t*)0x7fff001fed46 = t171;
    *(uint8_t*)0x7fff001fed45 = t172;
    *(uint8_t*)0x7fff001fed44 = t173;
    *(uint8_t*)0x7fff001fed43 = t174;
    *(uint8_t*)0x7fff001fed42 = t175;
    *(uint8_t*)0x7fff001fed41 = t176;
    *(uint64_t*)0x7fff001fed40 = v3596;

    // 0x141843f83: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3609;

    // 0x141843f91: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t177;
    *(uint8_t*)0x7fff001fee06 = t178;
    *(uint8_t*)0x7fff001fee05 = t179;
    *(uint8_t*)0x7fff001fee04 = t180;
    *(uint8_t*)0x7fff001fee03 = t181;
    *(uint8_t*)0x7fff001fee02 = t182;
    *(uint8_t*)0x7fff001fee01 = t183;
    *(uint64_t*)0x7fff001fee00 = v3622;

    // 0x141843f9c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t184;
    *(uint8_t*)0x7fff001fed2e = t185;
    *(uint8_t*)0x7fff001fed2d = t186;
    *(uint8_t*)0x7fff001fed2c = t187;
    *(uint8_t*)0x7fff001fed2b = t188;
    *(uint8_t*)0x7fff001fed2a = t189;
    *(uint8_t*)0x7fff001fed29 = t190;
    *(uint64_t*)0x7fff001fed28 = v3635;

    // 0x141843faa: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t191;
    *(uint8_t*)0x7fff001fed5e = t192;
    *(uint8_t*)0x7fff001fed5d = t193;
    *(uint8_t*)0x7fff001fed5c = t194;
    *(uint8_t*)0x7fff001fed5b = t195;
    *(uint8_t*)0x7fff001fed5a = t196;
    *(uint8_t*)0x7fff001fed59 = t197;
    *(uint64_t*)0x7fff001fed58 = v3648;

    // 0x141843fb8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t198;
    *(uint8_t*)0x7fff001fed26 = t199;
    *(uint8_t*)0x7fff001fed25 = t200;
    *(uint8_t*)0x7fff001fed24 = t201;
    *(uint8_t*)0x7fff001fed23 = t202;
    *(uint8_t*)0x7fff001fed22 = t203;
    *(uint8_t*)0x7fff001fed21 = t204;
    *(uint64_t*)0x7fff001fed20 = v3661;

    // 0x141843fc6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t205;
    *(uint8_t*)0x7fff001fed1e = t206;
    *(uint8_t*)0x7fff001fed1d = t207;
    *(uint8_t*)0x7fff001fed1c = t208;
    *(uint8_t*)0x7fff001fed1b = t209;
    *(uint8_t*)0x7fff001fed1a = t210;
    *(uint8_t*)0x7fff001fed19 = t211;
    *(uint64_t*)0x7fff001fed18 = v3674;

    // 0x141843fd7: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v3545;

    // 0x141843fec: cmp rax, 0x48
    *(bytes<0>*)<sym> = 0xa976ecd000;

    // 0x141844011: cmp rdx, 0x50
    *(bytes<0>*)<sym> = 0xa976ecd000;

    // 0x141844033: cmp r14, r15
    *(bytes<0>*)<sym> = 0x58;

    // 0x141844042: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3843;

    // 0x14184405e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t212;
    *(uint8_t*)0x7fff001fed56 = t213;
    *(uint8_t*)0x7fff001fed55 = t214;
    *(uint8_t*)0x7fff001fed54 = t215;
    *(uint8_t*)0x7fff001fed53 = t216;
    *(uint8_t*)0x7fff001fed52 = t217;
    *(uint8_t*)0x7fff001fed51 = t218;
    *(uint64_t*)0x7fff001fed50 = v3864;

    // 0x141844073: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3906;

    // 0x14184407e: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x60;

    // 0x141844097: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3973;

    // 0x1418440a2: cmp rcx, 0x68
    *(bytes<0>*)<sym> = 0xa976ecd000;

    // 0x1418440b9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4038;

    // 0x1418440c4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x70;

    // 0x1418440e1: cmp r14, 0x78
    *(bytes<0>*)<sym> = 0xa976ecd000;

    // 0x1418440ff: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x80;

    // 0x1418441c6: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v4219;

    // 0x141844200: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4483;

    // 0x14184424a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe3a59aa19b4b1745;

    // 0x141844309: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4793;

    // 0x141844325: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xc9;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x14;
    *(uint8_t*)0x7fff001fed74 = 0x7;
    *(uint8_t*)0x7fff001fed73 = 0x89;
    *(uint8_t*)0x7fff001fed72 = 0x38;
    *(uint8_t*)0x7fff001fed71 = 0xac;
    *(uint64_t*)0x7fff001fed70 = v4823;

    // 0x14184432f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4836;

    // 0x141844378: cmp r13, rax
    *(bytes<0>*)<sym> = 0x757f0cb0877228d0;

    // 0x14184438b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4949;

    // 0x1418443c1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xf9;
    *(uint8_t*)0x7fff001fedb6 = 0x63;
    *(uint8_t*)0x7fff001fedb5 = 0x3f;
    *(uint8_t*)0x7fff001fedb4 = 0x29;
    *(uint8_t*)0x7fff001fedb3 = 0xcd;
    *(uint8_t*)0x7fff001fedb2 = 0x5d;
    *(uint8_t*)0x7fff001fedb1 = 0xb3;
    *(uint64_t*)0x7fff001fedb0 = v5020;

    // 0x1418443e6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5072;

    // 0x1418444b2: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5309;

    // 0x1418444ff: cmp r13, rax
    *(bytes<0>*)<sym> = t219;

    // 0x141844511: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5421;

    // 0x14184451d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5436;

    // 0x141844529: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5451;

    // 0x141844534: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5464;

    // 0x14184453c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5477;

    // 0x141844579: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5540;

    // 0x141844670: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5842;

    // 0x14184467b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5859;

    // 0x1418446c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb4fbfd9cf5604197;

    // 0x1418446fc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x90;
    *(uint8_t*)0x7fff001fee16 = 0x70;
    *(uint8_t*)0x7fff001fee15 = 0x5a;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xf9;
    *(uint8_t*)0x7fff001fee12 = 0xa1;
    *(uint8_t*)0x7fff001fee11 = 0xd;
    *(uint64_t*)0x7fff001fee10 = v6006;

    // 0x141844703: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x36;
    *(uint8_t*)0x7fff001fee1e = 0x8d;
    *(uint8_t*)0x7fff001fee1d = 0xeb;
    *(uint8_t*)0x7fff001fee1c = 0xf8;
    *(uint8_t*)0x7fff001fee1b = 0x76;
    *(uint8_t*)0x7fff001fee1a = 0xc7;
    *(uint8_t*)0x7fff001fee19 = 0x53;
    *(uint64_t*)0x7fff001fee18 = v6025;

    // 0x141844750: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5968;

    // 0x14184475b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x8d;
    *(uint8_t*)0x7fff001fee2e = 0x32;
    *(uint8_t*)0x7fff001fee2d = 0xab;
    *(uint8_t*)0x7fff001fee2c = 0x55;
    *(uint8_t*)0x7fff001fee2b = 0xd3;
    *(uint8_t*)0x7fff001fee2a = 0x3b;
    *(uint8_t*)0x7fff001fee29 = 0x85;
    *(uint64_t*)0x7fff001fee28 = v6151;

    // 0x1418447ca: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6270;

    // 0x1418447e6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6305;

    // 0x1418447f0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6320;

    // 0x141844840: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xc3;
    *(uint8_t*)0x7fff001fee26 = 0xc0;
    *(uint8_t*)0x7fff001fee25 = 0x97;
    *(uint8_t*)0x7fff001fee24 = 0x4e;
    *(uint8_t*)0x7fff001fee23 = 0x4a;
    *(uint8_t*)0x7fff001fee22 = 0x9;
    *(uint8_t*)0x7fff001fee21 = 0x82;
    *(uint64_t*)0x7fff001fee20 = v6391;

    // 0x1418448b8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x8d;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x55;
    *(uint8_t*)0x7fff001fee43 = 0xd3;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0x85;
    *(uint64_t*)0x7fff001fee40 = v6537;

    // 0x1418448bc: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
    *(uint64_t*)0x7fff001fee48 = v6527;

    // 0x1418448d9: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6577;

    // 0x1418448f3: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
    *(uint64_t*)0x7fff001fee90 = v6612;

    // 0x14184490d: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
    *(uint64_t*)0x7fff001feec8 = v6647;

    // 0x141844973: mov qword ptr [r12 + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6729;

    // 0x141844997: imul eax, esi, 0x281c3167
    *(bytes<0>*)<sym> = t241;

    // 0x1418449ad: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xaf;
    *(uint8_t*)0x7fff001fef36 = 0x80;
    *(uint8_t*)0x7fff001fef35 = 0x68;
    *(uint8_t*)0x7fff001fef34 = 0x9b;
    *(uint8_t*)0x7fff001fef33 = 0x3e;
    *(uint8_t*)0x7fff001fef32 = 0xaf;
    *(uint8_t*)0x7fff001fef31 = 0xcd;
    *(uint64_t*)0x7fff001fef30 = v6806;

    // 0x1418449ca: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v6841;

    // 0x141844a0e: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
    *(uint64_t*)0x7fff001fef60 = v6909;

    // 0x141844a2e: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v6944;

    // 0x141844a4b: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
    *(uint64_t*)0x7fff001fef98 = v6979;

    // 0x141844aa3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xda;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0x77;
    *(uint8_t*)0x7fff001fefdb = 0x68;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0xc1;
    *(uint64_t*)0x7fff001fefd8 = v7082;

    // 0x141844aeb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x82;
    *(uint8_t*)0x7fff001fefe6 = 0x41;
    *(uint8_t*)0x7fff001fefe5 = 0x15;
    *(uint8_t*)0x7fff001fefe4 = 0xbe;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0xb1;
    *(uint8_t*)0x7fff001fefe1 = 0xd;
    *(uint64_t*)0x7fff001fefe0 = v7173;

    // 0x141844b22: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xdf;
    *(uint64_t*)0x7fff001fefe8 = v7226;

    // 0x1403b2c9c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1403b2ca1;

    // 0x1403b2ca9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1403b2cad;

    // 0xaf80689b3eafe4d7: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = 0x26;
```
