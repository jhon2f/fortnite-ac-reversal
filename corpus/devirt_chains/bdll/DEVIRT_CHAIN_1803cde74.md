# Devirtualized pseudocode — chain bdll_1803cde74

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cde74` |
| seed | `0x9740dfa3c8758690` |
| insns_emulated | `896` |
| expected_insns | `804` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 800 |
| raw mem_writes | 1057 |
| stmts after lifting | 1857 |
| constant-only writes before fold | 1117 |
| constant-only writes after fold  | 1117 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 527 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v4570 ^ v4568)
    t2 = (v4572 * v4568)
    t3 = (v4583 >> 0x3c)
    t4 = (v4592 >> 0x20)
    t5 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
    t6 = (v4601 ^ v4579)
    t7 = (v4618 * v4568)
    t8 = (v4631 ^ v4629)
    t9 = (v4633 * v4629)
   t10 = (v4644 >> 0x3c)
   t11 = (v4653 >> 0x20)
   t12 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t13 = (v4662 ^ v4640)
   t14 = (v4669 * v4629)
   t15 = (v4625 ^ v4676)
   t16 = (v4687 ^ v4680)
   t17 = (v4698 ^ v4696)
   t18 = (v4700 * v4696)
   t19 = (v4711 >> 0x3c)
   t20 = (v4720 >> 0x20)
   t21 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t22 = (v4729 ^ v4707)
   t23 = (v4736 * v4696)
   t24 = (v4743 ^ v4676)
   t25 = (v4756 ^ v4754)
   t26 = (v4758 * v4754)
   t27 = (v4769 >> 0x3c)
   t28 = (v4778 >> 0x20)
   t29 = (v4780 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
   t30 = (v4794 ^ v4747)
   t31 = (v4796 | v4689)
   t32 = (v4787 ^ v4765)
   t33 = (v4810 * v4754)
   t34 = (v4817 ^ v4676)
   t35 = (v4828 ^ v4821)
   t36 = (v4830 | v4803)
   t37 = concat(0x0, ((v4907 == 1) ? 0x1 : 0x0))
   t38 = (v4292 - v4333)
   t39 = (v4387 - v4942)
   t40 = -(v4333)
   t41 = (v4990 ^ v4992)
   t42 = (v4994 * v4992)
   t43 = (v5005 >> 0x3c)
   t44 = (v5014 >> 0x20)
   t45 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
   t46 = (v5023 ^ v5001)
   t47 = (v5037 * v4992)
   t48 = (v5044 ^ v4676)
   t49 = (v5098 + v5090)
   t50 = (v4982 + v4374)
   t51 = (v5340 - v5338)
   t52 = (v5392 - v5338)
   t53 = (v5481 - v5338)
   t54 = (v5489 + v5457)
   t55 = (v5513 + v5505)
   t56 = (v5728 - v5479)
   t57 = (v5949 - v5674)
   t58 = (v5959 + v5951)
   t59 = (v5980 - v6028)
   t60 = (v6040 + v6032)
   t61 = (v6077 - v6075)
   t62 = (v6106 - v6091)
   t63 = (v6285 - v3401)
   t64 = (v6295 + v6287)
   t65 = (v6028 + v5681)
   t66 = (v4361 - v5479)
   t67 = (v6643 - v6645)
   t68 = (v6655 + v6647)
   t69 = (v6667 - v6675)
   t70 = (v6689 + v6687)
   t71 = (v6657 - v6675)
   t72 = (v6675 + v5392)
   t73 = (v7017 * v7015)
   t74 = (v7023 >> 0x20)
   t75 = (v7032 >> 0x3c)
   t76 = (v7025 >> (zext<64>(extract<7:0>(v7034)) & 0x3f))
   t77 = (v7041 ^ v7019)
   t78 = (v7048 * v7015)
   t79 = (v7055 ^ v7013)
   t80 = (v7066 * v7059)
   t81 = (v7072 ^ v7068)
   t82 = (v7059 * v7089)
   t83 = (v7095 ^ v7091)
   t84 = extract<63:0>(bvudiv(0x0, zext<?>(v6903)))
   t85 = extract<63:0>(bvurem(0x0, zext<?>(v6903)))
   t86 = extract<63:56>(v2059)
   t87 = extract<55:48>(v2059)
   t88 = extract<47:40>(v2059)
   t89 = extract<39:32>(v2059)
   t90 = extract<31:24>(v2059)
   t91 = extract<23:16>(v2059)
   t92 = extract<15:8>(v2059)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2056)
  t101 = extract<55:48>(v2056)
  t102 = extract<47:40>(v2056)
  t103 = extract<39:32>(v2056)
  t104 = extract<31:24>(v2056)
  t105 = extract<23:16>(v2056)
  t106 = extract<15:8>(v2056)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2049)
  t115 = extract<55:48>(v2049)
  t116 = extract<47:40>(v2049)
  t117 = extract<39:32>(v2049)
  t118 = extract<31:24>(v2049)
  t119 = extract<23:16>(v2049)
  t120 = extract<15:8>(v2049)
  t121 = extract<63:56>(v2055)
  t122 = extract<55:48>(v2055)
  t123 = extract<47:40>(v2055)
  t124 = extract<39:32>(v2055)
  t125 = extract<31:24>(v2055)
  t126 = extract<23:16>(v2055)
  t127 = extract<15:8>(v2055)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2051)
  t136 = extract<55:48>(v2051)
  t137 = extract<47:40>(v2051)
  t138 = extract<39:32>(v2051)
  t139 = extract<31:24>(v2051)
  t140 = extract<23:16>(v2051)
  t141 = extract<15:8>(v2051)
  t142 = extract<63:56>(v2247)
  t143 = extract<55:48>(v2247)
  t144 = extract<47:40>(v2247)
  t145 = extract<39:32>(v2247)
  t146 = extract<31:24>(v2247)
  t147 = extract<23:16>(v2247)
  t148 = extract<15:8>(v2247)
  t149 = extract<63:56>(v2058)
  t150 = extract<55:48>(v2058)
  t151 = extract<47:40>(v2058)
  t152 = extract<39:32>(v2058)
  t153 = extract<31:24>(v2058)
  t154 = extract<23:16>(v2058)
  t155 = extract<15:8>(v2058)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v4279)
  t171 = extract<55:48>(v4279)
  t172 = extract<47:40>(v4279)
  t173 = extract<39:32>(v4279)
  t174 = extract<31:24>(v4279)
  t175 = extract<23:16>(v4279)
  t176 = extract<15:8>(v4279)
  t177 = extract<63:56>(v4294)
  t178 = extract<55:48>(v4294)
  t179 = extract<47:40>(v4294)
  t180 = extract<39:32>(v4294)
  t181 = extract<31:24>(v4294)
  t182 = extract<23:16>(v4294)
  t183 = extract<15:8>(v4294)
  t184 = extract<63:56>(v4307)
  t185 = extract<55:48>(v4307)
  t186 = extract<47:40>(v4307)
  t187 = extract<39:32>(v4307)
  t188 = extract<31:24>(v4307)
  t189 = extract<23:16>(v4307)
  t190 = extract<15:8>(v4307)
  t191 = extract<63:56>(v4320)
  t192 = extract<55:48>(v4320)
  t193 = extract<47:40>(v4320)
  t194 = extract<39:32>(v4320)
  t195 = extract<31:24>(v4320)
  t196 = extract<23:16>(v4320)
  t197 = extract<15:8>(v4320)
  t198 = extract<63:56>(v4348)
  t199 = extract<55:48>(v4348)
  t200 = extract<47:40>(v4348)
  t201 = extract<39:32>(v4348)
  t202 = extract<31:24>(v4348)
  t203 = extract<23:16>(v4348)
  t204 = extract<15:8>(v4348)
  t205 = extract<63:56>(v4361)
  t206 = extract<55:48>(v4361)
  t207 = extract<47:40>(v4361)
  t208 = extract<39:32>(v4361)
  t209 = extract<31:24>(v4361)
  t210 = extract<23:16>(v4361)
  t211 = extract<15:8>(v4361)
  t212 = extract<63:56>(v4389)
  t213 = extract<55:48>(v4389)
  t214 = extract<47:40>(v4389)
  t215 = extract<39:32>(v4389)
  t216 = extract<31:24>(v4389)
  t217 = extract<23:16>(v4389)
  t218 = extract<15:8>(v4389)
  t219 = extract<63:56>(v5048)
  t220 = extract<55:48>(v5048)
  t221 = extract<47:40>(v5048)
  t222 = extract<39:32>(v5048)
  t223 = extract<31:24>(v5048)
  t224 = extract<23:16>(v5048)
  t225 = extract<15:8>(v5048)
  t226 = extract<63:56>(v5306)
  t227 = extract<55:48>(v5306)
  t228 = extract<47:40>(v5306)
  t229 = extract<39:32>(v5306)
  t230 = extract<31:24>(v5306)
  t231 = extract<23:16>(v5306)
  t232 = extract<15:8>(v5306)
  t233 = extract<63:56>(v5623)
  t234 = extract<55:48>(v5623)
  t235 = extract<47:40>(v5623)
  t236 = extract<39:32>(v5623)
  t237 = extract<31:24>(v5623)
  t238 = extract<23:16>(v5623)
  t239 = extract<15:8>(v5623)
  t240 = extract<63:56>((v4361 - v5479))
  t241 = extract<55:48>((v4361 - v5479))
  t242 = extract<47:40>((v4361 - v5479))
  t243 = extract<39:32>((v4361 - v5479))
  t244 = extract<31:24>((v4361 - v5479))
  t245 = extract<23:16>((v4361 - v5479))
  t246 = extract<15:8>((v4361 - v5479))
  t247 = extract<63:56>(v5961)
  t248 = extract<55:48>(v5961)
  t249 = extract<47:40>(v5961)
  t250 = extract<39:32>(v5961)
  t251 = extract<31:24>(v5961)
  t252 = extract<23:16>(v5961)
  t253 = extract<15:8>(v5961)
  t254 = extract<63:56>(v6042)
  t255 = extract<55:48>(v6042)
  t256 = extract<47:40>(v6042)
  t257 = extract<39:32>(v6042)
  t258 = extract<31:24>(v6042)
  t259 = extract<23:16>(v6042)
  t260 = extract<15:8>(v6042)
  t261 = extract<63:56>(v6210)
  t262 = extract<55:48>(v6210)
  t263 = extract<47:40>(v6210)
  t264 = extract<39:32>(v6210)
  t265 = extract<31:24>(v6210)
  t266 = extract<23:16>(v6210)
  t267 = extract<15:8>(v6210)
  t268 = extract<63:56>(v6297)
  t269 = extract<55:48>(v6297)
  t270 = extract<47:40>(v6297)
  t271 = extract<39:32>(v6297)
  t272 = extract<31:24>(v6297)
  t273 = extract<23:16>(v6297)
  t274 = extract<15:8>(v6297)
  t275 = extract<63:56>(v6553)
  t276 = extract<55:48>(v6553)
  t277 = extract<47:40>(v6553)
  t278 = extract<39:32>(v6553)
  t279 = extract<31:24>(v6553)
  t280 = extract<23:16>(v6553)
  t281 = extract<15:8>(v6553)
  t282 = extract<63:56>(v6739)
  t283 = extract<55:48>(v6739)
  t284 = extract<47:40>(v6739)
  t285 = extract<39:32>(v6739)
  t286 = extract<31:24>(v6739)
  t287 = extract<23:16>(v6739)
  t288 = extract<15:8>(v6739)
  t289 = extract<63:56>(v6939)
  t290 = extract<55:48>(v6939)
  t291 = extract<47:40>(v6939)
  t292 = extract<39:32>(v6939)
  t293 = extract<31:24>(v6939)
  t294 = extract<23:16>(v6939)
  t295 = extract<15:8>(v6939)
  t296 = extract<63:56>(v6897)
  t297 = extract<55:48>(v6897)
  t298 = extract<47:40>(v6897)
  t299 = extract<39:32>(v6897)
  t300 = extract<31:24>(v6897)
  t301 = extract<23:16>(v6897)
  t302 = extract<15:8>(v6897)
  t303 = extract<63:56>(v6931)
  t304 = extract<55:48>(v6931)
  t305 = extract<47:40>(v6931)
  t306 = extract<39:32>(v6931)
  t307 = extract<31:24>(v6931)
  t308 = extract<23:16>(v6931)
  t309 = extract<15:8>(v6931)
  t310 = (v6925 & v7074)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181722bcd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18175416f: mov rbp, rsp
    rbp = v2770;

    // 0x181754179: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18175417e: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1817541ba: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181754208: add r12, rcx
    r12 = v2798;

    // 0x181754233: mov r10, r9
    r10 = v2957;

    // 0x181754243: mov r9, rdi
    r9 = v2794;

    // 0x181754249: sub rdx, rcx
    rdx = v2972;

    // 0x181754264: add r12, rcx
    r12 = v3013;

    // 0x181754267: add r12, rdi
    r12 = v3021;

    // 0x1817542a9: mov r14, r9
    r14 = v2970;

    // 0x1817542af: sub rcx, rdx
    rcx = v3100;

    // 0x1817542c6: add r11, rdx
    r11 = v3130;

    // 0x1817542c9: add r11, rdi
    r11 = v3138;

    // 0x1817542da: mov r8, rax
    r8 = v2838;

    // 0x1817542dd: xor r8, rdx
    r8 = v3165;

    // 0x1817542e4: mov rcx, r8
    rcx = v3176;

    // 0x1817542eb: mov r11, r8
    r11 = v3176;

    // 0x1817542ff: mov r10, rax
    r10 = v2838;

    // 0x181754302: xor r10, r9
    r10 = v3205;

    // 0x181754309: mov rcx, r10
    rcx = v3216;

    // 0x181754310: mov rdi, r10
    rdi = v3216;

    // 0x181754332: mov r9, rax
    r9 = v2838;

    // 0x181754335: xor r9, r8
    r9 = v3267;

    // 0x18175433c: mov rcx, r9
    rcx = v3278;

    // 0x181754343: mov rdx, r9
    rdx = v3278;

    // 0x181754361: mov r9, rax
    r9 = v2838;

    // 0x181754364: xor r9, r8
    r9 = v3325;

    // 0x18175436b: mov rcx, r9
    rcx = v3336;

    // 0x181754372: mov r10, r9
    r10 = v3336;

    // 0x1817543c9: mov r9, rax
    r9 = v2838;

    // 0x1817543cc: xor r9, r8
    r9 = v3445;

    // 0x1817543d3: mov rcx, r9
    rcx = v3456;

    // 0x1817543da: mov r10, r9
    r10 = v3456;

    // 0x181754405: mov r13, rcx
    r13 = v3517;

    // 0x181754416: mov r10, rax
    r10 = v2838;

    // 0x181754419: xor r10, r9
    r10 = v3537;

    // 0x181754420: mov rcx, r10
    rcx = v3548;

    // 0x181754427: mov r8, r10
    r8 = v3548;

    // 0x18175443b: mov rbx, rax
    rbx = v2838;

    // 0x18175443e: xor rbx, r11
    rbx = v3577;

    // 0x181754445: mov rcx, rbx
    rcx = v3588;

    // 0x18175444c: mov rdi, rbx
    rdi = v3588;

    // 0x18175447e: mov r10, rax
    r10 = v2838;

    // 0x181754481: xor r10, r8
    r10 = v3655;

    // 0x181754488: mov rcx, r10
    rcx = v3666;

    // 0x18175448f: mov r11, r10
    r11 = v3666;

    // 0x1817544c8: sub r8, rdx
    r8 = v3746;

    // 0x1817544df: mov r10, rax
    r10 = v2838;

    // 0x1817544e2: xor r10, r9
    r10 = v3769;

    // 0x1817544e9: mov rcx, r10
    rcx = v3780;

    // 0x1817544f0: mov r11, r10
    r11 = v3780;

    // 0x181754525: mov r11, r9
    r11 = v3850;

    // 0x181754536: mov r9, rax
    r9 = v2838;

    // 0x181754539: xor r9, rsi
    r9 = v3870;

    // 0x181754540: mov rcx, r9
    rcx = v3881;

    // 0x181754547: mov r10, r9
    r10 = v3881;

    // 0x18175455b: add r8, rdx
    r8 = v3722;

    // 0x18175455e: sub r10, r8
    r10 = v3921;

    // 0x181754572: add rcx, r8
    rcx = v3928;

    // 0x181754575: mov r11, rcx
    r11 = v3958;

    // 0x181754582: mov rsi, rax
    rsi = v2838;

    // 0x181754585: xor rsi, rdx
    rsi = v3968;

    // 0x18175458c: mov rcx, rsi
    rcx = v3979;

    // 0x181754593: mov r8, rsi
    r8 = v3979;

    // 0x1817545a7: mov r9, rax
    r9 = v2838;

    // 0x1817545aa: xor r9, rdi
    r9 = v4008;

    // 0x1817545b1: mov rcx, r9
    rcx = v4019;

    // 0x1817545b8: mov r10, r9
    r10 = v4019;

    // 0x1817545ea: mov rdi, rax
    rdi = v2838;

    // 0x1817545ed: xor rdi, rsi
    rdi = v4086;

    // 0x1817545f4: mov rcx, rdi
    rcx = v4097;

    // 0x1817545fb: mov r9, rdi
    r9 = v4097;

    // 0x181754623: mov r10, r15
    r10 = v2899;

    // 0x181754633: sub rdi, r11
    rdi = v4175;

    // 0x181754636: mov r9, r11
    r9 = v3966;

    // 0x181754658: mov r14, rax
    r14 = v2838;

    // 0x18175465b: xor r14, rsi
    r14 = v4224;

    // 0x181754662: mov rcx, r14
    rcx = v4235;

    // 0x181754669: mov rdi, r14
    rdi = v4235;

    // 0x181754673: mov r15, qword ptr [rbp - 0x58]
    r15 = v2673;

    // 0x181754677: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x181754681: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x18175468c: mov r13, qword ptr [r15 + 0x38]
    r13 = v2050;

    // 0x181754690: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x181754698: mov rcx, qword ptr [r15 + 0x80]
    rcx = v2049;

    // 0x1817546a3: mov rcx, qword ptr [r15 + 0xa0]
    rcx = v2055;

    // 0x1817546ae: mov rbx, qword ptr [r15 + 0xb8]
    rbx = v2054;

    // 0x1817546b5: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2398;

    // 0x1817546c3: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v2051;

    // 0x1817546ce: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2247;

    // 0x1817546ea: mov r11, qword ptr [r15 + 0x120]
    r11 = v2058;

    // 0x1817546f1: mov rcx, qword ptr [r15 + 0x138]
    rcx = v2053;

    // 0x18175472d: mov r10, rsi
    r10 = v4457;

    // 0x18175473a: xor rax, rdi
    rax = v4461;

    // 0x181754741: mov rcx, rax
    rcx = v4470;

    // 0x181754748: mov rsi, rax
    rsi = v4470;

    // 0x181754766: mov r8, r9
    r8 = v4185;

    // 0x18175476d: sub rsi, r9
    rsi = v4530;

    // 0x181754770: mov r9, qword ptr [rbp - 0x38]
    r9 = v4200;

    // 0x181754774: sub rsi, r9
    rsi = v4550;

    // 0x181754781: mov rdx, rbx
    rdx = v4333;

    // 0x181754784: xor rdx, rax
    rdx = t1;

    // 0x181754787: imul rdx, rax
    rdx = t2;

    // 0x18175478b: mov rcx, rdx
    rcx = v4579;

    // 0x18175478e: shr rcx, 0x3c
    rcx = t3;

    // 0x181754792: mov rdi, rdx
    rdi = v4579;

    // 0x181754795: shr rdi, 0x20
    rdi = t4;

    // 0x181754799: shr rdi, cl
    rdi = t5;

    // 0x1817547a9: xor rdi, rdx
    rdi = t6;

    // 0x1817547ac: imul rdi, rax
    rdi = t7;

    // 0x1817547ba: mov rsi, rbx
    rsi = v4333;

    // 0x1817547bd: xor rsi, rax
    rsi = t8;

    // 0x1817547c0: imul rsi, rax
    rsi = t9;

    // 0x1817547c4: mov rcx, rsi
    rcx = v4640;

    // 0x1817547c7: shr rcx, 0x3c
    rcx = t10;

    // 0x1817547cb: mov rdx, rsi
    rdx = v4640;

    // 0x1817547ce: shr rdx, 0x20
    rdx = t11;

    // 0x1817547d2: shr rdx, cl
    rdx = t12;

    // 0x1817547d5: xor rdx, rsi
    rdx = t13;

    // 0x1817547d8: imul rdx, rax
    rdx = t14;

    // 0x1817547dc: xor rdi, rdx
    rdi = t15;

    // 0x1817547e9: xor rax, rdi
    rax = t16;

    // 0x1817547f6: mov r14, rbx
    r14 = v4333;

    // 0x1817547f9: xor r14, rdi
    r14 = t17;

    // 0x1817547fc: imul r14, rdi
    r14 = t18;

    // 0x181754800: mov rcx, r14
    rcx = v4707;

    // 0x181754803: shr rcx, 0x3c
    rcx = t19;

    // 0x181754807: mov rsi, r14
    rsi = v4707;

    // 0x18175480a: shr rsi, 0x20
    rsi = t20;

    // 0x18175480e: shr rsi, cl
    rsi = t21;

    // 0x181754811: xor rsi, r14
    rsi = t22;

    // 0x181754814: imul rsi, rdi
    rsi = t23;

    // 0x181754818: xor rsi, rdx
    rsi = t24;

    // 0x181754825: mov r14, rbx
    r14 = v4333;

    // 0x181754828: xor r14, rdi
    r14 = t25;

    // 0x18175482b: imul r14, rdi
    r14 = t26;

    // 0x18175482f: mov rcx, r14
    rcx = v4765;

    // 0x181754832: shr rcx, 0x3c
    rcx = t27;

    // 0x181754836: mov r12, r14
    r12 = v4765;

    // 0x181754839: shr r12, 0x20
    r12 = t28;

    // 0x18175483d: shr r12, cl
    r12 = t29;

    // 0x18175484a: xor rcx, rsi
    rcx = t30;

    // 0x18175484d: or rcx, rax
    rcx = t31;

    // 0x181754850: xor r12, r14
    r12 = t32;

    // 0x181754853: imul r12, rdi
    r12 = t33;

    // 0x181754857: xor r12, rdx
    r12 = t34;

    // 0x181754864: xor rax, r12
    rax = t35;

    // 0x18175486c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2959;

    // 0x181754877: add r9, r15
    r9 = v4837;

    // 0x18175487a: add r9, r8
    r9 = v4537;

    // 0x181754887: sub r10, r9
    r10 = v4868;

    // 0x181754898: or rax, rcx
    rax = t36;

    // 0x1817548a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3146;

    // 0x1817548b3: sete dil
    rdi = t37;

    // 0x1817548b7: sub r13, rbx
    r13 = t38;

    // 0x1817548ba: mov r12, qword ptr [rbp - 0x18]
    r12 = v3517;

    // 0x1817548c2: lea r14, [rbx + r12]
    r14 = v4333;

    // 0x1817548c6: sub r11, r14
    r11 = t39;

    // 0x1817548ce: add r12, r11
    r12 = v4952;

    // 0x1817548d1: sub r13, r12
    r13 = v4928;

    // 0x1817548d7: mov rsi, r12
    rsi = v4972;

    // 0x1817548da: sub rsi, rbx
    rsi = t40;

    // 0x1817548dd: mov rax, rbx
    rax = v4333;

    // 0x1817548ea: xor rax, r8
    rax = t41;

    // 0x1817548ed: imul rax, r8
    rax = t42;

    // 0x1817548f1: mov rcx, rax
    rcx = v5001;

    // 0x1817548f4: shr rcx, 0x3c
    rcx = t43;

    // 0x1817548f8: mov rbx, rax
    rbx = v5001;

    // 0x1817548fb: shr rbx, 0x20
    rbx = t44;

    // 0x1817548ff: shr rbx, cl
    rbx = t45;

    // 0x181754905: xor rbx, rax
    rbx = t46;

    // 0x181754908: imul rbx, r8
    rbx = t47;

    // 0x18175490c: xor rbx, rdx
    rbx = t48;

    // 0x181754916: sub rbx, qword ptr [rbp - 0x68]
    rbx = v5048;

    // 0x18175491a: sub rbx, qword ptr [rbp - 0x38]
    rbx = v5066;

    // 0x18175491e: sub rbx, r15
    rbx = v5074;

    // 0x181754921: sub rbx, r10
    rbx = v5082;

    // 0x18175492e: add rdx, rbx
    rdx = t49;

    // 0x181754931: add r9, qword ptr [rbp - 0xa8]
    r9 = v4266;

    // 0x181754938: add r9, r10
    r9 = v5108;

    // 0x181754950: add rcx, rdx
    rcx = v5126;

    // 0x181754953: mov rdx, rcx
    rdx = v5149;

    // 0x18175495a: mov rcx, r13
    rcx = v4964;

    // 0x18175495d: mov r15, qword ptr [rbp - 0x48]
    r15 = v3850;

    // 0x181754965: add rsi, qword ptr [rbp - 0x90]
    rsi = t50;

    // 0x18175496c: sub rsi, rcx
    rsi = v5178;

    // 0x18175496f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4187;

    // 0x181754977: sub r12, rcx
    r12 = v4972;

    // 0x18175497a: add rcx, rsi
    rcx = v5196;

    // 0x18175497d: sub r12, rsi
    r12 = v5200;

    // 0x181754980: add r11, r14
    r11 = v4942;

    // 0x181754983: sub r13, rcx
    r13 = v4964;

    // 0x181754986: add r11, rcx
    r11 = v5224;

    // 0x181754989: mov rcx, r13
    rcx = v5232;

    // 0x18175498c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4501;

    // 0x181754994: sub r12, rcx
    r12 = v5216;

    // 0x181754997: sub r13, rcx
    r13 = v5232;

    // 0x18175499a: add r11, rcx
    r11 = v5240;

    // 0x18175499d: mov r10, qword ptr [rbp - 0x50]
    r10 = v4878;

    // 0x1817549a5: sub r13, r12
    r13 = v5264;

    // 0x1817549a8: add r11, r12
    r11 = v5272;

    // 0x1817549af: add r11, r13
    r11 = v5294;

    // 0x1817549b2: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1817549bd: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4389;

    // 0x1817549c4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4294;

    // 0x1817549c8: sub rdi, r8
    rdi = t51;

    // 0x1817549cb: mov r11, qword ptr [rbp - 0x18]
    r11 = v3517;

    // 0x1817549cf: mov rcx, r11
    rcx = v5350;

    // 0x1817549e0: mov r9, qword ptr [rbp - 0x40]
    r9 = v3098;

    // 0x1817549f5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4335;

    // 0x181754a06: sub rax, r8
    rax = t52;

    // 0x181754a09: sub rax, rcx
    rax = v5411;

    // 0x181754a0c: mov r13, qword ptr [rbp - 8]
    r13 = v3728;

    // 0x181754a14: add rax, rcx
    rax = v5354;

    // 0x181754a17: sub rdi, rax
    rdi = v5342;

    // 0x181754a1a: mov rdx, rdi
    rdx = v5441;

    // 0x181754a32: mov r15, r9
    r15 = v5360;

    // 0x181754a35: mov rsi, r12
    rsi = v5382;

    // 0x181754a38: mov r9, r12
    r9 = v5382;

    // 0x181754a3b: sub rsi, rax
    rsi = v5477;

    // 0x181754a3e: sub rsi, r8
    rsi = t53;

    // 0x181754a41: add rsi, rcx
    rsi = t54;

    // 0x181754a44: sub rsi, rdx
    rsi = v5497;

    // 0x181754a51: add rcx, rsi
    rcx = t55;

    // 0x181754a58: add rcx, rdx
    rcx = v5451;

    // 0x181754a5b: lea rdx, [rax + r8]
    rdx = v5338;

    // 0x181754a5f: add rdx, rcx
    rdx = v5535;

    // 0x181754a62: sub rdi, rcx
    rdi = v5441;

    // 0x181754a65: add rcx, rax
    rcx = v5433;

    // 0x181754a68: mov rax, rdi
    rax = v5545;

    // 0x181754a6f: add rdx, rax
    rdx = v5537;

    // 0x181754a72: add rcx, rax
    rcx = v5563;

    // 0x181754a75: sub rdi, rax
    rdi = v5545;

    // 0x181754a7f: add rdx, rcx
    rdx = v5567;

    // 0x181754a82: sub rdi, rcx
    rdi = v5583;

    // 0x181754a8a: add rdi, rdx
    rdi = v5603;

    // 0x181754a8d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x181754aa2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4307;

    // 0x181754aa6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4913;

    // 0x181754aad: sub rdx, r10
    rdx = v5654;

    // 0x181754ab0: mov rax, r11
    rax = v5350;

    // 0x181754acb: sub r8, r10
    r8 = v5681;

    // 0x181754ace: sub r8, rax
    r8 = v5700;

    // 0x181754ad5: add r8, rax
    r8 = v5668;

    // 0x181754ad8: mov r12, qword ptr [rbp - 0x78]
    r12 = v4320;

    // 0x181754adc: sub r12, r9
    r12 = t56;

    // 0x181754ae6: mov rcx, r9
    rcx = v5479;

    // 0x181754ae9: mov rax, rdx
    rax = v5658;

    // 0x181754aec: sub rax, r8
    rax = v5757;

    // 0x181754aef: mov rdx, rax
    rdx = v5759;

    // 0x181754af2: mov r9, rax
    r9 = v5759;

    // 0x181754af5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3850;

    // 0x181754b0a: sub rcx, r8
    rcx = v5755;

    // 0x181754b10: sub rcx, r10
    rcx = v5794;

    // 0x181754b13: sub rcx, rdx
    rcx = v5802;

    // 0x181754b28: add rdi, rdx
    rdi = v5773;

    // 0x181754b2f: add rcx, rdi
    rcx = v5832;

    // 0x181754b32: sub r9, rdi
    r9 = v5769;

    // 0x181754b35: add rdi, r8
    rdi = v5720;

    // 0x181754b38: mov rdx, r9
    rdx = v5850;

    // 0x181754b40: add rcx, rdx
    rcx = v5868;

    // 0x181754b43: add rdi, rdx
    rdi = v5868;

    // 0x181754b46: sub r9, rdx
    r9 = v5850;

    // 0x181754b51: add rcx, rdi
    rcx = v5904;

    // 0x181754b54: mov rdx, r9
    rdx = v5888;

    // 0x181754b57: sub rdx, rdi
    rdx = v5916;

    // 0x181754b5f: add rdx, rcx
    rdx = v5908;

    // 0x181754b69: mov rcx, r12
    rcx = v5730;

    // 0x181754b6c: sub rcx, rsi
    rcx = t57;

    // 0x181754b79: add rdx, rcx
    rdx = t58;

    // 0x181754ba1: or rsi, rbx
    rsi = v6010;

    // 0x181754ba4: mov rdi, rbx
    rdi = v5771;

    // 0x181754ba7: mov rbx, rsi
    rbx = v6017;

    // 0x181754baa: imul rbx, rdx
    rbx = v5961;

    // 0x181754bae: sub rax, rbx
    rax = t59;

    // 0x181754bbb: add rcx, rax
    rcx = t60;

    // 0x181754bcc: mov rcx, r11
    rcx = v5350;

    // 0x181754be1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4374;

    // 0x181754be8: mov r12, qword ptr [rbp - 0x30]
    r12 = v4348;

    // 0x181754bec: sub r12, rdx
    r12 = t61;

    // 0x181754bf3: lea r8, [rdx + rcx]
    r8 = v6075;

    // 0x181754bf7: mov rdx, rcx
    rdx = v6087;

    // 0x181754c01: mov r11, qword ptr [rbp - 0x98]
    r11 = v4279;

    // 0x181754c08: sub r11, r8
    r11 = t62;

    // 0x181754c15: add rcx, rax
    rcx = v6116;

    // 0x181754c24: add rdx, r13
    rdx = v6141;

    // 0x181754c27: sub r12, rdx
    r12 = v6079;

    // 0x181754c2a: mov r14, r12
    r14 = v6153;

    // 0x181754c31: mov r15, rdi
    r15 = v6024;

    // 0x181754c34: sub r11, r13
    r11 = v6108;

    // 0x181754c37: sub r11, r14
    r11 = v6169;

    // 0x181754c3a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4187;

    // 0x181754c49: sub r12, r14
    r12 = v6153;

    // 0x181754c4c: sub r12, r11
    r12 = v6202;

    // 0x181754c56: mov r8, qword ptr [rbp - 0x20]
    r8 = v4501;

    // 0x181754c5e: sub r10, r13
    r10 = v6229;

    // 0x181754c61: sub r10, r11
    r10 = v6243;

    // 0x181754c64: sub r10, r14
    r10 = v6251;

    // 0x181754c67: sub r10, r12
    r10 = v6259;

    // 0x181754c77: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5048;

    // 0x181754c7e: sub r10, qword ptr [rbp - 0xb0]
    r10 = t63;

    // 0x181754c8f: add rdx, r10
    rdx = t64;

    // 0x181754c96: sub rax, qword ptr [rbp - 0x18]
    rax = v6071;

    // 0x181754ca4: add rdx, rax
    rdx = v6324;

    // 0x181754caf: sub rax, rdx
    rax = v6316;

    // 0x181754cbc: add r15, rax
    r15 = v6357;

    // 0x181754cc3: sub rax, r15
    rax = v6349;

    // 0x181754cd0: add r10, rax
    r10 = v6379;

    // 0x181754cd7: sub rax, r10
    rax = v6371;

    // 0x181754ce4: add r8, rax
    r8 = v6401;

    // 0x181754ce7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4878;

    // 0x181754cef: sub rax, r8
    rax = v6393;

    // 0x181754cfc: add r11, rax
    r11 = v6425;

    // 0x181754d03: mov rax, qword ptr [rbp - 0x30]
    rax = v6210;

    // 0x181754d07: sub rax, r12
    rax = v6439;

    // 0x181754d0a: sub rax, rdi
    rax = v6441;

    // 0x181754d0d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5030;

    // 0x181754d19: mov rcx, qword ptr [rbp - 8]
    rcx = v6297;

    // 0x181754d29: or rdx, qword ptr [rbp - 0x50]
    rdx = v4878;

    // 0x181754d2d: or rdx, qword ptr [rbp - 0x20]
    rdx = v4501;

    // 0x181754d31: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5961;

    // 0x181754d38: add rbx, qword ptr [rbp - 0x60]
    rbx = t65;

    // 0x181754d3c: mov rax, qword ptr [rbp - 0x40]
    rax = v6042;

    // 0x181754d45: sub rcx, rax
    rcx = v6511;

    // 0x181754d48: add rbx, rax
    rbx = v6519;

    // 0x181754d4f: add rbx, rcx
    rbx = v6541;

    // 0x181754d52: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x181754d5d: add r13, qword ptr [rbp - 0x90]
    r13 = v4374;

    // 0x181754d64: add r13, qword ptr [rbp - 0x88]
    r13 = v6574;

    // 0x181754d6b: add r13, r14
    r13 = v6582;

    // 0x181754d6e: add r13, qword ptr [rbp - 0x98]
    r13 = v6590;

    // 0x181754d75: add r13, r12
    r13 = v6598;

    // 0x181754d78: add r13, rdi
    r13 = v6606;

    // 0x181754d7b: add r13, qword ptr [rbp - 0x30]
    r13 = v6614;

    // 0x181754d86: mov r12, rcx
    r12 = v6561;

    // 0x181754d89: mov rdi, qword ptr [rbp - 0xa0]
    rdi = t66;

    // 0x181754d90: mov rax, qword ptr [rbp - 0x70]
    rax = v5362;

    // 0x181754d94: sub rdi, rax
    rdi = t67;

    // 0x181754da1: add rcx, rdi
    rcx = t68;

    // 0x181754da4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5457;

    // 0x181754dab: imul rsi, rcx
    rsi = v6657;

    // 0x181754daf: sub rdi, rsi
    rdi = t69;

    // 0x181754db2: mov rax, rdi
    rax = v6679;

    // 0x181754dbf: add rdi, rax
    rdi = t70;

    // 0x181754dc7: sub rcx, rsi
    rcx = t71;

    // 0x181754dca: sub rcx, rdi
    rcx = v6703;

    // 0x181754dd1: add rsi, qword ptr [rbp - 0x80]
    rsi = t72;

    // 0x181754dd5: add rsi, rdi
    rsi = v6723;

    // 0x181754dd8: add rsi, rcx
    rsi = v6731;

    // 0x181754de3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3401;

    // 0x181754dfe: add rax, qword ptr [rbp - 8]
    rax = v6770;

    // 0x181754e0a: add r9, qword ptr [rbp - 0xd8]
    r9 = v2792;

    // 0x181754e11: add r9, qword ptr [rbp - 0x18]
    r9 = v6797;

    // 0x181754e15: add r9, qword ptr [rbp - 0x48]
    r9 = v6805;

    // 0x181754e19: add r9, r15
    r9 = v6813;

    // 0x181754e1c: add r9, r10
    r9 = v6821;

    // 0x181754e1f: add r9, r8
    r9 = v6829;

    // 0x181754e22: add r9, r11
    r9 = v6837;

    // 0x181754e3d: pop rbp
    rbp = v2057;

    // 0x1803a780d: mov rsp, r12
    rsp = v6641;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5306;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5623;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5930;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6553;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6622;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6739;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6913;

    // 0x18014a178: mov rax, rcx
    rax = v6911;

    // 0x18014a185: mov rsi, rcx
    rsi = v6911;

    // 0x18014a188: imul rsi, r11
    rsi = t73;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7019;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t74;

    // 0x18014a193: mov rcx, rsi
    rcx = v7019;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t75;

    // 0x18014a19a: shr rdx, cl
    rdx = t76;

    // 0x18014a19d: xor rdx, rsi
    rdx = t77;

    // 0x18014a1a0: imul rdx, r11
    rdx = t78;

    // 0x18014a1a4: xor rdx, rax
    rdx = t79;

    // 0x18014a1b1: imul rax, rdx
    rax = t80;

    // 0x18014a1bf: xor rcx, rax
    rcx = t81;

    // 0x18014a1d1: imul rdx, rax
    rdx = t82;

    // 0x18014a1df: xor rsi, rdx
    rsi = t83;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7074;

    // 0x18014a1ea: mov rax, r11
    rax = v7104;

    // 0x18014a1f0: div r8
    rax = t84;
    rdx = t85;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee7f = t93;
    *(uint8_t*)0x7fff001fee7e = t94;
    *(uint8_t*)0x7fff001fee7d = t95;
    *(uint8_t*)0x7fff001fee7c = t96;
    *(uint8_t*)0x7fff001fee7b = t97;
    *(uint8_t*)0x7fff001fee7a = t98;
    *(uint8_t*)0x7fff001fee79 = t99;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t100;
    *(uint8_t*)0x7fff001fee26 = t101;
    *(uint8_t*)0x7fff001fee25 = t102;
    *(uint8_t*)0x7fff001fee24 = t103;
    *(uint8_t*)0x7fff001fee23 = t104;
    *(uint8_t*)0x7fff001fee22 = t105;
    *(uint8_t*)0x7fff001fee21 = t106;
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
    *(uint8_t*)0x7fff001feebf = t107;
    *(uint8_t*)0x7fff001feebe = t108;
    *(uint8_t*)0x7fff001feebd = t109;
    *(uint8_t*)0x7fff001feebc = t110;
    *(uint8_t*)0x7fff001feebb = t111;
    *(uint8_t*)0x7fff001feeba = t112;
    *(uint8_t*)0x7fff001feeb9 = t113;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t114;
    *(uint8_t*)0x7fff001feec6 = t115;
    *(uint8_t*)0x7fff001feec5 = t116;
    *(uint8_t*)0x7fff001feec4 = t117;
    *(uint8_t*)0x7fff001feec3 = t118;
    *(uint8_t*)0x7fff001feec2 = t119;
    *(uint8_t*)0x7fff001feec1 = t120;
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
    *(uint8_t*)0x7fff001feee7 = t121;
    *(uint8_t*)0x7fff001feee6 = t122;
    *(uint8_t*)0x7fff001feee5 = t123;
    *(uint8_t*)0x7fff001feee4 = t124;
    *(uint8_t*)0x7fff001feee3 = t125;
    *(uint8_t*)0x7fff001feee2 = t126;
    *(uint8_t*)0x7fff001feee1 = t127;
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
    *(uint8_t*)0x7fff001feeff = t128;
    *(uint8_t*)0x7fff001feefe = t129;
    *(uint8_t*)0x7fff001feefd = t130;
    *(uint8_t*)0x7fff001feefc = t131;
    *(uint8_t*)0x7fff001feefb = t132;
    *(uint8_t*)0x7fff001feefa = t133;
    *(uint8_t*)0x7fff001feef9 = t134;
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
    *(uint8_t*)0x7fff001fef0f = t135;
    *(uint8_t*)0x7fff001fef0e = t136;
    *(uint8_t*)0x7fff001fef0d = t137;
    *(uint8_t*)0x7fff001fef0c = t138;
    *(uint8_t*)0x7fff001fef0b = t139;
    *(uint8_t*)0x7fff001fef0a = t140;
    *(uint8_t*)0x7fff001fef09 = t141;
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
    *(uint8_t*)0x7fff001fef37 = t142;
    *(uint8_t*)0x7fff001fef36 = t143;
    *(uint8_t*)0x7fff001fef35 = t144;
    *(uint8_t*)0x7fff001fef34 = t145;
    *(uint8_t*)0x7fff001fef33 = t146;
    *(uint8_t*)0x7fff001fef32 = t147;
    *(uint8_t*)0x7fff001fef31 = t148;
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
    *(uint8_t*)0x7fff001fef67 = t149;
    *(uint8_t*)0x7fff001fef66 = t150;
    *(uint8_t*)0x7fff001fef65 = t151;
    *(uint8_t*)0x7fff001fef64 = t152;
    *(uint8_t*)0x7fff001fef63 = t153;
    *(uint8_t*)0x7fff001fef62 = t154;
    *(uint8_t*)0x7fff001fef61 = t155;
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
    *(uint8_t*)0x7fff001fef7f = t156;
    *(uint8_t*)0x7fff001fef7e = t157;
    *(uint8_t*)0x7fff001fef7d = t158;
    *(uint8_t*)0x7fff001fef7c = t159;
    *(uint8_t*)0x7fff001fef7b = t160;
    *(uint8_t*)0x7fff001fef7a = t161;
    *(uint8_t*)0x7fff001fef79 = t162;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t163;
    *(uint8_t*)0x7fff001fefbe = t164;
    *(uint8_t*)0x7fff001fefbd = t165;
    *(uint8_t*)0x7fff001fefbc = t166;
    *(uint8_t*)0x7fff001fefbb = t167;
    *(uint8_t*)0x7fff001fefba = t168;
    *(uint8_t*)0x7fff001fefb9 = t169;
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

    // 0x1803cde8b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181722bde: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181722bef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18175416e: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18175419d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb000fcdce73e18d;

    // 0x1817541b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb000fcdce73e18e;

    // 0x1817541d2: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1817541f4: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc1ee3d3b3dd5d050;

    // 0x18175422c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xa1fb8577f2bde01c;

    // 0x18175425d: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2959;

    // 0x181754281: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1817542cc: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3146;

    // 0x1817543a3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x26;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0xb9;
    *(uint8_t*)0x7fff001fed84 = 0x3a;
    *(uint8_t*)0x7fff001fed83 = 0x2b;
    *(uint8_t*)0x7fff001fed82 = 0x2f;
    *(uint8_t*)0x7fff001fed81 = 0xcd;
    *(uint64_t*)0x7fff001fed80 = v3401;

    // 0x1817543f8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbbbf74c7ddff3a42;

    // 0x181754408: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3517;

    // 0x1817544ba: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3728;

    // 0x181754511: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3e6e226bf306479;

    // 0x181754528: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3850;

    // 0x18175461c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3098;

    // 0x18175463c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4187;

    // 0x181754644: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4200;

    // 0x18175467a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0xb4;
    *(uint8_t*)0x7fff001fed8d = 0x30;
    *(uint8_t*)0x7fff001fed8c = 0x1f;
    *(uint8_t*)0x7fff001fed8b = 0xc3;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0x1d;
    *(uint64_t*)0x7fff001fed88 = v4266;

    // 0x181754685: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t170;
    *(uint8_t*)0x7fff001fed9e = t171;
    *(uint8_t*)0x7fff001fed9d = t172;
    *(uint8_t*)0x7fff001fed9c = t173;
    *(uint8_t*)0x7fff001fed9b = t174;
    *(uint8_t*)0x7fff001fed9a = t175;
    *(uint8_t*)0x7fff001fed99 = t176;
    *(uint64_t*)0x7fff001fed98 = v4279;

    // 0x181754694: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t177;
    *(uint8_t*)0x7fff001fedc6 = t178;
    *(uint8_t*)0x7fff001fedc5 = t179;
    *(uint8_t*)0x7fff001fedc4 = t180;
    *(uint8_t*)0x7fff001fedc3 = t181;
    *(uint8_t*)0x7fff001fedc2 = t182;
    *(uint8_t*)0x7fff001fedc1 = t183;
    *(uint64_t*)0x7fff001fedc0 = v4294;

    // 0x18175469f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t184;
    *(uint8_t*)0x7fff001fedd6 = t185;
    *(uint8_t*)0x7fff001fedd5 = t186;
    *(uint8_t*)0x7fff001fedd4 = t187;
    *(uint8_t*)0x7fff001fedd3 = t188;
    *(uint8_t*)0x7fff001fedd2 = t189;
    *(uint8_t*)0x7fff001fedd1 = t190;
    *(uint64_t*)0x7fff001fedd0 = v4307;

    // 0x1817546aa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t191;
    *(uint8_t*)0x7fff001fedbe = t192;
    *(uint8_t*)0x7fff001fedbd = t193;
    *(uint8_t*)0x7fff001fedbc = t194;
    *(uint8_t*)0x7fff001fedbb = t195;
    *(uint8_t*)0x7fff001fedba = t196;
    *(uint8_t*)0x7fff001fedb9 = t197;
    *(uint64_t*)0x7fff001fedb8 = v4320;

    // 0x1817546bc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4335;

    // 0x1817546ca: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t198;
    *(uint8_t*)0x7fff001fee06 = t199;
    *(uint8_t*)0x7fff001fee05 = t200;
    *(uint8_t*)0x7fff001fee04 = t201;
    *(uint8_t*)0x7fff001fee03 = t202;
    *(uint8_t*)0x7fff001fee02 = t203;
    *(uint8_t*)0x7fff001fee01 = t204;
    *(uint64_t*)0x7fff001fee00 = v4348;

    // 0x1817546d5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t205;
    *(uint8_t*)0x7fff001fed96 = t206;
    *(uint8_t*)0x7fff001fed95 = t207;
    *(uint8_t*)0x7fff001fed94 = t208;
    *(uint8_t*)0x7fff001fed93 = t209;
    *(uint8_t*)0x7fff001fed92 = t210;
    *(uint8_t*)0x7fff001fed91 = t211;
    *(uint64_t*)0x7fff001fed90 = v4361;

    // 0x1817546e3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4374;

    // 0x1817546f8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t212;
    *(uint8_t*)0x7fff001fed76 = t213;
    *(uint8_t*)0x7fff001fed75 = t214;
    *(uint8_t*)0x7fff001fed74 = t215;
    *(uint8_t*)0x7fff001fed73 = t216;
    *(uint8_t*)0x7fff001fed72 = t217;
    *(uint8_t*)0x7fff001fed71 = t218;
    *(uint64_t*)0x7fff001fed70 = v4389;

    // 0x181754709: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x1803208af = 0x0;
    *(uint8_t*)0x1803208ae = 0x0;
    *(uint8_t*)0x1803208ad = 0x0;
    *(uint8_t*)0x1803208ac = 0x0;
    *(uint8_t*)0x1803208ab = 0x0;
    *(uint8_t*)0x1803208aa = 0x0;
    *(uint8_t*)0x1803208a9 = 0x0;
    *(uint64_t*)0x1803208a8 = v2838;

    // 0x181754726: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe30ee9f13f0ff0af;

    // 0x181754758: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4501;

    // 0x181754769: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4185;

    // 0x18175488e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4878;

    // 0x1817548ac: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4913;

    // 0x18175490f: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t219;
    *(uint8_t*)0x7fff001fed66 = t220;
    *(uint8_t*)0x7fff001fed65 = t221;
    *(uint8_t*)0x7fff001fed64 = t222;
    *(uint8_t*)0x7fff001fed63 = t223;
    *(uint8_t*)0x7fff001fed62 = t224;
    *(uint8_t*)0x7fff001fed61 = t225;
    *(uint64_t*)0x7fff001fed60 = v5048;

    // 0x18175494c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5030;

    // 0x181754956: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xe1;
    *(uint8_t*)0x7fff001fedfe = 0xc0;
    *(uint8_t*)0x7fff001fedfd = 0x1a;
    *(uint8_t*)0x7fff001fedfc = 0x21;
    *(uint8_t*)0x7fff001fedfb = 0x5a;
    *(uint8_t*)0x7fff001fedfa = 0x90;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v5149;

    // 0x1817549b6: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0xe1;
    *(uint8_t*)0x7fff001fee46 = 0xc0;
    *(uint8_t*)0x7fff001fee45 = 0x1a;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x90;
    *(uint8_t*)0x7fff001fee41 = 0xc1;
    *(uint64_t*)0x7fff001fee40 = v5157;

    // 0x1817549b9: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
    *(uint64_t*)0x7fff001fee78 = v5306;

    // 0x1817549e7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xcd;
    *(uint8_t*)0x7fff001fedc6 = 0xbd;
    *(uint8_t*)0x7fff001fedc5 = 0x15;
    *(uint8_t*)0x7fff001fedc4 = 0x82;
    *(uint8_t*)0x7fff001fedc3 = 0xc;
    *(uint8_t*)0x7fff001fedc2 = 0x4b;
    *(uint8_t*)0x7fff001fedc1 = 0x45;
    *(uint64_t*)0x7fff001fedc0 = v5362;

    // 0x181754a02: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x9d;
    *(uint8_t*)0x7fff001fedb6 = 0xfb;
    *(uint8_t*)0x7fff001fedb5 = 0x1a;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0x47;
    *(uint8_t*)0x7fff001fedb2 = 0x15;
    *(uint8_t*)0x7fff001fedb1 = 0xc1;
    *(uint64_t*)0x7fff001fedb0 = v5392;

    // 0x181754a2e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x6;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0x4;
    *(uint8_t*)0x7fff001fedcc = 0x50;
    *(uint8_t*)0x7fff001fedcb = 0x24;
    *(uint8_t*)0x7fff001fedca = 0x6b;
    *(uint8_t*)0x7fff001fedc9 = 0x7;
    *(uint64_t*)0x7fff001fedc8 = v5457;

    // 0x181754a91: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t233;
    *(uint8_t*)0x7fff001feebe = t234;
    *(uint8_t*)0x7fff001feebd = t235;
    *(uint8_t*)0x7fff001feebc = t236;
    *(uint8_t*)0x7fff001feebb = t237;
    *(uint8_t*)0x7fff001feeba = t238;
    *(uint8_t*)0x7fff001feeb9 = t239;
    *(uint64_t*)0x7fff001feeb8 = v5623;

    // 0x181754ac7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x5e;
    *(uint8_t*)0x7fff001fedd6 = 0x29;
    *(uint8_t*)0x7fff001fedd5 = 0x26;
    *(uint8_t*)0x7fff001fedd4 = 0xef;
    *(uint8_t*)0x7fff001fedd3 = 0x39;
    *(uint8_t*)0x7fff001fedd2 = 0x12;
    *(uint8_t*)0x7fff001fedd1 = 0x20;
    *(uint64_t*)0x7fff001fedd0 = v5681;

    // 0x181754adf: sub qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t240;
    *(uint8_t*)0x7fff001fed96 = t241;
    *(uint8_t*)0x7fff001fed95 = t242;
    *(uint8_t*)0x7fff001fed94 = t243;
    *(uint8_t*)0x7fff001fed93 = t244;
    *(uint8_t*)0x7fff001fed92 = t245;
    *(uint8_t*)0x7fff001fed91 = t246;
    *(uint64_t*)0x7fff001fed90 = t66;

    // 0x181754b62: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5930;

    // 0x181754b7c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t247;
    *(uint8_t*)0x7fff001fedbe = t248;
    *(uint8_t*)0x7fff001fedbd = t249;
    *(uint8_t*)0x7fff001fedbc = t250;
    *(uint8_t*)0x7fff001fedbb = t251;
    *(uint8_t*)0x7fff001fedba = t252;
    *(uint8_t*)0x7fff001fedb9 = t253;
    *(uint64_t*)0x7fff001fedb8 = v5961;

    // 0x181754bbe: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t254;
    *(uint8_t*)0x7fff001fedf6 = t255;
    *(uint8_t*)0x7fff001fedf5 = t256;
    *(uint8_t*)0x7fff001fedf4 = t257;
    *(uint8_t*)0x7fff001fedf3 = t258;
    *(uint8_t*)0x7fff001fedf2 = t259;
    *(uint8_t*)0x7fff001fedf1 = t260;
    *(uint64_t*)0x7fff001fedf0 = v6042;

    // 0x181754bfa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6087;

    // 0x181754c1c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6126;

    // 0x181754c42: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6187;

    // 0x181754c4f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t261;
    *(uint8_t*)0x7fff001fee06 = t262;
    *(uint8_t*)0x7fff001fee05 = t263;
    *(uint8_t*)0x7fff001fee04 = t264;
    *(uint8_t*)0x7fff001fee03 = t265;
    *(uint8_t*)0x7fff001fee02 = t266;
    *(uint8_t*)0x7fff001fee01 = t267;
    *(uint64_t*)0x7fff001fee00 = v6210;

    // 0x181754c92: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t268;
    *(uint8_t*)0x7fff001fee2e = t269;
    *(uint8_t*)0x7fff001fee2d = t270;
    *(uint8_t*)0x7fff001fee2c = t271;
    *(uint8_t*)0x7fff001fee2b = t272;
    *(uint8_t*)0x7fff001fee2a = t273;
    *(uint8_t*)0x7fff001fee29 = t274;
    *(uint64_t*)0x7fff001fee28 = v6297;

    // 0x181754cab: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6334;

    // 0x181754d15: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6459;

    // 0x181754d21: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6476;

    // 0x181754d56: mov qword ptr [rcx + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t275;
    *(uint8_t*)0x7fff001feee6 = t276;
    *(uint8_t*)0x7fff001feee5 = t277;
    *(uint8_t*)0x7fff001feee4 = t278;
    *(uint8_t*)0x7fff001feee3 = t279;
    *(uint8_t*)0x7fff001feee2 = t280;
    *(uint8_t*)0x7fff001feee1 = t281;
    *(uint64_t*)0x7fff001feee0 = v6553;

    // 0x181754d7f: mov qword ptr [rcx + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6622;

    // 0x181754ddb: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t282;
    *(uint8_t*)0x7fff001fef36 = t283;
    *(uint8_t*)0x7fff001fef35 = t284;
    *(uint8_t*)0x7fff001fef34 = t285;
    *(uint8_t*)0x7fff001fef33 = t286;
    *(uint8_t*)0x7fff001fef32 = t287;
    *(uint8_t*)0x7fff001fef31 = t288;
    *(uint64_t*)0x7fff001fef30 = v6739;

    // 0x181754e02: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb4;
    *(uint8_t*)0x7fff001fefde = 0xf6;
    *(uint8_t*)0x7fff001fefdd = 0xe9;
    *(uint8_t*)0x7fff001fefdc = 0x37;
    *(uint8_t*)0x7fff001fefdb = 0x64;
    *(uint8_t*)0x7fff001fefda = 0x24;
    *(uint8_t*)0x7fff001fefd9 = 0xd9;
    *(uint64_t*)0x7fff001fefd8 = v6778;

    // 0x1803a7810: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7815;

    // 0x1803a781d: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x1803a7822;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t289;
    *(uint8_t*)0x7fff001feff6 = t290;
    *(uint8_t*)0x7fff001feff5 = t291;
    *(uint8_t*)0x7fff001feff4 = t292;
    *(uint8_t*)0x7fff001feff3 = t293;
    *(uint8_t*)0x7fff001feff2 = t294;
    *(uint8_t*)0x7fff001feff1 = t295;
    *(uint64_t*)0x7fff001feff0 = v6939;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t296;
    *(uint8_t*)0x7fff001fefee = t297;
    *(uint8_t*)0x7fff001fefed = t298;
    *(uint8_t*)0x7fff001fefec = t299;
    *(uint8_t*)0x7fff001fefeb = t300;
    *(uint8_t*)0x7fff001fefea = t301;
    *(uint8_t*)0x7fff001fefe9 = t302;
    *(uint64_t*)0x7fff001fefe8 = v6897;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t303;
    *(uint8_t*)0x7fff001fefe6 = t304;
    *(uint8_t*)0x7fff001fefe5 = t305;
    *(uint8_t*)0x7fff001fefe4 = t306;
    *(uint8_t*)0x7fff001fefe3 = t307;
    *(uint8_t*)0x7fff001fefe2 = t308;
    *(uint8_t*)0x7fff001fefe1 = t309;
    *(uint64_t*)0x7fff001fefe0 = v6931;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6925;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t310;
```
