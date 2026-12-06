# Devirtualized pseudocode — chain bdll_1803c2f77

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c2f77` |
| seed | `0x3b38811868eab3f1` |
| insns_emulated | `820` |
| expected_insns | `4561` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803ef657)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ef657` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 724 |
| raw mem_writes | 955 |
| stmts after lifting | 1679 |
| constant-only writes before fold | 1149 |
| constant-only writes after fold  | 1149 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 568 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x17fffb669
   rcx = 0x1803ef646
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x17fffb669
   rsp = 0x7fff001fee38
   rip = 0x1803ef657
```

## CSE common sub-expressions

```
    t1 = (v4398 ^ v4396)
    t2 = (v4400 * v4396)
    t3 = (v4411 >> 0x3c)
    t4 = (v4437 >> 0x32)
    t5 = zext<?>(v4448)
    t6 = (v4441 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
    t7 = (v4451 ^ v4407)
    t8 = (v4458 * v4396)
    t9 = (v4471 ^ v4469)
   t10 = (v4473 * v4469)
   t11 = (v4484 >> 0x3c)
   t12 = (v4493 >> 0x32)
   t13 = zext<?>(v4504)
   t14 = (v4497 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t15 = (v4507 ^ v4480)
   t16 = (v4514 * v4469)
   t17 = (v4521 ^ v4465)
   t18 = concat(0x0, ((v4623 == 1) ? 0x1 : 0x0))
   t19 = (v4640 ^ v4638)
   t20 = (v4642 * v4638)
   t21 = (v4653 >> 0x3c)
   t22 = (v4662 >> 0x32)
   t23 = zext<?>(v4673)
   t24 = (v4666 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t25 = (v4676 ^ v4649)
   t26 = (v4683 * v4638)
   t27 = (v4690 ^ v4465)
   t28 = concat(0x736992e492ba4e, ((v4709 == 1) ? 0x1 : 0x0))
   t29 = (v4719 ^ v4717)
   t30 = (v4721 * v4717)
   t31 = (v4732 >> 0x3c)
   t32 = (v4741 >> 0x32)
   t33 = zext<?>(v4752)
   t34 = (v4745 >> (zext<64>(extract<7:0>(v4734)) & 0x3f))
   t35 = (v4755 ^ v4728)
   t36 = (v4762 * v4717)
   t37 = zext<?>(v4773)
   t38 = concat(extract<63:8>(v4774), (((v4623 == 1) ? 0x1 : 0x0) & ((v4709 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v4774), 0x0)
   t40 = (v4769 ^ v4465)
   t41 = concat(0x0, ((v4812 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4816)
   t43 = (v4394 ^ v4826)
   t44 = (v4828 * v4826)
   t45 = (v4839 >> 0x3c)
   t46 = (v4848 >> 0x32)
   t47 = zext<?>(v4859)
   t48 = (v4852 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t49 = (v4862 ^ v4835)
   t50 = (v4869 * v4826)
   t51 = (v4876 ^ v4465)
   t52 = (v4932 + v4924)
   t53 = (v5136 - v5119)
   t54 = concat(extract<63:8>(v5121), 0xc0)
   t55 = concat(extract<63:8>(v5121), 0xc1)
   t56 = (v5214 + v5119)
   t57 = (v5230 - v5237)
   t58 = (v5247 + v5239)
   t59 = (v5266 - v5237)
   t60 = (v5268 + v5259)
   t61 = (v5303 + v5295)
   t62 = -(v5557)
   t63 = (v5687 ^ v5561)
   t64 = (v5695 - v5557)
   t65 = (v5782 ^ v5561)
   t66 = (v5559 - v5790)
   t67 = (v5805 + v5790)
   t68 = zext<?>(v5868)
   t69 = concat(extract<63:8>(v5869), (((v4812 == 1) ? 0x1 : 0x0) & ((v4709 == 1) ? 0x1 : 0x0)))
   t70 = concat(extract<63:8>(v5869), 0x0)
   t71 = concat(extract<63:8>(v5591), 0xc0)
   t72 = concat(extract<63:8>(v5591), 0xc1)
   t73 = (v6266 + v4880)
   t74 = (v6268 + v6282)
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
  t159 = extract<31:0>(v4413)
  t160 = extract<31:0>(v4486)
  t161 = (v4601 - v4608)
  t162 = extract<31:0>(v4655)
  t163 = (v4694 - v4701)
  t164 = ((v4709 == 1) ? 0x1 : 0x0)
  t165 = extract<31:0>(v4734)
  t166 = extract<31:0>(v4625)
  t167 = (v4790 - v4797)
  t168 = extract<31:0>(v4814)
  t169 = ((v4812 == 1) ? 0x1 : 0x0)
  t170 = extract<31:0>(v4841)
  t171 = extract<63:56>(v4880)
  t172 = extract<55:48>(v4880)
  t173 = extract<47:40>(v4880)
  t174 = extract<39:32>(v4880)
  t175 = extract<31:24>(v4880)
  t176 = extract<23:16>(v4880)
  t177 = extract<15:8>(v4880)
  t178 = extract<63:56>(v5121)
  t179 = extract<55:48>(v5121)
  t180 = extract<47:40>(v5121)
  t181 = extract<39:32>(v5121)
  t182 = extract<31:24>(v5121)
  t183 = extract<23:16>(v5121)
  t184 = extract<15:8>(v5121)
  t185 = extract<63:56>(v5591)
  t186 = extract<55:48>(v5591)
  t187 = extract<47:40>(v5591)
  t188 = extract<39:32>(v5591)
  t189 = extract<31:24>(v5591)
  t190 = extract<23:16>(v5591)
  t191 = extract<15:8>(v5591)
  t192 = extract<63:56>(v5218)
  t193 = extract<55:48>(v5218)
  t194 = extract<47:40>(v5218)
  t195 = extract<39:32>(v5218)
  t196 = extract<31:24>(v5218)
  t197 = extract<23:16>(v5218)
  t198 = extract<15:8>(v5218)
  t199 = extract<63:56>(v5345)
  t200 = extract<55:48>(v5345)
  t201 = extract<47:40>(v5345)
  t202 = extract<39:32>(v5345)
  t203 = extract<31:24>(v5345)
  t204 = extract<23:16>(v5345)
  t205 = extract<15:8>(v5345)
  t206 = extract<63:56>(v5752)
  t207 = extract<55:48>(v5752)
  t208 = extract<47:40>(v5752)
  t209 = extract<39:32>(v5752)
  t210 = extract<31:24>(v5752)
  t211 = extract<23:16>(v5752)
  t212 = extract<15:8>(v5752)
  t213 = extract<63:56>(v5809)
  t214 = extract<55:48>(v5809)
  t215 = extract<47:40>(v5809)
  t216 = extract<39:32>(v5809)
  t217 = extract<31:24>(v5809)
  t218 = extract<23:16>(v5809)
  t219 = extract<15:8>(v5809)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181699d49: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18081245f: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180812467: mov r12, qword ptr [r12 + 0x1a8]
    r12 = v2752;

    // 0x180812479: mov r8, r15
    r8 = v2822;

    // 0x18081247c: xor r8, rsi
    r8 = v2826;

    // 0x180812483: mov rdx, r8
    rdx = v2837;

    // 0x180812491: mov rdi, r8
    rdi = v2837;

    // 0x1808124a8: mov r10, r15
    r10 = v2822;

    // 0x1808124ab: xor r10, r9
    r10 = v2887;

    // 0x1808124b2: mov rdx, r10
    rdx = v2898;

    // 0x1808124b9: mov r11, r10
    r11 = v2898;

    // 0x1808124e9: mov r9, r15
    r9 = v2822;

    // 0x1808124ec: xor r9, r8
    r9 = v2971;

    // 0x1808124f3: mov rdx, r9
    rdx = v2982;

    // 0x1808124fa: mov r10, r9
    r10 = v2982;

    // 0x180812504: shr r10, cl
    r10 = v2999;

    // 0x180812542: mov r10, r15
    r10 = v2822;

    // 0x180812545: xor r10, r9
    r10 = v3072;

    // 0x18081254c: mov rdx, r10
    rdx = v3083;

    // 0x180812553: mov r11, r10
    r11 = v3083;

    // 0x180812593: mov r9, r15
    r9 = v2822;

    // 0x180812596: xor r9, r8
    r9 = v3179;

    // 0x18081259d: mov rdx, r9
    rdx = v3190;

    // 0x1808125a4: mov r10, r9
    r10 = v3190;

    // 0x180812617: mov r10, r15
    r10 = v2822;

    // 0x18081261a: xor r10, r9
    r10 = v3330;

    // 0x180812621: mov rdx, r10
    rdx = v3341;

    // 0x18081262f: mov r8, r10
    r8 = v3341;

    // 0x180812646: mov r14, r15
    r14 = v2822;

    // 0x180812649: xor r14, rbx
    r14 = v3391;

    // 0x180812650: mov rdx, r14
    rdx = v3402;

    // 0x180812657: mov r11, r14
    r11 = v3402;

    // 0x18081267f: mov r10, r15
    r10 = v2822;

    // 0x180812682: xor r10, r9
    r10 = v3464;

    // 0x180812689: mov rdx, r10
    rdx = v3475;

    // 0x180812690: mov rbx, r10
    rbx = v3475;

    // 0x1808126aa: mov r11, rcx
    r11 = v3510;

    // 0x1808126d9: mov r13, rcx
    r13 = v3570;

    // 0x1808126ed: sub r9, rsi
    r9 = v3599;

    // 0x1808126f4: mov rcx, r11
    rcx = v3517;

    // 0x180812707: mov r11, r15
    r11 = v2822;

    // 0x18081270a: xor r11, r10
    r11 = v3624;

    // 0x180812711: mov rdx, r11
    rdx = v3635;

    // 0x180812718: mov r14, r11
    r14 = v3635;

    // 0x180812752: mov rbx, rdx
    rbx = v3719;

    // 0x180812764: mov r10, r15
    r10 = v2822;

    // 0x180812767: xor r10, rdi
    r10 = v3739;

    // 0x18081276e: mov rdx, r10
    rdx = v3750;

    // 0x180812775: mov r11, r10
    r11 = v3750;

    // 0x18081278c: add r9, rsi
    r9 = v3293;

    // 0x18081278f: sub r11, r9
    r11 = v3794;

    // 0x1808127a3: mov rcx, rax
    rcx = v3827;

    // 0x1808127b9: add rcx, r9
    rcx = v3801;

    // 0x1808127bc: mov rbx, rcx
    rbx = v3852;

    // 0x1808127c9: mov r9, r15
    r9 = v2822;

    // 0x1808127cc: xor r9, rdi
    r9 = v3862;

    // 0x1808127d3: mov rdx, r9
    rdx = v3873;

    // 0x1808127e1: mov r8, r9
    r8 = v3873;

    // 0x1808127fb: mov r11, r15
    r11 = v2822;

    // 0x1808127fe: xor r11, r10
    r11 = v3930;

    // 0x180812805: mov rdx, r11
    rdx = v3941;

    // 0x18081280c: mov r9, r11
    r9 = v3941;

    // 0x180812831: mov r10, r15
    r10 = v2822;

    // 0x180812834: xor r10, rdi
    r10 = v3996;

    // 0x18081283b: mov rdx, r10
    rdx = v4007;

    // 0x180812842: mov r11, r10
    r11 = v4007;

    // 0x180812873: mov rdi, r13
    rdi = v3579;

    // 0x180812887: mov r11, rbx
    r11 = v3860;

    // 0x18081288a: sub r9, rbx
    r9 = v4096;

    // 0x180812891: mov r14, r9
    r14 = v4108;

    // 0x1808128ac: mov r9, r15
    r9 = v2822;

    // 0x1808128af: xor r9, rdi
    r9 = v4123;

    // 0x1808128b6: mov rdx, r9
    rdx = v4145;

    // 0x1808128bd: mov r10, r9
    r10 = v4145;

    // 0x1808128f2: mov r10, rdx
    r10 = v4219;

    // 0x180812904: xor r15, rsi
    r15 = v4239;

    // 0x18081290b: mov rdx, r15
    rdx = v4248;

    // 0x180812912: mov r9, r15
    r9 = v4248;

    // 0x180812931: mov rax, r9
    rax = v4292;

    // 0x180812934: sub rax, r11
    rax = v4310;

    // 0x180812937: mov r8, r11
    r8 = v4098;

    // 0x180812944: sub rax, r14
    rax = v4312;

    // 0x18081297a: mov rax, qword ptr [rsp + 0x68]
    rax = v2673;

    // 0x18081297f: mov r10, qword ptr [rax + 0xb8]
    r10 = v2054;

    // 0x180812990: mov rdi, r10
    rdi = v4394;

    // 0x180812993: xor rdi, rsi
    rdi = t1;

    // 0x180812996: imul rdi, rsi
    rdi = t2;

    // 0x18081299a: mov rdx, rdi
    rdx = v4407;

    // 0x18081299d: shr rdx, 0x3c
    rdx = t3;

    // 0x1808129a8: mov r9, rdi
    r9 = v4407;

    // 0x1808129ad: shr r9, cl
    r9 = t4;

    // 0x1808129b0: mov ecx, edx
    rcx = t5;

    // 0x1808129b2: shr r9, cl
    r9 = t6;

    // 0x1808129b5: xor r9, rdi
    r9 = t7;

    // 0x1808129b8: imul r9, rsi
    r9 = t8;

    // 0x1808129c6: mov rdi, r10
    rdi = v4394;

    // 0x1808129c9: xor rdi, rsi
    rdi = t9;

    // 0x1808129cc: imul rdi, rsi
    rdi = t10;

    // 0x1808129d0: mov rdx, rdi
    rdx = v4480;

    // 0x1808129d3: shr rdx, 0x3c
    rdx = t11;

    // 0x1808129d7: mov r15, rdi
    r15 = v4480;

    // 0x1808129dc: shr r15, cl
    r15 = t12;

    // 0x1808129df: mov ecx, edx
    rcx = t13;

    // 0x1808129e1: shr r15, cl
    r15 = t14;

    // 0x1808129e4: xor r15, rdi
    r15 = t15;

    // 0x1808129e7: imul r15, rsi
    r15 = t16;

    // 0x180812a0a: add r11, r8
    r11 = v4320;

    // 0x180812a17: sub rbx, r11
    rbx = v4574;

    // 0x180812a29: xor r15, r9
    r15 = t17;

    // 0x180812a3c: sete r14b
    r14 = t18;

    // 0x180812a52: mov rdi, r10
    rdi = v4394;

    // 0x180812a55: xor rdi, rsi
    rdi = t19;

    // 0x180812a58: imul rdi, rsi
    rdi = t20;

    // 0x180812a5c: mov rdx, rdi
    rdx = v4649;

    // 0x180812a5f: shr rdx, 0x3c
    rdx = t21;

    // 0x180812a63: mov r15, rdi
    r15 = v4649;

    // 0x180812a68: shr r15, cl
    r15 = t22;

    // 0x180812a6b: mov ecx, edx
    rcx = t23;

    // 0x180812a6d: shr r15, cl
    r15 = t24;

    // 0x180812a70: xor r15, rdi
    r15 = t25;

    // 0x180812a73: imul r15, rsi
    r15 = t26;

    // 0x180812a77: xor r15, r9
    r15 = t27;

    // 0x180812a87: sete sil
    rsi = t28;

    // 0x180812a9a: mov r15, r10
    r15 = v4394;

    // 0x180812a9d: xor r15, r8
    r15 = t29;

    // 0x180812aa0: imul r15, r8
    r15 = t30;

    // 0x180812aa4: mov rdx, r15
    rdx = v4728;

    // 0x180812aa7: shr rdx, 0x3c
    rdx = t31;

    // 0x180812aab: mov rdi, r15
    rdi = v4728;

    // 0x180812ab0: shr rdi, cl
    rdi = t32;

    // 0x180812ab3: mov ecx, edx
    rcx = t33;

    // 0x180812ab5: shr rdi, cl
    rdi = t34;

    // 0x180812ab8: xor rdi, r15
    rdi = t35;

    // 0x180812abb: imul rdi, r8
    rdi = t36;

    // 0x180812abf: mov r15d, r14d
    r15 = t37;

    // 0x180812ac2: and r15b, sil
    r15 = t38;

    // 0x180812ac5: and r15b, r12b
    r15 = t39;

    // 0x180812ac8: xor rdi, r9
    rdi = t40;

    // 0x180812ada: sete dl
    rdx = t41;

    // 0x180812add: mov r8d, edx
    r8 = t42;

    // 0x180812aee: xor r10, rsi
    r10 = t43;

    // 0x180812af1: imul r10, rsi
    r10 = t44;

    // 0x180812af5: mov rdx, r10
    rdx = v4835;

    // 0x180812af8: shr rdx, 0x3c
    rdx = t45;

    // 0x180812afc: mov rdi, r10
    rdi = v4835;

    // 0x180812b01: shr rdi, cl
    rdi = t46;

    // 0x180812b04: mov ecx, edx
    rcx = t47;

    // 0x180812b06: shr rdi, cl
    rdi = t48;

    // 0x180812b09: xor rdi, r10
    rdi = t49;

    // 0x180812b0c: imul rdi, rsi
    rdi = t50;

    // 0x180812b10: xor rdi, r9
    rdi = t51;

    // 0x180812b1b: mov rax, rdi
    rax = v4880;

    // 0x180812b1e: sub rax, qword ptr [rsp + 0x10]
    rax = v4898;

    // 0x180812b23: sub rax, qword ptr [rsp + 8]
    rax = v4900;

    // 0x180812b28: sub rax, r13
    rax = v4908;

    // 0x180812b2b: sub rax, rbx
    rax = v4916;

    // 0x180812b38: add rcx, rax
    rcx = t52;

    // 0x180812b3b: mov r12, qword ptr [rsp + 0x68]
    r12 = v2673;

    // 0x180812b40: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180812b4c: add r11, rax
    r11 = v4944;

    // 0x180812b4f: add r11, rbx
    r11 = v4957;

    // 0x180812b6f: add rax, rcx
    rax = v4975;

    // 0x180812b77: or r11, rbp
    r11 = v4584;

    // 0x180812b7a: mov rdi, qword ptr [rsp + 0x60]
    rdi = v3581;

    // 0x180812b7f: mov rax, rdi
    rax = v5033;

    // 0x180812b82: mov r9, qword ptr [rsp + 0x50]
    r9 = v4078;

    // 0x180812b87: or rax, r9
    rax = v5037;

    // 0x180812b8a: or rax, qword ptr [rsp + 0x70]
    rax = v3258;

    // 0x180812b97: or rax, qword ptr [rsp + 0x78]
    rax = v5053;

    // 0x180812b9c: mov rbp, qword ptr [rsp + 0x58]
    rbp = v3719;

    // 0x180812ba1: or rax, rbp
    rax = v5060;

    // 0x180812ba4: or rax, r11
    rax = v5069;

    // 0x180812ba7: mov r8, qword ptr [rsp + 0x48]
    r8 = v4219;

    // 0x180812bac: or rax, r8
    rax = v5076;

    // 0x180812bb9: imul rcx, rax
    rcx = v5092;

    // 0x180812bca: mov rcx, rax
    rcx = v5100;

    // 0x180812bcd: mov rdx, qword ptr [rsp + 0x18]
    rdx = v3695;

    // 0x180812bd7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180812bdc: imul rcx, rax
    rcx = v5119;

    // 0x180812be5: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x180812bea: sub r10, rax
    r10 = t53;

    // 0x180812bed: mov cl, byte ptr [rsp + 4]
    rcx = t54;

    // 0x180812bf5: or cl, bl
    rcx = t55;

    // 0x180812c03: or r11, r8
    r11 = v5083;

    // 0x180812c09: or rcx, r9
    rcx = v5187;

    // 0x180812c0c: or rcx, r11
    rcx = v5189;

    // 0x180812c14: imul r10, rcx
    r10 = v5138;

    // 0x180812c18: add r10, rax
    r10 = t56;

    // 0x180812c25: mov rsi, qword ptr [rsp + 0x40]
    rsi = v2824;

    // 0x180812c2d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180812c32: sub rax, rcx
    rax = t57;

    // 0x180812c3f: add rdx, rax
    rdx = t58;

    // 0x180812c4f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180812c57: sub rsi, rcx
    rsi = t59;

    // 0x180812c5a: add rsi, rax
    rsi = t60;

    // 0x180812c5d: or rbp, rdi
    rbp = v5033;

    // 0x180812c64: sub rsi, rdx
    rsi = v5276;

    // 0x180812c71: add r8, rsi
    r8 = t61;

    // 0x180812c78: add r8, rdx
    r8 = v5291;

    // 0x180812c7b: add rcx, r8
    rcx = v5237;

    // 0x180812c85: add r8, rcx
    r8 = v5325;

    // 0x180812c8e: mov r9, qword ptr [rsp + 0x98]
    r9 = v2822;

    // 0x180812caa: mov r15, r9
    r15 = v5355;

    // 0x180812cdb: or rsi, rbx
    rsi = v5463;

    // 0x180812d03: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180812d0d: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180812d15: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180812d1d: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180812d3a: mov rbx, qword ptr [rsp + 8]
    rbx = v5007;

    // 0x180812d43: mov rbx, qword ptr [rsp + 0x20]
    rbx = v5121;

    // 0x180812d73: sub r8, rdx
    r8 = t62;

    // 0x180812d76: add r8, rax
    r8 = v5654;

    // 0x180812d87: mov r9, qword ptr [rsp + 0x40]
    r9 = v2824;

    // 0x180812d9c: xor rsi, rdi
    rsi = t63;

    // 0x180812d9f: sub rsi, rdx
    rsi = t64;

    // 0x180812da2: sub rsi, r8
    rsi = v5702;

    // 0x180812da5: mov r15, qword ptr [rsp + 0x50]
    r15 = v4078;

    // 0x180812dae: add rsi, r8
    rsi = v5670;

    // 0x180812db1: add rdx, rsi
    rdx = v5557;

    // 0x180812dbb: add rsi, rdx
    rsi = v5732;

    // 0x180812de0: xor rdx, rdi
    rdx = t65;

    // 0x180812de3: sub rcx, rdx
    rcx = t66;

    // 0x180812de6: imul rcx, qword ptr [rsp + 0x28]
    rcx = v5797;

    // 0x180812dec: add rcx, rdx
    rcx = t67;

    // 0x180812e0f: or rcx, r8
    rcx = v5839;

    // 0x180812e15: mov r9, qword ptr [rsp + 0x18]
    r9 = v5563;

    // 0x180812e1a: mov rdx, r9
    rdx = v5856;

    // 0x180812e20: mov esi, dword ptr [rsp + 0x3c]
    rsi = t68;

    // 0x180812e24: and sil, byte ptr [rsp + 5]
    rsi = t69;

    // 0x180812e29: and sil, byte ptr [rsp + 6]
    rsi = t70;

    // 0x180812e32: mov rdi, qword ptr [rsp + 0xa0]
    rdi = v4625;

    // 0x180812e3c: mov bl, byte ptr [rsp + 4]
    rbx = t71;

    // 0x180812e40: or bl, byte ptr [rsp + 7]
    rbx = t72;

    // 0x180812e4a: or rdi, rsi
    rdi = v5907;

    // 0x180812e4d: imul rdx, rdi
    rdx = v5860;

    // 0x180812e51: imul rdi, r14
    rdi = v5848;

    // 0x180812e8f: sub rsi, rdx
    rsi = v5979;

    // 0x180812e92: mov r9, qword ptr [rsp + 0xb8]
    r9 = v3275;

    // 0x180812e9e: add rdx, rsi
    rdx = v5991;

    // 0x180812ea1: mov rbx, qword ptr [rsp + 0x88]
    rbx = v4944;

    // 0x180812ea9: mov rdi, rbx
    rdi = v6003;

    // 0x180812eac: sub rdi, rdx
    rdi = v6005;

    // 0x180812eb2: mov r14, qword ptr [rsp + 0x48]
    r14 = v4219;

    // 0x180812ebb: sub rax, rdx
    rax = v5837;

    // 0x180812ebe: add rdx, rcx
    rdx = v6025;

    // 0x180812ec1: add rsi, rcx
    rsi = v6025;

    // 0x180812ec4: sub rax, rcx
    rax = v6029;

    // 0x180812eca: mov r10, qword ptr [rsp + 0x90]
    r10 = v4584;

    // 0x180812ed6: add rdx, rsi
    rdx = v6071;

    // 0x180812ed9: sub rax, rsi
    rax = v6053;

    // 0x180812edc: mov r11, qword ptr [rsp + 0x10]
    r11 = v4985;

    // 0x180812ee5: add rax, rdx
    rax = v6075;

    // 0x180812ef0: mov rsi, qword ptr [rsp + 0x80]
    rsi = v3059;

    // 0x180812efd: mov rax, qword ptr [rsp + 0x70]
    rax = v3258;

    // 0x180812f02: or rax, r10
    rax = v6125;

    // 0x180812f12: mov rcx, rsi
    rcx = v6134;

    // 0x180812f15: imul rcx, rax
    rcx = v6141;

    // 0x180812f23: imul rsi, rdx
    rsi = v6149;

    // 0x180812f39: add rcx, rsi
    rcx = v6179;

    // 0x180812f44: mov rcx, qword ptr [rsp + 0xc0]
    rcx = v2953;

    // 0x180812f4c: mov r13, qword ptr [rsp + 0x30]
    r13 = v5544;

    // 0x180812f72: lea rdx, [rax + r13]
    rdx = v6204;

    // 0x180812f79: mov rsi, rdx
    rsi = v6240;

    // 0x180812f8c: add rsi, qword ptr [rsp + 0xa8]
    rsi = t73;

    // 0x180812f9c: sub rdx, rcx
    rdx = v6240;

    // 0x180812f9f: add rsi, rdx
    rsi = t74;

    // 0x180812fac: add rax, rdi
    rax = v6276;

    // 0x180812fb2: add rax, rcx
    rax = v6308;

    // 0x180812fb9: add rax, rsi
    rax = v6316;

    // 0x180813008: add rcx, rdx
    rcx = v6391;

    // 0x180813011: sub rdx, rcx
    rdx = v6387;

    // 0x18081301e: add rsi, rdx
    rsi = v6413;

    // 0x180813021: imul rsi, qword ptr [rsp + 0x58]
    rsi = 0x0;

    // 0x180813027: sub rdx, rsi
    rdx = v6405;

    // 0x180813034: add rdi, rdx
    rdi = v6435;

    // 0x180813037: imul rdi, r15
    rdi = 0x0;

    // 0x18081303b: sub rdx, rdi
    rdx = v6427;

    // 0x180813048: add r8, rdx
    r8 = v6457;

    // 0x18081304b: imul r8, r14
    r8 = 0x0;

    // 0x18081304f: sub rdx, r8
    rdx = v6449;

    // 0x18081305c: add r9, rdx
    r9 = v6479;

    // 0x18081305f: imul r9, r10
    r9 = 0x0;

    // 0x180813063: sub rdx, r9
    rdx = v6471;

    // 0x180813070: add r10, rdx
    r10 = v6501;

    // 0x180813073: imul r10, r11
    r10 = 0x0;

    // 0x180813077: add rax, r13
    rax = v6204;

    // 0x18081307a: add rax, rcx
    rax = v6515;

    // 0x18081307d: add rax, rsi
    rax = v6523;

    // 0x180813080: add rax, rdi
    rax = v6531;

    // 0x180813083: add rax, r8
    rax = v6539;

    // 0x180813086: add rax, r9
    rax = v6547;

    // 0x180813089: add rax, r10
    rax = v6555;

    // 0x180813099: add rcx, qword ptr [rsp + 8]
    rcx = 0x1803ef646;

    // 0x1808130a5: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803ef646: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v6328;

    // 0x1803ef64e: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = 0x0;

    // 0x1803c2f7f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c2f84;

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

    // 0x1803c2f8e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181699d5a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181699d65: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x8339a957ebb0eda10a087eba049291c;

    // 0x181699d7b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180812452: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18081245a: mov qword ptr [rsp + 0x68], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1808124d7: mov qword ptr [rsp + 0xc0], r11
    *(uint8_t*)0x7fff001fee2f = 0xf8;
    *(uint8_t*)0x7fff001fee2e = 0x15;
    *(uint8_t*)0x7fff001fee2d = 0x28;
    *(uint8_t*)0x7fff001fee2c = 0xf7;
    *(uint8_t*)0x7fff001fee2b = 0xe7;
    *(uint8_t*)0x7fff001fee2a = 0x9;
    *(uint8_t*)0x7fff001fee29 = 0xa3;
    *(uint64_t*)0x7fff001fee28 = v2953;

    // 0x180812530: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3059;

    // 0x18081257c: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3150;

    // 0x1808125c7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x37939cca11b444a3;

    // 0x1808125cd: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3258;

    // 0x1808125dc: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3275;

    // 0x1808125f2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe5c84c39891a0937;

    // 0x180812606: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe5c84c39891a0938;

    // 0x1808126ad: mov qword ptr [rsp + 0x28], rcx
    *(uint64_t*)0x7fff001fed90 = v3510;

    // 0x1808126c9: mov qword ptr [rsp + 0x20], r10
    *(uint64_t*)0x7fff001fed88 = v3550;

    // 0x1808126de: mov qword ptr [rsp + 0x60], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3581;

    // 0x18081273f: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001fed80 = v3695;

    // 0x180812755: mov qword ptr [rsp + 0x58], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3719;

    // 0x1808127b2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbdb21eb2038a8894;

    // 0x180812878: mov qword ptr [rsp + 0x50], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4078;

    // 0x1808128a4: mov qword ptr [rsp + 0x98], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x1808128e1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5b649365b2dd362;

    // 0x1808128f5: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4219;

    // 0x180812929: mov qword ptr [rsp + 0xb0], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0xd1;
    *(uint8_t*)0x7fff001fee1d = 0x51;
    *(uint8_t*)0x7fff001fee1c = 0x3a;
    *(uint8_t*)0x7fff001fee1b = 0xf9;
    *(uint8_t*)0x7fff001fee1a = 0x73;
    *(uint8_t*)0x7fff001fee19 = 0xbf;
    *(uint64_t*)0x7fff001fee18 = v4292;

    // 0x18081293a: mov qword ptr [rsp + 0x10], r11
    *(uint64_t*)0x7fff001fed78 = v4098;

    // 0x18081293f: mov qword ptr [rsp + 8], r14
    *(uint64_t*)0x7fff001fed70 = v4112;

    // 0x180812962: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4957ed8d70d5ee8f;

    // 0x180812965: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed6f = 0x1;

    // 0x180812974: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4957ed8d70d5ee90;

    // 0x1808129b0: mov ecx, edx
    *(bytes<0>*)<sym> = t159;

    // 0x1808129df: mov ecx, edx
    *(bytes<0>*)<sym> = t160;

    // 0x1808129eb: mov qword ptr [rsp + 0x40], r12
    *(uint8_t*)0x7fff001fedaf = 0x33;
    *(uint8_t*)0x7fff001fedae = 0xfb;
    *(uint8_t*)0x7fff001fedad = 0x6b;
    *(uint8_t*)0x7fff001fedac = 0x88;
    *(uint8_t*)0x7fff001fedab = 0x96;
    *(uint8_t*)0x7fff001fedaa = 0xfa;
    *(uint8_t*)0x7fff001feda9 = 0x86;
    *(uint64_t*)0x7fff001feda8 = v2824;

    // 0x1808129f6: mov byte ptr [rsp + 4], cl
    *(uint8_t*)0x7fff001fed6c = 0xc0;

    // 0x180812a00: mov byte ptr [rsp + 6], bl
    *(uint8_t*)0x7fff001fed6e = 0x0;

    // 0x180812a21: mov qword ptr [rsp + 0x90], rbp
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4584;

    // 0x180812a39: cmp r15, rcx
    *(bytes<0>*)<sym> = t161;

    // 0x180812a40: mov qword ptr [rsp + 0xa0], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4625;

    // 0x180812a6b: mov ecx, edx
    *(bytes<0>*)<sym> = t162;

    // 0x180812a84: cmp r15, rcx
    *(bytes<0>*)<sym> = t163;

    // 0x180812a8b: mov byte ptr [rsp + 5], sil
    *(uint8_t*)0x7fff001fed6d = t164;
    *(uint8_t*)0x7fff001fed6d = t164;

    // 0x180812ab3: mov ecx, edx
    *(bytes<0>*)<sym> = t165;

    // 0x180812abf: mov r15d, r14d
    *(bytes<0>*)<sym> = t166;

    // 0x180812ad7: cmp rdi, rcx
    *(bytes<0>*)<sym> = t167;

    // 0x180812add: mov r8d, edx
    *(bytes<0>*)<sym> = t168;

    // 0x180812ae0: mov dword ptr [rsp + 0x3c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t169;
    *(uint32_t*)0x7fff001feda4 = t168;

    // 0x180812b04: mov ecx, edx
    *(bytes<0>*)<sym> = t170;

    // 0x180812b13: mov qword ptr [rsp + 0xa8], rdi
    *(uint8_t*)0x7fff001fee17 = t171;
    *(uint8_t*)0x7fff001fee16 = t172;
    *(uint8_t*)0x7fff001fee15 = t173;
    *(uint8_t*)0x7fff001fee14 = t174;
    *(uint8_t*)0x7fff001fee13 = t175;
    *(uint8_t*)0x7fff001fee12 = t176;
    *(uint8_t*)0x7fff001fee11 = t177;
    *(uint64_t*)0x7fff001fee10 = v4880;

    // 0x180812b44: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fedf7 = 0x36;
    *(uint8_t*)0x7fff001fedf6 = 0x42;
    *(uint8_t*)0x7fff001fedf5 = 0x26;
    *(uint8_t*)0x7fff001fedf4 = 0x64;
    *(uint8_t*)0x7fff001fedf3 = 0x58;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0xe;
    *(uint64_t*)0x7fff001fedf0 = v4944;

    // 0x180812b6a: mov qword ptr [rsp + 0x10], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4985;

    // 0x180812b72: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0xa0;
    *(uint8_t*)0x7fff001fed75 = 0xcd;
    *(uint8_t*)0x7fff001fed74 = 0x1e;
    *(uint8_t*)0x7fff001fed73 = 0x74;
    *(uint8_t*)0x7fff001fed72 = 0xa6;
    *(uint8_t*)0x7fff001fed71 = 0x58;
    *(uint64_t*)0x7fff001fed70 = v5007;

    // 0x180812be0: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed8f = t178;
    *(uint8_t*)0x7fff001fed8e = t179;
    *(uint8_t*)0x7fff001fed8d = t180;
    *(uint8_t*)0x7fff001fed8c = t181;
    *(uint8_t*)0x7fff001fed8b = t182;
    *(uint8_t*)0x7fff001fed8a = t183;
    *(uint8_t*)0x7fff001fed89 = t184;
    *(uint64_t*)0x7fff001fed88 = v5121;

    // 0x180812c0f: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5196;

    // 0x180812cd0: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180812cfc: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180812d01: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180812d08: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v5544;

    // 0x180812d2d: mov qword ptr [rsp + 0x18], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5563;

    // 0x180812d3f: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xb4;
    *(uint8_t*)0x7fff001fee46 = 0xa0;
    *(uint8_t*)0x7fff001fee45 = 0xcd;
    *(uint8_t*)0x7fff001fee44 = 0x1e;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0xa6;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v5578;

    // 0x180812d48: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
    *(uint64_t*)0x7fff001fee48 = v5591;

    // 0x180812d4d: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
    *(uint64_t*)0x7fff001fee78 = v5218;

    // 0x180812d5d: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t199;
    *(uint8_t*)0x7fff001feebe = t200;
    *(uint8_t*)0x7fff001feebd = t201;
    *(uint8_t*)0x7fff001feebc = t202;
    *(uint8_t*)0x7fff001feebb = t203;
    *(uint8_t*)0x7fff001feeba = t204;
    *(uint8_t*)0x7fff001feeb9 = t205;
    *(uint64_t*)0x7fff001feeb8 = v5345;

    // 0x180812dbe: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t206;
    *(uint8_t*)0x7fff001feec6 = t207;
    *(uint8_t*)0x7fff001feec5 = t208;
    *(uint8_t*)0x7fff001feec4 = t209;
    *(uint8_t*)0x7fff001feec3 = t210;
    *(uint8_t*)0x7fff001feec2 = t211;
    *(uint8_t*)0x7fff001feec1 = t212;
    *(uint64_t*)0x7fff001feec0 = v5752;

    // 0x180812def: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t213;
    *(uint8_t*)0x7fff001fef0e = t214;
    *(uint8_t*)0x7fff001fef0d = t215;
    *(uint8_t*)0x7fff001fef0c = t216;
    *(uint8_t*)0x7fff001fef0b = t217;
    *(uint8_t*)0x7fff001fef0a = t218;
    *(uint8_t*)0x7fff001fef09 = t219;
    *(uint64_t*)0x7fff001fef08 = v5809;

    // 0x180812e20: mov esi, dword ptr [rsp + 0x3c]
    *(bytes<0>*)<sym> = t168;

    // 0x180812e5b: mov qword ptr [r12 + 0x140], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v5929;

    // 0x180812e63: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v5937;

    // 0x180812ee8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6097;

    // 0x180812f3c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v6183;

    // 0x180812fbc: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x16;
    *(uint64_t*)0x7fff001fefe8 = v6328;

    // 0x180812fc4: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x180812fda: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = v6360;
```
