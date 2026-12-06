# Devirtualized pseudocode — chain bdll_1803b1ee6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1ee6` |
| seed | `0x3cfe27c4b48d2206` |
| insns_emulated | `878` |
| expected_insns | `786` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 785 |
| raw mem_writes | 1039 |
| stmts after lifting | 1824 |
| constant-only writes before fold | 1024 |
| constant-only writes after fold  | 1024 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 475 |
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
    t1 = (v3445 + v3437)
    t2 = (v3466 + v3437)
    t3 = (v3537 + v3518)
    t4 = (v3558 + v3518)
    t5 = (v3437 + v2247)
    t6 = (v4280 ^ v4278)
    t7 = (v4282 * v4278)
    t8 = (v4293 >> 0x3c)
    t9 = (v4302 >> 0x20)
   t10 = (v4304 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
   t11 = (v4311 ^ v4289)
   t12 = (v4327 ^ v4325)
   t13 = (v4329 * v4325)
   t14 = (v4340 >> 0x3c)
   t15 = (v4349 >> 0x20)
   t16 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t17 = (v4318 * v4278)
   t18 = (v4358 ^ v4336)
   t19 = (v4369 * v4325)
   t20 = (v4376 ^ v4365)
   t21 = (v4389 ^ v4387)
   t22 = (v4391 * v4387)
   t23 = (v4402 >> 0x3c)
   t24 = (v4411 >> 0x20)
   t25 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
   t26 = (v4427 ^ v4380)
   t27 = (v4420 ^ v4398)
   t28 = (v4436 * v4387)
   t29 = (v4443 ^ v4365)
   t30 = (v4454 ^ v4447)
   t31 = (v4456 | v4429)
   t32 = (v4472 ^ v4470)
   t33 = (v4474 * v4470)
   t34 = (v4485 >> 0x3c)
   t35 = (v4494 >> 0x20)
   t36 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t37 = (v4503 ^ v4481)
   t38 = (v4510 * v4470)
   t39 = (v4517 ^ v4365)
   t40 = (v4528 ^ v4521)
   t41 = (v4530 | v4463)
   t42 = concat(0x0, ((v4582 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4588)
   t44 = (v4609 ^ v4607)
   t45 = (v4611 * v4607)
   t46 = (v4622 >> 0x3c)
   t47 = (v4631 >> 0x20)
   t48 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t49 = (v4640 ^ v4618)
   t50 = (v4647 * v4607)
   t51 = (v4654 ^ v4365)
   t52 = (v4676 - v4270)
   t53 = (v4678 - v4573)
   t54 = (v4694 + v4686)
   t55 = (v4706 ^ v4704)
   t56 = (v4708 * v4704)
   t57 = (v4719 >> 0x3c)
   t58 = (v4728 >> 0x20)
   t59 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t60 = (v4737 ^ v4715)
   t61 = (v4753 ^ v4751)
   t62 = (v4755 * v4751)
   t63 = (v4766 >> 0x3c)
   t64 = (v4775 >> 0x20)
   t65 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t66 = (v4744 * v4704)
   t67 = (v4784 ^ v4762)
   t68 = (v4795 * v4751)
   t69 = (v4791 ^ v4802)
   t70 = (v4815 ^ v4813)
   t71 = (v4817 * v4813)
   t72 = (v4828 >> 0x3c)
   t73 = (v4837 >> 0x20)
   t74 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t75 = (v4853 ^ v4806)
   t76 = (v4846 ^ v4824)
   t77 = (v4862 * v4813)
   t78 = (v4869 ^ v4802)
   t79 = (v4880 ^ v4873)
   t80 = (v4882 | v4855)
   t81 = (v4898 ^ v4896)
   t82 = (v4900 * v4896)
   t83 = (v4911 >> 0x3c)
   t84 = (v4920 >> 0x20)
   t85 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t86 = (v4929 ^ v4907)
   t87 = (v4936 * v4896)
   t88 = (v4943 ^ v4802)
   t89 = (v4954 ^ v4947)
   t90 = (v4696 * v4589)
   t91 = (v4573 + v4963)
   t92 = (v4978 + v4270)
   t93 = (v4988 - v4980)
   t94 = (v4956 | v4889)
   t95 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
   t96 = (v5052 ^ v5050)
   t97 = (v5054 * v5050)
   t98 = (v5065 >> 0x3c)
   t99 = (v5074 >> 0x20)
  t100 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
  t101 = (v5083 ^ v5061)
  t102 = (v5090 * v5050)
  t103 = (v5097 ^ v4802)
  t104 = (v5101 - v4270)
  t105 = (v5108 - v4573)
  t106 = (v5116 - v4963)
  t107 = (v5140 + v5132)
  t108 = (v4980 + v4036)
  t109 = (v5166 + v5158)
  t110 = (v4073 - v5203)
  t111 = (v4103 - v5221)
  t112 = (v5205 - v5243)
  t113 = (v4075 - v5221)
  t114 = (v5259 - v5239)
  t115 = (v5239 + v5221)
  t116 = (v5299 - v5319)
  t117 = (v5291 - v5319)
  t118 = (v5307 + v5319)
  t119 = (v5347 * v4589)
  t120 = (v5331 - v5349)
  t121 = (v5323 - v5349)
  t122 = (v5339 + v5349)
  t123 = (v5479 + v5477)
  t124 = (v5501 - v5495)
  t125 = (v5556 - v5509)
  t126 = (v5558 + v5477)
  t127 = (v5572 + v5477)
  t128 = (v5580 - v5614)
  t129 = (v5604 - v5614)
  t130 = (v5596 + v5614)
  t131 = (v5620 + v5477)
  t132 = (v5652 * v5654)
  t133 = (v5628 - v5656)
  t134 = (v5644 - v5656)
  t135 = (v5636 + v5656)
  t136 = (v5787 + v5785)
  t137 = (v5864 - v5817)
  t138 = (v5866 + v5785)
  t139 = (v5890 - v5924)
  t140 = (v5928 + v5785)
  t141 = (v5960 * v5654)
  t142 = -(v5962)
  t143 = (v5952 - v5962)
  t144 = (v6078 - v6080)
  t145 = (v6112 - v6080)
  t146 = (v6138 - v6134)
  t147 = (v6154 * v5654)
  t148 = (v6122 - v6134)
  t149 = (v6162 - v6158)
  t150 = (v6287 * v5966)
  t151 = (v6277 - v6295)
  t152 = (v6307 + v6299)
  t153 = (v6336 + v6328)
  t154 = (v6156 - v6158)
  t155 = (v6321 | v5966)
  t156 = (v3560 + v5785)
  t157 = (v6411 - v6427)
  t158 = (v6431 * v6386)
  t159 = (v6439 + v6447)
  t160 = (v6476 + v6134)
  t161 = (v6484 + v6158)
  t162 = (v6527 + v6529)
  t163 = (v6563 - v6559)
  t164 = (v6571 * v6386)
  t165 = (v6591 + v6579)
  t166 = (v6620 - v6618)
  t167 = (v6630 + v6622)
  t168 = (v6632 * v4589)
  t169 = (v6656 + v6640)
  t170 = (v6707 + v6295)
  t171 = (v6739 + v6731)
  t172 = (v6741 + v5182)
  t173 = (v6905 * v6903)
  t174 = (v6911 >> 0x20)
  t175 = (v6920 >> 0x3c)
  t176 = (v6913 >> (zext<64>(extract<7:0>(v6922)) & 0x3f))
  t177 = (v6929 ^ v6907)
  t178 = (v6936 * v6903)
  t179 = (v6943 ^ v6901)
  t180 = (v6954 * v6947)
  t181 = (v6960 ^ v6956)
  t182 = (v6947 * v6977)
  t183 = (v6983 ^ v6979)
  t184 = (v7002 * v6899)
  t185 = extract<127:64>((zext<?>(v7002) * zext<?>(v6899)))
  t186 = extract<63:0>(bvudiv(concat(v7005, v7004), zext<?>(v6791)))
  t187 = extract<63:0>(bvurem(concat(v7005, v7004), zext<?>(v6791)))
  t188 = extract<63:56>(v2059)
  t189 = extract<55:48>(v2059)
  t190 = extract<47:40>(v2059)
  t191 = extract<39:32>(v2059)
  t192 = extract<31:24>(v2059)
  t193 = extract<23:16>(v2059)
  t194 = extract<15:8>(v2059)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2056)
  t203 = extract<55:48>(v2056)
  t204 = extract<47:40>(v2056)
  t205 = extract<39:32>(v2056)
  t206 = extract<31:24>(v2056)
  t207 = extract<23:16>(v2056)
  t208 = extract<15:8>(v2056)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2049)
  t217 = extract<55:48>(v2049)
  t218 = extract<47:40>(v2049)
  t219 = extract<39:32>(v2049)
  t220 = extract<31:24>(v2049)
  t221 = extract<23:16>(v2049)
  t222 = extract<15:8>(v2049)
  t223 = extract<63:56>(v2055)
  t224 = extract<55:48>(v2055)
  t225 = extract<47:40>(v2055)
  t226 = extract<39:32>(v2055)
  t227 = extract<31:24>(v2055)
  t228 = extract<23:16>(v2055)
  t229 = extract<15:8>(v2055)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2247)
  t245 = extract<55:48>(v2247)
  t246 = extract<47:40>(v2247)
  t247 = extract<39:32>(v2247)
  t248 = extract<31:24>(v2247)
  t249 = extract<23:16>(v2247)
  t250 = extract<15:8>(v2247)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v3447)
  t273 = extract<55:48>(v3447)
  t274 = extract<47:40>(v3447)
  t275 = extract<39:32>(v3447)
  t276 = extract<31:24>(v3447)
  t277 = extract<23:16>(v3447)
  t278 = extract<15:8>(v3447)
  t279 = extract<63:56>(v3468)
  t280 = extract<55:48>(v3468)
  t281 = extract<47:40>(v3468)
  t282 = extract<39:32>(v3468)
  t283 = extract<31:24>(v3468)
  t284 = extract<23:16>(v3468)
  t285 = extract<15:8>(v3468)
  t286 = extract<63:56>(v3539)
  t287 = extract<55:48>(v3539)
  t288 = extract<47:40>(v3539)
  t289 = extract<39:32>(v3539)
  t290 = extract<31:24>(v3539)
  t291 = extract<23:16>(v3539)
  t292 = extract<15:8>(v3539)
  t293 = extract<63:56>(v3560)
  t294 = extract<55:48>(v3560)
  t295 = extract<47:40>(v3560)
  t296 = extract<39:32>(v3560)
  t297 = extract<31:24>(v3560)
  t298 = extract<23:16>(v3560)
  t299 = extract<15:8>(v3560)
  t300 = extract<63:56>(v3579)
  t301 = extract<55:48>(v3579)
  t302 = extract<47:40>(v3579)
  t303 = extract<39:32>(v3579)
  t304 = extract<31:24>(v3579)
  t305 = extract<23:16>(v3579)
  t306 = extract<15:8>(v3579)
  t307 = extract<63:56>(v4049)
  t308 = extract<55:48>(v4049)
  t309 = extract<47:40>(v4049)
  t310 = extract<39:32>(v4049)
  t311 = extract<31:24>(v4049)
  t312 = extract<23:16>(v4049)
  t313 = extract<15:8>(v4049)
  t314 = extract<63:56>(v4077)
  t315 = extract<55:48>(v4077)
  t316 = extract<47:40>(v4077)
  t317 = extract<39:32>(v4077)
  t318 = extract<31:24>(v4077)
  t319 = extract<23:16>(v4077)
  t320 = extract<15:8>(v4077)
  t321 = (extract<31:0>(v4586) & 0x1)
  t322 = extract<63:56>(v4589)
  t323 = extract<55:48>(v4589)
  t324 = extract<47:40>(v4589)
  t325 = extract<39:32>(v4589)
  t326 = extract<31:24>(v4588)
  t327 = extract<23:16>(v4588)
  t328 = extract<15:8>(v4588)
  t329 = extract<63:56>(v4658)
  t330 = extract<55:48>(v4658)
  t331 = extract<47:40>(v4658)
  t332 = extract<39:32>(v4658)
  t333 = extract<31:24>(v4658)
  t334 = extract<23:16>(v4658)
  t335 = extract<15:8>(v4658)
  t336 = extract<63:56>(v5182)
  t337 = extract<55:48>(v5182)
  t338 = extract<47:40>(v5182)
  t339 = extract<39:32>(v5182)
  t340 = extract<31:24>(v5182)
  t341 = extract<23:16>(v5182)
  t342 = extract<15:8>(v5182)
  t343 = extract<63:56>(v5190)
  t344 = extract<55:48>(v5190)
  t345 = extract<47:40>(v5190)
  t346 = extract<39:32>(v5190)
  t347 = extract<31:24>(v5190)
  t348 = extract<23:16>(v5190)
  t349 = extract<15:8>(v5190)
  t350 = extract<63:56>(v5401)
  t351 = extract<55:48>(v5401)
  t352 = extract<47:40>(v5401)
  t353 = extract<39:32>(v5401)
  t354 = extract<31:24>(v5401)
  t355 = extract<23:16>(v5401)
  t356 = extract<15:8>(v5401)
  t357 = extract<63:56>(v5714)
  t358 = extract<55:48>(v5714)
  t359 = extract<47:40>(v5714)
  t360 = extract<39:32>(v5714)
  t361 = extract<31:24>(v5714)
  t362 = extract<23:16>(v5714)
  t363 = extract<15:8>(v5714)
  t364 = extract<63:56>(v6016)
  t365 = extract<55:48>(v6016)
  t366 = extract<47:40>(v6016)
  t367 = extract<39:32>(v6016)
  t368 = extract<31:24>(v6016)
  t369 = extract<23:16>(v6016)
  t370 = extract<15:8>(v6016)
  t371 = extract<63:56>((v3560 + v5785))
  t372 = extract<55:48>((v3560 + v5785))
  t373 = extract<47:40>((v3560 + v5785))
  t374 = extract<39:32>((v3560 + v5785))
  t375 = extract<31:24>((v3560 + v5785))
  t376 = extract<23:16>((v3560 + v5785))
  t377 = extract<15:8>((v3560 + v5785))
  t378 = extract<63:56>(v6451)
  t379 = extract<55:48>(v6451)
  t380 = extract<47:40>(v6451)
  t381 = extract<39:32>(v6451)
  t382 = extract<31:24>(v6451)
  t383 = extract<23:16>(v6451)
  t384 = extract<15:8>(v6451)
  t385 = extract<63:56>(v6508)
  t386 = extract<55:48>(v6508)
  t387 = extract<47:40>(v6508)
  t388 = extract<39:32>(v6508)
  t389 = extract<31:24>(v6508)
  t390 = extract<23:16>(v6508)
  t391 = extract<15:8>(v6508)
  t392 = extract<63:56>(v6599)
  t393 = extract<55:48>(v6599)
  t394 = extract<47:40>(v6599)
  t395 = extract<39:32>(v6599)
  t396 = extract<31:24>(v6599)
  t397 = extract<23:16>(v6599)
  t398 = extract<15:8>(v6599)
  t399 = extract<63:56>(v6664)
  t400 = extract<55:48>(v6664)
  t401 = extract<47:40>(v6664)
  t402 = extract<39:32>(v6664)
  t403 = extract<31:24>(v6664)
  t404 = extract<23:16>(v6664)
  t405 = extract<15:8>(v6664)
  t406 = extract<63:56>(v6827)
  t407 = extract<55:48>(v6827)
  t408 = extract<47:40>(v6827)
  t409 = extract<39:32>(v6827)
  t410 = extract<31:24>(v6827)
  t411 = extract<23:16>(v6827)
  t412 = extract<15:8>(v6827)
  t413 = extract<63:56>(v6785)
  t414 = extract<55:48>(v6785)
  t415 = extract<47:40>(v6785)
  t416 = extract<39:32>(v6785)
  t417 = extract<31:24>(v6785)
  t418 = extract<23:16>(v6785)
  t419 = extract<15:8>(v6785)
  t420 = extract<63:56>(v6819)
  t421 = extract<55:48>(v6819)
  t422 = extract<47:40>(v6819)
  t423 = extract<39:32>(v6819)
  t424 = extract<31:24>(v6819)
  t425 = extract<23:16>(v6819)
  t426 = extract<15:8>(v6819)
  t427 = (v6813 & v6962)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810a0ecc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180628d67: mov rbp, rsp
    rbp = v2770;

    // 0x180628d71: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180628d76: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180628db2: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180628dd7: imul r14, rax
    r14 = v2870;

    // 0x180628e0d: imul rcx, rax
    rcx = v2928;

    // 0x180628e11: mov r8, rax
    r8 = v2899;

    // 0x180628e4e: mov r15, rax
    r15 = v2970;

    // 0x180628e55: mov rdx, rdi
    rdx = v2792;

    // 0x180628e65: add r14, rsi
    r14 = v3045;

    // 0x180628e8f: imul rsi, r8
    rsi = v3090;

    // 0x180628eb7: mov rsi, rbx
    rsi = v2849;

    // 0x180628eba: xor rsi, rdx
    rsi = v3146;

    // 0x180628ec1: mov rcx, rsi
    rcx = v3157;

    // 0x180628ec8: mov rax, rsi
    rax = v3157;

    // 0x180628edf: mov r13, rcx
    r13 = v3188;

    // 0x180628ef3: mov rdi, rbx
    rdi = v2849;

    // 0x180628ef6: xor rdi, rsi
    rdi = v3209;

    // 0x180628efd: mov rcx, rdi
    rcx = v3220;

    // 0x180628f04: mov rdx, rdi
    rdx = v3220;

    // 0x180628f18: mov r9, rbx
    r9 = v2849;

    // 0x180628f1b: xor r9, r8
    r9 = v3249;

    // 0x180628f22: mov rcx, r9
    rcx = v3260;

    // 0x180628f29: mov r10, r9
    r10 = v3260;

    // 0x180628f5b: mov r8, rbx
    r8 = v2849;

    // 0x180628f5e: xor r8, rdi
    r8 = v3327;

    // 0x180628f65: mov rcx, r8
    rcx = v3338;

    // 0x180628f6c: mov r9, r8
    r9 = v3338;

    // 0x180628fa1: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180628fb3: mov rdi, r9
    rdi = v3427;

    // 0x180628fb9: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180628fbe: add r8, rdi
    r8 = t1;

    // 0x180628fc5: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180628fcd: add r8, rdi
    r8 = t2;

    // 0x180628ff3: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180628ffb: add r8, r9
    r8 = t3;

    // 0x180629005: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18062900d: add r8, r9
    r8 = t4;

    // 0x180629017: add rdi, qword ptr [r12 + 0xf0]
    rdi = t5;

    // 0x180629045: mov r10, rdi
    r10 = v3633;

    // 0x18062905b: mov r8, rbx
    r8 = v2849;

    // 0x18062905e: xor r8, rsi
    r8 = v3659;

    // 0x180629065: mov rcx, r8
    rcx = v3670;

    // 0x18062906c: mov r9, r8
    r9 = v3670;

    // 0x1806290a5: mov rsi, rbx
    rsi = v2849;

    // 0x1806290a8: xor rsi, rdx
    rsi = v3749;

    // 0x1806290af: mov rcx, rsi
    rcx = v3760;

    // 0x1806290b6: mov r9, rsi
    r9 = v3760;

    // 0x1806290cd: mov r8, rbx
    r8 = v2849;

    // 0x1806290d0: xor r8, rdi
    r8 = v3796;

    // 0x1806290d7: mov rcx, r8
    rcx = v3807;

    // 0x1806290de: mov rsi, r8
    rsi = v3807;

    // 0x180629100: mov rdi, rbx
    rdi = v2849;

    // 0x180629103: xor rdi, rdx
    rdi = v3858;

    // 0x18062910a: mov rcx, rdi
    rcx = v3869;

    // 0x180629111: mov r8, rdi
    r8 = v3869;

    // 0x180629147: mov r8, qword ptr [rbp - 0x20]
    r8 = v2836;

    // 0x18062915b: sub rdx, r10
    rdx = v3960;

    // 0x180629166: imul rdx, rax
    rdx = v3962;

    // 0x18062917b: mov rax, rbx
    rax = v2849;

    // 0x18062917e: xor rax, r15
    rax = v3996;

    // 0x180629185: mov rcx, rax
    rcx = v4007;

    // 0x18062918c: mov r11, rax
    r11 = v4007;

    // 0x180629196: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1806291a1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1806291b4: mov r13, qword ptr [r12 + 0x38]
    r13 = v2050;

    // 0x1806291b9: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1806291c1: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1806291d9: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x18062920e: mov rsi, rcx
    rsi = v4160;

    // 0x18062921b: xor rbx, rax
    rbx = v4164;

    // 0x180629222: mov rcx, rbx
    rcx = v4173;

    // 0x180629229: mov r11, rbx
    r11 = v4173;

    // 0x180629247: add rdx, qword ptr [rbp - 0x18]
    rdx = v3983;

    // 0x18062925f: add r10, rdx
    r10 = v4240;

    // 0x18062926c: mov r9, rdi
    r9 = v4075;

    // 0x18062926f: xor r9, rdx
    r9 = t6;

    // 0x180629272: imul r9, rdx
    r9 = t7;

    // 0x180629276: mov rcx, r9
    rcx = v4289;

    // 0x180629279: shr rcx, 0x3c
    rcx = t8;

    // 0x18062927d: mov rax, r9
    rax = v4289;

    // 0x180629280: shr rax, 0x20
    rax = t9;

    // 0x180629284: shr rax, cl
    rax = t10;

    // 0x180629287: xor rax, r9
    rax = t11;

    // 0x180629294: mov rbx, rdi
    rbx = v4075;

    // 0x180629297: xor rbx, r11
    rbx = t12;

    // 0x18062929a: imul rbx, r11
    rbx = t13;

    // 0x18062929e: mov rcx, rbx
    rcx = v4336;

    // 0x1806292a1: shr rcx, 0x3c
    rcx = t14;

    // 0x1806292a5: mov r9, rbx
    r9 = v4336;

    // 0x1806292a8: shr r9, 0x20
    r9 = t15;

    // 0x1806292ac: shr r9, cl
    r9 = t16;

    // 0x1806292af: imul rax, rdx
    rax = t17;

    // 0x1806292b3: xor r9, rbx
    r9 = t18;

    // 0x1806292b6: imul r9, r11
    r9 = t19;

    // 0x1806292ba: xor r9, rax
    r9 = t20;

    // 0x1806292c7: mov r11, rdi
    r11 = v4075;

    // 0x1806292ca: xor r11, rdx
    r11 = t21;

    // 0x1806292cd: imul r11, rdx
    r11 = t22;

    // 0x1806292d1: mov rcx, r11
    rcx = v4398;

    // 0x1806292d4: shr rcx, 0x3c
    rcx = t23;

    // 0x1806292d8: mov rbx, r11
    rbx = v4398;

    // 0x1806292db: shr rbx, 0x20
    rbx = t24;

    // 0x1806292df: shr rbx, cl
    rbx = t25;

    // 0x1806292ec: xor rcx, r9
    rcx = t26;

    // 0x1806292ef: xor rbx, r11
    rbx = t27;

    // 0x1806292f2: imul rbx, rdx
    rbx = t28;

    // 0x1806292f6: xor rbx, rax
    rbx = t29;

    // 0x180629303: xor rdx, rbx
    rdx = t30;

    // 0x180629306: or rdx, rcx
    rdx = t31;

    // 0x180629313: mov r11, rdi
    r11 = v4075;

    // 0x180629316: xor r11, r9
    r11 = t32;

    // 0x180629319: imul r11, r9
    r11 = t33;

    // 0x18062931d: mov rcx, r11
    rcx = v4481;

    // 0x180629320: shr rcx, 0x3c
    rcx = t34;

    // 0x180629324: mov rbx, r11
    rbx = v4481;

    // 0x180629327: shr rbx, 0x20
    rbx = t35;

    // 0x18062932b: shr rbx, cl
    rbx = t36;

    // 0x18062932e: xor rbx, r11
    rbx = t37;

    // 0x180629331: imul rbx, r9
    rbx = t38;

    // 0x180629335: xor rbx, rax
    rbx = t39;

    // 0x180629342: xor rcx, rbx
    rcx = t40;

    // 0x180629345: mov r9, qword ptr [rbp - 8]
    r9 = v2899;

    // 0x18062934c: mov r15, qword ptr [rbp - 0x30]
    r15 = v2794;

    // 0x180629367: imul r8, rsi
    r8 = v4552;

    // 0x18062936b: or rcx, rdx
    rcx = t41;

    // 0x180629373: sete cl
    rcx = t42;

    // 0x180629376: and ecx, r9d
    rcx = t43;

    // 0x180629387: mov r9, rdi
    r9 = v4075;

    // 0x18062938a: xor r9, rdx
    r9 = t44;

    // 0x18062938d: imul r9, rdx
    r9 = t45;

    // 0x180629391: mov rcx, r9
    rcx = v4618;

    // 0x180629394: shr rcx, 0x3c
    rcx = t46;

    // 0x180629398: mov rsi, r9
    rsi = v4618;

    // 0x18062939b: shr rsi, 0x20
    rsi = t47;

    // 0x18062939f: shr rsi, cl
    rsi = t48;

    // 0x1806293a2: xor rsi, r9
    rsi = t49;

    // 0x1806293a5: imul rsi, rdx
    rsi = t50;

    // 0x1806293a9: xor rsi, rax
    rsi = t51;

    // 0x1806293b3: mov rax, rsi
    rax = v4658;

    // 0x1806293b6: sub rax, r10
    rax = t52;

    // 0x1806293b9: sub rax, r8
    rax = t53;

    // 0x1806293c6: add r9, rax
    r9 = t54;

    // 0x1806293d3: mov rax, rdi
    rax = v4075;

    // 0x1806293d6: xor rax, r11
    rax = t55;

    // 0x1806293d9: imul rax, r11
    rax = t56;

    // 0x1806293dd: mov rcx, rax
    rcx = v4715;

    // 0x1806293e0: shr rcx, 0x3c
    rcx = t57;

    // 0x1806293e4: mov rdx, rax
    rdx = v4715;

    // 0x1806293e7: shr rdx, 0x20
    rdx = t58;

    // 0x1806293eb: shr rdx, cl
    rdx = t59;

    // 0x1806293ee: xor rdx, rax
    rdx = t60;

    // 0x1806293fb: mov r14, rdi
    r14 = v4075;

    // 0x1806293fe: xor r14, rbx
    r14 = t61;

    // 0x180629401: imul r14, rbx
    r14 = t62;

    // 0x180629405: mov rcx, r14
    rcx = v4762;

    // 0x180629408: shr rcx, 0x3c
    rcx = t63;

    // 0x18062940c: mov rax, r14
    rax = v4762;

    // 0x18062940f: shr rax, 0x20
    rax = t64;

    // 0x180629413: shr rax, cl
    rax = t65;

    // 0x180629416: imul rdx, r11
    rdx = t66;

    // 0x18062941a: xor rax, r14
    rax = t67;

    // 0x18062941d: imul rax, rbx
    rax = t68;

    // 0x180629421: xor rdx, rax
    rdx = t69;

    // 0x18062942e: mov rbx, rdi
    rbx = v4075;

    // 0x180629431: xor rbx, r11
    rbx = t70;

    // 0x180629434: imul rbx, r11
    rbx = t71;

    // 0x180629438: mov rcx, rbx
    rcx = v4824;

    // 0x18062943b: shr rcx, 0x3c
    rcx = t72;

    // 0x18062943f: mov r14, rbx
    r14 = v4824;

    // 0x180629442: shr r14, 0x20
    r14 = t73;

    // 0x180629446: shr r14, cl
    r14 = t74;

    // 0x180629453: xor rcx, rdx
    rcx = t75;

    // 0x180629456: xor r14, rbx
    r14 = t76;

    // 0x180629459: imul r14, r11
    r14 = t77;

    // 0x18062945d: xor r14, rax
    r14 = t78;

    // 0x18062946a: xor rdx, r14
    rdx = t79;

    // 0x18062946d: or rdx, rcx
    rdx = t80;

    // 0x18062947a: mov rbx, rdi
    rbx = v4075;

    // 0x18062947d: xor rbx, r11
    rbx = t81;

    // 0x180629480: imul rbx, r11
    rbx = t82;

    // 0x180629484: mov rcx, rbx
    rcx = v4907;

    // 0x180629487: shr rcx, 0x3c
    rcx = t83;

    // 0x18062948b: mov r14, rbx
    r14 = v4907;

    // 0x18062948e: shr r14, 0x20
    r14 = t84;

    // 0x180629492: shr r14, cl
    r14 = t85;

    // 0x180629495: xor r14, rbx
    r14 = t86;

    // 0x180629498: imul r14, r11
    r14 = t87;

    // 0x18062949c: xor r14, rax
    r14 = t88;

    // 0x1806294a9: xor rcx, r14
    rcx = t89;

    // 0x1806294ac: imul r9, qword ptr [rbp - 8]
    r9 = t90;

    // 0x1806294b1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2970;

    // 0x1806294bb: lea r11, [r8 + r9]
    r11 = t91;

    // 0x1806294bf: add r11, r10
    r11 = t92;

    // 0x1806294cc: sub rbx, r11
    rbx = t93;

    // 0x1806294db: or rcx, rdx
    rcx = t94;

    // 0x1806294de: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3102;

    // 0x1806294e2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3598;

    // 0x1806294ee: sete cl
    rcx = t95;

    // 0x180629501: mov rsi, rdi
    rsi = v4075;

    // 0x180629504: xor rsi, r14
    rsi = t96;

    // 0x180629507: imul rsi, r14
    rsi = t97;

    // 0x18062950b: mov rcx, rsi
    rcx = v5061;

    // 0x18062950e: shr rcx, 0x3c
    rcx = t98;

    // 0x180629512: mov r15, rsi
    r15 = v5061;

    // 0x180629515: shr r15, 0x20
    r15 = t99;

    // 0x180629519: shr r15, cl
    r15 = t100;

    // 0x18062951c: xor r15, rsi
    r15 = t101;

    // 0x18062951f: imul r15, r14
    r15 = t102;

    // 0x180629523: xor r15, rax
    r15 = t103;

    // 0x180629526: sub r15, r10
    r15 = t104;

    // 0x180629529: sub r15, r8
    r15 = t105;

    // 0x18062952c: sub r15, r9
    r15 = t106;

    // 0x18062952f: sub r15, rbx
    r15 = v5124;

    // 0x18062953c: add rax, r15
    rax = t107;

    // 0x18062953f: add r11, qword ptr [rbp - 0x98]
    r11 = t108;

    // 0x180629546: add r11, rbx
    r11 = v5150;

    // 0x180629553: add rcx, r11
    rcx = t109;

    // 0x180629556: mov r8, qword ptr [rbp - 0x10]
    r8 = v5032;

    // 0x18062955e: add rcx, rax
    rcx = v5168;

    // 0x180629561: mov r11, rcx
    r11 = v5182;

    // 0x180629568: mov rax, qword ptr [rbp - 0x28]
    rax = v4090;

    // 0x18062956c: sub r13, rax
    r13 = t110;

    // 0x18062956f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3731;

    // 0x180629573: mov rcx, rsi
    rcx = v5213;

    // 0x18062957a: add rax, rcx
    rax = v5203;

    // 0x18062957d: sub r12, rax
    r12 = t111;

    // 0x180629580: mov r9, qword ptr [rbp - 0x70]
    r9 = v3970;

    // 0x180629584: imul r12, r9
    r12 = v5229;

    // 0x180629588: add rcx, r12
    rcx = v5239;

    // 0x18062958b: sub r13, rcx
    r13 = t112;

    // 0x18062958e: sub rdi, rax
    rdi = t113;

    // 0x180629591: sub rdi, r12
    rdi = t114;

    // 0x180629594: add r12, rax
    r12 = t115;

    // 0x180629597: mov rax, r13
    rax = v5251;

    // 0x18062959a: mov r14, qword ptr [rbp - 0x20]
    r14 = v4204;

    // 0x1806295a2: sub rdi, rax
    rdi = v5267;

    // 0x1806295a5: sub r13, rax
    r13 = v5251;

    // 0x1806295a8: add r12, rax
    r12 = v5275;

    // 0x1806295ab: mov rax, rdi
    rax = v5291;

    // 0x1806295ae: mov r15, qword ptr [rbp - 0x78]
    r15 = v4560;

    // 0x1806295b2: imul rax, r15
    rax = v5315;

    // 0x1806295b6: sub r13, rax
    r13 = t116;

    // 0x1806295b9: sub rdi, rax
    rdi = t117;

    // 0x1806295bc: add r12, rax
    r12 = t118;

    // 0x1806295bf: mov rax, r13
    rax = v5323;

    // 0x1806295c2: imul rax, qword ptr [rbp - 8]
    rax = t119;

    // 0x1806295c7: sub rdi, rax
    rdi = t120;

    // 0x1806295ca: sub r13, rax
    r13 = t121;

    // 0x1806295cd: add r12, rax
    r12 = t122;

    // 0x1806295d5: sub r13, rdi
    r13 = v5361;

    // 0x1806295d8: add r12, rdi
    r12 = v5369;

    // 0x1806295df: add r12, r13
    r12 = v5389;

    // 0x1806295e2: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x1806295f0: mov r12, rax
    r12 = v5409;

    // 0x1806295fd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2794;

    // 0x180629604: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3396;

    // 0x180629629: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3447;

    // 0x18062962d: lea rax, [rbx + r10]
    rax = t123;

    // 0x180629635: sub rcx, rax
    rcx = v5458;

    // 0x180629638: imul rcx, r9
    rcx = v5487;

    // 0x18062963c: mov r9, qword ptr [rbp - 0x50]
    r9 = v3468;

    // 0x180629640: sub r9, rax
    r9 = v5499;

    // 0x180629643: add rax, rcx
    rax = v5495;

    // 0x180629646: sub r9, rcx
    r9 = t124;

    // 0x180629653: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3414;

    // 0x180629664: mov rsi, rbx
    rsi = v5479;

    // 0x180629667: sub rsi, rax
    rsi = t125;

    // 0x18062966a: lea rcx, [rsi + r10]
    rcx = t126;

    // 0x180629672: sub r9, rcx
    r9 = v5517;

    // 0x180629675: sub rsi, rcx
    rsi = v5558;

    // 0x18062967b: add rax, rcx
    rax = v5588;

    // 0x18062967e: add r9, r10
    r9 = t127;

    // 0x180629681: mov rcx, r9
    rcx = v5604;

    // 0x180629684: imul rcx, r15
    rcx = v5612;

    // 0x180629688: mov r13, r15
    r13 = v5317;

    // 0x18062968b: sub rsi, rcx
    rsi = t128;

    // 0x18062968e: sub r9, rcx
    r9 = t129;

    // 0x180629691: add rax, rcx
    rax = t130;

    // 0x180629694: add rsi, r10
    rsi = t131;

    // 0x180629697: mov rcx, rsi
    rcx = v5644;

    // 0x18062969a: mov r14, qword ptr [rbp - 8]
    r14 = v4589;

    // 0x18062969e: imul rcx, r14
    rcx = t132;

    // 0x1806296a2: sub r9, rcx
    r9 = t133;

    // 0x1806296a5: sub rsi, rcx
    rsi = t134;

    // 0x1806296a8: add rax, rcx
    rax = t135;

    // 0x1806296ab: mov rcx, r9
    rcx = v5660;

    // 0x1806296ae: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4998;

    // 0x1806296b6: sub rsi, rcx
    rsi = v5668;

    // 0x1806296b9: add rax, rcx
    rax = v5676;

    // 0x1806296bc: mov r10, qword ptr [rbp - 0x10]
    r10 = v5032;

    // 0x1806296c4: add rax, rsi
    rax = v5700;

    // 0x1806296d9: mov r15, rdi
    r15 = v5437;

    // 0x1806296dc: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3489;

    // 0x1806296f3: mov rsi, rcx
    rsi = v5756;

    // 0x1806296fa: add rdx, qword ptr [rbp - 0x58]
    rdx = v3518;

    // 0x180629708: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3539;

    // 0x18062970f: lea rcx, [r11 + rax]
    rcx = t136;

    // 0x180629713: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3731;

    // 0x18062971b: sub rsi, rcx
    rsi = v5764;

    // 0x18062971e: imul rsi, qword ptr [rbp - 0x70]
    rsi = v5797;

    // 0x180629723: sub rdx, rcx
    rdx = v5777;

    // 0x180629726: add rcx, rsi
    rcx = v5805;

    // 0x18062973c: mov r9, rsi
    r9 = v5843;

    // 0x180629743: mov r8, r11
    r8 = v5787;

    // 0x180629746: sub r8, rcx
    r8 = t137;

    // 0x180629749: lea rsi, [r8 + rax]
    rsi = t138;

    // 0x18062974d: mov r11, qword ptr [rbp - 0x20]
    r11 = v4204;

    // 0x180629755: sub rdx, rsi
    rdx = v5825;

    // 0x180629758: sub r8, rsi
    r8 = v5866;

    // 0x18062975e: add rcx, rsi
    rcx = v5898;

    // 0x180629764: mov rsi, rdx
    rsi = v5914;

    // 0x180629767: imul rsi, r13
    rsi = v5922;

    // 0x18062976b: sub r8, rsi
    r8 = t139;

    // 0x180629774: add r8, rax
    r8 = t140;

    // 0x180629777: mov rsi, r8
    rsi = v5952;

    // 0x18062977a: imul rsi, r14
    rsi = t141;

    // 0x18062977e: mov r13, r14
    r13 = v5654;

    // 0x180629781: sub rdx, rsi
    rdx = t142;

    // 0x180629784: sub r8, rsi
    r8 = t143;

    // 0x180629787: add rcx, rsi
    rcx = v5962;

    // 0x18062978e: sub r8, rdx
    r8 = v5976;

    // 0x180629791: add rcx, rdx
    rcx = v5984;

    // 0x180629798: add rcx, r8
    rcx = v6004;

    // 0x1806297b5: mov r10, rdi
    r10 = v5791;

    // 0x1806297c9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4077;

    // 0x1806297cd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4049;

    // 0x1806297d4: sub rcx, rdx
    rcx = t144;

    // 0x1806297e2: mov r8, qword ptr [rbp - 0x28]
    r8 = v4090;

    // 0x1806297e6: sub r8, rdx
    r8 = t145;

    // 0x1806297e9: sub r8, rsi
    r8 = v6114;

    // 0x1806297ec: mov rbx, r8
    rbx = v6122;

    // 0x1806297ef: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4560;

    // 0x1806297f3: imul rbx, rdx
    rbx = v6130;

    // 0x1806297f7: sub rcx, rsi
    rcx = v6082;

    // 0x1806297fa: sub rcx, rbx
    rcx = t146;

    // 0x1806297fd: mov rdi, rcx
    rdi = v6146;

    // 0x180629800: mov rsi, rcx
    rsi = v6146;

    // 0x180629803: imul rdi, r14
    rdi = t147;

    // 0x180629807: sub r8, rbx
    r8 = t148;

    // 0x18062980a: sub r8, rdi
    r8 = t149;

    // 0x18062980d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4998;

    // 0x180629823: add r8, rax
    r8 = v6195;

    // 0x180629826: mov r9, qword ptr [rbp - 0x70]
    r9 = v3970;

    // 0x18062982a: imul r8, r9
    r8 = v6197;

    // 0x18062984a: sub rax, r8
    rax = v6222;

    // 0x18062985a: imul r14, rdx
    r14 = v6265;

    // 0x18062986e: imul r15, r13
    r15 = t150;

    // 0x180629872: sub rax, r15
    rax = t151;

    // 0x18062987f: add r12, rax
    r12 = t152;

    // 0x180629886: or rcx, rdx
    rcx = v6132;

    // 0x180629889: sub rax, r12
    rax = v6299;

    // 0x180629896: add r11, rax
    r11 = t153;

    // 0x180629899: sub rsi, rdi
    rsi = t154;

    // 0x18062989c: sub rsi, qword ptr [rbp - 0x28]
    rsi = v6346;

    // 0x1806298a0: mov r8, qword ptr [rbp - 0x10]
    r8 = v5032;

    // 0x1806298ac: or r8, qword ptr [rbp - 0x20]
    r8 = v4204;

    // 0x1806298b0: or rcx, r13
    rcx = t155;

    // 0x1806298b3: or r8, rcx
    r8 = v6379;

    // 0x1806298b6: mov rax, r10
    rax = v6063;

    // 0x1806298b9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = t156;

    // 0x1806298c4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5756;

    // 0x1806298c8: sub rdx, rax
    rdx = v6401;

    // 0x1806298cb: sub rcx, rax
    rcx = v6395;

    // 0x1806298ce: add rax, qword ptr [rbp - 0x58]
    rax = v5843;

    // 0x1806298d2: imul rdx, r9
    rdx = v6403;

    // 0x1806298d6: sub rcx, rdx
    rcx = t157;

    // 0x1806298dc: imul rcx, r8
    rcx = t158;

    // 0x1806298e0: add rax, rcx
    rax = t159;

    // 0x1806298e3: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x1806298f1: mov rax, qword ptr [rbp - 0x90]
    rax = v4049;

    // 0x1806298f8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6097;

    // 0x1806298fc: add rax, rdx
    rax = v6472;

    // 0x1806298ff: add rax, rbx
    rax = t160;

    // 0x180629902: add rax, rdi
    rax = t161;

    // 0x180629905: add rax, qword ptr [rbp - 0x28]
    rax = v6492;

    // 0x180629909: add rsi, rax
    rsi = v6500;

    // 0x180629913: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3579;

    // 0x180629924: add rdi, rax
    rdi = t162;

    // 0x180629939: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5458;

    // 0x18062993d: sub rsi, r10
    rsi = v6549;

    // 0x180629940: imul rsi, r9
    rsi = v6551;

    // 0x180629944: sub rdi, r10
    rdi = v6531;

    // 0x180629947: sub rdi, rsi
    rdi = t163;

    // 0x18062994a: imul rdi, r8
    rdi = t164;

    // 0x18062994e: add r10, qword ptr [rbp - 0x50]
    r10 = v5537;

    // 0x180629955: add r10, rdi
    r10 = t165;

    // 0x18062995f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3613;

    // 0x180629966: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4658;

    // 0x18062996d: sub rsi, rdx
    rsi = t166;

    // 0x18062997a: add rcx, rsi
    rcx = t167;

    // 0x18062997d: imul rcx, qword ptr [rbp - 8]
    rcx = t168;

    // 0x180629989: mov rdi, rdx
    rdi = v6644;

    // 0x180629999: add rdx, rcx
    rdx = t169;

    // 0x1806299a3: add rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x1806299ae: add rax, qword ptr [rbp - 0x68]
    rax = v6691;

    // 0x1806299b5: add rax, r15
    rax = t170;

    // 0x1806299b8: add rax, r12
    rax = v6715;

    // 0x1806299bb: add rax, r11
    rax = v6723;

    // 0x1806299c8: add rcx, rax
    rcx = t171;

    // 0x1806299cb: add rcx, qword ptr [rbp - 0x40]
    rcx = t172;

    // 0x1806299cf: mov r12, r13
    r12 = v6459;

    // 0x1806299d9: pop rbp
    rbp = v2057;

    // 0x1803a726e: mov rsp, r12
    rsp = v6757;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5401;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5714;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6016;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6451;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6508;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6599;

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
    r10 = v6801;

    // 0x18014a178: mov rax, rcx
    rax = v6799;

    // 0x18014a185: mov rsi, rcx
    rsi = v6799;

    // 0x18014a188: imul rsi, r11
    rsi = t173;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6907;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t174;

    // 0x18014a193: mov rcx, rsi
    rcx = v6907;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t175;

    // 0x18014a19a: shr rdx, cl
    rdx = t176;

    // 0x18014a19d: xor rdx, rsi
    rdx = t177;

    // 0x18014a1a0: imul rdx, r11
    rdx = t178;

    // 0x18014a1a4: xor rdx, rax
    rdx = t179;

    // 0x18014a1b1: imul rax, rdx
    rax = t180;

    // 0x18014a1bf: xor rcx, rax
    rcx = t181;

    // 0x18014a1d1: imul rdx, rax
    rdx = t182;

    // 0x18014a1df: xor rsi, rdx
    rsi = t183;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6962;

    // 0x18014a1ea: mov rax, r11
    rax = v6992;

    // 0x18014a1ed: mul r10
    rax = t184;
    rdx = t185;

    // 0x18014a1f0: div r8
    rax = t186;
    rdx = t187;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee7f = t195;
    *(uint8_t*)0x7fff001fee7e = t196;
    *(uint8_t*)0x7fff001fee7d = t197;
    *(uint8_t*)0x7fff001fee7c = t198;
    *(uint8_t*)0x7fff001fee7b = t199;
    *(uint8_t*)0x7fff001fee7a = t200;
    *(uint8_t*)0x7fff001fee79 = t201;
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
    *(uint8_t*)0x7fff001fee27 = t202;
    *(uint8_t*)0x7fff001fee26 = t203;
    *(uint8_t*)0x7fff001fee25 = t204;
    *(uint8_t*)0x7fff001fee24 = t205;
    *(uint8_t*)0x7fff001fee23 = t206;
    *(uint8_t*)0x7fff001fee22 = t207;
    *(uint8_t*)0x7fff001fee21 = t208;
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
    *(uint8_t*)0x7fff001feebf = t209;
    *(uint8_t*)0x7fff001feebe = t210;
    *(uint8_t*)0x7fff001feebd = t211;
    *(uint8_t*)0x7fff001feebc = t212;
    *(uint8_t*)0x7fff001feebb = t213;
    *(uint8_t*)0x7fff001feeba = t214;
    *(uint8_t*)0x7fff001feeb9 = t215;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t216;
    *(uint8_t*)0x7fff001feec6 = t217;
    *(uint8_t*)0x7fff001feec5 = t218;
    *(uint8_t*)0x7fff001feec4 = t219;
    *(uint8_t*)0x7fff001feec3 = t220;
    *(uint8_t*)0x7fff001feec2 = t221;
    *(uint8_t*)0x7fff001feec1 = t222;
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
    *(uint8_t*)0x7fff001feee7 = t223;
    *(uint8_t*)0x7fff001feee6 = t224;
    *(uint8_t*)0x7fff001feee5 = t225;
    *(uint8_t*)0x7fff001feee4 = t226;
    *(uint8_t*)0x7fff001feee3 = t227;
    *(uint8_t*)0x7fff001feee2 = t228;
    *(uint8_t*)0x7fff001feee1 = t229;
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
    *(uint8_t*)0x7fff001feeff = t230;
    *(uint8_t*)0x7fff001feefe = t231;
    *(uint8_t*)0x7fff001feefd = t232;
    *(uint8_t*)0x7fff001feefc = t233;
    *(uint8_t*)0x7fff001feefb = t234;
    *(uint8_t*)0x7fff001feefa = t235;
    *(uint8_t*)0x7fff001feef9 = t236;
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
    *(uint8_t*)0x7fff001fef0f = t237;
    *(uint8_t*)0x7fff001fef0e = t238;
    *(uint8_t*)0x7fff001fef0d = t239;
    *(uint8_t*)0x7fff001fef0c = t240;
    *(uint8_t*)0x7fff001fef0b = t241;
    *(uint8_t*)0x7fff001fef0a = t242;
    *(uint8_t*)0x7fff001fef09 = t243;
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
    *(uint8_t*)0x7fff001fef37 = t244;
    *(uint8_t*)0x7fff001fef36 = t245;
    *(uint8_t*)0x7fff001fef35 = t246;
    *(uint8_t*)0x7fff001fef34 = t247;
    *(uint8_t*)0x7fff001fef33 = t248;
    *(uint8_t*)0x7fff001fef32 = t249;
    *(uint8_t*)0x7fff001fef31 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef7f = t258;
    *(uint8_t*)0x7fff001fef7e = t259;
    *(uint8_t*)0x7fff001fef7d = t260;
    *(uint8_t*)0x7fff001fef7c = t261;
    *(uint8_t*)0x7fff001fef7b = t262;
    *(uint8_t*)0x7fff001fef7a = t263;
    *(uint8_t*)0x7fff001fef79 = t264;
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
    *(uint8_t*)0x7fff001fefbf = t265;
    *(uint8_t*)0x7fff001fefbe = t266;
    *(uint8_t*)0x7fff001fefbd = t267;
    *(uint8_t*)0x7fff001fefbc = t268;
    *(uint8_t*)0x7fff001fefbb = t269;
    *(uint8_t*)0x7fff001fefba = t270;
    *(uint8_t*)0x7fff001fefb9 = t271;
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

    // 0x1803b1efd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810a0edd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810a0eee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180628d66: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180628d95: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7f12c208d5c3d0bb;

    // 0x180628da8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x7f12c208d5c3d0bc;

    // 0x180628dae: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x180628de7: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x37961a2e915a739a;

    // 0x180628e14: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2899;

    // 0x180628e24: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe019a87308377880;

    // 0x180628e51: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2970;

    // 0x180628e58: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x180628e96: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3102;

    // 0x180628f9a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xd2;
    *(uint8_t*)0x7fff001fed8e = 0xd7;
    *(uint8_t*)0x7fff001fed8d = 0xec;
    *(uint8_t*)0x7fff001fed8c = 0xfc;
    *(uint8_t*)0x7fff001fed8b = 0x85;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0x8e;
    *(uint64_t*)0x7fff001fed88 = v3396;

    // 0x180628fa9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3414;

    // 0x180628fc1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t272;
    *(uint8_t*)0x7fff001fedee = t273;
    *(uint8_t*)0x7fff001feded = t274;
    *(uint8_t*)0x7fff001fedec = t275;
    *(uint8_t*)0x7fff001fedeb = t276;
    *(uint8_t*)0x7fff001fedea = t277;
    *(uint8_t*)0x7fff001fede9 = t278;
    *(uint64_t*)0x7fff001fede8 = v3447;

    // 0x180628fd0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t279;
    *(uint8_t*)0x7fff001fede6 = t280;
    *(uint8_t*)0x7fff001fede5 = t281;
    *(uint8_t*)0x7fff001fede4 = t282;
    *(uint8_t*)0x7fff001fede3 = t283;
    *(uint8_t*)0x7fff001fede2 = t284;
    *(uint8_t*)0x7fff001fede1 = t285;
    *(uint64_t*)0x7fff001fede0 = v3468;

    // 0x180628fe1: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x3;
    *(uint8_t*)0x7fff001fed76 = 0xb8;
    *(uint8_t*)0x7fff001fed75 = 0x77;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x42;
    *(uint8_t*)0x7fff001fed72 = 0x43;
    *(uint8_t*)0x7fff001fed71 = 0xb9;
    *(uint64_t*)0x7fff001fed70 = v3489;

    // 0x180628fe8: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x180628fef: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3518;

    // 0x180628ffe: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t286;
    *(uint8_t*)0x7fff001fed6e = t287;
    *(uint8_t*)0x7fff001fed6d = t288;
    *(uint8_t*)0x7fff001fed6c = t289;
    *(uint8_t*)0x7fff001fed6b = t290;
    *(uint8_t*)0x7fff001fed6a = t291;
    *(uint8_t*)0x7fff001fed69 = t292;
    *(uint64_t*)0x7fff001fed68 = v3539;

    // 0x180629010: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t293;
    *(uint8_t*)0x7fff001fed96 = t294;
    *(uint8_t*)0x7fff001fed95 = t295;
    *(uint8_t*)0x7fff001fed94 = t296;
    *(uint8_t*)0x7fff001fed93 = t297;
    *(uint8_t*)0x7fff001fed92 = t298;
    *(uint8_t*)0x7fff001fed91 = t299;
    *(uint64_t*)0x7fff001fed90 = v3560;

    // 0x18062901f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t300;
    *(uint8_t*)0x7fff001fed66 = t301;
    *(uint8_t*)0x7fff001fed65 = t302;
    *(uint8_t*)0x7fff001fed64 = t303;
    *(uint8_t*)0x7fff001fed63 = t304;
    *(uint8_t*)0x7fff001fed62 = t305;
    *(uint8_t*)0x7fff001fed61 = t306;
    *(uint64_t*)0x7fff001fed60 = v3579;

    // 0x18062902a: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3598;

    // 0x180629031: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x25;
    *(uint8_t*)0x7fff001fed5e = 0x49;
    *(uint8_t*)0x7fff001fed5d = 0x5f;
    *(uint8_t*)0x7fff001fed5c = 0xc2;
    *(uint8_t*)0x7fff001fed5b = 0x3e;
    *(uint8_t*)0x7fff001fed5a = 0xa4;
    *(uint8_t*)0x7fff001fed59 = 0xce;
    *(uint64_t*)0x7fff001fed58 = v3613;

    // 0x18062908a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbd3799f83b19b873;

    // 0x180629097: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3731;

    // 0x180629143: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3934;

    // 0x180629162: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3970;

    // 0x18062919a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x74;
    *(uint8_t*)0x7fff001fed9e = 0xd8;
    *(uint8_t*)0x7fff001fed9d = 0xe2;
    *(uint8_t*)0x7fff001fed9c = 0xe7;
    *(uint8_t*)0x7fff001fed9b = 0xcd;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0x27;
    *(uint64_t*)0x7fff001fed98 = v4036;

    // 0x1806291a6: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t307;
    *(uint8_t*)0x7fff001feda6 = t308;
    *(uint8_t*)0x7fff001feda5 = t309;
    *(uint8_t*)0x7fff001feda4 = t310;
    *(uint8_t*)0x7fff001feda3 = t311;
    *(uint8_t*)0x7fff001feda2 = t312;
    *(uint8_t*)0x7fff001feda1 = t313;
    *(uint64_t*)0x7fff001feda0 = v4049;

    // 0x1806291ad: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1806291c9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t314;
    *(uint8_t*)0x7fff001fedd6 = t315;
    *(uint8_t*)0x7fff001fedd5 = t316;
    *(uint8_t*)0x7fff001fedd4 = t317;
    *(uint8_t*)0x7fff001fedd3 = t318;
    *(uint8_t*)0x7fff001fedd2 = t319;
    *(uint8_t*)0x7fff001fedd1 = t320;
    *(uint64_t*)0x7fff001fedd0 = v4077;

    // 0x1806291d5: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4090;

    // 0x1806291eb: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x1803209df = 0x0;
    *(uint8_t*)0x1803209de = 0x0;
    *(uint8_t*)0x1803209dd = 0x0;
    *(uint8_t*)0x1803209dc = 0x0;
    *(uint8_t*)0x1803209db = 0x0;
    *(uint8_t*)0x1803209da = 0x0;
    *(uint8_t*)0x1803209d9 = 0x0;
    *(uint64_t*)0x1803209d8 = v2849;

    // 0x180629208: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb5836e7b2cffdb3e;

    // 0x180629239: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4204;

    // 0x180629363: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4560;

    // 0x180629376: and ecx, r9d
    *(bytes<0>*)<sym> = t321;

    // 0x180629379: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t322;
    *(uint8_t*)0x7fff001fee2e = t323;
    *(uint8_t*)0x7fff001fee2d = t324;
    *(uint8_t*)0x7fff001fee2c = t325;
    *(uint8_t*)0x7fff001fee2b = t326;
    *(uint8_t*)0x7fff001fee2a = t327;
    *(uint8_t*)0x7fff001fee29 = t328;
    *(uint64_t*)0x7fff001fee28 = v4589;

    // 0x1806293ac: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v4658;

    // 0x1806294d3: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4998;

    // 0x1806294f3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5032;

    // 0x180629564: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t336;
    *(uint8_t*)0x7fff001fedf6 = t337;
    *(uint8_t*)0x7fff001fedf5 = t338;
    *(uint8_t*)0x7fff001fedf4 = t339;
    *(uint8_t*)0x7fff001fedf3 = t340;
    *(uint8_t*)0x7fff001fedf2 = t341;
    *(uint8_t*)0x7fff001fedf1 = t342;
    *(uint64_t*)0x7fff001fedf0 = v5182;

    // 0x1806295e9: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v5190;

    // 0x1806295ec: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t350;
    *(uint8_t*)0x7fff001fee7e = t351;
    *(uint8_t*)0x7fff001fee7d = t352;
    *(uint8_t*)0x7fff001fee7c = t353;
    *(uint8_t*)0x7fff001fee7b = t354;
    *(uint8_t*)0x7fff001fee7a = t355;
    *(uint8_t*)0x7fff001fee79 = t356;
    *(uint64_t*)0x7fff001fee78 = v5401;

    // 0x18062961b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x36;
    *(uint8_t*)0x7fff001fedfe = 0x94;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0xdf;
    *(uint8_t*)0x7fff001fedfb = 0xed;
    *(uint8_t*)0x7fff001fedfa = 0xcb;
    *(uint8_t*)0x7fff001fedf9 = 0xd9;
    *(uint64_t*)0x7fff001fedf8 = v5458;

    // 0x180629660: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0xd2;
    *(uint8_t*)0x7fff001fede5 = 0x23;
    *(uint8_t*)0x7fff001fede4 = 0x7;
    *(uint8_t*)0x7fff001fede3 = 0x3d;
    *(uint8_t*)0x7fff001fede2 = 0x6a;
    *(uint8_t*)0x7fff001fede1 = 0x61;
    *(uint64_t*)0x7fff001fede0 = v5537;

    // 0x1806296c7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t357;
    *(uint8_t*)0x7fff001feebe = t358;
    *(uint8_t*)0x7fff001feebd = t359;
    *(uint8_t*)0x7fff001feebc = t360;
    *(uint8_t*)0x7fff001feebb = t361;
    *(uint8_t*)0x7fff001feeba = t362;
    *(uint8_t*)0x7fff001feeb9 = t363;
    *(uint64_t*)0x7fff001feeb8 = v5714;

    // 0x1806296f6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xcf;
    *(uint8_t*)0x7fff001fedee = 0x46;
    *(uint8_t*)0x7fff001feded = 0xf9;
    *(uint8_t*)0x7fff001fedec = 0xf0;
    *(uint8_t*)0x7fff001fedeb = 0x61;
    *(uint8_t*)0x7fff001fedea = 0xe7;
    *(uint8_t*)0x7fff001fede9 = 0xa7;
    *(uint64_t*)0x7fff001fede8 = v5756;

    // 0x18062973f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x6d;
    *(uint8_t*)0x7fff001fedde = 0x4f;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0xf6;
    *(uint8_t*)0x7fff001feddb = 0xb3;
    *(uint8_t*)0x7fff001fedda = 0x2e;
    *(uint8_t*)0x7fff001fedd9 = 0x81;
    *(uint64_t*)0x7fff001fedd8 = v5843;

    // 0x18062979b: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t364;
    *(uint8_t*)0x7fff001feec6 = t365;
    *(uint8_t*)0x7fff001feec5 = t366;
    *(uint8_t*)0x7fff001feec4 = t367;
    *(uint8_t*)0x7fff001feec3 = t368;
    *(uint8_t*)0x7fff001feec2 = t369;
    *(uint8_t*)0x7fff001feec1 = t370;
    *(uint64_t*)0x7fff001feec0 = v6016;

    // 0x1806297a3: add qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t371;
    *(uint8_t*)0x7fff001fed96 = t372;
    *(uint8_t*)0x7fff001fed95 = t373;
    *(uint8_t*)0x7fff001fed94 = t374;
    *(uint8_t*)0x7fff001fed93 = t375;
    *(uint8_t*)0x7fff001fed92 = t376;
    *(uint8_t*)0x7fff001fed91 = t377;
    *(uint64_t*)0x7fff001fed90 = t156;

    // 0x1806297de: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6097;

    // 0x180629815: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6180;

    // 0x18062982e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xab;
    *(uint8_t*)0x7fff001fee06 = 0x19;
    *(uint8_t*)0x7fff001fee05 = 0x1b;
    *(uint8_t*)0x7fff001fee04 = 0x29;
    *(uint8_t*)0x7fff001fee03 = 0x74;
    *(uint8_t*)0x7fff001fee02 = 0x3b;
    *(uint8_t*)0x7fff001fee01 = 0xa7;
    *(uint64_t*)0x7fff001fee00 = v6207;

    // 0x180629846: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6240;

    // 0x1806298ea: mov qword ptr [r13 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t378;
    *(uint8_t*)0x7fff001feee6 = t379;
    *(uint8_t*)0x7fff001feee5 = t380;
    *(uint8_t*)0x7fff001feee4 = t381;
    *(uint8_t*)0x7fff001feee3 = t382;
    *(uint8_t*)0x7fff001feee2 = t383;
    *(uint8_t*)0x7fff001feee1 = t384;
    *(uint64_t*)0x7fff001feee0 = v6451;

    // 0x18062990c: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t385;
    *(uint8_t*)0x7fff001fef0e = t386;
    *(uint8_t*)0x7fff001fef0d = t387;
    *(uint8_t*)0x7fff001fef0c = t388;
    *(uint8_t*)0x7fff001fef0b = t389;
    *(uint8_t*)0x7fff001fef0a = t390;
    *(uint8_t*)0x7fff001fef09 = t391;
    *(uint64_t*)0x7fff001fef08 = v6508;

    // 0x180629958: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t392;
    *(uint8_t*)0x7fff001fef36 = t393;
    *(uint8_t*)0x7fff001fef35 = t394;
    *(uint8_t*)0x7fff001fef34 = t395;
    *(uint8_t*)0x7fff001fef33 = t396;
    *(uint8_t*)0x7fff001fef32 = t397;
    *(uint8_t*)0x7fff001fef31 = t398;
    *(uint64_t*)0x7fff001fef30 = v6599;

    // 0x18062999c: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t399;
    *(uint8_t*)0x7fff001fefde = t400;
    *(uint8_t*)0x7fff001fefdd = t401;
    *(uint8_t*)0x7fff001fefdc = t402;
    *(uint8_t*)0x7fff001fefdb = t403;
    *(uint8_t*)0x7fff001fefda = t404;
    *(uint8_t*)0x7fff001fefd9 = t405;
    *(uint64_t*)0x7fff001fefd8 = v6664;

    // 0x1803a7271: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7276;

    // 0x1803a727e: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1803a7283;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t406;
    *(uint8_t*)0x7fff001feff6 = t407;
    *(uint8_t*)0x7fff001feff5 = t408;
    *(uint8_t*)0x7fff001feff4 = t409;
    *(uint8_t*)0x7fff001feff3 = t410;
    *(uint8_t*)0x7fff001feff2 = t411;
    *(uint8_t*)0x7fff001feff1 = t412;
    *(uint64_t*)0x7fff001feff0 = v6827;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t413;
    *(uint8_t*)0x7fff001fefee = t414;
    *(uint8_t*)0x7fff001fefed = t415;
    *(uint8_t*)0x7fff001fefec = t416;
    *(uint8_t*)0x7fff001fefeb = t417;
    *(uint8_t*)0x7fff001fefea = t418;
    *(uint8_t*)0x7fff001fefe9 = t419;
    *(uint64_t*)0x7fff001fefe8 = v6785;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t420;
    *(uint8_t*)0x7fff001fefe6 = t421;
    *(uint8_t*)0x7fff001fefe5 = t422;
    *(uint8_t*)0x7fff001fefe4 = t423;
    *(uint8_t*)0x7fff001fefe3 = t424;
    *(uint8_t*)0x7fff001fefe2 = t425;
    *(uint8_t*)0x7fff001fefe1 = t426;
    *(uint64_t*)0x7fff001fefe0 = v6819;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6813;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t427;
```
