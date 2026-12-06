# Devirtualized pseudocode — chain bdll_180400aa5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180400aa5` |
| seed | `0x9088ef48d41e2454` |
| insns_emulated | `836` |
| expected_insns | `744` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 742 |
| raw mem_writes | 1044 |
| stmts after lifting | 1786 |
| constant-only writes before fold | 1031 |
| constant-only writes after fold  | 1031 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 498 |
| CSE duplicate RHS avoided | 7 |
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
    t1 = (v4243 ^ v4241)
    t2 = (v4245 * v4241)
    t3 = (v4256 >> 0x3c)
    t4 = (v4265 >> 0x20)
    t5 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
    t6 = (v4274 ^ v4252)
    t7 = (v4290 ^ v4288)
    t8 = (v4294 * v4288)
    t9 = (v4305 >> 0x3c)
   t10 = (v4314 >> 0x20)
   t11 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t12 = (v4281 * v4241)
   t13 = (v4323 ^ v4301)
   t14 = (v4334 * v4288)
   t15 = (v4341 ^ v4330)
   t16 = (v4354 ^ v4352)
   t17 = (v4356 * v4352)
   t18 = (v4367 >> 0x3c)
   t19 = (v4376 >> 0x20)
   t20 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
   t21 = (v4392 ^ v4345)
   t22 = (v4385 ^ v4363)
   t23 = (v4401 * v4352)
   t24 = (v4408 ^ v4330)
   t25 = (v4419 ^ v4412)
   t26 = (v4421 | v4394)
   t27 = concat(0x0, ((v4484 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v4484 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4497 ^ v4495)
   t30 = (v4499 * v4495)
   t31 = (v4510 >> 0x3c)
   t32 = (v4519 >> 0x20)
   t33 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t34 = (v4528 ^ v4506)
   t35 = (v4535 * v4495)
   t36 = (v4542 ^ v4330)
   t37 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
   t38 = (v4576 ^ v4574)
   t39 = (v4578 * v4574)
   t40 = (v4589 >> 0x3c)
   t41 = (v4598 >> 0x20)
   t42 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t43 = zext<?>(v4615)
   t44 = zext<?>(v4618)
   t45 = (v4607 ^ v4585)
   t46 = (v4637 * v4574)
   t47 = (v4644 ^ v4330)
   t48 = (v4666 - v4233)
   t49 = (v4668 - v4475)
   t50 = (v4292 ^ v4684)
   t51 = (v4688 * v4684)
   t52 = (v4699 >> 0x3c)
   t53 = (v4708 >> 0x20)
   t54 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t55 = (v4724 + v4676)
   t56 = (v4717 ^ v4695)
   t57 = (v4734 * v4684)
   t58 = (v4747 ^ v4745)
   t59 = (v4749 * v4745)
   t60 = (v4760 >> 0x3c)
   t61 = (v4769 >> 0x20)
   t62 = (v4771 >> (zext<64>(extract<7:0>(v4762)) & 0x3f))
   t63 = (v4778 ^ v4756)
   t64 = (v4785 * v4745)
   t65 = (v4741 ^ v4792)
   t66 = (v4803 ^ v4796)
   t67 = (v4814 ^ v4812)
   t68 = (v4816 * v4812)
   t69 = (v4827 >> 0x3c)
   t70 = (v4836 >> 0x20)
   t71 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t72 = (v4845 ^ v4823)
   t73 = (v4852 * v4812)
   t74 = (v4859 ^ v4792)
   t75 = (v4870 ^ v4863)
   t76 = (v4726 * v4619)
   t77 = (v4475 + v4879)
   t78 = (v4894 + v4233)
   t79 = (v4904 - v4896)
   t80 = (v4872 | v4805)
   t81 = concat(extract<63:8>(v4805), ((v4936 == 1) ? 0x1 : 0x0))
   t82 = (v4942 ^ v4940)
   t83 = (v4944 * v4940)
   t84 = (v4955 >> 0x3c)
   t85 = (v4964 >> 0x20)
   t86 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t87 = concat(extract<63:8>(v4805), (((v4936 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v4973 ^ v4951)
   t89 = (v4987 * v4940)
   t90 = (v4994 ^ v4792)
   t91 = concat(0x0, ((v5013 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5037)
   t93 = zext<?>(v5040)
   t94 = (v5052 ^ v5050)
   t95 = (v5056 * v5050)
   t96 = (v5067 >> 0x3c)
   t97 = (v5076 >> 0x20)
   t98 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t99 = (v5085 ^ v5063)
  t100 = (v5092 * v5050)
  t101 = (v5099 ^ v4792)
  t102 = (v5110 - v4233)
  t103 = (v5112 - v4475)
  t104 = (v5120 - v4879)
  t105 = (v5128 - v4927)
  t106 = (v5144 + v5136)
  t107 = (v4896 + v3914)
  t108 = (v5154 + v4927)
  t109 = (v5170 + v5162)
  t110 = (v5146 * v5048)
  t111 = (v5172 + v5180)
  t112 = (v5054 - v5345)
  t113 = (v5357 | v5359)
  t114 = (v5480 | v5355)
  t115 = (v5487 | v5184)
  t116 = (v5503 * v5347)
  t117 = (v5510 + v5345)
  t118 = (v5558 - v5560)
  t119 = (v5562 + v5275)
  t120 = (v5586 - v5560)
  t121 = (v5590 - v5580)
  t122 = (v5606 + v5598)
  t123 = (v5560 + v5620)
  t124 = -(v5620)
  t125 = (v5636 * v5494)
  t126 = (v5644 + v5628)
  t127 = (v5757 * v5494)
  t128 = (v5765 + v5749)
  t129 = (v5677 - v5788)
  t130 = (v5806 - v5788)
  t131 = (v5810 - v5800)
  t132 = (v5826 + v5818)
  t133 = (v5788 + v5840)
  t134 = -(v5840)
  t135 = (v5856 * v5494)
  t136 = (v5864 + v5848)
  t137 = (v5887 * v5889)
  t138 = (v5889 - v5895)
  t139 = (v5895 + v5905)
  t140 = (v5891 - v5909)
  t141 = -(v5931)
  t142 = (v5939 * v5361)
  t143 = (v5955 + v4648)
  t144 = (v5963 * v5971)
  t145 = (v5103 + v5953)
  t146 = (v5977 - v5973)
  t147 = (v5993 + v5985)
  t148 = (v6013 * v5971)
  t149 = (v6003 - v6015)
  t150 = (v6027 + v6019)
  t151 = (v6019 - v6039)
  t152 = (v6043 + v6011)
  t153 = (v5995 * v6059)
  t154 = (v6051 * v6059)
  t155 = (v6059 | v6037)
  t156 = (v6076 - v5909)
  t157 = (v6086 + v5947)
  t158 = (v6094 - v5947)
  t159 = (v6110 * v6069)
  t160 = (v6118 + v6102)
  t161 = (v5550 - v6141)
  t162 = (v6143 + v5275)
  t163 = (v6165 - v6141)
  t164 = (v6169 - v6159)
  t165 = (v6185 + v6177)
  t166 = (v6141 + v6199)
  t167 = -(v6199)
  t168 = (v6215 * v5494)
  t169 = (v6223 + v6207)
  t170 = (v6246 | v5494)
  t171 = (v6255 * v6248)
  t172 = (v6261 + v6257)
  t173 = (v6286 + v5973)
  t174 = (v6288 + v6061)
  t175 = (v6400 + v6015)
  t176 = (v6408 + v6039)
  t177 = (v6416 + v6065)
  t178 = (v6432 + v6424)
  t179 = (v6434 + v5197)
  t180 = (v6598 * v6596)
  t181 = (v6604 >> 0x20)
  t182 = (v6613 >> 0x3c)
  t183 = (v6606 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
  t184 = (v6622 ^ v6600)
  t185 = (v6629 * v6596)
  t186 = (v6636 ^ v6594)
  t187 = (v6647 * v6640)
  t188 = (v6653 ^ v6649)
  t189 = (v6640 * v6670)
  t190 = (v6676 ^ v6672)
  t191 = (v6695 * v6592)
  t192 = extract<127:64>((zext<?>(v6695) * zext<?>(v6592)))
  t193 = extract<63:0>(bvudiv(concat(v6698, v6697), zext<?>(v6484)))
  t194 = extract<63:0>(bvurem(concat(v6698, v6697), zext<?>(v6484)))
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2247)
  t252 = extract<55:48>(v2247)
  t253 = extract<47:40>(v2247)
  t254 = extract<39:32>(v2247)
  t255 = extract<31:24>(v2247)
  t256 = extract<23:16>(v2247)
  t257 = extract<15:8>(v2247)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v3927)
  t280 = extract<55:48>(v3927)
  t281 = extract<47:40>(v3927)
  t282 = extract<39:32>(v3927)
  t283 = extract<31:24>(v3927)
  t284 = extract<23:16>(v3927)
  t285 = extract<15:8>(v3927)
  t286 = extract<63:56>(v3940)
  t287 = extract<55:48>(v3940)
  t288 = extract<47:40>(v3940)
  t289 = extract<39:32>(v3940)
  t290 = extract<31:24>(v3940)
  t291 = extract<23:16>(v3940)
  t292 = extract<15:8>(v3940)
  t293 = extract<63:56>(v3968)
  t294 = extract<55:48>(v3968)
  t295 = extract<47:40>(v3968)
  t296 = extract<39:32>(v3968)
  t297 = extract<31:24>(v3968)
  t298 = extract<23:16>(v3968)
  t299 = extract<15:8>(v3968)
  t300 = extract<63:56>(v3994)
  t301 = extract<55:48>(v3994)
  t302 = extract<47:40>(v3994)
  t303 = extract<39:32>(v3994)
  t304 = extract<31:24>(v3994)
  t305 = extract<23:16>(v3994)
  t306 = extract<15:8>(v3994)
  t307 = extract<63:56>(v4007)
  t308 = extract<55:48>(v4007)
  t309 = extract<47:40>(v4007)
  t310 = extract<39:32>(v4007)
  t311 = extract<31:24>(v4007)
  t312 = extract<23:16>(v4007)
  t313 = extract<15:8>(v4007)
  t314 = (v4546 - v4553)
  t315 = (((v4484 == 1) ? 0x1 : 0x0) & 0x1)
  t316 = zext<?>(v4614)
  t317 = (extract<31:0>(v4572) & v4615)
  t318 = extract<63:56>(v4619)
  t319 = extract<55:48>(v4619)
  t320 = extract<47:40>(v4619)
  t321 = extract<39:32>(v4619)
  t322 = extract<31:24>(v4618)
  t323 = extract<23:16>(v4618)
  t324 = extract<15:8>(v4618)
  t325 = extract<63:56>(v4648)
  t326 = extract<55:48>(v4648)
  t327 = extract<47:40>(v4648)
  t328 = extract<39:32>(v4648)
  t329 = extract<31:24>(v4648)
  t330 = extract<23:16>(v4648)
  t331 = extract<15:8>(v4648)
  t332 = (v4998 - v5005)
  t333 = (((v4936 == 1) ? 0x1 : 0x0) & 0x1)
  t334 = zext<?>(v5036)
  t335 = (extract<31:0>(v5034) & v5037)
  t336 = extract<63:56>(v5048)
  t337 = extract<55:48>(v5048)
  t338 = extract<47:40>(v5048)
  t339 = extract<39:32>(v5048)
  t340 = extract<31:24>(v5040)
  t341 = extract<23:16>(v5040)
  t342 = extract<15:8>(v5040)
  t343 = extract<63:56>(v5197)
  t344 = extract<55:48>(v5197)
  t345 = extract<47:40>(v5197)
  t346 = extract<39:32>(v5197)
  t347 = extract<31:24>(v5197)
  t348 = extract<23:16>(v5197)
  t349 = extract<15:8>(v5197)
  t350 = extract<63:56>(v5361)
  t351 = extract<55:48>(v5361)
  t352 = extract<47:40>(v5361)
  t353 = extract<39:32>(v5361)
  t354 = extract<31:24>(v5361)
  t355 = extract<23:16>(v5361)
  t356 = extract<15:8>(v5361)
  t357 = extract<63:56>(v5205)
  t358 = extract<55:48>(v5205)
  t359 = extract<47:40>(v5205)
  t360 = extract<39:32>(v5205)
  t361 = extract<31:24>(v5205)
  t362 = extract<23:16>(v5205)
  t363 = extract<15:8>(v5205)
  t364 = extract<63:56>(v5527)
  t365 = extract<55:48>(v5527)
  t366 = extract<47:40>(v5527)
  t367 = extract<39:32>(v5527)
  t368 = extract<31:24>(v5527)
  t369 = extract<23:16>(v5527)
  t370 = extract<15:8>(v5527)
  t371 = extract<63:56>(v5648)
  t372 = extract<55:48>(v5648)
  t373 = extract<47:40>(v5648)
  t374 = extract<39:32>(v5648)
  t375 = extract<31:24>(v5648)
  t376 = extract<23:16>(v5648)
  t377 = extract<15:8>(v5648)
  t378 = extract<63:56>(v5769)
  t379 = extract<55:48>(v5769)
  t380 = extract<47:40>(v5769)
  t381 = extract<39:32>(v5769)
  t382 = extract<31:24>(v5769)
  t383 = extract<23:16>(v5769)
  t384 = extract<15:8>(v5769)
  t385 = extract<63:56>(v5868)
  t386 = extract<55:48>(v5868)
  t387 = extract<47:40>(v5868)
  t388 = extract<39:32>(v5868)
  t389 = extract<31:24>(v5868)
  t390 = extract<23:16>(v5868)
  t391 = extract<15:8>(v5868)
  t392 = extract<63:56>(v6122)
  t393 = extract<55:48>(v6122)
  t394 = extract<47:40>(v6122)
  t395 = extract<39:32>(v6122)
  t396 = extract<31:24>(v6122)
  t397 = extract<23:16>(v6122)
  t398 = extract<15:8>(v6122)
  t399 = extract<63:56>(v6227)
  t400 = extract<55:48>(v6227)
  t401 = extract<47:40>(v6227)
  t402 = extract<39:32>(v6227)
  t403 = extract<31:24>(v6227)
  t404 = extract<23:16>(v6227)
  t405 = extract<15:8>(v6227)
  t406 = extract<63:56>(v6296)
  t407 = extract<55:48>(v6296)
  t408 = extract<47:40>(v6296)
  t409 = extract<39:32>(v6296)
  t410 = extract<31:24>(v6296)
  t411 = extract<23:16>(v6296)
  t412 = extract<15:8>(v6296)
  t413 = extract<63:56>(v6520)
  t414 = extract<55:48>(v6520)
  t415 = extract<47:40>(v6520)
  t416 = extract<39:32>(v6520)
  t417 = extract<31:24>(v6520)
  t418 = extract<23:16>(v6520)
  t419 = extract<15:8>(v6520)
  t420 = extract<63:56>(v6478)
  t421 = extract<55:48>(v6478)
  t422 = extract<47:40>(v6478)
  t423 = extract<39:32>(v6478)
  t424 = extract<31:24>(v6478)
  t425 = extract<23:16>(v6478)
  t426 = extract<15:8>(v6478)
  t427 = extract<63:56>(v6512)
  t428 = extract<55:48>(v6512)
  t429 = extract<47:40>(v6512)
  t430 = extract<39:32>(v6512)
  t431 = extract<31:24>(v6512)
  t432 = extract<23:16>(v6512)
  t433 = extract<15:8>(v6512)
  t434 = (v6506 & v6655)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18002157f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181174dca: mov rbp, rsp
    rbp = v2770;

    // 0x181174dd4: mov rbx, r12
    rbx = v2673;

    // 0x181174dd7: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x181174e17: mov r9, qword ptr [rbx + 0x50]
    r9 = v2234;

    // 0x181174e28: mov rsi, rdx
    rsi = v2794;

    // 0x181174e3b: imul r8, r12
    r8 = v2877;

    // 0x181174e51: mov rdi, rax
    rdi = v2906;

    // 0x181174e61: mov rax, rsi
    rax = v2865;

    // 0x181174e77: imul rcx, rdi
    rcx = v2939;

    // 0x181174e7b: mov r11, rdi
    r11 = v2908;

    // 0x181174e95: mov r10, rsi
    r10 = v2981;

    // 0x181174e98: mov rsi, qword ptr [rbx + 0x170]
    rsi = v2411;

    // 0x181174ebf: imul rdi, r10
    rdi = v3014;

    // 0x181174eda: mov rdi, rax
    rdi = v2919;

    // 0x181174eea: mov rax, r9
    rax = v2854;

    // 0x181174f04: imul r14, r12
    r14 = v3105;

    // 0x181174f15: mov r9, rdi
    r9 = v3063;

    // 0x181174f2b: imul rcx, r11
    rcx = v3146;

    // 0x181174f4f: imul rdi, r10
    rdi = v3185;

    // 0x181174f6a: mov r10, rsi
    r10 = v2985;

    // 0x181174f6d: xor r10, rdx
    r10 = v3232;

    // 0x181174f74: mov rcx, r10
    rcx = v3243;

    // 0x181174f7b: mov rdi, r10
    rdi = v3243;

    // 0x181174f8f: mov r14, rsi
    r14 = v2985;

    // 0x181174f92: xor r14, r11
    r14 = v3272;

    // 0x181174f99: mov rcx, r14
    rcx = v3283;

    // 0x181174fa0: mov r15, r14
    r15 = v3283;

    // 0x181174fd2: mov r11, rsi
    r11 = v2985;

    // 0x181174fd5: xor r11, r10
    r11 = v3351;

    // 0x181174fdc: mov rcx, r11
    rcx = v3362;

    // 0x181174fe3: mov r14, r11
    r14 = v3362;

    // 0x18117500e: mov r14, rsi
    r14 = v2985;

    // 0x181175011: xor r14, r10
    r14 = v3418;

    // 0x181175018: mov rcx, r14
    rcx = v3429;

    // 0x18117501f: mov r15, r14
    r15 = v3429;

    // 0x181175054: mov r14, rsi
    r14 = v2985;

    // 0x181175057: xor r14, r11
    r14 = v3501;

    // 0x18117505e: mov rcx, r14
    rcx = v3512;

    // 0x181175065: mov r15, r14
    r15 = v3512;

    // 0x18117509f: mov r14, rsi
    r14 = v2985;

    // 0x1811750a2: xor r14, rdi
    r14 = v3591;

    // 0x1811750a9: mov rcx, r14
    rcx = v3602;

    // 0x1811750b0: mov r10, r14
    r10 = v3602;

    // 0x1811750c4: mov r13, rsi
    r13 = v2985;

    // 0x1811750c7: xor r13, r15
    r13 = v3631;

    // 0x1811750ce: mov rcx, r13
    rcx = v3642;

    // 0x1811750d5: mov r11, r13
    r11 = v3642;

    // 0x181175105: sub rdi, rdx
    rdi = v3717;

    // 0x181175108: imul rdi, rax
    rdi = v3719;

    // 0x18117512f: mov r15, rsi
    r15 = v2985;

    // 0x181175132: xor r15, r10
    r15 = v3767;

    // 0x181175139: mov rcx, r15
    rcx = v3778;

    // 0x181175140: mov r13, r15
    r13 = v3778;

    // 0x18117517b: mov rax, rsi
    rax = v2985;

    // 0x18117517e: xor rax, r14
    rax = v3863;

    // 0x181175185: mov rcx, rax
    rcx = v3874;

    // 0x18117518c: mov r13, rax
    r13 = v3874;

    // 0x18117519d: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1811751a4: mov rcx, qword ptr [rbx + 8]
    rcx = v2059;

    // 0x1811751af: mov rcx, qword ptr [rbx + 0xa0]
    rcx = v2055;

    // 0x1811751bd: mov r15, qword ptr [rbx + 0xb8]
    r15 = v2054;

    // 0x1811751c4: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2398;

    // 0x1811751cf: mov rcx, qword ptr [rbx + 0xf0]
    rcx = v2247;

    // 0x1811751e8: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2058;

    // 0x1811751f6: mov rcx, qword ptr [rbx + 0x138]
    rcx = v2053;

    // 0x18117520e: mov rbx, rsi
    rbx = v2985;

    // 0x181175245: mov r14, rcx
    r14 = v4108;

    // 0x181175256: mov r8, rbx
    r8 = v4022;

    // 0x181175259: xor r8, rsi
    r8 = v4114;

    // 0x181175260: mov rcx, r8
    rcx = v4125;

    // 0x181175267: mov r10, r8
    r10 = v4125;

    // 0x18117528c: add rdi, rdx
    rdi = v3727;

    // 0x18117528f: mov rax, r10
    rax = v4183;

    // 0x1811752a6: add rbx, rdi
    rbx = v4201;

    // 0x1811752b3: mov rax, r15
    rax = v3953;

    // 0x1811752b6: xor rax, rsi
    rax = t1;

    // 0x1811752b9: imul rax, rsi
    rax = t2;

    // 0x1811752bd: mov rcx, rax
    rcx = v4252;

    // 0x1811752c0: shr rcx, 0x3c
    rcx = t3;

    // 0x1811752c4: mov rdx, rax
    rdx = v4252;

    // 0x1811752c7: shr rdx, 0x20
    rdx = t4;

    // 0x1811752cb: shr rdx, cl
    rdx = t5;

    // 0x1811752ce: xor rdx, rax
    rdx = t6;

    // 0x1811752db: mov r10, r15
    r10 = v3953;

    // 0x1811752de: mov r14, r15
    r14 = v3953;

    // 0x1811752e1: xor r10, rax
    r10 = t7;

    // 0x1811752e4: imul r10, rax
    r10 = t8;

    // 0x1811752e8: mov rcx, r10
    rcx = v4301;

    // 0x1811752eb: shr rcx, 0x3c
    rcx = t9;

    // 0x1811752ef: mov rdi, r10
    rdi = v4301;

    // 0x1811752f2: shr rdi, 0x20
    rdi = t10;

    // 0x1811752f6: shr rdi, cl
    rdi = t11;

    // 0x1811752f9: imul rdx, rsi
    rdx = t12;

    // 0x1811752fd: xor rdi, r10
    rdi = t13;

    // 0x181175300: imul rdi, rax
    rdi = t14;

    // 0x181175304: xor rdi, rdx
    rdi = t15;

    // 0x181175311: mov rsi, r15
    rsi = v3953;

    // 0x181175314: xor rsi, rax
    rsi = t16;

    // 0x181175317: imul rsi, rax
    rsi = t17;

    // 0x18117531b: mov rcx, rsi
    rcx = v4363;

    // 0x18117531e: shr rcx, 0x3c
    rcx = t18;

    // 0x181175322: mov r10, rsi
    r10 = v4363;

    // 0x181175325: shr r10, 0x20
    r10 = t19;

    // 0x181175329: shr r10, cl
    r10 = t20;

    // 0x181175336: xor rcx, rdi
    rcx = t21;

    // 0x181175339: xor r10, rsi
    r10 = t22;

    // 0x18117533c: imul r10, rax
    r10 = t23;

    // 0x181175340: xor r10, rdx
    r10 = t24;

    // 0x18117534d: xor rax, r10
    rax = t25;

    // 0x181175350: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2908;

    // 0x181175356: mov r15, r9
    r15 = v3126;

    // 0x181175378: imul r12, rsi
    r12 = v4454;

    // 0x18117537c: or rax, rcx
    rax = t26;

    // 0x18117537f: sete sil
    rsi = t27;

    // 0x181175383: and sil, dil
    rsi = t28;

    // 0x181175390: mov rdi, r14
    rdi = v4292;

    // 0x181175393: xor rdi, rax
    rdi = t29;

    // 0x181175396: imul rdi, rax
    rdi = t30;

    // 0x18117539a: mov rcx, rdi
    rcx = v4506;

    // 0x18117539d: shr rcx, 0x3c
    rcx = t31;

    // 0x1811753a1: mov r11, rdi
    r11 = v4506;

    // 0x1811753a4: shr r11, 0x20
    r11 = t32;

    // 0x1811753a8: shr r11, cl
    r11 = t33;

    // 0x1811753ab: xor r11, rdi
    r11 = t34;

    // 0x1811753ae: imul r11, rax
    r11 = t35;

    // 0x1811753b2: xor r11, rdx
    r11 = t36;

    // 0x1811753c4: sete cl
    rcx = t37;

    // 0x1811753c7: mov r8, rcx
    r8 = v4570;

    // 0x1811753d4: mov rdi, r14
    rdi = v4292;

    // 0x1811753d7: xor rdi, rax
    rdi = t38;

    // 0x1811753da: imul rdi, rax
    rdi = t39;

    // 0x1811753de: mov rcx, rdi
    rcx = v4585;

    // 0x1811753e1: shr rcx, 0x3c
    rcx = t40;

    // 0x1811753e5: mov r9, rdi
    r9 = v4585;

    // 0x1811753e8: shr r9, 0x20
    r9 = t41;

    // 0x1811753ec: shr r9, cl
    r9 = t42;

    // 0x1811753ef: movzx ecx, sil
    rcx = t43;

    // 0x1811753f3: and r8d, ecx
    r8 = t44;

    // 0x1811753fa: xor r9, rdi
    r9 = t45;

    // 0x1811753fd: imul r9, rax
    r9 = t46;

    // 0x181175401: xor r9, rdx
    r9 = t47;

    // 0x181175408: mov rax, r9
    rax = v4648;

    // 0x18117540b: sub rax, rbx
    rax = t48;

    // 0x18117540e: sub rax, r12
    rax = t49;

    // 0x18117541b: mov r9, r14
    r9 = v4292;

    // 0x18117541e: xor r14, rsi
    r14 = t50;

    // 0x181175421: imul r14, rsi
    r14 = t51;

    // 0x181175425: mov rcx, r14
    rcx = v4695;

    // 0x181175428: shr rcx, 0x3c
    rcx = t52;

    // 0x18117542c: mov rdx, r14
    rdx = v4695;

    // 0x18117542f: shr rdx, 0x20
    rdx = t53;

    // 0x181175433: shr rdx, cl
    rdx = t54;

    // 0x181175440: add r10, rax
    r10 = t55;

    // 0x181175443: xor rdx, r14
    rdx = t56;

    // 0x181175446: imul rdx, rsi
    rdx = t57;

    // 0x181175454: mov r14, r9
    r14 = v4686;

    // 0x181175457: xor r14, rsi
    r14 = t58;

    // 0x18117545a: imul r14, rsi
    r14 = t59;

    // 0x18117545e: mov rcx, r14
    rcx = v4756;

    // 0x181175461: shr rcx, 0x3c
    rcx = t60;

    // 0x181175465: mov rdi, r14
    rdi = v4756;

    // 0x181175468: shr rdi, 0x20
    rdi = t61;

    // 0x18117546c: shr rdi, cl
    rdi = t62;

    // 0x18117546f: xor rdi, r14
    rdi = t63;

    // 0x181175472: imul rdi, rsi
    rdi = t64;

    // 0x181175476: xor rdx, rdi
    rdx = t65;

    // 0x181175483: xor r14, rdx
    r14 = t66;

    // 0x181175490: mov rsi, r9
    rsi = v4686;

    // 0x181175493: xor rsi, rdx
    rsi = t67;

    // 0x181175496: imul rsi, rdx
    rsi = t68;

    // 0x18117549a: mov rcx, rsi
    rcx = v4823;

    // 0x18117549d: shr rcx, 0x3c
    rcx = t69;

    // 0x1811754a1: mov r13, rsi
    r13 = v4823;

    // 0x1811754a4: shr r13, 0x20
    r13 = t70;

    // 0x1811754a8: shr r13, cl
    r13 = t71;

    // 0x1811754ab: xor r13, rsi
    r13 = t72;

    // 0x1811754ae: imul r13, rdx
    r13 = t73;

    // 0x1811754b2: xor r13, rdi
    r13 = t74;

    // 0x1811754bf: xor rcx, r13
    rcx = t75;

    // 0x1811754c2: imul r10, r8
    r10 = t76;

    // 0x1811754c6: mov r8, qword ptr [rbp - 0x40]
    r8 = v2983;

    // 0x1811754d0: lea rdx, [r12 + r10]
    rdx = t77;

    // 0x1811754d4: add rdx, rbx
    rdx = t78;

    // 0x1811754e1: sub rsi, rdx
    rsi = t79;

    // 0x1811754ec: imul rsi, rax
    rsi = v4906;

    // 0x1811754f0: or rcx, r14
    rcx = t80;

    // 0x1811754f3: sete r14b
    r14 = t81;

    // 0x181175501: mov rax, r9
    rax = v4686;

    // 0x181175504: xor rax, r13
    rax = t82;

    // 0x181175507: imul rax, r13
    rax = t83;

    // 0x18117550b: mov rcx, rax
    rcx = v4951;

    // 0x18117550e: shr rcx, 0x3c
    rcx = t84;

    // 0x181175512: mov r15, rax
    r15 = v4951;

    // 0x181175515: shr r15, 0x20
    r15 = t85;

    // 0x181175519: shr r15, cl
    r15 = t86;

    // 0x18117551c: and r14b, r8b
    r14 = t87;

    // 0x18117551f: xor r15, rax
    r15 = t88;

    // 0x181175522: imul r15, r13
    r15 = t89;

    // 0x181175526: xor r15, rdi
    r15 = t90;

    // 0x181175540: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3213;

    // 0x181175550: sete cl
    rcx = t91;

    // 0x181175553: movzx eax, r14b
    rax = t92;

    // 0x181175557: and ecx, eax
    rcx = t93;

    // 0x181175559: mov r8, rcx
    r8 = v5041;

    // 0x181175566: mov r14, r9
    r14 = v4686;

    // 0x181175569: mov r15, r9
    r15 = v4686;

    // 0x18117556c: xor r14, rax
    r14 = t94;

    // 0x18117556f: imul r14, rax
    r14 = t95;

    // 0x181175573: mov rcx, r14
    rcx = v5063;

    // 0x181175576: shr rcx, 0x3c
    rcx = t96;

    // 0x18117557a: mov r13, r14
    r13 = v5063;

    // 0x18117557d: shr r13, 0x20
    r13 = t97;

    // 0x181175581: shr r13, cl
    r13 = t98;

    // 0x181175584: xor r13, r14
    r13 = t99;

    // 0x181175587: imul r13, rax
    r13 = t100;

    // 0x18117558b: xor r13, rdi
    r13 = t101;

    // 0x18117558e: mov rax, r13
    rax = v5103;

    // 0x181175591: sub rax, rbx
    rax = t102;

    // 0x181175594: sub rax, r12
    rax = t103;

    // 0x181175597: sub rax, r10
    rax = t104;

    // 0x18117559a: sub rax, rsi
    rax = t105;

    // 0x1811755a7: add rcx, rax
    rcx = t106;

    // 0x1811755aa: add rdx, qword ptr [rbp - 0x48]
    rdx = t107;

    // 0x1811755ae: add rdx, rsi
    rdx = t108;

    // 0x1811755bb: add rax, rdx
    rax = t109;

    // 0x1811755be: imul rcx, r8
    rcx = t110;

    // 0x1811755c2: mov rbx, r8
    rbx = v5048;

    // 0x1811755c9: add rax, rcx
    rax = t111;

    // 0x1811755cc: mov rdi, rax
    rdi = v5197;

    // 0x1811755d6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3754;

    // 0x1811755da: mov rax, rdx
    rax = v5218;

    // 0x1811755dd: mov rcx, qword ptr [rbp - 8]
    rcx = v2822;

    // 0x1811755e1: or rax, rcx
    rax = v5220;

    // 0x1811755e4: mov r9, qword ptr [rbp - 0x20]
    r9 = v4095;

    // 0x1811755eb: mov rsi, rdx
    rsi = v5233;

    // 0x1811755f1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3841;

    // 0x1811755f5: mov rax, rdx
    rax = v5249;

    // 0x181175609: mov rax, qword ptr [rbp - 0x18]
    rax = v3126;

    // 0x181175633: mov rax, rdx
    rax = v5336;

    // 0x181175636: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3981;

    // 0x18117563a: sub r15, rcx
    r15 = t112;

    // 0x18117563d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4619;

    // 0x181175641: mov rdx, rsi
    rdx = v5355;

    // 0x181175644: mov r9, qword ptr [rbp - 0x98]
    r9 = v4462;

    // 0x18117564b: or rdx, r9
    rdx = t113;

    // 0x18117566b: add r14, r10
    r14 = v5385;

    // 0x18117566e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3699;

    // 0x181175672: imul r14, rdx
    r14 = v5387;

    // 0x18117568a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4154;

    // 0x181175699: sub r10, r14
    r10 = v5412;

    // 0x1811756a9: imul r14, r9
    r14 = v5457;

    // 0x1811756b5: or r9, rsi
    r9 = t114;

    // 0x1811756b8: or r9, rbx
    r9 = t115;

    // 0x1811756be: or rax, r9
    rax = v5494;

    // 0x1811756c1: imul rax, r15
    rax = t116;

    // 0x1811756c5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2792;

    // 0x1811756cf: add rax, rcx
    rax = t117;

    // 0x1811756e0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3955;

    // 0x1811756e7: mov rax, rbx
    rax = v5550;

    // 0x1811756ea: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4007;

    // 0x1811756f1: sub rax, rcx
    rax = t118;

    // 0x1811756f4: add rax, r8
    rax = t119;

    // 0x1811756f7: mov r8, rdx
    r8 = v5395;

    // 0x1811756fa: imul rax, rdx
    rax = v5570;

    // 0x18117570c: sub rdx, rcx
    rdx = t120;

    // 0x18117570f: sub rdx, rax
    rdx = t121;

    // 0x18117571c: add r15, rdx
    r15 = t122;

    // 0x181175723: add r15, rax
    r15 = v5580;

    // 0x181175726: add rcx, r15
    rcx = t123;

    // 0x181175729: neg r15
    r15 = t124;

    // 0x18117572c: imul r15, r9
    r15 = t125;

    // 0x181175730: add r15, rcx
    r15 = t126;

    // 0x181175748: mov rdx, rax
    rdx = v5677;

    // 0x18117574b: mov r12, qword ptr [rbp - 0x28]
    r12 = v5019;

    // 0x18117574f: sub rdx, r12
    rdx = v5685;

    // 0x181175752: imul rdx, r8
    rdx = v5689;

    // 0x181175756: mov rcx, r8
    rcx = v5578;

    // 0x181175767: sub r15, r12
    r15 = v5705;

    // 0x18117576a: mov r8, r12
    r8 = v5687;

    // 0x181175781: add r12, rdx
    r12 = v5697;

    // 0x181175784: add r8, r12
    r8 = v5741;

    // 0x18117578a: imul r12, r9
    r12 = t127;

    // 0x18117578e: add r12, r8
    r12 = t128;

    // 0x181175798: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3940;

    // 0x18117579f: sub rax, rsi
    rax = t129;

    // 0x1811757a2: mov r8, rcx
    r8 = v5701;

    // 0x1811757a5: imul rax, rcx
    rax = v5790;

    // 0x1811757b7: sub rdx, rsi
    rdx = t130;

    // 0x1811757ba: sub rdx, rax
    rdx = t131;

    // 0x1811757c7: add r15, rdx
    r15 = t132;

    // 0x1811757ce: add r15, rax
    r15 = v5800;

    // 0x1811757d1: add rsi, r15
    rsi = t133;

    // 0x1811757d4: neg r15
    r15 = t134;

    // 0x1811757d7: imul r15, r9
    r15 = t135;

    // 0x1811757db: add r15, rsi
    r15 = t136;

    // 0x1811757ef: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3927;

    // 0x1811757f6: imul rcx, rdx
    rcx = t137;

    // 0x1811757fa: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3994;

    // 0x181175801: sub rdx, r12
    rdx = t138;

    // 0x181175804: imul rdx, r8
    rdx = v5897;

    // 0x181175808: add r12, rdx
    r12 = t139;

    // 0x18117580b: sub rcx, r12
    rcx = t140;

    // 0x181175812: mov rdi, r11
    rdi = v5430;

    // 0x181175815: add rdx, rcx
    rdx = v5905;

    // 0x181175818: neg rdx
    rdx = t141;

    // 0x18117581b: imul rdx, qword ptr [rbp - 0x30]
    rdx = t142;

    // 0x18117582a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3914;

    // 0x181175831: add r15, qword ptr [rbp - 0x78]
    r15 = t143;

    // 0x181175835: mov rax, qword ptr [rbp - 0x50]
    rax = v4619;

    // 0x181175839: imul r15, rax
    r15 = t144;

    // 0x18117583d: add r13, rsi
    r13 = t145;

    // 0x181175840: sub r13, r15
    r13 = t146;

    // 0x18117584d: add r11, r13
    r11 = t147;

    // 0x181175862: imul rsi, rax
    rsi = t148;

    // 0x181175866: sub r10, rsi
    r10 = t149;

    // 0x181175873: add r8, r10
    r8 = t150;

    // 0x181175876: mov rax, qword ptr [rbp - 0x10]
    rax = v4914;

    // 0x18117587a: imul r8, rax
    r8 = v6029;

    // 0x18117587e: sub r10, r8
    r10 = t151;

    // 0x181175881: add r10, r13
    r10 = t152;

    // 0x181175884: mov r13, qword ptr [rbp - 0x80]
    r13 = v5048;

    // 0x181175888: imul r11, r13
    r11 = t153;

    // 0x18117588c: imul r10, r13
    r10 = t154;

    // 0x181175890: or r13, rax
    r13 = t155;

    // 0x181175893: mov rax, qword ptr [rbp - 0x58]
    rax = v3981;

    // 0x181175897: sub rax, r12
    rax = t156;

    // 0x18117589a: add r12, rcx
    r12 = v5909;

    // 0x18117589d: sub rax, rcx
    rax = v6078;

    // 0x1811758a0: add r12, rdx
    r12 = t157;

    // 0x1811758a3: sub rax, rdx
    rax = t158;

    // 0x1811758a6: imul rax, r13
    rax = t159;

    // 0x1811758aa: add rax, r12
    rax = t160;

    // 0x1811758b4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3968;

    // 0x1811758bb: sub rbx, r12
    rbx = t161;

    // 0x1811758be: add rbx, qword ptr [rbp - 0x88]
    rbx = t162;

    // 0x1811758c5: imul rbx, qword ptr [rbp - 0x68]
    rbx = v6151;

    // 0x1811758d9: sub rax, r12
    rax = t163;

    // 0x1811758dc: sub rax, rbx
    rax = t164;

    // 0x1811758e9: add rdx, rax
    rdx = t165;

    // 0x1811758f0: add rdx, rbx
    rdx = v6159;

    // 0x1811758f3: add r12, rdx
    r12 = t166;

    // 0x1811758f6: neg rdx
    rdx = t167;

    // 0x1811758f9: imul rdx, r9
    rdx = t168;

    // 0x1811758fd: add rdx, r12
    rdx = t169;

    // 0x181175907: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5253;

    // 0x18117590b: or rcx, r9
    rcx = t170;

    // 0x181175918: imul rax, rcx
    rax = t171;

    // 0x181175926: add rcx, rax
    rcx = t172;

    // 0x181175942: add rax, r15
    rax = t173;

    // 0x181175945: add rax, r11
    rax = t174;

    // 0x18117599c: add rax, qword ptr [rbp - 0xe8]
    rax = v2854;

    // 0x1811759a7: add rax, qword ptr [rbp - 0x18]
    rax = v6384;

    // 0x1811759af: add rax, rsi
    rax = t175;

    // 0x1811759b2: add rax, r8
    rax = t176;

    // 0x1811759b5: add rax, r10
    rax = t177;

    // 0x1811759c2: add rcx, rax
    rcx = t178;

    // 0x1811759c5: add rcx, qword ptr [rbp - 0x90]
    rcx = t179;

    // 0x1811759cc: mov r12, r14
    r12 = v5514;

    // 0x1811759d6: pop rbp
    rbp = v2057;

    // 0x1803f7332: mov rsp, r12
    rsp = v6450;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5527;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5648;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5769;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5868;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6122;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6227;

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
    rax = v6271;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6494;

    // 0x18014a178: mov rax, rcx
    rax = v6492;

    // 0x18014a185: mov rsi, rcx
    rsi = v6492;

    // 0x18014a188: imul rsi, r11
    rsi = t180;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6600;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t181;

    // 0x18014a193: mov rcx, rsi
    rcx = v6600;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t182;

    // 0x18014a19a: shr rdx, cl
    rdx = t183;

    // 0x18014a19d: xor rdx, rsi
    rdx = t184;

    // 0x18014a1a0: imul rdx, r11
    rdx = t185;

    // 0x18014a1a4: xor rdx, rax
    rdx = t186;

    // 0x18014a1b1: imul rax, rdx
    rax = t187;

    // 0x18014a1bf: xor rcx, rax
    rcx = t188;

    // 0x18014a1d1: imul rdx, rax
    rdx = t189;

    // 0x18014a1df: xor rsi, rdx
    rsi = t190;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6655;

    // 0x18014a1ea: mov rax, r11
    rax = v6685;

    // 0x18014a1ed: mul r10
    rax = t191;
    rdx = t192;

    // 0x18014a1f0: div r8
    rax = t193;
    rdx = t194;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001feebf = t216;
    *(uint8_t*)0x7fff001feebe = t217;
    *(uint8_t*)0x7fff001feebd = t218;
    *(uint8_t*)0x7fff001feebc = t219;
    *(uint8_t*)0x7fff001feebb = t220;
    *(uint8_t*)0x7fff001feeba = t221;
    *(uint8_t*)0x7fff001feeb9 = t222;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t223;
    *(uint8_t*)0x7fff001feec6 = t224;
    *(uint8_t*)0x7fff001feec5 = t225;
    *(uint8_t*)0x7fff001feec4 = t226;
    *(uint8_t*)0x7fff001feec3 = t227;
    *(uint8_t*)0x7fff001feec2 = t228;
    *(uint8_t*)0x7fff001feec1 = t229;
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
    *(uint8_t*)0x7fff001feee7 = t230;
    *(uint8_t*)0x7fff001feee6 = t231;
    *(uint8_t*)0x7fff001feee5 = t232;
    *(uint8_t*)0x7fff001feee4 = t233;
    *(uint8_t*)0x7fff001feee3 = t234;
    *(uint8_t*)0x7fff001feee2 = t235;
    *(uint8_t*)0x7fff001feee1 = t236;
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
    *(uint8_t*)0x7fff001feeff = t237;
    *(uint8_t*)0x7fff001feefe = t238;
    *(uint8_t*)0x7fff001feefd = t239;
    *(uint8_t*)0x7fff001feefc = t240;
    *(uint8_t*)0x7fff001feefb = t241;
    *(uint8_t*)0x7fff001feefa = t242;
    *(uint8_t*)0x7fff001feef9 = t243;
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
    *(uint8_t*)0x7fff001fef0f = t244;
    *(uint8_t*)0x7fff001fef0e = t245;
    *(uint8_t*)0x7fff001fef0d = t246;
    *(uint8_t*)0x7fff001fef0c = t247;
    *(uint8_t*)0x7fff001fef0b = t248;
    *(uint8_t*)0x7fff001fef0a = t249;
    *(uint8_t*)0x7fff001fef09 = t250;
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
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef7f = t265;
    *(uint8_t*)0x7fff001fef7e = t266;
    *(uint8_t*)0x7fff001fef7d = t267;
    *(uint8_t*)0x7fff001fef7c = t268;
    *(uint8_t*)0x7fff001fef7b = t269;
    *(uint8_t*)0x7fff001fef7a = t270;
    *(uint8_t*)0x7fff001fef79 = t271;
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
    *(uint8_t*)0x7fff001fefbf = t272;
    *(uint8_t*)0x7fff001fefbe = t273;
    *(uint8_t*)0x7fff001fefbd = t274;
    *(uint8_t*)0x7fff001fefbc = t275;
    *(uint8_t*)0x7fff001fefbb = t276;
    *(uint8_t*)0x7fff001fefba = t277;
    *(uint8_t*)0x7fff001fefb9 = t278;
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

    // 0x180400abc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180021590: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800215a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181174dc9: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181174df8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x93e7d6fda1f74137;

    // 0x181174dff: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x181174e10: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x93e7d6fda1f74138;

    // 0x181174e4b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x769583cdc9ea546a;

    // 0x181174e7e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x181174e8e: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x53384e7e63f3eadc;

    // 0x181174ec3: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2983;

    // 0x181174eed: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2854;

    // 0x181174f5c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3213;

    // 0x181175083: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x866ad28a34c8c008;

    // 0x181175091: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3573;

    // 0x1811750f7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3699;

    // 0x181175121: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3754;

    // 0x181175166: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3841;

    // 0x181175196: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1811751a0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xf;
    *(uint8_t*)0x7fff001fedee = 0xf0;
    *(uint8_t*)0x7fff001feded = 0xf3;
    *(uint8_t*)0x7fff001fedec = 0x82;
    *(uint8_t*)0x7fff001fedeb = 0x84;
    *(uint8_t*)0x7fff001fedea = 0x59;
    *(uint8_t*)0x7fff001fede9 = 0xa5;
    *(uint64_t*)0x7fff001fede8 = v3914;

    // 0x1811751a8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t279;
    *(uint8_t*)0x7fff001fed6e = t280;
    *(uint8_t*)0x7fff001fed6d = t281;
    *(uint8_t*)0x7fff001fed6c = t282;
    *(uint8_t*)0x7fff001fed6b = t283;
    *(uint8_t*)0x7fff001fed6a = t284;
    *(uint8_t*)0x7fff001fed69 = t285;
    *(uint64_t*)0x7fff001fed68 = v3927;

    // 0x1811751b6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t286;
    *(uint8_t*)0x7fff001fed7e = t287;
    *(uint8_t*)0x7fff001fed7d = t288;
    *(uint8_t*)0x7fff001fed7c = t289;
    *(uint8_t*)0x7fff001fed7b = t290;
    *(uint8_t*)0x7fff001fed7a = t291;
    *(uint8_t*)0x7fff001fed79 = t292;
    *(uint64_t*)0x7fff001fed78 = v3940;

    // 0x1811751cb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3955;

    // 0x1811751d6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t293;
    *(uint8_t*)0x7fff001fed56 = t294;
    *(uint8_t*)0x7fff001fed55 = t295;
    *(uint8_t*)0x7fff001fed54 = t296;
    *(uint8_t*)0x7fff001fed53 = t297;
    *(uint8_t*)0x7fff001fed52 = t298;
    *(uint8_t*)0x7fff001fed51 = t299;
    *(uint64_t*)0x7fff001fed50 = v3968;

    // 0x1811751e4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3981;

    // 0x1811751ef: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t300;
    *(uint8_t*)0x7fff001fed76 = t301;
    *(uint8_t*)0x7fff001fed75 = t302;
    *(uint8_t*)0x7fff001fed74 = t303;
    *(uint8_t*)0x7fff001fed73 = t304;
    *(uint8_t*)0x7fff001fed72 = t305;
    *(uint8_t*)0x7fff001fed71 = t306;
    *(uint64_t*)0x7fff001fed70 = v3994;

    // 0x1811751fd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v4007;

    // 0x181175211: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2985;

    // 0x181175218: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x180320b9f = 0x0;
    *(uint8_t*)0x180320b9e = 0x0;
    *(uint8_t*)0x180320b9d = 0x0;
    *(uint8_t*)0x180320b9c = 0x0;
    *(uint8_t*)0x180320b9b = 0x0;
    *(uint8_t*)0x180320b9a = 0x0;
    *(uint8_t*)0x180320b99 = 0x0;
    *(uint64_t*)0x180320b98 = v2985;

    // 0x181175237: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf31dce1b99da2840;

    // 0x18117523e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4095;

    // 0x181175274: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4154;

    // 0x181175285: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0xc9;
    *(uint8_t*)0x7fff001fed65 = 0xda;
    *(uint8_t*)0x7fff001fed64 = 0xa8;
    *(uint8_t*)0x7fff001fed63 = 0x85;
    *(uint8_t*)0x7fff001fed62 = 0x39;
    *(uint8_t*)0x7fff001fed61 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v4183;

    // 0x181175359: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3126;

    // 0x181175371: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4462;

    // 0x1811753c1: cmp r11, rax
    *(bytes<0>*)<sym> = t314;

    // 0x1811753ef: movzx ecx, sil
    *(bytes<0>*)<sym> = t315;
    *(bytes<0>*)<sym> = t316;

    // 0x1811753f3: and r8d, ecx
    *(bytes<0>*)<sym> = t317;

    // 0x1811753f6: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t318;
    *(uint8_t*)0x7fff001fede6 = t319;
    *(uint8_t*)0x7fff001fede5 = t320;
    *(uint8_t*)0x7fff001fede4 = t321;
    *(uint8_t*)0x7fff001fede3 = t322;
    *(uint8_t*)0x7fff001fede2 = t323;
    *(uint8_t*)0x7fff001fede1 = t324;
    *(uint64_t*)0x7fff001fede0 = v4619;

    // 0x181175404: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t325;
    *(uint8_t*)0x7fff001fedbe = t326;
    *(uint8_t*)0x7fff001fedbd = t327;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint8_t*)0x7fff001fedbb = t329;
    *(uint8_t*)0x7fff001fedba = t330;
    *(uint8_t*)0x7fff001fedb9 = t331;
    *(uint64_t*)0x7fff001fedb8 = v4648;

    // 0x1811754e8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4914;

    // 0x181175533: cmp r15, rax
    *(bytes<0>*)<sym> = t332;

    // 0x181175547: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5019;

    // 0x181175553: movzx eax, r14b
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x181175557: and ecx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x1811755c5: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t336;
    *(uint8_t*)0x7fff001fedb6 = t337;
    *(uint8_t*)0x7fff001fedb5 = t338;
    *(uint8_t*)0x7fff001fedb4 = t339;
    *(uint8_t*)0x7fff001fedb3 = t340;
    *(uint8_t*)0x7fff001fedb2 = t341;
    *(uint8_t*)0x7fff001fedb1 = t342;
    *(uint64_t*)0x7fff001fedb0 = v5048;

    // 0x1811755cf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t343;
    *(uint8_t*)0x7fff001feda6 = t344;
    *(uint8_t*)0x7fff001feda5 = t345;
    *(uint8_t*)0x7fff001feda4 = t346;
    *(uint8_t*)0x7fff001feda3 = t347;
    *(uint8_t*)0x7fff001feda2 = t348;
    *(uint8_t*)0x7fff001feda1 = t349;
    *(uint64_t*)0x7fff001feda0 = v5197;

    // 0x1811755fb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5253;

    // 0x181175610: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0xf7;
    *(uint8_t*)0x7fff001fedad = 0xe4;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x6e;
    *(uint8_t*)0x7fff001feda9 = 0x5a;
    *(uint64_t*)0x7fff001feda8 = v5275;

    // 0x181175624: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xa6;
    *(uint8_t*)0x7fff001fedfe = 0x45;
    *(uint8_t*)0x7fff001fedfd = 0x1b;
    *(uint8_t*)0x7fff001fedfc = 0x4a;
    *(uint8_t*)0x7fff001fedfb = 0xc1;
    *(uint8_t*)0x7fff001fedfa = 0xa6;
    *(uint8_t*)0x7fff001fedf9 = 0xfb;
    *(uint64_t*)0x7fff001fedf8 = v5295;

    // 0x18117564e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t350;
    *(uint8_t*)0x7fff001fee06 = t351;
    *(uint8_t*)0x7fff001fee05 = t352;
    *(uint8_t*)0x7fff001fee04 = t353;
    *(uint8_t*)0x7fff001fee03 = t354;
    *(uint8_t*)0x7fff001fee02 = t355;
    *(uint8_t*)0x7fff001fee01 = t356;
    *(uint64_t*)0x7fff001fee00 = v5361;

    // 0x181175676: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xfa;
    *(uint8_t*)0x7fff001fee16 = 0x47;
    *(uint8_t*)0x7fff001fee15 = 0xbb;
    *(uint8_t*)0x7fff001fee14 = 0x70;
    *(uint8_t*)0x7fff001fee13 = 0xda;
    *(uint8_t*)0x7fff001fee12 = 0x36;
    *(uint8_t*)0x7fff001fee11 = 0x80;
    *(uint64_t*)0x7fff001fee10 = v5397;

    // 0x181175695: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5432;

    // 0x1811756ad: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x3f;
    *(uint8_t*)0x7fff001fee2e = 0x74;
    *(uint8_t*)0x7fff001fee2d = 0xee;
    *(uint8_t*)0x7fff001fee2c = 0x69;
    *(uint8_t*)0x7fff001fee2b = 0x9c;
    *(uint8_t*)0x7fff001fee2a = 0x4f;
    *(uint8_t*)0x7fff001fee29 = 0x1d;
    *(uint64_t*)0x7fff001fee28 = v5465;

    // 0x1811756cc: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v5205;

    // 0x1811756d2: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t364;
    *(uint8_t*)0x7fff001fee7e = t365;
    *(uint8_t*)0x7fff001fee7d = t366;
    *(uint8_t*)0x7fff001fee7c = t367;
    *(uint8_t*)0x7fff001fee7b = t368;
    *(uint8_t*)0x7fff001fee7a = t369;
    *(uint8_t*)0x7fff001fee79 = t370;
    *(uint64_t*)0x7fff001fee78 = v5527;

    // 0x181175733: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t371;
    *(uint8_t*)0x7fff001feebe = t372;
    *(uint8_t*)0x7fff001feebd = t373;
    *(uint8_t*)0x7fff001feebc = t374;
    *(uint8_t*)0x7fff001feebb = t375;
    *(uint8_t*)0x7fff001feeba = t376;
    *(uint8_t*)0x7fff001feeb9 = t377;
    *(uint64_t*)0x7fff001feeb8 = v5648;

    // 0x181175791: mov qword ptr [r14 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t378;
    *(uint8_t*)0x7fff001feec6 = t379;
    *(uint8_t*)0x7fff001feec5 = t380;
    *(uint8_t*)0x7fff001feec4 = t381;
    *(uint8_t*)0x7fff001feec3 = t382;
    *(uint8_t*)0x7fff001feec2 = t383;
    *(uint8_t*)0x7fff001feec1 = t384;
    *(uint64_t*)0x7fff001feec0 = v5769;

    // 0x1811757de: mov qword ptr [r14 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t385;
    *(uint8_t*)0x7fff001feee6 = t386;
    *(uint8_t*)0x7fff001feee5 = t387;
    *(uint8_t*)0x7fff001feee4 = t388;
    *(uint8_t*)0x7fff001feee3 = t389;
    *(uint8_t*)0x7fff001feee2 = t390;
    *(uint8_t*)0x7fff001feee1 = t391;
    *(uint64_t*)0x7fff001feee0 = v5868;

    // 0x1811758ad: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t392;
    *(uint8_t*)0x7fff001fef0e = t393;
    *(uint8_t*)0x7fff001fef0d = t394;
    *(uint8_t*)0x7fff001fef0c = t395;
    *(uint8_t*)0x7fff001fef0b = t396;
    *(uint8_t*)0x7fff001fef0a = t397;
    *(uint8_t*)0x7fff001fef09 = t398;
    *(uint64_t*)0x7fff001fef08 = v6122;

    // 0x181175900: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v6227;

    // 0x181175931: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6271;

    // 0x181175948: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t406;
    *(uint8_t*)0x7fff001fefde = t407;
    *(uint8_t*)0x7fff001fefdd = t408;
    *(uint8_t*)0x7fff001fefdc = t409;
    *(uint8_t*)0x7fff001fefdb = t410;
    *(uint8_t*)0x7fff001fefda = t411;
    *(uint8_t*)0x7fff001fefd9 = t412;
    *(uint64_t*)0x7fff001fefd8 = v6296;

    // 0x181175959: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6315;

    // 0x18117596a: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6328;

    // 0x181175986: mov qword ptr [r14 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6351;

    // 0x1803f7335: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1803f733a;

    // 0x1803f7342: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1803f7347;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t413;
    *(uint8_t*)0x7fff001feff6 = t414;
    *(uint8_t*)0x7fff001feff5 = t415;
    *(uint8_t*)0x7fff001feff4 = t416;
    *(uint8_t*)0x7fff001feff3 = t417;
    *(uint8_t*)0x7fff001feff2 = t418;
    *(uint8_t*)0x7fff001feff1 = t419;
    *(uint64_t*)0x7fff001feff0 = v6520;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t420;
    *(uint8_t*)0x7fff001fefee = t421;
    *(uint8_t*)0x7fff001fefed = t422;
    *(uint8_t*)0x7fff001fefec = t423;
    *(uint8_t*)0x7fff001fefeb = t424;
    *(uint8_t*)0x7fff001fefea = t425;
    *(uint8_t*)0x7fff001fefe9 = t426;
    *(uint64_t*)0x7fff001fefe8 = v6478;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t427;
    *(uint8_t*)0x7fff001fefe6 = t428;
    *(uint8_t*)0x7fff001fefe5 = t429;
    *(uint8_t*)0x7fff001fefe4 = t430;
    *(uint8_t*)0x7fff001fefe3 = t431;
    *(uint8_t*)0x7fff001fefe2 = t432;
    *(uint8_t*)0x7fff001fefe1 = t433;
    *(uint64_t*)0x7fff001fefe0 = v6512;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6506;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t434;
```
