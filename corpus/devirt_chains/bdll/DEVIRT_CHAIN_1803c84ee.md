# Devirtualized pseudocode — chain bdll_1803c84ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c84ee` |
| seed | `0x984f5692399a5e8` |
| insns_emulated | `1080` |
| expected_insns | `988` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 960 |
| raw mem_writes | 1218 |
| stmts after lifting | 2178 |
| constant-only writes before fold | 1458 |
| constant-only writes after fold  | 1458 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x44c9baf962fd703
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2846)
    t2 = (v3690 - v2846)
    t3 = (v4346 - v2846)
    t4 = (v4421 - v4344)
    t5 = (v4437 + v4429)
    t6 = (v4400 + v4344)
    t7 = (v6496 - v6498)
    t8 = (v6508 + v6500)
    t9 = (v7313 - v7293)
   t10 = (v7315 - v7303)
   t11 = (v7331 + v7323)
   t12 = (v7343 - v7341)
   t13 = (v7375 + v7305)
   t14 = (v7305 - v7341)
   t15 = (v7539 - v2998)
   t16 = (v7541 - v6570)
   t17 = (v7559 + v7557)
   t18 = (v7573 + v7569)
   t19 = (v7594 - v7596)
   t20 = (v7612 - v7596)
   t21 = (v8034 * v8032)
   t22 = (v8040 >> 0x20)
   t23 = (v8049 >> 0x3c)
   t24 = (v8042 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
   t25 = (v8058 ^ v8036)
   t26 = (v8065 * v8032)
   t27 = (v8072 ^ v8030)
   t28 = (v8083 * v8076)
   t29 = (v8089 ^ v8085)
   t30 = (v8076 * v8106)
   t31 = (v8112 ^ v8108)
   t32 = (v8131 * v8028)
   t33 = extract<127:64>((zext<?>(v8131) * 0x78359bc3))
   t34 = extract<63:0>(bvudiv(concat(v8134, v8133), 0x0))
   t35 = extract<63:0>(bvurem(concat(v8134, v8133), 0x0))
   t36 = extract<63:56>(v2059)
   t37 = extract<55:48>(v2059)
   t38 = extract<47:40>(v2059)
   t39 = extract<39:32>(v2059)
   t40 = extract<31:24>(v2059)
   t41 = extract<23:16>(v2059)
   t42 = extract<15:8>(v2059)
   t43 = extract<63:56>(v2050)
   t44 = extract<55:48>(v2050)
   t45 = extract<47:40>(v2050)
   t46 = extract<39:32>(v2050)
   t47 = extract<31:24>(v2050)
   t48 = extract<23:16>(v2050)
   t49 = extract<15:8>(v2050)
   t50 = extract<63:56>(v2056)
   t51 = extract<55:48>(v2056)
   t52 = extract<47:40>(v2056)
   t53 = extract<39:32>(v2056)
   t54 = extract<31:24>(v2056)
   t55 = extract<23:16>(v2056)
   t56 = extract<15:8>(v2056)
   t57 = extract<63:56>(v2048)
   t58 = extract<55:48>(v2048)
   t59 = extract<47:40>(v2048)
   t60 = extract<39:32>(v2048)
   t61 = extract<31:24>(v2048)
   t62 = extract<23:16>(v2048)
   t63 = extract<15:8>(v2048)
   t64 = extract<63:56>(v2049)
   t65 = extract<55:48>(v2049)
   t66 = extract<47:40>(v2049)
   t67 = extract<39:32>(v2049)
   t68 = extract<31:24>(v2049)
   t69 = extract<23:16>(v2049)
   t70 = extract<15:8>(v2049)
   t71 = extract<63:56>(v2055)
   t72 = extract<55:48>(v2055)
   t73 = extract<47:40>(v2055)
   t74 = extract<39:32>(v2055)
   t75 = extract<31:24>(v2055)
   t76 = extract<23:16>(v2055)
   t77 = extract<15:8>(v2055)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2051)
   t86 = extract<55:48>(v2051)
   t87 = extract<47:40>(v2051)
   t88 = extract<39:32>(v2051)
   t89 = extract<31:24>(v2051)
   t90 = extract<23:16>(v2051)
   t91 = extract<15:8>(v2051)
   t92 = extract<63:56>(v2247)
   t93 = extract<55:48>(v2247)
   t94 = extract<47:40>(v2247)
   t95 = extract<39:32>(v2247)
   t96 = extract<31:24>(v2247)
   t97 = extract<23:16>(v2247)
   t98 = extract<15:8>(v2247)
   t99 = extract<63:56>(v2058)
  t100 = extract<55:48>(v2058)
  t101 = extract<47:40>(v2058)
  t102 = extract<39:32>(v2058)
  t103 = extract<31:24>(v2058)
  t104 = extract<23:16>(v2058)
  t105 = extract<15:8>(v2058)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2057)
  t114 = extract<55:48>(v2057)
  t115 = extract<47:40>(v2057)
  t116 = extract<39:32>(v2057)
  t117 = extract<31:24>(v2057)
  t118 = extract<23:16>(v2057)
  t119 = extract<15:8>(v2057)
  t120 = extract<63:56>(v2805)
  t121 = extract<55:48>(v2805)
  t122 = extract<47:40>(v2805)
  t123 = extract<39:32>(v2805)
  t124 = extract<31:24>(v2805)
  t125 = extract<23:16>(v2805)
  t126 = extract<15:8>(v2805)
  t127 = extract<63:56>(v2818)
  t128 = extract<55:48>(v2818)
  t129 = extract<47:40>(v2818)
  t130 = extract<39:32>(v2818)
  t131 = extract<31:24>(v2818)
  t132 = extract<23:16>(v2818)
  t133 = extract<15:8>(v2818)
  t134 = extract<63:56>(v2831)
  t135 = extract<55:48>(v2831)
  t136 = extract<47:40>(v2831)
  t137 = extract<39:32>(v2831)
  t138 = extract<31:24>(v2831)
  t139 = extract<23:16>(v2831)
  t140 = extract<15:8>(v2831)
  t141 = extract<63:56>(v2959)
  t142 = extract<55:48>(v2959)
  t143 = extract<47:40>(v2959)
  t144 = extract<39:32>(v2959)
  t145 = extract<31:24>(v2959)
  t146 = extract<23:16>(v2959)
  t147 = extract<15:8>(v2959)
  t148 = extract<63:56>(v2972)
  t149 = extract<55:48>(v2972)
  t150 = extract<47:40>(v2972)
  t151 = extract<39:32>(v2972)
  t152 = extract<31:24>(v2972)
  t153 = extract<23:16>(v2972)
  t154 = extract<15:8>(v2972)
  t155 = extract<63:56>(v2985)
  t156 = extract<55:48>(v2985)
  t157 = extract<47:40>(v2985)
  t158 = extract<39:32>(v2985)
  t159 = extract<31:24>(v2985)
  t160 = extract<23:16>(v2985)
  t161 = extract<15:8>(v2985)
  t162 = extract<63:56>(v3011)
  t163 = extract<55:48>(v3011)
  t164 = extract<47:40>(v3011)
  t165 = extract<39:32>(v3011)
  t166 = extract<31:24>(v3011)
  t167 = extract<23:16>(v3011)
  t168 = extract<15:8>(v3011)
  t169 = extract<63:56>(v3024)
  t170 = extract<55:48>(v3024)
  t171 = extract<47:40>(v3024)
  t172 = extract<39:32>(v3024)
  t173 = extract<31:24>(v3024)
  t174 = extract<23:16>(v3024)
  t175 = extract<15:8>(v3024)
  t176 = extract<63:56>(v3037)
  t177 = extract<55:48>(v3037)
  t178 = extract<47:40>(v3037)
  t179 = extract<39:32>(v3037)
  t180 = extract<31:24>(v3037)
  t181 = extract<23:16>(v3037)
  t182 = extract<15:8>(v3037)
  t183 = extract<63:56>(v3063)
  t184 = extract<55:48>(v3063)
  t185 = extract<47:40>(v3063)
  t186 = extract<39:32>(v3063)
  t187 = extract<31:24>(v3063)
  t188 = extract<23:16>(v3063)
  t189 = extract<15:8>(v3063)
  t190 = extract<63:56>(v4506)
  t191 = extract<55:48>(v4506)
  t192 = extract<47:40>(v4506)
  t193 = extract<39:32>(v4506)
  t194 = extract<31:24>(v4506)
  t195 = extract<23:16>(v4506)
  t196 = extract<15:8>(v4506)
  t197 = extract<63:56>(v7465)
  t198 = extract<55:48>(v7465)
  t199 = extract<47:40>(v7465)
  t200 = extract<39:32>(v7465)
  t201 = extract<31:24>(v7465)
  t202 = extract<23:16>(v7465)
  t203 = extract<15:8>(v7465)
  t204 = extract<63:56>(v7575)
  t205 = extract<55:48>(v7575)
  t206 = extract<47:40>(v7575)
  t207 = extract<39:32>(v7575)
  t208 = extract<31:24>(v7575)
  t209 = extract<23:16>(v7575)
  t210 = extract<15:8>(v7575)
  t211 = extract<63:56>(v7379)
  t212 = extract<55:48>(v7379)
  t213 = extract<47:40>(v7379)
  t214 = extract<39:32>(v7379)
  t215 = extract<31:24>(v7379)
  t216 = extract<23:16>(v7379)
  t217 = extract<15:8>(v7379)
  t218 = extract<63:56>(v7956)
  t219 = extract<55:48>(v7956)
  t220 = extract<47:40>(v7956)
  t221 = extract<39:32>(v7956)
  t222 = extract<31:24>(v7956)
  t223 = extract<23:16>(v7956)
  t224 = extract<15:8>(v7956)
  t225 = extract<63:56>(v7914)
  t226 = extract<55:48>(v7914)
  t227 = extract<47:40>(v7914)
  t228 = extract<39:32>(v7914)
  t229 = extract<31:24>(v7914)
  t230 = extract<23:16>(v7914)
  t231 = extract<15:8>(v7914)
  t232 = extract<63:56>(v7948)
  t233 = extract<55:48>(v7948)
  t234 = extract<47:40>(v7948)
  t235 = extract<39:32>(v7948)
  t236 = extract<31:24>(v7948)
  t237 = extract<23:16>(v7948)
  t238 = extract<15:8>(v7948)
  t239 = (v7942 & v8091)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180228c2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809ebb13: mov rbp, rsp
    rbp = v2770;

    // 0x1809ebb1d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809ebb28: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809ebb34: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809ebb3d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1809ebb4c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1809ebb5b: sub rdx, rcx
    rdx = t1;

    // 0x1809ebb86: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1809ebbac: or rsi, r8
    rsi = v2924;

    // 0x1809ebbb3: imul rdx, rsi
    rdx = v2848;

    // 0x1809ebbb7: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1809ebbc3: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1809ebbcf: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1809ebbde: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809ebbed: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1809ebbfc: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1809ebc08: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1809ebc17: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1809ebc23: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1809ebc3d: mov r9, r10
    r9 = v3076;

    // 0x1809ebc4a: mov rsi, r10
    rsi = v3076;

    // 0x1809ebc5b: or rsi, rdi
    rsi = v3091;

    // 0x1809ebc95: mov r15, r10
    r15 = v3076;

    // 0x1809ebcb7: or rbx, r15
    rbx = v3183;

    // 0x1809ebcba: mov r14, r10
    r14 = v3076;

    // 0x1809ebce1: add r9, rbx
    r9 = v3292;

    // 0x1809ebce8: add r9, rsi
    r9 = v3130;

    // 0x1809ebcf8: mov rdx, rcx
    rdx = v2846;

    // 0x1809ebcfe: mov rax, r13
    rax = v2892;

    // 0x1809ebd05: mov rbx, r10
    rbx = v3076;

    // 0x1809ebd1a: add rsi, rbx
    rsi = v3377;

    // 0x1809ebd1d: sub rsi, rdx
    rsi = v3392;

    // 0x1809ebd20: add rdx, r9
    rdx = v3319;

    // 0x1809ebd61: sub rbx, r14
    rbx = v3465;

    // 0x1809ebd71: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2894;

    // 0x1809ebd7b: add r9, r14
    r9 = v3493;

    // 0x1809ebd8f: add rbx, r15
    rbx = v3511;

    // 0x1809ebd96: mov r12, r8
    r12 = v2873;

    // 0x1809ebdba: mov rbx, rsi
    rbx = v3550;

    // 0x1809ebdd5: mov rdx, rsi
    rdx = v3589;

    // 0x1809ebdec: sub rsi, rdx
    rsi = v3623;

    // 0x1809ebe14: add rdx, rsi
    rdx = v3655;

    // 0x1809ebe17: add rdx, r9
    rdx = v3674;

    // 0x1809ebe1a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2985;

    // 0x1809ebe21: sub rsi, rcx
    rsi = t2;

    // 0x1809ebe24: mov r15, qword ptr [rbp - 0x30]
    r15 = v2937;

    // 0x1809ebe28: imul rsi, r15
    rsi = v3692;

    // 0x1809ebe5e: add rdx, rsi
    rdx = v3719;

    // 0x1809ebe61: mov rsi, rcx
    rsi = v2846;

    // 0x1809ebe8b: sub rsi, r9
    rsi = v3806;

    // 0x1809ebe9e: add rdx, r9
    rdx = v3832;

    // 0x1809ebea5: add rdx, rbx
    rdx = v3840;

    // 0x1809ebec5: mov rbx, r8
    rbx = v3862;

    // 0x1809ebf04: mov rsi, r8
    rsi = v3901;

    // 0x1809ebf0b: sub r9, rsi
    r9 = v3939;

    // 0x1809ebf26: add rsi, r8
    rsi = v3978;

    // 0x1809ebf29: add rsi, r9
    rsi = v3997;

    // 0x1809ebf68: add rdx, rsi
    rdx = v4028;

    // 0x1809ebf9c: sub rsi, r9
    rsi = v4114;

    // 0x1809ebfaf: add rdx, r9
    rdx = v4140;

    // 0x1809ebfb6: add rdx, rbx
    rdx = v4148;

    // 0x1809ebfe7: add rbx, rsi
    rbx = v4170;

    // 0x1809ebfea: mov r13, qword ptr [rbp - 0x28]
    r13 = v3050;

    // 0x1809ebfee: mov rsi, r13
    rsi = v4216;

    // 0x1809ec005: mov r8, rax
    r8 = v3346;

    // 0x1809ec020: sub rsi, r9
    rsi = v4275;

    // 0x1809ec030: add r9, rbx
    r9 = v4208;

    // 0x1809ec044: add rsi, r14
    rsi = v4311;

    // 0x1809ec055: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3063;

    // 0x1809ec059: mov rdx, rbx
    rdx = v4344;

    // 0x1809ec05c: sub rdx, rcx
    rdx = t3;

    // 0x1809ec05f: imul rdx, r15
    rdx = v4348;

    // 0x1809ec091: add rax, rsi
    rax = v4362;

    // 0x1809ec094: mov rdx, qword ptr [rdx + rcx]
    rdx = v3682;

    // 0x1809ec0a2: sub rcx, rbx
    rcx = t4;

    // 0x1809ec0af: add rdx, rcx
    rdx = t5;

    // 0x1809ec0c6: sub rcx, rdx
    rcx = v4460;

    // 0x1809ec0d6: add rax, rbx
    rax = t6;

    // 0x1809ec0d9: add rax, rdx
    rax = v4486;

    // 0x1809ec0e0: add rax, rsi
    rax = v4494;

    // 0x1809ec0f1: mov r8, r10
    r8 = v3076;

    // 0x1809ec0f4: xor r8, rsi
    r8 = v4525;

    // 0x1809ec0fb: mov rcx, r8
    rcx = v4536;

    // 0x1809ec102: mov r14, r8
    r14 = v4536;

    // 0x1809ec116: mov rbx, r10
    rbx = v3076;

    // 0x1809ec119: xor rbx, r9
    rbx = v4565;

    // 0x1809ec120: mov rcx, rbx
    rcx = v4576;

    // 0x1809ec127: mov rdx, rbx
    rdx = v4576;

    // 0x1809ec149: mov r9, r10
    r9 = v3076;

    // 0x1809ec14c: xor r9, r8
    r9 = v4627;

    // 0x1809ec153: mov rcx, r9
    rcx = v4638;

    // 0x1809ec15a: mov rsi, r9
    rsi = v4638;

    // 0x1809ec178: mov r9, r10
    r9 = v3076;

    // 0x1809ec17b: xor r9, r8
    r9 = v4685;

    // 0x1809ec182: mov rcx, r9
    rcx = v4696;

    // 0x1809ec189: mov rbx, r9
    rbx = v4696;

    // 0x1809ec1dd: mov r9, r10
    r9 = v3076;

    // 0x1809ec1e0: xor r9, r8
    r9 = v4805;

    // 0x1809ec1e7: mov rcx, r9
    rcx = v4816;

    // 0x1809ec1ee: mov r14, r9
    r14 = v4816;

    // 0x1809ec214: mov r14, rdx
    r14 = v4880;

    // 0x1809ec221: mov r9, r10
    r9 = v3076;

    // 0x1809ec224: xor r9, r8
    r9 = v4884;

    // 0x1809ec22b: mov rcx, r9
    rcx = v4895;

    // 0x1809ec232: mov rdx, r9
    rdx = v4895;

    // 0x1809ec23f: mov rax, r14
    rax = v4924;

    // 0x1809ec257: mov rbx, r10
    rbx = v3076;

    // 0x1809ec25a: xor rbx, r9
    rbx = v4955;

    // 0x1809ec261: mov rcx, rbx
    rcx = v4966;

    // 0x1809ec268: mov r8, rbx
    r8 = v4966;

    // 0x1809ec286: mov rbx, r10
    rbx = v3076;

    // 0x1809ec289: xor rbx, r9
    rbx = v5013;

    // 0x1809ec290: mov rcx, rbx
    rcx = v5024;

    // 0x1809ec297: mov r14, rbx
    r14 = v5024;

    // 0x1809ec2e4: sub r9, rsi
    r9 = v5126;

    // 0x1809ec2fb: mov r14, r10
    r14 = v3076;

    // 0x1809ec2fe: xor r14, r8
    r14 = v5149;

    // 0x1809ec305: mov rcx, r14
    rcx = v5160;

    // 0x1809ec30c: mov r15, r14
    r15 = v5160;

    // 0x1809ec341: mov rax, r8
    rax = v5230;

    // 0x1809ec355: mov r8, r10
    r8 = v3076;

    // 0x1809ec358: xor r8, rdi
    r8 = v5250;

    // 0x1809ec35f: mov rcx, r8
    rcx = v5261;

    // 0x1809ec366: mov rbx, r8
    rbx = v5261;

    // 0x1809ec37a: add r9, rsi
    r9 = v5089;

    // 0x1809ec37d: sub rbx, r9
    rbx = v5301;

    // 0x1809ec391: add r8, r9
    r8 = v5308;

    // 0x1809ec39e: mov r9, r13
    r9 = v4216;

    // 0x1809ec3a1: xor r9, rdi
    r9 = v5346;

    // 0x1809ec3a8: mov rcx, r9
    rcx = v5357;

    // 0x1809ec3af: mov rsi, r9
    rsi = v5357;

    // 0x1809ec3c3: mov r14, r13
    r14 = v4216;

    // 0x1809ec3c6: xor r14, rbx
    r14 = v5386;

    // 0x1809ec3cd: mov rcx, r14
    rcx = v5397;

    // 0x1809ec3d4: mov rdx, r14
    rdx = v5397;

    // 0x1809ec406: mov r9, r13
    r9 = v4216;

    // 0x1809ec409: xor r9, rsi
    r9 = v5464;

    // 0x1809ec410: mov rcx, r9
    rcx = v5475;

    // 0x1809ec417: mov rbx, r9
    rbx = v5475;

    // 0x1809ec43b: mov r15, qword ptr [rbp - 0x18]
    r15 = v3346;

    // 0x1809ec44c: sub r9, r8
    r9 = v5542;

    // 0x1809ec46a: mov rdi, r13
    rdi = v4216;

    // 0x1809ec46d: mov rax, r13
    rax = v4216;

    // 0x1809ec470: xor rdi, rsi
    rdi = v5578;

    // 0x1809ec477: mov rcx, rdi
    rcx = v5591;

    // 0x1809ec47e: mov r14, rdi
    r14 = v5591;

    // 0x1809ec4b0: mov r13, rsi
    r13 = v5661;

    // 0x1809ec4c1: xor rax, rsi
    rax = v5681;

    // 0x1809ec4c8: mov rcx, rax
    rcx = v5690;

    // 0x1809ec4cf: mov rbx, rax
    rbx = v5690;

    // 0x1809ec4e7: mov rcx, rbx
    rcx = v5730;

    // 0x1809ec4ea: sub rcx, r8
    rcx = v5748;

    // 0x1809ec4ed: sub rcx, r9
    rcx = v5750;

    // 0x1809ec507: mov rdi, r10
    rdi = v3076;

    // 0x1809ec50a: xor rdi, rsi
    rdi = v5776;

    // 0x1809ec511: mov rcx, rdi
    rcx = v5787;

    // 0x1809ec518: mov rbx, rdi
    rbx = v5787;

    // 0x1809ec52f: mov r15, r10
    r15 = v3076;

    // 0x1809ec532: xor r15, r14
    r15 = v5823;

    // 0x1809ec539: mov rcx, r15
    rcx = v5834;

    // 0x1809ec540: mov rdi, r15
    rdi = v5834;

    // 0x1809ec562: mov r14, r10
    r14 = v3076;

    // 0x1809ec565: xor r14, rsi
    r14 = v5885;

    // 0x1809ec56c: mov rcx, r14
    rcx = v5896;

    // 0x1809ec573: mov r15, r14
    r15 = v5896;

    // 0x1809ec5af: add rsi, r8
    rsi = v5338;

    // 0x1809ec5bc: sub rdi, rsi
    rdi = v5984;

    // 0x1809ec5e2: mov r12, r10
    r12 = v3076;

    // 0x1809ec5e5: xor r12, r15
    r12 = v6027;

    // 0x1809ec5ec: mov rcx, r12
    rcx = v6038;

    // 0x1809ec5f3: mov r13, r12
    r13 = v6038;

    // 0x1809ec621: mov rax, qword ptr [rbp - 0x48]
    rax = v4506;

    // 0x1809ec62d: mov r13, r15
    r13 = v6108;

    // 0x1809ec63a: xor r10, r15
    r10 = v6112;

    // 0x1809ec641: mov rcx, r10
    rcx = v6121;

    // 0x1809ec648: mov r12, r10
    r12 = v6121;

    // 0x1809ec663: mov rcx, r12
    rcx = v6170;

    // 0x1809ec666: sub rcx, r8
    rcx = v6177;

    // 0x1809ec669: sub rcx, r9
    rcx = v6179;

    // 0x1809ec66c: sub rcx, rdx
    rcx = v6187;

    // 0x1809ec66f: sub rcx, rdi
    rcx = v6195;

    // 0x1809ec67f: add rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x1809ec686: add rsi, rdi
    rsi = v6221;

    // 0x1809ec6a1: add rcx, rdx
    rcx = v6239;

    // 0x1809ec6a4: mov rdi, rcx
    rdi = v6262;

    // 0x1809ec6b8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x1809ec6bc: sub rsi, rax
    rsi = v6305;

    // 0x1809ec6c2: mov r8, qword ptr [rbp - 0x38]
    r8 = v4924;

    // 0x1809ec6c9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5230;

    // 0x1809ec6db: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3024;

    // 0x1809ec6df: sub rdx, rax
    rdx = v6350;

    // 0x1809ec6e2: sub rdx, rcx
    rdx = v6352;

    // 0x1809ec6e5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5552;

    // 0x1809ec6ed: add rdx, rcx
    rdx = v6346;

    // 0x1809ec6f0: sub rsi, rdx
    rsi = v6307;

    // 0x1809ec6f3: mov r14, qword ptr [rbp - 0x18]
    r14 = v5661;

    // 0x1809ec6ff: add rcx, rsi
    rcx = v6392;

    // 0x1809ec702: add rsi, rdx
    rsi = v6374;

    // 0x1809ec713: sub rdx, rsi
    rdx = v6416;

    // 0x1809ec716: mov rax, rsi
    rax = v6406;

    // 0x1809ec71c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5994;

    // 0x1809ec727: add rcx, rax
    rcx = v6440;

    // 0x1809ec72a: sub rdx, rax
    rdx = v6420;

    // 0x1809ec731: add rdx, rcx
    rdx = v6444;

    // 0x1809ec734: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1809ec742: mov rax, qword ptr [rbp - 8]
    rax = v2972;

    // 0x1809ec746: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3862;

    // 0x1809ec74a: sub rax, rdi
    rax = t7;

    // 0x1809ec757: add r15, rax
    r15 = t8;

    // 0x1809ec75a: mov rax, r8
    rax = v6317;

    // 0x1809ec761: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3901;

    // 0x1809ec768: sub rcx, rax
    rcx = v6524;

    // 0x1809ec76b: mov r9, qword ptr [rbp - 0x50]
    r9 = v5108;

    // 0x1809ec773: add rcx, rax
    rcx = v6520;

    // 0x1809ec798: sub r15, rcx
    r15 = v6510;

    // 0x1809ec79b: mov rax, r15
    rax = v6588;

    // 0x1809ec7a2: mov r13, r10
    r13 = v6326;

    // 0x1809ec7a5: add rdi, rcx
    rdi = v6498;

    // 0x1809ec7a8: mov r10, rcx
    r10 = v6540;

    // 0x1809ec7b2: add rdi, rax
    rdi = v6604;

    // 0x1809ec7b5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2998;

    // 0x1809ec7e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3939;

    // 0x1809ec7eb: sub rcx, r10
    rcx = v6686;

    // 0x1809ec7ee: sub rcx, rax
    rcx = v6688;

    // 0x1809ec7fc: sub rcx, rdx
    rcx = v6696;

    // 0x1809ec7ff: add rdx, rdi
    rdx = v6625;

    // 0x1809ec802: mov rax, r15
    rax = v6588;

    // 0x1809ec805: sub rax, r10
    rax = v6733;

    // 0x1809ec813: mov rdi, r14
    rdi = v6390;

    // 0x1809ec816: sub rcx, rax
    rcx = v6717;

    // 0x1809ec819: mov r15, rsi
    r15 = v6438;

    // 0x1809ec827: add rdx, rax
    rdx = v6725;

    // 0x1809ec82a: add rdx, rcx
    rdx = v6785;

    // 0x1809ec83e: mov rax, qword ptr [rbp - 0x28]
    rax = v3050;

    // 0x1809ec842: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3550;

    // 0x1809ec860: mov rdx, r8
    rdx = v6317;

    // 0x1809ec875: mov r14, rsi
    r14 = v6836;

    // 0x1809ec87c: mov r10, qword ptr [rbp - 0x88]
    r10 = v3589;

    // 0x1809ec883: sub r10, rdx
    r10 = v6864;

    // 0x1809ec886: mov r8, r9
    r8 = v6534;

    // 0x1809ec88d: add r10, rdx
    r10 = v6860;

    // 0x1809ec890: mov r9, rdi
    r9 = v6758;

    // 0x1809ec893: mov rdx, rdi
    rdx = v6758;

    // 0x1809ec896: mov rdi, rbx
    rdi = v6368;

    // 0x1809ec899: or rdx, rbx
    rdx = v6368;

    // 0x1809ec89c: or rdx, r13
    rdx = v6602;

    // 0x1809ec89f: sub r14, r10
    r14 = v6858;

    // 0x1809ec8aa: add rcx, r10
    rcx = v6824;

    // 0x1809ec8ad: mov rbx, r10
    rbx = v6880;

    // 0x1809ec8b0: add rcx, r14
    rcx = v6931;

    // 0x1809ec8b3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4257;

    // 0x1809ec8d2: mov r10, r15
    r10 = v6768;

    // 0x1809ec8d5: add rcx, r14
    rcx = v6941;

    // 0x1809ec8e5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4761;

    // 0x1809ec8e9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5730;

    // 0x1809ec8fd: mov rdx, r9
    rdx = v6888;

    // 0x1809ec90b: sub r12, r14
    r12 = v7043;

    // 0x1809ec91b: mov r9, rcx
    r9 = v7061;

    // 0x1809ec928: add rcx, rax
    rcx = v7071;

    // 0x1809ec933: sub rax, rcx
    rax = v6854;

    // 0x1809ec940: add rcx, rax
    rcx = v7104;

    // 0x1809ec94b: sub rax, rcx
    rax = v7096;

    // 0x1809ec958: add r12, rax
    r12 = v7137;

    // 0x1809ec95f: sub rax, r12
    rax = v7129;

    // 0x1809ec96c: add r15, rax
    r15 = v7159;

    // 0x1809ec973: sub rax, r15
    rax = v7151;

    // 0x1809ec980: add r14, rax
    r14 = v7181;

    // 0x1809ec983: mov rcx, r10
    rcx = v6984;

    // 0x1809ec98a: sub rax, r14
    rax = v7173;

    // 0x1809ec997: add r13, rax
    r13 = v7205;

    // 0x1809ec99a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6152;

    // 0x1809ec9a1: mov rax, qword ptr [rbp - 8]
    rax = v6803;

    // 0x1809ec9c1: or r10, rcx
    r10 = v7191;

    // 0x1809ec9c4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6285;

    // 0x1809ec9cb: or rsi, qword ptr [rbp - 0x110]
    rsi = v2924;

    // 0x1809ec9dc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2998;

    // 0x1809ec9e6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6550;

    // 0x1809ec9ed: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2831;

    // 0x1809ec9f4: sub rcx, rdx
    rcx = t9;

    // 0x1809ec9f7: sub rcx, rdi
    rcx = t10;

    // 0x1809eca04: add r8, rcx
    r8 = t11;

    // 0x1809eca07: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3037;

    // 0x1809eca0e: mov r9, qword ptr [rbp - 0x118]
    r9 = v2959;

    // 0x1809eca15: sub r9, rdx
    r9 = t12;

    // 0x1809eca18: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6328;

    // 0x1809eca20: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5661;

    // 0x1809eca24: or rsi, rdi
    rsi = v7284;

    // 0x1809eca27: or rsi, r10
    rsi = v7361;

    // 0x1809eca2a: imul r8, rsi
    r8 = v7333;

    // 0x1809eca2e: add r8, rax
    r8 = t13;

    // 0x1809eca31: sub rax, rdx
    rax = t14;

    // 0x1809eca34: sub rax, rcx
    rax = v7387;

    // 0x1809eca3c: add rax, rcx
    rax = v7355;

    // 0x1809eca3f: add rdx, rax
    rdx = v7341;

    // 0x1809eca42: mov rcx, r9
    rcx = v7345;

    // 0x1809eca45: sub rcx, rax
    rcx = v7423;

    // 0x1809eca4c: add rdx, rcx
    rdx = v7415;

    // 0x1809eca4f: add rcx, rax
    rcx = v7407;

    // 0x1809eca59: add rcx, rdx
    rcx = v7437;

    // 0x1809eca5c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x1809eca67: mov rax, qword ptr [rbp - 0x90]
    rax = v6540;

    // 0x1809eca6e: add rax, qword ptr [rbp - 0xf8]
    rax = v3978;

    // 0x1809eca75: add rax, qword ptr [rbp - 0xd8]
    rax = v7488;

    // 0x1809eca7c: add rax, qword ptr [rbp - 0xd0]
    rax = v7496;

    // 0x1809eca83: add rax, qword ptr [rbp - 0x98]
    rax = v7504;

    // 0x1809eca8a: add rax, qword ptr [rbp - 8]
    rax = v7512;

    // 0x1809eca95: mov rax, qword ptr [rbp - 0xb8]
    rax = v2985;

    // 0x1809eca9c: sub rax, qword ptr [rbp - 0xa0]
    rax = t15;

    // 0x1809ecaa3: sub rax, qword ptr [rbp - 0x78]
    rax = t16;

    // 0x1809ecaa7: mov rcx, rax
    rcx = v7549;

    // 0x1809ecab4: add rax, rcx
    rax = t17;

    // 0x1809ecab7: imul rax, rsi
    rax = v7561;

    // 0x1809ecabb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6645;

    // 0x1809ecabf: add rcx, rax
    rcx = t18;

    // 0x1809ecac9: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3011;

    // 0x1809ecad0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4408;

    // 0x1809ecad7: sub rcx, rdx
    rcx = t19;

    // 0x1809ecada: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6328;

    // 0x1809ecae2: mov rax, qword ptr [rbp - 0x130]
    rax = v2805;

    // 0x1809ecae9: sub rax, rdx
    rax = t20;

    // 0x1809ecaec: sub rax, rsi
    rax = v7614;

    // 0x1809ecaf4: add rax, rsi
    rax = v7608;

    // 0x1809ecaf7: sub rcx, rax
    rcx = v7598;

    // 0x1809ecafe: add rdx, rax
    rdx = v7596;

    // 0x1809ecb01: add rdx, rcx
    rdx = v7654;

    // 0x1809ecb04: add rcx, rax
    rcx = v7634;

    // 0x1809ecb0e: add rcx, rdx
    rcx = v7662;

    // 0x1809ecb1f: add rbx, qword ptr [rbp - 0x100]
    rbx = v3655;

    // 0x1809ecb26: add rbx, qword ptr [rbp - 0x28]
    rbx = v7720;

    // 0x1809ecb2a: add rbx, qword ptr [rbp - 0x88]
    rbx = v7728;

    // 0x1809ecb31: add rbx, qword ptr [rbp - 0x38]
    rbx = v7736;

    // 0x1809ecb3c: mov rax, qword ptr [rbp - 0x30]
    rax = v4761;

    // 0x1809ecb47: add rax, qword ptr [rbp - 0x80]
    rax = v7765;

    // 0x1809ecb4b: mov rdx, rax
    rdx = v7773;

    // 0x1809ecb5b: add rax, qword ptr [rbp - 0x50]
    rax = v7785;

    // 0x1809ecb66: add r11, qword ptr [rbp - 0xb0]
    r11 = v2894;

    // 0x1809ecb6d: add r11, qword ptr [rbp - 0x70]
    r11 = v7812;

    // 0x1809ecb71: add r11, qword ptr [rbp - 0x58]
    r11 = v7820;

    // 0x1809ecb75: add r11, r12
    r11 = v7828;

    // 0x1809ecb78: add r11, r15
    r11 = v7836;

    // 0x1809ecb7b: add r11, r14
    r11 = v7844;

    // 0x1809ecb7e: add r11, r13
    r11 = v7852;

    // 0x1809ecb92: mov r12, r9
    r12 = v7473;

    // 0x1809ecb9c: pop rbp
    rbp = v2057;

    // 0x1803f8507: mov rsp, r12
    rsp = v7886;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6464;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7465;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7520;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7575;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7690;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7379;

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
    rax = v7744;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7930;

    // 0x18014a178: mov rax, rcx
    rax = v7928;

    // 0x18014a185: mov rsi, rcx
    rsi = v7928;

    // 0x18014a188: imul rsi, r11
    rsi = t21;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8036;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t22;

    // 0x18014a193: mov rcx, rsi
    rcx = v8036;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t23;

    // 0x18014a19a: shr rdx, cl
    rdx = t24;

    // 0x18014a19d: xor rdx, rsi
    rdx = t25;

    // 0x18014a1a0: imul rdx, r11
    rdx = t26;

    // 0x18014a1a4: xor rdx, rax
    rdx = t27;

    // 0x18014a1b1: imul rax, rdx
    rax = t28;

    // 0x18014a1bf: xor rcx, rax
    rcx = t29;

    // 0x18014a1d1: imul rdx, rax
    rdx = t30;

    // 0x18014a1df: xor rsi, rdx
    rsi = t31;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8091;

    // 0x18014a1ea: mov rax, r11
    rax = v8121;

    // 0x18014a1ed: mul r10
    rax = t32;
    rdx = t33;

    // 0x18014a1f0: div r8
    rax = t34;
    rdx = t35;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t36;
    *(uint8_t*)0x7fff001fee4e = t37;
    *(uint8_t*)0x7fff001fee4d = t38;
    *(uint8_t*)0x7fff001fee4c = t39;
    *(uint8_t*)0x7fff001fee4b = t40;
    *(uint8_t*)0x7fff001fee4a = t41;
    *(uint8_t*)0x7fff001fee49 = t42;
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
    *(uint8_t*)0x7fff001fee7f = t43;
    *(uint8_t*)0x7fff001fee7e = t44;
    *(uint8_t*)0x7fff001fee7d = t45;
    *(uint8_t*)0x7fff001fee7c = t46;
    *(uint8_t*)0x7fff001fee7b = t47;
    *(uint8_t*)0x7fff001fee7a = t48;
    *(uint8_t*)0x7fff001fee79 = t49;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t50;
    *(uint8_t*)0x7fff001fee26 = t51;
    *(uint8_t*)0x7fff001fee25 = t52;
    *(uint8_t*)0x7fff001fee24 = t53;
    *(uint8_t*)0x7fff001fee23 = t54;
    *(uint8_t*)0x7fff001fee22 = t55;
    *(uint8_t*)0x7fff001fee21 = t56;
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
    *(uint8_t*)0x7fff001feebf = t57;
    *(uint8_t*)0x7fff001feebe = t58;
    *(uint8_t*)0x7fff001feebd = t59;
    *(uint8_t*)0x7fff001feebc = t60;
    *(uint8_t*)0x7fff001feebb = t61;
    *(uint8_t*)0x7fff001feeba = t62;
    *(uint8_t*)0x7fff001feeb9 = t63;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t64;
    *(uint8_t*)0x7fff001feec6 = t65;
    *(uint8_t*)0x7fff001feec5 = t66;
    *(uint8_t*)0x7fff001feec4 = t67;
    *(uint8_t*)0x7fff001feec3 = t68;
    *(uint8_t*)0x7fff001feec2 = t69;
    *(uint8_t*)0x7fff001feec1 = t70;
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
    *(uint8_t*)0x7fff001feee7 = t71;
    *(uint8_t*)0x7fff001feee6 = t72;
    *(uint8_t*)0x7fff001feee5 = t73;
    *(uint8_t*)0x7fff001feee4 = t74;
    *(uint8_t*)0x7fff001feee3 = t75;
    *(uint8_t*)0x7fff001feee2 = t76;
    *(uint8_t*)0x7fff001feee1 = t77;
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
    *(uint8_t*)0x7fff001feeff = t78;
    *(uint8_t*)0x7fff001feefe = t79;
    *(uint8_t*)0x7fff001feefd = t80;
    *(uint8_t*)0x7fff001feefc = t81;
    *(uint8_t*)0x7fff001feefb = t82;
    *(uint8_t*)0x7fff001feefa = t83;
    *(uint8_t*)0x7fff001feef9 = t84;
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
    *(uint8_t*)0x7fff001fef0f = t85;
    *(uint8_t*)0x7fff001fef0e = t86;
    *(uint8_t*)0x7fff001fef0d = t87;
    *(uint8_t*)0x7fff001fef0c = t88;
    *(uint8_t*)0x7fff001fef0b = t89;
    *(uint8_t*)0x7fff001fef0a = t90;
    *(uint8_t*)0x7fff001fef09 = t91;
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
    *(uint8_t*)0x7fff001fef37 = t92;
    *(uint8_t*)0x7fff001fef36 = t93;
    *(uint8_t*)0x7fff001fef35 = t94;
    *(uint8_t*)0x7fff001fef34 = t95;
    *(uint8_t*)0x7fff001fef33 = t96;
    *(uint8_t*)0x7fff001fef32 = t97;
    *(uint8_t*)0x7fff001fef31 = t98;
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
    *(uint8_t*)0x7fff001fef67 = t99;
    *(uint8_t*)0x7fff001fef66 = t100;
    *(uint8_t*)0x7fff001fef65 = t101;
    *(uint8_t*)0x7fff001fef64 = t102;
    *(uint8_t*)0x7fff001fef63 = t103;
    *(uint8_t*)0x7fff001fef62 = t104;
    *(uint8_t*)0x7fff001fef61 = t105;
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
    *(uint8_t*)0x7fff001fef7f = t106;
    *(uint8_t*)0x7fff001fef7e = t107;
    *(uint8_t*)0x7fff001fef7d = t108;
    *(uint8_t*)0x7fff001fef7c = t109;
    *(uint8_t*)0x7fff001fef7b = t110;
    *(uint8_t*)0x7fff001fef7a = t111;
    *(uint8_t*)0x7fff001fef79 = t112;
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
    *(uint8_t*)0x7fff001fefbf = t113;
    *(uint8_t*)0x7fff001fefbe = t114;
    *(uint8_t*)0x7fff001fefbd = t115;
    *(uint8_t*)0x7fff001fefbc = t116;
    *(uint8_t*)0x7fff001fefbb = t117;
    *(uint8_t*)0x7fff001fefba = t118;
    *(uint8_t*)0x7fff001fefb9 = t119;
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

    // 0x1803c8505: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180228c40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180228c51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809ebb12: push rbp
    *(uint8_t*)0x7fff001fee37 = t113;
    *(uint8_t*)0x7fff001fee36 = t114;
    *(uint8_t*)0x7fff001fee35 = t115;
    *(uint8_t*)0x7fff001fee34 = t116;
    *(uint8_t*)0x7fff001fee33 = t117;
    *(uint8_t*)0x7fff001fee32 = t118;
    *(uint8_t*)0x7fff001fee31 = t119;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809ebb21: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x3e;
    *(uint8_t*)0x7fff001fed76 = 0xd6;
    *(uint8_t*)0x7fff001fed75 = 0xe8;
    *(uint8_t*)0x7fff001fed74 = 0x18;
    *(uint8_t*)0x7fff001fed73 = 0x2e;
    *(uint8_t*)0x7fff001fed72 = 0xba;
    *(uint8_t*)0x7fff001fed71 = 0xdf;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1809ebb2d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t120;
    *(uint8_t*)0x7fff001fed06 = t121;
    *(uint8_t*)0x7fff001fed05 = t122;
    *(uint8_t*)0x7fff001fed04 = t123;
    *(uint8_t*)0x7fff001fed03 = t124;
    *(uint8_t*)0x7fff001fed02 = t125;
    *(uint8_t*)0x7fff001fed01 = t126;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x1809ebb39: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t127;
    *(uint8_t*)0x7fff001fee16 = t128;
    *(uint8_t*)0x7fff001fee15 = t129;
    *(uint8_t*)0x7fff001fee14 = t130;
    *(uint8_t*)0x7fff001fee13 = t131;
    *(uint8_t*)0x7fff001fee12 = t132;
    *(uint8_t*)0x7fff001fee11 = t133;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1809ebb45: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t134;
    *(uint8_t*)0x7fff001fed16 = t135;
    *(uint8_t*)0x7fff001fed15 = t136;
    *(uint8_t*)0x7fff001fed14 = t137;
    *(uint8_t*)0x7fff001fed13 = t138;
    *(uint8_t*)0x7fff001fed12 = t139;
    *(uint8_t*)0x7fff001fed11 = t140;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x1809ebb6b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x36efda6ca17606a2;

    // 0x1809ebb7f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84a5e833d0d1fd92;

    // 0x1809ebb8b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v2894;

    // 0x1809ebb9e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84a5e833d0d1fd91;

    // 0x1809ebba5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2924;

    // 0x1809ebbaf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2937;

    // 0x1809ebbbc: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t141;
    *(uint8_t*)0x7fff001fed1e = t142;
    *(uint8_t*)0x7fff001fed1d = t143;
    *(uint8_t*)0x7fff001fed1c = t144;
    *(uint8_t*)0x7fff001fed1b = t145;
    *(uint8_t*)0x7fff001fed1a = t146;
    *(uint8_t*)0x7fff001fed19 = t147;
    *(uint64_t*)0x7fff001fed18 = v2959;

    // 0x1809ebbcb: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t148;
    *(uint8_t*)0x7fff001fee2e = t149;
    *(uint8_t*)0x7fff001fee2d = t150;
    *(uint8_t*)0x7fff001fee2c = t151;
    *(uint8_t*)0x7fff001fee2b = t152;
    *(uint8_t*)0x7fff001fee2a = t153;
    *(uint8_t*)0x7fff001fee29 = t154;
    *(uint64_t*)0x7fff001fee28 = v2972;

    // 0x1809ebbd7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t155;
    *(uint8_t*)0x7fff001fed7e = t156;
    *(uint8_t*)0x7fff001fed7d = t157;
    *(uint8_t*)0x7fff001fed7c = t158;
    *(uint8_t*)0x7fff001fed7b = t159;
    *(uint8_t*)0x7fff001fed7a = t160;
    *(uint8_t*)0x7fff001fed79 = t161;
    *(uint64_t*)0x7fff001fed78 = v2985;

    // 0x1809ebbe6: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2998;

    // 0x1809ebbf5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t162;
    *(uint8_t*)0x7fff001fed0e = t163;
    *(uint8_t*)0x7fff001fed0d = t164;
    *(uint8_t*)0x7fff001fed0c = t165;
    *(uint8_t*)0x7fff001fed0b = t166;
    *(uint8_t*)0x7fff001fed0a = t167;
    *(uint8_t*)0x7fff001fed09 = t168;
    *(uint64_t*)0x7fff001fed08 = v3011;

    // 0x1809ebc04: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t169;
    *(uint8_t*)0x7fff001fedbe = t170;
    *(uint8_t*)0x7fff001fedbd = t171;
    *(uint8_t*)0x7fff001fedbc = t172;
    *(uint8_t*)0x7fff001fedbb = t173;
    *(uint8_t*)0x7fff001fedba = t174;
    *(uint8_t*)0x7fff001fedb9 = t175;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x1809ebc10: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t176;
    *(uint8_t*)0x7fff001fed2e = t177;
    *(uint8_t*)0x7fff001fed2d = t178;
    *(uint8_t*)0x7fff001fed2c = t179;
    *(uint8_t*)0x7fff001fed2b = t180;
    *(uint8_t*)0x7fff001fed2a = t181;
    *(uint8_t*)0x7fff001fed29 = t182;
    *(uint64_t*)0x7fff001fed28 = v3037;

    // 0x1809ebc1f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3050;

    // 0x1809ebc2b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
    *(uint64_t*)0x7fff001fee20 = v3063;

    // 0x1809ebc51: cmp rdi, r9
    *(bytes<0>*)<sym> = v3091;

    // 0x1809ebc68: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xdbec9ce0e230513d;

    // 0x1809ebc7b: cmp r11, r9
    *(bytes<0>*)<sym> = 0xdbec9ce0e230513e;

    // 0x1809ebc9c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1809ebca9: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1809ebcc1: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ebd0c: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ebd99: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v3523;

    // 0x1809ebdbd: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3550;

    // 0x1809ebdce: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3589;

    // 0x1809ebe0d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x16;
    *(uint8_t*)0x7fff001fed36 = 0x57;
    *(uint8_t*)0x7fff001fed35 = 0x80;
    *(uint8_t*)0x7fff001fed34 = 0xf7;
    *(uint8_t*)0x7fff001fed33 = 0xa8;
    *(uint8_t*)0x7fff001fed32 = 0x65;
    *(uint8_t*)0x7fff001fed31 = 0x59;
    *(uint64_t*)0x7fff001fed30 = v3655;

    // 0x1809ebe2c: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7 = 0x16;
    *(uint8_t*)0x6 = 0x57;
    *(uint8_t*)0x5 = 0x80;
    *(uint8_t*)0x4 = 0xf7;
    *(uint8_t*)0x3 = 0xa8;
    *(uint8_t*)0x2 = 0x65;
    *(uint8_t*)0x1 = 0x59;
    *(uint64_t*)0x0 = v3682;

    // 0x1809ebec8: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3862;

    // 0x1809ebed9: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3901;

    // 0x1809ebefd: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3939;

    // 0x1809ebf1f: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x78;
    *(uint8_t*)0x7fff001fed3a = 0x35;
    *(uint8_t*)0x7fff001fed39 = 0x9b;
    *(uint64_t*)0x7fff001fed38 = v3978;

    // 0x1809ebf36: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x1803209ef = 0x0;
    *(uint8_t*)0x1803209ee = 0x0;
    *(uint8_t*)0x1803209ed = 0x0;
    *(uint8_t*)0x1803209ec = 0x0;
    *(uint8_t*)0x1803209eb = 0x78;
    *(uint8_t*)0x1803209ea = 0x35;
    *(uint8_t*)0x1803209e9 = 0x9b;
    *(uint64_t*)0x1803209e8 = v4005;

    // 0x1809ec008: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3346;

    // 0x1809ec019: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4257;

    // 0x1809ec051: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x1803209f7 = 0x0;
    *(uint8_t*)0x1803209f6 = 0x0;
    *(uint8_t*)0x1803209f5 = 0x0;
    *(uint8_t*)0x1803209f4 = 0x0;
    *(uint8_t*)0x1803209f3 = 0x5d;
    *(uint8_t*)0x1803209f2 = 0x7c;
    *(uint8_t*)0x1803209f1 = 0x86;
    *(uint64_t*)0x1803209f0 = v4323;

    // 0x1809ec098: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x16;
    *(uint8_t*)0x7fff001fed46 = 0x57;
    *(uint8_t*)0x7fff001fed45 = 0x80;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0xa8;
    *(uint8_t*)0x7fff001fed42 = 0x65;
    *(uint8_t*)0x7fff001fed41 = 0x59;
    *(uint64_t*)0x7fff001fed40 = v4408;

    // 0x1809ec0e3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t190;
    *(uint8_t*)0x7fff001fedee = t191;
    *(uint8_t*)0x7fff001feded = t192;
    *(uint8_t*)0x7fff001fedec = t193;
    *(uint8_t*)0x7fff001fedeb = t194;
    *(uint8_t*)0x7fff001fedea = t195;
    *(uint8_t*)0x7fff001fede9 = t196;
    *(uint64_t*)0x7fff001fede8 = v4506;

    // 0x1809ec1ba: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xe;
    *(uint8_t*)0x7fff001fee06 = 0x83;
    *(uint8_t*)0x7fff001fee05 = 0xfc;
    *(uint8_t*)0x7fff001fee04 = 0x10;
    *(uint8_t*)0x7fff001fee03 = 0x12;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xe;
    *(uint64_t*)0x7fff001fee00 = v4761;

    // 0x1809ec20e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9a94148684bb7718;

    // 0x1809ec242: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4924;

    // 0x1809ec2d6: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5108;

    // 0x1809ec32d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x772075ec4c757cea;

    // 0x1809ec344: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5230;

    // 0x1809ec452: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5552;

    // 0x1809ec49f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x23b237f860c84b9;

    // 0x1809ec4b3: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5661;

    // 0x1809ec4e3: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5730;

    // 0x1809ec5c3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5994;

    // 0x1809ec614: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8c905080ba31a00;

    // 0x1809ec69a: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6152;

    // 0x1809ec6a7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x1b;
    *(uint8_t*)0x7fff001fedee = 0x56;
    *(uint8_t*)0x7fff001feded = 0x28;
    *(uint8_t*)0x7fff001fedec = 0x1c;
    *(uint8_t*)0x7fff001fedeb = 0xea;
    *(uint8_t*)0x7fff001fedea = 0xd5;
    *(uint8_t*)0x7fff001fede9 = 0x5e;
    *(uint64_t*)0x7fff001fede8 = v6262;

    // 0x1809ec6b1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6285;

    // 0x1809ec6d3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6328;

    // 0x1809ec73b: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0x56;
    *(uint8_t*)0x7fff001fee45 = 0x28;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0xea;
    *(uint8_t*)0x7fff001fee42 = 0xd5;
    *(uint8_t*)0x7fff001fee41 = 0x5e;
    *(uint64_t*)0x7fff001fee40 = v6270;

    // 0x1809ec73e: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6464;

    // 0x1809ec783: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x1f;
    *(uint8_t*)0x7fff001fedce = 0xe3;
    *(uint8_t*)0x7fff001fedcd = 0xe3;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x50;
    *(uint8_t*)0x7fff001fedca = 0x4f;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v6550;

    // 0x1809ec794: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x31;
    *(uint8_t*)0x7fff001fedbe = 0xca;
    *(uint8_t*)0x7fff001fedbd = 0x3b;
    *(uint8_t*)0x7fff001fedbc = 0xd3;
    *(uint8_t*)0x7fff001fedbb = 0xf1;
    *(uint8_t*)0x7fff001fedba = 0xca;
    *(uint8_t*)0x7fff001fedb9 = 0x1c;
    *(uint64_t*)0x7fff001fedb8 = v6570;

    // 0x1809ec7ab: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6540;

    // 0x1809ec7cc: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x66;
    *(uint8_t*)0x7fff001fedd6 = 0xf6;
    *(uint8_t*)0x7fff001fedd5 = 0x54;
    *(uint8_t*)0x7fff001fedd4 = 0x5f;
    *(uint8_t*)0x7fff001fedd3 = 0x62;
    *(uint8_t*)0x7fff001fedd2 = 0x12;
    *(uint8_t*)0x7fff001fedd1 = 0xe5;
    *(uint64_t*)0x7fff001fedd0 = v6645;

    // 0x1809ec7f5: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6704;

    // 0x1809ec80c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6743;

    // 0x1809ec820: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6770;

    // 0x1809ec83a: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6803;

    // 0x1809ec8a6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6916;

    // 0x1809ec8cb: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6969;

    // 0x1809ec904: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7028;

    // 0x1809ec92f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7081;

    // 0x1809ec947: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7114;

    // 0x1809ec9a9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7219;

    // 0x1809ec9b1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7234;

    // 0x1809ec9b9: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7249;

    // 0x1809eca63: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t197;
    *(uint8_t*)0x7fff001feebe = t198;
    *(uint8_t*)0x7fff001feebd = t199;
    *(uint8_t*)0x7fff001feebc = t200;
    *(uint8_t*)0x7fff001feebb = t201;
    *(uint8_t*)0x7fff001feeba = t202;
    *(uint8_t*)0x7fff001feeb9 = t203;
    *(uint64_t*)0x7fff001feeb8 = v7465;

    // 0x1809eca8e: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x78;
    *(uint8_t*)0x7fff001feec2 = 0x35;
    *(uint8_t*)0x7fff001feec1 = 0x9b;
    *(uint64_t*)0x7fff001feec0 = v7520;

    // 0x1809ecac2: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t204;
    *(uint8_t*)0x7fff001feee6 = t205;
    *(uint8_t*)0x7fff001feee5 = t206;
    *(uint8_t*)0x7fff001feee4 = t207;
    *(uint8_t*)0x7fff001feee3 = t208;
    *(uint8_t*)0x7fff001feee2 = t209;
    *(uint8_t*)0x7fff001feee1 = t210;
    *(uint64_t*)0x7fff001feee0 = v7575;

    // 0x1809ecb11: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x16;
    *(uint8_t*)0x7fff001fef0e = 0x57;
    *(uint8_t*)0x7fff001fef0d = 0x80;
    *(uint8_t*)0x7fff001fef0c = 0xf7;
    *(uint8_t*)0x7fff001fef0b = 0xa8;
    *(uint8_t*)0x7fff001fef0a = 0x65;
    *(uint8_t*)0x7fff001fef09 = 0x59;
    *(uint64_t*)0x7fff001fef08 = v7690;

    // 0x1809ecb18: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t211;
    *(uint8_t*)0x7fff001fef36 = t212;
    *(uint8_t*)0x7fff001fef35 = t213;
    *(uint8_t*)0x7fff001fef34 = t214;
    *(uint8_t*)0x7fff001fef33 = t215;
    *(uint8_t*)0x7fff001fef32 = t216;
    *(uint8_t*)0x7fff001fef31 = t217;
    *(uint64_t*)0x7fff001fef30 = v7379;

    // 0x1809ecb35: mov qword ptr [r9 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x16;
    *(uint8_t*)0x7fff001fefb6 = 0x57;
    *(uint8_t*)0x7fff001fefb5 = 0x80;
    *(uint8_t*)0x7fff001fefb4 = 0xf7;
    *(uint8_t*)0x7fff001fefb3 = 0xa8;
    *(uint8_t*)0x7fff001fefb2 = 0x65;
    *(uint8_t*)0x7fff001fefb1 = 0x59;
    *(uint64_t*)0x7fff001fefb0 = v7744;

    // 0x1809ecb5f: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xda;
    *(uint8_t*)0x7fff001fefde = 0xe1;
    *(uint8_t*)0x7fff001fefdd = 0x3a;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0x8d;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0x7;
    *(uint64_t*)0x7fff001fefd8 = v7793;

    // 0x1803f850a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803f850f;

    // 0x1803f8517: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1803f851c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t218;
    *(uint8_t*)0x7fff001feff6 = t219;
    *(uint8_t*)0x7fff001feff5 = t220;
    *(uint8_t*)0x7fff001feff4 = t221;
    *(uint8_t*)0x7fff001feff3 = t222;
    *(uint8_t*)0x7fff001feff2 = t223;
    *(uint8_t*)0x7fff001feff1 = t224;
    *(uint64_t*)0x7fff001feff0 = v7956;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t225;
    *(uint8_t*)0x7fff001fefee = t226;
    *(uint8_t*)0x7fff001fefed = t227;
    *(uint8_t*)0x7fff001fefec = t228;
    *(uint8_t*)0x7fff001fefeb = t229;
    *(uint8_t*)0x7fff001fefea = t230;
    *(uint8_t*)0x7fff001fefe9 = t231;
    *(uint64_t*)0x7fff001fefe8 = v7914;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t232;
    *(uint8_t*)0x7fff001fefe6 = t233;
    *(uint8_t*)0x7fff001fefe5 = t234;
    *(uint8_t*)0x7fff001fefe4 = t235;
    *(uint8_t*)0x7fff001fefe3 = t236;
    *(uint8_t*)0x7fff001fefe2 = t237;
    *(uint8_t*)0x7fff001fefe1 = t238;
    *(uint64_t*)0x7fff001fefe0 = v7948;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7942;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t239;
```
