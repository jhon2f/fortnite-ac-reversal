# Devirtualized pseudocode — chain adll_182220f8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182220f8a` |
| seed | `0xf1fcbec037508994` |
| insns_emulated | `1048` |
| expected_insns | `957` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 937 |
| raw mem_writes | 1113 |
| stmts after lifting | 2050 |
| constant-only writes before fold | 1251 |
| constant-only writes after fold  | 1251 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 568 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x51184aebbb2f757a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = (v3536 - v3538)
    t3 = (v2822 - v4138)
    t4 = (v4140 - v4154)
    t5 = (v4169 + v4161)
    t6 = (v4154 + v4220)
    t7 = concat(extract<63:8>(v4220), 0x1)
    t8 = (v4752 ^ v4748)
    t9 = (v4754 * v4748)
   t10 = (v4765 >> 0x3c)
   t11 = (v4774 >> 0x20)
   t12 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t13 = (v4783 ^ v4761)
   t14 = (v4790 * v4748)
   t15 = (v4803 ^ v4801)
   t16 = (v4805 * v4801)
   t17 = (v4816 >> 0x3c)
   t18 = (v4825 >> 0x20)
   t19 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t20 = (v4834 ^ v4812)
   t21 = (v4841 * v4801)
   t22 = (v4848 ^ v4797)
   t23 = (v4861 ^ v4859)
   t24 = (v4863 * v4859)
   t25 = (v4874 >> 0x3c)
   t26 = (v4883 >> 0x20)
   t27 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t28 = (v4899 ^ v4852)
   t29 = (v4892 ^ v4870)
   t30 = (v4908 * v4859)
   t31 = (v4915 ^ v4797)
   t32 = (v4926 ^ v4919)
   t33 = (v4928 | v4901)
   t34 = concat(extract<63:8>(v4919), ((v4998 == 1) ? 0x1 : 0x0))
   t35 = (v5015 ^ v5013)
   t36 = (v5017 * v5013)
   t37 = (v5028 >> 0x3c)
   t38 = (v5037 >> 0x20)
   t39 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
   t40 = (v5046 ^ v5024)
   t41 = (v5053 * v5013)
   t42 = (v5060 ^ v4797)
   t43 = (v5078 ^ v5071)
   t44 = concat(0x0, ((v5085 == 1) ? 0x1 : 0x0))
   t45 = (v5126 ^ v5124)
   t46 = (v5128 * v5124)
   t47 = (v5139 >> 0x3c)
   t48 = (v5148 >> 0x20)
   t49 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
   t50 = (v5157 ^ v5135)
   t51 = (v5164 * v5124)
   t52 = (v5171 ^ v4797)
   t53 = (v5198 + v5190)
   t54 = (v5214 ^ v5212)
   t55 = (v5216 * v5212)
   t56 = (v5227 >> 0x3c)
   t57 = (v5236 >> 0x20)
   t58 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
   t59 = (v5245 ^ v5223)
   t60 = (v5260 * v5212)
   t61 = (v5273 ^ v5271)
   t62 = (v5275 * v5271)
   t63 = (v5286 >> 0x3c)
   t64 = (v5295 >> 0x20)
   t65 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t66 = (v5304 ^ v5282)
   t67 = (v5311 * v5271)
   t68 = (v5318 ^ v5267)
   t69 = (v5329 ^ v5322)
   t70 = (v5340 ^ v5338)
   t71 = (v5342 * v5338)
   t72 = (v5353 >> 0x3c)
   t73 = (v5362 >> 0x20)
   t74 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
   t75 = (v5371 ^ v5349)
   t76 = (v5378 * v5338)
   t77 = (v5385 ^ v5267)
   t78 = (v5396 ^ v5389)
   t79 = (v5398 | v5331)
   t80 = concat(extract<63:8>(v5331), ((v5459 == 1) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5331), 0x0)
   t82 = (v5472 ^ v5470)
   t83 = (v5474 * v5470)
   t84 = (v5485 >> 0x3c)
   t85 = (v5494 >> 0x20)
   t86 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
   t87 = (v5503 ^ v5481)
   t88 = (v5510 * v5470)
   t89 = (v5517 ^ v5267)
   t90 = concat(0x0, ((v5543 == 1) ? 0x1 : 0x0))
   t91 = (v5551 ^ v5549)
   t92 = (v5553 * v5549)
   t93 = (v5564 >> 0x3c)
   t94 = (v5573 >> 0x20)
   t95 = (v5575 >> (zext<64>(extract<7:0>(v5566)) & 0x3f))
   t96 = (v5582 ^ v5560)
   t97 = (v5611 * v5549)
   t98 = (v5618 ^ v5267)
   t99 = (v5700 + v5650)
  t100 = (v6186 - v6184)
  t101 = (v6188 - v6177)
  t102 = (v6204 + v6196)
  t103 = concat(extract<63:8>(v6196), 0x1)
  t104 = concat(extract<63:8>(v6196), 0xa1)
  t105 = (v6268 + v6262)
  t106 = (v6306 - v6308)
  t107 = (v6318 | v4993)
  t108 = concat(0x0, ((v6325 == 0) ? 0x1 : 0x0))
  t109 = concat(0x0, (((v6325 == 0) ? 0x1 : 0x0) | 0x1))
  t110 = zext<?>(v6406)
  t111 = zext<?>(v6409)
  t112 = (v6440 - v6184)
  t113 = (v6575 - v6568)
  t114 = (v6585 + v6577)
  t115 = (v6595 + v6599)
  t116 = (v6888 - v6890)
  t117 = (v6892 + v6900)
  t118 = (v6962 + v6900)
  t119 = (v7113 - v7115)
  t120 = (v7135 - v7133)
  t121 = (v7159 - v7115)
  t122 = (v7390 - v7388)
  t123 = (v7400 + v7392)
  t124 = (v7388 + v2792)
  t125 = (v7532 + v7524)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2049)
  t141 = extract<55:48>(v2049)
  t142 = extract<47:40>(v2049)
  t143 = extract<39:32>(v2049)
  t144 = extract<31:24>(v2049)
  t145 = extract<23:16>(v2049)
  t146 = extract<15:8>(v2049)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2058)
  t176 = extract<55:48>(v2058)
  t177 = extract<47:40>(v2058)
  t178 = extract<39:32>(v2058)
  t179 = extract<31:24>(v2058)
  t180 = extract<23:16>(v2058)
  t181 = extract<15:8>(v2058)
  t182 = extract<63:56>(v2057)
  t183 = extract<55:48>(v2057)
  t184 = extract<47:40>(v2057)
  t185 = extract<39:32>(v2057)
  t186 = extract<31:24>(v2057)
  t187 = extract<23:16>(v2057)
  t188 = extract<15:8>(v2057)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2805)
  t204 = extract<55:48>(v2805)
  t205 = extract<47:40>(v2805)
  t206 = extract<39:32>(v2805)
  t207 = extract<31:24>(v2805)
  t208 = extract<23:16>(v2805)
  t209 = extract<15:8>(v2805)
  t210 = extract<63:56>(v2818)
  t211 = extract<55:48>(v2818)
  t212 = extract<47:40>(v2818)
  t213 = extract<39:32>(v2818)
  t214 = extract<31:24>(v2818)
  t215 = extract<23:16>(v2818)
  t216 = extract<15:8>(v2818)
  t217 = extract<63:56>(v3002)
  t218 = extract<55:48>(v3002)
  t219 = extract<47:40>(v3002)
  t220 = extract<39:32>(v3002)
  t221 = extract<31:24>(v3002)
  t222 = extract<23:16>(v3002)
  t223 = extract<15:8>(v3002)
  t224 = extract<63:56>(v3015)
  t225 = extract<55:48>(v3015)
  t226 = extract<47:40>(v3015)
  t227 = extract<39:32>(v3015)
  t228 = extract<31:24>(v3015)
  t229 = extract<23:16>(v3015)
  t230 = extract<15:8>(v3015)
  t231 = extract<63:56>(v3028)
  t232 = extract<55:48>(v3028)
  t233 = extract<47:40>(v3028)
  t234 = extract<39:32>(v3028)
  t235 = extract<31:24>(v3028)
  t236 = extract<23:16>(v3028)
  t237 = extract<15:8>(v3028)
  t238 = extract<63:56>(v3041)
  t239 = extract<55:48>(v3041)
  t240 = extract<47:40>(v3041)
  t241 = extract<39:32>(v3041)
  t242 = extract<31:24>(v3041)
  t243 = extract<23:16>(v3041)
  t244 = extract<15:8>(v3041)
  t245 = extract<63:56>(v3054)
  t246 = extract<55:48>(v3054)
  t247 = extract<47:40>(v3054)
  t248 = extract<39:32>(v3054)
  t249 = extract<31:24>(v3054)
  t250 = extract<23:16>(v3054)
  t251 = extract<15:8>(v3054)
  t252 = extract<63:56>(v3067)
  t253 = extract<55:48>(v3067)
  t254 = extract<47:40>(v3067)
  t255 = extract<39:32>(v3067)
  t256 = extract<31:24>(v3067)
  t257 = extract<23:16>(v3067)
  t258 = extract<15:8>(v3067)
  t259 = extract<63:56>(v3093)
  t260 = extract<55:48>(v3093)
  t261 = extract<47:40>(v3093)
  t262 = extract<39:32>(v3093)
  t263 = extract<31:24>(v3093)
  t264 = extract<23:16>(v3093)
  t265 = extract<15:8>(v3093)
  t266 = extract<63:56>(v3106)
  t267 = extract<55:48>(v3106)
  t268 = extract<47:40>(v3106)
  t269 = extract<39:32>(v3106)
  t270 = extract<31:24>(v3106)
  t271 = extract<23:16>(v3106)
  t272 = extract<15:8>(v3106)
  t273 = extract<63:56>(v4272)
  t274 = extract<55:48>(v4272)
  t275 = extract<47:40>(v4272)
  t276 = extract<39:32>(v4272)
  t277 = extract<31:24>(v4272)
  t278 = extract<23:16>(v4272)
  t279 = extract<15:8>(v4272)
  t280 = extract<63:56>(v4993)
  t281 = extract<55:48>(v4993)
  t282 = extract<47:40>(v4993)
  t283 = extract<39:32>(v4993)
  t284 = extract<31:24>(v4993)
  t285 = extract<23:16>(v4993)
  t286 = extract<15:8>(v4993)
  t287 = extract<63:56>(v5080)
  t288 = extract<55:48>(v5080)
  t289 = extract<47:40>(v5080)
  t290 = extract<39:32>(v5080)
  t291 = extract<31:24>(v5080)
  t292 = extract<23:16>(v5080)
  t293 = extract<15:8>(v5080)
  t294 = (v5521 - v5528)
  t295 = extract<63:56>(v5622)
  t296 = extract<55:48>(v5622)
  t297 = extract<47:40>(v5622)
  t298 = extract<39:32>(v5622)
  t299 = extract<31:24>(v5622)
  t300 = extract<23:16>(v5622)
  t301 = extract<15:8>(v5622)
  t302 = extract<63:56>(v6276)
  t303 = extract<55:48>(v6276)
  t304 = extract<47:40>(v6276)
  t305 = extract<39:32>(v6276)
  t306 = extract<31:24>(v6276)
  t307 = extract<23:16>(v6276)
  t308 = extract<15:8>(v6276)
  t309 = (((v6325 == 0) ? 0x1 : 0x0) | 0x1)
  t310 = zext<?>(v6405)
  t311 = (v6406 & 0xa1)
  t312 = extract<63:56>(v6607)
  t313 = extract<55:48>(v6607)
  t314 = extract<47:40>(v6607)
  t315 = extract<39:32>(v6607)
  t316 = extract<31:24>(v6607)
  t317 = extract<23:16>(v6607)
  t318 = extract<15:8>(v6607)
  t319 = extract<63:56>(v7542)
  t320 = extract<55:48>(v7542)
  t321 = extract<47:40>(v7542)
  t322 = extract<39:32>(v7542)
  t323 = extract<31:24>(v7542)
  t324 = extract<23:16>(v7542)
  t325 = extract<15:8>(v7542)
  t326 = extract<63:56>(v7711)
  t327 = extract<55:48>(v7711)
  t328 = extract<47:40>(v7711)
  t329 = extract<39:32>(v7711)
  t330 = extract<31:24>(v7711)
  t331 = extract<23:16>(v7711)
  t332 = extract<15:8>(v7711)
  t333 = extract<63:56>(v7701)
  t334 = extract<55:48>(v7701)
  t335 = extract<47:40>(v7701)
  t336 = extract<39:32>(v7701)
  t337 = extract<31:24>(v7701)
  t338 = extract<23:16>(v7701)
  t339 = extract<15:8>(v7701)
  t340 = extract<63:56>(v7667)
  t341 = extract<55:48>(v7667)
  t342 = extract<47:40>(v7667)
  t343 = extract<39:32>(v7667)
  t344 = extract<31:24>(v7667)
  t345 = extract<23:16>(v7667)
  t346 = extract<15:8>(v7667)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822dd75c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182266eeb: mov rbp, rsp
    rbp = v2770;

    // 0x182266ef5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182266efd: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x182266f06: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x182266f0b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x182266f1a: mov rdx, rcx
    rdx = v2822;

    // 0x182266f1d: sub rdx, rdi
    rdx = t1;

    // 0x182266f48: mov r8, rsi
    r8 = v2876;

    // 0x182266fa2: or r10, r8
    r10 = v2878;

    // 0x182266fb5: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182266fc1: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182266fcd: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182266fd6: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182266fe2: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x182266ff1: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x182266ffd: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x18226700c: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x18226701b: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x18226702a: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x182267036: mov r11, qword ptr [r12 + 0x190]
    r11 = v2652;

    // 0x18226704c: mov r8, rax
    r8 = v3134;

    // 0x182267059: mov rdi, rax
    rdi = v3134;

    // 0x18226706a: or rdi, r14
    rdi = v3149;

    // 0x18226706d: mov rdx, rcx
    rdx = v2822;

    // 0x182267073: mov r8, rdx
    r8 = v3197;

    // 0x182267085: mov rbx, rax
    rbx = v3134;

    // 0x1822670a1: mov r12, rbx
    r12 = v3246;

    // 0x1822670a8: or r14, r12
    r14 = v3213;

    // 0x1822670d6: add rax, r12
    rax = v3328;

    // 0x1822670d9: add rdi, r8
    rdi = v3188;

    // 0x1822670dc: sub rax, r8
    rax = v3343;

    // 0x1822670df: sub rdx, r8
    rdx = v3197;

    // 0x1822670e6: add rdi, rax
    rdi = v3351;

    // 0x1822670e9: sub rdx, rax
    rdx = v3367;

    // 0x18226712a: add r8, rbx
    r8 = v3441;

    // 0x18226712d: mov r13, qword ptr [rbp - 0x30]
    r13 = v2876;

    // 0x182267174: add rdx, rdi
    rdx = v3516;

    // 0x182267177: mov rax, rcx
    rax = v2822;

    // 0x18226717a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x18226717e: sub rax, rdi
    rax = t2;

    // 0x182267196: mov rdx, rcx
    rdx = v2822;

    // 0x18226719c: mov rax, rdx
    rax = v3574;

    // 0x1822671af: mov rax, r8
    rax = v3594;

    // 0x1822671c6: sub rbx, rax
    rbx = v3617;

    // 0x1822671d6: sub r8, rax
    r8 = v3594;

    // 0x1822671dc: add rdi, rax
    rdi = v3651;

    // 0x1822671e3: sub r8, r14
    r8 = v3643;

    // 0x1822671e6: add rdi, r14
    rdi = v3659;

    // 0x1822671ed: add rdi, r8
    rdi = v3679;

    // 0x182267228: mov rax, r8
    rax = v3738;

    // 0x182267243: add rax, r8
    rax = v3765;

    // 0x182267282: add rdi, rax
    rdi = v3807;

    // 0x1822672b6: sub rax, r8
    rax = v3893;

    // 0x1822672d0: add rdi, r8
    rdi = v3919;

    // 0x1822672d7: add rdi, rbx
    rdi = v3938;

    // 0x1822672e7: mov rax, qword ptr [rbp - 0x18]
    rax = v3119;

    // 0x1822672fb: mov r14, rbx
    r14 = v3979;

    // 0x18226733d: mov rax, r14
    rax = v3987;

    // 0x182267344: mov r8, rbx
    r8 = v4019;

    // 0x182267347: sub r8, rax
    r8 = v4065;

    // 0x18226734e: mov rbx, r14
    rbx = v3987;

    // 0x182267351: sub rbx, rax
    rbx = v4079;

    // 0x182267354: sub rbx, r8
    rbx = v4081;

    // 0x182267357: add rax, r12
    rax = v4040;

    // 0x18226735a: add rax, r8
    rax = v4097;

    // 0x182267361: add rax, rbx
    rax = v4105;

    // 0x182267372: mov r14, qword ptr [rbp - 0x10]
    r14 = v3028;

    // 0x182267376: sub rcx, r14
    rcx = t3;

    // 0x18226738a: sub rcx, rbx
    rcx = t4;

    // 0x182267397: add rdi, rcx
    rdi = t5;

    // 0x18226739a: mov rax, rdi
    rax = v4171;

    // 0x1822673b1: sub rcx, rax
    rcx = v4194;

    // 0x1822673c1: mov rcx, r14
    rcx = v4138;

    // 0x1822673c4: mov r14, qword ptr [r10 + r14]
    r14 = v3528;

    // 0x1822673c8: add rbx, rcx
    rbx = t6;

    // 0x1822673cb: sub rdi, rax
    rdi = v4171;

    // 0x1822673ce: add rbx, rax
    rbx = v4224;

    // 0x1822673d5: sub rdi, r8
    rdi = v4232;

    // 0x1822673d8: add rbx, r8
    rbx = v4240;

    // 0x1822673df: add rbx, rdi
    rbx = v4260;

    // 0x182267406: mov cl, byte ptr [rbp - 0x28]
    rcx = t7;

    // 0x182267409: or cl, r15b
    rcx = t7;

    // 0x18226740f: imul rdi, rax
    rdi = v4310;

    // 0x18226741d: mov r8, r14
    r8 = v4222;

    // 0x182267427: mov rcx, r8
    rcx = v4344;

    // 0x18226742e: mov rdx, r8
    rdx = v4344;

    // 0x182267456: mov r8, r14
    r8 = v4222;

    // 0x182267460: mov rcx, r8
    rcx = v4422;

    // 0x182267467: mov rdi, r8
    rdi = v4422;

    // 0x182267485: mov r10, r14
    r10 = v4222;

    // 0x18226748f: mov rcx, r10
    rcx = v4480;

    // 0x182267496: mov rbx, r10
    rbx = v4480;

    // 0x1822674d4: mov r10, r14
    r10 = v4222;

    // 0x1822674e5: mov rcx, r10
    rcx = v4578;

    // 0x1822674ec: mov rbx, r10
    rbx = v4578;

    // 0x182267521: mov r10, r14
    r10 = v4222;

    // 0x18226752b: mov rcx, r10
    rcx = v4657;

    // 0x182267532: mov rbx, r10
    rbx = v4657;

    // 0x182267539: shr rbx, cl
    rbx = v4672;

    // 0x182267572: mov r11, qword ptr [rbp - 0x68]
    r11 = v3067;

    // 0x182267576: mov r8, r11
    r8 = v4750;

    // 0x182267579: xor r8, rdi
    r8 = t8;

    // 0x18226757c: imul r8, rdi
    r8 = t9;

    // 0x182267580: mov rcx, r8
    rcx = v4761;

    // 0x182267583: shr rcx, 0x3c
    rcx = t10;

    // 0x182267587: mov rdx, r8
    rdx = v4761;

    // 0x18226758a: shr rdx, 0x20
    rdx = t11;

    // 0x18226758e: shr rdx, cl
    rdx = t12;

    // 0x182267591: xor rdx, r8
    rdx = t13;

    // 0x182267594: imul rdx, rdi
    rdx = t14;

    // 0x1822675a2: mov r10, r11
    r10 = v4750;

    // 0x1822675a5: xor r10, r8
    r10 = t15;

    // 0x1822675a8: imul r10, r8
    r10 = t16;

    // 0x1822675ac: mov rcx, r10
    rcx = v4812;

    // 0x1822675af: shr rcx, 0x3c
    rcx = t17;

    // 0x1822675b3: mov rdi, r10
    rdi = v4812;

    // 0x1822675b6: shr rdi, 0x20
    rdi = t18;

    // 0x1822675ba: shr rdi, cl
    rdi = t19;

    // 0x1822675bd: xor rdi, r10
    rdi = t20;

    // 0x1822675c0: imul rdi, r8
    rdi = t21;

    // 0x1822675c4: xor rdi, rdx
    rdi = t22;

    // 0x1822675d1: mov r10, r11
    r10 = v4750;

    // 0x1822675d4: xor r10, r8
    r10 = t23;

    // 0x1822675d7: imul r10, r8
    r10 = t24;

    // 0x1822675db: mov rcx, r10
    rcx = v4870;

    // 0x1822675de: shr rcx, 0x3c
    rcx = t25;

    // 0x1822675e2: mov rbx, r10
    rbx = v4870;

    // 0x1822675e5: shr rbx, 0x20
    rbx = t26;

    // 0x1822675e9: shr rbx, cl
    rbx = t27;

    // 0x1822675f6: xor rcx, rdi
    rcx = t28;

    // 0x1822675f9: xor rbx, r10
    rbx = t29;

    // 0x1822675fc: imul rbx, r8
    rbx = t30;

    // 0x182267600: xor rbx, rdx
    rbx = t31;

    // 0x18226760d: xor r10, rbx
    r10 = t32;

    // 0x182267635: sub rdi, rax
    rdi = v4979;

    // 0x18226763c: or r10, rcx
    r10 = t33;

    // 0x182267646: sete bl
    rbx = t34;

    // 0x182267653: mov r10, r11
    r10 = v4750;

    // 0x182267656: xor r10, r8
    r10 = t35;

    // 0x182267659: imul r10, r8
    r10 = t36;

    // 0x18226765d: mov rcx, r10
    rcx = v5024;

    // 0x182267660: shr rcx, 0x3c
    rcx = t37;

    // 0x182267664: mov r14, r10
    r14 = v5024;

    // 0x182267667: shr r14, 0x20
    r14 = t38;

    // 0x18226766b: shr r14, cl
    r14 = t39;

    // 0x18226766e: xor r14, r10
    r14 = t40;

    // 0x182267671: imul r14, r8
    r14 = t41;

    // 0x182267678: xor r14, rdx
    r14 = t42;

    // 0x182267685: xor rcx, r14
    rcx = t43;

    // 0x182267692: sete r8b
    r8 = t44;

    // 0x18226769d: mov rbx, r8
    rbx = v5104;

    // 0x1822676b1: mov r8, r11
    r8 = v4750;

    // 0x1822676b4: xor r8, rsi
    r8 = t45;

    // 0x1822676b7: imul r8, rsi
    r8 = t46;

    // 0x1822676bb: mov rcx, r8
    rcx = v5135;

    // 0x1822676be: shr rcx, 0x3c
    rcx = t47;

    // 0x1822676c2: mov r10, r8
    r10 = v5135;

    // 0x1822676c5: shr r10, 0x20
    r10 = t48;

    // 0x1822676c9: shr r10, cl
    r10 = t49;

    // 0x1822676cc: xor r10, r8
    r10 = t50;

    // 0x1822676cf: imul r10, rsi
    r10 = t51;

    // 0x1822676d3: xor r10, rdx
    r10 = t52;

    // 0x1822676d6: add rdi, rax
    rdi = v4955;

    // 0x1822676d9: sub r10, rdi
    r10 = v5175;

    // 0x1822676e6: add r8, r10
    r8 = t53;

    // 0x1822676f7: mov rsi, r11
    rsi = v4750;

    // 0x1822676fa: xor rsi, rdx
    rsi = t54;

    // 0x1822676fd: imul rsi, rdx
    rsi = t55;

    // 0x182267701: mov rcx, rsi
    rcx = v5223;

    // 0x182267704: shr rcx, 0x3c
    rcx = t56;

    // 0x182267708: mov rax, rsi
    rax = v5223;

    // 0x18226770b: shr rax, 0x20
    rax = t57;

    // 0x18226770f: shr rax, cl
    rax = t58;

    // 0x182267712: add r8, rdi
    r8 = v5182;

    // 0x182267715: xor rax, rsi
    rax = t59;

    // 0x182267718: imul rax, rdx
    rax = t60;

    // 0x182267726: mov rsi, r11
    rsi = v4750;

    // 0x182267729: xor rsi, rdx
    rsi = t61;

    // 0x18226772c: imul rsi, rdx
    rsi = t62;

    // 0x182267730: mov rcx, rsi
    rcx = v5282;

    // 0x182267733: shr rcx, 0x3c
    rcx = t63;

    // 0x182267737: mov rdi, rsi
    rdi = v5282;

    // 0x18226773a: shr rdi, 0x20
    rdi = t64;

    // 0x18226773e: shr rdi, cl
    rdi = t65;

    // 0x182267741: xor rdi, rsi
    rdi = t66;

    // 0x182267744: imul rdi, rdx
    rdi = t67;

    // 0x182267748: xor rdi, rax
    rdi = t68;

    // 0x182267755: xor rdx, rdi
    rdx = t69;

    // 0x182267762: mov rdi, r11
    rdi = v4750;

    // 0x182267765: xor rdi, rsi
    rdi = t70;

    // 0x182267768: imul rdi, rsi
    rdi = t71;

    // 0x18226776c: mov rcx, rdi
    rcx = v5349;

    // 0x18226776f: shr rcx, 0x3c
    rcx = t72;

    // 0x182267773: mov r10, rdi
    r10 = v5349;

    // 0x182267776: shr r10, 0x20
    r10 = t73;

    // 0x18226777a: shr r10, cl
    r10 = t74;

    // 0x18226777d: xor r10, rdi
    r10 = t75;

    // 0x182267780: imul r10, rsi
    r10 = t76;

    // 0x182267784: xor r10, rax
    r10 = t77;

    // 0x182267791: xor rcx, r10
    rcx = t78;

    // 0x1822677ad: sub rdi, r8
    rdi = v5427;

    // 0x1822677bb: or rcx, rdx
    rcx = t79;

    // 0x1822677be: sete dl
    rdx = t80;

    // 0x1822677c1: and dl, r15b
    rdx = t81;

    // 0x1822677ce: mov r10, r11
    r10 = v4750;

    // 0x1822677d1: xor r10, rsi
    r10 = t82;

    // 0x1822677d4: imul r10, rsi
    r10 = t83;

    // 0x1822677d8: mov rcx, r10
    rcx = v5481;

    // 0x1822677db: shr rcx, 0x3c
    rcx = t84;

    // 0x1822677df: mov rbx, r10
    rbx = v5481;

    // 0x1822677e2: shr rbx, 0x20
    rbx = t85;

    // 0x1822677e6: shr rbx, cl
    rbx = t86;

    // 0x1822677e9: xor rbx, r10
    rbx = t87;

    // 0x1822677ec: imul rbx, rsi
    rbx = t88;

    // 0x1822677f0: xor rbx, rax
    rbx = t89;

    // 0x182267802: sete sil
    rsi = t90;

    // 0x182267806: mov rbx, rsi
    rbx = v5545;

    // 0x182267813: mov r10, r11
    r10 = v4750;

    // 0x182267816: xor r10, rsi
    r10 = t91;

    // 0x182267819: imul r10, rsi
    r10 = t92;

    // 0x18226781d: mov rcx, r10
    rcx = v5560;

    // 0x182267820: shr rcx, 0x3c
    rcx = t93;

    // 0x182267824: mov r11, r10
    r11 = v5560;

    // 0x182267827: shr r11, 0x20
    r11 = t94;

    // 0x18226782b: shr r11, cl
    r11 = t95;

    // 0x182267833: mov r15, rbx
    r15 = v5591;

    // 0x18226783a: xor r11, r10
    r11 = t96;

    // 0x18226783d: imul r11, rsi
    r11 = t97;

    // 0x182267841: xor r11, rax
    r11 = t98;

    // 0x18226784b: mov rdx, r11
    rdx = v5622;

    // 0x18226784e: sub rdx, r8
    rdx = v5640;

    // 0x182267851: sub rdx, rdi
    rdx = v5642;

    // 0x18226785e: mov r12, qword ptr [rbp - 0x18]
    r12 = v3119;

    // 0x182267862: mov rbx, r12
    rbx = v5660;

    // 0x182267865: xor rbx, r10
    rbx = v5658;

    // 0x18226786c: mov rcx, rbx
    rcx = v5671;

    // 0x182267873: mov rax, rbx
    rax = v5671;

    // 0x182267887: add rsi, rdx
    rsi = t99;

    // 0x18226789b: mov r10, r12
    r10 = v5660;

    // 0x18226789e: xor r10, rdx
    r10 = v5721;

    // 0x1822678a5: mov rcx, r10
    rcx = v5732;

    // 0x1822678ac: mov rbx, r10
    rbx = v5732;

    // 0x1822678d7: mov rbx, r12
    rbx = v5660;

    // 0x1822678da: xor rbx, rdx
    rbx = v5788;

    // 0x1822678e1: mov rcx, rbx
    rcx = v5799;

    // 0x1822678e8: mov r14, rbx
    r14 = v5799;

    // 0x182267910: mov r15, r13
    r15 = v3461;

    // 0x18226791a: add r13, r8
    r13 = v5252;

    // 0x182267927: sub rdx, r13
    rdx = v5880;

    // 0x182267946: mov r11, r12
    r11 = v5660;

    // 0x182267949: xor r11, r10
    r11 = v5916;

    // 0x182267950: mov rcx, r11
    rcx = v5927;

    // 0x182267957: mov r14, r11
    r14 = v5927;

    // 0x18226798c: mov r14, r12
    r14 = v5660;

    // 0x18226798f: xor r14, r11
    r14 = v6000;

    // 0x182267996: mov rcx, r14
    rcx = v6011;

    // 0x18226799d: mov r15, r14
    r15 = v6011;

    // 0x1822679bb: mov rax, r15
    rax = v6060;

    // 0x1822679be: sub rax, r8
    rax = v6078;

    // 0x1822679c1: sub rax, rdi
    rax = v6080;

    // 0x1822679c4: sub rax, rsi
    rax = v6088;

    // 0x1822679c7: sub rax, rdx
    rax = v6096;

    // 0x1822679d7: add r13, qword ptr [rbp - 0x70]
    r13 = v2792;

    // 0x1822679db: add r13, rdx
    r13 = v6122;

    // 0x1822679eb: mov r15, r10
    r15 = v6042;

    // 0x1822679f2: add rax, rcx
    rax = v6140;

    // 0x1822679f5: mov r11, rax
    r11 = v6154;

    // 0x182267a09: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3080;

    // 0x182267a10: mov rax, qword ptr [rbp - 0x20]
    rax = v2805;

    // 0x182267a14: sub rax, r12
    rax = t100;

    // 0x182267a17: sub rax, rdx
    rax = t101;

    // 0x182267a24: add rcx, rax
    rcx = t102;

    // 0x182267a2a: mov rsi, rdx
    rsi = v6214;

    // 0x182267a31: mov al, byte ptr [rbp - 0x40]
    rax = t103;

    // 0x182267a37: or al, bl
    rax = t104;

    // 0x182267a3f: or rax, r10
    rax = v6248;

    // 0x182267a42: imul rcx, rax
    rcx = v6206;

    // 0x182267a53: add rdx, rcx
    rdx = t105;

    // 0x182267a66: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3015;

    // 0x182267a6d: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2989;

    // 0x182267a74: sub r8, r14
    r8 = t106;

    // 0x182267a77: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5080;

    // 0x182267a7b: or rsi, qword ptr [rbp - 0x88]
    rsi = t107;

    // 0x182267a8c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4272;

    // 0x182267aa5: mov r13, qword ptr [rbp - 0x90]
    r13 = v4381;

    // 0x182267ab4: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x182267ac6: setne bl
    rbx = t108;

    // 0x182267ace: or bl, dil
    rbx = t109;

    // 0x182267ad1: movzx ecx, bl
    rcx = t110;

    // 0x182267ad4: and ecx, edx
    rcx = t111;

    // 0x182267ae9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2818;

    // 0x182267aed: sub rdi, r12
    rdi = t112;

    // 0x182267afd: mov rsi, r12
    rsi = v6184;

    // 0x182267b06: mov r10, qword ptr [rbp - 0x58]
    r10 = v5591;

    // 0x182267b11: sub rsi, rcx
    rsi = v6470;

    // 0x182267b21: lea rsi, [rcx + r14]
    rsi = v6308;

    // 0x182267b25: sub r8, rcx
    r8 = v6310;

    // 0x182267b28: mov r11, qword ptr [rbp - 0x78]
    r11 = v5890;

    // 0x182267b30: add rsi, rdx
    rsi = v6509;

    // 0x182267b33: sub r8, rdx
    r8 = v6511;

    // 0x182267b3a: add r8, rsi
    r8 = v6525;

    // 0x182267b3d: mov r12, r13
    r12 = v6361;

    // 0x182267b51: mov rsi, rdi
    rsi = v6442;

    // 0x182267b54: sub rsi, rcx
    rsi = t113;

    // 0x182267b61: add rdx, rsi
    rdx = t114;

    // 0x182267b64: imul rdx, rax
    rdx = v6587;

    // 0x182267b6b: add rdx, rbx
    rdx = t115;

    // 0x182267b7c: mov r13, qword ptr [rbp - 0x10]
    r13 = v4937;

    // 0x182267b8e: add rcx, rsi
    rcx = v6634;

    // 0x182267b91: mov rax, qword ptr [rbp - 0xb0]
    rax = v4961;

    // 0x182267ba0: sub rsi, rcx
    rsi = v6630;

    // 0x182267bad: add rdx, rsi
    rdx = v6669;

    // 0x182267bb0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5104;

    // 0x182267bbf: or rcx, rax
    rcx = v6644;

    // 0x182267bc2: mov r8, qword ptr [rbp - 0x118]
    r8 = v3041;

    // 0x182267bc9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6331;

    // 0x182267bcd: sub r8, rdi
    r8 = v6703;

    // 0x182267bd0: mov rax, r13
    rax = v6628;

    // 0x182267bdb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3054;

    // 0x182267be2: sub rdx, r9
    rdx = v6723;

    // 0x182267be9: add rax, rdx
    rax = v6733;

    // 0x182267bec: sub rbx, rax
    rbx = v6599;

    // 0x182267bef: sub rbx, rdi
    rbx = v6745;

    // 0x182267bf2: add rdx, r9
    rdx = v6721;

    // 0x182267bf5: sub r8, rax
    r8 = v6707;

    // 0x182267bfb: mov r14, qword ptr [rbp - 0x60]
    r14 = v5437;

    // 0x182267c03: sub r8, rax
    r8 = v6769;

    // 0x182267c06: sub rbx, rax
    rbx = v6753;

    // 0x182267c09: add rdx, rax
    rdx = v6787;

    // 0x182267c0c: mov rax, r8
    rax = v6791;

    // 0x182267c13: sub rbx, rax
    rbx = v6799;

    // 0x182267c16: sub r8, rax
    r8 = v6791;

    // 0x182267c19: add rdx, rax
    rdx = v6817;

    // 0x182267c20: sub r8, rbx
    r8 = v6829;

    // 0x182267c23: add rdx, rbx
    rdx = v6845;

    // 0x182267c2a: add rdx, r8
    rdx = v6865;

    // 0x182267c32: mov r9, qword ptr [rbp - 0x128]
    r9 = v3093;

    // 0x182267c39: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3701;

    // 0x182267c40: sub r9, rdx
    r9 = t116;

    // 0x182267c4d: lea r8, [r9 + rdi]
    r8 = t117;

    // 0x182267c55: mov r13, qword ptr [rbp - 0x40]
    r13 = v6348;

    // 0x182267c5c: sub r13, r8
    r13 = v6910;

    // 0x182267c6a: mov rax, qword ptr [rbp - 0x100]
    rax = v3738;

    // 0x182267c71: sub rax, rbx
    rax = v6940;

    // 0x182267c78: sub r9, rbx
    r9 = v6892;

    // 0x182267c7b: sub r9, rax
    r9 = v6954;

    // 0x182267c7e: add r9, rdi
    r9 = t118;

    // 0x182267c81: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6214;

    // 0x182267c85: sub rdi, rbx
    rdi = v6978;

    // 0x182267c8b: mov rdx, r9
    rdx = v6970;

    // 0x182267c92: sub rdi, rax
    rdi = v6988;

    // 0x182267c95: sub rdi, rdx
    rdi = v7002;

    // 0x182267ca5: add r8, qword ptr [rbp - 0x110]
    r8 = v3765;

    // 0x182267cac: add r8, r13
    r8 = v7028;

    // 0x182267caf: add r8, rax
    r8 = v7036;

    // 0x182267cb2: sub r9, rdx
    r9 = v6970;

    // 0x182267cb5: add r8, rdx
    r8 = v7044;

    // 0x182267cb8: mov r10, r11
    r10 = v6519;

    // 0x182267cbf: sub r9, rbx
    r9 = v7052;

    // 0x182267cc2: add r8, rbx
    r8 = v7060;

    // 0x182267cc9: add r8, r9
    r8 = v7082;

    // 0x182267cd4: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3106;

    // 0x182267cdb: mov rax, qword ptr [rbp - 0xb8]
    rax = v4222;

    // 0x182267ce2: sub rbx, rax
    rbx = t119;

    // 0x182267ce5: mov r14, qword ptr [rbp - 0x10]
    r14 = v4937;

    // 0x182267ce9: mov rdi, r14
    rdi = v7125;

    // 0x182267cf0: lea r8, [rax + rdi]
    r8 = v7115;

    // 0x182267cf4: mov r9, qword ptr [rbp - 0x138]
    r9 = v3002;

    // 0x182267cfb: sub r9, r8
    r9 = t120;

    // 0x182267d02: add rdi, r9
    rdi = v7145;

    // 0x182267d05: mov r11, qword ptr [rbp - 0x68]
    r11 = v3067;

    // 0x182267d09: sub r11, rdi
    r11 = v7157;

    // 0x182267d0c: sub r11, rax
    r11 = t121;

    // 0x182267d0f: add r9, r8
    r9 = v7133;

    // 0x182267d12: sub rbx, rdi
    rbx = v7117;

    // 0x182267d18: mov rax, qword ptr [rbp - 0x60]
    rax = v5437;

    // 0x182267d20: sub rbx, rdi
    rbx = v7183;

    // 0x182267d23: sub r11, rdi
    r11 = v7167;

    // 0x182267d26: add r9, rdi
    r9 = v7175;

    // 0x182267d29: mov rdi, rbx
    rdi = v7205;

    // 0x182267d2c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5591;

    // 0x182267d34: sub r11, rdi
    r11 = v7213;

    // 0x182267d37: sub rbx, rdi
    rbx = v7205;

    // 0x182267d3a: add r9, rdi
    r9 = v7221;

    // 0x182267d41: sub rbx, r11
    rbx = v7245;

    // 0x182267d44: add r9, r11
    r9 = v7253;

    // 0x182267d4b: add r9, rbx
    r9 = v7273;

    // 0x182267d56: mov r13, qword ptr [rbp - 0x48]
    r13 = v6681;

    // 0x182267d5a: sub rsi, r13
    rsi = v6661;

    // 0x182267d67: add rdi, rsi
    rdi = v7314;

    // 0x182267d6e: sub rsi, rdi
    rsi = v7306;

    // 0x182267d7b: add r8, rsi
    r8 = v7336;

    // 0x182267d7e: mov r9, rdx
    r9 = v7231;

    // 0x182267d85: or r9, rax
    r9 = v7199;

    // 0x182267d88: or rcx, r14
    rcx = v7125;

    // 0x182267d8b: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3979;

    // 0x182267d96: mov rax, qword ptr [rbp - 0xf0]
    rax = v4019;

    // 0x182267d9d: sub rax, rcx
    rax = v7372;

    // 0x182267da4: mov rdx, rax
    rdx = v7382;

    // 0x182267da7: mov r14, qword ptr [rbp - 0x98]
    r14 = v5622;

    // 0x182267dae: mov rax, qword ptr [rbp - 0x18]
    rax = v6060;

    // 0x182267db2: sub rax, r14
    rax = t122;

    // 0x182267dbf: add r11, rax
    r11 = t123;

    // 0x182267dc2: sub rsi, r8
    rsi = v7328;

    // 0x182267dcf: add r9, rsi
    r9 = v7418;

    // 0x182267dd2: mov rax, r10
    rax = v7068;

    // 0x182267dd9: sub rsi, r9
    rsi = v7410;

    // 0x182267de6: add r10, rsi
    r10 = v7442;

    // 0x182267df1: or r15, rax
    r15 = v7428;

    // 0x182267df4: mov rax, rbx
    rax = v7366;

    // 0x182267df7: sub rax, rcx
    rax = v7467;

    // 0x182267dfa: sub rax, rdx
    rax = v7469;

    // 0x182267e01: add rcx, qword ptr [rbp - 0x108]
    rcx = v4040;

    // 0x182267e08: add rcx, rdx
    rcx = v7489;

    // 0x182267e0b: add rcx, rax
    rcx = v7497;

    // 0x182267e16: add r14, qword ptr [rbp - 0x70]
    r14 = t124;

    // 0x182267e24: add rax, r14
    rax = t125;

    // 0x182267e27: add rax, r11
    rax = v7534;

    // 0x182267e41: add rax, qword ptr [rbp - 0xe0]
    rax = v3132;

    // 0x182267e48: add rax, qword ptr [rbp - 0x28]
    rax = v7567;

    // 0x182267e4c: add rax, r13
    rax = v7575;

    // 0x182267e4f: add rax, rdi
    rax = v7583;

    // 0x182267e52: add rax, r8
    rax = v7591;

    // 0x182267e55: add rax, r9
    rax = v7599;

    // 0x182267e58: add rax, r10
    rax = v7607;

    // 0x182267e73: pop rbp
    rbp = v2057;

    // 0x18221e009: mov rsp, r12
    rsp = v6553;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6276;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6545;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6607;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6869;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7094;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7285;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7505;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7721;

    // 0x18005c632: mov rsi, rdx
    rsi = v7675;

    // 0x18005c639: mov rax, rsi
    rax = v7787;

    // 0x18005c640: mov rcx, rsi
    rcx = v7787;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7842;

    // 0x18005c697: mov rax, r11
    rax = v7872;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x51184aebbb2f757a;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t126;
    *(uint8_t*)0x7fff001fee4e = t127;
    *(uint8_t*)0x7fff001fee4d = t128;
    *(uint8_t*)0x7fff001fee4c = t129;
    *(uint8_t*)0x7fff001fee4b = t130;
    *(uint8_t*)0x7fff001fee4a = t131;
    *(uint8_t*)0x7fff001fee49 = t132;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t133;
    *(uint8_t*)0x7fff001fee6e = t134;
    *(uint8_t*)0x7fff001fee6d = t135;
    *(uint8_t*)0x7fff001fee6c = t136;
    *(uint8_t*)0x7fff001fee6b = t137;
    *(uint8_t*)0x7fff001fee6a = t138;
    *(uint8_t*)0x7fff001fee69 = t139;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t140;
    *(uint8_t*)0x7fff001fee76 = t141;
    *(uint8_t*)0x7fff001fee75 = t142;
    *(uint8_t*)0x7fff001fee74 = t143;
    *(uint8_t*)0x7fff001fee73 = t144;
    *(uint8_t*)0x7fff001fee72 = t145;
    *(uint8_t*)0x7fff001fee71 = t146;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t147;
    *(uint8_t*)0x7fff001fee7e = t148;
    *(uint8_t*)0x7fff001fee7d = t149;
    *(uint8_t*)0x7fff001fee7c = t150;
    *(uint8_t*)0x7fff001fee7b = t151;
    *(uint8_t*)0x7fff001fee7a = t152;
    *(uint8_t*)0x7fff001fee79 = t153;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t161;
    *(uint8_t*)0x7fff001feeae = t162;
    *(uint8_t*)0x7fff001feead = t163;
    *(uint8_t*)0x7fff001feeac = t164;
    *(uint8_t*)0x7fff001feeab = t165;
    *(uint8_t*)0x7fff001feeaa = t166;
    *(uint8_t*)0x7fff001feea9 = t167;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t168;
    *(uint8_t*)0x7fff001fef1e = t169;
    *(uint8_t*)0x7fff001fef1d = t170;
    *(uint8_t*)0x7fff001fef1c = t171;
    *(uint8_t*)0x7fff001fef1b = t172;
    *(uint8_t*)0x7fff001fef1a = t173;
    *(uint8_t*)0x7fff001fef19 = t174;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t175;
    *(uint8_t*)0x7fff001fef5e = t176;
    *(uint8_t*)0x7fff001fef5d = t177;
    *(uint8_t*)0x7fff001fef5c = t178;
    *(uint8_t*)0x7fff001fef5b = t179;
    *(uint8_t*)0x7fff001fef5a = t180;
    *(uint8_t*)0x7fff001fef59 = t181;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t182;
    *(uint8_t*)0x7fff001fef76 = t183;
    *(uint8_t*)0x7fff001fef75 = t184;
    *(uint8_t*)0x7fff001fef74 = t185;
    *(uint8_t*)0x7fff001fef73 = t186;
    *(uint8_t*)0x7fff001fef72 = t187;
    *(uint8_t*)0x7fff001fef71 = t188;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t189;
    *(uint8_t*)0x7fff001fefa6 = t190;
    *(uint8_t*)0x7fff001fefa5 = t191;
    *(uint8_t*)0x7fff001fefa4 = t192;
    *(uint8_t*)0x7fff001fefa3 = t193;
    *(uint8_t*)0x7fff001fefa2 = t194;
    *(uint8_t*)0x7fff001fefa1 = t195;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t196;
    *(uint8_t*)0x7fff001fefae = t197;
    *(uint8_t*)0x7fff001fefad = t198;
    *(uint8_t*)0x7fff001fefac = t199;
    *(uint8_t*)0x7fff001fefab = t200;
    *(uint8_t*)0x7fff001fefaa = t201;
    *(uint8_t*)0x7fff001fefa9 = t202;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182220fa1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822dd76d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822dd77e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182266eea: push rbp
    *(uint8_t*)0x7fff001fee37 = t182;
    *(uint8_t*)0x7fff001fee36 = t183;
    *(uint8_t*)0x7fff001fee35 = t184;
    *(uint8_t*)0x7fff001fee34 = t185;
    *(uint8_t*)0x7fff001fee33 = t186;
    *(uint8_t*)0x7fff001fee32 = t187;
    *(uint8_t*)0x7fff001fee31 = t188;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182266ef9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x36;
    *(uint8_t*)0x7fff001fedc6 = 0xdd;
    *(uint8_t*)0x7fff001fedc5 = 0xa4;
    *(uint8_t*)0x7fff001fedc4 = 0x53;
    *(uint8_t*)0x7fff001fedc3 = 0x9a;
    *(uint8_t*)0x7fff001fedc2 = 0x53;
    *(uint8_t*)0x7fff001fedc1 = 0xbe;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x182266f02: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t203;
    *(uint8_t*)0x7fff001fee16 = t204;
    *(uint8_t*)0x7fff001fee15 = t205;
    *(uint8_t*)0x7fff001fee14 = t206;
    *(uint8_t*)0x7fff001fee13 = t207;
    *(uint8_t*)0x7fff001fee12 = t208;
    *(uint8_t*)0x7fff001fee11 = t209;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x182266f20: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t210;
    *(uint8_t*)0x7fff001fedee = t211;
    *(uint8_t*)0x7fff001feded = t212;
    *(uint8_t*)0x7fff001fedec = t213;
    *(uint8_t*)0x7fff001fedeb = t214;
    *(uint8_t*)0x7fff001fedea = t215;
    *(uint8_t*)0x7fff001fede9 = t216;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x182266f2e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa35346cfc9db6fbb;

    // 0x182266f41: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa35346cfc9db6fbc;

    // 0x182266f4b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2876;

    // 0x182266f59: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe9e01922294e163f;

    // 0x182266f6c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe9e01922294e1640;

    // 0x182266f80: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbfb12ee34dc2e77c;

    // 0x182266f93: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbfb12ee34dc2e77b;

    // 0x182266f99: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x182266fae: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2989;

    // 0x182266fba: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t217;
    *(uint8_t*)0x7fff001fecfe = t218;
    *(uint8_t*)0x7fff001fecfd = t219;
    *(uint8_t*)0x7fff001fecfc = t220;
    *(uint8_t*)0x7fff001fecfb = t221;
    *(uint8_t*)0x7fff001fecfa = t222;
    *(uint8_t*)0x7fff001fecf9 = t223;
    *(uint64_t*)0x7fff001fecf8 = v3002;

    // 0x182266fc6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t224;
    *(uint8_t*)0x7fff001fed66 = t225;
    *(uint8_t*)0x7fff001fed65 = t226;
    *(uint8_t*)0x7fff001fed64 = t227;
    *(uint8_t*)0x7fff001fed63 = t228;
    *(uint8_t*)0x7fff001fed62 = t229;
    *(uint8_t*)0x7fff001fed61 = t230;
    *(uint64_t*)0x7fff001fed60 = v3015;

    // 0x182266fd2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
    *(uint64_t*)0x7fff001fee20 = v3028;

    // 0x182266fdb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t238;
    *(uint8_t*)0x7fff001fed1e = t239;
    *(uint8_t*)0x7fff001fed1d = t240;
    *(uint8_t*)0x7fff001fed1c = t241;
    *(uint8_t*)0x7fff001fed1b = t242;
    *(uint8_t*)0x7fff001fed1a = t243;
    *(uint8_t*)0x7fff001fed19 = t244;
    *(uint64_t*)0x7fff001fed18 = v3041;

    // 0x182266fea: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t245;
    *(uint8_t*)0x7fff001fed16 = t246;
    *(uint8_t*)0x7fff001fed15 = t247;
    *(uint8_t*)0x7fff001fed14 = t248;
    *(uint8_t*)0x7fff001fed13 = t249;
    *(uint8_t*)0x7fff001fed12 = t250;
    *(uint8_t*)0x7fff001fed11 = t251;
    *(uint64_t*)0x7fff001fed10 = v3054;

    // 0x182266ff9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t252;
    *(uint8_t*)0x7fff001fedce = t253;
    *(uint8_t*)0x7fff001fedcd = t254;
    *(uint8_t*)0x7fff001fedcc = t255;
    *(uint8_t*)0x7fff001fedcb = t256;
    *(uint8_t*)0x7fff001fedca = t257;
    *(uint8_t*)0x7fff001fedc9 = t258;
    *(uint64_t*)0x7fff001fedc8 = v3067;

    // 0x182267005: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3080;

    // 0x182267014: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t259;
    *(uint8_t*)0x7fff001fed0e = t260;
    *(uint8_t*)0x7fff001fed0d = t261;
    *(uint8_t*)0x7fff001fed0c = t262;
    *(uint8_t*)0x7fff001fed0b = t263;
    *(uint8_t*)0x7fff001fed0a = t264;
    *(uint8_t*)0x7fff001fed09 = t265;
    *(uint64_t*)0x7fff001fed08 = v3093;

    // 0x182267023: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t266;
    *(uint8_t*)0x7fff001fed06 = t267;
    *(uint8_t*)0x7fff001fed05 = t268;
    *(uint8_t*)0x7fff001fed04 = t269;
    *(uint8_t*)0x7fff001fed03 = t270;
    *(uint8_t*)0x7fff001fed02 = t271;
    *(uint8_t*)0x7fff001fed01 = t272;
    *(uint64_t*)0x7fff001fed00 = v3106;

    // 0x182267032: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3119;

    // 0x182267060: cmp r14, r8
    *(bytes<0>*)<sym> = v3149;

    // 0x18226708f: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226709a: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1822670b2: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182267135: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3453;

    // 0x182267185: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7 = 0x61;
    *(uint8_t*)0x6 = 0x73;
    *(uint8_t*)0x5 = 0x3d;
    *(uint8_t*)0x4 = 0x16;
    *(uint8_t*)0x3 = 0x75;
    *(uint8_t*)0x2 = 0x76;
    *(uint8_t*)0x1 = 0x93;
    *(uint64_t*)0x0 = v3528;

    // 0x1822671fd: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x31;
    *(uint8_t*)0x7fff001fed3e = 0x8b;
    *(uint8_t*)0x7fff001fed3d = 0x6b;
    *(uint8_t*)0x7fff001fed3c = 0x5b;
    *(uint8_t*)0x7fff001fed3b = 0x68;
    *(uint8_t*)0x7fff001fed3a = 0xa7;
    *(uint8_t*)0x7fff001fed39 = 0x29;
    *(uint64_t*)0x7fff001fed38 = v3701;

    // 0x182267221: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xc7;
    *(uint8_t*)0x7fff001fed36 = 0xa5;
    *(uint8_t*)0x7fff001fed35 = 0xd1;
    *(uint8_t*)0x7fff001fed34 = 0x96;
    *(uint8_t*)0x7fff001fed33 = 0xae;
    *(uint8_t*)0x7fff001fed32 = 0xa7;
    *(uint8_t*)0x7fff001fed31 = 0x61;
    *(uint64_t*)0x7fff001fed30 = v3738;

    // 0x18226723c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x36;
    *(uint8_t*)0x7fff001fed22 = 0x40;
    *(uint8_t*)0x7fff001fed21 = 0x26;
    *(uint64_t*)0x7fff001fed20 = v3765;

    // 0x182267250: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x1821d3527 = 0x0;
    *(uint8_t*)0x1821d3526 = 0x0;
    *(uint8_t*)0x1821d3525 = 0x0;
    *(uint8_t*)0x1821d3524 = 0x0;
    *(uint8_t*)0x1821d3523 = 0x36;
    *(uint8_t*)0x1821d3522 = 0x40;
    *(uint8_t*)0x1821d3521 = 0x26;
    *(uint64_t*)0x1821d3520 = v3784;

    // 0x1822672c9: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3132;

    // 0x1822672fe: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x24;
    *(uint8_t*)0x7fff001fed4a = 0x4;
    *(uint8_t*)0x7fff001fed49 = 0x91;
    *(uint64_t*)0x7fff001fed48 = v3979;

    // 0x182267322: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xb7;
    *(uint8_t*)0x7fff001fed46 = 0xd2;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0x78;
    *(uint8_t*)0x7fff001fed43 = 0x7c;
    *(uint8_t*)0x7fff001fed42 = 0x78;
    *(uint8_t*)0x7fff001fed41 = 0x20;
    *(uint64_t*)0x7fff001fed40 = v4019;

    // 0x182267336: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xdb;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0x6e;
    *(uint64_t*)0x7fff001fed28 = v4040;

    // 0x18226736e: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x1821d352f = 0x0;
    *(uint8_t*)0x1821d352e = 0x0;
    *(uint8_t*)0x1821d352d = 0x0;
    *(uint8_t*)0x1821d352c = 0x0;
    *(uint8_t*)0x1821d352b = 0xdb;
    *(uint8_t*)0x1821d352a = 0xfb;
    *(uint8_t*)0x1821d3529 = 0x6e;
    *(uint64_t*)0x1821d3528 = v4117;

    // 0x1822673e2: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t273;
    *(uint8_t*)0x7fff001fed96 = t274;
    *(uint8_t*)0x7fff001fed95 = t275;
    *(uint8_t*)0x7fff001fed94 = t276;
    *(uint8_t*)0x7fff001fed93 = t277;
    *(uint8_t*)0x7fff001fed92 = t278;
    *(uint8_t*)0x7fff001fed91 = t279;
    *(uint64_t*)0x7fff001fed90 = v4272;

    // 0x18226743e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0x25;
    *(uint8_t*)0x7fff001feda5 = 0xd0;
    *(uint8_t*)0x7fff001feda4 = 0x8f;
    *(uint8_t*)0x7fff001feda3 = 0xae;
    *(uint8_t*)0x7fff001feda2 = 0x1c;
    *(uint8_t*)0x7fff001feda1 = 0xcd;
    *(uint64_t*)0x7fff001feda0 = v4381;

    // 0x1822674c3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x50fc0d983fda55fd;

    // 0x1822674d7: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x61;
    *(uint8_t*)0x7fff001fed7e = 0x73;
    *(uint8_t*)0x7fff001fed7d = 0x3d;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0x75;
    *(uint8_t*)0x7fff001fed7a = 0x76;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v4222;

    // 0x18226750d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x817cd1559f691055;

    // 0x182267542: mov dword ptr [rbp - 0x50], r11d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18226755c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x156ea5b7fcf8b1bd;

    // 0x182267565: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x182267616: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4937;

    // 0x182267624: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4961;

    // 0x18226763f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t280;
    *(uint8_t*)0x7fff001fedae = t281;
    *(uint8_t*)0x7fff001fedad = t282;
    *(uint8_t*)0x7fff001fedac = t283;
    *(uint8_t*)0x7fff001fedab = t284;
    *(uint8_t*)0x7fff001fedaa = t285;
    *(uint8_t*)0x7fff001feda9 = t286;
    *(uint64_t*)0x7fff001feda8 = v4993;

    // 0x182267688: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v5080;

    // 0x1822676a0: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5104;

    // 0x18226779a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xa0;

    // 0x1822677b3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5437;

    // 0x1822677ff: cmp rbx, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x182267836: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5591;

    // 0x182267844: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t295;
    *(uint8_t*)0x7fff001fed9e = t296;
    *(uint8_t*)0x7fff001fed9d = t297;
    *(uint8_t*)0x7fff001fed9c = t298;
    *(uint8_t*)0x7fff001fed9b = t299;
    *(uint8_t*)0x7fff001fed9a = t300;
    *(uint8_t*)0x7fff001fed99 = t301;
    *(uint64_t*)0x7fff001fed98 = v5622;

    // 0x18226792e: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5890;

    // 0x18226797b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4d7e4bd5142b353e;

    // 0x1822679b7: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x93;
    *(uint8_t*)0x7fff001fee1e = 0xb8;
    *(uint8_t*)0x7fff001fee1d = 0x8f;
    *(uint8_t*)0x7fff001fee1c = 0x39;
    *(uint8_t*)0x7fff001fee1b = 0x2b;
    *(uint8_t*)0x7fff001fee1a = 0xe9;
    *(uint8_t*)0x7fff001fee19 = 0x99;
    *(uint64_t*)0x7fff001fee18 = v6060;

    // 0x1822679f8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x29;
    *(uint8_t*)0x7fff001fee06 = 0x20;
    *(uint8_t*)0x7fff001fee05 = 0x10;
    *(uint8_t*)0x7fff001fee04 = 0xd;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0x21;
    *(uint8_t*)0x7fff001fee01 = 0xa3;
    *(uint64_t*)0x7fff001fee00 = v6154;

    // 0x182267a2d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x93;
    *(uint8_t*)0x7fff001fee16 = 0x52;
    *(uint8_t*)0x7fff001fee15 = 0xb8;
    *(uint8_t*)0x7fff001fee14 = 0xf2;
    *(uint8_t*)0x7fff001fee13 = 0xf2;
    *(uint8_t*)0x7fff001fee12 = 0xe6;
    *(uint8_t*)0x7fff001fee11 = 0x7d;
    *(uint64_t*)0x7fff001fee10 = v6214;

    // 0x182267a97: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6331;

    // 0x182267ab0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6348;

    // 0x182267abb: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0x20;
    *(uint8_t*)0x7fff001fee45 = 0x10;
    *(uint8_t*)0x7fff001fee44 = 0xd;
    *(uint8_t*)0x7fff001fee43 = 0x42;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0xa3;
    *(uint64_t*)0x7fff001fee40 = v6162;

    // 0x182267abf: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v6276;

    // 0x182267ad1: movzx ecx, bl
    *(bytes<0>*)<sym> = t309;
    *(bytes<0>*)<sym> = t310;

    // 0x182267ad4: and ecx, edx
    *(bytes<0>*)<sym> = t311;

    // 0x182267b40: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6545;

    // 0x182267b6e: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
    *(uint64_t*)0x7fff001fee90 = v6607;

    // 0x182267b9c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6646;

    // 0x182267bbb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6681;

    // 0x182267c2d: mov qword ptr [r12 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6869;

    // 0x182267ccc: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x36;
    *(uint8_t*)0x7fff001fefa2 = 0x40;
    *(uint8_t*)0x7fff001fefa1 = 0x26;
    *(uint64_t*)0x7fff001fefa0 = v7094;

    // 0x182267d4e: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x61;
    *(uint8_t*)0x7fff001fefae = 0x73;
    *(uint8_t*)0x7fff001fefad = 0x3d;
    *(uint8_t*)0x7fff001fefac = 0x16;
    *(uint8_t*)0x7fff001fefab = 0x75;
    *(uint8_t*)0x7fff001fefaa = 0x76;
    *(uint8_t*)0x7fff001fefa9 = 0x93;
    *(uint64_t*)0x7fff001fefa8 = v7285;

    // 0x182267e0e: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xdb;
    *(uint8_t*)0x7fff001fefca = 0xfb;
    *(uint8_t*)0x7fff001fefc9 = 0x6e;
    *(uint64_t*)0x7fff001fefc8 = v7505;

    // 0x182267e2a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t319;
    *(uint8_t*)0x7fff001fefde = t320;
    *(uint8_t*)0x7fff001fefdd = t321;
    *(uint8_t*)0x7fff001fefdc = t322;
    *(uint8_t*)0x7fff001fefdb = t323;
    *(uint8_t*)0x7fff001fefda = t324;
    *(uint8_t*)0x7fff001fefd9 = t325;
    *(uint64_t*)0x7fff001fefd8 = v7542;

    // 0x18221e00c: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x18221e011;

    // 0x18221e019: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x18221e01e;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t326;
    *(uint8_t*)0x7fff001feff6 = t327;
    *(uint8_t*)0x7fff001feff5 = t328;
    *(uint8_t*)0x7fff001feff4 = t329;
    *(uint8_t*)0x7fff001feff3 = t330;
    *(uint8_t*)0x7fff001feff2 = t331;
    *(uint8_t*)0x7fff001feff1 = t332;
    *(uint64_t*)0x7fff001feff0 = v7711;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t333;
    *(uint8_t*)0x7fff001fefee = t334;
    *(uint8_t*)0x7fff001fefed = t335;
    *(uint8_t*)0x7fff001fefec = t336;
    *(uint8_t*)0x7fff001fefeb = t337;
    *(uint8_t*)0x7fff001fefea = t338;
    *(uint8_t*)0x7fff001fefe9 = t339;
    *(uint64_t*)0x7fff001fefe8 = v7701;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t340;
    *(uint8_t*)0x7fff001fefe6 = t341;
    *(uint8_t*)0x7fff001fefe5 = t342;
    *(uint8_t*)0x7fff001fefe4 = t343;
    *(uint8_t*)0x7fff001fefe3 = t344;
    *(uint8_t*)0x7fff001fefe2 = t345;
    *(uint8_t*)0x7fff001fefe1 = t346;
    *(uint64_t*)0x7fff001fefe0 = v7667;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7723;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x141041451540231;
```
