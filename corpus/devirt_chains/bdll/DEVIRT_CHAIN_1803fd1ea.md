# Devirtualized pseudocode — chain bdll_1803fd1ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd1ea` |
| seed | `0x406e588127839759` |
| insns_emulated | `1012` |
| expected_insns | `920` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 1165 |
| stmts after lifting | 2063 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xea678764cfb82bc3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3566 - v3568)
    t3 = (v2809 - v4166)
    t4 = (v4168 - v4195)
    t5 = (v4210 + v4202)
    t6 = (v4195 + v4166)
    t7 = -(v6202)
    t8 = (v6491 + v6202)
    t9 = (v6503 - v6495)
   t10 = (v6521 - v6495)
   t11 = (v6644 - v6626)
   t12 = (v6646 - v6617)
   t13 = (v6662 + v6654)
   t14 = (v6681 - v6683)
   t15 = (v6726 + v6636)
   t16 = (v6636 - v6683)
   t17 = (v6817 - v6809)
   t18 = (v6829 + v6837)
   t19 = (v6989 - v6626)
   t20 = (v6991 - v6849)
   t21 = (v7009 + v7007)
   t22 = (v6860 + v7019)
   t23 = (v7112 - v7066)
   t24 = (v7126 - v7066)
   t25 = (v7572 * v7570)
   t26 = (v7578 >> 0x20)
   t27 = (v7587 >> 0x3c)
   t28 = (v7580 >> (zext<64>(extract<7:0>(v7589)) & 0x3f))
   t29 = (v7596 ^ v7574)
   t30 = (v7603 * v7570)
   t31 = (v7610 ^ v7568)
   t32 = (v7621 * v7614)
   t33 = (v7627 ^ v7623)
   t34 = (v7614 * v7644)
   t35 = (v7650 ^ v7646)
   t36 = (v7669 * v7566)
   t37 = extract<127:64>((zext<?>(v7669) * 0x6b442083))
   t38 = extract<63:0>(bvudiv(concat(v7672, v7671), zext<?>(v7458)))
   t39 = extract<63:0>(bvurem(concat(v7672, v7671), zext<?>(v7458)))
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
  t124 = extract<63:56>(v2805)
  t125 = extract<55:48>(v2805)
  t126 = extract<47:40>(v2805)
  t127 = extract<39:32>(v2805)
  t128 = extract<31:24>(v2805)
  t129 = extract<23:16>(v2805)
  t130 = extract<15:8>(v2805)
  t131 = extract<63:56>(v2932)
  t132 = extract<55:48>(v2932)
  t133 = extract<47:40>(v2932)
  t134 = extract<39:32>(v2932)
  t135 = extract<31:24>(v2932)
  t136 = extract<23:16>(v2932)
  t137 = extract<15:8>(v2932)
  t138 = extract<63:56>(v2955)
  t139 = extract<55:48>(v2955)
  t140 = extract<47:40>(v2955)
  t141 = extract<39:32>(v2955)
  t142 = extract<31:24>(v2955)
  t143 = extract<23:16>(v2955)
  t144 = extract<15:8>(v2955)
  t145 = extract<63:56>(v3018)
  t146 = extract<55:48>(v3018)
  t147 = extract<47:40>(v3018)
  t148 = extract<39:32>(v3018)
  t149 = extract<31:24>(v3018)
  t150 = extract<23:16>(v3018)
  t151 = extract<15:8>(v3018)
  t152 = extract<63:56>(v3031)
  t153 = extract<55:48>(v3031)
  t154 = extract<47:40>(v3031)
  t155 = extract<39:32>(v3031)
  t156 = extract<31:24>(v3031)
  t157 = extract<23:16>(v3031)
  t158 = extract<15:8>(v3031)
  t159 = extract<63:56>(v3044)
  t160 = extract<55:48>(v3044)
  t161 = extract<47:40>(v3044)
  t162 = extract<39:32>(v3044)
  t163 = extract<31:24>(v3044)
  t164 = extract<23:16>(v3044)
  t165 = extract<15:8>(v3044)
  t166 = extract<63:56>(v3057)
  t167 = extract<55:48>(v3057)
  t168 = extract<47:40>(v3057)
  t169 = extract<39:32>(v3057)
  t170 = extract<31:24>(v3057)
  t171 = extract<23:16>(v3057)
  t172 = extract<15:8>(v3057)
  t173 = extract<63:56>(v3083)
  t174 = extract<55:48>(v3083)
  t175 = extract<47:40>(v3083)
  t176 = extract<39:32>(v3083)
  t177 = extract<31:24>(v3083)
  t178 = extract<23:16>(v3083)
  t179 = extract<15:8>(v3083)
  t180 = extract<63:56>(v3109)
  t181 = extract<55:48>(v3109)
  t182 = extract<47:40>(v3109)
  t183 = extract<39:32>(v3109)
  t184 = extract<31:24>(v3109)
  t185 = extract<23:16>(v3109)
  t186 = extract<15:8>(v3109)
  t187 = extract<63:56>(v3122)
  t188 = extract<55:48>(v3122)
  t189 = extract<47:40>(v3122)
  t190 = extract<39:32>(v3122)
  t191 = extract<31:24>(v3122)
  t192 = extract<23:16>(v3122)
  t193 = extract<15:8>(v3122)
  t194 = extract<63:56>(v3148)
  t195 = extract<55:48>(v3148)
  t196 = extract<47:40>(v3148)
  t197 = extract<39:32>(v3148)
  t198 = extract<31:24>(v3148)
  t199 = extract<23:16>(v3148)
  t200 = extract<15:8>(v3148)
  t201 = extract<63:56>(v6581)
  t202 = extract<55:48>(v6581)
  t203 = extract<47:40>(v6581)
  t204 = extract<39:32>(v6581)
  t205 = extract<31:24>(v6581)
  t206 = extract<23:16>(v6581)
  t207 = extract<15:8>(v6581)
  t208 = extract<63:56>(v6788)
  t209 = extract<55:48>(v6788)
  t210 = extract<47:40>(v6788)
  t211 = extract<39:32>(v6788)
  t212 = extract<31:24>(v6788)
  t213 = extract<23:16>(v6788)
  t214 = extract<15:8>(v6788)
  t215 = extract<63:56>(v7023)
  t216 = extract<55:48>(v7023)
  t217 = extract<47:40>(v7023)
  t218 = extract<39:32>(v7023)
  t219 = extract<31:24>(v7023)
  t220 = extract<23:16>(v7023)
  t221 = extract<15:8>(v7023)
  t222 = extract<63:56>(v6730)
  t223 = extract<55:48>(v6730)
  t224 = extract<47:40>(v6730)
  t225 = extract<39:32>(v6730)
  t226 = extract<31:24>(v6730)
  t227 = extract<23:16>(v6730)
  t228 = extract<15:8>(v6730)
  t229 = extract<63:56>(v7494)
  t230 = extract<55:48>(v7494)
  t231 = extract<47:40>(v7494)
  t232 = extract<39:32>(v7494)
  t233 = extract<31:24>(v7494)
  t234 = extract<23:16>(v7494)
  t235 = extract<15:8>(v7494)
  t236 = extract<63:56>(v7452)
  t237 = extract<55:48>(v7452)
  t238 = extract<47:40>(v7452)
  t239 = extract<39:32>(v7452)
  t240 = extract<31:24>(v7452)
  t241 = extract<23:16>(v7452)
  t242 = extract<15:8>(v7452)
  t243 = extract<63:56>(v7486)
  t244 = extract<55:48>(v7486)
  t245 = extract<47:40>(v7486)
  t246 = extract<39:32>(v7486)
  t247 = extract<31:24>(v7486)
  t248 = extract<23:16>(v7486)
  t249 = extract<15:8>(v7486)
  t250 = (v7480 & v7629)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18140fc49: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806a7472: mov rbp, rsp
    rbp = v2770;

    // 0x1806a747c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806a7487: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1806a748f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1806a749e: mov rdx, r8
    rdx = v2809;

    // 0x1806a74a1: sub rdx, r9
    rdx = t1;

    // 0x1806a74cf: mov rcx, rsi
    rcx = v2863;

    // 0x1806a74fa: mov r11, rsi
    r11 = v2909;

    // 0x1806a7511: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806a752a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806a7541: mov r13, r11
    r13 = v2911;

    // 0x1806a7548: or rax, rcx
    rax = v2865;

    // 0x1806a754f: mov rcx, rax
    rcx = v2992;

    // 0x1806a7556: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1806a755b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806a7567: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806a7576: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1806a7585: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1806a7594: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806a75a3: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1806a75c1: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1806a75d0: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1806a75df: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1806a75eb: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1806a7605: mov r10, r14
    r10 = v3161;

    // 0x1806a7612: mov r11, r14
    r11 = v3161;

    // 0x1806a7624: or r11, rbx
    r11 = v3176;

    // 0x1806a7627: mov r10, r8
    r10 = v2809;

    // 0x1806a762d: mov rbx, r10
    rbx = v3224;

    // 0x1806a764e: mov rdx, r14
    rdx = v3161;

    // 0x1806a7667: or r9, rdx
    r9 = v3262;

    // 0x1806a766a: mov rdx, r14
    rdx = v3161;

    // 0x1806a768e: add rax, rdx
    rax = v3360;

    // 0x1806a7691: lea r9, [rbx + r11]
    r9 = v3215;

    // 0x1806a7695: sub rax, rbx
    rax = v3375;

    // 0x1806a7698: sub r10, rbx
    r10 = v3224;

    // 0x1806a769f: add r9, rax
    r9 = v3383;

    // 0x1806a76a2: sub r10, rax
    r10 = v3393;

    // 0x1806a76e3: mov r13, r15
    r13 = v2930;

    // 0x1806a76e6: add rdx, r11
    rdx = v3467;

    // 0x1806a76e9: mov r12, qword ptr [rbp - 0x20]
    r12 = v2863;

    // 0x1806a7712: mov r10, rdx
    r10 = v3508;

    // 0x1806a772a: mov rax, r8
    rax = v2809;

    // 0x1806a772d: mov r15, qword ptr [rbp - 0x88]
    r15 = v3044;

    // 0x1806a7734: sub rax, r15
    rax = t2;

    // 0x1806a7753: add rdx, r9
    rdx = v3588;

    // 0x1806a7767: mov r10, r8
    r10 = v2809;

    // 0x1806a776d: mov rax, r10
    rax = v3637;

    // 0x1806a7780: mov rax, r9
    rax = v3657;

    // 0x1806a7783: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2911;

    // 0x1806a779b: sub rdx, rax
    rdx = v3682;

    // 0x1806a77ab: sub r9, rax
    r9 = v3657;

    // 0x1806a77b5: add r11, rax
    r11 = v3716;

    // 0x1806a77bc: sub r9, rbx
    r9 = v3708;

    // 0x1806a77bf: add r11, rbx
    r11 = v3735;

    // 0x1806a77c6: add r11, r9
    r11 = v3755;

    // 0x1806a77fb: mov rax, rdx
    rax = v3814;

    // 0x1806a7816: add rax, rdx
    rax = v3841;

    // 0x1806a7855: add r11, rax
    r11 = v3883;

    // 0x1806a7889: sub rax, rdx
    rax = v3969;

    // 0x1806a789c: add r11, rdx
    r11 = v3995;

    // 0x1806a78a3: mov rsi, r12
    rsi = v3489;

    // 0x1806a78a6: add r11, r9
    r11 = v4003;

    // 0x1806a78b6: mov rax, qword ptr [rbp - 0x28]
    rax = v3135;

    // 0x1806a78ca: mov rax, r9
    rax = v4046;

    // 0x1806a78e1: sub rdx, rax
    rdx = v4069;

    // 0x1806a78f1: sub r9, rax
    r9 = v4046;

    // 0x1806a78f4: add rax, rbx
    rax = v4027;

    // 0x1806a78fb: sub r9, r12
    r9 = v4095;

    // 0x1806a78fe: add rax, r12
    rax = v4103;

    // 0x1806a7912: add rdx, r9
    rdx = v4133;

    // 0x1806a7923: mov r15, qword ptr [rbp - 0x30]
    r15 = v3148;

    // 0x1806a7927: sub r8, r15
    r8 = t3;

    // 0x1806a792a: mov rax, qword ptr [rbp - 0x10]
    rax = v2992;

    // 0x1806a7943: sub r8, r11
    r8 = t4;

    // 0x1806a7950: add r9, r8
    r9 = t5;

    // 0x1806a7953: mov rax, r9
    rax = v4212;

    // 0x1806a796a: sub rcx, rax
    rcx = v4235;

    // 0x1806a797a: sub r9, rax
    r9 = v4212;

    // 0x1806a797d: add r11, r15
    r11 = t6;

    // 0x1806a7980: mov r8, r15
    r8 = v4166;

    // 0x1806a7983: add r11, rax
    r11 = v4269;

    // 0x1806a7986: mov r15, r13
    r15 = v3479;

    // 0x1806a7991: sub r9, rdx
    r9 = v4261;

    // 0x1806a7994: add r11, rdx
    r11 = v4279;

    // 0x1806a799b: add r11, r9
    r11 = v4312;

    // 0x1806a79c4: imul rax, rcx
    rax = v4351;

    // 0x1806a79d9: mov r15, qword ptr [rbp - 0x28]
    r15 = v3135;

    // 0x1806a79dd: mov rax, r15
    rax = v4392;

    // 0x1806a79e0: xor rax, r9
    rax = v4390;

    // 0x1806a79e7: mov rcx, rax
    rcx = v4403;

    // 0x1806a79ee: mov rdx, rax
    rdx = v4403;

    // 0x1806a79fb: mov rsi, rdx
    rsi = v4432;

    // 0x1806a7a08: mov rdx, r15
    rdx = v4392;

    // 0x1806a7a0b: xor rdx, rax
    rdx = v4441;

    // 0x1806a7a12: mov rcx, rdx
    rcx = v4452;

    // 0x1806a7a19: mov r10, rdx
    r10 = v4452;

    // 0x1806a7a38: mov rdx, r15
    rdx = v4392;

    // 0x1806a7a3b: xor rdx, rax
    rdx = v4496;

    // 0x1806a7a42: mov rcx, rdx
    rcx = v4507;

    // 0x1806a7a49: mov r9, rdx
    r9 = v4507;

    // 0x1806a7a74: mov rdx, r15
    rdx = v4392;

    // 0x1806a7a77: xor rdx, rax
    rdx = v4563;

    // 0x1806a7a7e: mov rcx, rdx
    rcx = v4574;

    // 0x1806a7a85: mov r9, rdx
    r9 = v4574;

    // 0x1806a7ad1: mov rdx, r15
    rdx = v4392;

    // 0x1806a7ad4: xor rdx, rax
    rdx = v4674;

    // 0x1806a7adb: mov rcx, rdx
    rcx = v4685;

    // 0x1806a7ae2: mov r12, rdx
    r12 = v4685;

    // 0x1806a7b03: mov rax, qword ptr [rbp - 0x10]
    rax = v4178;

    // 0x1806a7b07: mov rax, qword ptr [rax + r8]
    rax = v3607;

    // 0x1806a7b3d: mov rsi, rax
    rsi = v4780;

    // 0x1806a7b4e: mov r10, r12
    r10 = v4774;

    // 0x1806a7b51: xor r10, r9
    r10 = v4800;

    // 0x1806a7b58: mov rcx, r10
    rcx = v4811;

    // 0x1806a7b5f: mov rax, r10
    rax = v4811;

    // 0x1806a7b73: mov r8, r12
    r8 = v4774;

    // 0x1806a7b76: xor r8, rdx
    r8 = v4840;

    // 0x1806a7b7d: mov rcx, r8
    rcx = v4851;

    // 0x1806a7b84: mov r11, r8
    r11 = v4851;

    // 0x1806a7bac: mov r11, rcx
    r11 = v4911;

    // 0x1806a7bbd: mov r8, r12
    r8 = v4774;

    // 0x1806a7bc0: xor r8, rdx
    r8 = v4931;

    // 0x1806a7bc7: mov rcx, r8
    rcx = v4942;

    // 0x1806a7bce: mov r9, r8
    r9 = v4942;

    // 0x1806a7bfa: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2911;

    // 0x1806a7c0d: sub r10, rbx
    r10 = v5024;

    // 0x1806a7c1e: mov rcx, r11
    rcx = v4918;

    // 0x1806a7c34: mov r9, r12
    r9 = v4774;

    // 0x1806a7c3e: xor r9, r8
    r9 = v5069;

    // 0x1806a7c45: mov rcx, r9
    rcx = v5091;

    // 0x1806a7c4c: mov r11, r9
    r11 = v5091;

    // 0x1806a7c7b: mov r11, rsi
    r11 = v5153;

    // 0x1806a7c8f: mov r8, r12
    r8 = v4774;

    // 0x1806a7c92: xor r8, rdx
    r8 = v5173;

    // 0x1806a7c99: mov rcx, r8
    rcx = v5184;

    // 0x1806a7ca0: mov r9, r8
    r9 = v5184;

    // 0x1806a7cb4: add r10, rbx
    r10 = v5009;

    // 0x1806a7cb7: sub r9, r10
    r9 = v5224;

    // 0x1806a7cd5: mov r8, r14
    r8 = v3161;

    // 0x1806a7cd8: xor r8, rdx
    r8 = v5261;

    // 0x1806a7cdf: mov rcx, r8
    rcx = v5272;

    // 0x1806a7ce6: mov r11, r8
    r11 = v5272;

    // 0x1806a7cf0: add rsi, r10
    rsi = v5231;

    // 0x1806a7d04: mov r8, r14
    r8 = v3161;

    // 0x1806a7d07: xor r8, rdx
    r8 = v5320;

    // 0x1806a7d0e: mov rcx, r8
    rcx = v5331;

    // 0x1806a7d15: mov r10, r8
    r10 = v5331;

    // 0x1806a7d40: mov r8, r14
    r8 = v3161;

    // 0x1806a7d43: xor r8, rdx
    r8 = v5387;

    // 0x1806a7d4a: mov rcx, r8
    rcx = v5398;

    // 0x1806a7d51: mov r11, r8
    r11 = v5398;

    // 0x1806a7d72: mov r12, rdi
    r12 = v2807;

    // 0x1806a7d84: mov rax, qword ptr [rbp - 0x40]
    rax = v3479;

    // 0x1806a7d94: sub rbx, rsi
    rbx = v5491;

    // 0x1806a7db7: mov r9, r14
    r9 = v3161;

    // 0x1806a7dba: xor r9, r8
    r9 = v5534;

    // 0x1806a7dc1: mov rcx, r9
    rcx = v5545;

    // 0x1806a7dc8: mov r11, r9
    r11 = v5545;

    // 0x1806a7e04: xor r14, rdx
    r14 = v5626;

    // 0x1806a7e0b: mov rcx, r14
    rcx = v5635;

    // 0x1806a7e12: mov r8, r14
    r8 = v5635;

    // 0x1806a7e26: sub r8, rsi
    r8 = v5675;

    // 0x1806a7e29: sub r8, rbx
    r8 = v5682;

    // 0x1806a7e43: mov rdx, r15
    rdx = v4392;

    // 0x1806a7e46: xor rdx, r9
    rdx = v5708;

    // 0x1806a7e4d: mov rcx, rdx
    rcx = v5719;

    // 0x1806a7e54: mov r8, rdx
    r8 = v5719;

    // 0x1806a7e6b: mov r11, r15
    r11 = v4392;

    // 0x1806a7e6e: xor r11, rdi
    r11 = v5755;

    // 0x1806a7e75: mov rcx, r11
    rcx = v5766;

    // 0x1806a7e7c: mov rdx, r11
    rdx = v5766;

    // 0x1806a7e9e: mov r9, r15
    r9 = v4392;

    // 0x1806a7ea1: xor r9, rdi
    r9 = v5817;

    // 0x1806a7ea8: mov rcx, r9
    rcx = v5828;

    // 0x1806a7eaf: mov r11, r9
    r11 = v5828;

    // 0x1806a7ee4: mov rax, qword ptr [rbp - 0x20]
    rax = v2863;

    // 0x1806a7eef: add r8, rsi
    r8 = v5301;

    // 0x1806a7efc: sub r11, r8
    r11 = v5918;

    // 0x1806a7f1f: mov rax, r15
    rax = v4392;

    // 0x1806a7f22: xor rax, r9
    rax = v5961;

    // 0x1806a7f29: mov rcx, rax
    rcx = v5972;

    // 0x1806a7f30: mov r14, rax
    r14 = v5972;

    // 0x1806a7f5f: mov r14, rcx
    r14 = v6035;

    // 0x1806a7f6c: mov rdi, r15
    rdi = v4392;

    // 0x1806a7f6f: xor rdi, rax
    rdi = v6044;

    // 0x1806a7f76: mov rcx, rdi
    rcx = v6055;

    // 0x1806a7f7d: mov r9, rdi
    r9 = v6055;

    // 0x1806a7f91: sub r9, rsi
    r9 = v6095;

    // 0x1806a7f94: sub r9, rbx
    r9 = v6102;

    // 0x1806a7f97: sub r9, r10
    r9 = v6110;

    // 0x1806a7f9a: sub r9, r11
    r9 = v6118;

    // 0x1806a7faa: add r8, qword ptr [rbp - 0x90]
    r8 = v2792;

    // 0x1806a7fb1: add r8, r11
    r8 = v6144;

    // 0x1806a7fc5: mov rdi, r14
    rdi = v6042;

    // 0x1806a7fc8: add rcx, rax
    rcx = v6162;

    // 0x1806a7fd6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3057;

    // 0x1806a7fdd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4759;

    // 0x1806a7fe1: sub rsi, rcx
    rsi = t7;

    // 0x1806a8011: add r8, r9
    r8 = v6242;

    // 0x1806a8014: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5034;

    // 0x1806a8023: sub r9, r8
    r9 = v6238;

    // 0x1806a8030: add r8, r9
    r8 = v6277;

    // 0x1806a8033: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5153;

    // 0x1806a8042: or r13, rdx
    r13 = v6252;

    // 0x1806a8045: mov rdx, r15
    rdx = v4392;

    // 0x1806a8062: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4774;

    // 0x1806a807e: mov rax, qword ptr [rbp - 0x60]
    rax = v3814;

    // 0x1806a8082: sub rax, r11
    rax = v6380;

    // 0x1806a8085: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5501;

    // 0x1806a8098: mov rax, qword ptr [rbp - 0x68]
    rax = v3547;

    // 0x1806a809c: sub rax, r13
    rax = v6411;

    // 0x1806a80a7: sub r9, r8
    r9 = v6269;

    // 0x1806a80b4: add rax, r9
    rax = v6444;

    // 0x1806a80ca: imul rsi, rax
    rsi = v6206;

    // 0x1806a80ce: add rsi, rcx
    rsi = t8;

    // 0x1806a80d1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2955;

    // 0x1806a80d8: sub rcx, rsi
    rcx = t9;

    // 0x1806a80db: mov r8, qword ptr [rbp - 0x10]
    r8 = v5608;

    // 0x1806a80df: mov rax, r8
    rax = v6513;

    // 0x1806a80e6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3109;

    // 0x1806a80ed: sub rdx, rsi
    rdx = t10;

    // 0x1806a80f0: sub rdx, rax
    rdx = v6523;

    // 0x1806a80f3: sub rcx, rax
    rcx = v6505;

    // 0x1806a80f6: add rax, rsi
    rax = v6495;

    // 0x1806a80f9: mov r10, qword ptr [rbp - 0x18]
    r10 = v5928;

    // 0x1806a8101: sub rcx, rdx
    rcx = v6539;

    // 0x1806a8104: add rax, rdx
    rax = v6547;

    // 0x1806a810b: add rax, rcx
    rax = v6569;

    // 0x1806a810e: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1806a8115: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6176;

    // 0x1806a813a: mov r15, qword ptr [rbp - 0x108]
    r15 = v3070;

    // 0x1806a8147: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2805;

    // 0x1806a814e: sub rcx, r15
    rcx = t11;

    // 0x1806a8151: sub rcx, rax
    rcx = t12;

    // 0x1806a815e: add rbx, rcx
    rbx = t13;

    // 0x1806a8167: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3018;

    // 0x1806a816e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3122;

    // 0x1806a8175: sub rcx, rdx
    rcx = t14;

    // 0x1806a8178: mov r14, r8
    r14 = v6513;

    // 0x1806a818b: or r8, rdi
    r8 = v6701;

    // 0x1806a818e: imul rbx, r8
    rbx = v6664;

    // 0x1806a8192: add rbx, rsi
    rbx = t15;

    // 0x1806a8195: sub rsi, rdx
    rsi = t16;

    // 0x1806a8198: lea rax, [r14 + rdx]
    rax = v6683;

    // 0x1806a819c: sub rsi, r14
    rsi = v6738;

    // 0x1806a819f: sub rcx, r14
    rcx = v6685;

    // 0x1806a81a6: add rax, rsi
    rax = v6746;

    // 0x1806a81a9: sub rcx, rsi
    rcx = v6756;

    // 0x1806a81b0: add rcx, rax
    rcx = v6768;

    // 0x1806a81b8: mov rax, qword ptr [rbp - 0x80]
    rax = v3777;

    // 0x1806a81bc: add rax, r11
    rax = v6807;

    // 0x1806a81bf: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3031;

    // 0x1806a81c6: sub rcx, rax
    rcx = t17;

    // 0x1806a81c9: mov r10, qword ptr [rbp - 0x60]
    r10 = v6392;

    // 0x1806a81cd: sub rcx, r10
    rcx = v6819;

    // 0x1806a81da: add rcx, rdx
    rcx = t18;

    // 0x1806a81ff: mov rdx, rcx
    rdx = v6839;

    // 0x1806a8207: sub rsi, r10
    rsi = v6868;

    // 0x1806a820a: sub rsi, rdx
    rsi = v6882;

    // 0x1806a821a: mov rsi, r11
    rsi = v6376;

    // 0x1806a821d: add rsi, qword ptr [rbp - 0xd8]
    rsi = v3841;

    // 0x1806a8224: add rsi, r10
    rsi = v6910;

    // 0x1806a8227: sub rcx, rdx
    rcx = v6839;

    // 0x1806a822a: add rsi, rdx
    rsi = v6918;

    // 0x1806a822d: mov r11, qword ptr [rbp - 0x18]
    r11 = v5928;

    // 0x1806a8235: sub rcx, rax
    rcx = v6926;

    // 0x1806a8238: add rsi, rax
    rsi = v6934;

    // 0x1806a823b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6174;

    // 0x1806a8243: add rsi, rcx
    rsi = v6956;

    // 0x1806a824e: mov rax, qword ptr [rbp - 0x88]
    rax = v3044;

    // 0x1806a8255: sub rax, r15
    rax = t19;

    // 0x1806a8258: sub rax, rdi
    rax = t20;

    // 0x1806a825b: mov rcx, rax
    rcx = v6999;

    // 0x1806a8268: add rax, rcx
    rax = t21;

    // 0x1806a826b: imul rax, r8
    rax = v7011;

    // 0x1806a826f: add r14, rax
    r14 = t22;

    // 0x1806a827a: mov rax, qword ptr [rbp - 0x128]
    rax = v3096;

    // 0x1806a8281: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4744;

    // 0x1806a828b: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7046;

    // 0x1806a8293: mov r8, rcx
    r8 = v7058;

    // 0x1806a8296: mov rax, rdx
    rax = v6964;

    // 0x1806a8299: mov r14, rdx
    r14 = v6964;

    // 0x1806a829c: or rax, r11
    rax = v6942;

    // 0x1806a829f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5608;

    // 0x1806a82a3: or rax, rcx
    rax = v7079;

    // 0x1806a82a6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6454;

    // 0x1806a82aa: sub r9, r10
    r9 = v6436;

    // 0x1806a82b7: add rsi, r9
    rsi = v7098;

    // 0x1806a82be: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3083;

    // 0x1806a82c5: sub rdi, r8
    rdi = t23;

    // 0x1806a82cc: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2932;

    // 0x1806a82d3: sub rdx, r8
    rdx = t24;

    // 0x1806a82d6: sub rdx, rcx
    rdx = v7128;

    // 0x1806a82d9: sub rdi, rcx
    rdi = v7114;

    // 0x1806a82dc: add rcx, r8
    rcx = v7066;

    // 0x1806a82e3: sub rdi, rdx
    rdi = v7144;

    // 0x1806a82e6: add rcx, rdx
    rcx = v7152;

    // 0x1806a82ed: add rcx, rdi
    rcx = v7172;

    // 0x1806a8300: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6323;

    // 0x1806a8304: sub rcx, r13
    rcx = v7214;

    // 0x1806a8307: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6421;

    // 0x1806a830b: sub rcx, rdx
    rcx = v7216;

    // 0x1806a8312: add r13, qword ptr [rbp - 0xe0]
    r13 = v3588;

    // 0x1806a8319: add r13, rdx
    r13 = v7238;

    // 0x1806a831c: add r13, rcx
    r13 = v7246;

    // 0x1806a8356: sub r9, rsi
    r9 = v7090;

    // 0x1806a8363: add rcx, r9
    rcx = v7316;

    // 0x1806a836a: sub r9, rcx
    r9 = v7308;

    // 0x1806a8377: add rdx, r9
    rdx = v7338;

    // 0x1806a837e: add rax, qword ptr [rbp - 0x78]
    rax = v3016;

    // 0x1806a8382: add rax, qword ptr [rbp - 0x50]
    rax = v7352;

    // 0x1806a8386: add rax, qword ptr [rbp - 0x48]
    rax = v7360;

    // 0x1806a838a: add rax, r10
    rax = v7368;

    // 0x1806a838d: add rax, rsi
    rax = v7376;

    // 0x1806a8390: add rax, rcx
    rax = v7384;

    // 0x1806a8393: add rax, rdx
    rax = v7392;

    // 0x1806a83ae: pop rbp
    rbp = v2057;

    // 0x18039f8df: mov rsp, r12
    rsp = v6589;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6581;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6788;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6970;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7023;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7184;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6730;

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
    rax = v7254;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7468;

    // 0x18014a178: mov rax, rcx
    rax = v7466;

    // 0x18014a185: mov rsi, rcx
    rsi = v7466;

    // 0x18014a188: imul rsi, r11
    rsi = t25;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7574;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t26;

    // 0x18014a193: mov rcx, rsi
    rcx = v7574;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t27;

    // 0x18014a19a: shr rdx, cl
    rdx = t28;

    // 0x18014a19d: xor rdx, rsi
    rdx = t29;

    // 0x18014a1a0: imul rdx, r11
    rdx = t30;

    // 0x18014a1a4: xor rdx, rax
    rdx = t31;

    // 0x18014a1b1: imul rax, rdx
    rax = t32;

    // 0x18014a1bf: xor rcx, rax
    rcx = t33;

    // 0x18014a1d1: imul rdx, rax
    rdx = t34;

    // 0x18014a1df: xor rsi, rdx
    rsi = t35;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7629;

    // 0x18014a1ea: mov rax, r11
    rax = v7659;

    // 0x18014a1ed: mul r10
    rax = t36;
    rdx = t37;

    // 0x18014a1f0: div r8
    rax = t38;
    rdx = t39;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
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
    *(uint8_t*)0x7fff001fefbf = t117;
    *(uint8_t*)0x7fff001fefbe = t118;
    *(uint8_t*)0x7fff001fefbd = t119;
    *(uint8_t*)0x7fff001fefbc = t120;
    *(uint8_t*)0x7fff001fefbb = t121;
    *(uint8_t*)0x7fff001fefba = t122;
    *(uint8_t*)0x7fff001fefb9 = t123;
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

    // 0x1803fd201: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18140fc5a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18140fc6b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806a7471: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806a7480: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc8;
    *(uint8_t*)0x7fff001feda6 = 0x45;
    *(uint8_t*)0x7fff001feda5 = 0xf0;
    *(uint8_t*)0x7fff001feda4 = 0x35;
    *(uint8_t*)0x7fff001feda3 = 0x46;
    *(uint8_t*)0x7fff001feda2 = 0x22;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1806a74a4: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t124;
    *(uint8_t*)0x7fff001fed3e = t125;
    *(uint8_t*)0x7fff001fed3d = t126;
    *(uint8_t*)0x7fff001fed3c = t127;
    *(uint8_t*)0x7fff001fed3b = t128;
    *(uint8_t*)0x7fff001fed3a = t129;
    *(uint8_t*)0x7fff001fed39 = t130;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1806a74b5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x249c4737f8d07c75;

    // 0x1806a74b8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1806a74c8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x249c4737f8d07c76;

    // 0x1806a74d2: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2863;

    // 0x1806a74e0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfabfd0734c918197;

    // 0x1806a74f3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfabfd0734c918198;

    // 0x1806a750a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa8ac737365465930;

    // 0x1806a7516: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t131;
    *(uint8_t*)0x7fff001fecfe = t132;
    *(uint8_t*)0x7fff001fecfd = t133;
    *(uint8_t*)0x7fff001fecfc = t134;
    *(uint8_t*)0x7fff001fecfb = t135;
    *(uint8_t*)0x7fff001fecfa = t136;
    *(uint8_t*)0x7fff001fecf9 = t137;
    *(uint64_t*)0x7fff001fecf8 = v2932;

    // 0x1806a7527: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xa8ac73736546592f;

    // 0x1806a752f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t138;
    *(uint8_t*)0x7fff001fed36 = t139;
    *(uint8_t*)0x7fff001fed35 = t140;
    *(uint8_t*)0x7fff001fed34 = t141;
    *(uint8_t*)0x7fff001fed33 = t142;
    *(uint8_t*)0x7fff001fed32 = t143;
    *(uint8_t*)0x7fff001fed31 = t144;
    *(uint64_t*)0x7fff001fed30 = v2955;

    // 0x1806a7544: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x1806a7552: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x1806a7560: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t145;
    *(uint8_t*)0x7fff001fed1e = t146;
    *(uint8_t*)0x7fff001fed1d = t147;
    *(uint8_t*)0x7fff001fed1c = t148;
    *(uint8_t*)0x7fff001fed1b = t149;
    *(uint8_t*)0x7fff001fed1a = t150;
    *(uint8_t*)0x7fff001fed19 = t151;
    *(uint64_t*)0x7fff001fed18 = v3018;

    // 0x1806a756f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t152;
    *(uint8_t*)0x7fff001fed16 = t153;
    *(uint8_t*)0x7fff001fed15 = t154;
    *(uint8_t*)0x7fff001fed14 = t155;
    *(uint8_t*)0x7fff001fed13 = t156;
    *(uint8_t*)0x7fff001fed12 = t157;
    *(uint8_t*)0x7fff001fed11 = t158;
    *(uint64_t*)0x7fff001fed10 = v3031;

    // 0x1806a757e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t159;
    *(uint8_t*)0x7fff001fedae = t160;
    *(uint8_t*)0x7fff001fedad = t161;
    *(uint8_t*)0x7fff001fedac = t162;
    *(uint8_t*)0x7fff001fedab = t163;
    *(uint8_t*)0x7fff001fedaa = t164;
    *(uint8_t*)0x7fff001feda9 = t165;
    *(uint64_t*)0x7fff001feda8 = v3044;

    // 0x1806a758d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t166;
    *(uint8_t*)0x7fff001fed66 = t167;
    *(uint8_t*)0x7fff001fed65 = t168;
    *(uint8_t*)0x7fff001fed64 = t169;
    *(uint8_t*)0x7fff001fed63 = t170;
    *(uint8_t*)0x7fff001fed62 = t171;
    *(uint8_t*)0x7fff001fed61 = t172;
    *(uint64_t*)0x7fff001fed60 = v3057;

    // 0x1806a759c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3070;

    // 0x1806a75ab: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t173;
    *(uint8_t*)0x7fff001fed06 = t174;
    *(uint8_t*)0x7fff001fed05 = t175;
    *(uint8_t*)0x7fff001fed04 = t176;
    *(uint8_t*)0x7fff001fed03 = t177;
    *(uint8_t*)0x7fff001fed02 = t178;
    *(uint8_t*)0x7fff001fed01 = t179;
    *(uint64_t*)0x7fff001fed00 = v3083;

    // 0x1806a75ba: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3096;

    // 0x1806a75c9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t180;
    *(uint8_t*)0x7fff001fed46 = t181;
    *(uint8_t*)0x7fff001fed45 = t182;
    *(uint8_t*)0x7fff001fed44 = t183;
    *(uint8_t*)0x7fff001fed43 = t184;
    *(uint8_t*)0x7fff001fed42 = t185;
    *(uint8_t*)0x7fff001fed41 = t186;
    *(uint64_t*)0x7fff001fed40 = v3109;

    // 0x1806a75d8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t187;
    *(uint8_t*)0x7fff001fed26 = t188;
    *(uint8_t*)0x7fff001fed25 = t189;
    *(uint8_t*)0x7fff001fed24 = t190;
    *(uint8_t*)0x7fff001fed23 = t191;
    *(uint8_t*)0x7fff001fed22 = t192;
    *(uint8_t*)0x7fff001fed21 = t193;
    *(uint64_t*)0x7fff001fed20 = v3122;

    // 0x1806a75e7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3135;

    // 0x1806a75f3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t194;
    *(uint8_t*)0x7fff001fee06 = t195;
    *(uint8_t*)0x7fff001fee05 = t196;
    *(uint8_t*)0x7fff001fee04 = t197;
    *(uint8_t*)0x7fff001fee03 = t198;
    *(uint8_t*)0x7fff001fee02 = t199;
    *(uint8_t*)0x7fff001fee01 = t200;
    *(uint64_t*)0x7fff001fee00 = v3148;

    // 0x1806a7619: cmp rbx, r10
    *(bytes<0>*)<sym> = v3176;

    // 0x1806a7634: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1806a765a: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1806a7671: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a76f1: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3481;

    // 0x1806a7715: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3508;

    // 0x1806a7726: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3547;

    // 0x1806a774c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x14;
    *(uint8_t*)0x7fff001fed56 = 0xda;
    *(uint8_t*)0x7fff001fed55 = 0x5f;
    *(uint8_t*)0x7fff001fed54 = 0x1c;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0x76;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v3588;

    // 0x1806a7756: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7 = 0x14;
    *(uint8_t*)0x6 = 0xda;
    *(uint8_t*)0x5 = 0x5f;
    *(uint8_t*)0x4 = 0x1c;
    *(uint8_t*)0x3 = 0xcb;
    *(uint8_t*)0x2 = 0x76;
    *(uint8_t*)0x1 = 0x5c;
    *(uint64_t*)0x0 = v3607;

    // 0x1806a77b1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x1806a77d6: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x50;
    *(uint8_t*)0x7fff001fedb6 = 0x78;
    *(uint8_t*)0x7fff001fedb5 = 0x4b;
    *(uint8_t*)0x7fff001fedb4 = 0xb6;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0xce;
    *(uint8_t*)0x7fff001fedb1 = 0xf;
    *(uint64_t*)0x7fff001fedb0 = v3777;

    // 0x1806a77f7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3814;

    // 0x1806a780f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x6b;
    *(uint8_t*)0x7fff001fed5a = 0x44;
    *(uint8_t*)0x7fff001fed59 = 0x20;
    *(uint64_t*)0x7fff001fed58 = v3841;

    // 0x1806a7823: mov qword ptr [rdx + r11], rax
    *(uint8_t*)0x18031fcff = 0x0;
    *(uint8_t*)0x18031fcfe = 0x0;
    *(uint8_t*)0x18031fcfd = 0x0;
    *(uint8_t*)0x18031fcfc = 0x0;
    *(uint8_t*)0x18031fcfb = 0x6b;
    *(uint8_t*)0x18031fcfa = 0x44;
    *(uint8_t*)0x18031fcf9 = 0x20;
    *(uint64_t*)0x18031fcf8 = v3860;

    // 0x1806a791f: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x18031fd07 = 0x0;
    *(uint8_t*)0x18031fd06 = 0x0;
    *(uint8_t*)0x18031fd05 = 0x0;
    *(uint8_t*)0x18031fd04 = 0x0;
    *(uint8_t*)0x18031fd03 = 0x5;
    *(uint8_t*)0x18031fd02 = 0x33;
    *(uint8_t*)0x18031fd01 = 0x1c;
    *(uint64_t*)0x18031fd00 = v4145;

    // 0x1806a7932: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4178;

    // 0x1806a7989: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3479;

    // 0x1806a7aa9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xad;
    *(uint8_t*)0x7fff001fed6e = 0xbb;
    *(uint8_t*)0x7fff001fed6d = 0x77;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0xe3;
    *(uint8_t*)0x7fff001fed6a = 0x3c;
    *(uint8_t*)0x7fff001fed69 = 0x19;
    *(uint64_t*)0x7fff001fed68 = v4630;

    // 0x1806a7b00: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2614ac24ea3203c;

    // 0x1806a7b0b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x14;
    *(uint8_t*)0x7fff001fed76 = 0xda;
    *(uint8_t*)0x7fff001fed75 = 0x5f;
    *(uint8_t*)0x7fff001fed74 = 0x1c;
    *(uint8_t*)0x7fff001fed73 = 0xcb;
    *(uint8_t*)0x7fff001fed72 = 0x76;
    *(uint8_t*)0x7fff001fed71 = 0x5c;
    *(uint64_t*)0x7fff001fed70 = v4744;

    // 0x1806a7b20: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4759;

    // 0x1806a7b40: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4780;

    // 0x1806a7baf: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4911;

    // 0x1806a7bef: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xfb;
    *(uint8_t*)0x7fff001fed9e = 0xbd;
    *(uint8_t*)0x7fff001fed9d = 0x33;
    *(uint8_t*)0x7fff001fed9c = 0x9b;
    *(uint8_t*)0x7fff001fed9b = 0x7a;
    *(uint8_t*)0x7fff001fed9a = 0xc8;
    *(uint8_t*)0x7fff001fed99 = 0xe6;
    *(uint64_t*)0x7fff001fed98 = v4991;

    // 0x1806a7c13: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5034;

    // 0x1806a7c37: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4774;

    // 0x1806a7c7e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5153;

    // 0x1806a7d7a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xca;

    // 0x1806a7d80: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xf;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x53;
    *(uint8_t*)0x7fff001fedc4 = 0x6;
    *(uint8_t*)0x7fff001fedc3 = 0xab;
    *(uint8_t*)0x7fff001fedc2 = 0x2;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1806a7d9a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5501;

    // 0x1806a7de6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x222f84603c5bb157;

    // 0x1806a7df6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5608;

    // 0x1806a7f03: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5928;

    // 0x1806a7f4e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe57dc739a94790de;

    // 0x1806a7fcb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x9b;
    *(uint8_t*)0x7fff001fee16 = 0x9b;
    *(uint8_t*)0x7fff001fee15 = 0x6b;
    *(uint8_t*)0x7fff001fee14 = 0x8e;
    *(uint8_t*)0x7fff001fee13 = 0xa5;
    *(uint8_t*)0x7fff001fee12 = 0x40;
    *(uint8_t*)0x7fff001fee11 = 0x72;
    *(uint64_t*)0x7fff001fee10 = v6176;

    // 0x1806a801f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6254;

    // 0x1806a803e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6289;

    // 0x1806a8059: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xeb;
    *(uint8_t*)0x7fff001fee0e = 0x25;
    *(uint8_t*)0x7fff001fee0d = 0xa0;
    *(uint8_t*)0x7fff001fee0c = 0xe3;
    *(uint8_t*)0x7fff001fee0b = 0x34;
    *(uint8_t*)0x7fff001fee0a = 0x89;
    *(uint8_t*)0x7fff001fee09 = 0xa3;
    *(uint64_t*)0x7fff001fee08 = v6323;

    // 0x1806a8090: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6392;

    // 0x1806a80a3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6421;

    // 0x1806a80bb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6454;

    // 0x1806a80c6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6478;

    // 0x1806a8119: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9b;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0x6b;
    *(uint8_t*)0x7fff001fee44 = 0x8e;
    *(uint8_t*)0x7fff001fee43 = 0xa5;
    *(uint8_t*)0x7fff001fee42 = 0x40;
    *(uint8_t*)0x7fff001fee41 = 0x72;
    *(uint64_t*)0x7fff001fee40 = v6591;

    // 0x1806a811d: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t201;
    *(uint8_t*)0x7fff001fee7e = t202;
    *(uint8_t*)0x7fff001fee7d = t203;
    *(uint8_t*)0x7fff001fee7c = t204;
    *(uint8_t*)0x7fff001fee7b = t205;
    *(uint8_t*)0x7fff001fee7a = t206;
    *(uint8_t*)0x7fff001fee79 = t207;
    *(uint64_t*)0x7fff001fee78 = v6581;

    // 0x1806a8187: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6174;

    // 0x1806a81b3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v6788;

    // 0x1806a8246: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x6b;
    *(uint8_t*)0x7fff001feec2 = 0x44;
    *(uint8_t*)0x7fff001feec1 = 0x20;
    *(uint64_t*)0x7fff001feec0 = v6970;

    // 0x1806a8272: mov qword ptr [r12 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t215;
    *(uint8_t*)0x7fff001feee6 = t216;
    *(uint8_t*)0x7fff001feee5 = t217;
    *(uint8_t*)0x7fff001feee4 = t218;
    *(uint8_t*)0x7fff001feee3 = t219;
    *(uint8_t*)0x7fff001feee2 = t220;
    *(uint8_t*)0x7fff001feee1 = t221;
    *(uint64_t*)0x7fff001feee0 = v7023;

    // 0x1806a82f0: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x14;
    *(uint8_t*)0x7fff001fef0e = 0xda;
    *(uint8_t*)0x7fff001fef0d = 0x5f;
    *(uint8_t*)0x7fff001fef0c = 0x1c;
    *(uint8_t*)0x7fff001fef0b = 0xcb;
    *(uint8_t*)0x7fff001fef0a = 0x76;
    *(uint8_t*)0x7fff001fef09 = 0x5c;
    *(uint64_t*)0x7fff001fef08 = v7184;

    // 0x1806a82f8: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
    *(uint64_t*)0x7fff001fef30 = v6730;

    // 0x1806a831f: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = 0x14;
    *(uint8_t*)0x7fff001fefb6 = 0xda;
    *(uint8_t*)0x7fff001fefb5 = 0x5f;
    *(uint8_t*)0x7fff001fefb4 = 0x1c;
    *(uint8_t*)0x7fff001fefb3 = 0xcb;
    *(uint8_t*)0x7fff001fefb2 = 0x76;
    *(uint8_t*)0x7fff001fefb1 = 0x5c;
    *(uint64_t*)0x7fff001fefb0 = v7254;

    // 0x1806a833f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd2;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0x9b;
    *(uint8_t*)0x7fff001fefdc = 0x2e;
    *(uint8_t*)0x7fff001fefdb = 0x8a;
    *(uint8_t*)0x7fff001fefda = 0x68;
    *(uint8_t*)0x7fff001fefd9 = 0xb5;
    *(uint64_t*)0x7fff001fefd8 = v7283;

    // 0x18039f8e2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x18039f8e7;

    // 0x18039f8ef: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x18039f8f4;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t229;
    *(uint8_t*)0x7fff001feff6 = t230;
    *(uint8_t*)0x7fff001feff5 = t231;
    *(uint8_t*)0x7fff001feff4 = t232;
    *(uint8_t*)0x7fff001feff3 = t233;
    *(uint8_t*)0x7fff001feff2 = t234;
    *(uint8_t*)0x7fff001feff1 = t235;
    *(uint64_t*)0x7fff001feff0 = v7494;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t236;
    *(uint8_t*)0x7fff001fefee = t237;
    *(uint8_t*)0x7fff001fefed = t238;
    *(uint8_t*)0x7fff001fefec = t239;
    *(uint8_t*)0x7fff001fefeb = t240;
    *(uint8_t*)0x7fff001fefea = t241;
    *(uint8_t*)0x7fff001fefe9 = t242;
    *(uint64_t*)0x7fff001fefe8 = v7452;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t243;
    *(uint8_t*)0x7fff001fefe6 = t244;
    *(uint8_t*)0x7fff001fefe5 = t245;
    *(uint8_t*)0x7fff001fefe4 = t246;
    *(uint8_t*)0x7fff001fefe3 = t247;
    *(uint8_t*)0x7fff001fefe2 = t248;
    *(uint8_t*)0x7fff001fefe1 = t249;
    *(uint64_t*)0x7fff001fefe0 = v7486;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7480;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t250;
```
