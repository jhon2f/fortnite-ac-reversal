# Devirtualized pseudocode — chain driver_14047261a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047261a` |
| seed | `0x71975e27027af548` |
| insns_emulated | `4000` |
| expected_insns | `794` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1e22dfc3fe6e204f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 756 |
| raw mem_writes | 7266 |
| stmts after lifting | 8022 |
| constant-only writes before fold | 7486 |
| constant-only writes after fold  | 7486 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 6868 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1e22dfc3fe6e07bf
   rcx = 0x0
   rdx = 0x14022a0ee
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1e22dfc3fe6e2051
```

## CSE common sub-expressions

```
    t1 = (v4990 ^ v4986)
    t2 = (v4992 * v4986)
    t3 = (v5003 >> 0x3c)
    t4 = (v5012 >> 0x20)
    t5 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
    t6 = (v5030 ^ v5028)
    t7 = (v5034 * v5028)
    t8 = (v5045 >> 0x3c)
    t9 = (v5054 >> 0x20)
   t10 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t11 = (v5021 ^ v4999)
   t12 = (v5070 * v4986)
   t13 = (v5063 ^ v5041)
   t14 = (v5081 * v5028)
   t15 = (v5088 ^ v5077)
   t16 = (v5099 ^ v5092)
   t17 = (v5110 ^ v5108)
   t18 = (v5112 * v5108)
   t19 = (v5123 >> 0x3c)
   t20 = (v5132 >> 0x20)
   t21 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
   t22 = (v5141 ^ v5119)
   t23 = (v5148 * v5108)
   t24 = (v5155 ^ v5077)
   t25 = (v5166 ^ v5159)
   t26 = (v5168 | v5101)
   t27 = concat(extract<63:8>(v5203), ((v5208 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5203), 0x0)
   t29 = (v5221 ^ v5219)
   t30 = (v5234 * v5219)
   t31 = (v5245 >> 0x3c)
   t32 = (v5254 >> 0x20)
   t33 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t34 = (v5263 ^ v5241)
   t35 = (v5270 * v5219)
   t36 = (v5277 ^ v5077)
   t37 = concat(0x0, ((v5296 == 1) ? 0x1 : 0x0))
   t38 = (v5313 ^ v5311)
   t39 = (v5315 * v5311)
   t40 = (v5326 >> 0x3c)
   t41 = (v5335 >> 0x20)
   t42 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t43 = (v5344 ^ v5322)
   t44 = (v5351 * v5311)
   t45 = (v5358 ^ v5077)
   t46 = (v5406 + v5398)
   t47 = (v5463 * v5465)
   t48 = (v5467 - v5471)
   t49 = (v5504 * v5465)
   t50 = (v5506 - v5487)
   t51 = (v5465 - v5487)
   t52 = (v5587 * v5589)
   t53 = (v5591 + v5597)
   t54 = (v5613 * v5589)
   t55 = (v5615 + v5597)
   t56 = (v5597 + v5589)
   t57 = (v5781 * v5783)
   t58 = (v5785 + v5793)
   t59 = (v5809 * v5783)
   t60 = (v5811 + v5793)
   t61 = (v5793 + v5783)
   t62 = (v5801 - v5833)
   t63 = (v5815 - v5833)
   t64 = (v5823 - v5833)
   t65 = (v6221 * v6223)
   t66 = (v6225 + v6233)
   t67 = (v6249 * v6223)
   t68 = (v6251 + v6233)
   t69 = (v6233 + v6223)
   t70 = (v6241 - v6275)
   t71 = (v6255 - v6275)
   t72 = (v6263 - v6275)
   t73 = (v6570 + v5362)
   t74 = extract<63:56>(v2048)
   t75 = extract<55:48>(v2048)
   t76 = extract<47:40>(v2048)
   t77 = extract<39:32>(v2048)
   t78 = extract<31:24>(v2048)
   t79 = extract<23:16>(v2048)
   t80 = extract<15:8>(v2048)
   t81 = extract<63:56>(v2050)
   t82 = extract<55:48>(v2050)
   t83 = extract<47:40>(v2050)
   t84 = extract<39:32>(v2050)
   t85 = extract<31:24>(v2050)
   t86 = extract<23:16>(v2050)
   t87 = extract<15:8>(v2050)
   t88 = extract<63:56>(v2054)
   t89 = extract<55:48>(v2054)
   t90 = extract<47:40>(v2054)
   t91 = extract<39:32>(v2054)
   t92 = extract<31:24>(v2054)
   t93 = extract<23:16>(v2054)
   t94 = extract<15:8>(v2054)
   t95 = extract<63:56>(v2058)
   t96 = extract<55:48>(v2058)
   t97 = extract<47:40>(v2058)
   t98 = extract<39:32>(v2058)
   t99 = extract<31:24>(v2058)
  t100 = extract<23:16>(v2058)
  t101 = extract<15:8>(v2058)
  t102 = extract<63:56>(v2056)
  t103 = extract<55:48>(v2056)
  t104 = extract<47:40>(v2056)
  t105 = extract<39:32>(v2056)
  t106 = extract<31:24>(v2056)
  t107 = extract<23:16>(v2056)
  t108 = extract<15:8>(v2056)
  t109 = extract<63:56>(v2051)
  t110 = extract<55:48>(v2051)
  t111 = extract<47:40>(v2051)
  t112 = extract<39:32>(v2051)
  t113 = extract<31:24>(v2051)
  t114 = extract<23:16>(v2051)
  t115 = extract<15:8>(v2051)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2055)
  t124 = extract<55:48>(v2055)
  t125 = extract<47:40>(v2055)
  t126 = extract<39:32>(v2055)
  t127 = extract<31:24>(v2055)
  t128 = extract<23:16>(v2055)
  t129 = extract<15:8>(v2055)
  t130 = extract<63:56>(v2057)
  t131 = extract<55:48>(v2057)
  t132 = extract<47:40>(v2057)
  t133 = extract<39:32>(v2057)
  t134 = extract<31:24>(v2057)
  t135 = extract<23:16>(v2057)
  t136 = extract<15:8>(v2057)
  t137 = extract<63:56>(v2403)
  t138 = extract<55:48>(v2403)
  t139 = extract<47:40>(v2403)
  t140 = extract<39:32>(v2403)
  t141 = extract<31:24>(v2403)
  t142 = extract<23:16>(v2403)
  t143 = extract<15:8>(v2403)
  t144 = extract<63:56>(v2059)
  t145 = extract<55:48>(v2059)
  t146 = extract<47:40>(v2059)
  t147 = extract<39:32>(v2059)
  t148 = extract<31:24>(v2059)
  t149 = extract<23:16>(v2059)
  t150 = extract<15:8>(v2059)
  t151 = extract<63:56>(v2049)
  t152 = extract<55:48>(v2049)
  t153 = extract<47:40>(v2049)
  t154 = extract<39:32>(v2049)
  t155 = extract<31:24>(v2049)
  t156 = extract<23:16>(v2049)
  t157 = extract<15:8>(v2049)
  t158 = extract<63:56>(v3751)
  t159 = extract<55:48>(v3751)
  t160 = extract<47:40>(v3751)
  t161 = extract<39:32>(v3751)
  t162 = extract<31:24>(v3751)
  t163 = extract<23:16>(v3751)
  t164 = extract<15:8>(v3751)
  t165 = extract<63:56>(v3764)
  t166 = extract<55:48>(v3764)
  t167 = extract<47:40>(v3764)
  t168 = extract<39:32>(v3764)
  t169 = extract<31:24>(v3764)
  t170 = extract<23:16>(v3764)
  t171 = extract<15:8>(v3764)
  t172 = extract<63:56>(v3790)
  t173 = extract<55:48>(v3790)
  t174 = extract<47:40>(v3790)
  t175 = extract<39:32>(v3790)
  t176 = extract<31:24>(v3790)
  t177 = extract<23:16>(v3790)
  t178 = extract<15:8>(v3790)
  t179 = extract<63:56>(v3803)
  t180 = extract<55:48>(v3803)
  t181 = extract<47:40>(v3803)
  t182 = extract<39:32>(v3803)
  t183 = extract<31:24>(v3803)
  t184 = extract<23:16>(v3803)
  t185 = extract<15:8>(v3803)
  t186 = extract<63:56>(v5032)
  t187 = extract<55:48>(v5032)
  t188 = extract<47:40>(v5032)
  t189 = extract<39:32>(v5032)
  t190 = extract<31:24>(v5032)
  t191 = extract<23:16>(v5032)
  t192 = extract<15:8>(v5032)
  t193 = (v5281 - v5288)
  t194 = extract<63:56>(v5362)
  t195 = extract<55:48>(v5362)
  t196 = extract<47:40>(v5362)
  t197 = extract<39:32>(v5362)
  t198 = extract<31:24>(v5362)
  t199 = extract<23:16>(v5362)
  t200 = extract<15:8>(v5362)
  t201 = extract<63:56>(v5557)
  t202 = extract<55:48>(v5557)
  t203 = extract<47:40>(v5557)
  t204 = extract<39:32>(v5557)
  t205 = extract<31:24>(v5557)
  t206 = extract<23:16>(v5557)
  t207 = extract<15:8>(v5557)
  t208 = extract<63:56>(v6116)
  t209 = extract<55:48>(v6116)
  t210 = extract<47:40>(v6116)
  t211 = extract<39:32>(v6116)
  t212 = extract<31:24>(v6116)
  t213 = extract<23:16>(v6116)
  t214 = extract<15:8>(v6116)
  t215 = extract<63:56>(v6202)
  t216 = extract<55:48>(v6202)
  t217 = extract<47:40>(v6202)
  t218 = extract<39:32>(v6202)
  t219 = extract<31:24>(v6202)
  t220 = extract<23:16>(v6202)
  t221 = extract<15:8>(v6202)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c86f51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14067c8d0: mov rbp, rsp
    rbp = v2770;

    // 0x14067c8da: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14067c8e2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14067c945: mov r10, r9
    r10 = v2864;

    // 0x14067c97d: mov rax, r9
    rax = v2864;

    // 0x14067c9de: sub rcx, r11
    rcx = v3100;

    // 0x14067c9e1: add r11, r8
    r11 = v3030;

    // 0x14067c9e8: add r11, rcx
    r11 = v3116;

    // 0x14067c9eb: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14067c9f8: mov r8, rax
    r8 = v3136;

    // 0x14067c9fe: mov rsi, rax
    rsi = v3136;

    // 0x14067ca22: mov r15, r14
    r15 = v3192;

    // 0x14067ca33: mov rdx, rax
    rdx = v3213;

    // 0x14067ca3a: mov rcx, rsi
    rcx = v3149;

    // 0x14067ca57: add r15, r13
    r15 = v3255;

    // 0x14067ca5e: add rdx, r15
    rdx = v3266;

    // 0x14067ca9f: mov r14, rax
    r14 = v3298;

    // 0x14067caa6: mov rbx, r12
    rbx = v2673;

    // 0x14067cb58: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x14067cb6f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2847;

    // 0x14067cb77: add rcx, rdx
    rcx = v3666;

    // 0x14067cb81: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x14067cb88: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x14067cb90: mov rax, qword ptr [rbx + 0x30]
    rax = v2050;

    // 0x14067cb9b: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x14067cba6: mov rax, qword ptr [rbx + 0xe8]
    rax = v2051;

    // 0x14067cbb4: mov rax, qword ptr [rbx + 0x158]
    rax = v2059;

    // 0x14067cbc2: mov r13, qword ptr [rbx + 0x170]
    r13 = v2049;

    // 0x14067cbfb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2978;

    // 0x14067cc2f: mov r9, r11
    r9 = v3946;

    // 0x14067cc38: imul r9, rax
    r9 = v3950;

    // 0x14067cc47: mov rdx, r10
    rdx = v3981;

    // 0x14067cc72: mov rcx, r11
    rcx = v3946;

    // 0x14067cc78: imul rcx, rax
    rcx = v4070;

    // 0x14067cc8d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3136;

    // 0x14067cc91: mov rax, r8
    rax = v4095;

    // 0x14067cc94: xor rax, rdx
    rax = v4093;

    // 0x14067cc9b: mov rcx, rax
    rcx = v4106;

    // 0x14067cca2: mov rsi, rax
    rsi = v4106;

    // 0x14067ccaf: mov r10, rsi
    r10 = v4135;

    // 0x14067ccbc: mov rdi, r8
    rdi = v4095;

    // 0x14067ccbf: xor rdi, rsi
    rdi = v4144;

    // 0x14067ccc6: mov rcx, rdi
    rcx = v4155;

    // 0x14067cccd: mov rax, rdi
    rax = v4155;

    // 0x14067ccec: mov rsi, r8
    rsi = v4095;

    // 0x14067ccef: xor rsi, rdx
    rsi = v4199;

    // 0x14067ccf6: mov rcx, rsi
    rcx = v4210;

    // 0x14067ccfd: mov rdi, rsi
    rdi = v4210;

    // 0x14067cd28: mov rdi, r8
    rdi = v4095;

    // 0x14067cd2b: mov rbx, r8
    rbx = v4095;

    // 0x14067cd2e: xor rdi, rdx
    rdi = v4266;

    // 0x14067cd35: mov rcx, rdi
    rcx = v4279;

    // 0x14067cd3c: mov r8, rdi
    r8 = v4279;

    // 0x14067cd5d: mov rdx, r10
    rdx = v4184;

    // 0x14067cd89: mov rdi, rbx
    rdi = v4270;

    // 0x14067cd8c: xor rdi, rsi
    rdi = v4381;

    // 0x14067cd93: mov rcx, rdi
    rcx = v4392;

    // 0x14067cd9a: mov r8, rdi
    r8 = v4392;

    // 0x14067cdc9: mov r11, rax
    r11 = v4455;

    // 0x14067cdda: mov rax, rcx
    rax = v4449;

    // 0x14067cddd: mov rdi, rcx
    rdi = v4449;

    // 0x14067cde0: xor rdi, rsi
    rdi = v4475;

    // 0x14067cde7: mov rcx, rdi
    rcx = v4488;

    // 0x14067cdee: mov rdx, rdi
    rdx = v4488;

    // 0x14067ce02: mov r9, rax
    r9 = v4477;

    // 0x14067ce05: mov rbx, rax
    rbx = v4477;

    // 0x14067ce08: xor r9, r8
    r9 = v4517;

    // 0x14067ce0f: mov rcx, r9
    rcx = v4530;

    // 0x14067ce16: mov rax, r9
    rax = v4530;

    // 0x14067ce3e: mov r8, rcx
    r8 = v4590;

    // 0x14067ce52: mov r9, rbx
    r9 = v4521;

    // 0x14067ce55: mov rsi, rbx
    rsi = v4521;

    // 0x14067ce58: xor rsi, rdx
    rsi = v4610;

    // 0x14067ce5f: mov rcx, rsi
    rcx = v4623;

    // 0x14067ce66: mov rdi, rsi
    rdi = v4623;

    // 0x14067ce92: mov rsi, r12
    rsi = v3713;

    // 0x14067cea4: sub rbx, r10
    rbx = v4705;

    // 0x14067ceb2: mov rcx, r8
    rcx = v4597;

    // 0x14067cec8: mov r8, r9
    r8 = v4612;

    // 0x14067cecb: mov r11, r9
    r11 = v4612;

    // 0x14067ced2: xor r8, rdi
    r8 = v4750;

    // 0x14067ced9: mov rcx, r8
    rcx = v4774;

    // 0x14067cee0: mov r9, r8
    r9 = v4774;

    // 0x14067cf13: mov r8, rsi
    r8 = v4847;

    // 0x14067cf24: mov rdi, r11
    rdi = v4754;

    // 0x14067cf27: xor rdi, rdx
    rdi = v4867;

    // 0x14067cf2e: mov rcx, rdi
    rcx = v4878;

    // 0x14067cf35: mov rsi, rdi
    rsi = v4878;

    // 0x14067cf4d: add rbx, r10
    rbx = v4690;

    // 0x14067cf50: mov rcx, rsi
    rcx = v4918;

    // 0x14067cf53: sub rcx, rbx
    rcx = v4944;

    // 0x14067cf71: sub r9, rbx
    r9 = v4968;

    // 0x14067cf74: sub r9, rsi
    r9 = v4970;

    // 0x14067cf81: mov rax, r13
    rax = v3816;

    // 0x14067cf84: mov r8, r13
    r8 = v3816;

    // 0x14067cf87: xor r8, rdi
    r8 = t1;

    // 0x14067cf8a: imul r8, rdi
    r8 = t2;

    // 0x14067cf8e: mov rcx, r8
    rcx = v4999;

    // 0x14067cf91: shr rcx, 0x3c
    rcx = t3;

    // 0x14067cf95: mov r13, r8
    r13 = v4999;

    // 0x14067cf98: shr r13, 0x20
    r13 = t4;

    // 0x14067cf9c: shr r13, cl
    r13 = t5;

    // 0x14067cfa9: mov rdx, rax
    rdx = v4988;

    // 0x14067cfac: mov r11, rax
    r11 = v4988;

    // 0x14067cfaf: xor rdx, r10
    rdx = t6;

    // 0x14067cfb2: imul rdx, r10
    rdx = t7;

    // 0x14067cfb6: mov rcx, rdx
    rcx = v5041;

    // 0x14067cfb9: shr rcx, 0x3c
    rcx = t8;

    // 0x14067cfbd: mov rax, rdx
    rax = v5041;

    // 0x14067cfc0: shr rax, 0x20
    rax = t9;

    // 0x14067cfc4: shr rax, cl
    rax = t10;

    // 0x14067cfc7: xor r13, r8
    r13 = t11;

    // 0x14067cfca: imul r13, rdi
    r13 = t12;

    // 0x14067cfce: xor rax, rdx
    rax = t13;

    // 0x14067cfd1: imul rax, r10
    rax = t14;

    // 0x14067cfd5: xor rax, r13
    rax = t15;

    // 0x14067cfe2: xor rdi, rax
    rdi = t16;

    // 0x14067cfef: mov rdx, r11
    rdx = v5032;

    // 0x14067cff2: xor rdx, rax
    rdx = t17;

    // 0x14067cff5: imul rdx, rax
    rdx = t18;

    // 0x14067cff9: mov rcx, rdx
    rcx = v5119;

    // 0x14067cffc: shr rcx, 0x3c
    rcx = t19;

    // 0x14067d000: mov r8, rdx
    r8 = v5119;

    // 0x14067d003: shr r8, 0x20
    r8 = t20;

    // 0x14067d007: shr r8, cl
    r8 = t21;

    // 0x14067d00a: xor r8, rdx
    r8 = t22;

    // 0x14067d00d: imul r8, rax
    r8 = t23;

    // 0x14067d011: xor r8, r13
    r8 = t24;

    // 0x14067d01e: xor rax, r8
    rax = t25;

    // 0x14067d024: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3085;

    // 0x14067d036: or rax, rdi
    rax = t26;

    // 0x14067d039: sete al
    rax = t27;

    // 0x14067d03c: and al, dl
    rax = t28;

    // 0x14067d048: mov rdi, r11
    rdi = v5032;

    // 0x14067d04f: xor rdi, rdx
    rdi = t29;

    // 0x14067d052: imul rdi, rdx
    rdi = t30;

    // 0x14067d056: mov rcx, rdi
    rcx = v5241;

    // 0x14067d059: shr rcx, 0x3c
    rcx = t31;

    // 0x14067d05d: mov r8, rdi
    r8 = v5241;

    // 0x14067d060: shr r8, 0x20
    r8 = t32;

    // 0x14067d064: shr r8, cl
    r8 = t33;

    // 0x14067d067: xor r8, rdi
    r8 = t34;

    // 0x14067d06a: imul r8, rdx
    r8 = t35;

    // 0x14067d06e: xor r8, r13
    r8 = t36;

    // 0x14067d084: sete r12b
    r12 = t37;

    // 0x14067d098: mov rdx, r11
    rdx = v5032;

    // 0x14067d09b: xor rdx, rax
    rdx = t38;

    // 0x14067d09e: imul rdx, rax
    rdx = t39;

    // 0x14067d0a2: mov rcx, rdx
    rcx = v5322;

    // 0x14067d0a5: shr rcx, 0x3c
    rcx = t40;

    // 0x14067d0a9: mov r8, rdx
    r8 = v5322;

    // 0x14067d0ac: shr r8, 0x20
    r8 = t41;

    // 0x14067d0b0: shr r8, cl
    r8 = t42;

    // 0x14067d0b3: xor r8, rdx
    r8 = t43;

    // 0x14067d0b6: imul r8, rax
    r8 = t44;

    // 0x14067d0ba: xor r8, r13
    r8 = t45;

    // 0x14067d0c1: mov rax, r8
    rax = v5362;

    // 0x14067d0c4: sub rax, rbx
    rax = v5380;

    // 0x14067d0c7: sub rax, rsi
    rax = v5382;

    // 0x14067d0ca: sub rax, r9
    rax = v5390;

    // 0x14067d0d7: add rcx, rax
    rcx = t46;

    // 0x14067d0da: add rbx, qword ptr [rbp - 0x58]
    rbx = v3738;

    // 0x14067d0de: add rbx, rsi
    rbx = v5416;

    // 0x14067d0e1: add rbx, r9
    rbx = v5424;

    // 0x14067d0ec: add rbx, rcx
    rbx = v5432;

    // 0x14067d0f9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3751;

    // 0x14067d0fd: imul rax, rdx
    rax = t47;

    // 0x14067d101: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3803;

    // 0x14067d108: sub rax, r15
    rax = t48;

    // 0x14067d10b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4455;

    // 0x14067d113: add rax, r15
    rax = v5471;

    // 0x14067d116: mov r11, qword ptr [rbp - 0x10]
    r11 = v4715;

    // 0x14067d11a: or r11, qword ptr [rbp - 0x28]
    r11 = v4847;

    // 0x14067d128: imul rcx, rdx
    rcx = t49;

    // 0x14067d12c: sub rcx, rax
    rcx = t50;

    // 0x14067d133: sub rdx, rax
    rdx = t51;

    // 0x14067d136: add rax, rcx
    rax = v5487;

    // 0x14067d139: sub rdx, rcx
    rdx = v5522;

    // 0x14067d13c: or r12, r14
    r12 = v5186;

    // 0x14067d143: add rdx, rax
    rdx = v5530;

    // 0x14067d154: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x14067d165: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3764;

    // 0x14067d16c: imul rax, r8
    rax = t52;

    // 0x14067d17d: add rax, rcx
    rax = t53;

    // 0x14067d18a: imul rsi, r8
    rsi = t54;

    // 0x14067d18e: add rsi, rcx
    rsi = t55;

    // 0x14067d191: add rcx, r8
    rcx = t56;

    // 0x14067d198: sub rsi, rax
    rsi = v5619;

    // 0x14067d19b: sub rcx, rax
    rcx = v5627;

    // 0x14067d19e: add rax, rdx
    rax = v5580;

    // 0x14067d1a5: sub rcx, rsi
    rcx = v5647;

    // 0x14067d1a8: add rax, rsi
    rax = v5655;

    // 0x14067d1bc: add r10, rcx
    r10 = v5685;

    // 0x14067d1bf: mov rax, rdi
    rax = v5481;

    // 0x14067d1c2: mov r14, rdi
    r14 = v5481;

    // 0x14067d1c5: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x14067d1de: add rcx, rsi
    rcx = v5709;

    // 0x14067d1fd: add rsi, rdi
    rsi = v5731;

    // 0x14067d204: add rcx, rsi
    rcx = v5721;

    // 0x14067d207: sub rdi, rsi
    rdi = v5737;

    // 0x14067d20e: add rdi, rcx
    rdi = v5753;

    // 0x14067d21b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3790;

    // 0x14067d222: imul r13, rsi
    r13 = t57;

    // 0x14067d230: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3777;

    // 0x14067d237: add r13, rcx
    r13 = t58;

    // 0x14067d244: imul rax, rsi
    rax = t59;

    // 0x14067d248: add rax, rcx
    rax = t60;

    // 0x14067d24b: add rcx, rsi
    rcx = t61;

    // 0x14067d25b: sub r13, rsi
    r13 = t62;

    // 0x14067d262: sub rax, rsi
    rax = t63;

    // 0x14067d265: sub rax, r13
    rax = v5852;

    // 0x14067d268: sub rcx, rsi
    rcx = t64;

    // 0x14067d26b: sub rcx, r13
    rcx = v5868;

    // 0x14067d271: add rsi, r13
    rsi = v5884;

    // 0x14067d27c: sub rcx, rax
    rcx = v5876;

    // 0x14067d27f: add rsi, rax
    rsi = v5892;

    // 0x14067d293: add r13, rcx
    r13 = v5933;

    // 0x14067d2a0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3136;

    // 0x14067d2a8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3666;

    // 0x14067d2b6: add rax, rcx
    rax = v5961;

    // 0x14067d2d1: add rax, rcx
    rax = v5975;

    // 0x14067d2d4: sub rsi, rcx
    rsi = v6001;

    // 0x14067d2db: add rsi, rax
    rsi = v6009;

    // 0x14067d2de: mov rcx, rsi
    rcx = v6029;

    // 0x14067d2e1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4823;

    // 0x14067d2ec: mov r8, qword ptr [rbp - 0x80]
    r8 = v4612;

    // 0x14067d2f0: mov rdx, r15
    rdx = v5471;

    // 0x14067d2f3: sub rdx, r8
    rdx = v6050;

    // 0x14067d2f6: mov r14, r9
    r14 = v5578;

    // 0x14067d30c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4078;

    // 0x14067d313: mov r11, qword ptr [rbp - 0x98]
    r11 = v4050;

    // 0x14067d334: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3382;

    // 0x14067d33e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5557;

    // 0x14067d36a: or rax, r12
    rax = v6189;

    // 0x14067d36d: imul rax, rdx
    rax = v6052;

    // 0x14067d371: add rax, r8
    rax = v6198;

    // 0x14067d385: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5032;

    // 0x14067d389: imul rcx, rsi
    rcx = t65;

    // 0x14067d397: mov r13, qword ptr [rbp - 0x50]
    r13 = v3777;

    // 0x14067d39e: add rcx, rax
    rcx = t66;

    // 0x14067d3ab: imul rdx, rsi
    rdx = t67;

    // 0x14067d3af: add rdx, rax
    rdx = t68;

    // 0x14067d3b2: add rax, rsi
    rax = t69;

    // 0x14067d3bf: mov r9, r14
    r9 = v6060;

    // 0x14067d3c5: sub rcx, rdi
    rcx = t70;

    // 0x14067d3c8: mov r10, qword ptr [rbp - 0x18]
    r10 = v4455;

    // 0x14067d3d0: sub rdx, rdi
    rdx = t71;

    // 0x14067d3d3: sub rdx, rcx
    rdx = v6296;

    // 0x14067d3d6: sub rax, rdi
    rax = t72;

    // 0x14067d3d9: sub rax, rcx
    rax = v6312;

    // 0x14067d3df: add rdi, rcx
    rdi = v6328;

    // 0x14067d3e2: mov r14, qword ptr [rbp - 0x10]
    r14 = v5497;

    // 0x14067d3ea: sub rax, rdx
    rax = v6320;

    // 0x14067d3ed: add rdi, rdx
    rdi = v6336;

    // 0x14067d401: add rcx, rax
    rcx = v6368;

    // 0x14067d40b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3738;

    // 0x14067d40f: mov rax, qword ptr [rbp - 0xb8]
    rax = v4337;

    // 0x14067d41c: mov r8, rax
    r8 = v6403;

    // 0x14067d440: sub rcx, rax
    rcx = v6444;

    // 0x14067d450: add rax, r8
    rax = v6419;

    // 0x14067d464: add rcx, rdx
    rcx = v6480;

    // 0x14067d4a0: sub rsi, rdi
    rsi = v6538;

    // 0x14067d4b0: add r9, qword ptr [rbp - 0x60]
    r9 = t73;

    // 0x14067d4b9: add rdi, rax
    rdi = v6513;

    // 0x14067d4c9: add rax, r9
    rax = v6600;

    // 0x14067d4e6: add rcx, rax
    rcx = v6530;

    // 0x14067d50c: add rcx, rax
    rcx = v6670;

    // 0x14067d513: sub rax, rcx
    rax = v6666;

    // 0x14067d520: add rdx, rax
    rdx = v6692;

    // 0x14067d527: add r11, r13
    r11 = v6231;

    // 0x14067d52a: add r11, rcx
    r11 = v6706;

    // 0x14067d52d: add r11, rdx
    r11 = v6714;

    // 0x14067d541: mov r12, rbx
    r12 = v6103;

    // 0x14067d54b: pop rbp
    rbp = v2057;

    // 0x140451540: mov rsp, r12
    rsp = v6748;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6116;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5697;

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
    r9 = v5945;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6037;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6202;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6380;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140451550: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t74;
    *(uint8_t*)0x7fff001fee4e = t75;
    *(uint8_t*)0x7fff001fee4d = t76;
    *(uint8_t*)0x7fff001fee4c = t77;
    *(uint8_t*)0x7fff001fee4b = t78;
    *(uint8_t*)0x7fff001fee4a = t79;
    *(uint8_t*)0x7fff001fee49 = t80;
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
    *(uint8_t*)0x7fff001fee77 = t81;
    *(uint8_t*)0x7fff001fee76 = t82;
    *(uint8_t*)0x7fff001fee75 = t83;
    *(uint8_t*)0x7fff001fee74 = t84;
    *(uint8_t*)0x7fff001fee73 = t85;
    *(uint8_t*)0x7fff001fee72 = t86;
    *(uint8_t*)0x7fff001fee71 = t87;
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
    *(uint8_t*)0x7fff001fee97 = t88;
    *(uint8_t*)0x7fff001fee96 = t89;
    *(uint8_t*)0x7fff001fee95 = t90;
    *(uint8_t*)0x7fff001fee94 = t91;
    *(uint8_t*)0x7fff001fee93 = t92;
    *(uint8_t*)0x7fff001fee92 = t93;
    *(uint8_t*)0x7fff001fee91 = t94;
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
    *(uint8_t*)0x7fff001feecf = t95;
    *(uint8_t*)0x7fff001feece = t96;
    *(uint8_t*)0x7fff001feecd = t97;
    *(uint8_t*)0x7fff001feecc = t98;
    *(uint8_t*)0x7fff001feecb = t99;
    *(uint8_t*)0x7fff001feeca = t100;
    *(uint8_t*)0x7fff001feec9 = t101;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t102;
    *(uint8_t*)0x7fff001fee26 = t103;
    *(uint8_t*)0x7fff001fee25 = t104;
    *(uint8_t*)0x7fff001fee24 = t105;
    *(uint8_t*)0x7fff001fee23 = t106;
    *(uint8_t*)0x7fff001fee22 = t107;
    *(uint8_t*)0x7fff001fee21 = t108;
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
    *(uint8_t*)0x7fff001fef2f = t109;
    *(uint8_t*)0x7fff001fef2e = t110;
    *(uint8_t*)0x7fff001fef2d = t111;
    *(uint8_t*)0x7fff001fef2c = t112;
    *(uint8_t*)0x7fff001fef2b = t113;
    *(uint8_t*)0x7fff001fef2a = t114;
    *(uint8_t*)0x7fff001fef29 = t115;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t116;
    *(uint8_t*)0x7fff001fef3e = t117;
    *(uint8_t*)0x7fff001fef3d = t118;
    *(uint8_t*)0x7fff001fef3c = t119;
    *(uint8_t*)0x7fff001fef3b = t120;
    *(uint8_t*)0x7fff001fef3a = t121;
    *(uint8_t*)0x7fff001fef39 = t122;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t123;
    *(uint8_t*)0x7fff001fef46 = t124;
    *(uint8_t*)0x7fff001fef45 = t125;
    *(uint8_t*)0x7fff001fef44 = t126;
    *(uint8_t*)0x7fff001fef43 = t127;
    *(uint8_t*)0x7fff001fef42 = t128;
    *(uint8_t*)0x7fff001fef41 = t129;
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
    *(uint8_t*)0x7fff001fef67 = t130;
    *(uint8_t*)0x7fff001fef66 = t131;
    *(uint8_t*)0x7fff001fef65 = t132;
    *(uint8_t*)0x7fff001fef64 = t133;
    *(uint8_t*)0x7fff001fef63 = t134;
    *(uint8_t*)0x7fff001fef62 = t135;
    *(uint8_t*)0x7fff001fef61 = t136;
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
    *(uint8_t*)0x7fff001fef97 = t137;
    *(uint8_t*)0x7fff001fef96 = t138;
    *(uint8_t*)0x7fff001fef95 = t139;
    *(uint8_t*)0x7fff001fef94 = t140;
    *(uint8_t*)0x7fff001fef93 = t141;
    *(uint8_t*)0x7fff001fef92 = t142;
    *(uint8_t*)0x7fff001fef91 = t143;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t144;
    *(uint8_t*)0x7fff001fef9e = t145;
    *(uint8_t*)0x7fff001fef9d = t146;
    *(uint8_t*)0x7fff001fef9c = t147;
    *(uint8_t*)0x7fff001fef9b = t148;
    *(uint8_t*)0x7fff001fef9a = t149;
    *(uint8_t*)0x7fff001fef99 = t150;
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
    *(uint8_t*)0x7fff001fefb7 = t151;
    *(uint8_t*)0x7fff001fefb6 = t152;
    *(uint8_t*)0x7fff001fefb5 = t153;
    *(uint8_t*)0x7fff001fefb4 = t154;
    *(uint8_t*)0x7fff001fefb3 = t155;
    *(uint8_t*)0x7fff001fefb2 = t156;
    *(uint8_t*)0x7fff001fefb1 = t157;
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

    // 0x140472631: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c86f62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c86f73: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14067c8cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t130;
    *(uint8_t*)0x7fff001fee36 = t131;
    *(uint8_t*)0x7fff001fee35 = t132;
    *(uint8_t*)0x7fff001fee34 = t133;
    *(uint8_t*)0x7fff001fee33 = t134;
    *(uint8_t*)0x7fff001fee32 = t135;
    *(uint8_t*)0x7fff001fee31 = t136;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14067c901: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe0837e2ac5ea8e13;

    // 0x14067c904: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14067c914: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe0837e2ac5ea8e14;

    // 0x14067c917: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x88;
    *(uint8_t*)0x7fff001fedee = 0xb1;
    *(uint8_t*)0x7fff001feded = 0x8c;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0x89;
    *(uint8_t*)0x7fff001fedea = 0x7e;
    *(uint8_t*)0x7fff001fede9 = 0x9d;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14067c91f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x14067c935: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14067c94e: mov dword ptr [rbp - 0x10], r15d
    *(uint32_t*)0x7fff001fee20 = 0xfc3000;

    // 0x14067c961: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1ec00e7;

    // 0x14067c969: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x50;

    // 0x14067c984: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2978;

    // 0x14067c988: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067c9c9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbcb5e7a3cc190dce;

    // 0x14067c9d0: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3085;

    // 0x14067ca01: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3136;

    // 0x14067caac: cmp r13, r15
    *(bytes<0>*)<sym> = v3255;

    // 0x14067cab3: cmp rax, r15
    *(bytes<0>*)<sym> = v3298;

    // 0x14067cac8: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1e6e07bf;

    // 0x14067cad3: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067cb16: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067cb21: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x1116fe1f;

    // 0x14067cb47: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x1e;
    *(uint8_t*)0x7fff001fed6e = 0x22;
    *(uint8_t*)0x7fff001fed6d = 0xdf;
    *(uint8_t*)0x7fff001fed6c = 0xc3;
    *(uint8_t*)0x7fff001fed6b = 0xfe;
    *(uint8_t*)0x7fff001fed6a = 0x6e;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v3666;

    // 0x14067cb7a: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3382;

    // 0x14067cb84: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xee;
    *(uint8_t*)0x7fff001fedde = 0xbb;
    *(uint8_t*)0x7fff001feddd = 0x26;
    *(uint8_t*)0x7fff001feddc = 0x84;
    *(uint8_t*)0x7fff001feddb = 0x91;
    *(uint8_t*)0x7fff001fedda = 0xfd;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3738;

    // 0x14067cb8c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t158;
    *(uint8_t*)0x7fff001fedf6 = t159;
    *(uint8_t*)0x7fff001fedf5 = t160;
    *(uint8_t*)0x7fff001fedf4 = t161;
    *(uint8_t*)0x7fff001fedf3 = t162;
    *(uint8_t*)0x7fff001fedf2 = t163;
    *(uint8_t*)0x7fff001fedf1 = t164;
    *(uint64_t*)0x7fff001fedf0 = v3751;

    // 0x14067cb94: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t165;
    *(uint8_t*)0x7fff001fed8e = t166;
    *(uint8_t*)0x7fff001fed8d = t167;
    *(uint8_t*)0x7fff001fed8c = t168;
    *(uint8_t*)0x7fff001fed8b = t169;
    *(uint8_t*)0x7fff001fed8a = t170;
    *(uint8_t*)0x7fff001fed89 = t171;
    *(uint64_t*)0x7fff001fed88 = v3764;

    // 0x14067cba2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v3777;

    // 0x14067cbad: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t172;
    *(uint8_t*)0x7fff001fed86 = t173;
    *(uint8_t*)0x7fff001fed85 = t174;
    *(uint8_t*)0x7fff001fed84 = t175;
    *(uint8_t*)0x7fff001fed83 = t176;
    *(uint8_t*)0x7fff001fed82 = t177;
    *(uint8_t*)0x7fff001fed81 = t178;
    *(uint64_t*)0x7fff001fed80 = v3790;

    // 0x14067cbbb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t179;
    *(uint8_t*)0x7fff001fed96 = t180;
    *(uint8_t*)0x7fff001fed95 = t181;
    *(uint8_t*)0x7fff001fed94 = t182;
    *(uint8_t*)0x7fff001fed93 = t183;
    *(uint8_t*)0x7fff001fed92 = t184;
    *(uint8_t*)0x7fff001fed91 = t185;
    *(uint64_t*)0x7fff001fed90 = v3803;

    // 0x14067cbd3: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x1e;
    *(uint8_t*)0x7fff001ff00e = 0x22;
    *(uint8_t*)0x7fff001ff00d = 0xdf;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0xfe;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3719;

    // 0x14067cbe3: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x58;

    // 0x14067cbf8: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067cc3e: cmp esi, 0x60
    *(bytes<0>*)<sym> = 0xfc3000;

    // 0x14067cc53: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1ec00e7;

    // 0x14067cc6b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x3f;
    *(uint8_t*)0x7fff001fed9e = 0x1b;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0xce;
    *(uint8_t*)0x7fff001fed9a = 0xfc;
    *(uint8_t*)0x7fff001fed99 = 0x30;
    *(uint64_t*)0x7fff001fed98 = v4050;

    // 0x14067cc7c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc0;
    *(uint8_t*)0x7fff001fed76 = 0xe4;
    *(uint8_t*)0x7fff001fed75 = 0xa7;
    *(uint8_t*)0x7fff001fed74 = 0xfd;
    *(uint8_t*)0x7fff001fed73 = 0x31;
    *(uint8_t*)0x7fff001fed72 = 0x23;
    *(uint8_t*)0x7fff001fed71 = 0xbc;
    *(uint64_t*)0x7fff001fed70 = v4078;

    // 0x14067cd63: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x1d;
    *(uint8_t*)0x7fff001fed7e = 0x54;
    *(uint8_t*)0x7fff001fed7d = 0x36;
    *(uint8_t*)0x7fff001fed7c = 0xd4;
    *(uint8_t*)0x7fff001fed7b = 0x91;
    *(uint8_t*)0x7fff001fed7a = 0xdb;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v4337;

    // 0x14067cdb8: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe400e07723235ffc;

    // 0x14067cdcc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4455;

    // 0x14067ce41: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xf7;
    *(uint8_t*)0x7fff001feda6 = 0x2f;
    *(uint8_t*)0x7fff001feda5 = 0xe5;
    *(uint8_t*)0x7fff001feda4 = 0xa3;
    *(uint8_t*)0x7fff001feda3 = 0xac;
    *(uint8_t*)0x7fff001feda2 = 0x36;
    *(uint8_t*)0x7fff001feda1 = 0xfc;
    *(uint64_t*)0x7fff001feda0 = v4590;

    // 0x14067ce87: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xa1;
    *(uint8_t*)0x7fff001fedae = 0x60;
    *(uint8_t*)0x7fff001fedad = 0x19;
    *(uint8_t*)0x7fff001fedac = 0xdd;
    *(uint8_t*)0x7fff001fedab = 0x14;
    *(uint8_t*)0x7fff001fedaa = 0xf4;
    *(uint8_t*)0x7fff001feda9 = 0xc1;
    *(uint64_t*)0x7fff001feda8 = v4672;

    // 0x14067ceaa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4715;

    // 0x14067cece: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4612;

    // 0x14067cf01: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x7f;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0x8f;
    *(uint8_t*)0x7fff001fedfc = 0x57;
    *(uint8_t*)0x7fff001fedfb = 0x2d;
    *(uint8_t*)0x7fff001fedfa = 0x81;
    *(uint8_t*)0x7fff001fedf9 = 0x69;
    *(uint64_t*)0x7fff001fedf8 = v4823;

    // 0x14067cf16: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4847;

    // 0x14067cf49: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0xa2;
    *(uint8_t*)0x7fff001fedcd = 0x62;
    *(uint8_t*)0x7fff001fedcc = 0x9a;
    *(uint8_t*)0x7fff001fedcb = 0x56;
    *(uint8_t*)0x7fff001fedca = 0x50;
    *(uint8_t*)0x7fff001fedc9 = 0x4b;
    *(uint64_t*)0x7fff001fedc8 = v4918;

    // 0x14067d032: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5186;

    // 0x14067d04b: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t186;
    *(uint8_t*)0x7fff001fedc6 = t187;
    *(uint8_t*)0x7fff001fedc5 = t188;
    *(uint8_t*)0x7fff001fedc4 = t189;
    *(uint8_t*)0x7fff001fedc3 = t190;
    *(uint8_t*)0x7fff001fedc2 = t191;
    *(uint8_t*)0x7fff001fedc1 = t192;
    *(uint64_t*)0x7fff001fedc0 = v5032;

    // 0x14067d07b: cmp r8, rcx
    *(bytes<0>*)<sym> = t193;

    // 0x14067d0bd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t194;
    *(uint8_t*)0x7fff001fedd6 = t195;
    *(uint8_t*)0x7fff001fedd5 = t196;
    *(uint8_t*)0x7fff001fedd4 = t197;
    *(uint8_t*)0x7fff001fedd3 = t198;
    *(uint8_t*)0x7fff001fedd2 = t199;
    *(uint8_t*)0x7fff001fedd1 = t200;
    *(uint64_t*)0x7fff001fedd0 = v5362;

    // 0x14067d0e4: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5304;

    // 0x14067d146: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t201;
    *(uint8_t*)0x7fff001fedf6 = t202;
    *(uint8_t*)0x7fff001fedf5 = t203;
    *(uint8_t*)0x7fff001fedf4 = t204;
    *(uint8_t*)0x7fff001fedf3 = t205;
    *(uint8_t*)0x7fff001fedf2 = t206;
    *(uint8_t*)0x7fff001fedf1 = t207;
    *(uint64_t*)0x7fff001fedf0 = v5557;

    // 0x14067d274: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5497;

    // 0x14067d330: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xb8;
    *(uint8_t*)0x7fff001fee16 = 0x28;
    *(uint8_t*)0x7fff001fee15 = 0x9e;
    *(uint8_t*)0x7fff001fee14 = 0x95;
    *(uint8_t*)0x7fff001fee13 = 0xda;
    *(uint8_t*)0x7fff001fee12 = 0xc1;
    *(uint8_t*)0x7fff001fee11 = 0xa8;
    *(uint64_t*)0x7fff001fee10 = v6090;

    // 0x14067d33b: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x9e;
    *(uint8_t*)0x7fff001fee44 = 0x95;
    *(uint8_t*)0x7fff001fee43 = 0xda;
    *(uint8_t*)0x7fff001fee42 = 0xc1;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v6090;

    // 0x14067d342: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
    *(uint64_t*)0x7fff001fee48 = v6116;

    // 0x14067d346: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5697;

    // 0x14067d34a: mov qword ptr [rbx + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5773;

    // 0x14067d351: mov qword ptr [rbx + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x31;
    *(uint8_t*)0x7fff001fef29 = 0xd0;
    *(uint64_t*)0x7fff001fef28 = v5945;

    // 0x14067d358: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x1e;
    *(uint8_t*)0x7fff001fef36 = 0x22;
    *(uint8_t*)0x7fff001fef35 = 0xdf;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0xfe;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0x7;
    *(uint64_t*)0x7fff001fef30 = v6037;

    // 0x14067d374: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
    *(uint64_t*)0x7fff001fef98 = v6202;

    // 0x14067d404: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x22;
    *(uint8_t*)0x7fff001fefb1 = 0xa0;
    *(uint64_t*)0x7fff001fefb0 = v6380;

    // 0x14067d467: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x66;
    *(uint8_t*)0x7fff001fefdd = 0xb3;
    *(uint8_t*)0x7fff001fefdc = 0x53;
    *(uint8_t*)0x7fff001fefdb = 0x16;
    *(uint8_t*)0x7fff001fefda = 0x5d;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint64_t*)0x7fff001fefd8 = v6492;

    // 0x14067d4cc: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xc7;
    *(uint8_t*)0x7fff001fefe6 = 0x8e;
    *(uint8_t*)0x7fff001fefe5 = 0xa1;
    *(uint8_t*)0x7fff001fefe4 = 0x85;
    *(uint8_t*)0x7fff001fefe3 = 0x44;
    *(uint8_t*)0x7fff001fefe2 = 0xb0;
    *(uint8_t*)0x7fff001fefe1 = 0xdd;
    *(uint64_t*)0x7fff001fefe0 = v6608;

    // 0x14067d4e9: mov qword ptr [rbx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x43;
    *(uint8_t*)0x7fff001fefe9 = 0x9a;
    *(uint64_t*)0x7fff001fefe8 = v6641;

    // 0x140451543: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x140451548;

    // 0x140451550: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x140451554;

    // 0x1e22dfc3fe6e204f: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = 0x77;
```
