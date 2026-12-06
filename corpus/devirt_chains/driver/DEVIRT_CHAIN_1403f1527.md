# Devirtualized pseudocode — chain driver_1403f1527

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f1527` |
| seed | `0x1999675462a77b5f` |
| insns_emulated | `4000` |
| expected_insns | `1182` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaa5877d0286f54bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1156 |
| raw mem_writes | 6633 |
| stmts after lifting | 7789 |
| constant-only writes before fold | 7141 |
| constant-only writes after fold  | 7141 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6410 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xaa5877d0286f3f8e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xaa5877d0286f54be
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2855)
    t2 = (v2857 + v2848)
    t3 = (v2873 + v2865)
    t4 = (v3280 - v3232)
    t5 = (v3232 + v2855)
    t6 = (v3551 - v3465)
    t7 = (v3553 - v3493)
    t8 = (v5614 ^ v5610)
    t9 = (v5616 * v5610)
   t10 = (v5627 >> 0x3c)
   t11 = (v5636 >> 0x1c)
   t12 = zext<?>(v5647)
   t13 = (v5640 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t14 = (v5650 ^ v5623)
   t15 = (v5684 * v5610)
   t16 = (v5697 ^ v5695)
   t17 = (v5699 * v5695)
   t18 = (v5710 >> 0x3c)
   t19 = (v5719 >> 0x1c)
   t20 = zext<?>(v5730)
   t21 = (v5723 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
   t22 = (v5733 ^ v5706)
   t23 = (v5740 * v5695)
   t24 = (v5747 ^ v5691)
   t25 = concat(0x0, ((v5766 == 0) ? 0x1 : 0x0))
   t26 = (v5776 ^ v5774)
   t27 = (v5778 * v5774)
   t28 = (v5789 >> 0x3c)
   t29 = (v5798 >> 0x1c)
   t30 = zext<?>(v5809)
   t31 = (v5802 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t32 = (v5812 ^ v5785)
   t33 = (v5819 * v5774)
   t34 = (v5826 ^ v5691)
   t35 = concat(0x0, ((v5845 == 0) ? 0x1 : 0x0))
   t36 = (v5855 ^ v5853)
   t37 = (v5857 * v5853)
   t38 = (v5868 >> 0x3c)
   t39 = (v5877 >> 0x1c)
   t40 = zext<?>(v5890)
   t41 = (v5883 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
   t42 = (v5893 ^ v5879)
   t43 = (v5917 * v5853)
   t44 = (v5924 ^ v5691)
   t45 = concat(0x0, ((v5943 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, (((v5845 == 0) ? 0x1 : 0x0) | ((v5766 == 0) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((((v5845 == 0) ? 0x1 : 0x0) | ((v5766 == 0) ? 0x1 : 0x0)) | ((v5943 == 0) ? 0x1 : 0x0)))
   t48 = zext<?>(v6124)
   t49 = (v6170 + v2831)
   t50 = (v6187 - v6177)
   t51 = (v6189 + v6197)
   t52 = (v6257 * v6185)
   t53 = (v6259 - v6177)
   t54 = (v6295 + v6197)
   t55 = (v6364 + v6356)
   t56 = (v6585 - v6583)
   t57 = concat(extract<63:8>(v6861), 0x0)
   t58 = concat(0x0, (((v5845 == 0) ? 0x1 : 0x0) | ((v5943 == 0) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((((v5845 == 0) ? 0x1 : 0x0) | ((v5943 == 0) ? 0x1 : 0x0)) | ((v5766 == 0) ? 0x1 : 0x0)))
   t60 = zext<?>(v7065)
   t61 = concat(0x0, (((v5943 == 0) ? 0x1 : 0x0) | ((v5766 == 0) ? 0x1 : 0x0)))
   t62 = concat(0x0, ((((v5943 == 0) ? 0x1 : 0x0) | ((v5766 == 0) ? 0x1 : 0x0)) | ((v5845 == 0) ? 0x1 : 0x0)))
   t63 = zext<?>(v7522)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2831)
  t149 = extract<55:48>(v2831)
  t150 = extract<47:40>(v2831)
  t151 = extract<39:32>(v2831)
  t152 = extract<31:24>(v2831)
  t153 = extract<23:16>(v2831)
  t154 = extract<15:8>(v2831)
  t155 = extract<63:56>(v3333)
  t156 = extract<55:48>(v3333)
  t157 = extract<47:40>(v3333)
  t158 = extract<39:32>(v3333)
  t159 = extract<31:24>(v3333)
  t160 = extract<23:16>(v3333)
  t161 = extract<15:8>(v3333)
  t162 = extract<63:56>(v3346)
  t163 = extract<55:48>(v3346)
  t164 = extract<47:40>(v3346)
  t165 = extract<39:32>(v3346)
  t166 = extract<31:24>(v3346)
  t167 = extract<23:16>(v3346)
  t168 = extract<15:8>(v3346)
  t169 = extract<63:56>(v3372)
  t170 = extract<55:48>(v3372)
  t171 = extract<47:40>(v3372)
  t172 = extract<39:32>(v3372)
  t173 = extract<31:24>(v3372)
  t174 = extract<23:16>(v3372)
  t175 = extract<15:8>(v3372)
  t176 = extract<63:56>(v3415)
  t177 = extract<55:48>(v3415)
  t178 = extract<47:40>(v3415)
  t179 = extract<39:32>(v3415)
  t180 = extract<31:24>(v3415)
  t181 = extract<23:16>(v3415)
  t182 = extract<15:8>(v3415)
  t183 = extract<31:0>(v5629)
  t184 = extract<31:0>(v5712)
  t185 = (v5751 - v5758)
  t186 = ((v5766 == 0) ? 0x1 : 0x0)
  t187 = extract<31:0>(v5791)
  t188 = (v5830 - v5837)
  t189 = ((v5845 == 0) ? 0x1 : 0x0)
  t190 = extract<31:0>(v5870)
  t191 = (v5928 - v5935)
  t192 = ((((v5845 == 0) ? 0x1 : 0x0) | ((v5766 == 0) ? 0x1 : 0x0)) | ((v5943 == 0) ? 0x1 : 0x0))
  t193 = zext<?>(v6123)
  t194 = extract<31:24>(v6124)
  t195 = extract<23:16>(v6124)
  t196 = extract<15:8>(v6124)
  t197 = extract<63:56>(v6374)
  t198 = extract<55:48>(v6374)
  t199 = extract<47:40>(v6374)
  t200 = extract<39:32>(v6374)
  t201 = extract<31:24>(v6374)
  t202 = extract<23:16>(v6374)
  t203 = extract<15:8>(v6374)
  t204 = ((((v5845 == 0) ? 0x1 : 0x0) | ((v5943 == 0) ? 0x1 : 0x0)) | ((v5766 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v7064)
  t206 = ((((v5943 == 0) ? 0x1 : 0x0) | ((v5766 == 0) ? 0x1 : 0x0)) | ((v5845 == 0) ? 0x1 : 0x0))
  t207 = zext<?>(v7521)
  t208 = extract<63:56>(v8543)
  t209 = extract<55:48>(v8543)
  t210 = extract<47:40>(v8543)
  t211 = extract<39:32>(v8543)
  t212 = extract<31:24>(v8543)
  t213 = extract<23:16>(v8543)
  t214 = extract<15:8>(v8543)
  t215 = extract<63:56>(v8519)
  t216 = extract<55:48>(v8519)
  t217 = extract<47:40>(v8519)
  t218 = extract<39:32>(v8519)
  t219 = extract<31:24>(v8519)
  t220 = extract<23:16>(v8519)
  t221 = extract<15:8>(v8519)
  t222 = extract<63:56>(v8527)
  t223 = extract<55:48>(v8527)
  t224 = extract<47:40>(v8527)
  t225 = extract<39:32>(v8527)
  t226 = extract<31:24>(v8527)
  t227 = extract<23:16>(v8527)
  t228 = extract<15:8>(v8527)
  t229 = extract<63:56>(v8559)
  t230 = extract<55:48>(v8559)
  t231 = extract<47:40>(v8559)
  t232 = extract<39:32>(v8559)
  t233 = extract<31:24>(v8559)
  t234 = extract<23:16>(v8559)
  t235 = extract<15:8>(v8559)
  t236 = extract<63:56>(v8557)
  t237 = extract<55:48>(v8557)
  t238 = extract<47:40>(v8557)
  t239 = extract<39:32>(v8557)
  t240 = extract<31:24>(v8557)
  t241 = extract<23:16>(v8557)
  t242 = extract<15:8>(v8557)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fbc3de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bebe70: mov rbp, rsp
    rbp = v2796;

    // 0x140bebe7a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140bebe86: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140bebe92: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2757;

    // 0x140bebeae: sub rcx, r8
    rcx = t1;

    // 0x140bebeb1: add rcx, rax
    rcx = t2;

    // 0x140bebebe: add r9, rcx
    r9 = t3;

    // 0x140bebecf: mov r11, rsi
    r11 = v2883;

    // 0x140bebed2: xor r11, rdi
    r11 = v2885;

    // 0x140bebed9: mov rdx, r11
    rdx = v2896;

    // 0x140bebee7: mov r10, r11
    r10 = v2896;

    // 0x140bebf05: mov rbx, rsi
    rbx = v2883;

    // 0x140bebf08: xor rbx, r11
    rbx = v2957;

    // 0x140bebf0f: mov rdx, rbx
    rdx = v2968;

    // 0x140bebf16: mov rdi, rbx
    rdi = v2968;

    // 0x140bebf3a: mov r14, rcx
    r14 = v3021;

    // 0x140bebf4e: mov r11, rsi
    r11 = v2883;

    // 0x140bebf51: xor r11, r10
    r11 = v3041;

    // 0x140bebf58: mov rdx, r11
    rdx = v3052;

    // 0x140bebf5f: mov rbx, r11
    rbx = v3052;

    // 0x140bebf8c: or rcx, r14
    rcx = v3028;

    // 0x140bebf9c: mov r11, rsi
    r11 = v2883;

    // 0x140bebf9f: xor r11, r10
    r11 = v3139;

    // 0x140bebfa6: mov rdx, r11
    rdx = v3150;

    // 0x140bebfad: mov r14, r11
    r14 = v3150;

    // 0x140bebfe2: imul r9, rcx
    r9 = v2875;

    // 0x140bebfe6: mov rbx, rcx
    rbx = v3225;

    // 0x140bec002: mov r11, rdx
    r11 = v3266;

    // 0x140bec00f: mov rdx, rcx
    rdx = v3272;

    // 0x140bec012: sub rdx, r9
    rdx = t4;

    // 0x140bec015: lea r10, [r9 + r8]
    r10 = t5;

    // 0x140bec01d: mov r15, r11
    r15 = v3268;

    // 0x140bec02b: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x140bec033: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x140bec03f: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x140bec054: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140bec060: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140bec068: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140bec086: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140bec08e: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x140bec09d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x140bec0a9: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2742;

    // 0x140bec0e3: imul rdx, rbx
    rdx = v3485;

    // 0x140bec0f2: add r10, rcx
    r10 = v3509;

    // 0x140bec10d: mov rbx, r11
    rbx = v3547;

    // 0x140bec110: mov r15, r8
    r15 = v3413;

    // 0x140bec113: sub r15, r14
    r15 = t6;

    // 0x140bec116: sub r15, rdx
    r15 = t7;

    // 0x140bec119: sub r15, rcx
    r15 = v3561;

    // 0x140bec12c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x140bec14d: mov r9, rdx
    r9 = v3616;

    // 0x140bec15a: xor rsi, r11
    rsi = v3626;

    // 0x140bec161: mov rdx, rsi
    rdx = v3635;

    // 0x140bec168: mov r8, rsi
    r8 = v3635;

    // 0x140bec179: mov r14, rbx
    r14 = v3549;

    // 0x140bec180: add r9, r10
    r9 = v3624;

    // 0x140bec19b: mov r11, r12
    r11 = v3454;

    // 0x140bec19e: xor r11, r10
    r11 = v3722;

    // 0x140bec1a5: mov rdx, r11
    rdx = v3733;

    // 0x140bec1ac: mov rdi, r11
    rdi = v3733;

    // 0x140bec1d7: mov r10, r12
    r10 = v3454;

    // 0x140bec1da: xor r10, r8
    r10 = v3787;

    // 0x140bec1e1: mov rdx, r10
    rdx = v3798;

    // 0x140bec1e8: mov r11, r10
    r11 = v3798;

    // 0x140bec216: mov r11, r12
    r11 = v3454;

    // 0x140bec219: xor r11, r10
    r11 = v3858;

    // 0x140bec220: mov rdx, r11
    rdx = v3869;

    // 0x140bec227: mov rbx, r11
    rbx = v3869;

    // 0x140bec256: imul rsi, qword ptr [rbp - 0x88]
    rsi = v3768;

    // 0x140bec277: mov r10, r12
    r10 = v3454;

    // 0x140bec281: xor r10, r8
    r10 = v3975;

    // 0x140bec288: mov rdx, r10
    rdx = v3997;

    // 0x140bec28f: mov r11, r10
    r11 = v3997;

    // 0x140bec2bf: mov r9, rcx
    r9 = v4075;

    // 0x140bec2cc: xor r12, r8
    r12 = v4079;

    // 0x140bec2d3: mov rdx, r12
    rdx = v4088;

    // 0x140bec2da: mov r11, r12
    r11 = v4088;

    // 0x140bec30f: add r12, rsi
    r12 = v3944;

    // 0x140bec31c: mov r9, qword ptr [rbp - 0x50]
    r9 = v3428;

    // 0x140bec320: mov r10, r9
    r10 = v4189;

    // 0x140bec32a: mov rdx, r10
    rdx = v4200;

    // 0x140bec33c: mov r8, r10
    r8 = v4200;

    // 0x140bec349: xor r8, r10
    r8 = v4200;

    // 0x140bec35a: mov r10, r9
    r10 = v4189;

    // 0x140bec364: mov rdx, r10
    rdx = v4283;

    // 0x140bec36b: mov r11, r10
    r11 = v4283;

    // 0x140bec378: xor r11, r10
    r11 = v4283;

    // 0x140bec37f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3268;

    // 0x140bec3ca: mov r11, r9
    r11 = v4189;

    // 0x140bec3d4: mov rdx, r11
    rdx = v4411;

    // 0x140bec3db: mov r14, r11
    r14 = v4411;

    // 0x140bec3e8: xor r14, r11
    r14 = v4411;

    // 0x140bec415: mov r11, r9
    r11 = v4189;

    // 0x140bec41f: mov rdx, r11
    rdx = v4508;

    // 0x140bec426: mov r14, r11
    r14 = v4508;

    // 0x140bec433: xor r14, r11
    r14 = v4508;

    // 0x140bec459: mov rdi, rcx
    rdi = v4582;

    // 0x140bec466: mov r11, r9
    r11 = v4189;

    // 0x140bec470: mov rdx, r11
    rdx = v4602;

    // 0x140bec477: mov rsi, r11
    rsi = v4602;

    // 0x140bec48d: xor rsi, r11
    rsi = v4602;

    // 0x140bec49e: mov rcx, rsi
    rcx = v4664;

    // 0x140bec4a4: sub rcx, r13
    rcx = v4684;

    // 0x140bec4b4: mov r8, rdx
    r8 = v4702;

    // 0x140bec4c1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3441;

    // 0x140bec4c8: mov rbx, rsi
    rbx = v4714;

    // 0x140bec4d2: mov rdx, rbx
    rdx = v4725;

    // 0x140bec4d9: mov r10, rbx
    r10 = v4725;

    // 0x140bec4e6: xor r10, rbx
    r10 = v4725;

    // 0x140bec4f3: mov r15, rsi
    r15 = v4714;

    // 0x140bec4fd: mov rdx, r15
    rdx = v4776;

    // 0x140bec504: mov rbx, r15
    rbx = v4776;

    // 0x140bec515: xor rbx, r15
    rbx = v4776;

    // 0x140bec529: mov r14, rsi
    r14 = v4714;

    // 0x140bec533: mov rdx, r14
    rdx = v4842;

    // 0x140bec53a: mov r15, r14
    r15 = v4842;

    // 0x140bec554: xor r15, r14
    r15 = v4842;

    // 0x140bec580: mov r14, rsi
    r14 = v4714;

    // 0x140bec58a: mov rdx, r14
    rdx = v4935;

    // 0x140bec591: mov r15, r14
    r15 = v4935;

    // 0x140bec59e: xor r15, r14
    r15 = v4935;

    // 0x140bec5cd: mov r14, rsi
    r14 = v4714;

    // 0x140bec5d7: mov rdx, r14
    rdx = v5032;

    // 0x140bec5de: mov rsi, r14
    rsi = v5032;

    // 0x140bec5eb: xor rsi, r14
    rsi = v5032;

    // 0x140bec5fc: mov rax, rsi
    rax = v5076;

    // 0x140bec609: sub rax, r13
    rax = v5096;

    // 0x140bec613: sub rax, r8
    rax = v5115;

    // 0x140bec64c: lea r13, [rax + r12]
    r13 = v4179;

    // 0x140bec650: add r13, rdx
    r13 = v5207;

    // 0x140bec65d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2818;

    // 0x140bec661: mov r15, rdi
    r15 = v5219;

    // 0x140bec664: xor r15, r8
    r15 = v5217;

    // 0x140bec66b: mov rdx, r15
    rdx = v5230;

    // 0x140bec672: mov r9, qword ptr [rbp - 0x40]
    r9 = v2844;

    // 0x140bec67d: mov r10, r15
    r10 = v5230;

    // 0x140bec6a1: mov rbx, rdi
    rbx = v5219;

    // 0x140bec6a4: xor rbx, r13
    rbx = v5292;

    // 0x140bec6ab: mov rsi, rbx
    rsi = v5303;

    // 0x140bec6b2: mov rdx, rbx
    rdx = v5303;

    // 0x140bec6d0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3549;

    // 0x140bec70b: mov r11, rdi
    r11 = v5219;

    // 0x140bec70e: mov r9, rdi
    r9 = v5219;

    // 0x140bec711: xor r11, rsi
    r11 = v5421;

    // 0x140bec718: mov rdx, r11
    rdx = v5434;

    // 0x140bec71f: mov rbx, r11
    rbx = v5434;

    // 0x140bec729: shr rbx, cl
    rbx = v5451;

    // 0x140bec75a: mov r11, r9
    r11 = v5425;

    // 0x140bec75d: xor r11, rsi
    r11 = v5520;

    // 0x140bec764: mov rdx, r11
    rdx = v5531;

    // 0x140bec76b: mov rbx, r11
    rbx = v5531;

    // 0x140bec7a4: mov r8, qword ptr [rbp - 0x58]
    r8 = v3372;

    // 0x140bec7a8: mov rbx, r8
    rbx = v5612;

    // 0x140bec7ab: xor rbx, rsi
    rbx = t8;

    // 0x140bec7ae: imul rbx, rsi
    rbx = t9;

    // 0x140bec7b2: mov rdx, rbx
    rdx = v5623;

    // 0x140bec7b5: shr rdx, 0x3c
    rdx = t10;

    // 0x140bec7b9: mov r11, rbx
    r11 = v5623;

    // 0x140bec7be: shr r11, cl
    r11 = t11;

    // 0x140bec7c1: mov ecx, edx
    rcx = t12;

    // 0x140bec7c3: shr r11, cl
    r11 = t13;

    // 0x140bec7d2: xor r11, rbx
    r11 = t14;

    // 0x140bec7d5: imul r11, rsi
    r11 = t15;

    // 0x140bec7e3: mov rbx, r8
    rbx = v5612;

    // 0x140bec7e6: xor rbx, rsi
    rbx = t16;

    // 0x140bec7e9: imul rbx, rsi
    rbx = t17;

    // 0x140bec7ed: mov rdx, rbx
    rdx = v5706;

    // 0x140bec7f0: shr rdx, 0x3c
    rdx = t18;

    // 0x140bec7f4: mov r13, rbx
    r13 = v5706;

    // 0x140bec7f9: shr r13, cl
    r13 = t19;

    // 0x140bec7fc: mov ecx, edx
    rcx = t20;

    // 0x140bec7fe: shr r13, cl
    r13 = t21;

    // 0x140bec801: xor r13, rbx
    r13 = t22;

    // 0x140bec804: imul r13, rsi
    r13 = t23;

    // 0x140bec808: xor r13, r11
    r13 = t24;

    // 0x140bec818: setne r15b
    r15 = t25;

    // 0x140bec82a: mov rbx, r8
    rbx = v5612;

    // 0x140bec82d: xor rbx, rsi
    rbx = t26;

    // 0x140bec830: imul rbx, rsi
    rbx = t27;

    // 0x140bec834: mov rdx, rbx
    rdx = v5785;

    // 0x140bec837: shr rdx, 0x3c
    rdx = t28;

    // 0x140bec83b: mov r13, rbx
    r13 = v5785;

    // 0x140bec840: shr r13, cl
    r13 = t29;

    // 0x140bec843: mov ecx, edx
    rcx = t30;

    // 0x140bec845: shr r13, cl
    r13 = t31;

    // 0x140bec848: xor r13, rbx
    r13 = t32;

    // 0x140bec84b: imul r13, rsi
    r13 = t33;

    // 0x140bec84f: xor r13, r11
    r13 = t34;

    // 0x140bec85f: setne r9b
    r9 = t35;

    // 0x140bec871: mov rcx, r8
    rcx = v5612;

    // 0x140bec874: xor rcx, rsi
    rcx = t36;

    // 0x140bec877: imul rcx, rsi
    rcx = t37;

    // 0x140bec87b: mov rdx, rcx
    rdx = v5864;

    // 0x140bec87e: shr rdx, 0x3c
    rdx = t38;

    // 0x140bec882: mov rbx, rcx
    rbx = v5864;

    // 0x140bec885: mov r8, rcx
    r8 = v5864;

    // 0x140bec88a: shr rbx, cl
    rbx = t39;

    // 0x140bec88d: mov ecx, edx
    rcx = t40;

    // 0x140bec88f: shr rbx, cl
    rbx = t41;

    // 0x140bec892: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3511;

    // 0x140bec896: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3685;

    // 0x140bec89a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3929;

    // 0x140bec8a5: xor rbx, r8
    rbx = t42;

    // 0x140bec8a8: imul rbx, rsi
    rbx = t43;

    // 0x140bec8ac: xor rbx, r11
    rbx = t44;

    // 0x140bec8bc: setne dil
    rdi = t45;

    // 0x140bec8ce: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2818;

    // 0x140bec8d2: xor rbx, rsi
    rbx = v5951;

    // 0x140bec8d9: mov rdx, rbx
    rdx = v5962;

    // 0x140bec8e0: mov r13, rbx
    r13 = v5962;

    // 0x140bec8f7: mov rax, r13
    rax = v6006;

    // 0x140bec8fd: sub rax, qword ptr [rbp - 0xd8]
    rax = v6015;

    // 0x140bec904: sub rax, qword ptr [rbp - 0xe8]
    rax = v6023;

    // 0x140bec90b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5179;

    // 0x140bec912: sub rax, rdx
    rax = v6031;

    // 0x140bec915: sub rax, r14
    rax = v6041;

    // 0x140bec929: add r12, qword ptr [rbp - 0xf0]
    r12 = v6067;

    // 0x140bec930: add r12, rdx
    r12 = v6075;

    // 0x140bec933: add r12, r14
    r12 = v6083;

    // 0x140bec943: or r9b, r15b
    r9 = t46;

    // 0x140bec946: or r9b, dil
    r9 = t47;

    // 0x140bec949: movzx eax, r9b
    rax = t48;

    // 0x140bec950: mov r15, qword ptr [rbp - 0x78]
    r15 = v5666;

    // 0x140bec95b: add rdx, rcx
    rdx = v6101;

    // 0x140bec95e: mov r14, rdx
    r14 = v6147;

    // 0x140bec973: add rdx, qword ptr [rbp - 0x70]
    rdx = t49;

    // 0x140bec977: mov r9, qword ptr [rbp - 0x118]
    r9 = v3333;

    // 0x140bec97e: mov rcx, r9
    rcx = v6185;

    // 0x140bec981: sub rcx, rdx
    rcx = t50;

    // 0x140bec98e: add rcx, rsi
    rcx = t51;

    // 0x140bec993: mov rax, qword ptr [rbp - 0x100]
    rax = v4057;

    // 0x140bec9a5: mov r8, qword ptr [rbp - 0x120]
    r8 = v3203;

    // 0x140bec9ac: or r8, qword ptr [rbp - 0x128]
    r8 = v3021;

    // 0x140bec9b5: or r8, qword ptr [rbp - 0x130]
    r8 = v3105;

    // 0x140bec9cb: imul rdi, r9
    rdi = t52;

    // 0x140bec9cf: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4635;

    // 0x140bec9d6: mov r8, r11
    r8 = v6263;

    // 0x140bec9d9: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4348;

    // 0x140bec9e0: or r8, r9
    r8 = v6267;

    // 0x140bec9e3: or r8, rax
    r8 = v6250;

    // 0x140bec9ea: sub rdi, rdx
    rdi = t53;

    // 0x140bec9ed: sub rdi, r8
    rdi = v6287;

    // 0x140bec9f0: add rdi, rsi
    rdi = t54;

    // 0x140bec9f3: mov r10, qword ptr [rbp - 0x98]
    r10 = v5161;

    // 0x140bec9fe: mov rsi, r15
    rsi = v6136;

    // 0x140beca01: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5369;

    // 0x140beca08: or rsi, rbx
    rsi = v6319;

    // 0x140beca0b: sub rcx, r8
    rcx = v6199;

    // 0x140beca0e: sub rcx, rdi
    rcx = v6328;

    // 0x140beca15: add r8, rdx
    r8 = v6177;

    // 0x140beca18: add r8, rdi
    r8 = v6348;

    // 0x140beca25: add rdx, r8
    rdx = t55;

    // 0x140beca28: add rdx, rcx
    rdx = v6366;

    // 0x140beca2b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x140beca3b: mov rdx, rbx
    rdx = v6319;

    // 0x140beca3e: or rdx, r9
    rdx = v6267;

    // 0x140beca41: or rdx, r10
    rdx = v6311;

    // 0x140beca44: mov rcx, rdx
    rcx = v6415;

    // 0x140beca47: or rcx, r11
    rcx = v6263;

    // 0x140beca4a: or rcx, r15
    rcx = v6136;

    // 0x140beca4d: or rcx, rax
    rcx = v6250;

    // 0x140beca50: mov rax, qword ptr [rbp - 0x138]
    rax = v3346;

    // 0x140beca57: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3454;

    // 0x140beca5e: sub rax, rdi
    rax = v6445;

    // 0x140beca65: add rax, rdi
    rax = v6447;

    // 0x140beca6d: or rdx, qword ptr [rbp - 0x88]
    rdx = v3225;

    // 0x140beca74: or rdx, r11
    rdx = v6480;

    // 0x140beca77: or rdx, r15
    rdx = v6487;

    // 0x140beca7e: or rdx, qword ptr [rbp - 0xd0]
    rdx = v6494;

    // 0x140beca8f: imul rax, rdx
    rax = v6519;

    // 0x140becaa0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2818;

    // 0x140becaba: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3400;

    // 0x140becac9: add rax, rdx
    rax = v6554;

    // 0x140becad4: mov rax, qword ptr [rbp - 0x68]
    rax = v3359;

    // 0x140becad8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3415;

    // 0x140becadf: sub rdx, rax
    rdx = t56;

    // 0x140becae6: add rdx, rax
    rdx = v6583;

    // 0x140becb0b: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x140becb16: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3268;

    // 0x140becb47: mov rax, qword ptr [rbp - 0x50]
    rax = v3428;

    // 0x140becb5c: mov r9, qword ptr [rbp - 0x48]
    r9 = v3549;

    // 0x140becb6d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3320;

    // 0x140becbb2: mov edx, dword ptr [rbp - 0x58]
    rdx = t48;

    // 0x140becbb5: and dl, r11b
    rdx = t57;

    // 0x140becbe0: mov r8, qword ptr [rbp - 0x20]
    r8 = v2818;

    // 0x140becc0c: mov rax, qword ptr [rbp - 0x48]
    rax = v3549;

    // 0x140becc1b: mov dl, byte ptr [rbp - 2]
    rdx = t35;

    // 0x140becc1e: or dl, byte ptr [rbp - 0x38]
    rdx = t58;

    // 0x140becc21: or dl, byte ptr [rbp - 1]
    rdx = t59;

    // 0x140becc24: movzx edx, dl
    rdx = t60;

    // 0x140becc33: mov r13, qword ptr [rbp - 0x40]
    r13 = v2844;

    // 0x140becc3b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3268;

    // 0x140becc4a: mov r15, qword ptr [rbp - 0x50]
    r15 = v3428;

    // 0x140becc87: mov r11, qword ptr [rbp - 0x98]
    r11 = v5161;

    // 0x140beccb4: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x140beccda: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x140beccfe: mov r10, qword ptr [rbp - 0x18]
    r10 = v7096;

    // 0x140becd06: mov r8, qword ptr [rbp - 0x50]
    r8 = v3428;

    // 0x140becd47: mov cl, byte ptr [rbp - 0x38]
    rcx = t45;

    // 0x140becd4a: or cl, byte ptr [rbp - 1]
    rcx = t61;

    // 0x140becd4d: or cl, byte ptr [rbp - 2]
    rcx = t62;

    // 0x140becd50: movzx ecx, cl
    rcx = t63;

    // 0x140becd7a: mov r12, qword ptr [rbp - 0x80]
    r12 = v3320;

    // 0x140becd7e: mov rax, qword ptr [rbp - 0xc8]
    rax = v3387;

    // 0x140becd9f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3441;

    // 0x140bece25: mov rdx, r8
    rdx = v7640;

    // 0x140becea3: mov rax, rdx
    rax = v7941;

    // 0x140beceff: mov rcx, rsi
    rcx = v8054;

    // 0x140becf54: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3225;

    // 0x140becf5b: imul rax, rcx
    rax = v8267;

    // 0x140becf69: imul rdx, rcx
    rdx = v8275;

    // 0x140becf82: sub rdx, rcx
    rdx = v8277;

    // 0x140becf9a: sub rdx, rsi
    rdx = v8295;

    // 0x140becfb2: sub rdx, rdi
    rdx = v8317;

    // 0x140becfc6: sub rdx, r8
    rdx = v8339;

    // 0x140becfde: sub rdx, r9
    rdx = v8361;

    // 0x140becffa: add rax, rcx
    rax = v8405;

    // 0x140becffd: add rax, rsi
    rax = v8413;

    // 0x140bed000: add rax, rdi
    rax = v8421;

    // 0x140bed003: add rax, r8
    rax = v8429;

    // 0x140bed006: add rax, r9
    rax = v8437;

    // 0x140bed009: add rax, r10
    rax = v8445;

    // 0x140bed01d: mov r12, r14
    r12 = v7296;

    // 0x140bed027: pop rbp
    rbp = v2057;

    // 0x1403afa1d: mov rsp, r12
    rsp = v8479;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6374;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6461;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6537;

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
    r10 = v6564;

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
    rdx = v6599;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cecc3: mov r14, rdx
    r14 = v8563;

    // 0x1400cecc6: mov rdi, rcx
    rdi = v8507;

    // 0x1400cecd3: movabs rsi, 0xffffffffffff
    rsi = 0xffffffffffff;

    // 0x1400cece7: mov rdx, r8
    rdx = v8513;

    // 0x1400cecee: mov r15, rdx
    r15 = v8677;

    // 0x1400cecf5: mov rcx, rdx
    rcx = v8677;

    // 0x1400cecff: xor r15, rdx
    r15 = v8699;

    // 0x1400ced06: xor r15, r8
    r15 = v8713;

    // 0x1400ced3d: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1400ced59: xor rbx, r8
    rbx = v8766;

    // 0x1400ced5c: xor rbx, rax
    rbx = v8768;

    // 0x1400ced5f: mov r9, rcx
    r9 = v8740;

    // 0x1400ced62: and r9, rsi
    r9 = 0x0;

    // 0x1400ced65: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400ced69: imul r12, r15
    r12 = 0x0;

    // 0x1400ced74: sub rax, r12
    rax = v8802;

    // 0x1400ced77: mov r8, rbx
    r8 = v8775;

    // 0x1400ced7a: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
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
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f153e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fbc3ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fbc3fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140fbc40f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140fbc424: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140bebe6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bebe82: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x140bebe8e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t148;
    *(uint8_t*)0x7fff001fedc6 = t149;
    *(uint8_t*)0x7fff001fedc5 = t150;
    *(uint8_t*)0x7fff001fedc4 = t151;
    *(uint8_t*)0x7fff001fedc3 = t152;
    *(uint8_t*)0x7fff001fedc2 = t153;
    *(uint8_t*)0x7fff001fedc1 = t154;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140bebf3d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3021;

    // 0x140bebf83: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3105;

    // 0x140bebfd1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3203;

    // 0x140bebfe9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3225;

    // 0x140bebffc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdbc2e18cf70d0ca0;

    // 0x140bec020: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3268;

    // 0x140bec024: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140bec02f: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x10;
    *(uint8_t*)0x7fff001fedb6 = 0xeb;
    *(uint8_t*)0x7fff001fedb5 = 0xbc;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0xed;
    *(uint8_t*)0x7fff001fedb2 = 0xd6;
    *(uint8_t*)0x7fff001fedb1 = 0xcc;
    *(uint64_t*)0x7fff001fedb0 = v3320;

    // 0x140bec038: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t155;
    *(uint8_t*)0x7fff001fed1e = t156;
    *(uint8_t*)0x7fff001fed1d = t157;
    *(uint8_t*)0x7fff001fed1c = t158;
    *(uint8_t*)0x7fff001fed1b = t159;
    *(uint8_t*)0x7fff001fed1a = t160;
    *(uint8_t*)0x7fff001fed19 = t161;
    *(uint64_t*)0x7fff001fed18 = v3333;

    // 0x140bec044: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t162;
    *(uint8_t*)0x7fff001fecfe = t163;
    *(uint8_t*)0x7fff001fecfd = t164;
    *(uint8_t*)0x7fff001fecfc = t165;
    *(uint8_t*)0x7fff001fecfb = t166;
    *(uint8_t*)0x7fff001fecfa = t167;
    *(uint8_t*)0x7fff001fecf9 = t168;
    *(uint64_t*)0x7fff001fecf8 = v3346;

    // 0x140bec050: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3359;

    // 0x140bec05c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t169;
    *(uint8_t*)0x7fff001fedde = t170;
    *(uint8_t*)0x7fff001feddd = t171;
    *(uint8_t*)0x7fff001feddc = t172;
    *(uint8_t*)0x7fff001feddb = t173;
    *(uint8_t*)0x7fff001fedda = t174;
    *(uint8_t*)0x7fff001fedd9 = t175;
    *(uint64_t*)0x7fff001fedd8 = v3372;

    // 0x140bec070: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3387;

    // 0x140bec07f: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3400;

    // 0x140bec096: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t176;
    *(uint8_t*)0x7fff001fecee = t177;
    *(uint8_t*)0x7fff001feced = t178;
    *(uint8_t*)0x7fff001fecec = t179;
    *(uint8_t*)0x7fff001feceb = t180;
    *(uint8_t*)0x7fff001fecea = t181;
    *(uint8_t*)0x7fff001fece9 = t182;
    *(uint64_t*)0x7fff001fece8 = v3415;

    // 0x140bec0a5: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xb1;
    *(uint8_t*)0x7fff001fede6 = 0xbc;
    *(uint8_t*)0x7fff001fede5 = 0x17;
    *(uint8_t*)0x7fff001fede4 = 0xae;
    *(uint8_t*)0x7fff001fede3 = 0x68;
    *(uint8_t*)0x7fff001fede2 = 0xc6;
    *(uint8_t*)0x7fff001fede1 = 0xce;
    *(uint64_t*)0x7fff001fede0 = v3428;

    // 0x140bec0b1: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x2a;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0xee;
    *(uint8_t*)0x7fff001fed74 = 0xa2;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0x2d;
    *(uint8_t*)0x7fff001fed71 = 0x2e;
    *(uint64_t*)0x7fff001fed70 = v3441;

    // 0x140bec0f5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x140bec106: cmp r13, r10
    *(bytes<0>*)<sym> = 0xa273cd6b68b692e2;

    // 0x140bec17c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3549;

    // 0x140bec183: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3685;

    // 0x140bec24f: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3929;

    // 0x140bec263: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xf6;
    *(uint8_t*)0x7fff001fed2e = 0x74;
    *(uint8_t*)0x7fff001fed2d = 0xdb;
    *(uint8_t*)0x7fff001fed2c = 0xbf;
    *(uint8_t*)0x7fff001fed2b = 0xb9;
    *(uint8_t*)0x7fff001fed2a = 0xdf;
    *(uint8_t*)0x7fff001fed29 = 0xdb;
    *(uint64_t*)0x7fff001fed28 = v3955;

    // 0x140bec27a: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3454;

    // 0x140bec2b5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x8e;
    *(uint8_t*)0x7fff001fed36 = 0x9b;
    *(uint8_t*)0x7fff001fed35 = 0x1f;
    *(uint8_t*)0x7fff001fed34 = 0xdb;
    *(uint8_t*)0x7fff001fed33 = 0xb0;
    *(uint8_t*)0x7fff001fed32 = 0x69;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v4057;

    // 0x140bec2ea: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4121;

    // 0x140bec331: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x5d;
    *(uint8_t*)0x7fff001fedf6 = 0x59;
    *(uint8_t*)0x7fff001fedf5 = 0x5c;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0xab;
    *(uint8_t*)0x7fff001fedf2 = 0x6c;
    *(uint8_t*)0x7fff001fedf1 = 0x55;
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x140bec398: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4348;

    // 0x140bec3b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c0ec156fb24dc12;

    // 0x140bec3ba: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140bec400: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2a4773bc666e94c;

    // 0x140bec408: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x140bec447: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xda590162e6098e53;

    // 0x140bec486: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4635;

    // 0x140bec497: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xa3;
    *(uint8_t*)0x7fff001fecde = 0xac;
    *(uint8_t*)0x7fff001fecdd = 0x7d;
    *(uint8_t*)0x7fff001fecdc = 0x1d;
    *(uint8_t*)0x7fff001fecdb = 0xc9;
    *(uint8_t*)0x7fff001fecda = 0x6a;
    *(uint8_t*)0x7fff001fecd9 = 0x3b;
    *(uint64_t*)0x7fff001fecd8 = v4664;

    // 0x140bec5b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc3d0130c87f051fc;

    // 0x140bec5f5: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xe4;
    *(uint8_t*)0x7fff001fece6 = 0x52;
    *(uint8_t*)0x7fff001fece5 = 0xa4;
    *(uint8_t*)0x7fff001fece4 = 0x57;
    *(uint8_t*)0x7fff001fece3 = 0x26;
    *(uint8_t*)0x7fff001fece2 = 0x89;
    *(uint8_t*)0x7fff001fece1 = 0xef;
    *(uint64_t*)0x7fff001fece0 = v5076;

    // 0x140bec602: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4361;

    // 0x140bec60c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4911;

    // 0x140bec627: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x140bec62f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5161;

    // 0x140bec63a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5179;

    // 0x140bec645: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5194;

    // 0x140bec6da: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5369;

    // 0x140bec6f4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xca6aace32328b09e;

    // 0x140bec6fe: mov dword ptr [rbp - 0x28], esi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140bec745: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2e20005917563ee3;

    // 0x140bec74d: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x140bec78e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8095765a8cee824;

    // 0x140bec797: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140bec7c1: mov ecx, edx
    *(bytes<0>*)<sym> = t183;

    // 0x140bec7ce: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5666;

    // 0x140bec7fc: mov ecx, edx
    *(bytes<0>*)<sym> = t184;

    // 0x140bec815: cmp r13, rcx
    *(bytes<0>*)<sym> = t185;

    // 0x140bec81c: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t186;
    *(uint8_t*)0x7fff001fee2f = t186;

    // 0x140bec843: mov ecx, edx
    *(bytes<0>*)<sym> = t187;

    // 0x140bec85c: cmp r13, rcx
    *(bytes<0>*)<sym> = t188;

    // 0x140bec863: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t189;
    *(uint8_t*)0x7fff001fee2e = t189;

    // 0x140bec88d: mov ecx, edx
    *(bytes<0>*)<sym> = t190;

    // 0x140bec8a1: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v5902;

    // 0x140bec8b9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t191;

    // 0x140bec949: movzx eax, r9b
    *(bytes<0>*)<sym> = t192;
    *(bytes<0>*)<sym> = t193;

    // 0x140bec94d: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t194;
    *(uint8_t*)0x7fff001fedda = t195;
    *(uint8_t*)0x7fff001fedd9 = t196;
    *(uint32_t*)0x7fff001fedd8 = v6124;

    // 0x140bec961: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xd5;
    *(uint8_t*)0x7fff001fedd6 = 0x7;
    *(uint8_t*)0x7fff001fedd5 = 0xd;
    *(uint8_t*)0x7fff001fedd4 = 0xe8;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xa6;
    *(uint8_t*)0x7fff001fedd1 = 0x66;
    *(uint64_t*)0x7fff001fedd0 = v6147;

    // 0x140beca32: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0x7;
    *(uint8_t*)0x7fff001fee45 = 0xd;
    *(uint8_t*)0x7fff001fee44 = 0xe8;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0xa6;
    *(uint8_t*)0x7fff001fee41 = 0x66;
    *(uint64_t*)0x7fff001fee40 = v6155;

    // 0x140beca36: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
    *(uint64_t*)0x7fff001fee48 = v6374;

    // 0x140beca68: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6461;

    // 0x140beca7a: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6136;

    // 0x140becaa8: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6537;

    // 0x140becacc: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6564;

    // 0x140becae9: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v6599;

    // 0x140becb07: mov dword ptr [rbp - 0xc], r10d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140becb44: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140becbea: cmp r15d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140becc06: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140becc24: movzx edx, dl
    *(bytes<0>*)<sym> = t204;
    *(bytes<0>*)<sym> = t205;

    // 0x140becc42: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7096;

    // 0x140beccc2: mov word ptr [r14 + 0x199], cx
    *(uint16_t*)0x7fff001fefd9 = 0xf67e;

    // 0x140becce2: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140becd50: movzx ecx, cl
    *(bytes<0>*)<sym> = t206;
    *(bytes<0>*)<sym> = t207;

    // 0x140becd73: mov dword ptr [r14 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xb5065955;

    // 0x140bece04: mov word ptr [r14 + 0x1a1], si
    *(uint16_t*)0x7fff001fefe1 = 0xc91c;

    // 0x140bece48: mov dword ptr [r14 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xe75ebbbf;

    // 0x140bece91: mov word ptr [r14 + 0x1a9], si
    *(uint16_t*)0x7fff001fefe9 = 0x552f;

    // 0x140beced7: mov dword ptr [r14 + 0x1ac], edi
    *(uint32_t*)0x7fff001fefec = 0xbf1322a7;

    // 0x140becf2b: mov word ptr [r14 + 0x1b1], si
    *(uint16_t*)0x7fff001feff1 = 0xd182;

    // 0x140becf43: mov dword ptr [r14 + 0x1b4], edi
    *(uint32_t*)0x7fff001feff4 = 0xc56f2784;

    // 0x1403afa20: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x1403afa25;

    // 0x1403afa2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x1403afa31;

    // 0x1400cecb6: push r15
    *(uint8_t*)0x7fff001feff7 = t208;
    *(uint8_t*)0x7fff001feff6 = t209;
    *(uint8_t*)0x7fff001feff5 = t210;
    *(uint8_t*)0x7fff001feff4 = t211;
    *(uint8_t*)0x7fff001feff3 = t212;
    *(uint8_t*)0x7fff001feff2 = t213;
    *(uint8_t*)0x7fff001feff1 = t214;
    *(uint64_t*)0x7fff001feff0 = v8543;

    // 0x1400cecb8: push r14
    *(uint8_t*)0x7fff001fefef = t215;
    *(uint8_t*)0x7fff001fefee = t216;
    *(uint8_t*)0x7fff001fefed = t217;
    *(uint8_t*)0x7fff001fefec = t218;
    *(uint8_t*)0x7fff001fefeb = t219;
    *(uint8_t*)0x7fff001fefea = t220;
    *(uint8_t*)0x7fff001fefe9 = t221;
    *(uint64_t*)0x7fff001fefe8 = v8519;

    // 0x1400cecba: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8517;

    // 0x1400cecbc: push rsi
    *(uint8_t*)0x7fff001fefdf = t222;
    *(uint8_t*)0x7fff001fefde = t223;
    *(uint8_t*)0x7fff001fefdd = t224;
    *(uint8_t*)0x7fff001fefdc = t225;
    *(uint8_t*)0x7fff001fefdb = t226;
    *(uint8_t*)0x7fff001fefda = t227;
    *(uint8_t*)0x7fff001fefd9 = t228;
    *(uint64_t*)0x7fff001fefd8 = v8527;

    // 0x1400cecbd: push rdi
    *(uint8_t*)0x7fff001fefd7 = t229;
    *(uint8_t*)0x7fff001fefd6 = t230;
    *(uint8_t*)0x7fff001fefd5 = t231;
    *(uint8_t*)0x7fff001fefd4 = t232;
    *(uint8_t*)0x7fff001fefd3 = t233;
    *(uint8_t*)0x7fff001fefd2 = t234;
    *(uint8_t*)0x7fff001fefd1 = t235;
    *(uint64_t*)0x7fff001fefd0 = v8559;

    // 0x1400cecbe: push rbx
    *(uint8_t*)0x7fff001fefcf = t236;
    *(uint8_t*)0x7fff001fefce = t237;
    *(uint8_t*)0x7fff001fefcd = t238;
    *(uint8_t*)0x7fff001fefcc = t239;
    *(uint8_t*)0x7fff001fefcb = t240;
    *(uint8_t*)0x7fff001fefca = t241;
    *(uint8_t*)0x7fff001fefc9 = t242;
    *(uint64_t*)0x7fff001fefc8 = v8557;

    // 0x1400ced7a: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xc;
    *(uint8_t*)0x7fff001fef99 = 0xed;
    *(uint64_t*)0x7fff001fef98 = 0x1400ced7c;

    // 0xaa5877d0286f54bc: add byte ptr [rax], al
    *(uint8_t*)0xaa5877d0286f3f8e = 0x50;
```
