# Devirtualized pseudocode — chain bdll_1803c28f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c28f4` |
| seed | `0xa0b2517be0f26d20` |
| insns_emulated | `482` |
| expected_insns | `332` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 419 |
| raw mem_writes | 897 |
| stmts after lifting | 1316 |
| constant-only writes before fold | 837 |
| constant-only writes after fold  | 837 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 454 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x0
   r13 = 0xbd881e6c10bc282c
   rsp = 0x7fff001fef00
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3572 - v3552)
    t2 = (v3743 - v3750)
    t3 = (v3760 + v3752)
    t4 = (v3770 + v3750)
    t5 = (v3902 * v3900)
    t6 = (v3914 - v3774)
    t7 = (v3930 * v3928)
    t8 = (v4009 + v3552)
    t9 = (v4471 * v4469)
   t10 = (v4477 >> 0x20)
   t11 = (v4486 >> 0x3c)
   t12 = (v4479 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t13 = (v4495 ^ v4473)
   t14 = (v4506 * v4469)
   t15 = (v4513 ^ v4463)
   t16 = (v4550 * v4517)
   t17 = -(v4552)
   t18 = (v4568 * v4517)
   t19 = -(v4570)
   t20 = (v4467 * v4517)
   t21 = -(v4603)
   t22 = (v4615 * v4517)
   t23 = (v4621 ^ v4463)
   t24 = (v4623 ^ v4617)
   t25 = (v4502 * v4517)
   t26 = (v4641 - v4637)
   t27 = (v4718 * v4716)
   t28 = (v4724 >> 0x20)
   t29 = (v4733 >> 0x3c)
   t30 = (v4726 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t31 = (v4742 ^ v4720)
   t32 = (v4749 * v4716)
   t33 = (v4756 ^ v4662)
   t34 = (v4767 * v4760)
   t35 = (v4773 ^ v4769)
   t36 = (v4782 * v4760)
   t37 = (v4788 ^ v4784)
   t38 = (v4797 * v4760)
   t39 = (v4803 ^ v4799)
   t40 = extract<63:56>(v2059)
   t41 = extract<55:48>(v2059)
   t42 = extract<47:40>(v2059)
   t43 = extract<39:32>(v2059)
   t44 = extract<31:24>(v2059)
   t45 = extract<23:16>(v2059)
   t46 = extract<15:8>(v2059)
   t47 = extract<63:56>(v2050)
   t48 = extract<55:48>(v2050)
   t49 = extract<47:40>(v2050)
   t50 = extract<39:32>(v2050)
   t51 = extract<31:24>(v2050)
   t52 = extract<23:16>(v2050)
   t53 = extract<15:8>(v2050)
   t54 = extract<63:56>(v2056)
   t55 = extract<55:48>(v2056)
   t56 = extract<47:40>(v2056)
   t57 = extract<39:32>(v2056)
   t58 = extract<31:24>(v2056)
   t59 = extract<23:16>(v2056)
   t60 = extract<15:8>(v2056)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2049)
   t69 = extract<55:48>(v2049)
   t70 = extract<47:40>(v2049)
   t71 = extract<39:32>(v2049)
   t72 = extract<31:24>(v2049)
   t73 = extract<23:16>(v2049)
   t74 = extract<15:8>(v2049)
   t75 = extract<63:56>(v2055)
   t76 = extract<55:48>(v2055)
   t77 = extract<47:40>(v2055)
   t78 = extract<39:32>(v2055)
   t79 = extract<31:24>(v2055)
   t80 = extract<23:16>(v2055)
   t81 = extract<15:8>(v2055)
   t82 = extract<63:56>(v2054)
   t83 = extract<55:48>(v2054)
   t84 = extract<47:40>(v2054)
   t85 = extract<39:32>(v2054)
   t86 = extract<31:24>(v2054)
   t87 = extract<23:16>(v2054)
   t88 = extract<15:8>(v2054)
   t89 = extract<63:56>(v2051)
   t90 = extract<55:48>(v2051)
   t91 = extract<47:40>(v2051)
   t92 = extract<39:32>(v2051)
   t93 = extract<31:24>(v2051)
   t94 = extract<23:16>(v2051)
   t95 = extract<15:8>(v2051)
   t96 = extract<63:56>(v2247)
   t97 = extract<55:48>(v2247)
   t98 = extract<47:40>(v2247)
   t99 = extract<39:32>(v2247)
  t100 = extract<31:24>(v2247)
  t101 = extract<23:16>(v2247)
  t102 = extract<15:8>(v2247)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2053)
  t111 = extract<55:48>(v2053)
  t112 = extract<47:40>(v2053)
  t113 = extract<39:32>(v2053)
  t114 = extract<31:24>(v2053)
  t115 = extract<23:16>(v2053)
  t116 = extract<15:8>(v2053)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v3552)
  t125 = extract<55:48>(v3552)
  t126 = extract<47:40>(v3552)
  t127 = extract<39:32>(v3552)
  t128 = extract<31:24>(v3552)
  t129 = extract<23:16>(v3552)
  t130 = extract<15:8>(v3552)
  t131 = extract<63:56>(v3679)
  t132 = extract<55:48>(v3679)
  t133 = extract<47:40>(v3679)
  t134 = extract<39:32>(v3679)
  t135 = extract<31:24>(v3679)
  t136 = extract<23:16>(v3679)
  t137 = extract<15:8>(v3679)
  t138 = extract<63:56>(v3971)
  t139 = extract<55:48>(v3971)
  t140 = extract<47:40>(v3971)
  t141 = extract<39:32>(v3971)
  t142 = extract<31:24>(v3971)
  t143 = extract<23:16>(v3971)
  t144 = extract<15:8>(v3971)
  t145 = extract<63:56>(v3990)
  t146 = extract<55:48>(v3990)
  t147 = extract<47:40>(v3990)
  t148 = extract<39:32>(v3990)
  t149 = extract<31:24>(v3990)
  t150 = extract<23:16>(v3990)
  t151 = extract<15:8>(v3990)
  t152 = extract<63:56>(v4011)
  t153 = extract<55:48>(v4011)
  t154 = extract<47:40>(v4011)
  t155 = extract<39:32>(v4011)
  t156 = extract<31:24>(v4011)
  t157 = extract<23:16>(v4011)
  t158 = extract<15:8>(v4011)
  t159 = extract<63:56>(v4030)
  t160 = extract<55:48>(v4030)
  t161 = extract<47:40>(v4030)
  t162 = extract<39:32>(v4030)
  t163 = extract<31:24>(v4030)
  t164 = extract<23:16>(v4030)
  t165 = extract<15:8>(v4030)
  t166 = extract<63:56>(v4080)
  t167 = extract<55:48>(v4080)
  t168 = extract<47:40>(v4080)
  t169 = extract<39:32>(v4080)
  t170 = extract<31:24>(v4080)
  t171 = extract<23:16>(v4080)
  t172 = extract<15:8>(v4080)
  t173 = extract<63:56>(v4303)
  t174 = extract<55:48>(v4303)
  t175 = extract<47:40>(v4303)
  t176 = extract<39:32>(v4303)
  t177 = extract<31:24>(v4303)
  t178 = extract<23:16>(v4303)
  t179 = extract<15:8>(v4303)
  t180 = extract<63:56>(v4307)
  t181 = extract<55:48>(v4307)
  t182 = extract<47:40>(v4307)
  t183 = extract<39:32>(v4307)
  t184 = extract<31:24>(v4307)
  t185 = extract<23:16>(v4307)
  t186 = extract<15:8>(v4307)
  t187 = extract<63:56>(v4327)
  t188 = extract<55:48>(v4327)
  t189 = extract<47:40>(v4327)
  t190 = extract<39:32>(v4327)
  t191 = extract<31:24>(v4327)
  t192 = extract<23:16>(v4327)
  t193 = extract<15:8>(v4327)
  t194 = extract<63:56>(v4323)
  t195 = extract<55:48>(v4323)
  t196 = extract<47:40>(v4323)
  t197 = extract<39:32>(v4323)
  t198 = extract<31:24>(v4323)
  t199 = extract<23:16>(v4323)
  t200 = extract<15:8>(v4323)
  t201 = extract<63:56>(v4281)
  t202 = extract<55:48>(v4281)
  t203 = extract<47:40>(v4281)
  t204 = extract<39:32>(v4281)
  t205 = extract<31:24>(v4281)
  t206 = extract<23:16>(v4281)
  t207 = extract<15:8>(v4281)
  t208 = extract<63:56>(v4337)
  t209 = extract<55:48>(v4337)
  t210 = extract<47:40>(v4337)
  t211 = extract<39:32>(v4337)
  t212 = extract<31:24>(v4337)
  t213 = extract<23:16>(v4337)
  t214 = extract<15:8>(v4337)
  t215 = extract<63:56>(v4315)
  t216 = extract<55:48>(v4315)
  t217 = extract<47:40>(v4315)
  t218 = extract<39:32>(v4315)
  t219 = extract<31:24>(v4315)
  t220 = extract<23:16>(v4315)
  t221 = extract<15:8>(v4315)
  t222 = extract<63:56>(v4465)
  t223 = extract<55:48>(v4465)
  t224 = extract<47:40>(v4465)
  t225 = extract<39:32>(v4465)
  t226 = extract<31:24>(v4465)
  t227 = extract<23:16>(v4465)
  t228 = extract<15:8>(v4465)
  t229 = extract<63:56>(v4586)
  t230 = extract<55:48>(v4586)
  t231 = extract<47:40>(v4586)
  t232 = extract<39:32>(v4586)
  t233 = extract<31:24>(v4586)
  t234 = extract<23:16>(v4586)
  t235 = extract<15:8>(v4586)
  t236 = extract<63:56>(v4637)
  t237 = extract<55:48>(v4637)
  t238 = extract<47:40>(v4637)
  t239 = extract<39:32>(v4637)
  t240 = extract<31:24>(v4637)
  t241 = extract<23:16>(v4637)
  t242 = extract<15:8>(v4637)
  t243 = extract<63:56>(v4630)
  t244 = extract<55:48>(v4630)
  t245 = extract<47:40>(v4630)
  t246 = extract<39:32>(v4630)
  t247 = extract<31:24>(v4630)
  t248 = extract<23:16>(v4630)
  t249 = extract<15:8>(v4630)
  t250 = extract<63:56>(v4463)
  t251 = extract<55:48>(v4463)
  t252 = extract<47:40>(v4463)
  t253 = extract<39:32>(v4463)
  t254 = extract<31:24>(v4463)
  t255 = extract<23:16>(v4463)
  t256 = extract<15:8>(v4463)
  t257 = (v4790 & v4775)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dbc017: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d46609: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180d4661b: mov rdi, rsi
    rdi = v2790;

    // 0x180d4661e: xor rdi, rax
    rdi = v2792;

    // 0x180d46625: mov rcx, rdi
    rcx = v2803;

    // 0x180d4662c: mov r8, rdi
    r8 = v2803;

    // 0x180d46640: mov r10, rsi
    r10 = v2790;

    // 0x180d46643: xor r10, r9
    r10 = v2832;

    // 0x180d4664a: mov rcx, r10
    rcx = v2843;

    // 0x180d46651: mov rdx, r10
    rdx = v2843;

    // 0x180d46683: mov r9, rsi
    r9 = v2790;

    // 0x180d46686: xor r9, rax
    r9 = v2911;

    // 0x180d4668d: mov rcx, r9
    rcx = v2922;

    // 0x180d46694: mov r10, r9
    r10 = v2922;

    // 0x180d4669b: shr r10, cl
    r10 = v2937;

    // 0x180d466bf: mov r10, rsi
    r10 = v2790;

    // 0x180d466c2: xor r10, rax
    r10 = v2978;

    // 0x180d466c9: mov rcx, r10
    rcx = v2989;

    // 0x180d466d0: mov r11, r10
    r11 = v2989;

    // 0x180d46703: mov r11, rsi
    r11 = v2790;

    // 0x180d46706: xor r11, r10
    r11 = v3061;

    // 0x180d4670d: mov rcx, r11
    rcx = v3072;

    // 0x180d46714: mov rbx, r11
    rbx = v3072;

    // 0x180d4671e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180d46774: sub r11, rdi
    r11 = v3185;

    // 0x180d46777: imul r11, r13
    r11 = v3187;

    // 0x180d46785: mov rdx, rsi
    rdx = v2790;

    // 0x180d46788: xor rdx, rax
    rdx = v3199;

    // 0x180d4678f: mov rcx, rdx
    rcx = v3210;

    // 0x180d46796: mov rbx, rdx
    rbx = v3210;

    // 0x180d467aa: mov r15, rsi
    r15 = v2790;

    // 0x180d467ad: xor r15, r10
    r15 = v3239;

    // 0x180d467b4: mov rcx, r15
    rcx = v3250;

    // 0x180d467bb: mov rbp, r15
    rbp = v3250;

    // 0x180d467c2: shr rbp, cl
    rbp = v3265;

    // 0x180d467ed: mov r10, rsi
    r10 = v2790;

    // 0x180d467f0: xor r10, rdx
    r10 = v3317;

    // 0x180d467f7: mov rcx, r10
    rcx = v3328;

    // 0x180d467fe: mov r15, r10
    r15 = v3328;

    // 0x180d46832: mov rdx, rsi
    rdx = v2790;

    // 0x180d46835: xor rdx, rax
    rdx = v3400;

    // 0x180d4683c: mov rcx, rdx
    rcx = v3411;

    // 0x180d46843: mov r15, rdx
    r15 = v3411;

    // 0x180d46872: mov r14, rcx
    r14 = v3474;

    // 0x180d46891: add rax, rsi
    rax = v2790;

    // 0x180d46899: xor rsi, r15
    rsi = v3483;

    // 0x180d468a0: mov rcx, rsi
    rcx = v3521;

    // 0x180d468a7: mov rax, rsi
    rax = v3521;

    // 0x180d468b1: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x180d468b5: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180d468c2: mov rbp, qword ptr [r12 + 0xf0]
    rbp = v2247;

    // 0x180d468d1: mov rcx, rax
    rcx = v3578;

    // 0x180d468d4: sub rcx, rdi
    rcx = v3585;

    // 0x180d468eb: add rdi, r10
    rdi = v3550;

    // 0x180d468fe: add rcx, rbx
    rcx = v3635;

    // 0x180d46905: mov r11, r14
    r11 = v3481;

    // 0x180d46908: or r11, r13
    r11 = v3178;

    // 0x180d4690b: sub rbp, rdx
    rbp = t1;

    // 0x180d4690e: imul rbp, r11
    rbp = v3671;

    // 0x180d46917: mov rdx, qword ptr [rsp + 8]
    rdx = v3135;

    // 0x180d4691c: or r11, rdx
    r11 = v3664;

    // 0x180d4692e: imul rcx, r11
    rcx = v3714;

    // 0x180d46951: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180d46959: sub rcx, rdi
    rcx = t2;

    // 0x180d46966: add r9, rcx
    r9 = t3;

    // 0x180d46969: imul r9, r13
    r9 = v3762;

    // 0x180d4696d: add r9, rdi
    r9 = t4;

    // 0x180d46970: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180d46999: sub rax, r15
    rax = v3836;

    // 0x180d469c1: add r8, rax
    r8 = v3868;

    // 0x180d469c4: imul r8, r13
    r8 = v3870;

    // 0x180d469d8: mov r11, qword ptr [r12 + 0x38]
    r11 = v2050;

    // 0x180d469e7: imul rax, r11
    rax = t5;

    // 0x180d469eb: mov rdi, r14
    rdi = v3481;

    // 0x180d469fc: sub rcx, r9
    rcx = t6;

    // 0x180d46a03: mov r13, qword ptr [r12 + 0xc8]
    r13 = v2051;

    // 0x180d46a15: imul rsi, r13
    rsi = t7;

    // 0x180d46a3b: mov rbp, qword ptr [rsp]
    rbp = v3643;

    // 0x180d46a43: mov rbp, qword ptr [rsp + 0x10]
    rbp = v3722;

    // 0x180d46a48: imul rbp, qword ptr [r12 + 8]
    rbp = v2059;

    // 0x180d46a57: add rax, r11
    rax = v3900;

    // 0x180d46a5f: mov rax, qword ptr [rsp + 0x20]
    rax = v3679;

    // 0x180d46a64: add rax, qword ptr [rsp + 0x28]
    rax = t8;

    // 0x180d46a6e: add rcx, r9
    rcx = v3774;

    // 0x180d46a83: imul rax, qword ptr [rsp + 0x30]
    rax = v4049;

    // 0x180d46a96: imul rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d46aa7: add rsi, r13
    rsi = v3928;

    // 0x180d46ab2: mov rax, qword ptr [rsp + 0x40]
    rax = v3495;

    // 0x180d46abf: add rdx, r14
    rdx = v3940;

    // 0x180d46ad4: add rax, r15
    rax = v4131;

    // 0x180d46ad7: add rax, rbx
    rax = v4133;

    // 0x180d46b2d: add rax, qword ptr [rsp + 0x38]
    rax = v3782;

    // 0x180d46b35: add rax, r10
    rax = v4221;

    // 0x180d46b4d: pop rbp
    rbp = v2057;

    // 0x1803a06b8: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v3971;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v3990;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4011;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4030;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v4080;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v4099;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v4112;

    // 0x1801a2687: mov rbx, rdx
    rbx = v4297;

    // 0x1801a268a: mov rax, rcx
    rax = v4295;

    // 0x1801a26a1: mov r8, rbx
    r8 = v4463;

    // 0x1801a26a4: imul r8, rdx
    r8 = t9;

    // 0x1801a26a8: mov r13, r8
    r13 = v4473;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t10;

    // 0x1801a26af: mov rcx, r8
    rcx = v4473;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t11;

    // 0x1801a26b6: shr r13, cl
    r13 = t12;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t13;

    // 0x1801a26d0: imul r13, rdx
    r13 = t14;

    // 0x1801a26d4: xor r13, rbx
    r13 = t15;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t16;

    // 0x1801a2706: neg rax
    rax = t17;

    // 0x1801a2717: imul rax, r13
    rax = t18;

    // 0x1801a2722: neg rax
    rax = t19;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t20;

    // 0x1801a2739: mov rdx, r9
    rdx = v4586;

    // 0x1801a273c: neg rdx
    rdx = t21;

    // 0x1801a274d: imul rax, r13
    rax = t22;

    // 0x1801a275b: xor rsi, rbx
    rsi = t23;

    // 0x1801a275e: xor rsi, rax
    rsi = t24;

    // 0x1801a2761: imul r10, r13
    r10 = t25;

    // 0x1801a2774: sub rax, r10
    rax = t26;

    // 0x1801a2777: mov r8, rsi
    r8 = v4630;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef00;

    // 0x18000fb79: mov r11, rdx
    r11 = v4613;

    // 0x18000fb7c: mov r9, rcx
    r9 = v4566;

    // 0x18000fb89: mov rdx, r8
    rdx = v4662;

    // 0x18000fb8c: imul rdx, rax
    rdx = t27;

    // 0x18000fb90: mov r10, rdx
    r10 = v4720;

    // 0x18000fb93: shr r10, 0x20
    r10 = t28;

    // 0x18000fb97: mov rcx, rdx
    rcx = v4720;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t29;

    // 0x18000fb9e: shr r10, cl
    r10 = t30;

    // 0x18000fba1: xor r10, rdx
    r10 = t31;

    // 0x18000fba4: imul r10, rax
    r10 = t32;

    // 0x18000fba8: xor r10, r8
    r10 = t33;

    // 0x18000fbb5: imul rax, r10
    rax = t34;

    // 0x18000fbc3: xor rcx, rax
    rcx = t35;

    // 0x18000fbd0: imul rax, r10
    rax = t36;

    // 0x18000fbde: xor r8, rax
    r8 = t37;

    // 0x18000fbeb: imul rax, r10
    rax = t38;

    // 0x18000fbf9: xor rsi, rax
    rsi = t39;

    // 0x18000fbfc: mov r10, rcx
    r10 = v4775;

    // 0x18000fc04: mov rax, r10
    rax = v4812;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t40;
    *(uint8_t*)0x7fff001fee4e = t41;
    *(uint8_t*)0x7fff001fee4d = t42;
    *(uint8_t*)0x7fff001fee4c = t43;
    *(uint8_t*)0x7fff001fee4b = t44;
    *(uint8_t*)0x7fff001fee4a = t45;
    *(uint8_t*)0x7fff001fee49 = t46;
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
    *(uint8_t*)0x7fff001fee7f = t47;
    *(uint8_t*)0x7fff001fee7e = t48;
    *(uint8_t*)0x7fff001fee7d = t49;
    *(uint8_t*)0x7fff001fee7c = t50;
    *(uint8_t*)0x7fff001fee7b = t51;
    *(uint8_t*)0x7fff001fee7a = t52;
    *(uint8_t*)0x7fff001fee79 = t53;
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
    *(uint8_t*)0x7fff001fee27 = t54;
    *(uint8_t*)0x7fff001fee26 = t55;
    *(uint8_t*)0x7fff001fee25 = t56;
    *(uint8_t*)0x7fff001fee24 = t57;
    *(uint8_t*)0x7fff001fee23 = t58;
    *(uint8_t*)0x7fff001fee22 = t59;
    *(uint8_t*)0x7fff001fee21 = t60;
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
    *(uint8_t*)0x7fff001feebf = t61;
    *(uint8_t*)0x7fff001feebe = t62;
    *(uint8_t*)0x7fff001feebd = t63;
    *(uint8_t*)0x7fff001feebc = t64;
    *(uint8_t*)0x7fff001feebb = t65;
    *(uint8_t*)0x7fff001feeba = t66;
    *(uint8_t*)0x7fff001feeb9 = t67;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t68;
    *(uint8_t*)0x7fff001feec6 = t69;
    *(uint8_t*)0x7fff001feec5 = t70;
    *(uint8_t*)0x7fff001feec4 = t71;
    *(uint8_t*)0x7fff001feec3 = t72;
    *(uint8_t*)0x7fff001feec2 = t73;
    *(uint8_t*)0x7fff001feec1 = t74;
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
    *(uint8_t*)0x7fff001feee7 = t75;
    *(uint8_t*)0x7fff001feee6 = t76;
    *(uint8_t*)0x7fff001feee5 = t77;
    *(uint8_t*)0x7fff001feee4 = t78;
    *(uint8_t*)0x7fff001feee3 = t79;
    *(uint8_t*)0x7fff001feee2 = t80;
    *(uint8_t*)0x7fff001feee1 = t81;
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
    *(uint8_t*)0x7fff001feeff = t82;
    *(uint8_t*)0x7fff001feefe = t83;
    *(uint8_t*)0x7fff001feefd = t84;
    *(uint8_t*)0x7fff001feefc = t85;
    *(uint8_t*)0x7fff001feefb = t86;
    *(uint8_t*)0x7fff001feefa = t87;
    *(uint8_t*)0x7fff001feef9 = t88;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t89;
    *(uint8_t*)0x7fff001fef0e = t90;
    *(uint8_t*)0x7fff001fef0d = t91;
    *(uint8_t*)0x7fff001fef0c = t92;
    *(uint8_t*)0x7fff001fef0b = t93;
    *(uint8_t*)0x7fff001fef0a = t94;
    *(uint8_t*)0x7fff001fef09 = t95;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t96;
    *(uint8_t*)0x7fff001fef36 = t97;
    *(uint8_t*)0x7fff001fef35 = t98;
    *(uint8_t*)0x7fff001fef34 = t99;
    *(uint8_t*)0x7fff001fef33 = t100;
    *(uint8_t*)0x7fff001fef32 = t101;
    *(uint8_t*)0x7fff001fef31 = t102;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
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
    *(uint8_t*)0x7fff001fef7f = t110;
    *(uint8_t*)0x7fff001fef7e = t111;
    *(uint8_t*)0x7fff001fef7d = t112;
    *(uint8_t*)0x7fff001fef7c = t113;
    *(uint8_t*)0x7fff001fef7b = t114;
    *(uint8_t*)0x7fff001fef7a = t115;
    *(uint8_t*)0x7fff001fef79 = t116;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t117;
    *(uint8_t*)0x7fff001fefbe = t118;
    *(uint8_t*)0x7fff001fefbd = t119;
    *(uint8_t*)0x7fff001fefbc = t120;
    *(uint8_t*)0x7fff001fefbb = t121;
    *(uint8_t*)0x7fff001fefba = t122;
    *(uint8_t*)0x7fff001fefb9 = t123;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c290b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dbc028: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dbc039: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d46604: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d4673a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd375e08e8d18a878;

    // 0x180d46747: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3135;

    // 0x180d4675d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1efa9bb5d212dd88;

    // 0x180d46861: cmp r15, rax
    *(bytes<0>*)<sym> = 0xde91d876cfa035da;

    // 0x180d46894: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3495;

    // 0x180d468ba: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fee17 = t124;
    *(uint8_t*)0x7fff001fee16 = t125;
    *(uint8_t*)0x7fff001fee15 = t126;
    *(uint8_t*)0x7fff001fee14 = t127;
    *(uint8_t*)0x7fff001fee13 = t128;
    *(uint8_t*)0x7fff001fee12 = t129;
    *(uint8_t*)0x7fff001fee11 = t130;
    *(uint64_t*)0x7fff001fee10 = v3552;

    // 0x180d46901: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001fedef = 0x34;
    *(uint8_t*)0x7fff001fedee = 0x3f;
    *(uint8_t*)0x7fff001feded = 0xc5;
    *(uint8_t*)0x7fff001fedec = 0xf7;
    *(uint8_t*)0x7fff001fedeb = 0x65;
    *(uint8_t*)0x7fff001fedea = 0xc9;
    *(uint8_t*)0x7fff001fede9 = 0x2b;
    *(uint64_t*)0x7fff001fede8 = v3643;

    // 0x180d46912: mov qword ptr [rsp + 0x20], rbp
    *(uint8_t*)0x7fff001fee0f = t131;
    *(uint8_t*)0x7fff001fee0e = t132;
    *(uint8_t*)0x7fff001fee0d = t133;
    *(uint8_t*)0x7fff001fee0c = t134;
    *(uint8_t*)0x7fff001fee0b = t135;
    *(uint8_t*)0x7fff001fee0a = t136;
    *(uint8_t*)0x7fff001fee09 = t137;
    *(uint64_t*)0x7fff001fee08 = v3679;

    // 0x180d4691f: mov qword ptr [rsp + 0x30], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3696;

    // 0x180d4693f: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3722;

    // 0x180d46975: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x7f;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xb6;
    *(uint64_t*)0x7fff001fee20 = v3782;

    // 0x180d4697a: mov qword ptr [rsp + 0x18], r10
    *(uint8_t*)0x7fff001fee07 = 0xf6;
    *(uint8_t*)0x7fff001fee06 = 0x4;
    *(uint8_t*)0x7fff001fee05 = 0xa3;
    *(uint8_t*)0x7fff001fee04 = 0xdb;
    *(uint8_t*)0x7fff001fee03 = 0x25;
    *(uint8_t*)0x7fff001fee02 = 0xdc;
    *(uint8_t*)0x7fff001fee01 = 0x3b;
    *(uint64_t*)0x7fff001fee00 = v3550;

    // 0x180d46a3f: mov qword ptr [r12], rbp
    *(uint8_t*)0x7fff001fee47 = 0x34;
    *(uint8_t*)0x7fff001fee46 = 0x3f;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0xf7;
    *(uint8_t*)0x7fff001fee43 = 0x65;
    *(uint8_t*)0x7fff001fee42 = 0xc9;
    *(uint8_t*)0x7fff001fee41 = 0x2b;
    *(uint64_t*)0x7fff001fee40 = v3956;

    // 0x180d46a52: mov qword ptr [r12 + 8], rbp
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
    *(uint64_t*)0x7fff001fee48 = v3971;

    // 0x180d46a5a: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t145;
    *(uint8_t*)0x7fff001fee7e = t146;
    *(uint8_t*)0x7fff001fee7d = t147;
    *(uint8_t*)0x7fff001fee7c = t148;
    *(uint8_t*)0x7fff001fee7b = t149;
    *(uint8_t*)0x7fff001fee7a = t150;
    *(uint8_t*)0x7fff001fee79 = t151;
    *(uint64_t*)0x7fff001fee78 = v3990;

    // 0x180d46a69: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t152;
    *(uint8_t*)0x7fff001feebe = t153;
    *(uint8_t*)0x7fff001feebd = t154;
    *(uint8_t*)0x7fff001feebc = t155;
    *(uint8_t*)0x7fff001feebb = t156;
    *(uint8_t*)0x7fff001feeba = t157;
    *(uint8_t*)0x7fff001feeb9 = t158;
    *(uint64_t*)0x7fff001feeb8 = v4011;

    // 0x180d46a71: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t159;
    *(uint8_t*)0x7fff001feec6 = t160;
    *(uint8_t*)0x7fff001feec5 = t161;
    *(uint8_t*)0x7fff001feec4 = t162;
    *(uint8_t*)0x7fff001feec3 = t163;
    *(uint8_t*)0x7fff001feec2 = t164;
    *(uint8_t*)0x7fff001feec1 = t165;
    *(uint64_t*)0x7fff001feec0 = v4030;

    // 0x180d46a9f: mov qword ptr [r12 + 0xc0], rcx
    *(uint64_t*)0x7fff001fef00 = v4065;

    // 0x180d46aaa: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t166;
    *(uint8_t*)0x7fff001fef0e = t167;
    *(uint8_t*)0x7fff001fef0d = t168;
    *(uint8_t*)0x7fff001fef0c = t169;
    *(uint8_t*)0x7fff001fef0b = t170;
    *(uint8_t*)0x7fff001fef0a = t171;
    *(uint8_t*)0x7fff001fef09 = t172;
    *(uint64_t*)0x7fff001fef08 = v4080;

    // 0x180d46ab7: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v4099;

    // 0x180d46ac2: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v4112;

    // 0x180d46ada: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4141;

    // 0x180d46aec: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v4160;

    // 0x180d46afe: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v4173;

    // 0x180d46b15: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v4188;

    // 0x1803a06bb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1803a06c0;

    // 0x1803a06c8: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1803a06cd;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t173;
    *(uint8_t*)0x7fff001feff6 = t174;
    *(uint8_t*)0x7fff001feff5 = t175;
    *(uint8_t*)0x7fff001feff4 = t176;
    *(uint8_t*)0x7fff001feff3 = t177;
    *(uint8_t*)0x7fff001feff2 = t178;
    *(uint8_t*)0x7fff001feff1 = t179;
    *(uint64_t*)0x7fff001feff0 = v4303;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t180;
    *(uint8_t*)0x7fff001fefee = t181;
    *(uint8_t*)0x7fff001fefed = t182;
    *(uint8_t*)0x7fff001fefec = t183;
    *(uint8_t*)0x7fff001fefeb = t184;
    *(uint8_t*)0x7fff001fefea = t185;
    *(uint8_t*)0x7fff001fefe9 = t186;
    *(uint64_t*)0x7fff001fefe8 = v4307;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t187;
    *(uint8_t*)0x7fff001fefe6 = t188;
    *(uint8_t*)0x7fff001fefe5 = t189;
    *(uint8_t*)0x7fff001fefe4 = t190;
    *(uint8_t*)0x7fff001fefe3 = t191;
    *(uint8_t*)0x7fff001fefe2 = t192;
    *(uint8_t*)0x7fff001fefe1 = t193;
    *(uint64_t*)0x7fff001fefe0 = v4327;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v4317;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t194;
    *(uint8_t*)0x7fff001fefd6 = t195;
    *(uint8_t*)0x7fff001fefd5 = t196;
    *(uint8_t*)0x7fff001fefd4 = t197;
    *(uint8_t*)0x7fff001fefd3 = t198;
    *(uint8_t*)0x7fff001fefd2 = t199;
    *(uint8_t*)0x7fff001fefd1 = t200;
    *(uint64_t*)0x7fff001fefd0 = v4323;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t201;
    *(uint8_t*)0x7fff001fefce = t202;
    *(uint8_t*)0x7fff001fefcd = t203;
    *(uint8_t*)0x7fff001fefcc = t204;
    *(uint8_t*)0x7fff001fefcb = t205;
    *(uint8_t*)0x7fff001fefca = t206;
    *(uint8_t*)0x7fff001fefc9 = t207;
    *(uint64_t*)0x7fff001fefc8 = v4281;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t208;
    *(uint8_t*)0x7fff001fefc6 = t209;
    *(uint8_t*)0x7fff001fefc5 = t210;
    *(uint8_t*)0x7fff001fefc4 = t211;
    *(uint8_t*)0x7fff001fefc3 = t212;
    *(uint8_t*)0x7fff001fefc2 = t213;
    *(uint8_t*)0x7fff001fefc1 = t214;
    *(uint64_t*)0x7fff001fefc0 = v4337;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t215;
    *(uint8_t*)0x7fff001fefbe = t216;
    *(uint8_t*)0x7fff001fefbd = t217;
    *(uint8_t*)0x7fff001fefbc = t218;
    *(uint8_t*)0x7fff001fefbb = t219;
    *(uint8_t*)0x7fff001fefba = t220;
    *(uint8_t*)0x7fff001fefb9 = t221;
    *(uint64_t*)0x7fff001fefb8 = v4315;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
    *(uint64_t*)0x7fff001fefb0 = v4465;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t229;
    *(uint8_t*)0x7fff001fef5e = t230;
    *(uint8_t*)0x7fff001fef5d = t231;
    *(uint8_t*)0x7fff001fef5c = t232;
    *(uint8_t*)0x7fff001fef5b = t233;
    *(uint8_t*)0x7fff001fef5a = t234;
    *(uint8_t*)0x7fff001fef59 = t235;
    *(uint64_t*)0x7fff001fef58 = v4586;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t236;
    *(uint8_t*)0x7fff001fefa6 = t237;
    *(uint8_t*)0x7fff001fefa5 = t238;
    *(uint8_t*)0x7fff001fefa4 = t239;
    *(uint8_t*)0x7fff001fefa3 = t240;
    *(uint8_t*)0x7fff001fefa2 = t241;
    *(uint8_t*)0x7fff001fefa1 = t242;
    *(uint64_t*)0x7fff001fefa0 = v4637;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef17 = t243;
    *(uint8_t*)0x7fff001fef16 = t244;
    *(uint8_t*)0x7fff001fef15 = t245;
    *(uint8_t*)0x7fff001fef14 = t246;
    *(uint8_t*)0x7fff001fef13 = t247;
    *(uint8_t*)0x7fff001fef12 = t248;
    *(uint8_t*)0x7fff001fef11 = t249;
    *(uint64_t*)0x7fff001fef10 = v4630;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef0f = t201;
    *(uint8_t*)0x7fff001fef0e = t202;
    *(uint8_t*)0x7fff001fef0d = t203;
    *(uint8_t*)0x7fff001fef0c = t204;
    *(uint8_t*)0x7fff001fef0b = t205;
    *(uint8_t*)0x7fff001fef0a = t206;
    *(uint8_t*)0x7fff001fef09 = t207;
    *(uint64_t*)0x7fff001fef08 = v4281;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef07 = t250;
    *(uint8_t*)0x7fff001fef06 = t251;
    *(uint8_t*)0x7fff001fef05 = t252;
    *(uint8_t*)0x7fff001fef04 = t253;
    *(uint8_t*)0x7fff001fef03 = t254;
    *(uint8_t*)0x7fff001fef02 = t255;
    *(uint8_t*)0x7fff001fef01 = t256;
    *(uint64_t*)0x7fff001fef00 = v4463;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t257;
```
