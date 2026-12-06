# Devirtualized pseudocode — chain bdll_1803a19ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a19ba` |
| seed | `0xf168e65d635fc121` |
| insns_emulated | `996` |
| expected_insns | `904` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 1045 |
| stmts after lifting | 1941 |
| constant-only writes before fold | 1274 |
| constant-only writes after fold  | 1274 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x49c7f832a9de11d5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2863 - v2857)
    t2 = (v2923 + v2058)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v3698 - v3700)
    t5 = (v3872 - v3879)
    t6 = (v3889 + v3881)
    t7 = (v3912 - v3879)
    t8 = (v3927 + v3919)
    t9 = (v3966 + v3879)
   t10 = (v4424 - v4426)
   t11 = (v4428 - v4374)
   t12 = (v4462 + v4454)
   t13 = (v4374 + v4426)
   t14 = (v6505 - v6507)
   t15 = (v6637 - v6639)
   t16 = -(v6639)
   t17 = (v6687 + v6695)
   t18 = (v6729 + v6695)
   t19 = (v6882 - v6884)
   t20 = (v7463 * v7461)
   t21 = (v7469 >> 0x20)
   t22 = (v7478 >> 0x3c)
   t23 = (v7471 >> (zext<64>(extract<7:0>(v7480)) & 0x3f))
   t24 = (v7487 ^ v7465)
   t25 = (v7494 * v7461)
   t26 = (v7501 ^ v7459)
   t27 = (v7512 * v7505)
   t28 = (v7518 ^ v7514)
   t29 = (v7505 * v7535)
   t30 = (v7541 ^ v7537)
   t31 = (v7560 * v7457)
   t32 = extract<127:64>((zext<?>(v7560) * zext<?>(v7457)))
   t33 = extract<63:0>(bvudiv(concat(v7563, v7562), 0x0))
   t34 = extract<63:0>(bvurem(concat(v7563, v7562), 0x0))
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
  t126 = extract<63:56>(v2831)
  t127 = extract<55:48>(v2831)
  t128 = extract<47:40>(v2831)
  t129 = extract<39:32>(v2831)
  t130 = extract<31:24>(v2831)
  t131 = extract<23:16>(v2831)
  t132 = extract<15:8>(v2831)
  t133 = extract<63:56>(v2844)
  t134 = extract<55:48>(v2844)
  t135 = extract<47:40>(v2844)
  t136 = extract<39:32>(v2844)
  t137 = extract<31:24>(v2844)
  t138 = extract<23:16>(v2844)
  t139 = extract<15:8>(v2844)
  t140 = extract<63:56>(v2930)
  t141 = extract<55:48>(v2930)
  t142 = extract<47:40>(v2930)
  t143 = extract<39:32>(v2930)
  t144 = extract<31:24>(v2930)
  t145 = extract<23:16>(v2930)
  t146 = extract<15:8>(v2930)
  t147 = extract<63:56>(v2949)
  t148 = extract<55:48>(v2949)
  t149 = extract<47:40>(v2949)
  t150 = extract<39:32>(v2949)
  t151 = extract<31:24>(v2949)
  t152 = extract<23:16>(v2949)
  t153 = extract<15:8>(v2949)
  t154 = extract<63:56>(v2962)
  t155 = extract<55:48>(v2962)
  t156 = extract<47:40>(v2962)
  t157 = extract<39:32>(v2962)
  t158 = extract<31:24>(v2962)
  t159 = extract<23:16>(v2962)
  t160 = extract<15:8>(v2962)
  t161 = extract<63:56>(v2975)
  t162 = extract<55:48>(v2975)
  t163 = extract<47:40>(v2975)
  t164 = extract<39:32>(v2975)
  t165 = extract<31:24>(v2975)
  t166 = extract<23:16>(v2975)
  t167 = extract<15:8>(v2975)
  t168 = extract<63:56>(v3001)
  t169 = extract<55:48>(v3001)
  t170 = extract<47:40>(v3001)
  t171 = extract<39:32>(v3001)
  t172 = extract<31:24>(v3001)
  t173 = extract<23:16>(v3001)
  t174 = extract<15:8>(v3001)
  t175 = extract<63:56>(v3027)
  t176 = extract<55:48>(v3027)
  t177 = extract<47:40>(v3027)
  t178 = extract<39:32>(v3027)
  t179 = extract<31:24>(v3027)
  t180 = extract<23:16>(v3027)
  t181 = extract<15:8>(v3027)
  t182 = extract<63:56>(v3891)
  t183 = extract<55:48>(v3891)
  t184 = extract<47:40>(v3891)
  t185 = extract<39:32>(v3891)
  t186 = extract<31:24>(v3891)
  t187 = extract<23:16>(v3891)
  t188 = extract<15:8>(v3891)
  t189 = extract<63:56>(v3929)
  t190 = extract<55:48>(v3929)
  t191 = extract<47:40>(v3929)
  t192 = extract<39:32>(v3929)
  t193 = extract<31:24>(v3929)
  t194 = extract<23:16>(v3929)
  t195 = extract<15:8>(v3929)
  t196 = extract<63:56>(v3968)
  t197 = extract<55:48>(v3968)
  t198 = extract<47:40>(v3968)
  t199 = extract<39:32>(v3968)
  t200 = extract<31:24>(v3968)
  t201 = extract<23:16>(v3968)
  t202 = extract<15:8>(v3968)
  t203 = extract<63:56>(v3995)
  t204 = extract<55:48>(v3995)
  t205 = extract<47:40>(v3995)
  t206 = extract<39:32>(v3995)
  t207 = extract<31:24>(v3995)
  t208 = extract<23:16>(v3995)
  t209 = extract<15:8>(v3995)
  t210 = extract<63:56>(v4496)
  t211 = extract<55:48>(v4496)
  t212 = extract<47:40>(v4496)
  t213 = extract<39:32>(v4496)
  t214 = extract<31:24>(v4496)
  t215 = extract<23:16>(v4496)
  t216 = extract<15:8>(v4496)
  t217 = extract<63:56>(v6528)
  t218 = extract<55:48>(v6528)
  t219 = extract<47:40>(v6528)
  t220 = extract<39:32>(v6528)
  t221 = extract<31:24>(v6528)
  t222 = extract<23:16>(v6528)
  t223 = extract<15:8>(v6528)
  t224 = extract<63:56>(v6805)
  t225 = extract<55:48>(v6805)
  t226 = extract<47:40>(v6805)
  t227 = extract<39:32>(v6805)
  t228 = extract<31:24>(v6805)
  t229 = extract<23:16>(v6805)
  t230 = extract<15:8>(v6805)
  t231 = extract<63:56>(v7385)
  t232 = extract<55:48>(v7385)
  t233 = extract<47:40>(v7385)
  t234 = extract<39:32>(v7385)
  t235 = extract<31:24>(v7385)
  t236 = extract<23:16>(v7385)
  t237 = extract<15:8>(v7385)
  t238 = extract<63:56>(v7343)
  t239 = extract<55:48>(v7343)
  t240 = extract<47:40>(v7343)
  t241 = extract<39:32>(v7343)
  t242 = extract<31:24>(v7343)
  t243 = extract<23:16>(v7343)
  t244 = extract<15:8>(v7343)
  t245 = extract<63:56>(v7377)
  t246 = extract<55:48>(v7377)
  t247 = extract<47:40>(v7377)
  t248 = extract<39:32>(v7377)
  t249 = extract<31:24>(v7377)
  t250 = extract<23:16>(v7377)
  t251 = extract<15:8>(v7377)
  t252 = (v7371 & v7520)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812ade57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c13f87: mov rbp, rsp
    rbp = v2770;

    // 0x180c13f91: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c13f99: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c13fa2: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c13fab: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c13fb7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c13fc6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c13fce: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180c13fdd: mov rsi, r15
    rsi = v2861;

    // 0x180c13fe0: sub rsi, rax
    rsi = t1;

    // 0x180c1401c: add rcx, qword ptr [r12 + 0x120]
    rcx = t2;

    // 0x180c14028: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180c14034: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c14043: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c14061: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c14070: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c1407c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c14097: mov r8, r14
    r8 = v3040;

    // 0x180c140ab: mov rsi, r8
    rsi = v3077;

    // 0x180c140b2: or r9, rsi
    r9 = v3044;

    // 0x180c140b5: mov rsi, r14
    rsi = v3040;

    // 0x180c140e4: or rsi, r10
    rsi = v3143;

    // 0x180c140e7: mov r9, r14
    r9 = v3040;

    // 0x180c140f5: sete bl
    rbx = t3;

    // 0x180c14106: btr rsi, 0x3f
    rsi = v3164;

    // 0x180c1410b: or rsi, rdi
    rsi = v3213;

    // 0x180c1412c: mov r11, r14
    r11 = v3040;

    // 0x180c14139: mov rdi, r14
    rdi = v3040;

    // 0x180c1414a: or rdi, r10
    rdi = v3254;

    // 0x180c14154: add rdi, rsi
    rdi = v3215;

    // 0x180c14173: mov r10, r14
    r10 = v3040;

    // 0x180c1417c: mov rsi, r14
    rsi = v3040;

    // 0x180c14190: add r8, rsi
    r8 = v3382;

    // 0x180c14197: mov rsi, r15
    rsi = v2861;

    // 0x180c1419d: add rdi, r8
    rdi = v3312;

    // 0x180c141a0: sub rsi, r8
    rsi = v3411;

    // 0x180c141e1: sub r10, r11
    r10 = v3484;

    // 0x180c141f1: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x180c141f8: add r8, r11
    r8 = v3512;

    // 0x180c1420c: add r10, rbx
    r10 = v3530;

    // 0x180c1420f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2904;

    // 0x180c14235: mov r11, rdx
    r11 = v2859;

    // 0x180c1423b: mov rdx, rdi
    rdx = v3569;

    // 0x180c14266: sub rsi, rdi
    rsi = v3631;

    // 0x180c1428e: add rdi, rsi
    rdi = v3663;

    // 0x180c14291: add rdi, r8
    rdi = v3682;

    // 0x180c14294: mov rsi, r15
    rsi = v2861;

    // 0x180c14297: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2949;

    // 0x180c1429b: sub rsi, rdx
    rsi = t4;

    // 0x180c142d4: add rdx, rsi
    rdx = v3727;

    // 0x180c142f8: mov rsi, r15
    rsi = v2861;

    // 0x180c142fe: mov r15, r9
    r15 = v3510;

    // 0x180c14301: sub rsi, rdi
    rsi = v3806;

    // 0x180c14317: add rdx, rdi
    rdx = v3842;

    // 0x180c1431e: add rdx, r8
    rdx = v3850;

    // 0x180c1432e: mov r10, qword ptr [rbp - 0x78]
    r10 = v2930;

    // 0x180c14332: sub rsi, r10
    rsi = t5;

    // 0x180c1433f: add r8, rsi
    r8 = t6;

    // 0x180c14356: sub rsi, r10
    rsi = t7;

    // 0x180c14363: add rdi, rsi
    rdi = t8;

    // 0x180c1436d: mov rsi, r8
    rsi = v3891;

    // 0x180c14374: sub rdi, rsi
    rdi = v3929;

    // 0x180c14385: add r8, r10
    r8 = t9;

    // 0x180c1438f: add rsi, r8
    rsi = v3968;

    // 0x180c14392: add rsi, rdi
    rsi = v3987;

    // 0x180c143d1: add rdx, rsi
    rdx = v4018;

    // 0x180c14405: sub rsi, rdi
    rsi = v4104;

    // 0x180c14418: add rdx, rdi
    rdx = v4130;

    // 0x180c1441f: add rdx, r8
    rdx = v4138;

    // 0x180c14457: add rsi, rdi
    rsi = v4160;

    // 0x180c1447b: mov r9, rax
    r9 = v3337;

    // 0x180c14482: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3014;

    // 0x180c14489: sub rdi, r8
    rdi = v4263;

    // 0x180c14499: add r8, rsi
    r8 = v4209;

    // 0x180c144a9: mov r8, rcx
    r8 = v3550;

    // 0x180c144b0: add rsi, r10
    rsi = v4299;

    // 0x180c144ef: add rsi, rdx
    rsi = v4336;

    // 0x180c144ff: mov rbx, r11
    rbx = v3585;

    // 0x180c1451d: mov rdx, rax
    rdx = v4422;

    // 0x180c14520: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3027;

    // 0x180c14524: sub rdx, rcx
    rdx = t10;

    // 0x180c14527: mov r11, r8
    r11 = v4307;

    // 0x180c14532: sub rdx, rsi
    rdx = t11;

    // 0x180c14535: sub rdx, rdi
    rdx = v4446;

    // 0x180c14542: add r10, rdx
    r10 = t12;

    // 0x180c14545: mov r8, qword ptr [r8 + rcx]
    r8 = v3690;

    // 0x180c14549: add rsi, rcx
    rsi = t13;

    // 0x180c1454c: add rsi, rdi
    rsi = v4474;

    // 0x180c14553: mov r9, r11
    r9 = v4436;

    // 0x180c14556: add rsi, r10
    rsi = v4482;

    // 0x180c1456a: mov rdx, r15
    rdx = v3814;

    // 0x180c1458a: mov rdi, r8
    rdi = v4472;

    // 0x180c14594: mov rcx, rdi
    rcx = v4563;

    // 0x180c1459b: mov rsi, rdi
    rsi = v4563;

    // 0x180c145b2: mov r10, r8
    r10 = v4472;

    // 0x180c145b5: mov r11, r8
    r11 = v4472;

    // 0x180c145bf: mov rcx, r10
    rcx = v4612;

    // 0x180c145c6: mov r8, r10
    r8 = v4612;

    // 0x180c145e5: mov rdi, r11
    rdi = v4603;

    // 0x180c145e8: mov rbx, r11
    rbx = v4603;

    // 0x180c145f2: mov rcx, rdi
    rcx = v4669;

    // 0x180c145f9: mov r11, rdi
    r11 = v4669;

    // 0x180c14624: mov rdi, rbx
    rdi = v4660;

    // 0x180c14632: mov rcx, rdi
    rcx = v4747;

    // 0x180c14639: mov r11, rdi
    r11 = v4747;

    // 0x180c14688: mov r11, rbx
    r11 = v4660;

    // 0x180c14692: mov rcx, r11
    rcx = v4873;

    // 0x180c14699: mov rbx, r11
    rbx = v4873;

    // 0x180c146c4: mov rsi, rcx
    rsi = v4934;

    // 0x180c146d5: mov r10, r14
    r10 = v3040;

    // 0x180c146d8: xor r10, rdx
    r10 = v4954;

    // 0x180c146df: mov rcx, r10
    rcx = v4965;

    // 0x180c146e6: mov r8, r10
    r8 = v4965;

    // 0x180c146fa: mov rbx, r14
    rbx = v3040;

    // 0x180c146fd: xor rbx, r11
    rbx = v4994;

    // 0x180c14704: mov rcx, rbx
    rcx = v5005;

    // 0x180c14712: mov r12, rbx
    r12 = v5005;

    // 0x180c14744: mov r11, r14
    r11 = v3040;

    // 0x180c14747: xor r11, rdx
    r11 = v5083;

    // 0x180c1474e: mov rcx, r11
    rcx = v5094;

    // 0x180c14755: mov rbx, r11
    rbx = v5094;

    // 0x180c1477a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3585;

    // 0x180c14795: sub rdx, rdi
    rdx = v5176;

    // 0x180c147ac: mov r11, r14
    r11 = v3040;

    // 0x180c147af: xor r11, r10
    r11 = v5199;

    // 0x180c147b6: mov rcx, r11
    rcx = v5210;

    // 0x180c147bd: mov r12, r11
    r12 = v5210;

    // 0x180c147f4: xor r14, r10
    r14 = v5285;

    // 0x180c147fb: mov rcx, r14
    rcx = v5294;

    // 0x180c14802: mov r11, r14
    r11 = v5294;

    // 0x180c1480c: mov rcx, rax
    rcx = v5281;

    // 0x180c1482a: add rdx, rdi
    rdx = v5150;

    // 0x180c1482d: mov rax, r11
    rax = v5354;

    // 0x180c14830: sub rax, rdx
    rax = v5380;

    // 0x180c14844: add r15, rdx
    r15 = v5372;

    // 0x180c14851: mov r14, qword ptr [rbp - 0x68]
    r14 = v4660;

    // 0x180c14855: mov rdi, r14
    rdi = v5414;

    // 0x180c1485f: mov rcx, rdi
    rcx = v5425;

    // 0x180c14866: mov rax, rdi
    rax = v5425;

    // 0x180c1487d: mov r9, r14
    r9 = v5414;

    // 0x180c14887: mov rcx, r9
    rcx = v5472;

    // 0x180c1488e: mov rdi, r9
    rdi = v5472;

    // 0x180c148b0: mov r8, r14
    r8 = v5414;

    // 0x180c148ba: mov rcx, r8
    rcx = v5534;

    // 0x180c148c1: mov r9, r8
    r9 = v5534;

    // 0x180c148f1: mov r10, rsi
    r10 = v5154;

    // 0x180c148f4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3337;

    // 0x180c14905: sub r12, r15
    r12 = v5612;

    // 0x180c14927: mov r8, r14
    r8 = v5414;

    // 0x180c14931: mov rcx, r8
    rcx = v5666;

    // 0x180c14938: mov r9, r8
    r9 = v5666;

    // 0x180c14969: mov r8, r14
    r8 = v5414;

    // 0x180c14973: mov rcx, r8
    rcx = v5743;

    // 0x180c1497a: mov r13, r8
    r13 = v5743;

    // 0x180c14981: shr r13, cl
    r13 = v5758;

    // 0x180c14989: mov r11, rsi
    r11 = v5774;

    // 0x180c1499a: sub r13, r15
    r13 = v5805;

    // 0x180c1499d: sub r13, r12
    r13 = v5812;

    // 0x180c149b7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3014;

    // 0x180c149bb: mov rdi, r9
    rdi = v5840;

    // 0x180c149be: xor rdi, rsi
    rdi = v5838;

    // 0x180c149c5: mov rcx, rdi
    rcx = v5851;

    // 0x180c149cc: mov rax, rdi
    rax = v5851;

    // 0x180c149e0: mov r13, r9
    r13 = v5840;

    // 0x180c149e3: xor r13, r8
    r13 = v5880;

    // 0x180c149ea: mov rcx, r13
    rcx = v5891;

    // 0x180c149f1: mov rdx, r13
    rdx = v5891;

    // 0x180c14a23: mov rsi, r9
    rsi = v5840;

    // 0x180c14a26: xor rsi, rax
    rsi = v5958;

    // 0x180c14a2d: mov rcx, rsi
    rcx = v5969;

    // 0x180c14a34: mov r8, rsi
    r8 = v5969;

    // 0x180c14a5c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2904;

    // 0x180c14a67: add rax, r15
    rax = v5404;

    // 0x180c14a74: sub r13, rax
    r13 = v6050;

    // 0x180c14a97: mov r14, r9
    r14 = v5840;

    // 0x180c14a9a: xor r14, rsi
    r14 = v6093;

    // 0x180c14aa1: mov rcx, r14
    rcx = v6104;

    // 0x180c14aa8: mov r8, r14
    r8 = v6104;

    // 0x180c14ad3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4496;

    // 0x180c14ae2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4803;

    // 0x180c14afa: mov r14, r8
    r14 = v6179;

    // 0x180c14b07: xor r9, r10
    r9 = v6188;

    // 0x180c14b0e: mov rcx, r9
    rcx = v6197;

    // 0x180c14b15: mov r8, r9
    r8 = v6197;

    // 0x180c14b2d: mov rcx, r8
    rcx = v6237;

    // 0x180c14b30: sub rcx, r15
    rcx = v6255;

    // 0x180c14b33: sub rcx, r12
    rcx = v6257;

    // 0x180c14b36: sub rcx, rbx
    rcx = v6265;

    // 0x180c14b39: sub rcx, r13
    rcx = v6273;

    // 0x180c14b49: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x180c14b4d: add rax, r13
    rax = v6299;

    // 0x180c14b61: add rcx, rdx
    rcx = v6317;

    // 0x180c14b64: mov r10, rcx
    r10 = v6329;

    // 0x180c14b6b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x180c14b6f: sub rcx, r11
    rcx = v6350;

    // 0x180c14b72: mov r9, qword ptr [rbp - 0x58]
    r9 = v5774;

    // 0x180c14b76: mov rax, r9
    rax = v6360;

    // 0x180c14b7d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2962;

    // 0x180c14b84: sub rdi, r11
    rdi = v6368;

    // 0x180c14b8b: sub rdi, rax
    rdi = v6370;

    // 0x180c14b8e: sub rcx, rax
    rcx = v6352;

    // 0x180c14b96: add rdx, rdi
    rdx = v6396;

    // 0x180c14b99: sub rcx, rdi
    rcx = v6388;

    // 0x180c14ba4: add rcx, rdx
    rcx = v6400;

    // 0x180c14ba7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x180c14bbf: mov rax, qword ptr [rbp - 0x18]
    rax = v3585;

    // 0x180c14bd7: mov rax, qword ptr [rbp - 0xf0]
    rax = v2831;

    // 0x180c14bde: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3001;

    // 0x180c14be5: sub rax, rcx
    rax = t14;

    // 0x180c14bef: add rdx, rcx
    rdx = v6507;

    // 0x180c14bf6: mov rdx, rdi
    rdx = v6439;

    // 0x180c14bf9: mov rax, qword ptr [rbp - 0x90]
    rax = v5354;

    // 0x180c14c11: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5325;

    // 0x180c14c39: add r14, r9
    r14 = v6592;

    // 0x180c14c3c: mov rax, qword ptr [rbp - 0xa8]
    rax = v5158;

    // 0x180c14c47: sub r9, r14
    r9 = v6588;

    // 0x180c14c54: add rbx, r9
    rbx = v6616;

    // 0x180c14c5b: or r11, rax
    r11 = v6602;

    // 0x180c14c5e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2844;

    // 0x180c14c65: mov rax, qword ptr [rbp - 0x78]
    rax = v2930;

    // 0x180c14c69: sub r12, rax
    r12 = t15;

    // 0x180c14c6c: sub rsi, rax
    rsi = t16;

    // 0x180c14c6f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3891;

    // 0x180c14c7a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3929;

    // 0x180c14c81: sub rcx, rax
    rcx = v6663;

    // 0x180c14c84: mov r13, qword ptr [rbp - 0x60]
    r13 = v5622;

    // 0x180c14c8c: sub r12, rax
    r12 = v6641;

    // 0x180c14c8f: sub r12, rcx
    r12 = v6679;

    // 0x180c14c9c: add r12, r10
    r12 = t17;

    // 0x180c14c9f: mov r15, r12
    r15 = v6697;

    // 0x180c14ca2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5774;

    // 0x180c14caa: sub rsi, rax
    rsi = v6649;

    // 0x180c14cad: sub rsi, rcx
    rsi = v6713;

    // 0x180c14cb0: sub rsi, r15
    rsi = v6721;

    // 0x180c14cb3: add rsi, r10
    rsi = t18;

    // 0x180c14cb6: add rax, qword ptr [rbp - 0xc8]
    rax = v3968;

    // 0x180c14cbd: add rax, rcx
    rax = v6745;

    // 0x180c14cc0: sub r12, r15
    r12 = v6697;

    // 0x180c14cc3: add rax, r15
    rax = v6753;

    // 0x180c14cc6: mov r8, qword ptr [rbp - 0x20]
    r8 = v6060;

    // 0x180c14cce: sub r12, rsi
    r12 = v6761;

    // 0x180c14cd1: add rax, rsi
    rax = v6769;

    // 0x180c14cd4: mov r15, qword ptr [rbp - 0x10]
    r15 = v6186;

    // 0x180c14cdc: add rax, r12
    rax = v6791;

    // 0x180c14ce6: or r15, r8
    r15 = v6777;

    // 0x180c14ce9: or r15, rdi
    r15 = v6707;

    // 0x180c14cec: sub r9, rbx
    r9 = v6608;

    // 0x180c14cf9: add rsi, r9
    rsi = v6846;

    // 0x180c14d00: sub r9, rsi
    r9 = v6838;

    // 0x180c14d0d: add r10, r9
    r10 = v6868;

    // 0x180c14d14: mov rax, qword ptr [rbp - 0x100]
    rax = v2975;

    // 0x180c14d1b: mov r13, qword ptr [rbp - 0x68]
    r13 = v4660;

    // 0x180c14d1f: sub rax, r13
    rax = t19;

    // 0x180c14d26: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2988;

    // 0x180c14d30: add r13, rdi
    r13 = v6884;

    // 0x180c14d33: sub rcx, rdi
    rcx = v6900;

    // 0x180c14d36: sub rax, rdi
    rax = v6886;

    // 0x180c14d3d: add r13, rcx
    r13 = v6908;

    // 0x180c14d40: sub rax, rcx
    rax = v6924;

    // 0x180c14d43: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6186;

    // 0x180c14d4b: add rax, r13
    rax = v6936;

    // 0x180c14d55: mov rax, qword ptr [rbp - 0xd8]
    rax = v3569;

    // 0x180c14d5c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4169;

    // 0x180c14d77: add rax, r12
    rax = v6977;

    // 0x180c14d7a: mov r13, qword ptr [rbp - 0x48]
    r13 = v6467;

    // 0x180c14d81: mov rcx, rax
    rcx = v7003;

    // 0x180c14d96: mov rax, qword ptr [rbp - 0x50]
    rax = v3014;

    // 0x180c14d9d: sub rax, r11
    rax = v7039;

    // 0x180c14da0: mov r13, rax
    r13 = v7047;

    // 0x180c14db4: add r12, qword ptr [rbp - 0xe0]
    r12 = v3663;

    // 0x180c14dbb: add r12, r11
    r12 = v7071;

    // 0x180c14dbe: add r12, rax
    r12 = v7079;

    // 0x180c14dc1: mov r11, rdx
    r11 = v6547;

    // 0x180c14dcb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4818;

    // 0x180c14dcf: mov rax, qword ptr [rbp - 0x38]
    rax = v6237;

    // 0x180c14dd6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6571;

    // 0x180c14dda: sub rax, rdx
    rax = v7112;

    // 0x180c14ddd: mov r15, rax
    r15 = v7122;

    // 0x180c14df1: add rcx, rdx
    rcx = v7142;

    // 0x180c14e05: add rdx, rax
    rdx = v7160;

    // 0x180c14e0f: mov r12, r11
    r12 = v7095;

    // 0x180c14e21: sub r9, r10
    r9 = v6860;

    // 0x180c14e2e: add rdx, r9
    rdx = v7207;

    // 0x180c14e35: sub r9, rdx
    r9 = v7199;

    // 0x180c14e42: add r8, r9
    r8 = v7229;

    // 0x180c14e49: add rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x180c14e4d: add rax, r14
    rax = v7243;

    // 0x180c14e50: add rax, rbx
    rax = v7251;

    // 0x180c14e53: add rax, rsi
    rax = v7259;

    // 0x180c14e56: add rax, r10
    rax = v7267;

    // 0x180c14e59: add rax, rdx
    rax = v7275;

    // 0x180c14e5c: add rax, r8
    rax = v7283;

    // 0x180c14e77: pop rbp
    rbp = v2057;

    // 0x1803f617f: mov rsp, r12
    rsp = v7191;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6431;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6528;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6805;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6958;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7087;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7359;

    // 0x18014a178: mov rax, rcx
    rax = v7357;

    // 0x18014a185: mov rsi, rcx
    rsi = v7357;

    // 0x18014a188: imul rsi, r11
    rsi = t20;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7465;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t21;

    // 0x18014a193: mov rcx, rsi
    rcx = v7465;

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
    r11 = v7520;

    // 0x18014a1ea: mov rax, r11
    rax = v7550;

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

    // 0x1803a19d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812ade68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812ade79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c13f86: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c13f95: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x1a;
    *(uint8_t*)0x7fff001fedb6 = 0x8a;
    *(uint8_t*)0x7fff001fedb5 = 0xc8;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0xe1;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180c13f9e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t119;
    *(uint8_t*)0x7fff001fedee = t120;
    *(uint8_t*)0x7fff001feded = t121;
    *(uint8_t*)0x7fff001fedec = t122;
    *(uint8_t*)0x7fff001fedeb = t123;
    *(uint8_t*)0x7fff001fedea = t124;
    *(uint8_t*)0x7fff001fede9 = t125;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x180c13fa7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180c13fb0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t126;
    *(uint8_t*)0x7fff001fed46 = t127;
    *(uint8_t*)0x7fff001fed45 = t128;
    *(uint8_t*)0x7fff001fed44 = t129;
    *(uint8_t*)0x7fff001fed43 = t130;
    *(uint8_t*)0x7fff001fed42 = t131;
    *(uint8_t*)0x7fff001fed41 = t132;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x180c13fbf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t133;
    *(uint8_t*)0x7fff001fed3e = t134;
    *(uint8_t*)0x7fff001fed3d = t135;
    *(uint8_t*)0x7fff001fed3c = t136;
    *(uint8_t*)0x7fff001fed3b = t137;
    *(uint8_t*)0x7fff001fed3a = t138;
    *(uint8_t*)0x7fff001fed39 = t139;
    *(uint64_t*)0x7fff001fed38 = v2844;

    // 0x180c13fed: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa07870fe3549deeb;

    // 0x180c13ff0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c14000: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa07870fe3549deec;

    // 0x180c14007: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x180c14024: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t140;
    *(uint8_t*)0x7fff001fedbe = t141;
    *(uint8_t*)0x7fff001fedbd = t142;
    *(uint8_t*)0x7fff001fedbc = t143;
    *(uint8_t*)0x7fff001fedbb = t144;
    *(uint8_t*)0x7fff001fedba = t145;
    *(uint8_t*)0x7fff001fedb9 = t146;
    *(uint64_t*)0x7fff001fedb8 = v2930;

    // 0x180c14030: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t147;
    *(uint8_t*)0x7fff001fee0e = t148;
    *(uint8_t*)0x7fff001fee0d = t149;
    *(uint8_t*)0x7fff001fee0c = t150;
    *(uint8_t*)0x7fff001fee0b = t151;
    *(uint8_t*)0x7fff001fee0a = t152;
    *(uint8_t*)0x7fff001fee09 = t153;
    *(uint64_t*)0x7fff001fee08 = v2949;

    // 0x180c1403c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t154;
    *(uint8_t*)0x7fff001fed66 = t155;
    *(uint8_t*)0x7fff001fed65 = t156;
    *(uint8_t*)0x7fff001fed64 = t157;
    *(uint8_t*)0x7fff001fed63 = t158;
    *(uint8_t*)0x7fff001fed62 = t159;
    *(uint8_t*)0x7fff001fed61 = t160;
    *(uint64_t*)0x7fff001fed60 = v2962;

    // 0x180c1404b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t161;
    *(uint8_t*)0x7fff001fed36 = t162;
    *(uint8_t*)0x7fff001fed35 = t163;
    *(uint8_t*)0x7fff001fed34 = t164;
    *(uint8_t*)0x7fff001fed33 = t165;
    *(uint8_t*)0x7fff001fed32 = t166;
    *(uint8_t*)0x7fff001fed31 = t167;
    *(uint64_t*)0x7fff001fed30 = v2975;

    // 0x180c1405a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2988;

    // 0x180c14069: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t168;
    *(uint8_t*)0x7fff001fed4e = t169;
    *(uint8_t*)0x7fff001fed4d = t170;
    *(uint8_t*)0x7fff001fed4c = t171;
    *(uint8_t*)0x7fff001fed4b = t172;
    *(uint8_t*)0x7fff001fed4a = t173;
    *(uint8_t*)0x7fff001fed49 = t174;
    *(uint64_t*)0x7fff001fed48 = v3001;

    // 0x180c14078: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3014;

    // 0x180c14084: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t175;
    *(uint8_t*)0x7fff001fee06 = t176;
    *(uint8_t*)0x7fff001fee05 = t177;
    *(uint8_t*)0x7fff001fee04 = t178;
    *(uint8_t*)0x7fff001fee03 = t179;
    *(uint8_t*)0x7fff001fee02 = t180;
    *(uint8_t*)0x7fff001fee01 = t181;
    *(uint64_t*)0x7fff001fee00 = v3027;

    // 0x180c140a0: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c140bf: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c140ee: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1411b: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xeca4da403a187930;

    // 0x180c14140: cmp r10, r11
    *(bytes<0>*)<sym> = v3254;

    // 0x180c14163: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xcbe5c40b9d468f4a;

    // 0x180c14183: cmp r8, r10
    *(bytes<0>*)<sym> = v3350;

    // 0x180c14217: mov qword ptr [rsi + rdi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3542;

    // 0x180c1423e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xd0;
    *(uint8_t*)0x7fff001fed5e = 0x77;
    *(uint8_t*)0x7fff001fed5d = 0x7b;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0x8e;
    *(uint8_t*)0x7fff001fed5a = 0x5d;
    *(uint8_t*)0x7fff001fed59 = 0x54;
    *(uint64_t*)0x7fff001fed58 = v3569;

    // 0x180c14287: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x69;
    *(uint8_t*)0x7fff001fed56 = 0x46;
    *(uint8_t*)0x7fff001fed55 = 0xa4;
    *(uint8_t*)0x7fff001fed54 = 0x40;
    *(uint8_t*)0x7fff001fed53 = 0x53;
    *(uint8_t*)0x7fff001fed52 = 0xdc;
    *(uint8_t*)0x7fff001fed51 = 0x89;
    *(uint64_t*)0x7fff001fed50 = v3663;

    // 0x180c142a2: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7 = 0x69;
    *(uint8_t*)0x6 = 0x46;
    *(uint8_t*)0x5 = 0xa4;
    *(uint8_t*)0x4 = 0x40;
    *(uint8_t*)0x3 = 0x53;
    *(uint8_t*)0x2 = 0xdc;
    *(uint8_t*)0x1 = 0x89;
    *(uint64_t*)0x0 = v3690;

    // 0x180c14342: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t182;
    *(uint8_t*)0x7fff001fed76 = t183;
    *(uint8_t*)0x7fff001fed75 = t184;
    *(uint8_t*)0x7fff001fed74 = t185;
    *(uint8_t*)0x7fff001fed73 = t186;
    *(uint8_t*)0x7fff001fed72 = t187;
    *(uint8_t*)0x7fff001fed71 = t188;
    *(uint64_t*)0x7fff001fed70 = v3891;

    // 0x180c14366: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t189;
    *(uint8_t*)0x7fff001fed7e = t190;
    *(uint8_t*)0x7fff001fed7d = t191;
    *(uint8_t*)0x7fff001fed7c = t192;
    *(uint8_t*)0x7fff001fed7b = t193;
    *(uint8_t*)0x7fff001fed7a = t194;
    *(uint8_t*)0x7fff001fed79 = t195;
    *(uint64_t*)0x7fff001fed78 = v3929;

    // 0x180c14388: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t196;
    *(uint8_t*)0x7fff001fed6e = t197;
    *(uint8_t*)0x7fff001fed6d = t198;
    *(uint8_t*)0x7fff001fed6c = t199;
    *(uint8_t*)0x7fff001fed6b = t200;
    *(uint8_t*)0x7fff001fed6a = t201;
    *(uint8_t*)0x7fff001fed69 = t202;
    *(uint64_t*)0x7fff001fed68 = v3968;

    // 0x180c1439f: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x180330daf = t203;
    *(uint8_t*)0x180330dae = t204;
    *(uint8_t*)0x180330dad = t205;
    *(uint8_t*)0x180330dac = t206;
    *(uint8_t*)0x180330dab = t207;
    *(uint8_t*)0x180330daa = t208;
    *(uint8_t*)0x180330da9 = t209;
    *(uint64_t*)0x180330da8 = v3995;

    // 0x180c1443c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x12;
    *(uint8_t*)0x7fff001fed86 = 0x82;
    *(uint8_t*)0x7fff001fed85 = 0x15;
    *(uint8_t*)0x7fff001fed84 = 0x8c;
    *(uint8_t*)0x7fff001fed83 = 0x4e;
    *(uint8_t*)0x7fff001fed82 = 0xb9;
    *(uint8_t*)0x7fff001fed81 = 0xec;
    *(uint64_t*)0x7fff001fed80 = v4169;

    // 0x180c1447e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3337;

    // 0x180c144bd: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x180330db7 = 0x0;
    *(uint8_t*)0x180330db6 = 0x0;
    *(uint8_t*)0x180330db5 = 0x0;
    *(uint8_t*)0x180330db4 = 0x0;
    *(uint8_t*)0x180330db3 = 0x30;
    *(uint8_t*)0x180330db2 = 0xd9;
    *(uint8_t*)0x180330db1 = 0x81;
    *(uint64_t*)0x180330db0 = v4313;

    // 0x180c14502: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3585;

    // 0x180c14559: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t210;
    *(uint8_t*)0x7fff001fedf6 = t211;
    *(uint8_t*)0x7fff001fedf5 = t212;
    *(uint8_t*)0x7fff001fedf4 = t213;
    *(uint8_t*)0x7fff001fedf3 = t214;
    *(uint8_t*)0x7fff001fedf2 = t215;
    *(uint8_t*)0x7fff001fedf1 = t216;
    *(uint64_t*)0x7fff001fedf0 = v4496;

    // 0x180c14627: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x69;
    *(uint8_t*)0x7fff001fedce = 0x46;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0x53;
    *(uint8_t*)0x7fff001fedca = 0xdc;
    *(uint8_t*)0x7fff001fedc9 = 0x89;
    *(uint64_t*)0x7fff001fedc8 = v4660;

    // 0x180c1465e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4803;

    // 0x180c14665: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x94;
    *(uint8_t*)0x7fff001fee06 = 0xdc;
    *(uint8_t*)0x7fff001fee05 = 0x68;
    *(uint8_t*)0x7fff001fee04 = 0x8f;
    *(uint8_t*)0x7fff001fee03 = 0x10;
    *(uint8_t*)0x7fff001fee02 = 0x83;
    *(uint8_t*)0x7fff001fee01 = 0x85;
    *(uint64_t*)0x7fff001fee00 = v4818;

    // 0x180c146b7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5e7bea875b60ad31;

    // 0x180c146c7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4934;

    // 0x180c1470b: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180c14784: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5158;

    // 0x180c147e0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xab8214e3a456d773;

    // 0x180c14812: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5325;

    // 0x180c14823: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0xb5;
    *(uint8_t*)0x7fff001feda5 = 0x76;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0x56;
    *(uint8_t*)0x7fff001feda2 = 0xf7;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v5354;

    // 0x180c1490c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5622;

    // 0x180c14958: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8891b97fd86fb3ed;

    // 0x180c1498c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5774;

    // 0x180c14a7b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6060;

    // 0x180c14ac6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7bfda180f8424ca3;

    // 0x180c14b29: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xf9;
    *(uint8_t*)0x7fff001fedfe = 0xbc;
    *(uint8_t*)0x7fff001fedfd = 0x85;
    *(uint8_t*)0x7fff001fedfc = 0x7e;
    *(uint8_t*)0x7fff001fedfb = 0x3f;
    *(uint8_t*)0x7fff001fedfa = 0x80;
    *(uint8_t*)0x7fff001fedf9 = 0x70;
    *(uint64_t*)0x7fff001fedf8 = v6237;

    // 0x180c14b67: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x7c;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x83;
    *(uint8_t*)0x7fff001fedf4 = 0xf3;
    *(uint8_t*)0x7fff001fedf3 = 0xde;
    *(uint8_t*)0x7fff001fedf2 = 0xee;
    *(uint8_t*)0x7fff001fedf1 = 0x23;
    *(uint64_t*)0x7fff001fedf0 = v6329;

    // 0x180c14ba0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6186;

    // 0x180c14bae: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x83;
    *(uint8_t*)0x7fff001fee44 = 0xf3;
    *(uint8_t*)0x7fff001fee43 = 0xde;
    *(uint8_t*)0x7fff001fee42 = 0xee;
    *(uint8_t*)0x7fff001fee41 = 0x23;
    *(uint64_t*)0x7fff001fee40 = v6337;

    // 0x180c14bb1: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6431;

    // 0x180c14bc6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x47;
    *(uint8_t*)0x7fff001fedee = 0x9e;
    *(uint8_t*)0x7fff001feded = 0x3d;
    *(uint8_t*)0x7fff001fedec = 0xf1;
    *(uint8_t*)0x7fff001fedeb = 0x21;
    *(uint8_t*)0x7fff001fedea = 0xd;
    *(uint8_t*)0x7fff001fede9 = 0xc;
    *(uint64_t*)0x7fff001fede8 = v6467;

    // 0x180c14bf2: mov qword ptr [rdi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t217;
    *(uint8_t*)0x7fff001feebe = t218;
    *(uint8_t*)0x7fff001feebd = t219;
    *(uint8_t*)0x7fff001feebc = t220;
    *(uint8_t*)0x7fff001feebb = t221;
    *(uint8_t*)0x7fff001feeba = t222;
    *(uint8_t*)0x7fff001feeb9 = t223;
    *(uint64_t*)0x7fff001feeb8 = v6528;

    // 0x180c14c1c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6571;

    // 0x180c14cdf: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t224;
    *(uint8_t*)0x7fff001feec6 = t225;
    *(uint8_t*)0x7fff001feec5 = t226;
    *(uint8_t*)0x7fff001feec4 = t227;
    *(uint8_t*)0x7fff001feec3 = t228;
    *(uint8_t*)0x7fff001feec2 = t229;
    *(uint8_t*)0x7fff001feec1 = t230;
    *(uint64_t*)0x7fff001feec0 = v6805;

    // 0x180c14d4e: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x69;
    *(uint8_t*)0x7fff001fef0e = 0x46;
    *(uint8_t*)0x7fff001fef0d = 0xa4;
    *(uint8_t*)0x7fff001fef0c = 0x40;
    *(uint8_t*)0x7fff001fef0b = 0x53;
    *(uint8_t*)0x7fff001fef0a = 0xdc;
    *(uint8_t*)0x7fff001fef09 = 0x89;
    *(uint64_t*)0x7fff001fef08 = v6958;

    // 0x180c14dc4: mov qword ptr [rdx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x69;
    *(uint8_t*)0x7fff001fefb6 = 0x46;
    *(uint8_t*)0x7fff001fefb5 = 0xa4;
    *(uint8_t*)0x7fff001fefb4 = 0x40;
    *(uint8_t*)0x7fff001fefb3 = 0x53;
    *(uint8_t*)0x7fff001fefb2 = 0xdc;
    *(uint8_t*)0x7fff001fefb1 = 0x89;
    *(uint64_t*)0x7fff001fefb0 = v7087;

    // 0x180c14e08: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x7;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0xf0;
    *(uint8_t*)0x7fff001fefdc = 0x8e;
    *(uint8_t*)0x7fff001fefdb = 0x66;
    *(uint8_t*)0x7fff001fefda = 0xfe;
    *(uint8_t*)0x7fff001fefd9 = 0xb0;
    *(uint64_t*)0x7fff001fefd8 = v7172;

    // 0x1803f6182: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1803f6187;

    // 0x1803f618f: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x1803f6194;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t231;
    *(uint8_t*)0x7fff001feff6 = t232;
    *(uint8_t*)0x7fff001feff5 = t233;
    *(uint8_t*)0x7fff001feff4 = t234;
    *(uint8_t*)0x7fff001feff3 = t235;
    *(uint8_t*)0x7fff001feff2 = t236;
    *(uint8_t*)0x7fff001feff1 = t237;
    *(uint64_t*)0x7fff001feff0 = v7385;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t238;
    *(uint8_t*)0x7fff001fefee = t239;
    *(uint8_t*)0x7fff001fefed = t240;
    *(uint8_t*)0x7fff001fefec = t241;
    *(uint8_t*)0x7fff001fefeb = t242;
    *(uint8_t*)0x7fff001fefea = t243;
    *(uint8_t*)0x7fff001fefe9 = t244;
    *(uint64_t*)0x7fff001fefe8 = v7343;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t245;
    *(uint8_t*)0x7fff001fefe6 = t246;
    *(uint8_t*)0x7fff001fefe5 = t247;
    *(uint8_t*)0x7fff001fefe4 = t248;
    *(uint8_t*)0x7fff001fefe3 = t249;
    *(uint8_t*)0x7fff001fefe2 = t250;
    *(uint8_t*)0x7fff001fefe1 = t251;
    *(uint64_t*)0x7fff001fefe0 = v7377;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7371;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t252;
```
