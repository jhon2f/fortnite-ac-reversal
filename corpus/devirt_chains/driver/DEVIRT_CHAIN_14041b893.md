# Devirtualized pseudocode — chain driver_14041b893

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b893` |
| seed | `0x14717e18aec3144f` |
| insns_emulated | `3715` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe155` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1002 |
| raw mem_writes | 6347 |
| stmts after lifting | 2257 |
| constant-only writes before fold | 1119 |
| constant-only writes after fold  | 1119 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe157
```

## CSE common sub-expressions

```
    t1 = (v2941 + v2807)
    t2 = (v2794 - v2957)
    t3 = (v2975 + v2965)
    t4 = (v3029 - v2957)
    t5 = (v3031 - v2991)
    t6 = (v3047 + v3039)
    t7 = (v2991 + v2957)
    t8 = (v3074 + v3057)
    t9 = (v4490 * v4358)
   t10 = (v4511 >> 0x2a)
   t11 = zext<?>(v4520)
   t12 = zext<?>(v4551)
   t13 = (v4560 & v4562)
   t14 = (v4579 & v4562)
   t15 = concat(0x0, (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))
   t16 = (v4605 & v4562)
   t17 = zext<?>(v4639)
   t18 = (v4659 & v4562)
   t19 = zext<?>(v4681)
   t20 = zext<?>(v4689)
   t21 = (v4358 >> 0x2a)
   t22 = zext<?>(v4721)
   t23 = (v4640 << 0x2a)
   t24 = (v4741 | v4624)
   t25 = zext<?>(v4757)
   t26 = zext<?>(v4765)
   t27 = concat(extract<63:8>(v4766), extract<7:0>(v4765))
   t28 = concat(0x0, extract<7:0>(v4689))
   t29 = (v4791 ^ v4789)
   t30 = (v4793 * v4789)
   t31 = (v4804 >> 0x3c)
   t32 = (v4813 >> 0x20)
   t33 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t34 = concat(0x0, (extract<7:0>(v4689) & extract<7:0>(v4765)))
   t35 = concat(0x0, ((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))
   t36 = (v4822 ^ v4800)
   t37 = (v4843 * v4789)
   t38 = (v4856 ^ v4854)
   t39 = (v4858 * v4854)
   t40 = (v4869 >> 0x3c)
   t41 = (v4878 >> 0x20)
   t42 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t43 = (v4887 ^ v4865)
   t44 = (v4894 * v4854)
   t45 = (v4901 ^ v4850)
   t46 = (v4914 ^ v4912)
   t47 = (v4916 * v4912)
   t48 = (v4927 >> 0x3c)
   t49 = (v4936 >> 0x20)
   t50 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
   t51 = (v4952 ^ v4905)
   t52 = (v4945 ^ v4923)
   t53 = (v4961 * v4912)
   t54 = (v4968 ^ v4850)
   t55 = (v4748 ^ v4979)
   t56 = (v4981 * v4979)
   t57 = (v4992 >> 0x3c)
   t58 = (v5001 >> 0x20)
   t59 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t60 = (v5017 ^ v4972)
   t61 = (v5019 | v4954)
   t62 = (v5010 ^ v4988)
   t63 = (v5033 * v4979)
   t64 = (v5040 ^ v4850)
   t65 = (v5051 ^ v5044)
   t66 = (v5053 | v5026)
   t67 = concat(0x0, ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689))))
   t68 = concat(extract<63:8>(v5026), ((v5065 == 0) ? 0x1 : 0x0))
   t69 = concat(extract<63:8>(v5026), (((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))))
   t70 = concat(0x0, (((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))))
   t71 = concat(0x0, ((((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))) & extract<7:0>(v4765)))
   t72 = concat(0x0, (((((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))) & extract<7:0>(v4765)) ^ (((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689))))))
   t73 = zext<?>(v5102)
   t74 = (v4535 * v5103)
   t75 = (v5205 - v5120)
   t76 = (v5219 + v5120)
   t77 = (v5221 + v5215)
   t78 = (v5714 ^ v5710)
   t79 = (v5716 * v5710)
   t80 = (v5727 >> 0x3c)
   t81 = (v5736 >> 0x20)
   t82 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
   t83 = (v5745 ^ v5723)
   t84 = (v5759 * v5710)
   t85 = (v5772 ^ v5770)
   t86 = (v5774 * v5770)
   t87 = (v5785 >> 0x3c)
   t88 = (v5794 >> 0x20)
   t89 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
   t90 = (v5803 ^ v5781)
   t91 = (v5810 * v5770)
   t92 = (v5766 ^ v5817)
   t93 = (v5828 ^ v5821)
   t94 = (v5839 ^ v5837)
   t95 = (v5843 * v5837)
   t96 = (v5854 >> 0x3c)
   t97 = (v5863 >> 0x20)
   t98 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
   t99 = (v5872 ^ v5850)
  t100 = (v5879 * v5837)
  t101 = (v5886 ^ v5817)
  t102 = (v5897 ^ v5890)
  t103 = (v5229 + v5250)
  t104 = (v5970 - v5968)
  t105 = -(v5968)
  t106 = (v5899 | v5830)
  t107 = concat(0x0, ((v5997 == 1) ? 0x1 : 0x0))
  t108 = (v6003 ^ v6001)
  t109 = (v6005 * v6001)
  t110 = (v6016 >> 0x3c)
  t111 = (v6025 >> 0x20)
  t112 = (v6027 >> (zext<64>(extract<7:0>(v6018)) & 0x3f))
  t113 = (v6034 ^ v6012)
  t114 = (v6041 * v6001)
  t115 = concat(0x0, (0x1 & ((v5997 == 1) ? 0x1 : 0x0)))
  t116 = (v6048 ^ v5817)
  t117 = concat(0x0, ((v6081 == 1) ? 0x1 : 0x0))
  t118 = (v6087 ^ v6085)
  t119 = (v6089 * v6085)
  t120 = (v6100 >> 0x3c)
  t121 = (v6109 >> 0x20)
  t122 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
  t123 = zext<?>(v6126)
  t124 = zext<?>(v6129)
  t125 = (v6118 ^ v6096)
  t126 = (v6137 * v6085)
  t127 = (v6144 ^ v5817)
  t128 = (v6166 - v5955)
  t129 = (v6168 - v5250)
  t130 = (v6176 - v5988)
  t131 = (v6192 + v6184)
  t132 = (v6194 * v6130)
  t133 = (v5988 + v6202)
  t134 = (v6219 + v6217)
  t135 = (v5980 - v6217)
  t136 = (v6241 ^ v6237)
  t137 = (v6243 * v6237)
  t138 = (v6254 >> 0x3c)
  t139 = (v6263 >> 0x20)
  t140 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
  t141 = (v6279 + v6229)
  t142 = (v6272 ^ v6250)
  t143 = (v6289 * v6237)
  t144 = (v6302 ^ v6300)
  t145 = (v6304 * v6300)
  t146 = (v6315 >> 0x3c)
  t147 = (v6324 >> 0x20)
  t148 = (v6326 >> (zext<64>(extract<7:0>(v6317)) & 0x3f))
  t149 = (v6333 ^ v6311)
  t150 = (v6340 * v6300)
  t151 = (v6296 ^ v6347)
  t152 = (v6358 ^ v6351)
  t153 = (v6369 ^ v6367)
  t154 = (v6371 * v6367)
  t155 = (v6382 >> 0x3c)
  t156 = (v6391 >> 0x20)
  t157 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
  t158 = (v6400 ^ v6378)
  t159 = (v6407 * v6367)
  t160 = (v6414 ^ v6347)
  t161 = (v6427 ^ v6425)
  t162 = (v6429 * v6425)
  t163 = (v6440 >> 0x3c)
  t164 = (v6449 >> 0x20)
  t165 = (v6451 >> (zext<64>(extract<7:0>(v6442)) & 0x3f))
  t166 = (v6465 ^ v6418)
  t167 = (v6467 | v6360)
  t168 = (v6458 ^ v6436)
  t169 = (v6481 * v6425)
  t170 = (v6488 ^ v6347)
  t171 = (v6499 ^ v6492)
  t172 = (v6221 + v6521)
  t173 = (v6501 | v6474)
  t174 = concat(0x0, ((v6549 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6555)
  t176 = (v6567 | v6130)
  t177 = (v6574 | v5926)
  t178 = (v6581 | v6556)
  t179 = (v6617 * v6599)
  t180 = (v6623 + v6619)
  t181 = (v6625 * v6239)
  t182 = (v6633 ^ v6650)
  t183 = (v6652 * v6650)
  t184 = (v6663 >> 0x3c)
  t185 = (v6672 >> 0x20)
  t186 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t187 = (v6681 ^ v6659)
  t188 = (v6688 * v6650)
  t189 = (v6695 ^ v6347)
  t190 = (v6706 * v6708)
  t191 = (v6714 + v6710)
  t192 = (v6710 - v6726)
  t193 = (v6749 + v6741)
  t194 = (v6741 + v6699)
  t195 = (v6699 - v5229)
  t196 = (v6806 - v5250)
  t197 = (v6814 - v5988)
  t198 = (v6822 - v6202)
  t199 = (v6830 - v6521)
  t200 = (v6846 + v6838)
  t201 = (v6848 * v6556)
  t202 = (v6856 + v6536)
  t203 = (v6919 * v6921)
  t204 = (v7033 * v6708)
  t205 = -(v7041)
  t206 = (v7064 + v7056)
  t207 = (v7093 * v7089)
  t208 = (v7095 + v6923)
  t209 = (v7107 * v7089)
  t210 = (v7115 * v6921)
  t211 = (v6921 * v7113)
  t212 = (v7153 + v7121)
  t213 = (v7117 + v7109)
  t214 = (v7160 + v7109)
  t215 = (v7216 | v6556)
  t216 = (v7218 | v7225)
  t217 = (v7243 | v7250)
  t218 = (v7056 - v7074)
  t219 = (v7284 + v7276)
  t220 = (v7250 | v7225)
  t221 = (v7332 * v7309)
  t222 = (v7309 * v7168)
  t223 = (v7099 + v7344)
  t224 = (v7193 - v7344)
  t225 = (v7168 - v7344)
  t226 = (v7348 + v7372)
  t227 = (v7364 - v7372)
  t228 = (v7384 * v6556)
  t229 = (v7392 + v7376)
  t230 = (v7440 * v7459)
  t231 = (v7472 + v7480)
  t232 = (v7516 * v7252)
  t233 = (v7522 + v7518)
  t234 = (v7524 * v2792)
  t235 = (v7547 * v7459)
  t236 = (v7553 + v7549)
  t237 = (v7555 * v4332)
  t238 = (v7608 - v7340)
  t239 = (v7638 - v7340)
  t240 = (v7646 + v7340)
  t241 = (v7662 - v7680)
  t242 = (v7670 + v7680)
  t243 = (v7684 * v7700)
  t244 = (v7692 + v7702)
  t245 = (v7725 * v7727)
  t246 = (v7729 * v7700)
  t247 = (v7733 + v7727)
  t248 = (v7756 * v7758)
  t249 = (v7766 * v7768)
  t250 = concat(extract<63:8>(v7758), (v5101 ^ 0x1))
  t251 = zext<?>(v7782)
  t252 = (v7785 | v7783)
  t253 = (v7787 * v7768)
  t254 = (v7798 * v7794)
  t255 = (v7800 + v7770)
  t256 = (v7812 * v7768)
  t257 = (v7794 * v7764)
  t258 = (v7818 + v7814)
  t259 = (v7822 * v7700)
  t260 = (v7830 + v7804)
  t261 = (v7853 << 0x2a)
  t262 = (v7855 + v4661)
  t263 = (v7870 * v7862)
  t264 = (v7878 * v7876)
  t265 = (v7880 + v4358)
  t266 = (v7892 | v7783)
  t267 = (v7894 * v7884)
  t268 = (v7901 + v7872)
  t269 = (v6148 + v6741)
  t270 = (v7924 - v7926)
  t271 = (v7936 + v7928)
  t272 = (v7938 * v7946)
  t273 = (v7952 - v7926)
  t274 = (v7954 - v7948)
  t275 = (v7972 + v7970)
  t276 = (v7760 + v4280)
  t277 = (v7982 + v6726)
  t278 = (v7990 + v7926)
  t279 = (v7998 + v7948)
  t280 = (v8014 + v8006)
  t281 = (v7974 * v7700)
  t282 = (v8016 + v8024)
  t283 = (v7276 - v8047)
  t284 = (v8057 + v8049)
  t285 = (v8059 * v7946)
  t286 = (v8049 - v8067)
  t287 = (v8079 + v8071)
  t288 = (v8071 - v8089)
  t289 = (v8093 + v8101)
  t290 = (v8103 * v7700)
  t291 = (v8115 + v7041)
  t292 = (v8123 + v7074)
  t293 = (v8131 + v8047)
  t294 = (v8139 + v8067)
  t295 = (v8147 + v8089)
  t296 = (v8155 + v8111)
  t297 = (v8171 + v8163)
  t298 = (v8173 + v6871)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2807)
  t384 = extract<55:48>(v2807)
  t385 = extract<47:40>(v2807)
  t386 = extract<39:32>(v2807)
  t387 = extract<31:24>(v2807)
  t388 = extract<23:16>(v2807)
  t389 = extract<15:8>(v2807)
  t390 = extract<63:56>(v3082)
  t391 = extract<55:48>(v3082)
  t392 = extract<47:40>(v3082)
  t393 = extract<39:32>(v3082)
  t394 = extract<31:24>(v3082)
  t395 = extract<23:16>(v3082)
  t396 = extract<15:8>(v3082)
  t397 = extract<63:56>(v4293)
  t398 = extract<55:48>(v4293)
  t399 = extract<47:40>(v4293)
  t400 = extract<39:32>(v4293)
  t401 = extract<31:24>(v4293)
  t402 = extract<23:16>(v4293)
  t403 = extract<15:8>(v4293)
  t404 = extract<63:56>(v4319)
  t405 = extract<55:48>(v4319)
  t406 = extract<47:40>(v4319)
  t407 = extract<39:32>(v4319)
  t408 = extract<31:24>(v4319)
  t409 = extract<23:16>(v4319)
  t410 = extract<15:8>(v4319)
  t411 = extract<63:56>(v4332)
  t412 = extract<55:48>(v4332)
  t413 = extract<47:40>(v4332)
  t414 = extract<39:32>(v4332)
  t415 = extract<31:24>(v4332)
  t416 = extract<23:16>(v4332)
  t417 = extract<15:8>(v4332)
  t418 = extract<63:56>(v4345)
  t419 = extract<55:48>(v4345)
  t420 = extract<47:40>(v4345)
  t421 = extract<39:32>(v4345)
  t422 = extract<31:24>(v4345)
  t423 = extract<23:16>(v4345)
  t424 = extract<15:8>(v4345)
  t425 = extract<31:0>(v4513)
  t426 = ((v4520 + 0xffffffff) + 0x1)
  t427 = (v4564 - v4581)
  t428 = (extract<31:0>(v4603) + v4551)
  t429 = extract<63:56>(v4358)
  t430 = extract<55:48>(v4358)
  t431 = extract<47:40>(v4358)
  t432 = extract<39:32>(v4358)
  t433 = extract<31:24>(v4358)
  t434 = extract<23:16>(v4358)
  t435 = extract<15:8>(v4358)
  t436 = extract<63:56>(v4661)
  t437 = extract<55:48>(v4661)
  t438 = extract<47:40>(v4661)
  t439 = extract<39:32>(v4661)
  t440 = extract<31:24>(v4661)
  t441 = extract<23:16>(v4661)
  t442 = extract<15:8>(v4661)
  t443 = (v4639 >> 0x15)
  t444 = (v4681 & 0x1)
  t445 = (extract<31:0>(v4706) + zext<?>(v4715))
  t446 = extract<63:56>(v4722)
  t447 = extract<55:48>(v4722)
  t448 = extract<47:40>(v4722)
  t449 = extract<39:32>(v4722)
  t450 = extract<31:24>(v4721)
  t451 = extract<23:16>(v4721)
  t452 = extract<15:8>(v4721)
  t453 = (v4721 >> 0x15)
  t454 = (v4757 & 0x1)
  t455 = (((((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))) & extract<7:0>(v4765)) ^ (((v5065 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4689) & extract<7:0>(v4765)) ^ extract<7:0>(v4689)))))
  t456 = zext<?>(v5101)
  t457 = extract<63:56>(v5103)
  t458 = extract<55:48>(v5103)
  t459 = extract<47:40>(v5103)
  t460 = extract<39:32>(v5103)
  t461 = extract<31:24>(v5102)
  t462 = extract<23:16>(v5102)
  t463 = extract<15:8>(v5102)
  t464 = extract<63:56>(v5231)
  t465 = extract<55:48>(v5231)
  t466 = extract<47:40>(v5231)
  t467 = extract<39:32>(v5231)
  t468 = extract<31:24>(v5231)
  t469 = extract<23:16>(v5231)
  t470 = extract<15:8>(v5231)
  t471 = extract<63:56>(v5250)
  t472 = extract<55:48>(v5250)
  t473 = extract<47:40>(v5250)
  t474 = extract<39:32>(v5250)
  t475 = extract<31:24>(v5250)
  t476 = extract<23:16>(v5250)
  t477 = extract<15:8>(v5250)
  t478 = extract<63:56>(v5229)
  t479 = extract<55:48>(v5229)
  t480 = extract<47:40>(v5229)
  t481 = extract<39:32>(v5229)
  t482 = extract<31:24>(v5229)
  t483 = extract<23:16>(v5229)
  t484 = extract<15:8>(v5229)
  t485 = (v6059 - v6066)
  t486 = (0x1 & ((v5997 == 1) ? 0x1 : 0x0))
  t487 = zext<?>(v6125)
  t488 = (extract<31:0>(v6083) & v6126)
  t489 = extract<63:56>(v6148)
  t490 = extract<55:48>(v6148)
  t491 = extract<47:40>(v6148)
  t492 = extract<39:32>(v6148)
  t493 = extract<31:24>(v6148)
  t494 = extract<23:16>(v6148)
  t495 = extract<15:8>(v6148)
  t496 = extract<63:56>(v6130)
  t497 = extract<55:48>(v6130)
  t498 = extract<47:40>(v6130)
  t499 = extract<39:32>(v6130)
  t500 = extract<31:24>(v6129)
  t501 = extract<23:16>(v6129)
  t502 = extract<15:8>(v6129)
  t503 = (extract<31:0>(v6553) & 0x1)
  t504 = extract<63:56>(v6581)
  t505 = extract<55:48>(v6581)
  t506 = extract<47:40>(v6581)
  t507 = extract<39:32>(v6581)
  t508 = extract<31:24>(v6581)
  t509 = extract<23:16>(v6581)
  t510 = extract<15:8>(v6581)
  t511 = extract<63:56>(v6599)
  t512 = extract<55:48>(v6599)
  t513 = extract<47:40>(v6599)
  t514 = extract<39:32>(v6599)
  t515 = extract<31:24>(v6599)
  t516 = extract<23:16>(v6599)
  t517 = extract<15:8>(v6599)
  t518 = extract<63:56>(v6635)
  t519 = extract<55:48>(v6635)
  t520 = extract<47:40>(v6635)
  t521 = extract<39:32>(v6635)
  t522 = extract<31:24>(v6635)
  t523 = extract<23:16>(v6635)
  t524 = extract<15:8>(v6635)
  t525 = extract<63:56>(v6726)
  t526 = extract<55:48>(v6726)
  t527 = extract<47:40>(v6726)
  t528 = extract<39:32>(v6726)
  t529 = extract<31:24>(v6726)
  t530 = extract<23:16>(v6726)
  t531 = extract<15:8>(v6726)
  t532 = extract<63:56>(v6751)
  t533 = extract<55:48>(v6751)
  t534 = extract<47:40>(v6751)
  t535 = extract<39:32>(v6751)
  t536 = extract<31:24>(v6751)
  t537 = extract<23:16>(v6751)
  t538 = extract<15:8>(v6751)
  t539 = extract<63:56>((v6148 + v6741))
  t540 = extract<55:48>((v6148 + v6741))
  t541 = extract<47:40>((v6148 + v6741))
  t542 = extract<39:32>((v6148 + v6741))
  t543 = extract<31:24>((v6148 + v6741))
  t544 = extract<23:16>((v6148 + v6741))
  t545 = extract<15:8>((v6148 + v6741))
  t546 = extract<63:56>(v6787)
  t547 = extract<55:48>(v6787)
  t548 = extract<47:40>(v6787)
  t549 = extract<39:32>(v6787)
  t550 = extract<31:24>(v6787)
  t551 = extract<23:16>(v6787)
  t552 = extract<15:8>(v6787)
  t553 = extract<63:56>(v6556)
  t554 = extract<55:48>(v6556)
  t555 = extract<47:40>(v6556)
  t556 = extract<39:32>(v6556)
  t557 = extract<31:24>(v6555)
  t558 = extract<23:16>(v6555)
  t559 = extract<15:8>(v6555)
  t560 = extract<63:56>(v6871)
  t561 = extract<55:48>(v6871)
  t562 = extract<47:40>(v6871)
  t563 = extract<39:32>(v6871)
  t564 = extract<31:24>(v6871)
  t565 = extract<23:16>(v6871)
  t566 = extract<15:8>(v6871)
  t567 = extract<63:56>(v7041)
  t568 = extract<55:48>(v7041)
  t569 = extract<47:40>(v7041)
  t570 = extract<39:32>(v7041)
  t571 = extract<31:24>(v7041)
  t572 = extract<23:16>(v7041)
  t573 = extract<15:8>(v7041)
  t574 = extract<63:56>(v7074)
  t575 = extract<55:48>(v7074)
  t576 = extract<47:40>(v7074)
  t577 = extract<39:32>(v7074)
  t578 = extract<31:24>(v7074)
  t579 = extract<23:16>(v7074)
  t580 = extract<15:8>(v7074)
  t581 = extract<63:56>(v7261)
  t582 = extract<55:48>(v7261)
  t583 = extract<47:40>(v7261)
  t584 = extract<39:32>(v7261)
  t585 = extract<31:24>(v7261)
  t586 = extract<23:16>(v7261)
  t587 = extract<15:8>(v7261)
  t588 = extract<63:56>(v7294)
  t589 = extract<55:48>(v7294)
  t590 = extract<47:40>(v7294)
  t591 = extract<39:32>(v7294)
  t592 = extract<31:24>(v7294)
  t593 = extract<23:16>(v7294)
  t594 = extract<15:8>(v7294)
  t595 = extract<63:56>(v7406)
  t596 = extract<55:48>(v7406)
  t597 = extract<47:40>(v7406)
  t598 = extract<39:32>(v7406)
  t599 = extract<31:24>(v7406)
  t600 = extract<23:16>(v7406)
  t601 = extract<15:8>(v7406)
  t602 = extract<63:56>(v7396)
  t603 = extract<55:48>(v7396)
  t604 = extract<47:40>(v7396)
  t605 = extract<39:32>(v7396)
  t606 = extract<31:24>(v7396)
  t607 = extract<23:16>(v7396)
  t608 = extract<15:8>(v7396)
  t609 = extract<63:56>(v7484)
  t610 = extract<55:48>(v7484)
  t611 = extract<47:40>(v7484)
  t612 = extract<39:32>(v7484)
  t613 = extract<31:24>(v7484)
  t614 = extract<23:16>(v7484)
  t615 = extract<15:8>(v7484)
  t616 = extract<63:56>(v7503)
  t617 = extract<55:48>(v7503)
  t618 = extract<47:40>(v7503)
  t619 = extract<39:32>(v7503)
  t620 = extract<31:24>(v7503)
  t621 = extract<23:16>(v7503)
  t622 = extract<15:8>(v7503)
  t623 = extract<63:56>(v7532)
  t624 = extract<55:48>(v7532)
  t625 = extract<47:40>(v7532)
  t626 = extract<39:32>(v7532)
  t627 = extract<31:24>(v7532)
  t628 = extract<23:16>(v7532)
  t629 = extract<15:8>(v7532)
  t630 = extract<63:56>(v7563)
  t631 = extract<55:48>(v7563)
  t632 = extract<47:40>(v7563)
  t633 = extract<39:32>(v7563)
  t634 = extract<31:24>(v7563)
  t635 = extract<23:16>(v7563)
  t636 = extract<15:8>(v7563)
  t637 = extract<63:56>(v7706)
  t638 = extract<55:48>(v7706)
  t639 = extract<47:40>(v7706)
  t640 = extract<39:32>(v7706)
  t641 = extract<31:24>(v7706)
  t642 = extract<23:16>(v7706)
  t643 = extract<15:8>(v7706)
  t644 = extract<63:56>(v7737)
  t645 = extract<55:48>(v7737)
  t646 = extract<47:40>(v7737)
  t647 = extract<39:32>(v7737)
  t648 = extract<31:24>(v7737)
  t649 = extract<23:16>(v7737)
  t650 = extract<15:8>(v7737)
  t651 = (v5101 ^ 0x1)
  t652 = zext<?>(v7781)
  t653 = extract<63:56>(v7834)
  t654 = extract<55:48>(v7834)
  t655 = extract<47:40>(v7834)
  t656 = extract<39:32>(v7834)
  t657 = extract<31:24>(v7834)
  t658 = extract<23:16>(v7834)
  t659 = extract<15:8>(v7834)
  t660 = extract<63:56>(v7905)
  t661 = extract<55:48>(v7905)
  t662 = extract<47:40>(v7905)
  t663 = extract<39:32>(v7905)
  t664 = extract<31:24>(v7905)
  t665 = extract<23:16>(v7905)
  t666 = extract<15:8>(v7905)
  t667 = extract<63:56>(v8028)
  t668 = extract<55:48>(v8028)
  t669 = extract<47:40>(v8028)
  t670 = extract<39:32>(v8028)
  t671 = extract<31:24>(v8028)
  t672 = extract<23:16>(v8028)
  t673 = extract<15:8>(v8028)
  t674 = extract<7:0>(v8247)
  t675 = (0x2 * extract<7:0>(v8247))
  t676 = (0x3 * extract<7:0>(v8247))
  t677 = (0x4 * extract<7:0>(v8247))
  t678 = (0x5 * extract<7:0>(v8247))
  t679 = (0x6 * extract<7:0>(v8247))
  t680 = (0x7 * extract<7:0>(v8247))
  t681 = (0x8 * extract<7:0>(v8247))
  t682 = (0x9 * extract<7:0>(v8247))
  t683 = (0xa * extract<7:0>(v8247))
  t684 = (0xb * extract<7:0>(v8247))
  t685 = (0xc * extract<7:0>(v8247))
  t686 = (0xd * extract<7:0>(v8247))
  t687 = (0xe * extract<7:0>(v8247))
  t688 = (0xf * extract<7:0>(v8247))
  t689 = (0x10 * extract<7:0>(v8247))
  t690 = (0x11 * extract<7:0>(v8247))
  t691 = (0x12 * extract<7:0>(v8247))
  t692 = (0x13 * extract<7:0>(v8247))
  t693 = (0x14 * extract<7:0>(v8247))
  t694 = (0x15 * extract<7:0>(v8247))
  t695 = (0x16 * extract<7:0>(v8247))
  t696 = (0x17 * extract<7:0>(v8247))
  t697 = (0x18 * extract<7:0>(v8247))
  t698 = (0x19 * extract<7:0>(v8247))
  t699 = (0x1a * extract<7:0>(v8247))
  t700 = (0x1b * extract<7:0>(v8247))
  t701 = (0x1c * extract<7:0>(v8247))
  t702 = (0x1d * extract<7:0>(v8247))
  t703 = (0x1e * extract<7:0>(v8247))
  t704 = (0x1f * extract<7:0>(v8247))
  t705 = (0x20 * extract<7:0>(v8247))
  t706 = (0x21 * extract<7:0>(v8247))
  t707 = (0x22 * extract<7:0>(v8247))
  t708 = (0x23 * extract<7:0>(v8247))
  t709 = (0x24 * extract<7:0>(v8247))
  t710 = (0x25 * extract<7:0>(v8247))
  t711 = (0x26 * extract<7:0>(v8247))
  t712 = (0x27 * extract<7:0>(v8247))
  t713 = (0x28 * extract<7:0>(v8247))
  t714 = (0x29 * extract<7:0>(v8247))
  t715 = (0x2a * extract<7:0>(v8247))
  t716 = (0x2b * extract<7:0>(v8247))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142aa2469: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141045584: mov rbp, rsp
    rbp = v2770;

    // 0x14104558e: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141045596: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410455a5: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1410455b4: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1410455ff: mov rcx, r10
    rcx = v2883;

    // 0x141045612: imul r11, r9
    r11 = v2897;

    // 0x14104563b: add rax, rsi
    rax = t1;

    // 0x14104563e: sub rdx, rax
    rdx = t2;

    // 0x14104564e: add r11, rdx
    r11 = t3;

    // 0x141045651: imul r11, r9
    r11 = v2983;

    // 0x14104566b: mov rsi, rdx
    rsi = v3023;

    // 0x14104566e: mov r9, r10
    r9 = v2883;

    // 0x141045671: mov rcx, r10
    rcx = v2883;

    // 0x141045674: sub rcx, rax
    rcx = t4;

    // 0x141045677: sub rcx, r11
    rcx = t5;

    // 0x141045684: add rdx, rcx
    rdx = t6;

    // 0x141045687: imul rdx, rsi
    rdx = v3049;

    // 0x14104568b: mov r10, rsi
    r10 = v3025;

    // 0x141045692: add r11, rax
    r11 = t7;

    // 0x141045695: add r11, rdx
    r11 = t8;

    // 0x1410456a9: mov rcx, rdi
    rcx = v2792;

    // 0x1410456bf: mov rcx, rax
    rcx = v3130;

    // 0x1410456c2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1410456d3: mov r8, rdx
    r8 = v3140;

    // 0x1410456e7: mov rax, r9
    rax = v3178;

    // 0x1410456f5: mov r13, rsi
    r13 = v3191;

    // 0x141045707: add r13, rdi
    r13 = v3204;

    // 0x141045711: mov rdi, r13
    rdi = v3219;

    // 0x141045714: add r13, rax
    r13 = v3184;

    // 0x14104571e: imul rcx, r10
    rcx = v3138;

    // 0x141045763: mov rax, r13
    rax = v3240;

    // 0x1410457cb: mov r8, qword ptr [rbp - 0x70]
    r8 = v3140;

    // 0x1410457da: add r8, rax
    r8 = v3513;

    // 0x1410457e4: add r8, rax
    r8 = v3538;

    // 0x1410457eb: add rsi, r8
    rsi = v3542;

    // 0x1410457f2: add r9, rsi
    r9 = v3557;

    // 0x1410457fd: mov rax, rcx
    rax = v3294;

    // 0x141045807: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3276;

    // 0x14104581c: mov r9, r8
    r9 = v3632;

    // 0x14104588f: mov r12, r11
    r12 = v3823;

    // 0x14104589e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2820;

    // 0x1410458ed: btr r12, 0x3f
    r12 = v3830;

    // 0x141045915: mov rax, r11
    rax = v4007;

    // 0x141045918: xor rax, rsi
    rax = v4011;

    // 0x14104591f: mov rcx, rax
    rcx = v4022;

    // 0x141045926: mov rdx, rax
    rdx = v4022;

    // 0x14104592d: shr rdx, cl
    rdx = v4037;

    // 0x14104593d: mov r8, r11
    r8 = v4007;

    // 0x141045940: xor r8, rdi
    r8 = v4058;

    // 0x141045947: mov rcx, r8
    rcx = v4069;

    // 0x14104594e: mov rax, r8
    rax = v4069;

    // 0x141045970: mov rdi, r11
    rdi = v4007;

    // 0x141045973: xor rdi, rsi
    rdi = v4120;

    // 0x14104597a: mov rcx, rdi
    rcx = v4131;

    // 0x141045981: mov r10, rdi
    r10 = v4131;

    // 0x1410459b9: mov rdi, r11
    rdi = v4007;

    // 0x1410459bc: xor rdi, rsi
    rdi = v4197;

    // 0x1410459c3: mov rcx, rdi
    rcx = v4208;

    // 0x1410459ca: mov r10, rdi
    r10 = v4208;

    // 0x1410459f0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x1410459f7: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1410459fe: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x141045a11: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141045a19: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141045a27: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x141045a35: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x141045a46: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2920;

    // 0x141045a5c: xor r11, rdi
    r11 = v4368;

    // 0x141045a63: mov rcx, r11
    rcx = v4377;

    // 0x141045a6a: mov r10, r11
    r10 = v4377;

    // 0x141045a7e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3082;

    // 0x141045a8d: mov r14, qword ptr [rbp - 0x40]
    r14 = v3259;

    // 0x141045ab6: mov rsi, rax
    rsi = v4459;

    // 0x141045ad7: mov rax, rdx
    rax = v4410;

    // 0x141045ade: imul rcx, r9
    rcx = t9;

    // 0x141045ae2: mov rdi, rcx
    rdi = v4507;

    // 0x141045ae5: shr rdi, 0x2a
    rdi = t10;

    // 0x141045ae9: add edi, eax
    rdi = t11;

    // 0x141045af9: sub r13, r8
    r13 = v4533;

    // 0x141045b00: adc edi, -1
    rdi = t12;

    // 0x141045b03: mov rax, rcx
    rax = v4507;

    // 0x141045b10: and rax, r11
    rax = t13;

    // 0x141045b13: add rcx, rdx
    rcx = v4507;

    // 0x141045b16: mov r10, rcx
    r10 = v4571;

    // 0x141045b19: and r10, r11
    r10 = t14;

    // 0x141045b21: seta sil
    rsi = t15;

    // 0x141045b25: sub rcx, rbx
    rcx = v4571;

    // 0x141045b2c: and rcx, r11
    rcx = t16;

    // 0x141045b32: adc esi, edi
    rsi = t17;

    // 0x141045b3b: lea rdi, [rbx + r9]
    rdi = v4358;

    // 0x141045b3f: and rdi, r11
    rdi = t18;

    // 0x141045b49: mov r10d, esi
    r10 = t17;

    // 0x141045b4c: shr r10d, 0x15
    r10 = t19;

    // 0x141045b50: and r10d, 1
    r10 = t20;

    // 0x141045b54: mov rax, rdx
    rax = v4410;

    // 0x141045b5b: shr r9, 0x2a
    r9 = t21;

    // 0x141045b62: adc r9d, 0
    r9 = t22;

    // 0x141045b6d: shl rsi, 0x2a
    rsi = t23;

    // 0x141045b71: or rsi, rcx
    rsi = t24;

    // 0x141045b74: mov edi, r9d
    rdi = t22;

    // 0x141045b77: shr edi, 0x15
    rdi = t25;

    // 0x141045b7a: and edi, 1
    rdi = t26;

    // 0x141045b7d: xor dil, al
    rdi = t27;

    // 0x141045b82: xor bl, r10b
    rbx = t28;

    // 0x141045b8f: mov r14, rsi
    r14 = v4748;

    // 0x141045b92: xor r14, r11
    r14 = t29;

    // 0x141045b95: imul r14, r11
    r14 = t30;

    // 0x141045b99: mov rcx, r14
    rcx = v4800;

    // 0x141045b9c: shr rcx, 0x3c
    rcx = t31;

    // 0x141045ba0: mov r9, r14
    r9 = v4800;

    // 0x141045ba3: shr r9, 0x20
    r9 = t32;

    // 0x141045ba7: shr r9, cl
    r9 = t33;

    // 0x141045baa: and bl, dil
    rbx = t34;

    // 0x141045bad: xor bl, r10b
    rbx = t35;

    // 0x141045bb0: xor r9, r14
    r9 = t36;

    // 0x141045bb3: imul r9, r11
    r9 = t37;

    // 0x141045bc1: mov r14, rsi
    r14 = v4748;

    // 0x141045bc4: xor r14, r10
    r14 = t38;

    // 0x141045bc7: imul r14, r10
    r14 = t39;

    // 0x141045bcb: mov rcx, r14
    rcx = v4865;

    // 0x141045bce: shr rcx, 0x3c
    rcx = t40;

    // 0x141045bd2: mov r11, r14
    r11 = v4865;

    // 0x141045bd5: shr r11, 0x20
    r11 = t41;

    // 0x141045bd9: shr r11, cl
    r11 = t42;

    // 0x141045bdc: xor r11, r14
    r11 = t43;

    // 0x141045bdf: imul r11, r10
    r11 = t44;

    // 0x141045be3: xor r11, r9
    r11 = t45;

    // 0x141045bf0: mov r15, rsi
    r15 = v4748;

    // 0x141045bf3: xor r15, r14
    r15 = t46;

    // 0x141045bf6: imul r15, r14
    r15 = t47;

    // 0x141045bfa: mov rcx, r15
    rcx = v4923;

    // 0x141045bfd: shr rcx, 0x3c
    rcx = t48;

    // 0x141045c01: mov r10, r15
    r10 = v4923;

    // 0x141045c04: shr r10, 0x20
    r10 = t49;

    // 0x141045c08: shr r10, cl
    r10 = t50;

    // 0x141045c15: xor r12, r11
    r12 = t51;

    // 0x141045c18: xor r10, r15
    r10 = t52;

    // 0x141045c1b: imul r10, r14
    r10 = t53;

    // 0x141045c1f: xor r10, r9
    r10 = t54;

    // 0x141045c2c: xor rsi, r11
    rsi = t55;

    // 0x141045c2f: imul rsi, r11
    rsi = t56;

    // 0x141045c33: mov rcx, rsi
    rcx = v4988;

    // 0x141045c36: shr rcx, 0x3c
    rcx = t57;

    // 0x141045c3a: mov r14, rsi
    r14 = v4988;

    // 0x141045c3d: shr r14, 0x20
    r14 = t58;

    // 0x141045c41: shr r14, cl
    r14 = t59;

    // 0x141045c4e: xor rcx, r10
    rcx = t60;

    // 0x141045c51: or rcx, r12
    rcx = t61;

    // 0x141045c54: xor r14, rsi
    r14 = t62;

    // 0x141045c57: imul r14, r11
    r14 = t63;

    // 0x141045c5b: xor r14, r9
    r14 = t64;

    // 0x141045c68: xor rsi, r14
    rsi = t65;

    // 0x141045c6b: or rsi, rcx
    rsi = t66;

    // 0x141045c6e: not bl
    rbx = t67;

    // 0x141045c70: setne cl
    rcx = t68;

    // 0x141045c73: and cl, bl
    rcx = t69;

    // 0x141045c77: xor bl, cl
    rbx = t70;

    // 0x141045c79: and bl, dil
    rbx = t71;

    // 0x141045c7c: xor bl, cl
    rbx = t72;

    // 0x141045c7e: movzx ecx, bl
    rcx = t73;

    // 0x141045c85: imul r13, rcx
    r13 = t74;

    // 0x141045c89: add r13, r8
    r13 = v5116;

    // 0x141045c96: mov r8, qword ptr [rbp - 0x18]
    r8 = v2820;

    // 0x141045caa: mov rcx, rdx
    rcx = v4410;

    // 0x141045cb1: mov r11, qword ptr [rbp - 0x60]
    r11 = v4306;

    // 0x141045cb9: mov rdi, rsi
    rdi = v5160;

    // 0x141045cc5: mov rbx, r8
    rbx = v5130;

    // 0x141045cc8: mov r15, qword ptr [rbp - 0x50]
    r15 = v2862;

    // 0x141045ce0: sub r8, r13
    r8 = t75;

    // 0x141045ce3: imul r8, rcx
    r8 = v5207;

    // 0x141045ce7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4280;

    // 0x141045ceb: add rcx, r13
    rcx = t76;

    // 0x141045cee: mov r12, r13
    r12 = v5120;

    // 0x141045cf1: add rcx, r8
    rcx = t77;

    // 0x141045cf8: mov r13, r8
    r13 = v5215;

    // 0x141045cfb: mov r8, rdx
    r8 = v4410;

    // 0x141045d0b: lea rcx, [rsi + rdx]
    rcx = v5160;

    // 0x141045d1c: add rdx, rsi
    rdx = v5160;

    // 0x141045d70: mov r10, rsi
    r10 = v5363;

    // 0x141045d7a: mov rcx, r10
    rcx = v5425;

    // 0x141045d81: mov r8, r10
    r8 = v5425;

    // 0x141045da1: mov r10, rsi
    r10 = v5363;

    // 0x141045dab: mov rcx, r10
    rcx = v5490;

    // 0x141045db2: mov rdi, r10
    rdi = v5490;

    // 0x141045dd0: mov r11, rsi
    r11 = v5363;

    // 0x141045dda: mov rcx, r11
    rcx = v5548;

    // 0x141045de1: mov r9, r11
    r9 = v5548;

    // 0x141045e13: mov rcx, rsi
    rcx = v5613;

    // 0x141045e1a: mov r10, rsi
    r10 = v5613;

    // 0x141045e64: mov r10, qword ptr [rbp - 0x98]
    r10 = v4345;

    // 0x141045e6b: mov r9, r10
    r9 = v5712;

    // 0x141045e6e: xor r9, rdi
    r9 = t78;

    // 0x141045e71: imul r9, rdi
    r9 = t79;

    // 0x141045e75: mov rcx, r9
    rcx = v5723;

    // 0x141045e78: shr rcx, 0x3c
    rcx = t80;

    // 0x141045e7c: mov r8, r9
    r8 = v5723;

    // 0x141045e7f: shr r8, 0x20
    r8 = t81;

    // 0x141045e83: shr r8, cl
    r8 = t82;

    // 0x141045e88: xor r8, r9
    r8 = t83;

    // 0x141045e8b: imul r8, rdi
    r8 = t84;

    // 0x141045e99: mov r9, r10
    r9 = v5712;

    // 0x141045e9c: xor r9, rdi
    r9 = t85;

    // 0x141045e9f: imul r9, rdi
    r9 = t86;

    // 0x141045ea3: mov rcx, r9
    rcx = v5781;

    // 0x141045ea6: shr rcx, 0x3c
    rcx = t87;

    // 0x141045eaa: mov rdx, r9
    rdx = v5781;

    // 0x141045ead: shr rdx, 0x20
    rdx = t88;

    // 0x141045eb1: shr rdx, cl
    rdx = t89;

    // 0x141045eb4: xor rdx, r9
    rdx = t90;

    // 0x141045eb7: imul rdx, rdi
    rdx = t91;

    // 0x141045ebb: xor r8, rdx
    r8 = t92;

    // 0x141045ec8: xor rdi, r8
    rdi = t93;

    // 0x141045ed5: mov r9, r10
    r9 = v5712;

    // 0x141045ed8: mov r14, r10
    r14 = v5712;

    // 0x141045edb: xor r9, r8
    r9 = t94;

    // 0x141045ede: imul r9, r8
    r9 = t95;

    // 0x141045ee2: mov rcx, r9
    rcx = v5850;

    // 0x141045ee5: shr rcx, 0x3c
    rcx = t96;

    // 0x141045ee9: mov r10, r9
    r10 = v5850;

    // 0x141045eec: shr r10, 0x20
    r10 = t97;

    // 0x141045ef0: shr r10, cl
    r10 = t98;

    // 0x141045ef3: xor r10, r9
    r10 = t99;

    // 0x141045ef6: imul r10, r8
    r10 = t100;

    // 0x141045efa: xor r10, rdx
    r10 = t101;

    // 0x141045f07: xor rcx, r10
    rcx = t102;

    // 0x141045f18: mov r10, r15
    r10 = v5185;

    // 0x141045f26: mov r11, r12
    r11 = v5229;

    // 0x141045f2d: lea rax, [r12 + r13]
    rax = t103;

    // 0x141045f3b: sub r15, rax
    r15 = t104;

    // 0x141045f3e: neg rax
    rax = t105;

    // 0x141045f41: imul r15, rsi
    r15 = v5972;

    // 0x141045f45: or rcx, rdi
    rcx = t106;

    // 0x141045f48: sete sil
    rsi = t107;

    // 0x141045f56: mov r8, r14
    r8 = v5841;

    // 0x141045f59: xor r8, rdi
    r8 = t108;

    // 0x141045f5c: imul r8, rdi
    r8 = t109;

    // 0x141045f60: mov rcx, r8
    rcx = v6012;

    // 0x141045f63: shr rcx, 0x3c
    rcx = t110;

    // 0x141045f67: mov r9, r8
    r9 = v6012;

    // 0x141045f6a: shr r9, 0x20
    r9 = t111;

    // 0x141045f6e: shr r9, cl
    r9 = t112;

    // 0x141045f71: xor r9, r8
    r9 = t113;

    // 0x141045f74: imul r9, rdi
    r9 = t114;

    // 0x141045f78: and r10b, sil
    r10 = t115;

    // 0x141045f7b: xor r9, rdx
    r9 = t116;

    // 0x141045f8e: sete r12b
    r12 = t117;

    // 0x141045f9c: mov rdi, r14
    rdi = v5841;

    // 0x141045f9f: xor rdi, rsi
    rdi = t118;

    // 0x141045fa2: imul rdi, rsi
    rdi = t119;

    // 0x141045fa6: mov rcx, rdi
    rcx = v6096;

    // 0x141045fa9: shr rcx, 0x3c
    rcx = t120;

    // 0x141045fad: mov r8, rdi
    r8 = v6096;

    // 0x141045fb0: shr r8, 0x20
    r8 = t121;

    // 0x141045fb4: shr r8, cl
    r8 = t122;

    // 0x141045fb7: movzx ecx, r10b
    rcx = t123;

    // 0x141045fbb: and r12d, ecx
    r12 = t124;

    // 0x141045fbe: xor r8, rdi
    r8 = t125;

    // 0x141045fc1: imul r8, rsi
    r8 = t126;

    // 0x141045fc5: xor r8, rdx
    r8 = t127;

    // 0x141045fcc: mov rcx, r8
    rcx = v6148;

    // 0x141045fcf: sub rcx, r11
    rcx = t128;

    // 0x141045fd2: sub rcx, r13
    rcx = t129;

    // 0x141045fd5: sub rcx, r15
    rcx = t130;

    // 0x141045fe2: add r14, rcx
    r14 = t131;

    // 0x141045fe5: imul r14, r12
    r14 = t132;

    // 0x141045fed: lea rcx, [r15 + r14]
    rcx = t133;

    // 0x141045ff1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5231;

    // 0x141045ff5: add rsi, rcx
    rsi = t134;

    // 0x141045ff8: sub rax, rcx
    rax = t135;

    // 0x141046005: mov r11, qword ptr [rbp - 0x10]
    r11 = v4319;

    // 0x141046009: mov r8, r11
    r8 = v6239;

    // 0x14104600c: xor r8, rdx
    r8 = t136;

    // 0x14104600f: imul r8, rdx
    r8 = t137;

    // 0x141046013: mov rcx, r8
    rcx = v6250;

    // 0x141046016: shr rcx, 0x3c
    rcx = t138;

    // 0x14104601a: mov rdi, r8
    rdi = v6250;

    // 0x14104601d: shr rdi, 0x20
    rdi = t139;

    // 0x141046021: shr rdi, cl
    rdi = t140;

    // 0x14104602e: add rbx, rax
    rbx = t141;

    // 0x141046031: xor rdi, r8
    rdi = t142;

    // 0x141046034: imul rdi, rdx
    rdi = t143;

    // 0x141046042: mov r8, r11
    r8 = v6239;

    // 0x141046045: xor r8, rax
    r8 = t144;

    // 0x141046048: imul r8, rax
    r8 = t145;

    // 0x14104604c: mov rcx, r8
    rcx = v6311;

    // 0x14104604f: shr rcx, 0x3c
    rcx = t146;

    // 0x141046053: mov rdx, r8
    rdx = v6311;

    // 0x141046056: shr rdx, 0x20
    rdx = t147;

    // 0x14104605a: shr rdx, cl
    rdx = t148;

    // 0x14104605d: xor rdx, r8
    rdx = t149;

    // 0x141046060: imul rdx, rax
    rdx = t150;

    // 0x141046064: xor rdi, rdx
    rdi = t151;

    // 0x141046071: xor rax, rdi
    rax = t152;

    // 0x14104607e: mov r9, r11
    r9 = v6239;

    // 0x141046081: xor r9, r8
    r9 = t153;

    // 0x141046084: imul r9, r8
    r9 = t154;

    // 0x141046088: mov rcx, r9
    rcx = v6378;

    // 0x14104608b: shr rcx, 0x3c
    rcx = t155;

    // 0x14104608f: mov rdi, r9
    rdi = v6378;

    // 0x141046092: shr rdi, 0x20
    rdi = t156;

    // 0x141046096: shr rdi, cl
    rdi = t157;

    // 0x141046099: xor rdi, r9
    rdi = t158;

    // 0x14104609c: imul rdi, r8
    rdi = t159;

    // 0x1410460a0: xor rdi, rdx
    rdi = t160;

    // 0x1410460ad: mov r9, r11
    r9 = v6239;

    // 0x1410460b0: xor r9, r8
    r9 = t161;

    // 0x1410460b3: imul r9, r8
    r9 = t162;

    // 0x1410460b7: mov rcx, r9
    rcx = v6436;

    // 0x1410460ba: shr rcx, 0x3c
    rcx = t163;

    // 0x1410460be: mov r10, r9
    r10 = v6436;

    // 0x1410460c1: shr r10, 0x20
    r10 = t164;

    // 0x1410460c5: shr r10, cl
    r10 = t165;

    // 0x1410460d2: xor rcx, rdi
    rcx = t166;

    // 0x1410460d5: or rcx, rax
    rcx = t167;

    // 0x1410460d8: xor r10, r9
    r10 = t168;

    // 0x1410460db: imul r10, r8
    r10 = t169;

    // 0x1410460df: xor r10, rdx
    r10 = t170;

    // 0x1410460ec: xor rax, r10
    rax = t171;

    // 0x1410460ef: mov r8, qword ptr [rbp - 0x30]
    r8 = v3025;

    // 0x1410460fe: imul rbx, rdi
    rbx = v6281;

    // 0x141046106: add rsi, rbx
    rsi = t172;

    // 0x141046109: or rax, rcx
    rax = t173;

    // 0x141046112: sete r13b
    r13 = t174;

    // 0x141046116: and r13d, r8d
    r13 = t175;

    // 0x141046119: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5187;

    // 0x141046120: mov rcx, r9
    rcx = v6563;

    // 0x141046126: or rcx, r12
    rcx = t176;

    // 0x141046129: or rcx, qword ptr [rbp - 0x48]
    rcx = t177;

    // 0x141046134: or rcx, r13
    rcx = t178;

    // 0x141046148: imul rax, rcx
    rax = t179;

    // 0x141046156: add rcx, rax
    rcx = t180;

    // 0x141046159: mov rdi, r11
    rdi = v6239;

    // 0x14104615c: imul rcx, r11
    rcx = t181;

    // 0x141046171: xor rdi, r8
    rdi = t182;

    // 0x141046174: imul rdi, r8
    rdi = t183;

    // 0x141046178: mov rcx, rdi
    rcx = v6659;

    // 0x14104617b: shr rcx, 0x3c
    rcx = t184;

    // 0x14104617f: mov rax, rdi
    rax = v6659;

    // 0x141046182: shr rax, 0x20
    rax = t185;

    // 0x141046186: shr rax, cl
    rax = t186;

    // 0x141046189: xor rax, rdi
    rax = t187;

    // 0x14104618c: imul rax, r8
    rax = t188;

    // 0x141046190: xor rax, rdx
    rax = t189;

    // 0x14104619d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5103;

    // 0x1410461a1: imul rcx, rdi
    rcx = t190;

    // 0x1410461af: add r8, rcx
    r8 = t191;

    // 0x1410461b2: mov rdx, r9
    rdx = v6563;

    // 0x1410461b5: imul r8, r9
    r8 = v6716;

    // 0x1410461c0: sub rcx, r8
    rcx = t192;

    // 0x1410461cd: add r8, rcx
    r8 = t193;

    // 0x1410461d8: add rcx, rax
    rcx = t194;

    // 0x1410461e2: sub rax, qword ptr [rbp - 0x80]
    rax = t195;

    // 0x1410461e6: sub rax, qword ptr [rbp - 0x78]
    rax = t196;

    // 0x1410461ea: sub rax, r15
    rax = t197;

    // 0x1410461ed: sub rax, r14
    rax = t198;

    // 0x1410461f0: sub rax, rbx
    rax = t199;

    // 0x1410461fd: add rcx, rax
    rcx = t200;

    // 0x141046200: imul rcx, r13
    rcx = t201;

    // 0x14104620b: add rcx, rsi
    rcx = t202;

    // 0x14104622b: mov r11, qword ptr [rbp - 0x18]
    r11 = v2820;

    // 0x14104623f: mov r8, rcx
    r8 = v6909;

    // 0x14104624c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4293;

    // 0x141046253: imul rax, rsi
    rax = t203;

    // 0x141046261: mov r12, qword ptr [rbp - 0x28]
    r12 = v4459;

    // 0x141046277: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3140;

    // 0x14104629f: add r10, r9
    r10 = v6960;

    // 0x1410462a2: add r10, r14
    r10 = v6966;

    // 0x1410462a9: sub r14, r10
    r14 = v6966;

    // 0x1410462ac: add r9, r14
    r9 = v6990;

    // 0x1410462af: add r8, r9
    r8 = v6917;

    // 0x1410462b2: mov rcx, rdx
    rcx = v6724;

    // 0x1410462b5: imul r8, rdx
    r8 = v7006;

    // 0x1410462c7: add rdx, r15
    rdx = v7031;

    // 0x1410462ca: imul rdx, rdi
    rdx = t204;

    // 0x1410462d2: sub r15, rdx
    r15 = t205;

    // 0x1410462df: add rdx, r15
    rdx = t206;

    // 0x1410462e2: imul rdx, rcx
    rdx = v7066;

    // 0x1410462ea: imul rcx, rsi
    rcx = v6921;

    // 0x1410462f8: imul r8, rcx
    r8 = t207;

    // 0x1410462fc: add r8, rax
    r8 = t208;

    // 0x141046309: imul rdx, rcx
    rdx = t209;

    // 0x14104631b: imul rcx, rsi
    rcx = t210;

    // 0x14104631f: imul rsi, rax
    rsi = t211;

    // 0x141046344: or rax, rdi
    rax = v7151;

    // 0x141046347: add rax, rsi
    rax = t212;

    // 0x14104634a: add rcx, rdx
    rcx = t213;

    // 0x14104634d: add rax, rdx
    rax = t214;

    // 0x141046350: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3632;

    // 0x14104635b: add rax, rdx
    rax = v7176;

    // 0x141046361: mov r12, qword ptr [rbp - 0x38]
    r12 = v6519;

    // 0x141046372: or r11, r13
    r11 = t215;

    // 0x141046375: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6130;

    // 0x141046379: or r11, rsi
    r11 = t216;

    // 0x141046382: or rdi, r11
    rdi = v7227;

    // 0x141046385: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5926;

    // 0x141046389: or rdi, rdx
    rdi = t217;

    // 0x14104638c: mov r13, qword ptr [rbp - 0x10]
    r13 = v6751;

    // 0x141046390: imul r13, rdx
    r13 = v7259;

    // 0x141046398: sub r15, qword ptr [rbp - 0x28]
    r15 = t218;

    // 0x1410463a6: add r13, r15
    r13 = t219;

    // 0x1410463a9: imul r13, rdx
    r13 = v7286;

    // 0x1410463b1: or rdx, rsi
    rdx = t220;

    // 0x1410463be: mov r13, qword ptr [rbp - 0x70]
    r13 = v3140;

    // 0x1410463c6: add rsi, r14
    rsi = v6990;

    // 0x1410463cd: imul rsi, rdx
    rsi = t221;

    // 0x1410463d1: imul rdx, rcx
    rdx = t222;

    // 0x1410463d5: add r8, rdx
    r8 = t223;

    // 0x1410463d8: sub rax, rdx
    rax = t224;

    // 0x1410463db: sub rcx, rdx
    rcx = t225;

    // 0x1410463de: imul rax, r12
    rax = v7356;

    // 0x1410463e2: add r8, rax
    r8 = t226;

    // 0x1410463e5: sub rcx, rax
    rcx = t227;

    // 0x1410463e8: imul rcx, qword ptr [rbp - 0x90]
    rcx = t228;

    // 0x1410463f0: add rcx, r8
    rcx = t229;

    // 0x1410463f3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1410463fa: mov rax, qword ptr [rbp - 0x30]
    rax = v6871;

    // 0x141046415: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4306;

    // 0x14104642b: or rax, r11
    rax = v7227;

    // 0x14104643f: imul rcx, rax
    rcx = t230;

    // 0x141046443: add rdx, rcx
    rdx = t231;

    // 0x14104644b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6635;

    // 0x141046461: imul rcx, rdi
    rcx = t232;

    // 0x14104646f: add rdx, rcx
    rdx = t233;

    // 0x141046472: imul rdx, qword ptr [rbp - 0x118]
    rdx = t234;

    // 0x14104648c: imul rcx, rax
    rcx = t235;

    // 0x14104649a: add rax, rcx
    rax = t236;

    // 0x14104649d: imul rax, qword ptr [rbp - 0x100]
    rax = t237;

    // 0x1410464ca: add rax, rcx
    rax = v7586;

    // 0x1410464cd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7016;

    // 0x1410464e9: add rcx, r14
    rcx = v6990;

    // 0x1410464ec: add r10, rax
    r10 = v7590;

    // 0x1410464f2: add r10, rdx
    r10 = v7598;

    // 0x1410464f5: sub r9, rsi
    r9 = t238;

    // 0x1410464f8: sub rcx, rsi
    rcx = t239;

    // 0x1410464fb: add r10, rsi
    r10 = t240;

    // 0x1410464fe: mov r11, qword ptr [rbp - 0x38]
    r11 = v6519;

    // 0x141046502: imul r9, r11
    r9 = v7654;

    // 0x141046506: sub rcx, r9
    rcx = t241;

    // 0x141046509: add r10, r9
    r10 = t242;

    // 0x14104650c: mov r9, qword ptr [rbp - 0x90]
    r9 = v6556;

    // 0x141046513: imul rcx, r9
    rcx = t243;

    // 0x141046517: add r10, rcx
    r10 = t244;

    // 0x14104652c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4345;

    // 0x141046533: imul rax, rcx
    rax = t245;

    // 0x141046537: imul rax, r9
    rax = t246;

    // 0x14104653b: add rax, rcx
    rax = t247;

    // 0x141046550: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5103;

    // 0x141046554: imul rax, rcx
    rax = t248;

    // 0x141046566: mov r8, qword ptr [rbp - 0x120]
    r8 = v2807;

    // 0x14104656d: imul rsi, r8
    rsi = t249;

    // 0x141046571: xor cl, 1
    rcx = t250;

    // 0x141046574: movzx ecx, cl
    rcx = t251;

    // 0x141046577: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6581;

    // 0x14104657e: or r10, rcx
    r10 = t252;

    // 0x141046581: imul r10, r8
    r10 = t253;

    // 0x14104658f: imul rdi, r10
    rdi = t254;

    // 0x141046593: add rdi, rsi
    rdi = t255;

    // 0x1410465a0: imul rsi, r8
    rsi = t256;

    // 0x1410465a4: imul r10, rdx
    r10 = t257;

    // 0x1410465a8: add r10, rsi
    r10 = t258;

    // 0x1410465ab: imul r10, r9
    r10 = t259;

    // 0x1410465af: add r10, rdi
    r10 = t260;

    // 0x1410465ba: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4722;

    // 0x1410465c1: shl rsi, 0x2a
    rsi = t261;

    // 0x1410465c5: add rsi, qword ptr [rbp - 0xe8]
    rsi = t262;

    // 0x1410465d6: imul rdx, rsi
    rdx = t263;

    // 0x1410465da: mov rdi, rsi
    rdi = v7862;

    // 0x1410465e7: imul rsi, rdi
    rsi = t264;

    // 0x1410465eb: add rsi, qword ptr [rbp - 0xf0]
    rsi = t265;

    // 0x1410465f2: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6599;

    // 0x1410465f9: or rdi, rcx
    rdi = t266;

    // 0x1410465fc: imul rdi, rsi
    rdi = t267;

    // 0x141046600: add rdi, rdx
    rdi = t268;

    // 0x14104660b: mov rdx, qword ptr [rbp - 0x50]
    rdx = t269;

    // 0x14104660f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7261;

    // 0x141046613: sub rdx, rsi
    rdx = t270;

    // 0x141046620: add rcx, rdx
    rcx = t271;

    // 0x141046623: mov r8, qword ptr [rbp - 0x40]
    r8 = v6130;

    // 0x141046627: imul rcx, r8
    rcx = t272;

    // 0x14104662b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6787;

    // 0x141046632: sub rdx, rsi
    rdx = t273;

    // 0x141046635: sub rdx, rcx
    rdx = t274;

    // 0x141046638: mov rdi, rdx
    rdi = v7962;

    // 0x141046645: add rdx, rdi
    rdx = t275;

    // 0x141046648: add rax, qword ptr [rbp - 0x68]
    rax = t276;

    // 0x14104664c: add rax, qword ptr [rbp - 0xb0]
    rax = t277;

    // 0x141046653: add rax, rsi
    rax = t278;

    // 0x141046656: add rax, rcx
    rax = t279;

    // 0x141046663: add rcx, rax
    rcx = t280;

    // 0x141046666: imul rdx, r9
    rdx = t281;

    // 0x14104666a: add rcx, rdx
    rcx = t282;

    // 0x141046675: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7294;

    // 0x141046679: sub r15, rsi
    r15 = t283;

    // 0x141046686: add rax, r15
    rax = t284;

    // 0x141046689: imul rax, r8
    rax = t285;

    // 0x14104668d: sub r15, rax
    r15 = t286;

    // 0x14104669a: add rcx, r15
    rcx = t287;

    // 0x14104669d: imul rcx, r11
    rcx = v8081;

    // 0x1410466a1: sub r15, rcx
    r15 = t288;

    // 0x1410466ae: add r15, rdx
    r15 = t289;

    // 0x1410466b1: imul r15, r9
    r15 = t290;

    // 0x1410466b5: add rbx, qword ptr [rbp - 0x128]
    rbx = v2794;

    // 0x1410466bc: add rbx, qword ptr [rbp - 0x80]
    rbx = t291;

    // 0x1410466c0: add rbx, qword ptr [rbp - 0x28]
    rbx = t292;

    // 0x1410466c4: add rbx, rsi
    rbx = t293;

    // 0x1410466c7: add rbx, rax
    rbx = t294;

    // 0x1410466ca: add rbx, rcx
    rbx = t295;

    // 0x1410466cd: add rbx, r15
    rbx = t296;

    // 0x1410466da: add rax, rbx
    rax = t297;

    // 0x1410466dd: add rax, qword ptr [rbp - 0x30]
    rax = t298;

    // 0x1410466e8: pop rbp
    rbp = v2057;

    // 0x140453dfe: mov rsp, r12
    rsp = v7404;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7396;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7484;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7503;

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
    r9 = v7563;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7706;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7737;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7834;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7905;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140453e0e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x14041b8aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142aa247a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142aa248b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141045583: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14104559e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2794;

    // 0x1410455ad: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t383;
    *(uint8_t*)0x7fff001fed16 = t384;
    *(uint8_t*)0x7fff001fed15 = t385;
    *(uint8_t*)0x7fff001fed14 = t386;
    *(uint8_t*)0x7fff001fed13 = t387;
    *(uint8_t*)0x7fff001fed12 = t388;
    *(uint8_t*)0x7fff001fed11 = t389;
    *(uint64_t*)0x7fff001fed10 = v2807;

    // 0x1410455d3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3d7a1c2c74010789;

    // 0x1410455d6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1410455e7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3d7a1c2c7401078a;

    // 0x1410455f1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141045616: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2862;

    // 0x14104561d: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2920;

    // 0x141045661: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x141045665: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3abc69abe4c9e10;

    // 0x14104568e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3025;

    // 0x141045698: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v3082;

    // 0x1410456ca: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3140;

    // 0x141045703: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3204;

    // 0x14104570a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141045717: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3240;

    // 0x141045722: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3259;

    // 0x141045733: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3276;

    // 0x141045778: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104577e: mov dword ptr [rbp - 0x10], r14d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141045785: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410457b4: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410457bc: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104580b: cmp qword ptr [rbp - 0x68], rsi
    *(bytes<0>*)<sym> = v3204;

    // 0x141045813: cmp rcx, rsi
    *(bytes<0>*)<sym> = v3294;

    // 0x14104582d: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3632;

    // 0x141045841: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104584f: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410458a5: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410458b6: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410458c3: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410458d5: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410458f5: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0xaf;
    *(uint8_t*)0x7fff001fed3e = 0x80;
    *(uint8_t*)0x7fff001fed3d = 0x68;
    *(uint8_t*)0x7fff001fed3c = 0x9b;
    *(uint8_t*)0x7fff001fed3b = 0x3e;
    *(uint8_t*)0x7fff001fed3a = 0xaf;
    *(uint8_t*)0x7fff001fed39 = 0xcd;
    *(uint64_t*)0x7fff001fed38 = v3987;

    // 0x1410459fa: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xe8;
    *(uint8_t*)0x7fff001fedce = 0x6b;
    *(uint8_t*)0x7fff001fedcd = 0xc8;
    *(uint8_t*)0x7fff001fedcc = 0xd2;
    *(uint8_t*)0x7fff001fedcb = 0x7d;
    *(uint8_t*)0x7fff001fedca = 0xd2;
    *(uint8_t*)0x7fff001fedc9 = 0x45;
    *(uint64_t*)0x7fff001fedc8 = v4280;

    // 0x141045a02: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t397;
    *(uint8_t*)0x7fff001fed5e = t398;
    *(uint8_t*)0x7fff001fed5d = t399;
    *(uint8_t*)0x7fff001fed5c = t400;
    *(uint8_t*)0x7fff001fed5b = t401;
    *(uint8_t*)0x7fff001fed5a = t402;
    *(uint8_t*)0x7fff001fed59 = t403;
    *(uint64_t*)0x7fff001fed58 = v4293;

    // 0x141045a0d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v4306;

    // 0x141045a15: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v4319;

    // 0x141045a20: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v4332;

    // 0x141045a2e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t418;
    *(uint8_t*)0x7fff001fed9e = t419;
    *(uint8_t*)0x7fff001fed9d = t420;
    *(uint8_t*)0x7fff001fed9c = t421;
    *(uint8_t*)0x7fff001fed9b = t422;
    *(uint8_t*)0x7fff001fed9a = t423;
    *(uint8_t*)0x7fff001fed99 = t424;
    *(uint64_t*)0x7fff001fed98 = v4345;

    // 0x141045a91: mov qword ptr [r14 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v3987;

    // 0x141045aa9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x941e303d6d6f2080;

    // 0x141045ab9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4459;

    // 0x141045ae9: add edi, eax
    *(bytes<0>*)<sym> = t425;

    // 0x141045afc: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141045b00: adc edi, -1
    *(bytes<0>*)<sym> = t426;

    // 0x141045b1e: cmp rax, r10
    *(bytes<0>*)<sym> = t427;

    // 0x141045b28: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4364;

    // 0x141045b2f: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141045b32: adc esi, edi
    *(bytes<0>*)<sym> = t428;

    // 0x141045b34: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t429;
    *(uint8_t*)0x7fff001fed46 = t430;
    *(uint8_t*)0x7fff001fed45 = t431;
    *(uint8_t*)0x7fff001fed44 = t432;
    *(uint8_t*)0x7fff001fed43 = t433;
    *(uint8_t*)0x7fff001fed42 = t434;
    *(uint8_t*)0x7fff001fed41 = t435;
    *(uint64_t*)0x7fff001fed40 = v4358;

    // 0x141045b42: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t436;
    *(uint8_t*)0x7fff001fed4e = t437;
    *(uint8_t*)0x7fff001fed4d = t438;
    *(uint8_t*)0x7fff001fed4c = t439;
    *(uint8_t*)0x7fff001fed4b = t440;
    *(uint8_t*)0x7fff001fed4a = t441;
    *(uint8_t*)0x7fff001fed49 = t442;
    *(uint64_t*)0x7fff001fed48 = v4661;

    // 0x141045b4c: shr r10d, 0x15
    *(bytes<0>*)<sym> = t443;

    // 0x141045b50: and r10d, 1
    *(bytes<0>*)<sym> = t444;

    // 0x141045b5f: cmp rdi, rbx
    *(bytes<0>*)<sym> = v4661;

    // 0x141045b62: adc r9d, 0
    *(bytes<0>*)<sym> = t445;

    // 0x141045b66: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t446;
    *(uint8_t*)0x7fff001fed56 = t447;
    *(uint8_t*)0x7fff001fed55 = t448;
    *(uint8_t*)0x7fff001fed54 = t449;
    *(uint8_t*)0x7fff001fed53 = t450;
    *(uint8_t*)0x7fff001fed52 = t451;
    *(uint8_t*)0x7fff001fed51 = t452;
    *(uint64_t*)0x7fff001fed50 = v4722;

    // 0x141045b77: shr edi, 0x15
    *(bytes<0>*)<sym> = t453;

    // 0x141045b7a: and edi, 1
    *(bytes<0>*)<sym> = t454;

    // 0x141045c7e: movzx ecx, bl
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x141045c81: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t457;
    *(uint8_t*)0x7fff001fedde = t458;
    *(uint8_t*)0x7fff001feddd = t459;
    *(uint8_t*)0x7fff001feddc = t460;
    *(uint8_t*)0x7fff001feddb = t461;
    *(uint8_t*)0x7fff001fedda = t462;
    *(uint8_t*)0x7fff001fedd9 = t463;
    *(uint64_t*)0x7fff001fedd8 = v5103;

    // 0x141045ccf: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5187;

    // 0x141045cf4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v5231;

    // 0x141045d15: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xffffffee7a4e8400;

    // 0x141045d25: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141045f10: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x141045f1e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5926;

    // 0x141045f22: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t471;
    *(uint8_t*)0x7fff001fedbe = t472;
    *(uint8_t*)0x7fff001fedbd = t473;
    *(uint8_t*)0x7fff001fedbc = t474;
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint64_t*)0x7fff001fedb8 = v5250;

    // 0x141045f29: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v5229;

    // 0x141045f8b: cmp r9, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x141045fb7: movzx ecx, r10b
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x141045fbb: and r12d, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x141045fc8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t489;
    *(uint8_t*)0x7fff001fede6 = t490;
    *(uint8_t*)0x7fff001fede5 = t491;
    *(uint8_t*)0x7fff001fede4 = t492;
    *(uint8_t*)0x7fff001fede3 = t493;
    *(uint8_t*)0x7fff001fede2 = t494;
    *(uint8_t*)0x7fff001fede1 = t495;
    *(uint64_t*)0x7fff001fede0 = v6148;

    // 0x141045fe9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t496;
    *(uint8_t*)0x7fff001fedf6 = t497;
    *(uint8_t*)0x7fff001fedf5 = t498;
    *(uint8_t*)0x7fff001fedf4 = t499;
    *(uint8_t*)0x7fff001fedf3 = t500;
    *(uint8_t*)0x7fff001fedf2 = t501;
    *(uint8_t*)0x7fff001fedf1 = t502;
    *(uint64_t*)0x7fff001fedf0 = v6130;

    // 0x141046102: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6519;

    // 0x141046116: and r13d, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x14104612d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t504;
    *(uint8_t*)0x7fff001fed76 = t505;
    *(uint8_t*)0x7fff001fed75 = t506;
    *(uint8_t*)0x7fff001fed74 = t507;
    *(uint8_t*)0x7fff001fed73 = t508;
    *(uint8_t*)0x7fff001fed72 = t509;
    *(uint8_t*)0x7fff001fed71 = t510;
    *(uint64_t*)0x7fff001fed70 = v6581;

    // 0x141046137: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t511;
    *(uint8_t*)0x7fff001fed6e = t512;
    *(uint8_t*)0x7fff001fed6d = t513;
    *(uint8_t*)0x7fff001fed6c = t514;
    *(uint8_t*)0x7fff001fed6b = t515;
    *(uint8_t*)0x7fff001fed6a = t516;
    *(uint8_t*)0x7fff001fed69 = t517;
    *(uint64_t*)0x7fff001fed68 = v6599;

    // 0x141046160: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t518;
    *(uint8_t*)0x7fff001fed7e = t519;
    *(uint8_t*)0x7fff001fed7d = t520;
    *(uint8_t*)0x7fff001fed7c = t521;
    *(uint8_t*)0x7fff001fed7b = t522;
    *(uint8_t*)0x7fff001fed7a = t523;
    *(uint8_t*)0x7fff001fed79 = t524;
    *(uint64_t*)0x7fff001fed78 = v6635;

    // 0x1410461b9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t525;
    *(uint8_t*)0x7fff001fed86 = t526;
    *(uint8_t*)0x7fff001fed85 = t527;
    *(uint8_t*)0x7fff001fed84 = t528;
    *(uint8_t*)0x7fff001fed83 = t529;
    *(uint8_t*)0x7fff001fed82 = t530;
    *(uint8_t*)0x7fff001fed81 = t531;
    *(uint64_t*)0x7fff001fed80 = v6726;

    // 0x1410461d0: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v6751;

    // 0x1410461d4: add qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t539;
    *(uint8_t*)0x7fff001fede6 = t540;
    *(uint8_t*)0x7fff001fede5 = t541;
    *(uint8_t*)0x7fff001fede4 = t542;
    *(uint8_t*)0x7fff001fede3 = t543;
    *(uint8_t*)0x7fff001fede2 = t544;
    *(uint8_t*)0x7fff001fede1 = t545;
    *(uint64_t*)0x7fff001fede0 = t269;

    // 0x1410461db: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t546;
    *(uint8_t*)0x7fff001fed8e = t547;
    *(uint8_t*)0x7fff001fed8d = t548;
    *(uint8_t*)0x7fff001fed8c = t549;
    *(uint8_t*)0x7fff001fed8b = t550;
    *(uint8_t*)0x7fff001fed8a = t551;
    *(uint8_t*)0x7fff001fed89 = t552;
    *(uint64_t*)0x7fff001fed88 = v6787;

    // 0x141046204: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t553;
    *(uint8_t*)0x7fff001feda6 = t554;
    *(uint8_t*)0x7fff001feda5 = t555;
    *(uint8_t*)0x7fff001feda4 = t556;
    *(uint8_t*)0x7fff001feda3 = t557;
    *(uint8_t*)0x7fff001feda2 = t558;
    *(uint8_t*)0x7fff001feda1 = t559;
    *(uint64_t*)0x7fff001feda0 = v6556;

    // 0x14104620e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t560;
    *(uint8_t*)0x7fff001fee06 = t561;
    *(uint8_t*)0x7fff001fee05 = t562;
    *(uint8_t*)0x7fff001fee04 = t563;
    *(uint8_t*)0x7fff001fee03 = t564;
    *(uint8_t*)0x7fff001fee02 = t565;
    *(uint8_t*)0x7fff001fee01 = t566;
    *(uint64_t*)0x7fff001fee00 = v6871;

    // 0x14104627f: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6943;

    // 0x1410462b9: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0xd1;
    *(uint8_t*)0x7fff001fee16 = 0x36;
    *(uint8_t*)0x7fff001fee15 = 0x4b;
    *(uint8_t*)0x7fff001fee14 = 0xcd;
    *(uint8_t*)0x7fff001fee13 = 0xec;
    *(uint8_t*)0x7fff001fee12 = 0x9d;
    *(uint8_t*)0x7fff001fee11 = 0x9b;
    *(uint64_t*)0x7fff001fee10 = v7016;

    // 0x1410462ce: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t567;
    *(uint8_t*)0x7fff001fedb6 = t568;
    *(uint8_t*)0x7fff001fedb5 = t569;
    *(uint8_t*)0x7fff001fedb4 = t570;
    *(uint8_t*)0x7fff001fedb3 = t571;
    *(uint8_t*)0x7fff001fedb2 = t572;
    *(uint8_t*)0x7fff001fedb1 = t573;
    *(uint64_t*)0x7fff001fedb0 = v7041;

    // 0x1410462e6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t574;
    *(uint8_t*)0x7fff001fee0e = t575;
    *(uint8_t*)0x7fff001fee0d = t576;
    *(uint8_t*)0x7fff001fee0c = t577;
    *(uint8_t*)0x7fff001fee0b = t578;
    *(uint8_t*)0x7fff001fee0a = t579;
    *(uint8_t*)0x7fff001fee09 = t580;
    *(uint64_t*)0x7fff001fee08 = v7074;

    // 0x141046394: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v7261;

    // 0x1410463ad: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v7294;

    // 0x1410463fe: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t595;
    *(uint8_t*)0x7fff001fee46 = t596;
    *(uint8_t*)0x7fff001fee45 = t597;
    *(uint8_t*)0x7fff001fee44 = t598;
    *(uint8_t*)0x7fff001fee43 = t599;
    *(uint8_t*)0x7fff001fee42 = t600;
    *(uint8_t*)0x7fff001fee41 = t601;
    *(uint64_t*)0x7fff001fee40 = v7406;

    // 0x141046402: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t602;
    *(uint8_t*)0x7fff001fee4e = t603;
    *(uint8_t*)0x7fff001fee4d = t604;
    *(uint8_t*)0x7fff001fee4c = t605;
    *(uint8_t*)0x7fff001fee4b = t606;
    *(uint8_t*)0x7fff001fee4a = t607;
    *(uint8_t*)0x7fff001fee49 = t608;
    *(uint64_t*)0x7fff001fee48 = v7396;

    // 0x141046446: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t609;
    *(uint8_t*)0x7fff001fee8e = t610;
    *(uint8_t*)0x7fff001fee8d = t611;
    *(uint8_t*)0x7fff001fee8c = t612;
    *(uint8_t*)0x7fff001fee8b = t613;
    *(uint8_t*)0x7fff001fee8a = t614;
    *(uint8_t*)0x7fff001fee89 = t615;
    *(uint64_t*)0x7fff001fee88 = v7484;

    // 0x141046452: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t616;
    *(uint8_t*)0x7fff001fee96 = t617;
    *(uint8_t*)0x7fff001fee95 = t618;
    *(uint8_t*)0x7fff001fee94 = t619;
    *(uint8_t*)0x7fff001fee93 = t620;
    *(uint8_t*)0x7fff001fee92 = t621;
    *(uint8_t*)0x7fff001fee91 = t622;
    *(uint64_t*)0x7fff001fee90 = v7503;

    // 0x14104647a: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t623;
    *(uint8_t*)0x7fff001feeee = t624;
    *(uint8_t*)0x7fff001feeed = t625;
    *(uint8_t*)0x7fff001feeec = t626;
    *(uint8_t*)0x7fff001feeeb = t627;
    *(uint8_t*)0x7fff001feeea = t628;
    *(uint8_t*)0x7fff001feee9 = t629;
    *(uint64_t*)0x7fff001feee8 = v7532;

    // 0x1410464a5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t630;
    *(uint8_t*)0x7fff001fef2e = t631;
    *(uint8_t*)0x7fff001fef2d = t632;
    *(uint8_t*)0x7fff001fef2c = t633;
    *(uint8_t*)0x7fff001fef2b = t634;
    *(uint8_t*)0x7fff001fef2a = t635;
    *(uint8_t*)0x7fff001fef29 = t636;
    *(uint64_t*)0x7fff001fef28 = v7563;

    // 0x14104651a: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v7706;

    // 0x14104653e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t644;
    *(uint8_t*)0x7fff001fef3e = t645;
    *(uint8_t*)0x7fff001fef3d = t646;
    *(uint8_t*)0x7fff001fef3c = t647;
    *(uint8_t*)0x7fff001fef3b = t648;
    *(uint8_t*)0x7fff001fef3a = t649;
    *(uint8_t*)0x7fff001fef39 = t650;
    *(uint64_t*)0x7fff001fef38 = v7737;

    // 0x141046574: movzx ecx, cl
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x1410465b2: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t653;
    *(uint8_t*)0x7fff001fef46 = t654;
    *(uint8_t*)0x7fff001fef45 = t655;
    *(uint8_t*)0x7fff001fef44 = t656;
    *(uint8_t*)0x7fff001fef43 = t657;
    *(uint8_t*)0x7fff001fef42 = t658;
    *(uint8_t*)0x7fff001fef41 = t659;
    *(uint64_t*)0x7fff001fef40 = v7834;

    // 0x141046603: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t660;
    *(uint8_t*)0x7fff001fef66 = t661;
    *(uint8_t*)0x7fff001fef65 = t662;
    *(uint8_t*)0x7fff001fef64 = t663;
    *(uint8_t*)0x7fff001fef63 = t664;
    *(uint8_t*)0x7fff001fef62 = t665;
    *(uint8_t*)0x7fff001fef61 = t666;
    *(uint64_t*)0x7fff001fef60 = v7905;

    // 0x14104666d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v8028;

    // 0x140453e01: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140453e06;

    // 0x140453e0e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140453e12;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t674;
    *(uint8_t*)0xaf80689b3eafcd1d = t674;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t675;
    *(uint8_t*)0xaf80689b3eafcd1d = t675;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t676;
    *(uint8_t*)0xaf80689b3eafcd1d = t676;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t677;
    *(uint8_t*)0xaf80689b3eafcd1d = t677;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t678;
    *(uint8_t*)0xaf80689b3eafcd1d = t678;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t679;
    *(uint8_t*)0xaf80689b3eafcd1d = t679;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t680;
    *(uint8_t*)0xaf80689b3eafcd1d = t680;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t681;
    *(uint8_t*)0xaf80689b3eafcd1d = t681;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t682;
    *(uint8_t*)0xaf80689b3eafcd1d = t682;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t683;
    *(uint8_t*)0xaf80689b3eafcd1d = t683;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t684;
    *(uint8_t*)0xaf80689b3eafcd1d = t684;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t685;
    *(uint8_t*)0xaf80689b3eafcd1d = t685;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t686;
    *(uint8_t*)0xaf80689b3eafcd1d = t686;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t687;
    *(uint8_t*)0xaf80689b3eafcd1d = t687;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t688;
    *(uint8_t*)0xaf80689b3eafcd1d = t688;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t689;
    *(uint8_t*)0xaf80689b3eafcd1d = t689;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t690;
    *(uint8_t*)0xaf80689b3eafcd1d = t690;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t691;
    *(uint8_t*)0xaf80689b3eafcd1d = t691;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t692;
    *(uint8_t*)0xaf80689b3eafcd1d = t692;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t693;
    *(uint8_t*)0xaf80689b3eafcd1d = t693;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t694;
    *(uint8_t*)0xaf80689b3eafcd1d = t694;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t695;
    *(uint8_t*)0xaf80689b3eafcd1d = t695;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t696;
    *(uint8_t*)0xaf80689b3eafcd1d = t696;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t697;
    *(uint8_t*)0xaf80689b3eafcd1d = t697;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t698;
    *(uint8_t*)0xaf80689b3eafcd1d = t698;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t699;
    *(uint8_t*)0xaf80689b3eafcd1d = t699;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t700;
    *(uint8_t*)0xaf80689b3eafcd1d = t700;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t701;
    *(uint8_t*)0xaf80689b3eafcd1d = t701;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t702;
    *(uint8_t*)0xaf80689b3eafcd1d = t702;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t703;
    *(uint8_t*)0xaf80689b3eafcd1d = t703;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t704;
    *(uint8_t*)0xaf80689b3eafcd1d = t704;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t705;
    *(uint8_t*)0xaf80689b3eafcd1d = t705;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t706;
    *(uint8_t*)0xaf80689b3eafcd1d = t706;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t707;
    *(uint8_t*)0xaf80689b3eafcd1d = t707;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t708;
    *(uint8_t*)0xaf80689b3eafcd1d = t708;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t709;
    *(uint8_t*)0xaf80689b3eafcd1d = t709;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t710;
    *(uint8_t*)0xaf80689b3eafcd1d = t710;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t711;
    *(uint8_t*)0xaf80689b3eafcd1d = t711;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t712;
    *(uint8_t*)0xaf80689b3eafcd1d = t712;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t713;
    *(uint8_t*)0xaf80689b3eafcd1d = t713;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t714;
    *(uint8_t*)0xaf80689b3eafcd1d = t714;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t715;
    *(uint8_t*)0xaf80689b3eafcd1d = t715;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t716;
    *(uint8_t*)0xaf80689b3eafcd1d = t716;
```
