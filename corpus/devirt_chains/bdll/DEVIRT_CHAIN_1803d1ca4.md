# Devirtualized pseudocode — chain bdll_1803d1ca4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1ca4` |
| seed | `0x9ab5159114cb556c` |
| insns_emulated | `1094` |
| expected_insns | `1002` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 983 |
| raw mem_writes | 1153 |
| stmts after lifting | 2136 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x834897ba0e535fe3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2807)
    t2 = concat(extract<63:8>(v2054), 0x0)
    t3 = (v3013 + v2994)
    t4 = (v3034 + v2994)
    t5 = (v3094 + v3075)
    t6 = zext<?>(v3369)
    t7 = concat(extract<63:8>(v3370), 0x1)
    t8 = (v3586 - v2807)
    t9 = (v4135 - v2807)
   t10 = (v2807 - v4133)
   t11 = (v4171 - v4164)
   t12 = (v4187 + v4179)
   t13 = (v4210 - v4197)
   t14 = (v4226 + v4218)
   t15 = (v4164 + v4133)
   t16 = (v4236 + v4197)
   t17 = (v4244 + v4252)
   t18 = (v6016 - v6014)
   t19 = -(v6034)
   t20 = (v6018 - v6060)
   t21 = (v6084 - v6050)
   t22 = (v6101 - v6056)
   t23 = (v6086 - v6050)
   t24 = (v6117 - v6056)
   t25 = (v6465 + v6463)
   t26 = (v6042 - v6463)
   t27 = (v6467 + v6483)
   t28 = (v6160 - v6483)
   t29 = (v6475 - v6483)
   t30 = (v6533 + v6517)
   t31 = (v6584 + v6582)
   t32 = (v6602 + v6582)
   t33 = (v6586 - v6626)
   t34 = (v6657 - v6626)
   t35 = (v6671 - v6626)
   t36 = (v6687 + v6695)
   t37 = (v6675 - v6647)
   t38 = (v6717 - v6705)
   t39 = (v6733 + v6725)
   t40 = (v6620 - v6743)
   t41 = (v6777 + v6743)
   t42 = (v6751 - v6705)
   t43 = (v6785 + v6705)
   t44 = (v6821 + v6829)
   t45 = (v6856 + v6854)
   t46 = (v6858 - v6906)
   t47 = (v7164 + v7166)
   t48 = (v7168 + v6872)
   t49 = (v6931 - v7206)
   t50 = (v7210 + v7218)
   t51 = (v7206 + v7228)
   t52 = (v7234 - v7238)
   t53 = (v7240 - v3057)
   t54 = (v7256 + v7248)
   t55 = (v7176 - v7206)
   t56 = (v7266 - v7228)
   t57 = (v7099 + v7238)
   t58 = (v7304 + v7312)
   t59 = (v7345 - v7343)
   t60 = (v7359 - v7343)
   t61 = (v7347 - v7385)
   t62 = (v7421 * v7343)
   t63 = (v7383 + v7405)
   t64 = (v7369 - v7405)
   t65 = (v7423 - v7413)
   t66 = -(v7451)
   t67 = (v7427 + v7463)
   t68 = (v7443 - v7463)
   t69 = (v7435 - v7463)
   t70 = (v7515 + v7497)
   t71 = (v7538 + v7540)
   t72 = (v7542 + v2994)
   t73 = (v6649 - v7558)
   t74 = (v7562 + v7570)
   t75 = (v7558 + v7586)
   t76 = (v7582 - v7590)
   t77 = (v7592 - v2966)
   t78 = (v7608 + v7600)
   t79 = (v7550 - v7558)
   t80 = (v7618 - v7586)
   t81 = (v6769 + v7590)
   t82 = (v7654 + v7662)
   t83 = (v8074 * v8072)
   t84 = (v8080 >> 0x20)
   t85 = (v8089 >> 0x3c)
   t86 = (v8082 >> (zext<64>(extract<7:0>(v8091)) & 0x3f))
   t87 = (v8098 ^ v8076)
   t88 = (v8105 * v8072)
   t89 = (v8112 ^ v8070)
   t90 = (v8123 * v8116)
   t91 = (v8129 ^ v8125)
   t92 = (v8116 * v8146)
   t93 = (v8152 ^ v8148)
   t94 = (v8171 * v8068)
   t95 = extract<127:64>((zext<?>(v8171) * 0xab71dca3))
   t96 = extract<63:0>(bvudiv(concat(v8174, v8173), zext<?>(v7960)))
   t97 = extract<63:0>(bvurem(concat(v8174, v8173), zext<?>(v7960)))
   t98 = extract<63:56>(v2059)
   t99 = extract<55:48>(v2059)
  t100 = extract<47:40>(v2059)
  t101 = extract<39:32>(v2059)
  t102 = extract<31:24>(v2059)
  t103 = extract<23:16>(v2059)
  t104 = extract<15:8>(v2059)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2054)
  t141 = extract<55:48>(v2054)
  t142 = extract<47:40>(v2054)
  t143 = extract<39:32>(v2054)
  t144 = extract<31:24>(v2054)
  t145 = extract<23:16>(v2054)
  t146 = extract<15:8>(v2054)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2247)
  t155 = extract<55:48>(v2247)
  t156 = extract<47:40>(v2247)
  t157 = extract<39:32>(v2247)
  t158 = extract<31:24>(v2247)
  t159 = extract<23:16>(v2247)
  t160 = extract<15:8>(v2247)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2053)
  t169 = extract<55:48>(v2053)
  t170 = extract<47:40>(v2053)
  t171 = extract<39:32>(v2053)
  t172 = extract<31:24>(v2053)
  t173 = extract<23:16>(v2053)
  t174 = extract<15:8>(v2053)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2792)
  t183 = extract<55:48>(v2792)
  t184 = extract<47:40>(v2792)
  t185 = extract<39:32>(v2792)
  t186 = extract<31:24>(v2792)
  t187 = extract<23:16>(v2792)
  t188 = extract<15:8>(v2792)
  t189 = extract<63:56>(v3015)
  t190 = extract<55:48>(v3015)
  t191 = extract<47:40>(v3015)
  t192 = extract<39:32>(v3015)
  t193 = extract<31:24>(v3015)
  t194 = extract<23:16>(v3015)
  t195 = extract<15:8>(v3015)
  t196 = extract<63:56>(v3036)
  t197 = extract<55:48>(v3036)
  t198 = extract<47:40>(v3036)
  t199 = extract<39:32>(v3036)
  t200 = extract<31:24>(v3036)
  t201 = extract<23:16>(v3036)
  t202 = extract<15:8>(v3036)
  t203 = extract<63:56>(v3096)
  t204 = extract<55:48>(v3096)
  t205 = extract<47:40>(v3096)
  t206 = extract<39:32>(v3096)
  t207 = extract<31:24>(v3096)
  t208 = extract<23:16>(v3096)
  t209 = extract<15:8>(v3096)
  t210 = extract<63:56>(v3128)
  t211 = extract<55:48>(v3128)
  t212 = extract<47:40>(v3128)
  t213 = extract<39:32>(v3128)
  t214 = extract<31:24>(v3128)
  t215 = extract<23:16>(v3128)
  t216 = extract<15:8>(v3128)
  t217 = extract<63:56>(v3141)
  t218 = extract<55:48>(v3141)
  t219 = extract<47:40>(v3141)
  t220 = extract<39:32>(v3141)
  t221 = extract<31:24>(v3141)
  t222 = extract<23:16>(v3141)
  t223 = extract<15:8>(v3141)
  t224 = extract<63:56>(v3156)
  t225 = extract<55:48>(v3156)
  t226 = extract<47:40>(v3156)
  t227 = extract<39:32>(v3156)
  t228 = extract<31:24>(v3156)
  t229 = extract<23:16>(v3156)
  t230 = extract<15:8>(v3156)
  t231 = extract<63:56>(v3169)
  t232 = extract<55:48>(v3169)
  t233 = extract<47:40>(v3169)
  t234 = extract<39:32>(v3169)
  t235 = extract<31:24>(v3169)
  t236 = extract<23:16>(v3169)
  t237 = extract<15:8>(v3169)
  t238 = extract<63:56>(v3195)
  t239 = extract<55:48>(v3195)
  t240 = extract<47:40>(v3195)
  t241 = extract<39:32>(v3195)
  t242 = extract<31:24>(v3195)
  t243 = extract<23:16>(v3195)
  t244 = extract<15:8>(v3195)
  t245 = extract<63:56>(v3221)
  t246 = extract<55:48>(v3221)
  t247 = extract<47:40>(v3221)
  t248 = extract<39:32>(v3221)
  t249 = extract<31:24>(v3221)
  t250 = extract<23:16>(v3221)
  t251 = extract<15:8>(v3221)
  t252 = extract<31:0>(v2846)
  t253 = extract<63:56>(v6050)
  t254 = extract<55:48>(v6050)
  t255 = extract<47:40>(v6050)
  t256 = extract<39:32>(v6050)
  t257 = extract<31:24>(v6050)
  t258 = extract<23:16>(v6050)
  t259 = extract<15:8>(v6050)
  t260 = extract<63:56>(v6133)
  t261 = extract<55:48>(v6133)
  t262 = extract<47:40>(v6133)
  t263 = extract<39:32>(v6133)
  t264 = extract<31:24>(v6133)
  t265 = extract<23:16>(v6133)
  t266 = extract<15:8>(v6133)
  t267 = extract<63:56>(v6548)
  t268 = extract<55:48>(v6548)
  t269 = extract<47:40>(v6548)
  t270 = extract<39:32>(v6548)
  t271 = extract<31:24>(v6548)
  t272 = extract<23:16>(v6548)
  t273 = extract<15:8>(v6548)
  t274 = extract<63:56>(v6833)
  t275 = extract<55:48>(v6833)
  t276 = extract<47:40>(v6833)
  t277 = extract<39:32>(v6833)
  t278 = extract<31:24>(v6833)
  t279 = extract<23:16>(v6833)
  t280 = extract<15:8>(v6833)
  t281 = extract<63:56>(v7316)
  t282 = extract<55:48>(v7316)
  t283 = extract<47:40>(v7316)
  t284 = extract<39:32>(v7316)
  t285 = extract<31:24>(v7316)
  t286 = extract<23:16>(v7316)
  t287 = extract<15:8>(v7316)
  t288 = extract<63:56>(v7519)
  t289 = extract<55:48>(v7519)
  t290 = extract<47:40>(v7519)
  t291 = extract<39:32>(v7519)
  t292 = extract<31:24>(v7519)
  t293 = extract<23:16>(v7519)
  t294 = extract<15:8>(v7519)
  t295 = extract<63:56>(v7666)
  t296 = extract<55:48>(v7666)
  t297 = extract<47:40>(v7666)
  t298 = extract<39:32>(v7666)
  t299 = extract<31:24>(v7666)
  t300 = extract<23:16>(v7666)
  t301 = extract<15:8>(v7666)
  t302 = extract<63:56>(v7996)
  t303 = extract<55:48>(v7996)
  t304 = extract<47:40>(v7996)
  t305 = extract<39:32>(v7996)
  t306 = extract<31:24>(v7996)
  t307 = extract<23:16>(v7996)
  t308 = extract<15:8>(v7996)
  t309 = extract<63:56>(v7954)
  t310 = extract<55:48>(v7954)
  t311 = extract<47:40>(v7954)
  t312 = extract<39:32>(v7954)
  t313 = extract<31:24>(v7954)
  t314 = extract<23:16>(v7954)
  t315 = extract<15:8>(v7954)
  t316 = extract<63:56>(v7988)
  t317 = extract<55:48>(v7988)
  t318 = extract<47:40>(v7988)
  t319 = extract<39:32>(v7988)
  t320 = extract<31:24>(v7988)
  t321 = extract<23:16>(v7988)
  t322 = extract<15:8>(v7988)
  t323 = (v7982 & v8131)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a5391: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a10387: mov rbp, rsp
    rbp = v2770;

    // 0x180a10391: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180a103a0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180a103af: sub rdi, rcx
    rdi = t1;

    // 0x180a103d1: setb r14b
    r14 = t2;

    // 0x180a103ec: mov r10, rsi
    r10 = v2869;

    // 0x180a103f3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180a1042d: or r9, rdx
    r9 = v2834;

    // 0x180a10430: imul rdi, r9
    rdi = v2809;

    // 0x180a1044b: mov rsi, r8
    rsi = v2984;

    // 0x180a10458: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a1045d: add rax, rsi
    rax = t3;

    // 0x180a10467: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180a1046f: add rax, rsi
    rax = t4;

    // 0x180a10497: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180a1049f: add rax, r8
    rax = t5;

    // 0x180a104a9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a104b4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a104c0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a104c9: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x180a104ce: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180a104dd: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180a104f8: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180a10504: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180a10510: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180a10529: mov r8, rdi
    r8 = v3234;

    // 0x180a1053b: mov r10, r8
    r10 = v3271;

    // 0x180a10542: or rsi, r10
    rsi = v3238;

    // 0x180a10545: mov r10, rdi
    r10 = v3234;

    // 0x180a10571: or r10, r11
    r10 = v3337;

    // 0x180a10585: mov esi, r14d
    rsi = t6;

    // 0x180a10588: mov rax, qword ptr [rbp - 0x10]
    rax = v2914;

    // 0x180a1058c: or sil, al
    rsi = t7;

    // 0x180a1058f: mov r14, rcx
    r14 = v2807;

    // 0x180a10599: imul r14, r8
    r14 = v3383;

    // 0x180a1059d: mov r11, rdi
    r11 = v3234;

    // 0x180a105b0: or r11, rbx
    r11 = v3362;

    // 0x180a105f7: imul r14, rdx
    r14 = v3482;

    // 0x180a105fe: imul r11, rdx
    r11 = v3446;

    // 0x180a10602: mov r14, rdx
    r14 = v2834;

    // 0x180a10626: mov r11, r10
    r11 = v3539;

    // 0x180a1063d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3156;

    // 0x180a10644: sub rsi, rcx
    rsi = t8;

    // 0x180a10647: imul rsi, r9
    rsi = v3588;

    // 0x180a1064b: imul r10, rdx
    r10 = v3578;

    // 0x180a10677: mov rsi, rcx
    rsi = v2807;

    // 0x180a1068d: imul r11, r8
    r11 = v3673;

    // 0x180a106be: imul rbx, r14
    rbx = v3712;

    // 0x180a106fd: imul r11, r14
    r11 = v3809;

    // 0x180a10749: imul r10, qword ptr [rbp - 0x18]
    r10 = v3880;

    // 0x180a1076e: imul r11, rax
    r11 = v3919;

    // 0x180a10798: mov rdx, r14
    rdx = v3524;

    // 0x180a1079b: imul rbx, r14
    rbx = v3958;

    // 0x180a107af: mov r13, qword ptr [rbp - 0x80]
    r13 = v3208;

    // 0x180a107b3: mov r11, r13
    r11 = v4005;

    // 0x180a107c6: imul rbx, r8
    rbx = v4019;

    // 0x180a10801: imul r14, rdx
    r14 = v4069;

    // 0x180a10805: mov rax, rdx
    rax = v3982;

    // 0x180a1080c: add rsi, r14
    rsi = v4095;

    // 0x180a1081d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3221;

    // 0x180a10821: mov rsi, r10
    rsi = v4133;

    // 0x180a10824: sub rsi, rcx
    rsi = t9;

    // 0x180a10827: imul rsi, r9
    rsi = v4137;

    // 0x180a1082b: mov rdx, qword ptr [rsi + rcx]
    rdx = v3625;

    // 0x180a10843: sub rcx, r10
    rcx = t10;

    // 0x180a10846: sub rcx, r9
    rcx = t11;

    // 0x180a10853: add rsi, rcx
    rsi = t12;

    // 0x180a10856: imul rsi, r8
    rsi = v4189;

    // 0x180a1086a: sub rcx, rsi
    rcx = t13;

    // 0x180a10877: add r8, rcx
    r8 = t14;

    // 0x180a1087a: add r9, r10
    r9 = t15;

    // 0x180a1087d: add r9, rsi
    r9 = t16;

    // 0x180a10880: imul r8, rax
    r8 = v4228;

    // 0x180a10884: add r9, r8
    r9 = t17;

    // 0x180a10891: mov rsi, r13
    rsi = v4005;

    // 0x180a10894: xor rsi, rax
    rsi = v4264;

    // 0x180a1089b: mov rcx, rsi
    rcx = v4275;

    // 0x180a108a2: mov rdx, rsi
    rdx = v4275;

    // 0x180a108b6: mov r11, r13
    r11 = v4005;

    // 0x180a108b9: xor r11, r10
    r11 = v4304;

    // 0x180a108c0: mov rcx, r11
    rcx = v4315;

    // 0x180a108c7: mov r8, r11
    r8 = v4315;

    // 0x180a108e9: mov r10, r13
    r10 = v4005;

    // 0x180a108ec: xor r10, rsi
    r10 = v4366;

    // 0x180a108f3: mov rcx, r10
    rcx = v4377;

    // 0x180a108fa: mov rax, r10
    rax = v4377;

    // 0x180a10918: mov r10, r13
    r10 = v4005;

    // 0x180a1091b: xor r10, rsi
    r10 = v4424;

    // 0x180a10922: mov rcx, r10
    rcx = v4435;

    // 0x180a10929: mov r11, r10
    r11 = v4435;

    // 0x180a1097f: mov r11, r13
    r11 = v4005;

    // 0x180a10982: xor r11, rsi
    r11 = v4544;

    // 0x180a10989: mov rcx, r11
    rcx = v4555;

    // 0x180a10990: mov r14, r11
    r14 = v4555;

    // 0x180a109c0: mov r11, rdi
    r11 = v3234;

    // 0x180a109c3: xor r11, rsi
    r11 = v4621;

    // 0x180a109ca: mov rcx, r11
    rcx = v4632;

    // 0x180a109d1: mov r8, r11
    r8 = v4632;

    // 0x180a109f3: mov r10, rdi
    r10 = v3234;

    // 0x180a109f6: xor r10, rsi
    r10 = v4690;

    // 0x180a109fd: mov rcx, r10
    rcx = v4701;

    // 0x180a10a04: mov r11, r10
    r11 = v4701;

    // 0x180a10a2f: mov r11, rdi
    r11 = v3234;

    // 0x180a10a32: xor r11, r10
    r11 = v4757;

    // 0x180a10a39: mov rcx, r11
    rcx = v4768;

    // 0x180a10a40: mov r14, r11
    r14 = v4768;

    // 0x180a10a65: mov r14, qword ptr [rbp - 0x18]
    r14 = v2869;

    // 0x180a10a79: sub r10, rax
    r10 = v4839;

    // 0x180a10a84: imul r10, rdx
    r10 = v4841;

    // 0x180a10a9c: mov r11, rdi
    r11 = v3234;

    // 0x180a10a9f: xor r11, rdx
    r11 = v4882;

    // 0x180a10aa6: mov rcx, r11
    rcx = v4893;

    // 0x180a10aad: mov r14, r11
    r14 = v4893;

    // 0x180a10adc: mov r11, rdx
    r11 = v4956;

    // 0x180a10aed: xor rdi, rdx
    rdi = v4976;

    // 0x180a10af4: mov rcx, rdi
    rcx = v4985;

    // 0x180a10afb: mov rsi, rdi
    rsi = v4985;

    // 0x180a10b0f: add r10, rax
    r10 = v4862;

    // 0x180a10b26: add rax, r10
    rax = v5032;

    // 0x180a10b33: mov rsi, r13
    rsi = v4005;

    // 0x180a10b36: xor rsi, rdx
    rsi = v5070;

    // 0x180a10b3d: mov rcx, rsi
    rcx = v5081;

    // 0x180a10b44: mov r10, rsi
    r10 = v5081;

    // 0x180a10b58: mov r8, r13
    r8 = v4005;

    // 0x180a10b5b: xor r8, rdi
    r8 = v5110;

    // 0x180a10b62: mov rcx, r8
    rcx = v5121;

    // 0x180a10b69: mov r11, r8
    r11 = v5121;

    // 0x180a10b9b: mov r11, r13
    r11 = v4005;

    // 0x180a10b9e: mov rdi, r13
    rdi = v4005;

    // 0x180a10ba1: xor rdi, rsi
    rdi = v5188;

    // 0x180a10ba8: mov rcx, rdi
    rcx = v5201;

    // 0x180a10baf: mov r8, rdi
    r8 = v5201;

    // 0x180a10bd3: mov r13, r15
    r13 = v2805;

    // 0x180a10bda: mov r14, qword ptr [rbp - 0x10]
    r14 = v2914;

    // 0x180a10bf6: imul rdi, rsi
    rdi = v5283;

    // 0x180a10c0a: mov r8, r11
    r8 = v5190;

    // 0x180a10c0d: mov rbx, r11
    rbx = v5190;

    // 0x180a10c10: xor r8, rsi
    r8 = v5317;

    // 0x180a10c17: mov rcx, r8
    rcx = v5330;

    // 0x180a10c1e: mov r11, r8
    r11 = v5330;

    // 0x180a10c60: mov r9, rbx
    r9 = v5321;

    // 0x180a10c63: xor r9, r8
    r9 = v5407;

    // 0x180a10c6a: mov rcx, r9
    rcx = v5418;

    // 0x180a10c71: mov r15, r9
    r15 = v5418;

    // 0x180a10c8e: mov rdx, r15
    rdx = v5478;

    // 0x180a10ca1: mov r10, r11
    r10 = v5403;

    // 0x180a10ca4: xor r10, r8
    r10 = v5503;

    // 0x180a10cab: mov rcx, r10
    rcx = v5514;

    // 0x180a10cb2: mov r14, r10
    r14 = v5514;

    // 0x180a10cda: mov r8, r11
    r8 = v5403;

    // 0x180a10cdd: xor r8, rdx
    r8 = v5564;

    // 0x180a10ce4: mov rcx, r8
    rcx = v5575;

    // 0x180a10ceb: mov r10, r8
    r10 = v5575;

    // 0x180a10d16: mov r14, r11
    r14 = v5403;

    // 0x180a10d19: xor r14, rdx
    r14 = v5631;

    // 0x180a10d20: mov rcx, r14
    rcx = v5642;

    // 0x180a10d2b: mov r12, r14
    r12 = v5642;

    // 0x180a10d53: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3982;

    // 0x180a10d5a: lea rdx, [rdi + r9]
    rdx = v5304;

    // 0x180a10d76: imul r14, rsi
    r14 = v5736;

    // 0x180a10d8b: mov rsi, r11
    rsi = v5403;

    // 0x180a10d8e: xor rsi, r12
    rsi = v5770;

    // 0x180a10d95: mov rcx, rsi
    rcx = v5781;

    // 0x180a10d9c: mov r13, rsi
    r13 = v5781;

    // 0x180a10dd8: mov r8, r11
    r8 = v5403;

    // 0x180a10ddb: xor r8, rsi
    r8 = v5863;

    // 0x180a10de2: mov rcx, r8
    rcx = v5874;

    // 0x180a10de9: mov rbx, r8
    rbx = v5874;

    // 0x180a10dfd: mov rcx, rbx
    rcx = v5914;

    // 0x180a10e06: sub rcx, r9
    rcx = v5931;

    // 0x180a10e34: add rcx, rax
    rcx = v5983;

    // 0x180a10e3b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3195;

    // 0x180a10e3f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3141;

    // 0x180a10e43: sub rsi, rdx
    rsi = t18;

    // 0x180a10e46: mov r8, qword ptr [rbp - 0x50]
    r8 = v4661;

    // 0x180a10e4a: mov rcx, r8
    rcx = v6026;

    // 0x180a10e51: add rdx, rcx
    rdx = v6014;

    // 0x180a10e54: sub r11, rdx
    r11 = t19;

    // 0x180a10e57: mov r10, rdx
    r10 = v6034;

    // 0x180a10e5a: mov rax, r11
    rax = v6042;

    // 0x180a10e5d: mov r9, qword ptr [rbp - 0x20]
    r9 = v4849;

    // 0x180a10e61: imul rax, r9
    rax = v6052;

    // 0x180a10e65: add rcx, rax
    rcx = v6056;

    // 0x180a10e68: sub rsi, rcx
    rsi = t20;

    // 0x180a10e6b: mov r14, qword ptr [rbp - 0x30]
    r14 = v4956;

    // 0x180a10e7d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3182;

    // 0x180a10e89: sub rdi, r10
    rdi = t21;

    // 0x180a10e8c: sub rdi, rax
    rdi = t22;

    // 0x180a10e8f: sub rdx, r10
    rdx = t23;

    // 0x180a10e92: sub rdx, rax
    rdx = t24;

    // 0x180a10e95: add rax, rsi
    rax = v6056;

    // 0x180a10e9c: sub rdi, rsi
    rdi = v6109;

    // 0x180a10e9f: sub rdx, rsi
    rdx = v6125;

    // 0x180a10ea2: mov rax, qword ptr [rbp - 0x38]
    rax = v4500;

    // 0x180a10eb6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5449;

    // 0x180a10ebe: add rsi, rax
    rsi = v6168;

    // 0x180a10ed5: mov rbx, rax
    rbx = v6223;

    // 0x180a10ee2: mov rsi, r8
    rsi = v6026;

    // 0x180a10ef3: add r15, rax
    r15 = v6241;

    // 0x180a10ef6: mov r8, r9
    r8 = v6054;

    // 0x180a10ef9: imul r15, r9
    r15 = v6243;

    // 0x180a10f11: mov r15, r14
    r15 = v6076;

    // 0x180a10f1f: sub rax, r9
    rax = v6268;

    // 0x180a10f2f: mov r9, qword ptr [rbp - 0x78]
    r9 = v5291;

    // 0x180a10f33: imul r14, r9
    r14 = v6313;

    // 0x180a10f59: sub rax, r14
    rax = v6338;

    // 0x180a10f69: mov r10, qword ptr [rbp - 0x10]
    r10 = v5744;

    // 0x180a10f6d: imul r14, r10
    r14 = v6381;

    // 0x180a10f9e: or r12, r10
    r12 = v6389;

    // 0x180a10fa1: mov r13, r12
    r13 = v6454;

    // 0x180a10fa4: mov r10, qword ptr [rbp - 0x48]
    r10 = v6133;

    // 0x180a10fa8: mov rax, qword ptr [rbp - 0x60]
    rax = v6050;

    // 0x180a10fac: add rax, r10
    rax = t25;

    // 0x180a10faf: sub r11, r10
    r11 = t26;

    // 0x180a10fb2: imul rdi, r9
    rdi = v6152;

    // 0x180a10fb6: mov r12, r9
    r12 = v6321;

    // 0x180a10fb9: add rax, rdi
    rax = t27;

    // 0x180a10fbc: sub rdx, rdi
    rdx = t28;

    // 0x180a10fbf: sub r11, rdi
    r11 = t29;

    // 0x180a10fc6: add rax, rdx
    rax = v6489;

    // 0x180a10fc9: sub r11, rdx
    r11 = v6505;

    // 0x180a10fcc: imul r11, r13
    r11 = v6525;

    // 0x180a10fd4: add r11, rax
    r11 = t30;

    // 0x180a10fd7: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x180a10fdb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5995;

    // 0x180a10ff0: mov r10, qword ptr [rbp - 0x100]
    r10 = v3015;

    // 0x180a10ff7: add r10, rcx
    r10 = t31;

    // 0x180a10ffa: mov rax, rsi
    rax = v6235;

    // 0x180a11001: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3036;

    // 0x180a11008: sub rdx, rax
    rdx = v6600;

    // 0x180a1100b: add rdx, rcx
    rdx = t32;

    // 0x180a1100e: mov rcx, rdx
    rcx = v6610;

    // 0x180a11011: mov r9, rdx
    r9 = v6610;

    // 0x180a11014: imul rcx, r8
    rcx = v6618;

    // 0x180a11018: lea rdx, [rax + rcx]
    rdx = v6622;

    // 0x180a1101c: sub r10, rdx
    r10 = t33;

    // 0x180a11029: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2805;

    // 0x180a11030: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2966;

    // 0x180a1103a: mov rsi, r11
    rsi = v6649;

    // 0x180a1103d: sub rsi, rdx
    rsi = t34;

    // 0x180a1104a: mov r14, qword ptr [rbp - 0x68]
    r14 = v2884;

    // 0x180a11052: sub r8, rdx
    r8 = t35;

    // 0x180a11059: sub rsi, r10
    rsi = v6659;

    // 0x180a11066: add rsi, rdx
    rsi = t36;

    // 0x180a11069: imul rsi, r12
    rsi = v6697;

    // 0x180a1106d: sub r8, rdi
    r8 = t37;

    // 0x180a11070: sub r8, r10
    r8 = v6709;

    // 0x180a11073: sub r8, rsi
    r8 = t38;

    // 0x180a11080: add rdx, r8
    rdx = t39;

    // 0x180a11083: add r10, rcx
    r10 = v6622;

    // 0x180a11086: sub r9, r10
    r9 = t40;

    // 0x180a11099: add rax, r15
    rax = v6769;

    // 0x180a1109c: add rax, r10
    rax = t41;

    // 0x180a1109f: sub r9, rsi
    r9 = t42;

    // 0x180a110a2: add rax, rsi
    rax = t43;

    // 0x180a110aa: sub r9, rdx
    r9 = v6793;

    // 0x180a110ad: add rax, rdx
    rax = v6801;

    // 0x180a110b0: imul r9, r13
    r9 = v6813;

    // 0x180a110b4: add rax, r9
    rax = t44;

    // 0x180a110b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x180a110c9: mov r10, qword ptr [rbp - 0x118]
    r10 = v3096;

    // 0x180a110d0: add r10, rcx
    r10 = t45;

    // 0x180a110d3: mov r9, qword ptr [rbp - 0x50]
    r9 = v4661;

    // 0x180a110db: mov r14, qword ptr [rbp - 0x128]
    r14 = v3075;

    // 0x180a110e2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3761;

    // 0x180a110ec: sub rcx, r9
    rcx = v6876;

    // 0x180a110fc: imul r8, qword ptr [rbp - 0x20]
    r8 = v6894;

    // 0x180a11101: lea rcx, [r9 + r8]
    rcx = v6902;

    // 0x180a11105: sub r10, rcx
    r10 = t46;

    // 0x180a1111a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3057;

    // 0x180a11124: mov rdx, rsi
    rdx = v6931;

    // 0x180a1112a: sub rdx, r10
    rdx = v6941;

    // 0x180a1113a: mov r13, r12
    r13 = v6487;

    // 0x180a1113d: imul rdx, r12
    rdx = v6959;

    // 0x180a1114b: mov r12, qword ptr [rbp - 0x68]
    r12 = v2884;

    // 0x180a11159: sub rax, r10
    rax = v6989;

    // 0x180a1116c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3781;

    // 0x180a11176: sub rax, r9
    rax = v7025;

    // 0x180a11181: sub rax, r10
    rax = v7041;

    // 0x180a11187: sub rax, rdi
    rax = v7061;

    // 0x180a111a1: mov r9, r12
    r9 = v6975;

    // 0x180a111ad: add rcx, r10
    rcx = v7107;

    // 0x180a111b3: add rcx, rdi
    rcx = v7123;

    // 0x180a111b6: imul r8, qword ptr [rbp - 0x10]
    r8 = v7079;

    // 0x180a111be: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x180a111ca: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3156;

    // 0x180a111db: add rbx, rcx
    rbx = t47;

    // 0x180a111de: add rbx, r14
    rbx = t48;

    // 0x180a111e1: mov r10, qword ptr [rbp - 0x50]
    r10 = v4661;

    // 0x180a111e5: mov rdx, r10
    rdx = v7184;

    // 0x180a111e8: or rdx, qword ptr [rbp - 0x20]
    rdx = v4849;

    // 0x180a111ec: mov r14, qword ptr [rbp - 0x30]
    r14 = v4956;

    // 0x180a111f0: or rdx, r14
    rdx = v7188;

    // 0x180a111f3: mov rcx, rdx
    rcx = v7197;

    // 0x180a111f6: imul rcx, rbx
    rcx = v7176;

    // 0x180a111fa: sub rsi, rcx
    rsi = t49;

    // 0x180a11207: add rsi, rdi
    rsi = t50;

    // 0x180a1120a: imul rsi, r13
    rsi = v7220;

    // 0x180a1121c: lea r8, [rcx + rsi]
    r8 = t51;

    // 0x180a11220: sub rdi, r8
    rdi = t52;

    // 0x180a11223: sub rdi, qword ptr [rbp - 0x98]
    rdi = t53;

    // 0x180a11234: add r9, rdi
    r9 = t54;

    // 0x180a11237: sub rbx, rcx
    rbx = t55;

    // 0x180a1123a: sub rbx, rsi
    rbx = t56;

    // 0x180a1123d: add rax, r8
    rax = t57;

    // 0x180a11240: mov r13, qword ptr [rbp - 0x18]
    r13 = v5449;

    // 0x180a11248: sub rbx, r9
    rbx = v7274;

    // 0x180a1124b: add rax, r9
    rax = v7282;

    // 0x180a1124e: imul rbx, qword ptr [rbp - 0x10]
    rbx = v7296;

    // 0x180a11253: add rax, rbx
    rax = t58;

    // 0x180a11268: mov rcx, r10
    rcx = v7184;

    // 0x180a1126f: mov r8, qword ptr [rbp - 0x138]
    r8 = v3128;

    // 0x180a11276: mov r9, qword ptr [rbp - 0x130]
    r9 = v3169;

    // 0x180a1127d: sub r9, r8
    r9 = t59;

    // 0x180a11284: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4149;

    // 0x180a1128b: sub r10, r8
    r10 = t60;

    // 0x180a1128e: sub r10, rcx
    r10 = v7361;

    // 0x180a11291: mov rsi, r10
    rsi = v7369;

    // 0x180a11294: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7377;

    // 0x180a11299: lea rdi, [rcx + r8]
    rdi = v7343;

    // 0x180a1129d: add rcx, rsi
    rcx = v7379;

    // 0x180a112a0: sub r9, rcx
    r9 = t61;

    // 0x180a112a7: add rsi, r9
    rsi = v7379;

    // 0x180a112aa: add r9, rcx
    r9 = v7385;

    // 0x180a112b7: imul rcx, r8
    rcx = t62;

    // 0x180a112bb: add rdi, rsi
    rdi = t63;

    // 0x180a112be: sub r10, rsi
    r10 = t64;

    // 0x180a112c1: sub rcx, r9
    rcx = t65;

    // 0x180a112c4: mov rsi, r9
    rsi = v7413;

    // 0x180a112c7: neg rsi
    rsi = t66;

    // 0x180a112ca: mov r9, qword ptr [rbp - 0x78]
    r9 = v5291;

    // 0x180a112ce: imul rsi, r9
    rsi = v7453;

    // 0x180a112d2: add rdi, rsi
    rdi = t67;

    // 0x180a112d5: sub rcx, rsi
    rcx = t68;

    // 0x180a112d8: sub r10, rsi
    r10 = t69;

    // 0x180a112db: mov r14, r13
    r14 = v7290;

    // 0x180a112e2: add rdi, rcx
    rdi = v7467;

    // 0x180a112e5: sub r10, rcx
    r10 = v7483;

    // 0x180a112e8: mov r13, qword ptr [rbp - 0x10]
    r13 = v6461;

    // 0x180a112ec: imul r10, r13
    r10 = v7505;

    // 0x180a112f0: add r10, rdi
    r10 = t70;

    // 0x180a112fb: mov r8, qword ptr [rbp - 0x148]
    r8 = v2792;

    // 0x180a1130c: add r8, rcx
    r8 = t71;

    // 0x180a1130f: add r8, qword ptr [rbp - 0x140]
    r8 = t72;

    // 0x180a11316: imul rdx, r8
    rdx = v7550;

    // 0x180a1131a: sub r11, rdx
    r11 = t73;

    // 0x180a11327: add r11, rcx
    r11 = t74;

    // 0x180a11339: imul r11, r9
    r11 = v7572;

    // 0x180a1133d: lea rsi, [rdx + r11]
    rsi = t75;

    // 0x180a11341: sub rcx, rsi
    rcx = t76;

    // 0x180a11344: sub rcx, qword ptr [rbp - 0x90]
    rcx = t77;

    // 0x180a11355: add rdi, rcx
    rdi = t78;

    // 0x180a11358: sub r8, rdx
    r8 = t79;

    // 0x180a1135b: sub r8, r11
    r8 = t80;

    // 0x180a1135e: add r15, rsi
    r15 = t81;

    // 0x180a11365: sub r8, rdi
    r8 = v7626;

    // 0x180a11368: add r15, rdi
    r15 = v7634;

    // 0x180a1136b: imul r8, r13
    r8 = v7646;

    // 0x180a1136f: add r15, r8
    r15 = t82;

    // 0x180a1137a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3208;

    // 0x180a1137e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3539;

    // 0x180a11395: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x180a113ab: or rdx, r14
    rdx = v7729;

    // 0x180a113ae: or rdx, qword ptr [rbp - 0x30]
    rdx = v7736;

    // 0x180a113b2: imul rdx, rcx
    rdx = v7699;

    // 0x180a113b6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4033;

    // 0x180a113c3: mov rsi, rcx
    rsi = v7764;

    // 0x180a113d3: imul rcx, r13
    rcx = v7776;

    // 0x180a113de: add rdx, rcx
    rdx = v7784;

    // 0x180a113e9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6194;

    // 0x180a11401: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7827;

    // 0x180a11410: add rax, qword ptr [rbp - 0xf8]
    rax = v3154;

    // 0x180a1141b: add rax, qword ptr [rbp - 0xd0]
    rax = v7862;

    // 0x180a11429: add rax, qword ptr [rbp - 0xc0]
    rax = v7878;

    // 0x180a11437: add rax, qword ptr [rbp - 0xb0]
    rax = v7894;

    // 0x180a11456: pop rbp
    rbp = v2057;

    // 0x1803959a9: mov rsp, r12
    rsp = v7151;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6548;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6833;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7143;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7316;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7519;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7666;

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
    rax = v7796;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7970;

    // 0x18014a178: mov rax, rcx
    rax = v7968;

    // 0x18014a185: mov rsi, rcx
    rsi = v7968;

    // 0x18014a188: imul rsi, r11
    rsi = t83;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8076;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t84;

    // 0x18014a193: mov rcx, rsi
    rcx = v8076;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t85;

    // 0x18014a19a: shr rdx, cl
    rdx = t86;

    // 0x18014a19d: xor rdx, rsi
    rdx = t87;

    // 0x18014a1a0: imul rdx, r11
    rdx = t88;

    // 0x18014a1a4: xor rdx, rax
    rdx = t89;

    // 0x18014a1b1: imul rax, rdx
    rax = t90;

    // 0x18014a1bf: xor rcx, rax
    rcx = t91;

    // 0x18014a1d1: imul rdx, rax
    rdx = t92;

    // 0x18014a1df: xor rsi, rdx
    rsi = t93;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8131;

    // 0x18014a1ea: mov rax, r11
    rax = v8161;

    // 0x18014a1ed: mul r10
    rax = t94;
    rdx = t95;

    // 0x18014a1f0: div r8
    rax = t96;
    rdx = t97;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee7f = t105;
    *(uint8_t*)0x7fff001fee7e = t106;
    *(uint8_t*)0x7fff001fee7d = t107;
    *(uint8_t*)0x7fff001fee7c = t108;
    *(uint8_t*)0x7fff001fee7b = t109;
    *(uint8_t*)0x7fff001fee7a = t110;
    *(uint8_t*)0x7fff001fee79 = t111;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001feebf = t119;
    *(uint8_t*)0x7fff001feebe = t120;
    *(uint8_t*)0x7fff001feebd = t121;
    *(uint8_t*)0x7fff001feebc = t122;
    *(uint8_t*)0x7fff001feebb = t123;
    *(uint8_t*)0x7fff001feeba = t124;
    *(uint8_t*)0x7fff001feeb9 = t125;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t126;
    *(uint8_t*)0x7fff001feec6 = t127;
    *(uint8_t*)0x7fff001feec5 = t128;
    *(uint8_t*)0x7fff001feec4 = t129;
    *(uint8_t*)0x7fff001feec3 = t130;
    *(uint8_t*)0x7fff001feec2 = t131;
    *(uint8_t*)0x7fff001feec1 = t132;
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
    *(uint8_t*)0x7fff001feee7 = t133;
    *(uint8_t*)0x7fff001feee6 = t134;
    *(uint8_t*)0x7fff001feee5 = t135;
    *(uint8_t*)0x7fff001feee4 = t136;
    *(uint8_t*)0x7fff001feee3 = t137;
    *(uint8_t*)0x7fff001feee2 = t138;
    *(uint8_t*)0x7fff001feee1 = t139;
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
    *(uint8_t*)0x7fff001feeff = t140;
    *(uint8_t*)0x7fff001feefe = t141;
    *(uint8_t*)0x7fff001feefd = t142;
    *(uint8_t*)0x7fff001feefc = t143;
    *(uint8_t*)0x7fff001feefb = t144;
    *(uint8_t*)0x7fff001feefa = t145;
    *(uint8_t*)0x7fff001feef9 = t146;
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
    *(uint8_t*)0x7fff001fef0f = t147;
    *(uint8_t*)0x7fff001fef0e = t148;
    *(uint8_t*)0x7fff001fef0d = t149;
    *(uint8_t*)0x7fff001fef0c = t150;
    *(uint8_t*)0x7fff001fef0b = t151;
    *(uint8_t*)0x7fff001fef0a = t152;
    *(uint8_t*)0x7fff001fef09 = t153;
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
    *(uint8_t*)0x7fff001fef37 = t154;
    *(uint8_t*)0x7fff001fef36 = t155;
    *(uint8_t*)0x7fff001fef35 = t156;
    *(uint8_t*)0x7fff001fef34 = t157;
    *(uint8_t*)0x7fff001fef33 = t158;
    *(uint8_t*)0x7fff001fef32 = t159;
    *(uint8_t*)0x7fff001fef31 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef7f = t168;
    *(uint8_t*)0x7fff001fef7e = t169;
    *(uint8_t*)0x7fff001fef7d = t170;
    *(uint8_t*)0x7fff001fef7c = t171;
    *(uint8_t*)0x7fff001fef7b = t172;
    *(uint8_t*)0x7fff001fef7a = t173;
    *(uint8_t*)0x7fff001fef79 = t174;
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
    *(uint8_t*)0x7fff001fefbf = t175;
    *(uint8_t*)0x7fff001fefbe = t176;
    *(uint8_t*)0x7fff001fefbd = t177;
    *(uint8_t*)0x7fff001fefbc = t178;
    *(uint8_t*)0x7fff001fefbb = t179;
    *(uint8_t*)0x7fff001fefba = t180;
    *(uint8_t*)0x7fff001fefb9 = t181;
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

    // 0x1803d1cbb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a53a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a53b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a10386: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a10399: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t182;
    *(uint8_t*)0x7fff001fecee = t183;
    *(uint8_t*)0x7fff001feced = t184;
    *(uint8_t*)0x7fff001fecec = t185;
    *(uint8_t*)0x7fff001feceb = t186;
    *(uint8_t*)0x7fff001fecea = t187;
    *(uint8_t*)0x7fff001fece9 = t188;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x180a103be: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1fc9c7b7a094bc94;

    // 0x180a103ce: cmp r15, rax
    *(bytes<0>*)<sym> = 0x92ff88da5d395323;

    // 0x180a103d5: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a103e5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x92ff88da5d395324;

    // 0x180a103ef: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x180a103fb: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2884;

    // 0x180a1040b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c17e8bc601764e8;

    // 0x180a10412: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2914;

    // 0x180a10423: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c17e8bc601764e7;

    // 0x180a10441: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2b;
    *(uint8_t*)0x7fff001feda6 = 0x9c;
    *(uint8_t*)0x7fff001feda5 = 0x5;
    *(uint8_t*)0x7fff001feda4 = 0xf;
    *(uint8_t*)0x7fff001feda3 = 0xdc;
    *(uint8_t*)0x7fff001feda2 = 0x84;
    *(uint8_t*)0x7fff001feda1 = 0x77;
    *(uint64_t*)0x7fff001feda0 = v2966;

    // 0x180a10451: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xd4;
    *(uint8_t*)0x7fff001fecf6 = 0x63;
    *(uint8_t*)0x7fff001fecf5 = 0x7a;
    *(uint8_t*)0x7fff001fecf4 = 0xf1;
    *(uint8_t*)0x7fff001fecf3 = 0x23;
    *(uint8_t*)0x7fff001fecf2 = 0x5b;
    *(uint8_t*)0x7fff001fecf1 = 0x98;
    *(uint64_t*)0x7fff001fecf0 = v2994;

    // 0x180a10460: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t189;
    *(uint8_t*)0x7fff001fed36 = t190;
    *(uint8_t*)0x7fff001fed35 = t191;
    *(uint8_t*)0x7fff001fed34 = t192;
    *(uint8_t*)0x7fff001fed33 = t193;
    *(uint8_t*)0x7fff001fed32 = t194;
    *(uint8_t*)0x7fff001fed31 = t195;
    *(uint64_t*)0x7fff001fed30 = v3015;

    // 0x180a10472: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t196;
    *(uint8_t*)0x7fff001fed2e = t197;
    *(uint8_t*)0x7fff001fed2d = t198;
    *(uint8_t*)0x7fff001fed2c = t199;
    *(uint8_t*)0x7fff001fed2b = t200;
    *(uint8_t*)0x7fff001fed2a = t201;
    *(uint8_t*)0x7fff001fed29 = t202;
    *(uint64_t*)0x7fff001fed28 = v3036;

    // 0x180a10486: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4b;
    *(uint8_t*)0x7fff001fed9e = 0xf2;
    *(uint8_t*)0x7fff001fed9d = 0xa9;
    *(uint8_t*)0x7fff001fed9c = 0x9b;
    *(uint8_t*)0x7fff001fed9b = 0xcf;
    *(uint8_t*)0x7fff001fed9a = 0x1c;
    *(uint8_t*)0x7fff001fed99 = 0xa6;
    *(uint64_t*)0x7fff001fed98 = v3057;

    // 0x180a10490: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xb4;
    *(uint8_t*)0x7fff001fed0e = 0xc;
    *(uint8_t*)0x7fff001fed0d = 0xd6;
    *(uint8_t*)0x7fff001fed0c = 0x65;
    *(uint8_t*)0x7fff001fed0b = 0x30;
    *(uint8_t*)0x7fff001fed0a = 0xc3;
    *(uint8_t*)0x7fff001fed09 = 0x69;
    *(uint64_t*)0x7fff001fed08 = v3075;

    // 0x180a104a2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t203;
    *(uint8_t*)0x7fff001fed1e = t204;
    *(uint8_t*)0x7fff001fed1d = t205;
    *(uint8_t*)0x7fff001fed1c = t206;
    *(uint8_t*)0x7fff001fed1b = t207;
    *(uint8_t*)0x7fff001fed1a = t208;
    *(uint8_t*)0x7fff001fed19 = t209;
    *(uint64_t*)0x7fff001fed18 = v3096;

    // 0x180a104ad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x4a;
    *(uint8_t*)0x7fff001fed96 = 0x19;
    *(uint8_t*)0x7fff001fed95 = 0x64;
    *(uint8_t*)0x7fff001fed94 = 0x9b;
    *(uint8_t*)0x7fff001fed93 = 0x98;
    *(uint8_t*)0x7fff001fed92 = 0xe9;
    *(uint8_t*)0x7fff001fed91 = 0x4b;
    *(uint64_t*)0x7fff001fed90 = v3115;

    // 0x180a104b9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t210;
    *(uint8_t*)0x7fff001fecfe = t211;
    *(uint8_t*)0x7fff001fecfd = t212;
    *(uint8_t*)0x7fff001fecfc = t213;
    *(uint8_t*)0x7fff001fecfb = t214;
    *(uint8_t*)0x7fff001fecfa = t215;
    *(uint8_t*)0x7fff001fecf9 = t216;
    *(uint64_t*)0x7fff001fecf8 = v3128;

    // 0x180a104c5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t217;
    *(uint8_t*)0x7fff001fedf6 = t218;
    *(uint8_t*)0x7fff001fedf5 = t219;
    *(uint8_t*)0x7fff001fedf4 = t220;
    *(uint8_t*)0x7fff001fedf3 = t221;
    *(uint8_t*)0x7fff001fedf2 = t222;
    *(uint8_t*)0x7fff001fedf1 = t223;
    *(uint64_t*)0x7fff001fedf0 = v3141;

    // 0x180a104d6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t224;
    *(uint8_t*)0x7fff001fedae = t225;
    *(uint8_t*)0x7fff001fedad = t226;
    *(uint8_t*)0x7fff001fedac = t227;
    *(uint8_t*)0x7fff001fedab = t228;
    *(uint8_t*)0x7fff001fedaa = t229;
    *(uint8_t*)0x7fff001feda9 = t230;
    *(uint64_t*)0x7fff001feda8 = v3156;

    // 0x180a104e5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t231;
    *(uint8_t*)0x7fff001fed06 = t232;
    *(uint8_t*)0x7fff001fed05 = t233;
    *(uint8_t*)0x7fff001fed04 = t234;
    *(uint8_t*)0x7fff001fed03 = t235;
    *(uint8_t*)0x7fff001fed02 = t236;
    *(uint8_t*)0x7fff001fed01 = t237;
    *(uint64_t*)0x7fff001fed00 = v3169;

    // 0x180a104f4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3182;

    // 0x180a10500: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t238;
    *(uint8_t*)0x7fff001fedd6 = t239;
    *(uint8_t*)0x7fff001fedd5 = t240;
    *(uint8_t*)0x7fff001fedd4 = t241;
    *(uint8_t*)0x7fff001fedd3 = t242;
    *(uint8_t*)0x7fff001fedd2 = t243;
    *(uint8_t*)0x7fff001fedd1 = t244;
    *(uint64_t*)0x7fff001fedd0 = v3195;

    // 0x180a1050c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3208;

    // 0x180a10518: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t245;
    *(uint8_t*)0x7fff001fee16 = t246;
    *(uint8_t*)0x7fff001fee15 = t247;
    *(uint8_t*)0x7fff001fee14 = t248;
    *(uint8_t*)0x7fff001fee13 = t249;
    *(uint8_t*)0x7fff001fee12 = t250;
    *(uint8_t*)0x7fff001fee11 = t251;
    *(uint64_t*)0x7fff001fee10 = v3221;

    // 0x180a10532: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a1054f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a10585: mov esi, r14d
    *(bytes<0>*)<sym> = t252;

    // 0x180a105a4: cmp rbx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a10605: mov qword ptr [r11 + rsi], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0xd;
    *(uint64_t*)0x18 = v3512;

    // 0x180a10629: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xfd;
    *(uint8_t*)0x7fff001fed26 = 0xd5;
    *(uint8_t*)0x7fff001fed25 = 0x10;
    *(uint8_t*)0x7fff001fed24 = 0x23;
    *(uint8_t*)0x7fff001fed23 = 0x26;
    *(uint8_t*)0x7fff001fed22 = 0x34;
    *(uint8_t*)0x7fff001fed21 = 0x42;
    *(uint64_t*)0x7fff001fed20 = v3539;

    // 0x180a1065c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xe;
    *(uint8_t*)0x7fff001fed16 = 0x5b;
    *(uint8_t*)0x7fff001fed15 = 0xd8;
    *(uint8_t*)0x7fff001fed14 = 0xae;
    *(uint8_t*)0x7fff001fed13 = 0x3e;
    *(uint8_t*)0x7fff001fed12 = 0xb7;
    *(uint8_t*)0x7fff001fed11 = 0xb3;
    *(uint64_t*)0x7fff001fed10 = v3606;

    // 0x180a10666: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7 = 0x46;
    *(uint8_t*)0x6 = 0x24;
    *(uint8_t*)0x5 = 0x79;
    *(uint8_t*)0x4 = 0x25;
    *(uint8_t*)0x3 = 0xd8;
    *(uint8_t*)0x2 = 0x2d;
    *(uint8_t*)0x1 = 0x12;
    *(uint64_t*)0x0 = v3625;

    // 0x180a106b4: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3154;

    // 0x180a106d2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x8c;
    *(uint8_t*)0x7fff001fed56 = 0xfd;
    *(uint8_t*)0x7fff001fed55 = 0x38;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x4;
    *(uint8_t*)0x7fff001fed52 = 0xeb;
    *(uint8_t*)0x7fff001fed51 = 0x2a;
    *(uint64_t*)0x7fff001fed50 = v3761;

    // 0x180a106e6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x50;
    *(uint8_t*)0x7fff001fed4e = 0x80;
    *(uint8_t*)0x7fff001fed4d = 0xc;
    *(uint8_t*)0x7fff001fed4c = 0x77;
    *(uint8_t*)0x7fff001fed4b = 0x54;
    *(uint8_t*)0x7fff001fed4a = 0x9e;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v3781;

    // 0x180a1071b: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x180330dcf = 0x0;
    *(uint8_t*)0x180330dce = 0x0;
    *(uint8_t*)0x180330dcd = 0x0;
    *(uint8_t*)0x180330dcc = 0x0;
    *(uint8_t*)0x180330dcb = 0xab;
    *(uint8_t*)0x180330dca = 0x71;
    *(uint8_t*)0x180330dc9 = 0xdc;
    *(uint64_t*)0x180330dc8 = v3831;

    // 0x180a107d7: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0xee;
    *(uint8_t*)0x7fff001fed45 = 0xd0;
    *(uint8_t*)0x7fff001fed44 = 0xc9;
    *(uint8_t*)0x7fff001fed43 = 0xb9;
    *(uint8_t*)0x7fff001fed42 = 0x4b;
    *(uint8_t*)0x7fff001fed41 = 0xb7;
    *(uint64_t*)0x7fff001fed40 = v4033;

    // 0x180a10808: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3982;

    // 0x180a10819: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x180330dd7 = 0x0;
    *(uint8_t*)0x180330dd6 = 0x0;
    *(uint8_t*)0x180330dd5 = 0x0;
    *(uint8_t*)0x180330dd4 = 0x0;
    *(uint8_t*)0x180330dd3 = 0x8c;
    *(uint8_t*)0x180330dd2 = 0xf3;
    *(uint8_t*)0x180330dd1 = 0x37;
    *(uint64_t*)0x180330dd0 = v4112;

    // 0x180a1082f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x46;
    *(uint8_t*)0x7fff001fed5e = 0x24;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0x25;
    *(uint8_t*)0x7fff001fed5b = 0xd8;
    *(uint8_t*)0x7fff001fed5a = 0x2d;
    *(uint8_t*)0x7fff001fed59 = 0x12;
    *(uint64_t*)0x7fff001fed58 = v4149;

    // 0x180a1095a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4500;

    // 0x180a109b0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd89465ae320e099d;

    // 0x180a109de: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4661;

    // 0x180a10a80: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4849;

    // 0x180a10acb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4aea6bb380445517;

    // 0x180a10adf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4956;

    // 0x180a10bd6: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xcc;
    *(uint8_t*)0x7fff001fedc6 = 0x84;
    *(uint8_t*)0x7fff001fedc5 = 0x35;
    *(uint8_t*)0x7fff001fedc4 = 0xa3;
    *(uint8_t*)0x7fff001fedc3 = 0xeb;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x61;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x180a10bf2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5291;

    // 0x180a10c41: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x310860c2c73e8fe9;

    // 0x180a10c80: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5449;

    // 0x180a10d27: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x180a10d72: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5744;

    // 0x180a10dc0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf262f5a12944641b;

    // 0x180a10e37: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x1c;
    *(uint8_t*)0x7fff001fee0e = 0x55;
    *(uint8_t*)0x7fff001fee0d = 0xae;
    *(uint8_t*)0x7fff001fee0c = 0x1b;
    *(uint8_t*)0x7fff001fee0b = 0xf3;
    *(uint8_t*)0x7fff001fee0a = 0xd2;
    *(uint8_t*)0x7fff001fee09 = 0x5a;
    *(uint64_t*)0x7fff001fee08 = v5995;

    // 0x180a10e85: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t253;
    *(uint8_t*)0x7fff001fedd6 = t254;
    *(uint8_t*)0x7fff001fedd5 = t255;
    *(uint8_t*)0x7fff001fedd4 = t256;
    *(uint8_t*)0x7fff001fedd3 = t257;
    *(uint8_t*)0x7fff001fedd2 = t258;
    *(uint8_t*)0x7fff001fedd1 = t259;
    *(uint64_t*)0x7fff001fedd0 = v6050;

    // 0x180a10e98: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t260;
    *(uint8_t*)0x7fff001fedee = t261;
    *(uint8_t*)0x7fff001feded = t262;
    *(uint8_t*)0x7fff001fedec = t263;
    *(uint8_t*)0x7fff001fedeb = t264;
    *(uint8_t*)0x7fff001fedea = t265;
    *(uint8_t*)0x7fff001fede9 = t266;
    *(uint64_t*)0x7fff001fede8 = v6133;

    // 0x180a10ec1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xcc;
    *(uint8_t*)0x7fff001fedf6 = 0xc2;
    *(uint8_t*)0x7fff001fedf5 = 0xe1;
    *(uint8_t*)0x7fff001fedf4 = 0x5;
    *(uint8_t*)0x7fff001fedf3 = 0xfc;
    *(uint8_t*)0x7fff001fedf2 = 0x65;
    *(uint8_t*)0x7fff001fedf1 = 0xcb;
    *(uint64_t*)0x7fff001fedf0 = v6194;

    // 0x180a10efd: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x8e;
    *(uint8_t*)0x7fff001fedfe = 0xe8;
    *(uint8_t*)0x7fff001fedfd = 0x1e;
    *(uint8_t*)0x7fff001fedfc = 0xf1;
    *(uint8_t*)0x7fff001fedfb = 0xce;
    *(uint8_t*)0x7fff001fedfa = 0x64;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v6253;

    // 0x180a10f18: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6288;

    // 0x180a10f37: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x21;
    *(uint8_t*)0x7fff001fed6e = 0xab;
    *(uint8_t*)0x7fff001fed6d = 0xb8;
    *(uint8_t*)0x7fff001fed6c = 0x99;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v6323;

    // 0x180a10f52: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6356;

    // 0x180a10f71: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x1b;
    *(uint8_t*)0x7fff001fed7e = 0xed;
    *(uint8_t*)0x7fff001fed7d = 0x17;
    *(uint8_t*)0x7fff001fed7c = 0x68;
    *(uint8_t*)0x7fff001fed7b = 0xef;
    *(uint8_t*)0x7fff001fed7a = 0x2;
    *(uint8_t*)0x7fff001fed79 = 0xe0;
    *(uint64_t*)0x7fff001fed78 = v6391;

    // 0x180a10f8c: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6424;

    // 0x180a10f97: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6439;

    // 0x180a10fd0: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6461;

    // 0x180a10fdf: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1c;
    *(uint8_t*)0x7fff001fee46 = 0x55;
    *(uint8_t*)0x7fff001fee45 = 0xae;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x5a;
    *(uint64_t*)0x7fff001fee40 = v6558;

    // 0x180a10fe2: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t267;
    *(uint8_t*)0x7fff001fee7e = t268;
    *(uint8_t*)0x7fff001fee7d = t269;
    *(uint8_t*)0x7fff001fee7c = t270;
    *(uint8_t*)0x7fff001fee7b = t271;
    *(uint8_t*)0x7fff001fee7a = t272;
    *(uint8_t*)0x7fff001fee79 = t273;
    *(uint64_t*)0x7fff001fee78 = v6548;

    // 0x180a110bb: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t274;
    *(uint8_t*)0x7fff001feebe = t275;
    *(uint8_t*)0x7fff001feebd = t276;
    *(uint8_t*)0x7fff001feebc = t277;
    *(uint8_t*)0x7fff001feebb = t278;
    *(uint8_t*)0x7fff001feeba = t279;
    *(uint8_t*)0x7fff001feeb9 = t280;
    *(uint64_t*)0x7fff001feeb8 = v6833;

    // 0x180a111c2: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xab;
    *(uint8_t*)0x7fff001feec2 = 0x71;
    *(uint8_t*)0x7fff001feec1 = 0xdc;
    *(uint64_t*)0x7fff001feec0 = v7143;

    // 0x180a11256: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t281;
    *(uint8_t*)0x7fff001feee6 = t282;
    *(uint8_t*)0x7fff001feee5 = t283;
    *(uint8_t*)0x7fff001feee4 = t284;
    *(uint8_t*)0x7fff001feee3 = t285;
    *(uint8_t*)0x7fff001feee2 = t286;
    *(uint8_t*)0x7fff001feee1 = t287;
    *(uint64_t*)0x7fff001feee0 = v7316;

    // 0x180a112f3: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t288;
    *(uint8_t*)0x7fff001fef0e = t289;
    *(uint8_t*)0x7fff001fef0d = t290;
    *(uint8_t*)0x7fff001fef0c = t291;
    *(uint8_t*)0x7fff001fef0b = t292;
    *(uint8_t*)0x7fff001fef0a = t293;
    *(uint8_t*)0x7fff001fef09 = t294;
    *(uint64_t*)0x7fff001fef08 = v7519;

    // 0x180a11372: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t295;
    *(uint8_t*)0x7fff001fef36 = t296;
    *(uint8_t*)0x7fff001fef35 = t297;
    *(uint8_t*)0x7fff001fef34 = t298;
    *(uint8_t*)0x7fff001fef33 = t299;
    *(uint8_t*)0x7fff001fef32 = t300;
    *(uint8_t*)0x7fff001fef31 = t301;
    *(uint64_t*)0x7fff001fef30 = v7666;

    // 0x180a113e1: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x8c;
    *(uint8_t*)0x7fff001fefb2 = 0xf3;
    *(uint8_t*)0x7fff001fefb1 = 0x37;
    *(uint64_t*)0x7fff001fefb0 = v7796;

    // 0x180a11408: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xf;
    *(uint8_t*)0x7fff001fefdd = 0xc6;
    *(uint8_t*)0x7fff001fefdc = 0x5e;
    *(uint8_t*)0x7fff001fefdb = 0xc8;
    *(uint8_t*)0x7fff001fefda = 0x4f;
    *(uint8_t*)0x7fff001fefd9 = 0x14;
    *(uint64_t*)0x7fff001fefd8 = v7835;

    // 0x1803959ac: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1803959b1;

    // 0x1803959b9: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1803959be;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t302;
    *(uint8_t*)0x7fff001feff6 = t303;
    *(uint8_t*)0x7fff001feff5 = t304;
    *(uint8_t*)0x7fff001feff4 = t305;
    *(uint8_t*)0x7fff001feff3 = t306;
    *(uint8_t*)0x7fff001feff2 = t307;
    *(uint8_t*)0x7fff001feff1 = t308;
    *(uint64_t*)0x7fff001feff0 = v7996;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t309;
    *(uint8_t*)0x7fff001fefee = t310;
    *(uint8_t*)0x7fff001fefed = t311;
    *(uint8_t*)0x7fff001fefec = t312;
    *(uint8_t*)0x7fff001fefeb = t313;
    *(uint8_t*)0x7fff001fefea = t314;
    *(uint8_t*)0x7fff001fefe9 = t315;
    *(uint64_t*)0x7fff001fefe8 = v7954;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t316;
    *(uint8_t*)0x7fff001fefe6 = t317;
    *(uint8_t*)0x7fff001fefe5 = t318;
    *(uint8_t*)0x7fff001fefe4 = t319;
    *(uint8_t*)0x7fff001fefe3 = t320;
    *(uint8_t*)0x7fff001fefe2 = t321;
    *(uint8_t*)0x7fff001fefe1 = t322;
    *(uint64_t*)0x7fff001fefe0 = v7988;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7982;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t323;
```
