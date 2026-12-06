# Devirtualized pseudocode — chain driver_14048c7cd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c7cd` |
| seed | `0xa8eccfd507308576` |
| insns_emulated | `4000` |
| expected_insns | `961` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471c873` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 895 |
| raw mem_writes | 7153 |
| stmts after lifting | 8048 |
| constant-only writes before fold | 7429 |
| constant-only writes after fold  | 7429 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 6756 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x200
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471c875
```

## CSE common sub-expressions

```
    t1 = (v2988 ^ v2053)
    t2 = concat(extract<63:8>(v2055), 0x0)
    t3 = concat(extract<63:8>(v2055), 0x6)
    t4 = concat(extract<63:8>(v2055), 0x7)
    t5 = (v4612 - v4279)
    t6 = (v6480 - v6478)
    t7 = (v6494 * v4279)
    t8 = zext<?>(v6511)
    t9 = (v6512 - v6478)
   t10 = (v6649 - v6651)
   t11 = (v6653 + v6661)
   t12 = (v6691 * v6478)
   t13 = (v6786 - v6788)
   t14 = (v6790 + v6798)
   t15 = (v6911 - v6913)
   t16 = (v7030 * v7032)
   t17 = (v7051 * v7053)
   t18 = (v7055 + v7034)
   t19 = (v7047 * v7028)
   t20 = (v7032 * v7053)
   t21 = (v6699 + v7067)
   t22 = (v7071 + v7067)
   t23 = (v7145 * v4279)
   t24 = (v7151 + v6496)
   t25 = (v7227 - v7229)
   t26 = (v7231 + v7239)
   t27 = (v7257 - v7229)
   t28 = (v7265 + v7239)
   t29 = extract<63:56>(v2048)
   t30 = extract<55:48>(v2048)
   t31 = extract<47:40>(v2048)
   t32 = extract<39:32>(v2048)
   t33 = extract<31:24>(v2048)
   t34 = extract<23:16>(v2048)
   t35 = extract<15:8>(v2048)
   t36 = extract<63:56>(v2050)
   t37 = extract<55:48>(v2050)
   t38 = extract<47:40>(v2050)
   t39 = extract<39:32>(v2050)
   t40 = extract<31:24>(v2050)
   t41 = extract<23:16>(v2050)
   t42 = extract<15:8>(v2050)
   t43 = extract<63:56>(v2054)
   t44 = extract<55:48>(v2054)
   t45 = extract<47:40>(v2054)
   t46 = extract<39:32>(v2054)
   t47 = extract<31:24>(v2054)
   t48 = extract<23:16>(v2054)
   t49 = extract<15:8>(v2054)
   t50 = extract<63:56>(v2058)
   t51 = extract<55:48>(v2058)
   t52 = extract<47:40>(v2058)
   t53 = extract<39:32>(v2058)
   t54 = extract<31:24>(v2058)
   t55 = extract<23:16>(v2058)
   t56 = extract<15:8>(v2058)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2051)
   t65 = extract<55:48>(v2051)
   t66 = extract<47:40>(v2051)
   t67 = extract<39:32>(v2051)
   t68 = extract<31:24>(v2051)
   t69 = extract<23:16>(v2051)
   t70 = extract<15:8>(v2051)
   t71 = extract<63:56>(v2053)
   t72 = extract<55:48>(v2053)
   t73 = extract<47:40>(v2053)
   t74 = extract<39:32>(v2053)
   t75 = extract<31:24>(v2053)
   t76 = extract<23:16>(v2053)
   t77 = extract<15:8>(v2053)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2057)
   t86 = extract<55:48>(v2057)
   t87 = extract<47:40>(v2057)
   t88 = extract<39:32>(v2057)
   t89 = extract<31:24>(v2057)
   t90 = extract<23:16>(v2057)
   t91 = extract<15:8>(v2057)
   t92 = extract<63:56>(v2403)
   t93 = extract<55:48>(v2403)
   t94 = extract<47:40>(v2403)
   t95 = extract<39:32>(v2403)
   t96 = extract<31:24>(v2403)
   t97 = extract<23:16>(v2403)
   t98 = extract<15:8>(v2403)
   t99 = extract<63:56>(v2059)
  t100 = extract<55:48>(v2059)
  t101 = extract<47:40>(v2059)
  t102 = extract<39:32>(v2059)
  t103 = extract<31:24>(v2059)
  t104 = extract<23:16>(v2059)
  t105 = extract<15:8>(v2059)
  t106 = extract<63:56>(v2049)
  t107 = extract<55:48>(v2049)
  t108 = extract<47:40>(v2049)
  t109 = extract<39:32>(v2049)
  t110 = extract<31:24>(v2049)
  t111 = extract<23:16>(v2049)
  t112 = extract<15:8>(v2049)
  t113 = extract<63:56>(v2996)
  t114 = extract<55:48>(v2996)
  t115 = extract<47:40>(v2996)
  t116 = extract<39:32>(v2996)
  t117 = extract<31:24>(v2996)
  t118 = extract<23:16>(v2996)
  t119 = extract<15:8>(v2996)
  t120 = extract<63:56>(v4201)
  t121 = extract<55:48>(v4201)
  t122 = extract<47:40>(v4201)
  t123 = extract<39:32>(v4201)
  t124 = extract<31:24>(v4201)
  t125 = extract<23:16>(v4201)
  t126 = extract<15:8>(v4201)
  t127 = extract<63:56>(v4214)
  t128 = extract<55:48>(v4214)
  t129 = extract<47:40>(v4214)
  t130 = extract<39:32>(v4214)
  t131 = extract<31:24>(v4214)
  t132 = extract<23:16>(v4214)
  t133 = extract<15:8>(v4214)
  t134 = extract<63:56>(v4227)
  t135 = extract<55:48>(v4227)
  t136 = extract<47:40>(v4227)
  t137 = extract<39:32>(v4227)
  t138 = extract<31:24>(v4227)
  t139 = extract<23:16>(v4227)
  t140 = extract<15:8>(v4227)
  t141 = extract<63:56>(v4253)
  t142 = extract<55:48>(v4253)
  t143 = extract<47:40>(v4253)
  t144 = extract<39:32>(v4253)
  t145 = extract<31:24>(v4253)
  t146 = extract<23:16>(v4253)
  t147 = extract<15:8>(v4253)
  t148 = extract<63:56>(v4266)
  t149 = extract<55:48>(v4266)
  t150 = extract<47:40>(v4266)
  t151 = extract<39:32>(v4266)
  t152 = extract<31:24>(v4266)
  t153 = extract<23:16>(v4266)
  t154 = extract<15:8>(v4266)
  t155 = extract<63:56>(v4294)
  t156 = extract<55:48>(v4294)
  t157 = extract<47:40>(v4294)
  t158 = extract<39:32>(v4294)
  t159 = extract<31:24>(v4294)
  t160 = extract<23:16>(v4294)
  t161 = extract<15:8>(v4294)
  t162 = extract<63:56>(v4279)
  t163 = extract<55:48>(v4279)
  t164 = extract<47:40>(v4279)
  t165 = extract<39:32>(v4279)
  t166 = extract<31:24>(v4279)
  t167 = extract<23:16>(v4279)
  t168 = extract<15:8>(v4279)
  t169 = extract<63:56>(v4637)
  t170 = extract<55:48>(v4637)
  t171 = extract<47:40>(v4637)
  t172 = extract<39:32>(v4637)
  t173 = extract<31:24>(v4637)
  t174 = extract<23:16>(v4637)
  t175 = extract<15:8>(v4637)
  t176 = extract<63:56>(v6496)
  t177 = extract<55:48>(v6496)
  t178 = extract<47:40>(v6496)
  t179 = extract<39:32>(v6496)
  t180 = extract<31:24>(v6496)
  t181 = extract<23:16>(v6496)
  t182 = extract<15:8>(v6496)
  t183 = extract<31:0>(v6496)
  t184 = extract<63:56>(v6617)
  t185 = extract<55:48>(v6617)
  t186 = extract<47:40>(v6617)
  t187 = extract<39:32>(v6617)
  t188 = extract<31:24>(v6617)
  t189 = extract<23:16>(v6617)
  t190 = extract<15:8>(v6617)
  t191 = extract<63:56>(v7119)
  t192 = extract<55:48>(v7119)
  t193 = extract<47:40>(v7119)
  t194 = extract<39:32>(v7119)
  t195 = extract<31:24>(v7119)
  t196 = extract<23:16>(v7119)
  t197 = extract<15:8>(v7119)
  t198 = extract<63:56>(v7155)
  t199 = extract<55:48>(v7155)
  t200 = extract<47:40>(v7155)
  t201 = extract<39:32>(v7155)
  t202 = extract<31:24>(v7155)
  t203 = extract<23:16>(v7155)
  t204 = extract<15:8>(v7155)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14157e67e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427cb3bf: mov rbp, rsp
    rbp = v2770;

    // 0x1427cb3ce: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1427cb3d6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1427cb3f9: mov rax, r13
    rax = v2809;

    // 0x1427cb41e: mov r8, rdx
    r8 = v2865;

    // 0x1427cb458: imul rcx, rax
    rcx = v2840;

    // 0x1427cb483: xor rcx, qword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x1427cb4b2: mov r8, rsi
    r8 = v2792;

    // 0x1427cb4bc: mov rcx, r8
    rcx = v3055;

    // 0x1427cb4c3: mov rax, r8
    rax = v3055;

    // 0x1427cb4de: mov r8, rsi
    r8 = v2792;

    // 0x1427cb4e8: mov rcx, r8
    rcx = v3106;

    // 0x1427cb4ef: mov r10, r8
    r10 = v3106;

    // 0x1427cb52b: mov rdx, rsi
    rdx = v2792;

    // 0x1427cb535: mov rcx, rdx
    rcx = v3201;

    // 0x1427cb53c: mov r8, rdx
    r8 = v3201;

    // 0x1427cb573: mov rdx, rsi
    rdx = v2792;

    // 0x1427cb57d: mov rcx, rdx
    rcx = v3294;

    // 0x1427cb584: mov r8, rdx
    r8 = v3294;

    // 0x1427cb58b: shr r8, cl
    r8 = v3309;

    // 0x1427cb5b7: mov r8, rsi
    r8 = v2792;

    // 0x1427cb5c1: mov rcx, r8
    rcx = v3376;

    // 0x1427cb5c8: mov rax, r8
    rax = v3376;

    // 0x1427cb5dc: mov r11, rsi
    r11 = v2792;

    // 0x1427cb5e6: mov rcx, r11
    rcx = v3416;

    // 0x1427cb5ed: mov rbx, r11
    rbx = v3416;

    // 0x1427cb5f4: shr rbx, cl
    rbx = v3431;

    // 0x1427cb615: sete r15b
    r15 = t2;

    // 0x1427cb62b: mov rdx, rsi
    rdx = v2792;

    // 0x1427cb635: mov rcx, rdx
    rcx = v3512;

    // 0x1427cb63c: mov r8, rdx
    r8 = v3512;

    // 0x1427cb673: mov rdx, rsi
    rdx = v2792;

    // 0x1427cb67d: mov rcx, rdx
    rcx = v3597;

    // 0x1427cb684: mov r8, rdx
    r8 = v3597;

    // 0x1427cb6ad: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1427cb6bf: mov rdx, rbx
    rdx = v3660;

    // 0x1427cb6c2: xor rdx, rsi
    rdx = v3662;

    // 0x1427cb6c9: mov rcx, rdx
    rcx = v3673;

    // 0x1427cb6d0: mov rax, rdx
    rax = v3673;

    // 0x1427cb6e7: mov r8, rbx
    r8 = v3660;

    // 0x1427cb6ea: xor r8, rdx
    r8 = v3709;

    // 0x1427cb6f1: mov rcx, r8
    rcx = v3720;

    // 0x1427cb6f8: mov r10, r8
    r10 = v3720;

    // 0x1427cb710: mov rsi, rax
    rsi = v3749;

    // 0x1427cb735: mov rdx, rbx
    rdx = v3660;

    // 0x1427cb73c: xor rdx, rax
    rdx = v3801;

    // 0x1427cb743: mov rcx, rdx
    rcx = v3823;

    // 0x1427cb74a: mov r8, rdx
    r8 = v3823;

    // 0x1427cb787: xor rbx, rax
    rbx = v3897;

    // 0x1427cb78e: mov rcx, rbx
    rcx = v3906;

    // 0x1427cb795: mov r8, rbx
    r8 = v3906;

    // 0x1427cb7bb: mov r8, rcx
    r8 = v3970;

    // 0x1427cb7c5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3031;

    // 0x1427cb7cb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2865;

    // 0x1427cb7e4: mov r11, rsi
    r11 = v3989;

    // 0x1427cb808: mov r15b, byte ptr [rbp - 1]
    r15 = t3;

    // 0x1427cb80c: or r15b, bl
    r15 = t4;

    // 0x1427cb819: or rax, rdx
    rax = v4116;

    // 0x1427cb826: imul rcx, rax
    rcx = v4125;

    // 0x1427cb834: mul rdx
    rax = v4131;

    // 0x1427cb837: add rdx, rcx
    rdx = v4127;

    // 0x1427cb862: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427cb86d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1427cb879: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1427cb885: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1427cb891: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427cb8a0: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1427cb8af: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1427cb8be: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1427cb8d5: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1427cb8fd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2958;

    // 0x1427cb939: mov r10, qword ptr [rbp - 0x20]
    r10 = v2897;

    // 0x1427cb941: mov rcx, r13
    rcx = v2809;

    // 0x1427cb947: sub rcx, rdx
    rcx = v4381;

    // 0x1427cb957: mov r9, qword ptr [rbp - 0x78]
    r9 = v2794;

    // 0x1427cb95e: add rax, rdx
    rax = v4409;

    // 0x1427cb965: add rax, rsi
    rax = v4417;

    // 0x1427cb9a6: add rdx, rsi
    rdx = v4483;

    // 0x1427cb9e5: mov rcx, r13
    rcx = v2809;

    // 0x1427cb9eb: sub rcx, rdx
    rcx = v4558;

    // 0x1427cb9fe: add rax, rdx
    rax = v4584;

    // 0x1427cba05: add rax, rsi
    rax = v4592;

    // 0x1427cba08: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2996;

    // 0x1427cba16: sub rcx, r8
    rcx = t5;

    // 0x1427cba1d: add rcx, r8
    rcx = v4279;

    // 0x1427cba3b: mov rcx, r13
    rcx = v2809;

    // 0x1427cba55: add rax, rdx
    rax = v4691;

    // 0x1427cba7b: mov rax, r13
    rax = v2809;

    // 0x1427cba8e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v4751;

    // 0x1427cbabe: add rcx, rsi
    rcx = v4806;

    // 0x1427cbaf9: sub r13, rdx
    r13 = v4877;

    // 0x1427cbb0c: add rsi, rdx
    rsi = v4903;

    // 0x1427cbb13: add rsi, rax
    rsi = v4911;

    // 0x1427cbb1b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3660;

    // 0x1427cbb1f: mov rax, r14
    rax = v4933;

    // 0x1427cbb25: mov r13, r14
    r13 = v4933;

    // 0x1427cbb36: mov r15, r9
    r15 = v4960;

    // 0x1427cbb44: add r15, rbx
    r15 = v4973;

    // 0x1427cbb4e: mov rdx, rdi
    rdx = v4985;

    // 0x1427cbb55: add rdx, r15
    rdx = v4977;

    // 0x1427cbb76: mov r10, rdx
    r10 = v4998;

    // 0x1427cbb7c: add r10, r10
    r10 = v5037;

    // 0x1427cbb7f: add rdx, r11
    rdx = v5033;

    // 0x1427cbb82: mov r8, rdx
    r8 = v5052;

    // 0x1427cbb85: sub rdx, r10
    rdx = v5052;

    // 0x1427cbb98: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4307;

    // 0x1427cbbe4: mov r9, r12
    r9 = v5026;

    // 0x1427cbc42: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2796;

    // 0x1427cbc63: mov r10, qword ptr [rbp - 0x20]
    r10 = v2897;

    // 0x1427cbc6b: add rcx, r9
    rcx = v5292;

    // 0x1427cbc86: mov r15, qword ptr [rbp - 0x38]
    r15 = v3660;

    // 0x1427cbc8a: mov rsi, r15
    rsi = v5376;

    // 0x1427cbc8d: xor rsi, rdx
    rsi = v5374;

    // 0x1427cbc94: mov rcx, rsi
    rcx = v5387;

    // 0x1427cbc9b: mov r9, rsi
    r9 = v5387;

    // 0x1427cbcaf: mov r8, r15
    r8 = v5376;

    // 0x1427cbcb2: xor r8, rdi
    r8 = v5416;

    // 0x1427cbcb9: mov rcx, r8
    rcx = v5427;

    // 0x1427cbcc0: mov rax, r8
    rax = v5427;

    // 0x1427cbce2: mov rsi, r15
    rsi = v5376;

    // 0x1427cbce5: xor rsi, rdx
    rsi = v5478;

    // 0x1427cbcec: mov rcx, rsi
    rcx = v5489;

    // 0x1427cbcf3: mov rdi, rsi
    rdi = v5489;

    // 0x1427cbd11: mov rsi, r15
    rsi = v5376;

    // 0x1427cbd14: xor rsi, rdx
    rsi = v5536;

    // 0x1427cbd1b: mov rcx, rsi
    rcx = v5547;

    // 0x1427cbd22: mov r8, rsi
    r8 = v5547;

    // 0x1427cbd7a: mov r8, r15
    r8 = v5376;

    // 0x1427cbd7d: xor r8, rdi
    r8 = v5656;

    // 0x1427cbd84: mov rcx, r8
    rcx = v5667;

    // 0x1427cbd8b: mov r9, r8
    r9 = v5667;

    // 0x1427cbdb6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3261;

    // 0x1427cbdc5: mov rdi, r10
    rdi = v5347;

    // 0x1427cbdd8: sub rax, rdx
    rax = v5775;

    // 0x1427cbded: mov r10, rcx
    r10 = v5800;

    // 0x1427cbdfe: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x1427cbe02: mov rdi, r9
    rdi = v5822;

    // 0x1427cbe0c: mov rcx, rdi
    rcx = v5833;

    // 0x1427cbe13: mov r8, rdi
    r8 = v5833;

    // 0x1427cbe28: add rax, rdx
    rax = v5749;

    // 0x1427cbe2b: sub r8, rax
    r8 = v5873;

    // 0x1427cbe3f: add r13, rax
    r13 = v5880;

    // 0x1427cbe50: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2865;

    // 0x1427cbe61: mov rsi, r9
    rsi = v5822;

    // 0x1427cbe6b: mov rcx, rsi
    rcx = v5958;

    // 0x1427cbe72: mov r8, rsi
    r8 = v5958;

    // 0x1427cbe81: mov rbx, rcx
    rbx = v5989;

    // 0x1427cbe9d: sub rdx, r13
    rdx = v6027;

    // 0x1427cbeab: mov rax, r8
    rax = v6009;

    // 0x1427cbeae: sub rax, r13
    rax = v6054;

    // 0x1427cbeb1: sub rax, rdx
    rax = v6056;

    // 0x1427cbecb: mov rax, r11
    rax = v5312;

    // 0x1427cbf02: mov rax, qword ptr [rbp - 0x10]
    rax = v3031;

    // 0x1427cbf18: mov r10, r15
    r10 = v5376;

    // 0x1427cbf1b: xor r10, r8
    r10 = v6173;

    // 0x1427cbf22: mov rcx, r10
    rcx = v6184;

    // 0x1427cbf29: mov rax, r10
    rax = v6184;

    // 0x1427cbf33: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3970;

    // 0x1427cbf4b: mov r8, rbx
    r8 = v5996;

    // 0x1427cbf5a: add r10, r13
    r10 = v5910;

    // 0x1427cbf5d: sub rax, r13
    rax = v6233;

    // 0x1427cbf60: sub rax, rdx
    rax = v6267;

    // 0x1427cbf63: sub rax, r9
    rax = v6275;

    // 0x1427cbf66: mov rcx, r15
    rcx = v5376;

    // 0x1427cbf71: mov rbx, r12
    rbx = v5733;

    // 0x1427cbf86: mov rcx, r12
    rcx = v5733;

    // 0x1427cbf8d: mov r13, r12
    r13 = v5733;

    // 0x1427cbf97: mov r9, r12
    r9 = v5733;

    // 0x1427cbf9e: sub rdi, r10
    rdi = v6329;

    // 0x1427cbfb4: sub rax, rdi
    rax = v6283;

    // 0x1427cbfc4: mov r12, r10
    r12 = v6259;

    // 0x1427cbfc7: add r12, qword ptr [rbp - 0xd0]
    r12 = v4188;

    // 0x1427cbfce: add r12, rdi
    r12 = v6416;

    // 0x1427cbfd1: mov rdi, r14
    rdi = v6215;

    // 0x1427cbfec: add r12, rsi
    r12 = v6451;

    // 0x1427cbff6: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4266;

    // 0x1427cbffd: mov r10, qword ptr [rbp - 0x98]
    r10 = v4201;

    // 0x1427cc004: sub r10, r14
    r10 = t6;

    // 0x1427cc015: imul rax, qword ptr [rbp - 0xb8]
    rax = t7;

    // 0x1427cc024: mov eax, eax
    rax = t8;

    // 0x1427cc026: sub rax, r14
    rax = t9;

    // 0x1427cc029: sub rax, rcx
    rax = v6514;

    // 0x1427cc02c: sub r10, rcx
    r10 = v6482;

    // 0x1427cc02f: add rcx, r14
    rcx = v6478;

    // 0x1427cc032: mov r15, qword ptr [rbp - 0x30]
    r15 = v5757;

    // 0x1427cc03a: add rcx, rax
    rcx = v6538;

    // 0x1427cc03d: sub r10, rax
    r10 = v6530;

    // 0x1427cc040: mov rdx, r8
    rdx = v6240;

    // 0x1427cc043: or rdx, qword ptr [rbp - 0x18]
    rdx = v6037;

    // 0x1427cc047: mov r8, rdi
    r8 = v6432;

    // 0x1427cc04a: or r8, r11
    r8 = v6379;

    // 0x1427cc04d: or r8, rdx
    r8 = v6570;

    // 0x1427cc050: mov rax, r8
    rax = v6586;

    // 0x1427cc053: or rax, qword ptr [rbp - 0x20]
    rax = v5800;

    // 0x1427cc05f: add r10, rcx
    r10 = v6552;

    // 0x1427cc062: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x1427cc06d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4214;

    // 0x1427cc074: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6086;

    // 0x1427cc078: sub rcx, rsi
    rcx = t10;

    // 0x1427cc085: add rcx, r10
    rcx = t11;

    // 0x1427cc088: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5733;

    // 0x1427cc090: add rsi, rdi
    rsi = v6651;

    // 0x1427cc093: mov r12, rdi
    r12 = v6673;

    // 0x1427cc096: mov rdi, rsi
    rdi = v6677;

    // 0x1427cc0a7: imul rsi, r14
    rsi = t12;

    // 0x1427cc0ab: mov rax, qword ptr [rbp - 0xf8]
    rax = v5246;

    // 0x1427cc0b2: add rsi, rax
    rsi = v6693;

    // 0x1427cc0bb: sub rcx, r12
    rcx = v6663;

    // 0x1427cc0c2: sub rcx, rax
    rcx = v6723;

    // 0x1427cc0c5: add rax, rdi
    rax = v6687;

    // 0x1427cc0d5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6595;

    // 0x1427cc0dd: add r10, rcx
    r10 = v6763;

    // 0x1427cc0e4: mov r10, qword ptr [rbp - 0x108]
    r10 = v4253;

    // 0x1427cc0eb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6106;

    // 0x1427cc0ef: sub r10, rcx
    r10 = t13;

    // 0x1427cc0fc: add r10, rax
    r10 = t14;

    // 0x1427cc103: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4324;

    // 0x1427cc10a: sub r12, r13
    r12 = v6812;

    // 0x1427cc113: sub r10, r13
    r10 = v6800;

    // 0x1427cc116: add r13, rcx
    r13 = v6788;

    // 0x1427cc119: mov rcx, r15
    rcx = v6546;

    // 0x1427cc120: sub r10, r12
    r10 = v6838;

    // 0x1427cc123: add r13, r12
    r13 = v6846;

    // 0x1427cc133: mov r15, rdi
    r15 = v6761;

    // 0x1427cc13a: add rax, r10
    rax = v6878;

    // 0x1427cc144: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2996;

    // 0x1427cc14b: mov rax, qword ptr [rbp - 0x28]
    rax = v5292;

    // 0x1427cc14f: sub r10, rax
    r10 = t15;

    // 0x1427cc152: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6314;

    // 0x1427cc156: add rax, rdi
    rax = v6913;

    // 0x1427cc159: sub r10, rdi
    r10 = v6915;

    // 0x1427cc15c: mov r14, qword ptr [rbp - 0x38]
    r14 = v6293;

    // 0x1427cc160: sub r14, rdi
    r14 = v6941;

    // 0x1427cc167: add rax, r10
    rax = v6925;

    // 0x1427cc16a: sub r14, r10
    r14 = v6943;

    // 0x1427cc171: add r14, rax
    r14 = v6955;

    // 0x1427cc1a0: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4266;

    // 0x1427cc1a7: imul r10, r13
    r10 = t16;

    // 0x1427cc1af: or rdx, r14
    rdx = v7038;

    // 0x1427cc1b2: imul rdx, r13
    rdx = v7032;

    // 0x1427cc1b6: mov r12, rdx
    r12 = v7047;

    // 0x1427cc1c3: imul r12, rcx
    r12 = t17;

    // 0x1427cc1c7: add r12, r10
    r12 = t18;

    // 0x1427cc1ca: imul rdx, rax
    rdx = t19;

    // 0x1427cc1ce: imul r13, rcx
    r13 = t20;

    // 0x1427cc1d2: add rsi, rdx
    rsi = t21;

    // 0x1427cc1d5: add r13, rdx
    r13 = t22;

    // 0x1427cc1d8: mov r15, qword ptr [rbp - 0x48]
    r15 = v6379;

    // 0x1427cc1e0: add r12, rsi
    r12 = v7059;

    // 0x1427cc1e3: sub r13, rsi
    r13 = v7083;

    // 0x1427cc1e6: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6215;

    // 0x1427cc1f1: add r13, r12
    r13 = v7097;

    // 0x1427cc1fb: or r8, r14
    r8 = v7038;

    // 0x1427cc208: imul rax, qword ptr [rbp - 0xb8]
    rax = t23;

    // 0x1427cc210: imul rax, r8
    rax = v7147;

    // 0x1427cc214: add rax, qword ptr [rbp - 0x98]
    rax = t24;

    // 0x1427cc222: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4169;

    // 0x1427cc229: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4281;

    // 0x1427cc234: mov rax, qword ptr [rbp - 0xc8]
    rax = v4148;

    // 0x1427cc23e: add rdx, rcx
    rdx = v7178;

    // 0x1427cc241: add rdx, qword ptr [rbp - 0xb0]
    rdx = v5088;

    // 0x1427cc256: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4294;

    // 0x1427cc25d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6126;

    // 0x1427cc261: sub rdx, rsi
    rdx = t25;

    // 0x1427cc26e: add rdx, rax
    rdx = t26;

    // 0x1427cc271: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5733;

    // 0x1427cc27c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4227;

    // 0x1427cc283: sub rcx, rdi
    rcx = v7255;

    // 0x1427cc286: sub rcx, rsi
    rcx = t27;

    // 0x1427cc289: add rcx, rax
    rcx = t28;

    // 0x1427cc28c: mov r14, qword ptr [rbp - 0x30]
    r14 = v5757;

    // 0x1427cc294: sub rdx, rdi
    rdx = v7241;

    // 0x1427cc297: sub rdx, rcx
    rdx = v7287;

    // 0x1427cc29f: add rdi, rsi
    rdi = v7229;

    // 0x1427cc2a2: add rdi, rcx
    rdi = v7307;

    // 0x1427cc2b2: add rax, rdx
    rax = v7325;

    // 0x1427cc2c6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5612;

    // 0x1427cc2d0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6037;

    // 0x1427cc2d8: add rax, rcx
    rax = v7354;

    // 0x1427cc2db: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6009;

    // 0x1427cc2ef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5996;

    // 0x1427cc2f7: add rcx, rax
    rcx = v7370;

    // 0x1427cc31f: add rdx, rax
    rdx = v7432;

    // 0x1427cc333: add rax, rbx
    rax = v7463;

    // 0x1427cc33a: sub rbx, rax
    rbx = v6359;

    // 0x1427cc347: add rcx, rbx
    rcx = v7485;

    // 0x1427cc34f: sub rbx, rcx
    rbx = v7477;

    // 0x1427cc35c: add rdx, rbx
    rdx = v7507;

    // 0x1427cc36a: or rsi, r15
    rsi = v7091;

    // 0x1427cc36d: mov rdi, rsi
    rdi = v7529;

    // 0x1427cc37e: sub rbx, rdx
    rbx = v7499;

    // 0x1427cc381: add rsi, rbx
    rsi = v7538;

    // 0x1427cc388: sub rbx, rsi
    rbx = v7544;

    // 0x1427cc395: add rdi, rbx
    rdi = v7572;

    // 0x1427cc39c: add r9, qword ptr [rbp - 0xd8]
    r9 = v4240;

    // 0x1427cc3a3: add r9, rax
    r9 = v7586;

    // 0x1427cc3a6: add r9, rcx
    r9 = v7594;

    // 0x1427cc3a9: add r9, rdx
    r9 = v7602;

    // 0x1427cc3ac: add r9, rsi
    r9 = v7610;

    // 0x1427cc3af: add r9, rdi
    r9 = v7618;

    // 0x1427cc3c6: mov r12, r11
    r12 = v6625;

    // 0x1427cc3d0: pop rbp
    rbp = v2057;

    // 0x1403c7b9b: mov rsp, r12
    rsp = v7652;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6617;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6767;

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
    r9 = v6892;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6975;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7119;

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
    rbx = v7155;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7333;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c7bab: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t29;
    *(uint8_t*)0x7fff001fee4e = t30;
    *(uint8_t*)0x7fff001fee4d = t31;
    *(uint8_t*)0x7fff001fee4c = t32;
    *(uint8_t*)0x7fff001fee4b = t33;
    *(uint8_t*)0x7fff001fee4a = t34;
    *(uint8_t*)0x7fff001fee49 = t35;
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
    *(uint8_t*)0x7fff001fee77 = t36;
    *(uint8_t*)0x7fff001fee76 = t37;
    *(uint8_t*)0x7fff001fee75 = t38;
    *(uint8_t*)0x7fff001fee74 = t39;
    *(uint8_t*)0x7fff001fee73 = t40;
    *(uint8_t*)0x7fff001fee72 = t41;
    *(uint8_t*)0x7fff001fee71 = t42;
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
    *(uint8_t*)0x7fff001fee97 = t43;
    *(uint8_t*)0x7fff001fee96 = t44;
    *(uint8_t*)0x7fff001fee95 = t45;
    *(uint8_t*)0x7fff001fee94 = t46;
    *(uint8_t*)0x7fff001fee93 = t47;
    *(uint8_t*)0x7fff001fee92 = t48;
    *(uint8_t*)0x7fff001fee91 = t49;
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
    *(uint8_t*)0x7fff001feecf = t50;
    *(uint8_t*)0x7fff001feece = t51;
    *(uint8_t*)0x7fff001feecd = t52;
    *(uint8_t*)0x7fff001feecc = t53;
    *(uint8_t*)0x7fff001feecb = t54;
    *(uint8_t*)0x7fff001feeca = t55;
    *(uint8_t*)0x7fff001feec9 = t56;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001fef2f = t64;
    *(uint8_t*)0x7fff001fef2e = t65;
    *(uint8_t*)0x7fff001fef2d = t66;
    *(uint8_t*)0x7fff001fef2c = t67;
    *(uint8_t*)0x7fff001fef2b = t68;
    *(uint8_t*)0x7fff001fef2a = t69;
    *(uint8_t*)0x7fff001fef29 = t70;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t71;
    *(uint8_t*)0x7fff001fef3e = t72;
    *(uint8_t*)0x7fff001fef3d = t73;
    *(uint8_t*)0x7fff001fef3c = t74;
    *(uint8_t*)0x7fff001fef3b = t75;
    *(uint8_t*)0x7fff001fef3a = t76;
    *(uint8_t*)0x7fff001fef39 = t77;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t78;
    *(uint8_t*)0x7fff001fef46 = t79;
    *(uint8_t*)0x7fff001fef45 = t80;
    *(uint8_t*)0x7fff001fef44 = t81;
    *(uint8_t*)0x7fff001fef43 = t82;
    *(uint8_t*)0x7fff001fef42 = t83;
    *(uint8_t*)0x7fff001fef41 = t84;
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
    *(uint8_t*)0x7fff001fef67 = t85;
    *(uint8_t*)0x7fff001fef66 = t86;
    *(uint8_t*)0x7fff001fef65 = t87;
    *(uint8_t*)0x7fff001fef64 = t88;
    *(uint8_t*)0x7fff001fef63 = t89;
    *(uint8_t*)0x7fff001fef62 = t90;
    *(uint8_t*)0x7fff001fef61 = t91;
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
    *(uint8_t*)0x7fff001fef97 = t92;
    *(uint8_t*)0x7fff001fef96 = t93;
    *(uint8_t*)0x7fff001fef95 = t94;
    *(uint8_t*)0x7fff001fef94 = t95;
    *(uint8_t*)0x7fff001fef93 = t96;
    *(uint8_t*)0x7fff001fef92 = t97;
    *(uint8_t*)0x7fff001fef91 = t98;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t99;
    *(uint8_t*)0x7fff001fef9e = t100;
    *(uint8_t*)0x7fff001fef9d = t101;
    *(uint8_t*)0x7fff001fef9c = t102;
    *(uint8_t*)0x7fff001fef9b = t103;
    *(uint8_t*)0x7fff001fef9a = t104;
    *(uint8_t*)0x7fff001fef99 = t105;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t106;
    *(uint8_t*)0x7fff001fefb6 = t107;
    *(uint8_t*)0x7fff001fefb5 = t108;
    *(uint8_t*)0x7fff001fefb4 = t109;
    *(uint8_t*)0x7fff001fefb3 = t110;
    *(uint8_t*)0x7fff001fefb2 = t111;
    *(uint8_t*)0x7fff001fefb1 = t112;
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

    // 0x14048c7e4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14157e68f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14157e6a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427cb3be: push rbp
    *(uint8_t*)0x7fff001fee37 = t85;
    *(uint8_t*)0x7fff001fee36 = t86;
    *(uint8_t*)0x7fff001fee35 = t87;
    *(uint8_t*)0x7fff001fee34 = t88;
    *(uint8_t*)0x7fff001fee33 = t89;
    *(uint8_t*)0x7fff001fee32 = t90;
    *(uint8_t*)0x7fff001fee31 = t91;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427cb3f5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1427cb418: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6ab738eeedbefa40;

    // 0x1427cb421: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1427cb431: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd6af707dff103148;

    // 0x1427cb437: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x1427cb445: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd6af707dff103147;

    // 0x1427cb44b: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1427cb454: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x1427cb462: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2958;

    // 0x1427cb48b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t113;
    *(uint8_t*)0x7fff001fed56 = t114;
    *(uint8_t*)0x7fff001fed55 = t115;
    *(uint8_t*)0x7fff001fed54 = t116;
    *(uint8_t*)0x7fff001fed53 = t117;
    *(uint8_t*)0x7fff001fed52 = t118;
    *(uint8_t*)0x7fff001fed51 = t119;
    *(uint64_t*)0x7fff001fed50 = v2996;

    // 0x1427cb49e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x28ea0dd8c73dba9e;

    // 0x1427cb4a4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3031;

    // 0x1427cb519: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3168;

    // 0x1427cb51d: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1427cb550: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3142;

    // 0x1427cb561: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3261;

    // 0x1427cb565: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1427cb5a5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3343;

    // 0x1427cb5a9: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1427cb612: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaeea890d8e545fd9;

    // 0x1427cb619: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1427cb627: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1427cb650: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3463;

    // 0x1427cb65e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2cf18368a4ab7d20;

    // 0x1427cb6a2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x61ed2869491ca777;

    // 0x1427cb71f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xac8c8ce12edfeeb8;

    // 0x1427cb728: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1427cb738: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3660;

    // 0x1427cb75b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3771;

    // 0x1427cb76f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x98edd2c46b643d74;

    // 0x1427cb7b5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1922c6a0a30c133;

    // 0x1427cb7be: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3970;

    // 0x1427cb80f: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x7;

    // 0x1427cb847: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4148;

    // 0x1427cb85b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4169;

    // 0x1427cb866: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x97;
    *(uint8_t*)0x7fff001fed66 = 0x97;
    *(uint8_t*)0x7fff001fed65 = 0xaa;
    *(uint8_t*)0x7fff001fed64 = 0x65;
    *(uint8_t*)0x7fff001fed63 = 0x54;
    *(uint8_t*)0x7fff001fed62 = 0xf3;
    *(uint8_t*)0x7fff001fed61 = 0xb2;
    *(uint64_t*)0x7fff001fed60 = v4188;

    // 0x1427cb872: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t120;
    *(uint8_t*)0x7fff001fed9e = t121;
    *(uint8_t*)0x7fff001fed9d = t122;
    *(uint8_t*)0x7fff001fed9c = t123;
    *(uint8_t*)0x7fff001fed9b = t124;
    *(uint8_t*)0x7fff001fed9a = t125;
    *(uint8_t*)0x7fff001fed99 = t126;
    *(uint64_t*)0x7fff001fed98 = v4201;

    // 0x1427cb87e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t127;
    *(uint8_t*)0x7fff001fed36 = t128;
    *(uint8_t*)0x7fff001fed35 = t129;
    *(uint8_t*)0x7fff001fed34 = t130;
    *(uint8_t*)0x7fff001fed33 = t131;
    *(uint8_t*)0x7fff001fed32 = t132;
    *(uint8_t*)0x7fff001fed31 = t133;
    *(uint64_t*)0x7fff001fed30 = v4214;

    // 0x1427cb88a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t134;
    *(uint8_t*)0x7fff001fed0e = t135;
    *(uint8_t*)0x7fff001fed0d = t136;
    *(uint8_t*)0x7fff001fed0c = t137;
    *(uint8_t*)0x7fff001fed0b = t138;
    *(uint8_t*)0x7fff001fed0a = t139;
    *(uint8_t*)0x7fff001fed09 = t140;
    *(uint64_t*)0x7fff001fed08 = v4227;

    // 0x1427cb899: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v4240;

    // 0x1427cb8a8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t141;
    *(uint8_t*)0x7fff001fed2e = t142;
    *(uint8_t*)0x7fff001fed2d = t143;
    *(uint8_t*)0x7fff001fed2c = t144;
    *(uint8_t*)0x7fff001fed2b = t145;
    *(uint8_t*)0x7fff001fed2a = t146;
    *(uint8_t*)0x7fff001fed29 = t147;
    *(uint64_t*)0x7fff001fed28 = v4253;

    // 0x1427cb8b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t148;
    *(uint8_t*)0x7fff001fed76 = t149;
    *(uint8_t*)0x7fff001fed75 = t150;
    *(uint8_t*)0x7fff001fed74 = t151;
    *(uint8_t*)0x7fff001fed73 = t152;
    *(uint8_t*)0x7fff001fed72 = t153;
    *(uint8_t*)0x7fff001fed71 = t154;
    *(uint64_t*)0x7fff001fed70 = v4266;

    // 0x1427cb8ce: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4281;

    // 0x1427cb8dd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t155;
    *(uint8_t*)0x7fff001fed16 = t156;
    *(uint8_t*)0x7fff001fed15 = t157;
    *(uint8_t*)0x7fff001fed14 = t158;
    *(uint8_t*)0x7fff001fed13 = t159;
    *(uint8_t*)0x7fff001fed12 = t160;
    *(uint8_t*)0x7fff001fed11 = t161;
    *(uint64_t*)0x7fff001fed10 = v4294;

    // 0x1427cb8ec: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4307;

    // 0x1427cb908: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4324;

    // 0x1427cb9b3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v4495;

    // 0x1427cba0f: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t162;
    *(uint8_t*)0x7fff001fed7e = t163;
    *(uint8_t*)0x7fff001fed7d = t164;
    *(uint8_t*)0x7fff001fed7c = t165;
    *(uint8_t*)0x7fff001fed7b = t166;
    *(uint8_t*)0x7fff001fed7a = t167;
    *(uint8_t*)0x7fff001fed79 = t168;
    *(uint64_t*)0x7fff001fed78 = v4279;

    // 0x1427cba2a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = t169;
    *(uint8_t*)0x7fff001ff026 = t170;
    *(uint8_t*)0x7fff001ff025 = t171;
    *(uint8_t*)0x7fff001ff024 = t172;
    *(uint8_t*)0x7fff001ff023 = t173;
    *(uint8_t*)0x7fff001ff022 = t174;
    *(uint8_t*)0x7fff001ff021 = t175;
    *(uint64_t*)0x7fff001ff020 = v4637;

    // 0x1427cba6b: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x1427cbacb: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x1c;
    *(uint8_t*)0x7fff001fed4e = 0xd4;
    *(uint8_t*)0x7fff001fed4d = 0x8d;
    *(uint8_t*)0x7fff001fed4c = 0xf0;
    *(uint8_t*)0x7fff001fed4b = 0x78;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0x7d;
    *(uint64_t*)0x7fff001fed48 = v2796;

    // 0x1427cbb58: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1427cbba7: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5088;

    // 0x1427cbbb1: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427cbbed: cmp rbx, r15
    *(bytes<0>*)<sym> = v4973;

    // 0x1427cbbf3: cmp r12, r15
    *(bytes<0>*)<sym> = v5026;

    // 0x1427cbc04: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427cbc15: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5246;

    // 0x1427cbc34: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x80;
    *(uint8_t*)0x7fff001fee0e = 0x1d;
    *(uint8_t*)0x7fff001fee0d = 0xd0;
    *(uint8_t*)0x7fff001fee0c = 0x40;
    *(uint8_t*)0x7fff001fee0b = 0xc4;
    *(uint8_t*)0x7fff001fee0a = 0x71;
    *(uint8_t*)0x7fff001fee09 = 0xb1;
    *(uint64_t*)0x7fff001fee08 = v5292;

    // 0x1427cbc78: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v5353;

    // 0x1427cbd53: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xc5;
    *(uint8_t*)0x7fff001fed46 = 0x3a;
    *(uint8_t*)0x7fff001fed45 = 0xb7;
    *(uint8_t*)0x7fff001fed44 = 0xd8;
    *(uint8_t*)0x7fff001fed43 = 0xf0;
    *(uint8_t*)0x7fff001fed42 = 0x28;
    *(uint8_t*)0x7fff001fed41 = 0x45;
    *(uint64_t*)0x7fff001fed40 = v5612;

    // 0x1427cbdac: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa639d2927cd39c3f;

    // 0x1427cbdca: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5757;

    // 0x1427cbdf0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5800;

    // 0x1427cbe8f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x7e;
    *(uint8_t*)0x7fff001fedc6 = 0xf7;
    *(uint8_t*)0x7fff001fedc5 = 0x3c;
    *(uint8_t*)0x7fff001fedc4 = 0xa8;
    *(uint8_t*)0x7fff001fedc3 = 0x73;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x6;
    *(uint64_t*)0x7fff001fedc0 = v6009;

    // 0x1427cbea3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6037;

    // 0x1427cbed1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x64;
    *(uint8_t*)0x7fff001fedce = 0xe5;
    *(uint8_t*)0x7fff001fedcd = 0x72;
    *(uint8_t*)0x7fff001fedcc = 0x7a;
    *(uint8_t*)0x7fff001fedcb = 0xa5;
    *(uint8_t*)0x7fff001fedca = 0xc0;
    *(uint8_t*)0x7fff001fedc9 = 0xde;
    *(uint64_t*)0x7fff001fedc8 = v6086;

    // 0x1427cbee2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x8d;
    *(uint8_t*)0x7fff001fedd6 = 0x46;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0x77;
    *(uint8_t*)0x7fff001fedd3 = 0xe8;
    *(uint8_t*)0x7fff001fedd2 = 0x92;
    *(uint8_t*)0x7fff001fedd1 = 0x1f;
    *(uint64_t*)0x7fff001fedd0 = v6106;

    // 0x1427cbef3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x28;
    *(uint8_t*)0x7fff001fedde = 0xa6;
    *(uint8_t*)0x7fff001feddd = 0xde;
    *(uint8_t*)0x7fff001feddc = 0xa1;
    *(uint8_t*)0x7fff001feddb = 0x33;
    *(uint8_t*)0x7fff001fedda = 0x46;
    *(uint8_t*)0x7fff001fedd9 = 0x94;
    *(uint64_t*)0x7fff001fedd8 = v6126;

    // 0x1427cbf4e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5996;

    // 0x1427cbf6d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x7f;
    *(uint8_t*)0x7fff001fedfe = 0xe2;
    *(uint8_t*)0x7fff001fedfd = 0x2f;
    *(uint8_t*)0x7fff001fedfc = 0xbf;
    *(uint8_t*)0x7fff001fedfb = 0x3b;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0x4e;
    *(uint64_t*)0x7fff001fedf8 = v6293;

    // 0x1427cbf78: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6314;

    // 0x1427cbf89: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5733;

    // 0x1427cbf90: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5733;

    // 0x1427cbfb0: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6379;

    // 0x1427cbfd4: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6215;

    // 0x1427cbfef: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x73;
    *(uint8_t*)0x7fff001fedae = 0xa9;
    *(uint8_t*)0x7fff001fedad = 0x8a;
    *(uint8_t*)0x7fff001fedac = 0xaf;
    *(uint8_t*)0x7fff001fedab = 0x9d;
    *(uint8_t*)0x7fff001fedaa = 0xc4;
    *(uint8_t*)0x7fff001feda9 = 0x1d;
    *(uint64_t*)0x7fff001feda8 = v6459;

    // 0x1427cc01d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t176;
    *(uint8_t*)0x7fff001fed9e = t177;
    *(uint8_t*)0x7fff001fed9d = t178;
    *(uint8_t*)0x7fff001fed9c = t179;
    *(uint8_t*)0x7fff001fed9b = t180;
    *(uint8_t*)0x7fff001fed9a = t181;
    *(uint8_t*)0x7fff001fed99 = t182;
    *(uint64_t*)0x7fff001fed98 = v6496;

    // 0x1427cc024: mov eax, eax
    *(bytes<0>*)<sym> = t183;

    // 0x1427cc057: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6595;

    // 0x1427cc066: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = 0x73;
    *(uint8_t*)0x7fff001fee46 = 0xa9;
    *(uint8_t*)0x7fff001fee45 = 0x8a;
    *(uint8_t*)0x7fff001fee44 = 0xaf;
    *(uint8_t*)0x7fff001fee43 = 0x9d;
    *(uint8_t*)0x7fff001fee42 = 0xc4;
    *(uint8_t*)0x7fff001fee41 = 0x1d;
    *(uint64_t*)0x7fff001fee40 = v6459;

    // 0x1427cc069: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
    *(uint64_t*)0x7fff001fee48 = v6617;

    // 0x1427cc0e0: mov qword ptr [r11 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6767;

    // 0x1427cc13d: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x12;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6892;

    // 0x1427cc174: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x80;
    *(uint8_t*)0x7fff001fef36 = 0x1d;
    *(uint8_t*)0x7fff001fef35 = 0xd0;
    *(uint8_t*)0x7fff001fef34 = 0x40;
    *(uint8_t*)0x7fff001fef33 = 0xc4;
    *(uint8_t*)0x7fff001fef32 = 0x71;
    *(uint8_t*)0x7fff001fef31 = 0xb1;
    *(uint64_t*)0x7fff001fef30 = v6975;

    // 0x1427cc1f4: mov qword ptr [r11 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t191;
    *(uint8_t*)0x7fff001fef46 = t192;
    *(uint8_t*)0x7fff001fef45 = t193;
    *(uint8_t*)0x7fff001fef44 = t194;
    *(uint8_t*)0x7fff001fef43 = t195;
    *(uint8_t*)0x7fff001fef42 = t196;
    *(uint8_t*)0x7fff001fef41 = t197;
    *(uint64_t*)0x7fff001fef40 = v7119;

    // 0x1427cc21b: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t198;
    *(uint8_t*)0x7fff001fef96 = t199;
    *(uint8_t*)0x7fff001fef95 = t200;
    *(uint8_t*)0x7fff001fef94 = t201;
    *(uint8_t*)0x7fff001fef93 = t202;
    *(uint8_t*)0x7fff001fef92 = t203;
    *(uint8_t*)0x7fff001fef91 = t204;
    *(uint64_t*)0x7fff001fef90 = v7155;

    // 0x1427cc248: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7197;

    // 0x1427cc24f: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7184;

    // 0x1427cc2b5: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x2;
    *(uint64_t*)0x7fff001fefb0 = v7333;

    // 0x1427cc322: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x7f;
    *(uint8_t*)0x7fff001fefde = 0x34;
    *(uint8_t*)0x7fff001fefdd = 0xb9;
    *(uint8_t*)0x7fff001fefdc = 0x49;
    *(uint8_t*)0x7fff001fefdb = 0xd0;
    *(uint8_t*)0x7fff001fefda = 0xad;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v7444;

    // 0x1403c7b9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x1403c7ba3;

    // 0x1403c7bab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x1403c7baf;

    // 0x801dd040c471c873: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = 0x2;
```
