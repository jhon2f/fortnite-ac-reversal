# Devirtualized pseudocode — chain driver_14042b889

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b889` |
| seed | `0x5a7b296e6ab9b36` |
| insns_emulated | `4000` |
| expected_insns | `910` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3a66cb3ece0567d0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 886 |
| raw mem_writes | 7272 |
| stmts after lifting | 8158 |
| constant-only writes before fold | 7527 |
| constant-only writes after fold  | 7527 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6688 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x55097919d8078aca
   rcx = 0xbc8a35fd27a3ad7e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3a66cb3ece0567d2
```

## CSE common sub-expressions

```
    t1 = (v2846 - v2831)
    t2 = (v2871 + v2856)
    t3 = (v3356 - v2831)
    t4 = (v2871 + v3369)
    t5 = (v2839 + v2831)
    t6 = (v4259 ^ v4257)
    t7 = (v4261 * v4257)
    t8 = (v4272 >> 0x3c)
    t9 = (v4281 >> 0x20)
   t10 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t11 = (v4290 ^ v4268)
   t12 = (v4306 ^ v4304)
   t13 = (v4308 * v4304)
   t14 = (v4319 >> 0x3c)
   t15 = (v4328 >> 0x20)
   t16 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t17 = (v4297 * v4257)
   t18 = (v4337 ^ v4315)
   t19 = (v4348 * v4304)
   t20 = (v4355 ^ v4344)
   t21 = (v4368 ^ v4366)
   t22 = (v4370 * v4366)
   t23 = (v4381 >> 0x3c)
   t24 = (v4390 >> 0x20)
   t25 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t26 = (v4406 ^ v4359)
   t27 = (v4399 ^ v4377)
   t28 = (v4415 * v4366)
   t29 = (v4422 ^ v4344)
   t30 = (v4433 ^ v4426)
   t31 = (v4435 | v4408)
   t32 = (v4255 ^ v4449)
   t33 = (v4451 * v4449)
   t34 = (v4462 >> 0x3c)
   t35 = (v4471 >> 0x20)
   t36 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t37 = (v4480 ^ v4458)
   t38 = (v4487 * v4449)
   t39 = (v4494 ^ v4344)
   t40 = (v4505 ^ v4498)
   t41 = (v4507 | v4442)
   t42 = concat(0x0, ((v4618 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4624)
   t44 = (v4968 + v4986)
   t45 = (v4968 + v4994)
   t46 = (v5008 + v5006)
   t47 = (v5060 + v4986)
   t48 = (v5060 + v4994)
   t49 = (v5051 + v5006)
   t50 = (v5150 + v4986)
   t51 = (v5150 + v4994)
   t52 = (v5141 + v5006)
   t53 = (v6000 - v5984)
   t54 = (v6146 - v6139)
   t55 = (v6156 + v6148)
   t56 = (v6190 + v6184)
   t57 = (v6616 - v6618)
   t58 = (v6648 + v6614)
   t59 = (v6614 * v6699)
   t60 = (v6701 + v6648)
   t61 = (v6719 - v6715)
   t62 = (v6665 - v6791)
   t63 = extract<63:56>(v2048)
   t64 = extract<55:48>(v2048)
   t65 = extract<47:40>(v2048)
   t66 = extract<39:32>(v2048)
   t67 = extract<31:24>(v2048)
   t68 = extract<23:16>(v2048)
   t69 = extract<15:8>(v2048)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2056)
   t92 = extract<55:48>(v2056)
   t93 = extract<47:40>(v2056)
   t94 = extract<39:32>(v2056)
   t95 = extract<31:24>(v2056)
   t96 = extract<23:16>(v2056)
   t97 = extract<15:8>(v2056)
   t98 = extract<63:56>(v2051)
   t99 = extract<55:48>(v2051)
  t100 = extract<47:40>(v2051)
  t101 = extract<39:32>(v2051)
  t102 = extract<31:24>(v2051)
  t103 = extract<23:16>(v2051)
  t104 = extract<15:8>(v2051)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2055)
  t113 = extract<55:48>(v2055)
  t114 = extract<47:40>(v2055)
  t115 = extract<39:32>(v2055)
  t116 = extract<31:24>(v2055)
  t117 = extract<23:16>(v2055)
  t118 = extract<15:8>(v2055)
  t119 = extract<63:56>(v2057)
  t120 = extract<55:48>(v2057)
  t121 = extract<47:40>(v2057)
  t122 = extract<39:32>(v2057)
  t123 = extract<31:24>(v2057)
  t124 = extract<23:16>(v2057)
  t125 = extract<15:8>(v2057)
  t126 = extract<63:56>(v2403)
  t127 = extract<55:48>(v2403)
  t128 = extract<47:40>(v2403)
  t129 = extract<39:32>(v2403)
  t130 = extract<31:24>(v2403)
  t131 = extract<23:16>(v2403)
  t132 = extract<15:8>(v2403)
  t133 = extract<63:56>(v2059)
  t134 = extract<55:48>(v2059)
  t135 = extract<47:40>(v2059)
  t136 = extract<39:32>(v2059)
  t137 = extract<31:24>(v2059)
  t138 = extract<23:16>(v2059)
  t139 = extract<15:8>(v2059)
  t140 = extract<63:56>(v2049)
  t141 = extract<55:48>(v2049)
  t142 = extract<47:40>(v2049)
  t143 = extract<39:32>(v2049)
  t144 = extract<31:24>(v2049)
  t145 = extract<23:16>(v2049)
  t146 = extract<15:8>(v2049)
  t147 = extract<63:56>(v2848)
  t148 = extract<55:48>(v2848)
  t149 = extract<47:40>(v2848)
  t150 = extract<39:32>(v2848)
  t151 = extract<31:24>(v2848)
  t152 = extract<23:16>(v2848)
  t153 = extract<15:8>(v2848)
  t154 = extract<63:56>(v2831)
  t155 = extract<55:48>(v2831)
  t156 = extract<47:40>(v2831)
  t157 = extract<39:32>(v2831)
  t158 = extract<31:24>(v2831)
  t159 = extract<23:16>(v2831)
  t160 = extract<15:8>(v2831)
  t161 = extract<63:56>(v3369)
  t162 = extract<55:48>(v3369)
  t163 = extract<47:40>(v3369)
  t164 = extract<39:32>(v3369)
  t165 = extract<31:24>(v3369)
  t166 = extract<23:16>(v3369)
  t167 = extract<15:8>(v3369)
  t168 = extract<63:56>(v3446)
  t169 = extract<55:48>(v3446)
  t170 = extract<47:40>(v3446)
  t171 = extract<39:32>(v3446)
  t172 = extract<31:24>(v3446)
  t173 = extract<23:16>(v3446)
  t174 = extract<15:8>(v3446)
  t175 = (extract<31:0>(v4622) | 0x598492)
  t176 = extract<63:56>(v4828)
  t177 = extract<55:48>(v4828)
  t178 = extract<47:40>(v4828)
  t179 = extract<39:32>(v4828)
  t180 = extract<31:24>(v4828)
  t181 = extract<23:16>(v4828)
  t182 = extract<15:8>(v4828)
  t183 = extract<63:56>(v4841)
  t184 = extract<55:48>(v4841)
  t185 = extract<47:40>(v4841)
  t186 = extract<39:32>(v4841)
  t187 = extract<31:24>(v4841)
  t188 = extract<23:16>(v4841)
  t189 = extract<15:8>(v4841)
  t190 = extract<63:56>(v4895)
  t191 = extract<55:48>(v4895)
  t192 = extract<47:40>(v4895)
  t193 = extract<39:32>(v4895)
  t194 = extract<31:24>(v4895)
  t195 = extract<23:16>(v4895)
  t196 = extract<15:8>(v4895)
  t197 = extract<63:56>(v6198)
  t198 = extract<55:48>(v6198)
  t199 = extract<47:40>(v6198)
  t200 = extract<39:32>(v6198)
  t201 = extract<31:24>(v6198)
  t202 = extract<23:16>(v6198)
  t203 = extract<15:8>(v6198)
  t204 = extract<63:56>(v7441)
  t205 = extract<55:48>(v7441)
  t206 = extract<47:40>(v7441)
  t207 = extract<39:32>(v7441)
  t208 = extract<31:24>(v7441)
  t209 = extract<23:16>(v7441)
  t210 = extract<15:8>(v7441)
  t211 = extract<63:56>(v7473)
  t212 = extract<55:48>(v7473)
  t213 = extract<47:40>(v7473)
  t214 = extract<39:32>(v7473)
  t215 = extract<31:24>(v7473)
  t216 = extract<23:16>(v7473)
  t217 = extract<15:8>(v7473)
  t218 = extract<63:56>(v7471)
  t219 = extract<55:48>(v7471)
  t220 = extract<47:40>(v7471)
  t221 = extract<39:32>(v7471)
  t222 = extract<31:24>(v7471)
  t223 = extract<23:16>(v7471)
  t224 = extract<15:8>(v7471)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14187f15e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141773cda: mov rbp, rsp
    rbp = v2809;

    // 0x141773ce4: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141773cec: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141773cf4: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x141773d10: sub rax, r14
    rax = t1;

    // 0x141773d13: mov r15, rax
    r15 = v2848;

    // 0x141773d31: mov rdi, r10
    rdi = v2833;

    // 0x141773d34: xor rdi, rsi
    rdi = v2879;

    // 0x141773d3b: mov rcx, rdi
    rcx = v2890;

    // 0x141773d42: mov rdx, rdi
    rdx = v2890;

    // 0x141773d59: mov r8, r10
    r8 = v2833;

    // 0x141773d5c: xor r8, rdi
    r8 = v2926;

    // 0x141773d63: mov rcx, r8
    rcx = v2937;

    // 0x141773d6a: mov r11, r8
    r11 = v2937;

    // 0x141773daa: mov rsi, r10
    rsi = v2833;

    // 0x141773dad: xor rsi, rdx
    rsi = v3026;

    // 0x141773db4: mov rcx, rsi
    rcx = v3037;

    // 0x141773dbb: mov rdi, rsi
    rdi = v3037;

    // 0x141773dfc: mov rsi, r10
    rsi = v2833;

    // 0x141773dff: xor rsi, rdx
    rsi = v3133;

    // 0x141773e06: mov rcx, rsi
    rcx = v3144;

    // 0x141773e0d: mov rdi, rsi
    rdi = v3144;

    // 0x141773e52: lea rcx, [rax + r15]
    rcx = t2;

    // 0x141773ebd: sub rdi, r14
    rdi = t3;

    // 0x141773ec4: add rax, rdi
    rax = t4;

    // 0x141773ec7: sub rax, rcx
    rax = v3388;

    // 0x141773eca: add r13, r14
    r13 = t5;

    // 0x141773ecd: add r13, rcx
    r13 = v3404;

    // 0x141773ee3: add r13, rax
    r13 = v3412;

    // 0x141773f22: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x141773f34: mov rdx, rcx
    rdx = v3532;

    // 0x141773f37: mov rsi, rcx
    rsi = v3532;

    // 0x141773f41: mov rcx, rdx
    rcx = v3547;

    // 0x141773f48: mov rdi, rdx
    rdi = v3547;

    // 0x141773f59: mov r14, rdi
    r14 = v3583;

    // 0x141773f66: mov rdx, rsi
    rdx = v3538;

    // 0x141773f70: mov rcx, rdx
    rcx = v3600;

    // 0x141773f77: mov r11, rdx
    r11 = v3600;

    // 0x141773f7e: shr r11, cl
    r11 = v3615;

    // 0x141773f8b: mov r8, rsi
    r8 = v3538;

    // 0x141773f99: mov rcx, r8
    rcx = v3651;

    // 0x141773fa0: mov r9, r8
    r9 = v3651;

    // 0x141773fc2: mov rdi, rsi
    rdi = v3538;

    // 0x141773fcc: mov rcx, rdi
    rcx = v3713;

    // 0x141773fd3: mov rsi, rdi
    rsi = v3713;

    // 0x141773fe7: mov r13, r10
    r13 = v2833;

    // 0x141773fea: xor r13, rbx
    r13 = v3742;

    // 0x141773ff1: mov rcx, r13
    rcx = v3753;

    // 0x141773ffc: mov r15, r13
    r15 = v3753;

    // 0x14177401e: mov r13, r10
    r13 = v2833;

    // 0x141774021: xor r13, rbx
    r13 = v3815;

    // 0x141774028: mov rcx, r13
    rcx = v3826;

    // 0x14177402f: mov rdx, r13
    rdx = v3826;

    // 0x141774043: mov rdi, r10
    rdi = v2833;

    // 0x14177404d: xor rdi, r8
    rdi = v3855;

    // 0x141774054: mov rcx, rdi
    rcx = v3877;

    // 0x14177405b: mov rax, rdi
    rax = v3877;

    // 0x14177407d: mov r8, r10
    r8 = v2833;

    // 0x141774080: xor r8, rdi
    r8 = v3928;

    // 0x141774087: mov rcx, r8
    rcx = v3939;

    // 0x14177408e: mov r13, r8
    r13 = v3939;

    // 0x141774120: mov rsi, rdx
    rsi = v4159;

    // 0x141774163: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141774172: mov r8, rax
    r8 = v4255;

    // 0x141774175: xor r8, rsi
    r8 = t6;

    // 0x141774178: imul r8, rsi
    r8 = t7;

    // 0x14177417c: mov rcx, r8
    rcx = v4268;

    // 0x14177417f: shr rcx, 0x3c
    rcx = t8;

    // 0x141774183: mov rdx, r8
    rdx = v4268;

    // 0x141774186: shr rdx, 0x20
    rdx = t9;

    // 0x14177418a: shr rdx, cl
    rdx = t10;

    // 0x14177418d: xor rdx, r8
    rdx = t11;

    // 0x14177419a: mov r9, rax
    r9 = v4255;

    // 0x14177419d: xor r9, r8
    r9 = t12;

    // 0x1417741a0: imul r9, r8
    r9 = t13;

    // 0x1417741a4: mov rcx, r9
    rcx = v4315;

    // 0x1417741a7: shr rcx, 0x3c
    rcx = t14;

    // 0x1417741ab: mov r11, r9
    r11 = v4315;

    // 0x1417741ae: shr r11, 0x20
    r11 = t15;

    // 0x1417741b2: shr r11, cl
    r11 = t16;

    // 0x1417741b5: imul rdx, rsi
    rdx = t17;

    // 0x1417741b9: xor r11, r9
    r11 = t18;

    // 0x1417741bc: imul r11, r8
    r11 = t19;

    // 0x1417741c0: xor r11, rdx
    r11 = t20;

    // 0x1417741cd: mov r8, rax
    r8 = v4255;

    // 0x1417741d0: xor r8, rsi
    r8 = t21;

    // 0x1417741d3: imul r8, rsi
    r8 = t22;

    // 0x1417741d7: mov rcx, r8
    rcx = v4377;

    // 0x1417741da: shr rcx, 0x3c
    rcx = t23;

    // 0x1417741de: mov r9, r8
    r9 = v4377;

    // 0x1417741e1: shr r9, 0x20
    r9 = t24;

    // 0x1417741e5: shr r9, cl
    r9 = t25;

    // 0x1417741f2: xor rcx, r11
    rcx = t26;

    // 0x1417741f5: xor r9, r8
    r9 = t27;

    // 0x1417741f8: imul r9, rsi
    r9 = t28;

    // 0x1417741fc: xor r9, rdx
    r9 = t29;

    // 0x141774209: xor rsi, r9
    rsi = t30;

    // 0x14177420c: or rsi, rcx
    rsi = t31;

    // 0x141774219: xor rax, r8
    rax = t32;

    // 0x14177421c: imul rax, r8
    rax = t33;

    // 0x141774220: mov rcx, rax
    rcx = v4458;

    // 0x141774223: shr rcx, 0x3c
    rcx = t34;

    // 0x141774227: mov r9, rax
    r9 = v4458;

    // 0x14177422a: shr r9, 0x20
    r9 = t35;

    // 0x14177422e: shr r9, cl
    r9 = t36;

    // 0x141774231: xor r9, rax
    r9 = t37;

    // 0x141774234: imul r9, r8
    r9 = t38;

    // 0x141774238: xor r9, rdx
    r9 = t39;

    // 0x141774245: xor rcx, r9
    rcx = t40;

    // 0x141774248: mov rax, qword ptr [rbp - 0x70]
    rax = v3538;

    // 0x14177425f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2835;

    // 0x141774274: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3235;

    // 0x141774290: or rcx, rsi
    rcx = t41;

    // 0x141774298: sete cl
    rcx = t42;

    // 0x14177429b: or ecx, edx
    rcx = t43;

    // 0x1417742a3: mov rdi, rcx
    rdi = v4639;

    // 0x1417742b4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4237;

    // 0x1417742b8: or rcx, rbx
    rcx = v4527;

    // 0x1417742c2: mov rdx, rcx
    rdx = v4670;

    // 0x1417742c5: or rdx, r10
    rdx = v4560;

    // 0x1417742fd: imul rcx, rax
    rcx = v4776;

    // 0x141774321: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x141774334: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14177433b: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141774346: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141774351: mov r10, qword ptr [rax + 0xa8]
    r10 = v2315;

    // 0x141774358: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141774382: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141774390: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x14177439b: mov rdx, qword ptr [rax + 0x1a0]
    rdx = v2742;

    // 0x1417743b3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3446;

    // 0x1417743e5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2848;

    // 0x1417743e9: lea rdi, [rax + rdx]
    rdi = t44;

    // 0x1417743f1: mov r13, qword ptr [rbp - 0x30]
    r13 = v3369;

    // 0x1417743f5: lea r8, [rax + r13]
    r8 = t45;

    // 0x1417743f9: sub r8, rdi
    r8 = v4996;

    // 0x1417743fc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2831;

    // 0x141774403: add rdi, rbx
    rdi = v4978;

    // 0x141774406: add rdi, rcx
    rdi = t46;

    // 0x141774409: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3429;

    // 0x141774433: lea r9, [r8 + rdx]
    r9 = t47;

    // 0x14177443b: add r8, r13
    r8 = t48;

    // 0x14177443e: sub r8, r9
    r8 = v5074;

    // 0x141774441: add rdi, rcx
    rdi = t49;

    // 0x141774444: add rdi, r9
    rdi = v5090;

    // 0x14177444b: add rdi, r8
    rdi = v5098;

    // 0x141774477: lea r9, [r8 + rdx]
    r9 = t50;

    // 0x14177447f: add r8, r13
    r8 = t51;

    // 0x141774482: sub r8, r9
    r8 = v5164;

    // 0x141774485: add rdi, rcx
    rdi = t52;

    // 0x141774488: add rdi, r9
    rdi = v5180;

    // 0x14177448f: add rdi, r8
    rdi = v5188;

    // 0x1417744a5: add rcx, rdx
    rcx = v5006;

    // 0x1417744a8: mov r8, r13
    r8 = v4994;

    // 0x1417744ab: sub r8, rdx
    r8 = v5241;

    // 0x1417744c4: mov r9, rdx
    r9 = v5276;

    // 0x1417744f6: add rdi, r8
    rdi = v5339;

    // 0x141774506: mov r12, r15
    r12 = v4547;

    // 0x141774527: mov r11, qword ptr [rbp - 0x70]
    r11 = v3538;

    // 0x141774532: mov rcx, r11
    rcx = v5395;

    // 0x141774539: mov r13, r11
    r13 = v5395;

    // 0x14177457b: mov r10, r8
    r10 = v5469;

    // 0x14177457e: sub r10, rcx
    r10 = v5471;

    // 0x141774586: add r10, rcx
    r10 = v5465;

    // 0x141774599: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2833;

    // 0x1417745a0: mov r15, rsi
    r15 = v5504;

    // 0x1417745a3: xor r15, r9
    r15 = v5502;

    // 0x1417745aa: mov rcx, r15
    rcx = v5515;

    // 0x1417745b1: mov r14, r15
    r14 = v5515;

    // 0x1417745d7: mov r9, rsi
    r9 = v5504;

    // 0x1417745da: xor r9, rdi
    r9 = v5571;

    // 0x1417745e1: mov rcx, r9
    rcx = v5582;

    // 0x1417745e8: mov r15, r9
    r15 = v5582;

    // 0x14177460e: sub r9, r10
    r9 = v5636;

    // 0x141774611: imul r9, qword ptr [rbp - 0x60]
    r9 = v5638;

    // 0x141774616: mov rcx, r14
    rcx = v5611;

    // 0x141774619: sub rcx, r10
    rcx = v5650;

    // 0x141774630: mov rbx, rax
    rbx = v5553;

    // 0x141774633: sub r15, r10
    r15 = v5629;

    // 0x141774639: sub r15, rcx
    r15 = v5692;

    // 0x141774649: add rcx, r9
    rcx = v5646;

    // 0x141774651: mov rax, qword ptr [rbp - 0x10]
    rax = v3290;

    // 0x14177465b: lea r12, [r10 + rcx]
    r12 = v5718;

    // 0x14177465f: add r12, rdi
    r12 = v5741;

    // 0x141774669: mov r9, r12
    r9 = v5751;

    // 0x141774670: mov rsi, rax
    rsi = v5759;

    // 0x141774673: sub r12, r9
    r12 = v5751;

    // 0x141774679: add r10, qword ptr [rbp - 0x20]
    r10 = v4815;

    // 0x141774680: add r10, rdi
    r10 = v5793;

    // 0x141774683: add r10, r9
    r10 = v5801;

    // 0x141774686: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4639;

    // 0x14177469e: add r10, r12
    r10 = v5825;

    // 0x1417746b2: add rcx, rcx
    rcx = v5854;

    // 0x1417746bf: add rdi, rdx
    rdi = v5869;

    // 0x1417746c2: mov r9, rdi
    r9 = v5871;

    // 0x1417746c5: sub rdi, rcx
    rdi = v5871;

    // 0x1417746d2: mov rax, rdx
    rax = v5306;

    // 0x1417746db: mov rcx, rdx
    rcx = v5306;

    // 0x141774707: mov rax, qword ptr [rbp - 0x138]
    rax = v3202;

    // 0x141774715: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4828;

    // 0x14177471c: sub r8, rcx
    r8 = t53;

    // 0x14177471f: mov r12, r15
    r12 = v5817;

    // 0x141774722: mov rdx, r15
    rdx = v5817;

    // 0x141774725: or rdx, rsi
    rdx = v5767;

    // 0x141774728: mov r11, rsi
    r11 = v5767;

    // 0x14177474b: mov rax, rbx
    rax = v5682;

    // 0x14177475f: or rdi, rdx
    rdi = v6014;

    // 0x141774766: add rdi, rcx
    rdi = v5984;

    // 0x141774769: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2673;

    // 0x141774782: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4841;

    // 0x141774789: sub rsi, rcx
    rsi = t54;

    // 0x141774796: add rdx, rsi
    rdx = t55;

    // 0x141774799: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4742;

    // 0x1417747a3: or rsi, r12
    rsi = v6168;

    // 0x1417747a6: mov r8, r12
    r8 = v6010;

    // 0x1417747a9: imul rsi, rdx
    rsi = v6158;

    // 0x1417747ba: add rdx, rsi
    rdx = t56;

    // 0x1417747c1: mov r10, qword ptr [rbp - 0x88]
    r10 = v2833;

    // 0x1417747c8: mov rdx, r10
    rdx = v6217;

    // 0x1417747cb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4908;

    // 0x1417747e1: mov rcx, rdi
    rcx = v6221;

    // 0x1417747e4: mov r12, rdi
    r12 = v6221;

    // 0x1417747ef: add r9, rcx
    r9 = v6241;

    // 0x1417747f2: lea rcx, [r9 + r10]
    rcx = v6249;

    // 0x141774804: add r10, r9
    r10 = v6249;

    // 0x141774807: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4690;

    // 0x14177480e: imul rsi, rcx
    rsi = v6257;

    // 0x141774819: add r10, rsi
    r10 = v6275;

    // 0x14177481c: add rdx, r12
    rdx = v6239;

    // 0x141774826: mov rdi, rcx
    rdi = v6311;

    // 0x141774831: lea r9, [r10 + rdi]
    r9 = v6291;

    // 0x141774835: sub rcx, rdi
    rcx = v6311;

    // 0x141774838: add rdx, rdi
    rdx = v6321;

    // 0x141774842: sub rcx, r9
    rcx = v6335;

    // 0x141774845: add rdx, r9
    rdx = v6359;

    // 0x14177484c: mov r11, r8
    r11 = v6182;

    // 0x14177484f: add rdx, rcx
    rdx = v6379;

    // 0x141774852: mov r12, rbx
    r12 = v6113;

    // 0x14177485c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4800;

    // 0x14177486a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4882;

    // 0x141774882: mov r10, qword ptr [rbp - 0x118]
    r10 = v4869;

    // 0x1417748a0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3290;

    // 0x1417748a4: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2835;

    // 0x1417748aa: or rdx, r15
    rdx = v6459;

    // 0x1417748ad: mov rax, qword ptr [rbp - 0xa0]
    rax = v4059;

    // 0x1417748c3: or rax, rdx
    rax = v6477;

    // 0x1417748c6: mov rdi, rax
    rdi = v6511;

    // 0x1417748cf: mov rax, qword ptr [rbp - 0x160]
    rax = v3222;

    // 0x1417748db: or rax, rdi
    rax = v6518;

    // 0x1417748de: or rax, r8
    rax = v6182;

    // 0x1417748e8: add rdx, r10
    rdx = v6559;

    // 0x1417748eb: add rax, qword ptr [rbp - 0xb0]
    rax = v3494;

    // 0x141774909: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4895;

    // 0x141774910: mov rax, rsi
    rax = v6614;

    // 0x141774913: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4921;

    // 0x14177491a: sub rax, rdx
    rax = t57;

    // 0x14177491d: mov r10, qword ptr [rbp - 0x58]
    r10 = v4527;

    // 0x14177492f: mov rcx, rdx
    rcx = v6618;

    // 0x141774932: mov r8, rdx
    r8 = v6618;

    // 0x14177493d: add r9, rcx
    r9 = v6640;

    // 0x14177494d: lea rdx, [r9 + rsi]
    rdx = t58;

    // 0x141774951: mov r15, qword ptr [rbp - 0x130]
    r15 = v4670;

    // 0x14177495f: sub rdi, r15
    rdi = v6673;

    // 0x141774979: imul rsi, rdi
    rsi = t59;

    // 0x14177497d: add rsi, r9
    rsi = t60;

    // 0x141774980: mov r9, rcx
    r9 = v6691;

    // 0x141774983: imul r9, qword ptr [rbp - 0x60]
    r9 = v6713;

    // 0x141774988: sub rsi, r15
    rsi = v6705;

    // 0x14177498b: sub rsi, r9
    rsi = t61;

    // 0x14177498e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5682;

    // 0x141774996: add rsi, r9
    rsi = v6715;

    // 0x141774999: add rax, r8
    rax = v6638;

    // 0x1417749a3: add rax, r15
    rax = v6757;

    // 0x1417749a6: lea rdi, [rsi + r15]
    rdi = v6741;

    // 0x1417749b2: add rdi, rcx
    rdi = v6777;

    // 0x1417749b5: add rax, rcx
    rax = v6779;

    // 0x1417749b8: sub rdx, rdi
    rdx = t62;

    // 0x1417749be: mov r8, qword ptr [rbp - 0x38]
    r8 = v5767;

    // 0x1417749c6: sub rdx, rdi
    rdx = v6807;

    // 0x1417749c9: add rax, rdi
    rax = v6799;

    // 0x1417749d0: add rax, rdx
    rax = v6837;

    // 0x1417749f6: mov r15, qword ptr [rbp - 0x68]
    r15 = v4237;

    // 0x1417749fe: mov rsi, r14
    rsi = v5611;

    // 0x141774a01: sub rsi, rax
    rsi = v6894;

    // 0x141774a11: mov r13, rbx
    r13 = v6735;

    // 0x141774a18: add rsi, rax
    rsi = v6890;

    // 0x141774a1f: mov r14, rsi
    r14 = v6920;

    // 0x141774a22: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4815;

    // 0x141774a26: add rsi, rdx
    rsi = v6934;

    // 0x141774a2d: sub rdx, rcx
    rdx = v6934;

    // 0x141774a3d: mov rdx, rax
    rdx = v6965;

    // 0x141774a40: mov rdi, r10
    rdi = v6628;

    // 0x141774a47: add rcx, rdx
    rcx = v6977;

    // 0x141774a4a: sub rax, rdx
    rax = v6965;

    // 0x141774a65: lea r10, [rdx + rsi]
    r10 = v7003;

    // 0x141774a6d: sub rdx, r10
    rdx = v6999;

    // 0x141774a7a: lea rbx, [rdx + r9]
    rbx = v7019;

    // 0x141774a7e: imul rbx, qword ptr [rbp - 0x60]
    rbx = v7021;

    // 0x141774a86: mov rdi, rdx
    rdi = v7027;

    // 0x141774a8d: or r13, r8
    r13 = v6823;

    // 0x141774a90: mov r12, rcx
    r12 = v6981;

    // 0x141774a9a: sub rax, r12
    rax = v6989;

    // 0x141774a9d: add r12, rcx
    r12 = v6981;

    // 0x141774aaa: add rcx, r12
    rcx = v7078;

    // 0x141774ab1: add rcx, rax
    rcx = v7080;

    // 0x141774ab4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x141774abf: mov rax, qword ptr [rbp - 0x158]
    rax = v4208;

    // 0x141774acd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4146;

    // 0x141774ad7: or rcx, r13
    rcx = v7124;

    // 0x141774ae4: mov r13, qword ptr [rbp - 0x90]
    r13 = v4921;

    // 0x141774aee: imul rax, rcx
    rax = v7142;

    // 0x141774af2: mov r12, rcx
    r12 = v7131;

    // 0x141774b09: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3538;

    // 0x141774b10: imul rax, r12
    rax = v7179;

    // 0x141774b33: add rax, r14
    rax = v7212;

    // 0x141774b3d: mov r12, rsi
    r12 = v7100;

    // 0x141774b55: sub rdx, rdi
    rdx = v7027;

    // 0x141774b60: sub rdx, r9
    rdx = v7267;

    // 0x141774b67: sub rdx, r8
    rdx = v7287;

    // 0x141774b7b: add rsi, qword ptr [rbp - 0x98]
    rsi = v4856;

    // 0x141774b82: add rsi, r10
    rsi = v7321;

    // 0x141774b88: add rsi, rdi
    rsi = v7337;

    // 0x141774b8b: add rsi, r9
    rsi = v7345;

    // 0x141774b8e: add rsi, r8
    rsi = v7353;

    // 0x141774b91: add rsi, rdx
    rsi = v7361;

    // 0x141774bac: pop rbp
    rbp = v2057;

    // 0x1403af054: mov rsp, r12
    rsp = v7251;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6105;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6198;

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
    rax = v6385;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6406;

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
    rdx = v6849;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7477;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7421;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7421;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7551;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7551;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0xd5a3d7d02be8aa01;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0xbc8a35fd27a3ad7e;

    // 0x1401b08ed: xor r8, rax
    r8 = 0x85f3ffebf7f4af8e;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x55097919d8078aca;

    // 0x1401b0905: sub r9, rax
    r9 = 0x3a66cb3ece055068;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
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
    *(uint8_t*)0x7fff001fee77 = t70;
    *(uint8_t*)0x7fff001fee76 = t71;
    *(uint8_t*)0x7fff001fee75 = t72;
    *(uint8_t*)0x7fff001fee74 = t73;
    *(uint8_t*)0x7fff001fee73 = t74;
    *(uint8_t*)0x7fff001fee72 = t75;
    *(uint8_t*)0x7fff001fee71 = t76;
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
    *(uint8_t*)0x7fff001fee97 = t77;
    *(uint8_t*)0x7fff001fee96 = t78;
    *(uint8_t*)0x7fff001fee95 = t79;
    *(uint8_t*)0x7fff001fee94 = t80;
    *(uint8_t*)0x7fff001fee93 = t81;
    *(uint8_t*)0x7fff001fee92 = t82;
    *(uint8_t*)0x7fff001fee91 = t83;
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
    *(uint8_t*)0x7fff001feecf = t84;
    *(uint8_t*)0x7fff001feece = t85;
    *(uint8_t*)0x7fff001feecd = t86;
    *(uint8_t*)0x7fff001feecc = t87;
    *(uint8_t*)0x7fff001feecb = t88;
    *(uint8_t*)0x7fff001feeca = t89;
    *(uint8_t*)0x7fff001feec9 = t90;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t91;
    *(uint8_t*)0x7fff001fee26 = t92;
    *(uint8_t*)0x7fff001fee25 = t93;
    *(uint8_t*)0x7fff001fee24 = t94;
    *(uint8_t*)0x7fff001fee23 = t95;
    *(uint8_t*)0x7fff001fee22 = t96;
    *(uint8_t*)0x7fff001fee21 = t97;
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
    *(uint8_t*)0x7fff001fef2f = t98;
    *(uint8_t*)0x7fff001fef2e = t99;
    *(uint8_t*)0x7fff001fef2d = t100;
    *(uint8_t*)0x7fff001fef2c = t101;
    *(uint8_t*)0x7fff001fef2b = t102;
    *(uint8_t*)0x7fff001fef2a = t103;
    *(uint8_t*)0x7fff001fef29 = t104;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t105;
    *(uint8_t*)0x7fff001fef3e = t106;
    *(uint8_t*)0x7fff001fef3d = t107;
    *(uint8_t*)0x7fff001fef3c = t108;
    *(uint8_t*)0x7fff001fef3b = t109;
    *(uint8_t*)0x7fff001fef3a = t110;
    *(uint8_t*)0x7fff001fef39 = t111;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t112;
    *(uint8_t*)0x7fff001fef46 = t113;
    *(uint8_t*)0x7fff001fef45 = t114;
    *(uint8_t*)0x7fff001fef44 = t115;
    *(uint8_t*)0x7fff001fef43 = t116;
    *(uint8_t*)0x7fff001fef42 = t117;
    *(uint8_t*)0x7fff001fef41 = t118;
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
    *(uint8_t*)0x7fff001fef67 = t119;
    *(uint8_t*)0x7fff001fef66 = t120;
    *(uint8_t*)0x7fff001fef65 = t121;
    *(uint8_t*)0x7fff001fef64 = t122;
    *(uint8_t*)0x7fff001fef63 = t123;
    *(uint8_t*)0x7fff001fef62 = t124;
    *(uint8_t*)0x7fff001fef61 = t125;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t126;
    *(uint8_t*)0x7fff001fef96 = t127;
    *(uint8_t*)0x7fff001fef95 = t128;
    *(uint8_t*)0x7fff001fef94 = t129;
    *(uint8_t*)0x7fff001fef93 = t130;
    *(uint8_t*)0x7fff001fef92 = t131;
    *(uint8_t*)0x7fff001fef91 = t132;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t133;
    *(uint8_t*)0x7fff001fef9e = t134;
    *(uint8_t*)0x7fff001fef9d = t135;
    *(uint8_t*)0x7fff001fef9c = t136;
    *(uint8_t*)0x7fff001fef9b = t137;
    *(uint8_t*)0x7fff001fef9a = t138;
    *(uint8_t*)0x7fff001fef99 = t139;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t140;
    *(uint8_t*)0x7fff001fefb6 = t141;
    *(uint8_t*)0x7fff001fefb5 = t142;
    *(uint8_t*)0x7fff001fefb4 = t143;
    *(uint8_t*)0x7fff001fefb3 = t144;
    *(uint8_t*)0x7fff001fefb2 = t145;
    *(uint8_t*)0x7fff001fefb1 = t146;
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

    // 0x14042b8a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14187f16f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14187f17d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14187f18f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14187f1a1: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14187f1b6: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141773cd9: push rbp
    *(uint8_t*)0x7fff001fee37 = t119;
    *(uint8_t*)0x7fff001fee36 = t120;
    *(uint8_t*)0x7fff001fee35 = t121;
    *(uint8_t*)0x7fff001fee34 = t122;
    *(uint8_t*)0x7fff001fee33 = t123;
    *(uint8_t*)0x7fff001fee32 = t124;
    *(uint8_t*)0x7fff001fee31 = t125;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141773d16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t147;
    *(uint8_t*)0x7fff001fedfe = t148;
    *(uint8_t*)0x7fff001fedfd = t149;
    *(uint8_t*)0x7fff001fedfc = t150;
    *(uint8_t*)0x7fff001fedfb = t151;
    *(uint8_t*)0x7fff001fedfa = t152;
    *(uint8_t*)0x7fff001fedf9 = t153;
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x141773d91: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xf9;
    *(uint8_t*)0x7fff001fecee = 0xe0;
    *(uint8_t*)0x7fff001feced = 0x8;
    *(uint8_t*)0x7fff001fecec = 0x72;
    *(uint8_t*)0x7fff001feceb = 0x35;
    *(uint8_t*)0x7fff001fecea = 0xcc;
    *(uint8_t*)0x7fff001fece9 = 0xeb;
    *(uint64_t*)0x7fff001fece8 = v2997;

    // 0x141773d9d: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141773dcf: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2977;

    // 0x141773de2: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xf;
    *(uint8_t*)0x7fff001fecf6 = 0x5d;
    *(uint8_t*)0x7fff001fecf5 = 0xa4;
    *(uint8_t*)0x7fff001fecf4 = 0xe7;
    *(uint8_t*)0x7fff001fecf3 = 0x29;
    *(uint8_t*)0x7fff001fecf2 = 0x22;
    *(uint8_t*)0x7fff001fecf1 = 0x91;
    *(uint64_t*)0x7fff001fecf0 = v3104;

    // 0x141773def: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141773e33: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x87;
    *(uint8_t*)0x7fff001fecfe = 0xbb;
    *(uint8_t*)0x7fff001fecfd = 0x3a;
    *(uint8_t*)0x7fff001fecfc = 0xc0;
    *(uint8_t*)0x7fff001fecfb = 0xbc;
    *(uint8_t*)0x7fff001fecfa = 0xef;
    *(uint8_t*)0x7fff001fecf9 = 0xd6;
    *(uint64_t*)0x7fff001fecf8 = v3202;

    // 0x141773e42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3222;

    // 0x141773e4b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3235;

    // 0x141773e64: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf8474ee75bd74315;

    // 0x141773e77: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf8474ee75bd74316;

    // 0x141773e7e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3290;

    // 0x141773e8e: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x22f660d6c9279ae6;

    // 0x141773e95: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x141773ea2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x22f660d6c9279ae5;

    // 0x141773ea5: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xb7;
    *(uint8_t*)0x7fff001fedee = 0x5a;
    *(uint8_t*)0x7fff001feded = 0x75;
    *(uint8_t*)0x7fff001fedec = 0x2f;
    *(uint8_t*)0x7fff001fedeb = 0xc4;
    *(uint8_t*)0x7fff001fedea = 0x26;
    *(uint8_t*)0x7fff001fede9 = 0xb9;
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x141773eac: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141773eb6: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t154;
    *(uint8_t*)0x7fff001fed2e = t155;
    *(uint8_t*)0x7fff001fed2d = t156;
    *(uint8_t*)0x7fff001fed2c = t157;
    *(uint8_t*)0x7fff001fed2b = t158;
    *(uint8_t*)0x7fff001fed2a = t159;
    *(uint8_t*)0x7fff001fed29 = t160;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x141773ec0: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t161;
    *(uint8_t*)0x7fff001fee06 = t162;
    *(uint8_t*)0x7fff001fee05 = t163;
    *(uint8_t*)0x7fff001fee04 = t164;
    *(uint8_t*)0x7fff001fee03 = t165;
    *(uint8_t*)0x7fff001fee02 = t166;
    *(uint8_t*)0x7fff001fee01 = t167;
    *(uint64_t*)0x7fff001fee00 = v3369;

    // 0x141773ed8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3429;

    // 0x141773ee6: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t168;
    *(uint8_t*)0x7fff001fed46 = t169;
    *(uint8_t*)0x7fff001fed45 = t170;
    *(uint8_t*)0x7fff001fed44 = t171;
    *(uint8_t*)0x7fff001fed43 = t172;
    *(uint8_t*)0x7fff001fed42 = t173;
    *(uint8_t*)0x7fff001fed41 = t174;
    *(uint64_t*)0x7fff001fed40 = v3446;

    // 0x141773efa: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xf;
    *(uint8_t*)0x7fff001fece6 = 0x90;
    *(uint8_t*)0x7fff001fece5 = 0xb4;
    *(uint8_t*)0x7fff001fece4 = 0x59;
    *(uint8_t*)0x7fff001fece3 = 0xc4;
    *(uint8_t*)0x7fff001fece2 = 0x80;
    *(uint8_t*)0x7fff001fece1 = 0xa3;
    *(uint64_t*)0x7fff001fece0 = v3467;

    // 0x141773f10: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3494;

    // 0x141773f1b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3513;

    // 0x141773f8e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xc8;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0x4d;
    *(uint8_t*)0x7fff001fedc4 = 0x6f;
    *(uint8_t*)0x7fff001fedc3 = 0x16;
    *(uint8_t*)0x7fff001fedc2 = 0x61;
    *(uint8_t*)0x7fff001fedc1 = 0x24;
    *(uint64_t*)0x7fff001fedc0 = v3538;

    // 0x141773ff8: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141774046: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x14177409f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xdd;
    *(uint8_t*)0x7fff001fed5e = 0x50;
    *(uint8_t*)0x7fff001fed5d = 0xe0;
    *(uint8_t*)0x7fff001fed5c = 0x2a;
    *(uint8_t*)0x7fff001fed5b = 0x8e;
    *(uint8_t*)0x7fff001fed5a = 0xfb;
    *(uint8_t*)0x7fff001fed59 = 0x87;
    *(uint64_t*)0x7fff001fed58 = v3587;

    // 0x1417740af: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xb8;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0x84;
    *(uint8_t*)0x7fff001fed54 = 0x21;
    *(uint8_t*)0x7fff001fed53 = 0x63;
    *(uint8_t*)0x7fff001fed52 = 0xe1;
    *(uint8_t*)0x7fff001fed51 = 0x16;
    *(uint64_t*)0x7fff001fed50 = v3811;

    // 0x1417740d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4059;

    // 0x1417740ea: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1417740ff: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141774110: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb87b7f0311017412;

    // 0x141774116: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4146;

    // 0x141774135: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4179;

    // 0x14177414e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4208;

    // 0x14177415f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4237;

    // 0x141774256: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4527;

    // 0x141774270: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4560;

    // 0x141774281: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4582;

    // 0x14177428c: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x54;

    // 0x14177429b: or ecx, edx
    *(bytes<0>*)<sym> = t175;

    // 0x1417742a6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4639;

    // 0x1417742bb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4670;

    // 0x1417742c8: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4690;

    // 0x1417742e6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4742;

    // 0x14177432d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4800;

    // 0x141774337: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x45;
    *(uint8_t*)0x7fff001fee16 = 0xef;
    *(uint8_t*)0x7fff001fee15 = 0x4a;
    *(uint8_t*)0x7fff001fee14 = 0xbf;
    *(uint8_t*)0x7fff001fee13 = 0x8c;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0x1a;
    *(uint64_t*)0x7fff001fee10 = v4815;

    // 0x14177433f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t176;
    *(uint8_t*)0x7fff001fed76 = t177;
    *(uint8_t*)0x7fff001fed75 = t178;
    *(uint8_t*)0x7fff001fed74 = t179;
    *(uint8_t*)0x7fff001fed73 = t180;
    *(uint8_t*)0x7fff001fed72 = t181;
    *(uint8_t*)0x7fff001fed71 = t182;
    *(uint64_t*)0x7fff001fed70 = v4828;

    // 0x14177434a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t183;
    *(uint8_t*)0x7fff001fed6e = t184;
    *(uint8_t*)0x7fff001fed6d = t185;
    *(uint8_t*)0x7fff001fed6c = t186;
    *(uint8_t*)0x7fff001fed6b = t187;
    *(uint8_t*)0x7fff001fed6a = t188;
    *(uint8_t*)0x7fff001fed69 = t189;
    *(uint64_t*)0x7fff001fed68 = v4841;

    // 0x14177435f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v4856;

    // 0x14177436d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4869;

    // 0x14177437b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4882;

    // 0x141774389: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t190;
    *(uint8_t*)0x7fff001fed0e = t191;
    *(uint8_t*)0x7fff001fed0d = t192;
    *(uint8_t*)0x7fff001fed0c = t193;
    *(uint8_t*)0x7fff001fed0b = t194;
    *(uint8_t*)0x7fff001fed0a = t195;
    *(uint8_t*)0x7fff001fed09 = t196;
    *(uint64_t*)0x7fff001fed08 = v4895;

    // 0x141774397: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x23;
    *(uint8_t*)0x7fff001fedb6 = 0xe0;
    *(uint8_t*)0x7fff001fedb5 = 0xf1;
    *(uint8_t*)0x7fff001fedb4 = 0x48;
    *(uint8_t*)0x7fff001fedb3 = 0x81;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0xe5;
    *(uint64_t*)0x7fff001fedb0 = v4908;

    // 0x1417743a2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xc1;
    *(uint8_t*)0x7fff001feda6 = 0xd;
    *(uint8_t*)0x7fff001feda5 = 0xdb;
    *(uint8_t*)0x7fff001feda4 = 0xb3;
    *(uint8_t*)0x7fff001feda3 = 0xfa;
    *(uint8_t*)0x7fff001feda2 = 0xc2;
    *(uint8_t*)0x7fff001feda1 = 0x9a;
    *(uint64_t*)0x7fff001feda0 = v4921;

    // 0x1417743ba: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x141774414: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x141774458: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x14177449c: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x1417744b2: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x14177454d: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5376;

    // 0x1417746a1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0xf2;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x30;
    *(uint8_t*)0x7fff001fedf3 = 0x2;
    *(uint8_t*)0x7fff001fedf2 = 0xd1;
    *(uint8_t*)0x7fff001fedf1 = 0x1c;
    *(uint64_t*)0x7fff001fedf0 = v5833;

    // 0x1417746ec: cmp r9, rax
    *(bytes<0>*)<sym> = v5900;

    // 0x1417746f5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14177472b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5767;

    // 0x14177474e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5682;

    // 0x14177476d: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x95;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xd1;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v5833;

    // 0x141774770: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x24;
    *(uint8_t*)0x7fff001fee4e = 0xa2;
    *(uint8_t*)0x7fff001fee4d = 0x23;
    *(uint8_t*)0x7fff001fee4c = 0xee;
    *(uint8_t*)0x7fff001fee4b = 0x7d;
    *(uint8_t*)0x7fff001fee4a = 0x83;
    *(uint8_t*)0x7fff001fee49 = 0x5b;
    *(uint64_t*)0x7fff001fee48 = v6105;

    // 0x1417747bd: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
    *(uint64_t*)0x7fff001fee70 = v6198;

    // 0x141774855: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6385;

    // 0x141774863: mov qword ptr [rbx + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6406;

    // 0x1417748f9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6584;

    // 0x141774901: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6576;

    // 0x1417749d3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x3;
    *(uint64_t*)0x7fff001fefb0 = v6849;

    // 0x141774a29: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x45;
    *(uint8_t*)0x7fff001fee26 = 0xef;
    *(uint8_t*)0x7fff001fee25 = 0x4a;
    *(uint8_t*)0x7fff001fee24 = 0xbf;
    *(uint8_t*)0x7fff001fee23 = 0x8c;
    *(uint8_t*)0x7fff001fee22 = 0xcd;
    *(uint8_t*)0x7fff001fee21 = 0x1a;
    *(uint64_t*)0x7fff001fee20 = v6936;

    // 0x141774ab8: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbd;
    *(uint8_t*)0x7fff001fefde = 0x8b;
    *(uint8_t*)0x7fff001fefdd = 0x7b;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x27;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v7092;

    // 0x141774af8: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7156;

    // 0x141774b17: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7191;

    // 0x141774b36: mov qword ptr [rsi + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7232;

    // 0x1403af057: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1403af05c;

    // 0x1403af064: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1403af068;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t204;
    *(uint8_t*)0x7fff001feff6 = t205;
    *(uint8_t*)0x7fff001feff5 = t206;
    *(uint8_t*)0x7fff001feff4 = t207;
    *(uint8_t*)0x7fff001feff3 = t208;
    *(uint8_t*)0x7fff001feff2 = t209;
    *(uint8_t*)0x7fff001feff1 = t210;
    *(uint64_t*)0x7fff001feff0 = v7441;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t211;
    *(uint8_t*)0x7fff001fefee = t212;
    *(uint8_t*)0x7fff001fefed = t213;
    *(uint8_t*)0x7fff001fefec = t214;
    *(uint8_t*)0x7fff001fefeb = t215;
    *(uint8_t*)0x7fff001fefea = t216;
    *(uint8_t*)0x7fff001fefe9 = t217;
    *(uint64_t*)0x7fff001fefe8 = v7473;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t218;
    *(uint8_t*)0x7fff001fefe6 = t219;
    *(uint8_t*)0x7fff001fefe5 = t220;
    *(uint8_t*)0x7fff001fefe4 = t221;
    *(uint8_t*)0x7fff001fefe3 = t222;
    *(uint8_t*)0x7fff001fefe2 = t223;
    *(uint8_t*)0x7fff001fefe1 = t224;
    *(uint64_t*)0x7fff001fefe0 = v7471;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x3a66cb3ece0567d0: add byte ptr [rax], al
    *(uint8_t*)0x55097919d8078aca = 0xd2;
```
