# Devirtualized pseudocode — chain adll_18222095f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222095f` |
| seed | `0x11a29ce91aa311aa` |
| insns_emulated | `953` |
| expected_insns | `862` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 1228 |
| stmts after lifting | 2065 |
| constant-only writes before fold | 1341 |
| constant-only writes after fold  | 1341 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xcc85ca83673a293f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = (v2974 + v2955)
    t3 = (v2995 + v2955)
    t4 = (v3016 + v2906)
    t5 = (v3463 - v2820)
    t6 = (v4047 - v2820)
    t7 = (v4070 + v4049)
    t8 = (v4085 + v4077)
    t9 = (v4103 + v4049)
   t10 = (v2820 + v4131)
   t11 = (v4110 - v4131)
   t12 = (v4151 + v4143)
   t13 = (v6151 - v6191)
   t14 = (v6348 - v6350)
   t15 = (v6368 - v6350)
   t16 = (v6438 - v6436)
   t17 = (v6484 - v6465)
   t18 = (v3050 + v6118)
   t19 = (v6545 + v6110)
   t20 = (v6570 + v6399)
   t21 = (v6578 - v6399)
   t22 = (v2792 + v5748)
   t23 = (v6664 + v6678)
   t24 = (v6707 - v6733)
   t25 = (v6717 - v6733)
   t26 = (v6725 + v6733)
   t27 = (v6773 + v6781)
   t28 = (v6976 - v6968)
   t29 = (v6966 + v6465)
   t30 = (v6998 - v6986)
   t31 = (v7020 + v7016)
   t32 = (v7412 * v7410)
   t33 = (v7418 >> 0x20)
   t34 = (v7427 >> 0x3c)
   t35 = (v7420 >> (zext<64>(extract<7:0>(v7429)) & 0x3f))
   t36 = (v7436 ^ v7414)
   t37 = (v7443 * v7410)
   t38 = (v7450 ^ v7302)
   t39 = (v7461 * v7454)
   t40 = (v7467 ^ v7463)
   t41 = (v7454 * v7484)
   t42 = (v7490 ^ v7486)
   t43 = (v7509 * v7408)
   t44 = extract<127:64>((zext<?>(v7509) * 0x8d055023))
   t45 = extract<63:0>(bvudiv(concat(v7512, v7511), zext<?>(v7312)))
   t46 = extract<63:0>(bvurem(concat(v7512, v7511), zext<?>(v7312)))
   t47 = extract<63:56>(v2056)
   t48 = extract<55:48>(v2056)
   t49 = extract<47:40>(v2056)
   t50 = extract<39:32>(v2056)
   t51 = extract<31:24>(v2056)
   t52 = extract<23:16>(v2056)
   t53 = extract<15:8>(v2056)
   t54 = extract<63:56>(v2055)
   t55 = extract<55:48>(v2055)
   t56 = extract<47:40>(v2055)
   t57 = extract<39:32>(v2055)
   t58 = extract<31:24>(v2055)
   t59 = extract<23:16>(v2055)
   t60 = extract<15:8>(v2055)
   t61 = extract<63:56>(v2049)
   t62 = extract<55:48>(v2049)
   t63 = extract<47:40>(v2049)
   t64 = extract<39:32>(v2049)
   t65 = extract<31:24>(v2049)
   t66 = extract<23:16>(v2049)
   t67 = extract<15:8>(v2049)
   t68 = extract<63:56>(v2053)
   t69 = extract<55:48>(v2053)
   t70 = extract<47:40>(v2053)
   t71 = extract<39:32>(v2053)
   t72 = extract<31:24>(v2053)
   t73 = extract<23:16>(v2053)
   t74 = extract<15:8>(v2053)
   t75 = extract<63:56>(v2054)
   t76 = extract<55:48>(v2054)
   t77 = extract<47:40>(v2054)
   t78 = extract<39:32>(v2054)
   t79 = extract<31:24>(v2054)
   t80 = extract<23:16>(v2054)
   t81 = extract<15:8>(v2054)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2059)
   t90 = extract<55:48>(v2059)
   t91 = extract<47:40>(v2059)
   t92 = extract<39:32>(v2059)
   t93 = extract<31:24>(v2059)
   t94 = extract<23:16>(v2059)
   t95 = extract<15:8>(v2059)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2057)
  t104 = extract<55:48>(v2057)
  t105 = extract<47:40>(v2057)
  t106 = extract<39:32>(v2057)
  t107 = extract<31:24>(v2057)
  t108 = extract<23:16>(v2057)
  t109 = extract<15:8>(v2057)
  t110 = extract<63:56>(v2048)
  t111 = extract<55:48>(v2048)
  t112 = extract<47:40>(v2048)
  t113 = extract<39:32>(v2048)
  t114 = extract<31:24>(v2048)
  t115 = extract<23:16>(v2048)
  t116 = extract<15:8>(v2048)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2792)
  t125 = extract<55:48>(v2792)
  t126 = extract<47:40>(v2792)
  t127 = extract<39:32>(v2792)
  t128 = extract<31:24>(v2792)
  t129 = extract<23:16>(v2792)
  t130 = extract<15:8>(v2792)
  t131 = extract<63:56>(v2976)
  t132 = extract<55:48>(v2976)
  t133 = extract<47:40>(v2976)
  t134 = extract<39:32>(v2976)
  t135 = extract<31:24>(v2976)
  t136 = extract<23:16>(v2976)
  t137 = extract<15:8>(v2976)
  t138 = extract<63:56>(v2997)
  t139 = extract<55:48>(v2997)
  t140 = extract<47:40>(v2997)
  t141 = extract<39:32>(v2997)
  t142 = extract<31:24>(v2997)
  t143 = extract<23:16>(v2997)
  t144 = extract<15:8>(v2997)
  t145 = extract<63:56>(v3018)
  t146 = extract<55:48>(v3018)
  t147 = extract<47:40>(v3018)
  t148 = extract<39:32>(v3018)
  t149 = extract<31:24>(v3018)
  t150 = extract<23:16>(v3018)
  t151 = extract<15:8>(v3018)
  t152 = extract<63:56>(v3050)
  t153 = extract<55:48>(v3050)
  t154 = extract<47:40>(v3050)
  t155 = extract<39:32>(v3050)
  t156 = extract<31:24>(v3050)
  t157 = extract<23:16>(v3050)
  t158 = extract<15:8>(v3050)
  t159 = extract<63:56>(v3076)
  t160 = extract<55:48>(v3076)
  t161 = extract<47:40>(v3076)
  t162 = extract<39:32>(v3076)
  t163 = extract<31:24>(v3076)
  t164 = extract<23:16>(v3076)
  t165 = extract<15:8>(v3076)
  t166 = extract<63:56>(v3089)
  t167 = extract<55:48>(v3089)
  t168 = extract<47:40>(v3089)
  t169 = extract<39:32>(v3089)
  t170 = extract<31:24>(v3089)
  t171 = extract<23:16>(v3089)
  t172 = extract<15:8>(v3089)
  t173 = extract<63:56>(v3102)
  t174 = extract<55:48>(v3102)
  t175 = extract<47:40>(v3102)
  t176 = extract<39:32>(v3102)
  t177 = extract<31:24>(v3102)
  t178 = extract<23:16>(v3102)
  t179 = extract<15:8>(v3102)
  t180 = extract<63:56>(v3115)
  t181 = extract<55:48>(v3115)
  t182 = extract<47:40>(v3115)
  t183 = extract<39:32>(v3115)
  t184 = extract<31:24>(v3115)
  t185 = extract<23:16>(v3115)
  t186 = extract<15:8>(v3115)
  t187 = extract<63:56>(v3128)
  t188 = extract<55:48>(v3128)
  t189 = extract<47:40>(v3128)
  t190 = extract<39:32>(v3128)
  t191 = extract<31:24>(v3128)
  t192 = extract<23:16>(v3128)
  t193 = extract<15:8>(v3128)
  t194 = extract<63:56>(v3141)
  t195 = extract<55:48>(v3141)
  t196 = extract<47:40>(v3141)
  t197 = extract<39:32>(v3141)
  t198 = extract<31:24>(v3141)
  t199 = extract<23:16>(v3141)
  t200 = extract<15:8>(v3141)
  t201 = extract<63:56>((v2792 + v5748))
  t202 = extract<55:48>((v2792 + v5748))
  t203 = extract<47:40>((v2792 + v5748))
  t204 = extract<39:32>((v2792 + v5748))
  t205 = extract<31:24>((v2792 + v5748))
  t206 = extract<23:16>((v2792 + v5748))
  t207 = extract<15:8>((v2792 + v5748))
  t208 = extract<63:56>((v3050 + v6118))
  t209 = extract<55:48>((v3050 + v6118))
  t210 = extract<47:40>((v3050 + v6118))
  t211 = extract<39:32>((v3050 + v6118))
  t212 = extract<31:24>((v3050 + v6118))
  t213 = extract<23:16>((v3050 + v6118))
  t214 = extract<15:8>((v3050 + v6118))
  t215 = extract<63:56>(v6378)
  t216 = extract<55:48>(v6378)
  t217 = extract<47:40>(v6378)
  t218 = extract<39:32>(v6378)
  t219 = extract<31:24>(v6378)
  t220 = extract<23:16>(v6378)
  t221 = extract<15:8>(v6378)
  t222 = extract<63:56>(v6421)
  t223 = extract<55:48>(v6421)
  t224 = extract<47:40>(v6421)
  t225 = extract<39:32>(v6421)
  t226 = extract<31:24>(v6421)
  t227 = extract<23:16>(v6421)
  t228 = extract<15:8>(v6421)
  t229 = extract<63:56>(v6440)
  t230 = extract<55:48>(v6440)
  t231 = extract<47:40>(v6440)
  t232 = extract<39:32>(v6440)
  t233 = extract<31:24>(v6440)
  t234 = extract<23:16>(v6440)
  t235 = extract<15:8>(v6440)
  t236 = extract<63:56>(v6465)
  t237 = extract<55:48>(v6465)
  t238 = extract<47:40>(v6465)
  t239 = extract<39:32>(v6465)
  t240 = extract<31:24>(v6465)
  t241 = extract<23:16>(v6465)
  t242 = extract<15:8>(v6465)
  t243 = extract<63:56>(v6494)
  t244 = extract<55:48>(v6494)
  t245 = extract<47:40>(v6494)
  t246 = extract<39:32>(v6494)
  t247 = extract<31:24>(v6494)
  t248 = extract<23:16>(v6494)
  t249 = extract<15:8>(v6494)
  t250 = extract<63:56>(v6549)
  t251 = extract<55:48>(v6549)
  t252 = extract<47:40>(v6549)
  t253 = extract<39:32>(v6549)
  t254 = extract<31:24>(v6549)
  t255 = extract<23:16>(v6549)
  t256 = extract<15:8>(v6549)
  t257 = extract<63:56>(v6643)
  t258 = extract<55:48>(v6643)
  t259 = extract<47:40>(v6643)
  t260 = extract<39:32>(v6643)
  t261 = extract<31:24>(v6643)
  t262 = extract<23:16>(v6643)
  t263 = extract<15:8>(v6643)
  t264 = extract<63:56>(v6686)
  t265 = extract<55:48>(v6686)
  t266 = extract<47:40>(v6686)
  t267 = extract<39:32>(v6686)
  t268 = extract<31:24>(v6686)
  t269 = extract<23:16>(v6686)
  t270 = extract<15:8>(v6686)
  t271 = extract<63:56>(v6785)
  t272 = extract<55:48>(v6785)
  t273 = extract<47:40>(v6785)
  t274 = extract<39:32>(v6785)
  t275 = extract<31:24>(v6785)
  t276 = extract<23:16>(v6785)
  t277 = extract<15:8>(v6785)
  t278 = extract<63:56>(v7028)
  t279 = extract<55:48>(v7028)
  t280 = extract<47:40>(v7028)
  t281 = extract<39:32>(v7028)
  t282 = extract<31:24>(v7028)
  t283 = extract<23:16>(v7028)
  t284 = extract<15:8>(v7028)
  t285 = extract<63:56>(v7338)
  t286 = extract<55:48>(v7338)
  t287 = extract<47:40>(v7338)
  t288 = extract<39:32>(v7338)
  t289 = extract<31:24>(v7338)
  t290 = extract<23:16>(v7338)
  t291 = extract<15:8>(v7338)
  t292 = extract<63:56>(v7328)
  t293 = extract<55:48>(v7328)
  t294 = extract<47:40>(v7328)
  t295 = extract<39:32>(v7328)
  t296 = extract<31:24>(v7328)
  t297 = extract<23:16>(v7328)
  t298 = extract<15:8>(v7328)
  t299 = extract<63:56>(v7294)
  t300 = extract<55:48>(v7294)
  t301 = extract<47:40>(v7294)
  t302 = extract<39:32>(v7294)
  t303 = extract<31:24>(v7294)
  t304 = extract<23:16>(v7294)
  t305 = extract<15:8>(v7294)
  t306 = (v7350 & v7469)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822cc53e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822b9775: mov rbp, rsp
    rbp = v2770;

    // 0x1822b977f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1822b978b: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x1822b979a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1822b97a9: sub rdx, rbx
    rdx = t1;

    // 0x1822b97c0: imul rdx, r15
    rdx = v2822;

    // 0x1822b97d5: mov rcx, rsi
    rcx = v2805;

    // 0x1822b97db: mov rsi, rcx
    rsi = v2875;

    // 0x1822b9821: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x1822b9826: add rcx, rax
    rcx = t2;

    // 0x1822b9830: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x1822b9838: add rcx, rax
    rcx = t3;

    // 0x1822b983f: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x1822b9847: add rcx, rdi
    rcx = t4;

    // 0x1822b984e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1822b9859: mov r11, qword ptr [r12 + 8]
    r11 = v2056;

    // 0x1822b986e: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x1822b9877: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x1822b9883: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822b988c: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v2059;

    // 0x1822b989b: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x1822b98a7: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x1822b98b3: mov r13, qword ptr [r12 + 0x188]
    r13 = v2598;

    // 0x1822b98bb: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x1822b98c7: mov rdi, rsi
    rdi = v3158;

    // 0x1822b98ed: add rdx, rdi
    rdx = v3203;

    // 0x1822b98f0: imul rdx, r15
    rdx = v3211;

    // 0x1822b9925: add rdi, rsi
    rdi = v3281;

    // 0x1822b9966: add r8, r9
    r8 = v3343;

    // 0x1822b99b9: add rsi, rdi
    rsi = v3443;

    // 0x1822b99bc: mov rdx, r11
    rdx = v3050;

    // 0x1822b99bf: sub rdx, rbx
    rdx = t5;

    // 0x1822b99c2: imul rdx, r15
    rdx = v3465;

    // 0x1822b99ca: mov rdx, r10
    rdx = v3156;

    // 0x1822b99fd: imul rdi, r15
    rdi = v3517;

    // 0x1822b9a57: add r9, rsi
    r9 = v3628;

    // 0x1822b9ab6: imul rdi, rdx
    rdi = v3737;

    // 0x1822b9ada: imul r9, r15
    r9 = v3776;

    // 0x1822b9b0b: mov rdx, rcx
    rdx = v3240;

    // 0x1822b9b12: add rdi, r11
    rdi = v3842;

    // 0x1822b9b22: sub r8, r13
    r8 = v3866;

    // 0x1822b9b32: imul r9, r15
    r9 = v3883;

    // 0x1822b9b43: sub r8, r13
    r8 = v3897;

    // 0x1822b9b56: add r9, r13
    r9 = v3891;

    // 0x1822b9b61: add r11, r9
    r11 = v3930;

    // 0x1822b9b82: mov r8, rbx
    r8 = v2820;

    // 0x1822b9b9c: imul rsi, r9
    rsi = v4003;

    // 0x1822b9bb4: mov rax, qword ptr [rbp - 0x18]
    rax = v3102;

    // 0x1822b9bb8: sub rax, rbx
    rax = t6;

    // 0x1822b9bcc: add rsi, rax
    rsi = t7;

    // 0x1822b9bd9: add rdi, rsi
    rdi = t8;

    // 0x1822b9bdc: mov rsi, r15
    rsi = v2847;

    // 0x1822b9bdf: imul rsi, rax
    rsi = v4049;

    // 0x1822b9bf0: add r8, rax
    r8 = t9;

    // 0x1822b9bf3: mov rax, qword ptr [rsi + rbx]
    rax = v3455;

    // 0x1822b9bfe: imul rdi, r15
    rdi = v4087;

    // 0x1822b9c02: add rbx, rdi
    rbx = t10;

    // 0x1822b9c05: sub r8, rdi
    r8 = t11;

    // 0x1822b9c12: add r14, r8
    r14 = t12;

    // 0x1822b9c1f: mov rdi, r13
    rdi = v3154;

    // 0x1822b9c22: xor rdi, rsi
    rdi = v4161;

    // 0x1822b9c29: mov rcx, rdi
    rcx = v4172;

    // 0x1822b9c30: mov rax, rdi
    rax = v4172;

    // 0x1822b9c47: mov r9, r13
    r9 = v3154;

    // 0x1822b9c4a: xor r9, r8
    r9 = v4208;

    // 0x1822b9c51: mov rcx, r9
    rcx = v4219;

    // 0x1822b9c58: mov rdi, r9
    rdi = v4219;

    // 0x1822b9c77: mov r8, r13
    r8 = v3154;

    // 0x1822b9c7a: xor r8, rsi
    r8 = v4263;

    // 0x1822b9c81: mov rcx, r8
    rcx = v4274;

    // 0x1822b9c88: mov r11, r8
    r11 = v4274;

    // 0x1822b9cb3: mov r8, r13
    r8 = v3154;

    // 0x1822b9cbd: xor r8, rsi
    r8 = v4330;

    // 0x1822b9cc4: mov rcx, r8
    rcx = v4352;

    // 0x1822b9ccb: mov r11, r8
    r11 = v4352;

    // 0x1822b9d1b: mov r11, r13
    r11 = v3154;

    // 0x1822b9d1e: xor r11, r9
    r11 = v4456;

    // 0x1822b9d25: mov rcx, r11
    rcx = v4467;

    // 0x1822b9d33: mov r12, r11
    r12 = v4467;

    // 0x1822b9d6d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3063;

    // 0x1822b9d71: mov r11, r10
    r11 = v4559;

    // 0x1822b9d7b: mov rcx, r11
    rcx = v4570;

    // 0x1822b9d82: mov r9, r11
    r9 = v4570;

    // 0x1822b9d96: mov r13, r10
    r13 = v4559;

    // 0x1822b9da0: mov rcx, r13
    rcx = v4610;

    // 0x1822b9da7: mov rdi, r13
    rdi = v4610;

    // 0x1822b9dd9: mov r11, r10
    r11 = v4559;

    // 0x1822b9de3: mov rcx, r11
    rcx = v4688;

    // 0x1822b9dea: mov r12, r11
    r12 = v4688;

    // 0x1822b9e15: mov r12, r10
    r12 = v4559;

    // 0x1822b9e1f: mov rcx, r12
    rcx = v4755;

    // 0x1822b9e26: mov r13, r12
    r13 = v4755;

    // 0x1822b9e4e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3694;

    // 0x1822b9e55: mov r13, qword ptr [rbp - 8]
    r13 = v2818;

    // 0x1822b9e66: sub r8, rsi
    r8 = v4835;

    // 0x1822b9e74: imul r8, rax
    r8 = v4837;

    // 0x1822b9e80: mov r12, rax
    r12 = v4876;

    // 0x1822b9e94: mov rcx, r10
    rcx = v4889;

    // 0x1822b9e9b: mov rax, r10
    rax = v4889;

    // 0x1822b9ebd: add r8, rsi
    r8 = v4858;

    // 0x1822b9ec0: mov rcx, rax
    rcx = v4947;

    // 0x1822b9ed7: add rdi, r8
    rdi = v4965;

    // 0x1822b9ee4: mov rax, qword ptr [rbp - 0x88]
    rax = v4118;

    // 0x1822b9eeb: mov r9, rax
    r9 = v5007;

    // 0x1822b9ef5: mov rcx, r9
    rcx = v5018;

    // 0x1822b9efc: mov rsi, r9
    rsi = v5018;

    // 0x1822b9f10: mov r12, rax
    r12 = v5007;

    // 0x1822b9f1a: mov rcx, r12
    rcx = v5058;

    // 0x1822b9f21: mov rdx, r12
    rdx = v5058;

    // 0x1822b9f53: mov r9, rax
    r9 = v5007;

    // 0x1822b9f5d: mov rcx, r9
    rcx = v5136;

    // 0x1822b9f64: mov r11, r9
    r11 = v5136;

    // 0x1822b9fa3: imul r9, rsi
    r9 = v5203;

    // 0x1822b9fb8: mov r11, rax
    r11 = v5007;

    // 0x1822b9fbb: mov r10, rax
    r10 = v5007;

    // 0x1822b9fc5: mov rcx, r11
    rcx = v5250;

    // 0x1822b9fcc: mov r12, r11
    r12 = v5250;

    // 0x1822ba00c: mov rsi, r10
    rsi = v5241;

    // 0x1822ba016: mov rcx, rsi
    rcx = v5345;

    // 0x1822ba01d: mov r11, rsi
    r11 = v5345;

    // 0x1822ba04e: mov rax, r14
    rax = v5321;

    // 0x1822ba051: xor rax, rsi
    rax = v5418;

    // 0x1822ba058: mov rcx, rax
    rcx = v5429;

    // 0x1822ba05f: mov rdx, rax
    rdx = v5429;

    // 0x1822ba076: mov r12, r14
    r12 = v5321;

    // 0x1822ba079: xor r12, r11
    r12 = v5465;

    // 0x1822ba080: mov rcx, r12
    rcx = v5476;

    // 0x1822ba087: mov rax, r12
    rax = v5476;

    // 0x1822ba0a9: mov r11, r14
    r11 = v5321;

    // 0x1822ba0ac: xor r11, rsi
    r11 = v5527;

    // 0x1822ba0b3: mov rcx, r11
    rcx = v5538;

    // 0x1822ba0ba: mov r12, r11
    r12 = v5538;

    // 0x1822ba0ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v3240;

    // 0x1822ba0f6: lea rdx, [r9 + r8]
    rdx = v5224;

    // 0x1822ba12a: mov r12, r14
    r12 = v5321;

    // 0x1822ba12d: xor r12, rbx
    r12 = v5671;

    // 0x1822ba134: mov rcx, r12
    rcx = v5682;

    // 0x1822ba13b: mov r13, r12
    r13 = v5682;

    // 0x1822ba163: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2955;

    // 0x1822ba16e: add rcx, r14
    rcx = v5748;

    // 0x1822ba17f: xor r14, rbx
    r14 = v5786;

    // 0x1822ba186: mov rcx, r14
    rcx = v5795;

    // 0x1822ba18d: mov r12, r14
    r12 = v5795;

    // 0x1822ba1b2: sub r12, r8
    r12 = v5870;

    // 0x1822ba1b5: sub r12, rsi
    r12 = v5878;

    // 0x1822ba1cc: add rdx, rsi
    rdx = v5904;

    // 0x1822ba1e0: add rcx, rax
    rcx = v5922;

    // 0x1822ba1e3: mov rsi, rcx
    rsi = v5934;

    // 0x1822ba1f7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4539;

    // 0x1822ba209: add rax, r8
    rax = v5963;

    // 0x1822ba20c: mov r11, qword ptr [rbp - 0x100]
    r11 = v4845;

    // 0x1822ba213: imul rax, r11
    rax = v5965;

    // 0x1822ba22e: mov r10, qword ptr [rbp - 0x10]
    r10 = v4918;

    // 0x1822ba23d: sub r8, rax
    r8 = v5990;

    // 0x1822ba24d: mov rax, qword ptr [rbp - 0xf8]
    rax = v5211;

    // 0x1822ba254: imul rdx, rax
    rdx = v6035;

    // 0x1822ba27a: or r15, rax
    r15 = v6043;

    // 0x1822ba292: mov rax, qword ptr [rbp - 0x38]
    rax = v2906;

    // 0x1822ba29d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4034;

    // 0x1822ba2a1: add rdx, rax
    rdx = v6118;

    // 0x1822ba2a4: mov rbx, rcx
    rbx = v5957;

    // 0x1822ba2a7: mov rdi, rcx
    rdi = v5957;

    // 0x1822ba2aa: mov rax, qword ptr [rbp - 0x58]
    rax = v3018;

    // 0x1822ba2b6: sub rdx, rbx
    rdx = v6139;

    // 0x1822ba2b9: imul rdx, r11
    rdx = v6168;

    // 0x1822ba2c1: lea rcx, [rbx + rdx]
    rcx = v6176;

    // 0x1822ba2c9: sub rax, rcx
    rax = t13;

    // 0x1822ba2d4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3566;

    // 0x1822ba2df: sub rcx, rbx
    rcx = v6229;

    // 0x1822ba2e5: sub rcx, rax
    rcx = v6245;

    // 0x1822ba303: sub rax, qword ptr [rbp - 0x90]
    rax = v6273;

    // 0x1822ba317: mov r14, qword ptr [rbp - 0x110]
    r14 = v2673;

    // 0x1822ba321: imul rdx, r15
    rdx = v6263;

    // 0x1822ba329: imul rcx, r15
    rcx = v6290;

    // 0x1822ba331: or r15, qword ptr [rbp - 0x80]
    r15 = v6093;

    // 0x1822ba335: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3089;

    // 0x1822ba33c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3115;

    // 0x1822ba343: sub rsi, rax
    rsi = t14;

    // 0x1822ba346: mov rdx, rdi
    rdx = v6149;

    // 0x1822ba349: mov r13, rdi
    r13 = v6149;

    // 0x1822ba350: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3063;

    // 0x1822ba354: sub rdi, rax
    rdi = t15;

    // 0x1822ba357: sub rdi, r13
    rdi = v6370;

    // 0x1822ba35e: mov r10, r11
    r10 = v5973;

    // 0x1822ba361: imul rdi, r11
    rdi = v6378;

    // 0x1822ba365: mov rcx, rdx
    rcx = v6360;

    // 0x1822ba368: mov r11, rdx
    r11 = v6360;

    // 0x1822ba373: mov rax, qword ptr [rbp - 0x78]
    rax = v2997;

    // 0x1822ba377: sub rax, rcx
    rax = v6411;

    // 0x1822ba37a: imul rax, r10
    rax = v6413;

    // 0x1822ba382: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3128;

    // 0x1822ba386: mov rax, qword ptr [rbp - 0x60]
    rax = v3141;

    // 0x1822ba38a: sub rax, rdx
    rax = t16;

    // 0x1822ba391: mov r12, r11
    r12 = v6405;

    // 0x1822ba398: add rdx, r12
    rdx = v6436;

    // 0x1822ba39f: mov rax, qword ptr [rbp - 0x70]
    rax = v3076;

    // 0x1822ba3a3: sub rax, rdx
    rax = t17;

    // 0x1822ba3a6: imul rax, r10
    rax = v6486;

    // 0x1822ba3ae: mov rax, r10
    rax = v6397;

    // 0x1822ba3b1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4918;

    // 0x1822ba3b5: or rax, rbx
    rax = v6509;

    // 0x1822ba3b8: or rax, r11
    rax = v6513;

    // 0x1822ba3be: mov r10, qword ptr [rbp - 0x28]
    r10 = v5826;

    // 0x1822ba3c2: or rax, r10
    rax = v6527;

    // 0x1822ba3c5: mov rdx, qword ptr [rbp - 0x98]
    rdx = t18;

    // 0x1822ba3cc: imul rdx, rax
    rdx = v6543;

    // 0x1822ba3d0: add rdx, r9
    rdx = t19;

    // 0x1822ba3d7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3115;

    // 0x1822ba3de: add rdx, r13
    rdx = v6568;

    // 0x1822ba3e1: sub rsi, r13
    rsi = v6352;

    // 0x1822ba3e4: add rdx, rdi
    rdx = t20;

    // 0x1822ba3e7: sub rsi, rdi
    rsi = t21;

    // 0x1822ba3ea: mov r13, qword ptr [rbp - 0x20]
    r13 = v6378;

    // 0x1822ba3f5: add rdx, rsi
    rdx = v6586;

    // 0x1822ba3f8: sub r13, rsi
    r13 = v6604;

    // 0x1822ba3fb: or r15, r10
    r15 = v6341;

    // 0x1822ba402: add r13, rdx
    r13 = v6616;

    // 0x1822ba409: mov rdx, qword ptr [rbp - 0xb8]
    rdx = t22;

    // 0x1822ba410: imul rdx, rax
    rdx = v6662;

    // 0x1822ba42c: add rdx, rax
    rdx = t23;

    // 0x1822ba433: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2976;

    // 0x1822ba43a: sub rsi, rcx
    rsi = v6705;

    // 0x1822ba43d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5767;

    // 0x1822ba441: sub rdx, rcx
    rdx = v6715;

    // 0x1822ba444: add rcx, rax
    rcx = v6678;

    // 0x1822ba447: mov rax, qword ptr [rbp - 0x78]
    rax = v6421;

    // 0x1822ba44b: sub rsi, rax
    rsi = t24;

    // 0x1822ba44e: sub rdx, rax
    rdx = t25;

    // 0x1822ba451: add rcx, rax
    rcx = t26;

    // 0x1822ba458: mov r11, rbx
    r11 = v6511;

    // 0x1822ba45b: sub rdx, rsi
    rdx = v6743;

    // 0x1822ba45e: add rcx, rsi
    rcx = v6751;

    // 0x1822ba461: imul rdx, r15
    rdx = v6765;

    // 0x1822ba465: add rcx, rdx
    rcx = t27;

    // 0x1822ba46c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6078;

    // 0x1822ba473: sub r8, rbx
    r8 = v6060;

    // 0x1822ba483: mov rax, qword ptr [rbp - 0x80]
    rax = v5638;

    // 0x1822ba48b: sub r8, r13
    r8 = v6806;

    // 0x1822ba49b: mov r8, r10
    r8 = v6534;

    // 0x1822ba4a2: or r8, rax
    r8 = v6824;

    // 0x1822ba4a5: mov rax, qword ptr [rbp - 0x128]
    rax = v3586;

    // 0x1822ba4b3: sub rax, qword ptr [rbp - 0x38]
    rax = v6863;

    // 0x1822ba4bb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6212;

    // 0x1822ba4bf: sub rax, rsi
    rax = v6879;

    // 0x1822ba4c2: mov r10, qword ptr [rbp - 0x30]
    r10 = v6311;

    // 0x1822ba4c9: mov rdx, rax
    rdx = v6899;

    // 0x1822ba4dd: add r9, rsi
    r9 = v6887;

    // 0x1822ba4e0: add r9, r10
    r9 = v6897;

    // 0x1822ba4e7: add r9, rax
    r9 = v6935;

    // 0x1822ba4f1: mov rax, qword ptr [rbp - 0x70]
    rax = v6494;

    // 0x1822ba4f5: add r12, rax
    r12 = v6966;

    // 0x1822ba4f8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6440;

    // 0x1822ba4fc: sub rdx, r12
    rdx = t28;

    // 0x1822ba4ff: add rax, qword ptr [rbp - 0x68]
    rax = t29;

    // 0x1822ba507: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4118;

    // 0x1822ba50e: sub rsi, rax
    rsi = t30;

    // 0x1822ba511: sub rsi, rdx
    rsi = v7000;

    // 0x1822ba514: imul rsi, r15
    rsi = v7008;

    // 0x1822ba518: add rax, rdx
    rax = v6986;

    // 0x1822ba51b: add rax, rsi
    rax = t31;

    // 0x1822ba525: mov rax, qword ptr [rbp - 0x90]
    rax = v3154;

    // 0x1822ba52c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3405;

    // 0x1822ba533: sub rdx, rax
    rdx = v7049;

    // 0x1822ba536: mov rsi, qword ptr [rbp - 8]
    rsi = v6326;

    // 0x1822ba53a: add rax, rsi
    rax = v7059;

    // 0x1822ba540: mov rsi, rdx
    rsi = v7069;

    // 0x1822ba554: add rdx, rax
    rdx = v7061;

    // 0x1822ba568: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3037;

    // 0x1822ba587: add rdx, rax
    rdx = v7136;

    // 0x1822ba5bb: add rax, qword ptr [rbp - 0x120]
    rax = v3156;

    // 0x1822ba5c9: add rax, qword ptr [rbp - 0xe8]
    rax = v7200;

    // 0x1822ba5d7: add rax, rbx
    rax = v7216;

    // 0x1822ba5da: add rax, r13
    rax = v7224;

    // 0x1822ba5dd: add rax, rcx
    rax = v7232;

    // 0x1822ba5f4: mov r12, r14
    r12 = v6298;

    // 0x1822ba5fe: pop rbp
    rbp = v2057;

    // 0x182222b21: mov rsp, r12
    rsp = v7266;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6549;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6643;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6686;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6785;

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
    rcx = v6947;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7028;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7093;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7348;

    // 0x18005c632: mov rsi, rdx
    rsi = v7302;

    // 0x18005c635: imul rsi, r11
    rsi = t32;

    // 0x18005c639: mov rax, rsi
    rax = v7414;

    // 0x18005c63c: shr rax, 0x20
    rax = t33;

    // 0x18005c640: mov rcx, rsi
    rcx = v7414;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t34;

    // 0x18005c647: shr rax, cl
    rax = t35;

    // 0x18005c64a: xor rax, rsi
    rax = t36;

    // 0x18005c64d: imul rax, r11
    rax = t37;

    // 0x18005c651: xor rax, rdx
    rax = t38;

    // 0x18005c65e: imul rdx, rax
    rdx = t39;

    // 0x18005c66c: xor rcx, rdx
    rcx = t40;

    // 0x18005c67e: imul rax, rdx
    rax = t41;

    // 0x18005c68c: xor rsi, rax
    rsi = t42;

    // 0x18005c68f: mov r11, rcx
    r11 = v7469;

    // 0x18005c697: mov rax, r11
    rax = v7499;

    // 0x18005c69a: mul r10
    rax = t43;
    rdx = t44;

    // 0x18005c69d: div r8
    rax = t45;
    rdx = t46;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t47;
    *(uint8_t*)0x7fff001fee4e = t48;
    *(uint8_t*)0x7fff001fee4d = t49;
    *(uint8_t*)0x7fff001fee4c = t50;
    *(uint8_t*)0x7fff001fee4b = t51;
    *(uint8_t*)0x7fff001fee4a = t52;
    *(uint8_t*)0x7fff001fee49 = t53;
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
    *(uint8_t*)0x7fff001fee6f = t54;
    *(uint8_t*)0x7fff001fee6e = t55;
    *(uint8_t*)0x7fff001fee6d = t56;
    *(uint8_t*)0x7fff001fee6c = t57;
    *(uint8_t*)0x7fff001fee6b = t58;
    *(uint8_t*)0x7fff001fee6a = t59;
    *(uint8_t*)0x7fff001fee69 = t60;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t61;
    *(uint8_t*)0x7fff001fee76 = t62;
    *(uint8_t*)0x7fff001fee75 = t63;
    *(uint8_t*)0x7fff001fee74 = t64;
    *(uint8_t*)0x7fff001fee73 = t65;
    *(uint8_t*)0x7fff001fee72 = t66;
    *(uint8_t*)0x7fff001fee71 = t67;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t68;
    *(uint8_t*)0x7fff001fee7e = t69;
    *(uint8_t*)0x7fff001fee7d = t70;
    *(uint8_t*)0x7fff001fee7c = t71;
    *(uint8_t*)0x7fff001fee7b = t72;
    *(uint8_t*)0x7fff001fee7a = t73;
    *(uint8_t*)0x7fff001fee79 = t74;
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
    *(uint8_t*)0x7fff001fee97 = t75;
    *(uint8_t*)0x7fff001fee96 = t76;
    *(uint8_t*)0x7fff001fee95 = t77;
    *(uint8_t*)0x7fff001fee94 = t78;
    *(uint8_t*)0x7fff001fee93 = t79;
    *(uint8_t*)0x7fff001fee92 = t80;
    *(uint8_t*)0x7fff001fee91 = t81;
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
    *(uint8_t*)0x7fff001feeaf = t82;
    *(uint8_t*)0x7fff001feeae = t83;
    *(uint8_t*)0x7fff001feead = t84;
    *(uint8_t*)0x7fff001feeac = t85;
    *(uint8_t*)0x7fff001feeab = t86;
    *(uint8_t*)0x7fff001feeaa = t87;
    *(uint8_t*)0x7fff001feea9 = t88;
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
    *(uint8_t*)0x7fff001fef1f = t89;
    *(uint8_t*)0x7fff001fef1e = t90;
    *(uint8_t*)0x7fff001fef1d = t91;
    *(uint8_t*)0x7fff001fef1c = t92;
    *(uint8_t*)0x7fff001fef1b = t93;
    *(uint8_t*)0x7fff001fef1a = t94;
    *(uint8_t*)0x7fff001fef19 = t95;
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
    *(uint8_t*)0x7fff001fef5f = t96;
    *(uint8_t*)0x7fff001fef5e = t97;
    *(uint8_t*)0x7fff001fef5d = t98;
    *(uint8_t*)0x7fff001fef5c = t99;
    *(uint8_t*)0x7fff001fef5b = t100;
    *(uint8_t*)0x7fff001fef5a = t101;
    *(uint8_t*)0x7fff001fef59 = t102;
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
    *(uint8_t*)0x7fff001fef77 = t103;
    *(uint8_t*)0x7fff001fef76 = t104;
    *(uint8_t*)0x7fff001fef75 = t105;
    *(uint8_t*)0x7fff001fef74 = t106;
    *(uint8_t*)0x7fff001fef73 = t107;
    *(uint8_t*)0x7fff001fef72 = t108;
    *(uint8_t*)0x7fff001fef71 = t109;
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
    *(uint8_t*)0x7fff001fefa7 = t110;
    *(uint8_t*)0x7fff001fefa6 = t111;
    *(uint8_t*)0x7fff001fefa5 = t112;
    *(uint8_t*)0x7fff001fefa4 = t113;
    *(uint8_t*)0x7fff001fefa3 = t114;
    *(uint8_t*)0x7fff001fefa2 = t115;
    *(uint8_t*)0x7fff001fefa1 = t116;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t117;
    *(uint8_t*)0x7fff001fefae = t118;
    *(uint8_t*)0x7fff001fefad = t119;
    *(uint8_t*)0x7fff001fefac = t120;
    *(uint8_t*)0x7fff001fefab = t121;
    *(uint8_t*)0x7fff001fefaa = t122;
    *(uint8_t*)0x7fff001fefa9 = t123;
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
    *(uint8_t*)0x7fff001fee27 = t47;
    *(uint8_t*)0x7fff001fee26 = t48;
    *(uint8_t*)0x7fff001fee25 = t49;
    *(uint8_t*)0x7fff001fee24 = t50;
    *(uint8_t*)0x7fff001fee23 = t51;
    *(uint8_t*)0x7fff001fee22 = t52;
    *(uint8_t*)0x7fff001fee21 = t53;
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

    // 0x182220976: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822cc54f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822cc560: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822b9774: push rbp
    *(uint8_t*)0x7fff001fee37 = t103;
    *(uint8_t*)0x7fff001fee36 = t104;
    *(uint8_t*)0x7fff001fee35 = t105;
    *(uint8_t*)0x7fff001fee34 = t106;
    *(uint8_t*)0x7fff001fee33 = t107;
    *(uint8_t*)0x7fff001fee32 = t108;
    *(uint8_t*)0x7fff001fee31 = t109;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822b9784: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t124;
    *(uint8_t*)0x7fff001fed7e = t125;
    *(uint8_t*)0x7fff001fed7d = t126;
    *(uint8_t*)0x7fff001fed7c = t127;
    *(uint8_t*)0x7fff001fed7b = t128;
    *(uint8_t*)0x7fff001fed7a = t129;
    *(uint8_t*)0x7fff001fed79 = t130;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1822b9793: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1822b97b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcdd8e71cd6f4434;

    // 0x1822b97d1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2855;

    // 0x1822b97e1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x44;
    *(uint8_t*)0x7fff001fed76 = 0xd2;
    *(uint8_t*)0x7fff001fed75 = 0x57;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0x18;
    *(uint8_t*)0x7fff001fed71 = 0xb8;
    *(uint64_t*)0x7fff001fed70 = v2885;

    // 0x1822b97f5: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2906;

    // 0x1822b9806: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xb4;
    *(uint8_t*)0x7fff001fecf6 = 0x98;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0x36;
    *(uint8_t*)0x7fff001fecf3 = 0x30;
    *(uint8_t*)0x7fff001fecf2 = 0x63;
    *(uint8_t*)0x7fff001fecf1 = 0x40;
    *(uint64_t*)0x7fff001fecf0 = v2927;

    // 0x1822b981d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2955;

    // 0x1822b9829: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t131;
    *(uint8_t*)0x7fff001fed8e = t132;
    *(uint8_t*)0x7fff001fed8d = t133;
    *(uint8_t*)0x7fff001fed8c = t134;
    *(uint8_t*)0x7fff001fed8b = t135;
    *(uint8_t*)0x7fff001fed8a = t136;
    *(uint8_t*)0x7fff001fed89 = t137;
    *(uint64_t*)0x7fff001fed88 = v2976;

    // 0x1822b983b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t138;
    *(uint8_t*)0x7fff001fedbe = t139;
    *(uint8_t*)0x7fff001fedbd = t140;
    *(uint8_t*)0x7fff001fedbc = t141;
    *(uint8_t*)0x7fff001fedbb = t142;
    *(uint8_t*)0x7fff001fedba = t143;
    *(uint8_t*)0x7fff001fedb9 = t144;
    *(uint64_t*)0x7fff001fedb8 = v2997;

    // 0x1822b984a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t145;
    *(uint8_t*)0x7fff001fedde = t146;
    *(uint8_t*)0x7fff001feddd = t147;
    *(uint8_t*)0x7fff001feddc = t148;
    *(uint8_t*)0x7fff001feddb = t149;
    *(uint8_t*)0x7fff001fedda = t150;
    *(uint8_t*)0x7fff001fedd9 = t151;
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x1822b9852: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x25;
    *(uint8_t*)0x7fff001fed6e = 0x6b;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0x5e;
    *(uint8_t*)0x7fff001fed6b = 0x8a;
    *(uint8_t*)0x7fff001fed6a = 0xde;
    *(uint8_t*)0x7fff001fed69 = 0xe1;
    *(uint64_t*)0x7fff001fed68 = v3037;

    // 0x1822b985e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t152;
    *(uint8_t*)0x7fff001fed9e = t153;
    *(uint8_t*)0x7fff001fed9d = t154;
    *(uint8_t*)0x7fff001fed9c = t155;
    *(uint8_t*)0x7fff001fed9b = t156;
    *(uint8_t*)0x7fff001fed9a = t157;
    *(uint8_t*)0x7fff001fed99 = t158;
    *(uint64_t*)0x7fff001fed98 = v3050;

    // 0x1822b986a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3063;

    // 0x1822b9873: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t159;
    *(uint8_t*)0x7fff001fedc6 = t160;
    *(uint8_t*)0x7fff001fedc5 = t161;
    *(uint8_t*)0x7fff001fedc4 = t162;
    *(uint8_t*)0x7fff001fedc3 = t163;
    *(uint8_t*)0x7fff001fedc2 = t164;
    *(uint8_t*)0x7fff001fedc1 = t165;
    *(uint64_t*)0x7fff001fedc0 = v3076;

    // 0x1822b987c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t166;
    *(uint8_t*)0x7fff001fed06 = t167;
    *(uint8_t*)0x7fff001fed05 = t168;
    *(uint8_t*)0x7fff001fed04 = t169;
    *(uint8_t*)0x7fff001fed03 = t170;
    *(uint8_t*)0x7fff001fed02 = t171;
    *(uint8_t*)0x7fff001fed01 = t172;
    *(uint64_t*)0x7fff001fed00 = v3089;

    // 0x1822b9888: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t173;
    *(uint8_t*)0x7fff001fee1e = t174;
    *(uint8_t*)0x7fff001fee1d = t175;
    *(uint8_t*)0x7fff001fee1c = t176;
    *(uint8_t*)0x7fff001fee1b = t177;
    *(uint8_t*)0x7fff001fee1a = t178;
    *(uint8_t*)0x7fff001fee19 = t179;
    *(uint64_t*)0x7fff001fee18 = v3102;

    // 0x1822b9894: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t180;
    *(uint8_t*)0x7fff001fed96 = t181;
    *(uint8_t*)0x7fff001fed95 = t182;
    *(uint8_t*)0x7fff001fed94 = t183;
    *(uint8_t*)0x7fff001fed93 = t184;
    *(uint8_t*)0x7fff001fed92 = t185;
    *(uint8_t*)0x7fff001fed91 = t186;
    *(uint64_t*)0x7fff001fed90 = v3115;

    // 0x1822b98a3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t187;
    *(uint8_t*)0x7fff001fedce = t188;
    *(uint8_t*)0x7fff001fedcd = t189;
    *(uint8_t*)0x7fff001fedcc = t190;
    *(uint8_t*)0x7fff001fedcb = t191;
    *(uint8_t*)0x7fff001fedca = t192;
    *(uint8_t*)0x7fff001fedc9 = t193;
    *(uint64_t*)0x7fff001fedc8 = v3128;

    // 0x1822b98af: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t194;
    *(uint8_t*)0x7fff001fedd6 = t195;
    *(uint8_t*)0x7fff001fedd5 = t196;
    *(uint8_t*)0x7fff001fedd4 = t197;
    *(uint8_t*)0x7fff001fedd3 = t198;
    *(uint8_t*)0x7fff001fedd2 = t199;
    *(uint8_t*)0x7fff001fedd1 = t200;
    *(uint64_t*)0x7fff001fedd0 = v3141;

    // 0x1822b98df: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822b9900: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xffdfa4a0b825a75e;

    // 0x1822b9917: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822b9973: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3355;

    // 0x1822b9991: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xa0;
    *(uint8_t*)0x7fff001fecfe = 0xee;
    *(uint8_t*)0x7fff001fecfd = 0xcb;
    *(uint8_t*)0x7fff001fecfc = 0x83;
    *(uint8_t*)0x7fff001fecfb = 0xf0;
    *(uint8_t*)0x7fff001fecfa = 0x1d;
    *(uint8_t*)0x7fff001fecf9 = 0x86;
    *(uint64_t*)0x7fff001fecf8 = v3405;

    // 0x1822b99c6: mov qword ptr [rdx + rbx], rsi
    *(uint8_t*)0x7 = 0x4a;
    *(uint8_t*)0x6 = 0x5e;
    *(uint8_t*)0x5 = 0xe2;
    *(uint8_t*)0x4 = 0x17;
    *(uint8_t*)0x3 = 0x41;
    *(uint8_t*)0x2 = 0x41;
    *(uint8_t*)0x1 = 0xc0;
    *(uint64_t*)0x0 = v3455;

    // 0x1822b9a1e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3566;

    // 0x1822b9a2f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x1b;
    *(uint8_t*)0x7fff001fed0e = 0x9f;
    *(uint8_t*)0x7fff001fed0d = 0x13;
    *(uint8_t*)0x7fff001fed0c = 0xc7;
    *(uint8_t*)0x7fff001fed0b = 0x87;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0xb8;
    *(uint64_t*)0x7fff001fed08 = v3586;

    // 0x1822b9a78: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x4616ad97c7ae9717;

    // 0x1822b9a8b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4616ad97c7ae9718;

    // 0x1822b9a91: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3694;

    // 0x1822b9a95: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x1821d3897 = 0x0;
    *(uint8_t*)0x1821d3896 = 0x0;
    *(uint8_t*)0x1821d3895 = 0x0;
    *(uint8_t*)0x1821d3894 = 0x0;
    *(uint8_t*)0x1821d3893 = 0x8d;
    *(uint8_t*)0x1821d3892 = 0x5;
    *(uint8_t*)0x1821d3891 = 0x50;
    *(uint64_t*)0x1821d3890 = v3636;

    // 0x1822b9afe: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xbd;
    *(uint64_t*)0x7fff001fed10 = v3156;

    // 0x1822b9b5d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x1822b9b6e: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x1821d389f = 0x0;
    *(uint8_t*)0x1821d389e = 0x0;
    *(uint8_t*)0x1821d389d = 0x0;
    *(uint8_t*)0x1821d389c = 0x0;
    *(uint8_t*)0x1821d389b = 0x6d;
    *(uint8_t*)0x1821d389a = 0x1a;
    *(uint8_t*)0x1821d3899 = 0xe7;
    *(uint64_t*)0x1821d3898 = v3953;

    // 0x1822b9bb0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4034;

    // 0x1822b9bc5: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x1822b9bf7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x4a;
    *(uint8_t*)0x7fff001fedae = 0x5e;
    *(uint8_t*)0x7fff001fedad = 0xe2;
    *(uint8_t*)0x7fff001fedac = 0x17;
    *(uint8_t*)0x7fff001fedab = 0x41;
    *(uint8_t*)0x7fff001fedaa = 0x41;
    *(uint8_t*)0x7fff001feda9 = 0xc0;
    *(uint64_t*)0x7fff001feda8 = v4118;

    // 0x1822b9cb6: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3154;

    // 0x1822b9cf3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x9d;
    *(uint8_t*)0x7fff001fed1e = 0xa3;
    *(uint8_t*)0x7fff001fed1d = 0x4c;
    *(uint8_t*)0x7fff001fed1c = 0x83;
    *(uint8_t*)0x7fff001fed1b = 0x30;
    *(uint8_t*)0x7fff001fed1a = 0xce;
    *(uint8_t*)0x7fff001fed19 = 0xd8;
    *(uint64_t*)0x7fff001fed18 = v4412;

    // 0x1822b9d2c: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1822b9d51: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc22e0d0c5f654282;

    // 0x1822b9d5f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4539;

    // 0x1822b9e6d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4845;

    // 0x1822b9ea8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4918;

    // 0x1822b9eb6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x16;
    *(uint8_t*)0x7fff001fed2e = 0x5;
    *(uint8_t*)0x7fff001fed2d = 0x24;
    *(uint8_t*)0x7fff001fed2c = 0x5d;
    *(uint8_t*)0x7fff001fed2b = 0x1f;
    *(uint8_t*)0x7fff001fed2a = 0x70;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4947;

    // 0x1822b9f9c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5211;

    // 0x1822b9ff0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa0f6aa3b120b67e9;

    // 0x1822ba10e: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5638;

    // 0x1822ba15c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa5beab1d2a1312e7;

    // 0x1822ba167: add qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t201;
    *(uint8_t*)0x7fff001fed7e = t202;
    *(uint8_t*)0x7fff001fed7d = t203;
    *(uint8_t*)0x7fff001fed7c = t204;
    *(uint8_t*)0x7fff001fed7b = t205;
    *(uint8_t*)0x7fff001fed7a = t206;
    *(uint8_t*)0x7fff001fed79 = t207;
    *(uint64_t*)0x7fff001fed78 = t22;

    // 0x1822ba171: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0xd0;
    *(uint8_t*)0x7fff001fede5 = 0x58;
    *(uint8_t*)0x7fff001fede4 = 0x8b;
    *(uint8_t*)0x7fff001fede3 = 0x2c;
    *(uint8_t*)0x7fff001fede2 = 0xaa;
    *(uint8_t*)0x7fff001fede1 = 0xcd;
    *(uint64_t*)0x7fff001fede0 = v5767;

    // 0x1822ba19e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5826;

    // 0x1822ba1e6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x7;
    *(uint8_t*)0x7fff001fed5e = 0xb6;
    *(uint8_t*)0x7fff001fed5d = 0xfa;
    *(uint8_t*)0x7fff001fed5c = 0x4;
    *(uint8_t*)0x7fff001fed5b = 0xe9;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0xb8;
    *(uint64_t*)0x7fff001fed58 = v5934;

    // 0x1822ba217: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x2f;
    *(uint8_t*)0x7fff001fed46 = 0x23;
    *(uint8_t*)0x7fff001fed45 = 0xa0;
    *(uint8_t*)0x7fff001fed44 = 0xba;
    *(uint8_t*)0x7fff001fed43 = 0x9b;
    *(uint8_t*)0x7fff001fed42 = 0xbe;
    *(uint8_t*)0x7fff001fed41 = 0x19;
    *(uint64_t*)0x7fff001fed40 = v5975;

    // 0x1822ba236: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6010;

    // 0x1822ba258: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x78;
    *(uint8_t*)0x7fff001fed56 = 0xa2;
    *(uint8_t*)0x7fff001fed55 = 0x37;
    *(uint8_t*)0x7fff001fed54 = 0x31;
    *(uint8_t*)0x7fff001fed53 = 0x97;
    *(uint8_t*)0x7fff001fed52 = 0x5;
    *(uint8_t*)0x7fff001fed51 = 0x62;
    *(uint64_t*)0x7fff001fed50 = v6045;

    // 0x1822ba273: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6078;

    // 0x1822ba296: add qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t208;
    *(uint8_t*)0x7fff001fed9e = t209;
    *(uint8_t*)0x7fff001fed9d = t210;
    *(uint8_t*)0x7fff001fed9c = t211;
    *(uint8_t*)0x7fff001fed9b = t212;
    *(uint8_t*)0x7fff001fed9a = t213;
    *(uint8_t*)0x7fff001fed99 = t214;
    *(uint64_t*)0x7fff001fed98 = t18;

    // 0x1822ba2b2: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6153;

    // 0x1822ba2bd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x2a;
    *(uint8_t*)0x7fff001fedee = 0xb0;
    *(uint8_t*)0x7fff001feded = 0x28;
    *(uint8_t*)0x7fff001fedec = 0x4b;
    *(uint8_t*)0x7fff001fedeb = 0x64;
    *(uint8_t*)0x7fff001fedea = 0xa2;
    *(uint8_t*)0x7fff001fede9 = 0xa1;
    *(uint64_t*)0x7fff001fede8 = v6176;

    // 0x1822ba2c5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x2a;
    *(uint8_t*)0x7fff001fedf6 = 0xb0;
    *(uint8_t*)0x7fff001fedf5 = 0x28;
    *(uint8_t*)0x7fff001fedf4 = 0x4b;
    *(uint8_t*)0x7fff001fedf3 = 0x64;
    *(uint8_t*)0x7fff001fedf2 = 0xa2;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v6191;

    // 0x1822ba2d0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6212;

    // 0x1822ba31e: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = 0x7;
    *(uint8_t*)0x7fff001fee46 = 0xb6;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0xe9;
    *(uint8_t*)0x7fff001fee42 = 0xee;
    *(uint8_t*)0x7fff001fee41 = 0xb8;
    *(uint64_t*)0x7fff001fee40 = v5942;

    // 0x1822ba325: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x8d;
    *(uint8_t*)0x7fff001fee02 = 0x5;
    *(uint8_t*)0x7fff001fee01 = 0x50;
    *(uint64_t*)0x7fff001fee00 = v6311;

    // 0x1822ba32d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x80;
    *(uint8_t*)0x7fff001fee2a = 0xb6;
    *(uint8_t*)0x7fff001fee29 = 0x46;
    *(uint64_t*)0x7fff001fee28 = v6326;

    // 0x1822ba35a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t215;
    *(uint8_t*)0x7fff001fee16 = t216;
    *(uint8_t*)0x7fff001fee15 = t217;
    *(uint8_t*)0x7fff001fee14 = t218;
    *(uint8_t*)0x7fff001fee13 = t219;
    *(uint8_t*)0x7fff001fee12 = t220;
    *(uint8_t*)0x7fff001fee11 = t221;
    *(uint64_t*)0x7fff001fee10 = v6378;

    // 0x1822ba37e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t222;
    *(uint8_t*)0x7fff001fedbe = t223;
    *(uint8_t*)0x7fff001fedbd = t224;
    *(uint8_t*)0x7fff001fedbc = t225;
    *(uint8_t*)0x7fff001fedbb = t226;
    *(uint8_t*)0x7fff001fedba = t227;
    *(uint8_t*)0x7fff001fedb9 = t228;
    *(uint64_t*)0x7fff001fedb8 = v6421;

    // 0x1822ba38d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t229;
    *(uint8_t*)0x7fff001fedd6 = t230;
    *(uint8_t*)0x7fff001fedd5 = t231;
    *(uint8_t*)0x7fff001fedd4 = t232;
    *(uint8_t*)0x7fff001fedd3 = t233;
    *(uint8_t*)0x7fff001fedd2 = t234;
    *(uint8_t*)0x7fff001fedd1 = t235;
    *(uint64_t*)0x7fff001fedd0 = v6440;

    // 0x1822ba39b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t236;
    *(uint8_t*)0x7fff001fedce = t237;
    *(uint8_t*)0x7fff001fedcd = t238;
    *(uint8_t*)0x7fff001fedcc = t239;
    *(uint8_t*)0x7fff001fedcb = t240;
    *(uint8_t*)0x7fff001fedca = t241;
    *(uint8_t*)0x7fff001fedc9 = t242;
    *(uint64_t*)0x7fff001fedc8 = v6465;

    // 0x1822ba3aa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t243;
    *(uint8_t*)0x7fff001fedc6 = t244;
    *(uint8_t*)0x7fff001fedc5 = t245;
    *(uint8_t*)0x7fff001fedc4 = t246;
    *(uint8_t*)0x7fff001fedc3 = t247;
    *(uint8_t*)0x7fff001fedc2 = t248;
    *(uint8_t*)0x7fff001fedc1 = t249;
    *(uint64_t*)0x7fff001fedc0 = v6494;

    // 0x1822ba3d3: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
    *(uint64_t*)0x7fff001fee48 = v6549;

    // 0x1822ba405: mov qword ptr [r14 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
    *(uint64_t*)0x7fff001fee70 = v6643;

    // 0x1822ba42f: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
    *(uint64_t*)0x7fff001fee90 = v6686;

    // 0x1822ba468: mov qword ptr [r14 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t271;
    *(uint8_t*)0x7fff001feeae = t272;
    *(uint8_t*)0x7fff001feead = t273;
    *(uint8_t*)0x7fff001feeac = t274;
    *(uint8_t*)0x7fff001feeab = t275;
    *(uint8_t*)0x7fff001feeaa = t276;
    *(uint8_t*)0x7fff001feea9 = t277;
    *(uint64_t*)0x7fff001feea8 = v6785;

    // 0x1822ba4ea: mov qword ptr [r14 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x8d;
    *(uint8_t*)0x7fff001fefa2 = 0x5;
    *(uint8_t*)0x7fff001fefa1 = 0x50;
    *(uint64_t*)0x7fff001fefa0 = v6947;

    // 0x1822ba51e: mov qword ptr [r14 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t278;
    *(uint8_t*)0x7fff001fefae = t279;
    *(uint8_t*)0x7fff001fefad = t280;
    *(uint8_t*)0x7fff001fefac = t281;
    *(uint8_t*)0x7fff001fefab = t282;
    *(uint8_t*)0x7fff001fefaa = t283;
    *(uint8_t*)0x7fff001fefa9 = t284;
    *(uint64_t*)0x7fff001fefa8 = v7028;

    // 0x1822ba557: mov qword ptr [r14 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v7093;

    // 0x1822ba58a: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfc;
    *(uint8_t*)0x7fff001fefde = 0xae;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0x18;
    *(uint8_t*)0x7fff001fefdb = 0xd3;
    *(uint8_t*)0x7fff001fefda = 0x9c;
    *(uint8_t*)0x7fff001fefd9 = 0x72;
    *(uint64_t*)0x7fff001fefd8 = v7138;

    // 0x1822ba5a5: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7167;

    // 0x182222b24: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x182222b29;

    // 0x182222b31: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x182222b36;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t285;
    *(uint8_t*)0x7fff001feff6 = t286;
    *(uint8_t*)0x7fff001feff5 = t287;
    *(uint8_t*)0x7fff001feff4 = t288;
    *(uint8_t*)0x7fff001feff3 = t289;
    *(uint8_t*)0x7fff001feff2 = t290;
    *(uint8_t*)0x7fff001feff1 = t291;
    *(uint64_t*)0x7fff001feff0 = v7338;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t292;
    *(uint8_t*)0x7fff001fefee = t293;
    *(uint8_t*)0x7fff001fefed = t294;
    *(uint8_t*)0x7fff001fefec = t295;
    *(uint8_t*)0x7fff001fefeb = t296;
    *(uint8_t*)0x7fff001fefea = t297;
    *(uint8_t*)0x7fff001fefe9 = t298;
    *(uint64_t*)0x7fff001fefe8 = v7328;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t299;
    *(uint8_t*)0x7fff001fefe6 = t300;
    *(uint8_t*)0x7fff001fefe5 = t301;
    *(uint8_t*)0x7fff001fefe4 = t302;
    *(uint8_t*)0x7fff001fefe3 = t303;
    *(uint8_t*)0x7fff001fefe2 = t304;
    *(uint8_t*)0x7fff001fefe1 = t305;
    *(uint64_t*)0x7fff001fefe0 = v7294;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7350;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t306;
```
