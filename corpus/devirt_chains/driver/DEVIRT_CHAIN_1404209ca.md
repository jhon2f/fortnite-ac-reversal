# Devirtualized pseudocode — chain driver_1404209ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404209ca` |
| seed | `0x281c0f2e8f42dcb0` |
| insns_emulated | `4000` |
| expected_insns | `11340` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141ce2322` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3425 |
| raw mem_writes | 3070 |
| stmts after lifting | 6495 |
| constant-only writes before fold | 5522 |
| constant-only writes after fold  | 5522 |
| byte-stores coalesced | 308 |
| stmts killed by DCE | 3453 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xda4f122b385366c9
   rcx = 0x77
   rdx = 0x7ffffffffff
   r12 = 0x3fffffffffffffff
   r13 = 0x84b2c428fa5298c9
   rsp = 0x7fff001fe7d0
   rip = 0x141ce2329
```

## CSE common sub-expressions

```
    t1 = (v2813 - v2807)
    t2 = extract<63:56>(v2048)
    t3 = extract<55:48>(v2048)
    t4 = extract<47:40>(v2048)
    t5 = extract<39:32>(v2048)
    t6 = extract<31:24>(v2048)
    t7 = extract<23:16>(v2048)
    t8 = extract<15:8>(v2048)
    t9 = extract<63:56>(v2050)
   t10 = extract<55:48>(v2050)
   t11 = extract<47:40>(v2050)
   t12 = extract<39:32>(v2050)
   t13 = extract<31:24>(v2050)
   t14 = extract<23:16>(v2050)
   t15 = extract<15:8>(v2050)
   t16 = extract<63:56>(v2054)
   t17 = extract<55:48>(v2054)
   t18 = extract<47:40>(v2054)
   t19 = extract<39:32>(v2054)
   t20 = extract<31:24>(v2054)
   t21 = extract<23:16>(v2054)
   t22 = extract<15:8>(v2054)
   t23 = extract<63:56>(v2058)
   t24 = extract<55:48>(v2058)
   t25 = extract<47:40>(v2058)
   t26 = extract<39:32>(v2058)
   t27 = extract<31:24>(v2058)
   t28 = extract<23:16>(v2058)
   t29 = extract<15:8>(v2058)
   t30 = extract<63:56>(v2056)
   t31 = extract<55:48>(v2056)
   t32 = extract<47:40>(v2056)
   t33 = extract<39:32>(v2056)
   t34 = extract<31:24>(v2056)
   t35 = extract<23:16>(v2056)
   t36 = extract<15:8>(v2056)
   t37 = extract<63:56>(v2051)
   t38 = extract<55:48>(v2051)
   t39 = extract<47:40>(v2051)
   t40 = extract<39:32>(v2051)
   t41 = extract<31:24>(v2051)
   t42 = extract<23:16>(v2051)
   t43 = extract<15:8>(v2051)
   t44 = extract<63:56>(v2053)
   t45 = extract<55:48>(v2053)
   t46 = extract<47:40>(v2053)
   t47 = extract<39:32>(v2053)
   t48 = extract<31:24>(v2053)
   t49 = extract<23:16>(v2053)
   t50 = extract<15:8>(v2053)
   t51 = extract<63:56>(v2055)
   t52 = extract<55:48>(v2055)
   t53 = extract<47:40>(v2055)
   t54 = extract<39:32>(v2055)
   t55 = extract<31:24>(v2055)
   t56 = extract<23:16>(v2055)
   t57 = extract<15:8>(v2055)
   t58 = extract<63:56>(v2057)
   t59 = extract<55:48>(v2057)
   t60 = extract<47:40>(v2057)
   t61 = extract<39:32>(v2057)
   t62 = extract<31:24>(v2057)
   t63 = extract<23:16>(v2057)
   t64 = extract<15:8>(v2057)
   t65 = extract<63:56>(v2403)
   t66 = extract<55:48>(v2403)
   t67 = extract<47:40>(v2403)
   t68 = extract<39:32>(v2403)
   t69 = extract<31:24>(v2403)
   t70 = extract<23:16>(v2403)
   t71 = extract<15:8>(v2403)
   t72 = extract<63:56>(v2059)
   t73 = extract<55:48>(v2059)
   t74 = extract<47:40>(v2059)
   t75 = extract<39:32>(v2059)
   t76 = extract<31:24>(v2059)
   t77 = extract<23:16>(v2059)
   t78 = extract<15:8>(v2059)
   t79 = extract<63:56>(v2049)
   t80 = extract<55:48>(v2049)
   t81 = extract<47:40>(v2049)
   t82 = extract<39:32>(v2049)
   t83 = extract<31:24>(v2049)
   t84 = extract<23:16>(v2049)
   t85 = extract<15:8>(v2049)
   t86 = extract<63:56>(v2807)
   t87 = extract<55:48>(v2807)
   t88 = extract<47:40>(v2807)
   t89 = extract<39:32>(v2807)
   t90 = extract<31:24>(v2807)
   t91 = extract<23:16>(v2807)
   t92 = extract<15:8>(v2807)
   t93 = extract<63:56>(v2941)
   t94 = extract<55:48>(v2941)
   t95 = extract<47:40>(v2941)
   t96 = extract<39:32>(v2941)
   t97 = extract<31:24>(v2941)
   t98 = extract<23:16>(v2941)
   t99 = extract<15:8>(v2941)
  t100 = extract<63:56>(v3002)
  t101 = extract<55:48>(v3002)
  t102 = extract<47:40>(v3002)
  t103 = extract<39:32>(v3002)
  t104 = extract<31:24>(v3002)
  t105 = extract<23:16>(v3002)
  t106 = extract<15:8>(v3002)
  t107 = extract<63:56>(v3015)
  t108 = extract<55:48>(v3015)
  t109 = extract<47:40>(v3015)
  t110 = extract<39:32>(v3015)
  t111 = extract<31:24>(v3015)
  t112 = extract<23:16>(v3015)
  t113 = extract<15:8>(v3015)
  t114 = extract<63:56>(v3067)
  t115 = extract<55:48>(v3067)
  t116 = extract<47:40>(v3067)
  t117 = extract<39:32>(v3067)
  t118 = extract<31:24>(v3067)
  t119 = extract<23:16>(v3067)
  t120 = extract<15:8>(v3067)
  t121 = extract<63:56>(v3093)
  t122 = extract<55:48>(v3093)
  t123 = extract<47:40>(v3093)
  t124 = extract<39:32>(v3093)
  t125 = extract<31:24>(v3093)
  t126 = extract<23:16>(v3093)
  t127 = extract<15:8>(v3093)
  t128 = extract<63:56>(v3106)
  t129 = extract<55:48>(v3106)
  t130 = extract<47:40>(v3106)
  t131 = extract<39:32>(v3106)
  t132 = extract<31:24>(v3106)
  t133 = extract<23:16>(v3106)
  t134 = extract<15:8>(v3106)
  t135 = extract<63:56>(v3119)
  t136 = extract<55:48>(v3119)
  t137 = extract<47:40>(v3119)
  t138 = extract<39:32>(v3119)
  t139 = extract<31:24>(v3119)
  t140 = extract<23:16>(v3119)
  t141 = extract<15:8>(v3119)
  t142 = extract<63:56>(v3171)
  t143 = extract<55:48>(v3171)
  t144 = extract<47:40>(v3171)
  t145 = extract<39:32>(v3171)
  t146 = extract<31:24>(v3171)
  t147 = extract<23:16>(v3171)
  t148 = extract<15:8>(v3171)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424cb39f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cde7fd: mov rbp, rsp
    rbp = v2770;

    // 0x141cde800: sub rsp, 0x660
    rsp = 0x7fff001fe7d0;

    // 0x141cde807: mov r8, r12
    r8 = v2673;

    // 0x141cde80a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cde815: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141cde81a: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x141cde829: mov rcx, rdx
    rcx = v2811;

    // 0x141cde82c: mov r9, rdx
    r9 = v2811;

    // 0x141cde82f: sub rcx, rdi
    rcx = t1;

    // 0x141cde839: mov r13, qword ptr [r8 + 0x198]
    r13 = v2731;

    // 0x141cde86b: mov r10, rdx
    r10 = v2885;

    // 0x141cde87f: mov rsi, r9
    rsi = v2815;

    // 0x141cde885: mov rdx, rsi
    rdx = v2911;

    // 0x141cde888: mov r15, rsi
    r15 = v2911;

    // 0x141cde89b: mov rdx, qword ptr [r8 + 8]
    rdx = v2048;

    // 0x141cde8a6: imul rsi, r10
    rsi = v2933;

    // 0x141cde8c2: imul rcx, r10
    rcx = v2817;

    // 0x141cde8c6: mov rdx, qword ptr [r8 + 0x50]
    rdx = v2054;

    // 0x141cde8d1: mov rdx, qword ptr [r8 + 0x88]
    rdx = v2058;

    // 0x141cde8df: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x141cde909: mov rdx, qword ptr [r8 + 0xe8]
    rdx = v2051;

    // 0x141cde917: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x141cde925: mov rdx, qword ptr [r8 + 0xf8]
    rdx = v2053;

    // 0x141cde933: mov rdx, qword ptr [r8 + 0x100]
    rdx = v2055;

    // 0x141cde941: mov rdx, qword ptr [r8 + 0x120]
    rdx = v2057;

    // 0x141cde979: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2049;

    // 0x141cde9c5: mov rsi, rcx
    rsi = v3231;

    // 0x141cde9d9: mov r8, r10
    r8 = v3210;

    // 0x141cde9dc: xor r8, rdi
    r8 = v3255;

    // 0x141cde9e3: mov rcx, r8
    rcx = v3266;

    // 0x141cde9ea: mov r9, r8
    r9 = v3266;

    // 0x141cde9f7: or rbx, rsi
    rbx = v3295;

    // 0x141cdea12: mov rsi, r10
    rsi = v3210;

    // 0x141cdea15: xor rsi, rdi
    rsi = v3326;

    // 0x141cdea1c: mov rcx, rsi
    rcx = v3337;

    // 0x141cdea23: mov rdx, rsi
    rdx = v3337;

    // 0x141cdea41: mov rdi, r10
    rdi = v3210;

    // 0x141cdea4b: xor rdi, rsi
    rdi = v3384;

    // 0x141cdea52: mov rcx, rdi
    rcx = v3406;

    // 0x141cdea59: mov r8, rdi
    r8 = v3406;

    // 0x141cdea7a: mov r14, r9
    r14 = v3322;

    // 0x141cdeabb: or r9, rcx
    r9 = v3437;

    // 0x141cdeacc: mov r9, r10
    r9 = v3210;

    // 0x141cdeacf: xor r9, r11
    r9 = v3540;

    // 0x141cdead6: mov rcx, r9
    rcx = v3551;

    // 0x141cdeadd: mov r10, r9
    r10 = v3551;

    // 0x141cdeb1a: imul rax, rbx
    rax = v3632;

    // 0x141cdeb31: mov r10, qword ptr [rbp - 0x80]
    r10 = v2885;

    // 0x141cdeb35: imul rsi, r10
    rsi = v3657;

    // 0x141cdeb46: mov rcx, qword ptr [rax + rdx]
    rcx = v3297;

    // 0x141cdeb54: mov rdx, rcx
    rdx = v3697;

    // 0x141cdeb57: mov r8, rcx
    r8 = v3697;

    // 0x141cdeb61: mov rcx, rdx
    rcx = v3712;

    // 0x141cdeb68: mov r9, rdx
    r9 = v3712;

    // 0x141cdeb7c: mov rdi, r8
    rdi = v3703;

    // 0x141cdeb7f: mov r11, r8
    r11 = v3703;

    // 0x141cdeb89: mov rcx, rdi
    rcx = v3754;

    // 0x141cdeb90: mov r8, rdi
    r8 = v3754;

    // 0x141cdebc2: mov rsi, r11
    rsi = v3745;

    // 0x141cdebc5: mov r14, r11
    r14 = v3745;

    // 0x141cdebd6: mov rcx, rsi
    rcx = v3845;

    // 0x141cdebdd: mov rdi, rsi
    rdi = v3845;

    // 0x141cdebf1: mov r11, r9
    r11 = v3790;

    // 0x141cdec25: mov r9, rdx
    r9 = v3933;

    // 0x141cdec41: mov rsi, r14
    rsi = v3825;

    // 0x141cdec4b: mov rcx, rsi
    rcx = v3981;

    // 0x141cdec52: mov rdi, rsi
    rdi = v3981;

    // 0x141cdec84: mov rcx, rax
    rcx = v4042;

    // 0x141cdec87: or rcx, rbx
    rcx = v3625;

    // 0x141cdec91: mov rbx, qword ptr [rbp - 8]
    rbx = v3495;

    // 0x141cdec99: imul rax, rcx
    rax = v4082;

    // 0x141cdec9d: mov r11, rcx
    r11 = v4062;

    // 0x141cdecae: mov r14, r10
    r14 = v3681;

    // 0x141cdecb1: imul rcx, r10
    rcx = v4103;

    // 0x141cdecda: mov rsi, rax
    rsi = v4146;

    // 0x141cdecdd: mov r9, rax
    r9 = v4146;

    // 0x141cdece7: mov rcx, rsi
    rcx = v4161;

    // 0x141cdecee: mov rax, rsi
    rax = v4161;

    // 0x141cded02: mov r8, r9
    r8 = v4152;

    // 0x141cded05: mov r10, r9
    r10 = v4152;

    // 0x141cded0f: mov rcx, r8
    rcx = v4203;

    // 0x141cded16: mov r9, r8
    r9 = v4203;

    // 0x141cded48: mov rsi, r10
    rsi = v4194;

    // 0x141cded4b: mov r9, r10
    r9 = v4194;

    // 0x141cded5c: mov rcx, rsi
    rcx = v4294;

    // 0x141cded63: mov rdi, rsi
    rdi = v4294;

    // 0x141cdedb8: mov rcx, r9
    rcx = v4394;

    // 0x141cdedbf: mov r10, r9
    r10 = v4394;

    // 0x141cdedf1: or r11, rax
    r11 = v4088;

    // 0x141cdedfb: mov rdi, rbx
    rdi = v4080;

    // 0x141cdee02: imul rax, r11
    rax = v4493;

    // 0x141cdee16: imul rsi, r14
    rsi = v4507;

    // 0x141cdee32: mov rbx, r12
    rbx = v2809;

    // 0x141cdee67: mov rax, rdx
    rax = v4611;

    // 0x141cdee6a: imul rax, r14
    rax = v4630;

    // 0x141cdee95: mov rsi, rdx
    rsi = v4668;

    // 0x141cdee9c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3028;

    // 0x141cdeeba: mov r8, rdx
    r8 = v4691;

    // 0x141cdeece: mov rax, rsi
    rax = v4676;

    // 0x141cdeed1: imul rax, r14
    rax = v4750;

    // 0x141cdeedc: imul rdx, r14
    rdx = v4742;

    // 0x141cdeee0: mov rbx, r14
    rbx = v4111;

    // 0x141cdef06: mov rdx, rdi
    rdx = v4491;

    // 0x141cdef16: mov rsi, rdi
    rsi = v4812;

    // 0x141cdef24: mov rcx, rdi
    rcx = v4812;

    // 0x141cdef27: mov r9, rdi
    r9 = v4812;

    // 0x141cdef46: mov rcx, r8
    rcx = v4879;

    // 0x141cdef57: mov rdi, r9
    rdi = v4836;

    // 0x141cdef7c: mov r14, r8
    r14 = v4879;

    // 0x141cdef7f: or rsi, rcx
    rsi = v4953;

    // 0x141cdef82: mov rcx, r9
    rcx = v4836;

    // 0x141cdef94: or rcx, rsi
    rcx = v4962;

    // 0x141cdefa1: mov rsi, r9
    rsi = v4836;

    // 0x141cdefb4: or rcx, rsi
    rcx = v5007;

    // 0x141cdefb7: mov r10, r9
    r10 = v4836;

    // 0x141cdefbe: mov r8, r10
    r8 = v5032;

    // 0x141cdefc5: or r10, rcx
    r10 = v5023;

    // 0x141cdefd2: mov rdi, r10
    rdi = v5048;

    // 0x141cdefd5: mov r11, r10
    r11 = v5048;

    // 0x141cdefd8: xor rdi, rsi
    rdi = v5055;

    // 0x141cdefdf: mov rcx, rdi
    rcx = v5068;

    // 0x141cdefe6: mov r10, rdi
    r10 = v5068;

    // 0x141cdf015: mov rsi, r11
    rsi = v5059;

    // 0x141cdf018: xor rsi, rdx
    rsi = v5129;

    // 0x141cdf01f: mov rcx, rsi
    rcx = v5140;

    // 0x141cdf026: mov rdi, rsi
    rdi = v5140;

    // 0x141cdf02d: shr rdi, cl
    rdi = v5155;

    // 0x141cdf037: imul rax, rbx
    rax = v4792;

    // 0x141cdf03b: mov rcx, r9
    rcx = v4836;

    // 0x141cdf049: mov rcx, r14
    rcx = v4960;

    // 0x141cdf097: mov rsi, r11
    rsi = v5059;

    // 0x141cdf09a: xor rsi, rdx
    rsi = v5278;

    // 0x141cdf0a1: mov rcx, rsi
    rcx = v5300;

    // 0x141cdf0a8: mov rdi, rsi
    rdi = v5300;

    // 0x141cdf0af: shr rdi, cl
    rdi = v5315;

    // 0x141cdf0e5: mov rsi, r11
    rsi = v5059;

    // 0x141cdf0e8: xor rsi, rdx
    rsi = v5374;

    // 0x141cdf0ef: mov rcx, rsi
    rcx = v5385;

    // 0x141cdf0f6: mov rdi, rsi
    rdi = v5385;

    // 0x141cdf12f: mov rdx, r9
    rdx = v4836;

    // 0x141cdf13d: mov rax, r14
    rax = v4960;

    // 0x141cdf166: mov r15, rdx
    r15 = v5542;

    // 0x141cdf194: or r15, rax
    r15 = v5587;

    // 0x141cdf266: mov rcx, r14
    rcx = v5555;

    // 0x141cdf273: mov rdx, r11
    rdx = v5566;

    // 0x141cdf2ab: mov r8, r14
    r8 = v5555;

    // 0x141cdf2b2: mov r9, r11
    r9 = v5566;

    // 0x141cdf304: mov rcx, r12
    rcx = v6206;

    // 0x141cdf310: mov rsi, rax
    rsi = v6217;

    // 0x141cdf313: mov r13, rax
    r13 = v6217;

    // 0x141cdf334: mov rax, r14
    rax = v5555;

    // 0x141cdf342: mov rax, r11
    rax = v5566;

    // 0x141cdf35a: mov rax, r14
    rax = v5555;

    // 0x141cdf368: mov rdx, r12
    rdx = v6206;

    // 0x141cdf36f: mov rax, r11
    rax = v5566;

    // 0x141cdf37d: mov rax, r13
    rax = v6221;

    // 0x141cdf3ba: mov rdi, r14
    rdi = v5555;

    // 0x141cdf3c8: mov rdi, r12
    rdi = v6206;

    // 0x141cdf3cf: mov r8, r11
    r8 = v5566;

    // 0x141cdf3dd: mov r8, r13
    r8 = v6221;

    // 0x141cdf421: mov rcx, r12
    rcx = v6206;

    // 0x141cdf428: mov rsi, r13
    rsi = v6221;

    // 0x141cdf449: mov rax, r14
    rax = v5555;

    // 0x141cdf457: mov rax, r11
    rax = v5566;

    // 0x141cdf46f: mov rax, r14
    rax = v5555;

    // 0x141cdf472: mov r10, r14
    r10 = v5555;

    // 0x141cdf480: mov rdx, r12
    rdx = v6206;

    // 0x141cdf487: mov rax, r11
    rax = v5566;

    // 0x141cdf495: mov rax, r13
    rax = v6221;

    // 0x141cdf4d2: mov rdi, r14
    rdi = v5555;

    // 0x141cdf4e0: mov rdi, r12
    rdi = v6206;

    // 0x141cdf4e7: mov r8, r11
    r8 = v5566;

    // 0x141cdf4f5: mov r8, r13
    r8 = v6221;

    // 0x141cdf543: mov rsi, r15
    rsi = v7079;

    // 0x141cdf54d: mov rcx, rsi
    rcx = v7097;

    // 0x141cdf554: mov rax, rsi
    rax = v7097;

    // 0x141cdf568: mov r8, r15
    r8 = v7079;

    // 0x141cdf572: mov rcx, r8
    rcx = v7137;

    // 0x141cdf579: mov r9, r8
    r9 = v7137;

    // 0x141cdf5bb: mov rdx, r15
    rdx = v7079;

    // 0x141cdf5c5: mov rcx, rdx
    rcx = v7233;

    // 0x141cdf5cc: mov rsi, rdx
    rsi = v7233;

    // 0x141cdf608: mov rsi, r15
    rsi = v7079;

    // 0x141cdf612: mov rcx, rsi
    rcx = v7323;

    // 0x141cdf619: mov rdi, rsi
    rdi = v7323;

    // 0x141cdf64c: mov rax, qword ptr [rbp - 0x3f8]
    rax = v4836;

    // 0x141cdf65d: mov r14, qword ptr [rbp - 0x90]
    r14 = v4960;

    // 0x141cdf67a: mov rsi, r14
    rsi = v7424;

    // 0x141cdf67d: mov r9, r14
    r9 = v7424;

    // 0x141cdf6f8: mov r15, r11
    r15 = v5566;

    // 0x141cdf755: mov r14, r10
    r14 = v6763;

    // 0x141cdf7fd: mov rcx, r12
    rcx = v6206;

    // 0x141cdf804: mov rsi, r13
    rsi = v6221;

    // 0x141cdf821: mov rdx, r14
    rdx = v7859;

    // 0x141cdf82f: mov rdx, r15
    rdx = v7710;

    // 0x141cdf843: mov rdx, r14
    rdx = v7859;

    // 0x141cdf858: mov rax, r12
    rax = v6206;

    // 0x141cdf864: mov r8, r15
    r8 = v7710;

    // 0x141cdf879: mov rdi, r13
    rdi = v6221;

    // 0x141cdf8b0: mov r8, r14
    r8 = v7859;

    // 0x141cdf8be: mov r8, r12
    r8 = v6206;

    // 0x141cdf8d0: mov r14, r13
    r14 = v6221;

    // 0x141cdf913: mov r15, qword ptr [rbp - 0x90]
    r15 = v4960;

    // 0x141cdf9ed: mov r11, r13
    r11 = v6221;

    // 0x141cdfa0c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7859;

    // 0x141cdfa27: mov r13, qword ptr [rbp - 0x100]
    r13 = v7710;

    // 0x141cdfbb5: mov rdx, r11
    rdx = v8921;

    // 0x141cdfbbc: mov rax, r12
    rax = v6206;

    // 0x141cdfbf5: mov rsi, r11
    rsi = v8921;

    // 0x141cdfbfc: mov r8, r12
    r8 = v6206;

    // 0x141cdfc46: mov rax, r12
    rax = v6206;

    // 0x141cdfc4d: mov r8, r11
    r8 = v8921;

    // 0x141cdfc70: mov rsi, r12
    rsi = v6206;

    // 0x141cdfc7f: mov rsi, r14
    rsi = v8973;

    // 0x141cdfc90: mov r10, r13
    r10 = v9009;

    // 0x141cdfc9c: mov rbx, r14
    rbx = v8973;

    // 0x141cdfcaa: mov rsi, r13
    rsi = v9009;

    // 0x141cdfcb7: mov r15, r13
    r15 = v9009;

    // 0x141cdfcf7: mov rax, r14
    rax = v8973;

    // 0x141cdfd09: mov rax, r13
    rax = v9009;

    // 0x141cdfd36: mov r11, r13
    r11 = v9009;

    // 0x141cdfd5f: or r9, rax
    r9 = v10308;

    // 0x141cdfd6c: mov rsi, r9
    rsi = v10315;

    // 0x141cdfd7d: mov rcx, rsi
    rcx = v10344;

    // 0x141cdfd84: mov rax, rsi
    rax = v10344;

    // 0x141cdfd98: mov r8, r9
    r8 = v10315;

    // 0x141cdfda2: mov rcx, r8
    rcx = v10384;

    // 0x141cdfda9: mov r9, r8
    r9 = v10384;

    // 0x141cdfde4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8181;

    // 0x141cdfde8: mov rax, qword ptr [rbp - 0x110]
    rax = v8208;

    // 0x141cdfdf7: mov rdx, rax
    rdx = v10498;

    // 0x141cdfe02: mov rdi, rcx
    rdi = v10516;

    // 0x141cdfe08: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8303;

    // 0x141cdfe12: mov rsi, qword ptr [rbp - 0x120]
    rsi = v8254;

    // 0x141cdfe6d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9964;

    // 0x141cdfe8a: mov rax, rdx
    rax = v10743;

    // 0x141cdfea2: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10015;

    // 0x141cdfeb1: mov r8, rsi
    r8 = v10790;

    // 0x141cdff0d: mov rdx, qword ptr [rbp - 0x208]
    rdx = v6265;

    // 0x141cdff16: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6285;

    // 0x141cdff23: mov rsi, rdx
    rsi = v10971;

    // 0x141cdff3a: mov rax, rdi
    rax = v11013;

    // 0x141cdff41: mov rdi, qword ptr [rbp - 0x160]
    rdi = v6327;

    // 0x141cdff58: mov rsi, qword ptr [rbp - 0x168]
    rsi = v6356;

    // 0x141cdff65: mov r10, rsi
    r10 = v11062;

    // 0x141cdff6f: mov r8, rdi
    r8 = v11080;

    // 0x141ce0117: mov rdx, qword ptr [rbp - 0x238]
    rdx = v6701;

    // 0x141ce0120: mov rdi, qword ptr [rbp - 0x240]
    rdi = v6721;

    // 0x141ce012d: mov rsi, rdx
    rsi = v11814;

    // 0x141ce0149: mov rdx, rdi
    rdx = v11856;

    // 0x141ce0150: mov rdi, qword ptr [rbp - 0x248]
    rdi = v6765;

    // 0x141ce0168: mov rsi, qword ptr [rbp - 0x250]
    rsi = v6794;

    // 0x141ce0175: mov r10, rsi
    r10 = v11905;

    // 0x141ce017f: mov r8, rdi
    r8 = v11923;

    // 0x141ce01eb: mov r11, qword ptr [rbp - 0x90]
    r11 = v4960;

    // 0x141ce01ff: mov rax, rsi
    rax = v12106;

    // 0x141ce02d6: mov rax, rdi
    rax = v12459;

    // 0x141ce0394: mov rax, r9
    rax = v12771;

    // 0x141ce0397: mov rdi, r9
    rdi = v12771;

    // 0x141ce03a1: mov rcx, rax
    rcx = v12791;

    // 0x141ce03a8: mov r9, rax
    r9 = v12791;

    // 0x141ce03bc: mov rsi, rdi
    rsi = v12782;

    // 0x141ce03bf: mov r10, rdi
    r10 = v12782;

    // 0x141ce03c9: mov rcx, rsi
    rcx = v12833;

    // 0x141ce03d0: mov rdi, rsi
    rdi = v12833;

    // 0x141ce040b: mov rdi, qword ptr [rbp - 0x198]
    rdi = v10315;

    // 0x141ce0412: mov rdx, rdi
    rdx = v12909;

    // 0x141ce041c: mov rcx, rdx
    rcx = v12920;

    // 0x141ce0423: mov rsi, rdx
    rsi = v12920;

    // 0x141ce0434: mov r13, qword ptr [rbp - 0x190]
    r13 = v10431;

    // 0x141ce0467: mov rdx, r10
    rdx = v12824;

    // 0x141ce0471: mov rcx, rdx
    rcx = v13007;

    // 0x141ce0478: mov rsi, rdx
    rsi = v13007;

    // 0x141ce04b5: mov rdx, rdi
    rdx = v12909;

    // 0x141ce04bf: mov rcx, rdx
    rcx = v13092;

    // 0x141ce04c6: mov rsi, rdx
    rsi = v13092;

    // 0x141ce04fc: mov rdx, r10
    rdx = v12824;

    // 0x141ce0506: mov rcx, rdx
    rcx = v13166;

    // 0x141ce050d: mov rsi, rdx
    rsi = v13166;

    // 0x141ce0552: mov rcx, qword ptr [rbp - 0x260]
    rcx = v5099;

    // 0x141ce055d: mov rdx, rax
    rdx = v13278;

    // 0x141ce0560: add rcx, qword ptr [rbp - 0x78]
    rcx = v4611;

    // 0x141ce0564: mov r14, qword ptr [rbp - 0x80]
    r14 = v2885;

    // 0x141ce0568: imul rcx, r14
    rcx = v13293;

    // 0x141ce0573: movdqu xmm0, xmmword ptr [rcx + rbx]
    zmm0 = 0x0;

    // 0x141ce0578: mov r8, qword ptr [rbp - 8]
    r8 = v3495;

    // 0x141ce057c: mov rax, r8
    rax = v13311;

    // 0x141ce0594: mov r9, rdx
    r9 = v13291;

    // 0x141ce0597: add rcx, qword ptr [rbp - 0x48]
    rcx = v4668;

    // 0x141ce05a5: mov r11, qword ptr [rbp - 0x10]
    r11 = v2836;

    // 0x141ce05ba: mov rsi, rax
    rsi = v13360;

    // 0x141ce05cd: mov r10, qword ptr [rbp - 0x70]
    r10 = v4691;

    // 0x141ce05ec: add rsi, rdi
    rsi = v13400;

    // 0x141ce05ef: imul rcx, r14
    rcx = v13339;

    // 0x141ce05f9: imul rsi, r14
    rsi = v13423;

    // 0x141ce0633: add r10, rsi
    r10 = v13487;

    // 0x141ce064a: mov rax, r8
    rax = v13311;

    // 0x141ce066e: mov rsi, rbx
    rsi = v13560;

    // 0x141ce067c: mov rax, rbx
    rax = v13560;

    // 0x141ce06a7: mov rax, r11
    rax = v13636;

    // 0x141ce06ba: mov rcx, rbx
    rcx = v13560;

    // 0x141ce06d4: mov rcx, rbx
    rcx = v13560;

    // 0x141ce06db: or rax, rcx
    rax = v13717;

    // 0x141ce06de: mov rcx, rbx
    rcx = v13560;

    // 0x141ce06fd: or rax, rcx
    rax = v13751;

    // 0x141ce0700: mov rcx, r11
    rcx = v13636;

    // 0x141ce0717: or rax, rcx
    rax = v13785;

    // 0x141ce071a: mov rdx, rbx
    rdx = v13560;

    // 0x141ce0721: mov rcx, rdx
    rcx = v13808;

    // 0x141ce072f: or rcx, rax
    rcx = v13799;

    // 0x141ce073c: mov rsi, rcx
    rsi = v13835;

    // 0x141ce073f: mov r9, rcx
    r9 = v13835;

    // 0x141ce0742: xor rsi, rax
    rsi = v13842;

    // 0x141ce0749: mov rcx, rsi
    rcx = v13855;

    // 0x141ce0750: mov r15, rsi
    r15 = v13855;

    // 0x141ce0764: mov r8, r9
    r8 = v13846;

    // 0x141ce0767: mov r13, r9
    r13 = v13846;

    // 0x141ce076a: xor r8, rdi
    r8 = v13884;

    // 0x141ce0771: mov rcx, r8
    rcx = v13897;

    // 0x141ce0778: mov r9, r8
    r9 = v13897;

    // 0x141ce0790: imul r10, r14
    r10 = v13499;

    // 0x141ce0794: mov rax, rbx
    rax = v13560;

    // 0x141ce07df: mov rsi, r13
    rsi = v13888;

    // 0x141ce07e6: xor rsi, rax
    rsi = v14031;

    // 0x141ce07ed: mov rcx, rsi
    rcx = v14053;

    // 0x141ce07f4: mov rdi, rsi
    rdi = v14053;

    // 0x141ce0839: mov rsi, r13
    rsi = v13888;

    // 0x141ce083c: xor rsi, rax
    rsi = v14143;

    // 0x141ce0843: mov rcx, rsi
    rcx = v14154;

    // 0x141ce084a: mov rdi, rsi
    rdi = v14154;

    // 0x141ce0877: movdqu xmm1, xmmword ptr [r10 + rax]
    zmm1 = 0xd710b7cfa652504bcc44fab4f99b197f;

    // 0x141ce0891: mov rsi, r11
    rsi = v13636;

    // 0x141ce08bc: mov rcx, rbx
    rcx = v13560;

    // 0x141ce08ef: mov r13, rsi
    r13 = v14406;

    // 0x141ce08f2: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141ce08f7: pshufd xmm3, xmm1, 0xee
    zmm3 = 0xd710b7cfa652504bd710b7cfa652504b;

    // 0x141ce0901: mov rcx, r11
    rcx = v14419;

    // 0x141ce090d: mov rdi, rax
    rdi = v14430;

    // 0x141ce091a: mov rcx, rsi
    rcx = v14449;

    // 0x141ce091d: mov r8, rsi
    r8 = v14449;

    // 0x141ce092b: or r13, rcx
    r13 = v14466;

    // 0x141ce093c: mov rsi, r11
    rsi = v14419;

    // 0x141ce0943: mov rcx, rax
    rcx = v14430;

    // 0x141ce098e: mov r8, r11
    r8 = v14419;

    // 0x141ce0995: mov r10, rax
    r10 = v14430;

    // 0x141ce0a0f: mov rcx, rdx
    rcx = v14816;

    // 0x141ce0a12: mov rdi, rdx
    rdi = v14816;

    // 0x141ce0a4e: mov rcx, r11
    rcx = v14419;

    // 0x141ce0a51: mov rbx, r11
    rbx = v14419;

    // 0x141ce0a5f: mov rdx, r12
    rdx = v14784;

    // 0x141ce0a6c: mov rcx, rax
    rcx = v14430;

    // 0x141ce0a7a: mov rcx, r9
    rcx = v14795;

    // 0x141ce0ac8: mov rdi, rbx
    rdi = v14905;

    // 0x141ce0ad6: mov r14, r12
    r14 = v14784;

    // 0x141ce0add: mov rdi, rax
    rdi = v14430;

    // 0x141ce0aeb: mov r15, r9
    r15 = v14795;

    // 0x141ce0b4c: mov rcx, rdx
    rcx = v15281;

    // 0x141ce0b4f: mov rdi, rdx
    rdi = v15281;

    // 0x141ce0c35: mov rcx, rdx
    rcx = v15638;

    // 0x141ce0c38: mov rdi, rdx
    rdi = v15638;

    // 0x141ce0d0b: or r13, rcx
    r13 = v15955;

    // 0x141ce0d18: mov r8, r13
    r8 = v15962;

    // 0x141ce0d22: mov rcx, r8
    rcx = v15980;

    // 0x141ce0d29: mov rdx, r8
    rdx = v15980;

    // 0x141ce0d30: shr rdx, cl
    rdx = v15995;

    // 0x141ce0d3d: mov r11, r13
    r11 = v15962;

    // 0x141ce0d47: mov rcx, r11
    rcx = v16020;

    // 0x141ce0d4e: mov rdi, r11
    rdi = v16020;

    // 0x141ce0d69: mov r10, rdi
    r10 = v16067;

    // 0x141ce0d96: mov rsi, r13
    rsi = v15962;

    // 0x141ce0da8: mov rcx, rsi
    rcx = v16134;

    // 0x141ce0daf: mov r8, rsi
    r8 = v16134;

    // 0x141ce0df3: mov rsi, r13
    rsi = v15962;

    // 0x141ce0e05: mov rcx, rsi
    rcx = v16244;

    // 0x141ce0e0c: mov r8, rsi
    r8 = v16244;

    // 0x141ce0e4b: mov rcx, rbx
    rcx = v14905;

    // 0x141ce0e52: mov r15, rax
    r15 = v14430;

    // 0x141ce0e5b: mov rdi, rcx
    rdi = v16359;

    // 0x141ce0e69: mov rsi, rbx
    rsi = v14905;

    // 0x141ce0e6c: mov r13, rbx
    r13 = v14905;

    // 0x141ce0e73: mov rcx, r15
    rcx = v16350;

    // 0x141ce0eb0: mov r10, rbx
    r10 = v14905;

    // 0x141ce0eb7: mov r14, r15
    r14 = v16350;

    // 0x141ce0f03: mov rbx, r12
    rbx = v14784;

    // 0x141ce0ff0: mov rax, r12
    rax = v14784;

    // 0x141ce0ff7: mov r8, r9
    r8 = v14795;

    // 0x141ce1006: mov rdi, rdx
    rdi = v17075;

    // 0x141ce1023: mov rsi, r12
    rsi = v14784;

    // 0x141ce102a: mov rax, r9
    rax = v14795;

    // 0x141ce1072: mov r10, r12
    r10 = v14784;

    // 0x141ce1079: mov r14, r9
    r14 = v14795;

    // 0x141ce10ca: mov rax, r12
    rax = v14784;

    // 0x141ce10d1: mov r8, r9
    r8 = v14795;

    // 0x141ce10e3: mov rdi, rdx
    rdi = v17436;

    // 0x141ce10f9: mov rax, r13
    rax = v16397;

    // 0x141ce110b: mov rdx, r15
    rdx = v16350;

    // 0x141ce111c: mov rdx, r13
    rdx = v16397;

    // 0x141ce112e: mov rdx, r12
    rdx = v14784;

    // 0x141ce113b: mov r14, r15
    r14 = v16350;

    // 0x141ce113e: mov r11, r15
    r11 = v16350;

    // 0x141ce114c: mov rax, r9
    rax = v14795;

    // 0x141ce1196: mov rdi, r13
    rdi = v16397;

    // 0x141ce11a4: mov r15, r12
    r15 = v14784;

    // 0x141ce11ab: mov rdi, r11
    rdi = v17582;

    // 0x141ce11b9: mov r12, r9
    r12 = v14795;

    // 0x141ce1209: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13636;

    // 0x141ce121c: mov rax, r15
    rax = v17928;

    // 0x141ce123d: mov r13, rdi
    r13 = v17907;

    // 0x141ce12f8: mov rax, rdx
    rax = v18268;

    // 0x141ce12fb: mov r15, rdx
    r15 = v18268;

    // 0x141ce1319: mov rax, qword ptr [rbp - 0x20]
    rax = v16397;

    // 0x141ce1325: mov rdx, r11
    rdx = v17582;

    // 0x141ce1336: mov r11, rax
    r11 = v18308;

    // 0x141ce1417: mov rax, r9
    rax = v14795;

    // 0x141ce1428: mov rax, r9
    rax = v14795;

    // 0x141ce1436: mov r14, rbx
    r14 = v16650;

    // 0x141ce144a: mov r10, rax
    r10 = v18777;

    // 0x141ce1468: mov r10, r11
    r10 = v18354;

    // 0x141ce14b0: mov rdx, rax
    rdx = v18913;

    // 0x141ce14d2: mov r13, r11
    r13 = v18354;

    // 0x141ce1506: mov rdx, qword ptr [rbp - 0x40]
    rdx = v18326;

    // 0x141ce1524: mov r11, rdx
    r11 = v19059;

    // 0x141ce154c: mov rax, rdx
    rax = v19104;

    // 0x141ce15b3: mov r15, rcx
    r15 = v19286;

    // 0x141ce1605: mov rdx, r15
    rdx = v19293;

    // 0x141ce1618: mov r14, rdx
    r14 = v19440;

    // 0x141ce1622: mov rcx, r14
    rcx = v19458;

    // 0x141ce1629: mov r8, r14
    r8 = v19458;

    // 0x141ce163d: mov r15, rdx
    r15 = v19440;

    // 0x141ce164b: mov rcx, r15
    rcx = v19509;

    // 0x141ce1652: mov rbx, r15
    rbx = v19509;

    // 0x141ce16a2: mov rcx, rdx
    rcx = v19619;

    // 0x141ce16a9: mov r8, rdx
    r8 = v19619;

    // 0x141ce1785: mov rdx, rax
    rdx = v19983;

    // 0x141ce17b4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v14907;

    // 0x141ce17c0: mov r8, rsi
    r8 = v20061;

    // 0x141ce17c3: mov r9, qword ptr [rbp - 0x100]
    r9 = v14945;

    // 0x141ce17ea: mov rsi, r9
    rsi = v20073;

    // 0x141ce17fa: mov rdi, rsi
    rdi = v20152;

    // 0x141ce184e: mov r9, qword ptr [rbp - 0x48]
    r9 = v13636;

    // 0x141ce1863: mov rdi, rcx
    rdi = v20311;

    // 0x141ce188f: mov rsi, r9
    rsi = v20290;

    // 0x141ce1892: mov r12, r9
    r12 = v20290;

    // 0x141ce18da: mov r14, r9
    r14 = v20290;

    // 0x141ce1923: mov rsi, qword ptr [rbp - 0x310]
    rsi = v17505;

    // 0x141ce192a: mov rax, qword ptr [rbp - 0x1b0]
    rax = v17478;

    // 0x141ce1939: mov rdx, rcx
    rdx = v20644;

    // 0x141ce1951: mov rax, rsi
    rax = v20632;

    // 0x141ce195a: mov rsi, rax
    rsi = v20694;

    // 0x141ce1971: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v17544;

    // 0x141ce197d: mov r8, rsi
    r8 = v20737;

    // 0x141ce1980: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v17584;

    // 0x141ce19a7: mov rsi, r9
    rsi = v20749;

    // 0x141ce19b7: mov rdi, rsi
    rdi = v20828;

    // 0x141ce1a01: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v16650;

    // 0x141ce1a08: mov rax, rcx
    rax = v20955;

    // 0x141ce1a0f: mov r9, qword ptr [rbp - 0x308]
    r9 = v14795;

    // 0x141ce1a16: mov r8, r9
    r8 = v20966;

    // 0x141ce1a23: mov rax, rdi
    rax = v20985;

    // 0x141ce1a2d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16397;

    // 0x141ce1a31: mov rax, rdx
    rax = v21003;

    // 0x141ce1a3f: mov rax, r11
    rax = v19102;

    // 0x141ce1a54: mov rax, rdx
    rax = v21003;

    // 0x141ce1a57: mov rbx, rdx
    rbx = v21003;

    // 0x141ce1a65: mov r10, rcx
    r10 = v20955;

    // 0x141ce1a68: mov rdx, rcx
    rdx = v20955;

    // 0x141ce1a6f: mov rax, r11
    rax = v19102;

    // 0x141ce1a76: mov rsi, r9
    rsi = v20966;

    // 0x141ce1a79: mov rcx, r9
    rcx = v20966;

    // 0x141ce1b38: mov r8, r12
    r8 = v20388;

    // 0x141ce1b55: mov rsi, rdi
    rsi = v21442;

    // 0x141ce1b58: mov r14, rdi
    r14 = v21442;

    // 0x141ce1b7f: mov rax, r8
    rax = v21410;

    // 0x141ce1c2c: movabs r9, 0x3fffffffffff
    r9 = 0x3fffffffffff;

    // 0x141ce1c3c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v21027;

    // 0x141ce1c45: mov rax, qword ptr [rbp - 0xa0]
    rax = v21007;

    // 0x141ce1c51: mov rsi, rdi
    rsi = v21795;

    // 0x141ce1c54: mov r8, rdi
    r8 = v21795;

    // 0x141ce1c98: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v21064;

    // 0x141ce1cb8: movabs r15, 0x7ffffffffffff
    r15 = 0x7ffffffffffff;

    // 0x141ce1cfb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21244;

    // 0x141ce1d03: mov rdx, rcx
    rdx = v22055;

    // 0x141ce1d06: mov r11, qword ptr [rbp - 0x48]
    r11 = v13636;

    // 0x141ce1d2d: mov r8, r13
    r8 = v21948;

    // 0x141ce1d3d: mov rax, rdi
    rax = v22079;

    // 0x141ce1df8: movabs r12, 0x3fffffffffffffff
    r12 = 0x3fffffffffffffff;

    // 0x141ce1e12: mov rdx, r8
    rdx = v22454;

    // 0x141ce1e1c: mov rcx, rdx
    rcx = v22472;

    // 0x141ce1e23: mov r11, rdx
    r11 = v22472;

    // 0x141ce1e37: mov rsi, r8
    rsi = v22454;

    // 0x141ce1e3a: mov rbx, r8
    rbx = v22454;

    // 0x141ce1e44: mov r8, rcx
    r8 = v22501;

    // 0x141ce1e47: mov rcx, rsi
    rcx = v22514;

    // 0x141ce1e4e: mov rdi, rsi
    rdi = v22514;

    // 0x141ce1ea0: mov rsi, rbx
    rsi = v22505;

    // 0x141ce1ea3: mov r8, rbx
    r8 = v22505;

    // 0x141ce1eb4: mov rcx, rsi
    rcx = v22650;

    // 0x141ce1ebb: mov rdi, rsi
    rdi = v22650;

    // 0x141ce1ec2: shr rdi, cl
    rdi = v22665;

    // 0x141ce1ef8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v19440;

    // 0x141ce1f09: mov rcx, rsi
    rcx = v22751;

    // 0x141ce1f10: mov rdi, rsi
    rdi = v22751;

    // 0x141ce1f4a: mov rsi, r8
    rsi = v22630;

    // 0x141ce1f5c: mov rcx, rsi
    rcx = v22841;

    // 0x141ce1f63: mov rdi, rsi
    rdi = v22841;

    // 0x141ce1fac: or rax, qword ptr [rbp - 0x88]
    rax = v22956;

    // 0x141ce1fb3: imul rax, qword ptr [rbp - 0x1c8]
    rax = v13539;

    // 0x141ce1fbb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13509;

    // 0x141ce1fd9: imul rcx, qword ptr [rbp - 0x80]
    rcx = v22994;

    // 0x141ce201e: mov rax, qword ptr [rbp - 0x160]
    rax = v14370;

    // 0x141ce2028: mov rcx, qword ptr [rbp - 0x148]
    rcx = v14329;

    // 0x141ce2038: mov rax, qword ptr [rbp - 0x150]
    rax = v13674;

    // 0x141ce204b: mov rax, qword ptr [rbp - 0xb8]
    rax = v13808;

    // 0x141ce205e: mov rax, qword ptr [rbp - 0x130]
    rax = v14257;

    // 0x141ce2069: or rcx, rax
    rcx = v23158;

    // 0x141ce206c: mov rax, qword ptr [rbp - 0x168]
    rax = v13584;

    // 0x141ce2084: or rcx, rax
    rcx = v23174;

    // 0x141ce2087: mov r13, qword ptr [rbp - 0x140]
    r13 = v13560;

    // 0x141ce2092: or r13, rcx
    r13 = v23190;

    // 0x141ce2095: mov rax, qword ptr [rbp - 0x2a0]
    rax = v13733;

    // 0x141ce20a7: mov rsi, r10
    rsi = v22139;

    // 0x141ce20ad: or r13, rax
    r13 = v23226;

    // 0x141ce20ba: mov rax, r13
    rax = v23242;

    // 0x141ce20bd: xor rax, rcx
    rax = v23249;

    // 0x141ce20c8: mov rcx, rax
    rcx = v23260;

    // 0x141ce20e7: mov r11, r13
    r11 = v23242;

    // 0x141ce20ea: xor r11, rax
    r11 = v23309;

    // 0x141ce20f8: mov rcx, r11
    rcx = v23320;

    // 0x141ce2103: shr r11, cl
    r11 = 0x6710f29;

    // 0x141ce2110: mov r14, r13
    r14 = v23242;

    // 0x141ce2113: xor r14, rax
    r14 = v23358;

    // 0x141ce2121: mov rcx, r14
    rcx = v23369;

    // 0x141ce212c: shr r14, cl
    r14 = 0x8aedbc;

    // 0x141ce2139: xor r13, rax
    r13 = v23407;

    // 0x141ce213c: imul r13, rax
    r13 = 0x84b2c428fa5298c9;

    // 0x141ce2140: mov rcx, r13
    rcx = v23416;

    // 0x141ce2147: mov rax, r13
    rax = v23416;

    // 0x141ce2158: mov rax, qword ptr [rbp - 0x138]
    rax = v13954;

    // 0x141ce2168: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14275;

    // 0x141ce2176: mov rcx, qword ptr [rbp - 0x270]
    rcx = v20644;

    // 0x141ce2181: or rax, rcx
    rax = v23498;

    // 0x141ce2184: mov rcx, qword ptr [rbp - 0x100]
    rcx = v20767;

    // 0x141ce218f: movabs rdi, 0x7ffffffff
    rdi = 0x7ffffffff;

    // 0x141ce219f: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v20919;

    // 0x141ce21aa: movabs r8, 0x3fffffffff
    r8 = 0x3fffffffff;

    // 0x141ce21ba: mov rcx, qword ptr [rbp - 0x278]
    rcx = v19983;

    // 0x141ce21cb: mov rcx, qword ptr [rbp - 0x128]
    rcx = v20091;

    // 0x141ce21d6: movabs rdx, 0x7ffffffffff
    rdx = 0x7ffffffffff;

    // 0x141ce21e6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v20243;

    // 0x141ce21f7: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x141ce2229: mov rcx, qword ptr [rbp - 0x178]
    rcx = v14449;

    // 0x141ce223a: mov rcx, qword ptr [rbp - 0x230]
    rcx = v14582;

    // 0x141ce2255: mov rcx, qword ptr [rbp - 0x228]
    rcx = v14748;

    // 0x141ce2263: mov rbx, r12
    rbx = v22445;

    // 0x141ce2266: or rax, rcx
    rax = v23739;

    // 0x141ce2273: mov rsi, rax
    rsi = v23748;

    // 0x141ce2284: mov rcx, rsi
    rcx = v23766;

    // 0x141ce22a3: mov rsi, rax
    rsi = v23748;

    // 0x141ce22b4: mov rcx, rsi
    rcx = v23826;

    // 0x141ce22d3: mov rsi, rax
    rsi = v23748;

    // 0x141ce22e4: mov rcx, rsi
    rcx = v23886;

    // 0x141ce2306: imul rax, rcx
    rax = 0xda4f122b385366c9;

    // 0x141ce230a: mov rcx, rax
    rcx = v23944;

    // 0x141ce2311: mov rsi, rax
    rsi = v23944;

    // 0x141ce2318: shr rsi, cl
    rsi = 0x6d278;

    // 0x141ce2322: mov rcx, qword ptr [rbp - 0x478]
    rcx = v21176;

    // 0x1404209d2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1404209d7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t2;
    *(uint8_t*)0x7fff001fee4e = t3;
    *(uint8_t*)0x7fff001fee4d = t4;
    *(uint8_t*)0x7fff001fee4c = t5;
    *(uint8_t*)0x7fff001fee4b = t6;
    *(uint8_t*)0x7fff001fee4a = t7;
    *(uint8_t*)0x7fff001fee49 = t8;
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
    *(uint8_t*)0x7fff001fee77 = t9;
    *(uint8_t*)0x7fff001fee76 = t10;
    *(uint8_t*)0x7fff001fee75 = t11;
    *(uint8_t*)0x7fff001fee74 = t12;
    *(uint8_t*)0x7fff001fee73 = t13;
    *(uint8_t*)0x7fff001fee72 = t14;
    *(uint8_t*)0x7fff001fee71 = t15;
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
    *(uint8_t*)0x7fff001fee97 = t16;
    *(uint8_t*)0x7fff001fee96 = t17;
    *(uint8_t*)0x7fff001fee95 = t18;
    *(uint8_t*)0x7fff001fee94 = t19;
    *(uint8_t*)0x7fff001fee93 = t20;
    *(uint8_t*)0x7fff001fee92 = t21;
    *(uint8_t*)0x7fff001fee91 = t22;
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
    *(uint8_t*)0x7fff001feecf = t23;
    *(uint8_t*)0x7fff001feece = t24;
    *(uint8_t*)0x7fff001feecd = t25;
    *(uint8_t*)0x7fff001feecc = t26;
    *(uint8_t*)0x7fff001feecb = t27;
    *(uint8_t*)0x7fff001feeca = t28;
    *(uint8_t*)0x7fff001feec9 = t29;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t30;
    *(uint8_t*)0x7fff001fee26 = t31;
    *(uint8_t*)0x7fff001fee25 = t32;
    *(uint8_t*)0x7fff001fee24 = t33;
    *(uint8_t*)0x7fff001fee23 = t34;
    *(uint8_t*)0x7fff001fee22 = t35;
    *(uint8_t*)0x7fff001fee21 = t36;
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
    *(uint8_t*)0x7fff001fef2f = t37;
    *(uint8_t*)0x7fff001fef2e = t38;
    *(uint8_t*)0x7fff001fef2d = t39;
    *(uint8_t*)0x7fff001fef2c = t40;
    *(uint8_t*)0x7fff001fef2b = t41;
    *(uint8_t*)0x7fff001fef2a = t42;
    *(uint8_t*)0x7fff001fef29 = t43;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t44;
    *(uint8_t*)0x7fff001fef3e = t45;
    *(uint8_t*)0x7fff001fef3d = t46;
    *(uint8_t*)0x7fff001fef3c = t47;
    *(uint8_t*)0x7fff001fef3b = t48;
    *(uint8_t*)0x7fff001fef3a = t49;
    *(uint8_t*)0x7fff001fef39 = t50;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t51;
    *(uint8_t*)0x7fff001fef46 = t52;
    *(uint8_t*)0x7fff001fef45 = t53;
    *(uint8_t*)0x7fff001fef44 = t54;
    *(uint8_t*)0x7fff001fef43 = t55;
    *(uint8_t*)0x7fff001fef42 = t56;
    *(uint8_t*)0x7fff001fef41 = t57;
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
    *(uint8_t*)0x7fff001fef67 = t58;
    *(uint8_t*)0x7fff001fef66 = t59;
    *(uint8_t*)0x7fff001fef65 = t60;
    *(uint8_t*)0x7fff001fef64 = t61;
    *(uint8_t*)0x7fff001fef63 = t62;
    *(uint8_t*)0x7fff001fef62 = t63;
    *(uint8_t*)0x7fff001fef61 = t64;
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
    *(uint8_t*)0x7fff001fef97 = t65;
    *(uint8_t*)0x7fff001fef96 = t66;
    *(uint8_t*)0x7fff001fef95 = t67;
    *(uint8_t*)0x7fff001fef94 = t68;
    *(uint8_t*)0x7fff001fef93 = t69;
    *(uint8_t*)0x7fff001fef92 = t70;
    *(uint8_t*)0x7fff001fef91 = t71;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t72;
    *(uint8_t*)0x7fff001fef9e = t73;
    *(uint8_t*)0x7fff001fef9d = t74;
    *(uint8_t*)0x7fff001fef9c = t75;
    *(uint8_t*)0x7fff001fef9b = t76;
    *(uint8_t*)0x7fff001fef9a = t77;
    *(uint8_t*)0x7fff001fef99 = t78;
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
    *(uint8_t*)0x7fff001fefb7 = t79;
    *(uint8_t*)0x7fff001fefb6 = t80;
    *(uint8_t*)0x7fff001fefb5 = t81;
    *(uint8_t*)0x7fff001fefb4 = t82;
    *(uint8_t*)0x7fff001fefb3 = t83;
    *(uint8_t*)0x7fff001fefb2 = t84;
    *(uint8_t*)0x7fff001fefb1 = t85;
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

    // 0x1404209e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424cb3b0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc1;
    *(uint8_t*)0x7fff001fee46 = 0xc0;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0x9;
    *(uint8_t*)0x7fff001fee42 = 0xc;
    *(uint8_t*)0x7fff001fee41 = 0x44;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424cb3c1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc6;
    *(uint8_t*)0x7fff001fefde = 0x13;
    *(uint8_t*)0x7fff001fefdd = 0x80;
    *(uint8_t*)0x7fff001fefdc = 0x6;
    *(uint8_t*)0x7fff001fefdb = 0xd9;
    *(uint8_t*)0x7fff001fefda = 0xd6;
    *(uint8_t*)0x7fff001fefd9 = 0xf3;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cde7fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t58;
    *(uint8_t*)0x7fff001fee36 = t59;
    *(uint8_t*)0x7fff001fee35 = t60;
    *(uint8_t*)0x7fff001fee34 = t61;
    *(uint8_t*)0x7fff001fee33 = t62;
    *(uint8_t*)0x7fff001fee32 = t63;
    *(uint8_t*)0x7fff001fee31 = t64;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cde80e: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0xc1;
    *(uint8_t*)0x7fff001fea2e = 0xc0;
    *(uint8_t*)0x7fff001fea2d = 0xc5;
    *(uint8_t*)0x7fff001fea2c = 0x28;
    *(uint8_t*)0x7fff001fea2b = 0x9;
    *(uint8_t*)0x7fff001fea2a = 0xc;
    *(uint8_t*)0x7fff001fea29 = 0x44;
    *(uint64_t*)0x7fff001fea28 = v2794;

    // 0x141cde832: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = t86;
    *(uint8_t*)0x7fff001feaf6 = t87;
    *(uint8_t*)0x7fff001feaf5 = t88;
    *(uint8_t*)0x7fff001feaf4 = t89;
    *(uint8_t*)0x7fff001feaf3 = t90;
    *(uint8_t*)0x7fff001feaf2 = t91;
    *(uint8_t*)0x7fff001feaf1 = t92;
    *(uint64_t*)0x7fff001feaf0 = v2807;

    // 0x141cde84c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcbed360cdb559a3;

    // 0x141cde852: mov qword ptr [rbp - 0x400], rdx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v2855;

    // 0x141cde865: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcbed360cdb559a4;

    // 0x141cde86e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2885;

    // 0x141cde89f: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = t93;
    *(uint8_t*)0x7fff001feafe = t94;
    *(uint8_t*)0x7fff001feafd = t95;
    *(uint8_t*)0x7fff001feafc = t96;
    *(uint8_t*)0x7fff001feafb = t97;
    *(uint8_t*)0x7fff001feafa = t98;
    *(uint8_t*)0x7fff001feaf9 = t99;
    *(uint64_t*)0x7fff001feaf8 = v2941;

    // 0x141cde8b0: mov qword ptr [rbp - 0x628], r8
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x7f;
    *(uint8_t*)0x7fff001fe80c = 0xff;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x1f;
    *(uint8_t*)0x7fff001fe809 = 0xee;
    *(uint64_t*)0x7fff001fe808 = v2792;

    // 0x141cde8bb: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x60;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x4;
    *(uint64_t*)0x7fff001feae8 = v2985;

    // 0x141cde8ca: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = t100;
    *(uint8_t*)0x7fff001febce = t101;
    *(uint8_t*)0x7fff001febcd = t102;
    *(uint8_t*)0x7fff001febcc = t103;
    *(uint8_t*)0x7fff001febcb = t104;
    *(uint8_t*)0x7fff001febca = t105;
    *(uint8_t*)0x7fff001febc9 = t106;
    *(uint64_t*)0x7fff001febc8 = v3002;

    // 0x141cde8d8: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t107;
    *(uint8_t*)0x7fff001fec1e = t108;
    *(uint8_t*)0x7fff001fec1d = t109;
    *(uint8_t*)0x7fff001fec1c = t110;
    *(uint8_t*)0x7fff001fec1b = t111;
    *(uint8_t*)0x7fff001fec1a = t112;
    *(uint8_t*)0x7fff001fec19 = t113;
    *(uint64_t*)0x7fff001fec18 = v3015;

    // 0x141cde8e6: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3028;

    // 0x141cde8f4: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3041;

    // 0x141cde902: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3054;

    // 0x141cde910: mov qword ptr [rbp - 0x5a0], rdx
    *(uint8_t*)0x7fff001fe897 = t114;
    *(uint8_t*)0x7fff001fe896 = t115;
    *(uint8_t*)0x7fff001fe895 = t116;
    *(uint8_t*)0x7fff001fe894 = t117;
    *(uint8_t*)0x7fff001fe893 = t118;
    *(uint8_t*)0x7fff001fe892 = t119;
    *(uint8_t*)0x7fff001fe891 = t120;
    *(uint64_t*)0x7fff001fe890 = v3067;

    // 0x141cde91e: mov qword ptr [rbp - 0x598], rsi
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v3080;

    // 0x141cde92c: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = t121;
    *(uint8_t*)0x7fff001feae6 = t122;
    *(uint8_t*)0x7fff001feae5 = t123;
    *(uint8_t*)0x7fff001feae4 = t124;
    *(uint8_t*)0x7fff001feae3 = t125;
    *(uint8_t*)0x7fff001feae2 = t126;
    *(uint8_t*)0x7fff001feae1 = t127;
    *(uint64_t*)0x7fff001feae0 = v3093;

    // 0x141cde93a: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t128;
    *(uint8_t*)0x7fff001fec16 = t129;
    *(uint8_t*)0x7fff001fec15 = t130;
    *(uint8_t*)0x7fff001fec14 = t131;
    *(uint8_t*)0x7fff001fec13 = t132;
    *(uint8_t*)0x7fff001fec12 = t133;
    *(uint8_t*)0x7fff001fec11 = t134;
    *(uint64_t*)0x7fff001fec10 = v3106;

    // 0x141cde948: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t135;
    *(uint8_t*)0x7fff001feade = t136;
    *(uint8_t*)0x7fff001feadd = t137;
    *(uint8_t*)0x7fff001feadc = t138;
    *(uint8_t*)0x7fff001feadb = t139;
    *(uint8_t*)0x7fff001feada = t140;
    *(uint8_t*)0x7fff001fead9 = t141;
    *(uint64_t*)0x7fff001fead8 = v3119;

    // 0x141cde956: mov qword ptr [rbp - 0x5b0], rdx
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v3132;

    // 0x141cde964: mov qword ptr [rbp - 0x5f8], rdx
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v3145;

    // 0x141cde972: mov qword ptr [rbp - 0x5f0], rdx
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v3158;

    // 0x141cde980: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = t142;
    *(uint8_t*)0x7fff001fead6 = t143;
    *(uint8_t*)0x7fff001fead5 = t144;
    *(uint8_t*)0x7fff001fead4 = t145;
    *(uint8_t*)0x7fff001fead3 = t146;
    *(uint8_t*)0x7fff001fead2 = t147;
    *(uint8_t*)0x7fff001fead1 = t148;
    *(uint64_t*)0x7fff001fead0 = v3171;

    // 0x141cde98e: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3184;

    // 0x141cde99c: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3197;

    // 0x141cde9be: mov qword ptr [rbp - 0x590], rcx
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v3231;

    // 0x141cde9fa: mov qword ptr [rbp - 0x588], rbx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v3297;

    // 0x141cdea44: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3210;

    // 0x141cdea7d: mov qword ptr [rbp - 0x328], r9
    *(uint8_t*)0x7fff001feb0f = 0x10;
    *(uint8_t*)0x7fff001feb0e = 0xbd;
    *(uint8_t*)0x7fff001feb0d = 0x7b;
    *(uint8_t*)0x7fff001feb0c = 0xe6;
    *(uint8_t*)0x7fff001feb0b = 0xdd;
    *(uint8_t*)0x7fff001feb0a = 0x79;
    *(uint8_t*)0x7fff001feb09 = 0x4c;
    *(uint64_t*)0x7fff001feb08 = v3322;

    // 0x141cdeaa8: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0xff;
    *(uint8_t*)0x7fff001fee2e = 0xff;
    *(uint8_t*)0x7fff001fee2d = 0xff;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0xff;
    *(uint8_t*)0x7fff001fee2a = 0xff;
    *(uint8_t*)0x7fff001fee29 = 0xfa;
    *(uint64_t*)0x7fff001fee28 = v3495;

    // 0x141cdeaf1: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3297;

    // 0x141cdeb09: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdeb1e: mov qword ptr [rbp - 0x320], rbx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3625;

    // 0x141cdebc8: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3745;

    // 0x141cdebf4: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = 0x83;
    *(uint8_t*)0x7fff001feb1e = 0x5f;
    *(uint8_t*)0x7fff001feb1d = 0x5;
    *(uint8_t*)0x7fff001feb1c = 0x63;
    *(uint8_t*)0x7fff001feb1b = 0x2a;
    *(uint8_t*)0x7fff001feb1a = 0x8d;
    *(uint8_t*)0x7fff001feb19 = 0xdc;
    *(uint64_t*)0x7fff001feb18 = v3790;

    // 0x141cdec28: mov qword ptr [rbp - 0x570], rdx
    *(uint8_t*)0x7fff001fe8c7 = 0x3f;
    *(uint8_t*)0x7fff001fe8c6 = 0x32;
    *(uint8_t*)0x7fff001fe8c5 = 0x3f;
    *(uint8_t*)0x7fff001fe8c4 = 0xf6;
    *(uint8_t*)0x7fff001fe8c3 = 0x5f;
    *(uint8_t*)0x7fff001fe8c2 = 0x1e;
    *(uint8_t*)0x7fff001fe8c1 = 0x33;
    *(uint64_t*)0x7fff001fe8c0 = v3933;

    // 0x141cdec70: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa14ebf60397c04b8;

    // 0x141cdec7d: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v4042;

    // 0x141cdec8a: mov qword ptr [rbp - 0x578], r8
    *(uint8_t*)0x7fff001fe8bf = 0x11;
    *(uint8_t*)0x7fff001fe8be = 0xf4;
    *(uint8_t*)0x7fff001fe8bd = 0x48;
    *(uint8_t*)0x7fff001fe8bc = 0xaa;
    *(uint8_t*)0x7fff001fe8bb = 0x54;
    *(uint8_t*)0x7fff001fe8ba = 0x93;
    *(uint8_t*)0x7fff001fe8b9 = 0x9f;
    *(uint64_t*)0x7fff001fe8b8 = v3925;

    // 0x141cdeca4: mov qword ptr [rbp - 0x300], r15
    *(uint8_t*)0x7fff001feb37 = 0xff;
    *(uint8_t*)0x7fff001feb36 = 0xff;
    *(uint8_t*)0x7fff001feb35 = 0xff;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0xff;
    *(uint8_t*)0x7fff001feb32 = 0xff;
    *(uint8_t*)0x7fff001feb31 = 0xfa;
    *(uint64_t*)0x7fff001feb30 = v2921;

    // 0x141cdecc2: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0xee;
    *(uint8_t*)0x7fff001feb06 = 0xc;
    *(uint8_t*)0x7fff001feb05 = 0x37;
    *(uint8_t*)0x7fff001feb04 = 0x54;
    *(uint8_t*)0x7fff001feb03 = 0xab;
    *(uint8_t*)0x7fff001feb02 = 0x8c;
    *(uint8_t*)0x7fff001feb01 = 0x50;
    *(uint64_t*)0x7fff001feb00 = v4119;

    // 0x141cded4e: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4194;

    // 0x141cdeddd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc796547f8ab4c81f;

    // 0x141cdedea: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4455;

    // 0x141cdedf4: mov qword ptr [rbp - 0x2f8], r11
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v4473;

    // 0x141cdee0c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v2809;

    // 0x141cdee2b: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v4556;

    // 0x141cdee4c: mov qword ptr [rbp - 0x200], rbx
    *(uint64_t*)0x7fff001fec30 = v4573;

    // 0x141cdee63: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4611;

    // 0x141cdee81: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4640;

    // 0x141cdee98: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4668;

    // 0x141cdeeb3: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0xc6;
    *(uint8_t*)0x7fff001fee26 = 0x13;
    *(uint8_t*)0x7fff001fee25 = 0x80;
    *(uint8_t*)0x7fff001fee24 = 0x6;
    *(uint8_t*)0x7fff001fee23 = 0xd9;
    *(uint8_t*)0x7fff001fee22 = 0xd6;
    *(uint8_t*)0x7fff001fee21 = 0xf3;
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x141cdeebd: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4691;

    // 0x141cdef1d: mov qword ptr [rbp - 0x638], rsi
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v4816;

    // 0x141cdef2e: mov qword ptr [rbp - 0x658], rcx
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v4838;

    // 0x141cdef4d: mov qword ptr [rbp - 0x620], rcx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v4883;

    // 0x141cdef5f: mov qword ptr [rbp - 0x618], rdi
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v4910;

    // 0x141cdef89: mov qword ptr [rbp - 0x640], rcx
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint64_t*)0x7fff001fe7f0 = v4971;

    // 0x141cdeffd: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0xff;
    *(uint8_t*)0x7fff001febd6 = 0xff;
    *(uint8_t*)0x7fff001febd5 = 0xff;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint64_t*)0x7fff001febd0 = v5099;

    // 0x141cdf042: mov qword ptr [rbp - 0x650], rcx
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v5186;

    // 0x141cdf04c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4960;

    // 0x141cdf057: mov qword ptr [rbp - 0x600], rcx
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v5217;

    // 0x141cdf066: mov qword ptr [rbp - 0x648], r8
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v5237;

    // 0x141cdf07a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf080: mov byte ptr [rbp - 0x2e0], bl
    *(uint8_t*)0x7fff001feb50 = 0x1;

    // 0x141cdf090: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5059;

    // 0x141cdf0bc: mov qword ptr [rbp - 0x560], r10
    *(uint8_t*)0x7fff001fe8d7 = 0xfb;
    *(uint8_t*)0x7fff001fe8d6 = 0xb0;
    *(uint8_t*)0x7fff001fe8d5 = 0xd6;
    *(uint8_t*)0x7fff001fe8d4 = 0x70;
    *(uint8_t*)0x7fff001fe8d3 = 0xf0;
    *(uint8_t*)0x7fff001fe8d2 = 0x8c;
    *(uint8_t*)0x7fff001fe8d1 = 0x99;
    *(uint64_t*)0x7fff001fe8d0 = v5125;

    // 0x141cdf0cd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf0d4: mov byte ptr [rbp - 0xe4], r8b
    *(uint8_t*)0x7fff001fed4c = 0x1;

    // 0x141cdf114: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf121: mov byte ptr [rbp - 0x2d8], r10b
    *(uint8_t*)0x7fff001feb58 = 0x1;

    // 0x141cdf128: mov qword ptr [rbp - 0x3f8], r9
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v4836;

    // 0x141cdf136: mov qword ptr [rbp - 0x630], rdx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v5463;

    // 0x141cdf144: mov qword ptr [rbp - 0x608], rax
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v5483;

    // 0x141cdf1b7: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf1bd: cmp dil, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141cdf1fc: test dl, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141cdf204: cmp al, sil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141cdf20c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf27a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf280: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf2b9: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf2cb: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf2d5: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf33b: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v6265;

    // 0x141cdf349: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v6285;

    // 0x141cdf361: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v6327;

    // 0x141cdf376: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v6356;

    // 0x141cdf384: cmp sil, cl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141cdf38a: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf3c1: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v6477;

    // 0x141cdf3d6: mov qword ptr [rbp - 0x228], r8
    *(uint64_t*)0x7fff001fec08 = v6506;

    // 0x141cdf3e6: test dl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141cdf3ee: cmp al, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141cdf3f6: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf450: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6701;

    // 0x141cdf45e: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v6721;

    // 0x141cdf479: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint64_t*)0x7fff001febe8 = v6765;

    // 0x141cdf48e: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v6794;

    // 0x141cdf49c: cmp sil, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141cdf4a2: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf4d9: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6915;

    // 0x141cdf4ee: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint64_t*)0x7fff001febd8 = v6944;

    // 0x141cdf4fe: test dl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141cdf506: cmp al, sil
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141cdf50e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf59e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7cd037b4c19105c5;

    // 0x141cdf5a4: mov byte ptr [rbp - 0x2d0], bl
    *(uint8_t*)0x7fff001feb60 = 0x0;

    // 0x141cdf5b4: mov qword ptr [rbp - 0x540], r15
    *(uint8_t*)0x7fff001fe8f7 = 0x71;
    *(uint8_t*)0x7fff001fe8f6 = 0xca;
    *(uint8_t*)0x7fff001fe8f5 = 0xd0;
    *(uint8_t*)0x7fff001fe8f4 = 0x54;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v7079;

    // 0x141cdf5e7: mov qword ptr [rbp - 0x548], r9
    *(uint8_t*)0x7fff001fe8ef = 0x9e;
    *(uint8_t*)0x7fff001fe8ee = 0x7a;
    *(uint8_t*)0x7fff001fe8ed = 0x2b;
    *(uint8_t*)0x7fff001fe8ec = 0xf8;
    *(uint8_t*)0x7fff001fe8eb = 0x8b;
    *(uint8_t*)0x7fff001fe8ea = 0xc6;
    *(uint8_t*)0x7fff001fe8e9 = 0xf8;
    *(uint64_t*)0x7fff001fe8e8 = v7184;

    // 0x141cdf5f8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4aff9a44e1a2e05e;

    // 0x141cdf637: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58f301f29b336794;

    // 0x141cdf63f: mov byte ptr [rbp - 0x2c8], cl
    *(uint8_t*)0x7fff001feb68 = 0x0;

    // 0x141cdf656: mov qword ptr [rbp - 0x610], rax
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v7406;

    // 0x141cdf68c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf695: cmp cl, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141cdf6c1: cmp al, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141cdf6cb: test sil, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141cdf6d9: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf716: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0xd054d2;

    // 0x141cdf734: mov qword ptr [rbp - 0x5e8], rax
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v7803;

    // 0x141cdf75b: mov dword ptr [rbp - 0x140], esi
    *(uint32_t*)0x7fff001fecf0 = 0x1a0a9a;

    // 0x141cdf767: test bl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141cdf76d: cmp dil, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141cdf79e: mov dword ptr [rbp - 0x150], r8d
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x141cdf7b3: mov dword ptr [rbp - 0x148], r10d
    *(uint32_t*)0x7fff001fece8 = 0x34153;

    // 0x141cdf7c1: test sil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141cdf7d3: cmp cl, al
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141cdf7d8: test dil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141cdf828: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8181;

    // 0x141cdf836: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v8208;

    // 0x141cdf846: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v7859;

    // 0x141cdf851: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v8254;

    // 0x141cdf867: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v7710;

    // 0x141cdf872: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v8303;

    // 0x141cdf880: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf885: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf8b7: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v8417;

    // 0x141cdf8c9: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v8444;

    // 0x141cdf8d7: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf8e9: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf8ee: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf961: mov dword ptr [rbp - 0x390], ebx
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint8_t*)0x7fff001feaa0 = 0x6;
    *(uint32_t*)0x7fff001feaa0 = 0x6;

    // 0x141cdf967: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf96c: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf982: mov dword ptr [rbp - 0x38c], r8d
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x7f;
    *(uint32_t*)0x7fff001feaa4 = 0x7f;

    // 0x141cdf9a9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf9bb: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf9c0: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdf9d6: mov dword ptr [rbp - 0x388], eax
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint8_t*)0x7fff001feaa8 = 0x2f;
    *(uint32_t*)0x7fff001feaa8 = 0x2f;

    // 0x141cdfa34: mov dword ptr [rbp - 0x130], esi
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141cdfa40: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfa45: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfa80: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfa8a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfa94: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfb04: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfb0b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfb47: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfb4c: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfb58: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfbc3: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfbc9: test sil, sil
    *(bytes<0>*)<sym> = 0x6;

    // 0x141cdfc09: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfc10: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfc1b: test al, al
    *(bytes<0>*)<sym> = 0x5;

    // 0x141cdfc86: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v9964;

    // 0x141cdfca3: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10015;

    // 0x141cdfcbe: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfcc6: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfcfe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10154;

    // 0x141cdfd10: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v10181;

    // 0x141cdfd17: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfd25: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfd2f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfd6f: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x2d;
    *(uint8_t*)0x7fff001fec9e = 0xee;
    *(uint8_t*)0x7fff001fec9d = 0x45;
    *(uint8_t*)0x7fff001fec9c = 0x98;
    *(uint8_t*)0x7fff001fec9b = 0xfe;
    *(uint8_t*)0x7fff001fec9a = 0xf5;
    *(uint8_t*)0x7fff001fec99 = 0x37;
    *(uint64_t*)0x7fff001fec98 = v10315;

    // 0x141cdfdc1: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x80;
    *(uint8_t*)0x7fff001feca6 = 0xf5;
    *(uint8_t*)0x7fff001feca5 = 0x29;
    *(uint8_t*)0x7fff001feca4 = 0x35;
    *(uint8_t*)0x7fff001feca3 = 0x87;
    *(uint8_t*)0x7fff001feca2 = 0x76;
    *(uint8_t*)0x7fff001feca1 = 0x3a;
    *(uint64_t*)0x7fff001feca0 = v10431;

    // 0x141cdfdd5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x15949c32801d040;

    // 0x141cdfddb: mov byte ptr [rbp - 0x2c0], al
    *(uint8_t*)0x7fff001feb70 = 0x0;

    // 0x141cdfdf5: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfe00: cmp dl, cl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141cdfe35: test dl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141cdfe3d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141cdfe45: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfe97: test al, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141cdfe9c: cmp cl, r10b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141cdfed0: cmp dl, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141cdfed6: test bl, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141cdfee0: test r8b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141cdff4d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdff52: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdff89: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdff94: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdffa2: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfff2: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cdfff7: test dl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce003b: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0041: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce004b: test sil, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce008f: test al, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x141ce0096: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce00cb: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce00dd: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce00e6: test dl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce015c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0162: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce019f: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce01af: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce01ba: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce022e: mov qword ptr [rbp - 0x5d8], rsi
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v12168;

    // 0x141ce0235: cmp dl, sil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141ce023b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce024e: mov qword ptr [rbp - 0x5c8], rdi
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v12231;

    // 0x141ce027e: cmp al, sil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141ce0287: test cl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce0292: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce02a9: mov qword ptr [rbp - 0x5b8], rax
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v12397;

    // 0x141ce0300: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce030a: mov qword ptr [rbp - 0x5e0], rdi
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v12528;

    // 0x141ce0311: cmp sil, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141ce0325: mov qword ptr [rbp - 0x5d0], rdi
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint64_t*)0x7fff001fe860 = v12582;

    // 0x141ce0352: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce035a: cmp al, sil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141ce0362: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0379: mov qword ptr [rbp - 0x5c0], rax
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v12744;

    // 0x141ce03f5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7110faf976071b7;

    // 0x141ce03fb: mov byte ptr [rbp - 0x2b8], bl
    *(uint8_t*)0x7fff001feb78 = 0x0;

    // 0x141ce0448: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x19e69908ae32eb90;

    // 0x141ce044f: mov byte ptr [rbp - 0x188], r8b
    *(uint8_t*)0x7fff001feca8 = 0x0;

    // 0x141ce0460: mov qword ptr [rbp - 0x510], r10
    *(uint8_t*)0x7fff001fe927 = 0x7b;
    *(uint8_t*)0x7fff001fe926 = 0x7a;
    *(uint8_t*)0x7fff001fe925 = 0x20;
    *(uint8_t*)0x7fff001fe924 = 0x2e;
    *(uint8_t*)0x7fff001fe923 = 0xed;
    *(uint8_t*)0x7fff001fe922 = 0xab;
    *(uint8_t*)0x7fff001fe921 = 0x55;
    *(uint64_t*)0x7fff001fe920 = v12824;

    // 0x141ce0489: mov qword ptr [rbp - 0x520], r9
    *(uint8_t*)0x7fff001fe917 = 0x14;
    *(uint8_t*)0x7fff001fe916 = 0x1c;
    *(uint8_t*)0x7fff001fe915 = 0x17;
    *(uint8_t*)0x7fff001fe914 = 0x2f;
    *(uint8_t*)0x7fff001fe913 = 0x24;
    *(uint8_t*)0x7fff001fe912 = 0xaf;
    *(uint8_t*)0x7fff001fe911 = 0x13;
    *(uint64_t*)0x7fff001fe910 = v12880;

    // 0x141ce049d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x26d32a98a76838c4;

    // 0x141ce04a4: mov byte ptr [rbp - 0x2b0], r11b
    *(uint8_t*)0x7fff001feb80 = 0x0;

    // 0x141ce04e4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7977fb3d14fd1a7d;

    // 0x141ce04eb: mov byte ptr [rbp - 0x2a8], dil
    *(uint8_t*)0x7fff001feb88 = 0x0;

    // 0x141ce052d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x13a363a054746392;

    // 0x141ce0533: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141ce054a: mov dword ptr [rbp - 0x384], eax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint32_t*)0x7fff001feaac = 0x0;

    // 0x141ce05e5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13337;

    // 0x141ce05f6: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141ce0643: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v13509;

    // 0x141ce065d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v13539;

    // 0x141ce0675: mov qword ptr [rbp - 0x580], rsi
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v13564;

    // 0x141ce0683: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13584;

    // 0x141ce069a: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141ce06ae: mov qword ptr [rbp - 0x558], rax
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v13640;

    // 0x141ce06c1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13674;

    // 0x141ce06e5: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v13733;

    // 0x141ce0724: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v13808;

    // 0x141ce079c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13954;

    // 0x141ce07ab: mov qword ptr [rbp - 0x568], rdx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v13974;

    // 0x141ce07c1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce07c7: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x1;

    // 0x141ce07d1: mov byte ptr [rbp - 0x36], r8b
    *(uint8_t*)0x7fff001fedfa = 0x0;

    // 0x141ce07e2: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13888;

    // 0x141ce0808: mov qword ptr [rbp - 0x508], r15
    *(uint8_t*)0x7fff001fe92f = 0x4e;
    *(uint8_t*)0x7fff001fe92e = 0xac;
    *(uint8_t*)0x7fff001fe92d = 0x76;
    *(uint8_t*)0x7fff001fe92c = 0x88;
    *(uint8_t*)0x7fff001fe92b = 0x7e;
    *(uint8_t*)0x7fff001fe92a = 0x6;
    *(uint8_t*)0x7fff001fe929 = 0x15;
    *(uint64_t*)0x7fff001fe928 = v13933;

    // 0x141ce081b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0821: mov dword ptr [rbp - 0x258], ecx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x1;

    // 0x141ce082b: mov byte ptr [rbp - 0x37], r9b
    *(uint8_t*)0x7fff001fedf9 = 0x0;

    // 0x141ce086d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0881: mov dword ptr [rbp - 0x250], esi
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x1;

    // 0x141ce088a: mov byte ptr [rbp - 0x35], dl
    *(uint8_t*)0x7fff001fedfb = 0x0;

    // 0x141ce088d: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v13636;

    // 0x141ce0898: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v14257;

    // 0x141ce08a3: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14275;

    // 0x141ce08b5: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13560;

    // 0x141ce08c3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14329;

    // 0x141ce08da: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v14370;

    // 0x141ce0920: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v14449;

    // 0x141ce094a: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce0956: mov byte ptr [rbp - 0x31], bl
    *(uint8_t*)0x7fff001fedff = 0x1;

    // 0x141ce0959: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce096f: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v14582;

    // 0x141ce099c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce09ae: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce09b8: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x141ce09d4: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v14748;

    // 0x141ce0a15: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v14816;

    // 0x141ce0a36: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141ce0a45: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0xa6;

    // 0x141ce0a58: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v14907;

    // 0x141ce0a73: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v14945;

    // 0x141ce0a85: mov byte ptr [rbp - 0x2a], dil
    *(uint8_t*)0x7fff001fee06 = 0x7;

    // 0x141ce0a89: cmp r10b, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141ce0a90: test r8b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce0aa8: mov qword ptr [rbp - 0x1f0], r14
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v15028;

    // 0x141ce0acf: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v15081;

    // 0x141ce0ae4: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v15110;

    // 0x141ce0af2: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0af8: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0b06: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0b21: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v15219;

    // 0x141ce0b52: mov qword ptr [rbp - 0x4f0], rdx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v15281;

    // 0x141ce0b82: mov byte ptr [rbp - 0x2f], dil
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x141ce0b86: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0b8d: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0ba4: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15410;

    // 0x141ce0bd6: cmp cl, r10b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141ce0be0: test dl, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141ce0bec: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0c07: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v15576;

    // 0x141ce0c3b: mov qword ptr [rbp - 0x4d8], rdx
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v15638;

    // 0x141ce0c69: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0c73: mov byte ptr [rbp - 0x25], dil
    *(uint8_t*)0x7fff001fee0b = 0x1;

    // 0x141ce0c77: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ce0c8d: mov qword ptr [rbp - 0x3d0], r11
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v15767;

    // 0x141ce0cc2: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141ce0ccd: cmp cl, r10b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141ce0cd7: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0cf3: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v15933;

    // 0x141ce0d78: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcda0107d97aba221;

    // 0x141ce0d7f: mov dword ptr [rbp - 0x248], esi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x141ce0d8f: mov qword ptr [rbp - 0x4f8], r13
    *(uint8_t*)0x7fff001fe93f = 0x19;
    *(uint8_t*)0x7fff001fe93e = 0x50;
    *(uint8_t*)0x7fff001fe93d = 0x7;
    *(uint8_t*)0x7fff001fe93c = 0x31;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v15962;

    // 0x141ce0d9d: mov byte ptr [rbp - 0x34], dil
    *(uint8_t*)0x7fff001fedfc = 0x1;

    // 0x141ce0dca: mov qword ptr [rbp - 0x500], r10
    *(uint8_t*)0x7fff001fe937 = 0x8f;
    *(uint8_t*)0x7fff001fe936 = 0x60;
    *(uint8_t*)0x7fff001fe935 = 0x45;
    *(uint8_t*)0x7fff001fe934 = 0x5c;
    *(uint8_t*)0x7fff001fe933 = 0x3d;
    *(uint8_t*)0x7fff001fe932 = 0x14;
    *(uint8_t*)0x7fff001fe931 = 0x5b;
    *(uint64_t*)0x7fff001fe930 = v16078;

    // 0x141ce0ddd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6dd7aa17d9752f06;

    // 0x141ce0de3: mov dword ptr [rbp - 0x240], edx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x141ce0dfa: mov byte ptr [rbp - 0x32], dil
    *(uint8_t*)0x7fff001fedfe = 0x1;

    // 0x141ce0e2c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd0d76ee768deb45;

    // 0x141ce0e32: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x141ce0e3b: mov byte ptr [rbp - 0x33], cl
    *(uint8_t*)0x7fff001fedfd = 0x1;

    // 0x141ce0e5e: mov qword ptr [rbp - 0x4e8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v16359;

    // 0x141ce0e7a: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce0e86: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0e98: mov qword ptr [rbp - 0x4e0], rdi
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v16461;

    // 0x141ce0ec5: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0ecc: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0ed9: test cl, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce0f18: mov dword ptr [rbp - 0x380], edx
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint8_t*)0x7fff001feab0 = 0x7f;
    *(uint32_t*)0x7fff001feab0 = 0x7f;

    // 0x141ce0f24: mov qword ptr [rbp - 0x5a8], rax
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v16697;

    // 0x141ce0f42: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141ce0f4e: mov byte ptr [rbp - 0x23], dil
    *(uint8_t*)0x7fff001fee0d = 0x7;

    // 0x141ce0f52: cmp sil, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141ce0f59: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0f70: mov dword ptr [rbp - 0x1d0], r11d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x2f;
    *(uint32_t*)0x7fff001fec60 = 0x2f;

    // 0x141ce0fa3: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141ce0fad: cmp al, r10b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141ce0fb7: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce0fc3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce0fde: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x65;
    *(uint32_t*)0x7fff001fec70 = 0x65;

    // 0x141ce1009: mov qword ptr [rbp - 0x4d0], rdx
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v17075;

    // 0x141ce1031: test r8b, r8b
    *(bytes<0>*)<sym> = 0x4;

    // 0x141ce103b: mov byte ptr [rbp - 0x26], dil
    *(uint8_t*)0x7fff001fee0a = 0x4;

    // 0x141ce103f: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1056: mov qword ptr [rbp - 0x3e8], rdi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v17204;

    // 0x141ce1086: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce108d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce109b: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce10b7: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v17372;

    // 0x141ce10e6: mov qword ptr [rbp - 0x4b8], rdx
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v17436;

    // 0x141ce1100: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v17478;

    // 0x141ce1112: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0xd7;
    *(uint8_t*)0x7fff001feb21 = 0x10;
    *(uint64_t*)0x7fff001feb20 = v17505;

    // 0x141ce111f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v16397;

    // 0x141ce1127: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v17544;

    // 0x141ce1145: mov qword ptr [rbp - 0x1b8], r14
    *(uint64_t*)0x7fff001fec78 = v17584;

    // 0x141ce1157: mov byte ptr [rbp - 0x28], dil
    *(uint8_t*)0x7fff001fee08 = 0x6;

    // 0x141ce115b: cmp r10b, dil
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141ce1162: test r8b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141ce1179: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v17667;

    // 0x141ce119d: mov qword ptr [rbp - 0x1f8], rdi
    *(uint64_t*)0x7fff001fec38 = v17722;

    // 0x141ce11b2: mov qword ptr [rbp - 0x1d8], rdi
    *(uint64_t*)0x7fff001fec58 = v17751;

    // 0x141ce11c0: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce11c6: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce11d4: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce11ee: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v17860;

    // 0x141ce1244: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141ce1250: mov qword ptr [rbp - 0x4c8], r15
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v18001;

    // 0x141ce1257: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141ce126e: mov qword ptr [rbp - 0x4c0], r15
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v18055;

    // 0x141ce129c: test r8b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce12ae: cmp dl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141ce12b3: test r14b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce12cb: mov qword ptr [rbp - 0x4a8], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v18206;

    // 0x141ce12fe: mov qword ptr [rbp - 0x4b0], rdx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v18268;

    // 0x141ce135a: mov byte ptr [rbp - 0x22], al
    *(uint8_t*)0x7fff001fee0e = 0x5;

    // 0x141ce135d: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1364: test r10b, r10b
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce137b: mov qword ptr [rbp - 0x3b0], r13
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v18455;

    // 0x141ce13af: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v18326;

    // 0x141ce13bf: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce13d4: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce13de: test r8b, r8b
    *(bytes<0>*)<sym> = 0x4;

    // 0x141ce13fc: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v18664;

    // 0x141ce142b: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0xcc;
    *(uint8_t*)0x7fff001feb2e = 0x44;
    *(uint8_t*)0x7fff001feb2d = 0xfa;
    *(uint8_t*)0x7fff001feb2c = 0xb4;
    *(uint8_t*)0x7fff001feb2b = 0xf9;
    *(uint8_t*)0x7fff001feb2a = 0x9b;
    *(uint8_t*)0x7fff001feb29 = 0x19;
    *(uint64_t*)0x7fff001feb28 = v14795;

    // 0x141ce1451: mov qword ptr [rbp - 0x290], r10
    *(uint64_t*)0x7fff001feba0 = v18781;

    // 0x141ce1470: mov qword ptr [rbp - 0x2e8], rbx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v16650;

    // 0x141ce1479: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v18835;

    // 0x141ce1480: cmp r14b, al
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141ce1487: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce14a5: mov qword ptr [rbp - 0x528], rax
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v18913;

    // 0x141ce14b7: mov qword ptr [rbp - 0x288], rdx
    *(uint64_t*)0x7fff001feba8 = v18935;

    // 0x141ce14dd: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce14e8: cmp r10b, r12b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ce14f2: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1518: mov qword ptr [rbp - 0x518], r8
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v19079;

    // 0x141ce152e: mov qword ptr [rbp - 0x280], r8
    *(uint64_t*)0x7fff001febb0 = v19106;

    // 0x141ce1545: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v19104;

    // 0x141ce1571: mov byte ptr [rbp - 0x27], r8b
    *(uint8_t*)0x7fff001fee09 = 0x5;

    // 0x141ce1575: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce157c: test al, al
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce1598: mov qword ptr [rbp - 0x3e0], r14
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v19257;

    // 0x141ce15b8: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce15cc: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce15d4: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x141ce15f0: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v19409;

    // 0x141ce1640: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xb5;
    *(uint8_t*)0x7fff001fedce = 0xcc;
    *(uint8_t*)0x7fff001fedcd = 0x65;
    *(uint8_t*)0x7fff001fedcc = 0xbb;
    *(uint8_t*)0x7fff001fedcb = 0x6;
    *(uint8_t*)0x7fff001fedca = 0x4c;
    *(uint8_t*)0x7fff001fedc9 = 0x7f;
    *(uint64_t*)0x7fff001fedc8 = v19440;

    // 0x141ce166d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xc8;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0x68;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0x32;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v19556;

    // 0x141ce1680: cmp r8, rax
    *(bytes<0>*)<sym> = 0x49bc75c0d1c87339;

    // 0x141ce1686: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141ce1697: mov byte ptr [rbp - 0x30], r10b
    *(uint8_t*)0x7fff001fee00 = 0x1;

    // 0x141ce16d0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x795316eb3dcc09e2;

    // 0x141ce16d6: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141ce16d9: setne byte ptr [rbp - 0x58]
    *(uint8_t*)0x7fff001fedd8 = 0x1;

    // 0x141ce16e3: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0xae;
    *(uint32_t*)0x7fff001fede0 = 0xae;

    // 0x141ce16ef: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce16f6: test dil, dil
    *(bytes<0>*)<sym> = 0x6;

    // 0x141ce170f: mov qword ptr [rbp - 0x4a0], rdi
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v19785;

    // 0x141ce172d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1733: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce173e: test sil, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce1788: mov qword ptr [rbp - 0x278], rax
    *(uint64_t*)0x7fff001febb8 = v19983;

    // 0x141ce1796: mov qword ptr [rbp - 0x550], rax
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v20007;

    // 0x141ce17a0: test sil, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x141ce17ab: mov byte ptr [rbp - 0x2e], cl
    *(uint8_t*)0x7fff001fee02 = 0x2;

    // 0x141ce17ae: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce17d2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20091;

    // 0x141ce17f7: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1800: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce180e: test dil, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x141ce182f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20243;

    // 0x141ce1866: mov qword ptr [rbp - 0x490], rcx
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v20311;

    // 0x141ce189d: mov byte ptr [rbp - 0x29], dil
    *(uint8_t*)0x7fff001fee07 = 0x1;

    // 0x141ce18a1: cmp dl, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ce18a7: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce18be: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0xf5;
    *(uint32_t*)0x7fff001feddc = 0xf5;

    // 0x141ce18e1: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce18f3: cmp cl, al
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141ce18f8: test r8b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141ce190f: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0xfe;
    *(uint32_t*)0x7fff001fed9c = 0xfe;

    // 0x141ce193c: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v20644;

    // 0x141ce1958: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce196b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce198f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20767;

    // 0x141ce19b4: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce19bd: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce19cb: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ce19ec: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v20919;

    // 0x141ce1a38: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v21007;

    // 0x141ce1a46: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v21027;

    // 0x141ce1a5e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21064;

    // 0x141ce1a84: mov qword ptr [rbp - 0x480], rdi
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v21113;

    // 0x141ce1a8b: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1a92: test r8b, r8b
    *(bytes<0>*)<sym> = 0x4;

    // 0x141ce1aa9: mov qword ptr [rbp - 0x478], rdi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v21176;

    // 0x141ce1acc: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21219;

    // 0x141ce1ad8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v21244;

    // 0x141ce1ae0: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1af5: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1aff: test sil, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x141ce1b1d: mov qword ptr [rbp - 0x468], rsi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v21374;

    // 0x141ce1b5b: mov qword ptr [rbp - 0x470], rdi
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v21442;

    // 0x141ce1b93: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1ba0: mov byte ptr [rbp - 0x24], bl
    *(uint8_t*)0x7fff001fee0c = 0x2;

    // 0x141ce1ba3: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1bb7: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21582;

    // 0x141ce1be9: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1bf6: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1c04: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1c21: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v21745;

    // 0x141ce1c57: mov qword ptr [rbp - 0x450], rdi
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v21795;

    // 0x141ce1c8c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1c93: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1cad: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21919;

    // 0x141ce1cce: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1cdb: mov dword ptr [rbp - 0x37c], esi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x66;
    *(uint32_t*)0x7fff001feab4 = 0x66;

    // 0x141ce1ce1: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1ceb: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1d18: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22081;

    // 0x141ce1d36: mov qword ptr [rbp - 0x448], rdi
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v22079;

    // 0x141ce1d69: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1d74: mov byte ptr [rbp - 0x21], sil
    *(uint8_t*)0x7fff001fee0f = 0x1;

    // 0x141ce1d78: cmp bl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ce1d8c: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22250;

    // 0x141ce1db7: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1dc5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22332;

    // 0x141ce1dcb: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1dd6: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ce1ded: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22425;

    // 0x141ce1e75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe806eede1f0d2f50;

    // 0x141ce1e7b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22591;

    // 0x141ce1ea6: mov qword ptr [rbp - 0x458], rbx
    *(uint8_t*)0x7fff001fe9df = 0x41;
    *(uint8_t*)0x7fff001fe9de = 0x10;
    *(uint8_t*)0x7fff001fe9dd = 0x8a;
    *(uint8_t*)0x7fff001fe9dc = 0xbc;
    *(uint8_t*)0x7fff001fe9db = 0x49;
    *(uint8_t*)0x7fff001fe9da = 0xa9;
    *(uint8_t*)0x7fff001fe9d9 = 0x5a;
    *(uint64_t*)0x7fff001fe9d8 = v22505;

    // 0x141ce1ecf: mov qword ptr [rbp - 0x460], r11
    *(uint8_t*)0x7fff001fe9d7 = 0x3d;
    *(uint8_t*)0x7fff001fe9d6 = 0xf8;
    *(uint8_t*)0x7fff001fe9d5 = 0x48;
    *(uint8_t*)0x7fff001fe9d4 = 0x9;
    *(uint8_t*)0x7fff001fe9d3 = 0x14;
    *(uint8_t*)0x7fff001fe9d2 = 0x13;
    *(uint8_t*)0x7fff001fe9d1 = 0xeb;
    *(uint64_t*)0x7fff001fe9d0 = v22552;

    // 0x141ce1ee2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2aeaa9e85f93abac;

    // 0x141ce1ee8: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141ce1eff: mov byte ptr [rbp - 0x2d], bl
    *(uint8_t*)0x7fff001fee03 = 0x1;

    // 0x141ce1f34: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7127f6ad4a2fc8aa;

    // 0x141ce1f3a: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141ce1f51: mov byte ptr [rbp - 0x2c], r8b
    *(uint8_t*)0x7fff001fee04 = 0x1;

    // 0x141ce1f88: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x10871a519a010bf9;

    // 0x141ce1f8f: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141ce1f98: mov byte ptr [rbp - 0x2b], dl
    *(uint8_t*)0x7fff001fee05 = 0x1;

    // 0x141ce1fa2: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v22943;

    // 0x141ce1fde: mov qword ptr [rbp - 0x538], rcx
    *(uint8_t*)0x7fff001fe8ff = 0xff;
    *(uint8_t*)0x7fff001fe8fe = 0xff;
    *(uint8_t*)0x7fff001fe8fd = 0xff;
    *(uint8_t*)0x7fff001fe8fc = 0xff;
    *(uint8_t*)0x7fff001fe8fb = 0xff;
    *(uint8_t*)0x7fff001fe8fa = 0xff;
    *(uint8_t*)0x7fff001fe8f9 = 0xff;
    *(uint64_t*)0x7fff001fe8f8 = v23002;

    // 0x141ce1ff3: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x5b;
    *(uint8_t*)0x7fff001fe9f6 = 0x8b;
    *(uint8_t*)0x7fff001fe9f5 = 0x51;
    *(uint8_t*)0x7fff001fe9f4 = 0x82;
    *(uint8_t*)0x7fff001fe9f3 = 0xa;
    *(uint8_t*)0x7fff001fe9f2 = 0x5d;
    *(uint8_t*)0x7fff001fe9f1 = 0x64;
    *(uint64_t*)0x7fff001fe9f0 = v23019;

    // 0x141ce2007: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v23039;

    // 0x141ce2017: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v23060;

    // 0x141ce209c: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v23213;

    // 0x141ce20c4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xdf;
    *(uint8_t*)0x7fff001fedf6 = 0xd;
    *(uint8_t*)0x7fff001fedf5 = 0xe2;
    *(uint8_t*)0x7fff001fedf4 = 0xa3;
    *(uint8_t*)0x7fff001fedf3 = 0xeb;
    *(uint8_t*)0x7fff001fedf2 = 0xd4;
    *(uint8_t*)0x7fff001fedf1 = 0xce;
    *(uint64_t*)0x7fff001fedf0 = v23260;

    // 0x141ce20d6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x6;
    *(uint8_t*)0x7fff001fed79 = 0xf8;
    *(uint64_t*)0x7fff001fed78 = v23291;

    // 0x141ce20f1: mov qword ptr [rbp - 0x438], r11
    *(uint8_t*)0x7fff001fe9ff = 0x33;
    *(uint8_t*)0x7fff001fe9fe = 0x88;
    *(uint8_t*)0x7fff001fe9fd = 0x79;
    *(uint8_t*)0x7fff001fe9fc = 0x4c;
    *(uint8_t*)0x7fff001fe9fb = 0x86;
    *(uint8_t*)0x7fff001fe9fa = 0xbb;
    *(uint8_t*)0x7fff001fe9f9 = 0x4a;
    *(uint64_t*)0x7fff001fe9f8 = v23320;

    // 0x141ce211a: mov qword ptr [rbp - 0x430], r14
    *(uint8_t*)0x7fff001fea07 = 0x8a;
    *(uint8_t*)0x7fff001fea06 = 0xed;
    *(uint8_t*)0x7fff001fea05 = 0xbc;
    *(uint8_t*)0x7fff001fea04 = 0x34;
    *(uint8_t*)0x7fff001fea03 = 0xf1;
    *(uint8_t*)0x7fff001fea02 = 0x7a;
    *(uint8_t*)0x7fff001fea01 = 0xf5;
    *(uint64_t*)0x7fff001fea00 = v23369;

    // 0x141ce2151: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x84;
    *(uint8_t*)0x7fff001fea09 = 0xb2;
    *(uint64_t*)0x7fff001fea08 = v23438;

    // 0x141ce227d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xd8;
    *(uint8_t*)0x7fff001fecb6 = 0xcf;
    *(uint8_t*)0x7fff001fecb5 = 0x98;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x48;
    *(uint8_t*)0x7fff001fecb2 = 0xa6;
    *(uint8_t*)0x7fff001fecb1 = 0x33;
    *(uint64_t*)0x7fff001fecb0 = v23766;

    // 0x141ce2292: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x6;
    *(uint8_t*)0x7fff001fecb9 = 0xc6;
    *(uint64_t*)0x7fff001fecb8 = v23797;

    // 0x141ce22ad: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0xa4;
    *(uint8_t*)0x7fff001feba6 = 0x4d;
    *(uint8_t*)0x7fff001feba5 = 0x93;
    *(uint8_t*)0x7fff001feba4 = 0xfe;
    *(uint8_t*)0x7fff001feba3 = 0x8;
    *(uint8_t*)0x7fff001feba2 = 0x26;
    *(uint8_t*)0x7fff001feba1 = 0x8b;
    *(uint64_t*)0x7fff001feba0 = v23826;

    // 0x141ce22c2: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x29;
    *(uint8_t*)0x7fff001feba9 = 0x13;
    *(uint64_t*)0x7fff001feba8 = v23857;

    // 0x141ce22dd: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x78;
    *(uint8_t*)0x7fff001febb6 = 0x21;
    *(uint8_t*)0x7fff001febb5 = 0x5;
    *(uint8_t*)0x7fff001febb4 = 0x6b;
    *(uint8_t*)0x7fff001febb3 = 0x4c;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xb7;
    *(uint64_t*)0x7fff001febb0 = v23886;

    // 0x141ce22f2: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0xf0;
    *(uint8_t*)0x7fff001febb9 = 0x42;
    *(uint64_t*)0x7fff001febb8 = v23917;

    // 0x141ce231b: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x6;
    *(uint8_t*)0x7fff001febc1 = 0xd2;
    *(uint64_t*)0x7fff001febc0 = v23966;
```
