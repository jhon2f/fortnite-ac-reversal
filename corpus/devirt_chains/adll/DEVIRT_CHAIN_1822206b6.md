# Devirtualized pseudocode — chain adll_1822206b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1822206b6` |
| seed | `0x5b8df0ebc4d5e7c5` |
| insns_emulated | `993` |
| expected_insns | `902` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 879 |
| raw mem_writes | 1218 |
| stmts after lifting | 2097 |
| constant-only writes before fold | 1246 |
| constant-only writes after fold  | 1246 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 569 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xc412f12cbdada98
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3030 + v3116)
    t3 = (v3032 + v3077)
    t4 = (v3281 - v2805)
    t5 = (v2824 - v3674)
    t6 = (v3676 - v3703)
    t7 = (v3718 + v3710)
    t8 = (v3703 + v3674)
    t9 = (v4626 ^ v4622)
   t10 = (v4628 * v4622)
   t11 = (v4639 >> 0x3c)
   t12 = (v4648 >> 0x20)
   t13 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t14 = (v4657 ^ v4635)
   t15 = (v4673 ^ v4671)
   t16 = (v4675 * v4671)
   t17 = (v4686 >> 0x3c)
   t18 = (v4695 >> 0x20)
   t19 = (v4697 >> (zext<64>(extract<7:0>(v4688)) & 0x3f))
   t20 = (v4664 * v4622)
   t21 = (v4704 ^ v4682)
   t22 = (v4715 * v4671)
   t23 = (v4711 ^ v4722)
   t24 = (v4735 ^ v4733)
   t25 = (v4739 * v4733)
   t26 = (v4750 >> 0x3c)
   t27 = (v4759 >> 0x20)
   t28 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t29 = (v4775 ^ v4726)
   t30 = (v4768 ^ v4746)
   t31 = (v4784 * v4733)
   t32 = (v4791 ^ v4722)
   t33 = (v4802 ^ v4795)
   t34 = (v4804 | v4777)
   t35 = concat(0xaf0821, ((v4856 == 1) ? 0x1 : 0x0))
   t36 = (v4862 ^ v4860)
   t37 = (v4864 * v4860)
   t38 = (v4875 >> 0x3c)
   t39 = (v4884 >> 0x20)
   t40 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t41 = (v4893 ^ v4871)
   t42 = (v4922 * v4860)
   t43 = (v4929 ^ v4722)
   t44 = concat(0x0, ((v4948 == 1) ? 0x1 : 0x0))
   t45 = (v4978 ^ v4976)
   t46 = (v4980 * v4976)
   t47 = (v4991 >> 0x3c)
   t48 = (v5000 >> 0x20)
   t49 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t50 = (v5009 ^ v4987)
   t51 = (v5016 * v4976)
   t52 = (v5023 ^ v4722)
   t53 = (v5045 - v4614)
   t54 = (v5063 + v5055)
   t55 = (v5075 ^ v5073)
   t56 = (v5077 * v5073)
   t57 = (v5088 >> 0x3c)
   t58 = (v5097 >> 0x20)
   t59 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t60 = (v5106 ^ v5084)
   t61 = (v5122 ^ v5120)
   t62 = (v5124 * v5120)
   t63 = (v5135 >> 0x3c)
   t64 = (v5144 >> 0x20)
   t65 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t66 = (v5113 * v5073)
   t67 = (v5153 ^ v5131)
   t68 = (v5164 * v5120)
   t69 = (v5160 ^ v5171)
   t70 = (v5184 ^ v5182)
   t71 = (v5186 * v5182)
   t72 = (v5197 >> 0x3c)
   t73 = (v5206 >> 0x20)
   t74 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t75 = (v5222 ^ v5175)
   t76 = (v5215 ^ v5193)
   t77 = (v5231 * v5182)
   t78 = (v5238 ^ v5171)
   t79 = (v5249 ^ v5242)
   t80 = (v5251 | v5224)
   t81 = concat(0xaf0821, ((v5304 == 1) ? 0x1 : 0x0))
   t82 = (v5317 ^ v5315)
   t83 = (v5319 * v5315)
   t84 = (v5330 >> 0x3c)
   t85 = (v5339 >> 0x20)
   t86 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t87 = (v5348 ^ v5326)
   t88 = (v5355 * v5315)
   t89 = (v5362 ^ v5171)
   t90 = concat(0x0, ((v5388 == 1) ? 0x1 : 0x0))
   t91 = (v5411 ^ v5409)
   t92 = (v5413 * v5409)
   t93 = (v5424 >> 0x3c)
   t94 = (v5433 >> 0x20)
   t95 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
   t96 = (v5442 ^ v5420)
   t97 = (v5458 * v5409)
   t98 = (v5465 ^ v5171)
   t99 = (v5469 - v4614)
  t100 = (v5508 + v5500)
  t101 = (v5884 + v5882)
  t102 = (v5894 + v5882)
  t103 = (v5886 + v5915)
  t104 = (v5982 - v5984)
  t105 = (v6013 - v6000)
  t106 = (v6040 + v6038)
  t107 = (v6113 - v6111)
  t108 = (v6153 - v6111)
  t109 = (v6208 - v6204)
  t110 = (v5917 - v6204)
  t111 = (v6240 - v6204)
  t112 = (v6204 + v5863)
  t113 = (v5986 - v6336)
  t114 = -(v6336)
  t115 = (v6352 - v2974)
  t116 = (v6381 + v6362)
  t117 = (v6465 + v6455)
  t118 = (v6334 + v6000)
  t119 = (v6524 + v6526)
  t120 = (v6528 + v3116)
  t121 = (v6622 - v6618)
  t122 = (v6536 - v6618)
  t123 = (v6656 - v6618)
  t124 = (v6618 + v6610)
  t125 = (v6745 - v6737)
  t126 = (v6900 - v6892)
  t127 = (v7055 + v7047)
  t128 = (v7065 - v7047)
  t129 = -(v7089)
  t130 = (v7283 - v7257)
  t131 = (v7303 + v7301)
  t132 = (v7586 * v7584)
  t133 = (v7592 >> 0x20)
  t134 = (v7601 >> 0x3c)
  t135 = (v7594 >> (zext<64>(extract<7:0>(v7603)) & 0x3f))
  t136 = (v7610 ^ v7588)
  t137 = (v7617 * v7584)
  t138 = (v7624 ^ v7476)
  t139 = (v7635 * v7628)
  t140 = (v7641 ^ v7637)
  t141 = (v7628 * v7658)
  t142 = (v7664 ^ v7660)
  t143 = (v7683 * v7582)
  t144 = extract<127:64>((zext<?>(v7683) * 0xe1b96338))
  t145 = extract<63:0>(bvudiv(concat(v7686, v7685), 0x0))
  t146 = extract<63:0>(bvurem(concat(v7686, v7685), 0x0))
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v2053)
  t169 = extract<55:48>(v2053)
  t170 = extract<47:40>(v2053)
  t171 = extract<39:32>(v2053)
  t172 = extract<31:24>(v2053)
  t173 = extract<23:16>(v2053)
  t174 = extract<15:8>(v2053)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2820)
  t225 = extract<55:48>(v2820)
  t226 = extract<47:40>(v2820)
  t227 = extract<39:32>(v2820)
  t228 = extract<31:24>(v2820)
  t229 = extract<23:16>(v2820)
  t230 = extract<15:8>(v2820)
  t231 = extract<63:56>(v2907)
  t232 = extract<55:48>(v2907)
  t233 = extract<47:40>(v2907)
  t234 = extract<39:32>(v2907)
  t235 = extract<31:24>(v2907)
  t236 = extract<23:16>(v2907)
  t237 = extract<15:8>(v2907)
  t238 = extract<63:56>(v2961)
  t239 = extract<55:48>(v2961)
  t240 = extract<47:40>(v2961)
  t241 = extract<39:32>(v2961)
  t242 = extract<31:24>(v2961)
  t243 = extract<23:16>(v2961)
  t244 = extract<15:8>(v2961)
  t245 = extract<63:56>(v2974)
  t246 = extract<55:48>(v2974)
  t247 = extract<47:40>(v2974)
  t248 = extract<39:32>(v2974)
  t249 = extract<31:24>(v2974)
  t250 = extract<23:16>(v2974)
  t251 = extract<15:8>(v2974)
  t252 = extract<63:56>(v2987)
  t253 = extract<55:48>(v2987)
  t254 = extract<47:40>(v2987)
  t255 = extract<39:32>(v2987)
  t256 = extract<31:24>(v2987)
  t257 = extract<23:16>(v2987)
  t258 = extract<15:8>(v2987)
  t259 = extract<63:56>(v3013)
  t260 = extract<55:48>(v3013)
  t261 = extract<47:40>(v3013)
  t262 = extract<39:32>(v3013)
  t263 = extract<31:24>(v3013)
  t264 = extract<23:16>(v3013)
  t265 = extract<15:8>(v3013)
  t266 = extract<63:56>(v3135)
  t267 = extract<55:48>(v3135)
  t268 = extract<47:40>(v3135)
  t269 = extract<39:32>(v3135)
  t270 = extract<31:24>(v3135)
  t271 = extract<23:16>(v3135)
  t272 = extract<15:8>(v3135)
  t273 = extract<63:56>(v3154)
  t274 = extract<55:48>(v3154)
  t275 = extract<47:40>(v3154)
  t276 = extract<39:32>(v3154)
  t277 = extract<31:24>(v3154)
  t278 = extract<23:16>(v3154)
  t279 = extract<15:8>(v3154)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v3746)
  t288 = extract<55:48>(v3746)
  t289 = extract<47:40>(v3746)
  t290 = extract<39:32>(v3746)
  t291 = extract<31:24>(v3746)
  t292 = extract<23:16>(v3746)
  t293 = extract<15:8>(v3746)
  t294 = (v4933 - v4940)
  t295 = extract<63:56>(v5027)
  t296 = extract<55:48>(v5027)
  t297 = extract<47:40>(v5027)
  t298 = extract<39:32>(v5027)
  t299 = extract<31:24>(v5027)
  t300 = extract<23:16>(v5027)
  t301 = extract<15:8>(v5027)
  t302 = (v5366 - v5373)
  t303 = extract<63:56>(v5896)
  t304 = extract<55:48>(v5896)
  t305 = extract<47:40>(v5896)
  t306 = extract<39:32>(v5896)
  t307 = extract<31:24>(v5896)
  t308 = extract<23:16>(v5896)
  t309 = extract<15:8>(v5896)
  t310 = extract<63:56>(v6000)
  t311 = extract<55:48>(v6000)
  t312 = extract<47:40>(v6000)
  t313 = extract<39:32>(v6000)
  t314 = extract<31:24>(v6000)
  t315 = extract<23:16>(v6000)
  t316 = extract<15:8>(v6000)
  t317 = extract<63:56>(v6023)
  t318 = extract<55:48>(v6023)
  t319 = extract<47:40>(v6023)
  t320 = extract<39:32>(v6023)
  t321 = extract<31:24>(v6023)
  t322 = extract<23:16>(v6023)
  t323 = extract<15:8>(v6023)
  t324 = extract<63:56>(v6042)
  t325 = extract<55:48>(v6042)
  t326 = extract<47:40>(v6042)
  t327 = extract<39:32>(v6042)
  t328 = extract<31:24>(v6042)
  t329 = extract<23:16>(v6042)
  t330 = extract<15:8>(v6042)
  t331 = extract<63:56>(v6115)
  t332 = extract<55:48>(v6115)
  t333 = extract<47:40>(v6115)
  t334 = extract<39:32>(v6115)
  t335 = extract<31:24>(v6115)
  t336 = extract<23:16>(v6115)
  t337 = extract<15:8>(v6115)
  t338 = extract<63:56>(v6171)
  t339 = extract<55:48>(v6171)
  t340 = extract<47:40>(v6171)
  t341 = extract<39:32>(v6171)
  t342 = extract<31:24>(v6171)
  t343 = extract<23:16>(v6171)
  t344 = extract<15:8>(v6171)
  t345 = extract<63:56>(v6300)
  t346 = extract<55:48>(v6300)
  t347 = extract<47:40>(v6300)
  t348 = extract<39:32>(v6300)
  t349 = extract<31:24>(v6300)
  t350 = extract<23:16>(v6300)
  t351 = extract<15:8>(v6300)
  t352 = extract<63:56>(v6505)
  t353 = extract<55:48>(v6505)
  t354 = extract<47:40>(v6505)
  t355 = extract<39:32>(v6505)
  t356 = extract<31:24>(v6505)
  t357 = extract<23:16>(v6505)
  t358 = extract<15:8>(v6505)
  t359 = extract<63:56>(v6716)
  t360 = extract<55:48>(v6716)
  t361 = extract<47:40>(v6716)
  t362 = extract<39:32>(v6716)
  t363 = extract<31:24>(v6716)
  t364 = extract<23:16>(v6716)
  t365 = extract<15:8>(v6716)
  t366 = extract<63:56>(v7167)
  t367 = extract<55:48>(v7167)
  t368 = extract<47:40>(v7167)
  t369 = extract<39:32>(v7167)
  t370 = extract<31:24>(v7167)
  t371 = extract<23:16>(v7167)
  t372 = extract<15:8>(v7167)
  t373 = extract<63:56>(v7512)
  t374 = extract<55:48>(v7512)
  t375 = extract<47:40>(v7512)
  t376 = extract<39:32>(v7512)
  t377 = extract<31:24>(v7512)
  t378 = extract<23:16>(v7512)
  t379 = extract<15:8>(v7512)
  t380 = extract<63:56>(v7502)
  t381 = extract<55:48>(v7502)
  t382 = extract<47:40>(v7502)
  t383 = extract<39:32>(v7502)
  t384 = extract<31:24>(v7502)
  t385 = extract<23:16>(v7502)
  t386 = extract<15:8>(v7502)
  t387 = extract<63:56>(v7468)
  t388 = extract<55:48>(v7468)
  t389 = extract<47:40>(v7468)
  t390 = extract<39:32>(v7468)
  t391 = extract<31:24>(v7468)
  t392 = extract<23:16>(v7468)
  t393 = extract<15:8>(v7468)
  t394 = (v7524 & v7643)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800abebc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822411a1: mov rbp, rsp
    rbp = v2770;

    // 0x1822411ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822411b6: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x1822411c4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1822411c9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1822411d8: mov rsi, rdx
    rsi = v2824;

    // 0x1822411db: sub rsi, r8
    rsi = t1;

    // 0x182241211: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2049;

    // 0x182241235: or r9, rcx
    r9 = v2864;

    // 0x18224123c: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182241245: mov rdi, qword ptr [r12 + 0xd8]
    rdi = v2059;

    // 0x182241254: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x182241260: mov r15, qword ptr [r12 + 0x148]
    r15 = v2484;

    // 0x18224126f: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x18224127e: mov r11, qword ptr [r12 + 0x188]
    r11 = v2598;

    // 0x182241286: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x18224128e: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x182241293: mov r14, qword ptr [r12 + 0x160]
    r14 = v2048;

    // 0x1822412c4: mov rax, r15
    rax = v3067;

    // 0x1822412ec: add rcx, r15
    rcx = t2;

    // 0x1822412f6: add r14, rax
    r14 = t3;

    // 0x18224130f: or rsi, r8
    rsi = v3040;

    // 0x18224132f: mov rdi, rdx
    rdi = v2824;

    // 0x182241357: mov rsi, rdx
    rsi = v2824;

    // 0x18224135e: sub rsi, r13
    rsi = t4;

    // 0x182241379: mov r15, r10
    r15 = v3028;

    // 0x182241383: mov rdi, rdx
    rdi = v2824;

    // 0x18224139a: add r8, rsi
    r8 = v3326;

    // 0x1822413b7: mov rax, rbx
    rax = v2822;

    // 0x1822413ca: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2894;

    // 0x1822413ce: imul rcx, rsi
    rcx = v3409;

    // 0x1822413e5: mov r13, rcx
    r13 = v3423;

    // 0x18224143e: sub r10, rdi
    r10 = v3533;

    // 0x182241451: add r13, rdi
    r13 = v3559;

    // 0x182241458: add r13, r14
    r13 = v3567;

    // 0x18224146c: mov rcx, rax
    rcx = v3397;

    // 0x182241473: mov r10, r11
    r10 = v3026;

    // 0x182241486: mov rax, r14
    rax = v3632;

    // 0x1822414a4: mov r15, qword ptr [rbp - 8]
    r15 = v2961;

    // 0x1822414a8: sub rdx, r15
    rdx = t5;

    // 0x1822414ab: mov rdi, r9
    rdi = v2950;

    // 0x1822414c3: sub rdx, r13
    rdx = t6;

    // 0x1822414d0: add r14, rdx
    r14 = t7;

    // 0x1822414d3: mov rdi, rax
    rdi = v3640;

    // 0x1822414de: add r13, r15
    r13 = t8;

    // 0x1822414e1: add r13, r14
    r13 = v3738;

    // 0x1822414f2: mov r14, r11
    r14 = v3026;

    // 0x1822414f5: xor r14, r9
    r14 = v3765;

    // 0x1822414fc: mov rcx, r14
    rcx = v3776;

    // 0x182241503: mov rax, r14
    rax = v3776;

    // 0x182241521: mov r12, r11
    r12 = v3026;

    // 0x182241524: xor r12, r15
    r12 = v3812;

    // 0x18224152b: mov rcx, r12
    rcx = v3834;

    // 0x182241532: mov r14, r12
    r14 = v3834;

    // 0x182241551: mov r15, r11
    r15 = v3026;

    // 0x182241554: xor r15, r9
    r15 = v3878;

    // 0x18224155b: mov rcx, r15
    rcx = v3889;

    // 0x182241562: mov r13, r15
    r13 = v3889;

    // 0x18224158d: mov r15, r11
    r15 = v3026;

    // 0x182241590: xor r15, r9
    r15 = v3945;

    // 0x182241597: mov rcx, r15
    rcx = v3956;

    // 0x18224159e: mov r13, r15
    r13 = v3956;

    // 0x1822415bf: add rdi, r10
    rdi = v3655;

    // 0x1822415ed: xor r11, r12
    r11 = v4064;

    // 0x1822415f4: mov rcx, r11
    rcx = v4073;

    // 0x1822415fb: mov r13, r11
    r13 = v4073;

    // 0x182241639: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x18224163d: mov rbx, r14
    rbx = v4154;

    // 0x182241647: mov rcx, rbx
    rcx = v4165;

    // 0x18224164e: mov r8, rbx
    r8 = v4165;

    // 0x18224165b: mov rdx, rax
    rdx = v4194;

    // 0x182241676: mov rbx, r14
    rbx = v4154;

    // 0x182241679: mov rax, r14
    rax = v4154;

    // 0x182241683: mov rcx, rbx
    rcx = v4238;

    // 0x18224168a: mov r14, rbx
    r14 = v4238;

    // 0x1822416b5: mov r15, rax
    r15 = v4229;

    // 0x1822416bf: mov rcx, r15
    rcx = v4305;

    // 0x1822416c6: mov rbx, r15
    rbx = v4305;

    // 0x1822416e4: mov r15, rax
    r15 = v4229;

    // 0x1822416e7: mov r13, rax
    r13 = v4229;

    // 0x1822416f1: mov rcx, r15
    rcx = v4365;

    // 0x1822416f8: mov r12, r15
    r12 = v4365;

    // 0x18224172d: mov rax, qword ptr [rbp - 0x30]
    rax = v3397;

    // 0x182241746: sub r11, r9
    r11 = v4463;

    // 0x182241749: imul r11, rdx
    r11 = v4465;

    // 0x182241755: mov r10, rdx
    r10 = v4491;

    // 0x182241762: mov r14, r13
    r14 = v4356;

    // 0x18224176c: mov rcx, r14
    rcx = v4506;

    // 0x182241773: mov rdx, r14
    rdx = v4506;

    // 0x182241795: add r11, r9
    r11 = v4473;

    // 0x182241798: mov rcx, rdx
    rcx = v4564;

    // 0x1822417af: add r8, r11
    r8 = v4582;

    // 0x1822417bc: mov r15, qword ptr [rbp - 0x78]
    r15 = v2987;

    // 0x1822417c0: mov rdx, r15
    rdx = v4624;

    // 0x1822417c3: xor rdx, r11
    rdx = t9;

    // 0x1822417c6: imul rdx, r11
    rdx = t10;

    // 0x1822417ca: mov rcx, rdx
    rcx = v4635;

    // 0x1822417cd: shr rcx, 0x3c
    rcx = t11;

    // 0x1822417d1: mov r9, rdx
    r9 = v4635;

    // 0x1822417d4: shr r9, 0x20
    r9 = t12;

    // 0x1822417d8: shr r9, cl
    r9 = t13;

    // 0x1822417db: xor r9, rdx
    r9 = t14;

    // 0x1822417e8: mov r14, r15
    r14 = v4624;

    // 0x1822417eb: xor r14, rbx
    r14 = t15;

    // 0x1822417ee: imul r14, rbx
    r14 = t16;

    // 0x1822417f2: mov rcx, r14
    rcx = v4682;

    // 0x1822417f5: shr rcx, 0x3c
    rcx = t17;

    // 0x1822417f9: mov rdx, r14
    rdx = v4682;

    // 0x1822417fc: shr rdx, 0x20
    rdx = t18;

    // 0x182241800: shr rdx, cl
    rdx = t19;

    // 0x182241803: imul r9, r11
    r9 = t20;

    // 0x182241807: xor rdx, r14
    rdx = t21;

    // 0x18224180a: imul rdx, rbx
    rdx = t22;

    // 0x18224180e: xor r9, rdx
    r9 = t23;

    // 0x18224181b: mov rbx, r15
    rbx = v4624;

    // 0x18224181e: mov r13, r15
    r13 = v4624;

    // 0x182241821: xor rbx, r11
    rbx = t24;

    // 0x182241824: imul rbx, r11
    rbx = t25;

    // 0x182241828: mov rcx, rbx
    rcx = v4746;

    // 0x18224182b: shr rcx, 0x3c
    rcx = t26;

    // 0x18224182f: mov r14, rbx
    r14 = v4746;

    // 0x182241832: shr r14, 0x20
    r14 = t27;

    // 0x182241836: shr r14, cl
    r14 = t28;

    // 0x182241843: xor rcx, r9
    rcx = t29;

    // 0x182241846: xor r14, rbx
    r14 = t30;

    // 0x182241849: imul r14, r11
    r14 = t31;

    // 0x18224184d: xor r14, rdx
    r14 = t32;

    // 0x18224185a: xor r9, r14
    r9 = t33;

    // 0x18224185f: mov r12, rax
    r12 = v4441;

    // 0x182241862: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2864;

    // 0x182241881: or r9, rcx
    r9 = t34;

    // 0x182241884: sete bl
    rbx = t35;

    // 0x182241891: mov r14, r15
    r14 = v4624;

    // 0x182241894: xor r14, r9
    r14 = t36;

    // 0x182241897: imul r14, r9
    r14 = t37;

    // 0x18224189b: mov rcx, r14
    rcx = v4871;

    // 0x18224189e: shr rcx, 0x3c
    rcx = t38;

    // 0x1822418a2: mov r15, r14
    r15 = v4871;

    // 0x1822418a5: shr r15, 0x20
    r15 = t39;

    // 0x1822418a9: shr r15, cl
    r15 = t40;

    // 0x1822418b6: mov rax, qword ptr [rbp - 0x50]
    rax = v3579;

    // 0x1822418c1: xor r15, r14
    r15 = t41;

    // 0x1822418c4: imul r15, r9
    r15 = t42;

    // 0x1822418c8: xor r15, rdx
    r15 = t43;

    // 0x1822418dd: sete cl
    rcx = t44;

    // 0x1822418e5: mov r10, rcx
    r10 = v4956;

    // 0x1822418f6: mov rsi, r13
    rsi = v4737;

    // 0x1822418f9: xor rsi, rax
    rsi = t45;

    // 0x1822418fc: imul rsi, rax
    rsi = t46;

    // 0x182241900: mov rcx, rsi
    rcx = v4987;

    // 0x182241903: shr rcx, 0x3c
    rcx = t47;

    // 0x182241907: mov rdi, rsi
    rdi = v4987;

    // 0x18224190a: shr rdi, 0x20
    rdi = t48;

    // 0x18224190e: shr rdi, cl
    rdi = t49;

    // 0x182241911: xor rdi, rsi
    rdi = t50;

    // 0x182241914: imul rdi, rax
    rdi = t51;

    // 0x182241918: xor rdi, rdx
    rdi = t52;

    // 0x18224191f: mov rcx, rdi
    rcx = v5027;

    // 0x182241922: sub rcx, r8
    rcx = t53;

    // 0x182241925: sub rcx, r11
    rcx = v5047;

    // 0x182241932: add rax, rcx
    rax = t54;

    // 0x18224193f: mov rdx, r13
    rdx = v4737;

    // 0x182241942: xor rdx, rdi
    rdx = t55;

    // 0x182241945: imul rdx, rdi
    rdx = t56;

    // 0x182241949: mov rcx, rdx
    rcx = v5084;

    // 0x18224194c: shr rcx, 0x3c
    rcx = t57;

    // 0x182241950: mov rsi, rdx
    rsi = v5084;

    // 0x182241953: shr rsi, 0x20
    rsi = t58;

    // 0x182241957: shr rsi, cl
    rsi = t59;

    // 0x18224195a: xor rsi, rdx
    rsi = t60;

    // 0x182241967: mov rbx, r13
    rbx = v4737;

    // 0x18224196a: xor rbx, r9
    rbx = t61;

    // 0x18224196d: imul rbx, r9
    rbx = t62;

    // 0x182241971: mov rcx, rbx
    rcx = v5131;

    // 0x182241974: shr rcx, 0x3c
    rcx = t63;

    // 0x182241978: mov rdx, rbx
    rdx = v5131;

    // 0x18224197b: shr rdx, 0x20
    rdx = t64;

    // 0x18224197f: shr rdx, cl
    rdx = t65;

    // 0x182241982: imul rsi, rdi
    rsi = t66;

    // 0x182241986: xor rdx, rbx
    rdx = t67;

    // 0x182241989: imul rdx, r9
    rdx = t68;

    // 0x18224198d: xor rsi, rdx
    rsi = t69;

    // 0x18224199a: mov r9, r13
    r9 = v4737;

    // 0x18224199d: xor r9, rdi
    r9 = t70;

    // 0x1822419a0: imul r9, rdi
    r9 = t71;

    // 0x1822419a4: mov rcx, r9
    rcx = v5193;

    // 0x1822419a7: shr rcx, 0x3c
    rcx = t72;

    // 0x1822419ab: mov rbx, r9
    rbx = v5193;

    // 0x1822419ae: shr rbx, 0x20
    rbx = t73;

    // 0x1822419b2: shr rbx, cl
    rbx = t74;

    // 0x1822419bf: xor rcx, rsi
    rcx = t75;

    // 0x1822419c2: xor rbx, r9
    rbx = t76;

    // 0x1822419c5: imul rbx, rdi
    rbx = t77;

    // 0x1822419c9: xor rbx, rdx
    rbx = t78;

    // 0x1822419d6: xor r9, rbx
    r9 = t79;

    // 0x1822419e0: mov r14, qword ptr [rbp - 0x40]
    r14 = v3511;

    // 0x1822419eb: add rsi, r8
    rsi = v4614;

    // 0x182241a03: or r9, rcx
    r9 = t80;

    // 0x182241a06: sete bl
    rbx = t81;

    // 0x182241a16: mov r14, r13
    r14 = v4737;

    // 0x182241a19: xor r14, r9
    r14 = t82;

    // 0x182241a1c: imul r14, r9
    r14 = t83;

    // 0x182241a20: mov rcx, r14
    rcx = v5326;

    // 0x182241a23: shr rcx, 0x3c
    rcx = t84;

    // 0x182241a27: mov r12, r14
    r12 = v5326;

    // 0x182241a2a: shr r12, 0x20
    r12 = t85;

    // 0x182241a2e: shr r12, cl
    r12 = t86;

    // 0x182241a31: xor r12, r14
    r12 = t87;

    // 0x182241a34: imul r12, r9
    r12 = t88;

    // 0x182241a38: xor r12, rdx
    r12 = t89;

    // 0x182241a4b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3686;

    // 0x182241a4f: mov r9, qword ptr [rbp - 8]
    r9 = v2961;

    // 0x182241a53: mov rcx, qword ptr [rcx + r9]
    rcx = v3273;

    // 0x182241a5b: sete r15b
    r15 = t90;

    // 0x182241a69: mov r12, r13
    r12 = v4737;

    // 0x182241a6c: xor r12, r14
    r12 = t91;

    // 0x182241a6f: imul r12, r14
    r12 = t92;

    // 0x182241a73: mov rcx, r12
    rcx = v5420;

    // 0x182241a76: shr rcx, 0x3c
    rcx = t93;

    // 0x182241a7a: mov r13, r12
    r13 = v5420;

    // 0x182241a7d: shr r13, 0x20
    r13 = t94;

    // 0x182241a81: shr r13, cl
    r13 = t95;

    // 0x182241a8a: xor r13, r12
    r13 = t96;

    // 0x182241a8d: imul r13, r14
    r13 = t97;

    // 0x182241a91: xor r13, rdx
    r13 = t98;

    // 0x182241a94: sub r13, r8
    r13 = t99;

    // 0x182241a97: sub r13, r11
    r13 = v5476;

    // 0x182241a9a: sub r13, rax
    r13 = v5484;

    // 0x182241a9d: sub r13, rdi
    r13 = v5492;

    // 0x182241aaa: add rax, r13
    rax = t100;

    // 0x182241ab4: add rsi, rdi
    rsi = v5518;

    // 0x182241ac8: add rcx, rax
    rcx = v5536;

    // 0x182241ad9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3746;

    // 0x182241aeb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3397;

    // 0x182241af2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3049;

    // 0x182241b14: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4194;

    // 0x182241b29: add rdx, rax
    rdx = v5623;

    // 0x182241b2c: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4445;

    // 0x182241b33: imul rdx, r12
    rdx = v5625;

    // 0x182241b4b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4535;

    // 0x182241b5a: sub rax, rdx
    rax = v5650;

    // 0x182241b76: sub rax, rdx
    rax = v5685;

    // 0x182241b92: sub rax, rdx
    rax = v5718;

    // 0x182241bad: sub rax, rdx
    rax = v5751;

    // 0x182241bc8: mov r13, r15
    r13 = v5451;

    // 0x182241bcb: or r13, r10
    r13 = v5293;

    // 0x182241c0d: mov r15, qword ptr [rbp - 0x60]
    r15 = v2805;

    // 0x182241c11: add r15, rax
    r15 = t101;

    // 0x182241c14: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3154;

    // 0x182241c1b: add rcx, rax
    rcx = t102;

    // 0x182241c25: mov rax, qword ptr [rbp - 0x68]
    rax = v3077;

    // 0x182241c29: add r15, rax
    r15 = t103;

    // 0x182241c2c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3462;

    // 0x182241c33: mov rdx, rdi
    rdx = v5617;

    // 0x182241c36: mov rax, rdi
    rax = v5617;

    // 0x182241c41: sub rsi, rax
    rsi = v5927;

    // 0x182241c51: mov rcx, r11
    rcx = v5571;

    // 0x182241c54: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3116;

    // 0x182241c5b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2907;

    // 0x182241c5f: mov rax, qword ptr [rbp - 0xb0]
    rax = v2974;

    // 0x182241c66: sub rbx, rax
    rbx = t104;

    // 0x182241c69: mov rsi, rdi
    rsi = v5617;

    // 0x182241c70: lea r11, [rax + rsi]
    r11 = v5984;

    // 0x182241c7b: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x182241c7f: sub rax, r11
    rax = t105;

    // 0x182241c82: imul rax, r12
    rax = v6015;

    // 0x182241c94: mov rax, qword ptr [rbp - 0x90]
    rax = v3135;

    // 0x182241c9b: add rax, r11
    rax = t106;

    // 0x182241cad: sub rcx, rdx
    rcx = v5974;

    // 0x182241cb3: imul rcx, r12
    rcx = v6084;

    // 0x182241cbb: imul r9, r12
    r9 = v5964;

    // 0x182241cbf: mov rax, qword ptr [rbp - 0x78]
    rax = v2987;

    // 0x182241cc3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3013;

    // 0x182241cca: sub rcx, rax
    rcx = t107;

    // 0x182241cd4: mov r11, rdi
    r11 = v5617;

    // 0x182241cd7: mov rdx, rdi
    rdx = v5617;

    // 0x182241ce2: mov rcx, qword ptr [rbp - 8]
    rcx = v5394;

    // 0x182241ce6: sub rcx, rax
    rcx = t108;

    // 0x182241ce9: sub rcx, r11
    rcx = v6155;

    // 0x182241cec: imul rcx, r12
    rcx = v6163;

    // 0x182241cf4: mov rdi, r12
    rdi = v5633;

    // 0x182241cf7: or rdi, rdx
    rdi = v6186;

    // 0x182241cfa: or rdi, r8
    rdi = v6188;

    // 0x182241cfd: mov rax, rdi
    rax = v6195;

    // 0x182241d00: imul rax, r15
    rax = v5917;

    // 0x182241d04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5596;

    // 0x182241d08: sub rdx, rax
    rdx = t109;

    // 0x182241d0b: mov r11, qword ptr [rbp - 0x80]
    r11 = v4834;

    // 0x182241d13: sub r15, rax
    r15 = t110;

    // 0x182241d16: sub r15, rdx
    r15 = v6224;

    // 0x182241d19: mov r8, r10
    r8 = v5845;

    // 0x182241d1c: sub r8, rax
    r8 = t111;

    // 0x182241d1f: sub r8, rdx
    r8 = v6242;

    // 0x182241d22: add rax, r14
    rax = t112;

    // 0x182241d25: add rax, rdx
    rax = v6258;

    // 0x182241d28: mov r14, qword ptr [rbp - 0x10]
    r14 = v4956;

    // 0x182241d30: sub r8, r15
    r8 = v6250;

    // 0x182241d33: add rax, r15
    rax = v6266;

    // 0x182241d3a: add rax, r8
    rax = v6288;

    // 0x182241d3d: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x182241d44: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5548;

    // 0x182241d51: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6023;

    // 0x182241d55: add rsi, rdx
    rsi = v6334;

    // 0x182241d58: sub rbx, rsi
    rbx = t113;

    // 0x182241d5b: neg rsi
    rsi = t114;

    // 0x182241d5e: mov rax, rsi
    rax = v6352;

    // 0x182241d61: sub rsi, qword ptr [rbp - 0xb0]
    rsi = t115;

    // 0x182241d72: mov r15, qword ptr [rbp - 0x30]
    r15 = v3397;

    // 0x182241d80: add rcx, rsi
    rcx = t116;

    // 0x182241d83: mov rsi, rbx
    rsi = v6344;

    // 0x182241d8b: sub rax, rsi
    rax = v6360;

    // 0x182241d92: sub rcx, rsi
    rcx = v6389;

    // 0x182241d95: add rsi, rax
    rsi = v6411;

    // 0x182241d98: sub rcx, rax
    rcx = v6415;

    // 0x182241d9b: mov rax, rbx
    rax = v6344;

    // 0x182241d9e: sub rax, rsi
    rax = v6439;

    // 0x182241da1: mov rbx, r14
    rbx = v6274;

    // 0x182241da8: sub rcx, rax
    rcx = v6431;

    // 0x182241dab: mov r8, rax
    r8 = v6451;

    // 0x182241db8: add rax, rcx
    rax = t117;

    // 0x182241dbb: add rdx, qword ptr [rbp - 0xc8]
    rdx = t118;

    // 0x182241dc2: add rdx, rsi
    rdx = v6475;

    // 0x182241dc5: add rdx, r8
    rdx = v6483;

    // 0x182241dc8: mov r14, r13
    r14 = v5819;

    // 0x182241dcf: add rdx, rax
    rdx = v6491;

    // 0x182241dd7: mov r8, qword ptr [rbp - 0x138]
    r8 = v2820;

    // 0x182241de8: add r8, rax
    r8 = t119;

    // 0x182241deb: add r8, qword ptr [rbp - 0xb8]
    r8 = t120;

    // 0x182241dff: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3098;

    // 0x182241e47: imul rdi, r8
    rdi = v6536;

    // 0x182241e4b: mov rsi, rcx
    rsi = v6565;

    // 0x182241e4e: sub rsi, rdi
    rsi = t121;

    // 0x182241e51: mov r15, qword ptr [rbp - 0x80]
    r15 = v4834;

    // 0x182241e59: sub r8, rdi
    r8 = t122;

    // 0x182241e5c: sub r8, rsi
    r8 = v6638;

    // 0x182241e5f: mov rax, r8
    rax = v6646;

    // 0x182241e62: mov r8, r11
    r8 = v6592;

    // 0x182241e65: sub r8, rdi
    r8 = t123;

    // 0x182241e68: sub r8, rsi
    r8 = v6658;

    // 0x182241e6b: add rdi, r13
    rdi = t124;

    // 0x182241e6e: add rdi, rsi
    rdi = v6674;

    // 0x182241e75: sub r8, rax
    r8 = v6666;

    // 0x182241e78: add rdi, rax
    rdi = v6682;

    // 0x182241e7f: mov rbx, r14
    rbx = v6499;

    // 0x182241e82: add rdi, r8
    rdi = v6702;

    // 0x182241e8a: mov r14, qword ptr [rbp - 0x58]
    r14 = v6092;

    // 0x182241e8e: add r14, qword ptr [rbp - 0x60]
    r14 = v6735;

    // 0x182241e92: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6042;

    // 0x182241e99: sub rdx, r14
    rdx = t125;

    // 0x182241ea5: mov rax, rdx
    rax = v6747;

    // 0x182241ea8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4535;

    // 0x182241eb0: sub rcx, rax
    rcx = v6755;

    // 0x182241eb3: sub rdx, rax
    rdx = v6747;

    // 0x182241eb6: sub r11, rax
    r11 = v6763;

    // 0x182241eb9: add r14, rax
    r14 = v6783;

    // 0x182241ec0: sub rdx, rcx
    rdx = v6795;

    // 0x182241ec3: sub r11, rcx
    r11 = v6803;

    // 0x182241ec6: add r14, rcx
    r14 = v6819;

    // 0x182241ec9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4956;

    // 0x182241ed1: sub r11, rdx
    r11 = v6831;

    // 0x182241ed4: add r14, rdx
    r14 = v6849;

    // 0x182241edb: add r14, r11
    r14 = v6869;

    // 0x182241ee3: add r9, qword ptr [rbp - 0x68]
    r9 = v6107;

    // 0x182241ee7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5896;

    // 0x182241eee: sub rcx, r9
    rcx = t126;

    // 0x182241ef1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5596;

    // 0x182241eff: mov rax, rcx
    rax = v6902;

    // 0x182241f06: sub rdx, rax
    rdx = v6912;

    // 0x182241f09: sub rcx, rax
    rcx = v6902;

    // 0x182241f0c: sub r10, rax
    r10 = v6920;

    // 0x182241f0f: add r9, rax
    r9 = v6928;

    // 0x182241f16: sub rcx, rdx
    rcx = v6950;

    // 0x182241f19: sub r10, rdx
    r10 = v6958;

    // 0x182241f1c: add r9, rdx
    r9 = v6966;

    // 0x182241f23: sub r10, rcx
    r10 = v6986;

    // 0x182241f26: add r9, rcx
    r9 = v6994;

    // 0x182241f2d: add r9, r10
    r9 = v7014;

    // 0x182241f38: mov r9, qword ptr [rbp - 8]
    r9 = v6171;

    // 0x182241f3c: add r9, qword ptr [rbp - 0x70]
    r9 = v7045;

    // 0x182241f40: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2987;

    // 0x182241f44: add rcx, r9
    rcx = t127;

    // 0x182241f47: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6115;

    // 0x182241f4e: sub rdx, r9
    rdx = t128;

    // 0x182241f51: mov rax, rdx
    rax = v7067;

    // 0x182241f58: add rcx, rax
    rcx = v7057;

    // 0x182241f5b: add r9, rax
    r9 = v7047;

    // 0x182241f5e: sub rdx, rax
    rdx = v7067;

    // 0x182241f61: neg r9
    r9 = t129;

    // 0x182241f64: mov rax, r9
    rax = v7105;

    // 0x182241f6b: add rcx, rax
    rcx = v7081;

    // 0x182241f6e: sub rdx, rax
    rdx = v7097;

    // 0x182241f71: sub r9, rax
    r9 = v7105;

    // 0x182241f78: add rcx, rdx
    rcx = v7119;

    // 0x182241f7b: sub r9, rdx
    r9 = v7135;

    // 0x182241f82: add r9, rcx
    r9 = v7147;

    // 0x182241f8d: mov rax, qword ptr [rbp - 0x30]
    rax = v3397;

    // 0x182241f99: or rax, qword ptr [rbp - 0x140]
    rax = v2937;

    // 0x182241fa0: or rax, r15
    rax = v6632;

    // 0x182241fa3: or rax, rsi
    rax = v6781;

    // 0x182241fa6: or rax, rbx
    rax = v6714;

    // 0x182241fa9: or rax, r8
    rax = v6847;

    // 0x182241fb4: add rax, qword ptr [rbp - 0x118]
    rax = v3655;

    // 0x182241fc3: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4020;

    // 0x182241fca: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4564;

    // 0x182241fe5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5027;

    // 0x182241fe9: sub rcx, rdx
    rcx = t130;

    // 0x182241fec: sub rcx, rax
    rcx = v7285;

    // 0x182241fef: mov rsi, rcx
    rsi = v7293;

    // 0x182241ffc: add rcx, rsi
    rcx = t131;

    // 0x18224200a: add rdx, rax
    rdx = v7317;

    // 0x18224201a: add rax, rcx
    rax = v7335;

    // 0x182242037: add rax, qword ptr [rbp - 0x130]
    rax = v3028;

    // 0x182242042: add rax, qword ptr [rbp - 0xf0]
    rax = v7376;

    // 0x182242049: add rax, qword ptr [rbp - 0xe8]
    rax = v7384;

    // 0x182242050: add rax, qword ptr [rbp - 0xe0]
    rax = v7392;

    // 0x182242057: add rax, qword ptr [rbp - 0xd8]
    rax = v7400;

    // 0x18224205e: add rax, qword ptr [rbp - 0xd0]
    rax = v7408;

    // 0x18224207d: pop rbp
    rbp = v2057;

    // 0x18222210b: mov rsp, r12
    rsp = v6308;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6300;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6505;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6716;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6873;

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
    rcx = v7026;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7167;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7238;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7522;

    // 0x18005c632: mov rsi, rdx
    rsi = v7476;

    // 0x18005c635: imul rsi, r11
    rsi = t132;

    // 0x18005c639: mov rax, rsi
    rax = v7588;

    // 0x18005c63c: shr rax, 0x20
    rax = t133;

    // 0x18005c640: mov rcx, rsi
    rcx = v7588;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t134;

    // 0x18005c647: shr rax, cl
    rax = t135;

    // 0x18005c64a: xor rax, rsi
    rax = t136;

    // 0x18005c64d: imul rax, r11
    rax = t137;

    // 0x18005c651: xor rax, rdx
    rax = t138;

    // 0x18005c65e: imul rdx, rax
    rdx = t139;

    // 0x18005c66c: xor rcx, rdx
    rcx = t140;

    // 0x18005c67e: imul rax, rdx
    rax = t141;

    // 0x18005c68c: xor rsi, rax
    rsi = t142;

    // 0x18005c68f: mov r11, rcx
    r11 = v7643;

    // 0x18005c697: mov rax, r11
    rax = v7673;

    // 0x18005c69a: mul r10
    rax = t143;
    rdx = t144;

    // 0x18005c69d: div r8
    rax = t145;
    rdx = t146;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee6f = t154;
    *(uint8_t*)0x7fff001fee6e = t155;
    *(uint8_t*)0x7fff001fee6d = t156;
    *(uint8_t*)0x7fff001fee6c = t157;
    *(uint8_t*)0x7fff001fee6b = t158;
    *(uint8_t*)0x7fff001fee6a = t159;
    *(uint8_t*)0x7fff001fee69 = t160;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t161;
    *(uint8_t*)0x7fff001fee76 = t162;
    *(uint8_t*)0x7fff001fee75 = t163;
    *(uint8_t*)0x7fff001fee74 = t164;
    *(uint8_t*)0x7fff001fee73 = t165;
    *(uint8_t*)0x7fff001fee72 = t166;
    *(uint8_t*)0x7fff001fee71 = t167;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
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
    *(uint8_t*)0x7fff001fee97 = t175;
    *(uint8_t*)0x7fff001fee96 = t176;
    *(uint8_t*)0x7fff001fee95 = t177;
    *(uint8_t*)0x7fff001fee94 = t178;
    *(uint8_t*)0x7fff001fee93 = t179;
    *(uint8_t*)0x7fff001fee92 = t180;
    *(uint8_t*)0x7fff001fee91 = t181;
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
    *(uint8_t*)0x7fff001feeaf = t182;
    *(uint8_t*)0x7fff001feeae = t183;
    *(uint8_t*)0x7fff001feead = t184;
    *(uint8_t*)0x7fff001feeac = t185;
    *(uint8_t*)0x7fff001feeab = t186;
    *(uint8_t*)0x7fff001feeaa = t187;
    *(uint8_t*)0x7fff001feea9 = t188;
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
    *(uint8_t*)0x7fff001fef1f = t189;
    *(uint8_t*)0x7fff001fef1e = t190;
    *(uint8_t*)0x7fff001fef1d = t191;
    *(uint8_t*)0x7fff001fef1c = t192;
    *(uint8_t*)0x7fff001fef1b = t193;
    *(uint8_t*)0x7fff001fef1a = t194;
    *(uint8_t*)0x7fff001fef19 = t195;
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
    *(uint8_t*)0x7fff001fef5f = t196;
    *(uint8_t*)0x7fff001fef5e = t197;
    *(uint8_t*)0x7fff001fef5d = t198;
    *(uint8_t*)0x7fff001fef5c = t199;
    *(uint8_t*)0x7fff001fef5b = t200;
    *(uint8_t*)0x7fff001fef5a = t201;
    *(uint8_t*)0x7fff001fef59 = t202;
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
    *(uint8_t*)0x7fff001fef77 = t203;
    *(uint8_t*)0x7fff001fef76 = t204;
    *(uint8_t*)0x7fff001fef75 = t205;
    *(uint8_t*)0x7fff001fef74 = t206;
    *(uint8_t*)0x7fff001fef73 = t207;
    *(uint8_t*)0x7fff001fef72 = t208;
    *(uint8_t*)0x7fff001fef71 = t209;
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
    *(uint8_t*)0x7fff001fefa7 = t210;
    *(uint8_t*)0x7fff001fefa6 = t211;
    *(uint8_t*)0x7fff001fefa5 = t212;
    *(uint8_t*)0x7fff001fefa4 = t213;
    *(uint8_t*)0x7fff001fefa3 = t214;
    *(uint8_t*)0x7fff001fefa2 = t215;
    *(uint8_t*)0x7fff001fefa1 = t216;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t217;
    *(uint8_t*)0x7fff001fefae = t218;
    *(uint8_t*)0x7fff001fefad = t219;
    *(uint8_t*)0x7fff001fefac = t220;
    *(uint8_t*)0x7fff001fefab = t221;
    *(uint8_t*)0x7fff001fefaa = t222;
    *(uint8_t*)0x7fff001fefa9 = t223;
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
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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

    // 0x1822206cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800abecd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800abede: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822411a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822411af: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x7b;
    *(uint8_t*)0x7fff001fed76 = 0x7c;
    *(uint8_t*)0x7fff001fed75 = 0x1b;
    *(uint8_t*)0x7fff001fed74 = 0x4b;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0x44;
    *(uint8_t*)0x7fff001fed71 = 0x5c;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1822411c0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1822411de: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t224;
    *(uint8_t*)0x7fff001fecfe = t225;
    *(uint8_t*)0x7fff001fecfd = t226;
    *(uint8_t*)0x7fff001fecfc = t227;
    *(uint8_t*)0x7fff001fecfb = t228;
    *(uint8_t*)0x7fff001fecfa = t229;
    *(uint8_t*)0x7fff001fecf9 = t230;
    *(uint64_t*)0x7fff001fecf8 = v2820;

    // 0x1822411f1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd5d231f1b1d3f224;

    // 0x1822411f7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x182241207: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf72ec1d9857d6e;

    // 0x18224120d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x182241216: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t231;
    *(uint8_t*)0x7fff001fedc6 = t232;
    *(uint8_t*)0x7fff001fedc5 = t233;
    *(uint8_t*)0x7fff001fedc4 = t234;
    *(uint8_t*)0x7fff001fedc3 = t235;
    *(uint8_t*)0x7fff001fedc2 = t236;
    *(uint8_t*)0x7fff001fedc1 = t237;
    *(uint64_t*)0x7fff001fedc0 = v2907;

    // 0x182241227: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf72ec1d9857d6d;

    // 0x18224122e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2937;

    // 0x182241241: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t238;
    *(uint8_t*)0x7fff001fee2e = t239;
    *(uint8_t*)0x7fff001fee2d = t240;
    *(uint8_t*)0x7fff001fee2c = t241;
    *(uint8_t*)0x7fff001fee2b = t242;
    *(uint8_t*)0x7fff001fee2a = t243;
    *(uint8_t*)0x7fff001fee29 = t244;
    *(uint64_t*)0x7fff001fee28 = v2961;

    // 0x18224124d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t245;
    *(uint8_t*)0x7fff001fed86 = t246;
    *(uint8_t*)0x7fff001fed85 = t247;
    *(uint8_t*)0x7fff001fed84 = t248;
    *(uint8_t*)0x7fff001fed83 = t249;
    *(uint8_t*)0x7fff001fed82 = t250;
    *(uint8_t*)0x7fff001fed81 = t251;
    *(uint64_t*)0x7fff001fed80 = v2974;

    // 0x18224125c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t252;
    *(uint8_t*)0x7fff001fedbe = t253;
    *(uint8_t*)0x7fff001fedbd = t254;
    *(uint8_t*)0x7fff001fedbc = t255;
    *(uint8_t*)0x7fff001fedbb = t256;
    *(uint8_t*)0x7fff001fedba = t257;
    *(uint8_t*)0x7fff001fedb9 = t258;
    *(uint64_t*)0x7fff001fedb8 = v2987;

    // 0x182241268: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3000;

    // 0x182241277: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t259;
    *(uint8_t*)0x7fff001fed9e = t260;
    *(uint8_t*)0x7fff001fed9d = t261;
    *(uint8_t*)0x7fff001fed9c = t262;
    *(uint8_t*)0x7fff001fed9b = t263;
    *(uint8_t*)0x7fff001fed9a = t264;
    *(uint8_t*)0x7fff001fed99 = t265;
    *(uint64_t*)0x7fff001fed98 = v3013;

    // 0x1822412bd: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3049;

    // 0x1822412ca: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x1822412db: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xaf;
    *(uint8_t*)0x7fff001fed0e = 0x75;
    *(uint8_t*)0x7fff001fed0d = 0xe6;
    *(uint8_t*)0x7fff001fed0c = 0xc;
    *(uint8_t*)0x7fff001fed0b = 0x11;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v3098;

    // 0x1822412e5: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x50;
    *(uint8_t*)0x7fff001fed7e = 0x89;
    *(uint8_t*)0x7fff001fed7d = 0x99;
    *(uint8_t*)0x7fff001fed7c = 0xf4;
    *(uint8_t*)0x7fff001fed7b = 0xee;
    *(uint8_t*)0x7fff001fed7a = 0x9b;
    *(uint8_t*)0x7fff001fed79 = 0x35;
    *(uint64_t*)0x7fff001fed78 = v3116;

    // 0x1822412ef: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t266;
    *(uint8_t*)0x7fff001feda6 = t267;
    *(uint8_t*)0x7fff001feda5 = t268;
    *(uint8_t*)0x7fff001feda4 = t269;
    *(uint8_t*)0x7fff001feda3 = t270;
    *(uint8_t*)0x7fff001feda2 = t271;
    *(uint8_t*)0x7fff001feda1 = t272;
    *(uint64_t*)0x7fff001feda0 = v3135;

    // 0x1822412f9: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t273;
    *(uint8_t*)0x7fff001fedae = t274;
    *(uint8_t*)0x7fff001fedad = t275;
    *(uint8_t*)0x7fff001fedac = t276;
    *(uint8_t*)0x7fff001fedab = t277;
    *(uint8_t*)0x7fff001fedaa = t278;
    *(uint8_t*)0x7fff001feda9 = t279;
    *(uint64_t*)0x7fff001feda8 = v3154;

    // 0x182241304: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182241339: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3229;

    // 0x18224135a: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t280;
    *(uint8_t*)0x7fff001fedd6 = t281;
    *(uint8_t*)0x7fff001fedd5 = t282;
    *(uint8_t*)0x7fff001fedd4 = t283;
    *(uint8_t*)0x7fff001fedd3 = t284;
    *(uint8_t*)0x7fff001fedd2 = t285;
    *(uint8_t*)0x7fff001fedd1 = t286;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x182241365: mov qword ptr [rsi + r13], rdi
    *(uint8_t*)0x7 = 0x2f;
    *(uint8_t*)0x6 = 0x44;
    *(uint8_t*)0x5 = 0x99;
    *(uint8_t*)0x4 = 0x73;
    *(uint8_t*)0x3 = 0x8b;
    *(uint8_t*)0x2 = 0xcb;
    *(uint8_t*)0x1 = 0xc;
    *(uint64_t*)0x0 = v3273;

    // 0x18224137c: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v3028;

    // 0x182241402: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3462;

    // 0x182241424: cmp rax, r10
    *(bytes<0>*)<sym> = 0x65a3845eb08bb1d8;

    // 0x18224142a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3511;

    // 0x18224145b: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3579;

    // 0x18224146f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x43;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0x96;
    *(uint8_t*)0x7fff001fee04 = 0x21;
    *(uint8_t*)0x7fff001fee03 = 0xaf;
    *(uint8_t*)0x7fff001fee02 = 0x8;
    *(uint8_t*)0x7fff001fee01 = 0x21;
    *(uint64_t*)0x7fff001fee00 = v3397;

    // 0x182241489: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x13;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v3632;

    // 0x18224149d: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x97;
    *(uint8_t*)0x7fff001fed1a = 0xec;
    *(uint8_t*)0x7fff001fed19 = 0x55;
    *(uint64_t*)0x7fff001fed18 = v3655;

    // 0x1822414b2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3686;

    // 0x1822414e4: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t287;
    *(uint8_t*)0x7fff001fee16 = t288;
    *(uint8_t*)0x7fff001fee15 = t289;
    *(uint8_t*)0x7fff001fee14 = t290;
    *(uint8_t*)0x7fff001fee13 = t291;
    *(uint8_t*)0x7fff001fee12 = t292;
    *(uint8_t*)0x7fff001fee11 = t293;
    *(uint64_t*)0x7fff001fee10 = v3746;

    // 0x18224151a: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1822415c5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x7e;
    *(uint8_t*)0x7fff001fed26 = 0xfa;
    *(uint8_t*)0x7fff001fed25 = 0x10;
    *(uint8_t*)0x7fff001fed24 = 0x81;
    *(uint8_t*)0x7fff001fed23 = 0x3c;
    *(uint8_t*)0x7fff001fed22 = 0x22;
    *(uint8_t*)0x7fff001fed21 = 0x4e;
    *(uint64_t*)0x7fff001fed20 = v4020;

    // 0x18224160f: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x1821d35a7 = 0x0;
    *(uint8_t*)0x1821d35a6 = 0x0;
    *(uint8_t*)0x1821d35a5 = 0x0;
    *(uint8_t*)0x1821d35a4 = 0x0;
    *(uint8_t*)0x1821d35a3 = 0xe1;
    *(uint8_t*)0x1821d35a2 = 0xb9;
    *(uint8_t*)0x1821d35a1 = 0x63;
    *(uint64_t*)0x1821d35a0 = v3482;

    // 0x182241629: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9b57812d932336f1;

    // 0x18224165e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4194;

    // 0x182241735: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4445;

    // 0x182241780: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4535;

    // 0x18224178e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x6b;
    *(uint8_t*)0x7fff001fed36 = 0xe1;
    *(uint8_t*)0x7fff001fed35 = 0x2;
    *(uint8_t*)0x7fff001fed34 = 0x1c;
    *(uint8_t*)0x7fff001fed33 = 0x20;
    *(uint8_t*)0x7fff001fed32 = 0x62;
    *(uint8_t*)0x7fff001fed31 = 0x57;
    *(uint64_t*)0x7fff001fed30 = v4564;

    // 0x182241879: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4834;

    // 0x1822418ba: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x1821d35af = 0x0;
    *(uint8_t*)0x1821d35ae = 0x0;
    *(uint8_t*)0x1821d35ad = 0x0;
    *(uint8_t*)0x1821d35ac = 0x0;
    *(uint8_t*)0x1821d35ab = 0x97;
    *(uint8_t*)0x1821d35aa = 0xec;
    *(uint8_t*)0x1821d35a9 = 0x55;
    *(uint64_t*)0x1821d35a8 = v4012;

    // 0x1822418d5: cmp r15, rax
    *(bytes<0>*)<sym> = t294;

    // 0x1822418e8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4956;

    // 0x18224191b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t295;
    *(uint8_t*)0x7fff001fede6 = t296;
    *(uint8_t*)0x7fff001fede5 = t297;
    *(uint8_t*)0x7fff001fede4 = t298;
    *(uint8_t*)0x7fff001fede3 = t299;
    *(uint8_t*)0x7fff001fede2 = t300;
    *(uint8_t*)0x7fff001fede1 = t301;
    *(uint64_t*)0x7fff001fede0 = v5027;

    // 0x182241a48: cmp r12, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x182241a57: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5394;

    // 0x182241acb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb5;
    *(uint8_t*)0x7fff001fee0e = 0x5e;
    *(uint8_t*)0x7fff001fee0d = 0x48;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0x9e;
    *(uint8_t*)0x7fff001fee0a = 0x31;
    *(uint8_t*)0x7fff001fee09 = 0xd4;
    *(uint64_t*)0x7fff001fee08 = v5548;

    // 0x182241b06: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x33;
    *(uint8_t*)0x7fff001fee16 = 0x20;
    *(uint8_t*)0x7fff001fee15 = 0xa4;
    *(uint8_t*)0x7fff001fee14 = 0x90;
    *(uint8_t*)0x7fff001fee13 = 0x27;
    *(uint8_t*)0x7fff001fee12 = 0xde;
    *(uint8_t*)0x7fff001fee11 = 0x96;
    *(uint64_t*)0x7fff001fee10 = v5596;

    // 0x182241b37: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xbf;
    *(uint8_t*)0x7fff001fedf6 = 0x6f;
    *(uint8_t*)0x7fff001fedf5 = 0x22;
    *(uint8_t*)0x7fff001fedf4 = 0x86;
    *(uint8_t*)0x7fff001fedf3 = 0x66;
    *(uint8_t*)0x7fff001fedf2 = 0x7c;
    *(uint8_t*)0x7fff001fedf1 = 0x80;
    *(uint64_t*)0x7fff001fedf0 = v5635;

    // 0x182241b53: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5670;

    // 0x182241b6f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5703;

    // 0x182241b8b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5736;

    // 0x182241ba6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5769;

    // 0x182241bc1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5802;

    // 0x182241bff: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xfd;
    *(uint8_t*)0x7fff001fedee = 0x5;
    *(uint8_t*)0x7fff001feded = 0x27;
    *(uint8_t*)0x7fff001fedec = 0x19;
    *(uint8_t*)0x7fff001fedeb = 0xca;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0xfe;
    *(uint64_t*)0x7fff001fede8 = v5863;

    // 0x182241c1e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t303;
    *(uint8_t*)0x7fff001fedae = t304;
    *(uint8_t*)0x7fff001fedad = t305;
    *(uint8_t*)0x7fff001fedac = t306;
    *(uint8_t*)0x7fff001fedab = t307;
    *(uint8_t*)0x7fff001fedaa = t308;
    *(uint8_t*)0x7fff001feda9 = t309;
    *(uint64_t*)0x7fff001feda8 = v5896;

    // 0x182241c3d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5939;

    // 0x182241c74: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t310;
    *(uint8_t*)0x7fff001fed6e = t311;
    *(uint8_t*)0x7fff001fed6d = t312;
    *(uint8_t*)0x7fff001fed6c = t313;
    *(uint8_t*)0x7fff001fed6b = t314;
    *(uint8_t*)0x7fff001fed6a = t315;
    *(uint8_t*)0x7fff001fed69 = t316;
    *(uint64_t*)0x7fff001fed68 = v6000;

    // 0x182241c86: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t317;
    *(uint8_t*)0x7fff001fedfe = t318;
    *(uint8_t*)0x7fff001fedfd = t319;
    *(uint8_t*)0x7fff001fedfc = t320;
    *(uint8_t*)0x7fff001fedfb = t321;
    *(uint8_t*)0x7fff001fedfa = t322;
    *(uint8_t*)0x7fff001fedf9 = t323;
    *(uint64_t*)0x7fff001fedf8 = v6023;

    // 0x182241c9e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t324;
    *(uint8_t*)0x7fff001feda6 = t325;
    *(uint8_t*)0x7fff001feda5 = t326;
    *(uint8_t*)0x7fff001feda4 = t327;
    *(uint8_t*)0x7fff001feda3 = t328;
    *(uint8_t*)0x7fff001feda2 = t329;
    *(uint8_t*)0x7fff001feda1 = t330;
    *(uint64_t*)0x7fff001feda0 = v6042;

    // 0x182241ca9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6061;

    // 0x182241cb7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xfd;
    *(uint8_t*)0x7fff001fedde = 0x7;
    *(uint8_t*)0x7fff001feddd = 0xa8;
    *(uint8_t*)0x7fff001feddc = 0xde;
    *(uint8_t*)0x7fff001feddb = 0x5a;
    *(uint8_t*)0x7fff001fedda = 0xc4;
    *(uint8_t*)0x7fff001fedd9 = 0xe1;
    *(uint64_t*)0x7fff001fedd8 = v6092;

    // 0x182241ccd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t331;
    *(uint8_t*)0x7fff001fed9e = t332;
    *(uint8_t*)0x7fff001fed9d = t333;
    *(uint8_t*)0x7fff001fed9c = t334;
    *(uint8_t*)0x7fff001fed9b = t335;
    *(uint8_t*)0x7fff001fed9a = t336;
    *(uint8_t*)0x7fff001fed99 = t337;
    *(uint64_t*)0x7fff001fed98 = v6115;

    // 0x182241cde: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6138;

    // 0x182241cf0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t338;
    *(uint8_t*)0x7fff001fee2e = t339;
    *(uint8_t*)0x7fff001fee2d = t340;
    *(uint8_t*)0x7fff001fee2c = t341;
    *(uint8_t*)0x7fff001fee2b = t342;
    *(uint8_t*)0x7fff001fee2a = t343;
    *(uint8_t*)0x7fff001fee29 = t344;
    *(uint64_t*)0x7fff001fee28 = v6171;

    // 0x182241d48: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb5;
    *(uint8_t*)0x7fff001fee46 = 0x5e;
    *(uint8_t*)0x7fff001fee45 = 0x48;
    *(uint8_t*)0x7fff001fee44 = 0xba;
    *(uint8_t*)0x7fff001fee43 = 0x9e;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0xd4;
    *(uint64_t*)0x7fff001fee40 = v6310;

    // 0x182241d4c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v6300;

    // 0x182241dd2: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v6505;

    // 0x182241e85: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
    *(uint64_t*)0x7fff001fee90 = v6716;

    // 0x182241ede: mov qword ptr [r12 + 0x68], r14
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6873;

    // 0x182241f30: mov qword ptr [r12 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xe1;
    *(uint8_t*)0x7fff001fefa2 = 0xb9;
    *(uint8_t*)0x7fff001fefa1 = 0x63;
    *(uint64_t*)0x7fff001fefa0 = v7026;

    // 0x182241f85: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t366;
    *(uint8_t*)0x7fff001fefae = t367;
    *(uint8_t*)0x7fff001fefad = t368;
    *(uint8_t*)0x7fff001fefac = t369;
    *(uint8_t*)0x7fff001fefab = t370;
    *(uint8_t*)0x7fff001fefaa = t371;
    *(uint8_t*)0x7fff001fefa9 = t372;
    *(uint64_t*)0x7fff001fefa8 = v7167;

    // 0x182241fbb: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x97;
    *(uint8_t*)0x7fff001fefca = 0xec;
    *(uint8_t*)0x7fff001fefc9 = 0x55;
    *(uint64_t*)0x7fff001fefc8 = v7238;

    // 0x18224201d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0x67;
    *(uint8_t*)0x7fff001fefdd = 0xc0;
    *(uint8_t*)0x7fff001fefdc = 0xe9;
    *(uint8_t*)0x7fff001fefdb = 0xb1;
    *(uint8_t*)0x7fff001fefda = 0x8e;
    *(uint8_t*)0x7fff001fefd9 = 0x9e;
    *(uint64_t*)0x7fff001fefd8 = v7343;

    // 0x18222210e: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x182222113;

    // 0x18222211b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x182222120;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t373;
    *(uint8_t*)0x7fff001feff6 = t374;
    *(uint8_t*)0x7fff001feff5 = t375;
    *(uint8_t*)0x7fff001feff4 = t376;
    *(uint8_t*)0x7fff001feff3 = t377;
    *(uint8_t*)0x7fff001feff2 = t378;
    *(uint8_t*)0x7fff001feff1 = t379;
    *(uint64_t*)0x7fff001feff0 = v7512;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t380;
    *(uint8_t*)0x7fff001fefee = t381;
    *(uint8_t*)0x7fff001fefed = t382;
    *(uint8_t*)0x7fff001fefec = t383;
    *(uint8_t*)0x7fff001fefeb = t384;
    *(uint8_t*)0x7fff001fefea = t385;
    *(uint8_t*)0x7fff001fefe9 = t386;
    *(uint64_t*)0x7fff001fefe8 = v7502;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t387;
    *(uint8_t*)0x7fff001fefe6 = t388;
    *(uint8_t*)0x7fff001fefe5 = t389;
    *(uint8_t*)0x7fff001fefe4 = t390;
    *(uint8_t*)0x7fff001fefe3 = t391;
    *(uint8_t*)0x7fff001fefe2 = t392;
    *(uint8_t*)0x7fff001fefe1 = t393;
    *(uint64_t*)0x7fff001fefe0 = v7468;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7524;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t394;
```
