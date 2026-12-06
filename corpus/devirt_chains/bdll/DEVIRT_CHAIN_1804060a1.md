# Devirtualized pseudocode — chain bdll_1804060a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804060a1` |
| seed | `0x8b7758c46a0158d9` |
| insns_emulated | `669` |
| expected_insns | `608` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f0ff8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 551 |
| raw mem_writes | 1173 |
| stmts after lifting | 1724 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 805 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3950)
    t2 = zext<?>(v4071)
    t3 = zext<?>(v4102)
    t4 = zext<?>(v4193)
    t5 = zext<?>(v4284)
    t6 = zext<?>(v4315)
    t7 = zext<?>(v4346)
    t8 = zext<?>(v4407)
    t9 = zext<?>(v4438)
   t10 = zext<?>(v4559)
   t11 = zext<?>(v4650)
   t12 = extract<63:56>(v2059)
   t13 = extract<55:48>(v2059)
   t14 = extract<47:40>(v2059)
   t15 = extract<39:32>(v2059)
   t16 = extract<31:24>(v2059)
   t17 = extract<23:16>(v2059)
   t18 = extract<15:8>(v2059)
   t19 = extract<63:56>(v2050)
   t20 = extract<55:48>(v2050)
   t21 = extract<47:40>(v2050)
   t22 = extract<39:32>(v2050)
   t23 = extract<31:24>(v2050)
   t24 = extract<23:16>(v2050)
   t25 = extract<15:8>(v2050)
   t26 = extract<63:56>(v2056)
   t27 = extract<55:48>(v2056)
   t28 = extract<47:40>(v2056)
   t29 = extract<39:32>(v2056)
   t30 = extract<31:24>(v2056)
   t31 = extract<23:16>(v2056)
   t32 = extract<15:8>(v2056)
   t33 = extract<63:56>(v2048)
   t34 = extract<55:48>(v2048)
   t35 = extract<47:40>(v2048)
   t36 = extract<39:32>(v2048)
   t37 = extract<31:24>(v2048)
   t38 = extract<23:16>(v2048)
   t39 = extract<15:8>(v2048)
   t40 = extract<63:56>(v2049)
   t41 = extract<55:48>(v2049)
   t42 = extract<47:40>(v2049)
   t43 = extract<39:32>(v2049)
   t44 = extract<31:24>(v2049)
   t45 = extract<23:16>(v2049)
   t46 = extract<15:8>(v2049)
   t47 = extract<63:56>(v2055)
   t48 = extract<55:48>(v2055)
   t49 = extract<47:40>(v2055)
   t50 = extract<39:32>(v2055)
   t51 = extract<31:24>(v2055)
   t52 = extract<23:16>(v2055)
   t53 = extract<15:8>(v2055)
   t54 = extract<63:56>(v2054)
   t55 = extract<55:48>(v2054)
   t56 = extract<47:40>(v2054)
   t57 = extract<39:32>(v2054)
   t58 = extract<31:24>(v2054)
   t59 = extract<23:16>(v2054)
   t60 = extract<15:8>(v2054)
   t61 = extract<63:56>(v2051)
   t62 = extract<55:48>(v2051)
   t63 = extract<47:40>(v2051)
   t64 = extract<39:32>(v2051)
   t65 = extract<31:24>(v2051)
   t66 = extract<23:16>(v2051)
   t67 = extract<15:8>(v2051)
   t68 = extract<63:56>(v2247)
   t69 = extract<55:48>(v2247)
   t70 = extract<47:40>(v2247)
   t71 = extract<39:32>(v2247)
   t72 = extract<31:24>(v2247)
   t73 = extract<23:16>(v2247)
   t74 = extract<15:8>(v2247)
   t75 = extract<63:56>(v2058)
   t76 = extract<55:48>(v2058)
   t77 = extract<47:40>(v2058)
   t78 = extract<39:32>(v2058)
   t79 = extract<31:24>(v2058)
   t80 = extract<23:16>(v2058)
   t81 = extract<15:8>(v2058)
   t82 = extract<63:56>(v2053)
   t83 = extract<55:48>(v2053)
   t84 = extract<47:40>(v2053)
   t85 = extract<39:32>(v2053)
   t86 = extract<31:24>(v2053)
   t87 = extract<23:16>(v2053)
   t88 = extract<15:8>(v2053)
   t89 = extract<63:56>(v2057)
   t90 = extract<55:48>(v2057)
   t91 = extract<47:40>(v2057)
   t92 = extract<39:32>(v2057)
   t93 = extract<31:24>(v2057)
   t94 = extract<23:16>(v2057)
   t95 = extract<15:8>(v2057)
   t96 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v2622, v2623, v2624, v2625, v2626, v2627, v2628, v2629)
   t97 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
   t98 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
   t99 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t100 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t101 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t102 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t103 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t104 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t105 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t106 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v3763, v3764, v3765, v3766, v3767, v3768, v3769, v3770)
  t107 = extract<63:56>(v3860)
  t108 = extract<55:48>(v3860)
  t109 = extract<47:40>(v3860)
  t110 = extract<39:32>(v3860)
  t111 = extract<31:24>(v3860)
  t112 = extract<23:16>(v3860)
  t113 = extract<15:8>(v3860)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180de7b24: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f682ba: mov rbp, rsp
    rbp = v2770;

    // 0x180f682c1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180f682c9: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180f68300: mov rax, r12
    rax = v2673;

    // 0x180f68314: add r12, rcx
    r12 = v2824;

    // 0x180f68343: mov rbx, rdi
    rbx = v2792;

    // 0x180f68346: xor rbx, r10
    rbx = v2907;

    // 0x180f6834d: mov rcx, rbx
    rcx = v2918;

    // 0x180f68354: mov r11, rbx
    r11 = v2918;

    // 0x180f68368: mov r15, rdi
    r15 = v2792;

    // 0x180f6836b: xor r15, r14
    r15 = v2947;

    // 0x180f68372: mov rcx, r15
    rcx = v2958;

    // 0x180f68379: mov r9, r15
    r9 = v2958;

    // 0x180f683ab: mov rbx, rdi
    rbx = v2792;

    // 0x180f683ae: xor rbx, r11
    rbx = v3026;

    // 0x180f683b5: mov rcx, rbx
    rcx = v3037;

    // 0x180f683bc: mov r14, rbx
    r14 = v3037;

    // 0x180f683e7: mov r14, rdi
    r14 = v2792;

    // 0x180f683ea: xor r14, rbx
    r14 = v3093;

    // 0x180f683f1: mov rcx, r14
    rcx = v3104;

    // 0x180f683f8: mov r15, r14
    r15 = v3104;

    // 0x180f6842b: mov r14, rdi
    r14 = v2792;

    // 0x180f6842e: xor r14, r11
    r14 = v3176;

    // 0x180f68435: mov rcx, r14
    rcx = v3187;

    // 0x180f6843c: mov r15, r14
    r15 = v3187;

    // 0x180f6846e: mov r11, rdi
    r11 = v2792;

    // 0x180f68471: xor r11, r15
    r11 = v3253;

    // 0x180f68478: mov rcx, r11
    rcx = v3264;

    // 0x180f6847f: mov r14, r11
    r14 = v3264;

    // 0x180f68486: shr r14, cl
    r14 = v3279;

    // 0x180f6849d: mov r13, rdi
    r13 = v2792;

    // 0x180f684a0: xor r13, rbx
    r13 = v3311;

    // 0x180f684a7: mov rcx, r13
    rcx = v3322;

    // 0x180f684ae: mov r11, r13
    r11 = v3322;

    // 0x180f684b5: mov r8, rax
    r8 = v2842;

    // 0x180f684bc: mov rax, qword ptr [rax]
    rax = v2710;

    // 0x180f684c2: add rax, r9
    rax = v3357;

    // 0x180f684ee: mov rbx, rdi
    rbx = v2792;

    // 0x180f684f1: xor rbx, r14
    rbx = v3416;

    // 0x180f684f8: mov rcx, rbx
    rcx = v3427;

    // 0x180f684ff: mov r15, rbx
    r15 = v3427;

    // 0x180f68531: sub r15, r9
    r15 = v3494;

    // 0x180f68549: mov rax, rdi
    rax = v2792;

    // 0x180f6854c: xor rax, r10
    rax = v3517;

    // 0x180f68553: mov rcx, rax
    rcx = v3528;

    // 0x180f6855a: mov rdx, rax
    rdx = v3528;

    // 0x180f68564: mov r14, qword ptr [r8 + 0x50]
    r14 = v2234;

    // 0x180f68572: mov r8, qword ptr [rbp - 0x20]
    r8 = v2888;

    // 0x180f685a4: xor rdi, rax
    rdi = v3618;

    // 0x180f685ab: mov rcx, rdi
    rcx = v3627;

    // 0x180f685b2: mov rdx, rdi
    rdx = v3627;

    // 0x180f685cc: sub rdx, r9
    rdx = v3676;

    // 0x180f685cf: sub rdx, r15
    rdx = v3683;

    // 0x180f685df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3366;

    // 0x180f685e3: add r15, rdi
    r15 = v3709;

    // 0x180f685f7: add rcx, rax
    rcx = v3721;

    // 0x180f68615: mov r12, qword ptr [rbp - 8]
    r12 = v2842;

    // 0x180f6863d: or rsi, rbx
    rsi = v3472;

    // 0x180f6864e: add rax, r14
    rax = v3557;

    // 0x180f68665: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v3752;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v3794;

    // 0x18039059f: mov rsp, r12
    rsp = v3760;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t1;
    zmm0 = t2;
    zmm0 = t3;
    zmm0 = t4;
    zmm0 = t5;
    zmm0 = t6;
    zmm0 = t7;
    zmm0 = t8;
    zmm0 = t9;
    zmm0 = t10;
    zmm0 = t11;

    // 0x1803905d6: mov r12, rsp
    r12 = v4673;

    // 0x180f682ba: mov rbp, rsp
    rbp = v4765;

    // 0x180f682c9: mov rdx, qword ptr [r12 + 0x198]
    rdx = v4726;

    // 0x180f68300: mov rax, r12
    rax = v4682;

    // 0x180f68310: imul r12, rsi
    r12 = v4841;

    // 0x180f68343: mov rbx, rdi
    rbx = v4787;

    // 0x180f68346: xor rbx, r10
    rbx = v4902;

    // 0x180f6834d: mov rcx, rbx
    rcx = v4913;

    // 0x180f68354: mov r11, rbx
    r11 = v4913;

    // 0x180f68368: mov r15, rdi
    r15 = v4787;

    // 0x180f6836b: xor r15, r14
    r15 = v4942;

    // 0x180f68372: mov rcx, r15
    rcx = v4953;

    // 0x180f68379: mov r9, r15
    r9 = v4953;

    // 0x180f683ab: mov rbx, rdi
    rbx = v4787;

    // 0x180f683ae: xor rbx, r11
    rbx = v5021;

    // 0x180f683b5: mov rcx, rbx
    rcx = v5032;

    // 0x180f683bc: mov r14, rbx
    r14 = v5032;

    // 0x180f683e7: mov r14, rdi
    r14 = v4787;

    // 0x180f683ea: xor r14, rbx
    r14 = v5088;

    // 0x180f683f1: mov rcx, r14
    rcx = v5099;

    // 0x180f683f8: mov r15, r14
    r15 = v5099;

    // 0x180f6842b: mov r14, rdi
    r14 = v4787;

    // 0x180f6842e: xor r14, r11
    r14 = v5171;

    // 0x180f68435: mov rcx, r14
    rcx = v5182;

    // 0x180f6843c: mov r15, r14
    r15 = v5182;

    // 0x180f6846e: mov r11, rdi
    r11 = v4787;

    // 0x180f68471: xor r11, r15
    r11 = v5248;

    // 0x180f68478: mov rcx, r11
    rcx = v5259;

    // 0x180f6847f: mov r14, r11
    r14 = v5259;

    // 0x180f68486: shr r14, cl
    r14 = v5274;

    // 0x180f6849d: mov r13, rdi
    r13 = v4787;

    // 0x180f684a0: xor r13, rbx
    r13 = v5306;

    // 0x180f684a7: mov rcx, r13
    rcx = v5317;

    // 0x180f684ae: mov r11, r13
    r11 = v5317;

    // 0x180f684b5: mov r8, rax
    r8 = v4837;

    // 0x180f684bc: mov rax, qword ptr [rax]
    rax = v4705;

    // 0x180f684c2: add rax, r9
    rax = v5352;

    // 0x180f684ee: mov rbx, rdi
    rbx = v4787;

    // 0x180f684f1: xor rbx, r14
    rbx = v5411;

    // 0x180f684f8: mov rcx, rbx
    rcx = v5422;

    // 0x180f684ff: mov r15, rbx
    r15 = v5422;

    // 0x180f68531: sub r15, r9
    r15 = v5489;

    // 0x180f68534: imul r15, rbx
    r15 = v5491;

    // 0x180f68549: mov rax, rdi
    rax = v4787;

    // 0x180f6854c: xor rax, r10
    rax = v5512;

    // 0x180f68553: mov rcx, rax
    rcx = v5523;

    // 0x180f6855a: mov rdx, rax
    rdx = v5523;

    // 0x180f68572: mov r8, qword ptr [rbp - 0x20]
    r8 = v4883;

    // 0x180f685a4: xor rdi, rax
    rdi = v5613;

    // 0x180f685ab: mov rcx, rdi
    rcx = v5622;

    // 0x180f685b2: mov rdx, rdi
    rdx = v5622;

    // 0x180f685cc: sub rdx, r9
    rdx = v5671;

    // 0x180f685df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5361;

    // 0x180f685f7: add rcx, rax
    rcx = v5716;

    // 0x180f68615: mov r12, qword ptr [rbp - 8]
    r12 = v4837;

    // 0x180f6863d: or rsi, rbx
    rsi = v5467;

    // 0x180f6864a: imul rax, rsi
    rax = v5815;

    // 0x180f68665: pop rbp
    rbp = v3860;

    // 0x1803f0fe8: mov rsp, r12
    rsp = v5755;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f0ff8: ret
    rsp = 0x7fff001ff050;

    // 0x1804060a9: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1804060ae;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t12;
    *(uint8_t*)0x7fff001fee4e = t13;
    *(uint8_t*)0x7fff001fee4d = t14;
    *(uint8_t*)0x7fff001fee4c = t15;
    *(uint8_t*)0x7fff001fee4b = t16;
    *(uint8_t*)0x7fff001fee4a = t17;
    *(uint8_t*)0x7fff001fee49 = t18;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t19;
    *(uint8_t*)0x7fff001fee7e = t20;
    *(uint8_t*)0x7fff001fee7d = t21;
    *(uint8_t*)0x7fff001fee7c = t22;
    *(uint8_t*)0x7fff001fee7b = t23;
    *(uint8_t*)0x7fff001fee7a = t24;
    *(uint8_t*)0x7fff001fee79 = t25;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t26;
    *(uint8_t*)0x7fff001fee26 = t27;
    *(uint8_t*)0x7fff001fee25 = t28;
    *(uint8_t*)0x7fff001fee24 = t29;
    *(uint8_t*)0x7fff001fee23 = t30;
    *(uint8_t*)0x7fff001fee22 = t31;
    *(uint8_t*)0x7fff001fee21 = t32;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t33;
    *(uint8_t*)0x7fff001feebe = t34;
    *(uint8_t*)0x7fff001feebd = t35;
    *(uint8_t*)0x7fff001feebc = t36;
    *(uint8_t*)0x7fff001feebb = t37;
    *(uint8_t*)0x7fff001feeba = t38;
    *(uint8_t*)0x7fff001feeb9 = t39;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t40;
    *(uint8_t*)0x7fff001feec6 = t41;
    *(uint8_t*)0x7fff001feec5 = t42;
    *(uint8_t*)0x7fff001feec4 = t43;
    *(uint8_t*)0x7fff001feec3 = t44;
    *(uint8_t*)0x7fff001feec2 = t45;
    *(uint8_t*)0x7fff001feec1 = t46;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t47;
    *(uint8_t*)0x7fff001feee6 = t48;
    *(uint8_t*)0x7fff001feee5 = t49;
    *(uint8_t*)0x7fff001feee4 = t50;
    *(uint8_t*)0x7fff001feee3 = t51;
    *(uint8_t*)0x7fff001feee2 = t52;
    *(uint8_t*)0x7fff001feee1 = t53;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t54;
    *(uint8_t*)0x7fff001feefe = t55;
    *(uint8_t*)0x7fff001feefd = t56;
    *(uint8_t*)0x7fff001feefc = t57;
    *(uint8_t*)0x7fff001feefb = t58;
    *(uint8_t*)0x7fff001feefa = t59;
    *(uint8_t*)0x7fff001feef9 = t60;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t61;
    *(uint8_t*)0x7fff001fef0e = t62;
    *(uint8_t*)0x7fff001fef0d = t63;
    *(uint8_t*)0x7fff001fef0c = t64;
    *(uint8_t*)0x7fff001fef0b = t65;
    *(uint8_t*)0x7fff001fef0a = t66;
    *(uint8_t*)0x7fff001fef09 = t67;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t68;
    *(uint8_t*)0x7fff001fef36 = t69;
    *(uint8_t*)0x7fff001fef35 = t70;
    *(uint8_t*)0x7fff001fef34 = t71;
    *(uint8_t*)0x7fff001fef33 = t72;
    *(uint8_t*)0x7fff001fef32 = t73;
    *(uint8_t*)0x7fff001fef31 = t74;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t75;
    *(uint8_t*)0x7fff001fef66 = t76;
    *(uint8_t*)0x7fff001fef65 = t77;
    *(uint8_t*)0x7fff001fef64 = t78;
    *(uint8_t*)0x7fff001fef63 = t79;
    *(uint8_t*)0x7fff001fef62 = t80;
    *(uint8_t*)0x7fff001fef61 = t81;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t82;
    *(uint8_t*)0x7fff001fef7e = t83;
    *(uint8_t*)0x7fff001fef7d = t84;
    *(uint8_t*)0x7fff001fef7c = t85;
    *(uint8_t*)0x7fff001fef7b = t86;
    *(uint8_t*)0x7fff001fef7a = t87;
    *(uint8_t*)0x7fff001fef79 = t88;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t89;
    *(uint8_t*)0x7fff001fefbe = t90;
    *(uint8_t*)0x7fff001fefbd = t91;
    *(uint8_t*)0x7fff001fefbc = t92;
    *(uint8_t*)0x7fff001fefbb = t93;
    *(uint8_t*)0x7fff001fefba = t94;
    *(uint8_t*)0x7fff001fefb9 = t95;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1804060b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180de7b35: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180de7b46: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f682b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t89;
    *(uint8_t*)0x7fff001fee36 = t90;
    *(uint8_t*)0x7fff001fee35 = t91;
    *(uint8_t*)0x7fff001fee34 = t92;
    *(uint8_t*)0x7fff001fee33 = t93;
    *(uint8_t*)0x7fff001fee32 = t94;
    *(uint8_t*)0x7fff001fee31 = t95;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f682ea: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcb3ba923e7164b88;

    // 0x180f68324: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x9f;
    *(uint8_t*)0x7fff001fee26 = 0x8;
    *(uint8_t*)0x7fff001fee25 = 0xb2;
    *(uint8_t*)0x7fff001fee24 = 0xb3;
    *(uint8_t*)0x7fff001fee23 = 0xdd;
    *(uint8_t*)0x7fff001fee22 = 0x4f;
    *(uint8_t*)0x7fff001fee21 = 0x6;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x180f68335: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2888;

    // 0x180f6845d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2b5cf9d69c38e81;

    // 0x180f684b8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v2842;

    // 0x180f684c5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x28;
    *(uint8_t*)0x7fff001fee1e = 0x23;
    *(uint8_t*)0x7fff001fee1d = 0x9a;
    *(uint8_t*)0x7fff001fee1c = 0x70;
    *(uint8_t*)0x7fff001fee1b = 0x32;
    *(uint8_t*)0x7fff001fee1a = 0x4c;
    *(uint8_t*)0x7fff001fee19 = 0x60;
    *(uint64_t*)0x7fff001fee18 = v3366;

    // 0x180f68576: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v3561;

    // 0x180f68593: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2ab8f11c4d65164a;

    // 0x180f68619: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x19;
    *(uint8_t*)0x7fff001fee46 = 0x9f;
    *(uint8_t*)0x7fff001fee45 = 0x42;
    *(uint8_t*)0x7fff001fee44 = 0xed;
    *(uint8_t*)0x7fff001fee43 = 0x30;
    *(uint8_t*)0x7fff001fee42 = 0xae;
    *(uint8_t*)0x7fff001fee41 = 0x47;
    *(uint64_t*)0x7fff001fee40 = v3733;

    // 0x180f6861d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v3752;

    // 0x180f68635: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v3794;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v3864;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t96;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2633;
    *(uint8_t*)0x7fff001ff006 = v2634;
    *(uint8_t*)0x7fff001ff005 = v2635;
    *(uint8_t*)0x7fff001ff004 = v2636;
    *(uint8_t*)0x7fff001ff003 = v2637;
    *(uint8_t*)0x7fff001ff002 = v2638;
    *(uint8_t*)0x7fff001ff001 = v2639;
    *(uint8_t*)0x7fff001ff000 = v2640;
    *(uint8_t*)0x7fff001fefff = v2622;
    *(uint8_t*)0x7fff001feffe = v2623;
    *(uint8_t*)0x7fff001feffd = v2624;
    *(uint8_t*)0x7fff001feffc = v2625;
    *(uint8_t*)0x7fff001feffb = v2626;
    *(uint8_t*)0x7fff001feffa = v2627;
    *(uint8_t*)0x7fff001feff9 = v2628;
    *(uint128_t*)0x7fff001feff8 = v3950;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t97;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2554;
    *(uint8_t*)0x7fff001fefc6 = v2555;
    *(uint8_t*)0x7fff001fefc5 = v2556;
    *(uint8_t*)0x7fff001fefc4 = v2557;
    *(uint8_t*)0x7fff001fefc3 = v2558;
    *(uint8_t*)0x7fff001fefc2 = v2559;
    *(uint8_t*)0x7fff001fefc1 = v2560;
    *(uint8_t*)0x7fff001fefbf = v2535;
    *(uint8_t*)0x7fff001fefbe = v2536;
    *(uint8_t*)0x7fff001fefbd = v2537;
    *(uint8_t*)0x7fff001fefbc = v2538;
    *(uint8_t*)0x7fff001fefbb = v2539;
    *(uint8_t*)0x7fff001fefba = v2540;
    *(uint8_t*)0x7fff001fefb9 = v2541;
    *(uint128_t*)0x7fff001fefb8 = v4071;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t98;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2543;
    *(uint8_t*)0x7fff001fefb6 = v2544;
    *(uint8_t*)0x7fff001fefb5 = v2545;
    *(uint8_t*)0x7fff001fefb4 = v2546;
    *(uint8_t*)0x7fff001fefb3 = v2547;
    *(uint8_t*)0x7fff001fefb2 = v2548;
    *(uint8_t*)0x7fff001fefb1 = v2549;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v4102;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t99;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2475;
    *(uint8_t*)0x7fff001fef86 = v2476;
    *(uint8_t*)0x7fff001fef85 = v2477;
    *(uint8_t*)0x7fff001fef84 = v2478;
    *(uint8_t*)0x7fff001fef83 = v2479;
    *(uint8_t*)0x7fff001fef82 = v2480;
    *(uint8_t*)0x7fff001fef81 = v2481;
    *(uint8_t*)0x7fff001fef7f = v2464;
    *(uint8_t*)0x7fff001fef7e = v2465;
    *(uint8_t*)0x7fff001fef7d = v2466;
    *(uint8_t*)0x7fff001fef7c = v2467;
    *(uint8_t*)0x7fff001fef7b = v2468;
    *(uint8_t*)0x7fff001fef7a = v2469;
    *(uint8_t*)0x7fff001fef79 = v2470;
    *(uint128_t*)0x7fff001fef78 = v4193;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t100;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2415;
    *(uint8_t*)0x7fff001fef56 = v2416;
    *(uint8_t*)0x7fff001fef55 = v2417;
    *(uint8_t*)0x7fff001fef54 = v2418;
    *(uint8_t*)0x7fff001fef53 = v2419;
    *(uint8_t*)0x7fff001fef52 = v2420;
    *(uint8_t*)0x7fff001fef51 = v2421;
    *(uint8_t*)0x7fff001fef4f = v2401;
    *(uint8_t*)0x7fff001fef4e = v2402;
    *(uint8_t*)0x7fff001fef4d = v2403;
    *(uint8_t*)0x7fff001fef4c = v2404;
    *(uint8_t*)0x7fff001fef4b = v2405;
    *(uint8_t*)0x7fff001fef4a = v2406;
    *(uint8_t*)0x7fff001fef49 = v2407;
    *(uint128_t*)0x7fff001fef48 = v4284;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t101;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2376;
    *(uint8_t*)0x7fff001fef46 = v2377;
    *(uint8_t*)0x7fff001fef45 = v2378;
    *(uint8_t*)0x7fff001fef44 = v2379;
    *(uint8_t*)0x7fff001fef43 = v2380;
    *(uint8_t*)0x7fff001fef42 = v2381;
    *(uint8_t*)0x7fff001fef41 = v2382;
    *(uint8_t*)0x7fff001fef3f = v2357;
    *(uint8_t*)0x7fff001fef3e = v2358;
    *(uint8_t*)0x7fff001fef3d = v2359;
    *(uint8_t*)0x7fff001fef3c = v2360;
    *(uint8_t*)0x7fff001fef3b = v2361;
    *(uint8_t*)0x7fff001fef3a = v2362;
    *(uint8_t*)0x7fff001fef39 = v2363;
    *(uint128_t*)0x7fff001fef38 = v4315;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t102;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2365;
    *(uint8_t*)0x7fff001fef36 = v2366;
    *(uint8_t*)0x7fff001fef35 = v2367;
    *(uint8_t*)0x7fff001fef34 = v2368;
    *(uint8_t*)0x7fff001fef33 = v2369;
    *(uint8_t*)0x7fff001fef32 = v2370;
    *(uint8_t*)0x7fff001fef31 = v2371;
    *(uint8_t*)0x7fff001fef2f = v2346;
    *(uint8_t*)0x7fff001fef2e = v2347;
    *(uint8_t*)0x7fff001fef2d = v2348;
    *(uint8_t*)0x7fff001fef2c = v2349;
    *(uint8_t*)0x7fff001fef2b = v2350;
    *(uint8_t*)0x7fff001fef2a = v2351;
    *(uint8_t*)0x7fff001fef29 = v2352;
    *(uint128_t*)0x7fff001fef28 = v4346;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t103;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2316;
    *(uint8_t*)0x7fff001fef16 = v2317;
    *(uint8_t*)0x7fff001fef15 = v2318;
    *(uint8_t*)0x7fff001fef14 = v2319;
    *(uint8_t*)0x7fff001fef13 = v2320;
    *(uint8_t*)0x7fff001fef12 = v2321;
    *(uint8_t*)0x7fff001fef11 = v2322;
    *(uint8_t*)0x7fff001fef0f = v2305;
    *(uint8_t*)0x7fff001fef0e = v2306;
    *(uint8_t*)0x7fff001fef0d = v2307;
    *(uint8_t*)0x7fff001fef0c = v2308;
    *(uint8_t*)0x7fff001fef0b = v2309;
    *(uint8_t*)0x7fff001fef0a = v2310;
    *(uint8_t*)0x7fff001fef09 = v2311;
    *(uint128_t*)0x7fff001fef08 = v4407;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t104;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2294;
    *(uint8_t*)0x7fff001fef06 = v2295;
    *(uint8_t*)0x7fff001fef05 = v2296;
    *(uint8_t*)0x7fff001fef04 = v2297;
    *(uint8_t*)0x7fff001fef03 = v2298;
    *(uint8_t*)0x7fff001fef02 = v2299;
    *(uint8_t*)0x7fff001fef01 = v2300;
    *(uint8_t*)0x7fff001feeff = v2275;
    *(uint8_t*)0x7fff001feefe = v2276;
    *(uint8_t*)0x7fff001feefd = v2277;
    *(uint8_t*)0x7fff001feefc = v2278;
    *(uint8_t*)0x7fff001feefb = v2279;
    *(uint8_t*)0x7fff001feefa = v2280;
    *(uint8_t*)0x7fff001feef9 = v2281;
    *(uint128_t*)0x7fff001feef8 = v4438;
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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x7f;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xb6;
    *(uint128_t*)0x7fff001feed8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t105;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2165;
    *(uint8_t*)0x7fff001feec6 = v2166;
    *(uint8_t*)0x7fff001feec5 = v2167;
    *(uint8_t*)0x7fff001feec4 = v2168;
    *(uint8_t*)0x7fff001feec3 = v2169;
    *(uint8_t*)0x7fff001feec2 = v2170;
    *(uint8_t*)0x7fff001feec1 = v2171;
    *(uint8_t*)0x7fff001feebf = v2146;
    *(uint8_t*)0x7fff001feebe = v2147;
    *(uint8_t*)0x7fff001feebd = v2148;
    *(uint8_t*)0x7fff001feebc = v2149;
    *(uint8_t*)0x7fff001feebb = v2150;
    *(uint8_t*)0x7fff001feeba = v2151;
    *(uint8_t*)0x7fff001feeb9 = v2152;
    *(uint128_t*)0x7fff001feeb8 = v4559;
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
    *(uint128_t*)0x7fff001fee98 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t106;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v3763;
    *(uint8_t*)0x7fff001fee8e = v3764;
    *(uint8_t*)0x7fff001fee8d = v3765;
    *(uint8_t*)0x7fff001fee8c = v3766;
    *(uint8_t*)0x7fff001fee8b = v3767;
    *(uint8_t*)0x7fff001fee8a = v3768;
    *(uint8_t*)0x7fff001fee89 = v3769;
    *(uint128_t*)0x7fff001fee88 = v4650;

    // 0x180a2d3a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee88 = v4705;

    // 0x180a2d3b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff020 = v4726;

    // 0x180f682b9: push rbp
    *(uint8_t*)0x7fff001fee77 = t107;
    *(uint8_t*)0x7fff001fee76 = t108;
    *(uint8_t*)0x7fff001fee75 = t109;
    *(uint8_t*)0x7fff001fee74 = t110;
    *(uint8_t*)0x7fff001fee73 = t111;
    *(uint8_t*)0x7fff001fee72 = t112;
    *(uint8_t*)0x7fff001fee71 = t113;
    *(uint64_t*)0x7fff001fee70 = v3860;

    // 0x180f682ea: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x57edbf8abc5862;

    // 0x180f68324: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee67 = 0xd4;
    *(uint8_t*)0x7fff001fee66 = 0x24;
    *(uint8_t*)0x7fff001fee65 = 0xf7;
    *(uint8_t*)0x7fff001fee64 = 0x4f;
    *(uint8_t*)0x7fff001fee63 = 0x80;
    *(uint8_t*)0x7fff001fee62 = 0xf5;
    *(uint8_t*)0x7fff001fee61 = 0x13;
    *(uint64_t*)0x7fff001fee60 = v4789;

    // 0x180f68335: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee57 = 0x4a;
    *(uint8_t*)0x7fff001fee56 = 0xdb;
    *(uint8_t*)0x7fff001fee55 = 0xc5;
    *(uint8_t*)0x7fff001fee54 = 0xd3;
    *(uint8_t*)0x7fff001fee53 = 0xab;
    *(uint8_t*)0x7fff001fee52 = 0x66;
    *(uint8_t*)0x7fff001fee51 = 0x12;
    *(uint64_t*)0x7fff001fee50 = v4883;

    // 0x180f6845d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2b5cf9d69c38e81;

    // 0x180f684b8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v4837;

    // 0x180f684c5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x28;
    *(uint8_t*)0x7fff001fee5e = 0x23;
    *(uint8_t*)0x7fff001fee5d = 0x9a;
    *(uint8_t*)0x7fff001fee5c = 0x70;
    *(uint8_t*)0x7fff001fee5b = 0x32;
    *(uint8_t*)0x7fff001fee5a = 0x4c;
    *(uint8_t*)0x7fff001fee59 = 0x60;
    *(uint64_t*)0x7fff001fee58 = v5361;

    // 0x180f68576: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001fee4f = 0x4a;
    *(uint8_t*)0x7fff001fee4e = 0xdb;
    *(uint8_t*)0x7fff001fee4d = 0xc5;
    *(uint8_t*)0x7fff001fee4c = 0xd3;
    *(uint8_t*)0x7fff001fee4b = 0xab;
    *(uint8_t*)0x7fff001fee4a = 0x66;
    *(uint8_t*)0x7fff001fee49 = 0x12;
    *(uint64_t*)0x7fff001fee48 = v5556;

    // 0x180f68593: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2ab8f11c4d65164a;

    // 0x180f68619: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = 0xf9;
    *(uint8_t*)0x7fff001fee8e = 0xf4;
    *(uint8_t*)0x7fff001fee8d = 0xa0;
    *(uint8_t*)0x7fff001fee8c = 0x55;
    *(uint8_t*)0x7fff001fee8b = 0xc7;
    *(uint8_t*)0x7fff001fee8a = 0x9b;
    *(uint8_t*)0x7fff001fee89 = 0x89;
    *(uint64_t*)0x7fff001fee88 = v5728;

    // 0x180f6861d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = 0x37;
    *(uint8_t*)0x7fff001ff026 = 0x1b;
    *(uint8_t*)0x7fff001ff025 = 0xc5;
    *(uint8_t*)0x7fff001ff024 = 0x44;
    *(uint8_t*)0x7fff001ff023 = 0x5a;
    *(uint8_t*)0x7fff001ff022 = 0x6a;
    *(uint8_t*)0x7fff001ff021 = 0x13;
    *(uint64_t*)0x7fff001ff020 = v5747;

    // 0x180f68635: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x3b;
    *(uint8_t*)0x7fff001ff029 = 0x85;
    *(uint64_t*)0x7fff001ff028 = v5789;

    // 0x1803f0feb: call 0x180390039
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x80;
    *(uint8_t*)0x7fff001fee82 = 0x3f;
    *(uint8_t*)0x7fff001fee81 = 0xf;
    *(uint64_t*)0x7fff001fee80 = 0x1803f0ff0;
```
