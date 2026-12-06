# Devirtualized pseudocode — chain bdll_1803bd138

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd138` |
| seed | `0x2188c3e89c2c37aa` |
| insns_emulated | `914` |
| expected_insns | `820` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 809 |
| raw mem_writes | 1041 |
| stmts after lifting | 1850 |
| constant-only writes before fold | 1323 |
| constant-only writes after fold  | 1323 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x5293cf72743b6dd0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3098 - v3087)
    t3 = (v3100 + v3091)
    t4 = (v3171 + v3108)
    t5 = (v3506 + v3243)
    t6 = (v5624 ^ v5173)
    t7 = (v5639 * v5632)
    t8 = (v5632 - v5645)
    t9 = (v5641 - v5645)
   t10 = (v5661 - v5657)
   t11 = -(v5691)
   t12 = (v5173 - v5691)
   t13 = (v5716 - v5712)
   t14 = -(v5748)
   t15 = (v5132 - v5748)
   t16 = (v5764 - v5760)
   t17 = (v5645 + v5683)
   t18 = -(v5683)
   t19 = (v5724 + v5740)
   t20 = -(v5740)
   t21 = (v5748 + v5784)
   t22 = -(v5784)
   t23 = concat(extract<63:8>(v5885), 0x1)
   t24 = concat(extract<63:8>(v5885), 0x0)
   t25 = (v6135 + v2832)
   t26 = (v6137 + v6147)
   t27 = zext<?>(v6217)
   t28 = zext<?>(v6220)
   t29 = (v6154 >> 0x20)
   t30 = zext<?>(v6341)
   t31 = (v6949 * v6947)
   t32 = (v6955 >> 0x20)
   t33 = (v6964 >> 0x3c)
   t34 = (v6957 >> (zext<64>(extract<7:0>(v6966)) & 0x3f))
   t35 = (v6973 ^ v6951)
   t36 = (v6980 * v6947)
   t37 = (v6987 ^ v6835)
   t38 = (v6998 * v6991)
   t39 = (v7004 ^ v7000)
   t40 = (v7013 * v6991)
   t41 = (v7019 ^ v7015)
   t42 = (v7028 * v6991)
   t43 = (v7034 ^ v7030)
   t44 = (v7053 * v6945)
   t45 = extract<127:64>((zext<?>(v7053) * zext<?>(v6945)))
   t46 = extract<63:0>(bvudiv(concat(v7056, v7055), zext<?>(v6943)))
   t47 = extract<63:0>(bvurem(concat(v7056, v7055), zext<?>(v6943)))
   t48 = extract<63:56>(v2059)
   t49 = extract<55:48>(v2059)
   t50 = extract<47:40>(v2059)
   t51 = extract<39:32>(v2059)
   t52 = extract<31:24>(v2059)
   t53 = extract<23:16>(v2059)
   t54 = extract<15:8>(v2059)
   t55 = extract<63:56>(v2050)
   t56 = extract<55:48>(v2050)
   t57 = extract<47:40>(v2050)
   t58 = extract<39:32>(v2050)
   t59 = extract<31:24>(v2050)
   t60 = extract<23:16>(v2050)
   t61 = extract<15:8>(v2050)
   t62 = extract<63:56>(v2056)
   t63 = extract<55:48>(v2056)
   t64 = extract<47:40>(v2056)
   t65 = extract<39:32>(v2056)
   t66 = extract<31:24>(v2056)
   t67 = extract<23:16>(v2056)
   t68 = extract<15:8>(v2056)
   t69 = extract<63:56>(v2048)
   t70 = extract<55:48>(v2048)
   t71 = extract<47:40>(v2048)
   t72 = extract<39:32>(v2048)
   t73 = extract<31:24>(v2048)
   t74 = extract<23:16>(v2048)
   t75 = extract<15:8>(v2048)
   t76 = extract<63:56>(v2049)
   t77 = extract<55:48>(v2049)
   t78 = extract<47:40>(v2049)
   t79 = extract<39:32>(v2049)
   t80 = extract<31:24>(v2049)
   t81 = extract<23:16>(v2049)
   t82 = extract<15:8>(v2049)
   t83 = extract<63:56>(v2055)
   t84 = extract<55:48>(v2055)
   t85 = extract<47:40>(v2055)
   t86 = extract<39:32>(v2055)
   t87 = extract<31:24>(v2055)
   t88 = extract<23:16>(v2055)
   t89 = extract<15:8>(v2055)
   t90 = extract<63:56>(v2054)
   t91 = extract<55:48>(v2054)
   t92 = extract<47:40>(v2054)
   t93 = extract<39:32>(v2054)
   t94 = extract<31:24>(v2054)
   t95 = extract<23:16>(v2054)
   t96 = extract<15:8>(v2054)
   t97 = extract<63:56>(v2051)
   t98 = extract<55:48>(v2051)
   t99 = extract<47:40>(v2051)
  t100 = extract<39:32>(v2051)
  t101 = extract<31:24>(v2051)
  t102 = extract<23:16>(v2051)
  t103 = extract<15:8>(v2051)
  t104 = extract<63:56>(v2247)
  t105 = extract<55:48>(v2247)
  t106 = extract<47:40>(v2247)
  t107 = extract<39:32>(v2247)
  t108 = extract<31:24>(v2247)
  t109 = extract<23:16>(v2247)
  t110 = extract<15:8>(v2247)
  t111 = extract<63:56>(v2058)
  t112 = extract<55:48>(v2058)
  t113 = extract<47:40>(v2058)
  t114 = extract<39:32>(v2058)
  t115 = extract<31:24>(v2058)
  t116 = extract<23:16>(v2058)
  t117 = extract<15:8>(v2058)
  t118 = extract<63:56>(v2053)
  t119 = extract<55:48>(v2053)
  t120 = extract<47:40>(v2053)
  t121 = extract<39:32>(v2053)
  t122 = extract<31:24>(v2053)
  t123 = extract<23:16>(v2053)
  t124 = extract<15:8>(v2053)
  t125 = extract<63:56>(v2057)
  t126 = extract<55:48>(v2057)
  t127 = extract<47:40>(v2057)
  t128 = extract<39:32>(v2057)
  t129 = extract<31:24>(v2057)
  t130 = extract<23:16>(v2057)
  t131 = extract<15:8>(v2057)
  t132 = extract<63:56>(v2832)
  t133 = extract<55:48>(v2832)
  t134 = extract<47:40>(v2832)
  t135 = extract<39:32>(v2832)
  t136 = extract<31:24>(v2832)
  t137 = extract<23:16>(v2832)
  t138 = extract<15:8>(v2832)
  t139 = extract<63:56>(v5134)
  t140 = extract<55:48>(v5134)
  t141 = extract<47:40>(v5134)
  t142 = extract<39:32>(v5134)
  t143 = extract<31:24>(v5134)
  t144 = extract<23:16>(v5134)
  t145 = extract<15:8>(v5134)
  t146 = extract<63:56>(v5147)
  t147 = extract<55:48>(v5147)
  t148 = extract<47:40>(v5147)
  t149 = extract<39:32>(v5147)
  t150 = extract<31:24>(v5147)
  t151 = extract<23:16>(v5147)
  t152 = extract<15:8>(v5147)
  t153 = extract<63:56>(v5160)
  t154 = extract<55:48>(v5160)
  t155 = extract<47:40>(v5160)
  t156 = extract<39:32>(v5160)
  t157 = extract<31:24>(v5160)
  t158 = extract<23:16>(v5160)
  t159 = extract<15:8>(v5160)
  t160 = extract<63:56>(v5175)
  t161 = extract<55:48>(v5175)
  t162 = extract<47:40>(v5175)
  t163 = extract<39:32>(v5175)
  t164 = extract<31:24>(v5175)
  t165 = extract<23:16>(v5175)
  t166 = extract<15:8>(v5175)
  t167 = extract<63:56>(v5877)
  t168 = extract<55:48>(v5877)
  t169 = extract<47:40>(v5877)
  t170 = extract<39:32>(v5877)
  t171 = extract<31:24>(v5877)
  t172 = extract<23:16>(v5877)
  t173 = extract<15:8>(v5877)
  t174 = extract<63:56>(v5885)
  t175 = extract<55:48>(v5885)
  t176 = extract<47:40>(v5885)
  t177 = extract<39:32>(v5885)
  t178 = extract<31:24>(v5885)
  t179 = extract<23:16>(v5885)
  t180 = extract<15:8>(v5885)
  t181 = extract<63:56>(v5893)
  t182 = extract<55:48>(v5893)
  t183 = extract<47:40>(v5893)
  t184 = extract<39:32>(v5893)
  t185 = extract<31:24>(v5893)
  t186 = extract<23:16>(v5893)
  t187 = extract<15:8>(v5893)
  t188 = extract<31:0>(v6154)
  t189 = (v6217 - 0x64fa7e1)
  t190 = (extract<31:0>(v6334) - 0x720cc364)
  t191 = extract<63:56>(v6829)
  t192 = extract<55:48>(v6829)
  t193 = extract<47:40>(v6829)
  t194 = extract<31:24>(v6829)
  t195 = extract<23:16>(v6829)
  t196 = extract<15:8>(v6829)
  t197 = extract<63:56>(v6863)
  t198 = extract<55:48>(v6863)
  t199 = extract<47:40>(v6863)
  t200 = extract<39:32>(v6863)
  t201 = extract<31:24>(v6863)
  t202 = extract<23:16>(v6863)
  t203 = extract<15:8>(v6863)
  t204 = (v7021 & v7006)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812334e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809d4bfb: mov rbp, rsp
    rbp = v2770;

    // 0x1809d4c05: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1809d4c11: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1809d4c33: seta bl
    rbx = t1;

    // 0x1809d4c39: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1809d4c7c: mov rcx, rdx
    rcx = v2896;

    // 0x1809d4c7f: mov r13, rdx
    r13 = v2896;

    // 0x1809d4c85: mov rdx, rcx
    rdx = v2902;

    // 0x1809d4c9f: add r15, rsi
    r15 = v2934;

    // 0x1809d4caf: mov rdx, rcx
    rdx = v2902;

    // 0x1809d4cc9: add r10, rsi
    r10 = v2983;

    // 0x1809d4cf4: add rsi, rdx
    rsi = v3041;

    // 0x1809d4d1e: mov rsi, r9
    rsi = v2832;

    // 0x1809d4d21: sub rsi, r11
    rsi = t2;

    // 0x1809d4d24: add rsi, rcx
    rsi = t3;

    // 0x1809d4d2b: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1809d4d41: mov r8, rax
    r8 = v3129;

    // 0x1809d4d44: xor r8, rdi
    r8 = v3131;

    // 0x1809d4d4b: mov rcx, r8
    rcx = v3142;

    // 0x1809d4d52: mov rdx, r8
    rdx = v3142;

    // 0x1809d4d66: add r10, rsi
    r10 = t4;

    // 0x1809d4d7a: mov rdi, rax
    rdi = v3129;

    // 0x1809d4d7d: xor rdi, rsi
    rdi = v3192;

    // 0x1809d4d84: mov rcx, rdi
    rcx = v3203;

    // 0x1809d4d8b: mov r8, rdi
    r8 = v3203;

    // 0x1809d4da2: mov r9, r8
    r9 = v3239;

    // 0x1809d4dc8: mov rsi, rax
    rsi = v3129;

    // 0x1809d4dcb: mov r13, rax
    r13 = v3129;

    // 0x1809d4dd2: xor rsi, rdx
    rsi = v3288;

    // 0x1809d4dd9: mov rcx, rsi
    rcx = v3312;

    // 0x1809d4de0: mov rdi, rsi
    rdi = v3312;

    // 0x1809d4df4: mov rax, r9
    rax = v3258;

    // 0x1809d4e20: mov rsi, r13
    rsi = v3292;

    // 0x1809d4e23: xor rsi, rdx
    rsi = v3400;

    // 0x1809d4e2a: mov rcx, rsi
    rcx = v3411;

    // 0x1809d4e31: mov rdi, rsi
    rdi = v3411;

    // 0x1809d4e6c: imul r10, rdx
    r10 = v3173;

    // 0x1809d4e70: add r10, r11
    r10 = t5;

    // 0x1809d4e7d: mov rsi, r12
    rsi = v3127;

    // 0x1809d4e80: xor rsi, rax
    rsi = v3518;

    // 0x1809d4e87: mov rcx, rsi
    rcx = v3529;

    // 0x1809d4e8e: mov rdx, rsi
    rdx = v3529;

    // 0x1809d4ea5: mov r8, r12
    r8 = v3127;

    // 0x1809d4ea8: xor r8, rdi
    r8 = v3565;

    // 0x1809d4eaf: mov rcx, r8
    rcx = v3576;

    // 0x1809d4eb6: mov rsi, r8
    rsi = v3576;

    // 0x1809d4ed8: mov r8, r12
    r8 = v3127;

    // 0x1809d4edb: xor r8, rdi
    r8 = v3627;

    // 0x1809d4ee2: mov rcx, r8
    rcx = v3638;

    // 0x1809d4ee9: mov r9, r8
    r9 = v3638;

    // 0x1809d4ef0: shr r9, cl
    r9 = v3653;

    // 0x1809d4f21: mov r8, r12
    r8 = v3127;

    // 0x1809d4f24: xor r8, rsi
    r8 = v3704;

    // 0x1809d4f2b: mov rcx, r8
    rcx = v3715;

    // 0x1809d4f32: mov r9, r8
    r9 = v3715;

    // 0x1809d4f5e: mov r13, rbx
    r13 = v3085;

    // 0x1809d4f84: mov r8, r12
    r8 = v3127;

    // 0x1809d4f87: xor r8, rdi
    r8 = v3836;

    // 0x1809d4f8e: mov rcx, r8
    rcx = v3847;

    // 0x1809d4f95: mov r9, r8
    r9 = v3847;

    // 0x1809d4fc0: mov r10, rcx
    r10 = v3908;

    // 0x1809d4fd4: mov rsi, r12
    rsi = v3127;

    // 0x1809d4fd7: xor rsi, rdx
    rsi = v3928;

    // 0x1809d4fde: mov rcx, rsi
    rcx = v3939;

    // 0x1809d4fe5: mov rdi, rsi
    rdi = v3939;

    // 0x1809d4ffc: mov r9, r12
    r9 = v3127;

    // 0x1809d4fff: xor r9, r8
    r9 = v3975;

    // 0x1809d5006: mov rcx, r9
    rcx = v3986;

    // 0x1809d500d: mov rsi, r9
    rsi = v3986;

    // 0x1809d5026: mov r10, r14
    r10 = v2805;

    // 0x1809d5042: sub rdx, rax
    rdx = v4060;

    // 0x1809d5045: imul rdx, rcx
    rdx = v4062;

    // 0x1809d5075: mov r8, r12
    r8 = v3127;

    // 0x1809d5078: xor r8, rdi
    r8 = v4119;

    // 0x1809d507f: mov rcx, r8
    rcx = v4130;

    // 0x1809d5086: mov r9, r8
    r9 = v4130;

    // 0x1809d508d: shr r9, cl
    r9 = v4145;

    // 0x1809d50c7: mov r9, r12
    r9 = v3127;

    // 0x1809d50ca: xor r9, r8
    r9 = v4224;

    // 0x1809d50d1: mov rcx, r9
    rcx = v4235;

    // 0x1809d50d8: mov r11, r9
    r11 = v4235;

    // 0x1809d5115: mov r9, r12
    r9 = v3127;

    // 0x1809d5118: xor r9, r8
    r9 = v4320;

    // 0x1809d511f: mov rcx, r9
    rcx = v4331;

    // 0x1809d5126: mov r14, r9
    r14 = v4331;

    // 0x1809d514c: add rdx, rax
    rdx = v4070;

    // 0x1809d514f: mov rax, r14
    rax = v4398;

    // 0x1809d5166: add rsi, rdx
    rsi = v4416;

    // 0x1809d5169: mov r11, rsi
    r11 = v4448;

    // 0x1809d5176: mov rsi, r12
    rsi = v3127;

    // 0x1809d5179: xor rsi, rdx
    rsi = v4458;

    // 0x1809d5180: mov rcx, rsi
    rcx = v4469;

    // 0x1809d5187: mov rax, rsi
    rax = v4469;

    // 0x1809d519b: mov r8, r12
    r8 = v3127;

    // 0x1809d519e: xor r8, rdi
    r8 = v4498;

    // 0x1809d51a5: mov rcx, r8
    rcx = v4509;

    // 0x1809d51ac: mov r9, r8
    r9 = v4509;

    // 0x1809d51de: mov rdi, r12
    rdi = v3127;

    // 0x1809d51e1: xor rdi, rsi
    rdi = v4576;

    // 0x1809d51e8: mov rcx, rdi
    rcx = v4587;

    // 0x1809d51ef: mov r8, rdi
    r8 = v4587;

    // 0x1809d51f6: shr r8, cl
    r8 = v4602;

    // 0x1809d521a: mov r14, r10
    r14 = v4034;

    // 0x1809d523c: mov r10, rdi
    r10 = v4690;

    // 0x1809d524f: mov rdi, r12
    rdi = v3127;

    // 0x1809d5252: xor rdi, rsi
    rdi = v4705;

    // 0x1809d5259: mov rcx, rdi
    rcx = v4716;

    // 0x1809d5260: mov r8, rdi
    r8 = v4716;

    // 0x1809d528a: mov r8, rsi
    r8 = v4787;

    // 0x1809d5297: mov rdi, r12
    rdi = v3127;

    // 0x1809d529a: xor rdi, rsi
    rdi = v4791;

    // 0x1809d52a1: mov rcx, rdi
    rcx = v4802;

    // 0x1809d52a8: mov r9, rdi
    r9 = v4802;

    // 0x1809d52d0: mov rax, r9
    rax = v4862;

    // 0x1809d52e4: sub rax, r10
    rax = v4893;

    // 0x1809d52f1: mov rsi, r12
    rsi = v3127;

    // 0x1809d52f4: xor rsi, rdx
    rsi = v4920;

    // 0x1809d52fb: mov rcx, rsi
    rcx = v4931;

    // 0x1809d5302: mov rbx, rsi
    rbx = v4931;

    // 0x1809d532a: mov rdx, r12
    rdx = v3127;

    // 0x1809d532d: xor rdx, rax
    rdx = v4981;

    // 0x1809d5334: mov rcx, rdx
    rcx = v4992;

    // 0x1809d533b: mov r9, rdx
    r9 = v4992;

    // 0x1809d5361: add rsi, r11
    rsi = v4456;

    // 0x1809d538f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1809d5393: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1809d539a: mov r10, qword ptr [rcx + 8]
    r10 = v2059;

    // 0x1809d539e: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1809d53a9: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1809d53b4: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1809d53c2: mov rax, qword ptr [rcx + 0xf0]
    rax = v2247;

    // 0x1809d53c9: mov rcx, qword ptr [rcx + 0x120]
    rcx = v2058;

    // 0x1809d53f6: mov r8, qword ptr [rbp - 0x30]
    r8 = v2991;

    // 0x1809d541a: mov r15, r12
    r15 = v3127;

    // 0x1809d541d: xor r15, r8
    r15 = v5231;

    // 0x1809d5424: mov rcx, r15
    rcx = v5242;

    // 0x1809d542b: mov r14, r15
    r14 = v5242;

    // 0x1809d543f: mov r13, qword ptr [rbp - 0x28]
    r13 = v3049;

    // 0x1809d5455: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3771;

    // 0x1809d5493: xor r12, r8
    r12 = v5344;

    // 0x1809d549a: mov rcx, r12
    rcx = v5353;

    // 0x1809d54a1: mov r15, r12
    r15 = v5353;

    // 0x1809d54d9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3129;

    // 0x1809d54dd: xor r12, r8
    r12 = v5428;

    // 0x1809d54e4: mov rcx, r12
    rcx = v5439;

    // 0x1809d54eb: mov r15, r12
    r15 = v5439;

    // 0x1809d54f2: shr r15, cl
    r15 = v5454;

    // 0x1809d550c: mov rcx, r15
    rcx = v5493;

    // 0x1809d5516: sub rcx, qword ptr [rbp - 0x90]
    rcx = v5502;

    // 0x1809d551d: sub rcx, qword ptr [rbp - 0x98]
    rcx = v5510;

    // 0x1809d5524: sub rcx, rdi
    rcx = v5518;

    // 0x1809d5538: add rsi, rdi
    rsi = v5544;

    // 0x1809d5553: add r12, r8
    r12 = v5562;

    // 0x1809d5564: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4034;

    // 0x1809d557b: xor rdi, rax
    rdi = t6;

    // 0x1809d5588: imul rsi, rdi
    rsi = t7;

    // 0x1809d558c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5134;

    // 0x1809d5593: sub rdi, rbx
    rdi = t8;

    // 0x1809d5596: mov r9, qword ptr [rbp - 0x70]
    r9 = v4047;

    // 0x1809d559a: imul rdi, r9
    rdi = v5647;

    // 0x1809d559e: sub rsi, rbx
    rsi = t9;

    // 0x1809d55a1: sub rsi, rdi
    rsi = t10;

    // 0x1809d55a4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4369;

    // 0x1809d55ac: add rsi, rdi
    rsi = v5657;

    // 0x1809d55af: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5147;

    // 0x1809d55b6: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5190;

    // 0x1809d55bd: sub r13, r11
    r13 = t11;

    // 0x1809d55c0: mov rdi, rcx
    rdi = v5677;

    // 0x1809d55c3: or rdi, r9
    rdi = v5655;

    // 0x1809d55c6: imul r13, rdi
    r13 = v5695;

    // 0x1809d55ca: sub rax, r11
    rax = t12;

    // 0x1809d55cd: mov r9, r11
    r9 = v5691;

    // 0x1809d55d0: sub rax, r13
    rax = t13;

    // 0x1809d55d3: mov r11, qword ptr [rbp - 0x60]
    r11 = v4677;

    // 0x1809d55db: add rax, r13
    rax = v5712;

    // 0x1809d55de: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5160;

    // 0x1809d55e5: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5275;

    // 0x1809d55ec: sub r13, rcx
    r13 = t14;

    // 0x1809d55ef: imul r13, rdi
    r13 = v5752;

    // 0x1809d55f3: sub r10, rcx
    r10 = t15;

    // 0x1809d55f6: sub r10, r13
    r10 = t16;

    // 0x1809d55fd: add r10, r13
    r10 = v5760;

    // 0x1809d5600: add rbx, rsi
    rbx = t17;

    // 0x1809d5603: neg rsi
    rsi = t18;

    // 0x1809d5606: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4833;

    // 0x1809d560d: mov rdi, r13
    rdi = v5808;

    // 0x1809d5610: or rdi, qword ptr [rbp - 0x78]
    rdi = v5076;

    // 0x1809d5614: or rdi, rdx
    rdi = v5570;

    // 0x1809d5617: add r9, rax
    r9 = t19;

    // 0x1809d561a: neg rax
    rax = t20;

    // 0x1809d5621: add rcx, r10
    rcx = t21;

    // 0x1809d5624: neg r10
    r10 = t22;

    // 0x1809d562b: or rdi, r11
    rdi = v5734;

    // 0x1809d5632: add rsi, rbx
    rsi = v5792;

    // 0x1809d5635: add rax, r9
    rax = v5826;

    // 0x1809d5638: add r10, rcx
    r10 = v5846;

    // 0x1809d563b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4291;

    // 0x1809d5649: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5175;

    // 0x1809d5650: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5207;

    // 0x1809d5657: sub rdx, r9
    rdx = v5910;

    // 0x1809d565a: mov rbx, r8
    rbx = v5613;

    // 0x1809d566e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1809d5684: setne al
    rax = t23;

    // 0x1809d5687: or al, r11b
    rax = t23;

    // 0x1809d568a: and al, r8b
    rax = t24;

    // 0x1809d5690: or rax, rdi
    rax = v5866;

    // 0x1809d5697: add rax, r9
    rax = v5912;

    // 0x1809d56ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5119;

    // 0x1809d56fb: add rsi, qword ptr [rbp - 0x130]
    rsi = t25;

    // 0x1809d570f: add rsi, rdx
    rsi = t26;

    // 0x1809d572b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3085;

    // 0x1809d5735: mov r9d, esi
    r9 = t27;

    // 0x1809d5738: sub r9d, r8d
    r9 = t28;

    // 0x1809d577b: shr rsi, 0x20
    rsi = t29;

    // 0x1809d577f: sub esi, edi
    rsi = t30;

    // 0x1809d57a7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5119;

    // 0x1809d57b5: mov r12, qword ptr [rbp - 0x138]
    r12 = v2792;

    // 0x1809d5835: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3908;

    // 0x1809d5858: add rdx, rsi
    rdx = v6603;

    // 0x1809d585b: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6605;

    // 0x1809d5875: sub rsi, rdi
    rsi = v6617;

    // 0x1809d588a: sub rsi, r8
    rsi = v6639;

    // 0x1809d589e: sub rsi, r9
    rsi = v6661;

    // 0x1809d58b3: sub rsi, r10
    rsi = v6683;

    // 0x1809d58c8: add rax, r12
    rax = v6419;

    // 0x1809d58ce: add rax, rdi
    rax = v6735;

    // 0x1809d58d1: add rax, r8
    rax = v6743;

    // 0x1809d58d4: add rax, r9
    rax = v6751;

    // 0x1809d58d7: add rax, r10
    rax = v6759;

    // 0x1809d58da: add rax, r11
    rax = v6767;

    // 0x1809d58ee: mov r12, rcx
    r12 = v5942;

    // 0x1809d58f8: pop rbp
    rbp = v2057;

    // 0x1803b2dfb: mov rsp, r12
    rsp = v6801;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5877;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5885;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5893;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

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
    rsi = v6017;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6845;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6843;

    // 0x18000fb89: mov rdx, r8
    rdx = v6835;

    // 0x18000fb8c: imul rdx, rax
    rdx = t31;

    // 0x18000fb90: mov r10, rdx
    r10 = v6951;

    // 0x18000fb93: shr r10, 0x20
    r10 = t32;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6951;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t33;

    // 0x18000fb9e: shr r10, cl
    r10 = t34;

    // 0x18000fba1: xor r10, rdx
    r10 = t35;

    // 0x18000fba4: imul r10, rax
    r10 = t36;

    // 0x18000fba8: xor r10, r8
    r10 = t37;

    // 0x18000fbb5: imul rax, r10
    rax = t38;

    // 0x18000fbc3: xor rcx, rax
    rcx = t39;

    // 0x18000fbd0: imul rax, r10
    rax = t40;

    // 0x18000fbde: xor r8, rax
    r8 = t41;

    // 0x18000fbeb: imul rax, r10
    rax = t42;

    // 0x18000fbf9: xor rsi, rax
    rsi = t43;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7006;

    // 0x18000fc04: mov rax, r10
    rax = v7043;

    // 0x18000fc07: mul r9
    rax = t44;
    rdx = t45;

    // 0x18000fc0a: div r11
    rax = t46;
    rdx = t47;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t48;
    *(uint8_t*)0x7fff001fee4e = t49;
    *(uint8_t*)0x7fff001fee4d = t50;
    *(uint8_t*)0x7fff001fee4c = t51;
    *(uint8_t*)0x7fff001fee4b = t52;
    *(uint8_t*)0x7fff001fee4a = t53;
    *(uint8_t*)0x7fff001fee49 = t54;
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
    *(uint8_t*)0x7fff001fee7f = t55;
    *(uint8_t*)0x7fff001fee7e = t56;
    *(uint8_t*)0x7fff001fee7d = t57;
    *(uint8_t*)0x7fff001fee7c = t58;
    *(uint8_t*)0x7fff001fee7b = t59;
    *(uint8_t*)0x7fff001fee7a = t60;
    *(uint8_t*)0x7fff001fee79 = t61;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t62;
    *(uint8_t*)0x7fff001fee26 = t63;
    *(uint8_t*)0x7fff001fee25 = t64;
    *(uint8_t*)0x7fff001fee24 = t65;
    *(uint8_t*)0x7fff001fee23 = t66;
    *(uint8_t*)0x7fff001fee22 = t67;
    *(uint8_t*)0x7fff001fee21 = t68;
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
    *(uint8_t*)0x7fff001feebf = t69;
    *(uint8_t*)0x7fff001feebe = t70;
    *(uint8_t*)0x7fff001feebd = t71;
    *(uint8_t*)0x7fff001feebc = t72;
    *(uint8_t*)0x7fff001feebb = t73;
    *(uint8_t*)0x7fff001feeba = t74;
    *(uint8_t*)0x7fff001feeb9 = t75;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t76;
    *(uint8_t*)0x7fff001feec6 = t77;
    *(uint8_t*)0x7fff001feec5 = t78;
    *(uint8_t*)0x7fff001feec4 = t79;
    *(uint8_t*)0x7fff001feec3 = t80;
    *(uint8_t*)0x7fff001feec2 = t81;
    *(uint8_t*)0x7fff001feec1 = t82;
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
    *(uint8_t*)0x7fff001feee7 = t83;
    *(uint8_t*)0x7fff001feee6 = t84;
    *(uint8_t*)0x7fff001feee5 = t85;
    *(uint8_t*)0x7fff001feee4 = t86;
    *(uint8_t*)0x7fff001feee3 = t87;
    *(uint8_t*)0x7fff001feee2 = t88;
    *(uint8_t*)0x7fff001feee1 = t89;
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
    *(uint8_t*)0x7fff001feeff = t90;
    *(uint8_t*)0x7fff001feefe = t91;
    *(uint8_t*)0x7fff001feefd = t92;
    *(uint8_t*)0x7fff001feefc = t93;
    *(uint8_t*)0x7fff001feefb = t94;
    *(uint8_t*)0x7fff001feefa = t95;
    *(uint8_t*)0x7fff001feef9 = t96;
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
    *(uint8_t*)0x7fff001fef0f = t97;
    *(uint8_t*)0x7fff001fef0e = t98;
    *(uint8_t*)0x7fff001fef0d = t99;
    *(uint8_t*)0x7fff001fef0c = t100;
    *(uint8_t*)0x7fff001fef0b = t101;
    *(uint8_t*)0x7fff001fef0a = t102;
    *(uint8_t*)0x7fff001fef09 = t103;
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
    *(uint8_t*)0x7fff001fef37 = t104;
    *(uint8_t*)0x7fff001fef36 = t105;
    *(uint8_t*)0x7fff001fef35 = t106;
    *(uint8_t*)0x7fff001fef34 = t107;
    *(uint8_t*)0x7fff001fef33 = t108;
    *(uint8_t*)0x7fff001fef32 = t109;
    *(uint8_t*)0x7fff001fef31 = t110;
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
    *(uint8_t*)0x7fff001fef67 = t111;
    *(uint8_t*)0x7fff001fef66 = t112;
    *(uint8_t*)0x7fff001fef65 = t113;
    *(uint8_t*)0x7fff001fef64 = t114;
    *(uint8_t*)0x7fff001fef63 = t115;
    *(uint8_t*)0x7fff001fef62 = t116;
    *(uint8_t*)0x7fff001fef61 = t117;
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
    *(uint8_t*)0x7fff001fef7f = t118;
    *(uint8_t*)0x7fff001fef7e = t119;
    *(uint8_t*)0x7fff001fef7d = t120;
    *(uint8_t*)0x7fff001fef7c = t121;
    *(uint8_t*)0x7fff001fef7b = t122;
    *(uint8_t*)0x7fff001fef7a = t123;
    *(uint8_t*)0x7fff001fef79 = t124;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t125;
    *(uint8_t*)0x7fff001fefbe = t126;
    *(uint8_t*)0x7fff001fefbd = t127;
    *(uint8_t*)0x7fff001fefbc = t128;
    *(uint8_t*)0x7fff001fefbb = t129;
    *(uint8_t*)0x7fff001fefba = t130;
    *(uint8_t*)0x7fff001fefb9 = t131;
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

    // 0x1803bd14f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812334f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181233503: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809d4bfa: push rbp
    *(uint8_t*)0x7fff001fee37 = t125;
    *(uint8_t*)0x7fff001fee36 = t126;
    *(uint8_t*)0x7fff001fee35 = t127;
    *(uint8_t*)0x7fff001fee34 = t128;
    *(uint8_t*)0x7fff001fee33 = t129;
    *(uint8_t*)0x7fff001fee32 = t130;
    *(uint8_t*)0x7fff001fee31 = t131;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809d4c0a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1809d4c30: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb148e73f934b366;

    // 0x1809d4c41: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t132;
    *(uint8_t*)0x7fff001fed06 = t133;
    *(uint8_t*)0x7fff001fed05 = t134;
    *(uint8_t*)0x7fff001fed04 = t135;
    *(uint8_t*)0x7fff001fed03 = t136;
    *(uint8_t*)0x7fff001fed02 = t137;
    *(uint8_t*)0x7fff001fed01 = t138;
    *(uint64_t*)0x7fff001fed00 = v2832;

    // 0x1809d4c54: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1e34d73e0d637276;

    // 0x1809d4c5a: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1809d4c67: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1e34d73e0d637275;

    // 0x1809d4c6d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1809d4ccc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2991;

    // 0x1809d4cf7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x98;
    *(uint8_t*)0x7fff001fee0e = 0x5;
    *(uint8_t*)0x7fff001fee0d = 0x5e;
    *(uint8_t*)0x7fff001fee0c = 0x1c;
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1809d4d07: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7df136b7800fa8ee;

    // 0x1809d4d27: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1809d4db1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4dbb: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1809d4dce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3129;

    // 0x1809d4df7: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf4;
    *(uint8_t*)0x7fff001fed16 = 0xbe;
    *(uint8_t*)0x7fff001fed15 = 0x87;
    *(uint8_t*)0x7fff001fed14 = 0xb6;
    *(uint8_t*)0x7fff001fed13 = 0xf3;
    *(uint8_t*)0x7fff001fed12 = 0xc;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v3258;

    // 0x1809d4e0a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4e13: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1809d4e55: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d4e60: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1809d4e65: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3488;

    // 0x1809d4f57: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3771;

    // 0x1809d4f61: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3085;

    // 0x1809d4f6e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x1809d4fb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb34597204f2b598;

    // 0x1809d4fc3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3908;

    // 0x1809d5034: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4047;

    // 0x1809d505b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x3;
    *(uint8_t*)0x7fff001fed26 = 0xcc;
    *(uint8_t*)0x7fff001fed25 = 0xd4;
    *(uint8_t*)0x7fff001fed24 = 0x8d;
    *(uint8_t*)0x7fff001fed23 = 0x64;
    *(uint8_t*)0x7fff001fed22 = 0xe4;
    *(uint8_t*)0x7fff001fed21 = 0x9c;
    *(uint64_t*)0x7fff001fed20 = v4090;

    // 0x1809d5068: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1809d50ae: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x5b;
    *(uint8_t*)0x7fff001fed2e = 0xc0;
    *(uint8_t*)0x7fff001fed2d = 0x3d;
    *(uint8_t*)0x7fff001fed2c = 0x51;
    *(uint8_t*)0x7fff001fed2b = 0xc0;
    *(uint8_t*)0x7fff001fed2a = 0xab;
    *(uint8_t*)0x7fff001fed29 = 0xd7;
    *(uint64_t*)0x7fff001fed28 = v4195;

    // 0x1809d50ba: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1809d50fb: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0x6b;
    *(uint8_t*)0x7fff001fed3d = 0xac;
    *(uint8_t*)0x7fff001fed3c = 0xef;
    *(uint8_t*)0x7fff001fed3b = 0xda;
    *(uint8_t*)0x7fff001fed3a = 0x11;
    *(uint8_t*)0x7fff001fed39 = 0xd0;
    *(uint64_t*)0x7fff001fed38 = v4291;

    // 0x1809d5108: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1809d5137: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4369;

    // 0x1809d5145: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x22;
    *(uint8_t*)0x7fff001fed36 = 0x15;
    *(uint8_t*)0x7fff001fed35 = 0xac;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x27;
    *(uint8_t*)0x7fff001fed32 = 0xe2;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v4398;

    // 0x1809d521d: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x4b;
    *(uint8_t*)0x7fff001fed96 = 0xd1;
    *(uint8_t*)0x7fff001fed95 = 0x9b;
    *(uint8_t*)0x7fff001fed94 = 0x65;
    *(uint8_t*)0x7fff001fed93 = 0x94;
    *(uint8_t*)0x7fff001fed92 = 0x4d;
    *(uint8_t*)0x7fff001fed91 = 0xe6;
    *(uint64_t*)0x7fff001fed90 = v4034;

    // 0x1809d5234: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4677;

    // 0x1809d5283: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x240f71d729d230bf;

    // 0x1809d52b8: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4833;

    // 0x1809d52c9: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x96;
    *(uint8_t*)0x7fff001fed46 = 0x9;
    *(uint8_t*)0x7fff001fed45 = 0x2e;
    *(uint8_t*)0x7fff001fed44 = 0xcd;
    *(uint8_t*)0x7fff001fed43 = 0x2;
    *(uint8_t*)0x7fff001fed42 = 0x74;
    *(uint8_t*)0x7fff001fed41 = 0x2;
    *(uint64_t*)0x7fff001fed40 = v4862;

    // 0x1809d52d3: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x5f;
    *(uint8_t*)0x7fff001fedae = 0xb9;
    *(uint8_t*)0x7fff001fedad = 0x5;
    *(uint8_t*)0x7fff001fedac = 0xa6;
    *(uint8_t*)0x7fff001fedab = 0x2f;
    *(uint8_t*)0x7fff001fedaa = 0xa9;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v4456;

    // 0x1809d52dd: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4694;

    // 0x1809d5350: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5032;

    // 0x1809d5374: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5076;

    // 0x1809d538c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaa83879d9d5e01d3;

    // 0x1809d5396: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x21;
    *(uint8_t*)0x7fff001fee26 = 0xc;
    *(uint8_t*)0x7fff001fee25 = 0xac;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0xe8;
    *(uint8_t*)0x7fff001fee22 = 0x46;
    *(uint8_t*)0x7fff001fee21 = 0x87;
    *(uint64_t*)0x7fff001fee20 = v5119;

    // 0x1809d53a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t139;
    *(uint8_t*)0x7fff001fed8e = t140;
    *(uint8_t*)0x7fff001fed8d = t141;
    *(uint8_t*)0x7fff001fed8c = t142;
    *(uint8_t*)0x7fff001fed8b = t143;
    *(uint8_t*)0x7fff001fed8a = t144;
    *(uint8_t*)0x7fff001fed89 = t145;
    *(uint64_t*)0x7fff001fed88 = v5134;

    // 0x1809d53ad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t146;
    *(uint8_t*)0x7fff001fed7e = t147;
    *(uint8_t*)0x7fff001fed7d = t148;
    *(uint8_t*)0x7fff001fed7c = t149;
    *(uint8_t*)0x7fff001fed7b = t150;
    *(uint8_t*)0x7fff001fed7a = t151;
    *(uint8_t*)0x7fff001fed79 = t152;
    *(uint64_t*)0x7fff001fed78 = v5147;

    // 0x1809d53bb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t153;
    *(uint8_t*)0x7fff001fed6e = t154;
    *(uint8_t*)0x7fff001fed6d = t155;
    *(uint8_t*)0x7fff001fed6c = t156;
    *(uint8_t*)0x7fff001fed6b = t157;
    *(uint8_t*)0x7fff001fed6a = t158;
    *(uint8_t*)0x7fff001fed69 = t159;
    *(uint64_t*)0x7fff001fed68 = v5160;

    // 0x1809d53d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t160;
    *(uint8_t*)0x7fff001fed56 = t161;
    *(uint8_t*)0x7fff001fed55 = t162;
    *(uint8_t*)0x7fff001fed54 = t163;
    *(uint8_t*)0x7fff001fed53 = t164;
    *(uint8_t*)0x7fff001fed52 = t165;
    *(uint8_t*)0x7fff001fed51 = t166;
    *(uint64_t*)0x7fff001fed50 = v5175;

    // 0x1809d53e5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5190;

    // 0x1809d53fe: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5207;

    // 0x1809d540c: mov dword ptr [rbp - 0x34], r11d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1809d5447: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5275;

    // 0x1809d5460: mov byte ptr [r11 + rcx], r13b
    *(uint8_t*)0x7fff001fecf0 = 0x12;

    // 0x1809d547b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3dfe6a5ff2047bdc;

    // 0x1809d5485: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1809d54c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7102b5948105be53;

    // 0x1809d554f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5570;

    // 0x1809d5556: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xc4;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xa0;
    *(uint8_t*)0x7fff001fee04 = 0x26;
    *(uint8_t*)0x7fff001fee03 = 0xdc;
    *(uint8_t*)0x7fff001fee02 = 0x3c;
    *(uint8_t*)0x7fff001fee01 = 0x98;
    *(uint64_t*)0x7fff001fee00 = v5592;

    // 0x1809d5672: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = 0xc4;
    *(uint8_t*)0x7fff001fee46 = 0x75;
    *(uint8_t*)0x7fff001fee45 = 0xa0;
    *(uint8_t*)0x7fff001fee44 = 0x26;
    *(uint8_t*)0x7fff001fee43 = 0xdc;
    *(uint8_t*)0x7fff001fee42 = 0x3c;
    *(uint8_t*)0x7fff001fee41 = 0x98;
    *(uint64_t*)0x7fff001fee40 = v5592;

    // 0x1809d5675: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t167;
    *(uint8_t*)0x7fff001fee7e = t168;
    *(uint8_t*)0x7fff001fee7d = t169;
    *(uint8_t*)0x7fff001fee7c = t170;
    *(uint8_t*)0x7fff001fee7b = t171;
    *(uint8_t*)0x7fff001fee7a = t172;
    *(uint8_t*)0x7fff001fee79 = t173;
    *(uint64_t*)0x7fff001fee78 = v5877;

    // 0x1809d5679: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t174;
    *(uint8_t*)0x7fff001feebe = t175;
    *(uint8_t*)0x7fff001feebd = t176;
    *(uint8_t*)0x7fff001feebc = t177;
    *(uint8_t*)0x7fff001feebb = t178;
    *(uint8_t*)0x7fff001feeba = t179;
    *(uint8_t*)0x7fff001feeb9 = t180;
    *(uint64_t*)0x7fff001feeb8 = v5885;

    // 0x1809d567d: mov qword ptr [rcx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t181;
    *(uint8_t*)0x7fff001feec6 = t182;
    *(uint8_t*)0x7fff001feec5 = t183;
    *(uint8_t*)0x7fff001feec4 = t184;
    *(uint8_t*)0x7fff001feec3 = t185;
    *(uint8_t*)0x7fff001feec2 = t186;
    *(uint8_t*)0x7fff001feec1 = t187;
    *(uint64_t*)0x7fff001feec0 = v5893;

    // 0x1809d569a: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6017;

    // 0x1809d5735: mov r9d, esi
    *(bytes<0>*)<sym> = t188;

    // 0x1809d5738: sub r9d, r8d
    *(bytes<0>*)<sym> = t189;

    // 0x1809d5757: mov dword ptr [rcx + 0x198], r8d
    *(uint8_t*)0x7fff001fefdb = 0x6;
    *(uint8_t*)0x7fff001fefda = 0x4f;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint32_t*)0x7fff001fefd8 = 0x64fa7e1;

    // 0x1809d577f: sub esi, edi
    *(bytes<0>*)<sym> = t190;

    // 0x1809d5797: mov dword ptr [rcx + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = 0x72;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0xc3;
    *(uint8_t*)0x7fff001fefdc = 0x64;
    *(uint32_t*)0x7fff001fefdc = 0x720cc364;

    // 0x1809d57e2: mov dword ptr [rcx + 0x1a0], ebx
    *(uint32_t*)0x7fff001fefe0 = 0x15921d96;

    // 0x1809d5804: mov dword ptr [rcx + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x84533c47;

    // 0x1809d5817: mov dword ptr [rcx + 0x1a8], 0x59002c17
    *(uint32_t*)0x7fff001fefe8 = 0x59002c17;

    // 0x1809d5824: mov qword ptr [rcx + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v6570;

    // 0x1803b2dfe: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2e03;

    // 0x1803b2e0b: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2e10;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v6871;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t191;
    *(uint8_t*)0x7fff001fefee = t192;
    *(uint8_t*)0x7fff001fefed = t193;
    *(uint8_t*)0x7fff001fefeb = t194;
    *(uint8_t*)0x7fff001fefea = t195;
    *(uint8_t*)0x7fff001fefe9 = t196;
    *(uint64_t*)0x7fff001fefe8 = v6829;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t197;
    *(uint8_t*)0x7fff001fefe6 = t198;
    *(uint8_t*)0x7fff001fefe5 = t199;
    *(uint8_t*)0x7fff001fefe4 = t200;
    *(uint8_t*)0x7fff001fefe3 = t201;
    *(uint8_t*)0x7fff001fefe2 = t202;
    *(uint8_t*)0x7fff001fefe1 = t203;
    *(uint64_t*)0x7fff001fefe0 = v6863;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t204;
```
