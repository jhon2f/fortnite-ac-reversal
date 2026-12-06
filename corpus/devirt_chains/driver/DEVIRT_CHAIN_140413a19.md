# Devirtualized pseudocode — chain driver_140413a19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413a19` |
| seed | `0x1c6c22181ead583e` |
| insns_emulated | `4000` |
| expected_insns | `790` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735946` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 759 |
| raw mem_writes | 7226 |
| stmts after lifting | 7985 |
| constant-only writes before fold | 7344 |
| constant-only writes after fold  | 7344 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 6786 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735948
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2954)
    t2 = zext<?>(v2957)
    t3 = zext<?>(v2965)
    t4 = zext<?>(v2968)
    t5 = (v2976 >> 0x19)
    t6 = zext<?>(v2998)
    t7 = zext<?>(v3001)
    t8 = zext<?>(v3017)
    t9 = (v3018 << 0x19)
   t10 = (v2969 | v3028)
   t11 = zext<?>(v3042)
   t12 = (v3050 >> 0x32)
   t13 = concat(extract<63:16>(v3052), (extract<15:0>(v3052) + zext<?>(v3061)))
   t14 = zext<?>(v3076)
   t15 = (v3077 << 0x32)
   t16 = (v3035 & v3086)
   t17 = (v3088 | v3079)
   t18 = (v3300 - v3095)
   t19 = (v3095 + v2884)
   t20 = (v3428 + v3424)
   t21 = (v4527 ^ v4525)
   t22 = (v4529 * v4525)
   t23 = (v4540 >> 0x3c)
   t24 = (v4549 >> 0x20)
   t25 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t26 = (v4567 ^ v4565)
   t27 = (v4569 * v4565)
   t28 = (v4580 >> 0x3c)
   t29 = (v4589 >> 0x20)
   t30 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t31 = (v4558 ^ v4536)
   t32 = (v4605 * v4525)
   t33 = (v4598 ^ v4576)
   t34 = (v4616 * v4565)
   t35 = (v4623 ^ v4612)
   t36 = (v4634 ^ v4627)
   t37 = (v4645 ^ v4643)
   t38 = (v4647 * v4643)
   t39 = (v4658 >> 0x3c)
   t40 = (v4667 >> 0x20)
   t41 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t42 = (v4676 ^ v4654)
   t43 = (v4683 * v4643)
   t44 = (v4690 ^ v4612)
   t45 = (v4701 ^ v4694)
   t46 = (v4712 ^ v4710)
   t47 = (v4714 * v4710)
   t48 = (v4725 >> 0x3c)
   t49 = (v4734 >> 0x20)
   t50 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t51 = (v4703 | v4636)
   t52 = (v4743 ^ v4721)
   t53 = (v4757 * v4710)
   t54 = (v4764 ^ v4612)
   t55 = (v4775 ^ v4768)
   t56 = (v4777 | v4750)
   t57 = concat(0x0, ((v4831 == 1) ? 0x1 : 0x0))
   t58 = (v4135 ^ v4857)
   t59 = (v4859 * v4857)
   t60 = (v4870 >> 0x3c)
   t61 = (v4879 >> 0x20)
   t62 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t63 = (v4888 ^ v4866)
   t64 = (v4895 * v4857)
   t65 = (v4902 ^ v4612)
   t66 = (v4942 + v4934)
   t67 = (v4993 ^ v4991)
   t68 = (v4995 * v4991)
   t69 = (v5006 >> 0x3c)
   t70 = (v5015 >> 0x20)
   t71 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
   t72 = (v5024 ^ v5002)
   t73 = (v5039 * v4991)
   t74 = (v5052 ^ v5050)
   t75 = (v5054 * v5050)
   t76 = (v5065 >> 0x3c)
   t77 = (v5074 >> 0x20)
   t78 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t79 = (v5083 ^ v5061)
   t80 = (v5090 * v5050)
   t81 = (v5046 ^ v5097)
   t82 = (v5108 ^ v5101)
   t83 = (v5132 ^ v5130)
   t84 = (v5134 * v5130)
   t85 = (v5145 >> 0x3c)
   t86 = (v5154 >> 0x20)
   t87 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
   t88 = (v5163 ^ v5141)
   t89 = (v5170 * v5130)
   t90 = (v5177 ^ v5097)
   t91 = (v5190 ^ v5188)
   t92 = (v5192 * v5188)
   t93 = (v5203 >> 0x3c)
   t94 = (v5212 >> 0x20)
   t95 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t96 = (v5228 ^ v5181)
   t97 = (v5221 ^ v5199)
   t98 = (v5250 * v5188)
   t99 = (v5257 ^ v5097)
  t100 = (v5268 ^ v5261)
  t101 = (v5328 | v5117)
  t102 = (v5330 | v5270)
  t103 = concat(0x0, ((v5349 == 1) ? 0x1 : 0x0))
  t104 = (v4137 ^ v5373)
  t105 = (v5375 * v5373)
  t106 = (v5386 >> 0x3c)
  t107 = (v5395 >> 0x20)
  t108 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
  t109 = (v5404 ^ v5382)
  t110 = (v5411 * v5373)
  t111 = (v5418 ^ v5097)
  t112 = (v5449 ^ v5445)
  t113 = (v5451 * v5445)
  t114 = (v5462 >> 0x3c)
  t115 = (v5471 >> 0x20)
  t116 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
  t117 = (v5487 + v5437)
  t118 = (v5480 ^ v5458)
  t119 = (v5497 * v5445)
  t120 = (v5510 ^ v5508)
  t121 = (v5512 * v5508)
  t122 = (v5523 >> 0x3c)
  t123 = (v5532 >> 0x20)
  t124 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t125 = (v5541 ^ v5519)
  t126 = (v5548 * v5508)
  t127 = (v5555 ^ v5504)
  t128 = (v5568 ^ v5566)
  t129 = (v5570 * v5566)
  t130 = (v5581 >> 0x3c)
  t131 = (v5590 >> 0x20)
  t132 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
  t133 = (v5606 ^ v5559)
  t134 = (v5599 ^ v5577)
  t135 = (v5615 * v5566)
  t136 = (v5622 ^ v5504)
  t137 = (v5633 ^ v5626)
  t138 = (v5635 | v5608)
  t139 = (v5651 ^ v5649)
  t140 = (v5653 * v5649)
  t141 = (v5664 >> 0x3c)
  t142 = (v5673 >> 0x20)
  t143 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
  t144 = (v5682 ^ v5660)
  t145 = (v5689 * v5649)
  t146 = (v5696 ^ v5504)
  t147 = (v5707 ^ v5700)
  t148 = (v5709 | v5642)
  t149 = concat(0x0, ((v5782 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5826)
  t151 = (v5961 - v5963)
  t152 = (v6008 - v5963)
  t153 = (v6033 + v6025)
  t154 = (v5270 | v5230)
  t155 = (v6203 - v6201)
  t156 = (v6194 | v5110)
  t157 = concat(extract<63:8>(v6130), ((v6227 == 0) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v6130), (((v6227 == 0) ? 0x1 : 0x0) | 0x1))
  t159 = concat(extract<63:8>(v6130), ((((v6227 == 0) ? 0x1 : 0x0) | 0x1) & 0xb7))
  t160 = zext<?>(v6303)
  t161 = (v6306 * v6205)
  t162 = (v6313 + v6201)
  t163 = (v6440 + v4906)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<31:0>(v2805)
  t249 = (v2954 & 0x1ffffff)
  t250 = extract<31:0>((0xbb8 + v2805))
  t251 = (v2965 & 0x1ffffff)
  t252 = extract<63:56>(v2805)
  t253 = extract<55:48>(v2805)
  t254 = extract<47:40>(v2805)
  t255 = extract<39:32>(v2805)
  t256 = extract<31:24>(v2805)
  t257 = extract<23:16>(v2805)
  t258 = extract<15:8>(v2805)
  t259 = extract<31:0>(v2991)
  t260 = (v2998 & 0x1ffffff)
  t261 = (v2968 - v2957)
  t262 = (extract<31:0>(v2991) + zext<?>(v3011))
  t263 = (v3017 & 0x1ffffff)
  t264 = (v3042 - v3001)
  t265 = (extract<15:0>(v3052) + zext<?>(v3061))
  t266 = zext<?>(v3075)
  t267 = extract<63:56>(v4122)
  t268 = extract<55:48>(v4122)
  t269 = extract<47:40>(v4122)
  t270 = extract<39:32>(v4122)
  t271 = extract<31:24>(v4122)
  t272 = extract<23:16>(v4122)
  t273 = extract<15:8>(v4122)
  t274 = extract<63:56>(v4152)
  t275 = extract<55:48>(v4152)
  t276 = extract<47:40>(v4152)
  t277 = extract<39:32>(v4152)
  t278 = extract<31:24>(v4152)
  t279 = extract<23:16>(v4152)
  t280 = extract<15:8>(v4152)
  t281 = extract<63:56>(v4165)
  t282 = extract<55:48>(v4165)
  t283 = extract<47:40>(v4165)
  t284 = extract<39:32>(v4165)
  t285 = extract<31:24>(v4165)
  t286 = extract<23:16>(v4165)
  t287 = extract<15:8>(v4165)
  t288 = extract<63:56>(v4906)
  t289 = extract<55:48>(v4906)
  t290 = extract<47:40>(v4906)
  t291 = extract<39:32>(v4906)
  t292 = extract<31:24>(v4906)
  t293 = extract<23:16>(v4906)
  t294 = extract<15:8>(v4906)
  t295 = extract<63:56>(v5110)
  t296 = extract<55:48>(v5110)
  t297 = extract<47:40>(v5110)
  t298 = extract<39:32>(v5110)
  t299 = extract<31:24>(v5110)
  t300 = extract<23:16>(v5110)
  t301 = extract<15:8>(v5110)
  t302 = extract<63:56>(v5230)
  t303 = extract<55:48>(v5230)
  t304 = extract<47:40>(v5230)
  t305 = extract<39:32>(v5230)
  t306 = extract<31:24>(v5230)
  t307 = extract<23:16>(v5230)
  t308 = extract<15:8>(v5230)
  t309 = (extract<31:0>(v5784) | 0x1)
  t310 = extract<63:56>(v6079)
  t311 = extract<55:48>(v6079)
  t312 = extract<47:40>(v6079)
  t313 = extract<39:32>(v6079)
  t314 = extract<31:24>(v6079)
  t315 = extract<23:16>(v6079)
  t316 = extract<15:8>(v6079)
  t317 = extract<63:56>(v6130)
  t318 = extract<55:48>(v6130)
  t319 = extract<47:40>(v6130)
  t320 = extract<39:32>(v6130)
  t321 = extract<31:24>(v6130)
  t322 = extract<23:16>(v6130)
  t323 = extract<15:8>(v6130)
  t324 = ((((v6227 == 0) ? 0x1 : 0x0) | 0x1) & 0xb7)
  t325 = zext<?>(v6302)
  t326 = extract<63:56>(v6317)
  t327 = extract<55:48>(v6317)
  t328 = extract<47:40>(v6317)
  t329 = extract<39:32>(v6317)
  t330 = extract<31:24>(v6317)
  t331 = extract<23:16>(v6317)
  t332 = extract<15:8>(v6317)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137a225: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e5d665: mov rbp, rsp
    rbp = v2783;

    // 0x140e5d66f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e5d677: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140e5d6a4: mov rcx, r8
    rcx = v2846;

    // 0x140e5d6ab: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140e5d6fb: mov rsi, rcx
    rsi = v2937;

    // 0x140e5d707: mov eax, edx
    rax = t1;

    // 0x140e5d709: and eax, ebx
    rax = t2;

    // 0x140e5d70b: lea r9d, [rdx + 0xbb8]
    r9 = t3;

    // 0x140e5d712: and r9d, ebx
    r9 = t4;

    // 0x140e5d715: mov rcx, rdx
    rcx = v2805;

    // 0x140e5d718: mov r10, rdx
    r10 = v2805;

    // 0x140e5d71f: shr rcx, 0x19
    rcx = t5;

    // 0x140e5d723: mov edx, ecx
    rdx = t6;

    // 0x140e5d725: and edx, ebx
    rdx = t7;

    // 0x140e5d72a: adc ecx, 0
    rcx = t8;

    // 0x140e5d72d: mov eax, ecx
    rax = t8;

    // 0x140e5d72f: shl rcx, 0x19
    rcx = t9;

    // 0x140e5d733: or r9, rcx
    r9 = t10;

    // 0x140e5d736: and eax, ebx
    rax = t11;

    // 0x140e5d738: mov rcx, r10
    rcx = v2978;

    // 0x140e5d73b: shr rcx, 0x32
    rcx = t12;

    // 0x140e5d741: adc cx, 0
    rcx = t13;

    // 0x140e5d745: movzx eax, cx
    rax = t14;

    // 0x140e5d748: shl rax, 0x32
    rax = t15;

    // 0x140e5d756: and r9, rcx
    r9 = t16;

    // 0x140e5d759: or r9, rax
    r9 = t17;

    // 0x140e5d75c: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x140e5d76e: mov r10, r15
    r10 = v3102;

    // 0x140e5d771: xor r10, rdx
    r10 = v3104;

    // 0x140e5d778: mov rcx, r10
    rcx = v3115;

    // 0x140e5d77f: mov rax, r10
    rax = v3115;

    // 0x140e5d796: mov r11, r15
    r11 = v3102;

    // 0x140e5d799: xor r11, r10
    r11 = v3151;

    // 0x140e5d7a0: mov rcx, r11
    rcx = v3162;

    // 0x140e5d7a7: mov rbx, r11
    rbx = v3162;

    // 0x140e5d7c9: mov r10, r15
    r10 = v3102;

    // 0x140e5d7cc: xor r10, rdx
    r10 = v3213;

    // 0x140e5d7d3: mov rcx, r10
    rcx = v3224;

    // 0x140e5d7da: mov r11, r10
    r11 = v3224;

    // 0x140e5d816: sub rax, r9
    rax = t18;

    // 0x140e5d81b: or r10, rcx
    r10 = v3255;

    // 0x140e5d82b: mov r11, r15
    r11 = v3102;

    // 0x140e5d82e: xor r11, r10
    r11 = v3326;

    // 0x140e5d835: mov rcx, r11
    rcx = v3337;

    // 0x140e5d83c: mov r14, r11
    r14 = v3337;

    // 0x140e5d86e: add r9, r8
    r9 = t19;

    // 0x140e5d871: imul rax, rcx
    rax = v3302;

    // 0x140e5d875: sub r9, r13
    r9 = v3416;

    // 0x140e5d878: add r9, rax
    r9 = t20;

    // 0x140e5d87b: add r13, rdi
    r13 = v2874;

    // 0x140e5d882: add r13, r9
    r13 = v3444;

    // 0x140e5d88e: mov rax, r15
    rax = v3102;

    // 0x140e5d894: mov r13, r15
    r13 = v3102;

    // 0x140e5d8a5: mov rsi, r8
    rsi = v3502;

    // 0x140e5d8b7: add rsi, r12
    rsi = v3526;

    // 0x140e5d8c1: mov rcx, r10
    rcx = v3538;

    // 0x140e5d8c8: add rcx, rsi
    rcx = v3530;

    // 0x140e5d8e8: add r11, r11
    r11 = v3577;

    // 0x140e5d8f5: add rcx, rdx
    rcx = v3592;

    // 0x140e5d8f8: mov r9, rcx
    r9 = v3594;

    // 0x140e5d8fb: sub rcx, r11
    rcx = v3594;

    // 0x140e5d90b: mov r11, rdi
    r11 = v3568;

    // 0x140e5d921: mov rax, r15
    rax = v3102;

    // 0x140e5d9b9: mov rcx, r15
    rcx = v3102;

    // 0x140e5da28: add r8, r11
    r8 = v3853;

    // 0x140e5da2b: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x140e5da3d: mov r10, rdi
    r10 = v4065;

    // 0x140e5da47: mov rcx, r10
    rcx = v4078;

    // 0x140e5da4e: mov r9, r10
    r9 = v4078;

    // 0x140e5da58: mov rcx, rax
    rcx = v4063;

    // 0x140e5da5b: mov rax, qword ptr [rax]
    rax = v2710;

    // 0x140e5da62: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x140e5da6d: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140e5da71: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x140e5da75: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x140e5da83: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x140e5da91: mov r11, qword ptr [rcx + 0x100]
    r11 = v2055;

    // 0x140e5da9f: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140e5dab7: mov r11, qword ptr [rbp - 0x18]
    r11 = v3456;

    // 0x140e5dad0: mov r10, rdi
    r10 = v4065;

    // 0x140e5dada: mov rcx, r10
    rcx = v4228;

    // 0x140e5dae1: mov r8, r10
    r8 = v4228;

    // 0x140e5db0c: mov r11, rdi
    r11 = v4065;

    // 0x140e5db16: mov rcx, r11
    rcx = v4296;

    // 0x140e5db1d: mov r9, r11
    r9 = v4296;

    // 0x140e5db3b: mov r11, rdi
    r11 = v4065;

    // 0x140e5db45: mov rcx, r11
    rcx = v4354;

    // 0x140e5db4c: mov rbx, r11
    rbx = v4354;

    // 0x140e5db93: mov rcx, rdi
    rcx = v4444;

    // 0x140e5db9a: mov r10, rdi
    r10 = v4444;

    // 0x140e5dbc5: mov r14, rcx
    r14 = v4505;

    // 0x140e5dbd6: mov r9, rax
    r9 = v4135;

    // 0x140e5dbd9: xor r9, r8
    r9 = t21;

    // 0x140e5dbdc: imul r9, r8
    r9 = t22;

    // 0x140e5dbe0: mov rcx, r9
    rcx = v4536;

    // 0x140e5dbe3: shr rcx, 0x3c
    rcx = t23;

    // 0x140e5dbe7: mov rdi, r9
    rdi = v4536;

    // 0x140e5dbea: shr rdi, 0x20
    rdi = t24;

    // 0x140e5dbee: shr rdi, cl
    rdi = t25;

    // 0x140e5dbfb: mov r11, rax
    r11 = v4135;

    // 0x140e5dbfe: xor r11, r10
    r11 = t26;

    // 0x140e5dc01: imul r11, r10
    r11 = t27;

    // 0x140e5dc05: mov rcx, r11
    rcx = v4576;

    // 0x140e5dc08: shr rcx, 0x3c
    rcx = t28;

    // 0x140e5dc0c: mov rbx, r11
    rbx = v4576;

    // 0x140e5dc0f: shr rbx, 0x20
    rbx = t29;

    // 0x140e5dc13: shr rbx, cl
    rbx = t30;

    // 0x140e5dc16: xor rdi, r9
    rdi = t31;

    // 0x140e5dc19: imul rdi, r8
    rdi = t32;

    // 0x140e5dc1d: xor rbx, r11
    rbx = t33;

    // 0x140e5dc20: imul rbx, r10
    rbx = t34;

    // 0x140e5dc24: xor rbx, rdi
    rbx = t35;

    // 0x140e5dc31: xor r8, rbx
    r8 = t36;

    // 0x140e5dc3e: mov r10, rax
    r10 = v4135;

    // 0x140e5dc41: xor r10, r9
    r10 = t37;

    // 0x140e5dc44: imul r10, r9
    r10 = t38;

    // 0x140e5dc48: mov rcx, r10
    rcx = v4654;

    // 0x140e5dc4b: shr rcx, 0x3c
    rcx = t39;

    // 0x140e5dc4f: mov r11, r10
    r11 = v4654;

    // 0x140e5dc52: shr r11, 0x20
    r11 = t40;

    // 0x140e5dc56: shr r11, cl
    r11 = t41;

    // 0x140e5dc59: xor r11, r10
    r11 = t42;

    // 0x140e5dc5c: imul r11, r9
    r11 = t43;

    // 0x140e5dc60: xor r11, rdi
    r11 = t44;

    // 0x140e5dc6d: xor r10, r11
    r10 = t45;

    // 0x140e5dc7a: mov r11, rax
    r11 = v4135;

    // 0x140e5dc7d: xor r11, r9
    r11 = t46;

    // 0x140e5dc80: imul r11, r9
    r11 = t47;

    // 0x140e5dc84: mov rcx, r11
    rcx = v4721;

    // 0x140e5dc87: shr rcx, 0x3c
    rcx = t48;

    // 0x140e5dc8b: mov rbx, r11
    rbx = v4721;

    // 0x140e5dc8e: shr rbx, 0x20
    rbx = t49;

    // 0x140e5dc92: shr rbx, cl
    rbx = t50;

    // 0x140e5dc95: or r10, r8
    r10 = t51;

    // 0x140e5dc98: xor rbx, r11
    rbx = t52;

    // 0x140e5dc9b: imul rbx, r9
    rbx = t53;

    // 0x140e5dc9f: xor rbx, rdi
    rbx = t54;

    // 0x140e5dcac: xor rcx, rbx
    rcx = t55;

    // 0x140e5dcb3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2807;

    // 0x140e5dcba: mov r8, qword ptr [rbp - 0x10]
    r8 = v2846;

    // 0x140e5dccf: sub r9, rsi
    r9 = v4812;

    // 0x140e5dcd6: or rcx, r10
    rcx = t56;

    // 0x140e5dcde: sete cl
    rcx = t57;

    // 0x140e5dce4: mov r10, rcx
    r10 = v4837;

    // 0x140e5dcf5: xor rax, r8
    rax = t58;

    // 0x140e5dcf8: imul rax, r8
    rax = t59;

    // 0x140e5dcfc: mov rcx, rax
    rcx = v4866;

    // 0x140e5dcff: shr rcx, 0x3c
    rcx = t60;

    // 0x140e5dd03: mov rbx, rax
    rbx = v4866;

    // 0x140e5dd06: shr rbx, 0x20
    rbx = t61;

    // 0x140e5dd0a: shr rbx, cl
    rbx = t62;

    // 0x140e5dd0d: xor rbx, rax
    rbx = t63;

    // 0x140e5dd10: imul rbx, r8
    rbx = t64;

    // 0x140e5dd14: xor rbx, rdi
    rbx = t65;

    // 0x140e5dd1b: add r9, rsi
    r9 = v4784;

    // 0x140e5dd1e: mov rax, rbx
    rax = v4906;

    // 0x140e5dd21: sub rax, r9
    rax = v4932;

    // 0x140e5dd2e: add r14, rax
    r14 = t66;

    // 0x140e5dd58: mov rbx, rcx
    rbx = v4987;

    // 0x140e5dd65: mov rdi, rdx
    rdi = v4137;

    // 0x140e5dd68: xor rdi, rax
    rdi = t67;

    // 0x140e5dd6b: imul rdi, rax
    rdi = t68;

    // 0x140e5dd6f: mov rcx, rdi
    rcx = v5002;

    // 0x140e5dd72: shr rcx, 0x3c
    rcx = t69;

    // 0x140e5dd76: mov rsi, rdi
    rsi = v5002;

    // 0x140e5dd79: shr rsi, 0x20
    rsi = t70;

    // 0x140e5dd7d: shr rsi, cl
    rsi = t71;

    // 0x140e5dd80: add r14, r9
    r14 = v4924;

    // 0x140e5dd83: xor rsi, rdi
    rsi = t72;

    // 0x140e5dd86: imul rsi, rax
    rsi = t73;

    // 0x140e5dd94: mov r8, rdx
    r8 = v4137;

    // 0x140e5dd97: xor r8, rdi
    r8 = t74;

    // 0x140e5dd9a: imul r8, rdi
    r8 = t75;

    // 0x140e5dd9e: mov rcx, r8
    rcx = v5061;

    // 0x140e5dda1: shr rcx, 0x3c
    rcx = t76;

    // 0x140e5dda5: mov rax, r8
    rax = v5061;

    // 0x140e5dda8: shr rax, 0x20
    rax = t77;

    // 0x140e5ddac: shr rax, cl
    rax = t78;

    // 0x140e5ddaf: xor rax, r8
    rax = t79;

    // 0x140e5ddb2: imul rax, rdi
    rax = t80;

    // 0x140e5ddb6: xor rsi, rax
    rsi = t81;

    // 0x140e5ddc3: xor rcx, rsi
    rcx = t82;

    // 0x140e5ddc6: mov r9, rcx
    r9 = v5110;

    // 0x140e5ddd7: mov r8, rdx
    r8 = v4137;

    // 0x140e5ddda: xor r8, rdi
    r8 = t83;

    // 0x140e5dddd: imul r8, rdi
    r8 = t84;

    // 0x140e5dde1: mov rcx, r8
    rcx = v5141;

    // 0x140e5dde4: shr rcx, 0x3c
    rcx = t85;

    // 0x140e5dde8: mov rsi, r8
    rsi = v5141;

    // 0x140e5ddeb: shr rsi, 0x20
    rsi = t86;

    // 0x140e5ddef: shr rsi, cl
    rsi = t87;

    // 0x140e5ddf2: xor rsi, r8
    rsi = t88;

    // 0x140e5ddf5: imul rsi, rdi
    rsi = t89;

    // 0x140e5ddf9: xor rsi, rax
    rsi = t90;

    // 0x140e5de06: mov r8, rdx
    r8 = v4137;

    // 0x140e5de09: xor r8, rdi
    r8 = t91;

    // 0x140e5de0c: imul r8, rdi
    r8 = t92;

    // 0x140e5de10: mov rcx, r8
    rcx = v5199;

    // 0x140e5de13: shr rcx, 0x3c
    rcx = t93;

    // 0x140e5de17: mov r11, r8
    r11 = v5199;

    // 0x140e5de1a: shr r11, 0x20
    r11 = t94;

    // 0x140e5de1e: shr r11, cl
    r11 = t95;

    // 0x140e5de2b: xor rcx, rsi
    rcx = t96;

    // 0x140e5de2e: mov r15, rcx
    r15 = v5230;

    // 0x140e5de35: xor r11, r8
    r11 = t97;

    // 0x140e5de38: imul r11, rdi
    r11 = t98;

    // 0x140e5de3c: xor r11, rax
    r11 = t99;

    // 0x140e5de49: xor r12, r11
    r12 = t100;

    // 0x140e5de58: mov rdi, rbx
    rdi = v4989;

    // 0x140e5de68: sub rbx, r14
    rbx = v5301;

    // 0x140e5de76: mov rcx, r15
    rcx = v5237;

    // 0x140e5de79: or rcx, r9
    rcx = t101;

    // 0x140e5de7e: or rcx, r12
    rcx = t102;

    // 0x140e5de81: sete sil
    rsi = t103;

    // 0x140e5de87: mov r10, rdi
    r10 = v5353;

    // 0x140e5de98: xor rdx, rsi
    rdx = t104;

    // 0x140e5de9b: imul rdx, rsi
    rdx = t105;

    // 0x140e5de9f: mov rcx, rdx
    rcx = v5382;

    // 0x140e5dea2: shr rcx, 0x3c
    rcx = t106;

    // 0x140e5dea6: mov rdi, rdx
    rdi = v5382;

    // 0x140e5dea9: shr rdi, 0x20
    rdi = t107;

    // 0x140e5dead: shr rdi, cl
    rdi = t108;

    // 0x140e5deb0: xor rdi, rdx
    rdi = t109;

    // 0x140e5deb3: imul rdi, rsi
    rdi = t110;

    // 0x140e5deb7: xor rdi, rax
    rdi = t111;

    // 0x140e5deba: sub rdi, r14
    rdi = v5422;

    // 0x140e5debd: sub rdi, rbx
    rdi = v5429;

    // 0x140e5deca: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x140e5dece: mov r11, r9
    r11 = v5447;

    // 0x140e5ded1: xor r11, rdx
    r11 = t112;

    // 0x140e5ded4: imul r11, rdx
    r11 = t113;

    // 0x140e5ded8: mov rcx, r11
    rcx = v5458;

    // 0x140e5dedb: shr rcx, 0x3c
    rcx = t114;

    // 0x140e5dedf: mov rax, r11
    rax = v5458;

    // 0x140e5dee2: shr rax, 0x20
    rax = t115;

    // 0x140e5dee6: shr rax, cl
    rax = t116;

    // 0x140e5def3: add r8, rdi
    r8 = t117;

    // 0x140e5def6: xor rax, r11
    rax = t118;

    // 0x140e5def9: imul rax, rdx
    rax = t119;

    // 0x140e5df07: mov r11, r9
    r11 = v5447;

    // 0x140e5df0a: xor r11, rdi
    r11 = t120;

    // 0x140e5df0d: imul r11, rdi
    r11 = t121;

    // 0x140e5df11: mov rcx, r11
    rcx = v5519;

    // 0x140e5df14: shr rcx, 0x3c
    rcx = t122;

    // 0x140e5df18: mov rdx, r11
    rdx = v5519;

    // 0x140e5df1b: shr rdx, 0x20
    rdx = t123;

    // 0x140e5df1f: shr rdx, cl
    rdx = t124;

    // 0x140e5df22: xor rdx, r11
    rdx = t125;

    // 0x140e5df25: imul rdx, rdi
    rdx = t126;

    // 0x140e5df29: xor rdx, rax
    rdx = t127;

    // 0x140e5df36: mov r11, r9
    r11 = v5447;

    // 0x140e5df39: xor r11, rdi
    r11 = t128;

    // 0x140e5df3c: imul r11, rdi
    r11 = t129;

    // 0x140e5df40: mov rcx, r11
    rcx = v5577;

    // 0x140e5df43: shr rcx, 0x3c
    rcx = t130;

    // 0x140e5df47: mov r15, r11
    r15 = v5577;

    // 0x140e5df4a: shr r15, 0x20
    r15 = t131;

    // 0x140e5df4e: shr r15, cl
    r15 = t132;

    // 0x140e5df5b: xor rcx, rdx
    rcx = t133;

    // 0x140e5df5e: xor r15, r11
    r15 = t134;

    // 0x140e5df61: imul r15, rdi
    r15 = t135;

    // 0x140e5df65: xor r15, rax
    r15 = t136;

    // 0x140e5df72: xor rdx, r15
    rdx = t137;

    // 0x140e5df75: or rdx, rcx
    rdx = t138;

    // 0x140e5df82: mov r11, r9
    r11 = v5447;

    // 0x140e5df85: xor r11, rdi
    r11 = t139;

    // 0x140e5df88: imul r11, rdi
    r11 = t140;

    // 0x140e5df8c: mov rcx, r11
    rcx = v5660;

    // 0x140e5df8f: shr rcx, 0x3c
    rcx = t141;

    // 0x140e5df93: mov r15, r11
    r15 = v5660;

    // 0x140e5df96: shr r15, 0x20
    r15 = t142;

    // 0x140e5df9a: shr r15, cl
    r15 = t143;

    // 0x140e5df9d: xor r15, r11
    r15 = t144;

    // 0x140e5dfa0: imul r15, rdi
    r15 = t145;

    // 0x140e5dfa4: xor r15, rax
    r15 = t146;

    // 0x140e5dfb1: xor rcx, r15
    rcx = t147;

    // 0x140e5dfb8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2937;

    // 0x140e5dfbe: mov r10, r13
    r10 = v4788;

    // 0x140e5dfc8: add r13, r14
    r13 = v5031;

    // 0x140e5dfd5: sub rax, r13
    rax = v5743;

    // 0x140e5dfe7: or rcx, rdx
    rcx = t148;

    // 0x140e5dfea: sete r9b
    r9 = t149;

    // 0x140e5dff8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3102;

    // 0x140e5dffc: xor rdx, r15
    rdx = v5786;

    // 0x140e5e003: mov rcx, rdx
    rcx = v5797;

    // 0x140e5e00a: mov rdi, rdx
    rdi = v5797;

    // 0x140e5e014: or r9d, dword ptr [rbp - 0xb8]
    r9 = t150;

    // 0x140e5e02c: mov rcx, rdi
    rcx = v5852;

    // 0x140e5e02f: sub rcx, r14
    rcx = v5859;

    // 0x140e5e032: sub rcx, rbx
    rcx = v5861;

    // 0x140e5e035: sub rcx, r8
    rcx = v5869;

    // 0x140e5e038: sub rcx, rax
    rcx = v5877;

    // 0x140e5e048: add r13, qword ptr [rbp - 0x38]
    r13 = v4109;

    // 0x140e5e04c: add r13, rax
    r13 = v5903;

    // 0x140e5e060: add r11, rdx
    r11 = v5921;

    // 0x140e5e063: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5311;

    // 0x140e5e067: or rcx, qword ptr [rbp - 0x58]
    rcx = v5353;

    // 0x140e5e06f: mov r13, qword ptr [rbp - 0x90]
    r13 = v4122;

    // 0x140e5e076: mov r8, qword ptr [rbp - 0x88]
    r8 = v4152;

    // 0x140e5e07d: sub r13, r8
    r13 = t151;

    // 0x140e5e080: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4794;

    // 0x140e5e084: or rsi, qword ptr [rbp - 0x28]
    rsi = v4837;

    // 0x140e5e08c: or rsi, rcx
    rsi = v5943;

    // 0x140e5e08f: mov rax, rsi
    rax = v5993;

    // 0x140e5e0a3: sub rdx, r8
    rdx = t152;

    // 0x140e5e0a6: mov r10, r8
    r10 = v5963;

    // 0x140e5e0a9: sub rdx, rax
    rdx = v6015;

    // 0x140e5e0b6: add r8, rdx
    r8 = t153;

    // 0x140e5e0b9: lea rdx, [rax + r10]
    rdx = v6023;

    // 0x140e5e0bd: sub r13, rax
    r13 = v5965;

    // 0x140e5e0c0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5753;

    // 0x140e5e0c8: add rdx, r8
    rdx = v6043;

    // 0x140e5e0cb: sub r13, r8
    r13 = v6045;

    // 0x140e5e0d2: add r13, rdx
    r13 = v6059;

    // 0x140e5e0e5: or rdx, r9
    rdx = v6100;

    // 0x140e5e0f2: imul r8, rdx
    r8 = v6114;

    // 0x140e5e103: imul rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x140e5e112: imul r8, rdx
    r8 = v6134;

    // 0x140e5e123: imul r10, qword ptr [rbp - 0xc8]
    r10 = v2861;

    // 0x140e5e12b: mov r8, rbx
    r8 = v6053;

    // 0x140e5e12e: or r8, r9
    r8 = v5834;

    // 0x140e5e131: or rsi, r8
    rsi = v6156;

    // 0x140e5e134: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3102;

    // 0x140e5e138: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3853;

    // 0x140e5e146: add rdx, r15
    rdx = v6172;

    // 0x140e5e149: or r12, qword ptr [rbp - 0x68]
    r12 = t154;

    // 0x140e5e14d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4178;

    // 0x140e5e154: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4165;

    // 0x140e5e15b: sub r15, rsi
    r15 = t155;

    // 0x140e5e164: or r12, qword ptr [rbp - 0x70]
    r12 = t156;

    // 0x140e5e168: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140e5e18d: setne al
    rax = t157;

    // 0x140e5e190: or al, cl
    rax = t158;

    // 0x140e5e192: and al, r14b
    rax = t159;

    // 0x140e5e195: movzx eax, al
    rax = t160;

    // 0x140e5e198: or rax, r8
    rax = v6304;

    // 0x140e5e19b: imul rax, r15
    rax = t161;

    // 0x140e5e19f: add rax, rsi
    rax = t162;

    // 0x140e5e1b8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4109;

    // 0x140e5e1bc: mov rdx, r8
    rdx = v6345;

    // 0x140e5e1d2: mov rcx, rbx
    rcx = v6053;

    // 0x140e5e1d9: sub rdx, rsi
    rdx = v6367;

    // 0x140e5e1e9: add rsi, rax
    rsi = v6338;

    // 0x140e5e1fd: add rax, rdi
    rax = v6409;

    // 0x140e5e212: add rax, qword ptr [rbp - 0x78]
    rax = t163;

    // 0x140e5e21b: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4139;

    // 0x140e5e222: mov rsi, r8
    rsi = v6345;

    // 0x140e5e235: add rdx, rax
    rdx = v6468;

    // 0x140e5e24a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4505;

    // 0x140e5e26a: add rdx, rsi
    rdx = v6509;

    // 0x140e5e272: sub rsi, rdx
    rsi = v6505;

    // 0x140e5e27f: add rdi, rsi
    rdi = v6531;

    // 0x140e5e287: sub rsi, rdi
    rsi = v6523;

    // 0x140e5e294: add r8, rsi
    r8 = v6553;

    // 0x140e5e29b: sub rsi, r8
    rsi = v6545;

    // 0x140e5e2a8: add r10, rsi
    r10 = v6575;

    // 0x140e5e2af: add rax, rbx
    rax = v6454;

    // 0x140e5e2b2: add rax, rdx
    rax = v6589;

    // 0x140e5e2b5: add rax, rdi
    rax = v6597;

    // 0x140e5e2b8: add rax, r8
    rax = v6605;

    // 0x140e5e2bb: add rax, r10
    rax = v6613;

    // 0x140e5e2d5: pop rbp
    rbp = v2057;

    // 0x14042183e: mov rsp, r12
    rsp = v6229;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6079;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6130;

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
    rax = v6186;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6317;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042184e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x140413a30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137a236: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137a244: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14137a259: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e5d664: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e5d699: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf3ed9c7b0226fa6c;

    // 0x140e5d69c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0xf8;
    *(uint8_t*)0x7fff001fee05 = 0xec;
    *(uint8_t*)0x7fff001fee04 = 0x7b;
    *(uint8_t*)0x7fff001fee03 = 0xbe;
    *(uint8_t*)0x7fff001fee02 = 0x7;
    *(uint8_t*)0x7fff001fee01 = 0x6e;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x140e5d6a7: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x140e5d6b3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2861;

    // 0x140e5d6e2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x57bb36bc7fdcc44d;

    // 0x140e5d6e5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140e5d6f5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x57bb36bc7fdcc44e;

    // 0x140e5d6fe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x140e5d707: mov eax, edx
    *(bytes<0>*)<sym> = t248;

    // 0x140e5d709: and eax, ebx
    *(bytes<0>*)<sym> = t249;

    // 0x140e5d70b: lea r9d, [rdx + 0xbb8]
    *(bytes<0>*)<sym> = t250;

    // 0x140e5d712: and r9d, ebx
    *(bytes<0>*)<sym> = t251;

    // 0x140e5d71b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t252;
    *(uint8_t*)0x7fff001fede6 = t253;
    *(uint8_t*)0x7fff001fede5 = t254;
    *(uint8_t*)0x7fff001fede4 = t255;
    *(uint8_t*)0x7fff001fede3 = t256;
    *(uint8_t*)0x7fff001fede2 = t257;
    *(uint8_t*)0x7fff001fede1 = t258;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140e5d723: mov edx, ecx
    *(bytes<0>*)<sym> = t259;

    // 0x140e5d725: and edx, ebx
    *(bytes<0>*)<sym> = t260;

    // 0x140e5d727: cmp r9d, eax
    *(bytes<0>*)<sym> = t261;

    // 0x140e5d72a: adc ecx, 0
    *(bytes<0>*)<sym> = t262;

    // 0x140e5d736: and eax, ebx
    *(bytes<0>*)<sym> = t263;

    // 0x140e5d73f: cmp eax, edx
    *(bytes<0>*)<sym> = t264;

    // 0x140e5d745: movzx eax, cx
    *(bytes<0>*)<sym> = t265;
    *(bytes<0>*)<sym> = t266;

    // 0x140e5d7fb: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x8;
    *(uint8_t*)0x7fff001fed76 = 0x2d;
    *(uint8_t*)0x7fff001fed75 = 0xa2;
    *(uint8_t*)0x7fff001fed74 = 0xc;
    *(uint8_t*)0x7fff001fed73 = 0x29;
    *(uint8_t*)0x7fff001fed72 = 0xd1;
    *(uint8_t*)0x7fff001fed71 = 0x21;
    *(uint64_t*)0x7fff001fed70 = v3202;

    // 0x140e5d85a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d867: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3398;

    // 0x140e5d885: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3456;

    // 0x140e5d8ac: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x140e5d93b: cmp r12, rsi
    *(bytes<0>*)<sym> = v3526;

    // 0x140e5d95d: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3568;

    // 0x140e5d981: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d994: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d9bc: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3102;

    // 0x140e5d9c6: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d9e7: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5d9f5: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5da19: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xe5;
    *(uint8_t*)0x7fff001fed8e = 0xed;
    *(uint8_t*)0x7fff001fed8d = 0x4c;
    *(uint8_t*)0x7fff001fed8c = 0xf;
    *(uint8_t*)0x7fff001fed8b = 0x95;
    *(uint8_t*)0x7fff001fed8a = 0x73;
    *(uint8_t*)0x7fff001fed89 = 0x40;
    *(uint64_t*)0x7fff001fed88 = v3853;

    // 0x140e5da5e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x11;
    *(uint8_t*)0x7fff001fedfe = 0xed;
    *(uint8_t*)0x7fff001fedfd = 0xce;
    *(uint8_t*)0x7fff001fedfc = 0x89;
    *(uint8_t*)0x7fff001fedfb = 0x1a;
    *(uint8_t*)0x7fff001fedfa = 0x51;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v4109;

    // 0x140e5da66: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t267;
    *(uint8_t*)0x7fff001feda6 = t268;
    *(uint8_t*)0x7fff001feda5 = t269;
    *(uint8_t*)0x7fff001feda4 = t270;
    *(uint8_t*)0x7fff001feda3 = t271;
    *(uint8_t*)0x7fff001feda2 = t272;
    *(uint8_t*)0x7fff001feda1 = t273;
    *(uint64_t*)0x7fff001feda0 = v4122;

    // 0x140e5da7c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4139;

    // 0x140e5da8a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t274;
    *(uint8_t*)0x7fff001fedae = t275;
    *(uint8_t*)0x7fff001fedad = t276;
    *(uint8_t*)0x7fff001fedac = t277;
    *(uint8_t*)0x7fff001fedab = t278;
    *(uint8_t*)0x7fff001fedaa = t279;
    *(uint8_t*)0x7fff001feda9 = t280;
    *(uint64_t*)0x7fff001feda8 = v4152;

    // 0x140e5da98: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t281;
    *(uint8_t*)0x7fff001fed96 = t282;
    *(uint8_t*)0x7fff001fed95 = t283;
    *(uint8_t*)0x7fff001fed94 = t284;
    *(uint8_t*)0x7fff001fed93 = t285;
    *(uint8_t*)0x7fff001fed92 = t286;
    *(uint8_t*)0x7fff001fed91 = t287;
    *(uint64_t*)0x7fff001fed90 = v4165;

    // 0x140e5daa6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x69;
    *(uint8_t*)0x7fff001fed9e = 0x22;
    *(uint8_t*)0x7fff001fed9d = 0x9;
    *(uint8_t*)0x7fff001fed9c = 0x38;
    *(uint8_t*)0x7fff001fed9b = 0x72;
    *(uint8_t*)0x7fff001fed9a = 0xef;
    *(uint8_t*)0x7fff001fed99 = 0x43;
    *(uint64_t*)0x7fff001fed98 = v4178;

    // 0x140e5dabb: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v4055;

    // 0x140e5dbb8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90dfc4bbf0e9f84a;

    // 0x140e5dbc8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4505;

    // 0x140e5dcc1: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4794;

    // 0x140e5dce7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4837;

    // 0x140e5dd17: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t288;
    *(uint8_t*)0x7fff001fedbe = t289;
    *(uint8_t*)0x7fff001fedbd = t290;
    *(uint8_t*)0x7fff001fedbc = t291;
    *(uint8_t*)0x7fff001fedbb = t292;
    *(uint8_t*)0x7fff001fedba = t293;
    *(uint8_t*)0x7fff001fedb9 = t294;
    *(uint64_t*)0x7fff001fedb8 = v4906;

    // 0x140e5dd3f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbb5762cb7dbf2313;

    // 0x140e5dd42: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140e5dd52: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbb5762cb7dbf2314;

    // 0x140e5ddc9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t295;
    *(uint8_t*)0x7fff001fedc6 = t296;
    *(uint8_t*)0x7fff001fedc5 = t297;
    *(uint8_t*)0x7fff001fedc4 = t298;
    *(uint8_t*)0x7fff001fedc3 = t299;
    *(uint8_t*)0x7fff001fedc2 = t300;
    *(uint8_t*)0x7fff001fedc1 = t301;
    *(uint64_t*)0x7fff001fedc0 = v5110;

    // 0x140e5de31: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t302;
    *(uint8_t*)0x7fff001fedce = t303;
    *(uint8_t*)0x7fff001fedcd = t304;
    *(uint8_t*)0x7fff001fedcc = t305;
    *(uint8_t*)0x7fff001fedcb = t306;
    *(uint8_t*)0x7fff001fedca = t307;
    *(uint8_t*)0x7fff001fedc9 = t308;
    *(uint64_t*)0x7fff001fedc8 = v5230;

    // 0x140e5de52: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xb6;

    // 0x140e5de6e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5311;

    // 0x140e5de8a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5353;

    // 0x140e5dfdc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5753;

    // 0x140e5e014: or r9d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t309;

    // 0x140e5e06b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5943;

    // 0x140e5e088: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5975;

    // 0x140e5e16c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xad;
    *(uint8_t*)0x7fff001fee46 = 0xbf;
    *(uint8_t*)0x7fff001fee45 = 0xe1;
    *(uint8_t*)0x7fff001fee44 = 0xa0;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x3b;
    *(uint64_t*)0x7fff001fee40 = v5933;

    // 0x140e5e170: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
    *(uint64_t*)0x7fff001fee48 = v6079;

    // 0x140e5e175: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
    *(uint64_t*)0x7fff001feec8 = v6130;

    // 0x140e5e17d: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6150;

    // 0x140e5e185: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xe5;
    *(uint8_t*)0x7fff001fef36 = 0xed;
    *(uint8_t*)0x7fff001fef35 = 0x4c;
    *(uint8_t*)0x7fff001fef34 = 0xf;
    *(uint8_t*)0x7fff001fef33 = 0x95;
    *(uint8_t*)0x7fff001fef32 = 0x73;
    *(uint8_t*)0x7fff001fef31 = 0x40;
    *(uint64_t*)0x7fff001fef30 = v6186;

    // 0x140e5e195: movzx eax, al
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x140e5e1a2: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
    *(uint64_t*)0x7fff001fef40 = v6317;

    // 0x140e5e200: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x28;
    *(uint8_t*)0x7fff001fefde = 0xe1;
    *(uint8_t*)0x7fff001fefdd = 0xa6;
    *(uint8_t*)0x7fff001fefdc = 0x8a;
    *(uint8_t*)0x7fff001fefdb = 0x32;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0x82;
    *(uint64_t*)0x7fff001fefd8 = v6421;

    // 0x140e5e238: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0x10;
    *(uint64_t*)0x7fff001fefe0 = v6476;

    // 0x140421841: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x140421846;

    // 0x14042184e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x140421852;

    // 0xe5ed4c0f95735946: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = 0x56;
```
