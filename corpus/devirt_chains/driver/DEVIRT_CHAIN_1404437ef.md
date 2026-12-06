# Devirtualized pseudocode — chain driver_1404437ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404437ef` |
| seed | `0x2f7a62b8e899e3bc` |
| insns_emulated | `856` |
| expected_insns | `5679` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 732 |
| raw mem_writes | 1299 |
| stmts after lifting | 2031 |
| constant-only writes before fold | 1369 |
| constant-only writes after fold  | 1369 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 679 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2935)
    t2 = (v4317 ^ v4313)
    t3 = (v4319 * v4313)
    t4 = (v4330 >> 0x3c)
    t5 = (v4339 >> 0x20)
    t6 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
    t7 = (v4357 ^ v4355)
    t8 = (v4359 * v4355)
    t9 = (v4370 >> 0x3c)
   t10 = (v4379 >> 0x20)
   t11 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t12 = (v4348 ^ v4326)
   t13 = (v4395 * v4313)
   t14 = (v4388 ^ v4366)
   t15 = (v4406 * v4355)
   t16 = (v4413 ^ v4402)
   t17 = (v4424 ^ v4417)
   t18 = (v4435 ^ v4433)
   t19 = (v4437 * v4433)
   t20 = (v4448 >> 0x3c)
   t21 = (v4457 >> 0x20)
   t22 = (v4459 >> (zext<64>(extract<7:0>(v4450)) & 0x3f))
   t23 = (v4466 ^ v4444)
   t24 = (v4473 * v4433)
   t25 = (v4480 ^ v4402)
   t26 = (v4491 ^ v4484)
   t27 = (v4502 ^ v4500)
   t28 = (v4504 * v4500)
   t29 = (v4515 >> 0x3c)
   t30 = (v4524 >> 0x20)
   t31 = (v4526 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t32 = (v4493 | v4426)
   t33 = (v4533 ^ v4511)
   t34 = (v4547 * v4500)
   t35 = (v4554 ^ v4402)
   t36 = (v4565 ^ v4558)
   t37 = (v4567 | v4540)
   t38 = concat(0x0, ((v4643 == 1) ? 0x1 : 0x0))
   t39 = (v4315 ^ v4649)
   t40 = (v4651 * v4649)
   t41 = (v4662 >> 0x3c)
   t42 = (v4671 >> 0x20)
   t43 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t44 = (v4680 ^ v4658)
   t45 = (v4705 * v4649)
   t46 = (v4712 ^ v4402)
   t47 = (v4742 - v4734)
   t48 = (v4752 + v4744)
   t49 = (v4770 ^ v4766)
   t50 = (v4772 * v4766)
   t51 = (v4783 >> 0x3c)
   t52 = (v4792 >> 0x20)
   t53 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t54 = (v4801 ^ v4779)
   t55 = (v4826 * v4766)
   t56 = (v4839 ^ v4837)
   t57 = (v4841 * v4837)
   t58 = (v4852 >> 0x3c)
   t59 = (v4861 >> 0x20)
   t60 = (v4863 >> (zext<64>(extract<7:0>(v4854)) & 0x3f))
   t61 = (v4870 ^ v4848)
   t62 = (v4877 * v4837)
   t63 = (v4833 ^ v4884)
   t64 = (v4897 ^ v4895)
   t65 = (v4899 * v4895)
   t66 = (v4910 >> 0x3c)
   t67 = (v4919 >> 0x20)
   t68 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
   t69 = (v4935 ^ v4888)
   t70 = (v4928 ^ v4906)
   t71 = (v4944 * v4895)
   t72 = (v4951 ^ v4884)
   t73 = (v4962 ^ v4955)
   t74 = (v4964 | v4937)
   t75 = concat(0x0, ((v5004 == 1) ? 0x1 : 0x0))
   t76 = (v5010 ^ v5008)
   t77 = (v5012 * v5008)
   t78 = (v5023 >> 0x3c)
   t79 = (v5032 >> 0x20)
   t80 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t81 = (v5041 ^ v5019)
   t82 = (v5070 * v5008)
   t83 = (v5077 ^ v4884)
   t84 = concat(0x0, ((v5103 == 1) ? 0x1 : 0x0))
   t85 = (v5111 ^ v5109)
   t86 = (v5113 * v5109)
   t87 = (v5124 >> 0x3c)
   t88 = (v5133 >> 0x20)
   t89 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
   t90 = (v5142 ^ v5120)
   t91 = (v5158 * v5109)
   t92 = (v5165 ^ v4884)
   t93 = (v5187 - v4734)
   t94 = (v5213 + v5205)
   t95 = (v5405 + v5334)
   t96 = (v5640 - v5633)
   t97 = (v5650 + v5642)
   t98 = (v5883 * v5679)
   t99 = (v5929 + v5921)
  t100 = (v6133 * v6135)
  t101 = (v6168 - v6166)
  t102 = (v6170 - v3108)
  t103 = (v6186 + v6178)
  t104 = (v6202 + v6196)
  t105 = (v6331 + v3016)
  t106 = (v6442 + v4716)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2805)
  t192 = extract<55:48>(v2805)
  t193 = extract<47:40>(v2805)
  t194 = extract<39:32>(v2805)
  t195 = extract<31:24>(v2805)
  t196 = extract<23:16>(v2805)
  t197 = extract<15:8>(v2805)
  t198 = extract<63:56>(v2818)
  t199 = extract<55:48>(v2818)
  t200 = extract<47:40>(v2818)
  t201 = extract<39:32>(v2818)
  t202 = extract<31:24>(v2818)
  t203 = extract<23:16>(v2818)
  t204 = extract<15:8>(v2818)
  t205 = extract<63:56>(v2831)
  t206 = extract<55:48>(v2831)
  t207 = extract<47:40>(v2831)
  t208 = extract<39:32>(v2831)
  t209 = extract<31:24>(v2831)
  t210 = extract<23:16>(v2831)
  t211 = extract<15:8>(v2831)
  t212 = extract<31:0>(v2058)
  t213 = extract<63:56>(v2951)
  t214 = extract<55:48>(v2951)
  t215 = extract<47:40>(v2951)
  t216 = extract<39:32>(v2951)
  t217 = extract<31:24>(v2951)
  t218 = extract<23:16>(v2951)
  t219 = extract<15:8>(v2951)
  t220 = extract<63:56>(v2977)
  t221 = extract<55:48>(v2977)
  t222 = extract<47:40>(v2977)
  t223 = extract<39:32>(v2977)
  t224 = extract<31:24>(v2977)
  t225 = extract<23:16>(v2977)
  t226 = extract<15:8>(v2977)
  t227 = extract<63:56>(v3016)
  t228 = extract<55:48>(v3016)
  t229 = extract<47:40>(v3016)
  t230 = extract<39:32>(v3016)
  t231 = extract<31:24>(v3016)
  t232 = extract<23:16>(v3016)
  t233 = extract<15:8>(v3016)
  t234 = extract<63:56>(v3029)
  t235 = extract<55:48>(v3029)
  t236 = extract<47:40>(v3029)
  t237 = extract<39:32>(v3029)
  t238 = extract<31:24>(v3029)
  t239 = extract<23:16>(v3029)
  t240 = extract<15:8>(v3029)
  t241 = extract<63:56>(v4716)
  t242 = extract<55:48>(v4716)
  t243 = extract<47:40>(v4716)
  t244 = extract<39:32>(v4716)
  t245 = extract<31:24>(v4716)
  t246 = extract<23:16>(v4716)
  t247 = extract<15:8>(v4716)
  t248 = (v5081 - v5088)
  t249 = extract<63:56>(v5169)
  t250 = extract<55:48>(v5169)
  t251 = extract<47:40>(v5169)
  t252 = extract<39:32>(v5169)
  t253 = extract<31:24>(v5169)
  t254 = extract<23:16>(v5169)
  t255 = extract<15:8>(v5169)
  t256 = extract<63:56>(v5931)
  t257 = extract<55:48>(v5931)
  t258 = extract<47:40>(v5931)
  t259 = extract<39:32>(v5931)
  t260 = extract<31:24>(v5931)
  t261 = extract<23:16>(v5931)
  t262 = extract<15:8>(v5931)
  t263 = extract<63:56>(v6145)
  t264 = extract<55:48>(v6145)
  t265 = extract<47:40>(v6145)
  t266 = extract<39:32>(v6145)
  t267 = extract<31:24>(v6145)
  t268 = extract<23:16>(v6145)
  t269 = extract<15:8>(v6145)
  t270 = extract<63:56>(v6210)
  t271 = extract<55:48>(v6210)
  t272 = extract<47:40>(v6210)
  t273 = extract<39:32>(v6210)
  t274 = extract<31:24>(v6210)
  t275 = extract<23:16>(v6210)
  t276 = extract<15:8>(v6210)
  t277 = extract<63:56>(v6629)
  t278 = extract<55:48>(v6629)
  t279 = extract<47:40>(v6629)
  t280 = extract<39:32>(v6629)
  t281 = extract<31:24>(v6629)
  t282 = extract<23:16>(v6629)
  t283 = extract<15:8>(v6629)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b17a11: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14253e9f8: mov rbp, rsp
    rbp = v2770;

    // 0x14253ea02: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14253ea0a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14253ea13: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14253ea1c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14253ea28: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14253ea30: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14253ea62: mov rax, r13
    rax = v2844;

    // 0x14253ea8d: mov ecx, dword ptr [r12 + 0x88]
    rcx = t1;

    // 0x14253ea95: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14253eaa4: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14253eab3: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14253eac2: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14253eaec: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14253eafb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14253eb92: mov rcx, rsi
    rcx = v3179;

    // 0x14253ec0b: mov rsi, r9
    rsi = v2881;

    // 0x14253ec35: sub rsi, rdi
    rsi = v3375;

    // 0x14253ec48: add rcx, rdi
    rcx = v3401;

    // 0x14253ec4f: add rcx, r8
    rcx = v3409;

    // 0x14253ec91: mov rsi, r10
    rsi = v2846;

    // 0x14253ecd0: mov rcx, r13
    rcx = v2844;

    // 0x14253ed0f: mov r8, rsi
    r8 = v3610;

    // 0x14253ed12: xor r8, r12
    r8 = v3623;

    // 0x14253ed19: mov rcx, r8
    rcx = v3634;

    // 0x14253ed20: mov r14, r8
    r14 = v3634;

    // 0x14253ed37: mov r8, rsi
    r8 = v3610;

    // 0x14253ed3a: xor r8, rdi
    r8 = v3670;

    // 0x14253ed41: mov rcx, r8
    rcx = v3681;

    // 0x14253ed48: mov rdx, r8
    rdx = v3681;

    // 0x14253ed6c: mov rax, qword ptr [rbp - 0x30]
    rax = v2904;

    // 0x14253ed73: mov r13, qword ptr [rbp - 0x10]
    r13 = v3530;

    // 0x14253ed7b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3480;

    // 0x14253ed8e: mov rbx, rcx
    rbx = v3777;

    // 0x14253edbb: mov r8, rsi
    r8 = v3610;

    // 0x14253edbe: xor r8, rdi
    r8 = v3833;

    // 0x14253edc5: mov rcx, r8
    rcx = v3844;

    // 0x14253edcc: mov r14, r8
    r14 = v3844;

    // 0x14253edd6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3431;

    // 0x14253ee08: or rcx, r12
    rcx = v3813;

    // 0x14253ee19: mov r10, rsi
    r10 = v3610;

    // 0x14253ee1c: xor r10, r8
    r10 = v3960;

    // 0x14253ee23: mov rcx, r10
    rcx = v3971;

    // 0x14253ee2a: mov r11, r10
    r11 = v3971;

    // 0x14253ee65: mov rdi, rcx
    rdi = v4063;

    // 0x14253ee76: mov r8, qword ptr [rbp - 0x20]
    r8 = v3480;

    // 0x14253ee81: imul r15, rdi
    r15 = v3602;

    // 0x14253ee99: mov r11, qword ptr [rbp - 0x38]
    r11 = v3310;

    // 0x14253eea1: add rdi, r9
    rdi = v4116;

    // 0x14253eea8: sub rcx, r9
    rcx = v4126;

    // 0x14253eeb8: mov rbx, rax
    rbx = v4169;

    // 0x14253eef9: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2879;

    // 0x14253ef04: add r13, r8
    r13 = v4225;

    // 0x14253ef11: xor rsi, rdi
    rsi = v4247;

    // 0x14253ef18: mov rcx, rsi
    rcx = v4256;

    // 0x14253ef1f: mov r8, rsi
    r8 = v4256;

    // 0x14253ef4a: mov r12, qword ptr [rbp - 0x28]
    r12 = v2805;

    // 0x14253ef4e: mov r8, r12
    r8 = v4315;

    // 0x14253ef51: xor r8, rax
    r8 = t2;

    // 0x14253ef54: imul r8, rax
    r8 = t3;

    // 0x14253ef58: mov rcx, r8
    rcx = v4326;

    // 0x14253ef5b: shr rcx, 0x3c
    rcx = t4;

    // 0x14253ef5f: mov rdi, r8
    rdi = v4326;

    // 0x14253ef62: shr rdi, 0x20
    rdi = t5;

    // 0x14253ef66: shr rdi, cl
    rdi = t6;

    // 0x14253ef73: mov r9, r12
    r9 = v4315;

    // 0x14253ef76: xor r9, rsi
    r9 = t7;

    // 0x14253ef79: imul r9, rsi
    r9 = t8;

    // 0x14253ef7d: mov rcx, r9
    rcx = v4366;

    // 0x14253ef80: shr rcx, 0x3c
    rcx = t9;

    // 0x14253ef84: mov r10, r9
    r10 = v4366;

    // 0x14253ef87: shr r10, 0x20
    r10 = t10;

    // 0x14253ef8b: shr r10, cl
    r10 = t11;

    // 0x14253ef8e: xor rdi, r8
    rdi = t12;

    // 0x14253ef91: imul rdi, rax
    rdi = t13;

    // 0x14253ef95: xor r10, r9
    r10 = t14;

    // 0x14253ef98: imul r10, rsi
    r10 = t15;

    // 0x14253ef9c: xor r10, rdi
    r10 = t16;

    // 0x14253efa9: xor rax, r10
    rax = t17;

    // 0x14253efb6: mov r8, r12
    r8 = v4315;

    // 0x14253efb9: xor r8, rsi
    r8 = t18;

    // 0x14253efbc: imul r8, rsi
    r8 = t19;

    // 0x14253efc0: mov rcx, r8
    rcx = v4444;

    // 0x14253efc3: shr rcx, 0x3c
    rcx = t20;

    // 0x14253efc7: mov r9, r8
    r9 = v4444;

    // 0x14253efca: shr r9, 0x20
    r9 = t21;

    // 0x14253efce: shr r9, cl
    r9 = t22;

    // 0x14253efd1: xor r9, r8
    r9 = t23;

    // 0x14253efd4: imul r9, rsi
    r9 = t24;

    // 0x14253efd8: xor r9, rdi
    r9 = t25;

    // 0x14253efe5: xor r8, r9
    r8 = t26;

    // 0x14253eff2: mov r9, r12
    r9 = v4315;

    // 0x14253eff5: xor r9, rsi
    r9 = t27;

    // 0x14253eff8: imul r9, rsi
    r9 = t28;

    // 0x14253effc: mov rcx, r9
    rcx = v4511;

    // 0x14253efff: shr rcx, 0x3c
    rcx = t29;

    // 0x14253f003: mov r10, r9
    r10 = v4511;

    // 0x14253f006: shr r10, 0x20
    r10 = t30;

    // 0x14253f00a: shr r10, cl
    r10 = t31;

    // 0x14253f00d: or r8, rax
    r8 = t32;

    // 0x14253f010: xor r10, r9
    r10 = t33;

    // 0x14253f013: imul r10, rsi
    r10 = t34;

    // 0x14253f017: xor r10, rdi
    r10 = t35;

    // 0x14253f024: xor rcx, r10
    rcx = t36;

    // 0x14253f02f: mov rdx, r14
    rdx = v4233;

    // 0x14253f032: imul r15, qword ptr [rbp - 0x10]
    r15 = v4305;

    // 0x14253f037: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3480;

    // 0x14253f057: or rcx, r8
    rcx = t37;

    // 0x14253f05a: sete sil
    rsi = t38;

    // 0x14253f05e: mov r9, rsi
    r9 = v4645;

    // 0x14253f06b: xor r12, rsi
    r12 = t39;

    // 0x14253f06e: imul r12, rsi
    r12 = t40;

    // 0x14253f072: mov rcx, r12
    rcx = v4658;

    // 0x14253f075: shr rcx, 0x3c
    rcx = t41;

    // 0x14253f079: mov r10, r12
    r10 = v4658;

    // 0x14253f07c: shr r10, 0x20
    r10 = t42;

    // 0x14253f080: shr r10, cl
    r10 = t43;

    // 0x14253f08a: xor r10, r12
    r10 = t44;

    // 0x14253f08d: imul r10, rsi
    r10 = t45;

    // 0x14253f091: xor r10, rdi
    r10 = t46;

    // 0x14253f09b: add rax, r15
    rax = v4591;

    // 0x14253f09e: mov rcx, r10
    rcx = v4716;

    // 0x14253f0a1: sub rcx, rax
    rcx = t47;

    // 0x14253f0ae: add r10, rcx
    r10 = t48;

    // 0x14253f0bf: mov r15, qword ptr [rbp - 0x68]
    r15 = v2977;

    // 0x14253f0c3: mov r8, r15
    r8 = v4768;

    // 0x14253f0c6: xor r8, rsi
    r8 = t49;

    // 0x14253f0c9: imul r8, rsi
    r8 = t50;

    // 0x14253f0cd: mov rcx, r8
    rcx = v4779;

    // 0x14253f0d0: shr rcx, 0x3c
    rcx = t51;

    // 0x14253f0d4: mov rdi, r8
    rdi = v4779;

    // 0x14253f0d7: shr rdi, 0x20
    rdi = t52;

    // 0x14253f0db: shr rdi, cl
    rdi = t53;

    // 0x14253f0eb: sub r9, r10
    r9 = v4810;

    // 0x14253f0ee: xor rdi, r8
    rdi = t54;

    // 0x14253f0f1: imul rdi, rsi
    rdi = t55;

    // 0x14253f0ff: mov r8, r15
    r8 = v4768;

    // 0x14253f102: xor r8, rsi
    r8 = t56;

    // 0x14253f105: imul r8, rsi
    r8 = t57;

    // 0x14253f109: mov rcx, r8
    rcx = v4848;

    // 0x14253f10c: shr rcx, 0x3c
    rcx = t58;

    // 0x14253f110: mov r11, r8
    r11 = v4848;

    // 0x14253f113: shr r11, 0x20
    r11 = t59;

    // 0x14253f117: shr r11, cl
    r11 = t60;

    // 0x14253f11a: xor r11, r8
    r11 = t61;

    // 0x14253f11d: imul r11, rsi
    r11 = t62;

    // 0x14253f121: xor rdi, r11
    rdi = t63;

    // 0x14253f12e: mov r8, r15
    r8 = v4768;

    // 0x14253f131: xor r8, rsi
    r8 = t64;

    // 0x14253f134: imul r8, rsi
    r8 = t65;

    // 0x14253f138: mov rcx, r8
    rcx = v4906;

    // 0x14253f13b: shr rcx, 0x3c
    rcx = t66;

    // 0x14253f13f: mov r14, r8
    r14 = v4906;

    // 0x14253f142: shr r14, 0x20
    r14 = t67;

    // 0x14253f146: shr r14, cl
    r14 = t68;

    // 0x14253f153: xor rcx, rdi
    rcx = t69;

    // 0x14253f156: xor r14, r8
    r14 = t70;

    // 0x14253f159: imul r14, rsi
    r14 = t71;

    // 0x14253f15d: xor r14, r11
    r14 = t72;

    // 0x14253f16a: xor rsi, r14
    rsi = t73;

    // 0x14253f16f: mov r12, rbx
    r12 = v4595;

    // 0x14253f184: or rsi, rcx
    rsi = t74;

    // 0x14253f187: sete dil
    rdi = t75;

    // 0x14253f195: mov r8, r15
    r8 = v4768;

    // 0x14253f198: xor r8, rsi
    r8 = t76;

    // 0x14253f19b: imul r8, rsi
    r8 = t77;

    // 0x14253f19f: mov rcx, r8
    rcx = v5019;

    // 0x14253f1a2: shr rcx, 0x3c
    rcx = t78;

    // 0x14253f1a6: mov r14, r8
    r14 = v5019;

    // 0x14253f1a9: shr r14, 0x20
    r14 = t79;

    // 0x14253f1ad: shr r14, cl
    r14 = t80;

    // 0x14253f1b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4140;

    // 0x14253f1b4: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4574;

    // 0x14253f1bf: xor r14, r8
    r14 = t81;

    // 0x14253f1c2: imul r14, rsi
    r14 = t82;

    // 0x14253f1c6: xor r14, r11
    r14 = t83;

    // 0x14253f1d8: sete dl
    rdx = t84;

    // 0x14253f1db: mov r8, rdx
    r8 = v5105;

    // 0x14253f1e8: mov rsi, r15
    rsi = v4768;

    // 0x14253f1eb: xor rsi, rdx
    rsi = t85;

    // 0x14253f1ee: imul rsi, rdx
    rsi = t86;

    // 0x14253f1f2: mov rcx, rsi
    rcx = v5120;

    // 0x14253f1f5: shr rcx, 0x3c
    rcx = t87;

    // 0x14253f1f9: mov rbx, rsi
    rbx = v5120;

    // 0x14253f1fc: shr rbx, 0x20
    rbx = t88;

    // 0x14253f200: shr rbx, cl
    rbx = t89;

    // 0x14253f20a: xor rbx, rsi
    rbx = t90;

    // 0x14253f20d: imul rbx, rdx
    rbx = t91;

    // 0x14253f211: xor rbx, r11
    rbx = t92;

    // 0x14253f218: mov rcx, rbx
    rcx = v5169;

    // 0x14253f21b: sub rcx, rax
    rcx = t93;

    // 0x14253f21e: sub rcx, r10
    rcx = v5189;

    // 0x14253f221: sub rcx, r9
    rcx = v5197;

    // 0x14253f22e: add rdx, rcx
    rdx = t94;

    // 0x14253f231: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x14253f238: add rax, r10
    rax = v5225;

    // 0x14253f23b: add rax, r9
    rax = v5233;

    // 0x14253f24f: mov r9, r8
    r9 = v5151;

    // 0x14253f252: add rsi, rdx
    rsi = v5251;

    // 0x14253f255: mov rdi, rsi
    rdi = v5265;

    // 0x14253f25c: mov rax, qword ptr [rbp - 0x58]
    rax = v4046;

    // 0x14253f260: or rax, qword ptr [rbp - 0x60]
    rax = v3931;

    // 0x14253f264: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3820;

    // 0x14253f268: or rsi, rax
    rsi = v5288;

    // 0x14253f29d: mov rbx, r8
    rbx = v5344;

    // 0x14253f2c1: mov r8, rdx
    r8 = v5334;

    // 0x14253f2c8: mov r14, qword ptr [rbp - 0x28]
    r14 = v2805;

    // 0x14253f2cc: add r14, rdx
    r14 = t95;

    // 0x14253f2cf: mov rax, qword ptr [rbp - 0x38]
    rax = v4687;

    // 0x14253f2d3: or rax, qword ptr [rbp - 0x40]
    rax = v4599;

    // 0x14253f2e1: mov r10, qword ptr [rbp - 0x10]
    r10 = v4063;

    // 0x14253f2e5: imul rdx, r10
    rdx = v5424;

    // 0x14253f2f7: imul r11, r10
    r11 = v5443;

    // 0x14253f2fb: or r10, rax
    r10 = v5426;

    // 0x14253f31b: mov rdx, rax
    rdx = v5417;

    // 0x14253f31e: or rdx, rsi
    rdx = v5297;

    // 0x14253f321: mov rax, rdx
    rax = v5498;

    // 0x14253f331: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3179;

    // 0x14253f33b: sub rsi, rax
    rsi = v5537;

    // 0x14253f33e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4982;

    // 0x14253f349: mov rcx, r14
    rcx = v5407;

    // 0x14253f34c: sub rcx, rax
    rcx = v5559;

    // 0x14253f34f: sub rcx, rsi
    rcx = v5561;

    // 0x14253f352: add rax, rbx
    rax = v5352;

    // 0x14253f355: add rax, rsi
    rax = v5577;

    // 0x14253f358: mov rbx, r9
    rbx = v5263;

    // 0x14253f35f: add rax, rcx
    rax = v5585;

    // 0x14253f362: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x14253f37a: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x14253f37e: sub rax, rcx
    rax = t96;

    // 0x14253f38b: add rdi, rax
    rdi = t97;

    // 0x14253f3a8: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3029;

    // 0x14253f3af: lea r9, [rax + r12]
    r9 = v5679;

    // 0x14253f3bb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3214;

    // 0x14253f3c5: sub rsi, rdx
    rsi = v5693;

    // 0x14253f3d5: sub rdi, rdx
    rdi = v5652;

    // 0x14253f3d8: add rdx, rcx
    rdx = v5633;

    // 0x14253f3df: sub rdi, r8
    rdi = v5719;

    // 0x14253f3e2: add rdx, r8
    rdx = v5727;

    // 0x14253f3f6: mov rdx, rbx
    rdx = v5593;

    // 0x14253f3f9: add rcx, rdi
    rcx = v5757;

    // 0x14253f40e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2964;

    // 0x14253f419: add rdi, qword ptr [rbp - 0xc8]
    rdi = v3777;

    // 0x14253f436: add rdi, r10
    rdi = v5800;

    // 0x14253f447: add rsi, r10
    rsi = v5818;

    // 0x14253f44a: add r13, r9
    r13 = v5662;

    // 0x14253f451: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3058;

    // 0x14253f472: imul r8, r12
    r8 = t98;

    // 0x14253f476: add r8, rax
    r8 = v5885;

    // 0x14253f479: mov rcx, r15
    rcx = v5553;

    // 0x14253f480: sub r8, r13
    r8 = v5889;

    // 0x14253f483: sub r8, r9
    r8 = v5903;

    // 0x14253f486: mov rax, qword ptr [rbp - 0x68]
    rax = v5169;

    // 0x14253f48a: sub rax, qword ptr [rbp - 0x28]
    rax = v5919;

    // 0x14253f498: add r9, rax
    r9 = t99;

    // 0x14253f49f: sub r11, qword ptr [rbp - 0x10]
    r11 = v5445;

    // 0x14253f4b4: sub r11, r15
    r11 = v5950;

    // 0x14253f4c4: mov r14, rax
    r14 = v5982;

    // 0x14253f4c7: mov rax, qword ptr [rbp - 0x20]
    rax = v3480;

    // 0x14253f4d6: mov r12, rdx
    r12 = v5769;

    // 0x14253f4d9: or rax, rdx
    rax = v6005;

    // 0x14253f4e0: sub rsi, rdi
    rsi = v5836;

    // 0x14253f4e7: mov r11, qword ptr [rbp - 0x40]
    r11 = v4599;

    // 0x14253f4eb: or r11, rcx
    r11 = v5897;

    // 0x14253f4ee: mov r9, rcx
    r9 = v5897;

    // 0x14253f4f1: or r11, qword ptr [rbp - 0x38]
    r11 = v4687;

    // 0x14253f4f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v5297;

    // 0x14253f4f9: or r10, rdx
    r10 = v5769;

    // 0x14253f4fc: or r10, r11
    r10 = v6048;

    // 0x14253f4ff: or r11, rdx
    r11 = v5769;

    // 0x14253f51c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5931;

    // 0x14253f530: mov rcx, r12
    rcx = v6012;

    // 0x14253f533: or rcx, r9
    rcx = v6046;

    // 0x14253f540: mov r9, qword ptr [rbp - 0x110]
    r9 = v2831;

    // 0x14253f547: imul r12, r9
    r12 = t100;

    // 0x14253f54f: add r12, r9
    r12 = v6135;

    // 0x14253f552: mov r9, qword ptr [rbp - 0x80]
    r9 = v2673;

    // 0x14253f55a: mov r12, qword ptr [rbp - 0x90]
    r12 = v2844;

    // 0x14253f561: mov r14, qword ptr [rbp - 0x100]
    r14 = v2951;

    // 0x14253f568: sub r14, r12
    r14 = t101;

    // 0x14253f56b: sub r14, qword ptr [rbp - 0xf0]
    r14 = t102;

    // 0x14253f57c: add rcx, r14
    rcx = t103;

    // 0x14253f57f: imul rax, rcx
    rax = v6188;

    // 0x14253f583: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3128;

    // 0x14253f58d: add rcx, rax
    rcx = t104;

    // 0x14253f5ac: add rbx, rax
    rbx = v6238;

    // 0x14253f5af: add rbx, rdi
    rbx = v6021;

    // 0x14253f5b2: add rsi, rbx
    rsi = v6250;

    // 0x14253f5bc: mov rax, qword ptr [rbp - 0x108]
    rax = v2990;

    // 0x14253f5c3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3431;

    // 0x14253f5ca: sub rax, rcx
    rax = v6277;

    // 0x14253f5d1: add r11, rcx
    r11 = v6279;

    // 0x14253f5db: add rdx, qword ptr [rbp - 0xa0]
    rdx = v3003;

    // 0x14253f5e9: mov rax, qword ptr [rbp - 0x58]
    rax = v5334;

    // 0x14253f5ed: add rax, qword ptr [rbp - 0xe8]
    rax = t105;

    // 0x14253f5f8: add r10, qword ptr [rbp - 0x48]
    r10 = v5344;

    // 0x14253f603: add r13, qword ptr [rbp - 0x70]
    r13 = v5844;

    // 0x14253f614: add rax, r8
    rax = v6088;

    // 0x14253f61e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x14253f622: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5456;

    // 0x14253f626: add rdx, rcx
    rdx = v6401;

    // 0x14253f636: add rax, qword ptr [rbp - 0x18]
    rax = v6415;

    // 0x14253f64b: add rax, qword ptr [rbp - 0xc0]
    rax = t106;

    // 0x14253f657: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2938;

    // 0x14253f661: mov rdx, rcx
    rdx = v6458;

    // 0x14253f671: add rcx, rax
    rcx = v6470;

    // 0x14253f67b: mov rax, qword ptr [rbp - 0x60]
    rax = v5428;

    // 0x14253f682: add rax, qword ptr [rbp - 0x10]
    rax = v6499;

    // 0x14253f686: add rax, r15
    rax = v6507;

    // 0x14253f689: add rax, qword ptr [rbp - 0x20]
    rax = v6515;

    // 0x14253f68d: mov rcx, rax
    rcx = v6523;

    // 0x14253f6a1: mov r12, r9
    r12 = v6153;

    // 0x14253f6ab: pop rbp
    rbp = v2057;

    // 0x1403e3383: mov rsp, r12
    rsp = v6551;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5599;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5771;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6145;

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
    r9 = v6210;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6258;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6293;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6312;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6345;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6382;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v6579;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0x908;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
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
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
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
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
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
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140443806: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b17a22: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b17a33: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14253e9f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14253ea06: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x3e;
    *(uint8_t*)0x7fff001fedbe = 0x6f;
    *(uint8_t*)0x7fff001fedbd = 0x88;
    *(uint8_t*)0x7fff001fedbc = 0xbd;
    *(uint8_t*)0x7fff001fedbb = 0x98;
    *(uint8_t*)0x7fff001fedba = 0xf5;
    *(uint8_t*)0x7fff001fedb9 = 0x6e;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14253ea0f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t191;
    *(uint8_t*)0x7fff001fee0e = t192;
    *(uint8_t*)0x7fff001fee0d = t193;
    *(uint8_t*)0x7fff001fee0c = t194;
    *(uint8_t*)0x7fff001fee0b = t195;
    *(uint8_t*)0x7fff001fee0a = t196;
    *(uint8_t*)0x7fff001fee09 = t197;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x14253ea18: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t198;
    *(uint8_t*)0x7fff001fedc6 = t199;
    *(uint8_t*)0x7fff001fedc5 = t200;
    *(uint8_t*)0x7fff001fedc4 = t201;
    *(uint8_t*)0x7fff001fedc3 = t202;
    *(uint8_t*)0x7fff001fedc2 = t203;
    *(uint8_t*)0x7fff001fedc1 = t204;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x14253ea21: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t205;
    *(uint8_t*)0x7fff001fed26 = t206;
    *(uint8_t*)0x7fff001fed25 = t207;
    *(uint8_t*)0x7fff001fed24 = t208;
    *(uint8_t*)0x7fff001fed23 = t209;
    *(uint8_t*)0x7fff001fed22 = t210;
    *(uint8_t*)0x7fff001fed21 = t211;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x14253ea42: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6801aecc715c9f9b;

    // 0x14253ea45: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14253ea55: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6801aecc715c9f9c;

    // 0x14253ea82: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x14253ea8d: mov ecx, dword ptr [r12 + 0x88]
    *(bytes<0>*)<sym> = t212;

    // 0x14253ea9d: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2938;

    // 0x14253eaac: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t213;
    *(uint8_t*)0x7fff001fed36 = t214;
    *(uint8_t*)0x7fff001fed35 = t215;
    *(uint8_t*)0x7fff001fed34 = t216;
    *(uint8_t*)0x7fff001fed33 = t217;
    *(uint8_t*)0x7fff001fed32 = t218;
    *(uint8_t*)0x7fff001fed31 = t219;
    *(uint64_t*)0x7fff001fed30 = v2951;

    // 0x14253eabb: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2964;

    // 0x14253eaca: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t220;
    *(uint8_t*)0x7fff001fedce = t221;
    *(uint8_t*)0x7fff001fedcd = t222;
    *(uint8_t*)0x7fff001fedcc = t223;
    *(uint8_t*)0x7fff001fedcb = t224;
    *(uint8_t*)0x7fff001fedca = t225;
    *(uint8_t*)0x7fff001fedc9 = t226;
    *(uint64_t*)0x7fff001fedc8 = v2977;

    // 0x14253ead6: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2990;

    // 0x14253eae5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3003;

    // 0x14253eaf4: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t227;
    *(uint8_t*)0x7fff001fed4e = t228;
    *(uint8_t*)0x7fff001fed4d = t229;
    *(uint8_t*)0x7fff001fed4c = t230;
    *(uint8_t*)0x7fff001fed4b = t231;
    *(uint8_t*)0x7fff001fed4a = t232;
    *(uint8_t*)0x7fff001fed49 = t233;
    *(uint64_t*)0x7fff001fed48 = v3016;

    // 0x14253eb03: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t234;
    *(uint8_t*)0x7fff001fed5e = t235;
    *(uint8_t*)0x7fff001fed5d = t236;
    *(uint8_t*)0x7fff001fed5c = t237;
    *(uint8_t*)0x7fff001fed5b = t238;
    *(uint8_t*)0x7fff001fed5a = t239;
    *(uint8_t*)0x7fff001fed59 = t240;
    *(uint64_t*)0x7fff001fed58 = v3029;

    // 0x14253eb0a: mov dword ptr [rsi + r9], ecx
    *(uint8_t*)0x7fff001fed13 = t132;
    *(uint8_t*)0x7fff001fed12 = t133;
    *(uint8_t*)0x7fff001fed11 = t134;
    *(uint32_t*)0x7fff001fed10 = v2935;

    // 0x14253eb1e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xca;
    *(uint8_t*)0x7fff001fed56 = 0xb3;
    *(uint8_t*)0x7fff001fed55 = 0xc9;
    *(uint8_t*)0x7fff001fed54 = 0x9c;
    *(uint8_t*)0x7fff001fed53 = 0x6a;
    *(uint8_t*)0x7fff001fed52 = 0xe4;
    *(uint8_t*)0x7fff001fed51 = 0xa2;
    *(uint64_t*)0x7fff001fed50 = v3058;

    // 0x14253eb39: mov dword ptr [rdi + r9], ecx
    *(uint8_t*)0x7fff001fed13 = t132;
    *(uint8_t*)0x7fff001fed12 = t133;
    *(uint8_t*)0x7fff001fed11 = t134;
    *(uint32_t*)0x7fff001fed10 = v2935;

    // 0x14253eb4a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x11;
    *(uint8_t*)0x7fff001fed46 = 0x35;
    *(uint8_t*)0x7fff001fed45 = 0x70;
    *(uint8_t*)0x7fff001fed44 = 0xe0;
    *(uint8_t*)0x7fff001fed43 = 0x2c;
    *(uint8_t*)0x7fff001fed42 = 0xdc;
    *(uint8_t*)0x7fff001fed41 = 0x25;
    *(uint64_t*)0x7fff001fed40 = v3108;

    // 0x14253eb5e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x34;
    *(uint8_t*)0x7fff001fed3e = 0x1e;
    *(uint8_t*)0x7fff001fed3d = 0x65;
    *(uint8_t*)0x7fff001fed3c = 0x96;
    *(uint8_t*)0x7fff001fed3b = 0x60;
    *(uint8_t*)0x7fff001fed3a = 0x68;
    *(uint8_t*)0x7fff001fed39 = 0xa3;
    *(uint64_t*)0x7fff001fed38 = v3128;

    // 0x14253eb6d: mov dword ptr [rsi + r9], ecx
    *(uint8_t*)0x7fff001fed13 = t132;
    *(uint8_t*)0x7fff001fed12 = t133;
    *(uint8_t*)0x7fff001fed11 = t134;
    *(uint32_t*)0x7fff001fed10 = v2935;

    // 0x14253eb8e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3179;

    // 0x14253eba9: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xa8;
    *(uint8_t*)0x7fff001fed66 = 0x5d;
    *(uint8_t*)0x7fff001fed65 = 0xe8;
    *(uint8_t*)0x7fff001fed64 = 0xbb;
    *(uint8_t*)0x7fff001fed63 = 0x60;
    *(uint8_t*)0x7fff001fed62 = 0xf2;
    *(uint8_t*)0x7fff001fed61 = 0x41;
    *(uint64_t*)0x7fff001fed60 = v3214;

    // 0x14253ebbd: mov qword ptr [rcx + r9], rsi
    *(uint64_t*)0x7fff001fed10 = v3234;

    // 0x14253ebfc: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x91a2bab08f68c6a2;

    // 0x14253ec03: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3310;

    // 0x14253ec07: mov qword ptr [rsi + r9], r8
    *(uint8_t*)0x7fff001fed17 = t227;
    *(uint8_t*)0x7fff001fed16 = t228;
    *(uint8_t*)0x7fff001fed15 = t229;
    *(uint8_t*)0x7fff001fed14 = t230;
    *(uint8_t*)0x7fff001fed13 = t231;
    *(uint8_t*)0x7fff001fed12 = t232;
    *(uint8_t*)0x7fff001fed11 = t233;
    *(uint64_t*)0x7fff001fed10 = v3016;

    // 0x14253ec60: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3431;

    // 0x14253ecb1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3480;

    // 0x14253ecc5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3530;

    // 0x14253ecd3: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x14253ecdd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3564;

    // 0x14253ed01: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14253ed5d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2879;

    // 0x14253ed91: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v3777;

    // 0x14253edad: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3820;

    // 0x14253eddd: mov qword ptr [r11 + r9], rcx
    *(uint64_t*)0x7fff001fed10 = v3873;

    // 0x14253ede1: mov qword ptr [r10 + r9], rax
    *(uint64_t*)0x7fff001fed10 = v3746;

    // 0x14253ee02: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3931;

    // 0x14253ee4b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14253ee4e: mov qword ptr [r13 + r9], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x20;
    *(uint8_t*)0x7fff001fed12 = 0x8d;
    *(uint8_t*)0x7fff001fed11 = 0x48;
    *(uint64_t*)0x7fff001fed10 = v3784;

    // 0x14253ee57: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4046;

    // 0x14253ee68: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4063;

    // 0x14253eea4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4140;

    // 0x14253f02b: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4574;

    // 0x14253f040: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4599;

    // 0x14253f086: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4687;

    // 0x14253f094: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t241;
    *(uint8_t*)0x7fff001fed76 = t242;
    *(uint8_t*)0x7fff001fed75 = t243;
    *(uint8_t*)0x7fff001fed74 = t244;
    *(uint8_t*)0x7fff001fed73 = t245;
    *(uint8_t*)0x7fff001fed72 = t246;
    *(uint8_t*)0x7fff001fed71 = t247;
    *(uint64_t*)0x7fff001fed70 = v4716;

    // 0x14253f179: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4982;

    // 0x14253f1b8: mov qword ptr [rbx + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v4239;

    // 0x14253f1d5: cmp r14, rcx
    *(bytes<0>*)<sym> = t248;

    // 0x14253f214: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t249;
    *(uint8_t*)0x7fff001fedce = t250;
    *(uint8_t*)0x7fff001fedcd = t251;
    *(uint8_t*)0x7fff001fedcc = t252;
    *(uint8_t*)0x7fff001fedcb = t253;
    *(uint8_t*)0x7fff001fedca = t254;
    *(uint8_t*)0x7fff001fedc9 = t255;
    *(uint64_t*)0x7fff001fedc8 = v5169;

    // 0x14253f258: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x7b;
    *(uint8_t*)0x7fff001fede6 = 0xf7;
    *(uint8_t*)0x7fff001fede5 = 0x47;
    *(uint8_t*)0x7fff001fede4 = 0x72;
    *(uint8_t*)0x7fff001fede3 = 0x3b;
    *(uint8_t*)0x7fff001fede2 = 0x7c;
    *(uint8_t*)0x7fff001fede1 = 0xdc;
    *(uint64_t*)0x7fff001fede0 = v5265;

    // 0x14253f26b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5297;

    // 0x14253f2a0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf1;
    *(uint64_t*)0x7fff001fede8 = v5344;

    // 0x14253f2c4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x80;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0xe;
    *(uint64_t*)0x7fff001fedd8 = v5334;

    // 0x14253f2e9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xf9;
    *(uint8_t*)0x7fff001fedd6 = 0x78;
    *(uint8_t*)0x7fff001fedd5 = 0xf5;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x9b;
    *(uint8_t*)0x7fff001fedd2 = 0xbb;
    *(uint8_t*)0x7fff001fedd1 = 0xe2;
    *(uint64_t*)0x7fff001fedd0 = v5428;

    // 0x14253f302: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5456;

    // 0x14253f317: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5481;

    // 0x14253f366: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = 0x7b;
    *(uint8_t*)0x7fff001fee46 = 0xf7;
    *(uint8_t*)0x7fff001fee45 = 0x47;
    *(uint8_t*)0x7fff001fee44 = 0x72;
    *(uint8_t*)0x7fff001fee43 = 0x3b;
    *(uint8_t*)0x7fff001fee42 = 0x7c;
    *(uint8_t*)0x7fff001fee41 = 0xdc;
    *(uint64_t*)0x7fff001fee40 = v5273;

    // 0x14253f369: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf1;
    *(uint64_t*)0x7fff001fee48 = v5599;

    // 0x14253f3fc: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x9;
    *(uint64_t*)0x7fff001fee70 = v5771;

    // 0x14253f44d: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x98;
    *(uint8_t*)0x7fff001fedc6 = 0xba;
    *(uint8_t*)0x7fff001fedc5 = 0xac;
    *(uint8_t*)0x7fff001fedc4 = 0x2a;
    *(uint8_t*)0x7fff001fedc3 = 0xcb;
    *(uint8_t*)0x7fff001fedc2 = 0x55;
    *(uint8_t*)0x7fff001fedc1 = 0xe5;
    *(uint64_t*)0x7fff001fedc0 = v5844;

    // 0x14253f49b: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t256;
    *(uint8_t*)0x7fff001fee1e = t257;
    *(uint8_t*)0x7fff001fee1d = t258;
    *(uint8_t*)0x7fff001fee1c = t259;
    *(uint8_t*)0x7fff001fee1b = t260;
    *(uint8_t*)0x7fff001fee1a = t261;
    *(uint8_t*)0x7fff001fee19 = t262;
    *(uint64_t*)0x7fff001fee18 = v5931;

    // 0x14253f524: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6094;

    // 0x14253f52c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6109;

    // 0x14253f556: mov qword ptr [r9 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t263;
    *(uint8_t*)0x7fff001fee96 = t264;
    *(uint8_t*)0x7fff001fee95 = t265;
    *(uint8_t*)0x7fff001fee94 = t266;
    *(uint8_t*)0x7fff001fee93 = t267;
    *(uint8_t*)0x7fff001fee92 = t268;
    *(uint8_t*)0x7fff001fee91 = t269;
    *(uint64_t*)0x7fff001fee90 = v6145;

    // 0x14253f590: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v6210;

    // 0x14253f5b5: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6258;

    // 0x14253f5d4: mov qword ptr [r9 + 0x108], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6293;

    // 0x14253f5e2: mov qword ptr [r9 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6312;

    // 0x14253f5fc: mov qword ptr [r9 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf1;
    *(uint64_t*)0x7fff001fef98 = v6345;

    // 0x14253f617: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6382;

    // 0x14253f63a: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6423;

    // 0x14253f674: mov qword ptr [r9 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6478;

    // 0x1403e3386: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1403e338b;

    // 0x1403e3393: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3397;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x8c0;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0x5e0;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf1;
    *(uint64_t*)0x7fff001feff0 = v6631;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v6661;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x9;
    *(uint64_t*)0x7fff001fefd8 = v6585;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6663;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf1;
    *(uint64_t*)0x7fff001fefc8 = v6579;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf1;
    *(uint64_t*)0x7fff001fefc0 = v6657;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t277;
    *(uint8_t*)0x7fff001fef86 = t278;
    *(uint8_t*)0x7fff001fef85 = t279;
    *(uint8_t*)0x7fff001fef84 = t280;
    *(uint8_t*)0x7fff001fef83 = t281;
    *(uint8_t*)0x7fff001fef82 = t282;
    *(uint8_t*)0x7fff001fef81 = t283;
    *(uint64_t*)0x7fff001fef80 = v6629;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
