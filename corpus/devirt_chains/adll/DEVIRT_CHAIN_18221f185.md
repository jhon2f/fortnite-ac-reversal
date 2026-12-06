# Devirtualized pseudocode — chain adll_18221f185

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221f185` |
| seed | `0xe46dd1104d2e81fe` |
| insns_emulated | `971` |
| expected_insns | `880` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 857 |
| raw mem_writes | 1181 |
| stmts after lifting | 2038 |
| constant-only writes before fold | 1216 |
| constant-only writes after fold  | 1216 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 545 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x158483e83fe2a07a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3272 - v2805)
    t3 = (v2824 - v3703)
    t4 = (v3705 - v3732)
    t5 = (v3747 + v3739)
    t6 = (v3732 + v3703)
    t7 = (v4773 ^ v4769)
    t8 = (v4775 * v4769)
    t9 = (v4786 >> 0x3c)
   t10 = (v4795 >> 0x20)
   t11 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t12 = (v4813 ^ v4811)
   t13 = (v4817 * v4811)
   t14 = (v4828 >> 0x3c)
   t15 = (v4837 >> 0x20)
   t16 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t17 = (v4804 ^ v4782)
   t18 = (v4853 * v4769)
   t19 = (v4846 ^ v4824)
   t20 = (v4864 * v4811)
   t21 = (v4860 ^ v4871)
   t22 = (v4882 ^ v4875)
   t23 = (v4893 ^ v4891)
   t24 = (v4897 * v4891)
   t25 = (v4908 >> 0x3c)
   t26 = (v4917 >> 0x20)
   t27 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t28 = (v4926 ^ v4904)
   t29 = (v4933 * v4891)
   t30 = (v4940 ^ v4871)
   t31 = (v4951 ^ v4944)
   t32 = (v4953 | v4884)
   t33 = concat(0x2b5720, ((v5005 == 1) ? 0x1 : 0x0))
   t34 = (v5011 ^ v5009)
   t35 = (v5013 * v5009)
   t36 = (v5024 >> 0x3c)
   t37 = (v5033 >> 0x20)
   t38 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
   t39 = (v5042 ^ v5020)
   t40 = (v5056 * v5009)
   t41 = (v5063 ^ v4871)
   t42 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
   t43 = (v5099 ^ v5095)
   t44 = (v5101 * v5095)
   t45 = (v5112 >> 0x3c)
   t46 = (v5121 >> 0x20)
   t47 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
   t48 = (v5130 ^ v5108)
   t49 = (v5157 * v5095)
   t50 = (v5164 ^ v4871)
   t51 = (v5168 - v4761)
   t52 = (v5193 ^ v5191)
   t53 = (v5195 * v5191)
   t54 = (v5206 >> 0x3c)
   t55 = (v5215 >> 0x20)
   t56 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
   t57 = (v5231 + v5183)
   t58 = (v5224 ^ v5202)
   t59 = (v5241 * v5191)
   t60 = (v5254 ^ v5252)
   t61 = (v5256 * v5252)
   t62 = (v5267 >> 0x3c)
   t63 = (v5276 >> 0x20)
   t64 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t65 = (v5285 ^ v5263)
   t66 = (v5292 * v5252)
   t67 = (v5299 ^ v5248)
   t68 = (v5310 ^ v5303)
   t69 = (v5321 ^ v5319)
   t70 = (v5325 * v5319)
   t71 = (v5336 >> 0x3c)
   t72 = (v5345 >> 0x20)
   t73 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t74 = (v5354 ^ v5332)
   t75 = (v5361 * v5319)
   t76 = (v5368 ^ v5248)
   t77 = (v5379 ^ v5372)
   t78 = (v5381 | v5312)
   t79 = concat(extract<63:8>(v5312), ((v5445 == 1) ? 0x1 : 0x0))
   t80 = (v5451 ^ v5449)
   t81 = (v5455 * v5449)
   t82 = (v5466 >> 0x3c)
   t83 = (v5475 >> 0x20)
   t84 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
   t85 = concat(extract<63:8>(v5312), 0x0)
   t86 = (v5484 ^ v5462)
   t87 = (v5498 * v5449)
   t88 = (v5505 ^ v5248)
   t89 = concat(0x0, ((v5524 == 1) ? 0x1 : 0x0))
   t90 = (v5453 ^ v5614)
   t91 = (v5616 * v5614)
   t92 = (v5627 >> 0x3c)
   t93 = (v5636 >> 0x20)
   t94 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t95 = (v5645 ^ v5623)
   t96 = (v5652 * v5614)
   t97 = (v5659 ^ v5248)
   t98 = (v5663 - v4761)
   t99 = (v5702 + v5694)
  t100 = (v5774 - v5772)
  t101 = (v5776 - v5765)
  t102 = (v5792 + v5784)
  t103 = concat(extract<63:8>(v5784), 0x1)
  t104 = concat(extract<63:8>(v5784), 0x15)
  t105 = (v5991 - v5827)
  t106 = (v6007 + v5999)
  t107 = (v5827 + v6017)
  t108 = (v6083 - v6085)
  t109 = (v6085 + v6111)
  t110 = (v5947 - v6115)
  t111 = (v6134 + v6127)
  t112 = (v6150 - v6115)
  t113 = -(v6164)
  t114 = (v6200 + v6192)
  t115 = (v2820 - v5772)
  t116 = (v6249 - v6251)
  t117 = (v6261 + v6253)
  t118 = (v6284 - v6286)
  t119 = (v5962 - v6286)
  t120 = -(v6310)
  t121 = (v6302 - v6332)
  t122 = (v5889 + v6340)
  t123 = (v6340 + v6277)
  t124 = (v6364 - v6271)
  t125 = (v6380 + v6372)
  t126 = (v6271 + v5949)
  t127 = (v6410 - v6332)
  t128 = (v6458 + v6448)
  t129 = (v6328 + v6310)
  t130 = (v6530 - v6522)
  t131 = (v6656 - v6654)
  t132 = (v6684 - v6676)
  t133 = (v6698 - v6676)
  t134 = (v6676 + v6694)
  t135 = (v6700 - v6694)
  t136 = (v6668 - v6724)
  t137 = concat(extract<63:8>(v6724), 0x14)
  t138 = concat(extract<63:8>(v6861), 0x1)
  t139 = concat(extract<63:8>(v6861), 0x0)
  t140 = (v7365 * v7363)
  t141 = (v7371 >> 0x20)
  t142 = (v7380 >> 0x3c)
  t143 = (v7373 >> (zext<64>(extract<7:0>(v7382)) & 0x3f))
  t144 = (v7389 ^ v7367)
  t145 = (v7396 * v7363)
  t146 = (v7403 ^ v7255)
  t147 = (v7414 * v7407)
  t148 = (v7420 ^ v7416)
  t149 = (v7407 * v7437)
  t150 = (v7443 ^ v7439)
  t151 = (v7462 * v7361)
  t152 = extract<127:64>((zext<?>(v7462) * 0x6e0005d2))
  t153 = extract<63:0>(bvudiv(concat(v7465, v7464), zext<?>(v7265)))
  t154 = extract<63:0>(bvurem(concat(v7465, v7464), zext<?>(v7265)))
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2820)
  t233 = extract<55:48>(v2820)
  t234 = extract<47:40>(v2820)
  t235 = extract<39:32>(v2820)
  t236 = extract<31:24>(v2820)
  t237 = extract<23:16>(v2820)
  t238 = extract<15:8>(v2820)
  t239 = extract<63:56>(v2880)
  t240 = extract<55:48>(v2880)
  t241 = extract<47:40>(v2880)
  t242 = extract<39:32>(v2880)
  t243 = extract<31:24>(v2880)
  t244 = extract<23:16>(v2880)
  t245 = extract<15:8>(v2880)
  t246 = extract<63:56>(v2963)
  t247 = extract<55:48>(v2963)
  t248 = extract<47:40>(v2963)
  t249 = extract<39:32>(v2963)
  t250 = extract<31:24>(v2963)
  t251 = extract<23:16>(v2963)
  t252 = extract<15:8>(v2963)
  t253 = extract<63:56>(v2976)
  t254 = extract<55:48>(v2976)
  t255 = extract<47:40>(v2976)
  t256 = extract<39:32>(v2976)
  t257 = extract<31:24>(v2976)
  t258 = extract<23:16>(v2976)
  t259 = extract<15:8>(v2976)
  t260 = extract<63:56>(v2989)
  t261 = extract<55:48>(v2989)
  t262 = extract<47:40>(v2989)
  t263 = extract<39:32>(v2989)
  t264 = extract<31:24>(v2989)
  t265 = extract<23:16>(v2989)
  t266 = extract<15:8>(v2989)
  t267 = extract<63:56>(v3002)
  t268 = extract<55:48>(v3002)
  t269 = extract<47:40>(v3002)
  t270 = extract<39:32>(v3002)
  t271 = extract<31:24>(v3002)
  t272 = extract<23:16>(v3002)
  t273 = extract<15:8>(v3002)
  t274 = extract<63:56>(v3015)
  t275 = extract<55:48>(v3015)
  t276 = extract<47:40>(v3015)
  t277 = extract<39:32>(v3015)
  t278 = extract<31:24>(v3015)
  t279 = extract<23:16>(v3015)
  t280 = extract<15:8>(v3015)
  t281 = extract<63:56>(v3028)
  t282 = extract<55:48>(v3028)
  t283 = extract<47:40>(v3028)
  t284 = extract<39:32>(v3028)
  t285 = extract<31:24>(v3028)
  t286 = extract<23:16>(v3028)
  t287 = extract<15:8>(v3028)
  t288 = extract<63:56>(v3054)
  t289 = extract<55:48>(v3054)
  t290 = extract<47:40>(v3054)
  t291 = extract<39:32>(v3054)
  t292 = extract<31:24>(v3054)
  t293 = extract<23:16>(v3054)
  t294 = extract<15:8>(v3054)
  t295 = extract<63:56>(v3067)
  t296 = extract<55:48>(v3067)
  t297 = extract<47:40>(v3067)
  t298 = extract<39:32>(v3067)
  t299 = extract<31:24>(v3067)
  t300 = extract<23:16>(v3067)
  t301 = extract<15:8>(v3067)
  t302 = extract<63:56>(v2805)
  t303 = extract<55:48>(v2805)
  t304 = extract<47:40>(v2805)
  t305 = extract<39:32>(v2805)
  t306 = extract<31:24>(v2805)
  t307 = extract<23:16>(v2805)
  t308 = extract<15:8>(v2805)
  t309 = extract<63:56>(v3775)
  t310 = extract<55:48>(v3775)
  t311 = extract<47:40>(v3775)
  t312 = extract<39:32>(v3775)
  t313 = extract<31:24>(v3775)
  t314 = extract<23:16>(v3775)
  t315 = extract<15:8>(v3775)
  t316 = (v5067 - v5074)
  t317 = (v5509 - v5516)
  t318 = extract<63:56>((v2820 - v5772))
  t319 = extract<55:48>((v2820 - v5772))
  t320 = extract<47:40>((v2820 - v5772))
  t321 = extract<39:32>((v2820 - v5772))
  t322 = extract<31:24>((v2820 - v5772))
  t323 = extract<23:16>((v2820 - v5772))
  t324 = extract<15:8>((v2820 - v5772))
  t325 = extract<63:56>(v5901)
  t326 = extract<55:48>(v5901)
  t327 = extract<47:40>(v5901)
  t328 = extract<39:32>(v5901)
  t329 = extract<31:24>(v5901)
  t330 = extract<23:16>(v5901)
  t331 = extract<15:8>(v5901)
  t332 = extract<63:56>(v6046)
  t333 = extract<55:48>(v6046)
  t334 = extract<47:40>(v6046)
  t335 = extract<39:32>(v6046)
  t336 = extract<31:24>(v6046)
  t337 = extract<23:16>(v6046)
  t338 = extract<15:8>(v6046)
  t339 = extract<63:56>(v6230)
  t340 = extract<55:48>(v6230)
  t341 = extract<47:40>(v6230)
  t342 = extract<39:32>(v6230)
  t343 = extract<31:24>(v6230)
  t344 = extract<23:16>(v6230)
  t345 = extract<15:8>(v6230)
  t346 = extract<63:56>(v6848)
  t347 = extract<55:48>(v6848)
  t348 = extract<47:40>(v6848)
  t349 = extract<39:32>(v6848)
  t350 = extract<31:24>(v6848)
  t351 = extract<23:16>(v6848)
  t352 = extract<15:8>(v6848)
  t353 = extract<63:56>(v6861)
  t354 = extract<55:48>(v6861)
  t355 = extract<47:40>(v6861)
  t356 = extract<39:32>(v6861)
  t357 = extract<31:24>(v6861)
  t358 = extract<23:16>(v6861)
  t359 = extract<15:8>(v6861)
  t360 = extract<63:56>(v6402)
  t361 = extract<55:48>(v6402)
  t362 = extract<47:40>(v6402)
  t363 = extract<39:32>(v6402)
  t364 = extract<31:24>(v6402)
  t365 = extract<23:16>(v6402)
  t366 = extract<15:8>(v6402)
  t367 = extract<63:56>(v6498)
  t368 = extract<55:48>(v6498)
  t369 = extract<47:40>(v6498)
  t370 = extract<39:32>(v6498)
  t371 = extract<31:24>(v6498)
  t372 = extract<23:16>(v6498)
  t373 = extract<15:8>(v6498)
  t374 = extract<63:56>(v6798)
  t375 = extract<55:48>(v6798)
  t376 = extract<47:40>(v6798)
  t377 = extract<39:32>(v6798)
  t378 = extract<31:24>(v6798)
  t379 = extract<23:16>(v6798)
  t380 = extract<15:8>(v6798)
  t381 = extract<63:56>(v7291)
  t382 = extract<55:48>(v7291)
  t383 = extract<47:40>(v7291)
  t384 = extract<39:32>(v7291)
  t385 = extract<31:24>(v7291)
  t386 = extract<23:16>(v7291)
  t387 = extract<15:8>(v7291)
  t388 = extract<63:56>(v7281)
  t389 = extract<55:48>(v7281)
  t390 = extract<47:40>(v7281)
  t391 = extract<39:32>(v7281)
  t392 = extract<31:24>(v7281)
  t393 = extract<23:16>(v7281)
  t394 = extract<15:8>(v7281)
  t395 = extract<63:56>(v7247)
  t396 = extract<55:48>(v7247)
  t397 = extract<47:40>(v7247)
  t398 = extract<39:32>(v7247)
  t399 = extract<31:24>(v7247)
  t400 = extract<23:16>(v7247)
  t401 = extract<15:8>(v7247)
  t402 = (v7303 & v7422)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18229930e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822a6acc: mov rbp, rsp
    rbp = v2770;

    // 0x1822a6ad6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822a6ae1: mov r15, qword ptr [r12 + 8]
    r15 = v2056;

    // 0x1822a6af2: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1822a6af7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1822a6b06: mov rdi, rax
    rdi = v2824;

    // 0x1822a6b09: sub rdi, r9
    rdi = t1;

    // 0x1822a6b38: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x1822a6b7d: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2049;

    // 0x1822a6b89: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x1822a6b92: mov rdx, qword ptr [r12 + 0x68]
    rdx = v2050;

    // 0x1822a6b9e: mov rdx, qword ptr [r12 + 0xd8]
    rdx = v2059;

    // 0x1822a6baa: mov rdx, qword ptr [r12 + 0x118]
    rdx = v2058;

    // 0x1822a6bb9: mov rdx, qword ptr [r12 + 0x130]
    rdx = v2057;

    // 0x1822a6bc5: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x1822a6bd1: mov rdx, qword ptr [r12 + 0x160]
    rdx = v2048;

    // 0x1822a6bdd: mov rdx, qword ptr [r12 + 0x168]
    rdx = v2051;

    // 0x1822a6bec: mov r8, qword ptr [r12 + 0x188]
    r8 = v2598;

    // 0x1822a6bf4: mov rdx, qword ptr [r12 + 0x190]
    rdx = v2652;

    // 0x1822a6c0a: mov r10, r9
    r10 = v3084;

    // 0x1822a6c1c: mov r11, r10
    r11 = v3121;

    // 0x1822a6c23: or rdi, r11
    rdi = v3088;

    // 0x1822a6c4f: or r9, rdi
    r9 = v3178;

    // 0x1822a6c6f: mov rdi, rax
    rdi = v2824;

    // 0x1822a6c97: mov rdi, rax
    rdi = v2824;

    // 0x1822a6c9e: sub rdi, r15
    rdi = t2;

    // 0x1822a6cb6: mov r10, rax
    r10 = v2824;

    // 0x1822a6cbc: mov r9, r10
    r9 = v3319;

    // 0x1822a6cd6: add rdi, r11
    rdi = v3351;

    // 0x1822a6d24: mov r15, qword ptr [rbp - 0x10]
    r15 = v2910;

    // 0x1822a6d28: imul r13, r15
    r13 = v3425;

    // 0x1822a6d62: mov r14, rbx
    r14 = v3495;

    // 0x1822a6d79: sub r9, r11
    r9 = v3519;

    // 0x1822a6d93: add r13, r11
    r13 = v3545;

    // 0x1822a6d9a: add r13, rbx
    r13 = v3564;

    // 0x1822a6dce: mov r9, r8
    r9 = v3624;

    // 0x1822a6df5: imul r8, r15
    r8 = v3664;

    // 0x1822a6e03: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2976;

    // 0x1822a6e07: sub rax, rbx
    rax = t3;

    // 0x1822a6e0a: mov rdx, rcx
    rdx = v2957;

    // 0x1822a6e22: sub rax, rdx
    rax = t4;

    // 0x1822a6e2f: add r10, rax
    r10 = t5;

    // 0x1822a6e32: mov r8, r11
    r8 = v3603;

    // 0x1822a6e3d: add rdx, rbx
    rdx = t6;

    // 0x1822a6e40: add rdx, r10
    rdx = v3767;

    // 0x1822a6e51: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2807;

    // 0x1822a6e58: mov r14, rdx
    r14 = v3796;

    // 0x1822a6e62: mov rcx, r14
    rcx = v3807;

    // 0x1822a6e69: mov rbx, r14
    rbx = v3807;

    // 0x1822a6e7d: mov r10, rdx
    r10 = v3796;

    // 0x1822a6e87: mov rcx, r10
    rcx = v3847;

    // 0x1822a6e8e: mov rax, r10
    rax = v3847;

    // 0x1822a6ec0: mov rbx, rdx
    rbx = v3796;

    // 0x1822a6eca: mov rcx, rbx
    rcx = v3926;

    // 0x1822a6ed1: mov r14, rbx
    r14 = v3926;

    // 0x1822a6ee2: add r8, r9
    r8 = v3632;

    // 0x1822a6f0b: mov r14, rdx
    r14 = v3796;

    // 0x1822a6f15: mov rcx, r14
    rcx = v4021;

    // 0x1822a6f1c: mov r15, r14
    r15 = v4021;

    // 0x1822a6f30: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3378;

    // 0x1822a6f72: mov rbx, rdx
    rbx = v3796;

    // 0x1822a6f7c: mov rcx, rbx
    rcx = v4139;

    // 0x1822a6f83: mov r14, rbx
    r14 = v4139;

    // 0x1822a6fb7: mov r9, rcx
    r9 = v4223;

    // 0x1822a6fc4: mov rbx, rdx
    rbx = v3796;

    // 0x1822a6fce: mov rcx, rbx
    rcx = v4238;

    // 0x1822a6fd5: mov r10, rbx
    r10 = v4238;

    // 0x1822a6fdc: shr r10, cl
    r10 = v4253;

    // 0x1822a6ffa: mov rbx, rdx
    rbx = v3796;

    // 0x1822a6ffd: mov r14, rdx
    r14 = v3796;

    // 0x1822a7007: mov rcx, rbx
    rcx = v4309;

    // 0x1822a700e: mov rdi, rbx
    rdi = v4309;

    // 0x1822a702f: mov rdx, rax
    rdx = v4358;

    // 0x1822a7043: mov rbx, r14
    rbx = v4300;

    // 0x1822a704d: mov rcx, rbx
    rcx = v4389;

    // 0x1822a7054: mov r10, rbx
    r10 = v4389;

    // 0x1822a7072: mov rbx, r14
    rbx = v4300;

    // 0x1822a7075: mov r15, r14
    r15 = v4300;

    // 0x1822a707f: mov rcx, rbx
    rcx = v4449;

    // 0x1822a7086: mov r14, rbx
    r14 = v4449;

    // 0x1822a70bb: mov rbx, rax
    rbx = v4518;

    // 0x1822a70d6: mov r14, qword ptr [rbp - 0x10]
    r14 = v2910;

    // 0x1822a70ee: sub r10, r11
    r10 = v4588;

    // 0x1822a70f1: imul r10, rax
    r10 = v4590;

    // 0x1822a70f5: mov rax, rcx
    rax = v4480;

    // 0x1822a7103: mov rsi, rcx
    rsi = v4625;

    // 0x1822a7110: mov rbx, r15
    rbx = v4440;

    // 0x1822a711a: mov rcx, rbx
    rcx = v4640;

    // 0x1822a7121: mov rdx, rbx
    rdx = v4640;

    // 0x1822a7154: add r10, r11
    r10 = v4598;

    // 0x1822a7157: mov rcx, rdx
    rcx = v4711;

    // 0x1822a716e: add r9, r10
    r9 = v4729;

    // 0x1822a717b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3028;

    // 0x1822a717f: mov r11, rdi
    r11 = v4771;

    // 0x1822a7182: xor r11, r10
    r11 = t7;

    // 0x1822a7185: imul r11, r10
    r11 = t8;

    // 0x1822a7189: mov rcx, r11
    rcx = v4782;

    // 0x1822a718c: shr rcx, 0x3c
    rcx = t9;

    // 0x1822a7190: mov rdx, r11
    rdx = v4782;

    // 0x1822a7193: shr rdx, 0x20
    rdx = t10;

    // 0x1822a7197: shr rdx, cl
    rdx = t11;

    // 0x1822a71a4: mov rbx, rdi
    rbx = v4771;

    // 0x1822a71a7: mov r8, rdi
    r8 = v4771;

    // 0x1822a71aa: xor rbx, rsi
    rbx = t12;

    // 0x1822a71ad: imul rbx, rsi
    rbx = t13;

    // 0x1822a71b1: mov rcx, rbx
    rcx = v4824;

    // 0x1822a71b4: shr rcx, 0x3c
    rcx = t14;

    // 0x1822a71b8: mov rdi, rbx
    rdi = v4824;

    // 0x1822a71bb: shr rdi, 0x20
    rdi = t15;

    // 0x1822a71bf: shr rdi, cl
    rdi = t16;

    // 0x1822a71c2: xor rdx, r11
    rdx = t17;

    // 0x1822a71c5: imul rdx, r10
    rdx = t18;

    // 0x1822a71c9: xor rdi, rbx
    rdi = t19;

    // 0x1822a71cc: imul rdi, rsi
    rdi = t20;

    // 0x1822a71d0: xor rdx, rdi
    rdx = t21;

    // 0x1822a71dd: xor r10, rdx
    r10 = t22;

    // 0x1822a71ea: mov rsi, r8
    rsi = v4815;

    // 0x1822a71ed: mov r14, r8
    r14 = v4815;

    // 0x1822a71f0: xor rsi, rdx
    rsi = t23;

    // 0x1822a71f3: imul rsi, rdx
    rsi = t24;

    // 0x1822a71f7: mov rcx, rsi
    rcx = v4904;

    // 0x1822a71fa: shr rcx, 0x3c
    rcx = t25;

    // 0x1822a71fe: mov r11, rsi
    r11 = v4904;

    // 0x1822a7201: shr r11, 0x20
    r11 = t26;

    // 0x1822a7205: shr r11, cl
    r11 = t27;

    // 0x1822a7208: xor r11, rsi
    r11 = t28;

    // 0x1822a720b: imul r11, rdx
    r11 = t29;

    // 0x1822a720f: xor r11, rdi
    r11 = t30;

    // 0x1822a721c: xor rcx, r11
    rcx = t31;

    // 0x1822a721f: mov rax, qword ptr [rbp - 0x58]
    rax = v2822;

    // 0x1822a7225: mov r8, qword ptr [rbp - 0x20]
    r8 = v2878;

    // 0x1822a7244: or rcx, r10
    rcx = t32;

    // 0x1822a7247: sete bl
    rbx = t33;

    // 0x1822a7254: mov r10, r14
    r10 = v4895;

    // 0x1822a7257: xor r10, rsi
    r10 = t34;

    // 0x1822a725a: imul r10, rsi
    r10 = t35;

    // 0x1822a725e: mov rcx, r10
    rcx = v5020;

    // 0x1822a7261: shr rcx, 0x3c
    rcx = t36;

    // 0x1822a7265: mov r11, r10
    r11 = v5020;

    // 0x1822a7268: shr r11, 0x20
    r11 = t37;

    // 0x1822a726c: shr r11, cl
    r11 = t38;

    // 0x1822a7272: xor r11, r10
    r11 = t39;

    // 0x1822a7275: imul r11, rsi
    r11 = t40;

    // 0x1822a7279: xor r11, rdi
    r11 = t41;

    // 0x1822a728b: sete sil
    rsi = t42;

    // 0x1822a728f: mov r15, rsi
    r15 = v5091;

    // 0x1822a729c: mov r8, r14
    r8 = v4895;

    // 0x1822a729f: mov r11, r14
    r11 = v4895;

    // 0x1822a72a2: xor r11, rsi
    r11 = t43;

    // 0x1822a72a5: imul r11, rsi
    r11 = t44;

    // 0x1822a72a9: mov rcx, r11
    rcx = v5108;

    // 0x1822a72ac: shr rcx, 0x3c
    rcx = t45;

    // 0x1822a72b0: mov r10, r11
    r10 = v5108;

    // 0x1822a72b3: shr r10, 0x20
    r10 = t46;

    // 0x1822a72b7: shr r10, cl
    r10 = t47;

    // 0x1822a72c4: xor r10, r11
    r10 = t48;

    // 0x1822a72c7: imul r10, rsi
    r10 = t49;

    // 0x1822a72cb: xor r10, rdi
    r10 = t50;

    // 0x1822a72ce: sub r10, r9
    r10 = t51;

    // 0x1822a72d1: sub r10, rdx
    r10 = v5175;

    // 0x1822a72de: mov rbx, r14
    rbx = v4895;

    // 0x1822a72e1: xor rbx, r11
    rbx = t52;

    // 0x1822a72e4: imul rbx, r11
    rbx = t53;

    // 0x1822a72e8: mov rcx, rbx
    rcx = v5202;

    // 0x1822a72eb: shr rcx, 0x3c
    rcx = t54;

    // 0x1822a72ef: mov rdi, rbx
    rdi = v5202;

    // 0x1822a72f2: shr rdi, 0x20
    rdi = t55;

    // 0x1822a72f6: shr rdi, cl
    rdi = t56;

    // 0x1822a7303: add rsi, r10
    rsi = t57;

    // 0x1822a7306: xor rdi, rbx
    rdi = t58;

    // 0x1822a7309: imul rdi, r11
    rdi = t59;

    // 0x1822a7317: mov r11, r14
    r11 = v4895;

    // 0x1822a731a: xor r11, r10
    r11 = t60;

    // 0x1822a731d: imul r11, r10
    r11 = t61;

    // 0x1822a7321: mov rcx, r11
    rcx = v5263;

    // 0x1822a7324: shr rcx, 0x3c
    rcx = t62;

    // 0x1822a7328: mov r14, r11
    r14 = v5263;

    // 0x1822a732b: shr r14, 0x20
    r14 = t63;

    // 0x1822a732f: shr r14, cl
    r14 = t64;

    // 0x1822a7332: xor r14, r11
    r14 = t65;

    // 0x1822a7335: imul r14, r10
    r14 = t66;

    // 0x1822a7339: xor r14, rdi
    r14 = t67;

    // 0x1822a7346: xor rbx, r14
    rbx = t68;

    // 0x1822a7353: mov r11, r8
    r11 = v5097;

    // 0x1822a7356: mov r13, r8
    r13 = v5097;

    // 0x1822a7359: xor r11, r10
    r11 = t69;

    // 0x1822a735c: imul r11, r10
    r11 = t70;

    // 0x1822a7360: mov rcx, r11
    rcx = v5332;

    // 0x1822a7363: shr rcx, 0x3c
    rcx = t71;

    // 0x1822a7367: mov r14, r11
    r14 = v5332;

    // 0x1822a736a: shr r14, 0x20
    r14 = t72;

    // 0x1822a736e: shr r14, cl
    r14 = t73;

    // 0x1822a7371: xor r14, r11
    r14 = t74;

    // 0x1822a7374: imul r14, r10
    r14 = t75;

    // 0x1822a7378: xor r14, rdi
    r14 = t76;

    // 0x1822a7385: xor rcx, r14
    rcx = t77;

    // 0x1822a738f: mov r8, qword ptr [rbp - 0x40]
    r8 = v3495;

    // 0x1822a739a: add r10, r9
    r10 = v4761;

    // 0x1822a73b6: or rcx, rbx
    rcx = t78;

    // 0x1822a73b9: sete bl
    rbx = t79;

    // 0x1822a73c6: mov r15, r13
    r15 = v5323;

    // 0x1822a73c9: mov rax, r13
    rax = v5323;

    // 0x1822a73cc: xor r15, r14
    r15 = t80;

    // 0x1822a73cf: imul r15, r14
    r15 = t81;

    // 0x1822a73d3: mov rcx, r15
    rcx = v5462;

    // 0x1822a73d6: shr rcx, 0x3c
    rcx = t82;

    // 0x1822a73da: mov r13, r15
    r13 = v5462;

    // 0x1822a73dd: shr r13, 0x20
    r13 = t83;

    // 0x1822a73e1: shr r13, cl
    r13 = t84;

    // 0x1822a73e4: and bl, r8b
    rbx = t85;

    // 0x1822a73e7: xor r13, r15
    r13 = t86;

    // 0x1822a73ea: imul r13, r14
    r13 = t87;

    // 0x1822a73ee: xor r13, rdi
    r13 = t88;

    // 0x1822a7408: mov r8, qword ptr [rbp - 0x28]
    r8 = v3684;

    // 0x1822a7414: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3715;

    // 0x1822a7418: mov r8, qword ptr [rbp - 0x18]
    r8 = v2976;

    // 0x1822a741c: mov rcx, qword ptr [rcx + r8]
    rcx = v3264;

    // 0x1822a7432: mov r8, qword ptr [rbp - 0x30]
    r8 = v3775;

    // 0x1822a7447: sete r8b
    r8 = t89;

    // 0x1822a7451: mov r15, r8
    r15 = v5594;

    // 0x1822a7462: xor rax, r8
    rax = t90;

    // 0x1822a7465: imul rax, r8
    rax = t91;

    // 0x1822a7469: mov rcx, rax
    rcx = v5623;

    // 0x1822a746c: shr rcx, 0x3c
    rcx = t92;

    // 0x1822a7470: mov r14, rax
    r14 = v5623;

    // 0x1822a7473: shr r14, 0x20
    r14 = t93;

    // 0x1822a7477: shr r14, cl
    r14 = t94;

    // 0x1822a747a: xor r14, rax
    r14 = t95;

    // 0x1822a747d: imul r14, r8
    r14 = t96;

    // 0x1822a7481: xor r14, rdi
    r14 = t97;

    // 0x1822a7484: sub r14, r9
    r14 = t98;

    // 0x1822a7487: sub r14, rdx
    r14 = v5670;

    // 0x1822a748a: sub r14, rsi
    r14 = v5678;

    // 0x1822a748d: sub r14, r11
    r14 = v5686;

    // 0x1822a749a: add rax, r14
    rax = t99;

    // 0x1822a74a4: add r10, r11
    r10 = v5712;

    // 0x1822a74b8: add rcx, rax
    rcx = v5730;

    // 0x1822a74c9: mov r9, qword ptr [rbp - 0x58]
    r9 = v2822;

    // 0x1822a74d0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3041;

    // 0x1822a74d4: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x1822a74d8: sub rax, rbx
    rax = t100;

    // 0x1822a74db: sub rax, rdi
    rax = t101;

    // 0x1822a74e8: add rcx, rax
    rcx = t102;

    // 0x1822a74eb: mov al, byte ptr [rbp - 0x50]
    rax = t103;

    // 0x1822a74ee: or al, byte ptr [rbp - 1]
    rax = t104;

    // 0x1822a74f9: or r14, qword ptr [rbp - 0x20]
    r14 = v5813;

    // 0x1822a74fd: imul rcx, r14
    rcx = v5794;

    // 0x1822a7540: mov r12, qword ptr [rbp - 0x68]
    r12 = v3054;

    // 0x1822a7544: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5530;

    // 0x1822a7548: sub r12, rsi
    r12 = v5897;

    // 0x1822a754f: mov r10, qword ptr [rbp - 0x88]
    r10 = v4267;

    // 0x1822a755a: add rsi, r12
    rsi = v5922;

    // 0x1822a755d: mov rax, rsi
    rax = v5926;

    // 0x1822a7564: mov r11, rbx
    r11 = v5772;

    // 0x1822a7572: mov rsi, rbx
    rsi = v5772;

    // 0x1822a7575: sub rbx, rax
    rbx = v5772;

    // 0x1822a7582: sub rdx, rcx
    rdx = t105;

    // 0x1822a758f: add rax, rdx
    rax = t106;

    // 0x1822a7595: mov r9, qword ptr [rbp - 0x18]
    r9 = v5594;

    // 0x1822a7599: or r9, qword ptr [rbp - 0x80]
    r9 = v5423;

    // 0x1822a75a1: add rcx, r13
    rcx = t107;

    // 0x1822a75a4: add rcx, rax
    rcx = v6038;

    // 0x1822a75ab: mov rax, qword ptr [rbp - 0xf8]
    rax = v3997;

    // 0x1822a75b9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4099;

    // 0x1822a75c3: mov rax, qword ptr [rbp - 0x90]
    rax = v2807;

    // 0x1822a75ca: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2963;

    // 0x1822a75d1: sub rax, rbx
    rax = t108;

    // 0x1822a75d4: mov r15, qword ptr [rbp - 0x98]
    r15 = v4682;

    // 0x1822a75db: or r15, qword ptr [rbp - 0xa0]
    r15 = v4570;

    // 0x1822a75e5: imul rcx, rax
    rcx = v6087;

    // 0x1822a75e9: add rbx, rcx
    rbx = t109;

    // 0x1822a75f6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2822;

    // 0x1822a75fd: sub r11, rbx
    r11 = t110;

    // 0x1822a7600: add r11, rax
    r11 = t111;

    // 0x1822a7603: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3002;

    // 0x1822a7607: sub rdx, rbx
    rdx = t112;

    // 0x1822a760f: add rcx, rdx
    rcx = v6111;

    // 0x1822a7612: neg rcx
    rcx = t113;

    // 0x1822a761a: sub r11, rdx
    r11 = v6142;

    // 0x1822a761d: sub r11, rcx
    r11 = v6184;

    // 0x1822a762a: add rax, r11
    rax = t114;

    // 0x1822a762d: add rdx, rbx
    rdx = v6115;

    // 0x1822a7630: add rdx, rcx
    rdx = v6210;

    // 0x1822a7637: add rdx, rax
    rdx = v6218;

    // 0x1822a763e: mov rax, qword ptr [rbp - 0xb0]
    rax = t115;

    // 0x1822a7645: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5852;

    // 0x1822a7649: sub rax, rcx
    rax = t116;

    // 0x1822a7656: add r11, rax
    r11 = t117;

    // 0x1822a7659: imul r11, r14
    r11 = v6263;

    // 0x1822a766a: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2989;

    // 0x1822a7671: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3015;

    // 0x1822a7678: sub rbx, rdx
    rbx = t118;

    // 0x1822a767b: mov r14, r10
    r14 = v5920;

    // 0x1822a7682: sub rsi, rdx
    rsi = t119;

    // 0x1822a7685: add rdx, r14
    rdx = v6286;

    // 0x1822a7688: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5575;

    // 0x1822a768f: sub rdi, rdx
    rdi = t120;

    // 0x1822a7692: imul rdi, r15
    rdi = v6320;

    // 0x1822a7696: add r14, rdi
    r14 = v6328;

    // 0x1822a7699: sub rsi, r14
    rsi = t121;

    // 0x1822a769c: add r8, rsi
    r8 = t122;

    // 0x1822a769f: add rsi, rax
    rsi = t123;

    // 0x1822a76a5: sub rax, r11
    rax = t124;

    // 0x1822a76b2: add r10, rax
    r10 = t125;

    // 0x1822a76b5: add r11, qword ptr [rbp - 0xc0]
    r11 = t126;

    // 0x1822a76c0: add r11, r10
    r11 = v6390;

    // 0x1822a76c3: mov rax, rbx
    rax = v6288;

    // 0x1822a76c6: sub rax, r14
    rax = t127;

    // 0x1822a76c9: mov r14, qword ptr [rbp - 0x10]
    r14 = v4983;

    // 0x1822a76d1: sub rax, r8
    rax = v6412;

    // 0x1822a76d4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5139;

    // 0x1822a76dc: sub rsi, r8
    rsi = v6356;

    // 0x1822a76df: sub rsi, rax
    rsi = v6440;

    // 0x1822a76e2: mov r10, rax
    r10 = v6436;

    // 0x1822a76ef: add rax, rsi
    rax = t128;

    // 0x1822a76f2: add rdi, rdx
    rdi = t129;

    // 0x1822a76f5: add rdi, r8
    rdi = v6468;

    // 0x1822a76f8: add rdi, r10
    rdi = v6476;

    // 0x1822a76fb: mov r8, r9
    r8 = v6027;

    // 0x1822a7702: add rdi, rax
    rdi = v6484;

    // 0x1822a7705: mov rax, qword ptr [rbp - 0xa8]
    rax = v3378;

    // 0x1822a770c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5926;

    // 0x1822a7710: sub rax, rcx
    rax = v6506;

    // 0x1822a7713: imul rax, r15
    rax = v6510;

    // 0x1822a7717: add r12, rax
    r12 = v6518;

    // 0x1822a771a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5901;

    // 0x1822a771e: sub rdx, r12
    rdx = t130;

    // 0x1822a7721: sub r13, rcx
    r13 = v6017;

    // 0x1822a7724: add rcx, rax
    rcx = v6518;

    // 0x1822a772a: mov rsi, rax
    rsi = v6518;

    // 0x1822a772d: mov rax, qword ptr [rbp - 0x60]
    rax = v5972;

    // 0x1822a7738: mov r9, r14
    r9 = v6420;

    // 0x1822a773b: add rcx, r13
    rcx = v6548;

    // 0x1822a773e: sub rdx, r13
    rdx = v6532;

    // 0x1822a7741: sub rax, r13
    rax = v6568;

    // 0x1822a7748: mov r14, rbx
    r14 = v6434;

    // 0x1822a774b: add rcx, rdx
    rcx = v6582;

    // 0x1822a774e: sub rax, rdx
    rax = v6598;

    // 0x1822a7751: mov rdx, rax
    rdx = v6620;

    // 0x1822a7765: mov r12, r8
    r12 = v6492;

    // 0x1822a7768: add rax, rcx
    rax = v6612;

    // 0x1822a776b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2880;

    // 0x1822a7772: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3067;

    // 0x1822a7779: sub rsi, rdx
    rsi = t131;

    // 0x1822a777c: mov rcx, rsi
    rcx = v6658;

    // 0x1822a777f: mov r8, rsi
    r8 = v6658;

    // 0x1822a7782: mov r10, qword ptr [rbp - 0x88]
    r10 = v4267;

    // 0x1822a778d: add rdx, rcx
    rdx = v6654;

    // 0x1822a7790: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5547;

    // 0x1822a7794: sub rbx, rdx
    rbx = t132;

    // 0x1822a7797: imul rbx, r15
    rbx = v6686;

    // 0x1822a779b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3028;

    // 0x1822a779f: sub rsi, rdx
    rsi = t133;

    // 0x1822a77a2: add rdx, rbx
    rdx = t134;

    // 0x1822a77a5: sub rsi, rbx
    rsi = t135;

    // 0x1822a77a8: add rbx, rcx
    rbx = v6694;

    // 0x1822a77ab: sub r8, rbx
    r8 = t136;

    // 0x1822a77ae: mov rcx, rsi
    rcx = v6716;

    // 0x1822a77b5: add rdx, rcx
    rdx = v6708;

    // 0x1822a77b8: sub r8, rcx
    r8 = v6732;

    // 0x1822a77bb: sub rsi, rcx
    rsi = v6716;

    // 0x1822a77c2: add rdx, r8
    rdx = v6746;

    // 0x1822a77c5: mov rcx, rsi
    rcx = v6762;

    // 0x1822a77c8: sub rcx, r8
    rcx = v6782;

    // 0x1822a77cf: mov r15, r12
    r15 = v6644;

    // 0x1822a77d2: add rcx, rdx
    rcx = v6774;

    // 0x1822a77d5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4518;

    // 0x1822a77e7: mov bl, byte ptr [rbp - 1]
    rbx = t137;

    // 0x1822a77ea: or bl, r9b
    rbx = t137;

    // 0x1822a77f4: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1822a77f8: mov r13, qword ptr [rbp - 0x30]
    r13 = v5742;

    // 0x1822a7800: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6046;

    // 0x1822a7809: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6230;

    // 0x1822a782c: setne dl
    rdx = t138;

    // 0x1822a7847: add rax, rcx
    rax = v6926;

    // 0x1822a784a: imul rax, qword ptr [rbp - 0xa0]
    rax = v6928;

    // 0x1822a786a: sub rcx, rsi
    rcx = v6940;

    // 0x1822a787a: mov r8, qword ptr [rbp - 0x10]
    r8 = v4983;

    // 0x1822a7882: or r8, r14
    r8 = v6610;

    // 0x1822a7885: or r8, r15
    r8 = v6796;

    // 0x1822a7888: or dl, r9b
    rdx = t138;

    // 0x1822a788b: and dl, bl
    rdx = t139;

    // 0x1822a7890: or r8, rdx
    r8 = v7014;

    // 0x1822a789b: add r8, qword ptr [rbp - 0x108]
    r8 = v3624;

    // 0x1822a78d8: sub rcx, rdi
    rcx = v6962;

    // 0x1822a78ec: sub rcx, r8
    rcx = v7081;

    // 0x1822a7901: sub rcx, r9
    rcx = v7103;

    // 0x1822a7916: add rdx, qword ptr [rbp - 0x130]
    rdx = v3082;

    // 0x1822a7920: add rdx, rsi
    rdx = v7155;

    // 0x1822a7923: add rdx, rdi
    rdx = v7163;

    // 0x1822a7926: add rdx, r8
    rdx = v7171;

    // 0x1822a7929: add rdx, r9
    rdx = v7179;

    // 0x1822a792c: add rdx, r10
    rdx = v7187;

    // 0x1822a7946: pop rbp
    rbp = v2057;

    // 0x18221cd7b: mov rsp, r12
    rsp = v6833;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6848;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6861;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6402;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6498;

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
    rcx = v6646;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6798;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7027;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7301;

    // 0x18005c632: mov rsi, rdx
    rsi = v7255;

    // 0x18005c635: imul rsi, r11
    rsi = t140;

    // 0x18005c639: mov rax, rsi
    rax = v7367;

    // 0x18005c63c: shr rax, 0x20
    rax = t141;

    // 0x18005c640: mov rcx, rsi
    rcx = v7367;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t142;

    // 0x18005c647: shr rax, cl
    rax = t143;

    // 0x18005c64a: xor rax, rsi
    rax = t144;

    // 0x18005c64d: imul rax, r11
    rax = t145;

    // 0x18005c651: xor rax, rdx
    rax = t146;

    // 0x18005c65e: imul rdx, rax
    rdx = t147;

    // 0x18005c66c: xor rcx, rdx
    rcx = t148;

    // 0x18005c67e: imul rax, rdx
    rax = t149;

    // 0x18005c68c: xor rsi, rax
    rsi = t150;

    // 0x18005c68f: mov r11, rcx
    r11 = v7422;

    // 0x18005c697: mov rax, r11
    rax = v7452;

    // 0x18005c69a: mul r10
    rax = t151;
    rdx = t152;

    // 0x18005c69d: div r8
    rax = t153;
    rdx = t154;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee6f = t162;
    *(uint8_t*)0x7fff001fee6e = t163;
    *(uint8_t*)0x7fff001fee6d = t164;
    *(uint8_t*)0x7fff001fee6c = t165;
    *(uint8_t*)0x7fff001fee6b = t166;
    *(uint8_t*)0x7fff001fee6a = t167;
    *(uint8_t*)0x7fff001fee69 = t168;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t176;
    *(uint8_t*)0x7fff001fee7e = t177;
    *(uint8_t*)0x7fff001fee7d = t178;
    *(uint8_t*)0x7fff001fee7c = t179;
    *(uint8_t*)0x7fff001fee7b = t180;
    *(uint8_t*)0x7fff001fee7a = t181;
    *(uint8_t*)0x7fff001fee79 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feeaf = t190;
    *(uint8_t*)0x7fff001feeae = t191;
    *(uint8_t*)0x7fff001feead = t192;
    *(uint8_t*)0x7fff001feeac = t193;
    *(uint8_t*)0x7fff001feeab = t194;
    *(uint8_t*)0x7fff001feeaa = t195;
    *(uint8_t*)0x7fff001feea9 = t196;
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
    *(uint8_t*)0x7fff001fef1f = t197;
    *(uint8_t*)0x7fff001fef1e = t198;
    *(uint8_t*)0x7fff001fef1d = t199;
    *(uint8_t*)0x7fff001fef1c = t200;
    *(uint8_t*)0x7fff001fef1b = t201;
    *(uint8_t*)0x7fff001fef1a = t202;
    *(uint8_t*)0x7fff001fef19 = t203;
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
    *(uint8_t*)0x7fff001fef5f = t204;
    *(uint8_t*)0x7fff001fef5e = t205;
    *(uint8_t*)0x7fff001fef5d = t206;
    *(uint8_t*)0x7fff001fef5c = t207;
    *(uint8_t*)0x7fff001fef5b = t208;
    *(uint8_t*)0x7fff001fef5a = t209;
    *(uint8_t*)0x7fff001fef59 = t210;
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
    *(uint8_t*)0x7fff001fef77 = t211;
    *(uint8_t*)0x7fff001fef76 = t212;
    *(uint8_t*)0x7fff001fef75 = t213;
    *(uint8_t*)0x7fff001fef74 = t214;
    *(uint8_t*)0x7fff001fef73 = t215;
    *(uint8_t*)0x7fff001fef72 = t216;
    *(uint8_t*)0x7fff001fef71 = t217;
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
    *(uint8_t*)0x7fff001fefa7 = t218;
    *(uint8_t*)0x7fff001fefa6 = t219;
    *(uint8_t*)0x7fff001fefa5 = t220;
    *(uint8_t*)0x7fff001fefa4 = t221;
    *(uint8_t*)0x7fff001fefa3 = t222;
    *(uint8_t*)0x7fff001fefa2 = t223;
    *(uint8_t*)0x7fff001fefa1 = t224;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t225;
    *(uint8_t*)0x7fff001fefae = t226;
    *(uint8_t*)0x7fff001fefad = t227;
    *(uint8_t*)0x7fff001fefac = t228;
    *(uint8_t*)0x7fff001fefab = t229;
    *(uint8_t*)0x7fff001fefaa = t230;
    *(uint8_t*)0x7fff001fefa9 = t231;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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

    // 0x18221f19c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18229931f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182299330: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822a6acb: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822a6ada: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x4d;
    *(uint8_t*)0x7fff001fed7e = 0x1c;
    *(uint8_t*)0x7fff001fed7d = 0x1e;
    *(uint8_t*)0x7fff001fed7c = 0xab;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0xf;
    *(uint8_t*)0x7fff001fed79 = 0xca;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1822a6aeb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x1822a6b0c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t232;
    *(uint8_t*)0x7fff001fed86 = t233;
    *(uint8_t*)0x7fff001fed85 = t234;
    *(uint8_t*)0x7fff001fed84 = t235;
    *(uint8_t*)0x7fff001fed83 = t236;
    *(uint8_t*)0x7fff001fed82 = t237;
    *(uint8_t*)0x7fff001fed81 = t238;
    *(uint64_t*)0x7fff001fed80 = v2820;

    // 0x1822a6b1d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfd837b89d3d10f8d;

    // 0x1822a6b31: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfd837b89d3d10f8e;

    // 0x1822a6b3d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t239;
    *(uint8_t*)0x7fff001fecf6 = t240;
    *(uint8_t*)0x7fff001fecf5 = t241;
    *(uint8_t*)0x7fff001fecf4 = t242;
    *(uint8_t*)0x7fff001fecf3 = t243;
    *(uint8_t*)0x7fff001fecf2 = t244;
    *(uint8_t*)0x7fff001fecf1 = t245;
    *(uint64_t*)0x7fff001fecf0 = v2880;

    // 0x1822a6b51: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x11b8092d7e5d60c0;

    // 0x1822a6b58: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x1822a6b66: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x11b8092d7e5d60bf;

    // 0x1822a6b6c: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1822a6b72: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x1822a6b82: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t246;
    *(uint8_t*)0x7fff001fed1e = t247;
    *(uint8_t*)0x7fff001fed1d = t248;
    *(uint8_t*)0x7fff001fed1c = t249;
    *(uint8_t*)0x7fff001fed1b = t250;
    *(uint8_t*)0x7fff001fed1a = t251;
    *(uint8_t*)0x7fff001fed19 = t252;
    *(uint64_t*)0x7fff001fed18 = v2963;

    // 0x1822a6b8e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t253;
    *(uint8_t*)0x7fff001fee1e = t254;
    *(uint8_t*)0x7fff001fee1d = t255;
    *(uint8_t*)0x7fff001fee1c = t256;
    *(uint8_t*)0x7fff001fee1b = t257;
    *(uint8_t*)0x7fff001fee1a = t258;
    *(uint8_t*)0x7fff001fee19 = t259;
    *(uint64_t*)0x7fff001fee18 = v2976;

    // 0x1822a6b97: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t260;
    *(uint8_t*)0x7fff001fed0e = t261;
    *(uint8_t*)0x7fff001fed0d = t262;
    *(uint8_t*)0x7fff001fed0c = t263;
    *(uint8_t*)0x7fff001fed0b = t264;
    *(uint8_t*)0x7fff001fed0a = t265;
    *(uint8_t*)0x7fff001fed09 = t266;
    *(uint64_t*)0x7fff001fed08 = v2989;

    // 0x1822a6ba6: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t267;
    *(uint8_t*)0x7fff001fedc6 = t268;
    *(uint8_t*)0x7fff001fedc5 = t269;
    *(uint8_t*)0x7fff001fedc4 = t270;
    *(uint8_t*)0x7fff001fedc3 = t271;
    *(uint8_t*)0x7fff001fedc2 = t272;
    *(uint8_t*)0x7fff001fedc1 = t273;
    *(uint64_t*)0x7fff001fedc0 = v3002;

    // 0x1822a6bb2: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t274;
    *(uint8_t*)0x7fff001fed16 = t275;
    *(uint8_t*)0x7fff001fed15 = t276;
    *(uint8_t*)0x7fff001fed14 = t277;
    *(uint8_t*)0x7fff001fed13 = t278;
    *(uint8_t*)0x7fff001fed12 = t279;
    *(uint8_t*)0x7fff001fed11 = t280;
    *(uint64_t*)0x7fff001fed10 = v3015;

    // 0x1822a6bc1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t281;
    *(uint8_t*)0x7fff001fedbe = t282;
    *(uint8_t*)0x7fff001fedbd = t283;
    *(uint8_t*)0x7fff001fedbc = t284;
    *(uint8_t*)0x7fff001fedbb = t285;
    *(uint8_t*)0x7fff001fedba = t286;
    *(uint8_t*)0x7fff001fedb9 = t287;
    *(uint64_t*)0x7fff001fedb8 = v3028;

    // 0x1822a6bcd: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3041;

    // 0x1822a6bd9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t288;
    *(uint8_t*)0x7fff001fedce = t289;
    *(uint8_t*)0x7fff001fedcd = t290;
    *(uint8_t*)0x7fff001fedcc = t291;
    *(uint8_t*)0x7fff001fedcb = t292;
    *(uint8_t*)0x7fff001fedca = t293;
    *(uint8_t*)0x7fff001fedc9 = t294;
    *(uint64_t*)0x7fff001fedc8 = v3054;

    // 0x1822a6be5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t295;
    *(uint8_t*)0x7fff001fecfe = t296;
    *(uint8_t*)0x7fff001fecfd = t297;
    *(uint8_t*)0x7fff001fecfc = t298;
    *(uint8_t*)0x7fff001fecfb = t299;
    *(uint8_t*)0x7fff001fecfa = t300;
    *(uint8_t*)0x7fff001fecf9 = t301;
    *(uint64_t*)0x7fff001fecf8 = v3067;

    // 0x1822a6c13: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a6c2a: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a6c79: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3220;

    // 0x1822a6c9a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t302;
    *(uint8_t*)0x7fff001fedee = t303;
    *(uint8_t*)0x7fff001feded = t304;
    *(uint8_t*)0x7fff001fedec = t305;
    *(uint8_t*)0x7fff001fedeb = t306;
    *(uint8_t*)0x7fff001fedea = t307;
    *(uint8_t*)0x7fff001fede9 = t308;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1822a6ca5: mov qword ptr [rdi + r15], r9
    *(uint8_t*)0x7 = 0xb3;
    *(uint8_t*)0x6 = 0xc;
    *(uint8_t*)0x5 = 0x5f;
    *(uint8_t*)0x4 = 0xe3;
    *(uint8_t*)0x3 = 0x75;
    *(uint8_t*)0x2 = 0x83;
    *(uint8_t*)0x1 = 0x5c;
    *(uint64_t*)0x0 = v3264;

    // 0x1822a6cf3: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x6e;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v3378;

    // 0x1822a6d5c: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xe982a5c236d1bda0;

    // 0x1822a6d65: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3495;

    // 0x1822a6d8c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v3082;

    // 0x1822a6dba: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x24;
    *(uint8_t*)0x7fff001fed22 = 0xf0;
    *(uint8_t*)0x7fff001fed21 = 0x4c;
    *(uint64_t*)0x7fff001fed20 = v3603;

    // 0x1822a6dd1: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xdb;
    *(uint8_t*)0x7fff001fed2a = 0xf;
    *(uint8_t*)0x7fff001fed29 = 0xb3;
    *(uint64_t*)0x7fff001fed28 = v3624;

    // 0x1822a6dff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3684;

    // 0x1822a6e11: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3715;

    // 0x1822a6e43: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v3775;

    // 0x1822a6efa: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3997;

    // 0x1822a6f37: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x1821d3857 = 0x0;
    *(uint8_t*)0x1821d3856 = 0x0;
    *(uint8_t*)0x1821d3855 = 0x0;
    *(uint8_t*)0x1821d3854 = 0x0;
    *(uint8_t*)0x1821d3853 = 0x6e;
    *(uint8_t*)0x1821d3852 = 0x0;
    *(uint8_t*)0x1821d3851 = 0x5;
    *(uint64_t*)0x1821d3850 = v4052;

    // 0x1822a6f58: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4099;

    // 0x1822a6fa6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x83fedf77a72c7395;

    // 0x1822a6fad: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4210;

    // 0x1822a6fe2: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4267;

    // 0x1822a7032: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf0;
    *(uint8_t*)0x7fff001fed56 = 0x2d;
    *(uint8_t*)0x7fff001fed55 = 0xc4;
    *(uint8_t*)0x7fff001fed54 = 0x28;
    *(uint8_t*)0x7fff001fed53 = 0x97;
    *(uint8_t*)0x7fff001fed52 = 0xcd;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v4358;

    // 0x1822a709d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe2;
    *(uint8_t*)0x7fff001fed4e = 0xd;
    *(uint8_t*)0x7fff001fed4d = 0x91;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0x5e;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0x9c;
    *(uint64_t*)0x7fff001fed48 = v4480;

    // 0x1822a70be: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x2c;
    *(uint8_t*)0x7fff001fed5e = 0xe1;
    *(uint8_t*)0x7fff001fed5d = 0xe1;
    *(uint8_t*)0x7fff001fed5c = 0x7d;
    *(uint8_t*)0x7fff001fed5b = 0x81;
    *(uint8_t*)0x7fff001fed5a = 0xb6;
    *(uint8_t*)0x7fff001fed59 = 0xf1;
    *(uint64_t*)0x7fff001fed58 = v4518;

    // 0x1822a70c9: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x89;
    *(uint8_t*)0x7fff001fedde = 0xb0;
    *(uint8_t*)0x7fff001feddd = 0xf0;
    *(uint8_t*)0x7fff001feddc = 0x60;
    *(uint8_t*)0x7fff001feddb = 0x2b;
    *(uint8_t*)0x7fff001fedda = 0x57;
    *(uint8_t*)0x7fff001fedd9 = 0x20;
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x1822a70d1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x14;

    // 0x1822a70dd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4570;

    // 0x1822a7135: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x1821d385f = 0x0;
    *(uint8_t*)0x1821d385e = 0x0;
    *(uint8_t*)0x1821d385d = 0x0;
    *(uint8_t*)0x1821d385c = 0x0;
    *(uint8_t*)0x1821d385b = 0xdb;
    *(uint8_t*)0x1821d385a = 0xf;
    *(uint8_t*)0x1821d3859 = 0xb3;
    *(uint64_t*)0x1821d3858 = v3966;

    // 0x1822a713c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4682;

    // 0x1822a714d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x8a;
    *(uint8_t*)0x7fff001fed36 = 0xdf;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0x3c;
    *(uint8_t*)0x7fff001fed33 = 0x8;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0xfa;
    *(uint64_t*)0x7fff001fed30 = v4711;

    // 0x1822a723c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4983;

    // 0x1822a7288: cmp r11, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x1822a72c0: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5139;

    // 0x1822a73ae: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5423;

    // 0x1822a73fb: cmp r13, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x1822a7410: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5530;

    // 0x1822a7420: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xb3;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0x5f;
    *(uint8_t*)0x7fff001fedfc = 0xe3;
    *(uint8_t*)0x7fff001fedfb = 0x75;
    *(uint8_t*)0x7fff001fedfa = 0x83;
    *(uint8_t*)0x7fff001fedf9 = 0x5c;
    *(uint64_t*)0x7fff001fedf8 = v5547;

    // 0x1822a742e: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1822a743a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5575;

    // 0x1822a7454: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5594;

    // 0x1822a74bb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x85;
    *(uint8_t*)0x7fff001fee06 = 0xcb;
    *(uint8_t*)0x7fff001fee05 = 0x23;
    *(uint8_t*)0x7fff001fee04 = 0x62;
    *(uint8_t*)0x7fff001fee03 = 0x37;
    *(uint8_t*)0x7fff001fee02 = 0x19;
    *(uint8_t*)0x7fff001fee01 = 0x66;
    *(uint64_t*)0x7fff001fee00 = v5742;

    // 0x1822a7528: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x17;
    *(uint8_t*)0x7fff001fedee = 0xf7;
    *(uint8_t*)0x7fff001feded = 0x95;
    *(uint8_t*)0x7fff001fedec = 0xe3;
    *(uint8_t*)0x7fff001fedeb = 0xd;
    *(uint8_t*)0x7fff001fedea = 0x55;
    *(uint8_t*)0x7fff001fede9 = 0x9f;
    *(uint64_t*)0x7fff001fede8 = v5852;

    // 0x1822a752c: sub qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t318;
    *(uint8_t*)0x7fff001fed86 = t319;
    *(uint8_t*)0x7fff001fed85 = t320;
    *(uint8_t*)0x7fff001fed84 = t321;
    *(uint8_t*)0x7fff001fed83 = t322;
    *(uint8_t*)0x7fff001fed82 = t323;
    *(uint8_t*)0x7fff001fed81 = t324;
    *(uint64_t*)0x7fff001fed80 = t115;

    // 0x1822a754b: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t325;
    *(uint8_t*)0x7fff001fedce = t326;
    *(uint8_t*)0x7fff001fedcd = t327;
    *(uint8_t*)0x7fff001fedcc = t328;
    *(uint8_t*)0x7fff001fedcb = t329;
    *(uint8_t*)0x7fff001fedca = t330;
    *(uint8_t*)0x7fff001fedc9 = t331;
    *(uint64_t*)0x7fff001fedc8 = v5901;

    // 0x1822a7560: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5926;

    // 0x1822a756b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x10;
    *(uint8_t*)0x7fff001fed76 = 0x8d;
    *(uint8_t*)0x7fff001fed75 = 0x87;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint8_t*)0x7fff001fed73 = 0x1e;
    *(uint8_t*)0x7fff001fed72 = 0x78;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v5949;

    // 0x1822a757b: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0x8a;
    *(uint8_t*)0x7fff001fedd5 = 0x59;
    *(uint8_t*)0x7fff001fedd4 = 0x5f;
    *(uint8_t*)0x7fff001fedd3 = 0x72;
    *(uint8_t*)0x7fff001fedd2 = 0x78;
    *(uint8_t*)0x7fff001fedd1 = 0x38;
    *(uint64_t*)0x7fff001fedd0 = v5972;

    // 0x1822a75a7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t332;
    *(uint8_t*)0x7fff001fede6 = t333;
    *(uint8_t*)0x7fff001fede5 = t334;
    *(uint8_t*)0x7fff001fede4 = t335;
    *(uint8_t*)0x7fff001fede3 = t336;
    *(uint8_t*)0x7fff001fede2 = t337;
    *(uint8_t*)0x7fff001fede1 = t338;
    *(uint64_t*)0x7fff001fede0 = v6046;

    // 0x1822a763a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t339;
    *(uint8_t*)0x7fff001fedc6 = t340;
    *(uint8_t*)0x7fff001fedc5 = t341;
    *(uint8_t*)0x7fff001fedc4 = t342;
    *(uint8_t*)0x7fff001fedc3 = t343;
    *(uint8_t*)0x7fff001fedc2 = t344;
    *(uint8_t*)0x7fff001fedc1 = t345;
    *(uint64_t*)0x7fff001fedc0 = v6230;

    // 0x1822a77fc: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x85;
    *(uint8_t*)0x7fff001fee46 = 0xcb;
    *(uint8_t*)0x7fff001fee45 = 0x23;
    *(uint8_t*)0x7fff001fee44 = 0x62;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x66;
    *(uint64_t*)0x7fff001fee40 = v6835;

    // 0x1822a7804: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
    *(uint64_t*)0x7fff001fee48 = v6848;

    // 0x1822a780d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
    *(uint64_t*)0x7fff001fee70 = v6861;

    // 0x1822a7812: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t360;
    *(uint8_t*)0x7fff001fee96 = t361;
    *(uint8_t*)0x7fff001fee95 = t362;
    *(uint8_t*)0x7fff001fee94 = t363;
    *(uint8_t*)0x7fff001fee93 = t364;
    *(uint8_t*)0x7fff001fee92 = t365;
    *(uint8_t*)0x7fff001fee91 = t366;
    *(uint64_t*)0x7fff001fee90 = v6402;

    // 0x1822a7817: mov qword ptr [r12 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = t367;
    *(uint8_t*)0x7fff001feeae = t368;
    *(uint8_t*)0x7fff001feead = t369;
    *(uint8_t*)0x7fff001feeac = t370;
    *(uint8_t*)0x7fff001feeab = t371;
    *(uint8_t*)0x7fff001feeaa = t372;
    *(uint8_t*)0x7fff001feea9 = t373;
    *(uint64_t*)0x7fff001feea8 = v6498;

    // 0x1822a781c: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x6e;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x5;
    *(uint64_t*)0x7fff001fefa0 = v6646;

    // 0x1822a7824: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t374;
    *(uint8_t*)0x7fff001fefae = t375;
    *(uint8_t*)0x7fff001fefad = t376;
    *(uint8_t*)0x7fff001fefac = t377;
    *(uint8_t*)0x7fff001fefab = t378;
    *(uint8_t*)0x7fff001fefaa = t379;
    *(uint8_t*)0x7fff001fefa9 = t380;
    *(uint64_t*)0x7fff001fefa8 = v6798;

    // 0x1822a78a2: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xdb;
    *(uint8_t*)0x7fff001fefca = 0xf;
    *(uint8_t*)0x7fff001fefc9 = 0xb3;
    *(uint64_t*)0x7fff001fefc8 = v7027;

    // 0x1822a78c2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0xf1;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0x3e;
    *(uint8_t*)0x7fff001fefdb = 0xe0;
    *(uint8_t*)0x7fff001fefda = 0x50;
    *(uint8_t*)0x7fff001fefd9 = 0x19;
    *(uint64_t*)0x7fff001fefd8 = v7056;

    // 0x18221cd7e: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x18221cd83;

    // 0x18221cd8b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x18221cd90;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t381;
    *(uint8_t*)0x7fff001feff6 = t382;
    *(uint8_t*)0x7fff001feff5 = t383;
    *(uint8_t*)0x7fff001feff4 = t384;
    *(uint8_t*)0x7fff001feff3 = t385;
    *(uint8_t*)0x7fff001feff2 = t386;
    *(uint8_t*)0x7fff001feff1 = t387;
    *(uint64_t*)0x7fff001feff0 = v7291;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t388;
    *(uint8_t*)0x7fff001fefee = t389;
    *(uint8_t*)0x7fff001fefed = t390;
    *(uint8_t*)0x7fff001fefec = t391;
    *(uint8_t*)0x7fff001fefeb = t392;
    *(uint8_t*)0x7fff001fefea = t393;
    *(uint8_t*)0x7fff001fefe9 = t394;
    *(uint64_t*)0x7fff001fefe8 = v7281;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t395;
    *(uint8_t*)0x7fff001fefe6 = t396;
    *(uint8_t*)0x7fff001fefe5 = t397;
    *(uint8_t*)0x7fff001fefe4 = t398;
    *(uint8_t*)0x7fff001fefe3 = t399;
    *(uint8_t*)0x7fff001fefe2 = t400;
    *(uint8_t*)0x7fff001fefe1 = t401;
    *(uint64_t*)0x7fff001fefe0 = v7247;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7303;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t402;
```
