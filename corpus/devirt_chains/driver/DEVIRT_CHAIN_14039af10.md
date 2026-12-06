# Devirtualized pseudocode — chain driver_14039af10

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039af10` |
| seed | `0x7aa0b79ada826242` |
| insns_emulated | `10000` |
| expected_insns | `771` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c90231` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 750 |
| raw mem_writes | 19246 |
| stmts after lifting | 19996 |
| constant-only writes before fold | 19448 |
| constant-only writes after fold  | 19448 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 18886 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c90233
```

## CSE common sub-expressions

```
    t1 = (v4904 ^ v4900)
    t2 = (v4906 * v4900)
    t3 = (v4917 >> 0x3c)
    t4 = (v4926 >> 0x22)
    t5 = zext<?>(v4939)
    t6 = (v4932 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
    t7 = (v4942 ^ v4913)
    t8 = (v4958 ^ v4956)
    t9 = (v4960 * v4956)
   t10 = (v4971 >> 0x3c)
   t11 = (v4980 >> 0x22)
   t12 = zext<?>(v4991)
   t13 = (v4984 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t14 = (v4949 * v4900)
   t15 = (v4994 ^ v4967)
   t16 = (v5005 * v4956)
   t17 = (v5001 ^ v5012)
   t18 = (v5025 ^ v5023)
   t19 = (v5029 * v5023)
   t20 = (v5040 >> 0x3c)
   t21 = (v5049 >> 0x22)
   t22 = zext<?>(v5060)
   t23 = (v5053 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
   t24 = (v5070 ^ v5016)
   t25 = (v5063 ^ v5036)
   t26 = (v5079 * v5023)
   t27 = (v5086 ^ v5012)
   t28 = (v5097 ^ v5090)
   t29 = (v5099 | v5072)
   t30 = concat(0x6e0cd4, ((v5141 == 1) ? 0x1 : 0x0))
   t31 = (v5147 ^ v5145)
   t32 = (v5149 * v5145)
   t33 = (v5160 >> 0x3c)
   t34 = (v5169 >> 0x22)
   t35 = zext<?>(v5180)
   t36 = (v5173 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t37 = (v5183 ^ v5156)
   t38 = (v5190 * v5145)
   t39 = (v5197 ^ v5012)
   t40 = concat(0x0, ((v5225 == 1) ? 0x1 : 0x0))
   t41 = (v5244 ^ v5242)
   t42 = (v5246 * v5242)
   t43 = (v5257 >> 0x3c)
   t44 = (v5266 >> 0x22)
   t45 = zext<?>(v5277)
   t46 = (v5270 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
   t47 = (v5280 ^ v5253)
   t48 = (v5287 * v5242)
   t49 = (v5294 ^ v5012)
   t50 = (v5305 - v4850)
   t51 = (v5331 + v5323)
   t52 = (v5663 - v5542)
   t53 = (v5665 + v5673)
   t54 = (v5699 - v5691)
   t55 = (v5705 + v5673)
   t56 = (v5675 - v5723)
   t57 = (v5851 - v5723)
   t58 = (v5875 + v5867)
   t59 = (v5723 + v5691)
   t60 = (v5901 + v5893)
   t61 = (v5951 - v5953)
   t62 = (v5963 + v5955)
   t63 = (v5977 - v5973)
   t64 = (v5993 + v5985)
   t65 = (v5973 + v5953)
   t66 = (v6011 + v6003)
   t67 = (v6103 - v6101)
   t68 = -(v6101)
   t69 = (v6101 + v6113)
   t70 = (v6119 - v6113)
   t71 = (v5298 - v6168)
   t72 = (v6200 + v6192)
   t73 = extract<63:56>(v2048)
   t74 = extract<55:48>(v2048)
   t75 = extract<47:40>(v2048)
   t76 = extract<39:32>(v2048)
   t77 = extract<31:24>(v2048)
   t78 = extract<23:16>(v2048)
   t79 = extract<15:8>(v2048)
   t80 = extract<63:56>(v2050)
   t81 = extract<55:48>(v2050)
   t82 = extract<47:40>(v2050)
   t83 = extract<39:32>(v2050)
   t84 = extract<31:24>(v2050)
   t85 = extract<23:16>(v2050)
   t86 = extract<15:8>(v2050)
   t87 = extract<63:56>(v2054)
   t88 = extract<55:48>(v2054)
   t89 = extract<47:40>(v2054)
   t90 = extract<39:32>(v2054)
   t91 = extract<31:24>(v2054)
   t92 = extract<23:16>(v2054)
   t93 = extract<15:8>(v2054)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2053)
  t116 = extract<55:48>(v2053)
  t117 = extract<47:40>(v2053)
  t118 = extract<39:32>(v2053)
  t119 = extract<31:24>(v2053)
  t120 = extract<23:16>(v2053)
  t121 = extract<15:8>(v2053)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2057)
  t130 = extract<55:48>(v2057)
  t131 = extract<47:40>(v2057)
  t132 = extract<39:32>(v2057)
  t133 = extract<31:24>(v2057)
  t134 = extract<23:16>(v2057)
  t135 = extract<15:8>(v2057)
  t136 = extract<63:56>(v2403)
  t137 = extract<55:48>(v2403)
  t138 = extract<47:40>(v2403)
  t139 = extract<39:32>(v2403)
  t140 = extract<31:24>(v2403)
  t141 = extract<23:16>(v2403)
  t142 = extract<15:8>(v2403)
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2049)
  t151 = extract<55:48>(v2049)
  t152 = extract<47:40>(v2049)
  t153 = extract<39:32>(v2049)
  t154 = extract<31:24>(v2049)
  t155 = extract<23:16>(v2049)
  t156 = extract<15:8>(v2049)
  t157 = extract<63:56>(v4211)
  t158 = extract<55:48>(v4211)
  t159 = extract<47:40>(v4211)
  t160 = extract<39:32>(v4211)
  t161 = extract<31:24>(v4211)
  t162 = extract<23:16>(v4211)
  t163 = extract<15:8>(v4211)
  t164 = extract<63:56>(v4224)
  t165 = extract<55:48>(v4224)
  t166 = extract<47:40>(v4224)
  t167 = extract<39:32>(v4224)
  t168 = extract<31:24>(v4224)
  t169 = extract<23:16>(v4224)
  t170 = extract<15:8>(v4224)
  t171 = extract<63:56>(v4237)
  t172 = extract<55:48>(v4237)
  t173 = extract<47:40>(v4237)
  t174 = extract<39:32>(v4237)
  t175 = extract<31:24>(v4237)
  t176 = extract<23:16>(v4237)
  t177 = extract<15:8>(v4237)
  t178 = extract<63:56>(v4250)
  t179 = extract<55:48>(v4250)
  t180 = extract<47:40>(v4250)
  t181 = extract<39:32>(v4250)
  t182 = extract<31:24>(v4250)
  t183 = extract<23:16>(v4250)
  t184 = extract<15:8>(v4250)
  t185 = extract<63:56>(v4263)
  t186 = extract<55:48>(v4263)
  t187 = extract<47:40>(v4263)
  t188 = extract<39:32>(v4263)
  t189 = extract<31:24>(v4263)
  t190 = extract<23:16>(v4263)
  t191 = extract<15:8>(v4263)
  t192 = extract<31:0>(v4919)
  t193 = extract<31:0>(v4973)
  t194 = extract<31:0>(v5042)
  t195 = extract<31:0>(v5162)
  t196 = (v5210 - v5217)
  t197 = extract<31:0>(v5259)
  t198 = extract<63:56>(v5917)
  t199 = extract<55:48>(v5917)
  t200 = extract<47:40>(v5917)
  t201 = extract<39:32>(v5917)
  t202 = extract<31:24>(v5917)
  t203 = extract<23:16>(v5917)
  t204 = extract<15:8>(v5917)
  t205 = extract<63:56>(v6027)
  t206 = extract<55:48>(v6027)
  t207 = extract<47:40>(v6027)
  t208 = extract<39:32>(v6027)
  t209 = extract<31:24>(v6027)
  t210 = extract<23:16>(v6027)
  t211 = extract<15:8>(v6027)
  t212 = extract<63:56>(v5701)
  t213 = extract<55:48>(v5701)
  t214 = extract<47:40>(v5701)
  t215 = extract<39:32>(v5701)
  t216 = extract<31:24>(v5701)
  t217 = extract<23:16>(v5701)
  t218 = extract<15:8>(v5701)
  t219 = extract<63:56>(v6147)
  t220 = extract<55:48>(v6147)
  t221 = extract<47:40>(v6147)
  t222 = extract<39:32>(v6147)
  t223 = extract<31:24>(v6147)
  t224 = extract<23:16>(v6147)
  t225 = extract<15:8>(v6147)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab30a2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140767474: mov rbp, rsp
    rbp = v2770;

    // 0x14076747e: mov r15, r12
    r15 = v2673;

    // 0x140767481: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14076748d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140767499: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1407674fa: mov rdi, rax
    rdi = v2920;

    // 0x1407674fd: mov r13, rax
    r13 = v2920;

    // 0x140767500: xor rdi, rsi
    rdi = v2922;

    // 0x140767507: mov rax, rdi
    rax = v2935;

    // 0x140767517: mov r14, rdi
    r14 = v2935;

    // 0x14076753b: mov r10, r13
    r10 = v2926;

    // 0x14076753e: xor r10, r9
    r10 = v2995;

    // 0x140767545: mov rax, r10
    rax = v3006;

    // 0x14076754c: mov r8, r10
    r8 = v3006;

    // 0x140767578: mov rdi, r13
    rdi = v2926;

    // 0x14076757b: xor rdi, rsi
    rdi = v3068;

    // 0x140767582: mov rax, rdi
    rax = v3090;

    // 0x140767589: mov r9, rdi
    r9 = v3090;

    // 0x1407675c8: mov rsi, r11
    rsi = v2893;

    // 0x1407675e1: mov r9, r13
    r9 = v2926;

    // 0x1407675e4: xor r9, r8
    r9 = v3202;

    // 0x1407675eb: mov rax, r9
    rax = v3213;

    // 0x1407675f2: mov r10, r9
    r10 = v3213;

    // 0x140767620: mov rcx, rbx
    rcx = v2987;

    // 0x140767627: mov rdx, rax
    rdx = v3278;

    // 0x14076762e: add rcx, rsi
    rcx = v3178;

    // 0x140767631: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2880;

    // 0x140767675: mov r8, rcx
    r8 = v3385;

    // 0x1407676a2: mov r14, r12
    r14 = v2820;

    // 0x1407676a5: mov rsi, qword ptr [r15 + 0xa8]
    rsi = v2315;

    // 0x1407676ac: mov rdi, rsi
    rdi = v3427;

    // 0x1407676c2: imul rax, r8
    rax = v3408;

    // 0x1407676c6: mov r15, r8
    r15 = v3387;

    // 0x1407676e7: add rdi, rcx
    rdi = v3500;

    // 0x1407676f4: add r10, rdi
    r10 = v3528;

    // 0x1407676f7: mov r12, qword ptr [rbp - 0x58]
    r12 = v2807;

    // 0x1407676fb: mov rcx, r12
    rcx = v3548;

    // 0x14076770c: mov rax, rcx
    rax = v3552;

    // 0x140767712: mov rsi, rax
    rsi = v3563;

    // 0x14076773f: add rax, rsi
    rax = v3568;

    // 0x140767751: add rdi, rdi
    rdi = v3615;

    // 0x14076775e: add rsi, rax
    rsi = v3630;

    // 0x140767761: mov r8, rsi
    r8 = v3632;

    // 0x140767764: sub rsi, rdi
    rsi = v3632;

    // 0x14076776d: mov r9, rax
    r9 = v3597;

    // 0x140767781: mov rdi, rax
    rdi = v3597;

    // 0x1407677b8: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x1407677bf: mov rdx, r9
    rdx = v3766;

    // 0x1407677e2: imul rsi, r15
    rsi = v3806;

    // 0x14076780a: add rdi, rcx
    rdi = v3863;

    // 0x140767817: mov rsi, r12
    rsi = v3548;

    // 0x14076781a: xor rsi, r13
    rsi = v3883;

    // 0x140767821: mov rdx, rsi
    rdx = v3894;

    // 0x14076782b: mov r15, r14
    r15 = v3425;

    // 0x140767832: mov rbx, rsi
    rbx = v3894;

    // 0x14076783c: shr rbx, cl
    rbx = v3930;

    // 0x14076784c: mov r9, r12
    r9 = v3548;

    // 0x14076784f: xor r9, r14
    r9 = v3953;

    // 0x140767856: mov rdx, r9
    rdx = v3964;

    // 0x14076785d: mov rsi, r9
    rsi = v3964;

    // 0x140767878: mov rdx, r12
    rdx = v3548;

    // 0x14076787b: xor rdx, r8
    rdx = v4001;

    // 0x140767882: mov r11, rdx
    r11 = v4012;

    // 0x140767889: mov r13, rdx
    r13 = v4012;

    // 0x1407678b2: mov r9, r12
    r9 = v3548;

    // 0x1407678b5: xor r9, r8
    r9 = v4074;

    // 0x1407678bc: mov rdx, r9
    rdx = v4085;

    // 0x1407678c3: mov r11, r9
    r11 = v4085;

    // 0x140767911: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x140767915: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14076791c: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x140767927: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x140767932: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x14076793d: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x14076794b: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x140767960: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3314;

    // 0x14076797d: mov rbx, r12
    rbx = v3548;

    // 0x140767980: xor rbx, r11
    rbx = v4295;

    // 0x140767987: mov rdx, rbx
    rdx = v4306;

    // 0x14076798e: mov r14, rbx
    r14 = v4306;

    // 0x1407679cb: mov rbx, rax
    rbx = v4384;

    // 0x1407679dc: mov r8, r12
    r8 = v3548;

    // 0x1407679df: xor r8, rsi
    r8 = v4404;

    // 0x1407679e6: mov rdx, r8
    rdx = v4415;

    // 0x1407679f8: mov rdi, r8
    rdi = v4415;

    // 0x140767a16: mov r10, r12
    r10 = v3548;

    // 0x140767a19: xor r10, r8
    r10 = v4487;

    // 0x140767a20: mov rdx, r10
    rdx = v4498;

    // 0x140767a27: mov rsi, r10
    rsi = v4498;

    // 0x140767a55: mov r10, r12
    r10 = v3548;

    // 0x140767a58: xor r10, rdi
    r10 = v4558;

    // 0x140767a5f: mov rdx, r10
    rdx = v4569;

    // 0x140767a66: mov r11, r10
    r11 = v4569;

    // 0x140767a91: mov r14, qword ptr [rbp - 0x18]
    r14 = v3387;

    // 0x140767aa6: sub r10, r9
    r10 = v4655;

    // 0x140767aa9: imul r10, rdx
    r10 = v4657;

    // 0x140767abd: mov r8, r12
    r8 = v3548;

    // 0x140767ac0: xor r8, rdi
    r8 = v4678;

    // 0x140767ac7: mov rdx, r8
    rdx = v4689;

    // 0x140767ace: mov r11, r8
    r11 = v4689;

    // 0x140767ae2: mov rdx, r14
    rdx = v4635;

    // 0x140767afd: mov r14, rdi
    r14 = v4766;

    // 0x140767b0d: xor r12, r8
    r12 = v4772;

    // 0x140767b14: mov rdx, r12
    rdx = v4781;

    // 0x140767b1b: mov rbx, r12
    rbx = v4781;

    // 0x140767b39: add r10, r9
    r10 = v4665;

    // 0x140767b5a: mov rsi, r13
    rsi = v4880;

    // 0x140767b60: sub rsi, rdx
    rsi = v4884;

    // 0x140767b6d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4237;

    // 0x140767b71: mov r8, rdi
    r8 = v4902;

    // 0x140767b74: xor r8, r11
    r8 = t1;

    // 0x140767b77: imul r8, r11
    r8 = t2;

    // 0x140767b7b: mov rax, r8
    rax = v4913;

    // 0x140767b7e: shr rax, 0x3c
    rax = t3;

    // 0x140767b82: mov r9, r8
    r9 = v4913;

    // 0x140767b8c: shr r9, cl
    r9 = t4;

    // 0x140767b8f: mov ecx, eax
    rcx = t5;

    // 0x140767b91: shr r9, cl
    r9 = t6;

    // 0x140767b94: xor r9, r8
    r9 = t7;

    // 0x140767ba1: mov r14, rdi
    r14 = v4902;

    // 0x140767ba4: xor r14, rbx
    r14 = t8;

    // 0x140767ba7: imul r14, rbx
    r14 = t9;

    // 0x140767bab: mov rax, r14
    rax = v4967;

    // 0x140767bae: shr rax, 0x3c
    rax = t10;

    // 0x140767bb2: mov r8, r14
    r8 = v4967;

    // 0x140767bb8: shr r8, cl
    r8 = t11;

    // 0x140767bbb: mov ecx, eax
    rcx = t12;

    // 0x140767bbd: shr r8, cl
    r8 = t13;

    // 0x140767bc0: imul r9, r11
    r9 = t14;

    // 0x140767bc4: xor r8, r14
    r8 = t15;

    // 0x140767bc7: imul r8, rbx
    r8 = t16;

    // 0x140767bcb: xor r9, r8
    r9 = t17;

    // 0x140767bd8: mov rbx, rdi
    rbx = v4902;

    // 0x140767bdb: mov r15, rdi
    r15 = v4902;

    // 0x140767bde: xor rbx, r11
    rbx = t18;

    // 0x140767be1: imul rbx, r11
    rbx = t19;

    // 0x140767be5: mov rax, rbx
    rax = v5036;

    // 0x140767be8: shr rax, 0x3c
    rax = t20;

    // 0x140767bec: mov r14, rbx
    r14 = v5036;

    // 0x140767bf2: shr r14, cl
    r14 = t21;

    // 0x140767bf5: mov ecx, eax
    rcx = t22;

    // 0x140767bf7: shr r14, cl
    r14 = t23;

    // 0x140767c04: xor rax, r9
    rax = t24;

    // 0x140767c07: xor r14, rbx
    r14 = t25;

    // 0x140767c0a: imul r14, r11
    r14 = t26;

    // 0x140767c0e: xor r14, r8
    r14 = t27;

    // 0x140767c1b: xor rcx, r14
    rcx = t28;

    // 0x140767c1e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3909;

    // 0x140767c24: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2880;

    // 0x140767c37: or rcx, rax
    rcx = t29;

    // 0x140767c3a: sete bl
    rbx = t30;

    // 0x140767c47: mov r11, r15
    r11 = v5027;

    // 0x140767c4a: xor r11, r9
    r11 = t31;

    // 0x140767c4d: imul r11, r9
    r11 = t32;

    // 0x140767c51: mov rax, r11
    rax = v5156;

    // 0x140767c54: shr rax, 0x3c
    rax = t33;

    // 0x140767c58: mov r14, r11
    r14 = v5156;

    // 0x140767c5e: shr r14, cl
    r14 = t34;

    // 0x140767c61: mov ecx, eax
    rcx = t35;

    // 0x140767c63: shr r14, cl
    r14 = t36;

    // 0x140767c66: xor r14, r11
    r14 = t37;

    // 0x140767c69: imul r14, r9
    r14 = t38;

    // 0x140767c70: mov r11, rdi
    r11 = v5110;

    // 0x140767c73: xor r14, r8
    r14 = t39;

    // 0x140767c88: sete cl
    rcx = t40;

    // 0x140767c90: mov r9, rcx
    r9 = v5233;

    // 0x140767c9d: mov r14, r15
    r14 = v5027;

    // 0x140767ca0: xor r14, rbx
    r14 = t41;

    // 0x140767ca3: imul r14, rbx
    r14 = t42;

    // 0x140767ca7: mov rax, r14
    rax = v5253;

    // 0x140767caa: shr rax, 0x3c
    rax = t43;

    // 0x140767cae: mov r15, r14
    r15 = v5253;

    // 0x140767cb4: shr r15, cl
    r15 = t44;

    // 0x140767cb7: mov ecx, eax
    rcx = t45;

    // 0x140767cb9: shr r15, cl
    r15 = t46;

    // 0x140767cbc: xor r15, r14
    r15 = t47;

    // 0x140767cbf: imul r15, rbx
    r15 = t48;

    // 0x140767cc3: xor r15, r8
    r15 = t49;

    // 0x140767cc6: mov rax, r15
    rax = v5298;

    // 0x140767cc9: sub rax, r10
    rax = t50;

    // 0x140767ccc: sub rax, rdx
    rax = v5307;

    // 0x140767ccf: sub rax, rsi
    rax = v5315;

    // 0x140767cdc: add r8, rax
    r8 = t51;

    // 0x140767cdf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3278;

    // 0x140767cf0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2926;

    // 0x140767cf4: xor rcx, rbx
    rcx = v5350;

    // 0x140767cfb: mov rax, rcx
    rax = v5361;

    // 0x140767d02: mov r14, rcx
    r14 = v5361;

    // 0x140767d05: mov r11, rcx
    r11 = v5361;

    // 0x140767d25: sub r14, rdx
    r14 = v5418;

    // 0x140767d28: sub r14, rsi
    r14 = v5426;

    // 0x140767d2b: sub r14, r8
    r14 = v5434;

    // 0x140767d3f: add r10, rdx
    r10 = v5460;

    // 0x140767d42: add r10, rsi
    r10 = v5468;

    // 0x140767d45: add r10, r8
    r10 = v5476;

    // 0x140767d59: mov rdx, rdi
    rdx = v5343;

    // 0x140767d60: add rcx, rax
    rcx = v5494;

    // 0x140767d71: mov rax, qword ptr [rbp - 0x40]
    rax = v3909;

    // 0x140767daf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2850;

    // 0x140767db6: or rcx, rax
    rcx = v5609;

    // 0x140767db9: mov rbx, r9
    rbx = v5240;

    // 0x140767dc0: or rcx, r9
    rcx = v5611;

    // 0x140767dc3: or rcx, rdx
    rcx = v5631;

    // 0x140767dc6: mov rdx, rcx
    rdx = v5638;

    // 0x140767dd3: imul rcx, rdx
    rcx = v5647;

    // 0x140767de4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4211;

    // 0x140767deb: sub rsi, r10
    rsi = t52;

    // 0x140767df8: add rsi, rcx
    rsi = t53;

    // 0x140767dfb: mov r9, qword ptr [rbp - 0x80]
    r9 = v4384;

    // 0x140767dff: mov r14, r9
    r14 = v5683;

    // 0x140767e06: add r10, r14
    r10 = v5542;

    // 0x140767e09: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4250;

    // 0x140767e10: imul r8, rdx
    r8 = v5699;

    // 0x140767e14: sub rdx, r10
    rdx = t54;

    // 0x140767e17: add rdx, rcx
    rdx = t55;

    // 0x140767e1a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4637;

    // 0x140767e1e: imul rdx, rcx
    rdx = v5713;

    // 0x140767e22: sub rsi, rdx
    rsi = t56;

    // 0x140767e25: sub rsi, r14
    rsi = v5727;

    // 0x140767e28: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3355;

    // 0x140767e2f: or r11, rax
    r11 = v5602;

    // 0x140767e32: mov r14, rcx
    r14 = v5721;

    // 0x140767e35: or r14, r9
    r14 = v5752;

    // 0x140767e38: mov rcx, r9
    rcx = v5683;

    // 0x140767e3b: mov rax, rbx
    rax = v5618;

    // 0x140767e3e: or rax, qword ptr [rbp - 0x18]
    rax = v5119;

    // 0x140767e42: mov r9, qword ptr [rbp - 0x48]
    r9 = v4814;

    // 0x140767e46: or r14, r9
    r14 = v5754;

    // 0x140767e49: or r14, rax
    r14 = v5774;

    // 0x140767e4c: or r11, r9
    r11 = v5772;

    // 0x140767e4f: or r11, rax
    r11 = v5765;

    // 0x140767e52: mov rbx, r11
    rbx = v5795;

    // 0x140767e55: or rax, r9
    rax = v5772;

    // 0x140767e75: mov r12, qword ptr [rbp - 0x70]
    r12 = v2794;

    // 0x140767e79: add rcx, r12
    rcx = v5833;

    // 0x140767e83: sub r12, rdx
    r12 = t57;

    // 0x140767e86: sub r12, rsi
    r12 = v5859;

    // 0x140767e93: add rax, r12
    rax = t58;

    // 0x140767e96: add rdx, r10
    rdx = t59;

    // 0x140767e99: add rdx, rsi
    rdx = v5885;

    // 0x140767ea6: add r10, rdx
    r10 = t60;

    // 0x140767ea9: mov r12, qword ptr [rbp - 0x38]
    r12 = v5343;

    // 0x140767eb1: add r10, rax
    r10 = v5903;

    // 0x140767eb4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2792;

    // 0x140767eb8: mov r11, qword ptr [rbp - 0x10]
    r11 = v5519;

    // 0x140767ec3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4224;

    // 0x140767eca: mov r10, qword ptr [rbp - 0x28]
    r10 = v5571;

    // 0x140767ece: sub rdx, r10
    rdx = t61;

    // 0x140767edb: add rax, rdx
    rax = t62;

    // 0x140767ede: imul rax, r14
    rax = v5965;

    // 0x140767ee5: sub rdi, rax
    rdi = t63;

    // 0x140767ef2: add rdx, rdi
    rdx = t64;

    // 0x140767ef5: add rax, r10
    rax = t65;

    // 0x140767f02: add rdi, rax
    rdi = t66;

    // 0x140767f05: mov r10, r12
    r10 = v5911;

    // 0x140767f0c: add rdi, rdx
    rdi = v6013;

    // 0x140767f13: or rbx, r12
    rbx = v5911;

    // 0x140767f16: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x140767f1a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3766;

    // 0x140767f28: add rax, rdx
    rax = v6055;

    // 0x140767f39: mov r12, rsi
    r12 = v5925;

    // 0x140767f3c: mov rax, qword ptr [rbp - 0x50]
    rax = v4237;

    // 0x140767f40: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4263;

    // 0x140767f47: sub rdi, rax
    rdi = t67;

    // 0x140767f4a: imul rdi, r14
    rdi = v6105;

    // 0x140767f4e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4280;

    // 0x140767f55: sub rdx, rax
    rdx = t68;

    // 0x140767f58: add rax, rdi
    rax = t69;

    // 0x140767f5b: sub rdx, rdi
    rdx = t70;

    // 0x140767f62: add rdx, rax
    rdx = v6127;

    // 0x140767f76: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4154;

    // 0x140767f80: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5119;

    // 0x140767f88: sub r15, rdi
    r15 = t71;

    // 0x140767f8b: sub r15, rax
    r15 = v6184;

    // 0x140767f98: add rdx, r15
    rdx = t72;

    // 0x140767f9f: add rdi, rax
    rdi = v6210;

    // 0x140767faf: mov r8, qword ptr [rbp - 0x78]
    r8 = v5240;

    // 0x140767fb7: add rax, rdx
    rax = v6228;

    // 0x140767fcc: add rax, r13
    rax = v6261;

    // 0x140767fcf: imul rax, qword ptr [rbp - 0x20]
    rax = v6263;

    // 0x140767fe9: sub r13, rdx
    r13 = v6275;

    // 0x140767ff3: sub r13, r9
    r13 = v6297;

    // 0x140768007: sub r13, rdi
    r13 = v6317;

    // 0x14076801e: add rcx, rdx
    rcx = v6361;

    // 0x140768021: add rcx, r9
    rcx = v6369;

    // 0x140768024: add rcx, rdi
    rcx = v6377;

    // 0x140768027: add rcx, r8
    rcx = v6385;

    // 0x140768041: pop rbp
    rbp = v2057;

    // 0x140455b75: mov rsp, r12
    rsp = v6099;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5917;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6027;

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
    rax = v6069;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5701;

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
    rdx = v6147;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140455b85: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t73;
    *(uint8_t*)0x7fff001fee4e = t74;
    *(uint8_t*)0x7fff001fee4d = t75;
    *(uint8_t*)0x7fff001fee4c = t76;
    *(uint8_t*)0x7fff001fee4b = t77;
    *(uint8_t*)0x7fff001fee4a = t78;
    *(uint8_t*)0x7fff001fee49 = t79;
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
    *(uint8_t*)0x7fff001fee77 = t80;
    *(uint8_t*)0x7fff001fee76 = t81;
    *(uint8_t*)0x7fff001fee75 = t82;
    *(uint8_t*)0x7fff001fee74 = t83;
    *(uint8_t*)0x7fff001fee73 = t84;
    *(uint8_t*)0x7fff001fee72 = t85;
    *(uint8_t*)0x7fff001fee71 = t86;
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
    *(uint8_t*)0x7fff001fee97 = t87;
    *(uint8_t*)0x7fff001fee96 = t88;
    *(uint8_t*)0x7fff001fee95 = t89;
    *(uint8_t*)0x7fff001fee94 = t90;
    *(uint8_t*)0x7fff001fee93 = t91;
    *(uint8_t*)0x7fff001fee92 = t92;
    *(uint8_t*)0x7fff001fee91 = t93;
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
    *(uint8_t*)0x7fff001feecf = t94;
    *(uint8_t*)0x7fff001feece = t95;
    *(uint8_t*)0x7fff001feecd = t96;
    *(uint8_t*)0x7fff001feecc = t97;
    *(uint8_t*)0x7fff001feecb = t98;
    *(uint8_t*)0x7fff001feeca = t99;
    *(uint8_t*)0x7fff001feec9 = t100;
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
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001fef2f = t108;
    *(uint8_t*)0x7fff001fef2e = t109;
    *(uint8_t*)0x7fff001fef2d = t110;
    *(uint8_t*)0x7fff001fef2c = t111;
    *(uint8_t*)0x7fff001fef2b = t112;
    *(uint8_t*)0x7fff001fef2a = t113;
    *(uint8_t*)0x7fff001fef29 = t114;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t115;
    *(uint8_t*)0x7fff001fef3e = t116;
    *(uint8_t*)0x7fff001fef3d = t117;
    *(uint8_t*)0x7fff001fef3c = t118;
    *(uint8_t*)0x7fff001fef3b = t119;
    *(uint8_t*)0x7fff001fef3a = t120;
    *(uint8_t*)0x7fff001fef39 = t121;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t122;
    *(uint8_t*)0x7fff001fef46 = t123;
    *(uint8_t*)0x7fff001fef45 = t124;
    *(uint8_t*)0x7fff001fef44 = t125;
    *(uint8_t*)0x7fff001fef43 = t126;
    *(uint8_t*)0x7fff001fef42 = t127;
    *(uint8_t*)0x7fff001fef41 = t128;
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
    *(uint8_t*)0x7fff001fef67 = t129;
    *(uint8_t*)0x7fff001fef66 = t130;
    *(uint8_t*)0x7fff001fef65 = t131;
    *(uint8_t*)0x7fff001fef64 = t132;
    *(uint8_t*)0x7fff001fef63 = t133;
    *(uint8_t*)0x7fff001fef62 = t134;
    *(uint8_t*)0x7fff001fef61 = t135;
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
    *(uint8_t*)0x7fff001fef97 = t136;
    *(uint8_t*)0x7fff001fef96 = t137;
    *(uint8_t*)0x7fff001fef95 = t138;
    *(uint8_t*)0x7fff001fef94 = t139;
    *(uint8_t*)0x7fff001fef93 = t140;
    *(uint8_t*)0x7fff001fef92 = t141;
    *(uint8_t*)0x7fff001fef91 = t142;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t143;
    *(uint8_t*)0x7fff001fef9e = t144;
    *(uint8_t*)0x7fff001fef9d = t145;
    *(uint8_t*)0x7fff001fef9c = t146;
    *(uint8_t*)0x7fff001fef9b = t147;
    *(uint8_t*)0x7fff001fef9a = t148;
    *(uint8_t*)0x7fff001fef99 = t149;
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
    *(uint8_t*)0x7fff001fefb7 = t150;
    *(uint8_t*)0x7fff001fefb6 = t151;
    *(uint8_t*)0x7fff001fefb5 = t152;
    *(uint8_t*)0x7fff001fefb4 = t153;
    *(uint8_t*)0x7fff001fefb3 = t154;
    *(uint8_t*)0x7fff001fefb2 = t155;
    *(uint8_t*)0x7fff001fefb1 = t156;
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

    // 0x14039af27: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab30b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab30c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140767473: push rbp
    *(uint8_t*)0x7fff001fee37 = t129;
    *(uint8_t*)0x7fff001fee36 = t130;
    *(uint8_t*)0x7fff001fee35 = t131;
    *(uint8_t*)0x7fff001fee34 = t132;
    *(uint8_t*)0x7fff001fee33 = t133;
    *(uint8_t*)0x7fff001fee32 = t134;
    *(uint8_t*)0x7fff001fee31 = t135;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140767489: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x140767495: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1407674a1: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1407674b1: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf31ded8496ff8681;

    // 0x1407674b7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2850;

    // 0x1407674ca: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf31ded8496ff8682;

    // 0x1407674d0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x140767574: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2926;

    // 0x14076758e: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x1407675b0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3046;

    // 0x140767613: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4399838981cc8dd0;

    // 0x14076762a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3278;

    // 0x140767639: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3314;

    // 0x140767656: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3b71a1dbf1c6c7e7;

    // 0x14076765c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3355;

    // 0x14076766f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3b71a1dbf1c6c7e8;

    // 0x1407676c9: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3387;

    // 0x140767793: cmp r8, rdi
    *(bytes<0>*)<sym> = v3691;

    // 0x14076779d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407677b1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xb4;
    *(uint8_t*)0x7fff001fed7e = 0x73;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0x7a;
    *(uint8_t*)0x7fff001fed7b = 0xc7;
    *(uint8_t*)0x7fff001fed7a = 0xc8;
    *(uint8_t*)0x7fff001fed79 = 0xba;
    *(uint64_t*)0x7fff001fed78 = v3766;

    // 0x1407678f7: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0xc;
    *(uint8_t*)0x7fff001fed86 = 0xee;
    *(uint8_t*)0x7fff001fed85 = 0xca;
    *(uint8_t*)0x7fff001fed84 = 0x6e;
    *(uint8_t*)0x7fff001fed83 = 0x36;
    *(uint8_t*)0x7fff001fed82 = 0x50;
    *(uint8_t*)0x7fff001fed81 = 0x13;
    *(uint64_t*)0x7fff001fed80 = v4154;

    // 0x140767918: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xc3;
    *(uint8_t*)0x7fff001fedce = 0x2b;
    *(uint8_t*)0x7fff001fedcd = 0x18;
    *(uint8_t*)0x7fff001fedcc = 0x2c;
    *(uint8_t*)0x7fff001fedcb = 0x5d;
    *(uint8_t*)0x7fff001fedca = 0x92;
    *(uint8_t*)0x7fff001fedc9 = 0x32;
    *(uint64_t*)0x7fff001fedc8 = v4198;

    // 0x140767920: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t157;
    *(uint8_t*)0x7fff001fedae = t158;
    *(uint8_t*)0x7fff001fedad = t159;
    *(uint8_t*)0x7fff001fedac = t160;
    *(uint8_t*)0x7fff001fedab = t161;
    *(uint8_t*)0x7fff001fedaa = t162;
    *(uint8_t*)0x7fff001feda9 = t163;
    *(uint64_t*)0x7fff001feda8 = v4211;

    // 0x14076792b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t164;
    *(uint8_t*)0x7fff001fed9e = t165;
    *(uint8_t*)0x7fff001fed9d = t166;
    *(uint8_t*)0x7fff001fed9c = t167;
    *(uint8_t*)0x7fff001fed9b = t168;
    *(uint8_t*)0x7fff001fed9a = t169;
    *(uint8_t*)0x7fff001fed99 = t170;
    *(uint64_t*)0x7fff001fed98 = v4224;

    // 0x140767939: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t171;
    *(uint8_t*)0x7fff001fede6 = t172;
    *(uint8_t*)0x7fff001fede5 = t173;
    *(uint8_t*)0x7fff001fede4 = t174;
    *(uint8_t*)0x7fff001fede3 = t175;
    *(uint8_t*)0x7fff001fede2 = t176;
    *(uint8_t*)0x7fff001fede1 = t177;
    *(uint64_t*)0x7fff001fede0 = v4237;

    // 0x140767944: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t178;
    *(uint8_t*)0x7fff001feda6 = t179;
    *(uint8_t*)0x7fff001feda5 = t180;
    *(uint8_t*)0x7fff001feda4 = t181;
    *(uint8_t*)0x7fff001feda3 = t182;
    *(uint8_t*)0x7fff001feda2 = t183;
    *(uint8_t*)0x7fff001feda1 = t184;
    *(uint64_t*)0x7fff001feda0 = v4250;

    // 0x140767952: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t185;
    *(uint8_t*)0x7fff001fed96 = t186;
    *(uint8_t*)0x7fff001fed95 = t187;
    *(uint8_t*)0x7fff001fed94 = t188;
    *(uint8_t*)0x7fff001fed93 = t189;
    *(uint8_t*)0x7fff001fed92 = t190;
    *(uint8_t*)0x7fff001fed91 = t191;
    *(uint64_t*)0x7fff001fed90 = v4263;

    // 0x140767968: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4280;

    // 0x1407679a5: mov qword ptr [rax + r10], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v3875;

    // 0x1407679bd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2a58ef84d0bb7a4a;

    // 0x1407679ce: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4384;

    // 0x1407679ed: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xa5;
    *(uint8_t*)0x7fff001fedf6 = 0x69;
    *(uint8_t*)0x7fff001fedf5 = 0xc7;
    *(uint8_t*)0x7fff001fedf4 = 0x39;
    *(uint8_t*)0x7fff001fedf3 = 0x6e;
    *(uint8_t*)0x7fff001fedf2 = 0xc;
    *(uint8_t*)0x7fff001fedf1 = 0xd4;
    *(uint64_t*)0x7fff001fedf0 = v3909;

    // 0x140767a98: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4637;

    // 0x140767af6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xefce92de4c87e2e9;

    // 0x140767b2b: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4814;

    // 0x140767b8f: mov ecx, eax
    *(bytes<0>*)<sym> = t192;

    // 0x140767bbb: mov ecx, eax
    *(bytes<0>*)<sym> = t193;

    // 0x140767bf5: mov ecx, eax
    *(bytes<0>*)<sym> = t194;

    // 0x140767c2f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5119;

    // 0x140767c61: mov ecx, eax
    *(bytes<0>*)<sym> = t195;

    // 0x140767c80: cmp r14, rax
    *(bytes<0>*)<sym> = t196;

    // 0x140767cb7: mov ecx, eax
    *(bytes<0>*)<sym> = t197;

    // 0x140767d5c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5343;

    // 0x140767d63: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x55;
    *(uint8_t*)0x7fff001fee26 = 0x23;
    *(uint8_t*)0x7fff001fee25 = 0xbd;
    *(uint8_t*)0x7fff001fee24 = 0x72;
    *(uint8_t*)0x7fff001fee23 = 0x4a;
    *(uint8_t*)0x7fff001fee22 = 0xb5;
    *(uint8_t*)0x7fff001fee21 = 0xa6;
    *(uint64_t*)0x7fff001fee20 = v5519;

    // 0x140767d85: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x9c;
    *(uint8_t*)0x7fff001fee06 = 0xa6;
    *(uint8_t*)0x7fff001fee05 = 0x42;
    *(uint8_t*)0x7fff001fee04 = 0x46;
    *(uint8_t*)0x7fff001fee03 = 0x1b;
    *(uint8_t*)0x7fff001fee02 = 0x44;
    *(uint8_t*)0x7fff001fee01 = 0x9a;
    *(uint64_t*)0x7fff001fee00 = v5551;

    // 0x140767d96: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x74;
    *(uint8_t*)0x7fff001fee0e = 0x67;
    *(uint8_t*)0x7fff001fee0d = 0x9b;
    *(uint8_t*)0x7fff001fee0c = 0xcf;
    *(uint8_t*)0x7fff001fee0b = 0xaf;
    *(uint8_t*)0x7fff001fee0a = 0xb0;
    *(uint8_t*)0x7fff001fee09 = 0xfb;
    *(uint64_t*)0x7fff001fee08 = v5571;

    // 0x140767dbc: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5240;

    // 0x140767ebc: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = 0x55;
    *(uint8_t*)0x7fff001fee46 = 0x23;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0x72;
    *(uint8_t*)0x7fff001fee43 = 0x4a;
    *(uint8_t*)0x7fff001fee42 = 0xb5;
    *(uint8_t*)0x7fff001fee41 = 0xa6;
    *(uint64_t*)0x7fff001fee40 = v5927;

    // 0x140767ebf: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v5917;

    // 0x140767f0f: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
    *(uint64_t*)0x7fff001fee70 = v6027;

    // 0x140767f2b: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6069;

    // 0x140767f32: mov qword ptr [rsi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v5701;

    // 0x140767f65: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t219;
    *(uint8_t*)0x7fff001fefb6 = t220;
    *(uint8_t*)0x7fff001fefb5 = t221;
    *(uint8_t*)0x7fff001fefb4 = t222;
    *(uint8_t*)0x7fff001fefb3 = t223;
    *(uint8_t*)0x7fff001fefb2 = t224;
    *(uint8_t*)0x7fff001fefb1 = t225;
    *(uint64_t*)0x7fff001fefb0 = v6147;

    // 0x140767fba: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x25;
    *(uint8_t*)0x7fff001fefde = 0x78;
    *(uint8_t*)0x7fff001fefdd = 0xa5;
    *(uint8_t*)0x7fff001fefdc = 0x16;
    *(uint8_t*)0x7fff001fefdb = 0xc4;
    *(uint8_t*)0x7fff001fefda = 0xc9;
    *(uint8_t*)0x7fff001fefd9 = 0xf3;
    *(uint64_t*)0x7fff001fefd8 = v6242;

    // 0x140455b78: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x140455b7d;

    // 0x140455b85: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x140455b89;

    // 0xb473ee7ac7c90231: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x70;
```
