# Devirtualized pseudocode — chain driver_140452b32

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140452b32` |
| seed | `0xbe0c9e1272678b2a` |
| insns_emulated | `4000` |
| expected_insns | `14030` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1417dc320` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3672 |
| raw mem_writes | 2023 |
| stmts after lifting | 5695 |
| constant-only writes before fold | 4550 |
| constant-only writes after fold  | 4550 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 3079 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1f82d57cb7f8a114
   rcx = 0xf
   rdx = 0x6d7125697639a5b7
   r12 = 0xffffffffffffffff
   r13 = 0x1
   rsp = 0x7fff001fea80
   rip = 0x1417dc32a
```

## CSE common sub-expressions

```
    t1 = (v3126 - v3053)
    t2 = (v3130 + v3187)
    t3 = (v3163 + v3197)
    t4 = (v3249 - v3055)
    t5 = (v3251 + v3187)
    t6 = (v3197 + v3055)
    t7 = concat(extract<63:8>(v3055), 0x0)
    t8 = extract<63:56>(v2048)
    t9 = extract<55:48>(v2048)
   t10 = extract<47:40>(v2048)
   t11 = extract<39:32>(v2048)
   t12 = extract<31:24>(v2048)
   t13 = extract<23:16>(v2048)
   t14 = extract<15:8>(v2048)
   t15 = extract<63:56>(v2050)
   t16 = extract<55:48>(v2050)
   t17 = extract<47:40>(v2050)
   t18 = extract<39:32>(v2050)
   t19 = extract<31:24>(v2050)
   t20 = extract<23:16>(v2050)
   t21 = extract<15:8>(v2050)
   t22 = extract<63:56>(v2054)
   t23 = extract<55:48>(v2054)
   t24 = extract<47:40>(v2054)
   t25 = extract<39:32>(v2054)
   t26 = extract<31:24>(v2054)
   t27 = extract<23:16>(v2054)
   t28 = extract<15:8>(v2054)
   t29 = extract<63:56>(v2058)
   t30 = extract<55:48>(v2058)
   t31 = extract<47:40>(v2058)
   t32 = extract<39:32>(v2058)
   t33 = extract<31:24>(v2058)
   t34 = extract<23:16>(v2058)
   t35 = extract<15:8>(v2058)
   t36 = extract<63:56>(v2056)
   t37 = extract<55:48>(v2056)
   t38 = extract<47:40>(v2056)
   t39 = extract<39:32>(v2056)
   t40 = extract<31:24>(v2056)
   t41 = extract<23:16>(v2056)
   t42 = extract<15:8>(v2056)
   t43 = extract<63:56>(v2051)
   t44 = extract<55:48>(v2051)
   t45 = extract<47:40>(v2051)
   t46 = extract<39:32>(v2051)
   t47 = extract<31:24>(v2051)
   t48 = extract<23:16>(v2051)
   t49 = extract<15:8>(v2051)
   t50 = extract<63:56>(v2053)
   t51 = extract<55:48>(v2053)
   t52 = extract<47:40>(v2053)
   t53 = extract<39:32>(v2053)
   t54 = extract<31:24>(v2053)
   t55 = extract<23:16>(v2053)
   t56 = extract<15:8>(v2053)
   t57 = extract<63:56>(v2055)
   t58 = extract<55:48>(v2055)
   t59 = extract<47:40>(v2055)
   t60 = extract<39:32>(v2055)
   t61 = extract<31:24>(v2055)
   t62 = extract<23:16>(v2055)
   t63 = extract<15:8>(v2055)
   t64 = extract<63:56>(v2057)
   t65 = extract<55:48>(v2057)
   t66 = extract<47:40>(v2057)
   t67 = extract<39:32>(v2057)
   t68 = extract<31:24>(v2057)
   t69 = extract<23:16>(v2057)
   t70 = extract<15:8>(v2057)
   t71 = extract<63:56>(v2403)
   t72 = extract<55:48>(v2403)
   t73 = extract<47:40>(v2403)
   t74 = extract<39:32>(v2403)
   t75 = extract<31:24>(v2403)
   t76 = extract<23:16>(v2403)
   t77 = extract<15:8>(v2403)
   t78 = extract<63:56>(v2059)
   t79 = extract<55:48>(v2059)
   t80 = extract<47:40>(v2059)
   t81 = extract<39:32>(v2059)
   t82 = extract<31:24>(v2059)
   t83 = extract<23:16>(v2059)
   t84 = extract<15:8>(v2059)
   t85 = extract<63:56>(v2049)
   t86 = extract<55:48>(v2049)
   t87 = extract<47:40>(v2049)
   t88 = extract<39:32>(v2049)
   t89 = extract<31:24>(v2049)
   t90 = extract<23:16>(v2049)
   t91 = extract<15:8>(v2049)
   t92 = extract<63:56>(v3025)
   t93 = extract<55:48>(v3025)
   t94 = extract<47:40>(v3025)
   t95 = extract<39:32>(v3025)
   t96 = extract<31:24>(v3025)
   t97 = extract<23:16>(v3025)
   t98 = extract<15:8>(v3025)
   t99 = extract<63:56>(v3053)
  t100 = extract<55:48>(v3053)
  t101 = extract<47:40>(v3053)
  t102 = extract<39:32>(v3053)
  t103 = extract<31:24>(v3053)
  t104 = extract<23:16>(v3053)
  t105 = extract<15:8>(v3053)
  t106 = extract<63:56>(v3055)
  t107 = extract<55:48>(v3055)
  t108 = extract<47:40>(v3055)
  t109 = extract<39:32>(v3055)
  t110 = extract<31:24>(v3055)
  t111 = extract<23:16>(v3055)
  t112 = extract<15:8>(v3055)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422f2e62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417d86b1: mov rbp, rsp
    rbp = v2783;

    // 0x1417d86b4: sub rsp, 0x3b0
    rsp = 0x7fff001fea80;

    // 0x1417d86bb: mov r11, r12
    r11 = v2673;

    // 0x1417d86ca: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1417d86d5: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x1417d86dd: mov r10, qword ptr [r11 + 0x1a0]
    r10 = v2744;

    // 0x1417d8704: mov r13, rsi
    r13 = v2863;

    // 0x1417d8730: mov r8, rsi
    r8 = v2910;

    // 0x1417d8741: mov rax, rcx
    rax = v2925;

    // 0x1417d8744: mov r9, rcx
    r9 = v2925;

    // 0x1417d874a: mov rcx, rax
    rcx = v2931;

    // 0x1417d8774: add rdx, rsi
    rdx = v2974;

    // 0x1417d8789: mov rsi, qword ptr [r11 + 0x88]
    rsi = v2058;

    // 0x1417d8797: mov r15, qword ptr [r11 + 0xa8]
    r15 = v2315;

    // 0x1417d87a5: mov r14, qword ptr [r11 + 0xf0]
    r14 = v2406;

    // 0x1417d87ac: mov rdi, qword ptr [r11 + 0x150]
    rdi = v2403;

    // 0x1417d87b3: mov rbx, qword ptr [r11 + 0x158]
    rbx = v2059;

    // 0x1417d87f2: mov rsi, qword ptr [r11 + 0x198]
    rsi = v2729;

    // 0x1417d880f: mov rsi, r9
    rsi = v2929;

    // 0x1417d8812: mov r11, r9
    r11 = v2929;

    // 0x1417d8815: sub rsi, rdi
    rsi = t1;

    // 0x1417d8818: mov rdx, rcx
    rdx = v2968;

    // 0x1417d8824: mov r9, rdi
    r9 = v3053;

    // 0x1417d8855: add rsi, rdx
    rsi = t2;

    // 0x1417d886b: add r9, r8
    r9 = t3;

    // 0x1417d8872: mov rsi, r11
    rsi = v3128;

    // 0x1417d8875: sub rsi, rbx
    rsi = t4;

    // 0x1417d8878: mov rdi, rcx
    rdi = v2968;

    // 0x1417d888b: add rsi, rdx
    rsi = t5;

    // 0x1417d8892: add r8, rbx
    r8 = t6;

    // 0x1417d88c5: add rdx, rsi
    rdx = v3353;

    // 0x1417d88d2: movdqu xmm2, xmmword ptr [rax + rdx]
    zmm2 = 0xca190987;

    // 0x1417d88fa: mov rax, rcx
    rax = v3377;

    // 0x1417d890d: mov rdx, rdi
    rdx = v3420;

    // 0x1417d8917: mov rdx, rcx
    rdx = v3377;

    // 0x1417d8924: sete bl
    rbx = t7;

    // 0x1417d898e: mov r9, rdi
    r9 = v3580;

    // 0x1417d899e: sete bl
    rbx = t7;

    // 0x1417d89da: mov r9, rdi
    r9 = v3697;

    // 0x1417d89ea: sete bl
    rbx = t7;

    // 0x1417d8a2c: mov rdi, rax
    rdi = v3825;

    // 0x1417d8a56: mov rdi, r14
    rdi = v3051;

    // 0x1417d8a59: xor rdi, rdx
    rdi = v3889;

    // 0x1417d8a60: mov rcx, rdi
    rcx = v3900;

    // 0x1417d8a67: mov rsi, rdi
    rsi = v3900;

    // 0x1417d8a77: mov rbx, r9
    rbx = v3937;

    // 0x1417d8a8b: mov rdi, r14
    rdi = v3051;

    // 0x1417d8a8e: xor rdi, rdx
    rdi = v3958;

    // 0x1417d8a95: mov rcx, rdi
    rcx = v3969;

    // 0x1417d8a9c: mov rax, rdi
    rax = v3969;

    // 0x1417d8aba: mov r9, r14
    r9 = v3051;

    // 0x1417d8abd: xor r9, r8
    r9 = v4016;

    // 0x1417d8ac4: mov rcx, r9
    rcx = v4027;

    // 0x1417d8acb: mov rdi, r9
    rdi = v4027;

    // 0x1417d8af6: mov r8, r14
    r8 = v3051;

    // 0x1417d8b00: xor r8, rsi
    r8 = v4084;

    // 0x1417d8b07: mov rcx, r8
    rcx = v4106;

    // 0x1417d8b0e: mov r9, r8
    r9 = v4106;

    // 0x1417d8b5a: mov r8, r14
    r8 = v3051;

    // 0x1417d8b5d: xor r8, rdi
    r8 = v4202;

    // 0x1417d8b64: mov rcx, r8
    rcx = v4213;

    // 0x1417d8b6b: mov r9, r8
    r9 = v4213;

    // 0x1417d8ba4: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x1417d8bae: mov rax, rsi
    rax = v4298;

    // 0x1417d8bb5: mov rcx, rax
    rcx = v4302;

    // 0x1417d8bc4: mov rax, rsi
    rax = v4298;

    // 0x1417d8bdf: mov rcx, rsi
    rcx = v4298;

    // 0x1417d8bfe: mov rax, rsi
    rax = v4298;

    // 0x1417d8c10: or rdi, rax
    rdi = v4434;

    // 0x1417d8c13: mov rax, rsi
    rax = v4298;

    // 0x1417d8c16: mov rbx, rsi
    rbx = v4298;

    // 0x1417d8c35: or rdi, rax
    rdi = v4470;

    // 0x1417d8c38: mov rax, rsi
    rax = v4298;

    // 0x1417d8c57: or rdi, rax
    rdi = v4513;

    // 0x1417d8c5a: mov rax, r8
    rax = v4322;

    // 0x1417d8c5d: mov r15, r8
    r15 = v4322;

    // 0x1417d8c68: mov r14, rax
    r14 = v4551;

    // 0x1417d8c7c: or rdi, rax
    rdi = v4560;

    // 0x1417d8c89: mov rdx, rdi
    rdx = v4576;

    // 0x1417d8c93: xor rdx, rax
    rdx = v4583;

    // 0x1417d8c9a: mov rcx, rdx
    rcx = v4605;

    // 0x1417d8ca1: mov r9, rdx
    r9 = v4605;

    // 0x1417d8cb5: xor rdi, rsi
    rdi = v4634;

    // 0x1417d8cbc: mov rcx, rdi
    rcx = v4643;

    // 0x1417d8cc3: mov r8, rdi
    r8 = v4643;

    // 0x1417d8ce2: mov rcx, r15
    rcx = v4538;

    // 0x1417d8cf0: mov r13, rbx
    r13 = v4450;

    // 0x1417d8cfa: mov rax, rbx
    rax = v4450;

    // 0x1417d8d14: mov rax, rbx
    rax = v4450;

    // 0x1417d8d5b: mov rax, rbx
    rax = v4886;

    // 0x1417d8d62: or r13, rax
    r13 = v4890;

    // 0x1417d8d65: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x7b5e5ba4ef0feba87b5e5ba4ef0feba8;

    // 0x1417d8d6a: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x7b5e5ba4ef0feba87b5e5ba4ef0feba8;

    // 0x1417d8d6f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2835;

    // 0x1417d8d8c: sub rdx, r12
    rdx = v4937;

    // 0x1417d8d96: imul rdx, rax
    rdx = v4947;

    // 0x1417d8ded: mov r9, rdx
    r9 = v5032;

    // 0x1417d8e48: or r13, rsi
    r13 = v5211;

    // 0x1417d8ebf: or r13, rax
    r13 = v5409;

    // 0x1417d8ec2: mov rax, r9
    rax = v5085;

    // 0x1417d8ec9: mov rsi, r11
    rsi = v5050;

    // 0x1417d8ed6: mov rax, rdi
    rax = v5458;

    // 0x1417d8eea: or r13, rax
    r13 = v5462;

    // 0x1417d8ef4: mov rdx, r9
    rdx = v5085;

    // 0x1417d8efb: mov rax, r11
    rax = v5050;

    // 0x1417d8f3f: or r13, rdi
    r13 = v5594;

    // 0x1417d8f4a: mov rdi, r9
    rdi = v5085;

    // 0x1417d8f51: mov r8, r11
    r8 = v5050;

    // 0x1417d8f9b: or r13, rax
    r13 = v5760;

    // 0x1417d8faf: mov rax, rsi
    rax = v5809;

    // 0x1417d8fc3: or r13, rax
    r13 = v5813;

    // 0x1417d9013: or r13, rdi
    r13 = v5945;

    // 0x1417d906c: or r13, rax
    r13 = v6111;

    // 0x1417d906f: mov rcx, r15
    rcx = v4856;

    // 0x1417d9076: mov rax, r10
    rax = v4867;

    // 0x1417d9084: mov rcx, rdx
    rcx = v6162;

    // 0x1417d9087: mov rsi, rdx
    rsi = v6162;

    // 0x1417d909b: or r13, rcx
    r13 = v6168;

    // 0x1417d909e: mov rcx, r9
    rcx = v5085;

    // 0x1417d90af: mov rcx, r11
    rcx = v5050;

    // 0x1417d90bc: mov rcx, r9
    rcx = v5085;

    // 0x1417d90bf: mov r14, r9
    r14 = v5085;

    // 0x1417d90ca: mov rcx, r15
    rcx = v4856;

    // 0x1417d90cd: mov r9, r15
    r9 = v4856;

    // 0x1417d90dd: mov rdi, r11
    rdi = v5050;

    // 0x1417d90eb: mov r15, r10
    r15 = v4867;

    // 0x1417d912b: or r13, rsi
    r13 = v6402;

    // 0x1417d9137: mov rsi, r14
    rsi = v6248;

    // 0x1417d9145: mov rsi, r9
    rsi = v6270;

    // 0x1417d914c: mov r8, r11
    r8 = v5050;

    // 0x1417d9157: mov r8, r15
    r8 = v6319;

    // 0x1417d91a8: or r13, rax
    r13 = v6605;

    // 0x1417d91b5: mov rdx, r13
    rdx = v6621;

    // 0x1417d91bc: xor rdx, rax
    rdx = v6628;

    // 0x1417d91c3: mov rcx, rdx
    rcx = v6650;

    // 0x1417d91ca: mov rsi, rdx
    rsi = v6650;

    // 0x1417d91ec: xor r13, rax
    r13 = v6701;

    // 0x1417d91f3: mov rcx, r13
    rcx = v6710;

    // 0x1417d91fa: mov rdi, r13
    rdi = v6710;

    // 0x1417d9215: mov rax, qword ptr [rbp - 0x18]
    rax = v3298;

    // 0x1417d921e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4322;

    // 0x1417d9231: mov r9, rax
    r9 = v6768;

    // 0x1417d9239: mov r10, rdx
    r10 = v6779;

    // 0x1417d92d8: mov rdx, r11
    rdx = v5050;

    // 0x1417d92e4: mov rax, r14
    rax = v6248;

    // 0x1417d932d: mov r10, r11
    r10 = v5050;

    // 0x1417d9334: mov r12, r14
    r12 = v6248;

    // 0x1417d9377: mov rax, r15
    rax = v6319;

    // 0x1417d937e: mov r10, qword ptr [rbp - 8]
    r10 = v4856;

    // 0x1417d9382: mov rdx, r10
    rdx = v7400;

    // 0x1417d939e: mov r13, r11
    r13 = v5050;

    // 0x1417d93a1: mov rax, r11
    rax = v5050;

    // 0x1417d93ac: mov rax, r14
    rax = v6248;

    // 0x1417d93bf: mov rax, r11
    rax = v5050;

    // 0x1417d93ca: mov rax, r15
    rax = v6319;

    // 0x1417d93cd: mov r11, r15
    r11 = v6319;

    // 0x1417d93d4: mov rcx, r14
    rcx = v6248;

    // 0x1417d93d7: mov r15, r14
    r15 = v6248;

    // 0x1417d93e5: mov rcx, r10
    rcx = v7400;

    // 0x1417d9425: mov rsi, r13
    rsi = v7446;

    // 0x1417d9433: mov rdi, r11
    rdi = v7525;

    // 0x1417d943a: mov rsi, r14
    rsi = v6248;

    // 0x1417d9448: mov r8, r10
    r8 = v7400;

    // 0x1417d9490: mov r8, r10
    r8 = v7400;

    // 0x1417d9493: mov rcx, r10
    rcx = v7400;

    // 0x1417d949a: mov r10, r11
    r10 = v7525;

    // 0x1417d949d: mov rax, r11
    rax = v7525;

    // 0x1417d94c1: mov rcx, r14
    rcx = v6248;

    // 0x1417d94c9: mov r11, r8
    r11 = v7858;

    // 0x1417d94d3: mov rdx, r13
    rdx = v7446;

    // 0x1417d9521: mov rdi, r11
    rdi = v7935;

    // 0x1417d9570: mov rax, r13
    rax = v7446;

    // 0x1417d9577: mov rdi, r15
    rdi = v7536;

    // 0x1417d9584: mov rax, rsi
    rax = v8240;

    // 0x1417d958b: or r9, rax
    r9 = v8244;

    // 0x1417d9595: mov rdx, r13
    rdx = v7446;

    // 0x1417d959c: mov rax, r15
    rax = v7536;

    // 0x1417d95e0: or r9, rdi
    r9 = v8367;

    // 0x1417d95e7: mov rdi, r13
    rdi = v7446;

    // 0x1417d95ee: mov r8, r15
    r8 = v7536;

    // 0x1417d963c: or r9, rax
    r9 = v8533;

    // 0x1417d963f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3298;

    // 0x1417d9645: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4322;

    // 0x1417d9650: mov rax, r8
    rax = v8570;

    // 0x1417d9664: or r9, rax
    r9 = v8574;

    // 0x1417d9672: mov r11, rdx
    r11 = v8556;

    // 0x1417d967f: mov r14, rsi
    r14 = v8560;

    // 0x1417d96c2: or r9, rsi
    r9 = v8723;

    // 0x1417d971c: or r9, rax
    r9 = v8874;

    // 0x1417d9728: mov rax, rcx
    rax = v8907;

    // 0x1417d972b: mov rsi, rcx
    rsi = v8907;

    // 0x1417d973f: or r9, rax
    r9 = v8913;

    // 0x1417d9799: or r9, rsi
    r9 = v9058;

    // 0x1417d97ef: or r9, rax
    r9 = v9222;

    // 0x1417d97f2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6193;

    // 0x1417d97f9: mov rax, qword ptr [rbp - 0x60]
    rax = v6220;

    // 0x1417d9803: mov rax, rcx
    rax = v9257;

    // 0x1417d9817: or r9, rax
    r9 = v9261;

    // 0x1417d981a: mov rax, rsi
    rax = v9245;

    // 0x1417d9835: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6301;

    // 0x1417d9841: mov r8, rsi
    r8 = v9340;

    // 0x1417d9844: mov r10, qword ptr [rbp - 0x58]
    r10 = v6250;

    // 0x1417d9868: or r9, rsi
    r9 = v9383;

    // 0x1417d986e: mov rsi, r10
    rsi = v9352;

    // 0x1417d98bf: or r9, rax
    r9 = v9533;

    // 0x1417d98cc: mov rdx, r9
    rdx = v9549;

    // 0x1417d98cf: xor rdx, rax
    rdx = v9556;

    // 0x1417d98d6: mov rcx, rdx
    rcx = v9567;

    // 0x1417d98dd: mov r12, rdx
    r12 = v9567;

    // 0x1417d98f4: mov rsi, r9
    rsi = v9549;

    // 0x1417d98f7: xor rsi, rdx
    rsi = v9603;

    // 0x1417d98fe: mov rcx, rsi
    rcx = v9614;

    // 0x1417d9905: mov rdi, rsi
    rdi = v9614;

    // 0x1417d9927: mov r15, qword ptr [rbp - 8]
    r15 = v4856;

    // 0x1417d992b: mov rax, r15
    rax = v9682;

    // 0x1417d9937: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v7869;

    // 0x1417d993e: mov rsi, r8
    rsi = v9702;

    // 0x1417d994b: mov rcx, r15
    rcx = v9682;

    // 0x1417d994e: mov r14, r15
    r14 = v9682;

    // 0x1417d995b: mov rdx, r8
    rdx = v9702;

    // 0x1417d995e: mov r15, r8
    r15 = v9702;

    // 0x1417d998d: mov rax, r14
    rax = v9731;

    // 0x1417d9994: mov r11, r15
    r11 = v9751;

    // 0x1417d9a9e: mov r14, qword ptr [rbp - 0x10]
    r14 = v4322;

    // 0x1417d9aa8: mov r8, qword ptr [rbp - 0x18]
    r8 = v3298;

    // 0x1417d9ad8: mov r13, r8
    r13 = v10314;

    // 0x1417d9b68: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7450;

    // 0x1417d9b6e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7470;

    // 0x1417d9b8e: mov r10, qword ptr [rbp - 0x70]
    r10 = v7505;

    // 0x1417d9bb6: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7538;

    // 0x1417d9bda: mov rdi, r10
    rdi = v10777;

    // 0x1417d9c29: mov rcx, qword ptr [rbp - 8]
    rcx = v4856;

    // 0x1417d9c3e: mov rax, rsi
    rax = v10967;

    // 0x1417d9c45: or rdx, rax
    rdx = v10971;

    // 0x1417d9c4f: mov r10, rcx
    r10 = v10939;

    // 0x1417d9c52: mov r8, rcx
    r8 = v10939;

    // 0x1417d9c59: mov rcx, r15
    rcx = v9751;

    // 0x1417d9c9e: or rdx, rdi
    rdx = v11105;

    // 0x1417d9caa: mov rdi, r8
    rdi = v11002;

    // 0x1417d9cb1: mov r8, r15
    r8 = v9751;

    // 0x1417d9d02: or rdx, rax
    rdx = v11271;

    // 0x1417d9d0b: mov r8, r13
    r8 = v10388;

    // 0x1417d9d1a: mov rax, rsi
    rax = v11313;

    // 0x1417d9d2e: or rdx, rax
    rdx = v11317;

    // 0x1417d9d38: mov r11, r14
    r11 = v10303;

    // 0x1417d9d83: or rdx, rdi
    rdx = v11458;

    // 0x1417d9de3: or rdx, rax
    rdx = v11622;

    // 0x1417d9df9: mov rax, rdi
    rax = v11650;

    // 0x1417d9e0d: or rdx, rax
    rdx = v11654;

    // 0x1417d9e66: or rdx, rdi
    rdx = v11790;

    // 0x1417d9ec6: or rdx, rax
    rdx = v11929;

    // 0x1417d9ecc: mov r10, qword ptr [rbp - 8]
    r10 = v4856;

    // 0x1417d9ed6: mov rax, rsi
    rax = v11955;

    // 0x1417d9ed9: mov rdi, rsi
    rdi = v11955;

    // 0x1417d9eed: or rdx, rax
    rdx = v11961;

    // 0x1417d9eff: mov r8, r15
    r8 = v9751;

    // 0x1417d9f4e: or rdx, rdi
    rdx = v12117;

    // 0x1417d9fa5: or rdx, rax
    rdx = v12266;

    // 0x1417d9fb2: mov rsi, rdx
    rsi = v12273;

    // 0x1417d9fb5: xor rsi, rax
    rsi = v12280;

    // 0x1417d9fbc: mov rcx, rsi
    rcx = v12291;

    // 0x1417d9fc3: mov r8, rsi
    r8 = v12291;

    // 0x1417d9fde: mov rsi, rdx
    rsi = v12273;

    // 0x1417d9fe1: xor rsi, rax
    rsi = v12331;

    // 0x1417d9fe8: mov rcx, rsi
    rcx = v12342;

    // 0x1417d9fef: mov rdi, rsi
    rdi = v12342;

    // 0x1417da01a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4955;

    // 0x1417da01e: add rcx, qword ptr [rbp - 0xe0]
    rcx = v12426;

    // 0x1417da029: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4990;

    // 0x1417da03d: mov rbx, r13
    rbx = v10388;

    // 0x1417da047: mov rcx, rbx
    rcx = v12468;

    // 0x1417da04e: mov r11, rbx
    r11 = v12468;

    // 0x1417da076: mov rsi, r13
    rsi = v10388;

    // 0x1417da080: mov rcx, rsi
    rcx = v12529;

    // 0x1417da087: mov rbx, rsi
    rbx = v12529;

    // 0x1417da0a5: mov r14, r13
    r14 = v10388;

    // 0x1417da0af: mov rcx, r14
    rcx = v12587;

    // 0x1417da0b6: mov r15, r14
    r15 = v12587;

    // 0x1417da0fd: mov rdi, r13
    rdi = v10388;

    // 0x1417da107: mov rcx, rdi
    rcx = v12691;

    // 0x1417da10e: mov r14, rdi
    r14 = v12691;

    // 0x1417da149: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4576;

    // 0x1417da150: mov r11, r14
    r11 = v12776;

    // 0x1417da153: xor r11, rsi
    r11 = v12774;

    // 0x1417da15a: mov rcx, r11
    rcx = v12787;

    // 0x1417da161: mov rbx, r11
    rbx = v12787;

    // 0x1417da178: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4679;

    // 0x1417da1b0: mov rsi, r14
    rsi = v12776;

    // 0x1417da1b3: xor rsi, rax
    rsi = v12890;

    // 0x1417da1ba: mov rcx, rsi
    rcx = v12901;

    // 0x1417da1c1: mov r11, rsi
    r11 = v12901;

    // 0x1417da204: mov rsi, r14
    rsi = v12776;

    // 0x1417da207: xor rsi, rax
    rsi = v12996;

    // 0x1417da20e: mov rcx, rsi
    rcx = v13007;

    // 0x1417da211: mov rbx, rsi
    rbx = v13007;

    // 0x1417da257: mov r15, qword ptr [rbp - 0x50]
    r15 = v6621;

    // 0x1417da25b: mov rsi, r15
    rsi = v13104;

    // 0x1417da25e: xor rsi, rax
    rsi = v13102;

    // 0x1417da265: mov rcx, rsi
    rcx = v13115;

    // 0x1417da26c: mov rbx, rsi
    rbx = v13115;

    // 0x1417da283: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6686;

    // 0x1417da2bb: mov rsi, r15
    rsi = v13104;

    // 0x1417da2be: xor rsi, rax
    rsi = v13226;

    // 0x1417da2c5: mov rcx, rsi
    rcx = v13237;

    // 0x1417da2cc: mov rbx, rsi
    rbx = v13237;

    // 0x1417da314: mov rbx, r15
    rbx = v13104;

    // 0x1417da317: xor rbx, rax
    rbx = v13339;

    // 0x1417da31e: mov rcx, rbx
    rcx = v13350;

    // 0x1417da325: mov rsi, rbx
    rsi = v13350;

    // 0x1417da367: mov rsi, r9
    rsi = v9549;

    // 0x1417da36a: xor rsi, rax
    rsi = v13445;

    // 0x1417da371: mov rcx, rsi
    rcx = v13456;

    // 0x1417da378: mov r14, rsi
    r14 = v13456;

    // 0x1417da37f: shr r14, cl
    r14 = v13471;

    // 0x1417da391: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9654;

    // 0x1417da3c5: mov rsi, r9
    rsi = v9549;

    // 0x1417da3c8: xor rsi, rax
    rsi = v13571;

    // 0x1417da3cf: mov rcx, rsi
    rcx = v13582;

    // 0x1417da3d6: mov r11, rsi
    r11 = v13582;

    // 0x1417da41c: xor r9, rax
    r9 = v13677;

    // 0x1417da423: mov rcx, r9
    rcx = v13686;

    // 0x1417da42a: mov rsi, r9
    rsi = v13686;

    // 0x1417da472: mov rsi, rdx
    rsi = v12273;

    // 0x1417da475: xor rsi, rax
    rsi = v13781;

    // 0x1417da47c: mov rcx, rsi
    rcx = v13792;

    // 0x1417da483: mov r9, rsi
    r9 = v13792;

    // 0x1417da4c6: mov rsi, rdx
    rsi = v12273;

    // 0x1417da4c9: xor rsi, rax
    rsi = v13887;

    // 0x1417da4d0: mov rcx, rsi
    rcx = v13898;

    // 0x1417da4d7: mov r9, rsi
    r9 = v13898;

    // 0x1417da51d: xor rdx, rax
    rdx = v13993;

    // 0x1417da524: mov rcx, rdx
    rcx = v14002;

    // 0x1417da52b: mov rsi, rdx
    rsi = v14002;

    // 0x1417da53c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3516;

    // 0x1417da540: mov r9, qword ptr [rbp - 0x78]
    r9 = v3535;

    // 0x1417da563: mov rax, qword ptr [rbp - 0x48]
    rax = v3654;

    // 0x1417da567: mov r8, qword ptr [rax + rcx]
    r8 = v14033;

    // 0x1417da586: mov rsi, r8
    rsi = v14092;

    // 0x1417da590: mov rcx, rsi
    rcx = v14127;

    // 0x1417da597: mov rax, rsi
    rax = v14127;

    // 0x1417da5b2: mov rsi, r8
    rsi = v14092;

    // 0x1417da5b5: mov r9, r8
    r9 = v14092;

    // 0x1417da5bf: mov rcx, rsi
    rcx = v14180;

    // 0x1417da5c6: mov r8, rsi
    r8 = v14180;

    // 0x1417da5f1: mov r8, r9
    r8 = v14171;

    // 0x1417da5f4: mov r15, r9
    r15 = v14171;

    // 0x1417da5fe: mov rcx, r8
    rcx = v14249;

    // 0x1417da605: mov r9, r8
    r9 = v14249;

    // 0x1417da641: imul r10, rdx
    r10 = v12636;

    // 0x1417da645: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2835;

    // 0x1417da64b: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v2865;

    // 0x1417da655: mov r12, qword ptr [rbp - 0x20]
    r12 = v12428;

    // 0x1417da685: mov r8, r15
    r8 = v14240;

    // 0x1417da696: mov rcx, r8
    rcx = v14441;

    // 0x1417da69d: mov r9, r8
    r9 = v14441;

    // 0x1417da6c7: mov rdi, rsi
    rdi = v14512;

    // 0x1417da6d4: mov r8, r15
    r8 = v14240;

    // 0x1417da6de: mov rcx, r8
    rcx = v14527;

    // 0x1417da6e5: mov r9, r8
    r9 = v14527;

    // 0x1417da6ec: shr r9, cl
    r9 = v14542;

    // 0x1417da709: mov rax, r9
    rax = v14587;

    // 0x1417da712: sub rax, rdx
    rax = v14615;

    // 0x1417da729: add r14, rdx
    r14 = v14641;

    // 0x1417da72c: mov rax, qword ptr [rbp - 0x1f0]
    rax = v8710;

    // 0x1417da73c: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v8861;

    // 0x1417da75b: mov r8, rax
    r8 = v14701;

    // 0x1417da75e: xor r8, rdi
    r8 = v14703;

    // 0x1417da765: mov rcx, r8
    rcx = v14714;

    // 0x1417da76c: mov rdx, r8
    rdx = v14714;

    // 0x1417da783: add r14, rsi
    r14 = v14745;

    // 0x1417da79b: mov r8, rax
    r8 = v14701;

    // 0x1417da79e: xor r8, rsi
    r8 = v14783;

    // 0x1417da7a5: mov rcx, r8
    rcx = v14794;

    // 0x1417da7ac: mov rdi, r8
    rdi = v14794;

    // 0x1417da7ca: mov r9, rax
    r9 = v14701;

    // 0x1417da7cd: xor r9, r8
    r9 = v14841;

    // 0x1417da7d4: mov rcx, r9
    rcx = v14852;

    // 0x1417da7db: mov rsi, r9
    rsi = v14852;

    // 0x1417da806: xor rax, rdi
    rax = v14908;

    // 0x1417da80d: mov rcx, rax
    rcx = v14917;

    // 0x1417da814: mov r8, rax
    r8 = v14917;

    // 0x1417da82b: or rcx, r11
    rcx = v14883;

    // 0x1417da845: or rax, rcx
    rax = v14955;

    // 0x1417da875: mov r8, rdx
    r8 = v15038;

    // 0x1417da878: xor r8, rdi
    r8 = v15040;

    // 0x1417da87f: mov rcx, r8
    rcx = v15051;

    // 0x1417da886: mov rsi, r8
    rsi = v15051;

    // 0x1417da89d: mov r11, rdx
    r11 = v15038;

    // 0x1417da8a0: xor r11, r9
    r11 = v15087;

    // 0x1417da8a7: mov rcx, r11
    rcx = v15098;

    // 0x1417da8ae: mov r8, r11
    r8 = v15098;

    // 0x1417da8d0: mov r9, rdx
    r9 = v15038;

    // 0x1417da8d3: xor r9, rdi
    r9 = v15149;

    // 0x1417da8da: mov rcx, r9
    rcx = v15160;

    // 0x1417da8e1: mov r11, r9
    r11 = v15160;

    // 0x1417da90f: or rdi, rcx
    rdi = v15191;

    // 0x1417da91c: xor rdx, r8
    rdx = v15232;

    // 0x1417da923: mov rcx, rdx
    rcx = v15241;

    // 0x1417da92a: mov r9, rdx
    r9 = v15241;

    // 0x1417da94f: or rcx, rdi
    rcx = v15225;

    // 0x1417da96a: mov rdx, qword ptr [rbp - 0x210]
    rdx = v7106;

    // 0x1417da971: mov rax, rdx
    rax = v15340;

    // 0x1417da974: xor rax, rdi
    rax = v15338;

    // 0x1417da97b: mov rcx, rax
    rcx = v15351;

    // 0x1417da982: mov rsi, rax
    rsi = v15351;

    // 0x1417da999: mov r9, rdx
    r9 = v15340;

    // 0x1417da99c: xor r9, r8
    r9 = v15387;

    // 0x1417da9a3: mov rcx, r9
    rcx = v15398;

    // 0x1417da9aa: mov rax, r9
    rax = v15398;

    // 0x1417da9cc: mov r8, rdx
    r8 = v15340;

    // 0x1417da9cf: xor r8, rdi
    r8 = v15449;

    // 0x1417da9d6: mov rcx, r8
    rcx = v15460;

    // 0x1417da9dd: mov r9, r8
    r9 = v15460;

    // 0x1417daa0b: or rsi, rcx
    rsi = v15491;

    // 0x1417daa18: xor rdx, rdi
    rdx = v15532;

    // 0x1417daa1f: mov rcx, rdx
    rcx = v15541;

    // 0x1417daa26: mov r8, rdx
    r8 = v15541;

    // 0x1417daa49: or rax, rsi
    rax = v15525;

    // 0x1417daa5d: mov rax, qword ptr [rbp - 0x1d8]
    rax = v11445;

    // 0x1417daa6d: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v11609;

    // 0x1417daa88: mov r8, rax
    r8 = v15677;

    // 0x1417daa8b: xor r8, rdi
    r8 = v15679;

    // 0x1417daa92: mov rcx, r8
    rcx = v15690;

    // 0x1417daa99: mov rsi, r8
    rsi = v15690;

    // 0x1417daaad: mov r10, rax
    r10 = v15677;

    // 0x1417daab0: xor r10, r9
    r10 = v15719;

    // 0x1417daab7: mov rcx, r10
    rcx = v15730;

    // 0x1417daabe: mov r11, r10
    r11 = v15730;

    // 0x1417daaf0: mov r9, rax
    r9 = v15677;

    // 0x1417daaf3: xor r9, rdi
    r9 = v15797;

    // 0x1417daafa: mov rcx, r9
    rcx = v15808;

    // 0x1417dab01: mov r10, r9
    r10 = v15808;

    // 0x1417dab22: or rdi, r8
    rdi = v15790;

    // 0x1417dab2f: xor rax, r8
    rax = v15871;

    // 0x1417dab36: mov rcx, rax
    rcx = v15880;

    // 0x1417dab3d: mov r9, rax
    r9 = v15880;

    // 0x1417dab60: or rax, rdi
    rax = v15864;

    // 0x1417dab74: mov r11, qword ptr [rbp - 0x250]
    r11 = v4707;

    // 0x1417dab8d: mov r8, r11
    r8 = v15980;

    // 0x1417dab90: xor r8, rdi
    r8 = v15987;

    // 0x1417dab97: mov rcx, r8
    rcx = v15998;

    // 0x1417dab9e: mov rsi, r8
    rsi = v15998;

    // 0x1417dabb2: mov r10, r11
    r10 = v15980;

    // 0x1417dabb5: xor r10, r9
    r10 = v16027;

    // 0x1417dabbc: mov rcx, r10
    rcx = v16038;

    // 0x1417dabc3: mov rax, r10
    rax = v16038;

    // 0x1417dabf5: mov r8, r11
    r8 = v15980;

    // 0x1417dabf8: xor r8, rsi
    r8 = v16105;

    // 0x1417dabff: mov rcx, r8
    rcx = v16116;

    // 0x1417dac06: mov r9, r8
    r9 = v16116;

    // 0x1417dac27: or rsi, rdi
    rsi = v16098;

    // 0x1417dac34: mov r9, r11
    r9 = v15980;

    // 0x1417dac37: xor r9, rdi
    r9 = v16179;

    // 0x1417dac3e: mov rcx, r9
    rcx = v16190;

    // 0x1417dac45: mov r8, r9
    r8 = v16190;

    // 0x1417dac68: or rax, rsi
    rax = v16172;

    // 0x1417dac81: mov r10, qword ptr [rbp - 0x258]
    r10 = v4972;

    // 0x1417dac88: mov rax, r10
    rax = v16286;

    // 0x1417dac8b: xor rax, rdi
    rax = v16284;

    // 0x1417dac92: mov rcx, rax
    rcx = v16297;

    // 0x1417dac99: mov rsi, rax
    rsi = v16297;

    // 0x1417dacb0: mov r9, r10
    r9 = v16286;

    // 0x1417dacb3: xor r9, r8
    r9 = v16333;

    // 0x1417dacba: mov rcx, r9
    rcx = v16344;

    // 0x1417dacc1: mov rax, r9
    rax = v16344;

    // 0x1417dace3: mov r8, r10
    r8 = v16286;

    // 0x1417dace6: xor r8, rdi
    r8 = v16395;

    // 0x1417daced: mov rcx, r8
    rcx = v16406;

    // 0x1417dacf4: mov r9, r8
    r9 = v16406;

    // 0x1417dad22: or rsi, rcx
    rsi = v16437;

    // 0x1417dad2f: mov r9, r10
    r9 = v16286;

    // 0x1417dad32: xor r9, rdi
    r9 = v16478;

    // 0x1417dad39: mov rcx, r9
    rcx = v16489;

    // 0x1417dad40: mov r8, r9
    r8 = v16489;

    // 0x1417dad63: or rax, rsi
    rax = v16471;

    // 0x1417dad79: and r12, rax
    r12 = v16576;

    // 0x1417dad84: mov r11, qword ptr [rbp - 0x260]
    r11 = v4364;

    // 0x1417dad98: mov r8, r11
    r8 = v16596;

    // 0x1417dad9b: xor r8, rdx
    r8 = v16603;

    // 0x1417dada2: mov rcx, r8
    rcx = v16614;

    // 0x1417dada9: mov rdi, r8
    rdi = v16614;

    // 0x1417dadbd: mov r10, r11
    r10 = v16596;

    // 0x1417dadc0: xor r10, r9
    r10 = v16643;

    // 0x1417dadc7: mov rcx, r10
    rcx = v16654;

    // 0x1417dadce: mov rsi, r10
    rsi = v16654;

    // 0x1417dae00: mov r8, r11
    r8 = v16596;

    // 0x1417dae03: xor r8, rdi
    r8 = v16721;

    // 0x1417dae0a: mov rcx, r8
    rcx = v16732;

    // 0x1417dae11: mov r10, r8
    r10 = v16732;

    // 0x1417dae32: or r8, r9
    r8 = v16714;

    // 0x1417dae3f: mov r10, r11
    r10 = v16596;

    // 0x1417dae42: xor r10, rdi
    r10 = v16795;

    // 0x1417dae49: mov rcx, r10
    rcx = v16806;

    // 0x1417dae50: mov r9, r10
    r9 = v16806;

    // 0x1417dae73: or rcx, r8
    rcx = v16788;

    // 0x1417dae8a: and r12, r13
    r12 = v16893;

    // 0x1417dae8d: mov rcx, qword ptr [rbp - 0x270]
    rcx = v4326;

    // 0x1417daea6: mov r9, rcx
    r9 = v16904;

    // 0x1417daea9: mov rax, rcx
    rax = v16904;

    // 0x1417daeac: xor r9, r8
    r9 = v16913;

    // 0x1417daeb3: mov rcx, r9
    rcx = v16926;

    // 0x1417daeba: mov rsi, r9
    rsi = v16926;

    // 0x1417daed8: mov r8, rax
    r8 = v16917;

    // 0x1417daedb: xor r8, rdi
    r8 = v16973;

    // 0x1417daee2: mov rcx, r8
    rcx = v16984;

    // 0x1417daee9: mov r9, r8
    r9 = v16984;

    // 0x1417daf14: mov r9, rax
    r9 = v16917;

    // 0x1417daf17: xor r9, r8
    r9 = v17040;

    // 0x1417daf1e: mov rcx, r9
    rcx = v17051;

    // 0x1417daf25: mov r10, r9
    r10 = v17051;

    // 0x1417daf50: xor rax, r9
    rax = v17107;

    // 0x1417daf57: mov rcx, rax
    rcx = v17116;

    // 0x1417daf5e: mov r10, rax
    r10 = v17116;

    // 0x1417daf68: or r8, rdi
    r8 = v17033;

    // 0x1417daf84: or rcx, r8
    rcx = v17145;

    // 0x1417daf91: mov rax, qword ptr [rbp - 0x268]
    rax = v4450;

    // 0x1417dafa5: mov r9, rax
    r9 = v17212;

    // 0x1417dafa8: xor r9, r8
    r9 = v17219;

    // 0x1417dafaf: mov rcx, r9
    rcx = v17230;

    // 0x1417dafb6: mov rsi, r9
    rsi = v17230;

    // 0x1417dafca: and r12, rcx
    r12 = v17259;

    // 0x1417dafe1: mov r9, rax
    r9 = v17212;

    // 0x1417dafe4: xor r9, rdi
    r9 = v17286;

    // 0x1417dafeb: mov rcx, r9
    rcx = v17297;

    // 0x1417daff2: mov r8, r9
    r8 = v17297;

    // 0x1417db010: mov r10, rax
    r10 = v17212;

    // 0x1417db013: xor r10, r9
    r10 = v17344;

    // 0x1417db01a: mov rcx, r10
    rcx = v17355;

    // 0x1417db021: mov rdi, r10
    rdi = v17355;

    // 0x1417db04c: xor rax, r8
    rax = v17411;

    // 0x1417db053: mov rcx, rax
    rcx = v17420;

    // 0x1417db05a: mov r9, rax
    r9 = v17420;

    // 0x1417db071: or rcx, r11
    rcx = v17386;

    // 0x1417db08d: or rsi, rcx
    rsi = v17458;

    // 0x1417db094: mov rax, qword ptr [rbp - 0x298]
    rax = v4495;

    // 0x1417db0a8: mov r9, rax
    r9 = v17510;

    // 0x1417db0ab: xor r9, r8
    r9 = v17517;

    // 0x1417db0b2: mov rcx, r9
    rcx = v17528;

    // 0x1417db0b9: mov rsi, r9
    rsi = v17528;

    // 0x1417db0d0: mov r11, rax
    r11 = v17510;

    // 0x1417db0d3: xor r11, r10
    r11 = v17564;

    // 0x1417db0da: mov rcx, r11
    rcx = v17575;

    // 0x1417db0e1: mov r9, r11
    r9 = v17575;

    // 0x1417db103: mov r10, rax
    r10 = v17510;

    // 0x1417db106: xor r10, r8
    r10 = v17626;

    // 0x1417db10d: mov rcx, r10
    rcx = v17637;

    // 0x1417db114: mov r11, r10
    r11 = v17637;

    // 0x1417db142: or r8, rcx
    r8 = v17668;

    // 0x1417db14f: xor rax, r9
    rax = v17709;

    // 0x1417db156: mov rcx, rax
    rcx = v17718;

    // 0x1417db15d: mov r10, rax
    r10 = v17718;

    // 0x1417db182: or rcx, r8
    rcx = v17702;

    // 0x1417db195: mov rax, qword ptr [rbp - 0x2a8]
    rax = v4416;

    // 0x1417db1a9: mov r10, rax
    r10 = v17824;

    // 0x1417db1ac: xor r10, r8
    r10 = v17831;

    // 0x1417db1b3: mov rcx, r10
    rcx = v17842;

    // 0x1417db1ba: mov r9, r10
    r9 = v17842;

    // 0x1417db1c1: shr r9, cl
    r9 = v17857;

    // 0x1417db1d7: mov r10, rax
    r10 = v17824;

    // 0x1417db1da: xor r10, r8
    r10 = v17889;

    // 0x1417db1e1: mov rcx, r10
    rcx = v17900;

    // 0x1417db1e8: mov rsi, r10
    rsi = v17900;

    // 0x1417db213: mov r10, rax
    r10 = v17824;

    // 0x1417db216: xor r10, r9
    r10 = v17956;

    // 0x1417db21d: mov rcx, r10
    rcx = v17967;

    // 0x1417db224: mov r11, r10
    r11 = v17967;

    // 0x1417db24f: xor rax, r10
    rax = v18023;

    // 0x1417db256: mov rcx, rax
    rcx = v18032;

    // 0x1417db25d: mov r11, rax
    r11 = v18032;

    // 0x1417db264: shr r11, cl
    r11 = v18047;

    // 0x1417db267: or r9, r8
    r9 = v17949;

    // 0x1417db284: or rcx, r9
    rcx = v18061;

    // 0x1417db29b: mov rcx, qword ptr [rbp - 0x208]
    rcx = v12104;

    // 0x1417db2a8: mov rdx, qword ptr [rbp - 0x200]
    rdx = v12253;

    // 0x1417db2c4: mov r11, rsi
    r11 = v18177;

    // 0x1417db2c7: xor r11, r10
    r11 = v18179;

    // 0x1417db2ce: mov rcx, r11
    rcx = v18190;

    // 0x1417db2d5: mov r9, r11
    r9 = v18190;

    // 0x1417db2ec: mov r14, rsi
    r14 = v18177;

    // 0x1417db2ef: xor r14, rbx
    r14 = v18226;

    // 0x1417db2f6: mov rcx, r14
    rcx = v18237;

    // 0x1417db2fd: mov r11, r14
    r11 = v18237;

    // 0x1417db31f: mov rbx, rsi
    rbx = v18177;

    // 0x1417db322: xor rbx, r10
    rbx = v18288;

    // 0x1417db329: mov rcx, rbx
    rcx = v18299;

    // 0x1417db330: mov r14, rbx
    r14 = v18299;

    // 0x1417db35e: or r10, rcx
    r10 = v18330;

    // 0x1417db36b: xor rsi, r11
    rsi = v18371;

    // 0x1417db372: mov rcx, rsi
    rcx = v18380;

    // 0x1417db379: mov rbx, rsi
    rbx = v18380;

    // 0x1417db39a: or rcx, r10
    rcx = v18364;

    // 0x1417db3cc: mov r10, rsi
    r10 = v18485;

    // 0x1417db3cf: xor r10, r9
    r10 = v18487;

    // 0x1417db3d6: mov rcx, r10
    rcx = v18498;

    // 0x1417db3dd: mov r11, r10
    r11 = v18498;

    // 0x1417db3f8: mov r14, rsi
    r14 = v18485;

    // 0x1417db3fb: xor r14, r10
    r14 = v18538;

    // 0x1417db402: mov rcx, r14
    rcx = v18549;

    // 0x1417db409: mov r9, r14
    r9 = v18549;

    // 0x1417db434: mov r14, rsi
    r14 = v18485;

    // 0x1417db437: xor r14, r11
    r14 = v18605;

    // 0x1417db43e: mov rcx, r14
    rcx = v18616;

    // 0x1417db445: mov r15, r14
    r15 = v18616;

    // 0x1417db470: xor rsi, r14
    rsi = v18672;

    // 0x1417db477: mov rcx, rsi
    rcx = v18681;

    // 0x1417db47e: mov r15, rsi
    r15 = v18681;

    // 0x1417db488: or r11, r10
    r11 = v18598;

    // 0x1417db4a6: or rcx, r11
    rcx = v18710;

    // 0x1417db4b5: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v5198;

    // 0x1417db4c5: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v5396;

    // 0x1417db4e3: mov r11, rsi
    r11 = v18825;

    // 0x1417db4e6: xor r11, r9
    r11 = v18827;

    // 0x1417db4ed: mov rcx, r11
    rcx = v18838;

    // 0x1417db4f4: mov r10, r11
    r10 = v18838;

    // 0x1417db50b: mov r14, rsi
    r14 = v18825;

    // 0x1417db50e: xor r14, rbx
    r14 = v18874;

    // 0x1417db515: mov rcx, r14
    rcx = v18885;

    // 0x1417db51c: mov r11, r14
    r11 = v18885;

    // 0x1417db53e: mov rbx, rsi
    rbx = v18825;

    // 0x1417db541: xor rbx, r9
    rbx = v18936;

    // 0x1417db548: mov rcx, rbx
    rcx = v18947;

    // 0x1417db54f: mov r14, rbx
    r14 = v18947;

    // 0x1417db57d: or r9, rcx
    r9 = v18978;

    // 0x1417db58a: xor rsi, r11
    rsi = v19019;

    // 0x1417db591: mov rcx, rsi
    rcx = v19028;

    // 0x1417db598: mov rbx, rsi
    rbx = v19028;

    // 0x1417db5bb: or rcx, r9
    rcx = v19012;

    // 0x1417db5c9: mov rax, qword ptr [rbp - 0x220]
    rax = v11092;

    // 0x1417db5d9: mov rcx, qword ptr [rbp - 0x218]
    rcx = v11258;

    // 0x1417db5f4: mov rbx, rsi
    rbx = v19162;

    // 0x1417db5f7: xor rbx, r11
    rbx = v19164;

    // 0x1417db5fe: mov rcx, rbx
    rcx = v19175;

    // 0x1417db605: mov r9, rbx
    r9 = v19175;

    // 0x1417db619: mov r15, rsi
    r15 = v19162;

    // 0x1417db61c: xor r15, r14
    r15 = v19204;

    // 0x1417db623: mov rcx, r15
    rcx = v19215;

    // 0x1417db62a: mov r10, r15
    r10 = v19215;

    // 0x1417db65c: mov rbx, rsi
    rbx = v19162;

    // 0x1417db65f: xor rbx, r9
    rbx = v19282;

    // 0x1417db666: mov rcx, rbx
    rcx = v19293;

    // 0x1417db66d: mov r14, rbx
    r14 = v19293;

    // 0x1417db68e: or r9, r11
    r9 = v19275;

    // 0x1417db69b: xor rsi, r11
    rsi = v19356;

    // 0x1417db6a2: mov rcx, rsi
    rcx = v19365;

    // 0x1417db6a9: mov rbx, rsi
    rbx = v19365;

    // 0x1417db6cc: or rcx, r9
    rcx = v19349;

    // 0x1417db6e9: mov rax, qword ptr [rbp - 0x230]
    rax = v10018;

    // 0x1417db6f0: mov rsi, rax
    rsi = v19463;

    // 0x1417db6f3: xor rsi, r9
    rsi = v19461;

    // 0x1417db6fa: mov rcx, rsi
    rcx = v19474;

    // 0x1417db701: mov r10, rsi
    r10 = v19474;

    // 0x1417db718: mov rbx, rax
    rbx = v19463;

    // 0x1417db71b: xor rbx, r11
    rbx = v19510;

    // 0x1417db722: mov rcx, rbx
    rcx = v19521;

    // 0x1417db729: mov rsi, rbx
    rsi = v19521;

    // 0x1417db74b: mov r11, rax
    r11 = v19463;

    // 0x1417db74e: xor r11, r9
    r11 = v19572;

    // 0x1417db755: mov rcx, r11
    rcx = v19583;

    // 0x1417db75c: mov rbx, r11
    rbx = v19583;

    // 0x1417db78a: or r9, rcx
    r9 = v19614;

    // 0x1417db797: xor rax, r10
    rax = v19655;

    // 0x1417db79e: mov rcx, rax
    rcx = v19664;

    // 0x1417db7a5: mov r11, rax
    r11 = v19664;

    // 0x1417db7c8: or rcx, r9
    rcx = v19648;

    // 0x1417db7d8: mov rax, qword ptr [rbp - 0x2d0]
    rax = v6389;

    // 0x1417db7e8: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v6592;

    // 0x1417db803: mov rbx, rsi
    rbx = v19798;

    // 0x1417db806: xor rbx, r11
    rbx = v19800;

    // 0x1417db80d: mov rcx, rbx
    rcx = v19811;

    // 0x1417db814: mov r9, rbx
    r9 = v19811;

    // 0x1417db828: mov r15, rsi
    r15 = v19798;

    // 0x1417db82b: xor r15, r14
    r15 = v19840;

    // 0x1417db832: mov rcx, r15
    rcx = v19851;

    // 0x1417db839: mov r10, r15
    r10 = v19851;

    // 0x1417db86b: mov r11, rsi
    r11 = v19798;

    // 0x1417db86e: xor r11, r9
    r11 = v19918;

    // 0x1417db875: mov rcx, r11
    rcx = v19929;

    // 0x1417db87c: mov r14, r11
    r14 = v19929;

    // 0x1417db89d: or r11, rbx
    r11 = v19911;

    // 0x1417db8aa: xor rsi, r9
    rsi = v19992;

    // 0x1417db8b1: mov rcx, rsi
    rcx = v20001;

    // 0x1417db8b8: mov rbx, rsi
    rbx = v20001;

    // 0x1417db8dc: or rcx, r11
    rcx = v19985;

    // 0x1417db913: mov rbx, rsi
    rbx = v20128;

    // 0x1417db916: xor rbx, r10
    rbx = v20130;

    // 0x1417db91d: mov rcx, rbx
    rcx = v20141;

    // 0x1417db924: mov r11, rbx
    r11 = v20141;

    // 0x1417db938: and rdx, rax
    rdx = v20170;

    // 0x1417db94f: mov rbx, rsi
    rbx = v20128;

    // 0x1417db952: xor rbx, r9
    rbx = v20197;

    // 0x1417db959: mov rcx, rbx
    rcx = v20208;

    // 0x1417db960: mov r10, rbx
    r10 = v20208;

    // 0x1417db97e: mov r14, rsi
    r14 = v20128;

    // 0x1417db981: xor r14, rbx
    r14 = v20255;

    // 0x1417db988: mov rcx, r14
    rcx = v20266;

    // 0x1417db98f: mov r9, r14
    r9 = v20266;

    // 0x1417db9ba: xor rsi, r11
    rsi = v20322;

    // 0x1417db9c1: mov rcx, rsi
    rcx = v20331;

    // 0x1417db9c8: mov rbx, rsi
    rbx = v20331;

    // 0x1417db9df: or rcx, r15
    rcx = v20297;

    // 0x1417db9fc: or rsi, rcx
    rsi = v20369;

    // 0x1417dba0a: and rdx, r13
    rdx = v16893;

    // 0x1417dba39: mov rbx, rsi
    rbx = v20488;

    // 0x1417dba3c: xor rbx, r11
    rbx = v20490;

    // 0x1417dba43: mov rcx, rbx
    rcx = v20501;

    // 0x1417dba4a: mov r9, rbx
    r9 = v20501;

    // 0x1417dba51: shr r9, cl
    r9 = v20516;

    // 0x1417dba5e: mov r15, rsi
    r15 = v20488;

    // 0x1417dba61: xor r15, r14
    r15 = v20530;

    // 0x1417dba68: mov rcx, r15
    rcx = v20541;

    // 0x1417dba6f: mov r10, r15
    r10 = v20541;

    // 0x1417dbaa1: mov r11, rsi
    r11 = v20488;

    // 0x1417dbaa4: xor r11, r9
    r11 = v20608;

    // 0x1417dbaab: mov rcx, r11
    rcx = v20619;

    // 0x1417dbab2: mov r14, r11
    r14 = v20619;

    // 0x1417dbad3: or r11, rbx
    r11 = v20601;

    // 0x1417dbae0: xor rsi, r9
    rsi = v20682;

    // 0x1417dbae7: mov rcx, rsi
    rcx = v20691;

    // 0x1417dbaee: mov rbx, rsi
    rbx = v20691;

    // 0x1417dbb12: or rcx, r11
    rcx = v20675;

    // 0x1417dbb19: mov rax, qword ptr [rbp - 0x280]
    rax = v9045;

    // 0x1417dbb29: mov rcx, qword ptr [rbp - 0x278]
    rcx = v9209;

    // 0x1417dbb4b: mov rbx, rsi
    rbx = v20818;

    // 0x1417dbb4e: xor rbx, r11
    rbx = v20820;

    // 0x1417dbb55: mov rcx, rbx
    rcx = v20831;

    // 0x1417dbb5c: mov r10, rbx
    r10 = v20831;

    // 0x1417dbb70: and rdx, rax
    rdx = v20860;

    // 0x1417dbb87: mov rbx, rsi
    rbx = v20818;

    // 0x1417dbb8a: xor rbx, r9
    rbx = v20887;

    // 0x1417dbb91: mov rcx, rbx
    rcx = v20898;

    // 0x1417dbb98: mov r11, rbx
    r11 = v20898;

    // 0x1417dbbb6: mov r14, rsi
    r14 = v20818;

    // 0x1417dbbb9: xor r14, rbx
    r14 = v20945;

    // 0x1417dbbc0: mov rcx, r14
    rcx = v20956;

    // 0x1417dbbc7: mov r9, r14
    r9 = v20956;

    // 0x1417dbbf2: xor rsi, r11
    rsi = v21012;

    // 0x1417dbbf9: mov rcx, rsi
    rcx = v21021;

    // 0x1417dbc00: mov rbx, rsi
    rbx = v21021;

    // 0x1417dbc17: or rcx, r15
    rcx = v20987;

    // 0x1417dbc34: or rsi, rcx
    rsi = v21059;

    // 0x1417dbc3b: mov rax, qword ptr [rbp - 0x100]
    rax = v5932;

    // 0x1417dbc4b: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v6098;

    // 0x1417dbc66: mov rbx, rsi
    rbx = v21149;

    // 0x1417dbc69: xor rbx, r9
    rbx = v21151;

    // 0x1417dbc70: mov rcx, rbx
    rcx = v21162;

    // 0x1417dbc77: mov r11, rbx
    r11 = v21162;

    // 0x1417dbc92: mov rbx, rsi
    rbx = v21149;

    // 0x1417dbc95: xor rbx, r9
    rbx = v21202;

    // 0x1417dbc9c: mov rcx, rbx
    rcx = v21213;

    // 0x1417dbca3: mov r14, rbx
    r14 = v21213;

    // 0x1417dbcce: mov r14, rsi
    r14 = v21149;

    // 0x1417dbcd1: xor r14, rbx
    r14 = v21269;

    // 0x1417dbcd8: mov rcx, r14
    rcx = v21280;

    // 0x1417dbcdf: mov r15, r14
    r15 = v21280;

    // 0x1417dbd0a: xor rsi, r14
    rsi = v21336;

    // 0x1417dbd11: mov rcx, rsi
    rcx = v21345;

    // 0x1417dbd18: mov r15, rsi
    r15 = v21345;

    // 0x1417dbd22: or rbx, r9
    rbx = v21262;

    // 0x1417dbd41: or rcx, rbx
    rcx = v21374;

    // 0x1417dbd58: mov rax, qword ptr [rbp - 0x240]
    rax = v11777;

    // 0x1417dbd68: mov rcx, qword ptr [rbp - 0x238]
    rcx = v11916;

    // 0x1417dbd79: mov r9, rsi
    r9 = v21503;

    // 0x1417dbd86: xor r9, rax
    r9 = v21507;

    // 0x1417dbd8d: mov rcx, r9
    rcx = v21516;

    // 0x1417dbd94: mov r11, r9
    r11 = v21516;

    // 0x1417dbdab: mov r14, rsi
    r14 = v21503;

    // 0x1417dbdae: xor r14, rbx
    r14 = v21552;

    // 0x1417dbdb5: mov rcx, r14
    rcx = v21563;

    // 0x1417dbdbc: mov r9, r14
    r9 = v21563;

    // 0x1417dbdde: mov rbx, rsi
    rbx = v21503;

    // 0x1417dbde1: xor rbx, rax
    rbx = v21614;

    // 0x1417dbde8: mov rcx, rbx
    rcx = v21625;

    // 0x1417dbdef: mov r14, rbx
    r14 = v21625;

    // 0x1417dbe1d: or rax, rcx
    rax = v21656;

    // 0x1417dbe2a: xor rsi, r9
    rsi = v21697;

    // 0x1417dbe31: mov rcx, rsi
    rcx = v21706;

    // 0x1417dbe38: mov rbx, rsi
    rbx = v21706;

    // 0x1417dbe5c: or rcx, rax
    rcx = v21690;

    // 0x1417dbe5f: sete r13b
    r13 = 0x1;

    // 0x1417dbe78: mov rcx, r12
    rcx = v17268;

    // 0x1417dbe89: mov rax, rdi
    rax = v18129;

    // 0x1417dbe95: mov rdx, rcx
    rdx = v21828;

    // 0x1417dbea2: mov r12, rax
    r12 = v21849;

    // 0x1417dbea5: mov r10, rax
    r10 = v21849;

    // 0x1417dbea8: sbb r12, rdi
    r12 = v21892;

    // 0x1417dbeb0: mov rsi, qword ptr [rbp - 0x300]
    rsi = v4824;

    // 0x1417dbec4: mov rdi, rsi
    rdi = v21908;

    // 0x1417dbec7: xor rdi, rdx
    rdi = v21915;

    // 0x1417dbece: mov rcx, rdi
    rcx = v21926;

    // 0x1417dbed5: mov rax, rdi
    rax = v21926;

    // 0x1417dbef0: mov rdi, rsi
    rdi = v21908;

    // 0x1417dbef3: xor rdi, rdx
    rdi = v21966;

    // 0x1417dbefa: mov rcx, rdi
    rcx = v21977;

    // 0x1417dbf01: mov r9, rdi
    r9 = v21977;

    // 0x1417dbf2c: mov r9, rsi
    r9 = v21908;

    // 0x1417dbf2f: xor r9, rdi
    r9 = v22033;

    // 0x1417dbf36: mov rcx, r9
    rcx = v22044;

    // 0x1417dbf3d: mov r11, r9
    r11 = v22044;

    // 0x1417dbf44: shr r11, cl
    r11 = v22059;

    // 0x1417dbf68: xor rsi, r9
    rsi = v22100;

    // 0x1417dbf6f: mov rcx, rsi
    rcx = v22109;

    // 0x1417dbf76: mov r11, rsi
    r11 = v22109;

    // 0x1417dbf80: or rdi, rdx
    rdi = v22026;

    // 0x1417dbf9f: or rax, rdi
    rax = v22138;

    // 0x1417dbfb3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4452;

    // 0x1417dbfcd: mov rdi, rsi
    rdi = v22222;

    // 0x1417dbfd0: xor rdi, rdx
    rdi = v22231;

    // 0x1417dbfd7: mov rcx, rdi
    rcx = v22242;

    // 0x1417dbfde: mov rax, rdi
    rax = v22242;

    // 0x1417dbff5: mov r9, rsi
    r9 = v22222;

    // 0x1417dbff8: xor r9, r8
    r9 = v22278;

    // 0x1417dbfff: mov rcx, r9
    rcx = v22289;

    // 0x1417dc006: mov rdi, r9
    rdi = v22289;

    // 0x1417dc028: mov r8, rsi
    r8 = v22222;

    // 0x1417dc02b: xor r8, rdx
    r8 = v22340;

    // 0x1417dc032: mov rcx, r8
    rcx = v22351;

    // 0x1417dc039: mov r9, r8
    r9 = v22351;

    // 0x1417dc067: or rdx, rcx
    rdx = v22382;

    // 0x1417dc074: xor rsi, rdi
    rsi = v22423;

    // 0x1417dc07b: mov rcx, rsi
    rcx = v22432;

    // 0x1417dc082: mov r8, rsi
    r8 = v22432;

    // 0x1417dc0a5: or rax, rdx
    rax = v22416;

    // 0x1417dc0ab: mov r8d, 0x1fff
    r8 = 0x1fff;

    // 0x1417dc0ba: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4740;

    // 0x1417dc0ce: mov r9, rsi
    r9 = v22530;

    // 0x1417dc0d1: xor r9, rdi
    r9 = v22537;

    // 0x1417dc0d8: mov rcx, r9
    rcx = v22548;

    // 0x1417dc0df: mov rdx, r9
    rdx = v22548;

    // 0x1417dc0e6: shr rdx, cl
    rdx = v22563;

    // 0x1417dc0f3: mov r14, rsi
    r14 = v22530;

    // 0x1417dc0f6: xor r14, rbx
    r14 = v22577;

    // 0x1417dc0f9: imul r14, rbx
    r14 = 0x1d790450bfa6b359;

    // 0x1417dc0fd: mov rcx, r14
    rcx = v22588;

    // 0x1417dc104: mov rax, r14
    rax = v22588;

    // 0x1417dc136: mov r9, rsi
    r9 = v22530;

    // 0x1417dc139: xor r9, rdx
    r9 = v22655;

    // 0x1417dc140: mov rcx, r9
    rcx = v22666;

    // 0x1417dc147: mov rbx, r9
    rbx = v22666;

    // 0x1417dc168: or rdx, rdi
    rdx = v22648;

    // 0x1417dc175: xor rsi, rdi
    rsi = v22729;

    // 0x1417dc17c: mov rcx, rsi
    rcx = v22738;

    // 0x1417dc183: mov r9, rsi
    r9 = v22738;

    // 0x1417dc1a6: or rcx, rdx
    rcx = v22722;

    // 0x1417dc1ac: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4302;

    // 0x1417dc1cb: mov r9, rsi
    r9 = v22812;

    // 0x1417dc1ce: xor r9, rdx
    r9 = v22835;

    // 0x1417dc1d5: mov rcx, r9
    rcx = v22846;

    // 0x1417dc1dc: mov rdi, r9
    rdi = v22846;

    // 0x1417dc1fa: mov r9, rsi
    r9 = v22812;

    // 0x1417dc1fd: xor r9, rdx
    r9 = v22894;

    // 0x1417dc204: mov rcx, r9
    rcx = v22905;

    // 0x1417dc20b: mov rax, r9
    rax = v22905;

    // 0x1417dc236: mov r9, rsi
    r9 = v22812;

    // 0x1417dc239: xor r9, rdi
    r9 = v22961;

    // 0x1417dc240: mov rcx, r9
    rcx = v22972;

    // 0x1417dc247: mov rbx, r9
    rbx = v22972;

    // 0x1417dc272: xor rsi, r9
    rsi = v23028;

    // 0x1417dc275: imul rsi, r9
    rsi = 0xcbd344cc45a11dc9;

    // 0x1417dc279: mov rcx, rsi
    rcx = v23037;

    // 0x1417dc280: mov rbx, rsi
    rbx = v23037;

    // 0x1417dc28a: or rdi, rdx
    rdi = v22954;

    // 0x1417dc2a6: or rax, rdi
    rax = v23066;

    // 0x1417dc2bc: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4783;

    // 0x1417dc2c3: mov rbx, rdi
    rbx = v23133;

    // 0x1417dc2c6: xor rbx, r9
    rbx = v23131;

    // 0x1417dc2cd: mov rcx, rbx
    rcx = v23144;

    // 0x1417dc2d4: mov rax, rbx
    rax = v23144;

    // 0x1417dc2de: mov r15d, 0x1fffffff
    r15 = 0x1fffffff;

    // 0x1417dc2e7: or r11, rdx
    r11 = 0x1fffffffffffffff;

    // 0x1417dc2ed: imul rax, r9
    rax = 0x1f82d57cb7f8a114;

    // 0x1417dc2f1: movabs rdx, 0x6d7125697639a5b7
    rdx = 0x6d7125697639a5b7;

    // 0x1417dc2fb: mov rbx, rdi
    rbx = v23133;

    // 0x1417dc2fe: xor rbx, rdx
    rbx = v23200;

    // 0x1417dc305: mov rcx, rbx
    rcx = v23211;

    // 0x1417dc308: shr rcx, 0x3c
    rcx = 0xf;

    // 0x1417dc30c: mov r9, rbx
    r9 = v23211;

    // 0x1417dc31d: xor r9, rax
    r9 = 0x2be77efa30f08943;

    // 0x1417dc320: movabs rbx, 0xced114ecd722b715
    rbx = 0xced114ecd722b715;

    // 0x140452b3a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x140452b3f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t8;
    *(uint8_t*)0x7fff001fee4e = t9;
    *(uint8_t*)0x7fff001fee4d = t10;
    *(uint8_t*)0x7fff001fee4c = t11;
    *(uint8_t*)0x7fff001fee4b = t12;
    *(uint8_t*)0x7fff001fee4a = t13;
    *(uint8_t*)0x7fff001fee49 = t14;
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
    *(uint8_t*)0x7fff001fee77 = t15;
    *(uint8_t*)0x7fff001fee76 = t16;
    *(uint8_t*)0x7fff001fee75 = t17;
    *(uint8_t*)0x7fff001fee74 = t18;
    *(uint8_t*)0x7fff001fee73 = t19;
    *(uint8_t*)0x7fff001fee72 = t20;
    *(uint8_t*)0x7fff001fee71 = t21;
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
    *(uint8_t*)0x7fff001fee97 = t22;
    *(uint8_t*)0x7fff001fee96 = t23;
    *(uint8_t*)0x7fff001fee95 = t24;
    *(uint8_t*)0x7fff001fee94 = t25;
    *(uint8_t*)0x7fff001fee93 = t26;
    *(uint8_t*)0x7fff001fee92 = t27;
    *(uint8_t*)0x7fff001fee91 = t28;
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
    *(uint8_t*)0x7fff001feecf = t29;
    *(uint8_t*)0x7fff001feece = t30;
    *(uint8_t*)0x7fff001feecd = t31;
    *(uint8_t*)0x7fff001feecc = t32;
    *(uint8_t*)0x7fff001feecb = t33;
    *(uint8_t*)0x7fff001feeca = t34;
    *(uint8_t*)0x7fff001feec9 = t35;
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
    *(uint8_t*)0x7fff001fee27 = t36;
    *(uint8_t*)0x7fff001fee26 = t37;
    *(uint8_t*)0x7fff001fee25 = t38;
    *(uint8_t*)0x7fff001fee24 = t39;
    *(uint8_t*)0x7fff001fee23 = t40;
    *(uint8_t*)0x7fff001fee22 = t41;
    *(uint8_t*)0x7fff001fee21 = t42;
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
    *(uint8_t*)0x7fff001fef2f = t43;
    *(uint8_t*)0x7fff001fef2e = t44;
    *(uint8_t*)0x7fff001fef2d = t45;
    *(uint8_t*)0x7fff001fef2c = t46;
    *(uint8_t*)0x7fff001fef2b = t47;
    *(uint8_t*)0x7fff001fef2a = t48;
    *(uint8_t*)0x7fff001fef29 = t49;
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
    *(uint8_t*)0x7fff001fef3f = t50;
    *(uint8_t*)0x7fff001fef3e = t51;
    *(uint8_t*)0x7fff001fef3d = t52;
    *(uint8_t*)0x7fff001fef3c = t53;
    *(uint8_t*)0x7fff001fef3b = t54;
    *(uint8_t*)0x7fff001fef3a = t55;
    *(uint8_t*)0x7fff001fef39 = t56;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t57;
    *(uint8_t*)0x7fff001fef46 = t58;
    *(uint8_t*)0x7fff001fef45 = t59;
    *(uint8_t*)0x7fff001fef44 = t60;
    *(uint8_t*)0x7fff001fef43 = t61;
    *(uint8_t*)0x7fff001fef42 = t62;
    *(uint8_t*)0x7fff001fef41 = t63;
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
    *(uint8_t*)0x7fff001fef67 = t64;
    *(uint8_t*)0x7fff001fef66 = t65;
    *(uint8_t*)0x7fff001fef65 = t66;
    *(uint8_t*)0x7fff001fef64 = t67;
    *(uint8_t*)0x7fff001fef63 = t68;
    *(uint8_t*)0x7fff001fef62 = t69;
    *(uint8_t*)0x7fff001fef61 = t70;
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
    *(uint8_t*)0x7fff001fef97 = t71;
    *(uint8_t*)0x7fff001fef96 = t72;
    *(uint8_t*)0x7fff001fef95 = t73;
    *(uint8_t*)0x7fff001fef94 = t74;
    *(uint8_t*)0x7fff001fef93 = t75;
    *(uint8_t*)0x7fff001fef92 = t76;
    *(uint8_t*)0x7fff001fef91 = t77;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t78;
    *(uint8_t*)0x7fff001fef9e = t79;
    *(uint8_t*)0x7fff001fef9d = t80;
    *(uint8_t*)0x7fff001fef9c = t81;
    *(uint8_t*)0x7fff001fef9b = t82;
    *(uint8_t*)0x7fff001fef9a = t83;
    *(uint8_t*)0x7fff001fef99 = t84;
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
    *(uint8_t*)0x7fff001fefb7 = t85;
    *(uint8_t*)0x7fff001fefb6 = t86;
    *(uint8_t*)0x7fff001fefb5 = t87;
    *(uint8_t*)0x7fff001fefb4 = t88;
    *(uint8_t*)0x7fff001fefb3 = t89;
    *(uint8_t*)0x7fff001fefb2 = t90;
    *(uint8_t*)0x7fff001fefb1 = t91;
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

    // 0x140452b49: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422f2e73: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x2e;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0xbd;
    *(uint8_t*)0x7fff001fee42 = 0x2f;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422f2e81: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x90;
    *(uint8_t*)0x7fff001fefde = 0x92;
    *(uint8_t*)0x7fff001fefdd = 0x9e;
    *(uint8_t*)0x7fff001fefdc = 0xe8;
    *(uint8_t*)0x7fff001fefdb = 0xaf;
    *(uint8_t*)0x7fff001fefda = 0x26;
    *(uint8_t*)0x7fff001fefd9 = 0xd8;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1422f2e96: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6f;
    *(uint8_t*)0x7fff001fefe6 = 0x59;
    *(uint8_t*)0x7fff001fefe5 = 0xb5;
    *(uint8_t*)0x7fff001fefe4 = 0xdc;
    *(uint8_t*)0x7fff001fefe3 = 0x3c;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0x82;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1417d86b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t64;
    *(uint8_t*)0x7fff001fee36 = t65;
    *(uint8_t*)0x7fff001fee35 = t66;
    *(uint8_t*)0x7fff001fee34 = t67;
    *(uint8_t*)0x7fff001fee33 = t68;
    *(uint8_t*)0x7fff001fee32 = t69;
    *(uint8_t*)0x7fff001fee31 = t70;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417d86c3: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v2807;

    // 0x1417d86ce: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xf7;
    *(uint8_t*)0x7fff001fec6e = 0x59;
    *(uint8_t*)0x7fff001fec6d = 0x2e;
    *(uint8_t*)0x7fff001fec6c = 0x75;
    *(uint8_t*)0x7fff001fec6b = 0xbd;
    *(uint8_t*)0x7fff001fec6a = 0x2f;
    *(uint8_t*)0x7fff001fec69 = 0x1a;
    *(uint64_t*)0x7fff001fec68 = v2820;

    // 0x1417d86fd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb323a2f740d48c4a;

    // 0x1417d8713: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2f8228913eb28eee;

    // 0x1417d871a: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1417d8729: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2f8228913eb28eed;

    // 0x1417d8733: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v2910;

    // 0x1417d876d: mov qword ptr [rbp - 0x3a0], r12
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x1;
    *(uint8_t*)0x7fff001fea93 = 0x40;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x3d;
    *(uint64_t*)0x7fff001fea90 = v2833;

    // 0x1417d8777: mov qword ptr [rbp - 0x320], r11
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x7f;
    *(uint8_t*)0x7fff001feb14 = 0xff;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x1f;
    *(uint8_t*)0x7fff001feb11 = 0xee;
    *(uint64_t*)0x7fff001feb10 = v2805;

    // 0x1417d8782: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3012;

    // 0x1417d8790: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = t92;
    *(uint8_t*)0x7fff001feade = t93;
    *(uint8_t*)0x7fff001feadd = t94;
    *(uint8_t*)0x7fff001feadc = t95;
    *(uint8_t*)0x7fff001feadb = t96;
    *(uint8_t*)0x7fff001feada = t97;
    *(uint8_t*)0x7fff001fead9 = t98;
    *(uint64_t*)0x7fff001fead8 = v3025;

    // 0x1417d879e: mov qword ptr [rbp - 0x348], r15
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xf0;
    *(uint64_t*)0x7fff001feae8 = v3038;

    // 0x1417d87c1: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3057;

    // 0x1417d87cf: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3070;

    // 0x1417d87dd: mov qword ptr [rbp - 0x398], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3083;

    // 0x1417d87eb: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v3096;

    // 0x1417d87f9: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0x90;
    *(uint8_t*)0x7fff001fead6 = 0x92;
    *(uint8_t*)0x7fff001fead5 = 0x9e;
    *(uint8_t*)0x7fff001fead4 = 0xe8;
    *(uint8_t*)0x7fff001fead3 = 0xaf;
    *(uint8_t*)0x7fff001fead2 = 0x26;
    *(uint8_t*)0x7fff001fead1 = 0xd8;
    *(uint64_t*)0x7fff001fead0 = v3109;

    // 0x1417d881f: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0xf = 0x7b;
    *(uint8_t*)0xe = 0x5e;
    *(uint8_t*)0xd = 0x5b;
    *(uint8_t*)0xc = 0xa4;
    *(uint8_t*)0xb = 0xef;
    *(uint8_t*)0xa = 0xf;
    *(uint8_t*)0x9 = 0xeb;
    *(uint8_t*)0x8 = 0xa8;
    *(uint8_t*)0x7 = 0xcd;
    *(uint8_t*)0x6 = 0xc6;
    *(uint8_t*)0x5 = 0x63;
    *(uint8_t*)0x4 = 0x4f;
    *(uint8_t*)0x3 = 0xff;
    *(uint8_t*)0x2 = 0x95;
    *(uint8_t*)0x1 = 0x5b;
    *(uint128_t*)0x0 = 0x7b5e5ba4ef0feba8cdc6634fff955b49;

    // 0x1417d8827: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = t99;
    *(uint8_t*)0x7fff001feac6 = t100;
    *(uint8_t*)0x7fff001feac5 = t101;
    *(uint8_t*)0x7fff001feac4 = t102;
    *(uint8_t*)0x7fff001feac3 = t103;
    *(uint8_t*)0x7fff001feac2 = t104;
    *(uint8_t*)0x7fff001feac1 = t105;
    *(uint64_t*)0x7fff001feac0 = v3053;

    // 0x1417d886e: mov dword ptr [rsi + r9], edi
    *(uint8_t*)0x13 = 0xca;
    *(uint8_t*)0x12 = 0x19;
    *(uint8_t*)0x11 = 0x9;
    *(uint8_t*)0x10 = 0x87;
    *(uint32_t*)0x10 = 0xca190987;

    // 0x1417d8884: mov qword ptr [rbp - 0x368], rbx
    *(uint8_t*)0x7fff001feacf = t106;
    *(uint8_t*)0x7fff001feace = t107;
    *(uint8_t*)0x7fff001feacd = t108;
    *(uint8_t*)0x7fff001feacc = t109;
    *(uint8_t*)0x7fff001feacb = t110;
    *(uint8_t*)0x7fff001feaca = t111;
    *(uint8_t*)0x7fff001feac9 = t112;
    *(uint64_t*)0x7fff001feac8 = v3055;

    // 0x1417d8899: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3298;

    // 0x1417d88a7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x6f;
    *(uint8_t*)0x7fff001fedf6 = 0x59;
    *(uint8_t*)0x7fff001fedf5 = 0xb5;
    *(uint8_t*)0x7fff001fedf4 = 0xdc;
    *(uint8_t*)0x7fff001fedf3 = 0x3c;
    *(uint8_t*)0x7fff001fedf2 = 0x19;
    *(uint8_t*)0x7fff001fedf1 = 0x82;
    *(uint64_t*)0x7fff001fedf0 = v2835;

    // 0x1417d8903: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x624f000;

    // 0x1417d891e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2a1fdb1b;

    // 0x1417d8962: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3516;

    // 0x1417d896a: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3535;

    // 0x1417d8983: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x624f000;

    // 0x1417d8998: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2a1fdb1b;

    // 0x1417d89bc: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3654;

    // 0x1417d89cf: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x624f000;

    // 0x1417d89e4: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2a1fdb1b;

    // 0x1417d8a11: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2865;

    // 0x1417d8a18: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3775;

    // 0x1417d8a24: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x624f000;

    // 0x1417d8a36: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2a1fdb1b;

    // 0x1417d8af9: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3051;

    // 0x1417d8b40: mov qword ptr [rbp - 0x328], rbx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v4171;

    // 0x1417d8b89: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9e9510c110b3da4f;

    // 0x1417d8b9d: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v4281;

    // 0x1417d8bb8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4302;

    // 0x1417d8bcc: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v4326;

    // 0x1417d8be7: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4364;

    // 0x1417d8c05: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v4416;

    // 0x1417d8c1d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4452;

    // 0x1417d8c3f: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v4495;

    // 0x1417d8c60: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4322;

    // 0x1417d8c8c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4576;

    // 0x1417d8cd4: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4679;

    // 0x1417d8ce9: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4707;

    // 0x1417d8cf3: mov qword ptr [rbp - 0x268], rbx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v4450;

    // 0x1417d8d01: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4740;

    // 0x1417d8d1b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4783;

    // 0x1417d8d32: mov qword ptr [rbp - 0x300], r13
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v4824;

    // 0x1417d8d7b: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4919;

    // 0x1417d8d9a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4955;

    // 0x1417d8da6: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4972;

    // 0x1417d8db0: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0xb8;
    *(uint8_t*)0x7fff001fec76 = 0xd3;
    *(uint8_t*)0x7fff001fec75 = 0xe5;
    *(uint8_t*)0x7fff001fec74 = 0xd3;
    *(uint8_t*)0x7fff001fec73 = 0x76;
    *(uint8_t*)0x7fff001fec72 = 0xc5;
    *(uint8_t*)0x7fff001fec71 = 0x8c;
    *(uint64_t*)0x7fff001fec70 = v4990;

    // 0x1417d8dc2: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0xb45e8b01;

    // 0x1417d8dcf: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0xef0f;

    // 0x1417d8de0: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0xef0f;

    // 0x1417d8df3: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x1de1;

    // 0x1417d8e05: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x1de1;

    // 0x1417d8e14: mov qword ptr [rbp - 0x2c8], rbx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5135;

    // 0x1417d8e1b: cmp cl, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d8e20: test cl, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d8e30: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5198;

    // 0x1417d8e59: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x3bc;

    // 0x1417d8e6c: mov dword ptr [rbp - 0xc8], r8d
    *(uint32_t*)0x7fff001fed68 = 0x3bc;

    // 0x1417d8e7d: test dil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d8e88: cmp dl, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8e90: test dl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8ea7: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v5396;

    // 0x1417d8f02: test sil, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8f0c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5527;

    // 0x1417d8f13: cmp sil, dil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8f27: mov qword ptr [rbp - 0x318], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v5581;

    // 0x1417d8f58: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f61: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f6c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f83: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v5747;

    // 0x1417d8fdb: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v5869;

    // 0x1417d8fe2: cmp dl, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8fe8: test dl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8ffb: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v5932;

    // 0x1417d902d: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9035: cmp al, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d903d: test al, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9054: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6098;

    // 0x1417d90a5: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6193;

    // 0x1417d90b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6220;

    // 0x1417d90c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6250;

    // 0x1417d90d0: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v4856;

    // 0x1417d90e4: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v6301;

    // 0x1417d90f2: test al, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d90fb: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v6337;

    // 0x1417d9102: cmp bl, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9113: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v6389;

    // 0x1417d913e: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v6444;

    // 0x1417d9153: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6473;

    // 0x1417d915e: test dil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9170: cmp dl, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d917a: test cl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9190: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6592;

    // 0x1417d91b8: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6621;

    // 0x1417d91db: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6686;

    // 0x1417d920e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6750;

    // 0x1417d923f: test cl, cl
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9248: cmp cl, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d926e: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d927f: cmp al, r8b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9288: test al, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d92ce: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7106;

    // 0x1417d92eb: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d92f6: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1417d92fc: cmp dil, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9312: mov dword ptr [rbp - 0x198], r10d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1417d933b: cmp bl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9340: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d934c: test al, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9363: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1417d93a8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x7b;
    *(uint64_t*)0x7fff001fedc8 = v7450;

    // 0x1417d93b3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7470;

    // 0x1417d93c6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7505;

    // 0x1417d93de: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7538;

    // 0x1417d93ec: test dl, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d93f5: mov dword ptr [rbp - 0x184], esi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1417d93fb: cmp dl, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d940e: mov dword ptr [rbp - 0x180], edi
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1417d942c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7665;

    // 0x1417d9441: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7694;

    // 0x1417d944f: test al, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d945e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9465: test cl, cl
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d947c: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1417d94db: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0xcd;
    *(uint8_t*)0x7fff001fec86 = 0xc6;
    *(uint8_t*)0x7fff001fec85 = 0x63;
    *(uint8_t*)0x7fff001fec84 = 0x4f;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0x95;
    *(uint8_t*)0x7fff001fec81 = 0x5b;
    *(uint64_t*)0x7fff001fec80 = v7869;

    // 0x1417d94e6: mov dword ptr [rbp - 0x18c], esi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1417d94ec: cmp dil, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d94f3: test al, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9508: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1417d952c: test dl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d953a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d953f: test r12b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d955c: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1417d95a3: test dil, dil
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d95ad: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v8300;

    // 0x1417d95b4: cmp dil, sil
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d95c8: mov qword ptr [rbp - 0x2f0], rdi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v8354;

    // 0x1417d95fb: cmp al, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9602: test dl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d960d: test al, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9624: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8520;

    // 0x1417d9689: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8647;

    // 0x1417d9690: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9696: test bl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d96aa: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8710;

    // 0x1417d96d7: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d96e9: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d96ee: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9704: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v8861;

    // 0x1417d9753: mov qword ptr [rbp - 0x308], r13
    *(uint8_t*)0x7fff001feb2f = 0x7b;
    *(uint8_t*)0x7fff001feb2e = 0x5e;
    *(uint8_t*)0x7fff001feb2d = 0x5b;
    *(uint8_t*)0x7fff001feb2c = 0xa4;
    *(uint8_t*)0x7fff001feb2b = 0xef;
    *(uint8_t*)0x7fff001feb2a = 0xf;
    *(uint8_t*)0x7fff001feb29 = 0xeb;
    *(uint64_t*)0x7fff001feb28 = v7446;

    // 0x1417d975d: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9766: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8991;

    // 0x1417d976d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9781: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v9045;

    // 0x1417d97b0: test dl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d97b8: cmp al, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d97c0: test al, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d97d7: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v9209;

    // 0x1417d9824: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9301;

    // 0x1417d982b: cmp al, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9830: test al, al
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9850: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9370;

    // 0x1417d987b: cmp sil, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9881: test r8b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d988c: test sil, sil
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d98a7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9520;

    // 0x1417d991a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9654;

    // 0x1417d9967: cmp bl, al
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d996d: test sil, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d999b: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d99a2: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d99b0: test dl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d99f3: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10018;

    // 0x1417d9a13: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1417d9a19: cmp bl, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9a1f: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9a3d: mov dword ptr [rbp - 0x15c], r8d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1417d9a5d: cmp r11b, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9a63: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9a71: test cl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9a93: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1417d9ade: test dil, dil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9ae8: mov dword ptr [rbp - 0x154], esi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x1417d9aee: cmp dil, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9b0a: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1417d9b2b: test al, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9b33: cmp cl, sil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9b3d: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9b5d: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1417d9b9c: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1417d9ba2: cmp al, sil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9ba8: test r8b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9bcc: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1417d9be1: cmp cl, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9be7: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9bf5: test r8b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9c1e: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1417d9c64: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11020;

    // 0x1417d9c6b: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d9c71: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d9c93: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v11092;

    // 0x1417d9cbb: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9cc6: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9ccf: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9cf7: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v11258;

    // 0x1417d9d49: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v11373;

    // 0x1417d9d50: cmp dil, sil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9d56: test dil, dil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9d78: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11445;

    // 0x1417d9d9c: test r11b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9da7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9db0: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9dd8: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v11609;

    // 0x1417d9e25: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11703;

    // 0x1417d9e2c: cmp cl, dil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9e32: test bl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d9e5b: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11777;

    // 0x1417d9e76: test dil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9e88: cmp al, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d9e8e: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9ebb: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11916;

    // 0x1417d9f16: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12032;

    // 0x1417d9f1a: cmp bl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d9f21: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9f43: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12104;

    // 0x1417d9f5f: cmp r11b, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417d9f65: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9f73: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9f9a: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v12253;

    // 0x1417da016: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x51;
    *(uint8_t*)0x7fff001fedfe = 0xd9;
    *(uint8_t*)0x7fff001fedfd = 0x45;
    *(uint8_t*)0x7fff001fedfc = 0xf4;
    *(uint8_t*)0x7fff001fedfb = 0x89;
    *(uint8_t*)0x7fff001fedfa = 0x2c;
    *(uint8_t*)0x7fff001fedf9 = 0xb7;
    *(uint64_t*)0x7fff001fedf8 = v12411;

    // 0x1417da025: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12428;

    // 0x1417da0ec: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12667;

    // 0x1417da132: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0x2c;
    *(uint8_t*)0x7fff001fed65 = 0xe6;
    *(uint8_t*)0x7fff001fed64 = 0xdf;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xce;
    *(uint8_t*)0x7fff001fed61 = 0xe9;
    *(uint64_t*)0x7fff001fed60 = v12747;

    // 0x1417da18e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da194: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12862;

    // 0x1417da1e3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da1e9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12972;

    // 0x1417da1f7: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1417da237: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da23d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13078;

    // 0x1417da24a: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1417da29b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da2a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13202;

    // 0x1417da2ae: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1417da2f1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da2f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13315;

    // 0x1417da304: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x1;
    *(uint32_t*)0x7fff001feca0 = 0x1;

    // 0x1417da347: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da34d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13421;

    // 0x1417da35a: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1417da3a6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da3ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13545;

    // 0x1417da3b7: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13558;

    // 0x1417da3f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da3fe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13653;

    // 0x1417da40c: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x1;
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x1417da44d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da453: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13757;

    // 0x1417da461: mov dword ptr [rbp - 0x174], r9d
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint32_t*)0x7fff001fecbc = 0x1;

    // 0x1417da4a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da4ab: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13863;

    // 0x1417da4b6: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint32_t*)0x7fff001feccc = 0x1;

    // 0x1417da4f9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da4ff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13969;

    // 0x1417da50d: mov dword ptr [rbp - 0x16c], esi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint32_t*)0x7fff001fecc4 = 0x1;

    // 0x1417da544: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001fea87 = 0x2f;
    *(uint8_t*)0x7fff001fea86 = 0xeb;
    *(uint8_t*)0x7fff001fea85 = 0xa5;
    *(uint8_t*)0x7fff001fea84 = 0xe6;
    *(uint8_t*)0x7fff001fea83 = 0x30;
    *(uint8_t*)0x7fff001fea82 = 0x6a;
    *(uint8_t*)0x7fff001fea81 = 0x5f;
    *(uint64_t*)0x7fff001fea80 = v14033;

    // 0x1417da560: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da56e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14094;

    // 0x1417da576: mov dword ptr [rbp - 0x168], edi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x1;
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x1417da63d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14344;

    // 0x1417da66d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14393;

    // 0x1417da688: mov qword ptr [rbp - 0x2a0], r15
    *(uint8_t*)0x7fff001feb97 = 0x2f;
    *(uint8_t*)0x7fff001feb96 = 0xeb;
    *(uint8_t*)0x7fff001feb95 = 0xa5;
    *(uint8_t*)0x7fff001feb94 = 0xe6;
    *(uint8_t*)0x7fff001feb93 = 0x30;
    *(uint8_t*)0x7fff001feb92 = 0x6a;
    *(uint8_t*)0x7fff001feb91 = 0x5f;
    *(uint64_t*)0x7fff001feb90 = v14240;

    // 0x1417da6c0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x404bc15b311ee685;

    // 0x1417da6f4: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v14558;

    // 0x1417da705: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x5;
    *(uint8_t*)0x7fff001fedb6 = 0x64;
    *(uint8_t*)0x7fff001fedb5 = 0x5f;
    *(uint8_t*)0x7fff001fedb4 = 0xf3;
    *(uint8_t*)0x7fff001fedb3 = 0x4;
    *(uint8_t*)0x7fff001fedb2 = 0x82;
    *(uint8_t*)0x7fff001fedb1 = 0xde;
    *(uint64_t*)0x7fff001fedb0 = v14587;

    // 0x1417da786: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xf7;
    *(uint8_t*)0x7fff001fee16 = 0x59;
    *(uint8_t*)0x7fff001fee15 = 0x2e;
    *(uint8_t*)0x7fff001fee14 = 0x75;
    *(uint8_t*)0x7fff001fee13 = 0xbd;
    *(uint8_t*)0x7fff001fee12 = 0x2f;
    *(uint8_t*)0x7fff001fee11 = 0x1a;
    *(uint64_t*)0x7fff001fee10 = v14753;

    // 0x1417dbe74: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v21796;

    // 0x1417dbe7b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v20869;

    // 0x1417dbe82: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v21828;

    // 0x1417dbe9b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v21873;
```
