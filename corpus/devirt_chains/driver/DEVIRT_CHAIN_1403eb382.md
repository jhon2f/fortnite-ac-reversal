# Devirtualized pseudocode — chain driver_1403eb382

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb382` |
| seed | `0xe6b74a37b830c56e` |
| insns_emulated | `4000` |
| expected_insns | `1940` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25564` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1854 |
| raw mem_writes | 5580 |
| stmts after lifting | 7434 |
| constant-only writes before fold | 6231 |
| constant-only writes after fold  | 6231 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 5458 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25566
```

## CSE common sub-expressions

```
    t1 = (v3519 * v2054)
    t2 = (v4770 ^ v4768)
    t3 = (v4772 * v4768)
    t4 = (v4783 >> 0x3c)
    t5 = (v4792 >> 0x20)
    t6 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
    t7 = (v4801 ^ v4779)
    t8 = (v4817 ^ v4815)
    t9 = (v4819 * v4815)
   t10 = (v4830 >> 0x3c)
   t11 = (v4839 >> 0x20)
   t12 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
   t13 = (v4808 * v4768)
   t14 = (v4848 ^ v4826)
   t15 = (v4859 * v4815)
   t16 = (v4866 ^ v4855)
   t17 = (v4879 ^ v4877)
   t18 = (v4881 * v4877)
   t19 = (v4892 >> 0x3c)
   t20 = (v4901 >> 0x20)
   t21 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t22 = (v4917 ^ v4870)
   t23 = (v4910 ^ v4888)
   t24 = (v4926 * v4877)
   t25 = (v4933 ^ v4855)
   t26 = (v4944 ^ v4937)
   t27 = (v4946 | v4919)
   t28 = (v4110 ^ v4960)
   t29 = (v4962 * v4960)
   t30 = (v4973 >> 0x3c)
   t31 = (v4982 >> 0x20)
   t32 = (v4984 >> (zext<64>(extract<7:0>(v4975)) & 0x3f))
   t33 = (v4991 ^ v4969)
   t34 = (v4998 * v4960)
   t35 = (v5005 ^ v4855)
   t36 = (v5016 ^ v5009)
   t37 = (v5018 | v4953)
   t38 = concat(extract<63:8>(v5075), ((v5080 == 1) ? 0x1 : 0x0))
   t39 = (v5099 & v5084)
   t40 = (v5097 >> 0x23)
   t41 = zext<?>(v5132)
   t42 = (v5133 << 0x23)
   t43 = (v5141 | v5101)
   t44 = (v5157 ^ v5155)
   t45 = (v5159 * v5155)
   t46 = (v5170 >> 0x3c)
   t47 = (v5179 >> 0x20)
   t48 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t49 = (v5197 ^ v5195)
   t50 = (v5199 * v5195)
   t51 = (v5210 >> 0x3c)
   t52 = (v5219 >> 0x20)
   t53 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
   t54 = (v5188 ^ v5166)
   t55 = (v5235 * v5155)
   t56 = (v5228 ^ v5206)
   t57 = (v5246 * v5195)
   t58 = (v5253 ^ v5242)
   t59 = (v5264 ^ v5257)
   t60 = (v5275 ^ v5273)
   t61 = (v5277 * v5273)
   t62 = (v5288 >> 0x3c)
   t63 = (v5297 >> 0x20)
   t64 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
   t65 = (v5306 ^ v5284)
   t66 = (v5313 * v5273)
   t67 = (v5320 ^ v5242)
   t68 = (v5331 ^ v5324)
   t69 = (v5342 ^ v5340)
   t70 = (v5344 * v5340)
   t71 = (v5355 >> 0x3c)
   t72 = (v5364 >> 0x20)
   t73 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t74 = (v5333 | v5266)
   t75 = (v5373 ^ v5351)
   t76 = (v5387 * v5340)
   t77 = (v5394 ^ v5242)
   t78 = (v5405 ^ v5398)
   t79 = (v5407 | v5380)
   t80 = concat(extract<63:8>(v5266), ((v5419 == 1) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5266), (((v5419 == 1) ? 0x1 : 0x0) | ((v5080 == 1) ? 0x1 : 0x0)))
   t82 = (v5432 ^ v5430)
   t83 = (v5434 * v5430)
   t84 = (v5445 >> 0x3c)
   t85 = (v5454 >> 0x20)
   t86 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
   t87 = zext<?>(v5471)
   t88 = (v5463 ^ v5441)
   t89 = (v5483 * v5430)
   t90 = (v5490 ^ v5242)
   t91 = (v5546 + v5538)
   t92 = -(v5640)
   t93 = -(v4097)
   t94 = -(v6551)
   t95 = -(v6586)
   t96 = (v6715 + v6707)
   t97 = (v6948 + v6931)
   t98 = (v7011 - v7001)
   t99 = (v7023 + v7015)
  t100 = zext<?>(v7775)
  t101 = concat(extract<63:8>(v7776), (extract<7:0>(v7775) ^ 0x1))
  t102 = concat(0x0, (extract<7:0>(v7775) ^ 0x1))
  t103 = concat(0xfea760, (0x70 | (extract<7:0>(v7775) ^ 0x1)))
  t104 = concat(0x0, ((extract<7:0>(v7775) ^ 0x1) & 0x1))
  t105 = concat(0x0, (zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5))
  t106 = zext<?>(v7844)
  t107 = concat(0xfea760, ((0x70 | (extract<7:0>(v7775) ^ 0x1)) & 0x1))
  t108 = zext<?>(v7854)
  t109 = concat(extract<63:16>(v7855), (zext<16>(((0x70 | (extract<7:0>(v7775) ^ 0x1)) & 0x1)) * 0xb5))
  t110 = (v7870 - v7764)
  t111 = (v7872 + v7863)
  t112 = (v7888 + v7880)
  t113 = concat(0x6aca9ccd2e1cf4, extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5)))
  t114 = concat(extract<63:8>(v7857), (extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v7775) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5))))
  t115 = concat(extract<63:16>(v7855), zext<16>((extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v7775) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5)))))
  t116 = concat(extract<63:8>(v7928), ((extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v7775) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5))) + extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5))))
  t117 = (v7510 - v7957)
  t118 = (v7959 + v7950)
  t119 = (v7967 - v7977)
  t120 = (v7992 + v7984)
  t121 = extract<63:56>(v2048)
  t122 = extract<55:48>(v2048)
  t123 = extract<47:40>(v2048)
  t124 = extract<39:32>(v2048)
  t125 = extract<31:24>(v2048)
  t126 = extract<23:16>(v2048)
  t127 = extract<15:8>(v2048)
  t128 = extract<63:56>(v2050)
  t129 = extract<55:48>(v2050)
  t130 = extract<47:40>(v2050)
  t131 = extract<39:32>(v2050)
  t132 = extract<31:24>(v2050)
  t133 = extract<23:16>(v2050)
  t134 = extract<15:8>(v2050)
  t135 = extract<63:56>(v2054)
  t136 = extract<55:48>(v2054)
  t137 = extract<47:40>(v2054)
  t138 = extract<39:32>(v2054)
  t139 = extract<31:24>(v2054)
  t140 = extract<23:16>(v2054)
  t141 = extract<15:8>(v2054)
  t142 = extract<63:56>(v2058)
  t143 = extract<55:48>(v2058)
  t144 = extract<47:40>(v2058)
  t145 = extract<39:32>(v2058)
  t146 = extract<31:24>(v2058)
  t147 = extract<23:16>(v2058)
  t148 = extract<15:8>(v2058)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2051)
  t157 = extract<55:48>(v2051)
  t158 = extract<47:40>(v2051)
  t159 = extract<39:32>(v2051)
  t160 = extract<31:24>(v2051)
  t161 = extract<23:16>(v2051)
  t162 = extract<15:8>(v2051)
  t163 = extract<63:56>(v2053)
  t164 = extract<55:48>(v2053)
  t165 = extract<47:40>(v2053)
  t166 = extract<39:32>(v2053)
  t167 = extract<31:24>(v2053)
  t168 = extract<23:16>(v2053)
  t169 = extract<15:8>(v2053)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2057)
  t178 = extract<55:48>(v2057)
  t179 = extract<47:40>(v2057)
  t180 = extract<39:32>(v2057)
  t181 = extract<31:24>(v2057)
  t182 = extract<23:16>(v2057)
  t183 = extract<15:8>(v2057)
  t184 = extract<63:56>(v2403)
  t185 = extract<55:48>(v2403)
  t186 = extract<47:40>(v2403)
  t187 = extract<39:32>(v2403)
  t188 = extract<31:24>(v2403)
  t189 = extract<23:16>(v2403)
  t190 = extract<15:8>(v2403)
  t191 = extract<63:56>(v2059)
  t192 = extract<55:48>(v2059)
  t193 = extract<47:40>(v2059)
  t194 = extract<39:32>(v2059)
  t195 = extract<31:24>(v2059)
  t196 = extract<23:16>(v2059)
  t197 = extract<15:8>(v2059)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v3521)
  t206 = extract<55:48>(v3521)
  t207 = extract<47:40>(v3521)
  t208 = extract<39:32>(v3521)
  t209 = extract<31:24>(v3521)
  t210 = extract<23:16>(v3521)
  t211 = extract<15:8>(v3521)
  t212 = extract<63:56>(v4071)
  t213 = extract<55:48>(v4071)
  t214 = extract<47:40>(v4071)
  t215 = extract<39:32>(v4071)
  t216 = extract<31:24>(v4071)
  t217 = extract<23:16>(v4071)
  t218 = extract<15:8>(v4071)
  t219 = extract<63:56>(v4084)
  t220 = extract<55:48>(v4084)
  t221 = extract<47:40>(v4084)
  t222 = extract<39:32>(v4084)
  t223 = extract<31:24>(v4084)
  t224 = extract<23:16>(v4084)
  t225 = extract<15:8>(v4084)
  t226 = extract<63:56>(v4097)
  t227 = extract<55:48>(v4097)
  t228 = extract<47:40>(v4097)
  t229 = extract<39:32>(v4097)
  t230 = extract<31:24>(v4097)
  t231 = extract<23:16>(v4097)
  t232 = extract<15:8>(v4097)
  t233 = extract<63:56>(v4112)
  t234 = extract<55:48>(v4112)
  t235 = extract<47:40>(v4112)
  t236 = extract<39:32>(v4112)
  t237 = extract<31:24>(v4112)
  t238 = extract<23:16>(v4112)
  t239 = extract<15:8>(v4112)
  t240 = extract<63:56>(v4125)
  t241 = extract<55:48>(v4125)
  t242 = extract<47:40>(v4125)
  t243 = extract<39:32>(v4125)
  t244 = extract<31:24>(v4125)
  t245 = extract<23:16>(v4125)
  t246 = extract<15:8>(v4125)
  t247 = (extract<31:0>(v5117) + zext<?>(v5126))
  t248 = (((v5419 == 1) ? 0x1 : 0x0) | ((v5080 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v5470)
  t250 = extract<63:56>(v5494)
  t251 = extract<55:48>(v5494)
  t252 = extract<47:40>(v5494)
  t253 = extract<39:32>(v5494)
  t254 = extract<31:24>(v5494)
  t255 = extract<23:16>(v5494)
  t256 = extract<15:8>(v5494)
  t257 = extract<63:56>(v5773)
  t258 = extract<55:48>(v5773)
  t259 = extract<47:40>(v5773)
  t260 = extract<39:32>(v5773)
  t261 = extract<31:24>(v5773)
  t262 = extract<23:16>(v5773)
  t263 = extract<15:8>(v5773)
  t264 = extract<63:56>(v5831)
  t265 = extract<55:48>(v5831)
  t266 = extract<47:40>(v5831)
  t267 = extract<39:32>(v5831)
  t268 = extract<31:24>(v5831)
  t269 = extract<23:16>(v5831)
  t270 = extract<15:8>(v5831)
  t271 = extract<63:56>(v6223)
  t272 = extract<55:48>(v6223)
  t273 = extract<47:40>(v6223)
  t274 = extract<39:32>(v6223)
  t275 = extract<31:24>(v6223)
  t276 = extract<23:16>(v6223)
  t277 = extract<15:8>(v6223)
  t278 = extract<63:56>(v6567)
  t279 = extract<55:48>(v6567)
  t280 = extract<47:40>(v6567)
  t281 = extract<39:32>(v6567)
  t282 = extract<31:24>(v6567)
  t283 = extract<23:16>(v6567)
  t284 = extract<15:8>(v6567)
  t285 = extract<63:56>(v6654)
  t286 = extract<55:48>(v6654)
  t287 = extract<47:40>(v6654)
  t288 = extract<39:32>(v6654)
  t289 = extract<31:24>(v6654)
  t290 = extract<23:16>(v6654)
  t291 = extract<15:8>(v6654)
  t292 = extract<63:56>(v6902)
  t293 = extract<55:48>(v6902)
  t294 = extract<47:40>(v6902)
  t295 = extract<39:32>(v6902)
  t296 = extract<31:24>(v6902)
  t297 = extract<23:16>(v6902)
  t298 = extract<15:8>(v6902)
  t299 = extract<63:56>(v7445)
  t300 = extract<55:48>(v7445)
  t301 = extract<47:40>(v7445)
  t302 = extract<39:32>(v7445)
  t303 = extract<31:24>(v7445)
  t304 = extract<23:16>(v7445)
  t305 = extract<15:8>(v7445)
  t306 = extract<63:56>(v7458)
  t307 = extract<55:48>(v7458)
  t308 = extract<47:40>(v7458)
  t309 = extract<39:32>(v7458)
  t310 = extract<31:24>(v7458)
  t311 = extract<23:16>(v7458)
  t312 = extract<15:8>(v7458)
  t313 = extract<63:56>(v7497)
  t314 = extract<55:48>(v7497)
  t315 = extract<47:40>(v7497)
  t316 = extract<39:32>(v7497)
  t317 = extract<31:24>(v7497)
  t318 = extract<23:16>(v7497)
  t319 = extract<15:8>(v7497)
  t320 = extract<63:56>(v7512)
  t321 = extract<55:48>(v7512)
  t322 = extract<47:40>(v7512)
  t323 = extract<39:32>(v7512)
  t324 = extract<31:24>(v7512)
  t325 = extract<23:16>(v7512)
  t326 = extract<15:8>(v7512)
  t327 = extract<63:56>(v7551)
  t328 = extract<55:48>(v7551)
  t329 = extract<47:40>(v7551)
  t330 = extract<39:32>(v7551)
  t331 = extract<31:24>(v7551)
  t332 = extract<23:16>(v7551)
  t333 = extract<15:8>(v7551)
  t334 = (extract<31:0>(v6931) >> 0xa)
  t335 = extract<31:0>(v7840)
  t336 = extract<31:0>(v7847)
  t337 = ((extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v7775) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5))) + extract<7:0>((zext<16>(((extract<7:0>(v7775) ^ 0x1) & 0x1)) * 0xb5)))
  t338 = extract<63:56>(v12798)
  t339 = extract<55:48>(v12798)
  t340 = extract<47:40>(v12798)
  t341 = extract<39:32>(v12798)
  t342 = extract<31:24>(v12798)
  t343 = extract<23:16>(v12798)
  t344 = extract<15:8>(v12798)
  t345 = extract<63:56>(v12806)
  t346 = extract<55:48>(v12806)
  t347 = extract<47:40>(v12806)
  t348 = extract<39:32>(v12806)
  t349 = extract<31:24>(v12806)
  t350 = extract<23:16>(v12806)
  t351 = extract<15:8>(v12806)
  t352 = extract<63:56>(v12838)
  t353 = extract<55:48>(v12838)
  t354 = extract<47:40>(v12838)
  t355 = extract<39:32>(v12838)
  t356 = extract<31:24>(v12838)
  t357 = extract<23:16>(v12838)
  t358 = extract<15:8>(v12838)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142252139: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a11398: mov rbp, rsp
    rbp = v2770;

    // 0x141a113a2: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a113aa: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141a113b2: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141a113d1: mov rsi, rax
    rsi = v2815;

    // 0x141a1140a: mov r10, r8
    r10 = v2873;

    // 0x141a11428: mov rsi, r8
    rsi = v2894;

    // 0x141a1142b: or rsi, rbx
    rsi = v2907;

    // 0x141a1142e: imul r11, rsi
    r11 = v2829;

    // 0x141a11464: mov r8, rdi
    r8 = v2794;

    // 0x141a11474: mov r11, r12
    r11 = v2673;

    // 0x141a11496: mov rdx, r9
    rdx = v2796;

    // 0x141a114b2: sub r9, r13
    r9 = v3070;

    // 0x141a114f7: sub r9, r14
    r9 = v3143;

    // 0x141a1150b: add r13, rax
    r13 = v2815;

    // 0x141a1150e: add r14, rax
    r14 = v2815;

    // 0x141a11521: imul r12, rsi
    r12 = v3210;

    // 0x141a11549: mov r9, r11
    r9 = v3007;

    // 0x141a1154c: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x141a1155d: mov r8, rdi
    r8 = v3270;

    // 0x141a11560: xor r8, rsi
    r8 = v3272;

    // 0x141a11567: mov rcx, r8
    rcx = v3283;

    // 0x141a1156e: mov rax, r8
    rax = v3283;

    // 0x141a11582: mov r11, rdi
    r11 = v3270;

    // 0x141a11585: xor r11, r10
    r11 = v3312;

    // 0x141a1158c: mov rcx, r11
    rcx = v3323;

    // 0x141a11593: mov rdx, r11
    rdx = v3323;

    // 0x141a115b5: mov r10, rdi
    r10 = v3270;

    // 0x141a115b8: xor r10, r8
    r10 = v3374;

    // 0x141a115bf: mov rcx, r10
    rcx = v3385;

    // 0x141a115c6: mov rsi, r10
    rsi = v3385;

    // 0x141a115e4: mov r10, rdi
    r10 = v3270;

    // 0x141a115ee: xor r10, r8
    r10 = v3432;

    // 0x141a115f5: mov rcx, r10
    rcx = v3454;

    // 0x141a115fc: mov r11, r10
    r11 = v3454;

    // 0x141a1162a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2950;

    // 0x141a1162e: imul rsi, qword ptr [r9 + 0x50]
    rsi = t1;

    // 0x141a11643: mov rsi, qword ptr [rbp - 8]
    rsi = v3165;

    // 0x141a11678: xor rdi, r8
    rdi = v3623;

    // 0x141a1167f: mov rcx, rdi
    rcx = v3632;

    // 0x141a11686: mov r11, rdi
    r11 = v3632;

    // 0x141a1168d: shr r11, cl
    r11 = v3647;

    // 0x141a116c6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3036;

    // 0x141a116df: mov r11, rsi
    r11 = v3736;

    // 0x141a116e9: mov rcx, r11
    rcx = v3749;

    // 0x141a116f0: mov r10, r11
    r10 = v3749;

    // 0x141a1170b: mov rax, rsi
    rax = v3736;

    // 0x141a11715: mov rcx, rax
    rcx = v3800;

    // 0x141a1171c: mov rdx, rax
    rdx = v3800;

    // 0x141a1173a: mov rbx, rsi
    rbx = v3736;

    // 0x141a11744: mov rcx, rbx
    rcx = v3858;

    // 0x141a1174b: mov r11, rbx
    r11 = v3858;

    // 0x141a11786: mov r11, rsi
    r11 = v3736;

    // 0x141a11790: mov rcx, r11
    rcx = v3941;

    // 0x141a11797: mov rbx, r11
    rbx = v3941;

    // 0x141a117ce: sub r11, r15
    r11 = v4019;

    // 0x141a117e1: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x141a117e8: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x141a117f0: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x141a117fb: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x141a11806: mov r10, qword ptr [r9 + 0xf8]
    r10 = v2053;

    // 0x141a1180d: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x141a1181b: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x141a11833: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2920;

    // 0x141a11842: mov rax, qword ptr [rbp - 0x20]
    rax = v3547;

    // 0x141a1184e: mov rax, qword ptr [rbp - 8]
    rax = v3564;

    // 0x141a1186b: mov rcx, rsi
    rcx = v4185;

    // 0x141a11872: mov rbx, rsi
    rbx = v4185;

    // 0x141a11886: mov r14, qword ptr [rbp - 0x50]
    r14 = v3249;

    // 0x141a11891: mov r12, rdi
    r12 = v4229;

    // 0x141a118a6: add r11, r15
    r11 = v3711;

    // 0x141a118a9: mov rsi, rbx
    rsi = v4260;

    // 0x141a118ac: sub rsi, r11
    rsi = v4286;

    // 0x141a118b9: mov r14, r9
    r14 = v4172;

    // 0x141a118bc: mov r8, r9
    r8 = v4172;

    // 0x141a118bf: xor r8, rdi
    r8 = v4296;

    // 0x141a118c6: mov rcx, r8
    rcx = v4309;

    // 0x141a118cd: mov rax, r8
    rax = v4309;

    // 0x141a118f5: mov r8, r9
    r8 = v4172;

    // 0x141a118f8: xor r8, rdi
    r8 = v4359;

    // 0x141a118ff: mov rcx, r8
    rcx = v4370;

    // 0x141a11906: mov rsi, r8
    rsi = v4370;

    // 0x141a11924: mov r8, r9
    r8 = v4172;

    // 0x141a11927: xor r8, rdi
    r8 = v4417;

    // 0x141a1192e: mov rcx, r8
    rcx = v4428;

    // 0x141a11935: mov r9, r8
    r9 = v4428;

    // 0x141a11967: mov r15, qword ptr [rbp - 0x28]
    r15 = v2875;

    // 0x141a1196e: mov r12, qword ptr [rbp - 0x38]
    r12 = v3036;

    // 0x141a11983: sub r9, r13
    r9 = v4512;

    // 0x141a119a9: mov rdi, r14
    rdi = v4298;

    // 0x141a119ac: xor rdi, rsi
    rdi = v4559;

    // 0x141a119b3: mov rcx, rdi
    rcx = v4581;

    // 0x141a119ba: mov r8, rdi
    r8 = v4581;

    // 0x141a119e4: mov r15, rsi
    r15 = v4652;

    // 0x141a119f1: xor r14, rsi
    r14 = v4656;

    // 0x141a119f8: mov rcx, r14
    rcx = v4665;

    // 0x141a119ff: mov r8, r14
    r8 = v4665;

    // 0x141a11a20: mov rax, r8
    rax = v4714;

    // 0x141a11a23: sub rax, r11
    rax = v4732;

    // 0x141a11a26: sub rax, rdx
    rax = v4734;

    // 0x141a11a29: sub rax, r9
    rax = v4742;

    // 0x141a11a43: mov rsi, r10
    rsi = v4110;

    // 0x141a11a46: xor rsi, rdx
    rsi = t2;

    // 0x141a11a49: imul rsi, rdx
    rsi = t3;

    // 0x141a11a4d: mov rcx, rsi
    rcx = v4779;

    // 0x141a11a50: shr rcx, 0x3c
    rcx = t4;

    // 0x141a11a54: mov rax, rsi
    rax = v4779;

    // 0x141a11a57: shr rax, 0x20
    rax = t5;

    // 0x141a11a5b: shr rax, cl
    rax = t6;

    // 0x141a11a5e: xor rax, rsi
    rax = t7;

    // 0x141a11a6b: mov r11, r10
    r11 = v4110;

    // 0x141a11a6e: xor r11, rdi
    r11 = t8;

    // 0x141a11a71: imul r11, rdi
    r11 = t9;

    // 0x141a11a75: mov rcx, r11
    rcx = v4826;

    // 0x141a11a78: shr rcx, 0x3c
    rcx = t10;

    // 0x141a11a7c: mov rsi, r11
    rsi = v4826;

    // 0x141a11a7f: shr rsi, 0x20
    rsi = t11;

    // 0x141a11a83: shr rsi, cl
    rsi = t12;

    // 0x141a11a86: imul rax, rdx
    rax = t13;

    // 0x141a11a8a: xor rsi, r11
    rsi = t14;

    // 0x141a11a8d: imul rsi, rdi
    rsi = t15;

    // 0x141a11a91: xor rsi, rax
    rsi = t16;

    // 0x141a11a9e: mov rdi, r10
    rdi = v4110;

    // 0x141a11aa1: xor rdi, rdx
    rdi = t17;

    // 0x141a11aa4: imul rdi, rdx
    rdi = t18;

    // 0x141a11aa8: mov rcx, rdi
    rcx = v4888;

    // 0x141a11aab: shr rcx, 0x3c
    rcx = t19;

    // 0x141a11aaf: mov r11, rdi
    r11 = v4888;

    // 0x141a11ab2: shr r11, 0x20
    r11 = t20;

    // 0x141a11ab6: shr r11, cl
    r11 = t21;

    // 0x141a11ac3: xor rcx, rsi
    rcx = t22;

    // 0x141a11ac6: xor r11, rdi
    r11 = t23;

    // 0x141a11ac9: imul r11, rdx
    r11 = t24;

    // 0x141a11acd: xor r11, rax
    r11 = t25;

    // 0x141a11ada: xor rdx, r11
    rdx = t26;

    // 0x141a11add: or rdx, rcx
    rdx = t27;

    // 0x141a11aea: xor r10, rsi
    r10 = t28;

    // 0x141a11aed: imul r10, rsi
    r10 = t29;

    // 0x141a11af1: mov rcx, r10
    rcx = v4969;

    // 0x141a11af4: shr rcx, 0x3c
    rcx = t30;

    // 0x141a11af8: mov rdi, r10
    rdi = v4969;

    // 0x141a11afb: shr rdi, 0x20
    rdi = t31;

    // 0x141a11aff: shr rdi, cl
    rdi = t32;

    // 0x141a11b02: xor rdi, r10
    rdi = t33;

    // 0x141a11b05: imul rdi, rsi
    rdi = t34;

    // 0x141a11b09: xor rdi, rax
    rdi = t35;

    // 0x141a11b16: xor rax, rdi
    rax = t36;

    // 0x141a11b1d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2854;

    // 0x141a11b28: add r10, r13
    r10 = v4510;

    // 0x141a11b35: sub rsi, r10
    rsi = v5048;

    // 0x141a11b43: or rax, rdx
    rax = t37;

    // 0x141a11b46: sete al
    rax = t38;

    // 0x141a11b53: mov r13, qword ptr [rbp - 0x20]
    r13 = v4157;

    // 0x141a11b57: mov rdx, r13
    rdx = v5086;

    // 0x141a11b5d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3521;

    // 0x141a11b61: lea rdi, [r14 + r13]
    rdi = v5097;

    // 0x141a11b65: and rdi, rcx
    rdi = t39;

    // 0x141a11b68: mov rcx, r13
    rcx = v5086;

    // 0x141a11b6f: shr r14, 0x23
    r14 = t40;

    // 0x141a11b76: adc r14d, ecx
    r14 = t41;

    // 0x141a11b79: shl r14, 0x23
    r14 = t42;

    // 0x141a11b7d: or r14, rdi
    r14 = t43;

    // 0x141a11b8a: mov r11, r14
    r11 = v5148;

    // 0x141a11b8d: xor r11, rdx
    r11 = t44;

    // 0x141a11b90: imul r11, rdx
    r11 = t45;

    // 0x141a11b94: mov rcx, r11
    rcx = v5166;

    // 0x141a11b97: shr rcx, 0x3c
    rcx = t46;

    // 0x141a11b9b: mov rbx, r11
    rbx = v5166;

    // 0x141a11b9e: shr rbx, 0x20
    rbx = t47;

    // 0x141a11ba2: shr rbx, cl
    rbx = t48;

    // 0x141a11baf: mov r12, r14
    r12 = v5148;

    // 0x141a11bb2: xor r12, rdi
    r12 = t49;

    // 0x141a11bb5: imul r12, rdi
    r12 = t50;

    // 0x141a11bb9: mov rcx, r12
    rcx = v5206;

    // 0x141a11bbc: shr rcx, 0x3c
    rcx = t51;

    // 0x141a11bc0: mov r13, r12
    r13 = v5206;

    // 0x141a11bc3: shr r13, 0x20
    r13 = t52;

    // 0x141a11bc7: shr r13, cl
    r13 = t53;

    // 0x141a11bca: xor rbx, r11
    rbx = t54;

    // 0x141a11bcd: imul rbx, rdx
    rbx = t55;

    // 0x141a11bd1: xor r13, r12
    r13 = t56;

    // 0x141a11bd4: imul r13, rdi
    r13 = t57;

    // 0x141a11bd8: xor r13, rbx
    r13 = t58;

    // 0x141a11be5: xor rdx, r13
    rdx = t59;

    // 0x141a11bf2: mov r11, r14
    r11 = v5148;

    // 0x141a11bf5: xor r11, rdi
    r11 = t60;

    // 0x141a11bf8: imul r11, rdi
    r11 = t61;

    // 0x141a11bfc: mov rcx, r11
    rcx = v5284;

    // 0x141a11bff: shr rcx, 0x3c
    rcx = t62;

    // 0x141a11c03: mov r12, r11
    r12 = v5284;

    // 0x141a11c06: shr r12, 0x20
    r12 = t63;

    // 0x141a11c0a: shr r12, cl
    r12 = t64;

    // 0x141a11c0d: xor r12, r11
    r12 = t65;

    // 0x141a11c10: imul r12, rdi
    r12 = t66;

    // 0x141a11c14: xor r12, rbx
    r12 = t67;

    // 0x141a11c21: xor r11, r12
    r11 = t68;

    // 0x141a11c2e: mov r12, r14
    r12 = v5148;

    // 0x141a11c31: xor r12, rdi
    r12 = t69;

    // 0x141a11c34: imul r12, rdi
    r12 = t70;

    // 0x141a11c38: mov rcx, r12
    rcx = v5351;

    // 0x141a11c3b: shr rcx, 0x3c
    rcx = t71;

    // 0x141a11c3f: mov r13, r12
    r13 = v5351;

    // 0x141a11c42: shr r13, 0x20
    r13 = t72;

    // 0x141a11c46: shr r13, cl
    r13 = t73;

    // 0x141a11c49: or r11, rdx
    r11 = t74;

    // 0x141a11c4c: xor r13, r12
    r13 = t75;

    // 0x141a11c4f: imul r13, rdi
    r13 = t76;

    // 0x141a11c53: xor r13, rbx
    r13 = t77;

    // 0x141a11c60: xor rcx, r13
    rcx = t78;

    // 0x141a11c63: or rcx, r11
    rcx = t79;

    // 0x141a11c66: sete dl
    rdx = t80;

    // 0x141a11c69: or dl, al
    rdx = t81;

    // 0x141a11c75: mov rdi, r14
    rdi = v5148;

    // 0x141a11c78: xor rdi, rax
    rdi = t82;

    // 0x141a11c7b: imul rdi, rax
    rdi = t83;

    // 0x141a11c7f: mov rcx, rdi
    rcx = v5441;

    // 0x141a11c82: shr rcx, 0x3c
    rcx = t84;

    // 0x141a11c86: mov r11, rdi
    r11 = v5441;

    // 0x141a11c89: shr r11, 0x20
    r11 = t85;

    // 0x141a11c8d: shr r11, cl
    r11 = t86;

    // 0x141a11c90: movzx ecx, dl
    rcx = t87;

    // 0x141a11c96: mov rdx, rcx
    rdx = v5474;

    // 0x141a11c99: xor r11, rdi
    r11 = t88;

    // 0x141a11c9c: imul r11, rax
    r11 = t89;

    // 0x141a11ca0: xor r11, rbx
    r11 = t90;

    // 0x141a11ca7: mov rax, r11
    rax = v5494;

    // 0x141a11caa: sub rax, qword ptr [rbp - 0x40]
    rax = v5512;

    // 0x141a11cae: sub rax, r9
    rax = v5514;

    // 0x141a11cb1: sub rax, r8
    rax = v5522;

    // 0x141a11cb4: sub rax, rsi
    rax = v5530;

    // 0x141a11cc1: add rcx, rax
    rcx = t91;

    // 0x141a11cc4: add r10, qword ptr [rbp - 0x78]
    r10 = v4058;

    // 0x141a11cc8: add r10, rsi
    r10 = v5556;

    // 0x141a11cd8: mov r10, rdx
    r10 = v5481;

    // 0x141a11ce6: add rax, rcx
    rax = v5574;

    // 0x141a11ced: mov r11, qword ptr [rbp - 0x30]
    r11 = v4229;

    // 0x141a11cf1: or r11, qword ptr [rbp - 0x68]
    r11 = v4006;

    // 0x141a11cf5: mov rdx, r11
    rdx = v5620;

    // 0x141a11cfc: mov r8, qword ptr [rbp - 0x48]
    r8 = v4071;

    // 0x141a11d12: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3036;

    // 0x141a11d1d: mov r14, qword ptr [rbp - 0x90]
    r14 = v4142;

    // 0x141a11d24: mov rsi, r14
    rsi = v5670;

    // 0x141a11d2a: add rax, r8
    rax = v5640;

    // 0x141a11d2d: sub rsi, r8
    rsi = t92;

    // 0x141a11d3e: add rsi, r8
    rsi = v5689;

    // 0x141a11d46: add rax, rsi
    rax = v5681;

    // 0x141a11d49: sub r8, rsi
    r8 = v5699;

    // 0x141a11d4c: or r10, qword ptr [rbp - 0x28]
    r10 = v5058;

    // 0x141a11d50: mov rdx, r10
    rdx = v5731;

    // 0x141a11d57: or rdx, r15
    rdx = v4696;

    // 0x141a11d62: add r8, rax
    r8 = v5715;

    // 0x141a11d71: or r12, qword ptr [rbp - 0xd0]
    r12 = v2894;

    // 0x141a11d78: mov rax, qword ptr [rbp - 0x58]
    rax = v4298;

    // 0x141a11d7c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4084;

    // 0x141a11d83: sub rdx, rax
    rdx = v5803;

    // 0x141a11d86: or r12, r15
    r12 = v5794;

    // 0x141a11d89: or r12, r10
    r12 = v5813;

    // 0x141a11d8c: imul r12, rdx
    r12 = v5805;

    // 0x141a11d90: add r12, rax
    r12 = v5827;

    // 0x141a11d93: mov rax, qword ptr [rbp - 0x60]
    rax = v4097;

    // 0x141a11da9: add r10, rax
    r10 = v5839;

    // 0x141a11db6: mov rcx, r14
    rcx = v5670;

    // 0x141a11dfa: or r14, rax
    r14 = v5975;

    // 0x141a11e18: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3268;

    // 0x141a11e1f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5599;

    // 0x141a11e65: mov rsi, rdx
    rsi = v6162;

    // 0x141a11e68: sub rsi, qword ptr [rbp - 0x60]
    rsi = t93;

    // 0x141a11e6c: add rsi, rax
    rsi = v6168;

    // 0x141a11e73: add rsi, rcx
    rsi = v6176;

    // 0x141a11e7b: add r10, rsi
    r10 = v5851;

    // 0x141a11e7e: sub rdx, rsi
    rdx = v6162;

    // 0x141a11e86: add rdx, r10
    rdx = v6203;

    // 0x141a11e9e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3270;

    // 0x141a11ea5: sub rax, r9
    rax = v6244;

    // 0x141a11eb5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4006;

    // 0x141a11ecb: sub rdi, rcx
    rdi = v6279;

    // 0x141a11ece: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4229;

    // 0x141a11ed6: add rdi, rcx
    rdi = v6273;

    // 0x141a11eea: mov r10, qword ptr [rbp - 0x70]
    r10 = v3693;

    // 0x141a11efc: sub rcx, rax
    rcx = v6321;

    // 0x141a11f03: add rcx, rax
    rcx = v6317;

    // 0x141a11f06: mov rax, qword ptr [rbp - 0x50]
    rax = v4260;

    // 0x141a11f0a: sub rax, rcx
    rax = v6343;

    // 0x141a11f1e: add rbx, rcx
    rbx = v6335;

    // 0x141a11f21: mov rax, qword ptr [rbp - 0xa0]
    rax = v4714;

    // 0x141a11f28: sub rax, rbx
    rax = v6375;

    // 0x141a11f54: add r10, r14
    r10 = v6405;

    // 0x141a11f57: mov r11, qword ptr [rbp - 0x40]
    r11 = v5620;

    // 0x141a11f5f: sub r14, r10
    r14 = v6401;

    // 0x141a11f6c: add r12, r14
    r12 = v6429;

    // 0x141a11f6f: mov rdx, qword ptr [rbp - 8]
    rdx = v4533;

    // 0x141a11f77: sub r14, r12
    r14 = v6421;

    // 0x141a11f84: add rsi, r14
    rsi = v6453;

    // 0x141a11f8b: mov rcx, r15
    rcx = v4696;

    // 0x141a11f8e: or rcx, rdx
    rcx = v6439;

    // 0x141a11f91: mov r15, rdx
    r15 = v6439;

    // 0x141a11f9f: sub rdi, r9
    rdi = v6480;

    // 0x141a11fa2: add rdx, rcx
    rdx = v6488;

    // 0x141a11fa5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4157;

    // 0x141a11fa9: add rdi, r9
    rdi = v6508;

    // 0x141a11fac: sub rdi, rcx
    rdi = v6510;

    // 0x141a11faf: mov rax, qword ptr [rbp - 0x48]
    rax = v5731;

    // 0x141a11fb7: add rdi, rdx
    rdi = v6500;

    // 0x141a11fc1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4112;

    // 0x141a11fc8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4298;

    // 0x141a11fcc: sub rdx, rcx
    rdx = t94;

    // 0x141a11fd3: add rdx, rcx
    rdx = v6551;

    // 0x141a11fdd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4125;

    // 0x141a11ff6: add rdx, rdi
    rdx = v6586;

    // 0x141a11ff9: sub r9, rdi
    r9 = t95;

    // 0x141a1200a: mov rcx, r9
    rcx = v6606;

    // 0x141a1200d: add rcx, rdi
    rcx = v6620;

    // 0x141a12014: add rdx, rcx
    rdx = v6598;

    // 0x141a12017: sub rdi, rcx
    rdi = v6616;

    // 0x141a1201f: add rdi, rdx
    rdi = v6634;

    // 0x141a12029: add r8, rbx
    r8 = v6367;

    // 0x141a12036: sub rcx, r8
    rcx = v6681;

    // 0x141a12039: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5058;

    // 0x141a12041: mov rax, qword ptr [rbp - 0x80]
    rax = v5494;

    // 0x141a12045: sub rax, r8
    rax = v6697;

    // 0x141a12048: sub rax, rcx
    rax = v6699;

    // 0x141a12055: add rdx, rax
    rdx = t96;

    // 0x141a12058: add r8, qword ptr [rbp - 0x78]
    r8 = v4058;

    // 0x141a1205c: add r8, rcx
    r8 = v6725;

    // 0x141a1206c: mov r8, qword ptr [rbp - 0x88]
    r8 = v5481;

    // 0x141a12077: add rcx, rdx
    rcx = v6743;

    // 0x141a12090: sub r14, rsi
    r14 = v6445;

    // 0x141a1209d: add rdx, r14
    rdx = v6790;

    // 0x141a120a4: sub r14, rdx
    r14 = v6782;

    // 0x141a120b1: add rdi, r14
    rdi = v6812;

    // 0x141a120b8: add rcx, qword ptr [rbp - 0xd8]
    rcx = v2794;

    // 0x141a120bf: add rcx, r10
    rcx = v6826;

    // 0x141a120c2: add rcx, r12
    rcx = v6834;

    // 0x141a120c5: add rcx, rsi
    rcx = v6842;

    // 0x141a120c8: add rcx, rdx
    rcx = v6850;

    // 0x141a120cb: add rcx, rdi
    rcx = v6858;

    // 0x141a120df: mov r12, r13
    r12 = v6058;

    // 0x141a120e9: pop rbp
    rbp = v2057;

    // 0x140ba5496: mov rbp, rsp
    rbp = v6907;

    // 0x140ba54a0: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6532;

    // 0x140ba54a8: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x140ba54b0: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6757;

    // 0x140ba54ec: mov rsi, rdx
    rsi = v6986;

    // 0x140ba54f6: add rax, r15
    rax = t97;

    // 0x140ba5500: mov rcx, rdx
    rcx = v7009;

    // 0x140ba5503: mov r8, rdx
    r8 = v7009;

    // 0x140ba5506: sub rcx, rax
    rcx = t98;

    // 0x140ba5513: add rdx, rcx
    rdx = t99;

    // 0x140ba551a: add rdx, rax
    rdx = v7001;

    // 0x140ba5527: mov rcx, rdi
    rcx = v6929;

    // 0x140ba5534: mov rax, r12
    rax = v6892;

    // 0x140ba5537: mov r12, rdi
    r12 = v6929;

    // 0x140ba553a: mov r10, rdi
    r10 = v6929;

    // 0x140ba554c: or r12, rsi
    r12 = v7058;

    // 0x140ba5559: mov r9, r10
    r9 = v7069;

    // 0x140ba555c: xor r9, rdi
    r9 = v7108;

    // 0x140ba5563: mov rcx, r9
    rcx = v7119;

    // 0x140ba556a: mov rsi, r9
    rsi = v7119;

    // 0x140ba5581: mov rbx, r10
    rbx = v7069;

    // 0x140ba5584: xor r10, r14
    r10 = v7155;

    // 0x140ba558b: mov rcx, r10
    rcx = v7166;

    // 0x140ba5592: mov r9, r10
    r9 = v7166;

    // 0x140ba55b7: mov rdi, r9
    rdi = v7224;

    // 0x140ba55dd: mov r9, rbx
    r9 = v7157;

    // 0x140ba55e0: mov r10, rbx
    r10 = v7157;

    // 0x140ba55e3: xor r10, rsi
    r10 = v7257;

    // 0x140ba55ea: mov rcx, r10
    rcx = v7270;

    // 0x140ba55f1: mov rbx, r10
    rbx = v7270;

    // 0x140ba5628: mov rbx, r9
    rbx = v7259;

    // 0x140ba562b: xor rbx, rsi
    rbx = v7344;

    // 0x140ba5632: mov rcx, rbx
    rcx = v7355;

    // 0x140ba5639: mov r14, rbx
    r14 = v7355;

    // 0x140ba5666: mov rcx, qword ptr [rax]
    rcx = v6060;

    // 0x140ba5670: mov rcx, qword ptr [rax + 8]
    rcx = v5773;

    // 0x140ba5678: mov rcx, qword ptr [rax + 0x30]
    rcx = v5831;

    // 0x140ba5683: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x140ba568e: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140ba569c: mov rcx, qword ptr [rax + 0xe8]
    rcx = v6223;

    // 0x140ba56aa: mov r13, qword ptr [rax + 0x100]
    r13 = v2055;

    // 0x140ba56b1: mov rcx, qword ptr [rax + 0x150]
    rcx = v6567;

    // 0x140ba56db: mov rcx, qword ptr [rax + 0x170]
    rcx = v6654;

    // 0x140ba5726: mov rdx, r9
    rdx = v7259;

    // 0x140ba5729: xor rdx, r14
    rdx = v7614;

    // 0x140ba5730: mov rcx, rdx
    rcx = v7636;

    // 0x140ba5737: mov rax, rdx
    rax = v7636;

    // 0x140ba5741: imul r11, rdi
    r11 = v7208;

    // 0x140ba5758: mov rdx, r9
    rdx = v7259;

    // 0x140ba575b: xor rdx, rax
    rdx = v7688;

    // 0x140ba5762: mov rcx, rdx
    rcx = v7699;

    // 0x140ba5769: mov rax, rdx
    rax = v7699;

    // 0x140ba5778: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6933;

    // 0x140ba5784: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6986;

    // 0x140ba579e: shr r15d, 0xa
    r15 = t100;

    // 0x140ba57a2: xor r15b, 1
    r15 = t101;

    // 0x140ba57a6: or al, r15b
    rax = t102;

    // 0x140ba57ab: or dl, r15b
    rdx = t103;

    // 0x140ba57b1: mov r15, rcx
    r15 = v7742;

    // 0x140ba57bf: and al, 1
    rax = t104;

    // 0x140ba57c1: mul r8b
    rax = t105;

    // 0x140ba57c4: mov ecx, eax
    rcx = t106;

    // 0x140ba57c6: and dl, 1
    rdx = t107;

    // 0x140ba57c9: mov eax, edx
    rax = t108;

    // 0x140ba57cb: mul r8b
    rax = t109;

    // 0x140ba57db: mov r8, r13
    r8 = v7510;

    // 0x140ba57de: sub r8, rdi
    r8 = t110;

    // 0x140ba57e1: add r8, rdx
    r8 = t111;

    // 0x140ba57ee: add rdx, r8
    rdx = t112;

    // 0x140ba57f8: add bl, cl
    rbx = t113;

    // 0x140ba57fa: sub al, cl
    rax = t114;

    // 0x140ba57fc: mul sil
    rax = t115;

    // 0x140ba57ff: add al, bl
    rax = t116;

    // 0x140ba5815: mov r14, qword ptr [rbp - 0x90]
    r14 = v7484;

    // 0x140ba581c: sub r13, r14
    r13 = t117;

    // 0x140ba581f: add r13, rax
    r13 = t118;

    // 0x140ba582f: sub r13, rax
    r13 = t119;

    // 0x140ba583c: add rcx, r13
    rcx = t120;

    // 0x140ba5843: mov r13, r9
    r13 = v7758;

    // 0x140ba5849: add rax, rcx
    rax = v8008;

    // 0x140ba585a: mov rcx, rdi
    rcx = v8026;

    // 0x140ba5881: mov rax, rdi
    rax = v8026;

    // 0x140ba5898: mov r10, rdi
    r10 = v8026;

    // 0x140ba589b: mov r9, rdi
    r9 = v8026;

    // 0x140ba589e: xor r10, r8
    r10 = v8082;

    // 0x140ba58a5: mov rcx, r10
    rcx = v8095;

    // 0x140ba58ac: mov rdi, r10
    rdi = v8095;

    // 0x140ba58ba: or rax, rsi
    rax = v8041;

    // 0x140ba58c4: mov rsi, r9
    rsi = v8086;

    // 0x140ba58d1: xor rsi, r10
    rsi = v8151;

    // 0x140ba58d8: mov rcx, rsi
    rcx = v8160;

    // 0x140ba58df: mov r8, rsi
    r8 = v8160;

    // 0x140ba58f7: mov rsi, r15
    rsi = v8200;

    // 0x140ba5900: mov r12, r8
    r12 = v8196;

    // 0x140ba5925: mov r8, r9
    r8 = v8086;

    // 0x140ba5928: mov r10, r9
    r10 = v8086;

    // 0x140ba592f: xor r8, rdi
    r8 = v8247;

    // 0x140ba5936: mov rcx, r8
    rcx = v8271;

    // 0x140ba593d: mov r9, r8
    r9 = v8271;

    // 0x140ba5977: mov r8, r10
    r8 = v8251;

    // 0x140ba597a: xor r8, rdi
    r8 = v8357;

    // 0x140ba5981: mov rcx, r8
    rcx = v8368;

    // 0x140ba5988: mov r9, r8
    r9 = v8368;

    // 0x140ba59d5: imul rsi, r14
    rsi = v8204;

    // 0x140ba59e0: add rcx, rdx
    rcx = v8441;

    // 0x140ba59fb: mov r12, qword ptr [rbp - 0x20]
    r12 = v6933;

    // 0x140ba5a02: mov rcx, r15
    rcx = v8200;

    // 0x140ba5a27: mov r10, rax
    r10 = v8522;

    // 0x140ba5a2a: xor r10, r8
    r10 = v8574;

    // 0x140ba5a31: mov rcx, r10
    rcx = v8585;

    // 0x140ba5a38: mov rdi, r10
    rdi = v8585;

    // 0x140ba5a4c: mov rbx, rax
    rbx = v8522;

    // 0x140ba5a4f: xor rbx, r11
    rbx = v8614;

    // 0x140ba5a56: mov rcx, rbx
    rcx = v8625;

    // 0x140ba5a5d: mov rsi, rbx
    rsi = v8625;

    // 0x140ba5a96: mov r10, rax
    r10 = v8522;

    // 0x140ba5a99: xor r10, rdi
    r10 = v8692;

    // 0x140ba5aa0: mov rcx, r10
    rcx = v8714;

    // 0x140ba5aa7: mov r11, r10
    r11 = v8714;

    // 0x140ba5ad6: xor rax, r10
    rax = v8781;

    // 0x140ba5add: mov rcx, rax
    rcx = v8790;

    // 0x140ba5ae4: mov rbx, rax
    rbx = v8790;

    // 0x140ba5b17: mov r11, rax
    r11 = v8863;

    // 0x140ba5b22: or rdi, r8
    rdi = v8685;

    // 0x140ba5b4b: imul r15, r14
    r15 = v8566;

    // 0x140ba5b56: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7471;

    // 0x140ba5b5d: add rdx, rcx
    rdx = v8964;

    // 0x140ba5b71: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8537;

    // 0x140ba5b85: imul rdx, r14
    rdx = v9012;

    // 0x140ba5bb0: add r11, rax
    r11 = v9063;

    // 0x140ba5bcd: mov r10, r12
    r10 = v8526;

    // 0x140ba5bf8: add rcx, rdx
    rcx = v9127;

    // 0x140ba5c09: mov rax, qword ptr [rbp - 0xd8]
    rax = v7566;

    // 0x140ba5c10: mov rsi, rax
    rsi = v9160;

    // 0x140ba5c13: xor rsi, rdx
    rsi = v9158;

    // 0x140ba5c1a: mov rcx, rsi
    rcx = v9171;

    // 0x140ba5c21: mov r8, rsi
    r8 = v9171;

    // 0x140ba5c35: mov rbx, rax
    rbx = v9160;

    // 0x140ba5c38: mov r9, rax
    r9 = v9160;

    // 0x140ba5c3b: xor rbx, rdi
    rbx = v9200;

    // 0x140ba5c42: mov rcx, rbx
    rcx = v9213;

    // 0x140ba5c49: mov rax, rbx
    rax = v9213;

    // 0x140ba5c6b: mov rsi, r9
    rsi = v9204;

    // 0x140ba5c6e: xor rsi, rdx
    rsi = v9264;

    // 0x140ba5c75: mov rcx, rsi
    rcx = v9275;

    // 0x140ba5c7c: mov rdi, rsi
    rdi = v9275;

    // 0x140ba5c9a: mov rsi, r9
    rsi = v9204;

    // 0x140ba5c9d: xor rsi, rdx
    rsi = v9322;

    // 0x140ba5ca4: mov rcx, rsi
    rcx = v9333;

    // 0x140ba5cab: mov rbx, rsi
    rbx = v9333;

    // 0x140ba5d02: mov rbx, r9
    rbx = v9204;

    // 0x140ba5d05: xor rbx, rdi
    rbx = v9442;

    // 0x140ba5d0c: mov rcx, rbx
    rcx = v9453;

    // 0x140ba5d13: mov r12, rbx
    r12 = v9453;

    // 0x140ba5d45: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8522;

    // 0x140ba5d4c: xor rdi, rax
    rdi = v9519;

    // 0x140ba5d53: mov rcx, rdi
    rcx = v9530;

    // 0x140ba5d5a: mov r9, rdi
    r9 = v9530;

    // 0x140ba5d95: sub rdi, rsi
    rdi = v9630;

    // 0x140ba5d9c: add rdi, rsi
    rdi = v9606;

    // 0x140ba5d9f: mov rax, r9
    rax = v9588;

    // 0x140ba5da2: sub rax, rdi
    rax = v9652;

    // 0x140ba5dbc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7259;

    // 0x140ba5dc3: mov rbx, rdx
    rbx = v9674;

    // 0x140ba5dc6: xor rbx, r8
    rbx = v9672;

    // 0x140ba5dcd: mov rcx, rbx
    rcx = v9685;

    // 0x140ba5dd4: mov rax, rbx
    rax = v9685;

    // 0x140ba5de8: mov rsi, rdx
    rsi = v9674;

    // 0x140ba5deb: mov r15, rdx
    r15 = v9674;

    // 0x140ba5dee: xor rsi, r12
    rsi = v9714;

    // 0x140ba5df5: mov rcx, rsi
    rcx = v9727;

    // 0x140ba5dfc: mov rdx, rsi
    rdx = v9727;

    // 0x140ba5e14: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8903;

    // 0x140ba5e4e: mov rsi, r15
    rsi = v9718;

    // 0x140ba5e51: xor rsi, rax
    rsi = v9837;

    // 0x140ba5e58: mov rcx, rsi
    rcx = v9848;

    // 0x140ba5e5f: mov r8, rsi
    r8 = v9848;

    // 0x140ba5e8c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8972;

    // 0x140ba5eb1: mov rsi, r15
    rsi = v9718;

    // 0x140ba5eb4: xor rsi, rax
    rsi = v9940;

    // 0x140ba5ebb: mov rcx, rsi
    rcx = v9951;

    // 0x140ba5ec2: mov r8, rsi
    r8 = v9951;

    // 0x140ba5ed6: mov r9, qword ptr [rbp - 0x70]
    r9 = v9139;

    // 0x140ba5f15: mov r8, r15
    r8 = v9718;

    // 0x140ba5f18: xor r8, rsi
    r8 = v10057;

    // 0x140ba5f1f: mov rcx, r8
    rcx = v10068;

    // 0x140ba5f26: mov r10, r8
    r10 = v10068;

    // 0x140ba5f3e: mov rcx, r10
    rcx = v10108;

    // 0x140ba5f41: sub rcx, rdi
    rcx = v10126;

    // 0x140ba5f44: sub rcx, r14
    rcx = v10128;

    // 0x140ba5f5e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8086;

    // 0x140ba5f62: xor rsi, rdx
    rsi = v10154;

    // 0x140ba5f69: mov rcx, rsi
    rcx = v10165;

    // 0x140ba5f70: mov r11, rsi
    r11 = v10165;

    // 0x140ba5f99: sub r11, rdi
    r11 = v10205;

    // 0x140ba5f9c: mov rax, r11
    rax = v10247;

    // 0x140ba5f9f: sub rax, r14
    rax = v10255;

    // 0x140ba5fa2: sub rax, r9
    rax = v10257;

    // 0x140ba5fbc: mov rdx, r15
    rdx = v9718;

    // 0x140ba5fbf: xor rdx, rax
    rdx = v10283;

    // 0x140ba5fc6: mov rcx, rdx
    rcx = v10294;

    // 0x140ba5fcd: mov r10, rdx
    r10 = v10294;

    // 0x140ba5fec: mov rax, qword ptr [rbp - 0x10]
    rax = v8469;

    // 0x140ba6002: mov rax, r10
    rax = v10334;

    // 0x140ba6005: mov rbx, r10
    rbx = v10334;

    // 0x140ba6008: sub rax, rdi
    rax = v10383;

    // 0x140ba600b: sub rax, r14
    rax = v10387;

    // 0x140ba600e: sub rax, r9
    rax = v10395;

    // 0x140ba6011: sub rax, r8
    rax = v10403;

    // 0x140ba6021: mov r10, qword ptr [rbp - 0x80]
    r10 = v7596;

    // 0x140ba602b: mov r13, qword ptr [rbp - 0x20]
    r13 = v6933;

    // 0x140ba603e: mov r12, qword ptr [rbp - 0x58]
    r12 = v9588;

    // 0x140ba6057: sub r12, rdi
    r12 = v10480;

    // 0x140ba605a: sub r12, r14
    r12 = v10499;

    // 0x140ba605d: sub r12, r9
    r12 = v10507;

    // 0x140ba6060: sub r12, r8
    r12 = v10515;

    // 0x140ba6063: sub r12, rdx
    r12 = v10523;

    // 0x140ba6073: mov r12, qword ptr [rbp - 0x38]
    r12 = v8903;

    // 0x140ba608f: sub r11, r14
    r11 = v10588;

    // 0x140ba6092: sub r11, r9
    r11 = v10596;

    // 0x140ba6095: sub r11, r8
    r11 = v10604;

    // 0x140ba6098: sub r11, rdx
    r11 = v10612;

    // 0x140ba609b: sub r11, rax
    r11 = v10620;

    // 0x140ba60ab: add rdi, qword ptr [rbp - 0xe0]
    rdi = v7432;

    // 0x140ba60b2: add rdi, r14
    rdi = v10646;

    // 0x140ba60b5: add rdi, r9
    rdi = v10654;

    // 0x140ba60b8: add rdi, r8
    rdi = v10662;

    // 0x140ba60bb: add rdi, rdx
    rdi = v10670;

    // 0x140ba60be: add rdi, rax
    rdi = v10678;

    // 0x140ba60e7: add rdx, rcx
    rdx = v10696;

    // 0x140ba610c: mov r9, rdx
    r9 = v10791;

    // 0x140ba6120: mov rax, r13
    rax = v10440;

    // 0x140ba6146: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8086;

    // 0x140ba614d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v9559;

    // 0x140ba617d: sub r11, rsi
    r11 = v10918;

    // 0x140ba6180: add r9, r11
    r9 = v10909;

    // 0x140ba6183: add r11, qword ptr [rbp - 0x78]
    r11 = v7445;

    // 0x140ba6187: add rdi, rsi
    rdi = v10873;

    // 0x140ba618a: mov rax, r9
    rax = v10930;

    // 0x140ba618d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9612;

    // 0x140ba6195: sub r11, rax
    r11 = v10938;

    // 0x140ba6198: sub r9, rax
    r9 = v10930;

    // 0x140ba619b: add rdi, rax
    rdi = v10958;

    // 0x140ba619e: mov r10, qword ptr [rbp - 0x10]
    r10 = v10354;

    // 0x140ba61a2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10225;

    // 0x140ba61a6: or r10, rbx
    r10 = v10988;

    // 0x140ba61a9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9780;

    // 0x140ba61b0: mov r15, r8
    r15 = v10997;

    // 0x140ba61b3: or r15, r10
    r15 = v10990;

    // 0x140ba61ba: mov rsi, r15
    rsi = v11001;

    // 0x140ba61c5: sub r9, rsi
    r9 = v10970;

    // 0x140ba61c8: sub r11, rsi
    r11 = v10962;

    // 0x140ba61cb: add rdi, rsi
    rdi = v11032;

    // 0x140ba61ce: mov r13, qword ptr [rbp - 0x48]
    r13 = v10433;

    // 0x140ba61d6: sub r11, r9
    r11 = v11044;

    // 0x140ba61d9: add rdi, r9
    rdi = v11062;

    // 0x140ba61dc: mov rax, qword ptr [rbp - 0x28]
    rax = v10731;

    // 0x140ba61e0: mov rsi, rax
    rsi = v11082;

    // 0x140ba61e3: or rsi, r12
    rsi = v10551;

    // 0x140ba61f1: add rdi, r11
    rdi = v11104;

    // 0x140ba61f4: mov r12, qword ptr [rbp - 0x98]
    r12 = v7065;

    // 0x140ba61fb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10753;

    // 0x140ba6208: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8522;

    // 0x140ba620f: mov r14, qword ptr [rbp - 0x100]
    r14 = v9916;

    // 0x140ba6216: sub rdi, r14
    rdi = v11142;

    // 0x140ba6219: or r8, rdx
    r8 = v10956;

    // 0x140ba6220: mov r11, qword ptr [rbp - 0x128]
    r11 = v7458;

    // 0x140ba6227: sub r11, r14
    r11 = v11165;

    // 0x140ba622a: sub r11, r8
    r11 = v11167;

    // 0x140ba622d: sub rdi, r8
    rdi = v11146;

    // 0x140ba6230: add r8, r14
    r8 = v11144;

    // 0x140ba6233: mov r9, r11
    r9 = v11175;

    // 0x140ba623a: add r8, r9
    r8 = v11201;

    // 0x140ba623d: sub rdi, r9
    rdi = v11183;

    // 0x140ba6240: sub r11, r9
    r11 = v11175;

    // 0x140ba6247: add r8, rdi
    r8 = v11229;

    // 0x140ba624a: sub r11, rdi
    r11 = v11221;

    // 0x140ba6251: add r11, r8
    r11 = v11233;

    // 0x140ba6254: mov r10, r12
    r10 = v11116;

    // 0x140ba625c: mov rax, qword ptr [rbp - 0x68]
    rax = v8086;

    // 0x140ba6260: mov rdi, rax
    rdi = v11274;

    // 0x140ba6288: or r8, rdi
    r8 = v11318;

    // 0x140ba628b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9559;

    // 0x140ba6292: mov rdi, rcx
    rdi = v11341;

    // 0x140ba62b5: add r9, r8
    r9 = v11334;

    // 0x140ba62b8: sub r11, r8
    r11 = v11357;

    // 0x140ba62bb: mov rax, r14
    rax = v11144;

    // 0x140ba62be: add rax, r11
    rax = v11369;

    // 0x140ba62c1: add r11, qword ptr [rbp - 0x130]
    r11 = v7497;

    // 0x140ba62c8: mov rdi, rax
    rdi = v11379;

    // 0x140ba62cb: mov r12, rdx
    r12 = v10956;

    // 0x140ba62d2: add r9, rdi
    r9 = v11399;

    // 0x140ba62d5: sub r11, rdi
    r11 = v11387;

    // 0x140ba62d8: sub rax, rdi
    rax = v11379;

    // 0x140ba62db: mov rdi, r11
    rdi = v11411;

    // 0x140ba62e2: add r9, rdi
    r9 = v11429;

    // 0x140ba62e5: sub rax, rdi
    rax = v11419;

    // 0x140ba62e8: sub r11, rdi
    r11 = v11411;

    // 0x140ba62ef: add r9, rax
    r9 = v11457;

    // 0x140ba62f2: sub r11, rax
    r11 = v11449;

    // 0x140ba62f5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11086;

    // 0x140ba6300: add r11, r9
    r11 = v11461;

    // 0x140ba6314: mov rax, qword ptr [rbp - 0xf0]
    rax = v10816;

    // 0x140ba6322: mov r14, rcx
    r14 = v11341;

    // 0x140ba6325: add r8, rax
    r8 = v11504;

    // 0x140ba6328: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10836;

    // 0x140ba633c: mov rdx, rdi
    rdx = v11540;

    // 0x140ba6343: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9780;

    // 0x140ba634a: mov r10, rcx
    r10 = v11554;

    // 0x140ba634d: or r10, rbx
    r10 = v10988;

    // 0x140ba6350: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7259;

    // 0x140ba635a: sub r11, rdx
    r11 = v11567;

    // 0x140ba636e: mov rax, qword ptr [rbp - 0x68]
    rax = v8086;

    // 0x140ba6375: sub rax, rdx
    rax = v11599;

    // 0x140ba6378: sub rax, r10
    rax = v11607;

    // 0x140ba637e: sub rdi, rdx
    rdi = v11540;

    // 0x140ba6381: add rdx, r8
    rdx = v11520;

    // 0x140ba6384: sub rdi, r10
    rdi = v11631;

    // 0x140ba6387: sub r11, r10
    r11 = v11585;

    // 0x140ba638a: add rdx, r10
    rdx = v11639;

    // 0x140ba638d: mov r8, rax
    r8 = v11623;

    // 0x140ba6395: sub rdi, r8
    rdi = v11647;

    // 0x140ba6398: sub r11, r8
    r11 = v11655;

    // 0x140ba639b: sub rax, r8
    rax = v11623;

    // 0x140ba639e: add rdx, r8
    rdx = v11663;

    // 0x140ba63a5: sub r11, rdi
    r11 = v11685;

    // 0x140ba63a8: sub rax, rdi
    rax = v11693;

    // 0x140ba63ab: add rdx, rdi
    rdx = v11701;

    // 0x140ba63b3: sub rax, r11
    rax = v11721;

    // 0x140ba63b6: add rdx, r11
    rdx = v11729;

    // 0x140ba63cb: add rdi, rax
    rdi = v11759;

    // 0x140ba63ce: mov r8, qword ptr [rbp - 0x98]
    r8 = v7065;

    // 0x140ba63dc: mov rdx, r12
    rdx = v11397;

    // 0x140ba63df: or rdx, r13
    rdx = v11060;

    // 0x140ba63e2: or rdx, r14
    rdx = v11518;

    // 0x140ba63e5: mov r9, r14
    r9 = v11518;

    // 0x140ba63e8: or rdx, qword ptr [rbp - 0x78]
    rdx = v10990;

    // 0x140ba63ec: mov rax, qword ptr [rbp - 0x138]
    rax = v7512;

    // 0x140ba63f3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7566;

    // 0x140ba63fa: sub rax, rdi
    rax = v11817;

    // 0x140ba63fd: or rdx, rcx
    rdx = v11554;

    // 0x140ba6400: mov r14, rcx
    r14 = v11554;

    // 0x140ba6403: or rdx, rsi
    rdx = v11477;

    // 0x140ba6406: mov rbx, rsi
    rbx = v11477;

    // 0x140ba640d: add rdx, rdi
    rdx = v11819;

    // 0x140ba6417: mov r12, r8
    r12 = v11779;

    // 0x140ba643f: mov r8, qword ptr [rbp - 0x80]
    r8 = v10704;

    // 0x140ba6484: imul rdi, rax
    rdi = v12013;

    // 0x140ba6492: mul rdx
    rax = v12019;

    // 0x140ba6495: add rdx, rdi
    rdx = v12015;

    // 0x140ba64b2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7538;

    // 0x140ba64bd: mov r8, qword ptr [rbp - 0x148]
    r8 = v7525;

    // 0x140ba64cb: add rdx, r8
    rdx = v12062;

    // 0x140ba64ce: add rdx, rdi
    rdx = v12056;

    // 0x140ba6500: mov rdi, r9
    rdi = v11808;

    // 0x140ba6515: mov r11, qword ptr [rbp - 0x88]
    r11 = v8522;

    // 0x140ba653c: sub r10, r11
    r10 = v12154;

    // 0x140ba653f: add rax, r10
    rax = v12119;

    // 0x140ba6542: add r10, qword ptr [rbp - 0x150]
    r10 = v7551;

    // 0x140ba6549: mov rdi, rax
    rdi = v12166;

    // 0x140ba6551: sub r10, rdi
    r10 = v12174;

    // 0x140ba6554: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11001;

    // 0x140ba655c: sub rax, rdi
    rax = v12166;

    // 0x140ba655f: sub rax, rcx
    rax = v12202;

    // 0x140ba6566: sub r10, rcx
    r10 = v12188;

    // 0x140ba6569: sub r10, rax
    r10 = v12222;

    // 0x140ba6570: add r9, r11
    r9 = v12140;

    // 0x140ba6573: add r9, rdi
    r9 = v12184;

    // 0x140ba6576: add r9, rcx
    r9 = v12198;

    // 0x140ba6579: add r9, rax
    r9 = v12218;

    // 0x140ba657c: add r9, r10
    r9 = v12238;

    // 0x140ba657f: mov r11, r12
    r11 = v11870;

    // 0x140ba658a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9588;

    // 0x140ba658e: mov r10, qword ptr [rbp - 0x120]
    r10 = v9398;

    // 0x140ba65a5: mov r15, r14
    r15 = v11836;

    // 0x140ba65ac: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10108;

    // 0x140ba65b3: sub rsi, rax
    rsi = v12325;

    // 0x140ba65c3: mov r12, qword ptr [rbp - 0x50]
    r12 = v10225;

    // 0x140ba65cb: mov rdi, qword ptr [rbp - 0x118]
    rdi = v10205;

    // 0x140ba65d9: mov rbx, qword ptr [rbp - 0x108]
    rbx = v10573;

    // 0x140ba65e0: sub rbx, rsi
    rbx = v12369;

    // 0x140ba65e6: sub rdi, rsi
    rdi = v12359;

    // 0x140ba65f6: add rsi, r10
    rsi = v12297;

    // 0x140ba65f9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10480;

    // 0x140ba6603: mov r14, qword ptr [rbp - 0x10]
    r14 = v10354;

    // 0x140ba660b: sub rdi, r9
    rdi = v12415;

    // 0x140ba661b: mov r13, qword ptr [rbp - 0x38]
    r13 = v10551;

    // 0x140ba6623: sub rbx, r9
    rbx = v12379;

    // 0x140ba6626: sub rbx, rsi
    rbx = v12453;

    // 0x140ba663d: add r10, rax
    r10 = v12479;

    // 0x140ba6640: add r10, rcx
    r10 = v12487;

    // 0x140ba6643: add r10, r9
    r10 = v12495;

    // 0x140ba6646: add r10, rsi
    r10 = v12503;

    // 0x140ba6656: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10731;

    // 0x140ba665e: add rax, rdi
    rax = v12521;

    // 0x140ba6672: lea rsi, [r8 + rax]
    rsi = v12554;

    // 0x140ba667b: sub r8, rsi
    r8 = v12136;

    // 0x140ba6688: lea rdi, [r8 + rcx]
    rdi = v12570;

    // 0x140ba6690: sub r8, rdi
    r8 = v12562;

    // 0x140ba669d: add r9, r8
    r9 = v12586;

    // 0x140ba66a4: sub r8, r9
    r8 = v12578;

    // 0x140ba66b1: lea r10, [r8 + r11]
    r10 = v12608;

    // 0x140ba66b9: sub r8, r10
    r8 = v12600;

    // 0x140ba66bc: add rax, r8
    rax = v12554;

    // 0x140ba66c4: sub r8, rax
    r8 = v12616;

    // 0x140ba66c7: add rcx, r8
    rcx = v12570;

    // 0x140ba66ce: sub r8, rcx
    r8 = v12636;

    // 0x140ba66d1: add r8, r11
    r8 = v12608;

    // 0x140ba66d8: add rdx, qword ptr [rbp - 0x90]
    rdx = v7484;

    // 0x140ba66df: add rdx, rsi
    rdx = v12676;

    // 0x140ba66e2: add rdx, rdi
    rdx = v12684;

    // 0x140ba66e5: add rdx, r9
    rdx = v12692;

    // 0x140ba66e8: add rdx, r10
    rdx = v12700;

    // 0x140ba66eb: add rdx, rax
    rdx = v12708;

    // 0x140ba66ee: add rdx, rcx
    rdx = v12716;

    // 0x140ba66f1: add rdx, r8
    rdx = v12724;

    // 0x140ba6705: mov r12, qword ptr [rbp - 0x98]
    r12 = v7065;

    // 0x140ba6713: pop rbp
    rbp = v6902;

    // 0x14046ff6f: mov rsp, r12
    rsp = v12758;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11108;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11253;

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
    r9 = v11483;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11771;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11851;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12274;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12792;

    // 0x14014ff7b: mov rax, rcx
    rax = v12786;

    // 0x14014ff88: mov r10, rsi
    r10 = v12920;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12928;

    // 0x14014ff96: mov rcx, r10
    rcx = v12928;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12842;

    // 0x14014ffa3: xor rbx, r10
    rbx = v12950;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v12966;

    // 0x14014ffb1: or rax, r9
    rax = v12816;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v13015;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v13017;

    // 0x140150003: sub r9, rdx
    r9 = v13037;

    // 0x140150006: mov rdx, rax
    rdx = v12984;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t121;
    *(uint8_t*)0x7fff001fee4e = t122;
    *(uint8_t*)0x7fff001fee4d = t123;
    *(uint8_t*)0x7fff001fee4c = t124;
    *(uint8_t*)0x7fff001fee4b = t125;
    *(uint8_t*)0x7fff001fee4a = t126;
    *(uint8_t*)0x7fff001fee49 = t127;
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
    *(uint8_t*)0x7fff001fee77 = t128;
    *(uint8_t*)0x7fff001fee76 = t129;
    *(uint8_t*)0x7fff001fee75 = t130;
    *(uint8_t*)0x7fff001fee74 = t131;
    *(uint8_t*)0x7fff001fee73 = t132;
    *(uint8_t*)0x7fff001fee72 = t133;
    *(uint8_t*)0x7fff001fee71 = t134;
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
    *(uint8_t*)0x7fff001fee97 = t135;
    *(uint8_t*)0x7fff001fee96 = t136;
    *(uint8_t*)0x7fff001fee95 = t137;
    *(uint8_t*)0x7fff001fee94 = t138;
    *(uint8_t*)0x7fff001fee93 = t139;
    *(uint8_t*)0x7fff001fee92 = t140;
    *(uint8_t*)0x7fff001fee91 = t141;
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
    *(uint8_t*)0x7fff001feecf = t142;
    *(uint8_t*)0x7fff001feece = t143;
    *(uint8_t*)0x7fff001feecd = t144;
    *(uint8_t*)0x7fff001feecc = t145;
    *(uint8_t*)0x7fff001feecb = t146;
    *(uint8_t*)0x7fff001feeca = t147;
    *(uint8_t*)0x7fff001feec9 = t148;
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
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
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
    *(uint8_t*)0x7fff001fef2f = t156;
    *(uint8_t*)0x7fff001fef2e = t157;
    *(uint8_t*)0x7fff001fef2d = t158;
    *(uint8_t*)0x7fff001fef2c = t159;
    *(uint8_t*)0x7fff001fef2b = t160;
    *(uint8_t*)0x7fff001fef2a = t161;
    *(uint8_t*)0x7fff001fef29 = t162;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t163;
    *(uint8_t*)0x7fff001fef3e = t164;
    *(uint8_t*)0x7fff001fef3d = t165;
    *(uint8_t*)0x7fff001fef3c = t166;
    *(uint8_t*)0x7fff001fef3b = t167;
    *(uint8_t*)0x7fff001fef3a = t168;
    *(uint8_t*)0x7fff001fef39 = t169;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t170;
    *(uint8_t*)0x7fff001fef46 = t171;
    *(uint8_t*)0x7fff001fef45 = t172;
    *(uint8_t*)0x7fff001fef44 = t173;
    *(uint8_t*)0x7fff001fef43 = t174;
    *(uint8_t*)0x7fff001fef42 = t175;
    *(uint8_t*)0x7fff001fef41 = t176;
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
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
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
    *(uint8_t*)0x7fff001fef97 = t184;
    *(uint8_t*)0x7fff001fef96 = t185;
    *(uint8_t*)0x7fff001fef95 = t186;
    *(uint8_t*)0x7fff001fef94 = t187;
    *(uint8_t*)0x7fff001fef93 = t188;
    *(uint8_t*)0x7fff001fef92 = t189;
    *(uint8_t*)0x7fff001fef91 = t190;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t191;
    *(uint8_t*)0x7fff001fef9e = t192;
    *(uint8_t*)0x7fff001fef9d = t193;
    *(uint8_t*)0x7fff001fef9c = t194;
    *(uint8_t*)0x7fff001fef9b = t195;
    *(uint8_t*)0x7fff001fef9a = t196;
    *(uint8_t*)0x7fff001fef99 = t197;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t198;
    *(uint8_t*)0x7fff001fefb6 = t199;
    *(uint8_t*)0x7fff001fefb5 = t200;
    *(uint8_t*)0x7fff001fefb4 = t201;
    *(uint8_t*)0x7fff001fefb3 = t202;
    *(uint8_t*)0x7fff001fefb2 = t203;
    *(uint8_t*)0x7fff001fefb1 = t204;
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

    // 0x1403eb399: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14225214a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14225215b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a11397: push rbp
    *(uint8_t*)0x7fff001fee37 = t177;
    *(uint8_t*)0x7fff001fee36 = t178;
    *(uint8_t*)0x7fff001fee35 = t179;
    *(uint8_t*)0x7fff001fee34 = t180;
    *(uint8_t*)0x7fff001fee33 = t181;
    *(uint8_t*)0x7fff001fee32 = t182;
    *(uint8_t*)0x7fff001fee31 = t183;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a113f0: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x77f59c09d12c82a0;

    // 0x141a11403: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xdb22069843b5c37a;

    // 0x141a1141a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xdb22069843b5c379;

    // 0x141a11421: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v2894;

    // 0x141a11435: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2920;

    // 0x141a11453: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x141a11467: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x141a11488: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x141a114ec: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x141a11507: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3165;

    // 0x141a11545: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3249;

    // 0x141a115e7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3270;

    // 0x141a11633: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
    *(uint64_t*)0x7fff001fee20 = v3521;

    // 0x141a11637: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x141a1163f: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3547;

    // 0x141a1164b: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3564;

    // 0x141a11652: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3579;

    // 0x141a116a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaca2860b6fbdab64;

    // 0x141a116b1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3693;

    // 0x141a116ca: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe10767a13b12e3e;

    // 0x141a117c0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4006;

    // 0x141a117da: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3268;

    // 0x141a117e4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4058;

    // 0x141a117ec: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t212;
    *(uint8_t*)0x7fff001fedee = t213;
    *(uint8_t*)0x7fff001feded = t214;
    *(uint8_t*)0x7fff001fedec = t215;
    *(uint8_t*)0x7fff001fedeb = t216;
    *(uint8_t*)0x7fff001fedea = t217;
    *(uint8_t*)0x7fff001fede9 = t218;
    *(uint64_t*)0x7fff001fede8 = v4071;

    // 0x141a117f4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t219;
    *(uint8_t*)0x7fff001fed9e = t220;
    *(uint8_t*)0x7fff001fed9d = t221;
    *(uint8_t*)0x7fff001fed9c = t222;
    *(uint8_t*)0x7fff001fed9b = t223;
    *(uint8_t*)0x7fff001fed9a = t224;
    *(uint8_t*)0x7fff001fed99 = t225;
    *(uint64_t*)0x7fff001fed98 = v4084;

    // 0x141a11802: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t226;
    *(uint8_t*)0x7fff001fedd6 = t227;
    *(uint8_t*)0x7fff001fedd5 = t228;
    *(uint8_t*)0x7fff001fedd4 = t229;
    *(uint8_t*)0x7fff001fedd3 = t230;
    *(uint8_t*)0x7fff001fedd2 = t231;
    *(uint8_t*)0x7fff001fedd1 = t232;
    *(uint64_t*)0x7fff001fedd0 = v4097;

    // 0x141a11814: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t233;
    *(uint8_t*)0x7fff001fed7e = t234;
    *(uint8_t*)0x7fff001fed7d = t235;
    *(uint8_t*)0x7fff001fed7c = t236;
    *(uint8_t*)0x7fff001fed7b = t237;
    *(uint8_t*)0x7fff001fed7a = t238;
    *(uint8_t*)0x7fff001fed79 = t239;
    *(uint64_t*)0x7fff001fed78 = v4112;

    // 0x141a11822: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t240;
    *(uint8_t*)0x7fff001fed76 = t241;
    *(uint8_t*)0x7fff001fed75 = t242;
    *(uint8_t*)0x7fff001fed74 = t243;
    *(uint8_t*)0x7fff001fed73 = t244;
    *(uint8_t*)0x7fff001fed72 = t245;
    *(uint8_t*)0x7fff001fed71 = t246;
    *(uint64_t*)0x7fff001fed70 = v4125;

    // 0x141a1183b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4142;

    // 0x141a1184a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4157;

    // 0x141a1188a: mov qword ptr [rcx + r12], r14
    *(uint64_t*)0x7fff001fed50 = v4216;

    // 0x141a11894: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4229;

    // 0x141a118a2: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4260;

    // 0x141a11986: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4510;

    // 0x141a1198d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4533;

    // 0x141a119a5: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v4298;

    // 0x141a119dd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd6f870acda4adfb4;

    // 0x141a11a19: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4714;

    // 0x141a11b3b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5058;

    // 0x141a11b73: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5101;

    // 0x141a11b76: adc r14d, ecx
    *(bytes<0>*)<sym> = t247;

    // 0x141a11c90: movzx ecx, dl
    *(bytes<0>*)<sym> = t248;
    *(bytes<0>*)<sym> = t249;

    // 0x141a11ca3: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t250;
    *(uint8_t*)0x7fff001fedb6 = t251;
    *(uint8_t*)0x7fff001fedb5 = t252;
    *(uint8_t*)0x7fff001fedb4 = t253;
    *(uint8_t*)0x7fff001fedb3 = t254;
    *(uint8_t*)0x7fff001fedb2 = t255;
    *(uint8_t*)0x7fff001fedb1 = t256;
    *(uint64_t*)0x7fff001fedb0 = v5494;

    // 0x141a11cdb: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5481;

    // 0x141a11ce9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5599;

    // 0x141a11cf8: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5620;

    // 0x141a11d53: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5731;

    // 0x141a11d5a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5751;

    // 0x141a11dd0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a11dd8: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x141a11dff: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a11e0c: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a11e16: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141a11e23: mov qword ptr [r13], rsi
    *(uint64_t*)0x7fff001fee40 = v6060;

    // 0x141a11e27: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
    *(uint64_t*)0x7fff001fee48 = v5773;

    // 0x141a11e2b: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
    *(uint64_t*)0x7fff001fee70 = v5831;

    // 0x141a11e39: test edx, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x141a11e89: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v6223;

    // 0x141a11fba: mov qword ptr [r13 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6532;

    // 0x141a11fd6: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v6567;

    // 0x141a12022: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
    *(uint64_t*)0x7fff001fefb0 = v6654;

    // 0x141a1207a: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6757;

    // 0x140ba5495: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v6902;

    // 0x140ba54b8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6933;

    // 0x140ba54d3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe41d41f2c259f71f;

    // 0x140ba54d6: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140ba54e6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe41d41f2c259f720;

    // 0x140ba54ef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6986;

    // 0x140ba5541: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7058;

    // 0x140ba55c4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba55c7: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ba5602: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7235;

    // 0x140ba5613: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba5616: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ba5659: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba565c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7065;

    // 0x140ba5669: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x5;
    *(uint8_t*)0x7fff001fed56 = 0xf5;
    *(uint8_t*)0x7fff001fed55 = 0x11;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x94;
    *(uint8_t*)0x7fff001fed52 = 0x18;
    *(uint8_t*)0x7fff001fed51 = 0x92;
    *(uint64_t*)0x7fff001fed50 = v7432;

    // 0x140ba5674: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t299;
    *(uint8_t*)0x7fff001fedbe = t300;
    *(uint8_t*)0x7fff001fedbd = t301;
    *(uint8_t*)0x7fff001fedbc = t302;
    *(uint8_t*)0x7fff001fedbb = t303;
    *(uint8_t*)0x7fff001fedba = t304;
    *(uint8_t*)0x7fff001fedb9 = t305;
    *(uint64_t*)0x7fff001fedb8 = v7445;

    // 0x140ba567c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t306;
    *(uint8_t*)0x7fff001fed0e = t307;
    *(uint8_t*)0x7fff001fed0d = t308;
    *(uint8_t*)0x7fff001fed0c = t309;
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint64_t*)0x7fff001fed08 = v7458;

    // 0x140ba568a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7471;

    // 0x140ba5695: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v7484;

    // 0x140ba56a3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t313;
    *(uint8_t*)0x7fff001fed06 = t314;
    *(uint8_t*)0x7fff001fed05 = t315;
    *(uint8_t*)0x7fff001fed04 = t316;
    *(uint8_t*)0x7fff001fed03 = t317;
    *(uint8_t*)0x7fff001fed02 = t318;
    *(uint8_t*)0x7fff001fed01 = t319;
    *(uint64_t*)0x7fff001fed00 = v7497;

    // 0x140ba56b8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t320;
    *(uint8_t*)0x7fff001fecfe = t321;
    *(uint8_t*)0x7fff001fecfd = t322;
    *(uint8_t*)0x7fff001fecfc = t323;
    *(uint8_t*)0x7fff001fecfb = t324;
    *(uint8_t*)0x7fff001fecfa = t325;
    *(uint8_t*)0x7fff001fecf9 = t326;
    *(uint64_t*)0x7fff001fecf8 = v7512;

    // 0x140ba56c6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7525;

    // 0x140ba56d4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7538;

    // 0x140ba56e2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t327;
    *(uint8_t*)0x7fff001fece6 = t328;
    *(uint8_t*)0x7fff001fece5 = t329;
    *(uint8_t*)0x7fff001fece4 = t330;
    *(uint8_t*)0x7fff001fece3 = t331;
    *(uint8_t*)0x7fff001fece2 = t332;
    *(uint8_t*)0x7fff001fece1 = t333;
    *(uint64_t*)0x7fff001fece0 = v7551;

    // 0x140ba56f7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7566;

    // 0x140ba5702: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140ba5711: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7596;

    // 0x140ba571f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7259;

    // 0x140ba579e: shr r15d, 0xa
    *(bytes<0>*)<sym> = t334;

    // 0x140ba57c4: mov ecx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x140ba57c9: mov eax, edx
    *(bytes<0>*)<sym> = t336;

    // 0x140ba5805: mov byte ptr [rdx + rdi], al
    *(uint8_t*)0x7fff001fecd0 = t337;
    *(uint8_t*)0x7fff001fecd0 = t337;

    // 0x140ba5888: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8041;

    // 0x140ba5910: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba5917: mov dword ptr [rbp - 0x60], r11d
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x140ba592b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8086;

    // 0x140ba5951: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v8219;

    // 0x140ba5961: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba596a: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140ba59a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba59af: mov dword ptr [rbp - 0x3c], edi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x140ba59cb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8469;

    // 0x140ba5a09: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8537;

    // 0x140ba5a8f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8522;

    // 0x140ba5abb: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8672;

    // 0x140ba5b11: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba5b1a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ba5b2b: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140ba5b34: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v8903;

    // 0x140ba5b60: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8972;

    // 0x140ba5bfb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9139;

    // 0x140ba5cdc: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x7b;
    *(uint8_t*)0x7fff001fed16 = 0x43;
    *(uint8_t*)0x7fff001fed15 = 0x30;
    *(uint8_t*)0x7fff001fed14 = 0x6b;
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x7d;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v9398;

    // 0x140ba5d34: cmp r12, rax
    *(bytes<0>*)<sym> = 0x45ae9e2f36c51c4d;

    // 0x140ba5d67: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9559;

    // 0x140ba5d79: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x24;
    *(uint8_t*)0x7fff001fedde = 0x34;
    *(uint8_t*)0x7fff001feddd = 0x61;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0x62;
    *(uint8_t*)0x7fff001fedda = 0xe5;
    *(uint8_t*)0x7fff001fedd9 = 0x6c;
    *(uint64_t*)0x7fff001fedd8 = v9588;

    // 0x140ba5d87: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9612;

    // 0x140ba5e1b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9780;

    // 0x140ba5e35: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf52c4c3075f768cc;

    // 0x140ba5e3e: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140ba5e7f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcc2f2115782b654d;

    // 0x140ba5e94: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9916;

    // 0x140ba5ea1: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140ba5eda: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9982;

    // 0x140ba5efc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1fb8b9c455b9fc89;

    // 0x140ba5f05: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140ba5f3a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xe4;
    *(uint8_t*)0x7fff001fedc6 = 0x7c;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0xe0;
    *(uint8_t*)0x7fff001fedc3 = 0xd2;
    *(uint8_t*)0x7fff001fedc2 = 0x71;
    *(uint8_t*)0x7fff001fedc1 = 0xc6;
    *(uint64_t*)0x7fff001fedc0 = v10108;

    // 0x140ba5f85: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x22;
    *(uint8_t*)0x7fff001fed1e = 0x1f;
    *(uint8_t*)0x7fff001fed1d = 0xd9;
    *(uint8_t*)0x7fff001fed1c = 0x15;
    *(uint8_t*)0x7fff001fed1b = 0xb8;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v10205;

    // 0x140ba5f91: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10225;

    // 0x140ba5ff3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10354;

    // 0x140ba5ff7: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x140ba6049: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10433;

    // 0x140ba6050: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xe6;
    *(uint8_t*)0x7fff001fed26 = 0x91;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0xb;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0x26;
    *(uint8_t*)0x7fff001fed21 = 0xd2;
    *(uint64_t*)0x7fff001fed20 = v10480;

    // 0x140ba607e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10551;

    // 0x140ba6085: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x9;
    *(uint8_t*)0x7fff001fed2e = 0xf5;
    *(uint8_t*)0x7fff001fed2d = 0xe1;
    *(uint8_t*)0x7fff001fed2c = 0x73;
    *(uint8_t*)0x7fff001fed2b = 0x51;
    *(uint8_t*)0x7fff001fed2a = 0xbd;
    *(uint8_t*)0x7fff001fed29 = 0xb;
    *(uint64_t*)0x7fff001fed28 = v10573;

    // 0x140ba60d2: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10704;

    // 0x140ba60df: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10731;

    // 0x140ba60ea: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0x3b;
    *(uint8_t*)0x7fff001fedd5 = 0x2e;
    *(uint8_t*)0x7fff001fedd4 = 0xee;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0x84;
    *(uint8_t*)0x7fff001fedd1 = 0x7e;
    *(uint64_t*)0x7fff001fedd0 = v10753;

    // 0x140ba610f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xda;
    *(uint8_t*)0x7fff001fed3e = 0xa0;
    *(uint8_t*)0x7fff001fed3d = 0xd8;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0x2f;
    *(uint8_t*)0x7fff001fed3a = 0xf7;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v10791;

    // 0x140ba6126: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0x4f;
    *(uint8_t*)0x7fff001fed45 = 0x4e;
    *(uint8_t*)0x7fff001fed44 = 0x49;
    *(uint8_t*)0x7fff001fed43 = 0x4c;
    *(uint8_t*)0x7fff001fed42 = 0x16;
    *(uint8_t*)0x7fff001fed41 = 0x28;
    *(uint64_t*)0x7fff001fed40 = v10816;

    // 0x140ba613a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xf6;
    *(uint8_t*)0x7fff001fee1e = 0x7f;
    *(uint8_t*)0x7fff001fee1d = 0xab;
    *(uint8_t*)0x7fff001fee1c = 0x92;
    *(uint8_t*)0x7fff001fee1b = 0x6;
    *(uint8_t*)0x7fff001fee1a = 0x7a;
    *(uint8_t*)0x7fff001fee19 = 0x7f;
    *(uint64_t*)0x7fff001fee18 = v10836;

    // 0x140ba61b6: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10990;

    // 0x140ba61bd: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11001;

    // 0x140ba61e6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11086;

    // 0x140ba61ff: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa6;
    *(uint8_t*)0x7fff001fee46 = 0x3b;
    *(uint8_t*)0x7fff001fee45 = 0x2e;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0x84;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v11118;

    // 0x140ba6203: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11108;

    // 0x140ba6257: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11253;

    // 0x140ba6303: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11483;

    // 0x140ba63d5: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11771;

    // 0x140ba6410: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11851;

    // 0x140ba64d1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12066;

    // 0x140ba64d9: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12079;

    // 0x140ba6582: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12274;

    // 0x140ba6661: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12535;

    // 0x14046ff72: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x14046ff77;

    // 0x14046ff7f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14046ff83;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t338;
    *(uint8_t*)0x7fff001feff6 = t339;
    *(uint8_t*)0x7fff001feff5 = t340;
    *(uint8_t*)0x7fff001feff4 = t341;
    *(uint8_t*)0x7fff001feff3 = t342;
    *(uint8_t*)0x7fff001feff2 = t343;
    *(uint8_t*)0x7fff001feff1 = t344;
    *(uint64_t*)0x7fff001feff0 = v12798;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t345;
    *(uint8_t*)0x7fff001fefee = t346;
    *(uint8_t*)0x7fff001fefed = t347;
    *(uint8_t*)0x7fff001fefec = t348;
    *(uint8_t*)0x7fff001fefeb = t349;
    *(uint8_t*)0x7fff001fefea = t350;
    *(uint8_t*)0x7fff001fefe9 = t351;
    *(uint64_t*)0x7fff001fefe8 = v12806;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t352;
    *(uint8_t*)0x7fff001fefe6 = t353;
    *(uint8_t*)0x7fff001fefe5 = t354;
    *(uint8_t*)0x7fff001fefe4 = t355;
    *(uint8_t*)0x7fff001fefe3 = t356;
    *(uint8_t*)0x7fff001fefe2 = t357;
    *(uint8_t*)0x7fff001fefe1 = t358;
    *(uint64_t*)0x7fff001fefe0 = v12838;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12836;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25564: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
