# Devirtualized pseudocode — chain adll_18221e5de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e5de` |
| seed | `0x24418d812d9885fd` |
| insns_emulated | `1018` |
| expected_insns | `927` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 917 |
| raw mem_writes | 1077 |
| stmts after lifting | 1994 |
| constant-only writes before fold | 1223 |
| constant-only writes after fold  | 1223 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x6da05e4e1d9673f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2870 - v2885)
    t2 = (v3378 - v2885)
    t3 = (v3971 - v2885)
    t4 = (v3983 + v3973)
    t5 = (v3998 + v3990)
    t6 = (v4016 + v3973)
    t7 = (v2885 + v4044)
    t8 = (v4023 - v4044)
    t9 = (v4115 + v4067)
   t10 = (v5376 ^ v5372)
   t11 = (v5378 * v5372)
   t12 = (v5389 >> 0x3c)
   t13 = (v5398 >> 0x20)
   t14 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
   t15 = (v5407 ^ v5385)
   t16 = (v5424 * v5372)
   t17 = (v5437 ^ v5435)
   t18 = (v5439 * v5435)
   t19 = (v5450 >> 0x3c)
   t20 = (v5459 >> 0x20)
   t21 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
   t22 = (v5468 ^ v5446)
   t23 = (v5475 * v5435)
   t24 = (v5482 ^ v5431)
   t25 = (v5493 ^ v5486)
   t26 = (v5504 ^ v5502)
   t27 = (v5508 * v5502)
   t28 = (v5519 >> 0x3c)
   t29 = (v5528 >> 0x20)
   t30 = (v5530 >> (zext<64>(extract<7:0>(v5521)) & 0x3f))
   t31 = (v5537 ^ v5515)
   t32 = (v5544 * v5502)
   t33 = (v5551 ^ v5431)
   t34 = (v5562 ^ v5555)
   t35 = (v5564 | v5495)
   t36 = concat(extract<63:8>(v5495), ((v5628 == 1) ? 0x1 : 0x0))
   t37 = (v5634 ^ v5632)
   t38 = (v5636 * v5632)
   t39 = (v5647 >> 0x3c)
   t40 = (v5656 >> 0x20)
   t41 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
   t42 = concat(extract<63:8>(v5495), 0x0)
   t43 = (v5665 ^ v5643)
   t44 = (v5679 * v5632)
   t45 = (v5686 ^ v5431)
   t46 = concat(0x0, ((v5712 == 1) ? 0x1 : 0x0))
   t47 = (v5746 ^ v5744)
   t48 = (v5748 * v5744)
   t49 = (v5759 >> 0x3c)
   t50 = (v5768 >> 0x20)
   t51 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
   t52 = (v5777 ^ v5755)
   t53 = (v5784 * v5744)
   t54 = (v5791 ^ v5431)
   t55 = (v5795 - v4924)
   t56 = (v5802 - v5153)
   t57 = (v5834 + v5826)
   t58 = (v5919 - v5917)
   t59 = (v5921 - v5910)
   t60 = (v5937 + v5929)
   t61 = (v6094 + v6017)
   t62 = (v6119 - v6117)
   t63 = (v6137 - v6117)
   t64 = (v6117 + v6161)
   t65 = (v6121 - v6161)
   t66 = -(v6199)
   t67 = (v6191 + v6225)
   t68 = (v6207 - v6225)
   t69 = (v6215 - v6225)
   t70 = (v6332 - v5917)
   t71 = (v6334 - v6342)
   t72 = (v6354 + v6352)
   t73 = (v6364 + v6378)
   t74 = (v6405 - v6407)
   t75 = (v6378 - v6407)
   t76 = (v6409 - v6453)
   t77 = -(v6431)
   t78 = (v6431 + v6449)
   t79 = (v6471 - v6449)
   t80 = (v6497 + v6525)
   t81 = (v6513 - v6525)
   t82 = (v6505 - v6525)
   t83 = (v6632 - v6668)
   t84 = (v6676 - v6748)
   t85 = (v6893 - v6891)
   t86 = (v6915 - v6907)
   t87 = (v6895 - v6931)
   t88 = (v6927 + v6907)
   t89 = (v6961 - v6947)
   t90 = (v6979 - v6999)
   t91 = (v6971 - v6999)
   t92 = (v6987 + v6999)
   t93 = (v7638 * v7636)
   t94 = (v7644 >> 0x20)
   t95 = (v7653 >> 0x3c)
   t96 = (v7646 >> (zext<64>(extract<7:0>(v7655)) & 0x3f))
   t97 = (v7662 ^ v7640)
   t98 = (v7669 * v7636)
   t99 = (v7676 ^ v7528)
  t100 = (v7687 * v7680)
  t101 = (v7693 ^ v7689)
  t102 = (v7680 * v7710)
  t103 = (v7716 ^ v7712)
  t104 = (v7735 * v7634)
  t105 = extract<127:64>((zext<?>(v7735) * 0xe3575623))
  t106 = extract<63:0>(bvudiv(concat(v7738, v7737), zext<?>(v7538)))
  t107 = extract<63:0>(bvurem(concat(v7738, v7737), zext<?>(v7538)))
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2805)
  t186 = extract<55:48>(v2805)
  t187 = extract<47:40>(v2805)
  t188 = extract<39:32>(v2805)
  t189 = extract<31:24>(v2805)
  t190 = extract<23:16>(v2805)
  t191 = extract<15:8>(v2805)
  t192 = extract<63:56>(v2831)
  t193 = extract<55:48>(v2831)
  t194 = extract<47:40>(v2831)
  t195 = extract<39:32>(v2831)
  t196 = extract<31:24>(v2831)
  t197 = extract<23:16>(v2831)
  t198 = extract<15:8>(v2831)
  t199 = extract<63:56>(v2844)
  t200 = extract<55:48>(v2844)
  t201 = extract<47:40>(v2844)
  t202 = extract<39:32>(v2844)
  t203 = extract<31:24>(v2844)
  t204 = extract<23:16>(v2844)
  t205 = extract<15:8>(v2844)
  t206 = extract<63:56>(v2857)
  t207 = extract<55:48>(v2857)
  t208 = extract<47:40>(v2857)
  t209 = extract<39:32>(v2857)
  t210 = extract<31:24>(v2857)
  t211 = extract<23:16>(v2857)
  t212 = extract<15:8>(v2857)
  t213 = extract<63:56>(v2870)
  t214 = extract<55:48>(v2870)
  t215 = extract<47:40>(v2870)
  t216 = extract<39:32>(v2870)
  t217 = extract<31:24>(v2870)
  t218 = extract<23:16>(v2870)
  t219 = extract<15:8>(v2870)
  t220 = extract<63:56>(v2912)
  t221 = extract<55:48>(v2912)
  t222 = extract<47:40>(v2912)
  t223 = extract<39:32>(v2912)
  t224 = extract<31:24>(v2912)
  t225 = extract<23:16>(v2912)
  t226 = extract<15:8>(v2912)
  t227 = extract<63:56>(v2931)
  t228 = extract<55:48>(v2931)
  t229 = extract<47:40>(v2931)
  t230 = extract<39:32>(v2931)
  t231 = extract<31:24>(v2931)
  t232 = extract<23:16>(v2931)
  t233 = extract<15:8>(v2931)
  t234 = extract<63:56>(v2944)
  t235 = extract<55:48>(v2944)
  t236 = extract<47:40>(v2944)
  t237 = extract<39:32>(v2944)
  t238 = extract<31:24>(v2944)
  t239 = extract<23:16>(v2944)
  t240 = extract<15:8>(v2944)
  t241 = extract<63:56>(v2957)
  t242 = extract<55:48>(v2957)
  t243 = extract<47:40>(v2957)
  t244 = extract<39:32>(v2957)
  t245 = extract<31:24>(v2957)
  t246 = extract<23:16>(v2957)
  t247 = extract<15:8>(v2957)
  t248 = extract<63:56>(v2983)
  t249 = extract<55:48>(v2983)
  t250 = extract<47:40>(v2983)
  t251 = extract<39:32>(v2983)
  t252 = extract<31:24>(v2983)
  t253 = extract<23:16>(v2983)
  t254 = extract<15:8>(v2983)
  t255 = extract<63:56>(v2996)
  t256 = extract<55:48>(v2996)
  t257 = extract<47:40>(v2996)
  t258 = extract<39:32>(v2996)
  t259 = extract<31:24>(v2996)
  t260 = extract<23:16>(v2996)
  t261 = extract<15:8>(v2996)
  t262 = extract<63:56>(v4048)
  t263 = extract<55:48>(v4048)
  t264 = extract<47:40>(v4048)
  t265 = extract<39:32>(v4048)
  t266 = extract<31:24>(v4048)
  t267 = extract<23:16>(v4048)
  t268 = extract<15:8>(v4048)
  t269 = (v5690 - v5697)
  t270 = extract<63:56>(v6098)
  t271 = extract<55:48>(v6098)
  t272 = extract<47:40>(v6098)
  t273 = extract<39:32>(v6098)
  t274 = extract<31:24>(v6098)
  t275 = extract<23:16>(v6098)
  t276 = extract<15:8>(v6098)
  t277 = extract<63:56>(v6311)
  t278 = extract<55:48>(v6311)
  t279 = extract<47:40>(v6311)
  t280 = extract<39:32>(v6311)
  t281 = extract<31:24>(v6311)
  t282 = extract<23:16>(v6311)
  t283 = extract<15:8>(v6311)
  t284 = extract<63:56>(v6386)
  t285 = extract<55:48>(v6386)
  t286 = extract<47:40>(v6386)
  t287 = extract<39:32>(v6386)
  t288 = extract<31:24>(v6386)
  t289 = extract<23:16>(v6386)
  t290 = extract<15:8>(v6386)
  t291 = extract<63:56>(v6609)
  t292 = extract<55:48>(v6609)
  t293 = extract<47:40>(v6609)
  t294 = extract<39:32>(v6609)
  t295 = extract<31:24>(v6609)
  t296 = extract<23:16>(v6609)
  t297 = extract<15:8>(v6609)
  t298 = extract<63:56>(v7085)
  t299 = extract<55:48>(v7085)
  t300 = extract<47:40>(v7085)
  t301 = extract<39:32>(v7085)
  t302 = extract<31:24>(v7085)
  t303 = extract<23:16>(v7085)
  t304 = extract<15:8>(v7085)
  t305 = extract<63:56>(v7564)
  t306 = extract<55:48>(v7564)
  t307 = extract<47:40>(v7564)
  t308 = extract<39:32>(v7564)
  t309 = extract<31:24>(v7564)
  t310 = extract<23:16>(v7564)
  t311 = extract<15:8>(v7564)
  t312 = extract<63:56>(v7554)
  t313 = extract<55:48>(v7554)
  t314 = extract<47:40>(v7554)
  t315 = extract<39:32>(v7554)
  t316 = extract<31:24>(v7554)
  t317 = extract<23:16>(v7554)
  t318 = extract<15:8>(v7554)
  t319 = extract<63:56>(v7520)
  t320 = extract<55:48>(v7520)
  t321 = extract<47:40>(v7520)
  t322 = extract<39:32>(v7520)
  t323 = extract<31:24>(v7520)
  t324 = extract<23:16>(v7520)
  t325 = extract<15:8>(v7520)
  t326 = (v7576 & v7695)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822ba642: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182237f8d: mov rbp, rsp
    rbp = v2770;

    // 0x182237f97: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182237f9f: mov rbx, qword ptr [r12 + 8]
    rbx = v2056;

    // 0x182237fb4: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182237fc0: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182237fcc: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182237fd5: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x182237fe1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x182237ff0: sub rax, r14
    rax = t1;

    // 0x182238003: mov rdx, qword ptr [r12 + 0x68]
    rdx = v2050;

    // 0x182238013: imul rax, r15
    rax = v2887;

    // 0x182238017: mov rdx, qword ptr [r12 + 0xd8]
    rdx = v2059;

    // 0x182238026: mov rdx, qword ptr [r12 + 0x118]
    rdx = v2058;

    // 0x182238035: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x182238041: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x182238050: mov rdx, qword ptr [r12 + 0x160]
    rdx = v2048;

    // 0x18223805f: mov rdx, qword ptr [r12 + 0x168]
    rdx = v2051;

    // 0x18223806e: mov r11, qword ptr [r12 + 0x188]
    r11 = v2598;

    // 0x182238076: mov rdx, qword ptr [r12 + 0x190]
    rdx = v2652;

    // 0x182238092: mov r9, rax
    r9 = v3013;

    // 0x1822380ad: or rdi, r9
    rdi = v3028;

    // 0x1822380b0: mov r8, rax
    r8 = v3013;

    // 0x1822380d6: add rsi, rdi
    rsi = v3133;

    // 0x1822380d9: imul rsi, r15
    rsi = v3141;

    // 0x182238112: add rdi, rax
    rdi = v3213;

    // 0x182238153: add r8, r9
    r8 = v3275;

    // 0x1822381a0: add rsi, rdi
    rsi = v3358;

    // 0x1822381a3: mov rax, rbx
    rax = v2805;

    // 0x1822381a6: sub rax, r14
    rax = t2;

    // 0x1822381a9: imul rax, r15
    rax = v3380;

    // 0x1822381b1: mov rsi, rdx
    rsi = v3011;

    // 0x1822381e4: imul rax, r15
    rax = v3432;

    // 0x182238248: add r10, r8
    r10 = v3528;

    // 0x1822382a3: imul rax, rbx
    rax = v3659;

    // 0x1822382c7: imul rdi, r15
    rdi = v3698;

    // 0x182238300: add rax, r8
    rax = v3764;

    // 0x182238314: sub rsi, r11
    rsi = v3797;

    // 0x182238331: sub rsi, r11
    rsi = v3835;

    // 0x182238348: imul rdi, r15
    rdi = v3825;

    // 0x18223834c: mov rsi, r8
    rsi = v3852;

    // 0x182238352: add rdi, r11
    rdi = v3871;

    // 0x182238359: add rsi, rdi
    rsi = v3885;

    // 0x18223837a: mov rsi, r14
    rsi = v2885;

    // 0x18223838d: imul rdi, rbx
    rdi = v3947;

    // 0x1822383a2: mov rcx, qword ptr [rbp - 8]
    rcx = v2857;

    // 0x1822383a6: sub rcx, r14
    rcx = t3;

    // 0x1822383b6: add rax, rcx
    rax = t4;

    // 0x1822383c3: add rsi, rax
    rsi = t5;

    // 0x1822383c6: mov rdi, r15
    rdi = v2925;

    // 0x1822383c9: imul rdi, rcx
    rdi = v3973;

    // 0x1822383da: add rax, rcx
    rax = t6;

    // 0x1822383dd: mov rcx, qword ptr [rdi + r14]
    rcx = v3370;

    // 0x1822383e5: imul rsi, r15
    rsi = v4000;

    // 0x1822383e9: add r14, rsi
    r14 = t7;

    // 0x1822383f0: sub rax, rsi
    rax = t8;

    // 0x1822383fd: mov r8, r9
    r8 = v3969;

    // 0x182238400: xor r8, rdi
    r8 = v4075;

    // 0x182238407: mov rcx, r8
    rcx = v4086;

    // 0x18223840e: mov rsi, r8
    rsi = v4086;

    // 0x182238422: add rcx, rax
    rcx = t9;

    // 0x182238425: mov r14, rcx
    r14 = v4117;

    // 0x182238439: mov rdi, r9
    rdi = v3969;

    // 0x18223843c: xor rdi, rax
    rdi = v4138;

    // 0x182238443: mov rcx, rdi
    rcx = v4149;

    // 0x18223844a: mov rdx, rdi
    rdx = v4149;

    // 0x18223845e: mov r10, r9
    r10 = v3969;

    // 0x182238461: xor r10, r8
    r10 = v4178;

    // 0x182238468: mov rcx, r10
    rcx = v4189;

    // 0x18223846f: mov r11, r10
    r11 = v4189;

    // 0x1822384a8: mov rdi, r9
    rdi = v3969;

    // 0x1822384ab: xor rdi, rax
    rdi = v4256;

    // 0x1822384b2: mov rcx, rdi
    rcx = v4278;

    // 0x1822384b9: mov r10, rdi
    r10 = v4278;

    // 0x1822384e3: mov rax, rdx
    rax = v4225;

    // 0x182238510: xor r9, r8
    r9 = v4395;

    // 0x182238517: mov rcx, r9
    rcx = v4404;

    // 0x18223851e: mov r11, r9
    r11 = v4404;

    // 0x18223855a: mov r14, qword ptr [rbp - 0x60]
    r14 = v3009;

    // 0x18223855e: mov r8, r14
    r8 = v4485;

    // 0x182238561: xor r8, rdi
    r8 = v4483;

    // 0x182238568: mov rcx, r8
    rcx = v4496;

    // 0x18223856f: mov rsi, r8
    rsi = v4496;

    // 0x182238586: mov r11, r14
    r11 = v4485;

    // 0x182238589: xor r11, r10
    r11 = v4532;

    // 0x182238590: mov rcx, r11
    rcx = v4543;

    // 0x182238597: mov r8, r11
    r8 = v4543;

    // 0x1822385b9: mov r10, r14
    r10 = v4485;

    // 0x1822385bc: xor r10, rdi
    r10 = v4594;

    // 0x1822385c3: mov rcx, r10
    rcx = v4605;

    // 0x1822385ca: mov r11, r10
    r11 = v4605;

    // 0x18223860f: sub rdi, rdx
    rdi = v4694;

    // 0x182238612: imul rdi, rax
    rdi = v4696;

    // 0x182238627: mov rax, r14
    rax = v4485;

    // 0x18223862a: mov r9, r14
    r9 = v4485;

    // 0x18223862d: xor rax, r10
    rax = v4717;

    // 0x182238634: mov rcx, rax
    rcx = v4730;

    // 0x18223863b: mov r11, rax
    r11 = v4730;

    // 0x182238664: mov r10, rcx
    r10 = v4801;

    // 0x182238674: xor r9, r8
    r9 = v4807;

    // 0x18223867b: mov rcx, r9
    rcx = v4816;

    // 0x182238682: mov r11, r9
    r11 = v4816;

    // 0x1822386a4: add rdi, rdx
    rdi = v4704;

    // 0x1822386a7: mov rax, r11
    rax = v4874;

    // 0x1822386be: add r11, rdi
    r11 = v4892;

    // 0x1822386cb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4031;

    // 0x1822386cf: mov rdx, rdi
    rdx = v4934;

    // 0x1822386d9: mov rcx, rdx
    rcx = v4945;

    // 0x1822386e0: mov rax, rdx
    rax = v4945;

    // 0x1822386f7: mov r8, rdi
    r8 = v4934;

    // 0x1822386fa: mov r9, rdi
    r9 = v4934;

    // 0x182238704: mov rcx, r8
    rcx = v4994;

    // 0x18223870b: mov rdi, r8
    rdi = v4994;

    // 0x18223872d: mov rsi, r9
    rsi = v4985;

    // 0x182238737: mov rcx, rsi
    rcx = v5056;

    // 0x18223873e: mov r8, rsi
    r8 = v5056;

    // 0x182238787: imul r14, rsi
    r14 = v5132;

    // 0x18223879f: mov rdi, r9
    rdi = v4985;

    // 0x1822387a9: mov rcx, rdi
    rcx = v5184;

    // 0x1822387b0: mov r8, rdi
    r8 = v5184;

    // 0x1822387d6: mov r8, rdx
    r8 = v5248;

    // 0x1822387e3: mov rdi, r9
    rdi = v4985;

    // 0x1822387ed: mov rcx, rdi
    rcx = v5263;

    // 0x1822387f8: mov r9, rdi
    r9 = v5263;

    // 0x182238809: mov r15, r8
    r15 = v5305;

    // 0x182238821: mov rdx, r9
    rdx = v5336;

    // 0x182238834: mov rax, qword ptr [rbp - 0x58]
    rax = v2957;

    // 0x182238838: mov rdi, rax
    rdi = v5374;

    // 0x18223883b: xor rdi, rsi
    rdi = t10;

    // 0x18223883e: imul rdi, rsi
    rdi = t11;

    // 0x182238842: mov rcx, rdi
    rcx = v5385;

    // 0x182238845: shr rcx, 0x3c
    rcx = t12;

    // 0x182238849: mov r8, rdi
    r8 = v5385;

    // 0x18223884c: shr r8, 0x20
    r8 = t13;

    // 0x182238850: shr r8, cl
    r8 = t14;

    // 0x182238860: xor r8, rdi
    r8 = t15;

    // 0x182238863: imul r8, rsi
    r8 = t16;

    // 0x182238871: mov rsi, rax
    rsi = v5374;

    // 0x182238874: xor rsi, rdx
    rsi = t17;

    // 0x182238877: imul rsi, rdx
    rsi = t18;

    // 0x18223887b: mov rcx, rsi
    rcx = v5446;

    // 0x18223887e: shr rcx, 0x3c
    rcx = t19;

    // 0x182238882: mov rbx, rsi
    rbx = v5446;

    // 0x182238885: shr rbx, 0x20
    rbx = t20;

    // 0x182238889: shr rbx, cl
    rbx = t21;

    // 0x18223888c: xor rbx, rsi
    rbx = t22;

    // 0x18223888f: imul rbx, rdx
    rbx = t23;

    // 0x182238893: xor rbx, r8
    rbx = t24;

    // 0x1822388a0: xor rdi, rbx
    rdi = t25;

    // 0x1822388ad: mov rsi, rax
    rsi = v5374;

    // 0x1822388b0: mov r12, rax
    r12 = v5374;

    // 0x1822388b3: xor rsi, rdx
    rsi = t26;

    // 0x1822388b6: imul rsi, rdx
    rsi = t27;

    // 0x1822388ba: mov rcx, rsi
    rcx = v5515;

    // 0x1822388bd: shr rcx, 0x3c
    rcx = t28;

    // 0x1822388c1: mov rbx, rsi
    rbx = v5515;

    // 0x1822388c4: shr rbx, 0x20
    rbx = t29;

    // 0x1822388c8: shr rbx, cl
    rbx = t30;

    // 0x1822388cb: xor rbx, rsi
    rbx = t31;

    // 0x1822388ce: imul rbx, rdx
    rbx = t32;

    // 0x1822388d2: xor rbx, r8
    rbx = t33;

    // 0x1822388df: xor rcx, rbx
    rcx = t34;

    // 0x1822388e9: mov r15, qword ptr [rbp - 0x10]
    r15 = v3170;

    // 0x1822388f0: lea rsi, [r14 + r10]
    rsi = v5153;

    // 0x18223890f: or rcx, rdi
    rcx = t35;

    // 0x182238912: sete dil
    rdi = t36;

    // 0x182238920: mov rdx, r12
    rdx = v5506;

    // 0x182238923: xor rdx, rbx
    rdx = t37;

    // 0x182238926: imul rdx, rbx
    rdx = t38;

    // 0x18223892a: mov rcx, rdx
    rcx = v5643;

    // 0x18223892d: shr rcx, 0x3c
    rcx = t39;

    // 0x182238931: mov rax, rdx
    rax = v5643;

    // 0x182238934: shr rax, 0x20
    rax = t40;

    // 0x182238938: shr rax, cl
    rax = t41;

    // 0x18223893b: and dil, r15b
    rdi = t42;

    // 0x18223893e: xor rax, rdx
    rax = t43;

    // 0x182238941: imul rax, rbx
    rax = t44;

    // 0x182238945: xor rax, r8
    rax = t45;

    // 0x182238957: mov rax, qword ptr [rbp - 0x20]
    rax = v4048;

    // 0x18223895b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4334;

    // 0x182238967: sete dl
    rdx = t46;

    // 0x182238970: mov r15, rdx
    r15 = v5735;

    // 0x18223897d: mov rdx, r12
    rdx = v5506;

    // 0x182238980: xor rdx, rax
    rdx = t47;

    // 0x182238983: imul rdx, rax
    rdx = t48;

    // 0x182238987: mov rcx, rdx
    rcx = v5755;

    // 0x18223898a: shr rcx, 0x3c
    rcx = t49;

    // 0x18223898e: mov rdi, rdx
    rdi = v5755;

    // 0x182238991: shr rdi, 0x20
    rdi = t50;

    // 0x182238995: shr rdi, cl
    rdi = t51;

    // 0x182238998: xor rdi, rdx
    rdi = t52;

    // 0x18223899b: imul rdi, rax
    rdi = t53;

    // 0x18223899f: xor rdi, r8
    rdi = t54;

    // 0x1822389a2: sub rdi, r11
    rdi = t55;

    // 0x1822389a5: sub rdi, r14
    rdi = t56;

    // 0x1822389a8: sub rdi, r10
    rdi = v5810;

    // 0x1822389ab: sub rdi, r9
    rdi = v5818;

    // 0x1822389b8: add rax, rdi
    rax = t57;

    // 0x1822389bf: add rsi, r9
    rsi = v5844;

    // 0x1822389d3: mov rdi, r15
    rdi = v5742;

    // 0x1822389da: add rcx, rax
    rcx = v5862;

    // 0x1822389dd: mov rdx, rcx
    rdx = v5887;

    // 0x1822389f1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2970;

    // 0x1822389f8: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x1822389fc: sub rax, r15
    rax = t58;

    // 0x1822389ff: sub rax, r8
    rax = t59;

    // 0x182238a0c: add rcx, rax
    rcx = t60;

    // 0x182238a3c: or rsi, qword ptr [rbp - 0x30]
    rsi = v3597;

    // 0x182238a50: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x182238a58: mov r13, qword ptr [rbp - 0x38]
    r13 = v5305;

    // 0x182238a5c: mov r10, r13
    r10 = v6038;

    // 0x182238a5f: mov rdx, qword ptr [rbp - 8]
    rdx = v5140;

    // 0x182238a63: or r10, rdx
    r10 = v6042;

    // 0x182238a6a: mov r9, qword ptr [rbp - 0x78]
    r9 = v5606;

    // 0x182238a6e: or rsi, r9
    rsi = v6062;

    // 0x182238a71: or rsi, rdi
    rsi = v5874;

    // 0x182238a74: mov r8, qword ptr [rbp - 0x40]
    r8 = v4845;

    // 0x182238a78: or rsi, r8
    rsi = v6078;

    // 0x182238a7b: or rsi, r10
    rsi = v6044;

    // 0x182238a7e: imul rcx, rsi
    rcx = v5939;

    // 0x182238a82: add rcx, rax
    rcx = t61;

    // 0x182238a8a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2818;

    // 0x182238a91: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2844;

    // 0x182238a98: sub r10, rdi
    r10 = t62;

    // 0x182238a9b: mov r11, qword ptr [rbp - 0x88]
    r11 = v4465;

    // 0x182238aa2: mov rcx, r11
    rcx = v6129;

    // 0x182238aa9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2931;

    // 0x182238ab0: sub r14, rdi
    r14 = t63;

    // 0x182238ab3: sub r14, rcx
    r14 = v6139;

    // 0x182238ab6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4676;

    // 0x182238aba: imul r14, rbx
    r14 = v6147;

    // 0x182238abe: add r14, rcx
    r14 = v6157;

    // 0x182238ac1: add rdi, r14
    rdi = t64;

    // 0x182238ac4: sub r10, r14
    r10 = t65;

    // 0x182238ac7: mov rcx, r10
    rcx = v6177;

    // 0x182238ace: add rdi, rcx
    rdi = v6169;

    // 0x182238ad1: add r14, rcx
    r14 = v6161;

    // 0x182238ad4: sub r10, rcx
    r10 = v6177;

    // 0x182238ad7: neg r14
    r14 = t66;

    // 0x182238ada: mov rcx, r14
    rcx = v6215;

    // 0x182238add: imul rcx, rdx
    rcx = v6223;

    // 0x182238ae1: add rdi, rcx
    rdi = t67;

    // 0x182238ae4: sub r10, rcx
    r10 = t68;

    // 0x182238ae7: sub r14, rcx
    r14 = t69;

    // 0x182238aea: mov rcx, r10
    rcx = v6237;

    // 0x182238af1: add rdi, rcx
    rdi = v6229;

    // 0x182238af4: sub r14, rcx
    r14 = v6245;

    // 0x182238af7: sub r10, rcx
    r10 = v6237;

    // 0x182238afa: mov r13, r9
    r13 = v6062;

    // 0x182238b01: add rdi, r14
    rdi = v6259;

    // 0x182238b04: sub r10, r14
    r10 = v6275;

    // 0x182238b07: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5742;

    // 0x182238b0f: add r10, rdi
    r10 = v6289;

    // 0x182238b12: mov r8, r12
    r8 = v6025;

    // 0x182238b1a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2870;

    // 0x182238b21: sub rcx, r15
    rcx = t70;

    // 0x182238b24: mov r9, qword ptr [rbp - 0x28]
    r9 = v5949;

    // 0x182238b28: sub rcx, r9
    rcx = t71;

    // 0x182238b2b: mov rdi, rcx
    rdi = v6344;

    // 0x182238b38: add rcx, rdi
    rcx = t72;

    // 0x182238b3b: imul rcx, rsi
    rcx = v6356;

    // 0x182238b4f: add rcx, rsi
    rcx = t73;

    // 0x182238b57: mov r9, qword ptr [rbp - 0x100]
    r9 = v2912;

    // 0x182238b5e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2944;

    // 0x182238b65: sub r9, rdi
    r9 = t74;

    // 0x182238b68: mov rcx, r11
    rcx = v6129;

    // 0x182238b6f: sub rsi, rdi
    rsi = t75;

    // 0x182238b72: add rdi, rcx
    rdi = v6407;

    // 0x182238b75: sub rsi, rcx
    rsi = v6423;

    // 0x182238b78: mov r14, rbx
    r14 = v6155;

    // 0x182238b7b: imul rsi, rbx
    rsi = v6439;

    // 0x182238b7f: add rcx, rsi
    rcx = v6449;

    // 0x182238b82: sub r9, rcx
    r9 = t76;

    // 0x182238b85: mov r10, qword ptr [rbp - 0x10]
    r10 = v5718;

    // 0x182238b89: sub r10, rdi
    r10 = t77;

    // 0x182238b8c: lea rcx, [rdi + rsi]
    rcx = t78;

    // 0x182238b90: sub r10, rsi
    r10 = t79;

    // 0x182238b93: mov rsi, r9
    rsi = v6461;

    // 0x182238b96: mov r15, qword ptr [rbp - 0x40]
    r15 = v4845;

    // 0x182238b9e: add rcx, rsi
    rcx = v6479;

    // 0x182238ba1: sub r10, rsi
    r10 = v6481;

    // 0x182238ba4: sub r9, rsi
    r9 = v6461;

    // 0x182238ba7: mov rsi, r10
    rsi = v6505;

    // 0x182238baa: mov rdi, qword ptr [rbp - 8]
    rdi = v5140;

    // 0x182238bae: imul rsi, rdi
    rsi = v6521;

    // 0x182238bb2: add rcx, rsi
    rcx = t80;

    // 0x182238bb5: sub r9, rsi
    r9 = t81;

    // 0x182238bb8: sub r10, rsi
    r10 = t82;

    // 0x182238bbb: mov rsi, r9
    rsi = v6537;

    // 0x182238bbe: mov r12, qword ptr [rbp - 0x38]
    r12 = v5305;

    // 0x182238bc6: add rcx, rsi
    rcx = v6529;

    // 0x182238bc9: sub r10, rsi
    r10 = v6545;

    // 0x182238bcc: sub r9, rsi
    r9 = v6537;

    // 0x182238bd3: add rcx, r10
    rcx = v6561;

    // 0x182238bd6: sub r9, r10
    r9 = v6577;

    // 0x182238bdd: add r9, rcx
    r9 = v6589;

    // 0x182238be4: mov r9, qword ptr [rbp - 0x108]
    r9 = v2983;

    // 0x182238beb: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3969;

    // 0x182238bf2: sub r9, r10
    r9 = v6628;

    // 0x182238bf5: mov rcx, r11
    rcx = v6129;

    // 0x182238bf8: mov rbx, r11
    rbx = v6129;

    // 0x182238bff: add r10, rcx
    r10 = v6644;

    // 0x182238c02: sub rax, r10
    rax = v6017;

    // 0x182238c05: imul rax, r14
    rax = v6656;

    // 0x182238c09: add rcx, rax
    rcx = v6664;

    // 0x182238c0c: sub r9, rcx
    r9 = t83;

    // 0x182238c0f: mov rcx, r9
    rcx = v6676;

    // 0x182238c16: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3528;

    // 0x182238c1d: sub rsi, r10
    rsi = v6690;

    // 0x182238c23: sub rsi, rcx
    rsi = v6700;

    // 0x182238c26: imul rsi, rdi
    rsi = v6708;

    // 0x182238c2a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3490;

    // 0x182238c31: sub rdi, r10
    rdi = v6720;

    // 0x182238c34: mov r11, r10
    r11 = v6648;

    // 0x182238c3a: sub rdi, rcx
    rdi = v6732;

    // 0x182238c3d: add rcx, rsi
    rcx = v6716;

    // 0x182238c43: sub r9, rcx
    r9 = t84;

    // 0x182238c46: mov rsi, r9
    rsi = v6764;

    // 0x182238c4d: mov r14, r12
    r14 = v6555;

    // 0x182238c50: sub rdi, rsi
    rdi = v6756;

    // 0x182238c53: mov r10, rdi
    r10 = v6780;

    // 0x182238c63: add rax, r11
    rax = v6664;

    // 0x182238c69: sub r9, rsi
    r9 = v6764;

    // 0x182238c6c: add rax, rsi
    rax = v6808;

    // 0x182238c73: sub r9, rdi
    r9 = v6816;

    // 0x182238c76: add rax, rdi
    rax = v6824;

    // 0x182238c7d: add rax, r9
    rax = v6844;

    // 0x182238c87: mov r12, r8
    r12 = v6319;

    // 0x182238c94: mov rsi, rbx
    rsi = v6642;

    // 0x182238ca9: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2831;

    // 0x182238cb0: mov r10, qword ptr [rbp - 0x110]
    r10 = v2996;

    // 0x182238cb7: sub r10, rdi
    r10 = t85;

    // 0x182238cbe: add rdi, rsi
    rdi = v6891;

    // 0x182238cc1: mov r9, qword ptr [rbp - 0x58]
    r9 = v2957;

    // 0x182238cc5: sub r9, rdi
    r9 = t86;

    // 0x182238cc8: mov r8, qword ptr [rbp - 0x50]
    r8 = v4676;

    // 0x182238ccc: imul r9, r8
    r9 = v6917;

    // 0x182238cd0: add rsi, r9
    rsi = v6927;

    // 0x182238cd3: sub r10, rsi
    r10 = t87;

    // 0x182238cd6: add r9, rdi
    r9 = t88;

    // 0x182238cd9: mov rsi, r10
    rsi = v6939;

    // 0x182238ce0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4031;

    // 0x182238ce4: sub rdi, r9
    rdi = t89;

    // 0x182238ce7: sub rdi, rsi
    rdi = v6963;

    // 0x182238cea: sub r10, rsi
    r10 = v6939;

    // 0x182238ced: add r9, rsi
    r9 = v6947;

    // 0x182238cf0: mov rsi, rdi
    rsi = v6971;

    // 0x182238cf3: mov rbx, qword ptr [rbp - 8]
    rbx = v5140;

    // 0x182238cf7: imul rsi, rbx
    rsi = v6995;

    // 0x182238cfb: sub r10, rsi
    r10 = t90;

    // 0x182238cfe: sub rdi, rsi
    rdi = t91;

    // 0x182238d01: add r9, rsi
    r9 = t92;

    // 0x182238d04: mov rsi, r10
    rsi = v7003;

    // 0x182238d07: mov r11, r14
    r11 = v6778;

    // 0x182238d0e: sub rdi, rsi
    rdi = v7011;

    // 0x182238d11: sub r10, rsi
    r10 = v7003;

    // 0x182238d14: add r9, rsi
    r9 = v7019;

    // 0x182238d1b: sub r10, rdi
    r10 = v7043;

    // 0x182238d1e: add r9, rdi
    r9 = v7051;

    // 0x182238d21: mov r14, rdx
    r14 = v6305;

    // 0x182238d28: add r9, r10
    r9 = v7071;

    // 0x182238d33: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3009;

    // 0x182238d37: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5969;

    // 0x182238d3b: sub rdx, rdi
    rdx = v7106;

    // 0x182238d4b: imul rsi, qword ptr [rbp - 0x30]
    rsi = v7118;

    // 0x182238d50: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3852;

    // 0x182238d5e: add rdx, rsi
    rdx = v7126;

    // 0x182238d61: add rdi, rdx
    rdi = v7144;

    // 0x182238d6b: add rdx, rdi
    rdx = v7152;

    // 0x182238d76: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4351;

    // 0x182238d7d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4874;

    // 0x182238d98: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5336;

    // 0x182238da2: sub rsi, rdx
    rsi = v7219;

    // 0x182238da5: mov r9, rsi
    r9 = v7227;

    // 0x182238db9: add rdi, rdx
    rdi = v7247;

    // 0x182238dcd: add rdx, rsi
    rdx = v7265;

    // 0x182238de2: add rdx, rcx
    rdx = v7296;

    // 0x182238de5: imul rdx, r8
    rdx = v7298;

    // 0x182238dfd: sub rcx, rsi
    rcx = v7310;

    // 0x182238e0d: imul rdi, rbx
    rdi = v7342;

    // 0x182238e25: sub rcx, r8
    rcx = v7354;

    // 0x182238e39: sub rcx, r9
    rcx = v7376;

    // 0x182238e4d: add rax, qword ptr [rbp - 0xd0]
    rax = v3011;

    // 0x182238e57: add rax, rsi
    rax = v7428;

    // 0x182238e5d: add rax, r8
    rax = v7444;

    // 0x182238e60: add rax, r9
    rax = v7452;

    // 0x182238e63: add rax, r10
    rax = v7460;

    // 0x182238e7e: pop rbp
    rbp = v2057;

    // 0x18221aaad: mov rsp, r12
    rsp = v6875;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6098;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6311;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6386;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6609;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6856;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7085;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7172;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7574;

    // 0x18005c632: mov rsi, rdx
    rsi = v7528;

    // 0x18005c635: imul rsi, r11
    rsi = t93;

    // 0x18005c639: mov rax, rsi
    rax = v7640;

    // 0x18005c63c: shr rax, 0x20
    rax = t94;

    // 0x18005c640: mov rcx, rsi
    rcx = v7640;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t95;

    // 0x18005c647: shr rax, cl
    rax = t96;

    // 0x18005c64a: xor rax, rsi
    rax = t97;

    // 0x18005c64d: imul rax, r11
    rax = t98;

    // 0x18005c651: xor rax, rdx
    rax = t99;

    // 0x18005c65e: imul rdx, rax
    rdx = t100;

    // 0x18005c66c: xor rcx, rdx
    rcx = t101;

    // 0x18005c67e: imul rax, rdx
    rax = t102;

    // 0x18005c68c: xor rsi, rax
    rsi = t103;

    // 0x18005c68f: mov r11, rcx
    r11 = v7695;

    // 0x18005c697: mov rax, r11
    rax = v7725;

    // 0x18005c69a: mul r10
    rax = t104;
    rdx = t105;

    // 0x18005c69d: div r8
    rax = t106;
    rdx = t107;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t115;
    *(uint8_t*)0x7fff001fee6e = t116;
    *(uint8_t*)0x7fff001fee6d = t117;
    *(uint8_t*)0x7fff001fee6c = t118;
    *(uint8_t*)0x7fff001fee6b = t119;
    *(uint8_t*)0x7fff001fee6a = t120;
    *(uint8_t*)0x7fff001fee69 = t121;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t129;
    *(uint8_t*)0x7fff001fee7e = t130;
    *(uint8_t*)0x7fff001fee7d = t131;
    *(uint8_t*)0x7fff001fee7c = t132;
    *(uint8_t*)0x7fff001fee7b = t133;
    *(uint8_t*)0x7fff001fee7a = t134;
    *(uint8_t*)0x7fff001fee79 = t135;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t136;
    *(uint8_t*)0x7fff001fee96 = t137;
    *(uint8_t*)0x7fff001fee95 = t138;
    *(uint8_t*)0x7fff001fee94 = t139;
    *(uint8_t*)0x7fff001fee93 = t140;
    *(uint8_t*)0x7fff001fee92 = t141;
    *(uint8_t*)0x7fff001fee91 = t142;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t143;
    *(uint8_t*)0x7fff001feeae = t144;
    *(uint8_t*)0x7fff001feead = t145;
    *(uint8_t*)0x7fff001feeac = t146;
    *(uint8_t*)0x7fff001feeab = t147;
    *(uint8_t*)0x7fff001feeaa = t148;
    *(uint8_t*)0x7fff001feea9 = t149;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t150;
    *(uint8_t*)0x7fff001fef1e = t151;
    *(uint8_t*)0x7fff001fef1d = t152;
    *(uint8_t*)0x7fff001fef1c = t153;
    *(uint8_t*)0x7fff001fef1b = t154;
    *(uint8_t*)0x7fff001fef1a = t155;
    *(uint8_t*)0x7fff001fef19 = t156;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t157;
    *(uint8_t*)0x7fff001fef5e = t158;
    *(uint8_t*)0x7fff001fef5d = t159;
    *(uint8_t*)0x7fff001fef5c = t160;
    *(uint8_t*)0x7fff001fef5b = t161;
    *(uint8_t*)0x7fff001fef5a = t162;
    *(uint8_t*)0x7fff001fef59 = t163;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t164;
    *(uint8_t*)0x7fff001fef76 = t165;
    *(uint8_t*)0x7fff001fef75 = t166;
    *(uint8_t*)0x7fff001fef74 = t167;
    *(uint8_t*)0x7fff001fef73 = t168;
    *(uint8_t*)0x7fff001fef72 = t169;
    *(uint8_t*)0x7fff001fef71 = t170;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t171;
    *(uint8_t*)0x7fff001fefa6 = t172;
    *(uint8_t*)0x7fff001fefa5 = t173;
    *(uint8_t*)0x7fff001fefa4 = t174;
    *(uint8_t*)0x7fff001fefa3 = t175;
    *(uint8_t*)0x7fff001fefa2 = t176;
    *(uint8_t*)0x7fff001fefa1 = t177;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t178;
    *(uint8_t*)0x7fff001fefae = t179;
    *(uint8_t*)0x7fff001fefad = t180;
    *(uint8_t*)0x7fff001fefac = t181;
    *(uint8_t*)0x7fff001fefab = t182;
    *(uint8_t*)0x7fff001fefaa = t183;
    *(uint8_t*)0x7fff001fefa9 = t184;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221e5f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822ba653: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822ba664: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182237f8c: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182237f9b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xe7;
    *(uint8_t*)0x7fff001fedce = 0x5a;
    *(uint8_t*)0x7fff001fedcd = 0x15;
    *(uint8_t*)0x7fff001fedcc = 0x4b;
    *(uint8_t*)0x7fff001fedcb = 0x56;
    *(uint8_t*)0x7fff001fedca = 0x2;
    *(uint8_t*)0x7fff001fedc9 = 0x86;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x182237fa4: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t185;
    *(uint8_t*)0x7fff001fee0e = t186;
    *(uint8_t*)0x7fff001fee0d = t187;
    *(uint8_t*)0x7fff001fee0c = t188;
    *(uint8_t*)0x7fff001fee0b = t189;
    *(uint8_t*)0x7fff001fee0a = t190;
    *(uint8_t*)0x7fff001fee09 = t191;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x182237fad: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x182237fb9: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t192;
    *(uint8_t*)0x7fff001fed1e = t193;
    *(uint8_t*)0x7fff001fed1d = t194;
    *(uint8_t*)0x7fff001fed1c = t195;
    *(uint8_t*)0x7fff001fed1b = t196;
    *(uint8_t*)0x7fff001fed1a = t197;
    *(uint8_t*)0x7fff001fed19 = t198;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x182237fc5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t199;
    *(uint8_t*)0x7fff001fed56 = t200;
    *(uint8_t*)0x7fff001fed55 = t201;
    *(uint8_t*)0x7fff001fed54 = t202;
    *(uint8_t*)0x7fff001fed53 = t203;
    *(uint8_t*)0x7fff001fed52 = t204;
    *(uint8_t*)0x7fff001fed51 = t205;
    *(uint64_t*)0x7fff001fed50 = v2844;

    // 0x182237fd1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t206;
    *(uint8_t*)0x7fff001fee2e = t207;
    *(uint8_t*)0x7fff001fee2d = t208;
    *(uint8_t*)0x7fff001fee2c = t209;
    *(uint8_t*)0x7fff001fee2b = t210;
    *(uint8_t*)0x7fff001fee2a = t211;
    *(uint8_t*)0x7fff001fee29 = t212;
    *(uint64_t*)0x7fff001fee28 = v2857;

    // 0x182237fda: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t213;
    *(uint8_t*)0x7fff001fed3e = t214;
    *(uint8_t*)0x7fff001fed3d = t215;
    *(uint8_t*)0x7fff001fed3c = t216;
    *(uint8_t*)0x7fff001fed3b = t217;
    *(uint8_t*)0x7fff001fed3a = t218;
    *(uint8_t*)0x7fff001fed39 = t219;
    *(uint64_t*)0x7fff001fed38 = v2870;

    // 0x182238000: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x310375d81abf3f4c;

    // 0x182238008: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t220;
    *(uint8_t*)0x7fff001fed36 = t221;
    *(uint8_t*)0x7fff001fed35 = t222;
    *(uint8_t*)0x7fff001fed34 = t223;
    *(uint8_t*)0x7fff001fed33 = t224;
    *(uint8_t*)0x7fff001fed32 = t225;
    *(uint8_t*)0x7fff001fed31 = t226;
    *(uint64_t*)0x7fff001fed30 = v2912;

    // 0x18223801f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t227;
    *(uint8_t*)0x7fff001fed5e = t228;
    *(uint8_t*)0x7fff001fed5d = t229;
    *(uint8_t*)0x7fff001fed5c = t230;
    *(uint8_t*)0x7fff001fed5b = t231;
    *(uint8_t*)0x7fff001fed5a = t232;
    *(uint8_t*)0x7fff001fed59 = t233;
    *(uint64_t*)0x7fff001fed58 = v2931;

    // 0x18223802e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t234;
    *(uint8_t*)0x7fff001fed46 = t235;
    *(uint8_t*)0x7fff001fed45 = t236;
    *(uint8_t*)0x7fff001fed44 = t237;
    *(uint8_t*)0x7fff001fed43 = t238;
    *(uint8_t*)0x7fff001fed42 = t239;
    *(uint8_t*)0x7fff001fed41 = t240;
    *(uint64_t*)0x7fff001fed40 = v2944;

    // 0x18223803d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t241;
    *(uint8_t*)0x7fff001fedde = t242;
    *(uint8_t*)0x7fff001feddd = t243;
    *(uint8_t*)0x7fff001feddc = t244;
    *(uint8_t*)0x7fff001feddb = t245;
    *(uint8_t*)0x7fff001fedda = t246;
    *(uint8_t*)0x7fff001fedd9 = t247;
    *(uint64_t*)0x7fff001fedd8 = v2957;

    // 0x182238049: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2970;

    // 0x182238058: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t248;
    *(uint8_t*)0x7fff001fed2e = t249;
    *(uint8_t*)0x7fff001fed2d = t250;
    *(uint8_t*)0x7fff001fed2c = t251;
    *(uint8_t*)0x7fff001fed2b = t252;
    *(uint8_t*)0x7fff001fed2a = t253;
    *(uint8_t*)0x7fff001fed29 = t254;
    *(uint64_t*)0x7fff001fed28 = v2983;

    // 0x182238067: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t255;
    *(uint8_t*)0x7fff001fed26 = t256;
    *(uint8_t*)0x7fff001fed25 = t257;
    *(uint8_t*)0x7fff001fed24 = t258;
    *(uint8_t*)0x7fff001fed23 = t259;
    *(uint8_t*)0x7fff001fed22 = t260;
    *(uint8_t*)0x7fff001fed21 = t261;
    *(uint64_t*)0x7fff001fed20 = v2996;

    // 0x18223809f: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822380b7: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822380e9: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf30b51127d4788ea;

    // 0x182238104: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182238161: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3287;

    // 0x1822381ad: mov qword ptr [rax + r14], rsi
    *(uint8_t*)0x7 = 0xc5;
    *(uint8_t*)0x6 = 0xbb;
    *(uint8_t*)0x5 = 0xfd;
    *(uint8_t*)0x4 = 0xc7;
    *(uint8_t*)0x3 = 0x2;
    *(uint8_t*)0x2 = 0xb;
    *(uint8_t*)0x1 = 0x88;
    *(uint64_t*)0x0 = v3370;

    // 0x182238212: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x41;
    *(uint8_t*)0x7fff001fed76 = 0xe4;
    *(uint8_t*)0x7fff001fed75 = 0xdc;
    *(uint8_t*)0x7fff001fed74 = 0xf1;
    *(uint8_t*)0x7fff001fed73 = 0x5f;
    *(uint8_t*)0x7fff001fed72 = 0x66;
    *(uint8_t*)0x7fff001fed71 = 0x5d;
    *(uint64_t*)0x7fff001fed70 = v3490;

    // 0x182238236: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xe3;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0x56;
    *(uint64_t*)0x7fff001fed78 = v3528;

    // 0x182238265: cmp r13, r8
    *(bytes<0>*)<sym> = 0x3239ebf840ce90f5;

    // 0x18223826c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3597;

    // 0x18223827c: cmp r13, r8
    *(bytes<0>*)<sym> = 0x3239ebf840ce90f6;

    // 0x182238282: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x1821d3707 = 0x0;
    *(uint8_t*)0x1821d3706 = 0x0;
    *(uint8_t*)0x1821d3705 = 0x0;
    *(uint8_t*)0x1821d3704 = 0x0;
    *(uint8_t*)0x1821d3703 = 0xe3;
    *(uint8_t*)0x1821d3702 = 0x57;
    *(uint8_t*)0x1821d3701 = 0x56;
    *(uint64_t*)0x1821d3700 = v3563;

    // 0x1822382eb: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v3011;

    // 0x1822382f8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3170;

    // 0x182238310: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3009;

    // 0x182238341: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x3a;
    *(uint8_t*)0x7fff001fed6e = 0xd6;
    *(uint8_t*)0x7fff001fed6d = 0x50;
    *(uint8_t*)0x7fff001fed6c = 0x68;
    *(uint8_t*)0x7fff001fed6b = 0x89;
    *(uint8_t*)0x7fff001fed6a = 0x5f;
    *(uint8_t*)0x7fff001fed69 = 0x18;
    *(uint64_t*)0x7fff001fed68 = v3852;

    // 0x182238366: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x1821d370f = 0x0;
    *(uint8_t*)0x1821d370e = 0x0;
    *(uint8_t*)0x1821d370d = 0x0;
    *(uint8_t*)0x1821d370c = 0x0;
    *(uint8_t*)0x1821d370b = 0x9;
    *(uint8_t*)0x1821d370a = 0x48;
    *(uint8_t*)0x1821d3709 = 0xaa;
    *(uint64_t*)0x1821d3708 = v3897;

    // 0x1822383e1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xc5;
    *(uint8_t*)0x7fff001fedee = 0xbb;
    *(uint8_t*)0x7fff001feded = 0xfd;
    *(uint8_t*)0x7fff001fedec = 0xc7;
    *(uint8_t*)0x7fff001fedeb = 0x2;
    *(uint8_t*)0x7fff001fedea = 0xb;
    *(uint8_t*)0x7fff001fede9 = 0x88;
    *(uint64_t*)0x7fff001fede8 = v4031;

    // 0x1822383ec: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t262;
    *(uint8_t*)0x7fff001fee16 = t263;
    *(uint8_t*)0x7fff001fee15 = t264;
    *(uint8_t*)0x7fff001fee14 = t265;
    *(uint8_t*)0x7fff001fee13 = t266;
    *(uint8_t*)0x7fff001fee12 = t267;
    *(uint8_t*)0x7fff001fee11 = t268;
    *(uint64_t*)0x7fff001fee10 = v4048;

    // 0x1822384a1: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3969;

    // 0x1822384df: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4334;

    // 0x1822384e9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x1f;
    *(uint8_t*)0x7fff001fed86 = 0x66;
    *(uint8_t*)0x7fff001fed85 = 0xb3;
    *(uint8_t*)0x7fff001fed84 = 0xd9;
    *(uint8_t*)0x7fff001fed83 = 0xfc;
    *(uint8_t*)0x7fff001fed82 = 0x6;
    *(uint8_t*)0x7fff001fed81 = 0xaf;
    *(uint64_t*)0x7fff001fed80 = v4351;

    // 0x18223853c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd06acda99b7ce5fe;

    // 0x182238549: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4465;

    // 0x182238601: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4676;

    // 0x18223865e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x25bbafe83253f034;

    // 0x18223868f: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4845;

    // 0x18223869d: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x59;
    *(uint8_t*)0x7fff001fed9e = 0xbf;
    *(uint8_t*)0x7fff001fed9d = 0x28;
    *(uint8_t*)0x7fff001fed9c = 0x15;
    *(uint8_t*)0x7fff001fed9b = 0xec;
    *(uint8_t*)0x7fff001fed9a = 0x12;
    *(uint8_t*)0x7fff001fed99 = 0x9;
    *(uint64_t*)0x7fff001fed98 = v4874;

    // 0x182238783: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5140;

    // 0x1822387d0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x595970210787d78a;

    // 0x1822387f4: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x18223880c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5305;

    // 0x18223881a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xbe;
    *(uint8_t*)0x7fff001feda6 = 0xe8;
    *(uint8_t*)0x7fff001feda5 = 0x41;
    *(uint8_t*)0x7fff001feda4 = 0xdc;
    *(uint8_t*)0x7fff001feda3 = 0xbb;
    *(uint8_t*)0x7fff001feda2 = 0x46;
    *(uint8_t*)0x7fff001feda1 = 0x9d;
    *(uint64_t*)0x7fff001feda0 = v5336;

    // 0x182238907: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5606;

    // 0x182238954: cmp rax, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x182238963: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5718;

    // 0x1822389d6: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5742;

    // 0x1822389e0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xd6;
    *(uint8_t*)0x7fff001fee16 = 0x5a;
    *(uint8_t*)0x7fff001fee15 = 0x73;
    *(uint8_t*)0x7fff001fee14 = 0xe9;
    *(uint8_t*)0x7fff001fee13 = 0x9c;
    *(uint8_t*)0x7fff001fee12 = 0x3a;
    *(uint8_t*)0x7fff001fee11 = 0xe0;
    *(uint64_t*)0x7fff001fee10 = v5887;

    // 0x182238a1c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0xb1;
    *(uint8_t*)0x7fff001fee0d = 0xcb;
    *(uint8_t*)0x7fff001fee0c = 0xe1;
    *(uint8_t*)0x7fff001fee0b = 0x60;
    *(uint8_t*)0x7fff001fee0a = 0x67;
    *(uint8_t*)0x7fff001fee09 = 0xdf;
    *(uint64_t*)0x7fff001fee08 = v5949;

    // 0x182238a2d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x34;
    *(uint8_t*)0x7fff001fee1e = 0x47;
    *(uint8_t*)0x7fff001fee1d = 0x68;
    *(uint8_t*)0x7fff001fee1c = 0xad;
    *(uint8_t*)0x7fff001fee1b = 0x7d;
    *(uint8_t*)0x7fff001fee1a = 0x89;
    *(uint8_t*)0x7fff001fee19 = 0x72;
    *(uint64_t*)0x7fff001fee18 = v5969;

    // 0x182238a54: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x5a;
    *(uint8_t*)0x7fff001fee45 = 0x73;
    *(uint8_t*)0x7fff001fee44 = 0xe9;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0x3a;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v5895;

    // 0x182238a66: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6044;

    // 0x182238a85: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v6098;

    // 0x182238b15: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
    *(uint64_t*)0x7fff001fee70 = v6311;

    // 0x182238b52: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
    *(uint64_t*)0x7fff001fee90 = v6386;

    // 0x182238be0: mov qword ptr [r8 + 0x68], r9
    *(uint8_t*)0x7fff001feeaf = t291;
    *(uint8_t*)0x7fff001feeae = t292;
    *(uint8_t*)0x7fff001feead = t293;
    *(uint8_t*)0x7fff001feeac = t294;
    *(uint8_t*)0x7fff001feeab = t295;
    *(uint8_t*)0x7fff001feeaa = t296;
    *(uint8_t*)0x7fff001feea9 = t297;
    *(uint64_t*)0x7fff001feea8 = v6609;

    // 0x182238c80: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xe3;
    *(uint8_t*)0x7fff001fefa2 = 0x57;
    *(uint8_t*)0x7fff001fefa1 = 0x56;
    *(uint64_t*)0x7fff001fefa0 = v6856;

    // 0x182238d2b: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t298;
    *(uint8_t*)0x7fff001fefae = t299;
    *(uint8_t*)0x7fff001fefad = t300;
    *(uint8_t*)0x7fff001fefac = t301;
    *(uint8_t*)0x7fff001fefab = t302;
    *(uint8_t*)0x7fff001fefaa = t303;
    *(uint8_t*)0x7fff001fefa9 = t304;
    *(uint64_t*)0x7fff001fefa8 = v7085;

    // 0x182238d6e: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v7172;

    // 0x182238dd0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x3b;
    *(uint8_t*)0x7fff001fefde = 0x30;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x16;
    *(uint8_t*)0x7fff001fefdb = 0x8d;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint64_t*)0x7fff001fefd8 = v7277;

    // 0x18221aab0: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x18221aab5;

    // 0x18221aabd: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x18221aac2;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t305;
    *(uint8_t*)0x7fff001feff6 = t306;
    *(uint8_t*)0x7fff001feff5 = t307;
    *(uint8_t*)0x7fff001feff4 = t308;
    *(uint8_t*)0x7fff001feff3 = t309;
    *(uint8_t*)0x7fff001feff2 = t310;
    *(uint8_t*)0x7fff001feff1 = t311;
    *(uint64_t*)0x7fff001feff0 = v7564;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t312;
    *(uint8_t*)0x7fff001fefee = t313;
    *(uint8_t*)0x7fff001fefed = t314;
    *(uint8_t*)0x7fff001fefec = t315;
    *(uint8_t*)0x7fff001fefeb = t316;
    *(uint8_t*)0x7fff001fefea = t317;
    *(uint8_t*)0x7fff001fefe9 = t318;
    *(uint64_t*)0x7fff001fefe8 = v7554;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t319;
    *(uint8_t*)0x7fff001fefe6 = t320;
    *(uint8_t*)0x7fff001fefe5 = t321;
    *(uint8_t*)0x7fff001fefe4 = t322;
    *(uint8_t*)0x7fff001fefe3 = t323;
    *(uint8_t*)0x7fff001fefe2 = t324;
    *(uint8_t*)0x7fff001fefe1 = t325;
    *(uint64_t*)0x7fff001fefe0 = v7520;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7576;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t326;
```
