# Devirtualized pseudocode — chain driver_1403eb773

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb773` |
| seed | `0x946d681e0d67d529` |
| insns_emulated | `4000` |
| expected_insns | `928` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb884b3eae536c7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 7085 |
| stmts after lifting | 7969 |
| constant-only writes before fold | 7295 |
| constant-only writes after fold  | 7295 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6666 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xeb884b3eae5354f6
   rcx = 0x0
   rdx = 0xc0000001
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb884b3eae536c7c
```

## CSE common sub-expressions

```
    t1 = (v3389 >> 0x26)
    t2 = (v3436 & v3434)
    t3 = (v5816 * v5818)
    t4 = (v5888 - v5858)
    t5 = -(v5858)
    t6 = (v5824 - v5922)
    t7 = (v6049 - v6051)
    t8 = concat(extract<63:8>(v5992), 0x1)
    t9 = concat(extract<63:8>(v5922), 0x16)
   t10 = concat(extract<63:8>(v5922), 0x17)
   t11 = (v6127 + v6051)
   t12 = (v6164 & v6162)
   t13 = (v6152 & v6162)
   t14 = (v6141 >> 0x23)
   t15 = zext<?>(v6198)
   t16 = zext<?>(v6214)
   t17 = zext<?>(v6238)
   t18 = (v6239 << 0x23)
   t19 = zext<?>(v6263)
   t20 = zext<?>(v6273)
   t21 = (v6286 - v6254)
   t22 = zext<?>(v6324)
   t23 = zext<?>(v6327)
   t24 = zext<?>(v6335)
   t25 = (v6357 >> 0x17)
   t26 = zext<?>(v6366)
   t27 = zext<?>(v6369)
   t28 = zext<?>(v6377)
   t29 = zext<?>(v6380)
   t30 = concat(0x0, (((~(v6414) & ~(v6418)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6432)
   t32 = zext<?>(v6448)
   t33 = zext<?>(v6457)
   t34 = (v6449 << 0x17)
   t35 = (v6479 >> 0x2e)
   t36 = zext<?>(v6521)
   t37 = concat(0x0, (((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6640)
   t39 = zext<?>(v6649)
   t40 = concat(0x0, ((v6670 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6674)
   t42 = zext<?>(v6682)
   t43 = zext<?>(v6690)
   t44 = zext<?>(v6701)
   t45 = zext<?>(v6718)
   t46 = (v6729 & v6472)
   t47 = (v6727 << 0x2e)
   t48 = (v6731 - v6254)
   t49 = (v6745 - v6753)
   t50 = (v6755 + v6738)
   t51 = (v6753 + v6254)
   t52 = (v6773 - v6753)
   t53 = (v7137 - v7129)
   t54 = extract<63:56>(v2048)
   t55 = extract<55:48>(v2048)
   t56 = extract<47:40>(v2048)
   t57 = extract<39:32>(v2048)
   t58 = extract<31:24>(v2048)
   t59 = extract<23:16>(v2048)
   t60 = extract<15:8>(v2048)
   t61 = extract<63:56>(v2050)
   t62 = extract<55:48>(v2050)
   t63 = extract<47:40>(v2050)
   t64 = extract<39:32>(v2050)
   t65 = extract<31:24>(v2050)
   t66 = extract<23:16>(v2050)
   t67 = extract<15:8>(v2050)
   t68 = extract<63:56>(v2054)
   t69 = extract<55:48>(v2054)
   t70 = extract<47:40>(v2054)
   t71 = extract<39:32>(v2054)
   t72 = extract<31:24>(v2054)
   t73 = extract<23:16>(v2054)
   t74 = extract<15:8>(v2054)
   t75 = extract<63:56>(v2058)
   t76 = extract<55:48>(v2058)
   t77 = extract<47:40>(v2058)
   t78 = extract<39:32>(v2058)
   t79 = extract<31:24>(v2058)
   t80 = extract<23:16>(v2058)
   t81 = extract<15:8>(v2058)
   t82 = extract<63:56>(v2056)
   t83 = extract<55:48>(v2056)
   t84 = extract<47:40>(v2056)
   t85 = extract<39:32>(v2056)
   t86 = extract<31:24>(v2056)
   t87 = extract<23:16>(v2056)
   t88 = extract<15:8>(v2056)
   t89 = extract<63:56>(v2051)
   t90 = extract<55:48>(v2051)
   t91 = extract<47:40>(v2051)
   t92 = extract<39:32>(v2051)
   t93 = extract<31:24>(v2051)
   t94 = extract<23:16>(v2051)
   t95 = extract<15:8>(v2051)
   t96 = extract<63:56>(v2053)
   t97 = extract<55:48>(v2053)
   t98 = extract<47:40>(v2053)
   t99 = extract<39:32>(v2053)
  t100 = extract<31:24>(v2053)
  t101 = extract<23:16>(v2053)
  t102 = extract<15:8>(v2053)
  t103 = extract<63:56>(v2055)
  t104 = extract<55:48>(v2055)
  t105 = extract<47:40>(v2055)
  t106 = extract<39:32>(v2055)
  t107 = extract<31:24>(v2055)
  t108 = extract<23:16>(v2055)
  t109 = extract<15:8>(v2055)
  t110 = extract<63:56>(v2057)
  t111 = extract<55:48>(v2057)
  t112 = extract<47:40>(v2057)
  t113 = extract<39:32>(v2057)
  t114 = extract<31:24>(v2057)
  t115 = extract<23:16>(v2057)
  t116 = extract<15:8>(v2057)
  t117 = extract<63:56>(v2403)
  t118 = extract<55:48>(v2403)
  t119 = extract<47:40>(v2403)
  t120 = extract<39:32>(v2403)
  t121 = extract<31:24>(v2403)
  t122 = extract<23:16>(v2403)
  t123 = extract<15:8>(v2403)
  t124 = extract<63:56>(v2059)
  t125 = extract<55:48>(v2059)
  t126 = extract<47:40>(v2059)
  t127 = extract<39:32>(v2059)
  t128 = extract<31:24>(v2059)
  t129 = extract<23:16>(v2059)
  t130 = extract<15:8>(v2059)
  t131 = extract<63:56>(v2049)
  t132 = extract<55:48>(v2049)
  t133 = extract<47:40>(v2049)
  t134 = extract<39:32>(v2049)
  t135 = extract<31:24>(v2049)
  t136 = extract<23:16>(v2049)
  t137 = extract<15:8>(v2049)
  t138 = extract<63:56>(v3353)
  t139 = extract<55:48>(v3353)
  t140 = extract<47:40>(v3353)
  t141 = extract<39:32>(v3353)
  t142 = extract<31:24>(v3353)
  t143 = extract<23:16>(v3353)
  t144 = extract<15:8>(v3353)
  t145 = extract<63:56>(v4549)
  t146 = extract<55:48>(v4549)
  t147 = extract<47:40>(v4549)
  t148 = extract<39:32>(v4549)
  t149 = extract<31:24>(v4549)
  t150 = extract<23:16>(v4549)
  t151 = extract<15:8>(v4549)
  t152 = extract<63:56>(v4562)
  t153 = extract<55:48>(v4562)
  t154 = extract<47:40>(v4562)
  t155 = extract<39:32>(v4562)
  t156 = extract<31:24>(v4562)
  t157 = extract<23:16>(v4562)
  t158 = extract<15:8>(v4562)
  t159 = extract<63:56>(v4577)
  t160 = extract<55:48>(v4577)
  t161 = extract<47:40>(v4577)
  t162 = extract<39:32>(v4577)
  t163 = extract<31:24>(v4577)
  t164 = extract<23:16>(v4577)
  t165 = extract<15:8>(v4577)
  t166 = extract<63:56>(v4592)
  t167 = extract<55:48>(v4592)
  t168 = extract<47:40>(v4592)
  t169 = extract<39:32>(v4592)
  t170 = extract<31:24>(v4592)
  t171 = extract<23:16>(v4592)
  t172 = extract<15:8>(v4592)
  t173 = extract<63:56>(v4605)
  t174 = extract<55:48>(v4605)
  t175 = extract<47:40>(v4605)
  t176 = extract<39:32>(v4605)
  t177 = extract<31:24>(v4605)
  t178 = extract<23:16>(v4605)
  t179 = extract<15:8>(v4605)
  t180 = extract<63:56>(v4618)
  t181 = extract<55:48>(v4618)
  t182 = extract<47:40>(v4618)
  t183 = extract<39:32>(v4618)
  t184 = extract<31:24>(v4618)
  t185 = extract<23:16>(v4618)
  t186 = extract<15:8>(v4618)
  t187 = extract<63:56>(v4631)
  t188 = extract<55:48>(v4631)
  t189 = extract<47:40>(v4631)
  t190 = extract<39:32>(v4631)
  t191 = extract<31:24>(v4631)
  t192 = extract<23:16>(v4631)
  t193 = extract<15:8>(v4631)
  t194 = extract<31:0>(v6189)
  t195 = (v6173 - v6166)
  t196 = (extract<31:0>(v6189) + zext<?>(v6208))
  t197 = (v6214 - (v6198 + zext<?>(v6232)))
  t198 = extract<31:0>(v6261)
  t199 = extract<63:56>(v6288)
  t200 = extract<55:48>(v6288)
  t201 = extract<47:40>(v6288)
  t202 = extract<39:32>(v6288)
  t203 = extract<31:24>(v6288)
  t204 = extract<23:16>(v6288)
  t205 = extract<15:8>(v6288)
  t206 = extract<63:56>(v6307)
  t207 = extract<55:48>(v6307)
  t208 = extract<47:40>(v6307)
  t209 = extract<39:32>(v6307)
  t210 = extract<31:24>(v6307)
  t211 = extract<23:16>(v6307)
  t212 = extract<15:8>(v6307)
  t213 = (v6324 & 0x7fffff)
  t214 = (v6273 & 0x7fffff)
  t215 = extract<31:0>(v6359)
  t216 = (v6366 & 0x7fffff)
  t217 = -(v6335)
  t218 = (v6377 & 0x7fffff)
  t219 = -(extract<31:0>(v6420))
  t220 = (0x7fffff & v6448)
  t221 = extract<63:56>(v6481)
  t222 = extract<55:48>(v6481)
  t223 = extract<47:40>(v6481)
  t224 = extract<39:32>(v6481)
  t225 = extract<31:24>(v6481)
  t226 = extract<23:16>(v6481)
  t227 = extract<15:8>(v6481)
  t228 = extract<31:0>(v6481)
  t229 = (v6457 - v6432)
  t230 = extract<63:56>(v6034)
  t231 = extract<55:48>(v6034)
  t232 = extract<47:40>(v6034)
  t233 = extract<39:32>(v6034)
  t234 = extract<31:24>(v6034)
  t235 = extract<23:16>(v6034)
  t236 = extract<15:8>(v6034)
  t237 = extract<63:56>(v6131)
  t238 = extract<55:48>(v6131)
  t239 = extract<47:40>(v6131)
  t240 = extract<39:32>(v6131)
  t241 = extract<31:24>(v6131)
  t242 = extract<23:16>(v6131)
  t243 = extract<15:8>(v6131)
  t244 = (v6380 + extract<31:0>(v6420))
  t245 = -(v6640)
  t246 = (v6649 & 0x7fffff)
  t247 = (extract<31:0>(v6672) & extract<31:0>(v6420))
  t248 = (v6674 | extract<31:0>(v6638))
  t249 = (v6682 + v6521)
  t250 = (v6701 - v6690)
  t251 = extract<63:56>(v6811)
  t252 = extract<55:48>(v6811)
  t253 = extract<47:40>(v6811)
  t254 = extract<39:32>(v6811)
  t255 = extract<31:24>(v6811)
  t256 = extract<23:16>(v6811)
  t257 = extract<15:8>(v6811)
  t258 = extract<63:56>(v7045)
  t259 = extract<55:48>(v7045)
  t260 = extract<47:40>(v7045)
  t261 = extract<39:32>(v7045)
  t262 = extract<31:24>(v7045)
  t263 = extract<23:16>(v7045)
  t264 = extract<15:8>(v7045)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008afa4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141933858: mov rbp, rsp
    rbp = v2770;

    // 0x141933862: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14193386a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141933872: mov r13, r12
    r13 = v2673;

    // 0x1419338b7: mov rcx, rax
    rcx = v2856;

    // 0x1419338bd: mov rsi, rcx
    rsi = v2860;

    // 0x1419338d0: mov rsi, rdx
    rsi = v2880;

    // 0x1419338d3: imul rsi, r14
    rsi = v2888;

    // 0x14193391f: mov rbx, rdi
    rbx = v2925;

    // 0x141933945: sub rdx, r10
    rdx = v2987;

    // 0x14193394c: mov rsi, rdi
    rsi = v2985;

    // 0x14193394f: add r8, r10
    r8 = v3014;

    // 0x141933952: add r8, rdx
    r8 = v3036;

    // 0x141933976: mov rcx, rdx
    rcx = v3082;

    // 0x141933979: imul rcx, r14
    rcx = v3090;

    // 0x1419339aa: sub rdx, r10
    rdx = v3131;

    // 0x1419339b5: add r8, r10
    r8 = v3147;

    // 0x1419339b8: add r8, rdx
    r8 = v3182;

    // 0x1419339e5: imul r12, r14
    r12 = v3226;

    // 0x141933a11: mov rdi, rbx
    rdi = v2966;

    // 0x141933a1b: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x141933a22: sub rax, rdx
    rax = v3301;

    // 0x141933a38: add r12, rdx
    r12 = v3337;

    // 0x141933a3b: mov r11, qword ptr [r13 + 0x120]
    r11 = v2057;

    // 0x141933a51: add r12, r9
    r12 = v3345;

    // 0x141933a54: mov rax, r11
    rax = v3353;

    // 0x141933a57: shr rax, 0x26
    rax = t1;

    // 0x141933a5b: mov r13, qword ptr [r13 + 0xf0]
    r13 = v2406;

    // 0x141933a66: mov r9, r13
    r9 = v3398;

    // 0x141933a71: add r9, rax
    r9 = v3400;

    // 0x141933a8b: mov rax, r11
    rax = v3353;

    // 0x141933a8e: and rax, rdx
    rax = t2;

    // 0x141933a97: mov r11, r9
    r11 = v3417;

    // 0x141933aa2: add r9, rax
    r9 = v3452;

    // 0x141933ab6: lea rdx, [r9 + rax]
    rdx = v3498;

    // 0x141933aba: add rbx, rbx
    rbx = v3491;

    // 0x141933abd: mov rcx, rdx
    rcx = v3500;

    // 0x141933ac0: sub rdx, rbx
    rdx = v3500;

    // 0x141933ac7: mov rax, r9
    rax = v3473;

    // 0x141933adb: mov rbx, r9
    rbx = v3473;

    // 0x141933b02: mov rcx, rax
    rcx = v3536;

    // 0x141933b1f: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x141933b29: mov rdx, rcx
    rdx = v3647;

    // 0x141933b4c: imul r9, r14
    r9 = v3687;

    // 0x141933b74: add rax, rcx
    rax = v3744;

    // 0x141933b85: mov r9, r13
    r9 = v3398;

    // 0x141933b88: xor r9, rax
    r9 = v3775;

    // 0x141933b8f: mov rcx, r9
    rcx = v3786;

    // 0x141933b96: mov rdx, r9
    rdx = v3786;

    // 0x141933bad: mov rbx, r13
    rbx = v3398;

    // 0x141933bb0: xor rbx, r11
    rbx = v3822;

    // 0x141933bb7: mov rcx, rbx
    rcx = v3833;

    // 0x141933bbe: mov r9, rbx
    r9 = v3833;

    // 0x141933be0: mov rbx, r13
    rbx = v3398;

    // 0x141933be3: xor rbx, r11
    rbx = v3884;

    // 0x141933bea: mov rcx, rbx
    rcx = v3895;

    // 0x141933bf1: mov r14, rbx
    r14 = v3895;

    // 0x141933c29: mov rbx, r13
    rbx = v3398;

    // 0x141933c2c: xor rbx, r11
    rbx = v3961;

    // 0x141933c33: mov rcx, rbx
    rcx = v3972;

    // 0x141933c3a: mov r14, rbx
    r14 = v3972;

    // 0x141933c6d: mov r11, r13
    r11 = v3398;

    // 0x141933c70: xor r11, r9
    r11 = v4044;

    // 0x141933c77: mov rcx, r11
    rcx = v4055;

    // 0x141933c7e: mov r14, r11
    r14 = v4055;

    // 0x141933ca9: mov rax, rcx
    rax = v4116;

    // 0x141933cba: mov r11, r13
    r11 = v3398;

    // 0x141933cbd: xor r11, rdx
    r11 = v4136;

    // 0x141933cc4: mov rcx, r11
    rcx = v4147;

    // 0x141933ccb: mov r9, r11
    r9 = v4147;

    // 0x141933ce2: mov r14, r13
    r14 = v3398;

    // 0x141933ce5: xor r14, rbx
    r14 = v4183;

    // 0x141933cec: mov rcx, r14
    rcx = v4194;

    // 0x141933cf3: mov r11, r14
    r11 = v4194;

    // 0x141933d1b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x141933d2f: sub rdx, r10
    rdx = v4288;

    // 0x141933d32: imul rdx, rcx
    rdx = v4290;

    // 0x141933d5c: mov r14, r13
    r14 = v3398;

    // 0x141933d5f: xor r14, r9
    r14 = v4338;

    // 0x141933d66: mov rcx, r14
    rcx = v4349;

    // 0x141933d6d: mov r15, r14
    r15 = v4349;

    // 0x141933dab: mov r14, r13
    r14 = v3398;

    // 0x141933db5: xor r14, r9
    r14 = v4434;

    // 0x141933dbc: mov rcx, r14
    rcx = v4456;

    // 0x141933dc3: mov r15, r14
    r15 = v4456;

    // 0x141933dec: mov rax, qword ptr [rbp - 0x58]
    rax = v2796;

    // 0x141933df0: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141933df7: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141933dff: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141933e0e: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x141933e19: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x141933e20: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141933e2b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141933e39: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141933e44: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141933e5c: mov rax, qword ptr [rbp - 0x10]
    rax = v3044;

    // 0x141933e9a: xor r13, rdi
    r13 = v4693;

    // 0x141933ea1: mov rcx, r13
    rcx = v4702;

    // 0x141933ea8: mov r15, r13
    r15 = v4702;

    // 0x141933eca: add rdx, r10
    rdx = v4298;

    // 0x141933ecd: mov rax, r15
    rax = v4760;

    // 0x141933ee4: add rdi, rdx
    rdi = v4778;

    // 0x141933ef1: mov rsi, r9
    rsi = v4575;

    // 0x141933efb: mov rcx, rsi
    rcx = v4829;

    // 0x141933f02: mov rax, rsi
    rax = v4829;

    // 0x141933f19: mov r11, r9
    r11 = v4575;

    // 0x141933f23: mov rcx, r11
    rcx = v4876;

    // 0x141933f2a: mov rsi, r11
    rsi = v4876;

    // 0x141933f4c: mov r8, r9
    r8 = v4575;

    // 0x141933f56: mov rcx, r8
    rcx = v4938;

    // 0x141933f5d: mov r11, r8
    r11 = v4938;

    // 0x141933f74: mov r10, rcx
    r10 = v4969;

    // 0x141933f95: mov r14, rcx
    r14 = v5009;

    // 0x141933fa9: mov rsi, r9
    rsi = v4575;

    // 0x141933fb3: mov rcx, rsi
    rcx = v5040;

    // 0x141933fba: mov r8, rsi
    r8 = v5040;

    // 0x141933fdb: mov r15, qword ptr [rbp - 0x28]
    r15 = v2966;

    // 0x141933ffd: mov rcx, r14
    rcx = v5016;

    // 0x14193400b: mov r10, rdx
    r10 = v5157;

    // 0x141934018: mov r14, r9
    r14 = v4575;

    // 0x141934022: mov rcx, r14
    rcx = v5172;

    // 0x141934029: mov r8, r14
    r8 = v5172;

    // 0x14193403d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3756;

    // 0x141934048: mov r13, r10
    r13 = v5216;

    // 0x14193405c: sub r8, rsi
    r8 = v5254;

    // 0x141934069: mov r14, r9
    r14 = v4575;

    // 0x141934073: mov rcx, r14
    rcx = v5281;

    // 0x14193407a: mov rax, r14
    rax = v5281;

    // 0x1419340a2: mov r10, r9
    r10 = v4575;

    // 0x1419340ac: mov rcx, r10
    rcx = v5342;

    // 0x1419340b3: mov r14, r10
    r14 = v5342;

    // 0x1419340de: mov r15, r9
    r15 = v4575;

    // 0x1419340e8: mov rcx, r15
    rcx = v5409;

    // 0x1419340ef: mov r10, r15
    r10 = v5409;

    // 0x14193410d: mov r15, r9
    r15 = v4575;

    // 0x141934117: mov rcx, r15
    rcx = v5467;

    // 0x14193411e: mov r12, r15
    r12 = v5467;

    // 0x141934153: mov r12, qword ptr [rbp - 0x20]
    r12 = v2985;

    // 0x14193415a: mov r13, qword ptr [rbp - 0x48]
    r13 = v2794;

    // 0x141934165: add r8, rdi
    r8 = v4810;

    // 0x14193418f: mov r12, rcx
    r12 = v5604;

    // 0x1419341a3: mov rcx, r9
    rcx = v5622;

    // 0x1419341aa: mov r15, r9
    r15 = v5622;

    // 0x1419341c5: mov rax, r15
    rax = v5662;

    // 0x1419341cb: sub rax, rsi
    rax = v5682;

    // 0x1419341ce: sub rax, rdx
    rax = v5690;

    // 0x1419341d1: sub rax, r10
    rax = v5698;

    // 0x1419341e5: add r8, r10
    r8 = v5724;

    // 0x1419341f9: mov r14, r12
    r14 = v5611;

    // 0x141934203: add rax, rcx
    rax = v5742;

    // 0x14193420a: mov rdi, r13
    rdi = v5547;

    // 0x141934215: mov r10, qword ptr [rbp - 0x10]
    r10 = v4648;

    // 0x141934219: mov rdx, r10
    rdx = v5805;

    // 0x141934229: mov r12, qword ptr [rbp - 0x38]
    r12 = v4549;

    // 0x14193422d: imul rax, r12
    rax = t3;

    // 0x141934231: sub r12, rdx
    r12 = v5818;

    // 0x141934234: mov rsi, r12
    rsi = v5824;

    // 0x141934237: mov r8, qword ptr [rbp - 0x70]
    r8 = v4116;

    // 0x14193423f: add rdx, rsi
    rdx = v5836;

    // 0x141934242: sub rbx, rdx
    rbx = v4590;

    // 0x141934245: mov r9, qword ptr [rbp - 0x68]
    r9 = v4270;

    // 0x141934249: imul rbx, r9
    rbx = v5848;

    // 0x141934255: mov rdi, r10
    rdi = v5805;

    // 0x14193425b: sub rax, rdx
    rax = v5820;

    // 0x14193425e: sub rdi, rdx
    rdi = v5881;

    // 0x141934261: lea rcx, [rdx + rbx]
    rcx = v5858;

    // 0x141934265: sub rax, rbx
    rax = t4;

    // 0x141934268: sub rdi, rbx
    rdi = t5;

    // 0x14193426b: add rbx, rsi
    rbx = v5858;

    // 0x14193426e: sub r12, rbx
    r12 = t6;

    // 0x141934271: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4731;

    // 0x141934279: add rcx, rax
    rcx = v5904;

    // 0x14193427c: sub rdi, rax
    rdi = v5914;

    // 0x14193427f: sub r12, rax
    r12 = v5930;

    // 0x141934282: mov rax, qword ptr [rbp - 0x30]
    rax = v5216;

    // 0x141934286: or rax, qword ptr [rbp - 0x78]
    rax = v5117;

    // 0x141934292: add rcx, rdi
    rcx = v5944;

    // 0x141934295: sub r12, rdi
    r12 = v5960;

    // 0x141934298: mov rax, r14
    rax = v5754;

    // 0x14193429b: or rax, qword ptr [rbp - 0x28]
    rax = v5576;

    // 0x1419342a3: mov r14, rax
    r14 = v6010;

    // 0x1419342ad: add r12, rcx
    r12 = v5992;

    // 0x1419342b7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4562;

    // 0x1419342be: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4605;

    // 0x1419342c5: sub rsi, rdi
    rsi = t7;

    // 0x1419342c8: mov cl, byte ptr [rbp - 0x40]
    rcx = t8;

    // 0x1419342cb: mov bl, byte ptr [rbp - 1]
    rbx = t9;

    // 0x1419342ce: or bl, cl
    rbx = t10;

    // 0x1419342d0: or r8, r9
    r8 = v5856;

    // 0x1419342d3: or r8, rdx
    r8 = v6072;

    // 0x1419342eb: mov rbx, r8
    rbx = v6079;

    // 0x1419342ee: or r13, r14
    r13 = v6111;

    // 0x1419342f1: imul r13, rsi
    r13 = v6053;

    // 0x1419342f5: add r13, rdi
    r13 = t11;

    // 0x1419342f8: mov rax, r10
    rax = v5805;

    // 0x1419342fb: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4577;

    // 0x141934302: or rax, r9
    rax = v6141;

    // 0x141934305: lea rcx, [r10 + r9]
    rcx = v6141;

    // 0x141934309: mov rdx, rcx
    rdx = v6150;

    // 0x141934319: mov rsi, r9
    rsi = v6141;

    // 0x14193431c: and rsi, rax
    rsi = t12;

    // 0x14193431f: and rdx, rax
    rdx = t13;

    // 0x141934322: mov r11, r10
    r11 = v5805;

    // 0x141934329: shr r9, 0x23
    r9 = t14;

    // 0x141934330: or edi, r9d
    rdi = t15;

    // 0x141934336: adc r11d, r9d
    r11 = t16;

    // 0x14193433f: sbb r11d, edi
    r11 = t17;

    // 0x141934342: shl r11, 0x23
    r11 = t18;

    // 0x141934346: or r11, rcx
    r11 = v6247;

    // 0x141934349: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4618;

    // 0x14193434d: mov eax, ecx
    rax = t19;

    // 0x14193434f: or eax, r10d
    rax = t19;

    // 0x141934352: lea r9d, [r10 + rcx]
    r9 = t20;

    // 0x141934356: mov esi, r9d
    rsi = t20;

    // 0x14193435c: mov rax, qword ptr [rbp - 0x18]
    rax = v4592;

    // 0x141934360: sub rax, r11
    rax = t21;

    // 0x141934367: imul rbx, rax
    rbx = v6288;

    // 0x141934374: mov eax, ecx
    rax = t22;

    // 0x141934376: and eax, edx
    rax = t23;

    // 0x141934378: and esi, edx
    rsi = t24;

    // 0x141934381: mov rdi, rcx
    rdi = v6261;

    // 0x141934384: shr rdi, 0x17
    rdi = t25;

    // 0x141934388: mov r14d, edi
    r14 = t26;

    // 0x14193438b: and r14d, edx
    r14 = t27;

    // 0x14193438e: lea r8d, [r10 + rdi]
    r8 = t28;

    // 0x141934392: or edi, r10d
    rdi = t29;

    // 0x1419343a2: seta r15b
    r15 = t30;

    // 0x1419343a6: add r8d, ebx
    r8 = t28;

    // 0x1419343a9: mov esi, r8d
    rsi = t28;

    // 0x1419343ac: and esi, edx
    rsi = t31;

    // 0x1419343b1: sub r8d, r15d
    r8 = t32;

    // 0x1419343b4: and edx, r8d
    rdx = t33;

    // 0x1419343b7: shl r8, 0x17
    r8 = t34;

    // 0x1419343bb: or r9, r8
    r9 = v6465;

    // 0x1419343be: mov rax, rcx
    rax = v6261;

    // 0x1419343c1: shr rax, 0x2e
    rax = t35;

    // 0x1419343c9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4648;

    // 0x1419343d8: or r8d, eax
    r8 = t36;

    // 0x1419343fe: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2796;

    // 0x141934402: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5767;

    // 0x141934411: mov r12, rdx
    r12 = v6599;

    // 0x141934414: seta cl
    rcx = t37;

    // 0x141934417: add edi, r15d
    rdi = t38;

    // 0x14193441a: neg edi
    rdi = t39;

    // 0x141934424: sete dl
    rdx = t40;

    // 0x141934427: and edx, r15d
    rdx = t41;

    // 0x14193442a: or edx, ecx
    rdx = t42;

    // 0x14193442c: add edx, r8d
    rdx = t43;

    // 0x14193442f: mov rax, qword ptr [rbp - 0x10]
    rax = v6501;

    // 0x141934433: add eax, dword ptr [rbp - 0x50]
    rax = t44;

    // 0x141934436: add eax, r14d
    rax = t44;

    // 0x141934439: sub eax, edx
    rax = t45;

    // 0x14193443b: mov rcx, rax
    rcx = v6719;

    // 0x141934448: and rax, r9
    rax = t46;

    // 0x14193444b: shl rcx, 0x2e
    rcx = t47;

    // 0x14193444f: sub rax, r11
    rax = t48;

    // 0x141934452: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6307;

    // 0x141934456: sub rax, rsi
    rax = t49;

    // 0x141934459: add rax, rcx
    rax = t50;

    // 0x14193445c: lea rcx, [rsi + r11]
    rcx = t51;

    // 0x141934460: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6288;

    // 0x141934464: sub rdx, rsi
    rdx = t52;

    // 0x141934467: mov r15, qword ptr [rbp - 0x38]
    r15 = v5970;

    // 0x14193446f: add rcx, rax
    rcx = v6771;

    // 0x141934472: sub rdx, rax
    rdx = v6775;

    // 0x141934475: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6010;

    // 0x141934480: add rdx, rcx
    rdx = v6789;

    // 0x14193448b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3398;

    // 0x141934492: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3647;

    // 0x141934499: sub rsi, rdx
    rsi = v6832;

    // 0x14193449c: mov r14, qword ptr [rbp - 0x68]
    r14 = v4270;

    // 0x1419344a0: imul rsi, r14
    rsi = v6834;

    // 0x1419344b5: mov r13, qword ptr [rbp - 0x60]
    r13 = v4731;

    // 0x1419344bd: add rax, rsi
    rax = v6844;

    // 0x1419344ce: add rdx, rax
    rdx = v6868;

    // 0x1419344d7: mov rsi, rax
    rsi = v6898;

    // 0x1419344de: add rdx, rsi
    rdx = v6882;

    // 0x1419344e1: sub rcx, rsi
    rcx = v6890;

    // 0x1419344e4: sub rax, rsi
    rax = v6898;

    // 0x1419344e7: mov r10, qword ptr [rbp - 0x28]
    r10 = v5576;

    // 0x1419344ef: add rdx, rcx
    rdx = v6912;

    // 0x1419344f2: sub rax, rcx
    rax = v6928;

    // 0x1419344f5: mov r11, qword ptr [rbp - 0x98]
    r11 = v5611;

    // 0x141934500: add rax, rdx
    rax = v6942;

    // 0x14193450b: mov rax, qword ptr [rbp - 0x118]
    rax = v2824;

    // 0x141934512: or rax, r10
    rax = v6936;

    // 0x141934515: or rax, qword ptr [rbp - 0xf8]
    rax = v4325;

    // 0x141934523: or rax, qword ptr [rbp - 0xf0]
    rax = v6999;

    // 0x14193452a: or rax, r11
    rax = v7006;

    // 0x14193452d: or rax, r15
    rax = v7013;

    // 0x141934530: mov rcx, rax
    rcx = v7020;

    // 0x14193453d: imul rax, rcx
    rax = v7029;

    // 0x14193454e: imul rcx, qword ptr [rbp - 0x110]
    rcx = v3353;

    // 0x14193456c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4663;

    // 0x141934573: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4631;

    // 0x14193457a: sub r9, r8
    r9 = v7071;

    // 0x141934587: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4116;

    // 0x1419345a1: sub rdx, r8
    rdx = v7062;

    // 0x1419345a4: sub rdx, rsi
    rdx = v7099;

    // 0x1419345b4: imul rdi, r14
    rdi = v7117;

    // 0x1419345b8: add rdi, rsi
    rdi = v7125;

    // 0x1419345bb: mov rsi, r9
    rsi = v7073;

    // 0x1419345be: sub rsi, rdi
    rsi = t53;

    // 0x1419345c1: mov rdx, rsi
    rdx = v7139;

    // 0x1419345c8: add rdi, rdx
    rdi = v7129;

    // 0x1419345cb: add r8, rdi
    r8 = v7153;

    // 0x1419345d5: sub rsi, rdx
    rsi = v7139;

    // 0x1419345d8: mov rdx, r8
    rdx = v7161;

    // 0x1419345db: add rdx, rdi
    rdx = v7189;

    // 0x1419345de: sub rsi, rdi
    rsi = v7181;

    // 0x1419345e5: add rsi, rdx
    rsi = v7191;

    // 0x1419345fa: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4760;

    // 0x141934608: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5662;

    // 0x141934612: sub rsi, rdx
    rsi = v7248;

    // 0x141934615: mov r8, rsi
    r8 = v7256;

    // 0x141934629: add rdi, rdx
    rdi = v7276;

    // 0x14193463d: add rdx, rsi
    rdx = v7294;

    // 0x141934652: add rdx, rcx
    rdx = v7325;

    // 0x141934655: imul rdx, r14
    rdx = v7327;

    // 0x14193466d: sub rcx, rsi
    rcx = v7339;

    // 0x141934682: sub rcx, rdi
    rcx = v7361;

    // 0x141934697: sub rcx, r8
    rcx = v7383;

    // 0x1419346ab: sub rcx, r9
    rcx = v7405;

    // 0x1419346bf: add rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x1419346c9: add rax, rsi
    rax = v7457;

    // 0x1419346cc: add rax, rdi
    rax = v7465;

    // 0x1419346cf: add rax, r8
    rax = v7473;

    // 0x1419346d2: add rax, r9
    rax = v7481;

    // 0x1419346d5: add rax, r10
    rax = v7489;

    // 0x1419346f0: pop rbp
    rbp = v2057;

    // 0x1403d21ed: mov rsp, r12
    rsp = v6636;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6034;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6131;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6811;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6964;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7045;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7211;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d21fd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t54;
    *(uint8_t*)0x7fff001fee4e = t55;
    *(uint8_t*)0x7fff001fee4d = t56;
    *(uint8_t*)0x7fff001fee4c = t57;
    *(uint8_t*)0x7fff001fee4b = t58;
    *(uint8_t*)0x7fff001fee4a = t59;
    *(uint8_t*)0x7fff001fee49 = t60;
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
    *(uint8_t*)0x7fff001fee77 = t61;
    *(uint8_t*)0x7fff001fee76 = t62;
    *(uint8_t*)0x7fff001fee75 = t63;
    *(uint8_t*)0x7fff001fee74 = t64;
    *(uint8_t*)0x7fff001fee73 = t65;
    *(uint8_t*)0x7fff001fee72 = t66;
    *(uint8_t*)0x7fff001fee71 = t67;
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
    *(uint8_t*)0x7fff001fee97 = t68;
    *(uint8_t*)0x7fff001fee96 = t69;
    *(uint8_t*)0x7fff001fee95 = t70;
    *(uint8_t*)0x7fff001fee94 = t71;
    *(uint8_t*)0x7fff001fee93 = t72;
    *(uint8_t*)0x7fff001fee92 = t73;
    *(uint8_t*)0x7fff001fee91 = t74;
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
    *(uint8_t*)0x7fff001feecf = t75;
    *(uint8_t*)0x7fff001feece = t76;
    *(uint8_t*)0x7fff001feecd = t77;
    *(uint8_t*)0x7fff001feecc = t78;
    *(uint8_t*)0x7fff001feecb = t79;
    *(uint8_t*)0x7fff001feeca = t80;
    *(uint8_t*)0x7fff001feec9 = t81;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t82;
    *(uint8_t*)0x7fff001fee26 = t83;
    *(uint8_t*)0x7fff001fee25 = t84;
    *(uint8_t*)0x7fff001fee24 = t85;
    *(uint8_t*)0x7fff001fee23 = t86;
    *(uint8_t*)0x7fff001fee22 = t87;
    *(uint8_t*)0x7fff001fee21 = t88;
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
    *(uint8_t*)0x7fff001fef2f = t89;
    *(uint8_t*)0x7fff001fef2e = t90;
    *(uint8_t*)0x7fff001fef2d = t91;
    *(uint8_t*)0x7fff001fef2c = t92;
    *(uint8_t*)0x7fff001fef2b = t93;
    *(uint8_t*)0x7fff001fef2a = t94;
    *(uint8_t*)0x7fff001fef29 = t95;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t96;
    *(uint8_t*)0x7fff001fef3e = t97;
    *(uint8_t*)0x7fff001fef3d = t98;
    *(uint8_t*)0x7fff001fef3c = t99;
    *(uint8_t*)0x7fff001fef3b = t100;
    *(uint8_t*)0x7fff001fef3a = t101;
    *(uint8_t*)0x7fff001fef39 = t102;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t103;
    *(uint8_t*)0x7fff001fef46 = t104;
    *(uint8_t*)0x7fff001fef45 = t105;
    *(uint8_t*)0x7fff001fef44 = t106;
    *(uint8_t*)0x7fff001fef43 = t107;
    *(uint8_t*)0x7fff001fef42 = t108;
    *(uint8_t*)0x7fff001fef41 = t109;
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
    *(uint8_t*)0x7fff001fef67 = t110;
    *(uint8_t*)0x7fff001fef66 = t111;
    *(uint8_t*)0x7fff001fef65 = t112;
    *(uint8_t*)0x7fff001fef64 = t113;
    *(uint8_t*)0x7fff001fef63 = t114;
    *(uint8_t*)0x7fff001fef62 = t115;
    *(uint8_t*)0x7fff001fef61 = t116;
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
    *(uint8_t*)0x7fff001fef97 = t117;
    *(uint8_t*)0x7fff001fef96 = t118;
    *(uint8_t*)0x7fff001fef95 = t119;
    *(uint8_t*)0x7fff001fef94 = t120;
    *(uint8_t*)0x7fff001fef93 = t121;
    *(uint8_t*)0x7fff001fef92 = t122;
    *(uint8_t*)0x7fff001fef91 = t123;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t124;
    *(uint8_t*)0x7fff001fef9e = t125;
    *(uint8_t*)0x7fff001fef9d = t126;
    *(uint8_t*)0x7fff001fef9c = t127;
    *(uint8_t*)0x7fff001fef9b = t128;
    *(uint8_t*)0x7fff001fef9a = t129;
    *(uint8_t*)0x7fff001fef99 = t130;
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
    *(uint8_t*)0x7fff001fefb7 = t131;
    *(uint8_t*)0x7fff001fefb6 = t132;
    *(uint8_t*)0x7fff001fefb5 = t133;
    *(uint8_t*)0x7fff001fefb4 = t134;
    *(uint8_t*)0x7fff001fefb3 = t135;
    *(uint8_t*)0x7fff001fefb2 = t136;
    *(uint8_t*)0x7fff001fefb1 = t137;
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

    // 0x1403eb78a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008afb5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008afc6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141933857: push rbp
    *(uint8_t*)0x7fff001fee37 = t110;
    *(uint8_t*)0x7fff001fee36 = t111;
    *(uint8_t*)0x7fff001fee35 = t112;
    *(uint8_t*)0x7fff001fee34 = t113;
    *(uint8_t*)0x7fff001fee33 = t114;
    *(uint8_t*)0x7fff001fee32 = t115;
    *(uint8_t*)0x7fff001fee31 = t116;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14193388e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c0139252a5c457;

    // 0x141933895: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2824;

    // 0x1419338a9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c0139252a5c458;

    // 0x1419338e1: cmp r15, r9
    *(bytes<0>*)<sym> = 0xec488b69e4d76739;

    // 0x1419338f4: cmp r15, r9
    *(bytes<0>*)<sym> = 0xec488b69e4d7673a;

    // 0x14193392e: cmp r15, r9
    *(bytes<0>*)<sym> = 0xb8a439f86e5d1746;

    // 0x14193393b: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141933955: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3044;

    // 0x1419339b1: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x1419339e9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x141933a14: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2966;

    // 0x141933a42: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x141933a46: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t138;
    *(uint8_t*)0x7fff001fed26 = t139;
    *(uint8_t*)0x7fff001fed25 = t140;
    *(uint8_t*)0x7fff001fed24 = t141;
    *(uint8_t*)0x7fff001fed23 = t142;
    *(uint8_t*)0x7fff001fed22 = t143;
    *(uint8_t*)0x7fff001fed21 = t144;
    *(uint64_t*)0x7fff001fed20 = v3353;

    // 0x141933af5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141933aff: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3554;

    // 0x141933b18: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xeb;
    *(uint8_t*)0x7fff001fed2e = 0x88;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0xae;
    *(uint8_t*)0x7fff001fed2a = 0x53;
    *(uint8_t*)0x7fff001fed29 = 0x54;
    *(uint64_t*)0x7fff001fed28 = v3647;

    // 0x141933b77: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3756;

    // 0x141933c9c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa1d4a477217d81cb;

    // 0x141933cac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4116;

    // 0x141933d0c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x84;
    *(uint8_t*)0x7fff001fedee = 0x9;
    *(uint8_t*)0x7fff001feded = 0x92;
    *(uint8_t*)0x7fff001fedec = 0x40;
    *(uint8_t*)0x7fff001fedeb = 0xeb;
    *(uint8_t*)0x7fff001fedea = 0xe0;
    *(uint8_t*)0x7fff001fede9 = 0x19;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x141933d15: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x16;

    // 0x141933d21: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4270;

    // 0x141933d4b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4325;

    // 0x141933d94: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4412;

    // 0x141933dae: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3398;

    // 0x141933de9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x30554c1a6934aaa;

    // 0x141933df3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x7c;
    *(uint8_t*)0x7fff001fedb6 = 0xd9;
    *(uint8_t*)0x7fff001fedb5 = 0x99;
    *(uint8_t*)0x7fff001fedb4 = 0x14;
    *(uint8_t*)0x7fff001fedb3 = 0x1b;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0xce;
    *(uint64_t*)0x7fff001fedb0 = v4536;

    // 0x141933dfb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t145;
    *(uint8_t*)0x7fff001fedfe = t146;
    *(uint8_t*)0x7fff001fedfd = t147;
    *(uint8_t*)0x7fff001fedfc = t148;
    *(uint8_t*)0x7fff001fedfb = t149;
    *(uint8_t*)0x7fff001fedfa = t150;
    *(uint8_t*)0x7fff001fedf9 = t151;
    *(uint64_t*)0x7fff001fedf8 = v4549;

    // 0x141933e03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t152;
    *(uint8_t*)0x7fff001fed7e = t153;
    *(uint8_t*)0x7fff001fed7d = t154;
    *(uint8_t*)0x7fff001fed7c = t155;
    *(uint8_t*)0x7fff001fed7b = t156;
    *(uint8_t*)0x7fff001fed7a = t157;
    *(uint8_t*)0x7fff001fed79 = t158;
    *(uint64_t*)0x7fff001fed78 = v4562;

    // 0x141933e12: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t159;
    *(uint8_t*)0x7fff001fed76 = t160;
    *(uint8_t*)0x7fff001fed75 = t161;
    *(uint8_t*)0x7fff001fed74 = t162;
    *(uint8_t*)0x7fff001fed73 = t163;
    *(uint8_t*)0x7fff001fed72 = t164;
    *(uint8_t*)0x7fff001fed71 = t165;
    *(uint64_t*)0x7fff001fed70 = v4577;

    // 0x141933e27: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t166;
    *(uint8_t*)0x7fff001fee1e = t167;
    *(uint8_t*)0x7fff001fee1d = t168;
    *(uint8_t*)0x7fff001fee1c = t169;
    *(uint8_t*)0x7fff001fee1b = t170;
    *(uint8_t*)0x7fff001fee1a = t171;
    *(uint8_t*)0x7fff001fee19 = t172;
    *(uint64_t*)0x7fff001fee18 = v4592;

    // 0x141933e32: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t173;
    *(uint8_t*)0x7fff001fed86 = t174;
    *(uint8_t*)0x7fff001fed85 = t175;
    *(uint8_t*)0x7fff001fed84 = t176;
    *(uint8_t*)0x7fff001fed83 = t177;
    *(uint8_t*)0x7fff001fed82 = t178;
    *(uint8_t*)0x7fff001fed81 = t179;
    *(uint64_t*)0x7fff001fed80 = v4605;

    // 0x141933e40: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t180;
    *(uint8_t*)0x7fff001fede6 = t181;
    *(uint8_t*)0x7fff001fede5 = t182;
    *(uint8_t*)0x7fff001fede4 = t183;
    *(uint8_t*)0x7fff001fede3 = t184;
    *(uint8_t*)0x7fff001fede2 = t185;
    *(uint8_t*)0x7fff001fede1 = t186;
    *(uint64_t*)0x7fff001fede0 = v4618;

    // 0x141933e4b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t187;
    *(uint8_t*)0x7fff001fed4e = t188;
    *(uint8_t*)0x7fff001fed4d = t189;
    *(uint8_t*)0x7fff001fed4c = t190;
    *(uint8_t*)0x7fff001fed4b = t191;
    *(uint8_t*)0x7fff001fed4a = t192;
    *(uint8_t*)0x7fff001fed49 = t193;
    *(uint64_t*)0x7fff001fed48 = v4631;

    // 0x141933e64: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4648;

    // 0x141933e76: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4663;

    // 0x141933e81: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4676;

    // 0x141933eb5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4731;

    // 0x141933ec3: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x95;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0x12;
    *(uint8_t*)0x7fff001fed33 = 0xd2;
    *(uint8_t*)0x7fff001fed32 = 0xa;
    *(uint8_t*)0x7fff001fed31 = 0x82;
    *(uint64_t*)0x7fff001fed30 = v4760;

    // 0x141933f77: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x48;
    *(uint8_t*)0x7fff001fed8e = 0x9e;
    *(uint8_t*)0x7fff001fed8d = 0x6;
    *(uint8_t*)0x7fff001fed8c = 0x2a;
    *(uint8_t*)0x7fff001fed8b = 0xef;
    *(uint8_t*)0x7fff001fed8a = 0xf2;
    *(uint8_t*)0x7fff001fed89 = 0xeb;
    *(uint64_t*)0x7fff001fed88 = v4969;

    // 0x141933f98: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa4;
    *(uint8_t*)0x7fff001fed96 = 0xb;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0xdd;
    *(uint8_t*)0x7fff001fed92 = 0xab;
    *(uint8_t*)0x7fff001fed91 = 0x4f;
    *(uint64_t*)0x7fff001fed90 = v5009;

    // 0x141933ff5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5117;

    // 0x141934041: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x88;
    *(uint8_t*)0x7fff001ff00d = 0x4b;
    *(uint8_t*)0x7fff001ff00c = 0x3e;
    *(uint8_t*)0x7fff001ff00b = 0xae;
    *(uint8_t*)0x7fff001ff00a = 0x53;
    *(uint8_t*)0x7fff001ff009 = 0x54;
    *(uint64_t*)0x7fff001ff008 = v5203;

    // 0x14193404b: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5216;

    // 0x141934179: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5576;

    // 0x1419341be: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x7a;
    *(uint8_t*)0x7fff001fed6e = 0xc7;
    *(uint8_t*)0x7fff001fed6d = 0xe3;
    *(uint8_t*)0x7fff001fed6c = 0xae;
    *(uint8_t*)0x7fff001fed6b = 0x6d;
    *(uint8_t*)0x7fff001fed6a = 0x6a;
    *(uint8_t*)0x7fff001fed69 = 0x41;
    *(uint64_t*)0x7fff001fed68 = v5662;

    // 0x1419341fc: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5611;

    // 0x141934206: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xfc;
    *(uint8_t*)0x7fff001fee16 = 0xe1;
    *(uint8_t*)0x7fff001fee15 = 0x1;
    *(uint8_t*)0x7fff001fee14 = 0xeb;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0xbd;
    *(uint8_t*)0x7fff001fee11 = 0xd7;
    *(uint64_t*)0x7fff001fee10 = v5767;

    // 0x14193428a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5970;

    // 0x1419342a6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6010;

    // 0x141934330: or edi, r9d
    *(bytes<0>*)<sym> = t194;

    // 0x141934333: cmp rdx, rsi
    *(bytes<0>*)<sym> = t195;

    // 0x141934336: adc r11d, r9d
    *(bytes<0>*)<sym> = t196;

    // 0x14193433c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6173;

    // 0x14193433f: sbb r11d, edi
    *(bytes<0>*)<sym> = t197;

    // 0x14193434d: mov eax, ecx
    *(bytes<0>*)<sym> = t198;

    // 0x141934352: lea r9d, [r10 + rcx]
    *(bytes<0>*)<sym> = t198;

    // 0x141934363: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t199;
    *(uint8_t*)0x7fff001fee1e = t200;
    *(uint8_t*)0x7fff001fee1d = t201;
    *(uint8_t*)0x7fff001fee1c = t202;
    *(uint8_t*)0x7fff001fee1b = t203;
    *(uint8_t*)0x7fff001fee1a = t204;
    *(uint8_t*)0x7fff001fee19 = t205;
    *(uint64_t*)0x7fff001fee18 = v6288;

    // 0x14193436b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t206;
    *(uint8_t*)0x7fff001fedf6 = t207;
    *(uint8_t*)0x7fff001fedf5 = t208;
    *(uint8_t*)0x7fff001fedf4 = t209;
    *(uint8_t*)0x7fff001fedf3 = t210;
    *(uint8_t*)0x7fff001fedf2 = t211;
    *(uint8_t*)0x7fff001fedf1 = t212;
    *(uint64_t*)0x7fff001fedf0 = v6307;

    // 0x141934374: mov eax, ecx
    *(bytes<0>*)<sym> = t198;

    // 0x141934376: and eax, edx
    *(bytes<0>*)<sym> = t213;

    // 0x141934378: and esi, edx
    *(bytes<0>*)<sym> = t214;

    // 0x141934388: mov r14d, edi
    *(bytes<0>*)<sym> = t215;

    // 0x14193438b: and r14d, edx
    *(bytes<0>*)<sym> = t216;

    // 0x14193438e: lea r8d, [r10 + rdi]
    *(bytes<0>*)<sym> = t215;

    // 0x141934392: or edi, r10d
    *(bytes<0>*)<sym> = t215;

    // 0x141934397: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193439f: cmp r9d, esi
    *(bytes<0>*)<sym> = t217;

    // 0x1419343ac: and esi, edx
    *(bytes<0>*)<sym> = t218;

    // 0x1419343b1: sub r8d, r15d
    *(bytes<0>*)<sym> = t219;

    // 0x1419343b4: and edx, r8d
    *(bytes<0>*)<sym> = t220;

    // 0x1419343c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t221;
    *(uint8_t*)0x7fff001fede6 = t222;
    *(uint8_t*)0x7fff001fede5 = t223;
    *(uint8_t*)0x7fff001fede4 = t224;
    *(uint8_t*)0x7fff001fede3 = t225;
    *(uint8_t*)0x7fff001fede2 = t226;
    *(uint8_t*)0x7fff001fede1 = t227;
    *(uint64_t*)0x7fff001fede0 = v6481;

    // 0x1419343d1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6501;

    // 0x1419343d8: or r8d, eax
    *(bytes<0>*)<sym> = t228;

    // 0x1419343dd: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419343e9: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419343fc: cmp edx, esi
    *(bytes<0>*)<sym> = t229;

    // 0x141934406: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0xe1;
    *(uint8_t*)0x7fff001fee45 = 0x1;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0x40;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0xd7;
    *(uint64_t*)0x7fff001fee40 = v6601;

    // 0x141934409: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
    *(uint64_t*)0x7fff001fee48 = v6034;

    // 0x14193440d: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
    *(uint64_t*)0x7fff001fee70 = v6131;

    // 0x141934417: add edi, r15d
    *(bytes<0>*)<sym> = t244;

    // 0x14193441a: neg edi
    *(bytes<0>*)<sym> = t245;

    // 0x14193441e: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t246;

    // 0x141934427: and edx, r15d
    *(bytes<0>*)<sym> = t247;

    // 0x14193442a: or edx, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x14193442c: add edx, r8d
    *(bytes<0>*)<sym> = t249;

    // 0x141934433: add eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t228;

    // 0x141934439: sub eax, edx
    *(bytes<0>*)<sym> = t250;

    // 0x141934483: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v6811;

    // 0x141934503: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x88;
    *(uint8_t*)0x7fff001fef35 = 0x4b;
    *(uint8_t*)0x7fff001fef34 = 0x3e;
    *(uint8_t*)0x7fff001fef33 = 0xae;
    *(uint8_t*)0x7fff001fef32 = 0x53;
    *(uint8_t*)0x7fff001fef31 = 0x54;
    *(uint64_t*)0x7fff001fef30 = v6964;

    // 0x141934556: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
    *(uint64_t*)0x7fff001fef60 = v7045;

    // 0x1419345e8: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xc0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7211;

    // 0x141934640: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xeb;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0x4a;
    *(uint8_t*)0x7fff001fefdc = 0x4;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0x22;
    *(uint8_t*)0x7fff001fefd9 = 0x6c;
    *(uint64_t*)0x7fff001fefd8 = v7306;

    // 0x1403d21f0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1403d21f5;

    // 0x1403d21fd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2201;

    // 0xeb884b3eae536c7a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = 0x62;
```
