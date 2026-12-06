# Devirtualized pseudocode — chain bdll_1803a65f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a65f4` |
| seed | `0x45aae7291aceec50` |
| insns_emulated | `1175` |
| expected_insns | `1025` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 1418 |
| stmts after lifting | 2454 |
| constant-only writes before fold | 1579 |
| constant-only writes after fold  | 1579 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 936 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x0
   r13 = 0xbd881e6c10bc282c
   rsp = 0x7fff001fef00
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2807 + v2820)
    t2 = (v2807 >> 0x29)
    t3 = (v2822 & v2831)
    t4 = zext<?>(v2848)
    t5 = (v2849 << 0x29)
    t6 = (v2859 | v2833)
    t7 = (v2985 - v2866)
    t8 = (v2866 - v3342)
    t9 = (v4477 ^ v4473)
   t10 = (v4479 * v4473)
   t11 = (v4490 >> 0x3c)
   t12 = (v4499 >> 0x20)
   t13 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t14 = (v4508 ^ v4486)
   t15 = (v4524 ^ v4522)
   t16 = (v4526 * v4522)
   t17 = (v4537 >> 0x3c)
   t18 = (v4546 >> 0x20)
   t19 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t20 = (v4515 * v4473)
   t21 = (v4555 ^ v4533)
   t22 = (v4566 * v4522)
   t23 = (v4573 ^ v4562)
   t24 = (v4586 ^ v4584)
   t25 = (v4588 * v4584)
   t26 = (v4599 >> 0x3c)
   t27 = (v4608 >> 0x20)
   t28 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
   t29 = (v4624 + v4577)
   t30 = (v4617 ^ v4595)
   t31 = (v4634 * v4584)
   t32 = (v4641 ^ v4562)
   t33 = (v4652 ^ v4645)
   t34 = (v4663 ^ v4661)
   t35 = (v4665 * v4661)
   t36 = (v4676 >> 0x3c)
   t37 = (v4685 >> 0x20)
   t38 = (v4687 >> (zext<64>(extract<7:0>(v4678)) & 0x3f))
   t39 = (v4694 ^ v4672)
   t40 = (v4701 * v4661)
   t41 = (v4708 ^ v4562)
   t42 = (v4719 ^ v4712)
   t43 = (v4721 | v4654)
   t44 = concat(0x0, ((v4773 == 1) ? 0x1 : 0x0))
   t45 = (v4475 ^ v4783)
   t46 = (v4785 * v4783)
   t47 = (v4796 >> 0x3c)
   t48 = (v4805 >> 0x20)
   t49 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t50 = (v4814 ^ v4792)
   t51 = (v4854 * v4783)
   t52 = (v4861 ^ v4562)
   t53 = concat(0x0, ((v4880 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5001)
   t55 = (v5002 * v4626)
   t56 = (v5224 - v5013)
   t57 = (v5239 + 0x6af)
   t58 = (v5255 + v5226)
   t59 = (v5485 - v5477)
   t60 = (v5495 + v5487)
   t61 = (v5717 - v5509)
   t62 = (v5923 - v5509)
   t63 = (v5925 - v5740)
   t64 = (v5941 + v5933)
   t65 = (v6151 + v5509)
   t66 = (v6161 - v6153)
   t67 = (v6339 - v5509)
   t68 = (v6346 - v5740)
   t69 = (v6362 - v6173)
   t70 = (v6378 + v6370)
   t71 = (v6153 + v2794)
   t72 = (v6388 + v6173)
   t73 = (v6396 + v6421)
   t74 = (v6452 - v6454)
   t75 = (v6551 + v6454)
   t76 = (v6613 * v6609)
   t77 = (v6619 * v6609)
   t78 = (v6629 - v6607)
   t79 = (v6644 + v6636)
   t80 = (v6615 + v6607)
   t81 = (v6662 * v6607)
   t82 = (v6646 + v6621)
   t83 = (v6654 + v6676)
   t84 = (v6621 - v6676)
   t85 = (v6664 + v6688)
   t86 = (v6724 + v6708)
   t87 = (v6756 - v6758)
   t88 = (v6841 - v6843)
   t89 = (v6923 - v6925)
   t90 = (v6935 + v6925)
   t91 = (v7068 - v7070)
   t92 = (v7080 + v7070)
   t93 = (v7138 - v7140)
   t94 = (v7150 + v7140)
   t95 = (v7175 - v7173)
   t96 = -(v7173)
   t97 = (v7195 - v7187)
   t98 = (v7211 + v7187)
   t99 = (v7173 + v7215)
  t100 = -(v7215)
  t101 = (v7241 + v7223)
  t102 = (v7485 - v7483)
  t103 = (v6925 - v7483)
  t104 = (v7499 - v7495)
  t105 = (v7515 + v7495)
  t106 = (v7483 + v7519)
  t107 = -(v7519)
  t108 = (v7543 + v7527)
  t109 = (v7693 - v7701)
  t110 = (v7711 + v7703)
  t111 = (v7701 + v7723)
  t112 = (v7735 + v7731)
  t113 = (v7937 + v6431)
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2247)
  t171 = extract<55:48>(v2247)
  t172 = extract<47:40>(v2247)
  t173 = extract<39:32>(v2247)
  t174 = extract<31:24>(v2247)
  t175 = extract<23:16>(v2247)
  t176 = extract<15:8>(v2247)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2807)
  t199 = extract<55:48>(v2807)
  t200 = extract<47:40>(v2807)
  t201 = extract<39:32>(v2807)
  t202 = extract<31:24>(v2807)
  t203 = extract<23:16>(v2807)
  t204 = extract<15:8>(v2807)
  t205 = (v2833 - v2820)
  t206 = (extract<31:0>(v2824) + zext<?>(v2842))
  t207 = extract<63:56>(v2947)
  t208 = extract<55:48>(v2947)
  t209 = extract<47:40>(v2947)
  t210 = extract<39:32>(v2947)
  t211 = extract<31:24>(v2947)
  t212 = extract<23:16>(v2947)
  t213 = extract<15:8>(v2947)
  t214 = extract<63:56>(v2999)
  t215 = extract<55:48>(v2999)
  t216 = extract<47:40>(v2999)
  t217 = extract<39:32>(v2999)
  t218 = extract<31:24>(v2999)
  t219 = extract<23:16>(v2999)
  t220 = extract<15:8>(v2999)
  t221 = extract<63:56>(v3025)
  t222 = extract<55:48>(v3025)
  t223 = extract<47:40>(v3025)
  t224 = extract<39:32>(v3025)
  t225 = extract<31:24>(v3025)
  t226 = extract<23:16>(v3025)
  t227 = extract<15:8>(v3025)
  t228 = extract<63:56>(v3038)
  t229 = extract<55:48>(v3038)
  t230 = extract<47:40>(v3038)
  t231 = extract<39:32>(v3038)
  t232 = extract<31:24>(v3038)
  t233 = extract<23:16>(v3038)
  t234 = extract<15:8>(v3038)
  t235 = extract<63:56>(v3051)
  t236 = extract<55:48>(v3051)
  t237 = extract<47:40>(v3051)
  t238 = extract<39:32>(v3051)
  t239 = extract<31:24>(v3051)
  t240 = extract<23:16>(v3051)
  t241 = extract<15:8>(v3051)
  t242 = extract<63:56>(v3077)
  t243 = extract<55:48>(v3077)
  t244 = extract<47:40>(v3077)
  t245 = extract<39:32>(v3077)
  t246 = extract<31:24>(v3077)
  t247 = extract<23:16>(v3077)
  t248 = extract<15:8>(v3077)
  t249 = extract<63:56>(v3103)
  t250 = extract<55:48>(v3103)
  t251 = extract<47:40>(v3103)
  t252 = extract<39:32>(v3103)
  t253 = extract<31:24>(v3103)
  t254 = extract<23:16>(v3103)
  t255 = extract<15:8>(v3103)
  t256 = extract<63:56>(v3129)
  t257 = extract<55:48>(v3129)
  t258 = extract<47:40>(v3129)
  t259 = extract<39:32>(v3129)
  t260 = extract<31:24>(v3129)
  t261 = extract<23:16>(v3129)
  t262 = extract<15:8>(v3129)
  t263 = (v4865 - v4872)
  t264 = (extract<31:0>(v4999) & extract<31:0>(v4781))
  t265 = extract<63:56>(v5013)
  t266 = extract<55:48>(v5013)
  t267 = extract<47:40>(v5013)
  t268 = extract<39:32>(v5013)
  t269 = extract<31:24>(v5013)
  t270 = extract<23:16>(v5013)
  t271 = extract<15:8>(v5013)
  t272 = extract<63:56>(v6431)
  t273 = extract<55:48>(v6431)
  t274 = extract<47:40>(v6431)
  t275 = extract<39:32>(v6431)
  t276 = extract<31:24>(v6431)
  t277 = extract<23:16>(v6431)
  t278 = extract<15:8>(v6431)
  t279 = extract<63:56>(v6439)
  t280 = extract<55:48>(v6439)
  t281 = extract<47:40>(v6439)
  t282 = extract<39:32>(v6439)
  t283 = extract<31:24>(v6439)
  t284 = extract<23:16>(v6439)
  t285 = extract<15:8>(v6439)
  t286 = extract<63:56>(v6555)
  t287 = extract<55:48>(v6555)
  t288 = extract<47:40>(v6555)
  t289 = extract<39:32>(v6555)
  t290 = extract<31:24>(v6555)
  t291 = extract<23:16>(v6555)
  t292 = extract<15:8>(v6555)
  t293 = extract<63:56>(v6728)
  t294 = extract<55:48>(v6728)
  t295 = extract<47:40>(v6728)
  t296 = extract<39:32>(v6728)
  t297 = extract<31:24>(v6728)
  t298 = extract<23:16>(v6728)
  t299 = extract<15:8>(v6728)
  t300 = extract<63:56>(v6939)
  t301 = extract<55:48>(v6939)
  t302 = extract<47:40>(v6939)
  t303 = extract<39:32>(v6939)
  t304 = extract<31:24>(v6939)
  t305 = extract<23:16>(v6939)
  t306 = extract<15:8>(v6939)
  t307 = extract<63:56>(v7084)
  t308 = extract<55:48>(v7084)
  t309 = extract<47:40>(v7084)
  t310 = extract<39:32>(v7084)
  t311 = extract<31:24>(v7084)
  t312 = extract<23:16>(v7084)
  t313 = extract<15:8>(v7084)
  t314 = extract<63:56>(v7154)
  t315 = extract<55:48>(v7154)
  t316 = extract<47:40>(v7154)
  t317 = extract<39:32>(v7154)
  t318 = extract<31:24>(v7154)
  t319 = extract<23:16>(v7154)
  t320 = extract<15:8>(v7154)
  t321 = extract<63:56>(v7245)
  t322 = extract<55:48>(v7245)
  t323 = extract<47:40>(v7245)
  t324 = extract<39:32>(v7245)
  t325 = extract<31:24>(v7245)
  t326 = extract<23:16>(v7245)
  t327 = extract<15:8>(v7245)
  t328 = extract<63:56>(v7547)
  t329 = extract<55:48>(v7547)
  t330 = extract<47:40>(v7547)
  t331 = extract<39:32>(v7547)
  t332 = extract<31:24>(v7547)
  t333 = extract<23:16>(v7547)
  t334 = extract<15:8>(v7547)
  t335 = extract<63:56>(v7743)
  t336 = extract<55:48>(v7743)
  t337 = extract<47:40>(v7743)
  t338 = extract<39:32>(v7743)
  t339 = extract<31:24>(v7743)
  t340 = extract<23:16>(v7743)
  t341 = extract<15:8>(v7743)
  t342 = extract<63:56>(v8003)
  t343 = extract<55:48>(v8003)
  t344 = extract<47:40>(v8003)
  t345 = extract<39:32>(v8003)
  t346 = extract<31:24>(v8003)
  t347 = extract<23:16>(v8003)
  t348 = extract<15:8>(v8003)
  t349 = extract<63:56>(v8007)
  t350 = extract<55:48>(v8007)
  t351 = extract<47:40>(v8007)
  t352 = extract<39:32>(v8007)
  t353 = extract<31:24>(v8007)
  t354 = extract<23:16>(v8007)
  t355 = extract<15:8>(v8007)
  t356 = extract<63:56>(v8027)
  t357 = extract<55:48>(v8027)
  t358 = extract<47:40>(v8027)
  t359 = extract<39:32>(v8027)
  t360 = extract<31:24>(v8027)
  t361 = extract<23:16>(v8027)
  t362 = extract<15:8>(v8027)
  t363 = extract<63:56>(v8023)
  t364 = extract<55:48>(v8023)
  t365 = extract<47:40>(v8023)
  t366 = extract<39:32>(v8023)
  t367 = extract<31:24>(v8023)
  t368 = extract<23:16>(v8023)
  t369 = extract<15:8>(v8023)
  t370 = extract<63:56>(v7981)
  t371 = extract<55:48>(v7981)
  t372 = extract<47:40>(v7981)
  t373 = extract<39:32>(v7981)
  t374 = extract<31:24>(v7981)
  t375 = extract<23:16>(v7981)
  t376 = extract<15:8>(v7981)
  t377 = extract<63:56>(v8037)
  t378 = extract<55:48>(v8037)
  t379 = extract<47:40>(v8037)
  t380 = extract<39:32>(v8037)
  t381 = extract<31:24>(v8037)
  t382 = extract<23:16>(v8037)
  t383 = extract<15:8>(v8037)
  t384 = extract<63:56>(v8015)
  t385 = extract<55:48>(v8015)
  t386 = extract<47:40>(v8015)
  t387 = extract<39:32>(v8015)
  t388 = extract<31:24>(v8015)
  t389 = extract<23:16>(v8015)
  t390 = extract<15:8>(v8015)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013e215: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18152372d: mov rbp, rsp
    rbp = v2770;

    // 0x181523737: mov r13, r12
    r13 = v2673;

    // 0x18152373a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181523745: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181523759: lea rdx, [rax + rcx]
    rdx = t1;

    // 0x18152375d: shr rax, 0x29
    rax = t2;

    // 0x18152376b: and rdx, rsi
    rdx = t3;

    // 0x181523771: adc eax, 0
    rax = t4;

    // 0x181523774: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18152377c: shl rax, 0x29
    rax = t5;

    // 0x181523780: or rax, rdx
    rax = t6;

    // 0x1815237c1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815237e9: sub rcx, rax
    rcx = t7;

    // 0x1815237ec: imul rcx, rdx
    rcx = v2987;

    // 0x1815237f0: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1815237fc: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x181523808: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181523814: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181523823: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x181523832: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x181523841: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18152385f: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18152386e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18152387d: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18152389a: mov rsi, rcx
    rsi = v3142;

    // 0x18152389d: mov r14, rcx
    r14 = v3142;

    // 0x1815238a0: xor rsi, r8
    rsi = v3144;

    // 0x1815238a7: mov rcx, rsi
    rcx = v3157;

    // 0x1815238ae: mov rdi, rsi
    rdi = v3157;

    // 0x1815238c5: mov r10, r14
    r10 = v3148;

    // 0x1815238c8: xor r10, r9
    r10 = v3193;

    // 0x1815238cf: mov rcx, r10
    rcx = v3204;

    // 0x1815238d6: mov rsi, r10
    rsi = v3204;

    // 0x1815238f8: mov r9, r14
    r9 = v3148;

    // 0x181523902: xor r9, r8
    r9 = v3255;

    // 0x181523909: mov rcx, r9
    rcx = v3277;

    // 0x181523910: mov r10, r9
    r10 = v3277;

    // 0x181523945: sub rax, r12
    rax = t8;

    // 0x18152395b: mov r9, r14
    r9 = v3148;

    // 0x18152395e: xor r9, r8
    r9 = v3368;

    // 0x181523965: mov rcx, r9
    rcx = v3379;

    // 0x18152396c: mov r10, r9
    r10 = v3379;

    // 0x1815239a3: mov rax, r14
    rax = v3462;

    // 0x1815239a9: sub rax, rcx
    rax = v3466;

    // 0x1815239ac: imul rax, rdx
    rax = v3474;

    // 0x1815239d2: mov rax, rdi
    rax = v3521;

    // 0x1815239e2: mov rcx, rdi
    rcx = v3521;

    // 0x1815239ed: mov r8, rdi
    r8 = v3521;

    // 0x181523a2b: mov r15, r14
    r15 = v3462;

    // 0x181523a2e: mov rsi, r14
    rsi = v3462;

    // 0x181523a34: imul rsi, rdx
    rsi = v3633;

    // 0x181523a5d: mov rsi, r14
    rsi = v3462;

    // 0x181523a63: imul rsi, rdx
    rsi = v3710;

    // 0x181523a88: mov rsi, r14
    rsi = v3462;

    // 0x181523a8e: imul rsi, rdx
    rsi = v3787;

    // 0x181523ab0: mov rsi, r14
    rsi = v3462;

    // 0x181523ab6: imul rsi, rdx
    rsi = v3864;

    // 0x181523ad8: mov rsi, r14
    rsi = v3462;

    // 0x181523ade: imul rsi, rdx
    rsi = v3941;

    // 0x181523afe: mov rsi, r14
    rsi = v3462;

    // 0x181523b04: imul rsi, rdx
    rsi = v4007;

    // 0x181523b26: mov r14, qword ptr [rbp - 0x18]
    r14 = v2934;

    // 0x181523b2a: imul rsi, r14
    rsi = v4072;

    // 0x181523b2e: mov rdx, rbx
    rdx = v3012;

    // 0x181523b54: mov r9, qword ptr [rbp - 0x10]
    r9 = v2904;

    // 0x181523b58: imul r10, r9
    r10 = v4123;

    // 0x181523b81: imul r10, rdi
    r10 = v4185;

    // 0x181523b85: mov rbx, rdi
    rbx = v4162;

    // 0x181523b8c: mov rdi, r8
    rdi = v3547;

    // 0x181523bb9: imul rsi, r14
    rsi = v4267;

    // 0x181523be4: imul r8, r9
    r8 = v4317;

    // 0x181523c10: imul r8, rbx
    r8 = v4371;

    // 0x181523c34: imul rax, r14
    rax = v4414;

    // 0x181523c48: imul rdi, r9
    rdi = v4453;

    // 0x181523c59: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3038;

    // 0x181523c60: mov r9, rdx
    r9 = v4475;

    // 0x181523c63: xor r9, rax
    r9 = t9;

    // 0x181523c66: imul r9, rax
    r9 = t10;

    // 0x181523c6a: mov rcx, r9
    rcx = v4486;

    // 0x181523c6d: shr rcx, 0x3c
    rcx = t11;

    // 0x181523c71: mov rsi, r9
    rsi = v4486;

    // 0x181523c74: shr rsi, 0x20
    rsi = t12;

    // 0x181523c78: shr rsi, cl
    rsi = t13;

    // 0x181523c7b: xor rsi, r9
    rsi = t14;

    // 0x181523c88: mov rbx, rdx
    rbx = v4475;

    // 0x181523c8b: xor rbx, r9
    rbx = t15;

    // 0x181523c8e: imul rbx, r9
    rbx = t16;

    // 0x181523c92: mov rcx, rbx
    rcx = v4533;

    // 0x181523c95: shr rcx, 0x3c
    rcx = t17;

    // 0x181523c99: mov r11, rbx
    r11 = v4533;

    // 0x181523c9c: shr r11, 0x20
    r11 = t18;

    // 0x181523ca0: shr r11, cl
    r11 = t19;

    // 0x181523ca3: imul rsi, rax
    rsi = t20;

    // 0x181523ca7: xor r11, rbx
    r11 = t21;

    // 0x181523caa: imul r11, r9
    r11 = t22;

    // 0x181523cae: xor r11, rsi
    r11 = t23;

    // 0x181523cbb: mov rax, rdx
    rax = v4475;

    // 0x181523cbe: xor rax, r9
    rax = t24;

    // 0x181523cc1: imul rax, r9
    rax = t25;

    // 0x181523cc5: mov rcx, rax
    rcx = v4595;

    // 0x181523cc8: shr rcx, 0x3c
    rcx = t26;

    // 0x181523ccc: mov rbx, rax
    rbx = v4595;

    // 0x181523ccf: shr rbx, 0x20
    rbx = t27;

    // 0x181523cd3: shr rbx, cl
    rbx = t28;

    // 0x181523ce0: add r15, r11
    r15 = t29;

    // 0x181523ce3: xor rbx, rax
    rbx = t30;

    // 0x181523ce6: imul rbx, r9
    rbx = t31;

    // 0x181523cea: xor rbx, rsi
    rbx = t32;

    // 0x181523cf7: xor rax, rbx
    rax = t33;

    // 0x181523d04: mov r11, rdx
    r11 = v4475;

    // 0x181523d07: xor r11, r14
    r11 = t34;

    // 0x181523d0a: imul r11, r14
    r11 = t35;

    // 0x181523d0e: mov rcx, r11
    rcx = v4672;

    // 0x181523d11: shr rcx, 0x3c
    rcx = t36;

    // 0x181523d15: mov rbx, r11
    rbx = v4672;

    // 0x181523d18: shr rbx, 0x20
    rbx = t37;

    // 0x181523d1c: shr rbx, cl
    rbx = t38;

    // 0x181523d1f: xor rbx, r11
    rbx = t39;

    // 0x181523d22: imul rbx, r14
    rbx = t40;

    // 0x181523d26: xor rbx, rsi
    rbx = t41;

    // 0x181523d33: xor rcx, rbx
    rcx = t42;

    // 0x181523d48: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4749;

    // 0x181523d4f: or rcx, rax
    rcx = t43;

    // 0x181523d59: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3447;

    // 0x181523d5d: lea r13, [rcx + rax]
    r13 = v4775;

    // 0x181523d61: sete bl
    rbx = t44;

    // 0x181523d6e: xor rdx, r11
    rdx = t45;

    // 0x181523d71: imul rdx, r11
    rdx = t46;

    // 0x181523d75: mov rcx, rdx
    rcx = v4792;

    // 0x181523d78: shr rcx, 0x3c
    rcx = t47;

    // 0x181523d7c: mov rax, rdx
    rax = v4792;

    // 0x181523d7f: shr rax, 0x20
    rax = t48;

    // 0x181523d83: shr rax, cl
    rax = t49;

    // 0x181523d86: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3499;

    // 0x181523d90: mov r9, qword ptr [rbp - 0x20]
    r9 = v3482;

    // 0x181523d98: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3610;

    // 0x181523d9f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3581;

    // 0x181523da6: mov r13, qword ptr [rbp - 0x98]
    r13 = v3641;

    // 0x181523db2: xor rax, rdx
    rax = t50;

    // 0x181523db5: imul rax, r11
    rax = t51;

    // 0x181523db9: xor rax, rsi
    rax = t52;

    // 0x181523dc9: mov rax, qword ptr [rbp - 0x90]
    rax = v3690;

    // 0x181523dd0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3718;

    // 0x181523dd7: mov rax, qword ptr [rcx + rax]
    rax = v4837;

    // 0x181523de2: mov rax, qword ptr [rbp - 0x80]
    rax = v3767;

    // 0x181523de6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3795;

    // 0x181523dea: mov rax, qword ptr [rcx + rax]
    rax = v4837;

    // 0x181523df5: mov rax, qword ptr [rbp - 0x70]
    rax = v3844;

    // 0x181523df9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3872;

    // 0x181523dfd: mov rax, qword ptr [rcx + rax]
    rax = v4837;

    // 0x181523e05: mov rax, qword ptr [rbp - 0x60]
    rax = v3921;

    // 0x181523e09: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3949;

    // 0x181523e0d: mov rax, qword ptr [rcx + rax]
    rax = v4837;

    // 0x181523e18: mov rax, qword ptr [rbp - 0x50]
    rax = v4015;

    // 0x181523e1c: mov rax, qword ptr [rax + r12]
    rax = v4837;

    // 0x181523e27: mov rax, qword ptr [rbp - 0x48]
    rax = v4166;

    // 0x181523e2b: mov rax, qword ptr [r10 + rax]
    rax = v4837;

    // 0x181523e33: mov rax, qword ptr [rbp - 0x40]
    rax = v4352;

    // 0x181523e37: mov rax, qword ptr [r8 + rax]
    rax = v4837;

    // 0x181523e3f: mov r10, qword ptr [rdi + r14]
    r10 = v4837;

    // 0x181523e48: sete al
    rax = t53;

    // 0x181523e4b: and eax, ebx
    rax = t54;

    // 0x181523e4d: imul rax, r15
    rax = t55;

    // 0x181523e51: mov r9, rax
    r9 = v5009;

    // 0x181523e5e: mov rsi, r10
    rsi = v4995;

    // 0x181523e68: mov rcx, rsi
    rcx = v5026;

    // 0x181523e6f: mov rax, rsi
    rax = v5026;

    // 0x181523e86: mov r8, r10
    r8 = v4995;

    // 0x181523e90: mov rcx, r8
    rcx = v5073;

    // 0x181523e97: mov rsi, r8
    rsi = v5073;

    // 0x181523eb9: mov rdi, r10
    rdi = v4995;

    // 0x181523ec3: mov rcx, rdi
    rcx = v5135;

    // 0x181523eca: mov r8, rdi
    r8 = v5135;

    // 0x181523ef8: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2857;

    // 0x181523f02: mov r11, qword ptr [rbp - 0x18]
    r11 = v2934;

    // 0x181523f17: mov rsi, r9
    rsi = v5013;

    // 0x181523f21: sub rdx, r9
    rdx = t56;

    // 0x181523f24: add rdx, 0x6af
    rdx = t57;

    // 0x181523f2b: imul rdx, r8
    rdx = v5247;

    // 0x181523f43: mov r8, r10
    r8 = v4995;

    // 0x181523f51: mov rcx, r8
    rcx = v5301;

    // 0x181523f58: mov r9, r8
    r9 = v5301;

    // 0x181523f6c: mov rbx, r11
    rbx = v5341;

    // 0x181523f88: mov r9, rcx
    r9 = v5384;

    // 0x181523f95: mov r8, r10
    r8 = v4995;

    // 0x181523f9f: mov rcx, r8
    rcx = v5399;

    // 0x181523fa6: mov r11, r8
    r11 = v5399;

    // 0x181523fcb: add rdx, rsi
    rdx = t58;

    // 0x181523fce: mov rax, r11
    rax = v5459;

    // 0x181523fd1: sub rax, rdx
    rax = t59;

    // 0x181523fde: add r15, rax
    r15 = t60;

    // 0x181523fe5: add r15, rdx
    r15 = v5477;

    // 0x181523ff2: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3116;

    // 0x181523ff9: mov r8, r11
    r8 = v5519;

    // 0x181523ffc: xor r8, rdi
    r8 = v5517;

    // 0x181524003: mov rcx, r8
    rcx = v5530;

    // 0x18152400a: mov rdx, r8
    rdx = v5530;

    // 0x18152401e: mov rbx, r11
    rbx = v5519;

    // 0x181524021: xor rbx, r9
    rbx = v5559;

    // 0x181524028: mov rcx, rbx
    rcx = v5570;

    // 0x18152402f: mov rax, rbx
    rax = v5570;

    // 0x181524061: mov r8, r11
    r8 = v5519;

    // 0x181524064: xor r8, rdx
    r8 = v5637;

    // 0x18152406b: mov rcx, r8
    rcx = v5648;

    // 0x181524072: mov r9, r8
    r9 = v5648;

    // 0x181524096: mov r10, r14
    r10 = v5200;

    // 0x181524099: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2904;

    // 0x1815240aa: sub r14, r15
    r14 = t61;

    // 0x1815240b4: imul r14, rdx
    r14 = v5719;

    // 0x1815240c8: mov r8, r11
    r8 = v5519;

    // 0x1815240cb: xor r8, rdi
    r8 = v5753;

    // 0x1815240d2: mov rcx, r8
    rcx = v5764;

    // 0x1815240d9: mov r9, r8
    r9 = v5764;

    // 0x18152410b: mov rbx, rsi
    rbx = v5834;

    // 0x18152411c: mov rdi, r11
    rdi = v5519;

    // 0x18152411f: xor rdi, rdx
    rdi = v5854;

    // 0x181524126: mov rcx, rdi
    rcx = v5865;

    // 0x18152412d: mov rsi, rdi
    rsi = v5865;

    // 0x181524145: mov rax, rsi
    rax = v5905;

    // 0x181524148: sub rax, r15
    rax = t62;

    // 0x18152414b: sub rax, r14
    rax = t63;

    // 0x181524158: add r8, rax
    r8 = t64;

    // 0x181524165: mov r9, r11
    r9 = v5519;

    // 0x181524168: xor r9, rdi
    r9 = v5951;

    // 0x18152416f: mov rcx, r9
    rcx = v5962;

    // 0x181524176: mov rsi, r9
    rsi = v5962;

    // 0x18152418d: mov rax, r11
    rax = v5519;

    // 0x181524190: xor rax, r12
    rax = v5998;

    // 0x181524197: mov rcx, rax
    rcx = v6009;

    // 0x18152419e: mov r9, rax
    r9 = v6009;

    // 0x1815241c0: mov rdi, r11
    rdi = v5519;

    // 0x1815241c3: xor rdi, rax
    rdi = v6060;

    // 0x1815241ca: mov rcx, rdi
    rcx = v6071;

    // 0x1815241d1: mov r12, rdi
    r12 = v6071;

    // 0x181524206: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4162;

    // 0x18152420d: lea rdi, [r14 + r8]
    rdi = v5740;

    // 0x181524211: add rdi, r15
    rdi = t65;

    // 0x18152421e: sub r12, rdi
    r12 = t66;

    // 0x181524225: imul r12, r13
    r12 = v6163;

    // 0x18152423f: mov rdx, r11
    rdx = v5519;

    // 0x181524242: xor rdx, r9
    rdx = v6204;

    // 0x181524249: mov rcx, rdx
    rcx = v6215;

    // 0x181524250: mov rax, rdx
    rax = v6215;

    // 0x181524285: xor r11, rax
    r11 = v6290;

    // 0x18152428c: mov rcx, r11
    rcx = v6299;

    // 0x181524293: mov rbx, r11
    rbx = v6299;

    // 0x1815242a7: sub rbx, r15
    rbx = t67;

    // 0x1815242aa: sub rbx, r14
    rbx = t68;

    // 0x1815242ad: sub rbx, r8
    rbx = v6354;

    // 0x1815242b0: sub rbx, r12
    rbx = t69;

    // 0x1815242bd: add rax, rbx
    rax = t70;

    // 0x1815242c0: add rdi, qword ptr [rbp - 0xd8]
    rdi = t71;

    // 0x1815242c7: add rdi, r12
    rdi = t72;

    // 0x1815242ca: mov r15, rdx
    r15 = v6283;

    // 0x1815242df: add rdi, rcx
    rdi = t73;

    // 0x1815242e2: add rdi, rax
    rdi = v6423;

    // 0x1815242e5: mov r8, rdi
    r8 = v6431;

    // 0x1815242ec: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2947;

    // 0x1815242f3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4920;

    // 0x1815242f7: sub rsi, rdi
    rsi = t74;

    // 0x1815242ff: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3499;

    // 0x181524309: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5366;

    // 0x181524318: or r15, r13
    r15 = v6171;

    // 0x18152431b: mov rbx, r15
    rbx = v6502;

    // 0x18152431e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5834;

    // 0x181524322: or rbx, r10
    rbx = v6509;

    // 0x18152432c: mov r14, qword ptr [rbp - 0x40]
    r14 = v5727;

    // 0x181524337: or rbx, r13
    rbx = v6533;

    // 0x18152433a: mov rax, rsi
    rax = v6456;

    // 0x18152433d: imul rax, rbx
    rax = v6549;

    // 0x181524341: add rax, rdi
    rax = t75;

    // 0x181524344: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2792;

    // 0x181524352: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5206;

    // 0x181524356: or rsi, qword ptr [rbp - 0x18]
    rsi = v6587;

    // 0x18152435e: mov r11, qword ptr [rbp - 0x100]
    r11 = v2999;

    // 0x181524365: imul rsi, r11
    rsi = v6607;

    // 0x181524373: imul rax, rsi
    rax = t76;

    // 0x181524381: imul rdx, rsi
    rdx = t77;

    // 0x18152438f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2857;

    // 0x181524399: sub rsi, r11
    rsi = t78;

    // 0x1815243a6: add r8, rsi
    r8 = t79;

    // 0x1815243a9: add rax, r11
    rax = t80;

    // 0x1815243b6: imul rsi, r11
    rsi = t81;

    // 0x1815243ba: add r8, rdx
    r8 = t82;

    // 0x1815243bd: imul r8, r14
    r8 = v6668;

    // 0x1815243c1: add rax, r8
    rax = t83;

    // 0x1815243c4: sub rdx, r8
    rdx = t84;

    // 0x1815243c7: add rsi, rdx
    rsi = t85;

    // 0x1815243ce: add rax, rsi
    rax = v6680;

    // 0x1815243d1: sub rdx, rsi
    rdx = v6688;

    // 0x1815243d4: imul rdx, r15
    rdx = v6716;

    // 0x1815243d8: add rdx, rax
    rdx = t86;

    // 0x1815243df: mov rax, r12
    rax = v6468;

    // 0x1815243e5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3025;

    // 0x1815243ec: mov r8, qword ptr [rbp - 0x78]
    r8 = v4967;

    // 0x1815243f0: sub rsi, r8
    rsi = t87;

    // 0x1815243f9: or rax, r10
    rax = v6511;

    // 0x181524400: mov r11, qword ptr [rbp - 0x118]
    r11 = v3090;

    // 0x181524407: mov rdx, r11
    rdx = v6788;

    // 0x18152440d: sub rdx, rsi
    rdx = v6792;

    // 0x181524410: add rsi, r8
    rsi = v6758;

    // 0x181524413: mov r10, r8
    r10 = v6758;

    // 0x181524416: imul rdx, r15
    rdx = v6800;

    // 0x181524421: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3038;

    // 0x181524428: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4995;

    // 0x18152442c: sub rsi, rcx
    rsi = t88;

    // 0x181524443: sub rax, rsi
    rax = v6866;

    // 0x181524453: add rsi, rcx
    rsi = v6843;

    // 0x181524456: imul rdx, r15
    rdx = v6884;

    // 0x181524464: mov rax, qword ptr [rbp - 0x128]
    rax = v3051;

    // 0x18152446b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4982;

    // 0x18152446f: sub rax, rcx
    rax = t89;

    // 0x181524472: imul rax, rbx
    rax = v6927;

    // 0x181524476: add rax, rcx
    rax = t90;

    // 0x181524480: or r13, r14
    r13 = v6531;

    // 0x181524483: mov rdx, r13
    rdx = v6958;

    // 0x181524486: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3064;

    // 0x18152448d: imul rdx, r12
    rdx = v6967;

    // 0x18152449b: mov rax, rdx
    rax = v6969;

    // 0x1815244cf: mov rdx, r12
    rdx = v7013;

    // 0x1815244d2: mov r12, qword ptr [rbp - 0x10]
    r12 = v5834;

    // 0x1815244da: add rax, r8
    rax = v6981;

    // 0x1815244dd: sub rdx, r8
    rdx = v7021;

    // 0x1815244e4: add rdx, rax
    rdx = v7029;

    // 0x1815244ee: mov rax, qword ptr [rbp - 0x130]
    rax = v3077;

    // 0x1815244f5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4886;

    // 0x1815244fc: sub rax, rdx
    rax = t91;

    // 0x1815244ff: imul rax, rbx
    rax = v7072;

    // 0x181524503: add rax, rdx
    rax = t92;

    // 0x18152450d: mov rax, r11
    rax = v6788;

    // 0x181524510: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4952;

    // 0x18152451a: imul rax, rbx
    rax = v7107;

    // 0x181524528: mov rax, qword ptr [rbp - 0x140]
    rax = v2807;

    // 0x18152452f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4937;

    // 0x181524536: sub rax, rdx
    rax = t93;

    // 0x181524539: imul rax, rbx
    rax = v7142;

    // 0x18152453d: add rax, rdx
    rax = t94;

    // 0x181524547: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3103;

    // 0x18152454e: mov rsi, r10
    rsi = v6816;

    // 0x181524551: sub rsi, rdx
    rsi = t95;

    // 0x181524554: mov r10, qword ptr [rbp - 0x20]
    r10 = v6589;

    // 0x181524558: imul rsi, r10
    rsi = v7177;

    // 0x18152455c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3116;

    // 0x181524563: mov rax, r8
    rax = v7191;

    // 0x181524566: sub rax, rdx
    rax = t96;

    // 0x181524569: sub rax, rsi
    rax = t97;

    // 0x18152456c: imul rax, r14
    rax = v7203;

    // 0x181524570: add rax, rsi
    rax = t98;

    // 0x181524573: add rdx, rax
    rdx = t99;

    // 0x181524576: neg rax
    rax = t100;

    // 0x181524579: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6513;

    // 0x181524580: imul rax, r11
    rax = v7231;

    // 0x181524584: add rax, rdx
    rax = t101;

    // 0x18152458e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3148;

    // 0x1815245a5: mov rax, rsi
    rax = v7264;

    // 0x1815245bc: mov rdx, rax
    rdx = v7357;

    // 0x1815245c9: mov rsi, r8
    rsi = v7191;

    // 0x1815245d9: or rdx, rax
    rdx = v7381;

    // 0x1815245ed: imul r13, rsi
    r13 = v7396;

    // 0x181524601: add rdx, rax
    rdx = v7440;

    // 0x181524604: sub rsi, rax
    rsi = v7432;

    // 0x18152460b: add rsi, rdx
    rsi = v7444;

    // 0x181524615: mov rax, qword ptr [rbp - 0x148]
    rax = v3129;

    // 0x18152461c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4903;

    // 0x181524623: sub rdx, rax
    rdx = t102;

    // 0x181524626: imul rdx, r10
    rdx = v7487;

    // 0x18152462a: sub rcx, rax
    rcx = t103;

    // 0x18152462d: sub rcx, rdx
    rcx = t104;

    // 0x181524630: imul rcx, r14
    rcx = v7507;

    // 0x181524634: add rcx, rdx
    rcx = t105;

    // 0x181524637: add rax, rcx
    rax = t106;

    // 0x18152463a: neg rcx
    rcx = t107;

    // 0x18152463d: imul rcx, r11
    rcx = v7535;

    // 0x181524641: add rcx, rax
    rcx = t108;

    // 0x181524655: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2857;

    // 0x18152465f: mov rax, qword ptr [rbp - 0x28]
    rax = v4995;

    // 0x181524673: mov r11, qword ptr [rbp - 0x108]
    r11 = v3012;

    // 0x18152467a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2794;

    // 0x18152468c: imul rdx, r10
    rdx = v7589;

    // 0x181524693: mov r8, rsi
    r8 = v7623;

    // 0x1815246b7: add rcx, rsi
    rcx = v7653;

    // 0x1815246d1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5013;

    // 0x1815246d8: sub rcx, rsi
    rcx = t109;

    // 0x1815246e5: add rdx, rcx
    rdx = t110;

    // 0x1815246f5: imul rdx, r10
    rdx = v7713;

    // 0x1815246f9: add rsi, rcx
    rsi = t111;

    // 0x1815246fc: add rsi, rdx
    rsi = t112;

    // 0x18152471c: add rax, rcx
    rax = v7723;

    // 0x181524736: imul rax, r10
    rax = v7803;

    // 0x181524744: imul r10, rcx
    r10 = v7809;

    // 0x181524756: imul rdx, r14
    rdx = v7817;

    // 0x181524775: sub r10, rsi
    r10 = v7823;

    // 0x181524785: imul r8, qword ptr [rbp - 0x58]
    r8 = v7863;

    // 0x18152479b: add rax, rsi
    rax = v7903;

    // 0x1815247a1: add rax, r10
    rax = v7919;

    // 0x1815247b1: add rcx, qword ptr [rbp - 0x48]
    rcx = t113;

    // 0x1815247b5: mov r12, r9
    r12 = v6563;

    // 0x1815247bf: pop rbp
    rbp = v2057;

    // 0x1803e010c: mov rsp, r12
    rsp = v7953;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6555;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6728;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6822;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6904;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6939;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7084;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7119;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7154;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7245;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7464;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7547;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v7997;

    // 0x1801a268a: mov rax, rcx
    rax = v7995;

    // 0x1801a26a1: mov r8, rbx
    r8 = v8163;

    // 0x1801a26a8: mov r13, r8
    r13 = v8173;

    // 0x1801a26af: mov rcx, r8
    rcx = v8173;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26d4: xor r13, rbx
    r13 = 0xbd881e6c10bc282c;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2739: mov rdx, r9
    rdx = v8286;

    // 0x1801a2777: mov r8, rsi
    r8 = v8330;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef00;

    // 0x18000fb79: mov r11, rdx
    r11 = v8313;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8266;

    // 0x18000fb89: mov rdx, r8
    rdx = v8362;

    // 0x18000fb90: mov r10, rdx
    r10 = v8420;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8420;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8475;

    // 0x18000fc04: mov rax, r10
    rax = v8512;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001feebf = t135;
    *(uint8_t*)0x7fff001feebe = t136;
    *(uint8_t*)0x7fff001feebd = t137;
    *(uint8_t*)0x7fff001feebc = t138;
    *(uint8_t*)0x7fff001feebb = t139;
    *(uint8_t*)0x7fff001feeba = t140;
    *(uint8_t*)0x7fff001feeb9 = t141;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t142;
    *(uint8_t*)0x7fff001feec6 = t143;
    *(uint8_t*)0x7fff001feec5 = t144;
    *(uint8_t*)0x7fff001feec4 = t145;
    *(uint8_t*)0x7fff001feec3 = t146;
    *(uint8_t*)0x7fff001feec2 = t147;
    *(uint8_t*)0x7fff001feec1 = t148;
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
    *(uint8_t*)0x7fff001feee7 = t149;
    *(uint8_t*)0x7fff001feee6 = t150;
    *(uint8_t*)0x7fff001feee5 = t151;
    *(uint8_t*)0x7fff001feee4 = t152;
    *(uint8_t*)0x7fff001feee3 = t153;
    *(uint8_t*)0x7fff001feee2 = t154;
    *(uint8_t*)0x7fff001feee1 = t155;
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
    *(uint8_t*)0x7fff001feeff = t156;
    *(uint8_t*)0x7fff001feefe = t157;
    *(uint8_t*)0x7fff001feefd = t158;
    *(uint8_t*)0x7fff001feefc = t159;
    *(uint8_t*)0x7fff001feefb = t160;
    *(uint8_t*)0x7fff001feefa = t161;
    *(uint8_t*)0x7fff001feef9 = t162;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t163;
    *(uint8_t*)0x7fff001fef0e = t164;
    *(uint8_t*)0x7fff001fef0d = t165;
    *(uint8_t*)0x7fff001fef0c = t166;
    *(uint8_t*)0x7fff001fef0b = t167;
    *(uint8_t*)0x7fff001fef0a = t168;
    *(uint8_t*)0x7fff001fef09 = t169;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t170;
    *(uint8_t*)0x7fff001fef36 = t171;
    *(uint8_t*)0x7fff001fef35 = t172;
    *(uint8_t*)0x7fff001fef34 = t173;
    *(uint8_t*)0x7fff001fef33 = t174;
    *(uint8_t*)0x7fff001fef32 = t175;
    *(uint8_t*)0x7fff001fef31 = t176;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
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
    *(uint8_t*)0x7fff001fef7f = t184;
    *(uint8_t*)0x7fff001fef7e = t185;
    *(uint8_t*)0x7fff001fef7d = t186;
    *(uint8_t*)0x7fff001fef7c = t187;
    *(uint8_t*)0x7fff001fef7b = t188;
    *(uint8_t*)0x7fff001fef7a = t189;
    *(uint8_t*)0x7fff001fef79 = t190;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t191;
    *(uint8_t*)0x7fff001fefbe = t192;
    *(uint8_t*)0x7fff001fefbd = t193;
    *(uint8_t*)0x7fff001fefbc = t194;
    *(uint8_t*)0x7fff001fefbb = t195;
    *(uint8_t*)0x7fff001fefba = t196;
    *(uint8_t*)0x7fff001fefb9 = t197;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a660b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013e226: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013e237: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18152372c: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18152373e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x36;
    *(uint8_t*)0x7fff001fed5e = 0xa8;
    *(uint8_t*)0x7fff001fed5d = 0x9d;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0xe4;
    *(uint8_t*)0x7fff001fed5a = 0x3c;
    *(uint8_t*)0x7fff001fed59 = 0xe2;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x18152374d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t198;
    *(uint8_t*)0x7fff001fecf6 = t199;
    *(uint8_t*)0x7fff001fecf5 = t200;
    *(uint8_t*)0x7fff001fecf4 = t201;
    *(uint8_t*)0x7fff001fecf3 = t202;
    *(uint8_t*)0x7fff001fecf2 = t203;
    *(uint8_t*)0x7fff001fecf1 = t204;
    *(uint64_t*)0x7fff001fecf0 = v2807;

    // 0x18152376e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t205;

    // 0x181523771: adc eax, 0
    *(bytes<0>*)<sym> = t206;

    // 0x18152378d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1b1fe753b9e717bf;

    // 0x181523790: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1815237a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1b1fe753b9e717c0;

    // 0x1815237a6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x1815237b6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5a3f8c61e3672a8c;

    // 0x1815237bd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2934;

    // 0x1815237c6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t207;
    *(uint8_t*)0x7fff001fed86 = t208;
    *(uint8_t*)0x7fff001fed85 = t209;
    *(uint8_t*)0x7fff001fed84 = t210;
    *(uint8_t*)0x7fff001fed83 = t211;
    *(uint8_t*)0x7fff001fed82 = t212;
    *(uint8_t*)0x7fff001fed81 = t213;
    *(uint64_t*)0x7fff001fed80 = v2947;

    // 0x1815237d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5a3f8c61e3672a8b;

    // 0x1815237dd: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815237f5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t214;
    *(uint8_t*)0x7fff001fed36 = t215;
    *(uint8_t*)0x7fff001fed35 = t216;
    *(uint8_t*)0x7fff001fed34 = t217;
    *(uint8_t*)0x7fff001fed33 = t218;
    *(uint8_t*)0x7fff001fed32 = t219;
    *(uint8_t*)0x7fff001fed31 = t220;
    *(uint64_t*)0x7fff001fed30 = v2999;

    // 0x181523801: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3012;

    // 0x18152380d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t221;
    *(uint8_t*)0x7fff001fed26 = t222;
    *(uint8_t*)0x7fff001fed25 = t223;
    *(uint8_t*)0x7fff001fed24 = t224;
    *(uint8_t*)0x7fff001fed23 = t225;
    *(uint8_t*)0x7fff001fed22 = t226;
    *(uint8_t*)0x7fff001fed21 = t227;
    *(uint64_t*)0x7fff001fed20 = v3025;

    // 0x18152381c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t228;
    *(uint8_t*)0x7fff001fed76 = t229;
    *(uint8_t*)0x7fff001fed75 = t230;
    *(uint8_t*)0x7fff001fed74 = t231;
    *(uint8_t*)0x7fff001fed73 = t232;
    *(uint8_t*)0x7fff001fed72 = t233;
    *(uint8_t*)0x7fff001fed71 = t234;
    *(uint64_t*)0x7fff001fed70 = v3038;

    // 0x18152382b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t235;
    *(uint8_t*)0x7fff001fed0e = t236;
    *(uint8_t*)0x7fff001fed0d = t237;
    *(uint8_t*)0x7fff001fed0c = t238;
    *(uint8_t*)0x7fff001fed0b = t239;
    *(uint8_t*)0x7fff001fed0a = t240;
    *(uint8_t*)0x7fff001fed09 = t241;
    *(uint64_t*)0x7fff001fed08 = v3051;

    // 0x18152383a: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3064;

    // 0x181523849: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t242;
    *(uint8_t*)0x7fff001fed06 = t243;
    *(uint8_t*)0x7fff001fed05 = t244;
    *(uint8_t*)0x7fff001fed04 = t245;
    *(uint8_t*)0x7fff001fed03 = t246;
    *(uint8_t*)0x7fff001fed02 = t247;
    *(uint8_t*)0x7fff001fed01 = t248;
    *(uint64_t*)0x7fff001fed00 = v3077;

    // 0x181523858: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3090;

    // 0x181523867: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t249;
    *(uint8_t*)0x7fff001fecfe = t250;
    *(uint8_t*)0x7fff001fecfd = t251;
    *(uint8_t*)0x7fff001fecfc = t252;
    *(uint8_t*)0x7fff001fecfb = t253;
    *(uint8_t*)0x7fff001fecfa = t254;
    *(uint8_t*)0x7fff001fecf9 = t255;
    *(uint64_t*)0x7fff001fecf8 = v3103;

    // 0x181523876: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3116;

    // 0x181523885: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t256;
    *(uint8_t*)0x7fff001fecee = t257;
    *(uint8_t*)0x7fff001feced = t258;
    *(uint8_t*)0x7fff001fecec = t259;
    *(uint8_t*)0x7fff001feceb = t260;
    *(uint8_t*)0x7fff001fecea = t261;
    *(uint8_t*)0x7fff001fece9 = t262;
    *(uint64_t*)0x7fff001fece8 = v3129;

    // 0x1815238fb: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3148;

    // 0x18152398a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x925389bba6e1df6c;

    // 0x18152399b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3447;

    // 0x1815239b0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3482;

    // 0x1815239b9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x9e;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xc0;
    *(uint64_t*)0x7fff001fed60 = v3499;

    // 0x1815239f3: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523a03: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3581;

    // 0x181523a24: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3610;

    // 0x181523a38: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3641;

    // 0x181523a46: cmp rsi, 0x48
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523a56: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3690;

    // 0x181523a67: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3718;

    // 0x181523a75: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x50;

    // 0x181523a84: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3767;

    // 0x181523a92: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3795;

    // 0x181523a9d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x58;

    // 0x181523aac: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3844;

    // 0x181523aba: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3872;

    // 0x181523ac5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x181523ad4: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3921;

    // 0x181523ae2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3949;

    // 0x181523aed: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x68;

    // 0x181523b08: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4015;

    // 0x181523b13: cmp rsi, 0x70
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523b6b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x50b2f5cc3a249a6;

    // 0x181523b7a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4166;

    // 0x181523b88: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4162;

    // 0x181523b8f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x46;
    *(uint8_t*)0x7fff001fed46 = 0xc;
    *(uint8_t*)0x7fff001fed45 = 0x35;
    *(uint8_t*)0x7fff001fed44 = 0xa6;
    *(uint8_t*)0x7fff001fed43 = 0xe5;
    *(uint8_t*)0x7fff001fed42 = 0x4b;
    *(uint8_t*)0x7fff001fed41 = 0xd0;
    *(uint64_t*)0x7fff001fed40 = v3547;

    // 0x181523ba7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x78;

    // 0x181523bca: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xea;
    *(uint8_t*)0x7fff001fed7e = 0xe;
    *(uint8_t*)0x7fff001fed7d = 0x4e;
    *(uint8_t*)0x7fff001fed7c = 0xbb;
    *(uint8_t*)0x7fff001fed7b = 0x9e;
    *(uint8_t*)0x7fff001fed7a = 0x9b;
    *(uint8_t*)0x7fff001fed79 = 0xc0;
    *(uint64_t*)0x7fff001fed78 = v2857;

    // 0x181523c09: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4352;

    // 0x181523c14: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523d36: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x181523dad: mov qword ptr [r13 + r9], rcx
    *(uint8_t*)0x7fff001fedff = 0xad;
    *(uint8_t*)0x7fff001fedfe = 0x31;
    *(uint8_t*)0x7fff001fedfd = 0xa8;
    *(uint8_t*)0x7fff001fedfc = 0x84;
    *(uint8_t*)0x7fff001fedfb = 0xb1;
    *(uint8_t*)0x7fff001fedfa = 0x98;
    *(uint8_t*)0x7fff001fedf9 = 0x4f;
    *(uint64_t*)0x7fff001fedf8 = v4837;

    // 0x181523dc6: cmp rax, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x181523ddb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xad;
    *(uint8_t*)0x7fff001fed4e = 0x31;
    *(uint8_t*)0x7fff001fed4d = 0xa8;
    *(uint8_t*)0x7fff001fed4c = 0x84;
    *(uint8_t*)0x7fff001fed4b = 0xb1;
    *(uint8_t*)0x7fff001fed4a = 0x98;
    *(uint8_t*)0x7fff001fed49 = 0x4f;
    *(uint64_t*)0x7fff001fed48 = v4886;

    // 0x181523dee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0x31;
    *(uint8_t*)0x7fff001fed8d = 0xa8;
    *(uint8_t*)0x7fff001fed8c = 0x84;
    *(uint8_t*)0x7fff001fed8b = 0xb1;
    *(uint8_t*)0x7fff001fed8a = 0x98;
    *(uint8_t*)0x7fff001fed89 = 0x4f;
    *(uint64_t*)0x7fff001fed88 = v4903;

    // 0x181523e01: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xad;
    *(uint8_t*)0x7fff001fedce = 0x31;
    *(uint8_t*)0x7fff001fedcd = 0xa8;
    *(uint8_t*)0x7fff001fedcc = 0x84;
    *(uint8_t*)0x7fff001fedcb = 0xb1;
    *(uint8_t*)0x7fff001fedca = 0x98;
    *(uint8_t*)0x7fff001fedc9 = 0x4f;
    *(uint64_t*)0x7fff001fedc8 = v4920;

    // 0x181523e11: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xad;
    *(uint8_t*)0x7fff001fed9e = 0x31;
    *(uint8_t*)0x7fff001fed9d = 0xa8;
    *(uint8_t*)0x7fff001fed9c = 0x84;
    *(uint8_t*)0x7fff001fed9b = 0xb1;
    *(uint8_t*)0x7fff001fed9a = 0x98;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v4937;

    // 0x181523e20: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x31;
    *(uint8_t*)0x7fff001fedad = 0xa8;
    *(uint8_t*)0x7fff001fedac = 0x84;
    *(uint8_t*)0x7fff001fedab = 0xb1;
    *(uint8_t*)0x7fff001fedaa = 0x98;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v4952;

    // 0x181523e2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xad;
    *(uint8_t*)0x7fff001fedbe = 0x31;
    *(uint8_t*)0x7fff001fedbd = 0xa8;
    *(uint8_t*)0x7fff001fedbc = 0x84;
    *(uint8_t*)0x7fff001fedbb = 0xb1;
    *(uint8_t*)0x7fff001fedba = 0x98;
    *(uint8_t*)0x7fff001fedb9 = 0x4f;
    *(uint64_t*)0x7fff001fedb8 = v4967;

    // 0x181523e3b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0x31;
    *(uint8_t*)0x7fff001fedb5 = 0xa8;
    *(uint8_t*)0x7fff001fedb4 = 0x84;
    *(uint8_t*)0x7fff001fedb3 = 0xb1;
    *(uint8_t*)0x7fff001fedb2 = 0x98;
    *(uint8_t*)0x7fff001fedb1 = 0x4f;
    *(uint64_t*)0x7fff001fedb0 = v4982;

    // 0x181523e4b: and eax, ebx
    *(bytes<0>*)<sym> = t264;

    // 0x181523f09: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5206;

    // 0x181523f1a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t265;
    *(uint8_t*)0x7fff001feda6 = t266;
    *(uint8_t*)0x7fff001feda5 = t267;
    *(uint8_t*)0x7fff001feda4 = t268;
    *(uint8_t*)0x7fff001feda3 = t269;
    *(uint8_t*)0x7fff001feda2 = t270;
    *(uint8_t*)0x7fff001feda1 = t271;
    *(uint64_t*)0x7fff001feda0 = v5013;

    // 0x181523f32: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xb9;
    *(uint8_t*)0x7fff001fedd6 = 0x4d;
    *(uint8_t*)0x7fff001fedd5 = 0x2f;
    *(uint8_t*)0x7fff001fedd4 = 0xcf;
    *(uint8_t*)0x7fff001fedd3 = 0xdb;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0xfc;
    *(uint64_t*)0x7fff001fedd0 = v5259;

    // 0x181523f46: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xad;
    *(uint8_t*)0x7fff001fee0e = 0x31;
    *(uint8_t*)0x7fff001fee0d = 0xa8;
    *(uint8_t*)0x7fff001fee0c = 0x84;
    *(uint8_t*)0x7fff001fee0b = 0xb1;
    *(uint8_t*)0x7fff001fee0a = 0x98;
    *(uint8_t*)0x7fff001fee09 = 0x4f;
    *(uint64_t*)0x7fff001fee08 = v4995;

    // 0x181523f81: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xa6;
    *(uint8_t*)0x7fff001fede6 = 0x6b;
    *(uint8_t*)0x7fff001fede5 = 0x51;
    *(uint8_t*)0x7fff001fede4 = 0x7d;
    *(uint8_t*)0x7fff001fede3 = 0x14;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0x9b;
    *(uint64_t*)0x7fff001fede0 = v5366;

    // 0x181523fb6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5430;

    // 0x181523fc4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xd3;
    *(uint8_t*)0x7fff001fed96 = 0x63;
    *(uint8_t*)0x7fff001fed95 = 0x51;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0xc3;
    *(uint8_t*)0x7fff001fed91 = 0x15;
    *(uint64_t*)0x7fff001fed90 = v5459;

    // 0x1815240b0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5727;

    // 0x1815240fa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4115c7db25747617;

    // 0x18152410e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5834;

    // 0x181524141: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x4b;
    *(uint8_t*)0x7fff001fedc6 = 0xc;
    *(uint8_t*)0x7fff001fedc5 = 0x4a;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0x58;
    *(uint8_t*)0x7fff001fedc2 = 0xed;
    *(uint8_t*)0x7fff001fedc1 = 0x4d;
    *(uint64_t*)0x7fff001fedc0 = v5905;

    // 0x181524229: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6171;

    // 0x181524270: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xee8ce4d297d19998;

    // 0x1815242cd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6283;

    // 0x1815242e8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t272;
    *(uint8_t*)0x7fff001fedee = t273;
    *(uint8_t*)0x7fff001feded = t274;
    *(uint8_t*)0x7fff001fedec = t275;
    *(uint8_t*)0x7fff001fedeb = t276;
    *(uint8_t*)0x7fff001fedea = t277;
    *(uint8_t*)0x7fff001fede9 = t278;
    *(uint64_t*)0x7fff001fede8 = v6431;

    // 0x181524325: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6513;

    // 0x18152434b: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t279;
    *(uint8_t*)0x7fff001fee46 = t280;
    *(uint8_t*)0x7fff001fee45 = t281;
    *(uint8_t*)0x7fff001fee44 = t282;
    *(uint8_t*)0x7fff001fee43 = t283;
    *(uint8_t*)0x7fff001fee42 = t284;
    *(uint8_t*)0x7fff001fee41 = t285;
    *(uint64_t*)0x7fff001fee40 = v6439;

    // 0x18152434e: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
    *(uint64_t*)0x7fff001fee48 = v6555;

    // 0x18152435a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6589;

    // 0x1815243db: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t293;
    *(uint8_t*)0x7fff001fee7e = t294;
    *(uint8_t*)0x7fff001fee7d = t295;
    *(uint8_t*)0x7fff001fee7c = t296;
    *(uint8_t*)0x7fff001fee7b = t297;
    *(uint8_t*)0x7fff001fee7a = t298;
    *(uint8_t*)0x7fff001fee79 = t299;
    *(uint64_t*)0x7fff001fee78 = v6728;

    // 0x18152441d: mov qword ptr [r9 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v6822;

    // 0x18152445d: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x43;
    *(uint8_t*)0x7fff001feec6 = 0x52;
    *(uint8_t*)0x7fff001feec5 = 0x20;
    *(uint8_t*)0x7fff001feec4 = 0x2c;
    *(uint8_t*)0x7fff001feec3 = 0xb7;
    *(uint8_t*)0x7fff001feec2 = 0xe6;
    *(uint8_t*)0x7fff001feec1 = 0x75;
    *(uint64_t*)0x7fff001feec0 = v6904;

    // 0x181524479: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t300;
    *(uint8_t*)0x7fff001feefe = t301;
    *(uint8_t*)0x7fff001feefd = t302;
    *(uint8_t*)0x7fff001feefc = t303;
    *(uint8_t*)0x7fff001feefb = t304;
    *(uint8_t*)0x7fff001feefa = t305;
    *(uint8_t*)0x7fff001feef9 = t306;
    *(uint64_t*)0x7fff001feef8 = v6939;

    // 0x1815244e7: mov qword ptr [r9 + 0xc0], rdx
    *(uint64_t*)0x7fff001fef00 = v7049;

    // 0x181524506: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
    *(uint64_t*)0x7fff001fef30 = v7084;

    // 0x181524521: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7119;

    // 0x181524540: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
    *(uint64_t*)0x7fff001fef60 = v7154;

    // 0x181524587: mov qword ptr [r9 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t321;
    *(uint8_t*)0x7fff001fef7e = t322;
    *(uint8_t*)0x7fff001fef7d = t323;
    *(uint8_t*)0x7fff001fef7c = t324;
    *(uint8_t*)0x7fff001fef7b = t325;
    *(uint8_t*)0x7fff001fef7a = t326;
    *(uint8_t*)0x7fff001fef79 = t327;
    *(uint64_t*)0x7fff001fef78 = v7245;

    // 0x1815245ab: cmp bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815245b3: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18152460e: mov qword ptr [r9 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7464;

    // 0x181524644: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t328;
    *(uint8_t*)0x7fff001fefbe = t329;
    *(uint8_t*)0x7fff001fefbd = t330;
    *(uint8_t*)0x7fff001fefbc = t331;
    *(uint8_t*)0x7fff001fefbb = t332;
    *(uint8_t*)0x7fff001fefba = t333;
    *(uint8_t*)0x7fff001fefb9 = t334;
    *(uint64_t*)0x7fff001fefb8 = v7547;

    // 0x1815246ba: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7665;

    // 0x1815246ff: mov qword ptr [r9 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t335;
    *(uint8_t*)0x7fff001fefe6 = t336;
    *(uint8_t*)0x7fff001fefe5 = t337;
    *(uint8_t*)0x7fff001fefe4 = t338;
    *(uint8_t*)0x7fff001fefe3 = t339;
    *(uint8_t*)0x7fff001fefe2 = t340;
    *(uint8_t*)0x7fff001fefe1 = t341;
    *(uint64_t*)0x7fff001fefe0 = v7743;

    // 0x181524725: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7784;

    // 0x1803e010f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0114;

    // 0x1803e011c: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0121;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t342;
    *(uint8_t*)0x7fff001feff6 = t343;
    *(uint8_t*)0x7fff001feff5 = t344;
    *(uint8_t*)0x7fff001feff4 = t345;
    *(uint8_t*)0x7fff001feff3 = t346;
    *(uint8_t*)0x7fff001feff2 = t347;
    *(uint8_t*)0x7fff001feff1 = t348;
    *(uint64_t*)0x7fff001feff0 = v8003;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t349;
    *(uint8_t*)0x7fff001fefee = t350;
    *(uint8_t*)0x7fff001fefed = t351;
    *(uint8_t*)0x7fff001fefec = t352;
    *(uint8_t*)0x7fff001fefeb = t353;
    *(uint8_t*)0x7fff001fefea = t354;
    *(uint8_t*)0x7fff001fefe9 = t355;
    *(uint64_t*)0x7fff001fefe8 = v8007;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t356;
    *(uint8_t*)0x7fff001fefe6 = t357;
    *(uint8_t*)0x7fff001fefe5 = t358;
    *(uint8_t*)0x7fff001fefe4 = t359;
    *(uint8_t*)0x7fff001fefe3 = t360;
    *(uint8_t*)0x7fff001fefe2 = t361;
    *(uint8_t*)0x7fff001fefe1 = t362;
    *(uint64_t*)0x7fff001fefe0 = v8027;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8017;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t363;
    *(uint8_t*)0x7fff001fefd6 = t364;
    *(uint8_t*)0x7fff001fefd5 = t365;
    *(uint8_t*)0x7fff001fefd4 = t366;
    *(uint8_t*)0x7fff001fefd3 = t367;
    *(uint8_t*)0x7fff001fefd2 = t368;
    *(uint8_t*)0x7fff001fefd1 = t369;
    *(uint64_t*)0x7fff001fefd0 = v8023;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t370;
    *(uint8_t*)0x7fff001fefce = t371;
    *(uint8_t*)0x7fff001fefcd = t372;
    *(uint8_t*)0x7fff001fefcc = t373;
    *(uint8_t*)0x7fff001fefcb = t374;
    *(uint8_t*)0x7fff001fefca = t375;
    *(uint8_t*)0x7fff001fefc9 = t376;
    *(uint64_t*)0x7fff001fefc8 = v7981;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t377;
    *(uint8_t*)0x7fff001fefc6 = t378;
    *(uint8_t*)0x7fff001fefc5 = t379;
    *(uint8_t*)0x7fff001fefc4 = t380;
    *(uint8_t*)0x7fff001fefc3 = t381;
    *(uint8_t*)0x7fff001fefc2 = t382;
    *(uint8_t*)0x7fff001fefc1 = t383;
    *(uint64_t*)0x7fff001fefc0 = v8037;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t384;
    *(uint8_t*)0x7fff001fefbe = t385;
    *(uint8_t*)0x7fff001fefbd = t386;
    *(uint8_t*)0x7fff001fefbc = t387;
    *(uint8_t*)0x7fff001fefbb = t388;
    *(uint8_t*)0x7fff001fefba = t389;
    *(uint8_t*)0x7fff001fefb9 = t390;
    *(uint64_t*)0x7fff001fefb8 = v8015;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8165;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = 0x1a;
    *(uint8_t*)0x7fff001fef5e = 0x13;
    *(uint8_t*)0x7fff001fef5d = 0xe0;
    *(uint8_t*)0x7fff001fef5c = 0xf5;
    *(uint8_t*)0x7fff001fef5b = 0x23;
    *(uint8_t*)0x7fff001fef5a = 0x9;
    *(uint8_t*)0x7fff001fef59 = 0xb0;
    *(uint64_t*)0x7fff001fef58 = v8286;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = 0x5b;
    *(uint8_t*)0x7fff001fefa6 = 0x5c;
    *(uint8_t*)0x7fff001fefa5 = 0x7d;
    *(uint8_t*)0x7fff001fefa4 = 0x4;
    *(uint8_t*)0x7fff001fefa3 = 0x91;
    *(uint8_t*)0x7fff001fefa2 = 0x3e;
    *(uint8_t*)0x7fff001fefa1 = 0x7c;
    *(uint64_t*)0x7fff001fefa0 = v8337;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef17 = 0x8b;
    *(uint8_t*)0x7fff001fef16 = 0x98;
    *(uint8_t*)0x7fff001fef15 = 0x95;
    *(uint8_t*)0x7fff001fef14 = 0xff;
    *(uint8_t*)0x7fff001fef13 = 0x4e;
    *(uint8_t*)0x7fff001fef12 = 0x87;
    *(uint8_t*)0x7fff001fef11 = 0xdb;
    *(uint64_t*)0x7fff001fef10 = v8330;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef0f = t370;
    *(uint8_t*)0x7fff001fef0e = t371;
    *(uint8_t*)0x7fff001fef0d = t372;
    *(uint8_t*)0x7fff001fef0c = t373;
    *(uint8_t*)0x7fff001fef0b = t374;
    *(uint8_t*)0x7fff001fef0a = t375;
    *(uint8_t*)0x7fff001fef09 = t376;
    *(uint64_t*)0x7fff001fef08 = v7981;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef07 = 0x43;
    *(uint8_t*)0x7fff001fef06 = 0x52;
    *(uint8_t*)0x7fff001fef05 = 0x20;
    *(uint8_t*)0x7fff001fef04 = 0x2c;
    *(uint8_t*)0x7fff001fef03 = 0xb7;
    *(uint8_t*)0x7fff001fef02 = 0xe6;
    *(uint8_t*)0x7fff001fef01 = 0x75;
    *(uint64_t*)0x7fff001fef00 = v8163;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
