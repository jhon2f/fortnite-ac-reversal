# Devirtualized pseudocode — chain driver_1403b4da2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b4da2` |
| seed | `0xe50c73f8ac490afe` |
| insns_emulated | `4000` |
| expected_insns | `807` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94bcfbc1001c8af7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 775 |
| raw mem_writes | 7237 |
| stmts after lifting | 8012 |
| constant-only writes before fold | 7399 |
| constant-only writes after fold  | 7399 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 6783 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x94bcfbc1001c7281
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94bcfbc1001c8af9
```

## CSE common sub-expressions

```
    t1 = (v4733 ^ v4729)
    t2 = (v4735 * v4729)
    t3 = (v4746 >> 0x3c)
    t4 = zext<?>(v4785)
    t5 = (v4778 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
    t6 = (v4788 ^ v4742)
    t7 = (v4795 * v4729)
    t8 = (v4808 ^ v4806)
    t9 = (v4812 * v4806)
   t10 = (v4823 >> 0x3c)
   t11 = zext<?>(v4843)
   t12 = (v4836 >> (zext<64>(extract<7:0>(v4825)) & 0x3f))
   t13 = (v4846 ^ v4819)
   t14 = (v4853 * v4806)
   t15 = (v4802 ^ v4860)
   t16 = (v4871 ^ v4864)
   t17 = (v4882 ^ v4880)
   t18 = (v4884 * v4880)
   t19 = (v4895 >> 0x3c)
   t20 = zext<?>(v4915)
   t21 = (v4908 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t22 = (v4918 ^ v4891)
   t23 = (v4925 * v4880)
   t24 = (v4932 ^ v4860)
   t25 = (v4943 ^ v4936)
   t26 = (v4945 | v4873)
   t27 = concat(0x0, ((v5008 == 1) ? 0x1 : 0x0))
   t28 = (v5025 ^ v5012)
   t29 = (v5027 * v5012)
   t30 = (v5038 >> 0x3c)
   t31 = zext<?>(v5058)
   t32 = (v5051 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
   t33 = (v5061 ^ v5034)
   t34 = (v5075 * v5012)
   t35 = (v5082 ^ v4860)
   t36 = concat(0x0, ((v5108 == 1) ? 0x1 : 0x0))
   t37 = (v5116 ^ v5114)
   t38 = (v5118 * v5114)
   t39 = (v5129 >> 0x3c)
   t40 = zext<?>(v5149)
   t41 = (v5142 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
   t42 = (v5152 ^ v5125)
   t43 = (v5179 * v5114)
   t44 = (v5186 ^ v4860)
   t45 = (v5190 - v4727)
   t46 = (v5230 ^ v5226)
   t47 = (v5232 * v5226)
   t48 = (v5243 >> 0x3c)
   t49 = (v5269 >> 0xc)
   t50 = zext<?>(v5280)
   t51 = (v5273 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t52 = (v5290 + v5218)
   t53 = (v5283 ^ v5239)
   t54 = (v5300 * v5226)
   t55 = (v5311 ^ v5313)
   t56 = (v5315 * v5313)
   t57 = (v5326 >> 0x3c)
   t58 = (v5335 >> 0xc)
   t59 = zext<?>(v5346)
   t60 = (v5339 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t61 = (v5349 ^ v5322)
   t62 = (v5356 * v5313)
   t63 = (v5307 ^ v5363)
   t64 = (v5374 ^ v5367)
   t65 = (v5383 ^ v5385)
   t66 = (v5387 * v5385)
   t67 = (v5398 >> 0x3c)
   t68 = (v5407 >> 0xc)
   t69 = zext<?>(v5418)
   t70 = (v5411 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
   t71 = (v5421 ^ v5394)
   t72 = (v5428 * v5385)
   t73 = (v5435 ^ v5363)
   t74 = (v5446 ^ v5439)
   t75 = (v5448 | v5376)
   t76 = concat(0x0, ((v5533 == 1) ? 0x1 : 0x0))
   t77 = (v5545 ^ v5547)
   t78 = (v5549 * v5547)
   t79 = (v5560 >> 0x3c)
   t80 = (v5569 >> 0xc)
   t81 = zext<?>(v5580)
   t82 = (v5573 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t83 = (v5583 ^ v5556)
   t84 = (v5614 * v5547)
   t85 = (v5621 ^ v5363)
   t86 = concat(0x0, ((v5647 == 1) ? 0x1 : 0x0))
   t87 = (v5653 ^ v5655)
   t88 = (v5657 * v5655)
   t89 = (v5668 >> 0x3c)
   t90 = (v5677 >> 0xc)
   t91 = zext<?>(v5688)
   t92 = (v5681 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t93 = (v5691 ^ v5664)
   t94 = (v5707 * v5655)
   t95 = (v5714 ^ v5363)
   t96 = (v5718 - v4727)
   t97 = (v5757 + v5749)
   t98 = (v5820 - v5818)
   t99 = (v5847 - v5818)
  t100 = (v5849 - v5843)
  t101 = (v5818 + v5871)
  t102 = -(v5871)
  t103 = zext<?>(v5927)
  t104 = (v5930 * v5928)
  t105 = (v5928 - v5936)
  t106 = (v5932 - v5936)
  t107 = (v5950 - v5946)
  t108 = (v5936 + v5970)
  t109 = -(v5970)
  t110 = (v6026 - v6019)
  t111 = (v6036 + v6028)
  t112 = concat(extract<63:8>(v6007), 0x1)
  t113 = concat(extract<63:8>(v6007), 0x0)
  t114 = (v6259 - v6257)
  t115 = -(v6257)
  t116 = (v6273 - v6269)
  t117 = (v6257 + v6295)
  t118 = -(v6295)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v4052)
  t204 = extract<55:48>(v4052)
  t205 = extract<47:40>(v4052)
  t206 = extract<39:32>(v4052)
  t207 = extract<31:24>(v4052)
  t208 = extract<23:16>(v4052)
  t209 = extract<15:8>(v4052)
  t210 = extract<63:56>(v4067)
  t211 = extract<55:48>(v4067)
  t212 = extract<47:40>(v4067)
  t213 = extract<39:32>(v4067)
  t214 = extract<31:24>(v4067)
  t215 = extract<23:16>(v4067)
  t216 = extract<15:8>(v4067)
  t217 = extract<63:56>(v4080)
  t218 = extract<55:48>(v4080)
  t219 = extract<47:40>(v4080)
  t220 = extract<39:32>(v4080)
  t221 = extract<31:24>(v4080)
  t222 = extract<23:16>(v4080)
  t223 = extract<15:8>(v4080)
  t224 = extract<63:56>(v4093)
  t225 = extract<55:48>(v4093)
  t226 = extract<47:40>(v4093)
  t227 = extract<39:32>(v4093)
  t228 = extract<31:24>(v4093)
  t229 = extract<23:16>(v4093)
  t230 = extract<15:8>(v4093)
  t231 = extract<63:56>(v4106)
  t232 = extract<55:48>(v4106)
  t233 = extract<47:40>(v4106)
  t234 = extract<39:32>(v4106)
  t235 = extract<31:24>(v4106)
  t236 = extract<23:16>(v4106)
  t237 = extract<15:8>(v4106)
  t238 = extract<63:56>(v4119)
  t239 = extract<55:48>(v4119)
  t240 = extract<47:40>(v4119)
  t241 = extract<39:32>(v4119)
  t242 = extract<31:24>(v4119)
  t243 = extract<23:16>(v4119)
  t244 = extract<15:8>(v4119)
  t245 = extract<63:56>(v4132)
  t246 = extract<55:48>(v4132)
  t247 = extract<47:40>(v4132)
  t248 = extract<39:32>(v4132)
  t249 = extract<31:24>(v4132)
  t250 = extract<23:16>(v4132)
  t251 = extract<15:8>(v4132)
  t252 = extract<31:0>(v4748)
  t253 = extract<31:0>(v4825)
  t254 = extract<31:0>(v4897)
  t255 = extract<63:56>(v4810)
  t256 = extract<55:48>(v4810)
  t257 = extract<47:40>(v4810)
  t258 = extract<39:32>(v4810)
  t259 = extract<31:24>(v4810)
  t260 = extract<23:16>(v4810)
  t261 = extract<15:8>(v4810)
  t262 = extract<31:0>(v5040)
  t263 = (v5086 - v5093)
  t264 = extract<31:0>(v5131)
  t265 = extract<31:0>(v5245)
  t266 = extract<31:0>(v5328)
  t267 = extract<31:0>(v5400)
  t268 = extract<31:0>(v5562)
  t269 = (v5625 - v5632)
  t270 = extract<31:0>(v5670)
  t271 = extract<31:0>(v4067)
  t272 = extract<63:56>(v5925)
  t273 = extract<55:48>(v5925)
  t274 = extract<47:40>(v5925)
  t275 = extract<39:32>(v5925)
  t276 = extract<31:24>(v5925)
  t277 = extract<23:16>(v5925)
  t278 = extract<15:8>(v5925)
  t279 = extract<63:56>(v6007)
  t280 = extract<55:48>(v6007)
  t281 = extract<47:40>(v6007)
  t282 = extract<39:32>(v6007)
  t283 = extract<31:24>(v6007)
  t284 = extract<23:16>(v6007)
  t285 = extract<15:8>(v6007)
  t286 = extract<63:56>(v6323)
  t287 = extract<55:48>(v6323)
  t288 = extract<47:40>(v6323)
  t289 = extract<39:32>(v6323)
  t290 = extract<31:24>(v6323)
  t291 = extract<23:16>(v6323)
  t292 = extract<15:8>(v6323)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413bf20c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ae6ba3: mov rbp, rsp
    rbp = v2770;

    // 0x142ae6bad: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142ae6bb5: mov r8, r12
    r8 = v2673;

    // 0x142ae6be7: mov rdi, rdx
    rdi = v2834;

    // 0x142ae6bfc: mov r14, rdx
    r14 = v2855;

    // 0x142ae6c03: mov rax, qword ptr [r8 + 0xa8]
    rax = v2315;

    // 0x142ae6c0a: mov r15, r8
    r15 = v2794;

    // 0x142ae6c27: mov rbx, rdi
    rbx = v2836;

    // 0x142ae6c38: mov rdi, rdx
    rdi = v2923;

    // 0x142ae6c3e: mov r8, rdi
    r8 = v2927;

    // 0x142ae6c58: add r12, r9
    r12 = v2959;

    // 0x142ae6cae: imul rcx, rsi
    rcx = v3018;

    // 0x142ae6cb2: mov rdi, qword ptr [r15 + 0xf0]
    rdi = v2406;

    // 0x142ae6ce7: imul rdx, r14
    rdx = v3131;

    // 0x142ae6d0f: add r14, rdx
    r14 = v3139;

    // 0x142ae6d17: mov rbx, rdi
    rbx = v3064;

    // 0x142ae6d1d: mov r15, rdi
    r15 = v3064;

    // 0x142ae6d35: mov r10, rdx
    r10 = v3228;

    // 0x142ae6d43: add r10, r8
    r10 = v3241;

    // 0x142ae6d4d: mov rax, rsi
    rax = v3253;

    // 0x142ae6d54: add rax, r10
    rax = v3245;

    // 0x142ae6d71: mov r13, rax
    r13 = v3266;

    // 0x142ae6d77: add r13, r13
    r13 = v3294;

    // 0x142ae6d7a: add rax, r9
    rax = v3290;

    // 0x142ae6d7d: mov r9, rax
    r9 = v3309;

    // 0x142ae6d80: sub rax, r13
    rax = v3309;

    // 0x142ae6de6: mov r14, rcx
    r14 = v3283;

    // 0x142ae6e3d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x142ae6e44: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x142ae6e48: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x142ae6e71: mov r8, rdi
    r8 = v3656;

    // 0x142ae6e7b: mov rdx, r8
    rdx = v3669;

    // 0x142ae6e88: mov r10, r8
    r10 = v3669;

    // 0x142ae6eac: mov r15, rdi
    r15 = v3656;

    // 0x142ae6eb6: mov rdx, r15
    rdx = v3740;

    // 0x142ae6ebd: mov r9, r15
    r9 = v3740;

    // 0x142ae6ee5: mov rbx, rdi
    rbx = v3656;

    // 0x142ae6eef: mov rdx, rbx
    rdx = v3813;

    // 0x142ae6ef6: mov rsi, rbx
    rsi = v3813;

    // 0x142ae6f24: mov r9, rdi
    r9 = v3656;

    // 0x142ae6f2e: mov rdx, r9
    rdx = v3885;

    // 0x142ae6f35: mov rbx, r9
    rbx = v3885;

    // 0x142ae6f6b: add r11, r14
    r11 = v3596;

    // 0x142ae6f88: mov r9, rdi
    r9 = v3656;

    // 0x142ae6f92: mov rdx, r9
    rdx = v4004;

    // 0x142ae6f99: mov rbx, r9
    rbx = v4004;

    // 0x142ae6fa6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2794;

    // 0x142ae6faa: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x142ae6fb1: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x142ae6fbc: mov r14, qword ptr [rcx + 0x30]
    r14 = v2050;

    // 0x142ae6fc0: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x142ae6fc8: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x142ae6fd6: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x142ae6fe4: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x142ae6ff2: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x142ae7000: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x142ae7040: mov rbx, rax
    rbx = v4188;

    // 0x142ae7054: mov r9, rdi
    r9 = v3656;

    // 0x142ae705e: mov rdx, r9
    rdx = v4219;

    // 0x142ae7065: mov r15, qword ptr [rbp - 0x30]
    r15 = v2792;

    // 0x142ae7070: mov r8, r9
    r8 = v4219;

    // 0x142ae708a: mov r11, rdi
    r11 = v3656;

    // 0x142ae7094: mov rdx, r11
    rdx = v4289;

    // 0x142ae709b: mov r10, r11
    r10 = v4289;

    // 0x142ae70c0: mov r9, rdi
    r9 = v3656;

    // 0x142ae70ca: mov rdx, r9
    rdx = v4355;

    // 0x142ae70d1: mov r11, r9
    r11 = v4355;

    // 0x142ae70eb: mov rdx, rcx
    rdx = v4390;

    // 0x142ae7117: mov r9, qword ptr [rbp - 0x20]
    r9 = v2855;

    // 0x142ae712b: sub r8, r13
    r8 = v4463;

    // 0x142ae7135: imul r8, rcx
    r8 = v4465;

    // 0x142ae7139: mov rcx, rdx
    rcx = v4397;

    // 0x142ae714f: mov r9, rdi
    r9 = v3656;

    // 0x142ae7159: mov rdx, r9
    rdx = v4519;

    // 0x142ae7160: mov r11, r9
    r11 = v4519;

    // 0x142ae7195: mov r11, rdx
    r11 = v4596;

    // 0x142ae71ad: mov rdx, rdi
    rdx = v4625;

    // 0x142ae71b4: mov r9, rdi
    r9 = v4625;

    // 0x142ae71d2: add r8, r13
    r8 = v4486;

    // 0x142ae71d5: mov rax, r9
    rax = v4669;

    // 0x142ae71ec: add rcx, r8
    rcx = v4687;

    // 0x142ae71ef: mov r13, rcx
    r13 = v4719;

    // 0x142ae71fc: mov rdi, r14
    rdi = v4065;

    // 0x142ae71ff: mov r9, r14
    r9 = v4065;

    // 0x142ae7202: xor r9, r8
    r9 = t1;

    // 0x142ae7205: imul r9, r8
    r9 = t2;

    // 0x142ae7209: mov rdx, r9
    rdx = v4742;

    // 0x142ae720c: shr rdx, 0x3c
    rdx = t3;

    // 0x142ae7210: mov r14, r15
    r14 = v4232;

    // 0x142ae721a: mov rsi, r9
    rsi = v4742;

    // 0x142ae721f: shr rsi, cl
    rsi = v4774;

    // 0x142ae7222: mov ecx, edx
    rcx = t4;

    // 0x142ae7224: shr rsi, cl
    rsi = t5;

    // 0x142ae7227: xor rsi, r9
    rsi = t6;

    // 0x142ae722a: imul rsi, r8
    rsi = t7;

    // 0x142ae7238: mov r9, rdi
    r9 = v4731;

    // 0x142ae723b: mov r12, rdi
    r12 = v4731;

    // 0x142ae723e: xor r9, r8
    r9 = t8;

    // 0x142ae7241: imul r9, r8
    r9 = t9;

    // 0x142ae7245: mov rdx, r9
    rdx = v4819;

    // 0x142ae7248: shr rdx, 0x3c
    rdx = t10;

    // 0x142ae724c: mov r10, r9
    r10 = v4819;

    // 0x142ae7251: shr r10, cl
    r10 = v4832;

    // 0x142ae7254: mov ecx, edx
    rcx = t11;

    // 0x142ae7256: shr r10, cl
    r10 = t12;

    // 0x142ae7259: xor r10, r9
    r10 = t13;

    // 0x142ae725c: imul r10, r8
    r10 = t14;

    // 0x142ae7260: xor rsi, r10
    rsi = t15;

    // 0x142ae726d: xor r8, rsi
    r8 = t16;

    // 0x142ae727a: mov r9, rdi
    r9 = v4731;

    // 0x142ae727d: xor r9, rsi
    r9 = t17;

    // 0x142ae7280: imul r9, rsi
    r9 = t18;

    // 0x142ae7284: mov rdx, r9
    rdx = v4891;

    // 0x142ae7287: shr rdx, 0x3c
    rdx = t19;

    // 0x142ae728b: mov r11, r9
    r11 = v4891;

    // 0x142ae7290: shr r11, cl
    r11 = v4904;

    // 0x142ae7293: mov ecx, edx
    rcx = t20;

    // 0x142ae7295: shr r11, cl
    r11 = t21;

    // 0x142ae7298: xor r11, r9
    r11 = t22;

    // 0x142ae729b: imul r11, rsi
    r11 = t23;

    // 0x142ae729f: xor r11, r10
    r11 = t24;

    // 0x142ae72ac: xor rcx, r11
    rcx = t25;

    // 0x142ae72af: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2836;

    // 0x142ae72d0: mov r9, rsi
    r9 = v4986;

    // 0x142ae72d7: or rcx, r8
    rcx = t26;

    // 0x142ae72da: sete bl
    rbx = t27;

    // 0x142ae72eb: mov r8, r12
    r8 = v4810;

    // 0x142ae72ee: xor r8, rsi
    r8 = t28;

    // 0x142ae72f1: imul r8, rsi
    r8 = t29;

    // 0x142ae72f5: mov rdx, r8
    rdx = v5034;

    // 0x142ae72f8: shr rdx, 0x3c
    rdx = t30;

    // 0x142ae72fc: mov r11, r8
    r11 = v5034;

    // 0x142ae7301: shr r11, cl
    r11 = v5047;

    // 0x142ae7304: mov ecx, edx
    rcx = t31;

    // 0x142ae7306: shr r11, cl
    r11 = t32;

    // 0x142ae730c: xor r11, r8
    r11 = t33;

    // 0x142ae730f: imul r11, rsi
    r11 = t34;

    // 0x142ae7313: xor r11, r10
    r11 = t35;

    // 0x142ae7325: sete dl
    rdx = t36;

    // 0x142ae7328: mov rdi, rdx
    rdi = v5110;

    // 0x142ae7335: mov r11, r12
    r11 = v4810;

    // 0x142ae7338: xor r11, r8
    r11 = t37;

    // 0x142ae733b: imul r11, r8
    r11 = t38;

    // 0x142ae733f: mov rdx, r11
    rdx = v5125;

    // 0x142ae7342: shr rdx, 0x3c
    rdx = t39;

    // 0x142ae7346: mov rsi, r11
    rsi = v5125;

    // 0x142ae734b: shr rsi, cl
    rsi = v5138;

    // 0x142ae734e: mov ecx, edx
    rcx = t40;

    // 0x142ae7350: shr rsi, cl
    rsi = t41;

    // 0x142ae735c: xor rsi, r11
    rsi = t42;

    // 0x142ae735f: imul rsi, r8
    rsi = t43;

    // 0x142ae7363: xor rsi, r10
    rsi = t44;

    // 0x142ae7366: mov r12, r13
    r12 = v4727;

    // 0x142ae736d: sub rsi, r13
    rsi = t45;

    // 0x142ae7370: sub rsi, r9
    rsi = v5210;

    // 0x142ae737d: mov r9, qword ptr [rbp - 0x48]
    r9 = v4067;

    // 0x142ae7381: mov rbx, r9
    rbx = v5228;

    // 0x142ae7384: xor rbx, r10
    rbx = t46;

    // 0x142ae7387: imul rbx, r10
    rbx = t47;

    // 0x142ae738b: mov rdx, rbx
    rdx = v5239;

    // 0x142ae738e: shr rdx, 0x3c
    rdx = t48;

    // 0x142ae7392: mov rax, r15
    rax = v4232;

    // 0x142ae739d: mov r8, rbx
    r8 = v5239;

    // 0x142ae73a3: shr r8, cl
    r8 = t49;

    // 0x142ae73a6: mov ecx, edx
    rcx = t50;

    // 0x142ae73a8: shr r8, cl
    r8 = t51;

    // 0x142ae73b5: add r11, rsi
    r11 = t52;

    // 0x142ae73b8: xor r8, rbx
    r8 = t53;

    // 0x142ae73bb: imul r8, r10
    r8 = t54;

    // 0x142ae73bf: mov rsi, r9
    rsi = v5228;

    // 0x142ae73cc: xor rsi, r10
    rsi = t55;

    // 0x142ae73cf: imul rsi, r10
    rsi = t56;

    // 0x142ae73d3: mov rdx, rsi
    rdx = v5322;

    // 0x142ae73d6: shr rdx, 0x3c
    rdx = t57;

    // 0x142ae73da: mov r13, rsi
    r13 = v5322;

    // 0x142ae73e0: shr r13, cl
    r13 = t58;

    // 0x142ae73e3: mov ecx, edx
    rcx = t59;

    // 0x142ae73e5: shr r13, cl
    r13 = t60;

    // 0x142ae73e8: xor r13, rsi
    r13 = t61;

    // 0x142ae73eb: imul r13, r10
    r13 = t62;

    // 0x142ae73ef: xor r8, r13
    r8 = t63;

    // 0x142ae73fc: xor r10, r8
    r10 = t64;

    // 0x142ae73ff: mov rsi, r9
    rsi = v5228;

    // 0x142ae740c: xor rsi, r8
    rsi = t65;

    // 0x142ae740f: imul rsi, r8
    rsi = t66;

    // 0x142ae7413: mov rdx, rsi
    rdx = v5394;

    // 0x142ae7416: shr rdx, 0x3c
    rdx = t67;

    // 0x142ae741a: mov rbx, rsi
    rbx = v5394;

    // 0x142ae7420: shr rbx, cl
    rbx = t68;

    // 0x142ae7423: mov ecx, edx
    rcx = t69;

    // 0x142ae7425: shr rbx, cl
    rbx = t70;

    // 0x142ae7428: xor rbx, rsi
    rbx = t71;

    // 0x142ae742b: imul rbx, r8
    rbx = t72;

    // 0x142ae742f: xor rbx, r13
    rbx = t73;

    // 0x142ae743c: xor rcx, rbx
    rcx = t74;

    // 0x142ae743f: mov rsi, r11
    rsi = v5292;

    // 0x142ae744c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3038;

    // 0x142ae7456: mov rax, qword ptr [rbp - 0x40]
    rax = v4986;

    // 0x142ae745a: add rsi, rax
    rsi = v5483;

    // 0x142ae745d: add rsi, r12
    rsi = v5197;

    // 0x142ae7478: or rcx, r10
    rcx = t75;

    // 0x142ae7485: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3074;

    // 0x142ae748d: sete dil
    rdi = t76;

    // 0x142ae7491: mov rax, r9
    rax = v5228;

    // 0x142ae7494: mov rbx, r9
    rbx = v5228;

    // 0x142ae74a1: xor rbx, r15
    rbx = t77;

    // 0x142ae74a4: imul rbx, r15
    rbx = t78;

    // 0x142ae74a8: mov r9, rbx
    r9 = v5556;

    // 0x142ae74ab: shr r9, 0x3c
    r9 = t79;

    // 0x142ae74af: mov rdx, rbx
    rdx = v5556;

    // 0x142ae74b5: shr rdx, cl
    rdx = t80;

    // 0x142ae74b8: mov ecx, r9d
    rcx = t81;

    // 0x142ae74bb: shr rdx, cl
    rdx = t82;

    // 0x142ae74be: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3345;

    // 0x142ae74c5: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3372;

    // 0x142ae74cc: mov r12, qword ptr [rbp - 0x98]
    r12 = v3958;

    // 0x142ae74da: xor rdx, rbx
    rdx = t83;

    // 0x142ae74dd: imul rdx, r15
    rdx = t84;

    // 0x142ae74e1: xor rdx, r13
    rdx = t85;

    // 0x142ae74f4: sete r9b
    r9 = t86;

    // 0x142ae74f8: mov r12, r9
    r12 = v5649;

    // 0x142ae74fb: mov rdx, rax
    rdx = v5543;

    // 0x142ae7508: xor rdx, rbx
    rdx = t87;

    // 0x142ae750b: imul rdx, rbx
    rdx = t88;

    // 0x142ae750f: mov r11, rdx
    r11 = v5664;

    // 0x142ae7512: shr r11, 0x3c
    r11 = t89;

    // 0x142ae7516: mov r9, rdx
    r9 = v5664;

    // 0x142ae751c: shr r9, cl
    r9 = t90;

    // 0x142ae751f: mov ecx, r11d
    rcx = t91;

    // 0x142ae7522: shr r9, cl
    r9 = t92;

    // 0x142ae752c: xor r9, rdx
    r9 = t93;

    // 0x142ae752f: imul r9, rbx
    r9 = t94;

    // 0x142ae7533: xor r9, r13
    r9 = t95;

    // 0x142ae7536: sub r9, qword ptr [rbp - 0x58]
    r9 = t96;

    // 0x142ae753a: sub r9, qword ptr [rbp - 0x40]
    r9 = v5725;

    // 0x142ae753e: sub r9, qword ptr [rbp - 0x60]
    r9 = v5733;

    // 0x142ae7542: sub r9, r8
    r9 = v5741;

    // 0x142ae754f: add rcx, r9
    rcx = t97;

    // 0x142ae7556: add rsi, r8
    rsi = v5767;

    // 0x142ae7566: mov r14, r12
    r14 = v5700;

    // 0x142ae7571: add rax, rcx
    rax = v5785;

    // 0x142ae7574: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4052;

    // 0x142ae757b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4106;

    // 0x142ae7582: sub rsi, rdx
    rsi = t98;

    // 0x142ae7585: mov r13, qword ptr [rbp - 0x70]
    r13 = v4596;

    // 0x142ae7589: mov rcx, r13
    rcx = v5830;

    // 0x142ae758c: mov r12, qword ptr [rbp - 0x78]
    r12 = v4473;

    // 0x142ae7590: or rcx, r12
    rcx = v5834;

    // 0x142ae7593: imul rsi, rcx
    rsi = v5822;

    // 0x142ae7597: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4080;

    // 0x142ae759e: sub r15, rdx
    r15 = t99;

    // 0x142ae75a1: sub r15, rsi
    r15 = t100;

    // 0x142ae75a4: mov r9, qword ptr [rbp - 0x20]
    r9 = v4973;

    // 0x142ae75ac: add r15, rsi
    r15 = v5843;

    // 0x142ae75af: add rdx, r15
    rdx = t101;

    // 0x142ae75b2: mov rsi, rdx
    rsi = v5879;

    // 0x142ae75b5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5161;

    // 0x142ae75b9: or rdx, qword ptr [rbp - 0x18]
    rdx = v5511;

    // 0x142ae75bd: or rdx, r14
    rdx = v5793;

    // 0x142ae75c0: neg r15
    r15 = t102;

    // 0x142ae75c7: add r15, rsi
    r15 = v5887;

    // 0x142ae75ca: mov r14, r15
    r14 = v5917;

    // 0x142ae75cd: mov esi, dword ptr [rbp - 0x48]
    rsi = t103;

    // 0x142ae75da: imul rdi, rsi
    rdi = t104;

    // 0x142ae75de: mov r8, qword ptr [rbp - 0x68]
    r8 = v4810;

    // 0x142ae75e2: sub rsi, r8
    rsi = t105;

    // 0x142ae75e5: imul rsi, r12
    rsi = v5938;

    // 0x142ae75e9: sub rdi, r8
    rdi = t106;

    // 0x142ae75ec: sub rdi, rsi
    rdi = t107;

    // 0x142ae75f3: add rdi, rsi
    rdi = v5946;

    // 0x142ae75f6: add r8, rdi
    r8 = t108;

    // 0x142ae75f9: mov rsi, rdx
    rsi = v5898;

    // 0x142ae75fc: or rsi, r9
    rsi = v5865;

    // 0x142ae75ff: neg rdi
    rdi = t109;

    // 0x142ae7606: add rdi, r8
    rdi = v5978;

    // 0x142ae7613: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x142ae761a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4093;

    // 0x142ae7621: sub rbx, r8
    rbx = t110;

    // 0x142ae762e: add r9, rbx
    r9 = t111;

    // 0x142ae7631: mov r15, qword ptr [rbp - 0x80]
    r15 = v4572;

    // 0x142ae764f: mov r15, qword ptr [rbp - 0x38]
    r15 = v2794;

    // 0x142ae765e: setne dil
    rdi = t112;

    // 0x142ae7662: or dil, r11b
    rdi = t112;

    // 0x142ae7665: and dil, bl
    rdi = t113;

    // 0x142ae766c: or rdi, rsi
    rdi = v5988;

    // 0x142ae7680: add r9, rdi
    r9 = v6135;

    // 0x142ae7694: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3596;

    // 0x142ae769f: mov r9, qword ptr [rbp - 0x100]
    r9 = v3064;

    // 0x142ae76a6: sub r8, r9
    r8 = v6170;

    // 0x142ae76a9: imul r8, r12
    r8 = v6178;

    // 0x142ae76ad: sub rdi, r9
    rdi = v6172;

    // 0x142ae76b7: add rdi, r8
    rdi = v6186;

    // 0x142ae76ba: add r9, rdi
    r9 = v6210;

    // 0x142ae76c4: add rdi, r9
    rdi = v6218;

    // 0x142ae76ce: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4132;

    // 0x142ae76d5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4119;

    // 0x142ae76dc: sub rdi, rsi
    rdi = t114;

    // 0x142ae76df: imul rdi, rcx
    rdi = v6261;

    // 0x142ae76e3: sub r10, rsi
    r10 = t115;

    // 0x142ae76e6: sub r10, rdi
    r10 = t116;

    // 0x142ae76e9: mov r14, qword ptr [rbp - 0x20]
    r14 = v4973;

    // 0x142ae76f1: add r10, rdi
    r10 = v6269;

    // 0x142ae76f4: add rsi, r10
    rsi = t117;

    // 0x142ae76f7: neg r10
    r10 = t118;

    // 0x142ae76fe: add r10, rsi
    r10 = v6303;

    // 0x142ae7727: sub rdx, rcx
    rdx = v6356;

    // 0x142ae772a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5511;

    // 0x142ae7732: add rcx, qword ptr [rbp - 0x50]
    rcx = v4039;

    // 0x142ae7743: add rsi, rdx
    rsi = v6382;

    // 0x142ae7757: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4188;

    // 0x142ae777a: lea rsi, [rdx + r8]
    rsi = v6423;

    // 0x142ae777e: imul rsi, r12
    rsi = v6425;

    // 0x142ae7796: sub rdx, rdi
    rdx = v6431;

    // 0x142ae77aa: sub rdx, r9
    rdx = v6453;

    // 0x142ae77bf: sub rdx, r10
    rdx = v6475;

    // 0x142ae77d3: sub rdx, r11
    rdx = v6497;

    // 0x142ae77de: add rcx, qword ptr [rbp - 0x108]
    rcx = v3616;

    // 0x142ae77e8: add rcx, rdi
    rcx = v6547;

    // 0x142ae77eb: add rcx, r9
    rcx = v6555;

    // 0x142ae77ee: add rcx, r10
    rcx = v6563;

    // 0x142ae77f1: add rcx, r11
    rcx = v6571;

    // 0x142ae77f4: add rcx, rdx
    rcx = v6579;

    // 0x142ae7807: mov r12, r15
    r12 = v6075;

    // 0x142ae7811: pop rbp
    rbp = v2057;

    // 0x140481cdf: mov rsp, r12
    rsp = v6613;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5925;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6007;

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
    r9 = v6149;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6238;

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
    rdx = v6323;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140481cef: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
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
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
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
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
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
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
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
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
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

    // 0x1403b4db9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413bf21d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413bf22e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ae6ba2: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ae6bcf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4991f9212477a29;

    // 0x142ae6be1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4991f9212477a2a;

    // 0x142ae6bf6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc26f5d8776e0c6c;

    // 0x142ae6bff: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2855;

    // 0x142ae6c0d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x142ae6c1b: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc26f5d8776e0c6b;

    // 0x142ae6c21: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ae6c2a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x142ae6c6a: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142ae6c94: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xbdaf0a37b78080cc;

    // 0x142ae6ca4: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3038;

    // 0x142ae6cbf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3074;

    // 0x142ae6ccd: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x78;
    *(uint8_t*)0x7fff001fee06 = 0x46;
    *(uint8_t*)0x7fff001fee05 = 0x5b;
    *(uint8_t*)0x7fff001fee04 = 0x7b;
    *(uint8_t*)0x7fff001fee03 = 0xa0;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x4f;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142ae6d20: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3064;

    // 0x142ae6d9e: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3345;

    // 0x142ae6dac: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3372;

    // 0x142ae6db6: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae6def: cmp r8, r10
    *(bytes<0>*)<sym> = v3241;

    // 0x142ae6df6: cmp rcx, r10
    *(bytes<0>*)<sym> = v3283;

    // 0x142ae6e1c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae6e4f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3616;

    // 0x142ae6e5c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x94;
    *(uint8_t*)0x7fff001fed4e = 0xbc;
    *(uint8_t*)0x7fff001fed4d = 0xfb;
    *(uint8_t*)0x7fff001fed4c = 0xc1;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v3596;

    // 0x142ae6f6e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x94;
    *(uint8_t*)0x7fff001fed9e = 0xbc;
    *(uint8_t*)0x7fff001fed9d = 0xfb;
    *(uint8_t*)0x7fff001fed9c = 0xc1;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1c;
    *(uint8_t*)0x7fff001fed99 = 0x72;
    *(uint64_t*)0x7fff001fed98 = v3958;

    // 0x142ae6fad: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x59;
    *(uint8_t*)0x7fff001fede6 = 0xde;
    *(uint8_t*)0x7fff001fede5 = 0xab;
    *(uint8_t*)0x7fff001fede4 = 0x81;
    *(uint8_t*)0x7fff001fede3 = 0x8d;
    *(uint8_t*)0x7fff001fede2 = 0xe5;
    *(uint8_t*)0x7fff001fede1 = 0x4b;
    *(uint64_t*)0x7fff001fede0 = v4039;

    // 0x142ae6fb5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t203;
    *(uint8_t*)0x7fff001fed86 = t204;
    *(uint8_t*)0x7fff001fed85 = t205;
    *(uint8_t*)0x7fff001fed84 = t206;
    *(uint8_t*)0x7fff001fed83 = t207;
    *(uint8_t*)0x7fff001fed82 = t208;
    *(uint8_t*)0x7fff001fed81 = t209;
    *(uint64_t*)0x7fff001fed80 = v4052;

    // 0x142ae6fc4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t210;
    *(uint8_t*)0x7fff001fedee = t211;
    *(uint8_t*)0x7fff001feded = t212;
    *(uint8_t*)0x7fff001fedec = t213;
    *(uint8_t*)0x7fff001fedeb = t214;
    *(uint8_t*)0x7fff001fedea = t215;
    *(uint8_t*)0x7fff001fede9 = t216;
    *(uint64_t*)0x7fff001fede8 = v4067;

    // 0x142ae6fcf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t217;
    *(uint8_t*)0x7fff001fed7e = t218;
    *(uint8_t*)0x7fff001fed7d = t219;
    *(uint8_t*)0x7fff001fed7c = t220;
    *(uint8_t*)0x7fff001fed7b = t221;
    *(uint8_t*)0x7fff001fed7a = t222;
    *(uint8_t*)0x7fff001fed79 = t223;
    *(uint64_t*)0x7fff001fed78 = v4080;

    // 0x142ae6fdd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t224;
    *(uint8_t*)0x7fff001fed6e = t225;
    *(uint8_t*)0x7fff001fed6d = t226;
    *(uint8_t*)0x7fff001fed6c = t227;
    *(uint8_t*)0x7fff001fed6b = t228;
    *(uint8_t*)0x7fff001fed6a = t229;
    *(uint8_t*)0x7fff001fed69 = t230;
    *(uint64_t*)0x7fff001fed68 = v4093;

    // 0x142ae6feb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t231;
    *(uint8_t*)0x7fff001fed8e = t232;
    *(uint8_t*)0x7fff001fed8d = t233;
    *(uint8_t*)0x7fff001fed8c = t234;
    *(uint8_t*)0x7fff001fed8b = t235;
    *(uint8_t*)0x7fff001fed8a = t236;
    *(uint8_t*)0x7fff001fed89 = t237;
    *(uint64_t*)0x7fff001fed88 = v4106;

    // 0x142ae6ff9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t238;
    *(uint8_t*)0x7fff001fed56 = t239;
    *(uint8_t*)0x7fff001fed55 = t240;
    *(uint8_t*)0x7fff001fed54 = t241;
    *(uint8_t*)0x7fff001fed53 = t242;
    *(uint8_t*)0x7fff001fed52 = t243;
    *(uint8_t*)0x7fff001fed51 = t244;
    *(uint64_t*)0x7fff001fed50 = v4119;

    // 0x142ae7007: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t245;
    *(uint8_t*)0x7fff001fed5e = t246;
    *(uint8_t*)0x7fff001fed5d = t247;
    *(uint8_t*)0x7fff001fed5c = t248;
    *(uint8_t*)0x7fff001fed5b = t249;
    *(uint8_t*)0x7fff001fed5a = t250;
    *(uint8_t*)0x7fff001fed59 = t251;
    *(uint64_t*)0x7fff001fed58 = v4132;

    // 0x142ae701b: mov dword ptr [rax + r12], ecx
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint32_t*)0x7fff001ff208 = 0x0;

    // 0x142ae7033: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc1a594e3b2bd526d;

    // 0x142ae7043: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4188;

    // 0x142ae70ee: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xaf;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0x22;
    *(uint8_t*)0x7fff001fedac = 0xa5;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x36;
    *(uint8_t*)0x7fff001feda9 = 0xa;
    *(uint64_t*)0x7fff001feda8 = v4390;

    // 0x142ae710c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xc2;
    *(uint8_t*)0x7fff001feda6 = 0x39;
    *(uint8_t*)0x7fff001feda5 = 0x32;
    *(uint8_t*)0x7fff001feda4 = 0xc5;
    *(uint8_t*)0x7fff001feda3 = 0xe1;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0xe9;
    *(uint64_t*)0x7fff001feda0 = v4430;

    // 0x142ae7131: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4473;

    // 0x142ae7184: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x5f;
    *(uint8_t*)0x7fff001fedb6 = 0x1b;
    *(uint8_t*)0x7fff001fedb5 = 0x4c;
    *(uint8_t*)0x7fff001fedb4 = 0x29;
    *(uint8_t*)0x7fff001fedb3 = 0x7e;
    *(uint8_t*)0x7fff001fedb2 = 0x4;
    *(uint8_t*)0x7fff001fedb1 = 0x5c;
    *(uint64_t*)0x7fff001fedb0 = v4572;

    // 0x142ae7198: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4596;

    // 0x142ae71cb: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xa5;
    *(uint8_t*)0x7fff001fed96 = 0x3d;
    *(uint8_t*)0x7fff001fed95 = 0x8c;
    *(uint8_t*)0x7fff001fed94 = 0x44;
    *(uint8_t*)0x7fff001fed93 = 0x69;
    *(uint8_t*)0x7fff001fed92 = 0x50;
    *(uint8_t*)0x7fff001fed91 = 0xa8;
    *(uint64_t*)0x7fff001fed90 = v4669;

    // 0x142ae7222: mov ecx, edx
    *(bytes<0>*)<sym> = t252;

    // 0x142ae7254: mov ecx, edx
    *(bytes<0>*)<sym> = t253;

    // 0x142ae7293: mov ecx, edx
    *(bytes<0>*)<sym> = t254;

    // 0x142ae72c8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4973;

    // 0x142ae72d3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4986;

    // 0x142ae72e7: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t255;
    *(uint8_t*)0x7fff001fedce = t256;
    *(uint8_t*)0x7fff001fedcd = t257;
    *(uint8_t*)0x7fff001fedcc = t258;
    *(uint8_t*)0x7fff001fedcb = t259;
    *(uint8_t*)0x7fff001fedca = t260;
    *(uint8_t*)0x7fff001fedc9 = t261;
    *(uint64_t*)0x7fff001fedc8 = v4810;

    // 0x142ae7304: mov ecx, edx
    *(bytes<0>*)<sym> = t262;

    // 0x142ae7322: cmp r11, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x142ae734e: mov ecx, edx
    *(bytes<0>*)<sym> = t264;

    // 0x142ae7358: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5161;

    // 0x142ae7369: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x15;
    *(uint8_t*)0x7fff001fedde = 0x99;
    *(uint8_t*)0x7fff001feddd = 0xda;
    *(uint8_t*)0x7fff001feddc = 0x8b;
    *(uint8_t*)0x7fff001feddb = 0xd;
    *(uint8_t*)0x7fff001fedda = 0x91;
    *(uint8_t*)0x7fff001fedd9 = 0x2a;
    *(uint64_t*)0x7fff001fedd8 = v4727;

    // 0x142ae73a6: mov ecx, edx
    *(bytes<0>*)<sym> = t265;

    // 0x142ae73e3: mov ecx, edx
    *(bytes<0>*)<sym> = t266;

    // 0x142ae7423: mov ecx, edx
    *(bytes<0>*)<sym> = t267;

    // 0x142ae7446: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5457;

    // 0x142ae7470: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5511;

    // 0x142ae74b8: mov ecx, r9d
    *(bytes<0>*)<sym> = t268;

    // 0x142ae74d3: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x94;
    *(uint8_t*)0x7fff001ff00e = 0xbc;
    *(uint8_t*)0x7fff001ff00d = 0xfb;
    *(uint8_t*)0x7fff001ff00c = 0xc1;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v5594;

    // 0x142ae74f1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x142ae751f: mov ecx, r11d
    *(bytes<0>*)<sym> = t270;

    // 0x142ae7569: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5700;

    // 0x142ae75cd: mov esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t271;

    // 0x142ae7653: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x46;
    *(uint8_t*)0x7fff001fee46 = 0x83;
    *(uint8_t*)0x7fff001fee45 = 0x2a;
    *(uint8_t*)0x7fff001fee44 = 0xbe;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x9b;
    *(uint8_t*)0x7fff001fee41 = 0xbe;
    *(uint64_t*)0x7fff001fee40 = v5810;

    // 0x142ae7656: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
    *(uint64_t*)0x7fff001fee48 = v5925;

    // 0x142ae765a: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
    *(uint64_t*)0x7fff001fee70 = v6007;

    // 0x142ae7683: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6149;

    // 0x142ae76c7: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x94;
    *(uint8_t*)0x7fff001fef36 = 0xbc;
    *(uint8_t*)0x7fff001fef35 = 0xfb;
    *(uint8_t*)0x7fff001fef34 = 0xc1;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1c;
    *(uint8_t*)0x7fff001fef31 = 0x72;
    *(uint64_t*)0x7fff001fef30 = v6238;

    // 0x142ae7701: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
    *(uint64_t*)0x7fff001fefb0 = v6323;

    // 0x142ae7746: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0x49;
    *(uint8_t*)0x7fff001fefdd = 0x44;
    *(uint8_t*)0x7fff001fefdc = 0xc8;
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0xdc;
    *(uint8_t*)0x7fff001fefd9 = 0x8a;
    *(uint64_t*)0x7fff001fefd8 = v6390;

    // 0x140481ce2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140481ce7;

    // 0x140481cef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x140481cf3;

    // 0x94bcfbc1001c8af7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = 0x3c;
```
