# Devirtualized pseudocode — chain bdll_1803d1b77

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1b77` |
| seed | `0x41df667fbfc29230` |
| insns_emulated | `1791` |
| expected_insns | `1699` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1618 |
| raw mem_writes | 1430 |
| stmts after lifting | 3048 |
| constant-only writes before fold | 2082 |
| constant-only writes after fold  | 2082 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 1335 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x476861f5d0e85563
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2863 - v2857)
    t2 = (v3112 - v2908)
    t3 = (v3492 - v2974)
    t4 = (v5516 - v5518)
    t5 = (v5520 + v5485)
    t6 = (v5528 - v5538)
    t7 = (v5555 + v5553)
    t8 = (v5557 + v5512)
    t9 = (v5538 + v5518)
   t10 = (v9165 * v9167)
   t11 = (v9167 - v9173)
   t12 = (v9209 - v9216)
   t13 = (v9274 + v9224)
   t14 = (v9355 - v9366)
   t15 = (v9376 + v9368)
   t16 = (v9169 - v9216)
   t17 = (v9396 - v9216)
   t18 = (v9461 + v9453)
   t19 = (v9568 * v9570)
   t20 = (v9570 - v9576)
   t21 = (v9578 + v9586)
   t22 = (v9611 - v9576)
   t23 = (v9619 + v9586)
   t24 = zext<?>(v9711)
   t25 = zext<?>(v9714)
   t26 = (v9722 >> 0x1f)
   t27 = concat(0x0, (((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v9759)
   t29 = (v9768 << 0x1f)
   t30 = (v9715 | v9770)
   t31 = (v9784 >> 0x3e)
   t32 = concat(extract<63:8>(v9760), ((v9798 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, ((((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0) & ((v9798 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (((((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0) & ((v9798 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9786)))
   t35 = (v9817 & v9777)
   t36 = zext<?>(v9827)
   t37 = (v9828 << 0x3e)
   t38 = (v9819 | v9830)
   t39 = (v9844 * v9837)
   t40 = (v9846 - v9707)
   t41 = (v9837 - v9864)
   t42 = -(v9707)
   t43 = (v10039 * v10041)
   t44 = (v10041 - v10047)
   t45 = (v10043 - v10047)
   t46 = (v11445 * v11443)
   t47 = (v11451 >> 0x20)
   t48 = (v11460 >> 0x3c)
   t49 = (v11453 >> (zext<64>(extract<7:0>(v11462)) & 0x3f))
   t50 = (v11469 ^ v11447)
   t51 = (v11476 * v11443)
   t52 = (v11483 ^ v11441)
   t53 = (v11494 * v11487)
   t54 = (v11500 ^ v11496)
   t55 = (v11487 * v11517)
   t56 = (v11523 ^ v11519)
   t57 = (v11542 * v11439)
   t58 = extract<127:64>((zext<?>(v11542) * 0x8d363223))
   t59 = extract<63:0>(bvudiv(concat(v11545, v11544), 0x0))
   t60 = extract<63:0>(bvurem(concat(v11545, v11544), 0x0))
   t61 = extract<63:56>(v2059)
   t62 = extract<55:48>(v2059)
   t63 = extract<47:40>(v2059)
   t64 = extract<39:32>(v2059)
   t65 = extract<31:24>(v2059)
   t66 = extract<23:16>(v2059)
   t67 = extract<15:8>(v2059)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2048)
   t83 = extract<55:48>(v2048)
   t84 = extract<47:40>(v2048)
   t85 = extract<39:32>(v2048)
   t86 = extract<31:24>(v2048)
   t87 = extract<23:16>(v2048)
   t88 = extract<15:8>(v2048)
   t89 = extract<63:56>(v2049)
   t90 = extract<55:48>(v2049)
   t91 = extract<47:40>(v2049)
   t92 = extract<39:32>(v2049)
   t93 = extract<31:24>(v2049)
   t94 = extract<23:16>(v2049)
   t95 = extract<15:8>(v2049)
   t96 = extract<63:56>(v2055)
   t97 = extract<55:48>(v2055)
   t98 = extract<47:40>(v2055)
   t99 = extract<39:32>(v2055)
  t100 = extract<31:24>(v2055)
  t101 = extract<23:16>(v2055)
  t102 = extract<15:8>(v2055)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2247)
  t118 = extract<55:48>(v2247)
  t119 = extract<47:40>(v2247)
  t120 = extract<39:32>(v2247)
  t121 = extract<31:24>(v2247)
  t122 = extract<23:16>(v2247)
  t123 = extract<15:8>(v2247)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2057)
  t139 = extract<55:48>(v2057)
  t140 = extract<47:40>(v2057)
  t141 = extract<39:32>(v2057)
  t142 = extract<31:24>(v2057)
  t143 = extract<23:16>(v2057)
  t144 = extract<15:8>(v2057)
  t145 = extract<63:56>(v2816)
  t146 = extract<55:48>(v2816)
  t147 = extract<47:40>(v2816)
  t148 = extract<39:32>(v2816)
  t149 = extract<31:24>(v2816)
  t150 = extract<23:16>(v2816)
  t151 = extract<15:8>(v2816)
  t152 = extract<63:56>(v2831)
  t153 = extract<55:48>(v2831)
  t154 = extract<47:40>(v2831)
  t155 = extract<39:32>(v2831)
  t156 = extract<31:24>(v2831)
  t157 = extract<23:16>(v2831)
  t158 = extract<15:8>(v2831)
  t159 = extract<63:56>(v2844)
  t160 = extract<55:48>(v2844)
  t161 = extract<47:40>(v2844)
  t162 = extract<39:32>(v2844)
  t163 = extract<31:24>(v2844)
  t164 = extract<23:16>(v2844)
  t165 = extract<15:8>(v2844)
  t166 = extract<63:56>(v2857)
  t167 = extract<55:48>(v2857)
  t168 = extract<47:40>(v2857)
  t169 = extract<39:32>(v2857)
  t170 = extract<31:24>(v2857)
  t171 = extract<23:16>(v2857)
  t172 = extract<15:8>(v2857)
  t173 = extract<63:56>(v2922)
  t174 = extract<55:48>(v2922)
  t175 = extract<47:40>(v2922)
  t176 = extract<39:32>(v2922)
  t177 = extract<31:24>(v2922)
  t178 = extract<23:16>(v2922)
  t179 = extract<15:8>(v2922)
  t180 = extract<63:56>(v2948)
  t181 = extract<55:48>(v2948)
  t182 = extract<47:40>(v2948)
  t183 = extract<39:32>(v2948)
  t184 = extract<31:24>(v2948)
  t185 = extract<23:16>(v2948)
  t186 = extract<15:8>(v2948)
  t187 = extract<63:56>(v2908)
  t188 = extract<55:48>(v2908)
  t189 = extract<47:40>(v2908)
  t190 = extract<39:32>(v2908)
  t191 = extract<31:24>(v2908)
  t192 = extract<23:16>(v2908)
  t193 = extract<15:8>(v2908)
  t194 = extract<63:56>(v2974)
  t195 = extract<55:48>(v2974)
  t196 = extract<47:40>(v2974)
  t197 = extract<39:32>(v2974)
  t198 = extract<31:24>(v2974)
  t199 = extract<23:16>(v2974)
  t200 = extract<15:8>(v2974)
  t201 = extract<63:56>(v5587)
  t202 = extract<55:48>(v5587)
  t203 = extract<47:40>(v5587)
  t204 = extract<39:32>(v5587)
  t205 = extract<31:24>(v5587)
  t206 = extract<23:16>(v5587)
  t207 = extract<15:8>(v5587)
  t208 = extract<63:56>(v9547)
  t209 = extract<55:48>(v9547)
  t210 = extract<47:40>(v9547)
  t211 = extract<39:32>(v9547)
  t212 = extract<31:24>(v9547)
  t213 = extract<23:16>(v9547)
  t214 = extract<15:8>(v9547)
  t215 = extract<31:0>(v9707)
  t216 = (v9711 & 0x7fffffff)
  t217 = -(v9714)
  t218 = (extract<31:0>(v9724) + extract<31:0>(v9746))
  t219 = (v9759 & 0x7fffffff)
  t220 = (((((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0) & ((v9798 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9786))
  t221 = zext<?>(v9826)
  t222 = extract<63:56>(v10018)
  t223 = extract<55:48>(v10018)
  t224 = extract<47:40>(v10018)
  t225 = extract<39:32>(v10018)
  t226 = extract<31:24>(v10018)
  t227 = extract<23:16>(v10018)
  t228 = extract<15:8>(v10018)
  t229 = extract<63:56>(v10861)
  t230 = extract<55:48>(v10861)
  t231 = extract<47:40>(v10861)
  t232 = extract<39:32>(v10861)
  t233 = extract<31:24>(v10861)
  t234 = extract<23:16>(v10861)
  t235 = extract<15:8>(v10861)
  t236 = extract<63:56>(v11367)
  t237 = extract<55:48>(v11367)
  t238 = extract<47:40>(v11367)
  t239 = extract<39:32>(v11367)
  t240 = extract<31:24>(v11367)
  t241 = extract<23:16>(v11367)
  t242 = extract<15:8>(v11367)
  t243 = extract<63:56>(v11325)
  t244 = extract<55:48>(v11325)
  t245 = extract<47:40>(v11325)
  t246 = extract<39:32>(v11325)
  t247 = extract<31:24>(v11325)
  t248 = extract<23:16>(v11325)
  t249 = extract<15:8>(v11325)
  t250 = extract<63:56>(v11359)
  t251 = extract<55:48>(v11359)
  t252 = extract<47:40>(v11359)
  t253 = extract<39:32>(v11359)
  t254 = extract<31:24>(v11359)
  t255 = extract<23:16>(v11359)
  t256 = extract<15:8>(v11359)
  t257 = (v11353 & v11502)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181109401: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f75f69: mov rbp, rsp
    rbp = v2770;

    // 0x180f75f7a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f75f85: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f75f91: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180f75f96: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f75fa2: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f75fb1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180f75fb9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180f75fc8: mov rcx, rbx
    rcx = v2861;

    // 0x180f75fcb: sub rcx, rdx
    rcx = t1;

    // 0x180f75ff3: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180f76007: mov r14, rax
    r14 = v2912;

    // 0x180f7600a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f76012: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f76030: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180f7603f: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180f7604e: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180f7606f: mov rcx, rax
    rcx = v2976;

    // 0x180f76081: or rcx, rsi
    rcx = v2993;

    // 0x180f7609b: mov rax, r8
    rax = v2829;

    // 0x180f760a4: mov rsi, rbx
    rsi = v2861;

    // 0x180f760cc: mov rcx, rbx
    rcx = v2861;

    // 0x180f760d6: sub rcx, r11
    rcx = t2;

    // 0x180f760ee: mov rsi, rbx
    rsi = v2861;

    // 0x180f760f4: mov rdi, rsi
    rdi = v3159;

    // 0x180f76115: add rcx, r8
    rcx = v3191;

    // 0x180f76172: add rcx, rdi
    rcx = v3303;

    // 0x180f761bc: mov rsi, rdx
    rsi = v3384;

    // 0x180f761bf: mov r11, rdx
    r11 = v3384;

    // 0x180f761d2: mov rdx, r13
    rdx = v2920;

    // 0x180f761f0: mov r12, r10
    r12 = v3442;

    // 0x180f761f3: add r8, rdi
    r8 = v3434;

    // 0x180f76203: mov rcx, r11
    rcx = v3394;

    // 0x180f76216: mov rcx, rbx
    rcx = v2861;

    // 0x180f7621d: sub rcx, r15
    rcx = t3;

    // 0x180f76224: mov rax, qword ptr [rcx + r15]
    rax = v3104;

    // 0x180f76233: mov r13, r14
    r13 = v2918;

    // 0x180f76244: mov r10, rax
    r10 = v3536;

    // 0x180f76247: xor r10, r9
    r10 = v3538;

    // 0x180f7624e: mov rcx, r10
    rcx = v3549;

    // 0x180f76255: mov r8, r10
    r8 = v3549;

    // 0x180f76269: mov r14, rax
    r14 = v3536;

    // 0x180f7626c: xor r14, rbx
    r14 = v3578;

    // 0x180f76273: mov rcx, r14
    rcx = v3589;

    // 0x180f7627a: mov r15, r14
    r15 = v3589;

    // 0x180f762af: mov r15, rax
    r15 = v3536;

    // 0x180f762b2: mov r10, rax
    r10 = v3536;

    // 0x180f762b5: xor r10, r9
    r10 = v3659;

    // 0x180f762bc: mov rcx, r10
    rcx = v3672;

    // 0x180f762c3: mov r14, r10
    r14 = v3672;

    // 0x180f762d7: mov rax, r12
    rax = v3453;

    // 0x180f762fc: mov r14, r15
    r14 = v3661;

    // 0x180f762ff: mov r12, r15
    r12 = v3661;

    // 0x180f76306: xor r14, r10
    r14 = v3751;

    // 0x180f7630d: mov rcx, r14
    rcx = v3775;

    // 0x180f76314: mov r15, r14
    r15 = v3775;

    // 0x180f76340: imul rcx, rdi
    rcx = v3484;

    // 0x180f76369: mov rcx, r11
    rcx = v3394;

    // 0x180f7639a: mov rdi, r12
    rdi = v3755;

    // 0x180f763a1: or rdi, rcx
    rdi = v3948;

    // 0x180f763ae: mov r14, rdi
    r14 = v3970;

    // 0x180f763b1: xor r14, rbx
    r14 = v3977;

    // 0x180f763b8: mov rcx, r14
    rcx = v3988;

    // 0x180f763bf: mov r10, r14
    r10 = v3988;

    // 0x180f763d3: mov r12, rdi
    r12 = v3970;

    // 0x180f763d6: xor r12, r15
    r12 = v4017;

    // 0x180f763dd: mov rcx, r12
    rcx = v4028;

    // 0x180f763e4: mov r9, r12
    r9 = v4028;

    // 0x180f76419: mov r14, rdi
    r14 = v3970;

    // 0x180f7641c: xor r14, r10
    r14 = v4098;

    // 0x180f76423: mov rcx, r14
    rcx = v4109;

    // 0x180f7642a: mov r15, r14
    r15 = v4109;

    // 0x180f7645b: xor rdi, r14
    rdi = v4175;

    // 0x180f76462: mov rcx, rdi
    rcx = v4184;

    // 0x180f76469: mov r15, rdi
    r15 = v4184;

    // 0x180f764ae: imul r8, rax
    r8 = v3923;

    // 0x180f764bf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2859;

    // 0x180f764c6: mov r10, r11
    r10 = v3394;

    // 0x180f764f1: mov r15, rdx
    r15 = v4339;

    // 0x180f764f4: xor r15, r14
    r15 = v4341;

    // 0x180f764fb: mov rcx, r15
    rcx = v4352;

    // 0x180f76502: mov r10, r15
    r10 = v4352;

    // 0x180f76516: mov rax, rdx
    rax = v4339;

    // 0x180f76519: xor rax, r12
    rax = v4381;

    // 0x180f76520: mov rcx, rax
    rcx = v4392;

    // 0x180f76527: mov r13, rax
    r13 = v4392;

    // 0x180f7655d: mov r15, rdx
    r15 = v4339;

    // 0x180f76560: xor r15, rax
    r15 = v4462;

    // 0x180f76567: mov rcx, r15
    rcx = v4473;

    // 0x180f7656e: mov r12, r15
    r12 = v4473;

    // 0x180f7659c: mov r12, rdx
    r12 = v4339;

    // 0x180f765a3: xor r12, r15
    r12 = v4532;

    // 0x180f765aa: mov rcx, r12
    rcx = v4554;

    // 0x180f765b1: mov r13, r12
    r13 = v4554;

    // 0x180f765e6: imul rax, r9
    rax = v4325;

    // 0x180f765ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v3416;

    // 0x180f7660e: mov r11, rsi
    r11 = v4304;

    // 0x180f76611: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3394;

    // 0x180f76618: mov rax, r12
    rax = v4693;

    // 0x180f7662b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3534;

    // 0x180f76646: or r9, rdx
    r9 = v4339;

    // 0x180f76653: mov rax, r9
    rax = v4743;

    // 0x180f76656: xor rax, rbx
    rax = v4750;

    // 0x180f7665d: mov rcx, rax
    rcx = v4761;

    // 0x180f76664: mov r8, rax
    r8 = v4761;

    // 0x180f7667b: mov r15, r9
    r15 = v4743;

    // 0x180f7667e: xor r15, rax
    r15 = v4797;

    // 0x180f76685: mov rcx, r15
    rcx = v4808;

    // 0x180f7668c: mov r14, r15
    r14 = v4808;

    // 0x180f766be: mov r8, r9
    r8 = v4743;

    // 0x180f766c1: xor r8, rax
    r8 = v4871;

    // 0x180f766c8: mov rcx, r8
    rcx = v4882;

    // 0x180f766cf: mov r15, r8
    r15 = v4882;

    // 0x180f76702: xor r9, rax
    r9 = v4945;

    // 0x180f76709: mov rcx, r9
    rcx = v4954;

    // 0x180f76710: mov r15, r9
    r15 = v4954;

    // 0x180f76739: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4277;

    // 0x180f7674f: imul rax, r10
    rax = v4707;

    // 0x180f76756: mov r9, r13
    r9 = v4654;

    // 0x180f76776: mov r11, r12
    r11 = v4693;

    // 0x180f76779: mov rax, r12
    rax = v4693;

    // 0x180f767a4: mov r13, rax
    r13 = v5122;

    // 0x180f767a7: mov rsi, rax
    rsi = v5122;

    // 0x180f767aa: xor r13, r12
    r13 = v5124;

    // 0x180f767b1: mov rcx, r13
    rcx = v5137;

    // 0x180f767b8: mov r15, r13
    r15 = v5137;

    // 0x180f767cc: mov r8, rsi
    r8 = v5128;

    // 0x180f767cf: xor r8, rax
    r8 = v5166;

    // 0x180f767d6: mov rcx, r8
    rcx = v5177;

    // 0x180f767dd: mov rdi, r8
    rdi = v5177;

    // 0x180f76813: mov rdi, rsi
    rdi = v5128;

    // 0x180f7681a: xor rdi, rax
    rdi = v5247;

    // 0x180f76821: mov rcx, rdi
    rcx = v5269;

    // 0x180f76828: mov r8, rdi
    r8 = v5269;

    // 0x180f76857: mov rdi, rsi
    rdi = v5128;

    // 0x180f7685a: xor rdi, rax
    rdi = v5328;

    // 0x180f76861: mov rcx, rdi
    rcx = v5339;

    // 0x180f76868: mov r8, rdi
    r8 = v5339;

    // 0x180f768b3: imul r10, rax
    r10 = v5108;

    // 0x180f768ba: mov r10, rsi
    r10 = v5471;

    // 0x180f768c7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2859;

    // 0x180f768ce: mov rdx, r11
    rdx = v5094;

    // 0x180f768e1: imul rsi, rax
    rsi = v5504;

    // 0x180f768e5: mov rax, qword ptr [rbp - 0x18]
    rax = v2920;

    // 0x180f768e9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2974;

    // 0x180f768ed: sub rax, r8
    rax = t4;

    // 0x180f768f0: add rax, rcx
    rax = t5;

    // 0x180f76900: sub rax, rcx
    rax = t6;

    // 0x180f76903: mov rdx, rax
    rdx = v5545;

    // 0x180f76910: add rax, rdx
    rax = t7;

    // 0x180f76913: add rax, rsi
    rax = t8;

    // 0x180f76916: add rcx, r8
    rcx = t9;

    // 0x180f76919: mov r9, qword ptr [rbp - 0x60]
    r9 = v3534;

    // 0x180f76921: add rcx, rax
    rcx = v5573;

    // 0x180f7693c: mov rcx, r11
    rcx = v5094;

    // 0x180f7695d: mov r8, qword ptr [rbp - 0x80]
    r8 = v3661;

    // 0x180f76961: mov rsi, r8
    rsi = v5659;

    // 0x180f76964: xor rsi, rdx
    rsi = v5657;

    // 0x180f7696b: mov rcx, rsi
    rcx = v5670;

    // 0x180f76972: mov rax, rsi
    rax = v5670;

    // 0x180f76989: mov rdi, r8
    rdi = v5659;

    // 0x180f7698c: xor rdi, rsi
    rdi = v5706;

    // 0x180f76993: mov rcx, rdi
    rcx = v5717;

    // 0x180f7699a: mov r11, rdi
    r11 = v5717;

    // 0x180f769bc: mov rsi, r8
    rsi = v5659;

    // 0x180f769bf: xor rsi, rdx
    rsi = v5768;

    // 0x180f769c6: mov rcx, rsi
    rcx = v5779;

    // 0x180f769cd: mov rdi, rsi
    rdi = v5779;

    // 0x180f76a1f: mov rsi, r8
    rsi = v5659;

    // 0x180f76a22: xor rsi, rdx
    rsi = v5886;

    // 0x180f76a29: mov rcx, rsi
    rcx = v5897;

    // 0x180f76a30: mov rdi, rsi
    rdi = v5897;

    // 0x180f76a56: mov rdi, rdx
    rdi = v5961;

    // 0x180f76a59: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4339;

    // 0x180f76a61: add rcx, qword ptr [rbp - 0x50]
    rcx = v4723;

    // 0x180f76a6f: mov rsi, rcx
    rsi = v5974;

    // 0x180f76a72: mov r15, rcx
    r15 = v5974;

    // 0x180f76a75: xor rsi, rdx
    rsi = v5982;

    // 0x180f76a7c: mov rcx, rsi
    rcx = v5995;

    // 0x180f76a83: mov r9, rsi
    r9 = v5995;

    // 0x180f76a9a: mov r12, r9
    r12 = v6049;

    // 0x180f76aa7: mov rdx, r15
    rdx = v5986;

    // 0x180f76aaa: xor rdx, rax
    rdx = v6055;

    // 0x180f76ab1: mov rcx, rdx
    rcx = v6066;

    // 0x180f76ab8: mov rsi, rdx
    rsi = v6066;

    // 0x180f76ac9: mov r13, qword ptr [rbp - 0x78]
    r13 = v3453;

    // 0x180f76aef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5128;

    // 0x180f76af7: or rcx, r8
    rcx = v5659;

    // 0x180f76b04: mov rdx, rcx
    rdx = v6161;

    // 0x180f76b07: mov rbx, rcx
    rbx = v6161;

    // 0x180f76b0a: xor rdx, rax
    rdx = v6168;

    // 0x180f76b11: mov rcx, rdx
    rcx = v6181;

    // 0x180f76b18: mov rsi, rdx
    rsi = v6181;

    // 0x180f76b1f: shr rsi, cl
    rsi = v6196;

    // 0x180f76b29: mov rdi, rsi
    rdi = v6217;

    // 0x180f76b3a: mov rdx, rbx
    rdx = v6172;

    // 0x180f76b3d: xor rdx, rax
    rdx = v6234;

    // 0x180f76b44: mov rcx, rdx
    rcx = v6245;

    // 0x180f76b4b: mov rsi, rdx
    rsi = v6245;

    // 0x180f76b84: mov r9, qword ptr [rbp - 0x48]
    r9 = v3948;

    // 0x180f76b88: mov rsi, r9
    rsi = v6317;

    // 0x180f76b8b: xor rsi, rax
    rsi = v6315;

    // 0x180f76b92: mov rcx, rsi
    rcx = v6328;

    // 0x180f76b99: mov r10, rsi
    r10 = v6328;

    // 0x180f76bb4: mov rsi, r9
    rsi = v6317;

    // 0x180f76bb7: xor rsi, rax
    rsi = v6368;

    // 0x180f76bbe: mov rcx, rsi
    rcx = v6379;

    // 0x180f76bc5: mov r8, rsi
    r8 = v6379;

    // 0x180f76bff: mov rsi, r15
    rsi = v5986;

    // 0x180f76c06: mov r8, r15
    r8 = v5986;

    // 0x180f76c09: xor r8, rax
    r8 = v6456;

    // 0x180f76c10: mov rcx, r8
    rcx = v6480;

    // 0x180f76c17: mov r15, r8
    r15 = v6480;

    // 0x180f76c28: mov rdx, r12
    rdx = v6053;

    // 0x180f76c57: mov r8, rsi
    r8 = v6458;

    // 0x180f76c5a: xor r8, rax
    r8 = v6563;

    // 0x180f76c61: mov rcx, r8
    rcx = v6574;

    // 0x180f76c68: mov r12, r8
    r12 = v6574;

    // 0x180f76c9e: mov r12, r9
    r12 = v6317;

    // 0x180f76ca1: xor r12, rax
    r12 = v6644;

    // 0x180f76ca8: mov rcx, r12
    rcx = v6655;

    // 0x180f76caf: mov r8, r12
    r8 = v6655;

    // 0x180f76cb6: shr r8, cl
    r8 = v6670;

    // 0x180f76cec: mov rsi, rbx
    rsi = v6172;

    // 0x180f76cf3: mov rax, rbx
    rax = v6172;

    // 0x180f76cf6: xor rax, rdx
    rax = v6736;

    // 0x180f76cfd: mov rcx, rax
    rcx = v6760;

    // 0x180f76d04: mov r8, rax
    r8 = v6760;

    // 0x180f76d15: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6217;

    // 0x180f76d3c: mov rax, rsi
    rax = v6738;

    // 0x180f76d3f: xor rax, rdi
    rax = v6832;

    // 0x180f76d46: mov rcx, rax
    rcx = v6843;

    // 0x180f76d4d: mov r8, rax
    r8 = v6843;

    // 0x180f76d54: shr r8, cl
    r8 = v6858;

    // 0x180f76d82: xor r9, rax
    r9 = v6913;

    // 0x180f76d89: mov rcx, r9
    rcx = v6922;

    // 0x180f76d90: mov r8, r9
    r8 = v6922;

    // 0x180f76ddd: mov r15, rsi
    r15 = v7043;

    // 0x180f76de5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5608;

    // 0x180f76dfa: add rax, r13
    rax = v7075;

    // 0x180f76dfd: mov r11, rax
    r11 = v7083;

    // 0x180f76e0a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2976;

    // 0x180f76e0e: mov rsi, r9
    rsi = v7095;

    // 0x180f76e11: xor rsi, rax
    rsi = v7093;

    // 0x180f76e18: mov rcx, rsi
    rcx = v7106;

    // 0x180f76e1f: mov r10, rsi
    r10 = v7106;

    // 0x180f76e33: mov r8, r9
    r8 = v7095;

    // 0x180f76e36: xor r8, rdi
    r8 = v7135;

    // 0x180f76e3d: mov rcx, r8
    rcx = v7146;

    // 0x180f76e44: mov rdx, r8
    rdx = v7146;

    // 0x180f76e66: mov rdi, r9
    rdi = v7095;

    // 0x180f76e69: xor rdi, rsi
    rdi = v7197;

    // 0x180f76e70: mov rcx, rdi
    rcx = v7208;

    // 0x180f76e77: mov rax, rdi
    rax = v7208;

    // 0x180f76e95: mov rdi, r9
    rdi = v7095;

    // 0x180f76e98: xor rdi, rsi
    rdi = v7255;

    // 0x180f76e9f: mov rcx, rdi
    rcx = v7266;

    // 0x180f76ea6: mov r8, rdi
    r8 = v7266;

    // 0x180f76ed4: mov r12, qword ptr [rbp - 0x60]
    r12 = v3534;

    // 0x180f76f0a: mov r8, r9
    r8 = v7095;

    // 0x180f76f0d: xor r8, rdi
    r8 = v7392;

    // 0x180f76f14: mov rcx, r8
    rcx = v7403;

    // 0x180f76f17: mov r9, r8
    r9 = v7403;

    // 0x180f76f41: mov r10, rdx
    r10 = v7467;

    // 0x180f76f4e: mov r8, qword ptr [rbp - 0x90]
    r8 = v2935;

    // 0x180f76f55: mov rdi, r8
    rdi = v7473;

    // 0x180f76f5f: mov rcx, rdi
    rcx = v7484;

    // 0x180f76f66: mov r9, rdi
    r9 = v7484;

    // 0x180f76f88: mov rsi, r8
    rsi = v7473;

    // 0x180f76f8b: mov r14, r8
    r14 = v7473;

    // 0x180f76f95: mov rcx, rsi
    rcx = v7555;

    // 0x180f76f9c: mov rdi, rsi
    rdi = v7555;

    // 0x180f76fb1: mov r10, qword ptr [rbp - 0x40]
    r10 = v2859;

    // 0x180f76fc9: sub rdx, rax
    rdx = v7621;

    // 0x180f76ff7: mov rcx, r8
    rcx = v7670;

    // 0x180f76ffe: mov rbx, r8
    rbx = v7670;

    // 0x180f77033: mov r8, r14
    r8 = v7546;

    // 0x180f7703d: mov rcx, r8
    rcx = v7754;

    // 0x180f77044: mov rbx, r8
    rbx = v7754;

    // 0x180f77070: mov r11, rcx
    r11 = v7815;

    // 0x180f7707d: mov r8, r14
    r8 = v7546;

    // 0x180f77087: mov rcx, r8
    rcx = v7835;

    // 0x180f7708e: mov rbx, r8
    rbx = v7835;

    // 0x180f770b0: add rdx, rax
    rdx = v7595;

    // 0x180f770b3: mov rsi, rbx
    rsi = v7893;

    // 0x180f770b6: sub rsi, rdx
    rsi = v7919;

    // 0x180f770c3: mov r8, qword ptr [rbp - 0x80]
    r8 = v3661;

    // 0x180f770c7: xor r8, rdi
    r8 = v7929;

    // 0x180f770ce: mov rcx, r8
    rcx = v7940;

    // 0x180f770d5: mov r9, r8
    r9 = v7940;

    // 0x180f77105: add rax, rdx
    rax = v7911;

    // 0x180f77108: mov rdx, r9
    rdx = v7990;

    // 0x180f7710b: sub rdx, rax
    rdx = v8020;

    // 0x180f77118: mov r8, qword ptr [rbp - 0x30]
    r8 = v6172;

    // 0x180f7711c: xor r8, rdi
    r8 = v8030;

    // 0x180f77123: mov rcx, r8
    rcx = v8041;

    // 0x180f7712a: mov rsi, r8
    rsi = v8041;

    // 0x180f7714c: mov r9, rsi
    r9 = v8091;

    // 0x180f7715d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5986;

    // 0x180f77161: xor rsi, rdi
    rsi = v8111;

    // 0x180f77168: mov rcx, rsi
    rcx = v8122;

    // 0x180f7716f: mov rdx, rsi
    rdx = v8122;

    // 0x180f7718a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3948;

    // 0x180f7718e: xor r8, rdi
    r8 = v8162;

    // 0x180f77195: mov rcx, r8
    rcx = v8173;

    // 0x180f7719c: mov rsi, r8
    rsi = v8173;

    // 0x180f771da: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6024;

    // 0x180f771de: mov r14, r12
    r14 = v7331;

    // 0x180f771ec: mov rcx, r9
    rcx = v8098;

    // 0x180f771ef: sub rcx, rax
    rcx = v8297;

    // 0x180f771f5: sub rcx, r13
    rcx = v8307;

    // 0x180f7721a: add rcx, r10
    rcx = v8360;

    // 0x180f77227: sub rdx, rcx
    rdx = v8374;

    // 0x180f77234: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4723;

    // 0x180f77238: mov r9, rsi
    r9 = v8386;

    // 0x180f7723b: xor r9, r8
    r9 = v8384;

    // 0x180f77242: mov rcx, r9
    rcx = v8397;

    // 0x180f77249: mov rdi, r9
    rdi = v8397;

    // 0x180f7725d: mov r15, rsi
    r15 = v8386;

    // 0x180f77260: xor r15, r11
    r15 = v8426;

    // 0x180f77267: mov rcx, r15
    rcx = v8437;

    // 0x180f7726e: mov r12, r15
    r12 = v8437;

    // 0x180f772b3: mov r9, rsi
    r9 = v8386;

    // 0x180f772b6: xor r9, r8
    r9 = v8538;

    // 0x180f772bd: mov rcx, r9
    rcx = v8549;

    // 0x180f772c4: mov r11, r9
    r11 = v8549;

    // 0x180f772f6: mov r11, rsi
    r11 = v8386;

    // 0x180f772f9: xor r11, r9
    r11 = v8615;

    // 0x180f77300: mov rcx, r11
    rcx = v8626;

    // 0x180f77307: mov r15, r11
    r15 = v8626;

    // 0x180f7732f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5855;

    // 0x180f77348: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5587;

    // 0x180f77353: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7333;

    // 0x180f77370: mov r11, rcx
    r11 = v8732;

    // 0x180f7737d: mov r9, rsi
    r9 = v8386;

    // 0x180f77380: xor r9, r8
    r9 = v8741;

    // 0x180f77387: mov rcx, r9
    rcx = v8752;

    // 0x180f7738e: mov rsi, r9
    rsi = v8752;

    // 0x180f773a9: mov rcx, rsi
    rcx = v8792;

    // 0x180f773ac: sub rcx, rax
    rcx = v8810;

    // 0x180f773af: sub rcx, r13
    rcx = v8812;

    // 0x180f773b2: sub rcx, r10
    rcx = v8820;

    // 0x180f773b5: sub rcx, rdx
    rcx = v8828;

    // 0x180f773c5: add rax, qword ptr [rbp - 0x108]
    rax = v2803;

    // 0x180f773cc: add rax, r13
    rax = v8854;

    // 0x180f773cf: add rax, r10
    rax = v8862;

    // 0x180f773d2: add rax, rdx
    rax = v8870;

    // 0x180f773e2: mov rdx, r11
    rdx = v8739;

    // 0x180f773ed: add rcx, rdi
    rcx = v8888;

    // 0x180f773f0: mov rsi, rcx
    rsi = v8913;

    // 0x180f773fa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2816;

    // 0x180f77408: sub rcx, r14
    rcx = v8934;

    // 0x180f7740b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8275;

    // 0x180f7740f: mov r10, qword ptr [rbp - 0x28]
    r10 = v7864;

    // 0x180f77413: or rdi, r10
    rdi = v8957;

    // 0x180f7741a: mov rax, qword ptr [rbp - 0x78]
    rax = v8488;

    // 0x180f7741e: mov r11, qword ptr [rbp - 0x58]
    r11 = v7603;

    // 0x180f77422: or rax, r11
    rax = v8979;

    // 0x180f77425: mov r13, qword ptr [rbp - 0x20]
    r13 = v7513;

    // 0x180f77429: or rax, r13
    rax = v8988;

    // 0x180f7742c: or rax, rdi
    rax = v8959;

    // 0x180f7742f: or rax, rdx
    rax = v8896;

    // 0x180f77432: or rax, qword ptr [rbp - 0x30]
    rax = v8342;

    // 0x180f7743a: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x180f7744e: mov r9, qword ptr [rbp - 0x90]
    r9 = v2935;

    // 0x180f77455: mov rdi, r9
    rdi = v9037;

    // 0x180f7745f: mov rcx, rdi
    rcx = v9048;

    // 0x180f77466: mov rdx, rdi
    rdx = v9048;

    // 0x180f77470: add rax, r14
    rax = v8704;

    // 0x180f77488: mov rsi, r9
    rsi = v9037;

    // 0x180f77492: mov rcx, rsi
    rcx = v9118;

    // 0x180f77499: mov r12, rsi
    r12 = v9118;

    // 0x180f774a0: shr r12, cl
    r12 = v9133;

    // 0x180f774b7: mov rax, qword ptr [rbp - 0xe0]
    rax = v2831;

    // 0x180f774be: imul rdx, rax
    rdx = t10;

    // 0x180f774c2: mov r15, qword ptr [rbp - 0x118]
    r15 = v2948;

    // 0x180f774c9: sub rax, r15
    rax = t11;

    // 0x180f774cc: or r13, r11
    r13 = v8979;

    // 0x180f774cf: mov rsi, r13
    rsi = v9183;

    // 0x180f774ea: add r15, rsi
    r15 = v9173;

    // 0x180f774ed: sub r8, r15
    r8 = t12;

    // 0x180f774fa: mov r14, qword ptr [rbp - 0x80]
    r14 = v3661;

    // 0x180f774fe: mov r11, r14
    r11 = v9234;

    // 0x180f77501: xor r11, r9
    r11 = v9232;

    // 0x180f77508: mov rcx, r11
    rcx = v9245;

    // 0x180f7750f: mov rbx, r11
    rbx = v9245;

    // 0x180f77516: shr rbx, cl
    rbx = v9260;

    // 0x180f77523: add rdi, r8
    rdi = t13;

    // 0x180f77537: mov r9, r14
    r9 = v9234;

    // 0x180f7753a: xor r9, r8
    r9 = v9295;

    // 0x180f77541: mov rcx, r9
    rcx = v9306;

    // 0x180f77548: mov r11, r9
    r11 = v9306;

    // 0x180f7756d: lea r8, [r15 + rdi]
    r8 = v9216;

    // 0x180f77571: sub r9, r8
    r9 = t14;

    // 0x180f7757e: add rcx, r9
    rcx = t15;

    // 0x180f77581: sub rdx, r15
    rdx = t16;

    // 0x180f77592: sub r9, r15
    r9 = t17;

    // 0x180f7759a: sub rdx, rdi
    rdx = v9386;

    // 0x180f7759d: sub rdx, rcx
    rdx = v9415;

    // 0x180f775a0: mov r15, qword ptr [rbp - 0x30]
    r15 = v8342;

    // 0x180f775a8: sub r9, rdi
    r9 = v9403;

    // 0x180f775ab: sub r9, rcx
    r9 = v9437;

    // 0x180f775ae: sub r9, rdx
    r9 = v9445;

    // 0x180f775bb: add r11, r9
    r11 = t18;

    // 0x180f775be: add rdi, rsi
    rdi = v9203;

    // 0x180f775c1: sub rax, rdi
    rax = v9175;

    // 0x180f775c4: sub rax, rcx
    rax = v9479;

    // 0x180f775c7: add rcx, r8
    rcx = v9366;

    // 0x180f775ca: sub rax, rdx
    rax = v9487;

    // 0x180f775cd: add rcx, rdx
    rcx = v9495;

    // 0x180f775d0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8488;

    // 0x180f775d8: sub rax, r11
    rax = v9503;

    // 0x180f775db: add rcx, r11
    rcx = v9511;

    // 0x180f775de: mov r14, qword ptr [rbp - 0x60]
    r14 = v8739;

    // 0x180f775e6: add rcx, rax
    rcx = v9533;

    // 0x180f775e9: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x180f775fe: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2844;

    // 0x180f77605: imul rsi, rdx
    rsi = t19;

    // 0x180f77609: mov r8, qword ptr [rbp - 0x120]
    r8 = v3220;

    // 0x180f77610: sub rdx, r8
    rdx = t20;

    // 0x180f7761d: add rdx, rdi
    rdx = t21;

    // 0x180f77620: mov rax, qword ptr [rbp - 0x50]
    rax = v8959;

    // 0x180f77624: or rax, r13
    rax = v9183;

    // 0x180f77627: mov rcx, rax
    rcx = v9598;

    // 0x180f7762e: sub rsi, rcx
    rsi = v9572;

    // 0x180f77631: sub rsi, r8
    rsi = t22;

    // 0x180f77634: add rsi, rdi
    rsi = t23;

    // 0x180f77637: sub rdx, rcx
    rdx = v9588;

    // 0x180f7763a: add rcx, qword ptr [rbp - 0x128]
    rcx = v3240;

    // 0x180f77645: mov r13, r15
    r13 = v9431;

    // 0x180f77648: sub rdx, rsi
    rdx = v9635;

    // 0x180f7764b: add rcx, rsi
    rcx = v9643;

    // 0x180f7764e: mov rsi, r14
    rsi = v9541;

    // 0x180f77651: or rsi, rbx
    rsi = v9519;

    // 0x180f77658: mov r15, rsi
    r15 = v9675;

    // 0x180f77662: add rcx, rdx
    rcx = v9665;

    // 0x180f77665: mov r11, qword ptr [rbp - 0x130]
    r11 = v2908;

    // 0x180f7766c: mov r8, qword ptr [rbp - 0x38]
    r8 = v8708;

    // 0x180f77670: lea esi, [r11 + r8]
    rsi = t24;

    // 0x180f77674: and esi, 0x7fffffff
    rsi = t25;

    // 0x180f7767a: mov rdx, r11
    rdx = v9707;

    // 0x180f7767d: shr rdx, 0x1f
    rdx = t26;

    // 0x180f77686: seta dil
    rdi = t27;

    // 0x180f77691: add edx, edi
    rdx = t28;

    // 0x180f77693: mov rcx, rdx
    rcx = v9760;

    // 0x180f77696: shl rcx, 0x1f
    rcx = t29;

    // 0x180f7769a: or rsi, rcx
    rsi = t30;

    // 0x180f7769d: mov rcx, r11
    rcx = v9707;

    // 0x180f776a0: shr rcx, 0x3e
    rcx = t31;

    // 0x180f776aa: sete dl
    rdx = t32;

    // 0x180f776ad: and dil, dl
    rdi = t33;

    // 0x180f776b0: add dil, cl
    rdi = t34;

    // 0x180f776bd: and rdx, rsi
    rdx = t35;

    // 0x180f776c0: movzx ecx, dil
    rcx = t36;

    // 0x180f776c4: shl rcx, 0x3e
    rcx = t37;

    // 0x180f776c8: or rdx, rcx
    rdx = t38;

    // 0x180f776d5: imul rcx, rdx
    rcx = t39;

    // 0x180f776d9: sub rcx, r11
    rcx = t40;

    // 0x180f776dc: mov rdi, rcx
    rdi = v9850;

    // 0x180f776e4: lea rsi, [rdi + r11]
    rsi = v9707;

    // 0x180f776e8: sub rdx, rsi
    rdx = t41;

    // 0x180f776f0: add rsi, rdx
    rsi = v9864;

    // 0x180f776f3: add rdx, rdi
    rdx = v9860;

    // 0x180f77705: mov r8, rdx
    r8 = v9886;

    // 0x180f7770b: mov r9, r8
    r9 = v9902;

    // 0x180f7770e: sub r8, r11
    r8 = t42;

    // 0x180f77711: add r8, rdi
    r8 = v9912;

    // 0x180f77719: sub r8, r9
    r8 = v9920;

    // 0x180f77724: add rsi, rdi
    rsi = v9878;

    // 0x180f77727: add rdi, rdx
    rdi = v9886;

    // 0x180f7772a: sub rcx, rdx
    rcx = v9850;

    // 0x180f7772d: sub rcx, r9
    rcx = v9962;

    // 0x180f77730: sub rcx, r8
    rcx = v9970;

    // 0x180f7773a: add rsi, rdi
    rsi = v9946;

    // 0x180f7773d: sub rcx, rdi
    rcx = v9978;

    // 0x180f77744: add rcx, rsi
    rcx = v9998;

    // 0x180f77747: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x180f7775f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2922;

    // 0x180f77766: imul rcx, rdx
    rcx = t43;

    // 0x180f7776a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3517;

    // 0x180f77771: sub rdx, rsi
    rdx = t44;

    // 0x180f77778: sub rcx, rsi
    rcx = t45;

    // 0x180f7777b: add rsi, rax
    rsi = v10047;

    // 0x180f7777e: sub rcx, rax
    rcx = v10061;

    // 0x180f77781: sub rdx, rax
    rdx = v10049;

    // 0x180f77788: add rsi, rcx
    rsi = v10069;

    // 0x180f7778b: sub rdx, rcx
    rdx = v10085;

    // 0x180f77792: add rdx, rsi
    rdx = v10097;

    // 0x180f777a6: mov r8, qword ptr [rbp - 0x90]
    r8 = v2935;

    // 0x180f777be: mov rsi, rcx
    rsi = v10146;

    // 0x180f777df: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7348;

    // 0x180f777e6: mov rax, qword ptr [rbp - 0x58]
    rax = v7603;

    // 0x180f777f8: mov r11, qword ptr [rbp - 0x20]
    r11 = v7513;

    // 0x180f7780a: add r9, r10
    r9 = v10202;

    // 0x180f77819: sub rdx, rax
    rdx = v10169;

    // 0x180f77829: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7864;

    // 0x180f77831: add r13, rax
    r13 = v10227;

    // 0x180f77842: mov rax, qword ptr [rbp - 0x100]
    rax = v2961;

    // 0x180f7788c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3050;

    // 0x180f77893: add r14, rax
    r14 = v10328;

    // 0x180f77899: mov rdi, rax
    rdi = v10338;

    // 0x180f7789c: sub rdi, rcx
    rdi = v10346;

    // 0x180f778a2: sub r9, r12
    r9 = v10304;

    // 0x180f778a5: mov rdi, r9
    rdi = v10364;

    // 0x180f778ab: mov r11, qword ptr [rbp - 0x38]
    r11 = v8708;

    // 0x180f778af: add r11, rdi
    r11 = v10374;

    // 0x180f778b2: mov rdx, rdi
    rdx = v10374;

    // 0x180f778c5: add rsi, rcx
    rsi = v10190;

    // 0x180f778d9: mov rdi, r13
    rdi = v10255;

    // 0x180f778df: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3661;

    // 0x180f778e3: add rcx, rdx
    rcx = v10392;

    // 0x180f778e6: sub rcx, r11
    rcx = v10454;

    // 0x180f778e9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8275;

    // 0x180f778f8: sub rax, rsi
    rax = v10338;

    // 0x180f77909: add rdi, qword ptr [rbp - 0xa8]
    rdi = v10511;

    // 0x180f77910: add rsi, qword ptr [rbp - 0x70]
    rsi = v7348;

    // 0x180f77914: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8091;

    // 0x180f77922: sub rcx, r15
    rcx = v10545;

    // 0x180f77932: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8342;

    // 0x180f7793e: sub rax, r15
    rax = v10487;

    // 0x180f77941: sub rax, rdx
    rax = v10588;

    // 0x180f77951: sub r10, qword ptr [rbp - 0x48]
    r10 = v10198;

    // 0x180f7795f: lea r11, [r10 + rax]
    r11 = v10622;

    // 0x180f7796c: sub rdi, rbx
    rdi = v10519;

    // 0x180f7796f: mov rax, rcx
    rax = v10571;

    // 0x180f7797a: add rdx, rdi
    rdx = v10651;

    // 0x180f77980: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8488;

    // 0x180f77990: sub r10, r11
    r10 = v10614;

    // 0x180f7799d: add r8, r10
    r8 = v10702;

    // 0x180f779a8: sub r10, r8
    r10 = v10694;

    // 0x180f779b5: add r8, r10
    r8 = v10735;

    // 0x180f779bc: mov r11, r8
    r11 = v10745;

    // 0x180f779ee: or rax, qword ptr [rbp - 0x60]
    rax = v10831;

    // 0x180f779fc: imul rcx, rax
    rcx = v10845;

    // 0x180f77a0d: imul rax, qword ptr [rbp - 0x140]
    rax = v2857;

    // 0x180f77a15: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x180f77a23: mov rax, qword ptr [rbp - 0x90]
    rax = v2935;

    // 0x180f77a2a: lea rcx, [rax + r13]
    rcx = v10878;

    // 0x180f77a2e: mov rax, qword ptr [rbp - 0xf0]
    rax = v10146;

    // 0x180f77a35: sub rax, r13
    rax = v10882;

    // 0x180f77a38: add rcx, rbx
    rcx = v10880;

    // 0x180f77a3b: sub rax, rbx
    rax = v10884;

    // 0x180f77a3e: sub rax, rdx
    rax = v10900;

    // 0x180f77a41: sub rax, rdi
    rax = v10908;

    // 0x180f77a44: add rdi, rcx
    rdi = v10892;

    // 0x180f77a47: add rdi, rdx
    rdi = v10924;

    // 0x180f77a4a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8739;

    // 0x180f77a52: add rdi, rax
    rdi = v10932;

    // 0x180f77a5c: mov rdx, r8
    rdx = v10865;

    // 0x180f77a6e: add rax, qword ptr [rbp - 0x20]
    rax = v10374;

    // 0x180f77a72: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10405;

    // 0x180f77a76: sub rax, rcx
    rax = v10973;

    // 0x180f77a79: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10472;

    // 0x180f77a80: sub rax, rdi
    rax = v10983;

    // 0x180f77a8f: sub r9, rcx
    r9 = v11005;

    // 0x180f77a92: sub r9, rdi
    r9 = v11013;

    // 0x180f77a95: sub r9, rax
    r9 = v11021;

    // 0x180f77aa0: add r12, qword ptr [rbp - 0x40]
    r12 = v10265;

    // 0x180f77aa4: add r12, rcx
    r12 = v11041;

    // 0x180f77aa7: add r12, rdi
    r12 = v11049;

    // 0x180f77aaa: add r12, rax
    r12 = v11057;

    // 0x180f77aba: add rax, r9
    rax = v11075;

    // 0x180f77ac4: mov rax, qword ptr [rbp - 0xc0]
    rax = v8792;

    // 0x180f77ace: sub rax, r15
    rax = v11104;

    // 0x180f77ad1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10573;

    // 0x180f77ad5: sub rax, rdi
    rax = v11112;

    // 0x180f77ad8: mov r8, qword ptr [rbp - 0x50]
    r8 = v10679;

    // 0x180f77adc: sub rax, r8
    rax = v11122;

    // 0x180f77adf: mov rcx, rax
    rcx = v11132;

    // 0x180f77af6: add rsi, r15
    rsi = v11152;

    // 0x180f77af9: add rsi, rdi
    rsi = v11160;

    // 0x180f77afc: add rsi, r8
    rsi = v11168;

    // 0x180f77b10: add rcx, rax
    rcx = v11186;

    // 0x180f77b1a: sub r10, r11
    r10 = v10727;

    // 0x180f77b27: add r10, rax
    r10 = v11225;

    // 0x180f77b2e: add r14, qword ptr [rbp - 0x48]
    r14 = v10330;

    // 0x180f77b32: add r14, qword ptr [rbp - 0x18]
    r14 = v11239;

    // 0x180f77b36: add r14, qword ptr [rbp - 0x28]
    r14 = v11247;

    // 0x180f77b3a: add r14, r11
    r14 = v11255;

    // 0x180f77b3d: add r14, r10
    r14 = v11263;

    // 0x180f77b54: mov r12, rdx
    r12 = v10965;

    // 0x180f77b5e: pop rbp
    rbp = v2057;

    // 0x1803aa388: mov rsp, r12
    rsp = v11297;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9077;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9547;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9699;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10018;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10117;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10861;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10946;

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
    rax = v11083;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v11341;

    // 0x18014a178: mov rax, rcx
    rax = v11339;

    // 0x18014a185: mov rsi, rcx
    rsi = v11339;

    // 0x18014a188: imul rsi, r11
    rsi = t46;

    // 0x18014a18c: mov rdx, rsi
    rdx = v11447;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t47;

    // 0x18014a193: mov rcx, rsi
    rcx = v11447;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t48;

    // 0x18014a19a: shr rdx, cl
    rdx = t49;

    // 0x18014a19d: xor rdx, rsi
    rdx = t50;

    // 0x18014a1a0: imul rdx, r11
    rdx = t51;

    // 0x18014a1a4: xor rdx, rax
    rdx = t52;

    // 0x18014a1b1: imul rax, rdx
    rax = t53;

    // 0x18014a1bf: xor rcx, rax
    rcx = t54;

    // 0x18014a1d1: imul rdx, rax
    rdx = t55;

    // 0x18014a1df: xor rsi, rdx
    rsi = t56;

    // 0x18014a1e2: mov r11, rcx
    r11 = v11502;

    // 0x18014a1ea: mov rax, r11
    rax = v11532;

    // 0x18014a1ed: mul r10
    rax = t57;
    rdx = t58;

    // 0x18014a1f0: div r8
    rax = t59;
    rdx = t60;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t61;
    *(uint8_t*)0x7fff001fee4e = t62;
    *(uint8_t*)0x7fff001fee4d = t63;
    *(uint8_t*)0x7fff001fee4c = t64;
    *(uint8_t*)0x7fff001fee4b = t65;
    *(uint8_t*)0x7fff001fee4a = t66;
    *(uint8_t*)0x7fff001fee49 = t67;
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
    *(uint8_t*)0x7fff001fee7f = t68;
    *(uint8_t*)0x7fff001fee7e = t69;
    *(uint8_t*)0x7fff001fee7d = t70;
    *(uint8_t*)0x7fff001fee7c = t71;
    *(uint8_t*)0x7fff001fee7b = t72;
    *(uint8_t*)0x7fff001fee7a = t73;
    *(uint8_t*)0x7fff001fee79 = t74;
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
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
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
    *(uint8_t*)0x7fff001feebf = t82;
    *(uint8_t*)0x7fff001feebe = t83;
    *(uint8_t*)0x7fff001feebd = t84;
    *(uint8_t*)0x7fff001feebc = t85;
    *(uint8_t*)0x7fff001feebb = t86;
    *(uint8_t*)0x7fff001feeba = t87;
    *(uint8_t*)0x7fff001feeb9 = t88;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t89;
    *(uint8_t*)0x7fff001feec6 = t90;
    *(uint8_t*)0x7fff001feec5 = t91;
    *(uint8_t*)0x7fff001feec4 = t92;
    *(uint8_t*)0x7fff001feec3 = t93;
    *(uint8_t*)0x7fff001feec2 = t94;
    *(uint8_t*)0x7fff001feec1 = t95;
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
    *(uint8_t*)0x7fff001feee7 = t96;
    *(uint8_t*)0x7fff001feee6 = t97;
    *(uint8_t*)0x7fff001feee5 = t98;
    *(uint8_t*)0x7fff001feee4 = t99;
    *(uint8_t*)0x7fff001feee3 = t100;
    *(uint8_t*)0x7fff001feee2 = t101;
    *(uint8_t*)0x7fff001feee1 = t102;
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
    *(uint8_t*)0x7fff001feeff = t103;
    *(uint8_t*)0x7fff001feefe = t104;
    *(uint8_t*)0x7fff001feefd = t105;
    *(uint8_t*)0x7fff001feefc = t106;
    *(uint8_t*)0x7fff001feefb = t107;
    *(uint8_t*)0x7fff001feefa = t108;
    *(uint8_t*)0x7fff001feef9 = t109;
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
    *(uint8_t*)0x7fff001fef0f = t110;
    *(uint8_t*)0x7fff001fef0e = t111;
    *(uint8_t*)0x7fff001fef0d = t112;
    *(uint8_t*)0x7fff001fef0c = t113;
    *(uint8_t*)0x7fff001fef0b = t114;
    *(uint8_t*)0x7fff001fef0a = t115;
    *(uint8_t*)0x7fff001fef09 = t116;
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
    *(uint8_t*)0x7fff001fef37 = t117;
    *(uint8_t*)0x7fff001fef36 = t118;
    *(uint8_t*)0x7fff001fef35 = t119;
    *(uint8_t*)0x7fff001fef34 = t120;
    *(uint8_t*)0x7fff001fef33 = t121;
    *(uint8_t*)0x7fff001fef32 = t122;
    *(uint8_t*)0x7fff001fef31 = t123;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t124;
    *(uint8_t*)0x7fff001fef66 = t125;
    *(uint8_t*)0x7fff001fef65 = t126;
    *(uint8_t*)0x7fff001fef64 = t127;
    *(uint8_t*)0x7fff001fef63 = t128;
    *(uint8_t*)0x7fff001fef62 = t129;
    *(uint8_t*)0x7fff001fef61 = t130;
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
    *(uint8_t*)0x7fff001fef7f = t131;
    *(uint8_t*)0x7fff001fef7e = t132;
    *(uint8_t*)0x7fff001fef7d = t133;
    *(uint8_t*)0x7fff001fef7c = t134;
    *(uint8_t*)0x7fff001fef7b = t135;
    *(uint8_t*)0x7fff001fef7a = t136;
    *(uint8_t*)0x7fff001fef79 = t137;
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
    *(uint8_t*)0x7fff001fefbf = t138;
    *(uint8_t*)0x7fff001fefbe = t139;
    *(uint8_t*)0x7fff001fefbd = t140;
    *(uint8_t*)0x7fff001fefbc = t141;
    *(uint8_t*)0x7fff001fefbb = t142;
    *(uint8_t*)0x7fff001fefba = t143;
    *(uint8_t*)0x7fff001fefb9 = t144;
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

    // 0x1803d1b8e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181109412: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181109423: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f75f68: push rbp
    *(uint8_t*)0x7fff001fee37 = t138;
    *(uint8_t*)0x7fff001fee36 = t139;
    *(uint8_t*)0x7fff001fee35 = t140;
    *(uint8_t*)0x7fff001fee34 = t141;
    *(uint8_t*)0x7fff001fee33 = t142;
    *(uint8_t*)0x7fff001fee32 = t143;
    *(uint8_t*)0x7fff001fee31 = t144;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f75f73: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180f75f7e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x66;
    *(uint8_t*)0x7fff001fed2e = 0xa5;
    *(uint8_t*)0x7fff001fed2d = 0x10;
    *(uint8_t*)0x7fff001fed2c = 0x36;
    *(uint8_t*)0x7fff001fed2b = 0x5f;
    *(uint8_t*)0x7fff001fed2a = 0x6f;
    *(uint8_t*)0x7fff001fed29 = 0xad;
    *(uint64_t*)0x7fff001fed28 = v2803;

    // 0x180f75f8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t145;
    *(uint8_t*)0x7fff001fed26 = t146;
    *(uint8_t*)0x7fff001fed25 = t147;
    *(uint8_t*)0x7fff001fed24 = t148;
    *(uint8_t*)0x7fff001fed23 = t149;
    *(uint8_t*)0x7fff001fed22 = t150;
    *(uint8_t*)0x7fff001fed21 = t151;
    *(uint64_t*)0x7fff001fed20 = v2816;

    // 0x180f75f9b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t152;
    *(uint8_t*)0x7fff001fed56 = t153;
    *(uint8_t*)0x7fff001fed55 = t154;
    *(uint8_t*)0x7fff001fed54 = t155;
    *(uint8_t*)0x7fff001fed53 = t156;
    *(uint8_t*)0x7fff001fed52 = t157;
    *(uint8_t*)0x7fff001fed51 = t158;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x180f75faa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t159;
    *(uint8_t*)0x7fff001fed4e = t160;
    *(uint8_t*)0x7fff001fed4d = t161;
    *(uint8_t*)0x7fff001fed4c = t162;
    *(uint8_t*)0x7fff001fed4b = t163;
    *(uint8_t*)0x7fff001fed4a = t164;
    *(uint8_t*)0x7fff001fed49 = t165;
    *(uint64_t*)0x7fff001fed48 = v2844;

    // 0x180f75fce: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t166;
    *(uint8_t*)0x7fff001fecf6 = t167;
    *(uint8_t*)0x7fff001fecf5 = t168;
    *(uint8_t*)0x7fff001fecf4 = t169;
    *(uint8_t*)0x7fff001fecf3 = t170;
    *(uint8_t*)0x7fff001fecf2 = t171;
    *(uint8_t*)0x7fff001fecf1 = t172;
    *(uint64_t*)0x7fff001fecf0 = v2857;

    // 0x180f75fdf: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe37b8c8a48dd7845;

    // 0x180f75fe2: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x180f75ff0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe37b8c8a48dd7846;

    // 0x180f7601a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t173;
    *(uint8_t*)0x7fff001fed46 = t174;
    *(uint8_t*)0x7fff001fed45 = t175;
    *(uint8_t*)0x7fff001fed44 = t176;
    *(uint8_t*)0x7fff001fed43 = t177;
    *(uint8_t*)0x7fff001fed42 = t178;
    *(uint8_t*)0x7fff001fed41 = t179;
    *(uint64_t*)0x7fff001fed40 = v2922;

    // 0x180f76029: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2935;

    // 0x180f76038: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t180;
    *(uint8_t*)0x7fff001fed1e = t181;
    *(uint8_t*)0x7fff001fed1d = t182;
    *(uint8_t*)0x7fff001fed1c = t183;
    *(uint8_t*)0x7fff001fed1b = t184;
    *(uint8_t*)0x7fff001fed1a = t185;
    *(uint8_t*)0x7fff001fed19 = t186;
    *(uint64_t*)0x7fff001fed18 = v2948;

    // 0x180f76047: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v2961;

    // 0x180f7605a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2976;

    // 0x180f76076: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f760ae: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v3060;

    // 0x180f760cf: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t187;
    *(uint8_t*)0x7fff001fed06 = t188;
    *(uint8_t*)0x7fff001fed05 = t189;
    *(uint8_t*)0x7fff001fed04 = t190;
    *(uint8_t*)0x7fff001fed03 = t191;
    *(uint8_t*)0x7fff001fed02 = t192;
    *(uint8_t*)0x7fff001fed01 = t193;
    *(uint64_t*)0x7fff001fed00 = v2908;

    // 0x180f760dd: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7 = 0x34;
    *(uint8_t*)0x6 = 0x17;
    *(uint8_t*)0x5 = 0xb7;
    *(uint8_t*)0x4 = 0x9c;
    *(uint8_t*)0x3 = 0xa9;
    *(uint8_t*)0x2 = 0x11;
    *(uint8_t*)0x1 = 0x9a;
    *(uint64_t*)0x0 = v3104;

    // 0x180f7610e: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x180f76125: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x4c;
    *(uint8_t*)0x7fff001fed16 = 0xfc;
    *(uint8_t*)0x7fff001fed15 = 0x55;
    *(uint8_t*)0x7fff001fed14 = 0x62;
    *(uint8_t*)0x7fff001fed13 = 0x29;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0xab;
    *(uint64_t*)0x7fff001fed10 = v3220;

    // 0x180f76139: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x8d;
    *(uint8_t*)0x7fff001fed0a = 0x36;
    *(uint8_t*)0x7fff001fed09 = 0x32;
    *(uint64_t*)0x7fff001fed08 = v3240;

    // 0x180f7614a: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x18032093f = 0x0;
    *(uint8_t*)0x18032093e = 0x0;
    *(uint8_t*)0x18032093d = 0x0;
    *(uint8_t*)0x18032093c = 0x0;
    *(uint8_t*)0x18032093b = 0x8d;
    *(uint8_t*)0x18032093a = 0x36;
    *(uint8_t*)0x180320939 = 0x32;
    *(uint64_t*)0x180320938 = v3240;

    // 0x180f76199: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x180320947 = 0x0;
    *(uint8_t*)0x180320946 = 0x0;
    *(uint8_t*)0x180320945 = 0x0;
    *(uint8_t*)0x180320944 = 0x0;
    *(uint8_t*)0x180320943 = 0x69;
    *(uint8_t*)0x180320942 = 0x61;
    *(uint8_t*)0x180320941 = 0x76;
    *(uint64_t*)0x180320940 = v3330;

    // 0x180f761aa: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x180f761b5: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x180f76219: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t194;
    *(uint8_t*)0x7fff001fedc6 = t195;
    *(uint8_t*)0x7fff001fedc5 = t196;
    *(uint8_t*)0x7fff001fedc4 = t197;
    *(uint8_t*)0x7fff001fedc3 = t198;
    *(uint8_t*)0x7fff001fedc2 = t199;
    *(uint8_t*)0x7fff001fedc1 = t200;
    *(uint64_t*)0x7fff001fedc0 = v2974;

    // 0x180f76228: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x34;
    *(uint8_t*)0x7fff001fecfe = 0x17;
    *(uint8_t*)0x7fff001fecfd = 0xb7;
    *(uint8_t*)0x7fff001fecfc = 0x9c;
    *(uint8_t*)0x7fff001fecfb = 0xa9;
    *(uint8_t*)0x7fff001fecfa = 0x11;
    *(uint8_t*)0x7fff001fecf9 = 0x9a;
    *(uint64_t*)0x7fff001fecf8 = v3517;

    // 0x180f7629f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc279a366ffe2d6b;

    // 0x180f762da: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3453;

    // 0x180f762eb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaa187c76b068b41f;

    // 0x180f76302: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3661;

    // 0x180f76332: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69727d8d502f5c03;

    // 0x180f76344: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3416;

    // 0x180f7636c: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xfc;
    *(uint64_t*)0x7fff001fed58 = v3394;

    // 0x180f76387: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3534;

    // 0x180f76396: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3948;

    // 0x180f76409: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d558910ad27f0b8;

    // 0x180f7644a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d179e8f51bd2e35;

    // 0x180f76487: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe07cc312bddce016;

    // 0x180f764aa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4277;

    // 0x180f7654c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4f99f3bd5a3f8cc9;

    // 0x180f7658c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4dfdcb588e16baf3;

    // 0x180f7659f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4339;

    // 0x180f765cf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2272e8677d27c8a;

    // 0x180f7663e: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4723;

    // 0x180f766ae: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeaf19d1783251e97;

    // 0x180f766ed: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e2accf56392fd3e;

    // 0x180f7672e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ccbe33bbe194d4f;

    // 0x180f76802: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe5215355d5f14f2a;

    // 0x180f76816: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5128;

    // 0x180f76846: cmp r8, rax
    *(bytes<0>*)<sym> = 0x991648f81de2f64a;

    // 0x180f76886: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7e891d71f3f01383;

    // 0x180f76924: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t201;
    *(uint8_t*)0x7fff001fed76 = t202;
    *(uint8_t*)0x7fff001fed75 = t203;
    *(uint8_t*)0x7fff001fed74 = t204;
    *(uint8_t*)0x7fff001fed73 = t205;
    *(uint8_t*)0x7fff001fed72 = t206;
    *(uint8_t*)0x7fff001fed71 = t207;
    *(uint64_t*)0x7fff001fed70 = v5587;

    // 0x180f76938: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5608;

    // 0x180f7694f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5638;

    // 0x180f769ee: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5757;

    // 0x180f76a06: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5855;

    // 0x180f76a50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x88cc68fc4003fbd5;

    // 0x180f76a8f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6024;

    // 0x180f76adf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x14f25cd17e61ae05;

    // 0x180f76ae5: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180f76aeb: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f76b2c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6217;

    // 0x180f76b6c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7cdb6e6996263568;

    // 0x180f76be5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2426cc8eccaad50;

    // 0x180f76beb: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180f76c02: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5986;

    // 0x180f76c2b: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v6053;

    // 0x180f76c42: cmp r15, rax
    *(bytes<0>*)<sym> = 0x89c5c54cefe10a8d;

    // 0x180f76c49: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x180f76c89: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8cc2d4e308ba988b;

    // 0x180f76c90: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180f76cc3: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v6364;

    // 0x180f76cd7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2164ffb728675b33;

    // 0x180f76cde: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180f76cef: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v6172;

    // 0x180f76d28: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x13a19a9598e20f74;

    // 0x180f76d2e: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180f76d6d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x564ed3af646a98ca;

    // 0x180f76d74: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180f76db0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x88d86fd23ca9f140;

    // 0x180f76db6: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180f76edc: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7333;

    // 0x180f76ee6: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x28;
    *(uint8_t*)0x7fff001fedc6 = 0x11;
    *(uint8_t*)0x7fff001fedc5 = 0xb6;
    *(uint8_t*)0x7fff001fedc4 = 0x97;
    *(uint8_t*)0x7fff001fedc3 = 0x83;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0xc4;
    *(uint64_t*)0x7fff001fedc0 = v7348;

    // 0x180f76f3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc7f93b450c65057;

    // 0x180f76f73: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7513;

    // 0x180f76fbb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7603;

    // 0x180f76fdf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5dc9fa62c1de6c69;

    // 0x180f77022: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2fcf9f2395e20225;

    // 0x180f77062: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x692d1e7e2a336a60;

    // 0x180f7709b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7864;

    // 0x180f770a9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xfa;
    *(uint8_t*)0x7fff001fed6e = 0x90;
    *(uint8_t*)0x7fff001fed6d = 0xe2;
    *(uint8_t*)0x7fff001fed6c = 0xd;
    *(uint8_t*)0x7fff001fed6b = 0x1;
    *(uint8_t*)0x7fff001fed6a = 0xc2;
    *(uint8_t*)0x7fff001fed69 = 0x78;
    *(uint64_t*)0x7fff001fed68 = v7893;

    // 0x180f770fa: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x58;
    *(uint8_t*)0x7fff001fed66 = 0xb1;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0xc2;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0xc9;
    *(uint8_t*)0x7fff001fed61 = 0xfc;
    *(uint64_t*)0x7fff001fed60 = v7990;

    // 0x180f7714f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x7;
    *(uint8_t*)0x7fff001fedce = 0x75;
    *(uint8_t*)0x7fff001fedcd = 0x8f;
    *(uint8_t*)0x7fff001fedcc = 0x69;
    *(uint8_t*)0x7fff001fedcb = 0xc4;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0x28;
    *(uint64_t*)0x7fff001fedc8 = v8091;

    // 0x180f771d3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x14;
    *(uint8_t*)0x7fff001fed7e = 0x16;
    *(uint8_t*)0x7fff001fed7d = 0x46;
    *(uint8_t*)0x7fff001fed7c = 0x51;
    *(uint8_t*)0x7fff001fed7b = 0xb6;
    *(uint8_t*)0x7fff001fed7a = 0x9;
    *(uint8_t*)0x7fff001fed79 = 0x41;
    *(uint64_t*)0x7fff001fed78 = v8256;

    // 0x180f771e4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8275;

    // 0x180f7720e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8342;

    // 0x180f77289: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8488;

    // 0x180f772a0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa70a6714bba0eb4c;

    // 0x180f772e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe516625e984a296c;

    // 0x180f77325: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7010fff244355663;

    // 0x180f7733a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8687;

    // 0x180f7735f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8708;

    // 0x180f773a2: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x19;
    *(uint8_t*)0x7fff001fed76 = 0xd9;
    *(uint8_t*)0x7fff001fed75 = 0xb9;
    *(uint8_t*)0x7fff001fed74 = 0x9;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0xa;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8792;

    // 0x180f773e5: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8739;

    // 0x180f773f3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0x58;
    *(uint8_t*)0x7fff001fed85 = 0xa2;
    *(uint8_t*)0x7fff001fed84 = 0xa2;
    *(uint8_t*)0x7fff001fed83 = 0xcb;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0x22;
    *(uint64_t*)0x7fff001fed80 = v8913;

    // 0x180f77401: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8704;

    // 0x180f77416: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8959;

    // 0x180f77441: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = 0x7;
    *(uint8_t*)0x7fff001fee46 = 0x58;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0xcb;
    *(uint8_t*)0x7fff001fee42 = 0x8a;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v8921;

    // 0x180f77473: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9077;

    // 0x180f774d2: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9183;

    // 0x180f775f0: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v9547;

    // 0x180f7765b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9675;

    // 0x180f77670: lea esi, [r11 + r8]
    *(bytes<0>*)<sym> = t215;

    // 0x180f77674: and esi, 0x7fffffff
    *(bytes<0>*)<sym> = t216;

    // 0x180f77683: cmp r8d, esi
    *(bytes<0>*)<sym> = t217;

    // 0x180f7768a: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x8d;
    *(uint8_t*)0x7fff001feec2 = 0x36;
    *(uint8_t*)0x7fff001feec1 = 0x32;
    *(uint64_t*)0x7fff001feec0 = v9699;

    // 0x180f77691: add edx, edi
    *(bytes<0>*)<sym> = t218;

    // 0x180f776a4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t219;

    // 0x180f776c0: movzx ecx, dil
    *(bytes<0>*)<sym> = t220;
    *(bytes<0>*)<sym> = t221;

    // 0x180f7774e: mov qword ptr [rdi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t222;
    *(uint8_t*)0x7fff001feee6 = t223;
    *(uint8_t*)0x7fff001feee5 = t224;
    *(uint8_t*)0x7fff001feee4 = t225;
    *(uint8_t*)0x7fff001feee3 = t226;
    *(uint8_t*)0x7fff001feee2 = t227;
    *(uint8_t*)0x7fff001feee1 = t228;
    *(uint64_t*)0x7fff001feee0 = v10018;

    // 0x180f77795: mov qword ptr [rdi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x34;
    *(uint8_t*)0x7fff001fef0e = 0x17;
    *(uint8_t*)0x7fff001fef0d = 0xb7;
    *(uint8_t*)0x7fff001fef0c = 0x9c;
    *(uint8_t*)0x7fff001fef0b = 0xa9;
    *(uint8_t*)0x7fff001fef0a = 0x11;
    *(uint8_t*)0x7fff001fef09 = 0x9a;
    *(uint64_t*)0x7fff001fef08 = v10117;

    // 0x180f777c1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x8b;
    *(uint8_t*)0x7fff001fed46 = 0x2e;
    *(uint8_t*)0x7fff001fed45 = 0xb9;
    *(uint8_t*)0x7fff001fed44 = 0x7d;
    *(uint8_t*)0x7fff001fed43 = 0x79;
    *(uint8_t*)0x7fff001fed42 = 0x81;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v10146;

    // 0x180f77811: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10212;

    // 0x180f7784c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xa0;
    *(uint8_t*)0x7fff001fed36 = 0xfe;
    *(uint8_t*)0x7fff001fed35 = 0x2c;
    *(uint8_t*)0x7fff001fed34 = 0x3e;
    *(uint8_t*)0x7fff001fed33 = 0x81;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0x5d;
    *(uint64_t*)0x7fff001fed30 = v10274;

    // 0x180f77853: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x5f;
    *(uint8_t*)0x7fff001fedf6 = 0x1;
    *(uint8_t*)0x7fff001fedf5 = 0xd3;
    *(uint8_t*)0x7fff001fedf4 = 0xc1;
    *(uint8_t*)0x7fff001fedf3 = 0x7e;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xa2;
    *(uint64_t*)0x7fff001fedf0 = v10265;

    // 0x180f778b5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x7f;
    *(uint8_t*)0x7fff001fee12 = 0x49;
    *(uint8_t*)0x7fff001fee11 = 0xb9;
    *(uint64_t*)0x7fff001fee10 = v10374;

    // 0x180f778bd: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10405;

    // 0x180f778f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10472;

    // 0x180f7793a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10573;

    // 0x180f77968: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10626;

    // 0x180f7798c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10679;

    // 0x180f779a4: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10712;

    // 0x180f77a1c: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t229;
    *(uint8_t*)0x7fff001fef36 = t230;
    *(uint8_t*)0x7fff001fef35 = t231;
    *(uint8_t*)0x7fff001fef34 = t232;
    *(uint8_t*)0x7fff001fef33 = t233;
    *(uint8_t*)0x7fff001fef32 = t234;
    *(uint8_t*)0x7fff001fef31 = t235;
    *(uint64_t*)0x7fff001fef30 = v10861;

    // 0x180f77a55: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10946;

    // 0x180f77abd: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v11083;

    // 0x180f77b13: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x34;
    *(uint8_t*)0x7fff001fefde = 0x7a;
    *(uint8_t*)0x7fff001fefdd = 0x4d;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0xba;
    *(uint8_t*)0x7fff001fefda = 0x1c;
    *(uint8_t*)0x7fff001fefd9 = 0xb1;
    *(uint64_t*)0x7fff001fefd8 = v11198;

    // 0x1803aa38b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa390;

    // 0x1803aa398: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa39d;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t236;
    *(uint8_t*)0x7fff001feff6 = t237;
    *(uint8_t*)0x7fff001feff5 = t238;
    *(uint8_t*)0x7fff001feff4 = t239;
    *(uint8_t*)0x7fff001feff3 = t240;
    *(uint8_t*)0x7fff001feff2 = t241;
    *(uint8_t*)0x7fff001feff1 = t242;
    *(uint64_t*)0x7fff001feff0 = v11367;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t243;
    *(uint8_t*)0x7fff001fefee = t244;
    *(uint8_t*)0x7fff001fefed = t245;
    *(uint8_t*)0x7fff001fefec = t246;
    *(uint8_t*)0x7fff001fefeb = t247;
    *(uint8_t*)0x7fff001fefea = t248;
    *(uint8_t*)0x7fff001fefe9 = t249;
    *(uint64_t*)0x7fff001fefe8 = v11325;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t250;
    *(uint8_t*)0x7fff001fefe6 = t251;
    *(uint8_t*)0x7fff001fefe5 = t252;
    *(uint8_t*)0x7fff001fefe4 = t253;
    *(uint8_t*)0x7fff001fefe3 = t254;
    *(uint8_t*)0x7fff001fefe2 = t255;
    *(uint8_t*)0x7fff001fefe1 = t256;
    *(uint64_t*)0x7fff001fefe0 = v11359;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v11353;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t257;
```
