# Devirtualized pseudocode — chain driver_1403987b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403987b5` |
| seed | `0x3caf9fbb130fbbc9` |
| insns_emulated | `10000` |
| expected_insns | `938` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c900e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 18988 |
| stmts after lifting | 19884 |
| constant-only writes before fold | 19145 |
| constant-only writes after fold  | 19145 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 18602 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c900e5
```

## CSE common sub-expressions

```
    t1 = (v4493 ^ v4489)
    t2 = (v4495 * v4489)
    t3 = (v4506 >> 0x3c)
    t4 = (v4515 >> 0x20)
    t5 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
    t6 = (v4524 ^ v4502)
    t7 = (v4540 ^ v4538)
    t8 = (v4542 * v4538)
    t9 = (v4553 >> 0x3c)
   t10 = (v4562 >> 0x20)
   t11 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t12 = (v4531 * v4489)
   t13 = (v4571 ^ v4549)
   t14 = (v4582 * v4538)
   t15 = (v4578 ^ v4589)
   t16 = (v4602 ^ v4600)
   t17 = (v4604 * v4600)
   t18 = (v4615 >> 0x3c)
   t19 = (v4624 >> 0x20)
   t20 = (v4626 >> (zext<64>(extract<7:0>(v4617)) & 0x3f))
   t21 = (v4640 + v4593)
   t22 = (v4633 ^ v4611)
   t23 = (v4650 * v4600)
   t24 = (v4657 ^ v4589)
   t25 = (v4668 ^ v4661)
   t26 = (v4679 ^ v4677)
   t27 = (v4681 * v4677)
   t28 = (v4692 >> 0x3c)
   t29 = (v4701 >> 0x20)
   t30 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t31 = (v4710 ^ v4688)
   t32 = (v4717 * v4677)
   t33 = (v4724 ^ v4589)
   t34 = (v4735 ^ v4728)
   t35 = (v4737 | v4670)
   t36 = concat(0x0, ((v4756 == 1) ? 0x1 : 0x0))
   t37 = (v4762 ^ v4760)
   t38 = (v4764 * v4760)
   t39 = (v4775 >> 0x3c)
   t40 = (v4784 >> 0x20)
   t41 = (v4786 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
   t42 = (v4793 ^ v4771)
   t43 = (v4800 * v4760)
   t44 = (v4807 ^ v4589)
   t45 = concat(0x0, ((v4826 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4832)
   t47 = (v4642 * v4840)
   t48 = (v5068 - v5040)
   t49 = concat(extract<63:8>(v4840), 0x0)
   t50 = (v5078 + v5040)
   t51 = (v5260 - v5267)
   t52 = (v5283 + v5275)
   t53 = (v5579 - v5297)
   t54 = (v5581 + 0x1ba39)
   t55 = (v5735 - v5297)
   t56 = (v5753 + v5745)
   t57 = (v5767 ^ v5763)
   t58 = (v5769 * v5763)
   t59 = (v5780 >> 0x3c)
   t60 = (v5789 >> 0x20)
   t61 = (v5791 >> (zext<64>(extract<7:0>(v5782)) & 0x3f))
   t62 = (v5807 ^ v5805)
   t63 = (v5809 * v5805)
   t64 = (v5820 >> 0x3c)
   t65 = (v5829 >> 0x20)
   t66 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t67 = (v5798 ^ v5776)
   t68 = (v5845 * v5763)
   t69 = (v5838 ^ v5816)
   t70 = (v5856 * v5805)
   t71 = (v5863 ^ v5852)
   t72 = (v5874 ^ v5867)
   t73 = (v5885 ^ v5883)
   t74 = (v5887 * v5883)
   t75 = (v5898 >> 0x3c)
   t76 = (v5907 >> 0x20)
   t77 = (v5909 >> (zext<64>(extract<7:0>(v5900)) & 0x3f))
   t78 = (v5916 ^ v5894)
   t79 = (v5923 * v5883)
   t80 = (v5930 ^ v5852)
   t81 = (v5941 ^ v5934)
   t82 = (v5952 ^ v5950)
   t83 = (v5954 * v5950)
   t84 = (v5965 >> 0x3c)
   t85 = (v5974 >> 0x20)
   t86 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
   t87 = (v5943 | v5876)
   t88 = (v5983 ^ v5961)
   t89 = (v5997 * v5950)
   t90 = (v6004 ^ v5852)
   t91 = (v6015 ^ v6008)
   t92 = (v6049 - v6030)
   t93 = (v6030 + v2792)
   t94 = (v6017 | v5990)
   t95 = concat(0x0, ((v6093 == 1) ? 0x1 : 0x0))
   t96 = (v6101 ^ v6099)
   t97 = (v6103 * v6099)
   t98 = (v6114 >> 0x3c)
   t99 = (v6123 >> 0x20)
  t100 = (v6125 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
  t101 = (v6132 ^ v6110)
  t102 = (v6146 * v6099)
  t103 = (v6153 ^ v5852)
  t104 = (v6157 - v5297)
  t105 = (v6207 + v6199)
  t106 = (v6251 - v6253)
  t107 = -(v6253)
  t108 = (v6482 * v6484)
  t109 = (v6490 | v5050)
  t110 = (v6499 * v6484)
  t111 = (v6512 * v6510)
  t112 = (v6514 + v6486)
  t113 = (v6506 * v6480)
  t114 = (v6539 * v6484)
  t115 = (v6541 + v6526)
  t116 = (v6510 * v6484)
  t117 = (v6557 + v6526)
  t118 = (v6597 * v6484)
  t119 = zext<?>(v6603)
  t120 = zext<?>(v6608)
  t121 = zext<?>(v6616)
  t122 = zext<?>(v6625)
  t123 = zext<?>(v6630)
  t124 = (v6639 >> 0x1e)
  t125 = (v6648 >> 0x1e)
  t126 = zext<?>(v6657)
  t127 = zext<?>(v6667)
  t128 = zext<?>(v6670)
  t129 = zext<?>(v6678)
  t130 = zext<?>(v6686)
  t131 = (v6694 >> 0x1f)
  t132 = (v6703 >> 0x1f)
  t133 = zext<?>(v6712)
  t134 = zext<?>(v6715)
  t135 = concat(0x0, (((~(v6732) & ~(v6736)) == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((~(v6749) & ~(v6753)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6757)
  t138 = zext<?>(v6768)
  t139 = zext<?>(v6776)
  t140 = zext<?>(v6785)
  t141 = zext<?>(v6794)
  t142 = (v6786 << 0x1f)
  t143 = (v6687 | v6802)
  t144 = (v6606 >> 0x3d)
  t145 = (v6599 >> 0x3d)
  t146 = zext<?>(v6834)
  t147 = (v6816 >> 0x3e)
  t148 = (v6825 >> 0x3e)
  t149 = concat(extract<63:8>(v6827), (((~(v6858) & ~(v6862)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6866)
  t151 = concat(extract<63:8>(v6716), ((v6880 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, ((((~(v6732) & ~(v6736)) == 1) ? 0x1 : 0x0) & ((v6880 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (((((~(v6732) & ~(v6736)) == 1) ? 0x1 : 0x0) & ((v6880 == 1) ? 0x1 : 0x0)) | (((~(v6858) & ~(v6862)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0xb473ee7ac7c8ba, (((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6960)
  t156 = zext<?>(v6969)
  t157 = concat(extract<63:8>(v6827), ((v6983 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v6749) & ~(v6753)) == 1) ? 0x1 : 0x0) & ((v6983 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v6749) & ~(v6753)) == 1) ? 0x1 : 0x0) & ((v6983 == 1) ? 0x1 : 0x0)) | (((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((((((~(v6749) & ~(v6753)) == 1) ? 0x1 : 0x0) & ((v6983 == 1) ? 0x1 : 0x0)) | (((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6834)))
  t161 = concat(extract<63:8>(v6849), (extract<7:0>(v6849) + extract<7:0>(v6842)))
  t162 = concat(extract<63:8>(v6849), ((extract<7:0>(v6849) + extract<7:0>(v6842)) + (((((~(v6732) & ~(v6736)) == 1) ? 0x1 : 0x0) & ((v6880 == 1) ? 0x1 : 0x0)) | (((~(v6858) & ~(v6862)) == 1) ? 0x1 : 0x0))))
  t163 = concat(extract<63:8>(v6849), (((extract<7:0>(v6849) + extract<7:0>(v6842)) + (((((~(v6732) & ~(v6736)) == 1) ? 0x1 : 0x0) & ((v6880 == 1) ? 0x1 : 0x0)) | (((~(v6858) & ~(v6862)) == 1) ? 0x1 : 0x0))) - ((((((~(v6749) & ~(v6753)) == 1) ? 0x1 : 0x0) & ((v6983 == 1) ? 0x1 : 0x0)) | (((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6834))))
  t164 = (v7033 & v6809)
  t165 = zext<?>(v7043)
  t166 = (v7044 << 0x3e)
  t167 = (v7035 | v7046)
  t168 = (v7076 - v7053)
  t169 = (v7086 + v7053)
  t170 = (v7195 + v6157)
  t171 = (v7250 * v7254)
  t172 = (v7260 + v7256)
  t173 = (v7256 - v7270)
  t174 = (v7282 + v7274)
  t175 = (v7252 * v7296)
  t176 = (v7296 + v7302)
  t177 = (v7330 + v7322)
  t178 = (v7354 + v7352)
  t179 = (v7298 + v7211)
  t180 = (v7368 + v7270)
  t181 = (v7408 + v6232)
  t182 = (v7221 + v7416)
  t183 = (v7424 + 0x7575)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2055)
  t234 = extract<55:48>(v2055)
  t235 = extract<47:40>(v2055)
  t236 = extract<39:32>(v2055)
  t237 = extract<31:24>(v2055)
  t238 = extract<23:16>(v2055)
  t239 = extract<15:8>(v2055)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2403)
  t248 = extract<55:48>(v2403)
  t249 = extract<47:40>(v2403)
  t250 = extract<39:32>(v2403)
  t251 = extract<31:24>(v2403)
  t252 = extract<23:16>(v2403)
  t253 = extract<15:8>(v2403)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2805)
  t269 = extract<55:48>(v2805)
  t270 = extract<47:40>(v2805)
  t271 = extract<39:32>(v2805)
  t272 = extract<31:24>(v2805)
  t273 = extract<23:16>(v2805)
  t274 = extract<15:8>(v2805)
  t275 = extract<63:56>(v2818)
  t276 = extract<55:48>(v2818)
  t277 = extract<47:40>(v2818)
  t278 = extract<39:32>(v2818)
  t279 = extract<31:24>(v2818)
  t280 = extract<23:16>(v2818)
  t281 = extract<15:8>(v2818)
  t282 = extract<63:56>(v2981)
  t283 = extract<55:48>(v2981)
  t284 = extract<47:40>(v2981)
  t285 = extract<39:32>(v2981)
  t286 = extract<31:24>(v2981)
  t287 = extract<23:16>(v2981)
  t288 = extract<15:8>(v2981)
  t289 = extract<63:56>(v3036)
  t290 = extract<55:48>(v3036)
  t291 = extract<47:40>(v3036)
  t292 = extract<39:32>(v3036)
  t293 = extract<31:24>(v3036)
  t294 = extract<23:16>(v3036)
  t295 = extract<15:8>(v3036)
  t296 = extract<63:56>(v3049)
  t297 = extract<55:48>(v3049)
  t298 = extract<47:40>(v3049)
  t299 = extract<39:32>(v3049)
  t300 = extract<31:24>(v3049)
  t301 = extract<23:16>(v3049)
  t302 = extract<15:8>(v3049)
  t303 = (v4811 - v4818)
  t304 = (extract<31:0>(v4830) & extract<31:0>(v4758))
  t305 = extract<63:56>(v4833)
  t306 = extract<55:48>(v4833)
  t307 = extract<47:40>(v4833)
  t308 = extract<39:32>(v4833)
  t309 = extract<31:24>(v4832)
  t310 = extract<23:16>(v4832)
  t311 = extract<15:8>(v4832)
  t312 = extract<63:56>(v6157)
  t313 = extract<55:48>(v6157)
  t314 = extract<47:40>(v6157)
  t315 = extract<39:32>(v6157)
  t316 = extract<31:24>(v6157)
  t317 = extract<23:16>(v6157)
  t318 = extract<15:8>(v6157)
  t319 = extract<63:56>(v6232)
  t320 = extract<55:48>(v6232)
  t321 = extract<47:40>(v6232)
  t322 = extract<39:32>(v6232)
  t323 = extract<31:24>(v6232)
  t324 = extract<23:16>(v6232)
  t325 = extract<15:8>(v6232)
  t326 = extract<63:56>(v6374)
  t327 = extract<55:48>(v6374)
  t328 = extract<47:40>(v6374)
  t329 = extract<39:32>(v6374)
  t330 = extract<31:24>(v6374)
  t331 = extract<23:16>(v6374)
  t332 = extract<15:8>(v6374)
  t333 = extract<31:0>(v6599)
  t334 = (v6603 & extract<31:0>(v6606))
  t335 = (v6608 + v6608)
  t336 = extract<31:0>((v6599 + v6606))
  t337 = (v6625 - v6616)
  t338 = (extract<31:0>(v6641) & extract<31:0>(v6650))
  t339 = extract<31:0>(v6606)
  t340 = (v6667 & 0x7fffffff)
  t341 = (v6625 & 0x7fffffff)
  t342 = (v6630 & 0x7fffffff)
  t343 = extract<31:0>((v6705 + v6696))
  t344 = (extract<31:0>(v6696) & 0x7fffffff)
  t345 = (v6670 - v6678)
  t346 = (v6686 - v6678)
  t347 = (v6712 + extract<31:0>(v6738))
  t348 = (v6757 & 0x7fffffff)
  t349 = (v6757 - v6657)
  t350 = (v6776 - extract<31:0>(v6755))
  t351 = (0x7fffffff & v6785)
  t352 = (extract<31:0>(v6818) & extract<31:0>(v6827))
  t353 = (v6715 - v6768)
  t354 = (extract<31:0>(v6705) + extract<31:0>(v6738))
  t355 = (v6866 & 0x7fffffff)
  t356 = (v6794 - v6768)
  t357 = extract<63:56>(v6908)
  t358 = extract<55:48>(v6908)
  t359 = extract<47:40>(v6908)
  t360 = extract<39:32>(v6908)
  t361 = extract<31:24>(v6908)
  t362 = extract<23:16>(v6908)
  t363 = extract<15:8>(v6908)
  t364 = extract<63:56>(v6921)
  t365 = extract<55:48>(v6921)
  t366 = extract<47:40>(v6921)
  t367 = extract<39:32>(v6921)
  t368 = extract<31:24>(v6921)
  t369 = extract<23:16>(v6921)
  t370 = extract<15:8>(v6921)
  t371 = extract<63:56>(v6589)
  t372 = extract<55:48>(v6589)
  t373 = extract<47:40>(v6589)
  t374 = extract<39:32>(v6589)
  t375 = extract<31:24>(v6589)
  t376 = extract<23:16>(v6589)
  t377 = extract<15:8>(v6589)
  t378 = (v6657 + extract<31:0>(v6755))
  t379 = -(v6960)
  t380 = (v6969 & 0x7fffffff)
  t381 = (((extract<7:0>(v6849) + extract<7:0>(v6842)) + (((((~(v6732) & ~(v6736)) == 1) ? 0x1 : 0x0) & ((v6880 == 1) ? 0x1 : 0x0)) | (((~(v6858) & ~(v6862)) == 1) ? 0x1 : 0x0))) - ((((((~(v6749) & ~(v6753)) == 1) ? 0x1 : 0x0) & ((v6983 == 1) ? 0x1 : 0x0)) | (((~(v6900) & ~(v6904)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6834)))
  t382 = zext<?>(v7042)
  t383 = extract<63:56>(v7090)
  t384 = extract<55:48>(v7090)
  t385 = extract<47:40>(v7090)
  t386 = extract<39:32>(v7090)
  t387 = extract<31:24>(v7090)
  t388 = extract<23:16>(v7090)
  t389 = extract<15:8>(v7090)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142695ebc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414bac4a: mov rbp, rsp
    rbp = v2770;

    // 0x1414bac54: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414bac5f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414bac68: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1414bac74: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1414bac9b: mov r10, rdx
    r10 = v2859;

    // 0x1414baca2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1414bacd2: mov r8, rdx
    r8 = v2923;

    // 0x1414bace6: mov rdx, r14
    rdx = v2940;

    // 0x1414bacf9: mov rdx, r8
    rdx = v2925;

    // 0x1414bacfc: or rdx, r10
    rdx = v2968;

    // 0x1414bacff: imul rsi, rdx
    rsi = v2960;

    // 0x1414bad03: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1414bad19: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1414bad21: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1414bad2d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1414bad3c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1414bad66: mov r10, rcx
    r10 = v3068;

    // 0x1414bad99: mov rsi, rdx
    rsi = v3135;

    // 0x1414badb1: mov r13, r8
    r13 = v3021;

    // 0x1414badf2: mov rdx, rax
    rdx = v3064;

    // 0x1414badf5: mov rbx, rax
    rbx = v3064;

    // 0x1414badf8: xor rbx, r11
    rbx = v3241;

    // 0x1414badff: mov rcx, rbx
    rcx = v3254;

    // 0x1414bae06: mov r9, rbx
    r9 = v3254;

    // 0x1414bae2e: mov r11, rax
    r11 = v3064;

    // 0x1414bae31: xor r11, r10
    r11 = v3304;

    // 0x1414bae38: mov rcx, r11
    rcx = v3315;

    // 0x1414bae3f: mov rbx, r11
    rbx = v3315;

    // 0x1414bae50: imul r15, rsi
    r15 = v3198;

    // 0x1414bae73: mov r10, rdx
    r10 = v3243;

    // 0x1414bae7a: xor r10, r9
    r10 = v3385;

    // 0x1414bae81: mov rcx, r10
    rcx = v3407;

    // 0x1414bae88: mov r11, r10
    r11 = v3407;

    // 0x1414baebe: xor rdx, rsi
    rdx = v3484;

    // 0x1414baec5: mov rcx, rdx
    rcx = v3493;

    // 0x1414baecc: mov r11, rdx
    r11 = v3493;

    // 0x1414baf04: imul rcx, r8
    rcx = v3285;

    // 0x1414baf0b: mov rax, qword ptr [rbp - 0x10]
    rax = v3068;

    // 0x1414baf30: sub r14, rsi
    r14 = v3644;

    // 0x1414baf44: add r15, rsi
    r15 = v3670;

    // 0x1414baf4c: add r15, rcx
    r15 = v3678;

    // 0x1414baf53: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3023;

    // 0x1414baf57: mov rcx, rsi
    rcx = v3709;

    // 0x1414baf68: mov rax, rcx
    rax = v3713;

    // 0x1414baf6e: mov rdi, rax
    rdi = v3724;

    // 0x1414baf78: add rcx, rdx
    rcx = v3725;

    // 0x1414baf97: mov rax, rsi
    rax = v3709;

    // 0x1414bafaa: mov r15, rdx
    r15 = v3777;

    // 0x1414bafad: mov rsi, rax
    rsi = v3776;

    // 0x1414bafb0: add rsi, rdi
    rsi = v3729;

    // 0x1414bafdd: mov rax, rsi
    rax = v3785;

    // 0x1414bafe4: mov r8, rsi
    r8 = v3785;

    // 0x1414bb02c: mov r9, rsi
    r9 = v3785;

    // 0x1414bb042: mov r11, rsi
    r11 = v3785;

    // 0x1414bb0be: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x1414bb10d: btr r10, 0x3f
    r10 = v4201;

    // 0x1414bb11c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3745;

    // 0x1414bb130: mov r12, qword ptr [rbp - 0x30]
    r12 = v3135;

    // 0x1414bb134: imul rcx, r12
    rcx = v4398;

    // 0x1414bb145: mov r11, rdi
    r11 = v4222;

    // 0x1414bb16f: mov r15, qword ptr [rbp - 0x18]
    r15 = v2893;

    // 0x1414bb177: add rax, rdx
    rax = v4467;

    // 0x1414bb184: mov r14, qword ptr [rbp - 0x80]
    r14 = v2981;

    // 0x1414bb188: mov rsi, r14
    rsi = v4491;

    // 0x1414bb18b: xor rsi, rdx
    rsi = t1;

    // 0x1414bb18e: imul rsi, rdx
    rsi = t2;

    // 0x1414bb192: mov rcx, rsi
    rcx = v4502;

    // 0x1414bb195: shr rcx, 0x3c
    rcx = t3;

    // 0x1414bb199: mov rdi, rsi
    rdi = v4502;

    // 0x1414bb19c: shr rdi, 0x20
    rdi = t4;

    // 0x1414bb1a0: shr rdi, cl
    rdi = t5;

    // 0x1414bb1a3: xor rdi, rsi
    rdi = t6;

    // 0x1414bb1b0: mov r9, r14
    r9 = v4491;

    // 0x1414bb1b3: xor r9, r8
    r9 = t7;

    // 0x1414bb1b6: imul r9, r8
    r9 = t8;

    // 0x1414bb1ba: mov rcx, r9
    rcx = v4549;

    // 0x1414bb1bd: shr rcx, 0x3c
    rcx = t9;

    // 0x1414bb1c1: mov rsi, r9
    rsi = v4549;

    // 0x1414bb1c4: shr rsi, 0x20
    rsi = t10;

    // 0x1414bb1c8: shr rsi, cl
    rsi = t11;

    // 0x1414bb1cb: imul rdi, rdx
    rdi = t12;

    // 0x1414bb1cf: xor rsi, r9
    rsi = t13;

    // 0x1414bb1d2: imul rsi, r8
    rsi = t14;

    // 0x1414bb1d6: xor rdi, rsi
    rdi = t15;

    // 0x1414bb1e3: mov r9, r14
    r9 = v4491;

    // 0x1414bb1e6: xor r9, r8
    r9 = t16;

    // 0x1414bb1e9: imul r9, r8
    r9 = t17;

    // 0x1414bb1ed: mov rcx, r9
    rcx = v4611;

    // 0x1414bb1f0: shr rcx, 0x3c
    rcx = t18;

    // 0x1414bb1f4: mov r10, r9
    r10 = v4611;

    // 0x1414bb1f7: shr r10, 0x20
    r10 = t19;

    // 0x1414bb1fb: shr r10, cl
    r10 = t20;

    // 0x1414bb208: add rdx, rdi
    rdx = t21;

    // 0x1414bb20b: xor r10, r9
    r10 = t22;

    // 0x1414bb20e: imul r10, r8
    r10 = t23;

    // 0x1414bb212: xor r10, rsi
    r10 = t24;

    // 0x1414bb21f: xor r8, r10
    r8 = t25;

    // 0x1414bb22c: mov r9, r14
    r9 = v4491;

    // 0x1414bb22f: xor r9, rdi
    r9 = t26;

    // 0x1414bb232: imul r9, rdi
    r9 = t27;

    // 0x1414bb236: mov rcx, r9
    rcx = v4688;

    // 0x1414bb239: shr rcx, 0x3c
    rcx = t28;

    // 0x1414bb23d: mov r10, r9
    r10 = v4688;

    // 0x1414bb240: shr r10, 0x20
    r10 = t29;

    // 0x1414bb244: shr r10, cl
    r10 = t30;

    // 0x1414bb247: xor r10, r9
    r10 = t31;

    // 0x1414bb24a: imul r10, rdi
    r10 = t32;

    // 0x1414bb24e: xor r10, rsi
    r10 = t33;

    // 0x1414bb25b: xor rcx, r10
    rcx = t34;

    // 0x1414bb260: or rcx, r8
    rcx = t35;

    // 0x1414bb263: sete dil
    rdi = t36;

    // 0x1414bb271: mov r9, r14
    r9 = v4491;

    // 0x1414bb274: xor r9, r8
    r9 = t37;

    // 0x1414bb277: imul r9, r8
    r9 = t38;

    // 0x1414bb27b: mov rcx, r9
    rcx = v4771;

    // 0x1414bb27e: shr rcx, 0x3c
    rcx = t39;

    // 0x1414bb282: mov r10, r9
    r10 = v4771;

    // 0x1414bb285: shr r10, 0x20
    r10 = t40;

    // 0x1414bb289: shr r10, cl
    r10 = t41;

    // 0x1414bb28c: xor r10, r9
    r10 = t42;

    // 0x1414bb28f: imul r10, r8
    r10 = t43;

    // 0x1414bb293: xor r10, rsi
    r10 = t44;

    // 0x1414bb2a8: sete cl
    rcx = t45;

    // 0x1414bb2ab: and ecx, edi
    rcx = t46;

    // 0x1414bb2ad: mov rbx, rcx
    rbx = v4833;

    // 0x1414bb2be: mov r14, qword ptr [rbp - 0x28]
    r14 = v3023;

    // 0x1414bb2c2: mov rsi, r14
    rsi = v4855;

    // 0x1414bb2c5: xor rsi, r8
    rsi = v4853;

    // 0x1414bb2cc: mov rcx, rsi
    rcx = v4866;

    // 0x1414bb2d3: mov rdi, rsi
    rdi = v4866;

    // 0x1414bb2ea: mov r10, r14
    r10 = v4855;

    // 0x1414bb2ed: xor r10, r9
    r10 = v4902;

    // 0x1414bb2f4: mov rcx, r10
    rcx = v4913;

    // 0x1414bb2fb: mov rsi, r10
    rsi = v4913;

    // 0x1414bb302: shr rsi, cl
    rsi = v4928;

    // 0x1414bb31d: mov r9, r14
    r9 = v4855;

    // 0x1414bb320: xor r9, r8
    r9 = v4964;

    // 0x1414bb327: mov rcx, r9
    rcx = v4975;

    // 0x1414bb32e: mov r10, r9
    r10 = v4975;

    // 0x1414bb35c: imul rdx, rbx
    rdx = t47;

    // 0x1414bb363: mov r13, r11
    r13 = v4421;

    // 0x1414bb366: mov r11, r12
    r11 = v4406;

    // 0x1414bb37a: sub r9, rdx
    r9 = t48;

    // 0x1414bb37d: imul r9, r8
    r9 = v5070;

    // 0x1414bb384: sete bl
    rbx = t49;

    // 0x1414bb391: mov r8, r14
    r8 = v4855;

    // 0x1414bb394: xor r8, rdi
    r8 = v5091;

    // 0x1414bb39b: mov rcx, r8
    rcx = v5102;

    // 0x1414bb3a2: mov r10, r8
    r10 = v5102;

    // 0x1414bb3b6: mov r12, qword ptr [rbp - 0x38]
    r12 = v3690;

    // 0x1414bb3c5: mov rdi, r11
    rdi = v5048;

    // 0x1414bb3e9: mov r10, rcx
    r10 = v5189;

    // 0x1414bb3fa: mov rdi, r14
    rdi = v4855;

    // 0x1414bb3fd: xor rdi, rax
    rdi = v5209;

    // 0x1414bb404: mov rcx, rdi
    rcx = v5220;

    // 0x1414bb40b: mov r8, rdi
    r8 = v5220;

    // 0x1414bb41f: add r9, rdx
    r9 = t50;

    // 0x1414bb422: sub r8, r9
    r8 = t51;

    // 0x1414bb42f: add rdi, r8
    rdi = t52;

    // 0x1414bb436: add rdi, r9
    rdi = v5267;

    // 0x1414bb443: mov r12, qword ptr [rbp - 0x40]
    r12 = v3243;

    // 0x1414bb447: mov r8, r12
    r8 = v5307;

    // 0x1414bb44a: xor r8, rdx
    r8 = v5305;

    // 0x1414bb451: mov rcx, r8
    rcx = v5318;

    // 0x1414bb458: mov rsi, r8
    rsi = v5318;

    // 0x1414bb46c: mov r10, r12
    r10 = v5307;

    // 0x1414bb46f: xor r10, r9
    r10 = v5347;

    // 0x1414bb476: mov rcx, r10
    rcx = v5358;

    // 0x1414bb47d: mov rax, r10
    rax = v5358;

    // 0x1414bb4af: mov r8, r12
    r8 = v5307;

    // 0x1414bb4b2: xor r8, rsi
    r8 = v5425;

    // 0x1414bb4b9: mov rcx, r8
    rcx = v5436;

    // 0x1414bb4c0: mov r9, r8
    r9 = v5436;

    // 0x1414bb4eb: mov r9, r12
    r9 = v5307;

    // 0x1414bb4ee: xor r9, r8
    r9 = v5492;

    // 0x1414bb4f5: mov rcx, r9
    rcx = v5503;

    // 0x1414bb4fc: mov r10, r9
    r10 = v5503;

    // 0x1414bb520: mov rdx, r15
    rdx = v4475;

    // 0x1414bb528: mov r14, r13
    r14 = v5046;

    // 0x1414bb535: sub r13, rdi
    r13 = t53;

    // 0x1414bb538: add r13, 0x1ba39
    r13 = t54;

    // 0x1414bb552: mov rax, r15
    rax = v4475;

    // 0x1414bb55d: mov rbx, rcx
    rbx = v5646;

    // 0x1414bb56e: mov rdx, r12
    rdx = v5307;

    // 0x1414bb571: xor rdx, rax
    rdx = v5666;

    // 0x1414bb578: mov rcx, rdx
    rcx = v5677;

    // 0x1414bb57f: mov rsi, rdx
    rsi = v5677;

    // 0x1414bb598: mov rax, rsi
    rax = v5717;

    // 0x1414bb59b: sub rax, rdi
    rax = t55;

    // 0x1414bb59e: sub rax, r13
    rax = v5737;

    // 0x1414bb5ab: add r12, rax
    r12 = t56;

    // 0x1414bb5b8: mov r15, qword ptr [rbp - 0x70]
    r15 = v2805;

    // 0x1414bb5bc: mov r8, r15
    r8 = v5765;

    // 0x1414bb5bf: xor r8, rsi
    r8 = t57;

    // 0x1414bb5c2: imul r8, rsi
    r8 = t58;

    // 0x1414bb5c6: mov rcx, r8
    rcx = v5776;

    // 0x1414bb5c9: shr rcx, 0x3c
    rcx = t59;

    // 0x1414bb5cd: mov rdx, r8
    rdx = v5776;

    // 0x1414bb5d0: shr rdx, 0x20
    rdx = t60;

    // 0x1414bb5d4: shr rdx, cl
    rdx = t61;

    // 0x1414bb5e1: mov r10, r15
    r10 = v5765;

    // 0x1414bb5e4: xor r10, r9
    r10 = t62;

    // 0x1414bb5e7: imul r10, r9
    r10 = t63;

    // 0x1414bb5eb: mov rcx, r10
    rcx = v5816;

    // 0x1414bb5ee: shr rcx, 0x3c
    rcx = t64;

    // 0x1414bb5f2: mov r11, r10
    r11 = v5816;

    // 0x1414bb5f5: shr r11, 0x20
    r11 = t65;

    // 0x1414bb5f9: shr r11, cl
    r11 = t66;

    // 0x1414bb5fc: xor rdx, r8
    rdx = t67;

    // 0x1414bb5ff: imul rdx, rsi
    rdx = t68;

    // 0x1414bb603: xor r11, r10
    r11 = t69;

    // 0x1414bb606: imul r11, r9
    r11 = t70;

    // 0x1414bb60a: xor r11, rdx
    r11 = t71;

    // 0x1414bb617: xor rsi, r11
    rsi = t72;

    // 0x1414bb624: mov r9, r15
    r9 = v5765;

    // 0x1414bb627: xor r9, r8
    r9 = t73;

    // 0x1414bb62a: imul r9, r8
    r9 = t74;

    // 0x1414bb62e: mov rcx, r9
    rcx = v5894;

    // 0x1414bb631: shr rcx, 0x3c
    rcx = t75;

    // 0x1414bb635: mov r10, r9
    r10 = v5894;

    // 0x1414bb638: shr r10, 0x20
    r10 = t76;

    // 0x1414bb63c: shr r10, cl
    r10 = t77;

    // 0x1414bb63f: xor r10, r9
    r10 = t78;

    // 0x1414bb642: imul r10, r8
    r10 = t79;

    // 0x1414bb646: xor r10, rdx
    r10 = t80;

    // 0x1414bb653: xor r9, r10
    r9 = t81;

    // 0x1414bb660: mov r10, r15
    r10 = v5765;

    // 0x1414bb663: xor r10, r8
    r10 = t82;

    // 0x1414bb666: imul r10, r8
    r10 = t83;

    // 0x1414bb66a: mov rcx, r10
    rcx = v5961;

    // 0x1414bb66d: shr rcx, 0x3c
    rcx = t84;

    // 0x1414bb671: mov r11, r10
    r11 = v5961;

    // 0x1414bb674: shr r11, 0x20
    r11 = t85;

    // 0x1414bb678: shr r11, cl
    r11 = t86;

    // 0x1414bb67b: or r9, rsi
    r9 = t87;

    // 0x1414bb67e: xor r11, r10
    r11 = t88;

    // 0x1414bb681: imul r11, r8
    r11 = t89;

    // 0x1414bb685: xor r11, rdx
    r11 = t90;

    // 0x1414bb692: xor rcx, r11
    rcx = t91;

    // 0x1414bb69d: add rsi, rdi
    rsi = v5297;

    // 0x1414bb6a0: mov r11, qword ptr [rbp - 0x20]
    r11 = v2859;

    // 0x1414bb6b4: sub r8, rsi
    r8 = t92;

    // 0x1414bb6b7: add rsi, qword ptr [rbp - 0x88]
    rsi = t93;

    // 0x1414bb6c5: add rsi, r8
    rsi = v6059;

    // 0x1414bb6cb: or rcx, r9
    rcx = t94;

    // 0x1414bb6ce: sete r10b
    r10 = t95;

    // 0x1414bb6d2: mov r14, r10
    r14 = v6095;

    // 0x1414bb6df: mov rax, r15
    rax = v5765;

    // 0x1414bb6e2: xor rax, r9
    rax = t96;

    // 0x1414bb6e5: imul rax, r9
    rax = t97;

    // 0x1414bb6e9: mov rcx, rax
    rcx = v6110;

    // 0x1414bb6ec: shr rcx, 0x3c
    rcx = t98;

    // 0x1414bb6f0: mov r10, rax
    r10 = v6110;

    // 0x1414bb6f3: shr r10, 0x20
    r10 = t99;

    // 0x1414bb6f7: shr r10, cl
    r10 = t100;

    // 0x1414bb6fd: xor r10, rax
    r10 = t101;

    // 0x1414bb700: imul r10, r9
    r10 = t102;

    // 0x1414bb704: xor r10, rdx
    r10 = t103;

    // 0x1414bb70b: sub r10, rdi
    r10 = t104;

    // 0x1414bb70e: sub r10, r13
    r10 = v6175;

    // 0x1414bb711: sub r10, r12
    r10 = v6183;

    // 0x1414bb714: sub r10, r8
    r10 = v6191;

    // 0x1414bb721: add rcx, r10
    rcx = t105;

    // 0x1414bb72c: add rcx, rsi
    rcx = v6073;

    // 0x1414bb733: mov rdx, r15
    rdx = v5765;

    // 0x1414bb736: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x1414bb73d: sub rdx, rcx
    rdx = t106;

    // 0x1414bb749: mov rax, r15
    rax = v6265;

    // 0x1414bb74c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3105;

    // 0x1414bb753: or rax, rsi
    rax = v6274;

    // 0x1414bb756: mov r8, qword ptr [rbp - 0x38]
    r8 = v5189;

    // 0x1414bb75a: or rax, r8
    rax = v6283;

    // 0x1414bb761: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3243;

    // 0x1414bb765: sub rdi, rcx
    rdi = t107;

    // 0x1414bb768: add rcx, rax
    rcx = v6253;

    // 0x1414bb76b: sub rdi, rax
    rdi = v6298;

    // 0x1414bb76e: sub rdx, rax
    rdx = v6255;

    // 0x1414bb771: mov r10, qword ptr [rbp - 0x30]
    r10 = v5597;

    // 0x1414bb779: add rcx, rdi
    rcx = v6306;

    // 0x1414bb77c: sub rdx, rdi
    rdx = v6322;

    // 0x1414bb77f: or rbx, r14
    rbx = v6139;

    // 0x1414bb782: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5646;

    // 0x1414bb786: mov rax, rdi
    rax = v6359;

    // 0x1414bb789: or rax, rbx
    rax = v6352;

    // 0x1414bb790: add rdx, rcx
    rdx = v6336;

    // 0x1414bb797: or r15, rbx
    r15 = v6352;

    // 0x1414bb79e: mov rax, rsi
    rax = v6274;

    // 0x1414bb7a1: or rax, r10
    rax = v6330;

    // 0x1414bb7a4: or rax, r8
    rax = v6283;

    // 0x1414bb7a7: or rax, r15
    rax = v6393;

    // 0x1414bb7aa: or rax, rdi
    rax = v6359;

    // 0x1414bb7ad: mov r11, rdi
    r11 = v6359;

    // 0x1414bb7b0: mov rcx, rax
    rcx = v6434;

    // 0x1414bb7b3: mov rax, qword ptr [rbp - 0x28]
    rax = v3023;

    // 0x1414bb7b7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4368;

    // 0x1414bb7c5: add rax, rdx
    rax = v6447;

    // 0x1414bb7da: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3036;

    // 0x1414bb7e1: imul rsi, rdi
    rsi = t108;

    // 0x1414bb7e5: mov rax, qword ptr [rbp - 0x48]
    rax = v4833;

    // 0x1414bb7e9: or rax, qword ptr [rbp - 0x10]
    rax = t109;

    // 0x1414bb7ed: or rax, r8
    rax = v6492;

    // 0x1414bb7f0: imul rax, rdi
    rax = t110;

    // 0x1414bb7fe: mov rcx, rax
    rcx = v6506;

    // 0x1414bb801: imul rcx, r9
    rcx = t111;

    // 0x1414bb805: add rcx, rsi
    rcx = t112;

    // 0x1414bb808: imul rax, rdx
    rax = t113;

    // 0x1414bb80c: mov rdx, r11
    rdx = v6441;

    // 0x1414bb80f: or rdx, r10
    rdx = v6330;

    // 0x1414bb81c: imul rsi, rdi
    rsi = t114;

    // 0x1414bb820: add rsi, rax
    rsi = t115;

    // 0x1414bb827: imul r9, rdi
    r9 = t116;

    // 0x1414bb82b: add r9, rax
    r9 = t117;

    // 0x1414bb82e: add rcx, rsi
    rcx = v6518;

    // 0x1414bb831: sub r9, rsi
    r9 = v6561;

    // 0x1414bb838: add r9, rcx
    r9 = v6569;

    // 0x1414bb845: imul rdx, rdi
    rdx = t118;

    // 0x1414bb849: mov eax, edx
    rax = t119;

    // 0x1414bb84b: mov r11, qword ptr [rbp - 0x80]
    r11 = v2981;

    // 0x1414bb84f: and eax, r11d
    rax = t120;

    // 0x1414bb852: add eax, eax
    rax = t121;

    // 0x1414bb854: lea r14d, [rdx + r11]
    r14 = t122;

    // 0x1414bb858: mov edi, r14d
    rdi = t122;

    // 0x1414bb85b: sub r14d, eax
    r14 = t123;

    // 0x1414bb85e: mov r12, r11
    r12 = v6606;

    // 0x1414bb861: shr r12, 0x1e
    r12 = t124;

    // 0x1414bb865: mov rax, rdx
    rax = v6599;

    // 0x1414bb868: shr rax, 0x1e
    rax = t125;

    // 0x1414bb86c: and r12d, eax
    r12 = t126;

    // 0x1414bb874: mov eax, r11d
    rax = t127;

    // 0x1414bb877: and eax, ecx
    rax = t128;

    // 0x1414bb879: and edi, ecx
    rdi = t129;

    // 0x1414bb87b: and r14d, ecx
    r14 = t130;

    // 0x1414bb87e: mov rsi, r11
    rsi = v6606;

    // 0x1414bb881: shr rsi, 0x1f
    rsi = t131;

    // 0x1414bb885: mov r8, rdx
    r8 = v6599;

    // 0x1414bb888: shr r8, 0x1f
    r8 = t132;

    // 0x1414bb88c: lea r10d, [r8 + rsi]
    r10 = t133;

    // 0x1414bb890: and esi, ecx
    rsi = t134;

    // 0x1414bb897: seta r13b
    r13 = t135;

    // 0x1414bb8a0: seta al
    rax = t136;

    // 0x1414bb8a3: add r10d, r13d
    r10 = t137;

    // 0x1414bb8a6: mov ebx, r10d
    rbx = t137;

    // 0x1414bb8a9: and ebx, ecx
    rbx = t138;

    // 0x1414bb8ab: sub r10d, r12d
    r10 = t139;

    // 0x1414bb8ae: sub r10d, eax
    r10 = t140;

    // 0x1414bb8b1: and ecx, r10d
    rcx = t141;

    // 0x1414bb8b4: shl r10, 0x1f
    r10 = t142;

    // 0x1414bb8b8: or r14, r10
    r14 = t143;

    // 0x1414bb8bb: mov r10, r11
    r10 = v6606;

    // 0x1414bb8be: shr r11, 0x3d
    r11 = t144;

    // 0x1414bb8c2: mov rdi, rdx
    rdi = v6599;

    // 0x1414bb8c5: shr rdx, 0x3d
    rdx = t145;

    // 0x1414bb8c9: and r11d, edx
    r11 = t146;

    // 0x1414bb8cc: shr r10, 0x3e
    r10 = t147;

    // 0x1414bb8d0: shr rdi, 0x3e
    rdi = t148;

    // 0x1414bb8d6: seta dl
    rdx = t149;

    // 0x1414bb8d9: add r8d, r13d
    r8 = t150;

    // 0x1414bb8e3: sete sil
    rsi = t151;

    // 0x1414bb8e7: and r13b, sil
    r13 = t152;

    // 0x1414bb8ea: or r13b, dl
    r13 = t153;

    // 0x1414bb8ef: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x1414bb8f6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6232;

    // 0x1414bb8fd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6374;

    // 0x1414bb905: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6461;

    // 0x1414bb917: seta cl
    rcx = t154;

    // 0x1414bb91a: add r12d, eax
    r12 = t155;

    // 0x1414bb91d: neg r12d
    r12 = t156;

    // 0x1414bb927: sete dl
    rdx = t157;

    // 0x1414bb92a: and al, dl
    rax = t158;

    // 0x1414bb92c: or al, cl
    rax = t159;

    // 0x1414bb92e: add al, r11b
    rax = t160;

    // 0x1414bb931: add dil, r10b
    rdi = t161;

    // 0x1414bb934: add dil, r13b
    rdi = t162;

    // 0x1414bb937: sub dil, al
    rdi = t163;

    // 0x1414bb944: and rax, r14
    rax = t164;

    // 0x1414bb947: movzx ecx, dil
    rcx = t165;

    // 0x1414bb94b: shl rcx, 0x3e
    rcx = t166;

    // 0x1414bb94f: or rax, rcx
    rax = t167;

    // 0x1414bb952: or r15, qword ptr [rbp - 0xc0]
    r15 = v2923;

    // 0x1414bb959: mov r11, qword ptr [rbp - 0x18]
    r11 = v5646;

    // 0x1414bb95d: or r15, r11
    r15 = v7060;

    // 0x1414bb960: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3049;

    // 0x1414bb967: sub rcx, rax
    rcx = t168;

    // 0x1414bb96a: imul rcx, r15
    rcx = v7078;

    // 0x1414bb96e: add rcx, rax
    rcx = t169;

    // 0x1414bb998: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x1414bb99f: add rax, rsi
    rax = v7132;

    // 0x1414bb9bf: mov r14, qword ptr [rbp - 0x40]
    r14 = v6352;

    // 0x1414bb9c7: add rcx, rdx
    rcx = v7162;

    // 0x1414bb9db: add rcx, qword ptr [rbp - 0x58]
    rcx = t170;

    // 0x1414bb9e4: mov rdx, rsi
    rdx = v7132;

    // 0x1414bb9e7: mov r10, qword ptr [rbp - 0x78]
    r10 = v2874;

    // 0x1414bb9fb: add rdx, rcx
    rdx = v7223;

    // 0x1414bba05: mov r9, qword ptr [rbp - 0x48]
    r9 = v4833;

    // 0x1414bba09: mov rcx, r9
    rcx = v7250;

    // 0x1414bba16: imul r9, rdx
    r9 = t171;

    // 0x1414bba24: add rdx, r9
    rdx = t172;

    // 0x1414bba27: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7262;

    // 0x1414bba2c: sub r9, rdx
    r9 = t173;

    // 0x1414bba39: add rsi, r9
    rsi = t174;

    // 0x1414bba4b: imul rcx, rdi
    rcx = t175;

    // 0x1414bba4f: sub r9, rsi
    r9 = v7274;

    // 0x1414bba52: add rdi, r9
    rdi = t176;

    // 0x1414bba5a: sub r9, rdi
    r9 = v7302;

    // 0x1414bba67: add r8, r9
    r8 = t177;

    // 0x1414bba6e: sub r9, r8
    r9 = v7322;

    // 0x1414bba71: mov r11, r9
    r11 = v7344;

    // 0x1414bba7e: add r9, r11
    r9 = t178;

    // 0x1414bba85: add rcx, r10
    rcx = t179;

    // 0x1414bba88: add rcx, rdx
    rcx = t180;

    // 0x1414bba8b: add rcx, rsi
    rcx = v7376;

    // 0x1414bba8e: add rcx, rdi
    rcx = v7384;

    // 0x1414bba91: add rcx, r8
    rcx = v7392;

    // 0x1414bba94: add rcx, r9
    rcx = v7400;

    // 0x1414bba97: add rcx, qword ptr [rbp - 0x20]
    rcx = t181;

    // 0x1414bba9b: add rax, rcx
    rax = t182;

    // 0x1414bba9e: add rax, 0x7575
    rax = t183;

    // 0x1414bbaa4: mov r12, rbx
    r12 = v6906;

    // 0x1414bbaae: pop rbp
    rbp = v2057;

    // 0x140405b1a: mov rsp, r12
    rsp = v7440;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6921;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    rax = v6934;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v6589;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7090;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140405b2a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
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
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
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
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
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
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t226;
    *(uint8_t*)0x7fff001fef3e = t227;
    *(uint8_t*)0x7fff001fef3d = t228;
    *(uint8_t*)0x7fff001fef3c = t229;
    *(uint8_t*)0x7fff001fef3b = t230;
    *(uint8_t*)0x7fff001fef3a = t231;
    *(uint8_t*)0x7fff001fef39 = t232;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t233;
    *(uint8_t*)0x7fff001fef46 = t234;
    *(uint8_t*)0x7fff001fef45 = t235;
    *(uint8_t*)0x7fff001fef44 = t236;
    *(uint8_t*)0x7fff001fef43 = t237;
    *(uint8_t*)0x7fff001fef42 = t238;
    *(uint8_t*)0x7fff001fef41 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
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
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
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

    // 0x1403987cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142695ecd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142695ede: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414bac49: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414bac58: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x96;
    *(uint8_t*)0x7fff001fedae = 0xdb;
    *(uint8_t*)0x7fff001fedad = 0xb0;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0xc9;
    *(uint8_t*)0x7fff001fedaa = 0x33;
    *(uint8_t*)0x7fff001feda9 = 0x9f;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1414bac64: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t268;
    *(uint8_t*)0x7fff001fedc6 = t269;
    *(uint8_t*)0x7fff001fedc5 = t270;
    *(uint8_t*)0x7fff001fedc4 = t271;
    *(uint8_t*)0x7fff001fedc3 = t272;
    *(uint8_t*)0x7fff001fedc2 = t273;
    *(uint8_t*)0x7fff001fedc1 = t274;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1414bac6d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t275;
    *(uint8_t*)0x7fff001fed8e = t276;
    *(uint8_t*)0x7fff001fed8d = t277;
    *(uint8_t*)0x7fff001fed8c = t278;
    *(uint8_t*)0x7fff001fed8b = t279;
    *(uint8_t*)0x7fff001fed8a = t280;
    *(uint8_t*)0x7fff001fed89 = t281;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1414bac95: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc5814f2d4b037866;

    // 0x1414bac9e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2859;

    // 0x1414bacb6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe379e83dacde328;

    // 0x1414bacbc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2893;

    // 0x1414baccc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe379e83dacde327;

    // 0x1414bacd5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2923;

    // 0x1414bad0b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t282;
    *(uint8_t*)0x7fff001fedb6 = t283;
    *(uint8_t*)0x7fff001fedb5 = t284;
    *(uint8_t*)0x7fff001fedb4 = t285;
    *(uint8_t*)0x7fff001fedb3 = t286;
    *(uint8_t*)0x7fff001fedb2 = t287;
    *(uint8_t*)0x7fff001fedb1 = t288;
    *(uint64_t*)0x7fff001fedb0 = v2981;

    // 0x1414bad12: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2874;

    // 0x1414bad29: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3023;

    // 0x1414bad35: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t289;
    *(uint8_t*)0x7fff001fed86 = t290;
    *(uint8_t*)0x7fff001fed85 = t291;
    *(uint8_t*)0x7fff001fed84 = t292;
    *(uint8_t*)0x7fff001fed83 = t293;
    *(uint8_t*)0x7fff001fed82 = t294;
    *(uint8_t*)0x7fff001fed81 = t295;
    *(uint64_t*)0x7fff001fed80 = v3036;

    // 0x1414bad44: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t296;
    *(uint8_t*)0x7fff001fed7e = t297;
    *(uint8_t*)0x7fff001fed7d = t298;
    *(uint8_t*)0x7fff001fed7c = t299;
    *(uint8_t*)0x7fff001fed7b = t300;
    *(uint8_t*)0x7fff001fed7a = t301;
    *(uint8_t*)0x7fff001fed79 = t302;
    *(uint64_t*)0x7fff001fed78 = v3049;

    // 0x1414bad69: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x1414bad79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x196af3f8f507204f;

    // 0x1414bad80: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3105;

    // 0x1414bad93: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x196af3f8f5072050;

    // 0x1414bad9c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3135;

    // 0x1414badad: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x58;
    *(uint8_t*)0x7fff001fedce = 0x7d;
    *(uint8_t*)0x7fff001fedcd = 0x7;
    *(uint8_t*)0x7fff001fedcc = 0xc2;
    *(uint8_t*)0x7fff001fedcb = 0xb5;
    *(uint8_t*)0x7fff001fedca = 0xce;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1414bae63: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bae76: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3243;

    // 0x1414bae9c: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3351;

    // 0x1414baead: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414baed9: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1414baef1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414baefc: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1414baf4f: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3690;

    // 0x1414baf89: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3745;

    // 0x1414baff2: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1414baffb: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb004: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb010: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1414bb053: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb05b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb06f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb0c7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xd4;

    // 0x1414bb0cd: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb0d8: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb0e3: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb0f4: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414bb115: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xee;
    *(uint8_t*)0x7fff001feda4 = 0x7a;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xc8;
    *(uint8_t*)0x7fff001feda1 = 0xba;
    *(uint64_t*)0x7fff001feda0 = v4368;

    // 0x1414bb2a0: cmp r10, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x1414bb2ab: and ecx, edi
    *(bytes<0>*)<sym> = t304;

    // 0x1414bb2b0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t305;
    *(uint8_t*)0x7fff001fedee = t306;
    *(uint8_t*)0x7fff001feded = t307;
    *(uint8_t*)0x7fff001fedec = t308;
    *(uint8_t*)0x7fff001fedeb = t309;
    *(uint8_t*)0x7fff001fedea = t310;
    *(uint8_t*)0x7fff001fede9 = t311;
    *(uint64_t*)0x7fff001fede8 = v4833;

    // 0x1414bb36c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5050;

    // 0x1414bb3ba: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4481;

    // 0x1414bb3d8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1a372af1c07a43dc;

    // 0x1414bb3ec: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5189;

    // 0x1414bb542: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5597;

    // 0x1414bb560: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5646;

    // 0x1414bb594: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xa5;
    *(uint8_t*)0x7fff001fedd6 = 0x59;
    *(uint8_t*)0x7fff001fedd5 = 0xd3;
    *(uint8_t*)0x7fff001fedd4 = 0x95;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0x39;
    *(uint8_t*)0x7fff001fedd1 = 0xd2;
    *(uint64_t*)0x7fff001fedd0 = v5717;

    // 0x1414bb707: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t312;
    *(uint8_t*)0x7fff001fedde = t313;
    *(uint8_t*)0x7fff001feddd = t314;
    *(uint8_t*)0x7fff001feddc = t315;
    *(uint8_t*)0x7fff001feddb = t316;
    *(uint8_t*)0x7fff001fedda = t317;
    *(uint8_t*)0x7fff001fedd9 = t318;
    *(uint64_t*)0x7fff001fedd8 = v6157;

    // 0x1414bb728: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6139;

    // 0x1414bb72f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t319;
    *(uint8_t*)0x7fff001fee16 = t320;
    *(uint8_t*)0x7fff001fee15 = t321;
    *(uint8_t*)0x7fff001fee14 = t322;
    *(uint8_t*)0x7fff001fee13 = t323;
    *(uint8_t*)0x7fff001fee12 = t324;
    *(uint8_t*)0x7fff001fee11 = t325;
    *(uint64_t*)0x7fff001fee10 = v6232;

    // 0x1414bb793: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t326;
    *(uint8_t*)0x7fff001fedc6 = t327;
    *(uint8_t*)0x7fff001fedc5 = t328;
    *(uint8_t*)0x7fff001fedc4 = t329;
    *(uint8_t*)0x7fff001fedc3 = t330;
    *(uint8_t*)0x7fff001fedc2 = t331;
    *(uint8_t*)0x7fff001fedc1 = t332;
    *(uint64_t*)0x7fff001fedc0 = v6374;

    // 0x1414bb79a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6352;

    // 0x1414bb7c8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xb4;
    *(uint8_t*)0x7fff001fee0e = 0x73;
    *(uint8_t*)0x7fff001fee0d = 0xee;
    *(uint8_t*)0x7fff001fee0c = 0x7a;
    *(uint8_t*)0x7fff001fee0b = 0xc7;
    *(uint8_t*)0x7fff001fee0a = 0xc8;
    *(uint8_t*)0x7fff001fee09 = 0xba;
    *(uint64_t*)0x7fff001fee08 = v6461;

    // 0x1414bb849: mov eax, edx
    *(bytes<0>*)<sym> = t333;

    // 0x1414bb84f: and eax, r11d
    *(bytes<0>*)<sym> = t334;

    // 0x1414bb852: add eax, eax
    *(bytes<0>*)<sym> = t335;

    // 0x1414bb854: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t336;

    // 0x1414bb85b: sub r14d, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1414bb86c: and r12d, eax
    *(bytes<0>*)<sym> = t338;

    // 0x1414bb874: mov eax, r11d
    *(bytes<0>*)<sym> = t339;

    // 0x1414bb877: and eax, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x1414bb879: and edi, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x1414bb87b: and r14d, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x1414bb88c: lea r10d, [r8 + rsi]
    *(bytes<0>*)<sym> = t343;

    // 0x1414bb890: and esi, ecx
    *(bytes<0>*)<sym> = t344;

    // 0x1414bb895: cmp eax, edi
    *(bytes<0>*)<sym> = t345;

    // 0x1414bb89d: cmp r14d, edi
    *(bytes<0>*)<sym> = t346;

    // 0x1414bb8a3: add r10d, r13d
    *(bytes<0>*)<sym> = t347;

    // 0x1414bb8a9: and ebx, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1414bb8ab: sub r10d, r12d
    *(bytes<0>*)<sym> = t349;

    // 0x1414bb8ae: sub r10d, eax
    *(bytes<0>*)<sym> = t350;

    // 0x1414bb8b1: and ecx, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x1414bb8c9: and r11d, edx
    *(bytes<0>*)<sym> = t352;

    // 0x1414bb8d4: cmp esi, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1414bb8d9: add r8d, r13d
    *(bytes<0>*)<sym> = t354;

    // 0x1414bb8dc: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t355;

    // 0x1414bb8ed: cmp ecx, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x1414bb8fa: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v6908;

    // 0x1414bb901: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
    *(uint64_t*)0x7fff001fee48 = v6921;

    // 0x1414bb909: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6934;

    // 0x1414bb910: mov qword ptr [rbx + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t371;
    *(uint8_t*)0x7fff001fef9e = t372;
    *(uint8_t*)0x7fff001fef9d = t373;
    *(uint8_t*)0x7fff001fef9c = t374;
    *(uint8_t*)0x7fff001fef9b = t375;
    *(uint8_t*)0x7fff001fef9a = t376;
    *(uint8_t*)0x7fff001fef99 = t377;
    *(uint64_t*)0x7fff001fef98 = v6589;

    // 0x1414bb91a: add r12d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x1414bb91d: neg r12d
    *(bytes<0>*)<sym> = t379;

    // 0x1414bb920: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t380;

    // 0x1414bb947: movzx ecx, dil
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x1414bb971: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
    *(uint64_t*)0x7fff001fefb0 = v7090;

    // 0x1414bb9ca: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0x1a;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0xca;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0x2b;
    *(uint64_t*)0x7fff001fefd8 = v7176;

    // 0x1414bb9fe: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xe9;
    *(uint64_t*)0x7fff001fefe0 = v7231;

    // 0x140405b1d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x140405b22;

    // 0x140405b2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x140405b2e;

    // 0xb473ee7ac7c900e3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x8b;
```
