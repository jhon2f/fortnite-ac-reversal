# Devirtualized pseudocode — chain driver_1403bd4ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd4ef` |
| seed | `0x4bc380490af67551` |
| insns_emulated | `4000` |
| expected_insns | `934` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4942c9ebb2af47c3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 7138 |
| stmts after lifting | 8018 |
| constant-only writes before fold | 7305 |
| constant-only writes after fold  | 7305 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6645 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x4942c9ebb2af304b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4942c9ebb2af47c5
```

## CSE common sub-expressions

```
    t1 = (v4680 ^ v4676)
    t2 = (v4682 * v4676)
    t3 = (v4693 >> 0x3c)
    t4 = (v4702 >> 0x20)
    t5 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
    t6 = (v4711 ^ v4689)
    t7 = (v4725 * v4676)
    t8 = (v4738 ^ v4736)
    t9 = (v4740 * v4736)
   t10 = (v4751 >> 0x3c)
   t11 = (v4760 >> 0x20)
   t12 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t13 = (v4769 ^ v4747)
   t14 = (v4776 * v4736)
   t15 = (v4783 ^ v4732)
   t16 = (v4796 ^ v4794)
   t17 = (v4798 * v4794)
   t18 = (v4809 >> 0x3c)
   t19 = (v4818 >> 0x20)
   t20 = (v4820 >> (zext<64>(extract<7:0>(v4811)) & 0x3f))
   t21 = (v4834 ^ v4787)
   t22 = (v4827 ^ v4805)
   t23 = (v4843 * v4794)
   t24 = (v4850 ^ v4732)
   t25 = (v4678 ^ v4861)
   t26 = (v4863 * v4861)
   t27 = (v4874 >> 0x3c)
   t28 = (v4883 >> 0x20)
   t29 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t30 = (v4899 ^ v4854)
   t31 = (v4901 | v4836)
   t32 = (v4892 ^ v4870)
   t33 = (v4915 * v4861)
   t34 = (v4922 ^ v4732)
   t35 = (v4933 ^ v4926)
   t36 = (v4935 | v4908)
   t37 = concat(0x0, ((v4951 == 0) ? 0x1 : 0x0))
   t38 = (v5003 ^ v4999)
   t39 = (v5005 * v4999)
   t40 = (v5016 >> 0x3c)
   t41 = (v5025 >> 0x20)
   t42 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t43 = (v5043 ^ v5041)
   t44 = (v5047 * v5041)
   t45 = (v5058 >> 0x3c)
   t46 = (v5067 >> 0x20)
   t47 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t48 = (v5034 ^ v5012)
   t49 = (v5083 * v4999)
   t50 = (v5076 ^ v5054)
   t51 = (v5094 * v5041)
   t52 = (v5101 ^ v5090)
   t53 = concat(0x8937fb6acb2f7, ((v5194 == 1) ? 0x1 : 0x0))
   t54 = (v5200 ^ v5198)
   t55 = (v5202 * v5198)
   t56 = (v5213 >> 0x3c)
   t57 = (v5222 >> 0x20)
   t58 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t59 = (v5231 ^ v5209)
   t60 = (v5238 * v5198)
   t61 = (v5245 ^ v5090)
   t62 = concat(0x2f550ebc40c096, ((v5273 == 1) ? 0x1 : 0x0))
   t63 = (v5279 ^ v5277)
   t64 = (v5281 * v5277)
   t65 = (v5292 >> 0x3c)
   t66 = (v5301 >> 0x20)
   t67 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
   t68 = (v5310 ^ v5288)
   t69 = (v5330 * v5277)
   t70 = (v5337 ^ v5090)
   t71 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
   t72 = (v5382 ^ v5380)
   t73 = (v5384 * v5380)
   t74 = (v5395 >> 0x3c)
   t75 = (v5404 >> 0x20)
   t76 = (v5406 >> (zext<64>(extract<7:0>(v5397)) & 0x3f))
   t77 = (v5413 ^ v5391)
   t78 = (v5420 * v5380)
   t79 = (v5427 ^ v5090)
   t80 = (v5467 + v5459)
   t81 = (v5711 ^ v5707)
   t82 = (v5713 * v5707)
   t83 = (v5724 >> 0x3c)
   t84 = (v5733 >> 0x20)
   t85 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
   t86 = (v5751 ^ v5749)
   t87 = (v5753 * v5749)
   t88 = (v5764 >> 0x3c)
   t89 = (v5773 >> 0x20)
   t90 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
   t91 = (v5742 ^ v5720)
   t92 = (v5789 * v5707)
   t93 = (v5782 ^ v5760)
   t94 = (v5800 * v5749)
   t95 = (v5796 ^ v5807)
   t96 = (v5818 ^ v5811)
   t97 = (v5829 ^ v5827)
   t98 = (v5831 * v5827)
   t99 = (v5842 >> 0x3c)
  t100 = (v5851 >> 0x20)
  t101 = (v5853 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t102 = (v5860 ^ v5838)
  t103 = (v5867 * v5827)
  t104 = (v5874 ^ v5807)
  t105 = (v5885 ^ v5878)
  t106 = (v5896 ^ v5894)
  t107 = (v5898 * v5894)
  t108 = (v5909 >> 0x3c)
  t109 = (v5918 >> 0x20)
  t110 = (v5920 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
  t111 = (v5887 | v5820)
  t112 = (v5927 ^ v5905)
  t113 = (v5941 * v5894)
  t114 = (v5948 ^ v5807)
  t115 = (v5959 ^ v5952)
  t116 = (v5961 | v5934)
  t117 = concat(0x0, ((v6001 == 1) ? 0x1 : 0x0))
  t118 = (v6027 ^ v6025)
  t119 = (v6029 * v6025)
  t120 = (v6040 >> 0x3c)
  t121 = (v6049 >> 0x20)
  t122 = (v6051 >> (zext<64>(extract<7:0>(v6042)) & 0x3f))
  t123 = (v6058 ^ v6036)
  t124 = (v6065 * v6025)
  t125 = (v6072 ^ v5807)
  t126 = (v6375 + v6076)
  t127 = (v6445 + v6437)
  t128 = (v6516 - v6518)
  t129 = -(v6518)
  t130 = (v6977 - v6979)
  t131 = (v6989 + v6979)
  t132 = (v7001 * v6993)
  t133 = (v7003 - v6975)
  t134 = -(v6975)
  t135 = (v7107 + v7099)
  t136 = (v7230 + v5431)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2844)
  t222 = extract<55:48>(v2844)
  t223 = extract<47:40>(v2844)
  t224 = extract<39:32>(v2844)
  t225 = extract<31:24>(v2844)
  t226 = extract<23:16>(v2844)
  t227 = extract<15:8>(v2844)
  t228 = extract<63:56>(v2857)
  t229 = extract<55:48>(v2857)
  t230 = extract<47:40>(v2857)
  t231 = extract<39:32>(v2857)
  t232 = extract<31:24>(v2857)
  t233 = extract<23:16>(v2857)
  t234 = extract<15:8>(v2857)
  t235 = extract<63:56>(v2883)
  t236 = extract<55:48>(v2883)
  t237 = extract<47:40>(v2883)
  t238 = extract<39:32>(v2883)
  t239 = extract<31:24>(v2883)
  t240 = extract<23:16>(v2883)
  t241 = extract<15:8>(v2883)
  t242 = extract<63:56>(v3001)
  t243 = extract<55:48>(v3001)
  t244 = extract<47:40>(v3001)
  t245 = extract<39:32>(v3001)
  t246 = extract<31:24>(v3001)
  t247 = extract<23:16>(v3001)
  t248 = extract<15:8>(v3001)
  t249 = extract<63:56>(v3014)
  t250 = extract<55:48>(v3014)
  t251 = extract<47:40>(v3014)
  t252 = extract<39:32>(v3014)
  t253 = extract<31:24>(v3014)
  t254 = extract<23:16>(v3014)
  t255 = extract<15:8>(v3014)
  t256 = extract<63:56>(v3027)
  t257 = extract<55:48>(v3027)
  t258 = extract<47:40>(v3027)
  t259 = extract<39:32>(v3027)
  t260 = extract<31:24>(v3027)
  t261 = extract<23:16>(v3027)
  t262 = extract<15:8>(v3027)
  t263 = (v5179 - v5186)
  t264 = (v5258 - v5265)
  t265 = (v5348 - v5355)
  t266 = extract<63:56>(v5431)
  t267 = extract<55:48>(v5431)
  t268 = extract<47:40>(v5431)
  t269 = extract<39:32>(v5431)
  t270 = extract<31:24>(v5431)
  t271 = extract<23:16>(v5431)
  t272 = extract<15:8>(v5431)
  t273 = extract<63:56>(v6777)
  t274 = extract<55:48>(v6777)
  t275 = extract<47:40>(v6777)
  t276 = extract<39:32>(v6777)
  t277 = extract<31:24>(v6777)
  t278 = extract<23:16>(v6777)
  t279 = extract<15:8>(v6777)
  t280 = extract<63:56>(v6827)
  t281 = extract<55:48>(v6827)
  t282 = extract<47:40>(v6827)
  t283 = extract<39:32>(v6827)
  t284 = extract<31:24>(v6827)
  t285 = extract<23:16>(v6827)
  t286 = extract<15:8>(v6827)
  t287 = extract<63:56>(v6960)
  t288 = extract<55:48>(v6960)
  t289 = extract<47:40>(v6960)
  t290 = extract<39:32>(v6960)
  t291 = extract<31:24>(v6960)
  t292 = extract<23:16>(v6960)
  t293 = extract<15:8>(v6960)
  t294 = extract<63:56>(v7080)
  t295 = extract<55:48>(v7080)
  t296 = extract<47:40>(v7080)
  t297 = extract<39:32>(v7080)
  t298 = extract<31:24>(v7080)
  t299 = extract<23:16>(v7080)
  t300 = extract<15:8>(v7080)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425d5ec5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c26232: mov rbp, rsp
    rbp = v2809;

    // 0x140c2623c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c26247: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c26253: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c2626b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140c26274: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c2627c: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x140c2629f: mov rax, rdx
    rax = v2896;

    // 0x140c262a2: mov r10, rdx
    r10 = v2896;

    // 0x140c262c9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c262dc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140c262e8: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c262f4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140c26300: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c2630f: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140c2631b: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x140c26350: mov r11, r9
    r11 = v3088;

    // 0x140c26360: mov r15, rcx
    r15 = v3075;

    // 0x140c26363: mov r10, rcx
    r10 = v3075;

    // 0x140c26366: xor r15, r14
    r15 = v3106;

    // 0x140c2636d: mov rcx, r15
    rcx = v3119;

    // 0x140c26374: mov rdx, r15
    rdx = v3119;

    // 0x140c2639c: mov r15, r10
    r15 = v3110;

    // 0x140c2639f: xor r15, r14
    r15 = v3169;

    // 0x140c263a6: mov rcx, r15
    rcx = v3180;

    // 0x140c263ad: mov r11, r15
    r11 = v3180;

    // 0x140c263d8: mov r15, r10
    r15 = v3110;

    // 0x140c263df: xor r15, rdx
    r15 = v3236;

    // 0x140c263e6: mov rcx, r15
    rcx = v3258;

    // 0x140c263f4: mov r12, r15
    r12 = v3258;

    // 0x140c2641b: or rcx, r14
    rcx = v3229;

    // 0x140c2642b: mov r15, r10
    r15 = v3110;

    // 0x140c2642e: xor r15, r14
    r15 = v3352;

    // 0x140c26435: mov rcx, r15
    rcx = v3363;

    // 0x140c2643c: mov r12, r15
    r12 = v3363;

    // 0x140c26477: imul rbx, rcx
    rbx = v3150;

    // 0x140c2647b: mov rsi, rcx
    rsi = v3424;

    // 0x140c264cc: mov r10, rdx
    r10 = v3553;

    // 0x140c264d3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2896;

    // 0x140c2650e: sub rcx, rax
    rcx = v3627;

    // 0x140c2651e: imul rdx, rsi
    rdx = v3615;

    // 0x140c26528: add r11, rax
    r11 = v3665;

    // 0x140c2652f: add r11, r8
    r11 = v3673;

    // 0x140c26537: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2988;

    // 0x140c2653b: mov rsi, rcx
    rsi = v3695;

    // 0x140c26541: mov rdi, rcx
    rdi = v3695;

    // 0x140c26544: mov r10, rcx
    r10 = v3695;

    // 0x140c26555: mov rax, r14
    rax = v3724;

    // 0x140c26563: mov r8, r13
    r8 = v3737;

    // 0x140c26571: add r8, r15
    r8 = v3750;

    // 0x140c26574: mov r12, r8
    r12 = v3754;

    // 0x140c26577: add r8, rax
    r8 = v3730;

    // 0x140c265cb: mov rsi, r10
    rsi = v3708;

    // 0x140c265f0: mov rdi, rcx
    rdi = v3781;

    // 0x140c266ba: mov rdi, rsi
    rdi = v4259;

    // 0x140c266cb: mov r8, r10
    r8 = v3708;

    // 0x140c266ce: mov rsi, r10
    rsi = v3708;

    // 0x140c266d1: xor rsi, rdx
    rsi = v4304;

    // 0x140c266d8: mov rcx, rsi
    rcx = v4317;

    // 0x140c266df: mov r9, rsi
    r9 = v4317;

    // 0x140c26707: mov rsi, r8
    rsi = v4306;

    // 0x140c2670a: xor rsi, rax
    rsi = v4367;

    // 0x140c26711: mov rcx, rsi
    rcx = v4378;

    // 0x140c26718: mov rdx, rsi
    rdx = v4378;

    // 0x140c26736: mov rbx, r8
    rbx = v4306;

    // 0x140c26739: mov r15, r8
    r15 = v4306;

    // 0x140c2673c: xor rbx, rsi
    rbx = v4425;

    // 0x140c26743: mov rcx, rbx
    rcx = v4438;

    // 0x140c2674a: mov rax, rbx
    rax = v4438;

    // 0x140c26751: shr rax, cl
    rax = v4453;

    // 0x140c26775: mov rsi, r15
    rsi = v4429;

    // 0x140c26778: xor rsi, rdx
    rsi = v4495;

    // 0x140c2677f: mov rcx, rsi
    rcx = v4506;

    // 0x140c26786: mov rbx, rsi
    rbx = v4506;

    // 0x140c267b9: add r10, rdi
    r10 = v4291;

    // 0x140c267ce: mov rsi, r15
    rsi = v4429;

    // 0x140c267d1: xor rsi, rdx
    rsi = v4599;

    // 0x140c267d8: mov rcx, rsi
    rcx = v4610;

    // 0x140c267df: mov rbx, rsi
    rbx = v4610;

    // 0x140c26811: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3014;

    // 0x140c26815: mov rsi, rdi
    rsi = v4678;

    // 0x140c26818: xor rsi, rdx
    rsi = t1;

    // 0x140c2681b: imul rsi, rdx
    rsi = t2;

    // 0x140c2681f: mov rcx, rsi
    rcx = v4689;

    // 0x140c26822: shr rcx, 0x3c
    rcx = t3;

    // 0x140c26826: mov r9, rsi
    r9 = v4689;

    // 0x140c26829: shr r9, 0x20
    r9 = t4;

    // 0x140c2682d: shr r9, cl
    r9 = t5;

    // 0x140c26833: xor r9, rsi
    r9 = t6;

    // 0x140c26836: imul r9, rdx
    r9 = t7;

    // 0x140c26844: mov rsi, rdi
    rsi = v4678;

    // 0x140c26847: xor rsi, rax
    rsi = t8;

    // 0x140c2684a: imul rsi, rax
    rsi = t9;

    // 0x140c2684e: mov rcx, rsi
    rcx = v4747;

    // 0x140c26851: shr rcx, 0x3c
    rcx = t10;

    // 0x140c26855: mov rdx, rsi
    rdx = v4747;

    // 0x140c26858: shr rdx, 0x20
    rdx = t11;

    // 0x140c2685c: shr rdx, cl
    rdx = t12;

    // 0x140c2685f: xor rdx, rsi
    rdx = t13;

    // 0x140c26862: imul rdx, rax
    rdx = t14;

    // 0x140c26866: xor rdx, r9
    rdx = t15;

    // 0x140c26873: mov rbx, rdi
    rbx = v4678;

    // 0x140c26876: xor rbx, rsi
    rbx = t16;

    // 0x140c26879: imul rbx, rsi
    rbx = t17;

    // 0x140c2687d: mov rcx, rbx
    rcx = v4805;

    // 0x140c26880: shr rcx, 0x3c
    rcx = t18;

    // 0x140c26884: mov rax, rbx
    rax = v4805;

    // 0x140c26887: shr rax, 0x20
    rax = t19;

    // 0x140c2688b: shr rax, cl
    rax = t20;

    // 0x140c26898: xor r14, rdx
    r14 = t21;

    // 0x140c2689b: xor rax, rbx
    rax = t22;

    // 0x140c2689e: imul rax, rsi
    rax = t23;

    // 0x140c268a2: xor rax, r9
    rax = t24;

    // 0x140c268af: xor rdi, rdx
    rdi = t25;

    // 0x140c268b2: imul rdi, rdx
    rdi = t26;

    // 0x140c268b6: mov rcx, rdi
    rcx = v4870;

    // 0x140c268b9: shr rcx, 0x3c
    rcx = t27;

    // 0x140c268bd: mov rsi, rdi
    rsi = v4870;

    // 0x140c268c0: shr rsi, 0x20
    rsi = t28;

    // 0x140c268c4: shr rsi, cl
    rsi = t29;

    // 0x140c268d1: xor rcx, rax
    rcx = t30;

    // 0x140c268d4: or rcx, r14
    rcx = t31;

    // 0x140c268d7: xor rsi, rdi
    rsi = t32;

    // 0x140c268da: imul rsi, rdx
    rsi = t33;

    // 0x140c268de: xor rsi, r9
    rsi = t34;

    // 0x140c268eb: xor rax, rsi
    rax = t35;

    // 0x140c268f2: or rax, rcx
    rax = t36;

    // 0x140c268fa: setne cl
    rcx = t37;

    // 0x140c268fd: mov r14, qword ptr [rbp - 0x20]
    r14 = v3553;

    // 0x140c26912: sub rdi, r8
    rdi = v4977;

    // 0x140c26919: add rdi, r8
    rdi = v4942;

    // 0x140c26926: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3001;

    // 0x140c2692a: mov r8, rbx
    r8 = v5001;

    // 0x140c2692d: xor r8, rax
    r8 = t38;

    // 0x140c26930: imul r8, rax
    r8 = t39;

    // 0x140c26934: mov rcx, r8
    rcx = v5012;

    // 0x140c26937: shr rcx, 0x3c
    rcx = t40;

    // 0x140c2693b: mov rdx, r8
    rdx = v5012;

    // 0x140c2693e: shr rdx, 0x20
    rdx = t41;

    // 0x140c26942: shr rdx, cl
    rdx = t42;

    // 0x140c2694f: mov r9, rbx
    r9 = v5001;

    // 0x140c26952: mov r12, rbx
    r12 = v5001;

    // 0x140c26955: xor r9, rsi
    r9 = t43;

    // 0x140c26958: imul r9, rsi
    r9 = t44;

    // 0x140c2695c: mov rcx, r9
    rcx = v5054;

    // 0x140c2695f: shr rcx, 0x3c
    rcx = t45;

    // 0x140c26963: mov rbx, r9
    rbx = v5054;

    // 0x140c26966: shr rbx, 0x20
    rbx = t46;

    // 0x140c2696a: shr rbx, cl
    rbx = t47;

    // 0x140c2696d: xor rdx, r8
    rdx = t48;

    // 0x140c26970: imul rdx, rax
    rdx = t49;

    // 0x140c26974: xor rbx, r9
    rbx = t50;

    // 0x140c26977: imul rbx, rsi
    rbx = t51;

    // 0x140c2698d: mov rax, r14
    rax = v4957;

    // 0x140c2699f: sub r15, rdi
    r15 = v5152;

    // 0x140c269a6: mov r14, rax
    r14 = v5150;

    // 0x140c269ad: xor rbx, rdx
    rbx = t52;

    // 0x140c269bd: sete al
    rax = t53;

    // 0x140c269ca: mov r8, r12
    r8 = v5045;

    // 0x140c269cd: xor r8, rsi
    r8 = t54;

    // 0x140c269d0: imul r8, rsi
    r8 = t55;

    // 0x140c269d4: mov rcx, r8
    rcx = v5209;

    // 0x140c269d7: shr rcx, 0x3c
    rcx = t56;

    // 0x140c269db: mov r9, r8
    r9 = v5209;

    // 0x140c269de: shr r9, 0x20
    r9 = t57;

    // 0x140c269e2: shr r9, cl
    r9 = t58;

    // 0x140c269e5: xor r9, r8
    r9 = t59;

    // 0x140c269e8: imul r9, rsi
    r9 = t60;

    // 0x140c269f1: xor r9, rdx
    r9 = t61;

    // 0x140c26a01: sete al
    rax = t62;

    // 0x140c26a0e: mov r8, r12
    r8 = v5045;

    // 0x140c26a11: xor r8, rsi
    r8 = t63;

    // 0x140c26a14: imul r8, rsi
    r8 = t64;

    // 0x140c26a18: mov rcx, r8
    rcx = v5288;

    // 0x140c26a1b: shr rcx, 0x3c
    rcx = t65;

    // 0x140c26a1f: mov r9, r8
    r9 = v5288;

    // 0x140c26a22: shr r9, 0x20
    r9 = t66;

    // 0x140c26a26: shr r9, cl
    r9 = t67;

    // 0x140c26a37: xor r9, r8
    r9 = t68;

    // 0x140c26a3a: imul r9, rsi
    r9 = t69;

    // 0x140c26a40: xor r9, rdx
    r9 = t70;

    // 0x140c26a55: sete cl
    rcx = t71;

    // 0x140c26a5d: mov rbx, rcx
    rbx = v5371;

    // 0x140c26a6a: mov rsi, r12
    rsi = v5045;

    // 0x140c26a6d: xor rsi, rax
    rsi = t72;

    // 0x140c26a70: imul rsi, rax
    rsi = t73;

    // 0x140c26a74: mov rcx, rsi
    rcx = v5391;

    // 0x140c26a77: shr rcx, 0x3c
    rcx = t74;

    // 0x140c26a7b: mov r8, rsi
    r8 = v5391;

    // 0x140c26a7e: shr r8, 0x20
    r8 = t75;

    // 0x140c26a82: shr r8, cl
    r8 = t76;

    // 0x140c26a85: xor r8, rsi
    r8 = t77;

    // 0x140c26a88: imul r8, rax
    r8 = t78;

    // 0x140c26a8c: xor r8, rdx
    r8 = t79;

    // 0x140c26a96: mov rax, r8
    rax = v5431;

    // 0x140c26a99: sub rax, rdi
    rax = v5449;

    // 0x140c26a9c: sub rax, r15
    rax = v5451;

    // 0x140c26aa9: add r8, rax
    r8 = t80;

    // 0x140c26ab6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3110;

    // 0x140c26aba: xor rdx, rax
    rdx = v5477;

    // 0x140c26ac1: mov rcx, rdx
    rcx = v5488;

    // 0x140c26ac8: mov rsi, rdx
    rsi = v5488;

    // 0x140c26acf: shr rsi, cl
    rsi = v5503;

    // 0x140c26ae5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2917;

    // 0x140c26ae9: mov rax, qword ptr [rbp - 0x18]
    rax = v2898;

    // 0x140c26b10: add rcx, rdi
    rcx = v4991;

    // 0x140c26b24: sub rdx, rcx
    rdx = v5628;

    // 0x140c26b39: mov rax, rsi
    rax = v5528;

    // 0x140c26b3c: sub rax, rdi
    rax = v5661;

    // 0x140c26b3f: sub rax, r15
    rax = v5663;

    // 0x140c26b42: sub rax, r8
    rax = v5671;

    // 0x140c26b45: sub rax, rdx
    rax = v5679;

    // 0x140c26b55: mov r11, rcx
    r11 = v5697;

    // 0x140c26b62: mov r12, qword ptr [rbp - 0x78]
    r12 = v2883;

    // 0x140c26b66: mov rdi, r12
    rdi = v5709;

    // 0x140c26b69: xor rdi, rdx
    rdi = t81;

    // 0x140c26b6c: imul rdi, rdx
    rdi = t82;

    // 0x140c26b70: mov rcx, rdi
    rcx = v5720;

    // 0x140c26b73: shr rcx, 0x3c
    rcx = t83;

    // 0x140c26b77: mov rsi, rdi
    rsi = v5720;

    // 0x140c26b7a: shr rsi, 0x20
    rsi = t84;

    // 0x140c26b7e: shr rsi, cl
    rsi = t85;

    // 0x140c26b8b: mov r9, r12
    r9 = v5709;

    // 0x140c26b8e: xor r9, r8
    r9 = t86;

    // 0x140c26b91: imul r9, r8
    r9 = t87;

    // 0x140c26b95: mov rcx, r9
    rcx = v5760;

    // 0x140c26b98: shr rcx, 0x3c
    rcx = t88;

    // 0x140c26b9c: mov rax, r9
    rax = v5760;

    // 0x140c26b9f: shr rax, 0x20
    rax = t89;

    // 0x140c26ba3: shr rax, cl
    rax = t90;

    // 0x140c26ba6: xor rsi, rdi
    rsi = t91;

    // 0x140c26ba9: imul rsi, rdx
    rsi = t92;

    // 0x140c26bad: xor rax, r9
    rax = t93;

    // 0x140c26bb0: imul rax, r8
    rax = t94;

    // 0x140c26bb4: xor rsi, rax
    rsi = t95;

    // 0x140c26bc1: xor rdx, rsi
    rdx = t96;

    // 0x140c26bce: mov rdi, r12
    rdi = v5709;

    // 0x140c26bd1: xor rdi, rsi
    rdi = t97;

    // 0x140c26bd4: imul rdi, rsi
    rdi = t98;

    // 0x140c26bd8: mov rcx, rdi
    rcx = v5838;

    // 0x140c26bdb: shr rcx, 0x3c
    rcx = t99;

    // 0x140c26bdf: mov r8, rdi
    r8 = v5838;

    // 0x140c26be2: shr r8, 0x20
    r8 = t100;

    // 0x140c26be6: shr r8, cl
    r8 = t101;

    // 0x140c26be9: xor r8, rdi
    r8 = t102;

    // 0x140c26bec: imul r8, rsi
    r8 = t103;

    // 0x140c26bf0: xor r8, rax
    r8 = t104;

    // 0x140c26bfd: xor rsi, r8
    rsi = t105;

    // 0x140c26c0a: mov r8, r12
    r8 = v5709;

    // 0x140c26c0d: xor r8, rdi
    r8 = t106;

    // 0x140c26c10: imul r8, rdi
    r8 = t107;

    // 0x140c26c14: mov rcx, r8
    rcx = v5905;

    // 0x140c26c17: shr rcx, 0x3c
    rcx = t108;

    // 0x140c26c1b: mov r9, r8
    r9 = v5905;

    // 0x140c26c1e: shr r9, 0x20
    r9 = t109;

    // 0x140c26c22: shr r9, cl
    r9 = t110;

    // 0x140c26c25: or rsi, rdx
    rsi = t111;

    // 0x140c26c28: xor r9, r8
    r9 = t112;

    // 0x140c26c2b: imul r9, rdi
    r9 = t113;

    // 0x140c26c2f: xor r9, rax
    r9 = t114;

    // 0x140c26c3c: xor rcx, r9
    rcx = t115;

    // 0x140c26c3f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3424;

    // 0x140c26c43: mov rdx, r10
    rdx = v5550;

    // 0x140c26c50: mov r9, r11
    r9 = v5990;

    // 0x140c26c53: or rcx, rsi
    rcx = t116;

    // 0x140c26c5b: sete cl
    rcx = t117;

    // 0x140c26c6e: mov rsi, r12
    rsi = v5709;

    // 0x140c26c71: xor rsi, rdx
    rsi = t118;

    // 0x140c26c74: imul rsi, rdx
    rsi = t119;

    // 0x140c26c78: mov rcx, rsi
    rcx = v6036;

    // 0x140c26c7b: shr rcx, 0x3c
    rcx = t120;

    // 0x140c26c7f: mov r10, rsi
    r10 = v6036;

    // 0x140c26c82: shr r10, 0x20
    r10 = t121;

    // 0x140c26c86: shr r10, cl
    r10 = t122;

    // 0x140c26c89: xor r10, rsi
    r10 = t123;

    // 0x140c26c8c: imul r10, rdx
    r10 = t124;

    // 0x140c26c90: xor r10, rax
    r10 = t125;

    // 0x140c26c93: mov r11, qword ptr [rbp - 0x28]
    r11 = v2988;

    // 0x140c26c97: mov rcx, r11
    rcx = v6083;

    // 0x140c26c9a: mov rax, qword ptr [rbp - 0x50]
    rax = v3040;

    // 0x140c26ca1: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6089;

    // 0x140c26ca9: mov rdi, rcx
    rdi = v6101;

    // 0x140c26cc5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4259;

    // 0x140c26cd0: mov rdx, r11
    rdx = v6141;

    // 0x140c26cd7: mov r8, rdx
    r8 = v6162;

    // 0x140c26ce1: mov r14, r13
    r14 = v4718;

    // 0x140c26d0a: mov r12, qword ptr [rbp - 0x20]
    r12 = v5150;

    // 0x140c26d0e: or r14, r12
    r14 = v6227;

    // 0x140c26d11: mov rsi, rbx
    rsi = v5378;

    // 0x140c26d18: or r14, rbx
    r14 = v5378;

    // 0x140c26d1b: mov r15, qword ptr [rbp - 0x40]
    r15 = v4959;

    // 0x140c26d1f: or r14, r15
    r14 = v6256;

    // 0x140c26d25: mov rdx, rcx
    rdx = v6139;

    // 0x140c26d28: add rdx, r8
    rdx = v6267;

    // 0x140c26d40: mov rdi, rcx
    rdi = v6294;

    // 0x140c26d51: add rax, r13
    rax = v6308;

    // 0x140c26d62: mov r8, rbx
    r8 = v6340;

    // 0x140c26d65: or rbx, rsi
    rbx = v6340;

    // 0x140c26d76: imul r11, rbx
    r11 = v6367;

    // 0x140c26d7a: mov r13, qword ptr [rbp - 0x88]
    r13 = v2831;

    // 0x140c26d91: add r11, r10
    r11 = t126;

    // 0x140c26d94: sub r10, qword ptr [rbp - 0xd0]
    r10 = v6076;

    // 0x140c26d9b: sub r10, qword ptr [rbp - 0xc8]
    r10 = v6401;

    // 0x140c26da2: sub r10, qword ptr [rbp - 0xc0]
    r10 = v6409;

    // 0x140c26da9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5646;

    // 0x140c26db0: sub r10, rdx
    r10 = v6417;

    // 0x140c26db3: mov rsi, r9
    rsi = v5994;

    // 0x140c26db6: sub r10, r9
    r10 = v6427;

    // 0x140c26dc3: add rax, r10
    rax = t127;

    // 0x140c26dc6: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5609;

    // 0x140c26dcd: add r9, r13
    r9 = v6373;

    // 0x140c26dd0: add r9, rdx
    r9 = v6457;

    // 0x140c26dd3: add r9, rsi
    r9 = v6465;

    // 0x140c26de3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6007;

    // 0x140c26deb: add rdx, rax
    rdx = v6483;

    // 0x140c26df2: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2844;

    // 0x140c26df9: mov r10, qword ptr [rbp - 0x78]
    r10 = v2883;

    // 0x140c26dfd: sub r13, r10
    r13 = t128;

    // 0x140c26e00: mov rax, qword ptr [rbp - 0xe8]
    rax = v3540;

    // 0x140c26e07: sub rax, r10
    rax = t129;

    // 0x140c26e0e: add r10, r14
    r10 = v6518;

    // 0x140c26e11: sub rax, r14
    rax = v6530;

    // 0x140c26e14: sub r13, r14
    r13 = v6520;

    // 0x140c26e17: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5561;

    // 0x140c26e1f: add r10, rax
    r10 = v6542;

    // 0x140c26e22: sub r13, rax
    r13 = v6558;

    // 0x140c26e37: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6162;

    // 0x140c26e3e: add r14, rdi
    r14 = v6304;

    // 0x140c26e41: mov r9, qword ptr [rbp - 0x28]
    r9 = v6141;

    // 0x140c26e45: sub r9, r14
    r9 = v6604;

    // 0x140c26e48: mov r14, qword ptr [rbp - 0x10]
    r14 = v6269;

    // 0x140c26e4f: sub rax, rdi
    rax = v6616;

    // 0x140c26e56: mov r12, qword ptr [rbp - 0x50]
    r12 = v6124;

    // 0x140c26e5d: sub r12, rdi
    r12 = v6638;

    // 0x140c26e64: sub r9, rax
    r9 = v6606;

    // 0x140c26e67: sub r12, rax
    r12 = v6646;

    // 0x140c26e6e: or r8, rdx
    r8 = v6347;

    // 0x140c26e71: or r8, rsi
    r8 = v6680;

    // 0x140c26e74: mov rax, qword ptr [rbp - 0x68]
    rax = v5378;

    // 0x140c26e78: or r8, rax
    r8 = v6687;

    // 0x140c26e7b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5972;

    // 0x140c26e7f: or r8, rdi
    r8 = v6696;

    // 0x140c26e82: sub rcx, r14
    rcx = v6294;

    // 0x140c26e89: sub r9, rcx
    r9 = v6656;

    // 0x140c26e8c: mov rax, r9
    rax = v6724;

    // 0x140c26e93: sub r12, rcx
    r12 = v6664;

    // 0x140c26e96: sub r12, rax
    r12 = v6738;

    // 0x140c26e99: mov rdx, rdi
    rdx = v6703;

    // 0x140c26ea0: mov rdi, r12
    rdi = v6756;

    // 0x140c26ea7: or rdx, rsi
    rdx = v6491;

    // 0x140c26eae: add r13, r10
    r13 = v6572;

    // 0x140c26eb1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x140c26eb8: mov r10, qword ptr [rbp - 8]
    r10 = v6497;

    // 0x140c26ecf: imul r10, r8
    r10 = v6811;

    // 0x140c26ee0: imul r13, qword ptr [rbp - 0x110]
    r13 = v2857;

    // 0x140c26ef7: imul r10, r8
    r10 = v6842;

    // 0x140c26f08: imul r13, qword ptr [rbp - 0x118]
    r13 = v2870;

    // 0x140c26f15: add r14, qword ptr [rbp - 0x10]
    r14 = v6269;

    // 0x140c26f19: add r14, rcx
    r14 = v6873;

    // 0x140c26f1c: add r14, rax
    r14 = v6881;

    // 0x140c26f1f: sub r9, rax
    r9 = v6724;

    // 0x140c26f22: add r14, rdi
    r14 = v6889;

    // 0x140c26f25: sub r9, rdi
    r9 = v6897;

    // 0x140c26f2c: add r9, r14
    r9 = v6905;

    // 0x140c26f41: imul rax, r8
    rax = v6944;

    // 0x140c26f52: imul rcx, qword ptr [rbp - 0x70]
    rcx = v3001;

    // 0x140c26f5f: mov r8, qword ptr [rbp - 0x108]
    r8 = v3027;

    // 0x140c26f66: mov rax, r8
    rax = v6975;

    // 0x140c26f69: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3053;

    // 0x140c26f70: sub rax, rcx
    rax = t130;

    // 0x140c26f73: imul rax, qword ptr [rbp - 0x38]
    rax = v6981;

    // 0x140c26f78: add rax, rcx
    rax = t131;

    // 0x140c26f85: imul rcx, rax
    rcx = t132;

    // 0x140c26f89: sub rcx, r8
    rcx = t133;

    // 0x140c26f8c: mov r9, qword ptr [rbp - 0x68]
    r9 = v5378;

    // 0x140c26f97: mov rax, qword ptr [rbp - 0x80]
    rax = v3110;

    // 0x140c26f9b: sub rax, r8
    rax = t134;

    // 0x140c26f9e: sub rax, r15
    rax = v7030;

    // 0x140c26fa1: mov r14, qword ptr [rbp - 0x18]
    r14 = v5561;

    // 0x140c26fa9: add rax, r15
    rax = v7024;

    // 0x140c26fac: add r8, rax
    r8 = v6975;

    // 0x140c26fb6: add rax, r8
    rax = v7060;

    // 0x140c26fc1: sub r11, rbx
    r11 = v6393;

    // 0x140c26fce: add rax, r11
    rax = t135;

    // 0x140c26fdf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6349;

    // 0x140c26fe3: imul rcx, rsi
    rcx = v7121;

    // 0x140c26fe7: add rbx, rcx
    rbx = v7125;

    // 0x140c26ff7: add rcx, rax
    rcx = v7139;

    // 0x140c2700c: imul rax, rsi
    rax = v7166;

    // 0x140c2702f: imul rax, rsi
    rax = v7193;

    // 0x140c27052: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5150;

    // 0x140c27064: add rcx, rax
    rcx = v7228;

    // 0x140c27067: add rcx, qword ptr [rbp - 0xe0]
    rcx = t136;

    // 0x140c2707c: add rax, qword ptr [rbp - 0x88]
    rax = v2831;

    // 0x140c27094: add rsi, rcx
    rsi = v7262;

    // 0x140c2709f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6194;

    // 0x140c270a6: mov r10, qword ptr [rbp - 0x58]
    r10 = v6318;

    // 0x140c270aa: sub rsi, r10
    rsi = v7293;

    // 0x140c270b7: add rax, rsi
    rax = v7305;

    // 0x140c270be: sub rsi, rax
    rsi = v7297;

    // 0x140c270cb: add rdi, rsi
    rdi = v7327;

    // 0x140c270dc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4718;

    // 0x140c270e7: sub rsi, rdi
    rsi = v7319;

    // 0x140c270ea: mov r9, rdi
    r9 = v7337;

    // 0x140c270ed: add rcx, rsi
    rcx = v7341;

    // 0x140c270f4: sub rsi, rcx
    rsi = v7349;

    // 0x140c270f7: mov rdi, rsi
    rdi = v7371;

    // 0x140c27104: add rsi, rdi
    rsi = v7381;

    // 0x140c2710b: add r8, qword ptr [rbp - 0x90]
    r8 = v2971;

    // 0x140c27112: add r8, r10
    r8 = v7395;

    // 0x140c27115: add r8, rax
    r8 = v7403;

    // 0x140c27118: add r8, r9
    r8 = v7411;

    // 0x140c2711b: add r8, rcx
    r8 = v7419;

    // 0x140c2711e: add r8, rsi
    r8 = v7427;

    // 0x140c27139: pop rbp
    rbp = v2057;

    // 0x1403f79eb: mov rsp, r12
    rsp = v6785;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6777;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6827;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6858;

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
    rax = v6925;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6960;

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
    rdx = v7080;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f79fb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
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

    // 0x1403bd506: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425d5ed6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425d5ee4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1425d5ef6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1425d5f08: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1425d5f1d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140c26231: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c26240: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x72;
    *(uint8_t*)0x7fff001fedae = 0x9b;
    *(uint8_t*)0x7fff001fedad = 0x84;
    *(uint8_t*)0x7fff001fedac = 0x69;
    *(uint8_t*)0x7fff001fedab = 0x83;
    *(uint8_t*)0x7fff001fedaa = 0xd7;
    *(uint8_t*)0x7fff001feda9 = 0xd0;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x140c2624c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t221;
    *(uint8_t*)0x7fff001fed3e = t222;
    *(uint8_t*)0x7fff001fed3d = t223;
    *(uint8_t*)0x7fff001fed3c = t224;
    *(uint8_t*)0x7fff001fed3b = t225;
    *(uint8_t*)0x7fff001fed3a = t226;
    *(uint8_t*)0x7fff001fed39 = t227;
    *(uint64_t*)0x7fff001fed38 = v2844;

    // 0x140c26258: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t228;
    *(uint8_t*)0x7fff001fed26 = t229;
    *(uint8_t*)0x7fff001fed25 = t230;
    *(uint8_t*)0x7fff001fed24 = t231;
    *(uint8_t*)0x7fff001fed23 = t232;
    *(uint8_t*)0x7fff001fed22 = t233;
    *(uint8_t*)0x7fff001fed21 = t234;
    *(uint64_t*)0x7fff001fed20 = v2857;

    // 0x140c26264: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2870;

    // 0x140c26270: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t235;
    *(uint8_t*)0x7fff001fedbe = t236;
    *(uint8_t*)0x7fff001fedbd = t237;
    *(uint8_t*)0x7fff001fedbc = t238;
    *(uint8_t*)0x7fff001fedbb = t239;
    *(uint8_t*)0x7fff001fedba = t240;
    *(uint8_t*)0x7fff001fedb9 = t241;
    *(uint64_t*)0x7fff001fedb8 = v2883;

    // 0x140c26291: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbdd0d4c46829b5c2;

    // 0x140c262a5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2896;

    // 0x140c262d1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2971;

    // 0x140c262e4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2988;

    // 0x140c262f0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t242;
    *(uint8_t*)0x7fff001fedc6 = t243;
    *(uint8_t*)0x7fff001fedc5 = t244;
    *(uint8_t*)0x7fff001fedc4 = t245;
    *(uint8_t*)0x7fff001fedc3 = t246;
    *(uint8_t*)0x7fff001fedc2 = t247;
    *(uint8_t*)0x7fff001fedc1 = t248;
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x140c262fc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t249;
    *(uint8_t*)0x7fff001fedfe = t250;
    *(uint8_t*)0x7fff001fedfd = t251;
    *(uint8_t*)0x7fff001fedfc = t252;
    *(uint8_t*)0x7fff001fedfb = t253;
    *(uint8_t*)0x7fff001fedfa = t254;
    *(uint8_t*)0x7fff001fedf9 = t255;
    *(uint64_t*)0x7fff001fedf8 = v3014;

    // 0x140c26308: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t256;
    *(uint8_t*)0x7fff001fed2e = t257;
    *(uint8_t*)0x7fff001fed2d = t258;
    *(uint8_t*)0x7fff001fed2c = t259;
    *(uint8_t*)0x7fff001fed2b = t260;
    *(uint8_t*)0x7fff001fed2a = t261;
    *(uint8_t*)0x7fff001fed29 = t262;
    *(uint64_t*)0x7fff001fed28 = v3027;

    // 0x140c26317: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3040;

    // 0x140c26323: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9c;
    *(uint8_t*)0x7fff001fed36 = 0xb4;
    *(uint8_t*)0x7fff001fed35 = 0x7a;
    *(uint8_t*)0x7fff001fed34 = 0x2b;
    *(uint8_t*)0x7fff001fed33 = 0x94;
    *(uint8_t*)0x7fff001fed32 = 0xd6;
    *(uint8_t*)0x7fff001fed31 = 0xeb;
    *(uint64_t*)0x7fff001fed30 = v3053;

    // 0x140c263db: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3110;

    // 0x140c263ed: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140c26408: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3216;

    // 0x140c2645a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c2647e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3424;

    // 0x140c26485: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2917;

    // 0x140c264a4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe720acab2c2efe25;

    // 0x140c264b7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe720acab2c2efe26;

    // 0x140c264ba: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x140c264c2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3540;

    // 0x140c264cf: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3553;

    // 0x140c265b8: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c265c0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c265fa: cmp r15, r12
    *(bytes<0>*)<sym> = v3750;

    // 0x140c26601: cmp rcx, r12
    *(bytes<0>*)<sym> = v3781;

    // 0x140c26651: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c26664: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c2666e: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c26675: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c266bd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4259;

    // 0x140c26800: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x75d5606babf809cc;

    // 0x140c26904: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4959;

    // 0x140c26981: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0xceef97;

    // 0x140c26989: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5123;

    // 0x140c269a9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5150;

    // 0x140c269ba: cmp rbx, rax
    *(bytes<0>*)<sym> = t263;

    // 0x140c269fe: cmp r9, rax
    *(bytes<0>*)<sym> = t264;

    // 0x140c26a33: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x49;
    *(uint8_t*)0x7fff001ff00e = 0x42;
    *(uint8_t*)0x7fff001ff00d = 0xc9;
    *(uint8_t*)0x7fff001ff00c = 0xeb;
    *(uint8_t*)0x7fff001ff00b = 0xb2;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0x30;
    *(uint64_t*)0x7fff001ff008 = v4575;

    // 0x140c26a4d: cmp r9, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x140c26a8f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t266;
    *(uint8_t*)0x7fff001fed56 = t267;
    *(uint8_t*)0x7fff001fed55 = t268;
    *(uint8_t*)0x7fff001fed54 = t269;
    *(uint8_t*)0x7fff001fed53 = t270;
    *(uint8_t*)0x7fff001fed52 = t271;
    *(uint8_t*)0x7fff001fed51 = t272;
    *(uint64_t*)0x7fff001fed50 = v5431;

    // 0x140c26add: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xe0;
    *(uint8_t*)0x7fff001fedee = 0x2b;
    *(uint8_t*)0x7fff001feded = 0x7d;
    *(uint8_t*)0x7fff001fedec = 0xcb;
    *(uint8_t*)0x7fff001fedeb = 0x35;
    *(uint8_t*)0x7fff001fedea = 0xd9;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v5528;

    // 0x140c26af3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5561;

    // 0x140c26af7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5162;

    // 0x140c26b02: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5546;

    // 0x140c26b09: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4991;

    // 0x140c26b13: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5609;

    // 0x140c26b32: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5646;

    // 0x140c26c48: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5972;

    // 0x140c26c60: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6007;

    // 0x140c26cac: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6101;

    // 0x140c26cc1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6124;

    // 0x140c26ccc: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xb6;
    *(uint8_t*)0x7fff001fee0e = 0xbd;
    *(uint8_t*)0x7fff001fee0d = 0x36;
    *(uint8_t*)0x7fff001fee0c = 0x14;
    *(uint8_t*)0x7fff001fee0b = 0x4d;
    *(uint8_t*)0x7fff001fee0a = 0x50;
    *(uint8_t*)0x7fff001fee09 = 0xcf;
    *(uint64_t*)0x7fff001fee08 = v6141;

    // 0x140c26cda: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6162;

    // 0x140c26ce4: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4718;

    // 0x140c26cf9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6194;

    // 0x140c26d14: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5378;

    // 0x140c26d2b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x49;
    *(uint8_t*)0x7fff001fee26 = 0x42;
    *(uint8_t*)0x7fff001fee25 = 0xc9;
    *(uint8_t*)0x7fff001fee24 = 0xeb;
    *(uint8_t*)0x7fff001fee23 = 0xb2;
    *(uint8_t*)0x7fff001fee22 = 0xaf;
    *(uint8_t*)0x7fff001fee21 = 0x30;
    *(uint64_t*)0x7fff001fee20 = v6269;

    // 0x140c26d58: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6318;

    // 0x140c26d68: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6349;

    // 0x140c26dee: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xf2;
    *(uint8_t*)0x7fff001fee2e = 0xa2;
    *(uint8_t*)0x7fff001fee2d = 0x1c;
    *(uint8_t*)0x7fff001fee2c = 0x8;
    *(uint8_t*)0x7fff001fee2b = 0x5b;
    *(uint8_t*)0x7fff001fee2a = 0x7a;
    *(uint8_t*)0x7fff001fee29 = 0xc4;
    *(uint64_t*)0x7fff001fee28 = v6497;

    // 0x140c26ebc: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0xa2;
    *(uint8_t*)0x7fff001fee45 = 0x1c;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x5b;
    *(uint8_t*)0x7fff001fee42 = 0x7a;
    *(uint8_t*)0x7fff001fee41 = 0xc4;
    *(uint64_t*)0x7fff001fee40 = v6787;

    // 0x140c26ec0: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
    *(uint64_t*)0x7fff001fee48 = v6777;

    // 0x140c26ee8: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
    *(uint64_t*)0x7fff001fee70 = v6827;

    // 0x140c26f10: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6858;

    // 0x140c26f2f: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x49;
    *(uint8_t*)0x7fff001fef36 = 0x42;
    *(uint8_t*)0x7fff001fef35 = 0xc9;
    *(uint8_t*)0x7fff001fef34 = 0xeb;
    *(uint8_t*)0x7fff001fef33 = 0xb2;
    *(uint8_t*)0x7fff001fef32 = 0xaf;
    *(uint8_t*)0x7fff001fef31 = 0x30;
    *(uint64_t*)0x7fff001fef30 = v6925;

    // 0x140c26f57: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v6960;

    // 0x140c26fb9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
    *(uint64_t*)0x7fff001fefb0 = v7080;

    // 0x140c26ffa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x39;
    *(uint8_t*)0x7fff001fefde = 0x9f;
    *(uint8_t*)0x7fff001fefdd = 0xbf;
    *(uint8_t*)0x7fff001fefdc = 0x1c;
    *(uint8_t*)0x7fff001fefdb = 0x3a;
    *(uint8_t*)0x7fff001fefda = 0xc9;
    *(uint8_t*)0x7fff001fefd9 = 0xda;
    *(uint64_t*)0x7fff001fefd8 = v7147;

    // 0x140c2701d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x5d;
    *(uint8_t*)0x7fff001fefe6 = 0x94;
    *(uint8_t*)0x7fff001fefe5 = 0xd4;
    *(uint8_t*)0x7fff001fefe4 = 0x88;
    *(uint8_t*)0x7fff001fefe3 = 0x5f;
    *(uint8_t*)0x7fff001fefe2 = 0x4e;
    *(uint8_t*)0x7fff001fefe1 = 0x96;
    *(uint64_t*)0x7fff001fefe0 = v7174;

    // 0x140c27040: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xdd;
    *(uint8_t*)0x7fff001fefee = 0x2;
    *(uint8_t*)0x7fff001fefed = 0xc8;
    *(uint8_t*)0x7fff001fefec = 0xd3;
    *(uint8_t*)0x7fff001fefeb = 0x8e;
    *(uint8_t*)0x7fff001fefea = 0x9f;
    *(uint8_t*)0x7fff001fefe9 = 0xd7;
    *(uint64_t*)0x7fff001fefe8 = v7201;

    // 0x140c27097: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0x62;
    *(uint8_t*)0x7fff001feff6 = 0x7a;
    *(uint8_t*)0x7fff001feff5 = 0x6b;
    *(uint8_t*)0x7fff001feff4 = 0xd7;
    *(uint8_t*)0x7fff001feff3 = 0xa8;
    *(uint8_t*)0x7fff001feff2 = 0xab;
    *(uint8_t*)0x7fff001feff1 = 0x2e;
    *(uint64_t*)0x7fff001feff0 = v7274;

    // 0x1403f79ee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1403f79f3;

    // 0x1403f79fb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1403f79ff;

    // 0x4942c9ebb2af47c3: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = 0x5f;
```
