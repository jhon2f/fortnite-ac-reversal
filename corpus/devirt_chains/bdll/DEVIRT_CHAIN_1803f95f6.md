# Devirtualized pseudocode — chain bdll_1803f95f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f95f6` |
| seed | `0x54965bf5e08dbce6` |
| insns_emulated | `961` |
| expected_insns | `869` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 1194 |
| stmts after lifting | 2043 |
| constant-only writes before fold | 1244 |
| constant-only writes after fold  | 1244 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 622 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2818)
    t2 = (v3098 + v3167)
    t3 = (v3100 + v3167)
    t4 = (v3102 + v3226)
    t5 = (v3460 - v3462)
    t6 = (v4048 - v4050)
    t7 = (v4052 - v4079)
    t8 = (v4094 + v4086)
    t9 = (v4130 - v4106)
   t10 = (v4146 + v4138)
   t11 = (v4096 - v4106)
   t12 = (v4079 + v4050)
   t13 = (v4164 + v4106)
   t14 = (v4156 - v4180)
   t15 = (v4172 + v4180)
   t16 = (v4192 + v4200)
   t17 = (v5601 ^ v5597)
   t18 = (v5603 * v5597)
   t19 = (v5614 >> 0x3c)
   t20 = (v5623 >> 0x20)
   t21 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t22 = (v5632 ^ v5610)
   t23 = (v5649 * v5597)
   t24 = (v5662 ^ v5660)
   t25 = (v5664 * v5660)
   t26 = (v5675 >> 0x3c)
   t27 = (v5684 >> 0x20)
   t28 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t29 = (v5693 ^ v5671)
   t30 = (v5700 * v5660)
   t31 = (v5656 ^ v5707)
   t32 = (v5720 ^ v5718)
   t33 = (v5722 * v5718)
   t34 = (v5733 >> 0x3c)
   t35 = (v5742 >> 0x20)
   t36 = (v5744 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
   t37 = (v5758 ^ v5711)
   t38 = (v5751 ^ v5729)
   t39 = (v5767 * v5718)
   t40 = (v5774 ^ v5707)
   t41 = (v5785 ^ v5778)
   t42 = (v5787 | v5760)
   t43 = (v5803 ^ v5801)
   t44 = (v5805 * v5801)
   t45 = (v5816 >> 0x3c)
   t46 = (v5825 >> 0x20)
   t47 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
   t48 = (v5834 ^ v5812)
   t49 = (v5841 * v5801)
   t50 = (v5848 ^ v5707)
   t51 = (v5859 ^ v5852)
   t52 = (v5861 | v5794)
   t53 = concat(0x0, ((v5934 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5944)
   t55 = (v5599 ^ v5952)
   t56 = (v5954 * v5952)
   t57 = (v5965 >> 0x3c)
   t58 = (v5974 >> 0x20)
   t59 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
   t60 = (v5983 ^ v5961)
   t61 = (v5990 * v5952)
   t62 = (v5997 ^ v5707)
   t63 = (v6001 - v5189)
   t64 = (v6008 - v5595)
   t65 = (v6024 - v5918)
   t66 = (v6040 + v6032)
   t67 = (v6042 * v5945)
   t68 = (v6068 + v6076)
   t69 = (v5940 - v6116)
   t70 = concat(extract<63:8>(v6080), 0x0)
   t71 = concat(extract<63:8>(v5707), 0x1)
   t72 = (v6340 * v5945)
   t73 = (v5945 | v6313)
   t74 = concat(extract<63:8>(v5707), 0x0)
   t75 = (v6384 | v6243)
   t76 = (v6409 + v6116)
   t77 = (v6421 - v6413)
   t78 = (v6435 - v6413)
   t79 = (v6453 * v6363)
   t80 = (v6461 + v6445)
   t81 = (v6509 - v2805)
   t82 = (v6540 - v6536)
   t83 = (v6534 - v6536)
   t84 = (v6536 + v6501)
   t85 = (v6562 * v6363)
   t86 = (v6578 + v6586)
   t87 = (v6683 - v6669)
   t88 = (v6685 - v6709)
   t89 = (v6743 * v6363)
   t90 = (v6751 + v6759)
   t91 = (v6782 - v6618)
   t92 = (v6784 - v6611)
   t93 = (v6802 + v6800)
   t94 = (v6804 * v6812)
   t95 = (v6624 + v6819)
   t96 = (v6842 + v2805)
   t97 = (v6861 - v6844)
   t98 = (v6854 - v6844)
   t99 = (v6899 + v6891)
  t100 = (v6901 * v6363)
  t101 = (v6909 + v6883)
  t102 = (v6932 + v2818)
  t103 = (v6934 * v6812)
  t104 = (v6942 + v6501)
  t105 = (v7000 * v6985)
  t106 = (v7020 + v7008)
  t107 = (v7158 + v6348)
  t108 = (v7174 + v7166)
  t109 = (v7176 + v6080)
  t110 = (v7340 * v7338)
  t111 = (v7346 >> 0x20)
  t112 = (v7355 >> 0x3c)
  t113 = (v7348 >> (zext<64>(extract<7:0>(v7357)) & 0x3f))
  t114 = (v7364 ^ v7342)
  t115 = (v7371 * v7338)
  t116 = (v7378 ^ v7336)
  t117 = (v7389 * v7382)
  t118 = (v7395 ^ v7391)
  t119 = (v7382 * v7412)
  t120 = (v7418 ^ v7414)
  t121 = (v7437 * v7334)
  t122 = extract<127:64>((zext<?>(v7437) * zext<?>(v7334)))
  t123 = extract<63:0>(bvudiv(concat(v7440, v7439), zext<?>(v7226)))
  t124 = extract<63:0>(bvurem(concat(v7440, v7439), zext<?>(v7226)))
  t125 = extract<63:56>(v2059)
  t126 = extract<55:48>(v2059)
  t127 = extract<47:40>(v2059)
  t128 = extract<39:32>(v2059)
  t129 = extract<31:24>(v2059)
  t130 = extract<23:16>(v2059)
  t131 = extract<15:8>(v2059)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2048)
  t147 = extract<55:48>(v2048)
  t148 = extract<47:40>(v2048)
  t149 = extract<39:32>(v2048)
  t150 = extract<31:24>(v2048)
  t151 = extract<23:16>(v2048)
  t152 = extract<15:8>(v2048)
  t153 = extract<63:56>(v2049)
  t154 = extract<55:48>(v2049)
  t155 = extract<47:40>(v2049)
  t156 = extract<39:32>(v2049)
  t157 = extract<31:24>(v2049)
  t158 = extract<23:16>(v2049)
  t159 = extract<15:8>(v2049)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2051)
  t175 = extract<55:48>(v2051)
  t176 = extract<47:40>(v2051)
  t177 = extract<39:32>(v2051)
  t178 = extract<31:24>(v2051)
  t179 = extract<23:16>(v2051)
  t180 = extract<15:8>(v2051)
  t181 = extract<63:56>(v2247)
  t182 = extract<55:48>(v2247)
  t183 = extract<47:40>(v2247)
  t184 = extract<39:32>(v2247)
  t185 = extract<31:24>(v2247)
  t186 = extract<23:16>(v2247)
  t187 = extract<15:8>(v2247)
  t188 = extract<63:56>(v2058)
  t189 = extract<55:48>(v2058)
  t190 = extract<47:40>(v2058)
  t191 = extract<39:32>(v2058)
  t192 = extract<31:24>(v2058)
  t193 = extract<23:16>(v2058)
  t194 = extract<15:8>(v2058)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2057)
  t203 = extract<55:48>(v2057)
  t204 = extract<47:40>(v2057)
  t205 = extract<39:32>(v2057)
  t206 = extract<31:24>(v2057)
  t207 = extract<23:16>(v2057)
  t208 = extract<15:8>(v2057)
  t209 = extract<63:56>(v2805)
  t210 = extract<55:48>(v2805)
  t211 = extract<47:40>(v2805)
  t212 = extract<39:32>(v2805)
  t213 = extract<31:24>(v2805)
  t214 = extract<23:16>(v2805)
  t215 = extract<15:8>(v2805)
  t216 = extract<63:56>(v2818)
  t217 = extract<55:48>(v2818)
  t218 = extract<47:40>(v2818)
  t219 = extract<39:32>(v2818)
  t220 = extract<31:24>(v2818)
  t221 = extract<23:16>(v2818)
  t222 = extract<15:8>(v2818)
  t223 = extract<63:56>(v2959)
  t224 = extract<55:48>(v2959)
  t225 = extract<47:40>(v2959)
  t226 = extract<39:32>(v2959)
  t227 = extract<31:24>(v2959)
  t228 = extract<23:16>(v2959)
  t229 = extract<15:8>(v2959)
  t230 = extract<63:56>(v3007)
  t231 = extract<55:48>(v3007)
  t232 = extract<47:40>(v3007)
  t233 = extract<39:32>(v3007)
  t234 = extract<31:24>(v3007)
  t235 = extract<23:16>(v3007)
  t236 = extract<15:8>(v3007)
  t237 = extract<63:56>(v3020)
  t238 = extract<55:48>(v3020)
  t239 = extract<47:40>(v3020)
  t240 = extract<39:32>(v3020)
  t241 = extract<31:24>(v3020)
  t242 = extract<23:16>(v3020)
  t243 = extract<15:8>(v3020)
  t244 = extract<63:56>(v3046)
  t245 = extract<55:48>(v3046)
  t246 = extract<47:40>(v3046)
  t247 = extract<39:32>(v3046)
  t248 = extract<31:24>(v3046)
  t249 = extract<23:16>(v3046)
  t250 = extract<15:8>(v3046)
  t251 = extract<63:56>(v3059)
  t252 = extract<55:48>(v3059)
  t253 = extract<47:40>(v3059)
  t254 = extract<39:32>(v3059)
  t255 = extract<31:24>(v3059)
  t256 = extract<23:16>(v3059)
  t257 = extract<15:8>(v3059)
  t258 = extract<63:56>(v3085)
  t259 = extract<55:48>(v3085)
  t260 = extract<47:40>(v3085)
  t261 = extract<39:32>(v3085)
  t262 = extract<31:24>(v3085)
  t263 = extract<23:16>(v3085)
  t264 = extract<15:8>(v3085)
  t265 = extract<63:56>(v3186)
  t266 = extract<55:48>(v3186)
  t267 = extract<47:40>(v3186)
  t268 = extract<39:32>(v3186)
  t269 = extract<31:24>(v3186)
  t270 = extract<23:16>(v3186)
  t271 = extract<15:8>(v3186)
  t272 = extract<63:56>(v3205)
  t273 = extract<55:48>(v3205)
  t274 = extract<47:40>(v3205)
  t275 = extract<39:32>(v3205)
  t276 = extract<31:24>(v3205)
  t277 = extract<23:16>(v3205)
  t278 = extract<15:8>(v3205)
  t279 = extract<63:56>(v3245)
  t280 = extract<55:48>(v3245)
  t281 = extract<47:40>(v3245)
  t282 = extract<39:32>(v3245)
  t283 = extract<31:24>(v3245)
  t284 = extract<23:16>(v3245)
  t285 = extract<15:8>(v3245)
  t286 = extract<63:56>(v4062)
  t287 = extract<55:48>(v4062)
  t288 = extract<47:40>(v4062)
  t289 = extract<39:32>(v4062)
  t290 = extract<31:24>(v4062)
  t291 = extract<23:16>(v4062)
  t292 = extract<15:8>(v4062)
  t293 = extract<63:56>(v4204)
  t294 = extract<55:48>(v4204)
  t295 = extract<47:40>(v4204)
  t296 = extract<39:32>(v4204)
  t297 = extract<31:24>(v4204)
  t298 = extract<23:16>(v4204)
  t299 = extract<15:8>(v4204)
  t300 = (extract<31:0>(v5942) & 0x1)
  t301 = extract<63:56>(v6080)
  t302 = extract<55:48>(v6080)
  t303 = extract<47:40>(v6080)
  t304 = extract<39:32>(v6080)
  t305 = extract<31:24>(v6080)
  t306 = extract<23:16>(v6080)
  t307 = extract<15:8>(v6080)
  t308 = extract<63:56>(v6348)
  t309 = extract<55:48>(v6348)
  t310 = extract<47:40>(v6348)
  t311 = extract<39:32>(v6348)
  t312 = extract<31:24>(v6348)
  t313 = extract<23:16>(v6348)
  t314 = extract<15:8>(v6348)
  t315 = extract<63:56>(v6088)
  t316 = extract<55:48>(v6088)
  t317 = extract<47:40>(v6088)
  t318 = extract<39:32>(v6088)
  t319 = extract<31:24>(v6088)
  t320 = extract<23:16>(v6088)
  t321 = extract<15:8>(v6088)
  t322 = extract<63:56>(v6465)
  t323 = extract<55:48>(v6465)
  t324 = extract<47:40>(v6465)
  t325 = extract<39:32>(v6465)
  t326 = extract<31:24>(v6465)
  t327 = extract<23:16>(v6465)
  t328 = extract<15:8>(v6465)
  t329 = extract<63:56>(v6519)
  t330 = extract<55:48>(v6519)
  t331 = extract<47:40>(v6519)
  t332 = extract<39:32>(v6519)
  t333 = extract<31:24>(v6519)
  t334 = extract<23:16>(v6519)
  t335 = extract<15:8>(v6519)
  t336 = extract<63:56>(v6590)
  t337 = extract<55:48>(v6590)
  t338 = extract<47:40>(v6590)
  t339 = extract<39:32>(v6590)
  t340 = extract<31:24>(v6590)
  t341 = extract<23:16>(v6590)
  t342 = extract<15:8>(v6590)
  t343 = extract<63:56>(v6763)
  t344 = extract<55:48>(v6763)
  t345 = extract<47:40>(v6763)
  t346 = extract<39:32>(v6763)
  t347 = extract<31:24>(v6763)
  t348 = extract<23:16>(v6763)
  t349 = extract<15:8>(v6763)
  t350 = extract<63:56>(v6823)
  t351 = extract<55:48>(v6823)
  t352 = extract<47:40>(v6823)
  t353 = extract<39:32>(v6823)
  t354 = extract<31:24>(v6823)
  t355 = extract<23:16>(v6823)
  t356 = extract<15:8>(v6823)
  t357 = extract<63:56>(v6913)
  t358 = extract<55:48>(v6913)
  t359 = extract<47:40>(v6913)
  t360 = extract<39:32>(v6913)
  t361 = extract<31:24>(v6913)
  t362 = extract<23:16>(v6913)
  t363 = extract<15:8>(v6913)
  t364 = extract<63:56>(v6946)
  t365 = extract<55:48>(v6946)
  t366 = extract<47:40>(v6946)
  t367 = extract<39:32>(v6946)
  t368 = extract<31:24>(v6946)
  t369 = extract<23:16>(v6946)
  t370 = extract<15:8>(v6946)
  t371 = extract<63:56>(v7028)
  t372 = extract<55:48>(v7028)
  t373 = extract<47:40>(v7028)
  t374 = extract<39:32>(v7028)
  t375 = extract<31:24>(v7028)
  t376 = extract<23:16>(v7028)
  t377 = extract<15:8>(v7028)
  t378 = extract<63:56>(v7262)
  t379 = extract<55:48>(v7262)
  t380 = extract<47:40>(v7262)
  t381 = extract<39:32>(v7262)
  t382 = extract<31:24>(v7262)
  t383 = extract<23:16>(v7262)
  t384 = extract<15:8>(v7262)
  t385 = extract<63:56>(v7220)
  t386 = extract<55:48>(v7220)
  t387 = extract<47:40>(v7220)
  t388 = extract<39:32>(v7220)
  t389 = extract<31:24>(v7220)
  t390 = extract<23:16>(v7220)
  t391 = extract<15:8>(v7220)
  t392 = extract<63:56>(v7254)
  t393 = extract<55:48>(v7254)
  t394 = extract<47:40>(v7254)
  t395 = extract<39:32>(v7254)
  t396 = extract<31:24>(v7254)
  t397 = extract<23:16>(v7254)
  t398 = extract<15:8>(v7254)
  t399 = (v7248 & v7397)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c41ca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814b5c88: mov rbp, rsp
    rbp = v2770;

    // 0x1814b5c92: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814b5c9d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1814b5ca9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1814b5cb1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1814b5cbd: sub rax, rdx
    rax = t1;

    // 0x1814b5d03: mov r10, r8
    r10 = v2904;

    // 0x1814b5d2f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b5d46: or rcx, rsi
    rcx = v2860;

    // 0x1814b5d4d: imul rax, rcx
    rax = v2824;

    // 0x1814b5d51: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1814b5d56: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1814b5d65: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1814b5d71: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1814b5d80: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814b5d8f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b5d9e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1814b5daa: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1814b5db6: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x1814b5dbe: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1814b5dc3: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1814b5dd9: mov rdx, r14
    rdx = v3104;

    // 0x1814b5e00: mov r13, r9
    r13 = v2820;

    // 0x1814b5e21: add r10, rcx
    r10 = t2;

    // 0x1814b5e2b: add r8, rcx
    r8 = t3;

    // 0x1814b5e49: add rsi, rcx
    rsi = t4;

    // 0x1814b5e53: mov rcx, r14
    rcx = v3104;

    // 0x1814b5e64: or rcx, rdi
    rcx = v3119;

    // 0x1814b5e91: mov r8, r11
    r8 = v3005;

    // 0x1814b5ea4: mov r10, qword ptr [rbp - 0x30]
    r10 = v2936;

    // 0x1814b5ea8: imul r9, r10
    r9 = v3331;

    // 0x1814b5eb3: mov rdx, rax
    rdx = v3373;

    // 0x1814b5eb9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2983;

    // 0x1814b5ebd: imul rdx, rsi
    rdx = v3377;

    // 0x1814b5efc: imul rdi, r10
    rdi = v3430;

    // 0x1814b5f03: mov rcx, rax
    rcx = v3373;

    // 0x1814b5f06: mov r11, qword ptr [rbp - 0x88]
    r11 = v3007;

    // 0x1814b5f0d: sub rcx, r11
    rcx = t5;

    // 0x1814b5f10: imul rcx, rsi
    rcx = v3464;

    // 0x1814b5f25: mov rdi, rax
    rdi = v3373;

    // 0x1814b5f3b: mov rdi, rdx
    rdi = v3516;

    // 0x1814b5f3e: mov r15, qword ptr [rbp - 0x20]
    r15 = v2904;

    // 0x1814b5f42: imul rdi, r15
    rdi = v3524;

    // 0x1814b5f73: imul r11, r10
    r11 = v3559;

    // 0x1814b5f7d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2860;

    // 0x1814b5f81: imul rdx, r11
    rdx = v3606;

    // 0x1814b5fb3: mov rdx, rsi
    rdx = v3666;

    // 0x1814b5fb6: imul rdx, r10
    rdx = v3685;

    // 0x1814b6009: imul r9, r15
    r9 = v3761;

    // 0x1814b602d: imul rdx, r10
    rdx = v3800;

    // 0x1814b6031: mov rbx, r10
    rbx = v3359;

    // 0x1814b605a: mov r10, r11
    r10 = v3622;

    // 0x1814b605d: imul rdi, r11
    rdi = v3841;

    // 0x1814b6071: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3072;

    // 0x1814b60bd: mov rdx, rsi
    rdx = v3900;

    // 0x1814b60c7: mov r11, rsi
    r11 = v3900;

    // 0x1814b60ca: imul r11, r15
    r11 = v3980;

    // 0x1814b60ce: mov rcx, rdi
    rcx = v3927;

    // 0x1814b60d4: imul rcx, rbx
    rcx = v3988;

    // 0x1814b60d8: mov rax, rbx
    rax = v3812;

    // 0x1814b60e4: add r11, rcx
    r11 = v3996;

    // 0x1814b60e7: imul rdx, r10
    rdx = v4010;

    // 0x1814b60f2: mov rdx, rsi
    rdx = v4046;

    // 0x1814b60f5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3085;

    // 0x1814b60f9: sub rdx, rbx
    rdx = t6;

    // 0x1814b60fc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2983;

    // 0x1814b6100: imul rcx, rdx
    rcx = v4052;

    // 0x1814b6115: sub rdx, r8
    rdx = t7;

    // 0x1814b6122: add rcx, rdx
    rcx = t8;

    // 0x1814b6125: mov rdx, rcx
    rdx = v4096;

    // 0x1814b6128: imul rdx, r15
    rdx = v4104;

    // 0x1814b6143: sub rdi, rdx
    rdi = t9;

    // 0x1814b6150: add r15, rdi
    r15 = t10;

    // 0x1814b6153: sub rcx, rdx
    rcx = t11;

    // 0x1814b6156: add r8, rbx
    r8 = t12;

    // 0x1814b6159: add r8, rdx
    r8 = t13;

    // 0x1814b615c: imul r15, rax
    r15 = v4148;

    // 0x1814b6160: sub rcx, r15
    rcx = t14;

    // 0x1814b6163: add r8, r15
    r8 = t15;

    // 0x1814b6166: imul rcx, r10
    rcx = v4184;

    // 0x1814b616a: add r8, rcx
    r8 = t16;

    // 0x1814b617e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3339;

    // 0x1814b6195: mov rsi, rax
    rsi = v4252;

    // 0x1814b61a2: mov rdi, r14
    rdi = v3104;

    // 0x1814b61a5: xor rdi, rdx
    rdi = v4262;

    // 0x1814b61ac: mov rcx, rdi
    rcx = v4273;

    // 0x1814b61b3: mov rax, rdi
    rax = v4273;

    // 0x1814b61d1: mov r12, r14
    r12 = v3104;

    // 0x1814b61d4: xor r12, r15
    r12 = v4309;

    // 0x1814b61db: mov rcx, r12
    rcx = v4331;

    // 0x1814b61e2: mov rdi, r12
    rdi = v4331;

    // 0x1814b6201: mov r15, r14
    r15 = v3104;

    // 0x1814b6204: xor r15, rdx
    r15 = v4375;

    // 0x1814b620b: mov rcx, r15
    rcx = v4386;

    // 0x1814b6212: mov r12, r15
    r12 = v4386;

    // 0x1814b623d: mov r12, r14
    r12 = v3104;

    // 0x1814b6240: xor r12, rdx
    r12 = v4442;

    // 0x1814b6247: mov rcx, r12
    rcx = v4453;

    // 0x1814b624e: mov r13, r12
    r13 = v4453;

    // 0x1814b626f: imul rsi, r10
    rsi = v4260;

    // 0x1814b62a2: xor r14, r15
    r14 = v4568;

    // 0x1814b62a9: mov rcx, r14
    rcx = v4577;

    // 0x1814b62b0: mov r13, r14
    r13 = v4577;

    // 0x1814b62e4: mov rsi, rcx
    rsi = v4654;

    // 0x1814b62f1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3072;

    // 0x1814b62f5: mov rdi, rbx
    rdi = v4660;

    // 0x1814b62f8: xor rdi, r13
    rdi = v4658;

    // 0x1814b62ff: mov rcx, rdi
    rcx = v4671;

    // 0x1814b6306: mov rax, rdi
    rax = v4671;

    // 0x1814b6310: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4062;

    // 0x1814b6314: mov r8, qword ptr [rbp - 0x28]
    r8 = v3085;

    // 0x1814b6318: mov r10, qword ptr [rcx + r8]
    r10 = v3712;

    // 0x1814b631f: mov r8, rsi
    r8 = v4706;

    // 0x1814b6333: mov r9, rbx
    r9 = v4660;

    // 0x1814b6336: xor r9, rdi
    r9 = v4733;

    // 0x1814b633d: mov rcx, r9
    rcx = v4744;

    // 0x1814b6344: mov rsi, r9
    rsi = v4744;

    // 0x1814b6366: mov r9, rbx
    r9 = v4660;

    // 0x1814b6369: xor r9, rdi
    r9 = v4795;

    // 0x1814b6370: mov rcx, r9
    rcx = v4806;

    // 0x1814b6377: mov r11, r9
    r11 = v4806;

    // 0x1814b638e: mov r15, rcx
    r15 = v4837;

    // 0x1814b63b4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3144;

    // 0x1814b63be: mov r8, qword ptr [rbp - 0x20]
    r8 = v2904;

    // 0x1814b63d3: sub rsi, rdx
    rsi = v4923;

    // 0x1814b63d6: imul rsi, rcx
    rsi = v4925;

    // 0x1814b63da: mov rcx, r15
    rcx = v4844;

    // 0x1814b63ee: mov r11, rbx
    r11 = v4660;

    // 0x1814b63f1: xor r11, r9
    r11 = v4948;

    // 0x1814b63f8: mov rcx, r11
    rcx = v4959;

    // 0x1814b63ff: mov r15, r11
    r15 = v4959;

    // 0x1814b6406: shr r15, cl
    r15 = v4974;

    // 0x1814b6410: mov rcx, r8
    rcx = v4903;

    // 0x1814b6438: mov r8, rdi
    r8 = v5041;

    // 0x1814b6449: mov r11, rbx
    r11 = v4660;

    // 0x1814b644c: xor r11, rdi
    r11 = v5061;

    // 0x1814b6453: mov rcx, r11
    rcx = v5072;

    // 0x1814b645a: mov r9, r11
    r9 = v5072;

    // 0x1814b646e: add rsi, rdx
    rsi = v4933;

    // 0x1814b648f: mov r8, r10
    r8 = v4704;

    // 0x1814b6499: mov rcx, r8
    rcx = v5160;

    // 0x1814b64a0: mov rdx, r8
    rdx = v5160;

    // 0x1814b64aa: add r11, rsi
    r11 = v5119;

    // 0x1814b64be: mov r8, r10
    r8 = v4704;

    // 0x1814b64c8: mov rcx, r8
    rcx = v5219;

    // 0x1814b64cf: mov rsi, r8
    rsi = v5219;

    // 0x1814b64f0: mov rdx, r10
    rdx = v4704;

    // 0x1814b64fa: mov rcx, rdx
    rcx = v5284;

    // 0x1814b6501: mov r8, rdx
    r8 = v5284;

    // 0x1814b6525: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2936;

    // 0x1814b6544: imul rdx, rax
    rdx = v5353;

    // 0x1814b6559: mov r9, r10
    r9 = v4704;

    // 0x1814b655c: mov r15, r10
    r15 = v4704;

    // 0x1814b656a: mov rcx, r9
    rcx = v5411;

    // 0x1814b6571: mov r10, r9
    r10 = v5411;

    // 0x1814b659a: mov r10, rax
    r10 = v5482;

    // 0x1814b65a7: mov r9, r15
    r9 = v5391;

    // 0x1814b65b1: mov rcx, r9
    rcx = v5497;

    // 0x1814b65b8: mov rax, r9
    rax = v5497;

    // 0x1814b65c9: mov r13, r10
    r13 = v5528;

    // 0x1814b65de: mov r8, rax
    r8 = v5559;

    // 0x1814b65e7: mov r10, rdx
    r10 = v5374;

    // 0x1814b65f4: mov r15, qword ptr [rbp - 0x78]
    r15 = v3020;

    // 0x1814b65f8: mov rbx, r15
    rbx = v5599;

    // 0x1814b65fb: xor rbx, r9
    rbx = t17;

    // 0x1814b65fe: imul rbx, r9
    rbx = t18;

    // 0x1814b6602: mov rcx, rbx
    rcx = v5610;

    // 0x1814b6605: shr rcx, 0x3c
    rcx = t19;

    // 0x1814b6609: mov rdi, rbx
    rdi = v5610;

    // 0x1814b660c: shr rdi, 0x20
    rdi = t20;

    // 0x1814b6610: shr rdi, cl
    rdi = t21;

    // 0x1814b6620: xor rdi, rbx
    rdi = t22;

    // 0x1814b6623: imul rdi, r9
    rdi = t23;

    // 0x1814b6631: mov rbx, r15
    rbx = v5599;

    // 0x1814b6634: xor rbx, r8
    rbx = t24;

    // 0x1814b6637: imul rbx, r8
    rbx = t25;

    // 0x1814b663b: mov rcx, rbx
    rcx = v5671;

    // 0x1814b663e: shr rcx, 0x3c
    rcx = t26;

    // 0x1814b6642: mov r9, rbx
    r9 = v5671;

    // 0x1814b6645: shr r9, 0x20
    r9 = t27;

    // 0x1814b6649: shr r9, cl
    r9 = t28;

    // 0x1814b664c: xor r9, rbx
    r9 = t29;

    // 0x1814b664f: imul r9, r8
    r9 = t30;

    // 0x1814b6653: xor rdi, r9
    rdi = t31;

    // 0x1814b6660: mov rbx, r15
    rbx = v5599;

    // 0x1814b6663: xor rbx, r8
    rbx = t32;

    // 0x1814b6666: imul rbx, r8
    rbx = t33;

    // 0x1814b666a: mov rcx, rbx
    rcx = v5729;

    // 0x1814b666d: shr rcx, 0x3c
    rcx = t34;

    // 0x1814b6671: mov r12, rbx
    r12 = v5729;

    // 0x1814b6674: shr r12, 0x20
    r12 = t35;

    // 0x1814b6678: shr r12, cl
    r12 = t36;

    // 0x1814b6685: xor rcx, rdi
    rcx = t37;

    // 0x1814b6688: xor r12, rbx
    r12 = t38;

    // 0x1814b668b: imul r12, r8
    r12 = t39;

    // 0x1814b668f: xor r12, r9
    r12 = t40;

    // 0x1814b669c: xor rdi, r12
    rdi = t41;

    // 0x1814b669f: or rdi, rcx
    rdi = t42;

    // 0x1814b66ac: mov rbx, r15
    rbx = v5599;

    // 0x1814b66af: xor rbx, r8
    rbx = t43;

    // 0x1814b66b2: imul rbx, r8
    rbx = t44;

    // 0x1814b66b6: mov rcx, rbx
    rcx = v5812;

    // 0x1814b66b9: shr rcx, 0x3c
    rcx = t45;

    // 0x1814b66bd: mov r12, rbx
    r12 = v5812;

    // 0x1814b66c0: shr r12, 0x20
    r12 = t46;

    // 0x1814b66c4: shr r12, cl
    r12 = t47;

    // 0x1814b66c7: xor r12, rbx
    r12 = t48;

    // 0x1814b66ca: imul r12, r8
    r12 = t49;

    // 0x1814b66ce: xor r12, r9
    r12 = t50;

    // 0x1814b66db: xor rcx, r12
    rcx = t51;

    // 0x1814b66e2: mov rax, qword ptr [rbp - 0x38]
    rax = v2860;

    // 0x1814b66e8: mov rdx, r14
    rdx = v4899;

    // 0x1814b66ed: lea r12, [r10 + rsi]
    r12 = v5595;

    // 0x1814b670c: imul r13, r8
    r13 = v5897;

    // 0x1814b6712: or rcx, rdi
    rcx = t52;

    // 0x1814b671f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4204;

    // 0x1814b6723: mov rdi, qword ptr [rcx + rdi]
    rdi = v3712;

    // 0x1814b6727: sete bl
    rbx = t53;

    // 0x1814b672a: and ebx, eax
    rbx = t54;

    // 0x1814b6736: xor r15, r8
    r15 = t55;

    // 0x1814b6739: imul r15, r8
    r15 = t56;

    // 0x1814b673d: mov rcx, r15
    rcx = v5961;

    // 0x1814b6740: shr rcx, 0x3c
    rcx = t57;

    // 0x1814b6744: mov r14, r15
    r14 = v5961;

    // 0x1814b6747: shr r14, 0x20
    r14 = t58;

    // 0x1814b674b: shr r14, cl
    r14 = t59;

    // 0x1814b674e: xor r14, r15
    r14 = t60;

    // 0x1814b6751: imul r14, r8
    r14 = t61;

    // 0x1814b6755: xor r14, r9
    r14 = t62;

    // 0x1814b6758: sub r14, r11
    r14 = t63;

    // 0x1814b675b: sub r14, r10
    r14 = t64;

    // 0x1814b675e: sub r14, rsi
    r14 = v6016;

    // 0x1814b6761: sub r14, r13
    r14 = t65;

    // 0x1814b676e: add rax, r14
    rax = t66;

    // 0x1814b6788: imul rax, rbx
    rax = t67;

    // 0x1814b678c: add rcx, rax
    rcx = t68;

    // 0x1814b678f: mov r11, rcx
    r11 = v6080;

    // 0x1814b6799: mov rax, qword ptr [rbp - 0x40]
    rax = v5017;

    // 0x1814b67a4: mov r15, rdx
    r15 = v5876;

    // 0x1814b67aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3059;

    // 0x1814b67b1: sub rdi, rdx
    rdi = t69;

    // 0x1814b67b4: mov cl, byte ptr [rbp - 1]
    rcx = t70;

    // 0x1814b67c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4509;

    // 0x1814b67cd: setne r9b
    r9 = t71;

    // 0x1814b67ea: add rsi, rax
    rsi = v6167;

    // 0x1814b67ed: imul rsi, qword ptr [rbp - 0x70]
    rsi = v6169;

    // 0x1814b680f: sub rax, rsi
    rax = v6192;

    // 0x1814b681f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5361;

    // 0x1814b6826: imul r8, r13
    r8 = v6235;

    // 0x1814b683e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5528;

    // 0x1814b684a: sub rax, r8
    rax = v6260;

    // 0x1814b685a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5905;

    // 0x1814b6861: imul r14, r8
    r14 = v6305;

    // 0x1814b687c: imul r14, rbx
    r14 = t72;

    // 0x1814b6884: or rbx, r8
    rbx = t73;

    // 0x1814b6887: or r9b, cl
    r9 = t71;

    // 0x1814b688a: and r9b, r12b
    r9 = t74;

    // 0x1814b688d: mov r12, rbx
    r12 = v6363;

    // 0x1814b6890: or r12, r13
    r12 = t75;

    // 0x1814b6897: or r12, rax
    r12 = v6386;

    // 0x1814b689a: or rax, r13
    rax = v6243;

    // 0x1814b689d: imul rdi, rax
    rdi = v6118;

    // 0x1814b68a1: add rdi, rdx
    rdi = t76;

    // 0x1814b68a4: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2959;

    // 0x1814b68ab: sub rcx, rdi
    rcx = t77;

    // 0x1814b68b2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3020;

    // 0x1814b68b6: sub rdx, rdi
    rdx = t78;

    // 0x1814b68b9: add rdi, rcx
    rdi = v6413;

    // 0x1814b68bc: sub rdx, rcx
    rdx = v6437;

    // 0x1814b68bf: imul rdx, rbx
    rdx = t79;

    // 0x1814b68c3: add rdx, rdi
    rdx = t80;

    // 0x1814b68c6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x1814b68d4: mov r11, r8
    r11 = v6473;

    // 0x1814b68e8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4704;

    // 0x1814b68ec: sub rcx, qword ptr [rbp - 0x90]
    rcx = t81;

    // 0x1814b68f3: imul rcx, rax
    rcx = v6511;

    // 0x1814b68fb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3186;

    // 0x1814b6902: imul rax, rcx
    rax = v6534;

    // 0x1814b6906: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3205;

    // 0x1814b690d: sub rdx, rax
    rdx = t82;

    // 0x1814b6914: sub rcx, rax
    rcx = t83;

    // 0x1814b6917: sub rcx, rdx
    rcx = v6554;

    // 0x1814b691a: add rax, r14
    rax = t84;

    // 0x1814b691d: add rax, rdx
    rax = v6570;

    // 0x1814b6920: imul rcx, rbx
    rcx = t85;

    // 0x1814b6924: add rax, rcx
    rax = t86;

    // 0x1814b6938: mov r10, qword ptr [rbp - 0x128]
    r10 = v3033;

    // 0x1814b6964: mov r9, qword ptr [rbp - 0x20]
    r9 = v5041;

    // 0x1814b6968: or r9, qword ptr [rbp - 0x70]
    r9 = v4905;

    // 0x1814b696c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6146;

    // 0x1814b6970: add rcx, qword ptr [rbp - 0x130]
    rcx = v3226;

    // 0x1814b6977: imul rax, r9
    rax = v6642;

    // 0x1814b697b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3666;

    // 0x1814b6985: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3245;

    // 0x1814b698c: sub rdx, rax
    rdx = t87;

    // 0x1814b6999: imul rsi, r13
    rsi = v6675;

    // 0x1814b699d: sub rdx, rsi
    rdx = t88;

    // 0x1814b69a6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5528;

    // 0x1814b69ae: sub rcx, rdx
    rcx = v6721;

    // 0x1814b69b1: add rax, rdx
    rax = v6729;

    // 0x1814b69b4: imul rcx, rbx
    rcx = t89;

    // 0x1814b69b8: add rax, rcx
    rax = t90;

    // 0x1814b69c2: mov rax, qword ptr [rbp - 0x88]
    rax = v3007;

    // 0x1814b69c9: sub rax, r10
    rax = t91;

    // 0x1814b69cc: sub rax, r8
    rax = t92;

    // 0x1814b69cf: mov rcx, rax
    rcx = v6792;

    // 0x1814b69dc: add rax, rcx
    rax = t93;

    // 0x1814b69df: or r12, rsi
    r12 = v6395;

    // 0x1814b69e2: imul rax, r12
    rax = t94;

    // 0x1814b69e6: add rdi, rax
    rdi = t95;

    // 0x1814b69f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6519;

    // 0x1814b69f4: add rdx, qword ptr [rbp - 0x90]
    rdx = t96;

    // 0x1814b6a08: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3046;

    // 0x1814b6a0f: sub rcx, rdx
    rcx = t97;

    // 0x1814b6a16: sub rax, rdx
    rax = t98;

    // 0x1814b6a19: add rdx, rcx
    rdx = v6844;

    // 0x1814b6a1c: sub rax, rcx
    rax = v6875;

    // 0x1814b6a29: add rcx, rax
    rcx = t99;

    // 0x1814b6a2c: imul rcx, rbx
    rcx = t100;

    // 0x1814b6a30: add rcx, rdx
    rcx = t101;

    // 0x1814b6a3a: mov rax, qword ptr [rbp - 0x148]
    rax = v3167;

    // 0x1814b6a41: add rax, qword ptr [rbp - 0x150]
    rax = t102;

    // 0x1814b6a48: imul rax, r12
    rax = t103;

    // 0x1814b6a4c: add rax, r14
    rax = t104;

    // 0x1814b6a56: mov rax, qword ptr [rbp - 0xe0]
    rax = v3900;

    // 0x1814b6a5d: imul r9, rax
    r9 = v6965;

    // 0x1814b6a61: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3927;

    // 0x1814b6a6b: imul rcx, r13
    rcx = v6973;

    // 0x1814b6a6f: or rbx, rsi
    rbx = v6363;

    // 0x1814b6a78: imul rax, rbx
    rax = t105;

    // 0x1814b6a83: add r9, rcx
    r9 = v6981;

    // 0x1814b6a86: add r9, rax
    r9 = t106;

    // 0x1814b6a90: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4524;

    // 0x1814b6a97: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5559;

    // 0x1814b6ab6: mov rdx, rcx
    rdx = v7073;

    // 0x1814b6ac6: add rcx, rax
    rcx = v7085;

    // 0x1814b6adf: add rax, qword ptr [rbp - 0x80]
    rax = v3339;

    // 0x1814b6ae7: add rax, qword ptr [rbp - 0x58]
    rax = v7126;

    // 0x1814b6aef: add rax, qword ptr [rbp - 0x48]
    rax = v7142;

    // 0x1814b6afa: add rax, qword ptr [rbp - 0x40]
    rax = t107;

    // 0x1814b6b08: add rcx, rax
    rcx = t108;

    // 0x1814b6b0b: add rcx, qword ptr [rbp - 0xa8]
    rcx = t109;

    // 0x1814b6b12: mov r12, r11
    r12 = v6497;

    // 0x1814b6b1c: pop rbp
    rbp = v2057;

    // 0x1803f1ab8: mov rsp, r12
    rsp = v7192;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6465;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6590;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6763;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6823;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6913;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6946;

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
    rax = v7028;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7236;

    // 0x18014a178: mov rax, rcx
    rax = v7234;

    // 0x18014a185: mov rsi, rcx
    rsi = v7234;

    // 0x18014a188: imul rsi, r11
    rsi = t110;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7342;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t111;

    // 0x18014a193: mov rcx, rsi
    rcx = v7342;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t112;

    // 0x18014a19a: shr rdx, cl
    rdx = t113;

    // 0x18014a19d: xor rdx, rsi
    rdx = t114;

    // 0x18014a1a0: imul rdx, r11
    rdx = t115;

    // 0x18014a1a4: xor rdx, rax
    rdx = t116;

    // 0x18014a1b1: imul rax, rdx
    rax = t117;

    // 0x18014a1bf: xor rcx, rax
    rcx = t118;

    // 0x18014a1d1: imul rdx, rax
    rdx = t119;

    // 0x18014a1df: xor rsi, rdx
    rsi = t120;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7397;

    // 0x18014a1ea: mov rax, r11
    rax = v7427;

    // 0x18014a1ed: mul r10
    rax = t121;
    rdx = t122;

    // 0x18014a1f0: div r8
    rax = t123;
    rdx = t124;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee7f = t132;
    *(uint8_t*)0x7fff001fee7e = t133;
    *(uint8_t*)0x7fff001fee7d = t134;
    *(uint8_t*)0x7fff001fee7c = t135;
    *(uint8_t*)0x7fff001fee7b = t136;
    *(uint8_t*)0x7fff001fee7a = t137;
    *(uint8_t*)0x7fff001fee79 = t138;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001feebf = t146;
    *(uint8_t*)0x7fff001feebe = t147;
    *(uint8_t*)0x7fff001feebd = t148;
    *(uint8_t*)0x7fff001feebc = t149;
    *(uint8_t*)0x7fff001feebb = t150;
    *(uint8_t*)0x7fff001feeba = t151;
    *(uint8_t*)0x7fff001feeb9 = t152;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t153;
    *(uint8_t*)0x7fff001feec6 = t154;
    *(uint8_t*)0x7fff001feec5 = t155;
    *(uint8_t*)0x7fff001feec4 = t156;
    *(uint8_t*)0x7fff001feec3 = t157;
    *(uint8_t*)0x7fff001feec2 = t158;
    *(uint8_t*)0x7fff001feec1 = t159;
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
    *(uint8_t*)0x7fff001feee7 = t160;
    *(uint8_t*)0x7fff001feee6 = t161;
    *(uint8_t*)0x7fff001feee5 = t162;
    *(uint8_t*)0x7fff001feee4 = t163;
    *(uint8_t*)0x7fff001feee3 = t164;
    *(uint8_t*)0x7fff001feee2 = t165;
    *(uint8_t*)0x7fff001feee1 = t166;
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
    *(uint8_t*)0x7fff001feeff = t167;
    *(uint8_t*)0x7fff001feefe = t168;
    *(uint8_t*)0x7fff001feefd = t169;
    *(uint8_t*)0x7fff001feefc = t170;
    *(uint8_t*)0x7fff001feefb = t171;
    *(uint8_t*)0x7fff001feefa = t172;
    *(uint8_t*)0x7fff001feef9 = t173;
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
    *(uint8_t*)0x7fff001fef0f = t174;
    *(uint8_t*)0x7fff001fef0e = t175;
    *(uint8_t*)0x7fff001fef0d = t176;
    *(uint8_t*)0x7fff001fef0c = t177;
    *(uint8_t*)0x7fff001fef0b = t178;
    *(uint8_t*)0x7fff001fef0a = t179;
    *(uint8_t*)0x7fff001fef09 = t180;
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
    *(uint8_t*)0x7fff001fef37 = t181;
    *(uint8_t*)0x7fff001fef36 = t182;
    *(uint8_t*)0x7fff001fef35 = t183;
    *(uint8_t*)0x7fff001fef34 = t184;
    *(uint8_t*)0x7fff001fef33 = t185;
    *(uint8_t*)0x7fff001fef32 = t186;
    *(uint8_t*)0x7fff001fef31 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef7f = t195;
    *(uint8_t*)0x7fff001fef7e = t196;
    *(uint8_t*)0x7fff001fef7d = t197;
    *(uint8_t*)0x7fff001fef7c = t198;
    *(uint8_t*)0x7fff001fef7b = t199;
    *(uint8_t*)0x7fff001fef7a = t200;
    *(uint8_t*)0x7fff001fef79 = t201;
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
    *(uint8_t*)0x7fff001fefbf = t202;
    *(uint8_t*)0x7fff001fefbe = t203;
    *(uint8_t*)0x7fff001fefbd = t204;
    *(uint8_t*)0x7fff001fefbc = t205;
    *(uint8_t*)0x7fff001fefbb = t206;
    *(uint8_t*)0x7fff001fefba = t207;
    *(uint8_t*)0x7fff001fefb9 = t208;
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

    // 0x1803f960d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c41db: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c41ec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814b5c87: push rbp
    *(uint8_t*)0x7fff001fee37 = t202;
    *(uint8_t*)0x7fff001fee36 = t203;
    *(uint8_t*)0x7fff001fee35 = t204;
    *(uint8_t*)0x7fff001fee34 = t205;
    *(uint8_t*)0x7fff001fee33 = t206;
    *(uint8_t*)0x7fff001fee32 = t207;
    *(uint8_t*)0x7fff001fee31 = t208;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814b5c96: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0x72;
    *(uint8_t*)0x7fff001fed9c = 0xe4;
    *(uint8_t*)0x7fff001fed9b = 0x8d;
    *(uint8_t*)0x7fff001fed9a = 0x9b;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1814b5ca2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t209;
    *(uint8_t*)0x7fff001feda6 = t210;
    *(uint8_t*)0x7fff001feda5 = t211;
    *(uint8_t*)0x7fff001feda4 = t212;
    *(uint8_t*)0x7fff001feda3 = t213;
    *(uint8_t*)0x7fff001feda2 = t214;
    *(uint8_t*)0x7fff001feda1 = t215;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1814b5cc0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t216;
    *(uint8_t*)0x7fff001fece6 = t217;
    *(uint8_t*)0x7fff001fece5 = t218;
    *(uint8_t*)0x7fff001fece4 = t219;
    *(uint8_t*)0x7fff001fece3 = t220;
    *(uint8_t*)0x7fff001fece2 = t221;
    *(uint8_t*)0x7fff001fece1 = t222;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x1814b5cd3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x283f55064b92da12;

    // 0x1814b5cda: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2860;

    // 0x1814b5ce8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcf354be8740f0db9;

    // 0x1814b5ceb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814b5cfc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcf354be8740f0dba;

    // 0x1814b5d06: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x1814b5d17: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5bcaba9aed952e34;

    // 0x1814b5d1e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2936;

    // 0x1814b5d2c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5bcaba9aed952e33;

    // 0x1814b5d34: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t223;
    *(uint8_t*)0x7fff001fecf6 = t224;
    *(uint8_t*)0x7fff001fecf5 = t225;
    *(uint8_t*)0x7fff001fecf4 = t226;
    *(uint8_t*)0x7fff001fecf3 = t227;
    *(uint8_t*)0x7fff001fecf2 = t228;
    *(uint8_t*)0x7fff001fecf1 = t229;
    *(uint64_t*)0x7fff001fecf0 = v2959;

    // 0x1814b5d49: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2983;

    // 0x1814b5d5e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t230;
    *(uint8_t*)0x7fff001fedae = t231;
    *(uint8_t*)0x7fff001fedad = t232;
    *(uint8_t*)0x7fff001fedac = t233;
    *(uint8_t*)0x7fff001fedab = t234;
    *(uint8_t*)0x7fff001fedaa = t235;
    *(uint8_t*)0x7fff001feda9 = t236;
    *(uint64_t*)0x7fff001feda8 = v3007;

    // 0x1814b5d6d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t237;
    *(uint8_t*)0x7fff001fedbe = t238;
    *(uint8_t*)0x7fff001fedbd = t239;
    *(uint8_t*)0x7fff001fedbc = t240;
    *(uint8_t*)0x7fff001fedbb = t241;
    *(uint8_t*)0x7fff001fedba = t242;
    *(uint8_t*)0x7fff001fedb9 = t243;
    *(uint64_t*)0x7fff001fedb8 = v3020;

    // 0x1814b5d79: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3033;

    // 0x1814b5d88: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t244;
    *(uint8_t*)0x7fff001fecde = t245;
    *(uint8_t*)0x7fff001fecdd = t246;
    *(uint8_t*)0x7fff001fecdc = t247;
    *(uint8_t*)0x7fff001fecdb = t248;
    *(uint8_t*)0x7fff001fecda = t249;
    *(uint8_t*)0x7fff001fecd9 = t250;
    *(uint64_t*)0x7fff001fecd8 = v3046;

    // 0x1814b5d97: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t251;
    *(uint8_t*)0x7fff001fed5e = t252;
    *(uint8_t*)0x7fff001fed5d = t253;
    *(uint8_t*)0x7fff001fed5c = t254;
    *(uint8_t*)0x7fff001fed5b = t255;
    *(uint8_t*)0x7fff001fed5a = t256;
    *(uint8_t*)0x7fff001fed59 = t257;
    *(uint64_t*)0x7fff001fed58 = v3059;

    // 0x1814b5da6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3072;

    // 0x1814b5db2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t258;
    *(uint8_t*)0x7fff001fee0e = t259;
    *(uint8_t*)0x7fff001fee0d = t260;
    *(uint8_t*)0x7fff001fee0c = t261;
    *(uint8_t*)0x7fff001fee0b = t262;
    *(uint8_t*)0x7fff001fee0a = t263;
    *(uint8_t*)0x7fff001fee09 = t264;
    *(uint64_t*)0x7fff001fee08 = v3085;

    // 0x1814b5e06: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0xe8;
    *(uint8_t*)0x7fff001fed25 = 0x70;
    *(uint8_t*)0x7fff001fed24 = 0x57;
    *(uint8_t*)0x7fff001fed23 = 0xee;
    *(uint8_t*)0x7fff001fed22 = 0xcb;
    *(uint8_t*)0x7fff001fed21 = 0xc7;
    *(uint64_t*)0x7fff001fed20 = v3146;

    // 0x1814b5e1a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x5f;
    *(uint8_t*)0x7fff001fecee = 0xe2;
    *(uint8_t*)0x7fff001feced = 0xb3;
    *(uint8_t*)0x7fff001fecec = 0x2c;
    *(uint8_t*)0x7fff001feceb = 0xaa;
    *(uint8_t*)0x7fff001fecea = 0x27;
    *(uint8_t*)0x7fff001fece9 = 0xbc;
    *(uint64_t*)0x7fff001fece8 = v3167;

    // 0x1814b5e24: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t265;
    *(uint8_t*)0x7fff001fed1e = t266;
    *(uint8_t*)0x7fff001fed1d = t267;
    *(uint8_t*)0x7fff001fed1c = t268;
    *(uint8_t*)0x7fff001fed1b = t269;
    *(uint8_t*)0x7fff001fed1a = t270;
    *(uint8_t*)0x7fff001fed19 = t271;
    *(uint64_t*)0x7fff001fed18 = v3186;

    // 0x1814b5e2e: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t272;
    *(uint8_t*)0x7fff001fed16 = t273;
    *(uint8_t*)0x7fff001fed15 = t274;
    *(uint8_t*)0x7fff001fed14 = t275;
    *(uint8_t*)0x7fff001fed13 = t276;
    *(uint8_t*)0x7fff001fed12 = t277;
    *(uint8_t*)0x7fff001fed11 = t278;
    *(uint64_t*)0x7fff001fed10 = v3205;

    // 0x1814b5e42: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xaf;
    *(uint8_t*)0x7fff001fed06 = 0xcb;
    *(uint8_t*)0x7fff001fed05 = 0xe4;
    *(uint8_t*)0x7fff001fed04 = 0x9;
    *(uint8_t*)0x7fff001fed03 = 0x1f;
    *(uint8_t*)0x7fff001fed02 = 0x5d;
    *(uint8_t*)0x7fff001fed01 = 0x3c;
    *(uint64_t*)0x7fff001fed00 = v3226;

    // 0x1814b5e4c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t279;
    *(uint8_t*)0x7fff001fecfe = t280;
    *(uint8_t*)0x7fff001fecfd = t281;
    *(uint8_t*)0x7fff001fecfc = t282;
    *(uint8_t*)0x7fff001fecfb = t283;
    *(uint8_t*)0x7fff001fecfa = t284;
    *(uint8_t*)0x7fff001fecf9 = t285;
    *(uint64_t*)0x7fff001fecf8 = v3245;

    // 0x1814b5e5a: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3119;

    // 0x1814b5ec1: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fedc8 = v3365;

    // 0x1814b5f14: mov qword ptr [rcx + r11], rdx
    *(uint64_t*)0x7fff001fedc8 = v3452;

    // 0x1814b5f6c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x1814b5f95: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0x44;
    *(uint8_t*)0x7fff001fed3d = 0xb5;
    *(uint8_t*)0x7fff001fed3c = 0x2a;
    *(uint8_t*)0x7fff001fed3b = 0xe9;
    *(uint8_t*)0x7fff001fed3a = 0xa7;
    *(uint8_t*)0x7fff001fed39 = 0x70;
    *(uint64_t*)0x7fff001fed38 = v3128;

    // 0x1814b5fac: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x67;
    *(uint8_t*)0x7fff001fed2e = 0x9e;
    *(uint8_t*)0x7fff001fed2d = 0xd9;
    *(uint8_t*)0x7fff001fed2c = 0x1c;
    *(uint8_t*)0x7fff001fed2b = 0x93;
    *(uint8_t*)0x7fff001fed2a = 0xa7;
    *(uint8_t*)0x7fff001fed29 = 0xc1;
    *(uint64_t*)0x7fff001fed28 = v3666;

    // 0x1814b5fc7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x50;
    *(uint8_t*)0x7fff001fed36 = 0x34;
    *(uint8_t*)0x7fff001fed35 = 0x1b;
    *(uint8_t*)0x7fff001fed34 = 0xf6;
    *(uint8_t*)0x7fff001fed33 = 0xe0;
    *(uint8_t*)0x7fff001fed32 = 0xa2;
    *(uint8_t*)0x7fff001fed31 = 0xc3;
    *(uint64_t*)0x7fff001fed30 = v3693;

    // 0x1814b5fdb: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fedcf = 0xb7;
    *(uint8_t*)0x7fff001fedce = 0xd2;
    *(uint8_t*)0x7fff001fedcd = 0xf5;
    *(uint8_t*)0x7fff001fedcc = 0x13;
    *(uint8_t*)0x7fff001fedcb = 0x74;
    *(uint8_t*)0x7fff001fedca = 0x4a;
    *(uint8_t*)0x7fff001fedc9 = 0x85;
    *(uint64_t*)0x7fff001fedc8 = v3712;

    // 0x1814b60a2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xe8;
    *(uint8_t*)0x7fff001fed46 = 0x83;
    *(uint8_t*)0x7fff001fed45 = 0x20;
    *(uint8_t*)0x7fff001fed44 = 0xd7;
    *(uint8_t*)0x7fff001fed43 = 0xf9;
    *(uint8_t*)0x7fff001fed42 = 0xbd;
    *(uint8_t*)0x7fff001fed41 = 0xe9;
    *(uint64_t*)0x7fff001fed40 = v3927;

    // 0x1814b60b6: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xef;
    *(uint8_t*)0x7fff001fed4e = 0xcb;
    *(uint8_t*)0x7fff001fed4d = 0xdc;
    *(uint8_t*)0x7fff001fed4c = 0x19;
    *(uint8_t*)0x7fff001fed4b = 0xb5;
    *(uint8_t*)0x7fff001fed4a = 0xe3;
    *(uint8_t*)0x7fff001fed49 = 0x26;
    *(uint64_t*)0x7fff001fed48 = v3948;

    // 0x1814b60c0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x10;
    *(uint8_t*)0x7fff001fed56 = 0x34;
    *(uint8_t*)0x7fff001fed55 = 0x23;
    *(uint8_t*)0x7fff001fed54 = 0xe6;
    *(uint8_t*)0x7fff001fed53 = 0x4a;
    *(uint8_t*)0x7fff001fed52 = 0x1c;
    *(uint8_t*)0x7fff001fed51 = 0xd9;
    *(uint64_t*)0x7fff001fed50 = v3900;

    // 0x1814b6104: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
    *(uint64_t*)0x7fff001fee20 = v4062;

    // 0x1814b6139: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xfe;
    *(uint8_t*)0x7fff001fed86 = 0x4d;
    *(uint8_t*)0x7fff001fed85 = 0x51;
    *(uint8_t*)0x7fff001fed84 = 0xdc;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0xd;
    *(uint8_t*)0x7fff001fed81 = 0x1a;
    *(uint64_t*)0x7fff001fed80 = v3144;

    // 0x1814b616d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t293;
    *(uint8_t*)0x7fff001fedd6 = t294;
    *(uint8_t*)0x7fff001fedd5 = t295;
    *(uint8_t*)0x7fff001fedd4 = t296;
    *(uint8_t*)0x7fff001fedd3 = t297;
    *(uint8_t*)0x7fff001fedd2 = t298;
    *(uint8_t*)0x7fff001fedd1 = t299;
    *(uint64_t*)0x7fff001fedd0 = v4204;

    // 0x1814b61ca: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1814b6273: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4509;

    // 0x1814b627a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5f;
    *(uint8_t*)0x7fff001fed66 = 0x86;
    *(uint8_t*)0x7fff001fed65 = 0x8;
    *(uint8_t*)0x7fff001fed64 = 0xc6;
    *(uint8_t*)0x7fff001fed63 = 0x34;
    *(uint8_t*)0x7fff001fed62 = 0x1b;
    *(uint8_t*)0x7fff001fed61 = 0x70;
    *(uint64_t*)0x7fff001fed60 = v4524;

    // 0x1814b62c4: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x18031fd1f = 0x0;
    *(uint8_t*)0x18031fd1e = 0x0;
    *(uint8_t*)0x18031fd1d = 0x0;
    *(uint8_t*)0x18031fd1c = 0x0;
    *(uint8_t*)0x18031fd1b = 0x0;
    *(uint8_t*)0x18031fd1a = 0x0;
    *(uint8_t*)0x18031fd19 = 0x0;
    *(uint64_t*)0x18031fd18 = v4038;

    // 0x1814b62de: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf73b943ef651aff7;

    // 0x1814b6322: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4706;

    // 0x1814b6391: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4837;

    // 0x1814b63ac: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4877;

    // 0x1814b63c5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1814b6426: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5017;

    // 0x1814b643b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x1814b653d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5361;

    // 0x1814b655f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4704;

    // 0x1814b6594: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbeca430c3c1d543f;

    // 0x1814b65cc: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5528;

    // 0x1814b65da: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x78;
    *(uint8_t*)0x7fff001fee06 = 0xf3;
    *(uint8_t*)0x7fff001fee05 = 0x43;
    *(uint8_t*)0x7fff001fee04 = 0x81;
    *(uint8_t*)0x7fff001fee03 = 0xc2;
    *(uint8_t*)0x7fff001fee02 = 0xa5;
    *(uint8_t*)0x7fff001fee01 = 0x7b;
    *(uint64_t*)0x7fff001fee00 = v5559;

    // 0x1814b6705: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5905;

    // 0x1814b672a: and ebx, eax
    *(bytes<0>*)<sym> = t300;

    // 0x1814b6792: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t301;
    *(uint8_t*)0x7fff001fed8e = t302;
    *(uint8_t*)0x7fff001fed8d = t303;
    *(uint8_t*)0x7fff001fed8c = t304;
    *(uint8_t*)0x7fff001fed8b = t305;
    *(uint8_t*)0x7fff001fed8a = t306;
    *(uint8_t*)0x7fff001fed89 = t307;
    *(uint64_t*)0x7fff001fed88 = v6080;

    // 0x1814b67c9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6146;

    // 0x1814b67f2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xe3;
    *(uint8_t*)0x7fff001fedd6 = 0xe3;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0xdc;
    *(uint8_t*)0x7fff001fedd3 = 0xb7;
    *(uint8_t*)0x7fff001fedd2 = 0xb4;
    *(uint8_t*)0x7fff001fedd1 = 0x7f;
    *(uint64_t*)0x7fff001fedd0 = v6177;

    // 0x1814b680b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6210;

    // 0x1814b682a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x95;
    *(uint8_t*)0x7fff001fede6 = 0x9b;
    *(uint8_t*)0x7fff001fede5 = 0x6a;
    *(uint8_t*)0x7fff001fede4 = 0x89;
    *(uint8_t*)0x7fff001fede3 = 0xe6;
    *(uint8_t*)0x7fff001fede2 = 0x9c;
    *(uint8_t*)0x7fff001fede1 = 0x36;
    *(uint64_t*)0x7fff001fede0 = v6245;

    // 0x1814b6846: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6280;

    // 0x1814b6865: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xe4;
    *(uint8_t*)0x7fff001fed96 = 0x2d;
    *(uint8_t*)0x7fff001fed95 = 0x24;
    *(uint8_t*)0x7fff001fed94 = 0x71;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0xf6;
    *(uint8_t*)0x7fff001fed91 = 0x13;
    *(uint64_t*)0x7fff001fed90 = v6315;

    // 0x1814b6880: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t308;
    *(uint8_t*)0x7fff001fedf6 = t309;
    *(uint8_t*)0x7fff001fedf5 = t310;
    *(uint8_t*)0x7fff001fedf4 = t311;
    *(uint8_t*)0x7fff001fedf3 = t312;
    *(uint8_t*)0x7fff001fedf2 = t313;
    *(uint8_t*)0x7fff001fedf1 = t314;
    *(uint64_t*)0x7fff001fedf0 = v6348;

    // 0x1814b68cd: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t315;
    *(uint8_t*)0x7fff001fee46 = t316;
    *(uint8_t*)0x7fff001fee45 = t317;
    *(uint8_t*)0x7fff001fee44 = t318;
    *(uint8_t*)0x7fff001fee43 = t319;
    *(uint8_t*)0x7fff001fee42 = t320;
    *(uint8_t*)0x7fff001fee41 = t321;
    *(uint64_t*)0x7fff001fee40 = v6088;

    // 0x1814b68d0: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t322;
    *(uint8_t*)0x7fff001fee7e = t323;
    *(uint8_t*)0x7fff001fee7d = t324;
    *(uint8_t*)0x7fff001fee7c = t325;
    *(uint8_t*)0x7fff001fee7b = t326;
    *(uint8_t*)0x7fff001fee7a = t327;
    *(uint8_t*)0x7fff001fee79 = t328;
    *(uint64_t*)0x7fff001fee78 = v6465;

    // 0x1814b68f7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t329;
    *(uint8_t*)0x7fff001fee26 = t330;
    *(uint8_t*)0x7fff001fee25 = t331;
    *(uint8_t*)0x7fff001fee24 = t332;
    *(uint8_t*)0x7fff001fee23 = t333;
    *(uint8_t*)0x7fff001fee22 = t334;
    *(uint8_t*)0x7fff001fee21 = t335;
    *(uint64_t*)0x7fff001fee20 = v6519;

    // 0x1814b6927: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t336;
    *(uint8_t*)0x7fff001feebe = t337;
    *(uint8_t*)0x7fff001feebd = t338;
    *(uint8_t*)0x7fff001feebc = t339;
    *(uint8_t*)0x7fff001feebb = t340;
    *(uint8_t*)0x7fff001feeba = t341;
    *(uint8_t*)0x7fff001feeb9 = t342;
    *(uint64_t*)0x7fff001feeb8 = v6590;

    // 0x1814b69bb: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t343;
    *(uint8_t*)0x7fff001feec6 = t344;
    *(uint8_t*)0x7fff001feec5 = t345;
    *(uint8_t*)0x7fff001feec4 = t346;
    *(uint8_t*)0x7fff001feec3 = t347;
    *(uint8_t*)0x7fff001feec2 = t348;
    *(uint8_t*)0x7fff001feec1 = t349;
    *(uint64_t*)0x7fff001feec0 = v6763;

    // 0x1814b69e9: mov qword ptr [r11 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t350;
    *(uint8_t*)0x7fff001feee6 = t351;
    *(uint8_t*)0x7fff001feee5 = t352;
    *(uint8_t*)0x7fff001feee4 = t353;
    *(uint8_t*)0x7fff001feee3 = t354;
    *(uint8_t*)0x7fff001feee2 = t355;
    *(uint8_t*)0x7fff001feee1 = t356;
    *(uint64_t*)0x7fff001feee0 = v6823;

    // 0x1814b6a33: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v6913;

    // 0x1814b6a4f: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
    *(uint64_t*)0x7fff001fef30 = v6946;

    // 0x1814b6a89: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v7028;

    // 0x1814b6ac9: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x5d;
    *(uint8_t*)0x7fff001fefde = 0xd2;
    *(uint8_t*)0x7fff001fefdd = 0x4d;
    *(uint8_t*)0x7fff001fefdc = 0xa9;
    *(uint8_t*)0x7fff001fefdb = 0xef;
    *(uint8_t*)0x7fff001fefda = 0x95;
    *(uint8_t*)0x7fff001fefd9 = 0xec;
    *(uint64_t*)0x7fff001fefd8 = v7093;

    // 0x1803f1abb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1ac0;

    // 0x1803f1ac8: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1acd;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t378;
    *(uint8_t*)0x7fff001feff6 = t379;
    *(uint8_t*)0x7fff001feff5 = t380;
    *(uint8_t*)0x7fff001feff4 = t381;
    *(uint8_t*)0x7fff001feff3 = t382;
    *(uint8_t*)0x7fff001feff2 = t383;
    *(uint8_t*)0x7fff001feff1 = t384;
    *(uint64_t*)0x7fff001feff0 = v7262;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t385;
    *(uint8_t*)0x7fff001fefee = t386;
    *(uint8_t*)0x7fff001fefed = t387;
    *(uint8_t*)0x7fff001fefec = t388;
    *(uint8_t*)0x7fff001fefeb = t389;
    *(uint8_t*)0x7fff001fefea = t390;
    *(uint8_t*)0x7fff001fefe9 = t391;
    *(uint64_t*)0x7fff001fefe8 = v7220;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t392;
    *(uint8_t*)0x7fff001fefe6 = t393;
    *(uint8_t*)0x7fff001fefe5 = t394;
    *(uint8_t*)0x7fff001fefe4 = t395;
    *(uint8_t*)0x7fff001fefe3 = t396;
    *(uint8_t*)0x7fff001fefe2 = t397;
    *(uint8_t*)0x7fff001fefe1 = t398;
    *(uint64_t*)0x7fff001fefe0 = v7254;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7248;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t399;
```
