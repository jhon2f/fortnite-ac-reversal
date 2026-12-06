# Devirtualized pseudocode — chain bdll_1803be471

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803be471` |
| seed | `0x691d8a2d42d2059a` |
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
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x856c474cc3ea69fc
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
    t7 = concat(extract<63:8>(v3370), 0x0)
    t8 = (v3586 - v2807)
    t9 = (v4135 - v2807)
   t10 = (v2807 - v4133)
   t11 = (v4171 - v4164)
   t12 = (v4187 + v4179)
   t13 = (v4164 + v4133)
   t14 = (v6016 - v6014)
   t15 = -(v6034)
   t16 = (v6018 - v6060)
   t17 = (v6084 - v6050)
   t18 = (v6101 - v6056)
   t19 = (v6086 - v6050)
   t20 = (v6117 - v6056)
   t21 = (v6465 + v6463)
   t22 = (v6042 - v6463)
   t23 = (v6584 + v6582)
   t24 = (v6602 + v6582)
   t25 = (v6586 - v6626)
   t26 = (v6657 - v6626)
   t27 = (v6671 - v6626)
   t28 = (v6687 + v6695)
   t29 = (v6675 - v6647)
   t30 = (v6733 + v6725)
   t31 = (v6620 - v6743)
   t32 = (v6777 + v6743)
   t33 = (v6856 + v6854)
   t34 = (v6858 - v6906)
   t35 = (v7164 + v7166)
   t36 = (v7168 + v6872)
   t37 = (v6931 - v7206)
   t38 = (v7210 + v7218)
   t39 = (v7234 - v7238)
   t40 = (v7240 - v3057)
   t41 = (v7256 + v7248)
   t42 = (v7176 - v7206)
   t43 = (v7099 + v7238)
   t44 = (v7345 - v7343)
   t45 = (v7359 - v7343)
   t46 = (v7347 - v7385)
   t47 = (v7421 * v7343)
   t48 = (v7383 + v7405)
   t49 = (v7369 - v7405)
   t50 = (v7423 - v7413)
   t51 = -(v7451)
   t52 = (v7538 + v7540)
   t53 = (v7542 + v2994)
   t54 = (v6649 - v7558)
   t55 = (v7562 + v7570)
   t56 = (v7582 - v7590)
   t57 = (v7592 - v2966)
   t58 = (v7608 + v7600)
   t59 = (v7550 - v7558)
   t60 = (v6769 + v7590)
   t61 = (v8074 * v8072)
   t62 = (v8080 >> 0x20)
   t63 = (v8089 >> 0x3c)
   t64 = (v8082 >> (zext<64>(extract<7:0>(v8091)) & 0x3f))
   t65 = (v8098 ^ v8076)
   t66 = (v8105 * v8072)
   t67 = (v8112 ^ v8070)
   t68 = (v8123 * v8116)
   t69 = (v8129 ^ v8125)
   t70 = (v8116 * v8146)
   t71 = (v8152 ^ v8148)
   t72 = (v8171 * v8068)
   t73 = extract<127:64>((zext<?>(v8171) * 0x2a4238fc))
   t74 = extract<63:0>(bvudiv(concat(v8174, v8173), zext<?>(v7960)))
   t75 = extract<63:0>(bvurem(concat(v8174, v8173), zext<?>(v7960)))
   t76 = extract<63:56>(v2059)
   t77 = extract<55:48>(v2059)
   t78 = extract<47:40>(v2059)
   t79 = extract<39:32>(v2059)
   t80 = extract<31:24>(v2059)
   t81 = extract<23:16>(v2059)
   t82 = extract<15:8>(v2059)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2056)
   t91 = extract<55:48>(v2056)
   t92 = extract<47:40>(v2056)
   t93 = extract<39:32>(v2056)
   t94 = extract<31:24>(v2056)
   t95 = extract<23:16>(v2056)
   t96 = extract<15:8>(v2056)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2049)
  t105 = extract<55:48>(v2049)
  t106 = extract<47:40>(v2049)
  t107 = extract<39:32>(v2049)
  t108 = extract<31:24>(v2049)
  t109 = extract<23:16>(v2049)
  t110 = extract<15:8>(v2049)
  t111 = extract<63:56>(v2055)
  t112 = extract<55:48>(v2055)
  t113 = extract<47:40>(v2055)
  t114 = extract<39:32>(v2055)
  t115 = extract<31:24>(v2055)
  t116 = extract<23:16>(v2055)
  t117 = extract<15:8>(v2055)
  t118 = extract<63:56>(v2054)
  t119 = extract<55:48>(v2054)
  t120 = extract<47:40>(v2054)
  t121 = extract<39:32>(v2054)
  t122 = extract<31:24>(v2054)
  t123 = extract<23:16>(v2054)
  t124 = extract<15:8>(v2054)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2247)
  t133 = extract<55:48>(v2247)
  t134 = extract<47:40>(v2247)
  t135 = extract<39:32>(v2247)
  t136 = extract<31:24>(v2247)
  t137 = extract<23:16>(v2247)
  t138 = extract<15:8>(v2247)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2053)
  t147 = extract<55:48>(v2053)
  t148 = extract<47:40>(v2053)
  t149 = extract<39:32>(v2053)
  t150 = extract<31:24>(v2053)
  t151 = extract<23:16>(v2053)
  t152 = extract<15:8>(v2053)
  t153 = extract<63:56>(v2057)
  t154 = extract<55:48>(v2057)
  t155 = extract<47:40>(v2057)
  t156 = extract<39:32>(v2057)
  t157 = extract<31:24>(v2057)
  t158 = extract<23:16>(v2057)
  t159 = extract<15:8>(v2057)
  t160 = extract<63:56>(v2792)
  t161 = extract<55:48>(v2792)
  t162 = extract<47:40>(v2792)
  t163 = extract<39:32>(v2792)
  t164 = extract<31:24>(v2792)
  t165 = extract<23:16>(v2792)
  t166 = extract<15:8>(v2792)
  t167 = extract<63:56>(v3015)
  t168 = extract<55:48>(v3015)
  t169 = extract<47:40>(v3015)
  t170 = extract<39:32>(v3015)
  t171 = extract<31:24>(v3015)
  t172 = extract<23:16>(v3015)
  t173 = extract<15:8>(v3015)
  t174 = extract<63:56>(v3036)
  t175 = extract<55:48>(v3036)
  t176 = extract<47:40>(v3036)
  t177 = extract<39:32>(v3036)
  t178 = extract<31:24>(v3036)
  t179 = extract<23:16>(v3036)
  t180 = extract<15:8>(v3036)
  t181 = extract<63:56>(v3096)
  t182 = extract<55:48>(v3096)
  t183 = extract<47:40>(v3096)
  t184 = extract<39:32>(v3096)
  t185 = extract<31:24>(v3096)
  t186 = extract<23:16>(v3096)
  t187 = extract<15:8>(v3096)
  t188 = extract<63:56>(v3128)
  t189 = extract<55:48>(v3128)
  t190 = extract<47:40>(v3128)
  t191 = extract<39:32>(v3128)
  t192 = extract<31:24>(v3128)
  t193 = extract<23:16>(v3128)
  t194 = extract<15:8>(v3128)
  t195 = extract<63:56>(v3141)
  t196 = extract<55:48>(v3141)
  t197 = extract<47:40>(v3141)
  t198 = extract<39:32>(v3141)
  t199 = extract<31:24>(v3141)
  t200 = extract<23:16>(v3141)
  t201 = extract<15:8>(v3141)
  t202 = extract<63:56>(v3156)
  t203 = extract<55:48>(v3156)
  t204 = extract<47:40>(v3156)
  t205 = extract<39:32>(v3156)
  t206 = extract<31:24>(v3156)
  t207 = extract<23:16>(v3156)
  t208 = extract<15:8>(v3156)
  t209 = extract<63:56>(v3169)
  t210 = extract<55:48>(v3169)
  t211 = extract<47:40>(v3169)
  t212 = extract<39:32>(v3169)
  t213 = extract<31:24>(v3169)
  t214 = extract<23:16>(v3169)
  t215 = extract<15:8>(v3169)
  t216 = extract<63:56>(v3195)
  t217 = extract<55:48>(v3195)
  t218 = extract<47:40>(v3195)
  t219 = extract<39:32>(v3195)
  t220 = extract<31:24>(v3195)
  t221 = extract<23:16>(v3195)
  t222 = extract<15:8>(v3195)
  t223 = extract<63:56>(v3221)
  t224 = extract<55:48>(v3221)
  t225 = extract<47:40>(v3221)
  t226 = extract<39:32>(v3221)
  t227 = extract<31:24>(v3221)
  t228 = extract<23:16>(v3221)
  t229 = extract<15:8>(v3221)
  t230 = extract<31:0>(v2846)
  t231 = extract<63:56>(v6050)
  t232 = extract<55:48>(v6050)
  t233 = extract<47:40>(v6050)
  t234 = extract<39:32>(v6050)
  t235 = extract<31:24>(v6050)
  t236 = extract<23:16>(v6050)
  t237 = extract<15:8>(v6050)
  t238 = extract<63:56>(v6133)
  t239 = extract<55:48>(v6133)
  t240 = extract<47:40>(v6133)
  t241 = extract<39:32>(v6133)
  t242 = extract<31:24>(v6133)
  t243 = extract<23:16>(v6133)
  t244 = extract<15:8>(v6133)
  t245 = extract<63:56>(v6548)
  t246 = extract<55:48>(v6548)
  t247 = extract<47:40>(v6548)
  t248 = extract<39:32>(v6548)
  t249 = extract<31:24>(v6548)
  t250 = extract<23:16>(v6548)
  t251 = extract<15:8>(v6548)
  t252 = extract<63:56>(v6833)
  t253 = extract<55:48>(v6833)
  t254 = extract<47:40>(v6833)
  t255 = extract<39:32>(v6833)
  t256 = extract<31:24>(v6833)
  t257 = extract<23:16>(v6833)
  t258 = extract<15:8>(v6833)
  t259 = extract<63:56>(v7316)
  t260 = extract<55:48>(v7316)
  t261 = extract<47:40>(v7316)
  t262 = extract<39:32>(v7316)
  t263 = extract<31:24>(v7316)
  t264 = extract<23:16>(v7316)
  t265 = extract<15:8>(v7316)
  t266 = extract<63:56>(v7519)
  t267 = extract<55:48>(v7519)
  t268 = extract<47:40>(v7519)
  t269 = extract<39:32>(v7519)
  t270 = extract<31:24>(v7519)
  t271 = extract<23:16>(v7519)
  t272 = extract<15:8>(v7519)
  t273 = extract<63:56>(v7666)
  t274 = extract<55:48>(v7666)
  t275 = extract<47:40>(v7666)
  t276 = extract<39:32>(v7666)
  t277 = extract<31:24>(v7666)
  t278 = extract<23:16>(v7666)
  t279 = extract<15:8>(v7666)
  t280 = extract<63:56>(v7996)
  t281 = extract<55:48>(v7996)
  t282 = extract<47:40>(v7996)
  t283 = extract<39:32>(v7996)
  t284 = extract<31:24>(v7996)
  t285 = extract<23:16>(v7996)
  t286 = extract<15:8>(v7996)
  t287 = extract<63:56>(v7954)
  t288 = extract<55:48>(v7954)
  t289 = extract<47:40>(v7954)
  t290 = extract<39:32>(v7954)
  t291 = extract<31:24>(v7954)
  t292 = extract<23:16>(v7954)
  t293 = extract<15:8>(v7954)
  t294 = extract<63:56>(v7988)
  t295 = extract<55:48>(v7988)
  t296 = extract<47:40>(v7988)
  t297 = extract<39:32>(v7988)
  t298 = extract<31:24>(v7988)
  t299 = extract<23:16>(v7988)
  t300 = extract<15:8>(v7988)
  t301 = (v7982 & v8131)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f00c14: mov rax, qword ptr [r12]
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
    r9 = v2946;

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

    // 0x180a1059d: mov r11, rdi
    r11 = v3234;

    // 0x180a105b0: or r11, rbx
    r11 = v3362;

    // 0x180a105b6: lea rsi, [r14 + r10]
    rsi = v3351;

    // 0x180a105ba: sub r11, r14
    r11 = v3436;

    // 0x180a105fb: add rbx, r14
    rbx = v3500;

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

    // 0x180a10663: add r10, rdx
    r10 = v3606;

    // 0x180a10677: mov rsi, rcx
    rsi = v2807;

    // 0x180a106a1: sub rsi, r11
    rsi = v3694;

    // 0x180a106bb: add r10, r11
    r10 = v3720;

    // 0x180a106c2: add r10, rbx
    r10 = v3739;

    // 0x180a1070e: add rsi, r11
    rsi = v3823;

    // 0x180a10749: imul r10, qword ptr [rbp - 0x18]
    r10 = v3880;

    // 0x180a10782: sub rsi, r11
    rsi = v3940;

    // 0x180a10795: add r10, r11
    r10 = v3966;

    // 0x180a10798: mov rdx, r14
    rdx = v3524;

    // 0x180a1079f: add r10, rbx
    r10 = v3974;

    // 0x180a107af: mov r13, qword ptr [rbp - 0x80]
    r13 = v3208;

    // 0x180a107b3: mov r11, r13
    r11 = v4005;

    // 0x180a107e1: sub r11, rbx
    r11 = v4051;

    // 0x180a107f1: add rbx, rsi
    rbx = v3998;

    // 0x180a10805: mov rax, rdx
    rax = v3982;

    // 0x180a1080c: add rsi, r14
    rsi = v4087;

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

    // 0x180a1086a: sub rcx, rsi
    rcx = v4210;

    // 0x180a1087a: add r9, r10
    r9 = t13;

    // 0x180a1087d: add r9, rsi
    r9 = v4236;

    // 0x180a10884: add r9, r8
    r9 = v4244;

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

    // 0x180a10c94: sub rdx, rdi
    rdx = v5487;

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

    // 0x180a10d5e: add rdx, rax
    rdx = v5062;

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

    // 0x180a10e03: sub rcx, rdi
    rcx = v5923;

    // 0x180a10e06: sub rcx, r9
    rcx = v5931;

    // 0x180a10e09: sub rcx, r14
    rcx = v5939;

    // 0x180a10e20: add rdx, r14
    rdx = v5965;

    // 0x180a10e34: add rcx, rax
    rcx = v5983;

    // 0x180a10e3b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3195;

    // 0x180a10e3f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3141;

    // 0x180a10e43: sub rsi, rdx
    rsi = t14;

    // 0x180a10e46: mov r8, qword ptr [rbp - 0x50]
    r8 = v4661;

    // 0x180a10e4a: mov rcx, r8
    rcx = v6026;

    // 0x180a10e51: add rdx, rcx
    rdx = v6014;

    // 0x180a10e54: sub r11, rdx
    r11 = t15;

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
    rsi = t16;

    // 0x180a10e6b: mov r14, qword ptr [rbp - 0x30]
    r14 = v4956;

    // 0x180a10e7d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3182;

    // 0x180a10e89: sub rdi, r10
    rdi = t17;

    // 0x180a10e8c: sub rdi, rax
    rdi = t18;

    // 0x180a10e8f: sub rdx, r10
    rdx = t19;

    // 0x180a10e92: sub rdx, rax
    rdx = t20;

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

    // 0x180a10f3e: sub rax, r14
    rax = v6303;

    // 0x180a10f59: sub rax, r14
    rax = v6338;

    // 0x180a10f69: mov r10, qword ptr [rbp - 0x10]
    r10 = v5744;

    // 0x180a10f78: sub rax, r14
    rax = v6371;

    // 0x180a10f9e: or r12, r10
    r12 = v6389;

    // 0x180a10fa1: mov r13, r12
    r13 = v6454;

    // 0x180a10fa4: mov r10, qword ptr [rbp - 0x48]
    r10 = v6133;

    // 0x180a10fa8: mov rax, qword ptr [rbp - 0x60]
    rax = v6050;

    // 0x180a10fac: add rax, r10
    rax = t21;

    // 0x180a10faf: sub r11, r10
    r11 = t22;

    // 0x180a10fb6: mov r12, r9
    r12 = v6321;

    // 0x180a10fb9: add rax, rdi
    rax = v6467;

    // 0x180a10fbc: sub rdx, rdi
    rdx = v6160;

    // 0x180a10fbf: sub r11, rdi
    r11 = v6475;

    // 0x180a10fc6: add rax, rdx
    rax = v6489;

    // 0x180a10fc9: sub r11, rdx
    r11 = v6505;

    // 0x180a10fd4: add r11, rax
    r11 = v6517;

    // 0x180a10fd7: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x180a10fdb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5995;

    // 0x180a10ff0: mov r10, qword ptr [rbp - 0x100]
    r10 = v3015;

    // 0x180a10ff7: add r10, rcx
    r10 = t23;

    // 0x180a10ffa: mov rax, rsi
    rax = v6235;

    // 0x180a11001: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3036;

    // 0x180a11008: sub rdx, rax
    rdx = v6600;

    // 0x180a1100b: add rdx, rcx
    rdx = t24;

    // 0x180a1100e: mov rcx, rdx
    rcx = v6610;

    // 0x180a11011: mov r9, rdx
    r9 = v6610;

    // 0x180a11014: imul rcx, r8
    rcx = v6618;

    // 0x180a11018: lea rdx, [rax + rcx]
    rdx = v6622;

    // 0x180a1101c: sub r10, rdx
    r10 = t25;

    // 0x180a11029: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2805;

    // 0x180a11030: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2966;

    // 0x180a1103a: mov rsi, r11
    rsi = v6649;

    // 0x180a1103d: sub rsi, rdx
    rsi = t26;

    // 0x180a1104a: mov r14, qword ptr [rbp - 0x68]
    r14 = v2884;

    // 0x180a11052: sub r8, rdx
    r8 = t27;

    // 0x180a11059: sub rsi, r10
    rsi = v6659;

    // 0x180a11066: add rsi, rdx
    rsi = t28;

    // 0x180a1106d: sub r8, rdi
    r8 = t29;

    // 0x180a11070: sub r8, r10
    r8 = v6709;

    // 0x180a11073: sub r8, rsi
    r8 = v6717;

    // 0x180a11080: add rdx, r8
    rdx = t30;

    // 0x180a11083: add r10, rcx
    r10 = v6622;

    // 0x180a11086: sub r9, r10
    r9 = t31;

    // 0x180a11099: add rax, r15
    rax = v6769;

    // 0x180a1109c: add rax, r10
    rax = t32;

    // 0x180a1109f: sub r9, rsi
    r9 = v6751;

    // 0x180a110a2: add rax, rsi
    rax = v6785;

    // 0x180a110aa: sub r9, rdx
    r9 = v6793;

    // 0x180a110ad: add rax, rdx
    rax = v6801;

    // 0x180a110b4: add rax, r9
    rax = v6821;

    // 0x180a110b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x180a110c9: mov r10, qword ptr [rbp - 0x118]
    r10 = v3096;

    // 0x180a110d0: add r10, rcx
    r10 = t33;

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
    r10 = t34;

    // 0x180a1111a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3057;

    // 0x180a11124: mov rdx, rsi
    rdx = v6931;

    // 0x180a1112a: sub rdx, r10
    rdx = v6941;

    // 0x180a1113a: mov r13, r12
    r13 = v6487;

    // 0x180a1114b: mov r12, qword ptr [rbp - 0x68]
    r12 = v2884;

    // 0x180a11159: sub rax, r10
    rax = v6989;

    // 0x180a1115c: sub rax, rdx
    rax = v6997;

    // 0x180a1116c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3781;

    // 0x180a11176: sub rax, r9
    rax = v7025;

    // 0x180a11181: sub rax, r10
    rax = v7041;

    // 0x180a11184: sub rax, rdx
    rax = v7053;

    // 0x180a11187: sub rax, rdi
    rax = v7061;

    // 0x180a111a1: mov r9, r12
    r9 = v6975;

    // 0x180a111ad: add rcx, r10
    rcx = v7107;

    // 0x180a111b0: add rcx, rdx
    rcx = v7115;

    // 0x180a111b3: add rcx, rdi
    rcx = v7123;

    // 0x180a111bb: add rcx, r8
    rcx = v7131;

    // 0x180a111be: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x180a111ca: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3156;

    // 0x180a111db: add rbx, rcx
    rbx = t35;

    // 0x180a111de: add rbx, r14
    rbx = t36;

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
    rsi = t37;

    // 0x180a11207: add rsi, rdi
    rsi = t38;

    // 0x180a1121c: lea r8, [rcx + rsi]
    r8 = v7206;

    // 0x180a11220: sub rdi, r8
    rdi = t39;

    // 0x180a11223: sub rdi, qword ptr [rbp - 0x98]
    rdi = t40;

    // 0x180a11234: add r9, rdi
    r9 = t41;

    // 0x180a11237: sub rbx, rcx
    rbx = t42;

    // 0x180a1123a: sub rbx, rsi
    rbx = v7266;

    // 0x180a1123d: add rax, r8
    rax = t43;

    // 0x180a11240: mov r13, qword ptr [rbp - 0x18]
    r13 = v5449;

    // 0x180a11248: sub rbx, r9
    rbx = v7274;

    // 0x180a1124b: add rax, r9
    rax = v7282;

    // 0x180a11253: add rax, rbx
    rax = v7304;

    // 0x180a11268: mov rcx, r10
    rcx = v7184;

    // 0x180a1126f: mov r8, qword ptr [rbp - 0x138]
    r8 = v3128;

    // 0x180a11276: mov r9, qword ptr [rbp - 0x130]
    r9 = v3169;

    // 0x180a1127d: sub r9, r8
    r9 = t44;

    // 0x180a11284: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4149;

    // 0x180a1128b: sub r10, r8
    r10 = t45;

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
    r9 = t46;

    // 0x180a112a7: add rsi, r9
    rsi = v7379;

    // 0x180a112aa: add r9, rcx
    r9 = v7385;

    // 0x180a112b7: imul rcx, r8
    rcx = t47;

    // 0x180a112bb: add rdi, rsi
    rdi = t48;

    // 0x180a112be: sub r10, rsi
    r10 = t49;

    // 0x180a112c1: sub rcx, r9
    rcx = t50;

    // 0x180a112c4: mov rsi, r9
    rsi = v7413;

    // 0x180a112c7: neg rsi
    rsi = t51;

    // 0x180a112ca: mov r9, qword ptr [rbp - 0x78]
    r9 = v5291;

    // 0x180a112d2: add rdi, rsi
    rdi = v7427;

    // 0x180a112d5: sub rcx, rsi
    rcx = v7443;

    // 0x180a112d8: sub r10, rsi
    r10 = v7435;

    // 0x180a112db: mov r14, r13
    r14 = v7290;

    // 0x180a112e2: add rdi, rcx
    rdi = v7467;

    // 0x180a112e5: sub r10, rcx
    r10 = v7483;

    // 0x180a112e8: mov r13, qword ptr [rbp - 0x10]
    r13 = v6461;

    // 0x180a112f0: add r10, rdi
    r10 = v7497;

    // 0x180a112fb: mov r8, qword ptr [rbp - 0x148]
    r8 = v2792;

    // 0x180a1130c: add r8, rcx
    r8 = t52;

    // 0x180a1130f: add r8, qword ptr [rbp - 0x140]
    r8 = t53;

    // 0x180a11316: imul rdx, r8
    rdx = v7550;

    // 0x180a1131a: sub r11, rdx
    r11 = t54;

    // 0x180a11327: add r11, rcx
    r11 = t55;

    // 0x180a1133d: lea rsi, [rdx + r11]
    rsi = v7558;

    // 0x180a11341: sub rcx, rsi
    rcx = t56;

    // 0x180a11344: sub rcx, qword ptr [rbp - 0x90]
    rcx = t57;

    // 0x180a11355: add rdi, rcx
    rdi = t58;

    // 0x180a11358: sub r8, rdx
    r8 = t59;

    // 0x180a1135b: sub r8, r11
    r8 = v7618;

    // 0x180a1135e: add r15, rsi
    r15 = t60;

    // 0x180a11365: sub r8, rdi
    r8 = v7626;

    // 0x180a11368: add r15, rdi
    r15 = v7634;

    // 0x180a1136f: add r15, r8
    r15 = v7654;

    // 0x180a1137a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3208;

    // 0x180a1137e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3539;

    // 0x180a11395: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x180a113ab: or rdx, r14
    rdx = v7491;

    // 0x180a113ae: or rdx, qword ptr [rbp - 0x30]
    rdx = v4956;

    // 0x180a113b6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4033;

    // 0x180a113c0: sub rcx, rdx
    rcx = v7756;

    // 0x180a113c3: mov rsi, rcx
    rsi = v7764;

    // 0x180a113d7: add rdx, qword ptr [rbp - 0x120]
    rdx = v3606;

    // 0x180a113de: add rdx, rcx
    rdx = v7788;

    // 0x180a113e9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6194;

    // 0x180a11401: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7827;

    // 0x180a11410: add rax, qword ptr [rbp - 0xf8]
    rax = v3154;

    // 0x180a1141b: add rax, qword ptr [rbp - 0xd0]
    rax = v7862;

    // 0x180a11422: add rax, qword ptr [rbp - 0xc8]
    rax = v7870;

    // 0x180a11429: add rax, qword ptr [rbp - 0xc0]
    rax = v7878;

    // 0x180a11430: add rax, qword ptr [rbp - 0xb8]
    rax = v7886;

    // 0x180a11437: add rax, qword ptr [rbp - 0xb0]
    rax = v7894;

    // 0x180a11456: pop rbp
    rbp = v2057;

    // 0x1803b2c56: mov rsp, r12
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
    rsi = t61;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8076;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t62;

    // 0x18014a193: mov rcx, rsi
    rcx = v8076;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t63;

    // 0x18014a19a: shr rdx, cl
    rdx = t64;

    // 0x18014a19d: xor rdx, rsi
    rdx = t65;

    // 0x18014a1a0: imul rdx, r11
    rdx = t66;

    // 0x18014a1a4: xor rdx, rax
    rdx = t67;

    // 0x18014a1b1: imul rax, rdx
    rax = t68;

    // 0x18014a1bf: xor rcx, rax
    rcx = t69;

    // 0x18014a1d1: imul rdx, rax
    rdx = t70;

    // 0x18014a1df: xor rsi, rdx
    rsi = t71;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8131;

    // 0x18014a1ea: mov rax, r11
    rax = v8161;

    // 0x18014a1ed: mul r10
    rax = t72;
    rdx = t73;

    // 0x18014a1f0: div r8
    rax = t74;
    rdx = t75;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee7f = t83;
    *(uint8_t*)0x7fff001fee7e = t84;
    *(uint8_t*)0x7fff001fee7d = t85;
    *(uint8_t*)0x7fff001fee7c = t86;
    *(uint8_t*)0x7fff001fee7b = t87;
    *(uint8_t*)0x7fff001fee7a = t88;
    *(uint8_t*)0x7fff001fee79 = t89;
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
    *(uint8_t*)0x7fff001fee27 = t90;
    *(uint8_t*)0x7fff001fee26 = t91;
    *(uint8_t*)0x7fff001fee25 = t92;
    *(uint8_t*)0x7fff001fee24 = t93;
    *(uint8_t*)0x7fff001fee23 = t94;
    *(uint8_t*)0x7fff001fee22 = t95;
    *(uint8_t*)0x7fff001fee21 = t96;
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
    *(uint8_t*)0x7fff001feebf = t97;
    *(uint8_t*)0x7fff001feebe = t98;
    *(uint8_t*)0x7fff001feebd = t99;
    *(uint8_t*)0x7fff001feebc = t100;
    *(uint8_t*)0x7fff001feebb = t101;
    *(uint8_t*)0x7fff001feeba = t102;
    *(uint8_t*)0x7fff001feeb9 = t103;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t104;
    *(uint8_t*)0x7fff001feec6 = t105;
    *(uint8_t*)0x7fff001feec5 = t106;
    *(uint8_t*)0x7fff001feec4 = t107;
    *(uint8_t*)0x7fff001feec3 = t108;
    *(uint8_t*)0x7fff001feec2 = t109;
    *(uint8_t*)0x7fff001feec1 = t110;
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
    *(uint8_t*)0x7fff001feee7 = t111;
    *(uint8_t*)0x7fff001feee6 = t112;
    *(uint8_t*)0x7fff001feee5 = t113;
    *(uint8_t*)0x7fff001feee4 = t114;
    *(uint8_t*)0x7fff001feee3 = t115;
    *(uint8_t*)0x7fff001feee2 = t116;
    *(uint8_t*)0x7fff001feee1 = t117;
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
    *(uint8_t*)0x7fff001feeff = t118;
    *(uint8_t*)0x7fff001feefe = t119;
    *(uint8_t*)0x7fff001feefd = t120;
    *(uint8_t*)0x7fff001feefc = t121;
    *(uint8_t*)0x7fff001feefb = t122;
    *(uint8_t*)0x7fff001feefa = t123;
    *(uint8_t*)0x7fff001feef9 = t124;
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
    *(uint8_t*)0x7fff001fef0f = t125;
    *(uint8_t*)0x7fff001fef0e = t126;
    *(uint8_t*)0x7fff001fef0d = t127;
    *(uint8_t*)0x7fff001fef0c = t128;
    *(uint8_t*)0x7fff001fef0b = t129;
    *(uint8_t*)0x7fff001fef0a = t130;
    *(uint8_t*)0x7fff001fef09 = t131;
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
    *(uint8_t*)0x7fff001fef37 = t132;
    *(uint8_t*)0x7fff001fef36 = t133;
    *(uint8_t*)0x7fff001fef35 = t134;
    *(uint8_t*)0x7fff001fef34 = t135;
    *(uint8_t*)0x7fff001fef33 = t136;
    *(uint8_t*)0x7fff001fef32 = t137;
    *(uint8_t*)0x7fff001fef31 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef7f = t146;
    *(uint8_t*)0x7fff001fef7e = t147;
    *(uint8_t*)0x7fff001fef7d = t148;
    *(uint8_t*)0x7fff001fef7c = t149;
    *(uint8_t*)0x7fff001fef7b = t150;
    *(uint8_t*)0x7fff001fef7a = t151;
    *(uint8_t*)0x7fff001fef79 = t152;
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
    *(uint8_t*)0x7fff001fefbf = t153;
    *(uint8_t*)0x7fff001fefbe = t154;
    *(uint8_t*)0x7fff001fefbd = t155;
    *(uint8_t*)0x7fff001fefbc = t156;
    *(uint8_t*)0x7fff001fefbb = t157;
    *(uint8_t*)0x7fff001fefba = t158;
    *(uint8_t*)0x7fff001fefb9 = t159;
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

    // 0x1803be488: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f00c25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f00c36: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a10386: push rbp
    *(uint8_t*)0x7fff001fee37 = t153;
    *(uint8_t*)0x7fff001fee36 = t154;
    *(uint8_t*)0x7fff001fee35 = t155;
    *(uint8_t*)0x7fff001fee34 = t156;
    *(uint8_t*)0x7fff001fee33 = t157;
    *(uint8_t*)0x7fff001fee32 = t158;
    *(uint8_t*)0x7fff001fee31 = t159;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a10399: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t160;
    *(uint8_t*)0x7fff001fecee = t161;
    *(uint8_t*)0x7fff001feced = t162;
    *(uint8_t*)0x7fff001fecec = t163;
    *(uint8_t*)0x7fff001feceb = t164;
    *(uint8_t*)0x7fff001fecea = t165;
    *(uint8_t*)0x7fff001fece9 = t166;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x180a103be: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc3bdfb2d064584a6;

    // 0x180a103ce: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36f3bc4fc2ea1b35;

    // 0x180a103d5: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a103e5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36f3bc4fc2ea1b36;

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
    *(bytes<0>*)<sym> = 0xf00c1c31c5c82cfa;

    // 0x180a10412: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2914;

    // 0x180a10423: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf00c1c31c5c82cf9;

    // 0x180a10441: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x97;
    *(uint8_t*)0x7fff001feda6 = 0x60;
    *(uint8_t*)0x7fff001feda5 = 0x59;
    *(uint8_t*)0x7fff001feda4 = 0xb5;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0x55;
    *(uint8_t*)0x7fff001feda1 = 0x3f;
    *(uint64_t*)0x7fff001feda0 = v2966;

    // 0x180a10451: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x68;
    *(uint8_t*)0x7fff001fecf6 = 0x9f;
    *(uint8_t*)0x7fff001fecf5 = 0x26;
    *(uint8_t*)0x7fff001fecf4 = 0x4b;
    *(uint8_t*)0x7fff001fecf3 = 0x99;
    *(uint8_t*)0x7fff001fecf2 = 0x8a;
    *(uint8_t*)0x7fff001fecf1 = 0xd0;
    *(uint64_t*)0x7fff001fecf0 = v2994;

    // 0x180a10460: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t167;
    *(uint8_t*)0x7fff001fed36 = t168;
    *(uint8_t*)0x7fff001fed35 = t169;
    *(uint8_t*)0x7fff001fed34 = t170;
    *(uint8_t*)0x7fff001fed33 = t171;
    *(uint8_t*)0x7fff001fed32 = t172;
    *(uint8_t*)0x7fff001fed31 = t173;
    *(uint64_t*)0x7fff001fed30 = v3015;

    // 0x180a10472: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t174;
    *(uint8_t*)0x7fff001fed2e = t175;
    *(uint8_t*)0x7fff001fed2d = t176;
    *(uint8_t*)0x7fff001fed2c = t177;
    *(uint8_t*)0x7fff001fed2b = t178;
    *(uint8_t*)0x7fff001fed2a = t179;
    *(uint8_t*)0x7fff001fed29 = t180;
    *(uint64_t*)0x7fff001fed28 = v3036;

    // 0x180a10486: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xf7;
    *(uint8_t*)0x7fff001fed9e = 0xe;
    *(uint8_t*)0x7fff001fed9d = 0xf5;
    *(uint8_t*)0x7fff001fed9c = 0x21;
    *(uint8_t*)0x7fff001fed9b = 0x75;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3057;

    // 0x180a10490: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x8;
    *(uint8_t*)0x7fff001fed0e = 0xf0;
    *(uint8_t*)0x7fff001fed0d = 0x8a;
    *(uint8_t*)0x7fff001fed0c = 0xdf;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0x12;
    *(uint8_t*)0x7fff001fed09 = 0x21;
    *(uint64_t*)0x7fff001fed08 = v3075;

    // 0x180a104a2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t181;
    *(uint8_t*)0x7fff001fed1e = t182;
    *(uint8_t*)0x7fff001fed1d = t183;
    *(uint8_t*)0x7fff001fed1c = t184;
    *(uint8_t*)0x7fff001fed1b = t185;
    *(uint8_t*)0x7fff001fed1a = t186;
    *(uint8_t*)0x7fff001fed19 = t187;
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
    *(uint8_t*)0x7fff001fecff = t188;
    *(uint8_t*)0x7fff001fecfe = t189;
    *(uint8_t*)0x7fff001fecfd = t190;
    *(uint8_t*)0x7fff001fecfc = t191;
    *(uint8_t*)0x7fff001fecfb = t192;
    *(uint8_t*)0x7fff001fecfa = t193;
    *(uint8_t*)0x7fff001fecf9 = t194;
    *(uint64_t*)0x7fff001fecf8 = v3128;

    // 0x180a104c5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t195;
    *(uint8_t*)0x7fff001fedf6 = t196;
    *(uint8_t*)0x7fff001fedf5 = t197;
    *(uint8_t*)0x7fff001fedf4 = t198;
    *(uint8_t*)0x7fff001fedf3 = t199;
    *(uint8_t*)0x7fff001fedf2 = t200;
    *(uint8_t*)0x7fff001fedf1 = t201;
    *(uint64_t*)0x7fff001fedf0 = v3141;

    // 0x180a104d6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t202;
    *(uint8_t*)0x7fff001fedae = t203;
    *(uint8_t*)0x7fff001fedad = t204;
    *(uint8_t*)0x7fff001fedac = t205;
    *(uint8_t*)0x7fff001fedab = t206;
    *(uint8_t*)0x7fff001fedaa = t207;
    *(uint8_t*)0x7fff001feda9 = t208;
    *(uint64_t*)0x7fff001feda8 = v3156;

    // 0x180a104e5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t209;
    *(uint8_t*)0x7fff001fed06 = t210;
    *(uint8_t*)0x7fff001fed05 = t211;
    *(uint8_t*)0x7fff001fed04 = t212;
    *(uint8_t*)0x7fff001fed03 = t213;
    *(uint8_t*)0x7fff001fed02 = t214;
    *(uint8_t*)0x7fff001fed01 = t215;
    *(uint64_t*)0x7fff001fed00 = v3169;

    // 0x180a104f4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3182;

    // 0x180a10500: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t216;
    *(uint8_t*)0x7fff001fedd6 = t217;
    *(uint8_t*)0x7fff001fedd5 = t218;
    *(uint8_t*)0x7fff001fedd4 = t219;
    *(uint8_t*)0x7fff001fedd3 = t220;
    *(uint8_t*)0x7fff001fedd2 = t221;
    *(uint8_t*)0x7fff001fedd1 = t222;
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
    *(uint8_t*)0x7fff001fee17 = t223;
    *(uint8_t*)0x7fff001fee16 = t224;
    *(uint8_t*)0x7fff001fee15 = t225;
    *(uint8_t*)0x7fff001fee14 = t226;
    *(uint8_t*)0x7fff001fee13 = t227;
    *(uint8_t*)0x7fff001fee12 = t228;
    *(uint8_t*)0x7fff001fee11 = t229;
    *(uint64_t*)0x7fff001fee10 = v3221;

    // 0x180a10532: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a1054f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a10585: mov esi, r14d
    *(bytes<0>*)<sym> = t230;

    // 0x180a105a4: cmp rbx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a10605: mov qword ptr [r11 + rsi], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3512;

    // 0x180a10629: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x41;
    *(uint8_t*)0x7fff001fed26 = 0x29;
    *(uint8_t*)0x7fff001fed25 = 0x4c;
    *(uint8_t*)0x7fff001fed24 = 0x99;
    *(uint8_t*)0x7fff001fed23 = 0x9c;
    *(uint8_t*)0x7fff001fed22 = 0xe5;
    *(uint8_t*)0x7fff001fed21 = 0xa;
    *(uint64_t*)0x7fff001fed20 = v3539;

    // 0x180a1065c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x51;
    *(uint8_t*)0x7fff001fed16 = 0xb0;
    *(uint8_t*)0x7fff001fed15 = 0x15;
    *(uint8_t*)0x7fff001fed14 = 0x24;
    *(uint8_t*)0x7fff001fed13 = 0xb5;
    *(uint8_t*)0x7fff001fed12 = 0x68;
    *(uint8_t*)0x7fff001fed11 = 0x7b;
    *(uint64_t*)0x7fff001fed10 = v3606;

    // 0x180a10666: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7 = 0x51;
    *(uint8_t*)0x6 = 0xb0;
    *(uint8_t*)0x5 = 0x15;
    *(uint8_t*)0x4 = 0x24;
    *(uint8_t*)0x3 = 0xb5;
    *(uint8_t*)0x2 = 0x68;
    *(uint8_t*)0x1 = 0x7b;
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
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x1;
    *(uint8_t*)0x7fff001fed55 = 0x64;
    *(uint8_t*)0x7fff001fed54 = 0x45;
    *(uint8_t*)0x7fff001fed53 = 0xbe;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x62;
    *(uint64_t*)0x7fff001fed50 = v3761;

    // 0x180a106e6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xec;
    *(uint8_t*)0x7fff001fed4e = 0x7c;
    *(uint8_t*)0x7fff001fed4d = 0x50;
    *(uint8_t*)0x7fff001fed4c = 0xcd;
    *(uint8_t*)0x7fff001fed4b = 0xee;
    *(uint8_t*)0x7fff001fed4a = 0x4f;
    *(uint8_t*)0x7fff001fed49 = 0xd3;
    *(uint64_t*)0x7fff001fed48 = v3781;

    // 0x180a1071b: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x18032082f = 0x0;
    *(uint8_t*)0x18032082e = 0x0;
    *(uint8_t*)0x18032082d = 0x0;
    *(uint8_t*)0x18032082c = 0x0;
    *(uint8_t*)0x18032082b = 0x2a;
    *(uint8_t*)0x18032082a = 0x42;
    *(uint8_t*)0x180320829 = 0x38;
    *(uint64_t*)0x180320828 = v3831;

    // 0x180a107d7: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xb1;
    *(uint8_t*)0x7fff001fed46 = 0x12;
    *(uint8_t*)0x7fff001fed45 = 0x8c;
    *(uint8_t*)0x7fff001fed44 = 0x73;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0x9a;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v4033;

    // 0x180a10808: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3982;

    // 0x180a10819: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x180320837 = 0x0;
    *(uint8_t*)0x180320836 = 0x0;
    *(uint8_t*)0x180320835 = 0x0;
    *(uint8_t*)0x180320834 = 0x0;
    *(uint8_t*)0x180320833 = 0x34;
    *(uint8_t*)0x180320832 = 0xbd;
    *(uint8_t*)0x180320831 = 0x55;
    *(uint64_t*)0x180320830 = v4112;

    // 0x180a1082f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0xb0;
    *(uint8_t*)0x7fff001fed5d = 0x15;
    *(uint8_t*)0x7fff001fed5c = 0x24;
    *(uint8_t*)0x7fff001fed5b = 0xb5;
    *(uint8_t*)0x7fff001fed5a = 0x68;
    *(uint8_t*)0x7fff001fed59 = 0x7b;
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
    *(uint8_t*)0x7fff001fedc7 = 0x70;
    *(uint8_t*)0x7fff001fedc6 = 0x78;
    *(uint8_t*)0x7fff001fedc5 = 0x69;
    *(uint8_t*)0x7fff001fedc4 = 0x19;
    *(uint8_t*)0x7fff001fedc3 = 0x51;
    *(uint8_t*)0x7fff001fedc2 = 0x61;
    *(uint8_t*)0x7fff001fedc1 = 0x29;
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
    *(uint8_t*)0x7fff001fee0f = 0x59;
    *(uint8_t*)0x7fff001fee0e = 0xee;
    *(uint8_t*)0x7fff001fee0d = 0x7e;
    *(uint8_t*)0x7fff001fee0c = 0x1d;
    *(uint8_t*)0x7fff001fee0b = 0xf3;
    *(uint8_t*)0x7fff001fee0a = 0xd9;
    *(uint8_t*)0x7fff001fee09 = 0xcf;
    *(uint64_t*)0x7fff001fee08 = v5995;

    // 0x180a10e85: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t231;
    *(uint8_t*)0x7fff001fedd6 = t232;
    *(uint8_t*)0x7fff001fedd5 = t233;
    *(uint8_t*)0x7fff001fedd4 = t234;
    *(uint8_t*)0x7fff001fedd3 = t235;
    *(uint8_t*)0x7fff001fedd2 = t236;
    *(uint8_t*)0x7fff001fedd1 = t237;
    *(uint64_t*)0x7fff001fedd0 = v6050;

    // 0x180a10e98: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t238;
    *(uint8_t*)0x7fff001fedee = t239;
    *(uint8_t*)0x7fff001feded = t240;
    *(uint8_t*)0x7fff001fedec = t241;
    *(uint8_t*)0x7fff001fedeb = t242;
    *(uint8_t*)0x7fff001fedea = t243;
    *(uint8_t*)0x7fff001fede9 = t244;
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
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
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
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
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
    *(uint8_t*)0x7fff001fee47 = 0x59;
    *(uint8_t*)0x7fff001fee46 = 0xee;
    *(uint8_t*)0x7fff001fee45 = 0x7e;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v6558;

    // 0x180a10fe2: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t245;
    *(uint8_t*)0x7fff001fee7e = t246;
    *(uint8_t*)0x7fff001fee7d = t247;
    *(uint8_t*)0x7fff001fee7c = t248;
    *(uint8_t*)0x7fff001fee7b = t249;
    *(uint8_t*)0x7fff001fee7a = t250;
    *(uint8_t*)0x7fff001fee79 = t251;
    *(uint64_t*)0x7fff001fee78 = v6548;

    // 0x180a110bb: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t252;
    *(uint8_t*)0x7fff001feebe = t253;
    *(uint8_t*)0x7fff001feebd = t254;
    *(uint8_t*)0x7fff001feebc = t255;
    *(uint8_t*)0x7fff001feebb = t256;
    *(uint8_t*)0x7fff001feeba = t257;
    *(uint8_t*)0x7fff001feeb9 = t258;
    *(uint64_t*)0x7fff001feeb8 = v6833;

    // 0x180a111c2: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x2a;
    *(uint8_t*)0x7fff001feec2 = 0x42;
    *(uint8_t*)0x7fff001feec1 = 0x38;
    *(uint64_t*)0x7fff001feec0 = v7143;

    // 0x180a11256: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t259;
    *(uint8_t*)0x7fff001feee6 = t260;
    *(uint8_t*)0x7fff001feee5 = t261;
    *(uint8_t*)0x7fff001feee4 = t262;
    *(uint8_t*)0x7fff001feee3 = t263;
    *(uint8_t*)0x7fff001feee2 = t264;
    *(uint8_t*)0x7fff001feee1 = t265;
    *(uint64_t*)0x7fff001feee0 = v7316;

    // 0x180a112f3: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t266;
    *(uint8_t*)0x7fff001fef0e = t267;
    *(uint8_t*)0x7fff001fef0d = t268;
    *(uint8_t*)0x7fff001fef0c = t269;
    *(uint8_t*)0x7fff001fef0b = t270;
    *(uint8_t*)0x7fff001fef0a = t271;
    *(uint8_t*)0x7fff001fef09 = t272;
    *(uint64_t*)0x7fff001fef08 = v7519;

    // 0x180a11372: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t273;
    *(uint8_t*)0x7fff001fef36 = t274;
    *(uint8_t*)0x7fff001fef35 = t275;
    *(uint8_t*)0x7fff001fef34 = t276;
    *(uint8_t*)0x7fff001fef33 = t277;
    *(uint8_t*)0x7fff001fef32 = t278;
    *(uint8_t*)0x7fff001fef31 = t279;
    *(uint64_t*)0x7fff001fef30 = v7666;

    // 0x180a113e1: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x51;
    *(uint8_t*)0x7fff001fefb6 = 0xb0;
    *(uint8_t*)0x7fff001fefb5 = 0x15;
    *(uint8_t*)0x7fff001fefb4 = 0x24;
    *(uint8_t*)0x7fff001fefb3 = 0xb5;
    *(uint8_t*)0x7fff001fefb2 = 0x68;
    *(uint8_t*)0x7fff001fefb1 = 0x7b;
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

    // 0x1803b2c59: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2c5e;

    // 0x1803b2c66: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2c6b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t280;
    *(uint8_t*)0x7fff001feff6 = t281;
    *(uint8_t*)0x7fff001feff5 = t282;
    *(uint8_t*)0x7fff001feff4 = t283;
    *(uint8_t*)0x7fff001feff3 = t284;
    *(uint8_t*)0x7fff001feff2 = t285;
    *(uint8_t*)0x7fff001feff1 = t286;
    *(uint64_t*)0x7fff001feff0 = v7996;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t287;
    *(uint8_t*)0x7fff001fefee = t288;
    *(uint8_t*)0x7fff001fefed = t289;
    *(uint8_t*)0x7fff001fefec = t290;
    *(uint8_t*)0x7fff001fefeb = t291;
    *(uint8_t*)0x7fff001fefea = t292;
    *(uint8_t*)0x7fff001fefe9 = t293;
    *(uint64_t*)0x7fff001fefe8 = v7954;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t294;
    *(uint8_t*)0x7fff001fefe6 = t295;
    *(uint8_t*)0x7fff001fefe5 = t296;
    *(uint8_t*)0x7fff001fefe4 = t297;
    *(uint8_t*)0x7fff001fefe3 = t298;
    *(uint8_t*)0x7fff001fefe2 = t299;
    *(uint8_t*)0x7fff001fefe1 = t300;
    *(uint64_t*)0x7fff001fefe0 = v7988;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7982;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t301;
```
