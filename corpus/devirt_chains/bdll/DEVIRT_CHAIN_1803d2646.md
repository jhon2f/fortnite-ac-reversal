# Devirtualized pseudocode — chain bdll_1803d2646

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2646` |
| seed | `0x3842c584e2d906ff` |
| insns_emulated | `934` |
| expected_insns | `842` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 821 |
| raw mem_writes | 1158 |
| stmts after lifting | 1979 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 519 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xcf5f86e0baf57bc2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2846)
    t2 = (v3168 - v2923)
    t3 = (v2850 - v2992)
    t4 = (v3660 - v3687)
    t5 = (v3702 + v3694)
    t6 = (v3687 + v2992)
    t7 = (v4259 ^ v4255)
    t8 = (v4261 * v4255)
    t9 = (v4272 >> 0x3c)
   t10 = (v4281 >> 0x20)
   t11 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t12 = (v4290 ^ v4268)
   t13 = (v4306 ^ v4304)
   t14 = (v4308 * v4304)
   t15 = (v4319 >> 0x3c)
   t16 = (v4328 >> 0x20)
   t17 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t18 = (v4297 * v4255)
   t19 = (v4337 ^ v4315)
   t20 = (v4348 * v4304)
   t21 = (v4344 ^ v4355)
   t22 = (v4368 ^ v4366)
   t23 = (v4370 * v4366)
   t24 = (v4381 >> 0x3c)
   t25 = (v4390 >> 0x20)
   t26 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t27 = (v4406 ^ v4359)
   t28 = (v4399 ^ v4377)
   t29 = (v4426 * v4366)
   t30 = (v4433 ^ v4355)
   t31 = (v4444 ^ v4437)
   t32 = (v4468 ^ v4466)
   t33 = (v4470 * v4466)
   t34 = (v4481 >> 0x3c)
   t35 = (v4490 >> 0x20)
   t36 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t37 = (v4499 ^ v4477)
   t38 = (v4506 * v4466)
   t39 = (v4513 ^ v4355)
   t40 = (v4524 ^ v4517)
   t41 = (v4628 | v4408)
   t42 = (v4630 | v4533)
   t43 = concat(0x0, ((v4649 == 1) ? 0x1 : 0x0))
   t44 = (v4657 ^ v4655)
   t45 = (v4659 * v4655)
   t46 = (v4670 >> 0x3c)
   t47 = (v4679 >> 0x20)
   t48 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t49 = (v4688 ^ v4666)
   t50 = (v4728 * v4655)
   t51 = (v4735 ^ v4355)
   t52 = (v4775 + v4767)
   t53 = (v4801 ^ v4797)
   t54 = (v4803 * v4797)
   t55 = (v4814 >> 0x3c)
   t56 = (v4823 >> 0x20)
   t57 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t58 = (v4841 ^ v4839)
   t59 = (v4843 * v4839)
   t60 = (v4854 >> 0x3c)
   t61 = (v4863 >> 0x20)
   t62 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t63 = (v4832 ^ v4810)
   t64 = (v4879 * v4797)
   t65 = (v4872 ^ v4850)
   t66 = (v4890 * v4839)
   t67 = (v4886 ^ v4897)
   t68 = (v4908 ^ v4901)
   t69 = (v4919 ^ v4917)
   t70 = (v4921 * v4917)
   t71 = (v4932 >> 0x3c)
   t72 = (v4941 >> 0x20)
   t73 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t74 = (v4950 ^ v4928)
   t75 = (v4957 * v4917)
   t76 = (v4964 ^ v4897)
   t77 = (v4975 ^ v4968)
   t78 = (v4986 ^ v4984)
   t79 = (v4988 * v4984)
   t80 = (v4999 >> 0x3c)
   t81 = (v5008 >> 0x20)
   t82 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t83 = (v4977 | v4910)
   t84 = (v5017 ^ v4995)
   t85 = (v5031 * v4984)
   t86 = (v5038 ^ v4897)
   t87 = (v5049 ^ v5042)
   t88 = (v5051 | v5024)
   t89 = concat(0x0, ((v5103 == 1) ? 0x1 : 0x0))
   t90 = (v5129 ^ v5127)
   t91 = (v5131 * v5127)
   t92 = (v5142 >> 0x3c)
   t93 = (v5162 >> 0x20)
   t94 = (v5164 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t95 = (v5171 ^ v5138)
   t96 = (v5178 * v5127)
   t97 = (v5185 ^ v4897)
   t98 = (v5225 + v5217)
   t99 = (v5915 | v4446)
  t100 = (v5924 - v5926)
  t101 = (v5917 | v4408)
  t102 = concat(0x0, ((v5963 == 0) ? 0x1 : 0x0))
  t103 = concat(0x0, (((v5963 == 0) ? 0x1 : 0x0) | 0x1))
  t104 = zext<?>(v6030)
  t105 = (v6095 - v5926)
  t106 = (v6144 - v6146)
  t107 = (v6148 + v6156)
  t108 = (v6205 - v6333)
  t109 = (v6343 + v6335)
  t110 = (v6521 - v6523)
  t111 = (v6633 - v6537)
  t112 = (v6728 - v6726)
  t113 = (v6824 - v6822)
  t114 = (v6834 + v6826)
  t115 = (v6848 - v6822)
  t116 = (v6868 + v6866)
  t117 = (v7171 * v7169)
  t118 = (v7177 >> 0x20)
  t119 = (v7186 >> 0x3c)
  t120 = (v7179 >> (zext<64>(extract<7:0>(v7188)) & 0x3f))
  t121 = (v7195 ^ v7173)
  t122 = (v7202 * v7169)
  t123 = (v7209 ^ v7167)
  t124 = (v7220 * v7213)
  t125 = (v7226 ^ v7222)
  t126 = (v7213 * v7243)
  t127 = (v7249 ^ v7245)
  t128 = (v7268 * v7165)
  t129 = extract<127:64>((zext<?>(v7268) * 0x77b6c442))
  t130 = extract<63:0>(bvudiv(concat(v7271, v7270), 0x0))
  t131 = extract<63:0>(bvurem(concat(v7271, v7270), 0x0))
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2805)
  t217 = extract<55:48>(v2805)
  t218 = extract<47:40>(v2805)
  t219 = extract<39:32>(v2805)
  t220 = extract<31:24>(v2805)
  t221 = extract<23:16>(v2805)
  t222 = extract<15:8>(v2805)
  t223 = extract<63:56>(v2818)
  t224 = extract<55:48>(v2818)
  t225 = extract<47:40>(v2818)
  t226 = extract<39:32>(v2818)
  t227 = extract<31:24>(v2818)
  t228 = extract<23:16>(v2818)
  t229 = extract<15:8>(v2818)
  t230 = extract<63:56>(v2833)
  t231 = extract<55:48>(v2833)
  t232 = extract<47:40>(v2833)
  t233 = extract<39:32>(v2833)
  t234 = extract<31:24>(v2833)
  t235 = extract<23:16>(v2833)
  t236 = extract<15:8>(v2833)
  t237 = extract<63:56>(v2846)
  t238 = extract<55:48>(v2846)
  t239 = extract<47:40>(v2846)
  t240 = extract<39:32>(v2846)
  t241 = extract<31:24>(v2846)
  t242 = extract<23:16>(v2846)
  t243 = extract<15:8>(v2846)
  t244 = extract<63:56>(v2904)
  t245 = extract<55:48>(v2904)
  t246 = extract<47:40>(v2904)
  t247 = extract<39:32>(v2904)
  t248 = extract<31:24>(v2904)
  t249 = extract<23:16>(v2904)
  t250 = extract<15:8>(v2904)
  t251 = extract<63:56>(v2925)
  t252 = extract<55:48>(v2925)
  t253 = extract<47:40>(v2925)
  t254 = extract<39:32>(v2925)
  t255 = extract<31:24>(v2925)
  t256 = extract<23:16>(v2925)
  t257 = extract<15:8>(v2925)
  t258 = extract<63:56>(v2951)
  t259 = extract<55:48>(v2951)
  t260 = extract<47:40>(v2951)
  t261 = extract<39:32>(v2951)
  t262 = extract<31:24>(v2951)
  t263 = extract<23:16>(v2951)
  t264 = extract<15:8>(v2951)
  t265 = extract<63:56>(v2964)
  t266 = extract<55:48>(v2964)
  t267 = extract<47:40>(v2964)
  t268 = extract<39:32>(v2964)
  t269 = extract<31:24>(v2964)
  t270 = extract<23:16>(v2964)
  t271 = extract<15:8>(v2964)
  t272 = extract<63:56>(v2977)
  t273 = extract<55:48>(v2977)
  t274 = extract<47:40>(v2977)
  t275 = extract<39:32>(v2977)
  t276 = extract<31:24>(v2977)
  t277 = extract<23:16>(v2977)
  t278 = extract<15:8>(v2977)
  t279 = extract<63:56>(v2923)
  t280 = extract<55:48>(v2923)
  t281 = extract<47:40>(v2923)
  t282 = extract<39:32>(v2923)
  t283 = extract<31:24>(v2923)
  t284 = extract<23:16>(v2923)
  t285 = extract<15:8>(v2923)
  t286 = extract<63:56>(v2992)
  t287 = extract<55:48>(v2992)
  t288 = extract<47:40>(v2992)
  t289 = extract<39:32>(v2992)
  t290 = extract<31:24>(v2992)
  t291 = extract<23:16>(v2992)
  t292 = extract<15:8>(v2992)
  t293 = extract<63:56>(v3724)
  t294 = extract<55:48>(v3724)
  t295 = extract<47:40>(v3724)
  t296 = extract<39:32>(v3724)
  t297 = extract<31:24>(v3724)
  t298 = extract<23:16>(v3724)
  t299 = extract<15:8>(v3724)
  t300 = extract<63:56>(v4408)
  t301 = extract<55:48>(v4408)
  t302 = extract<47:40>(v4408)
  t303 = extract<39:32>(v4408)
  t304 = extract<31:24>(v4408)
  t305 = extract<23:16>(v4408)
  t306 = extract<15:8>(v4408)
  t307 = extract<63:56>(v4446)
  t308 = extract<55:48>(v4446)
  t309 = extract<47:40>(v4446)
  t310 = extract<39:32>(v4446)
  t311 = extract<31:24>(v4446)
  t312 = extract<23:16>(v4446)
  t313 = extract<15:8>(v4446)
  t314 = extract<63:56>(v4526)
  t315 = extract<55:48>(v4526)
  t316 = extract<47:40>(v4526)
  t317 = extract<39:32>(v4526)
  t318 = extract<31:24>(v4526)
  t319 = extract<23:16>(v4526)
  t320 = extract<15:8>(v4526)
  t321 = extract<63:56>(v4739)
  t322 = extract<55:48>(v4739)
  t323 = extract<47:40>(v4739)
  t324 = extract<39:32>(v4739)
  t325 = extract<31:24>(v4739)
  t326 = extract<23:16>(v4739)
  t327 = extract<15:8>(v4739)
  t328 = extract<63:56>(v5189)
  t329 = extract<55:48>(v5189)
  t330 = extract<47:40>(v5189)
  t331 = extract<39:32>(v5189)
  t332 = extract<31:24>(v5189)
  t333 = extract<23:16>(v5189)
  t334 = extract<15:8>(v5189)
  t335 = (((v5963 == 0) ? 0x1 : 0x0) | 0x1)
  t336 = zext<?>(v6029)
  t337 = extract<63:56>(v6125)
  t338 = extract<55:48>(v6125)
  t339 = extract<47:40>(v6125)
  t340 = extract<39:32>(v6125)
  t341 = extract<31:24>(v6125)
  t342 = extract<23:16>(v6125)
  t343 = extract<15:8>(v6125)
  t344 = extract<63:56>(v6357)
  t345 = extract<55:48>(v6357)
  t346 = extract<47:40>(v6357)
  t347 = extract<39:32>(v6357)
  t348 = extract<31:24>(v6357)
  t349 = extract<23:16>(v6357)
  t350 = extract<15:8>(v6357)
  t351 = extract<63:56>(v6742)
  t352 = extract<55:48>(v6742)
  t353 = extract<47:40>(v6742)
  t354 = extract<39:32>(v6742)
  t355 = extract<31:24>(v6742)
  t356 = extract<23:16>(v6742)
  t357 = extract<15:8>(v6742)
  t358 = extract<63:56>(v7093)
  t359 = extract<55:48>(v7093)
  t360 = extract<47:40>(v7093)
  t361 = extract<39:32>(v7093)
  t362 = extract<31:24>(v7093)
  t363 = extract<23:16>(v7093)
  t364 = extract<15:8>(v7093)
  t365 = extract<63:56>(v7051)
  t366 = extract<55:48>(v7051)
  t367 = extract<47:40>(v7051)
  t368 = extract<39:32>(v7051)
  t369 = extract<31:24>(v7051)
  t370 = extract<23:16>(v7051)
  t371 = extract<15:8>(v7051)
  t372 = extract<63:56>(v7085)
  t373 = extract<55:48>(v7085)
  t374 = extract<47:40>(v7085)
  t375 = extract<39:32>(v7085)
  t376 = extract<31:24>(v7085)
  t377 = extract<23:16>(v7085)
  t378 = extract<15:8>(v7085)
  t379 = (v7079 & v7228)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808fb7bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ad502a: mov rbp, rsp
    rbp = v2770;

    // 0x180ad5034: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ad503f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ad504b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ad5054: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180ad5059: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ad5065: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180ad506d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180ad507c: mov rax, rcx
    rax = v2850;

    // 0x180ad507f: sub rax, rdi
    rax = t1;

    // 0x180ad50a9: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ad50bf: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x180ad50c7: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180ad50d3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ad50e2: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180ad50f1: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180ad5100: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ad510f: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180ad5117: mov r14, qword ptr [r12 + 0x178]
    r14 = v2057;

    // 0x180ad512b: mov rdi, rsi
    rdi = v2994;

    // 0x180ad513c: mov r8, rdi
    r8 = v3031;

    // 0x180ad5143: or rax, r8
    rax = v2998;

    // 0x180ad516e: or rsi, r8
    rsi = v3095;

    // 0x180ad518e: mov rax, rcx
    rax = v2850;

    // 0x180ad519c: mov rax, rcx
    rax = v2850;

    // 0x180ad51a6: sub rax, r10
    rax = t2;

    // 0x180ad51e9: mov rsi, rcx
    rsi = v2850;

    // 0x180ad5200: add rdi, rax
    rdi = v3254;

    // 0x180ad528b: add r8, rax
    r8 = v3350;

    // 0x180ad52af: mov rbx, rdi
    rbx = v3419;

    // 0x180ad52da: sub rax, rsi
    rax = v3501;

    // 0x180ad52f4: add r8, rsi
    r8 = v3527;

    // 0x180ad52ff: add r8, rdi
    r8 = v3546;

    // 0x180ad530f: mov rax, r13
    rax = v2990;

    // 0x180ad5333: add rax, rdi
    rax = v3608;

    // 0x180ad533a: mov rsi, r9
    rsi = v2831;

    // 0x180ad5344: sub rcx, r14
    rcx = t3;

    // 0x180ad5347: mov rax, rdx
    rax = v2917;

    // 0x180ad535f: sub rcx, rax
    rcx = t4;

    // 0x180ad536c: add rdi, rcx
    rdi = t5;

    // 0x180ad5373: add rax, r14
    rax = t6;

    // 0x180ad5376: add rax, rdi
    rax = v3716;

    // 0x180ad53ae: sub rcx, rdi
    rcx = v3779;

    // 0x180ad53c2: add r14, rdi
    r14 = v3787;

    // 0x180ad53cf: mov rdi, r13
    rdi = v2990;

    // 0x180ad53d2: xor rdi, rsi
    rdi = v3821;

    // 0x180ad53d9: mov rcx, rdi
    rcx = v3832;

    // 0x180ad53e0: mov r9, rdi
    r9 = v3832;

    // 0x180ad53ed: mov rbx, r9
    rbx = v3861;

    // 0x180ad53fa: mov r10, r13
    r10 = v2990;

    // 0x180ad53fd: xor r10, r9
    r10 = v3870;

    // 0x180ad5404: mov rcx, r10
    rcx = v3881;

    // 0x180ad540b: mov rdi, r10
    rdi = v3881;

    // 0x180ad542a: mov r9, r13
    r9 = v2990;

    // 0x180ad542d: xor r9, rsi
    r9 = v3925;

    // 0x180ad5434: mov rcx, r9
    rcx = v3936;

    // 0x180ad543b: mov r10, r9
    r10 = v3936;

    // 0x180ad544c: lea rax, [r14 + rbp]
    rax = v2782;

    // 0x180ad54a1: mov r10, r13
    r10 = v2990;

    // 0x180ad54a8: xor r10, r9
    r10 = v4074;

    // 0x180ad54af: mov rcx, r10
    rcx = v4096;

    // 0x180ad54b6: mov r14, r10
    r14 = v4096;

    // 0x180ad54ee: mov r10, r13
    r10 = v2990;

    // 0x180ad54f1: xor r10, r9
    r10 = v4171;

    // 0x180ad54f8: mov rcx, r10
    rcx = v4182;

    // 0x180ad54ff: mov rbx, r10
    rbx = v4182;

    // 0x180ad5535: mov r15, qword ptr [rbp - 0x28]
    r15 = v2925;

    // 0x180ad5539: mov rdi, r15
    rdi = v4257;

    // 0x180ad553c: xor rdi, r10
    rdi = t7;

    // 0x180ad553f: imul rdi, r10
    rdi = t8;

    // 0x180ad5543: mov rcx, rdi
    rcx = v4268;

    // 0x180ad5546: shr rcx, 0x3c
    rcx = t9;

    // 0x180ad554a: mov r9, rdi
    r9 = v4268;

    // 0x180ad554d: shr r9, 0x20
    r9 = t10;

    // 0x180ad5551: shr r9, cl
    r9 = t11;

    // 0x180ad5554: xor r9, rdi
    r9 = t12;

    // 0x180ad5561: mov r14, r15
    r14 = v4257;

    // 0x180ad5564: xor r14, rbx
    r14 = t13;

    // 0x180ad5567: imul r14, rbx
    r14 = t14;

    // 0x180ad556b: mov rcx, r14
    rcx = v4315;

    // 0x180ad556e: shr rcx, 0x3c
    rcx = t15;

    // 0x180ad5572: mov rdi, r14
    rdi = v4315;

    // 0x180ad5575: shr rdi, 0x20
    rdi = t16;

    // 0x180ad5579: shr rdi, cl
    rdi = t17;

    // 0x180ad557c: imul r9, r10
    r9 = t18;

    // 0x180ad5580: xor rdi, r14
    rdi = t19;

    // 0x180ad5583: imul rdi, rbx
    rdi = t20;

    // 0x180ad5587: xor r9, rdi
    r9 = t21;

    // 0x180ad5594: mov rbx, r15
    rbx = v4257;

    // 0x180ad5597: xor rbx, r10
    rbx = t22;

    // 0x180ad559a: imul rbx, r10
    rbx = t23;

    // 0x180ad559e: mov rcx, rbx
    rcx = v4377;

    // 0x180ad55a1: shr rcx, 0x3c
    rcx = t24;

    // 0x180ad55a5: mov r14, rbx
    r14 = v4377;

    // 0x180ad55a8: shr r14, 0x20
    r14 = t25;

    // 0x180ad55ac: shr r14, cl
    r14 = t26;

    // 0x180ad55b9: xor rax, r9
    rax = t27;

    // 0x180ad55c3: xor r14, rbx
    r14 = t28;

    // 0x180ad55c6: imul r14, r10
    r14 = t29;

    // 0x180ad55ca: xor r14, rdi
    r14 = t30;

    // 0x180ad55d7: xor rcx, r14
    rcx = t31;

    // 0x180ad55da: mov r14, rcx
    r14 = v4446;

    // 0x180ad55ee: mov r10, r15
    r10 = v4257;

    // 0x180ad55f1: xor r10, r9
    r10 = t32;

    // 0x180ad55f4: imul r10, r9
    r10 = t33;

    // 0x180ad55f8: mov rcx, r10
    rcx = v4477;

    // 0x180ad55fb: shr rcx, 0x3c
    rcx = t34;

    // 0x180ad55ff: mov rbx, r10
    rbx = v4477;

    // 0x180ad5602: shr rbx, 0x20
    rbx = t35;

    // 0x180ad5606: shr rbx, cl
    rbx = t36;

    // 0x180ad5609: xor rbx, r10
    rbx = t37;

    // 0x180ad560c: imul rbx, r9
    rbx = t38;

    // 0x180ad5610: xor rbx, rdi
    rbx = t39;

    // 0x180ad561d: xor rcx, rbx
    rcx = t40;

    // 0x180ad5620: mov rbx, rcx
    rbx = v4526;

    // 0x180ad565b: sub r9, rsi
    r9 = v4614;

    // 0x180ad5662: mov rcx, r14
    rcx = v4453;

    // 0x180ad5665: or rcx, rax
    rcx = t41;

    // 0x180ad566b: or rcx, rbx
    rcx = t42;

    // 0x180ad566e: sete r10b
    r10 = t43;

    // 0x180ad5672: mov r11, r10
    r11 = v4651;

    // 0x180ad567f: mov rbx, r15
    rbx = v4257;

    // 0x180ad5682: xor rbx, r10
    rbx = t44;

    // 0x180ad5685: imul rbx, r10
    rbx = t45;

    // 0x180ad5689: mov rcx, rbx
    rcx = v4666;

    // 0x180ad568c: shr rcx, 0x3c
    rcx = t46;

    // 0x180ad5690: mov r14, rbx
    r14 = v4666;

    // 0x180ad5693: shr r14, 0x20
    r14 = t47;

    // 0x180ad5697: shr r14, cl
    r14 = t48;

    // 0x180ad56a4: mov rax, qword ptr [rbp - 0x18]
    rax = v3620;

    // 0x180ad56b3: xor r14, rbx
    r14 = t49;

    // 0x180ad56b6: imul r14, r10
    r14 = t50;

    // 0x180ad56ba: xor r14, rdi
    r14 = t51;

    // 0x180ad56c4: add r9, rsi
    r9 = v4566;

    // 0x180ad56c7: mov rax, r14
    rax = v4739;

    // 0x180ad56ca: sub rax, r9
    rax = v4765;

    // 0x180ad56d7: add rbx, rax
    rbx = t52;

    // 0x180ad56de: add rbx, r9
    rbx = v4757;

    // 0x180ad56eb: mov r13, r15
    r13 = v4257;

    // 0x180ad56ee: mov r8, r15
    r8 = v4257;

    // 0x180ad56f1: xor r8, rdx
    r8 = t53;

    // 0x180ad56f4: imul r8, rdx
    r8 = t54;

    // 0x180ad56f8: mov rcx, r8
    rcx = v4810;

    // 0x180ad56fb: shr rcx, 0x3c
    rcx = t55;

    // 0x180ad56ff: mov rsi, r8
    rsi = v4810;

    // 0x180ad5702: shr rsi, 0x20
    rsi = t56;

    // 0x180ad5706: shr rsi, cl
    rsi = t57;

    // 0x180ad5713: mov r10, r15
    r10 = v4257;

    // 0x180ad5716: xor r10, r9
    r10 = t58;

    // 0x180ad5719: imul r10, r9
    r10 = t59;

    // 0x180ad571d: mov rcx, r10
    rcx = v4850;

    // 0x180ad5720: shr rcx, 0x3c
    rcx = t60;

    // 0x180ad5724: mov rax, r10
    rax = v4850;

    // 0x180ad5727: shr rax, 0x20
    rax = t61;

    // 0x180ad572b: shr rax, cl
    rax = t62;

    // 0x180ad572e: xor rsi, r8
    rsi = t63;

    // 0x180ad5731: imul rsi, rdx
    rsi = t64;

    // 0x180ad5735: xor rax, r10
    rax = t65;

    // 0x180ad5738: imul rax, r9
    rax = t66;

    // 0x180ad573c: xor rsi, rax
    rsi = t67;

    // 0x180ad5749: xor rdx, rsi
    rdx = t68;

    // 0x180ad5756: mov r8, r15
    r8 = v4257;

    // 0x180ad5759: xor r8, rsi
    r8 = t69;

    // 0x180ad575c: imul r8, rsi
    r8 = t70;

    // 0x180ad5760: mov rcx, r8
    rcx = v4928;

    // 0x180ad5763: shr rcx, 0x3c
    rcx = t71;

    // 0x180ad5767: mov r9, r8
    r9 = v4928;

    // 0x180ad576a: shr r9, 0x20
    r9 = t72;

    // 0x180ad576e: shr r9, cl
    r9 = t73;

    // 0x180ad5771: xor r9, r8
    r9 = t74;

    // 0x180ad5774: imul r9, rsi
    r9 = t75;

    // 0x180ad5778: xor r9, rax
    r9 = t76;

    // 0x180ad5785: xor r8, r9
    r8 = t77;

    // 0x180ad5792: mov r9, r15
    r9 = v4257;

    // 0x180ad5795: xor r9, rsi
    r9 = t78;

    // 0x180ad5798: imul r9, rsi
    r9 = t79;

    // 0x180ad579c: mov rcx, r9
    rcx = v4995;

    // 0x180ad579f: shr rcx, 0x3c
    rcx = t80;

    // 0x180ad57a3: mov r10, r9
    r10 = v4995;

    // 0x180ad57a6: shr r10, 0x20
    r10 = t81;

    // 0x180ad57aa: shr r10, cl
    r10 = t82;

    // 0x180ad57ad: or r8, rdx
    r8 = t83;

    // 0x180ad57b0: xor r10, r9
    r10 = t84;

    // 0x180ad57b3: imul r10, rsi
    r10 = t85;

    // 0x180ad57b7: xor r10, rax
    r10 = t86;

    // 0x180ad57c4: xor rcx, r10
    rcx = t87;

    // 0x180ad57c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3419;

    // 0x180ad57cd: mov r15, qword ptr [rbp - 0x60]
    r15 = v2848;

    // 0x180ad57de: sub r11, rbx
    r11 = v5071;

    // 0x180ad57ec: or rcx, r8
    rcx = t88;

    // 0x180ad57f4: sete cl
    rcx = t89;

    // 0x180ad5807: mov r8, r13
    r8 = v4799;

    // 0x180ad580a: xor r8, rdx
    r8 = t90;

    // 0x180ad580d: imul r8, rdx
    r8 = t91;

    // 0x180ad5811: mov rcx, r8
    rcx = v5138;

    // 0x180ad5814: shr rcx, 0x3c
    rcx = t92;

    // 0x180ad581c: mov rsi, r8
    rsi = v5138;

    // 0x180ad581f: shr rsi, 0x20
    rsi = t93;

    // 0x180ad5823: shr rsi, cl
    rsi = t94;

    // 0x180ad5826: xor rsi, r8
    rsi = t95;

    // 0x180ad5829: imul rsi, rdx
    rsi = t96;

    // 0x180ad582d: xor rsi, rax
    rsi = t97;

    // 0x180ad5837: mov rax, rsi
    rax = v5189;

    // 0x180ad583a: sub rax, rbx
    rax = v5207;

    // 0x180ad583d: sub rax, r11
    rax = v5209;

    // 0x180ad584a: add r10, rax
    r10 = t98;

    // 0x180ad5857: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2990;

    // 0x180ad585b: mov r14, rdi
    r14 = v5237;

    // 0x180ad585e: xor r14, r9
    r14 = v5235;

    // 0x180ad5865: mov rcx, r14
    rcx = v5248;

    // 0x180ad586c: mov r8, r14
    r8 = v5248;

    // 0x180ad5880: mov rax, rdi
    rax = v5237;

    // 0x180ad5883: xor rax, r13
    rax = v5277;

    // 0x180ad588a: mov rcx, rax
    rcx = v5288;

    // 0x180ad5891: mov rdx, rax
    rdx = v5288;

    // 0x180ad58c3: mov r8, rdi
    r8 = v5237;

    // 0x180ad58c6: xor r8, rax
    r8 = v5355;

    // 0x180ad58cd: mov rcx, r8
    rcx = v5366;

    // 0x180ad58d4: mov r14, r8
    r14 = v5366;

    // 0x180ad58fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3490;

    // 0x180ad5908: add r8, rbx
    r8 = v4789;

    // 0x180ad5915: sub r14, r8
    r14 = v5447;

    // 0x180ad593b: mov rax, rdi
    rax = v5237;

    // 0x180ad593e: mov r15, rdi
    r15 = v5237;

    // 0x180ad5941: xor rax, rsi
    rax = v5490;

    // 0x180ad5948: mov rcx, rax
    rcx = v5503;

    // 0x180ad594f: mov r9, rax
    r9 = v5503;

    // 0x180ad5970: mov rax, qword ptr [rbp - 0x50]
    rax = v3670;

    // 0x180ad5974: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2992;

    // 0x180ad5978: mov rax, qword ptr [rax + rcx]
    rax = v3215;

    // 0x180ad598a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3724;

    // 0x180ad59a0: mov rdi, rcx
    rdi = v5589;

    // 0x180ad59ad: mov rsi, r15
    rsi = v5494;

    // 0x180ad59b0: xor rsi, rax
    rsi = v5598;

    // 0x180ad59b7: mov rcx, rsi
    rcx = v5609;

    // 0x180ad59be: mov r13, rsi
    r13 = v5609;

    // 0x180ad59d2: sub r13, rbx
    r13 = v5649;

    // 0x180ad59d5: sub r13, r11
    r13 = v5656;

    // 0x180ad59d8: sub r13, r10
    r13 = v5664;

    // 0x180ad59db: sub r13, r14
    r13 = v5672;

    // 0x180ad59eb: add r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x180ad59f2: add r8, r14
    r8 = v5698;

    // 0x180ad5a02: mov r14, rdi
    r14 = v5596;

    // 0x180ad5a0d: add r10, rax
    r10 = v5716;

    // 0x180ad5a14: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x180ad5a18: sub rcx, r9
    rcx = v5760;

    // 0x180ad5a1b: mov r11, qword ptr [rbp - 0x98]
    r11 = v4548;

    // 0x180ad5a22: mov rax, r11
    rax = v5770;

    // 0x180ad5a29: add r9, rax
    r9 = v5774;

    // 0x180ad5a2c: mov r13, qword ptr [rbp - 0x18]
    r13 = v4710;

    // 0x180ad5a30: or r13, qword ptr [rbp - 0x20]
    r13 = v4596;

    // 0x180ad5a38: or r13, qword ptr [rbp - 0x78]
    r13 = v5081;

    // 0x180ad5a3c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2925;

    // 0x180ad5a40: sub r15, r9
    r15 = v5813;

    // 0x180ad5a4b: add rax, r15
    rax = v5823;

    // 0x180ad5a4e: sub rcx, rax
    rcx = v5762;

    // 0x180ad5a51: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2964;

    // 0x180ad5a58: sub rdx, r9
    rdx = v5854;

    // 0x180ad5a5f: sub rdx, r15
    rdx = v5856;

    // 0x180ad5a62: mov r9, qword ptr [rbp - 0x10]
    r9 = v5109;

    // 0x180ad5a6a: add rax, rcx
    rax = v5876;

    // 0x180ad5a6d: sub rdx, rcx
    rdx = v5866;

    // 0x180ad5a70: or r14, r12
    r14 = v5457;

    // 0x180ad5a77: add rdx, rax
    rdx = v5880;

    // 0x180ad5a7a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4526;

    // 0x180ad5a81: or rsi, qword ptr [rbp - 0xa8]
    rsi = t99;

    // 0x180ad5a88: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2833;

    // 0x180ad5a8f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2977;

    // 0x180ad5a96: sub rdi, r8
    rdi = t100;

    // 0x180ad5aa9: or rsi, qword ptr [rbp - 0xb0]
    rsi = t101;

    // 0x180ad5ab0: mov rax, qword ptr [rbp - 0xc8]
    rax = v3978;

    // 0x180ad5ab7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4005;

    // 0x180ad5ac1: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x180ad5ace: setne dl
    rdx = t102;

    // 0x180ad5ae0: or dl, bl
    rdx = t103;

    // 0x180ad5ae2: movzx edx, dl
    rdx = t104;

    // 0x180ad5aea: mov rbx, r9
    rbx = v5874;

    // 0x180ad5afb: mov r9, qword ptr [rbp - 0x60]
    r9 = v2848;

    // 0x180ad5b0c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2938;

    // 0x180ad5b1d: mov rdx, rsi
    rdx = v6076;

    // 0x180ad5b20: sub rdx, r8
    rdx = t105;

    // 0x180ad5b23: sub rdx, rcx
    rdx = v6097;

    // 0x180ad5b2a: add rdx, rcx
    rdx = v6049;

    // 0x180ad5b2d: add rdx, r8
    rdx = v5926;

    // 0x180ad5b35: mov r8, qword ptr [rbp - 0x118]
    r8 = v2904;

    // 0x180ad5b3c: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3296;

    // 0x180ad5b43: sub r8, r15
    r8 = t106;

    // 0x180ad5b50: add r8, rdx
    r8 = t107;

    // 0x180ad5b53: mov rcx, r11
    rcx = v5770;

    // 0x180ad5b5a: add r15, rcx
    r15 = v6146;

    // 0x180ad5b73: mov rsi, rdx
    rsi = v6205;

    // 0x180ad5b7d: sub r8, rcx
    r8 = v6158;

    // 0x180ad5b80: sub r8, rax
    r8 = v6227;

    // 0x180ad5b87: mov r9, rbx
    r9 = v6047;

    // 0x180ad5b8a: sub rsi, rax
    rsi = v6215;

    // 0x180ad5b8d: sub rsi, r8
    rsi = v6249;

    // 0x180ad5b9d: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3316;

    // 0x180ad5ba4: add rcx, rax
    rcx = v6275;

    // 0x180ad5ba7: add rcx, r8
    rcx = v6283;

    // 0x180ad5bb2: add rcx, rdi
    rcx = v6291;

    // 0x180ad5bbd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2923;

    // 0x180ad5bc4: sub rdx, rcx
    rdx = t108;

    // 0x180ad5bd1: add rax, rdx
    rax = t109;

    // 0x180ad5bd8: add rax, rcx
    rax = v6333;

    // 0x180ad5bed: mov r10, r11
    r10 = v5770;

    // 0x180ad5bfe: add rax, rdi
    rax = v6384;

    // 0x180ad5c0a: sub rdi, rax
    rdi = v6380;

    // 0x180ad5c17: add r12, rdi
    r12 = v6417;

    // 0x180ad5c1f: sub rdi, r12
    rdi = v6409;

    // 0x180ad5c2c: add r15, rdi
    r15 = v6439;

    // 0x180ad5c2f: mov r14, qword ptr [rbp - 0x78]
    r14 = v5081;

    // 0x180ad5c37: sub rdi, r15
    rdi = v6431;

    // 0x180ad5c44: add rbx, rdi
    rbx = v6463;

    // 0x180ad5c4b: sub rdi, rbx
    rdi = v6455;

    // 0x180ad5c58: add r11, rdi
    r11 = v6485;

    // 0x180ad5c5b: mov r13, qword ptr [rbp - 0x90]
    r13 = v5457;

    // 0x180ad5c66: or r13, r9
    r13 = v6247;

    // 0x180ad5c69: or r13, r10
    r13 = v6378;

    // 0x180ad5c7a: mov r9, qword ptr [rbp - 0x138]
    r9 = v2951;

    // 0x180ad5c81: mov r8, qword ptr [rbp - 0x50]
    r8 = v5564;

    // 0x180ad5c85: sub r9, r8
    r9 = t110;

    // 0x180ad5c8c: add r8, r10
    r8 = v6523;

    // 0x180ad5c99: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2848;

    // 0x180ad5cc5: sub rcx, rax
    rcx = v6587;

    // 0x180ad5cd9: add r10, rax
    r10 = v6574;

    // 0x180ad5cdc: sub r9, r10
    r9 = v6525;

    // 0x180ad5cdf: mov r10, qword ptr [rbp - 0x148]
    r10 = v2805;

    // 0x180ad5ce6: sub r10, r8
    r10 = t111;

    // 0x180ad5ce9: lea rcx, [r8 + rax]
    rcx = v6537;

    // 0x180ad5ced: sub r10, rax
    r10 = v6635;

    // 0x180ad5cf0: add rcx, rdx
    rcx = v6643;

    // 0x180ad5cf3: sub r9, rdx
    r9 = v6625;

    // 0x180ad5cf6: sub r10, rdx
    r10 = v6645;

    // 0x180ad5cf9: mov r14, qword ptr [rbp - 0x10]
    r14 = v5109;

    // 0x180ad5d01: add rcx, r9
    rcx = v6653;

    // 0x180ad5d04: sub r10, r9
    r10 = v6669;

    // 0x180ad5d07: mov r8, qword ptr [rbp - 0x28]
    r8 = v5896;

    // 0x180ad5d0f: add r10, rcx
    r10 = v6683;

    // 0x180ad5d12: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x180ad5d1d: mov rax, qword ptr [rbp - 0x140]
    rax = v2846;

    // 0x180ad5d24: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6076;

    // 0x180ad5d28: sub rdx, rax
    rdx = t112;

    // 0x180ad5d2f: add rdx, rax
    rdx = v6726;

    // 0x180ad5d39: mov r10, rcx
    r10 = v6713;

    // 0x180ad5d3c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2990;

    // 0x180ad5d54: or r13, qword ptr [rbp - 0x38]
    r13 = v5806;

    // 0x180ad5d58: mov r9, qword ptr [rbp - 0x40]
    r9 = v5596;

    // 0x180ad5d5c: or r13, r9
    r13 = v6790;

    // 0x180ad5d63: add r13, qword ptr [rbp - 0x130]
    r13 = v3215;

    // 0x180ad5d71: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4020;

    // 0x180ad5d78: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4739;

    // 0x180ad5d7f: sub rcx, rdx
    rcx = t113;

    // 0x180ad5d8c: add rax, rcx
    rax = t114;

    // 0x180ad5d94: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5189;

    // 0x180ad5d9b: sub rcx, rdx
    rcx = t115;

    // 0x180ad5d9e: sub rcx, rax
    rcx = v6850;

    // 0x180ad5da1: mov r8, rcx
    r8 = v6858;

    // 0x180ad5dae: add rcx, r8
    rcx = t116;

    // 0x180ad5dbc: add rdx, rax
    rdx = v6882;

    // 0x180ad5dcc: add rax, rcx
    rax = v6900;

    // 0x180ad5dd6: sub rdi, r11
    rdi = v6477;

    // 0x180ad5de3: add rax, rdi
    rax = v6935;

    // 0x180ad5dea: add rsi, qword ptr [rbp - 0x120]
    rsi = v2831;

    // 0x180ad5df1: add rsi, qword ptr [rbp - 0x20]
    rsi = v6949;

    // 0x180ad5df5: add rsi, r12
    rsi = v6957;

    // 0x180ad5df8: add rsi, r15
    rsi = v6965;

    // 0x180ad5dfb: add rsi, rbx
    rsi = v6973;

    // 0x180ad5dfe: add rsi, r11
    rsi = v6981;

    // 0x180ad5e01: add rsi, rax
    rsi = v6989;

    // 0x180ad5e15: mov r12, r10
    r12 = v6761;

    // 0x180ad5e1f: pop rbp
    rbp = v2057;

    // 0x1803edb0b: mov rsp, r12
    rsp = v7023;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5907;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6125;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6314;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6357;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6705;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6742;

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
    rax = v6803;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7067;

    // 0x18014a178: mov rax, rcx
    rax = v7065;

    // 0x18014a185: mov rsi, rcx
    rsi = v7065;

    // 0x18014a188: imul rsi, r11
    rsi = t117;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7173;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t118;

    // 0x18014a193: mov rcx, rsi
    rcx = v7173;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t119;

    // 0x18014a19a: shr rdx, cl
    rdx = t120;

    // 0x18014a19d: xor rdx, rsi
    rdx = t121;

    // 0x18014a1a0: imul rdx, r11
    rdx = t122;

    // 0x18014a1a4: xor rdx, rax
    rdx = t123;

    // 0x18014a1b1: imul rax, rdx
    rax = t124;

    // 0x18014a1bf: xor rcx, rax
    rcx = t125;

    // 0x18014a1d1: imul rdx, rax
    rdx = t126;

    // 0x18014a1df: xor rsi, rdx
    rsi = t127;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7228;

    // 0x18014a1ea: mov rax, r11
    rax = v7258;

    // 0x18014a1ed: mul r10
    rax = t128;
    rdx = t129;

    // 0x18014a1f0: div r8
    rax = t130;
    rdx = t131;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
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
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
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

    // 0x1803d265d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808fb7cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808fb7dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ad5029: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ad5038: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x7;
    *(uint8_t*)0x7fff001fedae = 0x7;
    *(uint8_t*)0x7fff001fedad = 0xf4;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0x45;
    *(uint8_t*)0x7fff001fedaa = 0xf2;
    *(uint8_t*)0x7fff001feda9 = 0x7a;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180ad5044: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t216;
    *(uint8_t*)0x7fff001fecee = t217;
    *(uint8_t*)0x7fff001feced = t218;
    *(uint8_t*)0x7fff001fecec = t219;
    *(uint8_t*)0x7fff001feceb = t220;
    *(uint8_t*)0x7fff001fecea = t221;
    *(uint8_t*)0x7fff001fece9 = t222;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x180ad5050: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t223;
    *(uint8_t*)0x7fff001fedde = t224;
    *(uint8_t*)0x7fff001feddd = t225;
    *(uint8_t*)0x7fff001feddc = t226;
    *(uint8_t*)0x7fff001feddb = t227;
    *(uint8_t*)0x7fff001fedda = t228;
    *(uint8_t*)0x7fff001fedd9 = t229;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180ad505e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t230;
    *(uint8_t*)0x7fff001fed2e = t231;
    *(uint8_t*)0x7fff001fed2d = t232;
    *(uint8_t*)0x7fff001fed2c = t233;
    *(uint8_t*)0x7fff001fed2b = t234;
    *(uint8_t*)0x7fff001fed2a = t235;
    *(uint8_t*)0x7fff001fed29 = t236;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x180ad5082: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t237;
    *(uint8_t*)0x7fff001fecf6 = t238;
    *(uint8_t*)0x7fff001fecf5 = t239;
    *(uint8_t*)0x7fff001fecf4 = t240;
    *(uint8_t*)0x7fff001fecf3 = t241;
    *(uint8_t*)0x7fff001fecf2 = t242;
    *(uint8_t*)0x7fff001fecf1 = t243;
    *(uint64_t*)0x7fff001fecf0 = v2846;

    // 0x180ad5093: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc0bb5fcca9b92eb1;

    // 0x180ad5096: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180ad50a6: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc0bb5fcca9b92eb2;

    // 0x180ad50b1: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t244;
    *(uint8_t*)0x7fff001fed1e = t245;
    *(uint8_t*)0x7fff001fed1d = t246;
    *(uint8_t*)0x7fff001fed1c = t247;
    *(uint8_t*)0x7fff001fed1b = t248;
    *(uint8_t*)0x7fff001fed1a = t249;
    *(uint8_t*)0x7fff001fed19 = t250;
    *(uint64_t*)0x7fff001fed18 = v2904;

    // 0x180ad50cf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t251;
    *(uint8_t*)0x7fff001fee0e = t252;
    *(uint8_t*)0x7fff001fee0d = t253;
    *(uint8_t*)0x7fff001fee0c = t254;
    *(uint8_t*)0x7fff001fee0b = t255;
    *(uint8_t*)0x7fff001fee0a = t256;
    *(uint8_t*)0x7fff001fee09 = t257;
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x180ad50db: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2938;

    // 0x180ad50ea: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t258;
    *(uint8_t*)0x7fff001fecfe = t259;
    *(uint8_t*)0x7fff001fecfd = t260;
    *(uint8_t*)0x7fff001fecfc = t261;
    *(uint8_t*)0x7fff001fecfb = t262;
    *(uint8_t*)0x7fff001fecfa = t263;
    *(uint8_t*)0x7fff001fecf9 = t264;
    *(uint64_t*)0x7fff001fecf8 = v2951;

    // 0x180ad50f9: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t265;
    *(uint8_t*)0x7fff001fed56 = t266;
    *(uint8_t*)0x7fff001fed55 = t267;
    *(uint8_t*)0x7fff001fed54 = t268;
    *(uint8_t*)0x7fff001fed53 = t269;
    *(uint8_t*)0x7fff001fed52 = t270;
    *(uint8_t*)0x7fff001fed51 = t271;
    *(uint64_t*)0x7fff001fed50 = v2964;

    // 0x180ad5108: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t272;
    *(uint8_t*)0x7fff001fed3e = t273;
    *(uint8_t*)0x7fff001fed3d = t274;
    *(uint8_t*)0x7fff001fed3c = t275;
    *(uint8_t*)0x7fff001fed3b = t276;
    *(uint8_t*)0x7fff001fed3a = t277;
    *(uint8_t*)0x7fff001fed39 = t278;
    *(uint64_t*)0x7fff001fed38 = v2977;

    // 0x180ad5134: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad514d: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad5198: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3135;

    // 0x180ad519f: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t279;
    *(uint8_t*)0x7fff001fed36 = t280;
    *(uint8_t*)0x7fff001fed35 = t281;
    *(uint8_t*)0x7fff001fed34 = t282;
    *(uint8_t*)0x7fff001fed33 = t283;
    *(uint8_t*)0x7fff001fed32 = t284;
    *(uint8_t*)0x7fff001fed31 = t285;
    *(uint64_t*)0x7fff001fed30 = v2923;

    // 0x180ad51ba: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x6e;
    *(uint8_t*)0x7fff001fed0e = 0xae;
    *(uint8_t*)0x7fff001fed0d = 0x6f;
    *(uint8_t*)0x7fff001fed0c = 0x5f;
    *(uint8_t*)0x7fff001fed0b = 0x58;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0x4f;
    *(uint64_t*)0x7fff001fed08 = v3195;

    // 0x180ad51ce: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xb8;
    *(uint8_t*)0x7fff001fed06 = 0xa8;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x65;
    *(uint8_t*)0x7fff001fed03 = 0xe6;
    *(uint8_t*)0x7fff001fed02 = 0x88;
    *(uint8_t*)0x7fff001fed01 = 0xf8;
    *(uint64_t*)0x7fff001fed00 = v3215;

    // 0x180ad51d5: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7 = 0xb8;
    *(uint8_t*)0x6 = 0xa8;
    *(uint8_t*)0x5 = 0x60;
    *(uint8_t*)0x4 = 0x65;
    *(uint8_t*)0x3 = 0xe6;
    *(uint8_t*)0x2 = 0x88;
    *(uint8_t*)0x1 = 0xf8;
    *(uint64_t*)0x0 = v3215;

    // 0x180ad5210: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x1d;
    *(uint8_t*)0x7fff001fed5e = 0xf1;
    *(uint8_t*)0x7fff001fed5d = 0xfb;
    *(uint8_t*)0x7fff001fed5c = 0x5d;
    *(uint8_t*)0x7fff001fed5b = 0x27;
    *(uint8_t*)0x7fff001fed5a = 0x62;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v3296;

    // 0x180ad5224: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x77;
    *(uint8_t*)0x7fff001fed42 = 0xb6;
    *(uint8_t*)0x7fff001fed41 = 0xc4;
    *(uint64_t*)0x7fff001fed40 = v3316;

    // 0x180ad5235: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x18031fcdf = 0x0;
    *(uint8_t*)0x18031fcde = 0x0;
    *(uint8_t*)0x18031fcdd = 0x0;
    *(uint8_t*)0x18031fcdc = 0x0;
    *(uint8_t*)0x18031fcdb = 0x77;
    *(uint8_t*)0x18031fcda = 0xb6;
    *(uint8_t*)0x18031fcd9 = 0xc4;
    *(uint64_t*)0x18031fcd8 = v3316;

    // 0x180ad5271: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6bec23ae564fc9ff;

    // 0x180ad5274: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ad5284: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6bec23ae564fca00;

    // 0x180ad52b2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3419;

    // 0x180ad52c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4a8f067d402340a8;

    // 0x180ad52ed: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x180ad52fb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3490;

    // 0x180ad5336: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3620;

    // 0x180ad5340: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t286;
    *(uint8_t*)0x7fff001fedf6 = t287;
    *(uint8_t*)0x7fff001fedf5 = t288;
    *(uint8_t*)0x7fff001fedf4 = t289;
    *(uint8_t*)0x7fff001fedf3 = t290;
    *(uint8_t*)0x7fff001fedf2 = t291;
    *(uint8_t*)0x7fff001fedf1 = t292;
    *(uint64_t*)0x7fff001fedf0 = v2992;

    // 0x180ad534e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3670;

    // 0x180ad5379: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t293;
    *(uint8_t*)0x7fff001fedee = t294;
    *(uint8_t*)0x7fff001feded = t295;
    *(uint8_t*)0x7fff001fedec = t296;
    *(uint8_t*)0x7fff001fedeb = t297;
    *(uint8_t*)0x7fff001fedea = t298;
    *(uint8_t*)0x7fff001fede9 = t299;
    *(uint64_t*)0x7fff001fede8 = v3724;

    // 0x180ad5456: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xec;
    *(uint64_t*)0x7fff001fed68 = v3978;

    // 0x180ad5464: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4005;

    // 0x180ad546e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x2c;
    *(uint8_t*)0x7fff001fed4e = 0x33;
    *(uint8_t*)0x7fff001fed4d = 0x49;
    *(uint8_t*)0x7fff001fed4c = 0xd1;
    *(uint8_t*)0x7fff001fed4b = 0x67;
    *(uint8_t*)0x7fff001fed4a = 0x7a;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v4020;

    // 0x180ad5491: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x17e7edfb964917c2;

    // 0x180ad54a4: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2990;

    // 0x180ad54d4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x29a657a7a378bc9e;

    // 0x180ad54e1: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180ad5520: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc36e8a74c3f44a19;

    // 0x180ad5527: mov dword ptr [rbp - 0x64], r13d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180ad55bc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t300;
    *(uint8_t*)0x7fff001fed86 = t301;
    *(uint8_t*)0x7fff001fed85 = t302;
    *(uint8_t*)0x7fff001fed84 = t303;
    *(uint8_t*)0x7fff001fed83 = t304;
    *(uint8_t*)0x7fff001fed82 = t305;
    *(uint8_t*)0x7fff001fed81 = t306;
    *(uint64_t*)0x7fff001fed80 = v4408;

    // 0x180ad55dd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t307;
    *(uint8_t*)0x7fff001fed8e = t308;
    *(uint8_t*)0x7fff001fed8d = t309;
    *(uint8_t*)0x7fff001fed8c = t310;
    *(uint8_t*)0x7fff001fed8b = t311;
    *(uint8_t*)0x7fff001fed8a = t312;
    *(uint8_t*)0x7fff001fed89 = t313;
    *(uint64_t*)0x7fff001fed88 = v4446;

    // 0x180ad5623: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t314;
    *(uint8_t*)0x7fff001fed96 = t315;
    *(uint8_t*)0x7fff001fed95 = t316;
    *(uint8_t*)0x7fff001fed94 = t317;
    *(uint8_t*)0x7fff001fed93 = t318;
    *(uint8_t*)0x7fff001fed92 = t319;
    *(uint8_t*)0x7fff001fed91 = t320;
    *(uint64_t*)0x7fff001fed90 = v4526;

    // 0x180ad5630: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4548;

    // 0x180ad563b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x3c;
    *(uint8_t*)0x7fff001fedd6 = 0x9c;
    *(uint8_t*)0x7fff001fedd5 = 0x33;
    *(uint8_t*)0x7fff001fedd4 = 0x6f;
    *(uint8_t*)0x7fff001fedd3 = 0x84;
    *(uint8_t*)0x7fff001fedd2 = 0x84;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x180ad5645: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x36;

    // 0x180ad564d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4596;

    // 0x180ad56a8: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x18031fce7 = 0x0;
    *(uint8_t*)0x18031fce6 = 0x0;
    *(uint8_t*)0x18031fce5 = 0x0;
    *(uint8_t*)0x18031fce4 = 0x0;
    *(uint8_t*)0x18031fce3 = 0x23;
    *(uint8_t*)0x18031fce2 = 0xab;
    *(uint8_t*)0x18031fce1 = 0xb4;
    *(uint64_t*)0x18031fce0 = v4697;

    // 0x180ad56af: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4710;

    // 0x180ad56bd: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t321;
    *(uint8_t*)0x7fff001fed66 = t322;
    *(uint8_t*)0x7fff001fed65 = t323;
    *(uint8_t*)0x7fff001fed64 = t324;
    *(uint8_t*)0x7fff001fed63 = t325;
    *(uint8_t*)0x7fff001fed62 = t326;
    *(uint8_t*)0x7fff001fed61 = t327;
    *(uint64_t*)0x7fff001fed60 = v4739;

    // 0x180ad57e4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5081;

    // 0x180ad57f9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x180ad5818: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x180ad5830: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t328;
    *(uint8_t*)0x7fff001fed7e = t329;
    *(uint8_t*)0x7fff001fed7d = t330;
    *(uint8_t*)0x7fff001fed7c = t331;
    *(uint8_t*)0x7fff001fed7b = t332;
    *(uint8_t*)0x7fff001fed7a = t333;
    *(uint8_t*)0x7fff001fed79 = t334;
    *(uint64_t*)0x7fff001fed78 = v5189;

    // 0x180ad5920: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5457;

    // 0x180ad596d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8d3009077547a8c;

    // 0x180ad597c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0xa8;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x65;
    *(uint8_t*)0x7fff001fede3 = 0xe6;
    *(uint8_t*)0x7fff001fede2 = 0x88;
    *(uint8_t*)0x7fff001fede1 = 0xf8;
    *(uint64_t*)0x7fff001fede0 = v5564;

    // 0x180ad5a05: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5596;

    // 0x180ad5a10: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x98;
    *(uint8_t*)0x7fff001fedee = 0xb2;
    *(uint8_t*)0x7fff001feded = 0xfa;
    *(uint8_t*)0x7fff001fedec = 0xf3;
    *(uint8_t*)0x7fff001fedeb = 0x66;
    *(uint8_t*)0x7fff001fedea = 0x86;
    *(uint8_t*)0x7fff001fede9 = 0x4c;
    *(uint64_t*)0x7fff001fede8 = v5741;

    // 0x180ad5a34: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5788;

    // 0x180ad5a47: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5806;

    // 0x180ad5ac5: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0xb2;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0xf3;
    *(uint8_t*)0x7fff001fee43 = 0x66;
    *(uint8_t*)0x7fff001fee42 = 0x86;
    *(uint8_t*)0x7fff001fee41 = 0x4c;
    *(uint64_t*)0x7fff001fee40 = v5741;

    // 0x180ad5ac9: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5907;

    // 0x180ad5ae2: movzx edx, dl
    *(bytes<0>*)<sym> = t335;
    *(bytes<0>*)<sym> = t336;

    // 0x180ad5b19: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x4f;
    *(uint8_t*)0x7fff001fee06 = 0x2;
    *(uint8_t*)0x7fff001fee05 = 0x76;
    *(uint8_t*)0x7fff001fee04 = 0x29;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0x85;
    *(uint8_t*)0x7fff001fee01 = 0x3;
    *(uint64_t*)0x7fff001fee00 = v6076;

    // 0x180ad5b30: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t337;
    *(uint8_t*)0x7fff001feebe = t338;
    *(uint8_t*)0x7fff001feebd = t339;
    *(uint8_t*)0x7fff001feebc = t340;
    *(uint8_t*)0x7fff001feebb = t341;
    *(uint8_t*)0x7fff001feeba = t342;
    *(uint8_t*)0x7fff001feeb9 = t343;
    *(uint64_t*)0x7fff001feeb8 = v6125;

    // 0x180ad5baa: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5896;

    // 0x180ad5bb5: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x77;
    *(uint8_t*)0x7fff001feec2 = 0xb6;
    *(uint8_t*)0x7fff001feec1 = 0xc4;
    *(uint64_t*)0x7fff001feec0 = v6314;

    // 0x180ad5bdb: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t344;
    *(uint8_t*)0x7fff001feee6 = t345;
    *(uint8_t*)0x7fff001feee5 = t346;
    *(uint8_t*)0x7fff001feee4 = t347;
    *(uint8_t*)0x7fff001feee3 = t348;
    *(uint8_t*)0x7fff001feee2 = t349;
    *(uint8_t*)0x7fff001feee1 = t350;
    *(uint64_t*)0x7fff001feee0 = v6357;

    // 0x180ad5c06: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6394;

    // 0x180ad5d16: mov qword ptr [rcx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = 0xb8;
    *(uint8_t*)0x7fff001fef0e = 0xa8;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x65;
    *(uint8_t*)0x7fff001fef0b = 0xe6;
    *(uint8_t*)0x7fff001fef0a = 0x88;
    *(uint8_t*)0x7fff001fef09 = 0xf8;
    *(uint64_t*)0x7fff001fef08 = v6705;

    // 0x180ad5d32: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t351;
    *(uint8_t*)0x7fff001fef36 = t352;
    *(uint8_t*)0x7fff001fef35 = t353;
    *(uint8_t*)0x7fff001fef34 = t354;
    *(uint8_t*)0x7fff001fef33 = t355;
    *(uint8_t*)0x7fff001fef32 = t356;
    *(uint8_t*)0x7fff001fef31 = t357;
    *(uint64_t*)0x7fff001fef30 = v6742;

    // 0x180ad5d6a: mov qword ptr [r10 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = 0xb8;
    *(uint8_t*)0x7fff001fefb6 = 0xa8;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x65;
    *(uint8_t*)0x7fff001fefb3 = 0xe6;
    *(uint8_t*)0x7fff001fefb2 = 0x88;
    *(uint8_t*)0x7fff001fefb1 = 0xf8;
    *(uint64_t*)0x7fff001fefb0 = v6803;

    // 0x180ad5dcf: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x71;
    *(uint8_t*)0x7fff001fefde = 0xa0;
    *(uint8_t*)0x7fff001fefdd = 0x4;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0x2d;
    *(uint8_t*)0x7fff001fefda = 0x6b;
    *(uint8_t*)0x7fff001fefd9 = 0x8;
    *(uint64_t*)0x7fff001fefd8 = v6908;

    // 0x1803edb0e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1803edb13;

    // 0x1803edb1b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1803edb20;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t358;
    *(uint8_t*)0x7fff001feff6 = t359;
    *(uint8_t*)0x7fff001feff5 = t360;
    *(uint8_t*)0x7fff001feff4 = t361;
    *(uint8_t*)0x7fff001feff3 = t362;
    *(uint8_t*)0x7fff001feff2 = t363;
    *(uint8_t*)0x7fff001feff1 = t364;
    *(uint64_t*)0x7fff001feff0 = v7093;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t365;
    *(uint8_t*)0x7fff001fefee = t366;
    *(uint8_t*)0x7fff001fefed = t367;
    *(uint8_t*)0x7fff001fefec = t368;
    *(uint8_t*)0x7fff001fefeb = t369;
    *(uint8_t*)0x7fff001fefea = t370;
    *(uint8_t*)0x7fff001fefe9 = t371;
    *(uint64_t*)0x7fff001fefe8 = v7051;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t372;
    *(uint8_t*)0x7fff001fefe6 = t373;
    *(uint8_t*)0x7fff001fefe5 = t374;
    *(uint8_t*)0x7fff001fefe4 = t375;
    *(uint8_t*)0x7fff001fefe3 = t376;
    *(uint8_t*)0x7fff001fefe2 = t377;
    *(uint8_t*)0x7fff001fefe1 = t378;
    *(uint64_t*)0x7fff001fefe0 = v7085;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7079;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t379;
```
