# Devirtualized pseudocode — chain adll_18221a8b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221a8b3` |
| seed | `0xc49495618d61780b` |
| insns_emulated | `1005` |
| expected_insns | `914` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 904 |
| raw mem_writes | 1009 |
| stmts after lifting | 1913 |
| constant-only writes before fold | 1305 |
| constant-only writes after fold  | 1305 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x379579ca111130ff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3469 - v2805)
    t3 = (v4121 - v2956)
    t4 = (v2956 - v3467)
    t5 = (v4158 + v4148)
    t6 = (v4173 + v4165)
    t7 = (v4185 + v4148)
    t8 = (v4192 - v4200)
    t9 = (v4214 + v4206)
   t10 = (v4224 + v4200)
   t11 = (v4228 + v2782)
   t12 = (v4389 + 0xffffffffffffffd0)
   t13 = -(v4228)
   t14 = (v6172 - v6170)
   t15 = (v6234 - v6236)
   t16 = -(v6236)
   t17 = (v6238 - v6278)
   t18 = (v6262 - v6300)
   t19 = (v6330 + v6278)
   t20 = (v6332 + v6322)
   t21 = (v6286 - v6322)
   t22 = (v6322 + v6278)
   t23 = -(v6380)
   t24 = (v6457 - v6493)
   t25 = (v6519 - v6561)
   t26 = (v6698 - v6696)
   t27 = (v6712 - v6696)
   t28 = (v6700 - v6736)
   t29 = (v6722 - v6760)
   t30 = (v6790 + v6736)
   t31 = (v6792 + v6782)
   t32 = (v6744 - v6782)
   t33 = (v6782 + v6736)
   t34 = -(v6838)
   t35 = extract<63:0>(bvudiv(0xd25df16379579ca111130ff, zext<?>(v7382)))
   t36 = extract<63:0>(bvurem(0xd25df16379579ca111130ff, zext<?>(v7382)))
   t37 = extract<63:56>(v2056)
   t38 = extract<55:48>(v2056)
   t39 = extract<47:40>(v2056)
   t40 = extract<39:32>(v2056)
   t41 = extract<31:24>(v2056)
   t42 = extract<23:16>(v2056)
   t43 = extract<15:8>(v2056)
   t44 = extract<63:56>(v2055)
   t45 = extract<55:48>(v2055)
   t46 = extract<47:40>(v2055)
   t47 = extract<39:32>(v2055)
   t48 = extract<31:24>(v2055)
   t49 = extract<23:16>(v2055)
   t50 = extract<15:8>(v2055)
   t51 = extract<63:56>(v2049)
   t52 = extract<55:48>(v2049)
   t53 = extract<47:40>(v2049)
   t54 = extract<39:32>(v2049)
   t55 = extract<31:24>(v2049)
   t56 = extract<23:16>(v2049)
   t57 = extract<15:8>(v2049)
   t58 = extract<63:56>(v2053)
   t59 = extract<55:48>(v2053)
   t60 = extract<47:40>(v2053)
   t61 = extract<39:32>(v2053)
   t62 = extract<31:24>(v2053)
   t63 = extract<23:16>(v2053)
   t64 = extract<15:8>(v2053)
   t65 = extract<63:56>(v2054)
   t66 = extract<55:48>(v2054)
   t67 = extract<47:40>(v2054)
   t68 = extract<39:32>(v2054)
   t69 = extract<31:24>(v2054)
   t70 = extract<23:16>(v2054)
   t71 = extract<15:8>(v2054)
   t72 = extract<63:56>(v2050)
   t73 = extract<55:48>(v2050)
   t74 = extract<47:40>(v2050)
   t75 = extract<39:32>(v2050)
   t76 = extract<31:24>(v2050)
   t77 = extract<23:16>(v2050)
   t78 = extract<15:8>(v2050)
   t79 = extract<63:56>(v2059)
   t80 = extract<55:48>(v2059)
   t81 = extract<47:40>(v2059)
   t82 = extract<39:32>(v2059)
   t83 = extract<31:24>(v2059)
   t84 = extract<23:16>(v2059)
   t85 = extract<15:8>(v2059)
   t86 = extract<63:56>(v2058)
   t87 = extract<55:48>(v2058)
   t88 = extract<47:40>(v2058)
   t89 = extract<39:32>(v2058)
   t90 = extract<31:24>(v2058)
   t91 = extract<23:16>(v2058)
   t92 = extract<15:8>(v2058)
   t93 = extract<63:56>(v2057)
   t94 = extract<55:48>(v2057)
   t95 = extract<47:40>(v2057)
   t96 = extract<39:32>(v2057)
   t97 = extract<31:24>(v2057)
   t98 = extract<23:16>(v2057)
   t99 = extract<15:8>(v2057)
  t100 = extract<63:56>(v2048)
  t101 = extract<55:48>(v2048)
  t102 = extract<47:40>(v2048)
  t103 = extract<39:32>(v2048)
  t104 = extract<31:24>(v2048)
  t105 = extract<23:16>(v2048)
  t106 = extract<15:8>(v2048)
  t107 = extract<63:56>(v2051)
  t108 = extract<55:48>(v2051)
  t109 = extract<47:40>(v2051)
  t110 = extract<39:32>(v2051)
  t111 = extract<31:24>(v2051)
  t112 = extract<23:16>(v2051)
  t113 = extract<15:8>(v2051)
  t114 = extract<63:56>(v2820)
  t115 = extract<55:48>(v2820)
  t116 = extract<47:40>(v2820)
  t117 = extract<39:32>(v2820)
  t118 = extract<31:24>(v2820)
  t119 = extract<23:16>(v2820)
  t120 = extract<15:8>(v2820)
  t121 = extract<63:56>(v2943)
  t122 = extract<55:48>(v2943)
  t123 = extract<47:40>(v2943)
  t124 = extract<39:32>(v2943)
  t125 = extract<31:24>(v2943)
  t126 = extract<23:16>(v2943)
  t127 = extract<15:8>(v2943)
  t128 = extract<63:56>(v2958)
  t129 = extract<55:48>(v2958)
  t130 = extract<47:40>(v2958)
  t131 = extract<39:32>(v2958)
  t132 = extract<31:24>(v2958)
  t133 = extract<23:16>(v2958)
  t134 = extract<15:8>(v2958)
  t135 = extract<63:56>(v2971)
  t136 = extract<55:48>(v2971)
  t137 = extract<47:40>(v2971)
  t138 = extract<39:32>(v2971)
  t139 = extract<31:24>(v2971)
  t140 = extract<23:16>(v2971)
  t141 = extract<15:8>(v2971)
  t142 = extract<63:56>(v2984)
  t143 = extract<55:48>(v2984)
  t144 = extract<47:40>(v2984)
  t145 = extract<39:32>(v2984)
  t146 = extract<31:24>(v2984)
  t147 = extract<23:16>(v2984)
  t148 = extract<15:8>(v2984)
  t149 = extract<63:56>(v2997)
  t150 = extract<55:48>(v2997)
  t151 = extract<47:40>(v2997)
  t152 = extract<39:32>(v2997)
  t153 = extract<31:24>(v2997)
  t154 = extract<23:16>(v2997)
  t155 = extract<15:8>(v2997)
  t156 = extract<63:56>(v4391)
  t157 = extract<55:48>(v4391)
  t158 = extract<47:40>(v4391)
  t159 = extract<39:32>(v4391)
  t160 = extract<31:24>(v4391)
  t161 = extract<23:16>(v4391)
  t162 = extract<15:8>(v4391)
  t163 = extract<63:56>(v6432)
  t164 = extract<55:48>(v6432)
  t165 = extract<47:40>(v6432)
  t166 = extract<39:32>(v6432)
  t167 = extract<31:24>(v6432)
  t168 = extract<23:16>(v6432)
  t169 = extract<15:8>(v6432)
  t170 = extract<63:56>(v6888)
  t171 = extract<55:48>(v6888)
  t172 = extract<47:40>(v6888)
  t173 = extract<39:32>(v6888)
  t174 = extract<31:24>(v6888)
  t175 = extract<23:16>(v6888)
  t176 = extract<15:8>(v6888)
  t177 = extract<63:56>(v7408)
  t178 = extract<55:48>(v7408)
  t179 = extract<47:40>(v7408)
  t180 = extract<39:32>(v7408)
  t181 = extract<31:24>(v7408)
  t182 = extract<23:16>(v7408)
  t183 = extract<15:8>(v7408)
  t184 = extract<63:56>(v7398)
  t185 = extract<55:48>(v7398)
  t186 = extract<47:40>(v7398)
  t187 = extract<39:32>(v7398)
  t188 = extract<31:24>(v7398)
  t189 = extract<23:16>(v7398)
  t190 = extract<15:8>(v7398)
  t191 = extract<63:56>(v7364)
  t192 = extract<55:48>(v7364)
  t193 = extract<47:40>(v7364)
  t194 = extract<39:32>(v7364)
  t195 = extract<31:24>(v7364)
  t196 = extract<23:16>(v7364)
  t197 = extract<15:8>(v7364)
  t198 = (v7420 & v7539)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18228e521: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182290f1e: mov rbp, rsp
    rbp = v2770;

    // 0x182290f28: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182290f30: mov r8, qword ptr [r12 + 8]
    r8 = v2056;

    // 0x182290f41: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182290f4d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x182290f52: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x182290f5e: mov r9, rax
    r9 = v2837;

    // 0x182290f61: mov r14, rax
    r14 = v2837;

    // 0x182290f64: sub r9, rdx
    r9 = t1;

    // 0x182290fbf: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182290fcb: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182290fd0: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x182290fdc: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x182290feb: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x182290ffa: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x182291009: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x182291015: mov rcx, qword ptr [r12 + 0x190]
    rcx = v2652;

    // 0x182291032: mov r10, rdx
    r10 = v3025;

    // 0x182291035: mov rbx, rdx
    rbx = v3025;

    // 0x18229104b: add r9, r10
    r9 = v3072;

    // 0x18229104e: imul r9, rsi
    r9 = v3080;

    // 0x182291075: mov r14, rbx
    r14 = v3040;

    // 0x182291081: mov r10, r14
    r10 = v3125;

    // 0x182291084: mov r15, r14
    r15 = v3125;

    // 0x1822910a0: mov r12, r10
    r12 = v3181;

    // 0x1822910a7: or rbx, r12
    rbx = v3135;

    // 0x1822910aa: mov r12, r15
    r12 = v3144;

    // 0x1822910dd: add r10, r13
    r10 = v3274;

    // 0x1822910e7: add r10, r9
    r10 = v3088;

    // 0x182291124: imul r14, rdx
    r14 = v3338;

    // 0x182291175: imul rbx, rdx
    rbx = v3437;

    // 0x18229117c: mov r14, r15
    r14 = v3272;

    // 0x18229117f: mov r9, r15
    r9 = v3272;

    // 0x182291182: sub r9, r8
    r9 = t2;

    // 0x182291185: mov r15, qword ptr [rbp - 0x20]
    r15 = v2926;

    // 0x182291191: mov r8, rcx
    r8 = v3023;

    // 0x182291194: mov r12, rcx
    r12 = v3023;

    // 0x1822911c7: imul r10, rsi
    r10 = v3527;

    // 0x1822911db: imul r8, rdx
    r8 = v3566;

    // 0x182291236: imul rbx, rdx
    rbx = v3625;

    // 0x18229126b: imul r8, rsi
    r8 = v3727;

    // 0x18229128f: imul r10, rdx
    r10 = v3766;

    // 0x1822912bd: add r8, rbx
    r8 = v3821;

    // 0x1822912cd: mov r13, qword ptr [rbp - 0x58]
    r13 = v3010;

    // 0x1822912d1: sub r9, r13
    r9 = v3843;

    // 0x1822912e1: imul r10, rsi
    r10 = v3862;

    // 0x1822912f9: sub r9, r13
    r9 = v3876;

    // 0x18229130c: imul rbx, rdx
    rbx = v3912;

    // 0x182291317: lea r9, [rbx + r13]
    r9 = v3935;

    // 0x182291322: add rbx, r9
    rbx = v3943;

    // 0x182291340: mov r9, r14
    r9 = v3467;

    // 0x18229135d: imul r10, rsi
    r10 = v4018;

    // 0x18229138b: mov r12, rdi
    r12 = v2882;

    // 0x182291395: add r8, rbx
    r8 = v4073;

    // 0x1822913ad: mov r8, r14
    r8 = v3467;

    // 0x1822913b0: sub r8, rax
    r8 = t3;

    // 0x1822913b7: mov rcx, qword ptr [r8 + rax]
    rcx = v3459;

    // 0x1822913bf: sub rax, r14
    rax = t4;

    // 0x1822913cf: add rcx, rax
    rcx = t5;

    // 0x1822913dc: add rdi, rcx
    rdi = t6;

    // 0x1822913ec: add rcx, rax
    rcx = t7;

    // 0x1822913ef: imul rdi, rsi
    rdi = v4175;

    // 0x1822913f3: mov r15, rsi
    r15 = v2901;

    // 0x1822913f6: sub rcx, rdi
    rcx = t8;

    // 0x182291403: add rax, rcx
    rax = t9;

    // 0x182291406: imul rax, rdx
    rax = v4216;

    // 0x18229140a: add rax, rdi
    rax = t10;

    // 0x182291417: mov r9, r13
    r9 = v3850;

    // 0x18229141a: xor r9, r8
    r9 = v4236;

    // 0x182291421: mov rcx, r9
    rcx = v4247;

    // 0x182291428: mov rdi, r9
    rdi = v4247;

    // 0x18229143f: mov r10, r13
    r10 = v3850;

    // 0x182291442: xor r10, r9
    r10 = v4283;

    // 0x182291449: mov rcx, r10
    rcx = v4294;

    // 0x182291450: mov rbx, r10
    rbx = v4294;

    // 0x18229146f: mov r9, r13
    r9 = v3850;

    // 0x182291472: xor r9, r8
    r9 = v4338;

    // 0x182291479: mov rcx, r9
    rcx = v4349;

    // 0x182291480: mov r10, r9
    r10 = v4349;

    // 0x182291491: lea rcx, [rax + rbp]
    rcx = t11;

    // 0x182291495: add rcx, -0x30
    rcx = t12;

    // 0x18229149d: neg rax
    rax = t13;

    // 0x1822914de: mov r9, r13
    r9 = v3850;

    // 0x1822914e1: xor r9, r8
    r9 = v4487;

    // 0x1822914e8: mov rcx, r9
    rcx = v4498;

    // 0x1822914ef: mov r10, r9
    r10 = v4498;

    // 0x182291520: mov r9, r13
    r9 = v3850;

    // 0x182291523: xor r9, r8
    r9 = v4564;

    // 0x18229152a: mov rcx, r9
    rcx = v4575;

    // 0x182291531: mov r10, r9
    r10 = v4575;

    // 0x182291569: mov r9, r13
    r9 = v3850;

    // 0x18229156c: xor r9, r8
    r9 = v4662;

    // 0x182291573: mov rcx, r9
    rcx = v4673;

    // 0x18229157a: mov rdi, r9
    rdi = v4673;

    // 0x18229158e: mov rbx, r13
    rbx = v3850;

    // 0x182291591: xor rbx, r10
    rbx = v4702;

    // 0x182291598: mov rcx, rbx
    rcx = v4713;

    // 0x18229159f: mov r12, rbx
    r12 = v4713;

    // 0x1822915d1: mov r10, r13
    r10 = v3850;

    // 0x1822915d4: xor r10, r8
    r10 = v4780;

    // 0x1822915db: mov rcx, r10
    rcx = v4791;

    // 0x1822915e2: mov rbx, r10
    rbx = v4791;

    // 0x18229161d: mov r14, r11
    r14 = v2835;

    // 0x182291620: mov rdx, r15
    rdx = v4204;

    // 0x182291636: sub r8, rax
    r8 = v4908;

    // 0x182291639: imul r8, rsi
    r8 = v4910;

    // 0x18229164d: mov r10, r13
    r10 = v3850;

    // 0x182291650: xor r10, r9
    r10 = v4931;

    // 0x182291657: mov rcx, r10
    rcx = v4942;

    // 0x18229165e: mov r12, r10
    r12 = v4942;

    // 0x182291688: mov rsi, r9
    rsi = v5013;

    // 0x182291695: xor r13, r9
    r13 = v5017;

    // 0x18229169c: mov rcx, r13
    rcx = v5026;

    // 0x1822916a3: mov rbx, r13
    rbx = v5026;

    // 0x1822916aa: shr rbx, cl
    rbx = v5041;

    // 0x1822916c0: add r8, rax
    r8 = v4918;

    // 0x1822916d7: add r13, r8
    r13 = v5093;

    // 0x1822916e4: mov r11, qword ptr [rbp - 0x10]
    r11 = v3125;

    // 0x1822916e8: mov r8, r11
    r8 = v5133;

    // 0x1822916eb: xor r8, rdi
    r8 = v5131;

    // 0x1822916f2: mov rcx, r8
    rcx = v5144;

    // 0x1822916f9: mov rsi, r8
    rsi = v5144;

    // 0x182291710: mov r10, r11
    r10 = v5133;

    // 0x182291713: xor r10, r9
    r10 = v5180;

    // 0x18229171a: mov rcx, r10
    rcx = v5191;

    // 0x182291721: mov r8, r10
    r8 = v5191;

    // 0x182291743: mov r9, r11
    r9 = v5133;

    // 0x182291746: xor r9, rdi
    r9 = v5242;

    // 0x18229174d: mov rcx, r9
    rcx = v5253;

    // 0x182291754: mov r10, r9
    r10 = v5253;

    // 0x182291782: mov r12, r14
    r12 = v4886;

    // 0x18229178c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3123;

    // 0x1822917a6: imul r14, rax
    r14 = v5344;

    // 0x1822917bc: mov r8, r11
    r8 = v5133;

    // 0x1822917bf: xor r8, rdi
    r8 = v5385;

    // 0x1822917c6: mov rcx, r8
    rcx = v5396;

    // 0x1822917cd: mov r9, r8
    r9 = v5396;

    // 0x1822917fb: mov r8, rax
    r8 = v5459;

    // 0x18229180c: mov rax, r11
    rax = v5133;

    // 0x18229180f: xor rax, rdi
    rax = v5479;

    // 0x182291816: mov rcx, rax
    rcx = v5490;

    // 0x18229181d: mov r9, rax
    r9 = v5490;

    // 0x18229184e: mov rax, qword ptr [rbp - 0x98]
    rax = v4108;

    // 0x182291855: mov rdx, rax
    rdx = v5565;

    // 0x182291858: xor rdx, rdi
    rdx = v5563;

    // 0x18229185f: mov rcx, rdx
    rcx = v5576;

    // 0x182291866: mov rsi, rdx
    rsi = v5576;

    // 0x18229187d: mov r11, rax
    r11 = v5565;

    // 0x182291880: xor r11, r9
    r11 = v5612;

    // 0x182291887: mov rcx, r11
    rcx = v5623;

    // 0x18229188e: mov rdx, r11
    rdx = v5623;

    // 0x1822918b0: mov r9, rax
    r9 = v5565;

    // 0x1822918b3: mov r15, rax
    r15 = v5565;

    // 0x1822918b6: xor r9, rdi
    r9 = v5674;

    // 0x1822918bd: mov rcx, r9
    rcx = v5687;

    // 0x1822918c4: mov r11, r9
    r11 = v5687;

    // 0x1822918f9: mov r11, qword ptr [rbp - 0x90]
    r11 = v2882;

    // 0x182291903: lea rsi, [r14 + r10]
    rsi = v5365;

    // 0x182291935: mov r12, r15
    r12 = v5678;

    // 0x182291938: xor r12, r9
    r12 = v5820;

    // 0x18229193f: mov rcx, r12
    rcx = v5831;

    // 0x182291946: mov r11, r12
    r11 = v5831;

    // 0x18229196a: mov rax, qword ptr [rbp - 0x40]
    rax = v4391;

    // 0x18229196e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4418;

    // 0x182291984: mov r9, r15
    r9 = v5678;

    // 0x182291987: mov r12, r15
    r12 = v5678;

    // 0x18229198a: xor r9, r11
    r9 = v5903;

    // 0x182291991: mov rcx, r9
    rcx = v5916;

    // 0x182291998: mov r15, r9
    r15 = v5916;

    // 0x1822919b6: mov rcx, r15
    rcx = v5965;

    // 0x1822919bf: sub rcx, r10
    rcx = v5993;

    // 0x1822919c2: sub rcx, rdi
    rcx = v6001;

    // 0x1822919d6: add rsi, rdi
    rsi = v6027;

    // 0x1822919ea: add rcx, rdx
    rcx = v6045;

    // 0x1822919ed: mov rdi, rcx
    rdi = v6057;

    // 0x182291a16: mov r15, qword ptr [rbp - 0x20]
    r15 = v5057;

    // 0x182291a23: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5459;

    // 0x182291a2e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2807;

    // 0x182291a35: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2943;

    // 0x182291a3c: sub rsi, rcx
    rsi = t14;

    // 0x182291a45: mov r14, r8
    r14 = v5947;

    // 0x182291a4c: add rdx, rcx
    rdx = v6170;

    // 0x182291a4f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x182291a5a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2958;

    // 0x182291a61: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2971;

    // 0x182291a68: sub r8, r9
    r8 = t15;

    // 0x182291a6b: mov r10, qword ptr [rbp - 0x80]
    r10 = v4849;

    // 0x182291a6f: mov rdx, r10
    rdx = v6246;

    // 0x182291a76: sub rax, r9
    rax = t16;

    // 0x182291a79: sub rax, rdx
    rax = v6254;

    // 0x182291a7c: mov rsi, rax
    rsi = v6262;

    // 0x182291a7f: mov r11, qword ptr [rbp - 0x88]
    r11 = v4890;

    // 0x182291a86: imul rsi, r11
    rsi = v6270;

    // 0x182291a8a: add rdx, rsi
    rdx = v6274;

    // 0x182291a8d: sub r8, rdx
    r8 = t17;

    // 0x182291a90: mov rdi, r8
    rdi = v6286;

    // 0x182291a97: add rsi, rdi
    rsi = v6274;

    // 0x182291a9a: sub rax, rsi
    rax = t18;

    // 0x182291a9d: mov r13, qword ptr [rbp - 0x70]
    r13 = v5352;

    // 0x182291aa1: imul rax, r13
    rax = v6308;

    // 0x182291aa5: add rax, rdi
    rax = v6318;

    // 0x182291aa8: mov rsi, r9
    rsi = v6236;

    // 0x182291aab: add rsi, rdx
    rsi = t19;

    // 0x182291aae: add rsi, rax
    rsi = t20;

    // 0x182291ab1: sub r8, rax
    r8 = t21;

    // 0x182291ab4: add rax, rdx
    rax = t22;

    // 0x182291ab7: mov rdx, r8
    rdx = v6348;

    // 0x182291aba: mov rcx, rbx
    rcx = v6152;

    // 0x182291ac1: add rsi, rdx
    rsi = v6340;

    // 0x182291ac4: add rax, rdx
    rax = v6356;

    // 0x182291ac7: sub r8, rdx
    r8 = v6348;

    // 0x182291aca: neg rax
    rax = t23;

    // 0x182291acd: mov r15, qword ptr [rbp - 0x10]
    r15 = v5787;

    // 0x182291ad5: add rsi, rax
    rsi = v6372;

    // 0x182291ad8: mov rdx, r8
    rdx = v6388;

    // 0x182291adb: sub rdx, rax
    rdx = v6418;

    // 0x182291ae2: add rdx, rsi
    rdx = v6410;

    // 0x182291ae5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2673;

    // 0x182291aed: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2984;

    // 0x182291af4: mov r9, r12
    r9 = v5907;

    // 0x182291af7: sub rdi, r12
    rdi = v6453;

    // 0x182291afa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3635;

    // 0x182291b01: sub rdx, r12
    rdx = v6465;

    // 0x182291b04: mov rax, r10
    rax = v6246;

    // 0x182291b0b: sub rdx, rax
    rdx = v6467;

    // 0x182291b0e: imul rdx, r11
    rdx = v6481;

    // 0x182291b12: add rdx, rax
    rdx = v6489;

    // 0x182291b15: mov rax, qword ptr [rbp - 0xa8]
    rax = v3597;

    // 0x182291b1f: sub rax, r12
    rax = v6503;

    // 0x182291b22: sub rdi, rdx
    rdi = t24;

    // 0x182291b25: mov rsi, rdx
    rsi = v6493;

    // 0x182291b28: mov rdx, rdi
    rdx = v6519;

    // 0x182291b30: sub rax, rdx
    rax = v6511;

    // 0x182291b33: mov r8, rax
    r8 = v6535;

    // 0x182291b43: imul rax, r13
    rax = v6547;

    // 0x182291b47: mov r12, r13
    r12 = v6316;

    // 0x182291b4a: add rax, rdx
    rax = v6555;

    // 0x182291b4d: lea rdx, [rsi + r9]
    rdx = v6527;

    // 0x182291b54: sub rdi, rax
    rdi = t25;

    // 0x182291b5a: mov rsi, rdi
    rsi = v6579;

    // 0x182291b61: add rdx, rsi
    rdx = v6571;

    // 0x182291b64: add rax, rsi
    rax = v6587;

    // 0x182291b67: sub rdi, rsi
    rdi = v6579;

    // 0x182291b6d: mov rcx, r15
    rcx = v6404;

    // 0x182291b74: add rdx, rax
    rdx = v6601;

    // 0x182291b77: mov rsi, rdi
    rsi = v6617;

    // 0x182291b7a: sub rsi, rax
    rsi = v6647;

    // 0x182291b7d: mov r13, r14
    r13 = v6196;

    // 0x182291b84: add rsi, rdx
    rsi = v6639;

    // 0x182291b98: mov rsi, r10
    rsi = v6246;

    // 0x182291bad: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2820;

    // 0x182291bb4: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2997;

    // 0x182291bbb: sub r10, r14
    r10 = t26;

    // 0x182291bc2: mov r15, qword ptr [rbp - 0x68]
    r15 = v4135;

    // 0x182291bc6: sub r15, r14
    r15 = t27;

    // 0x182291bc9: sub r15, rsi
    r15 = v6714;

    // 0x182291bcc: mov rdi, r15
    rdi = v6722;

    // 0x182291bcf: imul rdi, r11
    rdi = v6730;

    // 0x182291bd3: add rsi, rdi
    rsi = v6732;

    // 0x182291bd6: sub r10, rsi
    r10 = t28;

    // 0x182291bd9: mov r8, r10
    r8 = v6744;

    // 0x182291bdc: mov r9, qword ptr [rbp - 0x20]
    r9 = v5057;

    // 0x182291be4: add rdi, r8
    rdi = v6732;

    // 0x182291be7: sub r15, rdi
    r15 = t29;

    // 0x182291bea: mov rbx, r12
    rbx = v6559;

    // 0x182291bed: imul r15, r12
    r15 = v6768;

    // 0x182291bf1: add r15, r8
    r15 = v6778;

    // 0x182291bf4: mov rdi, r14
    rdi = v6696;

    // 0x182291bf7: add rdi, rsi
    rdi = t30;

    // 0x182291bfa: add rdi, r15
    rdi = t31;

    // 0x182291bfd: sub r10, r15
    r10 = t32;

    // 0x182291c00: add r15, rsi
    r15 = t33;

    // 0x182291c03: mov rsi, r10
    rsi = v6808;

    // 0x182291c0b: add rdi, rsi
    rdi = v6800;

    // 0x182291c0e: add r15, rsi
    r15 = v6816;

    // 0x182291c11: sub r10, rsi
    r10 = v6808;

    // 0x182291c14: neg r15
    r15 = t34;

    // 0x182291c1b: add rdi, r15
    rdi = v6830;

    // 0x182291c1e: sub r10, r15
    r10 = v6846;

    // 0x182291c21: mov r12, r13
    r12 = v6657;

    // 0x182291c28: add r10, rdi
    r10 = v6866;

    // 0x182291c2b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x182291c44: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3010;

    // 0x182291c58: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6107;

    // 0x182291c5f: or rcx, r9
    rcx = v6754;

    // 0x182291c66: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3876;

    // 0x182291c70: sub rsi, rcx
    rsi = v6960;

    // 0x182291c8a: add rsi, rdx
    rsi = v6986;

    // 0x182291c8d: imul rsi, r11
    rsi = v6988;

    // 0x182291ca5: imul r15, rbx
    r15 = v6978;

    // 0x182291ca9: sub rdx, rdi
    rdx = v7000;

    // 0x182291cb9: imul r8, rbx
    r8 = v7036;

    // 0x182291ccd: mov r9, qword ptr [rbp - 0x18]
    r9 = v5459;

    // 0x182291cd5: or r9, qword ptr [rbp - 0x10]
    r9 = v5787;

    // 0x182291cd9: or r9, r12
    r9 = v6882;

    // 0x182291cdc: sub r14, rcx
    r14 = v6930;

    // 0x182291ce6: add rcx, r13
    rcx = v6911;

    // 0x182291cf9: add r9, r14
    r9 = v7124;

    // 0x182291cfc: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x182291d07: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4433;

    // 0x182291d0e: mov r11, qword ptr [rbp - 0x38]
    r11 = v5965;

    // 0x182291d33: mov rbx, r12
    rbx = v6882;

    // 0x182291d3a: add r11, r9
    r11 = v7185;

    // 0x182291d44: mov r12, r14
    r12 = v7140;

    // 0x182291d47: sub rdx, r10
    rdx = v7048;

    // 0x182291d5c: sub rdx, r9
    rdx = v7220;

    // 0x182291d70: add rax, qword ptr [rbp - 0xe0]
    rax = v3498;

    // 0x182291d7a: add rax, rdi
    rax = v7272;

    // 0x182291d80: add rax, r10
    rax = v7288;

    // 0x182291d83: add rax, r9
    rax = v7296;

    // 0x182291d86: add rax, r11
    rax = v7304;

    // 0x182291da1: pop rbp
    rbp = v2057;

    // 0x18221db9f: mov rsp, r12
    rsp = v7218;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6202;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6432;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6663;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6888;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7132;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7418;

    // 0x18005c632: mov rsi, rdx
    rsi = v7372;

    // 0x18005c639: mov rax, rsi
    rax = v7484;

    // 0x18005c640: mov rcx, rsi
    rcx = v7484;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7539;

    // 0x18005c697: mov rax, r11
    rax = v7569;

    // 0x18005c69d: div r8
    rax = t35;
    rdx = t36;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t44;
    *(uint8_t*)0x7fff001fee6e = t45;
    *(uint8_t*)0x7fff001fee6d = t46;
    *(uint8_t*)0x7fff001fee6c = t47;
    *(uint8_t*)0x7fff001fee6b = t48;
    *(uint8_t*)0x7fff001fee6a = t49;
    *(uint8_t*)0x7fff001fee69 = t50;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t51;
    *(uint8_t*)0x7fff001fee76 = t52;
    *(uint8_t*)0x7fff001fee75 = t53;
    *(uint8_t*)0x7fff001fee74 = t54;
    *(uint8_t*)0x7fff001fee73 = t55;
    *(uint8_t*)0x7fff001fee72 = t56;
    *(uint8_t*)0x7fff001fee71 = t57;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t58;
    *(uint8_t*)0x7fff001fee7e = t59;
    *(uint8_t*)0x7fff001fee7d = t60;
    *(uint8_t*)0x7fff001fee7c = t61;
    *(uint8_t*)0x7fff001fee7b = t62;
    *(uint8_t*)0x7fff001fee7a = t63;
    *(uint8_t*)0x7fff001fee79 = t64;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t65;
    *(uint8_t*)0x7fff001fee96 = t66;
    *(uint8_t*)0x7fff001fee95 = t67;
    *(uint8_t*)0x7fff001fee94 = t68;
    *(uint8_t*)0x7fff001fee93 = t69;
    *(uint8_t*)0x7fff001fee92 = t70;
    *(uint8_t*)0x7fff001fee91 = t71;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t72;
    *(uint8_t*)0x7fff001feeae = t73;
    *(uint8_t*)0x7fff001feead = t74;
    *(uint8_t*)0x7fff001feeac = t75;
    *(uint8_t*)0x7fff001feeab = t76;
    *(uint8_t*)0x7fff001feeaa = t77;
    *(uint8_t*)0x7fff001feea9 = t78;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t79;
    *(uint8_t*)0x7fff001fef1e = t80;
    *(uint8_t*)0x7fff001fef1d = t81;
    *(uint8_t*)0x7fff001fef1c = t82;
    *(uint8_t*)0x7fff001fef1b = t83;
    *(uint8_t*)0x7fff001fef1a = t84;
    *(uint8_t*)0x7fff001fef19 = t85;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t86;
    *(uint8_t*)0x7fff001fef5e = t87;
    *(uint8_t*)0x7fff001fef5d = t88;
    *(uint8_t*)0x7fff001fef5c = t89;
    *(uint8_t*)0x7fff001fef5b = t90;
    *(uint8_t*)0x7fff001fef5a = t91;
    *(uint8_t*)0x7fff001fef59 = t92;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t93;
    *(uint8_t*)0x7fff001fef76 = t94;
    *(uint8_t*)0x7fff001fef75 = t95;
    *(uint8_t*)0x7fff001fef74 = t96;
    *(uint8_t*)0x7fff001fef73 = t97;
    *(uint8_t*)0x7fff001fef72 = t98;
    *(uint8_t*)0x7fff001fef71 = t99;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t100;
    *(uint8_t*)0x7fff001fefa6 = t101;
    *(uint8_t*)0x7fff001fefa5 = t102;
    *(uint8_t*)0x7fff001fefa4 = t103;
    *(uint8_t*)0x7fff001fefa3 = t104;
    *(uint8_t*)0x7fff001fefa2 = t105;
    *(uint8_t*)0x7fff001fefa1 = t106;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t107;
    *(uint8_t*)0x7fff001fefae = t108;
    *(uint8_t*)0x7fff001fefad = t109;
    *(uint8_t*)0x7fff001fefac = t110;
    *(uint8_t*)0x7fff001fefab = t111;
    *(uint8_t*)0x7fff001fefaa = t112;
    *(uint8_t*)0x7fff001fefa9 = t113;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t37;
    *(uint8_t*)0x7fff001fee26 = t38;
    *(uint8_t*)0x7fff001fee25 = t39;
    *(uint8_t*)0x7fff001fee24 = t40;
    *(uint8_t*)0x7fff001fee23 = t41;
    *(uint8_t*)0x7fff001fee22 = t42;
    *(uint8_t*)0x7fff001fee21 = t43;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221a8ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18228e532: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18228e543: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182290f1d: push rbp
    *(uint8_t*)0x7fff001fee37 = t93;
    *(uint8_t*)0x7fff001fee36 = t94;
    *(uint8_t*)0x7fff001fee35 = t95;
    *(uint8_t*)0x7fff001fee34 = t96;
    *(uint8_t*)0x7fff001fee33 = t97;
    *(uint8_t*)0x7fff001fee32 = t98;
    *(uint8_t*)0x7fff001fee31 = t99;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182290f2c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x4d;
    *(uint8_t*)0x7fff001fedd6 = 0x72;
    *(uint8_t*)0x7fff001fedd5 = 0x9c;
    *(uint8_t*)0x7fff001fedd4 = 0xb7;
    *(uint8_t*)0x7fff001fedd3 = 0x75;
    *(uint8_t*)0x7fff001fedd2 = 0xef;
    *(uint8_t*)0x7fff001fedd1 = 0x36;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x182290f3a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x182290f46: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t114;
    *(uint8_t*)0x7fff001fed3e = t115;
    *(uint8_t*)0x7fff001fed3d = t116;
    *(uint8_t*)0x7fff001fed3c = t117;
    *(uint8_t*)0x7fff001fed3b = t118;
    *(uint8_t*)0x7fff001fed3a = t119;
    *(uint8_t*)0x7fff001fed39 = t120;
    *(uint64_t*)0x7fff001fed38 = v2820;

    // 0x182290f71: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc9c23d8dee28be43;

    // 0x182290f84: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc9c23d8dee28be44;

    // 0x182290f97: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3497e3f98bf1945e;

    // 0x182290fa8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3497e3f98bf1945d;

    // 0x182290fae: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x182290fb7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x182290fc4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t121;
    *(uint8_t*)0x7fff001fed7e = t122;
    *(uint8_t*)0x7fff001fed7d = t123;
    *(uint8_t*)0x7fff001fed7c = t124;
    *(uint8_t*)0x7fff001fed7b = t125;
    *(uint8_t*)0x7fff001fed7a = t126;
    *(uint8_t*)0x7fff001fed79 = t127;
    *(uint64_t*)0x7fff001fed78 = v2943;

    // 0x182290fd5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t128;
    *(uint8_t*)0x7fff001fed6e = t129;
    *(uint8_t*)0x7fff001fed6d = t130;
    *(uint8_t*)0x7fff001fed6c = t131;
    *(uint8_t*)0x7fff001fed6b = t132;
    *(uint8_t*)0x7fff001fed6a = t133;
    *(uint8_t*)0x7fff001fed69 = t134;
    *(uint64_t*)0x7fff001fed68 = v2958;

    // 0x182290fe4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t135;
    *(uint8_t*)0x7fff001fed76 = t136;
    *(uint8_t*)0x7fff001fed75 = t137;
    *(uint8_t*)0x7fff001fed74 = t138;
    *(uint8_t*)0x7fff001fed73 = t139;
    *(uint8_t*)0x7fff001fed72 = t140;
    *(uint8_t*)0x7fff001fed71 = t141;
    *(uint64_t*)0x7fff001fed70 = v2971;

    // 0x182290ff3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t142;
    *(uint8_t*)0x7fff001fed4e = t143;
    *(uint8_t*)0x7fff001fed4d = t144;
    *(uint8_t*)0x7fff001fed4c = t145;
    *(uint8_t*)0x7fff001fed4b = t146;
    *(uint8_t*)0x7fff001fed4a = t147;
    *(uint8_t*)0x7fff001fed49 = t148;
    *(uint64_t*)0x7fff001fed48 = v2984;

    // 0x182291002: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t149;
    *(uint8_t*)0x7fff001fed46 = t150;
    *(uint8_t*)0x7fff001fed45 = t151;
    *(uint8_t*)0x7fff001fed44 = t152;
    *(uint8_t*)0x7fff001fed43 = t153;
    *(uint8_t*)0x7fff001fed42 = t154;
    *(uint8_t*)0x7fff001fed41 = t155;
    *(uint64_t*)0x7fff001fed40 = v2997;

    // 0x182291011: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3010;

    // 0x18229103c: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229105c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x17c3993596360b65;

    // 0x18229105f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18229106f: cmp r11, r10
    *(bytes<0>*)<sym> = 0x17c3993596360b66;

    // 0x182291087: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3125;

    // 0x182291092: cmp ebx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229109c: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1822910b4: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229113a: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x21;
    *(uint8_t*)0x19 = 0x3e;
    *(uint64_t*)0x18 = v3368;

    // 0x18229118d: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7 = 0xc4;
    *(uint8_t*)0x6 = 0x22;
    *(uint8_t*)0x5 = 0x36;
    *(uint8_t*)0x4 = 0xe;
    *(uint8_t*)0x3 = 0xc6;
    *(uint8_t*)0x2 = 0xf5;
    *(uint8_t*)0x1 = 0x2;
    *(uint64_t*)0x0 = v3459;

    // 0x1822911fc: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x14;
    *(uint8_t*)0x7fff001fed8d = 0xc7;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x68;
    *(uint8_t*)0x7fff001fed8a = 0xf7;
    *(uint8_t*)0x7fff001fed89 = 0xd;
    *(uint64_t*)0x7fff001fed88 = v3597;

    // 0x182291220: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xd8;
    *(uint8_t*)0x7fff001fed96 = 0x1;
    *(uint8_t*)0x7fff001fed95 = 0x88;
    *(uint8_t*)0x7fff001fed94 = 0xce;
    *(uint8_t*)0x7fff001fed93 = 0xd6;
    *(uint8_t*)0x7fff001fed92 = 0x9e;
    *(uint8_t*)0x7fff001fed91 = 0xb3;
    *(uint64_t*)0x7fff001fed90 = v3635;

    // 0x18229123d: mov qword ptr [r8 + r9], rbx
    *(uint8_t*)0x1821d3917 = 0x0;
    *(uint8_t*)0x1821d3916 = 0x0;
    *(uint8_t*)0x1821d3915 = 0x0;
    *(uint8_t*)0x1821d3914 = 0x0;
    *(uint8_t*)0x1821d3913 = 0x18;
    *(uint8_t*)0x1821d3912 = 0x2a;
    *(uint8_t*)0x1821d3911 = 0x30;
    *(uint64_t*)0x1821d3910 = v3680;

    // 0x1822912f2: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x94;
    *(uint8_t*)0x7fff001fed66 = 0x6d;
    *(uint8_t*)0x7fff001fed65 = 0x4;
    *(uint8_t*)0x7fff001fed64 = 0x66;
    *(uint8_t*)0x7fff001fed63 = 0x5b;
    *(uint8_t*)0x7fff001fed62 = 0xc2;
    *(uint8_t*)0x7fff001fed61 = 0x9f;
    *(uint64_t*)0x7fff001fed60 = v3876;

    // 0x182291310: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3123;

    // 0x18229132f: mov qword ptr [r9 + r8], rbx
    *(uint8_t*)0x1821d391f = 0x0;
    *(uint8_t*)0x1821d391e = 0x0;
    *(uint8_t*)0x1821d391d = 0x0;
    *(uint8_t*)0x1821d391c = 0x0;
    *(uint8_t*)0x1821d391b = 0xe3;
    *(uint8_t*)0x1821d391a = 0x5;
    *(uint8_t*)0x1821d3919 = 0xa1;
    *(uint64_t*)0x1821d3918 = v3957;

    // 0x182291343: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3498;

    // 0x18229138e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2882;

    // 0x1822913a6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4108;

    // 0x1822913bb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xc4;
    *(uint8_t*)0x7fff001fedce = 0x22;
    *(uint8_t*)0x7fff001fedcd = 0x36;
    *(uint8_t*)0x7fff001fedcc = 0xe;
    *(uint8_t*)0x7fff001fedcb = 0xc6;
    *(uint8_t*)0x7fff001fedca = 0xf5;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v4135;

    // 0x182291499: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t156;
    *(uint8_t*)0x7fff001fedf6 = t157;
    *(uint8_t*)0x7fff001fedf5 = t158;
    *(uint8_t*)0x7fff001fedf4 = t159;
    *(uint8_t*)0x7fff001fedf3 = t160;
    *(uint8_t*)0x7fff001fedf2 = t161;
    *(uint8_t*)0x7fff001fedf1 = t162;
    *(uint64_t*)0x7fff001fedf0 = v4391;

    // 0x1822914a4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4418;

    // 0x1822914ab: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x2b;
    *(uint8_t*)0x7fff001fed86 = 0x85;
    *(uint8_t*)0x7fff001fed85 = 0x62;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x39;
    *(uint8_t*)0x7fff001fed82 = 0xba;
    *(uint8_t*)0x7fff001fed81 = 0x5b;
    *(uint64_t*)0x7fff001fed80 = v4433;

    // 0x1822914ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e084dc940fbfcac;

    // 0x18229150f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8e4168666e30e9f4;

    // 0x18229153d: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x182291556: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9de481fb807101e1;

    // 0x18229155c: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x182291609: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4849;

    // 0x182291617: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x182291625: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4890;

    // 0x182291681: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf626d7c66aaf24da;

    // 0x1822916b2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5057;

    // 0x182291785: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xc6;
    *(uint8_t*)0x7fff001fedbe = 0x75;
    *(uint8_t*)0x7fff001fedbd = 0x21;
    *(uint8_t*)0x7fff001fedbc = 0x10;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0x2a;
    *(uint8_t*)0x7fff001fedb9 = 0x70;
    *(uint64_t*)0x7fff001fedb8 = v4886;

    // 0x1822917a2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5352;

    // 0x1822917eb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1bfb2c38c776d4a9;

    // 0x1822917fe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5459;

    // 0x18229191a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5787;

    // 0x182291967: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1cb6db39858ccd9e;

    // 0x1822919b2: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xb9;
    *(uint8_t*)0x7fff001fedfe = 0xed;
    *(uint8_t*)0x7fff001fedfd = 0x87;
    *(uint8_t*)0x7fff001fedfc = 0xb0;
    *(uint8_t*)0x7fff001fedfb = 0xd0;
    *(uint8_t*)0x7fff001fedfa = 0x4b;
    *(uint8_t*)0x7fff001fedf9 = 0x37;
    *(uint64_t*)0x7fff001fedf8 = v5965;

    // 0x1822919f0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x9a;
    *(uint8_t*)0x7fff001fedf6 = 0xf3;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0x3c;
    *(uint8_t*)0x7fff001fedf3 = 0x3e;
    *(uint8_t*)0x7fff001fedf2 = 0x63;
    *(uint8_t*)0x7fff001fedf1 = 0xf2;
    *(uint64_t*)0x7fff001fedf0 = v6057;

    // 0x182291a0c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6107;

    // 0x182291a53: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x9a;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0x2d;
    *(uint8_t*)0x7fff001fee44 = 0x3c;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0x63;
    *(uint8_t*)0x7fff001fee41 = 0xf2;
    *(uint64_t*)0x7fff001fee40 = v6065;

    // 0x182291a56: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6202;

    // 0x182291ae9: mov qword ptr [rbx + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t163;
    *(uint8_t*)0x7fff001feeae = t164;
    *(uint8_t*)0x7fff001feead = t165;
    *(uint8_t*)0x7fff001feeac = t166;
    *(uint8_t*)0x7fff001feeab = t167;
    *(uint8_t*)0x7fff001feeaa = t168;
    *(uint8_t*)0x7fff001feea9 = t169;
    *(uint64_t*)0x7fff001feea8 = v6432;

    // 0x182291b87: mov qword ptr [rbx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x18;
    *(uint8_t*)0x7fff001fefa2 = 0x2a;
    *(uint8_t*)0x7fff001fefa1 = 0x30;
    *(uint64_t*)0x7fff001fefa0 = v6663;

    // 0x182291c2f: mov qword ptr [rcx + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = t170;
    *(uint8_t*)0x7fff001fefae = t171;
    *(uint8_t*)0x7fff001fefad = t172;
    *(uint8_t*)0x7fff001fefac = t173;
    *(uint8_t*)0x7fff001fefab = t174;
    *(uint8_t*)0x7fff001fefaa = t175;
    *(uint8_t*)0x7fff001fefa9 = t176;
    *(uint64_t*)0x7fff001fefa8 = v6888;

    // 0x182291d00: mov qword ptr [r14 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe3;
    *(uint8_t*)0x7fff001fefca = 0x5;
    *(uint8_t*)0x7fff001fefc9 = 0xa1;
    *(uint64_t*)0x7fff001fefc8 = v7132;

    // 0x182291d3d: mov qword ptr [r14 + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0x62;
    *(uint8_t*)0x7fff001fefdd = 0xde;
    *(uint8_t*)0x7fff001fefdc = 0x49;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x71;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v7199;

    // 0x18221dba2: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x18221dba7;

    // 0x18221dbaf: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x18221dbb4;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t177;
    *(uint8_t*)0x7fff001feff6 = t178;
    *(uint8_t*)0x7fff001feff5 = t179;
    *(uint8_t*)0x7fff001feff4 = t180;
    *(uint8_t*)0x7fff001feff3 = t181;
    *(uint8_t*)0x7fff001feff2 = t182;
    *(uint8_t*)0x7fff001feff1 = t183;
    *(uint64_t*)0x7fff001feff0 = v7408;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t184;
    *(uint8_t*)0x7fff001fefee = t185;
    *(uint8_t*)0x7fff001fefed = t186;
    *(uint8_t*)0x7fff001fefec = t187;
    *(uint8_t*)0x7fff001fefeb = t188;
    *(uint8_t*)0x7fff001fefea = t189;
    *(uint8_t*)0x7fff001fefe9 = t190;
    *(uint64_t*)0x7fff001fefe8 = v7398;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t191;
    *(uint8_t*)0x7fff001fefe6 = t192;
    *(uint8_t*)0x7fff001fefe5 = t193;
    *(uint8_t*)0x7fff001fefe4 = t194;
    *(uint8_t*)0x7fff001fefe3 = t195;
    *(uint8_t*)0x7fff001fefe2 = t196;
    *(uint8_t*)0x7fff001fefe1 = t197;
    *(uint64_t*)0x7fff001fefe0 = v7364;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7420;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t198;
```
