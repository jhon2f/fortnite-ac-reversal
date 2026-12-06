# Devirtualized pseudocode — chain driver_14043d14a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043d14a` |
| seed | `0x1504cc2c679c73c8` |
| insns_emulated | `3340` |
| expected_insns | `696` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b403` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 667 |
| raw mem_writes | 6097 |
| stmts after lifting | 1684 |
| constant-only writes before fold | 952 |
| constant-only writes after fold  | 952 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 500 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x140337488
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b405
```

## CSE common sub-expressions

```
    t1 = (v3014 & v3001)
    t2 = (v2805 >> 0x1e)
    t3 = (v3111 & v3001)
    t4 = zext<?>(v3201)
    t5 = (v3252 >> 0x16)
    t6 = zext<?>(v3279)
    t7 = zext<?>(v3282)
    t8 = zext<?>(v3290)
    t9 = zext<?>(v3298)
   t10 = (v3306 >> 0x17)
   t11 = zext<?>(v3333)
   t12 = zext<?>(v3336)
   t13 = zext<?>(v3388)
   t14 = zext<?>(v3412)
   t15 = (v3404 << 0x17)
   t16 = (v3299 | v3420)
   t17 = (v3182 >> 0x2e)
   t18 = concat(0x0, (((~(v3472) & ~(v3476)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3511)
   t20 = (v3538 >> 0x3c)
   t21 = (v3666 >> 0x2d)
   t22 = zext<?>(v3760)
   t23 = zext<?>(v3777)
   t24 = (v3786 << 0x2e)
   t25 = (v3801 & v3427)
   t26 = (v3803 | v3794)
   t27 = (v4447 - v3817)
   t28 = (v4468 + v3817)
   t29 = (v4661 ^ v4659)
   t30 = (v4663 * v4659)
   t31 = (v4674 >> 0x3c)
   t32 = (v4683 >> 0x20)
   t33 = (v4685 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
   t34 = (v4692 ^ v4670)
   t35 = (v4719 * v4659)
   t36 = (v4732 ^ v4730)
   t37 = (v4734 * v4730)
   t38 = (v4745 >> 0x3c)
   t39 = (v4754 >> 0x20)
   t40 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
   t41 = (v4763 ^ v4741)
   t42 = (v4770 * v4730)
   t43 = (v4777 ^ v4726)
   t44 = (v4788 ^ v4781)
   t45 = (v4799 ^ v4797)
   t46 = (v4801 * v4797)
   t47 = (v4812 >> 0x3c)
   t48 = (v4821 >> 0x20)
   t49 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t50 = (v4830 ^ v4808)
   t51 = (v4837 * v4797)
   t52 = (v4844 ^ v4726)
   t53 = (v4857 ^ v4855)
   t54 = (v4859 * v4855)
   t55 = (v4870 >> 0x3c)
   t56 = (v4879 >> 0x20)
   t57 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t58 = (v4895 ^ v4848)
   t59 = (v4897 | v4790)
   t60 = (v4888 ^ v4866)
   t61 = (v4911 * v4855)
   t62 = (v4918 ^ v4726)
   t63 = (v4929 ^ v4922)
   t64 = (v4931 | v4904)
   t65 = concat(0x0, ((v4992 == 1) ? 0x1 : 0x0))
   t66 = (v4998 ^ v4996)
   t67 = (v5000 * v4996)
   t68 = (v5011 >> 0x3c)
   t69 = (v5020 >> 0x20)
   t70 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t71 = zext<?>(v5036)
   t72 = (v5029 ^ v5007)
   t73 = (v5044 * v4996)
   t74 = (v5051 ^ v4726)
   t75 = (v5055 - v5062)
   t76 = (v5078 + v5070)
   t77 = (v5080 * v5037)
   t78 = (v5094 - v5088)
   t79 = (v5512 - v5088)
   t80 = (v5520 - v5319)
   t81 = (v5536 + v5528)
   t82 = (v5546 + v5088)
   t83 = (v5554 + v5319)
   t84 = (v5570 + v5562)
   t85 = (v4551 - v5616)
   t86 = (v5618 - v5609)
   t87 = (v5634 + v5626)
   t88 = (v5037 | v4948)
   t89 = (v5661 * v5644)
   t90 = -(v5669)
   t91 = (v5681 + v5673)
   t92 = (v5673 - v5693)
   t93 = (v5705 + v5697)
   t94 = (v5728 - v5726)
   t95 = (v5730 * v5644)
   t96 = (v5636 * v5755)
   t97 = (v5775 - v5762)
   t98 = (v5791 + v5783)
   t99 = (v5801 + v5762)
  t100 = (v5817 + v5809)
  t101 = (v5819 + v5827)
  t102 = (v5872 - v5865)
  t103 = (v5882 + v5874)
  t104 = (v5884 * v5755)
  t105 = (v5905 - v5892)
  t106 = (v5921 + v5913)
  t107 = (v5892 + v5865)
  t108 = (v5939 + v5931)
  t109 = (v5941 + v5949)
  t110 = (v5974 - v5981)
  t111 = (v5991 + v5983)
  t112 = (v6001 + v5981)
  t113 = -(v6026)
  t114 = (v6028 * v5755)
  t115 = (v6026 + v6036)
  t116 = (v6048 - v6036)
  t117 = (v6058 + v6040)
  t118 = (v6083 - v5726)
  t119 = (v6090 - v6098)
  t120 = (v6108 + v6100)
  t121 = (v6118 + v6098)
  t122 = (v6122 + v5726)
  t123 = (v6158 - v6151)
  t124 = (v6168 + v6160)
  t125 = (v6170 * v5755)
  t126 = (v6191 - v6178)
  t127 = (v6207 + v6199)
  t128 = (v6178 + v6151)
  t129 = (v6229 + v6221)
  t130 = (v6231 + v6217)
  t131 = (v6277 + v5669)
  t132 = (v6285 + v5693)
  t133 = (v6309 + v6301)
  t134 = (v6311 + v5584)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2403)
  t199 = extract<55:48>(v2403)
  t200 = extract<47:40>(v2403)
  t201 = extract<39:32>(v2403)
  t202 = extract<31:24>(v2403)
  t203 = extract<23:16>(v2403)
  t204 = extract<15:8>(v2403)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v2805)
  t220 = extract<55:48>(v2805)
  t221 = extract<47:40>(v2805)
  t222 = extract<39:32>(v2805)
  t223 = extract<31:24>(v2805)
  t224 = extract<23:16>(v2805)
  t225 = extract<15:8>(v2805)
  t226 = extract<63:56>(v3016)
  t227 = extract<55:48>(v3016)
  t228 = extract<47:40>(v3016)
  t229 = extract<39:32>(v3016)
  t230 = extract<31:24>(v3016)
  t231 = extract<23:16>(v3016)
  t232 = extract<15:8>(v3016)
  t233 = extract<31:0>(v3182)
  t234 = (v3279 & 0x7fffff)
  t235 = (v3201 & 0x7fffff)
  t236 = extract<63:56>(v3182)
  t237 = extract<55:48>(v3182)
  t238 = extract<47:40>(v3182)
  t239 = extract<39:32>(v3182)
  t240 = extract<31:24>(v3182)
  t241 = extract<23:16>(v3182)
  t242 = extract<15:8>(v3182)
  t243 = extract<31:0>(v3319)
  t244 = (extract<31:0>(v3319) & 0x7fffff)
  t245 = (v3333 & 0x7fffff)
  t246 = (0x7fffff & v3333)
  t247 = extract<63:56>(v3427)
  t248 = extract<55:48>(v3427)
  t249 = extract<47:40>(v3427)
  t250 = extract<39:32>(v3427)
  t251 = extract<31:24>(v3427)
  t252 = extract<23:16>(v3427)
  t253 = extract<15:8>(v3427)
  t254 = extract<63:56>(v3445)
  t255 = extract<55:48>(v3445)
  t256 = extract<47:40>(v3445)
  t257 = extract<39:32>(v3445)
  t258 = extract<31:24>(v3445)
  t259 = extract<23:16>(v3445)
  t260 = extract<15:8>(v3445)
  t261 = (v3336 - v3388)
  t262 = extract<31:0>(v3478)
  t263 = extract<31:0>(v3445)
  t264 = (v3760 + v3511)
  t265 = extract<63:56>(v3817)
  t266 = extract<55:48>(v3817)
  t267 = extract<47:40>(v3817)
  t268 = extract<39:32>(v3817)
  t269 = extract<31:24>(v3817)
  t270 = extract<23:16>(v3817)
  t271 = extract<15:8>(v3817)
  t272 = extract<63:56>(v4449)
  t273 = extract<55:48>(v4449)
  t274 = extract<47:40>(v4449)
  t275 = extract<39:32>(v4449)
  t276 = extract<31:24>(v4449)
  t277 = extract<23:16>(v4449)
  t278 = extract<15:8>(v4449)
  t279 = extract<63:56>(v4553)
  t280 = extract<55:48>(v4553)
  t281 = extract<47:40>(v4553)
  t282 = extract<39:32>(v4553)
  t283 = extract<31:24>(v4553)
  t284 = extract<23:16>(v4553)
  t285 = extract<15:8>(v4553)
  t286 = extract<63:56>(v4579)
  t287 = extract<55:48>(v4579)
  t288 = extract<47:40>(v4579)
  t289 = extract<39:32>(v4579)
  t290 = extract<31:24>(v4579)
  t291 = extract<23:16>(v4579)
  t292 = extract<15:8>(v4579)
  t293 = extract<63:56>(v4472)
  t294 = extract<55:48>(v4472)
  t295 = extract<47:40>(v4472)
  t296 = extract<39:32>(v4472)
  t297 = extract<31:24>(v4472)
  t298 = extract<23:16>(v4472)
  t299 = extract<15:8>(v4472)
  t300 = (extract<31:0>(v4994) & 0x1)
  t301 = extract<63:56>(v5584)
  t302 = extract<55:48>(v5584)
  t303 = extract<47:40>(v5584)
  t304 = extract<39:32>(v5584)
  t305 = extract<31:24>(v5584)
  t306 = extract<23:16>(v5584)
  t307 = extract<15:8>(v5584)
  t308 = extract<63:56>(v5738)
  t309 = extract<55:48>(v5738)
  t310 = extract<47:40>(v5738)
  t311 = extract<39:32>(v5738)
  t312 = extract<31:24>(v5738)
  t313 = extract<23:16>(v5738)
  t314 = extract<15:8>(v5738)
  t315 = extract<63:56>(v5592)
  t316 = extract<55:48>(v5592)
  t317 = extract<47:40>(v5592)
  t318 = extract<39:32>(v5592)
  t319 = extract<31:24>(v5592)
  t320 = extract<23:16>(v5592)
  t321 = extract<15:8>(v5592)
  t322 = extract<63:56>(v5831)
  t323 = extract<55:48>(v5831)
  t324 = extract<47:40>(v5831)
  t325 = extract<39:32>(v5831)
  t326 = extract<31:24>(v5831)
  t327 = extract<23:16>(v5831)
  t328 = extract<15:8>(v5831)
  t329 = extract<63:56>(v5953)
  t330 = extract<55:48>(v5953)
  t331 = extract<47:40>(v5953)
  t332 = extract<39:32>(v5953)
  t333 = extract<31:24>(v5953)
  t334 = extract<23:16>(v5953)
  t335 = extract<15:8>(v5953)
  t336 = extract<63:56>(v6005)
  t337 = extract<55:48>(v6005)
  t338 = extract<47:40>(v6005)
  t339 = extract<39:32>(v6005)
  t340 = extract<31:24>(v6005)
  t341 = extract<23:16>(v6005)
  t342 = extract<15:8>(v6005)
  t343 = extract<63:56>(v6062)
  t344 = extract<55:48>(v6062)
  t345 = extract<47:40>(v6062)
  t346 = extract<39:32>(v6062)
  t347 = extract<31:24>(v6062)
  t348 = extract<23:16>(v6062)
  t349 = extract<15:8>(v6062)
  t350 = extract<63:56>(v6130)
  t351 = extract<55:48>(v6130)
  t352 = extract<47:40>(v6130)
  t353 = extract<39:32>(v6130)
  t354 = extract<31:24>(v6130)
  t355 = extract<23:16>(v6130)
  t356 = extract<15:8>(v6130)
  t357 = extract<63:56>(v6239)
  t358 = extract<55:48>(v6239)
  t359 = extract<47:40>(v6239)
  t360 = extract<39:32>(v6239)
  t361 = extract<31:24>(v6239)
  t362 = extract<23:16>(v6239)
  t363 = extract<15:8>(v6239)
  t364 = extract<7:0>(v6385)
  t365 = (0x2 * extract<7:0>(v6385))
  t366 = (0x3 * extract<7:0>(v6385))
  t367 = (0x4 * extract<7:0>(v6385))
  t368 = (0x5 * extract<7:0>(v6385))
  t369 = (0x6 * extract<7:0>(v6385))
  t370 = (0x7 * extract<7:0>(v6385))
  t371 = (0x8 * extract<7:0>(v6385))
  t372 = (0x9 * extract<7:0>(v6385))
  t373 = (0xa * extract<7:0>(v6385))
  t374 = (0xb * extract<7:0>(v6385))
  t375 = (0xc * extract<7:0>(v6385))
  t376 = (0xd * extract<7:0>(v6385))
  t377 = (0xe * extract<7:0>(v6385))
  t378 = (0xf * extract<7:0>(v6385))
  t379 = (0x10 * extract<7:0>(v6385))
  t380 = (0x11 * extract<7:0>(v6385))
  t381 = (0x12 * extract<7:0>(v6385))
  t382 = (0x13 * extract<7:0>(v6385))
  t383 = (0x14 * extract<7:0>(v6385))
  t384 = (0x15 * extract<7:0>(v6385))
  t385 = (0x16 * extract<7:0>(v6385))
  t386 = (0x17 * extract<7:0>(v6385))
  t387 = (0x18 * extract<7:0>(v6385))
  t388 = (0x19 * extract<7:0>(v6385))
  t389 = (0x1a * extract<7:0>(v6385))
  t390 = (0x1b * extract<7:0>(v6385))
  t391 = (0x1c * extract<7:0>(v6385))
  t392 = (0x1d * extract<7:0>(v6385))
  t393 = (0x1e * extract<7:0>(v6385))
  t394 = (0x1f * extract<7:0>(v6385))
  t395 = (0x20 * extract<7:0>(v6385))
  t396 = (0x21 * extract<7:0>(v6385))
  t397 = (0x22 * extract<7:0>(v6385))
  t398 = (0x23 * extract<7:0>(v6385))
  t399 = (0x24 * extract<7:0>(v6385))
  t400 = (0x25 * extract<7:0>(v6385))
  t401 = (0x26 * extract<7:0>(v6385))
  t402 = (0x27 * extract<7:0>(v6385))
  t403 = (0x28 * extract<7:0>(v6385))
  t404 = (0x29 * extract<7:0>(v6385))
  t405 = (0x2a * extract<7:0>(v6385))
  t406 = (0x2b * extract<7:0>(v6385))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016a243: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fde36d: mov rbp, rsp
    rbp = v2783;

    // 0x140fde377: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x140fde37c: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140fde3a7: mov r8, rdx
    r8 = v2846;

    // 0x140fde3ae: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140fde3d0: imul rdx, r8
    rdx = v2883;

    // 0x140fde3ec: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140fde414: imul rsi, r8
    rsi = v2954;

    // 0x140fde42e: mov rdi, r10
    rdi = v2805;

    // 0x140fde431: and rdi, rax
    rdi = t1;

    // 0x140fde438: mov rdx, r13
    rdx = v2925;

    // 0x140fde43e: mov rcx, rdx
    rcx = v3036;

    // 0x140fde441: mov r11, rdx
    r11 = v3036;

    // 0x140fde450: mov rdx, rcx
    rdx = v3058;

    // 0x140fde462: shr r10, 0x1e
    r10 = t2;

    // 0x140fde466: and r10, rax
    r10 = t3;

    // 0x140fde469: mov rax, r13
    rax = v3093;

    // 0x140fde478: mov r13, r11
    r13 = v3045;

    // 0x140fde47f: mov rcx, r13
    rcx = v3151;

    // 0x140fde486: add rcx, rdx
    rcx = v3073;

    // 0x140fde489: mov rdi, rcx
    rdi = v3164;

    // 0x140fde48c: add rcx, rax
    rcx = v3142;

    // 0x140fde48f: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140fde49e: lea r9d, [rcx + r8]
    r9 = t4;

    // 0x140fde4a6: mov r12d, r9d
    r12 = t4;

    // 0x140fde4a9: sub r9d, eax
    r9 = t4;

    // 0x140fde4c0: mov rax, r8
    rax = v3182;

    // 0x140fde4c3: shr rax, 0x16
    rax = t5;

    // 0x140fde4c7: mov rdi, rcx
    rdi = v3174;

    // 0x140fde4d6: mov r15d, r8d
    r15 = t6;

    // 0x140fde4d9: and r15d, r14d
    r15 = t7;

    // 0x140fde4dc: and r12d, r14d
    r12 = t8;

    // 0x140fde4df: and r9d, r14d
    r9 = t9;

    // 0x140fde4e2: mov rsi, r8
    rsi = v3182;

    // 0x140fde4e9: shr rsi, 0x17
    rsi = t10;

    // 0x140fde4f1: lea eax, [rdi + rsi]
    rax = t11;

    // 0x140fde4f4: and esi, r14d
    rsi = t12;

    // 0x140fde509: add eax, edx
    rax = t11;

    // 0x140fde50b: mov r12d, eax
    r12 = t11;

    // 0x140fde50e: and r12d, r14d
    r12 = t13;

    // 0x140fde511: sub eax, ecx
    rax = t11;

    // 0x140fde513: sub eax, r15d
    rax = t11;

    // 0x140fde516: and r14d, eax
    r14 = t14;

    // 0x140fde519: shl rax, 0x17
    rax = t15;

    // 0x140fde51d: or r9, rax
    r9 = t16;

    // 0x140fde524: shr r8, 0x2e
    r8 = t17;

    // 0x140fde531: seta al
    rax = t18;

    // 0x140fde543: or ebx, eax
    rbx = t19;

    // 0x140fde545: mov r9, qword ptr [rbp - 0x40]
    r9 = v3093;

    // 0x140fde54d: mov rax, qword ptr [rbp - 0x60]
    rax = v2925;

    // 0x140fde559: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x140fde55d: shr rdi, 0x3c
    rdi = t20;

    // 0x140fde565: mov r10, r11
    r10 = v3245;

    // 0x140fde570: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3127;

    // 0x140fde57a: mov r8, qword ptr [rbp - 0x38]
    r8 = v3227;

    // 0x140fde5a1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3182;

    // 0x140fde5a5: shr rdx, 0x2d
    rdx = t21;

    // 0x140fde5d0: add r10d, dword ptr [rbp - 0x30]
    r10 = t22;

    // 0x140fde5d4: add r10d, eax
    r10 = t22;

    // 0x140fde5d7: add r10d, ebx
    r10 = t23;

    // 0x140fde5da: sub r10d, edi
    r10 = t23;

    // 0x140fde5dd: shl r10, 0x2e
    r10 = t24;

    // 0x140fde5eb: and rax, qword ptr [rbp - 8]
    rax = t25;

    // 0x140fde5ef: or rax, r10
    rax = t26;

    // 0x140fde5f2: mov r13, rax
    r13 = v3810;

    // 0x140fde5fa: mov r12, qword ptr [rbp - 0x60]
    r12 = v2925;

    // 0x140fde5fe: mov r14, r12
    r14 = v3821;

    // 0x140fde604: mov r10, r12
    r10 = v3821;

    // 0x140fde615: mov rcx, r8
    rcx = v3848;

    // 0x140fde623: mov rax, rsi
    rax = v3861;

    // 0x140fde631: add rax, r9
    rax = v3874;

    // 0x140fde634: mov r11, rax
    r11 = v3878;

    // 0x140fde637: add rax, rcx
    rax = v3854;

    // 0x140fde654: mov rbx, rax
    rbx = v3888;

    // 0x140fde65a: add rbx, rbx
    rbx = v3916;

    // 0x140fde65d: add rax, rdx
    rax = v3912;

    // 0x140fde660: mov rdi, rax
    rdi = v3931;

    // 0x140fde663: sub rax, rbx
    rax = v3931;

    // 0x140fde685: mov r15, r12
    r15 = v3821;

    // 0x140fde6ae: mov r10, rcx
    r10 = v3905;

    // 0x140fde6ff: mov rsi, r12
    rsi = v3821;

    // 0x140fde702: xor rsi, rax
    rsi = v4181;

    // 0x140fde709: mov rcx, rsi
    rcx = v4192;

    // 0x140fde710: mov rdx, rsi
    rdx = v4192;

    // 0x140fde724: mov r8, r12
    r8 = v3821;

    // 0x140fde727: mov r15, r12
    r15 = v3821;

    // 0x140fde72a: xor r8, rdi
    r8 = v4221;

    // 0x140fde731: mov rcx, r8
    rcx = v4234;

    // 0x140fde738: mov r9, r8
    r9 = v4234;

    // 0x140fde76a: mov rdi, r12
    rdi = v3821;

    // 0x140fde76d: xor rdi, rsi
    rdi = v4302;

    // 0x140fde774: mov rcx, rdi
    rcx = v4313;

    // 0x140fde77b: mov r8, rdi
    r8 = v4313;

    // 0x140fde7a6: mov r8, r12
    r8 = v3821;

    // 0x140fde7a9: xor r8, rdi
    r8 = v4369;

    // 0x140fde7b0: mov rcx, r8
    rcx = v4380;

    // 0x140fde7b7: mov r9, r8
    r9 = v4380;

    // 0x140fde7dc: mov r8, r10
    r8 = v4174;

    // 0x140fde7df: sub r8, r13
    r8 = t27;

    // 0x140fde7e6: imul r8, qword ptr [rbp - 0x28]
    r8 = v4449;

    // 0x140fde7eb: add r8, r13
    r8 = t28;

    // 0x140fde801: mov r9, r12
    r9 = v3821;

    // 0x140fde804: xor r9, rsi
    r9 = v4496;

    // 0x140fde80b: mov rcx, r9
    rcx = v4507;

    // 0x140fde812: mov rbx, r9
    rbx = v4507;

    // 0x140fde81c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x140fde820: mov r11, qword ptr [rcx]
    r11 = v2710;

    // 0x140fde827: mov r12, qword ptr [rcx + 8]
    r12 = v2048;

    // 0x140fde82b: mov r11, qword ptr [rcx + 0x30]
    r11 = v2050;

    // 0x140fde833: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x140fde83e: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x140fde849: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140fde85e: mov r11, qword ptr [rbp - 0x18]
    r11 = v2982;

    // 0x140fde882: mov r9, rdx
    r9 = v4655;

    // 0x140fde88f: mov r8, r12
    r8 = v4551;

    // 0x140fde892: xor r8, rdx
    r8 = t29;

    // 0x140fde895: imul r8, rdx
    r8 = t30;

    // 0x140fde899: mov rcx, r8
    rcx = v4670;

    // 0x140fde89c: shr rcx, 0x3c
    rcx = t31;

    // 0x140fde8a0: mov rsi, r8
    rsi = v4670;

    // 0x140fde8a3: shr rsi, 0x20
    rsi = t32;

    // 0x140fde8a7: shr rsi, cl
    rsi = t33;

    // 0x140fde8ad: mov r11, r9
    r11 = v4699;

    // 0x140fde8b4: xor rsi, r8
    rsi = t34;

    // 0x140fde8b7: imul rsi, rdx
    rsi = t35;

    // 0x140fde8c5: mov rdi, r12
    rdi = v4551;

    // 0x140fde8c8: xor rdi, rdx
    rdi = t36;

    // 0x140fde8cb: imul rdi, rdx
    rdi = t37;

    // 0x140fde8cf: mov rcx, rdi
    rcx = v4741;

    // 0x140fde8d2: shr rcx, 0x3c
    rcx = t38;

    // 0x140fde8d6: mov r8, rdi
    r8 = v4741;

    // 0x140fde8d9: shr r8, 0x20
    r8 = t39;

    // 0x140fde8dd: shr r8, cl
    r8 = t40;

    // 0x140fde8e0: xor r8, rdi
    r8 = t41;

    // 0x140fde8e3: imul r8, rdx
    r8 = t42;

    // 0x140fde8e7: xor r8, rsi
    r8 = t43;

    // 0x140fde8f4: xor rdx, r8
    rdx = t44;

    // 0x140fde901: mov r9, r12
    r9 = v4551;

    // 0x140fde904: xor r9, r8
    r9 = t45;

    // 0x140fde907: imul r9, r8
    r9 = t46;

    // 0x140fde90b: mov rcx, r9
    rcx = v4808;

    // 0x140fde90e: shr rcx, 0x3c
    rcx = t47;

    // 0x140fde912: mov rdi, r9
    rdi = v4808;

    // 0x140fde915: shr rdi, 0x20
    rdi = t48;

    // 0x140fde919: shr rdi, cl
    rdi = t49;

    // 0x140fde91c: xor rdi, r9
    rdi = t50;

    // 0x140fde91f: imul rdi, r8
    rdi = t51;

    // 0x140fde923: xor rdi, rsi
    rdi = t52;

    // 0x140fde930: mov r9, r12
    r9 = v4551;

    // 0x140fde933: xor r9, r8
    r9 = t53;

    // 0x140fde936: imul r9, r8
    r9 = t54;

    // 0x140fde93a: mov rcx, r9
    rcx = v4866;

    // 0x140fde93d: shr rcx, 0x3c
    rcx = t55;

    // 0x140fde941: mov rbx, r9
    rbx = v4866;

    // 0x140fde944: shr rbx, 0x20
    rbx = t56;

    // 0x140fde948: shr rbx, cl
    rbx = t57;

    // 0x140fde955: xor rcx, rdi
    rcx = t58;

    // 0x140fde958: or rcx, rdx
    rcx = t59;

    // 0x140fde95b: xor rbx, r9
    rbx = t60;

    // 0x140fde95e: imul rbx, r8
    rbx = t61;

    // 0x140fde962: xor rbx, rsi
    rbx = t62;

    // 0x140fde96f: xor r8, rbx
    r8 = t63;

    // 0x140fde976: mov r11, qword ptr [rbp - 0x80]
    r11 = v2807;

    // 0x140fde97d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2846;

    // 0x140fde991: sub r10, rax
    r10 = v4966;

    // 0x140fde994: imul r10, rdi
    r10 = v4968;

    // 0x140fde99b: or r8, rcx
    r8 = t64;

    // 0x140fde99e: sete r14b
    r14 = t65;

    // 0x140fde9ac: mov r9, r12
    r9 = v4551;

    // 0x140fde9af: xor r9, r8
    r9 = t66;

    // 0x140fde9b2: imul r9, r8
    r9 = t67;

    // 0x140fde9b6: mov rcx, r9
    rcx = v5007;

    // 0x140fde9b9: shr rcx, 0x3c
    rcx = t68;

    // 0x140fde9bd: mov rbx, r9
    rbx = v5007;

    // 0x140fde9c0: shr rbx, 0x20
    rbx = t69;

    // 0x140fde9c4: shr rbx, cl
    rbx = t70;

    // 0x140fde9c7: and r14d, edx
    r14 = t71;

    // 0x140fde9ca: xor rbx, r9
    rbx = t72;

    // 0x140fde9cd: imul rbx, r8
    rbx = t73;

    // 0x140fde9d1: xor rbx, rsi
    rbx = t74;

    // 0x140fde9d4: add r10, rax
    r10 = v4976;

    // 0x140fde9d7: sub rbx, r10
    rbx = t75;

    // 0x140fde9e4: add r8, rbx
    r8 = t76;

    // 0x140fde9e7: imul r8, r14
    r8 = t77;

    // 0x140fde9f8: sub rbx, r8
    rbx = t78;

    // 0x140fdea05: mov rdi, r15
    rdi = v4225;

    // 0x140fdea08: xor r15, rsi
    r15 = v5110;

    // 0x140fdea0f: mov rcx, r15
    rcx = v5121;

    // 0x140fdea16: mov rax, r15
    rax = v5121;

    // 0x140fdea2a: mov r9, rdi
    r9 = v5112;

    // 0x140fdea2d: xor r9, r13
    r9 = v5150;

    // 0x140fdea34: mov rcx, r9
    rcx = v5161;

    // 0x140fdea3b: mov rdx, r9
    rdx = v5161;

    // 0x140fdea6d: mov r9, rdi
    r9 = v5112;

    // 0x140fdea70: xor r9, rax
    r9 = v5228;

    // 0x140fdea77: mov rcx, r9
    rcx = v5239;

    // 0x140fdea7e: mov r15, r9
    r15 = v5239;

    // 0x140fdea9f: mov r9, qword ptr [rbp - 0x28]
    r9 = v2912;

    // 0x140fdeab0: imul rbx, rcx
    rbx = v5102;

    // 0x140fdeac7: mov r9, rdi
    r9 = v5112;

    // 0x140fdeaca: xor r9, rsi
    r9 = v5339;

    // 0x140fdead1: mov rcx, r9
    rcx = v5350;

    // 0x140fdead8: mov r15, r9
    r15 = v5350;

    // 0x140fdeb0e: xor rdi, r9
    rdi = v5425;

    // 0x140fdeb15: mov rcx, rdi
    rcx = v5434;

    // 0x140fdeb1c: mov rax, rdi
    rax = v5434;

    // 0x140fdeb3a: mov rcx, qword ptr [rbp - 8]
    rcx = v4538;

    // 0x140fdeb4b: sub rax, r8
    rax = t79;

    // 0x140fdeb4e: sub rax, rbx
    rax = t80;

    // 0x140fdeb5b: add rdx, rax
    rdx = t81;

    // 0x140fdeb61: add r10, r8
    r10 = t82;

    // 0x140fdeb64: add r10, rbx
    r10 = t83;

    // 0x140fdeb71: add rax, r10
    rax = t84;

    // 0x140fdeb78: add rax, rdx
    rax = v5572;

    // 0x140fdeb7b: mov r10, rax
    r10 = v5584;

    // 0x140fdeb8c: mov r13, r11
    r13 = v4942;

    // 0x140fdeb92: mov rax, qword ptr [rbp - 0x20]
    rax = v4566;

    // 0x140fdeb96: sub r12, rax
    r12 = t85;

    // 0x140fdeb99: sub r12, rbx
    r12 = t86;

    // 0x140fdeba6: add r15, r12
    r15 = t87;

    // 0x140fdeba9: or r14, qword ptr [rbp - 0x30]
    r14 = t88;

    // 0x140fdebb7: mov r11, qword ptr [rbp - 0x18]
    r11 = v4699;

    // 0x140fdebc9: add rdx, rdi
    rdx = v5659;

    // 0x140fdebcc: imul rdx, r14
    rdx = t89;

    // 0x140fdebd0: sub rdi, rdx
    rdi = t90;

    // 0x140fdebdd: add r8, rdi
    r8 = t91;

    // 0x140fdebe0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5306;

    // 0x140fdebe4: imul r8, rcx
    r8 = v5683;

    // 0x140fdebe8: sub rdi, r8
    rdi = t92;

    // 0x140fdebf5: add r9, rdi
    r9 = t93;

    // 0x140fdebfc: or rsi, rcx
    rsi = v5691;

    // 0x140fdebff: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3182;

    // 0x140fdec03: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4592;

    // 0x140fdec07: sub rdi, rcx
    rdi = t94;

    // 0x140fdec0a: imul rdi, r14
    rdi = t95;

    // 0x140fdec12: mov rdi, r14
    rdi = v5644;

    // 0x140fdec15: or rdi, r11
    rdi = v5753;

    // 0x140fdec18: imul r15, rdi
    r15 = t96;

    // 0x140fdec2c: sub r11, r15
    r11 = t97;

    // 0x140fdec39: add r14, r11
    r14 = t98;

    // 0x140fdec3f: add rbx, r15
    rbx = t99;

    // 0x140fdec4c: add r11, rbx
    r11 = t100;

    // 0x140fdec4f: imul r14, rsi
    r14 = v5793;

    // 0x140fdec53: add r11, r14
    r11 = t101;

    // 0x140fdec56: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140fdec70: mov rax, qword ptr [rbp - 0x40]
    rax = v4553;

    // 0x140fdec74: sub rax, r11
    rax = t102;

    // 0x140fdec81: add rbx, rax
    rbx = t103;

    // 0x140fdec84: imul rbx, rdi
    rbx = t104;

    // 0x140fdec98: sub r14, rbx
    r14 = t105;

    // 0x140fdeca5: add r15, r14
    r15 = t106;

    // 0x140fdeca8: add rbx, r11
    rbx = t107;

    // 0x140fdecb5: add r11, rbx
    r11 = t108;

    // 0x140fdecb8: imul r15, rsi
    r15 = v5923;

    // 0x140fdecbc: add r11, r15
    r11 = t109;

    // 0x140fdecd1: mov r14, qword ptr [rbp - 0x78]
    r14 = v2805;

    // 0x140fdecd5: sub r11, r14
    r11 = t110;

    // 0x140fdece2: add rbx, r11
    rbx = t111;

    // 0x140fdece5: imul rbx, rsi
    rbx = v5993;

    // 0x140fdece9: add rbx, r14
    rbx = t112;

    // 0x140fdecf1: mov r11, qword ptr [rbp - 0x60]
    r11 = v2925;

    // 0x140fdecf5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3817;

    // 0x140fdecf9: sub r11, rbx
    r11 = t113;

    // 0x140fdecfc: imul r11, rdi
    r11 = t114;

    // 0x140fded00: add rbx, r11
    rbx = t115;

    // 0x140fded03: mov rax, qword ptr [rbp - 0x38]
    rax = v4449;

    // 0x140fded07: sub rax, r11
    rax = t116;

    // 0x140fded0a: imul rax, rsi
    rax = v6050;

    // 0x140fded0e: add rax, rbx
    rax = t117;

    // 0x140fded26: sub r10, rcx
    r10 = t118;

    // 0x140fded29: mov rax, qword ptr [rbp - 0x10]
    rax = v5738;

    // 0x140fded2d: sub r10, rax
    r10 = t119;

    // 0x140fded3a: add rbx, r10
    rbx = t120;

    // 0x140fded3d: imul rbx, rsi
    rbx = v6110;

    // 0x140fded41: add rbx, rax
    rbx = t121;

    // 0x140fded44: add rbx, rcx
    rbx = t122;

    // 0x140fded5c: mov rax, qword ptr [rbp - 0x48]
    rax = v4579;

    // 0x140fded60: sub rax, r10
    rax = t123;

    // 0x140fded6d: add r11, rax
    r11 = t124;

    // 0x140fded70: imul r11, rdi
    r11 = t125;

    // 0x140fded84: sub rdi, r11
    rdi = t126;

    // 0x140fded91: add rbx, rdi
    rbx = t127;

    // 0x140fded94: imul rbx, rsi
    rbx = v6209;

    // 0x140fded98: add r11, r10
    r11 = t128;

    // 0x140fdeda5: add rsi, r11
    rsi = t129;

    // 0x140fdeda8: add rsi, rbx
    rsi = t130;

    // 0x140fdedb3: mov rax, qword ptr [rbp - 0x28]
    rax = v5493;

    // 0x140fdedce: add rcx, qword ptr [rbp - 0x20]
    rcx = v4566;

    // 0x140fdedd2: add rcx, rdx
    rcx = t131;

    // 0x140fdedd5: add rcx, r8
    rcx = t132;

    // 0x140fdedd8: add rcx, r9
    rcx = v6293;

    // 0x140fdede5: add rdx, rcx
    rdx = t133;

    // 0x140fdede8: add rdx, qword ptr [rbp - 8]
    rdx = t134;

    // 0x140fdedf3: pop rbp
    rbp = v2057;

    // 0x140491768: mov rsp, r12
    rsp = v5839;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5831;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5953;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6005;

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
    rax = v6062;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6130;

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
    rdx = v6239;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140491778: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee77 = t142;
    *(uint8_t*)0x7fff001fee76 = t143;
    *(uint8_t*)0x7fff001fee75 = t144;
    *(uint8_t*)0x7fff001fee74 = t145;
    *(uint8_t*)0x7fff001fee73 = t146;
    *(uint8_t*)0x7fff001fee72 = t147;
    *(uint8_t*)0x7fff001fee71 = t148;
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
    *(uint8_t*)0x7fff001fee97 = t149;
    *(uint8_t*)0x7fff001fee96 = t150;
    *(uint8_t*)0x7fff001fee95 = t151;
    *(uint8_t*)0x7fff001fee94 = t152;
    *(uint8_t*)0x7fff001fee93 = t153;
    *(uint8_t*)0x7fff001fee92 = t154;
    *(uint8_t*)0x7fff001fee91 = t155;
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
    *(uint8_t*)0x7fff001feecf = t156;
    *(uint8_t*)0x7fff001feece = t157;
    *(uint8_t*)0x7fff001feecd = t158;
    *(uint8_t*)0x7fff001feecc = t159;
    *(uint8_t*)0x7fff001feecb = t160;
    *(uint8_t*)0x7fff001feeca = t161;
    *(uint8_t*)0x7fff001feec9 = t162;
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
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001fef2f = t170;
    *(uint8_t*)0x7fff001fef2e = t171;
    *(uint8_t*)0x7fff001fef2d = t172;
    *(uint8_t*)0x7fff001fef2c = t173;
    *(uint8_t*)0x7fff001fef2b = t174;
    *(uint8_t*)0x7fff001fef2a = t175;
    *(uint8_t*)0x7fff001fef29 = t176;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t177;
    *(uint8_t*)0x7fff001fef3e = t178;
    *(uint8_t*)0x7fff001fef3d = t179;
    *(uint8_t*)0x7fff001fef3c = t180;
    *(uint8_t*)0x7fff001fef3b = t181;
    *(uint8_t*)0x7fff001fef3a = t182;
    *(uint8_t*)0x7fff001fef39 = t183;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t184;
    *(uint8_t*)0x7fff001fef46 = t185;
    *(uint8_t*)0x7fff001fef45 = t186;
    *(uint8_t*)0x7fff001fef44 = t187;
    *(uint8_t*)0x7fff001fef43 = t188;
    *(uint8_t*)0x7fff001fef42 = t189;
    *(uint8_t*)0x7fff001fef41 = t190;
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
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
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
    *(uint8_t*)0x7fff001fef97 = t198;
    *(uint8_t*)0x7fff001fef96 = t199;
    *(uint8_t*)0x7fff001fef95 = t200;
    *(uint8_t*)0x7fff001fef94 = t201;
    *(uint8_t*)0x7fff001fef93 = t202;
    *(uint8_t*)0x7fff001fef92 = t203;
    *(uint8_t*)0x7fff001fef91 = t204;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t205;
    *(uint8_t*)0x7fff001fef9e = t206;
    *(uint8_t*)0x7fff001fef9d = t207;
    *(uint8_t*)0x7fff001fef9c = t208;
    *(uint8_t*)0x7fff001fef9b = t209;
    *(uint8_t*)0x7fff001fef9a = t210;
    *(uint8_t*)0x7fff001fef99 = t211;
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
    *(uint8_t*)0x7fff001fefb7 = t212;
    *(uint8_t*)0x7fff001fefb6 = t213;
    *(uint8_t*)0x7fff001fefb5 = t214;
    *(uint8_t*)0x7fff001fefb4 = t215;
    *(uint8_t*)0x7fff001fefb3 = t216;
    *(uint8_t*)0x7fff001fefb2 = t217;
    *(uint8_t*)0x7fff001fefb1 = t218;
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

    // 0x14043d161: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016a254: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016a262: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14016a277: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xfb;
    *(uint8_t*)0x7fff001fefe6 = 0xa4;
    *(uint8_t*)0x7fff001fefe5 = 0x95;
    *(uint8_t*)0x7fff001fefe4 = 0x53;
    *(uint8_t*)0x7fff001fefe3 = 0x13;
    *(uint8_t*)0x7fff001fefe2 = 0x83;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fde36c: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fde39d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd20bb50cfa6d16ea;

    // 0x140fde3a0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xfb;
    *(uint8_t*)0x7fff001fedb6 = 0xa4;
    *(uint8_t*)0x7fff001fedb5 = 0x95;
    *(uint8_t*)0x7fff001fedb4 = 0x53;
    *(uint8_t*)0x7fff001fedb3 = 0x13;
    *(uint8_t*)0x7fff001fedb2 = 0x83;
    *(uint8_t*)0x7fff001fedb1 = 0x66;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x140fde3aa: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x140fde3e1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6b84338b7c445ea2;

    // 0x140fde3e8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2912;

    // 0x140fde421: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x140fde42a: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t219;
    *(uint8_t*)0x7fff001fedbe = t220;
    *(uint8_t*)0x7fff001fedbd = t221;
    *(uint8_t*)0x7fff001fedbc = t222;
    *(uint8_t*)0x7fff001fedbb = t223;
    *(uint8_t*)0x7fff001fedba = t224;
    *(uint8_t*)0x7fff001fedb9 = t225;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140fde434: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2925;

    // 0x140fde444: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3036;

    // 0x140fde44c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t226;
    *(uint8_t*)0x7fff001fede6 = t227;
    *(uint8_t*)0x7fff001fede5 = t228;
    *(uint8_t*)0x7fff001fede4 = t229;
    *(uint8_t*)0x7fff001fede3 = t230;
    *(uint8_t*)0x7fff001fede2 = t231;
    *(uint8_t*)0x7fff001fede1 = t232;
    *(uint64_t*)0x7fff001fede0 = v3016;

    // 0x140fde453: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3058;

    // 0x140fde45e: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3093;

    // 0x140fde470: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3127;

    // 0x140fde49e: lea r9d, [rcx + r8]
    *(bytes<0>*)<sym> = t233;

    // 0x140fde4a2: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140fde4b9: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3227;

    // 0x140fde4d6: mov r15d, r8d
    *(bytes<0>*)<sym> = t233;

    // 0x140fde4d9: and r15d, r14d
    *(bytes<0>*)<sym> = t234;

    // 0x140fde4dc: and r12d, r14d
    *(bytes<0>*)<sym> = t235;

    // 0x140fde4df: and r9d, r14d
    *(bytes<0>*)<sym> = t235;

    // 0x140fde4e5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t236;
    *(uint8_t*)0x7fff001fedc6 = t237;
    *(uint8_t*)0x7fff001fedc5 = t238;
    *(uint8_t*)0x7fff001fedc4 = t239;
    *(uint8_t*)0x7fff001fedc3 = t240;
    *(uint8_t*)0x7fff001fedc2 = t241;
    *(uint8_t*)0x7fff001fedc1 = t242;
    *(uint64_t*)0x7fff001fedc0 = v3182;

    // 0x140fde4f1: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t243;

    // 0x140fde4f4: and esi, r14d
    *(bytes<0>*)<sym> = t244;

    // 0x140fde4f9: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde502: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde50e: and r12d, r14d
    *(bytes<0>*)<sym> = t245;

    // 0x140fde516: and r14d, eax
    *(bytes<0>*)<sym> = t246;

    // 0x140fde520: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t247;
    *(uint8_t*)0x7fff001fee2e = t248;
    *(uint8_t*)0x7fff001fee2d = t249;
    *(uint8_t*)0x7fff001fee2c = t250;
    *(uint8_t*)0x7fff001fee2b = t251;
    *(uint8_t*)0x7fff001fee2a = t252;
    *(uint8_t*)0x7fff001fee29 = t253;
    *(uint64_t*)0x7fff001fee28 = v3427;

    // 0x140fde528: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t254;
    *(uint8_t*)0x7fff001fee06 = t255;
    *(uint8_t*)0x7fff001fee05 = t256;
    *(uint8_t*)0x7fff001fee04 = t257;
    *(uint8_t*)0x7fff001fee03 = t258;
    *(uint8_t*)0x7fff001fee02 = t259;
    *(uint8_t*)0x7fff001fee01 = t260;
    *(uint64_t*)0x7fff001fee00 = v3445;

    // 0x140fde52e: cmp esi, r12d
    *(bytes<0>*)<sym> = t261;

    // 0x140fde538: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde543: or ebx, eax
    *(bytes<0>*)<sym> = t262;

    // 0x140fde57e: cmp qword ptr [rbp - 0x10], r8
    *(bytes<0>*)<sym> = v3058;

    // 0x140fde590: cmp r11, r8
    *(bytes<0>*)<sym> = v3245;

    // 0x140fde5b1: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde5be: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde5d0: add r10d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t263;

    // 0x140fde5d7: add r10d, ebx
    *(bytes<0>*)<sym> = t264;

    // 0x140fde678: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde6b8: cmp r9, r11
    *(bytes<0>*)<sym> = v3874;

    // 0x140fde6bf: cmp rcx, r11
    *(bytes<0>*)<sym> = v3905;

    // 0x140fde6de: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fde7d8: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t265;
    *(uint8_t*)0x7fff001fede6 = t266;
    *(uint8_t*)0x7fff001fede5 = t267;
    *(uint8_t*)0x7fff001fede4 = t268;
    *(uint8_t*)0x7fff001fede3 = t269;
    *(uint8_t*)0x7fff001fede2 = t270;
    *(uint8_t*)0x7fff001fede1 = t271;
    *(uint64_t*)0x7fff001fede0 = v3817;

    // 0x140fde7e2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t272;
    *(uint8_t*)0x7fff001fedfe = t273;
    *(uint8_t*)0x7fff001fedfd = t274;
    *(uint8_t*)0x7fff001fedfc = t275;
    *(uint8_t*)0x7fff001fedfb = t276;
    *(uint8_t*)0x7fff001fedfa = t277;
    *(uint8_t*)0x7fff001fedf9 = t278;
    *(uint64_t*)0x7fff001fedf8 = v4449;

    // 0x140fde823: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4538;

    // 0x140fde82f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t279;
    *(uint8_t*)0x7fff001fedf6 = t280;
    *(uint8_t*)0x7fff001fedf5 = t281;
    *(uint8_t*)0x7fff001fedf4 = t282;
    *(uint8_t*)0x7fff001fedf3 = t283;
    *(uint8_t*)0x7fff001fedf2 = t284;
    *(uint8_t*)0x7fff001fedf1 = t285;
    *(uint64_t*)0x7fff001fedf0 = v4553;

    // 0x140fde83a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v4566;

    // 0x140fde845: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t286;
    *(uint8_t*)0x7fff001fedee = t287;
    *(uint8_t*)0x7fff001feded = t288;
    *(uint8_t*)0x7fff001fedec = t289;
    *(uint8_t*)0x7fff001fedeb = t290;
    *(uint8_t*)0x7fff001fedea = t291;
    *(uint8_t*)0x7fff001fede9 = t292;
    *(uint64_t*)0x7fff001fede8 = v4579;

    // 0x140fde850: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4592;

    // 0x140fde862: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x7fff001ff00f = t293;
    *(uint8_t*)0x7fff001ff00e = t294;
    *(uint8_t*)0x7fff001ff00d = t295;
    *(uint8_t*)0x7fff001ff00c = t296;
    *(uint8_t*)0x7fff001ff00b = t297;
    *(uint8_t*)0x7fff001ff00a = t298;
    *(uint8_t*)0x7fff001ff009 = t299;
    *(uint64_t*)0x7fff001ff008 = v4472;

    // 0x140fde87c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7d387d1cd9a95702;

    // 0x140fde8b0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4699;

    // 0x140fde983: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4948;

    // 0x140fde9c7: and r14d, edx
    *(bytes<0>*)<sym> = t300;

    // 0x140fdeaac: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5306;

    // 0x140fdeaf8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd521b20c919ee5f1;

    // 0x140fdeb44: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xfc;
    *(uint8_t*)0x7fff001fee0e = 0x71;
    *(uint8_t*)0x7fff001fee0d = 0xf6;
    *(uint8_t*)0x7fff001fee0c = 0x8f;
    *(uint8_t*)0x7fff001fee0b = 0x27;
    *(uint8_t*)0x7fff001fee0a = 0x96;
    *(uint8_t*)0x7fff001fee09 = 0x7;
    *(uint64_t*)0x7fff001fee08 = v5493;

    // 0x140fdeb7e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t301;
    *(uint8_t*)0x7fff001fee2e = t302;
    *(uint8_t*)0x7fff001fee2d = t303;
    *(uint8_t*)0x7fff001fee2c = t304;
    *(uint8_t*)0x7fff001fee2b = t305;
    *(uint8_t*)0x7fff001fee2a = t306;
    *(uint8_t*)0x7fff001fee29 = t307;
    *(uint64_t*)0x7fff001fee28 = v5584;

    // 0x140fdec0e: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
    *(uint64_t*)0x7fff001fee20 = v5738;

    // 0x140fdec5a: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t315;
    *(uint8_t*)0x7fff001fee46 = t316;
    *(uint8_t*)0x7fff001fee45 = t317;
    *(uint8_t*)0x7fff001fee44 = t318;
    *(uint8_t*)0x7fff001fee43 = t319;
    *(uint8_t*)0x7fff001fee42 = t320;
    *(uint8_t*)0x7fff001fee41 = t321;
    *(uint64_t*)0x7fff001fee40 = v5592;

    // 0x140fdec5e: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v5831;

    // 0x140fdecbf: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
    *(uint64_t*)0x7fff001fee70 = v5953;

    // 0x140fdecec: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
    *(uint64_t*)0x7fff001fee90 = v6005;

    // 0x140fded11: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t343;
    *(uint8_t*)0x7fff001fef36 = t344;
    *(uint8_t*)0x7fff001fef35 = t345;
    *(uint8_t*)0x7fff001fef34 = t346;
    *(uint8_t*)0x7fff001fef33 = t347;
    *(uint8_t*)0x7fff001fef32 = t348;
    *(uint8_t*)0x7fff001fef31 = t349;
    *(uint64_t*)0x7fff001fef30 = v6062;

    // 0x140fded47: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t350;
    *(uint8_t*)0x7fff001fef46 = t351;
    *(uint8_t*)0x7fff001fef45 = t352;
    *(uint8_t*)0x7fff001fef44 = t353;
    *(uint8_t*)0x7fff001fef43 = t354;
    *(uint8_t*)0x7fff001fef42 = t355;
    *(uint8_t*)0x7fff001fef41 = t356;
    *(uint64_t*)0x7fff001fef40 = v6130;

    // 0x140fdedab: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v6239;

    // 0x140fdedb7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfc;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0xf6;
    *(uint8_t*)0x7fff001fefdc = 0x8f;
    *(uint8_t*)0x7fff001fefdb = 0x27;
    *(uint8_t*)0x7fff001fefda = 0x96;
    *(uint8_t*)0x7fff001fefd9 = 0x7;
    *(uint64_t*)0x7fff001fefd8 = v6258;

    // 0x14049176b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x140491770;

    // 0x140491778: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x14049177c;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t364;
    *(uint8_t*)0xff5484389099fd7 = t364;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t365;
    *(uint8_t*)0xff5484389099fd7 = t365;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t366;
    *(uint8_t*)0xff5484389099fd7 = t366;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t367;
    *(uint8_t*)0xff5484389099fd7 = t367;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t368;
    *(uint8_t*)0xff5484389099fd7 = t368;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t369;
    *(uint8_t*)0xff5484389099fd7 = t369;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t370;
    *(uint8_t*)0xff5484389099fd7 = t370;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t371;
    *(uint8_t*)0xff5484389099fd7 = t371;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t372;
    *(uint8_t*)0xff5484389099fd7 = t372;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t373;
    *(uint8_t*)0xff5484389099fd7 = t373;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t374;
    *(uint8_t*)0xff5484389099fd7 = t374;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t375;
    *(uint8_t*)0xff5484389099fd7 = t375;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t376;
    *(uint8_t*)0xff5484389099fd7 = t376;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t377;
    *(uint8_t*)0xff5484389099fd7 = t377;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t378;
    *(uint8_t*)0xff5484389099fd7 = t378;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t379;
    *(uint8_t*)0xff5484389099fd7 = t379;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t380;
    *(uint8_t*)0xff5484389099fd7 = t380;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t381;
    *(uint8_t*)0xff5484389099fd7 = t381;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t382;
    *(uint8_t*)0xff5484389099fd7 = t382;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t383;
    *(uint8_t*)0xff5484389099fd7 = t383;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t384;
    *(uint8_t*)0xff5484389099fd7 = t384;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t385;
    *(uint8_t*)0xff5484389099fd7 = t385;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t386;
    *(uint8_t*)0xff5484389099fd7 = t386;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t387;
    *(uint8_t*)0xff5484389099fd7 = t387;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t388;
    *(uint8_t*)0xff5484389099fd7 = t388;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t389;
    *(uint8_t*)0xff5484389099fd7 = t389;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t390;
    *(uint8_t*)0xff5484389099fd7 = t390;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t391;
    *(uint8_t*)0xff5484389099fd7 = t391;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t392;
    *(uint8_t*)0xff5484389099fd7 = t392;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t393;
    *(uint8_t*)0xff5484389099fd7 = t393;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t394;
    *(uint8_t*)0xff5484389099fd7 = t394;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t395;
    *(uint8_t*)0xff5484389099fd7 = t395;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t396;
    *(uint8_t*)0xff5484389099fd7 = t396;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t397;
    *(uint8_t*)0xff5484389099fd7 = t397;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t398;
    *(uint8_t*)0xff5484389099fd7 = t398;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t399;
    *(uint8_t*)0xff5484389099fd7 = t399;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t400;
    *(uint8_t*)0xff5484389099fd7 = t400;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t401;
    *(uint8_t*)0xff5484389099fd7 = t401;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t402;
    *(uint8_t*)0xff5484389099fd7 = t402;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t403;
    *(uint8_t*)0xff5484389099fd7 = t403;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t404;
    *(uint8_t*)0xff5484389099fd7 = t404;

    // 0xff548438909a029: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t405;
    *(uint8_t*)0xff5484389099fd7 = t405;

    // 0xff548438909a02b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t406;
    *(uint8_t*)0xff5484389099fd7 = t406;
```
