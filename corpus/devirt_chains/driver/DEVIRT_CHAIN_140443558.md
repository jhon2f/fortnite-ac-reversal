# Devirtualized pseudocode — chain driver_140443558

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443558` |
| seed | `0xf0dc111b370ae1b7` |
| insns_emulated | `4000` |
| expected_insns | `1063` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1676` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1029 |
| raw mem_writes | 6753 |
| stmts after lifting | 7782 |
| constant-only writes before fold | 7109 |
| constant-only writes after fold  | 7109 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6521 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1678
```

## CSE common sub-expressions

```
    t1 = (v6341 - v6343)
    t2 = (v6392 - v6384)
    t3 = (v6535 - v6537)
    t4 = -(v6537)
    t5 = (v6537 + v6565)
    t6 = (v6573 - v6565)
    t7 = (v6539 - v6565)
    t8 = (v6652 * v6654)
    t9 = (v6706 * v6704)
   t10 = (v6708 + v6656)
   t11 = (v6700 * v6650)
   t12 = (v6743 * v6654)
   t13 = (v6654 * v6704)
   t14 = (v6745 + v6720)
   t15 = (v6735 + v6753)
   t16 = (v6773 + v6749)
   t17 = (v7325 & 0xffffffffffffff00)
   t18 = (v7459 * v7376)
   t19 = (v7376 * v7465)
   t20 = (v7467 + v7493)
   t21 = (v7461 - v7493)
   t22 = (v7513 + v7505)
   t23 = (v7497 + v7531)
   t24 = (v7523 - v7531)
   t25 = (v7515 - v7531)
   t26 = (v7615 - v7608)
   t27 = (v7617 + v7625)
   t28 = (v7639 - v7635)
   t29 = (v7641 - v7608)
   t30 = (v7649 + v7625)
   t31 = (v7635 + v7608)
   t32 = (v7701 + v7693)
   t33 = extract<63:56>(v2048)
   t34 = extract<55:48>(v2048)
   t35 = extract<47:40>(v2048)
   t36 = extract<39:32>(v2048)
   t37 = extract<31:24>(v2048)
   t38 = extract<23:16>(v2048)
   t39 = extract<15:8>(v2048)
   t40 = extract<63:56>(v2050)
   t41 = extract<55:48>(v2050)
   t42 = extract<47:40>(v2050)
   t43 = extract<39:32>(v2050)
   t44 = extract<31:24>(v2050)
   t45 = extract<23:16>(v2050)
   t46 = extract<15:8>(v2050)
   t47 = extract<63:56>(v2054)
   t48 = extract<55:48>(v2054)
   t49 = extract<47:40>(v2054)
   t50 = extract<39:32>(v2054)
   t51 = extract<31:24>(v2054)
   t52 = extract<23:16>(v2054)
   t53 = extract<15:8>(v2054)
   t54 = extract<63:56>(v2058)
   t55 = extract<55:48>(v2058)
   t56 = extract<47:40>(v2058)
   t57 = extract<39:32>(v2058)
   t58 = extract<31:24>(v2058)
   t59 = extract<23:16>(v2058)
   t60 = extract<15:8>(v2058)
   t61 = extract<63:56>(v2056)
   t62 = extract<55:48>(v2056)
   t63 = extract<47:40>(v2056)
   t64 = extract<39:32>(v2056)
   t65 = extract<31:24>(v2056)
   t66 = extract<23:16>(v2056)
   t67 = extract<15:8>(v2056)
   t68 = extract<63:56>(v2051)
   t69 = extract<55:48>(v2051)
   t70 = extract<47:40>(v2051)
   t71 = extract<39:32>(v2051)
   t72 = extract<31:24>(v2051)
   t73 = extract<23:16>(v2051)
   t74 = extract<15:8>(v2051)
   t75 = extract<63:56>(v2053)
   t76 = extract<55:48>(v2053)
   t77 = extract<47:40>(v2053)
   t78 = extract<39:32>(v2053)
   t79 = extract<31:24>(v2053)
   t80 = extract<23:16>(v2053)
   t81 = extract<15:8>(v2053)
   t82 = extract<63:56>(v2055)
   t83 = extract<55:48>(v2055)
   t84 = extract<47:40>(v2055)
   t85 = extract<39:32>(v2055)
   t86 = extract<31:24>(v2055)
   t87 = extract<23:16>(v2055)
   t88 = extract<15:8>(v2055)
   t89 = extract<63:56>(v2057)
   t90 = extract<55:48>(v2057)
   t91 = extract<47:40>(v2057)
   t92 = extract<39:32>(v2057)
   t93 = extract<31:24>(v2057)
   t94 = extract<23:16>(v2057)
   t95 = extract<15:8>(v2057)
   t96 = extract<63:56>(v2403)
   t97 = extract<55:48>(v2403)
   t98 = extract<47:40>(v2403)
   t99 = extract<39:32>(v2403)
  t100 = extract<31:24>(v2403)
  t101 = extract<23:16>(v2403)
  t102 = extract<15:8>(v2403)
  t103 = extract<63:56>(v2059)
  t104 = extract<55:48>(v2059)
  t105 = extract<47:40>(v2059)
  t106 = extract<39:32>(v2059)
  t107 = extract<31:24>(v2059)
  t108 = extract<23:16>(v2059)
  t109 = extract<15:8>(v2059)
  t110 = extract<63:56>(v2049)
  t111 = extract<55:48>(v2049)
  t112 = extract<47:40>(v2049)
  t113 = extract<39:32>(v2049)
  t114 = extract<31:24>(v2049)
  t115 = extract<23:16>(v2049)
  t116 = extract<15:8>(v2049)
  t117 = extract<63:56>(v2805)
  t118 = extract<55:48>(v2805)
  t119 = extract<47:40>(v2805)
  t120 = extract<39:32>(v2805)
  t121 = extract<31:24>(v2805)
  t122 = extract<23:16>(v2805)
  t123 = extract<15:8>(v2805)
  t124 = extract<63:56>(v2818)
  t125 = extract<55:48>(v2818)
  t126 = extract<47:40>(v2818)
  t127 = extract<39:32>(v2818)
  t128 = extract<31:24>(v2818)
  t129 = extract<23:16>(v2818)
  t130 = extract<15:8>(v2818)
  t131 = extract<63:56>(v2948)
  t132 = extract<55:48>(v2948)
  t133 = extract<47:40>(v2948)
  t134 = extract<39:32>(v2948)
  t135 = extract<31:24>(v2948)
  t136 = extract<23:16>(v2948)
  t137 = extract<15:8>(v2948)
  t138 = extract<63:56>(v2974)
  t139 = extract<55:48>(v2974)
  t140 = extract<47:40>(v2974)
  t141 = extract<39:32>(v2974)
  t142 = extract<31:24>(v2974)
  t143 = extract<23:16>(v2974)
  t144 = extract<15:8>(v2974)
  t145 = extract<63:56>(v2989)
  t146 = extract<55:48>(v2989)
  t147 = extract<47:40>(v2989)
  t148 = extract<39:32>(v2989)
  t149 = extract<31:24>(v2989)
  t150 = extract<23:16>(v2989)
  t151 = extract<15:8>(v2989)
  t152 = extract<63:56>(v3002)
  t153 = extract<55:48>(v3002)
  t154 = extract<47:40>(v3002)
  t155 = extract<39:32>(v3002)
  t156 = extract<31:24>(v3002)
  t157 = extract<23:16>(v3002)
  t158 = extract<15:8>(v3002)
  t159 = extract<63:56>(v3015)
  t160 = extract<55:48>(v3015)
  t161 = extract<47:40>(v3015)
  t162 = extract<39:32>(v3015)
  t163 = extract<31:24>(v3015)
  t164 = extract<23:16>(v3015)
  t165 = extract<15:8>(v3015)
  t166 = extract<63:56>(v6631)
  t167 = extract<55:48>(v6631)
  t168 = extract<47:40>(v6631)
  t169 = extract<39:32>(v6631)
  t170 = extract<31:24>(v6631)
  t171 = extract<23:16>(v6631)
  t172 = extract<15:8>(v6631)
  t173 = extract<63:56>(v7284)
  t174 = extract<55:48>(v7284)
  t175 = extract<47:40>(v7284)
  t176 = extract<39:32>(v7284)
  t177 = extract<31:24>(v7284)
  t178 = extract<23:16>(v7284)
  t179 = extract<15:8>(v7284)
  t180 = extract<63:56>(v6871)
  t181 = extract<55:48>(v6871)
  t182 = extract<47:40>(v6871)
  t183 = extract<39:32>(v6871)
  t184 = extract<31:24>(v6871)
  t185 = extract<23:16>(v6871)
  t186 = extract<15:8>(v6871)
  t187 = extract<63:56>(v7587)
  t188 = extract<55:48>(v7587)
  t189 = extract<47:40>(v7587)
  t190 = extract<39:32>(v7587)
  t191 = extract<31:24>(v7587)
  t192 = extract<23:16>(v7587)
  t193 = extract<15:8>(v7587)
  t194 = extract<63:56>(v7717)
  t195 = extract<55:48>(v7717)
  t196 = extract<47:40>(v7717)
  t197 = extract<39:32>(v7717)
  t198 = extract<31:24>(v7717)
  t199 = extract<23:16>(v7717)
  t200 = extract<15:8>(v7717)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007c174: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f41e99: mov rbp, rsp
    rbp = v2770;

    // 0x141f41ea3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f41eab: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f41eb7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f41ec0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141f41ec8: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141f41f07: mov r11, rcx
    r11 = v2877;

    // 0x141f41f0a: mov r8, rcx
    r8 = v2877;

    // 0x141f41f0d: mov rsi, rdi
    rsi = v2831;

    // 0x141f41f13: mov rcx, r11
    rcx = v2885;

    // 0x141f41f2f: imul rdi, rdx
    rdi = v2905;

    // 0x141f41f36: mov r9, rsi
    r9 = v2883;

    // 0x141f41f3c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141f41f4b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141f41f5a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141f41f69: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141f41f71: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141f41f80: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141f41f8f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141f41fac: mov rcx, r8
    rcx = v2881;

    // 0x141f41faf: mov rbx, r8
    rbx = v2881;

    // 0x141f41fb2: sub rcx, rax
    rcx = v3032;

    // 0x141f41fb5: imul rcx, rdx
    rcx = v3036;

    // 0x141f41fc9: mov rdi, r11
    rdi = v2885;

    // 0x141f41fdc: imul r8, rdx
    r8 = v3071;

    // 0x141f42000: mov rcx, r11
    rcx = v2885;

    // 0x141f42013: mov r8, rdx
    r8 = v2875;

    // 0x141f4201a: imul rdi, rdx
    rdi = v3129;

    // 0x141f42036: mov rdx, rbx
    rdx = v3034;

    // 0x141f42039: sub rdx, rax
    rdx = v3185;

    // 0x141f4203c: imul rdx, r8
    rdx = v3187;

    // 0x141f4206e: mov r15, rdi
    r15 = v3249;

    // 0x141f4208c: mov r13, rsi
    r13 = v2987;

    // 0x141f4208f: xor r13, r12
    r13 = v3291;

    // 0x141f42096: mov rcx, r13
    rcx = v3302;

    // 0x141f4209d: mov r14, r13
    r14 = v3302;

    // 0x141f420c5: mov r12, rsi
    r12 = v2987;

    // 0x141f420c8: xor r12, r15
    r12 = v3352;

    // 0x141f420cf: mov rcx, r12
    rcx = v3363;

    // 0x141f420d6: mov rax, r12
    rax = v3363;

    // 0x141f42101: mov r12, rsi
    r12 = v2987;

    // 0x141f42108: xor r12, r14
    r12 = v3419;

    // 0x141f4210f: mov rcx, r12
    rcx = v3441;

    // 0x141f42116: mov r13, r12
    r13 = v3441;

    // 0x141f42141: or rcx, r15
    rcx = v3412;

    // 0x141f42152: mov r12, rsi
    r12 = v2987;

    // 0x141f42155: xor r12, r15
    r12 = v3524;

    // 0x141f4215c: mov rcx, r12
    rcx = v3535;

    // 0x141f42163: mov r13, r12
    r13 = v3535;

    // 0x141f4218f: mov rax, rcx
    rax = v3596;

    // 0x141f42199: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3172;

    // 0x141f4219d: sub r8, rsi
    r8 = v3616;

    // 0x141f421b0: imul r10, rax
    r10 = v3333;

    // 0x141f421b7: lea rax, [rdx + rsi]
    rax = v3195;

    // 0x141f421cd: mov r10, rax
    r10 = v3670;

    // 0x141f421d0: mov rsi, rax
    rsi = v3670;

    // 0x141f421d3: xor r10, r8
    r10 = v3672;

    // 0x141f421da: mov rcx, r10
    rcx = v3685;

    // 0x141f421e1: mov rax, r10
    rax = v3685;

    // 0x141f421fc: mov r10, rsi
    r10 = v3676;

    // 0x141f421ff: xor r10, r8
    r10 = v3725;

    // 0x141f42206: mov rcx, r10
    rcx = v3736;

    // 0x141f4220d: mov r14, r10
    r14 = v3736;

    // 0x141f42238: mov r14, rsi
    r14 = v3676;

    // 0x141f4223b: mov r12, rsi
    r12 = v3676;

    // 0x141f42242: xor r14, r10
    r14 = v3792;

    // 0x141f42249: mov rcx, r14
    rcx = v3816;

    // 0x141f42250: mov r15, r14
    r15 = v3816;

    // 0x141f4227f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2833;

    // 0x141f42296: or rcx, r8
    rcx = v3785;

    // 0x141f422a7: xor r12, r8
    r12 = v3920;

    // 0x141f422ae: mov rcx, r12
    rcx = v3929;

    // 0x141f422b5: mov r13, r12
    r13 = v3929;

    // 0x141f422e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3253;

    // 0x141f422fd: mov r13, rdx
    r13 = v3885;

    // 0x141f42300: mov r15, rbx
    r15 = v4008;

    // 0x141f42313: imul rcx, rax
    rcx = v4010;

    // 0x141f4231d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3596;

    // 0x141f42321: imul r12, rdx
    r12 = v4043;

    // 0x141f4232b: imul r10, qword ptr [rbp - 0x10]
    r10 = v4055;

    // 0x141f4234a: mov rax, qword ptr [rbp - 0x18]
    rax = v3227;

    // 0x141f42352: add rcx, r14
    rcx = v4134;

    // 0x141f42398: mov rcx, r9
    rcx = v2938;

    // 0x141f423c2: mov r14, rbx
    r14 = v4008;

    // 0x141f423c5: mov r9, rbx
    r9 = v4008;

    // 0x141f423df: sub r11, r10
    r11 = v4278;

    // 0x141f423ef: imul r15, rdx
    r15 = v4266;

    // 0x141f423f6: add r10, r8
    r10 = v4215;

    // 0x141f423fd: mov r11, r12
    r11 = v4158;

    // 0x141f42400: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2913;

    // 0x141f4240b: add r11, rdx
    r11 = v4330;

    // 0x141f4242c: sub rdi, r12
    rdi = v3249;

    // 0x141f4242f: imul rdi, qword ptr [rbp - 0x38]
    rdi = v4382;

    // 0x141f42434: mov r14, qword ptr [rbp - 0x40]
    r14 = v2938;

    // 0x141f42438: sub r14, r12
    r14 = v4394;

    // 0x141f4243b: mov rbx, r12
    rbx = v4158;

    // 0x141f42454: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2875;

    // 0x141f42458: imul r10, rsi
    r10 = v4431;

    // 0x141f4247c: mov r15, r9
    r15 = v4254;

    // 0x141f4248f: mov r8, qword ptr [rbp - 0x28]
    r8 = v3596;

    // 0x141f42493: imul r12, r8
    r12 = v4492;

    // 0x141f4249d: mov rax, qword ptr [rbp - 0x30]
    rax = v4191;

    // 0x141f424a8: sub r12, rdx
    r12 = v4528;

    // 0x141f424b8: add rdi, rbx
    rdi = v4390;

    // 0x141f424bb: mov r12, rbx
    r12 = v4404;

    // 0x141f424c1: add rdi, rdx
    rdi = v4564;

    // 0x141f424ea: imul rdx, rsi
    rdx = v4605;

    // 0x141f4253f: add rcx, r11
    rcx = v4689;

    // 0x141f42546: sub rdi, r11
    rdi = v4697;

    // 0x141f42556: imul r14, r8
    r14 = v4671;

    // 0x141f42571: sub rcx, r10
    rcx = v4767;

    // 0x141f4258b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3676;

    // 0x141f4258f: xor r9, rdi
    r9 = v4793;

    // 0x141f42596: mov rcx, r9
    rcx = v4804;

    // 0x141f4259d: mov r15, r9
    r15 = v4804;

    // 0x141f425c9: mov rsi, r12
    rsi = v4562;

    // 0x141f425cc: mov r15, r12
    r15 = v4562;

    // 0x141f425cf: xor r15, rdi
    r15 = v4861;

    // 0x141f425d6: mov rcx, r15
    rcx = v4874;

    // 0x141f425dd: mov r9, r15
    r9 = v4874;

    // 0x141f425f1: mov rax, rsi
    rax = v4863;

    // 0x141f425f4: xor rax, r12
    rax = v4903;

    // 0x141f425fb: mov rcx, rax
    rcx = v4914;

    // 0x141f42602: mov rdx, rax
    rdx = v4914;

    // 0x141f42634: mov r9, rsi
    r9 = v4863;

    // 0x141f4263e: xor r9, rax
    r9 = v4981;

    // 0x141f42645: mov rcx, r9
    rcx = v5003;

    // 0x141f4264c: mov r15, r9
    r15 = v5003;

    // 0x141f42677: xor rsi, rax
    rsi = v5059;

    // 0x141f4267e: mov rcx, rsi
    rcx = v5068;

    // 0x141f42685: mov r12, rsi
    r12 = v5068;

    // 0x141f426a9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3227;

    // 0x141f426b5: add r11, r10
    r11 = v4584;

    // 0x141f426c0: mov rdi, rdx
    rdi = v5163;

    // 0x141f426cd: mov rdx, r10
    rdx = v4584;

    // 0x141f426d0: mov r15, r10
    r15 = v4584;

    // 0x141f426d3: xor rdx, rax
    rdx = v5167;

    // 0x141f426da: mov rcx, rdx
    rcx = v5180;

    // 0x141f426e1: mov r9, rdx
    r9 = v5180;

    // 0x141f426ee: mov r10, rdi
    r10 = v5209;

    // 0x141f42706: mov rdi, r15
    rdi = v5171;

    // 0x141f42709: xor rdi, rdx
    rdi = v5240;

    // 0x141f42710: mov rcx, rdi
    rcx = v5251;

    // 0x141f42717: mov rax, rdi
    rax = v5251;

    // 0x141f42742: mov r8, r15
    r8 = v5171;

    // 0x141f42745: xor r8, rdx
    r8 = v5307;

    // 0x141f4274c: mov rcx, r8
    rcx = v5318;

    // 0x141f42753: mov r9, r8
    r9 = v5318;

    // 0x141f4277f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2875;

    // 0x141f42794: sub r8, r14
    r8 = v5417;

    // 0x141f4279e: imul r8, rdx
    r8 = v5427;

    // 0x141f427b2: mov r9, r15
    r9 = v5171;

    // 0x141f427b5: xor r9, rdi
    r9 = v5448;

    // 0x141f427bc: mov rcx, r9
    rcx = v5459;

    // 0x141f427c3: mov r12, r9
    r12 = v5459;

    // 0x141f427cd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4709;

    // 0x141f427dc: mov rsi, r10
    rsi = v5397;

    // 0x141f42800: mov rdi, rdx
    rdi = v5544;

    // 0x141f42811: mov rsi, r15
    rsi = v5171;

    // 0x141f42814: xor rsi, rdx
    rsi = v5564;

    // 0x141f4281b: mov rcx, rsi
    rcx = v5575;

    // 0x141f42822: mov r9, rsi
    r9 = v5575;

    // 0x141f42836: sub r9, r14
    r9 = v5615;

    // 0x141f42840: mov rax, r9
    rax = v5622;

    // 0x141f42861: mov rdi, r15
    rdi = v5171;

    // 0x141f42864: xor rdi, rax
    rdi = v5665;

    // 0x141f4286b: mov rcx, rdi
    rcx = v5676;

    // 0x141f42872: mov rdx, rdi
    rdx = v5676;

    // 0x141f4287c: add rsi, r8
    rsi = v5435;

    // 0x141f42890: mov rdi, r15
    rdi = v5171;

    // 0x141f42893: xor rdi, rax
    rdi = v5724;

    // 0x141f4289a: mov rcx, rdi
    rcx = v5735;

    // 0x141f428a1: mov r8, rdi
    r8 = v5735;

    // 0x141f428cc: mov rdi, r15
    rdi = v5171;

    // 0x141f428cf: mov r11, r15
    r11 = v5171;

    // 0x141f428d2: xor rdi, rdx
    rdi = v5791;

    // 0x141f428d9: mov rcx, rdi
    rcx = v5804;

    // 0x141f428e0: mov r9, rdi
    r9 = v5804;

    // 0x141f4290a: mov r15, qword ptr [rbp - 0x30]
    r15 = v4191;

    // 0x141f42911: lea r9, [r14 + rsi]
    r9 = v5705;

    // 0x141f4293d: mov r10, r11
    r10 = v5795;

    // 0x141f42940: mov r12, r11
    r12 = v5795;

    // 0x141f42947: xor r10, rdx
    r10 = v5918;

    // 0x141f4294e: mov rcx, r10
    rcx = v5942;

    // 0x141f42955: mov r11, r10
    r11 = v5942;

    // 0x141f4297e: mov r11, rdx
    r11 = v6013;

    // 0x141f4298b: mov r10, r12
    r10 = v5922;

    // 0x141f4298e: xor r10, rdx
    r10 = v6017;

    // 0x141f42995: mov rcx, r10
    rcx = v6028;

    // 0x141f4299c: mov r12, r10
    r12 = v6028;

    // 0x141f429b6: sub r12, r14
    r12 = v6077;

    // 0x141f429b9: mov rcx, r12
    rcx = v6084;

    // 0x141f429bf: sub rcx, rdi
    rcx = v6094;

    // 0x141f429d7: add r9, r8
    r9 = v5880;

    // 0x141f429f1: mov r13, qword ptr [rbp - 0x78]
    r13 = v2987;

    // 0x141f429f5: mov r9, r13
    r9 = v6146;

    // 0x141f429f8: xor r9, r10
    r9 = v6144;

    // 0x141f429ff: mov rcx, r9
    rcx = v6157;

    // 0x141f42a06: mov r15, r9
    r15 = v6157;

    // 0x141f42a1e: sub r15, r14
    r15 = v6197;

    // 0x141f42a21: mov rcx, r15
    rcx = v6204;

    // 0x141f42a27: sub rcx, rdi
    rcx = v6214;

    // 0x141f42a2a: sub rcx, rax
    rcx = v6222;

    // 0x141f42a2d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3596;

    // 0x141f42a31: mov rax, qword ptr [rbp - 0x18]
    rax = v3227;

    // 0x141f42a41: mov r14, rax
    r14 = v6256;

    // 0x141f42a44: sub rcx, rdx
    rcx = v6230;

    // 0x141f42a58: add rsi, r8
    rsi = v6282;

    // 0x141f42a5b: add rsi, rdx
    rsi = v6290;

    // 0x141f42a6f: mov rsi, rdi
    rsi = v6242;

    // 0x141f42a72: add rcx, rax
    rcx = v6308;

    // 0x141f42a79: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2805;

    // 0x141f42a80: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2913;

    // 0x141f42a84: sub rdx, rcx
    rdx = t1;

    // 0x141f42a92: mov r10, qword ptr [rbp - 0x20]
    r10 = v5544;

    // 0x141f42a96: or rax, r10
    rax = v6371;

    // 0x141f42a9d: add rcx, rax
    rcx = v6343;

    // 0x141f42aa0: mov r8, qword ptr [rbp - 0x88]
    r8 = v2989;

    // 0x141f42aa7: sub r8, rcx
    r8 = t2;

    // 0x141f42aaf: add rax, r8
    rax = v6402;

    // 0x141f42ab2: sub rdx, rax
    rdx = v6345;

    // 0x141f42ab5: add r8, rcx
    r8 = v6384;

    // 0x141f42ab8: mov rax, rdx
    rax = v6414;

    // 0x141f42abb: mov r9, r11
    r9 = v6059;

    // 0x141f42ac2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5795;

    // 0x141f42ac9: sub rcx, rax
    rcx = v6440;

    // 0x141f42acc: sub rdx, rax
    rdx = v6414;

    // 0x141f42acf: add r8, rax
    r8 = v6422;

    // 0x141f42ada: mov rax, rdx
    rax = v6456;

    // 0x141f42add: sub rax, rcx
    rax = v6487;

    // 0x141f42ae0: add r8, rcx
    r8 = v6464;

    // 0x141f42aeb: add r8, rax
    r8 = v6497;

    // 0x141f42af1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x141f42af5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2948;

    // 0x141f42afc: sub rdi, rdx
    rdi = t3;

    // 0x141f42b07: or r11, r9
    r11 = v6549;

    // 0x141f42b0a: mov rax, r11
    rax = v6556;

    // 0x141f42b0d: imul rax, rdi
    rax = v6539;

    // 0x141f42b11: mov rbx, r13
    rbx = v6146;

    // 0x141f42b14: mov rcx, r13
    rcx = v6146;

    // 0x141f42b17: sub rcx, rdx
    rcx = t4;

    // 0x141f42b1a: add rdx, rax
    rdx = t5;

    // 0x141f42b1d: sub rcx, rax
    rcx = t6;

    // 0x141f42b20: sub rdi, rax
    rdi = t7;

    // 0x141f42b27: add rdx, rcx
    rdx = v6581;

    // 0x141f42b2a: mov rax, rdi
    rax = v6597;

    // 0x141f42b2d: sub rax, rcx
    rax = v6617;

    // 0x141f42b34: add rax, rdx
    rax = v6609;

    // 0x141f42b49: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2974;

    // 0x141f42b50: imul rcx, r14
    rcx = t8;

    // 0x141f42b54: or r10, qword ptr [rbp - 0x38]
    r10 = v5399;

    // 0x141f42b58: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5892;

    // 0x141f42b5c: mov rdi, rsi
    rdi = v6667;

    // 0x141f42b5f: mov r13, r9
    r13 = v6432;

    // 0x141f42b69: or rdi, r9
    rdi = v6432;

    // 0x141f42b6c: or rdi, r10
    rdi = v6660;

    // 0x141f42b6f: mov rdx, r10
    rdx = v6660;

    // 0x141f42b72: imul rdx, r14
    rdx = v6654;

    // 0x141f42b80: mov r10, rdx
    r10 = v6700;

    // 0x141f42b83: imul r10, r9
    r10 = t9;

    // 0x141f42b87: add r10, rcx
    r10 = t10;

    // 0x141f42b8a: imul rdx, rax
    rdx = t11;

    // 0x141f42bad: imul rcx, r14
    rcx = t12;

    // 0x141f42bb1: imul r14, r9
    r14 = t13;

    // 0x141f42bb5: add rcx, rdx
    rcx = t14;

    // 0x141f42bb8: add rax, rcx
    rax = t15;

    // 0x141f42bbf: sub rdx, rax
    rdx = v6720;

    // 0x141f42bc2: add rdx, r14
    rdx = t16;

    // 0x141f42bc5: add rcx, qword ptr [rbp - 0x58]
    rcx = v6753;

    // 0x141f42bc9: sub rcx, rax
    rcx = v6789;

    // 0x141f42bcc: add rax, r10
    rax = v6712;

    // 0x141f42bcf: mov r9, rdx
    r9 = v6781;

    // 0x141f42bd6: sub rcx, r9
    rcx = v6797;

    // 0x141f42bd9: sub rdx, r9
    rdx = v6781;

    // 0x141f42bdc: add rax, r9
    rax = v6805;

    // 0x141f42bdf: mov r14, qword ptr [rbp - 0x30]
    r14 = v6262;

    // 0x141f42be7: sub rdx, rcx
    rdx = v6827;

    // 0x141f42bea: add rax, rcx
    rax = v6835;

    // 0x141f42bed: mov r10, qword ptr [rbp - 0x28]
    r10 = v6242;

    // 0x141f42bf5: add rax, rdx
    rax = v6857;

    // 0x141f42bf8: mov r9, qword ptr [rbp - 0x80]
    r9 = v3172;

    // 0x141f42bfc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4863;

    // 0x141f42c03: sub r9, rsi
    r9 = v6879;

    // 0x141f42c0b: mov rdx, rbx
    rdx = v6569;

    // 0x141f42c0e: sub rdx, rsi
    rdx = v6895;

    // 0x141f42c11: sub rdx, r9
    rdx = v6897;

    // 0x141f42c14: mov rcx, rdi
    rcx = v6691;

    // 0x141f42c1b: add r9, rcx
    r9 = v6915;

    // 0x141f42c1e: sub rdx, rcx
    rdx = v6905;

    // 0x141f42c21: add rsi, r9
    rsi = v6919;

    // 0x141f42c2b: add rsi, r9
    rsi = v6951;

    // 0x141f42c2e: sub rdx, r9
    rdx = v6927;

    // 0x141f42c3f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5795;

    // 0x141f42c43: mov r10, rbx
    r10 = v6977;

    // 0x141f42c46: xor r10, r9
    r10 = v6975;

    // 0x141f42c4d: mov rcx, r10
    rcx = v6988;

    // 0x141f42c54: mov r14, r10
    r14 = v6988;

    // 0x141f42c5b: shr r14, cl
    r14 = v7003;

    // 0x141f42c5e: add rdx, rsi
    rdx = v6955;

    // 0x141f42c72: mov r10, rbx
    r10 = v6977;

    // 0x141f42c75: mov rsi, rbx
    rsi = v6977;

    // 0x141f42c78: xor r10, r9
    r10 = v7036;

    // 0x141f42c7f: mov rcx, r10
    rcx = v7049;

    // 0x141f42c86: mov r13, r10
    r13 = v7049;

    // 0x141f42cb1: mov r14, rsi
    r14 = v7040;

    // 0x141f42cb4: xor r14, r9
    r14 = v7105;

    // 0x141f42cbb: mov rcx, r14
    rcx = v7116;

    // 0x141f42cc2: mov r10, r14
    r10 = v7116;

    // 0x141f42ced: xor rsi, r9
    rsi = v7172;

    // 0x141f42cf4: mov rcx, rsi
    rcx = v7181;

    // 0x141f42cfb: mov r10, rsi
    r10 = v7181;

    // 0x141f42d05: or r14, rbx
    r14 = v7098;

    // 0x141f42d22: or rcx, r14
    rcx = v7210;

    // 0x141f42d25: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x141f42d2c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6322;

    // 0x141f42d37: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6631;

    // 0x141f42d4d: mov r8, r14
    r8 = v7258;

    // 0x141f42d54: mov r13, qword ptr [rbp - 0x88]
    r13 = v2989;

    // 0x141f42d5b: mov r9, r13
    r9 = v7323;

    // 0x141f42d5e: and r9, 0xffffffffffffff00
    r9 = t17;

    // 0x141f42d6f: mov rax, qword ptr [rbp - 0x58]
    rax = v3676;

    // 0x141f42d73: mov rsi, rax
    rsi = v7336;

    // 0x141f42d76: xor rsi, r14
    rsi = v7334;

    // 0x141f42d7d: mov rcx, rsi
    rcx = v7347;

    // 0x141f42d84: mov rdx, rsi
    rdx = v7347;

    // 0x141f42d8b: shr rdx, cl
    rdx = v7362;

    // 0x141f42d8e: or r10, r9
    r10 = v7327;

    // 0x141f42d9b: xor rax, r9
    rax = v7383;

    // 0x141f42da2: mov rcx, rax
    rcx = v7392;

    // 0x141f42da9: mov rbx, rax
    rbx = v7392;

    // 0x141f42ddb: imul rax, r10
    rax = t18;

    // 0x141f42de9: imul r10, rdx
    r10 = t19;

    // 0x141f42dfe: add rdx, rax
    rdx = v7461;

    // 0x141f42e01: imul rdx, qword ptr [rbp - 0x48]
    rdx = v7485;

    // 0x141f42e06: add r10, rdx
    r10 = t20;

    // 0x141f42e09: sub rax, rdx
    rax = t21;

    // 0x141f42e0c: mov rcx, r13
    rcx = v7323;

    // 0x141f42e0f: add rcx, rax
    rcx = t22;

    // 0x141f42e12: add rax, qword ptr [rbp - 0x78]
    rax = v7505;

    // 0x141f42e16: imul rdi, rcx
    rdi = v7515;

    // 0x141f42e1a: add r10, rdi
    r10 = t23;

    // 0x141f42e1d: sub rax, rdi
    rax = t24;

    // 0x141f42e20: sub rcx, rdi
    rcx = t25;

    // 0x141f42e23: mov r9, qword ptr [rbp - 0x30]
    r9 = v6262;

    // 0x141f42e2b: add r10, rax
    r10 = v7535;

    // 0x141f42e2e: sub rcx, rax
    rcx = v7551;

    // 0x141f42e31: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6242;

    // 0x141f42e39: add rcx, r10
    rcx = v7565;

    // 0x141f42e51: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3015;

    // 0x141f42e58: sub rdx, rax
    rdx = t26;

    // 0x141f42e65: add rdx, rcx
    rdx = t27;

    // 0x141f42e68: imul r11, rdx
    r11 = v7627;

    // 0x141f42e6c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3002;

    // 0x141f42e73: sub rsi, r11
    rsi = t28;

    // 0x141f42e76: sub rsi, rax
    rsi = t29;

    // 0x141f42e79: add rsi, rcx
    rsi = t30;

    // 0x141f42e80: sub rdx, rsi
    rdx = v7627;

    // 0x141f42e86: add r11, rax
    r11 = t31;

    // 0x141f42e89: add r11, rsi
    r11 = v7685;

    // 0x141f42e96: add rax, r11
    rax = t32;

    // 0x141f42e99: mov r10, rdi
    r10 = v7581;

    // 0x141f42ea0: add rax, rdx
    rax = v7703;

    // 0x141f42eaa: mov r11, r8
    r11 = v7319;

    // 0x141f42ebe: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5544;

    // 0x141f42ec6: sub r12, rax
    r12 = v6084;

    // 0x141f42ed6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6432;

    // 0x141f42ee1: sub r15, rax
    r15 = v6204;

    // 0x141f42ee4: sub r15, rcx
    r15 = v7778;

    // 0x141f42ef4: add rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x141f42ef8: add rax, rcx
    rax = v7804;

    // 0x141f42f0c: add rcx, rdx
    rcx = v7822;

    // 0x141f42f20: mov r8, qword ptr [rbp - 0x38]
    r8 = v5399;

    // 0x141f42f24: imul rax, r8
    rax = v7853;

    // 0x141f42f32: imul r8, rcx
    r8 = v7861;

    // 0x141f42f47: sub r8, rcx
    r8 = v7863;

    // 0x141f42f5c: sub r8, rdx
    r8 = v7881;

    // 0x141f42f70: sub r8, rsi
    r8 = v7903;

    // 0x141f42f84: sub r8, rdi
    r8 = v7925;

    // 0x141f42f87: mov r9, r8
    r9 = v7947;

    // 0x141f42fa2: add rax, rcx
    rax = v7971;

    // 0x141f42fa5: add rax, rdx
    rax = v7979;

    // 0x141f42fa8: add rax, rsi
    rax = v7987;

    // 0x141f42fab: add rax, rdi
    rax = v7995;

    // 0x141f42fae: add rax, r8
    rax = v8003;

    // 0x141f42fc2: mov r12, r11
    r12 = v7736;

    // 0x141f42fcc: pop rbp
    rbp = v2057;

    // 0x1403bebf0: mov rsp, r12
    rsp = v8037;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6520;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7284;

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
    r9 = v6871;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7017;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7587;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7717;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bec00: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t33;
    *(uint8_t*)0x7fff001fee4e = t34;
    *(uint8_t*)0x7fff001fee4d = t35;
    *(uint8_t*)0x7fff001fee4c = t36;
    *(uint8_t*)0x7fff001fee4b = t37;
    *(uint8_t*)0x7fff001fee4a = t38;
    *(uint8_t*)0x7fff001fee49 = t39;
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
    *(uint8_t*)0x7fff001fee77 = t40;
    *(uint8_t*)0x7fff001fee76 = t41;
    *(uint8_t*)0x7fff001fee75 = t42;
    *(uint8_t*)0x7fff001fee74 = t43;
    *(uint8_t*)0x7fff001fee73 = t44;
    *(uint8_t*)0x7fff001fee72 = t45;
    *(uint8_t*)0x7fff001fee71 = t46;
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
    *(uint8_t*)0x7fff001fee97 = t47;
    *(uint8_t*)0x7fff001fee96 = t48;
    *(uint8_t*)0x7fff001fee95 = t49;
    *(uint8_t*)0x7fff001fee94 = t50;
    *(uint8_t*)0x7fff001fee93 = t51;
    *(uint8_t*)0x7fff001fee92 = t52;
    *(uint8_t*)0x7fff001fee91 = t53;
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
    *(uint8_t*)0x7fff001feecf = t54;
    *(uint8_t*)0x7fff001feece = t55;
    *(uint8_t*)0x7fff001feecd = t56;
    *(uint8_t*)0x7fff001feecc = t57;
    *(uint8_t*)0x7fff001feecb = t58;
    *(uint8_t*)0x7fff001feeca = t59;
    *(uint8_t*)0x7fff001feec9 = t60;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t61;
    *(uint8_t*)0x7fff001fee26 = t62;
    *(uint8_t*)0x7fff001fee25 = t63;
    *(uint8_t*)0x7fff001fee24 = t64;
    *(uint8_t*)0x7fff001fee23 = t65;
    *(uint8_t*)0x7fff001fee22 = t66;
    *(uint8_t*)0x7fff001fee21 = t67;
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
    *(uint8_t*)0x7fff001fef2f = t68;
    *(uint8_t*)0x7fff001fef2e = t69;
    *(uint8_t*)0x7fff001fef2d = t70;
    *(uint8_t*)0x7fff001fef2c = t71;
    *(uint8_t*)0x7fff001fef2b = t72;
    *(uint8_t*)0x7fff001fef2a = t73;
    *(uint8_t*)0x7fff001fef29 = t74;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t75;
    *(uint8_t*)0x7fff001fef3e = t76;
    *(uint8_t*)0x7fff001fef3d = t77;
    *(uint8_t*)0x7fff001fef3c = t78;
    *(uint8_t*)0x7fff001fef3b = t79;
    *(uint8_t*)0x7fff001fef3a = t80;
    *(uint8_t*)0x7fff001fef39 = t81;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t82;
    *(uint8_t*)0x7fff001fef46 = t83;
    *(uint8_t*)0x7fff001fef45 = t84;
    *(uint8_t*)0x7fff001fef44 = t85;
    *(uint8_t*)0x7fff001fef43 = t86;
    *(uint8_t*)0x7fff001fef42 = t87;
    *(uint8_t*)0x7fff001fef41 = t88;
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
    *(uint8_t*)0x7fff001fef67 = t89;
    *(uint8_t*)0x7fff001fef66 = t90;
    *(uint8_t*)0x7fff001fef65 = t91;
    *(uint8_t*)0x7fff001fef64 = t92;
    *(uint8_t*)0x7fff001fef63 = t93;
    *(uint8_t*)0x7fff001fef62 = t94;
    *(uint8_t*)0x7fff001fef61 = t95;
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
    *(uint8_t*)0x7fff001fef97 = t96;
    *(uint8_t*)0x7fff001fef96 = t97;
    *(uint8_t*)0x7fff001fef95 = t98;
    *(uint8_t*)0x7fff001fef94 = t99;
    *(uint8_t*)0x7fff001fef93 = t100;
    *(uint8_t*)0x7fff001fef92 = t101;
    *(uint8_t*)0x7fff001fef91 = t102;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t103;
    *(uint8_t*)0x7fff001fef9e = t104;
    *(uint8_t*)0x7fff001fef9d = t105;
    *(uint8_t*)0x7fff001fef9c = t106;
    *(uint8_t*)0x7fff001fef9b = t107;
    *(uint8_t*)0x7fff001fef9a = t108;
    *(uint8_t*)0x7fff001fef99 = t109;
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
    *(uint8_t*)0x7fff001fefb7 = t110;
    *(uint8_t*)0x7fff001fefb6 = t111;
    *(uint8_t*)0x7fff001fefb5 = t112;
    *(uint8_t*)0x7fff001fefb4 = t113;
    *(uint8_t*)0x7fff001fefb3 = t114;
    *(uint8_t*)0x7fff001fefb2 = t115;
    *(uint8_t*)0x7fff001fefb1 = t116;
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

    // 0x14044356f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007c185: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007c196: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f41e98: push rbp
    *(uint8_t*)0x7fff001fee37 = t89;
    *(uint8_t*)0x7fff001fee36 = t90;
    *(uint8_t*)0x7fff001fee35 = t91;
    *(uint8_t*)0x7fff001fee34 = t92;
    *(uint8_t*)0x7fff001fee33 = t93;
    *(uint8_t*)0x7fff001fee32 = t94;
    *(uint8_t*)0x7fff001fee31 = t95;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f41ea7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141f41eb0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t117;
    *(uint8_t*)0x7fff001fed76 = t118;
    *(uint8_t*)0x7fff001fed75 = t119;
    *(uint8_t*)0x7fff001fed74 = t120;
    *(uint8_t*)0x7fff001fed73 = t121;
    *(uint8_t*)0x7fff001fed72 = t122;
    *(uint8_t*)0x7fff001fed71 = t123;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141f41ebc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t124;
    *(uint8_t*)0x7fff001fedd6 = t125;
    *(uint8_t*)0x7fff001fedd5 = t126;
    *(uint8_t*)0x7fff001fedd4 = t127;
    *(uint8_t*)0x7fff001fedd3 = t128;
    *(uint8_t*)0x7fff001fedd2 = t129;
    *(uint8_t*)0x7fff001fedd1 = t130;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141f41ee7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6289270b867bdabd;

    // 0x141f41eea: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f41efa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6289270b867bdabe;

    // 0x141f41f2b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2913;

    // 0x141f41f44: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t131;
    *(uint8_t*)0x7fff001fed6e = t132;
    *(uint8_t*)0x7fff001fed6d = t133;
    *(uint8_t*)0x7fff001fed6c = t134;
    *(uint8_t*)0x7fff001fed6b = t135;
    *(uint8_t*)0x7fff001fed6a = t136;
    *(uint8_t*)0x7fff001fed69 = t137;
    *(uint64_t*)0x7fff001fed68 = v2948;

    // 0x141f41f53: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2961;

    // 0x141f41f62: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t138;
    *(uint8_t*)0x7fff001fed66 = t139;
    *(uint8_t*)0x7fff001fed65 = t140;
    *(uint8_t*)0x7fff001fed64 = t141;
    *(uint8_t*)0x7fff001fed63 = t142;
    *(uint8_t*)0x7fff001fed62 = t143;
    *(uint8_t*)0x7fff001fed61 = t144;
    *(uint64_t*)0x7fff001fed60 = v2974;

    // 0x141f41f79: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t145;
    *(uint8_t*)0x7fff001fedae = t146;
    *(uint8_t*)0x7fff001fedad = t147;
    *(uint8_t*)0x7fff001fedac = t148;
    *(uint8_t*)0x7fff001fedab = t149;
    *(uint8_t*)0x7fff001fedaa = t150;
    *(uint8_t*)0x7fff001feda9 = t151;
    *(uint64_t*)0x7fff001feda8 = v2989;

    // 0x141f41f88: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t152;
    *(uint8_t*)0x7fff001fed4e = t153;
    *(uint8_t*)0x7fff001fed4d = t154;
    *(uint8_t*)0x7fff001fed4c = t155;
    *(uint8_t*)0x7fff001fed4b = t156;
    *(uint8_t*)0x7fff001fed4a = t157;
    *(uint8_t*)0x7fff001fed49 = t158;
    *(uint64_t*)0x7fff001fed48 = v3002;

    // 0x141f41f97: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t159;
    *(uint8_t*)0x7fff001fed56 = t160;
    *(uint8_t*)0x7fff001fed55 = t161;
    *(uint8_t*)0x7fff001fed54 = t162;
    *(uint8_t*)0x7fff001fed53 = t163;
    *(uint8_t*)0x7fff001fed52 = t164;
    *(uint8_t*)0x7fff001fed51 = t165;
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x141f41ff0: mov dword ptr [rdi + rcx], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141f42016: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x141f42032: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3172;

    // 0x141f4204c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xab;
    *(uint8_t*)0x7fff001fede6 = 0x93;
    *(uint8_t*)0x7fff001fede5 = 0x2c;
    *(uint8_t*)0x7fff001fede4 = 0xbd;
    *(uint8_t*)0x7fff001fede3 = 0xa;
    *(uint8_t*)0x7fff001fede2 = 0x65;
    *(uint8_t*)0x7fff001fede1 = 0xcb;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x141f42050: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc797bbcd5574a51a;

    // 0x141f42056: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3227;

    // 0x141f42074: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3253;

    // 0x141f4207b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141f42104: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2987;

    // 0x141f4212a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x55;
    *(uint8_t*)0x7fff001fed7e = 0x5f;
    *(uint8_t*)0x7fff001fed7d = 0x5a;
    *(uint8_t*)0x7fff001fed7c = 0x13;
    *(uint8_t*)0x7fff001fed7b = 0x96;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0xa7;
    *(uint64_t*)0x7fff001fed78 = v3399;

    // 0x141f42181: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f42192: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3596;

    // 0x141f4223e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3676;

    // 0x141f42261: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3721;

    // 0x141f422d3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f422e1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3990;

    // 0x141f42340: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2938;

    // 0x141f4236d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeb229b8441ebb48d;

    // 0x141f42370: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141f42380: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeb229b8441ebb48e;

    // 0x141f42387: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4191;

    // 0x141f4240e: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v4344;

    // 0x141f42542: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4709;

    // 0x141f42637: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4863;

    // 0x141f426f1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5209;

    // 0x141f42778: add qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x8b;
    *(uint8_t*)0x7fff001fedce = 0x97;
    *(uint8_t*)0x7fff001fedcd = 0xda;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x74;
    *(uint8_t*)0x7fff001fedca = 0xc6;
    *(uint8_t*)0x7fff001fedc9 = 0x7a;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141f42786: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5399;

    // 0x141f427d1: mov qword ptr [rbx + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5141;

    // 0x141f427ef: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x164b8d17167ee7ef;

    // 0x141f42803: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5544;

    // 0x141f42839: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x11;
    *(uint8_t*)0x7fff001fed86 = 0x32;
    *(uint8_t*)0x7fff001fed85 = 0xf7;
    *(uint8_t*)0x7fff001fed84 = 0xc0;
    *(uint8_t*)0x7fff001fed83 = 0xb0;
    *(uint8_t*)0x7fff001fed82 = 0x94;
    *(uint8_t*)0x7fff001fed81 = 0x9a;
    *(uint64_t*)0x7fff001fed80 = v5622;

    // 0x141f42925: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5892;

    // 0x141f42943: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5795;

    // 0x141f42978: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x49d576086fa9ee;

    // 0x141f42a75: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xdb;
    *(uint8_t*)0x7fff001fee1e = 0x92;
    *(uint8_t*)0x7fff001fee1d = 0xdb;
    *(uint8_t*)0x7fff001fee1c = 0x69;
    *(uint8_t*)0x7fff001fee1b = 0x51;
    *(uint8_t*)0x7fff001fee1a = 0xa0;
    *(uint8_t*)0x7fff001fee19 = 0xc5;
    *(uint64_t*)0x7fff001fee18 = v6322;

    // 0x141f42ad6: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6262;

    // 0x141f42ae7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6242;

    // 0x141f42b37: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t166;
    *(uint8_t*)0x7fff001fedd6 = t167;
    *(uint8_t*)0x7fff001fedd5 = t168;
    *(uint8_t*)0x7fff001fedd4 = t169;
    *(uint8_t*)0x7fff001fedd3 = t170;
    *(uint8_t*)0x7fff001fedd2 = t171;
    *(uint8_t*)0x7fff001fedd1 = t172;
    *(uint64_t*)0x7fff001fedd0 = v6631;

    // 0x141f42b62: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6432;

    // 0x141f42d30: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0xdb;
    *(uint8_t*)0x7fff001fee46 = 0x92;
    *(uint8_t*)0x7fff001fee45 = 0xdb;
    *(uint8_t*)0x7fff001fee44 = 0x69;
    *(uint8_t*)0x7fff001fee43 = 0x51;
    *(uint8_t*)0x7fff001fee42 = 0xa0;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v7260;

    // 0x141f42d33: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v6520;

    // 0x141f42d3b: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t173;
    *(uint8_t*)0x7fff001fee76 = t174;
    *(uint8_t*)0x7fff001fee75 = t175;
    *(uint8_t*)0x7fff001fee74 = t176;
    *(uint8_t*)0x7fff001fee73 = t177;
    *(uint8_t*)0x7fff001fee72 = t178;
    *(uint8_t*)0x7fff001fee71 = t179;
    *(uint64_t*)0x7fff001fee70 = v7284;

    // 0x141f42d3f: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v6871;

    // 0x141f42d46: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7017;

    // 0x141f42e3c: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
    *(uint64_t*)0x7fff001fef40 = v7587;

    // 0x141f42ea3: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t194;
    *(uint8_t*)0x7fff001fefb6 = t195;
    *(uint8_t*)0x7fff001fefb5 = t196;
    *(uint8_t*)0x7fff001fefb4 = t197;
    *(uint8_t*)0x7fff001fefb3 = t198;
    *(uint8_t*)0x7fff001fefb2 = t199;
    *(uint8_t*)0x7fff001fefb1 = t200;
    *(uint64_t*)0x7fff001fefb0 = v7717;

    // 0x141f42f0f: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3c;
    *(uint8_t*)0x7fff001fefde = 0x67;
    *(uint8_t*)0x7fff001fefdd = 0xb3;
    *(uint8_t*)0x7fff001fefdc = 0xdb;
    *(uint8_t*)0x7fff001fefdb = 0xfa;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v7834;

    // 0x1403bebf3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1403bebf8;

    // 0x1403bec00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x1403bec04;

    // 0x1676: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
