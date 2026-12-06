# Devirtualized pseudocode — chain driver_1403bec04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bec04` |
| seed | `0xdb92db6951a0c5a7` |
| insns_emulated | `4000` |
| expected_insns | `726` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc23adf5e49778ec2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 726 |
| raw mem_writes | 7365 |
| stmts after lifting | 8091 |
| constant-only writes before fold | 7518 |
| constant-only writes after fold  | 7518 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 6921 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x157bc917de89a709
   rdx = 0xc23adf5e497775e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc23adf5e49778ec4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2929)
    t2 = zext<?>(v2932)
    t3 = (v2903 * v2933)
    t4 = (v2921 + v2940)
    t5 = (v2975 * v2933)
    t6 = (v2993 + v3001)
    t7 = (v3036 * v2933)
    t8 = (v3054 + v3062)
    t9 = (v3170 * v2933)
   t10 = (v3188 + v3196)
   t11 = (v3239 * v2933)
   t12 = (v3261 + v3269)
   t13 = (v3293 + v3285)
   t14 = (v3346 * v2933)
   t15 = (v3373 + v3381)
   t16 = (v3412 * v2933)
   t17 = (v3453 + v3449)
   t18 = (v3481 + v3473)
   t19 = (v3542 * v2933)
   t20 = (v3569 + v3588)
   t21 = (v3619 * v2933)
   t22 = (v3631 + v3627)
   t23 = (v3659 + v3651)
   t24 = (v5644 - v5646)
   t25 = (v5663 + v5646)
   t26 = -(v5917)
   t27 = (v5941 - v5933)
   t28 = -(v5933)
   t29 = concat(extract<63:8>(v6446), 0x0)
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
  t114 = extract<63:56>(v2794)
  t115 = extract<55:48>(v2794)
  t116 = extract<47:40>(v2794)
  t117 = extract<39:32>(v2794)
  t118 = extract<31:24>(v2794)
  t119 = extract<23:16>(v2794)
  t120 = extract<15:8>(v2794)
  t121 = extract<31:0>(v2794)
  t122 = (v2929 >> 0x1f)
  t123 = extract<63:56>(v3295)
  t124 = extract<55:48>(v3295)
  t125 = extract<47:40>(v3295)
  t126 = extract<39:32>(v3295)
  t127 = extract<31:24>(v3295)
  t128 = extract<23:16>(v3295)
  t129 = extract<15:8>(v3295)
  t130 = extract<63:56>(v2933)
  t131 = extract<55:48>(v2933)
  t132 = extract<47:40>(v2933)
  t133 = extract<39:32>(v2933)
  t134 = extract<31:24>(v2932)
  t135 = extract<23:16>(v2932)
  t136 = extract<15:8>(v2932)
  t137 = extract<63:56>(v4231)
  t138 = extract<55:48>(v4231)
  t139 = extract<47:40>(v4231)
  t140 = extract<39:32>(v4231)
  t141 = extract<31:24>(v4231)
  t142 = extract<23:16>(v4231)
  t143 = extract<15:8>(v4231)
  t144 = extract<63:56>(v4244)
  t145 = extract<55:48>(v4244)
  t146 = extract<47:40>(v4244)
  t147 = extract<39:32>(v4244)
  t148 = extract<31:24>(v4244)
  t149 = extract<23:16>(v4244)
  t150 = extract<15:8>(v4244)
  t151 = extract<63:56>(v4257)
  t152 = extract<55:48>(v4257)
  t153 = extract<47:40>(v4257)
  t154 = extract<39:32>(v4257)
  t155 = extract<31:24>(v4257)
  t156 = extract<23:16>(v4257)
  t157 = extract<15:8>(v4257)
  t158 = extract<63:56>(v4270)
  t159 = extract<55:48>(v4270)
  t160 = extract<47:40>(v4270)
  t161 = extract<39:32>(v4270)
  t162 = extract<31:24>(v4270)
  t163 = extract<23:16>(v4270)
  t164 = extract<15:8>(v4270)
  t165 = extract<63:56>(v4283)
  t166 = extract<55:48>(v4283)
  t167 = extract<47:40>(v4283)
  t168 = extract<39:32>(v4283)
  t169 = extract<31:24>(v4283)
  t170 = extract<23:16>(v4283)
  t171 = extract<15:8>(v4283)
  t172 = extract<63:56>(v4296)
  t173 = extract<55:48>(v4296)
  t174 = extract<47:40>(v4296)
  t175 = extract<39:32>(v4296)
  t176 = extract<31:24>(v4296)
  t177 = extract<23:16>(v4296)
  t178 = extract<15:8>(v4296)
  t179 = extract<63:56>(v5667)
  t180 = extract<55:48>(v5667)
  t181 = extract<47:40>(v5667)
  t182 = extract<39:32>(v5667)
  t183 = extract<31:24>(v5667)
  t184 = extract<23:16>(v5667)
  t185 = extract<15:8>(v5667)
  t186 = extract<63:56>(v5801)
  t187 = extract<55:48>(v5801)
  t188 = extract<47:40>(v5801)
  t189 = extract<39:32>(v5801)
  t190 = extract<31:24>(v5801)
  t191 = extract<23:16>(v5801)
  t192 = extract<15:8>(v5801)
  t193 = extract<63:56>(v5898)
  t194 = extract<55:48>(v5898)
  t195 = extract<47:40>(v5898)
  t196 = extract<39:32>(v5898)
  t197 = extract<31:24>(v5898)
  t198 = extract<23:16>(v5898)
  t199 = extract<15:8>(v5898)
  t200 = extract<63:56>(v6015)
  t201 = extract<55:48>(v6015)
  t202 = extract<47:40>(v6015)
  t203 = extract<39:32>(v6015)
  t204 = extract<31:24>(v6015)
  t205 = extract<23:16>(v6015)
  t206 = extract<15:8>(v6015)
  t207 = extract<63:56>(v6416)
  t208 = extract<55:48>(v6416)
  t209 = extract<47:40>(v6416)
  t210 = extract<39:32>(v6416)
  t211 = extract<31:24>(v6416)
  t212 = extract<23:16>(v6416)
  t213 = extract<15:8>(v6416)
  t214 = extract<63:56>(v6446)
  t215 = extract<55:48>(v6446)
  t216 = extract<47:40>(v6446)
  t217 = extract<39:32>(v6446)
  t218 = extract<31:24>(v6446)
  t219 = extract<23:16>(v6446)
  t220 = extract<15:8>(v6446)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14280a170: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406a6593: mov rbp, rsp
    rbp = v2770;

    // 0x1406a659d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406a65a5: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1406a65b4: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1406a65eb: mov rax, r15
    rax = v2792;

    // 0x1406a6605: mov rsi, r8
    rsi = v2879;

    // 0x1406a660b: mov rdi, rsi
    rdi = v2883;

    // 0x1406a662e: mov ecx, r11d
    rcx = t1;

    // 0x1406a6631: shr ecx, 0x1f
    rcx = t2;

    // 0x1406a6634: imul r9, rcx
    r9 = t3;

    // 0x1406a6638: add rdi, r9
    rdi = t4;

    // 0x1406a663b: mov r14, rdi
    r14 = v2944;

    // 0x1406a664b: mov rdi, rsi
    rdi = v2883;

    // 0x1406a666e: imul r9, rcx
    r9 = t5;

    // 0x1406a6672: add rdi, r9
    rdi = t6;

    // 0x1406a6675: mov r13, rdi
    r13 = v3005;

    // 0x1406a6685: mov rdi, rsi
    rdi = v2883;

    // 0x1406a66a8: imul r11, rcx
    r11 = t7;

    // 0x1406a66ac: add rdi, r11
    rdi = t8;

    // 0x1406a66ea: mov rdx, rsi
    rdx = v2883;

    // 0x1406a670d: imul r14, rcx
    r14 = t9;

    // 0x1406a6711: add r9, r14
    r9 = t10;

    // 0x1406a6721: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1406a672c: mov r11, r8
    r11 = v3219;

    // 0x1406a673f: mov r11, rdx
    r11 = v3217;

    // 0x1406a6742: mov r13, rdx
    r13 = v3217;

    // 0x1406a674f: imul r14, rcx
    r14 = t11;

    // 0x1406a6753: add r11, r14
    r11 = t12;

    // 0x1406a675a: sub r11, r9
    r11 = v3273;

    // 0x1406a6767: add rax, r11
    rax = t13;

    // 0x1406a677b: mov rax, rsi
    rax = v2883;

    // 0x1406a67af: imul r12, rcx
    r12 = t14;

    // 0x1406a67b3: add r11, r12
    r11 = t15;

    // 0x1406a67d3: mov r8, r13
    r8 = v3249;

    // 0x1406a67e3: imul r12, rcx
    r12 = t16;

    // 0x1406a67ea: add r8, r12
    r8 = t17;

    // 0x1406a67f1: sub r8, r11
    r8 = v3461;

    // 0x1406a67fe: add r14, r8
    r14 = t18;

    // 0x1406a6804: add rdi, r11
    rdi = v3491;

    // 0x1406a6807: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2856;

    // 0x1406a680f: add rdi, r14
    rdi = v3499;

    // 0x1406a681f: mov r8, rsi
    r8 = v2883;

    // 0x1406a6853: imul r12, rcx
    r12 = t19;

    // 0x1406a6857: add r8, r12
    r8 = t20;

    // 0x1406a6877: imul r12, rcx
    r12 = t21;

    // 0x1406a687e: add r11, r12
    r11 = t22;

    // 0x1406a6885: sub r11, r8
    r11 = v3639;

    // 0x1406a6892: add rsi, r11
    rsi = t23;

    // 0x1406a6895: mov rcx, rax
    rcx = v3552;

    // 0x1406a689b: add rcx, r8
    rcx = v3671;

    // 0x1406a68a2: add rcx, rsi
    rcx = v3679;

    // 0x1406a68eb: sub rsi, r8
    rsi = v3770;

    // 0x1406a68fe: add rcx, r8
    rcx = v3796;

    // 0x1406a6912: mov r14, rdx
    r14 = v3507;

    // 0x1406a6915: add rsi, r11
    rsi = v3814;

    // 0x1406a691c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x1406a6920: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x1406a6931: mov r11, rax
    r11 = v3849;

    // 0x1406a6934: xor r11, r8
    r11 = v3851;

    // 0x1406a693b: mov rcx, r11
    rcx = v3862;

    // 0x1406a6942: mov rsi, r11
    rsi = v3862;

    // 0x1406a6959: mov r12, rax
    r12 = v3849;

    // 0x1406a695c: mov r10, rax
    r10 = v3849;

    // 0x1406a695f: xor r12, r11
    r12 = v3898;

    // 0x1406a6966: mov rcx, r12
    rcx = v3911;

    // 0x1406a696d: mov rax, r12
    rax = v3911;

    // 0x1406a698c: mov r11, r10
    r11 = v3902;

    // 0x1406a698f: xor r11, r8
    r11 = v3955;

    // 0x1406a6996: mov rcx, r11
    rcx = v3966;

    // 0x1406a699d: mov r12, r11
    r12 = v3966;

    // 0x1406a69c8: mov r12, r10
    r12 = v3902;

    // 0x1406a69d2: xor r12, r11
    r12 = v4022;

    // 0x1406a69d9: mov rcx, r12
    rcx = v4044;

    // 0x1406a69e0: mov r13, r12
    r13 = v4044;

    // 0x1406a6a01: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3295;

    // 0x1406a6a34: mov rax, r10
    rax = v3902;

    // 0x1406a6a37: xor rax, r8
    rax = v4150;

    // 0x1406a6a3e: mov rcx, rax
    rcx = v4161;

    // 0x1406a6a45: mov r12, rax
    r12 = v4161;

    // 0x1406a6a66: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1406a6a6d: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x1406a6a75: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x1406a6a80: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x1406a6a8e: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x1406a6a9c: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x1406a6aaa: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x1406a6abc: mov rax, qword ptr [rbp - 0x18]
    rax = v3085;

    // 0x1406a6ac4: mov rax, qword ptr [rbp - 0x10]
    rax = v3100;

    // 0x1406a6acc: mov rax, qword ptr [rbp - 8]
    rax = v3115;

    // 0x1406a6ad0: mov rax, qword ptr [rax + rcx]
    rax = v4313;

    // 0x1406a6adb: lea rax, [r9 + rcx]
    rax = v4309;

    // 0x1406a6adf: mov rax, qword ptr [rdx + rax]
    rax = v4313;

    // 0x1406a6b0b: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x1406a6b14: mov rdi, rax
    rdi = v4392;

    // 0x1406a6b28: sub r9, r13
    r9 = v4412;

    // 0x1406a6b35: mov rsi, r8
    rsi = v4360;

    // 0x1406a6b38: xor rsi, rdx
    rsi = v4422;

    // 0x1406a6b3f: mov rcx, rsi
    rcx = v4433;

    // 0x1406a6b46: mov rax, rsi
    rax = v4433;

    // 0x1406a6b54: add r9, r13
    r9 = v4384;

    // 0x1406a6b68: mov rdi, r8
    rdi = v4360;

    // 0x1406a6b6b: xor rdi, rsi
    rdi = v4485;

    // 0x1406a6b72: mov rcx, rdi
    rcx = v4496;

    // 0x1406a6b79: mov rdx, rdi
    rdx = v4496;

    // 0x1406a6b97: mov rdi, r8
    rdi = v4360;

    // 0x1406a6b9a: xor rdi, rsi
    rdi = v4543;

    // 0x1406a6ba1: mov rcx, rdi
    rcx = v4554;

    // 0x1406a6ba8: mov r11, rdi
    r11 = v4554;

    // 0x1406a6baf: shr r11, cl
    r11 = v4569;

    // 0x1406a6be6: sub rdi, r9
    rdi = v4628;

    // 0x1406a6bf5: mov r11, rdi
    r11 = v4651;

    // 0x1406a6c0a: mov r10, r8
    r10 = v4360;

    // 0x1406a6c11: mov rdi, r8
    rdi = v4360;

    // 0x1406a6c14: xor rdi, rsi
    rdi = v4673;

    // 0x1406a6c1b: mov rcx, rdi
    rcx = v4697;

    // 0x1406a6c22: mov rbx, rdi
    rbx = v4697;

    // 0x1406a6c49: mov r8, rsi
    r8 = v4761;

    // 0x1406a6c56: mov rdi, r10
    rdi = v4675;

    // 0x1406a6c59: xor rdi, rsi
    rdi = v4765;

    // 0x1406a6c60: mov rcx, rdi
    rcx = v4776;

    // 0x1406a6c67: mov rbx, rdi
    rbx = v4776;

    // 0x1406a6c77: mov r10, r8
    r10 = v4807;

    // 0x1406a6c88: sub rbx, r9
    rbx = v4838;

    // 0x1406a6c8b: sub rbx, r11
    rbx = v4845;

    // 0x1406a6c8e: mov rdi, r11
    rdi = v4655;

    // 0x1406a6cac: mov rbx, r15
    rbx = v4313;

    // 0x1406a6caf: xor rbx, r8
    rbx = v4884;

    // 0x1406a6cb6: mov rcx, rbx
    rcx = v4895;

    // 0x1406a6cbd: mov rdx, rbx
    rdx = v4895;

    // 0x1406a6cd1: mov rax, r15
    rax = v4313;

    // 0x1406a6cd4: xor rax, r13
    rax = v4924;

    // 0x1406a6cdb: mov rcx, rax
    rcx = v4935;

    // 0x1406a6ce2: mov rsi, rax
    rsi = v4935;

    // 0x1406a6d14: mov rdx, r15
    rdx = v4313;

    // 0x1406a6d17: xor rdx, rax
    rdx = v5002;

    // 0x1406a6d1e: mov rcx, rdx
    rcx = v5013;

    // 0x1406a6d25: mov r8, rdx
    r8 = v5013;

    // 0x1406a6d4d: mov rax, r14
    rax = v3826;

    // 0x1406a6d69: sub rdx, rdi
    rdx = v5099;

    // 0x1406a6d88: mov r10, r15
    r10 = v4313;

    // 0x1406a6d8b: xor r10, r8
    r10 = v5135;

    // 0x1406a6d92: mov rcx, r10
    rcx = v5146;

    // 0x1406a6d99: mov r13, r10
    r13 = v5146;

    // 0x1406a6dad: mov r14, qword ptr [rbp - 0x30]
    r14 = v3828;

    // 0x1406a6db1: mov r12, qword ptr [rbp - 0x80]
    r12 = v3691;

    // 0x1406a6dc2: mov r8, rax
    r8 = v5075;

    // 0x1406a6de4: xor r15, r10
    r15 = v5238;

    // 0x1406a6deb: mov rcx, r15
    rcx = v5247;

    // 0x1406a6df2: mov r14, r15
    r14 = v5247;

    // 0x1406a6e0b: mov rcx, r14
    rcx = v5296;

    // 0x1406a6e0e: sub rcx, r9
    rcx = v5303;

    // 0x1406a6e11: sub rcx, qword ptr [rbp - 0x58]
    rcx = v5305;

    // 0x1406a6e15: sub rcx, r11
    rcx = v5313;

    // 0x1406a6e18: sub rcx, rdx
    rcx = v5321;

    // 0x1406a6e28: mov rcx, r8
    rcx = v5210;

    // 0x1406a6e32: mov rbx, rax
    rbx = v5278;

    // 0x1406a6e39: add rdi, rdx
    rdi = v5122;

    // 0x1406a6e3c: add rdi, rsi
    rdi = v5356;

    // 0x1406a6e49: sub rax, rdi
    rax = v5389;

    // 0x1406a6e4c: add r9, qword ptr [rbp - 0x28]
    r9 = v4218;

    // 0x1406a6e50: add r9, qword ptr [rbp - 0x60]
    r9 = v5399;

    // 0x1406a6e54: add r9, rdx
    r9 = v5407;

    // 0x1406a6e57: add r9, rsi
    r9 = v5415;

    // 0x1406a6e6e: mov r11, rcx
    r11 = v5441;

    // 0x1406a6e75: add r10, rax
    r10 = v5433;

    // 0x1406a6e78: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4231;

    // 0x1406a6e7c: mov r12, qword ptr [rbp - 0x40]
    r12 = v4360;

    // 0x1406a6e80: sub rdi, r12
    rdi = v5468;

    // 0x1406a6e83: mov rax, qword ptr [rbp - 0x10]
    rax = v4807;

    // 0x1406a6e87: or rax, qword ptr [rbp - 0x18]
    rax = v4638;

    // 0x1406a6e8b: mov rdx, rax
    rdx = v5482;

    // 0x1406a6e92: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x1406a6e9f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4345;

    // 0x1406a6ea3: mov rsi, r8
    rsi = v5514;

    // 0x1406a6ea9: sub rsi, r12
    rsi = v5518;

    // 0x1406a6eac: sub rsi, rdx
    rsi = v5525;

    // 0x1406a6eaf: sub rdi, rdx
    rdi = v5472;

    // 0x1406a6eb2: add rdx, r12
    rdx = v5470;

    // 0x1406a6eba: add rdx, rsi
    rdx = v5557;

    // 0x1406a6ebd: sub rdi, rsi
    rdi = v5541;

    // 0x1406a6ec0: mov rcx, rbx
    rcx = v5360;

    // 0x1406a6ec3: or rcx, r11
    rcx = v5447;

    // 0x1406a6ec6: mov rsi, rdi
    rsi = v5569;

    // 0x1406a6ecd: add rsi, rdx
    rsi = v5561;

    // 0x1406a6ed0: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1406a6ee8: or rdx, qword ptr [rbp - 0xe0]
    rdx = v2826;

    // 0x1406a6eef: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4244;

    // 0x1406a6ef6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4283;

    // 0x1406a6efd: sub rsi, rdi
    rsi = t24;

    // 0x1406a6f00: or rdx, rcx
    rdx = v5637;

    // 0x1406a6f03: imul rsi, rdx
    rsi = v5648;

    // 0x1406a6f07: add rsi, rdi
    rsi = t25;

    // 0x1406a6f0f: mov rsi, r8
    rsi = v5514;

    // 0x1406a6f2d: and r11, r15
    r11 = v5708;

    // 0x1406a6f4d: or r13, r15
    r13 = v5742;

    // 0x1406a6f50: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4270;

    // 0x1406a6f57: sub rsi, r13
    rsi = v5787;

    // 0x1406a6f5a: imul rsi, rdx
    rsi = v5789;

    // 0x1406a6f5e: add rsi, r13
    rsi = v5797;

    // 0x1406a6f76: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3902;

    // 0x1406a6f9a: imul rdi, rdx
    rdi = v5841;

    // 0x1406a6fa9: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1406a6fb0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4330;

    // 0x1406a6fb7: sub rsi, rdi
    rsi = v5882;

    // 0x1406a6fba: imul rsi, rdx
    rsi = v5886;

    // 0x1406a6fbe: add rsi, rdi
    rsi = v5894;

    // 0x1406a6fc9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4257;

    // 0x1406a6fd0: sub r8, rdx
    r8 = t26;

    // 0x1406a6fd3: mov r11, qword ptr [rbp - 0x98]
    r11 = v4392;

    // 0x1406a6fde: add r8, rdx
    r8 = v5917;

    // 0x1406a6fe1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4296;

    // 0x1406a6fe8: sub rdx, r8
    rdx = t27;

    // 0x1406a6fef: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4360;

    // 0x1406a6ff3: sub rdi, r8
    rdi = t28;

    // 0x1406a6ff6: add r8, rax
    r8 = v5933;

    // 0x1406a6ff9: sub rdi, rax
    rdi = v5957;

    // 0x1406a6ffc: sub rdx, rax
    rdx = v5943;

    // 0x1406a6fff: mov r15, qword ptr [rbp - 8]
    r15 = v5109;

    // 0x1406a7007: add r8, rdi
    r8 = v5965;

    // 0x1406a700a: sub rdx, rdi
    rdx = v5981;

    // 0x1406a7011: add rdx, r8
    rdx = v5995;

    // 0x1406a7026: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4218;

    // 0x1406a702e: mov r8, qword ptr [rbp - 0x18]
    r8 = v4638;

    // 0x1406a7043: sub rsi, rcx
    rsi = v6036;

    // 0x1406a7056: mov r13, qword ptr [rbp - 0x30]
    r13 = v5278;

    // 0x1406a705e: sub rsi, rdi
    rsi = v6056;

    // 0x1406a7064: add rdi, rcx
    rdi = v6042;

    // 0x1406a7071: add rax, rdi
    rax = v6112;

    // 0x1406a7074: mov r9, qword ptr [rbp - 0x20]
    r9 = v5441;

    // 0x1406a707c: add rax, rsi
    rax = v6114;

    // 0x1406a70a0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4366;

    // 0x1406a70c3: add rdx, rcx
    rdx = v6180;

    // 0x1406a70ca: sub rcx, rdx
    rcx = v6176;

    // 0x1406a70d7: lea rsi, [rcx + r11]
    rsi = v6202;

    // 0x1406a70df: sub rcx, rsi
    rcx = v6194;

    // 0x1406a70ec: add rdi, rcx
    rdi = v6218;

    // 0x1406a70f4: sub rcx, rdi
    rcx = v6210;

    // 0x1406a7101: add rbx, rcx
    rbx = v6240;

    // 0x1406a7108: sub rcx, rbx
    rcx = v6232;

    // 0x1406a7115: add r14, rcx
    r14 = v6262;

    // 0x1406a711c: sub rcx, r14
    rcx = v6254;

    // 0x1406a711f: add rcx, r11
    rcx = v6202;

    // 0x1406a7126: add rax, qword ptr [rbp - 0xd8]
    rax = v3249;

    // 0x1406a712d: add rax, rdx
    rax = v6296;

    // 0x1406a7130: add rax, rsi
    rax = v6304;

    // 0x1406a7133: add rax, rdi
    rax = v6312;

    // 0x1406a7136: add rax, rbx
    rax = v6320;

    // 0x1406a7139: add rax, r14
    rax = v6328;

    // 0x1406a713c: add rax, rcx
    rax = v6336;

    // 0x1406a7156: pop rbp
    rbp = v2057;

    // 0x14048f052: mov rsp, r12
    rsp = v5600;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5592;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5667;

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
    r9 = v5801;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5863;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5898;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6015;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6396;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6396;

    // 0x140016112: imul r9, r8
    r9 = 0x0;

    // 0x140016116: mov r10, r9
    r10 = v6512;

    // 0x14001611d: mov rcx, r9
    rcx = v6512;

    // 0x140016127: xor r10, r9
    r10 = v6534;

    // 0x14001612e: xor r10, rax
    r10 = v6548;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t29;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016155: xor rcx, rax
    rcx = v6569;

    // 0x140016158: xor rcx, rdx
    rcx = v6571;

    // 0x140016165: imul rax, r10
    rax = 0x0;

    // 0x140016170: sub rdx, rax
    rdx = v6591;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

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

    // 0x1403bec1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14280a181: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14280a192: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406a6592: push rbp
    *(uint8_t*)0x7fff001fee37 = t86;
    *(uint8_t*)0x7fff001fee36 = t87;
    *(uint8_t*)0x7fff001fee35 = t88;
    *(uint8_t*)0x7fff001fee34 = t89;
    *(uint8_t*)0x7fff001fee33 = t90;
    *(uint8_t*)0x7fff001fee32 = t91;
    *(uint8_t*)0x7fff001fee31 = t92;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406a65ad: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t114;
    *(uint8_t*)0x7fff001fed4e = t115;
    *(uint8_t*)0x7fff001fed4d = t116;
    *(uint8_t*)0x7fff001fed4c = t117;
    *(uint8_t*)0x7fff001fed4b = t118;
    *(uint8_t*)0x7fff001fed4a = t119;
    *(uint8_t*)0x7fff001fed49 = t120;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1406a65c8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8680b93613ab55df;

    // 0x1406a65ce: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2826;

    // 0x1406a65e1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8680b93613ab55e0;

    // 0x1406a662e: mov ecx, r11d
    *(bytes<0>*)<sym> = t121;

    // 0x1406a6631: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t122;

    // 0x1406a66af: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2856;

    // 0x1406a66b7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3085;

    // 0x1406a66bf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3100;

    // 0x1406a66c7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3115;

    // 0x1406a66d7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xb87bd7277a36a678;

    // 0x1406a676a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t123;
    *(uint8_t*)0x7fff001fee0e = t124;
    *(uint8_t*)0x7fff001fee0d = t125;
    *(uint8_t*)0x7fff001fee0c = t126;
    *(uint8_t*)0x7fff001fee0b = t127;
    *(uint8_t*)0x7fff001fee0a = t128;
    *(uint8_t*)0x7fff001fee09 = t129;
    *(uint64_t*)0x7fff001fee08 = v3295;

    // 0x1406a6781: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1406a67d6: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3249;

    // 0x1406a684f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t130;
    *(uint8_t*)0x7fff001fee16 = t131;
    *(uint8_t*)0x7fff001fee15 = t132;
    *(uint8_t*)0x7fff001fee14 = t133;
    *(uint8_t*)0x7fff001fee13 = t134;
    *(uint8_t*)0x7fff001fee12 = t135;
    *(uint8_t*)0x7fff001fee11 = t136;
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x1406a68a5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x62;
    *(uint8_t*)0x7fff001fedb6 = 0xd;
    *(uint8_t*)0x7fff001fedb5 = 0x4;
    *(uint8_t*)0x7fff001fedb4 = 0x70;
    *(uint8_t*)0x7fff001fedb3 = 0x3f;
    *(uint8_t*)0x7fff001fedb2 = 0x77;
    *(uint8_t*)0x7fff001fedb1 = 0x28;
    *(uint64_t*)0x7fff001fedb0 = v3691;

    // 0x1406a68c3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x2a;
    *(uint8_t*)0x7fff001fedfe = 0xaa;
    *(uint8_t*)0x7fff001fedfd = 0x9c;
    *(uint8_t*)0x7fff001fedfc = 0x71;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0x6a;
    *(uint8_t*)0x7fff001fedf9 = 0x43;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1406a6918: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3828;

    // 0x1406a69cb: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3902;

    // 0x1406a6a0c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xde;
    *(uint8_t*)0x7fff001fed64 = 0xaa;
    *(uint8_t*)0x7fff001fed63 = 0x6a;
    *(uint8_t*)0x7fff001fed62 = 0x93;
    *(uint8_t*)0x7fff001fed61 = 0x85;
    *(uint64_t*)0x7fff001fed60 = v4106;

    // 0x1406a6a63: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8981139a90831014;

    // 0x1406a6a69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0x1c;
    *(uint8_t*)0x7fff001fee0d = 0xc3;
    *(uint8_t*)0x7fff001fee0c = 0xbd;
    *(uint8_t*)0x7fff001fee0b = 0xca;
    *(uint8_t*)0x7fff001fee0a = 0x24;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4218;

    // 0x1406a6a71: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t137;
    *(uint8_t*)0x7fff001fedc6 = t138;
    *(uint8_t*)0x7fff001fedc5 = t139;
    *(uint8_t*)0x7fff001fedc4 = t140;
    *(uint8_t*)0x7fff001fedc3 = t141;
    *(uint8_t*)0x7fff001fedc2 = t142;
    *(uint8_t*)0x7fff001fedc1 = t143;
    *(uint64_t*)0x7fff001fedc0 = v4231;

    // 0x1406a6a79: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t144;
    *(uint8_t*)0x7fff001feda6 = t145;
    *(uint8_t*)0x7fff001feda5 = t146;
    *(uint8_t*)0x7fff001feda4 = t147;
    *(uint8_t*)0x7fff001feda3 = t148;
    *(uint8_t*)0x7fff001feda2 = t149;
    *(uint8_t*)0x7fff001feda1 = t150;
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x1406a6a87: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t151;
    *(uint8_t*)0x7fff001fed86 = t152;
    *(uint8_t*)0x7fff001fed85 = t153;
    *(uint8_t*)0x7fff001fed84 = t154;
    *(uint8_t*)0x7fff001fed83 = t155;
    *(uint8_t*)0x7fff001fed82 = t156;
    *(uint8_t*)0x7fff001fed81 = t157;
    *(uint64_t*)0x7fff001fed80 = v4257;

    // 0x1406a6a95: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t158;
    *(uint8_t*)0x7fff001fed96 = t159;
    *(uint8_t*)0x7fff001fed95 = t160;
    *(uint8_t*)0x7fff001fed94 = t161;
    *(uint8_t*)0x7fff001fed93 = t162;
    *(uint8_t*)0x7fff001fed92 = t163;
    *(uint8_t*)0x7fff001fed91 = t164;
    *(uint64_t*)0x7fff001fed90 = v4270;

    // 0x1406a6aa3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t165;
    *(uint8_t*)0x7fff001fedae = t166;
    *(uint8_t*)0x7fff001fedad = t167;
    *(uint8_t*)0x7fff001fedac = t168;
    *(uint8_t*)0x7fff001fedab = t169;
    *(uint8_t*)0x7fff001fedaa = t170;
    *(uint8_t*)0x7fff001feda9 = t171;
    *(uint64_t*)0x7fff001feda8 = v4283;

    // 0x1406a6ab1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t172;
    *(uint8_t*)0x7fff001fed76 = t173;
    *(uint8_t*)0x7fff001fed75 = t174;
    *(uint8_t*)0x7fff001fed74 = t175;
    *(uint8_t*)0x7fff001fed73 = t176;
    *(uint8_t*)0x7fff001fed72 = t177;
    *(uint8_t*)0x7fff001fed71 = t178;
    *(uint64_t*)0x7fff001fed70 = v4296;

    // 0x1406a6ac8: mov qword ptr [rax + rcx], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4313;

    // 0x1406a6ad4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4330;

    // 0x1406a6ae3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4345;

    // 0x1406a6b00: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4366;

    // 0x1406a6b17: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4392;

    // 0x1406a6bed: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4638;

    // 0x1406a6c0d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4360;

    // 0x1406a6c42: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x887732a0f5b04807;

    // 0x1406a6c7a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4807;

    // 0x1406a6c91: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4655;

    // 0x1406a6d57: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5084;

    // 0x1406a6d70: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5109;

    // 0x1406a6db5: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5177;

    // 0x1406a6dd4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa2ac7db3f45d6a47;

    // 0x1406a6e35: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5278;

    // 0x1406a6e71: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5441;

    // 0x1406a6ed4: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xc3;
    *(uint8_t*)0x7fff001fee46 = 0x1;
    *(uint8_t*)0x7fff001fee45 = 0x9;
    *(uint8_t*)0x7fff001fee44 = 0xe4;
    *(uint8_t*)0x7fff001fee43 = 0xde;
    *(uint8_t*)0x7fff001fee42 = 0x35;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v5460;

    // 0x1406a6ed8: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5592;

    // 0x1406a6f0a: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
    *(uint64_t*)0x7fff001fee70 = v5667;

    // 0x1406a6f33: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a6f40: cmp r11, r15
    *(bytes<0>*)<sym> = v5710;

    // 0x1406a6f61: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t186;
    *(uint8_t*)0x7fff001fef2e = t187;
    *(uint8_t*)0x7fff001fef2d = t188;
    *(uint8_t*)0x7fff001fef2c = t189;
    *(uint8_t*)0x7fff001fef2b = t190;
    *(uint8_t*)0x7fff001fef2a = t191;
    *(uint8_t*)0x7fff001fef29 = t192;
    *(uint64_t*)0x7fff001fef28 = v5801;

    // 0x1406a6fa1: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5863;

    // 0x1406a6fc1: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t193;
    *(uint8_t*)0x7fff001fef46 = t194;
    *(uint8_t*)0x7fff001fef45 = t195;
    *(uint8_t*)0x7fff001fef44 = t196;
    *(uint8_t*)0x7fff001fef43 = t197;
    *(uint8_t*)0x7fff001fef42 = t198;
    *(uint8_t*)0x7fff001fef41 = t199;
    *(uint64_t*)0x7fff001fef40 = v5898;

    // 0x1406a7014: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t200;
    *(uint8_t*)0x7fff001fefb6 = t201;
    *(uint8_t*)0x7fff001fefb5 = t202;
    *(uint8_t*)0x7fff001fefb4 = t203;
    *(uint8_t*)0x7fff001fefb3 = t204;
    *(uint8_t*)0x7fff001fefb2 = t205;
    *(uint8_t*)0x7fff001fefb1 = t206;
    *(uint64_t*)0x7fff001fefb0 = v6015;

    // 0x1406a707f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa0;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0x81;
    *(uint8_t*)0x7fff001fefdc = 0x43;
    *(uint8_t*)0x7fff001fefdb = 0xd;
    *(uint8_t*)0x7fff001fefda = 0x65;
    *(uint8_t*)0x7fff001fefd9 = 0xcd;
    *(uint64_t*)0x7fff001fefd8 = v6128;

    // 0x1406a708e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa6;
    *(uint8_t*)0x7fff001fefe6 = 0xe;
    *(uint8_t*)0x7fff001fefe5 = 0xd0;
    *(uint8_t*)0x7fff001fefe4 = 0x4e;
    *(uint8_t*)0x7fff001fefe3 = 0xe;
    *(uint8_t*)0x7fff001fefe2 = 0x8;
    *(uint8_t*)0x7fff001fefe1 = 0x1c;
    *(uint64_t*)0x7fff001fefe0 = v6147;

    // 0x14048f055: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14048f05a;

    // 0x14048f062: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14048f066;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t207;
    *(uint8_t*)0x7fff001feff6 = t208;
    *(uint8_t*)0x7fff001feff5 = t209;
    *(uint8_t*)0x7fff001feff4 = t210;
    *(uint8_t*)0x7fff001feff3 = t211;
    *(uint8_t*)0x7fff001feff2 = t212;
    *(uint8_t*)0x7fff001feff1 = t213;
    *(uint64_t*)0x7fff001feff0 = v6416;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t214;
    *(uint8_t*)0x7fff001fefee = t215;
    *(uint8_t*)0x7fff001fefed = t216;
    *(uint8_t*)0x7fff001fefec = t217;
    *(uint8_t*)0x7fff001fefeb = t218;
    *(uint8_t*)0x7fff001fefea = t219;
    *(uint8_t*)0x7fff001fefe9 = t220;
    *(uint64_t*)0x7fff001fefe8 = v6446;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc23adf5e49778ec2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
