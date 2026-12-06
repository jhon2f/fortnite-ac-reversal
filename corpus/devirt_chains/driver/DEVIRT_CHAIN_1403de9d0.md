# Devirtualized pseudocode — chain driver_1403de9d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de9d0` |
| seed | `0xc0aba856898aa3d5` |
| insns_emulated | `4000` |
| expected_insns | `814` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1868` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 777 |
| raw mem_writes | 7319 |
| stmts after lifting | 8096 |
| constant-only writes before fold | 7426 |
| constant-only writes after fold  | 7426 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6822 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x186a
```

## CSE common sub-expressions

```
    t1 = (v2917 + v2844)
    t2 = (v2919 + v2910)
    t3 = (v2994 + v2844)
    t4 = (v2996 + v3017)
    t5 = (v2965 ^ v2055)
    t6 = (v3378 - v3380)
    t7 = zext<?>(v4738)
    t8 = concat(extract<63:8>(v4767), 0x0)
    t9 = (v5064 ^ v5062)
   t10 = (v5066 * v5062)
   t11 = (v5077 >> 0x3c)
   t12 = (v5086 >> 0x20)
   t13 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
   t14 = (v5095 ^ v5073)
   t15 = (v5112 * v5062)
   t16 = (v5125 ^ v5123)
   t17 = (v5127 * v5123)
   t18 = (v5138 >> 0x3c)
   t19 = (v5147 >> 0x20)
   t20 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
   t21 = (v5156 ^ v5134)
   t22 = (v5163 * v5123)
   t23 = (v5170 ^ v5119)
   t24 = (v5183 ^ v5181)
   t25 = (v5185 * v5181)
   t26 = (v5196 >> 0x3c)
   t27 = (v5205 >> 0x20)
   t28 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t29 = (v5221 ^ v5174)
   t30 = (v5214 ^ v5192)
   t31 = (v5230 * v5181)
   t32 = (v5237 ^ v5119)
   t33 = (v5248 ^ v5241)
   t34 = (v5250 | v5223)
   t35 = (v5266 ^ v5264)
   t36 = (v5268 * v5264)
   t37 = (v5279 >> 0x3c)
   t38 = (v5288 >> 0x20)
   t39 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t40 = (v5297 ^ v5275)
   t41 = (v5304 * v5264)
   t42 = (v5311 ^ v5119)
   t43 = (v5322 ^ v5315)
   t44 = (v5324 | v5257)
   t45 = concat(0x0, ((v5366 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5372)
   t47 = (v5384 ^ v5382)
   t48 = (v5386 * v5382)
   t49 = (v5397 >> 0x3c)
   t50 = (v5406 >> 0x20)
   t51 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
   t52 = (v5422 - v4697)
   t53 = (v5380 | v5344)
   t54 = (v5424 * v5445)
   t55 = (v5452 + v4697)
   t56 = (v5415 ^ v5393)
   t57 = (v5464 * v5471)
   t58 = (v5473 ^ v5119)
   t59 = (v5484 - v4286)
   t60 = (v5508 - v5346)
   t61 = (v5524 + v5516)
   t62 = (v5526 * v5432)
   t63 = (v5570 + v5578)
   t64 = (v5603 - v5605)
   t65 = (v5666 - v5605)
   t66 = (v5605 + v5658)
   t67 = (v5673 - v5658)
   t68 = (v5697 + v5689)
   t69 = (v5699 * v5445)
   t70 = (v5707 + v5681)
   t71 = (v5761 - v5757)
   t72 = (v5777 * v5445)
   t73 = (v5785 + v5769)
   t74 = (v5808 - v4695)
   t75 = (v5810 * v5445)
   t76 = (v5818 + v4695)
   t77 = (v5854 - v5852)
   t78 = (v5868 - v5852)
   t79 = (v5852 + v5864)
   t80 = (v5870 - v5864)
   t81 = (v5886 * v5445)
   t82 = (v5894 + v5878)
   t83 = (v5908 + v5919)
   t84 = (v5921 & v5906)
   t85 = (v5930 >> 0x2a)
   t86 = zext<?>(v5960)
   t87 = (v5961 << 0x2a)
   t88 = (v5980 | v5923)
   t89 = (v5994 - v5987)
   t90 = (v4695 - v5987)
   t91 = (v6008 - v6004)
   t92 = (v6016 * v5445)
   t93 = (v6024 + v6004)
   t94 = (v6028 + v5987)
   t95 = (v6782 * v5380)
   t96 = (v6818 + v6790)
   t97 = (v6834 + v6826)
   t98 = (v6836 + v5582)
   t99 = extract<63:56>(v2048)
  t100 = extract<55:48>(v2048)
  t101 = extract<47:40>(v2048)
  t102 = extract<39:32>(v2048)
  t103 = extract<31:24>(v2048)
  t104 = extract<23:16>(v2048)
  t105 = extract<15:8>(v2048)
  t106 = extract<63:56>(v2050)
  t107 = extract<55:48>(v2050)
  t108 = extract<47:40>(v2050)
  t109 = extract<39:32>(v2050)
  t110 = extract<31:24>(v2050)
  t111 = extract<23:16>(v2050)
  t112 = extract<15:8>(v2050)
  t113 = extract<63:56>(v2054)
  t114 = extract<55:48>(v2054)
  t115 = extract<47:40>(v2054)
  t116 = extract<39:32>(v2054)
  t117 = extract<31:24>(v2054)
  t118 = extract<23:16>(v2054)
  t119 = extract<15:8>(v2054)
  t120 = extract<63:56>(v2058)
  t121 = extract<55:48>(v2058)
  t122 = extract<47:40>(v2058)
  t123 = extract<39:32>(v2058)
  t124 = extract<31:24>(v2058)
  t125 = extract<23:16>(v2058)
  t126 = extract<15:8>(v2058)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2051)
  t135 = extract<55:48>(v2051)
  t136 = extract<47:40>(v2051)
  t137 = extract<39:32>(v2051)
  t138 = extract<31:24>(v2051)
  t139 = extract<23:16>(v2051)
  t140 = extract<15:8>(v2051)
  t141 = extract<63:56>(v2053)
  t142 = extract<55:48>(v2053)
  t143 = extract<47:40>(v2053)
  t144 = extract<39:32>(v2053)
  t145 = extract<31:24>(v2053)
  t146 = extract<23:16>(v2053)
  t147 = extract<15:8>(v2053)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2057)
  t156 = extract<55:48>(v2057)
  t157 = extract<47:40>(v2057)
  t158 = extract<39:32>(v2057)
  t159 = extract<31:24>(v2057)
  t160 = extract<23:16>(v2057)
  t161 = extract<15:8>(v2057)
  t162 = extract<63:56>(v2403)
  t163 = extract<55:48>(v2403)
  t164 = extract<47:40>(v2403)
  t165 = extract<39:32>(v2403)
  t166 = extract<31:24>(v2403)
  t167 = extract<23:16>(v2403)
  t168 = extract<15:8>(v2403)
  t169 = extract<63:56>(v2059)
  t170 = extract<55:48>(v2059)
  t171 = extract<47:40>(v2059)
  t172 = extract<39:32>(v2059)
  t173 = extract<31:24>(v2059)
  t174 = extract<23:16>(v2059)
  t175 = extract<15:8>(v2059)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v2927)
  t184 = extract<55:48>(v2927)
  t185 = extract<47:40>(v2927)
  t186 = extract<39:32>(v2927)
  t187 = extract<31:24>(v2927)
  t188 = extract<23:16>(v2927)
  t189 = extract<15:8>(v2927)
  t190 = extract<63:56>(v3024)
  t191 = extract<55:48>(v3024)
  t192 = extract<47:40>(v3024)
  t193 = extract<39:32>(v3024)
  t194 = extract<31:24>(v3024)
  t195 = extract<23:16>(v3024)
  t196 = extract<15:8>(v3024)
  t197 = extract<63:56>(v3345)
  t198 = extract<55:48>(v3345)
  t199 = extract<47:40>(v3345)
  t200 = extract<39:32>(v3345)
  t201 = extract<31:24>(v3345)
  t202 = extract<23:16>(v3345)
  t203 = extract<15:8>(v3345)
  t204 = extract<63:56>(v3390)
  t205 = extract<55:48>(v3390)
  t206 = extract<47:40>(v3390)
  t207 = extract<39:32>(v3390)
  t208 = extract<31:24>(v3390)
  t209 = extract<23:16>(v3390)
  t210 = extract<15:8>(v3390)
  t211 = extract<63:56>(v4669)
  t212 = extract<55:48>(v4669)
  t213 = extract<47:40>(v4669)
  t214 = extract<39:32>(v4669)
  t215 = extract<31:24>(v4669)
  t216 = extract<23:16>(v4669)
  t217 = extract<15:8>(v4669)
  t218 = extract<63:56>(v4682)
  t219 = extract<55:48>(v4682)
  t220 = extract<47:40>(v4682)
  t221 = extract<39:32>(v4682)
  t222 = extract<31:24>(v4682)
  t223 = extract<23:16>(v4682)
  t224 = extract<15:8>(v4682)
  t225 = extract<63:56>(v4712)
  t226 = extract<55:48>(v4712)
  t227 = extract<47:40>(v4712)
  t228 = extract<39:32>(v4712)
  t229 = extract<31:24>(v4712)
  t230 = extract<23:16>(v4712)
  t231 = extract<15:8>(v4712)
  t232 = extract<31:0>(v2059)
  t233 = extract<63:56>(v4739)
  t234 = extract<55:48>(v4739)
  t235 = extract<47:40>(v4739)
  t236 = extract<39:32>(v4739)
  t237 = extract<63:56>(v4752)
  t238 = extract<55:48>(v4752)
  t239 = extract<47:40>(v4752)
  t240 = extract<39:32>(v4752)
  t241 = extract<31:24>(v4752)
  t242 = extract<23:16>(v4752)
  t243 = extract<15:8>(v4752)
  t244 = extract<63:56>(v4767)
  t245 = extract<55:48>(v4767)
  t246 = extract<47:40>(v4767)
  t247 = extract<39:32>(v4767)
  t248 = extract<31:24>(v4767)
  t249 = extract<23:16>(v4767)
  t250 = extract<15:8>(v4767)
  t251 = (extract<31:0>(v5370) & 0x1)
  t252 = extract<63:56>(v5380)
  t253 = extract<55:48>(v5380)
  t254 = extract<47:40>(v5380)
  t255 = extract<39:32>(v5380)
  t256 = extract<31:24>(v5372)
  t257 = extract<23:16>(v5372)
  t258 = extract<15:8>(v5372)
  t259 = extract<63:56>(v5582)
  t260 = extract<55:48>(v5582)
  t261 = extract<47:40>(v5582)
  t262 = extract<39:32>(v5582)
  t263 = extract<31:24>(v5582)
  t264 = extract<23:16>(v5582)
  t265 = extract<15:8>(v5582)
  t266 = extract<63:56>(v5590)
  t267 = extract<55:48>(v5590)
  t268 = extract<47:40>(v5590)
  t269 = extract<39:32>(v5590)
  t270 = extract<31:24>(v5590)
  t271 = extract<23:16>(v5590)
  t272 = extract<15:8>(v5590)
  t273 = extract<63:56>(v5711)
  t274 = extract<55:48>(v5711)
  t275 = extract<47:40>(v5711)
  t276 = extract<39:32>(v5711)
  t277 = extract<31:24>(v5711)
  t278 = extract<23:16>(v5711)
  t279 = extract<15:8>(v5711)
  t280 = extract<63:56>(v5789)
  t281 = extract<55:48>(v5789)
  t282 = extract<47:40>(v5789)
  t283 = extract<39:32>(v5789)
  t284 = extract<31:24>(v5789)
  t285 = extract<23:16>(v5789)
  t286 = extract<15:8>(v5789)
  t287 = extract<63:56>(v5822)
  t288 = extract<55:48>(v5822)
  t289 = extract<47:40>(v5822)
  t290 = extract<39:32>(v5822)
  t291 = extract<31:24>(v5822)
  t292 = extract<23:16>(v5822)
  t293 = extract<15:8>(v5822)
  t294 = extract<63:56>(v5456)
  t295 = extract<55:48>(v5456)
  t296 = extract<47:40>(v5456)
  t297 = extract<39:32>(v5456)
  t298 = extract<31:24>(v5456)
  t299 = extract<23:16>(v5456)
  t300 = extract<15:8>(v5456)
  t301 = (v5923 - v5912)
  t302 = ((0x3f123 + extract<31:0>(v5934)) + zext<?>(v5954))
  t303 = extract<63:56>(v5898)
  t304 = extract<55:48>(v5898)
  t305 = extract<47:40>(v5898)
  t306 = extract<39:32>(v5898)
  t307 = extract<31:24>(v5898)
  t308 = extract<23:16>(v5898)
  t309 = extract<15:8>(v5898)
  t310 = extract<63:56>(v6036)
  t311 = extract<55:48>(v6036)
  t312 = extract<47:40>(v6036)
  t313 = extract<39:32>(v6036)
  t314 = extract<31:24>(v6036)
  t315 = extract<23:16>(v6036)
  t316 = extract<15:8>(v6036)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14236a037: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f02649: mov rbp, rsp
    rbp = v2809;

    // 0x140f02653: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140f02662: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140f0266a: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x140f02672: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x140f0269f: mov rcx, rdi
    rcx = v2831;

    // 0x140f026cc: add rdi, rax
    rdi = t1;

    // 0x140f026cf: add rdi, rdx
    rdi = t2;

    // 0x140f026f0: mov r11, rdi
    r11 = v2957;

    // 0x140f0271a: add rdx, rax
    rdx = t3;

    // 0x140f0272e: add rdx, rax
    rdx = t4;

    // 0x140f0275c: mov rsi, r8
    rsi = v2846;

    // 0x140f02766: mov rcx, rsi
    rcx = v3081;

    // 0x140f0276d: mov rax, rsi
    rax = v3081;

    // 0x140f02784: mov rdi, r8
    rdi = v2846;

    // 0x140f02787: mov r10, r8
    r10 = v2846;

    // 0x140f02791: mov rcx, rdi
    rcx = v3130;

    // 0x140f02798: mov rbx, rdi
    rbx = v3130;

    // 0x140f027b7: mov rsi, r8
    rsi = v2846;

    // 0x140f027c1: mov rcx, rsi
    rcx = v3185;

    // 0x140f027c8: mov rdi, rsi
    rdi = v3185;

    // 0x140f027f3: mov rdi, r8
    rdi = v2846;

    // 0x140f02804: mov rcx, rdi
    rcx = v3263;

    // 0x140f0280b: mov r8, rdi
    r8 = v3263;

    // 0x140f02830: imul r13, r14
    r13 = v2900;

    // 0x140f02838: xor r11, qword ptr [r12 + 0x100]
    r11 = t5;

    // 0x140f02847: imul r15, r14
    r15 = v2986;

    // 0x140f0284f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3024;

    // 0x140f02857: sub rdi, rdx
    rdi = t6;

    // 0x140f0285a: imul rdi, r14
    rdi = v3382;

    // 0x140f02862: imul r9, r14
    r9 = v3062;

    // 0x140f02894: mov r8, r10
    r8 = v3121;

    // 0x140f0289e: mov rcx, r8
    rcx = v3475;

    // 0x140f028a5: mov r9, r8
    r9 = v3475;

    // 0x140f028d0: mov rbx, rax
    rbx = v3536;

    // 0x140f028d7: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x140f028e9: mov r8, rax
    r8 = v3556;

    // 0x140f028ec: mov r11, rax
    r11 = v3556;

    // 0x140f028f6: mov rcx, r8
    rcx = v3571;

    // 0x140f028fd: mov rsi, r8
    rsi = v3571;

    // 0x140f02911: mov r10, rax
    r10 = v3556;

    // 0x140f0291b: mov rcx, r10
    rcx = v3611;

    // 0x140f02922: mov rax, r10
    rax = v3611;

    // 0x140f02954: mov r8, r11
    r8 = v3562;

    // 0x140f0295e: mov rcx, r8
    rcx = v3689;

    // 0x140f02965: mov r9, r8
    r9 = v3689;

    // 0x140f0299d: mov r8, r11
    r8 = v3562;

    // 0x140f029ae: mov rcx, r8
    rcx = v3787;

    // 0x140f029b5: mov r9, r8
    r9 = v3787;

    // 0x140f029dc: mov r9, rdi
    r9 = v3851;

    // 0x140f029e9: mov r8, r11
    r8 = v3562;

    // 0x140f029f3: mov rcx, r8
    rcx = v3866;

    // 0x140f029fa: mov r10, r8
    r10 = v3866;

    // 0x140f02a1c: mov rax, r10
    rax = v3924;

    // 0x140f02a1f: sub rax, rdx
    rax = v3942;

    // 0x140f02a3f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2848;

    // 0x140f02a58: mov r9, r15
    r9 = v3987;

    // 0x140f02a62: mov rcx, r9
    rcx = v4000;

    // 0x140f02a69: mov r8, r9
    r8 = v4000;

    // 0x140f02a73: add rsi, rdx
    rsi = v3745;

    // 0x140f02a7d: mov rdi, r15
    rdi = v3987;

    // 0x140f02a91: mov rcx, rdi
    rcx = v4059;

    // 0x140f02a98: mov rdx, rdi
    rdx = v4059;

    // 0x140f02ab9: mov r9, r15
    r9 = v3987;

    // 0x140f02acd: mov rcx, r9
    rcx = v4126;

    // 0x140f02ad4: mov r8, r9
    r8 = v4126;

    // 0x140f02ae8: mov r9, r15
    r9 = v3987;

    // 0x140f02afc: mov rcx, r9
    rcx = v4184;

    // 0x140f02b03: mov r11, r9
    r11 = v4184;

    // 0x140f02b48: sub r9, rsi
    r9 = v4276;

    // 0x140f02b4b: imul r9, r8
    r9 = v4278;

    // 0x140f02b4f: mov r10, r9
    r10 = v4286;

    // 0x140f02b60: mov rdi, r15
    rdi = v3987;

    // 0x140f02b7b: mov rcx, rdi
    rcx = v4341;

    // 0x140f02b82: mov r9, rdi
    r9 = v4341;

    // 0x140f02b9d: mov rcx, r9
    rcx = v4381;

    // 0x140f02ba0: sub rcx, rsi
    rcx = v4399;

    // 0x140f02bb3: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x140f02bc5: mov rdx, r14
    rdx = v4427;

    // 0x140f02bcf: mov rcx, rdx
    rcx = v4440;

    // 0x140f02bd6: mov rdi, rdx
    rdi = v4440;

    // 0x140f02bed: mov r10, r14
    r10 = v4427;

    // 0x140f02bf7: mov rcx, r10
    rcx = v4487;

    // 0x140f02bfe: mov rdx, r10
    rdx = v4487;

    // 0x140f02c20: mov r9, r14
    r9 = v4427;

    // 0x140f02c2a: mov rcx, r9
    rcx = v4549;

    // 0x140f02c31: mov r10, r9
    r10 = v4549;

    // 0x140f02c6d: mov rdi, r12
    rdi = v2673;

    // 0x140f02c74: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f02c7c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f02c88: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140f02c94: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x140f02c99: mov r13, qword ptr [rdi + 0x88]
    r13 = v2058;

    // 0x140f02ca0: mov rcx, qword ptr [rdi + 0xc0]
    rcx = v2390;

    // 0x140f02cae: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x140f02cbc: mov rcx, qword ptr [rdi + 0xf0]
    rcx = v2406;

    // 0x140f02cca: mov ecx, dword ptr [rdi + 0x158]
    rcx = t7;

    // 0x140f02cd7: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x140f02ce9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2927;

    // 0x140f02ced: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3330;

    // 0x140f02cf5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3363;

    // 0x140f02cfd: sete r8b
    r8 = t8;

    // 0x140f02d0b: mov r10, r14
    r10 = v4427;

    // 0x140f02d1c: mov rcx, r10
    rcx = v4815;

    // 0x140f02d23: mov r15, r10
    r15 = v4815;

    // 0x140f02d2d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3390;

    // 0x140f02d35: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3405;

    // 0x140f02d64: mov rdi, rcx
    rdi = v4902;

    // 0x140f02d7c: mov rcx, r14
    rcx = v4931;

    // 0x140f02d83: mov r10, r14
    r10 = v4931;

    // 0x140f02d9b: mov rax, r10
    rax = v4971;

    // 0x140f02d9e: sub rax, rsi
    rax = v4989;

    // 0x140f02da1: mov rcx, qword ptr [rbp - 8]
    rcx = v4286;

    // 0x140f02da8: sub rax, rbx
    rax = v5001;

    // 0x140f02dbc: lea rax, [rcx + rbx]
    rax = v4999;

    // 0x140f02dc4: mov r14, rbx
    r14 = v4632;

    // 0x140f02dc7: add rax, rsi
    rax = v5031;

    // 0x140f02dca: add rax, r8
    rax = v5046;

    // 0x140f02dd7: mov r11, r13
    r11 = v4697;

    // 0x140f02dda: xor r11, r10
    r11 = t9;

    // 0x140f02ddd: imul r11, r10
    r11 = t10;

    // 0x140f02de1: mov rcx, r11
    rcx = v5073;

    // 0x140f02de4: shr rcx, 0x3c
    rcx = t11;

    // 0x140f02de8: mov rdx, r11
    rdx = v5073;

    // 0x140f02deb: shr rdx, 0x20
    rdx = t12;

    // 0x140f02def: shr rdx, cl
    rdx = t13;

    // 0x140f02dff: xor rdx, r11
    rdx = t14;

    // 0x140f02e02: imul rdx, r10
    rdx = t15;

    // 0x140f02e10: mov r11, r13
    r11 = v4697;

    // 0x140f02e13: xor r11, r10
    r11 = t16;

    // 0x140f02e16: imul r11, r10
    r11 = t17;

    // 0x140f02e1a: mov rcx, r11
    rcx = v5134;

    // 0x140f02e1d: shr rcx, 0x3c
    rcx = t18;

    // 0x140f02e21: mov rax, r11
    rax = v5134;

    // 0x140f02e24: shr rax, 0x20
    rax = t19;

    // 0x140f02e28: shr rax, cl
    rax = t20;

    // 0x140f02e2b: xor rax, r11
    rax = t21;

    // 0x140f02e2e: imul rax, r10
    rax = t22;

    // 0x140f02e32: xor rax, rdx
    rax = t23;

    // 0x140f02e3f: mov rbx, r13
    rbx = v4697;

    // 0x140f02e42: xor rbx, r10
    rbx = t24;

    // 0x140f02e45: imul rbx, r10
    rbx = t25;

    // 0x140f02e49: mov rcx, rbx
    rcx = v5192;

    // 0x140f02e4c: shr rcx, 0x3c
    rcx = t26;

    // 0x140f02e50: mov r11, rbx
    r11 = v5192;

    // 0x140f02e53: shr r11, 0x20
    r11 = t27;

    // 0x140f02e57: shr r11, cl
    r11 = t28;

    // 0x140f02e64: xor rcx, rax
    rcx = t29;

    // 0x140f02e67: xor r11, rbx
    r11 = t30;

    // 0x140f02e6a: imul r11, r10
    r11 = t31;

    // 0x140f02e6e: xor r11, rdx
    r11 = t32;

    // 0x140f02e7b: xor rax, r11
    rax = t33;

    // 0x140f02e7e: or rax, rcx
    rax = t34;

    // 0x140f02e8b: mov r11, r13
    r11 = v4697;

    // 0x140f02e8e: xor r11, r10
    r11 = t35;

    // 0x140f02e91: imul r11, r10
    r11 = t36;

    // 0x140f02e95: mov rcx, r11
    rcx = v5275;

    // 0x140f02e98: shr rcx, 0x3c
    rcx = t37;

    // 0x140f02e9c: mov rbx, r11
    rbx = v5275;

    // 0x140f02e9f: shr rbx, 0x20
    rbx = t38;

    // 0x140f02ea3: shr rbx, cl
    rbx = t39;

    // 0x140f02ea6: xor rbx, r11
    rbx = t40;

    // 0x140f02ea9: imul rbx, r10
    rbx = t41;

    // 0x140f02ead: xor rbx, rdx
    rbx = t42;

    // 0x140f02eba: xor rcx, rbx
    rcx = t43;

    // 0x140f02ebd: mov r10, qword ptr [rbp - 0x40]
    r10 = v2867;

    // 0x140f02ec4: mov r15, qword ptr [rbp - 0x10]
    r15 = v2848;

    // 0x140f02ecf: imul r9, r11
    r9 = v5104;

    // 0x140f02ed7: or rcx, rax
    rcx = t44;

    // 0x140f02edf: sete al
    rax = t45;

    // 0x140f02ee2: and eax, r10d
    rax = t46;

    // 0x140f02ee5: mov rdi, rax
    rdi = v5373;

    // 0x140f02ef2: mov r10, r13
    r10 = v4697;

    // 0x140f02ef5: xor r10, rax
    r10 = t47;

    // 0x140f02ef8: imul r10, rax
    r10 = t48;

    // 0x140f02efc: mov rcx, r10
    rcx = v5393;

    // 0x140f02eff: shr rcx, 0x3c
    rcx = t49;

    // 0x140f02f03: mov rax, r10
    rax = v5393;

    // 0x140f02f06: shr rax, 0x20
    rax = t50;

    // 0x140f02f0a: shr rax, cl
    rax = t51;

    // 0x140f02f0d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2927;

    // 0x140f02f11: sub rbx, r13
    rbx = t52;

    // 0x140f02f14: mov rcx, rdi
    rcx = v5380;

    // 0x140f02f1b: or rdi, r11
    rdi = t53;

    // 0x140f02f1e: imul rbx, rdi
    rbx = t54;

    // 0x140f02f22: add rbx, r13
    rbx = t55;

    // 0x140f02f25: xor rax, r10
    rax = t56;

    // 0x140f02f32: imul rax, r10
    rax = t57;

    // 0x140f02f36: xor rax, rdx
    rax = t58;

    // 0x140f02f39: sub rax, rsi
    rax = v5477;

    // 0x140f02f3c: sub rax, qword ptr [rbp - 8]
    rax = t59;

    // 0x140f02f40: sub rax, r14
    rax = v5492;

    // 0x140f02f43: sub rax, r8
    rax = v5500;

    // 0x140f02f46: sub rax, r9
    rax = t60;

    // 0x140f02f53: add rdx, rax
    rdx = t61;

    // 0x140f02f56: mov r13, qword ptr [rbp - 0x80]
    r13 = v4656;

    // 0x140f02f5a: add rsi, r13
    rsi = v5534;

    // 0x140f02f61: add rsi, r8
    rsi = v5544;

    // 0x140f02f74: imul rdx, rcx
    rdx = t62;

    // 0x140f02f78: add rax, rdx
    rax = t63;

    // 0x140f02f7b: mov rcx, rax
    rcx = v5582;

    // 0x140f02f82: mov r8, qword ptr [rbp - 0x98]
    r8 = v4669;

    // 0x140f02f89: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4739;

    // 0x140f02f90: sub r8, rsi
    r8 = t64;

    // 0x140f02f93: mov rax, qword ptr [rbp - 0x68]
    rax = v4614;

    // 0x140f02f97: or rax, qword ptr [rbp - 0x70]
    rax = v4263;

    // 0x140f02f9f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3536;

    // 0x140f02fa3: or rdx, qword ptr [rbp - 0x18]
    rdx = v4902;

    // 0x140f02fa7: or rdx, rax
    rdx = v5617;

    // 0x140f02faa: or rdx, qword ptr [rbp - 0x58]
    rdx = v5644;

    // 0x140f02fae: imul r8, rdx
    r8 = v5607;

    // 0x140f02fbc: mov r11, r15
    r11 = v5335;

    // 0x140f02fc2: sub rax, rsi
    rax = t65;

    // 0x140f02fc5: add rsi, r8
    rsi = t66;

    // 0x140f02fc8: sub rax, r8
    rax = t67;

    // 0x140f02fd5: add r8, rax
    r8 = t68;

    // 0x140f02fd8: imul r8, rdi
    r8 = t69;

    // 0x140f02fdc: add r8, rsi
    r8 = t70;

    // 0x140f02fdf: mov r14, qword ptr [rbp - 0x50]
    r14 = v2673;

    // 0x140f02ff0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4682;

    // 0x140f02ff7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4725;

    // 0x140f02ffe: sub rcx, rsi
    rcx = v5745;

    // 0x140f03001: imul rcx, rdx
    rcx = v5749;

    // 0x140f03005: sub rax, rsi
    rax = v5743;

    // 0x140f03008: add rsi, rcx
    rsi = v5757;

    // 0x140f0300b: sub rax, rcx
    rax = t71;

    // 0x140f0300e: imul rax, rdi
    rax = t72;

    // 0x140f03012: add rax, rsi
    rax = t73;

    // 0x140f03019: mov rax, qword ptr [rbp - 0x28]
    rax = v3024;

    // 0x140f0301d: sub rax, r12
    rax = t74;

    // 0x140f03020: imul rax, rdi
    rax = t75;

    // 0x140f03024: add rax, r12
    rax = t76;

    // 0x140f03032: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3345;

    // 0x140f03039: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4712;

    // 0x140f03040: sub rcx, rsi
    rcx = t77;

    // 0x140f03043: imul rcx, rdx
    rcx = v5856;

    // 0x140f03047: mov rax, r12
    rax = v4695;

    // 0x140f0304a: sub rax, rsi
    rax = t78;

    // 0x140f0304d: add rsi, rcx
    rsi = t79;

    // 0x140f03050: sub rax, rcx
    rax = t80;

    // 0x140f03053: imul rax, rdi
    rax = t81;

    // 0x140f03057: add rax, rsi
    rax = t82;

    // 0x140f03064: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4427;

    // 0x140f0306b: mov r8, rcx
    r8 = v5908;

    // 0x140f03071: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4752;

    // 0x140f03078: lea r9, [rcx + r10]
    r9 = t83;

    // 0x140f0307c: and r9, rsi
    r9 = t84;

    // 0x140f0307f: mov rsi, r10
    rsi = v5919;

    // 0x140f03082: mov r15, r10
    r15 = v5919;

    // 0x140f03085: shr rsi, 0x2a
    rsi = t85;

    // 0x140f03089: mov r10, rcx
    r10 = v5908;

    // 0x140f0308c: mov rbx, rcx
    rbx = v5908;

    // 0x140f03096: adc r10d, esi
    r10 = t86;

    // 0x140f030a0: shl r10, 0x2a
    r10 = t87;

    // 0x140f030a4: or r10, r9
    r10 = t88;

    // 0x140f030a7: mov rcx, r15
    rcx = v5932;

    // 0x140f030aa: sub rcx, r10
    rcx = t89;

    // 0x140f030ad: imul rcx, rdx
    rcx = v5996;

    // 0x140f030b1: sub r12, r10
    r12 = t90;

    // 0x140f030b4: sub r12, rcx
    r12 = t91;

    // 0x140f030b7: imul r12, rdi
    r12 = t92;

    // 0x140f030bb: add r12, rcx
    r12 = t93;

    // 0x140f030be: add r12, r10
    r12 = t94;

    // 0x140f03106: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4699;

    // 0x140f0310d: mov r10, rsi
    r10 = v6108;

    // 0x140f03113: mov rax, r10
    rax = v6112;

    // 0x140f03135: mov r9, r13
    r9 = v5534;

    // 0x140f0313b: mov r13, r9
    r13 = v6174;

    // 0x140f0314e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3536;

    // 0x140f03156: add r11, rsi
    r11 = v6108;

    // 0x140f03187: mov r10, rdx
    r10 = v6202;

    // 0x140f031a4: lea r15, [rcx + r10]
    r15 = v6064;

    // 0x140f031b5: mov rax, rcx
    rax = v6292;

    // 0x140f031bd: sub rsi, r10
    rsi = v6224;

    // 0x140f031c0: sub rsi, rax
    rsi = v6306;

    // 0x140f031d0: sub r14, r10
    r14 = v6082;

    // 0x140f031d3: mov r10, r14
    r10 = v6332;

    // 0x140f031d6: sub r10, rax
    r10 = v6340;

    // 0x140f031d9: sub rcx, rax
    rcx = v6292;

    // 0x140f031dc: add rax, r15
    rax = v6288;

    // 0x140f031df: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4263;

    // 0x140f031e3: imul rdx, rsi
    rdx = v6324;

    // 0x140f031f0: mov r14, qword ptr [rbp - 0x68]
    r14 = v4614;

    // 0x140f031f8: sub rcx, r10
    rcx = v6380;

    // 0x140f031fb: add rax, r10
    rax = v6388;

    // 0x140f0320b: mov r10, qword ptr [rbp - 0x18]
    r10 = v4902;

    // 0x140f03213: add rdx, rcx
    rdx = v6420;

    // 0x140f03216: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x140f03232: mov rcx, r13
    rcx = v6184;

    // 0x140f03235: sub rcx, rdi
    rcx = v6465;

    // 0x140f0323b: mov r15, qword ptr [rbp - 0x58]
    r15 = v3895;

    // 0x140f03243: add rax, rdi
    rax = v6270;

    // 0x140f03246: sub r9, rax
    r9 = v6174;

    // 0x140f03256: imul rcx, rsi
    rcx = v6507;

    // 0x140f03275: sub r13, rax
    r13 = v6184;

    // 0x140f0327f: sub r13, rdx
    r13 = v6565;

    // 0x140f0328f: add r12, rax
    r12 = v6192;

    // 0x140f03295: add r12, rdx
    r12 = v6599;

    // 0x140f032a9: add rax, rsi
    rax = v6617;

    // 0x140f032ac: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x140f032c6: add rax, rbx
    rax = v6652;

    // 0x140f032d1: mov rax, qword ptr [rbp - 0x28]
    rax = v6140;

    // 0x140f032ee: lea rcx, [r8 + rax]
    rcx = v6700;

    // 0x140f032f6: sub r8, rcx
    r8 = v6280;

    // 0x140f03303: add rdx, r8
    rdx = v6716;

    // 0x140f03306: imul rdx, qword ptr [rbp - 8]
    rdx = v6718;

    // 0x140f03315: sub r8, rax
    r8 = v6730;

    // 0x140f03325: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6760;

    // 0x140f0333a: imul rdi, qword ptr [rbp - 0x40]
    rdi = t95;

    // 0x140f0333f: add r11, rcx
    r11 = v6208;

    // 0x140f03345: add r11, rax
    r11 = v6802;

    // 0x140f0334b: add r11, rdi
    r11 = t96;

    // 0x140f03358: add rax, r11
    rax = t97;

    // 0x140f0335b: add rax, qword ptr [rbp - 0x20]
    rax = t98;

    // 0x140f03366: pop rbp
    rbp = v2057;

    // 0x14045ca8c: mov rsp, r12
    rsp = v6637;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5711;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5789;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5822;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5456;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5898;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v6036;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045ca9c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t99;
    *(uint8_t*)0x7fff001fee4e = t100;
    *(uint8_t*)0x7fff001fee4d = t101;
    *(uint8_t*)0x7fff001fee4c = t102;
    *(uint8_t*)0x7fff001fee4b = t103;
    *(uint8_t*)0x7fff001fee4a = t104;
    *(uint8_t*)0x7fff001fee49 = t105;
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
    *(uint8_t*)0x7fff001fee77 = t106;
    *(uint8_t*)0x7fff001fee76 = t107;
    *(uint8_t*)0x7fff001fee75 = t108;
    *(uint8_t*)0x7fff001fee74 = t109;
    *(uint8_t*)0x7fff001fee73 = t110;
    *(uint8_t*)0x7fff001fee72 = t111;
    *(uint8_t*)0x7fff001fee71 = t112;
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
    *(uint8_t*)0x7fff001fee97 = t113;
    *(uint8_t*)0x7fff001fee96 = t114;
    *(uint8_t*)0x7fff001fee95 = t115;
    *(uint8_t*)0x7fff001fee94 = t116;
    *(uint8_t*)0x7fff001fee93 = t117;
    *(uint8_t*)0x7fff001fee92 = t118;
    *(uint8_t*)0x7fff001fee91 = t119;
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
    *(uint8_t*)0x7fff001feecf = t120;
    *(uint8_t*)0x7fff001feece = t121;
    *(uint8_t*)0x7fff001feecd = t122;
    *(uint8_t*)0x7fff001feecc = t123;
    *(uint8_t*)0x7fff001feecb = t124;
    *(uint8_t*)0x7fff001feeca = t125;
    *(uint8_t*)0x7fff001feec9 = t126;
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
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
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
    *(uint8_t*)0x7fff001fef2f = t134;
    *(uint8_t*)0x7fff001fef2e = t135;
    *(uint8_t*)0x7fff001fef2d = t136;
    *(uint8_t*)0x7fff001fef2c = t137;
    *(uint8_t*)0x7fff001fef2b = t138;
    *(uint8_t*)0x7fff001fef2a = t139;
    *(uint8_t*)0x7fff001fef29 = t140;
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
    *(uint8_t*)0x7fff001fef3f = t141;
    *(uint8_t*)0x7fff001fef3e = t142;
    *(uint8_t*)0x7fff001fef3d = t143;
    *(uint8_t*)0x7fff001fef3c = t144;
    *(uint8_t*)0x7fff001fef3b = t145;
    *(uint8_t*)0x7fff001fef3a = t146;
    *(uint8_t*)0x7fff001fef39 = t147;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t148;
    *(uint8_t*)0x7fff001fef46 = t149;
    *(uint8_t*)0x7fff001fef45 = t150;
    *(uint8_t*)0x7fff001fef44 = t151;
    *(uint8_t*)0x7fff001fef43 = t152;
    *(uint8_t*)0x7fff001fef42 = t153;
    *(uint8_t*)0x7fff001fef41 = t154;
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
    *(uint8_t*)0x7fff001fef67 = t155;
    *(uint8_t*)0x7fff001fef66 = t156;
    *(uint8_t*)0x7fff001fef65 = t157;
    *(uint8_t*)0x7fff001fef64 = t158;
    *(uint8_t*)0x7fff001fef63 = t159;
    *(uint8_t*)0x7fff001fef62 = t160;
    *(uint8_t*)0x7fff001fef61 = t161;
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
    *(uint8_t*)0x7fff001fef97 = t162;
    *(uint8_t*)0x7fff001fef96 = t163;
    *(uint8_t*)0x7fff001fef95 = t164;
    *(uint8_t*)0x7fff001fef94 = t165;
    *(uint8_t*)0x7fff001fef93 = t166;
    *(uint8_t*)0x7fff001fef92 = t167;
    *(uint8_t*)0x7fff001fef91 = t168;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t169;
    *(uint8_t*)0x7fff001fef9e = t170;
    *(uint8_t*)0x7fff001fef9d = t171;
    *(uint8_t*)0x7fff001fef9c = t172;
    *(uint8_t*)0x7fff001fef9b = t173;
    *(uint8_t*)0x7fff001fef9a = t174;
    *(uint8_t*)0x7fff001fef99 = t175;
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
    *(uint8_t*)0x7fff001fefb7 = t176;
    *(uint8_t*)0x7fff001fefb6 = t177;
    *(uint8_t*)0x7fff001fefb5 = t178;
    *(uint8_t*)0x7fff001fefb4 = t179;
    *(uint8_t*)0x7fff001fefb3 = t180;
    *(uint8_t*)0x7fff001fefb2 = t181;
    *(uint8_t*)0x7fff001fefb1 = t182;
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

    // 0x1403de9e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14236a048: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14236a056: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14236a068: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14236a07a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14236a08f: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140f02648: push rbp
    *(uint8_t*)0x7fff001fee37 = t155;
    *(uint8_t*)0x7fff001fee36 = t156;
    *(uint8_t*)0x7fff001fee35 = t157;
    *(uint8_t*)0x7fff001fee34 = t158;
    *(uint8_t*)0x7fff001fee33 = t159;
    *(uint8_t*)0x7fff001fee32 = t160;
    *(uint8_t*)0x7fff001fee31 = t161;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f0265b: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x140f02687: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x35de2638008859bc;

    // 0x140f026d2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t183;
    *(uint8_t*)0x7fff001fee16 = t184;
    *(uint8_t*)0x7fff001fee15 = t185;
    *(uint8_t*)0x7fff001fee14 = t186;
    *(uint8_t*)0x7fff001fee13 = t187;
    *(uint8_t*)0x7fff001fee12 = t188;
    *(uint8_t*)0x7fff001fee11 = t189;
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x140f02727: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x140f02731: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t190;
    *(uint8_t*)0x7fff001fee0e = t191;
    *(uint8_t*)0x7fff001fee0d = t192;
    *(uint8_t*)0x7fff001fee0c = t193;
    *(uint8_t*)0x7fff001fee0b = t194;
    *(uint8_t*)0x7fff001fee0a = t195;
    *(uint8_t*)0x7fff001fee09 = t196;
    *(uint64_t*)0x7fff001fee08 = v3024;

    // 0x140f027f6: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x48;
    *(uint8_t*)0x7fff001fed3e = 0xfc;
    *(uint8_t*)0x7fff001fed3d = 0xd2;
    *(uint8_t*)0x7fff001fed3c = 0x6d;
    *(uint8_t*)0x7fff001fed3b = 0xb2;
    *(uint8_t*)0x7fff001fed3a = 0x97;
    *(uint8_t*)0x7fff001fed39 = 0xfd;
    *(uint64_t*)0x7fff001fed38 = v2846;

    // 0x140f0282c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2867;

    // 0x140f02834: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3330;

    // 0x140f02840: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t197;
    *(uint8_t*)0x7fff001fed5e = t198;
    *(uint8_t*)0x7fff001fed5d = t199;
    *(uint8_t*)0x7fff001fed5c = t200;
    *(uint8_t*)0x7fff001fed5b = t201;
    *(uint8_t*)0x7fff001fed5a = t202;
    *(uint8_t*)0x7fff001fed59 = t203;
    *(uint64_t*)0x7fff001fed58 = v3345;

    // 0x140f0284b: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3363;

    // 0x140f0285e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t204;
    *(uint8_t*)0x7fff001fedee = t205;
    *(uint8_t*)0x7fff001feded = t206;
    *(uint8_t*)0x7fff001fedec = t207;
    *(uint8_t*)0x7fff001fedeb = t208;
    *(uint8_t*)0x7fff001fedea = t209;
    *(uint8_t*)0x7fff001fede9 = t210;
    *(uint64_t*)0x7fff001fede8 = v3390;

    // 0x140f02866: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3405;

    // 0x140f0286d: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xf6;
    *(uint8_t*)0x7fff001fed36 = 0x91;
    *(uint8_t*)0x7fff001fed35 = 0x2c;
    *(uint8_t*)0x7fff001fed34 = 0xa1;
    *(uint8_t*)0x7fff001fed33 = 0xda;
    *(uint8_t*)0x7fff001fed32 = 0x98;
    *(uint8_t*)0x7fff001fed31 = 0xa6;
    *(uint64_t*)0x7fff001fed30 = v3420;

    // 0x140f028c3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7ed9557b36ca36ee;

    // 0x140f028d3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3536;

    // 0x140f029a0: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xaf;
    *(uint8_t*)0x7fff001fed56 = 0x44;
    *(uint8_t*)0x7fff001fed55 = 0x88;
    *(uint8_t*)0x7fff001fed54 = 0xa;
    *(uint8_t*)0x7fff001fed53 = 0xea;
    *(uint8_t*)0x7fff001fed52 = 0x99;
    *(uint8_t*)0x7fff001fed51 = 0xc3;
    *(uint64_t*)0x7fff001fed50 = v3562;

    // 0x140f029d5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x72880d9597a96d00;

    // 0x140f02a07: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3895;

    // 0x140f02a15: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x1b;
    *(uint8_t*)0x7fff001fed4e = 0xf6;
    *(uint8_t*)0x7fff001fed4d = 0xe5;
    *(uint8_t*)0x7fff001fed4c = 0x8a;
    *(uint8_t*)0x7fff001fed4b = 0x7;
    *(uint8_t*)0x7fff001fed4a = 0x21;
    *(uint8_t*)0x7fff001fed49 = 0x24;
    *(uint64_t*)0x7fff001fed48 = v3924;

    // 0x140f02a43: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x428da3263a8c4d76;

    // 0x140f02b3a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4263;

    // 0x140f02b52: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4286;

    // 0x140f02b63: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3987;

    // 0x140f02b96: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x71;
    *(uint8_t*)0x7fff001fed66 = 0x33;
    *(uint8_t*)0x7fff001fed65 = 0x89;
    *(uint8_t*)0x7fff001fed64 = 0xed;
    *(uint8_t*)0x7fff001fed63 = 0x31;
    *(uint8_t*)0x7fff001fed62 = 0x55;
    *(uint8_t*)0x7fff001fed61 = 0x53;
    *(uint64_t*)0x7fff001fed60 = v4381;

    // 0x140f02c62: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4614;

    // 0x140f02c70: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x140f02c78: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x24;
    *(uint8_t*)0x7fff001fedb6 = 0xd4;
    *(uint8_t*)0x7fff001fedb5 = 0x45;
    *(uint8_t*)0x7fff001fedb4 = 0x98;
    *(uint8_t*)0x7fff001fedb3 = 0x6c;
    *(uint8_t*)0x7fff001fedb2 = 0x2f;
    *(uint8_t*)0x7fff001fedb1 = 0xf5;
    *(uint64_t*)0x7fff001fedb0 = v4656;

    // 0x140f02c81: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t211;
    *(uint8_t*)0x7fff001fed9e = t212;
    *(uint8_t*)0x7fff001fed9d = t213;
    *(uint8_t*)0x7fff001fed9c = t214;
    *(uint8_t*)0x7fff001fed9b = t215;
    *(uint8_t*)0x7fff001fed9a = t216;
    *(uint8_t*)0x7fff001fed99 = t217;
    *(uint64_t*)0x7fff001fed98 = v4669;

    // 0x140f02c8d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t218;
    *(uint8_t*)0x7fff001fed86 = t219;
    *(uint8_t*)0x7fff001fed85 = t220;
    *(uint8_t*)0x7fff001fed84 = t221;
    *(uint8_t*)0x7fff001fed83 = t222;
    *(uint8_t*)0x7fff001fed82 = t223;
    *(uint8_t*)0x7fff001fed81 = t224;
    *(uint64_t*)0x7fff001fed80 = v4682;

    // 0x140f02ca7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4699;

    // 0x140f02cb5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t225;
    *(uint8_t*)0x7fff001fed7e = t226;
    *(uint8_t*)0x7fff001fed7d = t227;
    *(uint8_t*)0x7fff001fed7c = t228;
    *(uint8_t*)0x7fff001fed7b = t229;
    *(uint8_t*)0x7fff001fed7a = t230;
    *(uint8_t*)0x7fff001fed79 = t231;
    *(uint64_t*)0x7fff001fed78 = v4712;

    // 0x140f02cc3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4725;

    // 0x140f02cca: mov ecx, dword ptr [rdi + 0x158]
    *(bytes<0>*)<sym> = t232;

    // 0x140f02cd0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t233;
    *(uint8_t*)0x7fff001fedae = t234;
    *(uint8_t*)0x7fff001fedad = t235;
    *(uint8_t*)0x7fff001fedac = t236;
    *(uint8_t*)0x7fff001fedab = t173;
    *(uint8_t*)0x7fff001fedaa = t174;
    *(uint8_t*)0x7fff001feda9 = t175;
    *(uint64_t*)0x7fff001feda8 = v4739;

    // 0x140f02cde: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t237;
    *(uint8_t*)0x7fff001fed76 = t238;
    *(uint8_t*)0x7fff001fed75 = t239;
    *(uint8_t*)0x7fff001fed74 = t240;
    *(uint8_t*)0x7fff001fed73 = t241;
    *(uint8_t*)0x7fff001fed72 = t242;
    *(uint8_t*)0x7fff001fed71 = t243;
    *(uint64_t*)0x7fff001fed70 = v4752;

    // 0x140f02cf1: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001ff02f = t244;
    *(uint8_t*)0x7fff001ff02e = t245;
    *(uint8_t*)0x7fff001ff02d = t246;
    *(uint8_t*)0x7fff001ff02c = t247;
    *(uint8_t*)0x7fff001ff02b = t248;
    *(uint8_t*)0x7fff001ff02a = t249;
    *(uint8_t*)0x7fff001ff029 = t250;
    *(uint64_t*)0x7fff001ff028 = v4767;

    // 0x140f02cf9: mov dword ptr [rdi + r11], r15d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x400;

    // 0x140f02d0e: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0xf;
    *(uint8_t*)0x7fff001feda6 = 0xc4;
    *(uint8_t*)0x7fff001feda5 = 0x8d;
    *(uint8_t*)0x7fff001feda4 = 0x3f;
    *(uint8_t*)0x7fff001feda3 = 0x84;
    *(uint8_t*)0x7fff001feda2 = 0x8e;
    *(uint8_t*)0x7fff001feda1 = 0xac;
    *(uint64_t*)0x7fff001feda0 = v4427;

    // 0x140f02d39: mov qword ptr [rdi + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4846;

    // 0x140f02d54: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6fc1c9737dedf14;

    // 0x140f02d67: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4902;

    // 0x140f02d97: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x97;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0xf1;
    *(uint8_t*)0x7fff001fedec = 0xc1;
    *(uint8_t*)0x7fff001fedeb = 0xc8;
    *(uint8_t*)0x7fff001fedea = 0xb1;
    *(uint8_t*)0x7fff001fede9 = 0x21;
    *(uint64_t*)0x7fff001fede8 = v4971;

    // 0x140f02dc0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x52;
    *(uint8_t*)0x7fff001fee06 = 0x49;
    *(uint8_t*)0x7fff001fee05 = 0x7c;
    *(uint8_t*)0x7fff001fee04 = 0xa5;
    *(uint8_t*)0x7fff001fee03 = 0x64;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x3f;
    *(uint64_t*)0x7fff001fee00 = v5031;

    // 0x140f02ed3: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5344;

    // 0x140f02ee2: and eax, r10d
    *(bytes<0>*)<sym> = t251;

    // 0x140f02f17: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t252;
    *(uint8_t*)0x7fff001fedf6 = t253;
    *(uint8_t*)0x7fff001fedf5 = t254;
    *(uint8_t*)0x7fff001fedf4 = t255;
    *(uint8_t*)0x7fff001fedf3 = t256;
    *(uint8_t*)0x7fff001fedf2 = t257;
    *(uint8_t*)0x7fff001fedf1 = t258;
    *(uint64_t*)0x7fff001fedf0 = v5380;

    // 0x140f02f7e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t259;
    *(uint8_t*)0x7fff001fee16 = t260;
    *(uint8_t*)0x7fff001fee15 = t261;
    *(uint8_t*)0x7fff001fee14 = t262;
    *(uint8_t*)0x7fff001fee13 = t263;
    *(uint8_t*)0x7fff001fee12 = t264;
    *(uint8_t*)0x7fff001fee11 = t265;
    *(uint64_t*)0x7fff001fee10 = v5582;

    // 0x140f02f9b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5617;

    // 0x140f02fe3: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t266;
    *(uint8_t*)0x7fff001fee46 = t267;
    *(uint8_t*)0x7fff001fee45 = t268;
    *(uint8_t*)0x7fff001fee44 = t269;
    *(uint8_t*)0x7fff001fee43 = t270;
    *(uint8_t*)0x7fff001fee42 = t271;
    *(uint8_t*)0x7fff001fee41 = t272;
    *(uint64_t*)0x7fff001fee40 = v5590;

    // 0x140f02fe6: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
    *(uint64_t*)0x7fff001fee48 = v5711;

    // 0x140f03015: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
    *(uint64_t*)0x7fff001fee70 = v5789;

    // 0x140f03027: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
    *(uint64_t*)0x7fff001fee90 = v5822;

    // 0x140f0302b: mov qword ptr [r14 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
    *(uint64_t*)0x7fff001feec8 = v5456;

    // 0x140f03093: cmp r9, r8
    *(bytes<0>*)<sym> = t301;

    // 0x140f03096: adc r10d, esi
    *(bytes<0>*)<sym> = t302;

    // 0x140f03099: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t303;
    *(uint8_t*)0x7fff001fef2e = t304;
    *(uint8_t*)0x7fff001fef2d = t305;
    *(uint8_t*)0x7fff001fef2c = t306;
    *(uint8_t*)0x7fff001fef2b = t307;
    *(uint8_t*)0x7fff001fef2a = t308;
    *(uint8_t*)0x7fff001fef29 = t309;
    *(uint64_t*)0x7fff001fef28 = v5898;

    // 0x140f030c1: mov qword ptr [r14 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
    *(uint64_t*)0x7fff001fefb0 = v6036;

    // 0x140f03129: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x3a;
    *(uint8_t*)0x7fff001fee0e = 0x1b;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0x56;
    *(uint8_t*)0x7fff001fee0b = 0x93;
    *(uint8_t*)0x7fff001fee0a = 0xed;
    *(uint8_t*)0x7fff001fee09 = 0x5d;
    *(uint64_t*)0x7fff001fee08 = v6140;

    // 0x140f03131: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x24;
    *(uint8_t*)0x7fff001fee26 = 0xd4;
    *(uint8_t*)0x7fff001fee25 = 0x45;
    *(uint8_t*)0x7fff001fee24 = 0x99;
    *(uint8_t*)0x7fff001fee23 = 0xac;
    *(uint8_t*)0x7fff001fee22 = 0x30;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v6159;

    // 0x140f0321a: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0x81;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x6a;
    *(uint8_t*)0x7fff001fefdb = 0x1b;
    *(uint8_t*)0x7fff001fefda = 0x7b;
    *(uint8_t*)0x7fff001fefd9 = 0xc5;
    *(uint64_t*)0x7fff001fefd8 = v6434;

    // 0x140f032b0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0x29;
    *(uint64_t*)0x7fff001fefe0 = v6629;

    // 0x140f032c9: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x55;
    *(uint64_t*)0x7fff001fefe8 = v6660;

    // 0x140f032dc: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x30;
    *(uint8_t*)0x7fff001feff6 = 0xad;
    *(uint8_t*)0x7fff001feff5 = 0x2b;
    *(uint8_t*)0x7fff001feff4 = 0xf8;
    *(uint8_t*)0x7fff001feff3 = 0x6e;
    *(uint8_t*)0x7fff001feff2 = 0x86;
    *(uint8_t*)0x7fff001feff1 = 0x3;
    *(uint64_t*)0x7fff001feff0 = v6681;

    // 0x14045ca8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x14045ca94;

    // 0x14045ca9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x14045caa0;

    // 0x1868: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
