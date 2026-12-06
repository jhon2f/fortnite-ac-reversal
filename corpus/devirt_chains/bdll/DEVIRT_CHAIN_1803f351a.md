# Devirtualized pseudocode — chain bdll_1803f351a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f351a` |
| seed | `0x2a8afb18b2f28740` |
| insns_emulated | `1025` |
| expected_insns | `933` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 922 |
| raw mem_writes | 1063 |
| stmts after lifting | 1985 |
| constant-only writes before fold | 1157 |
| constant-only writes after fold  | 1157 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 571 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xb407635250182e00
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2844)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = (v3501 - v3503)
    t4 = (v3653 + v3032)
    t5 = (v3670 - v3660)
    t6 = (v3696 + v3688)
    t7 = (v3706 + v3660)
    t8 = (v4170 - v3071)
    t9 = (v3071 - v3499)
   t10 = (v4207 + v4197)
   t11 = (v4222 + v4214)
   t12 = (v4234 + v4197)
   t13 = (v4241 - v4249)
   t14 = (v4261 + v4253)
   t15 = (v4279 ^ v4275)
   t16 = (v4281 * v4275)
   t17 = (v4292 >> 0x3c)
   t18 = (v4301 >> 0x20)
   t19 = (v4303 >> (zext<64>(extract<7:0>(v4294)) & 0x3f))
   t20 = (v4310 ^ v4288)
   t21 = (v4325 * v4275)
   t22 = (v4340 ^ v4338)
   t23 = (v4344 * v4338)
   t24 = (v4355 >> 0x3c)
   t25 = (v4364 >> 0x20)
   t26 = (v4366 >> (zext<64>(extract<7:0>(v4357)) & 0x3f))
   t27 = (v4373 ^ v4351)
   t28 = (v4389 ^ v4387)
   t29 = (v4391 * v4387)
   t30 = (v4402 >> 0x3c)
   t31 = (v4411 >> 0x20)
   t32 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
   t33 = (v4380 * v4338)
   t34 = (v4420 ^ v4398)
   t35 = (v4431 * v4387)
   t36 = (v4438 ^ v4427)
   t37 = (v4451 ^ v4449)
   t38 = (v4453 * v4449)
   t39 = (v4464 >> 0x3c)
   t40 = (v4473 >> 0x20)
   t41 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t42 = (v4489 ^ v4442)
   t43 = (v4482 ^ v4460)
   t44 = (v4498 * v4449)
   t45 = (v4505 ^ v4427)
   t46 = (v4516 ^ v4509)
   t47 = (v4317 + v2782)
   t48 = (v4525 + 0xffffffffffffffa0)
   t49 = -(v4317)
   t50 = (v4336 ^ v4427)
   t51 = (v4565 + v4547)
   t52 = (v4518 | v4491)
   t53 = concat(0x0, ((v4587 == 1) ? 0x1 : 0x0))
   t54 = (v4593 ^ v4591)
   t55 = (v4595 * v4591)
   t56 = (v4606 >> 0x3c)
   t57 = (v4615 >> 0x20)
   t58 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t59 = (v4624 ^ v4602)
   t60 = (v4631 * v4591)
   t61 = (v4638 ^ v4427)
   t62 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4710)
   t64 = (v4567 * v4718)
   t65 = (v4891 - v4876)
   t66 = (v4914 + v4876)
   t67 = (v5110 - v5102)
   t68 = (v5120 + v5112)
   t69 = (v5347 - v5134)
   t70 = (v5547 - v5134)
   t71 = (v5609 + v5557)
   t72 = (v5806 - v5798)
   t73 = (v5988 - v5134)
   t74 = (v6058 + v6050)
   t75 = (v5798 + v5997)
   t76 = (v6084 + v6076)
   t77 = (v6121 - v6123)
   t78 = (v6135 * v6125)
   t79 = (v6123 + v6137)
   t80 = -(v6141)
   t81 = (v6141 + v6161)
   t82 = (v6137 + v6161)
   t83 = (v6125 - v6175)
   t84 = (v6149 - v6199)
   t85 = -(v6267)
   t86 = concat(extract<63:8>(v6199), 0x1)
   t87 = concat(extract<63:8>(v6199), 0xab)
   t88 = zext<?>(v6398)
   t89 = zext<?>(v6417)
   t90 = zext<?>(v6445)
   t91 = (v6453 - v6455)
   t92 = zext<?>(v6465)
   t93 = (v6473 * v6457)
   t94 = (v6482 + v6455)
   t95 = (v6519 * v6133)
   t96 = (v6527 - v6521)
   t97 = (v6543 + v6521)
   t98 = (v6511 - v6549)
   t99 = (v6571 - v6549)
  t100 = (v6601 + v6599)
  t101 = -(v6661)
  t102 = (v6741 * v6743)
  t103 = (v6749 * v6743)
  t104 = (v6755 - v6757)
  t105 = (v6743 * v6759)
  t106 = (v6757 + v6767)
  t107 = (v6779 - v6771)
  t108 = (v6767 + v6791)
  t109 = (v6759 - v6795)
  t110 = (v6811 - v4547)
  t111 = (v6821 + v6813)
  t112 = (v6831 + v6751)
  t113 = (v6751 - v6841)
  t114 = (v6886 + v6878)
  t115 = (v6781 - v6791)
  t116 = (v6791 + v6771)
  t117 = (v6944 - v6771)
  t118 = (v6946 - v6791)
  t119 = (v7087 - v7079)
  t120 = (v7097 + v7089)
  t121 = (v7119 + v7111)
  t122 = (v7143 + v7135)
  t123 = (v7206 + v7079)
  t124 = (v7216 - v7208)
  t125 = (v7234 + v7226)
  t126 = (v7256 + v7248)
  t127 = (v7079 + v2792)
  t128 = (v7356 + v7348)
  t129 = (v6745 + v2818)
  t130 = (v7398 + v6841)
  t131 = (v7454 + v7446)
  t132 = (v7456 + v6100)
  t133 = (v7618 * v7616)
  t134 = (v7624 >> 0x20)
  t135 = (v7633 >> 0x3c)
  t136 = (v7626 >> (zext<64>(extract<7:0>(v7635)) & 0x3f))
  t137 = (v7642 ^ v7620)
  t138 = (v7649 * v7616)
  t139 = (v7656 ^ v7614)
  t140 = (v7667 * v7660)
  t141 = (v7673 ^ v7669)
  t142 = (v7660 * v7690)
  t143 = (v7696 ^ v7692)
  t144 = (v7715 * v7612)
  t145 = extract<127:64>((zext<?>(v7715) * zext<?>(v7612)))
  t146 = extract<63:0>(bvudiv(concat(v7718, v7717), zext<?>(v7504)))
  t147 = extract<63:0>(bvurem(concat(v7718, v7717), zext<?>(v7504)))
  t148 = extract<63:56>(v2059)
  t149 = extract<55:48>(v2059)
  t150 = extract<47:40>(v2059)
  t151 = extract<39:32>(v2059)
  t152 = extract<31:24>(v2059)
  t153 = extract<23:16>(v2059)
  t154 = extract<15:8>(v2059)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2247)
  t205 = extract<55:48>(v2247)
  t206 = extract<47:40>(v2247)
  t207 = extract<39:32>(v2247)
  t208 = extract<31:24>(v2247)
  t209 = extract<23:16>(v2247)
  t210 = extract<15:8>(v2247)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2805)
  t233 = extract<55:48>(v2805)
  t234 = extract<47:40>(v2805)
  t235 = extract<39:32>(v2805)
  t236 = extract<31:24>(v2805)
  t237 = extract<23:16>(v2805)
  t238 = extract<15:8>(v2805)
  t239 = extract<63:56>(v2831)
  t240 = extract<55:48>(v2831)
  t241 = extract<47:40>(v2831)
  t242 = extract<39:32>(v2831)
  t243 = extract<31:24>(v2831)
  t244 = extract<23:16>(v2831)
  t245 = extract<15:8>(v2831)
  t246 = extract<63:56>(v2967)
  t247 = extract<55:48>(v2967)
  t248 = extract<47:40>(v2967)
  t249 = extract<39:32>(v2967)
  t250 = extract<31:24>(v2967)
  t251 = extract<23:16>(v2967)
  t252 = extract<15:8>(v2967)
  t253 = extract<63:56>(v2980)
  t254 = extract<55:48>(v2980)
  t255 = extract<47:40>(v2980)
  t256 = extract<39:32>(v2980)
  t257 = extract<31:24>(v2980)
  t258 = extract<23:16>(v2980)
  t259 = extract<15:8>(v2980)
  t260 = extract<63:56>(v2993)
  t261 = extract<55:48>(v2993)
  t262 = extract<47:40>(v2993)
  t263 = extract<39:32>(v2993)
  t264 = extract<31:24>(v2993)
  t265 = extract<23:16>(v2993)
  t266 = extract<15:8>(v2993)
  t267 = extract<63:56>(v3006)
  t268 = extract<55:48>(v3006)
  t269 = extract<47:40>(v3006)
  t270 = extract<39:32>(v3006)
  t271 = extract<31:24>(v3006)
  t272 = extract<23:16>(v3006)
  t273 = extract<15:8>(v3006)
  t274 = extract<63:56>(v3032)
  t275 = extract<55:48>(v3032)
  t276 = extract<47:40>(v3032)
  t277 = extract<39:32>(v3032)
  t278 = extract<31:24>(v3032)
  t279 = extract<23:16>(v3032)
  t280 = extract<15:8>(v3032)
  t281 = extract<63:56>(v3045)
  t282 = extract<55:48>(v3045)
  t283 = extract<47:40>(v3045)
  t284 = extract<39:32>(v3045)
  t285 = extract<31:24>(v3045)
  t286 = extract<23:16>(v3045)
  t287 = extract<15:8>(v3045)
  t288 = extract<63:56>(v3708)
  t289 = extract<55:48>(v3708)
  t290 = extract<47:40>(v3708)
  t291 = extract<39:32>(v3708)
  t292 = extract<31:24>(v3708)
  t293 = extract<23:16>(v3708)
  t294 = extract<15:8>(v3708)
  t295 = extract<63:56>(v3753)
  t296 = extract<55:48>(v3753)
  t297 = extract<47:40>(v3753)
  t298 = extract<39:32>(v3753)
  t299 = extract<31:24>(v3753)
  t300 = extract<23:16>(v3753)
  t301 = extract<15:8>(v3753)
  t302 = extract<63:56>(v4547)
  t303 = extract<55:48>(v4547)
  t304 = extract<47:40>(v4547)
  t305 = extract<39:32>(v4547)
  t306 = extract<31:24>(v4547)
  t307 = extract<23:16>(v4547)
  t308 = extract<15:8>(v4547)
  t309 = (v4642 - v4649)
  t310 = (extract<31:0>(v4668) & extract<31:0>(v4589))
  t311 = extract<63:56>(v4711)
  t312 = extract<55:48>(v4711)
  t313 = extract<47:40>(v4711)
  t314 = extract<39:32>(v4711)
  t315 = extract<31:24>(v4710)
  t316 = extract<23:16>(v4710)
  t317 = extract<15:8>(v4710)
  t318 = extract<63:56>(v6100)
  t319 = extract<55:48>(v6100)
  t320 = extract<47:40>(v6100)
  t321 = extract<39:32>(v6100)
  t322 = extract<31:24>(v6100)
  t323 = extract<23:16>(v6100)
  t324 = extract<15:8>(v6100)
  t325 = extract<63:56>(v6108)
  t326 = extract<55:48>(v6108)
  t327 = extract<47:40>(v6108)
  t328 = extract<39:32>(v6108)
  t329 = extract<31:24>(v6108)
  t330 = extract<23:16>(v6108)
  t331 = extract<15:8>(v6108)
  t332 = extract<63:56>(v6315)
  t333 = extract<55:48>(v6315)
  t334 = extract<47:40>(v6315)
  t335 = extract<39:32>(v6315)
  t336 = extract<31:24>(v6315)
  t337 = extract<23:16>(v6315)
  t338 = extract<15:8>(v6315)
  t339 = (v4710 & 0xaa)
  t340 = (0xab & v6398)
  t341 = (0xab & v6417)
  t342 = (v6445 & 0x1)
  t343 = extract<63:56>(v6486)
  t344 = extract<55:48>(v6486)
  t345 = extract<47:40>(v6486)
  t346 = extract<39:32>(v6486)
  t347 = extract<31:24>(v6486)
  t348 = extract<23:16>(v6486)
  t349 = extract<15:8>(v6486)
  t350 = extract<63:56>(v6722)
  t351 = extract<55:48>(v6722)
  t352 = extract<47:40>(v6722)
  t353 = extract<39:32>(v6722)
  t354 = extract<31:24>(v6722)
  t355 = extract<23:16>(v6722)
  t356 = extract<15:8>(v6722)
  t357 = extract<63:56>(v6841)
  t358 = extract<55:48>(v6841)
  t359 = extract<47:40>(v6841)
  t360 = extract<39:32>(v6841)
  t361 = extract<31:24>(v6841)
  t362 = extract<23:16>(v6841)
  t363 = extract<15:8>(v6841)
  t364 = extract<63:56>(v7036)
  t365 = extract<55:48>(v7036)
  t366 = extract<47:40>(v7036)
  t367 = extract<39:32>(v7036)
  t368 = extract<31:24>(v7036)
  t369 = extract<23:16>(v7036)
  t370 = extract<15:8>(v7036)
  t371 = extract<63:56>(v7366)
  t372 = extract<55:48>(v7366)
  t373 = extract<47:40>(v7366)
  t374 = extract<39:32>(v7366)
  t375 = extract<31:24>(v7366)
  t376 = extract<23:16>(v7366)
  t377 = extract<15:8>(v7366)
  t378 = extract<63:56>(v7540)
  t379 = extract<55:48>(v7540)
  t380 = extract<47:40>(v7540)
  t381 = extract<39:32>(v7540)
  t382 = extract<31:24>(v7540)
  t383 = extract<23:16>(v7540)
  t384 = extract<15:8>(v7540)
  t385 = extract<63:56>(v7498)
  t386 = extract<55:48>(v7498)
  t387 = extract<47:40>(v7498)
  t388 = extract<39:32>(v7498)
  t389 = extract<31:24>(v7498)
  t390 = extract<23:16>(v7498)
  t391 = extract<15:8>(v7498)
  t392 = extract<63:56>(v7532)
  t393 = extract<55:48>(v7532)
  t394 = extract<47:40>(v7532)
  t395 = extract<39:32>(v7532)
  t396 = extract<31:24>(v7532)
  t397 = extract<23:16>(v7532)
  t398 = extract<15:8>(v7532)
  t399 = (v7526 & v7675)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c22a98: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f5a30f: mov rbp, rsp
    rbp = v2770;

    // 0x180f5a319: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f5a321: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f5a32d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f5a336: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f5a342: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180f5a34a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180f5a356: mov rdi, rax
    rdi = v2848;

    // 0x180f5a359: mov r13, rax
    r13 = v2848;

    // 0x180f5a35c: sub rdi, rdx
    rdi = t1;

    // 0x180f5a396: mov r14, rax
    r14 = v2912;

    // 0x180f5a3aa: setb bl
    rbx = t2;

    // 0x180f5a3b0: or bl, r8b
    rbx = t2;

    // 0x180f5a3bf: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f5a3ce: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180f5a3da: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180f5a3e6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f5a404: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180f5a413: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180f5a422: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180f5a42e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180f5a444: mov r11, rdi
    r11 = v3073;

    // 0x180f5a451: mov rdx, rdi
    rdx = v3073;

    // 0x180f5a465: mov rax, r13
    rax = v2852;

    // 0x180f5a468: add r10, rdx
    r10 = v3127;

    // 0x180f5a46b: imul r10, r14
    r10 = v3137;

    // 0x180f5a4a8: mov r12, rdi
    r12 = v3073;

    // 0x180f5a4c3: or rbx, r12
    rbx = v3195;

    // 0x180f5a4c6: mov r14, rdi
    r14 = v3073;

    // 0x180f5a4ec: add r11, rbx
    r11 = v3311;

    // 0x180f5a4f6: add r11, r10
    r11 = v3145;

    // 0x180f5a523: mov r12, qword ptr [rbp - 0x70]
    r12 = v2818;

    // 0x180f5a53b: add rbx, r14
    rbx = v3395;

    // 0x180f5a549: mov r13, r8
    r13 = v2893;

    // 0x180f5a571: mov rbx, r8
    rbx = v3452;

    // 0x180f5a588: mov r14, rax
    r14 = v3135;

    // 0x180f5a58b: mov r10, rax
    r10 = v3135;

    // 0x180f5a58e: mov rax, qword ptr [rbp - 0x20]
    rax = v2980;

    // 0x180f5a592: sub r10, rax
    r10 = t3;

    // 0x180f5a5b1: add r11, r8
    r11 = v3523;

    // 0x180f5a5b8: mov r9, r12
    r9 = v3383;

    // 0x180f5a5eb: mov rax, qword ptr [rbp - 0x38]
    rax = v2912;

    // 0x180f5a5ef: imul r11, rax
    r11 = v3590;

    // 0x180f5a607: add r9, r11
    r9 = v3617;

    // 0x180f5a617: add r10, rcx
    r10 = t4;

    // 0x180f5a62e: sub r11, r10
    r11 = t5;

    // 0x180f5a63b: add rbx, r11
    rbx = t6;

    // 0x180f5a648: add rcx, r10
    rcx = t7;

    // 0x180f5a665: add rbx, rcx
    rbx = v3708;

    // 0x180f5a696: imul r9, rax
    r9 = v3800;

    // 0x180f5a6ce: sub r10, r11
    r10 = v3860;

    // 0x180f5a6e1: add r9, r11
    r9 = v3886;

    // 0x180f5a6e8: add r9, rbx
    r9 = v3894;

    // 0x180f5a6f8: mov r8, qword ptr [rbp - 0x48]
    r8 = v3058;

    // 0x180f5a6fc: sub r10, r8
    r10 = v3916;

    // 0x180f5a70c: imul r11, rax
    r11 = v3935;

    // 0x180f5a724: sub r10, r8
    r10 = v3949;

    // 0x180f5a73b: add rbx, r11
    rbx = v3943;

    // 0x180f5a73e: lea r10, [rbx + r8]
    r10 = v3997;

    // 0x180f5a749: add rbx, r10
    rbx = v4005;

    // 0x180f5a767: mov r10, r14
    r10 = v3499;

    // 0x180f5a77d: imul r11, rax
    r11 = v4069;

    // 0x180f5a7af: add r9, rbx
    r9 = v4124;

    // 0x180f5a7c7: mov r9, r14
    r9 = v3499;

    // 0x180f5a7ca: sub r9, rsi
    r9 = t8;

    // 0x180f5a7d2: mov rcx, qword ptr [r9 + rsi]
    rcx = v3542;

    // 0x180f5a7dd: sub rsi, r14
    rsi = t9;

    // 0x180f5a7ed: add rcx, rsi
    rcx = t10;

    // 0x180f5a7fa: add r8, rcx
    r8 = t11;

    // 0x180f5a80a: add rcx, rsi
    rcx = t12;

    // 0x180f5a80d: imul r8, rax
    r8 = v4224;

    // 0x180f5a811: sub rcx, r8
    rcx = t13;

    // 0x180f5a81e: add rsi, rcx
    rsi = t14;

    // 0x180f5a82f: mov r11, qword ptr [rbp - 0x18]
    r11 = v2993;

    // 0x180f5a833: mov r10, r11
    r10 = v4277;

    // 0x180f5a836: xor r10, r9
    r10 = t15;

    // 0x180f5a839: imul r10, r9
    r10 = t16;

    // 0x180f5a83d: mov rcx, r10
    rcx = v4288;

    // 0x180f5a840: shr rcx, 0x3c
    rcx = t17;

    // 0x180f5a844: mov rbx, r10
    rbx = v4288;

    // 0x180f5a847: shr rbx, 0x20
    rbx = t18;

    // 0x180f5a84b: shr rbx, cl
    rbx = t19;

    // 0x180f5a84e: add rsi, r8
    rsi = v4249;

    // 0x180f5a851: xor rbx, r10
    rbx = t20;

    // 0x180f5a854: imul rbx, r9
    rbx = t21;

    // 0x180f5a858: mov r14, rbx
    r14 = v4332;

    // 0x180f5a865: mov r9, r11
    r9 = v4277;

    // 0x180f5a868: mov r12, r11
    r12 = v4277;

    // 0x180f5a86b: xor r9, r8
    r9 = t22;

    // 0x180f5a86e: imul r9, r8
    r9 = t23;

    // 0x180f5a872: mov rcx, r9
    rcx = v4351;

    // 0x180f5a875: shr rcx, 0x3c
    rcx = t24;

    // 0x180f5a879: mov r10, r9
    r10 = v4351;

    // 0x180f5a87c: shr r10, 0x20
    r10 = t25;

    // 0x180f5a880: shr r10, cl
    r10 = t26;

    // 0x180f5a883: xor r10, r9
    r10 = t27;

    // 0x180f5a890: mov rbx, r12
    rbx = v4342;

    // 0x180f5a893: xor rbx, r11
    rbx = t28;

    // 0x180f5a896: imul rbx, r11
    rbx = t29;

    // 0x180f5a89a: mov rcx, rbx
    rcx = v4398;

    // 0x180f5a89d: shr rcx, 0x3c
    rcx = t30;

    // 0x180f5a8a1: mov r9, rbx
    r9 = v4398;

    // 0x180f5a8a4: shr r9, 0x20
    r9 = t31;

    // 0x180f5a8a8: shr r9, cl
    r9 = t32;

    // 0x180f5a8ab: imul r10, r8
    r10 = t33;

    // 0x180f5a8af: xor r9, rbx
    r9 = t34;

    // 0x180f5a8b2: imul r9, r11
    r9 = t35;

    // 0x180f5a8b6: xor r9, r10
    r9 = t36;

    // 0x180f5a8c3: mov r11, r12
    r11 = v4342;

    // 0x180f5a8c6: xor r11, r8
    r11 = t37;

    // 0x180f5a8c9: imul r11, r8
    r11 = t38;

    // 0x180f5a8cd: mov rcx, r11
    rcx = v4460;

    // 0x180f5a8d0: shr rcx, 0x3c
    rcx = t39;

    // 0x180f5a8d4: mov rbx, r11
    rbx = v4460;

    // 0x180f5a8d7: shr rbx, 0x20
    rbx = t40;

    // 0x180f5a8db: shr rbx, cl
    rbx = t41;

    // 0x180f5a8e8: xor rcx, r9
    rcx = t42;

    // 0x180f5a8eb: xor rbx, r11
    rbx = t43;

    // 0x180f5a8ee: imul rbx, r8
    rbx = t44;

    // 0x180f5a8f2: xor rbx, r10
    rbx = t45;

    // 0x180f5a8ff: xor r11, rbx
    r11 = t46;

    // 0x180f5a902: lea r9, [rsi + rbp]
    r9 = t47;

    // 0x180f5a906: add r9, -0x60
    r9 = t48;

    // 0x180f5a90a: neg rsi
    rsi = t49;

    // 0x180f5a911: xor r14, r10
    r14 = t50;

    // 0x180f5a922: add r8, r14
    r8 = t51;

    // 0x180f5a927: or r11, rcx
    r11 = t52;

    // 0x180f5a92a: sete bl
    rbx = t53;

    // 0x180f5a937: mov r14, r12
    r14 = v4342;

    // 0x180f5a93a: xor r14, r11
    r14 = t54;

    // 0x180f5a93d: imul r14, r11
    r14 = t55;

    // 0x180f5a941: mov rcx, r14
    rcx = v4602;

    // 0x180f5a944: shr rcx, 0x3c
    rcx = t56;

    // 0x180f5a948: mov r12, r14
    r12 = v4602;

    // 0x180f5a94b: shr r12, 0x20
    r12 = t57;

    // 0x180f5a94f: shr r12, cl
    r12 = t58;

    // 0x180f5a952: xor r12, r14
    r12 = t59;

    // 0x180f5a955: imul r12, r11
    r12 = t60;

    // 0x180f5a959: xor r12, r10
    r12 = t61;

    // 0x180f5a96c: sete r10b
    r10 = t62;

    // 0x180f5a970: mov r12, r10
    r12 = v4666;

    // 0x180f5a97d: mov r14, rdi
    r14 = v3073;

    // 0x180f5a980: xor r14, r11
    r14 = v4670;

    // 0x180f5a987: mov rcx, r14
    rcx = v4681;

    // 0x180f5a98e: mov r10, r14
    r10 = v4681;

    // 0x180f5a998: and r12d, ebx
    r12 = t63;

    // 0x180f5a99b: mov r13, r12
    r13 = v4711;

    // 0x180f5a9b3: mov r14, rdi
    r14 = v3073;

    // 0x180f5a9b6: xor r14, rbx
    r14 = v4742;

    // 0x180f5a9bd: mov rcx, r14
    rcx = v4753;

    // 0x180f5a9c4: mov r11, r14
    r11 = v4753;

    // 0x180f5a9e2: mov r14, rdi
    r14 = v3073;

    // 0x180f5a9e5: xor r14, rbx
    r14 = v4800;

    // 0x180f5a9ec: mov rcx, r14
    rcx = v4811;

    // 0x180f5a9f3: mov r12, r14
    r12 = v4811;

    // 0x180f5aa21: imul r8, r13
    r8 = t64;

    // 0x180f5aa27: mov r12, r15
    r12 = v2846;

    // 0x180f5aa37: sub r14, r8
    r14 = t65;

    // 0x180f5aa44: imul r14, rbx
    r14 = v4893;

    // 0x180f5aa5a: mov r10, rdi
    r10 = v3073;

    // 0x180f5aa5d: xor r10, rax
    r10 = v4934;

    // 0x180f5aa64: mov rcx, r10
    rcx = v4945;

    // 0x180f5aa6b: mov r13, r10
    r13 = v4945;

    // 0x180f5aa95: mov rax, rcx
    rax = v5011;

    // 0x180f5aaa2: xor rdi, rsi
    rdi = v5015;

    // 0x180f5aaa9: mov rcx, rdi
    rcx = v5024;

    // 0x180f5aab0: mov r9, rdi
    r9 = v5024;

    // 0x180f5aad4: add r14, r8
    r14 = t66;

    // 0x180f5aad7: mov rcx, r9
    rcx = v5084;

    // 0x180f5aada: sub rcx, r14
    rcx = t67;

    // 0x180f5aae7: add rbx, rcx
    rbx = t68;

    // 0x180f5aaee: add rbx, r14
    rbx = v5102;

    // 0x180f5aafb: mov r8, r15
    r8 = v5009;

    // 0x180f5aafe: xor r8, rdi
    r8 = v5142;

    // 0x180f5ab05: mov rcx, r8
    rcx = v5153;

    // 0x180f5ab0c: mov rsi, r8
    rsi = v5153;

    // 0x180f5ab23: mov r11, r15
    r11 = v5009;

    // 0x180f5ab26: xor r11, r9
    r11 = v5189;

    // 0x180f5ab2d: mov rcx, r11
    rcx = v5200;

    // 0x180f5ab34: mov r8, r11
    r8 = v5200;

    // 0x180f5ab56: mov r9, r15
    r9 = v5009;

    // 0x180f5ab59: xor r9, rdi
    r9 = v5251;

    // 0x180f5ab60: mov rcx, r9
    rcx = v5262;

    // 0x180f5ab67: mov r11, r9
    r11 = v5262;

    // 0x180f5abac: sub r9, rbx
    r9 = t69;

    // 0x180f5abbe: mov r11, r9
    r11 = v5370;

    // 0x180f5abd5: mov r8, r15
    r8 = v5009;

    // 0x180f5abd8: xor r8, rdx
    r8 = v5392;

    // 0x180f5abdf: mov rcx, r8
    rcx = v5403;

    // 0x180f5abe6: mov r9, r8
    r9 = v5403;

    // 0x180f5ac18: mov r9, r15
    r9 = v5009;

    // 0x180f5ac1b: xor r9, rdx
    r9 = v5469;

    // 0x180f5ac22: mov rcx, r9
    rcx = v5480;

    // 0x180f5ac29: mov rax, r9
    rax = v5480;

    // 0x180f5ac4b: mov rdx, rax
    rdx = v5529;

    // 0x180f5ac4e: sub rdx, rbx
    rdx = t70;

    // 0x180f5ac51: sub rdx, r11
    rdx = v5549;

    // 0x180f5ac54: mov r13, r11
    r13 = v5374;

    // 0x180f5ac61: mov rax, qword ptr [rbp - 0x48]
    rax = v3058;

    // 0x180f5ac65: mov r9, rax
    r9 = v5569;

    // 0x180f5ac68: xor r9, rdi
    r9 = v5567;

    // 0x180f5ac6f: mov rcx, r9
    rcx = v5580;

    // 0x180f5ac76: mov rsi, r9
    rsi = v5580;

    // 0x180f5ac8a: add r8, rdx
    r8 = t71;

    // 0x180f5ac9e: mov rdi, rax
    rdi = v5569;

    // 0x180f5aca1: xor rdi, rdx
    rdi = v5630;

    // 0x180f5aca8: mov rcx, rdi
    rcx = v5641;

    // 0x180f5acaf: mov r9, rdi
    r9 = v5641;

    // 0x180f5acda: mov r9, rax
    r9 = v5569;

    // 0x180f5acdd: mov r11, rax
    r11 = v5569;

    // 0x180f5ace0: xor r9, rdi
    r9 = v5697;

    // 0x180f5ace7: mov rcx, r9
    rcx = v5710;

    // 0x180f5acee: mov r14, r9
    r14 = v5710;

    // 0x180f5ad0f: mov rax, r8
    rax = v5611;

    // 0x180f5ad1d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3433;

    // 0x180f5ad28: mov r12, r13
    r12 = v5565;

    // 0x180f5ad2b: add r9, rbx
    r9 = v5134;

    // 0x180f5ad38: sub r14, r9
    r14 = t72;

    // 0x180f5ad58: mov rax, r11
    rax = v5701;

    // 0x180f5ad5b: xor rax, rdx
    rax = v5842;

    // 0x180f5ad62: mov rcx, rax
    rcx = v5853;

    // 0x180f5ad69: mov rdi, rax
    rdi = v5853;

    // 0x180f5ad92: mov r8, rcx
    r8 = v5924;

    // 0x180f5ad9f: mov rdi, r11
    rdi = v5701;

    // 0x180f5ada2: xor rdi, rax
    rdi = v5928;

    // 0x180f5ada9: mov rcx, rdi
    rcx = v5939;

    // 0x180f5adb0: mov rdx, rdi
    rdx = v5939;

    // 0x180f5add5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x180f5ade3: sub rdx, rbx
    rdx = t73;

    // 0x180f5ade6: sub rdx, r12
    rdx = v6026;

    // 0x180f5ade9: sub rdx, qword ptr [rbp - 0x28]
    rdx = v6034;

    // 0x180f5aded: sub rdx, r14
    rdx = v6042;

    // 0x180f5adfa: add rax, rdx
    rax = t74;

    // 0x180f5adfd: add r9, rcx
    r9 = t75;

    // 0x180f5ae00: add r9, r14
    r9 = v6068;

    // 0x180f5ae0d: add rcx, r9
    rcx = t76;

    // 0x180f5ae10: mov r14, r8
    r14 = v5970;

    // 0x180f5ae17: add rcx, rax
    rcx = v6086;

    // 0x180f5ae1a: mov r12, rcx
    r12 = v6100;

    // 0x180f5ae21: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2805;

    // 0x180f5ae28: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2993;

    // 0x180f5ae2c: sub rsi, rdx
    rsi = t77;

    // 0x180f5ae2f: mov r8, qword ptr [rbp - 0x68]
    r8 = v4711;

    // 0x180f5ae33: mov rax, r8
    rax = v6133;

    // 0x180f5ae36: imul rax, rsi
    rax = t78;

    // 0x180f5ae3a: add rdx, rax
    rdx = t79;

    // 0x180f5ae3d: sub r15, rdx
    r15 = t80;

    // 0x180f5ae40: mov rcx, r15
    rcx = v6149;

    // 0x180f5ae43: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4901;

    // 0x180f5ae4a: imul rcx, rbx
    rcx = v6157;

    // 0x180f5ae4e: add rdx, rcx
    rdx = t81;

    // 0x180f5ae51: mov rdi, rdx
    rdi = v6165;

    // 0x180f5ae54: add rax, rcx
    rax = t82;

    // 0x180f5ae57: sub rsi, rax
    rsi = t83;

    // 0x180f5ae5a: mov r9, qword ptr [rbp - 0x38]
    r9 = v5055;

    // 0x180f5ae5e: mov rdx, r9
    rdx = v6191;

    // 0x180f5ae65: add rcx, rdx
    rcx = v6161;

    // 0x180f5ae68: sub r15, rcx
    r15 = t84;

    // 0x180f5ae6b: mov r11, qword ptr [rbp - 0x98]
    r11 = v5357;

    // 0x180f5ae76: add r15, rdx
    r15 = v6195;

    // 0x180f5ae79: add rdi, r15
    rdi = v6173;

    // 0x180f5ae7c: sub rsi, r15
    rsi = v6183;

    // 0x180f5ae7f: add r15, rax
    r15 = v6175;

    // 0x180f5ae82: mov rax, r10
    rax = v5511;

    // 0x180f5ae89: add rdi, rax
    rdi = v6229;

    // 0x180f5ae8c: add r15, rax
    r15 = v6245;

    // 0x180f5ae8f: sub rsi, rax
    rsi = v6237;

    // 0x180f5ae92: neg r15
    r15 = t85;

    // 0x180f5ae9a: add rdi, r15
    rdi = v6259;

    // 0x180f5ae9d: sub rsi, r15
    rsi = v6275;

    // 0x180f5aea4: add rsi, rdi
    rsi = v6295;

    // 0x180f5aea7: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x180f5aeb2: mov rsi, rax
    rsi = v6323;

    // 0x180f5aeb5: mov rax, qword ptr [rbp - 0x88]
    rax = v4882;

    // 0x180f5aec3: mov cl, byte ptr [rbp - 1]
    rcx = t86;

    // 0x180f5aec6: or cl, al
    rcx = t87;

    // 0x180f5aed2: mov eax, r8d
    rax = t63;

    // 0x180f5aed5: and eax, edi
    rax = t88;

    // 0x180f5aed7: mov r15, r9
    r15 = v6191;

    // 0x180f5aeda: or eax, r15d
    rax = t88;

    // 0x180f5aee0: and ecx, eax
    rcx = t89;

    // 0x180f5aee2: or ecx, r10d
    rcx = t89;

    // 0x180f5aeec: and eax, ecx
    rax = t90;

    // 0x180f5aeee: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2831;

    // 0x180f5aef5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3045;

    // 0x180f5aefc: sub rcx, rdx
    rcx = t91;

    // 0x180f5aeff: and eax, 1
    rax = t92;

    // 0x180f5af02: or eax, r14d
    rax = t92;

    // 0x180f5af05: mov r12, r14
    r12 = v6094;

    // 0x180f5af08: imul rax, rcx
    rax = t93;

    // 0x180f5af0c: add rax, rdx
    rax = t94;

    // 0x180f5af0f: mov r13, rsi
    r13 = v6347;

    // 0x180f5af16: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2967;

    // 0x180f5af1d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4157;

    // 0x180f5af24: sub rsi, r9
    rsi = v6507;

    // 0x180f5af27: mov rax, rsi
    rax = v6511;

    // 0x180f5af2a: imul rax, r8
    rax = t95;

    // 0x180f5af2e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3708;

    // 0x180f5af35: sub rdx, r9
    rdx = v6525;

    // 0x180f5af38: sub rdx, rax
    rdx = t96;

    // 0x180f5af3b: imul rdx, rbx
    rdx = v6535;

    // 0x180f5af3f: mov r14, rbx
    r14 = v6159;

    // 0x180f5af42: add rdx, rax
    rdx = t97;

    // 0x180f5af45: sub rsi, rdx
    rsi = t98;

    // 0x180f5af48: mov rax, rsi
    rax = v6557;

    // 0x180f5af4f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3670;

    // 0x180f5af56: sub rcx, rdx
    rcx = t99;

    // 0x180f5af59: mov rdi, rdx
    rdi = v6549;

    // 0x180f5af5c: sub rcx, r9
    rcx = v6573;

    // 0x180f5af5f: sub rcx, rax
    rcx = v6583;

    // 0x180f5af62: mov rdx, rcx
    rdx = v6591;

    // 0x180f5af6f: add rcx, rdx
    rcx = t100;

    // 0x180f5af76: add rcx, rax
    rcx = v6567;

    // 0x180f5af79: lea rax, [rdi + r9]
    rax = v6581;

    // 0x180f5af7d: add rax, rcx
    rax = v6623;

    // 0x180f5af80: sub rsi, rcx
    rsi = v6557;

    // 0x180f5af83: add rcx, rdi
    rcx = v6581;

    // 0x180f5af8a: add rax, r10
    rax = v6625;

    // 0x180f5af8d: add rcx, r10
    rcx = v6641;

    // 0x180f5af90: sub rsi, r10
    rsi = v6633;

    // 0x180f5af93: neg rcx
    rcx = t101;

    // 0x180f5af9b: add rax, rcx
    rax = v6653;

    // 0x180f5af9e: sub rsi, rcx
    rsi = v6669;

    // 0x180f5afa1: mov r8, r12
    r8 = v6480;

    // 0x180f5afac: add rsi, rax
    rsi = v6689;

    // 0x180f5afc0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4711;

    // 0x180f5afc4: imul rsi, rdx
    rsi = t102;

    // 0x180f5afd2: imul rbx, rdx
    rbx = t103;

    // 0x180f5afd6: mov rax, qword ptr [rbp - 0x118]
    rax = v3006;

    // 0x180f5afdd: mov r13, qword ptr [rbp - 0x110]
    r13 = v3019;

    // 0x180f5afe4: sub rax, r13
    rax = t104;

    // 0x180f5afe7: imul rdx, rax
    rdx = t105;

    // 0x180f5afeb: add r13, rdx
    r13 = t106;

    // 0x180f5afee: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4184;

    // 0x180f5aff5: sub rdi, r13
    rdi = t107;

    // 0x180f5aff8: mov rcx, rdi
    rcx = v6781;

    // 0x180f5affb: imul rcx, r14
    rcx = v6789;

    // 0x180f5afff: add rdx, rcx
    rdx = t108;

    // 0x180f5b002: sub rax, rdx
    rax = t109;

    // 0x180f5b005: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5084;

    // 0x180f5b00c: sub rdx, qword ptr [rbp - 0x20]
    rdx = t110;

    // 0x180f5b01a: add r9, rdx
    r9 = t111;

    // 0x180f5b027: add r10, rbx
    r10 = t112;

    // 0x180f5b02a: imul r10, r14
    r10 = v6833;

    // 0x180f5b032: mov r14, qword ptr [rbp - 0x40]
    r14 = v6383;

    // 0x180f5b03a: mov rdx, r15
    rdx = v6406;

    // 0x180f5b03d: or r14, r15
    r14 = v6406;

    // 0x180f5b044: sub rbx, r10
    rbx = t113;

    // 0x180f5b051: add r10, rbx
    r10 = t114;

    // 0x180f5b05c: sub rdi, rcx
    rdi = t115;

    // 0x180f5b05f: sub rdi, rdx
    rdi = v6904;

    // 0x180f5b066: lea r15, [rcx + r13]
    r15 = t116;

    // 0x180f5b06e: add r15, r12
    r15 = v6924;

    // 0x180f5b071: sub rax, r12
    rax = v6803;

    // 0x180f5b074: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3032;

    // 0x180f5b07b: sub r12, r13
    r12 = t117;

    // 0x180f5b07e: sub r12, rcx
    r12 = t118;

    // 0x180f5b081: sub r12, rdx
    r12 = v6954;

    // 0x180f5b084: sub r12, rdi
    r12 = v6962;

    // 0x180f5b087: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5511;

    // 0x180f5b08b: mov rcx, rdx
    rcx = v6978;

    // 0x180f5b092: add r15, rcx
    r15 = v6928;

    // 0x180f5b095: sub r12, rcx
    r12 = v6970;

    // 0x180f5b098: sub rax, rcx
    rax = v6936;

    // 0x180f5b09b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5816;

    // 0x180f5b0a3: add r15, r12
    r15 = v6986;

    // 0x180f5b0a6: sub rax, r12
    rax = v7002;

    // 0x180f5b0ad: add rax, r15
    rax = v7016;

    // 0x180f5b0b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x180f5b0bb: mov rax, qword ptr [rbp - 0x48]
    rax = v3058;

    // 0x180f5b0bf: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3452;

    // 0x180f5b0d6: add r9, qword ptr [rbp - 0x20]
    r9 = v4547;

    // 0x180f5b0da: mov rax, qword ptr [rbp - 0xa0]
    rax = v5529;

    // 0x180f5b0e1: sub rax, r9
    rax = t119;

    // 0x180f5b0ee: add r13, rax
    r13 = t120;

    // 0x180f5b0f5: sub rbx, r10
    rbx = v6878;

    // 0x180f5b102: add r8, rbx
    r8 = t121;

    // 0x180f5b105: mov rax, r11
    rax = v6215;

    // 0x180f5b10c: sub rbx, r8
    rbx = v7111;

    // 0x180f5b119: add r15, rbx
    r15 = t122;

    // 0x180f5b120: mov r11, rdx
    r11 = v6978;

    // 0x180f5b123: or r11, rax
    r11 = v7129;

    // 0x180f5b126: mov rax, qword ptr [rbp - 0xd0]
    rax = v3949;

    // 0x180f5b134: sub rax, r14
    rax = v7168;

    // 0x180f5b137: mov rcx, rax
    rcx = v7180;

    // 0x180f5b14b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x180f5b14f: lea rdx, [rcx + r13]
    rdx = v7204;

    // 0x180f5b153: add rdx, r9
    rdx = t123;

    // 0x180f5b160: sub rcx, rdx
    rcx = t124;

    // 0x180f5b163: sub rbx, r15
    rbx = v7135;

    // 0x180f5b170: add r11, rbx
    r11 = t125;

    // 0x180f5b177: sub rbx, r11
    rbx = v7226;

    // 0x180f5b184: add rdx, rbx
    rdx = t126;

    // 0x180f5b187: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6480;

    // 0x180f5b193: or rbx, rdi
    rbx = v7010;

    // 0x180f5b196: sub r12, r14
    r12 = v7071;

    // 0x180f5b199: sub r12, rax
    r12 = v7283;

    // 0x180f5b1a0: add r14, qword ptr [rbp - 0xf8]
    r14 = v3523;

    // 0x180f5b1a7: add r14, rax
    r14 = v7303;

    // 0x180f5b1aa: add r14, r12
    r14 = v7311;

    // 0x180f5b1ad: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x180f5b1b9: add r9, qword ptr [rbp - 0x58]
    r9 = t127;

    // 0x180f5b1bd: add r9, r13
    r9 = v7340;

    // 0x180f5b1ca: add rax, r9
    rax = t128;

    // 0x180f5b1cd: add rax, rcx
    rax = v7358;

    // 0x180f5b1d8: mov rax, qword ptr [rbp - 0x30]
    rax = v6007;

    // 0x180f5b1e4: add rsi, qword ptr [rbp - 0x70]
    rsi = t129;

    // 0x180f5b1e8: add rsi, qword ptr [rbp - 0x18]
    rsi = t130;

    // 0x180f5b1ec: add rsi, r10
    rsi = v7406;

    // 0x180f5b1ef: add rsi, r8
    rsi = v7414;

    // 0x180f5b1f2: add rsi, r15
    rsi = v7422;

    // 0x180f5b1f5: add rsi, r11
    rsi = v7430;

    // 0x180f5b1f8: add rsi, rdx
    rsi = v7438;

    // 0x180f5b205: add rax, rsi
    rax = t131;

    // 0x180f5b208: add rax, qword ptr [rbp - 0x28]
    rax = t132;

    // 0x180f5b213: pop rbp
    rbp = v2057;

    // 0x1803dbbdc: mov rsp, r12
    rsp = v7327;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6315;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6486;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6722;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7036;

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
    rax = v7319;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7514;

    // 0x18014a178: mov rax, rcx
    rax = v7512;

    // 0x18014a185: mov rsi, rcx
    rsi = v7512;

    // 0x18014a188: imul rsi, r11
    rsi = t133;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7620;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t134;

    // 0x18014a193: mov rcx, rsi
    rcx = v7620;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t135;

    // 0x18014a19a: shr rdx, cl
    rdx = t136;

    // 0x18014a19d: xor rdx, rsi
    rdx = t137;

    // 0x18014a1a0: imul rdx, r11
    rdx = t138;

    // 0x18014a1a4: xor rdx, rax
    rdx = t139;

    // 0x18014a1b1: imul rax, rdx
    rax = t140;

    // 0x18014a1bf: xor rcx, rax
    rcx = t141;

    // 0x18014a1d1: imul rdx, rax
    rdx = t142;

    // 0x18014a1df: xor rsi, rdx
    rsi = t143;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7675;

    // 0x18014a1ea: mov rax, r11
    rax = v7705;

    // 0x18014a1ed: mul r10
    rax = t144;
    rdx = t145;

    // 0x18014a1f0: div r8
    rax = t146;
    rdx = t147;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee7f = t155;
    *(uint8_t*)0x7fff001fee7e = t156;
    *(uint8_t*)0x7fff001fee7d = t157;
    *(uint8_t*)0x7fff001fee7c = t158;
    *(uint8_t*)0x7fff001fee7b = t159;
    *(uint8_t*)0x7fff001fee7a = t160;
    *(uint8_t*)0x7fff001fee79 = t161;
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
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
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
    *(uint8_t*)0x7fff001feebf = t169;
    *(uint8_t*)0x7fff001feebe = t170;
    *(uint8_t*)0x7fff001feebd = t171;
    *(uint8_t*)0x7fff001feebc = t172;
    *(uint8_t*)0x7fff001feebb = t173;
    *(uint8_t*)0x7fff001feeba = t174;
    *(uint8_t*)0x7fff001feeb9 = t175;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t176;
    *(uint8_t*)0x7fff001feec6 = t177;
    *(uint8_t*)0x7fff001feec5 = t178;
    *(uint8_t*)0x7fff001feec4 = t179;
    *(uint8_t*)0x7fff001feec3 = t180;
    *(uint8_t*)0x7fff001feec2 = t181;
    *(uint8_t*)0x7fff001feec1 = t182;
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
    *(uint8_t*)0x7fff001feee7 = t183;
    *(uint8_t*)0x7fff001feee6 = t184;
    *(uint8_t*)0x7fff001feee5 = t185;
    *(uint8_t*)0x7fff001feee4 = t186;
    *(uint8_t*)0x7fff001feee3 = t187;
    *(uint8_t*)0x7fff001feee2 = t188;
    *(uint8_t*)0x7fff001feee1 = t189;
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
    *(uint8_t*)0x7fff001feeff = t190;
    *(uint8_t*)0x7fff001feefe = t191;
    *(uint8_t*)0x7fff001feefd = t192;
    *(uint8_t*)0x7fff001feefc = t193;
    *(uint8_t*)0x7fff001feefb = t194;
    *(uint8_t*)0x7fff001feefa = t195;
    *(uint8_t*)0x7fff001feef9 = t196;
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
    *(uint8_t*)0x7fff001fef0f = t197;
    *(uint8_t*)0x7fff001fef0e = t198;
    *(uint8_t*)0x7fff001fef0d = t199;
    *(uint8_t*)0x7fff001fef0c = t200;
    *(uint8_t*)0x7fff001fef0b = t201;
    *(uint8_t*)0x7fff001fef0a = t202;
    *(uint8_t*)0x7fff001fef09 = t203;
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
    *(uint8_t*)0x7fff001fef37 = t204;
    *(uint8_t*)0x7fff001fef36 = t205;
    *(uint8_t*)0x7fff001fef35 = t206;
    *(uint8_t*)0x7fff001fef34 = t207;
    *(uint8_t*)0x7fff001fef33 = t208;
    *(uint8_t*)0x7fff001fef32 = t209;
    *(uint8_t*)0x7fff001fef31 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef7f = t218;
    *(uint8_t*)0x7fff001fef7e = t219;
    *(uint8_t*)0x7fff001fef7d = t220;
    *(uint8_t*)0x7fff001fef7c = t221;
    *(uint8_t*)0x7fff001fef7b = t222;
    *(uint8_t*)0x7fff001fef7a = t223;
    *(uint8_t*)0x7fff001fef79 = t224;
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
    *(uint8_t*)0x7fff001fefbf = t225;
    *(uint8_t*)0x7fff001fefbe = t226;
    *(uint8_t*)0x7fff001fefbd = t227;
    *(uint8_t*)0x7fff001fefbc = t228;
    *(uint8_t*)0x7fff001fefbb = t229;
    *(uint8_t*)0x7fff001fefba = t230;
    *(uint8_t*)0x7fff001fefb9 = t231;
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

    // 0x1803f3531: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c22aa9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c22aba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f5a30e: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f5a31d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x35;
    *(uint8_t*)0x7fff001fedde = 0x96;
    *(uint8_t*)0x7fff001feddd = 0xac;
    *(uint8_t*)0x7fff001feddc = 0xde;
    *(uint8_t*)0x7fff001feddb = 0x12;
    *(uint8_t*)0x7fff001fedda = 0xb5;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x180f5a326: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t232;
    *(uint8_t*)0x7fff001fed46 = t233;
    *(uint8_t*)0x7fff001fed45 = t234;
    *(uint8_t*)0x7fff001fed44 = t235;
    *(uint8_t*)0x7fff001fed43 = t236;
    *(uint8_t*)0x7fff001fed42 = t237;
    *(uint8_t*)0x7fff001fed41 = t238;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x180f5a332: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180f5a33b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t239;
    *(uint8_t*)0x7fff001fed2e = t240;
    *(uint8_t*)0x7fff001fed2d = t241;
    *(uint8_t*)0x7fff001fed2c = t242;
    *(uint8_t*)0x7fff001fed2b = t243;
    *(uint8_t*)0x7fff001fed2a = t244;
    *(uint8_t*)0x7fff001fed29 = t245;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x180f5a369: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb08e62428e417353;

    // 0x180f5a37d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb08e62428e417354;

    // 0x180f5a390: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x23a033554ac47c2;

    // 0x180f5a399: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x180f5a3a7: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x23a033554ac47c1;

    // 0x180f5a3ad: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180f5a3bb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x180f5a3c7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t246;
    *(uint8_t*)0x7fff001fed36 = t247;
    *(uint8_t*)0x7fff001fed35 = t248;
    *(uint8_t*)0x7fff001fed34 = t249;
    *(uint8_t*)0x7fff001fed33 = t250;
    *(uint8_t*)0x7fff001fed32 = t251;
    *(uint8_t*)0x7fff001fed31 = t252;
    *(uint64_t*)0x7fff001fed30 = v2967;

    // 0x180f5a3d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t253;
    *(uint8_t*)0x7fff001fee16 = t254;
    *(uint8_t*)0x7fff001fee15 = t255;
    *(uint8_t*)0x7fff001fee14 = t256;
    *(uint8_t*)0x7fff001fee13 = t257;
    *(uint8_t*)0x7fff001fee12 = t258;
    *(uint8_t*)0x7fff001fee11 = t259;
    *(uint64_t*)0x7fff001fee10 = v2980;

    // 0x180f5a3e2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t260;
    *(uint8_t*)0x7fff001fee1e = t261;
    *(uint8_t*)0x7fff001fee1d = t262;
    *(uint8_t*)0x7fff001fee1c = t263;
    *(uint8_t*)0x7fff001fee1b = t264;
    *(uint8_t*)0x7fff001fee1a = t265;
    *(uint8_t*)0x7fff001fee19 = t266;
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x180f5a3ee: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t267;
    *(uint8_t*)0x7fff001fed1e = t268;
    *(uint8_t*)0x7fff001fed1d = t269;
    *(uint8_t*)0x7fff001fed1c = t270;
    *(uint8_t*)0x7fff001fed1b = t271;
    *(uint8_t*)0x7fff001fed1a = t272;
    *(uint8_t*)0x7fff001fed19 = t273;
    *(uint64_t*)0x7fff001fed18 = v3006;

    // 0x180f5a3fd: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3019;

    // 0x180f5a40c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t274;
    *(uint8_t*)0x7fff001fed5e = t275;
    *(uint8_t*)0x7fff001fed5d = t276;
    *(uint8_t*)0x7fff001fed5c = t277;
    *(uint8_t*)0x7fff001fed5b = t278;
    *(uint8_t*)0x7fff001fed5a = t279;
    *(uint8_t*)0x7fff001fed59 = t280;
    *(uint64_t*)0x7fff001fed58 = v3032;

    // 0x180f5a41b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t281;
    *(uint8_t*)0x7fff001fed4e = t282;
    *(uint8_t*)0x7fff001fed4d = t283;
    *(uint8_t*)0x7fff001fed4c = t284;
    *(uint8_t*)0x7fff001fed4b = t285;
    *(uint8_t*)0x7fff001fed4a = t286;
    *(uint8_t*)0x7fff001fed49 = t287;
    *(uint64_t*)0x7fff001fed48 = v3045;

    // 0x180f5a42a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3058;

    // 0x180f5a458: cmp r10, r11
    *(bytes<0>*)<sym> = v3088;

    // 0x180f5a479: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe5439963d8255477;

    // 0x180f5a47c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f5a48c: cmp r15, r11
    *(bytes<0>*)<sym> = 0xe5439963d8255478;

    // 0x180f5a4a4: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180f5a4b5: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180f5a4cd: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5a550: mov qword ptr [r11 + r10], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3407;

    // 0x180f5a574: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x4a;
    *(uint8_t*)0x7fff001fed56 = 0x66;
    *(uint8_t*)0x7fff001fed55 = 0x7;
    *(uint8_t*)0x7fff001fed54 = 0x8b;
    *(uint8_t*)0x7fff001fed53 = 0xbd;
    *(uint8_t*)0x7fff001fed52 = 0x75;
    *(uint8_t*)0x7fff001fed51 = 0x6e;
    *(uint64_t*)0x7fff001fed50 = v3452;

    // 0x180f5a5aa: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x2;
    *(uint8_t*)0x7fff001fed3e = 0xc0;
    *(uint8_t*)0x7fff001fed3d = 0xe9;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint8_t*)0x7fff001fed3b = 0xfd;
    *(uint8_t*)0x7fff001fed3a = 0x78;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint64_t*)0x7fff001fed38 = v3523;

    // 0x180f5a5b4: mov qword ptr [r10 + rax], r11
    *(uint8_t*)0x7 = 0x2;
    *(uint8_t*)0x6 = 0xc0;
    *(uint8_t*)0x5 = 0xe9;
    *(uint8_t*)0x4 = 0xd5;
    *(uint8_t*)0x3 = 0xfd;
    *(uint8_t*)0x2 = 0x78;
    *(uint8_t*)0x1 = 0xef;
    *(uint64_t*)0x0 = v3542;

    // 0x180f5a627: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xa4;
    *(uint8_t*)0x7fff001fed6e = 0x5d;
    *(uint8_t*)0x7fff001fed6d = 0xf0;
    *(uint8_t*)0x7fff001fed6c = 0xda;
    *(uint8_t*)0x7fff001fed6b = 0xaa;
    *(uint8_t*)0x7fff001fed6a = 0x36;
    *(uint8_t*)0x7fff001fed69 = 0x28;
    *(uint64_t*)0x7fff001fed68 = v3670;

    // 0x180f5a64b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t288;
    *(uint8_t*)0x7fff001fed76 = t289;
    *(uint8_t*)0x7fff001fed75 = t290;
    *(uint8_t*)0x7fff001fed74 = t291;
    *(uint8_t*)0x7fff001fed73 = t292;
    *(uint8_t*)0x7fff001fed72 = t293;
    *(uint8_t*)0x7fff001fed71 = t294;
    *(uint64_t*)0x7fff001fed70 = v3708;

    // 0x180f5a668: mov qword ptr [r9 + r10], rbx
    *(uint8_t*)0x18031fd0f = t295;
    *(uint8_t*)0x18031fd0e = t296;
    *(uint8_t*)0x18031fd0d = t297;
    *(uint8_t*)0x18031fd0c = t298;
    *(uint8_t*)0x18031fd0b = t299;
    *(uint8_t*)0x18031fd0a = t300;
    *(uint8_t*)0x18031fd09 = t301;
    *(uint64_t*)0x18031fd08 = v3753;

    // 0x180f5a71d: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0xe9;
    *(uint8_t*)0x7fff001fed66 = 0x4f;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0x94;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x56;
    *(uint64_t*)0x7fff001fed60 = v3949;

    // 0x180f5a756: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x18031fd17 = 0x0;
    *(uint8_t*)0x18031fd16 = 0x0;
    *(uint8_t*)0x18031fd15 = 0x0;
    *(uint8_t*)0x18031fd14 = 0x0;
    *(uint8_t*)0x18031fd13 = 0x2f;
    *(uint8_t*)0x18031fd12 = 0xba;
    *(uint8_t*)0x18031fd11 = 0x24;
    *(uint64_t*)0x18031fd10 = v4019;

    // 0x180f5a7ab: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3433;

    // 0x180f5a7c0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4157;

    // 0x180f5a7d6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x2;
    *(uint8_t*)0x7fff001fed7e = 0xc0;
    *(uint8_t*)0x7fff001fed7d = 0xe9;
    *(uint8_t*)0x7fff001fed7c = 0xd5;
    *(uint8_t*)0x7fff001fed7b = 0xfd;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0xef;
    *(uint64_t*)0x7fff001fed78 = v4184;

    // 0x180f5a914: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t302;
    *(uint8_t*)0x7fff001fee16 = t303;
    *(uint8_t*)0x7fff001fee15 = t304;
    *(uint8_t*)0x7fff001fee14 = t305;
    *(uint8_t*)0x7fff001fee13 = t306;
    *(uint8_t*)0x7fff001fee12 = t307;
    *(uint8_t*)0x7fff001fee11 = t308;
    *(uint64_t*)0x7fff001fee10 = v4547;

    // 0x180f5a969: cmp r12, rcx
    *(bytes<0>*)<sym> = t309;

    // 0x180f5a998: and r12d, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x180f5a99e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
    *(uint64_t*)0x7fff001fedc8 = v4711;

    // 0x180f5aa3d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4901;

    // 0x180f5aa8b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x51e3f83106c95af5;

    // 0x180f5aabf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5055;

    // 0x180f5aacd: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0x1f;
    *(uint8_t*)0x7fff001feda5 = 0xb6;
    *(uint8_t*)0x7fff001feda4 = 0x18;
    *(uint8_t*)0x7fff001feda3 = 0xb3;
    *(uint8_t*)0x7fff001feda2 = 0xde;
    *(uint8_t*)0x7fff001feda1 = 0x9c;
    *(uint64_t*)0x7fff001feda0 = v5084;

    // 0x180f5ab95: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x60;
    *(uint8_t*)0x7fff001fedae = 0xbd;
    *(uint8_t*)0x7fff001fedad = 0x95;
    *(uint8_t*)0x7fff001fedac = 0x6c;
    *(uint8_t*)0x7fff001fedab = 0xd9;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0x52;
    *(uint64_t*)0x7fff001feda8 = v4882;

    // 0x180f5abb3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5357;

    // 0x180f5ac07: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc423113b0b028603;

    // 0x180f5ac44: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x20;
    *(uint8_t*)0x7fff001fed96 = 0x7c;
    *(uint8_t*)0x7fff001fed95 = 0xfb;
    *(uint8_t*)0x7fff001fed94 = 0x11;
    *(uint8_t*)0x7fff001fed93 = 0xe;
    *(uint8_t*)0x7fff001fed92 = 0x9b;
    *(uint8_t*)0x7fff001fed91 = 0x72;
    *(uint64_t*)0x7fff001fed90 = v5529;

    // 0x180f5ad16: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5768;

    // 0x180f5ad3f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5816;

    // 0x180f5ad8c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb3da2b75e916fba6;

    // 0x180f5addf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe0;
    *(uint8_t*)0x7fff001fee06 = 0xd4;
    *(uint8_t*)0x7fff001fee05 = 0x48;
    *(uint8_t*)0x7fff001fee04 = 0x6;
    *(uint8_t*)0x7fff001fee03 = 0xfa;
    *(uint8_t*)0x7fff001fee02 = 0x7;
    *(uint8_t*)0x7fff001fee01 = 0x43;
    *(uint64_t*)0x7fff001fee00 = v6007;

    // 0x180f5ae1d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v6100;

    // 0x180f5aeab: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v6108;

    // 0x180f5aeae: mov qword ptr [rax + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t332;
    *(uint8_t*)0x7fff001fee7e = t333;
    *(uint8_t*)0x7fff001fee7d = t334;
    *(uint8_t*)0x7fff001fee7c = t335;
    *(uint8_t*)0x7fff001fee7b = t336;
    *(uint8_t*)0x7fff001fee7a = t337;
    *(uint8_t*)0x7fff001fee79 = t338;
    *(uint64_t*)0x7fff001fee78 = v6315;

    // 0x180f5aece: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6383;

    // 0x180f5aed5: and eax, edi
    *(bytes<0>*)<sym> = t339;

    // 0x180f5aee0: and ecx, eax
    *(bytes<0>*)<sym> = t340;

    // 0x180f5aee5: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5511;

    // 0x180f5aeec: and eax, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x180f5aeff: and eax, 1
    *(bytes<0>*)<sym> = t342;

    // 0x180f5af12: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v6486;

    // 0x180f5afa4: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6480;

    // 0x180f5afaf: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v6722;

    // 0x180f5b02e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v6841;

    // 0x180f5b0b4: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t364;
    *(uint8_t*)0x7fff001fef0e = t365;
    *(uint8_t*)0x7fff001fef0d = t366;
    *(uint8_t*)0x7fff001fef0c = t367;
    *(uint8_t*)0x7fff001fef0b = t368;
    *(uint8_t*)0x7fff001fef0a = t369;
    *(uint8_t*)0x7fff001fef09 = t370;
    *(uint64_t*)0x7fff001fef08 = v7036;

    // 0x180f5b1b1: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x2;
    *(uint8_t*)0x7fff001fefb6 = 0xc0;
    *(uint8_t*)0x7fff001fefb5 = 0xe9;
    *(uint8_t*)0x7fff001fefb4 = 0xd5;
    *(uint8_t*)0x7fff001fefb3 = 0xfd;
    *(uint8_t*)0x7fff001fefb2 = 0x78;
    *(uint8_t*)0x7fff001fefb1 = 0xef;
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x180f5b1d0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t371;
    *(uint8_t*)0x7fff001fefde = t372;
    *(uint8_t*)0x7fff001fefdd = t373;
    *(uint8_t*)0x7fff001fefdc = t374;
    *(uint8_t*)0x7fff001fefdb = t375;
    *(uint8_t*)0x7fff001fefda = t376;
    *(uint8_t*)0x7fff001fefd9 = t377;
    *(uint64_t*)0x7fff001fefd8 = v7366;

    // 0x180f5b1dc: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7385;

    // 0x1803dbbdf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1803dbbe4;

    // 0x1803dbbec: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x1803dbbf1;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t378;
    *(uint8_t*)0x7fff001feff6 = t379;
    *(uint8_t*)0x7fff001feff5 = t380;
    *(uint8_t*)0x7fff001feff4 = t381;
    *(uint8_t*)0x7fff001feff3 = t382;
    *(uint8_t*)0x7fff001feff2 = t383;
    *(uint8_t*)0x7fff001feff1 = t384;
    *(uint64_t*)0x7fff001feff0 = v7540;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t385;
    *(uint8_t*)0x7fff001fefee = t386;
    *(uint8_t*)0x7fff001fefed = t387;
    *(uint8_t*)0x7fff001fefec = t388;
    *(uint8_t*)0x7fff001fefeb = t389;
    *(uint8_t*)0x7fff001fefea = t390;
    *(uint8_t*)0x7fff001fefe9 = t391;
    *(uint64_t*)0x7fff001fefe8 = v7498;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t392;
    *(uint8_t*)0x7fff001fefe6 = t393;
    *(uint8_t*)0x7fff001fefe5 = t394;
    *(uint8_t*)0x7fff001fefe4 = t395;
    *(uint8_t*)0x7fff001fefe3 = t396;
    *(uint8_t*)0x7fff001fefe2 = t397;
    *(uint8_t*)0x7fff001fefe1 = t398;
    *(uint64_t*)0x7fff001fefe0 = v7532;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7526;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t399;
```
