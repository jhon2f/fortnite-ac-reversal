# Devirtualized pseudocode — chain driver_1403cb9eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb9eb` |
| seed | `0xa3d114602e1e7a5c` |
| insns_emulated | `3313` |
| expected_insns | `799` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3272ff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 779 |
| raw mem_writes | 5770 |
| stmts after lifting | 1729 |
| constant-only writes before fold | 1112 |
| constant-only writes after fold  | 1112 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f327301
```

## CSE common sub-expressions

```
    t1 = (v3423 ^ v3421)
    t2 = (v3425 * v3421)
    t3 = (v3436 >> 0x3c)
    t4 = (v3445 >> 0x20)
    t5 = (v3447 >> (zext<64>(extract<7:0>(v3438)) & 0x3f))
    t6 = (v3454 ^ v3432)
    t7 = (v3479 * v3421)
    t8 = (v3492 ^ v3490)
    t9 = (v3494 * v3490)
   t10 = (v3505 >> 0x3c)
   t11 = (v3514 >> 0x20)
   t12 = (v3516 >> (zext<64>(extract<7:0>(v3507)) & 0x3f))
   t13 = (v3523 ^ v3501)
   t14 = (v3530 * v3490)
   t15 = (v3486 ^ v3537)
   t16 = (v3548 + v3541)
   t17 = (v3560 ^ v3558)
   t18 = (v3562 * v3558)
   t19 = (v3573 >> 0x3c)
   t20 = (v3582 >> 0x20)
   t21 = (v3584 >> (zext<64>(extract<7:0>(v3575)) & 0x3f))
   t22 = (v3591 ^ v3569)
   t23 = (v3598 * v3558)
   t24 = (v3605 ^ v3537)
   t25 = (v3618 ^ v3616)
   t26 = (v3620 * v3616)
   t27 = (v3631 >> 0x3c)
   t28 = (v3640 >> 0x20)
   t29 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t30 = (v3656 ^ v3609)
   t31 = (v3649 ^ v3627)
   t32 = (v3665 * v3616)
   t33 = (v3672 ^ v3537)
   t34 = (v3683 ^ v3676)
   t35 = (v3685 | v3658)
   t36 = concat(0x0, ((v3704 == 1) ? 0x1 : 0x0))
   t37 = (v3362 ^ v3708)
   t38 = (v3710 * v3708)
   t39 = (v3721 >> 0x3c)
   t40 = (v3730 >> 0x20)
   t41 = (v3732 >> (zext<64>(extract<7:0>(v3723)) & 0x3f))
   t42 = (v3739 ^ v3717)
   t43 = (v3746 * v3708)
   t44 = (v3755 ^ v3537)
   t45 = concat(0x0, ((v3774 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3780)
   t47 = (v3550 * v3788)
   t48 = (v4012 - v3986)
   t49 = (v4190 - v4197)
   t50 = (v4213 + v4205)
   t51 = (v4604 - v4596)
   t52 = (v4627 + v4606)
   t53 = (v4886 - v4884)
   t54 = (v5172 - v4596)
   t55 = (v5240 + v5192)
   t56 = (v5557 - v4596)
   t57 = (v5591 + v5583)
   t58 = (v4884 + v4960)
   t59 = (v5625 + v5617)
   t60 = (v5692 * v5660)
   t61 = (v5707 - v5699)
   t62 = (v5660 - v5699)
   t63 = (v5792 * v5668)
   t64 = (v5782 + v5794)
   t65 = (v5806 - v5798)
   t66 = (v5824 - v5816)
   t67 = (v5826 - v5816)
   t68 = (v5784 - v5870)
   t69 = (v6198 - v6190)
   t70 = (v6164 + v6200)
   t71 = (v6267 * v3781)
   t72 = (v6273 + v6269)
   t73 = (v6295 + v6287)
   t74 = (v6309 + v6317)
   t75 = (v6527 * v3781)
   t76 = (v6541 + v6533)
   t77 = (v6563 + v6555)
   t78 = (v6577 + v6585)
   t79 = (v6529 + v6325)
   t80 = (v6655 + v6647)
   t81 = (v6657 + v5639)
   t82 = extract<63:56>(v2048)
   t83 = extract<55:48>(v2048)
   t84 = extract<47:40>(v2048)
   t85 = extract<39:32>(v2048)
   t86 = extract<31:24>(v2048)
   t87 = extract<23:16>(v2048)
   t88 = extract<15:8>(v2048)
   t89 = extract<63:56>(v2050)
   t90 = extract<55:48>(v2050)
   t91 = extract<47:40>(v2050)
   t92 = extract<39:32>(v2050)
   t93 = extract<31:24>(v2050)
   t94 = extract<23:16>(v2050)
   t95 = extract<15:8>(v2050)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2056)
  t111 = extract<55:48>(v2056)
  t112 = extract<47:40>(v2056)
  t113 = extract<39:32>(v2056)
  t114 = extract<31:24>(v2056)
  t115 = extract<23:16>(v2056)
  t116 = extract<15:8>(v2056)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2053)
  t125 = extract<55:48>(v2053)
  t126 = extract<47:40>(v2053)
  t127 = extract<39:32>(v2053)
  t128 = extract<31:24>(v2053)
  t129 = extract<23:16>(v2053)
  t130 = extract<15:8>(v2053)
  t131 = extract<63:56>(v2055)
  t132 = extract<55:48>(v2055)
  t133 = extract<47:40>(v2055)
  t134 = extract<39:32>(v2055)
  t135 = extract<31:24>(v2055)
  t136 = extract<23:16>(v2055)
  t137 = extract<15:8>(v2055)
  t138 = extract<63:56>(v2057)
  t139 = extract<55:48>(v2057)
  t140 = extract<47:40>(v2057)
  t141 = extract<39:32>(v2057)
  t142 = extract<31:24>(v2057)
  t143 = extract<23:16>(v2057)
  t144 = extract<15:8>(v2057)
  t145 = extract<63:56>(v2403)
  t146 = extract<55:48>(v2403)
  t147 = extract<47:40>(v2403)
  t148 = extract<39:32>(v2403)
  t149 = extract<31:24>(v2403)
  t150 = extract<23:16>(v2403)
  t151 = extract<15:8>(v2403)
  t152 = extract<63:56>(v2059)
  t153 = extract<55:48>(v2059)
  t154 = extract<47:40>(v2059)
  t155 = extract<39:32>(v2059)
  t156 = extract<31:24>(v2059)
  t157 = extract<23:16>(v2059)
  t158 = extract<15:8>(v2059)
  t159 = extract<63:56>(v2049)
  t160 = extract<55:48>(v2049)
  t161 = extract<47:40>(v2049)
  t162 = extract<39:32>(v2049)
  t163 = extract<31:24>(v2049)
  t164 = extract<23:16>(v2049)
  t165 = extract<15:8>(v2049)
  t166 = (v3759 - v3766)
  t167 = (extract<31:0>(v3778) & extract<31:0>(v3706))
  t168 = extract<63:56>(v3781)
  t169 = extract<55:48>(v3781)
  t170 = extract<47:40>(v3781)
  t171 = extract<39:32>(v3781)
  t172 = extract<31:24>(v3780)
  t173 = extract<23:16>(v3780)
  t174 = extract<15:8>(v3780)
  t175 = extract<63:56>(v4596)
  t176 = extract<55:48>(v4596)
  t177 = extract<47:40>(v4596)
  t178 = extract<39:32>(v4596)
  t179 = extract<31:24>(v4596)
  t180 = extract<23:16>(v4596)
  t181 = extract<15:8>(v4596)
  t182 = extract<63:56>(v4988)
  t183 = extract<55:48>(v4988)
  t184 = extract<47:40>(v4988)
  t185 = extract<39:32>(v4988)
  t186 = extract<31:24>(v4988)
  t187 = extract<23:16>(v4988)
  t188 = extract<15:8>(v4988)
  t189 = extract<63:56>(v5639)
  t190 = extract<55:48>(v5639)
  t191 = extract<47:40>(v5639)
  t192 = extract<39:32>(v5639)
  t193 = extract<31:24>(v5639)
  t194 = extract<23:16>(v5639)
  t195 = extract<15:8>(v5639)
  t196 = extract<63:56>(v6085)
  t197 = extract<55:48>(v6085)
  t198 = extract<47:40>(v6085)
  t199 = extract<39:32>(v6085)
  t200 = extract<31:24>(v6085)
  t201 = extract<23:16>(v6085)
  t202 = extract<15:8>(v6085)
  t203 = extract<63:56>(v5772)
  t204 = extract<55:48>(v5772)
  t205 = extract<47:40>(v5772)
  t206 = extract<39:32>(v5772)
  t207 = extract<31:24>(v5772)
  t208 = extract<23:16>(v5772)
  t209 = extract<15:8>(v5772)
  t210 = extract<63:56>(v5981)
  t211 = extract<55:48>(v5981)
  t212 = extract<47:40>(v5981)
  t213 = extract<39:32>(v5981)
  t214 = extract<31:24>(v5981)
  t215 = extract<23:16>(v5981)
  t216 = extract<15:8>(v5981)
  t217 = extract<7:0>(v6733)
  t218 = (0x2 * extract<7:0>(v6733))
  t219 = (0x3 * extract<7:0>(v6733))
  t220 = (0x4 * extract<7:0>(v6733))
  t221 = (0x5 * extract<7:0>(v6733))
  t222 = (0x6 * extract<7:0>(v6733))
  t223 = (0x7 * extract<7:0>(v6733))
  t224 = (0x8 * extract<7:0>(v6733))
  t225 = (0x9 * extract<7:0>(v6733))
  t226 = (0xa * extract<7:0>(v6733))
  t227 = (0xb * extract<7:0>(v6733))
  t228 = (0xc * extract<7:0>(v6733))
  t229 = (0xd * extract<7:0>(v6733))
  t230 = (0xe * extract<7:0>(v6733))
  t231 = (0xf * extract<7:0>(v6733))
  t232 = (0x10 * extract<7:0>(v6733))
  t233 = (0x11 * extract<7:0>(v6733))
  t234 = (0x12 * extract<7:0>(v6733))
  t235 = (0x13 * extract<7:0>(v6733))
  t236 = (0x14 * extract<7:0>(v6733))
  t237 = (0x15 * extract<7:0>(v6733))
  t238 = (0x16 * extract<7:0>(v6733))
  t239 = (0x17 * extract<7:0>(v6733))
  t240 = (0x18 * extract<7:0>(v6733))
  t241 = (0x19 * extract<7:0>(v6733))
  t242 = (0x1a * extract<7:0>(v6733))
  t243 = (0x1b * extract<7:0>(v6733))
  t244 = (0x1c * extract<7:0>(v6733))
  t245 = (0x1d * extract<7:0>(v6733))
  t246 = (0x1e * extract<7:0>(v6733))
  t247 = (0x1f * extract<7:0>(v6733))
  t248 = (0x20 * extract<7:0>(v6733))
  t249 = (0x21 * extract<7:0>(v6733))
  t250 = (0x22 * extract<7:0>(v6733))
  t251 = (0x23 * extract<7:0>(v6733))
  t252 = (0x24 * extract<7:0>(v6733))
  t253 = (0x25 * extract<7:0>(v6733))
  t254 = (0x26 * extract<7:0>(v6733))
  t255 = (0x27 * extract<7:0>(v6733))
  t256 = (0x28 * extract<7:0>(v6733))
  t257 = (0x29 * extract<7:0>(v6733))
  t258 = (0x2a * extract<7:0>(v6733))
  t259 = (0x2b * extract<7:0>(v6733))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142210eb4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ab2213: mov rbp, rsp
    rbp = v2809;

    // 0x141ab221d: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x141ab2250: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141ab2273: add rsi, rax
    rsi = v2872;

    // 0x141ab2287: mov rsi, rdx
    rsi = v2880;

    // 0x141ab228a: mov r8, rdx
    r8 = v2880;

    // 0x141ab229b: mov rax, rsi
    rax = v2938;

    // 0x141ab22a1: mov rdi, rax
    rdi = v2949;

    // 0x141ab22ac: mov rax, r8
    rax = v2936;

    // 0x141ab22c4: mov rax, rcx
    rax = v2927;

    // 0x141ab22cd: mov r8, rax
    r8 = v3000;

    // 0x141ab22d0: add r8, rdi
    r8 = v2954;

    // 0x141ab2301: mov rdi, r8
    rdi = v3015;

    // 0x141ab2308: mov rax, r8
    rax = v3015;

    // 0x141ab230b: mov r13, r8
    r13 = v3015;

    // 0x141ab232d: mov r11, r12
    r11 = v2673;

    // 0x141ab2354: mov r14, r13
    r14 = v3097;

    // 0x141ab235e: mov r9, r13
    r9 = v3097;

    // 0x141ab23aa: mov rax, qword ptr [r11 + 0x88]
    rax = v2058;

    // 0x141ab23d4: mov r9, rsi
    r9 = v3412;

    // 0x141ab23e1: mov r8, rax
    r8 = v3362;

    // 0x141ab23e4: xor r8, rsi
    r8 = t1;

    // 0x141ab23e7: imul r8, rsi
    r8 = t2;

    // 0x141ab23eb: mov rcx, r8
    rcx = v3432;

    // 0x141ab23ee: shr rcx, 0x3c
    rcx = t3;

    // 0x141ab23f2: mov rdi, r8
    rdi = v3432;

    // 0x141ab23f5: shr rdi, 0x20
    rdi = t4;

    // 0x141ab23f9: shr rdi, cl
    rdi = t5;

    // 0x141ab2403: xor rdi, r8
    rdi = t6;

    // 0x141ab2406: imul rdi, rsi
    rdi = t7;

    // 0x141ab2414: mov r8, rax
    r8 = v3362;

    // 0x141ab2417: xor r8, rdx
    r8 = t8;

    // 0x141ab241a: imul r8, rdx
    r8 = t9;

    // 0x141ab241e: mov rcx, r8
    rcx = v3501;

    // 0x141ab2421: shr rcx, 0x3c
    rcx = t10;

    // 0x141ab2425: mov rsi, r8
    rsi = v3501;

    // 0x141ab2428: shr rsi, 0x20
    rsi = t11;

    // 0x141ab242c: shr rsi, cl
    rsi = t12;

    // 0x141ab242f: xor rsi, r8
    rsi = t13;

    // 0x141ab2432: imul rsi, rdx
    rsi = t14;

    // 0x141ab2436: xor rdi, rsi
    rdi = t15;

    // 0x141ab2443: add rdx, rdi
    rdx = t16;

    // 0x141ab2450: mov r9, rax
    r9 = v3362;

    // 0x141ab2453: xor r9, r8
    r9 = t17;

    // 0x141ab2456: imul r9, r8
    r9 = t18;

    // 0x141ab245a: mov rcx, r9
    rcx = v3569;

    // 0x141ab245d: shr rcx, 0x3c
    rcx = t19;

    // 0x141ab2461: mov rdi, r9
    rdi = v3569;

    // 0x141ab2464: shr rdi, 0x20
    rdi = t20;

    // 0x141ab2468: shr rdi, cl
    rdi = t21;

    // 0x141ab246b: xor rdi, r9
    rdi = t22;

    // 0x141ab246e: imul rdi, r8
    rdi = t23;

    // 0x141ab2472: xor rdi, rsi
    rdi = t24;

    // 0x141ab247f: mov r9, rax
    r9 = v3362;

    // 0x141ab2482: xor r9, r8
    r9 = t25;

    // 0x141ab2485: imul r9, r8
    r9 = t26;

    // 0x141ab2489: mov rcx, r9
    rcx = v3627;

    // 0x141ab248c: shr rcx, 0x3c
    rcx = t27;

    // 0x141ab2490: mov r10, r9
    r10 = v3627;

    // 0x141ab2493: shr r10, 0x20
    r10 = t28;

    // 0x141ab2497: shr r10, cl
    r10 = t29;

    // 0x141ab24a4: xor rcx, rdi
    rcx = t30;

    // 0x141ab24a7: xor r10, r9
    r10 = t31;

    // 0x141ab24aa: imul r10, r8
    r10 = t32;

    // 0x141ab24ae: xor r10, rsi
    r10 = t33;

    // 0x141ab24bb: xor rdi, r10
    rdi = t34;

    // 0x141ab24c1: or rdi, rcx
    rdi = t35;

    // 0x141ab24c4: sete r8b
    r8 = t36;

    // 0x141ab24d2: xor rax, r9
    rax = t37;

    // 0x141ab24d5: imul rax, r9
    rax = t38;

    // 0x141ab24d9: mov rcx, rax
    rcx = v3717;

    // 0x141ab24dc: shr rcx, 0x3c
    rcx = t39;

    // 0x141ab24e0: mov r10, rax
    r10 = v3717;

    // 0x141ab24e3: shr r10, 0x20
    r10 = t40;

    // 0x141ab24e7: shr r10, cl
    r10 = t41;

    // 0x141ab24ea: xor r10, rax
    r10 = t42;

    // 0x141ab24ed: mov r12, qword ptr [r11 + 0x1a8]
    r12 = v2755;

    // 0x141ab24f4: imul r10, r9
    r10 = t43;

    // 0x141ab24f8: xor r10, rsi
    r10 = t44;

    // 0x141ab250d: sete al
    rax = t45;

    // 0x141ab2510: and eax, r8d
    rax = t46;

    // 0x141ab2513: mov rdi, rax
    rdi = v3781;

    // 0x141ab2524: mov r8, r12
    r8 = v3753;

    // 0x141ab252e: mov rcx, r8
    rcx = v3812;

    // 0x141ab2535: mov rax, r8
    rax = v3812;

    // 0x141ab254c: mov r10, r12
    r10 = v3753;

    // 0x141ab2556: mov rcx, r10
    rcx = v3859;

    // 0x141ab255d: mov r8, r10
    r8 = v3859;

    // 0x141ab257f: mov r9, r12
    r9 = v3753;

    // 0x141ab2589: mov rcx, r9
    rcx = v3921;

    // 0x141ab2590: mov r10, r9
    r10 = v3921;

    // 0x141ab2597: shr r10, cl
    r10 = v3936;

    // 0x141ab25be: imul rdx, rdi
    rdx = t47;

    // 0x141ab25c2: mov r13, qword ptr [rbp - 0x28]
    r13 = v2831;

    // 0x141ab25d9: sub rsi, rdx
    rsi = t48;

    // 0x141ab25f1: mov r10, r12
    r10 = v3753;

    // 0x141ab25fb: mov rcx, r10
    rcx = v4046;

    // 0x141ab2602: mov r14, r10
    r14 = v4046;

    // 0x141ab2636: mov r10, r12
    r10 = v3753;

    // 0x141ab2640: mov rcx, r10
    rcx = v4130;

    // 0x141ab2647: mov r14, r10
    r14 = v4130;

    // 0x141ab2668: add rsi, rdx
    rsi = v3986;

    // 0x141ab266b: sub r14, rsi
    r14 = t49;

    // 0x141ab2678: add r15, r14
    r15 = t50;

    // 0x141ab2685: mov r9, r12
    r9 = v3753;

    // 0x141ab268f: mov rcx, r9
    rcx = v4234;

    // 0x141ab2696: mov rdx, r9
    rdx = v4234;

    // 0x141ab26aa: mov r14, r12
    r14 = v3753;

    // 0x141ab26b4: mov rcx, r14
    rcx = v4274;

    // 0x141ab26bb: mov rax, r14
    rax = v4274;

    // 0x141ab26ed: mov r9, r12
    r9 = v3753;

    // 0x141ab26f7: mov rcx, r9
    rcx = v4352;

    // 0x141ab26fe: mov r10, r9
    r10 = v4352;

    // 0x141ab2735: mov r9, r12
    r9 = v3753;

    // 0x141ab273f: mov rcx, r9
    rcx = v4439;

    // 0x141ab2746: mov r10, r9
    r10 = v4439;

    // 0x141ab276d: mov r10, rdi
    r10 = v4503;

    // 0x141ab277a: mov r9, r12
    r9 = v3753;

    // 0x141ab2784: mov rcx, r9
    rcx = v4518;

    // 0x141ab278b: mov rdi, r9
    rdi = v4518;

    // 0x141ab2792: shr rdi, cl
    rdi = v4533;

    // 0x141ab27b0: add r15, rsi
    r15 = v4197;

    // 0x141ab27b3: mov rax, rdi
    rax = v4578;

    // 0x141ab27b6: sub rax, r15
    rax = t51;

    // 0x141ab27b9: mov rbx, r15
    rbx = v4596;

    // 0x141ab27ca: add rcx, rax
    rcx = t52;

    // 0x141ab27d1: mov r14, rcx
    r14 = v4637;

    // 0x141ab27e5: mov r10, r13
    r10 = v3990;

    // 0x141ab27f9: mov r13, qword ptr [rbp - 0x48]
    r13 = v2936;

    // 0x141ab27fd: mov rax, r13
    rax = v4677;

    // 0x141ab2800: xor rax, rsi
    rax = v4675;

    // 0x141ab2807: mov rcx, rax
    rcx = v4688;

    // 0x141ab280e: mov rdx, rax
    rdx = v4688;

    // 0x141ab2825: mov r9, r13
    r9 = v4677;

    // 0x141ab2828: xor r9, r8
    r9 = v4724;

    // 0x141ab282f: mov rcx, r9
    rcx = v4735;

    // 0x141ab2836: mov rdi, r9
    rdi = v4735;

    // 0x141ab2858: mov r8, r13
    r8 = v4677;

    // 0x141ab285b: xor r8, rsi
    r8 = v4786;

    // 0x141ab2862: mov rcx, r8
    rcx = v4797;

    // 0x141ab2869: mov r9, r8
    r9 = v4797;

    // 0x141ab28a5: lea r8, [rbx + r14]
    r8 = v4614;

    // 0x141ab28b3: sub r10, r8
    r10 = t53;

    // 0x141ab28ca: mov rax, r13
    rax = v4677;

    // 0x141ab28cd: xor rax, rsi
    rax = v4909;

    // 0x141ab28d4: mov rcx, rax
    rcx = v4920;

    // 0x141ab28db: mov rbx, rax
    rbx = v4920;

    // 0x141ab28e9: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x141ab28f0: mov r9, qword ptr [r11 + 8]
    r9 = v2048;

    // 0x141ab28f4: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x141ab2902: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x141ab290d: mov rcx, qword ptr [r11 + 0x198]
    rcx = v2729;

    // 0x141ab2918: mov rcx, qword ptr [r11 + 0x1a0]
    rcx = v2742;

    // 0x141ab292d: mov r11, qword ptr [rbp - 0x50]
    r11 = v3461;

    // 0x141ab2931: mov r14, qword ptr [rbp - 0x10]
    r14 = v2906;

    // 0x141ab2960: mov rbx, rcx
    rbx = v5085;

    // 0x141ab2971: xor r13, rax
    r13 = v5105;

    // 0x141ab2978: mov rcx, r13
    rcx = v5114;

    // 0x141ab297f: mov rsi, r13
    rsi = v5114;

    // 0x141ab299a: mov rax, rsi
    rax = v5154;

    // 0x141ab299d: sub rax, qword ptr [rbp - 8]
    rax = t54;

    // 0x141ab29a1: mov r13, qword ptr [rbp - 0x58]
    r13 = v4637;

    // 0x141ab29a5: sub rax, r13
    rax = v5174;

    // 0x141ab29a8: sub rax, r10
    rax = v5184;

    // 0x141ab29b5: mov r14, r12
    r14 = v3753;

    // 0x141ab29bf: mov rcx, r14
    rcx = v5211;

    // 0x141ab29c6: mov rdx, r14
    rdx = v5211;

    // 0x141ab29da: add rsi, rax
    rsi = t55;

    // 0x141ab29ee: mov r14, r12
    r14 = v3753;

    // 0x141ab29f8: mov rcx, r14
    rcx = v5272;

    // 0x141ab29ff: mov rax, r14
    rax = v5272;

    // 0x141ab2a06: shr rax, cl
    rax = v5287;

    // 0x141ab2a2a: mov r11, r12
    r11 = v3753;

    // 0x141ab2a34: mov rcx, r11
    rcx = v5339;

    // 0x141ab2a3b: mov r14, r11
    r14 = v5339;

    // 0x141ab2a70: mov r14, r12
    r14 = v3753;

    // 0x141ab2a7a: mov rcx, r14
    rcx = v5419;

    // 0x141ab2a81: mov r11, r14
    r11 = v5419;

    // 0x141ab2abd: mov rcx, r12
    rcx = v5501;

    // 0x141ab2ac4: mov r15, r12
    r15 = v5501;

    // 0x141ab2ade: mov rax, r15
    rax = v5550;

    // 0x141ab2ae1: sub rax, qword ptr [rbp - 8]
    rax = t56;

    // 0x141ab2ae5: sub rax, r13
    rax = v5559;

    // 0x141ab2ae8: sub rax, r10
    rax = v5567;

    // 0x141ab2aeb: sub rax, rsi
    rax = v5575;

    // 0x141ab2af8: add rdx, rax
    rdx = t57;

    // 0x141ab2afb: add r8, qword ptr [rbp - 0x30]
    r8 = t58;

    // 0x141ab2aff: add r8, r10
    r8 = v5601;

    // 0x141ab2b02: add r8, rsi
    r8 = v5609;

    // 0x141ab2b0f: add rax, r8
    rax = t59;

    // 0x141ab2b16: add rax, rdx
    rax = v5627;

    // 0x141ab2b1d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3097;

    // 0x141ab2b24: sub r9, rsi
    r9 = v4973;

    // 0x141ab2b27: mov r8, qword ptr [rbp - 0x18]
    r8 = v3781;

    // 0x141ab2b2b: mov rax, r8
    rax = v5668;

    // 0x141ab2b2e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3994;

    // 0x141ab2b32: or rax, r10
    rax = v5670;

    // 0x141ab2b35: mov r12, qword ptr [rbp - 0x88]
    r12 = v4161;

    // 0x141ab2b3c: or rax, r12
    rax = v5674;

    // 0x141ab2b3f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4549;

    // 0x141ab2b43: or rax, rcx
    rax = v5683;

    // 0x141ab2b46: imul rax, r9
    rax = t60;

    // 0x141ab2b4a: mov r13, qword ptr [rbp - 0x68]
    r13 = v5001;

    // 0x141ab2b4e: mov rdx, r13
    rdx = v5703;

    // 0x141ab2b51: sub rdx, rsi
    rdx = v5705;

    // 0x141ab2b54: add rsi, rax
    rsi = v5699;

    // 0x141ab2b57: sub rdx, rax
    rdx = t61;

    // 0x141ab2b5a: sub r9, rax
    r9 = t62;

    // 0x141ab2b5d: mov rax, qword ptr [rbp - 0x10]
    rax = v5085;

    // 0x141ab2b61: or rax, qword ptr [rbp - 0x38]
    rax = v4871;

    // 0x141ab2b69: add rsi, rdx
    rsi = v5715;

    // 0x141ab2b6c: sub r9, rdx
    r9 = v5731;

    // 0x141ab2b73: add r9, rsi
    r9 = v5752;

    // 0x141ab2b76: mov r11, qword ptr [rbp - 0x48]
    r11 = v2936;

    // 0x141ab2b7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3461;

    // 0x141ab2b81: mov rdi, r11
    rdi = v5784;

    // 0x141ab2b84: imul rdi, r8
    rdi = t63;

    // 0x141ab2b88: add rdx, rdi
    rdx = t64;

    // 0x141ab2b8b: mov r8, r13
    r8 = v5703;

    // 0x141ab2b8e: sub r8, rdx
    r8 = t65;

    // 0x141ab2b91: mov rsi, rdx
    rsi = v5798;

    // 0x141ab2ba2: mov r10, qword ptr [rbp - 0x70]
    r10 = v5014;

    // 0x141ab2baa: sub r10, rsi
    r10 = t66;

    // 0x141ab2bad: sub rdx, rsi
    rdx = t67;

    // 0x141ab2bb0: add rsi, r8
    rsi = v5816;

    // 0x141ab2bb3: sub r10, r8
    r10 = v5830;

    // 0x141ab2bb6: sub rdx, r8
    rdx = v5838;

    // 0x141ab2bb9: add r8, rdi
    r8 = v5794;

    // 0x141ab2bbc: sub r11, r8
    r11 = t68;

    // 0x141ab2bc3: add rsi, r10
    rsi = v5846;

    // 0x141ab2bc6: sub rdx, r10
    rdx = v5862;

    // 0x141ab2bc9: mov r8, r11
    r8 = v5878;

    // 0x141ab2bcc: sub r8, r10
    r8 = v5906;

    // 0x141ab2bcf: mov rdi, rdx
    rdi = v5898;

    // 0x141ab2bd6: add rsi, rdi
    rsi = v5890;

    // 0x141ab2bd9: sub r8, rdi
    r8 = v5908;

    // 0x141ab2bdc: sub rdx, rdi
    rdx = v5898;

    // 0x141ab2be3: add rsi, r8
    rsi = v5922;

    // 0x141ab2be6: sub rdx, r8
    rdx = v5938;

    // 0x141ab2bf1: add rdx, rsi
    rdx = v5950;

    // 0x141ab2bf9: mov r11, r13
    r11 = v5703;

    // 0x141ab2c08: mov r10, r13
    r10 = v5703;

    // 0x141ab2c0b: mov rbx, r13
    rbx = v5703;

    // 0x141ab2c30: mov r10, qword ptr [rbp - 0x20]
    r10 = v3155;

    // 0x141ab2c34: mov r8, qword ptr [rbp - 8]
    r8 = v5639;

    // 0x141ab2c88: mov r8, rcx
    r8 = v5690;

    // 0x141ab2c8b: mov r9, rcx
    r9 = v5690;

    // 0x141ab2c92: add rdx, r8
    rdx = v6146;

    // 0x141ab2c95: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4988;

    // 0x141ab2c99: sub rcx, rdx
    rcx = t69;

    // 0x141ab2c9c: add rdi, rcx
    rdi = t70;

    // 0x141ab2ca3: sub rsi, r8
    rsi = v6174;

    // 0x141ab2ca6: add rdx, rdi
    rdx = v6190;

    // 0x141ab2ca9: sub rsi, rdi
    rsi = v6220;

    // 0x141ab2cb0: add rsi, rdx
    rsi = v6228;

    // 0x141ab2cc4: imul rax, qword ptr [rbp - 0x18]
    rax = t71;

    // 0x141ab2cd3: add rdx, rax
    rdx = t72;

    // 0x141ab2cdb: sub rax, rdx
    rax = v6269;

    // 0x141ab2ce8: add rsi, rax
    rsi = t73;

    // 0x141ab2cef: sub rax, rsi
    rax = v6287;

    // 0x141ab2cfc: lea r8, [rax + rcx]
    r8 = t74;

    // 0x141ab2d04: mov r14, qword ptr [rbp - 0x98]
    r14 = v4975;

    // 0x141ab2d0b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4960;

    // 0x141ab2d2a: sub r12, r9
    r12 = v6345;

    // 0x141ab2d2d: mov r13, qword ptr [rbp - 0x38]
    r13 = v4871;

    // 0x141ab2d35: add r12, r9
    r12 = v6341;

    // 0x141ab2d38: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5154;

    // 0x141ab2d3f: sub rcx, r12
    rcx = v6369;

    // 0x141ab2d4f: sub r11, r12
    r11 = v6333;

    // 0x141ab2d52: add r12, r10
    r12 = v6329;

    // 0x141ab2d55: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5085;

    // 0x141ab2d5d: sub r11, r9
    r11 = v6389;

    // 0x141ab2d60: add r12, r9
    r12 = v6397;

    // 0x141ab2d70: mov r12, qword ptr [rbp - 0x60]
    r12 = v5532;

    // 0x141ab2d78: add r9, r11
    r9 = v6429;

    // 0x141ab2d7b: mov r11, qword ptr [rbp - 0x20]
    r11 = v3155;

    // 0x141ab2d86: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4578;

    // 0x141ab2db1: add r10, r9
    r10 = v6494;

    // 0x141ab2dbb: mov rcx, r11
    rcx = v6451;

    // 0x141ab2dc8: imul r9, qword ptr [rbp - 0x18]
    r9 = t75;

    // 0x141ab2dcd: sub rax, r8
    rax = v6309;

    // 0x141ab2dda: add r10, rax
    r10 = t76;

    // 0x141ab2de1: sub rax, r10
    rax = v6533;

    // 0x141ab2dee: add r11, rax
    r11 = t77;

    // 0x141ab2df5: sub rax, r11
    rax = v6555;

    // 0x141ab2e02: add rax, rdi
    rax = t78;

    // 0x141ab2e09: add r9, r14
    r9 = t79;

    // 0x141ab2e0c: add r9, rdx
    r9 = v6599;

    // 0x141ab2e0f: add r9, rsi
    r9 = v6607;

    // 0x141ab2e12: add r9, r8
    r9 = v6615;

    // 0x141ab2e15: add r9, r10
    r9 = v6623;

    // 0x141ab2e18: add r9, r11
    r9 = v6631;

    // 0x141ab2e1b: add r9, rax
    r9 = v6639;

    // 0x141ab2e28: add rax, r9
    rax = t80;

    // 0x141ab2e2b: add rax, qword ptr [rbp - 8]
    rax = t81;

    // 0x141ab2e2f: mov r12, rcx
    r12 = v6525;

    // 0x141ab2e39: pop rbp
    rbp = v2057;

    // 0x1403f5338: mov rsp, r12
    rsp = v6673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5772;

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
    rax = v5981;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f5348: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t82;
    *(uint8_t*)0x7fff001fee4e = t83;
    *(uint8_t*)0x7fff001fee4d = t84;
    *(uint8_t*)0x7fff001fee4c = t85;
    *(uint8_t*)0x7fff001fee4b = t86;
    *(uint8_t*)0x7fff001fee4a = t87;
    *(uint8_t*)0x7fff001fee49 = t88;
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
    *(uint8_t*)0x7fff001fee77 = t89;
    *(uint8_t*)0x7fff001fee76 = t90;
    *(uint8_t*)0x7fff001fee75 = t91;
    *(uint8_t*)0x7fff001fee74 = t92;
    *(uint8_t*)0x7fff001fee73 = t93;
    *(uint8_t*)0x7fff001fee72 = t94;
    *(uint8_t*)0x7fff001fee71 = t95;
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
    *(uint8_t*)0x7fff001fee97 = t96;
    *(uint8_t*)0x7fff001fee96 = t97;
    *(uint8_t*)0x7fff001fee95 = t98;
    *(uint8_t*)0x7fff001fee94 = t99;
    *(uint8_t*)0x7fff001fee93 = t100;
    *(uint8_t*)0x7fff001fee92 = t101;
    *(uint8_t*)0x7fff001fee91 = t102;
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
    *(uint8_t*)0x7fff001feecf = t103;
    *(uint8_t*)0x7fff001feece = t104;
    *(uint8_t*)0x7fff001feecd = t105;
    *(uint8_t*)0x7fff001feecc = t106;
    *(uint8_t*)0x7fff001feecb = t107;
    *(uint8_t*)0x7fff001feeca = t108;
    *(uint8_t*)0x7fff001feec9 = t109;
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
    *(uint8_t*)0x7fff001fee27 = t110;
    *(uint8_t*)0x7fff001fee26 = t111;
    *(uint8_t*)0x7fff001fee25 = t112;
    *(uint8_t*)0x7fff001fee24 = t113;
    *(uint8_t*)0x7fff001fee23 = t114;
    *(uint8_t*)0x7fff001fee22 = t115;
    *(uint8_t*)0x7fff001fee21 = t116;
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
    *(uint8_t*)0x7fff001fef2f = t117;
    *(uint8_t*)0x7fff001fef2e = t118;
    *(uint8_t*)0x7fff001fef2d = t119;
    *(uint8_t*)0x7fff001fef2c = t120;
    *(uint8_t*)0x7fff001fef2b = t121;
    *(uint8_t*)0x7fff001fef2a = t122;
    *(uint8_t*)0x7fff001fef29 = t123;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t124;
    *(uint8_t*)0x7fff001fef3e = t125;
    *(uint8_t*)0x7fff001fef3d = t126;
    *(uint8_t*)0x7fff001fef3c = t127;
    *(uint8_t*)0x7fff001fef3b = t128;
    *(uint8_t*)0x7fff001fef3a = t129;
    *(uint8_t*)0x7fff001fef39 = t130;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t131;
    *(uint8_t*)0x7fff001fef46 = t132;
    *(uint8_t*)0x7fff001fef45 = t133;
    *(uint8_t*)0x7fff001fef44 = t134;
    *(uint8_t*)0x7fff001fef43 = t135;
    *(uint8_t*)0x7fff001fef42 = t136;
    *(uint8_t*)0x7fff001fef41 = t137;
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
    *(uint8_t*)0x7fff001fef67 = t138;
    *(uint8_t*)0x7fff001fef66 = t139;
    *(uint8_t*)0x7fff001fef65 = t140;
    *(uint8_t*)0x7fff001fef64 = t141;
    *(uint8_t*)0x7fff001fef63 = t142;
    *(uint8_t*)0x7fff001fef62 = t143;
    *(uint8_t*)0x7fff001fef61 = t144;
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
    *(uint8_t*)0x7fff001fef97 = t145;
    *(uint8_t*)0x7fff001fef96 = t146;
    *(uint8_t*)0x7fff001fef95 = t147;
    *(uint8_t*)0x7fff001fef94 = t148;
    *(uint8_t*)0x7fff001fef93 = t149;
    *(uint8_t*)0x7fff001fef92 = t150;
    *(uint8_t*)0x7fff001fef91 = t151;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t152;
    *(uint8_t*)0x7fff001fef9e = t153;
    *(uint8_t*)0x7fff001fef9d = t154;
    *(uint8_t*)0x7fff001fef9c = t155;
    *(uint8_t*)0x7fff001fef9b = t156;
    *(uint8_t*)0x7fff001fef9a = t157;
    *(uint8_t*)0x7fff001fef99 = t158;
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
    *(uint8_t*)0x7fff001fefb7 = t159;
    *(uint8_t*)0x7fff001fefb6 = t160;
    *(uint8_t*)0x7fff001fefb5 = t161;
    *(uint8_t*)0x7fff001fefb4 = t162;
    *(uint8_t*)0x7fff001fefb3 = t163;
    *(uint8_t*)0x7fff001fefb2 = t164;
    *(uint8_t*)0x7fff001fefb1 = t165;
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

    // 0x1403cba02: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142210ec5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142210ed3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142210ee5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142210ef7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142210f0c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x1d;
    *(uint8_t*)0x7fff001feff6 = 0x92;
    *(uint8_t*)0x7fff001feff5 = 0x14;
    *(uint8_t*)0x7fff001feff4 = 0x7f;
    *(uint8_t*)0x7fff001feff3 = 0x8e;
    *(uint8_t*)0x7fff001feff2 = 0x8e;
    *(uint8_t*)0x7fff001feff1 = 0x99;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141ab2212: push rbp
    *(uint8_t*)0x7fff001fee37 = t138;
    *(uint8_t*)0x7fff001fee36 = t139;
    *(uint8_t*)0x7fff001fee35 = t140;
    *(uint8_t*)0x7fff001fee34 = t141;
    *(uint8_t*)0x7fff001fee33 = t142;
    *(uint8_t*)0x7fff001fee32 = t143;
    *(uint8_t*)0x7fff001fee31 = t144;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ab2225: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x1d;
    *(uint8_t*)0x7fff001fee0e = 0x92;
    *(uint8_t*)0x7fff001fee0d = 0x14;
    *(uint8_t*)0x7fff001fee0c = 0x7f;
    *(uint8_t*)0x7fff001fee0b = 0x8e;
    *(uint8_t*)0x7fff001fee0a = 0x8e;
    *(uint8_t*)0x7fff001fee09 = 0x99;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x141ab2242: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe123692f6f5fa698;

    // 0x141ab2276: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x141ab22af: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x141ab231a: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab2323: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab2357: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3097;

    // 0x141ab2376: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab237f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab2390: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab239e: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab23ff: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x4b;
    *(uint8_t*)0x7fff001fede5 = 0x40;
    *(uint8_t*)0x7fff001fede4 = 0x64;
    *(uint8_t*)0x7fff001fede3 = 0x2f;
    *(uint8_t*)0x7fff001fede2 = 0x32;
    *(uint8_t*)0x7fff001fede1 = 0x5f;
    *(uint64_t*)0x7fff001fede0 = v3461;

    // 0x141ab2505: cmp r10, rax
    *(bytes<0>*)<sym> = t166;

    // 0x141ab2510: and eax, r8d
    *(bytes<0>*)<sym> = t167;

    // 0x141ab2516: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t168;
    *(uint8_t*)0x7fff001fee1e = t169;
    *(uint8_t*)0x7fff001fee1d = t170;
    *(uint8_t*)0x7fff001fee1c = t171;
    *(uint8_t*)0x7fff001fee1b = t172;
    *(uint8_t*)0x7fff001fee1a = t173;
    *(uint8_t*)0x7fff001fee19 = t174;
    *(uint64_t*)0x7fff001fee18 = v3781;

    // 0x141ab25cb: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3994;

    // 0x141ab2625: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x679d115631aeb3c8;

    // 0x141ab2657: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4161;

    // 0x141ab2766: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1122b979a85fa375;

    // 0x141ab279b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4549;

    // 0x141ab27a9: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xd;
    *(uint8_t*)0x7fff001fed96 = 0x80;
    *(uint8_t*)0x7fff001fed95 = 0x77;
    *(uint8_t*)0x7fff001fed94 = 0xb6;
    *(uint8_t*)0x7fff001fed93 = 0x6;
    *(uint8_t*)0x7fff001fed92 = 0x5;
    *(uint8_t*)0x7fff001fed91 = 0xd8;
    *(uint64_t*)0x7fff001fed90 = v4578;

    // 0x141ab27bc: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t175;
    *(uint8_t*)0x7fff001fee2e = t176;
    *(uint8_t*)0x7fff001fee2d = t177;
    *(uint8_t*)0x7fff001fee2c = t178;
    *(uint8_t*)0x7fff001fee2b = t179;
    *(uint8_t*)0x7fff001fee2a = t180;
    *(uint8_t*)0x7fff001fee29 = t181;
    *(uint64_t*)0x7fff001fee28 = v4596;

    // 0x141ab27d4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4637;

    // 0x141ab27e8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa7eee2ba7d8d4608;

    // 0x141ab28a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4871;

    // 0x141ab28e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v3155;

    // 0x141ab28ec: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x12;
    *(uint8_t*)0x7fff001fee06 = 0xc4;
    *(uint8_t*)0x7fff001fee05 = 0x97;
    *(uint8_t*)0x7fff001fee04 = 0xa1;
    *(uint8_t*)0x7fff001fee03 = 0xad;
    *(uint8_t*)0x7fff001fee02 = 0xc9;
    *(uint8_t*)0x7fff001fee01 = 0x6e;
    *(uint64_t*)0x7fff001fee00 = v4960;

    // 0x141ab28fb: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v4975;

    // 0x141ab2909: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t182;
    *(uint8_t*)0x7fff001fedb6 = t183;
    *(uint8_t*)0x7fff001fedb5 = t184;
    *(uint8_t*)0x7fff001fedb4 = t185;
    *(uint8_t*)0x7fff001fedb3 = t186;
    *(uint8_t*)0x7fff001fedb2 = t187;
    *(uint8_t*)0x7fff001fedb1 = t188;
    *(uint64_t*)0x7fff001fedb0 = v4988;

    // 0x141ab2914: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xe3;
    *(uint8_t*)0x7fff001fedce = 0x69;
    *(uint8_t*)0x7fff001fedcd = 0x1a;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x6;
    *(uint8_t*)0x7fff001fedca = 0x16;
    *(uint8_t*)0x7fff001fedc9 = 0x3a;
    *(uint64_t*)0x7fff001fedc8 = v5001;

    // 0x141ab291f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x94;
    *(uint8_t*)0x7fff001fedc6 = 0xe9;
    *(uint8_t*)0x7fff001fedc5 = 0x35;
    *(uint8_t*)0x7fff001fedc4 = 0x4c;
    *(uint8_t*)0x7fff001fedc3 = 0x12;
    *(uint8_t*)0x7fff001fedc2 = 0xe7;
    *(uint8_t*)0x7fff001fedc1 = 0x98;
    *(uint64_t*)0x7fff001fedc0 = v5014;

    // 0x141ab2935: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v5029;

    // 0x141ab2950: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x72500bc926f04541;

    // 0x141ab2963: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5085;

    // 0x141ab2993: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xab;
    *(uint8_t*)0x7fff001feda6 = 0x76;
    *(uint8_t*)0x7fff001feda5 = 0xd4;
    *(uint8_t*)0x7fff001feda4 = 0x34;
    *(uint8_t*)0x7fff001feda3 = 0xf;
    *(uint8_t*)0x7fff001feda2 = 0x4b;
    *(uint8_t*)0x7fff001feda1 = 0xaf;
    *(uint64_t*)0x7fff001feda0 = v5154;

    // 0x141ab2aa5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbd18f953134b064c;

    // 0x141ab2b19: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t189;
    *(uint8_t*)0x7fff001fee2e = t190;
    *(uint8_t*)0x7fff001fee2d = t191;
    *(uint8_t*)0x7fff001fee2c = t192;
    *(uint8_t*)0x7fff001fee2b = t193;
    *(uint8_t*)0x7fff001fee2a = t194;
    *(uint8_t*)0x7fff001fee29 = t195;
    *(uint64_t*)0x7fff001fee28 = v5639;

    // 0x141ab2be9: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5532;

    // 0x141ab2c18: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x141ab2c2d: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ab2c38: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t196;
    *(uint8_t*)0x7fff001fee46 = t197;
    *(uint8_t*)0x7fff001fee45 = t198;
    *(uint8_t*)0x7fff001fee44 = t199;
    *(uint8_t*)0x7fff001fee43 = t200;
    *(uint8_t*)0x7fff001fee42 = t201;
    *(uint8_t*)0x7fff001fee41 = t202;
    *(uint64_t*)0x7fff001fee40 = v6085;

    // 0x141ab2c3b: mov qword ptr [r10 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
    *(uint64_t*)0x7fff001fee48 = v5772;

    // 0x141ab2c42: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
    *(uint64_t*)0x7fff001fef30 = v5981;

    // 0x141ab2cb3: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xe3;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x1a;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x6;
    *(uint8_t*)0x7fff001fefda = 0x16;
    *(uint8_t*)0x7fff001fefd9 = 0x3a;
    *(uint64_t*)0x7fff001fefd8 = v6248;

    // 0x141ab2d7f: mov qword ptr [r11 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0xc1;
    *(uint64_t*)0x7fff001fefe0 = v6443;

    // 0x141ab2db4: mov qword ptr [r11 + 0x1a8], r10
    *(uint8_t*)0x7fff001fefef = 0x36;
    *(uint8_t*)0x7fff001fefee = 0xfc;
    *(uint8_t*)0x7fff001fefed = 0x37;
    *(uint8_t*)0x7fff001fefec = 0x92;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0xac;
    *(uint8_t*)0x7fff001fefe9 = 0x78;
    *(uint64_t*)0x7fff001fefe8 = v6506;

    // 0x1403f533b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1403f5340;

    // 0x1403f5348: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1403f534c;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t217;
    *(uint8_t*)0xeb4b40642f325fd7 = t217;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t218;
    *(uint8_t*)0xeb4b40642f325fd7 = t218;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t219;
    *(uint8_t*)0xeb4b40642f325fd7 = t219;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t220;
    *(uint8_t*)0xeb4b40642f325fd7 = t220;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t221;
    *(uint8_t*)0xeb4b40642f325fd7 = t221;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t222;
    *(uint8_t*)0xeb4b40642f325fd7 = t222;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t223;
    *(uint8_t*)0xeb4b40642f325fd7 = t223;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t224;
    *(uint8_t*)0xeb4b40642f325fd7 = t224;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t225;
    *(uint8_t*)0xeb4b40642f325fd7 = t225;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t226;
    *(uint8_t*)0xeb4b40642f325fd7 = t226;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t227;
    *(uint8_t*)0xeb4b40642f325fd7 = t227;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t228;
    *(uint8_t*)0xeb4b40642f325fd7 = t228;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t229;
    *(uint8_t*)0xeb4b40642f325fd7 = t229;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t230;
    *(uint8_t*)0xeb4b40642f325fd7 = t230;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t231;
    *(uint8_t*)0xeb4b40642f325fd7 = t231;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t232;
    *(uint8_t*)0xeb4b40642f325fd7 = t232;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t233;
    *(uint8_t*)0xeb4b40642f325fd7 = t233;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t234;
    *(uint8_t*)0xeb4b40642f325fd7 = t234;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t235;
    *(uint8_t*)0xeb4b40642f325fd7 = t235;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t236;
    *(uint8_t*)0xeb4b40642f325fd7 = t236;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t237;
    *(uint8_t*)0xeb4b40642f325fd7 = t237;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t238;
    *(uint8_t*)0xeb4b40642f325fd7 = t238;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t239;
    *(uint8_t*)0xeb4b40642f325fd7 = t239;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t240;
    *(uint8_t*)0xeb4b40642f325fd7 = t240;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t241;
    *(uint8_t*)0xeb4b40642f325fd7 = t241;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t242;
    *(uint8_t*)0xeb4b40642f325fd7 = t242;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t243;
    *(uint8_t*)0xeb4b40642f325fd7 = t243;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t244;
    *(uint8_t*)0xeb4b40642f325fd7 = t244;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t245;
    *(uint8_t*)0xeb4b40642f325fd7 = t245;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t246;
    *(uint8_t*)0xeb4b40642f325fd7 = t246;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t247;
    *(uint8_t*)0xeb4b40642f325fd7 = t247;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t248;
    *(uint8_t*)0xeb4b40642f325fd7 = t248;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t249;
    *(uint8_t*)0xeb4b40642f325fd7 = t249;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t250;
    *(uint8_t*)0xeb4b40642f325fd7 = t250;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t251;
    *(uint8_t*)0xeb4b40642f325fd7 = t251;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t252;
    *(uint8_t*)0xeb4b40642f325fd7 = t252;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t253;
    *(uint8_t*)0xeb4b40642f325fd7 = t253;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t254;
    *(uint8_t*)0xeb4b40642f325fd7 = t254;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t255;
    *(uint8_t*)0xeb4b40642f325fd7 = t255;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t256;
    *(uint8_t*)0xeb4b40642f325fd7 = t256;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t257;
    *(uint8_t*)0xeb4b40642f325fd7 = t257;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t258;
    *(uint8_t*)0xeb4b40642f325fd7 = t258;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t259;
    *(uint8_t*)0xeb4b40642f325fd7 = t259;
```
