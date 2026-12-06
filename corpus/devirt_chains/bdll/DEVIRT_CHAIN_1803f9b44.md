# Devirtualized pseudocode — chain bdll_1803f9b44

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9b44` |
| seed | `0xbfbd62123cb26c0e` |
| insns_emulated | `896` |
| expected_insns | `804` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 800 |
| raw mem_writes | 1058 |
| stmts after lifting | 1858 |
| constant-only writes before fold | 1045 |
| constant-only writes after fold  | 1045 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 519 |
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
    t1 = (v4570 ^ v4568)
    t2 = (v4572 * v4568)
    t3 = (v4583 >> 0x3c)
    t4 = (v4592 >> 0x20)
    t5 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
    t6 = (v4601 ^ v4579)
    t7 = (v4618 * v4568)
    t8 = (v4631 ^ v4629)
    t9 = (v4633 * v4629)
   t10 = (v4644 >> 0x3c)
   t11 = (v4653 >> 0x20)
   t12 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t13 = (v4662 ^ v4640)
   t14 = (v4669 * v4629)
   t15 = (v4625 ^ v4676)
   t16 = (v4687 ^ v4680)
   t17 = (v4698 ^ v4696)
   t18 = (v4700 * v4696)
   t19 = (v4711 >> 0x3c)
   t20 = (v4720 >> 0x20)
   t21 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t22 = (v4729 ^ v4707)
   t23 = (v4736 * v4696)
   t24 = (v4743 ^ v4676)
   t25 = (v4756 ^ v4754)
   t26 = (v4758 * v4754)
   t27 = (v4769 >> 0x3c)
   t28 = (v4778 >> 0x20)
   t29 = (v4780 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
   t30 = (v4794 ^ v4747)
   t31 = (v4796 | v4689)
   t32 = (v4787 ^ v4765)
   t33 = (v4810 * v4754)
   t34 = (v4817 ^ v4676)
   t35 = (v4828 ^ v4821)
   t36 = (v4830 | v4803)
   t37 = concat(0x0, ((v4907 == 1) ? 0x1 : 0x0))
   t38 = (v4292 - v4333)
   t39 = (v4387 - v4942)
   t40 = (v4928 - v4956)
   t41 = -(v4956)
   t42 = (v4980 - v4333)
   t43 = (v4990 ^ v4992)
   t44 = (v4994 * v4992)
   t45 = (v5005 >> 0x3c)
   t46 = (v5014 >> 0x20)
   t47 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
   t48 = zext<?>(v5030)
   t49 = (v5023 ^ v5001)
   t50 = (v5038 * v4992)
   t51 = (v5045 ^ v4676)
   t52 = (v5049 - v4185)
   t53 = (v5067 - v4200)
   t54 = (v5083 - v4891)
   t55 = (v5099 + v5091)
   t56 = (v5101 * v5031)
   t57 = (v5127 + v5135)
   t58 = (v4982 + v4374)
   t59 = (v5201 - v5197)
   t60 = (v4952 + v4942)
   t61 = (v4964 - v5209)
   t62 = (v5225 + v5209)
   t63 = (v5265 - v5283)
   t64 = (v5273 + v5283)
   t65 = (v5287 * v5031)
   t66 = (v5295 + v5303)
   t67 = (v5341 - v5339)
   t68 = (v5393 - v5339)
   t69 = (v5343 - v5434)
   t70 = (v5478 - v5434)
   t71 = (v5482 - v5339)
   t72 = (v5490 + v5458)
   t73 = (v5514 + v5506)
   t74 = (v5434 + v5339)
   t75 = (v5536 + v5528)
   t76 = (v5442 - v5528)
   t77 = (v5528 + v5434)
   t78 = -(v5576)
   t79 = (v5568 + v5600)
   t80 = (v5584 - v5600)
   t81 = (v5612 * v5031)
   t82 = (v5620 + v5604)
   t83 = (v5729 - v5480)
   t84 = (v5758 - v5721)
   t85 = (v5770 - v5833)
   t86 = (v5917 - v5905)
   t87 = (v5919 * v5031)
   t88 = (v5950 - v5675)
   t89 = (v5960 + v5952)
   t90 = (v6078 - v6076)
   t91 = (v6107 - v6092)
   t92 = (v6080 - v6146)
   t93 = (v6109 - v6142)
   t94 = (v6203 - v6188)
   t95 = (v6230 - v6142)
   t96 = (v6244 - v6188)
   t97 = (v6276 + v6268)
   t98 = (v6286 - v3401)
   t99 = (v6296 + v6288)
  t100 = (v6442 - v6436)
  t101 = (v6450 * v6458)
  t102 = (v6475 * v6458)
  t103 = (v6428 * v6458)
  t104 = (v6458 | v4878)
  t105 = (v6512 - v6530)
  t106 = (v6534 * v6503)
  t107 = (v6542 + v6550)
  t108 = (v6142 + v4374)
  t109 = (v6591 + v6188)
  t110 = (v6607 + v6436)
  t111 = (v6615 + v6460)
  t112 = (v4361 - v5480)
  t113 = (v6644 - v6646)
  t114 = (v6656 + v6648)
  t115 = (v6704 - v6700)
  t116 = (v6712 * v6503)
  t117 = (v6732 + v6720)
  t118 = (v6771 + v6477)
  t119 = (v6838 + v6492)
  t120 = (v6854 + v6846)
  t121 = (v6856 + v5150)
  t122 = (v7018 * v7016)
  t123 = (v7024 >> 0x20)
  t124 = (v7033 >> 0x3c)
  t125 = (v7026 >> (zext<64>(extract<7:0>(v7035)) & 0x3f))
  t126 = (v7042 ^ v7020)
  t127 = (v7049 * v7016)
  t128 = (v7056 ^ v7014)
  t129 = (v7067 * v7060)
  t130 = (v7073 ^ v7069)
  t131 = (v7060 * v7090)
  t132 = (v7096 ^ v7092)
  t133 = (v7115 * v7012)
  t134 = extract<127:64>((zext<?>(v7115) * zext<?>(v7012)))
  t135 = extract<63:0>(bvudiv(concat(v7118, v7117), zext<?>(v6904)))
  t136 = extract<63:0>(bvurem(concat(v7118, v7117), zext<?>(v6904)))
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2247)
  t194 = extract<55:48>(v2247)
  t195 = extract<47:40>(v2247)
  t196 = extract<39:32>(v2247)
  t197 = extract<31:24>(v2247)
  t198 = extract<23:16>(v2247)
  t199 = extract<15:8>(v2247)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v4279)
  t222 = extract<55:48>(v4279)
  t223 = extract<47:40>(v4279)
  t224 = extract<39:32>(v4279)
  t225 = extract<31:24>(v4279)
  t226 = extract<23:16>(v4279)
  t227 = extract<15:8>(v4279)
  t228 = extract<63:56>(v4294)
  t229 = extract<55:48>(v4294)
  t230 = extract<47:40>(v4294)
  t231 = extract<39:32>(v4294)
  t232 = extract<31:24>(v4294)
  t233 = extract<23:16>(v4294)
  t234 = extract<15:8>(v4294)
  t235 = extract<63:56>(v4307)
  t236 = extract<55:48>(v4307)
  t237 = extract<47:40>(v4307)
  t238 = extract<39:32>(v4307)
  t239 = extract<31:24>(v4307)
  t240 = extract<23:16>(v4307)
  t241 = extract<15:8>(v4307)
  t242 = extract<63:56>(v4320)
  t243 = extract<55:48>(v4320)
  t244 = extract<47:40>(v4320)
  t245 = extract<39:32>(v4320)
  t246 = extract<31:24>(v4320)
  t247 = extract<23:16>(v4320)
  t248 = extract<15:8>(v4320)
  t249 = extract<63:56>(v4348)
  t250 = extract<55:48>(v4348)
  t251 = extract<47:40>(v4348)
  t252 = extract<39:32>(v4348)
  t253 = extract<31:24>(v4348)
  t254 = extract<23:16>(v4348)
  t255 = extract<15:8>(v4348)
  t256 = extract<63:56>(v4361)
  t257 = extract<55:48>(v4361)
  t258 = extract<47:40>(v4361)
  t259 = extract<39:32>(v4361)
  t260 = extract<31:24>(v4361)
  t261 = extract<23:16>(v4361)
  t262 = extract<15:8>(v4361)
  t263 = extract<63:56>(v4389)
  t264 = extract<55:48>(v4389)
  t265 = extract<47:40>(v4389)
  t266 = extract<39:32>(v4389)
  t267 = extract<31:24>(v4389)
  t268 = extract<23:16>(v4389)
  t269 = extract<15:8>(v4389)
  t270 = (extract<31:0>(v4926) & 0x1)
  t271 = extract<63:56>(v5049)
  t272 = extract<55:48>(v5049)
  t273 = extract<47:40>(v5049)
  t274 = extract<39:32>(v5049)
  t275 = extract<31:24>(v5049)
  t276 = extract<23:16>(v5049)
  t277 = extract<15:8>(v5049)
  t278 = extract<63:56>(v5031)
  t279 = extract<55:48>(v5031)
  t280 = extract<47:40>(v5031)
  t281 = extract<39:32>(v5031)
  t282 = extract<31:24>(v5030)
  t283 = extract<23:16>(v5030)
  t284 = extract<15:8>(v5030)
  t285 = extract<63:56>(v5150)
  t286 = extract<55:48>(v5150)
  t287 = extract<47:40>(v5150)
  t288 = extract<39:32>(v5150)
  t289 = extract<31:24>(v5150)
  t290 = extract<23:16>(v5150)
  t291 = extract<15:8>(v5150)
  t292 = extract<63:56>(v5158)
  t293 = extract<55:48>(v5158)
  t294 = extract<47:40>(v5158)
  t295 = extract<39:32>(v5158)
  t296 = extract<31:24>(v5158)
  t297 = extract<23:16>(v5158)
  t298 = extract<15:8>(v5158)
  t299 = extract<63:56>(v5307)
  t300 = extract<55:48>(v5307)
  t301 = extract<47:40>(v5307)
  t302 = extract<39:32>(v5307)
  t303 = extract<31:24>(v5307)
  t304 = extract<23:16>(v5307)
  t305 = extract<15:8>(v5307)
  t306 = extract<63:56>(v5624)
  t307 = extract<55:48>(v5624)
  t308 = extract<47:40>(v5624)
  t309 = extract<39:32>(v5624)
  t310 = extract<31:24>(v5624)
  t311 = extract<23:16>(v5624)
  t312 = extract<15:8>(v5624)
  t313 = extract<63:56>((v4361 - v5480))
  t314 = extract<55:48>((v4361 - v5480))
  t315 = extract<47:40>((v4361 - v5480))
  t316 = extract<39:32>((v4361 - v5480))
  t317 = extract<31:24>((v4361 - v5480))
  t318 = extract<23:16>((v4361 - v5480))
  t319 = extract<15:8>((v4361 - v5480))
  t320 = extract<63:56>(v5931)
  t321 = extract<55:48>(v5931)
  t322 = extract<47:40>(v5931)
  t323 = extract<39:32>(v5931)
  t324 = extract<31:24>(v5931)
  t325 = extract<23:16>(v5931)
  t326 = extract<15:8>(v5931)
  t327 = extract<63:56>(v5962)
  t328 = extract<55:48>(v5962)
  t329 = extract<47:40>(v5962)
  t330 = extract<39:32>(v5962)
  t331 = extract<31:24>(v5962)
  t332 = extract<23:16>(v5962)
  t333 = extract<15:8>(v5962)
  t334 = extract<63:56>(v6188)
  t335 = extract<55:48>(v6188)
  t336 = extract<47:40>(v6188)
  t337 = extract<39:32>(v6188)
  t338 = extract<31:24>(v6188)
  t339 = extract<23:16>(v6188)
  t340 = extract<15:8>(v6188)
  t341 = extract<63:56>(v6211)
  t342 = extract<55:48>(v6211)
  t343 = extract<47:40>(v6211)
  t344 = extract<39:32>(v6211)
  t345 = extract<31:24>(v6211)
  t346 = extract<23:16>(v6211)
  t347 = extract<15:8>(v6211)
  t348 = extract<63:56>(v6298)
  t349 = extract<55:48>(v6298)
  t350 = extract<47:40>(v6298)
  t351 = extract<39:32>(v6298)
  t352 = extract<31:24>(v6298)
  t353 = extract<23:16>(v6298)
  t354 = extract<15:8>(v6298)
  t355 = extract<63:56>(v6460)
  t356 = extract<55:48>(v6460)
  t357 = extract<47:40>(v6460)
  t358 = extract<39:32>(v6460)
  t359 = extract<31:24>(v6460)
  t360 = extract<23:16>(v6460)
  t361 = extract<15:8>(v6460)
  t362 = extract<63:56>(v6477)
  t363 = extract<55:48>(v6477)
  t364 = extract<47:40>(v6477)
  t365 = extract<39:32>(v6477)
  t366 = extract<31:24>(v6477)
  t367 = extract<23:16>(v6477)
  t368 = extract<15:8>(v6477)
  t369 = extract<63:56>(v6554)
  t370 = extract<55:48>(v6554)
  t371 = extract<47:40>(v6554)
  t372 = extract<39:32>(v6554)
  t373 = extract<31:24>(v6554)
  t374 = extract<23:16>(v6554)
  t375 = extract<15:8>(v6554)
  t376 = extract<63:56>(v6623)
  t377 = extract<55:48>(v6623)
  t378 = extract<47:40>(v6623)
  t379 = extract<39:32>(v6623)
  t380 = extract<31:24>(v6623)
  t381 = extract<23:16>(v6623)
  t382 = extract<15:8>(v6623)
  t383 = extract<63:56>(v6740)
  t384 = extract<55:48>(v6740)
  t385 = extract<47:40>(v6740)
  t386 = extract<39:32>(v6740)
  t387 = extract<31:24>(v6740)
  t388 = extract<23:16>(v6740)
  t389 = extract<15:8>(v6740)
  t390 = extract<63:56>(v6779)
  t391 = extract<55:48>(v6779)
  t392 = extract<47:40>(v6779)
  t393 = extract<39:32>(v6779)
  t394 = extract<31:24>(v6779)
  t395 = extract<23:16>(v6779)
  t396 = extract<15:8>(v6779)
  t397 = extract<63:56>(v6940)
  t398 = extract<55:48>(v6940)
  t399 = extract<47:40>(v6940)
  t400 = extract<39:32>(v6940)
  t401 = extract<31:24>(v6940)
  t402 = extract<23:16>(v6940)
  t403 = extract<15:8>(v6940)
  t404 = extract<63:56>(v6898)
  t405 = extract<55:48>(v6898)
  t406 = extract<47:40>(v6898)
  t407 = extract<39:32>(v6898)
  t408 = extract<31:24>(v6898)
  t409 = extract<23:16>(v6898)
  t410 = extract<15:8>(v6898)
  t411 = extract<63:56>(v6932)
  t412 = extract<55:48>(v6932)
  t413 = extract<47:40>(v6932)
  t414 = extract<39:32>(v6932)
  t415 = extract<31:24>(v6932)
  t416 = extract<23:16>(v6932)
  t417 = extract<15:8>(v6932)
  t418 = (v6926 & v7075)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fd9324: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18175416f: mov rbp, rsp
    rbp = v2770;

    // 0x181754179: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18175417e: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1817541ba: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1817541e3: imul r12, rsi
    r12 = v2870;

    // 0x18175421b: imul rcx, r15
    rcx = v2928;

    // 0x181754233: mov r10, r9
    r10 = v2957;

    // 0x181754243: mov r9, rdi
    r9 = v2794;

    // 0x181754259: imul rdi, r10
    rdi = v2990;

    // 0x181754298: imul rdx, rsi
    rdx = v3077;

    // 0x1817542a9: mov r14, r9
    r14 = v2970;

    // 0x1817542bf: imul rdi, r10
    rdi = v3118;

    // 0x1817542da: mov r8, rax
    r8 = v2838;

    // 0x1817542dd: xor r8, rdx
    r8 = v3165;

    // 0x1817542e4: mov rcx, r8
    rcx = v3176;

    // 0x1817542eb: mov r11, r8
    r11 = v3176;

    // 0x1817542ff: mov r10, rax
    r10 = v2838;

    // 0x181754302: xor r10, r9
    r10 = v3205;

    // 0x181754309: mov rcx, r10
    rcx = v3216;

    // 0x181754310: mov rdi, r10
    rdi = v3216;

    // 0x181754332: mov r9, rax
    r9 = v2838;

    // 0x181754335: xor r9, r8
    r9 = v3267;

    // 0x18175433c: mov rcx, r9
    rcx = v3278;

    // 0x181754343: mov rdx, r9
    rdx = v3278;

    // 0x181754361: mov r9, rax
    r9 = v2838;

    // 0x181754364: xor r9, r8
    r9 = v3325;

    // 0x18175436b: mov rcx, r9
    rcx = v3336;

    // 0x181754372: mov r10, r9
    r10 = v3336;

    // 0x1817543c9: mov r9, rax
    r9 = v2838;

    // 0x1817543cc: xor r9, r8
    r9 = v3445;

    // 0x1817543d3: mov rcx, r9
    rcx = v3456;

    // 0x1817543da: mov r10, r9
    r10 = v3456;

    // 0x181754405: mov r13, rcx
    r13 = v3517;

    // 0x181754416: mov r10, rax
    r10 = v2838;

    // 0x181754419: xor r10, r9
    r10 = v3537;

    // 0x181754420: mov rcx, r10
    rcx = v3548;

    // 0x181754427: mov r8, r10
    r8 = v3548;

    // 0x18175443b: mov rbx, rax
    rbx = v2838;

    // 0x18175443e: xor rbx, r11
    rbx = v3577;

    // 0x181754445: mov rcx, rbx
    rcx = v3588;

    // 0x18175444c: mov rdi, rbx
    rdi = v3588;

    // 0x18175447e: mov r10, rax
    r10 = v2838;

    // 0x181754481: xor r10, r8
    r10 = v3655;

    // 0x181754488: mov rcx, r10
    rcx = v3666;

    // 0x18175448f: mov r11, r10
    r11 = v3666;

    // 0x1817544c8: sub r8, rdx
    r8 = v3746;

    // 0x1817544cb: imul r8, r10
    r8 = v3748;

    // 0x1817544df: mov r10, rax
    r10 = v2838;

    // 0x1817544e2: xor r10, r9
    r10 = v3769;

    // 0x1817544e9: mov rcx, r10
    rcx = v3780;

    // 0x1817544f0: mov r11, r10
    r11 = v3780;

    // 0x181754525: mov r11, r9
    r11 = v3850;

    // 0x181754536: mov r9, rax
    r9 = v2838;

    // 0x181754539: xor r9, rsi
    r9 = v3870;

    // 0x181754540: mov rcx, r9
    rcx = v3881;

    // 0x181754547: mov r10, r9
    r10 = v3881;

    // 0x18175455b: add r8, rdx
    r8 = v3756;

    // 0x181754572: add rcx, r8
    rcx = v3928;

    // 0x181754575: mov r11, rcx
    r11 = v3958;

    // 0x181754582: mov rsi, rax
    rsi = v2838;

    // 0x181754585: xor rsi, rdx
    rsi = v3968;

    // 0x18175458c: mov rcx, rsi
    rcx = v3979;

    // 0x181754593: mov r8, rsi
    r8 = v3979;

    // 0x1817545a7: mov r9, rax
    r9 = v2838;

    // 0x1817545aa: xor r9, rdi
    r9 = v4008;

    // 0x1817545b1: mov rcx, r9
    rcx = v4019;

    // 0x1817545b8: mov r10, r9
    r10 = v4019;

    // 0x1817545ea: mov rdi, rax
    rdi = v2838;

    // 0x1817545ed: xor rdi, rsi
    rdi = v4086;

    // 0x1817545f4: mov rcx, rdi
    rcx = v4097;

    // 0x1817545fb: mov r9, rdi
    r9 = v4097;

    // 0x181754623: mov r10, r15
    r10 = v2899;

    // 0x181754636: mov r9, r11
    r9 = v3966;

    // 0x181754640: imul rdi, rsi
    rdi = v4177;

    // 0x181754658: mov r14, rax
    r14 = v2838;

    // 0x18175465b: xor r14, rsi
    r14 = v4224;

    // 0x181754662: mov rcx, r14
    rcx = v4235;

    // 0x181754669: mov rdi, r14
    rdi = v4235;

    // 0x181754673: mov r15, qword ptr [rbp - 0x58]
    r15 = v2673;

    // 0x181754677: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x181754681: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x18175468c: mov r13, qword ptr [r15 + 0x38]
    r13 = v2050;

    // 0x181754690: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x181754698: mov rcx, qword ptr [r15 + 0x80]
    rcx = v2049;

    // 0x1817546a3: mov rcx, qword ptr [r15 + 0xa0]
    rcx = v2055;

    // 0x1817546ae: mov rbx, qword ptr [r15 + 0xb8]
    rbx = v2054;

    // 0x1817546b5: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2398;

    // 0x1817546c3: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v2051;

    // 0x1817546ce: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2247;

    // 0x1817546ea: mov r11, qword ptr [r15 + 0x120]
    r11 = v2058;

    // 0x1817546f1: mov rcx, qword ptr [r15 + 0x138]
    rcx = v2053;

    // 0x18175472d: mov r10, rsi
    r10 = v4457;

    // 0x18175473a: xor rax, rdi
    rax = v4461;

    // 0x181754741: mov rcx, rax
    rcx = v4470;

    // 0x181754748: mov rsi, rax
    rsi = v4470;

    // 0x181754766: mov r8, r9
    r8 = v4185;

    // 0x181754770: mov r9, qword ptr [rbp - 0x38]
    r9 = v4200;

    // 0x181754781: mov rdx, rbx
    rdx = v4333;

    // 0x181754784: xor rdx, rax
    rdx = t1;

    // 0x181754787: imul rdx, rax
    rdx = t2;

    // 0x18175478b: mov rcx, rdx
    rcx = v4579;

    // 0x18175478e: shr rcx, 0x3c
    rcx = t3;

    // 0x181754792: mov rdi, rdx
    rdi = v4579;

    // 0x181754795: shr rdi, 0x20
    rdi = t4;

    // 0x181754799: shr rdi, cl
    rdi = t5;

    // 0x1817547a9: xor rdi, rdx
    rdi = t6;

    // 0x1817547ac: imul rdi, rax
    rdi = t7;

    // 0x1817547ba: mov rsi, rbx
    rsi = v4333;

    // 0x1817547bd: xor rsi, rax
    rsi = t8;

    // 0x1817547c0: imul rsi, rax
    rsi = t9;

    // 0x1817547c4: mov rcx, rsi
    rcx = v4640;

    // 0x1817547c7: shr rcx, 0x3c
    rcx = t10;

    // 0x1817547cb: mov rdx, rsi
    rdx = v4640;

    // 0x1817547ce: shr rdx, 0x20
    rdx = t11;

    // 0x1817547d2: shr rdx, cl
    rdx = t12;

    // 0x1817547d5: xor rdx, rsi
    rdx = t13;

    // 0x1817547d8: imul rdx, rax
    rdx = t14;

    // 0x1817547dc: xor rdi, rdx
    rdi = t15;

    // 0x1817547e9: xor rax, rdi
    rax = t16;

    // 0x1817547f6: mov r14, rbx
    r14 = v4333;

    // 0x1817547f9: xor r14, rdi
    r14 = t17;

    // 0x1817547fc: imul r14, rdi
    r14 = t18;

    // 0x181754800: mov rcx, r14
    rcx = v4707;

    // 0x181754803: shr rcx, 0x3c
    rcx = t19;

    // 0x181754807: mov rsi, r14
    rsi = v4707;

    // 0x18175480a: shr rsi, 0x20
    rsi = t20;

    // 0x18175480e: shr rsi, cl
    rsi = t21;

    // 0x181754811: xor rsi, r14
    rsi = t22;

    // 0x181754814: imul rsi, rdi
    rsi = t23;

    // 0x181754818: xor rsi, rdx
    rsi = t24;

    // 0x181754825: mov r14, rbx
    r14 = v4333;

    // 0x181754828: xor r14, rdi
    r14 = t25;

    // 0x18175482b: imul r14, rdi
    r14 = t26;

    // 0x18175482f: mov rcx, r14
    rcx = v4765;

    // 0x181754832: shr rcx, 0x3c
    rcx = t27;

    // 0x181754836: mov r12, r14
    r12 = v4765;

    // 0x181754839: shr r12, 0x20
    r12 = t28;

    // 0x18175483d: shr r12, cl
    r12 = t29;

    // 0x18175484a: xor rcx, rsi
    rcx = t30;

    // 0x18175484d: or rcx, rax
    rcx = t31;

    // 0x181754850: xor r12, r14
    r12 = t32;

    // 0x181754853: imul r12, rdi
    r12 = t33;

    // 0x181754857: xor r12, rdx
    r12 = t34;

    // 0x181754864: xor rax, r12
    rax = t35;

    // 0x18175486c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2959;

    // 0x181754877: add r9, r15
    r9 = v4558;

    // 0x181754892: imul r10, rsi
    r10 = v4870;

    // 0x181754898: or rax, rcx
    rax = t36;

    // 0x1817548a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3146;

    // 0x1817548b3: sete dil
    rdi = t37;

    // 0x1817548b7: sub r13, rbx
    r13 = t38;

    // 0x1817548ba: mov r12, qword ptr [rbp - 0x18]
    r12 = v3517;

    // 0x1817548c2: lea r14, [rbx + r12]
    r14 = v4333;

    // 0x1817548c6: sub r11, r14
    r11 = t39;

    // 0x1817548c9: imul r11, qword ptr [rbp - 8]
    r11 = v4944;

    // 0x1817548ce: add r12, r11
    r12 = v4952;

    // 0x1817548d1: sub r13, r12
    r13 = t40;

    // 0x1817548d4: neg r12
    r12 = t41;

    // 0x1817548d7: mov rsi, r12
    rsi = v4972;

    // 0x1817548da: sub rsi, rbx
    rsi = t42;

    // 0x1817548dd: mov rax, rbx
    rax = v4333;

    // 0x1817548ea: xor rax, r8
    rax = t43;

    // 0x1817548ed: imul rax, r8
    rax = t44;

    // 0x1817548f1: mov rcx, rax
    rcx = v5001;

    // 0x1817548f4: shr rcx, 0x3c
    rcx = t45;

    // 0x1817548f8: mov rbx, rax
    rbx = v5001;

    // 0x1817548fb: shr rbx, 0x20
    rbx = t46;

    // 0x1817548ff: shr rbx, cl
    rbx = t47;

    // 0x181754902: and edi, dword ptr [rbp - 0x10]
    rdi = t48;

    // 0x181754905: xor rbx, rax
    rbx = t49;

    // 0x181754908: imul rbx, r8
    rbx = t50;

    // 0x18175490c: xor rbx, rdx
    rbx = t51;

    // 0x181754916: sub rbx, qword ptr [rbp - 0x68]
    rbx = t52;

    // 0x18175491a: sub rbx, qword ptr [rbp - 0x38]
    rbx = t53;

    // 0x18175491e: sub rbx, r15
    rbx = v5075;

    // 0x181754921: sub rbx, r10
    rbx = t54;

    // 0x18175492e: add rdx, rbx
    rdx = t55;

    // 0x181754948: imul rdx, rdi
    rdx = t56;

    // 0x181754950: add rcx, rdx
    rcx = t57;

    // 0x181754953: mov rdx, rcx
    rdx = v5150;

    // 0x18175495a: mov rcx, r13
    rcx = v4964;

    // 0x18175495d: mov r15, qword ptr [rbp - 0x48]
    r15 = v3850;

    // 0x181754965: add rsi, qword ptr [rbp - 0x90]
    rsi = t58;

    // 0x18175496c: sub rsi, rcx
    rsi = v5179;

    // 0x18175496f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4187;

    // 0x181754973: imul rsi, rbx
    rsi = v5187;

    // 0x181754977: sub r12, rcx
    r12 = v4972;

    // 0x18175497a: add rcx, rsi
    rcx = v5197;

    // 0x18175497d: sub r12, rsi
    r12 = t59;

    // 0x181754980: add r11, r14
    r11 = t60;

    // 0x181754983: sub r13, rcx
    r13 = t61;

    // 0x181754986: add r11, rcx
    r11 = t62;

    // 0x181754989: mov rcx, r13
    rcx = v5233;

    // 0x18175498c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4501;

    // 0x181754994: sub r12, rcx
    r12 = v5217;

    // 0x181754997: sub r13, rcx
    r13 = v5233;

    // 0x18175499a: add r11, rcx
    r11 = v5241;

    // 0x18175499d: mov r10, qword ptr [rbp - 0x50]
    r10 = v4878;

    // 0x1817549a1: imul r12, r10
    r12 = v5257;

    // 0x1817549a5: sub r13, r12
    r13 = t63;

    // 0x1817549a8: add r11, r12
    r11 = t64;

    // 0x1817549ab: imul r13, rdi
    r13 = t65;

    // 0x1817549af: add r11, r13
    r11 = t66;

    // 0x1817549b2: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1817549bd: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4389;

    // 0x1817549c4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4294;

    // 0x1817549c8: sub rdi, r8
    rdi = t67;

    // 0x1817549cb: mov r11, qword ptr [rbp - 0x18]
    r11 = v3517;

    // 0x1817549cf: mov rcx, r11
    rcx = v5351;

    // 0x1817549e0: mov r9, qword ptr [rbp - 0x40]
    r9 = v3098;

    // 0x1817549f5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4335;

    // 0x181754a06: sub rax, r8
    rax = t68;

    // 0x181754a09: sub rax, rcx
    rax = v5412;

    // 0x181754a0c: mov r13, qword ptr [rbp - 8]
    r13 = v3728;

    // 0x181754a10: imul rax, r13
    rax = v5420;

    // 0x181754a14: add rax, rcx
    rax = v5430;

    // 0x181754a17: sub rdi, rax
    rdi = t69;

    // 0x181754a1a: mov rdx, rdi
    rdx = v5442;

    // 0x181754a32: mov r15, r9
    r15 = v5361;

    // 0x181754a35: mov rsi, r12
    rsi = v5383;

    // 0x181754a38: mov r9, r12
    r9 = v5383;

    // 0x181754a3b: sub rsi, rax
    rsi = t70;

    // 0x181754a3e: sub rsi, r8
    rsi = t71;

    // 0x181754a41: add rsi, rcx
    rsi = t72;

    // 0x181754a44: sub rsi, rdx
    rsi = v5498;

    // 0x181754a51: add rcx, rsi
    rcx = t73;

    // 0x181754a54: imul rcx, rbx
    rcx = v5516;

    // 0x181754a58: add rcx, rdx
    rcx = v5524;

    // 0x181754a5b: lea rdx, [rax + r8]
    rdx = t74;

    // 0x181754a5f: add rdx, rcx
    rdx = t75;

    // 0x181754a62: sub rdi, rcx
    rdi = t76;

    // 0x181754a65: add rcx, rax
    rcx = t77;

    // 0x181754a68: mov rax, rdi
    rax = v5546;

    // 0x181754a6f: add rdx, rax
    rdx = v5538;

    // 0x181754a72: add rcx, rax
    rcx = v5554;

    // 0x181754a75: sub rdi, rax
    rdi = v5546;

    // 0x181754a78: neg rcx
    rcx = t78;

    // 0x181754a7b: imul rcx, r10
    rcx = v5592;

    // 0x181754a7f: add rdx, rcx
    rdx = t79;

    // 0x181754a82: sub rdi, rcx
    rdi = t80;

    // 0x181754a85: imul rdi, qword ptr [rbp - 0x10]
    rdi = t81;

    // 0x181754a8a: add rdi, rdx
    rdi = t82;

    // 0x181754a8d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x181754aa2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4307;

    // 0x181754aa6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4913;

    // 0x181754aad: sub rdx, r10
    rdx = v5655;

    // 0x181754ab0: mov rax, r11
    rax = v5351;

    // 0x181754acb: sub r8, r10
    r8 = v5682;

    // 0x181754ace: sub r8, rax
    r8 = v5701;

    // 0x181754ad1: imul r8, r13
    r8 = v5709;

    // 0x181754ad5: add r8, rax
    r8 = v5717;

    // 0x181754ad8: mov r12, qword ptr [rbp - 0x78]
    r12 = v4320;

    // 0x181754adc: sub r12, r9
    r12 = t83;

    // 0x181754ae6: mov rcx, r9
    rcx = v5480;

    // 0x181754ae9: mov rax, rdx
    rax = v5659;

    // 0x181754aec: sub rax, r8
    rax = t84;

    // 0x181754aef: mov rdx, rax
    rdx = v5760;

    // 0x181754af2: mov r9, rax
    r9 = v5760;

    // 0x181754af5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3850;

    // 0x181754b10: sub rcx, r10
    rcx = v5795;

    // 0x181754b13: sub rcx, rdx
    rcx = v5803;

    // 0x181754b23: imul rdi, qword ptr [rbp - 0x28]
    rdi = v5821;

    // 0x181754b28: add rdi, rdx
    rdi = v5829;

    // 0x181754b2b: lea rcx, [r8 + r10]
    rcx = v5721;

    // 0x181754b32: sub r9, rdi
    r9 = t85;

    // 0x181754b38: mov rdx, r9
    rdx = v5851;

    // 0x181754b40: add rcx, rdx
    rcx = v5843;

    // 0x181754b43: add rdi, rdx
    rdi = v5859;

    // 0x181754b46: sub r9, rdx
    r9 = v5851;

    // 0x181754b4c: imul rdi, qword ptr [rbp - 0x50]
    rdi = v5897;

    // 0x181754b54: mov rdx, r9
    rdx = v5889;

    // 0x181754b57: sub rdx, rdi
    rdx = t86;

    // 0x181754b5a: imul rdx, qword ptr [rbp - 0x10]
    rdx = t87;

    // 0x181754b5f: add rdx, rcx
    rdx = v5927;

    // 0x181754b69: mov rcx, r12
    rcx = v5731;

    // 0x181754b6c: sub rcx, rsi
    rcx = t88;

    // 0x181754b79: add rdx, rcx
    rdx = t89;

    // 0x181754ba1: or rsi, rbx
    rsi = v5772;

    // 0x181754ba4: mov rdi, rbx
    rdi = v5772;

    // 0x181754ba7: mov rbx, rsi
    rbx = v6018;

    // 0x181754bae: sub rax, rbx
    rax = v5981;

    // 0x181754bcc: mov rcx, r11
    rcx = v5351;

    // 0x181754be1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4374;

    // 0x181754be8: mov r12, qword ptr [rbp - 0x30]
    r12 = v4348;

    // 0x181754bec: sub r12, rdx
    r12 = t90;

    // 0x181754bf3: lea r8, [rdx + rcx]
    r8 = v6076;

    // 0x181754bf7: mov rdx, rcx
    rdx = v6088;

    // 0x181754c01: mov r11, qword ptr [rbp - 0x98]
    r11 = v4279;

    // 0x181754c08: sub r11, r8
    r11 = t91;

    // 0x181754c15: add rcx, rax
    rcx = v6117;

    // 0x181754c18: imul rcx, r13
    rcx = v6119;

    // 0x181754c20: imul r13, r11
    r13 = v6109;

    // 0x181754c24: add rdx, r13
    rdx = v6142;

    // 0x181754c27: sub r12, rdx
    r12 = t92;

    // 0x181754c2a: mov r14, r12
    r14 = v6154;

    // 0x181754c31: mov r15, rdi
    r15 = v6025;

    // 0x181754c34: sub r11, r13
    r11 = t93;

    // 0x181754c37: sub r11, r14
    r11 = v6170;

    // 0x181754c3a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4187;

    // 0x181754c3e: imul r11, rcx
    r11 = v6178;

    // 0x181754c49: sub r12, r14
    r12 = v6154;

    // 0x181754c4c: sub r12, r11
    r12 = t94;

    // 0x181754c56: mov r8, qword ptr [rbp - 0x20]
    r8 = v4501;

    // 0x181754c5e: sub r10, r13
    r10 = t95;

    // 0x181754c61: sub r10, r11
    r10 = t96;

    // 0x181754c64: sub r10, r14
    r10 = v6252;

    // 0x181754c67: sub r10, r12
    r10 = v6260;

    // 0x181754c74: add rdi, r10
    rdi = t97;

    // 0x181754c77: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5049;

    // 0x181754c7e: sub r10, qword ptr [rbp - 0xb0]
    r10 = t98;

    // 0x181754c8f: add rdx, r10
    rdx = t99;

    // 0x181754caf: sub rax, rdx
    rax = v6317;

    // 0x181754cbf: imul r15, rcx
    r15 = v6360;

    // 0x181754cd7: sub rax, r10
    rax = v6372;

    // 0x181754ce7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4878;

    // 0x181754ceb: imul r8, rcx
    r8 = v6404;

    // 0x181754cff: imul rdi, rcx
    rdi = v6278;

    // 0x181754d03: mov rax, qword ptr [rbp - 0x30]
    rax = v6211;

    // 0x181754d07: sub rax, r12
    rax = v6440;

    // 0x181754d0a: sub rax, rdi
    rax = t100;

    // 0x181754d0d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5031;

    // 0x181754d11: imul rax, rdx
    rax = t101;

    // 0x181754d19: mov rcx, qword ptr [rbp - 8]
    rcx = v6298;

    // 0x181754d1d: imul rcx, rdx
    rcx = t102;

    // 0x181754d25: imul r11, rdx
    r11 = t103;

    // 0x181754d29: or rdx, qword ptr [rbp - 0x50]
    rdx = t104;

    // 0x181754d2d: or rdx, qword ptr [rbp - 0x20]
    rdx = v6496;

    // 0x181754d31: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5962;

    // 0x181754d35: sub rcx, rbx
    rcx = v6510;

    // 0x181754d38: add rbx, qword ptr [rbp - 0x60]
    rbx = v5682;

    // 0x181754d3c: mov rax, qword ptr [rbp - 0x40]
    rax = v6043;

    // 0x181754d40: imul rax, qword ptr [rbp - 0x28]
    rax = v6528;

    // 0x181754d45: sub rcx, rax
    rcx = t105;

    // 0x181754d4b: imul rcx, rdx
    rcx = t106;

    // 0x181754d4f: add rbx, rcx
    rbx = t107;

    // 0x181754d52: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x181754d5d: add r13, qword ptr [rbp - 0x90]
    r13 = t108;

    // 0x181754d64: add r13, qword ptr [rbp - 0x88]
    r13 = v6575;

    // 0x181754d6b: add r13, r14
    r13 = v6583;

    // 0x181754d6e: add r13, qword ptr [rbp - 0x98]
    r13 = t109;

    // 0x181754d75: add r13, r12
    r13 = v6599;

    // 0x181754d78: add r13, rdi
    r13 = t110;

    // 0x181754d7b: add r13, qword ptr [rbp - 0x30]
    r13 = t111;

    // 0x181754d86: mov r12, rcx
    r12 = v6562;

    // 0x181754d89: mov rdi, qword ptr [rbp - 0xa0]
    rdi = t112;

    // 0x181754d90: mov rax, qword ptr [rbp - 0x70]
    rax = v5363;

    // 0x181754d94: sub rdi, rax
    rdi = t113;

    // 0x181754da1: add rcx, rdi
    rcx = t114;

    // 0x181754da4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5458;

    // 0x181754daf: sub rdi, rsi
    rdi = v6668;

    // 0x181754db2: mov rax, rdi
    rax = v6680;

    // 0x181754dc2: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6692;

    // 0x181754dc7: sub rcx, rsi
    rcx = v6658;

    // 0x181754dca: sub rcx, rdi
    rcx = t115;

    // 0x181754dcd: imul rcx, rdx
    rcx = t116;

    // 0x181754dd1: add rsi, qword ptr [rbp - 0x80]
    rsi = v5393;

    // 0x181754dd8: add rsi, rcx
    rsi = t117;

    // 0x181754de3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3401;

    // 0x181754dfe: add rax, qword ptr [rbp - 8]
    rax = t118;

    // 0x181754e0a: add r9, qword ptr [rbp - 0xd8]
    r9 = v2792;

    // 0x181754e15: add r9, qword ptr [rbp - 0x48]
    r9 = v6806;

    // 0x181754e1c: add r9, r10
    r9 = v6822;

    // 0x181754e22: add r9, r11
    r9 = t119;

    // 0x181754e2f: add rax, r9
    rax = t120;

    // 0x181754e32: add rax, qword ptr [rbp - 0x38]
    rax = t121;

    // 0x181754e3d: pop rbp
    rbp = v2057;

    // 0x1803e3d56: mov rsp, r12
    rsp = v6642;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5307;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5624;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5931;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6554;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6623;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6740;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6914;

    // 0x18014a178: mov rax, rcx
    rax = v6912;

    // 0x18014a185: mov rsi, rcx
    rsi = v6912;

    // 0x18014a188: imul rsi, r11
    rsi = t122;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7020;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t123;

    // 0x18014a193: mov rcx, rsi
    rcx = v7020;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t124;

    // 0x18014a19a: shr rdx, cl
    rdx = t125;

    // 0x18014a19d: xor rdx, rsi
    rdx = t126;

    // 0x18014a1a0: imul rdx, r11
    rdx = t127;

    // 0x18014a1a4: xor rdx, rax
    rdx = t128;

    // 0x18014a1b1: imul rax, rdx
    rax = t129;

    // 0x18014a1bf: xor rcx, rax
    rcx = t130;

    // 0x18014a1d1: imul rdx, rax
    rdx = t131;

    // 0x18014a1df: xor rsi, rdx
    rsi = t132;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7075;

    // 0x18014a1ea: mov rax, r11
    rax = v7105;

    // 0x18014a1ed: mul r10
    rax = t133;
    rdx = t134;

    // 0x18014a1f0: div r8
    rax = t135;
    rdx = t136;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee7f = t144;
    *(uint8_t*)0x7fff001fee7e = t145;
    *(uint8_t*)0x7fff001fee7d = t146;
    *(uint8_t*)0x7fff001fee7c = t147;
    *(uint8_t*)0x7fff001fee7b = t148;
    *(uint8_t*)0x7fff001fee7a = t149;
    *(uint8_t*)0x7fff001fee79 = t150;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001feebf = t158;
    *(uint8_t*)0x7fff001feebe = t159;
    *(uint8_t*)0x7fff001feebd = t160;
    *(uint8_t*)0x7fff001feebc = t161;
    *(uint8_t*)0x7fff001feebb = t162;
    *(uint8_t*)0x7fff001feeba = t163;
    *(uint8_t*)0x7fff001feeb9 = t164;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t165;
    *(uint8_t*)0x7fff001feec6 = t166;
    *(uint8_t*)0x7fff001feec5 = t167;
    *(uint8_t*)0x7fff001feec4 = t168;
    *(uint8_t*)0x7fff001feec3 = t169;
    *(uint8_t*)0x7fff001feec2 = t170;
    *(uint8_t*)0x7fff001feec1 = t171;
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
    *(uint8_t*)0x7fff001feee7 = t172;
    *(uint8_t*)0x7fff001feee6 = t173;
    *(uint8_t*)0x7fff001feee5 = t174;
    *(uint8_t*)0x7fff001feee4 = t175;
    *(uint8_t*)0x7fff001feee3 = t176;
    *(uint8_t*)0x7fff001feee2 = t177;
    *(uint8_t*)0x7fff001feee1 = t178;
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
    *(uint8_t*)0x7fff001feeff = t179;
    *(uint8_t*)0x7fff001feefe = t180;
    *(uint8_t*)0x7fff001feefd = t181;
    *(uint8_t*)0x7fff001feefc = t182;
    *(uint8_t*)0x7fff001feefb = t183;
    *(uint8_t*)0x7fff001feefa = t184;
    *(uint8_t*)0x7fff001feef9 = t185;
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
    *(uint8_t*)0x7fff001fef0f = t186;
    *(uint8_t*)0x7fff001fef0e = t187;
    *(uint8_t*)0x7fff001fef0d = t188;
    *(uint8_t*)0x7fff001fef0c = t189;
    *(uint8_t*)0x7fff001fef0b = t190;
    *(uint8_t*)0x7fff001fef0a = t191;
    *(uint8_t*)0x7fff001fef09 = t192;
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
    *(uint8_t*)0x7fff001fef37 = t193;
    *(uint8_t*)0x7fff001fef36 = t194;
    *(uint8_t*)0x7fff001fef35 = t195;
    *(uint8_t*)0x7fff001fef34 = t196;
    *(uint8_t*)0x7fff001fef33 = t197;
    *(uint8_t*)0x7fff001fef32 = t198;
    *(uint8_t*)0x7fff001fef31 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef7f = t207;
    *(uint8_t*)0x7fff001fef7e = t208;
    *(uint8_t*)0x7fff001fef7d = t209;
    *(uint8_t*)0x7fff001fef7c = t210;
    *(uint8_t*)0x7fff001fef7b = t211;
    *(uint8_t*)0x7fff001fef7a = t212;
    *(uint8_t*)0x7fff001fef79 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t214;
    *(uint8_t*)0x7fff001fefbe = t215;
    *(uint8_t*)0x7fff001fefbd = t216;
    *(uint8_t*)0x7fff001fefbc = t217;
    *(uint8_t*)0x7fff001fefbb = t218;
    *(uint8_t*)0x7fff001fefba = t219;
    *(uint8_t*)0x7fff001fefb9 = t220;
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

    // 0x1803f9b5b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fd9335: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fd9346: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18175416e: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18175419d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x890778e4227e184f;

    // 0x1817541b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x890778e4227e1850;

    // 0x1817541d2: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1817541f4: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x4ff5a65191e00712;

    // 0x18175422c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3002ee8e46c816de;

    // 0x18175425d: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2959;

    // 0x181754281: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1817542cc: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3146;

    // 0x1817543a3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x26;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0xb9;
    *(uint8_t*)0x7fff001fed84 = 0x3a;
    *(uint8_t*)0x7fff001fed83 = 0x2b;
    *(uint8_t*)0x7fff001fed82 = 0x2f;
    *(uint8_t*)0x7fff001fed81 = 0xcd;
    *(uint64_t*)0x7fff001fed80 = v3401;

    // 0x1817543f8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbbbf74c7ddff3a42;

    // 0x181754408: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3517;

    // 0x1817544ba: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3728;

    // 0x181754511: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3e6e226bf306479;

    // 0x181754528: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3850;

    // 0x18175461c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3098;

    // 0x18175463c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4187;

    // 0x181754644: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4200;

    // 0x18175467a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0xb4;
    *(uint8_t*)0x7fff001fed8d = 0x30;
    *(uint8_t*)0x7fff001fed8c = 0x1f;
    *(uint8_t*)0x7fff001fed8b = 0xc3;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0x1d;
    *(uint64_t*)0x7fff001fed88 = v4266;

    // 0x181754685: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t221;
    *(uint8_t*)0x7fff001fed9e = t222;
    *(uint8_t*)0x7fff001fed9d = t223;
    *(uint8_t*)0x7fff001fed9c = t224;
    *(uint8_t*)0x7fff001fed9b = t225;
    *(uint8_t*)0x7fff001fed9a = t226;
    *(uint8_t*)0x7fff001fed99 = t227;
    *(uint64_t*)0x7fff001fed98 = v4279;

    // 0x181754694: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t228;
    *(uint8_t*)0x7fff001fedc6 = t229;
    *(uint8_t*)0x7fff001fedc5 = t230;
    *(uint8_t*)0x7fff001fedc4 = t231;
    *(uint8_t*)0x7fff001fedc3 = t232;
    *(uint8_t*)0x7fff001fedc2 = t233;
    *(uint8_t*)0x7fff001fedc1 = t234;
    *(uint64_t*)0x7fff001fedc0 = v4294;

    // 0x18175469f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t235;
    *(uint8_t*)0x7fff001fedd6 = t236;
    *(uint8_t*)0x7fff001fedd5 = t237;
    *(uint8_t*)0x7fff001fedd4 = t238;
    *(uint8_t*)0x7fff001fedd3 = t239;
    *(uint8_t*)0x7fff001fedd2 = t240;
    *(uint8_t*)0x7fff001fedd1 = t241;
    *(uint64_t*)0x7fff001fedd0 = v4307;

    // 0x1817546aa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t242;
    *(uint8_t*)0x7fff001fedbe = t243;
    *(uint8_t*)0x7fff001fedbd = t244;
    *(uint8_t*)0x7fff001fedbc = t245;
    *(uint8_t*)0x7fff001fedbb = t246;
    *(uint8_t*)0x7fff001fedba = t247;
    *(uint8_t*)0x7fff001fedb9 = t248;
    *(uint64_t*)0x7fff001fedb8 = v4320;

    // 0x1817546bc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4335;

    // 0x1817546ca: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t249;
    *(uint8_t*)0x7fff001fee06 = t250;
    *(uint8_t*)0x7fff001fee05 = t251;
    *(uint8_t*)0x7fff001fee04 = t252;
    *(uint8_t*)0x7fff001fee03 = t253;
    *(uint8_t*)0x7fff001fee02 = t254;
    *(uint8_t*)0x7fff001fee01 = t255;
    *(uint64_t*)0x7fff001fee00 = v4348;

    // 0x1817546d5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t256;
    *(uint8_t*)0x7fff001fed96 = t257;
    *(uint8_t*)0x7fff001fed95 = t258;
    *(uint8_t*)0x7fff001fed94 = t259;
    *(uint8_t*)0x7fff001fed93 = t260;
    *(uint8_t*)0x7fff001fed92 = t261;
    *(uint8_t*)0x7fff001fed91 = t262;
    *(uint64_t*)0x7fff001fed90 = v4361;

    // 0x1817546e3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4374;

    // 0x1817546f8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t263;
    *(uint8_t*)0x7fff001fed76 = t264;
    *(uint8_t*)0x7fff001fed75 = t265;
    *(uint8_t*)0x7fff001fed74 = t266;
    *(uint8_t*)0x7fff001fed73 = t267;
    *(uint8_t*)0x7fff001fed72 = t268;
    *(uint8_t*)0x7fff001fed71 = t269;
    *(uint64_t*)0x7fff001fed70 = v4389;

    // 0x181754709: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x18033105f = 0x0;
    *(uint8_t*)0x18033105e = 0x0;
    *(uint8_t*)0x18033105d = 0x0;
    *(uint8_t*)0x18033105c = 0x0;
    *(uint8_t*)0x18033105b = 0x0;
    *(uint8_t*)0x18033105a = 0x0;
    *(uint8_t*)0x180331059 = 0x0;
    *(uint64_t*)0x180331058 = v2838;

    // 0x181754726: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe30ee9f13f0ff0af;

    // 0x181754758: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4501;

    // 0x181754769: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4185;

    // 0x18175488e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4878;

    // 0x1817548ac: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4913;

    // 0x181754902: and edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t270;

    // 0x18175490f: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t271;
    *(uint8_t*)0x7fff001fed66 = t272;
    *(uint8_t*)0x7fff001fed65 = t273;
    *(uint8_t*)0x7fff001fed64 = t274;
    *(uint8_t*)0x7fff001fed63 = t275;
    *(uint8_t*)0x7fff001fed62 = t276;
    *(uint8_t*)0x7fff001fed61 = t277;
    *(uint64_t*)0x7fff001fed60 = v5049;

    // 0x18175494c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
    *(uint64_t*)0x7fff001fee20 = v5031;

    // 0x181754956: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v5150;

    // 0x1817549b6: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t292;
    *(uint8_t*)0x7fff001fee46 = t293;
    *(uint8_t*)0x7fff001fee45 = t294;
    *(uint8_t*)0x7fff001fee44 = t295;
    *(uint8_t*)0x7fff001fee43 = t296;
    *(uint8_t*)0x7fff001fee42 = t297;
    *(uint8_t*)0x7fff001fee41 = t298;
    *(uint64_t*)0x7fff001fee40 = v5158;

    // 0x1817549b9: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t299;
    *(uint8_t*)0x7fff001fee7e = t300;
    *(uint8_t*)0x7fff001fee7d = t301;
    *(uint8_t*)0x7fff001fee7c = t302;
    *(uint8_t*)0x7fff001fee7b = t303;
    *(uint8_t*)0x7fff001fee7a = t304;
    *(uint8_t*)0x7fff001fee79 = t305;
    *(uint64_t*)0x7fff001fee78 = v5307;

    // 0x1817549e7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x5b;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0xbc;
    *(uint8_t*)0x7fff001fedc4 = 0x98;
    *(uint8_t*)0x7fff001fedc3 = 0x60;
    *(uint8_t*)0x7fff001fedc2 = 0x41;
    *(uint8_t*)0x7fff001fedc1 = 0x93;
    *(uint64_t*)0x7fff001fedc0 = v5363;

    // 0x181754a02: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x2b;
    *(uint8_t*)0x7fff001fedb6 = 0xf0;
    *(uint8_t*)0x7fff001fedb5 = 0xc2;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x9b;
    *(uint8_t*)0x7fff001fedb2 = 0xc;
    *(uint8_t*)0x7fff001fedb1 = 0xf;
    *(uint64_t*)0x7fff001fedb0 = v5393;

    // 0x181754a2e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x90;
    *(uint8_t*)0x7fff001fedce = 0x68;
    *(uint8_t*)0x7fff001fedcd = 0xad;
    *(uint8_t*)0x7fff001fedcc = 0x4a;
    *(uint8_t*)0x7fff001fedcb = 0x48;
    *(uint8_t*)0x7fff001fedca = 0x61;
    *(uint8_t*)0x7fff001fedc9 = 0xd1;
    *(uint64_t*)0x7fff001fedc8 = v5458;

    // 0x181754a91: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v5624;

    // 0x181754ac7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xcc;
    *(uint8_t*)0x7fff001fedd6 = 0x30;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x5;
    *(uint8_t*)0x7fff001fedd3 = 0x5d;
    *(uint8_t*)0x7fff001fedd2 = 0xb;
    *(uint8_t*)0x7fff001fedd1 = 0xd1;
    *(uint64_t*)0x7fff001fedd0 = v5682;

    // 0x181754adf: sub qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t313;
    *(uint8_t*)0x7fff001fed96 = t314;
    *(uint8_t*)0x7fff001fed95 = t315;
    *(uint8_t*)0x7fff001fed94 = t316;
    *(uint8_t*)0x7fff001fed93 = t317;
    *(uint8_t*)0x7fff001fed92 = t318;
    *(uint8_t*)0x7fff001fed91 = t319;
    *(uint64_t*)0x7fff001fed90 = t112;

    // 0x181754b62: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t320;
    *(uint8_t*)0x7fff001feec6 = t321;
    *(uint8_t*)0x7fff001feec5 = t322;
    *(uint8_t*)0x7fff001feec4 = t323;
    *(uint8_t*)0x7fff001feec3 = t324;
    *(uint8_t*)0x7fff001feec2 = t325;
    *(uint8_t*)0x7fff001feec1 = t326;
    *(uint64_t*)0x7fff001feec0 = v5931;

    // 0x181754b7c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t327;
    *(uint8_t*)0x7fff001fedbe = t328;
    *(uint8_t*)0x7fff001fedbd = t329;
    *(uint8_t*)0x7fff001fedbc = t330;
    *(uint8_t*)0x7fff001fedbb = t331;
    *(uint8_t*)0x7fff001fedba = t332;
    *(uint8_t*)0x7fff001fedb9 = t333;
    *(uint64_t*)0x7fff001fedb8 = v5962;

    // 0x181754bbe: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xf5;
    *(uint8_t*)0x7fff001fedf6 = 0x6f;
    *(uint8_t*)0x7fff001fedf5 = 0x62;
    *(uint8_t*)0x7fff001fedf4 = 0x20;
    *(uint8_t*)0x7fff001fedf3 = 0x35;
    *(uint8_t*)0x7fff001fedf2 = 0xc6;
    *(uint8_t*)0x7fff001fedf1 = 0x75;
    *(uint64_t*)0x7fff001fedf0 = v6043;

    // 0x181754bfa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6088;

    // 0x181754c1c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x9f;
    *(uint8_t*)0x7fff001fee1e = 0xe0;
    *(uint8_t*)0x7fff001fee1d = 0xb3;
    *(uint8_t*)0x7fff001fee1c = 0xa1;
    *(uint8_t*)0x7fff001fee1b = 0x9a;
    *(uint8_t*)0x7fff001fee1a = 0xd0;
    *(uint8_t*)0x7fff001fee19 = 0xd2;
    *(uint64_t*)0x7fff001fee18 = v6127;

    // 0x181754c42: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t334;
    *(uint8_t*)0x7fff001fed9e = t335;
    *(uint8_t*)0x7fff001fed9d = t336;
    *(uint8_t*)0x7fff001fed9c = t337;
    *(uint8_t*)0x7fff001fed9b = t338;
    *(uint8_t*)0x7fff001fed9a = t339;
    *(uint8_t*)0x7fff001fed99 = t340;
    *(uint64_t*)0x7fff001fed98 = v6188;

    // 0x181754c4f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t341;
    *(uint8_t*)0x7fff001fee06 = t342;
    *(uint8_t*)0x7fff001fee05 = t343;
    *(uint8_t*)0x7fff001fee04 = t344;
    *(uint8_t*)0x7fff001fee03 = t345;
    *(uint8_t*)0x7fff001fee02 = t346;
    *(uint8_t*)0x7fff001fee01 = t347;
    *(uint64_t*)0x7fff001fee00 = v6211;

    // 0x181754c92: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t348;
    *(uint8_t*)0x7fff001fee2e = t349;
    *(uint8_t*)0x7fff001fee2d = t350;
    *(uint8_t*)0x7fff001fee2c = t351;
    *(uint8_t*)0x7fff001fee2b = t352;
    *(uint8_t*)0x7fff001fee2a = t353;
    *(uint8_t*)0x7fff001fee29 = t354;
    *(uint64_t*)0x7fff001fee28 = v6298;

    // 0x181754cab: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6335;

    // 0x181754d15: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t355;
    *(uint8_t*)0x7fff001fee06 = t356;
    *(uint8_t*)0x7fff001fee05 = t357;
    *(uint8_t*)0x7fff001fee04 = t358;
    *(uint8_t*)0x7fff001fee03 = t359;
    *(uint8_t*)0x7fff001fee02 = t360;
    *(uint8_t*)0x7fff001fee01 = t361;
    *(uint64_t*)0x7fff001fee00 = v6460;

    // 0x181754d21: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t362;
    *(uint8_t*)0x7fff001fee2e = t363;
    *(uint8_t*)0x7fff001fee2d = t364;
    *(uint8_t*)0x7fff001fee2c = t365;
    *(uint8_t*)0x7fff001fee2b = t366;
    *(uint8_t*)0x7fff001fee2a = t367;
    *(uint8_t*)0x7fff001fee29 = t368;
    *(uint64_t*)0x7fff001fee28 = v6477;

    // 0x181754d56: mov qword ptr [rcx + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t369;
    *(uint8_t*)0x7fff001feee6 = t370;
    *(uint8_t*)0x7fff001feee5 = t371;
    *(uint8_t*)0x7fff001feee4 = t372;
    *(uint8_t*)0x7fff001feee3 = t373;
    *(uint8_t*)0x7fff001feee2 = t374;
    *(uint8_t*)0x7fff001feee1 = t375;
    *(uint64_t*)0x7fff001feee0 = v6554;

    // 0x181754d7f: mov qword ptr [rcx + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t376;
    *(uint8_t*)0x7fff001fef0e = t377;
    *(uint8_t*)0x7fff001fef0d = t378;
    *(uint8_t*)0x7fff001fef0c = t379;
    *(uint8_t*)0x7fff001fef0b = t380;
    *(uint8_t*)0x7fff001fef0a = t381;
    *(uint8_t*)0x7fff001fef09 = t382;
    *(uint64_t*)0x7fff001fef08 = v6623;

    // 0x181754ddb: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
    *(uint64_t*)0x7fff001fef30 = v6740;

    // 0x181754e02: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t390;
    *(uint8_t*)0x7fff001fefde = t391;
    *(uint8_t*)0x7fff001fefdd = t392;
    *(uint8_t*)0x7fff001fefdc = t393;
    *(uint8_t*)0x7fff001fefdb = t394;
    *(uint8_t*)0x7fff001fefda = t395;
    *(uint8_t*)0x7fff001fefd9 = t396;
    *(uint64_t*)0x7fff001fefd8 = v6779;

    // 0x1803e3d59: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3d5e;

    // 0x1803e3d66: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3d6b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t397;
    *(uint8_t*)0x7fff001feff6 = t398;
    *(uint8_t*)0x7fff001feff5 = t399;
    *(uint8_t*)0x7fff001feff4 = t400;
    *(uint8_t*)0x7fff001feff3 = t401;
    *(uint8_t*)0x7fff001feff2 = t402;
    *(uint8_t*)0x7fff001feff1 = t403;
    *(uint64_t*)0x7fff001feff0 = v6940;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t404;
    *(uint8_t*)0x7fff001fefee = t405;
    *(uint8_t*)0x7fff001fefed = t406;
    *(uint8_t*)0x7fff001fefec = t407;
    *(uint8_t*)0x7fff001fefeb = t408;
    *(uint8_t*)0x7fff001fefea = t409;
    *(uint8_t*)0x7fff001fefe9 = t410;
    *(uint64_t*)0x7fff001fefe8 = v6898;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t411;
    *(uint8_t*)0x7fff001fefe6 = t412;
    *(uint8_t*)0x7fff001fefe5 = t413;
    *(uint8_t*)0x7fff001fefe4 = t414;
    *(uint8_t*)0x7fff001fefe3 = t415;
    *(uint8_t*)0x7fff001fefe2 = t416;
    *(uint8_t*)0x7fff001fefe1 = t417;
    *(uint64_t*)0x7fff001fefe0 = v6932;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6926;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t418;
```
