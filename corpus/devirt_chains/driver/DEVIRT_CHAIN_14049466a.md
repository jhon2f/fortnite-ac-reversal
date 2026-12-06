# Devirtualized pseudocode — chain driver_14049466a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049466a` |
| seed | `0xc38a9537628bc87a` |
| insns_emulated | `1338` |
| expected_insns | `1230` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1190 |
| raw mem_writes | 1352 |
| stmts after lifting | 2542 |
| constant-only writes before fold | 1350 |
| constant-only writes after fold  | 1350 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 795 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2872 - v2947)
    t2 = (v3026 + v3219)
    t3 = (v4678 & v4665)
    t4 = (v4457 + v4687)
    t5 = (v4691 & v4665)
    t6 = (v4704 >> 0x21)
    t7 = zext<?>(v4728)
    t8 = (v4729 << 0x21)
    t9 = (v4737 | v4693)
   t10 = (v4753 ^ v4751)
   t11 = (v4755 * v4751)
   t12 = (v4766 >> 0x3c)
   t13 = (v4775 >> 0x20)
   t14 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t15 = (v4784 ^ v4762)
   t16 = (v4791 * v4751)
   t17 = (v4804 ^ v4802)
   t18 = (v4806 * v4802)
   t19 = (v4817 >> 0x3c)
   t20 = (v4826 >> 0x20)
   t21 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t22 = (v4835 ^ v4813)
   t23 = (v4853 ^ v4851)
   t24 = (v4855 * v4851)
   t25 = (v4866 >> 0x3c)
   t26 = (v4875 >> 0x20)
   t27 = (v4877 >> (zext<64>(extract<7:0>(v4868)) & 0x3f))
   t28 = (v4849 * v4802)
   t29 = (v4884 ^ v4862)
   t30 = (v4895 * v4851)
   t31 = (v4891 ^ v4798)
   t32 = (v4924 + v4906)
   t33 = (v4902 ^ v4798)
   t34 = (v4941 ^ v4934)
   t35 = concat(0x0, ((v4955 == 0) ? 0x1 : 0x0))
   t36 = (v4972 ^ v4970)
   t37 = (v4974 * v4970)
   t38 = (v4985 >> 0x3c)
   t39 = (v4994 >> 0x20)
   t40 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
   t41 = (v5003 ^ v4981)
   t42 = (v5010 * v4970)
   t43 = (v5017 ^ v4798)
   t44 = (v5028 ^ v5021)
   t45 = concat(0x0, ((v5042 == 0) ? 0x1 : 0x0))
   t46 = (v5037 | v4950)
   t47 = concat(0x0, ((v5069 == 1) ? 0x1 : 0x0))
   t48 = (v4744 ^ v5073)
   t49 = (v5075 * v5073)
   t50 = (v5086 >> 0x3c)
   t51 = (v5095 >> 0x20)
   t52 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t53 = (v5104 ^ v5082)
   t54 = (v5111 * v5073)
   t55 = (v5118 ^ v4798)
   t56 = concat(0x0, ((v5144 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v5144 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v5163)
   t59 = (v4926 * v5171)
   t60 = (v5586 - v5395)
   t61 = (v5596 + v5588)
   t62 = (v5614 ^ v5610)
   t63 = (v5616 * v5610)
   t64 = (v5627 >> 0x3c)
   t65 = (v5636 >> 0x20)
   t66 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t67 = (v5645 ^ v5623)
   t68 = (v5660 * v5610)
   t69 = (v5673 ^ v5671)
   t70 = (v5675 * v5671)
   t71 = (v5686 >> 0x3c)
   t72 = (v5695 >> 0x20)
   t73 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
   t74 = (v5704 ^ v5682)
   t75 = (v5711 * v5671)
   t76 = (v5667 ^ v5718)
   t77 = (v5729 ^ v5722)
   t78 = (v5740 ^ v5738)
   t79 = (v5742 * v5738)
   t80 = (v5753 >> 0x3c)
   t81 = (v5762 >> 0x20)
   t82 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
   t83 = (v5771 ^ v5749)
   t84 = (v5778 * v5738)
   t85 = (v5785 ^ v5718)
   t86 = (v5796 ^ v5789)
   t87 = (v5827 - v5652)
   t88 = (v5798 | v5731)
   t89 = concat(extract<63:8>(v5731), ((v5846 == 1) ? 0x1 : 0x0))
   t90 = (v5852 ^ v5850)
   t91 = (v5854 * v5850)
   t92 = (v5865 >> 0x3c)
   t93 = (v5874 >> 0x20)
   t94 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
   t95 = (v5883 ^ v5861)
   t96 = (v5903 * v5850)
   t97 = concat(0x0, (0x1 & ((v5846 == 1) ? 0x1 : 0x0)))
   t98 = (v5910 ^ v5718)
   t99 = concat(0x0, ((v5943 == 1) ? 0x1 : 0x0))
  t100 = (v5612 ^ v5949)
  t101 = (v5951 * v5949)
  t102 = (v5962 >> 0x3c)
  t103 = (v5971 >> 0x20)
  t104 = (v5973 >> (zext<64>(extract<7:0>(v5964)) & 0x3f))
  t105 = zext<?>(v5988)
  t106 = zext<?>(v5991)
  t107 = (v5980 ^ v5958)
  t108 = (v6012 * v5949)
  t109 = (v6019 ^ v5718)
  t110 = (v6023 - v5652)
  t111 = (v6030 - v5837)
  t112 = (v6050 ^ v6046)
  t113 = (v6052 * v6046)
  t114 = (v6063 >> 0x3c)
  t115 = (v6072 >> 0x20)
  t116 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
  t117 = (v6088 + v6038)
  t118 = (v6081 ^ v6059)
  t119 = (v6098 * v6046)
  t120 = (v6111 ^ v6109)
  t121 = (v6115 * v6109)
  t122 = (v6126 >> 0x3c)
  t123 = (v6135 >> 0x20)
  t124 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
  t125 = (v6144 ^ v6122)
  t126 = (v6151 * v6109)
  t127 = (v6158 ^ v6105)
  t128 = (v6169 ^ v6162)
  t129 = (v6180 ^ v6178)
  t130 = (v6184 * v6178)
  t131 = (v6195 >> 0x3c)
  t132 = (v6204 >> 0x20)
  t133 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
  t134 = (v6213 ^ v6191)
  t135 = (v6220 * v6178)
  t136 = (v6227 ^ v6105)
  t137 = (v6238 ^ v6231)
  t138 = (v6090 * v5999)
  t139 = (v6247 + v5837)
  t140 = (v6262 + v5652)
  t141 = (v6277 - v6275)
  t142 = (v6240 | v6171)
  t143 = concat(extract<63:8>(v6171), ((v6309 == 1) ? 0x1 : 0x0))
  t144 = (v6315 ^ v6313)
  t145 = (v6319 * v6313)
  t146 = (v6330 >> 0x3c)
  t147 = (v6339 >> 0x20)
  t148 = (v6341 >> (zext<64>(extract<7:0>(v6332)) & 0x3f))
  t149 = (v6348 ^ v6326)
  t150 = (v6355 * v6313)
  t151 = concat(extract<63:8>(v6171), 0x0)
  t152 = (v6362 ^ v6105)
  t153 = concat(0x0, ((v6395 == 1) ? 0x1 : 0x0))
  t154 = (v6317 ^ v6399)
  t155 = (v6401 * v6399)
  t156 = (v6412 >> 0x3c)
  t157 = (v6421 >> 0x20)
  t158 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
  t159 = (v6430 ^ v6408)
  t160 = (v6446 * v6399)
  t161 = (v6453 ^ v6105)
  t162 = (v6457 - v5652)
  t163 = (v6464 - v5837)
  t164 = (v6472 - v6247)
  t165 = (v6496 + v6488)
  t166 = (v6546 - v6538)
  t167 = (v5652 + v2792)
  t168 = (v6556 + v6262)
  t169 = (v6588 + v6580)
  t170 = (v6659 + v6657)
  t171 = (v6661 * v6663)
  t172 = (v6649 - v6665)
  t173 = (v6679 + v6677)
  t174 = (v6657 - v6665)
  t175 = (v6697 + v6689)
  t176 = (v6689 + v6659)
  t177 = (v6665 + v6717)
  t178 = (v6750 >> 0x2a)
  t179 = (v6752 + v6699)
  t180 = (v6763 + v6773)
  t181 = (v6815 | v5809)
  t182 = (v6783 * v6817)
  t183 = (v6791 - v6824)
  t184 = (v6799 - v6824)
  t185 = (v6807 + v6824)
  t186 = (v6876 + v6868)
  t187 = (v6918 - v6925)
  t188 = (v6935 + v6927)
  t189 = (v6937 * v6828)
  t190 = (v6953 - v6925)
  t191 = (v6955 - v6947)
  t192 = (v6925 + v6975)
  t193 = -(v6975)
  t194 = (v7022 - v7024)
  t195 = zext<?>(v7050)
  t196 = (v7093 | v7051)
  t197 = (v7111 * v7026)
  t198 = (v7118 + v7024)
  t199 = zext<?>(v7143)
  t200 = zext<?>(v7148)
  t201 = (v7156 >> 0x1c)
  t202 = zext<?>(v7167)
  t203 = zext<?>(v7170)
  t204 = zext<?>(v7178)
  t205 = zext<?>(v7183)
  t206 = concat(0x0, ((v7204 == 0) ? 0x1 : 0x0))
  t207 = concat(0x0, (((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7225)
  t209 = zext<?>(v7234)
  t210 = zext<?>(v7239)
  t211 = zext<?>(v7248)
  t212 = (v7249 << 0x1c)
  t213 = zext<?>(v7266)
  t214 = (v7267 | v7259)
  t215 = zext<?>(v7283)
  t216 = zext<?>(v7291)
  t217 = concat(extract<63:8>(v7226), ((v7304 == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, (((v7204 == 0) ? 0x1 : 0x0) & ((v7304 == 1) ? 0x1 : 0x0)))
  t219 = concat(0xfff, ((v7317 == 1) ? 0x1 : 0x0))
  t220 = concat(0xfff, (((v7317 == 1) ? 0x1 : 0x0) | (((v7204 == 0) ? 0x1 : 0x0) & ((v7304 == 1) ? 0x1 : 0x0))))
  t221 = concat(extract<63:8>(v7226), (((~(v7334) & ~(v7338)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v7342)
  t223 = zext<?>(v7351)
  t224 = concat(extract<63:8>(v7352), ((v7365 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0) & ((v7365 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, (((((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0) & ((v7365 == 1) ? 0x1 : 0x0)) | (((~(v7334) & ~(v7338)) == 1) ? 0x1 : 0x0)))
  t227 = concat(0xfff, ((((v7317 == 1) ? 0x1 : 0x0) | (((v7204 == 0) ? 0x1 : 0x0) & ((v7304 == 1) ? 0x1 : 0x0))) - (((((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0) & ((v7365 == 1) ? 0x1 : 0x0)) | (((~(v7334) & ~(v7338)) == 1) ? 0x1 : 0x0))))
  t228 = zext<?>(v7392)
  t229 = (v7393 << 0x38)
  t230 = (v7274 & v7402)
  t231 = (v7404 | v7395)
  t232 = (v7440 - v7411)
  t233 = (v7457 + v7411)
  t234 = (v7503 * v6945)
  t235 = -(v7511)
  t236 = (v7571 - v7562)
  t237 = (v7581 + v7573)
  t238 = (v7593 + v7601)
  t239 = concat(extract<63:8>(v7411), 0x0)
  t240 = (v7752 - v7745)
  t241 = (v7762 + v7745)
  t242 = (v7787 - v6951)
  t243 = (v7802 + v7794)
  t244 = (v7812 | v4957)
  t245 = (v7814 | v7823)
  t246 = (v7830 * v7804)
  t247 = concat(extract<63:8>(v8474), 0x0)
  t248 = (v8528 - v8559)
  t249 = (v8561 + v8552)
  t250 = (v8569 - v8577)
  t251 = (v8579 * v8587)
  t252 = (v8589 + v8577)
  t253 = (v8559 + v8593)
  t254 = -(v8593)
  t255 = (v8642 - v8649)
  t256 = (v8659 + v8651)
  t257 = (v8661 * v8587)
  t258 = (v8673 - v8649)
  t259 = (v8675 - v8669)
  t260 = (v8649 + v8697)
  t261 = -(v8697)
  t262 = (v8744 + v4906)
  t263 = (v8746 * v8754)
  t264 = (v8760 - v8756)
  t265 = (v8770 + v8762)
  t266 = (v8786 * v8754)
  t267 = (v8788 + v8792)
  t268 = (v8792 - v8756)
  t269 = (v8818 + v8810)
  t270 = (v8756 + v2792)
  t271 = (v8844 + v8836)
  t272 = (v8879 * v8754)
  t273 = (v8885 + v8881)
  t274 = (v8907 + v8899)
  t275 = (v8899 - v8917)
  t276 = (v8929 + v8921)
  t277 = (v8931 * v5992)
  t278 = (v8921 - v8939)
  t279 = (v8951 + v8943)
  t280 = (v8973 + v8965)
  t281 = (v8995 + v8987)
  t282 = (v9009 + v8917)
  t283 = (v9017 + v8939)
  t284 = (v9057 + v9049)
  t285 = (v9059 + v8398)
  t286 = zext<?>(v9182)
  t287 = (v9183 * v9185)
  t288 = zext<?>(v9191)
  t289 = zext<?>(v9194)
  t290 = concat(extract<63:8>(v9107), 0x0)
  t291 = concat(extract<63:8>(v9107), 0x8)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v2805)
  t377 = extract<55:48>(v2805)
  t378 = extract<47:40>(v2805)
  t379 = extract<39:32>(v2805)
  t380 = extract<31:24>(v2805)
  t381 = extract<23:16>(v2805)
  t382 = extract<15:8>(v2805)
  t383 = extract<63:56>(v2818)
  t384 = extract<55:48>(v2818)
  t385 = extract<47:40>(v2818)
  t386 = extract<39:32>(v2818)
  t387 = extract<31:24>(v2818)
  t388 = extract<23:16>(v2818)
  t389 = extract<15:8>(v2818)
  t390 = extract<63:56>(v2857)
  t391 = extract<55:48>(v2857)
  t392 = extract<47:40>(v2857)
  t393 = extract<39:32>(v2857)
  t394 = extract<31:24>(v2857)
  t395 = extract<23:16>(v2857)
  t396 = extract<15:8>(v2857)
  t397 = extract<63:56>(v2961)
  t398 = extract<55:48>(v2961)
  t399 = extract<47:40>(v2961)
  t400 = extract<39:32>(v2961)
  t401 = extract<31:24>(v2961)
  t402 = extract<23:16>(v2961)
  t403 = extract<15:8>(v2961)
  t404 = extract<63:56>(v2974)
  t405 = extract<55:48>(v2974)
  t406 = extract<47:40>(v2974)
  t407 = extract<39:32>(v2974)
  t408 = extract<31:24>(v2974)
  t409 = extract<23:16>(v2974)
  t410 = extract<15:8>(v2974)
  t411 = extract<63:56>(v2987)
  t412 = extract<55:48>(v2987)
  t413 = extract<47:40>(v2987)
  t414 = extract<39:32>(v2987)
  t415 = extract<31:24>(v2987)
  t416 = extract<23:16>(v2987)
  t417 = extract<15:8>(v2987)
  t418 = extract<63:56>(v3000)
  t419 = extract<55:48>(v3000)
  t420 = extract<47:40>(v3000)
  t421 = extract<39:32>(v3000)
  t422 = extract<31:24>(v3000)
  t423 = extract<23:16>(v3000)
  t424 = extract<15:8>(v3000)
  t425 = extract<63:56>(v3013)
  t426 = extract<55:48>(v3013)
  t427 = extract<47:40>(v3013)
  t428 = extract<39:32>(v3013)
  t429 = extract<31:24>(v3013)
  t430 = extract<23:16>(v3013)
  t431 = extract<15:8>(v3013)
  t432 = extract<63:56>(v3234)
  t433 = extract<55:48>(v3234)
  t434 = extract<47:40>(v3234)
  t435 = extract<39:32>(v3234)
  t436 = extract<31:24>(v3234)
  t437 = extract<23:16>(v3234)
  t438 = extract<15:8>(v3234)
  t439 = extract<63:56>(v4157)
  t440 = extract<55:48>(v4157)
  t441 = extract<47:40>(v4157)
  t442 = extract<39:32>(v4157)
  t443 = extract<31:24>(v4157)
  t444 = extract<23:16>(v4157)
  t445 = extract<15:8>(v4157)
  t446 = extract<63:56>(v4442)
  t447 = extract<55:48>(v4442)
  t448 = extract<47:40>(v4442)
  t449 = extract<39:32>(v4442)
  t450 = extract<31:24>(v4442)
  t451 = extract<23:16>(v4442)
  t452 = extract<15:8>(v4442)
  t453 = extract<63:56>(v4457)
  t454 = extract<55:48>(v4457)
  t455 = extract<47:40>(v4457)
  t456 = extract<39:32>(v4457)
  t457 = extract<31:24>(v4457)
  t458 = extract<23:16>(v4457)
  t459 = extract<15:8>(v4457)
  t460 = (v4693 - v4680)
  t461 = ((0x6a753329 + extract<31:0>(v4706)) + zext<?>(v4722))
  t462 = extract<63:56>(v4906)
  t463 = extract<55:48>(v4906)
  t464 = extract<47:40>(v4906)
  t465 = extract<39:32>(v4906)
  t466 = extract<31:24>(v4906)
  t467 = extract<23:16>(v4906)
  t468 = extract<15:8>(v4906)
  t469 = (v5122 - v5129)
  t470 = (extract<31:0>(v5161) & extract<31:0>(v5071))
  t471 = extract<63:56>(v5164)
  t472 = extract<55:48>(v5164)
  t473 = extract<47:40>(v5164)
  t474 = extract<39:32>(v5164)
  t475 = extract<31:24>(v5163)
  t476 = extract<23:16>(v5163)
  t477 = extract<15:8>(v5163)
  t478 = (v5921 - v5928)
  t479 = (0x1 & ((v5846 == 1) ? 0x1 : 0x0))
  t480 = zext<?>(v5987)
  t481 = (extract<31:0>(v5947) & v5988)
  t482 = extract<63:56>(v5992)
  t483 = extract<55:48>(v5992)
  t484 = extract<47:40>(v5992)
  t485 = extract<39:32>(v5992)
  t486 = extract<31:24>(v5991)
  t487 = extract<23:16>(v5991)
  t488 = extract<15:8>(v5991)
  t489 = extract<63:56>(v6262)
  t490 = extract<55:48>(v6262)
  t491 = extract<47:40>(v6262)
  t492 = extract<39:32>(v6262)
  t493 = extract<31:24>(v6262)
  t494 = extract<23:16>(v6262)
  t495 = extract<15:8>(v6262)
  t496 = (v6373 - v6380)
  t497 = extract<63:56>(v6615)
  t498 = extract<55:48>(v6615)
  t499 = extract<47:40>(v6615)
  t500 = extract<39:32>(v6615)
  t501 = extract<31:24>(v6615)
  t502 = extract<23:16>(v6615)
  t503 = extract<15:8>(v6615)
  t504 = extract<63:56>(v6897)
  t505 = extract<55:48>(v6897)
  t506 = extract<47:40>(v6897)
  t507 = extract<39:32>(v6897)
  t508 = extract<31:24>(v6897)
  t509 = extract<23:16>(v6897)
  t510 = extract<15:8>(v6897)
  t511 = (0x1 & v5163)
  t512 = extract<63:56>(v6945)
  t513 = extract<55:48>(v6945)
  t514 = extract<47:40>(v6945)
  t515 = extract<39:32>(v6945)
  t516 = extract<31:24>(v6945)
  t517 = extract<23:16>(v6945)
  t518 = extract<15:8>(v6945)
  t519 = extract<63:56>(v7122)
  t520 = extract<55:48>(v7122)
  t521 = extract<47:40>(v7122)
  t522 = extract<39:32>(v7122)
  t523 = extract<31:24>(v7122)
  t524 = extract<23:16>(v7122)
  t525 = extract<15:8>(v7122)
  t526 = extract<31:0>(v7141)
  t527 = (v7143 & 0xfffffff)
  t528 = extract<31:0>(v7158)
  t529 = (v7167 | 0xfffff)
  t530 = extract<31:0>((0xffffffffffffffff + v6748))
  t531 = (v7178 & 0xfffffff)
  t532 = (v7183 - 0xfffffff)
  t533 = (v7148 - v7183)
  t534 = (extract<31:0>(v7158) + extract<31:0>(v7206))
  t535 = extract<31:0>((v7226 + v7165))
  t536 = (v7234 - v7170)
  t537 = (v7239 - extract<31:0>(v7223))
  t538 = (extract<31:0>(v7181) & 0xfffffff)
  t539 = (v7234 & 0xfffffff)
  t540 = (v7248 & 0xfffffff)
  t541 = (v7225 & 0xfffffff)
  t542 = (v7283 - 0xfffff)
  t543 = (v7291 - v7283)
  t544 = (v7170 + extract<31:0>(v7223))
  t545 = -(v7342)
  t546 = (v7351 & 0xff00001)
  t547 = ((((v7317 == 1) ? 0x1 : 0x0) | (((v7204 == 0) ? 0x1 : 0x0) & ((v7304 == 1) ? 0x1 : 0x0))) - (((((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0) & ((v7365 == 1) ? 0x1 : 0x0)) | (((~(v7334) & ~(v7338)) == 1) ? 0x1 : 0x0)))
  t548 = zext<?>(v7391)
  t549 = extract<63:56>(v7461)
  t550 = extract<55:48>(v7461)
  t551 = extract<47:40>(v7461)
  t552 = extract<39:32>(v7461)
  t553 = extract<31:24>(v7461)
  t554 = extract<23:16>(v7461)
  t555 = extract<15:8>(v7461)
  t556 = extract<63:56>(v7541)
  t557 = extract<55:48>(v7541)
  t558 = extract<47:40>(v7541)
  t559 = extract<39:32>(v7541)
  t560 = extract<31:24>(v7541)
  t561 = extract<23:16>(v7541)
  t562 = extract<15:8>(v7541)
  t563 = extract<63:56>(v7605)
  t564 = extract<55:48>(v7605)
  t565 = extract<47:40>(v7605)
  t566 = extract<39:32>(v7605)
  t567 = extract<31:24>(v7605)
  t568 = extract<23:16>(v7605)
  t569 = extract<15:8>(v7605)
  t570 = extract<63:56>(v7766)
  t571 = extract<55:48>(v7766)
  t572 = extract<47:40>(v7766)
  t573 = extract<39:32>(v7766)
  t574 = extract<31:24>(v7766)
  t575 = extract<23:16>(v7766)
  t576 = extract<15:8>(v7766)
  t577 = extract<63:56>(v7837)
  t578 = extract<55:48>(v7837)
  t579 = extract<47:40>(v7837)
  t580 = extract<39:32>(v7837)
  t581 = extract<31:24>(v7837)
  t582 = extract<23:16>(v7837)
  t583 = extract<15:8>(v7837)
  t584 = extract<63:56>(v8398)
  t585 = extract<55:48>(v8398)
  t586 = extract<47:40>(v8398)
  t587 = extract<39:32>(v8398)
  t588 = extract<31:24>(v8398)
  t589 = extract<23:16>(v8398)
  t590 = extract<15:8>(v8398)
  t591 = extract<63:56>(v8411)
  t592 = extract<55:48>(v8411)
  t593 = extract<47:40>(v8411)
  t594 = extract<39:32>(v8411)
  t595 = extract<31:24>(v8411)
  t596 = extract<23:16>(v8411)
  t597 = extract<15:8>(v8411)
  t598 = extract<63:56>(v7005)
  t599 = extract<55:48>(v7005)
  t600 = extract<47:40>(v7005)
  t601 = extract<39:32>(v7005)
  t602 = extract<31:24>(v7005)
  t603 = extract<23:16>(v7005)
  t604 = extract<15:8>(v7005)
  t605 = extract<63:56>(v8435)
  t606 = extract<55:48>(v8435)
  t607 = extract<47:40>(v8435)
  t608 = extract<39:32>(v8435)
  t609 = extract<31:24>(v8435)
  t610 = extract<23:16>(v8435)
  t611 = extract<15:8>(v8435)
  t612 = extract<63:56>(v8448)
  t613 = extract<55:48>(v8448)
  t614 = extract<47:40>(v8448)
  t615 = extract<39:32>(v8448)
  t616 = extract<31:24>(v8448)
  t617 = extract<23:16>(v8448)
  t618 = extract<15:8>(v8448)
  t619 = extract<63:56>(v8461)
  t620 = extract<55:48>(v8461)
  t621 = extract<47:40>(v8461)
  t622 = extract<39:32>(v8461)
  t623 = extract<31:24>(v8461)
  t624 = extract<23:16>(v8461)
  t625 = extract<15:8>(v8461)
  t626 = extract<63:56>(v8474)
  t627 = extract<55:48>(v8474)
  t628 = extract<47:40>(v8474)
  t629 = extract<39:32>(v8474)
  t630 = extract<31:24>(v8474)
  t631 = extract<23:16>(v8474)
  t632 = extract<15:8>(v8474)
  t633 = extract<63:56>(v8489)
  t634 = extract<55:48>(v8489)
  t635 = extract<47:40>(v8489)
  t636 = extract<39:32>(v8489)
  t637 = extract<31:24>(v8489)
  t638 = extract<23:16>(v8489)
  t639 = extract<15:8>(v8489)
  t640 = extract<63:56>(v8621)
  t641 = extract<55:48>(v8621)
  t642 = extract<47:40>(v8621)
  t643 = extract<39:32>(v8621)
  t644 = extract<31:24>(v8621)
  t645 = extract<23:16>(v8621)
  t646 = extract<15:8>(v8621)
  t647 = extract<63:56>(v8725)
  t648 = extract<55:48>(v8725)
  t649 = extract<47:40>(v8725)
  t650 = extract<39:32>(v8725)
  t651 = extract<31:24>(v8725)
  t652 = extract<23:16>(v8725)
  t653 = extract<15:8>(v8725)
  t654 = extract<63:56>(v8860)
  t655 = extract<55:48>(v8860)
  t656 = extract<47:40>(v8860)
  t657 = extract<39:32>(v8860)
  t658 = extract<31:24>(v8860)
  t659 = extract<23:16>(v8860)
  t660 = extract<15:8>(v8860)
  t661 = extract<7:0>(v9157)
  t662 = zext<?>(v9181)
  t663 = zext<?>(v9187)
  t664 = concat(v9187, v9187)
  t665 = (v9107 - 0x40)
  t666 = (v9107 - 0x320)
  t667 = extract<63:56>(v9153)
  t668 = extract<55:48>(v9153)
  t669 = extract<47:40>(v9153)
  t670 = extract<39:32>(v9153)
  t671 = extract<31:24>(v9153)
  t672 = extract<23:16>(v9153)
  t673 = extract<15:8>(v9153)
  t674 = extract<63:56>(v9107)
  t675 = extract<55:48>(v9107)
  t676 = extract<47:40>(v9107)
  t677 = extract<39:32>(v9107)
  t678 = extract<31:24>(v9107)
  t679 = extract<23:16>(v9107)
  t680 = extract<15:8>(v9107)
  t681 = extract<63:56>(v9187)
  t682 = extract<55:48>(v9187)
  t683 = extract<47:40>(v9187)
  t684 = extract<39:32>(v9187)
  t685 = extract<31:24>(v9187)
  t686 = extract<23:16>(v9187)
  t687 = extract<15:8>(v9187)
  t688 = extract<63:56>(v9101)
  t689 = extract<55:48>(v9101)
  t690 = extract<47:40>(v9101)
  t691 = extract<39:32>(v9101)
  t692 = extract<31:24>(v9101)
  t693 = extract<23:16>(v9101)
  t694 = extract<15:8>(v9101)
  t695 = extract<63:56>(v9179)
  t696 = extract<55:48>(v9179)
  t697 = extract<47:40>(v9179)
  t698 = extract<39:32>(v9179)
  t699 = extract<31:24>(v9179)
  t700 = extract<23:16>(v9179)
  t701 = extract<15:8>(v9179)
  t702 = extract<63:56>(v9151)
  t703 = extract<55:48>(v9151)
  t704 = extract<47:40>(v9151)
  t705 = extract<39:32>(v9151)
  t706 = extract<31:24>(v9151)
  t707 = extract<23:16>(v9151)
  t708 = extract<15:8>(v9151)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c17ac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e69412: mov rbp, rsp
    rbp = v2770;

    // 0x141e6941c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e69427: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e69430: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141e69439: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141e69445: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141e69454: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141e69463: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141e6946b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141e69473: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141e694b3: sub rcx, r15
    rcx = t1;

    // 0x141e694ba: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141e694c6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141e694d5: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141e694e4: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141e694f0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141e694ff: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e69512: mov r8, rsi
    r8 = v3028;

    // 0x141e69515: xor r8, rdi
    r8 = v3030;

    // 0x141e6951c: mov rcx, r8
    rcx = v3041;

    // 0x141e69523: mov rdx, r8
    rdx = v3041;

    // 0x141e6953e: mov r9, rsi
    r9 = v3028;

    // 0x141e69541: xor r9, r8
    r9 = v3081;

    // 0x141e69548: mov rcx, r9
    rcx = v3092;

    // 0x141e6954f: mov rdi, r9
    rdi = v3092;

    // 0x141e6957a: mov r8, rsi
    r8 = v3028;

    // 0x141e6957d: xor r8, rdx
    r8 = v3148;

    // 0x141e69584: mov rcx, r8
    rcx = v3159;

    // 0x141e6958b: mov r11, r8
    r11 = v3159;

    // 0x141e695b6: mov rdx, r10
    rdx = v2844;

    // 0x141e695c1: add rax, rdx
    rax = t2;

    // 0x141e695e1: mov r8, rbx
    r8 = v3268;

    // 0x141e695e4: mov rax, r15
    rax = v2947;

    // 0x141e695ff: add r11, r10
    r11 = v3290;

    // 0x141e69605: or rcx, r9
    rcx = v3141;

    // 0x141e69616: xor rsi, r9
    rsi = v3316;

    // 0x141e6961d: mov rcx, rsi
    rcx = v3325;

    // 0x141e69624: mov r15, rsi
    r15 = v3325;

    // 0x141e6964e: imul r11, rdi
    r11 = v3292;

    // 0x141e69662: mov rcx, r10
    rcx = v3290;

    // 0x141e69686: mov rsi, rax
    rsi = v3274;

    // 0x141e696b4: mov rax, rdx
    rax = v3462;

    // 0x141e696cc: mov r14, rbx
    r14 = v3268;

    // 0x141e696ff: or r11, r12
    r11 = v3646;

    // 0x141e6976a: or r11, rcx
    r11 = v3797;

    // 0x141e69777: mov r15, r11
    r15 = v3813;

    // 0x141e6977a: xor r15, r14
    r15 = v3820;

    // 0x141e69781: mov rcx, r15
    rcx = v3831;

    // 0x141e69788: mov rbx, r15
    rbx = v3831;

    // 0x141e697a3: mov r12, r11
    r12 = v3813;

    // 0x141e697a6: xor r12, r15
    r12 = v3871;

    // 0x141e697ad: mov rcx, r12
    rcx = v3882;

    // 0x141e697b4: mov r14, r12
    r14 = v3882;

    // 0x141e697d2: mov r12, r11
    r12 = v3813;

    // 0x141e697d5: xor r12, r15
    r12 = v3929;

    // 0x141e697dc: mov rcx, r12
    rcx = v3940;

    // 0x141e697e3: mov r13, r12
    r13 = v3940;

    // 0x141e69814: or r15, rcx
    r15 = v3971;

    // 0x141e69825: xor r11, r15
    r11 = v4021;

    // 0x141e6982c: mov rcx, r11
    rcx = v4030;

    // 0x141e69833: mov r12, r11
    r12 = v4030;

    // 0x141e69861: mov rdi, rcx
    rdi = v4098;

    // 0x141e69864: mov rdx, rsi
    rdx = v3464;

    // 0x141e69867: mov rsi, qword ptr [rbp - 8]
    rsi = v2831;

    // 0x141e6987e: imul r9, rdi
    r9 = v3450;

    // 0x141e69882: mov r11, rdi
    r11 = v4105;

    // 0x141e69888: mov r12, qword ptr [rbp - 0x18]
    r12 = v2934;

    // 0x141e69890: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3013;

    // 0x141e698a5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2874;

    // 0x141e698ac: mov r9, qword ptr [rbp - 0x88]
    r9 = v2844;

    // 0x141e698b6: mov rdi, r10
    rdi = v4183;

    // 0x141e698c9: mov rdi, r9
    rdi = v4181;

    // 0x141e698cc: mov r14, r9
    r14 = v4181;

    // 0x141e698d2: mov r13, rdx
    r13 = v4107;

    // 0x141e698e5: imul r8, r11
    r8 = v4203;

    // 0x141e698e9: mov r9, r11
    r9 = v4141;

    // 0x141e698fd: mov rax, rbx
    rax = v4172;

    // 0x141e69912: mov r15, rax
    r15 = v4263;

    // 0x141e69918: mov r8, r13
    r8 = v4223;

    // 0x141e6991e: mov rax, rdx
    rax = v4265;

    // 0x141e69952: imul rdi, rbx
    rdi = v4326;

    // 0x141e69969: imul r11, r9
    r11 = v4353;

    // 0x141e6997e: add rdi, rdx
    rdi = v4422;

    // 0x141e69981: mov rax, qword ptr [rcx + r13]
    rax = v4157;

    // 0x141e69996: mov r11, qword ptr [rcx + rdi]
    r11 = v4157;

    // 0x141e699c4: mov rax, qword ptr [rbp - 0x10]
    rax = v3421;

    // 0x141e699db: imul rdx, rbx
    rdx = v4478;

    // 0x141e699f6: imul rdi, r9
    rdi = v4507;

    // 0x141e69a17: mov rsi, r15
    rsi = v4289;

    // 0x141e69a3e: add r15, rdx
    r15 = v4624;

    // 0x141e69a4e: mov r13, rsi
    r13 = v4594;

    // 0x141e69a6c: mov rdx, r11
    rdx = v4457;

    // 0x141e69a6f: and rdx, rcx
    rdx = t3;

    // 0x141e69a76: lea rsi, [r11 + rax]
    rsi = t4;

    // 0x141e69a7a: and rsi, rcx
    rsi = t5;

    // 0x141e69a81: mov rcx, r11
    rcx = v4457;

    // 0x141e69a84: shr rcx, 0x21
    rcx = t6;

    // 0x141e69a8f: adc eax, ecx
    rax = t7;

    // 0x141e69a91: shl rax, 0x21
    rax = t8;

    // 0x141e69a95: or rax, rsi
    rax = t9;

    // 0x141e69aa2: mov rsi, rax
    rsi = v4744;

    // 0x141e69aa5: xor rsi, rdx
    rsi = t10;

    // 0x141e69aa8: imul rsi, rdx
    rsi = t11;

    // 0x141e69aac: mov rcx, rsi
    rcx = v4762;

    // 0x141e69aaf: shr rcx, 0x3c
    rcx = t12;

    // 0x141e69ab3: mov r11, rsi
    r11 = v4762;

    // 0x141e69ab6: shr r11, 0x20
    r11 = t13;

    // 0x141e69aba: shr r11, cl
    r11 = t14;

    // 0x141e69abd: xor r11, rsi
    r11 = t15;

    // 0x141e69ac0: imul r11, rdx
    r11 = t16;

    // 0x141e69ace: mov rsi, rax
    rsi = v4744;

    // 0x141e69ad1: xor rsi, rdx
    rsi = t17;

    // 0x141e69ad4: imul rsi, rdx
    rsi = t18;

    // 0x141e69ad8: mov rcx, rsi
    rcx = v4813;

    // 0x141e69adb: shr rcx, 0x3c
    rcx = t19;

    // 0x141e69adf: mov rdi, rsi
    rdi = v4813;

    // 0x141e69ae2: shr rdi, 0x20
    rdi = t20;

    // 0x141e69ae6: shr rdi, cl
    rdi = t21;

    // 0x141e69ae9: xor rdi, rsi
    rdi = t22;

    // 0x141e69aec: mov r10, rdi
    r10 = v4842;

    // 0x141e69af9: mov rdi, rax
    rdi = v4744;

    // 0x141e69afc: xor rdi, rsi
    rdi = t23;

    // 0x141e69aff: imul rdi, rsi
    rdi = t24;

    // 0x141e69b03: mov rcx, rdi
    rcx = v4862;

    // 0x141e69b06: shr rcx, 0x3c
    rcx = t25;

    // 0x141e69b0a: mov r14, rdi
    r14 = v4862;

    // 0x141e69b0d: shr r14, 0x20
    r14 = t26;

    // 0x141e69b11: shr r14, cl
    r14 = t27;

    // 0x141e69b14: imul r10, rdx
    r10 = t28;

    // 0x141e69b18: xor r14, rdi
    r14 = t29;

    // 0x141e69b1b: imul r14, rsi
    r14 = t30;

    // 0x141e69b1f: xor r10, r11
    r10 = t31;

    // 0x141e69b33: add rsi, r10
    rsi = t32;

    // 0x141e69b36: xor r14, r11
    r14 = t33;

    // 0x141e69b45: xor rdi, r14
    rdi = t34;

    // 0x141e69b48: setne cl
    rcx = t35;

    // 0x141e69b5c: mov r14, rax
    r14 = v4744;

    // 0x141e69b5f: xor r14, rdx
    r14 = t36;

    // 0x141e69b62: imul r14, rdx
    r14 = t37;

    // 0x141e69b66: mov rcx, r14
    rcx = v4981;

    // 0x141e69b69: shr rcx, 0x3c
    rcx = t38;

    // 0x141e69b6d: mov r12, r14
    r12 = v4981;

    // 0x141e69b70: shr r12, 0x20
    r12 = t39;

    // 0x141e69b74: shr r12, cl
    r12 = t40;

    // 0x141e69b77: xor r12, r14
    r12 = t41;

    // 0x141e69b7a: imul r12, rdx
    r12 = t42;

    // 0x141e69b7e: xor r12, r11
    r12 = t43;

    // 0x141e69b8d: xor rcx, r12
    rcx = t44;

    // 0x141e69b90: setne dl
    rdx = t45;

    // 0x141e69b99: or rcx, rdi
    rcx = t46;

    // 0x141e69b9c: sete dl
    rdx = t47;

    // 0x141e69ba9: xor rax, rdi
    rax = t48;

    // 0x141e69bac: imul rax, rdi
    rax = t49;

    // 0x141e69bb0: mov rcx, rax
    rcx = v5082;

    // 0x141e69bb3: shr rcx, 0x3c
    rcx = t50;

    // 0x141e69bb7: mov r14, rax
    r14 = v5082;

    // 0x141e69bba: shr r14, 0x20
    r14 = t51;

    // 0x141e69bbe: shr r14, cl
    r14 = t52;

    // 0x141e69bc1: xor r14, rax
    r14 = t53;

    // 0x141e69bc4: imul r14, rdi
    r14 = t54;

    // 0x141e69bc8: xor r14, r11
    r14 = t55;

    // 0x141e69bda: setne cl
    rcx = t56;

    // 0x141e69be9: sete al
    rax = t57;

    // 0x141e69bec: and eax, edx
    rax = t58;

    // 0x141e69bee: mov r9, rax
    r9 = v5164;

    // 0x141e69c02: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2870;

    // 0x141e69c09: mov rdi, r12
    rdi = v5186;

    // 0x141e69c0c: xor rdi, rdx
    rdi = v5184;

    // 0x141e69c13: mov rcx, rdi
    rcx = v5197;

    // 0x141e69c1a: mov rax, rdi
    rax = v5197;

    // 0x141e69c31: mov r14, r12
    r14 = v5186;

    // 0x141e69c34: xor r14, r11
    r14 = v5233;

    // 0x141e69c3b: mov rcx, r14
    rcx = v5244;

    // 0x141e69c42: mov rdi, r14
    rdi = v5244;

    // 0x141e69c64: mov r11, r12
    r11 = v5186;

    // 0x141e69c67: xor r11, rdx
    r11 = v5295;

    // 0x141e69c6e: mov rcx, r11
    rcx = v5306;

    // 0x141e69c75: mov r14, r11
    r14 = v5306;

    // 0x141e69c8c: mov rdi, rcx
    rdi = v5337;

    // 0x141e69cb4: imul rsi, r9
    rsi = t59;

    // 0x141e69cca: mov r11, r12
    r11 = v5186;

    // 0x141e69ccd: xor r11, rdi
    r11 = v5415;

    // 0x141e69cd4: mov rcx, r11
    rcx = v5426;

    // 0x141e69cdb: mov r14, r11
    r14 = v5426;

    // 0x141e69d0d: mov r9, rcx
    r9 = v5497;

    // 0x141e69d1e: mov rdi, r12
    rdi = v5186;

    // 0x141e69d21: xor rdi, rdx
    rdi = v5517;

    // 0x141e69d28: mov rcx, rdi
    rcx = v5528;

    // 0x141e69d2f: mov r11, rdi
    r11 = v5528;

    // 0x141e69d4a: mov rax, r11
    rax = v5568;

    // 0x141e69d4d: sub rax, rsi
    rax = t60;

    // 0x141e69d5a: add rdx, rax
    rdx = t61;

    // 0x141e69d6b: mov r9, qword ptr [rbp - 0x28]
    r9 = v3000;

    // 0x141e69d6f: mov r11, r9
    r11 = v5612;

    // 0x141e69d72: xor r11, rax
    r11 = t62;

    // 0x141e69d75: imul r11, rax
    r11 = t63;

    // 0x141e69d79: mov rcx, r11
    rcx = v5623;

    // 0x141e69d7c: shr rcx, 0x3c
    rcx = t64;

    // 0x141e69d80: mov rdi, r11
    rdi = v5623;

    // 0x141e69d83: shr rdi, 0x20
    rdi = t65;

    // 0x141e69d87: shr rdi, cl
    rdi = t66;

    // 0x141e69d8a: add rdx, rsi
    rdx = v5395;

    // 0x141e69d8d: xor rdi, r11
    rdi = t67;

    // 0x141e69d90: imul rdi, rax
    rdi = t68;

    // 0x141e69d9e: mov r11, r9
    r11 = v5612;

    // 0x141e69da1: xor r11, rsi
    r11 = t69;

    // 0x141e69da4: imul r11, rsi
    r11 = t70;

    // 0x141e69da8: mov rcx, r11
    rcx = v5682;

    // 0x141e69dab: shr rcx, 0x3c
    rcx = t71;

    // 0x141e69daf: mov rax, r11
    rax = v5682;

    // 0x141e69db2: shr rax, 0x20
    rax = t72;

    // 0x141e69db6: shr rax, cl
    rax = t73;

    // 0x141e69db9: xor rax, r11
    rax = t74;

    // 0x141e69dbc: imul rax, rsi
    rax = t75;

    // 0x141e69dc0: xor rdi, rax
    rdi = t76;

    // 0x141e69dcd: xor rsi, rdi
    rsi = t77;

    // 0x141e69dda: mov r11, r9
    r11 = v5612;

    // 0x141e69ddd: xor r11, rdi
    r11 = t78;

    // 0x141e69de0: imul r11, rdi
    r11 = t79;

    // 0x141e69de4: mov rcx, r11
    rcx = v5749;

    // 0x141e69de7: shr rcx, 0x3c
    rcx = t80;

    // 0x141e69deb: mov r14, r11
    r14 = v5749;

    // 0x141e69dee: shr r14, 0x20
    r14 = t81;

    // 0x141e69df2: shr r14, cl
    r14 = t82;

    // 0x141e69df5: xor r14, r11
    r14 = t83;

    // 0x141e69df8: imul r14, rdi
    r14 = t84;

    // 0x141e69dfc: xor r14, rax
    r14 = t85;

    // 0x141e69e09: xor rcx, r14
    rcx = t86;

    // 0x141e69e0c: mov rdi, r13
    rdi = v4653;

    // 0x141e69e26: sub r13, rdx
    r13 = t87;

    // 0x141e69e29: imul r13, r10
    r13 = v5829;

    // 0x141e69e2d: or rcx, rsi
    rcx = t88;

    // 0x141e69e30: sete sil
    rsi = t89;

    // 0x141e69e3e: mov r14, r9
    r14 = v5612;

    // 0x141e69e41: xor r14, r11
    r14 = t90;

    // 0x141e69e44: imul r14, r11
    r14 = t91;

    // 0x141e69e48: mov rcx, r14
    rcx = v5861;

    // 0x141e69e4b: shr rcx, 0x3c
    rcx = t92;

    // 0x141e69e4f: mov r12, r14
    r12 = v5861;

    // 0x141e69e52: shr r12, 0x20
    r12 = t93;

    // 0x141e69e56: shr r12, cl
    r12 = t94;

    // 0x141e69e59: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4527;

    // 0x141e69e61: xor r12, r14
    r12 = t95;

    // 0x141e69e64: imul r12, r11
    r12 = t96;

    // 0x141e69e68: and bl, sil
    rbx = t97;

    // 0x141e69e6b: xor r12, rax
    r12 = t98;

    // 0x141e69e7d: sete sil
    rsi = t99;

    // 0x141e69e81: mov r8, rsi
    r8 = v5945;

    // 0x141e69e8e: xor r9, rsi
    r9 = t100;

    // 0x141e69e91: imul r9, rsi
    r9 = t101;

    // 0x141e69e95: mov rcx, r9
    rcx = v5958;

    // 0x141e69e98: shr rcx, 0x3c
    rcx = t102;

    // 0x141e69e9c: mov r10, r9
    r10 = v5958;

    // 0x141e69e9f: shr r10, 0x20
    r10 = t103;

    // 0x141e69ea3: shr r10, cl
    r10 = t104;

    // 0x141e69ea6: movzx ecx, bl
    rcx = t105;

    // 0x141e69ea9: and r8d, ecx
    r8 = t106;

    // 0x141e69eac: mov rbx, r8
    rbx = v5992;

    // 0x141e69eb3: xor r10, r9
    r10 = t107;

    // 0x141e69eb6: imul r10, rsi
    r10 = t108;

    // 0x141e69eba: xor r10, rax
    r10 = t109;

    // 0x141e69ebd: sub r10, rdx
    r10 = t110;

    // 0x141e69ec0: sub r10, r13
    r10 = t111;

    // 0x141e69ecd: mov r11, qword ptr [rbp - 0x78]
    r11 = v4457;

    // 0x141e69ed1: mov r9, r11
    r9 = v6048;

    // 0x141e69ed4: xor r9, rax
    r9 = t112;

    // 0x141e69ed7: imul r9, rax
    r9 = t113;

    // 0x141e69edb: mov rcx, r9
    rcx = v6059;

    // 0x141e69ede: shr rcx, 0x3c
    rcx = t114;

    // 0x141e69ee2: mov r8, r9
    r8 = v6059;

    // 0x141e69ee5: shr r8, 0x20
    r8 = t115;

    // 0x141e69ee9: shr r8, cl
    r8 = t116;

    // 0x141e69ef6: add rsi, r10
    rsi = t117;

    // 0x141e69ef9: xor r8, r9
    r8 = t118;

    // 0x141e69efc: imul r8, rax
    r8 = t119;

    // 0x141e69f0a: mov r9, r11
    r9 = v6048;

    // 0x141e69f0d: mov r14, r11
    r14 = v6048;

    // 0x141e69f10: xor r9, rax
    r9 = t120;

    // 0x141e69f13: imul r9, rax
    r9 = t121;

    // 0x141e69f17: mov rcx, r9
    rcx = v6122;

    // 0x141e69f1a: shr rcx, 0x3c
    rcx = t122;

    // 0x141e69f1e: mov r10, r9
    r10 = v6122;

    // 0x141e69f21: shr r10, 0x20
    r10 = t123;

    // 0x141e69f25: shr r10, cl
    r10 = t124;

    // 0x141e69f28: xor r10, r9
    r10 = t125;

    // 0x141e69f2b: imul r10, rax
    r10 = t126;

    // 0x141e69f2f: xor r10, r8
    r10 = t127;

    // 0x141e69f3c: xor r11, r10
    r11 = t128;

    // 0x141e69f49: mov r9, r14
    r9 = v6113;

    // 0x141e69f4c: mov r12, r14
    r12 = v6113;

    // 0x141e69f4f: xor r9, rax
    r9 = t129;

    // 0x141e69f52: imul r9, rax
    r9 = t130;

    // 0x141e69f56: mov rcx, r9
    rcx = v6191;

    // 0x141e69f59: shr rcx, 0x3c
    rcx = t131;

    // 0x141e69f5d: mov r10, r9
    r10 = v6191;

    // 0x141e69f60: shr r10, 0x20
    r10 = t132;

    // 0x141e69f64: shr r10, cl
    r10 = t133;

    // 0x141e69f67: xor r10, r9
    r10 = t134;

    // 0x141e69f6a: imul r10, rax
    r10 = t135;

    // 0x141e69f6e: xor r10, r8
    r10 = t136;

    // 0x141e69f7b: xor rcx, r10
    rcx = t137;

    // 0x141e69f7e: imul rsi, rbx
    rsi = t138;

    // 0x141e69f85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2934;

    // 0x141e69f8c: lea rax, [rsi + r13]
    rax = t139;

    // 0x141e69f97: lea r10, [rax + rdx]
    r10 = t140;

    // 0x141e69fa5: sub r9, r10
    r9 = t141;

    // 0x141e69fb4: or rcx, r11
    rcx = t142;

    // 0x141e69fb7: sete r11b
    r11 = t143;

    // 0x141e69fc5: mov r15, r12
    r15 = v6182;

    // 0x141e69fc8: mov rax, r12
    rax = v6182;

    // 0x141e69fcb: xor r15, r14
    r15 = t144;

    // 0x141e69fce: imul r15, r14
    r15 = t145;

    // 0x141e69fd2: mov rcx, r15
    rcx = v6326;

    // 0x141e69fd5: shr rcx, 0x3c
    rcx = t146;

    // 0x141e69fd9: mov r12, r15
    r12 = v6326;

    // 0x141e69fdc: shr r12, 0x20
    r12 = t147;

    // 0x141e69fe0: shr r12, cl
    r12 = t148;

    // 0x141e69fe3: xor r12, r15
    r12 = t149;

    // 0x141e69fe6: imul r12, r14
    r12 = t150;

    // 0x141e69fea: and r11b, bl
    r11 = t151;

    // 0x141e69fed: xor r12, r8
    r12 = t152;

    // 0x141e6a000: sete r14b
    r14 = t153;

    // 0x141e6a00e: xor rax, rdi
    rax = t154;

    // 0x141e6a011: imul rax, rdi
    rax = t155;

    // 0x141e6a015: mov rcx, rax
    rcx = v6408;

    // 0x141e6a018: shr rcx, 0x3c
    rcx = t156;

    // 0x141e6a01c: mov r12, rax
    r12 = v6408;

    // 0x141e6a01f: shr r12, 0x20
    r12 = t157;

    // 0x141e6a023: shr r12, cl
    r12 = t158;

    // 0x141e6a02d: xor r12, rax
    r12 = t159;

    // 0x141e6a030: imul r12, rdi
    r12 = t160;

    // 0x141e6a034: xor r12, r8
    r12 = t161;

    // 0x141e6a037: sub r12, rdx
    r12 = t162;

    // 0x141e6a03a: sub r12, r13
    r12 = t163;

    // 0x141e6a03d: sub r12, rsi
    r12 = t164;

    // 0x141e6a040: sub r12, r9
    r12 = v6480;

    // 0x141e6a04d: add rcx, r12
    rcx = t165;

    // 0x141e6a050: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4247;

    // 0x141e6a061: add r10, r9
    r10 = v6275;

    // 0x141e6a064: add r10, rcx
    r10 = v6530;

    // 0x141e6a071: sub rsi, r10
    rsi = t166;

    // 0x141e6a074: add rdx, qword ptr [rbp - 0xd0]
    rdx = t167;

    // 0x141e6a07b: add rdx, qword ptr [rbp - 0xd8]
    rdx = t168;

    // 0x141e6a082: add rdx, r9
    rdx = v6564;

    // 0x141e6a085: add rdx, rcx
    rdx = v6572;

    // 0x141e6a092: add rax, rdx
    rax = t169;

    // 0x141e6a099: mov rbx, rdi
    rbx = v6508;

    // 0x141e6a0a0: add rax, rsi
    rax = v6590;

    // 0x141e6a0b4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2844;

    // 0x141e6a0cd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3234;

    // 0x141e6a0d1: lea rdx, [rcx + rax]
    rdx = t170;

    // 0x141e6a0d5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5164;

    // 0x141e6a0dc: imul rdx, r9
    rdx = t171;

    // 0x141e6a0e0: sub rsi, rdx
    rsi = t172;

    // 0x141e6a0e3: mov r8, rsi
    r8 = v6669;

    // 0x141e6a0f0: add rsi, r8
    rsi = t173;

    // 0x141e6a0f3: sub rax, rdx
    rax = t174;

    // 0x141e6a0f6: mov r8, qword ptr [rbp - 0x48]
    r8 = v3219;

    // 0x141e6a0fa: add r8, rax
    r8 = t175;

    // 0x141e6a0fd: add rax, rcx
    rax = t176;

    // 0x141e6a10e: add rdx, rcx
    rdx = t177;

    // 0x141e6a111: mov r11, qword ptr [rbp - 0x30]
    r11 = v2874;

    // 0x141e6a11e: mov r10, qword ptr [rbp - 0x100]
    r10 = v4442;

    // 0x141e6a125: mov rdi, r10
    rdi = v6748;

    // 0x141e6a128: shr rdi, cl
    rdi = t178;

    // 0x141e6a130: mov rcx, r8
    rcx = v6699;

    // 0x141e6a133: add rdi, r8
    rdi = t179;

    // 0x141e6a136: mov r8, qword ptr [rbp - 0x50]
    r8 = v2818;

    // 0x141e6a13a: add rcx, r8
    rcx = t180;

    // 0x141e6a13d: sub rcx, rsi
    rcx = v6775;

    // 0x141e6a140: sub rdi, rsi
    rdi = v6765;

    // 0x141e6a143: sub rax, rsi
    rax = v6707;

    // 0x141e6a146: add rdx, rsi
    rdx = v6721;

    // 0x141e6a149: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5992;

    // 0x141e6a14d: or rsi, qword ptr [rbp - 0xb8]
    rsi = t181;

    // 0x141e6a154: imul rcx, rsi
    rcx = t182;

    // 0x141e6a158: mov r12, rsi
    r12 = v6817;

    // 0x141e6a15b: sub rdi, rcx
    rdi = t183;

    // 0x141e6a15e: sub rax, rcx
    rax = t184;

    // 0x141e6a161: add rdx, rcx
    rdx = t185;

    // 0x141e6a164: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6287;

    // 0x141e6a16c: sub rax, rdi
    rax = v6838;

    // 0x141e6a16f: add rdx, rdi
    rdx = v6846;

    // 0x141e6a17c: add rcx, rdx
    rcx = t186;

    // 0x141e6a17f: or rbx, r14
    rbx = v6439;

    // 0x141e6a186: add rcx, rax
    rcx = v6878;

    // 0x141e6a19a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x141e6a19e: sub rax, rdx
    rax = t187;

    // 0x141e6a1ab: add rcx, rax
    rcx = t188;

    // 0x141e6a1ae: mov r14, r12
    r14 = v6828;

    // 0x141e6a1b1: imul rcx, r12
    rcx = t189;

    // 0x141e6a1b5: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2987;

    // 0x141e6a1bc: mov r12, r15
    r12 = v6951;

    // 0x141e6a1bf: sub r12, rdx
    r12 = t190;

    // 0x141e6a1c2: sub r12, rcx
    r12 = t191;

    // 0x141e6a1c9: add r12, rcx
    r12 = v6947;

    // 0x141e6a1cc: add rdx, r12
    rdx = t192;

    // 0x141e6a1cf: neg r12
    r12 = t193;

    // 0x141e6a1d2: mov r11, rbx
    r11 = v6886;

    // 0x141e6a1d9: add r12, rdx
    r12 = v6983;

    // 0x141e6a1dc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5475;

    // 0x141e6a1ea: mov rcx, r8
    rcx = v6773;

    // 0x141e6a1ed: mov r8, qword ptr [rbp - 0x78]
    r8 = v4457;

    // 0x141e6a1f1: sub rcx, r8
    rcx = t194;

    // 0x141e6a200: and eax, r9d
    rax = t195;

    // 0x141e6a203: mov rdx, rbx
    rdx = v6886;

    // 0x141e6a20a: or rdx, rsi
    rdx = v6854;

    // 0x141e6a20d: mov rsi, rdx
    rsi = v7071;

    // 0x141e6a210: mov r13, rdx
    r13 = v7071;

    // 0x141e6a217: or rsi, r14
    rsi = v6945;

    // 0x141e6a21e: or rsi, rax
    rsi = t196;

    // 0x141e6a221: imul rsi, rcx
    rsi = t197;

    // 0x141e6a225: add rsi, r8
    rsi = t198;

    // 0x141e6a22c: mov rdi, r10
    rdi = v6748;

    // 0x141e6a22f: mov r8d, edi
    r8 = t199;

    // 0x141e6a237: and r8d, ecx
    r8 = t200;

    // 0x141e6a23a: mov rsi, r10
    rsi = v6748;

    // 0x141e6a23d: shr rsi, 0x1c
    rsi = t201;

    // 0x141e6a246: mov eax, esi
    rax = t202;

    // 0x141e6a248: or eax, edx
    rax = t203;

    // 0x141e6a24a: lea r9d, [r10 - 1]
    r9 = t204;

    // 0x141e6a24e: mov rbx, r10
    rbx = v6748;

    // 0x141e6a251: and r9d, ecx
    r9 = t205;

    // 0x141e6a259: setne dil
    rdi = t206;

    // 0x141e6a262: seta cl
    rcx = t207;

    // 0x141e6a265: add esi, edi
    rsi = t208;

    // 0x141e6a267: lea r8d, [rsi + rdx]
    r8 = t209;

    // 0x141e6a26b: mov r9d, r8d
    r9 = t209;

    // 0x141e6a26e: sub r8d, eax
    r8 = t210;

    // 0x141e6a271: sub r8d, ecx
    r8 = t211;

    // 0x141e6a274: mov r10d, r8d
    r10 = t211;

    // 0x141e6a277: shl r8, 0x1c
    r8 = t212;

    // 0x141e6a27b: and ebx, 0xfffffff
    rbx = t213;

    // 0x141e6a281: or rbx, r8
    rbx = t214;

    // 0x141e6a28a: and r9d, r8d
    r9 = t215;

    // 0x141e6a28d: and r10d, r8d
    r10 = t216;

    // 0x141e6a296: sete sil
    rsi = t217;

    // 0x141e6a29a: and dil, sil
    rdi = t218;

    // 0x141e6a2a0: setb dl
    rdx = t219;

    // 0x141e6a2a3: or dl, dil
    rdx = t220;

    // 0x141e6a2a9: seta sil
    rsi = t221;

    // 0x141e6a2ad: add eax, ecx
    rax = t222;

    // 0x141e6a2af: neg eax
    rax = t223;

    // 0x141e6a2b6: sete al
    rax = t224;

    // 0x141e6a2b9: and cl, al
    rcx = t225;

    // 0x141e6a2bb: or cl, sil
    rcx = t226;

    // 0x141e6a2be: sub dl, cl
    rdx = t227;

    // 0x141e6a2c0: movzx eax, dl
    rax = t228;

    // 0x141e6a2c3: shl rax, 0x38
    rax = t229;

    // 0x141e6a2d1: and rbx, rdi
    rbx = t230;

    // 0x141e6a2d4: or rbx, rax
    rbx = t231;

    // 0x141e6a2d7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2874;

    // 0x141e6a2e5: or rax, qword ptr [rbp - 0x68]
    rax = v2893;

    // 0x141e6a2e9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2857;

    // 0x141e6a2f0: sub rcx, rbx
    rcx = t232;

    // 0x141e6a2f3: or rax, r11
    rax = v7433;

    // 0x141e6a2f6: imul rcx, rax
    rcx = v7442;

    // 0x141e6a2fa: add rcx, rbx
    rcx = t233;

    // 0x141e6a311: mov rsi, rdx
    rsi = v7418;

    // 0x141e6a314: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2870;

    // 0x141e6a31b: sub rcx, r11
    rcx = v7482;

    // 0x141e6a32b: imul rdx, r14
    rdx = t234;

    // 0x141e6a33d: sub rcx, rdx
    rcx = t235;

    // 0x141e6a340: add rdx, r11
    rdx = v7511;

    // 0x141e6a347: add rcx, rdx
    rcx = v7529;

    // 0x141e6a35b: mov r9, rsi
    r9 = v7489;

    // 0x141e6a35e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2961;

    // 0x141e6a362: sub rsi, rcx
    rsi = t236;

    // 0x141e6a36f: add rdx, rsi
    rdx = t237;

    // 0x141e6a37f: imul rdx, rax
    rdx = v7583;

    // 0x141e6a383: add rsi, rdx
    rsi = t238;

    // 0x141e6a38a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3462;

    // 0x141e6a3a5: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3542;

    // 0x141e6a3bf: seta bl
    rbx = t239;

    // 0x141e6a3d9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2974;

    // 0x141e6a3e0: sub rdx, rcx
    rdx = t240;

    // 0x141e6a3e3: imul rdx, rax
    rdx = v7754;

    // 0x141e6a3e7: add rdx, rcx
    rdx = t241;

    // 0x141e6a3fe: sub rax, r15
    rax = t242;

    // 0x141e6a40b: add rcx, rax
    rcx = t243;

    // 0x141e6a40e: mov rax, qword ptr [rbp - 8]
    rax = v5044;

    // 0x141e6a412: or rax, qword ptr [rbp - 0x110]
    rax = t244;

    // 0x141e6a419: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5146;

    // 0x141e6a420: or rdx, qword ptr [rbp - 0x10]
    rdx = v7821;

    // 0x141e6a424: or rax, rdx
    rax = t245;

    // 0x141e6a427: imul rax, rcx
    rax = t246;

    // 0x141e6a434: mov r9, r11
    r9 = v7491;

    // 0x141e6a43a: mov rsi, r11
    rsi = v7491;

    // 0x141e6a44b: mov rdi, r8
    rdi = v7879;

    // 0x141e6a459: mov rcx, rax
    rcx = v7892;

    // 0x141e6a46b: add rcx, rdx
    rcx = v7905;

    // 0x141e6a46e: mov r10, rcx
    r10 = v7920;

    // 0x141e6a471: add rcx, rdi
    rcx = v7885;

    // 0x141e6a4bd: mov rdi, r15
    rdi = v7947;

    // 0x141e6a58a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2673;

    // 0x141e6a591: mov r11, qword ptr [rbp - 0x18]
    r11 = v6615;

    // 0x141e6a598: mov rax, qword ptr [rbp - 0x48]
    rax = v6897;

    // 0x141e6a5a4: mov rax, qword ptr [rbp - 0x58]
    rax = v7122;

    // 0x141e6a5ac: mov rax, qword ptr [rbp - 0x90]
    rax = v7461;

    // 0x141e6a5ba: mov rax, qword ptr [rbp - 0x68]
    rax = v7541;

    // 0x141e6a5c5: mov rax, qword ptr [rbp - 0x70]
    rax = v7605;

    // 0x141e6a5d0: seta al
    rax = t247;

    // 0x141e6a5d3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7766;

    // 0x141e6a5e1: mov r12, rdx
    r12 = v8396;

    // 0x141e6a5e4: or al, r13b
    rax = t247;

    // 0x141e6a5e7: or al, cl
    rax = t247;

    // 0x141e6a604: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2987;

    // 0x141e6a60b: sub rcx, rdx
    rcx = t248;

    // 0x141e6a60e: add rcx, rax
    rcx = t249;

    // 0x141e6a611: mov rax, qword ptr [rbp - 8]
    rax = v7837;

    // 0x141e6a615: sub rcx, rax
    rcx = t250;

    // 0x141e6a618: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6945;

    // 0x141e6a61c: imul rcx, rsi
    rcx = t251;

    // 0x141e6a620: add rcx, rax
    rcx = t252;

    // 0x141e6a623: add rdx, rcx
    rdx = t253;

    // 0x141e6a626: neg rcx
    rcx = t254;

    // 0x141e6a62e: add rcx, rdx
    rcx = v8601;

    // 0x141e6a647: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3013;

    // 0x141e6a64e: sub rax, rdx
    rax = t255;

    // 0x141e6a65b: add rcx, rax
    rcx = t256;

    // 0x141e6a65e: imul rcx, rsi
    rcx = t257;

    // 0x141e6a662: mov rax, qword ptr [rbp - 0x78]
    rax = v4457;

    // 0x141e6a666: sub rax, rdx
    rax = t258;

    // 0x141e6a669: sub rax, rcx
    rax = t259;

    // 0x141e6a66c: mov r10, qword ptr [rbp - 0x20]
    r10 = v6287;

    // 0x141e6a674: add rax, rcx
    rax = v8669;

    // 0x141e6a677: add rdx, rax
    rdx = t260;

    // 0x141e6a67a: neg rax
    rax = t261;

    // 0x141e6a682: add rax, rdx
    rax = v8705;

    // 0x141e6a697: add rcx, qword ptr [rbp - 0x120]
    rcx = t262;

    // 0x141e6a69e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5164;

    // 0x141e6a6a5: imul rcx, r8
    rcx = t263;

    // 0x141e6a6a9: mov rax, qword ptr [rbp - 0x118]
    rax = v5568;

    // 0x141e6a6b0: sub rax, rcx
    rax = t264;

    // 0x141e6a6bd: add rdx, rax
    rdx = t265;

    // 0x141e6a6c0: mov r9, qword ptr [rbp - 0x10]
    r9 = v5497;

    // 0x141e6a6d2: imul rax, r8
    rax = t266;

    // 0x141e6a6d6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2844;

    // 0x141e6a6dd: add rax, rsi
    rax = t267;

    // 0x141e6a6e0: sub rsi, rcx
    rsi = t268;

    // 0x141e6a6e3: sub rsi, rdx
    rsi = v8802;

    // 0x141e6a6f0: add rdi, rsi
    rdi = t269;

    // 0x141e6a6f3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t270;

    // 0x141e6a6fa: add rcx, rdx
    rcx = v8828;

    // 0x141e6a707: add rdx, rcx
    rdx = t271;

    // 0x141e6a70a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6508;

    // 0x141e6a712: add rdx, rdi
    rdx = v8846;

    // 0x141e6a727: imul rcx, r8
    rcx = t272;

    // 0x141e6a735: add rdx, rcx
    rdx = t273;

    // 0x141e6a73c: sub rcx, rdx
    rcx = v8881;

    // 0x141e6a749: add rsi, rcx
    rsi = t274;

    // 0x141e6a74c: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v8909;

    // 0x141e6a754: sub rcx, rsi
    rcx = t275;

    // 0x141e6a761: add rdi, rcx
    rdi = t276;

    // 0x141e6a764: imul rdi, qword ptr [rbp - 0x28]
    rdi = t277;

    // 0x141e6a769: sub rcx, rdi
    rcx = t278;

    // 0x141e6a776: add r8, rcx
    r8 = t279;

    // 0x141e6a77d: sub rcx, r8
    rcx = v8943;

    // 0x141e6a78a: add r9, rcx
    r9 = t280;

    // 0x141e6a795: sub rcx, r9
    rcx = v8965;

    // 0x141e6a7a2: add r10, rcx
    r10 = t281;

    // 0x141e6a7a9: add rax, rdx
    rax = v8794;

    // 0x141e6a7ac: add rax, rsi
    rax = t282;

    // 0x141e6a7af: add rax, rdi
    rax = t283;

    // 0x141e6a7b2: add rax, r8
    rax = v9025;

    // 0x141e6a7b5: add rax, r9
    rax = v9033;

    // 0x141e6a7b8: add rax, r10
    rax = v9041;

    // 0x141e6a7c5: add rcx, rax
    rcx = t284;

    // 0x141e6a7c8: add rcx, r11
    rcx = t285;

    // 0x141e6a7d2: pop rbp
    rbp = v2057;

    // 0x14046ef5d: mov rsp, r12
    rsp = v8502;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8411;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7005;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8435;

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
    r9 = v8448;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8461;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8474;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8489;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8621;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8725;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v9101;

    // 0x14027c203: movzx edx, dl
    rdx = t286;

    // 0x14027c210: imul rdx, r9
    rdx = t287;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t288;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t289;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t290;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t291;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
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
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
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
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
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
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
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
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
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
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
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
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140494681: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c17bd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c17ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e69411: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e69420: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0xaf;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0xb1;
    *(uint8_t*)0x7fff001fed62 = 0xd3;
    *(uint8_t*)0x7fff001fed61 = 0x43;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141e6942c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t376;
    *(uint8_t*)0x7fff001fedde = t377;
    *(uint8_t*)0x7fff001feddd = t378;
    *(uint8_t*)0x7fff001feddc = t379;
    *(uint8_t*)0x7fff001feddb = t380;
    *(uint8_t*)0x7fff001fedda = t381;
    *(uint8_t*)0x7fff001fedd9 = t382;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141e69435: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t383;
    *(uint8_t*)0x7fff001fede6 = t384;
    *(uint8_t*)0x7fff001fede5 = t385;
    *(uint8_t*)0x7fff001fede4 = t386;
    *(uint8_t*)0x7fff001fede3 = t387;
    *(uint8_t*)0x7fff001fede2 = t388;
    *(uint8_t*)0x7fff001fede1 = t389;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x141e69441: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x141e6944d: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x141e6945c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t390;
    *(uint8_t*)0x7fff001feda6 = t391;
    *(uint8_t*)0x7fff001feda5 = t392;
    *(uint8_t*)0x7fff001feda4 = t393;
    *(uint8_t*)0x7fff001feda3 = t394;
    *(uint8_t*)0x7fff001feda2 = t395;
    *(uint8_t*)0x7fff001feda1 = t396;
    *(uint64_t*)0x7fff001feda0 = v2857;

    // 0x141e69487: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xcf4e63b0cf8975b9;

    // 0x141e6948e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2893;

    // 0x141e6949e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xcf4e63b0cf8975ba;

    // 0x141e694a1: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x67;
    *(uint8_t*)0x7fff001fee06 = 0xfc;
    *(uint8_t*)0x7fff001fee05 = 0xd9;
    *(uint8_t*)0x7fff001fee04 = 0xef;
    *(uint8_t*)0x7fff001fee03 = 0xac;
    *(uint8_t*)0x7fff001fee02 = 0xeb;
    *(uint8_t*)0x7fff001fee01 = 0xa;
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x141e694a8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2934;

    // 0x141e694c2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t397;
    *(uint8_t*)0x7fff001fedc6 = t398;
    *(uint8_t*)0x7fff001fedc5 = t399;
    *(uint8_t*)0x7fff001fedc4 = t400;
    *(uint8_t*)0x7fff001fedc3 = t401;
    *(uint8_t*)0x7fff001fedc2 = t402;
    *(uint8_t*)0x7fff001fedc1 = t403;
    *(uint64_t*)0x7fff001fedc0 = v2961;

    // 0x141e694ce: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v2974;

    // 0x141e694dd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t411;
    *(uint8_t*)0x7fff001fed76 = t412;
    *(uint8_t*)0x7fff001fed75 = t413;
    *(uint8_t*)0x7fff001fed74 = t414;
    *(uint8_t*)0x7fff001fed73 = t415;
    *(uint8_t*)0x7fff001fed72 = t416;
    *(uint8_t*)0x7fff001fed71 = t417;
    *(uint64_t*)0x7fff001fed70 = v2987;

    // 0x141e694ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t418;
    *(uint8_t*)0x7fff001fee0e = t419;
    *(uint8_t*)0x7fff001fee0d = t420;
    *(uint8_t*)0x7fff001fee0c = t421;
    *(uint8_t*)0x7fff001fee0b = t422;
    *(uint8_t*)0x7fff001fee0a = t423;
    *(uint8_t*)0x7fff001fee09 = t424;
    *(uint64_t*)0x7fff001fee08 = v3000;

    // 0x141e694f8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t425;
    *(uint8_t*)0x7fff001fed6e = t426;
    *(uint8_t*)0x7fff001fed6d = t427;
    *(uint8_t*)0x7fff001fed6c = t428;
    *(uint8_t*)0x7fff001fed6b = t429;
    *(uint8_t*)0x7fff001fed6a = t430;
    *(uint8_t*)0x7fff001fed69 = t431;
    *(uint64_t*)0x7fff001fed68 = v3013;

    // 0x141e695bd: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3219;

    // 0x141e695c4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v3234;

    // 0x141e695d6: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2870;

    // 0x141e69644: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e69669: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3421;

    // 0x141e69694: mov dword ptr [rbp - 0x9c], r11d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141e696a1: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141e696b7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3462;

    // 0x141e696c8: mov dword ptr [rbp - 0x60], r14d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141e696d6: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e696df: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e696eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3542;

    // 0x141e69715: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3684;

    // 0x141e69724: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e69732: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6973c: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e69851: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e69897: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fece7 = t439;
    *(uint8_t*)0x7fff001fece6 = t440;
    *(uint8_t*)0x7fff001fece5 = t441;
    *(uint8_t*)0x7fff001fece4 = t442;
    *(uint8_t*)0x7fff001fece3 = t443;
    *(uint8_t*)0x7fff001fece2 = t444;
    *(uint8_t*)0x7fff001fece1 = t445;
    *(uint64_t*)0x7fff001fece0 = v4157;

    // 0x141e6990f: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xe09904137834f4c;

    // 0x141e69921: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4265;

    // 0x141e6996d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4247;

    // 0x141e69985: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t446;
    *(uint8_t*)0x7fff001fed36 = t447;
    *(uint8_t*)0x7fff001fed35 = t448;
    *(uint8_t*)0x7fff001fed34 = t449;
    *(uint8_t*)0x7fff001fed33 = t450;
    *(uint8_t*)0x7fff001fed32 = t451;
    *(uint8_t*)0x7fff001fed31 = t452;
    *(uint64_t*)0x7fff001fed30 = v4442;

    // 0x141e699e2: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4527;

    // 0x141e69a68: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t453;
    *(uint8_t*)0x7fff001fedbe = t454;
    *(uint8_t*)0x7fff001fedbd = t455;
    *(uint8_t*)0x7fff001fedbc = t456;
    *(uint8_t*)0x7fff001fedbb = t457;
    *(uint8_t*)0x7fff001fedba = t458;
    *(uint8_t*)0x7fff001fedb9 = t459;
    *(uint64_t*)0x7fff001fedb8 = v4457;

    // 0x141e69a8c: cmp rsi, rdx
    *(bytes<0>*)<sym> = t460;

    // 0x141e69a8f: adc eax, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x141e69b22: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t462;
    *(uint8_t*)0x7fff001fed16 = t463;
    *(uint8_t*)0x7fff001fed15 = t464;
    *(uint8_t*)0x7fff001fed14 = t465;
    *(uint8_t*)0x7fff001fed13 = t466;
    *(uint8_t*)0x7fff001fed12 = t467;
    *(uint8_t*)0x7fff001fed11 = t468;
    *(uint64_t*)0x7fff001fed10 = v4906;

    // 0x141e69b4b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4957;

    // 0x141e69b93: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5044;

    // 0x141e69bd7: cmp r14, rax
    *(bytes<0>*)<sym> = t469;

    // 0x141e69bdd: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5146;

    // 0x141e69bec: and eax, edx
    *(bytes<0>*)<sym> = t470;

    // 0x141e69bf1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t471;
    *(uint8_t*)0x7fff001fed8e = t472;
    *(uint8_t*)0x7fff001fed8d = t473;
    *(uint8_t*)0x7fff001fed8c = t474;
    *(uint8_t*)0x7fff001fed8b = t475;
    *(uint8_t*)0x7fff001fed8a = t476;
    *(uint8_t*)0x7fff001fed89 = t477;
    *(uint64_t*)0x7fff001fed88 = v5164;

    // 0x141e69c8f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xa7;
    *(uint8_t*)0x7fff001fed4e = 0x72;
    *(uint8_t*)0x7fff001fed4d = 0x44;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x1;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0x9d;
    *(uint64_t*)0x7fff001fed48 = v5337;

    // 0x141e69cad: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x21;
    *(uint8_t*)0x7fff001fed46 = 0xd7;
    *(uint8_t*)0x7fff001fed45 = 0xe5;
    *(uint8_t*)0x7fff001fed44 = 0x4e;
    *(uint8_t*)0x7fff001fed43 = 0x83;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0x48;
    *(uint64_t*)0x7fff001fed40 = v5377;

    // 0x141e69cfc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xba;
    *(uint8_t*)0x7fff001fed56 = 0x27;
    *(uint8_t*)0x7fff001fed55 = 0x85;
    *(uint8_t*)0x7fff001fed54 = 0x77;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0xf9;
    *(uint8_t*)0x7fff001fed51 = 0xb9;
    *(uint64_t*)0x7fff001fed50 = v5475;

    // 0x141e69d10: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5497;

    // 0x141e69d43: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xf4;
    *(uint8_t*)0x7fff001fed1e = 0x16;
    *(uint8_t*)0x7fff001fed1d = 0xdc;
    *(uint8_t*)0x7fff001fed1c = 0x14;
    *(uint8_t*)0x7fff001fed1b = 0xf1;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0xb4;
    *(uint64_t*)0x7fff001fed18 = v5568;

    // 0x141e69e15: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5809;

    // 0x141e69e5d: mov qword ptr [r8 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v4636;

    // 0x141e69e7a: cmp r12, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x141e69ea6: movzx ecx, bl
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x141e69ea9: and r8d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x141e69eaf: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t482;
    *(uint8_t*)0x7fff001fee0e = t483;
    *(uint8_t*)0x7fff001fee0d = t484;
    *(uint8_t*)0x7fff001fee0c = t485;
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint64_t*)0x7fff001fee08 = v5992;

    // 0x141e69f90: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t489;
    *(uint8_t*)0x7fff001fed5e = t490;
    *(uint8_t*)0x7fff001fed5d = t491;
    *(uint8_t*)0x7fff001fed5c = t492;
    *(uint8_t*)0x7fff001fed5b = t493;
    *(uint8_t*)0x7fff001fed5a = t494;
    *(uint8_t*)0x7fff001fed59 = t495;
    *(uint64_t*)0x7fff001fed58 = v6262;

    // 0x141e69fac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6287;

    // 0x141e69ffd: cmp r12, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x141e6a05a: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6439;

    // 0x141e6a09c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6508;

    // 0x141e6a0a3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t497;
    *(uint8_t*)0x7fff001fee1e = t498;
    *(uint8_t*)0x7fff001fee1d = t499;
    *(uint8_t*)0x7fff001fee1c = t500;
    *(uint8_t*)0x7fff001fee1b = t501;
    *(uint8_t*)0x7fff001fee1a = t502;
    *(uint8_t*)0x7fff001fee19 = t503;
    *(uint64_t*)0x7fff001fee18 = v6615;

    // 0x141e6a189: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t504;
    *(uint8_t*)0x7fff001fedee = t505;
    *(uint8_t*)0x7fff001feded = t506;
    *(uint8_t*)0x7fff001fedec = t507;
    *(uint8_t*)0x7fff001fedeb = t508;
    *(uint8_t*)0x7fff001fedea = t509;
    *(uint8_t*)0x7fff001fede9 = t510;
    *(uint64_t*)0x7fff001fede8 = v6897;

    // 0x141e6a200: and eax, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x141e6a206: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6886;

    // 0x141e6a213: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7071;

    // 0x141e6a21a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t512;
    *(uint8_t*)0x7fff001fedfe = t513;
    *(uint8_t*)0x7fff001fedfd = t514;
    *(uint8_t*)0x7fff001fedfc = t515;
    *(uint8_t*)0x7fff001fedfb = t516;
    *(uint8_t*)0x7fff001fedfa = t517;
    *(uint8_t*)0x7fff001fedf9 = t518;
    *(uint64_t*)0x7fff001fedf8 = v6945;

    // 0x141e6a228: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v7122;

    // 0x141e6a22f: mov r8d, edi
    *(bytes<0>*)<sym> = t526;

    // 0x141e6a237: and r8d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x141e6a246: mov eax, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141e6a248: or eax, edx
    *(bytes<0>*)<sym> = t529;

    // 0x141e6a24a: lea r9d, [r10 - 1]
    *(bytes<0>*)<sym> = t530;

    // 0x141e6a251: and r9d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x141e6a256: cmp r9d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x141e6a25f: cmp r8d, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x141e6a265: add esi, edi
    *(bytes<0>*)<sym> = t534;

    // 0x141e6a267: lea r8d, [rsi + rdx]
    *(bytes<0>*)<sym> = t535;

    // 0x141e6a26e: sub r8d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x141e6a271: sub r8d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141e6a27b: and ebx, 0xfffffff
    *(bytes<0>*)<sym> = t538;

    // 0x141e6a28a: and r9d, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x141e6a28d: and r10d, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x141e6a290: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t541;

    // 0x141e6a29d: cmp r9d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141e6a2a6: cmp r10d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x141e6a2ad: add eax, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x141e6a2af: neg eax
    *(bytes<0>*)<sym> = t545;

    // 0x141e6a2b1: test eax, 0xff00001
    *(bytes<0>*)<sym> = t546;

    // 0x141e6a2c0: movzx eax, dl
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x141e6a2fd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t549;
    *(uint8_t*)0x7fff001feda6 = t550;
    *(uint8_t*)0x7fff001feda5 = t551;
    *(uint8_t*)0x7fff001feda4 = t552;
    *(uint8_t*)0x7fff001feda3 = t553;
    *(uint8_t*)0x7fff001feda2 = t554;
    *(uint8_t*)0x7fff001feda1 = t555;
    *(uint64_t*)0x7fff001feda0 = v7461;

    // 0x141e6a34a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v7541;

    // 0x141e6a386: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t563;
    *(uint8_t*)0x7fff001fedc6 = t564;
    *(uint8_t*)0x7fff001fedc5 = t565;
    *(uint8_t*)0x7fff001fedc4 = t566;
    *(uint8_t*)0x7fff001fedc3 = t567;
    *(uint8_t*)0x7fff001fedc2 = t568;
    *(uint8_t*)0x7fff001fedc1 = t569;
    *(uint64_t*)0x7fff001fedc0 = v7605;

    // 0x141e6a39c: cmp dword ptr [rbp - 0x9c], ecx
    *(bytes<0>*)<sym> = 0xf0000140;

    // 0x141e6a3bb: cmp dword ptr [rbp - 0x60], r8d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x141e6a3ea: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t570;
    *(uint8_t*)0x7fff001fed9e = t571;
    *(uint8_t*)0x7fff001fed9d = t572;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint8_t*)0x7fff001fed9b = t574;
    *(uint8_t*)0x7fff001fed9a = t575;
    *(uint8_t*)0x7fff001fed99 = t576;
    *(uint64_t*)0x7fff001fed98 = v7766;

    // 0x141e6a42b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t577;
    *(uint8_t*)0x7fff001fee2e = t578;
    *(uint8_t*)0x7fff001fee2d = t579;
    *(uint8_t*)0x7fff001fee2c = t580;
    *(uint8_t*)0x7fff001fee2b = t581;
    *(uint8_t*)0x7fff001fee2a = t582;
    *(uint8_t*)0x7fff001fee29 = t583;
    *(uint64_t*)0x7fff001fee28 = v7837;

    // 0x141e6a467: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7905;

    // 0x141e6a4ae: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6a4b6: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6a4e6: cmp qword ptr [rbp - 0x60], r10
    *(bytes<0>*)<sym> = v7905;

    // 0x141e6a50e: cmp r15, r10
    *(bytes<0>*)<sym> = v7947;

    // 0x141e6a565: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6a56b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6a57a: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6a587: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6a595: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v8398;

    // 0x141e6a59c: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v8411;

    // 0x141e6a5a0: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v7005;

    // 0x141e6a5a8: mov qword ptr [rdx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t605;
    *(uint8_t*)0x7fff001fee96 = t606;
    *(uint8_t*)0x7fff001fee95 = t607;
    *(uint8_t*)0x7fff001fee94 = t608;
    *(uint8_t*)0x7fff001fee93 = t609;
    *(uint8_t*)0x7fff001fee92 = t610;
    *(uint8_t*)0x7fff001fee91 = t611;
    *(uint64_t*)0x7fff001fee90 = v8435;

    // 0x141e6a5b3: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t612;
    *(uint8_t*)0x7fff001fef2e = t613;
    *(uint8_t*)0x7fff001fef2d = t614;
    *(uint8_t*)0x7fff001fef2c = t615;
    *(uint8_t*)0x7fff001fef2b = t616;
    *(uint8_t*)0x7fff001fef2a = t617;
    *(uint8_t*)0x7fff001fef29 = t618;
    *(uint64_t*)0x7fff001fef28 = v8448;

    // 0x141e6a5be: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t619;
    *(uint8_t*)0x7fff001fef36 = t620;
    *(uint8_t*)0x7fff001fef35 = t621;
    *(uint8_t*)0x7fff001fef34 = t622;
    *(uint8_t*)0x7fff001fef33 = t623;
    *(uint8_t*)0x7fff001fef32 = t624;
    *(uint8_t*)0x7fff001fef31 = t625;
    *(uint64_t*)0x7fff001fef30 = v8461;

    // 0x141e6a5c9: mov qword ptr [rdx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t626;
    *(uint8_t*)0x7fff001fef46 = t627;
    *(uint8_t*)0x7fff001fef45 = t628;
    *(uint8_t*)0x7fff001fef44 = t629;
    *(uint8_t*)0x7fff001fef43 = t630;
    *(uint8_t*)0x7fff001fef42 = t631;
    *(uint8_t*)0x7fff001fef41 = t632;
    *(uint64_t*)0x7fff001fef40 = v8474;

    // 0x141e6a5da: mov qword ptr [rdx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t633;
    *(uint8_t*)0x7fff001fef66 = t634;
    *(uint8_t*)0x7fff001fef65 = t635;
    *(uint8_t*)0x7fff001fef64 = t636;
    *(uint8_t*)0x7fff001fef63 = t637;
    *(uint8_t*)0x7fff001fef62 = t638;
    *(uint8_t*)0x7fff001fef61 = t639;
    *(uint64_t*)0x7fff001fef60 = v8489;

    // 0x141e6a631: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t640;
    *(uint8_t*)0x7fff001fef96 = t641;
    *(uint8_t*)0x7fff001fef95 = t642;
    *(uint8_t*)0x7fff001fef94 = t643;
    *(uint8_t*)0x7fff001fef93 = t644;
    *(uint8_t*)0x7fff001fef92 = t645;
    *(uint8_t*)0x7fff001fef91 = t646;
    *(uint64_t*)0x7fff001fef90 = v8621;

    // 0x141e6a685: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t647;
    *(uint8_t*)0x7fff001fefb6 = t648;
    *(uint8_t*)0x7fff001fefb5 = t649;
    *(uint8_t*)0x7fff001fefb4 = t650;
    *(uint8_t*)0x7fff001fefb3 = t651;
    *(uint8_t*)0x7fff001fefb2 = t652;
    *(uint8_t*)0x7fff001fefb1 = t653;
    *(uint64_t*)0x7fff001fefb0 = v8725;

    // 0x141e6a715: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v8860;

    // 0x14046ef60: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x14046ef65;

    // 0x14046ef6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x14046ef71;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t663;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t664;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t665;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t666;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t667;
    *(uint8_t*)0x7fff001feff6 = t668;
    *(uint8_t*)0x7fff001feff5 = t669;
    *(uint8_t*)0x7fff001feff4 = t670;
    *(uint8_t*)0x7fff001feff3 = t671;
    *(uint8_t*)0x7fff001feff2 = t672;
    *(uint8_t*)0x7fff001feff1 = t673;
    *(uint64_t*)0x7fff001feff0 = v9153;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v9185;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t674;
    *(uint8_t*)0x7fff001fefde = t675;
    *(uint8_t*)0x7fff001fefdd = t676;
    *(uint8_t*)0x7fff001fefdc = t677;
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint64_t*)0x7fff001fefd8 = v9107;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t681;
    *(uint8_t*)0x7fff001fefd6 = t682;
    *(uint8_t*)0x7fff001fefd5 = t683;
    *(uint8_t*)0x7fff001fefd4 = t684;
    *(uint8_t*)0x7fff001fefd3 = t685;
    *(uint8_t*)0x7fff001fefd2 = t686;
    *(uint8_t*)0x7fff001fefd1 = t687;
    *(uint64_t*)0x7fff001fefd0 = v9187;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t688;
    *(uint8_t*)0x7fff001fefce = t689;
    *(uint8_t*)0x7fff001fefcd = t690;
    *(uint8_t*)0x7fff001fefcc = t691;
    *(uint8_t*)0x7fff001fefcb = t692;
    *(uint8_t*)0x7fff001fefca = t693;
    *(uint8_t*)0x7fff001fefc9 = t694;
    *(uint64_t*)0x7fff001fefc8 = v9101;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t695;
    *(uint8_t*)0x7fff001fefc6 = t696;
    *(uint8_t*)0x7fff001fefc5 = t697;
    *(uint8_t*)0x7fff001fefc4 = t698;
    *(uint8_t*)0x7fff001fefc3 = t699;
    *(uint8_t*)0x7fff001fefc2 = t700;
    *(uint8_t*)0x7fff001fefc1 = t701;
    *(uint64_t*)0x7fff001fefc0 = v9179;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t681;
    *(uint8_t*)0x7fff001fefbe = t682;
    *(uint8_t*)0x7fff001fefbd = t683;
    *(uint8_t*)0x7fff001fefbc = t684;
    *(uint8_t*)0x7fff001fefbb = t685;
    *(uint8_t*)0x7fff001fefba = t686;
    *(uint8_t*)0x7fff001fefb9 = t687;
    *(uint8_t*)0x7fff001fefb7 = t681;
    *(uint8_t*)0x7fff001fefb6 = t682;
    *(uint8_t*)0x7fff001fefb5 = t683;
    *(uint8_t*)0x7fff001fefb4 = t684;
    *(uint8_t*)0x7fff001fefb3 = t685;
    *(uint8_t*)0x7fff001fefb2 = t686;
    *(uint8_t*)0x7fff001fefb1 = t687;
    *(uint128_t*)0x7fff001fefb0 = v9194;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t702;
    *(uint8_t*)0x7fff001fef86 = t703;
    *(uint8_t*)0x7fff001fef85 = t704;
    *(uint8_t*)0x7fff001fef84 = t705;
    *(uint8_t*)0x7fff001fef83 = t706;
    *(uint8_t*)0x7fff001fef82 = t707;
    *(uint8_t*)0x7fff001fef81 = t708;
    *(uint64_t*)0x7fff001fef80 = v9151;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
