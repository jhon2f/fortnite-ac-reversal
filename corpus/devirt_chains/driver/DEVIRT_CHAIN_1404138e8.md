# Devirtualized pseudocode — chain driver_1404138e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404138e8` |
| seed | `0x5f9e3bbc5132be1b` |
| insns_emulated | `3503` |
| expected_insns | `833` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1460` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 797 |
| raw mem_writes | 6242 |
| stmts after lifting | 1907 |
| constant-only writes before fold | 1107 |
| constant-only writes after fold  | 1107 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 603 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1462
```

## CSE common sub-expressions

```
    t1 = (v3315 & v3313)
    t2 = (v3335 >> 0x1e)
    t3 = (v3337 & v3313)
    t4 = (v3270 >> 0x3c)
    t5 = (v3570 & v3550)
    t6 = (v3579 >> 0x28)
    t7 = (v3466 >> 0x27)
    t8 = zext<?>(v3739)
    t9 = (v3498 & v3756)
   t10 = (v3773 << 0x28)
   t11 = (v3781 | v3758)
   t12 = (v3806 + v3788)
   t13 = (v3824 + v3857)
   t14 = (v4704 ^ v4702)
   t15 = (v4708 * v4702)
   t16 = (v4719 >> 0x3c)
   t17 = (v4728 >> 0x20)
   t18 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t19 = (v4737 ^ v4715)
   t20 = (v4752 * v4702)
   t21 = (v4765 ^ v4763)
   t22 = (v4767 * v4763)
   t23 = (v4778 >> 0x3c)
   t24 = (v4787 >> 0x20)
   t25 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t26 = (v4796 ^ v4774)
   t27 = (v4803 * v4763)
   t28 = (v4759 ^ v4810)
   t29 = (v4821 ^ v4814)
   t30 = (v4832 ^ v4830)
   t31 = (v4834 * v4830)
   t32 = (v4845 >> 0x3c)
   t33 = (v4854 >> 0x20)
   t34 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t35 = (v4863 ^ v4841)
   t36 = (v4870 * v4830)
   t37 = (v4877 ^ v4810)
   t38 = (v4890 ^ v4888)
   t39 = (v4905 * v4888)
   t40 = (v4916 >> 0x3c)
   t41 = (v4925 >> 0x20)
   t42 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t43 = (v4941 ^ v4881)
   t44 = (v4943 | v4823)
   t45 = (v4934 ^ v4912)
   t46 = (v4957 * v4888)
   t47 = (v4964 ^ v4810)
   t48 = (v4975 ^ v4968)
   t49 = (v4977 | v4950)
   t50 = concat(0x0, ((v5036 == 1) ? 0x1 : 0x0))
   t51 = (v5044 ^ v5042)
   t52 = (v5046 * v5042)
   t53 = (v5057 >> 0x3c)
   t54 = (v5066 >> 0x20)
   t55 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t56 = zext<?>(v5082)
   t57 = (v5075 ^ v5053)
   t58 = (v5101 * v5042)
   t59 = (v5108 ^ v4810)
   t60 = (v5112 - v4744)
   t61 = (v5119 - v5022)
   t62 = (v5148 + v5127)
   t63 = (v5158 * v5083)
   t64 = (v5135 + v5419)
   t65 = (v5657 + v4744)
   t66 = (v5667 - v5659)
   t67 = concat(extract<63:8>(v5419), 0x1)
   t68 = (v5941 - v5419)
   t69 = (v5965 + v5957)
   t70 = (v5659 + v5732)
   t71 = (v5991 + v5983)
   t72 = zext<?>(v6026)
   t73 = zext<?>(v6029)
   t74 = zext<?>(v6037)
   t75 = (v6024 + v6046)
   t76 = (v6048 - v6038)
   t77 = (v6050 & v6060)
   t78 = (v6069 >> 0x22)
   t79 = (v6024 >> 0x21)
   t80 = zext<?>(v6085)
   t81 = zext<?>(v6101)
   t82 = (v6052 & v6060)
   t83 = zext<?>(v6125)
   t84 = zext<?>(v6134)
   t85 = (v6135 << 0x22)
   t86 = (v6143 | v6110)
   t87 = (v6271 * v6279)
   t88 = (v6261 - v6281)
   t89 = (v6304 + v6296)
   t90 = (v6360 + v3788)
   t91 = (v6356 + v6383)
   t92 = -(v6418)
   t93 = (v6476 + v6468)
   t94 = (v6486 * v5758)
   t95 = (v6426 * v6329)
   t96 = (v6434 - v6498)
   t97 = (v6514 * v5771)
   t98 = (v6541 - v6150)
   t99 = (v6555 - v6150)
  t100 = (v6150 + v6551)
  t101 = (v6557 - v6551)
  t102 = (v6573 * v6532)
  t103 = (v6581 + v6565)
  t104 = (v6532 | v6376)
  t105 = (v6628 * v6619)
  t106 = (v6632 + v3890)
  t107 = (v6655 * v6619)
  t108 = (v6661 + v6657)
  t109 = (v6663 * v6539)
  t110 = (v6383 + v6410)
  t111 = (v6705 + v6498)
  t112 = (v6768 - v6761)
  t113 = (v6778 + v6770)
  t114 = (v6780 * v6619)
  t115 = (v6794 + v6788)
  t116 = (v6892 + v6281)
  t117 = (v6924 + v6916)
  t118 = (v6926 + v6005)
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
  t203 = extract<63:56>(v3470)
  t204 = extract<55:48>(v3470)
  t205 = extract<47:40>(v3470)
  t206 = extract<39:32>(v3470)
  t207 = extract<31:24>(v3470)
  t208 = extract<23:16>(v3470)
  t209 = extract<15:8>(v3470)
  t210 = extract<63:56>(v3581)
  t211 = extract<55:48>(v3581)
  t212 = extract<47:40>(v3581)
  t213 = extract<39:32>(v3581)
  t214 = extract<31:24>(v3581)
  t215 = extract<23:16>(v3581)
  t216 = extract<15:8>(v3581)
  t217 = (extract<31:0>(v3581) + zext<?>(v3733))
  t218 = extract<63:56>(v3788)
  t219 = extract<55:48>(v3788)
  t220 = extract<47:40>(v3788)
  t221 = extract<39:32>(v3788)
  t222 = extract<31:24>(v3788)
  t223 = extract<23:16>(v3788)
  t224 = extract<15:8>(v3788)
  t225 = extract<63:56>(v3861)
  t226 = extract<55:48>(v3861)
  t227 = extract<47:40>(v3861)
  t228 = extract<39:32>(v3861)
  t229 = extract<31:24>(v3861)
  t230 = extract<23:16>(v3861)
  t231 = extract<15:8>(v3861)
  t232 = extract<63:56>(v4706)
  t233 = extract<55:48>(v4706)
  t234 = extract<47:40>(v4706)
  t235 = extract<39:32>(v4706)
  t236 = extract<31:24>(v4706)
  t237 = extract<23:16>(v4706)
  t238 = extract<15:8>(v4706)
  t239 = (extract<31:0>(v5040) & 0x1)
  t240 = extract<63:56>(v5083)
  t241 = extract<55:48>(v5083)
  t242 = extract<47:40>(v5083)
  t243 = extract<39:32>(v5083)
  t244 = extract<31:24>(v5082)
  t245 = extract<23:16>(v5082)
  t246 = extract<15:8>(v5082)
  t247 = extract<63:56>(v5419)
  t248 = extract<55:48>(v5419)
  t249 = extract<47:40>(v5419)
  t250 = extract<39:32>(v5419)
  t251 = extract<31:24>(v5419)
  t252 = extract<23:16>(v5419)
  t253 = extract<15:8>(v5419)
  t254 = extract<63:56>(v5745)
  t255 = extract<55:48>(v5745)
  t256 = extract<47:40>(v5745)
  t257 = extract<39:32>(v5745)
  t258 = extract<31:24>(v5745)
  t259 = extract<23:16>(v5745)
  t260 = extract<15:8>(v5745)
  t261 = extract<63:56>(v5758)
  t262 = extract<55:48>(v5758)
  t263 = extract<47:40>(v5758)
  t264 = extract<39:32>(v5758)
  t265 = extract<31:24>(v5758)
  t266 = extract<23:16>(v5758)
  t267 = extract<15:8>(v5758)
  t268 = extract<63:56>(v5771)
  t269 = extract<55:48>(v5771)
  t270 = extract<47:40>(v5771)
  t271 = extract<39:32>(v5771)
  t272 = extract<31:24>(v5771)
  t273 = extract<23:16>(v5771)
  t274 = extract<15:8>(v5771)
  t275 = extract<63:56>(v5784)
  t276 = extract<55:48>(v5784)
  t277 = extract<47:40>(v5784)
  t278 = extract<39:32>(v5784)
  t279 = extract<31:24>(v5784)
  t280 = extract<23:16>(v5784)
  t281 = extract<15:8>(v5784)
  t282 = extract<63:56>(v5801)
  t283 = extract<55:48>(v5801)
  t284 = extract<47:40>(v5801)
  t285 = extract<39:32>(v5801)
  t286 = extract<31:24>(v5801)
  t287 = extract<23:16>(v5801)
  t288 = extract<15:8>(v5801)
  t289 = extract<63:56>(v6005)
  t290 = extract<55:48>(v6005)
  t291 = extract<47:40>(v6005)
  t292 = extract<39:32>(v6005)
  t293 = extract<31:24>(v6005)
  t294 = extract<23:16>(v6005)
  t295 = extract<15:8>(v6005)
  t296 = extract<31:0>(v6024)
  t297 = (v6026 & 0x4e388f17)
  t298 = (v6029 + v6029)
  t299 = (extract<31:0>(v6078) & 0x1317c3d9)
  t300 = (v6062 - v6046)
  t301 = (extract<31:0>(v6071) + zext<?>(v6095))
  t302 = (v6062 - v6110)
  t303 = (v6101 - (v6085 + zext<?>(v6119)))
  t304 = (v6125 + 0x98be1ec)
  t305 = extract<63:56>(v6281)
  t306 = extract<55:48>(v6281)
  t307 = extract<47:40>(v6281)
  t308 = extract<39:32>(v6281)
  t309 = extract<31:24>(v6281)
  t310 = extract<23:16>(v6281)
  t311 = extract<15:8>(v6281)
  t312 = extract<63:56>(v6595)
  t313 = extract<55:48>(v6595)
  t314 = extract<47:40>(v6595)
  t315 = extract<39:32>(v6595)
  t316 = extract<31:24>(v6595)
  t317 = extract<23:16>(v6595)
  t318 = extract<15:8>(v6595)
  t319 = extract<63:56>(v6585)
  t320 = extract<55:48>(v6585)
  t321 = extract<47:40>(v6585)
  t322 = extract<39:32>(v6585)
  t323 = extract<31:24>(v6585)
  t324 = extract<23:16>(v6585)
  t325 = extract<15:8>(v6585)
  t326 = extract<63:56>(v6636)
  t327 = extract<55:48>(v6636)
  t328 = extract<47:40>(v6636)
  t329 = extract<39:32>(v6636)
  t330 = extract<31:24>(v6636)
  t331 = extract<23:16>(v6636)
  t332 = extract<15:8>(v6636)
  t333 = extract<63:56>(v6671)
  t334 = extract<55:48>(v6671)
  t335 = extract<47:40>(v6671)
  t336 = extract<39:32>(v6671)
  t337 = extract<31:24>(v6671)
  t338 = extract<23:16>(v6671)
  t339 = extract<15:8>(v6671)
  t340 = extract<63:56>(v6686)
  t341 = extract<55:48>(v6686)
  t342 = extract<47:40>(v6686)
  t343 = extract<39:32>(v6686)
  t344 = extract<31:24>(v6686)
  t345 = extract<23:16>(v6686)
  t346 = extract<15:8>(v6686)
  t347 = extract<63:56>(v6721)
  t348 = extract<55:48>(v6721)
  t349 = extract<47:40>(v6721)
  t350 = extract<39:32>(v6721)
  t351 = extract<31:24>(v6721)
  t352 = extract<23:16>(v6721)
  t353 = extract<15:8>(v6721)
  t354 = extract<63:56>(v6740)
  t355 = extract<55:48>(v6740)
  t356 = extract<47:40>(v6740)
  t357 = extract<39:32>(v6740)
  t358 = extract<31:24>(v6740)
  t359 = extract<23:16>(v6740)
  t360 = extract<15:8>(v6740)
  t361 = extract<63:56>(v6802)
  t362 = extract<55:48>(v6802)
  t363 = extract<47:40>(v6802)
  t364 = extract<39:32>(v6802)
  t365 = extract<31:24>(v6802)
  t366 = extract<23:16>(v6802)
  t367 = extract<15:8>(v6802)
  t368 = extract<7:0>(v7002)
  t369 = (0x2 * extract<7:0>(v7002))
  t370 = (0x3 * extract<7:0>(v7002))
  t371 = (0x4 * extract<7:0>(v7002))
  t372 = (0x5 * extract<7:0>(v7002))
  t373 = (0x6 * extract<7:0>(v7002))
  t374 = (0x7 * extract<7:0>(v7002))
  t375 = (0x8 * extract<7:0>(v7002))
  t376 = (0x9 * extract<7:0>(v7002))
  t377 = (0xa * extract<7:0>(v7002))
  t378 = (0xb * extract<7:0>(v7002))
  t379 = (0xc * extract<7:0>(v7002))
  t380 = (0xd * extract<7:0>(v7002))
  t381 = (0xe * extract<7:0>(v7002))
  t382 = (0xf * extract<7:0>(v7002))
  t383 = (0x10 * extract<7:0>(v7002))
  t384 = (0x11 * extract<7:0>(v7002))
  t385 = (0x12 * extract<7:0>(v7002))
  t386 = (0x13 * extract<7:0>(v7002))
  t387 = (0x14 * extract<7:0>(v7002))
  t388 = (0x15 * extract<7:0>(v7002))
  t389 = (0x16 * extract<7:0>(v7002))
  t390 = (0x17 * extract<7:0>(v7002))
  t391 = (0x18 * extract<7:0>(v7002))
  t392 = (0x19 * extract<7:0>(v7002))
  t393 = (0x1a * extract<7:0>(v7002))
  t394 = (0x1b * extract<7:0>(v7002))
  t395 = (0x1c * extract<7:0>(v7002))
  t396 = (0x1d * extract<7:0>(v7002))
  t397 = (0x1e * extract<7:0>(v7002))
  t398 = (0x1f * extract<7:0>(v7002))
  t399 = (0x20 * extract<7:0>(v7002))
  t400 = (0x21 * extract<7:0>(v7002))
  t401 = (0x22 * extract<7:0>(v7002))
  t402 = (0x23 * extract<7:0>(v7002))
  t403 = (0x24 * extract<7:0>(v7002))
  t404 = (0x25 * extract<7:0>(v7002))
  t405 = (0x26 * extract<7:0>(v7002))
  t406 = (0x27 * extract<7:0>(v7002))
  t407 = (0x28 * extract<7:0>(v7002))
  t408 = (0x29 * extract<7:0>(v7002))
  t409 = (0x2a * extract<7:0>(v7002))
  t410 = (0x2b * extract<7:0>(v7002))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fde87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd030b: mov rbp, rsp
    rbp = v2770;

    // 0x141cd0315: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141cd031d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141cd032c: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141cd0334: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141cd037e: imul r10, r8
    r10 = v2869;

    // 0x141cd03ba: imul rcx, r8
    rcx = v2938;

    // 0x141cd03ce: mov r8, rsi
    r8 = v2809;

    // 0x141cd0404: add r10, rdx
    r10 = v3041;

    // 0x141cd042c: mov rsi, r9
    rsi = v2807;

    // 0x141cd043d: mov rax, rsi
    rax = v3107;

    // 0x141cd0443: mov rdi, rax
    rdi = v3118;

    // 0x141cd0458: mov rax, rcx
    rax = v3098;

    // 0x141cd045e: add rax, rdi
    rax = v3123;

    // 0x141cd0477: add r8, r8
    r8 = v3164;

    // 0x141cd047a: lea rcx, [rax + rsi]
    rcx = v3171;

    // 0x141cd047e: mov rdi, rcx
    rdi = v3181;

    // 0x141cd0481: sub rcx, r8
    rcx = v3181;

    // 0x141cd0484: mov r8, rax
    r8 = v3146;

    // 0x141cd04b3: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x141cd04d6: mov r10, r14
    r10 = v3270;

    // 0x141cd04d9: and r10, rax
    r10 = t1;

    // 0x141cd04dc: mov rsi, r9
    rsi = v2807;

    // 0x141cd04df: mov rdx, r9
    rdx = v2807;

    // 0x141cd04e5: mov r13, r14
    r13 = v3270;

    // 0x141cd04e8: shr r13, 0x1e
    r13 = t2;

    // 0x141cd04ec: and r13, rax
    r13 = t3;

    // 0x141cd04ef: mov r15, r9
    r15 = v2807;

    // 0x141cd0505: mov rcx, r10
    rcx = v3317;

    // 0x141cd050c: mov rbx, r13
    rbx = v3344;

    // 0x141cd0513: mov r9, rbx
    r9 = v3397;

    // 0x141cd051a: add r9, r10
    r9 = v3391;

    // 0x141cd0521: mov rax, rcx
    rax = v3418;

    // 0x141cd0528: add rax, r9
    rax = v3410;

    // 0x141cd053f: mov r12, qword ptr [r12 + 0x100]
    r12 = v2055;

    // 0x141cd0547: mov r8, rax
    r8 = v3431;

    // 0x141cd054a: lea r11, [rax + r12]
    r11 = v3466;

    // 0x141cd0551: add rax, rax
    rax = v3472;

    // 0x141cd0558: sub r11, rax
    r11 = v3470;

    // 0x141cd055f: shr r14, 0x3c
    r14 = t4;

    // 0x141cd0579: mov rax, qword ptr [rbp - 0x88]
    rax = v3295;

    // 0x141cd0584: imul r15, qword ptr [rbp - 8]
    r15 = v3544;

    // 0x141cd059a: mov r8, qword ptr [rbp - 0x10]
    r8 = v3470;

    // 0x141cd059e: and r8, rax
    r8 = t5;

    // 0x141cd05a1: mov rax, r12
    rax = v3466;

    // 0x141cd05a4: shr rax, 0x28
    rax = t6;

    // 0x141cd05ac: mov r14, rdi
    r14 = v3448;

    // 0x141cd05dd: shr r12, 0x27
    r12 = t7;

    // 0x141cd05eb: adc r14d, dword ptr [rbp - 0x10]
    r14 = t8;

    // 0x141cd05ef: add r14d, ecx
    r14 = t8;

    // 0x141cd05fc: and r11, rcx
    r11 = t9;

    // 0x141cd0602: sbb r14d, edi
    r14 = t8;

    // 0x141cd0605: shl r14, 0x28
    r14 = t10;

    // 0x141cd0609: or r14, r11
    r14 = t11;

    // 0x141cd0624: mov r15, qword ptr [rbp - 0x70]
    r15 = v2673;

    // 0x141cd0630: add rdx, r14
    rdx = t12;

    // 0x141cd0633: mov r14, qword ptr [rbp - 0x30]
    r14 = v2898;

    // 0x141cd0637: imul rdx, r14
    rdx = v3847;

    // 0x141cd063b: add rcx, rdx
    rcx = t13;

    // 0x141cd065a: mov rsi, rcx
    rsi = v3882;

    // 0x141cd065d: mov r10, rcx
    r10 = v3882;

    // 0x141cd0667: mov rcx, rsi
    rcx = v3899;

    // 0x141cd066e: mov rdx, rsi
    rdx = v3899;

    // 0x141cd0682: mov r8, r10
    r8 = v3890;

    // 0x141cd068c: mov rcx, r8
    rcx = v3939;

    // 0x141cd0693: mov r9, r8
    r9 = v3939;

    // 0x141cd06b5: mov rdi, r10
    rdi = v3890;

    // 0x141cd06bf: mov rcx, rdi
    rcx = v4001;

    // 0x141cd06c6: mov rax, rdi
    rax = v4001;

    // 0x141cd06e4: mov rdi, r10
    rdi = v3890;

    // 0x141cd06f5: mov rcx, rdi
    rcx = v4070;

    // 0x141cd06fc: mov r8, rdi
    r8 = v4070;

    // 0x141cd0751: mov r8, r10
    r8 = v3890;

    // 0x141cd075b: mov rcx, r8
    rcx = v4190;

    // 0x141cd0762: mov r9, r8
    r9 = v4190;

    // 0x141cd078d: mov r11, rcx
    r11 = v4251;

    // 0x141cd079e: mov r13, qword ptr [rbp - 0x78]
    r13 = v2807;

    // 0x141cd07a2: mov r8, r13
    r8 = v4273;

    // 0x141cd07a5: xor r8, rdi
    r8 = v4271;

    // 0x141cd07ac: mov rcx, r8
    rcx = v4284;

    // 0x141cd07b3: mov rsi, r8
    rsi = v4284;

    // 0x141cd07c7: mov r10, r13
    r10 = v4273;

    // 0x141cd07ca: xor r10, r9
    r10 = v4313;

    // 0x141cd07d1: mov rcx, r10
    rcx = v4324;

    // 0x141cd07d8: mov rdx, r10
    rdx = v4324;

    // 0x141cd07df: shr rdx, cl
    rdx = v4339;

    // 0x141cd080a: mov r8, r13
    r8 = v4273;

    // 0x141cd080d: xor r8, rsi
    r8 = v4391;

    // 0x141cd0814: mov rcx, r8
    rcx = v4402;

    // 0x141cd081b: mov r9, r8
    r9 = v4402;

    // 0x141cd0840: mov r10, qword ptr [rbp - 0x80]
    r10 = v2809;

    // 0x141cd0847: mov r11, qword ptr [rbp - 8]
    r11 = v2837;

    // 0x141cd085c: sub r8, rax
    r8 = v4486;

    // 0x141cd085f: imul r8, rsi
    r8 = v4488;

    // 0x141cd0873: mov rdi, r13
    rdi = v4273;

    // 0x141cd0876: xor rdi, rsi
    rdi = v4509;

    // 0x141cd087d: mov rcx, rdi
    rcx = v4520;

    // 0x141cd0884: mov r9, rdi
    r9 = v4520;

    // 0x141cd0895: mov rdi, r11
    rdi = v4466;

    // 0x141cd08ba: mov r11, rsi
    r11 = v4592;

    // 0x141cd08cb: mov rdi, r13
    rdi = v4273;

    // 0x141cd08ce: xor rdi, rsi
    rdi = v4612;

    // 0x141cd08d5: mov rcx, rdi
    rcx = v4623;

    // 0x141cd08dc: mov r9, rdi
    r9 = v4623;

    // 0x141cd08f0: add r8, rax
    r8 = v4496;

    // 0x141cd0907: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x141cd0915: mov rdx, rcx
    rdx = v4700;

    // 0x141cd0918: mov r9, rcx
    r9 = v4700;

    // 0x141cd091b: xor rdx, rax
    rdx = t14;

    // 0x141cd091e: imul rdx, rax
    rdx = t15;

    // 0x141cd0922: mov rcx, rdx
    rcx = v4715;

    // 0x141cd0925: shr rcx, 0x3c
    rcx = t16;

    // 0x141cd0929: mov rsi, rdx
    rsi = v4715;

    // 0x141cd092c: shr rsi, 0x20
    rsi = t17;

    // 0x141cd0930: shr rsi, cl
    rsi = t18;

    // 0x141cd0933: add r12, r8
    r12 = v4670;

    // 0x141cd0936: xor rsi, rdx
    rsi = t19;

    // 0x141cd0939: imul rsi, rax
    rsi = t20;

    // 0x141cd0947: mov rdi, r9
    rdi = v4706;

    // 0x141cd094a: xor rdi, rdx
    rdi = t21;

    // 0x141cd094d: imul rdi, rdx
    rdi = t22;

    // 0x141cd0951: mov rcx, rdi
    rcx = v4774;

    // 0x141cd0954: shr rcx, 0x3c
    rcx = t23;

    // 0x141cd0958: mov rax, rdi
    rax = v4774;

    // 0x141cd095b: shr rax, 0x20
    rax = t24;

    // 0x141cd095f: shr rax, cl
    rax = t25;

    // 0x141cd0962: xor rax, rdi
    rax = t26;

    // 0x141cd0965: imul rax, rdx
    rax = t27;

    // 0x141cd0969: xor rsi, rax
    rsi = t28;

    // 0x141cd0976: xor rdx, rsi
    rdx = t29;

    // 0x141cd0983: mov r8, r9
    r8 = v4706;

    // 0x141cd0986: xor r8, rdi
    r8 = t30;

    // 0x141cd0989: imul r8, rdi
    r8 = t31;

    // 0x141cd098d: mov rcx, r8
    rcx = v4841;

    // 0x141cd0990: shr rcx, 0x3c
    rcx = t32;

    // 0x141cd0994: mov rsi, r8
    rsi = v4841;

    // 0x141cd0997: shr rsi, 0x20
    rsi = t33;

    // 0x141cd099b: shr rsi, cl
    rsi = t34;

    // 0x141cd099e: xor rsi, r8
    rsi = t35;

    // 0x141cd09a1: imul rsi, rdi
    rsi = t36;

    // 0x141cd09a5: xor rsi, rax
    rsi = t37;

    // 0x141cd09b2: mov r8, r9
    r8 = v4706;

    // 0x141cd09b5: mov r11, r9
    r11 = v4706;

    // 0x141cd09bf: xor r8, rdi
    r8 = t38;

    // 0x141cd09c2: imul r8, rdi
    r8 = t39;

    // 0x141cd09c6: mov rcx, r8
    rcx = v4912;

    // 0x141cd09c9: shr rcx, 0x3c
    rcx = t40;

    // 0x141cd09cd: mov r9, r8
    r9 = v4912;

    // 0x141cd09d0: shr r9, 0x20
    r9 = t41;

    // 0x141cd09d4: shr r9, cl
    r9 = t42;

    // 0x141cd09e1: xor rcx, rsi
    rcx = t43;

    // 0x141cd09e4: or rcx, rdx
    rcx = t44;

    // 0x141cd09e7: xor r9, r8
    r9 = t45;

    // 0x141cd09ea: imul r9, rdi
    r9 = t46;

    // 0x141cd09ee: xor r9, rax
    r9 = t47;

    // 0x141cd09fb: xor rdx, r9
    rdx = t48;

    // 0x141cd09fe: mov r8, r14
    r8 = v3855;

    // 0x141cd0a1e: imul rdi, rsi
    rdi = v4997;

    // 0x141cd0a22: mov r10, rdi
    r10 = v5018;

    // 0x141cd0a27: or rdx, rcx
    rdx = t49;

    // 0x141cd0a2a: sete sil
    rsi = t50;

    // 0x141cd0a2e: mov r9, rsi
    r9 = v5038;

    // 0x141cd0a3b: mov rsi, r11
    rsi = v4892;

    // 0x141cd0a3e: xor rsi, rdx
    rsi = t51;

    // 0x141cd0a41: imul rsi, rdx
    rsi = t52;

    // 0x141cd0a45: mov rcx, rsi
    rcx = v5053;

    // 0x141cd0a48: shr rcx, 0x3c
    rcx = t53;

    // 0x141cd0a4c: mov rdi, rsi
    rdi = v5053;

    // 0x141cd0a4f: shr rdi, 0x20
    rdi = t54;

    // 0x141cd0a53: shr rdi, cl
    rdi = t55;

    // 0x141cd0a56: and r9d, r8d
    r9 = t56;

    // 0x141cd0a60: xor rdi, rsi
    rdi = t57;

    // 0x141cd0a63: imul rdi, rdx
    rdi = t58;

    // 0x141cd0a67: xor rdi, rax
    rdi = t59;

    // 0x141cd0a6a: sub rdi, r12
    rdi = t60;

    // 0x141cd0a6d: sub rdi, r10
    rdi = t61;

    // 0x141cd0a70: mov r11, r10
    r11 = v5022;

    // 0x141cd0a81: add rax, rdi
    rax = t62;

    // 0x141cd0a84: mov rbx, rax
    rbx = v5150;

    // 0x141cd0a91: mov rsi, r13
    rsi = v4273;

    // 0x141cd0a94: xor rsi, rdx
    rsi = v5160;

    // 0x141cd0a9b: mov rcx, rsi
    rcx = v5171;

    // 0x141cd0aa2: mov rax, rsi
    rax = v5171;

    // 0x141cd0ab6: mov r8, r13
    r8 = v4273;

    // 0x141cd0ab9: xor r8, rdi
    r8 = v5200;

    // 0x141cd0ac0: mov rcx, r8
    rcx = v5211;

    // 0x141cd0ac7: mov r10, r8
    r10 = v5211;

    // 0x141cd0af9: mov rdi, r13
    rdi = v4273;

    // 0x141cd0afc: xor rdi, rsi
    rdi = v5278;

    // 0x141cd0b03: mov rcx, rdi
    rcx = v5289;

    // 0x141cd0b0a: mov r8, rdi
    r8 = v5289;

    // 0x141cd0b35: mov r8, r13
    r8 = v4273;

    // 0x141cd0b38: xor r8, rdi
    r8 = v5345;

    // 0x141cd0b3f: mov rcx, r8
    rcx = v5356;

    // 0x141cd0b46: mov r10, r8
    r10 = v5356;

    // 0x141cd0b6a: imul rbx, r9
    rbx = t63;

    // 0x141cd0b8a: mov rdx, r14
    rdx = v5450;

    // 0x141cd0b8d: xor rdx, rax
    rdx = v5452;

    // 0x141cd0b94: mov rcx, rdx
    rcx = v5463;

    // 0x141cd0b9b: mov r10, rdx
    r10 = v5463;

    // 0x141cd0bb2: mov r8, r14
    r8 = v5450;

    // 0x141cd0bb5: xor r8, rsi
    r8 = v5499;

    // 0x141cd0bbc: mov rcx, r8
    rcx = v5510;

    // 0x141cd0bc3: mov rdx, r8
    rdx = v5510;

    // 0x141cd0be5: mov rsi, r14
    rsi = v5450;

    // 0x141cd0be8: xor rsi, rax
    rsi = v5561;

    // 0x141cd0bef: mov rcx, rsi
    rcx = v5572;

    // 0x141cd0bf6: mov r8, rsi
    r8 = v5572;

    // 0x141cd0c24: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2980;

    // 0x141cd0c32: lea rax, [r11 + rbx]
    rax = t64;

    // 0x141cd0c36: add rax, r12
    rax = t65;

    // 0x141cd0c43: sub rdx, rax
    rdx = t66;

    // 0x141cd0c4a: or rsi, rcx
    rsi = v5603;

    // 0x141cd0c4d: sete bl
    rbx = t67;

    // 0x141cd0c5a: mov r8, r14
    r8 = v5450;

    // 0x141cd0c5d: xor r8, rsi
    r8 = v5690;

    // 0x141cd0c64: mov rcx, r8
    rcx = v5701;

    // 0x141cd0c6b: mov r11, r8
    r11 = v5701;

    // 0x141cd0c75: mov rcx, r15
    rcx = v3832;

    // 0x141cd0c78: mov r15, qword ptr [r15]
    r15 = v2710;

    // 0x141cd0c82: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x141cd0c8d: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x141cd0c98: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x141cd0ca3: mov r9, qword ptr [rcx + 0x170]
    r9 = v2049;

    // 0x141cd0cbb: mov r13, qword ptr [rbp - 0x28]
    r13 = v3049;

    // 0x141cd0cbf: mov r9, qword ptr [rbp - 0x60]
    r9 = v3861;

    // 0x141cd0cce: mov rsi, rdi
    rsi = v5637;

    // 0x141cd0d01: xor r14, r8
    r14 = v5875;

    // 0x141cd0d08: mov rcx, r14
    rcx = v5884;

    // 0x141cd0d0f: mov rsi, r14
    rsi = v5884;

    // 0x141cd0d23: mov rcx, rsi
    rcx = v5924;

    // 0x141cd0d2d: sub rcx, qword ptr [rbp - 0x48]
    rcx = t68;

    // 0x141cd0d31: sub rcx, rdx
    rcx = v5949;

    // 0x141cd0d3e: add r8, rcx
    r8 = t69;

    // 0x141cd0d41: add rax, r15
    rax = t70;

    // 0x141cd0d44: add rax, rdx
    rax = v5975;

    // 0x141cd0d51: add rcx, rax
    rcx = t71;

    // 0x141cd0d58: add rcx, r8
    rcx = v5993;

    // 0x141cd0d5f: mov r9, qword ptr [rbp - 8]
    r9 = v5758;

    // 0x141cd0d63: mov ecx, r9d
    rcx = t72;

    // 0x141cd0d66: and ecx, 0x4e388f17
    rcx = t73;

    // 0x141cd0d6c: add ecx, ecx
    rcx = t74;

    // 0x141cd0d78: lea rax, [r9 + rdx]
    rax = t75;

    // 0x141cd0d7c: mov r8, rax
    r8 = v6048;

    // 0x141cd0d7f: sub rax, rcx
    rax = t76;

    // 0x141cd0d8c: and r8, rcx
    r8 = t77;

    // 0x141cd0d8f: mov rbx, r9
    rbx = v6024;

    // 0x141cd0d92: shr rbx, 0x22
    rbx = t78;

    // 0x141cd0d96: shr r9, 0x21
    r9 = t79;

    // 0x141cd0d9a: and r9d, 0x1317c3d9
    r9 = t80;

    // 0x141cd0da4: adc ebx, 0
    rbx = t81;

    // 0x141cd0da7: and rax, rcx
    rax = t82;

    // 0x141cd0dad: sbb ebx, r9d
    rbx = t83;

    // 0x141cd0db0: add ebx, 0x98be1ec
    rbx = t84;

    // 0x141cd0db6: shl rbx, 0x22
    rbx = t85;

    // 0x141cd0dba: or rbx, rax
    rbx = t86;

    // 0x141cd0dbd: mov r11, qword ptr [rbp - 0x50]
    r11 = v4592;

    // 0x141cd0dc1: or r11, qword ptr [rbp - 0x58]
    r11 = v4468;

    // 0x141cd0dcf: mov r13, qword ptr [rbp - 0x38]
    r13 = v4135;

    // 0x141cd0dd6: mov r9, qword ptr [rbp - 0x90]
    r9 = v5639;

    // 0x141cd0dfe: add rax, rdx
    rax = v6201;

    // 0x141cd0e01: imul rax, r11
    rax = v6203;

    // 0x141cd0e19: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5005;

    // 0x141cd0e20: imul rax, r10
    rax = v6236;

    // 0x141cd0e38: mov rax, qword ptr [rbp - 0xb0]
    rax = v5083;

    // 0x141cd0e3f: imul rcx, rax
    rcx = t87;

    // 0x141cd0e47: sub rdx, rcx
    rdx = t88;

    // 0x141cd0e54: add r12, rdx
    r12 = t89;

    // 0x141cd0e5f: or r9, rax
    r9 = v6279;

    // 0x141cd0e6c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2807;

    // 0x141cd0e70: mov rdi, rcx
    rdi = v6338;

    // 0x141cd0e77: mov r14, qword ptr [rbp - 0x88]
    r14 = v3295;

    // 0x141cd0e7e: add r14, rdi
    r14 = v6346;

    // 0x141cd0e81: imul r14, r11
    r14 = v6348;

    // 0x141cd0e88: add rdi, qword ptr [rbp - 0x68]
    rdi = t90;

    // 0x141cd0e8c: or r11, r10
    r11 = v6159;

    // 0x141cd0e8f: imul rdi, r10
    rdi = v6368;

    // 0x141cd0eb6: add r15, r14
    r15 = v6356;

    // 0x141cd0eb9: add r14, rdi
    r14 = t91;

    // 0x141cd0ebc: sub r8, r14
    r8 = t92;

    // 0x141cd0ebf: sub r10, r14
    r10 = t92;

    // 0x141cd0ec5: sub rsi, qword ptr [rbp - 0x20]
    rsi = v6442;

    // 0x141cd0ed6: sub rdx, r12
    rdx = v6296;

    // 0x141cd0ee3: add r12, rdx
    r12 = t93;

    // 0x141cd0ef0: imul rcx, qword ptr [rbp - 8]
    rcx = t94;

    // 0x141cd0ef5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5857;

    // 0x141cd0efd: imul r8, r9
    r8 = t95;

    // 0x141cd0f01: sub r10, r8
    r10 = t96;

    // 0x141cd0f12: imul rsi, qword ptr [rbp - 0x30]
    rsi = t97;

    // 0x141cd0f23: or rdx, r9
    rdx = v6329;

    // 0x141cd0f26: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4706;

    // 0x141cd0f2d: mov r9, r14
    r9 = v6539;

    // 0x141cd0f30: sub r9, rbx
    r9 = t98;

    // 0x141cd0f33: imul r9, r11
    r9 = v6543;

    // 0x141cd0f37: mov rax, qword ptr [rbp - 0xa0]
    rax = v5745;

    // 0x141cd0f3e: sub rax, rbx
    rax = t99;

    // 0x141cd0f41: add rbx, r9
    rbx = t100;

    // 0x141cd0f44: sub rax, r9
    rax = t101;

    // 0x141cd0f47: imul rax, rdx
    rax = t102;

    // 0x141cd0f4b: add rax, rbx
    rax = t103;

    // 0x141cd0f4e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x141cd0f52: mov r9, qword ptr [rbp - 0x28]
    r9 = v6005;

    // 0x141cd0f5d: or rdx, r11
    rdx = t104;

    // 0x141cd0f6f: imul r9, rdx
    r9 = t105;

    // 0x141cd0f73: add r9, qword ptr [rbp - 0xc8]
    r9 = t106;

    // 0x141cd0f88: imul r9, rdx
    r9 = t107;

    // 0x141cd0f96: add r11, r9
    r11 = t108;

    // 0x141cd0f99: imul r11, r14
    r11 = t109;

    // 0x141cd0fa1: add rcx, qword ptr [rbp - 8]
    rcx = v5758;

    // 0x141cd0fac: add rdi, r15
    rdi = t110;

    // 0x141cd0faf: add rdi, r8
    rdi = t111;

    // 0x141cd0fb2: add rdi, r10
    rdi = v6713;

    // 0x141cd0fbc: add rsi, qword ptr [rbp - 0x30]
    rsi = v5771;

    // 0x141cd0fd5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5784;

    // 0x141cd0fdc: sub rdi, rax
    rdi = t112;

    // 0x141cd0fe9: add rcx, rdi
    rcx = t113;

    // 0x141cd0fec: imul rcx, rdx
    rcx = t114;

    // 0x141cd0ffd: add rdx, rcx
    rdx = t115;

    // 0x141cd1007: mov rax, qword ptr [rbp - 0x38]
    rax = v4135;

    // 0x141cd1012: add rax, qword ptr [rbp - 0x20]
    rax = v6823;

    // 0x141cd1016: mov rcx, rax
    rcx = v6831;

    // 0x141cd1026: add rax, r13
    rax = v6843;

    // 0x141cd103f: add rax, qword ptr [rbp - 0xd0]
    rax = v2794;

    // 0x141cd104e: add rax, qword ptr [rbp - 0x48]
    rax = t116;

    // 0x141cd1052: add rax, qword ptr [rbp - 0x40]
    rax = v6900;

    // 0x141cd1056: add rax, r12
    rax = v6908;

    // 0x141cd1063: add rcx, rax
    rcx = t117;

    // 0x141cd1066: add rcx, qword ptr [rbp - 0x28]
    rcx = t118;

    // 0x141cd106a: mov r12, rbx
    r12 = v6593;

    // 0x141cd1074: pop rbp
    rbp = v2057;

    // 0x140416999: mov rsp, r12
    rsp = v6942;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6585;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6636;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6671;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6686;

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
    rax = v6721;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6740;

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
    rdx = v6802;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404169a9: call qword ptr [rsp + 8]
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

    // 0x1404138ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fde98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fdea9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd030a: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd0325: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x141cd0356: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x956181c0b7ae0490;

    // 0x141cd035d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x141cd038f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x47d87f3efda68d6e;

    // 0x141cd0396: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2898;

    // 0x141cd03cb: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf45aef6c9b1adbfe;

    // 0x141cd03d1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xcd;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0xa;
    *(uint8_t*)0x7fff001fedb4 = 0x7d;
    *(uint8_t*)0x7fff001fedb3 = 0x9;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0x28;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x141cd03d9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2980;

    // 0x141cd0407: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x141cd041b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3077;

    // 0x141cd04a7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd04b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd04ca: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x7d;
    *(uint8_t*)0x7fff001fedae = 0x42;
    *(uint8_t*)0x7fff001fedad = 0x8c;
    *(uint8_t*)0x7fff001fedac = 0x14;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0xa2;
    *(uint8_t*)0x7fff001feda9 = 0x1c;
    *(uint64_t*)0x7fff001feda8 = v3295;

    // 0x141cd04f2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x141cd053b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141cd0554: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
    *(uint64_t*)0x7fff001fee20 = v3470;

    // 0x141cd0567: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3517;

    // 0x141cd0596: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3552;

    // 0x141cd05a8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
    *(uint64_t*)0x7fff001fee20 = v3581;

    // 0x141cd05bd: cmp r10, r9
    *(bytes<0>*)<sym> = v3391;

    // 0x141cd05cd: cmp rdi, r9
    *(bytes<0>*)<sym> = v3448;

    // 0x141cd05e7: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v3572;

    // 0x141cd05eb: adc r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t217;

    // 0x141cd05ff: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd060c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t218;
    *(uint8_t*)0x7fff001fedce = t219;
    *(uint8_t*)0x7fff001fedcd = t220;
    *(uint8_t*)0x7fff001fedcc = t221;
    *(uint8_t*)0x7fff001fedcb = t222;
    *(uint8_t*)0x7fff001fedca = t223;
    *(uint8_t*)0x7fff001fedc9 = t224;
    *(uint64_t*)0x7fff001fedc8 = v3788;

    // 0x141cd062c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v3834;

    // 0x141cd063e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t225;
    *(uint8_t*)0x7fff001fedd6 = t226;
    *(uint8_t*)0x7fff001fedd5 = t227;
    *(uint8_t*)0x7fff001fedd4 = t228;
    *(uint8_t*)0x7fff001fedd3 = t229;
    *(uint8_t*)0x7fff001fedd2 = t230;
    *(uint8_t*)0x7fff001fedd1 = t231;
    *(uint64_t*)0x7fff001fedd0 = v3861;

    // 0x141cd06e7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x3c;
    *(uint8_t*)0x7fff001fed6e = 0x37;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0x77;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0xa0;
    *(uint8_t*)0x7fff001fed69 = 0x7c;
    *(uint64_t*)0x7fff001fed68 = v3890;

    // 0x141cd072d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x43;
    *(uint8_t*)0x7fff001fedfe = 0x1d;
    *(uint8_t*)0x7fff001fedfd = 0x95;
    *(uint8_t*)0x7fff001fedfc = 0x24;
    *(uint8_t*)0x7fff001fedfb = 0xb2;
    *(uint8_t*)0x7fff001fedfa = 0xbd;
    *(uint8_t*)0x7fff001fedf9 = 0x35;
    *(uint64_t*)0x7fff001fedf8 = v4135;

    // 0x141cd0780: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfa9a4984f0f0c64e;

    // 0x141cd0790: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4251;

    // 0x141cd084e: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4468;

    // 0x141cd08a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xea7e45b132b3ec34;

    // 0x141cd08bd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4592;

    // 0x141cd09b8: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t232;
    *(uint8_t*)0x7fff001fed76 = t233;
    *(uint8_t*)0x7fff001fed75 = t234;
    *(uint8_t*)0x7fff001fed74 = t235;
    *(uint8_t*)0x7fff001fed73 = t236;
    *(uint8_t*)0x7fff001fed72 = t237;
    *(uint8_t*)0x7fff001fed71 = t238;
    *(uint64_t*)0x7fff001fed70 = v4706;

    // 0x141cd0a17: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5005;

    // 0x141cd0a56: and r9d, r8d
    *(bytes<0>*)<sym> = t239;

    // 0x141cd0a59: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t240;
    *(uint8_t*)0x7fff001fed86 = t241;
    *(uint8_t*)0x7fff001fed85 = t242;
    *(uint8_t*)0x7fff001fed84 = t243;
    *(uint8_t*)0x7fff001fed83 = t244;
    *(uint8_t*)0x7fff001fed82 = t245;
    *(uint8_t*)0x7fff001fed81 = t246;
    *(uint64_t*)0x7fff001fed80 = v5083;

    // 0x141cd0a73: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5022;

    // 0x141cd0b6e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t247;
    *(uint8_t*)0x7fff001fedee = t248;
    *(uint8_t*)0x7fff001feded = t249;
    *(uint8_t*)0x7fff001fedec = t250;
    *(uint8_t*)0x7fff001fedeb = t251;
    *(uint8_t*)0x7fff001fedea = t252;
    *(uint8_t*)0x7fff001fede9 = t253;
    *(uint64_t*)0x7fff001fede8 = v5419;

    // 0x141cd0c2b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5639;

    // 0x141cd0c7b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x24;
    *(uint8_t*)0x7fff001fed9e = 0x36;
    *(uint8_t*)0x7fff001fed9d = 0xbb;
    *(uint8_t*)0x7fff001fed9c = 0xd3;
    *(uint8_t*)0x7fff001fed9b = 0x2;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0xf6;
    *(uint64_t*)0x7fff001fed98 = v5732;

    // 0x141cd0c86: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t254;
    *(uint8_t*)0x7fff001fed96 = t255;
    *(uint8_t*)0x7fff001fed95 = t256;
    *(uint8_t*)0x7fff001fed94 = t257;
    *(uint8_t*)0x7fff001fed93 = t258;
    *(uint8_t*)0x7fff001fed92 = t259;
    *(uint8_t*)0x7fff001fed91 = t260;
    *(uint64_t*)0x7fff001fed90 = v5745;

    // 0x141cd0c94: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t261;
    *(uint8_t*)0x7fff001fee2e = t262;
    *(uint8_t*)0x7fff001fee2d = t263;
    *(uint8_t*)0x7fff001fee2c = t264;
    *(uint8_t*)0x7fff001fee2b = t265;
    *(uint8_t*)0x7fff001fee2a = t266;
    *(uint8_t*)0x7fff001fee29 = t267;
    *(uint64_t*)0x7fff001fee28 = v5758;

    // 0x141cd0c9f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t268;
    *(uint8_t*)0x7fff001fee06 = t269;
    *(uint8_t*)0x7fff001fee05 = t270;
    *(uint8_t*)0x7fff001fee04 = t271;
    *(uint8_t*)0x7fff001fee03 = t272;
    *(uint8_t*)0x7fff001fee02 = t273;
    *(uint8_t*)0x7fff001fee01 = t274;
    *(uint64_t*)0x7fff001fee00 = v5771;

    // 0x141cd0caa: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t275;
    *(uint8_t*)0x7fff001fed8e = t276;
    *(uint8_t*)0x7fff001fed8d = t277;
    *(uint8_t*)0x7fff001fed8c = t278;
    *(uint8_t*)0x7fff001fed8b = t279;
    *(uint8_t*)0x7fff001fed8a = t280;
    *(uint8_t*)0x7fff001fed89 = t281;
    *(uint64_t*)0x7fff001fed88 = v5784;

    // 0x141cd0cc3: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001ff00f = t282;
    *(uint8_t*)0x7fff001ff00e = t283;
    *(uint8_t*)0x7fff001ff00d = t284;
    *(uint8_t*)0x7fff001ff00c = t285;
    *(uint8_t*)0x7fff001ff00b = t286;
    *(uint8_t*)0x7fff001ff00a = t287;
    *(uint8_t*)0x7fff001ff009 = t288;
    *(uint64_t*)0x7fff001ff008 = v5801;

    // 0x141cd0ce1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd0cf3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5857;

    // 0x141cd0d5b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t289;
    *(uint8_t*)0x7fff001fee0e = t290;
    *(uint8_t*)0x7fff001fee0d = t291;
    *(uint8_t*)0x7fff001fee0c = t292;
    *(uint8_t*)0x7fff001fee0b = t293;
    *(uint8_t*)0x7fff001fee0a = t294;
    *(uint8_t*)0x7fff001fee09 = t295;
    *(uint64_t*)0x7fff001fee08 = v6005;

    // 0x141cd0d63: mov ecx, r9d
    *(bytes<0>*)<sym> = t296;

    // 0x141cd0d66: and ecx, 0x4e388f17
    *(bytes<0>*)<sym> = t297;

    // 0x141cd0d6c: add ecx, ecx
    *(bytes<0>*)<sym> = t298;

    // 0x141cd0d9a: and r9d, 0x1317c3d9
    *(bytes<0>*)<sym> = t299;

    // 0x141cd0da1: cmp r8, rdx
    *(bytes<0>*)<sym> = t300;

    // 0x141cd0da4: adc ebx, 0
    *(bytes<0>*)<sym> = t301;

    // 0x141cd0daa: cmp r8, rax
    *(bytes<0>*)<sym> = t302;

    // 0x141cd0dad: sbb ebx, r9d
    *(bytes<0>*)<sym> = t303;

    // 0x141cd0db0: add ebx, 0x98be1ec
    *(bytes<0>*)<sym> = t304;

    // 0x141cd0de1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6180;

    // 0x141cd0e05: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xaf;
    *(uint8_t*)0x7fff001fedde = 0x71;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0xa;
    *(uint8_t*)0x7fff001feddb = 0xd4;
    *(uint8_t*)0x7fff001fedda = 0x8f;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v6211;

    // 0x141cd0e24: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xed;
    *(uint8_t*)0x7fff001fede6 = 0xe3;
    *(uint8_t*)0x7fff001fede5 = 0x9b;
    *(uint8_t*)0x7fff001fede4 = 0x4b;
    *(uint8_t*)0x7fff001fede3 = 0xa8;
    *(uint8_t*)0x7fff001fede2 = 0x6f;
    *(uint8_t*)0x7fff001fede1 = 0x49;
    *(uint64_t*)0x7fff001fede0 = v6246;

    // 0x141cd0e43: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t305;
    *(uint8_t*)0x7fff001fedee = t306;
    *(uint8_t*)0x7fff001feded = t307;
    *(uint8_t*)0x7fff001fedec = t308;
    *(uint8_t*)0x7fff001fedeb = t309;
    *(uint8_t*)0x7fff001fedea = t310;
    *(uint8_t*)0x7fff001fede9 = t311;
    *(uint64_t*)0x7fff001fede8 = v6281;

    // 0x141cd0e5b: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6314;

    // 0x141cd0f56: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t312;
    *(uint8_t*)0x7fff001fee46 = t313;
    *(uint8_t*)0x7fff001fee45 = t314;
    *(uint8_t*)0x7fff001fee44 = t315;
    *(uint8_t*)0x7fff001fee43 = t316;
    *(uint8_t*)0x7fff001fee42 = t317;
    *(uint8_t*)0x7fff001fee41 = t318;
    *(uint64_t*)0x7fff001fee40 = v6595;

    // 0x141cd0f59: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v6585;

    // 0x141cd0f7a: mov qword ptr [rbx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t326;
    *(uint8_t*)0x7fff001fee8e = t327;
    *(uint8_t*)0x7fff001fee8d = t328;
    *(uint8_t*)0x7fff001fee8c = t329;
    *(uint8_t*)0x7fff001fee8b = t330;
    *(uint8_t*)0x7fff001fee8a = t331;
    *(uint8_t*)0x7fff001fee89 = t332;
    *(uint64_t*)0x7fff001fee88 = v6636;

    // 0x141cd0f9d: mov qword ptr [rbx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
    *(uint64_t*)0x7fff001fee90 = v6671;

    // 0x141cd0fa5: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
    *(uint64_t*)0x7fff001feec8 = v6686;

    // 0x141cd0fb5: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t347;
    *(uint8_t*)0x7fff001fef36 = t348;
    *(uint8_t*)0x7fff001fef35 = t349;
    *(uint8_t*)0x7fff001fef34 = t350;
    *(uint8_t*)0x7fff001fef33 = t351;
    *(uint8_t*)0x7fff001fef32 = t352;
    *(uint8_t*)0x7fff001fef31 = t353;
    *(uint64_t*)0x7fff001fef30 = v6721;

    // 0x141cd0fc0: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v6740;

    // 0x141cd1000: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
    *(uint64_t*)0x7fff001fefb0 = v6802;

    // 0x141cd1029: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0xd0;
    *(uint8_t*)0x7fff001fefdc = 0xd4;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint64_t*)0x7fff001fefd8 = v6851;

    // 0x14041699c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1404169a1;

    // 0x1404169a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1404169ad;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;
```
