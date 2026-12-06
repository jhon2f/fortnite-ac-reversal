# Devirtualized pseudocode — chain driver_140390b37

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390b37` |
| seed | `0x905bd9ac719f80b2` |
| insns_emulated | `10000` |
| expected_insns | `1060` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471f68d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 18842 |
| stmts after lifting | 19849 |
| constant-only writes before fold | 19162 |
| constant-only writes after fold  | 19162 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 18483 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.55 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x200
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471f68f
```

## CSE common sub-expressions

```
    t1 = (v5061 ^ v5057)
    t2 = (v5063 * v5057)
    t3 = (v5074 >> 0x3c)
    t4 = (v5083 >> 0x20)
    t5 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
    t6 = (v5101 ^ v5099)
    t7 = (v5103 * v5099)
    t8 = (v5114 >> 0x3c)
    t9 = (v5123 >> 0x20)
   t10 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t11 = (v5092 ^ v5070)
   t12 = (v5139 * v5057)
   t13 = (v5132 ^ v5110)
   t14 = (v5150 * v5099)
   t15 = (v5157 ^ v5146)
   t16 = (v5210 ^ v5203)
   t17 = concat(0x0, ((v5224 == 0) ? 0x1 : 0x0))
   t18 = (v5241 ^ v5239)
   t19 = (v5243 * v5239)
   t20 = (v5254 >> 0x3c)
   t21 = (v5263 >> 0x20)
   t22 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t23 = (v5272 ^ v5250)
   t24 = (v5279 * v5239)
   t25 = (v5286 ^ v5146)
   t26 = (v5297 ^ v5290)
   t27 = concat(0x0, ((v5311 == 0) ? 0x1 : 0x0))
   t28 = (v5306 | v5219)
   t29 = concat(0x0, ((v5331 == 1) ? 0x1 : 0x0))
   t30 = (v5337 ^ v5335)
   t31 = (v5339 * v5335)
   t32 = (v5350 >> 0x3c)
   t33 = (v5359 >> 0x20)
   t34 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t35 = (v5368 ^ v5346)
   t36 = (v5390 * v5335)
   t37 = (v5397 ^ v5146)
   t38 = concat(0x0, ((v5437 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t40 = (v5460 ^ v5458)
   t41 = (v5462 * v5458)
   t42 = (v5473 >> 0x3c)
   t43 = (v5482 >> 0x20)
   t44 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t45 = (v5491 ^ v5469)
   t46 = (v5516 * v5458)
   t47 = (v5523 ^ v5146)
   t48 = (v5563 + v5555)
   t49 = (v5610 ^ v5606)
   t50 = (v5612 * v5606)
   t51 = (v5623 >> 0x3c)
   t52 = (v5632 >> 0x20)
   t53 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t54 = (v5650 ^ v5648)
   t55 = (v5652 * v5648)
   t56 = (v5663 >> 0x3c)
   t57 = (v5672 >> 0x20)
   t58 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t59 = (v5641 ^ v5619)
   t60 = (v5688 * v5606)
   t61 = (v5681 ^ v5659)
   t62 = (v5699 * v5648)
   t63 = (v5706 ^ v5695)
   t64 = (v5717 ^ v5710)
   t65 = (v5728 ^ v5726)
   t66 = (v5730 * v5726)
   t67 = (v5741 >> 0x3c)
   t68 = (v5750 >> 0x20)
   t69 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
   t70 = (v5759 ^ v5737)
   t71 = (v5766 * v5726)
   t72 = (v5773 ^ v5695)
   t73 = (v5784 ^ v5777)
   t74 = (v5786 | v5719)
   t75 = concat(0x0, ((v5834 == 1) ? 0x1 : 0x0))
   t76 = (v5840 ^ v5838)
   t77 = (v5842 * v5838)
   t78 = (v5853 >> 0x3c)
   t79 = (v5862 >> 0x20)
   t80 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
   t81 = concat(extract<63:8>(v5777), 0x0)
   t82 = (v5871 ^ v5849)
   t83 = (v5888 * v5838)
   t84 = (v5895 ^ v5695)
   t85 = concat(0x0, ((v5928 == 1) ? 0x1 : 0x0))
   t86 = (v5934 ^ v5932)
   t87 = (v5936 * v5932)
   t88 = (v5947 >> 0x3c)
   t89 = (v5956 >> 0x20)
   t90 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
   t91 = (v5965 ^ v5943)
   t92 = (v5994 * v5932)
   t93 = (v6001 ^ v5695)
   t94 = (v6070 + v6020)
   t95 = (v6532 * v6534)
   t96 = (v6534 - v6540)
   t97 = (v6536 - v6578)
   t98 = -(v6578)
   t99 = (v6765 - v6745)
  t100 = (v6767 + v6775)
  t101 = (v6942 | v5313)
  t102 = (v6949 | v5226)
  t103 = (v6956 | v5439)
  t104 = (v6986 * v6984)
  t105 = (v6992 + v6988)
  t106 = (v6994 * v3162)
  t107 = (v7047 * v7049)
  t108 = (v7028 + v7049)
  t109 = (v7051 + v7028)
  t110 = (v7796 - v7789)
  t111 = (v7798 + v7806)
  t112 = (v7915 + v5527)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v3423)
  t198 = extract<55:48>(v3423)
  t199 = extract<47:40>(v3423)
  t200 = extract<39:32>(v3423)
  t201 = extract<31:24>(v3423)
  t202 = extract<23:16>(v3423)
  t203 = extract<15:8>(v3423)
  t204 = extract<63:56>(v3436)
  t205 = extract<55:48>(v3436)
  t206 = extract<47:40>(v3436)
  t207 = extract<39:32>(v3436)
  t208 = extract<31:24>(v3436)
  t209 = extract<23:16>(v3436)
  t210 = extract<15:8>(v3436)
  t211 = extract<63:56>(v3462)
  t212 = extract<55:48>(v3462)
  t213 = extract<47:40>(v3462)
  t214 = extract<39:32>(v3462)
  t215 = extract<31:24>(v3462)
  t216 = extract<23:16>(v3462)
  t217 = extract<15:8>(v3462)
  t218 = extract<63:56>(v3475)
  t219 = extract<55:48>(v3475)
  t220 = extract<47:40>(v3475)
  t221 = extract<39:32>(v3475)
  t222 = extract<31:24>(v3475)
  t223 = extract<23:16>(v3475)
  t224 = extract<15:8>(v3475)
  t225 = extract<63:56>(v3490)
  t226 = extract<55:48>(v3490)
  t227 = extract<47:40>(v3490)
  t228 = extract<39:32>(v3490)
  t229 = extract<31:24>(v3490)
  t230 = extract<23:16>(v3490)
  t231 = extract<15:8>(v3490)
  t232 = extract<63:56>(v3503)
  t233 = extract<55:48>(v3503)
  t234 = extract<47:40>(v3503)
  t235 = extract<39:32>(v3503)
  t236 = extract<31:24>(v3503)
  t237 = extract<23:16>(v3503)
  t238 = extract<15:8>(v3503)
  t239 = (v5408 - v5415)
  t240 = extract<63:56>(v5527)
  t241 = extract<55:48>(v5527)
  t242 = extract<47:40>(v5527)
  t243 = extract<39:32>(v5527)
  t244 = extract<31:24>(v5527)
  t245 = extract<23:16>(v5527)
  t246 = extract<15:8>(v5527)
  t247 = (v5906 - v5913)
  t248 = extract<63:56>(v7002)
  t249 = extract<55:48>(v7002)
  t250 = extract<47:40>(v7002)
  t251 = extract<39:32>(v7002)
  t252 = extract<31:24>(v7002)
  t253 = extract<23:16>(v7002)
  t254 = extract<15:8>(v7002)
  t255 = extract<63:56>(v6735)
  t256 = extract<55:48>(v6735)
  t257 = extract<47:40>(v6735)
  t258 = extract<39:32>(v6735)
  t259 = extract<31:24>(v6735)
  t260 = extract<23:16>(v6735)
  t261 = extract<15:8>(v6735)
  t262 = extract<63:56>(v7397)
  t263 = extract<55:48>(v7397)
  t264 = extract<47:40>(v7397)
  t265 = extract<39:32>(v7397)
  t266 = extract<31:24>(v7397)
  t267 = extract<23:16>(v7397)
  t268 = extract<15:8>(v7397)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ddc5c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3b982: mov rbp, rsp
    rbp = v2770;

    // 0x141c3b98c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c3b994: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141c3b9ae: mov r13, rcx
    r13 = v2813;

    // 0x141c3b9be: mov rsi, rdx
    rsi = v2792;

    // 0x141c3b9c1: mov r14, rdx
    r14 = v2792;

    // 0x141c3b9d2: mov rax, rsi
    rax = v2830;

    // 0x141c3b9d8: mov rdi, rax
    rdi = v2841;

    // 0x141c3b9ed: mov rax, rcx
    rax = v2819;

    // 0x141c3b9f3: add rax, rdi
    rax = v2846;

    // 0x141c3ba26: mov rsi, rax
    rsi = v2869;

    // 0x141c3ba32: mov r8, rax
    r8 = v2869;

    // 0x141c3ba62: mov r10, rax
    r10 = v2869;

    // 0x141c3ba9d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141c3bb0d: mov r10, r11
    r10 = v2794;

    // 0x141c3bb14: mov r9, rdi
    r9 = v3307;

    // 0x141c3bb17: mov rax, rsi
    rax = v3227;

    // 0x141c3bb1d: mov rdi, rax
    rdi = v3313;

    // 0x141c3bb34: mov r11, r9
    r11 = v3309;

    // 0x141c3bb47: sub rdi, r8
    rdi = v3356;

    // 0x141c3bb5a: add rdx, r8
    rdx = v3382;

    // 0x141c3bb61: add rdx, r9
    rdx = v3390;

    // 0x141c3bb64: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141c3bb6f: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141c3bb78: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141c3bb8a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141c3bb93: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141c3bb9f: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141c3bba7: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141c3bbb3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c3bbfe: add rdi, r8
    rdi = v3574;

    // 0x141c3bc1c: mov rdi, r9
    rdi = v3488;

    // 0x141c3bc26: mov rdx, r9
    rdx = v3488;

    // 0x141c3bc58: mov rdx, rax
    rdx = v3313;

    // 0x141c3bc7e: mov r8, r11
    r8 = v3345;

    // 0x141c3bc88: sub rdi, rsi
    rdi = v3734;

    // 0x141c3bc9b: add rcx, rsi
    rcx = v3760;

    // 0x141c3bca2: add rcx, rdx
    rcx = v3768;

    // 0x141c3bcc0: mov rcx, rax
    rcx = v3313;

    // 0x141c3bceb: sub rcx, rdx
    rcx = v3845;

    // 0x141c3bcfe: add r11, rdx
    r11 = v3871;

    // 0x141c3bd05: add r11, rsi
    r11 = v3879;

    // 0x141c3bd15: mov rcx, rax
    rcx = v3313;

    // 0x141c3bd33: add rsi, rdx
    rsi = v3943;

    // 0x141c3bd6b: sub rax, rcx
    rax = v4010;

    // 0x141c3bd7e: add rsi, rcx
    rsi = v4036;

    // 0x141c3bd89: add rsi, rdx
    rsi = v4044;

    // 0x141c3bd9a: mov rcx, r14
    rcx = v2828;

    // 0x141c3bdab: mov rax, rcx
    rax = v4099;

    // 0x141c3bdb1: mov rsi, rax
    rsi = v4110;

    // 0x141c3bdca: sub rbx, rdi
    rbx = v3449;

    // 0x141c3bdd1: add rbx, rdi
    rbx = v3790;

    // 0x141c3bddb: mov r12, r10
    r12 = v3305;

    // 0x141c3bdff: mov r8, rdx
    r8 = v4217;

    // 0x141c3be02: add rax, rsi
    rax = v4115;

    // 0x141c3be2c: mov r14, rax
    r14 = v4223;

    // 0x141c3be33: mov rsi, rax
    rsi = v4223;

    // 0x141c3be75: mov rdx, rax
    rdx = v4223;

    // 0x141c3bef3: mov r15, r12
    r15 = v4184;

    // 0x141c3bf00: mov rbx, rdx
    rbx = v4612;

    // 0x141c3bf14: mov r8, qword ptr [rbp - 0x88]
    r8 = v3790;

    // 0x141c3bf1b: mov rdi, r8
    rdi = v4661;

    // 0x141c3bf1e: xor rdi, rdx
    rdi = v4659;

    // 0x141c3bf25: mov rcx, rdi
    rcx = v4672;

    // 0x141c3bf2c: mov rsi, rdi
    rsi = v4672;

    // 0x141c3bf54: mov rdi, r8
    rdi = v4661;

    // 0x141c3bf57: mov r10, r8
    r10 = v4661;

    // 0x141c3bf5a: xor rdi, rax
    rdi = v4722;

    // 0x141c3bf61: mov rcx, rdi
    rcx = v4735;

    // 0x141c3bf68: mov rdx, rdi
    rdx = v4735;

    // 0x141c3bf86: mov r9, r10
    r9 = v4726;

    // 0x141c3bf89: xor r9, r8
    r9 = v4782;

    // 0x141c3bf90: mov rcx, r9
    rcx = v4793;

    // 0x141c3bf97: mov rdi, r9
    rdi = v4793;

    // 0x141c3bfc2: mov r8, r10
    r8 = v4726;

    // 0x141c3bfc5: xor r8, rsi
    r8 = v4850;

    // 0x141c3bfcc: mov rcx, r8
    rcx = v4861;

    // 0x141c3bfd3: mov r9, r8
    r9 = v4861;

    // 0x141c3c006: add r14, rbx
    r14 = v4646;

    // 0x141c3c023: mov r8, r10
    r8 = v4726;

    // 0x141c3c026: xor r8, rdi
    r8 = v4965;

    // 0x141c3c02d: mov rcx, r8
    rcx = v4976;

    // 0x141c3c034: mov r9, r8
    r9 = v4976;

    // 0x141c3c05f: mov rbx, rcx
    rbx = v5037;

    // 0x141c3c070: mov r13, qword ptr [rbp - 0x38]
    r13 = v3475;

    // 0x141c3c074: mov rdi, r13
    rdi = v5059;

    // 0x141c3c077: xor rdi, rsi
    rdi = t1;

    // 0x141c3c07a: imul rdi, rsi
    rdi = t2;

    // 0x141c3c07e: mov rcx, rdi
    rcx = v5070;

    // 0x141c3c081: shr rcx, 0x3c
    rcx = t3;

    // 0x141c3c085: mov rdx, rdi
    rdx = v5070;

    // 0x141c3c088: shr rdx, 0x20
    rdx = t4;

    // 0x141c3c08c: shr rdx, cl
    rdx = t5;

    // 0x141c3c099: mov r9, r13
    r9 = v5059;

    // 0x141c3c09c: xor r9, r8
    r9 = t6;

    // 0x141c3c09f: imul r9, r8
    r9 = t7;

    // 0x141c3c0a3: mov rcx, r9
    rcx = v5110;

    // 0x141c3c0a6: shr rcx, 0x3c
    rcx = t8;

    // 0x141c3c0aa: mov r10, r9
    r10 = v5110;

    // 0x141c3c0ad: shr r10, 0x20
    r10 = t9;

    // 0x141c3c0b1: shr r10, cl
    r10 = t10;

    // 0x141c3c0b4: xor rdx, rdi
    rdx = t11;

    // 0x141c3c0b7: imul rdx, rsi
    rdx = t12;

    // 0x141c3c0bb: xor r10, r9
    r10 = t13;

    // 0x141c3c0be: imul r10, r8
    r10 = t14;

    // 0x141c3c0c6: mov r14, r15
    r14 = v4628;

    // 0x141c3c0cc: mov rax, qword ptr [rbp - 0x20]
    rax = v3728;

    // 0x141c3c0e0: sub r15, r12
    r15 = v5189;

    // 0x141c3c0e7: xor r10, rdx
    r10 = t15;

    // 0x141c3c0f6: xor rdi, r10
    rdi = t16;

    // 0x141c3c0f9: setne cl
    rcx = t17;

    // 0x141c3c10d: mov r9, r13
    r9 = v5059;

    // 0x141c3c110: xor r9, r8
    r9 = t18;

    // 0x141c3c113: imul r9, r8
    r9 = t19;

    // 0x141c3c117: mov rcx, r9
    rcx = v5250;

    // 0x141c3c11a: shr rcx, 0x3c
    rcx = t20;

    // 0x141c3c11e: mov r10, r9
    r10 = v5250;

    // 0x141c3c121: shr r10, 0x20
    r10 = t21;

    // 0x141c3c125: shr r10, cl
    r10 = t22;

    // 0x141c3c128: xor r10, r9
    r10 = t23;

    // 0x141c3c12b: imul r10, r8
    r10 = t24;

    // 0x141c3c12f: xor r10, rdx
    r10 = t25;

    // 0x141c3c13e: xor rcx, r10
    rcx = t26;

    // 0x141c3c141: setne sil
    rsi = t27;

    // 0x141c3c14c: or rcx, rdi
    rcx = t28;

    // 0x141c3c14f: sete bl
    rbx = t29;

    // 0x141c3c15c: mov r8, r13
    r8 = v5059;

    // 0x141c3c15f: xor r8, rdi
    r8 = t30;

    // 0x141c3c162: imul r8, rdi
    r8 = t31;

    // 0x141c3c166: mov rcx, r8
    rcx = v5346;

    // 0x141c3c169: shr rcx, 0x3c
    rcx = t32;

    // 0x141c3c16d: mov r9, r8
    r9 = v5346;

    // 0x141c3c170: shr r9, 0x20
    r9 = t33;

    // 0x141c3c174: shr r9, cl
    r9 = t34;

    // 0x141c3c181: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4163;

    // 0x141c3c189: xor r9, r8
    r9 = t35;

    // 0x141c3c18c: imul r9, rdi
    r9 = t36;

    // 0x141c3c192: xor r9, rdx
    r9 = t37;

    // 0x141c3c1a7: setne r8b
    r8 = t38;

    // 0x141c3c1b2: sete dil
    rdi = t39;

    // 0x141c3c1b6: mov r10, rdi
    r10 = v5452;

    // 0x141c3c1c6: mov r9, r13
    r9 = v5059;

    // 0x141c3c1c9: xor r9, r8
    r9 = t40;

    // 0x141c3c1cc: imul r9, r8
    r9 = t41;

    // 0x141c3c1d0: mov rcx, r9
    rcx = v5469;

    // 0x141c3c1d3: shr rcx, 0x3c
    rcx = t42;

    // 0x141c3c1d7: mov r11, r9
    r11 = v5469;

    // 0x141c3c1da: shr r11, 0x20
    r11 = t43;

    // 0x141c3c1de: shr r11, cl
    r11 = t44;

    // 0x141c3c1e8: xor r11, r9
    r11 = t45;

    // 0x141c3c1eb: imul r11, r8
    r11 = t46;

    // 0x141c3c1ef: xor r11, rdx
    r11 = t47;

    // 0x141c3c1f9: add r15, r12
    r15 = v5161;

    // 0x141c3c1fc: mov rax, r11
    rax = v5527;

    // 0x141c3c1ff: sub rax, r15
    rax = v5553;

    // 0x141c3c20c: add r8, rax
    r8 = t48;

    // 0x141c3c222: mov r13, r14
    r13 = v5165;

    // 0x141c3c228: add r8, r15
    r8 = v5545;

    // 0x141c3c235: mov r14, qword ptr [rbp - 0x10]
    r14 = v3462;

    // 0x141c3c239: mov r9, r14
    r9 = v5608;

    // 0x141c3c23c: xor r9, rdi
    r9 = t49;

    // 0x141c3c23f: imul r9, rdi
    r9 = t50;

    // 0x141c3c243: mov rcx, r9
    rcx = v5619;

    // 0x141c3c246: shr rcx, 0x3c
    rcx = t51;

    // 0x141c3c24a: mov rdx, r9
    rdx = v5619;

    // 0x141c3c24d: shr rdx, 0x20
    rdx = t52;

    // 0x141c3c251: shr rdx, cl
    rdx = t53;

    // 0x141c3c25e: mov r11, r14
    r11 = v5608;

    // 0x141c3c261: xor r11, r10
    r11 = t54;

    // 0x141c3c264: imul r11, r10
    r11 = t55;

    // 0x141c3c268: mov rcx, r11
    rcx = v5659;

    // 0x141c3c26b: shr rcx, 0x3c
    rcx = t56;

    // 0x141c3c26f: mov rbx, r11
    rbx = v5659;

    // 0x141c3c272: shr rbx, 0x20
    rbx = t57;

    // 0x141c3c276: shr rbx, cl
    rbx = t58;

    // 0x141c3c279: xor rdx, r9
    rdx = t59;

    // 0x141c3c27c: imul rdx, rdi
    rdx = t60;

    // 0x141c3c280: xor rbx, r11
    rbx = t61;

    // 0x141c3c283: imul rbx, r10
    rbx = t62;

    // 0x141c3c287: xor rbx, rdx
    rbx = t63;

    // 0x141c3c294: xor rdi, rbx
    rdi = t64;

    // 0x141c3c2a1: mov r10, r14
    r10 = v5608;

    // 0x141c3c2a4: xor r10, r9
    r10 = t65;

    // 0x141c3c2a7: imul r10, r9
    r10 = t66;

    // 0x141c3c2ab: mov rcx, r10
    rcx = v5737;

    // 0x141c3c2ae: shr rcx, 0x3c
    rcx = t67;

    // 0x141c3c2b2: mov r11, r10
    r11 = v5737;

    // 0x141c3c2b5: shr r11, 0x20
    r11 = t68;

    // 0x141c3c2b9: shr r11, cl
    r11 = t69;

    // 0x141c3c2bc: xor r11, r10
    r11 = t70;

    // 0x141c3c2bf: imul r11, r9
    r11 = t71;

    // 0x141c3c2c3: xor r11, rdx
    r11 = t72;

    // 0x141c3c2d0: xor rcx, r11
    rcx = t73;

    // 0x141c3c2e9: sub r12, r8
    r12 = v5815;

    // 0x141c3c2f0: or rcx, rdi
    rcx = t74;

    // 0x141c3c2f3: sete bl
    rbx = t75;

    // 0x141c3c300: mov r9, r14
    r9 = v5608;

    // 0x141c3c303: xor r9, rdi
    r9 = t76;

    // 0x141c3c306: imul r9, rdi
    r9 = t77;

    // 0x141c3c30a: mov rcx, r9
    rcx = v5849;

    // 0x141c3c30d: shr rcx, 0x3c
    rcx = t78;

    // 0x141c3c311: mov r10, r9
    r10 = v5849;

    // 0x141c3c314: shr r10, 0x20
    r10 = t79;

    // 0x141c3c318: shr r10, cl
    r10 = t80;

    // 0x141c3c325: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3951;

    // 0x141c3c329: mov r11b, byte ptr [rbp - 0x40]
    r11 = t81;

    // 0x141c3c331: xor r10, r9
    r10 = t82;

    // 0x141c3c334: imul r10, rdi
    r10 = t83;

    // 0x141c3c33a: xor r10, rdx
    r10 = t84;

    // 0x141c3c34c: sete sil
    rsi = t85;

    // 0x141c3c35a: mov r10, r14
    r10 = v5608;

    // 0x141c3c35d: xor r10, r9
    r10 = t86;

    // 0x141c3c360: imul r10, r9
    r10 = t87;

    // 0x141c3c364: mov rcx, r10
    rcx = v5943;

    // 0x141c3c367: shr rcx, 0x3c
    rcx = t88;

    // 0x141c3c36b: mov rdi, r10
    rdi = v5943;

    // 0x141c3c36e: shr rdi, 0x20
    rdi = t89;

    // 0x141c3c372: shr rdi, cl
    rdi = t90;

    // 0x141c3c37a: mov rax, rsi
    rax = v5974;

    // 0x141c3c381: xor rdi, r10
    rdi = t91;

    // 0x141c3c384: imul rdi, r9
    rdi = t92;

    // 0x141c3c388: xor rdi, rdx
    rdi = t93;

    // 0x141c3c38b: sub rdi, r8
    rdi = v6005;

    // 0x141c3c38e: sub rdi, r12
    rdi = v6012;

    // 0x141c3c39b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3516;

    // 0x141c3c39f: mov r10, r15
    r10 = v6030;

    // 0x141c3c3a2: xor r10, rdx
    r10 = v6028;

    // 0x141c3c3a9: mov rcx, r10
    rcx = v6041;

    // 0x141c3c3b0: mov r9, r10
    r9 = v6041;

    // 0x141c3c3c4: add rsi, rdi
    rsi = t94;

    // 0x141c3c3d8: mov r10, r15
    r10 = v6030;

    // 0x141c3c3db: xor r10, rdi
    r10 = v6091;

    // 0x141c3c3e2: mov rcx, r10
    rcx = v6102;

    // 0x141c3c3e9: mov rdx, r10
    rdx = v6102;

    // 0x141c3c414: mov r9, r15
    r9 = v6030;

    // 0x141c3c417: xor r9, rdi
    r9 = v6158;

    // 0x141c3c41e: mov rcx, r9
    rcx = v6169;

    // 0x141c3c425: mov r11, r9
    r11 = v6169;

    // 0x141c3c44d: mov rax, qword ptr [rbp - 8]
    rax = v2815;

    // 0x141c3c457: add rdi, r8
    rdi = v5598;

    // 0x141c3c464: sub r9, rdi
    r9 = v6250;

    // 0x141c3c483: mov r11, r15
    r11 = v6030;

    // 0x141c3c486: xor r11, r10
    r11 = v6286;

    // 0x141c3c48d: mov rcx, r11
    rcx = v6297;

    // 0x141c3c494: mov r14, r11
    r14 = v6297;

    // 0x141c3c4c6: mov r14, r15
    r14 = v6030;

    // 0x141c3c4c9: xor r14, r10
    r14 = v6370;

    // 0x141c3c4d0: mov rcx, r14
    rcx = v6381;

    // 0x141c3c4d7: mov r11, r14
    r11 = v6381;

    // 0x141c3c4e4: mov rbx, rax
    rbx = v6368;

    // 0x141c3c4f3: sub r11, r8
    r11 = v6432;

    // 0x141c3c4f6: sub r11, r12
    r11 = v6439;

    // 0x141c3c4f9: sub r11, rsi
    r11 = v6447;

    // 0x141c3c4fc: sub r11, r9
    r11 = v6455;

    // 0x141c3c50c: add rdi, qword ptr [rbp - 0x98]
    rdi = v3410;

    // 0x141c3c513: add rdi, r9
    rdi = v6481;

    // 0x141c3c527: mov r15, rbx
    r15 = v6414;

    // 0x141c3c52a: add rcx, rax
    rcx = v6499;

    // 0x141c3c53b: mov rax, qword ptr [rbp - 0x28]
    rax = v3423;

    // 0x141c3c53f: imul r9, rax
    r9 = t95;

    // 0x141c3c543: mov r8, qword ptr [rbp - 0x38]
    r8 = v3475;

    // 0x141c3c547: sub rax, r8
    rax = t96;

    // 0x141c3c54a: mov r10, qword ptr [rbp - 0x80]
    r10 = v5037;

    // 0x141c3c54e: mov rsi, r10
    rsi = v6550;

    // 0x141c3c551: mov r11, qword ptr [rbp - 0x78]
    r11 = v5171;

    // 0x141c3c555: or rsi, r11
    rsi = v6554;

    // 0x141c3c560: add r8, rsi
    r8 = v6540;

    // 0x141c3c563: sub r9, r8
    r9 = t97;

    // 0x141c3c566: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5498;

    // 0x141c3c56e: add rsi, r9
    rsi = v6596;

    // 0x141c3c571: mov rdi, r13
    rdi = v5594;

    // 0x141c3c57c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3661;

    // 0x141c3c586: sub rax, rsi
    rax = v6542;

    // 0x141c3c589: sub rdx, r8
    rdx = t98;

    // 0x141c3c58c: sub rdx, r9
    rdx = v6644;

    // 0x141c3c58f: add r9, r8
    r9 = v6578;

    // 0x141c3c592: mov r13, qword ptr [rbp - 0x10]
    r13 = v5974;

    // 0x141c3c596: mov r14, qword ptr [rbp - 0x20]
    r14 = v5802;

    // 0x141c3c59a: or r13, r14
    r13 = v6670;

    // 0x141c3c59d: mov rcx, rax
    rcx = v6636;

    // 0x141c3c5a4: sub rdx, rcx
    rdx = v6652;

    // 0x141c3c5a7: sub rax, rcx
    rax = v6636;

    // 0x141c3c5aa: add r9, rcx
    r9 = v6660;

    // 0x141c3c5ad: mov r12, qword ptr [rbp - 0x18]
    r12 = v6260;

    // 0x141c3c5b5: sub rax, rdx
    rax = v6693;

    // 0x141c3c5b8: add r9, rdx
    r9 = v6701;

    // 0x141c3c5bf: add r9, rax
    r9 = v6723;

    // 0x141c3c5cf: mov r8, rdi
    r8 = v6608;

    // 0x141c3c5d9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3436;

    // 0x141c3c5dd: sub rsi, rax
    rsi = t99;

    // 0x141c3c5ea: add rsi, rcx
    rsi = t100;

    // 0x141c3c5ed: mov rdx, r11
    rdx = v6554;

    // 0x141c3c5f0: or rdx, rbx
    rdx = v6594;

    // 0x141c3c5f3: or rdx, r13
    rdx = v6672;

    // 0x141c3c5fa: or rdx, r10
    rdx = v6550;

    // 0x141c3c605: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3449;

    // 0x141c3c609: sub rdi, rdx
    rdi = v6834;

    // 0x141c3c616: sub rsi, rdi
    rsi = v6777;

    // 0x141c3c619: sub rsi, rdx
    rsi = v6864;

    // 0x141c3c61c: add rdx, rax
    rdx = v6745;

    // 0x141c3c61f: add rdx, rdi
    rdx = v6880;

    // 0x141c3c637: add rax, rsi
    rax = v6917;

    // 0x141c3c63e: mov rax, qword ptr [rbp - 0x70]
    rax = v3275;

    // 0x141c3c642: or rax, r12
    rax = v6940;

    // 0x141c3c645: or rax, qword ptr [rbp - 0xb8]
    rax = t101;

    // 0x141c3c64c: or rax, qword ptr [rbp - 0xc0]
    rax = t102;

    // 0x141c3c653: or rax, qword ptr [rbp - 0xb0]
    rax = t103;

    // 0x141c3c65a: or rax, r13
    rax = v6963;

    // 0x141c3c65d: or rax, r15
    rax = v6970;

    // 0x141c3c660: mov rcx, rax
    rcx = v6977;

    // 0x141c3c66d: imul rax, rcx
    rax = t104;

    // 0x141c3c67b: add rcx, rax
    rcx = t105;

    // 0x141c3c67e: imul rcx, qword ptr [rbp - 0x58]
    rcx = t106;

    // 0x141c3c6af: mov rax, qword ptr [rbp - 0x68]
    rax = v3490;

    // 0x141c3c6b3: imul r8, rax
    r8 = t107;

    // 0x141c3c6b7: lea r12, [rcx + rax]
    r12 = t108;

    // 0x141c3c6bb: mov r13, qword ptr [rbp - 0x28]
    r13 = v6556;

    // 0x141c3c6bf: or r13, rbx
    r13 = v6594;

    // 0x141c3c6c6: add r8, rcx
    r8 = t109;

    // 0x141c3c6c9: sub r8, r13
    r8 = v7070;

    // 0x141c3c6d8: sub r12, rax
    r12 = v7055;

    // 0x141c3c6db: mov rax, r12
    rax = v7103;

    // 0x141c3c6e7: mov r14, qword ptr [rbp - 0x90]
    r14 = v3661;

    // 0x141c3c6f8: mov rcx, r14
    rcx = v7128;

    // 0x141c3c72e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4067;

    // 0x141c3c735: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4930;

    // 0x141c3c761: or r14, rax
    r14 = v7273;

    // 0x141c3c784: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x141c3c78b: mov rdx, qword ptr [rbp - 8]
    rdx = v6513;

    // 0x141c3c796: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6921;

    // 0x141c3c79e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7002;

    // 0x141c3c7d0: add r14, qword ptr [rbp - 0x58]
    r14 = v7028;

    // 0x141c3c7d8: add r14, rax
    r14 = v7475;

    // 0x141c3c7db: sub r14, r13
    r14 = v7490;

    // 0x141c3c7de: sub r14, r8
    r14 = v7498;

    // 0x141c3c7e1: add r15, qword ptr [rbp - 0x70]
    r15 = v7019;

    // 0x141c3c7e5: mov rax, qword ptr [rbp - 0x68]
    rax = v7113;

    // 0x141c3c7e9: sub r14, rax
    r14 = v7506;

    // 0x141c3c7ec: sub r12, rax
    r12 = v7103;

    // 0x141c3c7ef: add r15, rax
    r15 = v7514;

    // 0x141c3c7f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6260;

    // 0x141c3c7fa: sub r12, r14
    r12 = v7532;

    // 0x141c3c7fd: add r15, r14
    r15 = v7540;

    // 0x141c3c80d: mov r11, qword ptr [rbp - 0x40]
    r11 = v6511;

    // 0x141c3c815: add rax, r12
    rax = v7572;

    // 0x141c3c829: mov rax, qword ptr [rbp - 0xf0]
    rax = v2828;

    // 0x141c3c834: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4612;

    // 0x141c3c83e: mov r8, qword ptr [rbp - 0x28]
    r8 = v6556;

    // 0x141c3c846: add rdx, r8
    rdx = v7613;

    // 0x141c3c84c: mov rsi, rdx
    rsi = v7629;

    // 0x141c3c84f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5498;

    // 0x141c3c857: add r8, rcx
    r8 = v7649;

    // 0x141c3c85a: sub rax, r8
    rax = v7615;

    // 0x141c3c867: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6608;

    // 0x141c3c874: add rsi, rcx
    rsi = v7645;

    // 0x141c3c877: sub rdx, rcx
    rdx = v7680;

    // 0x141c3c87a: mov r8, qword ptr [rbp - 0x48]
    r8 = v6672;

    // 0x141c3c882: sub rdx, r8
    rdx = v7696;

    // 0x141c3c892: add rsi, r8
    rsi = v7688;

    // 0x141c3c895: sub rax, r8
    rax = v7661;

    // 0x141c3c89c: add rsi, rcx
    rsi = v7728;

    // 0x141c3c89f: sub rax, rcx
    rax = v7736;

    // 0x141c3c8a6: add rax, rsi
    rax = v7748;

    // 0x141c3c8bd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3503;

    // 0x141c3c8c4: sub rdx, rax
    rdx = t110;

    // 0x141c3c8d1: add rdx, rcx
    rdx = t111;

    // 0x141c3c8d4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6812;

    // 0x141c3c8dc: add rax, rsi
    rax = v7789;

    // 0x141c3c8df: mov r8, rsi
    r8 = v7818;

    // 0x141c3c8e2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3790;

    // 0x141c3c8f3: sub rdx, rsi
    rdx = v7808;

    // 0x141c3c8f6: sub rdx, r8
    rdx = v7854;

    // 0x141c3c8f9: add rsi, rax
    rsi = v7822;

    // 0x141c3c90d: add rax, rdx
    rax = v7880;

    // 0x141c3c921: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3410;

    // 0x141c3c92b: add rax, qword ptr [rbp - 0xd0]
    rax = t112;

    // 0x141c3c936: mov r9, rdi
    r9 = v7647;

    // 0x141c3c943: sub rcx, rax
    rcx = v7937;

    // 0x141c3c950: add rdx, rax
    rdx = v7947;

    // 0x141c3c953: mov r8, qword ptr [rbp - 0x20]
    r8 = v5802;

    // 0x141c3c95b: add rdx, rcx
    rdx = v7949;

    // 0x141c3c980: add rcx, rax
    rcx = v7990;

    // 0x141c3c994: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5037;

    // 0x141c3c9a6: lea rcx, [rdx + rax]
    rcx = v8025;

    // 0x141c3c9af: sub rdx, rcx
    rdx = v8021;

    // 0x141c3c9bc: add rsi, rdx
    rsi = v8041;

    // 0x141c3c9c3: sub rdx, rsi
    rdx = v8033;

    // 0x141c3c9c6: add rax, rdx
    rax = v8025;

    // 0x141c3c9db: sub rdx, rax
    rdx = v8055;

    // 0x141c3c9de: add r8, rdx
    r8 = v8075;

    // 0x141c3c9e6: sub rdx, r8
    rdx = v8081;

    // 0x141c3c9f3: add r9, rdx
    r9 = v8109;

    // 0x141c3c9fa: sub rdx, r9
    rdx = v8101;

    // 0x141c3ca07: add r10, rdx
    r10 = v8131;

    // 0x141c3ca0e: add rdi, qword ptr [rbp - 0xa0]
    rdi = v3488;

    // 0x141c3ca15: add rdi, rcx
    rdi = v8145;

    // 0x141c3ca18: add rdi, rsi
    rdi = v8153;

    // 0x141c3ca1b: add rdi, rax
    rdi = v8161;

    // 0x141c3ca1e: add rdi, r8
    rdi = v8169;

    // 0x141c3ca21: add rdi, r9
    rdi = v8177;

    // 0x141c3ca24: add rdi, r10
    rdi = v8185;

    // 0x141c3ca38: mov r12, rbx
    r12 = v7358;

    // 0x141c3ca42: pop rbp
    rbp = v2057;

    // 0x1403fb599: mov rsp, r12
    rsp = v8219;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7384;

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
    r9 = v7586;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7768;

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
    rdx = v7892;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fb5a9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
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
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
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

    // 0x140390b4e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ddc6d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ddc7e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c3b981: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3b9a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x94dc8d78de6ef7c4;

    // 0x141c3ba42: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ba48: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x2765797;

    // 0x141c3ba87: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ba97: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3baaa: cmp esi, edi
    *(bytes<0>*)<sym> = 0x646bda3;

    // 0x141c3baf3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd9b24f5b9c20ccbd;

    // 0x141c3bafa: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3275;

    // 0x141c3bb0a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd9b24f5b9c20ccbe;

    // 0x141c3bb68: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x4d;
    *(uint8_t*)0x7fff001fed9e = 0x2e;
    *(uint8_t*)0x7fff001fed9d = 0xe6;
    *(uint8_t*)0x7fff001fed9c = 0x58;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0x95;
    *(uint8_t*)0x7fff001fed99 = 0x27;
    *(uint64_t*)0x7fff001fed98 = v3410;

    // 0x141c3bb74: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t197;
    *(uint8_t*)0x7fff001fee0e = t198;
    *(uint8_t*)0x7fff001fee0d = t199;
    *(uint8_t*)0x7fff001fee0c = t200;
    *(uint8_t*)0x7fff001fee0b = t201;
    *(uint8_t*)0x7fff001fee0a = t202;
    *(uint8_t*)0x7fff001fee09 = t203;
    *(uint64_t*)0x7fff001fee08 = v3423;

    // 0x141c3bb7d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t204;
    *(uint8_t*)0x7fff001fedd6 = t205;
    *(uint8_t*)0x7fff001fedd5 = t206;
    *(uint8_t*)0x7fff001fedd4 = t207;
    *(uint8_t*)0x7fff001fedd3 = t208;
    *(uint8_t*)0x7fff001fedd2 = t209;
    *(uint8_t*)0x7fff001fedd1 = t210;
    *(uint64_t*)0x7fff001fedd0 = v3436;

    // 0x141c3bb86: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3449;

    // 0x141c3bb8f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
    *(uint64_t*)0x7fff001fee20 = v3462;

    // 0x141c3bb9b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t218;
    *(uint8_t*)0x7fff001fedfe = t219;
    *(uint8_t*)0x7fff001fedfd = t220;
    *(uint8_t*)0x7fff001fedfc = t221;
    *(uint8_t*)0x7fff001fedfb = t222;
    *(uint8_t*)0x7fff001fedfa = t223;
    *(uint8_t*)0x7fff001fedf9 = t224;
    *(uint64_t*)0x7fff001fedf8 = v3475;

    // 0x141c3bbaf: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t225;
    *(uint8_t*)0x7fff001fedce = t226;
    *(uint8_t*)0x7fff001fedcd = t227;
    *(uint8_t*)0x7fff001fedcc = t228;
    *(uint8_t*)0x7fff001fedcb = t229;
    *(uint8_t*)0x7fff001fedca = t230;
    *(uint8_t*)0x7fff001fedc9 = t231;
    *(uint64_t*)0x7fff001fedc8 = v3490;

    // 0x141c3bbbb: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t232;
    *(uint8_t*)0x7fff001fed3e = t233;
    *(uint8_t*)0x7fff001fed3d = t234;
    *(uint8_t*)0x7fff001fed3c = t235;
    *(uint8_t*)0x7fff001fed3b = t236;
    *(uint8_t*)0x7fff001fed3a = t237;
    *(uint8_t*)0x7fff001fed39 = t238;
    *(uint64_t*)0x7fff001fed38 = v3503;

    // 0x141c3bbc6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3516;

    // 0x141c3bc0b: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3586;

    // 0x141c3bc1f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3488;

    // 0x141c3bc44: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3661;

    // 0x141c3bcd7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3728;

    // 0x141c3bd2c: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3162;

    // 0x141c3bd36: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3951;

    // 0x141c3bd81: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x141c3bd8c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x65;
    *(uint8_t*)0x7fff001fed56 = 0x90;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0x2;
    *(uint8_t*)0x7fff001fed53 = 0x4d;
    *(uint8_t*)0x7fff001fed52 = 0x31;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v4067;

    // 0x141c3bd93: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2828;

    // 0x141c3bdbc: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141c3bdc3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3790;

    // 0x141c3bdd4: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4163;

    // 0x141c3be43: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be4c: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be8c: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be9c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3bea8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3beb4: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3bf03: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x80;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0xd0;
    *(uint8_t*)0x7fff001fed5c = 0x40;
    *(uint8_t*)0x7fff001fed5b = 0xc4;
    *(uint8_t*)0x7fff001fed5a = 0x71;
    *(uint8_t*)0x7fff001fed59 = 0xb1;
    *(uint64_t*)0x7fff001fed58 = v4612;

    // 0x141c3c009: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x80;
    *(uint8_t*)0x7fff001fed6e = 0x1d;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0x40;
    *(uint8_t*)0x7fff001fed6b = 0xc4;
    *(uint8_t*)0x7fff001fed6a = 0x71;
    *(uint8_t*)0x7fff001fed69 = 0xb1;
    *(uint64_t*)0x7fff001fed68 = v4930;

    // 0x141c3c052: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf201c3b4e945cc46;

    // 0x141c3c062: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5037;

    // 0x141c3c0d2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5171;

    // 0x141c3c0fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5226;

    // 0x141c3c145: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5313;

    // 0x141c3c185: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5377;

    // 0x141c3c1a4: cmp r9, rcx
    *(bytes<0>*)<sym> = t239;

    // 0x141c3c1ab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5439;

    // 0x141c3c1e4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5498;

    // 0x141c3c1f2: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t240;
    *(uint8_t*)0x7fff001fed66 = t241;
    *(uint8_t*)0x7fff001fed65 = t242;
    *(uint8_t*)0x7fff001fed64 = t243;
    *(uint8_t*)0x7fff001fed63 = t244;
    *(uint8_t*)0x7fff001fed62 = t245;
    *(uint8_t*)0x7fff001fed61 = t246;
    *(uint64_t*)0x7fff001fed60 = v5527;

    // 0x141c3c21f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa3f3969871715b0c;

    // 0x141c3c2db: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5802;

    // 0x141c3c32d: mov byte ptr [rcx + rsi], r11b
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x141c3c349: cmp r10, rcx
    *(bytes<0>*)<sym> = t247;

    // 0x141c3c37d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5974;

    // 0x141c3c46b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6260;

    // 0x141c3c4b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3641d462852cabde;

    // 0x141c3c52d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x5d;
    *(uint8_t*)0x7fff001fee2e = 0x22;
    *(uint8_t*)0x7fff001fee2d = 0x3;
    *(uint8_t*)0x7fff001fee2c = 0x77;
    *(uint8_t*)0x7fff001fee2b = 0x2d;
    *(uint8_t*)0x7fff001fee2a = 0xe;
    *(uint8_t*)0x7fff001fee29 = 0x89;
    *(uint64_t*)0x7fff001fee28 = v6513;

    // 0x141c3c558: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6556;

    // 0x141c3c5d2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x30;
    *(uint8_t*)0x7fff001fed8e = 0xb5;
    *(uint8_t*)0x7fff001fed8d = 0xf2;
    *(uint8_t*)0x7fff001fed8c = 0xde;
    *(uint8_t*)0x7fff001fed8b = 0x20;
    *(uint8_t*)0x7fff001fed8a = 0x6a;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v6608;

    // 0x141c3c5f6: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6672;

    // 0x141c3c5fd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6812;

    // 0x141c3c62f: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6511;

    // 0x141c3c63a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6921;

    // 0x141c3c683: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t248;
    *(uint8_t*)0x7fff001fede6 = t249;
    *(uint8_t*)0x7fff001fede5 = t250;
    *(uint8_t*)0x7fff001fede4 = t251;
    *(uint8_t*)0x7fff001fede3 = t252;
    *(uint8_t*)0x7fff001fede2 = t253;
    *(uint8_t*)0x7fff001fede1 = t254;
    *(uint64_t*)0x7fff001fede0 = v7002;

    // 0x141c3c6a1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v7028;

    // 0x141c3c6d4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7090;

    // 0x141c3c6e3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7113;

    // 0x141c3c710: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3c71e: cmp edx, eax
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141c3c73c: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v7210;

    // 0x141c3c76b: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3c772: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3c781: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141c3c78f: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x5d;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0x3;
    *(uint8_t*)0x7fff001fee44 = 0x77;
    *(uint8_t*)0x7fff001fee43 = 0x2d;
    *(uint8_t*)0x7fff001fee42 = 0xe;
    *(uint8_t*)0x7fff001fee41 = 0x89;
    *(uint64_t*)0x7fff001fee40 = v7360;

    // 0x141c3c792: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
    *(uint64_t*)0x7fff001fee48 = v6735;

    // 0x141c3c79a: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7384;

    // 0x141c3c7a2: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t262;
    *(uint8_t*)0x7fff001feeee = t263;
    *(uint8_t*)0x7fff001feeed = t264;
    *(uint8_t*)0x7fff001feeec = t265;
    *(uint8_t*)0x7fff001feeeb = t266;
    *(uint8_t*)0x7fff001feeea = t267;
    *(uint8_t*)0x7fff001feee9 = t268;
    *(uint64_t*)0x7fff001feee8 = v7397;

    // 0x141c3c7b3: test esi, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x141c3c818: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x10;
    *(uint64_t*)0x7fff001fef28 = v7586;

    // 0x141c3c8a9: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x80;
    *(uint8_t*)0x7fff001fef36 = 0x1d;
    *(uint8_t*)0x7fff001fef35 = 0xd0;
    *(uint8_t*)0x7fff001fef34 = 0x40;
    *(uint8_t*)0x7fff001fef33 = 0xc4;
    *(uint8_t*)0x7fff001fef32 = 0x71;
    *(uint8_t*)0x7fff001fef31 = 0xb1;
    *(uint64_t*)0x7fff001fef30 = v7768;

    // 0x141c3c910: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x2;
    *(uint64_t*)0x7fff001fefb0 = v7892;

    // 0x141c3c95e: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x31;
    *(uint8_t*)0x7fff001fefde = 0x44;
    *(uint8_t*)0x7fff001fefdd = 0x3f;
    *(uint8_t*)0x7fff001fefdc = 0xb9;
    *(uint8_t*)0x7fff001fefdb = 0x7f;
    *(uint8_t*)0x7fff001fefda = 0xd1;
    *(uint8_t*)0x7fff001fefd9 = 0x8d;
    *(uint64_t*)0x7fff001fefd8 = v7963;

    // 0x141c3c983: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa;
    *(uint8_t*)0x7fff001fefe6 = 0xc4;
    *(uint8_t*)0x7fff001fefe5 = 0xff;
    *(uint8_t*)0x7fff001fefe4 = 0xe6;
    *(uint8_t*)0x7fff001fefe3 = 0x2e;
    *(uint8_t*)0x7fff001fefe2 = 0xf;
    *(uint8_t*)0x7fff001fefe1 = 0xbe;
    *(uint64_t*)0x7fff001fefe0 = v7998;

    // 0x1403fb59c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x1403fb5a1;

    // 0x1403fb5a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x1403fb5ad;

    // 0x801dd040c471f68d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = 0x7f;
```
