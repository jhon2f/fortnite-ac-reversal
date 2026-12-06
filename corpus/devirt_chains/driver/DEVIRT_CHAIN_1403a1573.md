# Devirtualized pseudocode — chain driver_1403a1573

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a1573` |
| seed | `0x31a95da2290e7a00` |
| insns_emulated | `3142` |
| expected_insns | `731` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4e9372ae81e7620` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 726 |
| raw mem_writes | 5631 |
| stmts after lifting | 1797 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 533 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.59 |

## Final register state (meta.final_regs)

```
   rax = 0xbd51a833615911e4
   rcx = 0xeae28bc337f04755
   rdx = 0x4e9372ae81e63fc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4e9372ae81e7622
```

## CSE common sub-expressions

```
    t1 = (v4423 ^ v4421)
    t2 = (v4425 * v4421)
    t3 = (v4436 >> 0x3c)
    t4 = (v4445 >> 0x20)
    t5 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
    t6 = (v4454 ^ v4432)
    t7 = (v4470 ^ v4468)
    t8 = (v4474 * v4468)
    t9 = (v4485 >> 0x3c)
   t10 = (v4494 >> 0x20)
   t11 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t12 = (v4461 * v4421)
   t13 = (v4503 ^ v4481)
   t14 = (v4514 * v4468)
   t15 = (v4521 ^ v4510)
   t16 = (v4534 ^ v4532)
   t17 = (v4536 * v4532)
   t18 = (v4547 >> 0x3c)
   t19 = (v4556 >> 0x20)
   t20 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t21 = (v4572 ^ v4525)
   t22 = (v4565 ^ v4543)
   t23 = (v4581 * v4532)
   t24 = (v4588 ^ v4510)
   t25 = (v4599 ^ v4592)
   t26 = (v4601 | v4574)
   t27 = concat(extract<63:8>(v4661), ((v4666 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4661), (((v4666 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4472 ^ v4677)
   t30 = (v4692 * v4677)
   t31 = (v4703 >> 0x3c)
   t32 = (v4712 >> 0x20)
   t33 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t34 = (v4721 ^ v4699)
   t35 = (v4728 * v4677)
   t36 = (v4735 ^ v4510)
   t37 = concat(0x0, ((v4761 == 1) ? 0x1 : 0x0))
   t38 = (v4769 ^ v4767)
   t39 = (v4771 * v4767)
   t40 = (v4782 >> 0x3c)
   t41 = (v4791 >> 0x20)
   t42 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t43 = zext<?>(v4808)
   t44 = zext<?>(v4811)
   t45 = (v4800 ^ v4778)
   t46 = (v4832 * v4767)
   t47 = (v4839 ^ v4510)
   t48 = (v4861 - v4415)
   t49 = (v4863 - v4659)
   t50 = (v4943 + v4882)
   t51 = (v4945 * v4819)
   t52 = (v4659 + v5100)
   t53 = (v5115 + v4415)
   t54 = (v5125 - v5117)
   t55 = (v5428 - v5100)
   t56 = (v5436 - v5148)
   t57 = (v5452 + v5444)
   t58 = (v5117 + v5216)
   t59 = (v5462 + v5148)
   t60 = (v5478 + v5470)
   t61 = (v5622 * v5630)
   t62 = (v5612 - v5632)
   t63 = (v5655 + v5647)
   t64 = (v5647 - v5667)
   t65 = (v5690 + v5682)
   t66 = (v5761 + v4843)
   t67 = (v5780 - v5782)
   t68 = (v5792 + v5782)
   t69 = (v5804 - v5796)
   t70 = (v5834 | v5814)
   t71 = (v5848 | v5814)
   t72 = (v5763 * v5814)
   t73 = (v5814 | v5595)
   t74 = (v5877 * v5870)
   t75 = (v5735 ^ v5883)
   t76 = (v5885 - v5796)
   t77 = (v5796 + v5879)
   t78 = (v5892 - v5879)
   t79 = (v5916 + v5900)
   t80 = (v5816 | v5717)
   t81 = (v5961 * v5954)
   t82 = (v5967 + v5963)
   t83 = (v5969 * v5778)
   t84 = (v6003 ^ v5883)
   t85 = (v6018 - v6011)
   t86 = (v5841 | v5717)
   t87 = (v6020 * v6035)
   t88 = (v6042 + v6011)
   t89 = (v6175 * v6035)
   t90 = (v6213 - v6011)
   t91 = (v6206 * v6215)
   t92 = (v6227 - v6011)
   t93 = (v6229 - v6223)
   t94 = (v6245 + v6223)
   t95 = (v6249 + v6011)
   t96 = (v6278 + v5857)
   t97 = (v6335 + v5632)
   t98 = (v6343 + v5667)
   t99 = (v6367 + v6359)
  t100 = (v6369 + v5492)
  t101 = (v6525 * v6523)
  t102 = (v6531 >> 0x20)
  t103 = (v6540 >> 0x3c)
  t104 = (v6533 >> (zext<64>(extract<7:0>(v6542)) & 0x3f))
  t105 = (v6549 ^ v6527)
  t106 = (v6556 * v6523)
  t107 = (v6563 ^ v6521)
  t108 = concat(extract<63:8>(v6461), vip_ctx_208)
  t109 = (v6578 * v6567)
  t110 = (v6584 ^ v6521)
  t111 = (v6586 ^ v6580)
  t112 = (v6600 * v6567)
  t113 = (v6606 - v6602)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2403)
  t178 = extract<55:48>(v2403)
  t179 = extract<47:40>(v2403)
  t180 = extract<39:32>(v2403)
  t181 = extract<31:24>(v2403)
  t182 = extract<23:16>(v2403)
  t183 = extract<15:8>(v2403)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v4472)
  t199 = extract<55:48>(v4472)
  t200 = extract<47:40>(v4472)
  t201 = extract<39:32>(v4472)
  t202 = extract<31:24>(v4472)
  t203 = extract<23:16>(v4472)
  t204 = extract<15:8>(v4472)
  t205 = (v4739 - v4746)
  t206 = (((v4666 == 1) ? 0x1 : 0x0) & 0x1)
  t207 = zext<?>(v4807)
  t208 = (extract<31:0>(v4765) & v4808)
  t209 = extract<63:56>(v4812)
  t210 = extract<55:48>(v4812)
  t211 = extract<47:40>(v4812)
  t212 = extract<39:32>(v4812)
  t213 = extract<31:24>(v4811)
  t214 = extract<23:16>(v4811)
  t215 = extract<15:8>(v4811)
  t216 = extract<63:56>(v4843)
  t217 = extract<55:48>(v4843)
  t218 = extract<47:40>(v4843)
  t219 = extract<39:32>(v4843)
  t220 = extract<31:24>(v4843)
  t221 = extract<23:16>(v4843)
  t222 = extract<15:8>(v4843)
  t223 = extract<63:56>(v5229)
  t224 = extract<55:48>(v5229)
  t225 = extract<47:40>(v5229)
  t226 = extract<39:32>(v5229)
  t227 = extract<31:24>(v5229)
  t228 = extract<23:16>(v5229)
  t229 = extract<15:8>(v5229)
  t230 = extract<63:56>(v5255)
  t231 = extract<55:48>(v5255)
  t232 = extract<47:40>(v5255)
  t233 = extract<39:32>(v5255)
  t234 = extract<31:24>(v5255)
  t235 = extract<23:16>(v5255)
  t236 = extract<15:8>(v5255)
  t237 = extract<63:56>(v5268)
  t238 = extract<55:48>(v5268)
  t239 = extract<47:40>(v5268)
  t240 = extract<39:32>(v5268)
  t241 = extract<31:24>(v5268)
  t242 = extract<23:16>(v5268)
  t243 = extract<15:8>(v5268)
  t244 = extract<63:56>(v5281)
  t245 = extract<55:48>(v5281)
  t246 = extract<47:40>(v5281)
  t247 = extract<39:32>(v5281)
  t248 = extract<31:24>(v5281)
  t249 = extract<23:16>(v5281)
  t250 = extract<15:8>(v5281)
  t251 = extract<63:56>(v5492)
  t252 = extract<55:48>(v5492)
  t253 = extract<47:40>(v5492)
  t254 = extract<39:32>(v5492)
  t255 = extract<31:24>(v5492)
  t256 = extract<23:16>(v5492)
  t257 = extract<15:8>(v5492)
  t258 = extract<63:56>(v5632)
  t259 = extract<55:48>(v5632)
  t260 = extract<47:40>(v5632)
  t261 = extract<39:32>(v5632)
  t262 = extract<31:24>(v5632)
  t263 = extract<23:16>(v5632)
  t264 = extract<15:8>(v5632)
  t265 = extract<63:56>(v5667)
  t266 = extract<55:48>(v5667)
  t267 = extract<47:40>(v5667)
  t268 = extract<39:32>(v5667)
  t269 = extract<31:24>(v5667)
  t270 = extract<23:16>(v5667)
  t271 = extract<15:8>(v5667)
  t272 = extract<63:56>(v5930)
  t273 = extract<55:48>(v5930)
  t274 = extract<47:40>(v5930)
  t275 = extract<39:32>(v5930)
  t276 = extract<31:24>(v5930)
  t277 = extract<23:16>(v5930)
  t278 = extract<15:8>(v5930)
  t279 = extract<63:56>(v5920)
  t280 = extract<55:48>(v5920)
  t281 = extract<47:40>(v5920)
  t282 = extract<39:32>(v5920)
  t283 = extract<31:24>(v5920)
  t284 = extract<23:16>(v5920)
  t285 = extract<15:8>(v5920)
  t286 = extract<63:56>(v5977)
  t287 = extract<55:48>(v5977)
  t288 = extract<47:40>(v5977)
  t289 = extract<39:32>(v5977)
  t290 = extract<31:24>(v5977)
  t291 = extract<23:16>(v5977)
  t292 = extract<15:8>(v5977)
  t293 = extract<63:56>(v6046)
  t294 = extract<55:48>(v6046)
  t295 = extract<47:40>(v6046)
  t296 = extract<39:32>(v6046)
  t297 = extract<31:24>(v6046)
  t298 = extract<23:16>(v6046)
  t299 = extract<15:8>(v6046)
  t300 = extract<63:56>(v6187)
  t301 = extract<55:48>(v6187)
  t302 = extract<47:40>(v6187)
  t303 = extract<39:32>(v6187)
  t304 = extract<31:24>(v6187)
  t305 = extract<23:16>(v6187)
  t306 = extract<15:8>(v6187)
  t307 = extract<63:56>(v6257)
  t308 = extract<55:48>(v6257)
  t309 = extract<47:40>(v6257)
  t310 = extract<39:32>(v6257)
  t311 = extract<31:24>(v6257)
  t312 = extract<23:16>(v6257)
  t313 = extract<15:8>(v6257)
  t314 = extract<63:56>(v6286)
  t315 = extract<55:48>(v6286)
  t316 = extract<47:40>(v6286)
  t317 = extract<39:32>(v6286)
  t318 = extract<31:24>(v6286)
  t319 = extract<23:16>(v6286)
  t320 = extract<15:8>(v6286)
  t321 = extract<63:56>(v6431)
  t322 = extract<55:48>(v6431)
  t323 = extract<47:40>(v6431)
  t324 = extract<39:32>(v6431)
  t325 = extract<31:24>(v6431)
  t326 = extract<23:16>(v6431)
  t327 = extract<15:8>(v6431)
  t328 = extract<63:56>(v6461)
  t329 = extract<55:48>(v6461)
  t330 = extract<47:40>(v6461)
  t331 = extract<39:32>(v6461)
  t332 = extract<31:24>(v6461)
  t333 = extract<23:16>(v6461)
  t334 = extract<15:8>(v6461)
  t335 = extract<7:0>(v6602)
  t336 = (0x2 * extract<7:0>(v6602))
  t337 = (0x3 * extract<7:0>(v6602))
  t338 = (0x4 * extract<7:0>(v6602))
  t339 = (0x5 * extract<7:0>(v6602))
  t340 = (0x6 * extract<7:0>(v6602))
  t341 = (0x7 * extract<7:0>(v6602))
  t342 = (0x8 * extract<7:0>(v6602))
  t343 = (0x9 * extract<7:0>(v6602))
  t344 = (0xa * extract<7:0>(v6602))
  t345 = (0xb * extract<7:0>(v6602))
  t346 = (0xc * extract<7:0>(v6602))
  t347 = (0xd * extract<7:0>(v6602))
  t348 = (0xe * extract<7:0>(v6602))
  t349 = (0xf * extract<7:0>(v6602))
  t350 = (0x10 * extract<7:0>(v6602))
  t351 = (0x11 * extract<7:0>(v6602))
  t352 = (0x12 * extract<7:0>(v6602))
  t353 = (0x13 * extract<7:0>(v6602))
  t354 = (0x14 * extract<7:0>(v6602))
  t355 = (0x15 * extract<7:0>(v6602))
  t356 = (0x16 * extract<7:0>(v6602))
  t357 = (0x17 * extract<7:0>(v6602))
  t358 = (0x18 * extract<7:0>(v6602))
  t359 = (0x19 * extract<7:0>(v6602))
  t360 = (0x1a * extract<7:0>(v6602))
  t361 = (0x1b * extract<7:0>(v6602))
  t362 = (0x1c * extract<7:0>(v6602))
  t363 = (0x1d * extract<7:0>(v6602))
  t364 = (0x1e * extract<7:0>(v6602))
  t365 = (0x1f * extract<7:0>(v6602))
  t366 = (0x20 * extract<7:0>(v6602))
  t367 = (0x21 * extract<7:0>(v6602))
  t368 = (0x22 * extract<7:0>(v6602))
  t369 = (0x23 * extract<7:0>(v6602))
  t370 = (0x24 * extract<7:0>(v6602))
  t371 = (0x25 * extract<7:0>(v6602))
  t372 = (0x26 * extract<7:0>(v6602))
  t373 = (0x27 * extract<7:0>(v6602))
  t374 = (0x28 * extract<7:0>(v6602))
  t375 = (0x29 * extract<7:0>(v6602))
  t376 = (0x2a * extract<7:0>(v6602))
  t377 = (0x2b * extract<7:0>(v6602))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005dac8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14072f9c9: mov rbp, rsp
    rbp = v2770;

    // 0x14072f9d3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14072f9db: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14072fa17: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14072fa3c: imul r10, rax
    r10 = v2870;

    // 0x14072fa6b: mov rax, rdi
    rax = v2794;

    // 0x14072fa93: imul rsi, r9
    rsi = v2972;

    // 0x14072faaa: mov r9, rdi
    r9 = v3001;

    // 0x14072fad1: imul rdi, r9
    rdi = v3043;

    // 0x14072fae7: mov r10, r12
    r10 = v2673;

    // 0x14072faee: mov r9, r8
    r9 = v2849;

    // 0x14072faf1: mov r12, r8
    r12 = v2849;

    // 0x14072faf7: mov r13, r8
    r13 = v2849;

    // 0x14072fb08: mov rdx, r11
    rdx = v3132;

    // 0x14072fb16: mov rcx, rdi
    rcx = v3145;

    // 0x14072fb24: add rcx, rbx
    rcx = v3158;

    // 0x14072fb27: mov r14, rcx
    r14 = v3162;

    // 0x14072fb2a: add rcx, rdx
    rcx = v3138;

    // 0x14072fb47: mov r15, rcx
    r15 = v3172;

    // 0x14072fb4d: add r15, r15
    r15 = v3200;

    // 0x14072fb50: add rcx, rsi
    rcx = v3196;

    // 0x14072fb53: mov r8, rcx
    r8 = v3215;

    // 0x14072fb56: sub rcx, r15
    rcx = v3215;

    // 0x14072fb8b: mov r12, r9
    r12 = v3105;

    // 0x14072fba3: mov r12, rdx
    r12 = v3189;

    // 0x14072fbda: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x14072fc13: mov rcx, rsi
    rcx = v3435;

    // 0x14072fc30: mov r10, rax
    r10 = v2929;

    // 0x14072fc36: mov rax, qword ptr [rbp - 0x20]
    rax = v2836;

    // 0x14072fc3a: imul rdx, rax
    rdx = v3518;

    // 0x14072fc52: mov r12, qword ptr [rbp - 0x38]
    r12 = v3001;

    // 0x14072fc56: imul rdi, r12
    rdi = v3561;

    // 0x14072fc6b: mov r8, r9
    r8 = v3105;

    // 0x14072fc6e: xor r8, rdx
    r8 = v3596;

    // 0x14072fc75: mov rcx, r8
    rcx = v3607;

    // 0x14072fc7c: mov rdi, r8
    rdi = v3607;

    // 0x14072fc90: mov rbx, r9
    rbx = v3105;

    // 0x14072fc93: xor rbx, r11
    rbx = v3636;

    // 0x14072fc9a: mov rcx, rbx
    rcx = v3647;

    // 0x14072fca1: mov rsi, rbx
    rsi = v3647;

    // 0x14072fcd3: mov r8, r9
    r8 = v3105;

    // 0x14072fcd6: xor r8, rdi
    r8 = v3715;

    // 0x14072fcdd: mov rcx, r8
    rcx = v3726;

    // 0x14072fce4: mov r11, r8
    r11 = v3726;

    // 0x14072fd0f: mov r11, r9
    r11 = v3105;

    // 0x14072fd12: xor r11, rdi
    r11 = v3782;

    // 0x14072fd19: mov rcx, r11
    rcx = v3793;

    // 0x14072fd20: mov rbx, r11
    rbx = v3793;

    // 0x14072fd54: mov r11, r9
    r11 = v3105;

    // 0x14072fd57: xor r11, r8
    r11 = v3865;

    // 0x14072fd5e: mov rcx, r11
    rcx = v3876;

    // 0x14072fd65: mov rbx, r11
    rbx = v3876;

    // 0x14072fd8c: mov rbx, rsi
    rbx = v3940;

    // 0x14072fd99: mov r8, r9
    r8 = v3105;

    // 0x14072fd9c: xor r8, rsi
    r8 = v3944;

    // 0x14072fda3: mov rcx, r8
    rcx = v3955;

    // 0x14072fdaa: mov r11, r8
    r11 = v3955;

    // 0x14072fdb6: mov r14, rbx
    r14 = v3984;

    // 0x14072fdce: mov r8, r9
    r8 = v3105;

    // 0x14072fdd1: mov r15, r9
    r15 = v3105;

    // 0x14072fdd4: xor r8, rdi
    r8 = v4015;

    // 0x14072fddb: mov rcx, r8
    rcx = v4028;

    // 0x14072fde2: mov rsi, r8
    rsi = v4028;

    // 0x14072fe0d: mov r11, r9
    r11 = v3105;

    // 0x14072fe10: xor r11, rdi
    r11 = v4084;

    // 0x14072fe17: mov rcx, r11
    rcx = v4095;

    // 0x14072fe1e: mov rbx, r11
    rbx = v4095;

    // 0x14072fe43: mov r9, r10
    r9 = v3535;

    // 0x14072fe4f: mov r13, r10
    r13 = v3535;

    // 0x14072fe63: sub rdi, rdx
    rdi = v4190;

    // 0x14072fe66: imul rdi, r10
    rdi = v4192;

    // 0x14072fe7a: mov r11, r15
    r11 = v4019;

    // 0x14072fe7d: xor r11, r8
    r11 = v4213;

    // 0x14072fe84: mov rcx, r11
    rcx = v4224;

    // 0x14072fe8b: mov r14, r11
    r14 = v4224;

    // 0x14072feb5: mov r9, r8
    r9 = v4295;

    // 0x14072fec5: mov r11, r15
    r11 = v4019;

    // 0x14072fec8: xor r11, r8
    r11 = v4301;

    // 0x14072fecf: mov rcx, r11
    rcx = v4312;

    // 0x14072fed6: mov rbx, r11
    rbx = v4312;

    // 0x14072fef1: add rdi, rdx
    rdi = v4200;

    // 0x14072ff08: add rax, rdi
    rax = v4377;

    // 0x14072ff0b: mov r10, rax
    r10 = v4407;

    // 0x14072ff0e: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x14072ff12: mov rax, qword ptr [rax + 0x50]
    rax = v2054;

    // 0x14072ff20: mov rdi, rax
    rdi = v4419;

    // 0x14072ff23: xor rdi, rdx
    rdi = t1;

    // 0x14072ff26: imul rdi, rdx
    rdi = t2;

    // 0x14072ff2a: mov rcx, rdi
    rcx = v4432;

    // 0x14072ff2d: shr rcx, 0x3c
    rcx = t3;

    // 0x14072ff31: mov rsi, rdi
    rsi = v4432;

    // 0x14072ff34: shr rsi, 0x20
    rsi = t4;

    // 0x14072ff38: shr rsi, cl
    rsi = t5;

    // 0x14072ff3b: xor rsi, rdi
    rsi = t6;

    // 0x14072ff48: mov r11, rax
    r11 = v4419;

    // 0x14072ff4b: mov r9, rax
    r9 = v4419;

    // 0x14072ff4e: xor r11, r8
    r11 = t7;

    // 0x14072ff51: imul r11, r8
    r11 = t8;

    // 0x14072ff55: mov rcx, r11
    rcx = v4481;

    // 0x14072ff58: shr rcx, 0x3c
    rcx = t9;

    // 0x14072ff5c: mov rdi, r11
    rdi = v4481;

    // 0x14072ff5f: shr rdi, 0x20
    rdi = t10;

    // 0x14072ff63: shr rdi, cl
    rdi = t11;

    // 0x14072ff66: imul rsi, rdx
    rsi = t12;

    // 0x14072ff6a: xor rdi, r11
    rdi = t13;

    // 0x14072ff6d: imul rdi, r8
    rdi = t14;

    // 0x14072ff71: xor rdi, rsi
    rdi = t15;

    // 0x14072ff7e: mov r8, rax
    r8 = v4419;

    // 0x14072ff81: xor r8, rdx
    r8 = t16;

    // 0x14072ff84: imul r8, rdx
    r8 = t17;

    // 0x14072ff88: mov rcx, r8
    rcx = v4543;

    // 0x14072ff8b: shr rcx, 0x3c
    rcx = t18;

    // 0x14072ff8f: mov r11, r8
    r11 = v4543;

    // 0x14072ff92: shr r11, 0x20
    r11 = t19;

    // 0x14072ff96: shr r11, cl
    r11 = t20;

    // 0x14072ffa3: xor rcx, rdi
    rcx = t21;

    // 0x14072ffa6: xor r11, r8
    r11 = t22;

    // 0x14072ffa9: imul r11, rdx
    r11 = t23;

    // 0x14072ffad: xor r11, rsi
    r11 = t24;

    // 0x14072ffba: xor rdi, r11
    rdi = t25;

    // 0x14072ffbd: mov rax, r13
    rax = v4170;

    // 0x14072ffc6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2931;

    // 0x14072ffe2: imul rdx, r11
    rdx = v4634;

    // 0x14072ffe6: mov r14, rdx
    r14 = v4655;

    // 0x14072ffe9: or rdi, rcx
    rdi = t26;

    // 0x14072ffec: sete dil
    rdi = t27;

    // 0x14072fff0: and dil, r8b
    rdi = t28;

    // 0x14072fffd: mov rbx, r9
    rbx = v4472;

    // 0x140730004: xor r9, r8
    r9 = t29;

    // 0x140730007: imul r9, r8
    r9 = t30;

    // 0x14073000b: mov rcx, r9
    rcx = v4699;

    // 0x14073000e: shr rcx, 0x3c
    rcx = t31;

    // 0x140730012: mov r11, r9
    r11 = v4699;

    // 0x140730015: shr r11, 0x20
    r11 = t32;

    // 0x140730019: shr r11, cl
    r11 = t33;

    // 0x14073001c: xor r11, r9
    r11 = t34;

    // 0x14073001f: imul r11, r8
    r11 = t35;

    // 0x140730023: xor r11, rsi
    r11 = t36;

    // 0x140730036: sete r8b
    r8 = t37;

    // 0x14073003a: mov r11, r8
    r11 = v4763;

    // 0x140730047: mov r9, rbx
    r9 = v4679;

    // 0x14073004a: xor r9, r8
    r9 = t38;

    // 0x14073004d: imul r9, r8
    r9 = t39;

    // 0x140730051: mov rcx, r9
    rcx = v4778;

    // 0x140730054: shr rcx, 0x3c
    rcx = t40;

    // 0x140730058: mov rbx, r9
    rbx = v4778;

    // 0x14073005b: shr rbx, 0x20
    rbx = t41;

    // 0x14073005f: shr rbx, cl
    rbx = t42;

    // 0x140730062: movzx ecx, dil
    rcx = t43;

    // 0x140730066: and r11d, ecx
    r11 = t44;

    // 0x140730069: mov rdx, r11
    rdx = v4812;

    // 0x140730073: xor rbx, r9
    rbx = t45;

    // 0x140730076: imul rbx, r8
    rbx = t46;

    // 0x14073007a: xor rbx, rsi
    rbx = t47;

    // 0x140730084: mov rsi, rbx
    rsi = v4843;

    // 0x140730087: sub rsi, r10
    rsi = t48;

    // 0x14073008e: sub rsi, r14
    rsi = t49;

    // 0x14073009f: mov r9, r15
    r9 = v4019;

    // 0x1407300a2: mov r8, r15
    r8 = v4019;

    // 0x1407300a5: xor r8, rdi
    r8 = v4901;

    // 0x1407300ac: mov rcx, r8
    rcx = v4914;

    // 0x1407300b3: mov r13, r8
    r13 = v4914;

    // 0x1407300c7: add r15, rsi
    r15 = t50;

    // 0x1407300db: mov rdi, r9
    rdi = v4903;

    // 0x1407300de: mov r11, r9
    r11 = v4903;

    // 0x1407300e1: xor rdi, rsi
    rdi = v4964;

    // 0x1407300e8: mov rcx, rdi
    rcx = v4977;

    // 0x1407300ef: mov r9, rdi
    r9 = v4977;

    // 0x14073011a: mov rdi, r11
    rdi = v4968;

    // 0x14073011d: xor rdi, rsi
    rdi = v5033;

    // 0x140730124: mov rcx, rdi
    rcx = v5044;

    // 0x14073012b: mov r9, rdi
    r9 = v5044;

    // 0x14073014c: imul r15, rdx
    r15 = t51;

    // 0x140730153: mov rax, r12
    rax = v3571;

    // 0x140730159: lea rsi, [r14 + r15]
    rsi = t52;

    // 0x14073015d: add rsi, r10
    rsi = t53;

    // 0x14073016a: sub rdi, rsi
    rdi = t54;

    // 0x140730178: imul rdi, rdx
    rdi = v5127;

    // 0x14073018d: mov r14, r11
    r14 = v4968;

    // 0x140730190: mov rdx, r11
    rdx = v4968;

    // 0x14073019a: xor r14, r9
    r14 = v5161;

    // 0x1407301a1: mov rcx, r14
    rcx = v5185;

    // 0x1407301a8: mov r12, r14
    r12 = v5185;

    // 0x1407301b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1407301b6: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x1407301c0: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x1407301d3: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x1407301e1: mov r11, qword ptr [rcx + 0x150]
    r11 = v2403;

    // 0x1407301ef: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x140730207: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3071;

    // 0x14073020b: mov r11, qword ptr [rbp - 0x40]
    r11 = v3577;

    // 0x140730242: xor rdx, r8
    rdx = v5364;

    // 0x140730249: mov rcx, rdx
    rcx = v5373;

    // 0x140730250: mov r14, rdx
    r14 = v5373;

    // 0x14073026c: sub r14, r15
    r14 = t55;

    // 0x14073026f: sub r14, rdi
    r14 = t56;

    // 0x14073027c: add rax, r14
    rax = t57;

    // 0x14073027f: add rsi, r10
    rsi = t58;

    // 0x140730282: add rsi, rdi
    rsi = t59;

    // 0x14073028f: add rcx, rsi
    rcx = t60;

    // 0x140730296: add rcx, rax
    rcx = v5480;

    // 0x1407302b6: add rcx, rax
    rcx = v5517;

    // 0x1407302b9: mov r9, qword ptr [rbp - 0x68]
    r9 = v4172;

    // 0x1407302bd: imul rcx, r9
    rcx = v5519;

    // 0x1407302de: sub rax, rcx
    rax = v5544;

    // 0x1407302ee: mov r12, qword ptr [rbp - 0x58]
    r12 = v4642;

    // 0x1407302f2: imul rcx, r12
    rcx = v5587;

    // 0x14073030a: mov r11, qword ptr [rbp - 0x90]
    r11 = v4812;

    // 0x140730311: imul rcx, r11
    rcx = t61;

    // 0x140730319: sub rax, rcx
    rax = t62;

    // 0x140730326: add rdx, rax
    rdx = t63;

    // 0x140730329: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5135;

    // 0x140730330: imul rdx, rcx
    rdx = v5657;

    // 0x140730338: sub rax, rdx
    rax = t64;

    // 0x140730345: add rdx, rax
    rdx = t65;

    // 0x140730350: mov r10, rbx
    r10 = v5357;

    // 0x140730353: or r10, rcx
    r10 = v5665;

    // 0x14073037a: or rdx, qword ptr [rbp - 0xe0]
    rdx = v2899;

    // 0x14073038b: add r15, qword ptr [rbp - 0xc8]
    r15 = t66;

    // 0x140730396: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5242;

    // 0x14073039a: mov rax, rdi
    rax = v5778;

    // 0x14073039d: mov r8, qword ptr [rbp - 0x60]
    r8 = v4472;

    // 0x1407303a1: sub rax, r8
    rax = t67;

    // 0x1407303a4: imul rax, r9
    rax = v5784;

    // 0x1407303a8: add rax, r8
    rax = t68;

    // 0x1407303ab: mov r8, qword ptr [rbp - 0x98]
    r8 = v5229;

    // 0x1407303b2: sub r8, rax
    r8 = t69;

    // 0x1407303b5: mov rbx, r11
    rbx = v5630;

    // 0x1407303b8: or rdx, r11
    rdx = v5630;

    // 0x1407303c3: mov r11, r14
    r11 = v5825;

    // 0x1407303c6: or r11, r12
    r11 = v5595;

    // 0x1407303c9: or r11, rbx
    r11 = t70;

    // 0x1407303cc: mov r13, r10
    r13 = v5717;

    // 0x1407303cf: or r13, rbx
    r13 = t71;

    // 0x1407303d2: imul r15, rbx
    r15 = t72;

    // 0x1407303d6: or rbx, r12
    rbx = t73;

    // 0x1407303d9: mov r9, qword ptr [rbp - 0x20]
    r9 = v4341;

    // 0x1407303dd: or rbx, r9
    rbx = v5861;

    // 0x1407303e0: mov rsi, r8
    rsi = v5806;

    // 0x1407303e3: imul rsi, rbx
    rsi = t74;

    // 0x1407303e7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5268;

    // 0x1407303ee: xor rcx, r8
    rcx = t75;

    // 0x1407303f1: sub rcx, rax
    rcx = t76;

    // 0x1407303f4: add rax, rsi
    rax = t77;

    // 0x1407303f7: sub rcx, rsi
    rcx = t78;

    // 0x1407303fa: imul rcx, r10
    rcx = v5908;

    // 0x1407303fe: add rcx, rax
    rcx = t79;

    // 0x140730401: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x140730405: mov rax, qword ptr [rbp - 0x18]
    rax = v5492;

    // 0x140730412: or rdx, r10
    rdx = t80;

    // 0x14073041f: imul rax, rdx
    rax = t81;

    // 0x14073042d: add rcx, rax
    rcx = t82;

    // 0x140730430: imul rcx, rdi
    rcx = t83;

    // 0x140730454: xor rsi, r8
    rsi = t84;

    // 0x140730457: mov rax, qword ptr [rbp - 0x60]
    rax = v4472;

    // 0x14073045b: sub rax, rsi
    rax = t85;

    // 0x14073045e: or r11, r10
    r11 = t86;

    // 0x140730461: or r11, r9
    r11 = v6028;

    // 0x140730464: imul rax, r11
    rax = t87;

    // 0x140730468: add rax, rsi
    rax = t88;

    // 0x140730470: or r9, qword ptr [rbp - 0x68]
    r9 = v4172;

    // 0x14073047e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4968;

    // 0x140730489: mov rax, r8
    rax = v6074;

    // 0x14073048c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3471;

    // 0x140730496: imul r9, rax
    r9 = v6084;

    // 0x1407304ab: add rdi, rdx
    rdi = v6112;

    // 0x1407304ae: sub rax, rdx
    rax = v6124;

    // 0x1407304b5: add rax, rdi
    rax = v6132;

    // 0x1407304c3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5255;

    // 0x1407304ca: sub rcx, rax
    rcx = v6173;

    // 0x1407304cd: imul rcx, r11
    rcx = t89;

    // 0x1407304d1: add rcx, rax
    rcx = v6183;

    // 0x1407304dc: or rbx, r14
    rbx = v5870;

    // 0x1407304df: mov rax, qword ptr [rbp - 0xc0]
    rax = v5281;

    // 0x1407304e6: sub rax, rsi
    rax = t90;

    // 0x1407304e9: imul rbx, rax
    rbx = t91;

    // 0x1407304ed: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5242;

    // 0x1407304f1: sub rcx, rsi
    rcx = t92;

    // 0x1407304f4: sub rcx, rbx
    rcx = t93;

    // 0x1407304f7: imul rcx, r10
    rcx = v6237;

    // 0x1407304fb: add rcx, rbx
    rcx = t94;

    // 0x1407304fe: add rcx, rsi
    rcx = t95;

    // 0x14073051a: add rax, r15
    rax = t96;

    // 0x140730534: add rax, qword ptr [rbp - 0xd8]
    rax = v3435;

    // 0x14073053f: add rax, qword ptr [rbp - 0x38]
    rax = v6319;

    // 0x140730547: add rax, qword ptr [rbp - 0x28]
    rax = t97;

    // 0x14073054b: add rax, qword ptr [rbp - 0x80]
    rax = t98;

    // 0x14073054f: add rax, qword ptr [rbp - 0x78]
    rax = v6351;

    // 0x14073055d: add rcx, rax
    rcx = t99;

    // 0x140730560: add rcx, qword ptr [rbp - 0x18]
    rcx = t100;

    // 0x14073056b: pop rbp
    rbp = v2057;

    // 0x1403b8170: mov rsp, r12
    rsp = v5928;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5920;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5977;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6046;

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
    rax = v6152;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6187;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6257;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6411;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6411;

    // 0x140016112: imul r9, r8
    r9 = t101;

    // 0x140016116: mov r10, r9
    r10 = v6527;

    // 0x140016119: shr r10, 0x20
    r10 = t102;

    // 0x14001611d: mov rcx, r9
    rcx = v6527;

    // 0x140016120: shr rcx, 0x3c
    rcx = t103;

    // 0x140016124: shr r10, cl
    r10 = t104;

    // 0x140016127: xor r10, r9
    r10 = t105;

    // 0x14001612a: imul r10, r8
    r10 = t106;

    // 0x14001612e: xor r10, rax
    r10 = t107;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t108;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t109;

    // 0x140016155: xor rcx, rax
    rcx = t110;

    // 0x140016158: xor rcx, rdx
    rcx = t111;

    // 0x140016165: imul rax, r10
    rax = t112;

    // 0x140016170: sub rdx, rax
    rdx = t113;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee77 = t121;
    *(uint8_t*)0x7fff001fee76 = t122;
    *(uint8_t*)0x7fff001fee75 = t123;
    *(uint8_t*)0x7fff001fee74 = t124;
    *(uint8_t*)0x7fff001fee73 = t125;
    *(uint8_t*)0x7fff001fee72 = t126;
    *(uint8_t*)0x7fff001fee71 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feecf = t135;
    *(uint8_t*)0x7fff001feece = t136;
    *(uint8_t*)0x7fff001feecd = t137;
    *(uint8_t*)0x7fff001feecc = t138;
    *(uint8_t*)0x7fff001feecb = t139;
    *(uint8_t*)0x7fff001feeca = t140;
    *(uint8_t*)0x7fff001feec9 = t141;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001fef2f = t149;
    *(uint8_t*)0x7fff001fef2e = t150;
    *(uint8_t*)0x7fff001fef2d = t151;
    *(uint8_t*)0x7fff001fef2c = t152;
    *(uint8_t*)0x7fff001fef2b = t153;
    *(uint8_t*)0x7fff001fef2a = t154;
    *(uint8_t*)0x7fff001fef29 = t155;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t156;
    *(uint8_t*)0x7fff001fef3e = t157;
    *(uint8_t*)0x7fff001fef3d = t158;
    *(uint8_t*)0x7fff001fef3c = t159;
    *(uint8_t*)0x7fff001fef3b = t160;
    *(uint8_t*)0x7fff001fef3a = t161;
    *(uint8_t*)0x7fff001fef39 = t162;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t163;
    *(uint8_t*)0x7fff001fef46 = t164;
    *(uint8_t*)0x7fff001fef45 = t165;
    *(uint8_t*)0x7fff001fef44 = t166;
    *(uint8_t*)0x7fff001fef43 = t167;
    *(uint8_t*)0x7fff001fef42 = t168;
    *(uint8_t*)0x7fff001fef41 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t184;
    *(uint8_t*)0x7fff001fef9e = t185;
    *(uint8_t*)0x7fff001fef9d = t186;
    *(uint8_t*)0x7fff001fef9c = t187;
    *(uint8_t*)0x7fff001fef9b = t188;
    *(uint8_t*)0x7fff001fef9a = t189;
    *(uint8_t*)0x7fff001fef99 = t190;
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
    *(uint8_t*)0x7fff001fefb7 = t191;
    *(uint8_t*)0x7fff001fefb6 = t192;
    *(uint8_t*)0x7fff001fefb5 = t193;
    *(uint8_t*)0x7fff001fefb4 = t194;
    *(uint8_t*)0x7fff001fefb3 = t195;
    *(uint8_t*)0x7fff001fefb2 = t196;
    *(uint8_t*)0x7fff001fefb1 = t197;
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

    // 0x1403a158a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005dad9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005daea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14072f9c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14072f9fa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xadbf6ccc7a8680cf;

    // 0x14072f9fd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14072fa0d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xadbf6ccc7a8680d0;

    // 0x14072fa13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x14072fa4d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x4da39b86d9703fdb;

    // 0x14072fa54: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2899;

    // 0x14072fa68: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x4da39b86d9703fdc;

    // 0x14072fa72: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x14072faa3: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1612aa18efb260ce;

    // 0x14072faad: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x14072fade: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3071;

    // 0x14072faea: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x14072fb6c: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072fbad: cmp rbx, r14
    *(bytes<0>*)<sym> = v3158;

    // 0x14072fbb4: cmp rdx, r14
    *(bytes<0>*)<sym> = v3189;

    // 0x14072fbd4: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072fbe1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3435;

    // 0x14072fc19: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0x62;
    *(uint8_t*)0x7fff001fed65 = 0xd2;
    *(uint8_t*)0x7fff001fed64 = 0xb;
    *(uint8_t*)0x7fff001fed63 = 0xab;
    *(uint8_t*)0x7fff001fed62 = 0xfe;
    *(uint8_t*)0x7fff001fed61 = 0x7b;
    *(uint64_t*)0x7fff001fed60 = v3471;

    // 0x14072fc5d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3577;

    // 0x14072fd85: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x829778f64afcd277;

    // 0x14072fdb9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3984;

    // 0x14072fe4c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x24;

    // 0x14072fe55: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4172;

    // 0x14072feae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bc534ffad8ea235;

    // 0x14072fee3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4341;

    // 0x14072ffc0: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xda;
    *(uint8_t*)0x7fff001fede6 = 0xd6;
    *(uint8_t*)0x7fff001fede5 = 0xfe;
    *(uint8_t*)0x7fff001fede4 = 0xb9;
    *(uint8_t*)0x7fff001fede3 = 0x1a;
    *(uint8_t*)0x7fff001fede2 = 0xbe;
    *(uint8_t*)0x7fff001fede1 = 0x5e;
    *(uint64_t*)0x7fff001fede0 = v4170;

    // 0x14072ffde: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4642;

    // 0x140730000: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t198;
    *(uint8_t*)0x7fff001fedd6 = t199;
    *(uint8_t*)0x7fff001fedd5 = t200;
    *(uint8_t*)0x7fff001fedd4 = t201;
    *(uint8_t*)0x7fff001fedd3 = t202;
    *(uint8_t*)0x7fff001fedd2 = t203;
    *(uint8_t*)0x7fff001fedd1 = t204;
    *(uint64_t*)0x7fff001fedd0 = v4472;

    // 0x140730033: cmp r11, rcx
    *(bytes<0>*)<sym> = t205;

    // 0x140730062: movzx ecx, dil
    *(bytes<0>*)<sym> = t206;
    *(bytes<0>*)<sym> = t207;

    // 0x140730066: and r11d, ecx
    *(bytes<0>*)<sym> = t208;

    // 0x14073006c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t209;
    *(uint8_t*)0x7fff001feda6 = t210;
    *(uint8_t*)0x7fff001feda5 = t211;
    *(uint8_t*)0x7fff001feda4 = t212;
    *(uint8_t*)0x7fff001feda3 = t213;
    *(uint8_t*)0x7fff001feda2 = t214;
    *(uint8_t*)0x7fff001feda1 = t215;
    *(uint64_t*)0x7fff001feda0 = v4812;

    // 0x14073007d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t216;
    *(uint8_t*)0x7fff001fed6e = t217;
    *(uint8_t*)0x7fff001fed6d = t218;
    *(uint8_t*)0x7fff001fed6c = t219;
    *(uint8_t*)0x7fff001fed6b = t220;
    *(uint8_t*)0x7fff001fed6a = t221;
    *(uint8_t*)0x7fff001fed69 = t222;
    *(uint64_t*)0x7fff001fed68 = v4843;

    // 0x14073008a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4415;

    // 0x140730091: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4659;

    // 0x140730171: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5135;

    // 0x140730193: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4968;

    // 0x1407301b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xc0;
    *(uint8_t*)0x7fff001fed8e = 0xb9;
    *(uint8_t*)0x7fff001fed8d = 0xf0;
    *(uint8_t*)0x7fff001fed8c = 0x40;
    *(uint8_t*)0x7fff001fed8b = 0xd3;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0x6c;
    *(uint64_t*)0x7fff001fed88 = v5216;

    // 0x1407301c4: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t223;
    *(uint8_t*)0x7fff001fed9e = t224;
    *(uint8_t*)0x7fff001fed9d = t225;
    *(uint8_t*)0x7fff001fed9c = t226;
    *(uint8_t*)0x7fff001fed9b = t227;
    *(uint8_t*)0x7fff001fed9a = t228;
    *(uint8_t*)0x7fff001fed99 = t229;
    *(uint64_t*)0x7fff001fed98 = v5229;

    // 0x1407301cf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v5242;

    // 0x1407301da: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t230;
    *(uint8_t*)0x7fff001fed7e = t231;
    *(uint8_t*)0x7fff001fed7d = t232;
    *(uint8_t*)0x7fff001fed7c = t233;
    *(uint8_t*)0x7fff001fed7b = t234;
    *(uint8_t*)0x7fff001fed7a = t235;
    *(uint8_t*)0x7fff001fed79 = t236;
    *(uint64_t*)0x7fff001fed78 = v5255;

    // 0x1407301e8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t237;
    *(uint8_t*)0x7fff001fed96 = t238;
    *(uint8_t*)0x7fff001fed95 = t239;
    *(uint8_t*)0x7fff001fed94 = t240;
    *(uint8_t*)0x7fff001fed93 = t241;
    *(uint8_t*)0x7fff001fed92 = t242;
    *(uint8_t*)0x7fff001fed91 = t243;
    *(uint64_t*)0x7fff001fed90 = v5268;

    // 0x1407301f6: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t244;
    *(uint8_t*)0x7fff001fed76 = t245;
    *(uint8_t*)0x7fff001fed75 = t246;
    *(uint8_t*)0x7fff001fed74 = t247;
    *(uint8_t*)0x7fff001fed73 = t248;
    *(uint8_t*)0x7fff001fed72 = t249;
    *(uint8_t*)0x7fff001fed71 = t250;
    *(uint64_t*)0x7fff001fed70 = v5281;

    // 0x14073020f: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5298;

    // 0x14073022c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa94ec92cb977ab2b;

    // 0x140730299: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t251;
    *(uint8_t*)0x7fff001fee1e = t252;
    *(uint8_t*)0x7fff001fee1d = t253;
    *(uint8_t*)0x7fff001fee1c = t254;
    *(uint8_t*)0x7fff001fee1b = t255;
    *(uint8_t*)0x7fff001fee1a = t256;
    *(uint8_t*)0x7fff001fee19 = t257;
    *(uint64_t*)0x7fff001fee18 = v5492;

    // 0x1407302c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xfa;
    *(uint8_t*)0x7fff001fedf6 = 0xbb;
    *(uint8_t*)0x7fff001fedf5 = 0xe8;
    *(uint8_t*)0x7fff001fedf4 = 0xc6;
    *(uint8_t*)0x7fff001fedf3 = 0xd8;
    *(uint8_t*)0x7fff001fedf2 = 0x73;
    *(uint8_t*)0x7fff001fedf1 = 0x19;
    *(uint64_t*)0x7fff001fedf0 = v5529;

    // 0x1407302da: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5562;

    // 0x1407302f6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xc8;
    *(uint8_t*)0x7fff001fee06 = 0x3f;
    *(uint8_t*)0x7fff001fee05 = 0x96;
    *(uint8_t*)0x7fff001fee04 = 0x6a;
    *(uint8_t*)0x7fff001fee03 = 0x85;
    *(uint8_t*)0x7fff001fee02 = 0x74;
    *(uint8_t*)0x7fff001fee01 = 0x5;
    *(uint64_t*)0x7fff001fee00 = v5597;

    // 0x140730315: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t258;
    *(uint8_t*)0x7fff001fee0e = t259;
    *(uint8_t*)0x7fff001fee0d = t260;
    *(uint8_t*)0x7fff001fee0c = t261;
    *(uint8_t*)0x7fff001fee0b = t262;
    *(uint8_t*)0x7fff001fee0a = t263;
    *(uint8_t*)0x7fff001fee09 = t264;
    *(uint64_t*)0x7fff001fee08 = v5632;

    // 0x140730334: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t265;
    *(uint8_t*)0x7fff001fedb6 = t266;
    *(uint8_t*)0x7fff001fedb5 = t267;
    *(uint8_t*)0x7fff001fedb4 = t268;
    *(uint8_t*)0x7fff001fedb3 = t269;
    *(uint8_t*)0x7fff001fedb2 = t270;
    *(uint8_t*)0x7fff001fedb1 = t271;
    *(uint64_t*)0x7fff001fedb0 = v5667;

    // 0x14073034c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5700;

    // 0x140730409: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t272;
    *(uint8_t*)0x7fff001fee46 = t273;
    *(uint8_t*)0x7fff001fee45 = t274;
    *(uint8_t*)0x7fff001fee44 = t275;
    *(uint8_t*)0x7fff001fee43 = t276;
    *(uint8_t*)0x7fff001fee42 = t277;
    *(uint8_t*)0x7fff001fee41 = t278;
    *(uint64_t*)0x7fff001fee40 = v5930;

    // 0x14073040d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v5920;

    // 0x140730434: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t286;
    *(uint8_t*)0x7fff001fee8e = t287;
    *(uint8_t*)0x7fff001fee8d = t288;
    *(uint8_t*)0x7fff001fee8c = t289;
    *(uint8_t*)0x7fff001fee8b = t290;
    *(uint8_t*)0x7fff001fee8a = t291;
    *(uint8_t*)0x7fff001fee89 = t292;
    *(uint64_t*)0x7fff001fee88 = v5977;

    // 0x14073046b: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
    *(uint64_t*)0x7fff001fee90 = v6046;

    // 0x1407304b8: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6152;

    // 0x1407304d4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t300;
    *(uint8_t*)0x7fff001fef3e = t301;
    *(uint8_t*)0x7fff001fef3d = t302;
    *(uint8_t*)0x7fff001fef3c = t303;
    *(uint8_t*)0x7fff001fef3b = t304;
    *(uint8_t*)0x7fff001fef3a = t305;
    *(uint8_t*)0x7fff001fef39 = t306;
    *(uint64_t*)0x7fff001fef38 = v6187;

    // 0x140730501: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
    *(uint64_t*)0x7fff001fefb0 = v6257;

    // 0x14073051d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t314;
    *(uint8_t*)0x7fff001fefde = t315;
    *(uint8_t*)0x7fff001fefdd = t316;
    *(uint8_t*)0x7fff001fefdc = t317;
    *(uint8_t*)0x7fff001fefdb = t318;
    *(uint8_t*)0x7fff001fefda = t319;
    *(uint8_t*)0x7fff001fefd9 = t320;
    *(uint64_t*)0x7fff001fefd8 = v6286;

    // 0x1403b8173: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403b8178;

    // 0x1403b8180: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403b8184;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t321;
    *(uint8_t*)0x7fff001feff6 = t322;
    *(uint8_t*)0x7fff001feff5 = t323;
    *(uint8_t*)0x7fff001feff4 = t324;
    *(uint8_t*)0x7fff001feff3 = t325;
    *(uint8_t*)0x7fff001feff2 = t326;
    *(uint8_t*)0x7fff001feff1 = t327;
    *(uint64_t*)0x7fff001feff0 = v6431;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t328;
    *(uint8_t*)0x7fff001fefee = t329;
    *(uint8_t*)0x7fff001fefed = t330;
    *(uint8_t*)0x7fff001fefec = t331;
    *(uint8_t*)0x7fff001fefeb = t332;
    *(uint8_t*)0x7fff001fefea = t333;
    *(uint8_t*)0x7fff001fefe9 = t334;
    *(uint64_t*)0x7fff001fefe8 = v6461;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x4e9372ae81e63fc: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t335;
    *(uint8_t*)0xbd51a833615911e4 = t335;

    // 0x4e9372ae81e63fe: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t336;
    *(uint8_t*)0xbd51a833615911e4 = t336;

    // 0x4e9372ae81e6400: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t337;
    *(uint8_t*)0xbd51a833615911e4 = t337;

    // 0x4e9372ae81e6402: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t338;
    *(uint8_t*)0xbd51a833615911e4 = t338;

    // 0x4e9372ae81e6404: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t339;
    *(uint8_t*)0xbd51a833615911e4 = t339;

    // 0x4e9372ae81e6406: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t340;
    *(uint8_t*)0xbd51a833615911e4 = t340;

    // 0x4e9372ae81e6408: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t341;
    *(uint8_t*)0xbd51a833615911e4 = t341;

    // 0x4e9372ae81e640a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t342;
    *(uint8_t*)0xbd51a833615911e4 = t342;

    // 0x4e9372ae81e640c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t343;
    *(uint8_t*)0xbd51a833615911e4 = t343;

    // 0x4e9372ae81e640e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t344;
    *(uint8_t*)0xbd51a833615911e4 = t344;

    // 0x4e9372ae81e6410: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t345;
    *(uint8_t*)0xbd51a833615911e4 = t345;

    // 0x4e9372ae81e6412: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t346;
    *(uint8_t*)0xbd51a833615911e4 = t346;

    // 0x4e9372ae81e6414: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t347;
    *(uint8_t*)0xbd51a833615911e4 = t347;

    // 0x4e9372ae81e6416: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t348;
    *(uint8_t*)0xbd51a833615911e4 = t348;

    // 0x4e9372ae81e6418: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t349;
    *(uint8_t*)0xbd51a833615911e4 = t349;

    // 0x4e9372ae81e641a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t350;
    *(uint8_t*)0xbd51a833615911e4 = t350;

    // 0x4e9372ae81e641c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t351;
    *(uint8_t*)0xbd51a833615911e4 = t351;

    // 0x4e9372ae81e641e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t352;
    *(uint8_t*)0xbd51a833615911e4 = t352;

    // 0x4e9372ae81e6420: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t353;
    *(uint8_t*)0xbd51a833615911e4 = t353;

    // 0x4e9372ae81e6422: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t354;
    *(uint8_t*)0xbd51a833615911e4 = t354;

    // 0x4e9372ae81e6424: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t355;
    *(uint8_t*)0xbd51a833615911e4 = t355;

    // 0x4e9372ae81e6426: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t356;
    *(uint8_t*)0xbd51a833615911e4 = t356;

    // 0x4e9372ae81e6428: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t357;
    *(uint8_t*)0xbd51a833615911e4 = t357;

    // 0x4e9372ae81e642a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t358;
    *(uint8_t*)0xbd51a833615911e4 = t358;

    // 0x4e9372ae81e642c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t359;
    *(uint8_t*)0xbd51a833615911e4 = t359;

    // 0x4e9372ae81e642e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t360;
    *(uint8_t*)0xbd51a833615911e4 = t360;

    // 0x4e9372ae81e6430: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t361;
    *(uint8_t*)0xbd51a833615911e4 = t361;

    // 0x4e9372ae81e6432: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t362;
    *(uint8_t*)0xbd51a833615911e4 = t362;

    // 0x4e9372ae81e6434: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t363;
    *(uint8_t*)0xbd51a833615911e4 = t363;

    // 0x4e9372ae81e6436: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t364;
    *(uint8_t*)0xbd51a833615911e4 = t364;

    // 0x4e9372ae81e6438: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t365;
    *(uint8_t*)0xbd51a833615911e4 = t365;

    // 0x4e9372ae81e643a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t366;
    *(uint8_t*)0xbd51a833615911e4 = t366;

    // 0x4e9372ae81e643c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t367;
    *(uint8_t*)0xbd51a833615911e4 = t367;

    // 0x4e9372ae81e643e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t368;
    *(uint8_t*)0xbd51a833615911e4 = t368;

    // 0x4e9372ae81e6440: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t369;
    *(uint8_t*)0xbd51a833615911e4 = t369;

    // 0x4e9372ae81e6442: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t370;
    *(uint8_t*)0xbd51a833615911e4 = t370;

    // 0x4e9372ae81e6444: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t371;
    *(uint8_t*)0xbd51a833615911e4 = t371;

    // 0x4e9372ae81e6446: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t372;
    *(uint8_t*)0xbd51a833615911e4 = t372;

    // 0x4e9372ae81e6448: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t373;
    *(uint8_t*)0xbd51a833615911e4 = t373;

    // 0x4e9372ae81e644a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t374;
    *(uint8_t*)0xbd51a833615911e4 = t374;

    // 0x4e9372ae81e644c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t375;
    *(uint8_t*)0xbd51a833615911e4 = t375;

    // 0x4e9372ae81e644e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t376;
    *(uint8_t*)0xbd51a833615911e4 = t376;

    // 0x4e9372ae81e6450: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t377;
    *(uint8_t*)0xbd51a833615911e4 = t377;
```
