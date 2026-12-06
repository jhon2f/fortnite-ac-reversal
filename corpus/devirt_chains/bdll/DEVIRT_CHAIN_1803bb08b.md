# Devirtualized pseudocode — chain bdll_1803bb08b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb08b` |
| seed | `0x11c597afd81dffae` |
| insns_emulated | `955` |
| expected_insns | `863` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 1101 |
| stmts after lifting | 1949 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 622 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xf3c959497dcbdda3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2846)
    t2 = (v3453 - v2918)
    t3 = (v2850 - v4112)
    t4 = (v4114 - v4078)
    t5 = (v4163 + v4155)
    t6 = (v4078 + v4112)
    t7 = (v6322 - v6304)
    t8 = (v6324 - v6295)
    t9 = (v6340 + v6332)
   t10 = (v6388 + v6314)
   t11 = (v6314 - v6400)
   t12 = (v6414 - v6400)
   t13 = (v6501 + v2897)
   t14 = (v6642 - v6509)
   t15 = (v6644 - v6352)
   t16 = (v6662 + v6660)
   t17 = (v6515 + v6672)
   t18 = (v6719 - v6711)
   t19 = (v6735 - v6711)
   t20 = (v7235 * v7233)
   t21 = (v7241 >> 0x20)
   t22 = (v7250 >> 0x3c)
   t23 = (v7243 >> (zext<64>(extract<7:0>(v7252)) & 0x3f))
   t24 = (v7259 ^ v7237)
   t25 = (v7266 * v7233)
   t26 = (v7273 ^ v7231)
   t27 = (v7284 * v7277)
   t28 = (v7290 ^ v7286)
   t29 = (v7277 * v7307)
   t30 = (v7313 ^ v7309)
   t31 = (v7332 * v7229)
   t32 = extract<127:64>((zext<?>(v7332) * 0x3a06ca63))
   t33 = extract<63:0>(bvudiv(concat(v7335, v7334), 0x0))
   t34 = extract<63:0>(bvurem(concat(v7335, v7334), 0x0))
   t35 = extract<63:56>(v2059)
   t36 = extract<55:48>(v2059)
   t37 = extract<47:40>(v2059)
   t38 = extract<39:32>(v2059)
   t39 = extract<31:24>(v2059)
   t40 = extract<23:16>(v2059)
   t41 = extract<15:8>(v2059)
   t42 = extract<63:56>(v2050)
   t43 = extract<55:48>(v2050)
   t44 = extract<47:40>(v2050)
   t45 = extract<39:32>(v2050)
   t46 = extract<31:24>(v2050)
   t47 = extract<23:16>(v2050)
   t48 = extract<15:8>(v2050)
   t49 = extract<63:56>(v2056)
   t50 = extract<55:48>(v2056)
   t51 = extract<47:40>(v2056)
   t52 = extract<39:32>(v2056)
   t53 = extract<31:24>(v2056)
   t54 = extract<23:16>(v2056)
   t55 = extract<15:8>(v2056)
   t56 = extract<63:56>(v2048)
   t57 = extract<55:48>(v2048)
   t58 = extract<47:40>(v2048)
   t59 = extract<39:32>(v2048)
   t60 = extract<31:24>(v2048)
   t61 = extract<23:16>(v2048)
   t62 = extract<15:8>(v2048)
   t63 = extract<63:56>(v2049)
   t64 = extract<55:48>(v2049)
   t65 = extract<47:40>(v2049)
   t66 = extract<39:32>(v2049)
   t67 = extract<31:24>(v2049)
   t68 = extract<23:16>(v2049)
   t69 = extract<15:8>(v2049)
   t70 = extract<63:56>(v2055)
   t71 = extract<55:48>(v2055)
   t72 = extract<47:40>(v2055)
   t73 = extract<39:32>(v2055)
   t74 = extract<31:24>(v2055)
   t75 = extract<23:16>(v2055)
   t76 = extract<15:8>(v2055)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2247)
   t92 = extract<55:48>(v2247)
   t93 = extract<47:40>(v2247)
   t94 = extract<39:32>(v2247)
   t95 = extract<31:24>(v2247)
   t96 = extract<23:16>(v2247)
   t97 = extract<15:8>(v2247)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2057)
  t113 = extract<55:48>(v2057)
  t114 = extract<47:40>(v2057)
  t115 = extract<39:32>(v2057)
  t116 = extract<31:24>(v2057)
  t117 = extract<23:16>(v2057)
  t118 = extract<15:8>(v2057)
  t119 = extract<63:56>(v2805)
  t120 = extract<55:48>(v2805)
  t121 = extract<47:40>(v2805)
  t122 = extract<39:32>(v2805)
  t123 = extract<31:24>(v2805)
  t124 = extract<23:16>(v2805)
  t125 = extract<15:8>(v2805)
  t126 = extract<63:56>(v2818)
  t127 = extract<55:48>(v2818)
  t128 = extract<47:40>(v2818)
  t129 = extract<39:32>(v2818)
  t130 = extract<31:24>(v2818)
  t131 = extract<23:16>(v2818)
  t132 = extract<15:8>(v2818)
  t133 = extract<63:56>(v2833)
  t134 = extract<55:48>(v2833)
  t135 = extract<47:40>(v2833)
  t136 = extract<39:32>(v2833)
  t137 = extract<31:24>(v2833)
  t138 = extract<23:16>(v2833)
  t139 = extract<15:8>(v2833)
  t140 = extract<63:56>(v2846)
  t141 = extract<55:48>(v2846)
  t142 = extract<47:40>(v2846)
  t143 = extract<39:32>(v2846)
  t144 = extract<31:24>(v2846)
  t145 = extract<23:16>(v2846)
  t146 = extract<15:8>(v2846)
  t147 = extract<63:56>(v2897)
  t148 = extract<55:48>(v2897)
  t149 = extract<47:40>(v2897)
  t150 = extract<39:32>(v2897)
  t151 = extract<31:24>(v2897)
  t152 = extract<23:16>(v2897)
  t153 = extract<15:8>(v2897)
  t154 = extract<63:56>(v2920)
  t155 = extract<55:48>(v2920)
  t156 = extract<47:40>(v2920)
  t157 = extract<39:32>(v2920)
  t158 = extract<31:24>(v2920)
  t159 = extract<23:16>(v2920)
  t160 = extract<15:8>(v2920)
  t161 = extract<63:56>(v2946)
  t162 = extract<55:48>(v2946)
  t163 = extract<47:40>(v2946)
  t164 = extract<39:32>(v2946)
  t165 = extract<31:24>(v2946)
  t166 = extract<23:16>(v2946)
  t167 = extract<15:8>(v2946)
  t168 = extract<63:56>(v2972)
  t169 = extract<55:48>(v2972)
  t170 = extract<47:40>(v2972)
  t171 = extract<39:32>(v2972)
  t172 = extract<31:24>(v2972)
  t173 = extract<23:16>(v2972)
  t174 = extract<15:8>(v2972)
  t175 = extract<63:56>(v2985)
  t176 = extract<55:48>(v2985)
  t177 = extract<47:40>(v2985)
  t178 = extract<39:32>(v2985)
  t179 = extract<31:24>(v2985)
  t180 = extract<23:16>(v2985)
  t181 = extract<15:8>(v2985)
  t182 = extract<63:56>(v3011)
  t183 = extract<55:48>(v3011)
  t184 = extract<47:40>(v3011)
  t185 = extract<39:32>(v3011)
  t186 = extract<31:24>(v3011)
  t187 = extract<23:16>(v3011)
  t188 = extract<15:8>(v3011)
  t189 = extract<63:56>(v2918)
  t190 = extract<55:48>(v2918)
  t191 = extract<47:40>(v2918)
  t192 = extract<39:32>(v2918)
  t193 = extract<31:24>(v2918)
  t194 = extract<23:16>(v2918)
  t195 = extract<15:8>(v2918)
  t196 = extract<63:56>(v6444)
  t197 = extract<55:48>(v6444)
  t198 = extract<47:40>(v6444)
  t199 = extract<39:32>(v6444)
  t200 = extract<31:24>(v6444)
  t201 = extract<23:16>(v6444)
  t202 = extract<15:8>(v6444)
  t203 = extract<63:56>(v6676)
  t204 = extract<55:48>(v6676)
  t205 = extract<47:40>(v6676)
  t206 = extract<39:32>(v6676)
  t207 = extract<31:24>(v6676)
  t208 = extract<23:16>(v6676)
  t209 = extract<15:8>(v6676)
  t210 = extract<63:56>(v6392)
  t211 = extract<55:48>(v6392)
  t212 = extract<47:40>(v6392)
  t213 = extract<39:32>(v6392)
  t214 = extract<31:24>(v6392)
  t215 = extract<23:16>(v6392)
  t216 = extract<15:8>(v6392)
  t217 = extract<63:56>(v7157)
  t218 = extract<55:48>(v7157)
  t219 = extract<47:40>(v7157)
  t220 = extract<39:32>(v7157)
  t221 = extract<31:24>(v7157)
  t222 = extract<23:16>(v7157)
  t223 = extract<15:8>(v7157)
  t224 = extract<63:56>(v7115)
  t225 = extract<55:48>(v7115)
  t226 = extract<47:40>(v7115)
  t227 = extract<39:32>(v7115)
  t228 = extract<31:24>(v7115)
  t229 = extract<23:16>(v7115)
  t230 = extract<15:8>(v7115)
  t231 = extract<63:56>(v7149)
  t232 = extract<55:48>(v7149)
  t233 = extract<47:40>(v7149)
  t234 = extract<39:32>(v7149)
  t235 = extract<31:24>(v7149)
  t236 = extract<23:16>(v7149)
  t237 = extract<15:8>(v7149)
  t238 = (v7143 & v7292)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810c68f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808351d9: mov rbp, rsp
    rbp = v2770;

    // 0x1808351e3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808351eb: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1808351f7: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180835203: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x180835208: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180835214: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18083521c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18083522b: mov rax, rdi
    rax = v2850;

    // 0x18083522e: sub rax, r8
    rax = t1;

    // 0x180835256: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180835273: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18083527b: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18083528a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180835296: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1808352b4: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1808352c3: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1808352d2: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1808352de: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180835301: mov r11, r9
    r11 = v3024;

    // 0x18083531c: or rax, r11
    rax = v3041;

    // 0x18083531f: mov r11, r9
    r11 = v3024;

    // 0x180835342: or r10, rax
    r10 = v3130;

    // 0x180835357: mov r8, rax
    r8 = v3170;

    // 0x180835360: mov r11, r9
    r11 = v3024;

    // 0x180835372: mov r14, r11
    r14 = v3207;

    // 0x180835379: or rsi, r14
    rsi = v3174;

    // 0x1808353a5: or r9, rsi
    r9 = v3264;

    // 0x1808353af: mov rsi, rdi
    rsi = v2850;

    // 0x1808353b5: add r10, r9
    r10 = v3146;

    // 0x1808353b8: sub rsi, r9
    rsi = v3301;

    // 0x1808353f9: add r11, rbx
    r11 = v3371;

    // 0x180835435: mov rsi, rdi
    rsi = v2850;

    // 0x18083543f: sub rsi, rcx
    rsi = t2;

    // 0x18083545e: add r9, r10
    r9 = v3484;

    // 0x180835493: mov r9, rdi
    r9 = v2850;

    // 0x18083549d: mov r11, r9
    r11 = v3575;

    // 0x1808354a3: sub r11, r10
    r11 = v3585;

    // 0x1808354b6: add rsi, r10
    rsi = v3611;

    // 0x1808354bd: add rsi, rbx
    rsi = v3619;

    // 0x1808354f5: mov r10, rax
    r10 = v3678;

    // 0x1808354f8: mov r15, r8
    r15 = v3172;

    // 0x180835513: add r10, rax
    r10 = v3707;

    // 0x180835552: add rsi, r10
    rsi = v3749;

    // 0x1808355a0: mov rcx, rax
    rcx = v3868;

    // 0x1808355b3: sub rbx, r10
    rbx = v3881;

    // 0x1808355c3: mov rax, qword ptr [rbp - 0x40]
    rax = v2831;

    // 0x1808355ca: add rsi, r10
    rsi = v3909;

    // 0x1808355d1: mov r8, rcx
    r8 = v3870;

    // 0x1808355d8: add rsi, r14
    rsi = v3917;

    // 0x18083560c: mov r11, r15
    r11 = v3699;

    // 0x180835613: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2998;

    // 0x18083561a: sub rbx, r14
    rbx = v4005;

    // 0x18083562a: add r14, r10
    r14 = v3952;

    // 0x18083563e: add r10, r15
    r10 = v4041;

    // 0x180835659: mov r12, rdx
    r12 = v2848;

    // 0x18083567c: mov r15, qword ptr [rbp - 0x18]
    r15 = v3011;

    // 0x180835680: sub rdi, r15
    rdi = t3;

    // 0x180835683: mov rdx, r13
    rdx = v2912;

    // 0x18083568a: mov r10, r13
    r10 = v2912;

    // 0x180835695: mov r13, r11
    r13 = v3997;

    // 0x180835698: sub rdi, rsi
    rdi = t4;

    // 0x18083569b: sub rdi, rbx
    rdi = v4147;

    // 0x1808356a8: add r14, rdi
    r14 = t5;

    // 0x1808356ab: mov r11, qword ptr [r10 + r15]
    r11 = v3503;

    // 0x1808356af: add rsi, r15
    rsi = t6;

    // 0x1808356b2: add rsi, rbx
    rsi = v4175;

    // 0x1808356b9: add rsi, r14
    rsi = v4183;

    // 0x1808356e2: imul rdi, rcx
    rdi = v4222;

    // 0x1808356f6: mov r10, r11
    r10 = v4173;

    // 0x180835700: mov rcx, r10
    rcx = v4272;

    // 0x180835707: mov rax, r10
    rax = v4272;

    // 0x18083571b: mov r14, r11
    r14 = v4173;

    // 0x180835725: mov rcx, r14
    rcx = v4312;

    // 0x18083572c: mov rdi, r14
    rdi = v4312;

    // 0x18083574e: mov rbx, r11
    rbx = v4173;

    // 0x180835758: mov rcx, rbx
    rcx = v4374;

    // 0x18083575f: mov r9, rbx
    r9 = v4374;

    // 0x18083577d: mov rbx, r11
    rbx = v4173;

    // 0x180835787: mov rcx, rbx
    rcx = v4432;

    // 0x18083578e: mov r14, rbx
    r14 = v4432;

    // 0x1808357e5: mov r14, r11
    r14 = v4173;

    // 0x1808357ef: mov rcx, r14
    rcx = v4552;

    // 0x1808357f6: mov r15, r14
    r15 = v4552;

    // 0x180835832: mov rbx, r11
    rbx = v4173;

    // 0x18083583c: mov rcx, rbx
    rcx = v4642;

    // 0x180835843: mov rdi, rbx
    rdi = v4642;

    // 0x180835857: mov rax, r11
    rax = v4173;

    // 0x180835861: mov rcx, rax
    rcx = v4682;

    // 0x180835868: mov r15, rax
    r15 = v4682;

    // 0x18083586f: shr r15, cl
    r15 = v4697;

    // 0x18083589a: mov rbx, r11
    rbx = v4173;

    // 0x1808358a4: mov rcx, rbx
    rcx = v4760;

    // 0x1808358ab: mov r14, rbx
    r14 = v4760;

    // 0x1808358e4: sub rbx, r9
    rbx = v4840;

    // 0x1808358fb: mov r14, r11
    r14 = v4173;

    // 0x18083590c: mov rcx, r14
    rcx = v4885;

    // 0x180835913: mov r15, r14
    r15 = v4885;

    // 0x180835924: mov r10, r13
    r10 = v4145;

    // 0x18083596b: mov r10, rcx
    r10 = v4976;

    // 0x18083597f: mov rdx, r11
    rdx = v4173;

    // 0x180835989: mov rcx, rdx
    rcx = v5007;

    // 0x180835990: mov rsi, rdx
    rsi = v5007;

    // 0x1808359a4: add rbx, r9
    rbx = v4816;

    // 0x1808359a7: sub rsi, rbx
    rsi = v5047;

    // 0x1808359bb: add r14, rbx
    r14 = v5054;

    // 0x1808359c8: mov rdx, r8
    rdx = v4968;

    // 0x1808359cb: mov rdi, r8
    rdi = v4968;

    // 0x1808359ce: xor rdi, rsi
    rdi = v5092;

    // 0x1808359d5: mov rcx, rdi
    rcx = v5105;

    // 0x1808359dc: mov rax, rdi
    rax = v5105;

    // 0x1808359f0: mov r10, rdx
    r10 = v5094;

    // 0x1808359f3: mov r11, rdx
    r11 = v5094;

    // 0x1808359f6: xor r10, r8
    r10 = v5134;

    // 0x1808359fd: mov rcx, r10
    rcx = v5147;

    // 0x180835a04: mov rdx, r10
    rdx = v5147;

    // 0x180835a36: mov r10, r11
    r10 = v5138;

    // 0x180835a39: mov rdi, r11
    rdi = v5138;

    // 0x180835a3c: xor rdi, rax
    rdi = v5214;

    // 0x180835a43: mov rcx, rdi
    rcx = v5227;

    // 0x180835a4a: mov r8, rdi
    r8 = v5227;

    // 0x180835a6b: mov r11, r12
    r11 = v4076;

    // 0x180835a78: mov r9, qword ptr [rbp - 0x10]
    r9 = v2912;

    // 0x180835a89: sub r12, r14
    r12 = v5307;

    // 0x180835aab: mov rdi, r10
    rdi = v5216;

    // 0x180835ab5: xor rdi, rax
    rdi = v5343;

    // 0x180835abc: mov rcx, rdi
    rcx = v5365;

    // 0x180835ac3: mov r8, rdi
    r8 = v5365;

    // 0x180835aec: mov r9, rcx
    r9 = v5436;

    // 0x180835af9: mov r8, r10
    r8 = v5216;

    // 0x180835afc: xor r8, rdi
    r8 = v5440;

    // 0x180835b03: mov rcx, r8
    rcx = v5451;

    // 0x180835b0a: mov rax, r8
    rax = v5451;

    // 0x180835b29: sub rax, r14
    rax = v5511;

    // 0x180835b2c: sub rax, r12
    rax = v5518;

    // 0x180835b39: mov r10, qword ptr [rbp - 0x30]
    r10 = v2998;

    // 0x180835b3d: mov r8, r10
    r8 = v5536;

    // 0x180835b40: xor r8, rdi
    r8 = v5534;

    // 0x180835b47: mov rcx, r8
    rcx = v5547;

    // 0x180835b4e: mov rsi, r8
    rsi = v5547;

    // 0x180835b76: mov rdi, r10
    rdi = v5536;

    // 0x180835b79: xor rdi, rax
    rdi = v5597;

    // 0x180835b80: mov rcx, rdi
    rcx = v5608;

    // 0x180835b87: mov r8, rdi
    r8 = v5608;

    // 0x180835bb2: mov rsi, r10
    rsi = v5536;

    // 0x180835bb5: mov r15, r10
    r15 = v5536;

    // 0x180835bb8: xor rsi, rax
    rsi = v5664;

    // 0x180835bbf: mov rcx, rsi
    rcx = v5677;

    // 0x180835bc6: mov r10, rsi
    r10 = v5677;

    // 0x180835bee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3870;

    // 0x180835bf9: add rsi, r14
    rsi = v5084;

    // 0x180835c06: sub r11, rsi
    r11 = v5758;

    // 0x180835c26: mov rax, r15
    rax = v5668;

    // 0x180835c29: mov r9, r15
    r9 = v5668;

    // 0x180835c2c: xor rax, r10
    rax = v5794;

    // 0x180835c33: mov rcx, rax
    rcx = v5807;

    // 0x180835c3a: mov r15, rax
    r15 = v5807;

    // 0x180835c79: xor r9, rax
    r9 = v5884;

    // 0x180835c80: mov rcx, r9
    rcx = v5893;

    // 0x180835c87: mov rdx, r9
    rdx = v5893;

    // 0x180835c9f: mov rax, rdx
    rax = v5933;

    // 0x180835ca2: sub rax, r14
    rax = v5951;

    // 0x180835ca5: sub rax, r12
    rax = v5953;

    // 0x180835ca8: sub rax, rbx
    rax = v5961;

    // 0x180835cab: sub rax, r11
    rax = v5969;

    // 0x180835cbb: add rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x180835cbf: add rsi, r11
    rsi = v5995;

    // 0x180835cd3: add rax, rcx
    rax = v6013;

    // 0x180835cd6: mov rdi, rax
    rdi = v6025;

    // 0x180835cf6: add rax, rsi
    rax = v6052;

    // 0x180835d02: sub rsi, rax
    rsi = v6048;

    // 0x180835d0f: add rax, rsi
    rax = v6085;

    // 0x180835d12: mov r10, qword ptr [rbp - 0x98]
    r10 = v4976;

    // 0x180835d21: sub rsi, rax
    rsi = v6077;

    // 0x180835d2e: add rcx, rsi
    rcx = v6120;

    // 0x180835d31: mov rax, qword ptr [rbp - 0x90]
    rax = v5317;

    // 0x180835d40: sub rsi, rcx
    rsi = v6112;

    // 0x180835d4d: add rcx, rsi
    rcx = v6155;

    // 0x180835d50: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5482;

    // 0x180835d5c: or rbx, rax
    rbx = v6130;

    // 0x180835d5f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2920;

    // 0x180835d66: mov rax, qword ptr [rbp - 0xa8]
    rax = v4953;

    // 0x180835d6d: sub rcx, rax
    rcx = v6189;

    // 0x180835d74: add rcx, rax
    rcx = v6191;

    // 0x180835d77: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2972;

    // 0x180835d7e: sub rdx, rcx
    rdx = v6213;

    // 0x180835d81: mov r8, qword ptr [rbp - 0x10]
    r8 = v5768;

    // 0x180835d89: mov rax, qword ptr [rbp - 0x118]
    rax = v2818;

    // 0x180835d90: sub rax, rcx
    rax = v6229;

    // 0x180835d93: sub rax, rdx
    rax = v6231;

    // 0x180835d96: add rdx, rcx
    rdx = v6205;

    // 0x180835d9d: add rdx, rax
    rdx = v6255;

    // 0x180835da0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180835dba: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4076;

    // 0x180835dce: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2933;

    // 0x180835dd8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2846;

    // 0x180835ddf: sub rcx, rdi
    rcx = t7;

    // 0x180835de2: sub rcx, rax
    rcx = t8;

    // 0x180835def: add r9, rcx
    r9 = t9;

    // 0x180835e0c: mov r14, r13
    r14 = v5877;

    // 0x180835e0f: or rdi, r13
    rdi = v6372;

    // 0x180835e12: imul r9, rdi
    r9 = v6342;

    // 0x180835e16: add r9, r15
    r9 = t10;

    // 0x180835e19: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2985;

    // 0x180835e20: sub r15, rcx
    r15 = t11;

    // 0x180835e27: mov rax, qword ptr [rbp - 0x120]
    rax = v2833;

    // 0x180835e2e: sub rax, rcx
    rax = t12;

    // 0x180835e31: sub rax, r15
    rax = v6416;

    // 0x180835e38: add rax, r15
    rax = v6410;

    // 0x180835e3b: add rax, rcx
    rax = v6400;

    // 0x180835e43: mov r13, r10
    r13 = v6095;

    // 0x180835e46: or r13, qword ptr [rbp - 0x18]
    r13 = v4822;

    // 0x180835e4a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3678;

    // 0x180835e56: mov rax, qword ptr [rbp - 0xd0]
    rax = v3641;

    // 0x180835e5d: add rax, rcx
    rax = v6489;

    // 0x180835e6d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2933;

    // 0x180835e85: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5216;

    // 0x180835e8c: add r8, r15
    r8 = v6501;

    // 0x180835e93: sub rcx, r8
    rcx = v6523;

    // 0x180835ea3: add r15, qword ptr [rbp - 0x128]
    r15 = t13;

    // 0x180835eaa: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6474;

    // 0x180835eae: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3707;

    // 0x180835eb5: sub r15, r8
    r15 = v6563;

    // 0x180835eb8: add rcx, r8
    rcx = v6573;

    // 0x180835ebb: mov r8, qword ptr [rbp - 0x10]
    r8 = v5768;

    // 0x180835ec3: sub r15, rax
    r15 = v6581;

    // 0x180835ec6: add rcx, rax
    rcx = v6589;

    // 0x180835ecd: add rcx, r15
    rcx = v6611;

    // 0x180835ed8: mov rax, qword ptr [rbp - 0xe0]
    rax = v2918;

    // 0x180835edf: sub rax, r10
    rax = t14;

    // 0x180835ee2: sub rax, r11
    rax = t15;

    // 0x180835ee5: mov rcx, rax
    rcx = v6652;

    // 0x180835ef2: add rax, rcx
    rax = t16;

    // 0x180835ef5: imul rax, rdi
    rax = v6664;

    // 0x180835ef9: add rdx, rax
    rdx = t17;

    // 0x180835f04: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2959;

    // 0x180835f0b: mov rax, qword ptr [rbp - 0xb0]
    rax = v4173;

    // 0x180835f19: add rdx, rax
    rdx = v6697;

    // 0x180835f1c: mov rax, qword ptr [rbp - 0x140]
    rax = v2805;

    // 0x180835f23: sub rax, rdx
    rax = t18;

    // 0x180835f2a: mov rdi, r8
    rdi = v6597;

    // 0x180835f2d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2946;

    // 0x180835f34: sub rcx, rdx
    rcx = t19;

    // 0x180835f37: sub rcx, rax
    rcx = v6737;

    // 0x180835f3a: add rax, rdx
    rax = v6711;

    // 0x180835f41: add rax, rcx
    rax = v6753;

    // 0x180835f54: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3408;

    // 0x180835f5b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3961;

    // 0x180835f76: mov r9, qword ptr [rbp - 0x58]
    r9 = v6167;

    // 0x180835f7a: sub rsi, r9
    rsi = v6147;

    // 0x180835f87: add rax, rsi
    rax = v6831;

    // 0x180835f8a: mov rdx, rdi
    rdx = v6733;

    // 0x180835f91: or rdx, r14
    rdx = v6379;

    // 0x180835f94: or rdx, rbx
    rdx = v6182;

    // 0x180835f97: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2998;

    // 0x180835f9e: sub rdi, rcx
    rdi = v6863;

    // 0x180835fa1: mov r8, rdi
    r8 = v6871;

    // 0x180835fb5: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3484;

    // 0x180835fbc: add rcx, rdi
    rcx = v6895;

    // 0x180835fc7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4497;

    // 0x180835fce: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5933;

    // 0x180835fe6: mov rdi, rdx
    rdi = v6944;

    // 0x180835ffa: add rdx, rcx
    rdx = v6956;

    // 0x180836014: sub rsi, rax
    rsi = v6823;

    // 0x180836021: add rdx, rsi
    rdx = v7001;

    // 0x180836028: add rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x18083602c: add rcx, qword ptr [rbp - 0x78]
    rcx = v7015;

    // 0x180836030: add rcx, qword ptr [rbp - 0x70]
    rcx = v7023;

    // 0x180836034: add rcx, qword ptr [rbp - 0x68]
    rcx = v7031;

    // 0x180836038: add rcx, r9
    rcx = v7039;

    // 0x18083603b: add rcx, rax
    rcx = v7047;

    // 0x18083603e: add rcx, rdx
    rcx = v7055;

    // 0x180836059: pop rbp
    rbp = v2057;

    // 0x1803ebde7: mov rsp, r12
    rsp = v6267;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6259;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6444;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6623;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6676;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6765;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6392;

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
    rax = v6903;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7131;

    // 0x18014a178: mov rax, rcx
    rax = v7129;

    // 0x18014a185: mov rsi, rcx
    rsi = v7129;

    // 0x18014a188: imul rsi, r11
    rsi = t20;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7237;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t21;

    // 0x18014a193: mov rcx, rsi
    rcx = v7237;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t22;

    // 0x18014a19a: shr rdx, cl
    rdx = t23;

    // 0x18014a19d: xor rdx, rsi
    rdx = t24;

    // 0x18014a1a0: imul rdx, r11
    rdx = t25;

    // 0x18014a1a4: xor rdx, rax
    rdx = t26;

    // 0x18014a1b1: imul rax, rdx
    rax = t27;

    // 0x18014a1bf: xor rcx, rax
    rcx = t28;

    // 0x18014a1d1: imul rdx, rax
    rdx = t29;

    // 0x18014a1df: xor rsi, rdx
    rsi = t30;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7292;

    // 0x18014a1ea: mov rax, r11
    rax = v7322;

    // 0x18014a1ed: mul r10
    rax = t31;
    rdx = t32;

    // 0x18014a1f0: div r8
    rax = t33;
    rdx = t34;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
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
    *(uint8_t*)0x7fff001fee7f = t42;
    *(uint8_t*)0x7fff001fee7e = t43;
    *(uint8_t*)0x7fff001fee7d = t44;
    *(uint8_t*)0x7fff001fee7c = t45;
    *(uint8_t*)0x7fff001fee7b = t46;
    *(uint8_t*)0x7fff001fee7a = t47;
    *(uint8_t*)0x7fff001fee79 = t48;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t49;
    *(uint8_t*)0x7fff001fee26 = t50;
    *(uint8_t*)0x7fff001fee25 = t51;
    *(uint8_t*)0x7fff001fee24 = t52;
    *(uint8_t*)0x7fff001fee23 = t53;
    *(uint8_t*)0x7fff001fee22 = t54;
    *(uint8_t*)0x7fff001fee21 = t55;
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
    *(uint8_t*)0x7fff001feebf = t56;
    *(uint8_t*)0x7fff001feebe = t57;
    *(uint8_t*)0x7fff001feebd = t58;
    *(uint8_t*)0x7fff001feebc = t59;
    *(uint8_t*)0x7fff001feebb = t60;
    *(uint8_t*)0x7fff001feeba = t61;
    *(uint8_t*)0x7fff001feeb9 = t62;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t63;
    *(uint8_t*)0x7fff001feec6 = t64;
    *(uint8_t*)0x7fff001feec5 = t65;
    *(uint8_t*)0x7fff001feec4 = t66;
    *(uint8_t*)0x7fff001feec3 = t67;
    *(uint8_t*)0x7fff001feec2 = t68;
    *(uint8_t*)0x7fff001feec1 = t69;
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
    *(uint8_t*)0x7fff001feee7 = t70;
    *(uint8_t*)0x7fff001feee6 = t71;
    *(uint8_t*)0x7fff001feee5 = t72;
    *(uint8_t*)0x7fff001feee4 = t73;
    *(uint8_t*)0x7fff001feee3 = t74;
    *(uint8_t*)0x7fff001feee2 = t75;
    *(uint8_t*)0x7fff001feee1 = t76;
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
    *(uint8_t*)0x7fff001feeff = t77;
    *(uint8_t*)0x7fff001feefe = t78;
    *(uint8_t*)0x7fff001feefd = t79;
    *(uint8_t*)0x7fff001feefc = t80;
    *(uint8_t*)0x7fff001feefb = t81;
    *(uint8_t*)0x7fff001feefa = t82;
    *(uint8_t*)0x7fff001feef9 = t83;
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
    *(uint8_t*)0x7fff001fef0f = t84;
    *(uint8_t*)0x7fff001fef0e = t85;
    *(uint8_t*)0x7fff001fef0d = t86;
    *(uint8_t*)0x7fff001fef0c = t87;
    *(uint8_t*)0x7fff001fef0b = t88;
    *(uint8_t*)0x7fff001fef0a = t89;
    *(uint8_t*)0x7fff001fef09 = t90;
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
    *(uint8_t*)0x7fff001fef37 = t91;
    *(uint8_t*)0x7fff001fef36 = t92;
    *(uint8_t*)0x7fff001fef35 = t93;
    *(uint8_t*)0x7fff001fef34 = t94;
    *(uint8_t*)0x7fff001fef33 = t95;
    *(uint8_t*)0x7fff001fef32 = t96;
    *(uint8_t*)0x7fff001fef31 = t97;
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
    *(uint8_t*)0x7fff001fef67 = t98;
    *(uint8_t*)0x7fff001fef66 = t99;
    *(uint8_t*)0x7fff001fef65 = t100;
    *(uint8_t*)0x7fff001fef64 = t101;
    *(uint8_t*)0x7fff001fef63 = t102;
    *(uint8_t*)0x7fff001fef62 = t103;
    *(uint8_t*)0x7fff001fef61 = t104;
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
    *(uint8_t*)0x7fff001fef7f = t105;
    *(uint8_t*)0x7fff001fef7e = t106;
    *(uint8_t*)0x7fff001fef7d = t107;
    *(uint8_t*)0x7fff001fef7c = t108;
    *(uint8_t*)0x7fff001fef7b = t109;
    *(uint8_t*)0x7fff001fef7a = t110;
    *(uint8_t*)0x7fff001fef79 = t111;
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
    *(uint8_t*)0x7fff001fefbf = t112;
    *(uint8_t*)0x7fff001fefbe = t113;
    *(uint8_t*)0x7fff001fefbd = t114;
    *(uint8_t*)0x7fff001fefbc = t115;
    *(uint8_t*)0x7fff001fefbb = t116;
    *(uint8_t*)0x7fff001fefba = t117;
    *(uint8_t*)0x7fff001fefb9 = t118;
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

    // 0x1803bb0a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810c6902: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810c6913: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808351d8: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808351e7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x49;
    *(uint8_t*)0x7fff001fede6 = 0xaf;
    *(uint8_t*)0x7fff001fede5 = 0x89;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0x82;
    *(uint8_t*)0x7fff001fede1 = 0xaa;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1808351f0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t119;
    *(uint8_t*)0x7fff001fecf6 = t120;
    *(uint8_t*)0x7fff001fecf5 = t121;
    *(uint8_t*)0x7fff001fecf4 = t122;
    *(uint8_t*)0x7fff001fecf3 = t123;
    *(uint8_t*)0x7fff001fecf2 = t124;
    *(uint8_t*)0x7fff001fecf1 = t125;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x1808351fc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t126;
    *(uint8_t*)0x7fff001fed1e = t127;
    *(uint8_t*)0x7fff001fed1d = t128;
    *(uint8_t*)0x7fff001fed1c = t129;
    *(uint8_t*)0x7fff001fed1b = t130;
    *(uint8_t*)0x7fff001fed1a = t131;
    *(uint8_t*)0x7fff001fed19 = t132;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x18083520d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t133;
    *(uint8_t*)0x7fff001fed16 = t134;
    *(uint8_t*)0x7fff001fed15 = t135;
    *(uint8_t*)0x7fff001fed14 = t136;
    *(uint8_t*)0x7fff001fed13 = t137;
    *(uint8_t*)0x7fff001fed12 = t138;
    *(uint8_t*)0x7fff001fed11 = t139;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x180835231: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t140;
    *(uint8_t*)0x7fff001fed2e = t141;
    *(uint8_t*)0x7fff001fed2d = t142;
    *(uint8_t*)0x7fff001fed2c = t143;
    *(uint8_t*)0x7fff001fed2b = t144;
    *(uint8_t*)0x7fff001fed2a = t145;
    *(uint8_t*)0x7fff001fed29 = t146;
    *(uint64_t*)0x7fff001fed28 = v2846;

    // 0x180835242: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8f9cce2862c6c63b;

    // 0x180835253: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x8f9cce2862c6c63c;

    // 0x18083525e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t147;
    *(uint8_t*)0x7fff001fed0e = t148;
    *(uint8_t*)0x7fff001fed0d = t149;
    *(uint8_t*)0x7fff001fed0c = t150;
    *(uint8_t*)0x7fff001fed0b = t151;
    *(uint8_t*)0x7fff001fed0a = t152;
    *(uint8_t*)0x7fff001fed09 = t153;
    *(uint64_t*)0x7fff001fed08 = v2897;

    // 0x180835283: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t154;
    *(uint8_t*)0x7fff001fed36 = t155;
    *(uint8_t*)0x7fff001fed35 = t156;
    *(uint8_t*)0x7fff001fed34 = t157;
    *(uint8_t*)0x7fff001fed33 = t158;
    *(uint8_t*)0x7fff001fed32 = t159;
    *(uint8_t*)0x7fff001fed31 = t160;
    *(uint64_t*)0x7fff001fed30 = v2920;

    // 0x180835292: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2933;

    // 0x18083529e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t161;
    *(uint8_t*)0x7fff001fecfe = t162;
    *(uint8_t*)0x7fff001fecfd = t163;
    *(uint8_t*)0x7fff001fecfc = t164;
    *(uint8_t*)0x7fff001fecfb = t165;
    *(uint8_t*)0x7fff001fecfa = t166;
    *(uint8_t*)0x7fff001fecf9 = t167;
    *(uint64_t*)0x7fff001fecf8 = v2946;

    // 0x1808352ad: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2959;

    // 0x1808352bc: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t168;
    *(uint8_t*)0x7fff001fed3e = t169;
    *(uint8_t*)0x7fff001fed3d = t170;
    *(uint8_t*)0x7fff001fed3c = t171;
    *(uint8_t*)0x7fff001fed3b = t172;
    *(uint8_t*)0x7fff001fed3a = t173;
    *(uint8_t*)0x7fff001fed39 = t174;
    *(uint64_t*)0x7fff001fed38 = v2972;

    // 0x1808352cb: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t175;
    *(uint8_t*)0x7fff001fed26 = t176;
    *(uint8_t*)0x7fff001fed25 = t177;
    *(uint8_t*)0x7fff001fed24 = t178;
    *(uint8_t*)0x7fff001fed23 = t179;
    *(uint8_t*)0x7fff001fed22 = t180;
    *(uint8_t*)0x7fff001fed21 = t181;
    *(uint64_t*)0x7fff001fed20 = v2985;

    // 0x1808352da: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x1808352e6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t182;
    *(uint8_t*)0x7fff001fee1e = t183;
    *(uint8_t*)0x7fff001fee1d = t184;
    *(uint8_t*)0x7fff001fee1c = t185;
    *(uint8_t*)0x7fff001fee1b = t186;
    *(uint8_t*)0x7fff001fee1a = t187;
    *(uint8_t*)0x7fff001fee19 = t188;
    *(uint64_t*)0x7fff001fee18 = v3011;

    // 0x18083530e: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180835326: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180835351: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xd0ad2e0c706978be;

    // 0x180835369: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180835380: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180835400: mov qword ptr [rsi + r10], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v3383;

    // 0x180835421: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x56;
    *(uint8_t*)0x7fff001fed4e = 0x2b;
    *(uint8_t*)0x7fff001fed4d = 0x48;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0x6e;
    *(uint8_t*)0x7fff001fed4a = 0xf4;
    *(uint8_t*)0x7fff001fed49 = 0xbb;
    *(uint64_t*)0x7fff001fed48 = v3408;

    // 0x180835438: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t189;
    *(uint8_t*)0x7fff001fed56 = t190;
    *(uint8_t*)0x7fff001fed55 = t191;
    *(uint8_t*)0x7fff001fed54 = t192;
    *(uint8_t*)0x7fff001fed53 = t193;
    *(uint8_t*)0x7fff001fed52 = t194;
    *(uint8_t*)0x7fff001fed51 = t195;
    *(uint64_t*)0x7fff001fed50 = v2918;

    // 0x180835457: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x3c;
    *(uint8_t*)0x7fff001fed45 = 0x5e;
    *(uint8_t*)0x7fff001fed44 = 0x2;
    *(uint8_t*)0x7fff001fed43 = 0xe7;
    *(uint8_t*)0x7fff001fed42 = 0x10;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3484;

    // 0x180835461: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7 = 0xa8;
    *(uint8_t*)0x6 = 0x3c;
    *(uint8_t*)0x5 = 0x5e;
    *(uint8_t*)0x4 = 0x2;
    *(uint8_t*)0x3 = 0xe7;
    *(uint8_t*)0x2 = 0x10;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3503;

    // 0x180835496: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1808354cd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x20;
    *(uint8_t*)0x7fff001fed65 = 0xfd;
    *(uint8_t*)0x7fff001fed64 = 0x8b;
    *(uint8_t*)0x7fff001fed63 = 0x26;
    *(uint8_t*)0x7fff001fed62 = 0x3;
    *(uint8_t*)0x7fff001fed61 = 0xb3;
    *(uint64_t*)0x7fff001fed60 = v3641;

    // 0x1808354f1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3678;

    // 0x18083550c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x3a;
    *(uint8_t*)0x7fff001fed5a = 0x6;
    *(uint8_t*)0x7fff001fed59 = 0xca;
    *(uint64_t*)0x7fff001fed58 = v3707;

    // 0x180835520: mov qword ptr [r11 + rsi], r10
    *(uint8_t*)0x180320a5f = 0x0;
    *(uint8_t*)0x180320a5e = 0x0;
    *(uint8_t*)0x180320a5d = 0x0;
    *(uint8_t*)0x180320a5c = 0x0;
    *(uint8_t*)0x180320a5b = 0x3a;
    *(uint8_t*)0x180320a5a = 0x6;
    *(uint8_t*)0x180320a59 = 0xca;
    *(uint64_t*)0x180320a58 = v3726;

    // 0x180835580: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x5ce23033fd5e06b9;

    // 0x180835583: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180835591: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18083559a: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x5ce23033fd5e06ba;

    // 0x1808355d4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3870;

    // 0x1808355f5: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x67;
    *(uint8_t*)0x7fff001fed6e = 0xb4;
    *(uint8_t*)0x7fff001fed6d = 0xdc;
    *(uint8_t*)0x7fff001fed6c = 0x46;
    *(uint8_t*)0x7fff001fed6b = 0x46;
    *(uint8_t*)0x7fff001fed6a = 0xd;
    *(uint8_t*)0x7fff001fed69 = 0x4b;
    *(uint64_t*)0x7fff001fed68 = v3961;

    // 0x18083564b: mov qword ptr [rbx + rsi], r10
    *(uint8_t*)0x180320a67 = 0x0;
    *(uint8_t*)0x180320a66 = 0x0;
    *(uint8_t*)0x180320a65 = 0x0;
    *(uint8_t*)0x180320a64 = 0x0;
    *(uint8_t*)0x180320a63 = 0x6e;
    *(uint8_t*)0x180320a62 = 0x26;
    *(uint8_t*)0x180320a61 = 0xb6;
    *(uint64_t*)0x180320a60 = v4053;

    // 0x180835686: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2912;

    // 0x1808357bf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x24;
    *(uint8_t*)0x7fff001fed7e = 0x32;
    *(uint8_t*)0x7fff001fed7d = 0x28;
    *(uint8_t*)0x7fff001fed7c = 0x38;
    *(uint8_t*)0x7fff001fed7b = 0xa;
    *(uint8_t*)0x7fff001fed7a = 0x79;
    *(uint8_t*)0x7fff001fed79 = 0x51;
    *(uint64_t*)0x7fff001fed78 = v4497;

    // 0x180835814: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfc2187917662f751;

    // 0x180835824: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4613;

    // 0x1808358d6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4822;

    // 0x1808358fe: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xa8;
    *(uint8_t*)0x7fff001fed86 = 0x3c;
    *(uint8_t*)0x7fff001fed85 = 0x5e;
    *(uint8_t*)0x7fff001fed84 = 0x2;
    *(uint8_t*)0x7fff001fed83 = 0xe7;
    *(uint8_t*)0x7fff001fed82 = 0x10;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4173;

    // 0x180835937: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7160fbbb9f564a50;

    // 0x180835948: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4953;

    // 0x18083596e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4976;

    // 0x180835a6e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x29;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0x6f;
    *(uint8_t*)0x7fff001fedac = 0x42;
    *(uint8_t*)0x7fff001fedab = 0x9b;
    *(uint8_t*)0x7fff001fedaa = 0xf9;
    *(uint8_t*)0x7fff001feda9 = 0x8f;
    *(uint64_t*)0x7fff001feda8 = v4076;

    // 0x180835a8f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5317;

    // 0x180835aae: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5216;

    // 0x180835ae6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf75b9ded78c5504a;

    // 0x180835b1b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5482;

    // 0x180835c0d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5768;

    // 0x180835c5b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2267c0b662ed4cc8;

    // 0x180835c9b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x2;
    *(uint8_t*)0x7fff001fee0e = 0x58;
    *(uint8_t*)0x7fff001fee0d = 0xd;
    *(uint8_t*)0x7fff001fee0c = 0x4a;
    *(uint8_t*)0x7fff001fee0b = 0xd8;
    *(uint8_t*)0x7fff001fee0a = 0x5f;
    *(uint8_t*)0x7fff001fee09 = 0xec;
    *(uint64_t*)0x7fff001fee08 = v5933;

    // 0x180835cd9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x78;
    *(uint8_t*)0x7fff001fedd6 = 0x86;
    *(uint8_t*)0x7fff001fedd5 = 0xc7;
    *(uint8_t*)0x7fff001fedd4 = 0xe5;
    *(uint8_t*)0x7fff001fedd3 = 0x24;
    *(uint8_t*)0x7fff001fedd2 = 0x84;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v6025;

    // 0x180835cfe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6062;

    // 0x180835d1d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6097;

    // 0x180835d3c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6132;

    // 0x180835d58: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6167;

    // 0x180835da7: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xe5;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0x84;
    *(uint8_t*)0x7fff001fee41 = 0xda;
    *(uint64_t*)0x7fff001fee40 = v6033;

    // 0x180835dab: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6259;

    // 0x180835e3e: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t196;
    *(uint8_t*)0x7fff001feebe = t197;
    *(uint8_t*)0x7fff001feebd = t198;
    *(uint8_t*)0x7fff001feebc = t199;
    *(uint8_t*)0x7fff001feebb = t200;
    *(uint8_t*)0x7fff001feeba = t201;
    *(uint8_t*)0x7fff001feeb9 = t202;
    *(uint64_t*)0x7fff001feeb8 = v6444;

    // 0x180835e52: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6474;

    // 0x180835ed0: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x3a;
    *(uint8_t*)0x7fff001feec2 = 0x6;
    *(uint8_t*)0x7fff001feec1 = 0xca;
    *(uint64_t*)0x7fff001feec0 = v6623;

    // 0x180835efc: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t203;
    *(uint8_t*)0x7fff001feee6 = t204;
    *(uint8_t*)0x7fff001feee5 = t205;
    *(uint8_t*)0x7fff001feee4 = t206;
    *(uint8_t*)0x7fff001feee3 = t207;
    *(uint8_t*)0x7fff001feee2 = t208;
    *(uint8_t*)0x7fff001feee1 = t209;
    *(uint64_t*)0x7fff001feee0 = v6676;

    // 0x180835f44: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0xa8;
    *(uint8_t*)0x7fff001fef0e = 0x3c;
    *(uint8_t*)0x7fff001fef0d = 0x5e;
    *(uint8_t*)0x7fff001fef0c = 0x2;
    *(uint8_t*)0x7fff001fef0b = 0xe7;
    *(uint8_t*)0x7fff001fef0a = 0x10;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6765;

    // 0x180835f4c: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
    *(uint64_t*)0x7fff001fef30 = v6392;

    // 0x180835fbf: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xa8;
    *(uint8_t*)0x7fff001fefb6 = 0x3c;
    *(uint8_t*)0x7fff001fefb5 = 0x5e;
    *(uint8_t*)0x7fff001fefb4 = 0x2;
    *(uint8_t*)0x7fff001fefb3 = 0xe7;
    *(uint8_t*)0x7fff001fefb2 = 0x10;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6903;

    // 0x180835ffd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x26;
    *(uint8_t*)0x7fff001fefde = 0x96;
    *(uint8_t*)0x7fff001fefdd = 0x23;
    *(uint8_t*)0x7fff001fefdc = 0xf4;
    *(uint8_t*)0x7fff001fefdb = 0x42;
    *(uint8_t*)0x7fff001fefda = 0x8d;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint64_t*)0x7fff001fefd8 = v6968;

    // 0x1803ebdea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1803ebdef;

    // 0x1803ebdf7: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1803ebdfc;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t217;
    *(uint8_t*)0x7fff001feff6 = t218;
    *(uint8_t*)0x7fff001feff5 = t219;
    *(uint8_t*)0x7fff001feff4 = t220;
    *(uint8_t*)0x7fff001feff3 = t221;
    *(uint8_t*)0x7fff001feff2 = t222;
    *(uint8_t*)0x7fff001feff1 = t223;
    *(uint64_t*)0x7fff001feff0 = v7157;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t224;
    *(uint8_t*)0x7fff001fefee = t225;
    *(uint8_t*)0x7fff001fefed = t226;
    *(uint8_t*)0x7fff001fefec = t227;
    *(uint8_t*)0x7fff001fefeb = t228;
    *(uint8_t*)0x7fff001fefea = t229;
    *(uint8_t*)0x7fff001fefe9 = t230;
    *(uint64_t*)0x7fff001fefe8 = v7115;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t231;
    *(uint8_t*)0x7fff001fefe6 = t232;
    *(uint8_t*)0x7fff001fefe5 = t233;
    *(uint8_t*)0x7fff001fefe4 = t234;
    *(uint8_t*)0x7fff001fefe3 = t235;
    *(uint8_t*)0x7fff001fefe2 = t236;
    *(uint8_t*)0x7fff001fefe1 = t237;
    *(uint64_t*)0x7fff001fefe0 = v7149;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7143;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t238;
```
