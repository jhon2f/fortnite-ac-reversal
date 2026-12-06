# Devirtualized pseudocode — chain driver_1403a29c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a29c2` |
| seed | `0x388e32bcc576e724` |
| insns_emulated | `10000` |
| expected_insns | `785` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421fa0d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 745 |
| raw mem_writes | 19362 |
| stmts after lifting | 20107 |
| constant-only writes before fold | 19622 |
| constant-only writes after fold  | 19622 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 18969 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.58 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421fa0d6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2940 - v2818)
    t3 = (v2942 - v2837)
    t4 = (v2958 + v2950)
    t5 = (v2837 + v2818)
    t6 = (v6197 + v2818)
    t7 = (v6212 - v6204)
    t8 = (v6094 - v6204)
    t9 = (v6246 + v6238)
   t10 = (v6294 + v6286)
   t11 = extract<63:56>(v2048)
   t12 = extract<55:48>(v2048)
   t13 = extract<47:40>(v2048)
   t14 = extract<39:32>(v2048)
   t15 = extract<31:24>(v2048)
   t16 = extract<23:16>(v2048)
   t17 = extract<15:8>(v2048)
   t18 = extract<63:56>(v2050)
   t19 = extract<55:48>(v2050)
   t20 = extract<47:40>(v2050)
   t21 = extract<39:32>(v2050)
   t22 = extract<31:24>(v2050)
   t23 = extract<23:16>(v2050)
   t24 = extract<15:8>(v2050)
   t25 = extract<63:56>(v2054)
   t26 = extract<55:48>(v2054)
   t27 = extract<47:40>(v2054)
   t28 = extract<39:32>(v2054)
   t29 = extract<31:24>(v2054)
   t30 = extract<23:16>(v2054)
   t31 = extract<15:8>(v2054)
   t32 = extract<63:56>(v2058)
   t33 = extract<55:48>(v2058)
   t34 = extract<47:40>(v2058)
   t35 = extract<39:32>(v2058)
   t36 = extract<31:24>(v2058)
   t37 = extract<23:16>(v2058)
   t38 = extract<15:8>(v2058)
   t39 = extract<63:56>(v2056)
   t40 = extract<55:48>(v2056)
   t41 = extract<47:40>(v2056)
   t42 = extract<39:32>(v2056)
   t43 = extract<31:24>(v2056)
   t44 = extract<23:16>(v2056)
   t45 = extract<15:8>(v2056)
   t46 = extract<63:56>(v2051)
   t47 = extract<55:48>(v2051)
   t48 = extract<47:40>(v2051)
   t49 = extract<39:32>(v2051)
   t50 = extract<31:24>(v2051)
   t51 = extract<23:16>(v2051)
   t52 = extract<15:8>(v2051)
   t53 = extract<63:56>(v2053)
   t54 = extract<55:48>(v2053)
   t55 = extract<47:40>(v2053)
   t56 = extract<39:32>(v2053)
   t57 = extract<31:24>(v2053)
   t58 = extract<23:16>(v2053)
   t59 = extract<15:8>(v2053)
   t60 = extract<63:56>(v2055)
   t61 = extract<55:48>(v2055)
   t62 = extract<47:40>(v2055)
   t63 = extract<39:32>(v2055)
   t64 = extract<31:24>(v2055)
   t65 = extract<23:16>(v2055)
   t66 = extract<15:8>(v2055)
   t67 = extract<63:56>(v2057)
   t68 = extract<55:48>(v2057)
   t69 = extract<47:40>(v2057)
   t70 = extract<39:32>(v2057)
   t71 = extract<31:24>(v2057)
   t72 = extract<23:16>(v2057)
   t73 = extract<15:8>(v2057)
   t74 = extract<63:56>(v2403)
   t75 = extract<55:48>(v2403)
   t76 = extract<47:40>(v2403)
   t77 = extract<39:32>(v2403)
   t78 = extract<31:24>(v2403)
   t79 = extract<23:16>(v2403)
   t80 = extract<15:8>(v2403)
   t81 = extract<63:56>(v2059)
   t82 = extract<55:48>(v2059)
   t83 = extract<47:40>(v2059)
   t84 = extract<39:32>(v2059)
   t85 = extract<31:24>(v2059)
   t86 = extract<23:16>(v2059)
   t87 = extract<15:8>(v2059)
   t88 = extract<63:56>(v2049)
   t89 = extract<55:48>(v2049)
   t90 = extract<47:40>(v2049)
   t91 = extract<39:32>(v2049)
   t92 = extract<31:24>(v2049)
   t93 = extract<23:16>(v2049)
   t94 = extract<15:8>(v2049)
   t95 = extract<63:56>(v2818)
   t96 = extract<55:48>(v2818)
   t97 = extract<47:40>(v2818)
   t98 = extract<39:32>(v2818)
   t99 = extract<31:24>(v2818)
  t100 = extract<23:16>(v2818)
  t101 = extract<15:8>(v2818)
  t102 = extract<63:56>(v2980)
  t103 = extract<55:48>(v2980)
  t104 = extract<47:40>(v2980)
  t105 = extract<39:32>(v2980)
  t106 = extract<31:24>(v2980)
  t107 = extract<23:16>(v2980)
  t108 = extract<15:8>(v2980)
  t109 = extract<63:56>(v4932)
  t110 = extract<55:48>(v4932)
  t111 = extract<47:40>(v4932)
  t112 = extract<39:32>(v4932)
  t113 = extract<31:24>(v4932)
  t114 = extract<23:16>(v4932)
  t115 = extract<15:8>(v4932)
  t116 = extract<63:56>(v4947)
  t117 = extract<55:48>(v4947)
  t118 = extract<47:40>(v4947)
  t119 = extract<39:32>(v4947)
  t120 = extract<31:24>(v4947)
  t121 = extract<23:16>(v4947)
  t122 = extract<15:8>(v4947)
  t123 = extract<63:56>(v5114)
  t124 = extract<55:48>(v5114)
  t125 = extract<47:40>(v5114)
  t126 = extract<39:32>(v5114)
  t127 = extract<31:24>(v5114)
  t128 = extract<23:16>(v5114)
  t129 = extract<15:8>(v5114)
  t130 = extract<63:56>(v6169)
  t131 = extract<55:48>(v6169)
  t132 = extract<47:40>(v6169)
  t133 = extract<39:32>(v6169)
  t134 = extract<31:24>(v6169)
  t135 = extract<23:16>(v6169)
  t136 = extract<15:8>(v6169)
  t137 = extract<63:56>(v6182)
  t138 = extract<55:48>(v6182)
  t139 = extract<47:40>(v6182)
  t140 = extract<39:32>(v6182)
  t141 = extract<31:24>(v6182)
  t142 = extract<23:16>(v6182)
  t143 = extract<15:8>(v6182)
  t144 = extract<63:56>(v6308)
  t145 = extract<55:48>(v6308)
  t146 = extract<47:40>(v6308)
  t147 = extract<39:32>(v6308)
  t148 = extract<31:24>(v6308)
  t149 = extract<23:16>(v6308)
  t150 = extract<15:8>(v6308)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14291dad8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14257f2ad: mov rbp, rsp
    rbp = v2796;

    // 0x14257f2b7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14257f2c6: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x14257f2ce: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2757;

    // 0x14257f301: seta bl
    rbx = t1;

    // 0x14257f343: sub rax, rdx
    rax = t2;

    // 0x14257f346: sub rax, rsi
    rax = t3;

    // 0x14257f353: add rcx, rax
    rcx = t4;

    // 0x14257f35a: add rsi, rdx
    rsi = t5;

    // 0x14257f35d: add rsi, rcx
    rsi = v2972;

    // 0x14257f36e: mov rdx, r11
    rdx = v2831;

    // 0x14257f378: mov rcx, rdx
    rcx = v3010;

    // 0x14257f37f: mov rsi, rdx
    rsi = v3010;

    // 0x14257f38c: mov r10, rsi
    r10 = v3039;

    // 0x14257f399: mov rsi, r11
    rsi = v2831;

    // 0x14257f3a3: mov rcx, rsi
    rcx = v3059;

    // 0x14257f3aa: mov r9, rsi
    r9 = v3059;

    // 0x14257f3fe: mov rdx, r11
    rdx = v2831;

    // 0x14257f408: mov rcx, rdx
    rcx = v3185;

    // 0x14257f40f: mov rsi, rdx
    rsi = v3185;

    // 0x14257f423: mov rbx, r10
    rbx = v3088;

    // 0x14257f453: mov rsi, r11
    rsi = v2831;

    // 0x14257f45d: mov rcx, rsi
    rcx = v3292;

    // 0x14257f464: mov rax, rsi
    rax = v3292;

    // 0x14257f475: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x14257f48e: mov rsi, rcx
    rsi = v3332;

    // 0x14257f491: mov r9, rcx
    r9 = v3332;

    // 0x14257f49f: mov rcx, rsi
    rcx = v3369;

    // 0x14257f4a6: mov rdi, rsi
    rdi = v3369;

    // 0x14257f4c4: mov rcx, r9
    rcx = v3414;

    // 0x14257f4cb: mov r10, r9
    r10 = v3414;

    // 0x14257f4e6: mov rsi, rdi
    rsi = v3443;

    // 0x14257f523: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x14257f535: mov r9, r12
    r9 = v3553;

    // 0x14257f538: xor r9, rax
    r9 = v3555;

    // 0x14257f53f: mov rcx, r9
    rcx = v3566;

    // 0x14257f546: mov r10, r9
    r10 = v3566;

    // 0x14257f55a: mov r15, r12
    r15 = v3553;

    // 0x14257f55d: xor r15, rbx
    r15 = v3595;

    // 0x14257f564: mov rcx, r15
    rcx = v3606;

    // 0x14257f56b: mov r14, r15
    r14 = v3606;

    // 0x14257f59d: mov rbx, r12
    rbx = v3553;

    // 0x14257f5a0: xor rbx, rax
    rbx = v3673;

    // 0x14257f5a7: mov rcx, rbx
    rcx = v3684;

    // 0x14257f5ae: mov r14, rbx
    r14 = v3684;

    // 0x14257f5e1: mov rbx, r12
    rbx = v3553;

    // 0x14257f5e4: xor rbx, r9
    rbx = v3756;

    // 0x14257f5eb: mov rcx, rbx
    rcx = v3767;

    // 0x14257f5f2: mov r14, rbx
    r14 = v3767;

    // 0x14257f62b: mov r9, r12
    r9 = v3553;

    // 0x14257f62e: xor r9, rbx
    r9 = v3846;

    // 0x14257f635: mov rcx, r9
    rcx = v3857;

    // 0x14257f63c: mov rax, r9
    rax = v3857;

    // 0x14257f653: mov r15, r12
    r15 = v3553;

    // 0x14257f656: xor r15, r14
    r15 = v3893;

    // 0x14257f65d: mov rcx, r15
    rcx = v3904;

    // 0x14257f664: mov rdx, r15
    rdx = v3904;

    // 0x14257f66b: shr rdx, cl
    rdx = v3919;

    // 0x14257f686: mov r14, r12
    r14 = v3553;

    // 0x14257f689: xor r14, rbx
    r14 = v3955;

    // 0x14257f690: mov rcx, r14
    rcx = v3966;

    // 0x14257f697: mov r15, r14
    r15 = v3966;

    // 0x14257f6ae: mov rax, rcx
    rax = v3997;

    // 0x14257f6c2: mov r9, rdx
    r9 = v3944;

    // 0x14257f6e0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2833;

    // 0x14257f6fd: mov r14, r12
    r14 = v3553;

    // 0x14257f700: xor r14, rbx
    r14 = v4099;

    // 0x14257f707: mov rcx, r14
    rcx = v4110;

    // 0x14257f70e: mov r15, r14
    r15 = v4110;

    // 0x14257f73e: mov r15, rcx
    r15 = v4191;

    // 0x14257f74b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3332;

    // 0x14257f74f: mov rbx, rdx
    rbx = v4197;

    // 0x14257f759: mov rcx, rbx
    rcx = v4208;

    // 0x14257f760: mov r14, rbx
    r14 = v4208;

    // 0x14257f7a0: mov rbx, rdx
    rbx = v4197;

    // 0x14257f7aa: mov rcx, rbx
    rcx = v4306;

    // 0x14257f7b1: mov r14, rbx
    r14 = v4306;

    // 0x14257f7dc: mov rbx, r11
    rbx = v2831;

    // 0x14257f7e6: mov rcx, rbx
    rcx = v4373;

    // 0x14257f7ed: mov r14, rbx
    r14 = v4373;

    // 0x14257f801: mov rdx, r11
    rdx = v2831;

    // 0x14257f80b: mov rcx, rdx
    rcx = v4413;

    // 0x14257f812: mov rax, rdx
    rax = v4413;

    // 0x14257f844: mov r8, r11
    r8 = v2831;

    // 0x14257f852: mov rcx, r8
    rcx = v4502;

    // 0x14257f859: mov rbx, r8
    rbx = v4502;

    // 0x14257f893: mov r8, r11
    r8 = v2831;

    // 0x14257f89d: mov rcx, r8
    rcx = v4589;

    // 0x14257f8a4: mov r15, r8
    r15 = v4589;

    // 0x14257f8d5: mov rdx, rcx
    rdx = v4659;

    // 0x14257f8f7: mov r15, qword ptr [rbp - 0x80]
    r15 = v3828;

    // 0x14257f907: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4239;

    // 0x14257f90e: or rcx, qword ptr [rbp - 0x20]
    rcx = v4072;

    // 0x14257f930: imul rcx, rax
    rcx = v4810;

    // 0x14257f941: mov rbx, rdx
    rbx = v4818;

    // 0x14257f94e: imul rcx, rax
    rcx = v4828;

    // 0x14257f95f: mov r13, rax
    r13 = v4836;

    // 0x14257f969: mov r11, qword ptr [rbp - 0x50]
    r11 = v3112;

    // 0x14257f98f: mov rax, r12
    rax = v3553;

    // 0x14257f9a3: mov rdi, rax
    rdi = v4892;

    // 0x14257f9a6: mov r8, rdx
    r8 = v4893;

    // 0x14257f9b3: mov rax, rcx
    rax = v4874;

    // 0x14257f9b9: add rsi, r11
    rsi = v4848;

    // 0x14257f9c0: mov r9, r12
    r9 = v3553;

    // 0x14257f9c5: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x14257f9cc: imul rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x14257f9d9: imul r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x14257f9e6: add rax, rdi
    rax = v4897;

    // 0x14257f9f9: add rdi, rdi
    rdi = v4980;

    // 0x14257fa06: lea rcx, [rax + r8]
    rcx = v4995;

    // 0x14257fa0a: mov rbx, rcx
    rbx = v4997;

    // 0x14257fa0d: sub rcx, rdi
    rcx = v4997;

    // 0x14257fa16: mov r11, rax
    r11 = v4962;

    // 0x14257fa46: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14257fa4e: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14257fa5a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14257fa70: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2980;

    // 0x14257fa97: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2831;

    // 0x14257faa2: mov rcx, rdx
    rcx = v5190;

    // 0x14257faa9: mov rdi, rdx
    rdi = v5190;

    // 0x14257fae2: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3254;

    // 0x14257faf0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3538;

    // 0x14257fb04: mov r8, r9
    r8 = v4920;

    // 0x14257fb0e: mov rsi, r9
    rsi = v4920;

    // 0x14257fb11: xor rsi, rdx
    rsi = v5309;

    // 0x14257fb18: mov rcx, rsi
    rcx = v5333;

    // 0x14257fb1f: mov r9, rsi
    r9 = v5333;

    // 0x14257fb3b: mov rcx, r9
    rcx = v5373;

    // 0x14257fb3e: sub rcx, rax
    rcx = v5395;

    // 0x14257fb52: add r10, rax
    r10 = v5391;

    // 0x14257fb5f: sub rdi, r10
    rdi = v5427;

    // 0x14257fb62: imul rdi, qword ptr [rbp - 0x20]
    rdi = v5429;

    // 0x14257fb71: mov rsi, r8
    rsi = v5311;

    // 0x14257fb74: xor rsi, rax
    rsi = v5441;

    // 0x14257fb7b: mov rcx, rsi
    rcx = v5452;

    // 0x14257fb82: mov r8, rsi
    r8 = v5452;

    // 0x14257fb9a: sub r8, r10
    r8 = v5492;

    // 0x14257fbb5: lea rbx, [rdi + rdx]
    rbx = v5437;

    // 0x14257fbc6: sub r8, r10
    r8 = v5533;

    // 0x14257fbe8: mov rax, qword ptr [rbp - 0x18]
    rax = v3332;

    // 0x14257fbf3: mov rcx, rax
    rcx = v5581;

    // 0x14257fbfa: mov r9, rax
    r9 = v5581;

    // 0x14257fc08: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3501;

    // 0x14257fc24: mov rcx, r9
    rcx = v5632;

    // 0x14257fc27: sub rcx, r10
    rcx = v5650;

    // 0x14257fc2d: sub rcx, rdx
    rcx = v5660;

    // 0x14257fc30: sub rcx, r8
    rcx = v5668;

    // 0x14257fc4a: mov rax, qword ptr [rbp - 0x70]
    rax = v2831;

    // 0x14257fc55: mov rcx, rax
    rcx = v5705;

    // 0x14257fc5c: mov r15, rax
    r15 = v5705;

    // 0x14257fc70: sub r15, r10
    r15 = v5745;

    // 0x14257fc76: sub r15, rdx
    r15 = v5760;

    // 0x14257fc7d: mov rcx, r12
    rcx = v5614;

    // 0x14257fc80: sub r15, r8
    r15 = v5768;

    // 0x14257fc83: sub r15, r13
    r15 = v5782;

    // 0x14257fc93: add r10, qword ptr [rbp - 0x28]
    r10 = v5101;

    // 0x14257fc9a: add r10, r8
    r10 = v5816;

    // 0x14257fc9d: add r10, r13
    r10 = v5824;

    // 0x14257fcad: mov r15, qword ptr [rbp - 0x88]
    r15 = v4659;

    // 0x14257fcb8: add rdx, rax
    rdx = v5842;

    // 0x14257fcbf: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4173;

    // 0x14257fccd: mov rax, qword ptr [rbp - 0x78]
    rax = v2833;

    // 0x14257fcd7: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5114;

    // 0x14257fcde: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5144;

    // 0x14257fce5: sub r12, r13
    r12 = v5890;

    // 0x14257fd12: add r14, r10
    r14 = v5926;

    // 0x14257fd15: mov r9, qword ptr [rbp - 0x80]
    r9 = v3828;

    // 0x14257fd1d: sub r10, r14
    r10 = v5922;

    // 0x14257fd2a: add rax, r10
    rax = v5950;

    // 0x14257fd2d: imul rax, qword ptr [rbp - 0x48]
    rax = v5952;

    // 0x14257fd4c: mov rax, qword ptr [rbp - 0x30]
    rax = v4713;

    // 0x14257fd59: mov rsi, r15
    rsi = v5850;

    // 0x14257fd5c: mov rdx, r15
    rdx = v5850;

    // 0x14257fd5f: or rdx, rcx
    rdx = v5780;

    // 0x14257fd66: or rdx, rdi
    rdx = v6033;

    // 0x14257fd6d: add rdx, r13
    rdx = v5892;

    // 0x14257fd70: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x14257fd77: mov rax, qword ptr [rbp - 0x10]
    rax = v5856;

    // 0x14257fd84: mov rax, qword ptr [rbp - 0xb8]
    rax = v4920;

    // 0x14257fd92: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x14257fd96: mov rdx, r15
    rdx = v6094;

    // 0x14257fd9c: lea r8, [rdi + r11]
    r8 = v5172;

    // 0x14257fda0: sub rdx, rdi
    rdx = v6098;

    // 0x14257fda3: sub rax, rdi
    rax = v6082;

    // 0x14257fdaa: mov r13, rcx
    r13 = v5780;

    // 0x14257fdad: add r8, rdx
    r8 = v6106;

    // 0x14257fdb0: sub rax, rdx
    rax = v6116;

    // 0x14257fdb7: add rax, r8
    rax = v6130;

    // 0x14257fdc2: mov rax, qword ptr [rbp - 0x50]
    rax = v4932;

    // 0x14257fdce: mov rax, qword ptr [rbp - 0x58]
    rax = v4947;

    // 0x14257fde8: add rdx, qword ptr [rbp - 0x100]
    rdx = t6;

    // 0x14257fdf9: sub rdi, rdx
    rdi = t7;

    // 0x14257fdfc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5291;

    // 0x14257fe00: mov r8, rsi
    r8 = v6222;

    // 0x14257fe07: sub r15, rdx
    r15 = t8;

    // 0x14257fe0a: sub r15, r8
    r15 = v6230;

    // 0x14257fe17: add r11, r15
    r11 = t9;

    // 0x14257fe1a: sub rdi, r8
    rdi = v6214;

    // 0x14257fe1d: add r8, rdx
    r8 = v6204;

    // 0x14257fe20: mov rcx, r9
    rcx = v5936;

    // 0x14257fe27: sub rdi, r11
    rdi = v6256;

    // 0x14257fe2a: add r8, r11
    r8 = v6264;

    // 0x14257fe37: add rdx, r8
    rdx = t10;

    // 0x14257fe3e: add rdx, rdi
    rdx = v6296;

    // 0x14257fe49: mov r15, qword ptr [rbp - 0x40]
    r15 = v5127;

    // 0x14257fe4d: mov r9, qword ptr [rbp - 0x28]
    r9 = v5101;

    // 0x14257fe62: mov r8, rsi
    r8 = v6222;

    // 0x14257fe69: mov rax, qword ptr [rbp - 0x60]
    rax = v5373;

    // 0x14257fe6d: sub rax, r8
    rax = v6349;

    // 0x14257fe81: sub rdi, r8
    rdi = v6335;

    // 0x14257fe84: add r8, rdx
    r8 = v6331;

    // 0x14257fe87: sub rdi, r11
    rdi = v6373;

    // 0x14257fe8a: add r8, r11
    r8 = v6381;

    // 0x14257fe9e: add rdx, rdi
    rdx = v6407;

    // 0x14257fecd: mov rax, qword ptr [rbp - 0x68]
    rax = v5243;

    // 0x14257fed1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5632;

    // 0x14257fef9: add rdi, rdx
    rdi = v6496;

    // 0x14257ff12: sub r10, rbx
    r10 = v5989;

    // 0x14257ff1c: sub r10, rdi
    r10 = v6533;

    // 0x14257ff34: add rsi, r15
    rsi = v6327;

    // 0x14257ff37: add rsi, r14
    rsi = v6575;

    // 0x14257ff3e: add rsi, rbx
    rsi = v6591;

    // 0x14257ff41: add rsi, rdi
    rsi = v6599;

    // 0x14257ff44: add rsi, r10
    rsi = v6607;

    // 0x14257ff5f: pop rbp
    rbp = v2057;

    // 0x1403f12f3: mov rsp, r12
    rsp = v6054;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6046;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6150;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6169;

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
    rdx = v6182;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f1303: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t11;
    *(uint8_t*)0x7fff001fee4e = t12;
    *(uint8_t*)0x7fff001fee4d = t13;
    *(uint8_t*)0x7fff001fee4c = t14;
    *(uint8_t*)0x7fff001fee4b = t15;
    *(uint8_t*)0x7fff001fee4a = t16;
    *(uint8_t*)0x7fff001fee49 = t17;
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
    *(uint8_t*)0x7fff001fee77 = t18;
    *(uint8_t*)0x7fff001fee76 = t19;
    *(uint8_t*)0x7fff001fee75 = t20;
    *(uint8_t*)0x7fff001fee74 = t21;
    *(uint8_t*)0x7fff001fee73 = t22;
    *(uint8_t*)0x7fff001fee72 = t23;
    *(uint8_t*)0x7fff001fee71 = t24;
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
    *(uint8_t*)0x7fff001fee97 = t25;
    *(uint8_t*)0x7fff001fee96 = t26;
    *(uint8_t*)0x7fff001fee95 = t27;
    *(uint8_t*)0x7fff001fee94 = t28;
    *(uint8_t*)0x7fff001fee93 = t29;
    *(uint8_t*)0x7fff001fee92 = t30;
    *(uint8_t*)0x7fff001fee91 = t31;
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
    *(uint8_t*)0x7fff001feecf = t32;
    *(uint8_t*)0x7fff001feece = t33;
    *(uint8_t*)0x7fff001feecd = t34;
    *(uint8_t*)0x7fff001feecc = t35;
    *(uint8_t*)0x7fff001feecb = t36;
    *(uint8_t*)0x7fff001feeca = t37;
    *(uint8_t*)0x7fff001feec9 = t38;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t39;
    *(uint8_t*)0x7fff001fee26 = t40;
    *(uint8_t*)0x7fff001fee25 = t41;
    *(uint8_t*)0x7fff001fee24 = t42;
    *(uint8_t*)0x7fff001fee23 = t43;
    *(uint8_t*)0x7fff001fee22 = t44;
    *(uint8_t*)0x7fff001fee21 = t45;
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
    *(uint8_t*)0x7fff001fef2f = t46;
    *(uint8_t*)0x7fff001fef2e = t47;
    *(uint8_t*)0x7fff001fef2d = t48;
    *(uint8_t*)0x7fff001fef2c = t49;
    *(uint8_t*)0x7fff001fef2b = t50;
    *(uint8_t*)0x7fff001fef2a = t51;
    *(uint8_t*)0x7fff001fef29 = t52;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t53;
    *(uint8_t*)0x7fff001fef3e = t54;
    *(uint8_t*)0x7fff001fef3d = t55;
    *(uint8_t*)0x7fff001fef3c = t56;
    *(uint8_t*)0x7fff001fef3b = t57;
    *(uint8_t*)0x7fff001fef3a = t58;
    *(uint8_t*)0x7fff001fef39 = t59;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t60;
    *(uint8_t*)0x7fff001fef46 = t61;
    *(uint8_t*)0x7fff001fef45 = t62;
    *(uint8_t*)0x7fff001fef44 = t63;
    *(uint8_t*)0x7fff001fef43 = t64;
    *(uint8_t*)0x7fff001fef42 = t65;
    *(uint8_t*)0x7fff001fef41 = t66;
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
    *(uint8_t*)0x7fff001fef67 = t67;
    *(uint8_t*)0x7fff001fef66 = t68;
    *(uint8_t*)0x7fff001fef65 = t69;
    *(uint8_t*)0x7fff001fef64 = t70;
    *(uint8_t*)0x7fff001fef63 = t71;
    *(uint8_t*)0x7fff001fef62 = t72;
    *(uint8_t*)0x7fff001fef61 = t73;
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
    *(uint8_t*)0x7fff001fef97 = t74;
    *(uint8_t*)0x7fff001fef96 = t75;
    *(uint8_t*)0x7fff001fef95 = t76;
    *(uint8_t*)0x7fff001fef94 = t77;
    *(uint8_t*)0x7fff001fef93 = t78;
    *(uint8_t*)0x7fff001fef92 = t79;
    *(uint8_t*)0x7fff001fef91 = t80;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t81;
    *(uint8_t*)0x7fff001fef9e = t82;
    *(uint8_t*)0x7fff001fef9d = t83;
    *(uint8_t*)0x7fff001fef9c = t84;
    *(uint8_t*)0x7fff001fef9b = t85;
    *(uint8_t*)0x7fff001fef9a = t86;
    *(uint8_t*)0x7fff001fef99 = t87;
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
    *(uint8_t*)0x7fff001fefb7 = t88;
    *(uint8_t*)0x7fff001fefb6 = t89;
    *(uint8_t*)0x7fff001fefb5 = t90;
    *(uint8_t*)0x7fff001fefb4 = t91;
    *(uint8_t*)0x7fff001fefb3 = t92;
    *(uint8_t*)0x7fff001fefb2 = t93;
    *(uint8_t*)0x7fff001fefb1 = t94;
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

    // 0x1403a29d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14291dae9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14291daf7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14291db09: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14291db1e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x14257f2ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t67;
    *(uint8_t*)0x7fff001fee36 = t68;
    *(uint8_t*)0x7fff001fee35 = t69;
    *(uint8_t*)0x7fff001fee34 = t70;
    *(uint8_t*)0x7fff001fee33 = t71;
    *(uint8_t*)0x7fff001fee32 = t72;
    *(uint8_t*)0x7fff001fee31 = t73;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14257f2bf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t95;
    *(uint8_t*)0x7fff001fed36 = t96;
    *(uint8_t*)0x7fff001fed35 = t97;
    *(uint8_t*)0x7fff001fed34 = t98;
    *(uint8_t*)0x7fff001fed33 = t99;
    *(uint8_t*)0x7fff001fed32 = t100;
    *(uint8_t*)0x7fff001fed31 = t101;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x14257f2ed: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa958267a86d7a849;

    // 0x14257f2fe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa958267a86d7a84a;

    // 0x14257f314: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2dc3516b1ad70bd0;

    // 0x14257f325: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2dc3516b1ad70bcf;

    // 0x14257f328: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x54;
    *(uint8_t*)0x7fff001fedbe = 0xd6;
    *(uint8_t*)0x7fff001fedbd = 0x86;
    *(uint8_t*)0x7fff001fedbc = 0x71;
    *(uint8_t*)0x7fff001fedbb = 0xf0;
    *(uint8_t*)0x7fff001fedba = 0xfc;
    *(uint8_t*)0x7fff001fedb9 = 0x93;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x14257f32f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14257f338: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x14257f360: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t102;
    *(uint8_t*)0x7fff001fedce = t103;
    *(uint8_t*)0x7fff001fedcd = t104;
    *(uint8_t*)0x7fff001fedcc = t105;
    *(uint8_t*)0x7fff001fedcb = t106;
    *(uint8_t*)0x7fff001fedca = t107;
    *(uint8_t*)0x7fff001fedc9 = t108;
    *(uint64_t*)0x7fff001fedc8 = v2980;

    // 0x14257f3d4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3112;

    // 0x14257f3ea: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3147;

    // 0x14257f3f1: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x14257f426: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x71;
    *(uint8_t*)0x7fff001fed5e = 0xd6;
    *(uint8_t*)0x7fff001fed5d = 0xe;
    *(uint8_t*)0x7fff001fed5c = 0xcf;
    *(uint8_t*)0x7fff001fed5b = 0x17;
    *(uint8_t*)0x7fff001fed5a = 0x11;
    *(uint8_t*)0x7fff001fed59 = 0xfa;
    *(uint64_t*)0x7fff001fed58 = v3088;

    // 0x14257f43c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x2e;
    *(uint8_t*)0x7fff001fed46 = 0x53;
    *(uint8_t*)0x7fff001fed45 = 0x7b;
    *(uint8_t*)0x7fff001fed44 = 0xb3;
    *(uint8_t*)0x7fff001fed43 = 0x6c;
    *(uint8_t*)0x7fff001fed42 = 0xef;
    *(uint8_t*)0x7fff001fed41 = 0x1f;
    *(uint64_t*)0x7fff001fed40 = v3254;

    // 0x14257f446: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14257f47d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14257f494: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3332;

    // 0x14257f4f8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3483;

    // 0x14257f4ff: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3501;

    // 0x14257f515: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1c17b278208ea658;

    // 0x14257f51b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3538;

    // 0x14257f610: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb1a9af6acd14cacf;

    // 0x14257f61d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3828;

    // 0x14257f6b1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc;
    *(uint8_t*)0x7fff001fed4e = 0x7b;
    *(uint8_t*)0x7fff001fed4d = 0x1f;
    *(uint8_t*)0x7fff001fed4c = 0x73;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0x1b;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v3997;

    // 0x14257f6c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x7e;
    *(uint8_t*)0x7fff001fed76 = 0x6;
    *(uint8_t*)0x7fff001fed75 = 0xc;
    *(uint8_t*)0x7fff001fed74 = 0xfb;
    *(uint8_t*)0x7fff001fed73 = 0xb7;
    *(uint8_t*)0x7fff001fed72 = 0xf5;
    *(uint8_t*)0x7fff001fed71 = 0x86;
    *(uint64_t*)0x7fff001fed70 = v3944;

    // 0x14257f6d9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0x13;
    *(uint8_t*)0x7fff001fed55 = 0xd0;
    *(uint8_t*)0x7fff001fed54 = 0xa6;
    *(uint8_t*)0x7fff001fed53 = 0x7d;
    *(uint8_t*)0x7fff001fed52 = 0x5a;
    *(uint8_t*)0x7fff001fed51 = 0x9d;
    *(uint64_t*)0x7fff001fed50 = v4050;

    // 0x14257f6e9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4072;

    // 0x14257f734: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0x37;
    *(uint8_t*)0x7fff001fed65 = 0x5b;
    *(uint8_t*)0x7fff001fed64 = 0xe0;
    *(uint8_t*)0x7fff001fed63 = 0xd4;
    *(uint8_t*)0x7fff001fed62 = 0x37;
    *(uint8_t*)0x7fff001fed61 = 0x38;
    *(uint64_t*)0x7fff001fed60 = v4173;

    // 0x14257f771: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4239;

    // 0x14257f77f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x4e;
    *(uint8_t*)0x7fff001fed6e = 0x18;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x4c;
    *(uint8_t*)0x7fff001fed6b = 0x9f;
    *(uint8_t*)0x7fff001fed6a = 0x64;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v3472;

    // 0x14257f847: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf2;
    *(uint8_t*)0x7fff001fedc6 = 0x5;
    *(uint8_t*)0x7fff001fedc5 = 0x8a;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0x19;
    *(uint8_t*)0x7fff001fedc2 = 0x45;
    *(uint8_t*)0x7fff001fedc1 = 0xbc;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x14257f8c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc165f15f9afd7553;

    // 0x14257f8d8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4659;

    // 0x14257f8e2: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x7d;
    *(uint8_t*)0x7fff001fed86 = 0xb7;
    *(uint8_t*)0x7fff001fed85 = 0x7b;
    *(uint8_t*)0x7fff001fed84 = 0x9e;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0xd7;
    *(uint8_t*)0x7fff001fed81 = 0xd7;
    *(uint64_t*)0x7fff001fed80 = v4679;

    // 0x14257f8f0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4713;

    // 0x14257f912: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4755;

    // 0x14257f9d5: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t109;
    *(uint8_t*)0x7fff001fede6 = t110;
    *(uint8_t*)0x7fff001fede5 = t111;
    *(uint8_t*)0x7fff001fede4 = t112;
    *(uint8_t*)0x7fff001fede3 = t113;
    *(uint8_t*)0x7fff001fede2 = t114;
    *(uint8_t*)0x7fff001fede1 = t115;
    *(uint64_t*)0x7fff001fede0 = v4932;

    // 0x14257f9e2: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t116;
    *(uint8_t*)0x7fff001fedde = t117;
    *(uint8_t*)0x7fff001feddd = t118;
    *(uint8_t*)0x7fff001feddc = t119;
    *(uint8_t*)0x7fff001feddb = t120;
    *(uint8_t*)0x7fff001fedda = t121;
    *(uint8_t*)0x7fff001fedd9 = t122;
    *(uint64_t*)0x7fff001fedd8 = v4947;

    // 0x14257fa36: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14257fa40: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14257fa4a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x98;
    *(uint8_t*)0x7fff001fee0e = 0x7b;
    *(uint8_t*)0x7fff001fee0d = 0x36;
    *(uint8_t*)0x7fff001fee0c = 0xb4;
    *(uint8_t*)0x7fff001fee0b = 0x60;
    *(uint8_t*)0x7fff001fee0a = 0x41;
    *(uint8_t*)0x7fff001fee09 = 0x39;
    *(uint64_t*)0x7fff001fee08 = v5101;

    // 0x14257fa53: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t123;
    *(uint8_t*)0x7fff001fed8e = t124;
    *(uint8_t*)0x7fff001fed8d = t125;
    *(uint8_t*)0x7fff001fed8c = t126;
    *(uint8_t*)0x7fff001fed8b = t127;
    *(uint8_t*)0x7fff001fed8a = t128;
    *(uint8_t*)0x7fff001fed89 = t129;
    *(uint64_t*)0x7fff001fed88 = v5114;

    // 0x14257fa62: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v5127;

    // 0x14257fa78: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5144;

    // 0x14257fabd: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v5172;

    // 0x14257facf: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x7a;
    *(uint8_t*)0x7fff001fedce = 0xa0;
    *(uint8_t*)0x7fff001fedcd = 0x91;
    *(uint8_t*)0x7fff001fedcc = 0x18;
    *(uint8_t*)0x7fff001fedcb = 0xac;
    *(uint8_t*)0x7fff001fedca = 0xfc;
    *(uint8_t*)0x7fff001fedc9 = 0x5d;
    *(uint64_t*)0x7fff001fedc8 = v5243;

    // 0x14257faf6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5291;

    // 0x14257fb07: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4920;

    // 0x14257fb33: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x5a;
    *(uint8_t*)0x7fff001fedd6 = 0x41;
    *(uint8_t*)0x7fff001fedd5 = 0x35;
    *(uint8_t*)0x7fff001fedd4 = 0xaf;
    *(uint8_t*)0x7fff001fedd3 = 0x85;
    *(uint8_t*)0x7fff001fedd2 = 0x2;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v5373;

    // 0x14257fbce: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v4679;

    // 0x14257fc20: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x31;
    *(uint8_t*)0x7fff001fee16 = 0x21;
    *(uint8_t*)0x7fff001fee15 = 0xe;
    *(uint8_t*)0x7fff001fee14 = 0x3e;
    *(uint8_t*)0x7fff001fee13 = 0xb9;
    *(uint8_t*)0x7fff001fee12 = 0x96;
    *(uint8_t*)0x7fff001fee11 = 0x4c;
    *(uint64_t*)0x7fff001fee10 = v5632;

    // 0x14257fcbb: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xd5;
    *(uint8_t*)0x7fff001fee26 = 0x9c;
    *(uint8_t*)0x7fff001fee25 = 0xab;
    *(uint8_t*)0x7fff001fee24 = 0x2d;
    *(uint8_t*)0x7fff001fee23 = 0xe2;
    *(uint8_t*)0x7fff001fee22 = 0xf1;
    *(uint8_t*)0x7fff001fee21 = 0x30;
    *(uint64_t*)0x7fff001fee20 = v5856;

    // 0x14257fd32: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xe0;
    *(uint8_t*)0x7fff001fee1e = 0x5e;
    *(uint8_t*)0x7fff001fee1d = 0xd7;
    *(uint8_t*)0x7fff001fee1c = 0x57;
    *(uint8_t*)0x7fff001fee1b = 0x9a;
    *(uint8_t*)0x7fff001fee1a = 0x28;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v5960;

    // 0x14257fd7b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0x9c;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xe2;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x30;
    *(uint64_t*)0x7fff001fee40 = v6056;

    // 0x14257fd7f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6046;

    // 0x14257fdba: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x9e;
    *(uint8_t*)0x7fff001fef34 = 0x42;
    *(uint8_t*)0x7fff001fef33 = 0x42;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v6150;

    // 0x14257fdc6: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t130;
    *(uint8_t*)0x7fff001fef46 = t131;
    *(uint8_t*)0x7fff001fef45 = t132;
    *(uint8_t*)0x7fff001fef44 = t133;
    *(uint8_t*)0x7fff001fef43 = t134;
    *(uint8_t*)0x7fff001fef42 = t135;
    *(uint8_t*)0x7fff001fef41 = t136;
    *(uint64_t*)0x7fff001fef40 = v6169;

    // 0x14257fdd2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t137;
    *(uint8_t*)0x7fff001fefb6 = t138;
    *(uint8_t*)0x7fff001fefb5 = t139;
    *(uint8_t*)0x7fff001fefb4 = t140;
    *(uint8_t*)0x7fff001fefb3 = t141;
    *(uint8_t*)0x7fff001fefb2 = t142;
    *(uint8_t*)0x7fff001fefb1 = t143;
    *(uint64_t*)0x7fff001fefb0 = v6182;

    // 0x14257fe41: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t144;
    *(uint8_t*)0x7fff001fefde = t145;
    *(uint8_t*)0x7fff001fefdd = t146;
    *(uint8_t*)0x7fff001fefdc = t147;
    *(uint8_t*)0x7fff001fefdb = t148;
    *(uint8_t*)0x7fff001fefda = t149;
    *(uint8_t*)0x7fff001fefd9 = t150;
    *(uint64_t*)0x7fff001fefd8 = v6308;

    // 0x14257fea1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x42;
    *(uint8_t*)0x7fff001fefe1 = 0x3b;
    *(uint64_t*)0x7fff001fefe0 = v6419;

    // 0x14257feb3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xba;
    *(uint8_t*)0x7fff001fefee = 0x59;
    *(uint8_t*)0x7fff001fefed = 0x2a;
    *(uint8_t*)0x7fff001fefec = 0xfe;
    *(uint8_t*)0x7fff001fefeb = 0xbb;
    *(uint8_t*)0x7fff001fefea = 0xb5;
    *(uint8_t*)0x7fff001fefe9 = 0x90;
    *(uint64_t*)0x7fff001fefe8 = v6438;

    // 0x14257fec5: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xe8;
    *(uint8_t*)0x7fff001feff6 = 0xc8;
    *(uint8_t*)0x7fff001feff5 = 0xc3;
    *(uint8_t*)0x7fff001feff4 = 0x8f;
    *(uint8_t*)0x7fff001feff3 = 0x36;
    *(uint8_t*)0x7fff001feff2 = 0x9f;
    *(uint8_t*)0x7fff001feff1 = 0xeb;
    *(uint64_t*)0x7fff001feff0 = v6451;

    // 0x14257fefc: mov qword ptr [r12 + 0x1b8], rdi
    *(uint64_t*)0x7fff001feff8 = v6508;

    // 0x1403f12f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1403f12fb;

    // 0x1403f1303: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1403f1307;

    // 0x4749e42421fa0d4: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = 0x24;
```
