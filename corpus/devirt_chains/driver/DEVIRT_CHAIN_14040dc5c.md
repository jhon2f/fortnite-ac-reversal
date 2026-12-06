# Devirtualized pseudocode — chain driver_14040dc5c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040dc5c` |
| seed | `0x5a036d9d534ca901` |
| insns_emulated | `3814` |
| expected_insns | `1113` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a66` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 6376 |
| stmts after lifting | 2347 |
| constant-only writes before fold | 1393 |
| constant-only writes after fold  | 1393 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 793 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a68
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3466)
    t2 = (v5626 ^ v5622)
    t3 = (v5628 * v5622)
    t4 = (v5639 >> 0x3c)
    t5 = (v5648 >> 0x20)
    t6 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
    t7 = (v5657 ^ v5635)
    t8 = (v5673 ^ v5671)
    t9 = (v5675 * v5671)
   t10 = (v5686 >> 0x3c)
   t11 = (v5695 >> 0x20)
   t12 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
   t13 = (v5664 * v5622)
   t14 = (v5704 ^ v5682)
   t15 = (v5715 * v5671)
   t16 = (v5711 ^ v5722)
   t17 = (v5735 ^ v5733)
   t18 = (v5737 * v5733)
   t19 = (v5748 >> 0x3c)
   t20 = (v5757 >> 0x20)
   t21 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
   t22 = (v5773 ^ v5726)
   t23 = (v5766 ^ v5744)
   t24 = (v5782 * v5733)
   t25 = (v5789 ^ v5722)
   t26 = (v5800 ^ v5793)
   t27 = (v5802 | v5775)
   t28 = concat(0x0, ((v5852 == 1) ? 0x1 : 0x0))
   t29 = (v5865 ^ v5863)
   t30 = (v5867 * v5863)
   t31 = (v5878 >> 0x3c)
   t32 = (v5887 >> 0x20)
   t33 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t34 = (v5896 ^ v5874)
   t35 = (v5903 * v5863)
   t36 = (v5910 ^ v5722)
   t37 = concat(0x0, ((v5929 == 1) ? 0x1 : 0x0))
   t38 = (v5965 ^ v5963)
   t39 = (v5967 * v5963)
   t40 = (v5978 >> 0x3c)
   t41 = (v5987 >> 0x20)
   t42 = (v5989 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
   t43 = (v5996 ^ v5974)
   t44 = (v6003 * v5963)
   t45 = (v6010 ^ v5722)
   t46 = (v6077 + v6029)
   t47 = (v6863 - v6865)
   t48 = zext<?>(v6975)
   t49 = zext<?>(v6983)
   t50 = zext<?>(v7016)
   t51 = zext<?>(v7019)
   t52 = zext<?>(v7029)
   t53 = (v7053 >> 0x1c)
   t54 = zext<?>(v7062)
   t55 = zext<?>(v7065)
   t56 = zext<?>(v7073)
   t57 = zext<?>(v7076)
   t58 = concat(0x0, (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v7145)
   t60 = zext<?>(v7161)
   t61 = zext<?>(v7170)
   t62 = (v7162 << 0x1c)
   t63 = (v7192 >> 0x38)
   t64 = concat(0x0, extract<7:0>(v7194))
   t65 = concat(extract<63:8>(v7066), 0x0)
   t66 = concat(extract<63:8>(v7146), (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v7270)
   t68 = zext<?>(v7279)
   t69 = concat(extract<63:8>(v7171), ((v7293 == 1) ? 0x1 : 0x0))
   t70 = concat(0x0, ((((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0) & ((v7293 == 1) ? 0x1 : 0x0)))
   t71 = concat(0x0, (((((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0) & ((v7293 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, ((((((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0) & ((v7293 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7194)))
   t73 = concat(0x0, (extract<7:0>(v7194) - ((((((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0) & ((v7293 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7194))))
   t74 = (v7343 & v7185)
   t75 = zext<?>(v7353)
   t76 = (v7354 << 0x38)
   t77 = (v7345 | v7356)
   t78 = (v7370 - v7363)
   t79 = zext<?>(v7423)
   t80 = (v7442 >> 0x1a)
   t81 = zext<?>(v7469)
   t82 = zext<?>(v7472)
   t83 = concat(0x0, (((~(v7489) & ~(v7493)) == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v7518)
   t86 = zext<?>(v7529)
   t87 = zext<?>(v7537)
   t88 = zext<?>(v7546)
   t89 = zext<?>(v7555)
   t90 = (v7547 << 0x1a)
   t91 = (v7588 >> 0x34)
   t92 = zext<?>(v7608)
   t93 = concat(0x0, (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v7635)
   t95 = concat(0x0, ((v7656 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v7660)
   t97 = zext<?>(v7668)
   t98 = concat(0x0, (((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7732)
  t100 = zext<?>(v7741)
  t101 = concat(0x0, ((v7762 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7766)
  t103 = zext<?>(v7774)
  t104 = zext<?>(v7782)
  t105 = zext<?>(v7791)
  t106 = zext<?>(v7800)
  t107 = zext<?>(v7809)
  t108 = (v7818 & v7570)
  t109 = (v7810 << 0x34)
  t110 = (v7820 | v7827)
  t111 = (v7834 - v7363)
  t112 = (v8163 - v8167)
  t113 = (v8177 + v8169)
  t114 = (v8713 * v8711)
  t115 = (v8719 >> 0x20)
  t116 = (v8728 >> 0x3c)
  t117 = (v8721 >> (zext<64>(extract<7:0>(v8730)) & 0x3f))
  t118 = (v8737 ^ v8715)
  t119 = (v8746 * v8711)
  t120 = (v8753 ^ v8707)
  t121 = (v8778 * v8757)
  t122 = -(v8780)
  t123 = (v8796 * v8757)
  t124 = (v8802 ^ v8707)
  t125 = (v8804 ^ v8798)
  t126 = (v8818 * v8757)
  t127 = (v8824 - v8820)
  t128 = extract<63:56>(v2048)
  t129 = extract<55:48>(v2048)
  t130 = extract<47:40>(v2048)
  t131 = extract<39:32>(v2048)
  t132 = extract<31:24>(v2048)
  t133 = extract<23:16>(v2048)
  t134 = extract<15:8>(v2048)
  t135 = extract<63:56>(v2050)
  t136 = extract<55:48>(v2050)
  t137 = extract<47:40>(v2050)
  t138 = extract<39:32>(v2050)
  t139 = extract<31:24>(v2050)
  t140 = extract<23:16>(v2050)
  t141 = extract<15:8>(v2050)
  t142 = extract<63:56>(v2054)
  t143 = extract<55:48>(v2054)
  t144 = extract<47:40>(v2054)
  t145 = extract<39:32>(v2054)
  t146 = extract<31:24>(v2054)
  t147 = extract<23:16>(v2054)
  t148 = extract<15:8>(v2054)
  t149 = extract<63:56>(v2058)
  t150 = extract<55:48>(v2058)
  t151 = extract<47:40>(v2058)
  t152 = extract<39:32>(v2058)
  t153 = extract<31:24>(v2058)
  t154 = extract<23:16>(v2058)
  t155 = extract<15:8>(v2058)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2053)
  t171 = extract<55:48>(v2053)
  t172 = extract<47:40>(v2053)
  t173 = extract<39:32>(v2053)
  t174 = extract<31:24>(v2053)
  t175 = extract<23:16>(v2053)
  t176 = extract<15:8>(v2053)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2057)
  t185 = extract<55:48>(v2057)
  t186 = extract<47:40>(v2057)
  t187 = extract<39:32>(v2057)
  t188 = extract<31:24>(v2057)
  t189 = extract<23:16>(v2057)
  t190 = extract<15:8>(v2057)
  t191 = extract<63:56>(v2403)
  t192 = extract<55:48>(v2403)
  t193 = extract<47:40>(v2403)
  t194 = extract<39:32>(v2403)
  t195 = extract<31:24>(v2403)
  t196 = extract<23:16>(v2403)
  t197 = extract<15:8>(v2403)
  t198 = extract<63:56>(v2059)
  t199 = extract<55:48>(v2059)
  t200 = extract<47:40>(v2059)
  t201 = extract<39:32>(v2059)
  t202 = extract<31:24>(v2059)
  t203 = extract<23:16>(v2059)
  t204 = extract<15:8>(v2059)
  t205 = extract<63:56>(v2049)
  t206 = extract<55:48>(v2049)
  t207 = extract<47:40>(v2049)
  t208 = extract<39:32>(v2049)
  t209 = extract<31:24>(v2049)
  t210 = extract<23:16>(v2049)
  t211 = extract<15:8>(v2049)
  t212 = extract<63:56>(v3399)
  t213 = extract<55:48>(v3399)
  t214 = extract<47:40>(v3399)
  t215 = extract<39:32>(v3399)
  t216 = extract<31:24>(v3399)
  t217 = extract<23:16>(v3399)
  t218 = extract<15:8>(v3399)
  t219 = extract<63:56>(v3412)
  t220 = extract<55:48>(v3412)
  t221 = extract<47:40>(v3412)
  t222 = extract<39:32>(v3412)
  t223 = extract<31:24>(v3412)
  t224 = extract<23:16>(v3412)
  t225 = extract<15:8>(v3412)
  t226 = extract<63:56>(v3425)
  t227 = extract<55:48>(v3425)
  t228 = extract<47:40>(v3425)
  t229 = extract<39:32>(v3425)
  t230 = extract<31:24>(v3425)
  t231 = extract<23:16>(v3425)
  t232 = extract<15:8>(v3425)
  t233 = extract<63:56>(v3440)
  t234 = extract<55:48>(v3440)
  t235 = extract<47:40>(v3440)
  t236 = extract<39:32>(v3440)
  t237 = extract<31:24>(v3440)
  t238 = extract<23:16>(v3440)
  t239 = extract<15:8>(v3440)
  t240 = extract<63:56>(v3453)
  t241 = extract<55:48>(v3453)
  t242 = extract<47:40>(v3453)
  t243 = extract<39:32>(v3453)
  t244 = extract<31:24>(v3453)
  t245 = extract<23:16>(v3453)
  t246 = extract<15:8>(v3453)
  t247 = extract<31:0>(v2057)
  t248 = extract<63:56>(v3467)
  t249 = extract<55:48>(v3467)
  t250 = extract<47:40>(v3467)
  t251 = extract<39:32>(v3467)
  t252 = extract<63:56>(v3480)
  t253 = extract<55:48>(v3480)
  t254 = extract<47:40>(v3480)
  t255 = extract<39:32>(v3480)
  t256 = extract<31:24>(v3480)
  t257 = extract<23:16>(v3480)
  t258 = extract<15:8>(v3480)
  t259 = extract<63:56>(v3493)
  t260 = extract<55:48>(v3493)
  t261 = extract<47:40>(v3493)
  t262 = extract<39:32>(v3493)
  t263 = extract<31:24>(v3493)
  t264 = extract<23:16>(v3493)
  t265 = extract<15:8>(v3493)
  t266 = (v5914 - v5921)
  t267 = extract<63:56>(v6950)
  t268 = extract<55:48>(v6950)
  t269 = extract<47:40>(v6950)
  t270 = extract<39:32>(v6950)
  t271 = extract<31:24>(v6950)
  t272 = extract<23:16>(v6950)
  t273 = extract<15:8>(v6950)
  t274 = extract<31:0>(v6973)
  t275 = extract<31:24>(v6973)
  t276 = extract<23:16>(v6973)
  t277 = extract<15:8>(v6973)
  t278 = (v7016 & 0xfffffff)
  t279 = (v6983 & 0xfffffff)
  t280 = extract<31:0>(v7055)
  t281 = (v7062 & 0xfffffff)
  t282 = -(v7029)
  t283 = (v7073 & 0xfffffff)
  t284 = -(extract<31:0>(v7116))
  t285 = (0xfffffff & v7161)
  t286 = (v7170 - v7145)
  t287 = (v7076 + extract<31:0>(v7116))
  t288 = -(v7270)
  t289 = (v7279 & 0xfffffff)
  t290 = (extract<7:0>(v7194) - ((((((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0) & ((v7293 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7194)))
  t291 = zext<?>(v7352)
  t292 = extract<63:56>(v7372)
  t293 = extract<55:48>(v7372)
  t294 = extract<47:40>(v7372)
  t295 = extract<39:32>(v7372)
  t296 = extract<31:24>(v7372)
  t297 = extract<23:16>(v7372)
  t298 = extract<15:8>(v7372)
  t299 = (v6983 & 0x3ffffff)
  t300 = extract<31:0>(v7444)
  t301 = -(v7423)
  t302 = (v7469 + extract<31:0>(v7497))
  t303 = (v7518 & 0x3ffffff)
  t304 = (v7518 - v7472)
  t305 = (v7537 - extract<31:0>(v7516))
  t306 = (0x3ffffff & v7546)
  t307 = extract<63:56>(v7570)
  t308 = extract<55:48>(v7570)
  t309 = extract<47:40>(v7570)
  t310 = extract<39:32>(v7570)
  t311 = extract<31:24>(v7570)
  t312 = extract<23:16>(v7570)
  t313 = extract<15:8>(v7570)
  t314 = extract<31:0>(v7590)
  t315 = -(v7529)
  t316 = (extract<31:0>(v7444) + extract<31:0>(v7497))
  t317 = (v7635 & 0x3ffffff)
  t318 = (extract<31:0>(v7658) & extract<31:0>(v7497))
  t319 = (v7660 | extract<31:0>(v7633))
  t320 = (v7555 - v7529)
  t321 = extract<63:56>(v7719)
  t322 = extract<55:48>(v7719)
  t323 = extract<47:40>(v7719)
  t324 = extract<39:32>(v7719)
  t325 = extract<31:24>(v7719)
  t326 = extract<23:16>(v7719)
  t327 = extract<15:8>(v7719)
  t328 = (v7472 + extract<31:0>(v7516))
  t329 = -(v7732)
  t330 = (v7741 & 0x3ffffff)
  t331 = (extract<31:0>(v7764) & extract<31:0>(v7516))
  t332 = (v7766 | extract<31:0>(v7717))
  t333 = (v7774 + v7608)
  t334 = extract<31:0>(v7616)
  t335 = (v7791 + v7668)
  t336 = (v7800 - v7782)
  t337 = extract<63:56>(v7899)
  t338 = extract<55:48>(v7899)
  t339 = extract<47:40>(v7899)
  t340 = extract<39:32>(v7899)
  t341 = extract<31:24>(v7899)
  t342 = extract<23:16>(v7899)
  t343 = extract<15:8>(v7899)
  t344 = extract<63:56>(v8191)
  t345 = extract<55:48>(v8191)
  t346 = extract<47:40>(v8191)
  t347 = extract<39:32>(v8191)
  t348 = extract<31:24>(v8191)
  t349 = extract<23:16>(v8191)
  t350 = extract<15:8>(v8191)
  t351 = extract<63:56>(v8585)
  t352 = extract<55:48>(v8585)
  t353 = extract<47:40>(v8585)
  t354 = extract<39:32>(v8585)
  t355 = extract<31:24>(v8585)
  t356 = extract<23:16>(v8585)
  t357 = extract<15:8>(v8585)
  t358 = extract<63:56>(v8593)
  t359 = extract<55:48>(v8593)
  t360 = extract<47:40>(v8593)
  t361 = extract<39:32>(v8593)
  t362 = extract<31:24>(v8593)
  t363 = extract<23:16>(v8593)
  t364 = extract<15:8>(v8593)
  t365 = extract<63:56>(v8625)
  t366 = extract<55:48>(v8625)
  t367 = extract<47:40>(v8625)
  t368 = extract<39:32>(v8625)
  t369 = extract<31:24>(v8625)
  t370 = extract<23:16>(v8625)
  t371 = extract<15:8>(v8625)
  t372 = extract<63:56>(v8623)
  t373 = extract<55:48>(v8623)
  t374 = extract<47:40>(v8623)
  t375 = extract<39:32>(v8623)
  t376 = extract<31:24>(v8623)
  t377 = extract<23:16>(v8623)
  t378 = extract<15:8>(v8623)
  t379 = extract<7:0>(v8771)
  t380 = (0x2 * extract<7:0>(v8771))
  t381 = (0x3 * extract<7:0>(v8771))
  t382 = (0x4 * extract<7:0>(v8771))
  t383 = (0x5 * extract<7:0>(v8771))
  t384 = (0x6 * extract<7:0>(v8771))
  t385 = (0x7 * extract<7:0>(v8771))
  t386 = (0x8 * extract<7:0>(v8771))
  t387 = (0x9 * extract<7:0>(v8771))
  t388 = (0xa * extract<7:0>(v8771))
  t389 = (0xb * extract<7:0>(v8771))
  t390 = (0xc * extract<7:0>(v8771))
  t391 = (0xd * extract<7:0>(v8771))
  t392 = (0xe * extract<7:0>(v8771))
  t393 = (0xf * extract<7:0>(v8771))
  t394 = (0x10 * extract<7:0>(v8771))
  t395 = (0x11 * extract<7:0>(v8771))
  t396 = (0x12 * extract<7:0>(v8771))
  t397 = (0x13 * extract<7:0>(v8771))
  t398 = (0x14 * extract<7:0>(v8771))
  t399 = (0x15 * extract<7:0>(v8771))
  t400 = (0x16 * extract<7:0>(v8771))
  t401 = (0x17 * extract<7:0>(v8771))
  t402 = (0x18 * extract<7:0>(v8771))
  t403 = (0x19 * extract<7:0>(v8771))
  t404 = (0x1a * extract<7:0>(v8771))
  t405 = (0x1b * extract<7:0>(v8771))
  t406 = (0x1c * extract<7:0>(v8771))
  t407 = (0x1d * extract<7:0>(v8771))
  t408 = (0x1e * extract<7:0>(v8771))
  t409 = (0x1f * extract<7:0>(v8771))
  t410 = (0x20 * extract<7:0>(v8771))
  t411 = (0x21 * extract<7:0>(v8771))
  t412 = (0x22 * extract<7:0>(v8771))
  t413 = (0x23 * extract<7:0>(v8771))
  t414 = (0x24 * extract<7:0>(v8771))
  t415 = (0x25 * extract<7:0>(v8771))
  t416 = (0x26 * extract<7:0>(v8771))
  t417 = (0x27 * extract<7:0>(v8771))
  t418 = (0x28 * extract<7:0>(v8771))
  t419 = (0x29 * extract<7:0>(v8771))
  t420 = (0x2a * extract<7:0>(v8771))
  t421 = (0x2b * extract<7:0>(v8771))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140228252: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142655f84: mov rbp, rsp
    rbp = v2770;

    // 0x142655f95: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142655f9d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142655fa9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14265603a: mov r11, r12
    r11 = v2973;

    // 0x14265604e: mov r14, rsi
    r14 = v2991;

    // 0x142656051: xor r14, rbx
    r14 = v2993;

    // 0x142656058: mov rcx, r14
    rcx = v3004;

    // 0x14265605f: mov rax, r14
    rax = v3004;

    // 0x142656087: mov rbx, rsi
    rbx = v2991;

    // 0x14265608a: xor rbx, r11
    rbx = v3054;

    // 0x142656091: mov rcx, rbx
    rcx = v3065;

    // 0x142656098: mov rdx, rbx
    rdx = v3065;

    // 0x1426560c3: mov rbx, rsi
    rbx = v2991;

    // 0x1426560cd: xor rbx, rax
    rbx = v3121;

    // 0x1426560d4: mov rcx, rbx
    rcx = v3143;

    // 0x1426560db: mov r14, rbx
    r14 = v3143;

    // 0x142656102: or rcx, r11
    rcx = v3114;

    // 0x142656112: xor rsi, r11
    rsi = v3226;

    // 0x142656119: mov rcx, rsi
    rcx = v3235;

    // 0x142656120: mov r14, rsi
    r14 = v3235;

    // 0x14265614e: sub r9, r8
    r9 = v3303;

    // 0x14265615e: imul r10, rcx
    r10 = v3035;

    // 0x142656162: mov r9, rcx
    r9 = v3296;

    // 0x14265616f: add rdi, r8
    rdi = v3354;

    // 0x142656172: mov r8, qword ptr [rbp - 0x10]
    r8 = v2949;

    // 0x14265617a: add rdi, rax
    rdi = v3362;

    // 0x14265617d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x142656184: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14265618e: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x142656196: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x14265619e: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1426561ac: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x1426561b3: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x1426561be: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1426561cc: mov eax, dword ptr [rdx + 0x120]
    rax = t1;

    // 0x1426561d9: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x1426561e4: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x142656211: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2861;

    // 0x142656242: mov r11, qword ptr [rbp - 8]
    r11 = v2846;

    // 0x14265624d: sub rdx, rax
    rdx = v3583;

    // 0x142656261: imul rsi, r9
    rsi = v3569;

    // 0x142656268: mov rdx, r10
    rdx = v3523;

    // 0x14265626e: add rdx, rax
    rdx = v3634;

    // 0x142656275: mov r10, r8
    r10 = v3370;

    // 0x142656278: add rdx, rdi
    rdx = v3642;

    // 0x1426562c0: mov r11, rsi
    r11 = v3732;

    // 0x1426562c7: add r8, rax
    r8 = v3677;

    // 0x142656320: sub rdx, rax
    rdx = v3842;

    // 0x142656330: imul rdi, r9
    rdi = v3830;

    // 0x14265633a: add r8, rax
    r8 = v3880;

    // 0x142656341: add r8, rsi
    r8 = v3888;

    // 0x142656350: mov r12, qword ptr [rbp - 0x80]
    r12 = v2805;

    // 0x142656354: mov r10, r12
    r10 = v3921;

    // 0x14265635a: mov rbx, r12
    rbx = v3921;

    // 0x14265636b: mov r9, r11
    r9 = v3948;

    // 0x142656379: add r9, r8
    r9 = v3961;

    // 0x142656383: mov rdx, rcx
    rdx = v3973;

    // 0x14265638a: add rdx, r9
    rdx = v3965;

    // 0x1426563aa: add r14, r14
    r14 = v4012;

    // 0x1426563b7: add rdx, rdi
    rdx = v4027;

    // 0x1426563ba: mov rax, rdx
    rax = v4029;

    // 0x1426563bd: sub rdx, r14
    rdx = v4029;

    // 0x1426563d4: mov rbx, r12
    rbx = v3921;

    // 0x14265640b: mov r11, rsi
    r11 = v4003;

    // 0x14265645c: mov rcx, r12
    rcx = v3921;

    // 0x142656462: mov rax, r12
    rax = v3921;

    // 0x142656473: mov r10, r8
    r10 = v4321;

    // 0x142656481: add r10, r13
    r10 = v4334;

    // 0x14265648b: mov rdx, r9
    rdx = v4346;

    // 0x142656492: add rdx, r10
    rdx = v4338;

    // 0x1426564af: mov rdi, rdx
    rdi = v4359;

    // 0x1426564b5: add rdx, rsi
    rdx = v4383;

    // 0x1426564b8: add rdi, rdi
    rdi = v4387;

    // 0x1426564bb: mov r14, rdx
    r14 = v4394;

    // 0x1426564be: sub rdx, rdi
    rdx = v4394;

    // 0x1426564d1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2803;

    // 0x1426564f2: mov r15, r14
    r15 = v4422;

    // 0x14265651c: mov rax, r12
    rax = v3921;

    // 0x14265651f: mov r14, r12
    r14 = v3921;

    // 0x142656532: mov r8, rbx
    r8 = v4376;

    // 0x142656589: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2818;

    // 0x14265659a: sub rdi, rsi
    rdi = v4730;

    // 0x1426565a2: sub rax, rsi
    rax = v4722;

    // 0x1426565a5: sub rax, rdi
    rax = v4750;

    // 0x1426565b5: add rsi, qword ptr [rbp - 0x18]
    rsi = v4438;

    // 0x1426565b9: add rsi, rdi
    rsi = v4776;

    // 0x1426565ce: add rax, rcx
    rax = v4794;

    // 0x1426565e2: mov r12, qword ptr [rbp - 0x78]
    r12 = v3508;

    // 0x1426565e6: mov rdi, r12
    rdi = v4827;

    // 0x1426565e9: xor rdi, rsi
    rdi = v4825;

    // 0x1426565f0: mov rcx, rdi
    rcx = v4838;

    // 0x1426565f7: mov rax, rdi
    rax = v4838;

    // 0x14265660b: mov r9, r12
    r9 = v4827;

    // 0x14265660e: xor r9, r8
    r9 = v4867;

    // 0x142656615: mov rcx, r9
    rcx = v4878;

    // 0x14265661c: mov rdx, r9
    rdx = v4878;

    // 0x14265664e: mov rdi, r12
    rdi = v4827;

    // 0x142656651: xor rdi, rax
    rdi = v4946;

    // 0x142656658: mov rcx, rdi
    rcx = v4957;

    // 0x14265665f: mov r8, rdi
    r8 = v4957;

    // 0x14265668a: mov r8, r12
    r8 = v4827;

    // 0x14265668d: xor r8, rax
    r8 = v5013;

    // 0x142656694: mov rcx, r8
    rcx = v5024;

    // 0x14265669b: mov r9, r8
    r9 = v5024;

    // 0x1426566ce: mov r8, r12
    r8 = v4827;

    // 0x1426566d1: xor r8, rdi
    r8 = v5096;

    // 0x1426566d8: mov rcx, r8
    rcx = v5107;

    // 0x1426566df: mov r9, r8
    r9 = v5107;

    // 0x14265670a: mov rbx, rcx
    rbx = v5168;

    // 0x14265671b: mov rdi, r14
    rdi = v4539;

    // 0x14265671e: xor rdi, rax
    rdi = v5188;

    // 0x142656725: mov rcx, rdi
    rcx = v5199;

    // 0x14265672c: mov rdx, rdi
    rdx = v5199;

    // 0x142656740: mov r9, r14
    r9 = v4539;

    // 0x142656743: xor r9, r8
    r9 = v5228;

    // 0x14265674a: mov rcx, r9
    rcx = v5239;

    // 0x142656751: mov r10, r9
    r10 = v5239;

    // 0x142656783: mov r8, r14
    r8 = v4539;

    // 0x142656786: xor r8, rdi
    r8 = v5306;

    // 0x14265678d: mov rcx, r8
    rcx = v5317;

    // 0x142656794: mov r9, r8
    r9 = v5317;

    // 0x1426567bc: mov r11, qword ptr [rbp - 8]
    r11 = v2846;

    // 0x1426567d4: sub rdi, rsi
    rdi = v5399;

    // 0x1426567eb: mov r9, r14
    r9 = v4539;

    // 0x1426567ee: xor r9, r8
    r9 = v5422;

    // 0x1426567f5: mov rcx, r9
    rcx = v5433;

    // 0x1426567fc: mov r10, r9
    r10 = v5433;

    // 0x142656825: mov r10, rcx
    r10 = v5504;

    // 0x142656832: xor r14, rax
    r14 = v5508;

    // 0x142656839: mov rcx, r14
    rcx = v5517;

    // 0x142656840: mov r9, r14
    r9 = v5517;

    // 0x14265685f: add rdi, rsi
    rdi = v5373;

    // 0x142656862: sub r9, rdi
    r9 = v5577;

    // 0x142656876: add rdx, rdi
    rdx = v5584;

    // 0x142656883: mov r13, qword ptr [rbp - 0x20]
    r13 = v3480;

    // 0x142656887: mov rax, r13
    rax = v5624;

    // 0x14265688a: xor rax, rdi
    rax = t2;

    // 0x14265688d: imul rax, rdi
    rax = t3;

    // 0x142656891: mov rcx, rax
    rcx = v5635;

    // 0x142656894: shr rcx, 0x3c
    rcx = t4;

    // 0x142656898: mov rsi, rax
    rsi = v5635;

    // 0x14265689b: shr rsi, 0x20
    rsi = t5;

    // 0x14265689f: shr rsi, cl
    rsi = t6;

    // 0x1426568a2: xor rsi, rax
    rsi = t7;

    // 0x1426568af: mov r9, r13
    r9 = v5624;

    // 0x1426568b2: xor r9, r8
    r9 = t8;

    // 0x1426568b5: imul r9, r8
    r9 = t9;

    // 0x1426568b9: mov rcx, r9
    rcx = v5682;

    // 0x1426568bc: shr rcx, 0x3c
    rcx = t10;

    // 0x1426568c0: mov rax, r9
    rax = v5682;

    // 0x1426568c3: shr rax, 0x20
    rax = t11;

    // 0x1426568c7: shr rax, cl
    rax = t12;

    // 0x1426568ca: imul rsi, rdi
    rsi = t13;

    // 0x1426568ce: xor rax, r9
    rax = t14;

    // 0x1426568d1: imul rax, r8
    rax = t15;

    // 0x1426568d5: xor rsi, rax
    rsi = t16;

    // 0x1426568e2: mov r8, r13
    r8 = v5624;

    // 0x1426568e5: xor r8, rdi
    r8 = t17;

    // 0x1426568e8: imul r8, rdi
    r8 = t18;

    // 0x1426568ec: mov rcx, r8
    rcx = v5744;

    // 0x1426568ef: shr rcx, 0x3c
    rcx = t19;

    // 0x1426568f3: mov r9, r8
    r9 = v5744;

    // 0x1426568f6: shr r9, 0x20
    r9 = t20;

    // 0x1426568fa: shr r9, cl
    r9 = t21;

    // 0x142656907: xor rcx, rsi
    rcx = t22;

    // 0x14265690a: xor r9, r8
    r9 = t23;

    // 0x14265690d: imul r9, rdi
    r9 = t24;

    // 0x142656911: xor r9, rax
    r9 = t25;

    // 0x14265691e: xor rdi, r9
    rdi = t26;

    // 0x142656921: mov r9, qword ptr [rbp - 0x28]
    r9 = v3732;

    // 0x142656935: sub rsi, rdx
    rsi = v5820;

    // 0x142656944: or rdi, rcx
    rdi = t27;

    // 0x142656947: sete bl
    rbx = t28;

    // 0x142656957: mov r8, r13
    r8 = v5624;

    // 0x14265695a: xor r8, rdi
    r8 = t29;

    // 0x14265695d: imul r8, rdi
    r8 = t30;

    // 0x142656961: mov rcx, r8
    rcx = v5874;

    // 0x142656964: shr rcx, 0x3c
    rcx = t31;

    // 0x142656968: mov r9, r8
    r9 = v5874;

    // 0x14265696b: shr r9, 0x20
    r9 = t32;

    // 0x14265696f: shr r9, cl
    r9 = t33;

    // 0x142656972: xor r9, r8
    r9 = t34;

    // 0x142656975: imul r9, rdi
    r9 = t35;

    // 0x142656979: xor r9, rax
    r9 = t36;

    // 0x142656993: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3656;

    // 0x1426569a0: sete dil
    rdi = t37;

    // 0x1426569a9: mov rbx, rdi
    rbx = v5943;

    // 0x1426569ba: mov r9, r13
    r9 = v5624;

    // 0x1426569bd: xor r9, rdi
    r9 = t38;

    // 0x1426569c0: imul r9, rdi
    r9 = t39;

    // 0x1426569c4: mov rcx, r9
    rcx = v5974;

    // 0x1426569c7: shr rcx, 0x3c
    rcx = t40;

    // 0x1426569cb: mov r8, r9
    r8 = v5974;

    // 0x1426569ce: shr r8, 0x20
    r8 = t41;

    // 0x1426569d2: shr r8, cl
    r8 = t42;

    // 0x1426569d5: xor r8, r9
    r8 = t43;

    // 0x1426569d8: imul r8, rdi
    r8 = t44;

    // 0x1426569dc: xor r8, rax
    r8 = t45;

    // 0x1426569df: sub r8, rdx
    r8 = v6014;

    // 0x1426569e2: sub r8, rsi
    r8 = v6021;

    // 0x1426569ef: mov r10, r11
    r10 = v5935;

    // 0x1426569f2: xor r10, r9
    r10 = v6037;

    // 0x1426569f9: mov rcx, r10
    rcx = v6048;

    // 0x142656a00: mov rdi, r10
    rdi = v6048;

    // 0x142656a14: add rax, r8
    rax = t46;

    // 0x142656a28: mov r9, r11
    r9 = v5935;

    // 0x142656a2b: mov r14, r11
    r14 = v5935;

    // 0x142656a2e: xor r9, r8
    r9 = v6098;

    // 0x142656a35: mov rcx, r9
    rcx = v6111;

    // 0x142656a3c: mov r11, r9
    r11 = v6111;

    // 0x142656a70: mov r9, r14
    r9 = v6102;

    // 0x142656a77: xor r9, r8
    r9 = v6180;

    // 0x142656a7e: mov rcx, r9
    rcx = v6202;

    // 0x142656a85: mov r11, r9
    r11 = v6202;

    // 0x142656ab0: mov r11, r14
    r11 = v6102;

    // 0x142656ab3: xor r11, r8
    r11 = v6258;

    // 0x142656aba: mov rcx, r11
    rcx = v6269;

    // 0x142656ac1: mov r14, r11
    r14 = v6269;

    // 0x142656af9: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2991;

    // 0x142656b00: xor r10, r8
    r10 = v6348;

    // 0x142656b07: mov rcx, r10
    rcx = v6359;

    // 0x142656b0e: mov rdi, r10
    rdi = v6359;

    // 0x142656b18: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2949;

    // 0x142656b1f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3333;

    // 0x142656b3d: add rcx, rdx
    rcx = v5614;

    // 0x142656b40: mov r8, rdi
    r8 = v6428;

    // 0x142656b43: sub r8, rdx
    r8 = v6456;

    // 0x142656b46: sub r8, rsi
    r8 = v6458;

    // 0x142656b49: sub r8, rax
    r8 = v6466;

    // 0x142656b56: sub rax, rcx
    rax = v6482;

    // 0x142656b64: sub r8, rax
    r8 = v6474;

    // 0x142656b74: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3386;

    // 0x142656b7b: add rcx, rax
    rcx = v6525;

    // 0x142656b8f: add rax, rdx
    rax = v6543;

    // 0x142656b99: mov rdi, qword ptr [rbp - 8]
    rdi = v5548;

    // 0x142656b9d: or rdi, qword ptr [rbp - 0xc8]
    rdi = v5381;

    // 0x142656bad: mov r8, qword ptr [rbp - 0x78]
    r8 = v3508;

    // 0x142656bb1: mov rax, r8
    rax = v6600;

    // 0x142656bb7: mov r10, qword ptr [rbp - 0x50]
    r10 = v3399;

    // 0x142656bbb: sub r10, rax
    r10 = v6611;

    // 0x142656bbe: mov r11, qword ptr [rbp - 0x30]
    r11 = v5168;

    // 0x142656bc2: mov rcx, r11
    rcx = v6621;

    // 0x142656bc9: add rax, rcx
    rax = v6625;

    // 0x142656bd9: mov r14, r15
    r14 = v4713;

    // 0x142656bdc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2803;

    // 0x142656be0: sub rsi, rax
    rsi = v6648;

    // 0x142656be6: mov r15, qword ptr [rbp - 0x98]
    r15 = v3453;

    // 0x142656bed: sub r15, rax
    r15 = v6666;

    // 0x142656bf8: sub rsi, r15
    rsi = v6658;

    // 0x142656c08: add rcx, r15
    rcx = v6676;

    // 0x142656c0b: sub r10, rcx
    r10 = v6613;

    // 0x142656c0e: mov rcx, r14
    rcx = v6646;

    // 0x142656c17: mov rsi, r8
    rsi = v6600;

    // 0x142656c1a: mov r14, r8
    r14 = v6600;

    // 0x142656c20: sub rsi, rax
    rsi = v6746;

    // 0x142656c23: sub rsi, r15
    rsi = v6753;

    // 0x142656c26: add r15, rax
    r15 = v6629;

    // 0x142656c29: mov rax, qword ptr [rbp - 0x28]
    rax = v5943;

    // 0x142656c2d: or rax, qword ptr [rbp - 0x18]
    rax = v5830;

    // 0x142656c35: mov r8, rax
    r8 = v6779;

    // 0x142656c3c: sub rsi, rdx
    rsi = v6761;

    // 0x142656c3f: mov rax, r10
    rax = v6717;

    // 0x142656c42: sub rax, rdx
    rax = v6811;

    // 0x142656c45: add r15, rdx
    r15 = v6786;

    // 0x142656c4c: sub rax, rsi
    rax = v6813;

    // 0x142656c4f: add r15, rsi
    r15 = v6829;

    // 0x142656c52: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6399;

    // 0x142656c5a: add r15, rax
    r15 = v6851;

    // 0x142656c5d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3412;

    // 0x142656c61: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3480;

    // 0x142656c65: sub rdx, rsi
    rdx = t47;

    // 0x142656c72: mov rax, qword ptr [rbp - 0x68]
    rax = v2919;

    // 0x142656c78: or rdi, r8
    rdi = v6790;

    // 0x142656c7b: or rdi, r11
    rdi = v6621;

    // 0x142656c8a: add rax, rsi
    rax = v6865;

    // 0x142656c91: mov r12, r14
    r12 = v6744;

    // 0x142656c97: mov r10, qword ptr [rbp - 0x90]
    r10 = v3425;

    // 0x142656c9e: or eax, r10d
    rax = t48;

    // 0x142656ca1: lea esi, [r14 + r10]
    rsi = t49;

    // 0x142656ca8: mov r9d, esi
    r9 = t49;

    // 0x142656cb7: mov ecx, r10d
    rcx = t50;

    // 0x142656cba: and ecx, edi
    rcx = t51;

    // 0x142656cbc: mov edx, esi
    rdx = t49;

    // 0x142656cbe: and edx, edi
    rdx = t52;

    // 0x142656cc3: mov r13, r14
    r13 = v6744;

    // 0x142656cca: mov r11, r10
    r11 = v6973;

    // 0x142656ccd: shr r11, 0x1c
    r11 = t53;

    // 0x142656cd1: mov r8d, r11d
    r8 = t54;

    // 0x142656cd4: and r8d, edi
    r8 = t55;

    // 0x142656cd7: lea eax, [r11 + r13]
    rax = t56;

    // 0x142656cdb: or r11d, r13d
    r11 = t57;

    // 0x142656ceb: seta r14b
    r14 = t58;

    // 0x142656cf9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3900;

    // 0x142656d00: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4806;

    // 0x142656d0b: add eax, ebx
    rax = t56;

    // 0x142656d0d: mov ecx, eax
    rcx = t56;

    // 0x142656d0f: and ecx, edi
    rcx = t59;

    // 0x142656d14: sub eax, r14d
    rax = t60;

    // 0x142656d17: and edi, eax
    rdi = t61;

    // 0x142656d19: shl rax, 0x1c
    rax = t62;

    // 0x142656d1d: or r9, rax
    r9 = v7178;

    // 0x142656d20: mov rdx, r10
    rdx = v6973;

    // 0x142656d23: shr rdx, 0x38
    rdx = t63;

    // 0x142656d27: mov rax, r12
    rax = v6969;

    // 0x142656d30: or sil, dl
    rsi = t64;

    // 0x142656d36: seta r8b
    r8 = t65;

    // 0x142656d50: seta cl
    rcx = t66;

    // 0x142656d53: add r11d, r14d
    r11 = t67;

    // 0x142656d56: neg r11d
    r11 = t68;

    // 0x142656d60: sete dil
    rdi = t69;

    // 0x142656d64: add al, dl
    rax = t64;

    // 0x142656d66: add al, bl
    rax = t64;

    // 0x142656d68: and r14b, dil
    r14 = t70;

    // 0x142656d6b: or r14b, cl
    r14 = t71;

    // 0x142656d6e: add r14b, sil
    r14 = t72;

    // 0x142656d71: sub al, r14b
    rax = t73;

    // 0x142656d7e: and rdi, r9
    rdi = t74;

    // 0x142656d81: movzx eax, al
    rax = t75;

    // 0x142656d84: shl rax, 0x38
    rax = t76;

    // 0x142656d88: or rdi, rax
    rdi = t77;

    // 0x142656d8b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3440;

    // 0x142656d8f: sub rcx, rdi
    rcx = t78;

    // 0x142656d96: mov rax, qword ptr [rbp - 0x10]
    rax = v6914;

    // 0x142656da7: mov r8, r12
    r8 = v6969;

    // 0x142656daf: mov r11d, dword ptr [rbp - 0x58]
    r11 = t49;

    // 0x142656db3: and r11d, ebx
    r11 = t79;

    // 0x142656db6: mov r10, qword ptr [rbp - 0x20]
    r10 = v6995;

    // 0x142656dbd: mov r12, qword ptr [rbp - 0x90]
    r12 = v3425;

    // 0x142656dc4: mov r14, r12
    r14 = v7440;

    // 0x142656dc7: shr r14, 0x1a
    r14 = t80;

    // 0x142656dcb: mov r9, r8
    r9 = v7410;

    // 0x142656dd7: lea esi, [r9 + r14]
    rsi = t81;

    // 0x142656ddb: or r9d, r14d
    r9 = t82;

    // 0x142656de3: mov r13d, r11d
    r13 = t79;

    // 0x142656de6: seta al
    rax = t83;

    // 0x142656dec: mov rdx, r10
    rdx = v7433;

    // 0x142656df2: seta r11b
    r11 = t84;

    // 0x142656df6: add esi, eax
    rsi = t85;

    // 0x142656df8: mov r13d, esi
    r13 = t85;

    // 0x142656dfb: and r13d, ebx
    r13 = t86;

    // 0x142656dfe: sub esi, r9d
    rsi = t87;

    // 0x142656e01: sub esi, r11d
    rsi = t88;

    // 0x142656e04: and ebx, esi
    rbx = t89;

    // 0x142656e06: shl rsi, 0x1a
    rsi = t90;

    // 0x142656e0a: or rdx, rsi
    rdx = v7563;

    // 0x142656e11: mov rsi, r12
    rsi = v7440;

    // 0x142656e14: shr rsi, 0x34
    rsi = t91;

    // 0x142656e18: mov r12, r8
    r12 = v7410;

    // 0x142656e22: or edx, esi
    rdx = t92;

    // 0x142656e24: mov r8, rsi
    r8 = v7590;

    // 0x142656e2c: seta sil
    rsi = t93;

    // 0x142656e30: add r14d, eax
    r14 = t94;

    // 0x142656e3c: sete cl
    rcx = t95;

    // 0x142656e3f: and ecx, eax
    rcx = t96;

    // 0x142656e41: or ecx, esi
    rcx = t97;

    // 0x142656e48: mov r10, qword ptr [rbp - 0x88]
    r10 = v2673;

    // 0x142656e4f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6555;

    // 0x142656e5d: seta al
    rax = t98;

    // 0x142656e60: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6950;

    // 0x142656e68: add r9d, r11d
    r9 = t99;

    // 0x142656e6b: neg r9d
    r9 = t100;

    // 0x142656e77: sete sil
    rsi = t101;

    // 0x142656e7b: and esi, r11d
    rsi = t102;

    // 0x142656e7e: or esi, eax
    rsi = t103;

    // 0x142656e80: add esi, edx
    rsi = t104;

    // 0x142656e82: add r12d, r8d
    r12 = t105;

    // 0x142656e85: add r12d, ecx
    r12 = t106;

    // 0x142656e88: sub r12d, esi
    r12 = t107;

    // 0x142656e95: and rax, qword ptr [rbp - 0x20]
    rax = t108;

    // 0x142656e99: shl r12, 0x34
    r12 = t109;

    // 0x142656e9d: or rax, r12
    rax = t110;

    // 0x142656ea0: sub rax, rdi
    rax = t111;

    // 0x142656ea3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7393;

    // 0x142656ea7: lea rcx, [rsi + rdi]
    rcx = v7363;

    // 0x142656eab: sub rax, rsi
    rax = v7841;

    // 0x142656eae: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7372;

    // 0x142656eb2: sub rdx, rsi
    rdx = v7861;

    // 0x142656eb5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6390;

    // 0x142656ec0: add rcx, rax
    rcx = v7851;

    // 0x142656ec3: sub rdx, rax
    rdx = v7863;

    // 0x142656ec6: mov r15, qword ptr [rbp - 0x38]
    r15 = v6399;

    // 0x142656ece: add rdx, rcx
    rdx = v7877;

    // 0x142656ed8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2805;

    // 0x142656edc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4276;

    // 0x142656ee3: sub rdx, rcx
    rdx = v7920;

    // 0x142656ee6: mov r14, qword ptr [rbp - 8]
    r14 = v6576;

    // 0x142656eee: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4693;

    // 0x142656ef5: sub rsi, rcx
    rsi = v7936;

    // 0x142656ef8: sub rsi, rdx
    rsi = v7938;

    // 0x142656efb: mov r12, qword ptr [rbp - 0x50]
    r12 = v6779;

    // 0x142656f03: add rsi, rdx
    rsi = v7932;

    // 0x142656f06: mov rdx, rsi
    rdx = v7960;

    // 0x142656f17: add rcx, rsi
    rcx = v7960;

    // 0x142656f1a: sub rax, rsi
    rax = v7972;

    // 0x142656f24: add rcx, rdx
    rcx = v8000;

    // 0x142656f27: sub rax, rdx
    rax = v7984;

    // 0x142656f2e: add rax, rcx
    rax = v8004;

    // 0x142656f42: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2991;

    // 0x142656f49: mov rsi, r8
    rsi = v8045;

    // 0x142656f4c: xor rsi, rax
    rsi = v8043;

    // 0x142656f53: mov rcx, rsi
    rcx = v8056;

    // 0x142656f5a: mov rdx, rsi
    rdx = v8056;

    // 0x142656f71: xor r8, rsi
    r8 = v8092;

    // 0x142656f78: mov rcx, r8
    rcx = v8101;

    // 0x142656f7f: mov rdi, r8
    rdi = v8101;

    // 0x142656fb2: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3453;

    // 0x142656fb9: sub rcx, rdx
    rcx = t112;

    // 0x142656fc6: add rax, rcx
    rax = t113;

    // 0x142656fcd: add rax, rdx
    rax = v8167;

    // 0x142656fd7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3493;

    // 0x142656fde: mov r9, qword ptr [rbp - 0x40]
    r9 = v6102;

    // 0x142656fe2: sub rdi, r9
    rdi = v8210;

    // 0x142656fef: mov r8, qword ptr [rbp - 0x30]
    r8 = v5168;

    // 0x142657001: add rcx, rdx
    rcx = v8230;

    // 0x142657004: mov rax, r14
    rax = v7930;

    // 0x14265700b: or rax, r8
    rax = v8224;

    // 0x142657012: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3467;

    // 0x142657019: sub rsi, r9
    rsi = v8257;

    // 0x14265701c: sub rsi, rax
    rsi = v8259;

    // 0x142657023: add rsi, rax
    rsi = v8253;

    // 0x142657026: add r9, rsi
    r9 = v8279;

    // 0x142657029: mov rax, rdi
    rax = v8214;

    // 0x14265702c: sub rax, rsi
    rax = v8295;

    // 0x142657036: add r9, rsi
    r9 = v8313;

    // 0x142657039: sub rax, rsi
    rax = v8297;

    // 0x142657040: add rax, r9
    rax = v8317;

    // 0x142657074: sub rdx, rcx
    rdx = v8226;

    // 0x142657081: add rsi, rdx
    rsi = v8399;

    // 0x142657089: sub rdx, rsi
    rdx = v8391;

    // 0x142657096: add rdi, rdx
    rdi = v8421;

    // 0x14265709e: sub rdx, rdi
    rdx = v8413;

    // 0x1426570ab: add r8, rdx
    r8 = v8443;

    // 0x1426570b2: sub rdx, r8
    rdx = v8435;

    // 0x1426570bf: add r9, rdx
    r9 = v8465;

    // 0x1426570c6: add rax, qword ptr [rbp - 0x70]
    rax = v2803;

    // 0x1426570ca: add rax, rcx
    rax = v8479;

    // 0x1426570cd: add rax, rsi
    rax = v8487;

    // 0x1426570d0: add rax, rdi
    rax = v8495;

    // 0x1426570d3: add rax, r8
    rax = v8503;

    // 0x1426570d6: add rax, r9
    rax = v8511;

    // 0x1426570e9: mov r12, r10
    r12 = v7691;

    // 0x1426570f3: pop rbp
    rbp = v2057;

    // 0x1403ae450: mov rsp, r12
    rsp = v8545;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6855;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7719;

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
    r9 = v7899;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8024;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8191;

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
    rdx = v8337;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8579;

    // 0x14014ff7b: mov rax, rcx
    rax = v8573;

    // 0x14014ff88: mov r10, rsi
    r10 = v8707;

    // 0x14014ff8b: imul r10, r8
    r10 = t114;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8715;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t115;

    // 0x14014ff96: mov rcx, r10
    rcx = v8715;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t116;

    // 0x14014ff9d: shr rbx, cl
    rbx = t117;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8629;

    // 0x14014ffa3: xor rbx, r10
    rbx = t118;

    // 0x14014ffa6: imul rbx, r8
    rbx = t119;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t120;

    // 0x14014ffb1: or rax, r9
    rax = v8603;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t121;

    // 0x14014ffc9: neg rcx
    rcx = t122;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t123;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t124;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t125;

    // 0x14014fff8: imul rdx, rbx
    rdx = t126;

    // 0x140150003: sub r9, rdx
    r9 = t127;

    // 0x140150006: mov rdx, rax
    rdx = v8771;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t128;
    *(uint8_t*)0x7fff001fee4e = t129;
    *(uint8_t*)0x7fff001fee4d = t130;
    *(uint8_t*)0x7fff001fee4c = t131;
    *(uint8_t*)0x7fff001fee4b = t132;
    *(uint8_t*)0x7fff001fee4a = t133;
    *(uint8_t*)0x7fff001fee49 = t134;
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
    *(uint8_t*)0x7fff001fee77 = t135;
    *(uint8_t*)0x7fff001fee76 = t136;
    *(uint8_t*)0x7fff001fee75 = t137;
    *(uint8_t*)0x7fff001fee74 = t138;
    *(uint8_t*)0x7fff001fee73 = t139;
    *(uint8_t*)0x7fff001fee72 = t140;
    *(uint8_t*)0x7fff001fee71 = t141;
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
    *(uint8_t*)0x7fff001fee97 = t142;
    *(uint8_t*)0x7fff001fee96 = t143;
    *(uint8_t*)0x7fff001fee95 = t144;
    *(uint8_t*)0x7fff001fee94 = t145;
    *(uint8_t*)0x7fff001fee93 = t146;
    *(uint8_t*)0x7fff001fee92 = t147;
    *(uint8_t*)0x7fff001fee91 = t148;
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
    *(uint8_t*)0x7fff001feecf = t149;
    *(uint8_t*)0x7fff001feece = t150;
    *(uint8_t*)0x7fff001feecd = t151;
    *(uint8_t*)0x7fff001feecc = t152;
    *(uint8_t*)0x7fff001feecb = t153;
    *(uint8_t*)0x7fff001feeca = t154;
    *(uint8_t*)0x7fff001feec9 = t155;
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
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint8_t*)0x7fff001fef2f = t163;
    *(uint8_t*)0x7fff001fef2e = t164;
    *(uint8_t*)0x7fff001fef2d = t165;
    *(uint8_t*)0x7fff001fef2c = t166;
    *(uint8_t*)0x7fff001fef2b = t167;
    *(uint8_t*)0x7fff001fef2a = t168;
    *(uint8_t*)0x7fff001fef29 = t169;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t170;
    *(uint8_t*)0x7fff001fef3e = t171;
    *(uint8_t*)0x7fff001fef3d = t172;
    *(uint8_t*)0x7fff001fef3c = t173;
    *(uint8_t*)0x7fff001fef3b = t174;
    *(uint8_t*)0x7fff001fef3a = t175;
    *(uint8_t*)0x7fff001fef39 = t176;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t177;
    *(uint8_t*)0x7fff001fef46 = t178;
    *(uint8_t*)0x7fff001fef45 = t179;
    *(uint8_t*)0x7fff001fef44 = t180;
    *(uint8_t*)0x7fff001fef43 = t181;
    *(uint8_t*)0x7fff001fef42 = t182;
    *(uint8_t*)0x7fff001fef41 = t183;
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
    *(uint8_t*)0x7fff001fef67 = t184;
    *(uint8_t*)0x7fff001fef66 = t185;
    *(uint8_t*)0x7fff001fef65 = t186;
    *(uint8_t*)0x7fff001fef64 = t187;
    *(uint8_t*)0x7fff001fef63 = t188;
    *(uint8_t*)0x7fff001fef62 = t189;
    *(uint8_t*)0x7fff001fef61 = t190;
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
    *(uint8_t*)0x7fff001fef97 = t191;
    *(uint8_t*)0x7fff001fef96 = t192;
    *(uint8_t*)0x7fff001fef95 = t193;
    *(uint8_t*)0x7fff001fef94 = t194;
    *(uint8_t*)0x7fff001fef93 = t195;
    *(uint8_t*)0x7fff001fef92 = t196;
    *(uint8_t*)0x7fff001fef91 = t197;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t198;
    *(uint8_t*)0x7fff001fef9e = t199;
    *(uint8_t*)0x7fff001fef9d = t200;
    *(uint8_t*)0x7fff001fef9c = t201;
    *(uint8_t*)0x7fff001fef9b = t202;
    *(uint8_t*)0x7fff001fef9a = t203;
    *(uint8_t*)0x7fff001fef99 = t204;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t205;
    *(uint8_t*)0x7fff001fefb6 = t206;
    *(uint8_t*)0x7fff001fefb5 = t207;
    *(uint8_t*)0x7fff001fefb4 = t208;
    *(uint8_t*)0x7fff001fefb3 = t209;
    *(uint8_t*)0x7fff001fefb2 = t210;
    *(uint8_t*)0x7fff001fefb1 = t211;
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

    // 0x14040dc73: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140228263: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140228274: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142655f83: push rbp
    *(uint8_t*)0x7fff001fee37 = t184;
    *(uint8_t*)0x7fff001fee36 = t185;
    *(uint8_t*)0x7fff001fee35 = t186;
    *(uint8_t*)0x7fff001fee34 = t187;
    *(uint8_t*)0x7fff001fee33 = t188;
    *(uint8_t*)0x7fff001fee32 = t189;
    *(uint8_t*)0x7fff001fee31 = t190;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142655f8e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142655fa5: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x142655fca: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcfd618056d8ebe4a;

    // 0x142655fd0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2846;

    // 0x142655fde: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2861;

    // 0x142656002: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72314ac62688036d;

    // 0x142656009: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2919;

    // 0x142656019: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72314ac62688036e;

    // 0x14265601f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2949;

    // 0x1426560c6: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2991;

    // 0x1426560ef: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x14265613e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656168: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x142656187: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x45;
    *(uint8_t*)0x7fff001fed8e = 0xb2;
    *(uint8_t*)0x7fff001fed8d = 0x86;
    *(uint8_t*)0x7fff001fed8c = 0xe2;
    *(uint8_t*)0x7fff001fed8b = 0x5b;
    *(uint8_t*)0x7fff001fed8a = 0xe9;
    *(uint8_t*)0x7fff001fed89 = 0x6f;
    *(uint64_t*)0x7fff001fed88 = v3386;

    // 0x142656192: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t212;
    *(uint8_t*)0x7fff001fede6 = t213;
    *(uint8_t*)0x7fff001fede5 = t214;
    *(uint8_t*)0x7fff001fede4 = t215;
    *(uint8_t*)0x7fff001fede3 = t216;
    *(uint8_t*)0x7fff001fede2 = t217;
    *(uint8_t*)0x7fff001fede1 = t218;
    *(uint64_t*)0x7fff001fede0 = v3399;

    // 0x14265619a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t219;
    *(uint8_t*)0x7fff001fedde = t220;
    *(uint8_t*)0x7fff001feddd = t221;
    *(uint8_t*)0x7fff001feddc = t222;
    *(uint8_t*)0x7fff001feddb = t223;
    *(uint8_t*)0x7fff001fedda = t224;
    *(uint8_t*)0x7fff001fedd9 = t225;
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x1426561a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t226;
    *(uint8_t*)0x7fff001feda6 = t227;
    *(uint8_t*)0x7fff001feda5 = t228;
    *(uint8_t*)0x7fff001feda4 = t229;
    *(uint8_t*)0x7fff001feda3 = t230;
    *(uint8_t*)0x7fff001feda2 = t231;
    *(uint8_t*)0x7fff001feda1 = t232;
    *(uint64_t*)0x7fff001feda0 = v3425;

    // 0x1426561ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t233;
    *(uint8_t*)0x7fff001fedd6 = t234;
    *(uint8_t*)0x7fff001fedd5 = t235;
    *(uint8_t*)0x7fff001fedd4 = t236;
    *(uint8_t*)0x7fff001fedd3 = t237;
    *(uint8_t*)0x7fff001fedd2 = t238;
    *(uint8_t*)0x7fff001fedd1 = t239;
    *(uint64_t*)0x7fff001fedd0 = v3440;

    // 0x1426561c5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t240;
    *(uint8_t*)0x7fff001fed9e = t241;
    *(uint8_t*)0x7fff001fed9d = t242;
    *(uint8_t*)0x7fff001fed9c = t243;
    *(uint8_t*)0x7fff001fed9b = t244;
    *(uint8_t*)0x7fff001fed9a = t245;
    *(uint8_t*)0x7fff001fed99 = t246;
    *(uint64_t*)0x7fff001fed98 = v3453;

    // 0x1426561cc: mov eax, dword ptr [rdx + 0x120]
    *(bytes<0>*)<sym> = t247;

    // 0x1426561d2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t248;
    *(uint8_t*)0x7fff001fed3e = t249;
    *(uint8_t*)0x7fff001fed3d = t250;
    *(uint8_t*)0x7fff001fed3c = t251;
    *(uint8_t*)0x7fff001fed3b = t188;
    *(uint8_t*)0x7fff001fed3a = t189;
    *(uint8_t*)0x7fff001fed39 = t190;
    *(uint64_t*)0x7fff001fed38 = v3467;

    // 0x1426561e0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t252;
    *(uint8_t*)0x7fff001fee16 = t253;
    *(uint8_t*)0x7fff001fee15 = t254;
    *(uint8_t*)0x7fff001fee14 = t255;
    *(uint8_t*)0x7fff001fee13 = t256;
    *(uint8_t*)0x7fff001fee12 = t257;
    *(uint8_t*)0x7fff001fee11 = t258;
    *(uint64_t*)0x7fff001fee10 = v3480;

    // 0x1426561eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t259;
    *(uint8_t*)0x7fff001fed46 = t260;
    *(uint8_t*)0x7fff001fed45 = t261;
    *(uint8_t*)0x7fff001fed44 = t262;
    *(uint8_t*)0x7fff001fed43 = t263;
    *(uint8_t*)0x7fff001fed42 = t264;
    *(uint8_t*)0x7fff001fed41 = t265;
    *(uint64_t*)0x7fff001fed40 = v3493;

    // 0x142656200: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3508;

    // 0x14265625d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x14265627b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3656;

    // 0x1426562b9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x970bd14d41cb1726;

    // 0x1426562c3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3732;

    // 0x1426562f4: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x3d;
    *(uint8_t*)0x7fff001fed86 = 0xe4;
    *(uint8_t*)0x7fff001fed85 = 0x91;
    *(uint8_t*)0x7fff001fed84 = 0x9e;
    *(uint8_t*)0x7fff001fed83 = 0x84;
    *(uint8_t*)0x7fff001fed82 = 0xf0;
    *(uint8_t*)0x7fff001fed81 = 0x8f;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x142656344: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0x94;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x51;
    *(uint8_t*)0x7fff001fed53 = 0xbf;
    *(uint8_t*)0x7fff001fed52 = 0x45;
    *(uint8_t*)0x7fff001fed51 = 0xcd;
    *(uint64_t*)0x7fff001fed50 = v3900;

    // 0x1426563fa: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4116;

    // 0x142656414: cmp r8, r9
    *(bytes<0>*)<sym> = v3961;

    // 0x14265641a: cmp rsi, r9
    *(bytes<0>*)<sym> = v4003;

    // 0x142656433: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265643c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656450: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x15;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0xb5;
    *(uint64_t*)0x7fff001fed48 = v4276;

    // 0x1426564d8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4438;

    // 0x1426564fc: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265653b: cmp r13, r10
    *(bytes<0>*)<sym> = v4334;

    // 0x142656541: cmp rbx, r10
    *(bytes<0>*)<sym> = v4376;

    // 0x14265655d: cmp r15d, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656578: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x95;
    *(uint8_t*)0x7fff001fed5e = 0x37;
    *(uint8_t*)0x7fff001fed5d = 0x66;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint8_t*)0x7fff001fed5b = 0xa7;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xd9;
    *(uint64_t*)0x7fff001fed58 = v4693;

    // 0x1426565d1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4806;

    // 0x1426566fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92705ffeda1a798a;

    // 0x14265670d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5168;

    // 0x1426567c3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5381;

    // 0x14265681f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7db1f97bda7dedde;

    // 0x142656851: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5548;

    // 0x14265693c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5830;

    // 0x142656986: cmp r9, rcx
    *(bytes<0>*)<sym> = t266;

    // 0x1426569ac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5943;

    // 0x142656a73: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6102;

    // 0x142656b26: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6399;

    // 0x142656b35: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xe2;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0xa4;
    *(uint8_t*)0x7fff001fedec = 0xf0;
    *(uint8_t*)0x7fff001fedeb = 0x48;
    *(uint8_t*)0x7fff001fedea = 0x8d;
    *(uint8_t*)0x7fff001fede9 = 0x34;
    *(uint64_t*)0x7fff001fede8 = v6428;

    // 0x142656b5d: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6390;

    // 0x142656b92: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0x7d;
    *(uint8_t*)0x7fff001fed75 = 0x23;
    *(uint8_t*)0x7fff001fed74 = 0xf5;
    *(uint8_t*)0x7fff001fed73 = 0xda;
    *(uint8_t*)0x7fff001fed72 = 0xa7;
    *(uint8_t*)0x7fff001fed71 = 0xbf;
    *(uint64_t*)0x7fff001fed70 = v6555;

    // 0x142656bf4: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6576;

    // 0x142656c38: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6779;

    // 0x142656c7e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6914;

    // 0x142656c8d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t267;
    *(uint8_t*)0x7fff001fedce = t268;
    *(uint8_t*)0x7fff001fedcd = t269;
    *(uint8_t*)0x7fff001fedcc = t270;
    *(uint8_t*)0x7fff001fedcb = t271;
    *(uint8_t*)0x7fff001fedca = t272;
    *(uint8_t*)0x7fff001fedc9 = t273;
    *(uint64_t*)0x7fff001fedc8 = v6950;

    // 0x142656c9e: or eax, r10d
    *(bytes<0>*)<sym> = t274;

    // 0x142656ca1: lea esi, [r14 + r10]
    *(bytes<0>*)<sym> = t274;

    // 0x142656ca5: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t275;
    *(uint8_t*)0x7fff001fedda = t276;
    *(uint8_t*)0x7fff001fedd9 = t277;
    *(uint32_t*)0x7fff001fedd8 = v6983;

    // 0x142656cae: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6995;

    // 0x142656cb7: mov ecx, r10d
    *(bytes<0>*)<sym> = t274;

    // 0x142656cba: and ecx, edi
    *(bytes<0>*)<sym> = t278;

    // 0x142656cbe: and edx, edi
    *(bytes<0>*)<sym> = t279;

    // 0x142656cd1: mov r8d, r11d
    *(bytes<0>*)<sym> = t280;

    // 0x142656cd4: and r8d, edi
    *(bytes<0>*)<sym> = t281;

    // 0x142656cd7: lea eax, [r11 + r13]
    *(bytes<0>*)<sym> = t280;

    // 0x142656cdb: or r11d, r13d
    *(bytes<0>*)<sym> = t280;

    // 0x142656ce0: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656ce8: cmp r9d, edx
    *(bytes<0>*)<sym> = t282;

    // 0x142656d07: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7122;

    // 0x142656d0f: and ecx, edi
    *(bytes<0>*)<sym> = t283;

    // 0x142656d14: sub eax, r14d
    *(bytes<0>*)<sym> = t284;

    // 0x142656d17: and edi, eax
    *(bytes<0>*)<sym> = t285;

    // 0x142656d33: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656d3d: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656d4e: cmp edi, ecx
    *(bytes<0>*)<sym> = t286;

    // 0x142656d53: add r11d, r14d
    *(bytes<0>*)<sym> = t287;

    // 0x142656d56: neg r11d
    *(bytes<0>*)<sym> = t288;

    // 0x142656d59: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t289;

    // 0x142656d81: movzx eax, al
    *(bytes<0>*)<sym> = t290;
    *(bytes<0>*)<sym> = t291;

    // 0x142656d92: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t292;
    *(uint8_t*)0x7fff001fedd6 = t293;
    *(uint8_t*)0x7fff001fedd5 = t294;
    *(uint8_t*)0x7fff001fedd4 = t295;
    *(uint8_t*)0x7fff001fedd3 = t296;
    *(uint8_t*)0x7fff001fedd2 = t297;
    *(uint8_t*)0x7fff001fedd1 = t298;
    *(uint64_t*)0x7fff001fedd0 = v7372;

    // 0x142656d9e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7393;

    // 0x142656db3: and r11d, ebx
    *(bytes<0>*)<sym> = t299;

    // 0x142656dd7: lea esi, [r9 + r14]
    *(bytes<0>*)<sym> = t300;

    // 0x142656ddb: or r9d, r14d
    *(bytes<0>*)<sym> = t300;

    // 0x142656de0: cmp edx, r11d
    *(bytes<0>*)<sym> = t301;

    // 0x142656def: cmp edx, r13d
    *(bytes<0>*)<sym> = t301;

    // 0x142656df6: add esi, eax
    *(bytes<0>*)<sym> = t302;

    // 0x142656dfb: and r13d, ebx
    *(bytes<0>*)<sym> = t303;

    // 0x142656dfe: sub esi, r9d
    *(bytes<0>*)<sym> = t304;

    // 0x142656e01: sub esi, r11d
    *(bytes<0>*)<sym> = t305;

    // 0x142656e04: and ebx, esi
    *(bytes<0>*)<sym> = t306;

    // 0x142656e0d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t307;
    *(uint8_t*)0x7fff001fee16 = t308;
    *(uint8_t*)0x7fff001fee15 = t309;
    *(uint8_t*)0x7fff001fee14 = t310;
    *(uint8_t*)0x7fff001fee13 = t311;
    *(uint8_t*)0x7fff001fee12 = t312;
    *(uint8_t*)0x7fff001fee11 = t313;
    *(uint64_t*)0x7fff001fee10 = v7570;

    // 0x142656e22: or edx, esi
    *(bytes<0>*)<sym> = t314;

    // 0x142656e29: cmp ecx, r13d
    *(bytes<0>*)<sym> = t315;

    // 0x142656e30: add r14d, eax
    *(bytes<0>*)<sym> = t316;

    // 0x142656e35: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t317;

    // 0x142656e3f: and ecx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x142656e41: or ecx, esi
    *(bytes<0>*)<sym> = t319;

    // 0x142656e45: cmp ebx, r13d
    *(bytes<0>*)<sym> = t320;

    // 0x142656e56: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0x23;
    *(uint8_t*)0x7fff001fee44 = 0xf5;
    *(uint8_t*)0x7fff001fee43 = 0xda;
    *(uint8_t*)0x7fff001fee42 = 0xa7;
    *(uint8_t*)0x7fff001fee41 = 0xbf;
    *(uint64_t*)0x7fff001fee40 = v7693;

    // 0x142656e59: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6855;

    // 0x142656e64: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
    *(uint64_t*)0x7fff001fee70 = v7719;

    // 0x142656e68: add r9d, r11d
    *(bytes<0>*)<sym> = t328;

    // 0x142656e6b: neg r9d
    *(bytes<0>*)<sym> = t329;

    // 0x142656e70: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t330;

    // 0x142656e7b: and esi, r11d
    *(bytes<0>*)<sym> = t331;

    // 0x142656e7e: or esi, eax
    *(bytes<0>*)<sym> = t332;

    // 0x142656e80: add esi, edx
    *(bytes<0>*)<sym> = t333;

    // 0x142656e82: add r12d, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x142656e85: add r12d, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x142656e88: sub r12d, esi
    *(bytes<0>*)<sym> = t336;

    // 0x142656ed1: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v7899;

    // 0x142656f31: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8024;

    // 0x142656fd0: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
    *(uint64_t*)0x7fff001fef40 = v8191;

    // 0x142657043: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8337;

    // 0x14265705f: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8366;

    // 0x1403ae453: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae458;

    // 0x1403ae460: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae464;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t351;
    *(uint8_t*)0x7fff001feff6 = t352;
    *(uint8_t*)0x7fff001feff5 = t353;
    *(uint8_t*)0x7fff001feff4 = t354;
    *(uint8_t*)0x7fff001feff3 = t355;
    *(uint8_t*)0x7fff001feff2 = t356;
    *(uint8_t*)0x7fff001feff1 = t357;
    *(uint64_t*)0x7fff001feff0 = v8585;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t358;
    *(uint8_t*)0x7fff001fefee = t359;
    *(uint8_t*)0x7fff001fefed = t360;
    *(uint8_t*)0x7fff001fefec = t361;
    *(uint8_t*)0x7fff001fefeb = t362;
    *(uint8_t*)0x7fff001fefea = t363;
    *(uint8_t*)0x7fff001fefe9 = t364;
    *(uint64_t*)0x7fff001fefe8 = v8593;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t365;
    *(uint8_t*)0x7fff001fefe6 = t366;
    *(uint8_t*)0x7fff001fefe5 = t367;
    *(uint8_t*)0x7fff001fefe4 = t368;
    *(uint8_t*)0x7fff001fefe3 = t369;
    *(uint8_t*)0x7fff001fefe2 = t370;
    *(uint8_t*)0x7fff001fefe1 = t371;
    *(uint64_t*)0x7fff001fefe0 = v8625;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t372;
    *(uint8_t*)0x7fff001fefde = t373;
    *(uint8_t*)0x7fff001fefdd = t374;
    *(uint8_t*)0x7fff001fefdc = t375;
    *(uint8_t*)0x7fff001fefdb = t376;
    *(uint8_t*)0x7fff001fefda = t377;
    *(uint8_t*)0x7fff001fefd9 = t378;
    *(uint64_t*)0x7fff001fefd8 = v8623;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;
```
