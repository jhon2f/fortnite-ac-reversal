# Devirtualized pseudocode — chain driver_1403dcada

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dcada` |
| seed | `0xf702cad80bdbcba7` |
| insns_emulated | `4000` |
| expected_insns | `7000` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14208ff45` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3710 |
| raw mem_writes | 1938 |
| stmts after lifting | 5648 |
| constant-only writes before fold | 4225 |
| constant-only writes after fold  | 4225 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 3011 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x7ffffffffffff
   rcx = 0xfff8000000000000
   rdx = 0x7ffffffffffff
   r12 = 0xffffffffffffffff
   r13 = 0x1
   rsp = 0x7fff001fead0
   rip = 0x14208ff49
```

## CSE common sub-expressions

```
    t1 = (v2876 * v2792)
    t2 = (v2878 - v2882)
    t3 = (v2913 + v2892)
    t4 = (v3147 + v2049)
    t5 = (v11315 ^ v11311)
    t6 = (v11317 * v11311)
    t7 = (v11328 >> 0x3c)
    t8 = (v11337 >> 0x20)
    t9 = (v11339 >> (zext<64>(extract<7:0>(v11330)) & 0x3f))
   t10 = (v11355 ^ v11353)
   t11 = (v11357 * v11353)
   t12 = (v11368 >> 0x3c)
   t13 = (v11377 >> 0x20)
   t14 = (v11379 >> (zext<64>(extract<7:0>(v11370)) & 0x3f))
   t15 = (v11346 ^ v11324)
   t16 = (v11386 ^ v11364)
   t17 = (v11407 * v11353)
   t18 = (v11400 * v11311)
   t19 = (v11418 ^ v11414)
   t20 = (v11429 ^ v11422)
   t21 = (v11440 ^ v11438)
   t22 = (v11442 * v11438)
   t23 = (v11453 >> 0x3c)
   t24 = (v11462 >> 0x20)
   t25 = (v11464 >> (zext<64>(extract<7:0>(v11455)) & 0x3f))
   t26 = (v11471 ^ v11449)
   t27 = (v11478 * v11438)
   t28 = (v11485 ^ v11414)
   t29 = (v11496 ^ v11489)
   t30 = (v11498 | v11431)
   t31 = concat(0x0, ((v11565 == 1) ? 0x1 : 0x0))
   t32 = (v11571 ^ v11569)
   t33 = (v11573 * v11569)
   t34 = (v11584 >> 0x3c)
   t35 = (v11593 >> 0x20)
   t36 = (v11595 >> (zext<64>(extract<7:0>(v11586)) & 0x3f))
   t37 = (v11602 ^ v11580)
   t38 = (v11609 * v11569)
   t39 = (v11616 ^ v11414)
   t40 = concat(0x0, ((v11635 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v11641)
   t42 = (v11313 ^ v11662)
   t43 = (v11664 * v11662)
   t44 = (v11675 >> 0x3c)
   t45 = (v11684 >> 0x20)
   t46 = (v11686 >> (zext<64>(extract<7:0>(v11677)) & 0x3f))
   t47 = (v11693 ^ v11671)
   t48 = (v11700 * v11662)
   t49 = (v11707 ^ v11414)
   t50 = (v11728 + v11720)
   t51 = (v11730 * v11649)
   t52 = (v11549 + v11738)
   t53 = (v11537 - v11742)
   t54 = (v11761 + v11769)
   t55 = (v11779 + v11787)
   t56 = (v11832 - v11824)
   t57 = concat(extract<63:8>(v11720), 0x0)
   t58 = concat(extract<63:8>(v11671), 0x1)
   t59 = (v12272 - v11824)
   t60 = (v12290 + v12282)
   t61 = (v12575 - v11824)
   t62 = (v12638 + v12630)
   t63 = (v12648 + v11742)
   t64 = (v12656 + v11787)
   t65 = (v12688 + v12680)
   t66 = (v12754 - v12761)
   t67 = (v12771 + v12763)
   t68 = (v12761 * v12787)
   t69 = (v18539 * v18541)
   t70 = (v18537 - v18543)
   t71 = (v18492 + v18547)
   t72 = (v18547 + v18405)
   t73 = (v18573 + v18563)
   t74 = (v18579 + v18563)
   t75 = (v18399 + v18599)
   t76 = -(v18599)
   t77 = (v18555 - v18633)
   t78 = (v18601 - v18633)
   t79 = (v18609 - v18633)
   t80 = (v18617 + v18633)
   t81 = (v18721 + v18713)
   t82 = (v18541 | v18456)
   t83 = (v18823 * v18805)
   t84 = (v18871 + v18825)
   t85 = (v18873 * v3299)
   t86 = extract<63:56>(v2048)
   t87 = extract<55:48>(v2048)
   t88 = extract<47:40>(v2048)
   t89 = extract<39:32>(v2048)
   t90 = extract<31:24>(v2048)
   t91 = extract<23:16>(v2048)
   t92 = extract<15:8>(v2048)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2057)
  t143 = extract<55:48>(v2057)
  t144 = extract<47:40>(v2057)
  t145 = extract<39:32>(v2057)
  t146 = extract<31:24>(v2057)
  t147 = extract<23:16>(v2057)
  t148 = extract<15:8>(v2057)
  t149 = extract<63:56>(v2403)
  t150 = extract<55:48>(v2403)
  t151 = extract<47:40>(v2403)
  t152 = extract<39:32>(v2403)
  t153 = extract<31:24>(v2403)
  t154 = extract<23:16>(v2403)
  t155 = extract<15:8>(v2403)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2792)
  t171 = extract<55:48>(v2792)
  t172 = extract<47:40>(v2792)
  t173 = extract<39:32>(v2792)
  t174 = extract<31:24>(v2792)
  t175 = extract<23:16>(v2792)
  t176 = extract<15:8>(v2792)
  t177 = extract<63:56>(v3151)
  t178 = extract<55:48>(v3151)
  t179 = extract<47:40>(v3151)
  t180 = extract<39:32>(v3151)
  t181 = extract<31:24>(v3151)
  t182 = extract<23:16>(v3151)
  t183 = extract<15:8>(v3151)
  t184 = extract<63:56>(v3299)
  t185 = extract<55:48>(v3299)
  t186 = extract<47:40>(v3299)
  t187 = extract<39:32>(v3299)
  t188 = extract<31:24>(v3299)
  t189 = extract<23:16>(v3299)
  t190 = extract<15:8>(v3299)
  t191 = extract<63:56>(v3338)
  t192 = extract<55:48>(v3338)
  t193 = extract<47:40>(v3338)
  t194 = extract<39:32>(v3338)
  t195 = extract<31:24>(v3338)
  t196 = extract<23:16>(v3338)
  t197 = extract<15:8>(v3338)
  t198 = extract<63:56>(v3351)
  t199 = extract<55:48>(v3351)
  t200 = extract<47:40>(v3351)
  t201 = extract<39:32>(v3351)
  t202 = extract<31:24>(v3351)
  t203 = extract<23:16>(v3351)
  t204 = extract<15:8>(v3351)
  t205 = extract<63:56>(v3364)
  t206 = extract<55:48>(v3364)
  t207 = extract<47:40>(v3364)
  t208 = extract<39:32>(v3364)
  t209 = extract<31:24>(v3364)
  t210 = extract<23:16>(v3364)
  t211 = extract<15:8>(v3364)
  t212 = extract<63:56>(v3377)
  t213 = extract<55:48>(v3377)
  t214 = extract<47:40>(v3377)
  t215 = extract<39:32>(v3377)
  t216 = extract<31:24>(v3377)
  t217 = extract<23:16>(v3377)
  t218 = extract<15:8>(v3377)
  t219 = (v11620 - v11627)
  t220 = (extract<31:0>(v11639) & extract<31:0>(v11567))
  t221 = extract<63:56>(v11642)
  t222 = extract<55:48>(v11642)
  t223 = extract<47:40>(v11642)
  t224 = extract<39:32>(v11642)
  t225 = extract<31:24>(v11641)
  t226 = extract<23:16>(v11641)
  t227 = extract<15:8>(v11641)
  t228 = extract<63:56>(v11742)
  t229 = extract<55:48>(v11742)
  t230 = extract<47:40>(v11742)
  t231 = extract<39:32>(v11742)
  t232 = extract<31:24>(v11742)
  t233 = extract<23:16>(v11742)
  t234 = extract<15:8>(v11742)
  t235 = extract<63:56>(v11787)
  t236 = extract<55:48>(v11787)
  t237 = extract<47:40>(v11787)
  t238 = extract<39:32>(v11787)
  t239 = extract<31:24>(v11787)
  t240 = extract<23:16>(v11787)
  t241 = extract<15:8>(v11787)
  t242 = extract<63:56>(v12733)
  t243 = extract<55:48>(v12733)
  t244 = extract<47:40>(v12733)
  t245 = extract<39:32>(v12733)
  t246 = extract<31:24>(v12733)
  t247 = extract<23:16>(v12733)
  t248 = extract<15:8>(v12733)
  t249 = extract<63:56>(v12805)
  t250 = extract<55:48>(v12805)
  t251 = extract<47:40>(v12805)
  t252 = extract<39:32>(v12805)
  t253 = extract<31:24>(v12805)
  t254 = extract<23:16>(v12805)
  t255 = extract<15:8>(v12805)
  t256 = extract<63:56>(v18737)
  t257 = extract<55:48>(v18737)
  t258 = extract<47:40>(v18737)
  t259 = extract<39:32>(v18737)
  t260 = extract<31:24>(v18737)
  t261 = extract<23:16>(v18737)
  t262 = extract<15:8>(v18737)
  t263 = extract<63:56>(v18805)
  t264 = extract<55:48>(v18805)
  t265 = extract<47:40>(v18805)
  t266 = extract<39:32>(v18805)
  t267 = extract<31:24>(v18805)
  t268 = extract<23:16>(v18805)
  t269 = extract<15:8>(v18805)
  t270 = extract<63:56>(v18881)
  t271 = extract<55:48>(v18881)
  t272 = extract<47:40>(v18881)
  t273 = extract<39:32>(v18881)
  t274 = extract<31:24>(v18881)
  t275 = extract<23:16>(v18881)
  t276 = extract<15:8>(v18881)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ba30e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14208c10b: mov rbp, rsp
    rbp = v2770;

    // 0x14208c10e: sub rsp, 0x360
    rsp = 0x7fff001fead0;

    // 0x14208c115: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14208c121: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14208c130: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14208c160: mov r9, rdi
    r9 = v2862;

    // 0x14208c183: imul rcx, r8
    rcx = t1;

    // 0x14208c18e: sub rcx, r10
    rcx = t2;

    // 0x14208c191: add rcx, rdx
    rcx = v2884;

    // 0x14208c194: mov rdi, rdx
    rdi = v2870;

    // 0x14208c1b1: mov rdx, r9
    rdx = v2864;

    // 0x14208c1b4: mov rbx, r9
    rbx = v2864;

    // 0x14208c1bf: add rax, rcx
    rax = t3;

    // 0x14208c1d6: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14208c1fd: mov r11, rdi
    r11 = v2900;

    // 0x14208c200: mov r9, rdi
    r9 = v2900;

    // 0x14208c203: xor r9, r8
    r9 = v3007;

    // 0x14208c20a: mov rcx, r9
    rcx = v3020;

    // 0x14208c211: mov rdi, r9
    rdi = v3020;

    // 0x14208c240: mov r8, r11
    r8 = v3009;

    // 0x14208c243: xor r8, rsi
    r8 = v3081;

    // 0x14208c24a: mov rcx, r8
    rcx = v3092;

    // 0x14208c251: mov r9, r8
    r9 = v3092;

    // 0x14208c262: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14208c27f: add rsi, qword ptr [r12 + 0x170]
    rsi = t4;

    // 0x14208c295: mov r14, r9
    r14 = v3128;

    // 0x14208c2b3: mov r9, r11
    r9 = v3009;

    // 0x14208c2bd: xor r9, rdi
    r9 = v3196;

    // 0x14208c2c4: mov rcx, r9
    rcx = v3218;

    // 0x14208c2cb: mov r8, r9
    r8 = v3218;

    // 0x14208c2d5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14208c304: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14208c328: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14208c337: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14208c346: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14208c355: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14208c38b: movdqu xmm0, xmmword ptr [rdx + r10]
    zmm0 = 0x0;

    // 0x14208c3bf: mov rdi, r11
    rdi = v3009;

    // 0x14208c3c2: xor rdi, rdx
    rdi = v3451;

    // 0x14208c3c9: mov rcx, rdi
    rcx = v3462;

    // 0x14208c3d0: mov r8, rdi
    r8 = v3462;

    // 0x14208c400: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x14208c40f: mov r11, r13
    r11 = v3407;

    // 0x14208c412: mov rcx, r13
    rcx = v3407;

    // 0x14208c423: mov rsi, r10
    rsi = v3585;

    // 0x14208c434: mov rax, r13
    rax = v3407;

    // 0x14208c43b: mov rdi, r10
    rdi = v3585;

    // 0x14208c46e: mov r12, rcx
    r12 = v3725;

    // 0x14208c479: mov r9, r15
    r9 = v3405;

    // 0x14208c4e6: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x14208c4eb: mov rcx, rbx
    rcx = v3403;

    // 0x14208c4f7: mov rax, r15
    rax = v3943;

    // 0x14208c51e: mov rcx, rbx
    rcx = v3403;

    // 0x14208c521: mov r14, rbx
    r14 = v3403;

    // 0x14208c528: mov rsi, r15
    rsi = v3943;

    // 0x14208c55d: mov rcx, r13
    rcx = v4121;

    // 0x14208c564: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3390;

    // 0x14208c56b: mov rax, rbx
    rax = v4132;

    // 0x14208c587: mov rcx, r15
    rcx = v3943;

    // 0x14208c599: mov rcx, r15
    rcx = v3943;

    // 0x14208c5a7: mov rcx, r13
    rcx = v4121;

    // 0x14208c5ae: mov rdx, rbx
    rdx = v4132;

    // 0x14208c5dd: mov rdx, r12
    rdx = v3729;

    // 0x14208c5e4: mov rcx, r9
    rcx = v3747;

    // 0x14208c5f2: mov rdx, rdi
    rdx = v4365;

    // 0x14208c5f9: or r8, rdx
    r8 = v4369;

    // 0x14208c603: mov rdx, r12
    rdx = v3729;

    // 0x14208c60a: mov rsi, r9
    rsi = v3747;

    // 0x14208c64d: or r8, rax
    r8 = v4498;

    // 0x14208c658: mov rax, rdi
    rax = v4531;

    // 0x14208c66c: or r8, rax
    r8 = v4535;

    // 0x14208c6c4: or r8, rax
    r8 = v4689;

    // 0x14208c6d7: mov rcx, rdx
    rcx = v4738;

    // 0x14208c6da: mov rsi, rdx
    rsi = v4738;

    // 0x14208c6ee: or r8, rcx
    r8 = v4744;

    // 0x14208c6fe: mov rcx, rbx
    rcx = v4132;

    // 0x14208c705: mov rdx, r15
    rdx = v3943;

    // 0x14208c710: mov rdx, r13
    rdx = v4121;

    // 0x14208c74a: or r8, rax
    r8 = v4907;

    // 0x14208c74d: mov rcx, r12
    rcx = v3729;

    // 0x14208c754: mov rax, r9
    rax = v3747;

    // 0x14208c760: mov rcx, rsi
    rcx = v4956;

    // 0x14208c774: or r8, rcx
    r8 = v4960;

    // 0x14208c777: mov rcx, r10
    rcx = v3585;

    // 0x14208c789: mov rcx, r10
    rcx = v3585;

    // 0x14208c794: mov rcx, r12
    rcx = v3729;

    // 0x14208c79b: mov rdx, r9
    rdx = v3747;

    // 0x14208c7d2: mov rcx, r8
    rcx = v4976;

    // 0x14208c7d8: or rcx, rax
    rcx = v5127;

    // 0x14208c7e5: mov rdx, rcx
    rdx = v5145;

    // 0x14208c7e8: mov r8, rcx
    r8 = v5145;

    // 0x14208c7f2: xor rdx, rax
    rdx = v5152;

    // 0x14208c7f9: mov rcx, rdx
    rcx = v5176;

    // 0x14208c800: mov rsi, rdx
    rsi = v5176;

    // 0x14208c811: mov rdi, rsi
    rdi = v5212;

    // 0x14208c825: mov rdx, r8
    rdx = v5156;

    // 0x14208c828: xor rdx, rax
    rdx = v5229;

    // 0x14208c82f: mov rcx, rdx
    rcx = v5240;

    // 0x14208c836: mov rsi, rdx
    rsi = v5240;

    // 0x14208c862: mov rax, rbx
    rax = v4132;

    // 0x14208c86e: mov rsi, r13
    rsi = v4121;

    // 0x14208c87f: mov rcx, rbx
    rcx = v4132;

    // 0x14208c886: mov rdi, r13
    rdi = v4121;

    // 0x14208c8a3: mov rdi, rbx
    rdi = v4132;

    // 0x14208c99d: mov rsi, r14
    rsi = v4017;

    // 0x14208c9ab: mov rax, r15
    rax = v3943;

    // 0x14208c9fe: mov rbx, r12
    rbx = v3729;

    // 0x14208ca01: mov rsi, r12
    rsi = v3729;

    // 0x14208ca08: mov rax, r9
    rax = v3747;

    // 0x14208ca16: mov rsi, rcx
    rsi = v6076;

    // 0x14208ca1d: or rdx, rsi
    rdx = v6080;

    // 0x14208ca20: mov r14, r10
    r14 = v3585;

    // 0x14208ca23: mov rsi, r10
    rsi = v3585;

    // 0x14208ca35: mov rsi, r10
    rsi = v3585;

    // 0x14208ca43: mov rsi, r12
    rsi = v3729;

    // 0x14208ca4a: mov rdi, r9
    rdi = v3747;

    // 0x14208ca4d: mov r12, r9
    r12 = v3747;

    // 0x14208ca89: or rdx, rax
    rdx = v6242;

    // 0x14208ca8c: mov rsi, rbx
    rsi = v6048;

    // 0x14208ca93: mov rdi, r9
    rdi = v3747;

    // 0x14208caa3: mov rsi, r9
    rsi = v6293;

    // 0x14208cab7: or rdx, rsi
    rdx = v6297;

    // 0x14208caba: mov rsi, r10
    rsi = v3585;

    // 0x14208cacf: mov r15, rbx
    r15 = v6048;

    // 0x14208cad6: mov rax, r12
    rax = v6162;

    // 0x14208cb16: or rdx, rax
    rdx = v6447;

    // 0x14208cb19: mov rax, r11
    rax = v3565;

    // 0x14208cb28: mov rax, rdi
    rax = v6489;

    // 0x14208cb3c: or rdx, rax
    rdx = v6493;

    // 0x14208cb49: mov rax, r11
    rax = v3565;

    // 0x14208cb84: or rdx, rax
    rdx = v6618;

    // 0x14208cb87: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v4017;

    // 0x14208cb9a: mov rax, rcx
    rax = v6660;

    // 0x14208cbae: or rdx, rax
    rdx = v6664;

    // 0x14208cbe4: mov rcx, rdx
    rcx = v6680;

    // 0x14208cbf4: or rcx, rax
    rcx = v6782;

    // 0x14208cc01: mov rdx, rcx
    rdx = v6800;

    // 0x14208cc04: mov rdi, rcx
    rdi = v6800;

    // 0x14208cc07: xor rdx, rax
    rdx = v6807;

    // 0x14208cc0e: mov rcx, rdx
    rcx = v6820;

    // 0x14208cc15: mov rsi, rdx
    rsi = v6820;

    // 0x14208cc22: mov r8, rsi
    r8 = v6849;

    // 0x14208cc2f: mov rsi, rdi
    rsi = v6811;

    // 0x14208cc32: mov r9, rdi
    r9 = v6811;

    // 0x14208cc39: xor rsi, rdx
    rsi = v6858;

    // 0x14208cc40: mov rcx, rsi
    rcx = v6882;

    // 0x14208cc47: mov rdi, rsi
    rdi = v6882;

    // 0x14208cc85: mov rdx, r9
    rdx = v6862;

    // 0x14208cc88: xor rdx, rax
    rdx = v6970;

    // 0x14208cc8f: mov rcx, rdx
    rcx = v6981;

    // 0x14208cc96: mov rsi, rdx
    rsi = v6981;

    // 0x14208ccd5: mov rdi, rbx
    rdi = v6048;

    // 0x14208ccf4: mov rax, r14
    rax = v6094;

    // 0x14208cd1d: mov r12, qword ptr [rbp - 0x100]
    r12 = v3943;

    // 0x14208cd2f: mov r8, r15
    r8 = v6641;

    // 0x14208cdc5: mov rdx, r8
    rdx = v7245;

    // 0x14208cdfa: mov rdx, r11
    rdx = v3565;

    // 0x14208ce01: mov rax, qword ptr [rbp - 0x158]
    rax = v4985;

    // 0x14208ce21: mov rdx, r11
    rdx = v3565;

    // 0x14208ce5d: mov rdx, rax
    rdx = v7747;

    // 0x14208ce64: or r9, rdx
    r9 = v7751;

    // 0x14208ceb4: or r9, rdx
    r9 = v7878;

    // 0x14208ceb7: mov rdx, r13
    rdx = v4121;

    // 0x14208cebe: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3390;

    // 0x14208cec5: mov r10, rdi
    r10 = v7910;

    // 0x14208ced2: mov rdx, rax
    rdx = v7929;

    // 0x14208cee6: or r9, rdx
    r9 = v7933;

    // 0x14208cef0: mov rdx, r13
    rdx = v4121;

    // 0x14208cefb: mov rsi, rdi
    rsi = v7910;

    // 0x14208cf3a: or r9, rdx
    r9 = v8064;

    // 0x14208cf3d: mov rdx, r11
    rdx = v3565;

    // 0x14208cf44: mov rax, qword ptr [rbp - 0x140]
    rax = v6098;

    // 0x14208cf50: mov rsi, rax
    rsi = v8106;

    // 0x14208cf64: or r9, rsi
    r9 = v8110;

    // 0x14208cf6c: mov rsi, r11
    rsi = v3565;

    // 0x14208cf76: mov rbx, qword ptr [rbp - 0x138]
    rbx = v6133;

    // 0x14208cfac: or r9, rdx
    r9 = v8230;

    // 0x14208cfba: mov rdx, rax
    rdx = v8270;

    // 0x14208cfce: or r9, rdx
    r9 = v8274;

    // 0x14208cfd6: mov rdx, r11
    rdx = v3565;

    // 0x14208d012: or r9, rax
    r9 = v8392;

    // 0x14208d01f: mov rdx, r9
    rdx = v8408;

    // 0x14208d022: xor rdx, rax
    rdx = v8415;

    // 0x14208d029: mov rcx, rdx
    rcx = v8426;

    // 0x14208d030: mov rsi, rdx
    rsi = v8426;

    // 0x14208d041: mov rbx, rsi
    rbx = v8462;

    // 0x14208d052: mov rdx, r9
    rdx = v8408;

    // 0x14208d055: xor rdx, rax
    rdx = v8479;

    // 0x14208d05c: mov rcx, rdx
    rcx = v8490;

    // 0x14208d063: mov rsi, rdx
    rsi = v8490;

    // 0x14208d08c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4180;

    // 0x14208d097: mov rcx, r8
    rcx = v7245;

    // 0x14208d0a6: mov rdx, r8
    rdx = v7245;

    // 0x14208d0a9: mov rbx, r8
    rbx = v7245;

    // 0x14208d0b3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4215;

    // 0x14208d0bf: mov rdx, rsi
    rdx = v8583;

    // 0x14208d0cf: mov rdx, rcx
    rdx = v8675;

    // 0x14208d135: mov rcx, rbx
    rcx = v8608;

    // 0x14208d13c: mov rax, r12
    rax = v7225;

    // 0x14208d15c: mov rcx, rbx
    rcx = v8608;

    // 0x14208d163: mov rsi, r12
    rsi = v7225;

    // 0x14208d197: mov rcx, rbx
    rcx = v8608;

    // 0x14208d1ed: mov rcx, r13
    rcx = v4121;

    // 0x14208d1f4: mov rax, rdi
    rax = v7910;

    // 0x14208d200: mov rcx, rdx
    rcx = v9207;

    // 0x14208d207: or r14, rcx
    r14 = v9211;

    // 0x14208d24b: or r14, rax
    r14 = v9325;

    // 0x14208d25e: mov rdx, rsi
    rdx = v9369;

    // 0x14208d272: or r14, rdx
    r14 = v9373;

    // 0x14208d2af: or r14, rax
    r14 = v9500;

    // 0x14208d2c6: mov rax, rdx
    rax = v9542;

    // 0x14208d2d0: or r14, rax
    r14 = v9546;

    // 0x14208d319: or r14, rax
    r14 = v9678;

    // 0x14208d31c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6048;

    // 0x14208d325: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6162;

    // 0x14208d331: mov rax, rcx
    rax = v9706;

    // 0x14208d345: or r14, rax
    r14 = v9710;

    // 0x14208d389: or r14, rax
    r14 = v9844;

    // 0x14208d396: mov rdx, r14
    rdx = v9851;

    // 0x14208d399: xor rdx, rax
    rdx = v9858;

    // 0x14208d3a0: mov rcx, rdx
    rcx = v9869;

    // 0x14208d3a7: mov rsi, rdx
    rsi = v9869;

    // 0x14208d3b4: mov rdi, rsi
    rdi = v9898;

    // 0x14208d3c1: mov rsi, r14
    rsi = v9851;

    // 0x14208d3c4: xor rsi, rdx
    rsi = v9907;

    // 0x14208d3cb: mov rcx, rsi
    rcx = v9918;

    // 0x14208d3d2: mov r10, rsi
    r10 = v9918;

    // 0x14208d3ea: mov rbx, rdi
    rbx = v9947;

    // 0x14208d40c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5145;

    // 0x14208d413: mov rdx, rdi
    rdx = v9999;

    // 0x14208d416: xor rdx, rax
    rdx = v9997;

    // 0x14208d41d: mov rcx, rdx
    rcx = v10010;

    // 0x14208d424: mov rsi, rdx
    rsi = v10010;

    // 0x14208d435: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5212;

    // 0x14208d464: mov rdx, rdi
    rdx = v9999;

    // 0x14208d467: xor rdx, rax
    rdx = v10087;

    // 0x14208d46e: mov rcx, rdx
    rcx = v10098;

    // 0x14208d475: mov rsi, rdx
    rsi = v10098;

    // 0x14208d4ae: mov rax, qword ptr [rbp - 0x80]
    rax = v6811;

    // 0x14208d4b2: xor rax, rsi
    rax = v10173;

    // 0x14208d4b9: mov rcx, rax
    rcx = v10184;

    // 0x14208d4c0: mov rdx, rax
    rdx = v10184;

    // 0x14208d4fa: mov rdx, r14
    rdx = v9851;

    // 0x14208d4fd: xor rdx, rax
    rdx = v10259;

    // 0x14208d504: mov rcx, rdx
    rcx = v10270;

    // 0x14208d50b: mov rsi, rdx
    rsi = v10270;

    // 0x14208d51c: mov r8, rbx
    r8 = v9969;

    // 0x14208d548: mov rdx, r9
    rdx = v8408;

    // 0x14208d54b: xor rdx, rax
    rdx = v10346;

    // 0x14208d552: mov rcx, rdx
    rcx = v10357;

    // 0x14208d559: mov rsi, rdx
    rsi = v10357;

    // 0x14208d560: shr rsi, cl
    rsi = v10372;

    // 0x14208d56a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8462;

    // 0x14208d583: mov r12, rcx
    r12 = v10423;

    // 0x14208d594: mov rdx, r9
    rdx = v8408;

    // 0x14208d597: xor rdx, rax
    rdx = v10438;

    // 0x14208d59e: mov rcx, rdx
    rcx = v10449;

    // 0x14208d5a5: mov rsi, rdx
    rsi = v10449;

    // 0x14208d5d8: mov rdx, r14
    rdx = v9851;

    // 0x14208d5db: xor rdx, rax
    rdx = v10522;

    // 0x14208d5e2: mov rcx, rdx
    rcx = v10533;

    // 0x14208d5e9: mov rsi, rdx
    rsi = v10533;

    // 0x14208d61e: mov rax, qword ptr [rbp - 0x50]
    rax = v2968;

    // 0x14208d673: or rax, qword ptr [rbp - 0x1e0]
    rax = v10725;

    // 0x14208d67a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3051;

    // 0x14208d681: imul rdx, rax
    rdx = v10739;

    // 0x14208d688: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2864;

    // 0x14208d6a4: mov r10, r8
    r10 = v10759;

    // 0x14208d6be: or rcx, r10
    rcx = v10774;

    // 0x14208d6c1: mov r10, r8
    r10 = v10759;

    // 0x14208d6e4: or rdx, rcx
    rdx = v10863;

    // 0x14208d6f1: imul rcx, rax
    rcx = v10888;

    // 0x14208d6f5: mov r11, rcx
    r11 = v10896;

    // 0x14208d70c: mov r10, rcx
    r10 = v10910;

    // 0x14208d70f: mov rbx, rcx
    rbx = v10910;

    // 0x14208d712: xor r10, rax
    r10 = v10912;

    // 0x14208d719: mov rcx, r10
    rcx = v10925;

    // 0x14208d720: mov rdi, r10
    rdi = v10925;

    // 0x14208d72d: mov r15, r11
    r15 = v10954;

    // 0x14208d737: mov r12, rdi
    r12 = v10971;

    // 0x14208d744: mov rdi, rbx
    rdi = v10916;

    // 0x14208d747: mov r10, rbx
    r10 = v10916;

    // 0x14208d74a: xor r10, rdx
    r10 = v10977;

    // 0x14208d751: mov rcx, r10
    rcx = v10990;

    // 0x14208d758: mov rax, r10
    rax = v10990;

    // 0x14208d76f: xor rbx, r11
    rbx = v11026;

    // 0x14208d776: mov rcx, rbx
    rcx = v11035;

    // 0x14208d77d: mov r10, rbx
    r10 = v11035;

    // 0x14208d79f: mov r11, rdi
    r11 = v10979;

    // 0x14208d7a2: mov r13, rdi
    r13 = v10979;

    // 0x14208d7a9: xor r11, rdx
    r11 = v11086;

    // 0x14208d7b0: mov rcx, r11
    rcx = v11110;

    // 0x14208d7b7: mov rbx, r11
    rbx = v11110;

    // 0x14208d7f5: or rdi, rcx
    rdi = v11141;

    // 0x14208d80c: mov r11, r13
    r11 = v11090;

    // 0x14208d80f: xor r11, r10
    r11 = v11224;

    // 0x14208d816: mov rcx, r11
    rcx = v11235;

    // 0x14208d81d: mov rbx, r11
    rbx = v11235;

    // 0x14208d855: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3338;

    // 0x14208d85c: mov r11, rsi
    r11 = v11313;

    // 0x14208d85f: xor r11, r13
    r11 = t5;

    // 0x14208d862: imul r11, r13
    r11 = t6;

    // 0x14208d866: mov rcx, r11
    rcx = v11324;

    // 0x14208d869: shr rcx, 0x3c
    rcx = t7;

    // 0x14208d86d: mov r10, r11
    r10 = v11324;

    // 0x14208d870: shr r10, 0x20
    r10 = t8;

    // 0x14208d874: shr r10, cl
    r10 = t9;

    // 0x14208d881: mov r15, rsi
    r15 = v11313;

    // 0x14208d884: xor r15, rbx
    r15 = t10;

    // 0x14208d887: imul r15, rbx
    r15 = t11;

    // 0x14208d88b: mov rcx, r15
    rcx = v11364;

    // 0x14208d88e: shr rcx, 0x3c
    rcx = t12;

    // 0x14208d892: mov rax, r15
    rax = v11364;

    // 0x14208d895: shr rax, 0x20
    rax = t13;

    // 0x14208d899: shr rax, cl
    rax = t14;

    // 0x14208d89e: xor r10, r11
    r10 = t15;

    // 0x14208d8a1: xor rax, r15
    rax = t16;

    // 0x14208d8a4: imul rax, rbx
    rax = t17;

    // 0x14208d8a8: imul r10, r13
    r10 = t18;

    // 0x14208d8ac: xor r10, rax
    r10 = t19;

    // 0x14208d8b9: xor rbx, r10
    rbx = t20;

    // 0x14208d8c6: mov r10, rsi
    r10 = v11313;

    // 0x14208d8c9: xor r10, rdx
    r10 = t21;

    // 0x14208d8cc: imul r10, rdx
    r10 = t22;

    // 0x14208d8d0: mov rcx, r10
    rcx = v11449;

    // 0x14208d8d3: shr rcx, 0x3c
    rcx = t23;

    // 0x14208d8d7: mov r11, r10
    r11 = v11449;

    // 0x14208d8da: shr r11, 0x20
    r11 = t24;

    // 0x14208d8de: shr r11, cl
    r11 = t25;

    // 0x14208d8e1: xor r11, r10
    r11 = t26;

    // 0x14208d8e4: imul r11, rdx
    r11 = t27;

    // 0x14208d8e8: xor r11, rax
    r11 = t28;

    // 0x14208d8f5: xor rcx, r11
    rcx = t29;

    // 0x14208d902: mov r15, r12
    r15 = v11190;

    // 0x14208d917: imul r10, rdi
    r10 = v11520;

    // 0x14208d92c: imul rdx, rdi
    rdx = v11547;

    // 0x14208d933: or rcx, rbx
    rcx = t30;

    // 0x14208d936: sete r11b
    r11 = t31;

    // 0x14208d944: mov r12, rsi
    r12 = v11313;

    // 0x14208d947: xor r12, rbx
    r12 = t32;

    // 0x14208d94a: imul r12, rbx
    r12 = t33;

    // 0x14208d94e: mov rcx, r12
    rcx = v11580;

    // 0x14208d951: shr rcx, 0x3c
    rcx = t34;

    // 0x14208d955: mov r13, r12
    r13 = v11580;

    // 0x14208d958: shr r13, 0x20
    r13 = t35;

    // 0x14208d95c: shr r13, cl
    r13 = t36;

    // 0x14208d95f: xor r13, r12
    r13 = t37;

    // 0x14208d962: imul r13, rbx
    r13 = t38;

    // 0x14208d966: xor r13, rax
    r13 = t39;

    // 0x14208d97b: sete cl
    rcx = t40;

    // 0x14208d97e: and ecx, r11d
    rcx = t41;

    // 0x14208d981: mov r12, rcx
    r12 = v11642;

    // 0x14208d995: xor rsi, r11
    rsi = t42;

    // 0x14208d998: imul rsi, r11
    rsi = t43;

    // 0x14208d99c: mov rcx, rsi
    rcx = v11671;

    // 0x14208d99f: shr rcx, 0x3c
    rcx = t44;

    // 0x14208d9a3: mov rbx, rsi
    rbx = v11671;

    // 0x14208d9a6: shr rbx, 0x20
    rbx = t45;

    // 0x14208d9aa: shr rbx, cl
    rbx = t46;

    // 0x14208d9ad: xor rbx, rsi
    rbx = t47;

    // 0x14208d9b0: imul rbx, r11
    rbx = t48;

    // 0x14208d9b4: xor rbx, rax
    rbx = t49;

    // 0x14208d9bb: sub rbx, rcx
    rbx = v11711;

    // 0x14208d9c8: add rdi, rbx
    rdi = t50;

    // 0x14208d9cb: imul rdi, r12
    rdi = t51;

    // 0x14208d9cf: add rdx, rdi
    rdx = t52;

    // 0x14208d9d9: sub r15, rdx
    r15 = t53;

    // 0x14208d9e6: add r15, rax
    r15 = t54;

    // 0x14208d9e9: add rdi, rcx
    rdi = v11738;

    // 0x14208d9ec: imul r15, qword ptr [rbp - 0x90]
    r15 = v11771;

    // 0x14208d9fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2818;

    // 0x14208d9ff: mov rax, qword ptr [rbp - 0x28]
    rax = v2864;

    // 0x14208da0c: add rdi, r15
    rdi = t55;

    // 0x14208da19: sub rdx, rdi
    rdx = t56;

    // 0x14208da20: mov r15, rdx
    r15 = v11842;

    // 0x14208da32: sete bl
    rbx = t57;

    // 0x14208da3f: mov r12, r8
    r12 = v10759;

    // 0x14208da42: xor r12, r11
    r12 = v11869;

    // 0x14208da49: mov rcx, r12
    rcx = v11880;

    // 0x14208da50: mov rdx, r12
    rdx = v11880;

    // 0x14208da57: shr rdx, cl
    rdx = v11895;

    // 0x14208da6b: mov r12, r8
    r12 = v10759;

    // 0x14208da6e: xor r12, r11
    r12 = v11920;

    // 0x14208da75: mov rcx, r12
    rcx = v11931;

    // 0x14208da7c: mov r13, r12
    r13 = v11931;

    // 0x14208daae: setne sil
    rsi = t58;

    // 0x14208dac0: mov rbx, r8
    rbx = v10759;

    // 0x14208dac3: xor rbx, r11
    rbx = v12024;

    // 0x14208daca: mov rcx, rbx
    rcx = v12035;

    // 0x14208dad1: mov r12, rbx
    r12 = v12035;

    // 0x14208db0e: xor r8, r11
    r8 = v12118;

    // 0x14208db15: mov rcx, r8
    rcx = v12127;

    // 0x14208db1c: mov r12, r8
    r12 = v12127;

    // 0x14208db55: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3009;

    // 0x14208db5c: xor rsi, rdx
    rsi = v12203;

    // 0x14208db63: mov rcx, rsi
    rcx = v12214;

    // 0x14208db6a: mov rax, rsi
    rax = v12214;

    // 0x14208db89: mov rcx, rax
    rcx = v12254;

    // 0x14208db8c: sub rcx, rdi
    rcx = t59;

    // 0x14208db8f: sub rcx, r15
    rcx = v12274;

    // 0x14208db9c: add rdx, rcx
    rdx = t60;

    // 0x14208dba9: mov rax, qword ptr [rbp - 0xa8]
    rax = v5145;

    // 0x14208dbb0: xor rax, rsi
    rax = v12300;

    // 0x14208dbb7: mov rcx, rax
    rcx = v12311;

    // 0x14208dbbe: mov r13, rax
    r13 = v12311;

    // 0x14208dbd9: mov r11, qword ptr [rbp - 0x80]
    r11 = v6811;

    // 0x14208dbdd: xor r11, r15
    r11 = v12351;

    // 0x14208dbe4: mov rcx, r11
    rcx = v12362;

    // 0x14208dbeb: mov r8, r11
    r8 = v12362;

    // 0x14208dc06: xor r9, rax
    r9 = v12398;

    // 0x14208dc0d: mov rcx, r9
    rcx = v12407;

    // 0x14208dc14: mov rsi, r9
    rsi = v12407;

    // 0x14208dc36: xor r14, rax
    r14 = v12458;

    // 0x14208dc3d: mov rcx, r14
    rcx = v12467;

    // 0x14208dc44: mov r9, r14
    r9 = v12467;

    // 0x14208dc7d: mov rsi, r9
    rsi = v12556;

    // 0x14208dc80: sub rsi, rdi
    rsi = t61;

    // 0x14208dc93: mov rdi, rcx
    rdi = v12596;

    // 0x14208dc9a: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v11842;

    // 0x14208dca1: sub rsi, r8
    rsi = v12577;

    // 0x14208dca4: sub rsi, rdx
    rsi = v12622;

    // 0x14208dcb1: add rcx, rsi
    rcx = t62;

    // 0x14208dcbb: add r10, qword ptr [rbp - 0x200]
    r10 = t63;

    // 0x14208dcc2: add r10, qword ptr [rbp - 0x1f8]
    r10 = t64;

    // 0x14208dcc9: add r10, r8
    r10 = v12664;

    // 0x14208dccc: add r10, rdx
    r10 = v12672;

    // 0x14208dcd9: add rdx, r10
    rdx = t65;

    // 0x14208dcf1: mov r8, rsi
    r8 = v12709;

    // 0x14208dcf8: add rdx, rcx
    rdx = v12690;

    // 0x14208dd10: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2792;

    // 0x14208dd17: sub rcx, rsi
    rcx = t66;

    // 0x14208dd24: add rdx, rcx
    rdx = t67;

    // 0x14208dd2b: lea rcx, [rdx + rsi]
    rcx = v12761;

    // 0x14208dd39: imul rsi, rdi
    rsi = t68;

    // 0x14208dd3d: sub rsi, rdx
    rsi = v12789;

    // 0x14208dd44: add rsi, rcx
    rsi = v12785;

    // 0x14208dd4e: mov rcx, qword ptr [rbp - 0x230]
    rcx = v4676;

    // 0x14208dd73: mov r8, rdx
    r8 = v12855;

    // 0x14208dd76: xor r8, rdi
    r8 = v12857;

    // 0x14208dd7d: mov rcx, r8
    rcx = v12868;

    // 0x14208dd84: mov rsi, r8
    rsi = v12868;

    // 0x14208dda6: mov r8, rdx
    r8 = v12855;

    // 0x14208dda9: xor r8, rdi
    r8 = v12917;

    // 0x14208ddb0: mov rcx, r8
    rcx = v12928;

    // 0x14208ddb7: mov rax, r8
    rax = v12928;

    // 0x14208ddd5: mov r9, rdx
    r9 = v12855;

    // 0x14208ddd8: xor r9, r8
    r9 = v12975;

    // 0x14208dddf: mov rcx, r9
    rcx = v12986;

    // 0x14208dde6: mov rdi, r9
    rdi = v12986;

    // 0x14208de11: xor rdx, rsi
    rdx = v13042;

    // 0x14208de18: mov rcx, rdx
    rcx = v13051;

    // 0x14208de1f: mov r8, rdx
    r8 = v13051;

    // 0x14208de36: or rcx, r10
    rcx = v13017;

    // 0x14208de50: or rax, rcx
    rax = v13089;

    // 0x14208de72: mov r9, rdx
    r9 = v13149;

    // 0x14208de75: xor r9, r8
    r9 = v13151;

    // 0x14208de7c: mov rcx, r9
    rcx = v13162;

    // 0x14208de83: mov rdi, r9
    rdi = v13162;

    // 0x14208de97: mov r11, rdx
    r11 = v13149;

    // 0x14208de9a: xor r11, r10
    r11 = v13191;

    // 0x14208dea1: mov rcx, r11
    rcx = v13202;

    // 0x14208dea8: mov rsi, r11
    rsi = v13202;

    // 0x14208deda: mov r9, rdx
    r9 = v13149;

    // 0x14208dedd: xor r9, rdi
    r9 = v13269;

    // 0x14208dee4: mov rcx, r9
    rcx = v13280;

    // 0x14208deeb: mov r10, r9
    r10 = v13280;

    // 0x14208df0c: or rdi, r8
    rdi = v13262;

    // 0x14208df19: xor rdx, r8
    rdx = v13343;

    // 0x14208df20: mov rcx, rdx
    rcx = v13352;

    // 0x14208df27: mov r9, rdx
    r9 = v13352;

    // 0x14208df4c: or rcx, rdi
    rcx = v13336;

    // 0x14208df78: mov rdx, rax
    rdx = v13466;

    // 0x14208df7b: xor rdx, rdi
    rdx = v13468;

    // 0x14208df82: mov rcx, rdx
    rcx = v13479;

    // 0x14208df89: mov rsi, rdx
    rsi = v13479;

    // 0x14208dfa0: mov r10, rax
    r10 = v13466;

    // 0x14208dfa3: xor r10, r9
    r10 = v13515;

    // 0x14208dfaa: mov rcx, r10
    rcx = v13526;

    // 0x14208dfb1: mov rdx, r10
    rdx = v13526;

    // 0x14208dfd3: mov r9, rax
    r9 = v13466;

    // 0x14208dfd6: xor r9, rdi
    r9 = v13577;

    // 0x14208dfdd: mov rcx, r9
    rcx = v13588;

    // 0x14208dfe4: mov r10, r9
    r10 = v13588;

    // 0x14208e012: or rsi, rcx
    rsi = v13619;

    // 0x14208e01f: xor rax, rdi
    rax = v13660;

    // 0x14208e026: mov rcx, rax
    rcx = v13669;

    // 0x14208e02d: mov r9, rax
    r9 = v13669;

    // 0x14208e050: or rax, rsi
    rax = v13653;

    // 0x14208e056: mov rax, qword ptr [rbp - 0x258]
    rax = v4894;

    // 0x14208e07e: mov r9, rax
    r9 = v13774;

    // 0x14208e081: xor r9, rsi
    r9 = v13776;

    // 0x14208e088: mov rcx, r9
    rcx = v13787;

    // 0x14208e08f: mov rdi, r9
    rdi = v13787;

    // 0x14208e0ad: mov r9, rax
    r9 = v13774;

    // 0x14208e0b0: xor r9, rsi
    r9 = v13835;

    // 0x14208e0b7: mov rcx, r9
    rcx = v13846;

    // 0x14208e0be: mov rdx, r9
    rdx = v13846;

    // 0x14208e0e9: mov r9, rax
    r9 = v13774;

    // 0x14208e0ec: xor r9, rdi
    r9 = v13902;

    // 0x14208e0f3: mov rcx, r9
    rcx = v13913;

    // 0x14208e0fa: mov r10, r9
    r10 = v13913;

    // 0x14208e125: xor rax, r9
    rax = v13969;

    // 0x14208e12c: mov rcx, rax
    rcx = v13978;

    // 0x14208e133: mov r10, rax
    r10 = v13978;

    // 0x14208e13a: shr r10, cl
    r10 = v13993;

    // 0x14208e13d: or rdi, rsi
    rdi = v13895;

    // 0x14208e159: or rax, rdi
    rax = v14007;

    // 0x14208e16d: mov rax, qword ptr [rbp - 0x210]
    rax = v9312;

    // 0x14208e18a: mov rdx, rax
    rdx = v14098;

    // 0x14208e18d: xor rdx, rdi
    rdx = v14100;

    // 0x14208e194: mov rcx, rdx
    rcx = v14111;

    // 0x14208e19b: mov rsi, rdx
    rsi = v14111;

    // 0x14208e1b2: mov r10, rax
    r10 = v14098;

    // 0x14208e1b5: xor r10, r9
    r10 = v14147;

    // 0x14208e1bc: mov rcx, r10
    rcx = v14158;

    // 0x14208e1c3: mov rdx, r10
    rdx = v14158;

    // 0x14208e1e5: mov r9, rax
    r9 = v14098;

    // 0x14208e1e8: xor r9, rdi
    r9 = v14209;

    // 0x14208e1ef: mov rcx, r9
    rcx = v14220;

    // 0x14208e1f6: mov r10, r9
    r10 = v14220;

    // 0x14208e224: or rsi, rcx
    rsi = v14251;

    // 0x14208e231: xor rax, rdi
    rax = v14292;

    // 0x14208e238: mov rcx, rax
    rcx = v14301;

    // 0x14208e23f: mov r9, rax
    r9 = v14301;

    // 0x14208e262: or rax, rsi
    rax = v14285;

    // 0x14208e274: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5505;

    // 0x14208e27b: mov rdi, r8
    rdi = v14383;

    // 0x14208e27e: xor rdi, rsi
    rdi = v14381;

    // 0x14208e285: mov rcx, rdi
    rcx = v14394;

    // 0x14208e28c: mov rax, rdi
    rax = v14394;

    // 0x14208e2ae: mov rdi, r8
    rdi = v14383;

    // 0x14208e2b1: xor rdi, rdx
    rdi = v14448;

    // 0x14208e2b8: mov rcx, rdi
    rcx = v14459;

    // 0x14208e2bf: mov rsi, rdi
    rsi = v14459;

    // 0x14208e2dd: mov r9, r8
    r9 = v14383;

    // 0x14208e2e0: xor r9, rdi
    r9 = v14506;

    // 0x14208e2e7: mov rcx, r9
    rcx = v14517;

    // 0x14208e2ee: mov rdx, r9
    rdx = v14517;

    // 0x14208e319: xor r8, rsi
    r8 = v14573;

    // 0x14208e320: mov rcx, r8
    rcx = v14582;

    // 0x14208e327: mov rdi, r8
    rdi = v14582;

    // 0x14208e33e: or rcx, r10
    rcx = v14548;

    // 0x14208e35a: or rax, rcx
    rax = v14620;

    // 0x14208e379: and r13, r15
    r13 = v14702;

    // 0x14208e389: mov r9, rax
    r9 = v14711;

    // 0x14208e38c: xor r9, rsi
    r9 = v14713;

    // 0x14208e393: mov rcx, r9
    rcx = v14724;

    // 0x14208e39a: mov rdi, r9
    rdi = v14724;

    // 0x14208e3a1: shr rdi, cl
    rdi = v14739;

    // 0x14208e3b8: mov r9, rax
    r9 = v14711;

    // 0x14208e3bb: xor r9, rsi
    r9 = v14771;

    // 0x14208e3c2: mov rcx, r9
    rcx = v14782;

    // 0x14208e3c9: mov rdx, r9
    rdx = v14782;

    // 0x14208e3f4: mov r9, rax
    r9 = v14711;

    // 0x14208e3f7: xor r9, rdi
    r9 = v14838;

    // 0x14208e3fe: mov rcx, r9
    rcx = v14849;

    // 0x14208e405: mov r10, r9
    r10 = v14849;

    // 0x14208e430: xor rax, r9
    rax = v14905;

    // 0x14208e437: mov rcx, rax
    rcx = v14914;

    // 0x14208e43e: mov r10, rax
    r10 = v14914;

    // 0x14208e448: or rdi, rsi
    rdi = v14831;

    // 0x14208e464: or rax, rdi
    rax = v14943;

    // 0x14208e470: mov rax, qword ptr [rbp - 0x220]
    rax = v8051;

    // 0x14208e48d: mov rdx, rax
    rdx = v15019;

    // 0x14208e490: xor rdx, rdi
    rdx = v15021;

    // 0x14208e497: mov rcx, rdx
    rcx = v15032;

    // 0x14208e49e: mov rsi, rdx
    rsi = v15032;

    // 0x14208e4ab: mov r9, rax
    r9 = v15019;

    // 0x14208e4b8: xor r9, r10
    r9 = v15070;

    // 0x14208e4bf: mov rcx, r9
    rcx = v15079;

    // 0x14208e4c6: mov rdx, r9
    rdx = v15079;

    // 0x14208e4e8: mov r9, rax
    r9 = v15019;

    // 0x14208e4eb: xor r9, rdi
    r9 = v15130;

    // 0x14208e4f2: mov rcx, r9
    rcx = v15141;

    // 0x14208e4f9: mov r10, r9
    r10 = v15141;

    // 0x14208e527: or rsi, rcx
    rsi = v15172;

    // 0x14208e534: xor rax, rdi
    rax = v15213;

    // 0x14208e53b: mov rcx, rax
    rcx = v15222;

    // 0x14208e542: mov r9, rax
    r9 = v15222;

    // 0x14208e56e: or rax, rsi
    rax = v15206;

    // 0x14208e581: and r13, rdi
    r13 = v15318;

    // 0x14208e59e: mov r14, r13
    r14 = v15327;

    // 0x14208e5ab: and r14, rax
    r14 = v15370;

    // 0x14208e5bb: mov r10, rax
    r10 = v15379;

    // 0x14208e5be: xor r10, rsi
    r10 = v15381;

    // 0x14208e5c5: mov rcx, r10
    rcx = v15392;

    // 0x14208e5cc: mov r9, r10
    r9 = v15392;

    // 0x14208e5ea: mov r10, rax
    r10 = v15379;

    // 0x14208e5ed: xor r10, rsi
    r10 = v15439;

    // 0x14208e5f4: mov rcx, r10
    rcx = v15450;

    // 0x14208e5fb: mov rdx, r10
    rdx = v15450;

    // 0x14208e626: mov r10, rax
    r10 = v15379;

    // 0x14208e629: xor r10, r9
    r10 = v15506;

    // 0x14208e630: mov rcx, r10
    rcx = v15517;

    // 0x14208e637: mov r11, r10
    r11 = v15517;

    // 0x14208e662: xor rax, r10
    rax = v15573;

    // 0x14208e669: mov rcx, rax
    rcx = v15582;

    // 0x14208e670: mov r11, rax
    r11 = v15582;

    // 0x14208e67a: or r9, rsi
    r9 = v15499;

    // 0x14208e696: or rax, r9
    rax = v15611;

    // 0x14208e6be: mov rsi, rax
    rsi = v15687;

    // 0x14208e6c1: xor rsi, rdx
    rsi = v15689;

    // 0x14208e6c8: mov rcx, rsi
    rcx = v15700;

    // 0x14208e6cf: mov r9, rsi
    r9 = v15700;

    // 0x14208e6ea: mov r10, rax
    r10 = v15687;

    // 0x14208e6ed: xor r10, rsi
    r10 = v15740;

    // 0x14208e6f4: mov rcx, r10
    rcx = v15751;

    // 0x14208e6fb: mov rdx, r10
    rdx = v15751;

    // 0x14208e726: mov r10, rax
    r10 = v15687;

    // 0x14208e729: xor r10, r9
    r10 = v15807;

    // 0x14208e730: mov rcx, r10
    rcx = v15818;

    // 0x14208e737: mov r11, r10
    r11 = v15818;

    // 0x14208e762: xor rax, r10
    rax = v15874;

    // 0x14208e769: mov rcx, rax
    rcx = v15883;

    // 0x14208e770: mov r11, rax
    r11 = v15883;

    // 0x14208e77a: or r9, rsi
    r9 = v15800;

    // 0x14208e799: or rax, r9
    rax = v15912;

    // 0x14208e7b6: mov rax, qword ptr [rbp - 0xe0]
    rax = v6769;

    // 0x14208e7d3: mov rdx, rax
    rdx = v16015;

    // 0x14208e7d6: xor rdx, r9
    rdx = v16017;

    // 0x14208e7dd: mov rcx, rdx
    rcx = v16028;

    // 0x14208e7e4: mov rsi, rdx
    rsi = v16028;

    // 0x14208e7fb: mov r11, rax
    r11 = v16015;

    // 0x14208e7fe: xor r11, r10
    r11 = v16064;

    // 0x14208e805: mov rcx, r11
    rcx = v16075;

    // 0x14208e80c: mov rdx, r11
    rdx = v16075;

    // 0x14208e82e: mov r10, rax
    r10 = v16015;

    // 0x14208e831: xor r10, r9
    r10 = v16126;

    // 0x14208e838: mov rcx, r10
    rcx = v16137;

    // 0x14208e83f: mov r11, r10
    r11 = v16137;

    // 0x14208e86d: or rsi, rcx
    rsi = v16168;

    // 0x14208e87a: xor rax, r9
    rax = v16209;

    // 0x14208e881: mov rcx, rax
    rcx = v16218;

    // 0x14208e888: mov r10, rax
    r10 = v16218;

    // 0x14208e8a9: or rax, rsi
    rax = v16202;

    // 0x14208e8e2: mov r9, rax
    r9 = v16342;

    // 0x14208e8e5: xor r9, rsi
    r9 = v16344;

    // 0x14208e8ec: mov rcx, r9
    rcx = v16355;

    // 0x14208e8f3: mov rdx, r9
    rdx = v16355;

    // 0x14208e90a: mov r11, rax
    r11 = v16342;

    // 0x14208e90d: xor r11, r10
    r11 = v16391;

    // 0x14208e914: mov rcx, r11
    rcx = v16402;

    // 0x14208e91b: mov r9, r11
    r9 = v16402;

    // 0x14208e93d: mov r10, rax
    r10 = v16342;

    // 0x14208e940: xor r10, rsi
    r10 = v16453;

    // 0x14208e947: mov rcx, r10
    rcx = v16464;

    // 0x14208e94e: mov r11, r10
    r11 = v16464;

    // 0x14208e97c: or rsi, rcx
    rsi = v16495;

    // 0x14208e989: xor rax, r9
    rax = v16536;

    // 0x14208e990: mov rcx, rax
    rcx = v16545;

    // 0x14208e997: mov r10, rax
    r10 = v16545;

    // 0x14208e9b8: or rax, rsi
    rax = v16529;

    // 0x14208e9f6: mov rdx, rax
    rdx = v16671;

    // 0x14208e9f9: xor rdx, r9
    rdx = v16673;

    // 0x14208ea00: mov rcx, rdx
    rcx = v16684;

    // 0x14208ea07: mov rsi, rdx
    rsi = v16684;

    // 0x14208ea1e: mov r11, rax
    r11 = v16671;

    // 0x14208ea21: xor r11, r10
    r11 = v16720;

    // 0x14208ea28: mov rcx, r11
    rcx = v16731;

    // 0x14208ea2f: mov rdx, r11
    rdx = v16731;

    // 0x14208ea51: mov r10, rax
    r10 = v16671;

    // 0x14208ea54: xor r10, r9
    r10 = v16782;

    // 0x14208ea5b: mov rcx, r10
    rcx = v16793;

    // 0x14208ea62: mov r11, r10
    r11 = v16793;

    // 0x14208ea90: or rsi, rcx
    rsi = v16824;

    // 0x14208ea9d: xor rax, r9
    rax = v16865;

    // 0x14208eaa4: mov rcx, rax
    rcx = v16874;

    // 0x14208eaab: mov r10, rax
    r10 = v16874;

    // 0x14208eace: or rax, rsi
    rax = v16858;

    // 0x14208ead4: mov rsi, rcx
    rsi = v16944;

    // 0x14208eaf6: mov r10, rax
    r10 = v16984;

    // 0x14208eaf9: xor r10, r9
    r10 = v16986;

    // 0x14208eb00: mov rcx, r10
    rcx = v16997;

    // 0x14208eb07: mov rdx, r10
    rdx = v16997;

    // 0x14208eb29: mov r10, rax
    r10 = v16984;

    // 0x14208eb2c: xor r10, rsi
    r10 = v17051;

    // 0x14208eb33: mov rcx, r10
    rcx = v17062;

    // 0x14208eb3a: mov r9, r10
    r9 = v17062;

    // 0x14208eb58: mov r11, rax
    r11 = v16984;

    // 0x14208eb5b: xor r11, r10
    r11 = v17109;

    // 0x14208eb62: mov rcx, r11
    rcx = v17120;

    // 0x14208eb69: mov rsi, r11
    rsi = v17120;

    // 0x14208eb94: xor rax, r9
    rax = v17176;

    // 0x14208eb9b: mov rcx, rax
    rcx = v17185;

    // 0x14208eba2: mov r10, rax
    r10 = v17185;

    // 0x14208ebb9: or rcx, rbx
    rcx = v17151;

    // 0x14208ebd3: or rax, rcx
    rax = v17223;

    // 0x14208ebe7: and r8, r15
    r8 = v14702;

    // 0x14208ebf7: mov r11, qword ptr [rbp - 0x268]
    r11 = v8736;

    // 0x14208ebfe: mov rax, r11
    rax = v17306;

    // 0x14208ec01: xor rax, rsi
    rax = v17304;

    // 0x14208ec08: mov rcx, rax
    rcx = v17317;

    // 0x14208ec0f: mov rdx, rax
    rdx = v17317;

    // 0x14208ec26: mov r10, r11
    r10 = v17306;

    // 0x14208ec29: xor r10, r9
    r10 = v17353;

    // 0x14208ec30: mov rcx, r10
    rcx = v17364;

    // 0x14208ec37: mov rax, r10
    rax = v17364;

    // 0x14208ec59: mov r9, r11
    r9 = v17306;

    // 0x14208ec5c: xor r9, rsi
    r9 = v17415;

    // 0x14208ec63: mov rcx, r9
    rcx = v17426;

    // 0x14208ec6a: mov r10, r9
    r10 = v17426;

    // 0x14208ec98: or rdx, rcx
    rdx = v17457;

    // 0x14208eca5: mov r10, r11
    r10 = v17306;

    // 0x14208eca8: xor r10, rsi
    r10 = v17498;

    // 0x14208ecaf: mov rcx, r10
    rcx = v17509;

    // 0x14208ecb6: mov r9, r10
    r9 = v17509;

    // 0x14208ecd7: or rax, rdx
    rax = v17491;

    // 0x14208eceb: and r8, rdi
    r8 = v15318;

    // 0x14208ecee: mov r15, rdi
    r15 = v15318;

    // 0x14208ed0d: mov r9, rax
    r9 = v17631;

    // 0x14208ed10: xor r9, rsi
    r9 = v17633;

    // 0x14208ed17: mov rcx, r9
    rcx = v17644;

    // 0x14208ed1e: mov rdx, r9
    rdx = v17644;

    // 0x14208ed25: shr rdx, cl
    rdx = v17659;

    // 0x14208ed35: mov r11, rax
    r11 = v17631;

    // 0x14208ed38: xor r11, r10
    r11 = v17680;

    // 0x14208ed3f: mov rcx, r11
    rcx = v17691;

    // 0x14208ed46: mov r9, r11
    r9 = v17691;

    // 0x14208ed68: mov r10, rax
    r10 = v17631;

    // 0x14208ed6b: xor r10, rsi
    r10 = v17742;

    // 0x14208ed72: mov rcx, r10
    rcx = v17753;

    // 0x14208ed79: mov r11, r10
    r11 = v17753;

    // 0x14208eda7: or rsi, rcx
    rsi = v17784;

    // 0x14208edb4: xor rax, r9
    rax = v17825;

    // 0x14208edbb: mov rcx, rax
    rcx = v17834;

    // 0x14208edc2: mov r10, rax
    r10 = v17834;

    // 0x14208ede3: or rax, rsi
    rax = v17818;

    // 0x14208edfb: and r8, rax
    r8 = v17908;

    // 0x14208ee21: mov rax, r14
    rax = v15421;

    // 0x14208ee31: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v3273;

    // 0x14208ee38: sub rax, r10
    rax = v17951;

    // 0x14208ee3b: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v3260;

    // 0x14208ee42: sbb rsi, r11
    rsi = v17968;

    // 0x14208ee50: mov r9, rax
    r9 = v18011;

    // 0x14208ee53: mov rcx, rdx
    rcx = v18012;

    // 0x14208ee56: or rcx, rsi
    rcx = v18007;

    // 0x14208ee59: mov rsi, rax
    rsi = v18011;

    // 0x14208ee5c: add rsi, r10
    rsi = v17976;

    // 0x14208ee5f: mov rdi, rcx
    rdi = v18020;

    // 0x14208ee65: mov r12, r11
    r12 = v17986;

    // 0x14208ee80: mov rax, r14
    rax = v15421;

    // 0x14208ee86: mov r14, rax
    r14 = v18059;

    // 0x14208ee93: sub r14, r10
    r14 = v18064;

    // 0x14208ee96: sbb r8, r12
    r8 = v18078;

    // 0x14208ee99: sub r14, r9
    r14 = v18086;

    // 0x14208ee9c: sbb r8, rcx
    r8 = v18094;

    // 0x14208eee7: mov rax, qword ptr [rbp - 0x70]
    rax = v10423;

    // 0x14208eefb: add r14, rsi
    r14 = v18029;

    // 0x14208ef16: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10979;

    // 0x14208ef1a: mov rsi, rdi
    rsi = v18281;

    // 0x14208ef1d: xor rsi, rax
    rsi = v18279;

    // 0x14208ef24: mov rcx, rsi
    rcx = v18292;

    // 0x14208ef2b: mov rdx, rsi
    rdx = v18292;

    // 0x14208ef42: xor rdi, rsi
    rdi = v18328;

    // 0x14208ef49: mov rcx, rdi
    rcx = v18337;

    // 0x14208ef50: mov r9, rdi
    r9 = v18337;

    // 0x14208ef57: shr r9, cl
    r9 = v18352;

    // 0x14208ef9b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2818;

    // 0x14208efb4: mov rdi, qword ptr [rbp - 0x248]
    rdi = v11291;

    // 0x14208efbb: or rdi, qword ptr [rbp - 0x250]
    rdi = v11204;

    // 0x14208efc5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v11393;

    // 0x14208efcc: or rcx, rbx
    rcx = v18456;

    // 0x14208efda: mov rcx, rsi
    rcx = v18405;

    // 0x14208efdd: sub rcx, rdx
    rcx = v18480;

    // 0x14208efe0: mov r10, qword ptr [rbp - 0x2d0]
    r10 = v3286;

    // 0x14208f01c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11642;

    // 0x14208f023: imul r11, r8
    r11 = t69;

    // 0x14208f027: sub r10, r11
    r10 = t70;

    // 0x14208f02a: add rcx, r10
    rcx = t71;

    // 0x14208f02d: add r10, rsi
    r10 = t72;

    // 0x14208f04c: add rsi, r10
    rsi = t73;

    // 0x14208f04f: add rdi, r10
    rdi = t74;

    // 0x14208f052: lea r9, [rdx + r11]
    r9 = v18543;

    // 0x14208f056: sub rsi, rdx
    rsi = v18583;

    // 0x14208f059: sub rdi, rdx
    rdi = v18591;

    // 0x14208f05c: add rax, r9
    rax = t75;

    // 0x14208f05f: neg r9
    r9 = t76;

    // 0x14208f062: imul r9, rbx
    r9 = v18625;

    // 0x14208f066: sub rcx, r9
    rcx = t77;

    // 0x14208f069: sub rsi, r9
    rsi = t78;

    // 0x14208f06c: sub rdi, r9
    rdi = t79;

    // 0x14208f06f: add rax, r9
    rax = t80;

    // 0x14208f072: mov r9, qword ptr [rbp - 0x98]
    r9 = v11806;

    // 0x14208f07d: sub rsi, rcx
    rsi = v18645;

    // 0x14208f080: sub rdi, rcx
    rdi = v18653;

    // 0x14208f083: add rax, rcx
    rax = v18661;

    // 0x14208f086: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12596;

    // 0x14208f08e: sub rdi, rsi
    rdi = v18683;

    // 0x14208f091: add rax, rsi
    rax = v18691;

    // 0x14208f09e: add rsi, rax
    rsi = t81;

    // 0x14208f0a1: mov r10, qword ptr [rbp - 0x20]
    r10 = v12709;

    // 0x14208f0a9: add rsi, rdi
    rsi = v18723;

    // 0x14208f0b0: mov rax, qword ptr [rbp - 0xf0]
    rax = v9831;

    // 0x14208f0c0: or rcx, r9
    rcx = v18669;

    // 0x14208f0c7: or r8, rbx
    r8 = t82;

    // 0x14208f0ca: or r8, r10
    r8 = v18791;

    // 0x14208f0cd: or r8, rcx
    r8 = v18798;

    // 0x14208f0e1: imul rsi, r8
    rsi = t83;

    // 0x14208f0f2: mov r9, rax
    r9 = v18829;

    // 0x14208f0f5: xor r9, rdi
    r9 = v18831;

    // 0x14208f0fc: mov rcx, r9
    rcx = v18842;

    // 0x14208f103: mov rdx, r9
    rdx = v18842;

    // 0x14208f117: add rcx, rsi
    rcx = t84;

    // 0x14208f11a: imul rcx, qword ptr [rbp - 0x2e0]
    rcx = t85;

    // 0x14208f137: mov r9, rax
    r9 = v18829;

    // 0x14208f13a: xor r9, rsi
    r9 = v18907;

    // 0x14208f141: mov rcx, r9
    rcx = v18918;

    // 0x14208f148: mov rdi, r9
    rdi = v18918;

    // 0x14208f166: mov r10, rax
    r10 = v18829;

    // 0x14208f169: xor r10, r9
    r10 = v18965;

    // 0x14208f170: mov rcx, r10
    rcx = v18976;

    // 0x14208f177: mov rsi, r10
    rsi = v18976;

    // 0x14208f1a2: xor rax, rdi
    rax = v19032;

    // 0x14208f1a9: mov rcx, rax
    rcx = v19041;

    // 0x14208f1b0: mov r9, rax
    r9 = v19041;

    // 0x14208f1c7: or rcx, r11
    rcx = v19007;

    // 0x14208f1e1: or rax, rcx
    rax = v19079;

    // 0x14208f203: mov r9, rdx
    r9 = v19139;

    // 0x14208f206: xor r9, rsi
    r9 = v19141;

    // 0x14208f20d: mov rcx, r9
    rcx = v19152;

    // 0x14208f214: mov rdi, r9
    rdi = v19152;

    // 0x14208f22f: mov r10, rdx
    r10 = v19139;

    // 0x14208f232: xor r10, r9
    r10 = v19192;

    // 0x14208f239: mov rcx, r10
    rcx = v19203;

    // 0x14208f240: mov rsi, r10
    rsi = v19203;

    // 0x14208f25e: mov r11, rdx
    r11 = v19139;

    // 0x14208f261: xor r11, r10
    r11 = v19250;

    // 0x14208f268: mov rcx, r11
    rcx = v19261;

    // 0x14208f26f: mov r9, r11
    r9 = v19261;

    // 0x14208f29a: xor rdx, rdi
    rdx = v19317;

    // 0x14208f2a1: mov rcx, rdx
    rcx = v19326;

    // 0x14208f2a8: mov r10, rdx
    r10 = v19326;

    // 0x14208f2bf: or rcx, rbx
    rcx = v19292;

    // 0x14208f2dd: or rdx, rcx
    rdx = v19364;

    // 0x14208f302: mov r10, rsi
    r10 = v19446;

    // 0x14208f305: xor r10, r9
    r10 = v19448;

    // 0x14208f30c: mov rcx, r10
    rcx = v19459;

    // 0x14208f313: mov rdi, r10
    rdi = v19459;

    // 0x14208f333: mov r9, rsi
    r9 = v19446;

    // 0x14208f336: xor r9, rax
    r9 = v19509;

    // 0x14208f33d: mov rcx, r9
    rcx = v19520;

    // 0x14208f344: mov r10, r9
    r10 = v19520;

    // 0x14208f36f: mov r10, rsi
    r10 = v19446;

    // 0x14208f372: xor r10, r9
    r10 = v19576;

    // 0x14208f379: mov rcx, r10
    rcx = v19587;

    // 0x14208f380: mov r11, r10
    r11 = v19587;

    // 0x14208f3ab: xor rsi, r10
    rsi = v19643;

    // 0x14208f3b2: mov rcx, rsi
    rcx = v19652;

    // 0x14208f3b9: mov r11, rsi
    r11 = v19652;

    // 0x14208f3c3: or r9, rax
    r9 = v19569;

    // 0x14208f3df: or rax, r9
    rax = v19681;

    // 0x14208f3fb: mov rbx, qword ptr [rbp - 0x270]
    rbx = v7288;

    // 0x14208f402: mov rdi, rbx
    rdi = v19757;

    // 0x14208f405: xor rdi, rsi
    rdi = v19755;

    // 0x14208f40c: mov rcx, rdi
    rcx = v19768;

    // 0x14208f413: mov rax, rdi
    rax = v19768;

    // 0x14208f427: mov r10, rbx
    r10 = v19757;

    // 0x14208f42a: xor r10, r9
    r10 = v19797;

    // 0x14208f431: mov rcx, r10
    rcx = v19808;

    // 0x14208f438: mov r11, r10
    r11 = v19808;

    // 0x14208f46a: mov r9, rbx
    r9 = v19757;

    // 0x14208f46d: xor r9, rsi
    r9 = v19875;

    // 0x14208f474: mov rcx, r9
    rcx = v19886;

    // 0x14208f47b: mov r10, r9
    r10 = v19886;

    // 0x14208f49c: or rsi, rdi
    rsi = v19868;

    // 0x14208f4a9: mov r10, rbx
    r10 = v19757;

    // 0x14208f4ac: xor r10, rdi
    r10 = v19949;

    // 0x14208f4b3: mov rcx, r10
    rcx = v19960;

    // 0x14208f4ba: mov r9, r10
    r9 = v19960;

    // 0x14208f4dd: or rax, rsi
    rax = v19942;

    // 0x14208f4eb: mov rax, qword ptr [rbp - 0x290]
    rax = v6229;

    // 0x14208f508: mov r10, rax
    r10 = v20058;

    // 0x14208f50b: xor r10, r9
    r10 = v20060;

    // 0x14208f512: mov rcx, r10
    rcx = v20071;

    // 0x14208f519: mov rsi, r10
    rsi = v20071;

    // 0x14208f539: mov r10, rax
    r10 = v20058;

    // 0x14208f53c: xor r10, rdi
    r10 = v20126;

    // 0x14208f543: mov rcx, r10
    rcx = v20137;

    // 0x14208f54a: mov r9, r10
    r9 = v20137;

    // 0x14208f568: mov r11, rax
    r11 = v20058;

    // 0x14208f56b: xor r11, r10
    r11 = v20184;

    // 0x14208f572: mov rcx, r11
    rcx = v20195;

    // 0x14208f579: mov rdi, r11
    rdi = v20195;

    // 0x14208f5a4: xor rax, r9
    rax = v20251;

    // 0x14208f5ab: mov rcx, rax
    rcx = v20260;

    // 0x14208f5b2: mov r10, rax
    r10 = v20260;

    // 0x14208f5c9: or rcx, rbx
    rcx = v20226;

    // 0x14208f5e5: or rax, rcx
    rax = v20298;

    // 0x14208f5f5: mov rax, qword ptr [rbp - 0x2e8]
    rax = v5114;

    // 0x14208f612: mov r10, rax
    r10 = v20387;

    // 0x14208f615: xor r10, r9
    r10 = v20389;

    // 0x14208f61c: mov rcx, r10
    rcx = v20400;

    // 0x14208f623: mov rdi, r10
    rdi = v20400;

    // 0x14208f62a: shr rdi, cl
    rdi = v20415;

    // 0x14208f637: mov rbx, rax
    rbx = v20387;

    // 0x14208f63a: xor rbx, r11
    rbx = v20429;

    // 0x14208f641: mov rcx, rbx
    rcx = v20440;

    // 0x14208f648: mov rsi, rbx
    rsi = v20440;

    // 0x14208f67a: mov r10, rax
    r10 = v20387;

    // 0x14208f67d: xor r10, rdi
    r10 = v20507;

    // 0x14208f684: mov rcx, r10
    rcx = v20518;

    // 0x14208f68b: mov r11, r10
    r11 = v20518;

    // 0x14208f6ac: or rdi, r9
    rdi = v20500;

    // 0x14208f6b9: xor rax, r9
    rax = v20581;

    // 0x14208f6c0: mov rcx, rax
    rcx = v20590;

    // 0x14208f6c7: mov r10, rax
    r10 = v20590;

    // 0x14208f6ea: or rax, rdi
    rax = v20574;

    // 0x14208f6fa: and rdx, rax
    rdx = v20662;

    // 0x14208f706: mov rax, qword ptr [rbp - 0x2c0]
    rax = v6434;

    // 0x14208f723: mov rsi, rax
    rsi = v20710;

    // 0x14208f726: xor rsi, r9
    rsi = v20712;

    // 0x14208f72d: mov rcx, rsi
    rcx = v20723;

    // 0x14208f734: mov rdi, rsi
    rdi = v20723;

    // 0x14208f74b: mov r11, rax
    r11 = v20710;

    // 0x14208f74e: xor r11, r10
    r11 = v20759;

    // 0x14208f755: mov rcx, r11
    rcx = v20770;

    // 0x14208f75c: mov rsi, r11
    rsi = v20770;

    // 0x14208f77e: mov r11, rax
    r11 = v20710;

    // 0x14208f781: xor r11, r10
    r11 = v20821;

    // 0x14208f788: mov rcx, r11
    rcx = v20832;

    // 0x14208f78f: mov r9, r11
    r9 = v20832;

    // 0x14208f7ba: xor rax, r8
    rax = v20888;

    // 0x14208f7c1: mov rcx, rax
    rcx = v20897;

    // 0x14208f7c8: mov rdi, rax
    rdi = v20897;

    // 0x14208f7cf: shr rdi, cl
    rdi = v20912;

    // 0x14208f7df: or rcx, rbx
    rcx = v20863;

    // 0x14208f7fb: or rsi, rcx
    rsi = v20935;

    // 0x14208f801: and rdx, r15
    rdx = v17605;

    // 0x14208f80f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4485;

    // 0x14208f81f: lea r11, [rdx + r13]
    r11 = 0xfffffffffffffffe;

    // 0x14208f833: mov r10, rsi
    r10 = v21042;

    // 0x14208f836: xor r10, rdi
    r10 = v21044;

    // 0x14208f83d: mov rcx, r10
    rcx = v21055;

    // 0x14208f844: mov r9, r10
    r9 = v21055;

    // 0x14208f84e: mov rcx, r11
    rcx = v21033;

    // 0x14208f869: mov r10, rsi
    r10 = v21042;

    // 0x14208f86c: xor r10, r8
    r10 = v21116;

    // 0x14208f873: mov rcx, r10
    rcx = v21127;

    // 0x14208f87a: mov rdi, r10
    rdi = v21127;

    // 0x14208f898: mov rbx, rsi
    rbx = v21042;

    // 0x14208f89b: xor rbx, r10
    rbx = v21174;

    // 0x14208f8a2: mov rcx, rbx
    rcx = v21185;

    // 0x14208f8a9: mov r8, rbx
    r8 = v21185;

    // 0x14208f8d4: xor rsi, r9
    rsi = v21241;

    // 0x14208f8db: mov rcx, rsi
    rcx = v21250;

    // 0x14208f8e2: mov r10, rsi
    r10 = v21250;

    // 0x14208f8f9: or rcx, r14
    rcx = v21216;

    // 0x14208f917: or rdi, rcx
    rdi = v21288;

    // 0x14208f91e: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v7865;

    // 0x14208f943: mov r9, rax
    r9 = v21372;

    // 0x14208f946: xor r9, r8
    r9 = v21374;

    // 0x14208f94d: mov rcx, r9
    rcx = v21385;

    // 0x14208f954: mov rdi, r9
    rdi = v21385;

    // 0x14208f975: mov r9, rax
    r9 = v21372;

    // 0x14208f978: xor r9, r8
    r9 = v21440;

    // 0x14208f97f: mov rcx, r9
    rcx = v21451;

    // 0x14208f986: mov rsi, r9
    rsi = v21451;

    // 0x14208f9a4: mov r10, rax
    r10 = v21372;

    // 0x14208f9a7: xor r10, r9
    r10 = v21498;

    // 0x14208f9ae: mov rcx, r10
    rcx = v21509;

    // 0x14208f9b5: mov r8, r10
    r8 = v21509;

    // 0x14208f9e0: xor rax, rdi
    rax = v21565;

    // 0x14208f9e7: mov rcx, rax
    rcx = v21574;

    // 0x14208f9ee: mov r9, rax
    r9 = v21574;

    // 0x14208fa05: or rcx, rbx
    rcx = v21540;

    // 0x14208fa21: or rax, rcx
    rax = v21612;

    // 0x14208fa36: mov rax, qword ptr [rbp - 0x278]
    rax = v9665;

    // 0x14208fa53: mov r9, rax
    r9 = v21703;

    // 0x14208fa56: xor r9, r8
    r9 = v21705;

    // 0x14208fa5d: mov rcx, r9
    rcx = v21716;

    // 0x14208fa64: mov rdi, r9
    rdi = v21716;

    // 0x14208fa78: mov rbx, rax
    rbx = v21703;

    // 0x14208fa7b: xor rbx, r10
    rbx = v21745;

    // 0x14208fa82: mov rcx, rbx
    rcx = v21756;

    // 0x14208fa89: mov rsi, rbx
    rsi = v21756;

    // 0x14208fabb: mov r8, rax
    r8 = v21703;

    // 0x14208fabe: xor r8, rdi
    r8 = v21823;

    // 0x14208fac5: mov rcx, r8
    rcx = v21834;

    // 0x14208facc: mov r10, r8
    r10 = v21834;

    // 0x14208faed: or r8, r9
    r8 = v21816;

    // 0x14208fafa: xor rax, rdi
    rax = v21897;

    // 0x14208fb01: mov rcx, rax
    rcx = v21906;

    // 0x14208fb08: mov r9, rax
    r9 = v21906;

    // 0x14208fb2b: or rax, r8
    rax = v21890;

    // 0x14208fb32: mov rax, qword ptr [rbp - 0x288]
    rax = v9487;

    // 0x14208fb58: mov r9, rax
    r9 = v22004;

    // 0x14208fb5b: xor r9, r8
    r9 = v22006;

    // 0x14208fb62: mov rcx, r9
    rcx = v22017;

    // 0x14208fb69: mov rsi, r9
    rsi = v22017;

    // 0x14208fb8a: mov r9, rax
    r9 = v22004;

    // 0x14208fb8d: xor r9, rdi
    r9 = v22072;

    // 0x14208fb94: mov rcx, r9
    rcx = v22083;

    // 0x14208fb9b: mov r8, r9
    r8 = v22083;

    // 0x14208fbb9: mov r10, rax
    r10 = v22004;

    // 0x14208fbbc: xor r10, r9
    r10 = v22130;

    // 0x14208fbc3: mov rcx, r10
    rcx = v22141;

    // 0x14208fbca: mov rdi, r10
    rdi = v22141;

    // 0x14208fbf5: xor rax, r8
    rax = v22197;

    // 0x14208fbfc: mov rcx, rax
    rcx = v22206;

    // 0x14208fc03: mov r9, rax
    r9 = v22206;

    // 0x14208fc1a: or rcx, rbx
    rcx = v22172;

    // 0x14208fc36: or rax, rcx
    rax = v22244;

    // 0x14208fc3d: mov rax, qword ptr [rbp - 0x110]
    rax = v8379;

    // 0x14208fc53: mov r14d, 0x1fffffff
    r14 = 0x1fffffff;

    // 0x14208fc69: mov r9, rax
    r9 = v22335;

    // 0x14208fc6c: xor r9, r8
    r9 = v22337;

    // 0x14208fc73: mov rcx, r9
    rcx = v22348;

    // 0x14208fc7a: mov rsi, r9
    rsi = v22348;

    // 0x14208fc98: mov r8, rax
    r8 = v22335;

    // 0x14208fc9b: xor r8, rdi
    r8 = v22395;

    // 0x14208fca2: mov rcx, r8
    rcx = v22406;

    // 0x14208fca9: mov r9, r8
    r9 = v22406;

    // 0x14208fcd4: mov r9, rax
    r9 = v22335;

    // 0x14208fcd7: xor r9, r8
    r9 = v22462;

    // 0x14208fcde: mov rcx, r9
    rcx = v22473;

    // 0x14208fce5: mov r10, r9
    r10 = v22473;

    // 0x14208fcec: shr r10, cl
    r10 = v22488;

    // 0x14208fd10: xor rax, r9
    rax = v22529;

    // 0x14208fd17: mov rcx, rax
    rcx = v22538;

    // 0x14208fd1e: mov r10, rax
    r10 = v22538;

    // 0x14208fd28: or r8, rdi
    r8 = v22455;

    // 0x14208fd44: or rax, r8
    rax = v22567;

    // 0x14208fd60: mov rax, qword ptr [rbp - 0x138]
    rax = v8217;

    // 0x14208fd7d: mov r9, rax
    r9 = v22665;

    // 0x14208fd80: xor r9, r8
    r9 = v22667;

    // 0x14208fd87: mov rcx, r9
    rcx = v22678;

    // 0x14208fd8e: mov rdi, r9
    rdi = v22678;

    // 0x14208fda2: mov rbx, rax
    rbx = v22665;

    // 0x14208fda5: xor rbx, r10
    rbx = v22707;

    // 0x14208fdac: mov rcx, rbx
    rcx = v22718;

    // 0x14208fdb3: mov rsi, rbx
    rsi = v22718;

    // 0x14208fde5: mov r9, rax
    r9 = v22665;

    // 0x14208fde8: xor r9, rdi
    r9 = v22785;

    // 0x14208fdef: mov rcx, r9
    rcx = v22796;

    // 0x14208fdf6: mov r10, r9
    r10 = v22796;

    // 0x14208fe07: xor r10, rsi
    r10 = 0x55ebd5571302a121;

    // 0x14208fe17: or rdi, r8
    rdi = v22778;

    // 0x14208fe24: xor rax, r8
    rax = v22859;

    // 0x14208fe2b: mov rcx, rax
    rcx = v22868;

    // 0x14208fe32: mov r9, rax
    r9 = v22868;

    // 0x14208fe55: or rax, rdi
    rax = v22852;

    // 0x14208fe58: sete bl
    rbx = 0x1;

    // 0x14208fe6d: and r12, rcx
    r12 = v22957;

    // 0x14208fe70: or r12, rax
    r12 = 0xffffffffffffffff;

    // 0x14208feac: mov rax, qword ptr [rbp - 0xe8]
    rax = v16283;

    // 0x14208feb9: and r9, r15
    r9 = v22632;

    // 0x14208febc: mov rax, qword ptr [rbp - 0xe0]
    rax = v16610;

    // 0x14208feca: and r9, rcx
    r9 = v22957;

    // 0x14208fecd: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v16944;

    // 0x14208fed4: mov rax, rsi
    rax = v23114;

    // 0x14208fedb: sub r9, rax
    r9 = 0xffffffffffffffff;

    // 0x14208fede: mov rax, r12
    rax = v22966;

    // 0x14208fee4: mov rdi, rax
    rdi = v23135;

    // 0x14208fef1: seta r13b
    r13 = 0x1;

    // 0x14208fef7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v21086;

    // 0x14208ff01: mov r8, rax
    r8 = v23189;

    // 0x14208ff0f: add r15, r13
    r15 = 0xffffffffffffffff;

    // 0x14208ff12: movabs rax, 0x7ffffffffffff
    rax = 0x7ffffffffffff;

    // 0x14208ff1c: mov rcx, r15
    rcx = v23206;

    // 0x14208ff1f: and rcx, rax
    rcx = v23214;

    // 0x14208ff29: mov rcx, r15
    rcx = v23206;

    // 0x14208ff32: mov rdi, rcx
    rdi = v23246;

    // 0x14208ff35: and rdi, rax
    rdi = v23214;

    // 0x14208ff3f: and rdx, rax
    rdx = v23214;

    // 0x14208ff42: mov r8, rcx
    r8 = v23246;

    // 0x14208ff45: shl rcx, 0x33
    rcx = 0xfff8000000000000;

    // 0x1403dcae2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1403dcae7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee77 = t93;
    *(uint8_t*)0x7fff001fee76 = t94;
    *(uint8_t*)0x7fff001fee75 = t95;
    *(uint8_t*)0x7fff001fee74 = t96;
    *(uint8_t*)0x7fff001fee73 = t97;
    *(uint8_t*)0x7fff001fee72 = t98;
    *(uint8_t*)0x7fff001fee71 = t99;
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
    *(uint8_t*)0x7fff001fee97 = t100;
    *(uint8_t*)0x7fff001fee96 = t101;
    *(uint8_t*)0x7fff001fee95 = t102;
    *(uint8_t*)0x7fff001fee94 = t103;
    *(uint8_t*)0x7fff001fee93 = t104;
    *(uint8_t*)0x7fff001fee92 = t105;
    *(uint8_t*)0x7fff001fee91 = t106;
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
    *(uint8_t*)0x7fff001feecf = t107;
    *(uint8_t*)0x7fff001feece = t108;
    *(uint8_t*)0x7fff001feecd = t109;
    *(uint8_t*)0x7fff001feecc = t110;
    *(uint8_t*)0x7fff001feecb = t111;
    *(uint8_t*)0x7fff001feeca = t112;
    *(uint8_t*)0x7fff001feec9 = t113;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001fef2f = t121;
    *(uint8_t*)0x7fff001fef2e = t122;
    *(uint8_t*)0x7fff001fef2d = t123;
    *(uint8_t*)0x7fff001fef2c = t124;
    *(uint8_t*)0x7fff001fef2b = t125;
    *(uint8_t*)0x7fff001fef2a = t126;
    *(uint8_t*)0x7fff001fef29 = t127;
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
    *(uint8_t*)0x7fff001fef3f = t128;
    *(uint8_t*)0x7fff001fef3e = t129;
    *(uint8_t*)0x7fff001fef3d = t130;
    *(uint8_t*)0x7fff001fef3c = t131;
    *(uint8_t*)0x7fff001fef3b = t132;
    *(uint8_t*)0x7fff001fef3a = t133;
    *(uint8_t*)0x7fff001fef39 = t134;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t135;
    *(uint8_t*)0x7fff001fef46 = t136;
    *(uint8_t*)0x7fff001fef45 = t137;
    *(uint8_t*)0x7fff001fef44 = t138;
    *(uint8_t*)0x7fff001fef43 = t139;
    *(uint8_t*)0x7fff001fef42 = t140;
    *(uint8_t*)0x7fff001fef41 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef97 = t149;
    *(uint8_t*)0x7fff001fef96 = t150;
    *(uint8_t*)0x7fff001fef95 = t151;
    *(uint8_t*)0x7fff001fef94 = t152;
    *(uint8_t*)0x7fff001fef93 = t153;
    *(uint8_t*)0x7fff001fef92 = t154;
    *(uint8_t*)0x7fff001fef91 = t155;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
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
    *(uint8_t*)0x7fff001fefb7 = t163;
    *(uint8_t*)0x7fff001fefb6 = t164;
    *(uint8_t*)0x7fff001fefb5 = t165;
    *(uint8_t*)0x7fff001fefb4 = t166;
    *(uint8_t*)0x7fff001fefb3 = t167;
    *(uint8_t*)0x7fff001fefb2 = t168;
    *(uint8_t*)0x7fff001fefb1 = t169;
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

    // 0x1403dcaf1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ba30f6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa7;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0x2;
    *(uint8_t*)0x7fff001fee44 = 0xc4;
    *(uint8_t*)0x7fff001fee43 = 0x1d;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0x70;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ba3107: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x2a;
    *(uint8_t*)0x7fff001fefde = 0xf;
    *(uint8_t*)0x7fff001fefdd = 0x90;
    *(uint8_t*)0x7fff001fefdc = 0xde;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0xa4;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14208c10a: push rbp
    *(uint8_t*)0x7fff001fee37 = t142;
    *(uint8_t*)0x7fff001fee36 = t143;
    *(uint8_t*)0x7fff001fee35 = t144;
    *(uint8_t*)0x7fff001fee34 = t145;
    *(uint8_t*)0x7fff001fee33 = t146;
    *(uint8_t*)0x7fff001fee32 = t147;
    *(uint8_t*)0x7fff001fee31 = t148;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14208c11a: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t170;
    *(uint8_t*)0x7fff001fecc6 = t171;
    *(uint8_t*)0x7fff001fecc5 = t172;
    *(uint8_t*)0x7fff001fecc4 = t173;
    *(uint8_t*)0x7fff001fecc3 = t174;
    *(uint8_t*)0x7fff001fecc2 = t175;
    *(uint8_t*)0x7fff001fecc1 = t176;
    *(uint64_t*)0x7fff001fecc0 = v2792;

    // 0x14208c129: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14208c142: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa59279db89ec9827;

    // 0x14208c145: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14208c155: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa59279db89ec9828;

    // 0x14208c158: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x14208c1b7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2864;

    // 0x14208c1cf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x14208c1de: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2968;

    // 0x14208c228: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3051;

    // 0x14208c26a: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x40;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x3d;
    *(uint64_t*)0x7fff001feaf0 = v3132;

    // 0x14208c287: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = t177;
    *(uint8_t*)0x7fff001feafe = t178;
    *(uint8_t*)0x7fff001feafd = t179;
    *(uint8_t*)0x7fff001feafc = t180;
    *(uint8_t*)0x7fff001feafb = t181;
    *(uint8_t*)0x7fff001feafa = t182;
    *(uint8_t*)0x7fff001feaf9 = t183;
    *(uint64_t*)0x7fff001feaf8 = v3151;

    // 0x14208c2b6: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v3009;

    // 0x14208c2d9: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0xa7;
    *(uint8_t*)0x7fff001fec4e = 0x81;
    *(uint8_t*)0x7fff001fec4d = 0x2;
    *(uint8_t*)0x7fff001fec4c = 0xc4;
    *(uint8_t*)0x7fff001fec4b = 0x1d;
    *(uint8_t*)0x7fff001fec4a = 0x83;
    *(uint8_t*)0x7fff001fec49 = 0x70;
    *(uint64_t*)0x7fff001fec48 = v3247;

    // 0x14208c2e5: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3260;

    // 0x14208c2f1: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3273;

    // 0x14208c2fd: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x60;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x4;
    *(uint64_t*)0x7fff001feb60 = v3286;

    // 0x14208c309: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t184;
    *(uint8_t*)0x7fff001feb56 = t185;
    *(uint8_t*)0x7fff001feb55 = t186;
    *(uint8_t*)0x7fff001feb54 = t187;
    *(uint8_t*)0x7fff001feb53 = t188;
    *(uint8_t*)0x7fff001feb52 = t189;
    *(uint8_t*)0x7fff001feb51 = t190;
    *(uint64_t*)0x7fff001feb50 = v3299;

    // 0x14208c315: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v3312;

    // 0x14208c321: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3325;

    // 0x14208c330: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t191;
    *(uint8_t*)0x7fff001fed9e = t192;
    *(uint8_t*)0x7fff001fed9d = t193;
    *(uint8_t*)0x7fff001fed9c = t194;
    *(uint8_t*)0x7fff001fed9b = t195;
    *(uint8_t*)0x7fff001fed9a = t196;
    *(uint8_t*)0x7fff001fed99 = t197;
    *(uint64_t*)0x7fff001fed98 = v3338;

    // 0x14208c33f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t198;
    *(uint8_t*)0x7fff001fec5e = t199;
    *(uint8_t*)0x7fff001fec5d = t200;
    *(uint8_t*)0x7fff001fec5c = t201;
    *(uint8_t*)0x7fff001fec5b = t202;
    *(uint8_t*)0x7fff001fec5a = t203;
    *(uint8_t*)0x7fff001fec59 = t204;
    *(uint64_t*)0x7fff001fec58 = v3351;

    // 0x14208c34e: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = t205;
    *(uint8_t*)0x7fff001feb16 = t206;
    *(uint8_t*)0x7fff001feb15 = t207;
    *(uint8_t*)0x7fff001feb14 = t208;
    *(uint8_t*)0x7fff001feb13 = t209;
    *(uint8_t*)0x7fff001feb12 = t210;
    *(uint8_t*)0x7fff001feb11 = t211;
    *(uint64_t*)0x7fff001feb10 = v3364;

    // 0x14208c35d: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t212;
    *(uint8_t*)0x7fff001feb0e = t213;
    *(uint8_t*)0x7fff001feb0d = t214;
    *(uint8_t*)0x7fff001feb0c = t215;
    *(uint8_t*)0x7fff001feb0b = t216;
    *(uint8_t*)0x7fff001feb0a = t217;
    *(uint8_t*)0x7fff001feb09 = t218;
    *(uint64_t*)0x7fff001feb08 = v3377;

    // 0x14208c36c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3390;

    // 0x14208c39e: mov qword ptr [rbp - 0x240], r14
    *(uint8_t*)0x7fff001febf7 = 0x45;
    *(uint8_t*)0x7fff001febf6 = 0x42;
    *(uint8_t*)0x7fff001febf5 = 0x6c;
    *(uint8_t*)0x7fff001febf4 = 0x7a;
    *(uint8_t*)0x7fff001febf3 = 0x65;
    *(uint8_t*)0x7fff001febf2 = 0x55;
    *(uint8_t*)0x7fff001febf1 = 0xb7;
    *(uint64_t*)0x7fff001febf0 = v3181;

    // 0x14208c3f4: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3518;

    // 0x14208c408: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3552;

    // 0x14208c445: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c449: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c45d: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14208c460: mov qword ptr [rbp - 0x330], r12
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x7f;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x1f;
    *(uint8_t*)0x7fff001feb01 = 0xee;
    *(uint64_t*)0x7fff001feb00 = v2673;

    // 0x14208c499: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v3792;

    // 0x14208c4b8: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c4c4: mov dword ptr [rbp - 0x148], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14208c4ca: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c4d2: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x14208c536: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c53c: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c58e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4180;

    // 0x14208c5a0: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4215;

    // 0x14208c5b5: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c5c3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c611: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c625: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v4451;

    // 0x14208c62c: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c635: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4485;

    // 0x14208c693: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4618;

    // 0x14208c69a: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c6a0: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c6ac: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4676;

    // 0x14208c70c: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4809;

    // 0x14208c71b: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4836;

    // 0x14208c722: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c728: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c732: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4894;

    // 0x14208c77e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4985;

    // 0x14208c790: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5020;

    // 0x14208c7a2: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c7ad: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v5080;

    // 0x14208c7b4: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c7bd: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v5114;

    // 0x14208c7eb: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5145;

    // 0x14208c814: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5212;

    // 0x14208c856: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c85c: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x14208c88f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c894: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c8cb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5505;

    // 0x14208c8df: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14208c8eb: mov dword ptr [rbp - 0x194], ebx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x14208c8f1: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c8f7: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c904: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14208c93f: mov dword ptr [rbp - 0x108], edi
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x14208c954: mov dword ptr [rbp - 0x118], edi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14208c966: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c974: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x14208c97a: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c984: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14208c996: mov qword ptr [rbp - 0x1d0], r14
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4017;

    // 0x14208c9a4: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v3943;

    // 0x14208c9d9: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208c9df: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208c9ec: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14208ca2a: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v6098;

    // 0x14208ca3c: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v6133;

    // 0x14208ca54: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208ca60: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v6195;

    // 0x14208ca67: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208ca71: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v6229;

    // 0x14208cadd: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208caec: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6400;

    // 0x14208caf3: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cafe: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6434;

    // 0x14208cb54: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v6547;

    // 0x14208cb5b: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cb60: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cb6c: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6605;

    // 0x14208cbc1: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6711;

    // 0x14208cbc8: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cbcd: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cbd9: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v6769;

    // 0x14208cc35: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6811;

    // 0x14208cc5f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6911;

    // 0x14208cc6f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cc75: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x14208ccb6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208ccbc: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x14208ccc2: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v6162;

    // 0x14208ccd8: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v6048;

    // 0x14208ccfb: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v7139;

    // 0x14208cd08: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cd0e: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cd4e: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7288;

    // 0x14208cd64: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cd73: mov dword ptr [rbp - 0x1b4], edi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14208cd79: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cd84: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14208cdce: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14208cdd4: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cdd9: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cde6: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14208ce2c: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14208ce2f: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208ce35: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208ce40: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x14208ce81: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7807;

    // 0x14208ce88: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208ce8e: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208ce9c: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v7865;

    // 0x14208cf06: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cf12: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8017;

    // 0x14208cf19: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cf22: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8051;

    // 0x14208cf73: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cf85: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8183;

    // 0x14208cf8c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cf94: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8217;

    // 0x14208cfdf: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v8321;

    // 0x14208cfe6: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208cfeb: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208cffa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8379;

    // 0x14208d044: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8462;

    // 0x14208d083: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d089: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14208d0b0: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d0c5: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d0f1: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8736;

    // 0x14208d106: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d111: mov dword ptr [rbp - 0x184], r8d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x14208d118: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d121: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14208d16d: mov dword ptr [rbp - 0x19c], edx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x14208d173: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d178: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d183: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x14208d1ba: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d1c9: mov dword ptr [rbp - 0x18c], edx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x14208d1cf: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d1d9: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14208d216: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d222: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v9278;

    // 0x14208d229: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d233: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v9312;

    // 0x14208d282: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d291: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9453;

    // 0x14208d298: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d2a1: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v9487;

    // 0x14208d2e3: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v9598;

    // 0x14208d2ea: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d2f0: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d30e: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v9665;

    // 0x14208d354: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14208d360: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9788;

    // 0x14208d367: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d37e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9831;

    // 0x14208d3f9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d3ff: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x14208d44b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d454: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x14208d495: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d49e: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x14208d4e1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d4ea: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint32_t*)0x7fff001fec8c = 0x1;

    // 0x14208d51f: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0xaa;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xc2;
    *(uint8_t*)0x7fff001fec2c = 0xf;
    *(uint8_t*)0x7fff001fec2b = 0xf1;
    *(uint8_t*)0x7fff001fec2a = 0x82;
    *(uint8_t*)0x7fff001fec29 = 0x8b;
    *(uint64_t*)0x7fff001fec28 = v9969;

    // 0x14208d533: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d53a: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14208d57d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d586: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10423;

    // 0x14208d5c5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d5cb: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x14208d609: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d611: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x1;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x14208d66b: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint32_t*)0x7fff001fecb4 = 0x1;

    // 0x14208d6b1: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xc;

    // 0x14208d6c8: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14208d7a5: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10979;

    // 0x14208d7e9: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11175;

    // 0x14208d7f8: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v11204;

    // 0x14208d840: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11291;

    // 0x14208d905: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0xf3;
    *(uint8_t*)0x7fff001fece6 = 0x39;
    *(uint8_t*)0x7fff001fece5 = 0xcc;
    *(uint8_t*)0x7fff001fece4 = 0x41;
    *(uint8_t*)0x7fff001fece3 = 0xa4;
    *(uint8_t*)0x7fff001fece2 = 0x4b;
    *(uint8_t*)0x7fff001fece1 = 0xac;
    *(uint64_t*)0x7fff001fece0 = v11190;

    // 0x14208d910: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11393;

    // 0x14208d973: cmp r13, rcx
    *(bytes<0>*)<sym> = t219;

    // 0x14208d97e: and ecx, r11d
    *(bytes<0>*)<sym> = t220;

    // 0x14208d984: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t221;
    *(uint8_t*)0x7fff001fed96 = t222;
    *(uint8_t*)0x7fff001fed95 = t223;
    *(uint8_t*)0x7fff001fed94 = t224;
    *(uint8_t*)0x7fff001fed93 = t225;
    *(uint8_t*)0x7fff001fed92 = t226;
    *(uint8_t*)0x7fff001fed91 = t227;
    *(uint64_t*)0x7fff001fed90 = v11642;

    // 0x14208d9d2: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t228;
    *(uint8_t*)0x7fff001fec36 = t229;
    *(uint8_t*)0x7fff001fec35 = t230;
    *(uint8_t*)0x7fff001fec34 = t231;
    *(uint8_t*)0x7fff001fec33 = t232;
    *(uint8_t*)0x7fff001fec32 = t233;
    *(uint8_t*)0x7fff001fec31 = t234;
    *(uint64_t*)0x7fff001fec30 = v11742;

    // 0x14208d9f4: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = t235;
    *(uint8_t*)0x7fff001fec3e = t236;
    *(uint8_t*)0x7fff001fec3d = t237;
    *(uint8_t*)0x7fff001fec3c = t238;
    *(uint8_t*)0x7fff001fec3b = t239;
    *(uint8_t*)0x7fff001fec3a = t240;
    *(uint8_t*)0x7fff001fec39 = t241;
    *(uint64_t*)0x7fff001fec38 = v11787;

    // 0x14208da05: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11806;

    // 0x14208da23: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11842;

    // 0x14208da2a: cmp qword ptr [rbp - 0x130], 0
    *(bytes<0>*)<sym> = v3518;

    // 0x14208daa7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xbf;
    *(uint8_t*)0x7fff001fed06 = 0x3c;
    *(uint8_t*)0x7fff001fed05 = 0x15;
    *(uint8_t*)0x7fff001fed04 = 0xcd;
    *(uint8_t*)0x7fff001fed03 = 0x71;
    *(uint8_t*)0x7fff001fed02 = 0xfb;
    *(uint8_t*)0x7fff001fed01 = 0xb3;
    *(uint64_t*)0x7fff001fed00 = v12000;

    // 0x14208dab2: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14208daf1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x36ad229570df2aba;

    // 0x14208daf7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12099;

    // 0x14208db01: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14208db40: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xf8;
    *(uint8_t*)0x7fff001fed1e = 0x14;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0xc3;
    *(uint8_t*)0x7fff001fed1b = 0x6d;
    *(uint8_t*)0x7fff001fed1a = 0xe9;
    *(uint8_t*)0x7fff001fed19 = 0xe0;
    *(uint64_t*)0x7fff001fed18 = v12183;

    // 0x14208db82: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x8;
    *(uint8_t*)0x7fff001fed16 = 0xf9;
    *(uint8_t*)0x7fff001fed15 = 0x89;
    *(uint8_t*)0x7fff001fed14 = 0x7f;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0x2c;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v12254;

    // 0x14208dc76: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xf2;
    *(uint8_t*)0x7fff001fed86 = 0xfb;
    *(uint8_t*)0x7fff001fed85 = 0x35;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0x8e;
    *(uint8_t*)0x7fff001fed82 = 0x1a;
    *(uint8_t*)0x7fff001fed81 = 0xed;
    *(uint64_t*)0x7fff001fed80 = v12556;

    // 0x14208dc96: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12596;

    // 0x14208dcf4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12709;

    // 0x14208dcfb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t242;
    *(uint8_t*)0x7fff001fed8e = t243;
    *(uint8_t*)0x7fff001fed8d = t244;
    *(uint8_t*)0x7fff001fed8c = t245;
    *(uint8_t*)0x7fff001fed8b = t246;
    *(uint8_t*)0x7fff001fed8a = t247;
    *(uint8_t*)0x7fff001fed89 = t248;
    *(uint64_t*)0x7fff001fed88 = v12733;

    // 0x14208dd47: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t249;
    *(uint8_t*)0x7fff001fecc6 = t250;
    *(uint8_t*)0x7fff001fecc5 = t251;
    *(uint8_t*)0x7fff001fecc4 = t252;
    *(uint8_t*)0x7fff001fecc3 = t253;
    *(uint8_t*)0x7fff001fecc2 = t254;
    *(uint8_t*)0x7fff001fecc1 = t255;
    *(uint64_t*)0x7fff001fecc0 = v12805;

    // 0x14208e46d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x14208e574: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x1;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x14208e69f: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x14208e7a4: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x14208e8b4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16283;

    // 0x14208e9c3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16610;

    // 0x14208ead7: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16944;

    // 0x14208ebde: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x14208ece2: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14208edee: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x14208ee45: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12899;

    // 0x14208eeef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18215;

    // 0x14208eefe: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18241;

    // 0x14208ef08: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18260;

    // 0x14208efcf: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18458;

    // 0x14208f0ac: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t256;
    *(uint8_t*)0x7fff001fedd6 = t257;
    *(uint8_t*)0x7fff001fedd5 = t258;
    *(uint8_t*)0x7fff001fedd4 = t259;
    *(uint8_t*)0x7fff001fedd3 = t260;
    *(uint8_t*)0x7fff001fedd2 = t261;
    *(uint8_t*)0x7fff001fedd1 = t262;
    *(uint64_t*)0x7fff001fedd0 = v18737;

    // 0x14208f0c3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18773;

    // 0x14208f0d0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t263;
    *(uint8_t*)0x7fff001fedae = t264;
    *(uint8_t*)0x7fff001fedad = t265;
    *(uint8_t*)0x7fff001fedac = t266;
    *(uint8_t*)0x7fff001fedab = t267;
    *(uint8_t*)0x7fff001fedaa = t268;
    *(uint8_t*)0x7fff001feda9 = t269;
    *(uint64_t*)0x7fff001feda8 = v18805;

    // 0x14208f122: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t270;
    *(uint8_t*)0x7fff001fedde = t271;
    *(uint8_t*)0x7fff001feddd = t272;
    *(uint8_t*)0x7fff001feddc = t273;
    *(uint8_t*)0x7fff001feddb = t274;
    *(uint8_t*)0x7fff001fedda = t275;
    *(uint8_t*)0x7fff001fedd9 = t276;
    *(uint64_t*)0x7fff001fedd8 = v18881;

    // 0x14208f854: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v21086;

    // 0x14208fee7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v23135;

    // 0x14208feee: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x1;

    // 0x14208fefb: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x1;

    // 0x14208ff04: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v23189;

    // 0x14208ff22: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x7;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v23218;

    // 0x14208ff38: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x7;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v23256;
```
