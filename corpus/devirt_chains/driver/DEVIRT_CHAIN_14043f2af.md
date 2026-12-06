# Devirtualized pseudocode — chain driver_14043f2af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f2af` |
| seed | `0xb9ea04cf13d2829` |
| insns_emulated | `4000` |
| expected_insns | `1076` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe499f7c76431b55a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1916 |
| raw mem_writes | 5564 |
| stmts after lifting | 7480 |
| constant-only writes before fold | 6051 |
| constant-only writes after fold  | 6051 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 5271 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xaad64c9141db3486
   rcx = 0x70115c869a55d4cc
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe499f7c76431b55c
```

## CSE common sub-expressions

```
    t1 = (v4828 ^ v4824)
    t2 = (v4830 * v4824)
    t3 = (v4841 >> 0x3c)
    t4 = (v4850 >> 0x20)
    t5 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
    t6 = (v4859 ^ v4837)
    t7 = (v4876 * v4824)
    t8 = (v4889 ^ v4887)
    t9 = (v4891 * v4887)
   t10 = (v4902 >> 0x3c)
   t11 = (v4911 >> 0x20)
   t12 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
   t13 = (v4920 ^ v4898)
   t14 = (v4927 * v4887)
   t15 = (v4934 ^ v4883)
   t16 = (v4945 ^ v4938)
   t17 = (v4956 ^ v4954)
   t18 = (v4960 * v4954)
   t19 = (v4971 >> 0x3c)
   t20 = (v4980 >> 0x20)
   t21 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t22 = (v4989 ^ v4967)
   t23 = (v4996 * v4954)
   t24 = (v5003 ^ v4883)
   t25 = (v5014 ^ v5007)
   t26 = (v5016 | v4947)
   t27 = concat(0x6aea8e, ((v5107 == 1) ? 0x1 : 0x0))
   t28 = (v5113 ^ v5111)
   t29 = (v5115 * v5111)
   t30 = (v5126 >> 0x3c)
   t31 = (v5135 >> 0x20)
   t32 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
   t33 = (v5144 ^ v5122)
   t34 = (v5151 * v5111)
   t35 = (v5158 ^ v4883)
   t36 = concat(0x0, ((v5184 == 1) ? 0x1 : 0x0))
   t37 = (v5214 ^ v5212)
   t38 = (v5216 * v5212)
   t39 = (v5227 >> 0x3c)
   t40 = (v5236 >> 0x20)
   t41 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
   t42 = (v5245 ^ v5223)
   t43 = (v5252 * v5212)
   t44 = (v5259 ^ v4883)
   t45 = (v5281 - v4442)
   t46 = (v5315 + v5307)
   t47 = (v5346 >> 0x32)
   t48 = zext<?>(v5355)
   t49 = (v5336 * v5356)
   t50 = (v5373 >> 0x32)
   t51 = zext<?>(v5382)
   t52 = zext<?>(v5393)
   t53 = zext<?>(v5396)
   t54 = (v5403 >> 0x19)
   t55 = (v5391 >> 0x19)
   t56 = zext<?>(v5421)
   t57 = zext<?>(v5424)
   t58 = zext<?>(v5432)
   t59 = zext<?>(v5440)
   t60 = concat(0x0, (((~(v5457) & ~(v5461)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5465)
   t62 = zext<?>(v5474)
   t63 = zext<?>(v5483)
   t64 = concat(0x0, (((~(v5500) & ~(v5504)) == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v5520 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5524)
   t67 = zext<?>(v5532)
   t68 = zext<?>(v5540)
   t69 = zext<?>(v5551)
   t70 = zext<?>(v5559)
   t71 = (v5344 >> 0x3f)
   t72 = zext<?>(v5574)
   t73 = concat(extract<63:8>(v5575), (extract<7:0>(v5567) ^ extract<7:0>(v5559)))
   t74 = concat(extract<63:8>(v5575), ((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)))
   t75 = concat(extract<63:8>(v5575), (((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559)))
   t76 = (v5475 << 0x19)
   t77 = (v5441 | v5598)
   t78 = (v5612 & v5605)
   t79 = (v5541 << 0x32)
   t80 = (v5614 | v5621)
   t81 = (v5637 ^ v5635)
   t82 = (v5639 * v5635)
   t83 = (v5650 >> 0x3c)
   t84 = (v5659 >> 0x20)
   t85 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
   t86 = (v5668 ^ v5646)
   t87 = (v5684 ^ v5682)
   t88 = (v5686 * v5682)
   t89 = (v5697 >> 0x3c)
   t90 = (v5706 >> 0x20)
   t91 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
   t92 = (v5675 * v5635)
   t93 = (v5715 ^ v5693)
   t94 = (v5726 * v5682)
   t95 = (v5722 ^ v5733)
   t96 = (v5746 ^ v5744)
   t97 = (v5748 * v5744)
   t98 = (v5759 >> 0x3c)
   t99 = (v5768 >> 0x20)
  t100 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
  t101 = (v5784 ^ v5737)
  t102 = (v5777 ^ v5755)
  t103 = (v5793 * v5744)
  t104 = (v5800 ^ v5733)
  t105 = (v5811 ^ v5804)
  t106 = (v5813 | v5786)
  t107 = (v5628 ^ v5827)
  t108 = (v5829 * v5827)
  t109 = (v5840 >> 0x3c)
  t110 = (v5849 >> 0x20)
  t111 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t112 = (v5858 ^ v5836)
  t113 = (v5865 * v5827)
  t114 = (v5872 ^ v5733)
  t115 = (v5883 ^ v5876)
  t116 = (v5885 | v5820)
  t117 = concat(extract<63:8>(v5575), ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559))))
  t118 = concat(extract<63:8>(v5892), ((v5897 == 0) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v5892), (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559)))))
  t120 = zext<?>(v5910)
  t121 = concat(extract<63:8>(v5911), (extract<7:0>(v5567) ^ (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559))))))
  t122 = concat(extract<63:8>(v5911), ((extract<7:0>(v5567) ^ (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559))))) & extract<7:0>(v5567)))
  t123 = concat(extract<63:8>(v5911), (((extract<7:0>(v5567) ^ (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559))))) & extract<7:0>(v5567)) ^ (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559))))))
  t124 = zext<?>(v5935)
  t125 = (v6502 - v6120)
  t126 = (v6896 - v6889)
  t127 = (v6951 + v6889)
  t128 = (v6963 * v6965)
  t129 = (v6983 * v6985)
  t130 = concat(extract<63:8>(v6975), 0x0)
  t131 = (v7325 * v7327)
  t132 = (v7345 - v7341)
  t133 = (v7333 - v7341)
  t134 = (v7422 * v7424)
  t135 = (v7430 * v7424)
  t136 = (v7535 * v7537)
  t137 = zext<?>(v7603)
  t138 = zext<?>(v7606)
  t139 = (v7615 * v7607)
  t140 = (v7607 * v7621)
  t141 = (v7566 * v7621)
  t142 = -(v7586)
  t143 = (v7623 - v7586)
  t144 = (v7627 - v7586)
  t145 = (v7617 - v7586)
  t146 = (v7827 - v7821)
  t147 = (v7813 - v7821)
  t148 = (v7934 + v5263)
  t149 = (v7936 + v7944)
  t150 = zext<?>(v8621)
  t151 = (v8626 ^ v8624)
  t152 = (v8628 * v8624)
  t153 = (v8639 >> 0x3c)
  t154 = (v8648 >> 0x20)
  t155 = (v8650 >> (zext<64>(extract<7:0>(v8641)) & 0x3f))
  t156 = (v8666 ^ v8664)
  t157 = (v8668 * v8664)
  t158 = (v8679 >> 0x3c)
  t159 = (v8688 >> 0x20)
  t160 = (v8690 >> (zext<64>(extract<7:0>(v8681)) & 0x3f))
  t161 = (v8657 ^ v8635)
  t162 = (v8704 * v8624)
  t163 = (v8697 ^ v8675)
  t164 = (v8715 * v8664)
  t165 = (v8711 ^ v8722)
  t166 = (v8735 ^ v8726)
  t167 = (v8748 ^ v8744)
  t168 = (v8750 * v8744)
  t169 = (v8761 >> 0x3c)
  t170 = (v8770 >> 0x20)
  t171 = (v8772 >> (zext<64>(extract<7:0>(v8763)) & 0x3f))
  t172 = (v8779 ^ v8757)
  t173 = (v8786 * v8744)
  t174 = (v8793 ^ v8733)
  t175 = (v8817 ^ v8797)
  t176 = (v8819 | v8737)
  t177 = concat(0x0, ((v8838 == 1) ? 0x1 : 0x0))
  t178 = (v8844 ^ v8842)
  t179 = (v8846 * v8842)
  t180 = (v8857 >> 0x3c)
  t181 = (v8866 >> 0x20)
  t182 = (v8868 >> (zext<64>(extract<7:0>(v8859)) & 0x3f))
  t183 = (v8875 ^ v8853)
  t184 = (v8882 * v8842)
  t185 = (v8889 ^ v8804)
  t186 = concat(0x0, ((v8908 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v8914)
  t188 = (v8600 * v8915)
  t189 = (v8928 + v8922)
  t190 = (v8952 + v8944)
  t191 = (v9003 - v8996)
  t192 = (v9026 + v9018)
  t193 = (v9343 * v8926)
  t194 = (v9368 + v9351)
  t195 = (v9396 + v9388)
  t196 = (v9487 * v9005)
  t197 = (v9499 - v9442)
  t198 = (v9522 - v9114)
  t199 = (v9538 + v9530)
  t200 = (v9630 * v9355)
  t201 = (v9692 + v9648)
  t202 = (v11257 ^ v11255)
  t203 = (v11259 * v11255)
  t204 = (v11270 >> 0x3c)
  t205 = (v11279 >> 0x20)
  t206 = (v11281 >> (zext<64>(extract<7:0>(v11272)) & 0x3f))
  t207 = (v11288 ^ v11266)
  t208 = (v11313 * v11255)
  t209 = (v11320 ^ v8733)
  t210 = (v11376 + v11368)
  t211 = (v12037 - v11778)
  t212 = (v12075 - v12019)
  t213 = (v12316 - v11929)
  t214 = (v12318 - v11863)
  t215 = (v12334 + v12326)
  t216 = (v12344 - v11778)
  t217 = (v12643 - v12641)
  t218 = (v12645 + v12653)
  t219 = (v12758 * v8746)
  t220 = (v12760 - v12766)
  t221 = (v12874 - v12876)
  t222 = (v12903 - v12897)
  t223 = (v12919 + v12911)
  t224 = (v12876 + v12897)
  t225 = (v12878 - v12897)
  t226 = (v13158 - v12266)
  t227 = (v13186 + v13184)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2403)
  t292 = extract<55:48>(v2403)
  t293 = extract<47:40>(v2403)
  t294 = extract<39:32>(v2403)
  t295 = extract<31:24>(v2403)
  t296 = extract<23:16>(v2403)
  t297 = extract<15:8>(v2403)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v3316)
  t313 = extract<55:48>(v3316)
  t314 = extract<47:40>(v3316)
  t315 = extract<39:32>(v3316)
  t316 = extract<31:24>(v3316)
  t317 = extract<23:16>(v3316)
  t318 = extract<15:8>(v3316)
  t319 = extract<63:56>(v3329)
  t320 = extract<55:48>(v3329)
  t321 = extract<47:40>(v3329)
  t322 = extract<39:32>(v3329)
  t323 = extract<31:24>(v3329)
  t324 = extract<23:16>(v3329)
  t325 = extract<15:8>(v3329)
  t326 = extract<63:56>(v3355)
  t327 = extract<55:48>(v3355)
  t328 = extract<47:40>(v3355)
  t329 = extract<39:32>(v3355)
  t330 = extract<31:24>(v3355)
  t331 = extract<23:16>(v3355)
  t332 = extract<15:8>(v3355)
  t333 = extract<63:56>(v3368)
  t334 = extract<55:48>(v3368)
  t335 = extract<47:40>(v3368)
  t336 = extract<39:32>(v3368)
  t337 = extract<31:24>(v3368)
  t338 = extract<23:16>(v3368)
  t339 = extract<15:8>(v3368)
  t340 = extract<63:56>(v3385)
  t341 = extract<55:48>(v3385)
  t342 = extract<47:40>(v3385)
  t343 = extract<39:32>(v3385)
  t344 = extract<31:24>(v3385)
  t345 = extract<23:16>(v3385)
  t346 = extract<15:8>(v3385)
  t347 = extract<63:56>(v3398)
  t348 = extract<55:48>(v3398)
  t349 = extract<47:40>(v3398)
  t350 = extract<39:32>(v3398)
  t351 = extract<31:24>(v3398)
  t352 = extract<23:16>(v3398)
  t353 = extract<15:8>(v3398)
  t354 = extract<63:56>(v3411)
  t355 = extract<55:48>(v3411)
  t356 = extract<47:40>(v3411)
  t357 = extract<39:32>(v3411)
  t358 = extract<31:24>(v3411)
  t359 = extract<23:16>(v3411)
  t360 = extract<15:8>(v3411)
  t361 = extract<63:56>(v3424)
  t362 = extract<55:48>(v3424)
  t363 = extract<47:40>(v3424)
  t364 = extract<39:32>(v3424)
  t365 = extract<31:24>(v3424)
  t366 = extract<23:16>(v3424)
  t367 = extract<15:8>(v3424)
  t368 = extract<63:56>(v3437)
  t369 = extract<55:48>(v3437)
  t370 = extract<47:40>(v3437)
  t371 = extract<39:32>(v3437)
  t372 = extract<31:24>(v3437)
  t373 = extract<23:16>(v3437)
  t374 = extract<15:8>(v3437)
  t375 = extract<63:56>(v3450)
  t376 = extract<55:48>(v3450)
  t377 = extract<47:40>(v3450)
  t378 = extract<39:32>(v3450)
  t379 = extract<31:24>(v3450)
  t380 = extract<23:16>(v3450)
  t381 = extract<15:8>(v3450)
  t382 = (v5169 - v5176)
  t383 = extract<63:56>(v5263)
  t384 = extract<55:48>(v5263)
  t385 = extract<47:40>(v5263)
  t386 = extract<39:32>(v5263)
  t387 = extract<31:24>(v5263)
  t388 = extract<23:16>(v5263)
  t389 = extract<15:8>(v5263)
  t390 = extract<31:0>(v3424)
  t391 = extract<63:56>(v5356)
  t392 = extract<55:48>(v5356)
  t393 = extract<47:40>(v5356)
  t394 = extract<39:32>(v5356)
  t395 = (extract<31:0>(v5375) + extract<31:0>(v5348))
  t396 = extract<31:0>(v5369)
  t397 = extract<31:0>((v5344 + v5369))
  t398 = extract<31:0>(v5412)
  t399 = (v5421 & 0x1ffffff)
  t400 = (v5393 & 0x1ffffff)
  t401 = (v5396 & 0x1ffffff)
  t402 = (v5432 - v5440)
  t403 = (extract<31:0>(v5405) + extract<31:0>(v5463))
  t404 = (extract<31:0>(v5412) + v5465)
  t405 = (0x1ffffff & v5474)
  t406 = (v5424 - v5483)
  t407 = (v5465 & 0x1ffffff)
  t408 = (extract<31:0>(v5522) & extract<31:0>(v5463))
  t409 = (v5524 | extract<31:0>(v5506))
  t410 = (v5532 + v5382)
  t411 = (v5540 >> 0xd)
  t412 = (v5551 & 0x1)
  t413 = extract<31:0>(v5567)
  t414 = (((extract<7:0>(v5567) ^ (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559))))) & extract<7:0>(v5567)) ^ (((v5897 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5567) ^ extract<7:0>(v5559)) & extract<7:0>(v5567)) ^ extract<7:0>(v5559)))))
  t415 = zext<?>(v5934)
  t416 = extract<63:56>(v6081)
  t417 = extract<55:48>(v6081)
  t418 = extract<47:40>(v6081)
  t419 = extract<39:32>(v6081)
  t420 = extract<31:24>(v6081)
  t421 = extract<23:16>(v6081)
  t422 = extract<15:8>(v6081)
  t423 = extract<63:56>(v6596)
  t424 = extract<55:48>(v6596)
  t425 = extract<47:40>(v6596)
  t426 = extract<39:32>(v6596)
  t427 = extract<31:24>(v6596)
  t428 = extract<23:16>(v6596)
  t429 = extract<15:8>(v6596)
  t430 = extract<63:56>(v7228)
  t431 = extract<55:48>(v7228)
  t432 = extract<47:40>(v7228)
  t433 = extract<39:32>(v7228)
  t434 = extract<31:24>(v7228)
  t435 = extract<23:16>(v7228)
  t436 = extract<15:8>(v7228)
  t437 = extract<63:56>(v6955)
  t438 = extract<55:48>(v6955)
  t439 = extract<47:40>(v6955)
  t440 = extract<39:32>(v6955)
  t441 = extract<31:24>(v6955)
  t442 = extract<23:16>(v6955)
  t443 = extract<15:8>(v6955)
  t444 = extract<63:56>(v6975)
  t445 = extract<55:48>(v6975)
  t446 = extract<47:40>(v6975)
  t447 = extract<39:32>(v6975)
  t448 = extract<31:24>(v6975)
  t449 = extract<23:16>(v6975)
  t450 = extract<15:8>(v6975)
  t451 = extract<63:56>(v6995)
  t452 = extract<55:48>(v6995)
  t453 = extract<47:40>(v6995)
  t454 = extract<39:32>(v6995)
  t455 = extract<31:24>(v6995)
  t456 = extract<23:16>(v6995)
  t457 = extract<15:8>(v6995)
  t458 = extract<63:56>(v7403)
  t459 = extract<55:48>(v7403)
  t460 = extract<47:40>(v7403)
  t461 = extract<39:32>(v7403)
  t462 = extract<31:24>(v7403)
  t463 = extract<23:16>(v7403)
  t464 = extract<15:8>(v7403)
  t465 = extract<63:56>(v7547)
  t466 = extract<55:48>(v7547)
  t467 = extract<47:40>(v7547)
  t468 = extract<39:32>(v7547)
  t469 = extract<31:24>(v7547)
  t470 = extract<23:16>(v7547)
  t471 = extract<15:8>(v7547)
  t472 = extract<31:0>((v7566 + v7596))
  t473 = (v7603 + 0x1c7235c6)
  t474 = extract<63:56>(v7779)
  t475 = extract<55:48>(v7779)
  t476 = extract<47:40>(v7779)
  t477 = extract<39:32>(v7779)
  t478 = extract<31:24>(v7779)
  t479 = extract<23:16>(v7779)
  t480 = extract<15:8>(v7779)
  t481 = extract<63:56>(v7647)
  t482 = extract<55:48>(v7647)
  t483 = extract<47:40>(v7647)
  t484 = extract<39:32>(v7647)
  t485 = extract<31:24>(v7647)
  t486 = extract<23:16>(v7647)
  t487 = extract<15:8>(v7647)
  t488 = extract<63:56>(v7883)
  t489 = extract<55:48>(v7883)
  t490 = extract<47:40>(v7883)
  t491 = extract<39:32>(v7883)
  t492 = extract<31:24>(v7883)
  t493 = extract<23:16>(v7883)
  t494 = extract<15:8>(v7883)
  t495 = extract<63:56>(v8290)
  t496 = extract<55:48>(v8290)
  t497 = extract<47:40>(v8290)
  t498 = extract<39:32>(v8290)
  t499 = extract<31:24>(v8290)
  t500 = extract<23:16>(v8290)
  t501 = extract<15:8>(v8290)
  t502 = extract<63:56>(v8608)
  t503 = extract<55:48>(v8608)
  t504 = extract<47:40>(v8608)
  t505 = extract<39:32>(v8608)
  t506 = extract<31:24>(v8608)
  t507 = extract<23:16>(v8608)
  t508 = extract<15:8>(v8608)
  t509 = extract<31:0>(v8608)
  t510 = extract<63:56>(v8733)
  t511 = extract<55:48>(v8733)
  t512 = extract<47:40>(v8733)
  t513 = extract<39:32>(v8733)
  t514 = extract<31:24>(v8733)
  t515 = extract<23:16>(v8733)
  t516 = extract<15:8>(v8733)
  t517 = (v8893 - v8900)
  t518 = (extract<31:0>(v8912) & extract<31:0>(v8840))
  t519 = extract<63:56>(v8746)
  t520 = extract<55:48>(v8746)
  t521 = extract<47:40>(v8746)
  t522 = extract<39:32>(v8746)
  t523 = extract<63:56>(v9075)
  t524 = extract<55:48>(v9075)
  t525 = extract<47:40>(v9075)
  t526 = extract<39:32>(v9075)
  t527 = extract<31:24>(v9075)
  t528 = extract<23:16>(v9075)
  t529 = extract<15:8>(v9075)
  t530 = extract<63:56>(v9101)
  t531 = extract<55:48>(v9101)
  t532 = extract<47:40>(v9101)
  t533 = extract<39:32>(v9101)
  t534 = extract<31:24>(v9101)
  t535 = extract<23:16>(v9101)
  t536 = extract<15:8>(v9101)
  t537 = extract<63:56>(v9129)
  t538 = extract<55:48>(v9129)
  t539 = extract<47:40>(v9129)
  t540 = extract<39:32>(v9129)
  t541 = extract<31:24>(v9129)
  t542 = extract<23:16>(v9129)
  t543 = extract<15:8>(v9129)
  t544 = extract<63:56>(v9142)
  t545 = extract<55:48>(v9142)
  t546 = extract<47:40>(v9142)
  t547 = extract<39:32>(v9142)
  t548 = extract<31:24>(v9142)
  t549 = extract<23:16>(v9142)
  t550 = extract<15:8>(v9142)
  t551 = extract<63:56>(v9155)
  t552 = extract<55:48>(v9155)
  t553 = extract<47:40>(v9155)
  t554 = extract<39:32>(v9155)
  t555 = extract<31:24>(v9155)
  t556 = extract<23:16>(v9155)
  t557 = extract<15:8>(v9155)
  t558 = extract<63:56>(v9168)
  t559 = extract<55:48>(v9168)
  t560 = extract<47:40>(v9168)
  t561 = extract<39:32>(v9168)
  t562 = extract<31:24>(v9168)
  t563 = extract<23:16>(v9168)
  t564 = extract<15:8>(v9168)
  t565 = extract<63:56>(v8926)
  t566 = extract<55:48>(v8926)
  t567 = extract<47:40>(v8926)
  t568 = extract<39:32>(v8926)
  t569 = extract<31:24>(v8914)
  t570 = extract<23:16>(v8914)
  t571 = extract<15:8>(v8914)
  t572 = extract<63:56>(v11324)
  t573 = extract<55:48>(v11324)
  t574 = extract<47:40>(v11324)
  t575 = extract<39:32>(v11324)
  t576 = extract<31:24>(v11324)
  t577 = extract<23:16>(v11324)
  t578 = extract<15:8>(v11324)
  t579 = extract<63:56>(v12039)
  t580 = extract<55:48>(v12039)
  t581 = extract<47:40>(v12039)
  t582 = extract<39:32>(v12039)
  t583 = extract<31:24>(v12039)
  t584 = extract<23:16>(v12039)
  t585 = extract<15:8>(v12039)
  t586 = extract<63:56>(v12077)
  t587 = extract<55:48>(v12077)
  t588 = extract<47:40>(v12077)
  t589 = extract<39:32>(v12077)
  t590 = extract<31:24>(v12077)
  t591 = extract<23:16>(v12077)
  t592 = extract<15:8>(v12077)
  t593 = extract<63:56>(v12969)
  t594 = extract<55:48>(v12969)
  t595 = extract<47:40>(v12969)
  t596 = extract<39:32>(v12969)
  t597 = extract<31:24>(v12969)
  t598 = extract<23:16>(v12969)
  t599 = extract<15:8>(v12969)
  t600 = extract<63:56>(v13441)
  t601 = extract<55:48>(v13441)
  t602 = extract<47:40>(v13441)
  t603 = extract<39:32>(v13441)
  t604 = extract<31:24>(v13441)
  t605 = extract<23:16>(v13441)
  t606 = extract<15:8>(v13441)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f25942: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142941e36: mov rbp, rsp
    rbp = v2770;

    // 0x142941e40: mov r11, r12
    r11 = v2673;

    // 0x142941e43: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142941e5a: mov rcx, rsi
    rcx = v2794;

    // 0x142941e5d: mov rdi, rsi
    rdi = v2794;

    // 0x142941e6e: mov rax, rcx
    rax = v2837;

    // 0x142941e75: or rdx, rax
    rdx = v2802;

    // 0x142941e78: mov rax, rdi
    rax = v2811;

    // 0x142941e7b: mov r9, rdi
    r9 = v2811;

    // 0x142941eb0: mov r8, r9
    r8 = v2863;

    // 0x142941eb3: xor r8, rdi
    r8 = v2914;

    // 0x142941eba: mov rcx, r8
    rcx = v2925;

    // 0x142941ec1: mov rax, r8
    rax = v2925;

    // 0x142941ecb: or rdx, rsi
    rdx = v2907;

    // 0x142941edf: mov rdi, r9
    rdi = v2863;

    // 0x142941ee2: xor rdi, rsi
    rdi = v2972;

    // 0x142941ee9: mov rcx, rdi
    rcx = v2983;

    // 0x142941ef0: mov r8, rdi
    r8 = v2983;

    // 0x142941f1b: mov r8, r9
    r8 = v2863;

    // 0x142941f1e: mov r10, r9
    r10 = v2863;

    // 0x142941f28: xor r8, rsi
    r8 = v3039;

    // 0x142941f2f: mov rcx, r8
    rcx = v3063;

    // 0x142941f36: mov r9, r8
    r9 = v3063;

    // 0x142941f5d: or rcx, rdi
    rcx = v3032;

    // 0x142941f6e: mov r8, r10
    r8 = v3043;

    // 0x142941f71: xor r8, rdi
    r8 = v3146;

    // 0x142941f78: mov rcx, r8
    rcx = v3157;

    // 0x142941f7f: mov r9, r8
    r9 = v3157;

    // 0x142941f89: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x142941fba: mov r8, rcx
    r8 = v3227;

    // 0x142941fc0: imul r8, rdi
    r8 = v3231;

    // 0x142941fc4: mov r13, rdi
    r13 = v3220;

    // 0x142941fe1: mov r9, rdi
    r9 = v3264;

    // 0x142941fee: mov rbx, r11
    rbx = v2792;

    // 0x142941ff8: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x142942006: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x14294200e: mov rdx, qword ptr [r11 + 0x30]
    rdx = v2050;

    // 0x142942024: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x14294202f: mov rdx, qword ptr [r11 + 0x88]
    rdx = v2058;

    // 0x14294203d: mov rdx, qword ptr [r11 + 0xa8]
    rdx = v2315;

    // 0x142942044: mov r15, qword ptr [r11 + 0xc0]
    r15 = v2390;

    // 0x14294204b: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x142942059: mov r8, qword ptr [r11 + 0xf8]
    r8 = v2053;

    // 0x142942067: mov rax, qword ptr [r11 + 0x100]
    rax = v2055;

    // 0x142942072: mov r11, qword ptr [r11 + 0x150]
    r11 = v2403;

    // 0x142942080: mov rax, qword ptr [rbx + 0x158]
    rax = v2059;

    // 0x14294208b: mov r11, qword ptr [rbx + 0x170]
    r11 = v2049;

    // 0x1429420b1: mov r9, rcx
    r9 = v3227;

    // 0x1429420c8: imul rbx, r13
    rbx = v3505;

    // 0x1429420cc: mov r14, rdi
    r14 = v3264;

    // 0x1429420e2: add r10, r11
    r10 = v3545;

    // 0x14294211a: imul r9, r13
    r9 = v3599;

    // 0x142942132: add r10, r11
    r10 = v3646;

    // 0x142942163: imul rcx, r13
    rcx = v3697;

    // 0x1429421b0: sub r9, rbx
    r9 = v3788;

    // 0x1429421b3: add rax, rbx
    rax = v3796;

    // 0x1429421ba: add rax, r9
    rax = v3812;

    // 0x142942202: add rax, rdi
    rax = v3889;

    // 0x142942216: mov rdi, r14
    rdi = v3668;

    // 0x142942219: xor rdi, rdx
    rdi = v3920;

    // 0x142942220: mov rcx, rdi
    rcx = v3931;

    // 0x142942227: mov r9, rdi
    r9 = v3931;

    // 0x142942234: mov rbx, r9
    rbx = v3960;

    // 0x142942241: mov r10, r14
    r10 = v3668;

    // 0x142942244: xor r10, r9
    r10 = v3969;

    // 0x14294224b: mov rcx, r10
    rcx = v3980;

    // 0x142942252: mov rdi, r10
    rdi = v3980;

    // 0x142942271: mov r9, r14
    r9 = v3668;

    // 0x142942274: xor r9, rdx
    r9 = v4024;

    // 0x14294227b: mov rcx, r9
    rcx = v4035;

    // 0x142942282: mov r10, r9
    r10 = v4035;

    // 0x1429422ad: mov r10, r14
    r10 = v3668;

    // 0x1429422b7: xor r10, rdx
    r10 = v4091;

    // 0x1429422be: mov rcx, r10
    rcx = v4113;

    // 0x1429422c5: mov r11, r10
    r11 = v4113;

    // 0x14294230f: mov r10, r14
    r10 = v3668;

    // 0x142942312: xor r10, r9
    r10 = v4213;

    // 0x142942319: mov rcx, r10
    rcx = v4224;

    // 0x142942320: mov r11, r10
    r11 = v4224;

    // 0x142942359: mov r11, qword ptr [rbp - 0x88]
    r11 = v2863;

    // 0x142942360: mov r9, r11
    r9 = v4305;

    // 0x142942363: xor r9, rdi
    r9 = v4303;

    // 0x14294236a: mov rcx, r9
    rcx = v4316;

    // 0x142942371: mov r10, r9
    r10 = v4316;

    // 0x142942391: mov rcx, r10
    rcx = v4356;

    // 0x142942394: sub rcx, rdx
    rcx = v4378;

    // 0x1429423a4: imul rax, r13
    rax = v4390;

    // 0x1429423b2: mov r10, r11
    r10 = v4305;

    // 0x1429423b5: xor r10, rdi
    r10 = v4402;

    // 0x1429423bc: mov rcx, r10
    rcx = v4413;

    // 0x1429423c3: mov r9, r10
    r9 = v4413;

    // 0x1429423cd: add rax, rdx
    rax = v4398;

    // 0x1429423e1: mov r10, r11
    r10 = v4305;

    // 0x1429423e4: xor r10, rdx
    r10 = v4461;

    // 0x1429423eb: mov rcx, r10
    rcx = v4472;

    // 0x1429423f2: mov rdi, r10
    rdi = v4472;

    // 0x14294241d: mov r9, r11
    r9 = v4305;

    // 0x142942420: mov r15, r11
    r15 = v4305;

    // 0x142942423: xor r9, rdx
    r9 = v4528;

    // 0x14294242a: mov rcx, r9
    rcx = v4541;

    // 0x142942431: mov r11, r9
    r11 = v4541;

    // 0x142942452: mov r14, r12
    r14 = v3186;

    // 0x142942480: mov r10, r15
    r10 = v4532;

    // 0x142942483: xor r10, r9
    r10 = v4642;

    // 0x14294248a: mov rcx, r10
    rcx = v4653;

    // 0x142942491: mov r11, r10
    r11 = v4653;

    // 0x1429424bc: mov rbx, r9
    rbx = v4724;

    // 0x1429424c9: mov r11, r15
    r11 = v4532;

    // 0x1429424cc: xor r11, r10
    r11 = v4728;

    // 0x1429424d3: mov rcx, r11
    rcx = v4739;

    // 0x1429424da: mov r9, r11
    r9 = v4739;

    // 0x1429424e1: shr r9, cl
    r9 = v4754;

    // 0x1429424ea: mov r15, rbx
    r15 = v4770;

    // 0x1429424fe: sub r9, rdx
    r9 = v4808;

    // 0x14294250b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3437;

    // 0x14294250f: mov r11, rbx
    r11 = v4826;

    // 0x142942512: xor r11, rsi
    r11 = t1;

    // 0x142942515: imul r11, rsi
    r11 = t2;

    // 0x142942519: mov rcx, r11
    rcx = v4837;

    // 0x14294251c: shr rcx, 0x3c
    rcx = t3;

    // 0x142942520: mov r10, r11
    r10 = v4837;

    // 0x142942523: shr r10, 0x20
    r10 = t4;

    // 0x142942527: shr r10, cl
    r10 = t5;

    // 0x142942537: xor r10, r11
    r10 = t6;

    // 0x14294253a: imul r10, rsi
    r10 = t7;

    // 0x142942548: mov r9, rbx
    r9 = v4826;

    // 0x14294254b: xor r9, rsi
    r9 = t8;

    // 0x14294254e: imul r9, rsi
    r9 = t9;

    // 0x142942552: mov rcx, r9
    rcx = v4898;

    // 0x142942555: shr rcx, 0x3c
    rcx = t10;

    // 0x142942559: mov r11, r9
    r11 = v4898;

    // 0x14294255c: shr r11, 0x20
    r11 = t11;

    // 0x142942560: shr r11, cl
    r11 = t12;

    // 0x142942563: xor r11, r9
    r11 = t13;

    // 0x142942566: imul r11, rsi
    r11 = t14;

    // 0x14294256a: xor r11, r10
    r11 = t15;

    // 0x142942577: xor r9, r11
    r9 = t16;

    // 0x142942584: mov r11, rbx
    r11 = v4826;

    // 0x142942587: mov r12, rbx
    r12 = v4826;

    // 0x14294258a: xor r11, rsi
    r11 = t17;

    // 0x14294258d: imul r11, rsi
    r11 = t18;

    // 0x142942591: mov rcx, r11
    rcx = v4967;

    // 0x142942594: shr rcx, 0x3c
    rcx = t19;

    // 0x142942598: mov rbx, r11
    rbx = v4967;

    // 0x14294259b: shr rbx, 0x20
    rbx = t20;

    // 0x14294259f: shr rbx, cl
    rbx = t21;

    // 0x1429425a2: xor rbx, r11
    rbx = t22;

    // 0x1429425a5: imul rbx, rsi
    rbx = t23;

    // 0x1429425a9: xor rbx, r10
    rbx = t24;

    // 0x1429425b6: xor rcx, rbx
    rcx = t25;

    // 0x1429425c0: mov rsi, r14
    rsi = v4597;

    // 0x1429425d6: lea r13, [r11 + rax]
    r13 = v4442;

    // 0x1429425f3: or rcx, r9
    rcx = t26;

    // 0x1429425f6: sete bl
    rbx = t27;

    // 0x142942603: mov r11, r12
    r11 = v4958;

    // 0x142942606: xor r11, r9
    r11 = t28;

    // 0x142942609: imul r11, r9
    r11 = t29;

    // 0x14294260d: mov rcx, r11
    rcx = v5122;

    // 0x142942610: shr rcx, 0x3c
    rcx = t30;

    // 0x142942614: mov r14, r11
    r14 = v5122;

    // 0x142942617: shr r14, 0x20
    r14 = t31;

    // 0x14294261b: shr r14, cl
    r14 = t32;

    // 0x14294261e: xor r14, r11
    r14 = t33;

    // 0x142942621: imul r14, r9
    r14 = t34;

    // 0x142942628: xor r14, r10
    r14 = t35;

    // 0x14294263e: sete r9b
    r9 = t36;

    // 0x142942648: mov r8, r9
    r8 = v5192;

    // 0x142942659: mov r11, r12
    r11 = v4958;

    // 0x14294265c: xor r11, r9
    r11 = t37;

    // 0x14294265f: imul r11, r9
    r11 = t38;

    // 0x142942663: mov rcx, r11
    rcx = v5223;

    // 0x142942666: shr rcx, 0x3c
    rcx = t39;

    // 0x14294266a: mov rbx, r11
    rbx = v5223;

    // 0x14294266d: shr rbx, 0x20
    rbx = t40;

    // 0x142942671: shr rbx, cl
    rbx = t41;

    // 0x142942674: xor rbx, r11
    rbx = t42;

    // 0x142942677: imul rbx, r9
    rbx = t43;

    // 0x14294267b: xor rbx, r10
    rbx = t44;

    // 0x142942685: mov rcx, rbx
    rcx = v5263;

    // 0x142942688: sub rcx, rax
    rcx = t45;

    // 0x14294268b: sub rcx, rdx
    rcx = v5283;

    // 0x14294268e: sub rcx, rdi
    rcx = v5291;

    // 0x142942691: sub rcx, r15
    rcx = v5299;

    // 0x14294269e: add rdx, rcx
    rdx = t46;

    // 0x1429426bb: mov rsi, qword ptr [rbp - 8]
    rsi = v3411;

    // 0x1429426bf: mov rcx, rsi
    rcx = v5344;

    // 0x1429426c2: shr rcx, 0x32
    rcx = t47;

    // 0x1429426c6: mov edi, dword ptr [rbp - 0x98]
    rdi = t48;

    // 0x1429426d3: imul r9, rdi
    r9 = t49;

    // 0x1429426d7: mov rdi, r9
    rdi = v5369;

    // 0x1429426da: shr rdi, 0x32
    rdi = t50;

    // 0x1429426de: add edi, ecx
    rdi = t51;

    // 0x1429426e0: mov rcx, r9
    rcx = v5369;

    // 0x1429426e3: mov ebx, r9d
    rbx = t52;

    // 0x1429426e6: lea r10d, [rsi + r9]
    r10 = t53;

    // 0x1429426ee: mov r9, rsi
    r9 = v5344;

    // 0x1429426f1: shr r9, 0x19
    r9 = t54;

    // 0x1429426f5: shr rcx, 0x19
    rcx = t55;

    // 0x1429426ff: mov r14d, ecx
    r14 = t56;

    // 0x142942702: and r14d, r11d
    r14 = t57;

    // 0x142942705: and ebx, r11d
    rbx = t58;

    // 0x142942708: and r10d, r11d
    r10 = t59;

    // 0x142942711: seta r12b
    r12 = t60;

    // 0x142942715: add r9d, r12d
    r9 = t61;

    // 0x142942718: add ecx, r9d
    rcx = t62;

    // 0x14294271b: and r11d, ecx
    r11 = t63;

    // 0x142942723: seta bl
    rbx = t64;

    // 0x142942730: sete r11b
    r11 = t65;

    // 0x142942734: and r11d, r12d
    r11 = t66;

    // 0x142942737: or r11d, ebx
    r11 = t67;

    // 0x14294273a: add r11d, edi
    r11 = t68;

    // 0x14294273d: mov ebx, r11d
    rbx = t68;

    // 0x142942740: shr ebx, 0xd
    rbx = t69;

    // 0x142942743: and ebx, 1
    rbx = t70;

    // 0x142942746: shr rsi, 0x3f
    rsi = t71;

    // 0x14294274a: mov edi, esi
    rdi = t72;

    // 0x14294274c: xor dil, bl
    rdi = t73;

    // 0x14294274f: and dil, sil
    rdi = t74;

    // 0x142942752: xor dil, bl
    rdi = t75;

    // 0x142942755: shl rcx, 0x19
    rcx = t76;

    // 0x142942759: or r10, rcx
    r10 = t77;

    // 0x142942766: and r9, r10
    r9 = t78;

    // 0x142942769: shl r11, 0x32
    r11 = t79;

    // 0x14294276d: or r9, r11
    r9 = t80;

    // 0x14294277a: mov r10, r9
    r10 = v5628;

    // 0x14294277d: xor r10, r11
    r10 = t81;

    // 0x142942780: imul r10, r11
    r10 = t82;

    // 0x142942784: mov rcx, r10
    rcx = v5646;

    // 0x142942787: shr rcx, 0x3c
    rcx = t83;

    // 0x14294278b: mov rbx, r10
    rbx = v5646;

    // 0x14294278e: shr rbx, 0x20
    rbx = t84;

    // 0x142942792: shr rbx, cl
    rbx = t85;

    // 0x142942795: xor rbx, r10
    rbx = t86;

    // 0x1429427a2: mov r12, r9
    r12 = v5628;

    // 0x1429427a5: xor r12, r14
    r12 = t87;

    // 0x1429427a8: imul r12, r14
    r12 = t88;

    // 0x1429427ac: mov rcx, r12
    rcx = v5693;

    // 0x1429427af: shr rcx, 0x3c
    rcx = t89;

    // 0x1429427b3: mov r10, r12
    r10 = v5693;

    // 0x1429427b6: shr r10, 0x20
    r10 = t90;

    // 0x1429427ba: shr r10, cl
    r10 = t91;

    // 0x1429427bd: imul rbx, r11
    rbx = t92;

    // 0x1429427c1: xor r10, r12
    r10 = t93;

    // 0x1429427c4: imul r10, r14
    r10 = t94;

    // 0x1429427c8: xor rbx, r10
    rbx = t95;

    // 0x1429427d5: mov r14, r9
    r14 = v5628;

    // 0x1429427d8: xor r14, r11
    r14 = t96;

    // 0x1429427db: imul r14, r11
    r14 = t97;

    // 0x1429427df: mov rcx, r14
    rcx = v5755;

    // 0x1429427e2: shr rcx, 0x3c
    rcx = t98;

    // 0x1429427e6: mov r12, r14
    r12 = v5755;

    // 0x1429427e9: shr r12, 0x20
    r12 = t99;

    // 0x1429427ed: shr r12, cl
    r12 = t100;

    // 0x1429427fa: xor rcx, rbx
    rcx = t101;

    // 0x1429427fd: xor r12, r14
    r12 = t102;

    // 0x142942800: imul r12, r11
    r12 = t103;

    // 0x142942804: xor r12, r10
    r12 = t104;

    // 0x142942811: xor r11, r12
    r11 = t105;

    // 0x142942814: or r11, rcx
    r11 = t106;

    // 0x142942821: xor r9, rbx
    r9 = t107;

    // 0x142942824: imul r9, rbx
    r9 = t108;

    // 0x142942828: mov rcx, r9
    rcx = v5836;

    // 0x14294282b: shr rcx, 0x3c
    rcx = t109;

    // 0x14294282f: mov r14, r9
    r14 = v5836;

    // 0x142942832: shr r14, 0x20
    r14 = t110;

    // 0x142942836: shr r14, cl
    r14 = t111;

    // 0x142942839: xor r14, r9
    r14 = t112;

    // 0x14294283c: imul r14, rbx
    r14 = t113;

    // 0x142942840: xor r14, r10
    r14 = t114;

    // 0x14294284d: xor rcx, r14
    rcx = t115;

    // 0x142942850: or rcx, r11
    rcx = t116;

    // 0x142942853: not dil
    rdi = t117;

    // 0x142942856: setne cl
    rcx = t118;

    // 0x142942859: and cl, dil
    rcx = t119;

    // 0x14294285c: mov ebx, esi
    rbx = t120;

    // 0x14294285e: xor bl, cl
    rbx = t121;

    // 0x142942860: and bl, sil
    rbx = t122;

    // 0x142942863: xor bl, cl
    rbx = t123;

    // 0x142942865: movzx ecx, bl
    rcx = t124;

    // 0x14294286b: mov rsi, rcx
    rsi = v5938;

    // 0x142942872: add r13, r15
    r13 = v5073;

    // 0x142942875: add r13, rdx
    r13 = v5958;

    // 0x14294288c: add rax, qword ptr [rbp - 0x28]
    rax = v5984;

    // 0x142942890: add rax, r15
    rax = v5992;

    // 0x142942893: add rax, rdx
    rax = v6000;

    // 0x1429428a3: mov rdx, rcx
    rdx = v6018;

    // 0x1429428a6: mov rax, qword ptr [rbp - 0x68]
    rax = v4597;

    // 0x1429428b2: mov r11, qword ptr [rbp - 0x90]
    r11 = v3567;

    // 0x1429428c0: add rdx, rdi
    rdx = v6026;

    // 0x1429428c7: mov rax, qword ptr [rbp - 0x10]
    rax = v3316;

    // 0x1429428cb: sub rax, r11
    rax = v6079;

    // 0x1429428d2: mov r15, qword ptr [rbp - 0x40]
    r15 = v4285;

    // 0x1429428d6: or r15, qword ptr [rbp - 0x38]
    r15 = v3243;

    // 0x1429428e1: imul r15, rax
    r15 = v6081;

    // 0x1429428e5: mov rax, qword ptr [rbp - 0x78]
    rax = v4770;

    // 0x1429428e9: or rax, qword ptr [rbp - 0x30]
    rax = v4601;

    // 0x1429428f1: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3342;

    // 0x142942924: mov r8, r10
    r8 = v6144;

    // 0x142942938: mov r14, r10
    r14 = v6144;

    // 0x14294296d: mov rsi, r10
    rsi = v6144;

    // 0x142942974: mov r9, r10
    r9 = v6144;

    // 0x1429429cf: sub rax, r11
    rax = v6495;

    // 0x1429429d2: lea rcx, [r15 + r11]
    rcx = v6120;

    // 0x1429429d6: sub rax, r15
    rax = t125;

    // 0x1429429d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6081;

    // 0x1429429e0: mov r11, qword ptr [rbp - 0x50]
    r11 = v6126;

    // 0x1429429e8: add rcx, rax
    rcx = v6510;

    // 0x1429429eb: sub rdx, rax
    rdx = v6522;

    // 0x1429429ee: mov r13, qword ptr [rbp - 0x60]
    r13 = v5192;

    // 0x1429429f2: or r13, qword ptr [rbp - 0x70]
    r13 = v5085;

    // 0x1429429f6: mov rdi, qword ptr [rbp - 8]
    rdi = v5938;

    // 0x1429429fa: or rdi, r13
    rdi = v6554;

    // 0x142942a09: add rdx, rcx
    rdx = v6536;

    // 0x142942a9e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3824;

    // 0x142942aa5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3901;

    // 0x142942acf: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3329;

    // 0x142942ad6: sub r15, rcx
    r15 = t126;

    // 0x142942ad9: mov r14, r11
    r14 = v6530;

    // 0x142942adc: or r14, qword ptr [rbp - 0x38]
    r14 = v3243;

    // 0x142942ae0: mov rax, r14
    rax = v6908;

    // 0x142942ae3: or rax, r13
    rax = v6915;

    // 0x142942ae6: mov rdx, qword ptr [rbp - 8]
    rdx = v5938;

    // 0x142942aea: or rax, rdx
    rax = v6917;

    // 0x142942aed: or rax, qword ptr [rbp - 0x40]
    rax = v6926;

    // 0x142942af5: imul r15, rax
    r15 = v6898;

    // 0x142942af9: add r15, rcx
    r15 = t127;

    // 0x142942b06: mov rax, qword ptr [rbp - 0xe8]
    rax = v3355;

    // 0x142942b0d: imul rcx, rax
    rcx = t128;

    // 0x142942b15: add rcx, rax
    rcx = v6965;

    // 0x142942b22: mov rax, qword ptr [rbp - 0xf0]
    rax = v3368;

    // 0x142942b29: imul rdx, rax
    rdx = t129;

    // 0x142942b32: add rdx, rax
    rdx = v6985;

    // 0x142942b35: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3567;

    // 0x142942b42: mov rbx, rsi
    rbx = v7003;

    // 0x142942b8d: or rsi, r11
    rsi = v7119;

    // 0x142942bb9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x142942bc0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6060;

    // 0x142942bc8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6596;

    // 0x142942bdb: seta cl
    rcx = t130;

    // 0x142942be6: or cl, al
    rcx = t130;

    // 0x142942bfe: or rsi, rax
    rsi = v7302;

    // 0x142942c01: mov r13, qword ptr [rbp - 0x40]
    r13 = v4285;

    // 0x142942c05: or r14, r13
    r14 = v6908;

    // 0x142942c12: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3385;

    // 0x142942c19: imul rax, rcx
    rax = t131;

    // 0x142942c1d: sub rcx, rsi
    rcx = v7327;

    // 0x142942c20: imul r14, rcx
    r14 = v7333;

    // 0x142942c24: sub rax, rsi
    rax = v7329;

    // 0x142942c27: add rsi, r14
    rsi = v7341;

    // 0x142942c2a: sub rax, r14
    rax = t132;

    // 0x142942c2d: sub rcx, r14
    rcx = t133;

    // 0x142942c35: add rsi, rax
    rsi = v7353;

    // 0x142942c38: sub rcx, rax
    rcx = v7369;

    // 0x142942c3b: mov r14, qword ptr [rbp - 8]
    r14 = v5938;

    // 0x142942c43: add rcx, rsi
    rcx = v7381;

    // 0x142942c58: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5356;

    // 0x142942c5f: imul rax, rdx
    rax = t134;

    // 0x142942c6d: imul rcx, rdx
    rcx = t135;

    // 0x142942c71: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2863;

    // 0x142942c78: sub rax, rdi
    rax = v7426;

    // 0x142942c7b: mov r10, qword ptr [rbp - 0x70]
    r10 = v5085;

    // 0x142942c91: sub rdx, rax
    rdx = v7454;

    // 0x142942c94: sub rcx, rdi
    rcx = v7432;

    // 0x142942c97: sub rcx, rax
    rcx = v7466;

    // 0x142942c9a: add rax, rdi
    rax = v7436;

    // 0x142942c9d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5192;

    // 0x142942ca5: add rax, rdx
    rax = v7492;

    // 0x142942ca8: sub rcx, rdx
    rcx = v7474;

    // 0x142942caf: add rcx, rax
    rcx = v7496;

    // 0x142942cc4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3398;

    // 0x142942ccb: imul rax, rcx
    rax = t136;

    // 0x142942cd3: add rax, rcx
    rax = v7537;

    // 0x142942cde: mov r8, qword ptr [rbp - 0x98]
    r8 = v3424;

    // 0x142942ce5: mov rax, r8
    rax = v7566;

    // 0x142942ce8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3463;

    // 0x142942cef: sub rax, rcx
    rax = v7568;

    // 0x142942cf2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6102;

    // 0x142942cf9: imul rax, r9
    rax = v7572;

    // 0x142942cfd: add rax, rcx
    rax = v7582;

    // 0x142942d00: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4597;

    // 0x142942d0a: lea edx, [r8 + rcx]
    rdx = t137;

    // 0x142942d0e: add edx, 0x1c7235c6
    rdx = t138;

    // 0x142942d1e: imul rcx, rdx
    rcx = t139;

    // 0x142942d2c: imul rdx, rsi
    rdx = t140;

    // 0x142942d30: imul r8, rsi
    r8 = t141;

    // 0x142942d34: mov r11, qword ptr [rbp - 0x80]
    r11 = v3437;

    // 0x142942d38: mov rsi, r11
    rsi = v7631;

    // 0x142942d3b: sub rsi, rdi
    rsi = v7633;

    // 0x142942d3e: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7635;

    // 0x142942d43: add rsi, rdi
    rsi = v7643;

    // 0x142942d46: sub rdi, rax
    rdi = t142;

    // 0x142942d49: mov r15, qword ptr [rbp - 0x50]
    r15 = v6126;

    // 0x142942d51: sub rdx, rax
    rdx = t143;

    // 0x142942d54: sub rdx, rdi
    rdx = v7669;

    // 0x142942d57: sub r8, rax
    r8 = t144;

    // 0x142942d5a: sub r8, rdi
    r8 = v7685;

    // 0x142942d5d: sub rcx, rax
    rcx = t145;

    // 0x142942d60: sub rcx, rdi
    rcx = v7701;

    // 0x142942d63: add rdi, rax
    rdi = v7586;

    // 0x142942d6a: sub r8, rdx
    r8 = v7693;

    // 0x142942d6d: sub rcx, rdx
    rcx = v7709;

    // 0x142942d70: add rdi, rdx
    rdi = v7717;

    // 0x142942d73: mov rax, r8
    rax = v7729;

    // 0x142942d7a: sub rcx, rax
    rcx = v7737;

    // 0x142942d7d: add rdi, rax
    rdi = v7745;

    // 0x142942d84: add rdi, rcx
    rdi = v7767;

    // 0x142942d97: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3450;

    // 0x142942d9e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3668;

    // 0x142942da5: sub rcx, rax
    rcx = v7809;

    // 0x142942da8: imul r9, rcx
    r9 = v7813;

    // 0x142942dac: mov rdx, r11
    rdx = v7631;

    // 0x142942daf: sub rdx, rax
    rdx = v7825;

    // 0x142942db2: sub rdx, r9
    rdx = t146;

    // 0x142942db9: add rax, r9
    rax = v7821;

    // 0x142942dbc: sub rcx, r9
    rcx = t147;

    // 0x142942dbf: add rax, rdx
    rax = v7847;

    // 0x142942dc2: sub rcx, rdx
    rcx = v7855;

    // 0x142942dca: add rcx, rax
    rcx = v7863;

    // 0x142942ddf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3243;

    // 0x142942de3: imul rcx, rdi
    rcx = v7902;

    // 0x142942de7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3299;

    // 0x142942e0c: add rdx, qword ptr [rbp - 0xc0]
    rdx = t148;

    // 0x142942e13: sub rcx, rax
    rcx = v7912;

    // 0x142942e16: add rdx, rcx
    rdx = t149;

    // 0x142942e1d: sub rcx, rdx
    rcx = v7944;

    // 0x142942e37: imul rcx, rdi
    rcx = v7982;

    // 0x142942e3b: add rax, rcx
    rax = v7984;

    // 0x142942e3e: add rax, rdx
    rax = v7988;

    // 0x142942e52: add rcx, rsi
    rcx = v8006;

    // 0x142942e5d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4169;

    // 0x142942e64: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4356;

    // 0x142942e7e: mov rdx, rcx
    rdx = v8059;

    // 0x142942e8e: imul rax, rdi
    rax = v8051;

    // 0x142942ec3: add rcx, rdx
    rcx = v8114;

    // 0x142942ec6: imul rcx, rdi
    rcx = v8116;

    // 0x142942edf: sub rdx, rsi
    rdx = v8128;

    // 0x142942ef4: sub rdx, rdi
    rdx = v8150;

    // 0x142942f09: sub rdx, r8
    rdx = v8172;

    // 0x142942f1d: add rax, qword ptr [rbp - 0x130]
    rax = v3383;

    // 0x142942f27: add rax, rsi
    rax = v8224;

    // 0x142942f2a: add rax, rdi
    rax = v8232;

    // 0x142942f2d: add rax, r8
    rax = v8240;

    // 0x142942f30: add rax, r9
    rax = v8248;

    // 0x142942f4b: pop rbp
    rbp = v2057;

    // 0x142316cf0: mov rbp, rsp
    rbp = v8295;

    // 0x142316cfa: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142316d02: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v8083;

    // 0x142316d17: mov rdx, rax
    rdx = v8323;

    // 0x142316d42: mov rdi, rcx
    rdi = v8379;

    // 0x142316d4c: mov r10, rax
    r10 = v8383;

    // 0x142316d4f: mov rcx, rax
    rcx = v8383;

    // 0x142316d7e: mov rax, rcx
    rax = v8387;

    // 0x142316de8: mov rcx, r12
    rcx = v7213;

    // 0x142316dff: mov rax, qword ptr [rcx + 0x50]
    rax = v6975;

    // 0x142316e0a: mov r8d, eax
    r8 = t150;

    // 0x142316e17: mov rsi, r8
    rsi = v8622;

    // 0x142316e1a: xor rsi, r13
    rsi = t151;

    // 0x142316e1d: imul rsi, r13
    rsi = t152;

    // 0x142316e21: mov rcx, rsi
    rcx = v8635;

    // 0x142316e24: shr rcx, 0x3c
    rcx = t153;

    // 0x142316e28: mov rbx, rsi
    rbx = v8635;

    // 0x142316e2b: shr rbx, 0x20
    rbx = t154;

    // 0x142316e2f: shr rbx, cl
    rbx = t155;

    // 0x142316e3c: mov rax, r8
    rax = v8622;

    // 0x142316e3f: xor rax, rdi
    rax = t156;

    // 0x142316e42: imul rax, rdi
    rax = t157;

    // 0x142316e46: mov rcx, rax
    rcx = v8675;

    // 0x142316e49: shr rcx, 0x3c
    rcx = t158;

    // 0x142316e4d: mov rdx, rax
    rdx = v8675;

    // 0x142316e50: shr rdx, 0x20
    rdx = t159;

    // 0x142316e54: shr rdx, cl
    rdx = t160;

    // 0x142316e57: xor rbx, rsi
    rbx = t161;

    // 0x142316e5a: imul rbx, r13
    rbx = t162;

    // 0x142316e5e: xor rdx, rax
    rdx = t163;

    // 0x142316e61: imul rdx, rdi
    rdx = t164;

    // 0x142316e65: xor rbx, rdx
    rbx = t165;

    // 0x142316e68: mov r13, rdx
    r13 = v8722;

    // 0x142316e75: xor rax, rbx
    rax = t166;

    // 0x142316e82: mov rdi, r8
    rdi = v8622;

    // 0x142316e85: mov rsi, r8
    rsi = v8622;

    // 0x142316e88: xor rsi, rdx
    rsi = t167;

    // 0x142316e8b: imul rsi, rdx
    rsi = t168;

    // 0x142316e8f: mov rcx, rsi
    rcx = v8757;

    // 0x142316e92: shr rcx, 0x3c
    rcx = t169;

    // 0x142316e96: mov rbx, rsi
    rbx = v8757;

    // 0x142316e99: shr rbx, 0x20
    rbx = t170;

    // 0x142316e9d: shr rbx, cl
    rbx = t171;

    // 0x142316ea0: xor rbx, rsi
    rbx = t172;

    // 0x142316ea3: imul rbx, rdx
    rbx = t173;

    // 0x142316ea7: xor rbx, r13
    rbx = t174;

    // 0x142316eaa: mov r8, r13
    r8 = v8733;

    // 0x142316ebb: xor rcx, rbx
    rcx = t175;

    // 0x142316ec1: or rcx, rax
    rcx = t176;

    // 0x142316ec4: sete r13b
    r13 = t177;

    // 0x142316ed2: mov rdx, rdi
    rdx = v8746;

    // 0x142316ed5: xor rdx, rax
    rdx = t178;

    // 0x142316ed8: imul rdx, rax
    rdx = t179;

    // 0x142316edc: mov rcx, rdx
    rcx = v8853;

    // 0x142316edf: shr rcx, 0x3c
    rcx = t180;

    // 0x142316ee3: mov rsi, rdx
    rsi = v8853;

    // 0x142316ee6: shr rsi, 0x20
    rsi = t181;

    // 0x142316eea: shr rsi, cl
    rsi = t182;

    // 0x142316eed: xor rsi, rdx
    rsi = t183;

    // 0x142316ef0: imul rsi, rax
    rsi = t184;

    // 0x142316ef4: xor rsi, r8
    rsi = t185;

    // 0x142316f09: sete al
    rax = t186;

    // 0x142316f0c: and eax, r13d
    rax = t187;

    // 0x142316f0f: imul r12, rax
    r12 = t188;

    // 0x142316f13: mov rsi, rax
    rsi = v8915;

    // 0x142316f19: add r14, r12
    r14 = t189;

    // 0x142316f1c: sub r14, r11
    r14 = v8936;

    // 0x142316f29: add rax, r14
    rax = t190;

    // 0x142316f2c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8317;

    // 0x142316f33: add r9, r11
    r9 = v8964;

    // 0x142316f36: mov r12, qword ptr [rbp - 0x20]
    r12 = v8534;

    // 0x142316f3e: add r9, rax
    r9 = v8972;

    // 0x142316f4e: mov rcx, rdi
    rcx = v8746;

    // 0x142316f51: mov r11, rdi
    r11 = v8746;

    // 0x142316f58: sub rcx, rax
    rcx = t191;

    // 0x142316f65: add rdx, rcx
    rdx = t192;

    // 0x142316f79: mov rdi, r12
    rdi = v8980;

    // 0x142316f7c: add rcx, rdx
    rcx = v9046;

    // 0x142316f7f: mov rax, qword ptr [rbp - 0x88]
    rax = v7213;

    // 0x142316f86: mov rdx, qword ptr [rax]
    rdx = v7215;

    // 0x142316f8d: mov rdx, qword ptr [rax + 8]
    rdx = v7228;

    // 0x142316f9d: mov rdx, qword ptr [rax + 0x88]
    rdx = v6995;

    // 0x142316fab: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x142316fb2: mov rdx, qword ptr [rax + 0xf0]
    rdx = v7516;

    // 0x142316fc0: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x142316fce: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x142316fdc: mov rdx, qword ptr [rax + 0x158]
    rdx = v7647;

    // 0x142316fea: mov rdx, qword ptr [rax + 0x170]
    rdx = v7883;

    // 0x142316ff5: mov rax, qword ptr [rax + 0x198]
    rax = v8018;

    // 0x142317000: mov rax, qword ptr [rbp - 0x98]
    rax = v8494;

    // 0x14231704a: mov r13, qword ptr [rbp - 8]
    r13 = v8381;

    // 0x14231706a: add rcx, rax
    rcx = v9224;

    // 0x14231706d: mov rax, qword ptr [rbp - 0x18]
    rax = v8455;

    // 0x14231708e: mov r10, qword ptr [rbp - 0x10]
    r10 = v8558;

    // 0x1423170a2: imul rdx, rsi
    rdx = t193;

    // 0x1423170a6: mov r14, rsi
    r14 = v8926;

    // 0x1423170b0: add rax, rdx
    rax = t194;

    // 0x1423170b7: sub rax, r9
    rax = v9376;

    // 0x1423170c4: add rdx, rax
    rdx = t195;

    // 0x1423170c7: mov r10, rbx
    r10 = v8962;

    // 0x1423170cd: add rcx, r9
    rcx = v9408;

    // 0x1423170d0: mov rsi, rdi
    rsi = v9050;

    // 0x1423170d7: add rcx, rdx
    rcx = v9416;

    // 0x1423170e4: mov rbx, r15
    rbx = v8319;

    // 0x142317125: imul r8, r11
    r8 = t196;

    // 0x142317129: sub r8, rax
    r8 = t197;

    // 0x142317133: sub r8, rdi
    r8 = v9503;

    // 0x142317136: sub r8, r12
    r8 = t198;

    // 0x142317143: add rdx, r8
    rdx = t199;

    // 0x142317149: add rax, rdi
    rax = v9548;

    // 0x14231715d: add rdi, rdx
    rdi = v9566;

    // 0x14231717b: mov rcx, r10
    rcx = v9406;

    // 0x1423171a2: mov rdi, rdx
    rdi = v9640;

    // 0x1423171af: mov r12, qword ptr [rbp - 0x60]
    r12 = v9088;

    // 0x1423171b3: mov rdx, r12
    rdx = v9652;

    // 0x1423171bd: mov rcx, rdx
    rcx = v9663;

    // 0x1423171c4: mov r9, rdx
    r9 = v9663;

    // 0x1423171ce: imul r15, r14
    r15 = t200;

    // 0x1423171d2: add r15, rdi
    r15 = t201;

    // 0x1423171e6: mov rdi, r12
    rdi = v9652;

    // 0x1423171f0: mov rcx, rdi
    rcx = v9726;

    // 0x1423171f7: mov rdx, rdi
    rdx = v9726;

    // 0x142317215: mov r11, r12
    r11 = v9652;

    // 0x14231721f: mov rcx, r11
    rcx = v9784;

    // 0x142317226: mov rdi, r11
    rdi = v9784;

    // 0x142317251: mov r10, r12
    r10 = v9652;

    // 0x14231725b: mov rcx, r10
    rcx = v9852;

    // 0x142317262: mov r11, r10
    r11 = v9852;

    // 0x1423172a7: mov r10, r12
    r10 = v9652;

    // 0x1423172b1: mov rcx, r10
    rcx = v9948;

    // 0x1423172b8: mov r11, r10
    r11 = v9948;

    // 0x1423172f2: mov r11, qword ptr [rbp - 0x68]
    r11 = v9181;

    // 0x1423172f6: mov rdx, r11
    rdx = v10029;

    // 0x142317300: mov rcx, rdx
    rcx = v10040;

    // 0x142317307: mov rdi, rdx
    rdi = v10040;

    // 0x14231731e: mov r10, r11
    r10 = v10029;

    // 0x142317321: mov r14, r11
    r14 = v10029;

    // 0x14231732b: mov rcx, r10
    rcx = v10089;

    // 0x142317332: mov r11, r10
    r11 = v10089;

    // 0x142317354: mov r9, r14
    r9 = v10080;

    // 0x14231735e: mov rcx, r9
    rcx = v10151;

    // 0x142317365: mov r10, r9
    r10 = v10151;

    // 0x142317397: mov rax, qword ptr [rbp - 8]
    rax = v8381;

    // 0x1423173ab: sub r9, r8
    r9 = v10231;

    // 0x1423173cb: mov r10, r14
    r10 = v10080;

    // 0x1423173ce: mov r13, r14
    r13 = v10080;

    // 0x1423173d8: mov rcx, r10
    rcx = v10280;

    // 0x1423173df: mov r14, r10
    r14 = v10280;

    // 0x142317408: mov r14, rdx
    r14 = v10351;

    // 0x142317415: mov r10, r13
    r10 = v10271;

    // 0x14231741f: mov rcx, r10
    rcx = v10366;

    // 0x142317426: mov rsi, r10
    rsi = v10366;

    // 0x142317449: add r9, r8
    r9 = v10216;

    // 0x14231744c: mov rcx, rsi
    rcx = v10426;

    // 0x14231744f: sub rcx, r9
    rcx = v10452;

    // 0x142317463: add rax, r9
    rax = v10444;

    // 0x142317470: mov r9, r12
    r9 = v9652;

    // 0x14231747a: mov rcx, r9
    rcx = v10495;

    // 0x142317481: mov rdi, r9
    rdi = v10495;

    // 0x142317495: mov r11, r12
    r11 = v9652;

    // 0x142317498: mov r13, r12
    r13 = v9652;

    // 0x1423174a2: mov rcx, r11
    rcx = v10537;

    // 0x1423174a9: mov r14, r11
    r14 = v10537;

    // 0x1423174db: mov r10, r12
    r10 = v9652;

    // 0x1423174e5: mov rcx, r10
    rcx = v10615;

    // 0x1423174ec: mov r11, r10
    r11 = v10615;

    // 0x142317517: mov r11, r12
    r11 = v9652;

    // 0x142317521: mov rcx, r11
    rcx = v10682;

    // 0x142317528: mov r14, r11
    r14 = v10682;

    // 0x14231754c: mov r11, qword ptr [rbp - 0x30]
    r11 = v9281;

    // 0x142317560: sub rdx, rax
    rdx = v10756;

    // 0x14231757e: mov r14, qword ptr [r15 + rcx]
    r14 = v3299;

    // 0x142317597: mov r9, r12
    r9 = v9652;

    // 0x1423175a1: mov rcx, r9
    rcx = v10825;

    // 0x1423175a8: mov r10, r9
    r10 = v10825;

    // 0x1423175b5: mov r12, rsi
    r12 = v10854;

    // 0x1423175c6: mov rdi, r10
    rdi = v10874;

    // 0x1423175c9: sub rdi, rax
    rdi = v10892;

    // 0x1423175cc: sub rdi, rdx
    rdi = v10894;

    // 0x1423175d9: mov r10, r14
    r10 = v10799;

    // 0x1423175e3: mov rcx, r10
    rcx = v10921;

    // 0x1423175ea: mov r9, r10
    r9 = v10921;

    // 0x142317612: mov r10, r14
    r10 = v10799;

    // 0x14231761c: mov rcx, r10
    rcx = v10982;

    // 0x142317623: mov rdi, r10
    rdi = v10982;

    // 0x14231764e: mov r11, r14
    r11 = v10799;

    // 0x142317658: mov rcx, r11
    rcx = v11049;

    // 0x14231765f: mov r9, r11
    r9 = v11049;

    // 0x14231767d: mov r11, r14
    r11 = v10799;

    // 0x142317687: mov rcx, r11
    rcx = v11107;

    // 0x14231768e: mov r14, r11
    r14 = v11107;

    // 0x1423176c3: mov r14, r12
    r14 = v10861;

    // 0x1423176c6: mov r12, qword ptr [rbp - 0x20]
    r12 = v8534;

    // 0x1423176cd: mov r15, rbx
    r15 = v9440;

    // 0x1423176d7: add rdi, rax
    rdi = v10476;

    // 0x1423176e4: sub r8, rdi
    r8 = v11208;

    // 0x142317701: or ecx, dword ptr [rbp - 0x28]
    rcx = t187;

    // 0x142317704: mov rbx, rcx
    rbx = v11246;

    // 0x142317711: mov r10, qword ptr [rbp - 0x70]
    r10 = v8746;

    // 0x142317715: xor r10, r9
    r10 = t202;

    // 0x142317718: imul r10, r9
    r10 = t203;

    // 0x14231771c: mov rcx, r10
    rcx = v11266;

    // 0x14231771f: shr rcx, 0x3c
    rcx = t204;

    // 0x142317723: mov r11, r10
    r11 = v11266;

    // 0x142317726: shr r11, 0x20
    r11 = t205;

    // 0x14231772a: shr r11, cl
    r11 = t206;

    // 0x142317734: xor r11, r10
    r11 = t207;

    // 0x142317737: imul r11, r9
    r11 = t208;

    // 0x14231773b: xor r11, qword ptr [rbp - 0x38]
    r11 = t209;

    // 0x142317743: mov rcx, r11
    rcx = v11324;

    // 0x142317746: sub rcx, rax
    rcx = v11342;

    // 0x142317749: sub rcx, rdx
    rcx = v11344;

    // 0x14231774c: sub rcx, rsi
    rcx = v11352;

    // 0x14231774f: sub rcx, r8
    rcx = v11360;

    // 0x14231775c: add rax, rcx
    rax = t210;

    // 0x14231775f: add rdi, qword ptr [rbp - 0x80]
    rdi = v9062;

    // 0x142317763: add rdi, r8
    rdi = v11386;

    // 0x142317777: add rcx, rax
    rcx = v11404;

    // 0x142317783: mov rcx, r13
    rcx = v10528;

    // 0x1423177a3: mov r8, r13
    r8 = v10528;

    // 0x1423177aa: mov rsi, r13
    rsi = v10528;

    // 0x1423177ad: mov r11, r13
    r11 = v10528;

    // 0x1423177eb: mov r9, r13
    r9 = v10528;

    // 0x14231784d: mov rbx, rsi
    rbx = v11771;

    // 0x14231785b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8349;

    // 0x14231785f: or rdx, rax
    rdx = v11793;

    // 0x1423178ec: mov r8, qword ptr [rbp - 0x78]
    r8 = v8317;

    // 0x142317934: mov rax, qword ptr [rbp - 0x50]
    rax = v9075;

    // 0x142317938: sub rax, rbx
    rax = t211;

    // 0x14231793f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10009;

    // 0x14231794e: mov rax, qword ptr [rbp - 0x48]
    rax = v9168;

    // 0x142317952: sub rax, r15
    rax = t212;

    // 0x142317987: mov rax, qword ptr [rbp - 0x18]
    rax = v10241;

    // 0x14231798b: or rdi, rax
    rdi = v12134;

    // 0x14231798e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10397;

    // 0x142317992: or rdi, rcx
    rdi = v12143;

    // 0x142317995: or rdx, rcx
    rdx = v11795;

    // 0x1423179a6: add rdx, r11
    rdx = v12170;

    // 0x1423179b1: sub r11, rdx
    r11 = v12130;

    // 0x1423179be: add rdx, r11
    rdx = v12203;

    // 0x1423179cc: or rcx, rax
    rcx = v12134;

    // 0x1423179cf: mov rsi, rcx
    rsi = v12228;

    // 0x1423179e0: mov rax, qword ptr [rbp - 8]
    rax = v10426;

    // 0x1423179e7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10766;

    // 0x1423179f2: add r9, rax
    r9 = v12250;

    // 0x1423179f5: mov rax, qword ptr [rbp - 0x30]
    rax = v10874;

    // 0x142317a11: or r14, rcx
    r14 = v12260;

    // 0x142317a14: mov rax, qword ptr [rbp - 0x120]
    rax = v9129;

    // 0x142317a1b: sub rax, r8
    rax = t213;

    // 0x142317a1e: sub rax, r10
    rax = t214;

    // 0x142317a2b: add r15, rax
    r15 = t215;

    // 0x142317a2e: mov rax, qword ptr [rbp - 0x128]
    rax = v9155;

    // 0x142317a35: mov r10, rbx
    r10 = v11778;

    // 0x142317a38: sub rax, rbx
    rax = t216;

    // 0x142317a3b: mov rbx, qword ptr [rbp - 0x150]
    rbx = v8608;

    // 0x142317a42: sub rbx, qword ptr [rbp - 0x90]
    rbx = v12356;

    // 0x142317a49: or rdi, r14
    rdi = v12309;

    // 0x142317a50: mov r8, rdi
    r8 = v12366;

    // 0x142317a53: mov r12, qword ptr [rbp - 0x108]
    r12 = v11218;

    // 0x142317a5a: or r8, r12
    r8 = v12386;

    // 0x142317a5d: mov r13, qword ptr [rbp - 0x28]
    r13 = v11295;

    // 0x142317a61: or r8, r13
    r8 = v12395;

    // 0x142317a70: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12060;

    // 0x142317a77: sub rax, rdx
    rax = v12348;

    // 0x142317a7e: add rax, rdx
    rax = v12416;

    // 0x142317a81: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12039;

    // 0x142317a85: sub rdx, rax
    rdx = v12438;

    // 0x142317a88: mov rsi, rdx
    rsi = v12440;

    // 0x142317a8f: mov r14, qword ptr [rbp - 0xb8]
    r14 = v11823;

    // 0x142317a96: sub r14, rax
    r14 = v12454;

    // 0x142317aa3: sub r14, rsi
    r14 = v12464;

    // 0x142317ab3: add rax, r10
    rax = v12346;

    // 0x142317ab6: add rax, rsi
    rax = v12501;

    // 0x142317ab9: sub rdx, rsi
    rdx = v12440;

    // 0x142317ac0: mov r14, r12
    r14 = v12386;

    // 0x142317ac3: add rax, rcx
    rax = v12509;

    // 0x142317ac6: sub rdx, rcx
    rdx = v12517;

    // 0x142317ac9: mov r12, r13
    r12 = v12395;

    // 0x142317ad0: add rdx, rax
    rdx = v12531;

    // 0x142317ad3: mov r13, qword ptr [rbp - 0x88]
    r13 = v7213;

    // 0x142317ada: mov rax, qword ptr [rbp - 0x20]
    rax = v11416;

    // 0x142317ae6: mov rax, qword ptr [rbp - 0x110]
    rax = v10799;

    // 0x142317aed: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9088;

    // 0x142317af8: add rax, rcx
    rax = v12589;

    // 0x142317aff: add rbx, qword ptr [rbp - 0x90]
    rbx = v9196;

    // 0x142317b0a: mov rax, qword ptr [rbp - 0x158]
    rax = v8330;

    // 0x142317b11: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9101;

    // 0x142317b18: sub rdx, rax
    rdx = t217;

    // 0x142317b25: add rdx, rcx
    rdx = t218;

    // 0x142317b28: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11843;

    // 0x142317b32: mov rax, rdi
    rax = v12366;

    // 0x142317b39: sub rcx, rax
    rcx = v12665;

    // 0x142317b3c: mov rbx, rcx
    rbx = v12679;

    // 0x142317b4c: sub rdx, rax
    rdx = v12655;

    // 0x142317b4f: add rax, qword ptr [rbp - 0x98]
    rax = v8494;

    // 0x142317b5a: sub rdx, rcx
    rdx = v12699;

    // 0x142317b5d: add rax, rcx
    rax = v12707;

    // 0x142317b64: add rax, rdx
    rax = v12727;

    // 0x142317b78: imul rax, qword ptr [rbp - 0x70]
    rax = t219;

    // 0x142317b7d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9116;

    // 0x142317b84: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11958;

    // 0x142317b92: sub rax, rcx
    rax = t220;

    // 0x142317b95: add rcx, rdi
    rcx = v12766;

    // 0x142317b98: sub rax, rdi
    rax = v12780;

    // 0x142317b9b: sub rdx, rdi
    rdx = v12768;

    // 0x142317ba2: add rcx, rax
    rcx = v12788;

    // 0x142317ba5: sub rdx, rax
    rdx = v12804;

    // 0x142317bac: add rdx, rcx
    rdx = v12816;

    // 0x142317bb6: add r15, qword ptr [rbp - 0xd8]
    r15 = v11939;

    // 0x142317bc4: mov rsi, qword ptr [rbp - 0x148]
    rsi = v9142;

    // 0x142317bcb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9181;

    // 0x142317bcf: sub rsi, rcx
    rsi = t221;

    // 0x142317bd2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12152;

    // 0x142317bd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12309;

    // 0x142317bda: or rdx, rbx
    rdx = v12886;

    // 0x142317bdd: imul rdx, rsi
    rdx = v12878;

    // 0x142317be1: mov r10, qword ptr [rbp - 0x100]
    r10 = v11872;

    // 0x142317beb: sub r10, rdx
    r10 = t222;

    // 0x142317bf8: add rax, r10
    rax = t223;

    // 0x142317bfb: add rcx, rdx
    rcx = t224;

    // 0x142317bfe: sub rsi, rdx
    rsi = t225;

    // 0x142317c05: add rcx, rax
    rcx = v12929;

    // 0x142317c08: sub rsi, rax
    rsi = v12937;

    // 0x142317c0f: add rsi, rcx
    rsi = v12949;

    // 0x142317c19: add r8, qword ptr [rbp - 0xa8]
    r8 = v12346;

    // 0x142317c27: mov rax, qword ptr [rbp - 0xf8]
    rax = v11892;

    // 0x142317c2e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v12019;

    // 0x142317c38: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v12096;

    // 0x142317c3f: sub rax, rdi
    rax = v13011;

    // 0x142317c42: mov rcx, rax
    rcx = v13021;

    // 0x142317c57: add rdx, rdi
    rdx = v13009;

    // 0x142317c5a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12077;

    // 0x142317c5e: sub rsi, rdi
    rsi = v13053;

    // 0x142317c61: add rdx, rax
    rdx = v13045;

    // 0x142317c64: sub rsi, rax
    rsi = v13055;

    // 0x142317c67: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12213;

    // 0x142317c6e: sub r11, rcx
    r11 = v12195;

    // 0x142317c7b: lea rax, [r11 + r15]
    rax = v13089;

    // 0x142317c83: or rbx, r14
    rbx = v12529;

    // 0x142317c86: or rbx, r12
    rbx = v12547;

    // 0x142317c8d: add rsi, rdx
    rsi = v13063;

    // 0x142317c97: mov r8, qword ptr [rbp - 8]
    r8 = v12294;

    // 0x142317ca8: sub rsi, r8
    rsi = v13138;

    // 0x142317caf: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11324;

    // 0x142317cb3: sub rdx, r9
    rdx = t226;

    // 0x142317cb6: sub rdx, r8
    rdx = v13160;

    // 0x142317cb9: sub rdx, rsi
    rdx = v13168;

    // 0x142317cbc: mov r10, rdx
    r10 = v13176;

    // 0x142317cc9: add rdx, r10
    rdx = t227;

    // 0x142317cd0: add r9, r8
    r9 = v13196;

    // 0x142317cd3: add r9, rsi
    r9 = v13204;

    // 0x142317ce7: add rsi, rdx
    rsi = v13222;

    // 0x142317cf1: sub r11, rax
    r11 = v13081;

    // 0x142317cfe: add rdx, r11
    rdx = v13261;

    // 0x142317d05: sub r11, rdx
    r11 = v13253;

    // 0x142317d08: add r11, r15
    r11 = v13089;

    // 0x142317d0f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12113;

    // 0x142317d16: add rsi, qword ptr [rbp - 0x130]
    rsi = v9114;

    // 0x142317d1d: add rsi, qword ptr [rbp - 0x40]
    rsi = v13297;

    // 0x142317d21: add rsi, rcx
    rsi = v13305;

    // 0x142317d24: add rsi, rax
    rsi = v13313;

    // 0x142317d27: add rsi, rdx
    rsi = v13321;

    // 0x142317d2a: add rsi, r11
    rsi = v13329;

    // 0x142317d3e: mov r12, r13
    r12 = v12561;

    // 0x142317d48: pop rbp
    rbp = v8290;

    // 0x1403a3956: mov rsp, r12
    rsp = v13363;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12553;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6955;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12603;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12622;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12739;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7403;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12836;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7547;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12855;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12969;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7779;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12988;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13115;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13447;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13391;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13391;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13521;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13521;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0xaa5d4714bba50087;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0x70115c869a55d4cc;

    // 0x1401b08ed: xor r8, rax
    r8 = 0xd9a7a0d3ff4dad8;

    // 0x1401b08fa: imul rax, rbx
    rax = 0xaad64c9141db3486;

    // 0x1401b0905: sub r9, rax
    r9 = 0xe499f7c76431a6ac;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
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
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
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
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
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
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef97 = t291;
    *(uint8_t*)0x7fff001fef96 = t292;
    *(uint8_t*)0x7fff001fef95 = t293;
    *(uint8_t*)0x7fff001fef94 = t294;
    *(uint8_t*)0x7fff001fef93 = t295;
    *(uint8_t*)0x7fff001fef92 = t296;
    *(uint8_t*)0x7fff001fef91 = t297;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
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
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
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

    // 0x14043f2c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f25953: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f25964: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142941e35: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142941e66: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142941e82: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142941f21: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2863;

    // 0x142941f4a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2968;

    // 0x142941fa5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142941fd3: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xfd999ba463b0c2be;

    // 0x142941ff1: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x142941ffb: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x7e;
    *(uint8_t*)0x7fff001fed96 = 0x86;
    *(uint8_t*)0x7fff001fed95 = 0x15;
    *(uint8_t*)0x7fff001fed94 = 0x4c;
    *(uint8_t*)0x7fff001fed93 = 0xde;
    *(uint8_t*)0x7fff001fed92 = 0x98;
    *(uint8_t*)0x7fff001fed91 = 0x8a;
    *(uint64_t*)0x7fff001fed90 = v3299;

    // 0x14294200a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v3316;

    // 0x142942012: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t319;
    *(uint8_t*)0x7fff001fed56 = t320;
    *(uint8_t*)0x7fff001fed55 = t321;
    *(uint8_t*)0x7fff001fed54 = t322;
    *(uint8_t*)0x7fff001fed53 = t323;
    *(uint8_t*)0x7fff001fed52 = t324;
    *(uint8_t*)0x7fff001fed51 = t325;
    *(uint64_t*)0x7fff001fed50 = v3329;

    // 0x14294201d: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3342;

    // 0x142942028: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t326;
    *(uint8_t*)0x7fff001fed4e = t327;
    *(uint8_t*)0x7fff001fed4d = t328;
    *(uint8_t*)0x7fff001fed4c = t329;
    *(uint8_t*)0x7fff001fed4b = t330;
    *(uint8_t*)0x7fff001fed4a = t331;
    *(uint8_t*)0x7fff001fed49 = t332;
    *(uint64_t*)0x7fff001fed48 = v3355;

    // 0x142942036: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t333;
    *(uint8_t*)0x7fff001fed46 = t334;
    *(uint8_t*)0x7fff001fed45 = t335;
    *(uint8_t*)0x7fff001fed44 = t336;
    *(uint8_t*)0x7fff001fed43 = t337;
    *(uint8_t*)0x7fff001fed42 = t338;
    *(uint8_t*)0x7fff001fed41 = t339;
    *(uint64_t*)0x7fff001fed40 = v3368;

    // 0x142942052: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t340;
    *(uint8_t*)0x7fff001fed2e = t341;
    *(uint8_t*)0x7fff001fed2d = t342;
    *(uint8_t*)0x7fff001fed2c = t343;
    *(uint8_t*)0x7fff001fed2b = t344;
    *(uint8_t*)0x7fff001fed2a = t345;
    *(uint8_t*)0x7fff001fed29 = t346;
    *(uint64_t*)0x7fff001fed28 = v3385;

    // 0x142942060: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t347;
    *(uint8_t*)0x7fff001fed1e = t348;
    *(uint8_t*)0x7fff001fed1d = t349;
    *(uint8_t*)0x7fff001fed1c = t350;
    *(uint8_t*)0x7fff001fed1b = t351;
    *(uint8_t*)0x7fff001fed1a = t352;
    *(uint8_t*)0x7fff001fed19 = t353;
    *(uint64_t*)0x7fff001fed18 = v3398;

    // 0x14294206e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t354;
    *(uint8_t*)0x7fff001fee2e = t355;
    *(uint8_t*)0x7fff001fee2d = t356;
    *(uint8_t*)0x7fff001fee2c = t357;
    *(uint8_t*)0x7fff001fee2b = t358;
    *(uint8_t*)0x7fff001fee2a = t359;
    *(uint8_t*)0x7fff001fee29 = t360;
    *(uint64_t*)0x7fff001fee28 = v3411;

    // 0x142942079: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t361;
    *(uint8_t*)0x7fff001fed9e = t362;
    *(uint8_t*)0x7fff001fed9d = t363;
    *(uint8_t*)0x7fff001fed9c = t364;
    *(uint8_t*)0x7fff001fed9b = t365;
    *(uint8_t*)0x7fff001fed9a = t366;
    *(uint8_t*)0x7fff001fed99 = t367;
    *(uint64_t*)0x7fff001fed98 = v3424;

    // 0x142942087: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t368;
    *(uint8_t*)0x7fff001fedb6 = t369;
    *(uint8_t*)0x7fff001fedb5 = t370;
    *(uint8_t*)0x7fff001fedb4 = t371;
    *(uint8_t*)0x7fff001fedb3 = t372;
    *(uint8_t*)0x7fff001fedb2 = t373;
    *(uint8_t*)0x7fff001fedb1 = t374;
    *(uint64_t*)0x7fff001fedb0 = v3437;

    // 0x142942092: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t375;
    *(uint8_t*)0x7fff001fed0e = t376;
    *(uint8_t*)0x7fff001fed0d = t377;
    *(uint8_t*)0x7fff001fed0c = t378;
    *(uint8_t*)0x7fff001fed0b = t379;
    *(uint8_t*)0x7fff001fed0a = t380;
    *(uint8_t*)0x7fff001fed09 = t381;
    *(uint64_t*)0x7fff001fed08 = v3450;

    // 0x14294209d: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3463;

    // 0x1429420f3: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3567;

    // 0x142942124: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v3383;

    // 0x142942167: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3243;

    // 0x14294219d: cmp r12, r11
    *(bytes<0>*)<sym> = 0x8897d77f27cc0048;

    // 0x1429421bd: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3824;

    // 0x142942205: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3901;

    // 0x1429422b0: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v3668;

    // 0x1429422e9: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v4169;

    // 0x14294233e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6f6cc40a71cfa2e;

    // 0x14294234b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4285;

    // 0x142942386: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v4356;

    // 0x14294245b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4601;

    // 0x1429424b5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2c452972edb0e4d1;

    // 0x1429424ed: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4770;

    // 0x1429425c3: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4597;

    // 0x1429425c7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3770;

    // 0x1429425d2: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5060;

    // 0x1429425eb: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v5085;

    // 0x142942635: cmp r14, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x14294264b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5192;

    // 0x14294267e: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t383;
    *(uint8_t*)0x7fff001fed76 = t384;
    *(uint8_t*)0x7fff001fed75 = t385;
    *(uint8_t*)0x7fff001fed74 = t386;
    *(uint8_t*)0x7fff001fed73 = t387;
    *(uint8_t*)0x7fff001fed72 = t388;
    *(uint8_t*)0x7fff001fed71 = t389;
    *(uint64_t*)0x7fff001fed70 = v5263;

    // 0x1429426c6: mov edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t390;

    // 0x1429426cc: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t391;
    *(uint8_t*)0x7fff001fed86 = t392;
    *(uint8_t*)0x7fff001fed85 = t393;
    *(uint8_t*)0x7fff001fed84 = t394;
    *(uint8_t*)0x7fff001fed83 = t365;
    *(uint8_t*)0x7fff001fed82 = t366;
    *(uint8_t*)0x7fff001fed81 = t367;
    *(uint64_t*)0x7fff001fed80 = v5356;

    // 0x1429426de: add edi, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x1429426e3: mov ebx, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x1429426e6: lea r10d, [rsi + r9]
    *(bytes<0>*)<sym> = t397;

    // 0x1429426ff: mov r14d, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x142942702: and r14d, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x142942705: and ebx, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x142942708: and r10d, r11d
    *(bytes<0>*)<sym> = t401;

    // 0x14294270e: cmp ebx, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x142942715: add r9d, r12d
    *(bytes<0>*)<sym> = t403;

    // 0x142942718: add ecx, r9d
    *(bytes<0>*)<sym> = t404;

    // 0x14294271b: and r11d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x142942720: cmp r14d, r11d
    *(bytes<0>*)<sym> = t406;

    // 0x142942729: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t407;

    // 0x142942734: and r11d, r12d
    *(bytes<0>*)<sym> = t408;

    // 0x142942737: or r11d, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x14294273a: add r11d, edi
    *(bytes<0>*)<sym> = t410;

    // 0x142942740: shr ebx, 0xd
    *(bytes<0>*)<sym> = t411;

    // 0x142942743: and ebx, 1
    *(bytes<0>*)<sym> = t412;

    // 0x14294274a: mov edi, esi
    *(bytes<0>*)<sym> = t413;

    // 0x14294285c: mov ebx, esi
    *(bytes<0>*)<sym> = t413;

    // 0x142942865: movzx ecx, bl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x14294286e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5938;

    // 0x1429428c3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6060;

    // 0x1429428ce: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v6081;

    // 0x1429428da: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v6102;

    // 0x1429428ed: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6126;

    // 0x142942904: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x400;

    // 0x142942930: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x18000;

    // 0x14294294b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x142942950: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x1f3bd566;

    // 0x142942990: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294299e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429429aa: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x1ef23e0d;

    // 0x1429429fd: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v6563;

    // 0x142942a01: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v6554;

    // 0x142942a0c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
    *(uint64_t*)0x7fff001fee20 = v6596;

    // 0x142942a45: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x142942a4a: cmp edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x352cad99;

    // 0x142942a6f: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142942a7b: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142942a8c: cmp r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x2eb82cf9;

    // 0x142942aac: mov qword ptr [rdx + rdi], r8
    *(uint64_t*)0x7fff001fecf8 = v6842;

    // 0x142942af1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6933;

    // 0x142942b5e: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142942b67: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x142942b90: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142942b9c: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142942ba9: test edi, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x142942bb6: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x142942bc4: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v7215;

    // 0x142942bcc: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v7228;

    // 0x142942bd1: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
    *(uint64_t*)0x7fff001fee70 = v6955;

    // 0x142942bd6: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
    *(uint64_t*)0x7fff001fee90 = v6975;

    // 0x142942bde: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
    *(uint64_t*)0x7fff001feec8 = v6995;

    // 0x142942c46: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v7403;

    // 0x142942cb2: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7516;

    // 0x142942cd6: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v7547;

    // 0x142942d0a: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t472;

    // 0x142942d0e: add edx, 0x1c7235c6
    *(bytes<0>*)<sym> = t473;

    // 0x142942d87: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t474;
    *(uint8_t*)0x7fff001fef96 = t475;
    *(uint8_t*)0x7fff001fef95 = t476;
    *(uint8_t*)0x7fff001fef94 = t477;
    *(uint8_t*)0x7fff001fef93 = t478;
    *(uint8_t*)0x7fff001fef92 = t479;
    *(uint8_t*)0x7fff001fef91 = t480;
    *(uint64_t*)0x7fff001fef90 = v7779;

    // 0x142942d8f: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t481;
    *(uint8_t*)0x7fff001fef9e = t482;
    *(uint8_t*)0x7fff001fef9d = t483;
    *(uint8_t*)0x7fff001fef9c = t484;
    *(uint8_t*)0x7fff001fef9b = t485;
    *(uint8_t*)0x7fff001fef9a = t486;
    *(uint8_t*)0x7fff001fef99 = t487;
    *(uint64_t*)0x7fff001fef98 = v7647;

    // 0x142942dcd: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v7883;

    // 0x142942e55: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8018;

    // 0x142942e95: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8083;

    // 0x142316cef: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v8290;

    // 0x142316d26: cmp r15, rax
    *(bytes<0>*)<sym> = 0xff4f2ca2daa58aab;

    // 0x142316d2c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8349;

    // 0x142316d3c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xff4f2ca2daa58aac;

    // 0x142316d52: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x95;
    *(uint8_t*)0x7fff001fecde = 0x95;
    *(uint8_t*)0x7fff001fecdd = 0x16;
    *(uint8_t*)0x7fff001fecdc = 0x36;
    *(uint8_t*)0x7fff001fecdb = 0x31;
    *(uint8_t*)0x7fff001fecda = 0x47;
    *(uint8_t*)0x7fff001fecd9 = 0x7c;
    *(uint64_t*)0x7fff001fecd8 = v8330;

    // 0x142316d6d: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8381;

    // 0x142316d81: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v8317;

    // 0x142316d88: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8455;

    // 0x142316da9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xf7;
    *(uint8_t*)0x7fff001fed9c = 0x80;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8494;

    // 0x142316dc0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc88c748b1ee14636;

    // 0x142316dc6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8534;

    // 0x142316de1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8558;

    // 0x142316deb: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v7213;

    // 0x142316e03: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t502;
    *(uint8_t*)0x7fff001fece6 = t503;
    *(uint8_t*)0x7fff001fece5 = t504;
    *(uint8_t*)0x7fff001fece4 = t505;
    *(uint8_t*)0x7fff001fece3 = t506;
    *(uint8_t*)0x7fff001fece2 = t507;
    *(uint8_t*)0x7fff001fece1 = t508;
    *(uint64_t*)0x7fff001fece0 = v8608;

    // 0x142316e0a: mov r8d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x142316ead: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t510;
    *(uint8_t*)0x7fff001fedfe = t511;
    *(uint8_t*)0x7fff001fedfd = t512;
    *(uint8_t*)0x7fff001fedfc = t513;
    *(uint8_t*)0x7fff001fedfb = t514;
    *(uint8_t*)0x7fff001fedfa = t515;
    *(uint8_t*)0x7fff001fedf9 = t516;
    *(uint64_t*)0x7fff001fedf8 = v8733;

    // 0x142316f01: cmp rsi, rax
    *(bytes<0>*)<sym> = t517;

    // 0x142316f0c: and eax, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x142316f54: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t519;
    *(uint8_t*)0x7fff001fedc6 = t520;
    *(uint8_t*)0x7fff001fedc5 = t521;
    *(uint8_t*)0x7fff001fedc4 = t522;
    *(uint8_t*)0x7fff001fedc3 = t506;
    *(uint8_t*)0x7fff001fedc2 = t507;
    *(uint8_t*)0x7fff001fedc1 = t508;
    *(uint64_t*)0x7fff001fedc0 = v8746;

    // 0x142316f89: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xe6;
    *(uint8_t*)0x7fff001fedb6 = 0x72;
    *(uint8_t*)0x7fff001fedb5 = 0x9d;
    *(uint8_t*)0x7fff001fedb4 = 0xf;
    *(uint8_t*)0x7fff001fedb3 = 0xc4;
    *(uint8_t*)0x7fff001fedb2 = 0xb9;
    *(uint8_t*)0x7fff001fedb1 = 0xaa;
    *(uint64_t*)0x7fff001fedb0 = v9062;

    // 0x142316f91: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t523;
    *(uint8_t*)0x7fff001fede6 = t524;
    *(uint8_t*)0x7fff001fede5 = t525;
    *(uint8_t*)0x7fff001fede4 = t526;
    *(uint8_t*)0x7fff001fede3 = t527;
    *(uint8_t*)0x7fff001fede2 = t528;
    *(uint8_t*)0x7fff001fede1 = t529;
    *(uint64_t*)0x7fff001fede0 = v9075;

    // 0x142316f99: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v9088;

    // 0x142316fa4: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t530;
    *(uint8_t*)0x7fff001fecfe = t531;
    *(uint8_t*)0x7fff001fecfd = t532;
    *(uint8_t*)0x7fff001fecfc = t533;
    *(uint8_t*)0x7fff001fecfb = t534;
    *(uint8_t*)0x7fff001fecfa = t535;
    *(uint8_t*)0x7fff001fecf9 = t536;
    *(uint64_t*)0x7fff001fecf8 = v9101;

    // 0x142316fb9: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9116;

    // 0x142316fc7: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t537;
    *(uint8_t*)0x7fff001fed16 = t538;
    *(uint8_t*)0x7fff001fed15 = t539;
    *(uint8_t*)0x7fff001fed14 = t540;
    *(uint8_t*)0x7fff001fed13 = t541;
    *(uint8_t*)0x7fff001fed12 = t542;
    *(uint8_t*)0x7fff001fed11 = t543;
    *(uint64_t*)0x7fff001fed10 = v9129;

    // 0x142316fd5: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t544;
    *(uint8_t*)0x7fff001fecee = t545;
    *(uint8_t*)0x7fff001feced = t546;
    *(uint8_t*)0x7fff001fecec = t547;
    *(uint8_t*)0x7fff001feceb = t548;
    *(uint8_t*)0x7fff001fecea = t549;
    *(uint8_t*)0x7fff001fece9 = t550;
    *(uint64_t*)0x7fff001fece8 = v9142;

    // 0x142316fe3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t551;
    *(uint8_t*)0x7fff001fed0e = t552;
    *(uint8_t*)0x7fff001fed0d = t553;
    *(uint8_t*)0x7fff001fed0c = t554;
    *(uint8_t*)0x7fff001fed0b = t555;
    *(uint8_t*)0x7fff001fed0a = t556;
    *(uint8_t*)0x7fff001fed09 = t557;
    *(uint64_t*)0x7fff001fed08 = v9155;

    // 0x142316ff1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v9168;

    // 0x142316ffc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x21;
    *(uint8_t*)0x7fff001fedce = 0x68;
    *(uint8_t*)0x7fff001fedcd = 0x3c;
    *(uint8_t*)0x7fff001fedcc = 0xea;
    *(uint8_t*)0x7fff001fedcb = 0x83;
    *(uint8_t*)0x7fff001fedca = 0x94;
    *(uint8_t*)0x7fff001fedc9 = 0x26;
    *(uint64_t*)0x7fff001fedc8 = v9181;

    // 0x14231700b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9196;

    // 0x14231701c: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9052;

    // 0x14231705f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf1b739775b49c868;

    // 0x142317066: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v9281;

    // 0x1423170a9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v8926;

    // 0x14231712c: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v9114;

    // 0x14231716a: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9578;

    // 0x1423172d6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa880d926bed53b7;

    // 0x1423172e4: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10009;

    // 0x1423173b2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10241;

    // 0x142317402: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcbabe098dcb10aef;

    // 0x142317437: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10397;

    // 0x142317445: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10426;

    // 0x142317567: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10766;

    // 0x142317582: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x7e;
    *(uint8_t*)0x7fff001fed26 = 0x86;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0x4c;
    *(uint8_t*)0x7fff001fed23 = 0xde;
    *(uint8_t*)0x7fff001fed22 = 0x98;
    *(uint8_t*)0x7fff001fed21 = 0x8a;
    *(uint64_t*)0x7fff001fed20 = v10799;

    // 0x1423175c2: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x4d;
    *(uint8_t*)0x7fff001fee06 = 0x6b;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0xe1;
    *(uint8_t*)0x7fff001fee03 = 0xbf;
    *(uint8_t*)0x7fff001fee02 = 0xf0;
    *(uint8_t*)0x7fff001fee01 = 0x28;
    *(uint64_t*)0x7fff001fee00 = v10874;

    // 0x1423176eb: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11218;

    // 0x142317730: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11295;

    // 0x14231773f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t572;
    *(uint8_t*)0x7fff001fedfe = t573;
    *(uint8_t*)0x7fff001fedfd = t574;
    *(uint8_t*)0x7fff001fedfc = t575;
    *(uint8_t*)0x7fff001fedfb = t576;
    *(uint8_t*)0x7fff001fedfa = t577;
    *(uint8_t*)0x7fff001fedf9 = t578;
    *(uint64_t*)0x7fff001fedf8 = v11324;

    // 0x14231777a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xb6;
    *(uint8_t*)0x7fff001fee16 = 0xfd;
    *(uint8_t*)0x7fff001fee15 = 0x57;
    *(uint8_t*)0x7fff001fee14 = 0xd6;
    *(uint8_t*)0x7fff001fee13 = 0xcd;
    *(uint8_t*)0x7fff001fee12 = 0xc5;
    *(uint8_t*)0x7fff001fee11 = 0xdc;
    *(uint64_t*)0x7fff001fee10 = v11416;

    // 0x1423177bc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423177c3: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423177fa: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x18000;

    // 0x142317801: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x142317816: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142317823: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142317889: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x53;
    *(uint8_t*)0x7fff001fed7e = 0xa9;
    *(uint8_t*)0x7fff001fed7d = 0xc7;
    *(uint8_t*)0x7fff001fed7c = 0xa4;
    *(uint8_t*)0x7fff001fed7b = 0xbc;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0x63;
    *(uint64_t*)0x7fff001fed78 = v11823;

    // 0x14231789d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5a;
    *(uint8_t*)0x7fff001fed46 = 0x52;
    *(uint8_t*)0x7fff001fed45 = 0x74;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0x8d;
    *(uint8_t*)0x7fff001fed42 = 0x2b;
    *(uint8_t*)0x7fff001fed41 = 0xbf;
    *(uint64_t*)0x7fff001fed40 = v11843;

    // 0x1423178be: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xb3;
    *(uint8_t*)0x7fff001fed36 = 0x83;
    *(uint8_t*)0x7fff001fed35 = 0x12;
    *(uint8_t*)0x7fff001fed34 = 0xe9;
    *(uint8_t*)0x7fff001fed33 = 0x2b;
    *(uint8_t*)0x7fff001fed32 = 0x5c;
    *(uint8_t*)0x7fff001fed31 = 0x36;
    *(uint64_t*)0x7fff001fed30 = v11872;

    // 0x1423178d2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x91;
    *(uint8_t*)0x7fff001fed3e = 0x6b;
    *(uint8_t*)0x7fff001fed3d = 0x7c;
    *(uint8_t*)0x7fff001fed3c = 0x48;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x94;
    *(uint8_t*)0x7fff001fed39 = 0xf;
    *(uint64_t*)0x7fff001fed38 = v11892;

    // 0x1423178f6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v11939;

    // 0x1423178ff: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v11958;

    // 0x14231792d: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xaa;
    *(uint64_t*)0x7fff001fed48 = v12019;

    // 0x14231793b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t579;
    *(uint8_t*)0x7fff001fede6 = t580;
    *(uint8_t*)0x7fff001fede5 = t581;
    *(uint8_t*)0x7fff001fede4 = t582;
    *(uint8_t*)0x7fff001fede3 = t583;
    *(uint8_t*)0x7fff001fede2 = t584;
    *(uint8_t*)0x7fff001fede1 = t585;
    *(uint64_t*)0x7fff001fede0 = v12039;

    // 0x142317947: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12060;

    // 0x142317955: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t586;
    *(uint8_t*)0x7fff001fedee = t587;
    *(uint8_t*)0x7fff001feded = t588;
    *(uint8_t*)0x7fff001fedec = t589;
    *(uint8_t*)0x7fff001fedeb = t590;
    *(uint8_t*)0x7fff001fedea = t591;
    *(uint8_t*)0x7fff001fede9 = t592;
    *(uint64_t*)0x7fff001fede8 = v12077;

    // 0x14231795d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12096;

    // 0x142317972: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12113;

    // 0x142317998: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12152;

    // 0x1423179ad: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12180;

    // 0x1423179c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12213;

    // 0x1423179d2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12228;

    // 0x142317a0d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12294;

    // 0x142317a4c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12309;

    // 0x142317a9c: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0x8;
    *(uint8_t*)0x7fff001fed8d = 0x6f;
    *(uint8_t*)0x7fff001fed8c = 0x88;
    *(uint8_t*)0x7fff001fed8b = 0xc5;
    *(uint8_t*)0x7fff001fed8a = 0x24;
    *(uint8_t*)0x7fff001fed89 = 0xe5;
    *(uint64_t*)0x7fff001fed88 = v12346;

    // 0x142317ade: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xb6;
    *(uint8_t*)0x7fff001fee46 = 0xfd;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0xd6;
    *(uint8_t*)0x7fff001fee43 = 0xcd;
    *(uint8_t*)0x7fff001fee42 = 0xc5;
    *(uint8_t*)0x7fff001fee41 = 0xdc;
    *(uint64_t*)0x7fff001fee40 = v12563;

    // 0x142317ae2: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0xce;
    *(uint8_t*)0x7fff001fee4e = 0x8;
    *(uint8_t*)0x7fff001fee4d = 0x6f;
    *(uint8_t*)0x7fff001fee4c = 0x88;
    *(uint8_t*)0x7fff001fee4b = 0xc5;
    *(uint8_t*)0x7fff001fee4a = 0x24;
    *(uint8_t*)0x7fff001fee49 = 0xe5;
    *(uint64_t*)0x7fff001fee48 = v12553;

    // 0x142317afb: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12603;

    // 0x142317b06: mov qword ptr [r13 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12622;

    // 0x142317b67: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0xff;
    *(uint8_t*)0x7fff001feece = 0xff;
    *(uint8_t*)0x7fff001feecd = 0xf7;
    *(uint8_t*)0x7fff001feecc = 0x80;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12739;

    // 0x142317baf: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v12836;

    // 0x142317bbd: mov qword ptr [r13 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v12855;

    // 0x142317c12: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v12969;

    // 0x142317c20: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = 0xce;
    *(uint8_t*)0x7fff001fef9e = 0x8;
    *(uint8_t*)0x7fff001fef9d = 0x6f;
    *(uint8_t*)0x7fff001fef9c = 0x88;
    *(uint8_t*)0x7fff001fef9b = 0xc5;
    *(uint8_t*)0x7fff001fef9a = 0x24;
    *(uint8_t*)0x7fff001fef99 = 0xe5;
    *(uint64_t*)0x7fff001fef98 = v12988;

    // 0x142317c90: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0xaa;
    *(uint64_t*)0x7fff001fefb0 = v13115;

    // 0x142317cea: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xe0;
    *(uint8_t*)0x7fff001fefde = 0x84;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0x42;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x62;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v13234;

    // 0x1403a3959: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x1403a395e;

    // 0x1403a3966: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x1403a396a;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = 0xff;
    *(uint8_t*)0x7fff001feff6 = 0xff;
    *(uint8_t*)0x7fff001feff5 = 0xf7;
    *(uint8_t*)0x7fff001feff4 = 0x80;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v13411;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = 0xce;
    *(uint8_t*)0x7fff001fefee = 0x8;
    *(uint8_t*)0x7fff001fefed = 0x6f;
    *(uint8_t*)0x7fff001fefec = 0x88;
    *(uint8_t*)0x7fff001fefeb = 0xc5;
    *(uint8_t*)0x7fff001fefea = 0x24;
    *(uint8_t*)0x7fff001fefe9 = 0xe5;
    *(uint64_t*)0x7fff001fefe8 = v13443;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t600;
    *(uint8_t*)0x7fff001fefe6 = t601;
    *(uint8_t*)0x7fff001fefe5 = t602;
    *(uint8_t*)0x7fff001fefe4 = t603;
    *(uint8_t*)0x7fff001fefe3 = t604;
    *(uint8_t*)0x7fff001fefe2 = t605;
    *(uint8_t*)0x7fff001fefe1 = t606;
    *(uint64_t*)0x7fff001fefe0 = v13441;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xe499f7c76431b55a: add byte ptr [rax], al
    *(uint8_t*)0xaad64c9141db3486 = 0x10;
```
