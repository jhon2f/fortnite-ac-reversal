# Devirtualized pseudocode — chain driver_140426465

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140426465` |
| seed | `0x82159e201abc7532` |
| insns_emulated | `3969` |
| expected_insns | `1257` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d46680a7c51d4fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1224 |
| raw mem_writes | 6564 |
| stmts after lifting | 2682 |
| constant-only writes before fold | 1572 |
| constant-only writes after fold  | 1572 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 837 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x8d46680a7c51c0b6
   rcx = 0x0
   rdx = 0x0
   r12 = 0xffffffffffff
   r13 = 0xf29f13429cc82c5e
   rsp = 0x7fff001fef58
   rip = 0x8d46680a7c51d4fe
```

## CSE common sub-expressions

```
    t1 = (v4033 ^ v4029)
    t2 = (v4035 * v4029)
    t3 = (v4046 >> 0x3c)
    t4 = (v4055 >> 0x20)
    t5 = (v4057 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
    t6 = (v4064 ^ v4042)
    t7 = (v4081 * v4029)
    t8 = (v4094 ^ v4092)
    t9 = (v4096 * v4092)
   t10 = (v4107 >> 0x3c)
   t11 = (v4127 >> 0x20)
   t12 = (v4129 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t13 = (v4136 ^ v4103)
   t14 = (v4143 * v4092)
   t15 = (v4088 ^ v4150)
   t16 = concat(0xd5b8899a9c8c57, ((v4198 == 1) ? 0x1 : 0x0))
   t17 = (v4208 ^ v4206)
   t18 = (v4210 * v4206)
   t19 = (v4221 >> 0x3c)
   t20 = (v4230 >> 0x20)
   t21 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t22 = (v4239 ^ v4217)
   t23 = (v4246 * v4206)
   t24 = (v4253 ^ v4150)
   t25 = concat(0x0, ((v4283 == 1) ? 0x1 : 0x0))
   t26 = (v4293 ^ v4291)
   t27 = (v4295 * v4291)
   t28 = (v4306 >> 0x3c)
   t29 = (v4315 >> 0x20)
   t30 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t31 = (v4324 ^ v4302)
   t32 = (v4331 * v4291)
   t33 = zext<?>(v4342)
   t34 = concat(extract<63:8>(v4343), (((v4283 == 1) ? 0x1 : 0x0) & ((v4198 == 1) ? 0x1 : 0x0)))
   t35 = (v4338 ^ v4150)
   t36 = concat(0x0, ((v4367 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4381)
   t38 = zext<?>(v4384)
   t39 = (v4392 * v4073)
   t40 = (v4400 + v4394)
   t41 = (v4408 - v4169)
   t42 = (v4424 + v4416)
   t43 = (v5514 ^ v5512)
   t44 = (v5516 * v5512)
   t45 = (v5527 >> 0x3c)
   t46 = (v5536 >> 0x20)
   t47 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t48 = (v5545 ^ v5523)
   t49 = (v5552 * v5512)
   t50 = (v5559 ^ v4150)
   t51 = (v5578 + v5570)
   t52 = (v5580 - v5211)
   t53 = (v5682 ^ v5678)
   t54 = (v5684 * v5678)
   t55 = (v5695 >> 0x3c)
   t56 = (v5704 >> 0x20)
   t57 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
   t58 = (v5722 ^ v5720)
   t59 = (v5724 * v5720)
   t60 = (v5735 >> 0x3c)
   t61 = (v5744 >> 0x20)
   t62 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
   t63 = (v5713 ^ v5691)
   t64 = (v5760 * v5678)
   t65 = (v5753 ^ v5731)
   t66 = (v5771 * v5720)
   t67 = (v5767 ^ v5778)
   t68 = concat(0x0, ((v5825 == 0) ? 0x1 : 0x0))
   t69 = (v5835 ^ v5833)
   t70 = (v5839 * v5833)
   t71 = (v5850 >> 0x3c)
   t72 = (v5859 >> 0x20)
   t73 = (v5861 >> (zext<64>(extract<7:0>(v5852)) & 0x3f))
   t74 = (v5868 ^ v5846)
   t75 = (v5875 * v5833)
   t76 = (v5882 ^ v5778)
   t77 = concat(extract<63:8>(v5810), ((v5901 == 0) ? 0x1 : 0x0))
   t78 = (v5837 ^ v5909)
   t79 = (v5911 * v5909)
   t80 = (v5922 >> 0x3c)
   t81 = (v5931 >> 0x20)
   t82 = (v5933 >> (zext<64>(extract<7:0>(v5924)) & 0x3f))
   t83 = (v5940 ^ v5918)
   t84 = (v5947 * v5909)
   t85 = (v5954 ^ v5778)
   t86 = concat(extract<63:8>(v5810), (((v5901 == 0) ? 0x1 : 0x0) | ((v5825 == 0) ? 0x1 : 0x0)))
   t87 = concat(0x720eb8673452b0, ((v5980 == 0) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v5810), ((((v5901 == 0) ? 0x1 : 0x0) | ((v5825 == 0) ? 0x1 : 0x0)) | ((v5980 == 0) ? 0x1 : 0x0)))
   t89 = zext<?>(v6018)
   t90 = zext<?>(v6327)
   t91 = zext<?>(v6330)
   t92 = zext<?>(v6338)
   t93 = zext<?>(v6341)
   t94 = zext<?>(v6349)
   t95 = zext<?>(v6358)
   t96 = zext<?>(v6361)
   t97 = zext<?>(v6369)
   t98 = zext<?>(v6378)
   t99 = zext<?>(v6387)
  t100 = zext<?>(v6396)
  t101 = (v6404 >> 0x1e)
  t102 = zext<?>(v6413)
  t103 = zext<?>(v6416)
  t104 = (v6424 >> 0x1d)
  t105 = zext<?>(v6435)
  t106 = concat(0x0, (((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6468)
  t108 = zext<?>(v6479)
  t109 = zext<?>(v6488)
  t110 = (v6489 << 0x1e)
  t111 = (v6397 | v6499)
  t112 = zext<?>(v6513)
  t113 = zext<?>(v6521)
  t114 = (v6531 >> 0x3c)
  t115 = (v6529 >> 0x3b)
  t116 = concat(extract<63:8>(v6540), (extract<7:0>(v6540) & 0x3))
  t117 = zext<?>(v6554)
  t118 = zext<?>(v6563)
  t119 = concat(extract<63:8>(v6564), ((v6577 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6577 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v6564), (((~(v6590) & ~(v6594)) == 1) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v6564), ((((~(v6590) & ~(v6594)) == 1) ? 0x1 : 0x0) | ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6577 == 1) ? 0x1 : 0x0))))
  t123 = concat(extract<63:8>(v6564), (((((~(v6590) & ~(v6594)) == 1) ? 0x1 : 0x0) | ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6577 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6540) & 0x3)))
  t124 = concat(extract<63:8>(v6533), (extract<7:0>(v6533) + zext<?>(v6615)))
  t125 = (v6629 & v6506)
  t126 = concat(extract<63:8>(v6533), ((extract<7:0>(v6533) + zext<?>(v6615)) - (((((~(v6590) & ~(v6594)) == 1) ? 0x1 : 0x0) | ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6577 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6540) & 0x3))))
  t127 = concat(extract<63:8>(v6533), (((extract<7:0>(v6533) + zext<?>(v6615)) - (((((~(v6590) & ~(v6594)) == 1) ? 0x1 : 0x0) | ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6577 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6540) & 0x3))) + 0x1))
  t128 = zext<?>(v6654)
  t129 = (v6655 << 0x3c)
  t130 = (v6666 + v6657)
  t131 = -(v6866)
  t132 = (v6880 * v6866)
  t133 = (v6882 - v6876)
  t134 = (v6898 + v6866)
  t135 = -(v6898)
  t136 = (v7618 - v3446)
  t137 = (v7630 + v7611)
  t138 = (v7884 - v7847)
  t139 = (v7983 * v7979)
  t140 = (v7995 * v7991)
  t141 = (v7991 * v8001)
  t142 = (v8003 + v7985)
  t143 = (v8024 * v7981)
  t144 = (v8017 + v8026)
  t145 = (v8038 + v8030)
  t146 = (v7981 * v8001)
  t147 = (v8040 + v7997)
  t148 = (v8080 + v8072)
  t149 = (v8102 + v8026)
  t150 = (v8213 + v8132)
  t151 = (v8299 + v8132)
  t152 = (v8341 + v8333)
  t153 = zext<?>(v8434)
  t154 = concat(extract<63:8>(v8435), (((v4367 == 1) ? 0x1 : 0x0) & ((v4198 == 1) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v8435), ((((v4367 == 1) ? 0x1 : 0x0) & ((v4198 == 1) ? 0x1 : 0x0)) & ((v4283 == 1) ? 0x1 : 0x0)))
  t156 = zext<?>(v8466)
  t157 = concat(0x0, ((v5980 == 0) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v5980 == 0) ? 0x1 : 0x0) | ((v5825 == 0) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v5980 == 0) ? 0x1 : 0x0) | ((v5825 == 0) ? 0x1 : 0x0)) | ((v5901 == 0) ? 0x1 : 0x0)))
  t160 = zext<?>(v8575)
  t161 = (v8647 & v8649)
  t162 = (v8651 + v8651)
  t163 = (v8666 + v8649)
  t164 = (v8668 - v8658)
  t165 = (v8688 & v8686)
  t166 = (v8676 & v8686)
  t167 = (v8704 >> 0x27)
  t168 = (v8649 >> 0x26)
  t169 = zext<?>(v8720)
  t170 = zext<?>(v8736)
  t171 = (v8678 & v8686)
  t172 = zext<?>(v8760)
  t173 = zext<?>(v8769)
  t174 = (v8770 << 0x27)
  t175 = (v8778 | v8745)
  t176 = (v8792 - v8785)
  t177 = (v8816 - v8808)
  t178 = -(v8808)
  t179 = (v9323 * v9453)
  t180 = (v9459 >> 0x20)
  t181 = (v9468 >> 0x3c)
  t182 = (v9461 >> (zext<64>(extract<7:0>(v9470)) & 0x3f))
  t183 = (v9477 ^ v9455)
  t184 = (v9484 * v9453)
  t185 = (v9491 ^ v9449)
  t186 = (v9504 * v9495)
  t187 = (v9510 ^ v9506)
  t188 = (v9535 * v9495)
  t189 = -(v9537)
  t190 = (v9553 * v9495)
  t191 = -(v9555)
  t192 = (v9571 * v9495)
  t193 = (v9577 ^ v9449)
  t194 = (v9579 ^ v9573)
  t195 = (v9531 * v9495)
  t196 = (v9613 - v9609)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v3433)
  t282 = extract<55:48>(v3433)
  t283 = extract<47:40>(v3433)
  t284 = extract<39:32>(v3433)
  t285 = extract<31:24>(v3433)
  t286 = extract<23:16>(v3433)
  t287 = extract<15:8>(v3433)
  t288 = extract<63:56>(v3446)
  t289 = extract<55:48>(v3446)
  t290 = extract<47:40>(v3446)
  t291 = extract<39:32>(v3446)
  t292 = extract<31:24>(v3446)
  t293 = extract<23:16>(v3446)
  t294 = extract<15:8>(v3446)
  t295 = extract<63:56>(v3459)
  t296 = extract<55:48>(v3459)
  t297 = extract<47:40>(v3459)
  t298 = extract<39:32>(v3459)
  t299 = extract<31:24>(v3459)
  t300 = extract<23:16>(v3459)
  t301 = extract<15:8>(v3459)
  t302 = extract<63:56>(v3472)
  t303 = extract<55:48>(v3472)
  t304 = extract<47:40>(v3472)
  t305 = extract<39:32>(v3472)
  t306 = extract<31:24>(v3472)
  t307 = extract<23:16>(v3472)
  t308 = extract<15:8>(v3472)
  t309 = extract<63:56>(v3498)
  t310 = extract<55:48>(v3498)
  t311 = extract<47:40>(v3498)
  t312 = extract<39:32>(v3498)
  t313 = extract<31:24>(v3498)
  t314 = extract<23:16>(v3498)
  t315 = extract<15:8>(v3498)
  t316 = extract<63:56>(v3511)
  t317 = extract<55:48>(v3511)
  t318 = extract<47:40>(v3511)
  t319 = extract<39:32>(v3511)
  t320 = extract<31:24>(v3511)
  t321 = extract<23:16>(v3511)
  t322 = extract<15:8>(v3511)
  t323 = extract<63:56>(v3524)
  t324 = extract<55:48>(v3524)
  t325 = extract<47:40>(v3524)
  t326 = extract<39:32>(v3524)
  t327 = extract<31:24>(v3524)
  t328 = extract<23:16>(v3524)
  t329 = extract<15:8>(v3524)
  t330 = extract<63:56>(v3563)
  t331 = extract<55:48>(v3563)
  t332 = extract<47:40>(v3563)
  t333 = extract<39:32>(v3563)
  t334 = extract<31:24>(v3563)
  t335 = extract<23:16>(v3563)
  t336 = extract<15:8>(v3563)
  t337 = (v4183 - v4190)
  t338 = ((v4198 == 1) ? 0x1 : 0x0)
  t339 = extract<63:56>(v4150)
  t340 = extract<55:48>(v4150)
  t341 = extract<47:40>(v4150)
  t342 = extract<39:32>(v4150)
  t343 = extract<31:24>(v4150)
  t344 = extract<23:16>(v4150)
  t345 = extract<15:8>(v4150)
  t346 = (v4257 - v4275)
  t347 = extract<31:0>(v4285)
  t348 = (v4352 - v4359)
  t349 = ((v4367 == 1) ? 0x1 : 0x0)
  t350 = extract<31:0>(v4371)
  t351 = (((v4283 == 1) ? 0x1 : 0x0) & ((v4198 == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v4380)
  t353 = (v4381 & extract<31:0>(v4371))
  t354 = extract<63:56>(v5580)
  t355 = extract<55:48>(v5580)
  t356 = extract<47:40>(v5580)
  t357 = extract<39:32>(v5580)
  t358 = extract<31:24>(v5580)
  t359 = extract<23:16>(v5580)
  t360 = extract<15:8>(v5580)
  t361 = (v5810 - v5817)
  t362 = ((v5825 == 0) ? 0x1 : 0x0)
  t363 = (v5886 - v5893)
  t364 = ((v5901 == 0) ? 0x1 : 0x0)
  t365 = (v5958 - v5972)
  t366 = ((v5980 == 0) ? 0x1 : 0x0)
  t367 = ((((v5901 == 0) ? 0x1 : 0x0) | ((v5825 == 0) ? 0x1 : 0x0)) | ((v5980 == 0) ? 0x1 : 0x0))
  t368 = zext<?>(v6017)
  t369 = extract<31:0>(v6325)
  t370 = (v6327 & 0x3fffffff)
  t371 = (v6338 & 0x7c05f1e)
  t372 = (v6341 + v6341)
  t373 = extract<31:0>((0x27c05f1e + v6325))
  t374 = (v6358 & 0x3fffffff)
  t375 = -(v6349)
  t376 = (v6369 + extract<31:0>(v6325))
  t377 = (v6378 + 0x27c05f1e)
  t378 = (v6387 & 0x3fffffff)
  t379 = extract<31:0>(v6406)
  t380 = (v6413 & 0x3fffffff)
  t381 = (extract<31:0>(v6428) & 0x12b9ae1d)
  t382 = (v6396 - v6361)
  t383 = (v6361 - v6330)
  t384 = ((extract<31:0>(v6406) + 0x295cd70e) + zext<?>(v6462))
  t385 = (v6468 - v6435)
  t386 = (v6479 - extract<31:0>(v6458))
  t387 = (v6488 & 0x3fffffff)
  t388 = (v6468 & 0x3fffffff)
  t389 = (v6435 + extract<31:0>(v6458))
  t390 = -(v6554)
  t391 = (v6563 & 0x3fffffff)
  t392 = (v6513 - v6521)
  t393 = (v6521 - v6416)
  t394 = (((extract<7:0>(v6533) + zext<?>(v6615)) - (((((~(v6590) & ~(v6594)) == 1) ? 0x1 : 0x0) | ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6577 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6540) & 0x3))) + 0x1)
  t395 = zext<?>(v6653)
  t396 = extract<63:56>(v6998)
  t397 = extract<55:48>(v6998)
  t398 = extract<47:40>(v6998)
  t399 = extract<39:32>(v6998)
  t400 = extract<31:24>(v6998)
  t401 = extract<23:16>(v6998)
  t402 = extract<15:8>(v6998)
  t403 = extract<63:56>(v7684)
  t404 = extract<55:48>(v7684)
  t405 = extract<47:40>(v7684)
  t406 = extract<39:32>(v7684)
  t407 = extract<31:24>(v7684)
  t408 = extract<23:16>(v7684)
  t409 = extract<15:8>(v7684)
  t410 = extract<63:56>(v7735)
  t411 = extract<55:48>(v7735)
  t412 = extract<47:40>(v7735)
  t413 = extract<39:32>(v7735)
  t414 = extract<31:24>(v7735)
  t415 = extract<23:16>(v7735)
  t416 = extract<15:8>(v7735)
  t417 = extract<63:56>(v8357)
  t418 = extract<55:48>(v8357)
  t419 = extract<47:40>(v8357)
  t420 = extract<39:32>(v8357)
  t421 = extract<31:24>(v8357)
  t422 = extract<23:16>(v8357)
  t423 = extract<15:8>(v8357)
  t424 = ((((v4367 == 1) ? 0x1 : 0x0) & ((v4198 == 1) ? 0x1 : 0x0)) & ((v4283 == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v8465)
  t426 = ((((v5980 == 0) ? 0x1 : 0x0) | ((v5825 == 0) ? 0x1 : 0x0)) | ((v5901 == 0) ? 0x1 : 0x0))
  t427 = zext<?>(v8574)
  t428 = (extract<31:0>(v8713) & 0x1080a89)
  t429 = (v8697 - v8690)
  t430 = (extract<31:0>(v8706) + zext<?>(v8730))
  t431 = (v8697 - v8745)
  t432 = (v8736 - (v8720 + zext<?>(v8754)))
  t433 = (v8760 + 0x840544)
  t434 = extract<63:56>(v8932)
  t435 = extract<55:48>(v8932)
  t436 = extract<47:40>(v8932)
  t437 = extract<39:32>(v8932)
  t438 = extract<31:24>(v8932)
  t439 = extract<23:16>(v8932)
  t440 = extract<15:8>(v8932)
  t441 = extract<63:56>(v9303)
  t442 = extract<55:48>(v9303)
  t443 = extract<47:40>(v9303)
  t444 = extract<39:32>(v9303)
  t445 = extract<31:24>(v9303)
  t446 = extract<23:16>(v9303)
  t447 = extract<15:8>(v9303)
  t448 = extract<63:56>(v9279)
  t449 = extract<55:48>(v9279)
  t450 = extract<47:40>(v9279)
  t451 = extract<39:32>(v9279)
  t452 = extract<31:24>(v9279)
  t453 = extract<23:16>(v9279)
  t454 = extract<15:8>(v9279)
  t455 = extract<63:56>(v9301)
  t456 = extract<55:48>(v9301)
  t457 = extract<47:40>(v9301)
  t458 = extract<39:32>(v9301)
  t459 = extract<31:24>(v9301)
  t460 = extract<23:16>(v9301)
  t461 = extract<15:8>(v9301)
  t462 = extract<63:56>(v9287)
  t463 = extract<55:48>(v9287)
  t464 = extract<47:40>(v9287)
  t465 = extract<39:32>(v9287)
  t466 = extract<31:24>(v9287)
  t467 = extract<23:16>(v9287)
  t468 = extract<15:8>(v9287)
  t469 = extract<63:56>(v9319)
  t470 = extract<55:48>(v9319)
  t471 = extract<47:40>(v9319)
  t472 = extract<39:32>(v9319)
  t473 = extract<31:24>(v9319)
  t474 = extract<23:16>(v9319)
  t475 = extract<15:8>(v9319)
  t476 = extract<63:56>(v9309)
  t477 = extract<55:48>(v9309)
  t478 = extract<47:40>(v9309)
  t479 = extract<39:32>(v9309)
  t480 = extract<31:24>(v9309)
  t481 = extract<23:16>(v9309)
  t482 = extract<15:8>(v9309)
  t483 = extract<63:56>(v9317)
  t484 = extract<55:48>(v9317)
  t485 = extract<47:40>(v9317)
  t486 = extract<39:32>(v9317)
  t487 = extract<31:24>(v9317)
  t488 = extract<23:16>(v9317)
  t489 = extract<15:8>(v9317)
  t490 = extract<7:0>(v9615)
  t491 = (0x2 * extract<7:0>(v9615))
  t492 = (0x3 * extract<7:0>(v9615))
  t493 = (0x4 * extract<7:0>(v9615))
  t494 = (0x5 * extract<7:0>(v9615))
  t495 = (0x6 * extract<7:0>(v9615))
  t496 = (0x7 * extract<7:0>(v9615))
  t497 = (0x8 * extract<7:0>(v9615))
  t498 = (0x9 * extract<7:0>(v9615))
  t499 = (0xa * extract<7:0>(v9615))
  t500 = (0xb * extract<7:0>(v9615))
  t501 = (0xc * extract<7:0>(v9615))
  t502 = (0xd * extract<7:0>(v9615))
  t503 = (0xe * extract<7:0>(v9615))
  t504 = (0xf * extract<7:0>(v9615))
  t505 = (0x10 * extract<7:0>(v9615))
  t506 = (0x11 * extract<7:0>(v9615))
  t507 = (0x12 * extract<7:0>(v9615))
  t508 = (0x13 * extract<7:0>(v9615))
  t509 = (0x14 * extract<7:0>(v9615))
  t510 = (0x15 * extract<7:0>(v9615))
  t511 = (0x16 * extract<7:0>(v9615))
  t512 = (0x17 * extract<7:0>(v9615))
  t513 = (0x18 * extract<7:0>(v9615))
  t514 = (0x19 * extract<7:0>(v9615))
  t515 = (0x1a * extract<7:0>(v9615))
  t516 = (0x1b * extract<7:0>(v9615))
  t517 = (0x1c * extract<7:0>(v9615))
  t518 = (0x1d * extract<7:0>(v9615))
  t519 = (0x1e * extract<7:0>(v9615))
  t520 = (0x1f * extract<7:0>(v9615))
  t521 = (0x20 * extract<7:0>(v9615))
  t522 = (0x21 * extract<7:0>(v9615))
  t523 = (0x22 * extract<7:0>(v9615))
  t524 = (0x23 * extract<7:0>(v9615))
  t525 = (0x24 * extract<7:0>(v9615))
  t526 = (0x25 * extract<7:0>(v9615))
  t527 = (0x26 * extract<7:0>(v9615))
  t528 = (0x27 * extract<7:0>(v9615))
  t529 = (0x28 * extract<7:0>(v9615))
  t530 = (0x29 * extract<7:0>(v9615))
  t531 = (0x2a * extract<7:0>(v9615))
  t532 = (0x2b * extract<7:0>(v9615))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141407343: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d19f37: mov rbp, rsp
    rbp = v2770;

    // 0x141d19f41: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141d19f49: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141d19f8b: mov r8, rdi
    r8 = v2852;

    // 0x141d19f9f: mov rcx, rdi
    rcx = v2869;

    // 0x141d19fb2: imul rdx, r8
    rdx = v2889;

    // 0x141d19fe6: mov r14, rdx
    r14 = v2957;

    // 0x141d19ff4: mov r15, rcx
    r15 = v2978;

    // 0x141d1a05c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d1a079: mov r11, r13
    r11 = v3131;

    // 0x141d1a07c: xor r11, r10
    r11 = v3133;

    // 0x141d1a083: mov rcx, r11
    rcx = v3144;

    // 0x141d1a08a: mov rdx, r11
    rdx = v3144;

    // 0x141d1a0a1: mov rbx, r13
    rbx = v3131;

    // 0x141d1a0a4: xor rbx, r11
    rbx = v3180;

    // 0x141d1a0ab: mov rcx, rbx
    rcx = v3191;

    // 0x141d1a0b2: mov rsi, rbx
    rsi = v3191;

    // 0x141d1a0f3: mov r10, r13
    r10 = v3131;

    // 0x141d1a0f6: xor r10, rdx
    r10 = v3268;

    // 0x141d1a0fd: mov rcx, r10
    rcx = v3290;

    // 0x141d1a104: mov r11, r10
    r11 = v3290;

    // 0x141d1a10b: shr r11, cl
    r11 = v3305;

    // 0x141d1a14f: xor r13, rdx
    r13 = v3382;

    // 0x141d1a156: mov rcx, r13
    rcx = v3391;

    // 0x141d1a15d: mov r11, r13
    r11 = v3391;

    // 0x141d1a167: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141d1a172: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141d1a17b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141d1a187: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141d1a190: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141d1a19f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141d1a1ae: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141d1a1bd: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141d1a1c9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141d1a1f6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d1a23a: mov r11, qword ptr [rbp - 0x98]
    r11 = v2792;

    // 0x141d1a241: mov rdx, r11
    rdx = v3655;

    // 0x141d1a268: imul r9, r8
    r9 = v3110;

    // 0x141d1a26f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3057;

    // 0x141d1a281: mov rax, qword ptr [rbp - 0x18]
    rax = v2794;

    // 0x141d1a288: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3118;

    // 0x141d1a29f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3081;

    // 0x141d1a2ab: mov r13, rsi
    r13 = v3738;

    // 0x141d1a2d2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2822;

    // 0x141d1a2d9: or rdi, rsi
    rdi = v3793;

    // 0x141d1a2dc: sub rcx, r14
    rcx = v3806;

    // 0x141d1a2f0: mov r9, r10
    r9 = v3755;

    // 0x141d1a2f3: mov rsi, r10
    rsi = v3755;

    // 0x141d1a306: add r14, rdx
    r14 = v3729;

    // 0x141d1a30c: sub rdi, rcx
    rdi = v3874;

    // 0x141d1a31c: imul r10, r8
    r10 = v3858;

    // 0x141d1a326: add r14, rcx
    r14 = v3912;

    // 0x141d1a32d: add r14, rdx
    r14 = v3920;

    // 0x141d1a341: mov rdx, rsi
    rdx = v3846;

    // 0x141d1a369: add r14, rdi
    r14 = v3990;

    // 0x141d1a379: mov r9, rsi
    r9 = v3846;

    // 0x141d1a389: mov r11, qword ptr [rbp - 0x58]
    r11 = v3459;

    // 0x141d1a38d: mov rbx, r11
    rbx = v4031;

    // 0x141d1a390: xor rbx, r10
    rbx = t1;

    // 0x141d1a393: imul rbx, r10
    rbx = t2;

    // 0x141d1a397: mov rcx, rbx
    rcx = v4042;

    // 0x141d1a39a: shr rcx, 0x3c
    rcx = t3;

    // 0x141d1a39e: mov rdi, rbx
    rdi = v4042;

    // 0x141d1a3a1: shr rdi, 0x20
    rdi = t4;

    // 0x141d1a3a5: shr rdi, cl
    rdi = t5;

    // 0x141d1a3b5: xor rdi, rbx
    rdi = t6;

    // 0x141d1a3b8: imul rdi, r10
    rdi = t7;

    // 0x141d1a3c6: mov rbx, r11
    rbx = v4031;

    // 0x141d1a3c9: xor rbx, r9
    rbx = t8;

    // 0x141d1a3cc: imul rbx, r9
    rbx = t9;

    // 0x141d1a3d0: mov rcx, rbx
    rcx = v4103;

    // 0x141d1a3d3: shr rcx, 0x3c
    rcx = t10;

    // 0x141d1a3de: mov rax, rbx
    rax = v4103;

    // 0x141d1a3e1: shr rax, 0x20
    rax = t11;

    // 0x141d1a3e5: shr rax, cl
    rax = t12;

    // 0x141d1a3e8: xor rax, rbx
    rax = t13;

    // 0x141d1a3eb: imul rax, r9
    rax = t14;

    // 0x141d1a402: imul r14, qword ptr [rbp - 0x90]
    r14 = v4002;

    // 0x141d1a40d: mov r12, rcx
    r12 = v4173;

    // 0x141d1a410: xor rdi, rax
    rdi = t15;

    // 0x141d1a420: sete r10b
    r10 = t16;

    // 0x141d1a432: mov r9, r11
    r9 = v4031;

    // 0x141d1a435: xor r9, rdi
    r9 = t17;

    // 0x141d1a438: imul r9, rdi
    r9 = t18;

    // 0x141d1a43c: mov rcx, r9
    rcx = v4217;

    // 0x141d1a43f: shr rcx, 0x3c
    rcx = t19;

    // 0x141d1a443: mov rbx, r9
    rbx = v4217;

    // 0x141d1a446: shr rbx, 0x20
    rbx = t20;

    // 0x141d1a44a: shr rbx, cl
    rbx = t21;

    // 0x141d1a44d: xor rbx, r9
    rbx = t22;

    // 0x141d1a450: imul rbx, rdi
    rbx = t23;

    // 0x141d1a454: xor rbx, rax
    rbx = t24;

    // 0x141d1a468: sete r15b
    r15 = t25;

    // 0x141d1a47a: mov r9, r11
    r9 = v4031;

    // 0x141d1a47d: xor r9, rdi
    r9 = t26;

    // 0x141d1a480: imul r9, rdi
    r9 = t27;

    // 0x141d1a484: mov rcx, r9
    rcx = v4302;

    // 0x141d1a487: shr rcx, 0x3c
    rcx = t28;

    // 0x141d1a48b: mov rbx, r9
    rbx = v4302;

    // 0x141d1a48e: shr rbx, 0x20
    rbx = t29;

    // 0x141d1a492: shr rbx, cl
    rbx = t30;

    // 0x141d1a495: xor rbx, r9
    rbx = t31;

    // 0x141d1a498: imul rbx, rdi
    rbx = t32;

    // 0x141d1a49c: mov ecx, r15d
    rcx = t33;

    // 0x141d1a49f: and cl, r10b
    rcx = t34;

    // 0x141d1a4a2: xor rbx, rax
    rbx = t35;

    // 0x141d1a4b7: sete bl
    rbx = t36;

    // 0x141d1a4c0: movzx edi, cl
    rdi = t37;

    // 0x141d1a4c3: and edi, ebx
    rdi = t38;

    // 0x141d1a4c5: mov rcx, rdi
    rcx = v4385;

    // 0x141d1a4c8: imul rcx, rdx
    rcx = t39;

    // 0x141d1a4cc: mov r10, qword ptr [rbp - 0x10]
    r10 = v3661;

    // 0x141d1a4d3: add r13, rcx
    r13 = t40;

    // 0x141d1a4d6: sub r13, r14
    r13 = t41;

    // 0x141d1a4e3: add rcx, r13
    rcx = t42;

    // 0x141d1a4f0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2794;

    // 0x141d1a507: imul r9, r8
    r9 = v4455;

    // 0x141d1a514: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3793;

    // 0x141d1a51f: add r12, rcx
    r12 = v4181;

    // 0x141d1a529: sub rdx, rcx
    rdx = v4483;

    // 0x141d1a539: mov r10, rax
    r10 = v4526;

    // 0x141d1a556: mov r12, r11
    r12 = v4436;

    // 0x141d1a56d: mov r11, r8
    r11 = v4491;

    // 0x141d1a580: sub rcx, rsi
    rcx = v4589;

    // 0x141d1a597: add rax, rsi
    rax = v4615;

    // 0x141d1a5a7: mov r9, rcx
    r9 = v4633;

    // 0x141d1a5b4: mov r15, qword ptr [rbp - 0x88]
    r15 = v3118;

    // 0x141d1a5bb: mov r8, r15
    r8 = v4645;

    // 0x141d1a5be: xor r8, rsi
    r8 = v4643;

    // 0x141d1a5c5: mov rcx, r8
    rcx = v4656;

    // 0x141d1a5cc: mov rax, r8
    rax = v4656;

    // 0x141d1a5d6: mov r14, qword ptr [rbp - 0x50]
    r14 = v3057;

    // 0x141d1a5de: add r9, rdx
    r9 = v4641;

    // 0x141d1a5f9: mov rsi, r15
    rsi = v4645;

    // 0x141d1a5fc: xor rsi, rdx
    rsi = v4721;

    // 0x141d1a603: mov rcx, rsi
    rcx = v4732;

    // 0x141d1a60a: mov r8, rsi
    r8 = v4732;

    // 0x141d1a628: mov rbx, r15
    rbx = v4645;

    // 0x141d1a62b: xor rbx, r9
    rbx = v4779;

    // 0x141d1a632: mov rcx, rbx
    rcx = v4790;

    // 0x141d1a639: mov rdx, rbx
    rdx = v4790;

    // 0x141d1a664: mov r9, r15
    r9 = v4645;

    // 0x141d1a667: xor r9, r8
    r9 = v4847;

    // 0x141d1a66e: mov rcx, r9
    rcx = v4858;

    // 0x141d1a675: mov rbx, r9
    rbx = v4858;

    // 0x141d1a6c0: mov r8, r15
    r8 = v4645;

    // 0x141d1a6c3: xor r8, rdx
    r8 = v4954;

    // 0x141d1a6ca: mov rcx, r8
    rcx = v4965;

    // 0x141d1a6d1: mov r9, r8
    r9 = v4965;

    // 0x141d1a70a: mov r8, r15
    r8 = v4645;

    // 0x141d1a70d: mov rsi, r15
    rsi = v4645;

    // 0x141d1a710: xor rsi, rax
    rsi = v5042;

    // 0x141d1a717: mov rcx, rsi
    rcx = v5055;

    // 0x141d1a71e: mov r15, rsi
    r15 = v5055;

    // 0x141d1a732: mov r9, r8
    r9 = v5044;

    // 0x141d1a735: mov r10, r8
    r10 = v5044;

    // 0x141d1a738: xor r9, rdx
    r9 = v5084;

    // 0x141d1a73f: mov rcx, r9
    rcx = v5097;

    // 0x141d1a746: mov rbx, r9
    rbx = v5097;

    // 0x141d1a75e: mov rsi, r12
    rsi = v4554;

    // 0x141d1a763: mov rax, qword ptr [rbp - 0x90]
    rax = v2852;

    // 0x141d1a770: mov rdx, r14
    rdx = v5038;

    // 0x141d1a787: sub r8, r14
    r8 = v5193;

    // 0x141d1a791: imul r8, rcx
    r8 = v5203;

    // 0x141d1a79d: mov rax, rdx
    rax = v5174;

    // 0x141d1a7c4: sub rax, r12
    rax = v5226;

    // 0x141d1a805: mov rbx, r10
    rbx = v5088;

    // 0x141d1a808: xor rbx, rdx
    rbx = v5339;

    // 0x141d1a80f: mov rcx, rbx
    rcx = v5350;

    // 0x141d1a816: mov r13, rbx
    r13 = v5350;

    // 0x141d1a847: mov rbx, r10
    rbx = v5088;

    // 0x141d1a84a: xor rbx, rsi
    rbx = v5413;

    // 0x141d1a851: mov rcx, rbx
    rcx = v5424;

    // 0x141d1a858: mov r13, rbx
    r13 = v5424;

    // 0x141d1a88a: or r9d, edi
    r9 = t38;

    // 0x141d1a897: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3459;

    // 0x141d1a89b: xor rdi, rdx
    rdi = t43;

    // 0x141d1a89e: imul rdi, rdx
    rdi = t44;

    // 0x141d1a8a2: mov rcx, rdi
    rcx = v5523;

    // 0x141d1a8a5: shr rcx, 0x3c
    rcx = t45;

    // 0x141d1a8a9: mov rbx, rdi
    rbx = v5523;

    // 0x141d1a8ac: shr rbx, 0x20
    rbx = t46;

    // 0x141d1a8b0: shr rbx, cl
    rbx = t47;

    // 0x141d1a8b3: xor rbx, rdi
    rbx = t48;

    // 0x141d1a8b6: imul rbx, rdx
    rbx = t49;

    // 0x141d1a8ba: xor rbx, qword ptr [rbp - 0x38]
    rbx = t50;

    // 0x141d1a8be: sub rbx, r14
    rbx = v5563;

    // 0x141d1a8cb: add r10, rbx
    r10 = t51;

    // 0x141d1a8dc: sub r10, r8
    r10 = t52;

    // 0x141d1a8df: sub r10, r12
    r10 = v5617;

    // 0x141d1a8e2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5301;

    // 0x141d1a8e6: sub r10, rcx
    r10 = v5625;

    // 0x141d1a8f5: sub rax, rdx
    rax = v5270;

    // 0x141d1a90f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3524;

    // 0x141d1a916: mov rax, r9
    rax = v5680;

    // 0x141d1a919: xor rax, r15
    rax = t53;

    // 0x141d1a91c: imul rax, r15
    rax = t54;

    // 0x141d1a920: mov rcx, rax
    rcx = v5691;

    // 0x141d1a923: shr rcx, 0x3c
    rcx = t55;

    // 0x141d1a927: mov rbx, rax
    rbx = v5691;

    // 0x141d1a92a: shr rbx, 0x20
    rbx = t56;

    // 0x141d1a92e: shr rbx, cl
    rbx = t57;

    // 0x141d1a93b: mov rdx, r9
    rdx = v5680;

    // 0x141d1a93e: xor rdx, rdi
    rdx = t58;

    // 0x141d1a941: imul rdx, rdi
    rdx = t59;

    // 0x141d1a945: mov rcx, rdx
    rcx = v5731;

    // 0x141d1a948: shr rcx, 0x3c
    rcx = t60;

    // 0x141d1a94c: mov rsi, rdx
    rsi = v5731;

    // 0x141d1a94f: shr rsi, 0x20
    rsi = t61;

    // 0x141d1a953: shr rsi, cl
    rsi = t62;

    // 0x141d1a956: xor rbx, rax
    rbx = t63;

    // 0x141d1a959: imul rbx, r15
    rbx = t64;

    // 0x141d1a95d: xor rsi, rdx
    rsi = t65;

    // 0x141d1a960: imul rsi, rdi
    rsi = t66;

    // 0x141d1a964: mov rax, qword ptr [rbp - 0x18]
    rax = v2794;

    // 0x141d1a968: mov r15, qword ptr [rbp - 0x50]
    r15 = v3057;

    // 0x141d1a97a: xor rbx, rsi
    rbx = t67;

    // 0x141d1a98a: setne r11b
    r11 = t68;

    // 0x141d1a99c: mov rdx, r9
    rdx = v5680;

    // 0x141d1a99f: mov rdi, r9
    rdi = v5680;

    // 0x141d1a9a2: xor rdx, rax
    rdx = t69;

    // 0x141d1a9a5: imul rdx, rax
    rdx = t70;

    // 0x141d1a9a9: mov rcx, rdx
    rcx = v5846;

    // 0x141d1a9ac: shr rcx, 0x3c
    rcx = t71;

    // 0x141d1a9b0: mov r9, rdx
    r9 = v5846;

    // 0x141d1a9b3: shr r9, 0x20
    r9 = t72;

    // 0x141d1a9b7: shr r9, cl
    r9 = t73;

    // 0x141d1a9ba: xor r9, rdx
    r9 = t74;

    // 0x141d1a9bd: imul r9, rax
    r9 = t75;

    // 0x141d1a9c1: xor r9, rsi
    r9 = t76;

    // 0x141d1a9d1: setne bl
    rbx = t77;

    // 0x141d1a9e1: xor rdi, rax
    rdi = t78;

    // 0x141d1a9e4: imul rdi, rax
    rdi = t79;

    // 0x141d1a9e8: mov rcx, rdi
    rcx = v5918;

    // 0x141d1a9eb: shr rcx, 0x3c
    rcx = t80;

    // 0x141d1a9ef: mov r9, rdi
    r9 = v5918;

    // 0x141d1a9f2: shr r9, 0x20
    r9 = t81;

    // 0x141d1a9f6: shr r9, cl
    r9 = t82;

    // 0x141d1a9f9: xor r9, rdi
    r9 = t83;

    // 0x141d1a9fc: imul r9, rax
    r9 = t84;

    // 0x141d1aa00: xor r9, rsi
    r9 = t85;

    // 0x141d1aa03: or bl, r11b
    rbx = t86;

    // 0x141d1aa1d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3932;

    // 0x141d1aa25: setne dl
    rdx = t87;

    // 0x141d1aa34: or bl, dl
    rbx = t88;

    // 0x141d1aa36: movzx eax, bl
    rax = t89;

    // 0x141d1aa3b: mov r9, rax
    r9 = v6021;

    // 0x141d1aa4c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3131;

    // 0x141d1aa53: xor rdx, rax
    rdx = v6041;

    // 0x141d1aa5a: mov rcx, rdx
    rcx = v6052;

    // 0x141d1aa61: mov rsi, rdx
    rsi = v6052;

    // 0x141d1aa76: sub rsi, r14
    rsi = v6092;

    // 0x141d1aa8d: sub rax, r12
    rax = v6128;

    // 0x141d1aa90: sub rax, qword ptr [rbp - 0x20]
    rax = v6136;

    // 0x141d1aa94: sub rax, r10
    rax = v6144;

    // 0x141d1aa97: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3420;

    // 0x141d1aa9e: add rcx, r14
    rcx = v6160;

    // 0x141d1aaab: add r8, r12
    r8 = v6181;

    // 0x141d1aaae: add r8, qword ptr [rbp - 0x60]
    r8 = v6189;

    // 0x141d1aab2: sub rax, r13
    rax = v6152;

    // 0x141d1aab5: add r8, r13
    r8 = v6197;

    // 0x141d1aac9: add rcx, rax
    rcx = v6223;

    // 0x141d1aad0: mov rax, qword ptr [rbp - 0x18]
    rax = v2794;

    // 0x141d1aad6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3433;

    // 0x141d1aada: sub rbx, rdi
    rbx = v6258;

    // 0x141d1aadd: mov r15, rdi
    r15 = v5986;

    // 0x141d1aaec: mov rax, r14
    rax = v6283;

    // 0x141d1aaef: or rax, qword ptr [rbp - 0xa0]
    rax = v2822;

    // 0x141d1aaf6: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5244;

    // 0x141d1aafd: or rax, r13
    rax = v6299;

    // 0x141d1ab0d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3472;

    // 0x141d1ab14: mov r8d, r9d
    r8 = t90;

    // 0x141d1ab17: and r8d, esi
    r8 = t91;

    // 0x141d1ab1a: mov ecx, r9d
    rcx = t92;

    // 0x141d1ab1d: and ecx, 0x7c05f1e
    rcx = t93;

    // 0x141d1ab23: add ecx, ecx
    rcx = t94;

    // 0x141d1ab25: lea r11d, [r9 + 0x27c05f1e]
    r11 = t95;

    // 0x141d1ab2c: and r11d, esi
    r11 = t96;

    // 0x141d1ab2f: neg ecx
    rcx = t97;

    // 0x141d1ab31: add ecx, r9d
    rcx = t98;

    // 0x141d1ab34: add ecx, 0x27c05f1e
    rcx = t99;

    // 0x141d1ab3a: and ecx, esi
    rcx = t100;

    // 0x141d1ab3c: mov rdx, r9
    rdx = v6325;

    // 0x141d1ab3f: shr rdx, 0x1e
    rdx = t101;

    // 0x141d1ab43: mov edi, edx
    rdi = t102;

    // 0x141d1ab45: and edi, esi
    rdi = t103;

    // 0x141d1ab47: mov r10, r9
    r10 = v6325;

    // 0x141d1ab4a: mov r12, r9
    r12 = v6325;

    // 0x141d1ab4d: shr r10, 0x1d
    r10 = t104;

    // 0x141d1ab51: and r10d, 0x12b9ae1d
    r10 = t105;

    // 0x141d1ab5e: seta r9b
    r9 = t106;

    // 0x141d1ab65: adc edx, 0x295cd70e
    rdx = t107;

    // 0x141d1ab6b: mov r8d, edx
    r8 = t107;

    // 0x141d1ab6e: sub r8d, r10d
    r8 = t108;

    // 0x141d1ab71: sub r8d, r9d
    r8 = t109;

    // 0x141d1ab74: mov r11d, r8d
    r11 = t109;

    // 0x141d1ab77: shl r8, 0x1e
    r8 = t110;

    // 0x141d1ab7b: or rcx, r8
    rcx = t111;

    // 0x141d1ab7e: and r11d, esi
    r11 = t112;

    // 0x141d1ab81: and edx, esi
    rdx = t113;

    // 0x141d1ab83: mov rsi, r12
    rsi = v6426;

    // 0x141d1ab86: mov r8, r12
    r8 = v6426;

    // 0x141d1ab89: shr r8, 0x3c
    r8 = t114;

    // 0x141d1ab8d: shr rsi, 0x3b
    rsi = t115;

    // 0x141d1ab91: and sil, 3
    rsi = t116;

    // 0x141d1ab95: add r10d, r9d
    r10 = t117;

    // 0x141d1ab98: neg r10d
    r10 = t118;

    // 0x141d1aba2: sete r10b
    r10 = t119;

    // 0x141d1aba6: and r9b, r10b
    r9 = t120;

    // 0x141d1abac: seta r10b
    r10 = t121;

    // 0x141d1abb0: or r10b, r9b
    r10 = t122;

    // 0x141d1abb3: add r10b, sil
    r10 = t123;

    // 0x141d1abb8: adc r8b, 0
    r8 = t124;

    // 0x141d1abc6: and rsi, rcx
    rsi = t125;

    // 0x141d1abc9: sub r8b, r10b
    r8 = t126;

    // 0x141d1abcc: inc r8b
    r8 = t127;

    // 0x141d1abcf: movzx ecx, r8b
    rcx = t128;

    // 0x141d1abd3: shl rcx, 0x3c
    rcx = t129;

    // 0x141d1abdb: sub rsi, rdx
    rsi = v6631;

    // 0x141d1abde: add rsi, rcx
    rsi = t130;

    // 0x141d1abe1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5288;

    // 0x141d1abe9: add rax, rsi
    rax = v6684;

    // 0x141d1abec: mov rcx, rbx
    rcx = v6260;

    // 0x141d1abef: sub rcx, rax
    rcx = v6696;

    // 0x141d1abf2: mov rax, rcx
    rax = v6698;

    // 0x141d1abf5: mov r8, rcx
    r8 = v6698;

    // 0x141d1abf8: mov r10, qword ptr [rbp - 0x30]
    r10 = v5599;

    // 0x141d1ac00: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3511;

    // 0x141d1ac04: sub rcx, rdx
    rcx = v6716;

    // 0x141d1ac07: sub rcx, rax
    rcx = v6718;

    // 0x141d1ac0a: sub rcx, rsi
    rcx = v6726;

    // 0x141d1ac0d: add rsi, rdx
    rsi = v6664;

    // 0x141d1ac10: sub r8, rax
    r8 = v6708;

    // 0x141d1ac13: add rsi, rax
    rsi = v6712;

    // 0x141d1ac1b: sub r8, rcx
    r8 = v6750;

    // 0x141d1ac1e: add rsi, rcx
    rsi = v6766;

    // 0x141d1ac2b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x141d1ac51: mov r11, rdx
    r11 = v6788;

    // 0x141d1ac5a: mov rax, r9
    rax = v6807;

    // 0x141d1ac60: add rsi, r8
    rsi = v6826;

    // 0x141d1ac63: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3446;

    // 0x141d1ac6a: sub rax, r8
    rax = t131;

    // 0x141d1ac6d: imul rax, qword ptr [rbp - 0x10]
    rax = v6868;

    // 0x141d1ac7c: imul r9, r8
    r9 = t132;

    // 0x141d1ac80: sub r9, rax
    r9 = t133;

    // 0x141d1ac87: add r9, rax
    r9 = v6876;

    // 0x141d1ac8a: mov r15, qword ptr [rbp - 0x128]
    r15 = v4156;

    // 0x141d1acad: lea rdx, [r9 + r8]
    rdx = t134;

    // 0x141d1acb1: neg r9
    r9 = t135;

    // 0x141d1acb4: or r10, rdi
    r10 = v6682;

    // 0x141d1acbb: mov rdi, r9
    rdi = v6955;

    // 0x141d1acc9: add rdx, rdi
    rdx = v6953;

    // 0x141d1ad0c: mov r8, rbx
    r8 = v7112;

    // 0x141d1ad0f: xor r8, rdi
    r8 = v7119;

    // 0x141d1ad16: mov rcx, r8
    rcx = v7130;

    // 0x141d1ad1d: mov rax, r8
    rax = v7130;

    // 0x141d1ad27: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4497;

    // 0x141d1ad2e: mov r10, qword ptr [rbp - 0x118]
    r10 = v4691;

    // 0x141d1ad35: mov r11, qword ptr [rbp - 0x110]
    r11 = v4923;

    // 0x141d1ad51: mov r12, rbx
    r12 = v7112;

    // 0x141d1ad54: xor r12, r8
    r12 = v7187;

    // 0x141d1ad5b: mov rcx, r12
    rcx = v7198;

    // 0x141d1ad62: mov rdi, r12
    rdi = v7198;

    // 0x141d1ad8d: mov r11, rbx
    r11 = v7112;

    // 0x141d1ad90: xor r11, r12
    r11 = v7254;

    // 0x141d1ad97: mov rcx, r11
    rcx = v7265;

    // 0x141d1ad9e: mov rax, r11
    rax = v7265;

    // 0x141d1adbc: mov r10, rbx
    r10 = v7112;

    // 0x141d1adbf: xor r10, r11
    r10 = v7312;

    // 0x141d1adc6: mov rcx, r10
    rcx = v7323;

    // 0x141d1adcd: mov r12, r10
    r12 = v7323;

    // 0x141d1ae37: mov r8, r15
    r8 = v6906;

    // 0x141d1ae63: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x141d1ae6a: mov rax, qword ptr [rbp - 0x20]
    rax = v6235;

    // 0x141d1ae85: mov rax, r9
    rax = v6955;

    // 0x141d1ae88: sub rax, qword ptr [rbp - 0xd8]
    rax = t136;

    // 0x141d1ae8f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6983;

    // 0x141d1ae96: sub rax, rdx
    rax = v7620;

    // 0x141d1ae99: add rax, rcx
    rax = t137;

    // 0x141d1ae9c: sub r9, rdx
    r9 = v6955;

    // 0x141d1ae9f: mov r10, qword ptr [rbp - 0x38]
    r10 = v5793;

    // 0x141d1aea7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6998;

    // 0x141d1aeae: add rdx, rax
    rdx = v7660;

    // 0x141d1aeb1: sub r9, rax
    r9 = v7646;

    // 0x141d1aeb4: mov r8, qword ptr [rbp - 0x28]
    r8 = v6021;

    // 0x141d1aebc: add r9, rdx
    r9 = v7662;

    // 0x141d1aec4: mov rax, qword ptr [rbp - 0x58]
    rax = v3459;

    // 0x141d1aec8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5986;

    // 0x141d1aecc: sub rax, rsi
    rax = v7703;

    // 0x141d1aecf: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3027;

    // 0x141d1aed6: or rdx, r14
    rdx = v7715;

    // 0x141d1aed9: or rdx, r8
    rdx = v7717;

    // 0x141d1aedc: imul rax, rdx
    rax = v7707;

    // 0x141d1aee0: add rax, rsi
    rax = v7731;

    // 0x141d1aee8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6963;

    // 0x141d1aeec: or rsi, qword ptr [rbp - 0xa0]
    rsi = v2822;

    // 0x141d1aef3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3738;

    // 0x141d1aeff: or rax, r10
    rax = v7772;

    // 0x141d1af02: or rax, r8
    rax = v7774;

    // 0x141d1af05: or rax, rsi
    rax = v7781;

    // 0x141d1af12: imul rcx, rax
    rcx = v7795;

    // 0x141d1af23: imul rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141d1af3d: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x141d1af55: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5244;

    // 0x141d1af5c: or r14, r15
    r14 = v7854;

    // 0x141d1af5f: or r14, r10
    r14 = v7654;

    // 0x141d1af62: or r14, r8
    r14 = v7678;

    // 0x141d1af65: or r14, rsi
    r14 = v7756;

    // 0x141d1af68: mov rax, qword ptr [rbp - 0x150]
    rax = v3498;

    // 0x141d1af6f: sub rax, rcx
    rax = t138;

    // 0x141d1af76: add r14, rcx
    r14 = v7847;

    // 0x141d1af8e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3118;

    // 0x141d1afa5: imul rcx, rdx
    rcx = v7938;

    // 0x141d1afcb: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3524;

    // 0x141d1afd2: mov rcx, r11
    rcx = v7981;

    // 0x141d1afd5: imul rcx, rax
    rcx = t139;

    // 0x141d1afd9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5154;

    // 0x141d1afdd: imul rdx, r11
    rdx = v7981;

    // 0x141d1afe5: imul rsi, rdx
    rsi = t140;

    // 0x141d1aff3: imul rdx, r8
    rdx = t141;

    // 0x141d1aff7: add rdx, rcx
    rdx = t142;

    // 0x141d1b00b: imul rcx, r11
    rcx = t143;

    // 0x141d1b00f: add r9, rcx
    r9 = t144;

    // 0x141d1b01c: add r10, r9
    r10 = t145;

    // 0x141d1b01f: imul r11, r8
    r11 = t146;

    // 0x141d1b023: add r10, rsi
    r10 = t147;

    // 0x141d1b02a: add rdx, r10
    rdx = v8007;

    // 0x141d1b02d: sub rsi, r10
    rsi = v7997;

    // 0x141d1b030: mov r8, r11
    r8 = v8048;

    // 0x141d1b033: add r8, rsi
    r8 = t148;

    // 0x141d1b03b: add rdx, r8
    rdx = v8064;

    // 0x141d1b03e: sub rsi, r8
    rsi = v8072;

    // 0x141d1b041: mov r8, rsi
    r8 = v8102;

    // 0x141d1b044: add rsi, rcx
    rsi = t149;

    // 0x141d1b04c: add rdx, r8
    rdx = v8094;

    // 0x141d1b04f: sub rsi, r8
    rsi = v8112;

    // 0x141d1b06f: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3131;

    // 0x141d1b076: mov r11, r14
    r11 = v8167;

    // 0x141d1b079: xor r11, r10
    r11 = v8165;

    // 0x141d1b080: mov rcx, r11
    rcx = v8178;

    // 0x141d1b087: mov r9, r11
    r9 = v8178;

    // 0x141d1b0af: mov r11, r14
    r11 = v8167;

    // 0x141d1b0b2: xor r11, r8
    r11 = v8232;

    // 0x141d1b0b9: mov rcx, r11
    rcx = v8243;

    // 0x141d1b0c0: mov r10, r11
    r10 = v8243;

    // 0x141d1b0c7: shr r10, cl
    r10 = v8258;

    // 0x141d1b0e5: add rdi, rsi
    rdi = t150;

    // 0x141d1b0e8: add rcx, rsi
    rcx = t151;

    // 0x141d1b0eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v5793;

    // 0x141d1b0f3: add rdx, rdi
    rdx = v8124;

    // 0x141d1b0f6: sub rcx, rdi
    rcx = v8311;

    // 0x141d1b103: add rax, rcx
    rax = t152;

    // 0x141d1b106: mov r10, qword ptr [rbp - 0x28]
    r10 = v6021;

    // 0x141d1b10e: add rax, rdx
    rax = v8325;

    // 0x141d1b119: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3550;

    // 0x141d1b131: mov r8, qword ptr [rbp - 0x168]
    r8 = v3537;

    // 0x141d1b156: mov eax, dword ptr [rbp - 0xa4]
    rax = t153;

    // 0x141d1b15c: and al, byte ptr [rbp - 7]
    rax = t154;

    // 0x141d1b15f: and al, byte ptr [rbp - 8]
    rax = t155;

    // 0x141d1b162: or al, dl
    rax = t155;

    // 0x141d1b168: movzx edx, al
    rdx = t156;

    // 0x141d1b16b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3793;

    // 0x141d1b177: mov r9, qword ptr [rbp - 0x90]
    r9 = v2852;

    // 0x141d1b181: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3057;

    // 0x141d1b188: or r13, r9
    r13 = v8487;

    // 0x141d1b18b: or rax, r15
    rax = v7854;

    // 0x141d1b18e: or r13, rax
    r13 = v8503;

    // 0x141d1b191: or rdx, r13
    rdx = v8517;

    // 0x141d1b1aa: mov al, byte ptr [rbp - 1]
    rax = t157;

    // 0x141d1b1ad: or al, byte ptr [rbp - 2]
    rax = t158;

    // 0x141d1b1b0: or al, byte ptr [rbp - 3]
    rax = t159;

    // 0x141d1b1b7: movzx eax, al
    rax = t160;

    // 0x141d1b1bc: or rax, rdx
    rax = v8524;

    // 0x141d1b1bf: imul r8, rax
    r8 = v8408;

    // 0x141d1b1c3: mul rcx
    rax = v8400;

    // 0x141d1b1c6: add rdx, r8
    rdx = v8592;

    // 0x141d1b1f1: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3472;

    // 0x141d1b1f8: and rax, r8
    rax = t161;

    // 0x141d1b1fb: add rax, rax
    rax = t162;

    // 0x141d1b208: add rcx, r8
    rcx = t163;

    // 0x141d1b20b: mov rdx, rcx
    rdx = v8668;

    // 0x141d1b20e: sub rcx, rax
    rcx = t164;

    // 0x141d1b21b: mov rdi, r8
    rdi = v8649;

    // 0x141d1b21e: and rdi, rsi
    rdi = t165;

    // 0x141d1b221: and rdx, rsi
    rdx = t166;

    // 0x141d1b224: mov rax, r8
    rax = v8649;

    // 0x141d1b227: shr rax, 0x27
    rax = t167;

    // 0x141d1b22b: shr r8, 0x26
    r8 = t168;

    // 0x141d1b22f: and r8d, 0x1080a89
    r8 = t169;

    // 0x141d1b239: adc eax, 0
    rax = t170;

    // 0x141d1b23c: and rcx, rsi
    rcx = t171;

    // 0x141d1b242: sbb eax, r8d
    rax = t172;

    // 0x141d1b245: add eax, 0x840544
    rax = t173;

    // 0x141d1b24a: shl rax, 0x27
    rax = t174;

    // 0x141d1b24e: or rax, rcx
    rax = t175;

    // 0x141d1b251: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3563;

    // 0x141d1b258: sub rdx, rax
    rdx = t176;

    // 0x141d1b25b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6301;

    // 0x141d1b263: add rax, rsi
    rax = v8785;

    // 0x141d1b266: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3459;

    // 0x141d1b26a: sub rcx, rax
    rcx = t177;

    // 0x141d1b26d: mov r9, qword ptr [rbp - 0x80]
    r9 = v5288;

    // 0x141d1b275: add rsi, rcx
    rsi = v8828;

    // 0x141d1b278: sub rdx, rsi
    rdx = v8794;

    // 0x141d1b27b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5986;

    // 0x141d1b27f: sub rsi, rax
    rsi = t178;

    // 0x141d1b282: add rax, rcx
    rax = v8808;

    // 0x141d1b285: sub rsi, rcx
    rsi = v8850;

    // 0x141d1b288: mov rcx, rdx
    rcx = v8840;

    // 0x141d1b28b: mov r8, qword ptr [rbp - 0x30]
    r8 = v5599;

    // 0x141d1b293: add rax, rcx
    rax = v8858;

    // 0x141d1b296: sub rsi, rcx
    rsi = v8866;

    // 0x141d1b299: sub rdx, rcx
    rdx = v8840;

    // 0x141d1b2a0: add rax, rsi
    rax = v8882;

    // 0x141d1b2a3: mov rcx, rdx
    rcx = v8898;

    // 0x141d1b2a6: sub rcx, rsi
    rcx = v8918;

    // 0x141d1b2ad: add rcx, rax
    rcx = v8910;

    // 0x141d1b2b8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3420;

    // 0x141d1b2bf: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5174;

    // 0x141d1b2da: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5580;

    // 0x141d1b2e1: sub rcx, rax
    rcx = v8977;

    // 0x141d1b2e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6109;

    // 0x141d1b2e8: sub rdi, rax
    rdi = v8987;

    // 0x141d1b2eb: add rax, qword ptr [rbp - 0x130]
    rax = v6162;

    // 0x141d1b2f6: sub rdi, rcx
    rdi = v8989;

    // 0x141d1b2f9: add rax, rcx
    rax = v8997;

    // 0x141d1b30d: add rcx, rdi
    rcx = v9027;

    // 0x141d1b337: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5154;

    // 0x141d1b33b: imul rax, rdi
    rax = v9079;

    // 0x141d1b349: imul rdi, rcx
    rdi = v9087;

    // 0x141d1b35e: sub rdi, rcx
    rdi = v9089;

    // 0x141d1b372: sub rdi, rdx
    rdi = v9107;

    // 0x141d1b379: sub rdi, r8
    rdi = v9129;

    // 0x141d1b38d: sub rdi, rsi
    rdi = v9141;

    // 0x141d1b39b: add rax, rcx
    rax = v9175;

    // 0x141d1b39e: add rax, rdx
    rax = v9183;

    // 0x141d1b3a1: add rax, r8
    rax = v9191;

    // 0x141d1b3a4: add rax, rsi
    rax = v9199;

    // 0x141d1b3a7: add rax, rdi
    rax = v9207;

    // 0x141d1b3c2: pop rbp
    rbp = v2057;

    // 0x14040c4c3: mov rsp, r12
    rsp = v7569;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6858;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7684;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7735;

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
    r9 = v7898;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7960;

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
    rdi = v8357;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400d1bba: mov rsi, rdx
    rsi = v9323;

    // 0x1400d1bbd: mov r14, rcx
    r14 = v9267;

    // 0x1400d1bca: imul rdx, rax
    rdx = t179;

    // 0x1400d1bce: mov r15, rdx
    r15 = v9455;

    // 0x1400d1bd1: shr r15, 0x20
    r15 = t180;

    // 0x1400d1bd5: mov rcx, rdx
    rcx = v9455;

    // 0x1400d1bd8: shr rcx, 0x3c
    rcx = t181;

    // 0x1400d1bdc: shr r15, cl
    r15 = t182;

    // 0x1400d1bdf: xor r15, rdx
    r15 = t183;

    // 0x1400d1be2: imul r15, rax
    r15 = t184;

    // 0x1400d1be6: xor r15, rsi
    r15 = t185;

    // 0x1400d1bf7: imul rcx, r15
    rcx = t186;

    // 0x1400d1c05: xor rdx, rcx
    rdx = t187;

    // 0x1400d1c11: mov rdi, r9
    rdi = v9297;

    // 0x1400d1c14: mov rbx, r8
    rbx = v9273;

    // 0x1400d1c21: movabs r12, 0xffffffffffff
    r12 = 0xffffffffffff;

    // 0x1400d1c35: imul rax, r15
    rax = t188;

    // 0x1400d1c40: neg rax
    rax = t189;

    // 0x1400d1c51: imul rax, r15
    rax = t190;

    // 0x1400d1c5c: neg rax
    rax = t191;

    // 0x1400d1c5f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1400d1c6d: imul rax, r15
    rax = t192;

    // 0x1400d1c7b: xor r13, rsi
    r13 = t193;

    // 0x1400d1c7e: xor r13, rax
    r13 = t194;

    // 0x1400d1c81: mov r9, rcx
    r9 = v9551;

    // 0x1400d1c84: and r9, r12
    r9 = 0x0;

    // 0x1400d1c87: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400d1c8b: imul rbp, r15
    rbp = t195;

    // 0x1400d1c96: sub rax, rbp
    rax = t196;

    // 0x1400d1c99: mov r8, r13
    r8 = v9586;

    // 0x1400d1c9c: call rax
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042647c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141407354: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141407365: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d19f36: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d19f6a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x72ba0c0b78a8135;

    // 0x141d19f71: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2822;

    // 0x141d19f84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x72ba0c0b78a8136;

    // 0x141d19f8e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2852;

    // 0x141d19fb9: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141d19fd0: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x60;
    *(uint8_t*)0x7fff001fecae = 0x57;
    *(uint8_t*)0x7fff001fecad = 0xbb;
    *(uint8_t*)0x7fff001fecac = 0xf5;
    *(uint8_t*)0x7fff001fecab = 0x6d;
    *(uint8_t*)0x7fff001fecaa = 0x2;
    *(uint8_t*)0x7fff001feca9 = 0xc6;
    *(uint64_t*)0x7fff001feca8 = v2930;

    // 0x141d19fe9: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x6;
    *(uint8_t*)0x7fff001fecc6 = 0x92;
    *(uint8_t*)0x7fff001fecc5 = 0x99;
    *(uint8_t*)0x7fff001fecc4 = 0x83;
    *(uint8_t*)0x7fff001fecc3 = 0xc7;
    *(uint8_t*)0x7fff001fecc2 = 0xba;
    *(uint8_t*)0x7fff001fecc1 = 0x9a;
    *(uint64_t*)0x7fff001fecc0 = v2957;

    // 0x141d19ff7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2978;

    // 0x141d1a00a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x65;
    *(uint8_t*)0x7fff001fee1e = 0xb0;
    *(uint8_t*)0x7fff001fee1d = 0xaf;
    *(uint8_t*)0x7fff001fee1c = 0xd8;
    *(uint8_t*)0x7fff001fee1b = 0x12;
    *(uint8_t*)0x7fff001fee1a = 0x29;
    *(uint8_t*)0x7fff001fee19 = 0x4e;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141d1a00e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd75999b1346bdf1;

    // 0x141d1a014: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3027;

    // 0x141d1a027: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd75999b1346bdf2;

    // 0x141d1a02d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3057;

    // 0x141d1a048: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x141d1a064: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3118;

    // 0x141d1a0d6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1a0dc: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x141d1a0ec: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3131;

    // 0x141d1a115: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3231;

    // 0x141d1a128: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1a13f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x141d1a16b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x30;
    *(uint8_t*)0x7fff001fed46 = 0xee;
    *(uint8_t*)0x7fff001fed45 = 0xe2;
    *(uint8_t*)0x7fff001fed44 = 0x45;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0x92;
    *(uint64_t*)0x7fff001fed40 = v3420;

    // 0x141d1a177: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v3433;

    // 0x141d1a180: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t288;
    *(uint8_t*)0x7fff001fed5e = t289;
    *(uint8_t*)0x7fff001fed5d = t290;
    *(uint8_t*)0x7fff001fed5c = t291;
    *(uint8_t*)0x7fff001fed5b = t292;
    *(uint8_t*)0x7fff001fed5a = t293;
    *(uint8_t*)0x7fff001fed59 = t294;
    *(uint64_t*)0x7fff001fed58 = v3446;

    // 0x141d1a18c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t295;
    *(uint8_t*)0x7fff001fedde = t296;
    *(uint8_t*)0x7fff001feddd = t297;
    *(uint8_t*)0x7fff001feddc = t298;
    *(uint8_t*)0x7fff001feddb = t299;
    *(uint8_t*)0x7fff001fedda = t300;
    *(uint8_t*)0x7fff001fedd9 = t301;
    *(uint64_t*)0x7fff001fedd8 = v3459;

    // 0x141d1a198: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t302;
    *(uint8_t*)0x7fff001fed6e = t303;
    *(uint8_t*)0x7fff001fed6d = t304;
    *(uint8_t*)0x7fff001fed6c = t305;
    *(uint8_t*)0x7fff001fed6b = t306;
    *(uint8_t*)0x7fff001fed6a = t307;
    *(uint8_t*)0x7fff001fed69 = t308;
    *(uint64_t*)0x7fff001fed68 = v3472;

    // 0x141d1a1a7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3485;

    // 0x141d1a1b6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t309;
    *(uint8_t*)0x7fff001fece6 = t310;
    *(uint8_t*)0x7fff001fece5 = t311;
    *(uint8_t*)0x7fff001fece4 = t312;
    *(uint8_t*)0x7fff001fece3 = t313;
    *(uint8_t*)0x7fff001fece2 = t314;
    *(uint8_t*)0x7fff001fece1 = t315;
    *(uint64_t*)0x7fff001fece0 = v3498;

    // 0x141d1a1c5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t316;
    *(uint8_t*)0x7fff001fedbe = t317;
    *(uint8_t*)0x7fff001fedbd = t318;
    *(uint8_t*)0x7fff001fedbc = t319;
    *(uint8_t*)0x7fff001fedbb = t320;
    *(uint8_t*)0x7fff001fedba = t321;
    *(uint8_t*)0x7fff001fedb9 = t322;
    *(uint64_t*)0x7fff001fedb8 = v3511;

    // 0x141d1a1d1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t323;
    *(uint8_t*)0x7fff001fed76 = t324;
    *(uint8_t*)0x7fff001fed75 = t325;
    *(uint8_t*)0x7fff001fed74 = t326;
    *(uint8_t*)0x7fff001fed73 = t327;
    *(uint8_t*)0x7fff001fed72 = t328;
    *(uint8_t*)0x7fff001fed71 = t329;
    *(uint64_t*)0x7fff001fed70 = v3524;

    // 0x141d1a1e0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3537;

    // 0x141d1a1ef: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3550;

    // 0x141d1a1fe: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t330;
    *(uint8_t*)0x7fff001fecb6 = t331;
    *(uint8_t*)0x7fff001fecb5 = t332;
    *(uint8_t*)0x7fff001fecb4 = t333;
    *(uint8_t*)0x7fff001fecb3 = t334;
    *(uint8_t*)0x7fff001fecb2 = t335;
    *(uint8_t*)0x7fff001fecb1 = t336;
    *(uint64_t*)0x7fff001fecb0 = v3563;

    // 0x141d1a20f: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x6;
    *(uint8_t*)0x7fff001fec96 = 0x92;
    *(uint8_t*)0x7fff001fec95 = 0x99;
    *(uint8_t*)0x7fff001fec94 = 0x83;
    *(uint8_t*)0x7fff001fec93 = 0xc7;
    *(uint8_t*)0x7fff001fec92 = 0xba;
    *(uint8_t*)0x7fff001fec91 = 0x9a;
    *(uint128_t*)0x7fff001fec90 = 0x6929983c7ba9a76;

    // 0x141d1a21e: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x141d1a231: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1a237: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x141d1a24e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3661;

    // 0x141d1a2ae: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3738;

    // 0x141d1a2c1: cmp rax, r9
    *(bytes<0>*)<sym> = 0xcd799d09b24f1e08;

    // 0x141d1a2c8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3793;

    // 0x141d1a330: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3932;

    // 0x141d1a3d7: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141d1a3fb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x9a;
    *(uint64_t*)0x7fff001fed08 = v4156;

    // 0x141d1a41d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t337;

    // 0x141d1a424: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t338;
    *(uint8_t*)0x7fff001fee29 = t338;

    // 0x141d1a457: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t339;
    *(uint8_t*)0x7fff001fedfe = t340;
    *(uint8_t*)0x7fff001fedfd = t341;
    *(uint8_t*)0x7fff001fedfc = t342;
    *(uint8_t*)0x7fff001fedfb = t343;
    *(uint8_t*)0x7fff001fedfa = t344;
    *(uint8_t*)0x7fff001fedf9 = t345;
    *(uint64_t*)0x7fff001fedf8 = v4150;

    // 0x141d1a465: cmp rbx, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x141d1a49c: mov ecx, r15d
    *(bytes<0>*)<sym> = t347;

    // 0x141d1a4af: cmp rbx, rdi
    *(bytes<0>*)<sym> = t348;

    // 0x141d1a4ba: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t349;
    *(uint32_t*)0x7fff001fed8c = t350;

    // 0x141d1a4c0: movzx edi, cl
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x141d1a4c3: and edi, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x141d1a522: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4497;

    // 0x141d1a5e1: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0xd;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v4691;

    // 0x141d1a6a7: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4923;

    // 0x141d1a6f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5df3ae3b1eb404c4;

    // 0x141d1a76c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5154;

    // 0x141d1a776: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5174;

    // 0x141d1a7b3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5244;

    // 0x141d1a7d7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5288;

    // 0x141d1a7df: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5301;

    // 0x141d1a7f0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x263f42bd88db6d61;

    // 0x141d1a7f7: mov byte ptr [rbp - 6], r9b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141d1a834: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x65b7dbb3cff12629;

    // 0x141d1a83a: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141d1a87b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3cd1a5e2b1e89cd6;

    // 0x141d1a881: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141d1a8ce: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t354;
    *(uint8_t*)0x7fff001fecfe = t355;
    *(uint8_t*)0x7fff001fecfd = t356;
    *(uint8_t*)0x7fff001fecfc = t357;
    *(uint8_t*)0x7fff001fecfb = t358;
    *(uint8_t*)0x7fff001fecfa = t359;
    *(uint8_t*)0x7fff001fecf9 = t360;
    *(uint64_t*)0x7fff001fecf8 = v5580;

    // 0x141d1a8d8: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5599;

    // 0x141d1a8f1: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5647;

    // 0x141d1a972: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5793;

    // 0x141d1a987: cmp rbx, rax
    *(bytes<0>*)<sym> = t361;

    // 0x141d1a98e: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t362;
    *(uint8_t*)0x7fff001fee2e = t362;

    // 0x141d1a9ce: cmp r9, rax
    *(bytes<0>*)<sym> = t363;

    // 0x141d1a9d4: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t364;
    *(uint8_t*)0x7fff001fee2d = t364;

    // 0x141d1aa10: cmp r9, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x141d1aa28: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t366;
    *(uint8_t*)0x7fff001fee2f = t366;

    // 0x141d1aa36: movzx eax, bl
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x141d1aa3e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6021;

    // 0x141d1aa86: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6109;

    // 0x141d1aaa1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x30;
    *(uint8_t*)0x7fff001fed06 = 0xee;
    *(uint8_t*)0x7fff001fed05 = 0xe2;
    *(uint8_t*)0x7fff001fed04 = 0x45;
    *(uint8_t*)0x7fff001fed03 = 0xc7;
    *(uint8_t*)0x7fff001fed02 = 0xe9;
    *(uint8_t*)0x7fff001fed01 = 0x92;
    *(uint64_t*)0x7fff001fed00 = v6162;

    // 0x141d1aacc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xf7;
    *(uint8_t*)0x7fff001fee16 = 0x5c;
    *(uint8_t*)0x7fff001fee15 = 0x2c;
    *(uint8_t*)0x7fff001fee14 = 0xce;
    *(uint8_t*)0x7fff001fee13 = 0xef;
    *(uint8_t*)0x7fff001fee12 = 0x8c;
    *(uint8_t*)0x7fff001fee11 = 0x86;
    *(uint64_t*)0x7fff001fee10 = v6235;

    // 0x141d1aae0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5986;

    // 0x141d1ab00: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6301;

    // 0x141d1ab14: mov r8d, r9d
    *(bytes<0>*)<sym> = t369;

    // 0x141d1ab17: and r8d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x141d1ab1a: mov ecx, r9d
    *(bytes<0>*)<sym> = t369;

    // 0x141d1ab1d: and ecx, 0x7c05f1e
    *(bytes<0>*)<sym> = t371;

    // 0x141d1ab23: add ecx, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x141d1ab25: lea r11d, [r9 + 0x27c05f1e]
    *(bytes<0>*)<sym> = t373;

    // 0x141d1ab2c: and r11d, esi
    *(bytes<0>*)<sym> = t374;

    // 0x141d1ab2f: neg ecx
    *(bytes<0>*)<sym> = t375;

    // 0x141d1ab31: add ecx, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x141d1ab34: add ecx, 0x27c05f1e
    *(bytes<0>*)<sym> = t377;

    // 0x141d1ab3a: and ecx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x141d1ab43: mov edi, edx
    *(bytes<0>*)<sym> = t379;

    // 0x141d1ab45: and edi, esi
    *(bytes<0>*)<sym> = t380;

    // 0x141d1ab51: and r10d, 0x12b9ae1d
    *(bytes<0>*)<sym> = t381;

    // 0x141d1ab5b: cmp ecx, r11d
    *(bytes<0>*)<sym> = t382;

    // 0x141d1ab62: cmp r11d, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x141d1ab65: adc edx, 0x295cd70e
    *(bytes<0>*)<sym> = t384;

    // 0x141d1ab6e: sub r8d, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x141d1ab71: sub r8d, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x141d1ab7e: and r11d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x141d1ab81: and edx, esi
    *(bytes<0>*)<sym> = t388;

    // 0x141d1ab95: add r10d, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x141d1ab98: neg r10d
    *(bytes<0>*)<sym> = t390;

    // 0x141d1ab9b: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t391;

    // 0x141d1aba9: cmp r11d, edx
    *(bytes<0>*)<sym> = t392;

    // 0x141d1abb6: cmp edx, edi
    *(bytes<0>*)<sym> = t393;

    // 0x141d1abcf: movzx ecx, r8b
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x141d1ac46: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v6807;

    // 0x141d1acb7: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6963;

    // 0x141d1acc2: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6983;

    // 0x141d1accc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t396;
    *(uint8_t*)0x7fff001fed2e = t397;
    *(uint8_t*)0x7fff001fed2d = t398;
    *(uint8_t*)0x7fff001fed2c = t399;
    *(uint8_t*)0x7fff001fed2b = t400;
    *(uint8_t*)0x7fff001fed2a = t401;
    *(uint8_t*)0x7fff001fed29 = t402;
    *(uint64_t*)0x7fff001fed28 = v6998;

    // 0x141d1acd5: test ecx, ecx
    *(bytes<0>*)<sym> = 0x32c5;

    // 0x141d1acde: cmp ax, cx
    *(bytes<0>*)<sym> = 0x104;

    // 0x141d1ace7: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1aced: cmp di, 1
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x141d1ad3c: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v7161;

    // 0x141d1ae4f: cmp dx, cx
    *(bytes<0>*)<sym> = 0x200;

    // 0x141d1ae5f: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1ae6e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0x2c;
    *(uint8_t*)0x7fff001fee44 = 0xce;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v7571;

    // 0x141d1ae72: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6858;

    // 0x141d1aebf: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v7684;

    // 0x141d1aee3: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t410;
    *(uint8_t*)0x7fff001fee96 = t411;
    *(uint8_t*)0x7fff001fee95 = t412;
    *(uint8_t*)0x7fff001fee94 = t413;
    *(uint8_t*)0x7fff001fee93 = t414;
    *(uint8_t*)0x7fff001fee92 = t415;
    *(uint8_t*)0x7fff001fee91 = t416;
    *(uint64_t*)0x7fff001fee90 = v7735;

    // 0x141d1af2b: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7811;

    // 0x141d1af79: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v7898;

    // 0x141d1afb9: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7960;

    // 0x141d1b111: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t417;
    *(uint8_t*)0x7fff001fef9e = t418;
    *(uint8_t*)0x7fff001fef9d = t419;
    *(uint8_t*)0x7fff001fef9c = t420;
    *(uint8_t*)0x7fff001fef9b = t421;
    *(uint8_t*)0x7fff001fef9a = t422;
    *(uint8_t*)0x7fff001fef99 = t423;
    *(uint64_t*)0x7fff001fef98 = v8357;

    // 0x141d1b156: mov eax, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t350;

    // 0x141d1b168: movzx edx, al
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x141d1b1b7: movzx eax, al
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x141d1b1d7: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8617;

    // 0x141d1b1df: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8609;

    // 0x141d1b22f: and r8d, 0x1080a89
    *(bytes<0>*)<sym> = t428;

    // 0x141d1b236: cmp rdx, rdi
    *(bytes<0>*)<sym> = t429;

    // 0x141d1b239: adc eax, 0
    *(bytes<0>*)<sym> = t430;

    // 0x141d1b23f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x141d1b242: sbb eax, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x141d1b245: add eax, 0x840544
    *(bytes<0>*)<sym> = t433;

    // 0x141d1b2b0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v8932;

    // 0x141d1b310: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9039;

    // 0x141d1b325: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9060;

    // 0x14040c4c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14040c4cb;

    // 0x14040c4d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14040c4d7;

    // 0x1400d1baa: push r15
    *(uint8_t*)0x7fff001feff7 = t441;
    *(uint8_t*)0x7fff001feff6 = t442;
    *(uint8_t*)0x7fff001feff5 = t443;
    *(uint8_t*)0x7fff001feff4 = t444;
    *(uint8_t*)0x7fff001feff3 = t445;
    *(uint8_t*)0x7fff001feff2 = t446;
    *(uint8_t*)0x7fff001feff1 = t447;
    *(uint64_t*)0x7fff001feff0 = v9303;

    // 0x1400d1bac: push r14
    *(uint8_t*)0x7fff001fefef = t448;
    *(uint8_t*)0x7fff001fefee = t449;
    *(uint8_t*)0x7fff001fefed = t450;
    *(uint8_t*)0x7fff001fefec = t451;
    *(uint8_t*)0x7fff001fefeb = t452;
    *(uint8_t*)0x7fff001fefea = t453;
    *(uint8_t*)0x7fff001fefe9 = t454;
    *(uint64_t*)0x7fff001fefe8 = v9279;

    // 0x1400d1bae: push r13
    *(uint8_t*)0x7fff001fefe7 = t455;
    *(uint8_t*)0x7fff001fefe6 = t456;
    *(uint8_t*)0x7fff001fefe5 = t457;
    *(uint8_t*)0x7fff001fefe4 = t458;
    *(uint8_t*)0x7fff001fefe3 = t459;
    *(uint8_t*)0x7fff001fefe2 = t460;
    *(uint8_t*)0x7fff001fefe1 = t461;
    *(uint64_t*)0x7fff001fefe0 = v9301;

    // 0x1400d1bb0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9277;

    // 0x1400d1bb2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t462;
    *(uint8_t*)0x7fff001fefd6 = t463;
    *(uint8_t*)0x7fff001fefd5 = t464;
    *(uint8_t*)0x7fff001fefd4 = t465;
    *(uint8_t*)0x7fff001fefd3 = t466;
    *(uint8_t*)0x7fff001fefd2 = t467;
    *(uint8_t*)0x7fff001fefd1 = t468;
    *(uint64_t*)0x7fff001fefd0 = v9287;

    // 0x1400d1bb3: push rdi
    *(uint8_t*)0x7fff001fefcf = t469;
    *(uint8_t*)0x7fff001fefce = t470;
    *(uint8_t*)0x7fff001fefcd = t471;
    *(uint8_t*)0x7fff001fefcc = t472;
    *(uint8_t*)0x7fff001fefcb = t473;
    *(uint8_t*)0x7fff001fefca = t474;
    *(uint8_t*)0x7fff001fefc9 = t475;
    *(uint64_t*)0x7fff001fefc8 = v9319;

    // 0x1400d1bb4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t476;
    *(uint8_t*)0x7fff001fefc6 = t477;
    *(uint8_t*)0x7fff001fefc5 = t478;
    *(uint8_t*)0x7fff001fefc4 = t479;
    *(uint8_t*)0x7fff001fefc3 = t480;
    *(uint8_t*)0x7fff001fefc2 = t481;
    *(uint8_t*)0x7fff001fefc1 = t482;
    *(uint64_t*)0x7fff001fefc0 = v9309;

    // 0x1400d1bb5: push rbx
    *(uint8_t*)0x7fff001fefbf = t483;
    *(uint8_t*)0x7fff001fefbe = t484;
    *(uint8_t*)0x7fff001fefbd = t485;
    *(uint8_t*)0x7fff001fefbc = t486;
    *(uint8_t*)0x7fff001fefbb = t487;
    *(uint8_t*)0x7fff001fefba = t488;
    *(uint8_t*)0x7fff001fefb9 = t489;
    *(uint64_t*)0x7fff001fefb8 = v9317;

    // 0x1400d1c08: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400d1c9c: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x1c;
    *(uint64_t*)0x7fff001fef58 = 0x1400d1c9e;

    // 0x8d46680a7c51c0b6: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t490;
    *(uint8_t*)0x8d46680a7c51c0b6 = t490;

    // 0x8d46680a7c51c0b8: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t491;
    *(uint8_t*)0x8d46680a7c51c0b6 = t491;

    // 0x8d46680a7c51c0ba: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t492;
    *(uint8_t*)0x8d46680a7c51c0b6 = t492;

    // 0x8d46680a7c51c0bc: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t493;
    *(uint8_t*)0x8d46680a7c51c0b6 = t493;

    // 0x8d46680a7c51c0be: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t494;
    *(uint8_t*)0x8d46680a7c51c0b6 = t494;

    // 0x8d46680a7c51c0c0: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t495;
    *(uint8_t*)0x8d46680a7c51c0b6 = t495;

    // 0x8d46680a7c51c0c2: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t496;
    *(uint8_t*)0x8d46680a7c51c0b6 = t496;

    // 0x8d46680a7c51c0c4: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t497;
    *(uint8_t*)0x8d46680a7c51c0b6 = t497;

    // 0x8d46680a7c51c0c6: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t498;
    *(uint8_t*)0x8d46680a7c51c0b6 = t498;

    // 0x8d46680a7c51c0c8: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t499;
    *(uint8_t*)0x8d46680a7c51c0b6 = t499;

    // 0x8d46680a7c51c0ca: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t500;
    *(uint8_t*)0x8d46680a7c51c0b6 = t500;

    // 0x8d46680a7c51c0cc: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t501;
    *(uint8_t*)0x8d46680a7c51c0b6 = t501;

    // 0x8d46680a7c51c0ce: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t502;
    *(uint8_t*)0x8d46680a7c51c0b6 = t502;

    // 0x8d46680a7c51c0d0: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t503;
    *(uint8_t*)0x8d46680a7c51c0b6 = t503;

    // 0x8d46680a7c51c0d2: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t504;
    *(uint8_t*)0x8d46680a7c51c0b6 = t504;

    // 0x8d46680a7c51c0d4: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t505;
    *(uint8_t*)0x8d46680a7c51c0b6 = t505;

    // 0x8d46680a7c51c0d6: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t506;
    *(uint8_t*)0x8d46680a7c51c0b6 = t506;

    // 0x8d46680a7c51c0d8: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t507;
    *(uint8_t*)0x8d46680a7c51c0b6 = t507;

    // 0x8d46680a7c51c0da: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t508;
    *(uint8_t*)0x8d46680a7c51c0b6 = t508;

    // 0x8d46680a7c51c0dc: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t509;
    *(uint8_t*)0x8d46680a7c51c0b6 = t509;

    // 0x8d46680a7c51c0de: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t510;
    *(uint8_t*)0x8d46680a7c51c0b6 = t510;

    // 0x8d46680a7c51c0e0: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t511;
    *(uint8_t*)0x8d46680a7c51c0b6 = t511;

    // 0x8d46680a7c51c0e2: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t512;
    *(uint8_t*)0x8d46680a7c51c0b6 = t512;

    // 0x8d46680a7c51c0e4: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t513;
    *(uint8_t*)0x8d46680a7c51c0b6 = t513;

    // 0x8d46680a7c51c0e6: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t514;
    *(uint8_t*)0x8d46680a7c51c0b6 = t514;

    // 0x8d46680a7c51c0e8: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t515;
    *(uint8_t*)0x8d46680a7c51c0b6 = t515;

    // 0x8d46680a7c51c0ea: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t516;
    *(uint8_t*)0x8d46680a7c51c0b6 = t516;

    // 0x8d46680a7c51c0ec: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t517;
    *(uint8_t*)0x8d46680a7c51c0b6 = t517;

    // 0x8d46680a7c51c0ee: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t518;
    *(uint8_t*)0x8d46680a7c51c0b6 = t518;

    // 0x8d46680a7c51c0f0: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t519;
    *(uint8_t*)0x8d46680a7c51c0b6 = t519;

    // 0x8d46680a7c51c0f2: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t520;
    *(uint8_t*)0x8d46680a7c51c0b6 = t520;

    // 0x8d46680a7c51c0f4: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t521;
    *(uint8_t*)0x8d46680a7c51c0b6 = t521;

    // 0x8d46680a7c51c0f6: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t522;
    *(uint8_t*)0x8d46680a7c51c0b6 = t522;

    // 0x8d46680a7c51c0f8: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t523;
    *(uint8_t*)0x8d46680a7c51c0b6 = t523;

    // 0x8d46680a7c51c0fa: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t524;
    *(uint8_t*)0x8d46680a7c51c0b6 = t524;

    // 0x8d46680a7c51c0fc: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t525;
    *(uint8_t*)0x8d46680a7c51c0b6 = t525;

    // 0x8d46680a7c51c0fe: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t526;
    *(uint8_t*)0x8d46680a7c51c0b6 = t526;

    // 0x8d46680a7c51c100: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t527;
    *(uint8_t*)0x8d46680a7c51c0b6 = t527;

    // 0x8d46680a7c51c102: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t528;
    *(uint8_t*)0x8d46680a7c51c0b6 = t528;

    // 0x8d46680a7c51c104: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t529;
    *(uint8_t*)0x8d46680a7c51c0b6 = t529;

    // 0x8d46680a7c51c106: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t530;
    *(uint8_t*)0x8d46680a7c51c0b6 = t530;

    // 0x8d46680a7c51c108: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t531;
    *(uint8_t*)0x8d46680a7c51c0b6 = t531;

    // 0x8d46680a7c51c10a: add byte ptr [rax], al
    *(uint8_t*)0x8d46680a7c51c0b6 = t532;
    *(uint8_t*)0x8d46680a7c51c0b6 = t532;
```
