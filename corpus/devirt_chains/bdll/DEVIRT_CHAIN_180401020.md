# Devirtualized pseudocode — chain bdll_180401020

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401020` |
| seed | `0x9deedbabe689f608` |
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
| constant-only writes before fold | 1245 |
| constant-only writes after fold  | 1245 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x97c0af10ab8e3ba3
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
    t8 = (v5528 - v5568)
    t9 = (v5564 + v5544)
   t10 = (v5752 - v5738)
   t11 = -(v5738)
   t12 = (v5782 - v5770)
   t13 = (v5806 - v5798)
   t14 = (v5798 + v5738)
   t15 = (v5808 - v5826)
   t16 = (v5816 + v5826)
   t17 = (v5895 - v5897)
   t18 = (v5915 - v5897)
   t19 = (v5949 + v5917)
   t20 = (v5899 - v5973)
   t21 = (v5917 - v5973)
   t22 = (v6017 + v5999)
   t23 = (v6041 + v6033)
   t24 = (v6063 + v5973)
   t25 = (v6065 + v6055)
   t26 = (v5973 + v6055)
   t27 = (v6089 - v6055)
   t28 = -(v6081)
   t29 = (v6073 + v6107)
   t30 = (v6091 - v6107)
   t31 = (v6170 - v5913)
   t32 = (v6172 - v6154)
   t33 = (v6188 + v6180)
   t34 = (v6202 - v6365)
   t35 = (v6469 - v6445)
   t36 = (v6471 - v6481)
   t37 = (v6542 - v6544)
   t38 = (v6566 - v6558)
   t39 = (v6546 - v6584)
   t40 = (v6568 - v6580)
   t41 = (v6580 + v6576)
   t42 = (v6634 - v6630)
   t43 = concat(extract<63:8>(v6584), 0xb0)
   t44 = (v6699 - v6622)
   t45 = (v6701 - v6630)
   t46 = (v6642 - v6725)
   t47 = (v6327 - v6792)
   t48 = (v6814 + v6822)
   t49 = (v6847 + v6630)
   t50 = (v6855 + v6725)
   t51 = (v2846 - v5913)
   t52 = (v6892 - v6894)
   t53 = (v6904 + v6896)
   t54 = (v6952 - v6948)
   t55 = (v6982 + v6968)
   t56 = (v7303 * v7301)
   t57 = (v7309 >> 0x20)
   t58 = (v7318 >> 0x3c)
   t59 = (v7311 >> (zext<64>(extract<7:0>(v7320)) & 0x3f))
   t60 = (v7327 ^ v7305)
   t61 = (v7334 * v7301)
   t62 = (v7341 ^ v7299)
   t63 = (v7352 * v7345)
   t64 = (v7358 ^ v7354)
   t65 = (v7345 * v7375)
   t66 = (v7381 ^ v7377)
   t67 = (v7400 * v7297)
   t68 = extract<127:64>((zext<?>(v7400) * 0xf388a863))
   t69 = extract<63:0>(bvudiv(concat(v7403, v7402), zext<?>(v7189)))
   t70 = extract<63:0>(bvurem(concat(v7403, v7402), zext<?>(v7189)))
   t71 = extract<63:56>(v2059)
   t72 = extract<55:48>(v2059)
   t73 = extract<47:40>(v2059)
   t74 = extract<39:32>(v2059)
   t75 = extract<31:24>(v2059)
   t76 = extract<23:16>(v2059)
   t77 = extract<15:8>(v2059)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2056)
   t86 = extract<55:48>(v2056)
   t87 = extract<47:40>(v2056)
   t88 = extract<39:32>(v2056)
   t89 = extract<31:24>(v2056)
   t90 = extract<23:16>(v2056)
   t91 = extract<15:8>(v2056)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2049)
  t100 = extract<55:48>(v2049)
  t101 = extract<47:40>(v2049)
  t102 = extract<39:32>(v2049)
  t103 = extract<31:24>(v2049)
  t104 = extract<23:16>(v2049)
  t105 = extract<15:8>(v2049)
  t106 = extract<63:56>(v2055)
  t107 = extract<55:48>(v2055)
  t108 = extract<47:40>(v2055)
  t109 = extract<39:32>(v2055)
  t110 = extract<31:24>(v2055)
  t111 = extract<23:16>(v2055)
  t112 = extract<15:8>(v2055)
  t113 = extract<63:56>(v2054)
  t114 = extract<55:48>(v2054)
  t115 = extract<47:40>(v2054)
  t116 = extract<39:32>(v2054)
  t117 = extract<31:24>(v2054)
  t118 = extract<23:16>(v2054)
  t119 = extract<15:8>(v2054)
  t120 = extract<63:56>(v2051)
  t121 = extract<55:48>(v2051)
  t122 = extract<47:40>(v2051)
  t123 = extract<39:32>(v2051)
  t124 = extract<31:24>(v2051)
  t125 = extract<23:16>(v2051)
  t126 = extract<15:8>(v2051)
  t127 = extract<63:56>(v2247)
  t128 = extract<55:48>(v2247)
  t129 = extract<47:40>(v2247)
  t130 = extract<39:32>(v2247)
  t131 = extract<31:24>(v2247)
  t132 = extract<23:16>(v2247)
  t133 = extract<15:8>(v2247)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2053)
  t142 = extract<55:48>(v2053)
  t143 = extract<47:40>(v2053)
  t144 = extract<39:32>(v2053)
  t145 = extract<31:24>(v2053)
  t146 = extract<23:16>(v2053)
  t147 = extract<15:8>(v2053)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v2805)
  t156 = extract<55:48>(v2805)
  t157 = extract<47:40>(v2805)
  t158 = extract<39:32>(v2805)
  t159 = extract<31:24>(v2805)
  t160 = extract<23:16>(v2805)
  t161 = extract<15:8>(v2805)
  t162 = extract<63:56>(v2818)
  t163 = extract<55:48>(v2818)
  t164 = extract<47:40>(v2818)
  t165 = extract<39:32>(v2818)
  t166 = extract<31:24>(v2818)
  t167 = extract<23:16>(v2818)
  t168 = extract<15:8>(v2818)
  t169 = extract<63:56>(v2833)
  t170 = extract<55:48>(v2833)
  t171 = extract<47:40>(v2833)
  t172 = extract<39:32>(v2833)
  t173 = extract<31:24>(v2833)
  t174 = extract<23:16>(v2833)
  t175 = extract<15:8>(v2833)
  t176 = extract<63:56>(v2846)
  t177 = extract<55:48>(v2846)
  t178 = extract<47:40>(v2846)
  t179 = extract<39:32>(v2846)
  t180 = extract<31:24>(v2846)
  t181 = extract<23:16>(v2846)
  t182 = extract<15:8>(v2846)
  t183 = extract<63:56>(v2904)
  t184 = extract<55:48>(v2904)
  t185 = extract<47:40>(v2904)
  t186 = extract<39:32>(v2904)
  t187 = extract<31:24>(v2904)
  t188 = extract<23:16>(v2904)
  t189 = extract<15:8>(v2904)
  t190 = extract<63:56>(v2921)
  t191 = extract<55:48>(v2921)
  t192 = extract<47:40>(v2921)
  t193 = extract<39:32>(v2921)
  t194 = extract<31:24>(v2921)
  t195 = extract<23:16>(v2921)
  t196 = extract<15:8>(v2921)
  t197 = extract<63:56>(v2934)
  t198 = extract<55:48>(v2934)
  t199 = extract<47:40>(v2934)
  t200 = extract<39:32>(v2934)
  t201 = extract<31:24>(v2934)
  t202 = extract<23:16>(v2934)
  t203 = extract<15:8>(v2934)
  t204 = extract<63:56>(v2960)
  t205 = extract<55:48>(v2960)
  t206 = extract<47:40>(v2960)
  t207 = extract<39:32>(v2960)
  t208 = extract<31:24>(v2960)
  t209 = extract<23:16>(v2960)
  t210 = extract<15:8>(v2960)
  t211 = extract<63:56>(v2986)
  t212 = extract<55:48>(v2986)
  t213 = extract<47:40>(v2986)
  t214 = extract<39:32>(v2986)
  t215 = extract<31:24>(v2986)
  t216 = extract<23:16>(v2986)
  t217 = extract<15:8>(v2986)
  t218 = extract<63:56>(v2999)
  t219 = extract<55:48>(v2999)
  t220 = extract<47:40>(v2999)
  t221 = extract<39:32>(v2999)
  t222 = extract<31:24>(v2999)
  t223 = extract<23:16>(v2999)
  t224 = extract<15:8>(v2999)
  t225 = extract<63:56>(v3673)
  t226 = extract<55:48>(v3673)
  t227 = extract<47:40>(v3673)
  t228 = extract<39:32>(v3673)
  t229 = extract<31:24>(v3673)
  t230 = extract<23:16>(v3673)
  t231 = extract<15:8>(v3673)
  t232 = extract<63:56>(v3955)
  t233 = extract<55:48>(v3955)
  t234 = extract<47:40>(v3955)
  t235 = extract<39:32>(v3955)
  t236 = extract<31:24>(v3955)
  t237 = extract<23:16>(v3955)
  t238 = extract<15:8>(v3955)
  t239 = extract<63:56>(v5861)
  t240 = extract<55:48>(v5861)
  t241 = extract<47:40>(v5861)
  t242 = extract<39:32>(v5861)
  t243 = extract<31:24>(v5861)
  t244 = extract<23:16>(v5861)
  t245 = extract<15:8>(v5861)
  t246 = extract<63:56>(v6131)
  t247 = extract<55:48>(v6131)
  t248 = extract<47:40>(v6131)
  t249 = extract<39:32>(v6131)
  t250 = extract<31:24>(v6131)
  t251 = extract<23:16>(v6131)
  t252 = extract<15:8>(v6131)
  t253 = extract<63:56>((v2846 - v5913))
  t254 = extract<55:48>((v2846 - v5913))
  t255 = extract<47:40>((v2846 - v5913))
  t256 = extract<39:32>((v2846 - v5913))
  t257 = extract<31:24>((v2846 - v5913))
  t258 = extract<23:16>((v2846 - v5913))
  t259 = extract<15:8>((v2846 - v5913))
  t260 = extract<63:56>(v6725)
  t261 = extract<55:48>(v6725)
  t262 = extract<47:40>(v6725)
  t263 = extract<39:32>(v6725)
  t264 = extract<31:24>(v6725)
  t265 = extract<23:16>(v6725)
  t266 = extract<15:8>(v6725)
  t267 = extract<63:56>(v6826)
  t268 = extract<55:48>(v6826)
  t269 = extract<47:40>(v6826)
  t270 = extract<39:32>(v6826)
  t271 = extract<31:24>(v6826)
  t272 = extract<23:16>(v6826)
  t273 = extract<15:8>(v6826)
  t274 = extract<63:56>(v6871)
  t275 = extract<55:48>(v6871)
  t276 = extract<47:40>(v6871)
  t277 = extract<39:32>(v6871)
  t278 = extract<31:24>(v6871)
  t279 = extract<23:16>(v6871)
  t280 = extract<15:8>(v6871)
  t281 = extract<63:56>(v6990)
  t282 = extract<55:48>(v6990)
  t283 = extract<47:40>(v6990)
  t284 = extract<39:32>(v6990)
  t285 = extract<31:24>(v6990)
  t286 = extract<23:16>(v6990)
  t287 = extract<15:8>(v6990)
  t288 = extract<63:56>(v7225)
  t289 = extract<55:48>(v7225)
  t290 = extract<47:40>(v7225)
  t291 = extract<39:32>(v7225)
  t292 = extract<31:24>(v7225)
  t293 = extract<23:16>(v7225)
  t294 = extract<15:8>(v7225)
  t295 = extract<63:56>(v7183)
  t296 = extract<55:48>(v7183)
  t297 = extract<47:40>(v7183)
  t298 = extract<39:32>(v7183)
  t299 = extract<31:24>(v7183)
  t300 = extract<23:16>(v7183)
  t301 = extract<15:8>(v7183)
  t302 = extract<63:56>(v7217)
  t303 = extract<55:48>(v7217)
  t304 = extract<47:40>(v7217)
  t305 = extract<39:32>(v7217)
  t306 = extract<31:24>(v7217)
  t307 = extract<23:16>(v7217)
  t308 = extract<15:8>(v7217)
  t309 = (v7211 & v7360)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a85b1: mov rax, qword ptr [r12]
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

    // 0x18057d067: imul rcx, r13
    rcx = v2863;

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

    // 0x18057d149: imul rsi, r13
    rsi = v3142;

    // 0x18057d16b: mov rcx, r8
    rcx = v2921;

    // 0x18057d16e: sub rcx, r14
    rcx = t2;

    // 0x18057d171: imul rcx, r13
    rcx = v3213;

    // 0x18057d186: mov rdx, r10
    rdx = v2831;

    // 0x18057d189: mov rbx, r10
    rbx = v2831;

    // 0x18057d1c0: imul rcx, r13
    rcx = v3267;

    // 0x18057d217: imul rcx, r8
    rcx = v3381;

    // 0x18057d252: imul r9, rsi
    r9 = v3450;

    // 0x18057d283: imul r10, r13
    r10 = v3489;

    // 0x18057d2b2: mov rdx, r9
    rdx = v3558;

    // 0x18057d2b5: mov rsi, r11
    rsi = v3012;

    // 0x18057d2b8: sub rdx, r11
    rdx = v3577;

    // 0x18057d2bb: imul rdx, r13
    rdx = v3581;

    // 0x18057d2bf: add rdx, r11
    rdx = v3589;

    // 0x18057d2e0: mov rdx, r14
    rdx = v2861;

    // 0x18057d2f3: imul rbx, r8
    rbx = v3643;

    // 0x18057d2fa: sub rax, r14
    rax = t3;

    // 0x18057d2fd: mov rcx, r13
    rcx = v2902;

    // 0x18057d300: imul rcx, rax
    rcx = v3663;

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

    // 0x18057d3fb: imul rdi, r13
    rdi = v3715;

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

    // 0x18057d533: imul r9, rdi
    r9 = v4326;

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
    r9 = v4334;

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

    // 0x18057d6a3: imul rdx, rdi
    rdx = v4749;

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

    // 0x18057d76a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3673;

    // 0x18057d76e: mov r8, qword ptr [rdi + rcx]
    r8 = v3203;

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

    // 0x18057d830: lea r9, [rdx + rsi]
    r9 = v4770;

    // 0x18057d84b: imul r11, rbx
    r11 = v5234;

    // 0x18057d85f: mov r14, r8
    r14 = v4998;

    // 0x18057d86d: mov rcx, r14
    rcx = v5290;

    // 0x18057d874: mov r12, r14
    r12 = v5290;

    // 0x18057d89f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3955;

    // 0x18057d8b7: mov r12, r10
    r12 = v5366;

    // 0x18057d8cb: mov rcx, r8
    rcx = v5384;

    // 0x18057d8d2: mov r14, r8
    r14 = v5384;

    // 0x18057d8d9: shr r14, cl
    r14 = v5399;

    // 0x18057d8ec: sub r14, rsi
    r14 = v5439;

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

    // 0x18057d948: imul rdi, r8
    rdi = v5554;

    // 0x18057d94c: add rax, rdi
    rax = v5564;

    // 0x18057d94f: sub rcx, rax
    rcx = t8;

    // 0x18057d96a: add rax, rsi
    rax = v5590;

    // 0x18057d96d: imul rax, r8
    rax = v5592;

    // 0x18057d988: mov r15, qword ptr [rbp - 0x70]
    r15 = v4475;

    // 0x18057d997: sub rsi, rax
    rsi = v5615;

    // 0x18057d9a7: mov rax, qword ptr [rbp - 0xc0]
    rax = v4757;

    // 0x18057d9ae: imul r10, rax
    r10 = v5660;

    // 0x18057d9c9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4890;

    // 0x18057d9d8: or r10, rax
    r10 = v5668;

    // 0x18057d9df: add rdi, rdx
    rdi = t9;

    // 0x18057d9e2: mov rax, rcx
    rax = v5576;

    // 0x18057d9e9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2986;

    // 0x18057d9ed: sub rdx, rdi
    rdx = t10;

    // 0x18057d9f0: sub rdx, rax
    rdx = v5754;

    // 0x18057d9f3: imul rdx, r10
    rdx = v5762;

    // 0x18057d9f7: sub r13, rdi
    r13 = t11;

    // 0x18057d9fa: sub r13, rax
    r13 = v5774;

    // 0x18057d9fd: sub r13, rdx
    r13 = t12;

    // 0x18057da00: add rdx, rax
    rdx = v5770;

    // 0x18057da03: mov rax, rcx
    rax = v5576;

    // 0x18057da06: sub rax, rdx
    rax = t13;

    // 0x18057da09: add rdx, rdi
    rdx = t14;

    // 0x18057da0c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5242;

    // 0x18057da10: imul r13, rbx
    r13 = v5790;

    // 0x18057da14: sub rax, r13
    rax = t15;

    // 0x18057da17: add rdx, r13
    rdx = t16;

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
    rdi = t17;

    // 0x18057da42: mov rax, r12
    rax = v5536;

    // 0x18057da49: mov r10, qword ptr [rbp - 0x108]
    r10 = v2947;

    // 0x18057da50: mov rcx, r10
    rcx = v5913;

    // 0x18057da53: sub rcx, r9
    rcx = t18;

    // 0x18057da60: mov r11, qword ptr [rbp - 0x98]
    r11 = v2859;

    // 0x18057da7b: lea rdx, [r12 + rcx]
    rdx = t19;

    // 0x18057da7f: mov r13, r12
    r13 = v5949;

    // 0x18057da82: sub rdx, rax
    rdx = v5957;

    // 0x18057da85: imul rdx, r8
    rdx = v5961;

    // 0x18057da89: add rdx, rax
    rdx = v5969;

    // 0x18057da8c: sub rdi, rdx
    rdi = t20;

    // 0x18057da8f: mov rax, rdi
    rax = v5981;

    // 0x18057da92: mov r8, rdi
    r8 = v5981;

    // 0x18057daaa: sub rcx, rdx
    rcx = t21;

    // 0x18057daad: add rcx, rdi
    rcx = t22;

    // 0x18057dab0: sub rcx, rax
    rcx = v6025;

    // 0x18057dabd: add rdi, rcx
    rdi = t23;

    // 0x18057dac0: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6043;

    // 0x18057dac5: add rdi, rax
    rdi = v6051;

    // 0x18057dac8: mov rcx, r9
    rcx = v5897;

    // 0x18057dacb: add rcx, rdx
    rcx = t24;

    // 0x18057dace: add rcx, rdi
    rcx = t25;

    // 0x18057dad1: add rdx, rdi
    rdx = t26;

    // 0x18057dad4: mov rax, r8
    rax = v5991;

    // 0x18057dad7: sub rax, rdi
    rax = t27;

    // 0x18057dada: neg rdx
    rdx = t28;

    // 0x18057dadd: imul rdx, rbx
    rdx = v6099;

    // 0x18057dae1: add rcx, rdx
    rcx = t29;

    // 0x18057dae4: sub rax, rdx
    rax = t30;

    // 0x18057daeb: add rax, rcx
    rax = v6111;

    // 0x18057daee: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x18057db11: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2921;

    // 0x18057db18: sub rdx, r10
    rdx = t31;

    // 0x18057db1b: sub rdx, rcx
    rdx = t32;

    // 0x18057db28: add r14, rdx
    r14 = t33;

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
    r13 = v5633;

    // 0x18057db70: mov r15, r13
    r15 = v6306;

    // 0x18057db77: sub rax, r15
    rax = v6278;

    // 0x18057db7a: sub r14, r15
    r14 = v6190;

    // 0x18057db7d: add r15, rdi
    r15 = v6260;

    // 0x18057db80: sub rdi, r11
    rdi = v6260;

    // 0x18057db90: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6353;

    // 0x18057db95: add rdx, rdi
    rdx = v6361;

    // 0x18057db98: sub r8, rdx
    r8 = t34;

    // 0x18057db9b: mov rcx, r8
    rcx = v6373;

    // 0x18057dba5: sub r10, rcx
    r10 = v6387;

    // 0x18057dbb5: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3286;

    // 0x18057dbbc: sub r9, r11
    r9 = v6413;

    // 0x18057dbbf: lea r10, [r11 + rdi]
    r10 = v6361;

    // 0x18057dbc6: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6405;

    // 0x18057dbcb: sub r9, rcx
    r9 = v6425;

    // 0x18057dbce: add rcx, rdx
    rcx = v6433;

    // 0x18057dbd7: mov rdx, r8
    rdx = v6373;

    // 0x18057dbda: sub rdx, rcx
    rdx = t35;

    // 0x18057dbdd: mov r8, qword ptr [rbp - 0x20]
    r8 = v5242;

    // 0x18057dbe1: imul r9, r8
    r9 = v6453;

    // 0x18057dbe8: sub rdx, r9
    rdx = t36;

    // 0x18057dbf0: add rdx, r10
    rdx = v6485;

    // 0x18057dc12: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4086;

    // 0x18057dc1a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2960;

    // 0x18057dc21: mov rax, qword ptr [rbp - 0x78]
    rax = v2973;

    // 0x18057dc25: sub rdi, rax
    rdi = t37;

    // 0x18057dc2c: add rax, rdx
    rax = v6544;

    // 0x18057dc2f: mov r12, qword ptr [rbp - 0x120]
    r12 = v2805;

    // 0x18057dc36: sub r12, rax
    r12 = t38;

    // 0x18057dc39: mov r9, rax
    r9 = v6558;

    // 0x18057dc3c: mov rax, qword ptr [rbp - 0x18]
    rax = v4306;

    // 0x18057dc40: imul rax, r12
    rax = v6568;

    // 0x18057dc44: add rdx, rax
    rdx = v6580;

    // 0x18057dc47: sub rdi, rdx
    rdi = t39;

    // 0x18057dc4a: mov r11, rdi
    r11 = v6592;

    // 0x18057dc52: sub r12, rax
    r12 = t40;

    // 0x18057dc55: sub r12, r11
    r12 = v6606;

    // 0x18057dc58: add rax, r9
    rax = t41;

    // 0x18057dc5b: imul r12, qword ptr [rbp - 0x10]
    r12 = v6614;

    // 0x18057dc60: sub rdi, r11
    rdi = v6592;

    // 0x18057dc63: sub rdi, r12
    rdi = t42;

    // 0x18057dc66: sub rsi, qword ptr [rbp - 0x38]
    rsi = v5685;

    // 0x18057dc77: imul r10, r8
    r10 = v6660;

    // 0x18057dc8b: mov dl, byte ptr [rbp - 1]
    rdx = t43;

    // 0x18057dc8e: or dl, byte ptr [rbp - 3]
    rdx = t43;

    // 0x18057dc91: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4998;

    // 0x18057dc95: sub rsi, rax
    rsi = t44;

    // 0x18057dc98: sub rsi, r12
    rsi = t45;

    // 0x18057dc9b: sub rsi, r11
    rsi = v6709;

    // 0x18057dc9e: imul rsi, r8
    rsi = v6717;

    // 0x18057dca6: sub rdi, rsi
    rdi = t46;

    // 0x18057dca9: mov r8, qword ptr [rbp - 0x68]
    r8 = v5503;

    // 0x18057dcb7: or rsi, r8
    rsi = v6748;

    // 0x18057dcc2: or r8, qword ptr [rbp - 0x20]
    r8 = v5242;

    // 0x18057dcc6: imul rbx, qword ptr [rbp - 0x10]
    rbx = v6526;

    // 0x18057dccb: sub r14, rbx
    r14 = t47;

    // 0x18057dcde: imul r14, r8
    r14 = v6796;

    // 0x18057dce2: add r15, r14
    r15 = t48;

    // 0x18057dce5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x18057dcf0: add rax, r11
    rax = v6622;

    // 0x18057dcf3: add rax, r12
    rax = t49;

    // 0x18057dcf6: add rax, qword ptr [rbp - 0x28]
    rax = t50;

    // 0x18057dcfa: add rax, rdi
    rax = v6863;

    // 0x18057dd04: mov rdi, rdx
    rdi = v6834;

    // 0x18057dd07: mov rdx, qword ptr [rbp - 0x80]
    rdx = t51;

    // 0x18057dd0b: mov r9, qword ptr [rbp - 0x48]
    r9 = v5929;

    // 0x18057dd0f: sub rdx, r9
    rdx = t52;

    // 0x18057dd1c: add rax, rdx
    rax = t53;

    // 0x18057dd1f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5999;

    // 0x18057dd2a: sub rdx, r13
    rdx = v6916;

    // 0x18057dd2d: mov r9, rdx
    r9 = v6928;

    // 0x18057dd3d: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6940;

    // 0x18057dd42: sub rax, r13
    rax = v6906;

    // 0x18057dd45: sub rax, rdx
    rax = t54;

    // 0x18057dd48: imul rax, r8
    rax = v6960;

    // 0x18057dd4c: mov r8, qword ptr [rbp - 0x50]
    r8 = v6241;

    // 0x18057dd50: add r8, r13
    r8 = v6972;

    // 0x18057dd56: add r8, rax
    r8 = t55;

    // 0x18057dd60: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4551;

    // 0x18057dd7f: add rsi, qword ptr [rbp - 0x110]
    rsi = v3558;

    // 0x18057ddac: add rcx, qword ptr [rbp - 0xf8]
    rcx = v3247;

    // 0x18057ddba: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7089;

    // 0x18057ddc8: add rcx, qword ptr [rbp - 0x38]
    rcx = v7105;

    // 0x18057ddcf: add rcx, qword ptr [rbp - 0x18]
    rcx = v7121;

    // 0x18057dde4: mov r12, rdi
    r12 = v6890;

    // 0x18057ddee: pop rbp
    rbp = v2057;

    // 0x1803aa619: mov rsp, r12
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
    rsi = t56;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7305;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t57;

    // 0x18014a193: mov rcx, rsi
    rcx = v7305;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t58;

    // 0x18014a19a: shr rdx, cl
    rdx = t59;

    // 0x18014a19d: xor rdx, rsi
    rdx = t60;

    // 0x18014a1a0: imul rdx, r11
    rdx = t61;

    // 0x18014a1a4: xor rdx, rax
    rdx = t62;

    // 0x18014a1b1: imul rax, rdx
    rax = t63;

    // 0x18014a1bf: xor rcx, rax
    rcx = t64;

    // 0x18014a1d1: imul rdx, rax
    rdx = t65;

    // 0x18014a1df: xor rsi, rdx
    rsi = t66;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7360;

    // 0x18014a1ea: mov rax, r11
    rax = v7390;

    // 0x18014a1ed: mul r10
    rax = t67;
    rdx = t68;

    // 0x18014a1f0: div r8
    rax = t69;
    rdx = t70;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee7f = t78;
    *(uint8_t*)0x7fff001fee7e = t79;
    *(uint8_t*)0x7fff001fee7d = t80;
    *(uint8_t*)0x7fff001fee7c = t81;
    *(uint8_t*)0x7fff001fee7b = t82;
    *(uint8_t*)0x7fff001fee7a = t83;
    *(uint8_t*)0x7fff001fee79 = t84;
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
    *(uint8_t*)0x7fff001fee27 = t85;
    *(uint8_t*)0x7fff001fee26 = t86;
    *(uint8_t*)0x7fff001fee25 = t87;
    *(uint8_t*)0x7fff001fee24 = t88;
    *(uint8_t*)0x7fff001fee23 = t89;
    *(uint8_t*)0x7fff001fee22 = t90;
    *(uint8_t*)0x7fff001fee21 = t91;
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
    *(uint8_t*)0x7fff001feebf = t92;
    *(uint8_t*)0x7fff001feebe = t93;
    *(uint8_t*)0x7fff001feebd = t94;
    *(uint8_t*)0x7fff001feebc = t95;
    *(uint8_t*)0x7fff001feebb = t96;
    *(uint8_t*)0x7fff001feeba = t97;
    *(uint8_t*)0x7fff001feeb9 = t98;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t99;
    *(uint8_t*)0x7fff001feec6 = t100;
    *(uint8_t*)0x7fff001feec5 = t101;
    *(uint8_t*)0x7fff001feec4 = t102;
    *(uint8_t*)0x7fff001feec3 = t103;
    *(uint8_t*)0x7fff001feec2 = t104;
    *(uint8_t*)0x7fff001feec1 = t105;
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
    *(uint8_t*)0x7fff001feee7 = t106;
    *(uint8_t*)0x7fff001feee6 = t107;
    *(uint8_t*)0x7fff001feee5 = t108;
    *(uint8_t*)0x7fff001feee4 = t109;
    *(uint8_t*)0x7fff001feee3 = t110;
    *(uint8_t*)0x7fff001feee2 = t111;
    *(uint8_t*)0x7fff001feee1 = t112;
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
    *(uint8_t*)0x7fff001feeff = t113;
    *(uint8_t*)0x7fff001feefe = t114;
    *(uint8_t*)0x7fff001feefd = t115;
    *(uint8_t*)0x7fff001feefc = t116;
    *(uint8_t*)0x7fff001feefb = t117;
    *(uint8_t*)0x7fff001feefa = t118;
    *(uint8_t*)0x7fff001feef9 = t119;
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
    *(uint8_t*)0x7fff001fef0f = t120;
    *(uint8_t*)0x7fff001fef0e = t121;
    *(uint8_t*)0x7fff001fef0d = t122;
    *(uint8_t*)0x7fff001fef0c = t123;
    *(uint8_t*)0x7fff001fef0b = t124;
    *(uint8_t*)0x7fff001fef0a = t125;
    *(uint8_t*)0x7fff001fef09 = t126;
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
    *(uint8_t*)0x7fff001fef37 = t127;
    *(uint8_t*)0x7fff001fef36 = t128;
    *(uint8_t*)0x7fff001fef35 = t129;
    *(uint8_t*)0x7fff001fef34 = t130;
    *(uint8_t*)0x7fff001fef33 = t131;
    *(uint8_t*)0x7fff001fef32 = t132;
    *(uint8_t*)0x7fff001fef31 = t133;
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
    *(uint8_t*)0x7fff001fef67 = t134;
    *(uint8_t*)0x7fff001fef66 = t135;
    *(uint8_t*)0x7fff001fef65 = t136;
    *(uint8_t*)0x7fff001fef64 = t137;
    *(uint8_t*)0x7fff001fef63 = t138;
    *(uint8_t*)0x7fff001fef62 = t139;
    *(uint8_t*)0x7fff001fef61 = t140;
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
    *(uint8_t*)0x7fff001fef7f = t141;
    *(uint8_t*)0x7fff001fef7e = t142;
    *(uint8_t*)0x7fff001fef7d = t143;
    *(uint8_t*)0x7fff001fef7c = t144;
    *(uint8_t*)0x7fff001fef7b = t145;
    *(uint8_t*)0x7fff001fef7a = t146;
    *(uint8_t*)0x7fff001fef79 = t147;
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
    *(uint8_t*)0x7fff001fefbf = t148;
    *(uint8_t*)0x7fff001fefbe = t149;
    *(uint8_t*)0x7fff001fefbd = t150;
    *(uint8_t*)0x7fff001fefbc = t151;
    *(uint8_t*)0x7fff001fefbb = t152;
    *(uint8_t*)0x7fff001fefba = t153;
    *(uint8_t*)0x7fff001fefb9 = t154;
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

    // 0x180401037: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a85c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a85d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18057cfdf: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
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
    *(uint8_t*)0x7fff001fed17 = t155;
    *(uint8_t*)0x7fff001fed16 = t156;
    *(uint8_t*)0x7fff001fed15 = t157;
    *(uint8_t*)0x7fff001fed14 = t158;
    *(uint8_t*)0x7fff001fed13 = t159;
    *(uint8_t*)0x7fff001fed12 = t160;
    *(uint8_t*)0x7fff001fed11 = t161;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x18057d006: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x18057d014: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t169;
    *(uint8_t*)0x7fff001fedee = t170;
    *(uint8_t*)0x7fff001feded = t171;
    *(uint8_t*)0x7fff001fedec = t172;
    *(uint8_t*)0x7fff001fedeb = t173;
    *(uint8_t*)0x7fff001fedea = t174;
    *(uint8_t*)0x7fff001fede9 = t175;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x18057d020: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t176;
    *(uint8_t*)0x7fff001fedb6 = t177;
    *(uint8_t*)0x7fff001fedb5 = t178;
    *(uint8_t*)0x7fff001fedb4 = t179;
    *(uint8_t*)0x7fff001fedb3 = t180;
    *(uint8_t*)0x7fff001fedb2 = t181;
    *(uint8_t*)0x7fff001fedb1 = t182;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x18057d040: cmp r15, rax
    *(bytes<0>*)<sym> = 0x108d2a4bb7b42165;

    // 0x18057d043: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18057d054: cmp r15, rax
    *(bytes<0>*)<sym> = 0x108d2a4bb7b42166;

    // 0x18057d063: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t183;
    *(uint8_t*)0x7fff001fede6 = t184;
    *(uint8_t*)0x7fff001fede5 = t185;
    *(uint8_t*)0x7fff001fede4 = t186;
    *(uint8_t*)0x7fff001fede3 = t187;
    *(uint8_t*)0x7fff001fede2 = t188;
    *(uint8_t*)0x7fff001fede1 = t189;
    *(uint64_t*)0x7fff001fede0 = v2904;

    // 0x18057d073: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t190;
    *(uint8_t*)0x7fff001fed56 = t191;
    *(uint8_t*)0x7fff001fed55 = t192;
    *(uint8_t*)0x7fff001fed54 = t193;
    *(uint8_t*)0x7fff001fed53 = t194;
    *(uint8_t*)0x7fff001fed52 = t195;
    *(uint8_t*)0x7fff001fed51 = t196;
    *(uint64_t*)0x7fff001fed50 = v2921;

    // 0x18057d082: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t197;
    *(uint8_t*)0x7fff001fedfe = t198;
    *(uint8_t*)0x7fff001fedfd = t199;
    *(uint8_t*)0x7fff001fedfc = t200;
    *(uint8_t*)0x7fff001fedfb = t201;
    *(uint8_t*)0x7fff001fedfa = t202;
    *(uint8_t*)0x7fff001fedf9 = t203;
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
    *(uint8_t*)0x7fff001fed1f = t204;
    *(uint8_t*)0x7fff001fed1e = t205;
    *(uint8_t*)0x7fff001fed1d = t206;
    *(uint8_t*)0x7fff001fed1c = t207;
    *(uint8_t*)0x7fff001fed1b = t208;
    *(uint8_t*)0x7fff001fed1a = t209;
    *(uint8_t*)0x7fff001fed19 = t210;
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
    *(uint8_t*)0x7fff001fedf7 = t211;
    *(uint8_t*)0x7fff001fedf6 = t212;
    *(uint8_t*)0x7fff001fedf5 = t213;
    *(uint8_t*)0x7fff001fedf4 = t214;
    *(uint8_t*)0x7fff001fedf3 = t215;
    *(uint8_t*)0x7fff001fedf2 = t216;
    *(uint8_t*)0x7fff001fedf1 = t217;
    *(uint64_t*)0x7fff001fedf0 = v2986;

    // 0x18057d0c4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t218;
    *(uint8_t*)0x7fff001fed46 = t219;
    *(uint8_t*)0x7fff001fed45 = t220;
    *(uint8_t*)0x7fff001fed44 = t221;
    *(uint8_t*)0x7fff001fed43 = t222;
    *(uint8_t*)0x7fff001fed42 = t223;
    *(uint8_t*)0x7fff001fed41 = t224;
    *(uint64_t*)0x7fff001fed40 = v2999;

    // 0x18057d0f9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18057d10d: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057d14d: mov qword ptr [rsi + r14], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3169;

    // 0x18057d175: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7 = 0x5f;
    *(uint8_t*)0x6 = 0x76;
    *(uint8_t*)0x5 = 0x3d;
    *(uint8_t*)0x4 = 0x6e;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x27;
    *(uint8_t*)0x1 = 0x91;
    *(uint64_t*)0x0 = v3203;

    // 0x18057d1b9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xf3;
    *(uint8_t*)0x7fff001fed4a = 0x88;
    *(uint8_t*)0x7fff001fed49 = 0xa8;
    *(uint64_t*)0x7fff001fed48 = v3286;

    // 0x18057d1c4: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x180331157 = 0x0;
    *(uint8_t*)0x180331156 = 0x0;
    *(uint8_t*)0x180331155 = 0x0;
    *(uint8_t*)0x180331154 = 0x0;
    *(uint8_t*)0x180331153 = 0xf3;
    *(uint8_t*)0x180331152 = 0x88;
    *(uint8_t*)0x180331151 = 0xa8;
    *(uint64_t*)0x180331150 = v3286;

    // 0x18057d1df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa2cc869aa9b448a7;

    // 0x18057d1e2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18057d1f3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa2cc869aa9b448a8;

    // 0x18057d227: cmp r15, r9
    *(bytes<0>*)<sym> = 0x888d417b82508356;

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
    *(uint8_t*)0x7fff001fed37 = 0x47;
    *(uint8_t*)0x7fff001fed36 = 0xd;
    *(uint8_t*)0x7fff001fed35 = 0xce;
    *(uint8_t*)0x7fff001fed34 = 0x3a;
    *(uint8_t*)0x7fff001fed33 = 0x1a;
    *(uint8_t*)0x7fff001fed32 = 0xe4;
    *(uint8_t*)0x7fff001fed31 = 0x11;
    *(uint64_t*)0x7fff001fed30 = v3538;

    // 0x18057d2ab: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xc4;
    *(uint8_t*)0x7fff001fed22 = 0x81;
    *(uint8_t*)0x7fff001fed21 = 0xe8;
    *(uint64_t*)0x7fff001fed20 = v3558;

    // 0x18057d2cc: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x18033115f = 0x0;
    *(uint8_t*)0x18033115e = 0x0;
    *(uint8_t*)0x18033115d = 0x0;
    *(uint8_t*)0x18033115c = 0x0;
    *(uint8_t*)0x18033115b = 0xc4;
    *(uint8_t*)0x18033115a = 0x81;
    *(uint8_t*)0x180331159 = 0xe8;
    *(uint64_t*)0x180331158 = v3593;

    // 0x18057d304: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t225;
    *(uint8_t*)0x7fff001fee0e = t226;
    *(uint8_t*)0x7fff001fee0d = t227;
    *(uint8_t*)0x7fff001fee0c = t228;
    *(uint8_t*)0x7fff001fee0b = t229;
    *(uint8_t*)0x7fff001fee0a = t230;
    *(uint8_t*)0x7fff001fee09 = t231;
    *(uint64_t*)0x7fff001fee08 = v3673;

    // 0x18057d3ff: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t232;
    *(uint8_t*)0x7fff001fee06 = t233;
    *(uint8_t*)0x7fff001fee05 = t234;
    *(uint8_t*)0x7fff001fee04 = t235;
    *(uint8_t*)0x7fff001fee03 = t236;
    *(uint8_t*)0x7fff001fee02 = t237;
    *(uint8_t*)0x7fff001fee01 = t238;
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
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xbe;
    *(uint8_t*)0x7fff001fed9d = 0x64;
    *(uint8_t*)0x7fff001fed9c = 0x64;
    *(uint8_t*)0x7fff001fed9b = 0x25;
    *(uint8_t*)0x7fff001fed9a = 0xe0;
    *(uint8_t*)0x7fff001fed99 = 0xfe;
    *(uint64_t*)0x7fff001fed98 = v2859;

    // 0x18057d827: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xb0;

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
    *(bytes<0>*)<sym> = 0xa436f9c8dda0002d;

    // 0x18057d920: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x5;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xd6;
    *(uint8_t*)0x7fff001fee04 = 0xad;
    *(uint8_t*)0x7fff001fee03 = 0x4b;
    *(uint8_t*)0x7fff001fee02 = 0x3c;
    *(uint8_t*)0x7fff001fee01 = 0xcd;
    *(uint64_t*)0x7fff001fee00 = v5505;

    // 0x18057d971: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x23;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0x9;
    *(uint8_t*)0x7fff001fed84 = 0x14;
    *(uint8_t*)0x7fff001fed83 = 0x94;
    *(uint8_t*)0x7fff001fed82 = 0x1c;
    *(uint8_t*)0x7fff001fed81 = 0x90;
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
    *(uint8_t*)0x7fff001fed97 = 0xc2;
    *(uint8_t*)0x7fff001fed96 = 0xb1;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0x59;
    *(uint8_t*)0x7fff001fed92 = 0x10;
    *(uint8_t*)0x7fff001fed91 = 0xc;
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
    *(uint8_t*)0x7fff001fee47 = 0x5;
    *(uint8_t*)0x7fff001fee46 = 0x73;
    *(uint8_t*)0x7fff001fee45 = 0xd6;
    *(uint8_t*)0x7fff001fee44 = 0xad;
    *(uint8_t*)0x7fff001fee43 = 0x4b;
    *(uint8_t*)0x7fff001fee42 = 0x3c;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v5871;

    // 0x18057da30: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t239;
    *(uint8_t*)0x7fff001fee7e = t240;
    *(uint8_t*)0x7fff001fee7d = t241;
    *(uint8_t*)0x7fff001fee7c = t242;
    *(uint8_t*)0x7fff001fee7b = t243;
    *(uint8_t*)0x7fff001fee7a = t244;
    *(uint8_t*)0x7fff001fee79 = t245;
    *(uint64_t*)0x7fff001fee78 = v5861;

    // 0x18057da6a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xf;
    *(uint8_t*)0x7fff001fedee = 0x40;
    *(uint8_t*)0x7fff001feded = 0x81;
    *(uint8_t*)0x7fff001fedec = 0x52;
    *(uint8_t*)0x7fff001fedeb = 0xec;
    *(uint8_t*)0x7fff001fedea = 0x90;
    *(uint8_t*)0x7fff001fede9 = 0x96;
    *(uint64_t*)0x7fff001fede8 = v5929;

    // 0x18057daa6: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x51;
    *(uint8_t*)0x7fff001fedf6 = 0x5f;
    *(uint8_t*)0x7fff001fedf5 = 0xcc;
    *(uint8_t*)0x7fff001fedf4 = 0x27;
    *(uint8_t*)0x7fff001fedf3 = 0x92;
    *(uint8_t*)0x7fff001fedf2 = 0xe0;
    *(uint8_t*)0x7fff001fedf1 = 0x77;
    *(uint64_t*)0x7fff001fedf0 = v5999;

    // 0x18057daf2: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t246;
    *(uint8_t*)0x7fff001feebe = t247;
    *(uint8_t*)0x7fff001feebd = t248;
    *(uint8_t*)0x7fff001feebc = t249;
    *(uint8_t*)0x7fff001feebb = t250;
    *(uint8_t*)0x7fff001feeba = t251;
    *(uint8_t*)0x7fff001feeb9 = t252;
    *(uint64_t*)0x7fff001feeb8 = v6131;

    // 0x18057db44: sub qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t253;
    *(uint8_t*)0x7fff001fedb6 = t254;
    *(uint8_t*)0x7fff001fedb5 = t255;
    *(uint8_t*)0x7fff001fedb4 = t256;
    *(uint8_t*)0x7fff001fedb3 = t257;
    *(uint8_t*)0x7fff001fedb2 = t258;
    *(uint8_t*)0x7fff001fedb1 = t259;
    *(uint64_t*)0x7fff001fedb0 = t51;

    // 0x18057db4b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x61;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0x4d;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0xfd;
    *(uint8_t*)0x7fff001fede2 = 0x77;
    *(uint8_t*)0x7fff001fede1 = 0x6c;
    *(uint64_t*)0x7fff001fede0 = v6241;

    // 0x18057dbf3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xf3;
    *(uint8_t*)0x7fff001feec2 = 0x88;
    *(uint8_t*)0x7fff001feec1 = 0xa8;
    *(uint64_t*)0x7fff001feec0 = v6505;

    // 0x18057dca2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t260;
    *(uint8_t*)0x7fff001fee0e = t261;
    *(uint8_t*)0x7fff001fee0d = t262;
    *(uint8_t*)0x7fff001fee0c = t263;
    *(uint8_t*)0x7fff001fee0b = t264;
    *(uint8_t*)0x7fff001fee0a = t265;
    *(uint8_t*)0x7fff001fee09 = t266;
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
    *(uint8_t*)0x7fff001feee7 = t267;
    *(uint8_t*)0x7fff001feee6 = t268;
    *(uint8_t*)0x7fff001feee5 = t269;
    *(uint8_t*)0x7fff001feee4 = t270;
    *(uint8_t*)0x7fff001feee3 = t271;
    *(uint8_t*)0x7fff001feee2 = t272;
    *(uint8_t*)0x7fff001feee1 = t273;
    *(uint64_t*)0x7fff001feee0 = v6826;

    // 0x18057dcfd: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t274;
    *(uint8_t*)0x7fff001fef0e = t275;
    *(uint8_t*)0x7fff001fef0d = t276;
    *(uint8_t*)0x7fff001fef0c = t277;
    *(uint8_t*)0x7fff001fef0b = t278;
    *(uint8_t*)0x7fff001fef0a = t279;
    *(uint8_t*)0x7fff001fef09 = t280;
    *(uint64_t*)0x7fff001fef08 = v6871;

    // 0x18057dd59: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t281;
    *(uint8_t*)0x7fff001fef36 = t282;
    *(uint8_t*)0x7fff001fef35 = t283;
    *(uint8_t*)0x7fff001fef34 = t284;
    *(uint8_t*)0x7fff001fef33 = t285;
    *(uint8_t*)0x7fff001fef32 = t286;
    *(uint8_t*)0x7fff001fef31 = t287;
    *(uint64_t*)0x7fff001fef30 = v6990;

    // 0x18057dd86: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xc4;
    *(uint8_t*)0x7fff001fefb2 = 0x81;
    *(uint8_t*)0x7fff001fefb1 = 0xe8;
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

    // 0x1803aa61c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa621;

    // 0x1803aa629: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa62e;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t288;
    *(uint8_t*)0x7fff001feff6 = t289;
    *(uint8_t*)0x7fff001feff5 = t290;
    *(uint8_t*)0x7fff001feff4 = t291;
    *(uint8_t*)0x7fff001feff3 = t292;
    *(uint8_t*)0x7fff001feff2 = t293;
    *(uint8_t*)0x7fff001feff1 = t294;
    *(uint64_t*)0x7fff001feff0 = v7225;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t295;
    *(uint8_t*)0x7fff001fefee = t296;
    *(uint8_t*)0x7fff001fefed = t297;
    *(uint8_t*)0x7fff001fefec = t298;
    *(uint8_t*)0x7fff001fefeb = t299;
    *(uint8_t*)0x7fff001fefea = t300;
    *(uint8_t*)0x7fff001fefe9 = t301;
    *(uint64_t*)0x7fff001fefe8 = v7183;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t302;
    *(uint8_t*)0x7fff001fefe6 = t303;
    *(uint8_t*)0x7fff001fefe5 = t304;
    *(uint8_t*)0x7fff001fefe4 = t305;
    *(uint8_t*)0x7fff001fefe3 = t306;
    *(uint8_t*)0x7fff001fefe2 = t307;
    *(uint8_t*)0x7fff001fefe1 = t308;
    *(uint64_t*)0x7fff001fefe0 = v7217;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7211;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t309;
```
