# Devirtualized pseudocode — chain bdll_1803f1c35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1c35` |
| seed | `0xc8271020ea48eeb4` |
| insns_emulated | `1022` |
| expected_insns | `930` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 1050 |
| stmts after lifting | 1966 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x42a9a3130dd8ae51
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2865)
    t2 = (v2846 - v2865)
    t3 = (v3794 + v3801)
    t4 = (v3803 - v3743)
    t5 = (v3822 - v3788)
    t6 = (v3838 + v3830)
    t7 = (v3873 + v3869)
    t8 = (v4061 + v3801)
    t9 = (v4087 + v4068)
   t10 = (v4134 - v4124)
   t11 = (v4149 + v4141)
   t12 = (v4176 - v4124)
   t13 = (v4124 + v4159)
   t14 = (v4183 - v4159)
   t15 = (v4207 + v4199)
   t16 = (v4217 + v4191)
   t17 = (v4319 - v2865)
   t18 = (v4331 + v4321)
   t19 = (v4348 + v4338)
   t20 = (v4364 + v4346)
   t21 = (v4371 - v4358)
   t22 = (v4387 + v4379)
   t23 = (v4405 + v4346)
   t24 = (v2865 + v4358)
   t25 = (v4412 - v4358)
   t26 = (v4422 + v4438)
   t27 = (v4430 - v4438)
   t28 = (v4498 + v4450)
   t29 = -(v6321)
   t30 = (v6339 - v6321)
   t31 = (v6335 + v6321)
   t32 = (v6341 - v6335)
   t33 = (v6323 - v6335)
   t34 = (v6375 + v6439)
   t35 = (v6391 - v6439)
   t36 = (v6480 - v6482)
   t37 = concat(extract<63:8>(v6443), 0x7c)
   t38 = concat(extract<63:8>(v6439), 0x0)
   t39 = (v6649 - v6641)
   t40 = (v6701 - v6677)
   t41 = (v6711 - v6697)
   t42 = (v6735 + v6727)
   t43 = (v6651 - v6719)
   t44 = (v6745 + v6761)
   t45 = (v6753 - v6761)
   t46 = (v6841 - v6806)
   t47 = (v6843 - v6835)
   t48 = (v6851 + v6823)
   t49 = -(v7037)
   t50 = (v7049 + v7041)
   t51 = (v7063 - v7037)
   t52 = (v7083 + v7081)
   t53 = (v7097 - v7037)
   t54 = (v7107 - v7093)
   t55 = (v7125 + v7123)
   t56 = (v7135 - v7093)
   t57 = (v7143 + v7093)
   t58 = (v7151 - v7169)
   t59 = (v7159 + v7169)
   t60 = (v7631 * v7629)
   t61 = (v7637 >> 0x20)
   t62 = (v7646 >> 0x3c)
   t63 = (v7639 >> (zext<64>(extract<7:0>(v7648)) & 0x3f))
   t64 = (v7655 ^ v7633)
   t65 = (v7662 * v7629)
   t66 = (v7669 ^ v7627)
   t67 = (v7680 * v7673)
   t68 = (v7686 ^ v7682)
   t69 = (v7673 * v7703)
   t70 = (v7709 ^ v7705)
   t71 = (v7728 * v7625)
   t72 = extract<127:64>((zext<?>(v7728) * zext<?>(v7625)))
   t73 = extract<63:0>(bvudiv(concat(v7731, v7730), zext<?>(v7517)))
   t74 = extract<63:0>(bvurem(concat(v7731, v7730), zext<?>(v7517)))
   t75 = extract<63:56>(v2059)
   t76 = extract<55:48>(v2059)
   t77 = extract<47:40>(v2059)
   t78 = extract<39:32>(v2059)
   t79 = extract<31:24>(v2059)
   t80 = extract<23:16>(v2059)
   t81 = extract<15:8>(v2059)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2056)
   t90 = extract<55:48>(v2056)
   t91 = extract<47:40>(v2056)
   t92 = extract<39:32>(v2056)
   t93 = extract<31:24>(v2056)
   t94 = extract<23:16>(v2056)
   t95 = extract<15:8>(v2056)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2049)
  t104 = extract<55:48>(v2049)
  t105 = extract<47:40>(v2049)
  t106 = extract<39:32>(v2049)
  t107 = extract<31:24>(v2049)
  t108 = extract<23:16>(v2049)
  t109 = extract<15:8>(v2049)
  t110 = extract<63:56>(v2055)
  t111 = extract<55:48>(v2055)
  t112 = extract<47:40>(v2055)
  t113 = extract<39:32>(v2055)
  t114 = extract<31:24>(v2055)
  t115 = extract<23:16>(v2055)
  t116 = extract<15:8>(v2055)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2247)
  t132 = extract<55:48>(v2247)
  t133 = extract<47:40>(v2247)
  t134 = extract<39:32>(v2247)
  t135 = extract<31:24>(v2247)
  t136 = extract<23:16>(v2247)
  t137 = extract<15:8>(v2247)
  t138 = extract<63:56>(v2058)
  t139 = extract<55:48>(v2058)
  t140 = extract<47:40>(v2058)
  t141 = extract<39:32>(v2058)
  t142 = extract<31:24>(v2058)
  t143 = extract<23:16>(v2058)
  t144 = extract<15:8>(v2058)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2057)
  t153 = extract<55:48>(v2057)
  t154 = extract<47:40>(v2057)
  t155 = extract<39:32>(v2057)
  t156 = extract<31:24>(v2057)
  t157 = extract<23:16>(v2057)
  t158 = extract<15:8>(v2057)
  t159 = extract<63:56>(v2805)
  t160 = extract<55:48>(v2805)
  t161 = extract<47:40>(v2805)
  t162 = extract<39:32>(v2805)
  t163 = extract<31:24>(v2805)
  t164 = extract<23:16>(v2805)
  t165 = extract<15:8>(v2805)
  t166 = extract<63:56>(v2820)
  t167 = extract<55:48>(v2820)
  t168 = extract<47:40>(v2820)
  t169 = extract<39:32>(v2820)
  t170 = extract<31:24>(v2820)
  t171 = extract<23:16>(v2820)
  t172 = extract<15:8>(v2820)
  t173 = extract<63:56>(v2833)
  t174 = extract<55:48>(v2833)
  t175 = extract<47:40>(v2833)
  t176 = extract<39:32>(v2833)
  t177 = extract<31:24>(v2833)
  t178 = extract<23:16>(v2833)
  t179 = extract<15:8>(v2833)
  t180 = extract<63:56>(v2908)
  t181 = extract<55:48>(v2908)
  t182 = extract<47:40>(v2908)
  t183 = extract<39:32>(v2908)
  t184 = extract<31:24>(v2908)
  t185 = extract<23:16>(v2908)
  t186 = extract<15:8>(v2908)
  t187 = extract<63:56>(v2925)
  t188 = extract<55:48>(v2925)
  t189 = extract<47:40>(v2925)
  t190 = extract<39:32>(v2925)
  t191 = extract<31:24>(v2925)
  t192 = extract<23:16>(v2925)
  t193 = extract<15:8>(v2925)
  t194 = extract<63:56>(v2938)
  t195 = extract<55:48>(v2938)
  t196 = extract<47:40>(v2938)
  t197 = extract<39:32>(v2938)
  t198 = extract<31:24>(v2938)
  t199 = extract<23:16>(v2938)
  t200 = extract<15:8>(v2938)
  t201 = extract<63:56>(v2951)
  t202 = extract<55:48>(v2951)
  t203 = extract<47:40>(v2951)
  t204 = extract<39:32>(v2951)
  t205 = extract<31:24>(v2951)
  t206 = extract<23:16>(v2951)
  t207 = extract<15:8>(v2951)
  t208 = extract<63:56>(v2977)
  t209 = extract<55:48>(v2977)
  t210 = extract<47:40>(v2977)
  t211 = extract<39:32>(v2977)
  t212 = extract<31:24>(v2977)
  t213 = extract<23:16>(v2977)
  t214 = extract<15:8>(v2977)
  t215 = extract<63:56>(v3803)
  t216 = extract<55:48>(v3803)
  t217 = extract<47:40>(v3803)
  t218 = extract<39:32>(v3803)
  t219 = extract<31:24>(v3803)
  t220 = extract<23:16>(v3803)
  t221 = extract<15:8>(v3803)
  t222 = extract<63:56>(v3881)
  t223 = extract<55:48>(v3881)
  t224 = extract<47:40>(v3881)
  t225 = extract<39:32>(v3881)
  t226 = extract<31:24>(v3881)
  t227 = extract<23:16>(v3881)
  t228 = extract<15:8>(v3881)
  t229 = extract<63:56>(v4068)
  t230 = extract<55:48>(v4068)
  t231 = extract<47:40>(v4068)
  t232 = extract<39:32>(v4068)
  t233 = extract<31:24>(v4068)
  t234 = extract<23:16>(v4068)
  t235 = extract<15:8>(v4068)
  t236 = extract<63:56>(v4089)
  t237 = extract<55:48>(v4089)
  t238 = extract<47:40>(v4089)
  t239 = extract<39:32>(v4089)
  t240 = extract<31:24>(v4089)
  t241 = extract<23:16>(v4089)
  t242 = extract<15:8>(v4089)
  t243 = extract<63:56>(v4234)
  t244 = extract<55:48>(v4234)
  t245 = extract<47:40>(v4234)
  t246 = extract<39:32>(v4234)
  t247 = extract<31:24>(v4234)
  t248 = extract<23:16>(v4234)
  t249 = extract<15:8>(v4234)
  t250 = extract<63:56>(v6463)
  t251 = extract<55:48>(v6463)
  t252 = extract<47:40>(v6463)
  t253 = extract<39:32>(v6463)
  t254 = extract<31:24>(v6463)
  t255 = extract<23:16>(v6463)
  t256 = extract<15:8>(v6463)
  t257 = extract<63:56>(v6604)
  t258 = extract<55:48>(v6604)
  t259 = extract<47:40>(v6604)
  t260 = extract<39:32>(v6604)
  t261 = extract<31:24>(v6604)
  t262 = extract<23:16>(v6604)
  t263 = extract<15:8>(v6604)
  t264 = extract<63:56>(v6785)
  t265 = extract<55:48>(v6785)
  t266 = extract<47:40>(v6785)
  t267 = extract<39:32>(v6785)
  t268 = extract<31:24>(v6785)
  t269 = extract<23:16>(v6785)
  t270 = extract<15:8>(v6785)
  t271 = extract<63:56>(v7193)
  t272 = extract<55:48>(v7193)
  t273 = extract<47:40>(v7193)
  t274 = extract<39:32>(v7193)
  t275 = extract<31:24>(v7193)
  t276 = extract<23:16>(v7193)
  t277 = extract<15:8>(v7193)
  t278 = extract<63:56>(v7553)
  t279 = extract<55:48>(v7553)
  t280 = extract<47:40>(v7553)
  t281 = extract<39:32>(v7553)
  t282 = extract<31:24>(v7553)
  t283 = extract<23:16>(v7553)
  t284 = extract<15:8>(v7553)
  t285 = extract<63:56>(v7511)
  t286 = extract<55:48>(v7511)
  t287 = extract<47:40>(v7511)
  t288 = extract<39:32>(v7511)
  t289 = extract<31:24>(v7511)
  t290 = extract<23:16>(v7511)
  t291 = extract<15:8>(v7511)
  t292 = extract<63:56>(v7545)
  t293 = extract<55:48>(v7545)
  t294 = extract<47:40>(v7545)
  t295 = extract<39:32>(v7545)
  t296 = extract<31:24>(v7545)
  t297 = extract<23:16>(v7545)
  t298 = extract<15:8>(v7545)
  t299 = (v7539 & v7688)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800754d7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805956d2: mov rbp, rsp
    rbp = v2770;

    // 0x1805956dc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805956e4: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805956ed: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1805956f2: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805956fe: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18059570d: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180595715: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18059571d: mov r9, r12
    r9 = v2673;

    // 0x180595724: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180595733: sub r8, rdx
    r8 = t1;

    // 0x18059575b: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x180595769: imul r8, r13
    r8 = v2867;

    // 0x18059576d: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x18059577b: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x180595786: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x180595794: mov rax, qword ptr [r9 + 0x170]
    rax = v2411;

    // 0x18059579f: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x1805957ae: mov r8, r10
    r8 = v2990;

    // 0x1805957d5: add rbx, r8
    rbx = v3035;

    // 0x1805957d8: imul rbx, r13
    rbx = v3043;

    // 0x180595815: mov r15, r10
    r15 = v2990;

    // 0x180595830: or r8, r15
    r8 = v3109;

    // 0x180595833: mov r11, r10
    r11 = v2990;

    // 0x180595855: add r15, r11
    r15 = v3205;

    // 0x1805958a1: add r8, r10
    r8 = v3297;

    // 0x1805958a4: lea r9, [rbx + r15]
    r9 = v3055;

    // 0x1805958a8: sub r8, r15
    r8 = v3312;

    // 0x1805958d5: imul rbx, rcx
    rbx = v3358;

    // 0x18059590c: imul r14, r11
    r14 = v3397;

    // 0x18059594c: imul r9, rcx
    r9 = v3497;

    // 0x180595987: imul r10, r11
    r10 = v3547;

    // 0x18059598e: sub rsi, rdx
    rsi = t2;

    // 0x180595991: imul rsi, r13
    rsi = v3585;

    // 0x1805959a6: mov rsi, rdi
    rsi = v2818;

    // 0x1805959bc: imul r8, r13
    r8 = v3637;

    // 0x1805959f7: imul r9, rcx
    r9 = v3676;

    // 0x180595a3f: imul r10, rcx
    r10 = v3780;

    // 0x180595a50: mov r14, qword ptr [rbp - 0x10]
    r14 = v2938;

    // 0x180595a54: add rax, r14
    rax = t3;

    // 0x180595a5e: sub rax, r9
    rax = t4;

    // 0x180595a61: sub rax, r10
    rax = t5;

    // 0x180595a6e: add rbx, rax
    rbx = t6;

    // 0x180595a85: imul rbx, r11
    rbx = v3840;

    // 0x180595a8c: add r10, rbx
    r10 = t7;

    // 0x180595a8f: imul r8, r11
    r8 = v3733;

    // 0x180595ac1: imul rsi, r13
    rsi = v3932;

    // 0x180595ae5: imul r8, rcx
    r8 = v3971;

    // 0x180595b09: mov r10, rdi
    r10 = v2818;

    // 0x180595b19: imul r9, r11
    r9 = v4010;

    // 0x180595b2d: add rdi, r14
    rdi = t8;

    // 0x180595b41: add rax, rdi
    rax = t9;

    // 0x180595b4b: mov rdi, rax
    rdi = v4089;

    // 0x180595b4e: mov r9, qword ptr [rbp - 0x48]
    r9 = v2964;

    // 0x180595b52: sub rdi, r9
    rdi = v4108;

    // 0x180595b55: imul rdi, r13
    rdi = v4112;

    // 0x180595b59: add rdi, r9
    rdi = v4120;

    // 0x180595b69: sub rax, rdi
    rax = t10;

    // 0x180595b76: add r8, rax
    r8 = t11;

    // 0x180595b79: imul r8, rcx
    r8 = v4151;

    // 0x180595b8e: sub rax, rdi
    rax = t12;

    // 0x180595b91: add rdi, r8
    rdi = t13;

    // 0x180595b94: sub rax, r8
    rax = t14;

    // 0x180595ba1: add r8, rax
    r8 = t15;

    // 0x180595ba4: imul r8, r11
    r8 = v4209;

    // 0x180595ba8: mov r14, r11
    r14 = v3263;

    // 0x180595baf: add r8, rdi
    r8 = t16;

    // 0x180595bd0: mov rsi, rdx
    rsi = v2865;

    // 0x180595be3: imul rdi, r13
    rdi = v4284;

    // 0x180595bfe: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2977;

    // 0x180595c02: sub rsi, rdx
    rsi = t17;

    // 0x180595c12: add rax, rsi
    rax = t18;

    // 0x180595c15: mov r10, rsi
    r10 = v4321;

    // 0x180595c22: add rsi, rax
    rsi = t19;

    // 0x180595c25: imul rsi, r13
    rsi = v4350;

    // 0x180595c36: add rax, r10
    rax = t20;

    // 0x180595c39: sub rax, rsi
    rax = t21;

    // 0x180595c46: add rdi, rax
    rdi = t22;

    // 0x180595c49: mov rax, r13
    rax = v2906;

    // 0x180595c4c: imul rax, r10
    rax = v4346;

    // 0x180595c5d: add r8, r10
    r8 = t23;

    // 0x180595c60: mov r15, qword ptr [rax + rdx]
    r15 = v3577;

    // 0x180595c64: add rdx, rsi
    rdx = t24;

    // 0x180595c67: sub r8, rsi
    r8 = t25;

    // 0x180595c6a: imul rdi, rcx
    rdi = v4389;

    // 0x180595c6e: add rdx, rdi
    rdx = t26;

    // 0x180595c71: sub r8, rdi
    r8 = t27;

    // 0x180595c7e: mov r10, r9
    r10 = v4110;

    // 0x180595c81: xor r9, rax
    r9 = v4458;

    // 0x180595c88: mov rcx, r9
    rcx = v4469;

    // 0x180595c8f: mov rdi, r9
    rdi = v4469;

    // 0x180595ca3: add rsi, r8
    rsi = t28;

    // 0x180595cb7: mov r8, r10
    r8 = v4460;

    // 0x180595cba: mov r9, r10
    r9 = v4460;

    // 0x180595cbd: xor r8, rax
    r8 = v4519;

    // 0x180595cc4: mov rcx, r8
    rcx = v4532;

    // 0x180595ccb: mov r10, r8
    r10 = v4532;

    // 0x180595cd2: shr r10, cl
    r10 = v4547;

    // 0x180595ce9: mov rbx, r9
    rbx = v4523;

    // 0x180595cec: mov r11, r9
    r11 = v4523;

    // 0x180595cef: xor rbx, rax
    rbx = v4579;

    // 0x180595cf6: mov rcx, rbx
    rcx = v4592;

    // 0x180595cfd: mov r9, rbx
    r9 = v4592;

    // 0x180595d28: mov rdi, r11
    rdi = v4583;

    // 0x180595d2b: xor rdi, rax
    rdi = v4649;

    // 0x180595d32: mov rcx, rdi
    rcx = v4660;

    // 0x180595d39: mov rbx, rdi
    rbx = v4660;

    // 0x180595d67: imul rsi, r14
    rsi = v4500;

    // 0x180595d7e: mov r9, r11
    r9 = v4583;

    // 0x180595d81: xor r9, rax
    r9 = v4745;

    // 0x180595d88: mov rcx, r9
    rcx = v4756;

    // 0x180595d8f: mov rbx, r9
    rbx = v4756;

    // 0x180595dba: mov r11, rax
    r11 = v4817;

    // 0x180595dce: mov rbx, r15
    rbx = v4420;

    // 0x180595dd1: mov rax, r15
    rax = v4420;

    // 0x180595ddb: mov rcx, rax
    rcx = v4850;

    // 0x180595de2: mov r14, rax
    r14 = v4850;

    // 0x180595df9: mov r9, r15
    r9 = v4420;

    // 0x180595e03: mov rcx, r9
    rcx = v4897;

    // 0x180595e0a: mov r10, r9
    r10 = v4897;

    // 0x180595e33: sub r15, r8
    r15 = v4954;

    // 0x180595e40: imul r15, rax
    r15 = v4956;

    // 0x180595e6f: mov rdi, rbx
    rdi = v4839;

    // 0x180595e79: mov rcx, rdi
    rcx = v5029;

    // 0x180595e80: mov r9, rdi
    r9 = v5029;

    // 0x180595eb6: mov rdi, rbx
    rdi = v4839;

    // 0x180595ec0: mov rcx, rdi
    rcx = v5115;

    // 0x180595ec7: mov r9, rdi
    r9 = v5115;

    // 0x180595f00: mov rdx, rbx
    rdx = v4839;

    // 0x180595f0a: mov rcx, rdx
    rcx = v5203;

    // 0x180595f11: mov rsi, rdx
    rsi = v5203;

    // 0x180595f2c: add r15, r8
    r15 = v4977;

    // 0x180595f2f: mov rax, rsi
    rax = v5243;

    // 0x180595f55: add r11, r15
    r11 = v5261;

    // 0x180595f62: mov rsi, rbx
    rsi = v4839;

    // 0x180595f6c: mov rcx, rsi
    rcx = v5339;

    // 0x180595f73: mov rax, rsi
    rax = v5339;

    // 0x180595f87: mov r10, rbx
    r10 = v4839;

    // 0x180595f8a: mov rdi, rbx
    rdi = v4839;

    // 0x180595f94: mov rcx, r10
    rcx = v5381;

    // 0x180595f9b: mov rbx, r10
    rbx = v5381;

    // 0x180595fc3: mov r10, rcx
    r10 = v5441;

    // 0x180595fd4: mov rsi, rdi
    rsi = v5372;

    // 0x180595fde: mov rcx, rsi
    rcx = v5472;

    // 0x180595fe5: mov r8, rsi
    r8 = v5472;

    // 0x180596016: mov r14, r12
    r14 = v2863;

    // 0x18059601d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3094;

    // 0x180596038: imul r15, rcx
    r15 = v5578;

    // 0x18059603c: mov rcx, r10
    rcx = v5448;

    // 0x180596052: mov rbx, rdi
    rbx = v5372;

    // 0x18059605c: mov r8, rdi
    r8 = v5372;

    // 0x180596066: mov rcx, r8
    rcx = v5645;

    // 0x18059606d: mov r10, r8
    r10 = v5645;

    // 0x180596097: mov rdi, rcx
    rdi = v5719;

    // 0x1805960a4: mov r8, rbx
    r8 = v5623;

    // 0x1805960ae: mov rcx, r8
    rcx = v5734;

    // 0x1805960b5: mov r10, r8
    r10 = v5734;

    // 0x1805960d9: mov rax, r10
    rax = v5794;

    // 0x1805960ec: mov r8, r9
    r8 = v5179;

    // 0x1805960ef: xor r8, rdx
    r8 = v5830;

    // 0x1805960f6: mov rcx, r8
    rcx = v5841;

    // 0x1805960fd: mov r13, r8
    r13 = v5841;

    // 0x180596125: mov rdx, r9
    rdx = v5179;

    // 0x180596128: xor rdx, rax
    rdx = v5891;

    // 0x18059612f: mov rcx, rdx
    rcx = v5902;

    // 0x180596136: mov rbx, rdx
    rbx = v5902;

    // 0x180596161: mov rdx, r9
    rdx = v5179;

    // 0x180596164: xor rdx, rax
    rdx = v5958;

    // 0x18059616b: mov rcx, rdx
    rcx = v5969;

    // 0x180596172: mov rbx, rdx
    rbx = v5969;

    // 0x180596197: mov r12, qword ptr [rbp - 0x28]
    r12 = v3263;

    // 0x1805961a1: lea rax, [r15 + rsi]
    rax = v5599;

    // 0x1805961b9: imul rdx, r14
    rdx = v6052;

    // 0x1805961cd: mov r10, r9
    r10 = v5179;

    // 0x1805961d0: xor r10, r8
    r10 = v6075;

    // 0x1805961d7: mov rcx, r10
    rcx = v6086;

    // 0x1805961de: mov rdi, r10
    rdi = v6086;

    // 0x180596213: mov r8, r9
    r8 = v5179;

    // 0x180596216: xor r8, rdi
    r8 = v6159;

    // 0x18059621d: mov rcx, r8
    rcx = v6170;

    // 0x180596224: mov r10, r8
    r10 = v6170;

    // 0x18059623e: mov rcx, r10
    rcx = v6219;

    // 0x180596247: sub rcx, rsi
    rcx = v6236;

    // 0x180596272: add rcx, rsi
    rcx = v6288;

    // 0x180596275: mov rbx, rcx
    rbx = v6300;

    // 0x18059627c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2908;

    // 0x180596283: sub r9, rcx
    r9 = t29;

    // 0x180596286: mov rax, r9
    rax = v6323;

    // 0x180596289: mov r11, qword ptr [rbp - 0x98]
    r11 = v4964;

    // 0x180596290: imul rax, r11
    rax = v6331;

    // 0x180596294: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x180596298: sub rsi, rcx
    rsi = t30;

    // 0x18059629b: lea rdx, [rax + rcx]
    rdx = t31;

    // 0x18059629f: sub rsi, rax
    rsi = t32;

    // 0x1805962a2: sub r9, rax
    r9 = t33;

    // 0x1805962a5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5298;

    // 0x1805962ac: mov rax, rcx
    rax = v6367;

    // 0x1805962b3: add rdx, rax
    rdx = v6349;

    // 0x1805962b6: sub r9, rax
    r9 = v6359;

    // 0x1805962b9: sub rsi, rax
    rsi = v6351;

    // 0x1805962bc: mov r15, qword ptr [rbp - 0x18]
    r15 = v5765;

    // 0x1805962c0: or r15, qword ptr [rbp - 0x20]
    r15 = v5586;

    // 0x1805962c4: mov rax, r15
    rax = v6401;

    // 0x1805962d2: imul r9, rax
    r9 = v6383;

    // 0x1805962d6: add rdx, r9
    rdx = t34;

    // 0x1805962d9: sub rsi, r9
    rsi = t35;

    // 0x1805962e0: add rsi, rdx
    rsi = v6443;

    // 0x1805962e3: mov rax, qword ptr [rbp - 0x70]
    rax = v5701;

    // 0x1805962eb: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2820;

    // 0x1805962f2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2951;

    // 0x1805962f9: sub rdi, r8
    rdi = t36;

    // 0x180596300: mov dl, byte ptr [rbp - 0x10]
    rdx = t37;

    // 0x180596306: mov r9b, byte ptr [rbp - 2]
    r9 = t38;

    // 0x18059630a: or dl, r9b
    rdx = t37;

    // 0x180596311: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x180596340: add rsi, r8
    rsi = v6482;

    // 0x180596347: mov r9, rax
    r9 = v6519;

    // 0x18059634a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3850;

    // 0x180596351: mov rax, qword ptr [rbp - 0xb8]
    rax = v4306;

    // 0x180596358: sub rsi, rax
    rsi = v6625;

    // 0x18059635b: imul rsi, r11
    rsi = v6629;

    // 0x18059635f: add rsi, rax
    rsi = v6637;

    // 0x180596362: mov r8, qword ptr [rbp - 0x108]
    r8 = v2833;

    // 0x180596369: sub r8, rsi
    r8 = t39;

    // 0x18059636c: mov rdx, rcx
    rdx = v6367;

    // 0x18059636f: mov r13, rcx
    r13 = v6367;

    // 0x180596376: mov rax, qword ptr [rbp - 0xd0]
    rax = v3752;

    // 0x180596380: mov rdi, rsi
    rdi = v6641;

    // 0x180596383: sub rax, rdx
    rax = v6669;

    // 0x180596393: imul rsi, r15
    rsi = v6689;

    // 0x180596397: mov rax, qword ptr [rbp - 0xc8]
    rax = v3803;

    // 0x18059639e: sub rax, rdi
    rax = t40;

    // 0x1805963a1: sub rax, rdx
    rax = v6703;

    // 0x1805963a4: add rdx, rsi
    rdx = v6697;

    // 0x1805963a7: sub rax, rsi
    rax = t41;

    // 0x1805963b4: add rsi, rax
    rsi = t42;

    // 0x1805963ba: sub r8, rdx
    r8 = t43;

    // 0x1805963bd: imul rsi, r14
    rsi = v6737;

    // 0x1805963c1: add rdi, rsi
    rdi = t44;

    // 0x1805963c4: sub r8, rsi
    r8 = t45;

    // 0x1805963cb: add r8, rdi
    r8 = v6765;

    // 0x1805963e3: mov rax, qword ptr [rbp - 0x88]
    rax = v5372;

    // 0x1805963fa: mov r9, rax
    r9 = v6825;

    // 0x1805963fd: imul r9, r11
    r9 = v6833;

    // 0x180596401: mov r8, r11
    r8 = v6333;

    // 0x180596404: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2925;

    // 0x18059640b: sub rbx, rdx
    rbx = t46;

    // 0x18059640e: sub rbx, r9
    rbx = t47;

    // 0x180596411: add rbx, rsi
    rbx = t48;

    // 0x18059641e: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4817;

    // 0x180596433: add rdi, r14
    rdi = v6875;

    // 0x180596436: imul rdi, r8
    rdi = v6877;

    // 0x180596446: mov r8, r13
    r8 = v6661;

    // 0x180596449: or rsi, r13
    rsi = v6661;

    // 0x180596467: sub rax, r8
    rax = v6942;

    // 0x180596472: sub rbx, r8
    rbx = v6859;

    // 0x180596475: add r9, r8
    r9 = v6962;

    // 0x180596478: sub rbx, rax
    rbx = v6970;

    // 0x18059647b: add r9, rax
    r9 = v6978;

    // 0x18059648f: add rcx, rbx
    rcx = v7004;

    // 0x180596492: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2673;

    // 0x18059649d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4068;

    // 0x1805964a4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2964;

    // 0x1805964a8: sub rdx, r9
    rdx = t49;

    // 0x1805964b5: add rcx, rdx
    rcx = t50;

    // 0x1805964bc: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3469;

    // 0x1805964c3: sub rdx, r9
    rdx = t51;

    // 0x1805964c6: sub rdx, rsi
    rdx = v7065;

    // 0x1805964c9: mov r8, rdx
    r8 = v7073;

    // 0x1805964d6: add rdx, r8
    rdx = t52;

    // 0x1805964d9: imul rdx, r15
    rdx = v7085;

    // 0x1805964dd: mov rax, qword ptr [rbp - 0x110]
    rax = v3511;

    // 0x1805964e4: sub rax, r9
    rax = t53;

    // 0x1805964e7: sub rax, rsi
    rax = v7099;

    // 0x1805964ea: sub rax, rdx
    rax = t54;

    // 0x1805964ed: mov r8, rax
    r8 = v7115;

    // 0x1805964fa: add rax, r8
    rax = t55;

    // 0x1805964fd: sub rcx, rsi
    rcx = v7051;

    // 0x180596500: add rsi, qword ptr [rbp - 0xe0]
    rsi = v4089;

    // 0x180596507: sub rcx, rdx
    rcx = t56;

    // 0x18059650a: add rsi, rdx
    rsi = t57;

    // 0x18059650d: mov r8, qword ptr [rbp - 0x60]
    r8 = v6060;

    // 0x180596511: imul rax, r8
    rax = v7127;

    // 0x180596515: sub rcx, rax
    rcx = t58;

    // 0x180596518: add rsi, rax
    rsi = t59;

    // 0x18059651f: add rsi, rcx
    rsi = v7181;

    // 0x180596529: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5243;

    // 0x180596530: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5794;

    // 0x180596547: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5765;

    // 0x180596552: sub r10, rax
    r10 = v7240;

    // 0x180596566: add rdx, rax
    rdx = v7266;

    // 0x18059657a: add rax, rcx
    rax = v7284;

    // 0x180596592: sub r14, r13
    r14 = v6916;

    // 0x1805965a2: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7331;

    // 0x1805965bb: sub r14, rdx
    r14 = v7343;

    // 0x1805965cb: imul rsi, r8
    rsi = v7375;

    // 0x1805965e3: add rax, qword ptr [rbp - 0xe8]
    rax = v2818;

    // 0x1805965ed: add rax, r13
    rax = v7417;

    // 0x1805965f3: add rax, rdx
    rax = v7433;

    // 0x1805965f9: add rax, r8
    rax = v7449;

    // 0x18059660d: mov r12, rbx
    r12 = v7024;

    // 0x180596617: pop rbp
    rbp = v2057;

    // 0x18039f492: mov rsp, r12
    rsp = v7483;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6463;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6604;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6785;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7016;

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
    rax = v7193;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7527;

    // 0x18014a178: mov rax, rcx
    rax = v7525;

    // 0x18014a185: mov rsi, rcx
    rsi = v7525;

    // 0x18014a188: imul rsi, r11
    rsi = t60;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7633;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t61;

    // 0x18014a193: mov rcx, rsi
    rcx = v7633;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t62;

    // 0x18014a19a: shr rdx, cl
    rdx = t63;

    // 0x18014a19d: xor rdx, rsi
    rdx = t64;

    // 0x18014a1a0: imul rdx, r11
    rdx = t65;

    // 0x18014a1a4: xor rdx, rax
    rdx = t66;

    // 0x18014a1b1: imul rax, rdx
    rax = t67;

    // 0x18014a1bf: xor rcx, rax
    rcx = t68;

    // 0x18014a1d1: imul rdx, rax
    rdx = t69;

    // 0x18014a1df: xor rsi, rdx
    rsi = t70;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7688;

    // 0x18014a1ea: mov rax, r11
    rax = v7718;

    // 0x18014a1ed: mul r10
    rax = t71;
    rdx = t72;

    // 0x18014a1f0: div r8
    rax = t73;
    rdx = t74;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee7f = t82;
    *(uint8_t*)0x7fff001fee7e = t83;
    *(uint8_t*)0x7fff001fee7d = t84;
    *(uint8_t*)0x7fff001fee7c = t85;
    *(uint8_t*)0x7fff001fee7b = t86;
    *(uint8_t*)0x7fff001fee7a = t87;
    *(uint8_t*)0x7fff001fee79 = t88;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t89;
    *(uint8_t*)0x7fff001fee26 = t90;
    *(uint8_t*)0x7fff001fee25 = t91;
    *(uint8_t*)0x7fff001fee24 = t92;
    *(uint8_t*)0x7fff001fee23 = t93;
    *(uint8_t*)0x7fff001fee22 = t94;
    *(uint8_t*)0x7fff001fee21 = t95;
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
    *(uint8_t*)0x7fff001feebf = t96;
    *(uint8_t*)0x7fff001feebe = t97;
    *(uint8_t*)0x7fff001feebd = t98;
    *(uint8_t*)0x7fff001feebc = t99;
    *(uint8_t*)0x7fff001feebb = t100;
    *(uint8_t*)0x7fff001feeba = t101;
    *(uint8_t*)0x7fff001feeb9 = t102;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t103;
    *(uint8_t*)0x7fff001feec6 = t104;
    *(uint8_t*)0x7fff001feec5 = t105;
    *(uint8_t*)0x7fff001feec4 = t106;
    *(uint8_t*)0x7fff001feec3 = t107;
    *(uint8_t*)0x7fff001feec2 = t108;
    *(uint8_t*)0x7fff001feec1 = t109;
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
    *(uint8_t*)0x7fff001feee7 = t110;
    *(uint8_t*)0x7fff001feee6 = t111;
    *(uint8_t*)0x7fff001feee5 = t112;
    *(uint8_t*)0x7fff001feee4 = t113;
    *(uint8_t*)0x7fff001feee3 = t114;
    *(uint8_t*)0x7fff001feee2 = t115;
    *(uint8_t*)0x7fff001feee1 = t116;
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
    *(uint8_t*)0x7fff001feeff = t117;
    *(uint8_t*)0x7fff001feefe = t118;
    *(uint8_t*)0x7fff001feefd = t119;
    *(uint8_t*)0x7fff001feefc = t120;
    *(uint8_t*)0x7fff001feefb = t121;
    *(uint8_t*)0x7fff001feefa = t122;
    *(uint8_t*)0x7fff001feef9 = t123;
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
    *(uint8_t*)0x7fff001fef0f = t124;
    *(uint8_t*)0x7fff001fef0e = t125;
    *(uint8_t*)0x7fff001fef0d = t126;
    *(uint8_t*)0x7fff001fef0c = t127;
    *(uint8_t*)0x7fff001fef0b = t128;
    *(uint8_t*)0x7fff001fef0a = t129;
    *(uint8_t*)0x7fff001fef09 = t130;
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
    *(uint8_t*)0x7fff001fef37 = t131;
    *(uint8_t*)0x7fff001fef36 = t132;
    *(uint8_t*)0x7fff001fef35 = t133;
    *(uint8_t*)0x7fff001fef34 = t134;
    *(uint8_t*)0x7fff001fef33 = t135;
    *(uint8_t*)0x7fff001fef32 = t136;
    *(uint8_t*)0x7fff001fef31 = t137;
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
    *(uint8_t*)0x7fff001fef67 = t138;
    *(uint8_t*)0x7fff001fef66 = t139;
    *(uint8_t*)0x7fff001fef65 = t140;
    *(uint8_t*)0x7fff001fef64 = t141;
    *(uint8_t*)0x7fff001fef63 = t142;
    *(uint8_t*)0x7fff001fef62 = t143;
    *(uint8_t*)0x7fff001fef61 = t144;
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
    *(uint8_t*)0x7fff001fef7f = t145;
    *(uint8_t*)0x7fff001fef7e = t146;
    *(uint8_t*)0x7fff001fef7d = t147;
    *(uint8_t*)0x7fff001fef7c = t148;
    *(uint8_t*)0x7fff001fef7b = t149;
    *(uint8_t*)0x7fff001fef7a = t150;
    *(uint8_t*)0x7fff001fef79 = t151;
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
    *(uint8_t*)0x7fff001fefbf = t152;
    *(uint8_t*)0x7fff001fefbe = t153;
    *(uint8_t*)0x7fff001fefbd = t154;
    *(uint8_t*)0x7fff001fefbc = t155;
    *(uint8_t*)0x7fff001fefbb = t156;
    *(uint8_t*)0x7fff001fefba = t157;
    *(uint8_t*)0x7fff001fefb9 = t158;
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

    // 0x1803f1c4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800754e8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800754f9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805956d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805956e0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x33;
    *(uint8_t*)0x7fff001fedde = 0x90;
    *(uint8_t*)0x7fff001feddd = 0x1f;
    *(uint8_t*)0x7fff001feddc = 0x66;
    *(uint8_t*)0x7fff001feddb = 0x75;
    *(uint8_t*)0x7fff001fedda = 0x11;
    *(uint8_t*)0x7fff001fedd9 = 0x7b;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1805956e9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t159;
    *(uint8_t*)0x7fff001fee06 = t160;
    *(uint8_t*)0x7fff001fee05 = t161;
    *(uint8_t*)0x7fff001fee04 = t162;
    *(uint8_t*)0x7fff001fee03 = t163;
    *(uint8_t*)0x7fff001fee02 = t164;
    *(uint8_t*)0x7fff001fee01 = t165;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1805956f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t166;
    *(uint8_t*)0x7fff001fed36 = t167;
    *(uint8_t*)0x7fff001fed35 = t168;
    *(uint8_t*)0x7fff001fed34 = t169;
    *(uint8_t*)0x7fff001fed33 = t170;
    *(uint8_t*)0x7fff001fed32 = t171;
    *(uint8_t*)0x7fff001fed31 = t172;
    *(uint64_t*)0x7fff001fed30 = v2820;

    // 0x180595706: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t173;
    *(uint8_t*)0x7fff001fed2e = t174;
    *(uint8_t*)0x7fff001fed2d = t175;
    *(uint8_t*)0x7fff001fed2c = t176;
    *(uint8_t*)0x7fff001fed2b = t177;
    *(uint8_t*)0x7fff001fed2a = t178;
    *(uint8_t*)0x7fff001fed29 = t179;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x180595720: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180595740: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6c3019374834674b;

    // 0x180595743: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180595754: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6c3019374834674c;

    // 0x180595762: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t180;
    *(uint8_t*)0x7fff001fed46 = t181;
    *(uint8_t*)0x7fff001fed45 = t182;
    *(uint8_t*)0x7fff001fed44 = t183;
    *(uint8_t*)0x7fff001fed43 = t184;
    *(uint8_t*)0x7fff001fed42 = t185;
    *(uint8_t*)0x7fff001fed41 = t186;
    *(uint64_t*)0x7fff001fed40 = v2908;

    // 0x180595774: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t187;
    *(uint8_t*)0x7fff001fed16 = t188;
    *(uint8_t*)0x7fff001fed15 = t189;
    *(uint8_t*)0x7fff001fed14 = t190;
    *(uint8_t*)0x7fff001fed13 = t191;
    *(uint8_t*)0x7fff001fed12 = t192;
    *(uint8_t*)0x7fff001fed11 = t193;
    *(uint64_t*)0x7fff001fed10 = v2925;

    // 0x180595782: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
    *(uint64_t*)0x7fff001fee20 = v2938;

    // 0x18059578d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t201;
    *(uint8_t*)0x7fff001fed3e = t202;
    *(uint8_t*)0x7fff001fed3d = t203;
    *(uint8_t*)0x7fff001fed3c = t204;
    *(uint8_t*)0x7fff001fed3b = t205;
    *(uint8_t*)0x7fff001fed3a = t206;
    *(uint8_t*)0x7fff001fed39 = t207;
    *(uint64_t*)0x7fff001fed38 = v2951;

    // 0x18059579b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2964;

    // 0x1805957a6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t208;
    *(uint8_t*)0x7fff001fee16 = t209;
    *(uint8_t*)0x7fff001fee15 = t210;
    *(uint8_t*)0x7fff001fee14 = t211;
    *(uint8_t*)0x7fff001fee13 = t212;
    *(uint8_t*)0x7fff001fee12 = t213;
    *(uint8_t*)0x7fff001fee11 = t214;
    *(uint64_t*)0x7fff001fee10 = v2977;

    // 0x1805957c6: cmp rbx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805957e9: cmp r12, r8
    *(bytes<0>*)<sym> = 0x5defd193426483b1;

    // 0x1805957ec: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805957fc: cmp r12, r8
    *(bytes<0>*)<sym> = 0x5defd193426483b2;

    // 0x180595822: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18059583a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180595866: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3a8413fdc1faa6eb;

    // 0x180595869: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18059587a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3a8413fdc1faa6ec;

    // 0x180595892: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180595917: mov qword ptr [r8 + r9], rax
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x7;
    *(uint64_t*)0x18 = v3435;

    // 0x180595935: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x26;
    *(uint8_t*)0x7fff001fed1e = 0xf1;
    *(uint8_t*)0x7fff001fed1d = 0x76;
    *(uint8_t*)0x7fff001fed1c = 0x6d;
    *(uint8_t*)0x7fff001fed1b = 0x4d;
    *(uint8_t*)0x7fff001fed1a = 0x32;
    *(uint8_t*)0x7fff001fed19 = 0xfb;
    *(uint64_t*)0x7fff001fed18 = v3469;

    // 0x18059595d: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x33;
    *(uint8_t*)0x7fff001fed26 = 0x2a;
    *(uint8_t*)0x7fff001fed25 = 0xe6;
    *(uint8_t*)0x7fff001fed24 = 0x55;
    *(uint8_t*)0x7fff001fed23 = 0x72;
    *(uint8_t*)0x7fff001fed22 = 0xbe;
    *(uint8_t*)0x7fff001fed21 = 0x3;
    *(uint64_t*)0x7fff001fed20 = v3511;

    // 0x180595995: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7 = 0x43;
    *(uint8_t*)0x6 = 0x6;
    *(uint8_t*)0x5 = 0x50;
    *(uint8_t*)0x4 = 0x15;
    *(uint8_t*)0x3 = 0xe7;
    *(uint8_t*)0x2 = 0x5e;
    *(uint8_t*)0x1 = 0x13;
    *(uint64_t*)0x0 = v3577;

    // 0x180595a28: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x58;
    *(uint8_t*)0x7fff001fed66 = 0xab;
    *(uint8_t*)0x7fff001fed65 = 0xf1;
    *(uint8_t*)0x7fff001fed64 = 0xe;
    *(uint8_t*)0x7fff001fed63 = 0xa5;
    *(uint8_t*)0x7fff001fed62 = 0xd9;
    *(uint8_t*)0x7fff001fed61 = 0x7e;
    *(uint64_t*)0x7fff001fed60 = v3752;

    // 0x180595a57: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t215;
    *(uint8_t*)0x7fff001fed6e = t216;
    *(uint8_t*)0x7fff001fed6d = t217;
    *(uint8_t*)0x7fff001fed6c = t218;
    *(uint8_t*)0x7fff001fed6b = t219;
    *(uint8_t*)0x7fff001fed6a = t220;
    *(uint8_t*)0x7fff001fed69 = t221;
    *(uint64_t*)0x7fff001fed68 = v3803;

    // 0x180595a7e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x28;
    *(uint8_t*)0x7fff001fed76 = 0xb9;
    *(uint8_t*)0x7fff001fed75 = 0xf8;
    *(uint8_t*)0x7fff001fed74 = 0x22;
    *(uint8_t*)0x7fff001fed73 = 0x89;
    *(uint8_t*)0x7fff001fed72 = 0x24;
    *(uint8_t*)0x7fff001fed71 = 0x61;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x180595a93: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x180320d2f = t222;
    *(uint8_t*)0x180320d2e = t223;
    *(uint8_t*)0x180320d2d = t224;
    *(uint8_t*)0x180320d2c = t225;
    *(uint8_t*)0x180320d2b = t226;
    *(uint8_t*)0x180320d2a = t227;
    *(uint8_t*)0x180320d29 = t228;
    *(uint64_t*)0x180320d28 = v3881;

    // 0x180595b0c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x180595b30: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t229;
    *(uint8_t*)0x7fff001fed5e = t230;
    *(uint8_t*)0x7fff001fed5d = t231;
    *(uint8_t*)0x7fff001fed5c = t232;
    *(uint8_t*)0x7fff001fed5b = t233;
    *(uint8_t*)0x7fff001fed5a = t234;
    *(uint8_t*)0x7fff001fed59 = t235;
    *(uint64_t*)0x7fff001fed58 = v4068;

    // 0x180595b44: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t236;
    *(uint8_t*)0x7fff001fed56 = t237;
    *(uint8_t*)0x7fff001fed55 = t238;
    *(uint8_t*)0x7fff001fed54 = t239;
    *(uint8_t*)0x7fff001fed53 = t240;
    *(uint8_t*)0x7fff001fed52 = t241;
    *(uint8_t*)0x7fff001fed51 = t242;
    *(uint64_t*)0x7fff001fed50 = v4089;

    // 0x180595b7d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x180595bab: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3263;

    // 0x180595bbc: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x180320d37 = t243;
    *(uint8_t*)0x180320d36 = t244;
    *(uint8_t*)0x180320d35 = t245;
    *(uint8_t*)0x180320d34 = t246;
    *(uint8_t*)0x180320d33 = t247;
    *(uint8_t*)0x180320d32 = t248;
    *(uint8_t*)0x180320d31 = t249;
    *(uint64_t*)0x180320d30 = v4234;

    // 0x180595bf7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4306;

    // 0x180595dad: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5a95ce4871a056da;

    // 0x180595dbd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x180595e39: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4964;

    // 0x180595e51: cmp r10, rax
    *(bytes<0>*)<sym> = 0x45aa1ce4585fab34;

    // 0x180595e62: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180595ea0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8272c360fcafbfdf;

    // 0x180595ea9: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180595ee7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e4ff2c65be2a7f6;

    // 0x180595ef3: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x180595f25: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xda;
    *(uint8_t*)0x7fff001fed8e = 0xfe;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xf9;
    *(uint8_t*)0x7fff001fed8b = 0xa9;
    *(uint8_t*)0x7fff001fed8a = 0x92;
    *(uint8_t*)0x7fff001fed89 = 0xc7;
    *(uint64_t*)0x7fff001fed88 = v5243;

    // 0x180595f4a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5298;

    // 0x180595fc6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xfc;
    *(uint8_t*)0x7fff001fedb6 = 0x35;
    *(uint8_t*)0x7fff001fedb5 = 0x17;
    *(uint8_t*)0x7fff001fedb4 = 0xdd;
    *(uint8_t*)0x7fff001fedb3 = 0x4;
    *(uint8_t*)0x7fff001fedb2 = 0x6a;
    *(uint8_t*)0x7fff001fedb1 = 0xbb;
    *(uint64_t*)0x7fff001fedb0 = v5441;

    // 0x180596006: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x14;
    *(uint8_t*)0x7fff001fedbe = 0xb9;
    *(uint8_t*)0x7fff001fedbd = 0xf9;
    *(uint8_t*)0x7fff001fedbc = 0xfe;
    *(uint8_t*)0x7fff001fedbb = 0xa3;
    *(uint8_t*)0x7fff001fedba = 0xb0;
    *(uint8_t*)0x7fff001fedb9 = 0x8e;
    *(uint64_t*)0x7fff001fedb8 = v5521;

    // 0x180596019: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0xec;
    *(uint8_t*)0x7fff001fedce = 0x65;
    *(uint8_t*)0x7fff001fedcd = 0x3f;
    *(uint8_t*)0x7fff001fedcc = 0x3e;
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0x29;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v2863;

    // 0x180596034: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5586;

    // 0x180596055: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x43;
    *(uint8_t*)0x7fff001fedae = 0x6;
    *(uint8_t*)0x7fff001fedad = 0x50;
    *(uint8_t*)0x7fff001fedac = 0x15;
    *(uint8_t*)0x7fff001fedab = 0xe7;
    *(uint8_t*)0x7fff001fedaa = 0x5e;
    *(uint8_t*)0x7fff001feda9 = 0x13;
    *(uint64_t*)0x7fff001feda8 = v5372;

    // 0x180596090: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x56;
    *(uint8_t*)0x7fff001fedc6 = 0x54;
    *(uint8_t*)0x7fff001fedc5 = 0x72;
    *(uint8_t*)0x7fff001fedc4 = 0x7;
    *(uint8_t*)0x7fff001fedc3 = 0x6f;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x9a;
    *(uint64_t*)0x7fff001fedc0 = v5701;

    // 0x1805960c4: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5765;

    // 0x1805960d2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x78;
    *(uint8_t*)0x7fff001fed94 = 0x13;
    *(uint8_t*)0x7fff001fed93 = 0x8a;
    *(uint8_t*)0x7fff001fed92 = 0xe4;
    *(uint8_t*)0x7fff001fed91 = 0x7f;
    *(uint64_t*)0x7fff001fed90 = v5794;

    // 0x180596202: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3aff09845170fd54;

    // 0x180596278: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xee;
    *(uint8_t*)0x7fff001fee0e = 0x69;
    *(uint8_t*)0x7fff001fee0d = 0x69;
    *(uint8_t*)0x7fff001fee0c = 0xde;
    *(uint8_t*)0x7fff001fee0b = 0x2;
    *(uint8_t*)0x7fff001fee0a = 0xe9;
    *(uint8_t*)0x7fff001fee09 = 0x70;
    *(uint64_t*)0x7fff001fee08 = v6300;

    // 0x1805962c7: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6060;

    // 0x1805962ce: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6421;

    // 0x180596315: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0xee;
    *(uint8_t*)0x7fff001fee46 = 0x69;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0xde;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xe9;
    *(uint8_t*)0x7fff001fee41 = 0x70;
    *(uint64_t*)0x7fff001fee40 = v6308;

    // 0x180596318: mov qword ptr [rax + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t250;
    *(uint8_t*)0x7fff001fee7e = t251;
    *(uint8_t*)0x7fff001fee7d = t252;
    *(uint8_t*)0x7fff001fee7c = t253;
    *(uint8_t*)0x7fff001fee7b = t254;
    *(uint8_t*)0x7fff001fee7a = t255;
    *(uint8_t*)0x7fff001fee79 = t256;
    *(uint64_t*)0x7fff001fee78 = v6463;

    // 0x180596343: mov qword ptr [rax + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t257;
    *(uint8_t*)0x7fff001feebe = t258;
    *(uint8_t*)0x7fff001feebd = t259;
    *(uint8_t*)0x7fff001feebc = t260;
    *(uint8_t*)0x7fff001feebb = t261;
    *(uint8_t*)0x7fff001feeba = t262;
    *(uint8_t*)0x7fff001feeb9 = t263;
    *(uint64_t*)0x7fff001feeb8 = v6604;

    // 0x1805963ce: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t264;
    *(uint8_t*)0x7fff001feec6 = t265;
    *(uint8_t*)0x7fff001feec5 = t266;
    *(uint8_t*)0x7fff001feec4 = t267;
    *(uint8_t*)0x7fff001feec3 = t268;
    *(uint8_t*)0x7fff001feec2 = t269;
    *(uint8_t*)0x7fff001feec1 = t270;
    *(uint64_t*)0x7fff001feec0 = v6785;

    // 0x180596496: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x43;
    *(uint8_t*)0x7fff001fef0e = 0x6;
    *(uint8_t*)0x7fff001fef0d = 0x50;
    *(uint8_t*)0x7fff001fef0c = 0x15;
    *(uint8_t*)0x7fff001fef0b = 0xe7;
    *(uint8_t*)0x7fff001fef0a = 0x5e;
    *(uint8_t*)0x7fff001fef09 = 0x13;
    *(uint64_t*)0x7fff001fef08 = v7016;

    // 0x180596522: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
    *(uint64_t*)0x7fff001fefb0 = v7193;

    // 0x18059657d: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xdf;
    *(uint8_t*)0x7fff001fefde = 0x75;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0x20;
    *(uint8_t*)0x7fff001fefdb = 0xa4;
    *(uint8_t*)0x7fff001fefda = 0xca;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v7296;

    // 0x18039f495: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x18039f49a;

    // 0x18039f4a2: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x18039f4a7;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t278;
    *(uint8_t*)0x7fff001feff6 = t279;
    *(uint8_t*)0x7fff001feff5 = t280;
    *(uint8_t*)0x7fff001feff4 = t281;
    *(uint8_t*)0x7fff001feff3 = t282;
    *(uint8_t*)0x7fff001feff2 = t283;
    *(uint8_t*)0x7fff001feff1 = t284;
    *(uint64_t*)0x7fff001feff0 = v7553;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t285;
    *(uint8_t*)0x7fff001fefee = t286;
    *(uint8_t*)0x7fff001fefed = t287;
    *(uint8_t*)0x7fff001fefec = t288;
    *(uint8_t*)0x7fff001fefeb = t289;
    *(uint8_t*)0x7fff001fefea = t290;
    *(uint8_t*)0x7fff001fefe9 = t291;
    *(uint64_t*)0x7fff001fefe8 = v7511;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t292;
    *(uint8_t*)0x7fff001fefe6 = t293;
    *(uint8_t*)0x7fff001fefe5 = t294;
    *(uint8_t*)0x7fff001fefe4 = t295;
    *(uint8_t*)0x7fff001fefe3 = t296;
    *(uint8_t*)0x7fff001fefe2 = t297;
    *(uint8_t*)0x7fff001fefe1 = t298;
    *(uint64_t*)0x7fff001fefe0 = v7545;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7539;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t299;
```
