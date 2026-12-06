# Devirtualized pseudocode — chain bdll_1803a4035

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a4035` |
| seed | `0xf598292da17256b6` |
| insns_emulated | `10000` |
| expected_insns | `1431` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47e04ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1400 |
| raw mem_writes | 18219 |
| stmts after lifting | 19619 |
| constant-only writes before fold | 18630 |
| constant-only writes after fold  | 18630 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 18105 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47e04ee
```

## CSE common sub-expressions

```
    t1 = (v6515 * v6502)
    t2 = extract<127:64>((zext<?>(v6515) * 0x9316fe2f799acd3b))
    t3 = (v6500 * v6433)
    t4 = (v6518 + v6522)
    t5 = (v6502 * v6364)
    t6 = (v6534 + v6526)
    t7 = (v6538 + zext<?>(v6548))
    t8 = (v6584 * v6364)
    t9 = (v6590 * v6603)
   t10 = extract<127:64>((zext<?>(v6590) * 0x904cdcb9b1e2f3e1))
   t11 = (v6606 + v6586)
   t12 = (v6610 + zext<?>(v6622))
   t13 = (v6660 ^ v6658)
   t14 = (v6664 * v6658)
   t15 = (v6675 >> 0x3c)
   t16 = (v6684 >> 0x20)
   t17 = (v6686 >> (zext<64>(extract<7:0>(v6677)) & 0x3f))
   t18 = (v6693 ^ v6671)
   t19 = (v6709 ^ v6707)
   t20 = (v6711 * v6707)
   t21 = (v6722 >> 0x3c)
   t22 = (v6731 >> 0x20)
   t23 = (v6733 >> (zext<64>(extract<7:0>(v6724)) & 0x3f))
   t24 = (v6700 * v6658)
   t25 = (v6740 ^ v6718)
   t26 = (v6751 * v6707)
   t27 = (v6764 ^ v6762)
   t28 = (v6766 * v6762)
   t29 = (v6777 >> 0x3c)
   t30 = (v6786 >> 0x20)
   t31 = (v6788 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
   t32 = (v6795 ^ v6773)
   t33 = (v6802 * v6762)
   t34 = (v6758 ^ v6747)
   t35 = (v6831 + v6813)
   t36 = (v6809 ^ v6747)
   t37 = concat(0xccfd4f234c33a3, ((v6856 == 1) ? 0x1 : 0x0))
   t38 = (v6879 ^ v6864)
   t39 = (v6881 * v6864)
   t40 = (v6892 >> 0x3c)
   t41 = (v6901 >> 0x20)
   t42 = (v6903 >> (zext<64>(extract<7:0>(v6894)) & 0x3f))
   t43 = (v6910 ^ v6888)
   t44 = (v6917 * v6864)
   t45 = (v6924 ^ v6747)
   t46 = concat(0x0, ((v6950 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v6954)
   t48 = (v6966 ^ v6964)
   t49 = (v6968 * v6964)
   t50 = (v6979 >> 0x3c)
   t51 = (v6988 >> 0x20)
   t52 = (v6990 >> (zext<64>(extract<7:0>(v6981)) & 0x3f))
   t53 = (v6997 ^ v6975)
   t54 = (v7004 * v6964)
   t55 = (v7011 ^ v6747)
   t56 = concat(extract<63:8>(v7022), (((v6950 == 1) ? 0x1 : 0x0) & ((v6856 == 1) ? 0x1 : 0x0)))
   t57 = concat(0x0, ((v7046 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v7108)
   t59 = zext<?>(v7223)
   t60 = zext<?>(v7226)
   t61 = (v6833 * v7227)
   t62 = (v7296 - v7245)
   t63 = (v7306 + v7245)
   t64 = (v7581 - v7588)
   t65 = (v7615 + v7596)
   t66 = (v7774 - v7691)
   t67 = (v8074 - v7691)
   t68 = (v8105 + v8097)
   t69 = (v8397 - v8389)
   t70 = (v8555 - v7691)
   t71 = (v8594 + v8586)
   t72 = (v8389 + v7048)
   t73 = (v8631 + v8623)
   t74 = (v8670 * v8666)
   t75 = extract<127:64>((zext<?>(v8670) * 0x6ce901d0866532c5))
   t76 = (v8679 * v8668)
   t77 = (v8673 + v8681)
   t78 = (v8666 * v8693)
   t79 = (v8695 + v8685)
   t80 = zext<?>(v8743)
   t81 = concat(extract<63:8>(v8744), (((v7046 == 1) ? 0x1 : 0x0) & ((v6856 == 1) ? 0x1 : 0x0)))
   t82 = zext<?>(v8754)
   t83 = zext<?>(v8757)
   t84 = zext<?>(v8760)
   t85 = zext<?>(v8768)
   t86 = (v8851 * v6546)
   t87 = extract<127:64>((zext<?>(v8851) * zext<?>(v6546)))
   t88 = (v8858 * v8844)
   t89 = (v8854 + v8860)
   t90 = (v8853 + v8677)
   t91 = ((v8864 + v8699) + zext<?>(v8874))
   t92 = (v9028 - v8927)
   t93 = (v9038 + v9030)
   t94 = (v9081 | v7227)
   t95 = (v9120 * v9113)
   t96 = (v9126 + v9122)
   t97 = (v9128 * v9136)
   t98 = (v9153 * v8693)
   t99 = (v9155 + v6433)
  t100 = (v9159 * v9113)
  t101 = (v9171 * v8693)
  t102 = (v9167 + v9173)
  t103 = (v9308 * v9177)
  t104 = (v9177 * v9314)
  t105 = extract<127:64>((zext<?>(v9177) * 0x6fb323464e1d0c1f))
  t106 = (v9323 + v9310)
  t107 = (v9333 * v8844)
  t108 = (v9339 * v6620)
  t109 = extract<127:64>((zext<?>(v9339) * zext<?>(v6620)))
  t110 = (v9342 + v9335)
  t111 = (v9341 + v9321)
  t112 = ((v9346 + v9325) + zext<?>(v9356))
  t113 = (v9396 + v6813)
  t114 = (v9414 & v9412)
  t115 = (0xc + v9136)
  t116 = (v9423 & v9412)
  t117 = (v9404 * v9432)
  t118 = (v9136 >> 0x24)
  t119 = zext<?>(v9453)
  t120 = (v9454 << 0x24)
  t121 = (v9462 | v9425)
  t122 = (v9469 - v9434)
  t123 = (v9484 + v9476)
  t124 = (v9516 * v9432)
  t125 = (v9518 + v9500)
  t126 = (v9394 - v9434)
  t127 = (v9562 + v9554)
  t128 = (v9580 + v9572)
  t129 = (v9668 * v9432)
  t130 = (v9674 + v9670)
  t131 = (v9670 - v9684)
  t132 = (v9696 + v9688)
  t133 = (v9718 + v9710)
  t134 = (v9740 + v9732)
  t135 = (v9762 + v9754)
  t136 = (v9784 + v9776)
  t137 = (v9522 + v9684)
  t138 = (v9846 + v9838)
  t139 = (v9848 + v8645)
  t140 = zext<?>(v9902)
  t141 = zext<?>(v9949)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2247)
  t199 = extract<55:48>(v2247)
  t200 = extract<47:40>(v2247)
  t201 = extract<39:32>(v2247)
  t202 = extract<31:24>(v2247)
  t203 = extract<23:16>(v2247)
  t204 = extract<15:8>(v2247)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v4422)
  t227 = extract<55:48>(v4422)
  t228 = extract<47:40>(v4422)
  t229 = extract<39:32>(v4422)
  t230 = extract<31:24>(v4422)
  t231 = extract<23:16>(v4422)
  t232 = extract<15:8>(v4422)
  t233 = extract<63:56>(v5970)
  t234 = extract<55:48>(v5970)
  t235 = extract<47:40>(v5970)
  t236 = extract<39:32>(v5970)
  t237 = extract<31:24>(v5970)
  t238 = extract<23:16>(v5970)
  t239 = extract<15:8>(v5970)
  t240 = extract<63:56>(v6337)
  t241 = extract<55:48>(v6337)
  t242 = extract<47:40>(v6337)
  t243 = extract<39:32>(v6337)
  t244 = extract<31:24>(v6337)
  t245 = extract<23:16>(v6337)
  t246 = extract<15:8>(v6337)
  t247 = extract<63:56>(v6433)
  t248 = extract<55:48>(v6433)
  t249 = extract<47:40>(v6433)
  t250 = extract<39:32>(v6433)
  t251 = extract<31:24>(v6433)
  t252 = extract<23:16>(v6433)
  t253 = extract<15:8>(v6433)
  t254 = extract<63:56>(v6546)
  t255 = extract<55:48>(v6546)
  t256 = extract<47:40>(v6546)
  t257 = extract<39:32>(v6546)
  t258 = extract<31:24>(v6546)
  t259 = extract<23:16>(v6546)
  t260 = extract<15:8>(v6546)
  t261 = extract<63:56>(v6565)
  t262 = extract<55:48>(v6565)
  t263 = extract<47:40>(v6565)
  t264 = extract<39:32>(v6565)
  t265 = extract<31:24>(v6565)
  t266 = extract<23:16>(v6565)
  t267 = extract<15:8>(v6565)
  t268 = extract<63:56>(v6364)
  t269 = extract<55:48>(v6364)
  t270 = extract<47:40>(v6364)
  t271 = extract<39:32>(v6364)
  t272 = extract<31:24>(v6364)
  t273 = extract<23:16>(v6364)
  t274 = extract<15:8>(v6364)
  t275 = extract<63:56>(v6620)
  t276 = extract<55:48>(v6620)
  t277 = extract<47:40>(v6620)
  t278 = extract<39:32>(v6620)
  t279 = extract<31:24>(v6620)
  t280 = extract<23:16>(v6620)
  t281 = extract<15:8>(v6620)
  t282 = extract<63:56>(v6639)
  t283 = extract<55:48>(v6639)
  t284 = extract<47:40>(v6639)
  t285 = extract<39:32>(v6639)
  t286 = extract<31:24>(v6639)
  t287 = extract<23:16>(v6639)
  t288 = extract<15:8>(v6639)
  t289 = extract<63:56>(v6813)
  t290 = extract<55:48>(v6813)
  t291 = extract<47:40>(v6813)
  t292 = extract<39:32>(v6813)
  t293 = extract<31:24>(v6813)
  t294 = extract<23:16>(v6813)
  t295 = extract<15:8>(v6813)
  t296 = (v6841 - v6848)
  t297 = ((v6856 == 1) ? 0x1 : 0x0)
  t298 = extract<63:56>(v6662)
  t299 = extract<55:48>(v6662)
  t300 = extract<47:40>(v6662)
  t301 = extract<39:32>(v6662)
  t302 = extract<31:24>(v6662)
  t303 = extract<23:16>(v6662)
  t304 = extract<15:8>(v6662)
  t305 = (v6928 - v6935)
  t306 = extract<31:0>(v6952)
  t307 = ((v6950 == 1) ? 0x1 : 0x0)
  t308 = (v7015 - v7031)
  t309 = extract<63:56>(v7074)
  t310 = extract<55:48>(v7074)
  t311 = extract<47:40>(v7074)
  t312 = extract<39:32>(v7074)
  t313 = extract<31:24>(v7074)
  t314 = extract<23:16>(v7074)
  t315 = extract<15:8>(v7074)
  t316 = extract<63:56>(v7087)
  t317 = extract<55:48>(v7087)
  t318 = extract<47:40>(v7087)
  t319 = extract<39:32>(v7087)
  t320 = extract<31:24>(v7087)
  t321 = extract<23:16>(v7087)
  t322 = extract<15:8>(v7087)
  t323 = extract<31:0>(v7106)
  t324 = ((v7046 == 1) ? 0x1 : 0x0)
  t325 = (((v6950 == 1) ? 0x1 : 0x0) & ((v6856 == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v7222)
  t327 = (v7223 & v7108)
  t328 = extract<63:56>(v7227)
  t329 = extract<55:48>(v7227)
  t330 = extract<47:40>(v7227)
  t331 = extract<39:32>(v7227)
  t332 = extract<31:24>(v7226)
  t333 = extract<23:16>(v7226)
  t334 = extract<15:8>(v7226)
  t335 = extract<63:56>(v8645)
  t336 = extract<55:48>(v8645)
  t337 = extract<47:40>(v8645)
  t338 = extract<39:32>(v8645)
  t339 = extract<31:24>(v8645)
  t340 = extract<23:16>(v8645)
  t341 = extract<15:8>(v8645)
  t342 = (((v7046 == 1) ? 0x1 : 0x0) & ((v6856 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v8753)
  t344 = (v8757 & v8754)
  t345 = (v8760 | 0x1)
  t346 = extract<63:56>(v8653)
  t347 = extract<55:48>(v8653)
  t348 = extract<47:40>(v8653)
  t349 = extract<39:32>(v8653)
  t350 = extract<31:24>(v8653)
  t351 = extract<23:16>(v8653)
  t352 = extract<15:8>(v8653)
  t353 = extract<63:56>(v8872)
  t354 = extract<55:48>(v8872)
  t355 = extract<47:40>(v8872)
  t356 = extract<39:32>(v8872)
  t357 = extract<31:24>(v8872)
  t358 = extract<23:16>(v8872)
  t359 = extract<15:8>(v8872)
  t360 = extract<63:56>(v8880)
  t361 = extract<55:48>(v8880)
  t362 = extract<47:40>(v8880)
  t363 = extract<39:32>(v8880)
  t364 = extract<31:24>(v8880)
  t365 = extract<23:16>(v8880)
  t366 = extract<15:8>(v8880)
  t367 = extract<63:56>(v9138)
  t368 = extract<55:48>(v9138)
  t369 = extract<47:40>(v9138)
  t370 = extract<39:32>(v9138)
  t371 = extract<31:24>(v9138)
  t372 = extract<23:16>(v9138)
  t373 = extract<15:8>(v9138)
  t374 = extract<63:56>(v9179)
  t375 = extract<55:48>(v9179)
  t376 = extract<47:40>(v9179)
  t377 = extract<39:32>(v9179)
  t378 = extract<31:24>(v9179)
  t379 = extract<23:16>(v9179)
  t380 = extract<15:8>(v9179)
  t381 = extract<63:56>(v9354)
  t382 = extract<55:48>(v9354)
  t383 = extract<47:40>(v9354)
  t384 = extract<39:32>(v9354)
  t385 = extract<31:24>(v9354)
  t386 = extract<23:16>(v9354)
  t387 = extract<15:8>(v9354)
  t388 = extract<63:56>(v9362)
  t389 = extract<55:48>(v9362)
  t390 = extract<47:40>(v9362)
  t391 = extract<39:32>(v9362)
  t392 = extract<31:24>(v9362)
  t393 = extract<23:16>(v9362)
  t394 = extract<15:8>(v9362)
  t395 = (v9425 - v9416)
  t396 = (extract<31:0>(v9438) + zext<?>(v9447))
  t397 = extract<63:56>(v9596)
  t398 = extract<55:48>(v9596)
  t399 = extract<47:40>(v9596)
  t400 = extract<39:32>(v9596)
  t401 = extract<31:24>(v9596)
  t402 = extract<23:16>(v9596)
  t403 = extract<15:8>(v9596)
  t404 = concat(v8913, v8914, v8915, v8916, v8917, v8918, v8919, v8920, v8902, v8903, v8904, v8905, v8906, v8907, v8908, v8909)
  t405 = concat(v9382, v9383, v9384, v9385, v9386, v9387, v9388, v9389, v9371, v9372, v9373, v9374, v9375, v9376, v9377, v9378)
  t406 = extract<63:56>(v9913)
  t407 = extract<55:48>(v9913)
  t408 = extract<47:40>(v9913)
  t409 = extract<39:32>(v9913)
  t410 = extract<31:24>(v9913)
  t411 = extract<23:16>(v9913)
  t412 = extract<15:8>(v9913)
  t413 = extract<63:56>(v9917)
  t414 = extract<55:48>(v9917)
  t415 = extract<47:40>(v9917)
  t416 = extract<39:32>(v9917)
  t417 = extract<31:24>(v9917)
  t418 = extract<23:16>(v9917)
  t419 = extract<15:8>(v9917)
  t420 = extract<63:56>(v9933)
  t421 = extract<55:48>(v9933)
  t422 = extract<47:40>(v9933)
  t423 = extract<39:32>(v9933)
  t424 = extract<31:24>(v9933)
  t425 = extract<23:16>(v9933)
  t426 = extract<15:8>(v9933)
  t427 = extract<63:56>(v9890)
  t428 = extract<55:48>(v9890)
  t429 = extract<47:40>(v9890)
  t430 = extract<39:32>(v9890)
  t431 = extract<31:24>(v9890)
  t432 = extract<23:16>(v9890)
  t433 = extract<15:8>(v9890)
  t434 = extract<63:56>(v9925)
  t435 = extract<55:48>(v9925)
  t436 = extract<47:40>(v9925)
  t437 = extract<39:32>(v9925)
  t438 = extract<31:24>(v9925)
  t439 = extract<23:16>(v9925)
  t440 = extract<15:8>(v9925)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1817540a2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bcd407: mov rbp, rsp
    rbp = v2770;

    // 0x180bcd411: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180bcd42b: mov r10, rcx
    r10 = v2811;

    // 0x180bcd432: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180bcd44b: mov rdx, r15
    rdx = v2826;

    // 0x180bcd46a: or r9, rax
    r9 = v2841;

    // 0x180bcd46d: mov rax, r15
    rax = v2826;

    // 0x180bcd48e: or r9, rax
    r9 = v2963;

    // 0x180bcd49b: mov rbx, r15
    rbx = v2826;

    // 0x180bcd49e: xor rbx, rsi
    rbx = v2977;

    // 0x180bcd4a5: mov rcx, rbx
    rcx = v2988;

    // 0x180bcd4ac: mov rdx, rbx
    rdx = v2988;

    // 0x180bcd4c0: mov r8, r15
    r8 = v2826;

    // 0x180bcd4c3: xor r8, rax
    r8 = v3017;

    // 0x180bcd4ca: mov rcx, r8
    rcx = v3028;

    // 0x180bcd4d1: mov rdi, r8
    rdi = v3028;

    // 0x180bcd503: mov rdx, r15
    rdx = v2826;

    // 0x180bcd506: xor rdx, rax
    rdx = v3095;

    // 0x180bcd50d: mov rcx, rdx
    rcx = v3106;

    // 0x180bcd514: mov rsi, rdx
    rsi = v3106;

    // 0x180bcd549: or rax, rbx
    rax = v3088;

    // 0x180bcd55a: mov rdx, r15
    rdx = v2826;

    // 0x180bcd55d: xor rdx, rax
    rdx = v3198;

    // 0x180bcd564: mov rcx, rdx
    rcx = v3209;

    // 0x180bcd56b: mov rbx, rdx
    rbx = v3209;

    // 0x180bcd59b: imul r8, rax
    r8 = v3164;

    // 0x180bcd5e7: mov rsi, rcx
    rsi = v3365;

    // 0x180bcd5f8: mov rdx, r15
    rdx = v2826;

    // 0x180bcd5fb: xor rdx, rax
    rdx = v3380;

    // 0x180bcd602: mov rcx, rdx
    rcx = v3391;

    // 0x180bcd609: mov r9, rdx
    r9 = v3391;

    // 0x180bcd624: mov rdx, r15
    rdx = v2826;

    // 0x180bcd627: xor rdx, rax
    rdx = v3431;

    // 0x180bcd62e: mov rcx, rdx
    rcx = v3442;

    // 0x180bcd635: mov rdi, rdx
    rdi = v3442;

    // 0x180bcd63c: shr rdi, cl
    rdi = v3457;

    // 0x180bcd653: mov rdx, r15
    rdx = v2826;

    // 0x180bcd656: xor rdx, rax
    rdx = v3489;

    // 0x180bcd65d: mov rcx, rdx
    rcx = v3500;

    // 0x180bcd664: mov rbx, rdx
    rbx = v3500;

    // 0x180bcd6a6: mov r9, r15
    r9 = v2826;

    // 0x180bcd6a9: xor r9, rdx
    r9 = v3585;

    // 0x180bcd6b0: mov rcx, r9
    rcx = v3596;

    // 0x180bcd6b7: mov rbx, r9
    rbx = v3596;

    // 0x180bcd706: mov rax, r15
    rax = v2826;

    // 0x180bcd709: xor rax, rsi
    rax = v3696;

    // 0x180bcd710: mov rcx, rax
    rcx = v3707;

    // 0x180bcd717: mov r14, rax
    r14 = v3707;

    // 0x180bcd72b: mov r9, r15
    r9 = v2826;

    // 0x180bcd72e: xor r9, rdx
    r9 = v3736;

    // 0x180bcd735: mov rcx, r9
    rcx = v3747;

    // 0x180bcd740: mov rdi, r9
    rdi = v3747;

    // 0x180bcd772: mov rsi, r15
    rsi = v2826;

    // 0x180bcd775: xor rsi, rdx
    rsi = v3825;

    // 0x180bcd77c: mov rcx, rsi
    rcx = v3836;

    // 0x180bcd783: mov r9, rsi
    r9 = v3836;

    // 0x180bcd7c5: mov rsi, r15
    rsi = v2826;

    // 0x180bcd7c8: xor rsi, rdx
    rsi = v3925;

    // 0x180bcd7cf: mov rcx, rsi
    rcx = v3936;

    // 0x180bcd7d6: mov r9, rsi
    r9 = v3936;

    // 0x180bcd815: mov rdx, r15
    rdx = v2826;

    // 0x180bcd818: xor rdx, r14
    rdx = v4024;

    // 0x180bcd81f: mov rcx, rdx
    rcx = v4035;

    // 0x180bcd826: mov rbx, rdx
    rbx = v4035;

    // 0x180bcd82d: shr rbx, cl
    rbx = v4050;

    // 0x180bcd83a: mov r9, r15
    r9 = v2826;

    // 0x180bcd83d: xor r9, rsi
    r9 = v4064;

    // 0x180bcd844: mov rcx, r9
    rcx = v4075;

    // 0x180bcd84b: mov rax, r9
    rax = v4075;

    // 0x180bcd87d: mov r9, r15
    r9 = v2826;

    // 0x180bcd880: xor r9, rsi
    r9 = v4142;

    // 0x180bcd887: mov rcx, r9
    rcx = v4153;

    // 0x180bcd88e: mov rbx, r9
    rbx = v4153;

    // 0x180bcd8b3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2811;

    // 0x180bcd8d3: mov r9, r15
    r9 = v2826;

    // 0x180bcd8d6: xor r9, rsi
    r9 = v4246;

    // 0x180bcd8dd: mov rcx, r9
    rcx = v4257;

    // 0x180bcd8e4: mov rbx, r9
    rbx = v4257;

    // 0x180bcd916: mov rdx, rsi
    rdx = v4327;

    // 0x180bcd920: mov rsi, r11
    rsi = v2792;

    // 0x180bcd936: or rcx, rdi
    rcx = v4376;

    // 0x180bcd939: or rdx, qword ptr [rbp - 0x38]
    rdx = v3666;

    // 0x180bcd93d: or rdx, rcx
    rdx = v4383;

    // 0x180bcd94a: imul rcx, rdx
    rcx = v4404;

    // 0x180bcd95b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x180bcd95f: imul rax, qword ptr [rcx + 0x178]
    rax = v2057;

    // 0x180bcd96e: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x180bcd975: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2234;

    // 0x180bcd98d: mov rax, qword ptr [rbp - 0x58]
    rax = v3311;

    // 0x180bcd995: mov rcx, r15
    rcx = v2826;

    // 0x180bcd99f: mov rdx, r14
    rdx = v4497;

    // 0x180bcd9a2: sub rdx, r15
    rdx = v4499;

    // 0x180bcd9a5: mov r11, qword ptr [rbp - 0x60]
    r11 = v3270;

    // 0x180bcd9a9: imul rdx, r11
    rdx = v4501;

    // 0x180bcd9bd: mov r12, rsi
    r12 = v4347;

    // 0x180bcd9ed: mov rax, qword ptr [rbp - 0x70]
    rax = v2850;

    // 0x180bcd9f4: mov r8, rsi
    r8 = v4597;

    // 0x180bcd9fb: or rdx, r8
    rdx = v4571;

    // 0x180bcda0e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2920;

    // 0x180bcda26: or rdx, r8
    rdx = v4657;

    // 0x180bcda29: mov rcx, r14
    rcx = v4497;

    // 0x180bcda32: imul rcx, r11
    rcx = v4673;

    // 0x180bcda46: mov r14, r12
    r14 = v4532;

    // 0x180bcda72: mov r9, r8
    r9 = v4763;

    // 0x180bcda79: or rdx, r9
    rdx = v4739;

    // 0x180bcda90: mov r12, rdi
    r12 = v4638;

    // 0x180bcda9a: or rdx, r9
    rdx = v4821;

    // 0x180bcdaa1: mov rsi, r9
    rsi = v4835;

    // 0x180bcdaaa: imul rsi, r11
    rsi = v4839;

    // 0x180bcdad1: mov r8, rax
    r8 = v4908;

    // 0x180bcdad8: or rdx, r8
    rdx = v4884;

    // 0x180bcdaf4: or rdx, r8
    rdx = v4963;

    // 0x180bcdaf7: mov rax, r9
    rax = v4835;

    // 0x180bcdafd: imul rax, r11
    rax = v4986;

    // 0x180bcdb45: mov rsi, r15
    rsi = v2826;

    // 0x180bcdb48: xor rsi, rdi
    rsi = v5072;

    // 0x180bcdb4f: mov rcx, rsi
    rcx = v5083;

    // 0x180bcdb56: mov rdx, rsi
    rdx = v5083;

    // 0x180bcdb6d: mov r9, r15
    r9 = v2826;

    // 0x180bcdb70: xor r9, r8
    r9 = v5119;

    // 0x180bcdb77: mov rcx, r9
    rcx = v5130;

    // 0x180bcdb7e: mov rsi, r9
    rsi = v5130;

    // 0x180bcdb85: shr rsi, cl
    rsi = v5145;

    // 0x180bcdb9d: mov r8, r15
    r8 = v2826;

    // 0x180bcdba0: xor r8, rdi
    r8 = v5174;

    // 0x180bcdba7: mov rcx, r8
    rcx = v5185;

    // 0x180bcdbae: mov r9, r8
    r9 = v5185;

    // 0x180bcdbd9: mov r9, r15
    r9 = v2826;

    // 0x180bcdbdc: xor r9, rdi
    r9 = v5241;

    // 0x180bcdbe3: mov rcx, r9
    rcx = v5252;

    // 0x180bcdbea: mov r10, r9
    r10 = v5252;

    // 0x180bcdc2e: mov r9, r15
    r9 = v2826;

    // 0x180bcdc31: xor r9, r8
    r9 = v5341;

    // 0x180bcdc38: mov rcx, r9
    rcx = v5352;

    // 0x180bcdc3f: mov r10, r9
    r10 = v5352;

    // 0x180bcdc6a: mov rsi, rcx
    rsi = v5413;

    // 0x180bcdc71: mov r10, qword ptr [rbp - 0x18]
    r10 = v3365;

    // 0x180bcdc86: mov r9, r15
    r9 = v2826;

    // 0x180bcdc89: xor r9, rdi
    r9 = v5453;

    // 0x180bcdc90: mov rcx, r9
    rcx = v5464;

    // 0x180bcdc97: mov r8, r9
    r8 = v5464;

    // 0x180bcdcba: sub rdi, r11
    rdi = v5515;

    // 0x180bcdcbd: imul rdi, r10
    rdi = v5517;

    // 0x180bcdcc1: add rdi, r11
    rdi = v5525;

    // 0x180bcdcce: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4437;

    // 0x180bcdcd8: mov rcx, r8
    rcx = v5504;

    // 0x180bcdceb: mov r14, qword ptr [rbp - 0x38]
    r14 = v3666;

    // 0x180bcdcfd: mov r11, r15
    r11 = v2826;

    // 0x180bcdd00: xor r11, r9
    r11 = v5583;

    // 0x180bcdd07: mov rcx, r11
    rcx = v5594;

    // 0x180bcdd0e: mov rbx, r11
    rbx = v5594;

    // 0x180bcdd18: add r8, rdi
    r8 = v5529;

    // 0x180bcdd3a: imul r9, rdi
    r9 = v5651;

    // 0x180bcdd5b: xor r15, r11
    r15 = v5691;

    // 0x180bcdd62: mov rcx, r15
    rcx = v5700;

    // 0x180bcdd69: mov r13, r15
    r13 = v5700;

    // 0x180bcdd9a: sub rdx, rax
    rdx = v5761;

    // 0x180bcdd9d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5763;

    // 0x180bcdda2: add rdx, rax
    rdx = v5771;

    // 0x180bcdda5: mov r11, rdx
    r11 = v5775;

    // 0x180bcddab: mov rax, r11
    rax = v5785;

    // 0x180bcddc3: lea rcx, [r9 + r12]
    rcx = v5661;

    // 0x180bcddce: sub r11, rbx
    r11 = v5785;

    // 0x180bcddde: mov rax, r11
    rax = v5831;

    // 0x180bcddea: sub r13, r12
    r13 = v5867;

    // 0x180bcde03: sub r13, r8
    r13 = v5875;

    // 0x180bcde16: add rcx, r8
    rcx = v5917;

    // 0x180bcde26: mov r8, qword ptr [rbp - 0x90]
    r8 = v4327;

    // 0x180bcde31: add r13, r9
    r13 = v5935;

    // 0x180bcde34: mov r9, qword ptr [rbp - 0x30]
    r9 = v2673;

    // 0x180bcde3b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4422;

    // 0x180bcde49: imul r15, rdi
    r15 = v5841;

    // 0x180bcde64: sub r11, rcx
    r11 = v6009;

    // 0x180bcde77: add rdx, rbx
    rdx = v6035;

    // 0x180bcde7d: add rdx, rcx
    rdx = v6051;

    // 0x180bcde91: mov r11, r8
    r11 = v5943;

    // 0x180bcde94: add rcx, rax
    rcx = v6069;

    // 0x180bcde97: mov rbx, r9
    rbx = v5957;

    // 0x180bcdeb2: mov rax, qword ptr [rbp - 0x10]
    rax = v5413;

    // 0x180bcded2: add rsi, r8
    rsi = v6129;

    // 0x180bcded5: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6131;

    // 0x180bcdeee: sub r8, r9
    r8 = v6143;

    // 0x180bcdefe: imul r10, rdi
    r10 = v6175;

    // 0x180bcdf17: sub r8, rax
    r8 = v6187;

    // 0x180bcdf2b: sub r8, rcx
    r8 = v6209;

    // 0x180bcdf3f: add rdx, qword ptr [rbp - 0x20]
    rdx = v4450;

    // 0x180bcdf46: add rdx, r9
    rdx = v6261;

    // 0x180bcdf4c: add rdx, rax
    rdx = v6277;

    // 0x180bcdf4f: add rdx, rcx
    rdx = v6285;

    // 0x180bcdf52: add rdx, rdi
    rdx = v6293;

    // 0x180bcdf65: mov r12, rbx
    r12 = v6091;

    // 0x180bcdf6f: pop rbp
    rbp = v2057;

    // 0x180ce2215: mov rbp, rsp
    rbp = v6342;

    // 0x180ce221f: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180ce2227: mov r14, qword ptr [r12 + 0x198]
    r14 = v6083;

    // 0x180ce2273: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180ce22b3: add rsi, rax
    rsi = v6377;

    // 0x180ce22ce: mov rax, r9
    rax = v6433;

    // 0x180ce22d1: mul r8
    rax = t1;
    rdx = t2;

    // 0x180ce22d4: imul rcx, r9
    rcx = t3;

    // 0x180ce22d8: add rdx, rcx
    rdx = t4;

    // 0x180ce22db: imul r8, rdi
    r8 = t5;

    // 0x180ce22df: add r8, rdx
    r8 = t6;

    // 0x180ce22e2: add rax, qword ptr [r12 + 0x68]
    rax = v6517;

    // 0x180ce22ee: adc r8, qword ptr [r12 + 0x70]
    r8 = t7;

    // 0x180ce2304: imul rcx, rdi
    rcx = t8;

    // 0x180ce2308: mov rax, rdi
    rax = v6364;

    // 0x180ce231c: mul rdx
    rax = t9;
    rdx = t10;

    // 0x180ce231f: add rdx, rcx
    rdx = t11;

    // 0x180ce2322: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ce232a: add rax, qword ptr [r12 + 0x180]
    rax = v6605;

    // 0x180ce2339: adc rdx, qword ptr [r12 + 0x188]
    rdx = t12;

    // 0x180ce2352: mov rdi, rcx
    rdi = v6618;

    // 0x180ce2355: mov r9, rcx
    r9 = v6618;

    // 0x180ce2358: xor rdi, rax
    rdi = t13;

    // 0x180ce235b: imul rdi, rax
    rdi = t14;

    // 0x180ce235f: mov rcx, rdi
    rcx = v6671;

    // 0x180ce2362: shr rcx, 0x3c
    rcx = t15;

    // 0x180ce2366: mov rdx, rdi
    rdx = v6671;

    // 0x180ce2369: shr rdx, 0x20
    rdx = t16;

    // 0x180ce236d: shr rdx, cl
    rdx = t17;

    // 0x180ce2370: xor rdx, rdi
    rdx = t18;

    // 0x180ce237d: mov r8, r9
    r8 = v6662;

    // 0x180ce2380: xor r8, rdi
    r8 = t19;

    // 0x180ce2383: imul r8, rdi
    r8 = t20;

    // 0x180ce2387: mov rcx, r8
    rcx = v6718;

    // 0x180ce238a: shr rcx, 0x3c
    rcx = t21;

    // 0x180ce238e: mov r10, r8
    r10 = v6718;

    // 0x180ce2391: shr r10, 0x20
    r10 = t22;

    // 0x180ce2395: shr r10, cl
    r10 = t23;

    // 0x180ce2398: imul rdx, rax
    rdx = t24;

    // 0x180ce239c: xor r10, r8
    r10 = t25;

    // 0x180ce239f: imul r10, rdi
    r10 = t26;

    // 0x180ce23ad: mov rdi, r9
    rdi = v6662;

    // 0x180ce23b0: xor rdi, rax
    rdi = t27;

    // 0x180ce23b3: imul rdi, rax
    rdi = t28;

    // 0x180ce23b7: mov rcx, rdi
    rcx = v6773;

    // 0x180ce23ba: shr rcx, 0x3c
    rcx = t29;

    // 0x180ce23be: mov r8, rdi
    r8 = v6773;

    // 0x180ce23c1: shr r8, 0x20
    r8 = t30;

    // 0x180ce23c5: shr r8, cl
    r8 = t31;

    // 0x180ce23c8: xor r8, rdi
    r8 = t32;

    // 0x180ce23cb: imul r8, rax
    r8 = t33;

    // 0x180ce23cf: xor r10, rdx
    r10 = t34;

    // 0x180ce23e3: add r11, r10
    r11 = t35;

    // 0x180ce23e6: xor r8, rdx
    r8 = t36;

    // 0x180ce23f6: sete r15b
    r15 = t37;

    // 0x180ce2408: mov r10, r9
    r10 = v6662;

    // 0x180ce2412: mov r8, r9
    r8 = v6662;

    // 0x180ce2415: xor r8, rdi
    r8 = t38;

    // 0x180ce2418: imul r8, rdi
    r8 = t39;

    // 0x180ce241c: mov rcx, r8
    rcx = v6888;

    // 0x180ce241f: shr rcx, 0x3c
    rcx = t40;

    // 0x180ce2423: mov r9, r8
    r9 = v6888;

    // 0x180ce2426: shr r9, 0x20
    r9 = t41;

    // 0x180ce242a: shr r9, cl
    r9 = t42;

    // 0x180ce242d: xor r9, r8
    r9 = t43;

    // 0x180ce2430: imul r9, rdi
    r9 = t44;

    // 0x180ce2434: xor r9, rdx
    r9 = t45;

    // 0x180ce2446: sete dil
    rdi = t46;

    // 0x180ce244a: mov r13d, edi
    r13 = t47;

    // 0x180ce245a: mov r8, r10
    r8 = v6866;

    // 0x180ce245d: xor r8, rdi
    r8 = t48;

    // 0x180ce2460: imul r8, rdi
    r8 = t49;

    // 0x180ce2464: mov rcx, r8
    rcx = v6975;

    // 0x180ce2467: shr rcx, 0x3c
    rcx = t50;

    // 0x180ce246b: mov r9, r8
    r9 = v6975;

    // 0x180ce246e: shr r9, 0x20
    r9 = t51;

    // 0x180ce2472: shr r9, cl
    r9 = t52;

    // 0x180ce2475: xor r9, r8
    r9 = t53;

    // 0x180ce2478: imul r9, rdi
    r9 = t54;

    // 0x180ce247c: xor r9, rdx
    r9 = t55;

    // 0x180ce247f: mov edx, r13d
    rdx = t47;

    // 0x180ce2482: and dl, r15b
    rdx = t56;

    // 0x180ce2494: mov rcx, qword ptr [r12]
    rcx = v5949;

    // 0x180ce249c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180ce24a8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ce24b4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ce24c3: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180ce24d9: sete dil
    rdi = t57;

    // 0x180ce24dd: mov eax, edi
    rax = t58;

    // 0x180ce24ec: mov r8, r9
    r8 = v7104;

    // 0x180ce24ef: xor r8, rdi
    r8 = v7118;

    // 0x180ce24f6: mov rcx, r8
    rcx = v7129;

    // 0x180ce24fd: mov rsi, r8
    rsi = v7129;

    // 0x180ce2518: mov r8, r9
    r8 = v7104;

    // 0x180ce251b: mov r13, r9
    r13 = v7104;

    // 0x180ce251e: xor r8, rdi
    r8 = v7169;

    // 0x180ce2525: mov rcx, r8
    rcx = v7182;

    // 0x180ce252c: mov r9, r8
    r9 = v7182;

    // 0x180ce253d: movzx ecx, dl
    rcx = t59;

    // 0x180ce2540: and ecx, eax
    rcx = t60;

    // 0x180ce2546: imul r11, rcx
    r11 = t61;

    // 0x180ce256f: sub rdx, r11
    rdx = t62;

    // 0x180ce2572: imul rdx, rcx
    rdx = v7298;

    // 0x180ce2596: mov r8, r13
    r8 = v7173;

    // 0x180ce2599: xor r8, rdi
    r8 = v7333;

    // 0x180ce25a0: mov rcx, r8
    rcx = v7344;

    // 0x180ce25a7: mov r9, r8
    r9 = v7344;

    // 0x180ce25ae: shr r9, cl
    r9 = v7359;

    // 0x180ce25db: mov r8, r13
    r8 = v7173;

    // 0x180ce25e5: xor r8, rbx
    r8 = v7417;

    // 0x180ce25ec: mov rcx, r8
    rcx = v7439;

    // 0x180ce25f3: mov r9, r8
    r9 = v7439;

    // 0x180ce2631: mov r8, r13
    r8 = v7173;

    // 0x180ce2634: xor r8, rdi
    r8 = v7530;

    // 0x180ce263b: mov rcx, r8
    rcx = v7541;

    // 0x180ce2642: mov r10, r8
    r10 = v7541;

    // 0x180ce2656: add rdx, r11
    rdx = t63;

    // 0x180ce2659: sub r10, rdx
    r10 = t64;

    // 0x180ce266a: add r12, r10
    r12 = t65;

    // 0x180ce2673: mov r8, rax
    r8 = v7627;

    // 0x180ce2684: mov rdi, r15
    rdi = v7100;

    // 0x180ce2687: xor rdi, rsi
    rdi = v7647;

    // 0x180ce268e: mov rcx, rdi
    rcx = v7658;

    // 0x180ce2695: mov rax, rdi
    rax = v7658;

    // 0x180ce26a3: add r12, rdx
    r12 = v7588;

    // 0x180ce26b7: mov rsi, r15
    rsi = v7100;

    // 0x180ce26ba: xor rsi, rdx
    rsi = v7710;

    // 0x180ce26c1: mov rcx, rsi
    rcx = v7721;

    // 0x180ce26c8: mov rdi, rsi
    rdi = v7721;

    // 0x180ce26cf: shr rdi, cl
    rdi = v7736;

    // 0x180ce26d9: mov r11, r14
    r11 = v6366;

    // 0x180ce26f0: sub rdx, r12
    rdx = t66;

    // 0x180ce26fe: mov r9, rdx
    r9 = v7797;

    // 0x180ce2721: mov rsi, r15
    rsi = v7100;

    // 0x180ce2724: xor rsi, rdx
    rsi = v7826;

    // 0x180ce272b: mov rcx, rsi
    rcx = v7837;

    // 0x180ce2732: mov rdi, rsi
    rdi = v7837;

    // 0x180ce2764: mov rsi, r15
    rsi = v7100;

    // 0x180ce2767: xor rsi, rdx
    rsi = v7903;

    // 0x180ce276e: mov rcx, rsi
    rcx = v7914;

    // 0x180ce2775: mov rdi, rsi
    rdi = v7914;

    // 0x180ce27b3: mov rdi, r15
    rdi = v7100;

    // 0x180ce27b6: xor rdi, rsi
    rdi = v8005;

    // 0x180ce27bd: mov rcx, rdi
    rcx = v8016;

    // 0x180ce27c4: mov r8, rdi
    r8 = v8016;

    // 0x180ce27df: mov rax, r8
    rax = v8056;

    // 0x180ce27e2: sub rax, r12
    rax = t67;

    // 0x180ce27e5: mov r14, r9
    r14 = v7801;

    // 0x180ce27ec: sub rax, r9
    rax = v8076;

    // 0x180ce27f9: add r9, rax
    r9 = t68;

    // 0x180ce2816: mov rdi, r11
    rdi = v7761;

    // 0x180ce282e: mov rsi, r15
    rsi = v7100;

    // 0x180ce2831: xor rsi, rdx
    rsi = v8171;

    // 0x180ce2838: mov rcx, rsi
    rcx = v8182;

    // 0x180ce283f: mov rax, rsi
    rax = v8182;

    // 0x180ce285a: mov rsi, r15
    rsi = v7100;

    // 0x180ce285d: xor rsi, rdx
    rsi = v8222;

    // 0x180ce2864: mov rcx, rsi
    rcx = v8233;

    // 0x180ce286b: mov rbx, rsi
    rbx = v8233;

    // 0x180ce2896: mov rsi, r15
    rsi = v7100;

    // 0x180ce2899: xor rsi, rdx
    rsi = v8289;

    // 0x180ce28a0: mov rcx, rsi
    rcx = v8300;

    // 0x180ce28a7: mov rbx, rsi
    rbx = v8300;

    // 0x180ce28de: add rdx, r12
    rdx = v7691;

    // 0x180ce28eb: sub rsi, rdx
    rsi = t69;

    // 0x180ce2903: mov r11, r15
    r11 = v7100;

    // 0x180ce2906: xor r11, rdi
    r11 = v8420;

    // 0x180ce290d: mov rcx, r11
    rcx = v8431;

    // 0x180ce2914: mov r14, r11
    r14 = v8431;

    // 0x180ce2949: mov r11, r15
    r11 = v7100;

    // 0x180ce294c: xor r11, rdi
    r11 = v8504;

    // 0x180ce2953: mov rcx, r11
    rcx = v8515;

    // 0x180ce295a: mov r14, r11
    r14 = v8515;

    // 0x180ce296e: sub r14, r12
    r14 = t70;

    // 0x180ce2971: sub r14, qword ptr [rbp - 0x10]
    r14 = v8562;

    // 0x180ce2975: sub r14, r9
    r14 = v8570;

    // 0x180ce2978: sub r14, rsi
    r14 = v8578;

    // 0x180ce2985: add rax, r14
    rax = t71;

    // 0x180ce298c: mov r14, r13
    r14 = v8502;

    // 0x180ce2992: add rdx, qword ptr [rbp - 0x70]
    rdx = t72;

    // 0x180ce2996: add rdx, rsi
    rdx = v8615;

    // 0x180ce29a3: add rcx, rdx
    rcx = t73;

    // 0x180ce29aa: add rcx, rax
    rcx = v8633;

    // 0x180ce29ad: mov r9, rcx
    r9 = v8645;

    // 0x180ce29be: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6433;

    // 0x180ce29c2: mov rax, rdi
    rax = v8668;

    // 0x180ce29c5: mul rsi
    rax = t74;
    rdx = t75;

    // 0x180ce29c8: mov rcx, rax
    rcx = v8672;

    // 0x180ce29d5: imul rax, rdi
    rax = t76;

    // 0x180ce29d9: add rdx, rax
    rdx = t77;

    // 0x180ce29dc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6364;

    // 0x180ce29e3: imul rsi, r8
    rsi = t78;

    // 0x180ce29e7: add rsi, rdx
    rsi = t79;

    // 0x180ce29ef: mov r11, qword ptr [rbp - 0x78]
    r11 = v7761;

    // 0x180ce2a02: mov eax, dword ptr [rbp - 0x28]
    rax = t80;

    // 0x180ce2a05: and al, byte ptr [rbp - 3]
    rax = t81;

    // 0x180ce2a08: movzx eax, al
    rax = t82;

    // 0x180ce2a0b: mov edi, dword ptr [rbp - 0x2c]
    rdi = t83;

    // 0x180ce2a0e: and edi, eax
    rdi = t84;

    // 0x180ce2a10: or edi, ebx
    rdi = t85;

    // 0x180ce2a22: or r10d, edi
    r10 = t85;

    // 0x180ce2a36: or r10d, r14d
    r10 = t85;

    // 0x180ce2a39: or r10d, edx
    r10 = t85;

    // 0x180ce2a3c: mov rax, r10
    rax = v8844;

    // 0x180ce2a3f: mul qword ptr [rbp - 0xb8]
    rax = t86;
    rdx = t87;

    // 0x180ce2a46: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6565;

    // 0x180ce2a4d: imul rdi, r10
    rdi = t88;

    // 0x180ce2a51: add rdx, rdi
    rdx = t89;

    // 0x180ce2a54: add rax, rcx
    rax = t90;

    // 0x180ce2a57: adc rdx, rsi
    rdx = t91;

    // 0x180ce2a5a: mov r12, qword ptr [rbp - 0x80]
    r12 = v6327;

    // 0x180ce2a76: mov rcx, r11
    rcx = v8709;

    // 0x180ce2a84: or rcx, qword ptr [rbp - 0xc8]
    rcx = v6466;

    // 0x180ce2a8b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7074;

    // 0x180ce2a92: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7173;

    // 0x180ce2a99: sub rdx, rsi
    rdx = v8952;

    // 0x180ce2a9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8117;

    // 0x180ce2aa0: or rdi, qword ptr [rbp - 0x48]
    rdi = v7784;

    // 0x180ce2aa4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8369;

    // 0x180ce2aa8: or rcx, rbx
    rcx = v8973;

    // 0x180ce2aab: or rcx, r14
    rcx = v8608;

    // 0x180ce2aae: or rcx, rdi
    rcx = v8966;

    // 0x180ce2ab1: mov r11, qword ptr [rbp - 0x40]
    r11 = v7627;

    // 0x180ce2ab5: or rcx, r11
    rcx = v8996;

    // 0x180ce2abc: add rdx, rsi
    rdx = v8954;

    // 0x180ce2ac4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7087;

    // 0x180ce2acb: sub rsi, rax
    rsi = t92;

    // 0x180ce2ad8: add rdx, rsi
    rdx = t93;

    // 0x180ce2aec: add rcx, rdx
    rcx = v9054;

    // 0x180ce2af7: mov r9, qword ptr [rbp - 0x58]
    r9 = v7278;

    // 0x180ce2afb: or r9, qword ptr [rbp - 0x60]
    r9 = t94;

    // 0x180ce2aff: or r9, rdi
    r9 = v9083;

    // 0x180ce2b02: mov rcx, rbx
    rcx = v8973;

    // 0x180ce2b05: or rcx, r14
    rcx = v8608;

    // 0x180ce2b08: or rcx, r9
    rcx = v9090;

    // 0x180ce2b0b: or rcx, r11
    rcx = v9106;

    // 0x180ce2b18: imul rdx, rcx
    rdx = t95;

    // 0x180ce2b26: add rsi, rdx
    rsi = t96;

    // 0x180ce2b29: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6662;

    // 0x180ce2b30: imul rsi, r13
    rsi = t97;

    // 0x180ce2b46: imul rdx, r8
    rdx = t98;

    // 0x180ce2b4a: add rdx, qword ptr [rbp - 0x68]
    rdx = t99;

    // 0x180ce2b4e: imul rdx, rcx
    rdx = t100;

    // 0x180ce2b5c: imul rcx, r8
    rcx = t101;

    // 0x180ce2b60: mov rax, r8
    rax = v8693;

    // 0x180ce2b63: add rdx, rcx
    rdx = t102;

    // 0x180ce2b80: or r9, r11
    r9 = v9090;

    // 0x180ce2b91: mov rcx, r9
    rcx = v9213;

    // 0x180ce2b98: add rcx, rsi
    rcx = v9202;

    // 0x180ce2bb1: add rdx, r9
    rdx = v9233;

    // 0x180ce2bb4: add r15, r9
    r15 = v9233;

    // 0x180ce2bbb: add rcx, rdx
    rcx = v9263;

    // 0x180ce2bbe: sub r15, rdx
    r15 = v9255;

    // 0x180ce2bc5: mov r11, r14
    r11 = v8608;

    // 0x180ce2bc8: add r15, rcx
    r15 = v9267;

    // 0x180ce2bdd: imul r8, rax
    r8 = t103;

    // 0x180ce2beb: mul rcx
    rax = t104;
    rdx = t105;

    // 0x180ce2bee: mov rcx, rax
    rcx = v9316;

    // 0x180ce2bf1: mov rsi, rdx
    rsi = v9317;

    // 0x180ce2bf4: add rsi, r8
    rsi = t106;

    // 0x180ce2bf7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6639;

    // 0x180ce2bfe: imul r8, r10
    r8 = t107;

    // 0x180ce2c02: mov rax, r10
    rax = v8844;

    // 0x180ce2c05: mul qword ptr [rbp - 0xe8]
    rax = t108;
    rdx = t109;

    // 0x180ce2c0c: add rdx, r8
    rdx = t110;

    // 0x180ce2c0f: add rax, rcx
    rax = t111;

    // 0x180ce2c12: adc rdx, rsi
    rdx = t112;

    // 0x180ce2c2f: mov r8, qword ptr [rbp - 0x70]
    r8 = v7048;

    // 0x180ce2c36: add rax, qword ptr [rbp - 0xd8]
    rax = t113;

    // 0x180ce2c47: mov rdx, r13
    rdx = v9136;

    // 0x180ce2c4a: and rdx, rcx
    rdx = t114;

    // 0x180ce2c4d: lea rsi, [r13 + 0xc]
    rsi = t115;

    // 0x180ce2c51: and rsi, rcx
    rsi = t116;

    // 0x180ce2c54: mov r10, qword ptr [rbp - 0x60]
    r10 = v7227;

    // 0x180ce2c58: imul rax, r10
    rax = t117;

    // 0x180ce2c5c: shr r13, 0x24
    r13 = t118;

    // 0x180ce2c63: adc r13d, 0
    r13 = t119;

    // 0x180ce2c67: shl r13, 0x24
    r13 = t120;

    // 0x180ce2c6b: or r13, rsi
    r13 = t121;

    // 0x180ce2c6e: sub r13, rax
    r13 = t122;

    // 0x180ce2c7b: add rdx, r13
    rdx = t123;

    // 0x180ce2c8c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7061;

    // 0x180ce2c96: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7784;

    // 0x180ce2ca8: imul rcx, r10
    rcx = t124;

    // 0x180ce2cac: add rcx, rdi
    rcx = t125;

    // 0x180ce2caf: sub rdi, rsi
    rdi = v9500;

    // 0x180ce2cb2: add rsi, r8
    rsi = v9394;

    // 0x180ce2cb5: sub r8, rax
    r8 = t126;

    // 0x180ce2cb8: sub r8, rdx
    r8 = v9546;

    // 0x180ce2cc5: add r9, r8
    r9 = t127;

    // 0x180ce2cc8: add rdx, rax
    rdx = v9434;

    // 0x180ce2cd5: add rax, rdx
    rax = t128;

    // 0x180ce2cd8: mov r14, qword ptr [rbp - 0x38]
    r14 = v8369;

    // 0x180ce2ce0: add rax, r9
    rax = v9582;

    // 0x180ce2d0c: mov r9, qword ptr [rbp - 0x50]
    r9 = v8117;

    // 0x180ce2d14: add rdx, rax
    rdx = v9635;

    // 0x180ce2d29: imul rax, r10
    rax = t129;

    // 0x180ce2d37: add rdx, rax
    rdx = t130;

    // 0x180ce2d3a: imul rdx, qword ptr [rbp - 0x58]
    rdx = v9676;

    // 0x180ce2d3f: sub rax, rdx
    rax = t131;

    // 0x180ce2d4c: add rsi, rax
    rsi = t132;

    // 0x180ce2d54: sub rax, rsi
    rax = v9688;

    // 0x180ce2d61: add rdi, rax
    rdi = t133;

    // 0x180ce2d68: sub rax, rdi
    rax = v9710;

    // 0x180ce2d75: add r8, rax
    r8 = t134;

    // 0x180ce2d7c: sub rax, r8
    rax = v9732;

    // 0x180ce2d89: add r9, rax
    r9 = t135;

    // 0x180ce2d90: sub rax, r9
    rax = v9754;

    // 0x180ce2d9d: add r10, rax
    r10 = t136;

    // 0x180ce2da4: add rcx, rdx
    rcx = t137;

    // 0x180ce2da7: add rcx, rsi
    rcx = v9798;

    // 0x180ce2daa: add rcx, rdi
    rcx = v9806;

    // 0x180ce2dad: add rcx, r8
    rcx = v9814;

    // 0x180ce2db0: add rcx, r9
    rcx = v9822;

    // 0x180ce2db3: add rcx, r10
    rcx = v9830;

    // 0x180ce2dc0: add rax, rcx
    rax = t138;

    // 0x180ce2dc3: add rax, qword ptr [rbp - 0x10]
    rax = t139;

    // 0x180ce2dce: pop rbp
    rbp = v6337;

    // 0x18039cabf: mov rsp, r12
    rsp = v8888;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = t140;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9009;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9062;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9138;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9179;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9289;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5970;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t141;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9907;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9905;

    // 0x180185aad: mov rdx, rcx
    rdx = v9905;

    // 0x180185ab4: mov r15, rdx
    r15 = v10058;

    // 0x180185abb: mov rcx, rdx
    rcx = v10058;

    // 0x180185ac5: xor r15, rdx
    r15 = v10080;

    // 0x180185acc: xor r15, rbx
    r15 = v10094;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v10183;

    // 0x180185b5a: xor r8, rax
    r8 = v10185;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v10205;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee7f = t149;
    *(uint8_t*)0x7fff001fee7e = t150;
    *(uint8_t*)0x7fff001fee7d = t151;
    *(uint8_t*)0x7fff001fee7c = t152;
    *(uint8_t*)0x7fff001fee7b = t153;
    *(uint8_t*)0x7fff001fee7a = t154;
    *(uint8_t*)0x7fff001fee79 = t155;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t170;
    *(uint8_t*)0x7fff001feec6 = t171;
    *(uint8_t*)0x7fff001feec5 = t172;
    *(uint8_t*)0x7fff001feec4 = t173;
    *(uint8_t*)0x7fff001feec3 = t174;
    *(uint8_t*)0x7fff001feec2 = t175;
    *(uint8_t*)0x7fff001feec1 = t176;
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
    *(uint8_t*)0x7fff001feee7 = t177;
    *(uint8_t*)0x7fff001feee6 = t178;
    *(uint8_t*)0x7fff001feee5 = t179;
    *(uint8_t*)0x7fff001feee4 = t180;
    *(uint8_t*)0x7fff001feee3 = t181;
    *(uint8_t*)0x7fff001feee2 = t182;
    *(uint8_t*)0x7fff001feee1 = t183;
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
    *(uint8_t*)0x7fff001feeff = t184;
    *(uint8_t*)0x7fff001feefe = t185;
    *(uint8_t*)0x7fff001feefd = t186;
    *(uint8_t*)0x7fff001feefc = t187;
    *(uint8_t*)0x7fff001feefb = t188;
    *(uint8_t*)0x7fff001feefa = t189;
    *(uint8_t*)0x7fff001feef9 = t190;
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
    *(uint8_t*)0x7fff001fef0f = t191;
    *(uint8_t*)0x7fff001fef0e = t192;
    *(uint8_t*)0x7fff001fef0d = t193;
    *(uint8_t*)0x7fff001fef0c = t194;
    *(uint8_t*)0x7fff001fef0b = t195;
    *(uint8_t*)0x7fff001fef0a = t196;
    *(uint8_t*)0x7fff001fef09 = t197;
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
    *(uint8_t*)0x7fff001fef37 = t198;
    *(uint8_t*)0x7fff001fef36 = t199;
    *(uint8_t*)0x7fff001fef35 = t200;
    *(uint8_t*)0x7fff001fef34 = t201;
    *(uint8_t*)0x7fff001fef33 = t202;
    *(uint8_t*)0x7fff001fef32 = t203;
    *(uint8_t*)0x7fff001fef31 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef7f = t212;
    *(uint8_t*)0x7fff001fef7e = t213;
    *(uint8_t*)0x7fff001fef7d = t214;
    *(uint8_t*)0x7fff001fef7c = t215;
    *(uint8_t*)0x7fff001fef7b = t216;
    *(uint8_t*)0x7fff001fef7a = t217;
    *(uint8_t*)0x7fff001fef79 = t218;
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
    *(uint8_t*)0x7fff001fefbf = t219;
    *(uint8_t*)0x7fff001fefbe = t220;
    *(uint8_t*)0x7fff001fefbd = t221;
    *(uint8_t*)0x7fff001fefbc = t222;
    *(uint8_t*)0x7fff001fefbb = t223;
    *(uint8_t*)0x7fff001fefba = t224;
    *(uint8_t*)0x7fff001fefb9 = t225;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a404c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1817540b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1817540c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bcd406: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bcd425: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfc7090c4327dac58;

    // 0x180bcd42e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2811;

    // 0x180bcd452: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2850;

    // 0x180bcd45a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180bcd474: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2920;

    // 0x180bcd478: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcd589: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcd597: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3270;

    // 0x180bcd5bc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3311;

    // 0x180bcd5ce: cmp r11, rax
    *(bytes<0>*)<sym> = 0x39b67735486121c7;

    // 0x180bcd5e1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x39b67735486121c8;

    // 0x180bcd5ea: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3365;

    // 0x180bcd685: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3478;

    // 0x180bcd6d8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd6e85f8edd55f32;

    // 0x180bcd6e8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3666;

    // 0x180bcd6f6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6515581fc19b6ba;

    // 0x180bcd73c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180bcd794: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3805;

    // 0x180bcd7f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x16895cec8d0160fa;

    // 0x180bcd807: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4006;

    // 0x180bcd8a2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4122;

    // 0x180bcd905: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x98df34087c0d59a9;

    // 0x180bcd919: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4327;

    // 0x180bcd967: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t226;
    *(uint8_t*)0x7fff001fedae = t227;
    *(uint8_t*)0x7fff001fedad = t228;
    *(uint8_t*)0x7fff001fedac = t229;
    *(uint8_t*)0x7fff001fedab = t230;
    *(uint8_t*)0x7fff001fedaa = t231;
    *(uint8_t*)0x7fff001feda9 = t232;
    *(uint64_t*)0x7fff001feda8 = v4422;

    // 0x180bcd971: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4437;

    // 0x180bcd979: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4450;

    // 0x180bcd991: mov qword ptr [r8 + rbx], rax
    *(uint64_t*)0x7fff001fed90 = v4474;

    // 0x180bcd9d4: mov qword ptr [rdx + rbx], rsi
    *(uint64_t*)0x7fff001fed90 = v4544;

    // 0x180bcd9e7: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda01: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda5a: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fed90 = v4714;

    // 0x180bcda67: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda7f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdac8: cmp edx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdade: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdb25: mov qword ptr [rax + rbx], rsi
    *(uint64_t*)0x7fff001fed90 = v5029;

    // 0x180bcdb38: mov dword ptr [rcx + rbx], edx
    *(uint32_t*)0x7fff001fed90 = 0x22e8020d;

    // 0x180bcdc5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73c51e1229d31075;

    // 0x180bcdc6d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5413;

    // 0x180bcdc78: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x180bcde38: mov qword ptr [r9], r13
    *(uint64_t*)0x7fff001fee40 = v5949;

    // 0x180bcde42: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t233;
    *(uint8_t*)0x7fff001fefbe = t234;
    *(uint8_t*)0x7fff001fefbd = t235;
    *(uint8_t*)0x7fff001fefbc = t236;
    *(uint8_t*)0x7fff001fefbb = t237;
    *(uint8_t*)0x7fff001fefba = t238;
    *(uint8_t*)0x7fff001fefb9 = t239;
    *(uint64_t*)0x7fff001fefb8 = v5970;

    // 0x180bcde9a: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6083;

    // 0x180bcdea1: mov qword ptr [r9 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v5549;

    // 0x180ce2214: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v6337;

    // 0x180ce2267: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfabfd57b38fff6c2;

    // 0x180ce2270: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180ce2287: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1cce4124778b4dcc;

    // 0x180ce2297: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1cce4124778b4dcb;

    // 0x180ce22a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6466;

    // 0x180ce22ca: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v6433;

    // 0x180ce22e7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t254;
    *(uint8_t*)0x7fff001fed7e = t255;
    *(uint8_t*)0x7fff001fed7d = t256;
    *(uint8_t*)0x7fff001fed7c = t257;
    *(uint8_t*)0x7fff001fed7b = t258;
    *(uint8_t*)0x7fff001fed7a = t259;
    *(uint8_t*)0x7fff001fed79 = t260;
    *(uint64_t*)0x7fff001fed78 = v6546;

    // 0x180ce22f3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t261;
    *(uint8_t*)0x7fff001fed76 = t262;
    *(uint8_t*)0x7fff001fed75 = t263;
    *(uint8_t*)0x7fff001fed74 = t264;
    *(uint8_t*)0x7fff001fed73 = t265;
    *(uint8_t*)0x7fff001fed72 = t266;
    *(uint8_t*)0x7fff001fed71 = t267;
    *(uint64_t*)0x7fff001fed70 = v6565;

    // 0x180ce230b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t268;
    *(uint8_t*)0x7fff001fed8e = t269;
    *(uint8_t*)0x7fff001fed8d = t270;
    *(uint8_t*)0x7fff001fed8c = t271;
    *(uint8_t*)0x7fff001fed8b = t272;
    *(uint8_t*)0x7fff001fed8a = t273;
    *(uint8_t*)0x7fff001fed89 = t274;
    *(uint64_t*)0x7fff001fed88 = v6364;

    // 0x180ce2332: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v6620;

    // 0x180ce2341: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t282;
    *(uint8_t*)0x7fff001fed56 = t283;
    *(uint8_t*)0x7fff001fed55 = t284;
    *(uint8_t*)0x7fff001fed54 = t285;
    *(uint8_t*)0x7fff001fed53 = t286;
    *(uint8_t*)0x7fff001fed52 = t287;
    *(uint8_t*)0x7fff001fed51 = t288;
    *(uint64_t*)0x7fff001fed50 = v6639;

    // 0x180ce23d2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t289;
    *(uint8_t*)0x7fff001fed5e = t290;
    *(uint8_t*)0x7fff001fed5d = t291;
    *(uint8_t*)0x7fff001fed5c = t292;
    *(uint8_t*)0x7fff001fed5b = t293;
    *(uint8_t*)0x7fff001fed5a = t294;
    *(uint8_t*)0x7fff001fed59 = t295;
    *(uint64_t*)0x7fff001fed58 = v6813;

    // 0x180ce23f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x180ce23fa: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t297;
    *(uint8_t*)0x7fff001fee2d = t297;

    // 0x180ce240b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t298;
    *(uint8_t*)0x7fff001fed86 = t299;
    *(uint8_t*)0x7fff001fed85 = t300;
    *(uint8_t*)0x7fff001fed84 = t301;
    *(uint8_t*)0x7fff001fed83 = t302;
    *(uint8_t*)0x7fff001fed82 = t303;
    *(uint8_t*)0x7fff001fed81 = t304;
    *(uint64_t*)0x7fff001fed80 = v6662;

    // 0x180ce2443: cmp r9, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x180ce244a: mov r13d, edi
    *(bytes<0>*)<sym> = t306;

    // 0x180ce244d: mov dword ptr [rbp - 0x2c], edi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t307;
    *(uint32_t*)0x7fff001fee04 = t306;

    // 0x180ce2491: cmp r9, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x180ce2498: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xbc;
    *(uint8_t*)0x7fff001fedc6 = 0x45;
    *(uint8_t*)0x7fff001fedc5 = 0x7a;
    *(uint8_t*)0x7fff001fedc4 = 0x50;
    *(uint8_t*)0x7fff001fedc3 = 0xa7;
    *(uint8_t*)0x7fff001fedc2 = 0x91;
    *(uint8_t*)0x7fff001fedc1 = 0x39;
    *(uint64_t*)0x7fff001fedc0 = v7048;

    // 0x180ce24a1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v7061;

    // 0x180ce24ad: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t309;
    *(uint8_t*)0x7fff001fed9e = t310;
    *(uint8_t*)0x7fff001fed9d = t311;
    *(uint8_t*)0x7fff001fed9c = t312;
    *(uint8_t*)0x7fff001fed9b = t313;
    *(uint8_t*)0x7fff001fed9a = t314;
    *(uint8_t*)0x7fff001fed99 = t315;
    *(uint64_t*)0x7fff001fed98 = v7074;

    // 0x180ce24bc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t316;
    *(uint8_t*)0x7fff001fed96 = t317;
    *(uint8_t*)0x7fff001fed95 = t318;
    *(uint8_t*)0x7fff001fed94 = t319;
    *(uint8_t*)0x7fff001fed93 = t320;
    *(uint8_t*)0x7fff001fed92 = t321;
    *(uint8_t*)0x7fff001fed91 = t322;
    *(uint64_t*)0x7fff001fed90 = v7087;

    // 0x180ce24dd: mov eax, edi
    *(bytes<0>*)<sym> = t323;

    // 0x180ce24df: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = t324;
    *(uint32_t*)0x7fff001fee08 = t323;

    // 0x180ce253d: movzx ecx, dl
    *(bytes<0>*)<sym> = t325;
    *(bytes<0>*)<sym> = t326;

    // 0x180ce2540: and ecx, eax
    *(bytes<0>*)<sym> = t327;

    // 0x180ce2542: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t328;
    *(uint8_t*)0x7fff001fedd6 = t329;
    *(uint8_t*)0x7fff001fedd5 = t330;
    *(uint8_t*)0x7fff001fedd4 = t331;
    *(uint8_t*)0x7fff001fedd3 = t332;
    *(uint8_t*)0x7fff001fedd2 = t333;
    *(uint8_t*)0x7fff001fedd1 = t334;
    *(uint64_t*)0x7fff001fedd0 = v7227;

    // 0x180ce2550: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x180ce2555: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x180ce2561: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7278;

    // 0x180ce2583: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfa5bafcbb9c9df80;

    // 0x180ce2589: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ce25c7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0ab84fda2e61ea0;

    // 0x180ce25ce: mov dword ptr [rbp - 0x20], edi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180ce25de: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7173;

    // 0x180ce261b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4bd5df0338696421;

    // 0x180ce2624: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180ce265c: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v6327;

    // 0x180ce2676: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7627;

    // 0x180ce26f6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7784;

    // 0x180ce270e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x498fbcb0f1ec4370;

    // 0x180ce2714: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ce2753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6310535d6a0fd2b2;

    // 0x180ce279d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7210c1ddf2a46dee;

    // 0x180ce27a6: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180ce27d8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x2c;
    *(uint8_t*)0x7fff001feda6 = 0xa5;
    *(uint8_t*)0x7fff001feda5 = 0x34;
    *(uint8_t*)0x7fff001feda4 = 0x4b;
    *(uint8_t*)0x7fff001feda3 = 0xf7;
    *(uint8_t*)0x7fff001feda2 = 0x63;
    *(uint8_t*)0x7fff001feda1 = 0x5f;
    *(uint64_t*)0x7fff001feda0 = v8056;

    // 0x180ce27e8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7801;

    // 0x180ce2801: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8117;

    // 0x180ce2819: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x8f;
    *(uint8_t*)0x7fff001fedbe = 0x26;
    *(uint8_t*)0x7fff001fedbd = 0xe4;
    *(uint8_t*)0x7fff001fedbc = 0x2d;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0x4;
    *(uint8_t*)0x7fff001fedb9 = 0xa8;
    *(uint64_t*)0x7fff001fedb8 = v7761;

    // 0x180ce281d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe93ca0aac8d93bfc;

    // 0x180ce28d6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8369;

    // 0x180ce2938: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bd8f79e1cd4680c;

    // 0x180ce29b0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v8645;

    // 0x180ce2a02: mov eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t323;

    // 0x180ce2a08: movzx eax, al
    *(bytes<0>*)<sym> = t342;
    *(bytes<0>*)<sym> = t343;

    // 0x180ce2a0b: mov edi, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t306;

    // 0x180ce2a0e: and edi, eax
    *(bytes<0>*)<sym> = t344;

    // 0x180ce2a10: or edi, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x180ce2a5e: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t346;
    *(uint8_t*)0x7fff001fee46 = t347;
    *(uint8_t*)0x7fff001fee45 = t348;
    *(uint8_t*)0x7fff001fee44 = t349;
    *(uint8_t*)0x7fff001fee43 = t350;
    *(uint8_t*)0x7fff001fee42 = t351;
    *(uint8_t*)0x7fff001fee41 = t352;
    *(uint64_t*)0x7fff001fee40 = v8653;

    // 0x180ce2a62: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t353;
    *(uint8_t*)0x7fff001feeae = t354;
    *(uint8_t*)0x7fff001feead = t355;
    *(uint8_t*)0x7fff001feeac = t356;
    *(uint8_t*)0x7fff001feeab = t357;
    *(uint8_t*)0x7fff001feeaa = t358;
    *(uint8_t*)0x7fff001feea9 = t359;
    *(uint64_t*)0x7fff001feea8 = v8872;

    // 0x180ce2a67: mov qword ptr [r12 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = t360;
    *(uint8_t*)0x7fff001feeb6 = t361;
    *(uint8_t*)0x7fff001feeb5 = t362;
    *(uint8_t*)0x7fff001feeb4 = t363;
    *(uint8_t*)0x7fff001feeb3 = t364;
    *(uint8_t*)0x7fff001feeb2 = t365;
    *(uint8_t*)0x7fff001feeb1 = t366;
    *(uint64_t*)0x7fff001feeb0 = v8880;

    // 0x180ce2abf: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9009;

    // 0x180ce2aef: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9062;

    // 0x180ce2b34: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
    *(uint64_t*)0x7fff001fef60 = v9138;

    // 0x180ce2b66: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t374;
    *(uint8_t*)0x7fff001fef7e = t375;
    *(uint8_t*)0x7fff001fef7d = t376;
    *(uint8_t*)0x7fff001fef7c = t377;
    *(uint8_t*)0x7fff001fef7b = t378;
    *(uint8_t*)0x7fff001fef7a = t379;
    *(uint8_t*)0x7fff001fef79 = t380;
    *(uint64_t*)0x7fff001fef78 = v9179;

    // 0x180ce2bcb: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9289;

    // 0x180ce2c15: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t381;
    *(uint8_t*)0x7fff001fefc6 = t382;
    *(uint8_t*)0x7fff001fefc5 = t383;
    *(uint8_t*)0x7fff001fefc4 = t384;
    *(uint8_t*)0x7fff001fefc3 = t385;
    *(uint8_t*)0x7fff001fefc2 = t386;
    *(uint8_t*)0x7fff001fefc1 = t387;
    *(uint64_t*)0x7fff001fefc0 = v9354;

    // 0x180ce2c1d: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t388;
    *(uint8_t*)0x7fff001fefce = t389;
    *(uint8_t*)0x7fff001fefcd = t390;
    *(uint8_t*)0x7fff001fefcc = t391;
    *(uint8_t*)0x7fff001fefcb = t392;
    *(uint8_t*)0x7fff001fefca = t393;
    *(uint8_t*)0x7fff001fefc9 = t394;
    *(uint64_t*)0x7fff001fefc8 = v9362;

    // 0x180ce2c60: cmp rsi, rdx
    *(bytes<0>*)<sym> = t395;

    // 0x180ce2c63: adc r13d, 0
    *(bytes<0>*)<sym> = t396;

    // 0x180ce2ce3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t397;
    *(uint8_t*)0x7fff001fefde = t398;
    *(uint8_t*)0x7fff001fefdd = t399;
    *(uint8_t*)0x7fff001fefdc = t400;
    *(uint8_t*)0x7fff001fefdb = t401;
    *(uint8_t*)0x7fff001fefda = t402;
    *(uint8_t*)0x7fff001fefd9 = t403;
    *(uint64_t*)0x7fff001fefd8 = v9596;

    // 0x180ce2d17: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9649;

    // 0x18039cac2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x18039cac7;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    *(bytes<0>*)<sym> = t404;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t405;

    // 0x18039cacf: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x18039cad4;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t406;
    *(uint8_t*)0x7fff001feff6 = t407;
    *(uint8_t*)0x7fff001feff5 = t408;
    *(uint8_t*)0x7fff001feff4 = t409;
    *(uint8_t*)0x7fff001feff3 = t410;
    *(uint8_t*)0x7fff001feff2 = t411;
    *(uint8_t*)0x7fff001feff1 = t412;
    *(uint64_t*)0x7fff001feff0 = v9913;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t413;
    *(uint8_t*)0x7fff001fefee = t414;
    *(uint8_t*)0x7fff001fefed = t415;
    *(uint8_t*)0x7fff001fefec = t416;
    *(uint8_t*)0x7fff001fefeb = t417;
    *(uint8_t*)0x7fff001fefea = t418;
    *(uint8_t*)0x7fff001fefe9 = t419;
    *(uint64_t*)0x7fff001fefe8 = v9917;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9927;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t420;
    *(uint8_t*)0x7fff001fefde = t421;
    *(uint8_t*)0x7fff001fefdd = t422;
    *(uint8_t*)0x7fff001fefdc = t423;
    *(uint8_t*)0x7fff001fefdb = t424;
    *(uint8_t*)0x7fff001fefda = t425;
    *(uint8_t*)0x7fff001fefd9 = t426;
    *(uint64_t*)0x7fff001fefd8 = v9933;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t427;
    *(uint8_t*)0x7fff001fefd6 = t428;
    *(uint8_t*)0x7fff001fefd5 = t429;
    *(uint8_t*)0x7fff001fefd4 = t430;
    *(uint8_t*)0x7fff001fefd3 = t431;
    *(uint8_t*)0x7fff001fefd2 = t432;
    *(uint8_t*)0x7fff001fefd1 = t433;
    *(uint64_t*)0x7fff001fefd0 = v9890;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t434;
    *(uint8_t*)0x7fff001fefce = t435;
    *(uint8_t*)0x7fff001fefcd = t436;
    *(uint8_t*)0x7fff001fefcc = t437;
    *(uint8_t*)0x7fff001fefcb = t438;
    *(uint8_t*)0x7fff001fefca = t439;
    *(uint8_t*)0x7fff001fefc9 = t440;
    *(uint64_t*)0x7fff001fefc8 = v9925;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47e04ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
