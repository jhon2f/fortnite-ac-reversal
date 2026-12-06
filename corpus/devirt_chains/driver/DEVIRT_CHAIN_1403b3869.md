# Devirtualized pseudocode — chain driver_1403b3869

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3869` |
| seed | `0xec5e3cae9777a2e9` |
| insns_emulated | `3431` |
| expected_insns | `958` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 903 |
| raw mem_writes | 5968 |
| stmts after lifting | 2133 |
| constant-only writes before fold | 1337 |
| constant-only writes after fold  | 1337 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 725 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.11 |

## Final register state (meta.final_regs)

```
   rax = 0x58
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12d8
```

## CSE common sub-expressions

```
    t1 = (v2999 + v2884)
    t2 = (v3025 + v3006)
    t3 = (v2831 - v3089)
    t4 = (v5638 ^ v5646)
    t5 = (v5655 - v5648)
    t6 = (v5673 - v5682)
    t7 = (v5692 + v5684)
    t8 = (v5706 - v5702)
    t9 = (v5722 + v2884)
   t10 = (v5724 + v5734)
   t11 = (v5760 - v5648)
   t12 = (v5682 + v5702)
   t13 = (v5770 - v5702)
   t14 = (v5954 ^ v5646)
   t15 = zext<?>(v5980)
   t16 = (v5983 - v5981)
   t17 = (v5962 - v5981)
   t18 = (v6064 - v6062)
   t19 = (v6103 - v3006)
   t20 = (v5752 - v6175)
   t21 = (v6959 + v6948)
   t22 = (v7010 - v7008)
   t23 = (v7045 - v7052)
   t24 = (v7062 + v7054)
   t25 = (v7097 - v7095)
   t26 = (v7123 - v7113)
   t27 = (v7113 + v7135)
   t28 = (v7099 - v7147)
   t29 = (v6948 - v7167)
   t30 = extract<63:56>(v2048)
   t31 = extract<55:48>(v2048)
   t32 = extract<47:40>(v2048)
   t33 = extract<39:32>(v2048)
   t34 = extract<31:24>(v2048)
   t35 = extract<23:16>(v2048)
   t36 = extract<15:8>(v2048)
   t37 = extract<63:56>(v2050)
   t38 = extract<55:48>(v2050)
   t39 = extract<47:40>(v2050)
   t40 = extract<39:32>(v2050)
   t41 = extract<31:24>(v2050)
   t42 = extract<23:16>(v2050)
   t43 = extract<15:8>(v2050)
   t44 = extract<63:56>(v2054)
   t45 = extract<55:48>(v2054)
   t46 = extract<47:40>(v2054)
   t47 = extract<39:32>(v2054)
   t48 = extract<31:24>(v2054)
   t49 = extract<23:16>(v2054)
   t50 = extract<15:8>(v2054)
   t51 = extract<63:56>(v2058)
   t52 = extract<55:48>(v2058)
   t53 = extract<47:40>(v2058)
   t54 = extract<39:32>(v2058)
   t55 = extract<31:24>(v2058)
   t56 = extract<23:16>(v2058)
   t57 = extract<15:8>(v2058)
   t58 = extract<63:56>(v2056)
   t59 = extract<55:48>(v2056)
   t60 = extract<47:40>(v2056)
   t61 = extract<39:32>(v2056)
   t62 = extract<31:24>(v2056)
   t63 = extract<23:16>(v2056)
   t64 = extract<15:8>(v2056)
   t65 = extract<63:56>(v2051)
   t66 = extract<55:48>(v2051)
   t67 = extract<47:40>(v2051)
   t68 = extract<39:32>(v2051)
   t69 = extract<31:24>(v2051)
   t70 = extract<23:16>(v2051)
   t71 = extract<15:8>(v2051)
   t72 = extract<63:56>(v2053)
   t73 = extract<55:48>(v2053)
   t74 = extract<47:40>(v2053)
   t75 = extract<39:32>(v2053)
   t76 = extract<31:24>(v2053)
   t77 = extract<23:16>(v2053)
   t78 = extract<15:8>(v2053)
   t79 = extract<63:56>(v2055)
   t80 = extract<55:48>(v2055)
   t81 = extract<47:40>(v2055)
   t82 = extract<39:32>(v2055)
   t83 = extract<31:24>(v2055)
   t84 = extract<23:16>(v2055)
   t85 = extract<15:8>(v2055)
   t86 = extract<63:56>(v2057)
   t87 = extract<55:48>(v2057)
   t88 = extract<47:40>(v2057)
   t89 = extract<39:32>(v2057)
   t90 = extract<31:24>(v2057)
   t91 = extract<23:16>(v2057)
   t92 = extract<15:8>(v2057)
   t93 = extract<63:56>(v2403)
   t94 = extract<55:48>(v2403)
   t95 = extract<47:40>(v2403)
   t96 = extract<39:32>(v2403)
   t97 = extract<31:24>(v2403)
   t98 = extract<23:16>(v2403)
   t99 = extract<15:8>(v2403)
  t100 = extract<63:56>(v2059)
  t101 = extract<55:48>(v2059)
  t102 = extract<47:40>(v2059)
  t103 = extract<39:32>(v2059)
  t104 = extract<31:24>(v2059)
  t105 = extract<23:16>(v2059)
  t106 = extract<15:8>(v2059)
  t107 = extract<63:56>(v2049)
  t108 = extract<55:48>(v2049)
  t109 = extract<47:40>(v2049)
  t110 = extract<39:32>(v2049)
  t111 = extract<31:24>(v2049)
  t112 = extract<23:16>(v2049)
  t113 = extract<15:8>(v2049)
  t114 = extract<63:56>(v2884)
  t115 = extract<55:48>(v2884)
  t116 = extract<47:40>(v2884)
  t117 = extract<39:32>(v2884)
  t118 = extract<31:24>(v2884)
  t119 = extract<23:16>(v2884)
  t120 = extract<15:8>(v2884)
  t121 = extract<63:56>(v3006)
  t122 = extract<55:48>(v3006)
  t123 = extract<47:40>(v3006)
  t124 = extract<39:32>(v3006)
  t125 = extract<31:24>(v3006)
  t126 = extract<23:16>(v3006)
  t127 = extract<15:8>(v3006)
  t128 = extract<63:56>(v3027)
  t129 = extract<55:48>(v3027)
  t130 = extract<47:40>(v3027)
  t131 = extract<39:32>(v3027)
  t132 = extract<31:24>(v3027)
  t133 = extract<23:16>(v3027)
  t134 = extract<15:8>(v3027)
  t135 = extract<63:56>(v3061)
  t136 = extract<55:48>(v3061)
  t137 = extract<47:40>(v3061)
  t138 = extract<39:32>(v3061)
  t139 = extract<31:24>(v3061)
  t140 = extract<23:16>(v3061)
  t141 = extract<15:8>(v3061)
  t142 = extract<63:56>(v3074)
  t143 = extract<55:48>(v3074)
  t144 = extract<47:40>(v3074)
  t145 = extract<39:32>(v3074)
  t146 = extract<31:24>(v3074)
  t147 = extract<23:16>(v3074)
  t148 = extract<15:8>(v3074)
  t149 = extract<63:56>(v3091)
  t150 = extract<55:48>(v3091)
  t151 = extract<47:40>(v3091)
  t152 = extract<39:32>(v3091)
  t153 = extract<31:24>(v3091)
  t154 = extract<23:16>(v3091)
  t155 = extract<15:8>(v3091)
  t156 = extract<63:56>(v3117)
  t157 = extract<55:48>(v3117)
  t158 = extract<47:40>(v3117)
  t159 = extract<39:32>(v3117)
  t160 = extract<31:24>(v3117)
  t161 = extract<23:16>(v3117)
  t162 = extract<15:8>(v3117)
  t163 = extract<63:56>(v3143)
  t164 = extract<55:48>(v3143)
  t165 = extract<47:40>(v3143)
  t166 = extract<39:32>(v3143)
  t167 = extract<31:24>(v3143)
  t168 = extract<23:16>(v3143)
  t169 = extract<15:8>(v3143)
  t170 = extract<63:56>(v3156)
  t171 = extract<55:48>(v3156)
  t172 = extract<47:40>(v3156)
  t173 = extract<39:32>(v3156)
  t174 = extract<31:24>(v3156)
  t175 = extract<23:16>(v3156)
  t176 = extract<15:8>(v3156)
  t177 = extract<63:56>(v3169)
  t178 = extract<55:48>(v3169)
  t179 = extract<47:40>(v3169)
  t180 = extract<39:32>(v3169)
  t181 = extract<31:24>(v3169)
  t182 = extract<23:16>(v3169)
  t183 = extract<15:8>(v3169)
  t184 = extract<63:56>(v3182)
  t185 = extract<55:48>(v3182)
  t186 = extract<47:40>(v3182)
  t187 = extract<39:32>(v3182)
  t188 = extract<31:24>(v3182)
  t189 = extract<23:16>(v3182)
  t190 = extract<15:8>(v3182)
  t191 = extract<63:56>(v3035)
  t192 = extract<55:48>(v3035)
  t193 = extract<47:40>(v3035)
  t194 = extract<39:32>(v3035)
  t195 = extract<31:24>(v3035)
  t196 = extract<23:16>(v3035)
  t197 = extract<15:8>(v3035)
  t198 = extract<7:0>(v3169)
  t199 = extract<31:0>(v3169)
  t200 = extract<63:56>(v3089)
  t201 = extract<55:48>(v3089)
  t202 = extract<47:40>(v3089)
  t203 = extract<39:32>(v3089)
  t204 = extract<31:24>(v3089)
  t205 = extract<23:16>(v3089)
  t206 = extract<15:8>(v3089)
  t207 = extract<63:56>(v5924)
  t208 = extract<55:48>(v5924)
  t209 = extract<47:40>(v5924)
  t210 = extract<39:32>(v5924)
  t211 = extract<31:24>(v5924)
  t212 = extract<23:16>(v5924)
  t213 = extract<15:8>(v5924)
  t214 = extract<63:56>(v5962)
  t215 = extract<55:48>(v5962)
  t216 = extract<47:40>(v5962)
  t217 = extract<39:32>(v5962)
  t218 = extract<31:24>(v5962)
  t219 = extract<23:16>(v5962)
  t220 = extract<15:8>(v5962)
  t221 = extract<63:56>(v6043)
  t222 = extract<55:48>(v6043)
  t223 = extract<47:40>(v6043)
  t224 = extract<39:32>(v6043)
  t225 = extract<63:56>(v6105)
  t226 = extract<55:48>(v6105)
  t227 = extract<47:40>(v6105)
  t228 = extract<39:32>(v6105)
  t229 = extract<31:24>(v6105)
  t230 = extract<23:16>(v6105)
  t231 = extract<15:8>(v6105)
  t232 = extract<63:56>(v6189)
  t233 = extract<55:48>(v6189)
  t234 = extract<47:40>(v6189)
  t235 = extract<39:32>(v6189)
  t236 = extract<31:24>(v6189)
  t237 = extract<23:16>(v6189)
  t238 = extract<15:8>(v6189)
  t239 = extract<63:56>(v6208)
  t240 = extract<55:48>(v6208)
  t241 = extract<47:40>(v6208)
  t242 = extract<39:32>(v6208)
  t243 = extract<31:24>(v6208)
  t244 = extract<23:16>(v6208)
  t245 = extract<15:8>(v6208)
  t246 = extract<63:56>(v6866)
  t247 = extract<55:48>(v6866)
  t248 = extract<47:40>(v6866)
  t249 = extract<39:32>(v6866)
  t250 = extract<31:24>(v6866)
  t251 = extract<23:16>(v6866)
  t252 = extract<15:8>(v6866)
  t253 = extract<63:56>(v6879)
  t254 = extract<55:48>(v6879)
  t255 = extract<47:40>(v6879)
  t256 = extract<39:32>(v6879)
  t257 = extract<63:56>(v6892)
  t258 = extract<55:48>(v6892)
  t259 = extract<47:40>(v6892)
  t260 = extract<39:32>(v6892)
  t261 = extract<31:24>(v6892)
  t262 = extract<23:16>(v6892)
  t263 = extract<15:8>(v6892)
  t264 = extract<63:56>(v6905)
  t265 = extract<55:48>(v6905)
  t266 = extract<47:40>(v6905)
  t267 = extract<39:32>(v6905)
  t268 = extract<31:24>(v6905)
  t269 = extract<23:16>(v6905)
  t270 = extract<15:8>(v6905)
  t271 = extract<63:56>(v6989)
  t272 = extract<55:48>(v6989)
  t273 = extract<47:40>(v6989)
  t274 = extract<39:32>(v6989)
  t275 = extract<31:24>(v6989)
  t276 = extract<23:16>(v6989)
  t277 = extract<15:8>(v6989)
  t278 = extract<63:56>(v7024)
  t279 = extract<55:48>(v7024)
  t280 = extract<47:40>(v7024)
  t281 = extract<39:32>(v7024)
  t282 = extract<31:24>(v7024)
  t283 = extract<23:16>(v7024)
  t284 = extract<15:8>(v7024)
  t285 = extract<63:56>(v7076)
  t286 = extract<55:48>(v7076)
  t287 = extract<47:40>(v7076)
  t288 = extract<39:32>(v7076)
  t289 = extract<31:24>(v7076)
  t290 = extract<23:16>(v7076)
  t291 = extract<15:8>(v7076)
  t292 = extract<63:56>(v7187)
  t293 = extract<55:48>(v7187)
  t294 = extract<47:40>(v7187)
  t295 = extract<39:32>(v7187)
  t296 = extract<31:24>(v7187)
  t297 = extract<23:16>(v7187)
  t298 = extract<15:8>(v7187)
  t299 = extract<7:0>(v7634)
  t300 = (0x2 * extract<7:0>(v7634))
  t301 = (0x3 * extract<7:0>(v7634))
  t302 = (0x4 * extract<7:0>(v7634))
  t303 = (0x5 * extract<7:0>(v7634))
  t304 = (0x6 * extract<7:0>(v7634))
  t305 = (0x7 * extract<7:0>(v7634))
  t306 = (0x8 * extract<7:0>(v7634))
  t307 = (0x9 * extract<7:0>(v7634))
  t308 = (0xa * extract<7:0>(v7634))
  t309 = (0xb * extract<7:0>(v7634))
  t310 = (0xc * extract<7:0>(v7634))
  t311 = (0xd * extract<7:0>(v7634))
  t312 = (0xe * extract<7:0>(v7634))
  t313 = (0xf * extract<7:0>(v7634))
  t314 = (0x10 * extract<7:0>(v7634))
  t315 = (0x11 * extract<7:0>(v7634))
  t316 = (0x12 * extract<7:0>(v7634))
  t317 = (0x13 * extract<7:0>(v7634))
  t318 = (0x14 * extract<7:0>(v7634))
  t319 = (0x15 * extract<7:0>(v7634))
  t320 = (0x16 * extract<7:0>(v7634))
  t321 = (0x17 * extract<7:0>(v7634))
  t322 = (0x18 * extract<7:0>(v7634))
  t323 = (0x19 * extract<7:0>(v7634))
  t324 = (0x1a * extract<7:0>(v7634))
  t325 = (0x1b * extract<7:0>(v7634))
  t326 = (0x1c * extract<7:0>(v7634))
  t327 = (0x1d * extract<7:0>(v7634))
  t328 = (0x1e * extract<7:0>(v7634))
  t329 = (0x1f * extract<7:0>(v7634))
  t330 = (0x20 * extract<7:0>(v7634))
  t331 = (0x21 * extract<7:0>(v7634))
  t332 = (0x22 * extract<7:0>(v7634))
  t333 = (0x23 * extract<7:0>(v7634))
  t334 = (0x24 * extract<7:0>(v7634))
  t335 = (0x25 * extract<7:0>(v7634))
  t336 = (0x26 * extract<7:0>(v7634))
  t337 = (0x27 * extract<7:0>(v7634))
  t338 = (0x28 * extract<7:0>(v7634))
  t339 = (0x29 * extract<7:0>(v7634))
  t340 = (0x2a * extract<7:0>(v7634))
  t341 = (0x2b * extract<7:0>(v7634))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14170857c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a85426: mov rbp, rsp
    rbp = v2796;

    // 0x140a85430: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140a85438: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x140a85454: mov r9, rdx
    r9 = v2831;

    // 0x140a8545a: mov rax, r9
    rax = v2835;

    // 0x140a8547f: mov rcx, rax
    rcx = v2880;

    // 0x140a85482: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a854be: or r11, rcx
    r11 = v2882;

    // 0x140a854c1: mov r8, rcx
    r8 = v2882;

    // 0x140a854cf: add rdi, rsi
    rdi = v2981;

    // 0x140a854df: add rcx, rax
    rcx = t1;

    // 0x140a854f0: add rax, rcx
    rax = t2;

    // 0x140a854f3: mov r15, rax
    r15 = v3027;

    // 0x140a854fd: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140a85508: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a85511: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a8551f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a85524: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a85533: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a85542: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140a8554e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a8555a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140a85566: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a85575: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a85584: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140a85593: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x140a855b6: mov rbx, r9
    rbx = v2835;

    // 0x140a855d0: add rdi, r15
    rdi = v3243;

    // 0x140a855e4: sub rdx, rcx
    rdx = t3;

    // 0x140a85615: mov r11, qword ptr [rbp - 8]
    r11 = v2914;

    // 0x140a85619: imul rax, r11
    rax = v3319;

    // 0x140a85658: sub r9, rdi
    r9 = v3391;

    // 0x140a8566b: add rax, rdi
    rax = v3417;

    // 0x140a85676: add rax, rbx
    rax = v3425;

    // 0x140a85691: mov rax, qword ptr [rbp - 0xa8]
    rax = v3104;

    // 0x140a8569c: mov r9, rdx
    r9 = v3467;

    // 0x140a856bf: imul rbx, r11
    rbx = v3494;

    // 0x140a856f1: mov r9, r10
    r9 = v3087;

    // 0x140a856fb: mov rcx, r9
    rcx = v3574;

    // 0x140a85702: mov rbx, r9
    rbx = v3574;

    // 0x140a8570c: add rax, r15
    rax = v3559;

    // 0x140a85727: mov r9, r10
    r9 = v3087;

    // 0x140a85731: mov rcx, r9
    rcx = v3644;

    // 0x140a85738: mov r15, r9
    r15 = v3644;

    // 0x140a8576a: mov r12, r10
    r12 = v3087;

    // 0x140a85774: mov rcx, r12
    rcx = v3723;

    // 0x140a8577b: mov rdi, r12
    rdi = v3723;

    // 0x140a85799: mov r12, r10
    r12 = v3087;

    // 0x140a857a3: mov rcx, r12
    rcx = v3781;

    // 0x140a857aa: mov r13, r12
    r13 = v3781;

    // 0x140a857f2: mov rcx, r10
    rcx = v3871;

    // 0x140a857f9: mov r12, r10
    r12 = v3871;

    // 0x140a85835: mov r15, rdx
    r15 = v3467;

    // 0x140a85838: xor r15, rdi
    r15 = v3950;

    // 0x140a8583f: mov rcx, r15
    rcx = v3961;

    // 0x140a85846: mov rbx, r15
    rbx = v3961;

    // 0x140a8585a: mov r13, rdx
    r13 = v3467;

    // 0x140a8585d: xor r13, r12
    r13 = v3990;

    // 0x140a85864: mov rcx, r13
    rcx = v4001;

    // 0x140a8586b: mov r10, r13
    r10 = v4001;

    // 0x140a8589d: mov r15, rdx
    r15 = v3467;

    // 0x140a858a0: xor r15, rbx
    r15 = v4068;

    // 0x140a858a7: mov rcx, r15
    rcx = v4079;

    // 0x140a858ae: mov r12, r15
    r12 = v4079;

    // 0x140a858d3: mov r11, r14
    r11 = v2820;

    // 0x140a858e1: mov r8, qword ptr [rbp - 8]
    r8 = v2914;

    // 0x140a858f9: sub rbx, r9
    rbx = v4176;

    // 0x140a85903: imul rbx, rax
    rbx = v4186;

    // 0x140a85918: mov r12, rdx
    r12 = v3467;

    // 0x140a8591b: xor r12, r15
    r12 = v4207;

    // 0x140a85922: mov rcx, r12
    rcx = v4218;

    // 0x140a85929: mov r13, r12
    r13 = v4218;

    // 0x140a8595b: mov r8, rax
    r8 = v4288;

    // 0x140a8596c: xor rdx, rdi
    rdx = v4308;

    // 0x140a85973: mov rcx, rdx
    rcx = v4317;

    // 0x140a8597a: mov rax, rdx
    rax = v4317;

    // 0x140a85995: add rbx, r9
    rbx = v4194;

    // 0x140a85998: mov rcx, rax
    rcx = v4357;

    // 0x140a859b9: mov r9, rsi
    r9 = v3195;

    // 0x140a859c3: mov rcx, r9
    rcx = v4418;

    // 0x140a859ca: mov r8, r9
    r8 = v4418;

    // 0x140a859d4: add rdx, rbx
    rdx = v4375;

    // 0x140a859e8: mov r10, rsi
    r10 = v3195;

    // 0x140a859f2: mov rcx, r10
    rcx = v4477;

    // 0x140a859f9: mov r9, r10
    r9 = v4477;

    // 0x140a85a24: mov rbx, rsi
    rbx = v3195;

    // 0x140a85a2e: mov rcx, rbx
    rcx = v4544;

    // 0x140a85a35: mov r8, rbx
    r8 = v4544;

    // 0x140a85a53: mov rbx, rsi
    rbx = v3195;

    // 0x140a85a5d: mov rcx, rbx
    rcx = v4602;

    // 0x140a85a64: mov r15, rbx
    r15 = v4602;

    // 0x140a85a95: mov r14, qword ptr [rbp - 0x10]
    r14 = v2882;

    // 0x140a85a9c: mov r8, r11
    r8 = v4139;

    // 0x140a85aba: mov r11, r10
    r11 = v4710;

    // 0x140a85acd: mov rdi, rsi
    rdi = v3195;

    // 0x140a85ad7: mov rcx, rdi
    rcx = v4736;

    // 0x140a85ade: mov r10, rdi
    r10 = v4736;

    // 0x140a85af5: mov r13, rsi
    r13 = v3195;

    // 0x140a85aff: mov rcx, r13
    rcx = v4783;

    // 0x140a85b06: mov rdi, r13
    rdi = v4783;

    // 0x140a85b28: mov r12, rsi
    r12 = v3195;

    // 0x140a85b32: mov rcx, r12
    rcx = v4845;

    // 0x140a85b39: mov r13, r12
    r13 = v4845;

    // 0x140a85b40: shr r13, cl
    r13 = v4860;

    // 0x140a85b74: mov r12, rsi
    r12 = v3195;

    // 0x140a85b7e: mov rcx, r12
    rcx = v4928;

    // 0x140a85b85: mov r13, r12
    r13 = v4928;

    // 0x140a85bc1: mov rcx, rsi
    rcx = v5009;

    // 0x140a85bc8: mov rax, rsi
    rax = v5009;

    // 0x140a85bd9: mov r15, rcx
    r15 = v5040;

    // 0x140a85bf1: mov rdi, rax
    rdi = v5071;

    // 0x140a85bf7: mov r12, r11
    r12 = v4714;

    // 0x140a85bfa: sub rdi, r11
    rdi = v5091;

    // 0x140a85c07: mov r14, qword ptr [rbp - 0x28]
    r14 = v3130;

    // 0x140a85c0b: mov r10, r14
    r10 = v5111;

    // 0x140a85c0e: xor r10, r9
    r10 = v5109;

    // 0x140a85c15: mov rcx, r10
    rcx = v5122;

    // 0x140a85c1c: mov rsi, r10
    rsi = v5122;

    // 0x140a85c44: mov r9, r14
    r9 = v5111;

    // 0x140a85c47: xor r9, rdi
    r9 = v5172;

    // 0x140a85c4e: mov rcx, r9
    rcx = v5183;

    // 0x140a85c55: mov rbx, r9
    rbx = v5183;

    // 0x140a85c80: mov r9, r14
    r9 = v5111;

    // 0x140a85c83: mov r13, r14
    r13 = v5111;

    // 0x140a85c86: xor r9, rdi
    r9 = v5239;

    // 0x140a85c8d: mov rcx, r9
    rcx = v5252;

    // 0x140a85c94: mov rbx, r9
    rbx = v5252;

    // 0x140a85cbc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3380;

    // 0x140a85cc7: mov r14, r12
    r14 = v5099;

    // 0x140a85cca: add rdi, rdx
    rdi = v4447;

    // 0x140a85cf5: mov r15, r13
    r15 = v5243;

    // 0x140a85cf8: xor r15, r10
    r15 = v5371;

    // 0x140a85cff: mov rcx, r15
    rcx = v5382;

    // 0x140a85d06: mov r12, r15
    r12 = v5382;

    // 0x140a85d3a: mov r15, r10
    r15 = v5452;

    // 0x140a85d47: mov r11, r13
    r11 = v5243;

    // 0x140a85d4a: mov r12, r13
    r12 = v5243;

    // 0x140a85d4d: xor r11, r10
    r11 = v5461;

    // 0x140a85d54: mov rcx, r11
    rcx = v5474;

    // 0x140a85d5b: mov rbx, r11
    rbx = v5474;

    // 0x140a85d73: mov rcx, rbx
    rcx = v5514;

    // 0x140a85d79: sub rcx, r14
    rcx = v5534;

    // 0x140a85d7c: sub rcx, rax
    rcx = v5542;

    // 0x140a85d7f: sub rcx, r9
    rcx = v5550;

    // 0x140a85d96: add rdi, r9
    rdi = v5576;

    // 0x140a85daa: add rcx, rax
    rcx = v5594;

    // 0x140a85dbe: mov rdi, r8
    rdi = v4678;

    // 0x140a85dd1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3143;

    // 0x140a85dd5: xor rdx, r8
    rdx = t4;

    // 0x140a85dd8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3061;

    // 0x140a85ddc: sub r9, rdx
    r9 = t5;

    // 0x140a85ddf: mov rsi, r9
    rsi = v5657;

    // 0x140a85df7: mov r10, rdi
    r10 = v5627;

    // 0x140a85dfa: lea rax, [rsi + rdx]
    rax = v5648;

    // 0x140a85dfe: sub rcx, rax
    rcx = t6;

    // 0x140a85e0b: add rdi, rcx
    rdi = t7;

    // 0x140a85e0e: imul rdi, qword ptr [rbp - 0x88]
    rdi = v5694;

    // 0x140a85e16: sub r9, rsi
    r9 = v5657;

    // 0x140a85e19: sub r9, rdi
    r9 = t8;

    // 0x140a85e26: add r11, qword ptr [rbp - 0x38]
    r11 = t9;

    // 0x140a85e3e: add r11, rcx
    r11 = t10;

    // 0x140a85e41: mov rcx, r11
    rcx = v5752;

    // 0x140a85e44: sub rcx, rdx
    rcx = t11;

    // 0x140a85e47: sub rcx, rsi
    rcx = v5762;

    // 0x140a85e4a: add rax, rdi
    rax = t12;

    // 0x140a85e4d: sub rcx, rdi
    rcx = t13;

    // 0x140a85e5d: or r13, qword ptr [rbp - 0x40]
    r13 = v2944;

    // 0x140a85e61: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5040;

    // 0x140a85e65: or rdx, qword ptr [rbp - 8]
    rdx = v4697;

    // 0x140a85e69: or r13, rdx
    r13 = v5823;

    // 0x140a85e6c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4288;

    // 0x140a85e70: or rdx, rdi
    rdx = v5837;

    // 0x140a85e77: mov rsi, r9
    rsi = v5714;

    // 0x140a85e7e: add rax, rdx
    rax = v5778;

    // 0x140a85e81: sub rcx, rdx
    rcx = v5786;

    // 0x140a85e84: sub rsi, rdx
    rsi = v5857;

    // 0x140a85e87: mov r9, qword ptr [rbp - 0x10]
    r9 = v5345;

    // 0x140a85e8f: add rax, rcx
    rax = v5863;

    // 0x140a85e92: sub rsi, rcx
    rsi = v5879;

    // 0x140a85ea0: add rsi, rax
    rsi = v5893;

    // 0x140a85ec1: xor r10, r8
    r10 = t14;

    // 0x140a85ec8: mov eax, dword ptr [rbp - 0xa0]
    rax = t15;

    // 0x140a85ece: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3074;

    // 0x140a85ed2: sub rdx, rax
    rdx = t16;

    // 0x140a85ed5: mov rsi, r13
    rsi = v5830;

    // 0x140a85ed8: mov rcx, rdi
    rcx = v5837;

    // 0x140a85edb: or rsi, rdi
    rsi = v5837;

    // 0x140a85ee2: sub r10, rax
    r10 = t17;

    // 0x140a85ee5: add rax, rdx
    rax = v5981;

    // 0x140a85ee8: sub r10, rdx
    r10 = v6008;

    // 0x140a85eeb: or r15, r9
    r15 = v5887;

    // 0x140a85ef2: add r10, rax
    r10 = v6016;

    // 0x140a85ef9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3091;

    // 0x140a85f00: mov rax, qword ptr [rbp - 0x50]
    rax = v3117;

    // 0x140a85f04: sub rax, rdi
    rax = t18;

    // 0x140a85f07: or r13, r15
    r13 = v6032;

    // 0x140a85f0e: or r13, rcx
    r13 = v5995;

    // 0x140a85f1f: sub rcx, qword ptr [rbp - 0x58]
    rcx = t19;

    // 0x140a85f27: mov rax, r12
    rax = v5465;

    // 0x140a85f2a: lea r9, [rcx + r12]
    r9 = v6105;

    // 0x140a85f2e: mov rcx, r12
    rcx = v5465;

    // 0x140a85f3f: mov r8, rax
    r8 = v6130;

    // 0x140a85f45: mov rbx, rax
    rbx = v6141;

    // 0x140a85f57: add rsi, rdx
    rsi = v6142;

    // 0x140a85f5a: mov rax, qword ptr [rbp - 0x80]
    rax = v3089;

    // 0x140a85f5e: sub r11, rax
    r11 = t20;

    // 0x140a85f65: add r11, rax
    r11 = v6175;

    // 0x140a85f6c: add r13, rdi
    r13 = v6062;

    // 0x140a85f8d: mov rax, rcx
    rax = v6229;

    // 0x140a85f93: mov r9, rax
    r9 = v6240;

    // 0x140a85f96: add r9, rbx
    r9 = v6146;

    // 0x140a85f9c: mov rsi, rdx
    rsi = v6255;

    // 0x140a85fd0: mov rax, r9
    rax = v6247;

    // 0x140a85fd7: mov rdx, r9
    rdx = v6247;

    // 0x140a85fff: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3448;

    // 0x140a86006: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3603;

    // 0x140a86030: mov r8, r9
    r8 = v6247;

    // 0x140a8604a: mov r12, r9
    r12 = v6247;

    // 0x140a860ce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6255;

    // 0x140a860d5: mov r15, rcx
    r15 = v6707;

    // 0x140a860dd: mov rax, qword ptr [rbp - 0x20]
    rax = v5794;

    // 0x140a86129: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x140a86130: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5606;

    // 0x140a8613b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5924;

    // 0x140a86144: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6043;

    // 0x140a8614d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6189;

    // 0x140a86156: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6208;

    // 0x140a86175: btr r10, 0x3f
    r10 = v6700;

    // 0x140a8617d: mov rax, qword ptr [rbp - 0x58]
    rax = v6105;

    // 0x140a86181: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6148;

    // 0x140a86185: sub rax, rcx
    rax = v6955;

    // 0x140a86188: add rcx, qword ptr [rbp - 0x108]
    rcx = v3027;

    // 0x140a8618f: add rax, r10
    rax = t21;

    // 0x140a86192: mov r9, qword ptr [rbp - 0x30]
    r9 = v6032;

    // 0x140a8619a: add rcx, rax
    rcx = v6967;

    // 0x140a861a5: mov rax, qword ptr [rbp - 0x110]
    rax = v3156;

    // 0x140a861ac: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5962;

    // 0x140a861b0: sub rcx, rax
    rcx = t22;

    // 0x140a861b7: add rcx, rax
    rcx = v7008;

    // 0x140a861d3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3169;

    // 0x140a861da: sub rax, rdx
    rax = t23;

    // 0x140a861e7: add rcx, rax
    rcx = t24;

    // 0x140a861ee: add rcx, rdx
    rcx = v7052;

    // 0x140a861f9: mov rax, qword ptr [rbp - 0x80]
    rax = v3089;

    // 0x140a861fd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3182;

    // 0x140a86204: sub rcx, rax
    rcx = t25;

    // 0x140a86207: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3932;

    // 0x140a86212: add rax, rdx
    rax = v7095;

    // 0x140a86215: mov rdi, rdx
    rdi = v7109;

    // 0x140a86218: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3091;

    // 0x140a8621f: sub rdx, rax
    rdx = t26;

    // 0x140a86222: mov r8, qword ptr [rbp - 0x88]
    r8 = v4158;

    // 0x140a86229: imul rdx, r8
    rdx = v7125;

    // 0x140a8622d: add rax, rdx
    rax = t27;

    // 0x140a86230: add rdx, rdi
    rdx = v7135;

    // 0x140a86233: sub rcx, rdx
    rcx = t28;

    // 0x140a8623b: add rcx, rax
    rcx = v7139;

    // 0x140a8623e: sub r10, rcx
    r10 = t29;

    // 0x140a86245: add r10, rcx
    r10 = v7167;

    // 0x140a8625a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5040;

    // 0x140a8626c: add rcx, rax
    rcx = v7214;

    // 0x140a86287: add rdx, rax
    rdx = v7230;

    // 0x140a8628a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5459;

    // 0x140a86295: add rdx, rcx
    rdx = v7232;

    // 0x140a862aa: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3048;

    // 0x140a862bf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5514;

    // 0x140a862c6: sub rdx, rax
    rdx = v7291;

    // 0x140a862e0: add rdx, rax
    rdx = v7317;

    // 0x140a862e7: add rdx, rcx
    rdx = v7319;

    // 0x140a8632a: mov rsi, r8
    rsi = v7133;

    // 0x140a8632d: imul rax, r8
    rax = v7392;

    // 0x140a8633b: imul rsi, rcx
    rsi = v7400;

    // 0x140a86351: sub rsi, rcx
    rsi = v7402;

    // 0x140a86366: sub rsi, rdx
    rsi = v7420;

    // 0x140a86369: mov r9, rsi
    r9 = v7442;

    // 0x140a8637d: sub r9, rsi
    r9 = v7450;

    // 0x140a86392: sub r9, rdi
    r9 = v7466;

    // 0x140a863ad: add rax, rcx
    rax = v7510;

    // 0x140a863b0: add rax, rdx
    rax = v7518;

    // 0x140a863b3: add rax, rsi
    rax = v7526;

    // 0x140a863b6: add rax, rdi
    rax = v7534;

    // 0x140a863b9: add rax, r8
    rax = v7542;

    // 0x140a863d3: pop rbp
    rbp = v2057;

    // 0x1403ddcf0: mov rsp, r12
    rsp = v6851;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6866;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6879;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6892;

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
    r9 = v6905;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6989;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7024;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7076;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7187;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ddd00: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t30;
    *(uint8_t*)0x7fff001fee4e = t31;
    *(uint8_t*)0x7fff001fee4d = t32;
    *(uint8_t*)0x7fff001fee4c = t33;
    *(uint8_t*)0x7fff001fee4b = t34;
    *(uint8_t*)0x7fff001fee4a = t35;
    *(uint8_t*)0x7fff001fee49 = t36;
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
    *(uint8_t*)0x7fff001fee77 = t37;
    *(uint8_t*)0x7fff001fee76 = t38;
    *(uint8_t*)0x7fff001fee75 = t39;
    *(uint8_t*)0x7fff001fee74 = t40;
    *(uint8_t*)0x7fff001fee73 = t41;
    *(uint8_t*)0x7fff001fee72 = t42;
    *(uint8_t*)0x7fff001fee71 = t43;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t44;
    *(uint8_t*)0x7fff001fee96 = t45;
    *(uint8_t*)0x7fff001fee95 = t46;
    *(uint8_t*)0x7fff001fee94 = t47;
    *(uint8_t*)0x7fff001fee93 = t48;
    *(uint8_t*)0x7fff001fee92 = t49;
    *(uint8_t*)0x7fff001fee91 = t50;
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
    *(uint8_t*)0x7fff001feecf = t51;
    *(uint8_t*)0x7fff001feece = t52;
    *(uint8_t*)0x7fff001feecd = t53;
    *(uint8_t*)0x7fff001feecc = t54;
    *(uint8_t*)0x7fff001feecb = t55;
    *(uint8_t*)0x7fff001feeca = t56;
    *(uint8_t*)0x7fff001feec9 = t57;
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
    *(uint8_t*)0x7fff001fee27 = t58;
    *(uint8_t*)0x7fff001fee26 = t59;
    *(uint8_t*)0x7fff001fee25 = t60;
    *(uint8_t*)0x7fff001fee24 = t61;
    *(uint8_t*)0x7fff001fee23 = t62;
    *(uint8_t*)0x7fff001fee22 = t63;
    *(uint8_t*)0x7fff001fee21 = t64;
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
    *(uint8_t*)0x7fff001fef2f = t65;
    *(uint8_t*)0x7fff001fef2e = t66;
    *(uint8_t*)0x7fff001fef2d = t67;
    *(uint8_t*)0x7fff001fef2c = t68;
    *(uint8_t*)0x7fff001fef2b = t69;
    *(uint8_t*)0x7fff001fef2a = t70;
    *(uint8_t*)0x7fff001fef29 = t71;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t72;
    *(uint8_t*)0x7fff001fef3e = t73;
    *(uint8_t*)0x7fff001fef3d = t74;
    *(uint8_t*)0x7fff001fef3c = t75;
    *(uint8_t*)0x7fff001fef3b = t76;
    *(uint8_t*)0x7fff001fef3a = t77;
    *(uint8_t*)0x7fff001fef39 = t78;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t79;
    *(uint8_t*)0x7fff001fef46 = t80;
    *(uint8_t*)0x7fff001fef45 = t81;
    *(uint8_t*)0x7fff001fef44 = t82;
    *(uint8_t*)0x7fff001fef43 = t83;
    *(uint8_t*)0x7fff001fef42 = t84;
    *(uint8_t*)0x7fff001fef41 = t85;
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
    *(uint8_t*)0x7fff001fef67 = t86;
    *(uint8_t*)0x7fff001fef66 = t87;
    *(uint8_t*)0x7fff001fef65 = t88;
    *(uint8_t*)0x7fff001fef64 = t89;
    *(uint8_t*)0x7fff001fef63 = t90;
    *(uint8_t*)0x7fff001fef62 = t91;
    *(uint8_t*)0x7fff001fef61 = t92;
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
    *(uint8_t*)0x7fff001fef97 = t93;
    *(uint8_t*)0x7fff001fef96 = t94;
    *(uint8_t*)0x7fff001fef95 = t95;
    *(uint8_t*)0x7fff001fef94 = t96;
    *(uint8_t*)0x7fff001fef93 = t97;
    *(uint8_t*)0x7fff001fef92 = t98;
    *(uint8_t*)0x7fff001fef91 = t99;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t100;
    *(uint8_t*)0x7fff001fef9e = t101;
    *(uint8_t*)0x7fff001fef9d = t102;
    *(uint8_t*)0x7fff001fef9c = t103;
    *(uint8_t*)0x7fff001fef9b = t104;
    *(uint8_t*)0x7fff001fef9a = t105;
    *(uint8_t*)0x7fff001fef99 = t106;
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
    *(uint8_t*)0x7fff001fefb7 = t107;
    *(uint8_t*)0x7fff001fefb6 = t108;
    *(uint8_t*)0x7fff001fefb5 = t109;
    *(uint8_t*)0x7fff001fefb4 = t110;
    *(uint8_t*)0x7fff001fefb3 = t111;
    *(uint8_t*)0x7fff001fefb2 = t112;
    *(uint8_t*)0x7fff001fefb1 = t113;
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

    // 0x1403b3880: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14170858d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14170859b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1417085ad: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1417085c2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140a85425: push rbp
    *(uint8_t*)0x7fff001fee37 = t86;
    *(uint8_t*)0x7fff001fee36 = t87;
    *(uint8_t*)0x7fff001fee35 = t88;
    *(uint8_t*)0x7fff001fee34 = t89;
    *(uint8_t*)0x7fff001fee33 = t90;
    *(uint8_t*)0x7fff001fee32 = t91;
    *(uint8_t*)0x7fff001fee31 = t92;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a85479: cmp r14, r8
    *(bytes<0>*)<sym> = 0xefe1381aacb4ff06;

    // 0x140a8548a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t114;
    *(uint8_t*)0x7fff001fedfe = t115;
    *(uint8_t*)0x7fff001fedfd = t116;
    *(uint8_t*)0x7fff001fedfc = t117;
    *(uint8_t*)0x7fff001fedfb = t118;
    *(uint8_t*)0x7fff001fedfa = t119;
    *(uint8_t*)0x7fff001fedf9 = t120;
    *(uint64_t*)0x7fff001fedf8 = v2884;

    // 0x140a8549b: cmp r14, r10
    *(bytes<0>*)<sym> = 0x17c2c0c8df29ad84;

    // 0x140a854a2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x140a854b3: cmp r14, r10
    *(bytes<0>*)<sym> = 0x17c2c0c8df29ad83;

    // 0x140a854ba: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2944;

    // 0x140a854c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140a854e2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t121;
    *(uint8_t*)0x7fff001fedde = t122;
    *(uint8_t*)0x7fff001feddd = t123;
    *(uint8_t*)0x7fff001feddc = t124;
    *(uint8_t*)0x7fff001feddb = t125;
    *(uint8_t*)0x7fff001fedda = t126;
    *(uint8_t*)0x7fff001fedd9 = t127;
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x140a854f6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t128;
    *(uint8_t*)0x7fff001fed2e = t129;
    *(uint8_t*)0x7fff001fed2d = t130;
    *(uint8_t*)0x7fff001fed2c = t131;
    *(uint8_t*)0x7fff001fed2b = t132;
    *(uint8_t*)0x7fff001fed2a = t133;
    *(uint8_t*)0x7fff001fed29 = t134;
    *(uint64_t*)0x7fff001fed28 = v3027;

    // 0x140a85501: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x33;
    *(uint8_t*)0x7fff001fed86 = 0xbd;
    *(uint8_t*)0x7fff001fed85 = 0x3a;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0xb7;
    *(uint8_t*)0x7fff001fed82 = 0x23;
    *(uint8_t*)0x7fff001fed81 = 0xeb;
    *(uint64_t*)0x7fff001fed80 = v3048;

    // 0x140a8550d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t135;
    *(uint8_t*)0x7fff001fedd6 = t136;
    *(uint8_t*)0x7fff001fedd5 = t137;
    *(uint8_t*)0x7fff001fedd4 = t138;
    *(uint8_t*)0x7fff001fedd3 = t139;
    *(uint8_t*)0x7fff001fedd2 = t140;
    *(uint8_t*)0x7fff001fedd1 = t141;
    *(uint64_t*)0x7fff001fedd0 = v3061;

    // 0x140a85516: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t142;
    *(uint8_t*)0x7fff001fedee = t143;
    *(uint8_t*)0x7fff001feded = t144;
    *(uint8_t*)0x7fff001fedec = t145;
    *(uint8_t*)0x7fff001fedeb = t146;
    *(uint8_t*)0x7fff001fedea = t147;
    *(uint8_t*)0x7fff001fede9 = t148;
    *(uint64_t*)0x7fff001fede8 = v3074;

    // 0x140a8552c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t149;
    *(uint8_t*)0x7fff001fed9e = t150;
    *(uint8_t*)0x7fff001fed9d = t151;
    *(uint8_t*)0x7fff001fed9c = t152;
    *(uint8_t*)0x7fff001fed9b = t153;
    *(uint8_t*)0x7fff001fed9a = t154;
    *(uint8_t*)0x7fff001fed99 = t155;
    *(uint64_t*)0x7fff001fed98 = v3091;

    // 0x140a8553b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x140a8554a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t156;
    *(uint8_t*)0x7fff001fede6 = t157;
    *(uint8_t*)0x7fff001fede5 = t158;
    *(uint8_t*)0x7fff001fede4 = t159;
    *(uint8_t*)0x7fff001fede3 = t160;
    *(uint8_t*)0x7fff001fede2 = t161;
    *(uint8_t*)0x7fff001fede1 = t162;
    *(uint64_t*)0x7fff001fede0 = v3117;

    // 0x140a85556: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3130;

    // 0x140a85562: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t163;
    *(uint8_t*)0x7fff001fee06 = t164;
    *(uint8_t*)0x7fff001fee05 = t165;
    *(uint8_t*)0x7fff001fee04 = t166;
    *(uint8_t*)0x7fff001fee03 = t167;
    *(uint8_t*)0x7fff001fee02 = t168;
    *(uint8_t*)0x7fff001fee01 = t169;
    *(uint64_t*)0x7fff001fee00 = v3143;

    // 0x140a8556e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t170;
    *(uint8_t*)0x7fff001fed26 = t171;
    *(uint8_t*)0x7fff001fed25 = t172;
    *(uint8_t*)0x7fff001fed24 = t173;
    *(uint8_t*)0x7fff001fed23 = t174;
    *(uint8_t*)0x7fff001fed22 = t175;
    *(uint8_t*)0x7fff001fed21 = t176;
    *(uint64_t*)0x7fff001fed20 = v3156;

    // 0x140a8557d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t177;
    *(uint8_t*)0x7fff001fed96 = t178;
    *(uint8_t*)0x7fff001fed95 = t179;
    *(uint8_t*)0x7fff001fed94 = t180;
    *(uint8_t*)0x7fff001fed93 = t181;
    *(uint8_t*)0x7fff001fed92 = t182;
    *(uint8_t*)0x7fff001fed91 = t183;
    *(uint64_t*)0x7fff001fed90 = v3169;

    // 0x140a8558c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t184;
    *(uint8_t*)0x7fff001fed1e = t185;
    *(uint8_t*)0x7fff001fed1d = t186;
    *(uint8_t*)0x7fff001fed1c = t187;
    *(uint8_t*)0x7fff001fed1b = t188;
    *(uint8_t*)0x7fff001fed1a = t189;
    *(uint8_t*)0x7fff001fed19 = t190;
    *(uint64_t*)0x7fff001fed18 = v3182;

    // 0x140a855a5: mov qword ptr [rbx + rdi], r15
    *(uint8_t*)0x7fff001ff02f = t191;
    *(uint8_t*)0x7fff001ff02e = t192;
    *(uint8_t*)0x7fff001ff02d = t193;
    *(uint8_t*)0x7fff001ff02c = t194;
    *(uint8_t*)0x7fff001ff02b = t195;
    *(uint8_t*)0x7fff001ff02a = t196;
    *(uint8_t*)0x7fff001ff029 = t197;
    *(uint64_t*)0x7fff001ff028 = v3035;

    // 0x140a855dd: mov dword ptr [rbx + rdi], eax
    *(uint8_t*)0x7fff001ff023 = t181;
    *(uint8_t*)0x7fff001ff022 = t182;
    *(uint8_t*)0x7fff001ff021 = t183;
    *(uint8_t*)0x7fff001ff020 = t198;
    *(uint32_t*)0x7fff001ff020 = t199;

    // 0x140a855e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t200;
    *(uint8_t*)0x7fff001fedb6 = t201;
    *(uint8_t*)0x7fff001fedb5 = t202;
    *(uint8_t*)0x7fff001fedb4 = t203;
    *(uint8_t*)0x7fff001fedb3 = t204;
    *(uint8_t*)0x7fff001fedb2 = t205;
    *(uint8_t*)0x7fff001fedb1 = t206;
    *(uint64_t*)0x7fff001fedb0 = v3089;

    // 0x140a85641: cmp r14, r9
    *(bytes<0>*)<sym> = 0xd3f1bff31ad592da;

    // 0x140a85672: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3380;

    // 0x140a85679: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x86;
    *(uint8_t*)0x7fff001fed3e = 0x7;
    *(uint8_t*)0x7fff001fed3d = 0xec;
    *(uint8_t*)0x7fff001fed3c = 0xf6;
    *(uint8_t*)0x7fff001fed3b = 0xdd;
    *(uint8_t*)0x7fff001fed3a = 0xa9;
    *(uint8_t*)0x7fff001fed39 = 0x98;
    *(uint64_t*)0x7fff001fed38 = v3448;

    // 0x140a8570f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3603;

    // 0x140a85763: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140a85817: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9b8571365fe9faf2;

    // 0x140a85824: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3932;

    // 0x140a858e8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x140a8594a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa207ed7ae4026aff;

    // 0x140a8595e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4288;

    // 0x140a8598e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xef;
    *(uint8_t*)0x7fff001fed46 = 0x58;
    *(uint8_t*)0x7fff001fed45 = 0x14;
    *(uint8_t*)0x7fff001fed44 = 0xc7;
    *(uint8_t*)0x7fff001fed43 = 0x14;
    *(uint8_t*)0x7fff001fed42 = 0xa3;
    *(uint8_t*)0x7fff001fed41 = 0xc;
    *(uint64_t*)0x7fff001fed40 = v4357;

    // 0x140a85ab2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4697;

    // 0x140a85bdc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5040;

    // 0x140a85bea: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x20;
    *(uint8_t*)0x7fff001fed56 = 0xc7;
    *(uint8_t*)0x7fff001fed55 = 0xd7;
    *(uint8_t*)0x7fff001fed54 = 0xfc;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0x8b;
    *(uint8_t*)0x7fff001fed51 = 0x28;
    *(uint64_t*)0x7fff001fed50 = v5071;

    // 0x140a85cdd: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5345;

    // 0x140a85d27: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3e0a08e235744348;

    // 0x140a85d6f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x90;
    *(uint8_t*)0x7fff001fee1e = 0xad;
    *(uint8_t*)0x7fff001fee1d = 0x83;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0xfc;
    *(uint8_t*)0x7fff001fee1a = 0xdb;
    *(uint8_t*)0x7fff001fee19 = 0xc6;
    *(uint64_t*)0x7fff001fee18 = v5514;

    // 0x140a85dad: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xac;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0xa8;
    *(uint8_t*)0x7fff001fed5c = 0x35;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0x96;
    *(uint8_t*)0x7fff001fed59 = 0x8c;
    *(uint64_t*)0x7fff001fed58 = v5606;

    // 0x140a85e37: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x7e;
    *(uint8_t*)0x7fff001fed6e = 0x2f;
    *(uint8_t*)0x7fff001fed6d = 0x46;
    *(uint8_t*)0x7fff001fed6c = 0x18;
    *(uint8_t*)0x7fff001fed6b = 0x6a;
    *(uint8_t*)0x7fff001fed6a = 0x68;
    *(uint8_t*)0x7fff001fed69 = 0x16;
    *(uint64_t*)0x7fff001fed68 = v5680;

    // 0x140a85e55: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5794;

    // 0x140a85e73: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5839;

    // 0x140a85e95: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5459;

    // 0x140a85ea3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t207;
    *(uint8_t*)0x7fff001fedd6 = t208;
    *(uint8_t*)0x7fff001fedd5 = t209;
    *(uint8_t*)0x7fff001fedd4 = t210;
    *(uint8_t*)0x7fff001fedd3 = t211;
    *(uint8_t*)0x7fff001fedd2 = t212;
    *(uint8_t*)0x7fff001fedd1 = t213;
    *(uint64_t*)0x7fff001fedd0 = v5924;

    // 0x140a85ec4: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t214;
    *(uint8_t*)0x7fff001fedfe = t215;
    *(uint8_t*)0x7fff001fedfd = t216;
    *(uint8_t*)0x7fff001fedfc = t217;
    *(uint8_t*)0x7fff001fedfb = t218;
    *(uint8_t*)0x7fff001fedfa = t219;
    *(uint8_t*)0x7fff001fedf9 = t220;
    *(uint64_t*)0x7fff001fedf8 = v5962;

    // 0x140a85ec8: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t199;

    // 0x140a85ef5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t221;
    *(uint8_t*)0x7fff001fedee = t222;
    *(uint8_t*)0x7fff001feded = t223;
    *(uint8_t*)0x7fff001fedec = t224;
    *(uint8_t*)0x7fff001fedeb = t181;
    *(uint8_t*)0x7fff001fedea = t182;
    *(uint8_t*)0x7fff001fede9 = t183;
    *(uint64_t*)0x7fff001fede8 = v6043;

    // 0x140a85f0a: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6032;

    // 0x140a85f23: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t225;
    *(uint8_t*)0x7fff001fedde = t226;
    *(uint8_t*)0x7fff001feddd = t227;
    *(uint8_t*)0x7fff001feddc = t228;
    *(uint8_t*)0x7fff001feddb = t229;
    *(uint8_t*)0x7fff001fedda = t230;
    *(uint8_t*)0x7fff001fedd9 = t231;
    *(uint64_t*)0x7fff001fedd8 = v6105;

    // 0x140a85f4c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6148;

    // 0x140a85f68: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t232;
    *(uint8_t*)0x7fff001fee0e = t233;
    *(uint8_t*)0x7fff001fee0d = t234;
    *(uint8_t*)0x7fff001fee0c = t235;
    *(uint8_t*)0x7fff001fee0b = t236;
    *(uint8_t*)0x7fff001fee0a = t237;
    *(uint8_t*)0x7fff001fee09 = t238;
    *(uint64_t*)0x7fff001fee08 = v6189;

    // 0x140a85f6f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t239;
    *(uint8_t*)0x7fff001fed76 = t240;
    *(uint8_t*)0x7fff001fed75 = t241;
    *(uint8_t*)0x7fff001fed74 = t242;
    *(uint8_t*)0x7fff001fed73 = t243;
    *(uint8_t*)0x7fff001fed72 = t244;
    *(uint8_t*)0x7fff001fed71 = t245;
    *(uint64_t*)0x7fff001fed70 = v6208;

    // 0x140a85f9f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6255;

    // 0x140a85fe6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a85fee: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8600d: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6394;

    // 0x140a86013: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140a8605b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8606b: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86073: mov dword ptr [rbp - 0x64], r15d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140a8607e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86090: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a860f0: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a860fe: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a8611a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86126: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86137: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xac;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0xa8;
    *(uint8_t*)0x7fff001fee44 = 0x35;
    *(uint8_t*)0x7fff001fee43 = 0x19;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v6853;

    // 0x140a8613f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
    *(uint64_t*)0x7fff001fee48 = v6866;

    // 0x140a86148: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
    *(uint64_t*)0x7fff001fee70 = v6879;

    // 0x140a86151: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
    *(uint64_t*)0x7fff001fee90 = v6892;

    // 0x140a8615d: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v6905;

    // 0x140a8619d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
    *(uint64_t*)0x7fff001fef30 = v6989;

    // 0x140a861ba: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v7024;

    // 0x140a861f1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v7076;

    // 0x140a86248: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
    *(uint64_t*)0x7fff001fefb0 = v7187;

    // 0x140a86298: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0x13;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x3a;
    *(uint8_t*)0x7fff001fefdb = 0x1a;
    *(uint8_t*)0x7fff001fefda = 0x7f;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v7246;

    // 0x140a862ea: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb9;
    *(uint8_t*)0x7fff001fefe6 = 0x52;
    *(uint8_t*)0x7fff001fefe5 = 0x56;
    *(uint8_t*)0x7fff001fefe4 = 0x41;
    *(uint8_t*)0x7fff001fefe3 = 0x8d;
    *(uint8_t*)0x7fff001fefe2 = 0xa0;
    *(uint8_t*)0x7fff001fefe1 = 0xbe;
    *(uint64_t*)0x7fff001fefe0 = v7331;

    // 0x140a862fc: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x28;
    *(uint8_t*)0x7fff001fefee = 0x51;
    *(uint8_t*)0x7fff001fefed = 0x35;
    *(uint8_t*)0x7fff001fefec = 0xc9;
    *(uint8_t*)0x7fff001fefeb = 0xb0;
    *(uint8_t*)0x7fff001fefea = 0xea;
    *(uint8_t*)0x7fff001fefe9 = 0x1c;
    *(uint64_t*)0x7fff001fefe8 = v7350;

    // 0x140a86318: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xc4;
    *(uint8_t*)0x7fff001feff6 = 0xe3;
    *(uint8_t*)0x7fff001feff5 = 0xd4;
    *(uint8_t*)0x7fff001feff4 = 0x39;
    *(uint8_t*)0x7fff001feff3 = 0xe9;
    *(uint8_t*)0x7fff001feff2 = 0x53;
    *(uint8_t*)0x7fff001feff1 = 0x69;
    *(uint64_t*)0x7fff001feff0 = v7373;

    // 0x1403ddcf3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x1403ddcf8;

    // 0x1403ddd00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1403ddd04;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x58 = t299;
    *(uint8_t*)0x58 = t299;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x58 = t300;
    *(uint8_t*)0x58 = t300;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x58 = t301;
    *(uint8_t*)0x58 = t301;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x58 = t302;
    *(uint8_t*)0x58 = t302;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x58 = t303;
    *(uint8_t*)0x58 = t303;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x58 = t304;
    *(uint8_t*)0x58 = t304;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x58 = t305;
    *(uint8_t*)0x58 = t305;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x58 = t306;
    *(uint8_t*)0x58 = t306;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x58 = t307;
    *(uint8_t*)0x58 = t307;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x58 = t308;
    *(uint8_t*)0x58 = t308;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x58 = t309;
    *(uint8_t*)0x58 = t309;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x58 = t310;
    *(uint8_t*)0x58 = t310;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x58 = t311;
    *(uint8_t*)0x58 = t311;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t312;
    *(uint8_t*)0x58 = t312;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t313;
    *(uint8_t*)0x58 = t313;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t314;
    *(uint8_t*)0x58 = t314;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x58 = t315;
    *(uint8_t*)0x58 = t315;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x58 = t316;
    *(uint8_t*)0x58 = t316;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x58 = t317;
    *(uint8_t*)0x58 = t317;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x58 = t318;
    *(uint8_t*)0x58 = t318;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x58 = t319;
    *(uint8_t*)0x58 = t319;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t320;
    *(uint8_t*)0x58 = t320;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t321;
    *(uint8_t*)0x58 = t321;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t322;
    *(uint8_t*)0x58 = t322;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x58 = t323;
    *(uint8_t*)0x58 = t323;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x58 = t324;
    *(uint8_t*)0x58 = t324;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x58 = t325;
    *(uint8_t*)0x58 = t325;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x58 = t326;
    *(uint8_t*)0x58 = t326;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x58 = t327;
    *(uint8_t*)0x58 = t327;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t328;
    *(uint8_t*)0x58 = t328;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t329;
    *(uint8_t*)0x58 = t329;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t330;
    *(uint8_t*)0x58 = t330;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x58 = t331;
    *(uint8_t*)0x58 = t331;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x58 = t332;
    *(uint8_t*)0x58 = t332;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x58 = t333;
    *(uint8_t*)0x58 = t333;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x58 = t334;
    *(uint8_t*)0x58 = t334;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x58 = t335;
    *(uint8_t*)0x58 = t335;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t336;
    *(uint8_t*)0x58 = t336;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t337;
    *(uint8_t*)0x58 = t337;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t338;
    *(uint8_t*)0x58 = t338;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x58 = t339;
    *(uint8_t*)0x58 = t339;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x58 = t340;
    *(uint8_t*)0x58 = t340;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x58 = t341;
    *(uint8_t*)0x58 = t341;
```
