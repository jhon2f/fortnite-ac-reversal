# Devirtualized pseudocode — chain bdll_1803e221c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e221c` |
| seed | `0x40bffcfcbf67abfe` |
| insns_emulated | `953` |
| expected_insns | `861` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 1119 |
| stmts after lifting | 1964 |
| constant-only writes before fold | 1279 |
| constant-only writes after fold  | 1279 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 613 |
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
    t1 = (v2846 - v2861)
    t2 = (v3211 - v2861)
    t3 = (v3014 - v2861)
    t4 = (v3690 + v3663)
    t5 = (v3705 + v3697)
    t6 = (v5524 - v5526)
    t7 = (v5552 - v5544)
    t8 = (v5752 - v5738)
    t9 = (v5358 - v5738)
   t10 = (v5895 - v5897)
   t11 = (v5915 - v5897)
   t12 = (v5949 + v5917)
   t13 = (v6017 + v5999)
   t14 = (v6041 + v6033)
   t15 = (v6170 - v5913)
   t16 = (v6172 - v6154)
   t17 = (v6188 + v6180)
   t18 = (v6278 - v6315)
   t19 = (v6190 - v6315)
   t20 = (v6315 + v6260)
   t21 = (v6524 + v6319)
   t22 = (v6542 - v6544)
   t23 = (v6566 - v6558)
   t24 = (v6804 + v6812)
   t25 = (v2846 - v5913)
   t26 = (v6892 - v6894)
   t27 = (v6904 + v6896)
   t28 = (v6916 - v6924)
   t29 = (v6938 + v6936)
   t30 = (v6906 - v6924)
   t31 = (v6972 + v6924)
   t32 = (v7303 * v7301)
   t33 = (v7309 >> 0x20)
   t34 = (v7318 >> 0x3c)
   t35 = (v7311 >> (zext<64>(extract<7:0>(v7320)) & 0x3f))
   t36 = (v7327 ^ v7305)
   t37 = (v7334 * v7301)
   t38 = (v7341 ^ v7299)
   t39 = (v7352 * v7345)
   t40 = (v7358 ^ v7354)
   t41 = (v7345 * v7375)
   t42 = (v7381 ^ v7377)
   t43 = extract<63:0>(bvudiv(0x0, zext<?>(v7189)))
   t44 = extract<63:0>(bvurem(0x0, zext<?>(v7189)))
   t45 = extract<63:56>(v2059)
   t46 = extract<55:48>(v2059)
   t47 = extract<47:40>(v2059)
   t48 = extract<39:32>(v2059)
   t49 = extract<31:24>(v2059)
   t50 = extract<23:16>(v2059)
   t51 = extract<15:8>(v2059)
   t52 = extract<63:56>(v2050)
   t53 = extract<55:48>(v2050)
   t54 = extract<47:40>(v2050)
   t55 = extract<39:32>(v2050)
   t56 = extract<31:24>(v2050)
   t57 = extract<23:16>(v2050)
   t58 = extract<15:8>(v2050)
   t59 = extract<63:56>(v2056)
   t60 = extract<55:48>(v2056)
   t61 = extract<47:40>(v2056)
   t62 = extract<39:32>(v2056)
   t63 = extract<31:24>(v2056)
   t64 = extract<23:16>(v2056)
   t65 = extract<15:8>(v2056)
   t66 = extract<63:56>(v2048)
   t67 = extract<55:48>(v2048)
   t68 = extract<47:40>(v2048)
   t69 = extract<39:32>(v2048)
   t70 = extract<31:24>(v2048)
   t71 = extract<23:16>(v2048)
   t72 = extract<15:8>(v2048)
   t73 = extract<63:56>(v2049)
   t74 = extract<55:48>(v2049)
   t75 = extract<47:40>(v2049)
   t76 = extract<39:32>(v2049)
   t77 = extract<31:24>(v2049)
   t78 = extract<23:16>(v2049)
   t79 = extract<15:8>(v2049)
   t80 = extract<63:56>(v2055)
   t81 = extract<55:48>(v2055)
   t82 = extract<47:40>(v2055)
   t83 = extract<39:32>(v2055)
   t84 = extract<31:24>(v2055)
   t85 = extract<23:16>(v2055)
   t86 = extract<15:8>(v2055)
   t87 = extract<63:56>(v2054)
   t88 = extract<55:48>(v2054)
   t89 = extract<47:40>(v2054)
   t90 = extract<39:32>(v2054)
   t91 = extract<31:24>(v2054)
   t92 = extract<23:16>(v2054)
   t93 = extract<15:8>(v2054)
   t94 = extract<63:56>(v2051)
   t95 = extract<55:48>(v2051)
   t96 = extract<47:40>(v2051)
   t97 = extract<39:32>(v2051)
   t98 = extract<31:24>(v2051)
   t99 = extract<23:16>(v2051)
  t100 = extract<15:8>(v2051)
  t101 = extract<63:56>(v2247)
  t102 = extract<55:48>(v2247)
  t103 = extract<47:40>(v2247)
  t104 = extract<39:32>(v2247)
  t105 = extract<31:24>(v2247)
  t106 = extract<23:16>(v2247)
  t107 = extract<15:8>(v2247)
  t108 = extract<63:56>(v2058)
  t109 = extract<55:48>(v2058)
  t110 = extract<47:40>(v2058)
  t111 = extract<39:32>(v2058)
  t112 = extract<31:24>(v2058)
  t113 = extract<23:16>(v2058)
  t114 = extract<15:8>(v2058)
  t115 = extract<63:56>(v2053)
  t116 = extract<55:48>(v2053)
  t117 = extract<47:40>(v2053)
  t118 = extract<39:32>(v2053)
  t119 = extract<31:24>(v2053)
  t120 = extract<23:16>(v2053)
  t121 = extract<15:8>(v2053)
  t122 = extract<63:56>(v2057)
  t123 = extract<55:48>(v2057)
  t124 = extract<47:40>(v2057)
  t125 = extract<39:32>(v2057)
  t126 = extract<31:24>(v2057)
  t127 = extract<23:16>(v2057)
  t128 = extract<15:8>(v2057)
  t129 = extract<63:56>(v2805)
  t130 = extract<55:48>(v2805)
  t131 = extract<47:40>(v2805)
  t132 = extract<39:32>(v2805)
  t133 = extract<31:24>(v2805)
  t134 = extract<23:16>(v2805)
  t135 = extract<15:8>(v2805)
  t136 = extract<63:56>(v2818)
  t137 = extract<55:48>(v2818)
  t138 = extract<47:40>(v2818)
  t139 = extract<39:32>(v2818)
  t140 = extract<31:24>(v2818)
  t141 = extract<23:16>(v2818)
  t142 = extract<15:8>(v2818)
  t143 = extract<63:56>(v2833)
  t144 = extract<55:48>(v2833)
  t145 = extract<47:40>(v2833)
  t146 = extract<39:32>(v2833)
  t147 = extract<31:24>(v2833)
  t148 = extract<23:16>(v2833)
  t149 = extract<15:8>(v2833)
  t150 = extract<63:56>(v2846)
  t151 = extract<55:48>(v2846)
  t152 = extract<47:40>(v2846)
  t153 = extract<39:32>(v2846)
  t154 = extract<31:24>(v2846)
  t155 = extract<23:16>(v2846)
  t156 = extract<15:8>(v2846)
  t157 = extract<63:56>(v2904)
  t158 = extract<55:48>(v2904)
  t159 = extract<47:40>(v2904)
  t160 = extract<39:32>(v2904)
  t161 = extract<31:24>(v2904)
  t162 = extract<23:16>(v2904)
  t163 = extract<15:8>(v2904)
  t164 = extract<63:56>(v2921)
  t165 = extract<55:48>(v2921)
  t166 = extract<47:40>(v2921)
  t167 = extract<39:32>(v2921)
  t168 = extract<31:24>(v2921)
  t169 = extract<23:16>(v2921)
  t170 = extract<15:8>(v2921)
  t171 = extract<63:56>(v2934)
  t172 = extract<55:48>(v2934)
  t173 = extract<47:40>(v2934)
  t174 = extract<39:32>(v2934)
  t175 = extract<31:24>(v2934)
  t176 = extract<23:16>(v2934)
  t177 = extract<15:8>(v2934)
  t178 = extract<63:56>(v2960)
  t179 = extract<55:48>(v2960)
  t180 = extract<47:40>(v2960)
  t181 = extract<39:32>(v2960)
  t182 = extract<31:24>(v2960)
  t183 = extract<23:16>(v2960)
  t184 = extract<15:8>(v2960)
  t185 = extract<63:56>(v2986)
  t186 = extract<55:48>(v2986)
  t187 = extract<47:40>(v2986)
  t188 = extract<39:32>(v2986)
  t189 = extract<31:24>(v2986)
  t190 = extract<23:16>(v2986)
  t191 = extract<15:8>(v2986)
  t192 = extract<63:56>(v2999)
  t193 = extract<55:48>(v2999)
  t194 = extract<47:40>(v2999)
  t195 = extract<39:32>(v2999)
  t196 = extract<31:24>(v2999)
  t197 = extract<23:16>(v2999)
  t198 = extract<15:8>(v2999)
  t199 = extract<63:56>(v5861)
  t200 = extract<55:48>(v5861)
  t201 = extract<47:40>(v5861)
  t202 = extract<39:32>(v5861)
  t203 = extract<31:24>(v5861)
  t204 = extract<23:16>(v5861)
  t205 = extract<15:8>(v5861)
  t206 = extract<63:56>(v6131)
  t207 = extract<55:48>(v6131)
  t208 = extract<47:40>(v6131)
  t209 = extract<39:32>(v6131)
  t210 = extract<31:24>(v6131)
  t211 = extract<23:16>(v6131)
  t212 = extract<15:8>(v6131)
  t213 = extract<63:56>((v2846 - v5913))
  t214 = extract<55:48>((v2846 - v5913))
  t215 = extract<47:40>((v2846 - v5913))
  t216 = extract<39:32>((v2846 - v5913))
  t217 = extract<31:24>((v2846 - v5913))
  t218 = extract<23:16>((v2846 - v5913))
  t219 = extract<15:8>((v2846 - v5913))
  t220 = extract<63:56>(v6826)
  t221 = extract<55:48>(v6826)
  t222 = extract<47:40>(v6826)
  t223 = extract<39:32>(v6826)
  t224 = extract<31:24>(v6826)
  t225 = extract<23:16>(v6826)
  t226 = extract<15:8>(v6826)
  t227 = extract<63:56>(v6990)
  t228 = extract<55:48>(v6990)
  t229 = extract<47:40>(v6990)
  t230 = extract<39:32>(v6990)
  t231 = extract<31:24>(v6990)
  t232 = extract<23:16>(v6990)
  t233 = extract<15:8>(v6990)
  t234 = extract<63:56>(v7225)
  t235 = extract<55:48>(v7225)
  t236 = extract<47:40>(v7225)
  t237 = extract<39:32>(v7225)
  t238 = extract<31:24>(v7225)
  t239 = extract<23:16>(v7225)
  t240 = extract<15:8>(v7225)
  t241 = extract<63:56>(v7183)
  t242 = extract<55:48>(v7183)
  t243 = extract<47:40>(v7183)
  t244 = extract<39:32>(v7183)
  t245 = extract<31:24>(v7183)
  t246 = extract<23:16>(v7183)
  t247 = extract<15:8>(v7183)
  t248 = extract<63:56>(v7217)
  t249 = extract<55:48>(v7217)
  t250 = extract<47:40>(v7217)
  t251 = extract<39:32>(v7217)
  t252 = extract<31:24>(v7217)
  t253 = extract<23:16>(v7217)
  t254 = extract<15:8>(v7217)
  t255 = (v7211 & v7360)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e1f9bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057cfe0: mov rbp, rsp
    rbp = v2770;

    // 0x18057cfea: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18057cff5: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18057d001: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18057d00a: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x18057d00f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18057d018: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18057d024: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18057d033: sub rcx, r14
    rcx = t1;

    // 0x18057d05b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18057d06b: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18057d07a: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18057d086: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18057d095: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18057d0b0: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18057d0bc: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18057d0cb: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18057d0d3: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18057d0ed: mov r9, rcx
    r9 = v3016;

    // 0x18057d106: or rdx, r9
    rdx = v3031;

    // 0x18057d129: add rsi, rcx
    rsi = v3134;

    // 0x18057d16b: mov rcx, r8
    rcx = v2921;

    // 0x18057d16e: sub rcx, r14
    rcx = t2;

    // 0x18057d186: mov rdx, r10
    rdx = v2831;

    // 0x18057d189: mov rbx, r10
    rbx = v2831;

    // 0x18057d232: add rcx, rdx
    rcx = v3322;

    // 0x18057d266: sub rdx, r9
    rdx = v3471;

    // 0x18057d280: add rcx, r9
    rcx = v3508;

    // 0x18057d287: add rcx, r10
    rcx = v3516;

    // 0x18057d2b2: mov rdx, r9
    rdx = v3558;

    // 0x18057d2b5: mov rsi, r11
    rsi = v3012;

    // 0x18057d2b8: sub rdx, r11
    rdx = v3577;

    // 0x18057d2bf: add rdx, r11
    rdx = v3012;

    // 0x18057d2e0: mov rdx, r14
    rdx = v2861;

    // 0x18057d2f7: add rbx, rcx
    rbx = v3623;

    // 0x18057d2fa: sub rax, r14
    rax = t3;

    // 0x18057d2fd: mov rcx, r13
    rcx = v2902;

    // 0x18057d315: add rcx, rax
    rcx = t4;

    // 0x18057d322: add rax, rcx
    rax = t5;

    // 0x18057d325: mov rdi, rax
    rdi = v3707;

    // 0x18057d332: mov rdx, r11
    rdx = v3012;

    // 0x18057d335: xor rdx, rax
    rdx = v3717;

    // 0x18057d33c: mov rcx, rdx
    rcx = v3728;

    // 0x18057d343: mov r9, rdx
    r9 = v3728;

    // 0x18057d350: mov r14, r9
    r14 = v3757;

    // 0x18057d35d: mov r10, r11
    r10 = v3012;

    // 0x18057d360: xor r10, r9
    r10 = v3766;

    // 0x18057d367: mov rcx, r10
    rcx = v3777;

    // 0x18057d36e: mov rdx, r10
    rdx = v3777;

    // 0x18057d375: shr rdx, cl
    rdx = v3792;

    // 0x18057d38d: mov r9, r11
    r9 = v3012;

    // 0x18057d390: xor r9, rax
    r9 = v3821;

    // 0x18057d397: mov rcx, r9
    rcx = v3832;

    // 0x18057d39e: mov r11, r9
    r11 = v3832;

    // 0x18057d3c9: mov r9, rsi
    r9 = v3579;

    // 0x18057d3cc: xor r9, rax
    r9 = v3888;

    // 0x18057d3d3: mov rcx, r9
    rcx = v3899;

    // 0x18057d3da: mov r11, r9
    r11 = v3899;

    // 0x18057d42e: mov r11, rsi
    r11 = v3579;

    // 0x18057d431: xor r11, r10
    r11 = v4014;

    // 0x18057d438: mov rcx, r11
    rcx = v4025;

    // 0x18057d43f: mov r14, r11
    r14 = v4025;

    // 0x18057d446: shr r14, cl
    r14 = v4040;

    // 0x18057d47a: mov r10, rsi
    r10 = v3579;

    // 0x18057d47d: xor r10, r9
    r10 = v4104;

    // 0x18057d484: mov rcx, r10
    rcx = v4115;

    // 0x18057d48b: mov rdx, r10
    rdx = v4115;

    // 0x18057d49f: mov r14, rsi
    r14 = v3579;

    // 0x18057d4a2: xor r14, r11
    r14 = v4144;

    // 0x18057d4a9: mov rcx, r14
    rcx = v4155;

    // 0x18057d4b4: mov r12, r14
    r12 = v4155;

    // 0x18057d4bb: shr r12, cl
    r12 = v4181;

    // 0x18057d4e6: mov r11, rsi
    r11 = v3579;

    // 0x18057d4e9: xor r11, r9
    r11 = v4233;

    // 0x18057d4f0: mov rcx, r11
    rcx = v4244;

    // 0x18057d4f7: mov r14, r11
    r14 = v4244;

    // 0x18057d530: sub r9, rax
    r9 = v4324;

    // 0x18057d548: mov r14, rsi
    r14 = v3579;

    // 0x18057d54b: xor r14, r11
    r14 = v4347;

    // 0x18057d552: mov rcx, r14
    rcx = v4358;

    // 0x18057d559: mov r12, r14
    r12 = v4358;

    // 0x18057d584: mov rdi, r10
    rdi = v4429;

    // 0x18057d591: mov r11, rsi
    r11 = v3579;

    // 0x18057d594: xor r11, r10
    r11 = v4433;

    // 0x18057d59b: mov rcx, r11
    rcx = v4444;

    // 0x18057d5a2: mov r14, r11
    r14 = v4444;

    // 0x18057d5c0: add r9, rax
    r9 = v4300;

    // 0x18057d5c3: sub r14, r9
    r14 = v4504;

    // 0x18057d5d7: add rax, r9
    rax = v4511;

    // 0x18057d5e4: mov r14, rsi
    r14 = v3579;

    // 0x18057d5e7: mov r9, rsi
    r9 = v3579;

    // 0x18057d5ea: xor r9, rdx
    r9 = v4549;

    // 0x18057d5f1: mov rcx, r9
    rcx = v4562;

    // 0x18057d5f8: mov rsi, r9
    rsi = v4562;

    // 0x18057d60f: mov r11, r14
    r11 = v4551;

    // 0x18057d612: xor r11, r10
    r11 = v4598;

    // 0x18057d619: mov rcx, r11
    rcx = v4609;

    // 0x18057d620: mov r9, r11
    r9 = v4609;

    // 0x18057d642: mov r10, r14
    r10 = v4551;

    // 0x18057d645: xor r10, rdx
    r10 = v4660;

    // 0x18057d64c: mov rcx, r10
    rcx = v4671;

    // 0x18057d653: mov r11, r10
    r11 = v4671;

    // 0x18057d684: mov r8, qword ptr [rbp - 0x20]
    r8 = v3410;

    // 0x18057d695: sub rdx, rax
    rdx = v4747;

    // 0x18057d6bb: mov r10, r14
    r10 = v4551;

    // 0x18057d6c5: xor r10, rdi
    r10 = v4790;

    // 0x18057d6cc: mov rcx, r10
    rcx = v4812;

    // 0x18057d6d3: mov r11, r10
    r11 = v4812;

    // 0x18057d717: mov r12, rdi
    r12 = v4890;

    // 0x18057d72b: mov r9, r14
    r9 = v4551;

    // 0x18057d72e: xor r9, rdi
    r9 = v4910;

    // 0x18057d735: mov rcx, r9
    rcx = v4921;

    // 0x18057d73c: mov r10, r9
    r10 = v4921;

    // 0x18057d750: sub r10, rax
    r10 = v4961;

    // 0x18057d753: sub r10, rdx
    r10 = v4968;

    // 0x18057d76a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3673;

    // 0x18057d76e: mov r8, qword ptr [rdi + rcx]
    r8 = v3286;

    // 0x18057d77c: mov r10, r8
    r10 = v4998;

    // 0x18057d786: mov rcx, r10
    rcx = v5011;

    // 0x18057d78d: mov rdi, r10
    rdi = v5011;

    // 0x18057d7a4: mov rbx, r8
    rbx = v4998;

    // 0x18057d7ae: mov rcx, rbx
    rcx = v5058;

    // 0x18057d7b5: mov r10, rbx
    r10 = v5058;

    // 0x18057d7d7: mov r11, r8
    r11 = v4998;

    // 0x18057d7e1: mov rcx, r11
    rcx = v5120;

    // 0x18057d7e8: mov rbx, r11
    rbx = v5120;

    // 0x18057d834: add r9, rax
    r9 = v4541;

    // 0x18057d841: sub r11, r9
    r11 = v5232;

    // 0x18057d85f: mov r14, r8
    r14 = v4998;

    // 0x18057d86d: mov rcx, r14
    rcx = v5290;

    // 0x18057d874: mov r12, r14
    r12 = v5290;

    // 0x18057d89f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3955;

    // 0x18057d8a3: mov r13, qword ptr [r10 + rcx]
    r13 = v3286;

    // 0x18057d8b7: mov r12, r10
    r12 = v5366;

    // 0x18057d8cb: mov rcx, r8
    rcx = v5384;

    // 0x18057d8d2: mov r14, r8
    r14 = v5384;

    // 0x18057d8e6: sub r14, rax
    r14 = v5424;

    // 0x18057d8e9: sub r14, rdx
    r14 = v5431;

    // 0x18057d8ec: sub r14, rsi
    r14 = v5439;

    // 0x18057d8ef: sub r14, r11
    r14 = v5447;

    // 0x18057d8ff: add r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x18057d906: add r9, r11
    r9 = v5473;

    // 0x18057d91a: mov r14, r12
    r14 = v5373;

    // 0x18057d91d: add rcx, rax
    rcx = v5491;

    // 0x18057d924: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2818;

    // 0x18057d928: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2934;

    // 0x18057d92c: sub rcx, rdx
    rcx = t6;

    // 0x18057d92f: mov r12, qword ptr [rbp - 0x58]
    r12 = v4086;

    // 0x18057d933: mov rax, r12
    rax = v5536;

    // 0x18057d93a: add rdx, rax
    rdx = v5526;

    // 0x18057d93d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2973;

    // 0x18057d941: sub rdi, rdx
    rdi = t7;

    // 0x18057d944: mov r8, qword ptr [rbp - 0x18]
    r8 = v4306;

    // 0x18057d94c: add rax, rdi
    rax = v5564;

    // 0x18057d94f: sub rcx, rax
    rcx = v5528;

    // 0x18057d96a: add rax, rsi
    rax = v5590;

    // 0x18057d978: sub rsi, rax
    rsi = v5586;

    // 0x18057d985: add rax, rsi
    rax = v5623;

    // 0x18057d988: mov r15, qword ptr [rbp - 0x70]
    r15 = v4475;

    // 0x18057d997: sub rsi, rax
    rsi = v5615;

    // 0x18057d9a4: add r10, rsi
    r10 = v5658;

    // 0x18057d9a7: mov rax, qword ptr [rbp - 0xc0]
    rax = v4757;

    // 0x18057d9b9: sub rsi, r10
    rsi = v5650;

    // 0x18057d9c6: add rbx, rsi
    rbx = v5693;

    // 0x18057d9c9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4890;

    // 0x18057d9d8: or r10, rax
    r10 = v5668;

    // 0x18057d9df: add rdi, rdx
    rdi = v5544;

    // 0x18057d9e2: mov rax, rcx
    rax = v5576;

    // 0x18057d9e9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2986;

    // 0x18057d9ed: sub rdx, rdi
    rdx = t8;

    // 0x18057d9f0: sub rdx, rax
    rdx = v5754;

    // 0x18057d9f7: sub r13, rdi
    r13 = t9;

    // 0x18057d9fa: sub r13, rax
    r13 = v5774;

    // 0x18057d9fd: sub r13, rdx
    r13 = v5782;

    // 0x18057da00: add rdx, rax
    rdx = v5748;

    // 0x18057da03: mov rax, rcx
    rax = v5576;

    // 0x18057da06: sub rax, rdx
    rax = v5806;

    // 0x18057da09: add rdx, rdi
    rdx = v5738;

    // 0x18057da0c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5242;

    // 0x18057da14: sub rax, r13
    rax = v5808;

    // 0x18057da17: add rdx, r13
    rdx = v5816;

    // 0x18057da22: add rdx, rax
    rdx = v5838;

    // 0x18057da25: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x18057da29: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5505;

    // 0x18057da34: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2833;

    // 0x18057da38: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2999;

    // 0x18057da3f: sub rdi, r9
    rdi = t10;

    // 0x18057da42: mov rax, r12
    rax = v5536;

    // 0x18057da49: mov r10, qword ptr [rbp - 0x108]
    r10 = v2947;

    // 0x18057da50: mov rcx, r10
    rcx = v5913;

    // 0x18057da53: sub rcx, r9
    rcx = t11;

    // 0x18057da60: mov r11, qword ptr [rbp - 0x98]
    r11 = v2859;

    // 0x18057da7b: lea rdx, [r12 + rcx]
    rdx = t12;

    // 0x18057da7f: mov r13, r12
    r13 = v5949;

    // 0x18057da82: sub rdx, rax
    rdx = v5957;

    // 0x18057da89: add rdx, rax
    rdx = v5909;

    // 0x18057da8c: sub rdi, rdx
    rdi = v5899;

    // 0x18057da8f: mov rax, rdi
    rax = v5981;

    // 0x18057da92: mov r8, rdi
    r8 = v5981;

    // 0x18057daaa: sub rcx, rdx
    rcx = v5917;

    // 0x18057daad: add rcx, rdi
    rcx = t13;

    // 0x18057dab0: sub rcx, rax
    rcx = v6025;

    // 0x18057dabd: add rdi, rcx
    rdi = t14;

    // 0x18057dac5: add rdi, rax
    rdi = v5993;

    // 0x18057dac8: mov rcx, r9
    rcx = v5897;

    // 0x18057dacb: add rcx, rdx
    rcx = v6063;

    // 0x18057dace: add rcx, rdi
    rcx = v6065;

    // 0x18057dad1: add rdx, rdi
    rdx = v6055;

    // 0x18057dad4: mov rax, r8
    rax = v5991;

    // 0x18057dad7: sub rax, rdi
    rax = v6089;

    // 0x18057dae1: add rcx, rdx
    rcx = v6073;

    // 0x18057dae4: sub rax, rdx
    rax = v6091;

    // 0x18057daeb: add rax, rcx
    rax = v6111;

    // 0x18057daee: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x18057db11: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2921;

    // 0x18057db18: sub rdx, r10
    rdx = t15;

    // 0x18057db1b: sub rdx, rcx
    rdx = t16;

    // 0x18057db28: add r14, rdx
    r14 = t17;

    // 0x18057db2b: mov r8, qword ptr [rbp - 0x50]
    r8 = v2904;

    // 0x18057db2f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4871;

    // 0x18057db36: sub r8, r11
    r8 = v6198;

    // 0x18057db39: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4086;

    // 0x18057db41: add r11, rdx
    r11 = v6212;

    // 0x18057db53: sub r10, r11
    r10 = v5913;

    // 0x18057db6a: mov r9, r15
    r9 = v5633;

    // 0x18057db6d: or r13, r15
    r13 = v6297;

    // 0x18057db70: mov r15, r13
    r15 = v6306;

    // 0x18057db73: imul r15, r14
    r15 = v6190;

    // 0x18057db77: sub rax, r15
    rax = t18;

    // 0x18057db7a: sub r14, r15
    r14 = t19;

    // 0x18057db7d: add r15, rdi
    r15 = t20;

    // 0x18057db80: sub rdi, r11
    rdi = v6260;

    // 0x18057db95: add rdx, rdi
    rdx = v6361;

    // 0x18057db98: sub r8, rdx
    r8 = v6202;

    // 0x18057db9b: mov rcx, r8
    rcx = v6373;

    // 0x18057dba2: sub r10, rdi
    r10 = v6270;

    // 0x18057dba5: sub r10, rcx
    r10 = v6387;

    // 0x18057dbb5: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3286;

    // 0x18057dbbc: sub r9, r11
    r9 = v6413;

    // 0x18057dbc3: sub r9, rdi
    r9 = v6415;

    // 0x18057dbcb: sub r9, rcx
    r9 = v6425;

    // 0x18057dbce: add rcx, rdx
    rcx = v6433;

    // 0x18057dbd1: sub r9, rdx
    r9 = v6437;

    // 0x18057dbd4: add r10, rcx
    r10 = v6445;

    // 0x18057dbd7: mov rdx, r8
    rdx = v6373;

    // 0x18057dbda: sub rdx, rcx
    rdx = v6469;

    // 0x18057dbdd: mov r8, qword ptr [rbp - 0x20]
    r8 = v5242;

    // 0x18057dbe5: add r10, r9
    r10 = v6481;

    // 0x18057dbe8: sub rdx, r9
    rdx = v6471;

    // 0x18057dbf0: add rdx, r10
    rdx = v6485;

    // 0x18057dc05: add rbx, rax
    rbx = t21;

    // 0x18057dc12: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4086;

    // 0x18057dc1a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2960;

    // 0x18057dc21: mov rax, qword ptr [rbp - 0x78]
    rax = v2973;

    // 0x18057dc25: sub rdi, rax
    rdi = t22;

    // 0x18057dc2c: add rax, rdx
    rax = v6544;

    // 0x18057dc2f: mov r12, qword ptr [rbp - 0x120]
    r12 = v2805;

    // 0x18057dc36: sub r12, rax
    r12 = t23;

    // 0x18057dc39: mov r9, rax
    r9 = v6558;

    // 0x18057dc3c: mov rax, qword ptr [rbp - 0x18]
    rax = v4306;

    // 0x18057dc44: add rdx, rax
    rdx = v6580;

    // 0x18057dc47: sub rdi, rdx
    rdi = v6546;

    // 0x18057dc4a: mov r11, rdi
    r11 = v6592;

    // 0x18057dc52: sub r12, rax
    r12 = v6568;

    // 0x18057dc55: sub r12, r11
    r12 = v6606;

    // 0x18057dc58: add rax, r9
    rax = v6576;

    // 0x18057dc60: sub rdi, r11
    rdi = v6592;

    // 0x18057dc63: sub rdi, r12
    rdi = v6634;

    // 0x18057dc66: sub rsi, qword ptr [rbp - 0x38]
    rsi = v5685;

    // 0x18057dc74: add r10, rsi
    r10 = v6658;

    // 0x18057dc7b: sub rsi, r10
    rsi = v6650;

    // 0x18057dc88: add r9, rsi
    r9 = v6680;

    // 0x18057dc91: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4998;

    // 0x18057dc98: sub rsi, r12
    rsi = v6701;

    // 0x18057dc9b: sub rsi, r11
    rsi = v6709;

    // 0x18057dca6: sub rdi, rsi
    rdi = v6642;

    // 0x18057dca9: mov r8, qword ptr [rbp - 0x68]
    r8 = v5503;

    // 0x18057dcb7: or rsi, r8
    rsi = v6756;

    // 0x18057dcc2: or r8, qword ptr [rbp - 0x20]
    r8 = v5242;

    // 0x18057dccb: sub r14, rbx
    r14 = v6327;

    // 0x18057dcce: add r15, rbx
    r15 = v6335;

    // 0x18057dcdb: add r15, rdx
    r15 = t24;

    // 0x18057dce2: add r15, r14
    r15 = v6814;

    // 0x18057dce5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x18057dcf0: add rax, r11
    rax = v6622;

    // 0x18057dcf3: add rax, r12
    rax = v6847;

    // 0x18057dcf6: add rax, qword ptr [rbp - 0x28]
    rax = v6855;

    // 0x18057dcfa: add rax, rdi
    rax = v6863;

    // 0x18057dd04: mov rdi, rdx
    rdi = v6834;

    // 0x18057dd07: mov rdx, qword ptr [rbp - 0x80]
    rdx = t25;

    // 0x18057dd0b: mov r9, qword ptr [rbp - 0x48]
    r9 = v5929;

    // 0x18057dd0f: sub rdx, r9
    rdx = t26;

    // 0x18057dd1c: add rax, rdx
    rax = t27;

    // 0x18057dd1f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5999;

    // 0x18057dd26: imul r13, rax
    r13 = v6906;

    // 0x18057dd2a: sub rdx, r13
    rdx = t28;

    // 0x18057dd2d: mov r9, rdx
    r9 = v6928;

    // 0x18057dd3a: add rdx, r9
    rdx = t29;

    // 0x18057dd42: sub rax, r13
    rax = t30;

    // 0x18057dd45: sub rax, rdx
    rax = v6952;

    // 0x18057dd4c: mov r8, qword ptr [rbp - 0x50]
    r8 = v6241;

    // 0x18057dd50: add r8, r13
    r8 = t31;

    // 0x18057dd53: add r8, rdx
    r8 = v6974;

    // 0x18057dd56: add r8, rax
    r8 = v6982;

    // 0x18057dd60: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4551;

    // 0x18057dd7b: imul rsi, rax
    rsi = v7021;

    // 0x18057ddac: add rcx, qword ptr [rbp - 0xf8]
    rcx = v3247;

    // 0x18057ddb3: add rcx, qword ptr [rbp - 0xb0]
    rcx = v7081;

    // 0x18057ddba: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7089;

    // 0x18057ddc1: add rcx, qword ptr [rbp - 0xa0]
    rcx = v7097;

    // 0x18057ddc8: add rcx, qword ptr [rbp - 0x38]
    rcx = v7105;

    // 0x18057ddcc: add rcx, r10
    rcx = v7113;

    // 0x18057ddcf: add rcx, qword ptr [rbp - 0x18]
    rcx = v7121;

    // 0x18057dde4: mov r12, rdi
    r12 = v6890;

    // 0x18057ddee: pop rbp
    rbp = v2057;

    // 0x1803b53c2: mov rsp, r12
    rsp = v7155;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5861;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6131;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6505;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6826;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6871;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6990;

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
    rax = v7033;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7199;

    // 0x18014a178: mov rax, rcx
    rax = v7197;

    // 0x18014a185: mov rsi, rcx
    rsi = v7197;

    // 0x18014a188: imul rsi, r11
    rsi = t32;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7305;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t33;

    // 0x18014a193: mov rcx, rsi
    rcx = v7305;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t34;

    // 0x18014a19a: shr rdx, cl
    rdx = t35;

    // 0x18014a19d: xor rdx, rsi
    rdx = t36;

    // 0x18014a1a0: imul rdx, r11
    rdx = t37;

    // 0x18014a1a4: xor rdx, rax
    rdx = t38;

    // 0x18014a1b1: imul rax, rdx
    rax = t39;

    // 0x18014a1bf: xor rcx, rax
    rcx = t40;

    // 0x18014a1d1: imul rdx, rax
    rdx = t41;

    // 0x18014a1df: xor rsi, rdx
    rsi = t42;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7360;

    // 0x18014a1ea: mov rax, r11
    rax = v7390;

    // 0x18014a1f0: div r8
    rax = t43;
    rdx = t44;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t45;
    *(uint8_t*)0x7fff001fee4e = t46;
    *(uint8_t*)0x7fff001fee4d = t47;
    *(uint8_t*)0x7fff001fee4c = t48;
    *(uint8_t*)0x7fff001fee4b = t49;
    *(uint8_t*)0x7fff001fee4a = t50;
    *(uint8_t*)0x7fff001fee49 = t51;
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
    *(uint8_t*)0x7fff001fee7f = t52;
    *(uint8_t*)0x7fff001fee7e = t53;
    *(uint8_t*)0x7fff001fee7d = t54;
    *(uint8_t*)0x7fff001fee7c = t55;
    *(uint8_t*)0x7fff001fee7b = t56;
    *(uint8_t*)0x7fff001fee7a = t57;
    *(uint8_t*)0x7fff001fee79 = t58;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t59;
    *(uint8_t*)0x7fff001fee26 = t60;
    *(uint8_t*)0x7fff001fee25 = t61;
    *(uint8_t*)0x7fff001fee24 = t62;
    *(uint8_t*)0x7fff001fee23 = t63;
    *(uint8_t*)0x7fff001fee22 = t64;
    *(uint8_t*)0x7fff001fee21 = t65;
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
    *(uint8_t*)0x7fff001feebf = t66;
    *(uint8_t*)0x7fff001feebe = t67;
    *(uint8_t*)0x7fff001feebd = t68;
    *(uint8_t*)0x7fff001feebc = t69;
    *(uint8_t*)0x7fff001feebb = t70;
    *(uint8_t*)0x7fff001feeba = t71;
    *(uint8_t*)0x7fff001feeb9 = t72;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t73;
    *(uint8_t*)0x7fff001feec6 = t74;
    *(uint8_t*)0x7fff001feec5 = t75;
    *(uint8_t*)0x7fff001feec4 = t76;
    *(uint8_t*)0x7fff001feec3 = t77;
    *(uint8_t*)0x7fff001feec2 = t78;
    *(uint8_t*)0x7fff001feec1 = t79;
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
    *(uint8_t*)0x7fff001feee7 = t80;
    *(uint8_t*)0x7fff001feee6 = t81;
    *(uint8_t*)0x7fff001feee5 = t82;
    *(uint8_t*)0x7fff001feee4 = t83;
    *(uint8_t*)0x7fff001feee3 = t84;
    *(uint8_t*)0x7fff001feee2 = t85;
    *(uint8_t*)0x7fff001feee1 = t86;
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
    *(uint8_t*)0x7fff001feeff = t87;
    *(uint8_t*)0x7fff001feefe = t88;
    *(uint8_t*)0x7fff001feefd = t89;
    *(uint8_t*)0x7fff001feefc = t90;
    *(uint8_t*)0x7fff001feefb = t91;
    *(uint8_t*)0x7fff001feefa = t92;
    *(uint8_t*)0x7fff001feef9 = t93;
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
    *(uint8_t*)0x7fff001fef0f = t94;
    *(uint8_t*)0x7fff001fef0e = t95;
    *(uint8_t*)0x7fff001fef0d = t96;
    *(uint8_t*)0x7fff001fef0c = t97;
    *(uint8_t*)0x7fff001fef0b = t98;
    *(uint8_t*)0x7fff001fef0a = t99;
    *(uint8_t*)0x7fff001fef09 = t100;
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
    *(uint8_t*)0x7fff001fef37 = t101;
    *(uint8_t*)0x7fff001fef36 = t102;
    *(uint8_t*)0x7fff001fef35 = t103;
    *(uint8_t*)0x7fff001fef34 = t104;
    *(uint8_t*)0x7fff001fef33 = t105;
    *(uint8_t*)0x7fff001fef32 = t106;
    *(uint8_t*)0x7fff001fef31 = t107;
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
    *(uint8_t*)0x7fff001fef67 = t108;
    *(uint8_t*)0x7fff001fef66 = t109;
    *(uint8_t*)0x7fff001fef65 = t110;
    *(uint8_t*)0x7fff001fef64 = t111;
    *(uint8_t*)0x7fff001fef63 = t112;
    *(uint8_t*)0x7fff001fef62 = t113;
    *(uint8_t*)0x7fff001fef61 = t114;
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
    *(uint8_t*)0x7fff001fef7f = t115;
    *(uint8_t*)0x7fff001fef7e = t116;
    *(uint8_t*)0x7fff001fef7d = t117;
    *(uint8_t*)0x7fff001fef7c = t118;
    *(uint8_t*)0x7fff001fef7b = t119;
    *(uint8_t*)0x7fff001fef7a = t120;
    *(uint8_t*)0x7fff001fef79 = t121;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t122;
    *(uint8_t*)0x7fff001fefbe = t123;
    *(uint8_t*)0x7fff001fefbd = t124;
    *(uint8_t*)0x7fff001fefbc = t125;
    *(uint8_t*)0x7fff001fefbb = t126;
    *(uint8_t*)0x7fff001fefba = t127;
    *(uint8_t*)0x7fff001fefb9 = t128;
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

    // 0x1803e2233: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e1f9ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e1f9df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18057cfdf: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18057cfee: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x70;
    *(uint8_t*)0x7fff001fedae = 0x1d;
    *(uint8_t*)0x7fff001fedad = 0xdc;
    *(uint8_t*)0x7fff001fedac = 0xe8;
    *(uint8_t*)0x7fff001fedab = 0xc0;
    *(uint8_t*)0x7fff001fedaa = 0x2;
    *(uint8_t*)0x7fff001feda9 = 0xca;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18057cffa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t129;
    *(uint8_t*)0x7fff001fed16 = t130;
    *(uint8_t*)0x7fff001fed15 = t131;
    *(uint8_t*)0x7fff001fed14 = t132;
    *(uint8_t*)0x7fff001fed13 = t133;
    *(uint8_t*)0x7fff001fed12 = t134;
    *(uint8_t*)0x7fff001fed11 = t135;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x18057d006: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t136;
    *(uint8_t*)0x7fff001fee26 = t137;
    *(uint8_t*)0x7fff001fee25 = t138;
    *(uint8_t*)0x7fff001fee24 = t139;
    *(uint8_t*)0x7fff001fee23 = t140;
    *(uint8_t*)0x7fff001fee22 = t141;
    *(uint8_t*)0x7fff001fee21 = t142;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x18057d014: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t143;
    *(uint8_t*)0x7fff001fedee = t144;
    *(uint8_t*)0x7fff001feded = t145;
    *(uint8_t*)0x7fff001fedec = t146;
    *(uint8_t*)0x7fff001fedeb = t147;
    *(uint8_t*)0x7fff001fedea = t148;
    *(uint8_t*)0x7fff001fede9 = t149;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x18057d020: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t150;
    *(uint8_t*)0x7fff001fedb6 = t151;
    *(uint8_t*)0x7fff001fedb5 = t152;
    *(uint8_t*)0x7fff001fedb4 = t153;
    *(uint8_t*)0x7fff001fedb3 = t154;
    *(uint8_t*)0x7fff001fedb2 = t155;
    *(uint8_t*)0x7fff001fedb1 = t156;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x18057d040: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5cce9611ee661a25;

    // 0x18057d043: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18057d054: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5cce9611ee661a26;

    // 0x18057d063: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t157;
    *(uint8_t*)0x7fff001fede6 = t158;
    *(uint8_t*)0x7fff001fede5 = t159;
    *(uint8_t*)0x7fff001fede4 = t160;
    *(uint8_t*)0x7fff001fede3 = t161;
    *(uint8_t*)0x7fff001fede2 = t162;
    *(uint8_t*)0x7fff001fede1 = t163;
    *(uint64_t*)0x7fff001fede0 = v2904;

    // 0x18057d073: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t164;
    *(uint8_t*)0x7fff001fed56 = t165;
    *(uint8_t*)0x7fff001fed55 = t166;
    *(uint8_t*)0x7fff001fed54 = t167;
    *(uint8_t*)0x7fff001fed53 = t168;
    *(uint8_t*)0x7fff001fed52 = t169;
    *(uint8_t*)0x7fff001fed51 = t170;
    *(uint64_t*)0x7fff001fed50 = v2921;

    // 0x18057d082: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t171;
    *(uint8_t*)0x7fff001fedfe = t172;
    *(uint8_t*)0x7fff001fedfd = t173;
    *(uint8_t*)0x7fff001fedfc = t174;
    *(uint8_t*)0x7fff001fedfb = t175;
    *(uint8_t*)0x7fff001fedfa = t176;
    *(uint8_t*)0x7fff001fedf9 = t177;
    *(uint64_t*)0x7fff001fedf8 = v2934;

    // 0x18057d08e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2947;

    // 0x18057d09d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t178;
    *(uint8_t*)0x7fff001fed1e = t179;
    *(uint8_t*)0x7fff001fed1d = t180;
    *(uint8_t*)0x7fff001fed1c = t181;
    *(uint8_t*)0x7fff001fed1b = t182;
    *(uint8_t*)0x7fff001fed1a = t183;
    *(uint8_t*)0x7fff001fed19 = t184;
    *(uint64_t*)0x7fff001fed18 = v2960;

    // 0x18057d0ac: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2973;

    // 0x18057d0b8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t185;
    *(uint8_t*)0x7fff001fedf6 = t186;
    *(uint8_t*)0x7fff001fedf5 = t187;
    *(uint8_t*)0x7fff001fedf4 = t188;
    *(uint8_t*)0x7fff001fedf3 = t189;
    *(uint8_t*)0x7fff001fedf2 = t190;
    *(uint8_t*)0x7fff001fedf1 = t191;
    *(uint64_t*)0x7fff001fedf0 = v2986;

    // 0x18057d0c4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t192;
    *(uint8_t*)0x7fff001fed46 = t193;
    *(uint8_t*)0x7fff001fed45 = t194;
    *(uint8_t*)0x7fff001fed44 = t195;
    *(uint8_t*)0x7fff001fed43 = t196;
    *(uint8_t*)0x7fff001fed42 = t197;
    *(uint8_t*)0x7fff001fed41 = t198;
    *(uint64_t*)0x7fff001fed40 = v2999;

    // 0x18057d0f9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18057d10d: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057d14d: mov qword ptr [rsi + r14], rdx
    *(uint64_t*)0x7fff001feda0 = v3169;

    // 0x18057d175: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001feda0 = v3203;

    // 0x18057d1b9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xab;
    *(uint8_t*)0x7fff001fed4e = 0xbe;
    *(uint8_t*)0x7fff001fed4d = 0x73;
    *(uint8_t*)0x7fff001fed4c = 0xba;
    *(uint8_t*)0x7fff001fed4b = 0xec;
    *(uint8_t*)0x7fff001fed4a = 0x76;
    *(uint8_t*)0x7fff001fed49 = 0x9f;
    *(uint64_t*)0x7fff001fed48 = v3286;

    // 0x18057d1c4: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001feda7 = 0xab;
    *(uint8_t*)0x7fff001feda6 = 0xbe;
    *(uint8_t*)0x7fff001feda5 = 0x73;
    *(uint8_t*)0x7fff001feda4 = 0xba;
    *(uint8_t*)0x7fff001feda3 = 0xec;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0x9f;
    *(uint64_t*)0x7fff001feda0 = v3286;

    // 0x18057d1df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef0df260e0664167;

    // 0x18057d1e2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18057d1f3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef0df260e0664168;

    // 0x18057d227: cmp r15, r9
    *(bytes<0>*)<sym> = 0xd4cead41b9027c16;

    // 0x18057d22e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3410;

    // 0x18057d276: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3247;

    // 0x18057d297: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xf3;
    *(uint8_t*)0x7fff001fed36 = 0x4c;
    *(uint8_t*)0x7fff001fed35 = 0x7a;
    *(uint8_t*)0x7fff001fed34 = 0x74;
    *(uint8_t*)0x7fff001fed33 = 0x63;
    *(uint8_t*)0x7fff001fed32 = 0x96;
    *(uint8_t*)0x7fff001fed31 = 0x18;
    *(uint64_t*)0x7fff001fed30 = v3538;

    // 0x18057d2ab: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xac;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0xac;
    *(uint8_t*)0x7fff001fed24 = 0x3b;
    *(uint8_t*)0x7fff001fed23 = 0xd;
    *(uint8_t*)0x7fff001fed22 = 0x33;
    *(uint8_t*)0x7fff001fed21 = 0xef;
    *(uint64_t*)0x7fff001fed20 = v3558;

    // 0x18057d2cc: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x180330ee7 = 0x0;
    *(uint8_t*)0x180330ee6 = 0x0;
    *(uint8_t*)0x180330ee5 = 0x0;
    *(uint8_t*)0x180330ee4 = 0x0;
    *(uint8_t*)0x180330ee3 = 0x0;
    *(uint8_t*)0x180330ee2 = 0x0;
    *(uint8_t*)0x180330ee1 = 0x0;
    *(uint64_t*)0x180330ee0 = v3593;

    // 0x18057d304: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3673;

    // 0x18057d3ff: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3955;

    // 0x18057d406: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xe8;
    *(uint8_t*)0x7fff001fed5e = 0x35;
    *(uint8_t*)0x7fff001fed5d = 0x51;
    *(uint8_t*)0x7fff001fed5c = 0xd5;
    *(uint8_t*)0x7fff001fed5b = 0x9b;
    *(uint8_t*)0x7fff001fed5a = 0x4a;
    *(uint8_t*)0x7fff001fed59 = 0xdb;
    *(uint64_t*)0x7fff001fed58 = v3970;

    // 0x18057d45d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1f0747dd38f0c01c;

    // 0x18057d46c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4086;

    // 0x18057d4b0: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x18057d522: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4306;

    // 0x18057d57d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6a6b215202fbb351;

    // 0x18057d5b2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4475;

    // 0x18057d69c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4757;

    // 0x18057d6be: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4551;

    // 0x18057d6f1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5a9a043b52b435dc;

    // 0x18057d701: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4871;

    // 0x18057d71a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4890;

    // 0x18057d81a: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x4b;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xd0;
    *(uint8_t*)0x7fff001fed9c = 0x2a;
    *(uint8_t*)0x7fff001fed9b = 0x5c;
    *(uint8_t*)0x7fff001fed9a = 0x92;
    *(uint8_t*)0x7fff001fed99 = 0xf7;
    *(uint64_t*)0x7fff001fed98 = v2859;

    // 0x18057d827: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x70;

    // 0x18057d847: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5242;

    // 0x18057d862: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4998;

    // 0x18057d895: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdf9fcd21c2a58d35;

    // 0x18057d920: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xf6;
    *(uint8_t*)0x7fff001fee06 = 0x88;
    *(uint8_t*)0x7fff001fee05 = 0x17;
    *(uint8_t*)0x7fff001fee04 = 0xe6;
    *(uint8_t*)0x7fff001fee03 = 0xa9;
    *(uint8_t*)0x7fff001fee02 = 0x61;
    *(uint8_t*)0x7fff001fee01 = 0xe4;
    *(uint64_t*)0x7fff001fee00 = v5505;

    // 0x18057d971: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5600;

    // 0x18057d990: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5635;

    // 0x18057d9b2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5670;

    // 0x18057d9d4: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5705;

    // 0x18057d9db: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5720;

    // 0x18057da1a: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5503;

    // 0x18057da2d: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf6;
    *(uint8_t*)0x7fff001fee46 = 0x88;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0xe6;
    *(uint8_t*)0x7fff001fee43 = 0xa9;
    *(uint8_t*)0x7fff001fee42 = 0x61;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v5871;

    // 0x18057da30: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t199;
    *(uint8_t*)0x7fff001fee7e = t200;
    *(uint8_t*)0x7fff001fee7d = t201;
    *(uint8_t*)0x7fff001fee7c = t202;
    *(uint8_t*)0x7fff001fee7b = t203;
    *(uint8_t*)0x7fff001fee7a = t204;
    *(uint8_t*)0x7fff001fee79 = t205;
    *(uint64_t*)0x7fff001fee78 = v5861;

    // 0x18057da6a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xbb;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0x35;
    *(uint8_t*)0x7fff001fedec = 0x1c;
    *(uint8_t*)0x7fff001fedeb = 0x95;
    *(uint8_t*)0x7fff001fedea = 0xe2;
    *(uint8_t*)0x7fff001fede9 = 0x9f;
    *(uint64_t*)0x7fff001fede8 = v5929;

    // 0x18057daa6: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xe5;
    *(uint8_t*)0x7fff001fedf6 = 0x1e;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0x69;
    *(uint8_t*)0x7fff001fedf3 = 0xeb;
    *(uint8_t*)0x7fff001fedf2 = 0x92;
    *(uint8_t*)0x7fff001fedf1 = 0x7e;
    *(uint64_t*)0x7fff001fedf0 = v5999;

    // 0x18057daf2: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v6131;

    // 0x18057db44: sub qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t213;
    *(uint8_t*)0x7fff001fedb6 = t214;
    *(uint8_t*)0x7fff001fedb5 = t215;
    *(uint8_t*)0x7fff001fedb4 = t216;
    *(uint8_t*)0x7fff001fedb3 = t217;
    *(uint8_t*)0x7fff001fedb2 = t218;
    *(uint8_t*)0x7fff001fedb1 = t219;
    *(uint64_t*)0x7fff001fedb0 = t25;

    // 0x18057db4b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xd;
    *(uint8_t*)0x7fff001fede6 = 0x43;
    *(uint8_t*)0x7fff001fede5 = 0x1;
    *(uint8_t*)0x7fff001fede4 = 0xc6;
    *(uint8_t*)0x7fff001fede3 = 0xa6;
    *(uint8_t*)0x7fff001fede2 = 0xc9;
    *(uint8_t*)0x7fff001fede1 = 0x74;
    *(uint64_t*)0x7fff001fede0 = v6241;

    // 0x18057dbf3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6505;

    // 0x18057dca2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6725;

    // 0x18057dcbe: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6770;

    // 0x18057dce9: mov qword ptr [rdx + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
    *(uint64_t*)0x7fff001feee0 = v6826;

    // 0x18057dcfd: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6871;

    // 0x18057dd59: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t227;
    *(uint8_t*)0x7fff001fef36 = t228;
    *(uint8_t*)0x7fff001fef35 = t229;
    *(uint8_t*)0x7fff001fef34 = t230;
    *(uint8_t*)0x7fff001fef33 = t231;
    *(uint8_t*)0x7fff001fef32 = t232;
    *(uint8_t*)0x7fff001fef31 = t233;
    *(uint64_t*)0x7fff001fef30 = v6990;

    // 0x18057dd86: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7033;

    // 0x18057dda5: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x10;
    *(uint8_t*)0x7fff001fefde = 0x3d;
    *(uint8_t*)0x7fff001fefdd = 0x2f;
    *(uint8_t*)0x7fff001fefdc = 0x50;
    *(uint8_t*)0x7fff001fefdb = 0xce;
    *(uint8_t*)0x7fff001fefda = 0xfe;
    *(uint8_t*)0x7fff001fefd9 = 0xb2;
    *(uint64_t*)0x7fff001fefd8 = v7062;

    // 0x1803b53c5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1803b53ca;

    // 0x1803b53d2: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1803b53d7;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t234;
    *(uint8_t*)0x7fff001feff6 = t235;
    *(uint8_t*)0x7fff001feff5 = t236;
    *(uint8_t*)0x7fff001feff4 = t237;
    *(uint8_t*)0x7fff001feff3 = t238;
    *(uint8_t*)0x7fff001feff2 = t239;
    *(uint8_t*)0x7fff001feff1 = t240;
    *(uint64_t*)0x7fff001feff0 = v7225;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t241;
    *(uint8_t*)0x7fff001fefee = t242;
    *(uint8_t*)0x7fff001fefed = t243;
    *(uint8_t*)0x7fff001fefec = t244;
    *(uint8_t*)0x7fff001fefeb = t245;
    *(uint8_t*)0x7fff001fefea = t246;
    *(uint8_t*)0x7fff001fefe9 = t247;
    *(uint64_t*)0x7fff001fefe8 = v7183;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t248;
    *(uint8_t*)0x7fff001fefe6 = t249;
    *(uint8_t*)0x7fff001fefe5 = t250;
    *(uint8_t*)0x7fff001fefe4 = t251;
    *(uint8_t*)0x7fff001fefe3 = t252;
    *(uint8_t*)0x7fff001fefe2 = t253;
    *(uint8_t*)0x7fff001fefe1 = t254;
    *(uint64_t*)0x7fff001fefe0 = v7217;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7211;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t255;
```
